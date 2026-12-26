"""Avila Adobe, 1818, on Olvera Street in Los Angeles.

A long white adobe with a flat main roof, a raised timber porch on the street
and a deep shed roof over the courtyard side. Olvera Street is on the negative
Y side, so +X runs southwest along the facade. The roof follows the 2023
federal lidar. Heights are above the brick paving at the front steps.
"""
from art import glass, leaf, shingle, warm, washed, window

PLACE = dict(
    name="Avila Adobe",
    at=[-118.23791626, 34.0572889],
    angle=-127.5,
    group="attraction",
    view=[1.7, -1, 2.2, 20.5, 67, 114],
    detail=60,
    replace=[[[-10.0, -6.05], [13.5, -6.05], [13.5, 9.95], [-10.0, 9.95]]],
    lot=dict(ground=[-10.6, -8.1, 14.1, 10.6], surface="plaza"),
)

ADOBE = "e9e3d6"
PLINTH = "b9ac9a"
FLAT = "d8d2c5"                   # pale coated main roof
SHAKE = shingle("76665a")         # weathered shingles on both porches
FASCIA = "4a3d35"
TIMBER = "78695f"                 # gray-brown porch paint
BOARDS = "695b52"
DECK = "8a7c70"
DARK = "3a2d27"                   # doors, shutters and frames
PANE = glass("35424a")
ROOM = window("35424a")
ROCK = "938a7d"

WEST, EAST = -10.0, 13.5          # ends along the street
EAVE0, EAVE1 = -10.15, 13.65
FRONT, REAR = -3.75, 7.5          # under the roof break, and by eye
PORCH, BACK = -6.05, 9.95         # outer edges of the two decks
FLOOR = 1.23                      # street porch
GALLERY = .95                     # courtyard side
ROOF = [(-6.35, 4.28), (-3.65, 5.30), (2.1, 5.16), (10.15, 3.24)]
THICK = .16
STEPS = 9.0
STAIR = 1.9
BAY = 2.905
POSTS = [-9.87 + BAY * i for i in range(9)]
CENTERS = [-8.42 + BAY * i for i in range(8)]

# One opening per porch bay, and whether it is lit after dark. The fifth bay
# on the street is plain wall.
STREET = [("window", False), ("door", False), ("window", True), ("door", False),
          None, ("window", False), ("door", False), ("window", True)]
COURT = [("window", False), ("door", False), ("window", True), ("window", False),
         ("door", False), ("window", True), ("door", False), ("window", False)]


def roof_z(y):
    for (a, p), (b, q) in zip(ROOF, ROOF[1:]):
        if a <= y <= b:
            return p + (q - p) * (y - a) / (b - a)
    raise ValueError(y)


def section(m, points, x0, x1, tints, end):
    """Extrude a convex Y-Z outline, listed counterclockwise seen from +X."""
    for (p, q), tint in zip(zip(points, points[1:] + points[:1]), tints):
        if tint:
            m.quad((x1, *p), (x0, *p), (x0, *q), (x1, *q), tint)
    for i in range(1, len(points) - 1):
        a, b, c = points[0], points[i], points[i + 1]
        m.tri((x1, *a), (x1, *b), (x1, *c), end)
        m.tri((x0, *a), (x0, *c), (x0, *b), end)


def opening(m, w, s, floor, kind, lit, shutters):
    if kind == "door":
        z, width, h = floor, 1.15, 2.3 if shutters else 2.1
        w.panel(s, z, width + .28, h + .14, DARK, .03)
        if m.detail:
            w.box(s, z + h, width + .34, .1, .15, FASCIA, .05)
            for side in (-1, 1):
                for low, high in ((.18, .95), (1.1, 2.1)):
                    w.panel(s + side * width * .25, z + low, width * .36, high - low,
                            "4c3c34", .05)
            w.panel(s, z + .05, .035, h - .05, "231b18", .055)
        return
    z, width, h = floor + .8, 1.0, 1.5 if shutters else 1.25
    w.panel(s, z - .1, width + .24, h + .22, DARK, .03)
    w.panel(s, z, width, h, ROOM if lit else PANE, .05)
    if shutters:
        for side in (-1, 1):
            if m.detail:
                w.box(s + side * (width / 2 + .36), z - .08, .5, .07, h + .18, DARK, .05)
            else:
                w.panel(s + side * (width / 2 + .36), z - .08, .5, h + .18, DARK, .05)
    if m.detail:
        w.box(s, z - .16, width + .3, .16, .08, FASCIA, .07)
        if shutters:                                      # vertical window bars
            for i in range(1, 6):
                w.panel(s - width / 2 + width * i / 6, z, .025, h, "2a2220", .09)
            w.panel(s, z + h * .5, width, .035, "2a2220", .094)
        else:                                             # six over six sash
            for i in (1, 2):
                w.panel(s - width / 2 + width * i / 3, z, .035, h, "ddd6c8", .07)
            for i in (1, 2, 3):
                w.panel(s, z + h * i / 4 - .02, width, .04, "ddd6c8", .074)


