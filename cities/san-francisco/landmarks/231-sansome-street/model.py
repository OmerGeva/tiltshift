"""231 Sansome Street, 1925. Red brick over a cream arcaded bank front.

Local +X faces Sansome Street. Roof levels come from the laser survey, in
metres above the sidewalk. See source.json for the estimated parts.
"""
from math import cos, pi, sin

from art import ashlar, brick, earcut, edges, glass, metal, np, window

# Main block, the lower rear light court and the short northwest wing.
PLAN = [(12.35, -5.84), (12.35, 6.32), (1.8, 6.32), (1.8, 4.28), (-7.0, 4.28), (-7.0, 6.32),
        (-14.5, 6.32), (-14.5, 2.57), (-12.5, 2.57), (-12.5, -5.84)]
PLACE = dict(name="231 Sansome Street", at=[-122.4012829, 37.7924955], angle=8.9,
             group="building", view=[7, 0, 13, 20.12, 36, -84], detail=56,
             replace=[[(12.67, -5.86), (12.67, 6.4), (1.8, 6.4), (1.8, 4.28), (-7.0, 4.28),
                       (-7.0, 6.65), (-14.62, 6.65), (-14.62, 2.57), (-12.4, 2.57), (-12.4, -5.86)]])

ROOF, PARAPET, BASE = 23.65, 25.75, 5.95
FLOOR = 3.48
BRICK, SIDE = brick("9c5847"), brick("94685a")
CREAM, TRIM, SHADE = "e6dcc2", "f0e8d2", "cfc3a6"
GRANITE, BRONZE = "8d8b86", "40362f"
DARK, SHOP = glass("44535a"), glass("4a5558")
MEMBRANE = "dddbd4"
# Facade openings: centre along the front, width, crown height, arched.
DOORS = [(1.95, 2.05, 4.02, True), (6.0, 4.5, 4.3, False), (10.05, 2.15, 4.02, True)]
BAYS = [1.42, 3.75, 6.08, 8.41, 10.74]
LIT = {(0, 3), (1, 0), (1, 1), (2, 4), (3, 2), (4, 1)}
REAR_LIT = {(1, 1), (3, 0), (4, 2)}


def face(m, wall, outer, holes, out, tint):
    """One triangulated wall plane with true openings."""
    points = outer + [p for h in holes for p in h]
    ends = np.cumsum([len(outer)] + [len(h) for h in holes], dtype=np.uint32)
    for i, j, k in earcut.triangulate_float64(np.array(points, dtype=np.float64), ends).reshape(-1, 3):
        a, b, c = (points[n] for n in (i, j, k))
        if (b[0]-a[0])*(c[1]-a[1]) < (b[1]-a[1])*(c[0]-a[0]):
            b, c = c, b
        m.tri(*(wall.pt(*p, out) for p in (a, b, c)), tint)


def reveal(m, wall, path, front, back, tint):
    """Sides of an opening. The path runs clockwise as seen from outside."""
    for a, b in zip(path, path[1:]):
        m.quad(wall.pt(*a, front), wall.pt(*b, front), wall.pt(*b, back), wall.pt(*a, back), tint)


def opening(s, w, top, arched, n):
    """Left jamb, over the head, then down the right jamb."""
    if not arched:
        return [(s-w/2, -.6), (s-w/2, top), (s+w/2, top), (s+w/2, -.6)]
    r = w/2
    return ([(s-r, -.6)] + [(s-r*cos(pi*i/n), top-r+r*sin(pi*i/n)) for i in range(n+1)] + [(s+r, -.6)])


