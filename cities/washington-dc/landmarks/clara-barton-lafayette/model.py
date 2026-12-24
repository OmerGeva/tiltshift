"""Clara Barton and Lafayette condominiums, with the older street fronts they
incorporate on 7th, E and D Streets NW. Original massing and facade drawing.

Z = 0 is grade at the courtyard. E Street is about 2 m higher and D Street
about 2.6 m lower, so every street front carries its own ground level.
"""
from math import sin, pi
from art import (ashlar, brick, circle, glass, leaf, lit, metal, pavers, rectangle,
                 standing_seam, turf, warm, water)

PLACE = dict(
    name="Clara Barton & Lafayette",
    at=[-77.0212979, 38.8955213],
    angle=0,
    group="building",
    order=99,
    detail=78,
    replace=[[0, 0, 2.4, 2.4]],
    view=[-4, 6, 13, 17.95, 58, 138],
)

ROOF = 36.51            # District median roof height
CROWN = 44.19           # District maximum, given to the lift housings
FLOORS = 12
STEP = (ROOF - .75) / FLOORS

clay = brick("c17d57")
rust = brick("a9583f")
buff = "dcc6a0"
stone = ashlar("d9c8a3")
gravel = "c5b193"
deck = "dccbaa"
green = "3f5650"
cream = "e2d8bb"
dark = "2f3638"
pane = glass("4d6470")
sky = glass("6d8b99")
room = warm("8a8069")
shop = warm("b98f5c")
trellis = metal("a4523f")
white = metal("e3e6e2")

# Outline of the apartment block, counterclockwise from its southwest corner.
TOWER = [(-22.2, -62.3), (30.3, -62.3), (30.3, 54.1), (-4.05, 54.1),
         (-4.05, 48.0), (-17.0, 48.0), (-17.0, 30.5), (-34.0, 30.5),
         (-34.0, .85), (-9.4, .85), (-9.4, 27.8), (-6.4, 30.8),
         (9.75, 30.8), (12.95, 27.6), (12.95, -35.8), (9.45, -39.3),
         (-13.15, -39.3), (-13.15, -45.6), (-22.2, -45.6)]


def solid(w, s, z, width, depth, height, paint, out=0, top=None):
    """A wall-mounted box without its underside, which the camera never sees."""
    w.model.box(*w.xy(s, out), z, width, depth, height, paint, w.angle, top, bottom=False)


def occupied(*key):
    """The same scattered rooms at both levels of detail."""
    v = sin(sum((k + 1) * a for k, a in zip(key, (12.9898, 78.233, 37.719)))) * 43758.5453
    return v - v // 1 < .13


def grid(w, seed, a, b, first, last, bay, paint, *, width=.46, tall=.60, sill=buff, z0=0, step=STEP):
    """Window columns behind full-width spandrels and full-height piers.

    Layers sit 5 cm or more apart. Bands crossing piers make each opening
    without drawing hundreds of separate frames.
    """
    m = w.model
    n = max(1, round((b - a) / bay))
    d = (b - a) / n
    low, high = z0 + first * step, z0 + last * step
    size = d * width
    for i in range(n):
        s = a + (i + .5) * d
        w.panel(s, low, size + .3, high - low, pane, .05)
        if m.detail:
            w.panel(s, low, .09, high - low, dark, .15)
        for j in range(first, last):
            if occupied(seed, i, j):
                w.panel(s, z0 + (j + .24) * step, size + .1, tall * step + .1, room, .10)
    for j in range(first, last + 1):
        bottom = low if j == first else z0 + (j - 1 + .24 + tall) * step
        top = high if j == last else z0 + (j + .24) * step
        w.panel((a + b) / 2, bottom, b - a, top - bottom, paint, .20)
        if m.detail and j < last:
            w.panel((a + b) / 2, top - .13, b - a, .13, sill, .25)
    for i in range(n + 1):
        left = a if i == 0 else a + (i - .5) * d + size / 2
        right = b if i == n else a + (i + .5) * d - size / 2
        w.panel((left + right) / 2, low, right - left, high - low, paint, .30)


