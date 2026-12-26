"""Bombay Gymkhana clubhouse. The playing field is on +Y, the road side on -Y."""

from math import cos, pi, sin, tau
from art import circle, clay, edges, glass, warm

PLACE = dict(
    name="Bombay Gymkhana",
    at=[72.83108604, 18.9374],
    angle=-5,
    group="attraction",
    view=[4, 0, 4, 19.35, 60, 164],
    replace=[
        [(-36.2, -13.3), (-20.8, -13.3), (-20.8, -17.1), (-7.6, -17.1), (-7.6, -6.2),
         (17.2, -6.2), (17.2, -9.8), (29.7, -9.8), (29.7, -17.1), (47.1, -17.1),
         (47.1, 5.1), (30.4, 5.1), (30.4, 11.3), (-30.4, 11.3), (-30.4, 7.4), (-36.2, 7.4)],
    ],
    lot=dict(ground=[-39, -17.4, 50, 18]),
)

CREAM = "ead9ac"
GREEN = "23604f"
WHITE = "f3eee0"
WOOD = "bd7447"
STONE = "a99f90"
ROOF = clay("a35a45")
UNDER = "71503c"
DARK = glass("34464c")
LAMP = warm("d7a765")


def slab(m, a, b, c, d, t=0.16):
    """A tiled roof plane. Corners run counterclockwise from above."""
    low = [(x, y, z - t) for x, y, z in (a, b, c, d)]
    m.quad(a, b, c, d, ROOF)
    m.quad(*low[::-1], UNDER)
    for (p, q), (u, v) in zip(edges([a, b, c, d]), edges(low)):
        m.quad(u, v, q, p, GREEN)


def post(m, x, y, z, h, w, tint):
    m.box(x, y, z, w, w, h, tint, top=False, bottom=False)


def pane(m, wall, s, z, w, h, light, frame=WHITE, bars=2):
    """One framed opening. The same bays are lit at both detail levels."""
    wall.panel(s, z, w, h, frame, 0.05)
    wall.panel(s, z + 0.1, w - 0.2, h - 0.2, LAMP if light else DARK, 0.09)
    if m.detail:
        for i in range(1, bars):
            wall.panel(s - w / 2 + w * i / bars, z + 0.1, 0.07, h - 0.2, frame, 0.12)
        wall.panel(s, z + h * 0.62, w - 0.2, 0.07, frame, 0.12)


def gable(m, x, y, half, eave, peak, north, window):
    """Half-timbered gable end with an attic light."""
    k = 1 if north else -1

    def pt(u, z, out=0.0):
        return (x - k * u, y + k * out, z)

    m.tri(pt(-half, eave), pt(half, eave), pt(0, peak), CREAM)

    if not window:
        return

    def bar(u, z, w, h):
        m.quad(pt(u - w / 2, z, 0.06), pt(u + w / 2, z, 0.06),
               pt(u + w / 2, z + h, 0.06), pt(u - w / 2, z + h, 0.06), GREEN)

    rise = peak - eave
    bar(0, eave - 0.1, half * 2, 0.22)
    bar(0, eave + rise * 0.24, half * 1.5, 0.16)
    n = 5 if m.detail else 3
    for i in range(-n, n + 1):
        u = half * 0.8 * i / n
        bottom = eave + rise * 0.24
        top = eave + rise * (1 - abs(u) / half) - 0.12
        if top > bottom + 0.3:
            bar(u, bottom, 0.15, top - bottom)
    w, z, h = half * 0.68, eave + rise * 0.27, rise * 0.2
    for size, out, tint in ((0, 0.10, WHITE), (0.1, 0.13, DARK)):
        m.quad(pt(-w / 2 + size, z + size, out), pt(w / 2 - size, z + size, out),
               pt(w / 2 - size, z + h - size, out), pt(-w / 2 + size, z + h - size, out), tint)
    if m.detail:
        for i in range(1, 6):
            u = -w / 2 + w * i / 6
            m.quad(pt(u - 0.04, z, 0.16), pt(u + 0.04, z, 0.16),
                   pt(u + 0.04, z + h, 0.16), pt(u - 0.04, z + h, 0.16), WHITE)


def ridge_y(m, x, half, south, north, eave, peak, over=0.55, ends=(True, True), window=True):
    """Roof with a north-south ridge, open bargeboards and two gable ends."""
    drop = (peak - eave) / half * over
    a, b, lo, hi = south - over, north + over, eave - drop + 0.16, peak + 0.16
    w = half + over
    slab(m, (x - w, a, lo), (x, a, hi), (x, b, hi), (x - w, b, lo))
    slab(m, (x, a, hi), (x + w, a, lo), (x + w, b, lo), (x, b, hi))
    for flag, wall, tip, facing in ((ends[0], south, a, False), (ends[1], north, b, True)):
        if flag:
            gable(m, x, wall, half, eave, peak, facing, window)
            for side in (-1, 1):
                m.beam((x + side * w, tip, lo - 0.12), (x, tip, hi - 0.12), 0.17, GREEN, 4)
    m.beam((x, a, hi), (x, b, hi), 0.13, "8f3a2c", 4)


