"""A stepped glass slab in a staggered brick frame, with a lattice crown.

The tower fills the west half of a long podium. A pool pavilion and roof
lawn separate it from the low wedge on Flatbush Avenue.
"""
from math import radians
from art import (brick, curtain, glass, leaf, masonry, metal, pavers, rectangle,
                 lit, warm, washed)
from architecture import arcade

PLACE = dict(name="Hub", at=[-73.98053762, 40.68722659], angle=-26.723,
             group="tower", order=134, detail=84, view=[-30, -8, 88.0, 16.95, 55.0, -28],
             anchor=[-41, -9, 186], replace=[[-8.1, -3.97, 9, 9]])

# Survey outline of the whole parcel, counterclockwise from Livingston Street.
SITE = [(-61.7, 25.6), (-61.6, -5.3), (-71.1, -5.2), (-71.8, -25.3), (-41.8, -25.6), (-19.6,
        -24.1), (-19.5, -22.5), (71.8, -15.0), (71.4, 2.2), (47.5, 18.9), (37.0, 3.8), (-25.6,
        4.2), (-25.6, 25.6)]
STREETS = (3, 4, 6, 7, 8, 12)

DECK, BELLY, ROOF = 6.5, 27.0, 175.9
FLOOR = (ROOF-BELLY)/48
GROUP = 3*FLOOR                      # the brick grid frames three storeys at a time

RED = brick("9a5140")
WHITE = metal("d3dade")
PANE = curtain("7fa3b8")
STONE = masonry("b4b2ac")
CONCRETE = masonry("c3c4c1")
MEMBRANE = "e4e5e1"
FRAME = washed("e2deee")
GLOW = lit("d9d0f2")                 # the crown is lit pale violet after dark

# North face of the slab, shared by all three height tiers.
NORTH = [(-11.5, -4.5), (-25.5, -4.5), (-25.5, 1.4), (-53.5, 1.4), (-53.5, -1.2), (-59, -1.2)]
SOUTH = [(-42.5, -21), (-42.5, -18.7), (-27, -18.7), (-27, -16.5), (-11.5, -16.5)]
LOW = [(-71, -23.5), (-57.5, -23.5), (-57.5, -21), *SOUTH, *NORTH, (-59, -5.4), (-71, -5.4)]
MID = [(-65.5, -21), *SOUTH, *NORTH, (-59, -7), (-65.5, -7)]
HIGH = [(-59, -18.7), *SOUTH[2:], *NORTH]


def level(group):
    return BELLY+GROUP*group


def floors(m, plan, first, last, exposed, skip=()):
    """White slab edges, slim mullions and the small dark vents under the sills."""
    for i, w in enumerate(m.walls(plan)):
        if i in skip:
            continue
        if i in exposed:
            w.panel(w.length/2, BELLY+last*FLOOR-.55, w.length, .55, WHITE, .12)
            w.panel(w.length/2, BELLY+last*FLOOR, w.length, .9, WHITE, 0)
        if not m.detail:
            continue
        for j in range(first, last):
            w.panel(w.length/2, BELLY+j*FLOOR, w.length, .3, WHITE, .1)
        if w.length > 10:
            n = round(w.length/4.6)
            for k in range(1, n):
                w.panel(w.length*k/n, BELLY+first*FLOOR, .16, (last-first)*FLOOR, WHITE, .08)


def grid(w, a, b, low, high, bay=3.7):
    """Brick piers and a belt every third floor. Free corners stay glazed."""
    z, top = level(low), level(high)
    n = max(1, round((b-a)/bay))
    for j in range(n+1):
        s = a+(b-a)*j/n
        if s < .1 or s > w.length-.1:
            continue
        w.panel(min(max(s, .5), w.length-.5), z, 1.0, top-z, RED, .2)
    for g in range(low, high+1):
        w.panel((a+b)/2, level(g)-1.0, b-a, 1.0, RED, .24)


