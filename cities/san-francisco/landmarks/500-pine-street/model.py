"""500 Pine Street, a 2017 glass office with a public park on its roof.

Local metres. +X runs down Pine Street to Kearny, +Y up Kearny towards
California. Zero is 18.2 m NAVD88, which seats the Kearny sidewalk on the
smoother map terrain. See source.json.
"""
from math import pi
from zlib import crc32
from art import Wall, ashlar, glass, leaf, metal, pavers, window

PLACE = dict(name="500 Pine Street", at=[-122.4045802, 37.7918853], angle=9.14,
             group="building", order=95, detail=54, view=[0, 2, 6, 18.95, 55, -47],
             # The generated block also put an 84 m slab over the open garage
             # court. 601 California Street has its own centre and stays.
             replace=[[(-15.5, -14.5), (15, -14.5), (15, 34.5), (-15.5, 34.5)]])

W, E, S, N, NW = -17.2, 14.95, -14.75, 19.1, 27.0     # glass planes and party walls
DECK, RIM = 12.9, 13.85                               # park level, box parapet
ROOF, EAVE = 17.1, 17.9                               # fifth-floor roof
BASE = 1.5                                            # underside of the glass box
FLOOR = (RIM - .45 - BASE) / 3
BAY = 6.05
PINE = [E - 3*6.0 + i*6.0 for i in range(4)]          # bay lines on Pine
KEARNY = [S + i*BAY for i in range(6)]                # bay lines on Kearny
FOOT = -5                                             # buried on the slope
# The renderer drops any vertex within 0.1 m of zero to the terrain, so no
# edge on this raised building may sit at that height.

FRAME = metal("c5c9cb")
FIN = metal("aeb4b7")
STONE = ashlar("d9d2c4")
PLASTER = "cfccc5"
TEAL = glass("426a6e")
BAND = glass("7fa3a1")
DARK = glass("2f4246")
ROOM = window("456a6c")
WHITE = "e4e5e2"
SCREEN = metal("d6d9da")
UNIT = metal("a9afb1")
PAVING = pavers("d3d2cd")
CONCRETE = "b9b5ab"


def lit_bay(*key, share=26):
    return crc32(repr(key).encode()) % 100 < share


def glass_bay(m, wall, name, i, a, b):
    """Three storeys in one metal picture frame, three unequal lights wide."""
    lo, hi = a + .3, b - .3
    cuts = [lo, lo + (hi-lo)*.35, lo + (hi-lo)*.74, hi]
    if name == "south":
        cuts = [lo, lo + (hi-lo)*.26, lo + (hi-lo)*.65, hi]
    for f in range(3):
        z = BASE + .25 + f*FLOOR
        for k in range(3):
            if lit_bay(name, i, f, k):
                s, w = (cuts[k]+cuts[k+1])/2, cuts[k+1]-cuts[k]
                wall.panel(s, z + .55, w - .1, FLOOR - 1.0, ROOM, .05)
        # The floor slab reads as a paler band behind the glass.
        if f:
            wall.panel((lo+hi)/2, z - .3, hi - lo, .55, BAND, .07)
        if m.detail:
            wall.panel((lo+hi)/2, z + .95, hi - lo, .07, FRAME, .1)
    if m.detail:
        for s in cuts[1:-1]:
            wall.panel(s, BASE + .25, .08, RIM - BASE - .6, FRAME, .12)
        wall.panel((lo+hi)/2, RIM - 1.35, hi - lo, .08, FRAME, .11)
    # Frame rails at the foot and head of the box.
    wall.box((a+b)/2, BASE, b - a - .22, .55, .28, FRAME, .22)


def fins(m, wall, s, end=False):
    """Paired metal blades with a shadow joint between neighbouring boxes."""
    if m.detail and not end:
        for d in (-.17, .17):
            wall.box(s + d, BASE, .16, .6, RIM - BASE - .1, FRAME, .22)
        wall.panel(s, BASE, .2, RIM - BASE - .1, FIN, .06)
    else:
        wall.box(s, BASE, .3 if end else .5, .6, RIM - BASE - .1, FRAME, .22)