def bayfront(w, seed, posts, first=0, *, rails=4):
    """Brick piers rise past the roof to carry an open red trellis.

    Two glazed floors sit below it, then balconies, then ordinary windows.
    """
    m = w.model
    half = .82
    for s in posts:
        if m.detail:
            solid(w, s, first * STEP, 2 * half, .8, ROOF - first * STEP, clay, .12, top=False)
            solid(w, s, ROOF, 2 * half, 3.5, 2.75, clay, -1.23, top=False)
            solid(w, s, ROOF + 2.75, 2 * half + .28, 3.8, .24, buff, -1.23)
        else:
            w.panel(s, first * STEP, 2 * half, ROOF - first * STEP, clay, .52)
            solid(w, s, ROOF, 2 * half + .1, 3.6, 2.95, clay, -1.23, top=buff)
    for g, (a, b) in enumerate(zip(posts, posts[1:])):
        a, b = a + half, b - half
        c, span = (a + b) / 2, b - a
        glazed = FLOORS - 2
        if first < glazed:
            grid(w, seed + g, a, b, first, glazed, 2.7, clay, width=.62, tall=.64)
        w.panel(c, glazed * STEP, span, 2 * STEP + .5, sky, .10)
        for j in range(glazed, FLOORS):
            for i in range(2):
                if occupied(seed + g, 40 + i, j):
                    w.panel(a + (i + .5) * span / 2, j * STEP + .3, span / 2 - .2, STEP - .6, room, .15)
            if m.detail:
                w.panel(c, j * STEP - .1, span, .3, green, .20)
        if m.detail:
            for i in range(1, 4):
                w.panel(a + i * span / 4, glazed * STEP, .11, 2 * STEP + .4, green, .20)
        for j in range(max(first + 1, FLOORS - rails), FLOORS):
            if not m.detail:
                w.panel(c, j * STEP, span * .92, .22, dark, .42)
                continue
            solid(w, c, j * STEP - .02, span * .92, .72, .16, dark, .5)
            w.panel(c, j * STEP + 1.02, span * .92, .08, white, .86)
            for i in range(5):
                w.panel(c + span * .92 * (i / 4 - .5), j * STEP + .2, .055, .85, white, .86)
        if not m.detail:
            w.panel(c, ROOF + 2.3, span, .3, trellis, .1)
            continue
        for d in (.1, -2.55):
            solid(w, c, ROOF + 2.3, span, .17, .24, trellis, d)
        for i in range(6):
            solid(w, a + i * span / 5, ROOF + 2.54, .13, 3.1, .15, trellis, -1.23)


def opening(w, seed, s, z, width, height, trim, *, arched=False, cross=1, light=None):
    m = w.model
    lamp = occupied(seed, int(s * 3), int(z)) if light is None else light
    fill = room if lamp else pane
    shape = (lambda *q: w.arch(*q, n=6 if m.detail else 3)) if arched else w.panel
    if m.detail:
        shape(s, z - .1, width + .34, height + .28, trim, .06)
        solid(w, s, z - .2, width + .5, .3, .16, trim, .1)
    shape(s, z, width, height, fill, .12)
    if m.detail:
        w.panel(s, z, .08, height - (.05 if arched else 0), trim, .18)
        for k in range(1, cross + 1):
            w.panel(s, z + height * k / (cross + 1) - .1, width, .08, trim, .18)


def shopfront(w, a, b, z, height, frame, *, bay=3.2, head=.75, seed=0):
    """A continuous glazed ground floor below a small cornice."""
    c, span = (a + b) / 2, b - a
    n = max(1, round(span / bay))
    w.panel(c, z - 1.6, span, height + 1.6, frame, .10)
    for i in range(n):
        s = a + (i + .5) * span / n
        size = span / n - .36
        w.panel(s, z + .62, size, height - head - .72, shop if (i + seed) % 3 == 1 else pane, .16)
        if w.model.detail:
            w.panel(s, z + height - head - .85, size, .09, frame, .22)
            if (i + seed) % 3 == 1:
                w.panel(s, z, .1, height - head - .2, frame, .22)
    if not w.model.detail:
        w.panel(c, z + height - head, span, head, frame, .22)
        return
    solid(w, c, z + height - head, span, .3, head - .2, frame, .12)
    solid(w, c, z + height - .2, span + .1, .62, .2, frame, .24)


