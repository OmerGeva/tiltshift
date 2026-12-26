"""King's Cross station. The Euston Road front is on the negative Y side."""

from math import atan2, cos, hypot, pi, sin

from art import brick, circle, curtain, glass, metal, pavers, shingle, warm, washed

# The curved concourse meets the western range along one straight line.
CX, CY, R = -52.7, 83.0, 60.0


def arc(r, n, start=pi / 2, end=3 * pi / 2):
    return [
        (CX + r * cos(start + (end - start) * i / n), CY + r * sin(start + (end - start) * i / n))
        for i in range(n + 1)
    ]


SHELL = [(-42.3, 0), (42.3, 0), (42.3, 12.9), (49.9, 12.9), (49.9, 256.5), (-53.4, 256.5), (-81, 143)]

PLACE = dict(
    name="King's Cross Station",
    at=[-0.1234103, 51.5308563],
    angle=-2.6,
    view=[-12, 74, 8, 17.4, 57, -24],
    replace=[SHELL + arc(R, 20, 2.07) + [(-52.7, 9.4), (-42.3, 9.4)]],
    lot=dict(
        ground=[(-43.3, -9.5), (43.3, -9.5), (43.3, 11.9), (50.9, 11.9), (50.9, 257.5), (-54.4, 257.5), (-82, 143)]
        + arc(R + 1, 20, 2.07)
        + [(-53.7, 8.4), (-43.3, 8.4)],
        surface="plaza",
    ),
)

STOCK = brick("c5a26c")
SIDE = brick("b39263")
REVEAL = washed("b9853f")
STONE = "d5bd8c"
SLATE = shingle("565b66")
LEAD = "858b90"
IRON = "39434d"
PANE = glass("33434f")
ROOM = warm("8b8268")
FRAME = "e4ded0"
WHITE = "e4e7e7"
SKY = glass("a3b2b1")

GROUND = 7.2  # string course over the entrance storey
PARAPET = 22.0
SPAN = 32.0  # published train shed width, 105 ft
CROWN = 21.64  # published train shed height, 71 ft
START, END = 5.6, 249.5  # published length, 800 ft
SPRING = 8.2


def lamp(i, j, face):
    """The same rooms are occupied at both detail levels."""
    return (i * 37 + j * 59 + face * 23 + i * i * j * 7) % 11 < 2


def opening(m, wall, s, z, w, h, light=False, arched=False, bars=2):
    """A white sash window, with a low segmental head up close."""
    pane = ROOM if light else PANE
    if m.detail or w > 2.5:
        wall.panel(s, z - 0.12, w + 0.34, h + 0.28, FRAME, 0.05)
    wall.panel(s, z, w, h, pane, 0.1)
    if m.detail:
        for i in range(1, bars + 1):
            wall.panel(s - w / 2 + w * i / (bars + 1), z, 0.13, h, FRAME, 0.14)
        wall.panel(s, z + h * 0.56, w, 0.1, FRAME, 0.15)
        if arched:
            a, b = s - w / 2 - 0.17, s + w / 2 + 0.17
            top = z + h + 0.16
            m.tri(wall.pt(a, top, 0.05), wall.pt(b, top, 0.05), wall.pt(s, top + 0.42, 0.05), FRAME)


def lunette(m, wall, s, z, r, tint, frame=FRAME):
    n = 8 if m.detail else 4
    for radius, paint, out in ((r + 0.24, frame, 0.05), (r, tint, 0.1))[0 if m.detail else 1 :]:
        for i in range(n):
            a, b = (
                wall.pt(s + radius * cos(pi * k / n), z + radius * sin(pi * k / n), out) for k in (i, i + 1)
            )
            m.tri(wall.pt(s, z, out), a, b, paint)