def glass_box(m, south, east):
    x0 = PINE[0]
    # Quiet teal glass behind all of the bays.
    south.panel((x0 - W + E - W)/2, BASE, E - x0, RIM - BASE, TEAL, 0)
    east.panel((KEARNY[5]-S)/2, BASE, KEARNY[5] - S, RIM - BASE, TEAL, 0)
    for i in range(3):
        glass_bay(m, south, "south", i, PINE[i] - W, PINE[i+1] - W)
    for i in range(5):
        glass_bay(m, east, "east", i, KEARNY[i] - S, KEARNY[i+1] - S)
    for i in range(3):
        fins(m, south, PINE[i] - W, i == 0)
    for i in range(1, 6):
        fins(m, east, KEARNY[i] - S, i == 5)
    m.box(E + .12, S - .12, BASE, .3, .3, RIM - BASE - .1, FRAME)
    # Thin projecting head around the public faces.
    m.box((x0 + E)/2 + .25, S - .12, RIM - .3, E - x0 + .5, .9, .3, FRAME)
    m.box(E + .12, (S + KEARNY[5])/2 + .165, RIM - .3, .9, KEARNY[5] - S - .33, .3, FRAME)
    # Blank tenant sign panels meeting at the corner.
    tint = metal("48565c")
    south.panel(E - W - 2.9, RIM - 1.27, 5.1, .9, tint, .16)
    east.panel(2.9, RIM - 1.27, 5.1, .9, tint, .16)
    # Soffit shelters the recessed storefronts.
    m.quad((x0, S, BASE), (x0, S+.8, BASE), (E, S+.8, BASE), (E, S, BASE), FIN)
    m.quad((E-.8, S, BASE), (E-.8, KEARNY[5], BASE), (E, KEARNY[5], BASE), (E, S, BASE), FIN)


def street_level(m):
    """Limestone piers and shopfronts under the glass box."""
    e, s = E - .65, S + .65
    kearny, pine = Wall(m, (e, s), (e, N)), Wall(m, (W, s), (e, s))
    m.quad((e, s, FOOT), (e, KEARNY[5], FOOT), (e, KEARNY[5], BASE), (e, s, BASE), STONE)
    m.quad((PINE[0], s, FOOT), (e, s, FOOT), (e, s, BASE), (PINE[0], s, BASE), STONE)
    for i in range(5):
        c = KEARNY[i] + BAY/2 - s
        if i == 4:
            # Louvred service gate beside the lobby.
            kearny.panel(c, -2.6, 3.7, 3.35, metal("8f9696"), .05)
            if m.detail:
                for k in range(8):
                    kearny.panel(c - 1.6 + k*.457, -2.6, .1, 3.3, FRAME, .1)
            continue
        kearny.panel(c, -2.5, 4.3, 3.4, DARK, .05)
        for k in (-1, 0, 1):
            if lit_bay("shop", i, k, share=45):
                kearny.panel(c + k*1.4, -2.0, 1.25, 1.75, ROOM, .09)
        if m.detail:
            for k in (-.7, .7):
                kearny.panel(c + k, -2.5, .08, 3.4, FIN, .13)
            kearny.panel(c, .14, 4.3, .1, FIN, .13)
    for i, (x, w, z) in enumerate(((12.1, 4.2, -1.7), (6.0, 4.0, -.9), (.6, 3.2, -.35))):
        pine.panel(x - W, z, w, .95 - z, DARK, .05)
        if lit_bay("pine shop", i, share=60):
            pine.panel(x - W + .6, z + .2, w*.36, .6 - z, ROOM, .09)
        if m.detail:
            for k in (-1/6, 1/6):
                pine.panel(x - W + k*w, z, .08, .95 - z, FIN, .12)
    # Metal columns drop from the bay lines to the sidewalk.
    for y in KEARNY[1:5]:
        m.box(e + .12, y, FOOT, .3, .42, BASE - FOOT, FIN, bottom=False, top=False)


def stone_front(m, south):
    """The solid half of Pine Street, set beside St. Mary's Square."""
    m.quad((W, S, FOOT), (PINE[0], S, FOOT), (PINE[0], S, RIM), (W, S, RIM), STONE)
    for name, x, w, n in (("big", -13.0, 5.0, 3), ("small", -6.2, 3.3, 2)):
        s = x - W
        south.panel(s, 5.0, w, 7.1, TEAL, .04)
        for f in range(2):
            for k in range(n):
                if name == "big" and f == 0 and k == 0:
                    continue
                if lit_bay("stone", name, f, k, share=30):
                    south.panel(s + w*((k+.5)/n-.5), 5.6 + f*3.65, w/n - .14, 2.5, ROOM, .07)
        south.panel(s, 8.45, w, .4, BAND, .08)
        if m.detail:
            for k in range(1, n):
                south.panel(s + w*(k/n-.5), 5.0, .08, 7.1, FRAME, .11)
            for k in (-1, 1):
                south.box(s + k*w/2, 4.92, .12, .2, 7.26, FRAME, .06)
            south.box(s, 12.1, w + .12, .2, .1, FRAME, .06)
            south.box(s, 4.9, w + .12, .3, .12, FRAME, .1)
    # Louvre and two service doors near the park.
    south.panel(-13.0 - W - 5/3, 5.0, 1.55, 3.4, metal("6d7678"), .1)
    south.panel(1.9, 2.0, 2.0, 2.5, metal("555d60"), .05)
    south.panel(4.5, 1.8, 1.1, 2.4, metal("70777a"), .05)
    if m.detail:
        for z in (4.75, 8.6, 12.5):
            south.panel((PINE[0]-W)/2, z, PINE[0]-W-.35, .045, "aaa395", .03)
        for x in (-16.4, -9.6, -8.3, -4.1):
            south.panel(x - W, 4.75, .045, 7.75, "b5ae9f", .025)


