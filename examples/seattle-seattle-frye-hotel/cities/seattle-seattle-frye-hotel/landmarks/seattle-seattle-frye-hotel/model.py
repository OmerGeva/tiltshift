"""Frye Hotel. Yesler Way is on the negative Y side, Third Avenue South on negative X."""

from art import brick, ashlar, glass, metal, warm

PLACE = dict(
    name="Frye Hotel",
    at=[-122.33064157, 47.60146349],
    angle=180,
    group="attraction",
    view=[0, 0, 20, 18.55, 60, 217],
    replace=[[(-18.27, -16.9), (18.28, -16.9), (18.28, 17), (-9.5, 17), (-9.5, 18.5), (-18.27, 18.5)]],
    lot=dict(
        ground=[[-19.4, -18], [18.32, -18], [18.32, 17.05], [-9.45, 17.05], [-9.45, 18.55], [-19.4, 18.55]],
        surface="plaza",
    ),
)

E, W, N, S, S2 = -18.27, 18.28, -16.9, 17.0, 18.5  # wall planes
C0, C1 = -3.3, 4.5  # both light courts
EAST, WEST = -6.5, 12.1  # court back walls
BASE, BELT, ROOF, TOP = 9.4, 33.2, 40.75, 42.0

BRICK = brick("85766d")
SIDE = brick("a39385")
STONE = ashlar("e3dccb")
TRIM = "eee7d7"
SHADE = "cbc2b0"
GREEN = "3c5f52"
ROOFING = "b9b9b3"
METAL = metal("a5aba9")
DARK = glass("34434d")
FLOORS = [9.95 + 3.36 * i for i in range(7)] + [34.0]

BODY = [
    (E, N), (W, N), (W, C0), (WEST, C0), (WEST, C1), (W, C1), (W, S), (-9.5, S),
    (-9.5, S2), (E, S2), (E, C1), (EAST, C1), (EAST, C0), (E, C0),
]
STREET = [
    (-16.3, S2), (E, S2), (E, C1), (EAST, C1), (EAST, C0), (E, C0), (E, N), (W, N), (W, -14.9),
]


def offset(path, d):
    """Shift an axis-aligned path outward, to the right of its direction."""
    normals = []
    for (a, b), (c, e) in zip(path, path[1:]):
        length = abs(c - a) + abs(e - b)
        normals.append(((e - b) / length, -(c - a) / length))
    out = []
    for i, (x, y) in enumerate(path):
        near = {normals[max(0, i - 1)], normals[min(i, len(normals) - 1)]}
        out.append((x + d * sum(n[0] for n in near), y + d * sum(n[1] for n in near)))
    return out


def band(m, z, top, depth, tint, path=STREET, inside=0.35):
    m.prism(offset(path, depth) + offset(path, -inside)[::-1], z, top, tint, bottom=True)


def occupied(face, floor, bay):
    return (face * 37 + floor * 23 + bay * 41 + floor * bay * 7) % 13 in (0, 5)


def opening(m, w, s, z, width, height, light, out=0.05, sill=True, frame=GREEN):
    """One sash window. The same room is lit at both detail levels."""
    pane = warm("a9b2ab") if light else DARK
    if not m.detail:
        w.panel(s, z, width, height, pane, out)
        return
    w.panel(s, z - 0.06, width + 0.2, height + 0.14, frame, out)
    half = height / 2 - 0.04
    w.panel(s, z + 0.03, width - 0.08, half, pane, out + 0.035)
    w.panel(s, z + half + 0.1, width - 0.08, half, pane, out + 0.035)
    if sill:
        w.box(s, z - 0.21, width + 0.4, 0.3, 0.15, TRIM, out)


def quoin(m, w, s, z, top, width, teeth):
    """Terra-cotta pier with alternating long courses on its brick side."""
    w.panel(s, z, width, top - z, STONE, 0.055)
    if m.detail:
        count = 32
        step = (top - z) / count
        for i in range(0, count, 2):
            for side in teeth:
                w.panel(s + side * (width / 2 + 0.16), z + i * step, 0.32, step, STONE, 0.055)
        for i in range(1, count):
            w.panel(s, z + i * step, width, 0.05, SHADE, 0.065)


