"""360 Beacon Street, the southeast of four matching 1926-27 brick apartment houses.

Local +X runs along Beacon Street, -Y faces it. The outline and the three roof
levels come from Boston's 3D survey. Openings and trim are drawn by eye.
"""
from math import acos, asin, cos, pi, radians, sin
from art import Wall, ashlar, brick, glass, metal, rectangle, window

PLACE = dict(name="360 Beacon Street", at=[-71.0848506, 42.3523341], angle=19.42,
             group="building", view=[0, -2, 7, 19.35, 56, 8], detail=52,
             replace=[[.1, .3, 9, 9]])

# Survey outline, metres
W, E, S, N = -9.08, 9.28, -8.16, 8.85
NX, NY = 7.09, 6.0                    # rear notch beside the neighbour
BAYS = (-6.2, 6.1)                    # centres of the two bowed bays
HALF, BOW = 2.3, 1.1
R = (HALF**2+BOW**2)/(2*BOW)
CY = S-BOW+R
CORNICE, PARAPET, TOP = 13.5, 14.4, 17.8

BRICK = brick("946457")
STONE = ashlar("c6bba5")
TRIM = "c5baa4"
IRON = metal("22272b")
FRAME = "1f262b"
COPPER = metal("9bb0a8")
ROOF = "a8a8a4"
DARK = (glass("52697a"), glass("475e70"), glass("5f7583"))
LIT = window("ffd193")
# Occupied rooms: facade * 100 + floor * 10 + bay
ROOMS = {5, 12, 21, 26, 34, 110, 123, 131, 214, 222, 230, 320}


def outline(e, n):
    """The footprint grown by e, except along the shared east wall."""
    r, front = R+e, S-e
    ring = [(W-e, front)]
    for x in BAYS:
        a = acos((CY-front)/r)
        ring += [(x+r*sin(-a+2*a*i/n), CY-r*cos(-a+2*a*i/n)) for i in range(n+1)]
    return ring+[(E, front), (E, NY+e), (NX+e, NY+e), (NX+e, N+e), (W-e, N+e)]


