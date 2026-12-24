"""Davis Building, 1629 K Street NW. A white 1960s office grid between party walls."""
from zlib import crc32
from art import ashlar, brick, brass, glass, metal, warm, rectangle

PLACE = dict(
    name="Davis Building",
    at=[-77.0378939, 38.9029202],
    angle=0,
    group="building",
    detail=62,
    replace=[[-0.4, 1.5, 8, 8]],
    view=[-0.4, -8, 23, 19.05, 54, 24],
)

# Survey plan, metres from the anchor. The front faces K Street, to the south.
WEST, EAST, FRONT = -12.42, 11.66, -17.5
MAIN_BACK, LOW_BACK, WING_BACK, WING_WEST = 9.3, 15.6, 20.55, 3.25
GLASS = -17.05          # window plane, behind the white frame
SHOP = -15.7            # recessed ground floor
BAND, FIRST = 4.55, 5.75
FLOORS, FLOOR = 10, 3.06
TERRACE = FIRST + FLOORS*FLOOR   # recessed twelfth storey
SLAB, ROOF, PENT = 38.72, 39.66, 44.75

white = "efebe2"
stone = "dcd4c4"
rear = brick("c4b59c")
panes = glass("34475a")
shade = glass("26333f")
bronze = metal("54493b")
grey = metal("a3a6a5")
gravel = "cbc2ae"
rooms = [warm("5b5a55"), warm("545a5f"), warm("625a4c")]


def occupied(floor, bay, face):
    """The same scattered rooms at both levels of detail."""
    return crc32(f"davis/{face}/{floor}/{bay}".encode()) % 100 < 17


def front(m):
    pier = .9
    clear = (EAST - WEST - 4*pier)/3
    wall = m.wall((WEST, GLASS), (EAST, GLASS))
    for i in range(4):
        s = pier/2 + i*(clear + pier)
        inset = .03 if i in (0, 3) else 0
        m.box(WEST + s, (FRONT + SHOP)/2, -1, pier - inset*2, SHOP - FRONT, SLAB + 1, white)
    for b in range(3):
        s0 = pier + b*(clear + pier)
        middle, pitch = s0 + clear/2, clear/4
        wall.panel(middle, FIRST, clear, TERRACE - FIRST, panes, .03)
        for f in range(FLOORS):
            z = FIRST + f*FLOOR
            for k in range(4):
                if occupied(f, b*4 + k, 0):
                    wall.panel(s0 + (k + .5)*pitch, z + .85, pitch - .3, 2.2,
                               rooms[(f + b + k) % 3], .06)
            if m.detail:
                wall.box(middle, z, clear, .16, .84, white, .08)
                wall.box(middle, z + .84, clear, .3, .09, white, .15)
            else:
                wall.panel(middle, z, clear, .9, white, .14)
        # Fine uprights divide every structural bay into four windows.
        for k in range(1, 4):
            if m.detail:
                wall.box(s0 + k*pitch, FIRST, .27, .36, TERRACE - FIRST, white, .18)
            else:
                wall.panel(s0 + k*pitch, FIRST, .27, TERRACE - FIRST, white, .2)
        # Broad travertine band above the shops, held just behind the piers.
        wall.box(middle, BAND, clear, .34, FIRST - BAND, stone, .17)
        # A low rail along the open top terrace.
        wall.box(middle, TERRACE, clear, .3, .36, white, .15)
        shopfront(m, b, s0, clear)
        terrace = m.wall((WEST, -15.2), (EAST, -15.2))
        terrace.panel(middle, TERRACE + .3, clear, 1.85, shade, .04)
        if m.detail:
            for k in range(1, 4):
                terrace.box(s0 + k*pitch, TERRACE + .3, .12, .1, 1.85, grey, .07)


def shopfront(m, b, s0, clear):
    wall = m.wall((WEST, SHOP), (EAST, SHOP))
    middle, pitch = s0 + clear/2, clear/4
    wall.panel(middle, .1, clear, BAND - .1, shade, .04)
    for k in ((1, 2) if b == 1 else (2,) if b == 0 else (0,)):
        wall.panel(s0 + (k + .5)*pitch, .15, pitch - .14, BAND - .4, warm("6f5f45"), .07)
    if m.detail:
        frame = brass("9c8555") if b == 1 else bronze
        for k in range(1, 4):
            wall.box(s0 + k*pitch, 0, .09, .14, BAND, frame, .1)
        wall.box(middle, 2.45, clear, .14, .1, frame, .11)
        if b == 1:
            for k in (1.42, 1.58, 2.42, 2.58):
                wall.box(s0 + k*pitch, .95, .05, .1, .5, brass("c1a25f"), .2)


def punched(m, a, b, base, floors, bays, face):
    """Plain rear windows. Their exact arrangement is an estimate."""
    wall = m.wall(a, b)
    pitch = wall.length/bays
    for f in range(floors):
        z = base + f*FLOOR
        for k in range(bays):
            lit_room = occupied(f, k, face)
            paint = rooms[(f + k) % 3] if lit_room else panes
            wall.panel(pitch*(k + .5), z + .9, pitch*.6, 1.65, paint, .05)
            if m.detail:
                wall.box(pitch*(k + .5), z + .78, pitch*.6 + .2, .16, .12, stone, .08)


