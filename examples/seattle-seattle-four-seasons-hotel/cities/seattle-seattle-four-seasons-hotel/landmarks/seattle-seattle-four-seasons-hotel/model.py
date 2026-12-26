"""Four Seasons Hotel Seattle, 99 Union Street. Local metres. See source.json.

-Y faces First Avenue, +X faces Union Street, +Y faces Post Alley and the bay.
Zero is mid-block First Avenue grade. The U opens toward the water over a pool
deck. Roofs step down in five tiers toward Union Street.
"""
from zlib import crc32
from art import clear_glass, edges, glass, metal, warm, washed, water, window

PLACE = dict(
    name="Four Seasons Hotel Seattle", at=[-122.33915684, 47.60737847], angle=121.6,
    group="building", view=[0, 0, 31, 17.75, 58, 97], detail=54,
    replace=[[-31.6, -17.3, 30.7, 18]],
    lot=dict(ground=[-32.0, -18.3, 31.7, 18.5], surface="plaza"))

BRONZE = metal("6f6158")
JOINT = metal("5a4f49")
STONE = "a29c93"
SHADOW = "77736e"
BLUE = glass("4a7098")
SMOKE = glass("3f596b")
PANE = glass("67879a")
DARK = glass("2f4558")
MULLION = metal("83a0b8")
SLAB = "b9b4aa"
RAIL = clear_glass("b7d0d8")
ROOF = "d9d6cf"
DECK = "c3b8a5"
WOOD = "b5713f"
TERRA = "c0633a"
LEAF = "6f8f55"

# Survey elevations less 26.4 m.
LOW, METAL, POOL, GLASS = -.6, 11.0, 14.1, 35.7
TERRACE, STEP, NORTH, GARDEN, MID, SOUTH = 51.6, 54.6, 58.4, 61.8, 65.4, 69.6
HOTEL = [11.0, 14.1, 17.1, 20.1, 23.1, 26.1, 29.1, 32.3]
HOMES = [35.7, 38.9, 42.1, 45.2, 48.4, 51.6, 54.6, 58.3, 61.7, 65.4]


def pick(*key):
    return crc32(repr(key).encode()) % 1000


def face(m, side, at, u0, u1, z0, z1, paint):
    """A rectangle on one compass side. `at` is its plane, u runs along the wall."""
    a, b = {"E": ((u0, at), (u1, at)), "W": ((u1, at), (u0, at)),
            "N": ((at, u0), (at, u1)), "S": ((at, u1), (at, u0))}[side]
    m.quad((*a, z0), (*b, z0), (*b, z1), (*a, z1), paint)


def out(side, at, d):
    return at + d if side in "NW" else at - d


def block(m, x0, y0, x1, y1, z0, z1, paint, top=None, bottom=False):
    m.box((x0 + x1) / 2, (y0 + y1) / 2, z0, x1 - x0, y1 - y0, z1 - z0, paint, top=top, bottom=bottom)


def windows(m, side, at, columns, floors=HOTEL, sill=.55, height=1.95, key="", rate=260):
    """Punched hotel windows. The same rooms are lit in both meshes."""
    for i, z in enumerate(floors):
        for j, (u0, u1) in enumerate(columns):
            narrow = u1 - u0 < 1
            room = not narrow and pick(side, key, i, j) < rate
            if narrow and not m.detail:
                continue
            # One lit room at most, never the whole width of a long opening.
            face(m, side, out(side, at, .05), u0, u1, z + sill, z + sill + height, PANE if not narrow else DARK)
            if room:
                w = min(u1 - u0, 3.1)
                s = u0 if pick(key, i, j, "s") < 500 else u1 - w
                face(m, side, out(side, at, .09), s + .1, s + w - .1, z + sill + .1, z + sill + height - .1,
                     (warm if i % 2 else window)("c9ae86"))
            if m.detail and not narrow:
                # Folded metal sill and jambs.
                a, b = sorted((out(side, at, 0), out(side, at, .2)))
                for v0, v1, c0, c1 in ((u0 - .14, u1 + .14, z + sill - .14, z + sill), (u0 - .14, u0, z + sill, z + sill + height),
                                       (u1, u1 + .14, z + sill, z + sill + height)):
                    if side in "EW":
                        block(m, v0, a, v1, b, c0, c1, JOINT)
                    else:
                        block(m, a, v0, b, v1, c0, c1, JOINT)
            if m.detail and u1 - u0 > 2.6:
                n = round((u1 - u0) / 1.5)
                for k in range(1, n):
                    u = u0 + (u1 - u0) * k / n
                    face(m, side, out(side, at, .13), u - .05, u + .05, z + sill, z + sill + height, JOINT)