def balustrade(m, a, b, z):
    """White balusters between green rails."""
    wall = m.wall(a, b)
    wall.box(wall.length / 2, z + 0.92, wall.length, 0.13, 0.11, GREEN)
    if m.detail:
        wall.box(wall.length / 2, z + 0.1, wall.length, 0.09, 0.08, GREEN)
        n = max(2, round(wall.length / 0.42))
        for i in range(n):
            x, y = wall.xy(wall.length * (i + 0.5) / n)
            m.box(x, y, z + 0.16, 0.13, 0.05, 0.78, WHITE, wall.angle, top=False, bottom=False)
    else:
        n = max(2, round(wall.length / 1.4))
        for i in range(n):
            wall.panel(wall.length * (i + 0.5) / n, z + 0.14, wall.length / n * 0.4, 0.78, WHITE, 0)


def main_range(m):
    # Ground floor, timber clerestory and first floor behind the long verandah.
    m.box(0, 0.3, 0.3, 34.6, 8.2, 8.4, CREAM, top=False, bottom=False)
    m.box(0, 5.9, 3.75, 34.6, 3.0, 1.25, WOOD, top="86604a")
    low = m.wall((17.3, 4.4), (-17.3, 4.4))
    for i in range(12):
        s = low.length * (i + 0.5) / 12
        pane(m, low, s, 0.45, 2.1, 2.75, i in (1, 4, 5, 8, 10), WOOD, 3)
        pane(m, low, s, 5.1, 1.85, 2.35, i in (2, 7, 9), GREEN, 3)
    band = m.wall((17.3, 7.4), (-17.3, 7.4))
    for i in range(16):
        s = band.length * (i + 0.5) / 16
        if abs(s - 17.3) > 2.9:
            pane(m, band, s, 4.0, 1.6, 0.78, i in (3, 12), WOOD, 4)
    band.panel(17.3, 4.88, 34.6, 0.15, GREEN, 0.06)
    for side in (-1, 1):
        balustrade(m, *sorted(((side * 2.75, 7.35), (side * 17.3, 7.35)), reverse=True), 5)
        for i in range(7):
            x = side * (3.7 + i * 1.95)
            post(m, x, 7.3, 5, 2.5, 0.17, GREEN)
    slab(m, (-15.6, 4.4, 8.75), (15.6, 4.4, 8.75), (15.6, 7.95, 7.35), (-15.6, 7.95, 7.35))
    # Long tiled roof and two tall cross gables. The ends run into the wing roofs.
    slab(m, (-21, 0.3, 10.8), (21, 0.3, 10.8), (21, 5.0, 8.35), (-21, 5.0, 8.35))
    slab(m, (-21, -4.4, 8.35), (21, -4.4, 8.35), (21, 0.3, 10.8), (-21, 0.3, 10.8))
    m.beam((-20.8, 0.3, 10.82), (20.8, 0.3, 10.82), 0.14, "8f3a2c", 4)
    for x in (-8, 8):
        ridge_y(m, x, 4.3, -3.85, 4.75, 8.4, 12.7)
        m.beam((x, 5.25, 12.7), (x, 5.25, 13.35), 0.05, GREEN, 4, 0.02)
    # Shallow service strip on the road side.
    m.box(9.85, -4.95, 0, 14.9, 2.3, 5.1, CREAM, top=False, bottom=False)
    slab(m, (2.1, -6.5, 5.0), (17.3, -6.5, 5.0), (17.3, -3.8, 6.3), (2.1, -3.8, 6.3))
    rear = m.wall((2.4, -6.1), (17.3, -6.1))
    for i in range(5):
        pane(m, rear, 1.5 + i * 2.95, 1.3, 1.4, 1.9, i == 1)
    back = m.wall((-7.7, -3.8), (17.3, -3.8))
    for i in range(3):
        pane(m, back, 1.8 + i * 3.1, 1.2, 1.4, 2.1, i == 0)
    for i in range(8):
        pane(m, back, 1.8 + i * 3.1, 6.45, 1.35, 1.45, i in (2, 6))


