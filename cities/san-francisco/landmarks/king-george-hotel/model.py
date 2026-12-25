"""King George Hotel, 334 Mason Street.

Local metres. The narrow front faces -X onto Mason Street and the long side
faces -Y over the alley. Z = 0 is 23.3 m NAVD88, the Mason Street sidewalk.
See source.json for what is measured and what is estimated.
"""
from math import cos, pi, sin
from art import glass, lit, metal, warm, window

W, S, N = -21.25, -4.13, 7.02
BODY = [(W, S), (1.23, S), (1.23, -9), (7.4, -9), (7.4, -6.95), (20.5, -6.95), (20.5, 5.05),
        (9.35, 5.05), (9.35, 6.85), (2.3, 6.85), (2.3, 5.3), (-11.75, 5.3), (-11.75, N), (W, N)]
PLACE = dict(name="King George Hotel", at=[-122.4094335, 37.7867665], angle=9.2,
             group="building", view=[-12, 1, 15, 19.25, 54, 138], detail=52, replace=[BODY])

LOW = -1.5                 # below the lowest sidewalk
BELT, RISE, ROWS = 6.6, 3.0, 8
ROOF, TOP = 31.65, 33.0    # main roof, cornice top
GREEN, SIDE = "46534d", "6a736b"
RED, BUFF = "7d2f33", "cfb67f"
STONE = "bfc4b4"           # cornice
ORNAMENT = "dcdccb"
FRAME = "bdbdab"
CREAM = "e3d2a6"
DECK = "d9cfba"
PALE = "c3c5c2"
PANE = glass("4c5b60")
IRON = metal("3a403d")
CANOPY = "1d6350"