def joints(m, side, at, u0, u1, floors=HOTEL):
    if m.detail:
        n = round((u1 - u0) / 2.35)
        for k in range(1, n):
            u = u0 + (u1 - u0) * k / n
            face(m, side, out(side, at, .02), u - .035, u + .035, floors[0], GLASS, JOINT)
        for z in floors[1:]:
            face(m, side, out(side, at, .03), u0, u1, z - .06, z + .06, JOINT)


def glazing(m, side, at, u0, u1, z0, z1, paint=BLUE, step=3.2, bay=3.0):
    """Curtain wall with a light grid close up. Scattered rooms match in both meshes."""
    face(m, side, out(side, at, .05), u0, u1, z0, z1, paint)
    cols, rows = max(1, round((u1 - u0) / bay)), max(1, round((z1 - z0) / step))
    for i in range(rows):
        for j in range(cols):
            r = pick("home", side, round(at), round(u0), i, j)
            if r < 105:
                w, h = (u1 - u0) / cols, (z1 - z0) / rows
                face(m, side, out(side, at, .08), u0 + j * w + .12, u0 + (j + 1) * w - .12,
                     z0 + i * h + .35, z0 + (i + 1) * h - .3, (warm if r % 2 else window)("8fa3a6"))
    if m.detail:
        n = 2 * cols
        for k in range(1, n):
            u = u0 + (u1 - u0) * k / n
            face(m, side, out(side, at, .1), u - .035, u + .035, z0, z1, MULLION)
        for k in range(1, rows):
            z = z0 + (z1 - z0) * k / rows
            face(m, side, out(side, at, .1), u0, u1, z - .06, z + .06, MULLION)


def balcony(m, x0, y0, x1, y1, z, rails, slab=.36):
    block(m, x0, y0, x1, y1, z - slab, z, SLAB, bottom=True)
    for side in rails:
        at = {"E": y0, "W": y1, "N": x1, "S": x0}[side]
        u0, u1 = (x0, x1) if side in "EW" else (y0, y1)
        face(m, side, at, u0, u1, z, z + 1.05, RAIL)
        if m.detail:
            face(m, side, out(side, at, .03), u0, u1, z + 1.02, z + 1.12, MULLION)


