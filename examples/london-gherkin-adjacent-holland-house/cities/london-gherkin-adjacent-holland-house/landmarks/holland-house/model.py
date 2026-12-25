"""Holland House, 1-4 and 32 Bury Street. The Gherkin front is on the negative Y side."""

from art import ceramic, glass, metal, warm

PLACE = dict(
    name="Holland House",
    at=[-0.07956418, 51.51420126],
    angle=-124.53,
    view=[1, -3, 9, 19.1, 57, 67],
    replace=[
        [
            [-23.4, -14.5], [13, -14.5], [13, 3.7], [23, 3.7], [23, 14.5],
            [12.4, 13.9], [12.4, 13.2], [-13.9, 13.2], [-13.9, 2], [-23.4, 2],
        ]
    ],
    lot=dict(
        ground=[
            [-23.7, -14.8], [13.2, -14.8], [13.2, 3.5], [23.3, 3.5], [23.3, 15],
            [12, 14.5], [12, 13.7], [-14.4, 13.7], [-14.4, 2.5], [-23.9, 2.5],
        ],
        surface="plaza",
    ),
)

FAIENCE = ceramic("a9ad9b")
PIER = ceramic("b5b8a5")
SHADE = "858a7b"
GRANITE = "292b31"
POLISH = "3b3e46"
STONE = "d5d0c2"
PALE = "dddcd3"
PARTY = "b9b4a7"
ROOF = "8f918d"
FRAME = "cbbf9d"
PANE = glass("3d5361")
SILL, FLOOR, BAY = 1.1, 3.0, 1.4


