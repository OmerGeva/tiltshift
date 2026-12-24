"""420 Montgomery Street, also 450 California. Local metres. See source.json.

+X runs along California Street towards Leidesdorff, +Y towards Sacramento.
The 1959 block has a south half under a thin floating roof, a lower north
wing, and a one-room granite portal reaching west to Montgomery Street.
"""
from math import cos, pi, sin
from art import glass, lit, metal, window

WEST, EAST, SOUTH, NORTH = -13.1, 18.9, -41.3, 43.0
SEAM = 3.0        # south block | north wing
WING = -8.9       # west wall of the north wing
NOTCH = .3        # 456 Montgomery fills the corner north of here
BASE = 10.8       # two-storey banking hall
DECK = 54.4       # terrace of the south block, roof of the north wing
EAVE = 59.4
FLOOR = (DECK - BASE) / 10
PORTAL = (-39.6, -13.1, -5.9, 9.4)

PLACE = dict(name="420 Montgomery Street", at=[-122.4023194, 37.7934072], angle=9.0,
             group="building", order=82, detail=54,
             view=[1, -9, 48, 18.45, 49, -20],
             replace=[[(-39.9, -5.8), (-13.0, -6.1), (-13.1, -41.9), (19.0, -40.6),
                       (18.6, 44.0), (-8.6, 43.8), (-9.2, 0.3), (-19.6, 0.3),
                       (-19.6, 9.6), (-39.6, 9.7)]])

MARBLE = "dedfda"
PLINTH = "cfd1cf"
WHITE = "dfdcd2"
ALUMINUM = "c3cacf"
RIB = "a3adb4"
FRAME = "a4acb0"
DARK = glass("3f515c")
SHADE = glass("71828a")
ROOM = window("56666f")   # dark by day, occupied at night
ROOF = "c9c8c1"
GRANITE = "bd9776"
SOFFIT = "8b8a84"


def pane(side, bay, floor):
    """Same rooms at both levels of detail."""
    n = (side*53 + bay*37 + floor*71 + bay*floor*13 + side*floor*29) % 97
    return ROOM if n < 15 else SHADE if n < 31 else DARK


def strips(m, w, side, start, end, count, *, share=.62):
    """Window bays between marble piers, with ribbed aluminium spandrels."""
    step = (end-start)/count
    width = step*share
    for i in range(count):
        s = start + step*(i+.5)
        w.panel(s, BASE+.45, width, DECK-BASE-.75, ALUMINUM, .05)
        if m.detail:
            for k in (-.3, -.1, .1, .3):
                w.panel(s+k*width, BASE+.45, .07, DECK-BASE-.75, RIB, .08)
        for f in range(10):
            z = BASE + f*FLOOR + 1.55
            w.panel(s, z, width, 2.3, pane(side, i, f), .12)
            if m.detail:
                w.panel(s, z, .09, 2.3, ALUMINUM, .16)
                w.panel(s, z+1.72, width, .08, ALUMINUM, .16)
                w.panel(s, z-.1, width+.08, .1, FRAME, .19)


def hall(m, w, s, width, z, top, cols):
    """A tall banking-hall window, divided by a mid-height spandrel."""
    w.panel(s, z, width, top-z, DARK, .06)
    w.panel(s, z+(top-z)*.53, width, 1.05, FRAME, .1)
    if m.detail:
        for i in range(cols+1):
            w.panel(s+width*(i/cols-.5), z, .13, top-z, ALUMINUM, .15)
        for k in (.27, .8):
            w.panel(s, z+(top-z)*k, width, .1, ALUMINUM, .14)


