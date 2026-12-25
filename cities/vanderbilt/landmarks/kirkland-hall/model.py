"""Kirkland Hall. Local x points out of the northeast front, y along it to the northwest.

Plan, roof planes and tower stages follow USGS lidar. Openings, stringcourse
heights, porch and buttress profiles are original simplified interpretations.
"""
from math import pi, hypot
from art import ashlar, brick, brass, glass, metal, standing_seam, window, edges, rectangle

PLACE = dict(name="Kirkland Hall", at=[-86.80263328979444, 36.14817226600649],
             angle=31.25, group="attraction", view=[-3, 8, 21, 18.75, 58, 212],
             detail=52, replace=[])

BRICK = brick("a65f49")
SHADE = brick("8c4e3e")
STONE = ashlar("d9d1bf")
TRIM = "e3dccb"
BASE = ashlar("bdb4a2")
ROOF = "a9aaa6"
GREEN = standing_seam("86a99b")
DARK = glass("2a3639")
ROOM = window("8a6840")
DOOR = "4c3528"

ROOF_Z, CRENEL, MERLON = 19.5, 20.6, 21.25
MAIN = [(-15, -16.45), (2.6, -16.45), (2.6, 2.1), (7.95, 2.1), (7.95, 19.8), (3.8, 19.8),
        (3.8, 25.75), (2.6, 25.75), (2.6, 37.75), (-15, 37.75), (-15, 19.8), (-33.2, 19.8),
        (-33.2, 2.1), (-15, 2.1)]
TX, TY = .38, -.16


def offset(ring, d):
    """Move the edges of a counterclockwise right-angled ring outward by d."""
    out = []
    for i, (x, y) in enumerate(ring):
        px, py = ring[i-1]
        nx, ny = ring[(i+1) % len(ring)]
        a, b = (x-px, y-py), (nx-x, ny-y)
        la, lb = hypot(*a), hypot(*b)
        out.append((x+d*(a[1]/la+b[1]/lb), y-d*(a[0]/la+b[0]/lb)))
    return out


def belt(m, ring, z, top, out, paint):
    """A projecting course with exposed soffit and weathering."""
    o = offset(ring, out)
    m.sides(o, z, o, top, paint)
    m.sides(o, top, ring, top+out*.5, paint)
    if m.detail:
        m.sides(ring, z, o, z, paint)


def head(w, spring, rise):
    return [(-w/2, spring), (-w*.36, spring+rise*.55), (0, spring+rise),
            (w*.36, spring+rise*.55), (w/2, spring)]


def lancet(m, wall, s, z, w, h, paint, out, rise):
    """A pointed panel on a wall."""
    top = head(w, z+h-rise, rise)[::-1]
    p = [(-w/2, z), (w/2, z)] + (top if m.detail else top[::2])
    q = [wall.pt(s+a, b, out) for a, b in p]
    for i in range(1, len(q)-1):
        m.tri(q[0], q[i], q[i+1], paint)


def opening(m, wall, s, z, w, h, lit, rise=.55, flat=False):
    paint = ROOM if lit else DARK
    if flat:
        if m.detail:
            wall.panel(s, z-.15, w+.34, h+.35, TRIM, .05)
        wall.panel(s, z, w, h, paint, .1)
    else:
        lancet(m, wall, s, z-.16, w+.42, h+.4, TRIM, .05, rise+.1)
        lancet(m, wall, s, z, w, h, paint, .1, rise)
    if m.detail:
        wall.panel(s, z, .1, h-.04, TRIM, .15)
        wall.panel(s, z+h*.56, w, .1, TRIM, .15)


def occupied(edge, floor, bay):
    return (edge*37+floor*19+bay*23+edge*floor*5) % 9 in (0, 4)


def bays(m, wall, edge, groups, skip=()):
    """Three arched storeys over a rusticated basement."""
    places = []
    for s, pair in groups:
        places += [s-.95, s+.95] if pair else [s]
    for i, s in enumerate(places):
        for floor, (z, h, rise) in enumerate(((1.75, 1.6, 0), (4.95, 3.2, .62),
                                              (9.65, 3.05, .62), (14.55, 2.4, .45))):
            if (floor, i) not in skip:
                opening(m, wall, s, z, 1.18, h, occupied(edge, floor, i), rise, floor == 0)