def planters(m):
    """Beds step down with the Pine Street sidewalk."""
    for i in range(7):
        x, z = -9.2 + 3.35*i, 1.7 - .5*i
        m.box(x, -15.45, FOOT, 3.35, .82, z + .45 - FOOT, CONCRETE, bottom=False)
        m.box(x, -15.45, z + .45, 2.95, .5, .6, leaf("6c8157"), bottom=False)


def lobby(m, east):
    """Full-height glass slot, held by the tall white frame."""
    a, b = KEARNY[5] + .15, 18.15
    s, w = (a+b)/2 - S, b - a
    m.quad((E-.3, a-.2, FOOT), (E-.3, b, FOOT), (E-.3, b, ROOF), (E-.3, a-.2, ROOF), TEAL)
    for f in range(5):
        z = -2.5 + 3.95*f
        if lit_bay("lobby", f, share=50) or f == 0:
            east.panel(s, z + .5, w - .5, 2.5, ROOM, -.24)
        if f:
            east.panel(s, z - .2, w, .5, BAND, -.22)
    if m.detail:
        for d in (-.45, .45):
            east.panel(s + d, -2.5, .08, 19.5, FRAME, -.18)
        east.box(s, .55, w + .1, 1.3, .16, FRAME, .3)
    m.box(E - .1, 18.62, FOOT, 1.0, .95, EAVE - FOOT - .35, FRAME, bottom=False)


def curve():
    """The wavy planter edge, from three easy bends."""
    return [(-12.6, 3.0), (-12.6, .2), (-11.8, -1.2), (-10, -2.1), (-7.5, -2.9), (-4.5, -2.8),
            (-2, -2.1), (.5, -1.9), (3, -2.5), (5.5, -3.5), (8, -4.2), (10, -3.8), (10.9, -2.4), (10.9, 3.0)]


def roof_park(m):
    m.cap([(W, S), (E, S), (E, 7), (W, 7)], DECK, PAVING)
    # Solid parapets, seen from the park side.
    m.box((W+E)/2, S + .33, DECK, E - W, .2, RIM - DECK - .3, FRAME, bottom=False)
    m.box(E - .33, (S + 6.6)/2 + .2, DECK, .2, 6.6 - S - .4, RIM - DECK - .3, FRAME, bottom=False)
    m.box((W + PINE[0])/2 - .05, S + .1, RIM - .04, PINE[0] - W - .1, .55, .1, FRAME)
    bed = curve()
    # Grass and flowers inside a pale seat wall.
    m.prism(bed, DECK, DECK + .55, "dad8d1", cap=leaf("7d8d57"))
    if m.detail:
        inner = [(x*.955 - .04, (y - .5)*.9 + .5) for x, y in bed]
        m.cap(inner, DECK + .72, leaf("70854e"))
        m.sides(inner, DECK + .55, inner, DECK + .72, leaf("70854e"))
        for i in range(13):
            x = -10.6 + 1.6*i
            y = -.4 + (1.1 if i % 3 == 0 else -.5 if i % 3 == 1 else .3)
            m.ellipsoid(x, y, DECK + .6, .75, .6, .62 + .15*(i % 2), leaf(("a39a55", "8a7a5c", "8f9d55")[i % 3]), 6, 4)
    # Taller shrubs against the fence.
    for i, x in enumerate((-9.6, -8.0, -3.2, -1.4, 4.6, 6.3, 8.1)):
        if m.detail:
            m.ellipsoid(x, 1.9, DECK + .6, .85, .7, 1.05, leaf("5f7a45"), 7, 5)
        elif i % 2 == 0:
            m.ellipsoid(x, 1.9, DECK + .6, 1.1, .8, 1.05, leaf("5f7a45"), 6, 4)
    if m.detail:
        # Picket fence between the public garden and the office terrace.
        for i in range(49):
            m.box(-12.5 + i*.49, 3.25, DECK, .07, .07, 2.45, FIN, bottom=False)
        m.box(-.74, 3.25, DECK + 2.1, 23.6, .06, .07, FIN)
        for a, b in ((W+.2, -12.6), (11.3, E-.5)):
            m.box((a+b)/2, 3.25, DECK, b - a, .07, 1.2, FIN, bottom=False)


