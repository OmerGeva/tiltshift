"""The Huntington Building, a 1925 boom-time office block in downtown Miami."""
from math import cos, pi, sin, tau
from art import ashlar, glass, metal, rectangle, warm

# Local -Y faces SE 1st Street (north), -X faces SE 2nd Avenue (east).
# The outline and every pier position below follow the 2024 USGS survey.
OUTLINE = [(-21.2, -8.95), (21.1, -8.95), (21.1, 7.85), (9.8, 7.85), (9.8, 9.2),
           (2.9, 9.2), (2.9, 8), (-13.4, 8), (-13.4, 8.75), (-21.2, 8.75)]

PLACE = dict(name="Huntington Building", at=[-80.1905117, 25.7732385],
             group="attraction", angle=181.8, view=[0, 0, 25, 17.85, 54, 104],
             detail=46, replace=[OUTLINE],
             lot=dict(ground=[(-22.2, -9.95), (22.1, -9.95), (22.1, 9.3), (-22.2, 9.3)],
                      surface="plaza"))

CREAM = "e8d193"
EDGE = "f1e0b0"
CLAY = "c98a60"
RUST = "b47752"
FIGURE = "cb9469"
STONE = ashlar("ddd2bb")
ROOF = "b9b8b2"
DECK = "86857f"
PANE = glass("33404a")
RAIL = metal("4a4238")
AWNING = "9a5539"
STEEL = metal("a5aaa9")

SHAFT, FLOOR, FRONT, WING, HIGH = 12.1, 3.2, 40.9, 44.3, 49.15


def pane(m, w, s, z, wide, h, seed, out=.05):
    """One room. Few are occupied, and the same ones at both detail levels."""
    lit = (seed*2654435761 >> 13) % 1000 < 105
    w.panel(s, z, wide, h, (warm("b98a55") if seed % 2 else warm("a88f68")) if lit else PANE, out)
    if m.detail:
        w.panel(s, z+h*.46, wide, .09, RAIL, out+.03)
        w.panel(s, z-.17, wide+.12, .17, RUST, out+.05)


def ring(m, w, s, z, r, out, n=10):
    for i in range(n):
        a, b = tau*i/n, tau*(i+1)/n
        m.quad(*(w.pt(s+q*cos(t), z+q*sin(t), out)
                 for q, t in ((r*.72, a), (r, a), (r, b), (r*.72, b))), EDGE)


def knight(m, w, s, top, broken=False):
    """Half-length guard with folded arms and long hair, leaning over its pier."""
    base = top-1.75
    w.box(s, base-.5, 1.18, .95, .55, CLAY, -.05)
    x, y = w.xy(s, -.02)
    m.prism(rectangle(x, y, .86, .56, w.angle), base, base+.86, FIGURE,
            roof=rectangle(x, y, 1.16, .5, w.angle))
    if not broken:
        # Shoulder-length hair frames the face, so the head is widest low down.
        if m.detail:
            m.ellipsoid(x, y, base+1.33, .36, .36, .42, FIGURE, 8, 5)
            w.box(s, base+.82, .7, .34, .52, RUST, -.17)
        else:
            m.column(x, y, base+.86, .36, .89, FIGURE, 5, .24)
    if m.detail:
        w.box(s, base+.3, .98, .26, .24, FIGURE, .36)
        # The long tapering sword and tabard on the pier below.
        w.panel(s, base-1.6, .62, 1.5, RUST, .4)
        w.panel(s, base-2.5, .2, 2.2, CLAY, .43)


def pier(m, w, s, wide, z, top, cap=True):
    w.box(s, z, wide, .34, top-z-(.22 if cap else 0), CREAM, .13)
    if cap:
        w.box(s, top-.22, wide+.1, .56, .22, RUST, .02)
    if m.detail and wide > .9:
        w.box(s, z, wide*.52, .12, top-z-.5, EDGE, .33)


