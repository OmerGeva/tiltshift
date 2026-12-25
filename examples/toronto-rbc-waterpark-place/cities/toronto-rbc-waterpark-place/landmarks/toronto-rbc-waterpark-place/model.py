"""RBC WaterPark Place, 88 Queens Quay West, Toronto.

Local axes follow the building: Queens Quay on -Y, Love Park on -X, Harbour
Street on +Y. Two sliding halves of glass stand on a long seven-storey block.
"""

from art import glass, silvered, turf, warm

PLACE = dict(name="RBC WaterPark Place", at=[-79.378686196, 43.641052971],
             angle=25.93, group="tower", view=[-6, 0, 66, 17.05, 60, 52], detail=54,
             replace=[[-52.4, -31.4, 40.7, 42.1], [40.7, -28.7, 64.8, 13.8],
                      [40.7, 13.8, 52.5, 42.1]],
             lot=dict(ground=[[-55.1, -36.8], [64.9, -36.8], [64.9, 13.9], [52.6, 13.9],
                              [52.6, 43.1], [-55.1, 43.1]],
                      surface="plaza"))

# Survey outlines, metres. The tower halves slip past each other by 3.2 m.
LOWER = [(-47.8, -19), (-26.5, -19), (-26.5, -21.9), (-7, -21.9), (-7, 36.6),
         (-28.2, 36.6), (-28.2, 33.4), (-47.8, 33.4)]
SHAFT = [(-47.8, -25.1), (-26.5, -25.1), (-26.5, -21.9), (-7, -21.9), (-7, 36.6),
         (-28.2, 36.6), (-28.2, 33.4), (-47.8, 33.4)]
HIGH = [(-47.8, -25.1), (-26.5, -25.1), (-26.5, -15), (-20.9, -15), (-20.9, 26),
        (-28.2, 26), (-28.2, 33.4), (-47.8, 33.4)]
BLOCK = [(-51.5, -31.4), (40.6, -31.4), (40.6, -11.5), (37.3, -11.5), (37.3, 6.8), (-51.5, 6.8)]
COLUMNS = [(x, -30.6) for x in (-47.3, -37.9, -27.4, -16.9, -7.3, 1.8, 10.8, 19.8, 28.8, 36.9)] + \
          [(-47.2, y) for y in (-20.8, -12.3, -3.3, 5.7)]

F = 4.05                       # typical storey
UNDER, ROOF7, SOFFIT = 13.7, 34., 38.
EAST_TOP, TOP = 122.2, 135.4
OFFICE = [SOFFIT+F*i for i in range(21)]
PLANT = [123.1, 126.2, 129.3, 132.3]
STEM = [UNDER+F*i for i in range(6)]

BLUE = silvered("6c9bb6")
DEEP = silvered("40708c")
BAND = silvered("83abc0")
PALE = silvered("a3c3d0")
ROOM = warm("7ea7bb")
SHOP = warm("b9a88b")
FIN = glass("cfdcdf")
LEDGE = "bcc6c9"
STEEL = "939fa5"
DARK = glass("334853")
WHITE = "e3e4df"
SEDUM = turf("8b9561")
RUST = turf("8b8659")
FROST = glass("b3c7c7")
SIGN = "50667d"


def pick(a, b, c):
    """A fixed pattern of occupied rooms, shared by both detail levels."""
    n = (a*73856093) ^ (b*19349663) ^ (c*83492791)
    n = (n ^ (n >> 13))*1274126177 & 0xffffffff
    return (n >> 11) % 1000/1000


