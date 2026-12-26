"""The Warwick, a U-shaped 1920s hotel at 17th and Locust Streets, Philadelphia.

X runs along Locust Street and Y along 17th Street. Z = 0 is the sidewalk.
"""
from math import cos, pi, sin
from art import ashlar, brick, clear_glass, edges, glass, metal, warm, window

WEST, SLOT, SPINE, EAST = -25.6, 5.2, 7.4, 36.3
SOUTH, NORTH = -18.55, 35.4
COURT_S, COURT_N, HALL = -2.9, 19.6, 33.9
MID = (COURT_S + COURT_N) / 2
JOIN, REAR = 2.0, -.7          # west wing meets the main block; its back wall
CORNER, SHOULDER = 32.4, 61.2  # upper setback at the 17th Street corners
S_IN, N_IN = -15.0, 27.0
TOP, WTOP = 66.05, 69.0

PLACE = dict(name="The Warwick Hotel Rittenhouse Square", at=[-75.1698, 39.9491], angle=-9.4,
             group="attraction", view=[8, 3, 30, 18.05, 60, -52], detail=90,
             replace=[[(WEST, SOUTH), (EAST, SOUTH), (EAST, NORTH), (SPINE, NORTH),
                       (SPINE, 3.2), (WEST + 1.6, 3.2), (WEST + 1.6, REAR), (WEST, REAR)]],
             lot=dict(surface="plaza",
                      ground=[(WEST - .3, SOUTH - 1), (38.1, SOUTH - 1), (38.1, NORTH + 1),
                              (SPINE - .8, NORTH + 1), (SPINE - .8, 4), (WEST - .3, 4)]))

BRICK, DARK = brick("a58c72"), brick("7f6857")
STONE, TRIM, SHADE = ashlar("ebe5d8"), "f4efe4", "cfc7b8"
CLAY = ashlar("c79f78")
ROOF, PALE, DECK = "a7a49e", "c9c6bf", "8d8b88"
FRAME, STEEL = "d9d4ca", "a3a6a6"
PANE, NIGHT = glass("4b5964"), glass("333c45")
LAMPS = [window("a98c62"), window("b59a72"), window("9c7f58")]
LOBBY = window("7d6648")
FLOOR0, PITCH = 11.3, 3.1
WIDE, SLIM = 1.4, .88


def shift(path, d, loop=True):
    """Offset a right-angled path to its right by d."""
    n, out = len(path), []
    for i, (x, y) in enumerate(path):
        dx = dy = 0
        sides = []
        if loop or i:
            sides.append((path[i - 1], (x, y)))
        if loop or i < n - 1:
            sides.append(((x, y), path[(i + 1) % n]))
        for (ax, ay), (bx, by) in sides:
            if abs(bx - ax) > abs(by - ay):
                dy = -d if bx > ax else d
            else:
                dx = d if by > ay else -d
        out.append((x + dx, y + dy))
    return out


def crown(m, ring, z, top, roof, tint, deck=ROOF):
    """Walls that end in a parapet around a sunken roof."""
    m.sides(ring, z, ring, top, tint)
    if not m.detail:
        m.cap(ring, top, deck)
        return
    inner = shift(ring, -.35)
    for (a, b), (c, d) in zip(edges(ring), edges(inner)):
        m.quad((*a, top), (*b, top), (*d, top), (*c, top), CLAY)
        m.quad((*d, roof), (*c, roof), (*c, top), (*d, top), SHADE)
    m.cap(inner, roof, deck)


def course(m, path, z, h, out, tint, loop=False, under=False):
    """A projecting masonry course along a facade."""
    rim = shift(path, out, loop)
    last = len(path) if loop else len(path) - 1
    for i in range(last):
        j = (i + 1) % len(path)
        a, b, c, d = path[i], path[j], rim[i], rim[j]
        m.quad((*c, z), (*d, z), (*d, z + h), (*c, z + h), tint)
        m.quad((*c, z + h), (*d, z + h), (*b, z + h), (*a, z + h), tint)
        if under and m.detail:
            m.quad((*a, z), (*b, z), (*d, z), (*c, z), SHADE)
    if not loop:
        for a, c, turn in ((path[0], rim[0], 1), (path[-1], rim[-1], -1)):
            p = [(*a, z), (*c, z), (*c, z + h), (*a, z + h)]
            m.quad(*p[::turn], tint)


def lamp(face, column, row):
    k = (face * 73 + column * 37 + row * 101 + column * row * 17 + (row * row) * 7) % 97
    return LAMPS[k % 3] if k < 15 else None