def buttress(m, wall, s):
    for z, top, depth, paint in ((-1.2, 3.9, 1.0, BASE), (3.9, 8.7, .78, BRICK),
                                 (8.7, 12.6, .5, BRICK)):
        wall.box(s, z, 1.0, depth, top-z, paint, depth/2, False)
        a, b, c, d = (wall.pt(s-.58, top, 0), wall.pt(s-.58, top, depth+.06),
                      wall.pt(s+.58, top, depth+.06), wall.pt(s+.58, top, 0))
        up = lambda p: (p[0], p[1], top+.75)
        m.quad(b, c, up(d), up(a), STONE)
        m.tri(a, b, up(a), STONE)
        m.tri(c, d, up(d), STONE)


def merlons(m, wall, pitch=1.75, gap=None):
    n = max(1, round(wall.length/pitch))
    for i in range(n+1):
        s = i*wall.length/n
        s = min(max(s, .25), wall.length-.25)
        x, y = wall.xy(s, -.15)
        if abs(x-TX) < 3.4 and abs(y-TY) < 3.4 or gap and gap[0] < s < gap[1]:
            continue
        x, y = wall.xy(s, -.14)
        m.box(x, y, CRENEL, 1.0, .72, MERLON-CRENEL, STONE, wall.angle, bottom=False)


def crest(m, wall, s, top):
    """The raised centrepiece of a front."""
    for w, z in ((4.6, 21.3), (3.0, top-.45), (1.3, top)):
        wall.box(s, CRENEL, w, .6+.04*(5-w), z-CRENEL, STONE, -.14)


def stair(m, path, top, width):
    """A winding flight between low stone cheeks, descending along path."""
    pts, count = [], 20 if m.detail else 5
    legs = [hypot(b[0]-a[0], b[1]-a[1]) for a, b in zip(path, path[1:])]
    for i in range(count+1):
        d = sum(legs)*i/count
        for (a, b), leg in zip(zip(path, path[1:]), legs):
            if d <= leg+1e-6:
                pts.append((a[0]+(b[0]-a[0])*d/leg, a[1]+(b[1]-a[1])*d/leg))
                break
            d -= leg
    left, right = [], []
    for i, p in enumerate(pts):
        a, b = pts[max(0, i-1)], pts[min(count, i+1)]
        l = hypot(b[0]-a[0], b[1]-a[1])
        nx, ny = -(b[1]-a[1])/l, (b[0]-a[0])/l
        left.append((p[0]+nx*width/2, p[1]+ny*width/2))
        right.append((p[0]-nx*width/2, p[1]-ny*width/2))
    for i in range(count):
        z = top*(1-(i+1)/(count+1))
        ring = [right[i], right[i+1], left[i+1], left[i]]
        m.prism(ring, -.4, z, STONE)
        for side in (left, right):
            cx, cy = (side[i][0]+side[i+1][0])/2, (side[i][1]+side[i+1][1])/2
            q = lambda p, k: (p[0]+(cx-pts[i][0])*k, p[1]+(cy-pts[i][1])*k)
            r = [q(side[i], 0), q(side[i+1], 0), q(side[i+1], .24), q(side[i], .24)]
            z0, z1 = top*(1-i/count)+.5, top*(1-(i+1)/count)+.5
            tops = [z0, z1, z1, z0]
            if side is left:
                r = [side[i], q(side[i], .24), q(side[i+1], .24), side[i+1]]
                tops = [z0, z0, z1, z1]
            hi = [(*p, t) for p, t in zip(r, tops)]
            lo = [(*p, -.4) for p in r]
            for (a, b), (c, d) in zip(edges(lo), edges(hi)):
                m.quad(a, b, d, c, STONE)
            m.quad(*hi, STONE)