def hip(m, w, s, e, n, z, top, tint=SLATE, inset=None):
    """A hipped roof with its ridge on the long axis."""
    d = (e - w) / 2 if inset is None else inset
    x = (w + e) / 2
    a, b = (x, s + d, top), (x, n - d, top)
    m.tri((w, s, z), (e, s, z), a, tint)
    m.tri((e, n, z), (w, n, z), b, tint)
    m.quad((e, s, z), (e, n, z), b, a, tint)
    m.quad((w, n, z), (w, s, z), a, b, tint)


def chimney(m, x, y, z, h, w=1.0, d=2.2):
    m.box(x, y, z, w, d, h, SIDE, bottom=False)
    if m.detail:
        m.box(x, y, z + h, w + 0.25, d + 0.25, 0.22, STONE)
        for dy in (-0.6, 0, 0.6):
            m.column(x, y + dy, z + h + 0.22, 0.19, 0.6, "a8754f", 6)


def great_arch(m, x):
    """Masonry around one recessed opening, then its glazed screen."""
    n = 28 if m.detail else 14
    rise = GROUND + 0.5
    orders = [(13.3, 0.0), (12.45, 0.65), (11.6, 1.3), (10.75, 1.95)]
    if not m.detail:
        orders = [(13.3, 0.0), (12.0, 1.0), (10.75, 1.95)]

    def at(r, k, y):
        return (x - r * cos(pi * k / n), y, rise + r * sin(pi * k / n))

    for k in range(n):
        a, b = at(13.3, k, 0), at(13.3, k + 1, 0)
        m.quad(a, b, (b[0], 0, PARAPET), (a[0], 0, PARAPET), STOCK)
        for (r, y), (r2, y2) in zip(orders, orders[1:]):
            m.quad(at(r, k + 1, y), at(r, k, y), at(r, k, y2), at(r, k + 1, y2), REVEAL)
            m.quad(at(r2, k, y2), at(r2, k + 1, y2), at(r, k + 1, y2), at(r, k, y2), REVEAL)
        m.tri((x, 2.5, rise), at(10.75, k + 1, 2.5), at(10.75, k, 2.5), PANE)
        m.quad(at(10.75, k + 1, 1.95), at(10.75, k, 1.95), at(10.75, k, 2.5), at(10.75, k + 1, 2.5), IRON)
    # Strong uprights carry the glass. Finer glazing bars appear close up.
    for i in range(-3, 4) if m.detail else (-2, 0, 2):
        dx = i * 2.72
        h = (10.75**2 - dx**2) ** 0.5
        m.box(x + dx, 2.36, rise, 0.3, 0.22, h - 0.05, IRON, bottom=False)
    for z in (3.1, 6.2, 8.9) if m.detail else (3.1, 6.2):
        half = (10.75**2 - z**2) ** 0.5
        m.box(x, 2.38, rise + z, half * 2, 0.15, 0.17, IRON)
    if m.detail:
        for i in range(-7, 8):
            dx = i * 1.36
            if i % 2:
                h = (10.75**2 - dx**2) ** 0.5
                m.box(x + dx, 2.42, rise, 0.09, 0.08, h - 0.05, IRON, bottom=False, top=False)
        for z in (1.03, 2.06, 4.13, 5.16, 7.1, 8.0):
            half = (10.75**2 - z**2) ** 0.5
            m.box(x, 2.43, rise + z, half * 2, 0.06, 0.08, IRON)


def clock(m, wall):
    """An original plain dial with simple hour marks."""
    n = 24 if m.detail else 10
    s, z, r = wall.length / 2, 28.25, 1.62

    def at(a, d, out):
        return wall.pt(s + d * sin(a), z + d * cos(a), out)

    for i in range(n):
        a, b = 2 * pi * i / n, 2 * pi * (i + 1) / n
        m.tri(at(0, 0, 0.1), at(b, r + 0.24, 0.1), at(a, r + 0.24, 0.1), STONE)
        m.tri(at(0, 0, 0.16), at(b, r, 0.16), at(a, r, 0.16), washed("fff4d9"))

    def hand(a, near, far, w, out):
        u, v = w * cos(a), -w * sin(a)

        def p(d, k):
            return wall.pt(s + d * sin(a) + k * u, z + d * cos(a) + k * v, out)

        m.quad(p(near, -1), p(near, 1), p(far, 1), p(far, -1), "26303a")

    hand(2 * pi * (10 + 9 / 60) / 12, -0.2, 0.86, 0.1, 0.24)
    hand(2 * pi * 9 / 60, -0.25, 1.28, 0.07, 0.27)
    if m.detail:
        for i in range(12):
            hand(2 * pi * i / 12, 1.12, 1.48, 0.065, 0.21)


