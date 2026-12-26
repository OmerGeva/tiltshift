"""The Majestic, 80 Eu Tong Sen Street. The street is on the negative Y side.

Plan size and bearing are approximate, from a machine-inferred footprint.
Heights and facade spacing are estimates made by eye. Lettering and the
figurative tile pictures are left out. Plain colored panels stand in for them.
"""
from math import cos, pi, sin

from art import brick, ceramic, glass, metal, warm

W, D = 26.6, 35.1
FRONT, BACK = -D / 2, D / 2
HALL = FRONT + 6.4  # the taller street block ends here

PLACE = dict(
    name="The Majestic",
    at=[103.84331025, 1.28472113],
    angle=50.5,
    group="attraction",
    view=[0, -8, 8.5, 19.35, 60, -34],
    detail=52,
    replace=[[[-W / 2, FRONT], [W / 2, FRONT], [W / 2, BACK], [-W / 2, BACK]]],
    lot=dict(ground=[-14.3, -19.5, 14.3, 18.5], surface="plaza"),
)

WHITE = "f0eee6"
SHADE = "dcdad1"
SIDE = "ddd6c6"
GRANITE = "7fa899"
GREEN = ceramic("72a06f")
DARK = ceramic("2b4640")
PINK = ceramic("d99a9b")
CREAM = ceramic("dfc48f")
PANE = glass("2c5a49")
MUNTIN = "3f8a63"

# Half-width and top of each parapet step, from the shoulders inwards.
STEPS = [(7.7, 16.2), (6.7, 17.1), (4.9, 17.65), (3.6, 18.25), (2.1, 18.9)]
WING = 15.0
FACE = FRONT - 0.35  # tiled frame stands proud of the wings


def sheet(m, x, y, z, w, h, paint):
    """One face toward the street."""
    a, b = x - w / 2, x + w / 2
    m.quad((a, y, z), (b, y, z), (b, y, z + h), (a, y, z + h), paint)


def opening(m, x, z, w, h, y, light=False, bars=2, cross=True):
    sheet(m, x, y - 0.03, z, w, h, warm("6d8a68") if light else PANE)
    if m.detail:
        for i in range(1, bars + 1):
            sheet(m, x, y - 0.06, z + h * i / (bars + 1) - 0.035, w, 0.07, MUNTIN)
        if cross:
            sheet(m, x, y - 0.06, z, 0.06, h, MUNTIN)


def surround(m, x, z, w, h, y, t=0.22):
    """Raised plaster moulding around an opening."""
    for s in (-1, 1):
        m.box(x + s * (w + t) / 2, y - 0.07, z - t, t, 0.18, h + 2 * t, WHITE, bottom=False)
    for a in (z - t, z + h):
        m.box(x, y - 0.07, a, w, 0.18, t, WHITE)


def street_block(m):
    y = (FRONT + HALL) / 2
    for s in (-1, 1):
        # Granite corner pier and recessed doorway under each wing.
        m.box(s * 12.45, y, 0, 1.7, 6.4, 3.9, GRANITE, top=False, bottom=False)
        m.box(s * 8.3, y, 0, 1.6, 6.4, 3.9, GRANITE, top=False, bottom=False)
        sheet(m, s * 10.35, FRONT + 1.6, 0, 2.5, 3.9, "33403b")
        m.box(s * 10.5, y, 3.9, 5.6, 6.4, WING - 3.9, WHITE, top=SHADE)
        # Dark tile band below the coping, on the street and the return.
        sheet(m, s * 10.5, FRONT - 0.03, 13.9, 5.6, 0.62, DARK)
        x = s * (W / 2 + 0.03)
        a, b = (FRONT, HALL) if s > 0 else (HALL, FRONT)
        m.quad((x, a, 13.9), (x, b, 13.9), (x, b, 14.52), (x, a, 14.52), DARK)
        if m.detail:
            sheet(m, s * 10.5, FRONT - 0.05, 14.17, 5.6, 0.08, GREEN)
            # Slim fluted corner with a small stepped cap.
            for i in range(3):
                m.box(s * (12.55 + i * 0.27), FRONT - 0.04, 3.9, 0.12, 0.14, 7.2,
                      WHITE, bottom=False)
            for z, w in ((11.1, 0.95), (11.75, 0.75), (12.3, 0.95), (12.5, 0.35)):
                m.box(s * 12.8, FRONT - 0.04, z, w, 0.22, 0.2, WHITE)
        opening(m, s * 10.15, 5.35, 1.35, 4.75, FRONT, s > 0, 4)
        if m.detail:
            surround(m, s * 10.15, 5.35, 1.35, 4.75, FRONT)
        for i, wx in enumerate((9.15, 11.3)):
            opening(m, s * wx, 11.95, 0.8, 1.15, FRONT, s < 0 and i == 1, 1)

        # Return wall of the street block.
        x = s * (W / 2 + 0.04)
        for dy, z, w, h in ((0, 5.35, 1.2, 4.75),):
            a, b = y + dy - s * w / 2, y + dy + s * w / 2
            m.quad((x, a, z), (x, b, z), (x, b, z + h), (x, a, z + h), PANE)
    # Inner lobby wall behind the open walkway.
    m.box(0, y + 1.6, 0, 15.0, 3.2, 3.9, "4a433b", top=False, bottom=False)