def shell(m):
    walls = [(FRONT, 0), (REAR, 0), (REAR, roof_z(REAR) - THICK), (2.1, 5.16 - THICK),
             (-3.65, 5.30 - THICK), (FRONT, roof_z(FRONT) - THICK)]
    section(m, walls, WEST, EAST, [None, ADOBE, None, None, None, ADOBE], ADOBE)
    # One continuous roof slab, pale on the flat and shingled on both sheds.
    top = [(y, z) for y, z in ROOF]
    low = [(y, z - THICK) for y, z in ROOF]
    for i, tint in enumerate((SHAKE, FLAT, SHAKE)):
        a, b, c, d = top[i], top[i + 1], low[i + 1], low[i]
        m.quad((EAVE0, *a), (EAVE1, *a), (EAVE1, *b), (EAVE0, *b), tint)
        m.quad((EAVE1, *d), (EAVE0, *d), (EAVE0, *c), (EAVE1, *c), BOARDS)
        m.quad((EAVE1, *a), (EAVE1, *d), (EAVE1, *c), (EAVE1, *b), FASCIA)
        m.quad((EAVE0, *d), (EAVE0, *a), (EAVE0, *b), (EAVE0, *c), FASCIA)
    m.quad((EAVE0, *low[0]), (EAVE1, *low[0]), (EAVE1, *top[0]), (EAVE0, *top[0]), FASCIA)
    m.quad((EAVE1, *low[-1]), (EAVE0, *low[-1]), (EAVE0, *top[-1]), (EAVE1, *top[-1]), FASCIA)
    # Small roof vent that shows in the lidar and from overhead.
    m.box(4.8, 6.6, roof_z(6.6) - .1, .38, .38, .5, "4d4a48")


def porch(m, y, edge, floor, deck, skirt):
    """Deck between the wall and its outer edge, with posts up to the eave."""
    mid, depth = (y + edge) / 2, abs(edge - y)
    x, width = (WEST + EAST) / 2, EAST - WEST
    side = 1 if edge > y else -1
    m.box(x, mid, 0, width, depth, floor - .1, skirt, top=False, bottom=False)
    m.box(x, mid + side * .04, floor - .1, width + .08, depth + .08, .1, deck, bottom=False)
    line = edge - side * .12
    beam = roof_z(line) - THICK - .16
    m.box(x, line, beam, width, .12, .16, TIMBER)
    for p in POSTS:
        m.box(p, line, floor, .13, .13, beam - floor, TIMBER, top=False, bottom=False)
    return line, beam


