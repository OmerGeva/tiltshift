"""Hotel Victor, 1144 Ocean Drive. The street is on the negative Y side, +X is north."""

from math import cos, sin, pi
from art import glass, lit, metal, pavers, warm, water

PLACE = dict(
    name="Hotel Victor",
    at=[-80.13054033, 25.78232602],
    angle=79.2,
    view=[0, -6, 11, 19.35, 65, 297],
    replace=[[(-22.2, -19.4), (21.2, -19.4), (21.2, 18.7), (-22.2, 18.7)]],
    lot=dict(ground=[-23.0, -22.3, 22.1, 19.65], surface="plaza"),
)

WHITE = "f3f0e8"
SHADE = "e3dfd5"
TRIM = "fbf8f0"
GREY = "96989a"
ROOF = "d5d2c9"
STONE = "cdb691"
FRAME = "e9ebe6"
WOOD = "8d5d3d"
DARK = "3c444b"
PANE = glass("4f7f86")
ROOM = warm("7da0a0")
SHOP = glass("3d555d")
RAIL = metal("8b9296")

# Tops of the eyebrows on the tower and of the slabs on the lower wing.
TOWER = (6.75, 9.75, 12.8, 15.8, 18.75, 21.8)
WING = (7.25, 10.15, 13.0, 15.85)


def slab(m, x0, y0, x1, y1, z0, z1, tint, cap=None, bottom=False):
    m.box(
        (x0 + x1) / 2, (y0 + y1) / 2, z0, x1 - x0, y1 - y0, z1 - z0, tint,
        top=cap, bottom=bottom,
    )


def frame(m, x0, y0, x1, y1, t, z0, z1, tint):
    slab(m, x0, y0, x1, y0 + t, z0, z1, tint)
    slab(m, x0, y1 - t, x1, y1, z0, z1, tint)
    slab(m, x0, y0 + t, x0 + t, y1 - t, z0, z1, tint)
    slab(m, x1 - t, y0 + t, x1, y1 - t, z0, z1, tint)


def occupied(*key):
    """A fixed scatter of lit rooms, the same at both detail levels."""
    h = 17
    for k in key:
        h = (h * 131 + int(k) * 37 + 11) % 10007
    return h % 100 < 25