def frame(m):
    """Stepped tile screen, drawn once as a single silhouette."""
    outline = [(-STEPS[0][0], 3.9), (STEPS[0][0], 3.9)]
    right = []
    for i, (x, z) in enumerate(STEPS):
        right += [(x, z)]
        if i + 1 < len(STEPS):
            right += [(STEPS[i + 1][0], z)]
    outline += right + [(-x, z) for x, z in reversed(right)]
    back = FRONT + 0.55
    # Front, split into rectangles.
    for i, (x, z) in enumerate(STEPS):
        low = 15.25 if i == 0 else STEPS[i - 1][1]
        sheet(m, 0, FACE, low, 2 * x, z - low, GREEN)
        m.quad((x, back, low), (-x, back, low), (-x, back, z), (x, back, z), SHADE)
    m.quad((7.7, back, WING - 0.1), (-7.7, back, WING - 0.1),
           (-7.7, back, 15.25), (7.7, back, 15.25), SHADE)
    for s in (-1, 1):
        sheet(m, s * 7.05, FACE, 3.9, 1.3, 11.35, GREEN)
    sheet(m, 0, FACE + 0.12, 3.9, 12.8, 11.35, WHITE)
    # Edges of the screen, in dark tile.
    for (ax, az), (bx, bz) in zip(outline, outline[1:] + outline[:1]):
        m.quad((ax, FACE, az), (ax, back, az), (bx, back, bz), (bx, FACE, bz), DARK)
    y = FACE - 0.03
    # Dark coping lines follow each step.
    for i, (x, z) in enumerate(STEPS):
        inner = STEPS[i + 1][0] if i + 1 < len(STEPS) else 0
        for s in (-1, 1):
            sheet(m, s * (x + inner) / 2, y, z - 0.2, x - inner, 0.2, DARK)
            low = 3.9 if i == 0 else STEPS[i - 1][1] - 0.2
            sheet(m, s * (x - 0.09), y, low, 0.18, z - 0.2 - low, DARK)
    # Colored border, reduced to plain tile bands.
    for s in (-1, 1):
        sheet(m, s * 7.06, y, 4.5, 0.56, 11.0, PINK)
        sheet(m, s * 6.47, y, 3.9, 0.14, 11.35, DARK)
    sheet(m, 0, y, 15.5, 13.56, 0.5, PINK)
    sheet(m, 0, y, 15.18, 12.9, 0.14, DARK)
    if m.detail:
        blue, leaf = ceramic("405f9b"), ceramic("4c8a55")
        for s in (-1, 1):
            for i in range(14):
                sheet(m, s * 7.06, y - 0.02, 4.72 + i * 0.77, 0.34, 0.36,
                      blue if i % 2 else leaf)
        for i in range(16):
            sheet(m, (i - 7.5) * 0.8, y - 0.02, 15.6, 0.42, 0.3, leaf if i % 2 else blue)
        # Simple interlocking fret, an original pattern.
        rose = ceramic("b0596a")
        for s in (-1, 1):
            for x, z, w, h in ((5.6, 16.4, 1.6, 0.1), (5.6, 16.75, 1.6, 0.1),
                               (3.6, 16.4, 1.3, 0.1), (4.2, 16.4, 0.1, 0.85),
                               (3.6, 17.2, 1.3, 0.1), (3.0, 16.75, 0.1, 1.1),
                               (2.3, 17.75, 1.3, 0.1), (1.7, 16.5, 0.1, 1.3),
                               (2.3, 16.5, 1.1, 0.1)):
                sheet(m, s * x, y, z, w, h, rose if w > 1.5 else DARK)
    # Blank centre plaques.
    sheet(m, 0, y - 0.05, 16.15, 1.5, 1.0, DARK)
    sheet(m, 0, y - 0.07, 16.3, 1.2, 0.7, PINK)
    sheet(m, 0, y, 17.45, 1.1, 0.95, ceramic("a94e57"))
    sheet(m, 0, y - 0.03, 17.6, 0.8, 0.65, GREEN)


