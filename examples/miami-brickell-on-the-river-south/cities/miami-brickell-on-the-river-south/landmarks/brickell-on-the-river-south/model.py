"""Brickell on the River South, 41 SE 5th Street, Miami. Original geometry in metres.

Zero is street grade, 1.9 m above the survey datum. South (-Y) faces SE 5th Street.
Each face uses u along the wall and `out` from the tower's center line.
"""


from art import glass, metal, warm, window

PLACE = dict(
    name="Brickell on the River South",
    at=[-80.191811824, 25.769056781],
    angle=-13.1,
    group="attraction",
    view=[0, 0, 73, 18.0, 60, 68],
    detail=65,
    replace=[[[-21.1, -11.9], [21.1, -11.9], [21.1, 11.9], [11.5, 11.9], [11.5, 12.9],
              [-11.5, 12.9], [-11.5, 11.9], [-21.1, 11.9]]],
    lot=dict(ground=[[-21.3, -12.1], [-9.6, -12.1], [-9.6, -13.9], [9.6, -13.9], [9.6, -12.1], [21.5, -12.1], [21.5, 13.1], [-21.3, 13.1]], surface="plaza"),
)

WHITE = "f0f2ef"
SHADE = "d5dcda"
RAIL = glass("b4e6dc")
PANES = [glass("7cc0b8"), glass("66aca8"), glass("98d0c7"), glass("4f929a")]
GREEN = metal("bcd8c2")
ROOF = "c9cbc4"

STEP = 5.475                                    # loft pitch: two floors
LEVEL = [8.7+STEP*k for k in range(22)]         # measured slab levels
FLOOR = STEP/2
BOWED = {15, 16, 17, 20, 21}                    # long curved balconies
WX, WY, BUMP = 21.1, 11.9, 12.9
DECK, PARAPET = 129.5, 133.9

FACES = {
    "S": lambda u, o: (u, -o),
    "N": lambda u, o: (-u, o),
    "E": lambda u, o: (o, u),
    "W": lambda u, o: (-o, -u),
}


def pane(m, f, u, w, z, h, out, tint):
    p = FACES[f]
    a, b = p(u-w/2, out), p(u+w/2, out)
    m.quad((*a, z), (*b, z), (*b, z+h), (*a, z+h), tint)


def balcony(m, f, path, wall, z):
    """Slab, glass rail and open top along an outline of (u, out) points."""
    p = FACES[f]
    ring = [(path[0][0], wall)]+list(path)+[(path[-1][0], wall)]
    pts = [p(*q) for q in ring]
    for a, b in zip(pts, pts[1:]):
        m.quad((*a, z-.34), (*b, z-.34), (*b, z+.1), (*a, z+.1), WHITE)
        m.quad((*a, z+.1), (*b, z+.1), (*b, z+1.15), (*a, z+1.15), RAIL)
    m.cap(pts, z+.06, SHADE)
    if m.detail:
        m.cap(pts[::-1], z-.34, SHADE)


def bow(half, edge, crown, n):
    return [(half*t, edge+(crown-edge)*(1-t*t)) for t in (2*i/n-1 for i in range(n+1))]


def blade(m, f, u, profile, thick=.5, tint=WHITE):
    """A flat plate standing off the wall. Profile is a counterclockwise (out, z) outline."""
    p = FACES[f]
    sides = [[(*p(u+s*thick/2, o), z) for o, z in profile] for s in (1, -1)]
    n = len(profile)
    for i in range(1, n-1):
        a, b = sides
        m.tri(b[0], b[i], b[i+1], tint)
        m.tri(a[0], a[i+1], a[i], tint)
    a, b = sides
    for i in range(n):
        j = (i+1) % n
        m.quad(a[i], a[j], b[j], b[i], tint)


def occupied(f, floor, bay):
    n = (floor*73+bay*151+ord(f)*37+floor*bay*29+floor*floor*17) % 211
    return n < 25


def bays(f):
    if f in "SN":
        side = [(13.75, 3.9), (18.4, 4.3)]
        inner = [(9.25, 3.5), (5.2, 2.7), (1.95, 2.7)]
        c = BUMP if f == "N" else WY
        return [(s*u, w, WY) for s in (-1, 1) for u, w in side] + \
               [(s*u, w, c) for s in (-1, 1) for u, w in inner]
    return [(s*u, w, WX) for s in (-1, 1) for u, w in ((10.3, 2.3), (6.6, 1.25), (1.7, 1.7))]