def yesler(m):
    w = m.wall((E, N), (W, N))
    pairs = [2.65, 4.75, 31.8, 33.9]
    singles = [8.75 + 2.722 * i for i in range(8)]
    for s, teeth in ((0.8, (1,)), (6.55, (-1, 1)), (30.0, (-1, 1)), (35.75, (-1,))):
        quoin(m, w, s, BASE, BELT, 1.55, teeth)
        w.panel(s, BELT, 1.55, 3.4, STONE, 0.055)
        if m.detail:
            w.box(s, BELT - 1.45, 0.85, 0.4, 1.4, TRIM, 0.1)
            w.box(s, BELT - 2.0, 0.42, 0.3, 0.6, TRIM, 0.1)
    for f, z in enumerate(FLOORS):
        for b, s in enumerate(sorted(pairs + singles)):
            opening(m, w, s, z, 1.3, 2.1, occupied(1, f, b))
    # Limestone-colored base with a taller portal on the center axis.
    w.box(w.length / 2, 5.0, w.length, 0.3, BASE - 5.0, STONE)
    for b, s in enumerate(pairs + singles):
        if b not in (7, 8):
            opening(m, w, s, 5.95, 1.35, 2.15, occupied(2, 1, b), 0.18)
            if m.detail:
                w.box(s, 8.15, 0.45, 0.2, 0.62, TRIM, 0.2)
    mid = w.length / 2
    for s in (mid - 3.35, mid + 3.35):
        w.box(s, 0, 1.4, 1.1, 8.55, STONE, 0.1)
        w.box(s, 4.55, 1.65, 1.5, 0.5, TRIM, 0.1)
        w.box(s, 7.9, 1.6, 1.5, 0.65, TRIM, 0.1)
    w.box(mid, 4.1, 5.4, 1.1, 1.2, STONE, 0.1)
    w.box(mid, 8.5, 8.4, 1.35, 1.1, STONE, 0.1)
    w.box(mid, 9.55, 8.8, 1.9, 0.28, TRIM, 0.1)
    w.box(mid, 5.2, 0.62, 0.8, 3.3, STONE, 0.1)
    for b, s in enumerate((mid - 1.45, mid + 1.45)):
        opening(m, w, s, 5.6, 1.8, 2.55, b == 0, 0.2)
    if m.detail:
        w.panel(mid, 8.72, 5.7, 0.56, SHADE, 0.8)  # blank name panel
        for s in (mid - 1.7, mid, mid + 1.7):
            w.box(s, 4.8, 0.4, 0.55, 0.5, TRIM, 0.65)
    w.panel(mid, 0.1, 4.9, 4, warm("d9a873"), 0.04)
    for s in (mid - 1.65, mid - 0.55, mid + 0.55, mid + 1.65):
        w.box(s, 0.1, 0.92, 0.12, 2.65, "9a6238", 0.12)
        if m.detail:
            w.panel(s, 0.75, 0.6, 1.7, glass("53503f"), 0.2)
    m.light(0, N - 1, 3.9, 5, "ffc988")
    shops(m, w, [(0.35, 4.6), (4.6, 9.2), (9.2, 14.2), (22.35, 27.2), (27.2, 31.7), (31.7, 36.2)], (1, 4))