def tower(m):
    # The shaft narrows in one step below the clock stage.
    m.box(0, 3.0, 0, 7.4, 7.6, 23.6, STOCK, top=STONE, bottom=False)
    m.box(0, 3.0, 23.6, 7.9, 8.1, 0.55, STONE)
    m.prism(
        [(-3.7, -0.8), (3.7, -0.8), (3.7, 6.8), (-3.7, 6.8)],
        24.15,
        25.3,
        STONE,
        roof=[(-2.8, 0.2), (2.8, 0.2), (2.8, 5.8), (-2.8, 5.8)],
    )
    m.box(0, 3.0, 25.3, 5.4, 5.4, 5.6, STOCK, top=False, bottom=False)
    ring = [(-2.7, 0.3), (2.7, 0.3), (2.7, 5.7), (-2.7, 5.7)]
    for wall in m.walls(ring):
        clock(m, wall)
        if m.detail:
            for i in range(7):
                wall.box(0.35 + i * 0.783, 30.35, 0.3, 0.75, 0.7, STONE, 0.3)
    m.box(0, 3.0, 30.9, 6.3, 6.3, 0.32, STONE)
    m.box(0, 3.0, 31.22, 7.3, 7.3, 0.3, "4b5058")
    m.prism(
        [(-3.65, -0.65), (3.65, -0.65), (3.65, 6.65), (-3.65, 6.65)],
        31.52,
        34.1,
        SLATE,
        roof=[(-0.3, 2.7), (0.3, 2.7), (0.3, 3.3), (-0.3, 3.3)],
    )
    # Plain vane. Its compass letters are left out.
    m.column(0, 3.0, 34.1, 0.3, 0.9, IRON, 6, 0.09)
    m.column(0, 3.0, 35.0, 0.07, 3.0, IRON, 5)
    m.box(0, 3.0, 36.2, 1.5, 0.08, 0.1, IRON)
    m.box(0, 3.0, 36.2, 0.08, 1.5, 0.1, IRON)
    m.box(0.1, 3.0, 37.35, 1.7, 0.08, 0.18, metal("b99a55"))
    m.box(0.8, 3.0, 37.2, 0.45, 0.08, 0.48, metal("b99a55"))
    front = m.wall((-3.7, -0.8), (3.7, -0.8))
    front.arch(3.7, 11.0, 1.15, 6.4, STONE, 0.05, 6)
    front.arch(3.7, 11.2, 0.8, 6.0, "303640", 0.1, 6)
    front.panel(3.7, 20.4, 0.24, 2.0, "4e4636", 0.05)
    front.arch(3.7, 0, 3.4, 6.3, STONE, 0.05, 8)
    front.arch(3.7, 0, 2.5, 5.7, "2d333a", 0.1, 8)