def bays(m, w, face, columns, rows, dressed=False, out=.05):
    for c, (s, width) in enumerate(columns):
        for r in rows:
            z, h = FLOOR0 + r * PITCH, 1.65
            if m.detail:
                m_out = .3 if dressed and r == 0 else out
                w.panel(s, z - .1, width + .2, h + .2, FRAME, m_out)
                w.panel(s, z, width, h, lamp(face, c, r) or PANE, m_out + .03)
                w.panel(s, z + h / 2 - .04, width, .08, FRAME, m_out + .06)
            else:
                w.panel(s, z, width, h, lamp(face, c, r) or PANE, .3 if dressed and r == 0 else .07)
        if dressed and m.detail:
            w.box(s, 12.0, width + .7, .5, 1.15, TRIM)
            w.panel(s, FLOOR0, width, 1.65, lamp(face, c, 0) or PANE, .29)
            if width == WIDE:
                w.box(s, 13.15, width + 1.0, .8, .22, TRIM)
                w.box(s, 13.37, width + .3, .6, .2, TRIM)


def street_bays(m, w, face, spots):
    """Two tall storeys of windows in the pale stone base."""
    for i, s in enumerate(spots):
        for k, (z, h) in enumerate(((1.5, 2.7), (5.7, 2.5))):
            on = (i * 5 + k * 3 + face) % 7 < 2
            w.panel(s, z - .15, 2.0, h + .3, TRIM, .29)
            w.panel(s, z, 1.6, h, LAMPS[i % 3] if on else NIGHT, .33)
            if m.detail:
                w.panel(s, z + h * .55, 1.6, .08, FRAME, .36)
                w.panel(s, z, .07, h, FRAME, .36)
        if m.detail:
            w.box(s, 5.35, 2.1, .8, .16, TRIM, .3)
            w.box(s, 5.51, 1.9, .06, .7, metal("35383a"), .6)
            # A dark canvas awning over the ground-floor opening.
            a, b = s - .95, s + .95
            m.quad(w.pt(a, 3.3, 1.15), w.pt(b, 3.3, 1.15), w.pt(b, 4.3, .35), w.pt(a, 4.3, .35), "3c3f45")