def cornice(w, a, b, z, height, depth, paint, *, brackets=0):
    c, span = (a + b) / 2, b - a
    if not w.model.detail:
        solid(w, c, z, span, depth, height, paint, depth * .42)
        return
    solid(w, c, z, span, depth * .55, height * .6, paint, depth * .2)
    solid(w, c, z + height * .6, span + .12, depth, height * .4, paint, depth * .42)
    if w.model.detail and brackets:
        n = max(1, round(span / brackets))
        for i in range(n + 1):
            solid(w, a + .16 + (span - .32) * i / n, z - height * .28, .2, depth * .6, height * .88, paint, depth * .3)


def block(m, x0, x1, y0, y1, top, paint, roof=gravel, base=-5):
    """A lower building with a roof tucked behind its parapet."""
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.prism(ring, base, top, paint, cap=False)
    m.cap(ring, top - .02, roof)
    for w in m.walls(ring):
        if m.detail:
            solid(w, w.length / 2, top - .02, w.length, .3, .5, paint, -.15, top=buff)
    return m.walls(ring)


def seventh_street(m):
    # Corner store and the 437 to 441 row, which holds the Missing Soldiers rooms.
    walls = block(m, -41.2, -28, 46.62, 55.4, 14.1, brick("a5523f"), "dedcd3")
    w = walls[3]
    shopfront(w, .2, 8.6, 1.7, 3.9, dark, bay=2.8)
    for i in range(3):
        for z, h in ((6.6, 2.4), (10.1, 2.1)):
            opening(w, 3, 1.6 + 2.8 * i, z, 1.15, h, buff, cross=2)
    cornice(w, 0, 8.78, 13.15, 1.15, .8, green, brackets=1.4)
    w = walls[2]
    shopfront(w, .3, 12.9, 1.9, 3.8, dark, bay=3.1, seed=1)
    for i in range(5):
        for z, h in ((6.7, 2.4), (10.2, 2.1)):
            opening(w, 5, 1.4 + 2.6 * i, z, 1.15, h, buff, cross=2)
    cornice(w, 0, 13.2, 13.15, 1.15, .8, green, brackets=1.4)

    row = brick("93503f")
    w = block(m, -41.05, -17, 30.45, 46.62, 13.1, row, "d5d8d6")[3]
    if m.detail:                                       # seams and condensers
        for i in range(12):
            m.box(-34.2, 31.6 + 1.25 * i, 13.08, 13, .1, .09, "bfc4c2", bottom=False)
        for i in range(5):
            m.box(-25.6, 34 + 2.3 * i, 13.08, 1.9, 1.6, 1.25, "6b7173", bottom=False)
    shopfront(w, .1, 15.9, 1.25, 4.1, "ddd2b2", bay=3.1, seed=2)
    for i in range(6):
        s = 1.55 + 2.62 * i
        opening(w, 7, s, 5.9, 1.1, 3.0, cream, cross=2)
        opening(w, 8, s, 9.6, 1.1, 2.2, cream)
        if m.detail:
            for side in (-1, 1):
                solid(w, s + side * .92, 9.6, .54, .08, 2.2, "4c5d61", .1)
    cornice(w, 0, 16.17, 12.0, 1.35, .75, cream, brackets=.75)

    # Four narrow fronts between the row and the Odd Fellows temple.
    w = block(m, -41.03, -34, 22.6, 30.45, 13.9, brick("a4553f"), "77787a")[3]
    shopfront(w, .15, 7.7, .75, 4.0, dark, bay=2.5)
    for i in range(3):
        for z in (5.7, 9.4):
            opening(w, 11, 1.4 + 2.52 * i, z, 1.2, 2.5, buff)
    cornice(w, 0, 7.85, 12.9, 1.1, .7, "8a6a55", brackets=1.1)

    w = block(m, -41.02, -34, 14.89, 22.6, 14.6, ashlar("d8c9aa"), "77787a")[3]
    shopfront(w, .15, 7.56, .4, 4.1, green, bay=2.5, seed=1)
    for z in (5.4, 8.5, 11.3):
        for i in range(3):
            opening(w, 13, 1.4 + 2.46 * i, z, 1.35, 1.95, cream)
    cornice(w, 0, 7.71, 13.6, 1.15, .75, cream, brackets=1.2)

    w = block(m, -41.7, -34, 7.14, 14.89, 14.3, ashlar("e3ddcc"), "77787a")[3]
    shopfront(w, .15, 7.6, .1, 4.1, green, bay=2.5, seed=2)
    for i in range(3):
        opening(w, 17, 1.4 + 2.48 * i, 5.1, 1.35, 3.0, "f0eadb", arched=True)
        opening(w, 18, 1.4 + 2.48 * i, 9.3, 1.35, 2.8, "f0eadb", arched=True)
    cornice(w, 0, 7.75, 13.0, 1.3, 1.0, "eee8d8", brackets=1.25)
    # Curved metal roof behind the ornate cornice.
    arc = [(-41.6 + 2.9 * (1 - k), 14.3 + 1.7 * sin(pi / 2 * (1 - k))) for k in (1, .7, .35, 0)]
    for (x1, z1), (x2, z2) in zip(arc, arc[1:]):
        m.quad((x1, 14.75, z1), (x1, 7.3, z1), (x2, 7.3, z2), (x2, 14.75, z2), standing_seam("aeb8bb"))
    for y, turn in ((7.3, 1), (14.75, -1)):
        side = [(x, y, z) for x, z in arc] + [(-38.7, y, 14.3)]
        for p, q in zip(side[1:], side[2:]):
            m.tri(*((side[0], q, p) if turn == 1 else (side[0], p, q)), "aeb8bb")
    m.quad((-38.7, 7.3, 14.3), (-38.7, 14.75, 14.3), (-38.7, 14.75, 16.0), (-38.7, 7.3, 16.0), "aeb8bb")

    w = block(m, -40.7, -34, .85, 7.14, 10.1, stone, "77787a")[3]
    shopfront(w, .15, 6.1, -.25, 4.2, dark, bay=2)
    for i in range(3):
        opening(w, 19, 1.35 + 1.8 * i, 5.4, 1.5, 2.5, cream)
    cornice(w, 0, 6.29, 9.2, .9, .55, buff)