def base(m):
    # Solid levels, with the arrival court cut under the Union Street rooms.
    ring = [(-31.5, -17), (30.5, -17), (30.5, -12.6), (21, -12.6), (21, 14.2), (30.5, 14.2),
            (30.5, 16.3), (-31.5, 16.3)]
    m.prism(ring, LOW, 7.4, STONE, cap=False)
    block(m, -31.5, -17, 30.5, 16.3, 7.4, METAL, STONE, top=False)
    m.quad((21, -12.6, 7.4), (21, 14.2, 7.4), (30.5, 14.2, 7.4), (30.5, -12.6, 7.4), washed(WOOD))
    m.quad((21, -12.6, .05), (30.5, -12.6, .05), (30.5, 14.2, .05), (21, 14.2, .05), "7d7a75")
    block(m, 21, 13.9, 30.5, 14.2, LOW, .05, STONE)
    # Lobby wall behind the court.
    for y0, y1, paint in ((-12.2, -7, "8b8378"), (-6.6, 0, warm("d9b27c")), (.4, 5, DARK), (5.4, 13.8, "8b8378")):
        face(m, "N", 21.08, y0, y1, .1, 5.6, paint)
    for y in (-3.4, 5.4):
        block(m, 29.2, y - .55, 30.4, y + .55, 0, 7.4, STONE, top=False)
    # Upper windows and the glass canopies over the drive.
    for y0, y1 in ((-11.8, -4.2), (-2.6, 4.6), (6.2, 13.4)):
        face(m, "N", 30.58, y0, y1, 8, 10.3, PANE)
    for y0, y1 in ((-12.6, -4), (-3, 5), (6, 14)):
        m.quad((30.5, y0, 6.9), (33.2, y0, 7.5), (33.2, y1, 7.5), (30.5, y1, 6.9), glass("7f9f9b"))
        m.quad((30.5, y1, 6.8), (33.2, y1, 7.4), (33.2, y0, 7.4), (30.5, y0, 6.8), glass("6c8a85"))
        if m.detail:
            for k in range(4):
                y = y0 + .15 + (y1 - y0 - .3) * k / 3
                m.beam((30.4, y, 6.7), (33.3, y, 7.35), .1, JOINT, 4)
    # First Avenue shopfronts between concrete piers.
    for i, (x0, x1) in enumerate(((20.6, 27.6), (11.4, 19.2), (2, 10), (-24.2, -15), (-31, -25.6))):
        face(m, "E", -17.06, x0, x1, .5, 10.3, glass("34454e"))
        face(m, "E", -17.12, x0 + 1.3, x1 - .3, 1, 4.4, warm("caa06a") if i in (0, 2, 3) else DARK)
        face(m, "E", -17.12, x0, x0 + 1, 1.8, 10.3, TERRA)
        block(m, x0, -18.3, x1, -17, 4.75, 4.95, glass("66757c"), bottom=True)
        if m.detail:
            for z in (6.6, 8.5):
                face(m, "E", -17.13, x0 + 1, x1, z, z + .12, JOINT)
            for k in range(1, 4):
                u = x0 + 1 + (x1 - x0 - 1) * k / 4
                face(m, "E", -17.14, u - .06, u + .06, 1, 10.3, JOINT)
    # Blank hotel sign panel on the corner pier, and three plain flags.
    block(m, 30.5, -16.5, 30.66, -13.4, 1.9, 4.6, "4a4540")
    for y, cloth in ((-15.9, "a94a48"), (-14.9, "dcd8d0"), (-13.9, "4b6b9a")):
        m.beam((30.5, y, 6.2), (33, y, 10.9), .07 if m.detail else .1, JOINT, 4)
        a, b, c, d = (32.9, y, 10.7), (32.0, y, 9.0), (32.1, y + .15, 7.2), (33.0, y + .15, 8.7)
        m.quad(a, b, c, d, cloth)
        m.quad(d, c, b, a, cloth)


def podium(m):
    """Bay side of the shared lower levels, under the pool."""
    block(m, -17.8, 16.3, 6.2, 18, LOW, POOL, BRONZE, top=False)
    face(m, "W", 18.05, -17.8, 6.2, LOW, 2.8, STONE)
    for i in range(6):
        u = -17.1 + i * 3.9
        face(m, "W", 18.06, u, u + 3.2, 8.4, 12.1, PANE)
        face(m, "W", 18.06, u + .3, u + 2.9, 4.2, 6.7, DARK)
        if i in (1, 4):
            face(m, "W", 18.1, u + .15, u + 1.5, 8.6, 11.9, warm("cfae80"))
        if m.detail:
            face(m, "W", 18.12, u + 1.55, u + 1.65, 8.4, 12.1, JOINT)
    face(m, "W", 16.36, 6.8, 20.4, 8, 11, PANE)
    face(m, "W", 16.36, 6.8, 20.4, 3.6, 6.8, "4d3c30")
    face(m, "W", 16.40, 13.6, 16.5, 3.8, 6.6, washed(WOOD))
    face(m, "W", 16.38, 6.8, 20.4, 11.6, 13.5, "4c4844")
    face(m, "W", 16.36, -31, -18.4, 3.4, 6.2, DARK)
    face(m, "W", 16.36, -31.5, 30.5, LOW, 2.6, SHADOW)
    if m.detail:
        for k in range(1, 6):
            z = 11.6 + 1.9 * k / 6
            face(m, "W", 16.42, 6.8, 20.4, z - .05, z + .05, BRONZE)
        for k in range(1, 5):
            u = 6.8 + 13.6 * k / 5
            face(m, "W", 16.42, u - .06, u + .06, 8, 11, JOINT)