def turret(m):
    """Octagonal bay on the centre line, with a tiled spire and flagpole."""
    ring = circle(0, 7.4, 3, 8, pi / 8)
    m.prism(ring, 3.75, 5.0, WOOD, cap="86604a")
    m.column(0, 7.4, 4.86, 3.12, 0.16, GREEN, 8, phase=pi / 8)
    for i, (a, b) in enumerate(edges(ring)):
        if i in (7, 0, 1, 2, 3):
            wall = m.wall(a, b)
            # The octagon runs counterclockwise, so positive depth faces out.
            if wall.xy(1, 1)[1] > 7:
                pane(m, wall, wall.length / 2, 4.0, 1.7, 0.78, i == 0, WOOD, 3)
                balustrade(m, a, b, 5)
        if a[1] > 6:
            post(m, *a, 5, 2.5, 0.2, GREEN)
    eave = circle(0, 7.4, 3.55, 8, pi / 8)
    for a, b in edges(eave):
        m.tri((*a, 7.42), (*b, 7.42), (0, 7.4, 11.15), ROOF)
        m.beam((*a, 7.44), (0, 7.4, 11.17), 0.07, "8f3a2c", 4 if m.detail else 3)
    m.cap(eave[::-1], 7.25, UNDER)
    m.sides(eave, 7.25, eave, 7.42, GREEN)
    # Small blank clock face on the clerestory.
    if m.detail:
        face = [(0.36 * cos(tau * i / 12), 10.33, 4.42 + 0.36 * sin(tau * i / 12)) for i in range(12)]
        for a, b in edges(face):
            m.tri((0, 10.33, 4.42), b, a, WHITE)
        m.beam((0, 10.37, 4.42), (0, 10.37, 4.67), 0.025, GREEN, 3)
        m.beam((0, 10.37, 4.42), (-0.16, 10.37, 4.36), 0.025, GREEN, 3)
    m.beam((0, 7.4, 11), (0, 7.4, 16), 0.07, WHITE, 5, 0.04)
    for flip in (1, -1):
        flag = [(0.05, 7.4, 14.9), (1.7, 7.55, 14.8), (1.7, 7.55, 15.7), (0.05, 7.4, 15.85)]
        m.quad(*flag[::flip], "2f7a55")


def wing(m, x, south):
    """Gabled end wing. Both share one front and differ only in depth."""
    m.box(x, (south + 8) / 2, 0.2, 12.4, 8 - south, 7.3, CREAM, top=False, bottom=False)
    ridge_y(m, x, 6.2, south, 8, 7.5, 13.2)
    m.box(x, 8.4, 3.75, 12.4, 0.8, 1.25, WOOD, top="86604a")
    front = m.wall((x + 6.2, 8), (x - 6.2, 8))
    band = m.wall((x + 6.2, 8.8), (x - 6.2, 8.8))
    for i in range(3):
        s = 2.2 + i * 4
        pane(m, front, s, 5.35, 2.3, 1.85, (i + (x > 0)) % 3 == 0, WHITE, 5)
    for i in range(5):
        s = 12.4 * (i + 0.5) / 5
        pane(m, front, s, 0.5, 1.8, 2.7, i == (1 if x > 0 else 3), WOOD, 3)
        pane(m, band, s, 4.0, 1.9, 0.78, i == 4 and x < 0, WOOD, 4)
    band.panel(6.2, 4.88, 12.4, 0.15, GREEN, 0.06)
    for s in (0.12, 4.2, 8.2, 12.28):
        front.panel(s, 5, 0.2, 2.45, GREEN, 0.06)
    balustrade(m, (x + 6.2, 8.75), (x - 6.2, 8.75), 5)
    rear = m.wall((x - 6.2, south), (x + 6.2, south))
    for i in range(3):
        pane(m, rear, 2.2 + i * 4, 1.1, 1.5, 2.1, i == 2)
        pane(m, rear, 2.2 + i * 4, 4.9, 1.5, 1.8, i == 0)
    # Upper side windows, clear of the abutting lower roofs.
    out = m.wall((x + 6.2, south), (x + 6.2, 8)) if x > 0 else m.wall((x - 6.2, 8), (x - 6.2, south))
    n = 5
    for i in range(n):
        pane(m, out, out.length * (i + 0.5) / n, 6.15, 1.5, 0.95, i == 3)