def ribbon(m, wall, s0, s1, z, h, n, key):
    """A band of narrow panes. Two neighbors share each room."""
    step = (s1 - s0) / n
    if m.detail:
        for i in range(n):
            tint = ROOM if occupied(key, i // 2) else PANE
            wall.panel(s0 + step * (i + 0.5), z, step, h, tint, 0.03)
        for i in range(n + 1):
            wall.panel(s0 + step * i, z, 0.13, h, FRAME, 0.09)
        wall.panel((s0 + s1) / 2, z, s1 - s0, 0.1, FRAME, 0.1)
    else:
        wall.panel((s0 + s1) / 2, z, s1 - s0, h, PANE, 0.03)
        for i in range(0, n, 2):
            if occupied(key, i // 2):
                w = min(2, n - i) * step
                wall.panel(s0 + i * step + w / 2, z, w - 0.12, h, ROOM, 0.09)


def opening(m, wall, s, z, w, h, key):
    wall.panel(s, z, w, h, ROOM if occupied(*key) else PANE, 0.04)
    if m.detail:
        if w > 1:
            for d in (-w / 2, 0, w / 2):
                wall.panel(s + d, z, 0.09, h, FRAME, 0.08)
        wall.panel(s, z - 0.07, w + 0.16, 0.09, TRIM, 0.09)


def eyebrow(m, x0, x1, y, out, top, turn=1.1):
    """A front shelf whose south end curves back into the wall."""
    if m.detail:
        curve = [
            (x0 + turn * (1 - cos(a)), y - out * sin(a))
            for a in (pi / 2 * i / 5 for i in range(6))
        ]
        ring = curve + [(x1 - 0.25, y - out), (x1, y - out + 0.25), (x1, y)]
    else:
        ring = [(x0, y), (x0 + turn * 0.5, y - out), (x1, y - out), (x1, y)]
    m.prism(ring, top - 0.24, top, TRIM, bottom=True)


def tower(m):
    # Front half: eight floors. Rear half: seven floors and a set-back top.
    slab(m, 8.55, -19.05, 20.8, 0.4, 0, 25.95, WHITE, ROOF)
    slab(m, 8.55, 0.4, 20.8, 18.5, 0, 22.9, WHITE, ROOF)

    # Top cornice, parapets and the low screens around the roof.
    slab(m, 10.4, -19.6, 21.25, -19.0, 25.0, 25.25, TRIM, bottom=True)
    slab(m, 8.05, -15.4, 8.6, 0.4, 25.0, 25.3, TRIM, bottom=True)
    slab(m, 20.75, -19.0, 21.25, 0.4, 25.0, 25.25, TRIM, bottom=True)
    slab(m, 8.55, -14.1, 9.4, -0.6, 25.95, 27.05, WHITE)
    slab(m, 20.0, -14.1, 20.8, -0.6, 25.95, 27.05, WHITE)
    slab(m, 8.55, -14.9, 20.8, -14.1, 25.95, 27.1, WHITE)
    slab(m, 8.55, -0.6, 20.8, 0.4, 25.95, 27.3, WHITE)
    for x0, x1 in ((8.3, 9.4), (20.1, 21.15)):
        slab(m, x0, 0.4, x1, 14.9, 22.6, 24.5, WHITE, bottom=True)
    slab(m, 8.3, 14.9, 9.4, 18.5, 22.6, 24.55, WHITE, bottom=True)
    slab(m, 9.4, 18.1, 15.3, 18.5, 22.9, 24.55, WHITE)

    # Rear roof rooms and their overrun.
    slab(m, 9.7, 5.8, 19.3, 14.9, 22.9, 27.35, SHADE, ROOF)
    slab(m, 9.4, 12.8, 14.9, 16.4, 22.9, 30.6, WHITE, ROOF)
    slab(m, 15.3, 14.9, 21.6, 18.8, 22.9, 27.8, WHITE, ROOF, bottom=True)
    room = m.wall((9.7, 5.8), (19.3, 5.8))
    for i in range(3):
        opening(m, room, 1.9 + i * 2.9, 23.1, 2.1, 2.2, (91, i))

    # Rooftop plant.
    slab(m, 15.7, -12.8, 19.3, -6.4, 25.95, 30.4, SHADE, ROOF)
    slab(m, 15.4, -10.4, 19.0, -7.6, 30.4, 31.3, GREY, bottom=True)
    slab(m, 16.8, -10.5, 17.6, -9.5, 31.3, 32.05, metal("b7bbbb"))
    slab(m, 19.3, -13.0, 21.05, -7.6, 25.95, 28.35, SHADE, ROOF)
    slab(m, 13.5, -12.6, 15.4, -9.2, 25.95, 27.85, metal("b3b8b8"))
    slab(m, 16.2, -6.2, 18.3, -0.6, 25.95, 28.4, metal("bfc3c1"))
    if m.detail:
        for y in (-11.9, -10.9, -9.9):
            m.column(14.45, y, 27.85, 0.36, 0.12, GREY, 10)
        for i in range(4):
            slab(m, 11.0, 6.7 + i * 1.5, 12.2, 7.6 + i * 1.5, 27.35, 27.9, GREY)

    pylon(m)

    # Ribbon windows and curved eyebrows toward the ocean.
    front = m.wall((8.55, -19.05), (20.8, -19.05))
    for f, top in enumerate(TOWER):
        ribbon(m, front, 2.0, 11.55, top - 1.72, 1.48, 14, 100 + f)
        eyebrow(m, 10.4, 20.8, -19.05, 1.35, top)
    for i, s in enumerate((2.75, 6.7, 10.6)):
        opening(m, front, s, 23.25, 1.45, 1.4, (120, i))

    # Broad and narrow bays alternate along both sides.
    south = m.wall((8.55, 18.5), (8.55, -19.05))
    north = m.wall((20.8, -19.05), (20.8, 18.5))
    for f, top in enumerate(TOWER + (25.0,)):
        low = top < 18
        y1 = 7.0 if low else 18.2
        if top < 25:
            if m.detail:
                m.prism(
                    [(8.6, y1), (7.6, y1), (7.6, -14.4), (7.75, -14.9),
                     (8.1, -15.25), (8.6, -15.4)],
                    top - 0.22, top, TRIM, bottom=True,
                )
            else:
                slab(m, 7.6, -15.0, 8.6, y1, top - 0.22, top, TRIM, bottom=True)
            slab(m, 20.75, 1.0, 21.75, 18.2, top - 0.22, top, TRIM, bottom=True)
        for i, y in enumerate((-14.1, -8.8, -3.7, 1.6, 6.0, 10.8, 15.8)):
            if top == 25.0 and y > 0:
                continue
            if y < 6.5 or not low:
                if f or y < -5:
                    opening(m, south, 18.5 - y, top - 1.72, 1.65, 1.46, (f, i, 1))
                    if i < 6:
                        opening(m, south, 18.5 - y - 2.3, top - 1.55, 0.6, 1.1, (f, i, 2))
            if f or y < -6:
                opening(m, north, y + 19.05, top - 1.72, 1.65, 1.46, (f, i, 3))
    back = m.wall((20.8, 18.5), (8.55, 18.5))
    for f, top in enumerate(TOWER):
        for i in range(3):
            opening(m, back, 2.2 + i * 3.9, top - 1.72, 1.5, 1.46, (f, i, 4))


def pylon(m):
    slab(m, 8.05, -20.0, 10.45, -15.4, 3.9, 27.35, WHITE, TRIM)
    # Fluting on the south face, then stepped fins at the ocean corner.
    for i in range(5):
        y = -15.75 - i * 0.55
        if m.detail or i % 2 == 0:
            slab(m, 7.88, y - 0.16, 8.1, y + 0.16, 4.05, 27.2, SHADE)
    for i, x in enumerate((8.55, 8.95, 9.35)):
        slab(m, x - 0.13, -20.24, x + 0.13, -19.95, 4.05, 27.5 - 0.2 * abs(i - 1), GREY)


def entrance(m):
    slab(m, 7.3, -21.35, 21.45, -19.0, 3.72, 4.05, TRIM, bottom=True)
    slab(m, 7.45, -19.0, 8.6, -4.8, 3.8, 4.08, TRIM, bottom=True)
    slab(m, 8.1, -21.1, 20.9, -19.0, 0.05, 0.5, "b5795c", "c8b9a4")
    for x0, x1 in ((8.2, 10.2), (19.4, 20.8)):
        slab(m, x0, -20.0, x1, -19.0, 0.5, 3.75, GREY)
    wall = m.wall((10.2, -19.05), (19.4, -19.05))
    wall.panel(4.6, 0.5, 9.2, 3.25, STONE, 0.03)
    for i, s in enumerate((1.8, 4.6, 7.4)):
        wall.panel(s, 0.55, 1.5, 2.75, ROOM if i == 1 else SHOP, 0.08)
        if m.detail:
            for d in (-0.75, -0.3, 0.3, 0.75):
                wall.panel(s + d, 0.55, 0.07, 2.75, DARK, 0.13)
            for z in (0.95, 2.6):
                wall.panel(s, z, 1.5, 0.07, DARK, 0.14)
    if m.detail:
        for z in (0.95, 1.4):
            m.beam((10.4, -21.0, z), (19.6, -21.0, z), 0.025, DARK, 4)
        for i in range(7):
            m.box(10.4 + i * 1.533, -21.0, 0.5, 0.05, 0.05, 0.92, DARK)
        for i in range(4):
            slab(m, 9.6, -21.1 - 0.22 * (3 - i), 11.2, -20.9, 0.05, 0.12 * (i + 1), "b5795c")
    for x in (9.2, 14.8, 20.1):
        m.light(x, -20.6, 3.4, 4.2, "ffc487")


def low_wing(m):
    # South range beside the neighboring villa.
    slab(m, -21.9, -18.95, -12.0, 19.1, 0, 16.42, WHITE, ROOF)
    frame(m, -21.9, -18.95, -12.0, 19.1, 0.8, 16.42, 17.7, WHITE)
    # West range behind the pool.
    slab(m, -12.0, 8.6, 8.55, 19.1, 0, 16.5, WHITE, ROOF)
    slab(m, -12.0, 8.6, 8.55, 9.8, 16.5, 17.68, WHITE)
    slab(m, -12.0, 18.3, 8.55, 19.1, 16.5, 17.7, WHITE)

    front = m.wall((-21.9, -18.95), (-12.0, -18.95))
    side = m.wall((-12.0, -18.95), (-12.0, 8.6))
    court = m.wall((-12.0, 8.6), (8.55, 8.6))
    for f, top in enumerate(WING):
        roof = f == 3
        low = top - (0.3 if roof else 0.24)
        slab(m, -22.45, -20.2, -10.45, -18.9, low, top, TRIM, bottom=True)
        slab(m, -12.05, -18.9, -10.45, 7.0, low, top, TRIM, bottom=True)
        slab(m, -12.05, 7.0, 8.45, 8.65, low, top, TRIM, bottom=True)
        # Below each shelf: ridged spandrel and ribbon window.
        ribbon(m, front, 0.45, 9.65, low - 1.35, 1.3, 9, 200 + f)
        ribbon(m, side, 0.35, 4.6, low - 1.35, 1.3, 4, 210 + f)
        if m.detail:
            for i in range(4):
                z = top - 2.78 + i * 0.29
                front.box(4.95, z, 9.7, 0.14, 0.12, SHADE)
                side.box(2.5, z, 4.6, 0.14, 0.12, SHADE)
        for i in range(6):
            s = 7.0 + i * 3.45
            lit_room = ROOM if occupied(f, i, 5) else PANE
            side.panel(s, top - 2.85, 2.5, 2.4, lit_room, 0.04)
            if m.detail:
                for d in (-1.25, 0, 1.25):
                    side.panel(s + d, top - 2.85, 0.09, 2.4, FRAME, 0.08)
        for i in range(5):
            s = 3.1 + i * 3.7
            lit_room = ROOM if occupied(f, i, 6) else PANE
            court.panel(s, top - 2.85, 2.7, 2.4, lit_room, 0.04)
            if m.detail:
                for d in (-1.35, 0, 1.35):
                    court.panel(s + d, top - 2.85, 0.09, 2.4, FRAME, 0.08)
        if not roof:
            rail(m, (-10.62, -13.8), (-10.62, 7.1), top)
            rail(m, (-10.62, 7.15), (8.2, 7.15), top)
    slab(m, -22.45, -18.9, -21.85, 19.6, 15.55, 15.85, TRIM, bottom=True)
    slab(m, -21.85, 19.05, 8.45, 19.6, 15.55, 15.8, TRIM, bottom=True)

    alley = m.wall((8.55, 19.1), (-21.9, 19.1))
    villa = m.wall((-21.9, 19.1), (-21.9, -18.95))
    for f, top in enumerate((4.2,) + WING):
        for i in range(8):
            opening(m, alley, 2.0 + i * 3.8, top - 1.75, 1.4, 1.3, (f, i, 7))
        for i in range(9):
            opening(m, villa, 2.2 + i * 4.1, top - 1.75, 1.4, 1.3, (f, i, 8))

    # Roof rooms, the plant screen and long duct runs.
    slab(m, -20.6, 11.1, -12.0, 17.6, 16.42, 20.75, WHITE, ROOF)
    slab(m, -18.0, 14.8, -15.8, 17.3, 20.75, 22.1, SHADE)
    slab(m, -22.2, -18.5, -18.75, -12.1, 16.42, 19.6, WHITE, ROOF, bottom=True)
    frame(m, -20.3, -0.2, -12.1, 11.1, 0.25, 16.42, 19.45, SHADE)
    slab(m, -18.3, 2.8, -15.6, 10.5, 16.42, 20.4, metal("aeb4b5"))
    slab(m, -18.4, -11.3, -17.2, -1.0, 16.42, 17.3, metal("c3c7c5"))
    slab(m, -12.0, 9.8, -6.5, 16.9, 16.5, 17.75, SHADE, ROOF)
    slab(m, -1.9, 13.3, 0.0, 17.0, 16.5, 17.15, metal("b7bcbc"))
    slab(m, 0.0, 11.9, 8.4, 13.0, 16.5, 18.15, metal("c3c7c5"))
    if m.detail:
        for i in range(4):
            m.column(-16.95, 3.9 + i * 1.8, 20.4, 0.65, 0.14, GREY, 12)


def rail(m, a, b, z):
    wall = m.wall(a, b)
    wall.box(wall.length / 2, z + 0.94, wall.length, 0.06, 0.08, RAIL)
    if m.detail:
        n = round(wall.length / 1.3)
        for i in range(n + 1):
            wall.box(wall.length * i / n, z, 0.05, 0.05, 0.95, RAIL)
        wall.box(wall.length / 2, z + 0.45, wall.length, 0.03, 0.04, RAIL)


def courtyard(m):
    # Shops under the raised pool deck.
    slab(m, -12.0, -17.3, 5.6, -16.2, 0, 4.0, SHADE)
    slab(m, -10.45, -19.1, 5.6, -16.2, 3.78, 4.12, TRIM, bottom=True)
    slab(m, -12.0, -16.2, 5.6, 8.6, 0, 4.6, SHADE, "b9b3a6")
    slab(m, 5.6, -16.0, 8.55, 8.6, 0, 4.1, SHADE, ROOF)
    shops = m.wall((-12.0, -17.3), (5.6, -17.3))
    for i in range(5):
        s = 2.2 + i * 3.4
        shops.panel(s, 0.5, 2.7, 2.75, ROOM if i in (1, 4) else SHOP, 0.05)
        if m.detail:
            for d in (-1.35, -0.45, 0.45, 1.35):
                shops.panel(s + d, 0.5, 0.09, 2.75, GREY, 0.1)
        # Blank fascia panels. No lettering.
        shops.panel(s, 3.32, 2.7, 0.4, GREY, 0.09)
    base = m.wall((-21.9, -18.95), (-12.0, -18.95))
    for i in range(4):
        s = 1.4 + i * 2.35
        base.panel(s, 0.5, 1.9, 2.75, ROOM if i == 2 else SHOP, 0.05)
        if m.detail:
            for d in (-0.95, 0, 0.95):
                base.panel(s + d, 0.5, 0.09, 2.75, GREY, 0.1)
    base.panel(4.95, 3.35, 8.9, 0.45, GREY, 0.09)
    slab(m, -22.45, -20.2, -10.45, -18.9, 3.85, 4.1, TRIM, bottom=True)
    side = m.wall((-12.0, -18.95), (-12.0, -17.3))
    side.panel(0.8, 0.5, 1.2, 2.75, SHOP, 0.05)
    for x in (-19.5, -14.5, -7.5, -1.5, 3.8):
        m.light(x, -18.9, 3.5, 3.6, "ffc98f")

    # Rounded pool, coping and the clear windbreak toward the street.
    pool = [
        (-6.7, -10.6), (-3.1, -10.6), (-3.1, -7.4), (-2.1, -5.9), (-2.1, -2.9),
        (-3.1, -1.5), (-3.1, 1.5), (-6.7, 1.5), (-6.7, -1.5), (-7.7, -2.9),
        (-7.7, -5.9), (-6.7, -7.4),
    ]
    rim = [(-4.9 + (x + 4.9) * 1.14, -4.5 + (y + 4.5) * 1.06) for x, y in pool]
    m.prism(rim, 4.6, 4.68, "ece7db")
    m.cap(pool, 4.75, water("3f9fb4"))
    slab(m, -10.4, -16.15, 5.5, -16.07, 4.6, 5.65, glass("9fb9bb"))
    m.light(-4.9, -4.5, 4.9, 5.5, "7fd6e6")

    # Timber cabanas and the pale awning beside the tower.
    for i in range(4):
        y = -11.2 + i * 3.75
        slab(m, 1.95, y - 1.45, 5.0, y + 1.45, 6.95, 7.12, WOOD, bottom=True)
        slab(m, 4.88, y - 1.45, 5.0, y + 1.45, 4.6, 6.95, "a6764f")
        slab(m, 2.4, y - 1.05, 4.6, y + 1.05, 4.6, 5.05, "f4f0e6")
        if m.detail:
            for x in (2.02, 4.93):
                for dy in (-1.38, 1.38):
                    m.box(x, y + dy, 4.6, 0.12, 0.12, 2.35, WOOD)
            for dy in (-1.4, 1.4):
                for j in range(7):
                    m.box(3.45, y + dy, 4.85 + j * 0.3, 2.9, 0.05, 0.13, "a6764f", bottom=False)
    m.quad((5.1, -4.7, 7.35), (8.5, -4.7, 7.98), (8.5, 5.8, 7.98), (5.1, 5.8, 7.35), TRIM)
    m.quad((5.1, 5.8, 7.2), (8.5, 5.8, 7.83), (8.5, -4.7, 7.83), (5.1, -4.7, 7.2), SHADE)
    slab(m, 5.0, -4.7, 5.14, 5.8, 7.12, 7.35, TRIM, bottom=True)
    for y in (-4.4, 0.5, 5.5):
        m.box(5.15, y, 4.1, 0.14, 0.14, 3.05, GREY)
    if m.detail:
        for i in range(7):
            x = -9.0 + i * 1.6
            slab(m, x, -15.0, x + 0.75, -13.2, 4.6, 4.95, "f4f0e6")
            slab(m, x, -15.15, x + 0.75, -15.0, 4.6, 5.45, "f4f0e6")
    for x, y, h in (
        (-9.0, -10.4, 7.9), (-9.1, -14.4, 5.9), (-9.2, 5.6, 6.4), (-1.0, 5.9, 6.5),
        (-9.3, -2.4, 5.5),
    ):
        m.tree(x, y, 4.6, h, "palm")


def terrace(m):
    ground = pavers("c98f80")
    m.box(-0.45, -1.325, 0.0, 45.1, 41.95, 0.05, ground, bottom=False)
    # Low slotted wall with a round gate, kept free of names.
    for x0, x1 in ((-5.4, -1.35), (1.75, 4.3)):
        slab(m, x0, -21.1, x1, -20.75, 0.05, 1.45, WHITE)
        slab(m, x0, -20.75, x1, -20.2, 0.05, 1.3, WHITE, "5f7d4b")
        face = m.wall((x0, -21.1), (x1, -21.1))
        if m.detail:
            n = round((x1 - x0) / 0.62)
            for i in range(1, n):
                face.panel((x1 - x0) * i / n, 0.5, 0.17, 0.62, GREY, 0.03)
    n = 20 if m.detail else 10
    ends = [(cos(pi * 2 * i / n), sin(pi * 2 * i / n)) for i in range(n)]
    for y, back in ((-21.15, False), (-20.75, True)):
        for (a, b), (c, d) in zip(ends, ends[1:] + ends[:1]):
            p = [
                (0.2 + r * u, y, 1.42 + r * v)
                for r, u, v in ((1.0, a, b), (1.35, a, b), (1.35, c, d), (1.0, c, d))
            ]
            m.quad(*(p[::-1] if back else p), GREY)
    for r, flip in ((1.35, False), (1.0, True)):
        for (a, b), (c, d) in zip(ends, ends[1:] + ends[:1]):
            p = [
                (0.2 + r * a, -21.15, 1.42 + r * b), (0.2 + r * a, -20.75, 1.42 + r * b),
                (0.2 + r * c, -20.75, 1.42 + r * d), (0.2 + r * c, -21.15, 1.42 + r * d),
            ]
            m.quad(*(p if flip else p[::-1]), WHITE)
    for x0, x1 in ((-20.8, -17.4), (-15.6, -12.4)):
        slab(m, x0, -21.4, x1, -20.7, 0.05, 0.85, WHITE, "5f7d4b")


def build(m):
    terrace(m)
    low_wing(m)
    courtyard(m)
    tower(m)
    entrance(m)
