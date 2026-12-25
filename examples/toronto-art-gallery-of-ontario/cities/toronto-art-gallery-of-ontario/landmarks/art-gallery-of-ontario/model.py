"""Art Gallery of Ontario, 317 Dundas Street West, Toronto.

Local metres on the building's own axes: +X runs east along Dundas Street,
+Y points to the street, and Grange Park is on the negative Y side. Plan
positions come from the City of Toronto massing record. Heights other than
the maximum are estimates, see source.json.
"""

from math import cos, sin, pi

from art import (ashlar, brick, clear_glass, glass, metal,
                 silvered, standing_seam, warm)

PLACE = dict(
    name="Art Gallery of Ontario",
    at=[-79.39252, 43.65345],
    angle=16.9,
    group="attraction",
    view=[8, 12, 14, 17.95, 57, 152],
    detail=90,
    # The mask runs just past the surveyed canopy line and the Grange porch.
    replace=[
        [(-75.2, -36.5), (-45.3, -36.5), (-45.3, -30), (-27.5, -36.4),
         (-11.7, -38.7), (-11.7, -44.6), (-5.3, -46.4), (1.5, -46.4),
         (7.9, -44.6), (7.9, -30.1),
         (22.2, -30.1), (22.2, -29.1), (43.6, -29.1), (43.6, 22.2),
         (71.6, 22.2), (71.6, 25.8), (97.9, 25.8), (97.9, 31.9),
         (97.9, 54.9), (80, 58.2),
         (63.8, 59.8), (23, 61.6), (-8, 62), (-35, 61.5), (-54, 60.8), (-65, 59.6), (-78.4, 55.9),
         (-78.2, 53.2), (-74.4, 50.4), (-74.4, 21), (-70.1, 15.3), (-70.1, -10.4),
         (-75.2, -10.4)],
    ],
    lot=dict(
        ground=[(-76.2, -37.6), (-29, -39.6), (-12.8, -47.4), (9, -47.4), (9, -39),
                (16.5, -38.6), (16.5, -31.2), (44.6, -30.2), (44.6, 21.2),
                (72.6, 21.2), (72.6, 24.8), (99, 24.8), (99, 55.8), (80, 59.2), (64, 60.8),
                (23, 62.4), (-8, 62.8), (-35, 62.3), (-54, 61.6), (-65.5, 60.4),
                (-79.5, 56.8), (-79.5, 50), (-75.5, 50),
                (-75.5, 20), (-71.2, 14.4), (-71.2, -9.4), (-76.2, -9.4)],
        surface="plaza",
    ),
)

STONE = ashlar("cfc8ba")
PALE = "d6d1c6"
GRAVEL = "aaa399"
TRIM = metal("dfe3e2")
STEEL = metal("d5dad9")
WOOD = "c07f43"
BRICK = brick("8f5a45")
TITANIUM = metal("3c7499")
SILVER = metal("cdd3d6")
DARK = glass("2d3b45")
PANE = glass("5d7683")


