"""Somerset colonial. The street is on the negative Y side."""

from math import cos, sin, pi
from art import brick, glass, leaf, shingle, warm

PLACE = dict(
    name="Somerset Colonial",
    at=[-74.49486739, 40.51335240],
    angle=5.3,
    view=[0, -2.2, 3.05, 21.13, 69, -12],
    replace=[[-7.4, -8.8, 7.55, 3.62]],
    lot=dict(
        ground=[-15, -22, 18, 22],
        driveway=dict(path=[[-4.42, -9], [-4.42, -21.5]], width=6.16, color="484955"),
    ),
)

TRIM = "fcf5e8"
SIDING = "b99579"
ROOF = shingle("414553")
BRICK = brick("a35e49")
WOOD = "a37655"


def window(m, x, y, z, width=1, height=1.52, rear=False, light=False):
    side = 1 if rear else -1
    m.box(x, y, z, width, 0.12, height, TRIM)
    pane = warm("92a6b1") if light else glass("395166")
    m.box(x, y + side * 0.075, z + 0.085, width - 0.17, 0.05, height - 0.17, pane)
    if m.detail:
        m.box(x, y + side * 0.11, z + height / 2, width - 0.12, 0.035, 0.046, TRIM)
        for dx in (-width * 0.14, width * 0.14):
            m.box(
                x + dx,
                y + side * 0.11,
                z + height / 2,
                0.022,
                0.035,
                height / 2 - 0.08,
                TRIM,
            )
        m.box(x, y + side * 0.11, z + height * 0.74, width - 0.12, 0.035, 0.022, TRIM)
        m.box(x, y + side * 0.065, z - 0.035, width + 0.055, 0.22, 0.055, TRIM)


def gable(m, left, right, front, back, eave, peak, tint=SIDING):
    mid = (left + right) / 2
    for y in (front, back):
        points = [(left, y, eave), (right, y, eave), (mid, y, peak)]
        m.tri(*(points if y == front else points[::-1]), tint)
    for x in (left, right):
        a, b = sorted((x, mid))
        za, zb = (eave, peak) if x == left else (peak, eave)
        m.quad((a, front, za), (b, front, zb), (b, back, zb), (a, back, za), ROOF)
        m.beam((x, front - 0.02, eave), (mid, front - 0.02, peak), 0.085, TRIM, 4)


def house(m):
    # Two stepped ridges share the same north roof slope.
    for left, right, front, ridge, peak in [
        (-7.4, -1.25, -3.55, 0, 7.32),
        (-1.25, 7.55, -5.6, -1.05, 7.77),
    ]:
        width = right - left
        x = (left + right) / 2
        m.box(x, (front + 3.4) / 2, 0, width, 3.4 - front, 3.15, BRICK, top=False)
        m.box(x, (front + 3.4) / 2, 3.15, width, 3.4 - front, 2.75, SIDING, top=False)
        for edge in (left, right):
            ends = [(edge, front, 5.9), (edge, ridge, peak), (edge, 3.4, 5.9)]
            m.tri(*(ends if edge == left else ends[::-1]), SIDING)
        for y in (front - 0.22, 3.62):
            a, b = sorted((y, ridge))
            za, zb = (5.85, peak) if a == y else (peak, 5.85)
            m.quad(
                (left - 0.12, a, za),
                (right + 0.12, a, za),
                (right + 0.12, b, zb),
                (left - 0.12, b, zb),
                ROOF,
            )
            m.box(x, y, 5.72, width + 0.28, 0.115, 0.15, TRIM)
        for edge in (left + 0.045, right - 0.045):
            m.box(edge, front - 0.025, 3.15, 0.105, 0.10, 2.61, TRIM)
        if m.detail:
            for i in range(1, 18):
                m.box(x, 3.409, 3.15 + i * 0.145, width, 0.024, 0.018, "95755e")
                m.box(x, front - 0.009, 3.15 + i * 0.145, width, 0.024, 0.018, "95755e")
    for x in (-6.05, -2.5):
        window(m, x, -3.57, 4.38, 0.78, 1.1)
        gable(m, x - 0.66, x + 0.66, -3.84, -2.15, 5.86, 6.54)
    for x in (0.68, 2.92, 5.16):
        window(m, x, -5.62, 3.98, 1.09, 1.65, light=x != 2.92)
    for x in (2.92, 5.16):
        window(m, x, -5.62, 0.98, 0.97, 1.47, light=True)
    for i, x in enumerate((-5.85, -3.4, -0.7, 2.6, 5.55)):
        window(m, x, 3.42, 4.05, rear=True, light=i % 2 == 1)
        if i != 2:
            window(m, x, 3.42, 1.04, rear=True, light=i % 2 == 0)
    window(m, -0.7, 3.42, 0.46, 2.1, 2.3, rear=True, light=True)
    for edge, front, ridge, peak in [(-7.4, -3.55, 0, 7.32), (7.55, -5.6, -1.05, 7.77)]:
        for y in (front - 0.22, 3.62):
            m.beam((edge, y, 5.85), (edge, ridge, peak), 0.105, TRIM, 4)
        if m.detail:
            for i in range(1, 18):
                m.box(
                    edge,
                    (front + 3.4) / 2,
                    3.15 + i * 0.145,
                    0.04,
                    3.4 - front,
                    0.018,
                    "95755e",
                )
    m.box(-7.05, 0.7, 0, 0.72, 0.94, 7.52, BRICK)
    m.box(-7.05, 0.7, 7.52, 0.84, 1.06, 0.13, "67524a")
    m.box(-7.05, 0.7, 7.65, 0.4, 0.52, 0.25, "a6634e")