def screen(m):
    """The brick front, with its two arches and three towers."""
    for x in (-16.9, 16.9):
        great_arch(m, x)
        # Solid brick below the string course.
        wall = m.wall((x - 13.3, -0.35), (x + 13.3, -0.35))
        m.box(x, 1.1, 0, 26.7, 2.9, GROUND + 0.1, STOCK, bottom=False)
        m.box(x, 1.0, GROUND + 0.1, 26.8, 3.4, 0.38, STONE)
        for i in range(3):
            s = 13.3 + (i - 1) * 8.5
            if m.detail:
                wall.arch(s, 0, 5.8, 6.2, STONE, 0.04, 8)
            wall.arch(s, 0, 5.1, 5.8, PANE, 0.08, 8 if m.detail else 5)
            for k in range(4):
                wall.panel(s + (k - 1.5) * 1.27, 0.1, 1.06, 2.75, ROOM if (i + k) % 3 else PANE, 0.13)
        m.quad(
            (x - 13.3, 5.4, 7), (x - 13.3, 5.4, PARAPET), (x + 13.3, 5.4, PARAPET), (x + 13.3, 5.4, 7), SIDE
        )
        m.box(x, 2.7, PARAPET, 26.8, 5.8, 0.4, STONE)
        m.box(x, 0, PARAPET - 1.25, 26.6, 0.4, 0.24, STONE)
    for side in (-1, 1):
        x = side * 34.2
        m.box(x, 3.6, 0, 8.1, 8.6, 23.7, STOCK, bottom=False)
        m.box(x, 3.6, GROUND + 0.1, 8.5, 9.0, 0.4, STONE)
        m.box(x, 3.6, 22.4, 8.5, 9.0, 0.28, STONE)
        m.box(x, 3.6, 23.7, 8.6, 9.1, 0.55, STONE)
        wall = m.wall((x - 4.05, -0.7), (x + 4.05, -0.7))
        wall.arch(4.05, 10.4, 1.2, 5.6, STONE, 0.05, 6)
        wall.arch(4.05, 10.6, 0.8, 5.2, "303640", 0.1, 6)
        wall.arch(4.05, 0, 3.4, 5.7, STONE, 0.05, 6)
        wall.arch(4.05, 0, 2.7, 5.3, PANE, 0.1, 6)
        m.column(x, 3.6, 24.2, 0.09, 9.2, "dfe2e2", 6)
        m.box(x + 0.95, 3.6, 31.6, 1.8, 0.05, 1.1, "8d3a3d")
        # Low flank walls join the screen to the two side ranges.
        m.box(side * 40.25, 7.6, 0, 4.1, 11, 9.5, SIDE, top=LEAD, bottom=False)
    m.box(0, 4.4, 0, 7.3, 3.2, PARAPET, SIDE, bottom=False)
    tower(m)
    # The square's low steel canopies stop at the central doorway.
    for side in (-1, 1):
        x = side * 19.3
        m.box(x, -4.7, 4.35, 31, 7.6, 0.28, IRON)
        for i in range(5):
            m.column(x + (i - 2) * 7, -7.2, 0, 0.13, 4.35, IRON, 6 if m.detail else 3, cap=False)
        if m.detail:
            for i in range(16):
                m.box(x - 15 + i * 2, -4.7, 4.63, 0.13, 7.5, 0.16, "687681")
        for i in range(3):
            m.light(x + (i - 1) * 9, -4, 0.6, 3.4, "ffd6a0")


