"""The Drake, a 1929 brick apartment tower at Spruce and Hicks Streets.

Front (-Y) faces Spruce Street, -X faces Hicks Street. Plan and roof levels come
from USGS laser returns. Window spacing and ornament are drawn by eye.
"""
from math import cos, pi, sin, tau
from art import ashlar, brick, circle, clay, glass, leaf, metal, rectangle, warm

HALF_X, HALF_Y = 7.35, 32.0
PLACE = dict(name="The Drake", at=[-75.167221644, 39.946917788], angle=170.5,
             group="attraction", view=[0, 0, 57, 18.05, 60, 222], detail=52,
             replace=[[[-7.6, -32.1], [7.6, -32.1], [7.6, 32.1], [-7.6, 32.1]]],
             lot=dict(ground=[-8.4, -33.0, 8.0, 32.6], surface="plaza"))

BRICK = brick("d0a05f")
SHADE = brick("b6864b")
TRIM = ashlar("d9c6a0")
STONE = ashlar("c9b491")
GROOVE = brick("93683f")
TILE = clay("a96f52")
DOME = clay("93604c")
DECK = "9a9184"
IRON = metal("4b4742")
PANE = glass("5a6b7a")
SMALL = glass("505f6c")
LAMP = [warm("a8987c"), warm("b3a284"), warm("9c8f78")]

# Rows of windows. Row 0 rests on the belt course above the two-storey base.
FIRST, RISE = 9.9, 3.05
def level(i): return FIRST + RISE * i

# Window columns along a long face: distance from the middle, width.
CENTRE = [.95, -.95]
CORE = [s * c + d for s in (-1, 0, 1) for c in (4.3,) for d in CENTRE]
WING = [(8.9, 1.25), (12.0, .72), (14.25, 1.2), (16.15, 1.2), (18.55, 1.2),
        (20.45, 1.2), (22.85, 1.2), (24.75, 1.2), (27.1, .72), (29.8, 1.25)]
NARROW = [-3.45, -1.15, 1.15, 3.45]


def occupied(face, floor, bay):
    """One fixed pattern of lit rooms, shared by both levels of detail."""
    k = (face * 73856093) ^ ((floor + 3) * 19349663) ^ ((bay + 11) * 83492791)
    k = (k ^ (k >> 13)) * 1274126177 & 0xffffffff
    return (k ^ (k >> 16)) % 100 < 15


def light_tint(face, floor, bay):
    return LAMP[(face + 2 * floor + bay) % 3]


def row(m, wall, face, floor, z, columns, h=1.62, out=.05):
    """One storey of windows."""
    mid = wall.length / 2
    for bay, u, w in columns:
        small = w < 1
        on = occupied(face, floor, bay)
        tint = light_tint(face, floor, bay) if on else SMALL if small else PANE
        y, tall = (z + .35, h - .4) if small else (z, h)
        wall.panel(mid + u, y, w, tall, tint, out)
        if m.detail and not small:
            wall.panel(mid + u, y - .17, w + .22, .17, TRIM, out + .03)


def storeys(m, wall, face, floors, columns, h=1.62):
    """A regular run of storeys. The overview crosses tall dark columns with
    brick bands, which gives the same windows with far fewer triangles."""
    if m.detail:
        for floor in floors:
            row(m, wall, face, floor, level(floor) + .8, columns)
        return
    mid = wall.length / 2
    bottom, top = level(floors[0]) + .8, level(floors[-1]) + .8 + h
    for bay, u, w in columns:
        wall.panel(mid + u, bottom, w, top - bottom, SMALL if w < 1 else PANE, .06)
    lo = min(u - w / 2 for _, u, w in columns)
    hi = max(u + w / 2 for _, u, w in columns)
    for floor in floors[:-1]:
        wall.panel(mid + (lo + hi) / 2, level(floor) + .8 + h, hi - lo + .1, RISE - h, BRICK, .13)
    for floor in floors:
        for bay, u, w in columns:
            if occupied(face, floor, bay):
                small = w < 1
                wall.panel(mid + u, level(floor) + (1.15 if small else .8), w,
                           h - .4 if small else h, light_tint(face, floor, bay), .18)