def porch(m, y):
    """Gabled Gothic entrance at the head of the broad front stair."""
    x0, x1, floor = 7.95, 9.35, 3.65
    m.box((x0+x1+.3)/2, y, -.6, x1-x0+.3, 5.5, floor+.6, BASE, top=STONE)
    inner = [(-1.35, floor), (-1.35, 6.5), (-.95, 7.5), (0, 8.35), (.95, 7.5), (1.35, 6.5), (1.35, floor)]
    outer = [(-2.15, floor), (-2.15, 7.0), (-1.45, 8.5), (0, 10.9), (1.45, 8.5), (2.15, 7.0), (2.15, floor)]
    P = lambda x, p: (x, y+p[0], p[1])
    for i in range(6):
        a, b, c, d = inner[i], inner[i+1], outer[i+1], outer[i]
        m.quad(P(x1, a), P(x1, b), P(x1, c), P(x1, d), STONE)
        m.quad(P(x1, d), P(x1, c), P(x0, c), P(x0, d), STONE)
        m.quad(P(x0, a), P(x0, b), P(x1, b), P(x1, a), STONE)
    door = [P(x0+.12, p) for p in inner]
    for i in range(1, 6):
        m.tri(door[0], door[i+1], door[i], DOOR)
    for side in (-1, 1):
        m.box(x1-.25, y+side*2.4, floor, .75, .75, 5.0, STONE, bottom=False)
        m.column(x1-.25, y+side*2.4, floor+5, .5, 1.9, STONE, 4, 0, phase=pi/4)
    if m.detail:
        m.quad((x0+.17, y-.95, 7.2), (x0+.17, y+.95, 7.2), (x0+.17, y+.5, 7.75), (x0+.17, y-.5, 7.75), ROOM)
        m.box(x0+.16, y, floor, .06, .08, 3.4, TRIM, bottom=False)
        m.column(x1-.35, y, 10.7, .22, .9, STONE, 4, 0, phase=pi/4)
    # Straight flight, 3.65 m down to the entrance plaza.
    run0, run1, half = x1+.3, 16.3, 2.45
    n = 20 if m.detail else 5
    for i in range(n):
        a, b = run0+(run1-run0)*i/n, run0+(run1-run0)*(i+1)/n
        m.box((a+b)/2, y, -.4, b-a, 2*half, floor*(1-(i+1)/(n+1))+.4, STONE, bottom=False)
    for side in (-1, 1):
        ya, yb = sorted((y+side*half, y+side*(half+.5)))
        lo = [(run0-.3, ya), (run1+.2, ya), (run1+.2, yb), (run0-.3, yb)]
        tops = [floor+.7, .75, .75, floor+.7]
        for i in range(4):
            j = (i+1) % 4
            m.quad((*lo[i], -.5), (*lo[j], -.5), (*lo[j], tops[j]), (*lo[i], tops[i]), BASE)
        m.quad(*[(*p, t) for p, t in zip(lo, tops)], TRIM)


def tower(m):
    sq = lambda r: rectangle(TX, TY, 2*r, 2*r)
    m.prism(sq(3.04), -1.2, 3.8, BASE, cap=False)
    m.prism(sq(3.04), 3.8, 16.3, BRICK, cap=False, roof=sq(3.0))
    m.prism(sq(3.1), 16.3, 17.2, STONE)
    m.prism(sq(3.0), 17.2, 39, BRICK, cap=False, roof=sq(2.86))
    belt(m, sq(2.9), 39, 39.7, .48, STONE)
    m.prism(sq(2.92), 39.7, 40.6, STONE)
    m.prism(sq(2.78), 40.6, 44.9, BRICK, cap=False)
    m.prism(sq(2.8), 44.9, 48.3, STONE, cap=False)
    m.prism(sq(2.8), 48.3, 48.8, STONE, cap=False, roof=sq(3.38))
    m.prism(sq(3.38), 48.8, 49.2, STONE, cap=False)
    m.prism(sq(3.38), 49.2, 49.5, STONE, cap=False, roof=sq(3.06))
    outer, inner = sq(3.06), sq(2.45)
    m.sides(outer, 49.5, outer, 51.4, STONE)
    m.cap(outer, 51.4, STONE, [inner[::-1]])
    m.sides(inner[::-1], 50.6, inner[::-1], 51.4, STONE)
    m.cap(inner, 50.6, ROOF)
    for wall in m.walls(outer):
        for f in (.075, .36, .64, .925):
            wall.box(f*wall.length, 51.4, .92, .62, .8, STONE, -.29)
    for i, wall in enumerate(m.walls(sq(2.8))):
        mid = wall.length/2
        lancet(m, wall, mid, 40.65, 1.95, 6.35, TRIM, .06, 1.25)
        lancet(m, wall, mid, 40.95, 1.45, 5.75, "59605e", .11, 1.0)
        if m.detail:
            for k in range(13):
                wall.panel(mid, 41.1+k*.36, 1.38, .16, "d2cdbf", .17)
            for s in (.75, wall.length-.75):
                wall.panel(s, 46.1, .5, .75, "c8bfaa", .06)
            for k in range(13):
                wall.box((k+.5)*wall.length/13, 48.02, .2, .22, .28, TRIM, .11)
    for i, wall in enumerate(m.walls(sq(2.93))):
        mid = wall.length/2
        # Recessed central shaft panel stops below the clock.
        for side in (-1, 1):
            wall.panel(mid+side*1.18, 19.4, .2, 16.2, SHADE, .11)
        if m.detail:
            wall.clock(mid, 37.0, 1.18, .12, "2c3835", brass("c6a45b"), 10, 9)
            for z in (24.5, 30.5):
                wall.panel(mid, z, .22, 1.3, DARK, .11)
        else:
            points = [wall.pt(mid+x, 37+y, .14) for x, y in
                      ((0, -1.2), (.85, -.85), (1.2, 0), (.85, .85), (0, 1.2), (-.85, .85), (-1.2, 0), (-.85, -.85))]
            for k in range(1, 7):
                m.tri(points[0], points[k], points[k+1], "2c3835")
    front = m.walls(sq(3.04))[1]
    lancet(m, front, 3.04, 9.3, 1.0, 5.6, TRIM, .06, .6)
    lancet(m, front, 3.04, 9.5, .62, 5.1, DARK, .1, .45)


