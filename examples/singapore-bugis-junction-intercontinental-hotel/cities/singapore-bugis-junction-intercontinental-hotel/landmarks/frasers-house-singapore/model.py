"""Frasers House, the former InterContinental Singapore, at 80 Middle Road.

Local +X runs southeast along Middle Road and -Y faces that street. Placement,
angle and slab length come from the cited footprint. Heights, the tower's depth
and the podium plan are estimates.
"""
from art import ashlar, clay, glass, metal, pavers, rectangle, warm, water

PLACE = dict(name="Frasers House, Singapore", at=[103.8550803, 1.2986943],
             group="attraction", angle=-38.32, view=[0, -24, 24, 18.25, 57, -14],
             detail=110,
             replace=[[(-36, -67), (32, -67), (38, -61), (38, 5.5), (-36, 5.5)]],
             lot=dict(ground=[(-37, -69.2), (33, -69.2), (39.2, -63), (39.2, 6.5), (-37, 6.5)],
                      surface="plaza",
                      driveway=dict(path=[[16, -40], [16, -69.2]], width=11, color="a99a8b")))

WALL = "f1e9d8"
SHAFT = "e6dfc6"
TRIM = "f6f3ea"
BAND = "dccfb3"
GRANITE = ashlar("a9998a")
TEAL = glass("3f7f7c")
DARK = glass("2b3a3c")
SHADE = "5d5850"
TILE = clay("b9573a")
DECK = pavers("c9bda8")
DRIVE = pavers("a99a8b")
STEEL = metal("9aa3a3")
ROOM = warm("f0c98c")

TERRACE, FLOOR, ROWS = 14.5, 3.42, 12
TOP = TERRACE + .5 + FLOOR * ROWS        # main cornice
EAVE, RIDGE, CREST = TOP + 3.5, TOP + 7.5, TOP + 8.9
SOUTH, NORTH, MID = -13.7, 5.3, -4.2
HALF = 29.2


def occupied(*key):
    """The same rooms are lit in both levels of detail."""
    h = 17
    for k in key:
        h = ((h ^ (k + 1)) * 0x5bd1e995) & 0xffffffff
        h ^= h >> 13
    return h % 100 < 23


def bay(m, wall, face, i):
    """One stack of canted bay windows with an arched top room."""
    s = wall.length / 2 + (i - 3) * 7.35
    half, cant, out = 2.85, .95, 1.05

    def ring(grow=0.):
        return [wall.xy(s - half - grow, 0), wall.xy(s - half + cant - grow, out + grow),
                wall.xy(s + half - cant + grow, out + grow), wall.xy(s + half + grow, 0)]

    def shell(z, top, tint, grow=0., cap=None):
        r = ring(grow)
        for a, b in zip(r, r[1:]):
            m.quad((*a, z), (*b, z), (*b, top), (*a, top), tint)
        if cap:
            m.quad(*[(*p, top) for p in r], cap)

    base = TERRACE + .5
    shell(base, TOP - 1.5, TEAL, cap=TRIM)
    for f in range(1, ROWS):
        z = base + f * FLOOR
        if m.detail:
            shell(z - .5, z + .42, TRIM if f % 2 else BAND, .13, TRIM)
        else:
            wall.panel(s, z - .5, 3.95, .92, TRIM if f % 2 else BAND, out + .13)
    for f in range(ROWS):
        z = base + f * FLOOR
        for side in (-1, 1):
            if occupied(face, i, f, side + 1):
                wall.panel(s + side * .88, z + .55, 1.35, 2.15, ROOM, out + .1)
    # White centre mullion and corner posts tie the rooms into one tall bay.
    for t, w in ((0, .42), (-1.8, .24), (1.8, .24)):
        if m.detail or not t:
            wall.panel(s + t, base, w, FLOOR * (ROWS - 1) - .5, TRIM, out + .17)
    # Top room: heavy surround and a shallow arched head.
    head = base + (ROWS - 1) * FLOOR
    if m.detail:
        for t in (-1.9, 1.9):
            wall.box(s + t, head + .4, .5, .5, 2.3, TRIM, out + .02)
        for a, b, lo, hi in ((-1.7, -.7, 1.95, 2.4), (-.7, .7, 2.4, 2.4), (.7, 1.7, 2.4, 1.95)):
            m.quad(wall.pt(s + a, head + lo, out + .2), wall.pt(s + b, head + hi, out + .2),
                   wall.pt(s + b, head + 2.95, out + .2), wall.pt(s + a, head + 2.95, out + .2), TRIM)
    shell(head + 2.6, head + 3.05, TRIM, .3, TRIM)