def ground_floor(m, wall):
    L, n, front, back = wall.length, 14 if m.detail else 8, .12, -.42
    path = []
    for d in DOORS:
        path += opening(*d, n)
    outer = [(0, -.6)] + path + [(L, -.6), (L, BASE), (0, BASE)]
    face(m, wall, outer, [], front, ashlar(CREAM))
    for s, w, top, arched in DOORS:
        p = opening(s, w, top, arched, n)
        reveal(m, wall, p, front, back, SHADE)
        face(m, wall, p[::-1], [], back, SHOP)
    # The banking hall lamps and one lantern in the office entrance.
    for s, z in ((4.75, 3.45), (6.0, 3.65), (7.25, 3.45)):
        x, y = wall.xy(s, -.2)
        m.column(x, y, z, .15, .26, window("d9a95f"), 8 if m.detail else 5)
    wall.panel(10.05, 2.98, .78, .4, window("7d705c"), back+.05)
    # Low granite plinth on each pier.
    stops = [0] + [q for s, w, *_ in DOORS for q in (s-w/2, s+w/2)] + [L]
    for a, b in zip(stops[::2], stops[1::2]):
        wall.box((a+b)/2, -.6, b-a, .16, 1.28, GRANITE, front+.03)
    # Entablature, projecting cornice, and the paneled band under the brick.
    wall.box(L/2, 4.72, L, .14, .16, TRIM, front+.04)
    wall.box(L/2, 5.42, L, .62, .3, TRIM, front+.1)
    wall.box(L/2, BASE, L, .34, .18, TRIM, .1)
    if not m.detail:
        return
    wall.box(L/2, 5.3, L, .3, .12, SHADE, front+.06)
    for s, w, top, arched in DOORS:
        if arched:
            r = w/2
            wall.box(s, top-.08, .3, .3, .62, TRIM, front+.1)
            # Raised voussoirs fan out from the springing line.
            for i in range(9):
                if i == 4:
                    continue
                a = pi*(i+.5)/9
                h = [(s+q*cos(b), top-r+q*sin(b)) for q, b in
                     ((r+.03, a-.145), (r+.56, a-.145), (r+.56, a+.145), (r+.03, a+.145))]
                m.quad(*(wall.pt(*q, front+.05) for q in h), TRIM)
            for t in (-r*.42, r*.42):
                wall.box(s+t, 0, .07, .1, top-r+.32, BRONZE, back+.06)
            wall.box(s, 2.78, w, .12, .13, BRONZE, back+.07)
            continue
        wall.box(s, 2.55, w, .12, .16, BRONZE, back+.07)
        for t in (-1.12, 0, 1.12):
            wall.box(s+t, 0, .08, .1, 2.6, BRONZE, back+.06)
        for q in (-1.68, 1.68):
            wall.panel(s+q, .15, 1.02, 2.36, "c9ccc5", back+.04)
        rail = [wall.pt(s+1.75*cos(pi*i/10), 2.68+1.18*sin(pi*i/10), back+.07) for i in range(11)]
        m.rail(rail, .045, BRONZE, 4)
        for t in (-w/2-.12, w/2+.12):
            wall.box(s+t, .68, .2, .1, 4.04, TRIM, front+.04)
    # Horizontal courses on the outer and inner piers.
    for a, b in zip(stops[::2], stops[1::2]):
        for i in range(5):
            wall.box((a+b)/2, 1.12+i*.42, b-a, .05, .045, SHADE, front+.02)
    # Quiet medallions and swag panels, reduced to simple relief.
    for s in (.42, 3.48, 8.52, 11.72):
        wall.box(s, 4.98, .24, .06, .24, SHADE, front+.02)
    for s in (1.95, 10.05):
        wall.box(s, 5.0, .92, .06, .2, SHADE, front+.02)
    for s in BAYS:
        wall.box(s, 5.76, 1.05, .05, .15, SHADE, front+.02)
    for s in (3.42, 8.42):
        wall.panel(s, 1.15, .36, 1.45, BRONZE, front+.07)
    # Blank vertical sign near the north end.
    wall.box(11.72, 6.75, .5, .16, 2.25, "303734", .42)
    wall.box(11.72, 8.8, .08, .7, .08, BRONZE, .22)