def fifth_floor(m):
    """A long glass pavilion under one thin roof and a louvred canopy."""
    y0, x1 = 6.75, E - .35
    south, east = Wall(m, (W, y0), (x1, y0)), Wall(m, (x1, y0), (x1, KEARNY[5]))
    m.quad((W, y0, DECK), (x1, y0, DECK), (x1, y0, ROOF), (W, y0, ROOF), TEAL)
    m.quad((x1, y0, DECK), (x1, KEARNY[5], DECK), (x1, KEARNY[5], ROOF), (x1, y0, ROOF), TEAL)
    # Ledge between the box and the set-back upper glass.
    m.cap([(x1, y0), (E, y0), (E, KEARNY[5]), (x1, KEARNY[5])], DECK, FRAME)
    for wall, name, n in ((south, "terrace", 20), (east, "upper", 5)):
        step = wall.length / n
        for i in range(n):
            if lit_bay(name, i, share=30):
                wall.panel(step*(i+.5), DECK + .35, step - .16, 3.0, ROOM, .05)
            if m.detail and i:
                wall.panel(step*i, DECK, .08, ROOF - DECK, FRAME, .1)
        if m.detail:
            wall.panel(wall.length/2, DECK + 3.45, wall.length, .08, FRAME, .09)
    # Roof, with the raised white border on Pine and Kearny.
    m.cap([(W, y0), (E, y0), (E, N), (3.6, N), (3.6, 19.3), (-10, 19.3), (-10, NW), (W, NW)], ROOF, WHITE)
    m.box((W + E)/2 + .2, 7.1, ROOF - .1, E - W + .6, 1.4, EAVE - ROOF + .1, FRAME)
    m.box(E - .15, (7.8 + N)/2, ROOF - .1, 1.2, N - 7.8, EAVE - ROOF + .1, FRAME)
    m.box(8.85, N - .15, ROOF, 10.5, .3, .8, FRAME, bottom=False)
    m.box(W + .15, (7.8 + NW)/2, ROOF, .3, NW - 7.8, EAVE - ROOF + .1, PLASTER, bottom=False)
    # Canopy: four framed bays of slats over the terrace.
    a, b = -16.2, 14.4
    for i in range(5):
        x = a + (b-a)*i/4
        m.box(x, 5.15, 17.2, .16, 2.9, .3, FRAME)
        m.box(x, 3.85, DECK, .16, .16, 4.3, FRAME, bottom=False)
    m.box((a+b)/2, 3.8, 17.2, b - a + .16, .14, .32, FRAME)
    if m.detail:
        n = 72
        for i in range(n):
            x = a + (b-a)*(i+.5)/n
            m.box(x, 5.15, 17.3, .2, 2.6, .07, FRAME)
    else:
        for i in range(9):
            m.box((a+b)/2, 4.05 + i*.29, 17.3, b - a, .17, .07, FRAME)