def bays(m, w, piers, crown, seed, street=True, plain=False):
    """Piers as (s, width, top, knight). `crown` marks bays with a 13th floor."""
    for s, wide, top, guard in piers:
        if wide:
            pier(m, w, s, wide, SHAFT, top-(2.1 if guard else 0), not guard)
        if guard:
            knight(m, w, s, top, guard == 2)
    for i, (a, b) in enumerate(zip(piers, piers[1:])):
        s0, s1 = a[0]+(a[1] or 1.2)/2, b[0]-(b[1] or 1.2)/2
        s, wide = (s0+s1)/2, s1-s0-.16
        for k in range(9):
            z = SHAFT+.2+k*FLOOR
            pane(m, w, s, z, wide, 1.9, seed+i*13+k*5+i*k)
            if m.detail and k < 8:
                mid = z+1.9+.62
                if k == 0:
                    w.box(s, mid-.22, .26, .1, .44, EDGE, .06)
                elif k == 6:
                    ring(m, w, s, mid, .4, .07)
                elif k == 7:
                    w.panel(s, mid-.4, wide, .8, RUST, .05)
                    ring(m, w, s, mid, .34, .08, 8)
        if crown(i):
            pane(m, w, s, FRONT+.15, wide*.86, 1.2, seed+i*13+61)
            w.panel(s, WING-1.35, wide*.72, 2.1, RUST, .06)
            if m.detail:
                w.box(s, WING-1.72, wide+.1, .2, .16, RUST, .1)
        elif m.detail:
            w.box(s, FRONT-.65, wide, .2, .16, RUST, .1)
        if street:
            pane(m, w, s, 6.45, wide, 1.95, seed+i*7+3)
            pane(m, w, s, 9.0, wide, 1.8, seed+i*11+8)


def base(m, w, piers, entry=None):
    """Two floors over shops, tied by the carved belt course."""
    L = w.length
    w.box(L/2, 10.95, L, .5, 1.15, CLAY, .2)
    w.box(L/2, 5.25, L, .4, 1.05, CLAY, .15)
    if m.detail:
        w.box(L/2, 11.95, L, .7, .15, RUST, .2)
        w.box(L/2, 10.95, L, .6, .13, RUST, .2)
    for i, (s, wide, *_) in enumerate(piers):
        s = min(max(s, .55), L-.55)
        w.box(s, 6.3, wide or 1.1, .34, 4.65, CREAM, .13)
        if i % 2 == 0:
            w.box(s, 0, 1.15, .5, 5.25, STONE, .15)
            if m.detail:    # the carved faces, reduced to plain bosses
                x, y = w.xy(s, .47)
                m.ellipsoid(x, y, 11.52, .3, .3, .46, EDGE, 6, 4)
    for i in range(0, len(piers)-1, 2):
        a, b = max(piers[i][0], .55)+.58, min(piers[i+2][0], L-.55)-.58
        s, wide = (a+b)/2, b-a
        w.panel(s, .12, wide, 3.6, PANE, .06)
        # A dim shop interior in part of the frontage, never a full glowing strip.
        if i % 4 == 0 or i == entry:
            w.panel(s-wide*.22, .5, wide*.4, 2.35, warm("a98352"), .1)
            m.light(*w.xy(s-wide*.22, 1.3), 1.7, 4.2, "ffc98c")
        if m.detail:
            for t in (-.5, -.02, .48):
                w.box(s+t*wide, .1, .11, .12, 3.6, RAIL, .13)
            w.box(s, 0, wide, .2, .42, STONE, .12)
        if i == entry:
            arched(m, w, s, wide+.5)
        else:
            awning(m, w, s, wide+.2)


def awning(m, w, s, wide):
    p = [(s+t*wide/2, z, o) for t in (-1, 1) for z, o in ((5.15, .38), (3.35, 1.75), (3, 1.75))]
    a, b, c, d, e, f = (w.pt(*q) for q in p)
    m.quad(b, e, d, a, AWNING)
    m.quad(c, f, e, b, AWNING)
    m.tri(a, w.pt(s-wide/2, 3.35, .38), b, AWNING)
    m.tri(d, e, w.pt(s+wide/2, 3.35, .38), AWNING)