def sheds(m):
    """Twin barrels. Opaque lower slopes, terraces of glass, solar crown."""
    # Fractions of the half circle, with a paint for the strip above each.
    marks = [0, 0.13, 0.25, 0.28, 0.35, 0.38, 0.45, 0.5]
    paints = [LEAD, "737a80", "c5c8c4", glass("74838a"), "c5c8c4", glass("263648"), glass("263648")]
    if not m.detail:
        marks = [0, 0.25, 0.28, 0.38, 0.45, 0.5]
        paints = ["7d8489", "c5c8c4", glass("74838a"), glass("263648"), glass("263648")]
    h = CROWN - 0.44 - SPRING

    def rib(t, x, y, lift=0.0):
        return (x - (SPAN / 2 + lift) * cos(pi * t), y, SPRING + (h + lift) * sin(pi * t))

    for x in (-16.9, 16.9):
        for a, b, paint in zip(marks, marks[1:], paints):
            for lo, hi in ((a, b), (1 - b, 1 - a)):
                m.quad(rib(lo, x, START), rib(hi, x, START), rib(hi, x, END), rib(lo, x, END), paint)
        # The shallow lantern follows the ridge almost to both ends.
        m.box(x, (START + END) / 2, CROWN - 0.55, 1.7, END - START - 8, 0.55, "c5c8c4", bottom=False)
        for t in (0.265, 0.365, 0.635, 0.735):
            px, _, pz = rib(t, x, 0)
            m.box(px, (START + END) / 2, pz, 0.5, END - START, 0.32, "b3b8b7", bottom=False)
        if m.detail:
            ribs = 40
            steps = [0.02, 0.14, 0.26, 0.38, 0.49]
            for i in range(1, ribs):
                y = START + (END - START) * i / ribs
                for a, b in zip(steps, steps[1:]):
                    for lo, hi in ((a, b), (1 - b, 1 - a)):
                        p, q = rib(lo, x, y - 0.12, 0.07), rib(hi, x, y - 0.12, 0.07)
                        m.quad(p, q, (q[0], y + 0.12, q[2]), (p[0], y + 0.12, p[2]), "a4acae")
        north_gable(m, x, rib)
    # The central valley, outer gutters and walls stay below the vaults.
    m.box(0, (6.4 + END) / 2, 0, 1.9, END - 6.4, SPRING + 0.35, SIDE, top="6d7378", bottom=False)
    for side in (-1, 1):
        m.box(side * 35.5, (13 + END) / 2, 0, 5.2, END - 13, SPRING + 0.4, SIDE, top=LEAD, bottom=False)
        m.box(side * 35.3, 158, SPRING + 0.4, 2.6, 170, 0.9, "d9dcda", bottom=False)
    # Covered bridge plant breaks the valley at midspan.
    m.box(0, 132, SPRING + 0.3, 7, 9, 3.6, "9b6a5a", top="8f6257", bottom=False)
    # Platforms remain visible at the open throat.
    for x in (-29.5, -17, -4.5, 5, 17, 29.5) if m.detail else ():
        m.box(x, 246.5, 0, 5.2, 19, 0.95, "b2aea4", bottom=False)


def north_gable(m, x, rib):
    n = 20 if m.detail else 10
    for i in range(n):
        a, b = rib(i / n, x, END), rib((i + 1) / n, x, END)
        m.tri((x, END, SPRING), b, a, glass("5d7684"))
        lo, hi = rib(i / n, x, END + 0.14, -0.8), rib((i + 1) / n, x, END + 0.14, -0.8)
        a, b = rib(i / n, x, END + 0.14, 0.1), rib((i + 1) / n, x, END + 0.14, 0.1)
        m.quad(a, lo, hi, b, "c9ced0")
    m.box(x, END + 0.15, SPRING - 1.1, SPAN, 0.4, 1.3, "c9ced0")
    # A dark return stands for the unmodeled platform interior.
    m.quad((x + 16, 238, 0), (x - 16, 238, 0), (x - 16, 238, SPRING), (x + 16, 238, SPRING), "2c3338")
    m.quad((x - 16, 238, SPRING - 0.1), (x - 16, END, SPRING - 0.1), (x + 16, END, SPRING - 0.1), (x + 16, 238, SPRING - 0.1), "4a5357")
    for i in range(-3, 4):
        dx = i * 4
        t = (1 - (dx / (SPAN / 2)) ** 2) ** 0.5 * (CROWN - 0.44 - SPRING)
        m.box(x + dx, END + 0.12, SPRING, 0.22, 0.16, t - 0.4, "c9ced0", bottom=False)
    for dx in (-10, 10):
        m.light(x + dx, 245, 5.5, 8, "ffd9a6")