def front(m):
    line, beam = porch(m, FRONT, PORCH, FLOOR, DECK, BOARDS)
    for a, b in zip(POSTS, POSTS[1:]):
        if a < STEPS < b:
            continue
        m.box((a + b) / 2, line, FLOOR + .86, b - a - .13, .07, .15, TIMBER)
        if m.detail:
            for p, k in ((a + .06, 1), (b - .06, -1)):      # knee braces below the rail
                m.beam((p, line, FLOOR + .55), (p + k * .32, line, FLOOR + .87), .035, TIMBER, 4)
    for x in (POSTS[0], POSTS[-1]):                        # rails across the porch ends
        m.box(x, (line + FRONT) / 2, FLOOR + .86, .07, FRONT - line - .13, .15, TIMBER)
    if m.detail:
        for p in POSTS:                                    # framing over the board skirt
            m.box(p, PORCH - .03, 0, .16, .06, FLOOR - .1, TIMBER, top=False, bottom=False)
        for z in (.38, .75):
            for a, b in ((WEST, STEPS - STAIR / 2), (STEPS + STAIR / 2, EAST)):
                m.box((a + b) / 2, PORCH - .008, z, b - a, .016, .025, FASCIA, bottom=False)
        for i in range(24):                                # rafter tails
            x = EAVE0 + .35 + i * (EAVE1 - EAVE0 - .7) / 23
            a, b = -6.28, FRONT
            m.beam((x, a, roof_z(a) - THICK - .05), (x, b, roof_z(b) - THICK - .05), .05, BOARDS, 4)
    # Timber stair up to the main door.
    n = 6
    for i in range(n):
        h = FLOOR * (n - i) / (n + 1)
        m.box(STEPS, PORCH - .3 * (i + .5), 0, STAIR, .3, h, DECK, bottom=False)
    foot = PORCH - .3 * n + .08
    for x in (STEPS - STAIR / 2 - .02, STEPS + STAIR / 2 + .02):
        m.box(x, foot, 0, .11, .11, 1.12, TIMBER, bottom=False)
        m.beam((x, foot, 1.1), (x, line, FLOOR + .93), .055, TIMBER, 4)
        if m.detail:
            m.beam((x, foot, .28), (x, PORCH, FLOOR - .06), .06, TIMBER, 4)
    w = m.wall((WEST, FRONT), (EAST, FRONT))
    for x, bay in zip(CENTERS, STREET):
        if bay:
            opening(m, w, x - WEST, FLOOR, *bay, True)
    # Hanging porch lamp by the stair and one farther along.
    for x in (POSTS[6], POSTS[2]):
        m.box(x, line + .12, beam - .2, .14, .14, .18, warm("ead9b4"))
        m.light(x, line + .3, 1.6, 2.4)


def court(m):
    line, _ = porch(m, REAR, BACK, GALLERY, PLINTH, PLINTH)
    w = m.wall((EAST, REAR), (WEST, REAR))
    for x, bay in zip(CENTERS, COURT):
        opening(m, w, EAST - x, GALLERY, *bay, False)
    if m.detail:
        for i in range(24):
            x = EAVE0 + .35 + i * (EAVE1 - EAVE0 - .7) / 23
            m.beam((x, REAR, roof_z(REAR) - THICK - .05), (x, 10.08, roof_z(10.08) - THICK - .05),
                   .05, BOARDS, 4)
    m.light(1.6, line - .4, 1.3, 1.7)


def planting(m):
    """Low river rock bed between the porch and the paved street."""
    for a, b in ((WEST, STEPS - 1.25), (STEPS + 1.25, EAST)):
        m.box((a + b) / 2, -7.5, 0, b - a, .34, .42, ROCK, bottom=False)
        m.quad((a, -7.34, .3), (b, -7.34, .3), (b, PORCH - .06, .3), (a, PORCH - .06, .3), "65513f")
        if m.detail:
            n = round((b - a) / .42)
            for i in range(n):
                x = a + (i + .5) * (b - a) / n
                r = .19 + .035 * ((i * 7) % 4) / 3
                m.ellipsoid(x, -7.5, .4, r, .19, .12, ("a59b8c", "8b8378", "b0a594")[i % 3],
                            n=6, rows=3, angle=.4 * (i % 3))
    shrubs = [(-9.0, .5), (-7.4, .42), (-1.9, .48), (.4, .4), (2.6, .52), (4.6, .42), (12.6, .4)]
    for i, (x, r) in enumerate(shrubs):
        tint = leaf(("5f7a48", "6f8750", "567045")[i % 3])
        m.ellipsoid(x, -6.75, .3 + r * .7, r * 1.25, r * .8, r, tint,
                    n=7 if m.detail else 5, rows=4 if m.detail else 3)
    m.tree(-6.95, -6.9, .3, 7.4, "")                     # the old pepper tree
    m.tree(6.4, -6.9, .3, 4.3, "")                       # loquat beside the stair


def build(m):
    shell(m)
    front(m)
    court(m)
    planting(m)