def machinery(m):
    """White screen around the plant, and the higher north block."""
    x0, x1, y0, y1 = -16.2, 7.3, 9.75, 19.2
    top = 20.4
    for x, y, w, d in (((x0+x1)/2, y0, x1-x0, .16), (x1-.08, (y0+y1)/2, .16, y1-y0-.16),
                       (x0+.08, (y0+16.8)/2, .16, 16.8-y0-.16), (5.45, y1-.08, 3.5, .16)):
        m.box(x, y, ROOF, w, d, top - ROOF, SCREEN, bottom=False)
    m.box(-1.1, 12.85, ROOF, 14.4, 2.7, 3.1, UNIT, top="bcc0be", bottom=False)
    m.box(-10.3, 12.7, ROOF, 3.4, 1.5, 1.7, UNIT, bottom=False)
    m.box(-12.6, 15.4, ROOF, 3.9, 2.9, 1.75, UNIT, bottom=False)
    m.box(.5, 16.2, ROOF, 1.1, 4.4, 3.2, metal("c9cdcd"), bottom=False)
    m.box(4.6, 17.7, ROOF, 3.4, 1.2, 2.0, UNIT, bottom=False)
    if m.detail:
        for i in range(3):
            for y in (12.2, 13.5):
                m.column(2.0 + i*1.5, y, ROOF + 3.1, .53, .22, metal("6f787b"), 10, cap="3f474a")
        for i in range(7):
            m.box(-7.6 + i*1.25, 12.85, ROOF + 3.1, .07, 2.5, .08, FRAME, bottom=False)
        for x, y in ((9.7, 12), (11.6, 16.2), (-12.5, 22.2), (-14.7, 21.4)):
            m.box(x, y, ROOF, 1.1, .9, .5 if x > 0 else 1.45, UNIT, bottom=False)
    # North block over the garage court.
    m.box(-3.2, 23.15, ROOF - 1, 13.6, 7.7, 4.5, PLASTER, top=False, bottom=False)
    m.cap([(-9.8, 19.5), (3.4, 19.5), (3.4, 26.8), (-9.8, 26.8)], 20.55, WHITE)
    for x, y, w, d in ((-3.2, 26.85, 13.6, .3), (-3.2, 19.45, 13.6, .3),
                       (3.45, 23.15, .3, 7.1), (-9.85, 23.15, .3, 7.1)):
        m.box(x, y, 20.45, w, d, .5, FRAME, bottom=False)
    m.box((W - 10)/2, NW - .15, ROOF, -10 - W, .3, .8, PLASTER, bottom=False)
    # The two vents are the highest points, so both versions keep them.
    for x, y in ((-2.6, 21.6), (-.4, 22.3)):
        m.box(x, y, 20.55, .6, .6, 1.5, UNIT, bottom=False)


def rear(m):
    """Plain party walls. The park bank hides much of the real west side."""
    m.quad((W, NW, FOOT), (W, S, FOOT), (W, S, DECK), (W, NW, DECK), PLASTER)
    m.quad((W, NW, DECK), (W, 6.75, DECK), (W, 6.75, ROOF), (W, NW, ROOF), PLASTER)
    m.quad((3.6, NW, FOOT), (W, NW, FOOT), (W, NW, ROOF), (3.6, NW, ROOF), PLASTER)
    m.quad((3.6, N, FOOT), (3.6, NW, FOOT), (3.6, NW, ROOF), (3.6, N, ROOF), PLASTER)
    m.quad((E - .6, N, FOOT), (3.6, N, FOOT), (3.6, N, ROOF), (E - .6, N, ROOF), PLASTER)
    wall = Wall(m, (3.6, NW), (W, NW))
    for f in range(3):
        for i in range(5):
            on = lit_bay("north", f, i, share=22)
            if on or m.detail:
                wall.panel(2.6 + 3.8*i, 4.0 + 4.1*f, 2.1, 2.0, ROOM if on else DARK, .05)


def garage_court(m):
    """Low driveway behind the neighbouring garage's Kearny Street wall."""
    m.box(9.0, 27.2, FOOT, 10.6, 15.9, 2.2 - FOOT, "98978f", bottom=False)
    m.box(-6.8, 31.1, FOOT, 20.8, 8.1, 2.2 - FOOT, "98978f", bottom=False)
    x, y0, y1 = 14.9, 19.3, 34.9
    m.box(x, (y0+y1)/2, FOOT, 1.9, y1 - y0, 7.0 - FOOT, CONCRETE, bottom=False)
    wall = Wall(m, (x + .95, y0), (x + .95, y1))
    for s, w in ((3.9, 5.2), (11.2, 5.2)):
        wall.panel(s, -2.5, w, 3.6, "4d5150", .05)
        if m.detail:
            wall.panel(s, -.75, w, .1, FIN, .09)
    wall.box(7.6, 1.45, 14.6, 1.3, .4, "c9c5bb", .6)
    # Blank dark display board.
    wall.panel(7.6, 3.0, 6.6, 2.1, metal("3e4446"), .08)


def build(m):
    south, east = Wall(m, (W, S), (E, S)), Wall(m, (E, S), (E, N))
    stone_front(m, south)
    glass_box(m, south, east)
    street_level(m)
    planters(m)
    lobby(m, east)
    roof_park(m)
    fifth_floor(m)
    machinery(m)
    rear(m)
    garage_court(m)
    m.light(E + 1.2, 16.7, -.4, 4, "ffd3a0")
