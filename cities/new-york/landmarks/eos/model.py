"""EOS, 855 Avenue of the Americas, between 30th and 31st."""
from art import glass, metal, rectangle, window

PLACE = dict(name="EOS", at=[-73.989855, 40.7477931], angle=-29,
             group="building", view=[4, 0, 80, 17.5, 50, -20],
             detail=65, replace=[[0, 0, 32, 36]])

# Five-level block, with a one-storey wing on 30th Street in its corner.
BLOCK = [(-28.74, -26.1), (-9, -26.1), (-9, -30.72), (29.76, -30.68),
         (28.97, 29.4), (-9.25, 29.16), (-9.35, 23.12), (-32.7, 22.57),
         (-32.62, -3.26), (-33.76, -3.4)]
WING = [(-27.71, -30.75), (-9, -30.72), (-9, -26.1), (-28.74, -26.1)]
STREET = (0, 2, 3, 4, 5, 6)
ROOF = 25.6
TERRACE = 140.5
TOP = 150.6
FLOORS = 34
BASE = 33.1
STEP = (TERRACE-BASE)/FLOORS

SILVER = metal("c2ced4")
FRAME = metal("e1e9e9")
STEEL = metal("56646e")
SPANDREL = metal("8fa5b0")
ROOM = window("66859a")
PAVING = "bcbdb6"
MEMBRANE = "c3c6c4"


def lit(j, k, side, share):
    """A stable scatter of occupied rooms, shared by both detail levels."""
    n = (j*73856093 ^ k*19349663 ^ (side+1)*83492791) & 0xffffffff
    n = (n ^ n >> 13)*1274126177 & 0xffffffff
    return (n ^ n >> 16) % 100 < share


def podium(m):
    m.prism(BLOCK, 0, ROOF, glass("6b8a9b"), cap=PAVING)
    m.prism(WING, 0, 5.9, metal("77838b"), cap=MEMBRANE)
    for side, wall in enumerate(m.walls(BLOCK)):
        w = wall.length
        if side not in STREET:
            wall.panel(w/2, 0, w, ROOF, metal("8b969c"), .08)
            continue
        piers = max(1, round(w/9.8))
        bays = piers*3
        step = w/bays
        # Two tall shop levels in a dark frame, then three office floors.
        for z, h, tint in ((0, .5, STEEL), (4.7, 1, STEEL), (9.6, 1, STEEL),
                           (14.9, .75, SPANDREL), (20, .75, SPANDREL),
                           (25.05, .55, SPANDREL)):
            wall.panel(w/2, z, w, h, tint, .13)
        for k, (z, h) in enumerate(((.5, 4.2), (5.7, 3.9), (10.6, 4.3),
                                    (15.65, 4.35), (20.75, 4.3))):
            for j in range(bays):
                if lit(j, k, side+11, 30 if k < 2 else 20):
                    wall.panel(step*(j+.5), z+.15, step-.4, h-.3, ROOM, .08)
        for j in range(piers+1):
            s = min(max(j*3*step, .4), w-.4)
            wall.box(s, 0, .8, .45, 10.6, STEEL, .12)
            wall.panel(s, 10.6, .34, ROOF-10.6, SPANDREL, .24)
        if m.detail:
            for j in range(bays*2):
                if j % 6:
                    wall.panel(step*j/2, 10.6, .1, ROOF-10.6, SILVER, .2)
                    if j % 2 == 0:
                        wall.panel(step*j/2, .5, .14, 9.1, STEEL, .2)
        # Glass guard around the roof terrace.
        wall.box(w/2, ROOF, w, .14, 1.35, glass("a6bfc6"), -.1)
        wall.box(w/2, ROOF+1.35, w, .2, .1, FRAME, -.1)

    # Low canopies on 31st: homes at the west, offices nearer the avenue.
    m.box(-11.7, 27.7, 5.35, 6.8, 9.2, .5, STEEL, top="9ba4a6")
    for x in (-14.6, -8.8):
        m.box(x, 31.8, 0, .4, .4, 5.35, STEEL, top=False, bottom=False)
    m.box(-1.5, 30.2, 3.95, 10.6, 2.2, .33, STEEL, top="9ba4a6")


