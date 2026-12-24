"""Odd Fellows Temple, 419 7th Street NW. Limestone front, tiled mansard, brick rear."""
from math import cos, pi, sin
from art import brick, glass, metal, rectangle, shingle, warm

PLACE = dict(
    name='Odd Fellows Temple',
    at=[-77.0215579, 38.8954222],
    angle=0,
    group='landmark',
    detail=62,
    replace=[[0, 0, 4, 4]],
    view=[-8, 0, 17, 19.35, 48, 50],
)

stone = "d3c8b4"
trim = "e2d8c3"
shade = "bfb39d"
wall = brick("93695a")
tile = shingle("84574b")
copper = "7fa595"
deck = "c9c5ba"
frame = "343b3e"
pane = glass("3c515b")
pale = glass("8c9a9b")
room = warm("465a63")
parlor = warm("8a9899")

W, E, S, N = -18.0, 18.25, -11.75, 11.75   # window plane, rear and party walls
BACK = -7.6                                # end of the mansard returns
EAVE, ROOF = 29.35, 32.0
BAYS = (3.6, 9.03, 14.47, 19.9)            # window centres, north to south
WIDE = 4.05
# floor: sill, head, pane paint
FLOORS = ((5.75, 9.05, pane), (11.1, 13.75, pane), (14.7, 17.35, pane),
          (18.3, 20.95, pane), (23.05, 25.2, pale), (26.0, 28.05, pale))
# Occupied rooms as floor, bay: lights of the three-part window.
LIT = {(0, 1): (0, 1), (0, 3): (2,), (1, 0): (1,), (1, 2): (0, 1), (2, 3): (1, 2),
       (3, 1): (2,), (4, 0): (0,), (4, 2): (1, 2), (5, 1): (1,), (5, 3): (0,)}


def dormer(m, w, s):
    """Thin stone face with a curved hood, backed by a lower tiled vault."""
    z, face, rear = EAVE, .1, -.55
    n = 8 if m.detail else 4

    def hood(rx, base, rise, a, b, front, top):
        arc = [(s+rx*cos(pi*i/n), base+rise*sin(pi*i/n)) for i in range(n+1)]
        for p, q in zip(arc, arc[1:]):
            if front:
                m.tri(w.pt(s, base, a), w.pt(*q, a), w.pt(*p, a), front)
            m.quad(w.pt(*p, a), w.pt(*q, a), w.pt(*q, b), w.pt(*p, b), top)

    w.box(s, z, 3.4, .65, .5, trim, (face+rear)/2)
    w.box(s, z+.5, 2.7, .65, .75, trim, (face+rear)/2)
    hood(1.5, z+1.25, 1.2, face, rear, trim, trim)
    w.box(s, z+.3, 2.0, 1.05, .95, tile, rear-.5)
    hood(1.0, z+1.25, .85, rear, -1.75, None, tile)
    if m.detail:
        w.arch(s, z+.62, 1.6, 1.4, "77736a", face+.05, 8)
        w.box(s, z+2.2, .55, .3, .65, trim, face)
        for k in (-1, 1):
            w.box(s+k*1.5, z+.5, .42, .4, .5, trim, face-.1)