def rear(m):
    """Later brick block closing the southwest end, with its own copper gable."""
    y0, y1, yc, eave, ridge = 4.1, 17.75, 10.92, 18.0, 20.85
    x0, x1 = -36.95, -33.2
    for a, b in (((x1, y1), (x0, y1)), ((x0, y0), (x1, y0))):
        m.quad((*a, -1), (*b, -1), (*b, eave), (*a, eave), BRICK)
    m.quad((x0, y1, -1), (x0, y0, -1), (x0, y0, eave), (x0, y1, eave), BRICK)
    m.tri((x0, y1, eave), (x0, y0, eave), (x0, yc, ridge), BRICK)
    m.quad((x0-.2, y0-.2, eave-.05), (x1, y0-.2, eave-.05), (x1, yc, ridge+.05), (x0-.2, yc, ridge+.05), GREEN)
    m.quad((x1, y1+.2, eave-.05), (x0-.2, y1+.2, eave-.05), (x0-.2, yc, ridge+.05), (x1, yc, ridge+.05), GREEN)
    wall = m.wall((x0, y1), (x0, y0))
    mid = wall.length/2
    wall.box(mid, 8.5, wall.length, .16, .3, TRIM, .08)
    lancet(m, wall, mid, 9.2, 2.7, 6.8, TRIM, .06, 1.9)
    lancet(m, wall, mid, 9.5, 2.1, 6.1, DARK, .11, 1.6)
    wall.panel(mid, 1.2, 3.3, 5.0, TRIM, .06)
    wall.panel(mid, 1.2, 2.3, 4.3, DARK, .11)
    if m.detail:
        wall.panel(mid, 9.5, .13, 6.0, TRIM, .16)
        wall.panel(mid, 12.2, 2.1, .35, TRIM, .16)
        wall.panel(mid, 1.2, .1, 4.3, TRIM, .16)


