"""1 Worth Street, the 1896 Goelet warehouse by McKim, Mead & White."""
from math import cos, sin, pi
from art import brick, ceramic, circle, glass, leaf, metal, warm

# The footprint in metres. The front faces Worth Street along -Y.
W, E, S, N = -8.59, 5.57, -13.19, 17.33
WING = -2.56
RING = [(W, S), (E, S), (E, N), (WING, N), (WING, .14), (-4.07, .14),
        (-4.07, -2.26), (-7.8, -2.26), (-7.8, -3.96), (W, -3.96)]

PLACE = dict(name="1 Worth Street", at=[-74.0084443, 40.7183173], angle=-30.8145,
             group="building", view=[-1.5, -1, 10, 19.65, 54, 47],
             anchor=[-1.5, -6, 23], detail=60,
             replace=[[(W+.3, S+.3), (E-.3, S+.3), (E-.3, N-.3), (WING+.3, N-.3),
                       (WING+.3, -.2), (-3.8, -.2), (-3.8, -2.6), (W+.3, -4.3)]])

BUFF = brick("dcc7a6")
SIDE = brick("c2ae96")
STUCCO = "c4b9a7"
STONE = "d6c3a3"
IRON = metal("70767a")
DARK = metal("33363a")
FRAME = metal("4b4743")
BROWN = metal("51433b")
GREY = "827e79"
SEDUM = "7f9153"
MEADOW = "8a985a"
GRAVEL = "8d897f"
DECK = "8b7764"
RAIL = metal("292c2f")
COPING = metal("a39e94")

ROOF = 19.9
BASE = 4.55
ARCADE = 17.0
RECESS = .22
BAYS = 7
OPEN = 1.12


def pane(side, floor, bay):
    """The same few rooms are occupied at both levels of detail."""
    n = (side*83 + floor*151 + bay*89 + floor*bay*67 + 7)**2 % 101
    return warm("93a0a2") if n < 21 else glass(("4c5b64", "586870", "44525c")[n % 3])


def sash(m, wall, s, z, w, h, paint, out, arched=False):
    if arched:
        wall.arch(s, z, w, h, paint, out, 8 if m.detail else 5)
    else:
        wall.panel(s, z, w, h, paint, out)
    if m.detail:
        wall.panel(s, z, .06, h-.04, FRAME, out+.025)
        wall.panel(s, z+h*.49, w, .08, FRAME, out+.04)
        for side in (-1, 1):
            wall.panel(s+side*(w/2-.035), z, .07, h-(w/2 if arched else 0), FRAME, out+.03)


def front(m):
    wall = m.wall((W, S), (E, S))
    pitch = (wall.length-.5)/BAYS
    middle = [.25+pitch*(i+.5) for i in range(BAYS)]

    # Piers stand in front of recessed windows and spandrels for four floors.
    stops = [0] + [s+d*OPEN/2 for s in middle for d in (-1, 1)] + [wall.length]
    for a, b in zip(stops[::2], stops[1::2]):
        wall.box((a+b)/2, BASE, b-a, RECESS, ARCADE-BASE, BUFF, -RECESS/2, top=False)
    spring = 15.72
    steps = 8 if m.detail else 5
    for bay, s in enumerate(middle):
        arc = [(s+OPEN/2*cos(pi*i/steps), spring+OPEN/2*sin(pi*i/steps))
               for i in range(steps+1)]
        for (a, za), (b, zb) in zip(arc, arc[1:]):
            m.quad(wall.pt(b, zb, 0), wall.pt(a, za, 0),
                   wall.pt(a, ARCADE, 0), wall.pt(b, ARCADE, 0), BUFF)
            if m.detail:
                m.quad(wall.pt(a, za, 0), wall.pt(b, zb, 0),
                       wall.pt(b, zb, -RECESS), wall.pt(a, za, -RECESS), SIDE)
        for floor in range(4):
            z = 5.05 + floor*3.1
            arched = floor == 3
            sash(m, wall, s, z, OPEN-.06, 1.95 if not arched else spring+OPEN/2-z-.03,
                 pane(0, floor+2, bay), -RECESS+.04, arched)
            if m.detail:
                wall.box(s, z-.17, OPEN, .24, .17, STONE, -.1)
                if not arched:
                    wall.panel(s, z+1.95, OPEN, .2, STONE, -RECESS+.05)
        # The narrow sixth floor sits over a continuous stringcourse.
        sash(m, wall, s, 17.6, OPEN-.04, 1.72, pane(0, 6, bay), .035)
        if m.detail:
            wall.box(s, 17.47, OPEN+.16, .14, .13, STONE, .06)
            wall.panel(s, 19.32, OPEN+.3, .25, STONE, .05)
            wall.box(s, 19.3, .2, .14, .4, STONE, .06)
            wall.box(s, 16.26, .2, .14, .42, STONE, .06)

    wall.box(wall.length/2, ARCADE, wall.length, RECESS, 3.15, BUFF, -RECESS/2)
    wall.box(wall.length/2, ARCADE, wall.length+.04, .16, .19, STONE, .07)
    # The restored cornice.
    wall.box(wall.length/2, 20.1, wall.length, .5, .3, BROWN, .02)
    wall.box(wall.length/2, 20.4, wall.length+.12, .82, .22, BROWN, .12)
    wall.box(wall.length/2, 20.62, wall.length+.2, 1.0, .16, BROWN, .2)
    if m.detail:
        for i in range(36):
            wall.box(.2+i*(wall.length-.4)/35, 20.22, .17, .16, .18, BROWN, .34)
    storefront(m, wall)