def front(m, w):
    L = w.length
    # Piers rise through every floor, with the corner pair turning onto the sides.
    edges = [0]+[e for b in BAYS for e in (b-WIDE/2, b+WIDE/2)]+[L]
    for i in range(5):
        a, b = edges[2*i], edges[2*i+1]
        end = i in (0, 4)
        a -= .04*(i == 0)
        b += .04*(i == 4)
        w.box((a+b)/2, -3, b-a, 1.3 if end else .5, EAVE-1.2+3, stone, -.2 if end else .2, False)
        if m.detail:
            for z in (8.7, 27.45):
                w.box((a+b)/2, z, b-a+.02, .14, .62, trim, .5)
                w.box((a+b)/2, z+.18, (b-a)*.55, .08, .26, shade, .6)
    # Spandrels fill the bays between openings.
    bands = [(5.2, 5.75)]+[(a[1], b[0]) for a, b in zip(FLOORS, FLOORS[1:])]+[(28.05, 28.2)]
    for i, (a, b) in enumerate(bands):
        for s in BAYS:
            w.box(s, a, WIDE, .3, b-a, stone, .1)
            if m.detail and i:
                w.box(s, b-.16, WIDE, .2, .16, trim, .3)
    for f, (a, b, paint) in enumerate(FLOORS):
        for j, s in enumerate(BAYS):
            w.panel(s, a, WIDE, b-a, paint, .03)
            third = WIDE/3
            for k in LIT.get((f, j), ()):
                w.panel(s+(k-1)*third, a+.08, third-.14, b-a-.16, parlor if f > 3 else room, .07)
            if m.detail:
                ink = "d5d3c8" if f > 3 else frame
                for k in (-.5, .5):
                    w.box(s+k*third, a, .11, .1, b-a, ink, .1)
                low = b-.62 if f > 3 else a+.62
                w.box(s, low, WIDE, .09, .1, ink, .095)
    mid = L/2
    # Second-floor cornice, the plain frieze above five and the main cornice.
    w.box(mid, 9.32, L+.08, .5, 1.0, stone, .3)
    w.box(mid, 10.32, L+.16, 1.0, .32, trim, .35)
    w.box(mid, 21.2, L+.08, .5, 1.25, stone, .3)
    w.box(mid, 22.45, L+.16, .9, .3, trim, .32)
    w.box(mid, 28.15, L+.1, .56, .55, stone, .3)
    w.box(mid, 28.7, L+.3, 1.15, .65, trim, .32, copper)
    if m.detail:
        w.box(mid, 9.2, L+.1, .62, .14, trim, .3)
        w.box(mid, 21.05, L+.1, .62, .15, trim, .3)
        for i in range(44):
            s = (i+.5)*L/44
            w.box(s, 28.45, .24, .26, .25, trim, .7)
            w.panel(s, 9.55, .14, .56, shade, .57)
        # Blank wreaths. The carved name is left out.
        for s in (.8, 6.3, 11.75, 17.2, 22.7):
            for i in range(10):
                p, q = 2*pi*i/10, 2*pi*(i+1)/10
                m.beam(w.pt(s+.36*cos(p), 21.83+.36*sin(p), .57),
                       w.pt(s+.36*cos(q), 21.83+.36*sin(q), .57), .05, shade, 3)


def street(m, w):
    """Dark shopfront over three and a half bays and the stone entrance at the south."""
    w.box(8.95, 4.15, 17.9, .7, 1.05, "30302f", .3)
    w.box(8.95, 4.0, 17.9, 1.4, .15, metal("4d4f4e"), .75)
    w.box(8.95, -3, 17.9, .5, 3.45, "3b3936", .2)
    w.panel(8.95, .45, 17.9, 3.6, pane, .1)
    for k in (1, 2, 5, 8, 9):
        w.panel(.9+k*1.79, .55, 1.6, 3.3, room, .16)
    if m.detail:
        for k in range(11):
            w.box(k*1.79, .45, .12, .2, 3.6, frame, .2)
        w.box(8.95, 3.05, 17.9, .12, .1, frame, .2)
    # Entrance bay
    s = 20.0
    w.box(s, 4.15, 4.2, .5, 1.05, stone, .2)
    for k in (-1, 1):
        w.box(s+k*1.6, -3, 1.0, .6, 7.15, stone, .22)
    w.panel(s, 0, 2.3, 4.15, pane, .06)
    w.panel(s, 2.85, 2.1, 1.15, room, .1)
    w.box(s, 4.3, 3.7, 1.5, .4, "3a3c3b", .95)
    if m.detail:
        w.box(s, 0, .12, .12, 2.75, frame, .12)
        w.box(s, 2.7, 2.3, .16, .14, frame, .14)
    m.light(*w.xy(s, 1.0), 3.4, 3.2, "ffcf92", False)
    m.light(*w.xy(8.5, 1.2), 3.2, 4.2, "ffd7a4", False)