def windows(m):
    y = FACE + 0.12
    # Three rows on both sides. A few rooms are occupied.
    rows = [(4.95, 3.15, 3), (9.2, 0.85, 1), (11.75, 2.0, 2)]
    occupied = {(-1, 0, 1), (1, 2, 0), (1, 0, 2), (-1, 2, 2)}
    for s in (-1, 1):
        for r, (z, h, bars) in enumerate(rows):
            for i in range(3):
                opening(m, s * 4.75 + (i - 1) * 0.95, z, 0.68, h, y, (s, r, i) in occupied, bars, r < 2)
    # Tall centre bay: glass, plain tile panels, glass.
    tints = ["b0874f", "8e9fb5", "5c4656", "c07a78", "7b9468"]
    for i in range(5):
        x = (i - 2) * 1.06
        opening(m, x, 4.95, 0.76, 3.3, y, i in (1, 4), 3)
        opening(m, x, 11.65, 0.76, 2.2, y, i == 2, 2, False)
        sheet(m, x, y - 0.03, 8.3, 0.82, 3.3, CREAM)
        sheet(m, x, y - 0.05, 9.75, 0.46, 1.5, ceramic(tints[i]))
        sheet(m, x, y - 0.05, 8.65, 0.58, 0.72, ceramic("c99b45"))
        if m.detail:
            for z in (8.36, 9.48, 11.4):
                sheet(m, x, y - 0.05, z, 0.82, 0.14, DARK)
    for i in range(6):
        m.box((i - 2.5) * 1.06, y - 0.08, 4.9, 0.24, 0.2, 9.0, WHITE, bottom=False)
    for k in range(2 if m.detail else 1):
        t, out = 0.26, 0.14 - k * 0.05
        half, top = 2.9 + k * 0.28, 13.95 + k * 0.26
        for s in (-1, 1):
            m.box(s * half, y - out / 2, 4.7, t, out, top - 4.7, SHADE if k else WHITE, bottom=False)
        m.box(0, y - out / 2, top, 2 * half + t, out, t, SHADE if k else WHITE)


def canopy(m):
    y = FACE - 0.75
    m.box(0, y, 3.95, 13.2, 1.8, 0.32, WHITE, top="a5a59c")
    m.box(0, FACE - 1.5, 4.27, 13.2, 0.18, 0.12, WHITE)
    for x in (-6.0, -2.2, 2.2, 6.0):
        m.box(x, FRONT + 0.6, 0, 1.25, 1.7, 3.95, GRANITE, top=False, bottom=False)
        if m.detail:
            for dx in (-0.36, 0.36):
                m.box(x + dx, y - 0.2, 3.62, 0.3, 1.2, 0.33, WHITE)
    for i, x in enumerate((-4.1, 0, 4.1)):
        # Folding timber screens within the walkway.
        w = 3.0 if i == 1 else 2.3
        sheet(m, x, FRONT + 3.15, 0.15, w, 3.0, warm("8d6338") if i == 1 else "6d5138")
        if m.detail:
            for j in range(7):
                sheet(m, x + (j - 3) * w / 7, FRONT + 3.1, 0.15, 0.06, 3.0, "c39a5e")
        m.light(x, FRONT + 0.2, 3.5, 3.2, "ffbf84")
    if m.detail:
        for i in range(7):
            m.box((i - 3) * 1.95, FACE - 1.45, 4.39, 0.32, 0.2, 0.2, "4e5753")
    # Walkway paving.
    m.box(0, FRONT - 0.65, 0.0, 26.6, 2.3, 0.08, brick("a8614c"), bottom=False)
    m.box(0, FRONT + 1.6, 0.0, 26.6, 3.2, 0.08, brick("a8614c"), bottom=False)