def skin(m, a, b, levels, top, seed, style, pitch=1.95, share=.13):
    """One glazed elevation. Style is fins, ledges or flat."""
    w = m.wall(a, b)
    bays = max(1, round(w.length/pitch))
    step = w.length/bays
    for i, z in enumerate(levels):
        h = (levels[i+1] if i+1 < len(levels) else top)-z
        w.panel(w.length/2, z+.03, w.length-.12, min(.98, h*.3), BAND, .04)
        if style == "ledges":
            if m.detail:
                w.box(w.length/2, z-.13, w.length, .82, .2, LEDGE, .3)
            else:
                w.panel(w.length/2, z-.13, w.length, .27, LEDGE, .12)
        if h < 3.4:
            continue
        floor = pick(seed, i, 91)
        for j in range(bays):
            t = pick(seed+j//3, i, 7)*.6+pick(seed, i, j+13)*.4
            s = (j+.5)*step
            if t < share*(1.25+1.6*floor):
                w.panel(s, z+1.18, step-.32, h-1.5, ROOM, .06)
            elif m.detail and pick(seed, i, j+401) > .955:
                w.panel(s, z+1.04, step-.09, h-1.1, PALE, .05)
    if style == "fins":
        low = levels[0]
        for j in range(bays+1):
            s = min(max(j*step, .09), w.length-.09)
            if m.detail:
                p, q = (w.xy(s+d, .03) for d in (-.07, .07))
                r, t = (w.xy(s+d, .5) for d in (.07, -.07))
                m.sides([t, r, q, p], low, [t, r, q, p], top+.27, FIN)
            elif j % 2 == 0:
                w.panel(s, low, .26, top+.27-low, FIN, .1)
    elif m.detail:
        for j in range(1, bays):
            w.panel(j*step, levels[0], .075, top-levels[0], STEEL, .075)


def deck(m, x0, y0, x1, y1, z, tint=SEDUM):
    m.quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), tint)


def slab(m, x0, y0, x1, y1, z, h, tint, top=None, bottom=True):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, h, tint, top=top, bottom=bottom)


def tower(m):
    m.prism(LOWER, 9, SOFFIT, BLUE, False)
    m.prism(SHAFT, SOFFIT, EAST_TOP, BLUE, False)
    m.cap(SHAFT[::-1], SOFFIT, WHITE)
    m.cap([(-26.5, -21.9), (-7, -21.9), (-7, 36.6), (-28.2, 36.6), (-28.2, 26),
           (-20.9, 26), (-20.9, -15), (-26.5, -15)], EAST_TOP, WHITE)
    m.sides(HIGH, EAST_TOP, HIGH, TOP-.3, BLUE)
    well = [(-31.2, -14.2), (-21.7, -14.2), (-21.7, 25.2), (-31.2, 25.2)]
    m.cap(HIGH, TOP-.3, WHITE, [well])
    m.sides(well[::-1], TOP-3.6, well[::-1], TOP-.3, "c7ccca")
    m.cap(well, TOP-3.6, "d5d8d5")

    # South: projecting sunshades. East and west: full-height fritted fins.
    skin(m, SHAFT[0], SHAFT[1], OFFICE+PLANT, TOP, 11, "ledges", 1.78)
    skin(m, SHAFT[2], SHAFT[3], [ROOF7]+OFFICE, EAST_TOP, 23, "ledges", 1.78)
    skin(m, SHAFT[7], (-47.8, 6.8), [9.2]+STEM, SOFFIT, 37, "fins")
    skin(m, SHAFT[7], SHAFT[0], OFFICE+PLANT, TOP, 41, "fins")
    skin(m, SHAFT[3], (-7, 6.8), [ROOF7]+OFFICE, EAST_TOP, 59, "fins")
    skin(m, (-7, 6.8), SHAFT[4], STEM+OFFICE, EAST_TOP, 67, "fins")
    skin(m, SHAFT[4], SHAFT[5], STEM+OFFICE, EAST_TOP, 73, "flat", 2.1)
    skin(m, SHAFT[6], SHAFT[7], [9.2]+STEM+OFFICE+PLANT, TOP, 83, "flat", 2.1)
    # Glass plant screen where the taller half meets the lower roof.
    for a, b in ((HIGH[3], HIGH[4]), (HIGH[2], HIGH[3]), (HIGH[4], HIGH[5])):
        w = m.wall(a, b)
        for z in (126.4, 130.7):
            w.panel(w.length/2, z, w.length, .2, STEEL, .05)

    z = TOP-.17
    deck(m, -45.9, 6.8, -32.7, 31.6, z)
    deck(m, -45.9, -20.4, -32.7, 5.4, z, RUST)
    deck(m, -31.2, -20.4, -28.2, -15.8, z, RUST)
    for x in (-41.3, -32.2):
        slab(m, x-4.2, -23.8, x+4.2, -21.6, TOP-.29, .14, DARK, bottom=False)
    slab(m, -45.4, -15.2, -39.5, -11.8, TOP-.29, .2, DARK, bottom=False)
    z = EAST_TOP+.13
    deck(m, -19.6, -20.3, -8.7, 34.9, z, RUST)
    deck(m, -26.6, 27.6, -19.6, 34.9, z, RUST)

    # Plant stays below the screen: cooler, stair head and the window rig.
    slab(m, -30.7, 17.5, -26.8, 23.9, TOP-3.6, 2.5, STEEL, bottom=False)
    slab(m, -25.6, 19.7, -22.4, 24.3, TOP-3.6, 2.9, "ced2cf", DARK, False)
    slab(m, -30.7, 3.4, -26.5, 9.2, TOP-3.6, 1.8, WHITE, SEDUM, False)
    slab(m, -25.4, 7, -23, 10.7, TOP-3.6, 2.8, "ede9da", bottom=False)
    slab(m, -24.6, -11.6, -23.8, 7, TOP-1.7, .8, "eee6cd")
    if m.detail:
        for x in (-29.7, -27.8):
            for y in (19.1, 22.2):
                m.column(x, y, TOP-1.1, .8, .24, DARK, 10)
        for x in (-25.8, -22.6):
            slab(m, x-.09, -13, x+.09, 18, TOP-3.5, .2, STEEL, bottom=False)