def arched(m, w, s, wide):
    n = 10 if m.detail else 6
    arc = [(s-wide/2*cos(pi*i/n), 3.3+1.9*sin(pi*i/n)) for i in range(n+1)]
    hub = w.pt(s, 3.3, 2)
    for (a, za), (b, zb) in zip(arc, arc[1:]):
        m.tri(hub, w.pt(b, zb, 2), w.pt(a, za, 2), AWNING)
        m.quad(w.pt(a, za, 2), w.pt(b, zb, 2), w.pt(b, zb, .38), w.pt(a, za, .38), AWNING)
    w.box(s, 3, wide, .06, .3, AWNING, 1.97)


def parapet(m, ring, z, h, skip=()):
    for i, w in enumerate(m.walls(ring)):
        if i not in skip:
            w.box(w.length/2, z, w.length, .34, h, CREAM, -.17, RUST)


def roofs(m):
    front = [(-19.8, -8.6), (20.75, -8.6), (20.75, 7.5), (9.8, 7.5), (9.8, 8.85),
             (3.25, 8.85), (3.25, 7.7), (-13.4, 7.7), (-13.4, 8.4), (-20.1, 8.4), (-20.1, -8.6)]
    front = front[1:]
    m.prism(front, 0, FRONT, CLAY, DECK)
    east = [(-20.1, -8.6), (-13.3, -8.6), (-13.3, -2.8), (-9.4, -2.8), (-9.4, 7.7),
            (-13.4, 7.7), (-13.4, 8.4), (-20.1, 8.4)]
    west = [(14.2, -8.6), (20.75, -8.6), (20.75, 7.5), (9.8, 7.5), (9.8, -2.6), (14.2, -2.6)]
    high = [(-9.4, -3), (9.8, -3), (9.8, 8.85), (3.25, 8.85), (3.25, 7.7), (-9.4, 7.7)]
    m.prism(east, FRONT, WING, CLAY, ROOF)
    m.prism(west, FRONT, WING, CLAY, ROOF)
    m.prism(high, FRONT, HIGH, CREAM, ROOF)
    parapet(m, east, WING, 1.15, (3,))
    parapet(m, west, WING, 1.15, (3,))
    parapet(m, high, HIGH, .7)
    # Short piers break up the penthouse and the inner corners of the front terrace.
    for x, top, wide in ((9.4, 50.7, 1), (6.3, 50.1, .7), (3.3, 50.7, 1), (.5, 50.1, .7),
                         (-2.3, 50.7, 1), (-5.5, 50.1, .7), (-8.4, 50.7, 1.1)):
        m.box(x, -3.06, FRONT, wide, .5, top-FRONT, EDGE, top=RUST, bottom=False)
    for x in (7.85, 4.8, 1.9, -.9, -3.9, -6.95):
        m.box(x, -3.02, 45.6, 1.75, .14, 2.9, CLAY, bottom=False)
    if m.detail:
        for x in (9.4, 2.9, -2.3, -8.4):
            m.box(x, 7.5, HIGH, .9, .5, 1.55, CREAM, top=RUST, bottom=False)
    for x, y, top in ((9.35, 8.75, 50.75), (3.3, 7.9, 51.35), (-13.55, -2.9, 46.5), (14.4, -2.7, 46.5)):
        m.box(x, y, WING-.2, 1.05, .9, top-WING+.2, CREAM, top=RUST, bottom=False)


def balustrade(m, w):
    """Open rail between the end pavilions, one bay at a time."""
    a, b = 7.05, 34.35
    s, wide = (a+b)/2, b-a
    if m.detail:
        w.box(s, FRONT, wide, .3, .45, CLAY, -.12)
        w.box(s, 42.35, wide, .36, .28, CLAY, -.12)
        n = 78
        for i in range(n):
            w.box(a+(i+.5)*wide/n, 41.35, .15, .15, 1, CLAY, -.12, False)
    else:
        w.box(s, FRONT, wide, .3, 1.73, CLAY, -.12)