def entrance(m):
    """Concave walls sweep in from California Street to a bowed glass front."""
    a, b, depth, top = -2.3, 7.8, 3.6, BASE-.25
    n = 6 if m.detail else 3
    left = [(a+2.15*sin(pi/2*i/n), SOUTH+depth*(1-cos(pi/2*i/n))) for i in range(n+1)]
    right = [(a+b-x, y) for x, y in reversed(left)]
    for p, q in [(WEST, a), (b, EAST)]:
        m.quad((p, SOUTH, -3), (q, SOUTH, -3), (q, SOUTH, BASE), (p, SOUTH, BASE), PLINTH)
    m.quad((a, SOUTH, top), (b, SOUTH, top), (b, SOUTH, BASE), (a, SOUTH, BASE), PLINTH)
    for path in (left, right):
        for p, q in zip(path, path[1:]):
            m.quad((*p, -3), (*q, -3), (*q, top), (*p, top), PLINTH)
    c, d = left[-1], right[0]
    bow = [(c[0]+(d[0]-c[0])*i/n, c[1]-.9*sin(pi*i/n)) for i in range(n+1)]
    for i, (p, q) in enumerate(zip(bow, bow[1:])):
        m.quad((*p, -.2), (*q, -.2), (*q, top), (*p, top), DARK)
        if m.detail and i:
            m.beam((*p, 0), (*p, top), .09, ALUMINUM, 4)
    m.quad((a, SOUTH, top), (a, SOUTH+depth, top), (b, SOUTH+depth, top), (b, SOUTH, top), SOFFIT)
    m.quad((a, SOUTH, .06), (b, SOUTH, .06), (b, SOUTH+depth, .06), (a, SOUTH+depth, .06), "aeb0ae")
    if m.detail:
        for p, q in zip(bow, bow[1:]):
            for z in (2.9, 6.5):
                m.beam((*p, z), (*q, z), .08, ALUMINUM, 4)
        for x in (0, 2.75, 5.5):
            m.box(x, SOUTH+1.4, top-.1, .5, .5, .06, lit("ffd59a"))
    m.light(2.75, SOUTH+.6, 4, 6, "ffc47e")


def court(m, x0, x1, y0, y1):
    """The planted court sunk through the roof."""
    hole = [(x0, y0), (x0, y1), (x1, y1), (x1, y0)]
    m.sides(hole, DECK+.9, hole, EAVE+.55, "a8a69d")
    m.cap(hole[::-1], DECK+.9, "8e866f")
    m.box(x0+1.9, y1-1.6, DECK+.9, 3.0, 2.4, .4, "66794a", bottom=False)
    m.box(x1-1.8, y0+2.0, DECK+.9, 2.4, 3.2, .4, "66794a", bottom=False)
    if m.detail:
        m.tree(x0+1.9, y1-1.6, DECK+1.2, 3.1)
        m.tree(x1-1.8, y0+2.0, DECK+1.2, 2.7)
        for x, y, r in ((x0+2.1, y0+2.3, .5), (x0+3.1, y0+3.4, .36), (x1-2.3, y1-2.5, .42)):
            m.ellipsoid(x, y, DECK+1.05, r, r*.75, r*.6, "77776f", 6, 3)
    return hole


