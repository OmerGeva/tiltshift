"""120 Adelaide Street West, the mid-block tower of Richmond Adelaide Centre.

Mirror-blue curtain wall between paired steel piers, three bays by five,
standing on an open arcade. The plan repeats a 2 ft 6 in pane, twelve to a bay.
"""
from math import cos, sin, tau
from art import glass, metal, rectangle, silvered, warm, glow

PLACE = dict(name="120 Adelaide Street West", at=[-79.3831942, 43.6499704],
             group="building", angle=16.78, view=[0, 0, 47, 17.95, 58, -32],
             detail=62, replace=[[-16.5, -27.2, 16.5, 27.2]],
             lot=dict(ground=[-18.2, -28.9, 18.2, 28.9], surface="plaza"))

# Survey levels, from the paving at the foot of the columns.
SOFFIT, DECK, PARAPET, PLANT, TOP = 5.5, 92.2, 93.1, 95.0, 101.8
FLOORS = 24
FLOOR = (DECK-SOFFIT)/FLOORS
HX, HY = 16.47, 27.17            # curtain wall
NX, NY = 15.25, 25.94            # corner notch, where the end bays stop
PIER, PROUD, BAY, PANE = 1.52, .65, 9.15, .7625
SPACING = 10.67
LOUVRES = (6, 19)                # floors with a dark louvre strip at their foot
STRIP = 1.75

SKIN = silvered("7596b2")
SPANDREL = silvered("6485a3")
LINE = metal("2c3f55")
STEEL = metal("b3b6b7")
STEEL_SIDE = metal("999da0")
SLOT = "343b42"
BLACK = "20262c"
COPING = "d9dbd8"
LOBBY = glass("34424a")
SCREEN = metal("77695d")
ROOF = "aaa195"
DECKING = "9b9082"
ROOMS = (warm("7f98ab"), warm("8a9ca6"), glow("a9b1ad"))


def faces(m):
    """South, east, north and west walls, with their bay centres."""
    ring = rectangle(0, 0, 2*HX, 2*HY)
    for j, w in enumerate(m.walls(ring)):
        n = 3 if j % 2 == 0 else 5
        yield j, w, [w.length/2+(i-(n-1)/2)*SPACING for i in range(n)]


def curtain_wall(m):
    ring = [(-NX, -HY), (NX, -HY), (NX, -NY), (HX, -NY), (HX, NY), (NX, NY),
            (NX, HY), (-NX, HY), (-NX, NY), (-HX, NY), (-HX, -NY), (-NX, -NY)]
    m.prism(ring, SOFFIT, DECK, SKIN, cap=DECKING, bottom=False)
    m.cap(ring[::-1], SOFFIT, BLACK)
    m.sides(ring, DECK, ring, PARAPET, SKIN)
    for j, w, bays in faces(m):
        for i, s in enumerate(bays):
            w.panel(s, SOFFIT, BAY, .62, BLACK, .09)
            for f in LOUVRES:
                w.panel(s, SOFFIT+f*FLOOR, BAY, STRIP, BLACK, .09)
            offices(w, s, i, j)
            if m.detail:
                glazing(w, s)