def storefront(m, wall):
    # Grey cast iron with a recessed loading front between two entrances.
    wall.box(wall.length/2, -.6, wall.length, RECESS-.04, BASE+.6, DARK, -.13, top=False)
    wall.box(wall.length/2, 3.95, wall.length, .3, .42, IRON, .03)
    wall.box(wall.length/2, 4.37, wall.length+.08, .46, .18, IRON, .1)
    for s, w in ((.32, .64), (2.45, .4), (6.35, .3), (11.72, .4), (13.84, .64)):
        wall.box(s, -.6, w, .28, 4.55, IRON, .02)

    # Left commercial door, right residential door. Both have lit transoms.
    for s in (1.45, 12.72):
        w = 1.6
        wall.panel(s, 0, w, 3.95, IRON, .0)
        wall.panel(s, 2.75, 1.4, .75, warm("a99a7d"), .035)
        for d in (-.36, .36):
            wall.panel(s+d, .55, .5, 1.85, glass("4a5860"), .035)
        if m.detail:
            wall.panel(s, .1, .05, 2.45, DARK, .06)
            wall.box(s, 2.52, w, .12, .12, IRON, .05)
            wall.box(s, -.1, w+.1, .5, .2, "9b978f", .25)

    # A closed grey roller, a blank plaque and the florist's black timber front.
    wall.panel(4.4, 0, 3.5, 3.5, metal("858a8c"), .0)
    wall.panel(9.03, 0, 4.95, 3.5, DARK, .0)
    wall.box(4.4, 3.38, 3.5, .5, .6, IRON, .2)
    wall.box(9.03, 3.38, 4.95, .42, .55, IRON, .16)
    for d in (-.46, .46):
        wall.panel(8.72+d, 1.25, .56, 1.0, warm("9f8b69"), .035)
    if m.detail:
        for i in range(1, 9):
            wall.box(4.4, i*.38, 3.5, .04, .04, IRON, .02)
        wall.panel(4.4, 1.5, 1.9, 1.05, ceramic("ded9ce"), .055)
        for s in (6.85, 7.75, 8.72, 9.7, 10.6, 11.3):
            wall.panel(s, .05, .05, 3.25, metal("54585b"), .035)
        for s in (2.65, 5.75, 7.0, 10.95):
            x, y = wall.xy(s, .62)
            m.column(x, y, -.1, .2, .62, "aaa291", 8, .3)
            m.ellipsoid(x, y, .85, .36, .36, .42, leaf("56713f"), 7, 4)
        x, y = wall.xy(2.45, .3)
        m.light(x, y, 3.3, 3.5, "ffb975", True)


def openings(m):
    """Lot-line and wing windows overlook the Hudson Street car park."""
    west = m.wall((W, -3.96), (W, S))
    # Old plaster covers part of the exposed masonry.
    west.panel(west.length/2, -.6, west.length, 7.9, STUCCO, .02)
    for bay, s in enumerate((2.1, 5.1)):
        for floor in range(3, 7):
            if bay == 1 and floor in (3, 5):
                continue
            side_window(m, west, s, floor, 1, bay)
    wing = m.wall((WING, N), (WING, .14))
    wing.panel(wing.length/2, -.6, wing.length, 4.7, STUCCO, .02)
    for bay in range(5):
        for floor in range(2, 7):
            side_window(m, wing, 1.9+bay*3.3, floor, 2, bay)
    court = m.wall((-4.07, -2.26), (-7.8, -2.26))
    for floor in range(2, 7):
        side_window(m, court, court.length/2, floor, 3, 0)


def side_window(m, wall, s, floor, side, bay):
    z = 5.15 + (floor-2)*3.07
    sash(m, wall, s, z, 1.05, 1.75, pane(side, floor, bay), .045)
    if m.detail:
        wall.box(s, z-.14, 1.25, .14, .14, STONE, .06)
        wall.panel(s, z+1.75, 1.25, .17, SIDE, .05)