def south(m):
    outer = [(WEST, SOUTH), (EAST, SOUTH), (EAST, SEAM), (WING, SEAM), (WING, NOTCH), (WEST, NOTCH)]
    s, e, w = (m.walls(outer)[i] for i in (0, 1, 5))
    # The California front hangs over the recessed entrance.
    entrance(m)
    m.quad((WEST, SOUTH, BASE), (EAST, SOUTH, BASE), (EAST, SOUTH, DECK), (WEST, SOUTH, DECK), MARBLE)
    m.quad((EAST, SOUTH, -3), (EAST, SEAM, -3), (EAST, SEAM, BASE), (EAST, SOUTH, BASE), PLINTH)
    m.quad((EAST, SOUTH, BASE), (EAST, SEAM, BASE), (EAST, SEAM, DECK), (EAST, SOUTH, DECK), MARBLE)
    m.quad((WEST, NOTCH, -3), (WEST, SOUTH, -3), (WEST, SOUTH, DECK), (WEST, NOTCH, DECK), WHITE)
    m.quad((WING, SEAM, -3), (WING, NOTCH, -3), (WING, NOTCH, EAVE), (WING, SEAM, EAVE), WHITE)
    m.quad((WING, NOTCH, -3), (WEST, NOTCH, -3), (WEST, NOTCH, EAVE), (WING, NOTCH, EAVE), WHITE)
    strips(m, s, 0, 3.4, 28.4, 11)
    strips(m, e, 1, 3.5, 43.3, 17)
    for x in (6.7, 25.3):
        hall(m, s, x, 3.1, 1.3, BASE-.35, 3)
    for y in (6.2, 13.2, 20.2, 27.2, 34.2, 41.0):
        hall(m, e, y, 2.3, 1.5, BASE-.35, 2)
    for wall in (s, e):
        wall.panel(wall.length/2, BASE-.12, wall.length, .24, "a9aaa7", .1)

    # Terrace floor and the set-back penthouse below the floating roof.
    m.cap(outer, DECK, ROOF)
    x0, x1, y0 = -9.9, 14.6, -37.4
    inner = [(x0, y0), (x1, y0), (x1, SEAM), (x0, SEAM)]
    m.sides(inner, DECK, inner, EAVE-1.1, "a7a69f")
    a, b = m.walls(inner)[:2]
    for side, (wall, n) in enumerate(((a, 9), (b, 15))):
        for i in range(n):
            step = wall.length/n
            wall.panel(step*(i+.5), DECK+.25, step-.35, 3.0, pane(5+side, i, 3), .05)
    # Corner screen beside Kohl. It meets the west wall but not the front parapet.
    m.box(-11.45, SOUTH+2.55, DECK, 3.1, 4.2, EAVE-1.1-DECK, MARBLE, top=False, bottom=False)
    m.box(-11.6, SOUTH+.42, DECK+.25, 2.1, .1, 3.25, "77787a", bottom=False)
    if m.detail:
        for i in range(7):
            m.box(-12.6+i*.33, SOUTH+.35, DECK+.25, .07, .06, 3.25, MARBLE, bottom=False)
            m.box(-11.6, SOUTH+.35, DECK+.45+i*.45, 2.1, .06, .07, MARBLE, bottom=False)
    # Thin parapet rail on the two street fronts.
    m.box((WEST+EAST)/2, SOUTH+.1, DECK, EAST-WEST, .2, .28, "b3b3ad", bottom=False)
    m.box(EAST-.1, (SOUTH+SEAM)/2, DECK, .2, SEAM-SOUTH, .28, "b3b3ad", bottom=False)

    hole = court(m, 4.7, 11.8, -23.8, -15.4)
    slab = [(WEST+.15, SOUTH-.25), (EAST+.25, SOUTH-.25), (EAST+.25, SEAM), (WING, SEAM), (WING, NOTCH), (WEST+.15, NOTCH)]
    m.sides(slab, EAVE-1.1, slab, EAVE, MARBLE)
    m.cap(slab, EAVE, ROOF, [hole])
    under = [(x0, SOUTH-.25), (EAST+.25, SOUTH-.25), (EAST+.25, SEAM), (x1, SEAM), (x1, y0), (x0, y0)]
    for ring in (under[:2]+[(EAST+.25, y0), (x0, y0)], [(x1, y0), (EAST+.25, y0), (EAST+.25, SEAM), (x1, SEAM)]):
        m.quad(*[(*p, EAVE-1.1) for p in ring[::-1]], SOFFIT)

    # Raised deck round the court, with four roof lights to its east.
    deck = [(1.0, -33), (15.6, -33), (15.6, -12.2), (1.0, -12.2)]
    m.sides(deck, EAVE, deck, EAVE+.55, "b5b3ab")
    m.cap(deck, EAVE+.55, "d7d5cd", [hole])
    for y in (-23.0, -20.8, -18.6, -16.4):
        m.box(13.9, y, EAVE+.55, 1.2, 1.3, .22, glass("4a5c66"), top=glass("4a5c66"), bottom=False)
    m.box(7.5, -37.1, EAVE, 12.5, .35, .35, "a9a79f", bottom=False)

    # West service spine: stair heads and a long bank of roof louvres.
    core = [(WEST, -37.4), (-5.6, -37.4), (-5.6, NOTCH), (WEST, NOTCH)]
    m.sides(core, DECK, core, 65, WHITE)
    m.cap(core, 65, ROOF)
    m.box(-3.85, -18.4, EAVE, 3.5, 32.6, 6.4, WHITE, top="a5a6a2", bottom=False)
    m.box(-9.6, -32.3, 65, 4.6, 4.2, 2, WHITE, top=ROOF, bottom=False)
    m.box(-8.8, -4.6, 65, 5.4, 6.0, 2, WHITE, top="9a9c99", bottom=False)
    m.box(-.7, -20.2, EAVE, 2.5, 28, 1.5, "bbb9b1", bottom=False)
    if m.detail:
        for i in range(22):
            m.box(-3.85, -33.6+i*1.12, 65.8, 2.8, .34, .3, "dad9d3", bottom=False)
    # The white west wall keeps one column of windows and a paired opening.
    for f in range(4, 11):
        w.panel(5.3, BASE+f*FLOOR+1.4, 1.15, 2.1, pane(7, 1, f), .06)
    w.box(11.8, DECK+.2, 4.5, .1, 3.3, "bdbab1", .06)
    for x in (10.7, 12.9):
        w.panel(x, DECK+.35, 1.9, 3.0, "77756f", .14)