def shops(m, w, bays, bright):
    """Dark green cast piers, bulkheads and large panes under a transom."""
    for i, (a, b) in enumerate(bays):
        mid, width = (a + b) / 2, b - a
        w.panel(mid, 0, width, 5, GREEN, 0.05)
        pane = warm("9ba9a2") if i in bright else DARK
        w.panel(mid, 0.75, width - 0.65, 2.55, pane, 0.1)
        w.panel(mid, 3.5, width - 0.65, 1.15, DARK, 0.1)
        if m.detail:
            for k in (-1, 1):
                w.box(mid + k * (width - 0.65) / 6, 0.75, 0.09, 0.12, 3.9, GREEN, 0.12)
    for s in sorted({v for bay in bays for v in bay}):
        w.box(s, 0, 0.55, 0.46, 5, GREEN, 0.05)
        if m.detail:
            w.box(s, 4.45, 0.7, 0.56, 0.32, "557a69", 0.05)


def third(m):
    """Two pale wings, each with one, two and one windows, around the court."""
    for k, (a, b) in enumerate((((E, S2), (E, C1)), ((E, C0), (E, N)))):
        w = m.wall(a, b)
        n = w.length
        w.panel(n / 2, 5, n, ROOF - 5, STONE, 0.03)
        w.box(n / 2, 5.0, n, 0.3, BASE - 5.0, STONE)
        bays = [3.0, n / 2 - 1.05, n / 2 + 1.05, n - 3.0]
        for f, z in enumerate(FLOORS):
            for i, s in enumerate(bays):
                opening(m, w, s, z, 1.3, 2.1, occupied(3 + k, f, i))
        for i, s in enumerate(bays):
            opening(m, w, s, 5.95, 1.35, 2.15, occupied(5 + k, 2, i), 0.18)
        if m.detail:
            for i in range(1, 32):
                z = BASE + (BELT - BASE) * i / 32
                for s in (0.85, n - 0.85):
                    w.panel(s, z, 1.7, 0.06, SHADE, 0.045)
            for s in (0.85, n - 0.85):
                w.box(s, BELT - 1.45, 0.85, 0.4, 1.4, TRIM, 0.08)
        shops(m, w, [(0.35, n / 3), (n / 3, n * 2 / 3), (n * 2 / 3, n - 0.35)], (k,))


def courts(m):
    # Low glazed lobby roof closes the Third Avenue court at street level.
    m.box((E + EAST) / 2, (C0 + C1) / 2, 0, EAST - E, C1 - C0, 6.4, STONE)
    w = m.wall((E, C1), (E, C0))
    w.box(w.length / 2, 5.95, w.length, 0.4, 0.75, TRIM)
    for i in range(3):
        s = 1.5 + 2.4 * i
        w.panel(s, 0.7, 1.75, 3.8, GREEN, 0.05)
        w.panel(s, 0.9, 1.45, 3.4, warm("a8ada0") if i == 1 else DARK, 0.09)
    apex = (-13.9, 0.95, 9.65)
    ring = [(-17, -1.5), (-10.8, -1.5), (-10.8, 3.4), (-17, 3.4)]
    for a, b in zip(ring, ring[1:] + ring[:1]):
        m.tri((*a, 6.9), (*b, 6.9), apex, glass("71878c"))
        if m.detail:
            m.beam((*a, 6.93), apex, 0.07, GREEN, 4)
    m.box(-13.9, 0.95, 6.4, 6.3, 5, 0.5, METAL, top=False)
    m.box((W + WEST) / 2, (C0 + C1) / 2, 0, W - WEST, C1 - C0, 6.45, SIDE, top=ROOFING)
    walls = [
        ((E, C1), (EAST, C1), STONE, 4), ((EAST, C1), (EAST, C0), STONE, 3), ((EAST, C0), (E, C0), STONE, 4),
        ((W, C0), (WEST, C0), None, 2), ((WEST, C0), (WEST, C1), None, 3), ((WEST, C1), (W, C1), None, 2),
    ]
    for face, (a, b, tint, count) in enumerate(walls):
        w = m.wall(a, b)
        if tint:
            w.panel(w.length / 2, 6.4, w.length, ROOF - 6.4, tint, 0.025)
        for f, z in enumerate(FLOORS):
            for i in range(count):
                s = w.length * (i + 0.5) / count
                opening(m, w, s, z, 1.15, 1.95, occupied(7 + face, f, i), sill=False)