def opening(m, w, s, z, wide, high, seed, cols=3, rows=4, sill=True):
    """One painted sash. The same rooms are lit in both levels of detail."""
    w.panel(s, z-.08, wide+.3, high+.18, FRAME, .06)
    paint = LIT if seed in ROOMS else DARK[(seed*7+seed//10) % 3]
    w.panel(s, z+.04, wide, high-.06, paint, .11)
    if not m.detail:
        return
    for i in range(1, cols):
        w.panel(s-wide/2+wide*i/cols, z+.04, .035, high-.06, FRAME, .15)
    for i in range(1, rows):
        w.panel(s, z+high*i/rows-.02, wide, .09 if i == rows//2 else .035, FRAME, .15)
    if sill:
        w.box(s, z-.2, wide+.42, .2, .12, TRIM, .08)


def lintel(m, w, s, z, wide):
    w.panel(s, z, wide+.6, .3, TRIM, .09)
    if m.detail:
        for d in (-wide/2-.16, 0, wide/2+.16):
            w.panel(s+d, z+.08, .15, .14, "b7ad98", .13)


def keystone(w, s, z):
    w.panel(s, z, .24, .32, TRIM, .09)


def balcony(m, w, s, z, wide):
    w.box(s, z, wide, .56, .1, IRON, .34)
    corners = [(s-wide/2, .06), (s-wide/2, .6), (s+wide/2, .6), (s+wide/2, .06)]
    path = [w.pt(u, z+.92, d) for u, d in corners]
    if not m.detail:
        w.panel(s, z+.84, wide, .1, IRON, .6)
        return
    m.rail(path, .035, IRON, 4)
    m.rail([(x, y, z+.5) for x, y, _ in path], .018, IRON, 3)
    n = round(wide/.17)
    for i in range(n+1):
        u = s-wide/2+wide*i/n
        # The bars belly outward below the handrail.
        m.beam(w.pt(u, z+.1, .6), w.pt(u, z+.4, .7), .014, IRON, 3)
        m.beam(w.pt(u, z+.4, .7), w.pt(u, z+.92, .6), .014, IRON, 3)


def bay_faces(m):
    """Flat chords carrying the two window stacks of each bow."""
    for b, x in enumerate(BAYS):
        for k, a in enumerate((radians(-25), radians(25))):
            c = (x+R*sin(a), CY-R*cos(a))
            t = (cos(a), sin(a))
            yield b*5+k, Wall(m, (c[0]-t[0], c[1]-t[1]), (c[0]+t[0], c[1]+t[1]))


def front(m):
    for j, w in bay_faces(m):
        opening(m, w, 1, .75, .85, 1.35, j, 2, 2, False)
        opening(m, w, 1, 4.12, 1.12, 2.15, 10+j)
        lintel(m, w, 1, 6.34, 1.12)
        opening(m, w, 1, 7.4, 1.12, 2.65, 20+j, 3, 6, False)
        lintel(m, w, 1, 10.12, 1.12)
        balcony(m, w, 1, 7.2, 1.5)
        opening(m, w, 1, 11.02, 1.12, 1.55, 30+j)
        keystone(w, 1, 12.6)

    w = m.wall((W, S), (E, S))
    mid = (BAYS[0]+BAYS[1])/2-W
    for i, d in enumerate((-2.25, 0, 2.25)):
        s = mid+d
        if i != 1:
            opening(m, w, s, .75, .85, 1.35, 2+i, 2, 2, False)
            opening(m, w, s, 7.92, 1.0, 2.0, 22+i)
            w.panel(s, 7.2, 1.08, .6, TRIM, .07)
            disk = [w.pt(s+.29*cos(2*pi*k/12), 10.44+.29*sin(2*pi*k/12), .1) for k in range(12)]
            for k in range(1, 11):
                m.tri(disk[0], disk[k], disk[k+1], TRIM)
        opening(m, w, s, 4.12, 1.12, 2.15, 12+i)
        lintel(m, w, s, 6.34, 1.12)
        opening(m, w, s, 11.02, 1.06, 1.55, 32+i)
        keystone(w, s, 12.6)

    # Wide central window, shutters and carved half-round panel.
    opening(m, w, mid, 7.4, 1.42, 2.55, 23, 4, 6, False)
    for d in (-1, 1):
        w.panel(mid+d*1.0, 7.32, .42, 2.7, FRAME, .1)
        if m.detail:
            for k in range(3):
                w.panel(mid+d*1.0+(k-1)*.12, 7.4, .025, 2.54, "39434a", .13)
    balcony(m, w, mid, 7.2, 1.75)
    w.box(mid, 10.04, 2.62, .22, .17, TRIM, .1)
    n = 14 if m.detail else 8
    fan = [w.pt(mid+1.13*cos(pi*k/n), 10.21+.58*sin(pi*k/n), .1) for k in range(n+1)]
    hub = w.pt(mid, 10.21, .1)
    for a, b in zip(fan, fan[1:]):
        m.tri(hub, a, b, TRIM)
    if m.detail:
        for k in range(1, 10):
            a = pi*k/10
            m.beam(w.pt(mid+.3*cos(a), 10.21+.2*sin(a), .12),
                   w.pt(mid+.98*cos(a), 10.21+.5*sin(a), .12), .02, "b7ad98", 3)

    # Garden level door
    w.panel(mid, 0, 1.6, 2.5, TRIM, .09)
    w.panel(mid, .04, 1.08, 2.22, FRAME, .14)
    if m.detail:
        w.box(mid, 2.48, 1.02, .16, .4, TRIM, .12)
        w.box(mid, 0, 1.7, .5, .12, STONE, .3)
        w.panel(mid, .5, .62, 1.45, DARK[1], .18)
        w.box(mid, 3.32, .2, .22, .42, IRON, .3)
        w.box(mid, 3.4, .13, .24, .24, LIT, .3)
        m.beam(w.pt(mid, 3.72, .05), w.pt(mid, 3.76, .32), .025, IRON, 4)
    m.light(*w.pt(mid, 3.2, .9), 2.6, "ffc78a")


def side(m, w, stations, face):
    for i, (s, wide) in enumerate(stations):
        k = face*100+i
        opening(m, w, s, .85, min(wide, .85), 1.2, k, 2, 2, False)
        opening(m, w, s, 4.12, wide, 2.1, k+10, 3 if wide > .8 else 2)
        opening(m, w, s, 7.7, wide, 2.2, k+20, 3 if wide > .8 else 2)
        opening(m, w, s, 11.02, wide, 1.55, k+30, 3 if wide > .8 else 2)
        if wide > .8:
            lintel(m, w, s, 6.29, wide)
            lintel(m, w, s, 9.97, wide)


def shell(m):
    n = 14 if m.detail else 7
    m.prism(outline(0, n), -.5, CORNICE, BRICK, cap=False)
    # Limestone garden level and the string courses that wrap the visible sides.
    m.prism(outline(.05, n), -.5, 2.72, STONE, cap=TRIM)
    for z, h, e in ((2.72, .16, .12), (3.78, .17, .1), (6.86, .32, .09), (12.94, .24, .09)):
        m.prism(outline(e, n), z, z+h, TRIM, bottom=m.detail)
    for z, top, e in ((13.18, 13.32, .24), (13.32, CORNICE, .42)):
        m.prism(outline(e, n), z, top, TRIM, bottom=True)
    if m.detail:
        ring = outline(.16, n)
        for a, b in zip(ring, ring[1:]):
            if a[1] > S and b[1] > S:
                break
            w = m.wall(a, b)
            count = max(1, round(w.length/.3))
            for k in range(count):
                w.box((k+.5)*w.length/count, 13.05, .13, .12, .13, TRIM, 0, False)


def roof(m):
    outer = [(W, S), (E, S), (E, NY), (NX, NY), (NX, N), (W, N)]
    t = .32
    inner = [(W+t, S+t), (E-t, S+t), (E-t, NY-t), (NX-t, NY-t), (NX-t, N-t), (W+t, N-t)]
    m.prism(outer, CORNICE, PARAPET-.08, BRICK, cap=False)
    m.sides(outer, PARAPET-.08, outer, PARAPET, COPPER)
    m.cap(outer, PARAPET, COPPER, [inner[::-1]])
    m.sides(inner[::-1], 14.05, inner[::-1], PARAPET, "aaa69d")
    m.cap(inner, 14.05, ROOF)
    for w, n in ((m.wall((W, S), (E, S)), 7), (m.wall((W, N), (W, S)), 6), (m.wall((NX, N), (W, N)), 6)):
        for i in range(n):
            w.panel(w.length*(i+.5)/n, 13.68, 1.18, .5, TRIM, .05)

    # The survey's central penthouse, pale walls under a weathered copper edge.
    x, y, wide, deep = .36, .72, 7.55, 6.07
    m.box(x, y, 14.05, wide, deep, 3.55, "b8b6af", top=False, bottom=False)
    m.box(x, y, 17.58, wide+.22, deep+.22, .22, COPPER, top=False)
    m.cap(rectangle(x, y, wide+.22, deep+.22), TOP, "b0afab")
    w = m.wall((x-wide/2, y+deep/2), (x-wide/2, y-deep/2))
    w.panel(1.4, 14.1, .95, 2.05, "68716f", .05)

    # Turbine ventilators, flues and a low duct.
    sides = 10 if m.detail else 6
    for u, v, h in ((-4.75, 3.5, 1.35), (-4.65, 2.55, 1.1), (6.25, -.9, .8)):
        m.column(u, v, 14.05, .15, h, metal("a9b0b2"), sides, cap=False)
        m.column(u, v, 14.05+h, .26, .24, metal("bec5c6"), sides, .29, cap=False)
        m.column(u, v, 14.29+h, .29, .2, metal("bec5c6"), sides, .1)
    m.box(-2.6, -4.8, 14.05, .55, 1.7, .55, metal("b0b4b2"), bottom=False)
    m.box(-6.4, .6, 14.05, .8, .8, .55, metal("a4aaaa"), bottom=False)
    m.box(5.9, 3.3, 14.05, .75, .75, .5, metal("a4aaaa"), bottom=False)


def garden(m):
    """Front path and the iron fence on the Beacon Street lot line."""
    y, mid = -13.05, (BAYS[0]+BAYS[1])/2
    a, b = -9.0, 9.2
    for l, r in ((a, mid-.75), (mid+.75, b)):
        m.box((l+r)/2, y, -.2, r-l, .3, .38, STONE, bottom=False)
        for z in (.36, 1.32):
            m.box((l+r)/2, y, z, r-l, .05, .05, IRON)
    m.box(mid, (y+S-.6)/2, -.2, 1.45, S-.6-y, .25, "a56b58", bottom=False)
    posts = (a, -5.0, mid-.75, mid+.75, 5.0, b)
    for x in posts:
        m.box(x, y, .1, .16, .16, 1.62, IRON, bottom=False)
    if m.detail:
        for x in posts:
            m.column(x, y, 1.72, .1, .32, IRON, 6, 0)
        n = round((b-a)/.24)
        for i in range(1, n):
            x = a+(b-a)*i/n
            m.beam((x, y, .1), (x, y, 1.5), .014, IRON, 3)
        for z in (.3, 1.32):
            m.box(mid, y, z, 1.45, .05, .05, IRON)


def build(m):
    shell(m)
    front(m)
    # West court elevation, measured from the rear corner.
    side(m, m.wall((W, N), (W, S)),
         ((2.3, 1.05), (5.4, 1.05), (8.5, 1.05), (11.8, .62), (14.7, 1.05)), 1)
    side(m, m.wall((NX, N), (W, N)),
         ((1.7, 1.05), (4.9, 1.05), (8.1, .62), (11.3, 1.05), (14.5, 1.05)), 2)
    side(m, m.wall((NX, NY), (NX, N)), ((1.42, .9),), 3)
    roof(m)
    garden(m)