def tiled(m, x0, x1, y0, y1, z, rise, inset, eave=.35):
    """Hipped tile roof with a flat or ridged top."""
    cx, cy, w, d = (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0
    outer = rectangle(cx, cy, w + 2 * eave, d + 2 * eave)
    top = rectangle(cx, cy, max(.12, w - 2 * inset), max(.12, d - 2 * inset))
    m.prism(outer, z, z + rise, TILE, roof=top)
    if m.detail:
        m.box(cx, cy, z - .22, w + .4, d + .4, .22, TRIM, top=False)


def parapet(m, wall, a, b, z, h, wave=True, tint=BRICK):
    """Coping along part of a wall. Up close it steps in a scalloped rhythm."""
    if not m.detail or not wave:
        wall.box((a + b) / 2, z, b - a, .34, h, tint, -.17, TRIM)
        return
    wall.box((a + b) / 2, z, b - a, .34, h * .55, tint, -.17, TRIM)
    n = max(1, round((b - a) / 1.55))
    step = (b - a) / n
    for i in range(n):
        s = a + step * (i + .5)
        wall.box(s, z + h * .55, step * .66, .34, h * .33, tint, -.17, TRIM)
        wall.box(s, z + h * .88, step * .34, .34, h * .24, TRIM, -.17)


def gable(m, wall, half, z, thick=.5):
    """Freestanding curved parapet. half lists (distance, height) from the middle out."""
    mid = wall.length / 2
    if not m.detail:
        half = [half[i] for i in (0, 2, 4, 5)]
    line = [(-u, h) for u, h in half[::-1]] + [(u, h) for u, h in half if u]
    for (u, a), (v, b) in zip(line, line[1:]):
        p, q = mid + u, mid + v
        m.quad(wall.pt(p, z), wall.pt(q, z), wall.pt(q, b), wall.pt(p, a), BRICK)
        m.quad(wall.pt(q, z, -thick), wall.pt(p, z, -thick), wall.pt(p, a, -thick), wall.pt(q, b, -thick), BRICK)
        m.quad(wall.pt(p, a, .06), wall.pt(q, b, .06), wall.pt(q, b, -thick), wall.pt(p, a, -thick), TRIM)
    for e, (u, h) in ((-1, line[0]), (1, line[-1])):
        pts = [wall.pt(mid + u, z), wall.pt(mid + u, z, -thick), wall.pt(mid + u, h, -thick), wall.pt(mid + u, h)]
        m.quad(*(pts if e > 0 else pts[::-1]), BRICK)


def finial(m, x, y, z, h=1.5):
    if not m.detail:
        m.column(x, y, z, .3, h, TRIM, 4, 0)
        return
    m.box(x, y, z, .5, .5, h * .3, TRIM, bottom=False)
    m.column(x, y, z + h * .3, .27, h * .35, TRIM, 6, .3, cap=False)
    m.column(x, y, z + h * .65, .3, h * .35, TRIM, 6, 0)


def arched(m, wall, face, floor, bay, s, z, w, h, out):
    tint = light_tint(face, floor, bay) if occupied(face, floor, bay) else PANE
    wall.arch(s, z, w, h, tint, out, 8 if m.detail else 3)


def balcony(m, wall, s, z, w, depth=1.0):
    """Bracketed terracotta balcony."""
    if not m.detail:
        wall.box(s, z, w, depth, .98, TRIM, depth / 2)
        return
    wall.box(s, z, w, depth, .28, TRIM, depth / 2)
    if m.detail:
        wall.box(s, z - .4, w * .72, depth * .7, .4, STONE, depth * .35)
        wall.box(s, z + 1.0, w, .14, .13, TRIM, depth - .07)
        n = max(4, round(w / .42))
        for i in range(n + 1):
            wall.box(s - w / 2 + .07 + (w - .14) * i / n, z + .28, .13, .13, .72, TRIM, depth - .08)
        for e in (-1, 1):
            wall.box(s + e * (w / 2 - .07), z + .28, .14, depth, .85, TRIM, depth / 2)


def pod(m, wall, s, z, r=.95, h=1.3):
    """Rounded balcony tapering into the wall."""
    x, y = wall.xy(s, .1)
    n = 10 if m.detail else 6
    m.column(x, y, z - h, .16, h, STONE, n, r, cap=False)
    m.column(x, y, z, r, .25 if m.detail else .97, TRIM, n)
    if m.detail:
        m.column(x, y, z + .85, r, .14, TRIM, n)
        for i in range(n):
            m.box(x + r * .9 * cos(tau * i / n), y + r * .9 * sin(tau * i / n), z + .25,
                  .13, .13, .6, TRIM, bottom=False, top=False)


def base(m):
    """Brick over a stone ground storey, tied by two belt courses."""
    ring = rectangle(0, 0, 2 * HALF_X, 2 * HALF_Y)
    for face, wall in enumerate(m.walls(ring)):
        L, mid = wall.length, wall.length / 2
        wall.box(mid, 0, L + .24, .24, 4.7, STONE, .0)
        for z, h in ((4.7, .32), (9.05, .42)):
            wall.box(mid, z, L + .5, .44, h, TRIM, .04)
        if face in (1, 3):
            spots = [s * u for s in (-1, 1) for u, w in WING if w > 1] + [-4.3, 0, 4.3]
        else:
            spots = [-6.05, -3.1, 3.1, 6.05] if face == 0 else [-4.6, 0, 4.6]
        for i, u in enumerate(spots):
            out = .34 if abs(u) < 7 and face in (1, 3) else .15
            on = occupied(face, -2, i)
            tint = light_tint(face, 0, i) if on else PANE
            w = 1.35 if face in (1, 3) else 1.2
            if m.detail:
                wall.arch(mid + u, 5.75, w + .42, 2.9, TRIM, out, 8)
                wall.arch(mid + u, 5.95, w, 2.45, tint, out + .05, 8)
                wall.panel(mid + u, 1.15, w + .1, 2.6, warm("dcb37a") if (i + face) % 5 == 1 else SMALL, out + .03)
            else:
                wall.panel(mid + u, 5.95, w, 2.2, tint, out + .05)
                wall.panel(mid + u, 1.15, w + .1, 2.6, warm("dcb37a") if (i + face) % 5 == 1 else SMALL, out + .03)
    # Main doorway on Spruce Street, kept within the lot.
    front = m.wall(ring[0], ring[1])
    mid = front.length / 2
    front.box(mid, 0, 3.7, .5, 4.95, TRIM, .2)
    front.arch(mid, .1, 2.35, 4.25, warm("e8bb7c"), .5, 10 if m.detail else 4)
    if m.detail:
        for u in (-1.5, 1.5):
            front.box(mid + u, 0, .42, .36, 4.4, STONE, .6)
        front.box(mid, 4.4, 3.9, .6, .4, TRIM, .55)
        for u in (-.58, 0, .58):
            front.box(mid + u, .1, .09, .08, 3.7, IRON, .54)
        front.box(mid, 2.75, 2.3, .08, .12, IRON, .54)
    m.light(*front.xy(mid, 1.0), 3.2, 6, "ffca88")


def long_side(m, wall, face):
    mid = wall.length / 2
    # Regular storeys. The upper two rows of each wing hold the arcade.
    cols = [(i + (20 if s > 0 else 0), s * u, w) for s in (-1, 1) for i, (u, w) in enumerate(WING)]
    storeys(m, wall, face, range(18), cols)
    for floor in (18, 19):
        row(m, wall, face, floor, level(floor) + .8, [c for c in cols if c[0] % 20 in (0, 1, 8, 9)])
    row(m, wall, face, 20, level(20) + .8, [c for c in cols if c[0] % 20 == 9])
    for s in (-1, 1):
        # Paired arched windows above the balustraded string course.
        a, b = 10.6, 28.5
        course = level(18) - .12
        wall.box(mid + s * (a + b) / 2, course, b - a, .75, .3, TRIM, .3)
        wall.box(mid + s * (a + b) / 2, level(20) + .1, b - a, .3, .26, TRIM, .1)
        if m.detail:
            wall.box(mid + s * (a + b) / 2, course + .98, b - a, .12, .12, TRIM, .6)
            for i in range(37):
                wall.box(mid + s * (a + .06 + (b - a - .12) * i / 36), course + .3, .12, .1, .68, TRIM, .6)
            for u in (13.05, 17.35, 21.65, 25.95):
                wall.box(mid + s * u, course + .3, .24, .2, 9.5, GROOVE, .05)
        for i in range(2, 8):
            u = WING[i][0]
            if m.detail:
                wall.arch(mid + s * u, level(18) + .55, 1.62, 5.75, TRIM, .06, 8)
                wall.panel(mid + s * u, level(19) - .45, 1.16, 1.15, SHADE, .1)
            low = occupied(face, 18, i + 20 * (s > 0))
            wall.panel(mid + s * u, level(18) + .8, 1.16, 1.75,
                       light_tint(face, 18, i) if low else PANE, .11)
            arched(m, wall, face, 19, i + 20 * (s > 0), mid + s * u, level(19) + .7, 1.16, 2.35, .11)
        # Twin arched door and its balcony beside the central pavilion.
        for d in (-.68, .68):
            if m.detail:
                wall.arch(mid + s * 8.95 + d, level(20) - .1, 1.32, 3.15, TRIM, .06, 8)
            arched(m, wall, face, 20, 40 + s, mid + s * 8.95 + d, level(20) + .1, .98, 2.7, .11)
        balcony(m, wall, mid + s * 8.95, level(20) - .35, 3.0)
        for u, floor in ((8.9, 17), (29.8, 18)):
            balcony(m, wall, mid + s * u, level(floor) + .4, 1.75, .6)
            if m.detail:
                wall.arch(mid + s * u, level(floor) + .7, 1.62, 2.35, TRIM, .04, 8)
        if m.detail:
            for u in (10.55, 28.5):
                wall.panel(mid + s * u, 9.5, .16, level(18) - 9.6, GROOVE, .03)
            for u in (15.2, 19.5, 23.8):
                wall.panel(mid + s * u, level(20) + 1.5, .46, .5, SMALL, .05)
        # Wing coping, interrupted by the roofed corner belvederes.
        for a, b in ((14.0, 24.2), (28.6, 32.0)):
            lo, hi = sorted((mid + s * a, mid + s * b))
            parapet(m, wall, lo, hi, 76.0, 1.55)


def centre_side(m, wall, face):
    """The six-column middle bay, with three tall arched recesses above it."""
    mid = wall.length / 2
    storeys(m, wall, face, range(24), [(50 + i, u, 1.12) for i, u in enumerate(CORE)])
    for u in (-6.35, -4.3, -2.15, 0, 2.15, 4.3, 6.35):
        wide = u in (-6.35, -2.15, 2.15, 6.35)
        if not wide and not m.detail:
            continue
        wall.box(mid + u, 9.5, .5 if wide else .3, .22, 74.6, BRICK if wide else SHADE, .08)
    if m.detail:
        # Diamond terracotta tapestry between two storeys.
        for i, u in enumerate(CORE):
            for k in range(3):
                z = level(20) + 2.62 + k * .34
                p = [wall.pt(mid + u, z - .3, .1), wall.pt(mid + u + .3, z, .1),
                     wall.pt(mid + u, z + .3, .1), wall.pt(mid + u - .3, z, .1)]
                m.quad(*p, GROOVE)


def crown_side(m, wall, face):
    mid = wall.length / 2
    for j, c in enumerate((-4.3, 0, 4.3)):
        top = 97.7 if j != 1 else 98.9
        for d in CENTRE:
            s = mid + c + d
            wall.arch(s, 85.4, 1.42, top - 85.4, TRIM, .05, 8 if m.detail else 3)
            for k in range(4):
                z = 86.1 + k * 3.05
                bay = 60 + j * 2 + (d > 0)
                on = occupied(face, 25 + k, bay)
                tint = light_tint(face, 25 + k, bay) if on else PANE
                if k == 3:
                    wall.arch(s, z, 1.08, top - z - .2, tint, .11, 8 if m.detail else 3)
                else:
                    wall.panel(s, z, 1.08, 1.75, tint, .11)
                    if m.detail:
                        for q in (0, .55):
                            m.tri(wall.pt(s - .45, z + 1.95 + q, .1), wall.pt(s + .45, z + 1.95 + q, .1),
                                  wall.pt(s, z + 2.45 + q, .1), GROOVE)
        pod(m, wall, mid + c, 85.0, .95, 1.9)
    for u in (-6.45, -2.15, 2.15, 6.45):
        wall.box(mid + u, 85, .62, .5, 15.4 if abs(u) > 3 else 17.6, BRICK, .1, TRIM)
    # Curved gable, rising between the finials.
    gable(m, wall, [(0, 104.0), (1.3, 103.8), (2.2, 103.3), (3.2, 102.6), (4.5, 101.7), (6.6, 101.1)], 100.1)
    pod(m, wall, mid, 100.9, 1.05, 1.5)
    for u in (-6.45, 6.45):
        finial(m, *wall.xy(mid + u, -.2), 101.0, 1.7)
    for u in (-2.15, 2.15):
        finial(m, *wall.xy(mid + u, -.1), 102.6, 1.5)


def end_side(m, wall, face):
    """Short facade: four grouped columns between two quieter outer bays."""
    mid = wall.length / 2
    inner = [(70 + i, u, 1.12) for i, u in enumerate(NARROW)]
    storeys(m, wall, face, range(20), [(68, -6.0, 1.2), *inner, (69, 6.0, 1.2)])
    row(m, wall, face, 20, level(20) + .8, inner)
    for u in (-4.65, -2.3, 0, 2.3, 4.65):
        wall.box(mid + u, 9.5, .3, .2, 73.2, SHADE, .06)
    for s in (-1, 1):
        lo, hi = sorted((mid + s * 4.85, mid + s * HALF_X))
        parapet(m, wall, lo, hi, 76.0, 1.5)
        if m.detail:
            x, y = wall.xy(mid + s * 5.35, -.17)
            for r, z in ((.75, 77.9), (.5, 78.9)):
                m.beam((*wall.xy(mid + s * 5.35, .02), z), (*wall.xy(mid + s * 5.35, -.34), z), r, TRIM, 10)


def pylon(m, s):
    """Raised end pavilion and planted terrace behind it. s is -1 north, 1 south."""
    cy = s * 27.45
    m.box(0, cy, 76, 9.7, 9.1, 8.1, BRICK, top=DECK, bottom=False)
    ring = rectangle(0, cy, 9.7, 9.1)
    for j, wall in enumerate(m.walls(ring)):
        outer = j == (0 if s < 0 else 2)
        inner = j == (2 if s < 0 else 0)
        L = wall.length
        if inner:
            continue
        if outer:
            for floor in (21, 22):
                row(m, wall, 0 if s < 0 else 2, floor, level(floor) + .8,
                    [(70 + i, u, 1.12) for i, u in enumerate(NARROW)])
            # Niche, small round balcony and a rounded gable over Spruce Street.
            parapet(m, wall, 0, L, 84.1, 1.3, False)
            gable(m, wall, [(0, 88.4), (1.2, 88.1), (2.0, 87.4), (2.6, 86.6), (3.6, 85.8), (4.8, 85.5)], 85.0)
            wall.box(L / 2, 83.9, 2.3, .3, 3.3, TRIM, .12)
            wall.arch(L / 2, 84.1, 1.3, 2.6, glass("2f2b2a"), .32, 8 if m.detail else 4)
            pod(m, wall, L / 2, 83.7, 1.2, 1.9)
            for u in (-2.3, 2.3):
                wall.box(L / 2 + u, 76, .5, .3, 11.8, BRICK, .05, TRIM)
                finial(m, *wall.xy(L / 2 + u, -.1), 87.8, 1.2)
        else:
            parapet(m, wall, 0, L, 84.1, 1.45)
            row(m, wall, 4 + j, 22, level(22) + 1.2, [(80, s * (2.9 if j == 1 else -2.9), 1.1)])
    # Tile belvedere behind the gable.
    m.box(0, s * 30.05, 84.1, 5.2, 2.8, 2.7, BRICK, top=False, bottom=False)
    tiled(m, -2.6, 2.6, s * 30.05 - 1.4, s * 30.05 + 1.4, 86.8, 1.7, 1.3, .25)
    if m.detail:
        for x in (-3.9, 3.9):
            m.box(x, s * 25.4, 84.1, .8, 3.2, .55, TRIM)
            for k in range(4):
                m.ellipsoid(x, s * (24.2 + .8 * k), 85.0, .5, .5, .55, leaf("66794a"), 6, 4)


def belvederes(m):
    """Small tile-roofed lookouts at both ends of every wing."""
    for sx in (-1, 1):
        for y, d in ((26.4, 4.4), (11.75, 4.5)):
            for sy in (-1, 1):
                x = sx * 6.1
                m.box(x, sy * y, 76, 2.5, d, 4.1, BRICK, top=False, bottom=False)
                tiled(m, x - 1.25, x + 1.25, sy * y - d / 2, sy * y + d / 2, 80.1, 1.35, 1.0)
                wx = sx * HALF_X
                a, b = (wx, sy * y - d / 2), (wx, sy * y + d / 2)
                wall = m.wall(a, b) if sx > 0 else m.wall(b, a)
                wall.panel(d / 2, 77.4, 1.7, 1.95, glass("322b27"), .05)
                if m.detail:
                    wall.box(d / 2, 77.2, 2.1, .3, .2, TRIM, .1)


def upper_block(m, s):
    """Stepped roof rooms between the end terrace and the central crown."""
    # Tiled loggia at 92 m.
    y = s * 20.2
    m.box(-.15, y, 76, 11.1, 5.4, 13.9, BRICK, top=False, bottom=False)
    m.prism(rectangle(-.15, y, 11.7, 6.0), 89.9, 91.75, TILE, cap=DECK,
            roof=rectangle(-.15, y, 7.4, 2.2))
    # Taller plain block, offset to the west as measured.
    y = s * 14.4
    m.box(-.05, y, 76, 9.7, 6.3, 15.0, BRICK, top=DECK, bottom=False)
    m.box(5.85, y, 76, 2.1, 6.0, 14.1, BRICK, top=TILE, bottom=False)
    for x in (-4.75, 4.65):
        m.box(x, y, 91.0, .3, 6.3, 1.25, TRIM)
    # Projecting shed roof over the wing terrace.
    for sx in (-1, 1):
        x = sx * 6.15
        m.box(x, s * 20.2, 76, 1.7, 4.6, 7.6, BRICK, top=False, bottom=False)
        tiled(m, x - .85, x + .85, s * 20.2 - 2.3, s * 20.2 + 2.3, 83.6, .9, .7, .3)
        wx = sx * 7.0
        a, b = (wx, s * 20.2 - 2.3), (wx, s * 20.2 + 2.3)
        wall = m.wall(a, b) if sx > 0 else m.wall(b, a)
        row(m, wall, 8 + sx, 22, 79.2, [(90, -1.1, 1.1), (91, 1.1, 1.1)])
        x = 5.4 if sx > 0 else -5.7
        a, b = (x, s * 20.2 - 2.7), (x, s * 20.2 + 2.7)
        wall = m.wall(a, b) if sx > 0 else m.wall(b, a)
        for i in range(4):
            wall.panel(2.7 + (i - 1.5) * 1.22, 87.6, .92, 1.7,
                       light_tint(sx, 26, i) if occupied(8 + sx, 26, i + 7 * (s > 0)) else PANE, .05)
        if m.detail:
            wall.box(2.7, 87.2, 5.2, .3, .22, TRIM, .1)
        x = 6.9 if sx > 0 else -4.9
        a, b = (x, s * 14.4 - 3), (x, s * 14.4 + 3)
        wall = m.wall(a, b) if sx > 0 else m.wall(b, a)
        for floor, z in ((25, 82.6), (26, 86.6)):
            row(m, wall, 8 + sx, floor, z, [(94, -.9, 1.1), (95, 1.0, 1.1)])
    # Sloped tile apron against the crown, between its scroll buttresses.
    y0, y1 = s * 7.3, s * 11.6
    a, b = min(y0, y1), max(y0, y1)
    m.box(0, (a + b) / 2, 76, 10.4, b - a, 17.9, BRICK, top=False, bottom=False)
    lo, hi = (a, b) if s > 0 else (b, a)
    p = [(-5.2, hi, 93.9), (5.2, hi, 93.9), (5.2, lo, 95.6), (-5.2, lo, 95.6)]
    m.quad(*(p if s < 0 else p[::-1]), TILE)
    for sx in (-1, 1):
        m.box(sx * 4.6, s * 9.0, 90, 1.5, 3.3, 8.0, BRICK, top=TRIM, bottom=False)
        m.box(sx * 4.6, s * 8.2, 98, 1.5, 1.7, 3.3, STONE, top=TRIM, bottom=False)
        m.dome(sx * 4.6, s * 8.2, 101.3, .62, .5, TRIM, 8, 3 if m.detail else 1)
        m.box(sx * 6.05, s * 8.45, 76, 1.8, 1.9, 16.8, BRICK, top=TRIM, bottom=False)
        if m.detail:
            m.beam((sx * 6.98, s * 8.45, 92.9), (sx * 5.2, s * 8.45, 92.9), .75, TRIM, 10)
    a, b = (-3.7, s * 7.55), (3.7, s * 7.55)
    wall = m.wall(a, b) if s < 0 else m.wall(b, a)
    for i, u in enumerate((-2.2, 0, 2.2)):
        arched(m, wall, 0 if s < 0 else 2, 29, i, 3.7 + u, 96.5, 1.35, 2.1, .06)
    if m.detail:
        wall.box(3.7, 99.7, 7.2, .5, .35, TRIM, .1)


def lantern(m):
    """Octagonal penthouse, ribbed tile dome and terracotta cap."""
    phase = pi / 8
    drum = circle(0, 0, 4.85, 8, phase)
    m.prism(drum, 100.1, 107.0, BRICK, cap=False)
    for j, wall in enumerate(m.walls(drum)):
        mid = wall.length / 2
        if m.detail:
            wall.arch(mid, 101.3, 2.05, 4.1, TRIM, .05, 10)
            wall.panel(mid, 105.95, .5, .5, SMALL, .07)
        arched(m, wall, j, 31, 5, mid, 101.45, 1.65, 3.75, .1)
        if m.detail:
            for u in (-.28, .28):
                wall.panel(mid + u, 101.45, .06, 3.4, TRIM, .13)
            wall.panel(mid, 103.3, 1.6, .07, TRIM, .13)
    for x, y in drum:
        a = 1.03
        m.box(x * a, y * a, 100.1, .85, .85, 5.9, BRICK, pi / 8, TRIM, False)
        if m.detail:
            m.column(x * a, y * a, 106, .5, 1.0, TRIM, 6, .22)
    m.column(0, 0, 106.8, 5.12, .4, TRIM, 8, phase=phase)
    profile = [(5.0, 107.2), (4.55, 108.0), (3.85, 109.0), (2.95, 110.05), (1.95, 110.8), (1.3, 111.15)]
    if not m.detail:
        profile = [profile[i] for i in (0, 2, 3, 5)]
    for (r1, z1), (r2, z2) in zip(profile, profile[1:]):
        m.column(0, 0, z1, r1, z2 - z1, DOME, 8, r2, False, phase)
    if m.detail:
        for i in range(8):
            a = phase + tau * i / 8
            m.rail([(r * cos(a), r * sin(a), z + .03) for r, z in profile], .1, TILE, 4)
    m.column(0, 0, 111.1, 1.32, 1.9, STONE, 8, 1.05, False, phase)
    m.column(0, 0, 113.0, 1.16, .56, IRON, 8, .9, phase=phase)
    if m.detail:
        for z in (111.6, 112.2):
            m.column(0, 0, z, 1.36, .12, TRIM, 8, phase=phase)
    for y, top in ((-4.7, 115.3), (4.7, 113.8)):
        m.wire((6.2, y, 100.6), (6.2, y, top), .06, IRON)
    if m.detail:
        for y in (-4.7, 4.7):
            m.wire((6.2, y, 103.2), (4.6, y * .7, 104.2), .04, IRON)
    for a in range(0, 8, 2):
        t = tau * a / 8
        m.light(5.6 * cos(t), 5.6 * sin(t), 101.4, 5.5, "ffc27c")


def build(m):
    body = rectangle(0, 0, 2 * HALF_X, 2 * HALF_Y)
    m.prism(body, 0, 76.0, BRICK, cap=DECK)
    base(m)
    walls = m.walls(body)
    for face, wall in enumerate(walls):
        (end_side if face in (0, 2) else long_side)(m, wall, face)
    # The middle bay stands slightly proud, then steps back at 85 m.
    m.box(0, 0, 9.4, 15.1, 13.6, 75.6, BRICK, top=TRIM, bottom=False)
    m.box(0, 0, 0, 15.2, 13.6, 4.7, STONE, top=False, bottom=False)
    m.box(0, 0, 4.7, 15.1, 13.6, 4.7, BRICK, top=False, bottom=False)
    for z, h in ((4.7, .32), (9.05, .42)):
        m.box(0, 0, z, 15.56, 13.9, h, TRIM, bottom=m.detail)
    m.box(0, 0, 85, 13.9, 14.6, 15.1, BRICK, top=DECK, bottom=False)
    for face, (x, sign) in {1: (7.55, 1), 3: (-7.55, -1)}.items():
        wall = m.wall((x, -6.8 * sign), (x, 6.8 * sign))
        centre_side(m, wall, face)
        x = 6.95 * sign
        crown_side(m, m.wall((x, -7.3 * sign), (x, 7.3 * sign)), face)
    for s in (-1, 1):
        pylon(m, s)
        upper_block(m, s)
    belvederes(m)
    lantern(m)