def east_range(m):
    w, e, s, n, eave = 38.0, 49.9, 12.9, 256.3, 15.6
    m.box((w + e) / 2, (s + n) / 2, 0, e - w, n - s, eave, SIDE, top=LEAD, bottom=False)
    m.box((w + e) / 2, (s + n) / 2, eave, e - w + 0.5, n - s + 0.5, 0.45, STONE, top=LEAD)
    # Separate slate roofs leave the rooftop plant courts open.
    for a, b in ((s, 58), (74, 142), (150, 212), (220, n)):
        hip(m, w + 0.4, a + 0.4, e - 0.4, b - 0.4, eave + 0.45, 19.3)
        for i in range(int((b - a) // 17)):
            chimney(m, 41.4 if i % 2 else 46.5, a + 11 + i * 16, 16.4, 3.9)
    for y in (64, 146, 216):
        m.box(44, y, eave + 0.45, 4.6, 5.2, 1.5, "b9bdbd", bottom=False)
        if m.detail:
            for dy in (-1.3, 1.3):
                m.column(44, y + dy, eave + 1.95, 0.8, 0.3, "687078", 10)
    street = m.wall((e, s), (e, n))
    bays = 46
    for z in (5.75, 10.45):
        street.box(street.length / 2, z, street.length, 0.3, 0.26, STONE, 0.1)
    for i in range(bays):
        t = street.length * (i + 0.5) / bays
        for j, z in enumerate((6.75, 11.35)):
            opening(m, street, t, z, 2.9, 2.35, lamp(i, j, 1), True)
        if i % 9 == 4:
            street.arch(t, 0, 3.4, 4.7, "3a3b3c", 0.08, 6)
        else:
            lunette(m, street, t, 2.75, 1.4, ROOM if lamp(i, 4, 1) else PANE)
        if m.detail:
            street.panel(t + street.length / bays / 2, 0, 0.55, eave, STOCK, 0.03)
    # The south pavilion holds the former cab arch.
    front = m.wall((w, s), (e, s))
    front.arch(6.2, 0, 7.0, 8.3, STONE, 0.05, 10)
    front.arch(6.2, 0, 5.8, 7.6, "4c4435", 0.1, 10)
    front.panel(6.2, 0.1, 5.6, 4.1, ROOM, 0.14)
    if m.detail:
        for i in range(1, 7):
            a = pi * i / 7
            m.beam(front.pt(6.2, 4.7, 0.2), front.pt(6.2 + 2.8 * cos(a), 4.7 + 2.8 * sin(a), 0.2), 0.06, FRAME, 4)
        for i in range(3):
            front.panel(6.2 + (i - 1) * 1.4, 0.1, 0.1, 4.1, IRON, 0.18)
    front.box(6, 10.3, 11.9, 0.7, 0.5, STONE, 0.2)
    for i in range(3):
        opening(m, front, 2.8 + i * 3.3, 11.6, 2.0, 2.3, i == 1)
    back = m.wall((e, n), (w, n))
    for j, z in enumerate((2.2, 6.75, 11.35)):
        for i in range(3):
            opening(m, back, 2.2 + i * 3.7, z, 1.6, 2.2, lamp(i, j, 2))


def west_range(m):
    w, e, eave = -52.7, -38.0, 15.4
    # The office building, taller booking hall and long rear offices.
    parts = [(9.4, 62, eave), (62, 96, 17.4), (96, 250, eave)]
    for s, n, top in parts:
        m.box((w + e) / 2, (s + n) / 2, 0, e - w, n - s, top, SIDE, top=LEAD, bottom=False)
        m.box((w + e) / 2, (s + n) / 2, top, e - w + 0.45, n - s + 0.1, 0.42, STONE, top=LEAD)
    for s, n in ((9.4, 62), (96, 150), (150, 200), (200, 250)):
        hip(m, w + 0.3, s + 0.3, e - 0.3, n - 0.3, eave + 0.42, 19.6)
        for i in range(int((n - s) // 12)):
            chimney(m, -49.4 if i % 2 else -41.3, s + 7 + i * 12, 16.7, 3.9)
    # Services sit in the booking hall's flat roof well.
    m.box(-45.3, 79, 17.82, 10.5, 27, 0.3, "777e82", bottom=False)
    for x in (-48, -42.8):
        m.box(x, 79, 18.1, 2.5, 22, 1.2, "c0c4c4", bottom=False)
        if m.detail:
            for i in range(9):
                m.column(x, 70 + i * 2.25, 19.3, 0.75, 0.2, "687078", 8)
    front = m.wall((w, 9.4), (e, 9.4))
    for z in (5.3, 10.5):
        front.box(7.3, z, 14.7, 0.45, 0.3, STONE, 0.12)
    for i in range(3):
        t = 2.5 + i * 4.0
        opening(m, front, t, 1.0, 1.9, 3.1, i != 1)
        opening(m, front, t, 6.6, 2.0, 2.8, i == 1, True)
        opening(m, front, t, 11.6, 2.0, 2.2, False, True)
    # Only the upper floors rise above the concourse shell.
    side = m.wall((w, 250), (w, 9.4))
    for i in range(48):
        t = 2.5 + i * 5.0
        y = 250 - t
        hidden = abs(y - CY) < 59
        if 60 < y < 98:
            continue
        if not hidden:
            opening(m, side, t, 7.9, 1.6, 2.3, lamp(i, 1, 3))
        if abs(y - CY) > 34:
            opening(m, side, t, 11.9, 1.6, 2.1, lamp(i, 2, 3))
    inner = m.wall((e, 13), (e, 250))
    for i in range(47):
        t = 2.5 + i * 5.0
        opening(m, inner, t, 11.6, 1.6, 2.1, lamp(i, 3, 4))


def shell_height(r):
    """A shallow dome reaching the published 20 m crown."""
    k = min(1, max(0, (r - 13) / (R - 13)))
    return 9.2 + 10.8 * (1 - k**2.35) ** 0.9


def concourse(m):
    n = 48 if m.detail else 26
    radii = [60, 57, 53.5, 49.5, 45, 40, 34.5, 28.5, 22.5, 17, 13] if m.detail else [60, 55, 48.5, 41, 31, 21, 13]

    def at(i, r, half=0):
        a = pi / 2 + pi * min(n, max(0, i + half)) / n
        return (CX + r * cos(a), CY + r * sin(a), shell_height(r))

    glazed = glass("93a5a5")
    for j, (r, q) in enumerate(zip(radii, radii[1:])):
        o, p = (j % 2) / 2, ((j + 1) % 2) / 2
        for i in range(-1, n + 1):
            # Alternate triangles form the serrated edge of the white panels.
            down, up = (WHITE, "d9dddd")
            if q >= (45 if m.detail else 48):
                down, up = glazed, SKY
            elif q >= (40 if m.detail else 41):
                down, up = glazed, WHITE
            elif q >= 34 and m.detail:
                down = WHITE if i % 3 else glazed
            shift = 0 if o == 0 else 1
            m.tri(at(i, r, o), at(i + 1, r, o), at(i + shift, q, p), down)
            m.tri(at(i + 1, r, o), at(i + 1 + shift, q, p), at(i + shift, q, p), up)
    # Steel edge, glazed perimeter and the paired tree columns.
    rim = arc(R, n)
    for a, b in zip(rim, rim[1:]):
        m.quad((*a, 8.75), (*b, 8.75), (*b, 9.2), (*a, 9.2), "d5dada")
    for a, b in zip(rim[: n + 1], rim[1:]):
        ia, ib = ((CX + (p[0] - CX) * 0.9, CY + (p[1] - CY) * 0.9) for p in (a, b))
        m.quad((*ib, 9.6), (*b, 8.75), (*a, 8.75), (*ia, 9.6), "c4cccd")
        m.quad((*ia, 0.1), (*ib, 0.1), (*ib, 9.7), (*ia, 9.7), curtain("6f8c93"))
    posts = arc(54.6, 32)
    for i in range(16):
        x, y = posts[2 * i + 1]
        m.column(x, y, 0, 0.42, 6.2, "dfe3e3", 8 if m.detail else 4, 0.3, cap=False)
        a = atan2(y - CY, x - CX)
        for da in (-0.045, 0.045) if m.detail else ():
            m.beam((x, y, 6.1), (CX + 58 * cos(a + da), CY + 58 * sin(a + da), 8.95), 0.16, "dfe3e3", 4)
        if i % 2:
            m.light(x, y, 5.5, 7, "e9dcff")
    # The oculus is a raised half ring against the booking hall.
    k = 24 if m.detail else 12
    for r, z in ((13.4, 20.0),):
        ring = arc(r, k)
        inner = arc(r - 1.1, k)
        for i in range(k):
            m.quad((*ring[i], z - 0.35), (*ring[i + 1], z - 0.35), (*ring[i + 1], z + 0.35), (*ring[i], z + 0.35), "c9d0d1")
            m.quad((*ring[i], z + 0.35), (*ring[i + 1], z + 0.35), (*inner[i + 1], z + 0.35), (*inner[i], z + 0.35), "d5dada")
            m.tri((*inner[i], z + 0.3), (*inner[i + 1], z + 0.3), (CX, CY, 20.05), glass("74898c") if i % 2 else glazed)
    # Square rooflights are spread through the white field.
    for a in (1.86, 2.1, 2.34, 2.95, 3.19, 3.43, 4.0, 4.25):
        corners = []
        for r, da in ((34.2, 0), (31.8, -0.075), (29.4, 0), (31.8, 0.075)):
            t = a + da
            corners.append((CX + r * cos(t), CY + r * sin(t), shell_height(r) + 0.42))
        m.quad(corners[0], corners[3], corners[2], corners[1], glass("4a5b62"))
    # The shell closes flush on the range at each end.
    for sign in (-1, 1):
        steps = [60, 49.5, 40, 28.5, 13]
        for r, q in zip(steps, steps[1:]):
            y, y2 = CY + sign * r, CY + sign * q
            face = [(CX - 0.05, y, 8.7), (CX - 0.05, y2, 8.7), (CX - 0.05, y2, shell_height(q)), (CX - 0.05, y, shell_height(r))]
            m.quad(*(face if sign < 0 else face[::-1]), "c4cccd")
    # A small link covers the southwest entrance beside the hotel.
    m.box(-56.2, 18, 6.2, 6.6, 15.5, 0.25, SKY)
    for y in (11.5, 18, 24):
        m.column(-59, y, 0, 0.14, 6.2, IRON, 6)


def suburban_shed(m):
    """The low ridged roof over the western platforms follows the splay."""
    edges = [-53.0, -60, -67, -74, -80.6]
    for i, (e, w) in enumerate(zip(edges, edges[1:])):
        s = 143.6 if i else 144.0
        n = 143 + (81 + w) / 27.6 * 113.5
        n = max(n, 150)
        x = (e + w) / 2
        m.box(x, (s + n) / 2, 0, e - w, n - s, 6.3, SIDE, top=False, bottom=False)
        m.quad((e, s, 6.3), (e, n, 6.3), (x, n, 8.6), (x, s, 8.6), SLATE)
        m.quad((w, n, 6.3), (w, s, 6.3), (x, s, 8.6), (x, n, 8.6), SLATE)
        m.tri((w, s, 6.3), (e, s, 6.3), (x, s, 8.6), SIDE)
        m.tri((e, n, 6.3), (w, n, 6.3), (x, n, 8.6), SIDE)
        # Glazed strips flank each ridge.
        for side in (-1, 1):
            a, b = x + side * 0.5, x + side * 1.7
            za, zb = 8.6 - 0.5 * 2.3 / 3.5 + 0.09, 8.6 - 1.7 * 2.3 / 3.5 + 0.09
            q = [(a, s + 2, za), (a, n - 2, za), (b, n - 2, zb), (b, s + 2, zb)]
            m.quad(*(q if side < 0 else q[::-1]), glass("7a8990"))
        end = m.wall((e, n), (w, n))
        end.arch(3.5, 0, 4.6, 5.2, "343b40", 0.06, 6)


def build(m):
    outline = PLACE["lot"]["ground"]
    m.cap([tuple(p) for p in outline], 0.05, pavers("b9b5ab"))
    screen(m)
    sheds(m)
    east_range(m)
    west_range(m)
    concourse(m)
    suburban_shed(m)