def plant(m):
    # Cooling tower and the pipe rack on the west wing, as seen from above.
    m.box(12.25, 2.35, WING+.55, 4.2, 2.5, 4.1, STEEL, top=metal("8c918f"))
    m.column(12.25, 2.35, 48.95, 1.02, .2, metal("d1d4d1"), 14 if m.detail else 8, cap=metal("3e4445"))
    for y in (1.2, 3.4):
        m.box(17.9, y, 46.1, 5, .22, .24, STEEL)
    for x in (15.6, 17.9, 20.2):
        for y in (1.2, 3.4):
            if m.detail or x != 17.9:
                m.box(x, y, WING, .2, .2, 1.8, STEEL, top=False, bottom=False)
    for x in (16.4, 18.6):
        m.box(x, 4.95, WING, 1.3, 1.1, 1.15, metal("c3c7c4"), bottom=False)
    if m.detail:
        for k in range(3):
            m.box(12.25, 1.06, 45.5+k, 3.8, .08, .5, metal("59605f"))
        for t in range(4):
            m.box(12.25, 2.35, 49.17, 1.9, .13, .05, STEEL, angle=t*pi/4)
        for y in (1.75, 2.3, 2.85):
            m.beam((15.2, y, 46.42), (20.3, y, 46.42), .12, metal("c9cbc7"), 5)
        for x, y in ((-16.5, -4), (-17.6, 1.5), (-15, 4.6), (4, 2), (-3, 4.5)):
            m.column(x, y, HIGH if x > -9 else WING, .16, .6, STEEL, 6)