def build(m):
    for z, top, paint in ((-1.2, 3.8, BASE), (3.8, 13.3, BRICK), (13.3, 14.1, STONE),
                          (14.1, 16.35, BRICK), (16.35, CRENEL, STONE)):
        m.sides(MAIN, z, MAIN, top, paint)
    belt(m, MAIN, 13.35, 13.95, .13, STONE)
    belt(m, MAIN, 18.75, 19.2, .25, STONE)
    if m.detail:
        belt(m, MAIN, 3.75, 4.0, .12, STONE)
        belt(m, MAIN, 8.75, 8.95, .09, STONE)
    inner = offset(MAIN, -.6)
    m.cap(MAIN, CRENEL, STONE, [inner[::-1]])
    m.sides(inner[::-1], ROOF_Z, inner[::-1], CRENEL, STONE)
    m.cap(inner, ROOF_Z, ROOF)

    w = m.walls(MAIN)
    end = [(3.0, 0), (8.8, 1), (14.6, 0)]
    bays(m, w[0], 1, end)
    bays(m, w[1], 2, [(2.4, 0), (6.6, 1), (11.0, 0)])
    # Portal takes the central pair's place at the two lower levels.
    bays(m, w[3], 3, [(3.0, 1), (8.85, 1), (14.7, 1)], skip={(0, 2), (0, 3), (1, 2), (1, 3)})
    bays(m, w[5], 4, [(3.2, 0)], skip={(0, 0), (1, 0)})
    bays(m, w[7], 5, [(2.1, 0), (6.1, 1), (10.1, 0)])
    bays(m, w[8], 6, end)
    bays(m, w[9], 7, [(2.6, 0), (6.7, 1), (11.0, 0), (15.2, 1)])
    bays(m, w[13], 8, [(3.3, 1), (7.5, 0), (11.8, 1), (15.9, 0)])
    # Tall pointed hall windows on both flanks of the rear wing.
    for k in (10, 12):
        for i, s in enumerate((3.4, 9.1, 14.8)):
            for t in (-.95, .95):
                opening(m, w[k], s+t, 1.75, 1.18, 1.6, False, 0, True)
                opening(m, w[k], s+t, 4.95, 1.18, 3.2, occupied(k, 1, i), .62)
            opening(m, w[k], s, 9.7, 2.5, 6.9, occupied(k, 2, i), 1.8)
    for k, side in ((0, 1), (1, 0), (3, 2), (7, 1), (8, 2), (9, 0), (10, 1), (12, 0)):
        if side in (0, 2):
            buttress(m, w[k], .55)
        if side in (1, 2):
            buttress(m, w[k], w[k].length-.55)
    buttress(m, w[0], .55)

    for k, wall in enumerate(w):
        if k == 11:
            continue
        mid = wall.length/2
        merlons(m, wall, gap=(mid-2.7, mid+2.7) if k in (0, 3, 8) else None)
    crest(m, w[0], w[0].length/2, 22.4)
    crest(m, w[8], w[8].length/2, 22.4)
    crest(m, w[3], w[3].length/2, 22.4)
    # Rear parapet climbs over the gable to a broad surveyed crest.
    wall, n = w[11], 23
    for i in range(n):
        x, y = wall.xy(wall.length*(i+.5)/n, -.3)
        d = abs(y-10.95)
        top = 24.55 if d < .5 else 24.3 if d < 1.3 else max(21.5, 24.23-.41*d)-(.7 if i % 2 == 0 else 0)
        m.box(x, y, CRENEL-.05, wall.length/n, .6, top-CRENEL+.05, STONE, wall.angle, bottom=False)

    # Low deck and copper gable above the former hall.
    x0, x1, yc = -32.6, -2.75, 10.92
    m.box((x0+x1)/2, yc, ROOF_Z, x1-x0, 16.4, .55, "c0c0b8", bottom=False)
    ya, yb, eave, ridge = 4.35, 17.5, 20.08, 22.8
    m.quad((x0, ya, eave), (x1, ya, eave), (x1, yc, ridge), (x0, yc, ridge), GREEN)
    m.quad((x1, yb, eave), (x0, yb, eave), (x0, yc, ridge), (x1, yc, ridge), GREEN)
    m.tri((x1, ya, eave), (x1, yb, eave), (x1, yc, ridge), "77756d")
    for y in (1.95, 19.95):
        m.box(-9, y, ROOF_Z, 1.55, 1.55, 2.25, STONE, bottom=False)
    if m.detail:
        m.beam((x0, yc, ridge+.03), (x1, yc, ridge+.03), .1, "6f9d90")
        for y in (8.9, 12.95):
            m.box(x1+.04, y, 20.35, .08, 1.0, .55, DARK, bottom=False)

    tower(m)
    rear(m)
    porch(m, 10.95)
    # Matching curved stairs reach the raised side doors.
    m.box(4.95, .1, -.4, 3.1, 4.0, 4.2, BASE, top=STONE, bottom=False)
    stair(m, [(5.3, -1.8), (5.45, -3.4), (6.1, -4.9), (7.3, -5.8), (9.0, -6.1)], 3.8, 2.0)
    m.box(5.2, 22.1, -.4, 2.8, 4.6, 4.2, BASE, top=STONE, bottom=False)
    stair(m, [(5.45, 24.4), (5.6, 25.6), (6.3, 26.7), (7.5, 27.35), (9.1, 27.5)], 3.8, 2.0)
    lancet(m, w[5], 3.2, 3.8, 2.5, 4.2, TRIM, .06, 1.2)
    lancet(m, w[5], 3.2, 3.8, 1.75, 3.6, DOOR, .11, .95)
    for x, y in ((10.2, 7.4), (10.2, 14.5)):
        m.light(x, y, 4.6, 7, "ffbf84")
