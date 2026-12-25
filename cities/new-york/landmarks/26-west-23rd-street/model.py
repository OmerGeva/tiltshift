"""26 West 23rd Street, a white terra-cotta loft front in the Ladies' Mile."""
from art import ashlar, brick, glass, metal, warm, window

PLACE = dict(name="26 West 23rd Street", at=[-73.990854098, 40.741785232],
             angle=-29.06, group="building", view=[0, 7, 13, 19.65, 49, -143],
             anchor=[0, 0, 27], detail=52, replace=[[0, 0, 5, 20]])

WIDTH, DEPTH, ROOF = 8.01, 27.95, 23.7
FRONT = DEPTH / 2
SKIN = .24                       # terra-cotta piers and spandrels stand proud
TILE = ashlar("f7f2e7")
CREAM = ashlar("dfd2b8")
TRIM = "d8d1c2"
BRICK = brick("8c6656")
FRAME = metal("2b2d31")
GLASS = ("4d626e", "586f7b", "455964")
# Sill and head of the five loft floors, above a double-height shop.
FLOORS = ((7.05, 8.95), (9.65, 11.55), (12.4, 14.65), (15.45, 17.65), (18.4, 20.6))
# Pane edges across each opening, from the east. Narrow panes pivot.
PANES = (0, .15, .38, .52, .65, .87, 1)
LIT = {(0, 1), (0, 2), (1, 0), (1, 1), (2, 3), (3, 4), (4, 1)}
PIER = .72


def loft(m, wall, floor, low, high):
    left, span = PIER, WIDTH - 2 * PIER
    wall.panel(WIDTH / 2, low, span, high - low, FRAME, .03)
    # Upper sashes have a transom and a low light. The third floor is plain.
    cuts = (low, high) if floor == 1 else (low, low + .46, high) if floor == 0 \
        else (low, low + .46, high - .42, high)
    if not m.detail:
        wall.panel(WIDTH / 2, low + .07, span - .12, high - low - .14,
                   glass(GLASS[floor % 3]), .06)
    for i, (a, b) in enumerate(zip(PANES, PANES[1:])):
        lit = (floor, i) in LIT
        s, w = left + span * (a + b) / 2, span * (b - a)
        paint = (warm("a99a7c") if i % 2 else window("9b9784")) if lit \
            else glass(GLASS[(floor + i * 2) % 3])
        if not m.detail:
            if lit:
                wall.panel(s, low + .07, w - .11, high - low - .14, paint, .1)
            continue
        for z, top in zip(cuts, cuts[1:]):
            narrow = i in (0, 2, 3, 5) and top - z > 1 and floor != 1
            gap = .19 if narrow else .1
            wall.panel(s, z + gap / 2, w - gap, top - z - gap, paint, .08)


def shop(m, wall):
    left, span = .62, WIDTH - 1.24
    wall.panel(WIDTH / 2, .0, span, 5.75, FRAME, .03)
    bays = ((0, .24), (.24, .74), (.74, 1))
    for i, (a, b) in enumerate(bays):
        s, w = left + span * (a + b) / 2, span * (b - a)
        wall.panel(s, 3.82, w - .24, 1.8, glass("50626b") if i != 1 else warm("a39a86"), .08)
        if i == 1:
            wall.panel(s, .5, w - .2, 2.5, window("a7a798"), .08)
        else:
            wall.panel(s, .12, w - .34, 2.86, glass("44545c"), .08)
            if m.detail:
                wall.panel(s, .12, .08, 2.3, FRAME, .11)
                wall.panel(s, 2.42, w - .34, .09, FRAME, .11)
    # Unlettered sign band and shallow canopy.
    wall.box(WIDTH / 2, 3.08, span, .62, .6, metal("202226"), .31)


def parapet(m, wall):
    wall.box(WIDTH / 2, 20.6, WIDTH, SKIN + .16, 3.55, TILE, SKIN / 2 - .08)
    # Stepped battlements: tall ends, small teeth and a broad shield panel.
    blocks = [(.42, .84, .62), (4.005, 3.1, .78), (WIDTH - .42, .84, .62)]
    if m.detail:
        blocks += [(1.32, .3, .3), (1.98, .34, .3),
                   (WIDTH - 1.32, .3, .3), (WIDTH - 1.98, .34, .3)]
    for s, w, h in blocks:
        wall.box(s, 24.15, w, SKIN + .16, h, TILE, SKIN / 2 - .08)
        if m.detail:
            wall.box(s, 24.15 + h, w + .08, SKIN + .26, .09, TRIM, SKIN / 2 - .08)
    # A blank heraldic shield. The real monogram is left out.
    def shield(half, top, low, out, paint):
        pts = [(-half, top), (-half, low + half), (0, low), (half, low + half), (half, top)]
        p = [wall.pt(4.005 + s, z, out) for s, z in pts]
        for i in range(1, 4):
            m.tri(p[0], p[i], p[i + 1], paint)
    shield(.42, 23.62, 22.42, SKIN + .05, "8f8371")
    if m.detail:
        shield(.29, 23.5, 22.62, SKIN + .09, "b8aa92")
        wall.box(4.005, 23.62, 1.06, .2, .13, "8f8371", SKIN + .1)
        for s in (.78, WIDTH - .78):
            x, y = wall.xy(s, SKIN + .16)
            m.column(x, y, 22.55, .075, 2.35, metal("6d8fb5"), 6)
            m.column(x, y, 24.9, .15, .3, metal("6d8fb5"), 6, .03)
            m.column(x, y, 22.45, .13, .18, metal("6d8fb5"), 6)