def facade(m, f):
    kinds = bays(f)
    first = 0
    for i, (u, w, o) in enumerate(kinds):
        if not m.detail:
            pane(m, f, u, w, 8.9, 120.0, o+.03, PANES[i % 2])
        for j in range(first, 44):
            z = LEVEL[0]+FLOOR*j+.2
            on = occupied(f, j, i)
            if on or m.detail:
                tint = window(("9aa690", "a5a78e", "8f9f90")[(i+j) % 3]) if on else PANES[(i*5+j*3+j//4) % 4]
                pane(m, f, u, w, z, 2.15, o+.06, tint)
        if m.detail and w > 2:
            for k in range(1, 3):
                pane(m, f, u-w/2+w*k/3, .1, 8.9, 120.0, o+.1, WHITE)


def long_balconies(m, f):
    north = f == "N"
    centre, wall = (14.8, BUMP) if north else (13.55, WY)
    for k, z in enumerate(LEVEL):
        if north and k < 5:                     # the shared garage stands against these floors
            continue
        if not (m.detail or north or k in BOWED):
            balcony(m, f, [(-20.7, 13.55), (20.7, 13.55)], WY, z)
            continue
        if k in BOWED:
            crown = 16.25 if north else 14.95
            balcony(m, f, bow(11.4, 14.7 if north else 13.55, crown, 8 if m.detail else 4), wall, z)
        elif m.detail and k < 15:
            balcony(m, f, [(-11.4, centre), (-7.4, centre)], wall, z)
            balcony(m, f, [(-6.6, centre), (6.6, centre)], wall, z)
            balcony(m, f, [(7.4, centre), (11.4, centre)], wall, z)
        else:
            balcony(m, f, [(-11.4, centre), (11.4, centre)], wall, z)
        for s in (-1, 1):
            balcony(m, f, [(s*16.3-4.4, 13.55), (s*16.3+4.4, 13.55)], WY, z)
            if m.detail:                        # raked privacy screens between terraces
                p = FACES[f]
                a, b, c = (*p(s*16, WY), z+.1), (*p(s*16, 13.4), z+.1), (*p(s*16, WY), z+2.3)
                m.tri(a, b, c, WHITE)
                m.tri(a, c, b, WHITE)
        if m.detail and (k < 15 or k in (17, 18, 19)):
            for u in ((-5, 5) if north else (0,) if k < 15 else (-3.5, 3.5)):
                w = 1.9 if north or k >= 15 else 2.6
                o = 14.5 if north else 13.7
                balcony(m, f, [(u-w, o), (u+w, o)], wall, z+FLOOR)


def end_balconies(m, f):
    for k, z in enumerate(LEVEL):
        if k in BOWED:
            balcony(m, f, bow(7.5, 21.9, 23.65, 8 if m.detail else 4), WX, z)
        else:
            balcony(m, f, bow(2.9, 22.65, 23.05, 2 if m.detail else 1), WX, z)
        if k < 4:
            balcony(m, f, bow(2.9, 22.65, 23.05, 2 if m.detail else 1), WX, z+FLOOR)
        if k in (20, 21):
            balcony(m, f, bow(7.5, 21.9, 23.65, 8 if m.detail else 4), WX, z+FLOOR)


def crown(m):
    m.cap([(-WX, -WY), (WX, -WY), (WX, WY), (-WX, WY)], DECK, ROOF)
    # Parapets. The center of each side stands higher.
    for s in (-1, 1):
        for x, w in ((-14, 14.2), (14, 14.2)):
            m.box(x, s*(WY-.25), DECK-.6, w, .5, PARAPET-DECK+.6, WHITE, bottom=False)
        y = 12.65 if s > 0 else -(WY-.25)
        m.box(0, y, DECK-.6, 14.2, .5, 135.7-DECK+.6, WHITE)
        m.box(0, s*(abs(y)+1.05), DECK-.5, 6, 1.6, 3.9, WHITE)
        m.box(s*(WX-.25), 0, DECK-.6, .5, 23.8, PARAPET-DECK+.6, WHITE, bottom=False)
        m.box(s*(WX-.25), 0, PARAPET, .56, 6.8, 135.7-PARAPET, WHITE, bottom=False)
    m.box(0, 12.15, DECK-.6, 23, 1.5, .8, ROOF, bottom=False)
    # Tall blades run back from the edge to the raised roof.
    for f, reach in (("N", (14.6, 14.6, 16.1, 16.85)), ("S", (12.95, 12.95, 14.4, 15.8))):
        for u, o, top, foot in ((16, reach[0], 134.5, 126.2), (11.45, reach[1], 134.5, 126.2),
                                (7, reach[2], 136.3, 122), (0, reach[3], 137.5, 122)):
            wall = BUMP if f == "N" and u < 11.5 else WY
            blend = wall+(o-wall)*.45
            for s in ((-1, 1) if u else (1,)):
                inner = 6.7 if u > 11.3 else 7.9
                blade(m, f, s*u, [(inner, DECK), (wall-.1, DECK-.1), (wall-.1, foot), (blend, foot+2.6), (o, top-3.2), (o, top), (inner, top)])
    for f in "EW":
        for u, o, top in ((7.5, 22.6, 134.5), (3.35, 22.9, 136.3), (0, 23.4, 137.5)):
            for s in ((-1, 1) if u else (1,)):
                blade(m, f, s*u, [(17, DECK), (WX-.1, DECK-.1), (WX-.1, 125.8), (21.6, 128.4),
                                  (o, top-3.2), (o, top), (17, top)])


def arc(x):
    return 141.65-3.0*(x/17)**2


def dome(m):
    """Pale green barrel roof with two open equipment wells and a spire."""
    hy, wy, floor = 6.7, 3.75, 132.8
    xs = [-17, -14.6, -10.5, -6.35, -3.2, 0, 3.2, 6.35, 10.5, 14.6, 17]
    for a, b in zip(xs, xs[1:]):
        za, zb = arc(a), arc(b)
        well = 6.3 < abs((a+b)/2) < 14.6
        for y1, y2 in (((-hy-.3, -wy), (wy, hy+.3)) if well else ((-hy-.3, hy+.3),)):
            m.quad((a, y1, za), (b, y1, zb), (b, y2, zb), (a, y2, za), GREEN)
        for s in (-1, 1):
            p, q = ((a, za), (b, zb)) if s < 0 else ((b, zb), (a, za))
            y, e = s*hy, s*(hy+.3)
            m.quad((p[0], y, DECK), (q[0], y, DECK), (q[0], y, q[1]-.5), (p[0], y, p[1]-.5), WHITE)
            m.quad((p[0], e, p[1]-.55), (q[0], e, q[1]-.55), (q[0], e, q[1]), (p[0], e, p[1]), GREEN)
            if well:
                y = s*wy
                m.quad((q[0], y, floor), (p[0], y, floor), (p[0], y, p[1]), (q[0], y, q[1]), SHADE)
    for s in (-1, 1):
        x = 17*s
        m.quad((x, -s*hy, DECK), (x, s*hy, DECK), (x, s*hy, arc(17)), (x, -s*hy, arc(17)), WHITE)
        for x, d in ((6.35*s, s), (14.6*s, -s)):
            m.quad((x, -d*wy, floor), (x, d*wy, floor), (x, d*wy, arc(x)), (x, -d*wy, arc(x)), SHADE)
        m.quad((10.475*s-4.125, -wy, floor), (10.475*s+4.125, -wy, floor),
               (10.475*s+4.125, wy, floor), (10.475*s-4.125, wy, floor), "9ea39f")
        m.box(12.9*s, 0, floor, 2.8, 4, 3.0, "b5b2a4", bottom=False)
        if m.detail:
            for y in (-1.9, 1.9):
                m.box(8.4*s, y, floor, 2.4, 2.4, 1.2, metal("a9afac"), bottom=False)
        # Lower shoulders along the middle of both long sides.
        m.box(0, s*7.35, DECK, 21.6, 1.3, 139.5-DECK, WHITE, top=GREEN, bottom=False)
    m.box(0, 0, 141.3, 4.2, 4.2, 1.4, WHITE, top=False, bottom=False)
    m.prism([(-2.4, -2.4), (2.4, -2.4), (2.4, 2.4), (-2.4, 2.4)], 142.6, 143.7, GREEN,
            roof=[(-.55, -.55), (.55, -.55), (.55, .55), (-.55, .55)])
    m.column(0, 0, 143.7, .42, 1.7, WHITE, 8, .3)
    m.column(0, 0, 145.4, .2, 4.0, metal("dfe5e4"), 6, .07)


def base(m):
    # Lobby glass below the first terrace, with a flat entrance canopy.
    for f, half in (("S", WX), ("E", WY), ("W", WY)):
        o = WY if f == "S" else WX
        n = 9 if f == "S" else 5
        w = 2*half/n
        for i in range(n):
            u = -half+w*(i+.5)
            pane(m, f, u, w-1.0, .4, 4.2, o+.05, warm("f2cf9c") if f == "S" and 3 <= i <= 5 else PANES[3])
            if m.detail:
                pane(m, f, u, w-1.0, 5.6, 2.3, o+.05, PANES[i % 3])
    m.box(0, -12.85, 4.8, 18, 1.9, .5, WHITE)
    for x in (-8.4, -2.8, 2.8, 8.4):
        m.box(x, -13.4, 0, .5, .5, 4.8, WHITE, top=False, bottom=False)


def build(m):
    ring = [(-WX, -WY), (WX, -WY), (WX, WY), (11.5, WY), (11.5, BUMP), (-11.5, BUMP), (-11.5, WY), (-WX, WY)]
    m.prism(ring, 0, DECK-.02, WHITE, cap=False)
    for f in FACES:
        facade(m, f)
    for f in "SN":
        long_balconies(m, f)
        c = BUMP if f == "N" else WY
        for u, o in ((-7, 15.0 if f == "N" else 13.85), (0, 15.6 if f == "N" else 14.5),
                     (7, 15.0 if f == "N" else 13.85)):
            blade(m, f, u, [(c-.1, 118.2), (c-.1, 85.6), (o, 89.6), (o, 118.2)], .42)
    for f in "EW":
        end_balconies(m, f)
    crown(m)
    dome(m)
    base(m)
