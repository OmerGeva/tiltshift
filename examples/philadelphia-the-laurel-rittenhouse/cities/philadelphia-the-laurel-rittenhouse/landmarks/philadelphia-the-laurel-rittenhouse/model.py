"""The Laurel Rittenhouse. +X runs east along Walnut Street, which is on the negative Y side."""

from zlib import crc32

from art import ashlar, clear_glass, glass, leaf, lit, metal, pavers, silvered, warm

# Lot edges are the walls around the then-empty site in the 2015 USGS survey.
TOWER_LOT = (-15.0, -21.0, 14.5, 21.6)
WING_LOT = (-61.0, 25.7, -7.8, 51.8)


def ring(w, s, e, n):
    return [(w, s), (e, s), (e, n), (w, n)]


PLACE = dict(
    name="The Laurel Rittenhouse",
    at=[-75.17297044, 39.95069169],
    angle=-9.2,
    view=[-3, 4, 90, 17.15, 60, -38],
    replace=[ring(*TOWER_LOT), ring(*WING_LOT)],
    lot=dict(
        # A narrow strip under the deck joins the two halves across Moravian Street.
        ground=[
            (-15.6, -22.0), (15.1, -22.0), (15.1, 22.0), (-11.0, 22.0),
            (-11.0, 25.3), (-7.3, 25.3), (-7.3, 52.6), (-61.8, 52.6),
            (-61.8, 25.3), (-12.0, 25.3), (-12.0, 22.0), (-15.6, 22.0),
        ],
        surface="plaza",
    ),
)

BAND = "e3dfd3"
SOFFIT = "cfcabd"
BLUE = glass("4d7197")
DEEP = glass("33475e")
CLEAR = glass("6f93b2")
STONE = ashlar("d6d0c2")
DARK = metal("4a4e55")
MULLION = metal("8a97a5")
GUARD = clear_glass("a9c8d8")
ROOM = ("8199ad", "8c9fae", "7790a6")

LOW, BREAK, UPPER, SHOULDER, TOP = 17.5, 90.1, 97.4, 174.0, 184.1
LOW_FLOORS, UPPER_FLOORS = 22, 21


def chance(*key):
    return crc32(repr(key).encode()) % 1000 / 1000


def strip(m, wall, a, b, z, h, tint, out, lips):
    """A spandrel. The lips give it real thickness close up."""
    wall.panel((a + b) / 2, z, b - a, h, tint, out)
    if lips:
        for level, flip in ((z + h, False), (z, True)):
            p = [wall.pt(a, level, out), wall.pt(b, level, out), wall.pt(b, level), wall.pt(a, level)]
            m.quad(*(p[::-1] if flip else p), tint)


def bays(m, wall, name, a, b, z0, floors, step):
    """Banded apartment floors, with the same few occupied rooms in both meshes."""
    n = max(1, round((b - a) / 3.1))
    w = (b - a) / n
    for i in range(floors):
        z = z0 + i * step
        strip(m, wall, a, b, z - 0.42, 0.84, BAND, 0.2, m.detail)
        for j in range(n):
            if chance(name, z0, i, j) < 0.12:
                color = ROOM[int(chance(i, j, name) * 3)]
                wall.panel(a + (j + 0.5) * w, z + 0.5, w * 0.8, step - 1.05, warm(color), 0.05)
    if m.detail:
        for j in range(n * 2 + 1):
            s = min(max(a + j * w / 2, a + 0.07), b - 0.07)
            wall.panel(s, z0, 0.11, floors * step, MULLION, 0.09)


def frame(m, wall, s, z0, z1):
    """A pale vertical edge beside a balcony channel."""
    wall.panel(s, z0 - 0.42, 0.55, z1 - z0 + 0.84, BAND, 0.24)


def balcony(m, x0, y0, x1, y1, z, sides):
    """One slab and a glass guard on its open sides, given as edges of its ring."""
    r = ring(x0, y0, x1, y1)
    for k in sides:
        (a, b), (c, d) = r[k], r[(k + 1) % 4]
        m.quad((a, b, z - 0.14), (c, d, z - 0.14), (c, d, z + 0.14), (a, b, z + 0.14), SOFFIT)
    m.cap(r[::-1], z - 0.14, SOFFIT)
    if m.detail:
        m.cap(r, z + 0.14, SOFFIT)
    if m.detail:
        for k in sides:
            wall = m.wall(r[k], r[(k + 1) % 4])
            wall.panel(wall.length / 2, z + 0.14, wall.length, 0.95, GUARD, 0.0)
            wall.panel(wall.length / 2, z + 1.09, wall.length, 0.08, DARK, 0.01)