def north(m):
    outer = [(WING, SEAM), (EAST, SEAM), (EAST, NORTH), (WING, NORTH)]
    _, e, n, w = m.walls(outer)
    for (a, b), paint in (((outer[1], outer[2]), MARBLE), ((outer[2], outer[3]), MARBLE)):
        m.quad((*a, -3), (*b, -3), (*b, BASE), (*a, BASE), PLINTH)
        m.quad((*a, BASE), (*b, BASE), (*b, DECK), (*a, DECK), paint)
    m.quad((WING, NORTH, -3), (WING, SEAM, -3), (WING, SEAM, 58.4), (WING, NORTH, 58.4), WHITE)
    m.cap(outer, DECK, ROOF)
    strips(m, e, 2, 1.0, 36.2, 15)
    for y in (6, 13, 20, 27, 34):
        hall(m, e, y, 2.3, 1.5, BASE-.35, 2)
    e.panel(e.length/2, BASE-.12, e.length, .24, "a9aaa7", .1)

    # Sacramento front: five joined bays, then one wide window by Montgomery.
    n.panel(9.5, 4.9, 10.9, DECK-5.4, ALUMINUM, .05)
    for i in range(5):
        s = 5.18 + i*2.16
        n.panel(s, 5.1, 1.84, DECK-5.8, glass("66757d"), .09)
        for f in range(-1, 10):
            z = BASE + f*FLOOR + 1.55
            n.panel(s, z, 1.84, 2.3, pane(3, i, f+1), .13)
            if m.detail:
                n.panel(s, z-.05, 1.84, .1, ALUMINUM, .17)
                n.panel(s, z+2.3, 1.84, .1, ALUMINUM, .17)
    hall(m, n, 9.5, 10.9, .3, 4.5, 6)
    for f in range(10):
        n.panel(21.9, BASE+f*FLOOR+1.55, 2.3, 2.1, pane(4, 1, f), .07)
        if m.detail:
            n.panel(21.9, BASE+f*FLOOR+1.45, 2.4, .1, FRAME, .11)
    n.box(23.6, .1, 4.2, .1, 4.0, FRAME, .04)

    # Roof: west plant strip, broad low gravel tray, link to the south block.
    m.box(-4.95, 32.35, DECK, 7.8, 20.8, 4.0, WHITE, top=ROOF, bottom=False)
    m.box(-4.95, 12.5, DECK, 7.8, 19.0, 6.7, WHITE, top="a9aaa6", bottom=False)
    m.box(8.8, 6.2, DECK, 20.1, 6.5, 2.6, WHITE, top=ROOF, bottom=False)
    for y in (13.2, 32.0):
        m.box(3.9, y, DECK, 8.6, .3, .85, WHITE, bottom=False)
    m.box(8.3, 22.6, DECK, .3, 19.1, .85, WHITE, bottom=False)
    m.box(3.75, 22.6, DECK, 8.6, 18.5, .12, "a3947d", bottom=False)
    m.box(14.2, 10.6, DECK, 4.0, 3.6, 2.9, "adb3b4", top="8e9698", bottom=False)
    rim = "b9b8b1"
    m.box(EAST-.15, (9.4+NORTH)/2, DECK, .3, NORTH-9.4, .45, rim, bottom=False)
    m.box((-1+EAST)/2, NORTH-.15, DECK, EAST+1, .3, .45, rim, bottom=False)
    if m.detail:
        for x, y, h in ((13.6, 26.5, .9), (13.9, 20.6, 1.1), (14.0, 18.2, .8), (15.4, 15.2, .7)):
            m.box(x, y, DECK, 1.3, 1.1, h, "959d9f", bottom=False)
        for y in (34.2, 36.8):
            m.beam((-.6, y, DECK+1.1), (8.2, y, DECK+1.1), .06, FRAME, 4)
        for x in (-.4, 2.4, 5.2, 8.0):
            m.beam((x, 32.2, DECK+1.1), (x, 36.8, DECK+1.1), .06, FRAME, 4)

    # Mechanical penthouse and the open steel cooling-tower frame to its west.
    m.box(5.9, -.2, EAVE, 15.8, 11.0, 4.6, WHITE, top=ROOF, bottom=False)
    m.box(5.9, 5.3-.8, DECK, 15.8, 1.6, 5.0, WHITE, top=False, bottom=False)
    for y in (-5.55, 5.15):
        m.box(5.9, y, 64, 15.8, .3, .45, "c7c5bd", bottom=False)
    m.box(-5.2, 5.6, 61.1, 5.6, 6.4, 2.7, "7d8789", top="5e686b", bottom=False)
    if m.detail:
        m.box(8.9, 0, 64, 2.4, 3.4, 1.0, "aaa995", bottom=False)
        m.box(2.0, .8, 64, 2.0, 1.8, .8, "a1a8a9", bottom=False)
        m.beam((4.8, -4.5, 64.4), (4.8, 4.2, 64.4), .13, FRAME, 4)
        for y in (3.9, 7.2):
            m.column(-5.2, y, 63.8, 1.25, .35, "566064", 10)
        for x in (-8.4, -2.0):
            for y in (2.2, 5.6, 9.0):
                m.beam((x, y, 61), (x, y, 65.9), .12, FRAME, 4)
            for z in (64.2, 65.9):
                m.beam((x, 2.2, z), (x, 9.0, z), .1, FRAME, 4)
        for y in (2.2, 9.0):
            m.beam((-8.4, y, 65.9), (-2.0, y, 65.9), .1, FRAME, 4)