def plain(m):
    """Alley and party walls. Bay positions here are estimates."""
    faces = [
        ((W, N), (W, C0), 5), ((W, C1), (W, S), 4),
        ((W, S), (-9.5, S), 9), ((-9.5, S2), (E, S2), 3),
    ]
    for face, (a, b, count) in enumerate(faces):
        w = m.wall(a, b)
        if face == 0:
            quoin(m, w, 0.8, BASE, BELT, 1.55, (1,))
            w.panel(0.8, 0, 1.55, BASE, STONE, 0.055)
            w.panel(0.8, BELT, 1.55, 6, STONE, 0.055)
        for f, z in enumerate(FLOORS):
            for i in range(count):
                margin = 1.9 if face == 0 else 0.6
                s = margin + (w.length - margin - 0.6) * (i + 0.5) / count
                opening(m, w, s, z, 1.2, 2.0, occupied(13 + face, f, i))
        if face < 2:
            for i in range(count):
                s = 2.2 + (w.length - 3) * (i + 0.5) / count
                opening(m, w, s, 5.95, 1.2, 1.9, False)
    # Alley fire escapes, seen as two platform stacks from above.
    for y in (-7.7, 7.6):
        for f, z in enumerate(FLOORS[:7]):
            m.box(W + 0.6, y, z - 0.25, 1.15, 3.5, 0.1, "4d5452")
            if m.detail:
                for yy in (y - 1.7, y + 1.7):
                    m.beam((W + 0.05, yy, z + 0.75), (W + 1.15, yy, z + 0.75), 0.03, "4d5452", 3)
                m.beam((W + 1.15, y - 1.7, z + 0.75), (W + 1.15, y + 1.7, z + 0.75), 0.035, "4d5452", 3)
                if f < 6:
                    m.beam((W + 0.75, y - 1.4, z - 0.15), (W + 0.75, y + 1.4, z + 3.1), 0.08, "4d5452", 4)


def crown(m):
    band(m, BASE, BASE + 0.32, 0.55, TRIM)
    band(m, 5.0, 5.28, 0.32, TRIM, STREET[5:])
    band(m, 5.0, 5.28, 0.32, TRIM, STREET[:3])
    band(m, BELT, BELT + 0.4, 0.6, TRIM)
    band(m, 36.65, 39.9, 0.12, STONE)
    band(m, 39.9, 40.4, 0.55, SHADE)
    band(m, 40.75, 41.35, 1.5, TRIM)
    band(m, 41.35, TOP, 1.85, STONE)
    if m.detail:
        band(m, 40.4, 40.75, 0.8, TRIM)
    # Paired scroll brackets are drawn as plain stepped blocks.
    runs = [
        (m.wall((E, N), (W, N)), [0.45, 1.25, 6.15, 6.95, 29.6, 30.4, 35.3, 36.1] + [10.11 + 2.722 * i for i in range(7)]),
        (m.wall((E, C0), (E, N)), [0.45, 1.25, 4.1, 6.8, 9.5, 12.35, 13.15]),
        (m.wall((E, S2), (E, C1)), [0.45, 1.25, 4.2, 7.0, 9.8, 12.75, 13.55]),
    ]
    for w, places in runs:
        for s in places:
            w.box(s, 39.3, 0.5, 1.35, 1.4, TRIM, 0.68)
            if m.detail:
                w.box(s, 37.75, 0.46, 0.9, 1.55, SHADE, 0.45)
                w.box(s, 37.1, 0.34, 0.5, 0.65, TRIM, 0.25)
    north = [8.75 + 2.722 * i for i in range(8)]
    eyes = [north + [3.7, 32.85], [3.0, 6.8, 10.6], [3.0, 7.0, 11.0]]
    for (w, _), spots in zip(runs, eyes):
        for s in spots:
            if m.detail:
                w.panel(s, 37.5, 1.15, 1.05, TRIM, 0.16)
            w.panel(s, 37.72, 0.62, 0.62, DARK, 0.19)
    # Low cresting ornaments on the cornice, in the rhythm seen from above.
    crests = [
        (runs[0][0], [-0.5, 5.6] + [8.7 + 2.74 * i for i in range(8)] + [31.1, 37.0]),
        (runs[1][0], [0.6, 3.6, 6.6, 9.6, 12.6]), (runs[2][0], [0.8, 3.8, 6.8, 9.8, 12.8]),
    ]
    for w, spots in crests:
        for s in spots:
            w.box(s, TOP, 1.15, 0.45, 0.36, SHADE, 1.45)
            if m.detail:
                w.box(s, TOP + 0.36, 0.55, 0.4, 0.3, TRIM, 1.45)
            else:
                w.panel(s, TOP + 0.36, 0.55, 0.3, TRIM, 1.65)