def block(m):
    """The horizontal seven-storey block, held above a tall glass lobby."""
    m.prism(BLOCK, UNDER, ROOF7, DEEP, WHITE, bottom=False)
    m.cap(BLOCK[::-1], UNDER, "cfd2ce")
    for k, seed in ((0, 101), (1, 113), (2, 127), (3, 131), (4, 137), (5, 149)):
        a, b = BLOCK[k], BLOCK[(k+1) % 6]
        if k == 4:
            a, b = (37.3, 6.8), (-7, 6.8)
        skin(m, a, b, STEM[:5], ROOF7, seed, "flat" if k in (2, 3) else "ledges", 1.95, .15)
    # Eighth-floor shoulder beside the open corner.
    slab(m, -51.4, -18.8, -47.7, 6.7, ROOF7, SOFFIT-ROOF7, DEEP, WHITE, False)
    skin(m, (-51.4, 6.7), (-51.4, -18.8), [ROOF7], SOFFIT, 151, "ledges", 1.95, .15)
    deck(m, -5, -29.2, 35.2, 4.8, ROOF7+.15)
    deck(m, -44.8, -29.5, -27.4, -26.7, ROOF7+.12, DARK)
    if m.detail:
        for x, y in ((3, -8), (3, -24), (13, -2), (17, -20), (28, -5), (29, -25)):
            slab(m, x-.45, y-.45, x+.45, y+.45, ROOF7+.1, .35, WHITE, bottom=False)