def occupied(i, floor, side):
    seed = (i + 1) * 73 ^ (floor + 1) * 151 ^ (side + 3) * 199
    return (seed * seed // 7 + seed * 31) % 101 < 23


def pane(m, w, s, z, wide, high, light, out):
    """The same rooms are lit at both levels of detail."""
    tint = warm("87969b") if light else PANE
    if m.detail:
        w.panel(s, z, wide, high, FRAME, out)
        w.panel(s, z + 0.06, wide - 0.12, high * 0.66 - 0.09, tint, out + 0.03)
        w.panel(s, z + high * 0.66 + 0.03, wide - 0.12, high * 0.34 - 0.09, tint, out + 0.03)
    elif light:
        w.panel(s, z + 0.06, wide - 0.12, high - 0.12, tint, out + 0.03)


def boss(m, w, s, z):
    """Square spandrel tile with a raised centre."""
    w.panel(s, z, 0.78, 0.74, SHADE, 0.05)
    a, b, tip = 0.3, 0.1, 0.2
    outer = [w.pt(s + x * a, z + 0.37 + y * a, 0.07) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    inner = [w.pt(s + x * b, z + 0.37 + y * b, tip) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    for i in range(4):
        j = (i + 1) % 4
        m.quad(outer[i], outer[j], inner[j], inner[i], PIER)
    m.quad(*inner, PIER)


def faience(m, a, b, bays, floors, margin, side, skip=()):
    """Closely set round piers, with windows and ornamental tiles between them."""
    w = m.wall(a, b)
    top = SILL + floors * FLOOR
    run = bays * BAY
    mid = margin + run / 2
    if not m.detail:
        for f in range(floors):
            w.panel(mid, SILL + f * FLOOR + 0.12, run, 1.95, PANE, 0.02)
    for f in range(floors):
        z = SILL + f * FLOOR
        for i in range(bays):
            if f == 0 and i in skip:
                continue
            s = margin + (i + 0.5) * BAY
            pane(m, w, s, z + 0.12, 0.92, 1.95, occupied(i, f, side), 0.02)
            if m.detail and f < floors - 1:
                boss(m, w, s, z + 2.18)
        if m.detail:
            w.box(mid, z + 2.07, run, 0.16, 0.09, SHADE, 0.05)
    # Pierced parapet: alternating dark openings below rounded pier heads.
    w.box(mid, top - 0.02, run, 0.26, 0.6, FAIENCE, -0.03)
    if m.detail:
        for i in range(bays):
            for dx in (-0.2, 0.2):
                x, z = margin + (i + 0.5) * BAY + dx, top - 0.52
                m.quad(w.pt(x, z, 0.05), w.pt(x + 0.15, z + 0.22, 0.05),
                       w.pt(x, z + 0.44, 0.05), w.pt(x - 0.15, z + 0.22, 0.05), "4c5049")
    for i in range(bays + 1):
        low = 4.0 if any(k in skip for k in (i - 1,)) and i in skip else SILL
        x, y = w.xy(margin + i * BAY, 0.02)
        n = 8 if m.detail else 5
        m.column(x, y, low, 0.27, top + 0.62 - low, PIER, n, cap=False, phase=w.angle)
        m.column(x, y, top + 0.62, 0.27, 0.22, PIER, n, upper=0.1, phase=w.angle)


def plinth(m, a, b, margin, bays, skip=()):
    w = m.wall(a, b)
    w.box(w.length / 2, 0, w.length, 0.42, SILL - 0.12, GRANITE, 0.02)
    w.box(w.length / 2, SILL - 0.12, w.length, 0.3, 0.12, POLISH, 0.02)
    if m.detail:
        for i in range(bays):
            if i not in skip:
                w.panel(margin + (i + 0.5) * BAY, 0.12, 0.85, 0.48, "101216", 0.24)


def granite_pier(m, w, s, width, top, depth=0.5):
    """Polished end pier with a pointed head."""
    w.box(s, 0, width, depth, top, GRANITE, 0)
    out = depth / 2
    m.tri(w.pt(s - width / 2, top, out), w.pt(s + width / 2, top, out), w.pt(s, top + 0.8, 0.02), GRANITE)


def portal(m, w, s, width, high, opening):
    """Blank granite surround, without the lettering above the door."""
    w.box(s, 0, width, 0.95, high, GRANITE, 0)
    w.box(s, high, width + 0.12, 1.05, 0.13, POLISH, 0)
    w.panel(s, 0.05, opening, high - 1.15, "14161a", 0.49)
    w.panel(s, 0.12, opening - 0.5, high - 1.6, warm("8d7653"), 0.52)
    if m.detail:
        w.box(s, 0.05, 0.09, 0.06, high - 1.3, "6c5b41", 0.53)
        w.box(s, high - 1.55, opening - 0.3, 0.06, 0.09, "6c5b41", 0.53)
        w.box(s, 0, opening + 0.2, 0.3, 0.12, POLISH, 0.6)
    p = w.pt(s, 2.5, 0.9)
    m.light(*p, 3.2, "ffc783")


def plain(m, a, b, z, floors, bays, side, wide=0.95, high=1.75, skip=()):
    """Simple office windows on the rebuilt faces."""
    w = m.wall(a, b)
    for f in range(floors):
        for i in range(bays):
            if (f, i) in skip:
                continue
            s = w.length * (i + 0.5) / bays
            light = occupied(i, f, side)
            if m.detail:
                pane(m, w, s, z + f * FLOOR, wide, high, light, 0.03)
            else:
                w.panel(s, z + f * FLOOR, wide, high, warm("87969b") if light else PANE, 0.04)


def rail(m, points, z):
    if m.detail:
        for a, b in zip(points, points[1:]):
            m.beam((*a, z + 1), (*b, z + 1), 0.035, "5b6063", 4)
            m.beam((*a, z + 0.5), (*b, z + 0.5), 0.025, "5b6063", 3)
            steps = max(1, round(((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) ** 0.5 / 2))
            for i in range(steps + 1):
                x, y = (p + (q - p) * i / steps for p, q in zip(a, b))
                m.beam((x, y, z), (x, y, z + 1), 0.03, "5b6063", 3)


def main_block(m):
    top = SILL + 5 * FLOOR
    ring = [(-23.4, -14.2), (13, -14.2), (13, 13.2), (-13.9, 13.2), (-13.9, 2), (-23.4, 2)]
    well = [(-10, -7), (-10, -0.6), (-1.6, -0.6), (-1.6, -7)]
    m.sides(ring, 0, ring, top, FAIENCE)
    m.cap(ring, top, ROOF, [well])
    # The later top floor sits just behind the original pierced parapet.
    upper = [(-23, -13.45), (12.6, -13.45), (12.6, 12.8), (-13.5, 12.8), (-13.5, 1.6), (-23, 1.6)]
    m.sides(upper, top, upper, 19.1, PALE)
    m.cap(upper, 19.1, ROOF, [well])
    for a, b in zip(upper, upper[1:] + upper[:1]):
        w = m.wall(a, b)
        w.box(w.length / 2, 19.0, w.length + 0.2, 0.3, 0.4, STONE, -0.05)
    # Central light well, open to the sky.
    m.sides(well, 3.2, well, 19.1, "e3e3dc")
    m.quad(*[(x, y, 3.2) for x, y in well[::-1]], glass("6f8790"))
    for a, b in zip(well, well[1:] + well[:1]):
        w = m.wall(a, b)
        for f in range(5):
            w.panel(w.length / 2, 4.2 + f * FLOOR, w.length - 1, 1.6, PANE, 0.04)
        w.box(w.length / 2, 19.1, w.length + 0.3, 0.3, 0.45, STONE, -0.1)

    a, b = (-23.4, -14.2), (13, -14.2)
    door = (7, 8, 9)
    faience(m, a, b, 24, 5, 1.4, 0, door)
    plinth(m, a, b, 1.4, 24, door)
    w = m.wall(a, b)
    for s in (0.7, 35.7):
        granite_pier(m, w, s + (0.04 if s > 1 else -0.04), 1.44, 13.1)
        w.box(s, 13.1, 1.4, 0.34, 3.6, FAIENCE, 0)
    portal(m, w, 1.4 + 8.5 * BAY, 4.1, 4.15, 2.3)
    t = m.wall((-23, -13.45), (12.6, -13.45))
    if not m.detail:
        t.panel(17.8, 16.75, 24 * BAY, 1.8, PANE, 0.02)
    for i in range(24):
        pane(m, t, 1 + (i + 0.5) * BAY, 16.75, 0.95, 1.8, occupied(i, 5, 0), 0.02)
        if not m.detail and i:
            t.panel(1 + i * BAY, 16.75, 0.42, 1.8, PALE, 0.06)
    # Rendered party walls, with a few windows above Renown House.
    for c, d in (((13, -13.9), (13, 3.7)), ((-23.4, 2), (-23.4, -13.9))):
        q = m.wall(c, d)
        q.panel(q.length / 2, 0, q.length, top, PARTY, 0.02)
    plain(m, (12.6, -9), (12.6, 2), 16.8, 1, 5, 8, 0.95, 1.5)
    # Rebuilt rear at the end of Heneage Lane, with plain stone courses.
    r = m.wall((12.4, 13.2), (-13.9, 13.2))
    r.panel(r.length / 2, 0, r.length, top, STONE, 0.02)
    plain(m, (12.4, 13.24), (-13.9, 13.24), SILL + 0.4, 5, 10, 3)
    plain(m, (-13.94, 13.2), (-13.94, 2), SILL + 0.4, 5, 4, 4)
    plain(m, (12.2, 12.8), (-13.1, 12.8), 16.8, 1, 9, 10, 0.95, 1.5)
    if m.detail:
        for f in range(1, 6):
            r.box(r.length / 2, f * FLOOR + 0.3, r.length, 0.1, 0.14, PALE, 0.05)


def south_wing(m):
    top = SILL + 4 * FLOOR
    ring = [(13, 3.7), (22.7, 3.7), (22.7, 13), (21.5, 14.13), (12.4, 13.6), (12.4, 3.7)]
    m.prism(ring, 0, top, FAIENCE, ROOF)
    q = m.wall((13, 3.7), (22.4, 3.7))
    q.panel(q.length / 2, 0, q.length, top, PARTY, 0.02)
    first = [(12.4, 3.7), (21.6, 3.7), (21.6, 13), (12.4, 12.5)]
    m.prism(first, top, top + 3.05, FAIENCE, ROOF)
    second = [(12.4, 3.9), (20.1, 3.9), (20.1, 11.6), (12.4, 11.6)]
    m.prism(second, top + 3.05, 19.1, PALE, ROOF)
    for shape, z in ((first, top + 2.95), (second, 19.0)):
        for i in range(3):
            w = m.wall(shape[i], shape[i + 1])
            w.box(w.length / 2, z, w.length + 0.2, 0.28, 0.4, STONE if z > 17 else PIER, -0.05)

    a, b = (22.7, 3.7), (22.7, 14.2)
    faience(m, a, b, 6, 4, 0.85, 1)
    plinth(m, a, (22.7, 13), 0.85, 6)
    w = m.wall(a, b)
    granite_pier(m, w, 0.36, 0.84, 11.2)
    w.box(0.4, 11.2, 0.8, 0.3, 2.5, FAIENCE, 0)
    # The blocked second entrance to number 32.
    w.box(0.85 + 1.5 * BAY, 0, 2.5, 0.7, 3.7, GRANITE, 0)
    for dx in (-0.47, 0.47):
        w.panel(0.85 + 1.5 * BAY + dx, 1.35, 0.75, 1.5, warm("87969b") if dx < 0 else PANE, 0.38)
    plain(m, (21.6, 4), (21.6, 12.7), top + 0.45, 1, 6, 5, 0.95, 1.8)
    plain(m, (20.1, 4.2), (20.1, 11.3), top + 3.55, 1, 5, 6, 0.95, 1.5)

    # Corner block. A plain stepped prow stands in for the carved ship.
    m.box(21.85, 13.6, 0, 1.3, 1.3, 11.2, GRANITE)
    m.box(21.85, 13.6, 11.2, 1.24, 1.24, 2.4, FAIENCE)
    m.box(22.2, 13.72, 0, 1.56, 1.5, 1.7, POLISH)
    stem = [(21.5, 13.1), (22.62, 13.1), (22.62, 14.28), (21.5, 14.28)]
    bow = [(21.45, 13.02), (22.72, 13.02), (22.98, 14.47), (21.45, 14.4)]
    m.prism(stem, 1.7, 4.3, POLISH, GRANITE, bow)
    m.prism([(21.8, 13.2), (22.6, 13.2), (22.85, 14.4), (21.8, 14.35)], 4.3, 4.9, POLISH, GRANITE)

    # Later pale return, with the present entrance facing the forecourt.
    c, d = (20.9, 14.14), (12.4, 13.64)
    e = m.wall(c, d)
    e.panel(e.length / 2, 0, e.length, top + 0.3, STONE, 0.02)
    e.box(e.length / 2, top + 0.1, e.length, 0.3, 0.3, PALE, 0)
    plain(m, (20.9, 14.18), (12.4, 13.68), SILL + 0.3, 4, 6, 2, 0.85, 1.9,
          {(0, i) for i in range(1, 5)})
    if m.detail:
        for i in range(7):
            e.box(e.length * i / 6, SILL, 0.2, 0.16, top - SILL, PALE, 0.04)
    portal(m, e, e.length / 2, 4.2, 3.8, 2.7)
    plain(m, (21.2, 12.98), (12.9, 12.53), top + 0.45, 1, 6, 7, 0.9, 1.7)


def rooftop(m):
    # Set-back office storey, louvred plant and the later stair tower.
    m.box(-0.5, 6.4, 19.1, 16.5, 11.4, 3.0, PALE, top=ROOF)
    plain(m, (-8.75, 0.7), (7.75, 0.7), 19.95, 1, 10, 8, 0.95, 1.5)
    m.box(-0.5, 6.4, 22.1, 17, 11.9, 0.2, STONE)
    rail(m, [(-8.8, 12), (-8.8, 0.6), (7.7, 0.6)], 22.3)
    m.box(1, 7.4, 22.3, 13, 8.2, 3.75, metal("b9bdbb"))
    m.box(1, 7.4, 26.05, 13.5, 8.7, 0.55, "d3cfc0")
    if m.detail:
        for a, b in (((-5.5, 3.3), (7.5, 3.3)), ((-5.5, 11.5), (-5.5, 3.3)), ((7.5, 11.5), (-5.5, 11.5))):
            w = m.wall(a, b)
            for i in range(8):
                w.box(w.length / 2, 22.6 + i * 0.43, w.length, 0.08, 0.1, "8d9391", 0.04)
    m.box(12, 8.1, 16, 8, 8.6, 7.4, PALE)
    m.box(12, 8.1, 23.4, 8.5, 9.1, 0.18, STONE)
    m.box(12, 8.1, 23.58, 7, 7.6, 2.5, PALE)
    m.box(12, 8.1, 26.08, 7.2, 7.8, 0.14, STONE)
    if m.detail:
        for z in (20.8, 21.4):
            m.box(16.02, 8, z, 0.06, 0.65, 0.3, "6c716f")

    # Smaller stair and lift housings near the north end.
    m.box(-18.5, -4.5, 19.1, 6.8, 5.4, 2.75, PALE, top=ROOF)
    m.box(-18.5, -4.5, 21.85, 7.1, 5.7, 0.14, STONE)
    m.box(-13.1, -4.3, 19.1, 4, 4.6, 2.55, STONE, top=ROOF)
    m.box(-20, -7.23, 19.2, 0.95, 0.07, 2.05, "616967")
    for x, y, w, d, h in ((6, -8, 2.6, 1.7, 1.2), (2.2, -8.3, 1.8, 1.6, 1.0), (-17.5, 0.2, 2, 1.1, 0.9)):
        m.box(x, y, 19.1, w, d, h, metal("aab0ae"))
        if m.detail:
            m.column(x, y, 19.1 + h, 0.42, 0.1, "565c5c", 10)
    rail(m, [(-22.7, -12.9), (12.3, -12.9)], 19.1)
    m.beam((-15.5, -11.7, 19.1), (-15.5, -11.7, 25.4), 0.07, "e4e4de", 5)
    # Plain pennant, seen from both sides.
    flag = [(-15.5, -11.7, 24.1), (-13.7, -11.5, 24), (-13.7, -11.5, 25.1), (-15.5, -11.7, 25.2)]
    m.quad(*flag, "a94742")
    m.quad(*flag[::-1], "a94742")


def build(m):
    main_block(m)
    south_wing(m)
    rooftop(m)