def lobby(m):
    """The low arcaded front between the two 17th Street wings."""
    w = m.wall((HALL, COURT_S), (HALL, COURT_N))
    half = w.length / 2
    m.quad(w.pt(0, 0), w.pt(w.length, 0), w.pt(w.length, 10.9), w.pt(0, 10.9), STONE)
    m.quad((21, COURT_S, 8.8), (HALL, COURT_S, 8.8), (HALL, COURT_N, 8.8), (21, COURT_N, 8.8), DECK)
    m.box(HALL - .2, MID, 8.8, .4, 22.5, 2.1, STONE, bottom=False)
    m.box(27.4, MID, 8.8, 7, 11, 1.9, ROOF, bottom=False)
    if m.detail:
        for x, y in ((25.6, 5), (25.6, 9.6), (29.2, 6.2), (29.2, 11.4)):
            m.box(x, y, 10.7, 2, 2.6, .7, STEEL, bottom=False)
    w.box(half, 9.55, w.length, .9, .32, TRIM)
    w.panel(half, 8.55, w.length - .6, .85, SHADE, .08)
    n = 12 if m.detail else 6
    for i in range(5):
        s = half + (i - 2) * 4.55
        if i == 2:
            w.arch(s, 4.7, 3.5, 2.75, TRIM, .10, n)
            w.arch(s, 4.7, 3.0, 2.45, LOBBY, .14, n)
        else:
            w.arch(s, .8, 3.5, 6.65, TRIM, .10, n)
            w.arch(s, .8, 3.0, 6.35, LOBBY, .14, n)
        if not m.detail:
            continue
        low = 4.7 if i == 2 else .8
        for x in (-.72, .72):
            w.panel(s + x, low, .14, 5.65 - low, "4a4038", .18)
        for z in ((5.65,) if i == 2 else (2.4, 4.0, 5.65)):
            w.panel(s, z, 3.0, .13, "4a4038", .185)
        for a in (pi / 4, pi / 2, 3 * pi / 4):
            m.beam(w.pt(s + .72 * cos(a), 5.7 + .72 * sin(a), .19), w.pt(s + 1.45 * cos(a), 5.7 + 1.45 * sin(a), .19), .05, "4a4038", 4)
        w.box(s, 7.25, .42, .5, .62, TRIM)
    for i in range(4):
        s = half + (i - 1.5) * 4.55
        if m.detail:
            for x in (-.3, .3):
                m.column(*w.xy(s + x, .3), .8, .2, 4.4, TRIM, 8, cap=False)
            w.box(s, 5.2, 1.15, .9, .5, TRIM)
            c = [w.pt(s + .42 * cos(2 * pi * k / 10), 7.9 + .42 * sin(2 * pi * k / 10), .13) for k in range(10)]
            for a, b in edges(c):
                m.tri(w.pt(s, 7.9, .13), a, b, SHADE)
        else:
            w.panel(s, .8, .9, 4.9, TRIM, .12)
    # Raised entrance terrace, porch, steps and a blank canopy.
    for a, b in ((COURT_S + .3, MID - 2.7), (MID + 2.7, COURT_N - .3)):
        m.box(35.1, (a + b) / 2, 0, 2.4, b - a, .75, STONE, top=SHADE, bottom=False)
        if m.detail:
            m.quad((36.25, a, .75), (36.25, b, .75), (36.25, b, 1.7), (36.25, a, 1.7), clear_glass("a9cfd2"))
            for k in range(4):
                y = a + (b - a) * (k + .5) / 4
                m.box(35.7, y, .75, .5, .5, .8, "c5d2d2", bottom=False)
                m.ellipsoid(35.7, y, 1.85, .4, .4, .4, "49683f", 6, 4)
    for k in range(3 if m.detail else 1):
        m.box(35.3 + .35 * (2 - k) / 2 + .1, MID, .22 * k, 2.6 + .35 * (2 - k), 5.3, .22, SHADE, bottom=False)
    m.box(34.5, MID, .66, 1.2, 5.6, 3.4, STONE, bottom=False)
    d = m.wall((35.1, MID - 2.8), (35.1, MID + 2.8))
    d.panel(2.8, .7, 3.7, 2.7, LOBBY, .04)
    if m.detail:
        for x in (-1.85, -.65, .65, 1.85):
            d.panel(2.8 + x, .7, .1, 2.7, "3d4245", .07)
    m.box(35.7, MID, 4.06, 3.6, 8.4, .62, STEEL)
    m.light(36.4, MID, 3.6, 8, "ffc987")
    for y in (COURT_S + 2, COURT_N - 2):
        m.light(35.6, y, 1.4, 7, "ffd3a0")
    # Paired flags on raking poles. Plain cloth, without seals.
    for side in (-1, 1):
        y = MID + side * 5
        foot, tip = (34.2, y, 10.3), (38, y, 14.6)
        m.beam(foot, tip, .07, "d8d4c8", 5 if m.detail else 3)
        top, low = (37.8, y, 14.3), (36.2, y, 12.5)
        rows = 7 if side < 0 else 1
        for k in range(rows):
            def at(t, hang):
                x, z = top[0] + (low[0] - top[0]) * t, top[2] + (low[2] - top[2]) * t
                return (x - .15 * hang, y + side * .12 * hang, z - hang)
            a, b = k / rows, (k + 1) / rows
            tint = "2f4a78" if side > 0 else ("b5423f" if k % 2 == 0 else "efece4")
            p = [at(a, 0), at(a, 2.7), at(b, 2.7), at(b, 0)]
            m.quad(*p, tint)
            m.quad(*p[::-1], tint)
        if side < 0:
            for o in (-.03, .03):
                p = [(37.8, y + o, 14.3), (37.65, y + o - .1, 12.9), (36.85, y + o - .1, 12), (37, y + o, 13.4)]
                m.quad(*(p if o < 0 else p[::-1]), "2f4a78")


def rooftop(m):
    """Penthouses and machinery, in the levels seen by the survey."""
    def house(x0, y0, x1, y1, z, top, tint=BRICK, deck=PALE):
        ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
        crown(m, ring, z, top, top - .8, tint, deck)
    house(SPINE, -3.4, 14.2, 16, 65, 73.2)
    ring = [(14.2, -.6), (21.5, -.6), (21.5, 21.2), (11.3, 21.2), (11.3, 16), (14.2, 16)]
    crown(m, ring, 65, 69.4, 69, BRICK, PALE)
    house(-10, -12.5, SLOT, REAR, 65, 73.0)
    house(WEST, -13.5, -22, -6.7, 66, 72.4)
    m.box(20.2, 28.4, 65, 12.2, 2.8, 3.7, STEEL, bottom=False)
    m.box(18.1, 24.6, 65, 2.4, 4.8, 3.2, "b9bcba", bottom=False)
    m.box(21, -11.2, 65, 8, 4.4, 4.3, STEEL, bottom=False)
    m.box(-1.1, -16.1, 67, 5.6, 3.8, 2.6, PALE, bottom=False)
    if m.detail:
        m.column(23, -11.2, 69.3, 1.3, .35, "596066", 12)
        m.column(19.2, -11.2, 69.3, 1.3, .35, "596066", 12)
        for i in range(4):
            m.column(15.6 + 3 * i, 28.4, 68.7, .8, .3, "596066", 8)
        for x, y in ((-18, -9), (-15, -14.6), (-13.6, -5), (12, -15.6), (27.5, -15.8), (29.6, -8), (10.4, 32), (24.5, 32.4), (29.4, 23.4)):
            m.box(x, y, 65 if x > JOIN else 67.7, 1.5, 1.2, 1.3, "b4b6b3", bottom=False)