def roof(m):
    y, d = (FRONT + MAIN_BACK)/2, MAIN_BACK - FRONT
    x, w = (WEST + EAST)/2, EAST - WEST
    m.box(x, y, SLAB, w, d, ROOF - SLAB, white, top=gravel)
    for yy in (FRONT + .16, MAIN_BACK - .16):
        m.box(x, yy, ROOF, w, .32, .24, white, bottom=False)
    for xx in (WEST + .16, EAST - .16):
        m.box(xx, y, ROOF, .32, d - .64, .24, white, bottom=False)
    # The set-back mechanical storey has an open cooling well at its northeast.
    outer = [(-7.1, -10.9), (6.2, -10.9), (6.2, 7.6), (-7.1, 7.6)]
    well = [(1.2, -.8), (5.3, -.8), (5.3, 6.5), (1.2, 6.5)]
    m.sides(outer, ROOF, outer, PENT, grey)
    m.cap(outer, PENT, "b0b0aa", holes=[well[::-1]])
    m.sides(well[::-1], 41.9, well[::-1], PENT, metal("6d7272"))
    m.cap(well, 41.9, "53595a")
    m.box(3.65, 2.95, 41.9, 2.6, 5.9, 2.15, metal("c9cdca"), bottom=False)
    for yy in (1.5, 4.4):
        m.column(3.65, yy, 44.05, 1.12, .3, metal("8f9896"), 16 if m.detail else 8, cap="394146")
        if m.detail:
            for a in (0, 1.0472, 2.0944):
                m.box(3.65, yy, 44.36, 2, .2, .05, "aeb6b3", a, bottom=False)
            m.column(3.65, yy, 44.36, .23, .14, "c6cbc8", 8)
    m.column(.55, 1.1, PENT, .42, 1.0, metal("c0bbb0"), 10 if m.detail else 6)
    m.box(-1.7, -4.3, PENT, 1.0, .9, .42, metal("8b9190"), bottom=False)
    m.box(5.45, -4.3, PENT, .9, 1.1, .3, metal("c5c8c4"), bottom=False)
    m.column(1.7, -6.3, PENT, .4, .6, metal("d0d1cb"), 8 if m.detail else 6)
    if m.detail:
        m.box(-.3, -5.6, PENT, 1.2, .7, .5, metal("747b7b"), .5, bottom=False)
        for yy in (-3.2, -2, -7.2, -8.3):
            m.box(-8.1, yy, ROOF, .85, .5, .7, metal("d6d8d3"), bottom=False)
        m.box(-9.2, .8, ROOF + .15, 5.8, .12, .12, grey)
        m.box(-3.5, -10.93, ROOF, .95, .06, 2.1, metal("777d7d"))


def build(m):
    def plan(south):
        return [(WEST, south), (EAST, south), (EAST, WING_BACK),
                (WING_WEST, WING_BACK), (WING_WEST, MAIN_BACK), (WEST, MAIN_BACK)]
    m.prism(plan(SHOP), -1, BAND, rear, cap=False)
    # Upper floors project over the shops. The rear wing stops at the terrace.
    m.prism(plan(GLASS), BAND, TERRACE, rear, cap="b9b8b0", bottom=True)
    m.box((WEST + EAST)/2, (MAIN_BACK - 15.2)/2, TERRACE, EAST - WEST,
          MAIN_BACK + 15.2, SLAB - TERRACE, rear, top=False, bottom=False)
    front(m)
    roof(m)

    # Low service range in the rear court, with rooftop plant.
    x, w = (WEST + WING_WEST)/2, WING_WEST - WEST
    m.box(x, (MAIN_BACK + LOW_BACK)/2, -1, w, LOW_BACK - MAIN_BACK, 6, rear,
          top="77797a", bottom=False)
    m.box(-3.8, 11.2, 5, 5.6, 1.6, 1.3, metal("a8adab"), bottom=False)
    m.box(-9.6, 13.6, 5, 3.3, 1.7, 1.0, metal("858c8c"), bottom=False)
    if m.detail:
        for xx in (-1.6, .6):
            m.box(xx, 14, 5, 1.5, 1.4, .9, metal("949b9a"), bottom=False)
        m.wall((WING_WEST, LOW_BACK), (WEST, LOW_BACK)).panel(5, 0, 4.2, 3.2, metal("70777a"), .05)

    punched(m, (WING_WEST, MAIN_BACK), (WEST, MAIN_BACK), FIRST, 11, 6, 1)
    punched(m, (EAST, WING_BACK), (WING_WEST, WING_BACK), FIRST, 10, 3, 2)
    punched(m, (WING_WEST, WING_BACK), (WING_WEST, MAIN_BACK), FIRST, 10, 3, 3)
    # Wing parapet and the pair of planters flanking the front door.
    for ring in ((7.45, WING_BACK - .15, 8.4, .3), (WING_WEST + .15, 14.95, .3, 10.8)):
        a, b, c, d = ring
        m.box(a, b, TERRACE, c, d, .4, stone, bottom=False)
    for xx in (-4.2, 3.45):
        m.box(xx, -18.7, -.2, 2.0, 1.9, .85, stone, bottom=False)
        if m.detail:
            m.ellipsoid(xx, -18.7, .72, .85, .8, .4, "6f8550", 8, 4)