def montgomery(m):
    """Deep granite portal around a full-height glass room."""
    x0, x1, y0, y1 = PORTAL
    top, lintel, jamb, deep = 14.2, 11.7, 1.75, 1.9
    back = x0+deep
    for y in (y0+jamb/2, y1-jamb/2):
        m.box(x0+deep/2, y, -3, deep, jamb, top+3, GRANITE, top=False, bottom=False)
    m.box(x0+deep/2, (y0+y1)/2, lintel, deep, y1-y0-2*jamb, top-lintel, GRANITE, top=False)
    m.quad((x0, y0, top), (back, y0, top), (back, y1, top), (x0, y1, top), GRANITE)
    # South and north flanks step up to the main block.
    for a, b, h, paint, roof in ((back, -22.3, 14.2, GRANITE, "aaa79e"),
                                (-22.3, -19.6, 17.6, WHITE, "b7b5ad")):
        ring = [(a, y0), (b, y0), (b, y1), (a, y1)]
        m.sides(ring, -3, ring, h, paint)
        m.cap(ring, h, roof)
    ring = [(-19.6, y0), (x1, y0), (x1, NOTCH), (-19.6, NOTCH)]
    m.prism(ring, -3, 20.3, WHITE, "b7b5ad")
    # Glazing sits at the back of the reveal. A few lower panels stay lit.
    front = m.wall((back-.04, y1-jamb), (back-.04, y0+jamb))
    w, h = front.length/4, lintel/5
    for i in range(4):
        for j in range(5):
            on = (i, j) in ((1, 0), (2, 0), (0, 1), (3, 2), (2, 3))
            front.panel(w*(i+.5), h*j, w-.05, h-.05, window("5d7478") if on else glass("4f6b70"), .06)
    front.panel(front.length/2, 0, front.length, lintel, "91a3a5", .02)
    front.panel(front.length*.74, 0, 2.6, 3.0, "bfc6c7", .1)
    front.panel(front.length*.74, .1, 2.3, 2.7, glass("394b52"), .13)
    m.light(x0-.8, (y0+y1)/2, 3.5, 6, "ffc98d")
    if m.detail:
        # Open joints between the large granite slabs.
        face = m.wall((x0, y1), (x0, y0))
        for z in (2.3, 4.7, 7.0, 9.4):
            for s in (jamb/2, face.length-jamb/2):
                face.panel(s, z, jamb, .05, "94745a", .02)
        face.panel(face.length/2, 12.9, face.length, .05, "94745a", .02)
        for i in range(1, 9):
            face.panel(face.length*i/9, lintel, .05, top-lintel, "94745a", .02)
        # Folded bronze screens behind the parapet, next to Kohl.
        for i in range(7):
            x = -32.5+i*1.45
            a, b = (x, y0+.5+(i % 2)*.75), (x+1.45, y0+.5+((i+1) % 2)*.75)
            m.quad((*a, top), (*b, top), (*b, 17.4), (*a, 17.4), metal("a98236"))
            m.quad((*b, top), (*a, top), (*a, 17.4), (*b, 17.4), metal("a98236"))
        for x, y, u, v, hh in ((-28, 4.5, 2.6, 2.1, 1.1), (-25, -.5, 1.8, 2.8, 1.3), (-17, -2.2, 2.4, 2.4, 1)):
            m.box(x, y, 20.3 if x > -19 else 14.2, u, v, hh, "959d9d", bottom=False)
        for i in range(6):
            y = y0+1.3+i*2.55
            m.box(x0-1.6, y, .05, 1.15, 1.45, .75, GRANITE, top="5c4b38", bottom=False)
            m.ellipsoid(x0-1.6, y, .95, .5, .65, .38, "7b8a4c", 6, 3)


def build(m):
    south(m)
    north(m)
    montgomery(m)