def tower(m):
    # The brick foot is set in below the projecting glass end.
    foot = [(x, y) for x, y in LOW]
    foot[6:9] = [(-27, -15.2), (-14, -15.2), (-14, -5.6)]
    foot[9] = (-25.5, -5.6)
    m.prism(foot, DECK, BELLY, PANE, cap=False)
    for w in m.walls(foot):
        if w.length < 3:
            w.panel(w.length/2, BELLY-1, w.length, 1, RED, .24)
            w.panel(w.length/2, BELLY-1-GROUP, w.length, 1, RED, .24)
            continue
        n = max(2, round(w.length/3.7))
        for j in range(n+1):
            w.panel(.5+(w.length-1)*j/n, DECK, 1, BELLY-DECK, RED, .2)
        for g in (-2, -1, 0):
            w.panel(w.length/2, level(g)-1, w.length, 1, RED, .24)
    m.box(-19.2, -10.5, BELLY-.4, 15.6, 12.1, .4, "c9cfd1")

    m.prism(LOW, BELLY, level(14), PANE, pavers("c8bca8"))
    m.prism(MID, level(14), level(15), PANE, pavers("a9adae"))
    m.prism(HIGH, level(15), ROOF, PANE, MEMBRANE)
    # Parapets sit only where a tier ends, so shared faces run on unbroken.
    floors(m, LOW, 0, 42, (0, 1, 14, 15), skip=(15,))
    floors(m, MID, 42, 45, (0, 1, 12, 13))
    floors(m, HIGH, 45, 48, range(len(HIGH)))

    w = m.walls(LOW)
    # The brick climbs westward in steps on both long faces.
    grid(w[0], 0, w[0].length, 0, 14)
    grid(w[1], 0, w[1].length, 0, 14)
    grid(w[2], 0, w[2].length, 0, 11)
    grid(w[3], 0, w[3].length, 0, 11)
    grid(w[4], 0, w[4].length, 0, 4)
    grid(w[5], 0, w[5].length, 0, 4)
    for a, b, high in ((0, 5, 4), (5, 12, 6), (12, 19, 9), (19, 28, 11)):
        grid(w[10], a, b, 0, high)
    for i, high in ((9, 4), (11, 11), (12, 11), (13, 14), (14, 14)):
        grid(w[i], 0, w[i].length, 0, high)

    # The west end is a brick wall, blank where a neighbour could be built.
    end = w[15]
    c = end.length/2
    end.panel(c, BELLY, end.length, level(7)-BELLY, RED, .2)
    columns = ((1.0, 2.0), (4.7, 3.0), (7.8, .9), (10.3, .9), (13.4, 3.0), (17.1, 2.0))
    edge = 0
    for s, width in (*columns, (end.length, 0)):
        right = s-width/2
        if right-edge > .1:
            end.panel((edge+right)/2, level(7), right-edge, level(14)-level(7), RED, .2)
        edge = s+width/2
    for g in range(7, 15):
        end.panel(c, level(g)-1.0, end.length, 1.0, RED, .24)
    if m.detail:
        for j in range(21, 42):
            if j % 3:
                for s in (7.8, 10.3):
                    end.panel(s, BELLY+j*FLOOR-.7, .9, 1.4, RED, .22)
        # Through-wall vents in the glass end, staggered by room.
        for wall, spots in ((m.walls(LOW)[7], (2.2, 6.2, 9.8)), (m.walls(LOW)[6], (3.4, 11.5)),
                            (m.walls(LOW)[8], (4, 10.5))):
            for j in range(48):
                for s in spots:
                    wall.panel(s, BELLY+j*FLOOR+.36, 1.15, .42, "4a565e", .11)
    end.panel(c, level(14), end.length, .9, WHITE, 0)