def hall(m):
    """Lower auditorium with bracketed eaves. The roof form is an estimate."""
    half, eave, y = 12.7, 11.6, (HALL + BACK) / 2
    depth = BACK - HALL
    m.box(0, y, 0, 2 * half, depth, eave, SIDE, top=False, bottom=False)
    m.box(0, y, eave, 2 * half + 1.1, depth, 0.3, WHITE)
    # Shallow vaulted metal roof, below the street parapet.
    roof, z0 = "a9aaa4", eave + 0.3
    n = 8
    arc = [(-half * cos(pi * i / n), z0 + 2.55 * sin(pi * i / n) ** 0.85 if 0 < i < n else z0)
           for i in range(n + 1)]
    for (ax, az), (bx, bz) in zip(arc, arc[1:]):
        m.quad((ax, HALL, az), (bx, HALL, bz), (bx, BACK, bz), (ax, BACK, az), roof)
        m.tri((0, BACK, z0), (ax, BACK, az), (bx, BACK, bz), SIDE)
    # Bays along both flanks: octagons above, slim windows between.
    bay = depth / 6
    for s in (-1, 1):
        x = s * (half + 0.03)
        for i in range(6):
            cy = HALL + bay * (i + 0.5)
            if i % 2 == 0:
                ring = [(x + s * 0.02, cy + s * 0.55 * cos(pi * j / 4 + pi / 8),
                         8.2 + 0.85 * sin(pi * j / 4 + pi / 8)) for j in range(8)]
                for j in range(1, 7):
                    m.tri(ring[0], ring[j], ring[j + 1], WHITE)
                if m.detail:
                    small = [(x + s * 0.05, cy + (p[1] - cy) * 0.6, 8.2 + (p[2] - 8.2) * 0.6) for p in ring]
                    for j in range(1, 7):
                        m.tri(small[0], small[j], small[j + 1], PANE)
            else:
                a, b = cy - s * 0.4, cy + s * 0.4
                paint = warm("6d8a68") if (i, s) in ((3, 1), (1, -1)) else PANE
                m.quad((x, a, 5.4), (x, b, 5.4), (x, b, 8.6), (x, a, 8.6), paint)
            if m.detail:
                m.box(s * (half + 0.27), HALL + bay * i + 0.5, eave - 0.75, 0.52, 0.32, 0.75, WHITE)
                m.box(s * (half + 0.07), HALL + bay * i + 0.5, 0, 0.13, 0.13, eave - 0.75,
                      WHITE, top=False, bottom=False)
    # Plain service doors at the rear.
    for x in (-6, 6):
        m.quad((x + 1.1, BACK + 0.03, 0), (x - 1.1, BACK + 0.03, 0),
               (x - 1.1, BACK + 0.03, 2.6), (x + 1.1, BACK + 0.03, 2.6), "6f7772")


def build(m):
    street_block(m)
    frame(m)
    windows(m)
    canopy(m)
    hall(m)
    # Slim roof of the centre section between the wings.
    m.quad((-7.7, FRONT + 0.55, WING - 0.1), (7.7, FRONT + 0.55, WING - 0.1),
           (7.7, HALL, WING - 0.1), (-7.7, HALL, WING - 0.1), SHADE)
    m.quad((7.7, HALL, 11), (-7.7, HALL, 11), (-7.7, HALL, WING - 0.1), (7.7, HALL, WING - 0.1), WHITE)
    # Bare supports of the two rooftop signs. The characters are left out.
    for x in (-1.45, 1.45):
        m.box(x, FRONT + 0.1, 18.9, 0.14, 0.14, 0.75, metal("59615d"))