def terrace(m):
    """Office roof garden on the avenue and the plant roof to the west."""
    z = ROOF
    m.box(21, -18.7, z, 14, 20.5, .16, "8f7866", bottom=False)
    for i in range(3):
        m.box(24.2+i*.95, -17.5, z+.16, .95, 15, .3*(i+1), "7c6656", bottom=False)
    m.box(21, 10, z, 14, 31, .12, "d3d2ca", bottom=False)
    m.box(21, 9, z+.12, 4, 18, .3, "66824f", bottom=False)
    if m.detail:
        for i in range(6):
            m.box(17+(i % 2)*3, -25+i//2*5.2, z+.16, .5, 3, .45, "66564a", bottom=False)
        for x, y in ((14.5, 22), (14.5, 2), (27.4, -6.5), (12, -27)):
            m.column(x, y, z, .09, 3.8, STEEL, 5)
    # Four sawtooth plant sheds slope down to the south.
    a, b = -21.5, -14.2
    for y0, y1 in ((-20.1, -9.9), (-9.8, -.9), (-.7, 8.2), (8.3, 17.6)):
        lo, hi = 26.4, 30.2
        m.quad((a, y0, lo), (b, y0, lo), (b, y1, hi), (a, y1, hi), "d2d5d2")
        m.quad((b, y1, z), (a, y1, z), (a, y1, hi), (b, y1, hi), STEEL)
        m.quad((a, y0, z), (b, y0, z), (b, y0, lo), (a, y0, lo), SILVER)
        m.quad((b, y0, z), (b, y1, z), (b, y1, hi), (b, y0, lo), SILVER)
        m.quad((a, y1, z), (a, y0, z), (a, y0, lo), (a, y1, hi), SILVER)
    m.box(-27.5, 14.8, z, 4.4, 9.6, 4, SILVER, bottom=False)
    m.box(-27.7, 4.6, z, 3.6, 5, 2.5, metal("959fa6"), bottom=False)
    # The surveyed cooling unit on this roof.
    m.box(-26.3, -5.4, z, 4.3, 2.3, 2, SILVER, top=STEEL, bottom=False)
    if m.detail:
        for i in range(4):
            m.column(-27.8+i, -5.4, z+2, .4, .06, SILVER, 8)


def tower(m):
    x, y, w, d = 1.85, 1.98, 20.4, 45.25
    plan = rectangle(x, y, w, d)
    m.prism(rectangle(x, y, w-.7, d-.7), ROOF, 29.4, glass("4c6673"), cap=False)
    m.prism(plan, 29.4, BASE, SILVER, cap=False, bottom=True)
    m.prism(plan, BASE, TERRACE, glass("86a7ba"), cap=MEMBRANE)
    for side, wall in enumerate(m.walls(plan)):
        w = wall.length
        broad = side % 2
        bays = 16 if broad else 6
        step = w/bays
        for j in range(bays):
            s = step*(j+.5)
            if m.detail:
                for q in ((0, .5) if broad else (0,)):
                    wall.panel(step*(j+q), BASE, .09, TERRACE-BASE, SPANDREL, .12)
            for k in range(FLOORS):
                z = BASE+k*STEP
                if lit(j, k, side, 14):
                    wall.panel(s-step*.24, z+.36, step*.44, 2.5, ROOM, .08)
                # Pale operable sashes line the broad faces. End walls are
                # smooth except for the column beside each corner.
                if m.detail and (broad or j in (0, bays-1)):
                    wall.panel(s+step*.25, z+.6, 1.2, 1.95, FRAME, .16)
                    wall.panel(s+step*.25, z+.76, .9, 1.63, glass("53758a"), .22)
        for k in range(0, FLOORS+1, 1 if m.detail else 2):
            wall.panel(w/2, BASE+k*STEP-.08, w, .16, SPANDREL, .14)


def crown(m):
    # The south end stops at a roof terrace, one tall floor below the screen.
    south, north = -10.1, 24.6
    cy, d = (south+north)/2, north-south
    ring = rectangle(1.85, cy, 20.4, d)
    m.prism(ring, TERRACE, 146, glass("86a7ba"), cap=False)
    m.prism(ring, 146, 151.8, SILVER, cap=False)
    inner = rectangle(1.85, cy, 19.8, d-.6)
    m.cap(inner, TOP, MEMBRANE)
    for (a, b), (e, f) in zip(zip(ring, ring[1:]+ring[:1]),
                              zip(inner, inner[1:]+inner[:1])):
        m.quad((*a, 151.8), (*b, 151.8), (*f, 151.8), (*e, 151.8), FRAME)
        m.quad((*f, TOP), (*e, TOP), (*e, 151.8), (*f, 151.8), SILVER)
    for side, wall in enumerate(m.walls(ring)):
        w = wall.length
        wall.panel(w/2, 145.8, w, .35, FRAME, .14)
        if m.detail:
            n = round(w/1.45)
            for j in range(1, n):
                wall.panel(w*j/n, 146.15, .08, 5.65, metal("98a7af"), .08)
            for j in range(0, n, 2):
                wall.panel(w*j/n, TERRACE, .1, 5.3, SPANDREL, .1)
    # Residents' deck: glass guard, lawn, planters and an open pergola.
    deck = [(-8.15, south), (-8.15, -20.45), (11.85, -20.45), (11.85, south)]
    for a, b in zip(deck, deck[1:]):
        wall = m.wall(a, b)
        wall.box(wall.length/2, TERRACE, wall.length, .14, 1.6, glass("a6bfc6"), -.08)
    m.box(1.4, -15, TERRACE, 15.5, 8.4, .12, "8b7a6b", bottom=False)
    m.box(5.6, -14.2, TERRACE+.12, 6, 5.6, .1, "668552", bottom=False)
    for px in (-4.3, 2.1):
        for py in (-15.3, -11.3):
            m.box(px, py, TERRACE+.12, .2, .2, 2.3, STEEL, top=False, bottom=False)
    for i in range(6 if m.detail else 3):
        py = -15.3+4*i/(5 if m.detail else 2)
        m.box(-1.1, py, 142.8, 6.8, .22, .2, FRAME)
    if m.detail:
        for i in range(6):
            m.box(-4.6+i*1.7, -18, TERRACE+.12, .75, 1.7, .4, "b9614b", bottom=False)

    # Surveyed three-fan cooling tower at the 31st Street end.
    m.box(1.8, 15.9, TOP, 12.1, 6.4, 5.8, metal("9ba6ab"), top=SILVER, bottom=False)
    for fx in (-2.2, 1.8, 5.8):
        m.column(fx, 15.9, 156.4, 1.65, .95, SILVER, 14, cap=STEEL)
        if m.detail:
            for angle in (0, 1.571):
                m.box(fx, 15.9, 157.36, 2.9, .22, .05, FRAME, angle, bottom=False)
    # L-shaped lift bulkhead and twin timber water tanks.
    bulk = [(1.4, -3.4), (5.9, -3.4), (5.9, 2), (11.7, 2), (11.7, 9.9), (1.4, 9.9)]
    m.prism(bulk, TOP, 158.1, metal("b9c1c4"), cap=MEMBRANE)
    for ty in (4.1, -1.65):
        tx = -2.35
        for dx in (-1.4, 1.4):
            for dy in (-1.4, 1.4):
                m.box(tx+dx, ty+dy, TOP, .25, .25, 1.7, STEEL, top=False, bottom=False)
        m.column(tx, ty, 152.3, 2.3, 4.3, "9b7656", 16, cap=False)
        m.column(tx, ty, 156.6, 2.5, 1.8, "b99a72", 16, upper=0)
        if m.detail:
            for z in (153.1, 154.2, 155.3):
                m.column(tx, ty, z, 2.34, .1, STEEL, 16, cap=False)


def build(m):
    podium(m)
    terrace(m)
    tower(m)
    crown(m)