def roof(m):
    """Flat deck, stair house, light court and plant noted from overhead photos."""
    # Party-wall coping and the shallow curb inside the tiled slopes
    for x, y, w, d in ((5.3, S+.17, 25.8, .34), (E-.17, 0, .34, 22.82),
                       (-3.8, N-.17, 7.6, .34), (12.13, N-.17, 12.25, .34),
                       (3, N-3.17, 6, .34), (-.17, N-1.67, .34, 2.66), (6.17, N-1.67, .34, 2.66)):
        m.box(x, y, ROOF-.02, w, d, .6, wall, top="a99b8c", bottom=False)
    for x, y, w, d in ((-15.95, 0, .3, 19.5), (-11.7, 9.6, 8.2, .3), (-11.7, -9.6, 8.2, .3)):
        m.box(x, y, ROOF-.02, w, d, .32, "6f5047", bottom=False)
    m.box(-3.6, -9.2, ROOF, 6.6, 4.7, 3.3, "c3b6a0", top=deck)
    m.box(-2.6, -9.9, ROOF+3.3, 3.2, 2.4, .9, "c3b6a0", top="b9b4a8")
    rust = "70524a"
    m.box(13.1, -1.4, ROOF+.35, 4.6, 1.5, 1.35, rust)
    m.box(11.55, -4.2, ROOF+.35, 1.5, 4.1, 1.35, rust)
    m.box(10.7, -6.4, ROOF+.35, 2.6, 1.1, 1.2, rust)
    m.box(13.9, -5.5, ROOF+.4, 2.2, 3.5, 1.9, metal("c0c4c2"))
    m.box(16.6, -6.9, ROOF+.5, 2.6, 2.8, 2.6, metal("aebabd"))
    if not m.detail:
        return
    pad = "cbb888"
    # Pale-yellow service walks sit just above the deck.
    a, b, r = (-3.4, 9.6), (9.1, -6.6), .32
    dx, dy = b[0]-a[0], b[1]-a[1]
    q = (dx*dx+dy*dy)**.5
    u, v = -dy/q*r, dx/q*r
    m.cap([(a[0]-u, a[1]-v), (b[0]-u, b[1]-v), (b[0]+u, b[1]+v), (a[0]+u, a[1]+v)], ROOF+.05, pad)
    m.cap(rectangle(6, -7.7, 11.5, .7), ROOF+.05, pad)
    m.cap(rectangle(16.9, -2, .8, 5.2), ROOF+.05, pad)
    for x, y in ((-9, 3), (-3, 3), (3, 3), (9, 3), (15, 3), (-9, -2.4)):
        m.column(x, y, ROOF, .3, .65, metal("c9cccb"), 8)
        m.column(x, y, ROOF+.65, .52, .3, metal("dadcda"), 8, .3)
    m.column(16.6, -6.9, ROOF+3.1, 1.12, .24, "5f6b6e", 14, cap="38464b")
    for k in range(4):
        m.box(16.6, -6.9, ROOF+3.35, 2.0, .2, .05, "aeb8ba", k*pi/4)
    for y in (-6.3, -4.7):
        m.column(13.9, y, ROOF+2.3, .55, .14, "667074", 10, cap="394448")
    for x in (13.0, 13.7, 14.4):
        m.beam((x, -7.3, ROOF+.45), (x, -11.1, ROOF+.45), .1, metal("9ba3a4"), 5)
    m.box(3.2, -10.5, ROOF+.3, 3.4, 1.4, 1.1, metal("b3b9b8"))
    m.box(11, -10.8, ROOF, 4.0, 1.1, 1.0, "c3b6a0")
    m.box(17.1, 8.2, ROOF+.2, 1.0, 1.0, .9, metal("b9bfbf"))
    m.box(-3.6, -6.83, ROOF, 1.0, .08, 2.1, "5b5e5c")


def build(m):
    # Brick shell. A light court opens the north side above the lower floors.
    m.prism(rectangle((W+E)/2, 0, E-W, N-S), -3, 18, wall, deck)
    m.prism([(W, S), (BACK, S), (BACK, N), (W, N)], 18, EAVE, wall, False)
    m.prism([(BACK, S), (E, S), (E, N), (6, N), (6, N-3), (0, N-3), (0, N), (BACK, N)],
            18, ROOF, wall, deck)
    m.prism([(W-.1, S-.05), (BACK, S-.05), (BACK, N+.05), (W-.1, N+.05)], EAVE, ROOF, tile, deck,
            roof=[(-16.1, S+2), (BACK, S+2), (BACK, N-2), (-16.1, N-2)])
    plan = rectangle((W+E)/2, 0, E-W, N-S)
    south, east, north, west = m.walls(plan)
    front(m, west)
    street(m, west)
    for s in BAYS:
        dormer(m, west, s)
    for x in (-14.9, -10.5):
        dormer(m, south, x-W)
        dormer(m, north, E-x)
    for w, s in ((south, (BACK-W)/2), (north, north.length-(BACK-W)/2)):
        w.box(s, EAVE-.42, BACK-W, .5, .42, trim, .05, copper)
    # Plain industrial openings on the garden side. Their rhythm is estimated.
    for f in range(7):
        z = 1.6+f*4.1
        for j in range(5):
            s = 2.75+j*4.5
            east.panel(s, z, 2.5, 2.35, pane, .05)
            if (f*3+j*2) % 11 in (1, 6):
                east.panel(s-.6, z+.1, 1.05, 2.1, room, .1)
            if m.detail:
                east.box(s, z-.18, 2.8, .24, .18, trim, .08)
                east.box(s, z+2.35, 2.8, .16, .2, shade, .05)
                for k in (-.42, .42):
                    east.box(s+k, z, .08, .08, 2.35, frame, .12)
    roof(m)