def crown(m):
    """Open steel lattice around the tanks on the east half of the roof."""
    m.box(-48, -8.6, ROOF, 16, 8, 4.8, "d5d9d9", top=MEMBRANE)
    m.box(-35.5, -10, ROOF, 6, 6, 3.4, "d5d9d9", top=MEMBRANE)
    m.box(-28.3, -12.2, ROOF, 5.4, 2.6, 3, metal("8d9a9f"))      # surveyed cooling tower
    for x in (-23, -16.3):
        m.column(x, -10.3, ROOF+1.4, 2.6, 4.4, "8b6b4c", 14 if m.detail else 8, cap=False)
        m.column(x, -10.3, ROOF+5.8, 2.8, 1.1, "b08a60", 14 if m.detail else 8, .1)
        m.box(x, -10.3, ROOF, 3.2, 3.2, 1.4, "69757a")
    z, top = ROOF+1.6, 186.0
    outer = [(-38.5, -4.9), (-12, -4.9), (-12, -16.1), (-38.5, -16.1)]
    inner = [(-38.5, -6.1), (-13.2, -6.1), (-13.2, -14.9), (-38.5, -14.9)]
    for path in (outer, inner):
        for h in (z, top):
            m.rail([(*p, h) for p in path], .13, GLOW if path is outer else FRAME, 4)
    for x, y in ((-38.5, -5.5), (-30, -5.5), (-21.5, -5.5), (-12.8, -5.5),
                 (-12.8, -15.5), (-21.5, -15.5), (-30, -15.5), (-38.5, -15.5)):
        m.box(x, y, ROOF, .55, .55, top-ROOF, FRAME)
    rows = 6 if m.detail else 3
    for path in (outer, inner) if m.detail else (outer,):
        for a, b in zip(path, path[1:]):
            w = m.wall(a, b)
            for j in range(1, rows):
                h = z+(top-z)*j/rows
                m.wire(w.pt(0, h), w.pt(w.length, h), .06, FRAME)
            n = round(w.length/(1.5 if m.detail else 3))
            for k in range(n+1):
                s = w.length*k/n
                m.wire(w.pt(s, z), w.pt(s, top), .06, FRAME)
    if m.detail:
        for a, b, c, d in zip(outer, outer[1:], inner, inner[1:]):
            u, v = m.wall(a, b), m.wall(c, d)
            n = round(u.length/3)
            for k in range(n+1):
                for h in (z, top):
                    m.wire(u.pt(u.length*k/n, h), v.pt(v.length*k/n, h), .06, FRAME)


def podium(m):
    arcade(m, SITE, DECK, STONE, glass("4c5c64"), bay=5.3, sides=STREETS,
           cap=pavers("cfc8ba"))
    for i in STREETS:
        w = m.walls(SITE)[i]
        n = max(1, round(w.length/5.3))
        for j in range(n):
            if (3*j+i) % 5 < 2:
                step = w.length/n
                w.panel(step*(j+.5), .5, step*.7, 4.6, warm("6b6a66"), .1)
    # Livingston Street wing and its narrow side terrace.
    wing = [(-61.7, 25.6), (-61.6, 4.2), (-34, 4.2), (-34, 25.6)]
    m.prism(wing, DECK, 12.4, STONE, MEMBRANE)
    front = m.walls(wing)[3]
    front.row(5, 7.6, 3.4, 3.9, curtain("6f8c9b"), .6, .06)
    # Double-height lobby on Schermerhorn Street.
    lobby = [(-41.6, -25.4), (-19.8, -23.9), (-19.8, -16), (-41.6, -16)]
    m.prism(lobby, DECK, 13.4, STONE, cap=False)
    w = m.walls(lobby)[0]
    w.panel(11.5, .4, 11, 12.6, curtain("7896a3"), .32)
    w.box(5.3, 0, .7, 1.8, 13.2, RED, .7)
    if m.detail:
        for j in range(1, 6):
            w.panel(6+j*11/6, .4, .14, 12.6, WHITE, .36)
        w.panel(11.5, 6.3, 11, .5, WHITE, .37)
    # Pool pavilion under a thin projecting roof.
    pool = [(-20, -20.6), (13.2, -17.8), (13.2, -4), (-20, -4)]
    m.prism(pool, DECK, 13.4, curtain("83aab8"), cap=False)
    roof = [(-41.9, -25.6), (-19.7, -24), (-19.7, -22.3), (16, -19.4), (16, -1.6), (-41.9, -1.6)]
    m.prism(roof, 13.4, 14.2, "dfe0dc", MEMBRANE, bottom=True)
    if m.detail:
        for w in m.walls(pool)[:3]:
            n = round(w.length/3)
            for j in range(n+1):
                w.panel(w.length*j/n, DECK, .16, 6.9, WHITE, .06)
            w.panel(w.length/2, 10.3, w.length, .35, WHITE, .08)
    m.box(.8, -9.8, 14.2, 13, 4.6, .7, "b9b6aa", top=glass("3c5878"))
    if m.detail:
        for j in range(1, 10):
            m.box(-5.7+1.3*j, -9.8, 14.9, .13, 4.2, .08, WHITE, bottom=False)