def garage(m):
    m.box(-4.42, -6.16, 0, 6.48, 5.32, 3.05, SIDING, top=False)
    gable(m, -7.78, -1.06, -9, -3.45, 3.05, 4.5)
    m.box(-4.42, -8.88, 2.43, 5.75, 0.18, 0.14, TRIM)
    for x in (-5.91, -2.93):
        m.box(x, -8.85, 0.055, 2.75, 0.13, 2.41, TRIM)
        m.box(x, -8.93, 0.06, 2.49, 0.06, 2.24, "d7d9d7")
        for i in range(4):
            cx = x + (i - 1.5) * 0.584
            m.box(cx, -8.97, 1.94, 0.45, 0.04, 0.22, glass("2c3b48"))
            if m.detail:
                m.box(cx, -9, 2.04, 0.45, 0.03, 0.024, TRIM)
                m.box(cx, -9, 1.94, 0.027, 0.03, 0.22, TRIM)
                for j in range(3):
                    m.box(cx, -8.976, 0.19 + j * 0.565, 0.515, 0.048, 0.43, "eeeee9")
        m.box(x, -8.93, 2.68, 0.13, 0.13, 0.22, "3a3430")
        m.light(x, -9.06, 2.78, 2.4, "ffbe76", True)
    for x in (-7.61, -1.23):
        m.box(x, -8.88, 0, 0.135, 0.18, 3.08, TRIM)
    if m.detail:
        for i in range(4):
            m.box(
                -4.42, -8.84, 2.53 + i * 0.14, 6.42, 0.05, 0.018, "907058"
            ) if i < 4 else None
        for i in range(8):
            z = 3.12 + i * 0.138
            m.box(-4.42, -9.01, z, (4.48 - z) * 4.45, 0.035, 0.019, "91715c")
        ring = [
            (
                -4.42 + 0.32 * cos(i * pi / 4 + pi / 8),
                -9.04,
                3.96 + 0.32 * sin(i * pi / 4 + pi / 8),
            )
            for i in range(8)
        ]
        for i, p in enumerate(ring):
            m.tri((-4.42, -9.04, 3.96), p, ring[(i + 1) % 8], TRIM)
        for i in range(-2, 3):
            m.box(
                -4.42,
                -9.065,
                3.94 + i * 0.079,
                0.45 - 0.048 * abs(i),
                0.035,
                0.037,
                "65605c",
            )