def crown(m):
    m.box(0, MID, TOP, 59.6, 20.2, .55, TRIM)
    m.box(0, MID, TOP + .55, 55.6, 14.6, EAVE - TOP - .55, SHADE, top=False, bottom=False)
    for y, d in ((SOUTH + .6, -1), (NORTH - .6, 1)):
        for i in range(8):
            m.box(-25.73 + i * 7.35, y, TOP + .55, .95, .9, EAVE - TOP - .55, WALL, top=False, bottom=False)
        if m.detail:
            for i in range(7):       # rows of pierced screens in the roof loggia
                for k in range(-2, 3):
                    m.box(-22.05 + i * 7.35 + k * .95, y, TOP + .55, .13, .13, 2.5, TRIM, top=False, bottom=False)
                m.box(-22.05 + i * 7.35, y, TOP + 1.8, 4.2, .12, .13, TRIM)
    # Gabled tile roof, open underneath at the ends, with pale ribs.
    s, n, e = SOUTH - 1.5, NORTH + 1.5, 28.5
    m.quad((-e, s, EAVE), (e, s, EAVE), (e, MID, RIDGE), (-e, MID, RIDGE), TILE)
    m.quad((e, n, EAVE), (-e, n, EAVE), (-e, MID, RIDGE), (e, MID, RIDGE), TILE)
    m.quad((-e, n, EAVE - .02), (e, n, EAVE - .02), (e, s, EAVE - .02), (-e, s, EAVE - .02), TRIM)
    for x in (-e, e):
        gable = [(x, s, EAVE), (x, MID, RIDGE), (x, n, EAVE)]
        m.tri(*gable, WALL)
        m.tri(*gable[::-1], WALL)
    for y, d in ((s, -1), (n, 1)):
        m.box(0, y, EAVE - .3, 2 * e, .28, .42, TRIM)
        for i in range(8):
            x = -25.73 + i * 7.35
            a, b = (x - .24, x + .24) if d < 0 else (x + .24, x - .24)
            m.quad((a, y, EAVE + .2), (b, y, EAVE + .2), (b, MID, RIDGE + .2), (a, MID, RIDGE + .2), TRIM)
    m.box(0, MID, RIDGE - .05, 2 * e, .5, .36, TRIM)


def ends(m):
    """Tall stair shafts rise past the roof at both ends of the slab."""
    for face, x in enumerate((-HALF, HALF)):
        o = -1 if x < 0 else 1
        m.box(x + o * .2, MID, TERRACE, 3.2, 6.6, CREST - TERRACE, SHAFT, top=TRIM, bottom=False)
        wall = (m.wall((x, NORTH), (x, SOUTH)) if o < 0 else m.wall((x, SOUTH), (x, NORTH)))
        c = wall.length / 2
        for f in range(ROWS):
            z = TERRACE + .9 + f * FLOOR
            for side in (-1, 1):
                for k, (t, w) in enumerate(((5.0, 1.45), (6.75, .85))):
                    on = occupied(face + 2, f, side + 1, k)
                    if m.detail or on or not k:
                        wall.panel(c + side * t, z + .3, w, 2.1, ROOM if on else TEAL, .06)
            if m.detail:
                wall.panel(c, z + .7, .8, .85, ROOM if f % 5 == 2 else TEAL, 1.86)
        # The badge high on each shaft is left as a blank panel.
        wall.panel(c, CREST - 3.9, 1.9, 2.5, BAND, 1.87)
        for t in (-1.3, 1.3):        # roof davits
            y = MID + t
            m.wire((x + o * .3, y, CREST), (x + o * .3, y, CREST + 1.5), .07, STEEL)
            m.wire((x + o * .3, y, CREST + 1.5), (x + o * 1.7, y, CREST + 1.7), .07, STEEL)