def fence(m, points, z, h=1.0, step=.32):
    if not m.detail:
        return
    for a, b in zip(points, points[1:]):
        for up in (.12, h):
            m.wire((*a, z+up), (*b, z+up), .025, RAIL)
        n = max(1, round(((b[0]-a[0])**2+(b[1]-a[1])**2)**.5/step))
        for i in range(n+1):
            t = i/n
            p = a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t
            m.wire((*p, z), (*p, z+h), .025 if i % 5 == 0 else .011, RAIL)


def roof(m):
    m.cap(RING, ROOF, GRAVEL)
    # Low walls follow the stepped edge. The cornice closes the front.
    top = ROOF+.5
    for a, b in ((RING[-1], RING[0]), (RING[-2], RING[-1]), (RING[-3], RING[-2]),
                 (RING[-4], RING[-3]), (RING[-5], RING[-4]), ((WING, 12.96), RING[4]),
                 ((E, S), (E, 12.95))):
        wall = m.wall(a, b)
        wall.box(wall.length/2, ROOF-.02, wall.length, .28, .5, SIDE, -.14, top=COPING)
    front_wall = m.wall((W, S), (E, S))
    front_wall.box(front_wall.length/2, ROOF, front_wall.length, .3, .74, SIDE, -.36, top=COPING)

    # Sedum covers the front of the roof. Decks and a skylight interrupt it.
    z = ROOF+.09
    m.cap([(W+.32, S+.62), (E-.32, S+.62), (E-.32, .25), (-2.0, .25),
           (-3.75, -.2), (-3.75, -2.62), (-7.45, -2.62), (-7.45, -4.3), (W+.32, -4.3)], z, SEDUM)
    m.box(-6.45, -10.85, ROOF, 3.5, 3.2, .22, DECK, bottom=False)
    m.box(-2.9, -1.5, ROOF, 1.75, 2.2, .24, "a49c90", bottom=False)
    m.box(1.35, 5.1, ROOF, 7.2, 8.6, .2, DECK, bottom=False)
    m.box(1.35, 10.75, ROOF, 7.2, 2.5, .14, MEADOW, bottom=False)
    if m.detail:
        for x, y, r, tint in ((-.5, -9.8, 1.9, MEADOW), (2.9, -5.2, 1.7, MEADOW),
                              (-5.6, -5.3, 1.35, MEADOW), (3.3, -11.0, 1.1, "6d8249")):
            m.cap([(a, y+(b-y)*.72) for a, b in circle(x, y, r, 16)], z+.05, tint)
        # A narrow stepping path between the front deck and the rear door.
        path = [(-4.7, -10.0), (-2.6, -8.1), (-1.5, -5.2), (.4, -2.8), (1.5, .25)]
        for (a, b), (c, d) in zip(path, path[1:]):
            for i in range(3):
                t = (i+.5)/3
                m.box(a+(c-a)*t, b+(d-b)*t, z, .55, .48, .06, "9b968a", .5, bottom=False)
        for i in range(1, 12):
            m.box(1.35, .8+i*.717, ROOF+.2, 7.2, .035, .012, "6e5e50", bottom=False)
        for x, y in ((3.9, -8.4), (-1.8, -11.6), (4.5, -1.4), (-7.4, -5.2)):
            m.ellipsoid(x, y, z+.32, .5, .45, .46, leaf("839156"), 7, 4)

    # Pitched skylight near the west rail.
    x, y = -6.75, -7.35
    m.box(x, y, ROOF, 1.9, 1.5, .34, DARK, top=False, bottom=False)
    ridge = [(x-.55, y), (x+.55, y)]
    a, b, c, d = [(x+u, y+v, ROOF+.34) for u, v in ((-.95, -.75), (.95, -.75), (.95, .75), (-.95, .75))]
    p, q = [(*r, ROOF+.72) for r in ridge]
    light = glass("9db2b8")
    m.quad(a, b, q, p, light)
    m.quad(c, d, p, q, light)
    m.tri(b, c, q, light)
    m.tri(d, a, p, light)
    if m.detail:
        for u, v in ((a, p), (b, q), (c, q), (d, p), (p, q)):
            m.beam(u, v, .035, DARK, 4)

    # The capped brick chimney at the inner corner and slim white flues.
    m.box(-2.0, .72, ROOF, .95, .8, 1.35, brick("9c6852"), bottom=False)
    m.box(-2.0, .72, ROOF+1.35, 1.1, .95, .12, "80756d")
    m.box(-2.0, .72, ROOF+1.47, .5, .5, .5, "4d4946", bottom=False)
    if m.detail:
        for x in (-1.2, -.95):
            m.column(x, .72, ROOF, .075, 1.15, "e8e5dc", 6)
        for x, y in ((2.7, -2.3), (3.3, -7.0)):
            m.column(x, y, ROOF, .24, .5, metal("b7bab8"), 9)
            m.dome(x, y, ROOF+.5, .34, .24, metal("c7cac8"), 9, 3)
        furniture(m)

    # The rear roof steps up beside the tall grey stair enclosure.
    rear = [(WING, 12.96), (1.48, 12.96), (1.48, 15.83), (E, 15.83), (E, N), (WING, N)]
    m.prism(rear, ROOF, 22.1, GREY, cap="8a7664")
    stair = [(1.48, 12.96), (E, 12.96), (E, 15.83), (1.48, 15.83)]
    m.prism(stair, ROOF, 26.18, GREY, cap="a5a39d")
    for wall in m.walls(stair):
        wall.box(wall.length/2, 26.05, wall.length, .16, .25, COPING, -.03, top=COPING)
    face = m.wall(stair[0], stair[1])
    face.panel(2.75, ROOF+.2, .95, 2.1, "e6e2d8", .04)
    # Pale coping seen running across the foot of the raised roof.
    m.box(-.6, 12.55, ROOF, 3.8, .55, .7, "cfcac0", bottom=False)
    if m.detail:
        face.box(2.75, ROOF+2.36, 1.25, .5, .1, COPING, .22)
        x, y = face.xy(1.95, .25)
        m.light(x, y, ROOF+2.0, 3, "ffc184", True)
        for s in (.55, 1.15):
            x, y = face.xy(s, .3)
            m.column(x, y, ROOF+3.1, .22, .45, metal("c9cac7"), 8)
        # Private terrace planters.
        m.box(-.4, 16.75, 22.1, 3.7, .6, .55, "5d4538", bottom=False)
        for x, tint in ((-1.65, "a9793f"), (-.5, "7e9549"), (.75, "9aa94d")):
            m.ellipsoid(x, 16.7, 23.15, .62, .5, .72, leaf(tint), 7, 5)

    fence(m, [(W+.14, S+.7), (W+.14, -4.1), (-7.66, -4.1), (-7.66, -2.4),
              (-4.21, -2.4), (-4.21, 0), (-2.7, 0), (-2.42, .3), (-2.42, 12.8)], top)
    fence(m, [(WING+.1, 13.05), (WING+.1, N-.1)], 22.1)
    fence(m, [(WING+.1, 13.05), (1.4, 13.05)], 22.1)