def e_street(m):
    # The two older E Street fronts and a quiet infill beside the lobby.
    w = block(m, -28, -17, 46.62, 55.14, 13.6, ashlar("d5c6a6"), "d2d2cb")[2]
    shopfront(w, .2, 10.8, 2, 3.9, green, bay=2.7)
    for z, h in ((6.9, 2.4), (10.3, 2.0)):
        for i in range(4):
            opening(w, 21, 1.4 + 2.72 * i, z, 1.2, h, cream)
    cornice(w, 0, 11, 12.6, 1.1, .75, green, brackets=1.35)
    w = block(m, -17, -10.05, 48, 55.47, 13.0, brick("9a5140"), "6d6c69")[2]
    shopfront(w, .2, 6.75, 2.1, 3.9, green, bay=2.2, seed=1)
    for z, h in ((6.9, 2.3), (10, 1.9)):
        for i in range(3):
            opening(w, 23, 1.25 + 2.22 * i, z, 1.15, h, buff)
    cornice(w, 0, 6.95, 12.0, 1.0, .75, green, brackets=1.15)
    w = block(m, -10.05, -4.05, 48, 55.15, 12.4, stone, "6d6c69")[2]
    shopfront(w, .2, 5.8, 2.2, 3.9, dark, bay=2.8)
    for z in (6.9, 9.8):
        for i in range(2):
            opening(w, 25, 1.6 + 2.8 * i, z, 1.9, 1.9, green)
    # Limestone base of the tower with the 616 entrance at its west end.
    w = m.wall((30.3, 54.1), (-4.05, 54.1))
    solid(w, 17.15, -1, 34.3, .5, 12.05, stone, .25)
    solid(w, 17.15, 11.05, 34.4, .8, .4, buff, .3)
    for i in range(9):
        s = 2.3 + 3.15 * i
        w.panel(s, 2.9, 2.3, 3.2, shop if i % 4 == 1 else pane, .56)
        w.panel(s, 7.3, 1.5, 2.4, room if i in (2, 7) else pane, .56)
        if m.detail:
            w.panel(s, 2.9, .1, 3.2, dark, .62)
            w.panel(s, 5.2, 2.3, .1, dark, .62)
            w.panel(s, 7.3, .08, 2.4, dark, .62)
            solid(w, s, 7.1, 1.9, .2, .18, buff, .6)
    if m.detail:
        for z in (3.6, 5.1, 6.6, 8.1, 9.6):
            for i in range(10):
                w.panel(.72 + 3.15 * i, z, .7, .14, "b9a67f", .55)
    w.panel(31.3, 2.2, 4.0, 3.6, lit("e0b272"), .56)
    solid(w, 31.3, 6.0, 4.9, 2.3, .4, green, 1.5)
    m.light(*w.xy(31.3, 1.7), 5.7, 7, "ffbf7c")
    # Small round pier at the alley corner, visible on the roof survey.
    m.column(29.55, 53.7, -1, 1.02, ROOF + 2.4, clay, 14 if m.detail else 7, cap=buff)