def hotel(m):
    ring = [(-31.5, -17), (-13.5, -17), (-13.5, -16.3), (-3.2, -16.3), (-3.2, -17), (30.5, -17),
            (30.5, 16.3), (6.2, 16.3), (6.2, -2), (-17.8, -2), (-17.8, 16.3), (-31.5, 16.3)]
    m.prism(ring, METAL, GLASS, BRONZE, cap=False)
    m.prism(ring, GLASS, TERRACE, SMOKE, cap=False)
    # First Avenue.
    front = [(27, 29.3), (22.6, 23.2), (17.4, 20), (14, 14.6), (11.2, 11.8), (6.4, 9), (2.2, 2.8)]
    windows(m, "E", -17, front, key="f")
    windows(m, "E", -17, [(-16.6, -14.8), (-20.4, -19.8), (-25, -22.8), (-28.2, -27.6), (-30.8, -29.4)], key="g")
    joints(m, "E", -17, -3.2, 30.5)
    joints(m, "E", -17, -31.5, -13.5)
    # Union Street: one slim bay and three broad ones.
    windows(m, "N", 30.5, [(-15.9, -14.2), (-11.8, -4.4), (-2.4, 4.6), (7, 13.6)], key="u", rate=330)
    joints(m, "N", 30.5, -17, 16.3)
    # Bay fronts of both wings, with the dark projecting stack near Union Street.
    block(m, 21.2, 16.3, 26, 17.3, 12.6, GLASS, BRONZE, top=None, bottom=True)
    windows(m, "W", 17.3, [(21.5, 25.7)], HOTEL[1:], key="p", rate=200)
    windows(m, "W", 16.3, [(26.4, 29.8)], key="q")
    windows(m, "W", 16.3, [(19.2, 19.9), (11.6, 14.6), (7.4, 9)], HOTEL[1:], key="r")
    windows(m, "W", 16.3, [(-20.6, -18.9), (-25.4, -22.6), (-30.4, -28.6)], key="s")
    joints(m, "W", 16.3, 6.2, 21.2, HOTEL[1:])
    joints(m, "W", 16.3, -31.5, -17.8)
    # Court.
    windows(m, "W", -2, [(-15.6, -13.2), (-9.8, -7.4), (-4, -1.6), (1.8, 4.2)], HOTEL[1:], key="c")
    windows(m, "N", -17.8, [(1, 3.4), (6, 8.4), (11.4, 13.8)], HOTEL[1:], key="d")
    windows(m, "S", 6.2, [(1, 3.4), (6, 8.4), (11.4, 13.8)], HOTEL[1:], key="e")
    windows(m, "S", -31.58, [(-9.6, -7.4), (1.4, 3.6), (9.4, 11.6)], HOTEL[2:], key="z", rate=170)


def deck(m):
    block(m, -17.8, -2, 6.2, 18, 13.6, POOL, DECK)
    block(m, -17.8, 17.6, 6.2, 18, POOL, 15.0, BRONZE)
    for x0, y0, x1, y1 in ((-3.2, 2.2, -.8, 13), (2.2, 3, 5.4, 10.2), (-14, 3, -11.8, 6)):
        block(m, x0 - .3, y0 - .3, x1 + .3, y1 + .3, POOL, 14.3, "dedad1")
        m.cap([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], 14.36, water("4f9fb4"))
    for x0, y0, x1, y1 in ((-17.2, 8.6, -14.2, 10.6), (-9.4, 13.6, -5.6, 14.8), (-9.4, 1, -5.6, 2.2)):
        block(m, x0, y0, x1, y1, POOL, 14.9, STONE, top=LEAF)
    m.light(-2, 8, 15.4, 7, "9fd8e6")
    if m.detail:
        for x, y in ((-10.6, 5), (-10.6, 9.4), (-15, 13.6)):
            m.column(x, y, POOL, .06, 2.3, MULLION, 5)
            m.column(x, y, 16.2, 1.5, .5, "e9e2d2", 8, .12)
        for i in range(5):
            block(m, -7, 3.6 + i * 1.9, -5.2, 4.3 + i * 1.9, POOL, 14.5, "ece8df")