def furniture(m):
    z = ROOF+.2
    cream = "e5dfd2"
    # Timber lattice between the sedum and the common terrace.
    for h in (.12, .45, .78):
        m.box(1.95, .52, ROOF+h, 6.2, .05, .11, "8a6d53")
    for i in range(9):
        m.box(-1.05+i*.75, .52, ROOF, .09, .09, .98, "7a604b", bottom=False)
    for x, y, w, d in ((-2.75, -1.95, 1.25, .75), (3.7, 9.0, 2.0, .75),
                       (.4, 9.0, 1.7, .75), (-6.9, -11.7, 1.7, .7)):
        m.box(x, y, z, w, d, .38, cream, bottom=False)
        m.box(x, y+(.3 if y > 0 else -.28), z+.38, w, .16, .38, cream, bottom=False)
    m.box(1.0, 4.4, z+.68, 1.9, .9, .07, "765b46")
    for sx in (-.75, .75):
        m.box(1.0+sx, 4.4, z, .1, .7, .68, "765b46", top=False, bottom=False)
    for sy in (-.8, .8):
        m.box(1.0, 4.4+sy, z, 1.7, .32, .42, "9a7a5d", bottom=False)
    m.column(1.0, 4.4, z, .035, 2.45, "ddd5c5", 6)
    m.column(1.0, 4.4, z+2.05, 1.4, .5, "ddcfb4", 8, 0)
    for x, y in ((4.5, 2.0), (-1.6, 3.1), (4.5, 6.4)):
        m.box(x, y, z, .7, .7, .5, "6d5a4b", bottom=False)
        m.ellipsoid(x, y, z+.95, .48, .48, .62, leaf("6e8747"), 7, 4)


def build(m):
    core = [(W, S+RECESS), (E, S+RECESS)] + RING[2:]
    walls = m.walls(core)
    for i, ((a, b), wall) in enumerate(zip(zip(core, core[1:]+core[:1]), walls)):
        m.quad((*a, -.6), (*b, -.6), (*b, ROOF), (*a, ROOF), BUFF if i == 0 else SIDE)
    front(m)
    openings(m)
    roof(m)