def d_street(m):
    front = -69.4
    fronts = [  # x0, x1, top, wall, roof
        (-17.5, -8.6, 12.0, brick("a9503d"), "9c8f7d"),
        (-8.6, -3.2, 12.4, brick("6f5f57"), "9c8f7d"),
        (-3.2, 4.6, 11.6, ashlar("cfc3a8"), "6d7d58"),
        (4.6, 8.8, 9.6, clay, "a1805f"),
        (8.8, 14.0, 10.4, stone, "b7a88f"),
        (14.0, 20.4, 10.6, brick("a34c3b"), "b7a88f"),
        (20.4, 30.3, 12.6, brick("d0a868"), "9c8f7d"),
    ]
    south = []
    for i, (a, b, top, paint, roof) in enumerate(fronts):
        south.append(block(m, a, b, front + (.9 if i == 3 else 0), -62.3, top, paint, roof, base=-6)[0])
    w = south[0]                                          # arched brick front
    shopfront(w, .2, 8.7, -2.9, 4.0, "d6d6cf", bay=2.8, seed=1)
    for z, h in ((2.1, 2.3), (5.4, 2.2), (8.5, 2.0)):
        for i in range(4):
            opening(w, 31, 1.2 + 2.17 * i, z, 1.1, h, "835045", arched=True)
    cornice(w, 0, 8.9, 11.2, .95, .7, green, brackets=1.1)
    w = south[1]
    shopfront(w, .2, 5.2, -2.8, 4.0, dark, bay=2.5)
    for z in (2.1, 5.4, 8.6):
        for i in range(2):
            opening(w, 33, 1.5 + 2.4 * i, z, 1.2, 2.2, buff)
    cornice(w, 0, 5.4, 11.5, .95, .7, "50565a", brackets=1.0)
    w = south[2]
    shopfront(w, .2, 7.6, -2.7, 4.0, green, bay=2.5, seed=2)
    for z in (2.1, 5.2, 8.2):
        for i in range(3):
            opening(w, 35, 1.35 + 2.55 * i, z, 1.3, 2.1, cream)
    cornice(w, 0, 7.8, 10.7, .95, .75, cream, brackets=1.3)
    w = south[3]
    shopfront(w, .2, 4.0, -2.6, 3.8, dark, bay=2)
    for z in (2.0, 5.3):
        opening(w, 37, 2.1, z, 2.5, 2.0, green)
    w = south[4]                                          # 631, the Lafayette entry
    w.panel(2.6, -2.5, 3.7, 5.6, sky, .1)
    w.panel(2.6, -2.4, 2.2, 2.6, lit("e0b272"), .18)
    for i in range(2):
        opening(w, 39, 1.55 + 2.1 * i, 5.3, 1.15, 2.7, dark)
        if m.detail:
            solid(w, 1.55 + 2.1 * i, 5.1, 1.5, .6, .28, "9b4739", .35)
            for z in (5.8, 6.2):
                w.panel(1.55 + 2.1 * i, z, 1.45, .07, white, .64)
    if m.detail:
        for j in range(9):
            for s in (.35, 4.85):
                solid(w, s, -1.9 + 1.25 * j, .68, .14, .4, "bfa775", .05)
        for s in (.8, 4.4):
            w.panel(s, .5, .1, 2.6, dark, .2)
    solid(w, 2.6, .55, 4.5, 2.6, .35, "33508a", 1.35)
    solid(w, 2.6, 9.9, 5.2, .5, .5, buff, .15)
    m.light(*w.xy(2.6, 1.6), .4, 6.5, "ffc480")
    w = south[5]                                          # 629, paired round arches
    shopfront(w, .2, 6.2, -2.4, 4.0, "5d7274", bay=2, seed=1)
    for z in (2.6, 6.1):
        for s in (1.75, 4.65):
            if m.detail:
                w.arch(s, z + .75, 2.1, 2.15, "5d7274", .04, 9)
            opening(w, 41, s, z, 1.3, 2.5, rust if m.detail else green, arched=True)
    if m.detail:
        for s in (.35, 3.2, 6.05):
            solid(w, s, 1.8, .55, .2, 7.2, brick("a34c3b"), .06)
            solid(w, s, 7.9, .38, .55, 1.4, "4c6163", .3)
    cornice(w, 0, 6.4, 9.2, .8, .95, "4c6163")
    w = south[6]                                          # 625, steel-sash loft
    shopfront(w, .2, 9.7, -2.1, 3.5, green, bay=3.1, seed=2)
    for z, h in ((2.1, 2.1), (5.5, 2.4), (9, 2.4)):
        for i in range(3):
            opening(w, 43, 1.75 + 3.2 * i, z, 2.45, h, green, cross=2)
            if m.detail:
                for k in (-.62, .62):
                    w.panel(1.75 + 3.2 * i + k, z, .06, h, green, .18)
    solid(w, 4.95, 12.0, 9.9, .3, .3, buff, .1)
    # Theatre entry in the slot beside the 7th Street corner building.
    w = m.wall((-22.2, -62.3), (-17.5, -62.3))
    w.panel(2.33, -2.9, 4.3, 5.6, glass("4a4037"), .1)
    w.panel(2.33, -2.6, 3.6, 2.7, lit("d99a55"), .18)
    solid(w, 2.33, 1.6, 4.4, 8.6, .5, dark, 4.4)
    solid(w, .65, 2.6, .28, 1.5, 3.6, white, 8.0)            # blank blade sign
    m.light(-19.8, -68.6, 1.4, 6.5, "ffc480")