def garden(m):
    z = DECK
    # Lawn within bands of timber and pale paving.
    m.box(33, -8.4, z, 14, 10.8, .25, "6fa04c", bottom=False)
    wood = "a06d4d"
    for x, y, w, d in ((20.7, -4, 7, 1), (20.7, -8, 7, 1), (20.7, -12, 7, 1),
                       (20.7, -16, 7, 1), (47, -4.5, 9, 1), (47, -9, 9, 1), (47, -13, 9, 1)):
        m.box(x, y, z, w, d, .1, wood, bottom=False)
    hedge = leaf("5e8748")
    beds = [m.wall((17, -18.6), (54, -15.6)), m.wall((-18, -21.7), (15, -19)),
            m.wall((-57, -24.6), (-43, -24.7))]
    for w in beds:
        w.box(w.length/2, z, w.length, 1.2, .7, STONE)
        w.box(w.length/2, z+.7, w.length-.4, .9, .8, hedge)
    m.box(33, 1.8, z, 13, 2.6, .9, hedge, bottom=False)
    for x, y, h in ((28, 1.8, 6), (32, 2, 7), (36.5, 1.8, 6), (42, 4.5, 7), (45.5, 1, 6),
                    (51.5, -3.5, 6), (52.5, -9, 5), (24, -17.2, 4), (44, -15.4, 4),
                    (-30, 9, 5), (-30, 16, 5), (-30, 22, 4)):
        m.tree(x, y, z, h, "birch")
    # White pergolas between the pavilion and the Livingston Street backs.
    for x in (-15, -5, 4.5, 14):
        for dx in (-2.5, 2.5):
            m.box(x+dx, 3.3, z, .25, .25, 3, WHITE)
        m.box(x, 3.3, z+3, 6, .3, .3, WHITE)
        if m.detail:
            for k in range(4):
                m.box(x-2.4+1.6*k, 2, z+3.3, .18, 3.4, .2, WHITE)
    if m.detail:
        for x in (18.6, 22.4):
            for y in (-5.8, -9.8, -13.8):
                m.box(x, y, z, 2, .8, .45, "e6e0d2", bottom=False)
        for x, y in ((45, -6.7), (48.5, -6.7), (45, -11), (48.5, -11)):
            m.box(x, y, z, 1.5, 1.5, .6, "77706a", bottom=False)
    for i in (6, 10):
        w = m.walls(SITE)[i]
        a, b = (35.5, 75) if i == 6 else (9.5, w.length)
        w.panel((a+b)/2, z, b-a, 1.1, STONE, 0)


def wedge(m):
    """Concrete and glass block that turns the corner at Flatbush Avenue."""
    ring = [(55, -16.4), (71.8, -15), (71.4, 2.2), (47.5, 18.9), (40.9, 9.4), (55, -.6)]
    m.prism(ring, DECK, 17, CONCRETE, MEMBRANE)
    for i in (0, 1, 2):
        w = m.walls(ring)[i]
        n = round(w.length/4.2)
        for z in (7.5, 12.2):
            w.row(n, z, 3.5, w.length/n-.8, curtain("6f8c9b"), .4, .08)
        w.panel(w.length/2, 16.4, w.length, .6, WHITE, .12)
    m.box(61, -10.4, 17, 3.8, 7.4, 2.8, "c9cbc8", top=MEMBRANE)
    a = radians(-35)
    # The surveyed cooling tower stands inside an open screen.
    m.box(56.4, 6.5, 17, 8.6, 2.2, 2.2, metal("8d9a9f"), a)
    for w in m.walls(rectangle(56, 6.6, 15, 6.2, a)):
        w.box(w.length/2, 17, w.length, .25, 2.5, "aeb4b4")
    if m.detail:
        w = m.wall((52.9, 9.0), (59.9, 4.1))
        for j in range(4):
            m.column(*w.xy(w.length*(j+.5)/4), 19.2, .8, .15, "47545b", 8)


def build(m):
    podium(m)
    tower(m)
    crown(m)
    garden(m)
    wedge(m)