def shaft(m, name, w, s, e, n, cut, east, z0, floors, step):
    """One of two stacked apartment blocks. `cut` is where the east bay stops."""
    top = z0 + floors * step
    m.prism([(w, s), (east, s), (east, cut), (e, cut), (e, n), (w, n)], z0, top, BLUE, cap="b9b6ad", bottom=True)
    faces = dict(
        south=(m.wall((w, s), (east, s)), [(0, 4.0), (6.9, east - w - 2.7)]),
        east=(m.wall((east, s), (east, cut)), [(2.7, cut - s)]),
        corner=(m.wall((e, cut), (e, n)), [(2.9, n - cut)]),
        north=(m.wall((e, n), (w, n)), [(0, 7.4), (10.1, e - w - 2.6)]),
        west=(m.wall((w, n), (w, s)), [(7.6, n - s)]),
    )
    for side, (wall, parts) in faces.items():
        for a, b in parts:
            bays(m, wall, name + side, a, b, z0, floors, step)
        strip(m, wall, parts[-1][0], parts[-1][1], top - 0.42, 0.84, BAND, 0.21, m.detail)
    south, north, west, edge = (faces[k][0] for k in ("south", "north", "west", "corner"))
    # Dark recessed channels behind each balcony stack.
    for wall, a, b in ((south, 4.0, 6.9), (south, east - w - 2.7, east - w), (north, 7.4, 10.1),
                       (north, e - w - 2.6, e - w), (edge, 0, 2.9), (faces["east"][0], 0, 2.7)):
        wall.panel((a + b) / 2, z0, b - a, top - z0, DEEP, 0.03)
    frame(m, south, 6.9, z0, top)
    frame(m, faces["east"][0], cut - s - 0.28, z0, top)
    frame(m, north, 10.1, z0, top)
    frame(m, west, 7.6, z0, top)
    for i in range(floors):
        z = z0 + i * step
        balcony(m, w + 4.15, s - 1.35, w + 6.6, s, z, (3, 0, 1))
        balcony(m, east - 2.7, s - 1.35, east + 1.1, s + 2.6, z, (3, 0, 1, 2))
        balcony(m, e, cut + 0.1, e + 1.5, cut + 2.8, z, (0, 1, 2))
        balcony(m, e - 9.95, n, e - 7.55, n + 1.0, z, (1, 2, 3))
        balcony(m, w - 0.7, n - 0.1, w + 2.5, n + 1.0, z, (1, 2, 3))
    if m.detail:
        # Smooth full-height glazing at the north end of the west face.
        for k in range(1, 5):
            west.panel(k * 1.52, z0, 0.1, top - z0, MULLION, 0.06)
        for i in range(0, floors, 2):
            west.panel(3.65, z0 + i * step, 7.2, 0.1, MULLION, 0.07)


def crown(m):
    w, s, e, n = -11.2, -13.9, 11.0, 19.4
    outer, inner = ring(w, s, e, n), ring(w + 0.6, s + 0.6, e - 0.6, n - 0.6)
    roof = 176.6
    m.prism(outer, SHOULDER, TOP, silvered("7f9db8"), cap=False)
    m.cap(outer, TOP, "e6e6e1", holes=[inner])
    for (a, b) in zip(inner, inner[1:] + inner[:1]):
        m.quad((*b, roof), (*a, roof), (*a, TOP), (*b, TOP), "d9d8d2")
    m.cap(inner, roof, "b3b1aa")
    # Cooling plant at the north end, then the pale lift house and lower units.
    m.box(1.6, 13.4, roof, 7.0, 8.0, 4.4, metal("aebdca"))
    for y in (11.5, 15.3):
        m.column(1.6, y, roof + 4.4, 1.6, 0.45, metal("78858f"), 16 if m.detail else 8, cap="39424b")
        if m.detail:
            for a in (0, 1.05, 2.1):
                m.box(1.6, y, roof + 4.86, 2.9, 0.26, 0.05, "a7b2ba", angle=a)
    m.box(2.6, 0.6, roof, 6.6, 10.6, 5.4, "eeeeea")
    m.box(-0.6, -5.2, roof, 9.6, 4.4, 3.6, "e4e4de")
    m.box(-4.8, 3.2, roof, 2.4, 6.6, 2.6, metal("a9b0b5"))
    m.box(-4.6, 13.0, roof, 3.0, 4.6, 2.2, metal("9aa9b4"))
    m.box(1.2, -10.2, roof, 6.4, 1.8, 1.5, metal("9ca2a6"))
    for x, y in outer:
        m.box(x * 0.975, y * 0.975, TOP, 0.34, 0.34, 0.4, lit("d9533f"))
    if m.detail:
        for wall in m.walls(outer):
            count = round(wall.length / 1.6)
            for i in range(1, count):
                wall.panel(wall.length * i / count, SHOULDER, 0.09, TOP - SHOULDER, metal("a3b5c4"), 0.04)
            for z in (177.3, 180.7):
                wall.panel(wall.length / 2, z, wall.length, 0.1, metal("a3b5c4"), 0.05)
        for x in (-7.5, 8.2):
            for y in (-9, -2, 8, 16):
                m.box(x, y, roof, 1.1, 1.5, 1.0, metal("8f979c"))