def lobby(m):
    room = [(-46.5, -29.8), (40, -29.8), (40, 6.8), (-46.5, 6.8)]
    m.prism(room, 0, UNDER, DEEP, False)
    for k, (a, b) in enumerate(((room[0], room[1]), (room[3], room[0]))):
        w = m.wall(a, b)
        n = round(w.length/3.1)
        d = w.length/n
        for i in range(n):
            if pick(211+k, i, 3) < .62:
                w.panel((i+.5)*d, .55, d-.32, 4.15, SHOP, .06)
            if pick(223+k, i//2, 5) < .45:
                w.panel((i+.5)*d, 4.95, d-.32, 3.9, SHOP, .06)
            if pick(227+k, i, 9) < .25:
                w.panel((i+.5)*d, 10.5, d-.32, 2.5, ROOM, .06)
        for z in (4.75, 9.1, 13.1):
            w.panel(w.length/2, z, w.length, .19, STEEL, .09)
        if m.detail:
            for i in range(n+1):
                w.box(min(max(i*d, .1), w.length-.1), 0, .13, .32, 9.2, STEEL, .14, False)
    for x, y in COLUMNS:
        m.column(x, y, 0, .53, UNDER, "b6bcbe", 12 if m.detail else 5, cap=False)

    # Frosted glass canopy, rising a little toward the curb.
    a, b, c, d = (-52, -35.6, 9.95), (64.7, -35.6, 9.95), (64.7, -29.8, 9.35), (-52, -29.8, 9.35)
    m.quad(a, b, c, d, FROST)
    m.quad(*[(x, y, z-.25) for x, y, z in (d, c, b, a)], "bfcbca")
    m.quad(*[(x, y, z-.25) for x, y, z in (a, b)], b, a, LEDGE)
    m.quad((*d[:2], 9.1), (*a[:2], 9.7), a, d, LEDGE)
    m.quad((*b[:2], 9.7), (*c[:2], 9.1), c, b, LEDGE)
    slab(m, -52, -29.8, -46.5, 6.8, 9.1, .25, LEDGE, FROST)
    if m.detail:
        for i in range(39):
            x = -51.7+i*3.05
            m.quad((x-.07, -35.6, 10.0), (x+.07, -35.6, 10.0),
                   (x+.07, -29.8, 9.4), (x-.07, -29.8, 9.4), STEEL)
    for x, y in ((-49.2, -18), (-49.2, 0), (-36, -33), (-12, -33), (12, -33), (34, -33), (55, -33)):
        m.light(x, y, 8.6, 9.5, "ffd6a0")


def low_podium(m):
    # Harbour Street, the park corner and the shoulder beside the older towers.
    east = [(40, -28.6), (64.7, -28.6), (64.7, 13.7), (52.4, 13.7), (52.4, 32.7),
            (36.8, 32.7), (36.8, 42.1), (-28.2, 42.1), (-28.2, 6.8), (40, 6.8)]
    m.prism(east, 0, UNDER, DEEP, WHITE)
    slab(m, -52.4, 11, -28.2, 42.1, 0, 9.2, DEEP, WHITE, False)
    slab(m, -47.8, 6.8, -28.2, 11, 0, 9.2, DEEP, WHITE, False)
    slab(m, 36.8, 32.7, 52.4, 42.1, 0, 8.2, "bfc1bc", WHITE, False)
    # Wide eaves toward Harbour Street.
    slab(m, -28.2, 42.1, 36.4, 45.9, 12.9, .75, LEDGE, WHITE)
    slab(m, -54, 41, -28.2, 45.9, 8.5, .68, LEDGE, WHITE)
    slab(m, -54, 7, -52.4, 41, 8.5, .68, LEDGE, WHITE)
    for k, (a, b, h) in enumerate((((36.4, 42.1), (-28.2, 42.1), 12.7), ((-28.2, 42.1), (-52.4, 42.1), 8.4),
                                   ((-52.4, 41), (-52.4, 11), 8.4), ((40.7, -28.6), (64.7, -28.6), 13.1))):
        w = m.wall(a, b)
        n = round(w.length/3.2)
        d = w.length/n
        for i in range(n):
            if pick(307+k, i, 5) < .38:
                w.panel((i+.5)*d, .6, d-.35, 3.6, SHOP, .06)
            if pick(311+k, i, 8) < .27:
                w.panel((i+.5)*d, 4.7, d-.35, 3.1, ROOM, .06)
        for z in ((4.35, 8.1, h) if h > 9 else (4.35, h)):
            w.panel(w.length/2, z, w.length, .23, STEEL, .09)
        if k == 1:  # Closed vehicle entrance from Harbour Street.
            w.panel(15.5, 0, 6.8, 4.2, "8d9699", .13)
        if m.detail:
            for i in range(n+1):
                w.panel(min(max(i*d, .1), w.length-.1), 0, .14, h, STEEL, .1)
    if m.detail:
        w = m.wall((36.4, 45.8), (-28.2, 45.8))
        w.panel(w.length/2, UNDER, w.length, 1.05, FROST, 0)
        w.panel(w.length/2, UNDER+1.05, w.length, .08, STEEL, .02)

    # Planted roofs, parted by white walks.
    z = UNDER+.13
    deck(m, -5.2, 8.6, 17.6, 40.4, z)
    deck(m, 19.2, 14.8, 36, 40.4, z)
    deck(m, 36, 14.8, 42, 31, z)
    deck(m, 42.2, -26.8, 46.4, -.2, z)
    deck(m, 54.4, -26.8, 63, -.2, z)
    deck(m, 46.4, -2.3, 54.4, -.2, z)
    deck(m, 42.2, 8.8, 63.4, 12.6, z)
    slab(m, 27.6, 28, 34.9, 42, UNDER, 2.9, WHITE, None, False)
    deck(m, 28.9, 29.3, 33.6, 40.6, UNDER+3.02)
    slab(m, 47.4, -24.8, 53.4, -3.3, UNDER, .85, WHITE, FROST, False)
    slab(m, 42.8, 23.7, 52.3, 32.6, UNDER, 1.7, "b9bcb8", "a9aaa4", False)
    # Glazed passage to the older buildings.
    m.prism([(37.4, 1), (64.6, 1), (64.6, 7.4), (37.4, 7.4)], UNDER, 15.2, FROST,
            silvered("8fb9cc"))
    if m.detail:
        for i in range(1, 10):
            x = 37.4+i*2.72
            slab(m, x-.06, 1, x+.06, 7.4, 15.2, .08, WHITE, bottom=False)
        for i in range(1, 8):
            y = -24.8+i*2.69
            slab(m, 47.4, y-.06, 53.4, y+.06, UNDER+.85, .08, WHITE, bottom=False)
        for x, y in ((32.5, 24.6), (32.5, 20.6), (28.4, 16.6)):
            slab(m, x-1.7, y-.9, x+1.7, y+.9, UNDER, .65, WHITE, DARK, False)
        for x in (44.5, 47.5, 50.5):
            m.column(x, 28, UNDER+1.7, .95, .4, STEEL, 10)

    # Start of the enclosed footbridge. The span over the street stays out.
    slab(m, 29.1, 42.1, 33.7, 46.8, 6.9, 5.9, silvered("a9c4c8"), WHITE)
    for x, side in ((29.1, -1), (33.7, 1)):
        for z in (6.9, 12.3):
            slab(m, x-.18, 42.1, x+.18, 46.8, z, .55, LEDGE)
        if m.detail:
            m.beam((x+side*.08, 42.3, 7.4), (x+side*.08, 46.6, 12.3), .19, WHITE, 4)
    m.light(31.4, 46, 8.5, 9, "ffe1b4")
    for x in (-42, -16, 6):
        m.light(x, 44, 7.6, 10, "ffd6a0")


def blank_signs(m):
    """Plain panels only. No names or emblems."""
    w = m.wall((-51.5, 6.8), (-51.5, -31.4))
    w.box(27.2, 28.2, 5.2, .45, 6.5, SIGN, .95)
    w = m.wall((-47.8, 33.4), (-47.8, -25.1))
    w.box(54.6, 127.5, 5.6, .4, 6.3, SIGN, .8)
    w = m.wall((-47.8, -25.1), (-26.5, -25.1))
    w.box(17.4, 127.5, 5.2, .4, 6.3, SIGN, 1)
    slab(m, -44.6, -34.3, -42.5, -33.5, 0, .35, STEEL, bottom=False)
    slab(m, -44.5, -34.2, -42.6, -33.6, .35, 5.3, "e9ebe8", bottom=False)


def build(m):
    low_podium(m)
    lobby(m)
    block(m)
    tower(m)
    blank_signs(m)