def tower(m):
    m.prism(TOWER, -5, ROOF, clay, cap=False)
    m.cap(TOWER, ROOF, gravel)
    w = m.walls(TOWER)
    for i, wall in enumerate(w):
        c = wall.length / 2
        # Low parapet, coping at both scales so the outline stays crisp.
        if m.detail or wall.length > 5:
            solid(wall, c, ROOF - .02, wall.length, .34, .95, clay, -.17, top=buff)
        if m.detail and wall.length > 5:
            wall.panel(c, 10 * STEP - .18, wall.length, .24, buff, .33)
    # D Street. The lower storeys meet the older fronts.
    s = w[0]
    grid(s, 50, .3, 3.5, 2, 12, 2.8, clay)
    bayfront(s, 51, [4.4, 10.6, 17.2], 4)
    grid(s, 53, 18.1, 31.7, 4, 12, 3.2, clay)
    bayfront(s, 54, [32.6, 38.9, 45.4], 4)
    grid(s, 56, 46.3, 52.2, 4, 12, 2.9, clay)
    # Service alley. Regular bedrooms, broken by plain brick at the lift cores.
    e = w[1]
    for k, (a, b) in enumerate(((.6, 14), (22, 56), (62, 96), (104, 114.6))):
        grid(e, 60 + k, a, b, 1, 12, 3.3, clay, width=.42)
    # E Street.
    n = w[2]
    grid(n, 70, 2.1, 11.4, 4, 12, 3.1, clay)
    bayfront(n, 71, [12.3, 19.1, 25.9], 4)
    grid(n, 74, 26.8, 34.0, 4, 12, 3.4, clay)
    grid(w[3], 75, .5, 5.7, 5, 12, 2.6, clay)
    bayfront(w[4], 76, [3.4, 9.1], 4)
    # Seventh Street wing, set back behind the preserved row.
    grid(w[5], 78, .4, 4.7, 5, 12, 2.2, clay)
    bayfront(w[5], 79, [5.6, 10.8], 5)
    grid(w[5], 80, 11.7, 17.1, 5, 12, 2.7, clay)
    grid(w[6], 81, .5, 16.5, 5, 12, 3.2, clay)
    grid(w[7], 82, .3, 6.2, 5, 12, 2.9, clay)
    bayfront(w[7], 83, [7.1, 14.4, 21.7], 5)
    grid(w[7], 85, 22.6, 29.4, 5, 12, 3.3, clay)
    # This side looks over the temple's roof, so only the upper floors open.
    bayfront(w[8], 86, [5.5, 11.8, 18.1], 10, rails=1)
    # Garden court.
    grid(w[9], 90, .4, 5.7, 0, 12, 2.7, clay)
    bayfront(w[9], 91, [6.6, 14, 21.4], 0)
    grid(w[9], 93, 22.3, 26.3, 1, 12, 2.7, clay)
    bayfront(w[11], 95, [1.8, 8, 14.2], 1)
    grid(w[13], 97, .4, 7, 1, 12, 3.2, clay)
    bayfront(w[13], 98, [7.9, 15.9, 23.9], 0)
    grid(w[13], 100, 24.8, 38.7, 0, 12, 3.3, clay)
    bayfront(w[13], 101, [39.6, 47.5, 55.4], 0)
    grid(w[13], 103, 56.3, 63, 0, 12, 3.1, clay)
    bayfront(w[15], 105, [2, 8.3, 14.6], 0)
    grid(w[15], 107, 15.5, 22.4, 0, 12, 3.2, clay)
    grid(w[17], 108, .6, 8.7, 1, 12, 2.7, clay)
    bayfront(w[18], 109, [4.6, 11.0], 5)
    for i in (10, 12, 14, 16):
        grid(w[i], 110 + i, .25, w[i].length - .25, 1, 12, 2.4, clay)