def block(m, x0, y0, x1, y1, z, paint, base=0, roof=GRAVEL):
    x, y, w, d = (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0
    m.box(x, y, base, w, d, z - base, paint, top=roof, bottom=False)
    if m.detail:
        for a, b, c, e in ((x, y0 + .2, w, .4), (x, y1 - .2, w, .4),
                           (x0 + .2, y, .4, d - .8), (x1 - .2, y, .4, d - .8)):
            m.box(a, b, z, c, e, .45, PALE, bottom=False)


def windows(m, wall, spots, z, w, h, seed, frame=None):
    """Dark panes with the same few occupied rooms at both levels of detail."""
    for i, s in enumerate(spots):
        on = (i * 7 + seed * 5) % 11 in (2, 6)
        if frame and m.detail:
            wall.panel(s, z - .14, w + .28, h + .28, frame, .04)
        wall.panel(s, z, w, h, warm("a58d6d") if on else PANE, .08)


def ribbon(m, x, y, r, width, z0, z1, a0, turns, wall, paint, step):
    """An enclosed curved stair: two curved cheeks, a soffit and a cover."""
    n = max(6, round(abs(turns) * step))
    rows = []
    for i in range(n + 1):
        a = a0 + 2 * pi * turns * i / n
        z = z0 + (z1 - z0) * i / n
        rows.append([(x + k * cos(a), y + k * sin(a), z + dz)
                     for k, dz in ((r, 0), (r, wall), (r - width, wall), (r - width, 0))])
    for p, q in zip(rows, rows[1:]):
        if turns < 0:
            p, q = q, p
        m.quad(p[0], q[0], q[1], p[1], paint)
        m.quad(p[1], q[1], q[2], p[2], paint)
        m.quad(p[2], q[2], q[3], p[3], paint)
        m.quad(p[3], q[3], q[0], p[0], paint)
    for row in (rows[0], rows[-1]):
        m.quad(*row, paint)
        m.quad(*row[::-1], paint)


# --- Dundas Street -------------------------------------------------------

LINE = [(-78.3, 55.2), (-62, 56.8), (-44.2, 58.1), (-17, 58.9), (9.8, 59.1),
        (37, 58.7), (63.8, 58), (80, 56.6), (96.8, 54.8)]
WEST, EAST = -63.5, 66
FOOT, CREST = 6.6, 21.3


def street(x):
    for (a, b), (c, d) in zip(LINE, LINE[1:]):
        if x <= c:
            return b + (d - b) * (x - a) / (c - a)
    return LINE[-1][1]


def skin(x, t):
    """The long glass front. Convex in the middle, a leaning sail at each end."""
    end = min(1, max(0, (WEST + 8 - x) / 22, (x - EAST + 8) / 38))
    back = 7.4 * t ** 2.1 * (1 - end) + 9.4 * t ** .86 * end
    return (x, street(x) - 1.7 - back, FOOT + (CREST - FOOT) * t)


def galleria(m):
    fine = m.detail
    steps = [0, .2, .4, .6, .8, 1] if fine else [0, .2, .6, 1]
    sections = [(-78.3, WEST - 1.2, 6), (WEST, EAST, 47), (EAST + 1.2, 96.8, 11)]
    for part, (a, b, n) in enumerate(sections):
        if not fine:
            n = {47: 16, 11: 4, 6: 2}[n]
        xs = [a + (b - a) * i / n for i in range(n + 1)]
        # Mirrored panes near the street, clearer ones above. The long middle
        # part has a second sheet so that the glass reads against the ribs.
        mirrors = [silvered(c) for c in ("7f9ca8", "8aa7b1", "7795a3")]
        for i, (x, u) in enumerate(zip(xs, xs[1:])):
            for j, (s, t) in enumerate(zip(steps, steps[1:])):
                paint = clear_glass("6d9fb6")
                if part == 1 and j == 0:
                    paint = mirrors[i * 2 % 3]
                m.quad(skin(u, s), skin(x, s), skin(x, t), skin(u, t), paint)
                if part == 1 and j:
                    a, b, c, d = (skin(u, s), skin(x, s), skin(x, t), skin(u, t))
                    m.quad(*[(px, py - .2, pz) for px, py, pz in (a, b, c, d)], clear_glass("6d9fb6"))
        # Curved timber ribs stand just behind the glass.
        for x in xs:
            path = [skin(x, t) for t in steps]
            path = [(px, py - .42, pz) for px, py, pz in path]
            m.rail(path, .19 if fine else .3, WOOD, 4 if fine else 3)
        for t in (steps if fine else (0, 1)):
            path = [skin(x, t) for x in xs[::2] + ([] if n % 2 == 0 else xs[-1:])]
            if t in (0, 1):
                m.rail(path, .15, STEEL, 4)
            else:
                for p, q in zip(path, path[1:]):
                    m.wire(p, q, .06, "dfe6e6")
    # Diagonals and raking props make the two open ends read as sails.
    for a, b, k in ((-78.3, WEST - 1.2, 3), (EAST + 1.2, 96.8, 5)):
        w = (b - a) / k
        for i in range(k):
            p, q = skin(a + i * w, 0), skin(a + (i + 1) * w, 1)
            r, s = skin(a + (i + 1) * w, 0), skin(a + i * w, 1)
            if fine:
                for u, v in ((p, q), (r, s)):
                    mid = skin((u[0] + v[0]) / 2, .5)
                    for c, d in ((u, mid), (mid, v)):
                        m.beam((c[0], c[1] - .7, c[2]), (d[0], d[1] - .7, d[2]), .13, STEEL, 4)
    for x, foot, z in ((-76, 46, 13), (-66, 44, 13), (-52, 45, 13), (68, 43, 13.5),
                       (80, 43, 13.5), (56, 44, 13.5), (42, 44, 14)):
        top = skin(x, .93)
        top = (top[0], top[1] - .5, top[2])
        for dx in (-3, 3):
            m.beam((x + dx, foot, z), top, .24, STEEL, 4 if fine else 3)
    # Glass skirt flaring over the sidewalk.
    n = 40 if fine else 12
    xs = [-78.3 + 175.1 * i / n for i in range(n + 1)]
    for x, u in zip(xs, xs[1:]):
        p, q = (x, street(x) - 1.6, 4.3), (u, street(u) - 1.6, 4.3)
        r, s = (u, street(u), 7.5), (x, street(x), 7.5)
        m.quad(q, p, s, r, glass("6f8990"))
        m.quad(p, q, r, s, glass("6f8990"))
    m.rail([(x, street(x), 7.5) for x in xs[::2]], .12, STEEL, 4 if fine else 3)
    m.rail([(x, street(x) - 1.6, 4.3) for x in xs[::2]], .13, WOOD, 4 if fine else 3)
    if fine:
        for x in xs:
            m.beam((x, street(x) - 1.6, 4.3), (x, street(x) + .02, 7.5), .07, WOOD, 3)
    # Gallery floor, its underside and slim columns to the pavement.
    floor = [(-76, 50.6), (95, 50.6)] + [(x, street(x) - 1.75) for x in
                                         (95, 80, 63.8, 37, 9.8, -17, -44.2, -62, -76)]
    m.prism(floor, 5.55, 6.5, PALE, cap="b98a5a", bottom=True)
    for i in range(12):
        m.column(-70 + i * 14.4, 54.2, 0, .32, 5.6, PALE, 8 if fine else 5, cap=False)
    # Low bases behind the glass. The rooms glow from separate lamps.
    for i in range(9):
        m.light(-54 + i * 14, 53, 10.5, 10, "ffbe7d")
    for i in range(6):
        m.light(-60 + i * 24, 54, 4.6, 5, "ffd09a")


def north(m):
    # Main range behind the galleria, with a lower glazed street floor.
    block(m, -47.7, 22.5, 31.5, 51.4, 16.6, STONE)
    front = m.wall((31.5, 51.4), (-47.7, 51.4))
    for i in range(16):
        s = 2.6 + i * 4.93
        front.panel(s, .4, 4.3, 4.4, warm("a88f70") if i in (3, 7, 8, 12) else DARK, .06)
    # The interior timber wall seen through the glass.
    front.panel(39.6, 6.6, 78.8, 7.6, "b88957", .08)
    for x, w in ((-34.5, 5.4), (-26, 5.4), (-5, 12), (14, 5), (22.7, 5)):
        m.box(x, 48.4, 16.6, w, 4.6, 2.3, PALE, bottom=False, top=glass("9db6bd"))
        if m.detail:
            for i in range(1, round(w / 1.7)):
                m.box(x - w / 2 + i * 1.7, 48.4, 18.92, .12, 4.6, .1, TRIM, bottom=False)
    for x in (-32.2, 16):
        m.box(x, 31.1, 16.6, 14, 6, 3.4, PALE, bottom=False, top=GRAVEL)
        if m.detail:
            m.box(x, 31.1, 17.3, 12.4, 6.12, 1.7, "8d9190", top=False, bottom=False)

    # Beverley Street corner with its row of north lights.
    block(m, -74.4, 21, -53.9, 49.7, 13, STONE)
    block(m, -53.9, 22, -47.7, 48, 12.6, STONE)
    for i in range(7):
        y = 25.7 + i * 3.03
        a, b, c = (y - 1.15, 13), (y + 1.15, 13), (y + 1.15, 14.9)
        x0, x1 = -72, -56.5
        m.quad((x0, a[0], 13.05), (x1, a[0], 13.05), (x1, c[0], c[1]), (x0, c[0], c[1]), "e4e5e1")
        m.quad((x1, b[0], 13), (x0, b[0], 13), (x0, c[0], c[1]), (x1, c[0], c[1]), glass("8ba6af"))
        m.tri((x1, a[0], 13), (x1, b[0], 13), (x1, c[0], c[1]), PALE)
        m.tri((x0, b[0], 13), (x0, a[0], 13), (x0, c[0], c[1]), PALE)

    # McCaul Street corner, the square roof lights and the entry on McCaul.
    block(m, 31.5, 32, 51.6, 50.4, 14, STONE)
    block(m, 51.6, 25.8, 85.6, 50.4, 13.5, STONE)
    m.box(61.6, 24, 0, 20, 3.6, 13.5, STONE, bottom=False, top=GRAVEL)
    block(m, 85.6, 25.8, 97.9, 31.9, 14.2, STONE)
    m.box(87.7, 43.9, 0, 4.2, 6, 14.4, STONE, bottom=False, top=GRAVEL)
    for i in range(7):
        for j in range(3):
            x, y = 57 + i * 3.15, 38 + j * 2.95
            m.box(x, y, 13.5, 2.45, 2.3, 1, "e9ebe8", bottom=False, top=glass("bccdd0"))
    m.box(63, 30, 13.5, 11, 5.4, 3.6, metal("5b6366"), bottom=False)
    for i in range(3):
        m.column(59.6 + i * 3.4, 30, 17.1, 1.35, .4, "3b4144", 10 if m.detail else 6)
    side = m.wall((97.9, 25.8), (97.9, 31.9))
    side.panel(3.05, .3, 4.6, 2.9, DARK)
    side.box(3.05, 3.4, 6.1, .9, .9, PALE, out=.45)
    dundas = m.wall((85.6, 50.4), (51.6, 50.4))
    dundas.panel(17, .4, 27, 4.4, DARK, .06)
    west = m.wall((-74.4, 49.7), (-74.4, 21))
    west.panel(14.3, .3, 25, 2.7, DARK, .06)
    if m.detail:
        for wall, h in ((west, 13), (m.wall((85.6, 32), (85.6, 40.8)), 13.5),
                        (m.wall((71.6, 25.8), (85.6, 25.8)), 13.5)):
            for i in range(1, int(wall.length / 2.9) + 1):
                if i * 2.9 < wall.length:
                    wall.panel(i * 2.9, 3.3, .06, h - 3.3, "a8a195", .03)
            for z in (6.4, 9.6):
                wall.panel(wall.length / 2, z, wall.length, .06, "a8a195", .032)
        # Skylights beside the galleria and rooftop plant on the link.
        for x in (75, 79.5, 84):
            m.box(x, 28.8, 13.5, 1.5, 1.5, .55, PALE, bottom=False, top=PANE)
        m.box(43.4, 34.2, 14, 10, 2.4, 1.6, "9a9c98", bottom=False)
        for x in (36, 39):
            m.column(x, 38, 14, .4, 2.2, SILVER, 8)


# --- The quieter wings and Walker Court ----------------------------------

def wings(m):
    # Beverley Street wing: brick podium below a pale upper box.
    m.box(-60.25, -32.8, 0, 29.9, 7.6, 9.5, BRICK, bottom=False, top="8c867d")
    m.box(-72.6, -19.7, 0, 5.2, 18.6, 9.5, BRICK, bottom=False, top="8c867d")
    block(m, -70, -29, -38.2, -9.2, 19, PALE)
    block(m, -61.4, -9.2, -32.4, 22, 17, PALE)
    block(m, -70, -4.1, -61.4, 15.3, 13.2, STONE)
    m.box(-65.5, 18.2, 0, 8.2, 5.8, 12.6, STONE, bottom=False, top=GRAVEL)
    m.box(-65.2, -6.7, 0, 7.6, 5.2, 12.6, STONE, bottom=False, top=GRAVEL)
    m.box(-46.2, -6.5, 17, 15, 6, 3.6, PALE, bottom=False, top=GRAVEL)
    for x, y, w, d in ((-47.5, 18.5, 7, 1.7), (-46, 4, 3.2, 5), (-60, 8, 1.2, 8), (-54, -19, 2.6, 2.6)):
        z = 17 if y > -9 else 19
        m.box(x, y, z, w, d, .6, PALE, bottom=False, top=glass("71868d"))
    south = m.wall((-70, -29), (-38.2, -29))
    spots = [2.6 + i * 2.95 for i in range(10)]
    windows(m, south, spots, 11, 1.7, 2.1, 1)
    windows(m, south, spots, 15, 1.7, 2.1, 2)
    west = m.wall((-70, -9.2), (-70, -29))
    windows(m, west, [2.6 + i * 2.95 for i in range(6)], 11, 1.7, 2.1, 3)
    windows(m, west, [2.6 + i * 2.95 for i in range(6)], 15, 1.7, 2.1, 4)
    podium = m.wall((-75.2, -36.6), (-45.3, -36.6))
    windows(m, podium, [2.5 + i * 3.1 for i in range(9)], 1.2, 1.9, 2.4, 5, "d3cbbb")
    windows(m, podium, [2.5 + i * 3.1 for i in range(9)], 5.4, 1.9, 2.2, 6, "d3cbbb")
    beverley = m.wall((-75.2, -10.4), (-75.2, -36.6))
    windows(m, beverley, [2.7 + i * 3.45 for i in range(7)], 1.2, 1.9, 2.4, 7, "d3cbbb")
    windows(m, beverley, [2.7 + i * 3.45 for i in range(7)], 5.4, 1.9, 2.2, 8, "d3cbbb")

    # East wing beside the 2027 expansion site, shown as it was surveyed.
    block(m, 22, -29, 39.6, 15.2, 17, PALE)
    block(m, 39.6, -29, 43.6, 22, 14.5, STONE)
    block(m, 17.2, -4.4, 22, 15.2, 15.6, PALE)
    block(m, 19.6, 15.2, 39.6, 22.5, 15.2, PALE)
    block(m, 31.5, 22.5, 51.6, 32, 15, PALE)
    m.box(30, -14, 17, 8, 5, 2.2, "a9acab", bottom=False)
    m.box(31, 5, 17, 5, 7, 1.7, "a9acab", bottom=False)
    if m.detail:
        for x, y in ((26, 1), (35, -3), (26, -23)):
            m.box(x, y, 17, 2.2, 1.8, 1.3, SILVER, bottom=False)
        m.beam((26, -22, 17.6), (26, -1, 17.6), .35, SILVER, 6)

    # Walker Court: a ridge of glass between two metal lean-to roofs.
    m.box(-8.2, 8.4, 0, 48, 28, 13.4, PALE, bottom=False, top=GRAVEL)
    y0, y1, ridge = -4.4, 21.4, (-8.2, 19.2)
    roof = glass("6f98a3")
    m.quad((-22.2, y0, 15), (ridge[0], y0, ridge[1]), (ridge[0], y1, ridge[1]), (-22.2, y1, 15), roof)
    m.quad((ridge[0], y0, ridge[1]), (5.8, y0, 15), (5.8, y1, 15), (ridge[0], y1, ridge[1]), roof)
    m.tri((5.8, y1, 15), (-22.2, y1, 15), (ridge[0], y1, ridge[1]), PALE)
    for x, face in ((-22.2, -1), (5.8, 1)):
        m.box(x + face * .3, 8.5, 13.4, .6, 25.8, 1.7, PALE, bottom=False)
    for a, b, za, zb in ((-32.2, -23, 16.2, 14), (6.7, 16.4, 14, 15.8)):
        m.quad((a, y0, za), (b, y0, zb), (b, y1, zb), (a, y1, za), standing_seam("b9beba"))
    m.beam((ridge[0], y0, ridge[1]), (ridge[0], y1, ridge[1]), .2, TRIM, 4)
    if m.detail:
        for i in range(1, 8):
            y = y0 + (y1 - y0) * i / 8
            m.wire((-22.2, y, 15.08), (ridge[0], y, ridge[1] + .08), .06, "d9e2e2")
            m.wire((ridge[0], y, ridge[1] + .08), (5.8, y, 15.08), .06, "d9e2e2")
        for k in (.25, .5, .75):
            for edge in (-22.2, 5.8):
                x, z = edge + (ridge[0] - edge) * k, 15 + 4.2 * k + .08
                m.wire((x, y0, z), (x, y1, z), .06, "d9e2e2")
    m.light(-8, 14, 17, 9, "ffcf9b")


# --- Grange Park side ----------------------------------------------------

def tower(m):
    # Blue titanium box, lifted over a recessed glazed floor.
    x0, x1, y0, y1, low, top = -38.3, 22.2, -30, -4.4, 14.4, 42.7
    m.box(-8, -17.2, 0, 58.6, 23.6, low, DARK, top=False, bottom=False)
    m.box((x0 + x1) / 2, (y0 + y1) / 2, low, x1 - x0, y1 - y0, top - low, TITANIUM, top=GRAVEL)
    south = m.wall((x0, y0), (x1, y0))
    # Large stepped window behind the sculptural stair.
    openings = ((30.1, 25.9, 27, 13.8), (30.3, 18.8, 19.4, 7.1))
    for s, z, w, h in openings:
        south.panel(s, z, w, h, glass("788c8f"), .14)
    for s, z in ((20, 36.6), (36, 33.2), (41.2, 26.4), (33.4, 21.2), (25, 28)):
        south.panel(s, z, 2.5, 2.9, warm("9f8d72"), .19)
    if m.detail:
        for s, z, w, h in openings:
            for i in range(round(w / 2.7) + 1):
                south.panel(s - w / 2 + i * w / round(w / 2.7), z, .09, h, "a9b5b4", .22)
            for i in range(round(h / 3.45) + 1):
                south.panel(s, z + i * h / round(h / 3.45), w, .09, "a9b5b4", .23)
        shades = ("3f7597", "3a739c", "457b9d", "397096")
        faces = (south, m.wall((x1, y0), (x1, y1)), m.wall((x1, y1), (x0, y1)), m.wall((x0, y1), (x0, y0)))
        for f, wall in enumerate(faces):
            n = round(wall.length / 5)
            w = wall.length / n
            for i in range(n):
                for j in range(9):
                    h = (top - low) / 9
                    s, z = (i + .5) * w, low + j * h
                    if f == 0 and any(abs(s - a) < (c + w) / 2 - .1 and z + h > b + .1 and z < b + d - .1
                                      for a, b, c, d in openings):
                        continue
                    wall.panel(s, z + .04, w - .09, h - .08, metal(shades[(i * 3 + j * 5 + i * j + f) % 4]), .05)
    for wall in ([(x0 + x1) / 2, y0 + .2, x1 - x0, .4], [(x0 + x1) / 2, y1 - .2, x1 - x0, .4],
                 [x0 + .2, (y0 + y1) / 2, .4, y1 - y0 - .8], [x1 - .2, (y0 + y1) / 2, .4, y1 - y0 - .8]):
        m.box(wall[0], wall[1], top, wall[2], wall[3], .45, metal("7fa3b9"), bottom=False)
    # Three roof lanterns reach the surveyed maximum height.
    for x, y, w, d, a, b in ((-28.5, -12.8, 8.2, 6.8, 2.4, 2.4), (-8.1, -14.9, 6.7, 10.7, 2.5, 6.6),
                             (11.7, -12.8, 8.2, 6.8, 2.4, 2.4)):
        m.box(x, y, top, w, d, 2.65, PALE, bottom=False)
        m.box(x, y, top + 2.65, a, b, .35, TRIM, bottom=False, top=glass("a3bcc4"))
    for x in (-17.9, .1):
        m.box(x, -12.9, top, 1.7, 1.4, .9, SILVER, bottom=False)

    # Stair curling out of the window, and its partner above Walker Court.
    k = 16 if m.detail else 9
    ribbon(m, -15.4, -33.2, 4.1, 2.1, 34, 24.2, pi * .75, 1.55, 2.7, SILVER, k)
    m.box(-18.2, -31.3, 33.8, 3.2, 2.7, 3.2, SILVER)
    m.box(-12.6, -31.3, 23.9, 3.2, 2.7, 3, SILVER)
    if m.detail:
        ribbon(m, -15.4, -33.2, 4.16, .1, 35.2, 25.4, pi * .75, 1.55, .85, DARK, k)
    ribbon(m, -7.4, -.9, 4.3, 2.2, 17.4, 37, -pi * .6, 2.6, 3, metal("d9dcda"), k)
    m.column(-7.4, -.9, 16, 1.5, 23.4, metal("c4c9c8"), 12 if m.detail else 7)
    m.box(-7.4, -3.6, 36.6, 4.4, 2.2, 3.4, metal("d9dcda"))
    # Two exit stairs land in the park.
    for x, y, r, a, s in ((-32.4, -34, 3.5, pi * .4, 1), (11.9, -33.6, 3.4, pi * .6, -1)):
        ribbon(m, x, y, r, 1.7, 0, 12.4, a, s * 1.6, 1.15, SILVER, k)
        m.column(x, y, 0, .35, 13.4, STEEL, 8 if m.detail else 5)


def grange(m):
    # The Georgian house, five bays wide with a low hipped roof.
    x0, x1, y0, y1, eave = -11.7, 7.9, -44.4, -31.2, 7.7
    x, y = (x0 + x1) / 2, (y0 + y1) / 2
    m.box(x, y, 0, x1 - x0, y1 - y0, eave, BRICK, top=False, bottom=False)
    m.box(x, y, eave, x1 - x0 + .9, y1 - y0 + .9, .4, "e6dfd0")
    ring = [(x0 - .4, y0 - .4), (x1 + .4, y0 - .4), (x1 + .4, y1 + .2), (x0 - .4, y1 + .2)]
    ridge = [(x - 3.4, y - .35), (x + 3.4, y - .35), (x + 3.4, y + .35), (x - 3.4, y + .35)]
    m.prism(ring, eave + .4, 10.9, standing_seam("93aab8"), roof=ridge)
    for cx in (x0 + 1.3, x1 - 1.3):
        m.box(cx, y + .5, 7.8, 1, 1.9, 4.4, BRICK, bottom=False)
    south = m.wall((x0, y0), (x1, y0))
    bays = [2.1, 5.9, 13.7, 17.5]
    for z, h, seed in ((1.2, 2.3, 1), (4.9, 1.9, 9)):
        for i, s in enumerate(bays):
            on = (z < 2 and i == 1) or (z > 2 and i == 2)
            south.panel(s, z - .12, 1.55, h + .24, "ece6d8", .05)
            south.panel(s, z, 1.25, h, warm("b0966f") if on else DARK, .09)
            if m.detail:
                for d in (-1.12, 1.12):
                    south.panel(s + d, z, .55, h, "2c3532", .07)
                south.panel(s, z + h / 2 - .04, 1.25, .08, "ece6d8", .12)
    south.panel(9.8, 4.9, 1.3, 1.9, DARK, .3)
    # Central pediment and stone porch.
    m.box(x, y0 - .12, 0, 5.4, .24, eave, BRICK, top=False, bottom=False)
    m.tri((x - 3.1, y0 - .45, eave + .4), (x + 3.1, y0 - .45, eave + .4), (x, y0 - .45, 9.7), "e6dfd0")
    for s in (-1, 1):
        a, b = (x + s * 3.1, eave + .4), (x, 9.7)
        p = [(a[0], y0 - .45, a[1]), (a[0], y0 + 3.4, a[1]), (b[0], y0 + 3.4, b[1]), (b[0], y0 - .45, b[1])]
        m.quad(*(p if s > 0 else p[::-1]), standing_seam("93aab8"))
    m.box(x, y0 - .75, 0, 4, 1.5, .4, "c9c2b3")
    m.box(x, y0 - .75, 3.5, 4, 1.4, .5, "e2dccd")
    for d in (-1.7, -.8, .8, 1.7):
        m.column(x + d, y0 - 1.15, .4, .17, 3.1, "e2dccd", 8 if m.detail else 5, cap=False)
    south.panel(9.8, .4, 1.3, 2.8, "39443f", .28)
    m.light(x, y0 - 1, 3, 3, "ffc98a", True)
    # Lower service wing joining the house to the west stair.
    m.box(-19.9, -34.2, 0, 16.4, 8.6, 7, BRICK, bottom=False, top="8c867d")
    wing = m.wall((-28.1, -38.5), (-11.7, -38.5))
    windows(m, wing, [2 + i * 3.1 for i in range(5)], 1.1, 1.3, 2.1, 3, "ece6d8")
    windows(m, wing, [2 + i * 3.1 for i in range(5)], 4.4, 1.3, 1.7, 7, "ece6d8")


def build(m):
    north(m)
    galleria(m)
    wings(m)
    tower(m)
    grange(m)