def occupied(face, row, col):
    """A fixed scatter, about one room in four. Both detail levels share it."""
    n = face * 131 + row * 47 + col * 83 + 29
    return (n * n // 11 + n) % 13 in (1, 6, 9)


def pane(face, row, col):
    if occupied(face, row, col):
        return window(("ffd79c", "ffcb8a", "ffe3b5")[(row + col) % 3])
    return PANE


def opening(m, wall, s, z, w, h, tint, frame=FRAME, split=0):
    if m.detail:
        wall.panel(s, z - .09, w + .18, h + .18, frame, .05)
    wall.panel(s, z, w, h, tint, .1)
    if m.detail:
        wall.panel(s, z + h * .66, w, .07, frame, .13)
        for i in range(split):
            wall.panel(s + w * ((i + 1) / (split + 1) - .5), z, .07, h, frame, .13)


def cartouche(m, wall, s, z, w, h=.5):
    """An open elongated octagon. Far away it becomes a slim muted bar."""
    if not m.detail:
        if w > .6:
            wall.panel(s, z - .13, w * .85, .26, "8e978b", .06)
        return
    def ring(w, h, c):
        return [wall.pt(s + x, z + y, .07) for x, y in
                ((w - c, -h), (w, -h + c), (w, h - c), (w - c, h),
                 (c - w, h), (-w, h - c), (-w, -h + c), (c - w, -h))]
    a, b = ring(w / 2, h / 2, .15), ring(w / 2 - .1, h / 2 - .1, .1)
    for i in range(8):
        j = (i + 1) % 8
        m.quad(a[i], a[j], b[j], b[i], ORNAMENT)


def mason_front(m):
    front = m.wall((W, N), (W, S))
    mid = front.length / 2
    bows = (2.55, 8.6)
    for b, s in enumerate(bows):
        plan = [front.xy(s + u, d) for u, d in ((-1.3, 0), (-.72, .52), (.72, .52), (1.3, 0))]
        m.prism(plan, BELT, BELT + 7 * RISE, GREEN, cap=STONE)
        for f in range(3):
            face = m.wall(plan[f], plan[f + 1])
            for r in range(ROWS - 1):
                z = BELT + r * RISE
                w = 1.18 if f == 1 else .56
                opening(m, face, face.length / 2, z + .62, w, 1.85, pane(1, r, b * 2), GREEN)
                if r < ROWS - 2:
                    cartouche(m, face, face.length / 2, z + 3.05, 1.1 if f == 1 else .5)
        opening(m, front, s, BELT + 7 * RISE + .75, 2.1, 1.8, pane(1, 7, b * 2), FRAME, 2)
    for r in range(ROWS):
        z = BELT + r * RISE
        tall = r == ROWS - 1
        for u in (-.61, .61):
            opening(m, front, mid + u, z + (.75 if tall else .62), 1.1, 1.8 if tall else 1.85,
                    pane(1, r, 1), FRAME, 1)
            if r < ROWS - 2:
                cartouche(m, front, mid + u, z + 3.05, 1.08)
    front.box(mid, BELT + 7 * RISE, front.length, .8, .32, STONE, .35)

    # Two-storey painted base, buff belt and mezzanine windows.
    front.box(mid, LOW, front.length, .3, 5.85 - LOW, RED, .13)
    front.box(mid, 5.85, front.length + .4, .75, .6, BUFF, .3)
    side = m.wall((W, S), (-13, S))
    side.box(side.length / 2, LOW, side.length, .16, 5.85 - LOW, RED, .06)
    side.box(side.length / 2, 5.85, side.length, .4, .6, BUFF, .18)
    base = m.wall(front.xy(0, .28), front.xy(front.length, .28))
    for i, s in enumerate((2.3, mid, 8.85)):
        opening(m, base, s, 3.95, 2.35, 1.6, pane(2, 0, i), CREAM, 2)
    if m.detail:
        for i in range(24):
            front.box((i + .5) * front.length / 24, 5.62, .2, .25, .22, BUFF, .36)

    # French windows under cream awnings, either side of the door.
    for s in (2.3, 8.85):
        base.panel(s, .5, 2.6, 2.1, warm("9d7c4c"), .04)
        if m.detail:
            for i in range(9):
                base.panel(s - 1.3 + i * .325, .5, .06, 2.1, CREAM, .08)
            for i in range(5):
                base.panel(s, .5 + i * .5, 2.6, .06, CREAM, .08)
        steps = 4 if m.detail else 2
        arc = [(.95 * cos(pi * k / 2 / steps), 2.4 + .9 * sin(pi * k / 2 / steps))
               for k in range(steps + 1)]
        for (d0, z0), (d1, z1) in zip(arc, arc[1:]):
            m.quad(base.pt(s - 1.45, z0, d0), base.pt(s + 1.45, z0, d0),
                   base.pt(s + 1.45, z1, d1), base.pt(s - 1.45, z1, d1), CREAM)
            m.tri(base.pt(s - 1.45, z0, d0), base.pt(s - 1.45, z1, d1), base.pt(s - 1.45, 2.4, 0), CREAM)
            m.tri(base.pt(s + 1.45, z1, d1), base.pt(s + 1.45, z0, d0), base.pt(s + 1.45, 2.4, 0), CREAM)
    base.panel(mid, .05, 2.2, 2.35, warm("a8814e"), .04)
    canopy(m, base, mid)
    flag(m, front, mid - .1)
    for s in (.45, 3.98, 7.17, 10.7):
        base.box(s, 2.95, .24, .24, .42, lit("ffc27d"), .25)
        if m.detail:
            base.box(s, 3.37, .32, .32, .1, IRON, .25)
    if m.detail:
        m.light(*base.pt(2.3, 2.9, .8), 4.5, "ffbd78")
        m.light(*base.pt(8.85, 2.9, .8), 4.5, "ffbd78")
        for s in (.75, 3.75, 7.4, 10.35):
            x, y = base.xy(s, .55)
            m.column(x, y, -.3, .28, .75, "3c4643", 8, .34)
            m.column(x, y, .4, .04, .7, "6b5138", 5)
            m.ellipsoid(x, y, 1.45, .42, .42, .5, "4d6f3f", 7, 4)


def canopy(m, base, mid):
    """Barrel canopy to the curb. Lidar gives its reach, width and crown."""
    reach, half, spring, crown = 3.85, 1.4, 2.72, 3.5
    n = 8 if m.detail else 4
    arc = [(-half * cos(pi * k / n), spring + (crown - spring) * sin(pi * k / n)) for k in range(n + 1)]
    for (u0, z0), (u1, z1) in zip(arc, arc[1:]):
        m.quad(base.pt(mid + u0, z0, 0), base.pt(mid + u0, z0, reach),
               base.pt(mid + u1, z1, reach), base.pt(mid + u1, z1, 0), CANOPY)
        m.tri(base.pt(mid, spring, reach), base.pt(mid + u1, z1, reach),
              base.pt(mid + u0, z0, reach), CANOPY)
    # Plain valance. No lettering.
    x, y = base.xy(mid, reach / 2)
    m.box(x, y, spring - .4, reach, half * 2, .4, "24302c", top=False)
    m.box(x, y, spring - .43, reach - .8, 1.2, .02, lit("ffd9a2"), top=False)
    for u in (-half + .08, half - .08):
        x, y = base.xy(mid + u, reach - .1)
        m.column(x, y, -.4, .045, spring, metal("b99a5b"), 6, cap=False)
    m.light(*base.pt(mid, 2.2, 2.2), 5, "ffc88a")


def flag(m, front, s):
    """A simplified Union Jack on the pole over the door."""
    a, b = front.pt(s, 6.75, .3), front.pt(s, 5.85, 3.5)
    m.beam(a, b, .05, metal("d8cfae"), 5 if m.detail else 3)
    def cloth(d0, d1, z0, z1, tint, gap):
        for k, ds in ((-1, (d0, d1)), (1, (d1, d0))):
            p = [front.pt(s + k * gap, z, d) for d, z in
                 ((ds[0], z0), (ds[1], z0), (ds[1], z1), (ds[0], z1))]
            m.quad(*p, tint)
    cloth(2.3, 3.4, 4.15, 5.9, "2d3f78", .01)
    if m.detail:
        for k in (-1, 1):
            for z0, z1 in ((4.15, 5.7), (5.7, 4.15)):
                p = [front.pt(s + k * .02, z, d) for d, z in
                     ((2.3, z0), (3.4, z1), (3.4, z1 + .2), (2.3, z0 + .2))]
                m.quad(*(p if k > 0 else p[::-1]), "e8e4da")
    cloth(2.68, 3.02, 4.15, 5.9, "e8e4da", .03)
    cloth(2.3, 3.4, 4.85, 5.2, "e8e4da", .03)
    cloth(2.77, 2.93, 4.15, 5.9, "a8323a", .05)
    cloth(2.3, 3.4, 4.95, 5.1, "a8323a", .05)


def side_walls(m):
    """Room windows on the long sides. Their spacing is an estimate."""
    # face id, start, end, first exposed row, (position, width) of each column
    plan = [
        (3, (W, S), (1.23, S), 0, [(1.9 + 3.1 * i, 1.15) for i in range(7)]),
        (4, (1.23, S), (1.23, -9), 0, [(1.25, .7), (3.35, 1.5)]),
        (5, (1.23, -9), (7.4, -9), 2, [(1.7, 1.15), (4.5, 1.15)]),
        (6, (7.4, -6.95), (20.5, -6.95), 2, [(1.8, 1.15), (4.4, 1.15), (7, 1.15), (11.7, 1.15)]),
        (7, (20.5, 5.05), (9.35, 5.05), 1, [(1.9, 1.15), (5.1, 1.15), (8.4, 1.15)]),
        (8, (9.35, 6.85), (2.3, 6.85), 1, [(1.9, 1.15), (5, 1.15)]),
        (9, (2.3, 5.3), (-11.75, 5.3), 4, [(1.8 + 3.4 * i, 1.15) for i in range(4)]),
    ]
    for face, a, b, first, columns in plan:
        wall = m.wall(a, b)
        for r in range(first, ROWS):
            for c, (s, w) in enumerate(columns):
                opening(m, wall, s, BELT + r * RISE + .7, w, 1.7, pane(face, r, c), "9da396",
                        1 if w > 1.4 else 0)


def fire_escape(m):
    """Balcony spacing and reach follow the lidar returns over the alley."""
    x0, x1 = -18.9, -15.1
    mid = (x0 + x1) / 2
    for r in range(ROWS):
        z = BELT + r * RISE + .15
        m.box(mid, S - .62, z, x1 - x0, 1.15, .1, IRON)
        if not m.detail:
            continue
        y = S - 1.17
        for h in (.5, .95):
            m.box(mid, y, z + h, x1 - x0, .05, .05, IRON)
            for x in (x0, x1):
                m.box(x, S - .62, z + h, .05, 1.1, .05, IRON)
        for i in range(9):
            m.box(x0 + (x1 - x0) * i / 8, y, z + .1, .04, .04, .85, IRON, top=False, bottom=False)
        if r < ROWS - 1:
            a, b = (x0 + .5, x1 - .7) if r % 2 else (x1 - .5, x0 + .7)
            for y in (S - .5, S - .95):
                m.beam((a, y, z + .1), (b, y, z + RISE), .04, IRON, 4)
            for i in range(1, 9):
                t = i / 9
                m.box(a + (b - a) * t, S - .72, z + .1 + (RISE - .1) * t, .22, .45, .03, IRON)


def cornice(m):
    lower = [(-21.95, -4.7), (.8, -4.7), (.8, -9.1), (2.3, -9.1), (2.3, -3.6),
             (-20.95, -3.6), (-20.95, 7.06), (-21.95, 7.06)]
    upper = [(-22.4, -5.05), (.5, -5.05), (.5, -9.25), (2.45, -9.25), (2.45, -3.5),
             (-20.85, -3.5), (-20.85, 7.1), (-22.4, 7.1)]
    m.prism(lower, 31.0, 32.2, STONE, cap=False, bottom=True)
    m.prism(upper, 32.2, TOP, STONE, cap="d5d8ca", bottom=True)
    if m.detail:
        for i in range(12):
            m.box(-22.1, S + .3 + i * .96, 31.75, .3, .3, .45, STONE, top=False)
        for i in range(23):
            m.box(-21.3 + i * .97, -4.83, 31.75, .3, .26, .45, STONE, top=False)


def rooftop(m):
    rim = [((1.23, -9), (7.4, -9)), ((7.4, -6.95), (20.5, -6.95)), ((20.5, -6.95), (20.5, 5.05)),
           ((20.5, 5.05), (9.35, 5.05)), ((9.35, 6.85), (2.3, 6.85)), ((2.3, 5.3), (-11.75, 5.3)),
           ((-11.75, N), (-20.8, N))]
    for a, b in rim:
        wall = m.wall(a, b)
        wall.box(wall.length / 2, ROOF, wall.length, .28, .28, "cfc8b7", -.14)
    # Lift penthouse with its lower step, then the stair house.
    m.box(-15.1, 5.1, ROOF, 5.0, 3.45, 37.3 - ROOF, PALE, top="d3d4d0", bottom=False)
    m.box(-14.8, 3.05, ROOF, 4.4, .65, 34.5 - ROOF, CREAM, bottom=False)
    m.box(-3.05, 3.15, ROOF, 2.9, 2.9, 35.5 - ROOF, "cbbfa8", top="d8d0bf", bottom=False)
    # Timber water tank against the north edge, with a conical roof.
    n = 14 if m.detail else 8
    x, y = -5.75, 4.65
    m.column(x, y, ROOF, 1.0, .6, "6d655b", 6, cap=False)
    m.column(x, y, 32.25, 1.3, 2.35, "8a6655", n, cap=False)
    m.column(x, y, 34.6, 1.42, 1.5, "96705f", n, 0)
    # Vent stack that climbs the south side.
    m.box(16.85, -7.35, 8, 1.5, 3.3, 34.4 - 8, SIDE, top="8d9189", bottom=False)
    # Antenna screens around the east equipment deck.
    m.box(18.95, .75, ROOF, .22, 5.2, 35.1 - ROOF, PALE, bottom=False)
    m.box(16.4, 3.2, ROOF, 4.7, .22, 34.9 - ROOF, PALE, bottom=False)
    m.box(16.6, 2.3, ROOF, 2.6, 1.0, 1.0, metal("a6adab"), bottom=False)
    for i in range(4):
        m.box(9 + i * 2.2, -4.7, ROOF, 1.2, .9, .35, "e6e5dd", bottom=False)
    if m.detail:
        for x, y in ((-10.4, -.6), (-8.7, 1.1), (-7.2, -1), (-9.2, -1.9), (4.2, 1.2), (.6, 2.2)):
            m.box(x, y, ROOF, .7, .6, .3, metal("77756f"), bottom=False)
        for x, y in ((-12.2, -2.4), (5.3, -5.8), (11.6, 1.8), (5.9, 5.2)):
            m.column(x, y, ROOF, .13, .8, metal("9a9d98"), 6)
        west = m.wall((-17.6, 6.8), (-17.6, 3.4))
        south = m.wall((-17.6, 3.375), (-12.6, 3.375))
        for s in (.8, 2.4):
            west.box(s, 35.0, .35, .18, 1.7, "d9dad6", .12)
        for s in (1.1, 3.9):
            south.box(s, 35.0, .35, .18, 1.7, "d9dad6", .12)
        south.panel(2.5, 35.2, .9, 1.1, PANE, .05)
        m.wall((-4.5, 1.7), (-1.6, 1.7)).panel(1.45, ROOF + .1, .95, 2.05, "77796f", .04)


def build(m):
    m.prism(BODY, LOW, ROOF, SIDE, cap=DECK)
    m.wall((W, N), (W, S)).panel((N - S) / 2, BELT - .2, N - S, ROOF - BELT, GREEN, .02)
    mason_front(m)
    side_walls(m)
    fire_escape(m)
    cornice(m)
    rooftop(m)