def base(m):
    """Three storeys of pale stone piers and shop windows, below a dark recess."""
    w, s, e, n = TOWER_LOT
    w, s, e, n = w + 0.25, s + 0.25, e - 0.25, n - 0.25
    m.box((w + e) / 2, (s + n) / 2 + 0.35, 0, e - w - 0.7, n - s - 0.7, 13.6, DEEP, top=False, bottom=False)
    m.box((w + e) / 2, (s + n) / 2, 12.4, e - w, n - s, 1.5, STONE, top="aaa79e")
    m.box(-0.2, 1.2, 13.9, 23.6, 37.2, LOW - 13.9, DEEP, top=False, bottom=False)
    front = m.wall((w, s), (e, s))
    piers = [0.7, 6.4, 12.1, 16.9, 22.6, front.length - 0.7]
    for p in piers:
        front.box(p, 0, 1.4, 0.8, 12.4, STONE, -0.4)
    front.box(front.length / 2, 6.0, front.length, 0.6, 0.9, STONE, -0.35)
    for k, (a, b) in enumerate(zip(piers, piers[1:])):
        mid, width = (a + b) / 2, b - a - 1.8
        for z, h in ((0.4, 5.0), (7.3, 4.7)):
            # Shop light appears in separate panes, broken by dark ones.
            for j in range(3):
                pane = warm("a3a59f") if chance(k, j, h) < (0.55 if z < 1 else 0.3) else CLEAR
                front.panel(mid + (j - 1) * width / 3, z, width / 3 - 0.18, h, pane, -0.62)
    front.box(14.5, 4.1, 4.6, 1.9, 0.3, DARK, 0.35)
    for wall, tail in ((m.wall((w, n), (w, s)), "w"), (m.wall((e, s), (e, n)), "e"), (m.wall((e, n), (w, n)), "n")):
        wall.box(wall.length / 2, 0, wall.length, 0.7, 12.4, STONE if tail == "n" else "b9b4a8", -0.36)
    back = m.wall((e, n), (w, n))
    for p in (4.2, 10.4, 16.6):
        back.panel(p, 0.1, 4.4, 4.3, metal("6d7277"), 0.03)
    for x in (-9.5, 0, 9):
        m.light(x, s - 0.8, 3.6, 5, "ffcf96")
    if m.detail:
        # Terrace guards on the base and along the setback at mid-height.
        front.panel(front.length / 2, 13.9, front.length, 1.0, CLEAR, -0.15)
        for p in piers:
            front.box(p, 12.1, 1.6, 0.95, 0.3, "e4dfd3", -0.42)