def build(m):
    roofs(m)
    n, w, s, e = (m.wall(a, b) for a, b in (((-20.1, -8.6), (20.75, -8.6)), ((20.75, -8.6), (20.75, 7.5)),
                                           ((20.75, 7.5), (9.8, 7.5)), ((-20.1, 8.4), (-20.1, -8.6))))
    # Solid corner piers carry around both faces.
    for x, y, top in ((-19.87, -8.35, 46.6), (20.5, -8.35, 46.6), (20.5, 7.25, 46.55), (-19.87, 8.15, 46.65)):
        m.box(x, y, SHAFT, 1.16, 1.16, top-SHAFT-.25, CREAM, bottom=False)
        m.box(x, y, top-.25, 1.26, 1.26, .25, RUST)
        if m.detail:
            m.box(x, y, SHAFT, .62, 1.3, top-SHAFT-.8, EDGE, bottom=False)
            m.box(x, y, SHAFT, 1.3, .62, top-SHAFT-.8, EDGE, bottom=False)

    # Fourteen bays on the street, with a knight on every second pier.
    us = (12.35, 9.35, 6.7, 3.8, .85, -2, -5.1, -8, -10.8, -13.8, -16.4, -19.4, -22.4, -25.6, -28)
    tops = (0, 47.5, 46.6, 43.35, 44.95, 43.35, 44.95, 43.35, 45, 43.35, 44.95, 43.35, 46.6, 47.55, 0)
    row = [(12.6-u, 0 if not t else .72 if t < 44 else 1.05, t, t in (47.5, 47.55, 44.95, 45))
           for u, t in zip(us, tops)]
    bays(m, n, row, lambda i: i < 2 or i > 11, 5)
    base(m, n, row, 8)
    balustrade(m, n)

    # Six bays on the avenue. The survey shows the middle figure without its head.
    side = [(.35, 0, 0, 0), (3.1, 1.05, 47.6, 1), (5.7, 1.05, 46.6, 0), (8.25, 1.05, 46.95, 2),
            (11.2, 1.05, 46.5, 0), (13.75, 1.05, 47.5, 1), (16.75, 0, 0, 0)]
    bays(m, e, side, lambda i: True, 71, street=False)
    m.box(-20.5, -.1, 0, .8, 17, SHAFT, CLAY, top=RUST)
    face = m.wall((-20.9, 8.4), (-20.9, -8.6))
    for i, (a, b) in enumerate(zip(side, side[1:])):
        c = (a[0]+b[0])/2
        pane(m, face, c, 6.45, 1.6, 1.95, 90+i*5)
        pane(m, face, c, 9.0, 1.6, 1.8, 97+i*3)
    base(m, face, side)

    # West: two ornamented bays, then the plain stair and service wall.
    bays(m, w, [(.35, 0, 0, 0), (3, 1.05, 47.5, 1), (5.85, 1.05, 46.65, 0)], lambda i: True, 131, street=False)
    w.box(8.05, 0, 16.1, .34, 10.95, CLAY, .13)
    w.box(8.05, 10.95, 16.4, .5, 1.15, CLAY, .2, RUST)
    w.box(11.1, SHAFT, 9.6, .3, 45.45-SHAFT, CREAM, .1, RUST)
    w.box(10.75, 45.4, 1.9, .34, .4, CLAY, .1)
    for col, (c, wide, h, dz) in enumerate(((8.45, 1.5, 1.85, 0), (11.05, .95, 1.4, -.75), (13.6, 1.45, 1.85, 0))):
        for k in range(10):
            z = SHAFT+.25+k*FLOOR+dz
            if k == 0 and col == 1:
                z += .8
            if k == 9:
                z = min(z, 41.05)
            pane(m, w, c, z, wide, h, 170+col*17+k*3, .28)
            if m.detail and col == 1 and k < 9:
                w.panel(c, z+h+.3, 1.12, 1.05, CLAY, .28)
                ring(m, w, c, z+h+.82, .4, .31)
        if m.detail:
            w.panel(c, 43.2, 1.15, 1.75, CLAY, .28)
    pane(m, w, 14, 8.75, 1.5, 1.9, 210, .34)
    if m.detail:
        for c in (.6, 5.85, 15.6):
            x, y = w.xy(c, .5)
            m.ellipsoid(x, y, 11.52, .3, .3, .46, EDGE, 6, 4)

    # South: visible above the garage. The bay steps out and up by two floors.
    bays(m, s, [(.35, 0, 0, 0), (3.3, .72, 46.1, 0), (6.2, 1.05, 46.5, 0), (9.05, .72, 46.1, 0), (11.4, 0, 0, 0)],
         lambda i: True, 223, street=False)
    s.box(5.5, 9, 10.95, .4, 3.1, CLAY, .15, RUST)
    bay = m.wall((9.8, 8.85), (3.25, 8.85))
    for c, wide in ((.6, 1.2), (3.3, .75), (5.95, 1.2)):
        bay.box(c, SHAFT, wide, .34, 50.2-SHAFT-(.5 if wide < 1 else 0), CREAM, .13, RUST)
    for j, c in enumerate((2.05, 4.6)):
        for k in range(10):
            pane(m, bay, c, SHAFT+.2+k*FLOOR, 1.5, 1.9 if k < 9 else 1.5, 251+j*19+k*7)
        bay.panel(c, 45, 1.4, 3.4, RUST, .06)
    rear = m.wall((3.25, 7.7), (-2, 7.7))
    for k in range(10):
        pane(m, rear, 1.9, SHAFT+.2+k*FLOOR, 1.5, 1.8, 301+k*3)

    # Plain party wall, mostly hidden by the tower next door.
    for a, b in (((3.25, 7.7), (-13.4, 7.7)), ((-13.4, 8.4), (-20.1, 8.4))):
        party = m.wall(a, b)
        party.panel(party.length/2, SHAFT, party.length, WING-SHAFT, CREAM, .02)

    for a, b in (((9.8, 7.5), (9.8, 8.85)), ((3.25, 8.85), (3.25, 7.7)), ((-13.4, 7.7), (-13.4, 8.4))):
        side = m.wall(a, b)
        side.panel(side.length/2, SHAFT, side.length, WING-SHAFT, CREAM, .02)

    # The eleventh knight looks south from the avenue wing.
    back = m.wall((-13.4, 8.4), (-20.1, 8.4))
    back.box(3.3, FRONT, 1.05, .34, 4.7, CREAM, .13)
    knight(m, back, 3.3, 47.6)
    plant(m)