def roof(m):
    # Parapets on the plain sides.
    for x, y, w, d in [
        (W - 0.15, (-14.9 + C0) / 2, 0.3, C0 + 14.9), (W - 0.15, (C1 + S) / 2, 0.3, S - C1),
        (WEST - 0.15, (C0 + C1) / 2, 0.3, C1 - C0), ((W + WEST) / 2, C0 - 0.15, W - WEST, 0.3),
        ((W + WEST) / 2, C1 + 0.15, W - WEST, 0.3), ((W - 9.5) / 2, S - 0.15, W + 9.5, 0.3),
        (-12.9, S2 - 0.15, 6.8, 0.3),
    ]:
        m.box(x, y, ROOF, w, d, 0.72, SHADE, bottom=False)
    m.box(3.0, 0.9, ROOF, 7, 8.8, 2.6, "aaa69c", top="c6c5be", bottom=False)
    m.box(16.1, 11.0, ROOF, 3.2, 4.9, 2.4, "aaa69c", top="c6c5be", bottom=False)
    # Air handlers and their curbs beside the penthouse and the east court.
    for x, y, w, d, h in [
        (1.6, -5.4, 3.2, 1.7, 1.75), (1.5, 6.7, 3.4, 1.3, 1.75), (-13.6, -5.8, 2.6, 2.4, 2.4),
        (-9.7, -5.6, 4.6, 1.3, 1.5), (-13.6, 6.7, 2.6, 1.7, 2.1), (-9.4, 6.8, 3.6, 1.2, 1.5),
    ]:
        m.box(x, y, ROOF, w, d, h, METAL, bottom=False)
    for x, y in [(-14.5, -12.5), (-12.6, -12.3), (-8.4, -13), (-6.7, -13)]:
        m.box(x, y, ROOF, 1.0, 1.0, 0.4, GREEN, bottom=False)
    vents = [(11.6, -12), (2.2, -10.2), (-2.6, -9.7), (-7.6, -9.8), (7.4, -7.2), (-5.1, -6.1), (15.5, -7.4),
             (-5.1, 7.7), (7.3, 8.5), (1.2, 11.2), (-2.4, 11.2), (11.7, 11.4), (-14.2, 11.8), (-10, 14)]
    for i, (x, y) in enumerate(vents):
        m.box(x, y, ROOF, 0.75, 0.75, 0.55, "ccc9c0", bottom=False)
        if m.detail:
            m.column(x, y, ROOF + 0.55, 0.24, 0.55, METAL, 8)
    if m.detail:
        for x, y in [(1.7, -1.5), (1.7, 0.6), (4.4, 1.5)]:
            m.box(x, y, ROOF + 2.6, 1.4, 0.8, 0.3, METAL, bottom=False)


def build(m):
    m.prism(BODY, 0, ROOF, SIDE, cap=ROOFING)
    # Front brick lies just ahead of the common wall color.
    m.wall((E, N), (W, N)).panel((W - E) / 2, BASE, W - E, 36.65 - BASE, BRICK, 0.02)
    yesler(m)
    third(m)
    courts(m)
    plain(m)
    crown(m)
    roof(m)