def porch(m):
    m.box(3.18, -6.39, 0, 8.78, 1.6, 0.39, "c2b6a6")
    m.box(0.68, -7.42, 0, 2.1, 0.47, 0.2, "cfc3b0")
    m.box(0.68, -5.64, 0.4, 2.04, 0.18, 2.38, TRIM)
    m.box(0.68, -5.75, 0.42, 1.01, 0.11, 2.23, "e4e7e0")
    for x in (-0.02, 1.38):
        m.box(x, -5.75, 0.73, 0.16, 0.07, 1.82, glass("384758"))
    m.box(1.07, -5.83, 1.35, 0.06, 0.07, 0.27, "504334")
    m.quad(
        (-1.2, -7.43, 2.97),
        (7.76, -7.43, 2.97),
        (7.76, -5.59, 3.46),
        (-1.2, -5.59, 3.46),
        ROOF,
    )
    m.box(3.28, -7.36, 2.76, 8.98, 0.18, 0.21, TRIM)
    for x in (1.85, 4.64, 7.42):
        m.box(x, -7.06, 0.39, 0.145, 0.145, 2.45, TRIM)
        m.box(x, -7.06, 2.59, 0.23, 0.23, 0.18, TRIM)
    m.light(0.68, -6.3, 2.58, 3.8, "ffce8c")
    if m.detail:
        for x in (2.65, 3.86):
            m.box(x, -6.33, 0.82, 0.51, 0.52, 0.07, "5b4135")
            m.box(x, -6.1, 0.87, 0.51, 0.05, 0.5, "704936")
            for dx in (-0.2, 0.2):
                for dy in (-0.2, 0.2):
                    m.box(x + dx, -6.33 + dy, 0.39, 0.045, 0.045, 0.43, "453b36")


def grounds(m):
    m.box(-4.42, -15.19, 0.02, 6.16, 12.75, 0.084, "484955")
    m.box(0, -22, 0.015, 29, 1.13, 0.095, "d1caba")
    m.cap(
        [
            (-1.4, -12.3),
            (0.55, -11.27),
            (1.33, -10),
            (1.33, -7.2),
            (0.04, -7.2),
            (0.04, -9.7),
            (-0.48, -10.36),
            (-1.4, -10.9),
        ],
        0.113,
        "d8ccba",
    )
    m.box(2.9, 5.46, 0.27, 9.05, 4.12, 0.18, WOOD)
    for x in (-1.52, 7.32):
        m.box(x, 5.46, 1.33, 0.1, 4.12, 0.09, TRIM)
        for y in (3.6, 5.42, 7.43):
            m.box(x, y, 0, 0.11, 0.11, 1.35, TRIM)
    for x, width in ((0.18, 3.4), (5.4, 3.84)):
        m.box(x, 7.46, 1.33, width, 0.1, 0.09, TRIM)
        for dx in (-width / 2, 0, width / 2):
            m.box(x + dx, 7.46, 0, 0.11, 0.11, 1.35, TRIM)
    if m.detail:
        for x in (-1.52, 7.32):
            for i in range(1, 24):
                m.box(x, 3.4 + i * 0.17, 0.45, 0.04, 0.04, 0.9, TRIM)
        for x, width in ((0.18, 3.4), (5.4, 3.84)):
            for i in range(1, 22):
                m.box(x + width * (i / 22 - 0.5), 7.46, 0.45, 0.04, 0.04, 0.9, TRIM)
        for i in range(1, 25):
            m.box(2.9, 3.4 + i * 0.16, 0.45, 8.88, 0.012, 0.012, "835e41")
    for i in range(3):
        m.box(2.68, 7.7 + i * 0.32, 0, 1.6, 0.32, 0.43 - 0.14 * i, WOOD)
    for x, y, h in [(-11, 1.6, 8), (-12, -2, 7.3), (14, 10, 10), (16, 2, 8.6)]:
        m.tree(x, y, 0, h, "pine" if x < 0 else "oak")
    if m.detail:
        for i in range(12):
            m.dome(
                1.94 + i * 0.46,
                -7.9 + 0.19 * sin(i),
                0.03,
                0.48,
                0.47 + 0.18 * cos(i),
                leaf("59783d"),
                9,
                4,
            )
        m.box(-1.04, -19.96, 0, 0.13, 0.13, 1.01, "403832")
        m.box(-1.04, -19.96, 1.01, 0.28, 0.52, 0.26, "343a43")


def build(m):
    house(m)
    garage(m)
    porch(m)
    grounds(m)