def wing(m):
    """The low wing on Sansom Street, and the deck that joins it to the tower."""
    w, s, e, n = WING_LOT
    w, s, e, n = w + 0.3, s + 0.3, e - 0.2, n - 0.2
    split = -26.0
    blocks = [(w, split, 16.4, 4), (split, e, 12.4, 3)]
    for a, b, h, floors in blocks:
        m.box((a + b) / 2, (s + n) / 2, 0, b - a, n - s, h, DARK, top=pavers("9d9b93"), bottom=False)
    # The deck clears Moravian Street.
    m.box((split + e) / 2, (TOWER_LOT[3] + s) / 2, 8.8, e - split, s - TOWER_LOT[3] + 0.6, 3.6, DARK, top=pavers("9d9b93"))
    sides = [
        ("sw", m.wall((w, s), (split, s)), 7, 4), ("w", m.wall((w, n), (w, s)), 5, 4),
        ("nw", m.wall((split, n), (w, n)), 7, 4), ("ne", m.wall((e, n), (split, n)), 4, 3),
        ("se", m.wall((split, s), (e, s)), 4, 3),
    ]
    for name, wall, count, floors in sides:
        pitch = wall.length / count
        for f in range(floors):
            z, h = (0.5, 3.9) if f == 0 else (1.3 + f * 4.0, 2.75)
            if name == "se" and f == 2:
                continue
            for j in range(count):
                mid = (j + 0.5) * pitch
                for k in (-1, 1):
                    chosen = chance(name, f, j, k) < (0.4 if f == 0 else 0.2)
                    wall.panel(mid + k * pitch * 0.205, z, pitch * 0.38, h, warm("94a1a8") if chosen else CLEAR, 0.05)
        if m.detail:
            for j in range(count + 1):
                q = min(max(j * pitch, 0.35), wall.length - 0.35)
                wall.box(q, 0, 0.7, 0.3, 0.2 + floors * 4.05, metal("5b6068"), 0.12)
    # Roof terrace. Planting and plant rooms follow the overhead view by eye.
    m.box(-38, 40.0, 16.4, 17.5, 6.2, 2.6, metal("a7aeb3"))
    m.box(-51.5, 29.6, 16.4, 5.4, 3.4, 2.3, "d5d5cf")
    m.box(-27.6, 29.8, 16.4, 2.8, 4.6, 2.6, "cfd0cb")
    for x, y, a, b in ((-51.5, 48.8, 14, 3.4), (-34.5, 49.0, 11, 3.0)):
        m.box(x, y, 16.4, a, b, 0.7, "6b655c", top=leaf("66834d"))
    for x, y, a, b in ((-17, 49.6, 14, 2.4), (-9.4, 38, 1.6, 17), (-23.8, 33.5, 2.0, 11)):
        m.box(x, y, 12.4, a, b, 0.8, "6b655c", top=leaf("66834d"))
    m.box(-17.0, 34.4, 12.4, 7.0, 8.4, 0.35, "a98d6d")
    parapet = metal("5b6068")
    for a, b, h, _ in blocks:
        m.box((a + b) / 2, n - 0.2, h, b - a, 0.4, 1.0, parapet)
        if h > 14:
            m.box((a + b) / 2, s + 0.2, h, b - a, 0.4, 1.0, parapet)
            m.box(a + 0.2, (s + n) / 2, h, 0.4, n - s, 1.0, parapet)
    m.box(e - 0.2, (s + n) / 2, 12.4, 0.4, n - s, 1.0, parapet)
    if m.detail:
        for x in (-19.8, -14.2):
            for y in (30.9, 37.9):
                m.box(x, y, 12.75, 0.18, 0.18, 2.6, "e2dfd6")
        for i in range(8):
            m.box(-17, 30.9 + i, 15.35, 6.2, 0.14, 0.18, "e2dfd6")
        for i in range(5):
            m.dome(-22.5 + i * 2.8, 49.6, 13.1, 0.9, 0.9, leaf("587a45"), 7, 3)
    for x in (-54, -38, -18):
        m.light(x, n + 0.8, 3.6, 4.5, "ffcf96")


def build(m):
    base(m)
    shaft(m, "low", -12.5, -18.3, 12.0, 20.3, 7.6, 12.0, LOW, LOW_FLOORS, 3.3)
    # The two amenity storeys sit behind the setback as plain glass.
    m.prism(ring(-12.1, -15.0, 11.6, 19.9), BREAK, UPPER, BLUE, cap=False)
    corner = m.wall((12.0, 7.6), (12.0, 20.3))
    for z in (BREAK + 3.6,):
        strip(m, corner, 0, corner.length, z, 0.7, BAND, -0.1, m.detail)
    shaft(m, "high", -12.5, -15.6, 12.0, 20.3, 7.6, 13.8, UPPER, UPPER_FLOORS, (SHOULDER - UPPER) / UPPER_FLOORS)
    if m.detail:
        edge = m.wall((-12.3, -18.1), (11.8, -18.1))
        edge.panel(edge.length / 2, BREAK, edge.length, 1.1, CLEAR, 0)
        for wall in m.walls(ring(-12.1, -15.0, 11.6, 19.9)):
            count = round(wall.length / 1.7)
            for i in range(1, count):
                wall.panel(wall.length * i / count, BREAK, 0.1, UPPER - BREAK, MULLION, 0.04)
    crown(m)
    wing(m)