def offices(w, s, i, j):
    """The same few rooms at both scales, three panes to a room."""
    for f in range(FLOORS):
        for r in range(4):
            seed = (f*37+i*53+j*71+r*29+f*i*11+f*r*17+(f//3)*(j+2)*19) % 101
            if seed < 14 or (f*7+j*5+i*3) % 43 == 0:
                w.panel(s+(r-1.5)*3*PANE, SOFFIT+f*FLOOR+STRIP+.08, 3*PANE-.16,
                        FLOOR-STRIP-.2, ROOMS[seed % 3], .07)


def glazing(w, s):
    for f in range(FLOORS):
        z = SOFFIT+f*FLOOR
        if f and f not in LOUVRES:
            w.panel(s, z, BAY, STRIP, SPANDREL, .05)
        if f:
            w.panel(s, z-.035, BAY, .07, LINE, .11)
        w.panel(s, z+STRIP, BAY, .07, LINE, .11)
    for k in range(1, 12):
        w.panel(s+(k-6)*PANE, SOFFIT+.62, .075, PARAPET-SOFFIT-.62, LINE, .13)


def pier(m, w, s, top):
    if m.detail:
        # Two folded steel leaves with a dark recess between them.
        for t in (-.45, .45):
            w.box(s+t, 0, .62, PROUD, top, STEEL, PROUD/2, COPING)
        w.panel(s, 0, .3, top, SLOT, .22)
        for f in range(FLOORS+1):
            for t in (-.45, .45):
                w.panel(s+t, SOFFIT+f*FLOOR, .62, .05, STEEL_SIDE, PROUD+.03)
    else:
        w.box(s, 0, PIER, PROUD, top, STEEL, PROUD/2, COPING)
        w.panel(s, 0, .3, top, SLOT, PROUD+.08)
    # The same pier carries on behind the glass line inside the arcade.
    w.box(s, 0, PIER, .58, SOFFIT, STEEL_SIDE, -.29, False)


def piers(m):
    top = PARAPET+.12
    for j, w, bays in faces(m):
        for a, b in zip(bays, bays[1:]):
            pier(m, w, (a+b)/2, top)
    for sx in (-1, 1):
        for sy in (-1, 1):
            corner = [(NX, NY), (HX+.03, NY), (HX+.03, 26.55), (15.86, 26.55),
                      (15.86, HY+.03), (NX, HY+.03)]
            ring = [(x*sx, y*sy) for x, y in corner]
            m.prism(ring if sx*sy > 0 else ring[::-1], 0, top, STEEL, cap=COPING)


def arcade(m):
    m.box(0, 0, 0, 34.2, 55.6, .06, "6b6d70", bottom=False)
    m.box(0, 0, .06, 30.48, 48.78, SOFFIT-.06, LOBBY, top=False, bottom=False)
    for j, w in enumerate(m.walls(rectangle(0, 0, 30.48, 48.78))):
        n = 3 if j % 2 == 0 else 5
        for i in range(n):
            s = w.length/2+(i-(n-1)/2)*(w.length/n)
            wide = w.length/n-1.1
            if (j, i) == (0, 0):          # painted tenant front beside the plaza
                w.panel(s-1.6, .1, wide-3.2, 5, "b9a22f", .08)
                w.panel(s+3, .1, 2.5, 4.5, warm("a5865b"), .08)
            elif j == 3 and i in (1, 3):
                w.panel(s, .1, wide*.55, 5, "873a34", .08)
            elif (j, i) in ((0, 1), (0, 2), (1, 1), (1, 3), (2, 1), (3, 4)):
                for k in range(3):
                    w.panel(s+(k-1)*wide/3, .35, wide/3-.3, 4.1, warm("a5865b"), .08)
            if m.detail:
                for k in range(5):
                    w.panel(s+(k-2)*wide/4, .06, .1, SOFFIT-.06, LINE, .13)
                w.panel(s, 3.1, wide, .1, LINE, .13)
    for x in (-10.6, 0, 10.6):
        m.light(x, -25.8, 4.9, 7, "ffcf96")
    for y in (-10.6, 10.6):
        m.light(15.9, y, 4.9, 6, "ffcf96")


def coping(m, w, d, z, h, t, tint):
    for y in (-1, 1):
        m.box(0, y*(d-t)/2, z, w, t, h, tint)
    for x in (-1, 1):
        m.box(x*(w-t)/2, 0, z, t, d-2*t, h, tint)


def roof(m):
    # A pale rim follows the parapet, clear of the glass below it.
    coping(m, 2*NX, 2*HY, PARAPET, .1, .5, COPING)
    for x in (-1, 1):
        m.box(x*(HX-.25), 0, PARAPET, .5, 2*NY, .1, COPING)
    inner = [(-16, -26.7), (16, -26.7), (16, 26.7), (-16, 26.7)]
    for a, b in zip(inner, inner[1:]+inner[:1]):
        m.quad((*b, DECK), (*a, DECK), (*a, PARAPET), (*b, PARAPET), "8c867d")
    # The plant room overhangs a shadowed open storey.
    m.box(0, 0, DECK, 20.3, 39.2, PLANT-DECK, "3c3a38", top=False, bottom=False)
    w, d, rim = 22.1, 42.1, TOP-.3
    outer = rectangle(0, 0, w, d)
    m.sides(outer, PLANT, outer, rim, SCREEN)
    m.cap(outer[::-1], PLANT, BLACK)
    # The north-east quarter is an open well for the cooling plant.
    x0, x1, y0, y1 = 5.1, 10.7, -1.5, 20.7
    slab = [(-w/2, -d/2), (w/2, -d/2), (w/2, y0), (x0, y0), (x0, y1), (w/2, y1),
            (w/2, d/2), (-w/2, d/2)]
    m.cap(slab, rim, ROOF)
    well = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.cap(well, 97, "887e6d")
    for a, b in zip(well, well[1:]+well[:1]):
        m.quad((*b, 97), (*a, 97), (*a, rim), (*b, rim), "746a60")
    m.quad((x1, y0, rim), (w/2, y0, rim), (w/2, y1, rim), (x1, y1, rim), SCREEN)
    m.box(6.7, -4.2, rim, 8.6, 5.4, TOP-rim, "9f968a", top="a69d91")
    # One large cooling tower, with its fan open to the sky.
    fx, fy = 7.9, 9.6
    m.box(fx, fy, 97, 4.7, 4.7, 3.75, "929b9f", bottom=False)
    m.column(fx, fy, 100.75, 2.02, .38, "c0c5c5", 20 if m.detail else 10, cap="30363a")
    if m.detail:
        for i in range(6):
            a = tau*i/6
            b = a+.36
            m.tri((fx, fy, 101.2), (fx+1.75*cos(a), fy+1.75*sin(a), 101.2),
                  (fx+1.75*cos(b), fy+1.75*sin(b), 101.2), COPING)
        for x in (6, 6.7, 7.4):
            m.beam((x, 12.4, 99.3), (x, 19.6, 99.3), .16, COPING, 5)
        for y in (0, 3.5, 6.5, 13.6, 17):
            m.box((x0+x1)/2, y, 100.9, x1-x0, .25, .3, SCREEN)
        for x, y in ((-1.4, 4.6), (-.4, 4.9), (-1.1, 3.1), (1.6, 5.4), (2, 3.6)):
            m.box(x, y, rim, .55, .55, .16, COPING, bottom=False)
        coping(m, w+.04, d+.04, PLANT+2.2, .16, .12, "5d5148")
        coping(m, w+.04, d+.04, PLANT+4.4, .16, .12, "5d5148")
        for q in (13.0, 14.4):
            e = q+10.3
            path = [(-q, -e, DECK+.12), (q, -e, DECK+.12), (q, e, DECK+.12), (-q, e, DECK+.12)]
            m.rail(path, .07, "70513f", 4, True)
    # Window-washing carriage, parked on the south roof.
    m.box(-2.4, -23.9, DECK+.25, 3.6, 2.1, 1.7, "a9aca9")
    m.box(-2.4, -25.1, DECK+1.0, 9.4, .75, .85, "bfc1bc")


def build(m):
    arcade(m)
    curtain_wall(m)
    piers(m)
    roof(m)