def upper_front(m, wall):
    L = wall.length
    w, h = 1.32, 2.16
    rects = [(f, b, s, BASE+.42+f*FLOOR) for f in range(5) for b, s in enumerate(BAYS)]
    outer = [(0, BASE), (L, BASE), (L, ROOF), (0, ROOF)]
    if not m.detail:
        face(m, wall, outer, [], 0, BRICK)
        for f, b, s, z in rects:
            wall.panel(s, z, w, h, window("6a6f69") if (f, b) in LIT else DARK, .05)
            wall.panel(s, z-.16, w+.3, .16, TRIM, .07)
        return
    holes = [[(s-w/2, z), (s-w/2, z+h), (s+w/2, z+h), (s+w/2, z)] for _, _, s, z in rects]
    face(m, wall, outer, holes, 0, BRICK)
    for (f, b, s, z), ring in zip(rects, holes):
        reveal(m, wall, ring+ring[:1], 0, -.26, "80493c")
        wall.panel(s, z, w, h, window("6a6f69") if (f, b) in LIT else DARK, -.24)
        for t in (-w/2+.05, 0, w/2-.05):
            wall.box(s+t, z, .1, .1, h, BRONZE, -.18)
        for q in (0, 1.52, h-.09):
            wall.box(s, z+q, w, .1, .09, BRONZE, -.17)
        if f:
            wall.box(s, z-.16, w+.3, .26, .16, TRIM, .07)
        wall.box(s, z+h-.02, .24, .18, .44, TRIM, .05)


def crown(m, wall):
    """Parapet reaches the surveyed 25.75 m at both detail levels."""
    L = wall.length
    x, y = wall.xy(L/2, -.4)
    m.box(x, y, ROOF, .8, L, PARAPET-ROOF-.2, BRICK, top=False, bottom=False)
    wall.box(L/2, 23.42, L, .2, .24, TRIM, .08)
    wall.box(L/2, 24.12, L, .56, .34, TRIM, .12)
    wall.box(L/2, PARAPET-.2, L, 1.0, .2, TRIM, -.38)
    if m.detail:
        for i in range(17):
            wall.box((i+.5)*L/17, 23.88, .24, .36, .24, SHADE, .12)


def build(m):
    walls = m.walls(PLAN)
    front = walls[0]
    ground_floor(m, front)
    upper_front(m, front)
    crown(m, front)
    # Base returns close the thin projecting ground-floor face at both ends.
    for s in (0, front.length):
        a, b = (front.xy(s, 0), front.xy(s, .12))
        if s:
            a, b = b, a
        m.quad((*a, -.6), (*b, -.6), (*b, BASE), (*a, BASE), CREAM)
    for a, b in list(edges(PLAN))[1:]:
        m.quad((*a, -1.5), (*b, -1.5), (*b, ROOF), (*a, ROOF), SIDE)
    m.cap(PLAN, ROOF, MEMBRANE)
    # Estimated rear windows on the lane-side court.
    rear = walls[9-1]
    for f in range(5):
        z = BASE+.55+f*FLOOR
        for b in range(3):
            s = 1.5+b*2.7
            rear.panel(s, z, 1.2, 1.85, window("6a6f69") if (f, b) in REAR_LIT else DARK, .05)
            if m.detail:
                rear.box(s, z-.12, 1.4, .14, .12, "b7a893", .05)
                rear.box(s, z+.9, 1.2, .06, .08, BRONZE, .07)
    # North elevator house, northwest stair house and their small neighbor.
    m.box(4.45, 4.05, ROOF, 5.3, 4.2, 3.45, "d2cdc1", top="e4e2dc", bottom=False)
    m.box(4.45, 4.05, ROOF+3.45, 2.1, 1.5, .3, metal("b4b5b0"), bottom=False)
    m.box(-10.45, 3.55, ROOF, 5.2, 2.75, 2.5, "c6bdaf", top="9a7167", bottom=False)
    m.box(-4.55, 2.35, ROOF, 1.5, 1.5, 1.6, "cbbfa8", bottom=False)
    for x, y, h in ((3.6, -.4, .75), (8.0, -1.0, .75), (-1.6, -4.1, .6)):
        m.box(x, y, ROOF, .75, .75, h, metal("a9aaa6"), bottom=False)
    if not m.detail:
        return
    m.box(4.0, 1.93, ROOF+.1, .9, .06, 2.05, "77746d")
    m.box(-8.5, 2.15, ROOF+.1, .85, .06, 1.95, "77746d")
    # Low flashing around the open roof edges.
    for a, b in list(edges(PLAN))[1:]:
        w = m.wall(a, b)
        w.box(w.length/2, ROOF, w.length, .22, .16, "c8c6bf", -.11)
    for x, y in ((-7.8, -2.2), (5.8, -3.7), (9.4, 1.7), (-3.0, -1.1)):
        m.column(x, y, ROOF, .13, .5, metal("8f918e"), 7)