def well(m, ring, z, paint, holes):
    """A roof with sunken private terraces."""
    m.cap(ring, z, paint, holes)
    for hole in holes:
        for (a, b), (c, d) in edges(hole):
            m.quad((a, b, z - 3.5), (a, b, z), (c, d, z), (c, d, z - 3.5), SLAB)
        m.cap(hole[::-1], z - 3.5, DECK)


def residences(m):
    # Walls above the terrace level. Each roof tier follows the survey.
    south = [(-31.5, -17), (-13.5, -17), (-13.5, -16.3), (-4.4, -16.3), (-4.4, 1.4), (-17.8, 1.4),
             (-17.8, 16.3), (-22, 16.3), (-22, 15), (-31.5, 15)]
    lower = south[:7] + [(-31.5, 16.3)]
    m.prism(lower, TERRACE, MID, SMOKE, cap=False)
    m.cap([(-31.5, 15), (-22, 15), (-22, 16.3), (-31.5, 16.3)], MID, DECK)
    m.prism(south, MID, SOUTH, SMOKE, cap=False)
    well(m, south, SOUTH, ROOF, [[(x0, -15.2), (x0, -9), (x1, -9), (x1, -15.2)] for x0, x1 in ((-27, -24.8), (-16.2, -14))])
    m.prism([(-4.4, -17), (3.2, -17), (3.2, 1.4), (-4.4, 1.4)], TERRACE, MID, SMOKE, ROOF)
    block(m, -4.4, -17, 3.2, -10, MID, 67.2, SLAB, ROOF)
    garden = [(3.2, -17), (18.5, -17), (18.5, -4.7), (20.8, -4.7), (20.8, 17), (9.5, 17), (9.5, 7), (6.2, 7),
              (6.2, 1.4), (3.2, 1.4)]
    m.prism(garden, TERRACE, GARDEN, SMOKE, ROOF)
    m.prism([(18.5, -17), (25.8, -17), (25.8, -13.4), (28.8, -13.4), (28.8, 13.6), (20.8, 13.6), (20.8, -4.7), (18.5, -4.7)],
            TERRACE, NORTH, SMOKE, ROOF)
    block(m, 25.8, -17, 28.8, -13.4, TERRACE, STEP, BLUE, DECK)
    block(m, 6.2, 7, 9.5, 13.6, TERRACE, NORTH, SMOKE, ROOF)
    m.cap([(28.8, -17), (30.5, -17), (30.5, 16.3), (28.8, 16.3)], TERRACE, DECK)
    m.quad((-17.8, -2, TERRACE), (-17.8, 1.4, TERRACE), (6.2, 1.4, TERRACE), (6.2, -2, TERRACE), SLAB)

    # Two floating glass boxes and the full-height blade on First Avenue.
    block(m, 2, -17.9, 18.8, -17, 35.2, GARDEN + .1, BLUE, top="98a3a8", bottom=True)
    glazing(m, "E", -17.9, 2, 18.8, 35.2, GARDEN + .1)
    block(m, -30.8, -17.9, -13.5, -17, 35.2, SOUTH + .3, BLUE, top="98a3a8", bottom=True)
    glazing(m, "E", -17.9, -30.8, -13.5, 35.2, SOUTH + .3)
    block(m, -3.2, -17.9, -1.1, -17, 0, 67.3, BLUE, top="98a3a8")
    glazing(m, "E", -17.9, -3.2, -1.1, .6, 67.3)
    # Concrete between them, with dark horizontal slots.
    face(m, "E", -16.36, -13.5, -3.2, .3, SOUTH, STONE)
    for i, z in enumerate(HOTEL + HOMES):
        x0, x1 = (-12.6, -6.6)
        face(m, "E", -16.42, x0, x1, z + .8, z + 2.3, DARK)
        if pick("slot", i) < 260:
            face(m, "E", -16.46, x0 + .2, x0 + 2.4, z + .95, z + 2.15, warm("cbb085"))
        if m.detail:
            block(m, x0 - .3, -16.95, x1 + .3, -16.36, z + .4, z + .65, STONE, bottom=True)
    # Flush glass toward the corner, with the small dark windows.
    glazing(m, "E", -17, 19.4, 25.4, GLASS, NORTH)
    face(m, "E", -17.08, 18.8, 19.4, GLASS, NORTH, DARK)
    if m.detail:
        for z in HOMES[:7]:
            face(m, "E", -17.16, 22, 22.6, z + .7, z + 2, DARK)
    # Union Street glass, two dark seams, and the setback top floors.
    for y0, y1 in ((-13.6, -4.2), (-3.8, 5.6), (6, 16.3)):
        glazing(m, "N", 30.5, y0, y1, GLASS, TERRACE)
    for y in (-4, 5.8):
        face(m, "N", 30.6, y - .2, y + .2, GLASS, TERRACE, DARK)
    if m.detail:
        for y, z in ((-7, 41), (-7, 44.2), (8.6, 41), (8.6, 47.4), (8.6, 44.2)):
            face(m, "N", 30.66, y, y + .7, z, z + 1.5, DARK)
    glazing(m, "N", 28.8, -13.4, 13.6, TERRACE, NORTH)
    face(m, "N", 30.5, -17, 16.3, TERRACE, TERRACE + 1.05, RAIL)

    # Bay fronts.
    glazing(m, "W", 16.3, 10.8, 21, GLASS, TERRACE)
    glazing(m, "W", 17, 9.5, 20.8, TERRACE + .4, GARDEN)
    glazing(m, "W", 16.3, -21, -17.8, GLASS, SOUTH)
    glazing(m, "N", -17.8, -2, 16.3, GLASS, SOUTH)
    glazing(m, "S", 6.2, -2, 16.3, GLASS, TERRACE)
    glazing(m, "W", -2, -17.8, 6.2, GLASS, TERRACE, SMOKE)
    glazing(m, "W", 1.4, -17.8, 3.2, TERRACE + .5, MID, glass("6d918f"))
    # Rooms behind the balconies.
    glazing(m, "W", 16.3, -31, -21.2, GLASS, MID, SMOKE)
    glazing(m, "W", 15, -31, -22, MID, SOUTH, SMOKE)
    glazing(m, "W", 16.3, 21.2, 29.9, GLASS, TERRACE, SMOKE)
    glazing(m, "W", 16.3, 6.4, 10.7, GLASS, TERRACE, SMOKE)
    glazing(m, "W", 13.6, 21, 28.6, TERRACE, NORTH - .7, SMOKE, 3)
    # Concrete end walls frame the balconies.
    face(m, "W", 16.36, 30, 30.5, GLASS, TERRACE, STONE)
    face(m, "S", -31.56, -17, 16.3, METAL, MID, STONE)
    face(m, "S", -31.56, -17, 15, MID, SOUTH, STONE)
    for z in HOMES:
        for y0, y1 in ((-9.6, -7.4), (1.4, 3.6), (9.4, 11.6)):
            face(m, "S", -31.62, y0, y1, z + .7, z + 2.3, warm("c9ae86") if pick("south", round(z), round(y0)) < 130 else DARK)
        if m.detail:
            face(m, "S", -31.6, -17, 15, z - .08, z + .08, SHADOW)
    for i, z in enumerate(HOMES):
        balcony(m, -30.6, 15 if z == MID else 16.3, -21, 18, z, "WNS")
        if i < 5:
            balcony(m, 21, 16.3, 30.4, 18, z, "WS")
            balcony(m, 6.2, 16.3, 10.8, 18, z, "WN")
            balcony(m, 25.4, -18, 30.5, -17, z, "ES")
            face(m, "E", -17.08, 25.4, 29.8, z + .2, z + 2.7, PANE)
            face(m, "N", 30.58, -16.2, -14, z + .3, z + 2.6, PANE)
            if pick("corner", i) < 400:
                face(m, "E", -17.12, 25.7, 27.8, z + .3, z + 2.6, warm("d6b588"))
    face(m, "N", 30.56, -17, -16.2, GLASS, TERRACE, STONE)
    balcony(m, 25.4, -18, 30.5, -17, TERRACE, "ES")
    # The broad terrace, its deep roof overhangs and slim columns.
    balcony(m, 6.2, 13.6, 30.5, 18, TERRACE, "WS")
    for x0, x1, xs in ((20.8, 29.6, (21.6, 28.9)), (5.6, 9.5, (7,))):
        block(m, x0, 13.6, x1, 17.4, 57.7, NORTH, SLAB, ROOF, bottom=True)
        for x in xs:
            block(m, x - .3, 16.4, x + .3, 17, TERRACE, 57.7, STONE, top=False)
    for z in (TERRACE, STEP):
        balcony(m, -17.8, 1.4, 4.6, 2.4, z, "W")