def front(m):
    y = FRONT - SKIN
    wall = m.wall((WIDTH / 2, y), (-WIDTH / 2, y))
    mid, out = WIDTH / 2, SKIN / 2
    shop(m, wall)
    for floor, (low, high) in enumerate(FLOORS):
        loft(m, wall, floor, low, high)
    # Side piers run the full height. Spandrels fill between them.
    for s in (0, 1):
        at = PIER / 2 if s == 0 else WIDTH - PIER / 2
        wall.box(at, 6.75, PIER, SKIN, 13.85, TILE, out)
        at = .31 if s == 0 else WIDTH - .31
        wall.box(at, .55, .62, SKIN, 6.2, TILE, out)
        wall.box(at, 0, .62, SKIN + .04, .55, metal("292a2d"), out)
    wall.box(mid, 5.75, WIDTH - 1.24, SKIN, 1.0, TILE, out)
    wall.panel(mid, 5.93, WIDTH - 1.7, .6, CREAM, SKIN + .03)
    wall.box(mid, 6.7, WIDTH, .22, .16, TRIM, SKIN + .1)
    lows = [6.75] + [high for _, high in FLOORS]
    for i, (low, _) in enumerate(FLOORS):
        wall.box(mid, lows[i], WIDTH - 2 * PIER, SKIN, low - lows[i],
                 CREAM if i == 2 else TILE, out)
        if m.detail:
            wall.box(mid, low - .11, WIDTH - 2 * PIER + .2, .14, .11, TRIM, SKIN + .07)
    if m.detail:
        wall.box(mid, 18.02, WIDTH, .1, .1, "a39a8a", SKIN + .05)
    parapet(m, wall)


def rear(m):
    wall = m.wall((-WIDTH / 2, -FRONT), (WIDTH / 2, -FRONT))
    for floor in range(6):
        z = 1.2 if floor == 0 else FLOORS[floor - 1][0] + .1
        for bay in range(3):
            lit = (floor * 5 + bay * 3) % 11 == 4
            s = WIDTH * (bay + .5) / 3
            wall.panel(s, z, 1.35, 1.85, warm("a39a80") if lit else glass("536570"), .05)
            if m.detail:
                wall.box(s, z - .14, 1.6, .18, .14, "b5aa99", .09)
                wall.panel(s, z + .9, 1.35, .08, FRAME, .09)


def roof(m):
    deck = "aca59a"
    m.cap([(-WIDTH/2, -FRONT), (WIDTH/2, -FRONT),
           (WIDTH/2, FRONT - SKIN), (-WIDTH/2, FRONT - SKIN)], ROOF, deck)
    # Low side and rear walls, then the offset stair and lift bulkhead.
    for x in (-1, 1):
        m.box(x * (WIDTH / 2 - .13), -.2, ROOF, .26, DEPTH - .5, .42, BRICK, top="c9c0b1", bottom=False)
    m.box(0, -FRONT + .13, ROOF, WIDTH - .52, .26, .42, BRICK, top="c9c0b1", bottom=False)
    lo, hi = 25.9, 26.4
    x0, x1, y0, y1 = -.45, 3.7, -1.85, 5.65
    skin = brick("967a69")
    m.quad((x0, y0, ROOF), (x1, y0, ROOF), (x1, y0, hi), (x0, y0, lo), skin)
    m.quad((x1, y0, ROOF), (x1, y1, ROOF), (x1, y1, hi), (x1, y0, hi), skin)
    m.quad((x1, y1, ROOF), (x0, y1, ROOF), (x0, y1, lo), (x1, y1, hi), skin)
    m.quad((x0, y1, ROOF), (x0, y0, ROOF), (x0, y0, lo), (x0, y1, lo), skin)
    m.quad((x0, y0, lo), (x1, y0, hi), (x1, y1, hi), (x0, y1, lo), "8b8379")
    # Rear vent housing and a slender flue behind the bulkhead.
    m.box(-1.2, -12.1, ROOF, 1.7, 1.7, 1.75, "85878a", bottom=False)
    m.column(3.1, -2.4, ROOF, .16, 5.3, metal("b9bdbd"), 8 if m.detail else 5)
    if m.detail:
        m.box(-1.75, 3.6, ROOF, 1.15, 3, .38, metal("8d9494"), top=glass("6f8790"), bottom=False)
        m.box(-.2, -5.4, ROOF, 3.4, 2, .3, "87847e", bottom=False)
        m.box(.5, 5.7, ROOF + .05, .9, .1, 2, metal("5d5f60"), bottom=False)
        m.column(3.1, -2.4, ROOF + 5.3, .27, .16, metal("8d9191"), 8)


def build(m):
    ring = [(-WIDTH/2, -FRONT), (WIDTH/2, -FRONT),
            (WIDTH/2, FRONT - SKIN), (-WIDTH/2, FRONT - SKIN)]
    m.prism(ring, 0, ROOF, BRICK, cap=False)
    front(m)
    rear(m)
    roof(m)
    m.light(0, FRONT + 1.6, 2.6, 5, "ffd9a8")