def build(m):
    front = [(JOIN, SOUTH), (EAST, SOUTH), (EAST, COURT_S), (21.5, COURT_S), (21.5, .05), (22.1, .05),
             (22.1, 16.65), (21.5, 16.65), (21.5, COURT_N), (EAST, COURT_N), (EAST, NORTH),
             (SPINE, NORTH), (SPINE, -5), (SLOT, -5), (SLOT, REAR), (JOIN, REAR)]
    upper = ([(JOIN, SOUTH), (CORNER, SOUTH), (CORNER, S_IN), (EAST, S_IN)] + front[2:10]
             + [(EAST, N_IN), (CORNER, N_IN), (CORNER, NORTH)] + front[11:])
    m.sides(front, 0, front, SHOULDER, BRICK)
    crown(m, upper, SHOULDER, TOP, 65, BRICK)
    west = [(WEST, SOUTH), (JOIN, SOUTH), (JOIN, REAR), (WEST, REAR)]
    crown(m, west, 0, WTOP, 67.7, BRICK)
    for y0, y1 in ((SOUTH, S_IN), (N_IN, NORTH)):
        m.quad((CORNER, y0, SHOULDER), (EAST, y0, SHOULDER), (EAST, y1, SHOULDER), (CORNER, y1, SHOULDER), PALE)
        street = y0 if y0 == SOUTH else y1
        side = 1 if street == SOUTH else -1
        m.box((CORNER + EAST) / 2, street + side * .18, SHOULDER, EAST - CORNER, .36, 1.2, CLAY, bottom=False)
        m.box(EAST - .18, (y0 + y1) / 2, SHOULDER, .36, y1 - y0, 1.2, CLAY, bottom=False)

    # Tan terracotta at the skyline and corner shoulders.
    course(m, upper[:-4], 63.6, .3, .3, CLAY, under=True)
    course(m, upper[:-4], 63.9, TOP - 63.95, .12, CLAY)
    course(m, [(WEST, SOUTH), (JOIN, SOUTH)], 66.5, WTOP - 66.55, .14, CLAY)
    for path in ([(CORNER, SOUTH), (EAST, SOUTH), (EAST, S_IN)], [(EAST, N_IN), (EAST, NORTH), (CORNER, NORTH)]):
        course(m, path, 60.1, 2.25, .14, CLAY)

    # Pale base, cornice and attic on both public corners.
    south = [(WEST, SOUTH), (EAST, SOUTH), (EAST, COURT_S), (HALL, COURT_S)]
    north = [(HALL, COURT_N), (EAST, COURT_N), (EAST, NORTH), (SPINE, NORTH)]
    for path in (south, north):
        course(m, path, 0, 1.1, .4, SHADE)
        course(m, path, 1.1, 8.9, .24, STONE)
        course(m, path, 10, .5, .75, TRIM, under=True)
        course(m, path, 10.5, 1.5, .2, STONE)
        if m.detail:
            for z in (2.4, 3.8, 5.2, 6.6, 8.0):
                course(m, path, z, .06, .255, SHADE)

    faces = [
        ((JOIN, SOUTH), (EAST, SOUTH), 1, [(34.3 - s, w) for s, w in (
            (2.3, WIDE), (5.6, SLIM), (7.1, SLIM), (10.4, WIDE), (14, WIDE), (17.2, SLIM), (18.7, SLIM),
            (22, WIDE), (25.6, WIDE), (28.8, SLIM), (30.3, SLIM), (32.9, WIDE))], range(17), True),
        ((WEST, SOUTH), (JOIN, SOUTH), 2, [(2.4, WIDE), (5.8, SLIM), (7.3, SLIM), (10.6, WIDE), (13.8, WIDE),
            (17, WIDE), (20.3, SLIM), (21.8, SLIM), (25.1, WIDE)], range(18), True),
        ((EAST, SOUTH), (EAST, COURT_S), 3, [(2.5, WIDE), (7.05, SLIM), (8.6, SLIM), (13.1, WIDE)], range(17), True),
        ((EAST, COURT_N), (EAST, NORTH), 4, [(2.6, WIDE), (7.1, SLIM), (8.65, SLIM), (13.2, WIDE)], range(17), True),
        ((EAST, COURT_S), (21.5, COURT_S), 5, [(2.3, WIDE), (5.6, SLIM), (7.4, SLIM), (10.3, SLIM), (12.9, SLIM)], range(17), False),
        ((21.5, COURT_N), (EAST, COURT_N), 6, [(1.9, SLIM), (4.5, SLIM), (7.4, SLIM), (9.2, SLIM), (12.5, WIDE)], range(17), False),
        ((22.1, .05), (22.1, 16.65), 7, [(8.3 + s, w) for s, w in ((-7.1, WIDE), (-4.1, SLIM), (-1.25, SLIM), (0, SLIM),
            (1.25, SLIM), (4.1, SLIM), (7.1, WIDE))], range(17), False),
        ((21.5, COURT_S), (21.5, .05), 8, [(1.5, WIDE)], range(17), False),
        ((21.5, 16.65), (21.5, COURT_N), 9, [(1.45, WIDE)], range(17), False),
        ((EAST, NORTH), (SPINE, NORTH), 10, [(2.3, WIDE), (5.5, SLIM), (7, SLIM), (10.3, WIDE), (14.4, WIDE), (18.6, WIDE),
            (21.9, SLIM), (23.4, SLIM), (26.6, WIDE)], range(17), True),
        ((SPINE, NORTH), (SPINE, -5), 11, [(2.4 + 3.55 * i, SLIM if i % 3 == 1 else WIDE) for i in range(11)], range(1, 17), False),
        ((SLOT, REAR), (WEST, REAR), 12, [(2.6 + 3.2 * i, SLIM if i % 3 == 1 else WIDE) for i in range(9)], range(1, 17), False),
        ((WEST, REAR), (WEST, SOUTH), 13, [(2.4, WIDE), (6.8, SLIM), (11, SLIM), (15.4, WIDE)], range(9, 17), False),
    ]
    for a, b, face, columns, rows, dressed in faces:
        w = m.wall(a, b)
        for c in columns:
            x, y = w.xy(c[0])
            low = x > CORNER and (y < S_IN or y > N_IN)
            bays(m, w, face * 11 + int(c[0] * 3), [c], rows[:-1] if low else rows, dressed)
    # Darker brick strips mark the ends of each wing.
    for a, b in ((faces[0][0], faces[0][1]), faces[2][:2], faces[3][:2], faces[9][:2], faces[4][:2], faces[5][:2]):
        w = m.wall(a, b)
        for s in (.45, w.length - .45):
            if a == (JOIN, SOUTH) and s < 1:
                continue    # the street wall runs on into the west wing
            w.panel(s, 12.05, .8, 48, DARK, .03)
    if m.detail:
        # Small balconies and cartouches below the crown.
        for a, b, spots in ((faces[2][0], faces[2][1], (2.5, 13.1)), (faces[3][0], faces[3][1], (2.6, 13.2)),
                            (faces[0][0], faces[0][1], (31.9, 23.9, 12.3))):
            w = m.wall(a, b)
            for s in spots:
                w.box(s, 57.0, 2.1, 1.0, .75, CLAY, .2)
                # The corner bays stop a floor lower than the rest.
                x, y = w.xy(s)
                low = x > CORNER and (y < S_IN or y > N_IN)
                w.box(s, 60.5 if low else 64.2, 1.3, .5, 1.4, CLAY, .2)

    street_bays(m, m.wall(south[0], south[1]), 0, [3.2 + 5.05 * i for i in range(12)])
    street_bays(m, m.wall(south[1], south[2]), 3, [2.7, 7.8, 12.9])
    street_bays(m, m.wall(north[1], north[2]), 5, [2.8, 7.9, 13.0])
    street_bays(m, m.wall(north[2], north[3]), 8, [2.8, 8.6, 14.4, 20.2, 26])
    lobby(m)
    # Low service range behind the west wing and in the light slot.
    m.box((WEST + 1.6 + SLOT) / 2, 1.25, 0, SLOT - WEST - 1.6, 3.9, 11.4, BRICK, top=DECK, bottom=False)
    m.box((SLOT + SPINE) / 2, -.9, 0, SPINE - SLOT, 8.2, 6.6, BRICK, top=DECK, bottom=False)
    rooftop(m)