def roofs(m):
    # Planted communal terrace on the 88 m survey tier.
    block(m, 8, -.4, 19.2, 15.4, GARDEN, 62.05, DECK)
    lawn = [(9.4, 1.6), (12, .4), (14.6, 1.8), (17.4, 1), (18.2, 4.2), (16.2, 6.6), (17.6, 9.6),
            (16, 12.6), (13.4, 11.4), (11.2, 12.8), (9.6, 10.2), (11, 7), (9.2, 4.6)]
    m.prism(lawn, 62.05, 62.35, STONE, LEAF)
    # Low plant screens and shafts.
    for x0, y0, x1, y1, z, h in ((4.6, -10, 13.6, -8.4, GARDEN, 1.4), (14, -8, 15.8, -1.4, GARDEN, 1.4),
                                 (7, -5.4, 8.4, 5.4, GARDEN, 1.0), (21.6, -8, 27.4, -6, NORTH, 1.1),
                                 (-3.4, -8.4, 1.6, -6.4, MID, .9)):
        block(m, x0, y0, x1, y1, z, z + h, "c9c7c1", "aaa9a4")
    for i in range(4):
        x = -12.4 + i * 2
        block(m, x, -13, x + 1.2, -7, SOUTH, 70.1, "a9aaa8")
    if m.detail:
        for k in range(6):
            block(m, 21.9 + k * .95, -7.9, 22.3 + k * .95, -6.1, 59.5, 59.62, "7f8180")
        for x, y, z in ((-28, 4, SOUTH), (-24, -3, SOUTH), (-20.6, 9, SOUTH), (24, 6, NORTH), (5, -14, GARDEN)):
            block(m, x, y, x + 1.8, y + 1.4, z, z + .45, "bdbbb5")
        # Thin copings.
        for x0, y0, x1, y1, z in ((-31.5, 14.7, -22, 15, SOUTH), (-31.5, -17, -31.2, 14.7, SOUTH), (-18.1, 1.4, -17.8, 16.3, SOUTH),
                                  (-17.8, 1.1, -4.4, 1.4, SOUTH), (-4.4, 1.1, 3.2, 1.4, MID), (28.5, -13.4, 28.8, 13.6, NORTH)):
            block(m, x0, y0, x1, y1, z, z + .35, SLAB)
    for side, at, u0, u1, z in (("N", 20.8, -4.7, 17, GARDEN), ("W", 17, 9.5, 20.8, GARDEN), ("N", 28.8, -13.4, 13.6, NORTH)):
        face(m, side, out(side, at, -.1), u0, u1, z, z + 1, RAIL)


def build(m):
    base(m)
    podium(m)
    hotel(m)
    deck(m)
    residences(m)
    roofs(m)
    for y in (-8, 1, 10):
        m.light(26.5, y, 6.4, 7.5, "ffc27a")
    for x in (24, 6, -20):
        m.light(x, -18, 4, 6, "ffcb8c")