def canopy(m):
    """Low tiled verandah along the field, stepping forward at the wings."""
    m.box(0, 7.6, 0, 61, 6.8, 0.3, STONE, bottom=False)
    m.prism(circle(0, 7.4, 4.5, 8, pi / 8), 0, 0.31, STONE)
    for side in (-1, 1):
        def run(a, b, back, front, first=0):
            lo, hi = sorted((side * a, side * b))
            slab(m, (lo, back, 3.95), (hi, back, 3.95), (hi, front, 2.75), (lo, front, 2.75))
            m.box((lo + hi) / 2, front - 0.35, 2.5, hi - lo, 0.14, 0.2, GREEN)
            n = max(2, round((hi - lo) / 2.55))
            for i in range(first, n + 1):
                x = side * (a + 0.2 + (b - a - 0.4) * i / n)
                post(m, x, front - 0.35, 0.3, 2.3, 0.19, WHITE)
                if m.detail:
                    for k in (-1, 1):
                        if lo < x + k * 0.6 < hi:
                            m.beam((x, front - 0.35, 1.9), (x + k * 0.6, front - 0.35, 2.5), 0.05, WHITE, 4)
        run(3.2, 8.6, 7.4, 9.7)
        run(8.6, 17.3, 7.4, 11)
        run(17.3, 30.3, 8.8, 11, 1)
        # Blank cheek closing the step between the two canopy depths.
        x = side * 8.6
        for flip in (1, -1):
            m.tri(*[(x, 7.4, 3.8), (x, 11, 2.6), (x, 9.7, 2.6)][::flip], CREAM)
    inner, outer = circle(0, 7.4, 3, 8, pi / 8), circle(0, 7.4, 4.75, 8, pi / 8)
    for i, ((a, b), (c, d)) in enumerate(zip(edges(outer), edges(inner))):
        if max(a[1], b[1]) > 7.5:
            slab(m, (*a, 2.8), (*b, 2.8), (*d, 3.97), (*c, 3.97), 0.14)
    for x, y in circle(0, 7.4, 4.35, 8, pi / 8):
        if y > 8:
            post(m, x, y, 0.3, 2.4, 0.2, WHITE)
    for x in (-26, -19, -12.5, -5.5, 0, 5.5, 12.5, 19, 26):
        m.light(x, 9.2, 0.9, 1.9, "ffc987")


def low_blocks(m):
    """Plainer attached ranges. Heights, roofs and openings here are estimates."""
    # West side aisle.
    m.box(-32.8, -3, 0, 6.2, 20.2, 4.1, CREAM, top=False, bottom=False)
    slab(m, (-36.4, -13.5, 4.05), (-29.6, -13.5, 6), (-29.6, 7.4, 6), (-36.4, 7.4, 4.05))
    for y, k in ((-13.1, 1), (7.1, -1)):
        m.tri(*[(-35.9, y, 4.1), (-29.7, y, 4.1), (-29.7, y, 5.9)][::k], CREAM)
    west = m.wall((-35.9, 7.1), (-35.9, -13.1))
    for i in range(6):
        pane(m, west, 20.2 * (i + 0.5) / 6, 1.1, 1.6, 2, i in (1, 4))
    # South-west range beside the neighboring hall.
    m.box(-14.25, -10.4, 0, 13.1, 13.2, 5, CREAM, top=False, bottom=False)
    ridge_y(m, -14.25, 6.55, -17, -3.9, 5, 8.3, 0.3, (True, False), False)
    for wall, lit in ((m.wall((-7.7, -17), (-7.7, -3.8)), 1), (m.wall((-20.8, -17), (-7.7, -17)), 2)):
        for i in range(4):
            pane(m, wall, wall.length * (i + 0.5) / 4, 1.2, 1.6, 2.2, i == lit)
    # East range and its link.
    m.box(40.3, -6, 0, 13.4, 22, 5, CREAM, top=False, bottom=False)
    ridge_y(m, 40.3, 6.7, -17, 5, 5, 8.6, 0.4, window=False)
    m.box(31.65, -8.4, 0, 3.9, 17.2, 4.7, CREAM, top=False, bottom=False)
    slab(m, (29.7, -17.1, 5.9), (33.7, -17.1, 4.75), (33.7, 0.4, 4.75), (29.7, 0.4, 5.9))
    for y, k in ((-17, 1), (0.2, -1)):
        m.tri(*[(29.7, y, 4.7), (33.6, y, 4.7), (29.7, y, 5.8)][::k], CREAM)
    # The link runs past the back of the wing, so close its high side there.
    m.quad((29.7, -9.7, 0), (29.7, -17, 0), (29.7, -17, 5.8), (29.7, -9.7, 5.8), CREAM)
    for wall, n, lit in ((m.wall((47, -17), (47, 5)), 6, (2, 5)), (m.wall((47, 5), (33.6, 5)), 4, (1,)),
                         (m.wall((33.6, -17), (47, -17)), 4, (3,))):
        for i in range(n):
            pane(m, wall, wall.length * (i + 0.5) / n, 1.2, 1.6, 2.2, i in lit)


def build(m):
    main_range(m)
    canopy(m)
    turret(m)
    wing(m, -23.5, -13.1)
    wing(m, 23.5, -9.7)
    low_blocks(m)
    # Metal ridge ventilators on the west wing.
    for y in (-6.5, -2):
        m.column(-23.5, y, 13.1, 0.28, 0.65, "4e8074", 6)
        m.column(-23.5, y, 13.75, 0.45, 0.3, "4e8074", 6, upper=0.08)