def tower(m):
    m.box(0, MID, TERRACE, 2 * HALF, NORTH - SOUTH, TOP - TERRACE, WALL, top=False, bottom=False)
    south = m.wall((-HALF, SOUTH), (HALF, SOUTH))
    north = m.wall((HALF, NORTH), (-HALF, NORTH))
    for face, wall in enumerate((south, north)):
        for i in range(7):
            bay(m, wall, face, i)
        if m.detail:
            for z in (TERRACE + 9.8, TERRACE + 23.5, TERRACE + 37.1):
                for t in (-27.5, 27.5):
                    wall.panel(HALF + t, z, 3.2, .1, BAND, .03)
    # Two white garden frames stand in front of the lowest rooms.
    for x0, n in ((-24.6, 6), (3.9, 6)):
        w = 20.7
        for z in (TERRACE + 3.1, TERRACE + 6.0):
            m.box(x0 + w / 2, SOUTH - 2.6, z, w, .5, .42, TRIM)
        for k in range(n + 1):
            if m.detail or k in (0, n // 2, n):
                m.box(x0 + w * k / n, SOUTH - 2.6, TERRACE, .42, .42, 6, TRIM, top=False, bottom=False)
    ends(m)
    crown(m)


def frontage(m, a, b, n, top=13.6):
    """Granite arcade, green windows and an open upper loggia."""
    wall = m.wall(a, b)
    L, step = wall.length, wall.length / n
    wall.panel(L / 2, 0, L, 5.6, GRANITE, .05)
    wall.box(L / 2, 5.6, L, .5, .45, TRIM, .12)
    wall.box(L / 2, 10.0, L, .45, .4, TRIM, .12)
    wall.box(L / 2, top - .5, L, .7, .5, TRIM, .15)
    for i in range(n):
        s = step * (i + .5)
        w = step * .62
        if m.detail:
            wall.arch(s, .1, w, 4.7, ROOM if i % 4 == 1 else DARK, .1, 6)
        else:
            wall.panel(s, .1, w, 4.2, ROOM if i % 4 == 1 else DARK, .1)
        for t in ((-.17, .17) if m.detail else (0,)):
            wall.panel(s + t * step, 6.6, step * (.25 if m.detail else .56), 2.7, TEAL, .06)
        wall.panel(s, 10.8, step * .82, 1.9, SHADE, .06)
        if m.detail:
            wall.box(step * i + .01, 0, .75, .45, 10, GRANITE if i % 2 else BAND, .1, top=TRIM)
            wall.panel(s, 11.55, step * .82, .09, TRIM, .1)
            m.light(*wall.xy(s, .9), 3.2, 3.4, "ffc98a") if i % 2 else None


def pylon(m, x, y, w=4.2):
    m.box(x, y, 0, w, w, 13.9, GRANITE, top=False, bottom=False)
    m.box(x, y, 10.2, w + .15, w + .15, 3.7, WALL, top=False)
    m.box(x, y, 13.9, w + 1.3, w + 1.3, .8, TRIM)


def podium(m):
    # Four roofs share edges but not walls. The motor court stays open.
    m.box(1, -15.25, 0, 74, 41.5, TERRACE, WALL, top=DECK, bottom=False)
    m.prism([(-36, -67), (6, -67), (6, -36), (-36, -36)], 0, 13.1, WALL, DECK)
    m.prism([(26, -67), (32, -67), (38, -61), (38, -36), (26, -36)], 0, 13.1, WALL, DECK)
    frontage(m, (-36, -67), (4, -67), 8)
    frontage(m, (28, -67), (32, -67), 1)
    frontage(m, (32, -67), (38, -61), 2)
    frontage(m, (38, -61), (38, 5.5), 12)
    frontage(m, (-36, 5.5), (-36, -67), 13)
    # Entry gateway with a blank sign beam and a tiled cap.
    pylon(m, 6.2, -65.2)
    pylon(m, 25.8, -65.2)
    m.box(16, -65.2, 7.4, 15.4, 2.6, 3.6, WALL)
    m.wall((8.3, -66.5), (23.7, -66.5)).panel(7.7, 7.9, 11.6, 1.6, BAND, .06)
    m.prism(rectangle(16, -65.2, 15.4, 3.6), 11, 12.7, TILE, roof=rectangle(16, -65.2, 15.4, .3))
    if m.detail:
        pts = [(8.3 + 1.54 * i, -66.6, 5.4 + 1.55 * (1 - ((i - 5) / 5) ** 2)) for i in range(11)]
        m.rail(pts, .12, metal("b99a5a"), 4)
    for i in range(5):               # plain flags
        x = 11.6 + i * 2.2
        m.wire((x, -66.4, 11), (x, -67.6, 18.2), .07, TRIM)
        a, b = (x, -67.5, 17.8), (x + 1.25, -67.45, 17.5)
        c, d = (x + 1.2, -67.2, 16.4), (x, -67.25, 16.7)
        tint = ("c24a43", "f1eee4", "4d6b87")[i % 3]
        m.quad(d, c, b, a, tint)
        m.quad(a, b, c, d, tint)
    # Motor court: arcaded walls, paving and a glass porte-cochere.
    m.quad((10.5, -69.2, .05), (21.5, -69.2, .05), (21.5, -62, .05), (10.5, -62, .05), DRIVE)
    m.quad((6, -62, .05), (26, -62, .05), (26, -36, .05), (6, -36, .05), DRIVE)
    for a, b, n in (((6, -36), (26, -36), 3), ((6, -63), (6, -36), 5), ((26, -36), (26, -63), 5)):
        wall = m.wall(a, b)
        step = wall.length / n
        for i in range(n):
            s = step * (i + .5)
            if m.detail:
                wall.arch(s, .1, step * .66, 5, ROOM if i % 2 else DARK, .06, 6)
                for t in (-.22, .22):
                    wall.panel(s + t * step, 7.4, step * .2, 2, TEAL, .06)
            else:
                wall.panel(s, .1, step * .66, 4.4, ROOM if i % 2 else DARK, .06)
        wall.box(wall.length / 2, 6, wall.length, .4, .35, TRIM, .1)
    m.box(9.3, -48, 5.4, 6, 13, .25, glass("86a7a2"))
    for y in (-53, -43):
        m.wire((11.8, y, 5.6), (6.1, y, 8.6), .07, STEEL)
    m.light(12, -48, 4.6, 9, "ffcc8e")
    # Function hall gable with pale skylight strips.
    x0, x1, xm, y0, y1 = -14, 2, -6, -61, -37
    m.quad((x0, y1, 13.1), (x0, y0, 13.1), (xm, y0, 16.6), (xm, y1, 16.6), BAND)
    m.quad((x1, y0, 13.1), (x1, y1, 13.1), (xm, y1, 16.6), (xm, y0, 16.6), BAND)
    m.tri((x0, y0, 13.1), (x1, y0, 13.1), (xm, y0, 16.6), WALL)
    m.tri((x1, y1, 13.1), (x0, y1, 13.1), (xm, y1, 16.6), WALL)
    if m.detail:
        for i in range(5):
            y = y0 + 3 + i * 4.4
            m.quad((x1 - 1, y, 13.6), (x1 - 1, y + 1.7, 13.6), (xm + 1, y + 1.7, 16.23), (xm + 1, y, 16.23), DARK)
    # Red tile roofs behind the parapets.
    m.prism(rectangle(-25.4, -52, 18.5, 25), 13.1, 16.6, TILE, roof=rectangle(-25.4, -52, .3, 25))
    if m.detail:
        for k in range(6):
            y = -63.5 + k * 4.6
            for o in (-1, 1):
                m.beam((-25.4 + o * 9.1, y, 13.3), (-25.4, y, 16.7), .16, TRIM, 4)
        for k in range(5):
            y = -57.5 + k * 4.5
            for o in (-1, 1):
                m.beam((32 + o * 4.6, y, 13.3), (32, y, 15.7), .14, TRIM, 4)
    m.prism(rectangle(32, -48.5, 9.5, 21), 13.1, 15.6, TILE, roof=rectangle(32, -48.5, .3, 21))


def terrace(m):
    edge = TERRACE
    for x, y, w, d in ((1, -35.75, 74, .5), (37.75, -15.25, .5, 40.5), (-35.75, -15.25, .5, 40.5)):
        m.box(x, y, edge, w, d, 1.05, TRIM, bottom=False)
    m.box(-18, -27, edge, 15, 6.4, .16, TRIM, bottom=False)
    m.box(-18, -27, edge + .16, 13.8, 5.2, .06, water("58b8c4"), bottom=False)
    for x, y in ((-31, -26), (-5, -28)):     # tiled garden pavilions
        m.prism(rectangle(x, y, 7, 6), edge + 2.9, edge + 5, TILE, roof=rectangle(x, y, 1.6, .3), bottom=True)
        for u, v in ((-2.8, -2.3), (2.8, -2.3), (2.8, 2.3), (-2.8, 2.3)):
            m.box(x + u, y + v, edge, .3, .3, 2.9, SHADE, top=False, bottom=False)
    for x, w in ((-11, 24), (19, 28)):
        m.box(x, -34.6, edge, w, 1.3, .95, "6f8a55", bottom=False)
    for x, y, h in ((-33, -20.5, 6.5), (-9, -22, 7), (3, -31, 6), (12, -29, 7.5), (20, -31, 6.5), (29, -29, 8), (33.5, -24, 7)):
        m.tree(x, y, edge, h, "palm")
    for x in (-31, -21, -11, -1, 29):
        m.tree(x, -68.3, 0, 8.5, "palm")


def build(m):
    podium(m)
    terrace(m)
    tower(m)