def roofs(m):
    top = ROOF
    # Upper level along the alley, set back behind private terraces.
    spine = [(17.4, -43), (26.9, -43), (26.9, 30), (17.4, 30)]
    m.prism(spine, top, top + 3.7, clay, gravel)
    face = m.wall((17.4, 30), (17.4, -43))
    grid(face, 130, .5, 72.5, 0, 1, 3.4, clay, width=.7, tall=.66, z0=top, step=3.5)
    for (x0, y0, x1, y1), lift in (((13.6, 30, 26.9, 44.5), (21, 40)), ((13.6, -57, 26.9, -43), (17, -54))):
        ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
        m.prism(ring, top, top + 4.6, clay, gravel)
        for w in m.walls(ring) if m.detail else ():
            solid(w, w.length / 2, top + 4.6, w.length, .3, .35, buff, -.15)
        m.box(*lift, top + 4.6, 4.2, 4.2, CROWN - top - 4.6, metal("8f999b"), top="636d70")
        if m.detail:
            for k in (-1, 0, 1):
                m.box(lift[0] + k * 1.3, lift[1], CROWN - .04, .12, 4.2, .1, white, bottom=False)
    for k in range(5):                                     # paired condenser sets
        y = 8.5 - 8.1 * k
        m.box(20.7, y, top + 3.7, 3.7, 3.9, 1.7, "9ba3a4", bottom=False)
        if m.detail:
            for dy in (-.95, .95):
                m.column(20.7, y + dy, top + 5.4, .82, .16, "3e4649", 10)
    if m.detail:
        m.box(24.4, -8, top + 3.72, .5, 38, .45, "e0e3e0", bottom=False)
        for x, y in ((-17, -57), (-10, -52), (-5.5, -47), (-4, -54), (2, -51), (6.5, -49), (8, -55), (-12, -46)):
            m.column(x, y, top, .42, 1.25, "e6e7e2", 8)
        m.box(-5.2, -46.6, top, 1, 4.4, .9, "e6e7e2", bottom=False)
        m.box(-5, -56.5, top, 1.6, 3, 1.6, rust, bottom=False)

    # Pool terrace over the 7th Street wing.
    m.cap([(-33.2, 1.7), (-10.3, 1.7), (-10, 29.6), (-33.2, 29.6)], top + .1, pavers(deck))
    m.box(-21.6, 18, top + .1, 9.5, 10.8, .22, "eee3cb", bottom=False)
    m.box(-21.6, 18, top + .32, 8.3, 9.6, .06, water("55b9d6"), bottom=False)
    m.box(-21.3, 6.3, top + .1, 5, 5, 2.9, clay, top=gravel, bottom=False)
    if m.detail:
        m.box(-21.3, 6.3, top + 3, 5.3, 5.3, .22, buff)
    # Planted terrace over E Street.
    m.cap([(-16.2, 31.6), (12.4, 31.6), (12.4, 45.2), (29, 45.2), (29, 53.2), (-3.4, 53.2),
           (-3.4, 47.2), (-16.2, 47.2)], top + .1, pavers(deck))
    for x, y in () if not m.detail else ((-9.5, 41), (-3.2, 41.5), (-1.5, 37), (3.7, 37), (8.4, 41.5), (-9, 35)):
        m.box(x, y, top + .1, 2.7, 2.7, .55, buff, top=leaf("5e7e44"), bottom=False)
    for x, y, r in ((-13.5, 33.8, 1.9), (-9, 35, 1.7), (8.4, 41.5, 1.7), (-28, 28, 1.4), (-20, 28.4, 1.5), (-13, 26, 1.4)):
        if not m.detail and r < 1.7:
            continue
        m.ellipsoid(x, y, top + .4, r, r, 1.6 * r, leaf("6f9950"), 7 if m.detail else 5, 4 if m.detail else 3)
    if m.detail:
        m.box(22.5, 50.2, top + .1, 5, 1.2, 1.05, "72787a", bottom=False)
        for i in range(5):
            m.box(-28.7, 11.4 + 2.6 * i, top + .1, 2, .7, .4, "f3efe3", bottom=False)
            m.box(-14.2, 11.4 + 2.6 * i, top + .1, 2, .7, .4, "f3efe3", bottom=False)


def garden(m):
    """Private court with an oval lawn at each end and a fountain by E Street."""
    court = [(-5, -38.9), (9.3, -38.9), (12.6, -35.5), (12.6, 27.4), (9.4, 30.5), (-6.2, 30.5),
             (-8.8, 27.2), (-8.8, 1.4), (-3.3, 1.4), (-3.3, -23.4), (-5, -23.4)]
    n = 16 if m.detail else 8
    with m.drape():
        m.cap(court, .16, turf("6f8c57"))
        for x0, y, rx, ry in ((2, 13, 3.4, 6), (-1.7, -31.5, 3.1, 3.8)):
            m.cap([(x0 + x * rx, y + v * ry) for x, v in circle(0, 0, 1, n)], .24, turf("7d9d55"))
        m.cap(rectangle(2, 25.5, 4.6, 4.6), .26, water("4f8794"))
        for x, y, h in ((-5.6, 21, 7), (-5.8, 13, 8), (-5.6, 5.5, 7), (9.7, 21, 7), (9.9, 13, 8), (9.6, 4, 7),
                        (3, -4, 8), (9, -8, 7), (.5, -13, 7.5), (8, -19, 8), (9.5, -31, 6.5)):
            m.tree(x, y, .1, h)


def build(m):
    tower(m)
    seventh_street(m)
    e_street(m)
    d_street(m)
    roofs(m)
    garden(m)
