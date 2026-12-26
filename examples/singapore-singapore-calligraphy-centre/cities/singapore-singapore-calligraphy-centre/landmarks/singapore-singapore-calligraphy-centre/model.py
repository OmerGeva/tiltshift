"""Two-storey bungalow at 48 Waterloo Street. The street is on the negative Y side."""

from math import cos, pi, sin
from art import glass, leaf, pavers, shingle, warm

PLACE = dict(
    name="Singapore Calligraphy Centre",
    at=[103.850922, 1.2985397],
    angle=52,
    view=[0, -3, 4.2, 20.45, 60, -36],
    replace=[[(-5.75, -13.4), (5.75, -13.4), (5.75, 3.8), (8.1, 3.8),
              (8.1, 13.2), (0.6, 13.2), (0.6, 9.2), (-5.75, 9.2)]],
    lot=dict(
        ground=[-8.2, -20.5, 8.2, 13.6],
        surface="plaza",
        driveway=dict(path=[[0, -14], [0, -20.5]], width=5, color="8d6d66"),
    ),
)

CREAM = "ecd8a8"
PALE = "f3e4bf"
OCHRE = "d3a552"
GREEN = "39734c"
DARK = "29573a"
GUTTER = "23452f"
TILE = shingle("a95a3e")
RIDGE = "8b4732"

FLOOR = 4.3  # terrace level
EAVE = 8.3
PITCH = 0.45


def opening(m, wall, s, z, w, h, fan=True, lit=False, open_=False):
    """Shutters in an ochre surround. A lit room shows in its fanlight or open leaves."""
    wall.box(s, z - 0.17, w + 0.46, 0.2, h + 0.34, OCHRE)
    wall.panel(s, z, w, h, GREEN, 0.13)
    leaf_h = h - 0.62 if fan else h
    pane = warm("d9a25c") if lit else glass("26332f")
    if fan:
        r, n = w * 0.38, 8 if m.detail else 4
        arc = [wall.pt(s + r * cos(pi * i / n), z + leaf_h + 0.09 + 0.4 * sin(pi * i / n), 0.16)
               for i in range(n + 1)]
        for a, b in zip(arc, arc[1:]):
            m.tri(wall.pt(s, z + leaf_h + 0.09, 0.16), a, b, pane)
        if m.detail:
            for i in (2, 4, 6):
                m.beam(wall.pt(s, z + leaf_h + 0.09, 0.17), arc[i], 0.018, GREEN, 3)
    if open_:
        wall.panel(s, z + 0.08, w * 0.5, leaf_h - 0.16, pane, 0.16)
    if m.detail:
        wall.box(s, z - 0.25, w + 0.62, 0.34, 0.1, PALE)
        if fan:
            wall.panel(s, z + leaf_h, w, 0.05, DARK, 0.165)
        if open_:
            wall.panel(s, z + 0.08, 0.05, leaf_h - 0.16, GREEN, 0.18)
        else:
            wall.panel(s, z, 0.035, leaf_h, DARK, 0.165)
            n = int(leaf_h / 0.2)
            for i in range(n):
                for side in (-1, 1):
                    wall.panel(s + side * w * 0.25, z + 0.12 + i * (leaf_h - 0.2) / n,
                               w * 0.37, 0.07, DARK, 0.155)


def pilaster(m, wall, s, z, top, w=0.5):
    wall.box(s, z, w, 0.3, top - z, CREAM)
    wall.box(s, top - 0.27, w + 0.12, 0.42, 0.27, OCHRE)


def eaves(m, x0, y0, x1, y1, z, sides):
    """Pale soffit and green gutter along the chosen edges."""
    m.quad((x0, y1, z - 0.13), (x1, y1, z - 0.13), (x1, y0, z - 0.13), (x0, y0, z - 0.13), PALE)
    ends = {"s": ((x0, y0), (x1, y0)), "e": ((x1, y0), (x1, y1)),
            "n": ((x1, y1), (x0, y1)), "w": ((x0, y1), (x0, y0))}
    for side in sides:
        a, b = ends[side]
        m.wall(a, b).box(abs(b[0] - a[0] + b[1] - a[1]) / 2, z - 0.17,
                         abs(b[0] - a[0] + b[1] - a[1]) + 0.12, 0.13, 0.2, GUTTER)


def hip(m, x0, y0, x1, y1, z, pitch):
    x, r = (x0 + x1) / 2, (x1 - x0) / 2
    a, b, c, d = (x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)
    s, n = (x, y0 + r, z + r * pitch), (x, y1 - r, z + r * pitch)
    m.tri(a, b, s, TILE)
    m.quad(b, c, n, s, TILE)
    m.tri(c, d, n, TILE)
    m.quad(d, a, s, n, TILE)
    for p, q in ((a, s), (b, s), (c, n), (d, n), (s, n)):
        m.beam(p, q, 0.1, RIDGE, 4)


def roofs(m):
    hip(m, -5.75, -7.2, 5.75, 9.2, EAVE, PITCH)
    eaves(m, -5.75, -7.2, 5.75, 9.2, EAVE, "enw")
    for a, b in ((-5.75, -3.48), (3.48, 5.75)):
        m.box((a + b) / 2, -7.2, EAVE - 0.17, b - a, 0.13, 0.2, GUTTER)
    # The front wing's ridge dies into the main roof at equal pitch.
    r, z = 3.48, EAVE + 3.48 * PITCH
    front, back = (0, -13.4 + r, z), (0, -7.2 + r, z)
    a, b = (-r, -13.4, EAVE), (r, -13.4, EAVE)
    m.tri(a, b, front, TILE)
    m.quad(b, (r, -7.2, EAVE), back, front, TILE)
    m.quad((-r, -7.2, EAVE), a, front, back, TILE)
    for p, q in ((a, front), (b, front), (front, back)):
        m.beam(p, q, 0.1, RIDGE, 4)
    eaves(m, -r, -13.4, r, -7.2, EAVE, "sew")


def entablature(m, wall, a, b):
    """Moulding and dentils just below the soffit."""
    mid, w = (a + b) / 2, b - a
    wall.box(mid, 7.78, w, 0.36, 0.12, PALE)
    if m.detail:
        wall.box(mid, 7.34, w, 0.16, 0.07, PALE)
        n = max(3, round(w / 0.3))
        for i in range(n):
            wall.panel(a + w * (i + 0.5) / n, 7.62, w / n * 0.5, 0.15, PALE, 0.09)


def upper(m):
    m.box(0, 1, 0, 10, 15, EAVE - 0.13, CREAM, top=False, bottom=False)
    m.box(0, -9.55, FLOOR, 5.4, 6.1, EAVE - 0.13 - FLOOR, CREAM, top=False, bottom=False)
    front = m.wall((-2.7, -12.6), (2.7, -12.6))
    for s in (1.58, 3.82):
        opening(m, front, s, 4.55, 1.12, 2.65, lit=s > 2)
    for s in (0.27, 5.13):
        pilaster(m, front, s, FLOOR, 7.34, 0.54)
        front.box(s, 7.46, 0.44, 0.34, 0.3, "33383a", 0.3)  # floodlights
    entablature(m, front, 0, 5.4)
    for a, b in (((2.7, -12.6), (2.7, -6.5)), ((-2.7, -6.5), (-2.7, -12.6))):
        wall = m.wall(a, b)
        opening(m, wall, 3.05, 4.55, 1.05, 2.65)
        entablature(m, wall, 0, 6.1)
    back = m.wall((-5, -6.5), (5, -6.5))
    for s in (1.25, 8.75):
        opening(m, back, s, 4.55, 0.95, 2.65, lit=s < 2)
    for a, b in ((0, 2.3), (7.7, 10)):
        entablature(m, back, a, b)
    for s in (0.24, 9.76):
        pilaster(m, back, s, FLOOR, 7.34, 0.48)
    for k, (a, b) in enumerate((((5, -6.5), (5, 8.5)), ((-5, 8.5), (-5, -6.5)))):
        wall = m.wall(a, b)
        for i in range(5):
            s = 1.7 + i * 2.9
            on = i in ((1,), (0, 3))[k]
            opening(m, wall, s, 4.75, 1.1, 2.45, lit=on, open_=on)
            if k or i < 3:
                opening(m, wall, s, 1.45, 1, 1.55, fan=False, lit=k == 1 and i == 2, open_=k == 1 and i == 2)
        entablature(m, wall, 0, 15)
        wall.box(7.5, 4.05, 15, 0.28, 0.2, OCHRE)
        for s in (0.24, 14.76):
            pilaster(m, wall, s, 0, 7.34, 0.48)
    rear = m.wall((5, 8.5), (-5, 8.5))
    for i, s in enumerate((1.7, 5, 8.3)):
        opening(m, rear, s, 5.3 if i < 2 else 4.75, 1.1, 1.9 if i < 2 else 2.45, lit=i == 2)
    entablature(m, rear, 0, 10)


def balustrade(m, a, b):
    wall = m.wall(a, b)
    n = wall.length
    wall.box(n / 2, FLOOR, n, 0.26, 0.14, PALE)
    wall.box(n / 2, 5.02, n, 0.28, 0.14, PALE)
    count = max(3, round(n / (0.27 if m.detail else 0.55)))
    for i in range(count):
        x, y = wall.xy(n * (i + 0.5) / count)
        if m.detail:
            m.lathe(x, y, [(0.05, 4.44), (0.1, 4.6), (0.045, 4.85), (0.07, 5.02)], "b9cbb0", 6)
        else:
            m.box(x, y, 4.44, 0.18, 0.18, 0.58, "b9cbb0")


def ground_floor(m):
    m.box(0, -9.55, 0, 11, 6.1, FLOOR, CREAM, top="b9a58c", bottom=False)
    front = m.wall((-5.5, -12.6), (5.5, -12.6))
    front.box(5.5, 0, 11.1, 0.24, 0.28, "d8c79f")
    front.box(5.5, 4.08, 11.3, 0.52, 0.17, OCHRE)
    front.box(5.5, 3.96, 11.1, 0.32, 0.12, PALE)
    for s in (0.28, 3.05, 7.95, 10.72):
        pilaster(m, front, s, 0, 4.08, 0.52)
    for i, s in enumerate((1.67, 9.33)):
        opening(m, front, s, 1.05, 1.42, 2.1, fan=False)
        front.box(s, 3.42, 2.0, 0.34, 0.16, PALE)
    # Studded double doors, with the blank inscription panels beside them.
    front.box(5.5, 0.12, 2.5, 0.22, 3.4, OCHRE)
    front.box(5.5, 0.12, 2.0, 0.3, 3.15, GREEN)
    front.panel(5.5, 0.12, 0.04, 3.15, DARK, 0.17)
    for s in (3.8, 7.2):
        front.box(s, 0.55, 0.66, 0.14, 3.0, PALE)
        front.box(s, 3.66, 0.2, 0.44, 0.16, "33383a", 0.05)
    if m.detail:
        for side in (-1, 1):
            for i in range(4):
                for j in range(8):
                    front.panel(5.5 + side * (0.2 + i * 0.2), 0.42 + j * 0.36, 0.055, 0.055, "5d9168", 0.165)
            front.panel(5.5 + side * 0.13, 1.55, 0.09, 0.16, "b99a56", 0.18)
    for x in (-1.7, 1.7):
        m.light(x, -13.0, 3.55, 2.6, "ffc987", True)
    for a, b in (((5.5, -12.6), (5.5, -6.5)), ((-5.5, -6.5), (-5.5, -12.6))):
        wall = m.wall(a, b)
        wall.box(3.05, 4.08, 6.1, 0.4, 0.17, OCHRE)
        opening(m, wall, 3.05, 1.05, 1.2, 2.1, fan=False)
    for side in (-1, 1):
        inner, outer = side * 2.95, side * 5.12
        balustrade(m, (min(inner, outer), -12.4), (max(inner, outer), -12.4))
        balustrade(m, (side * 5.32, -12.2), (side * 5.32, -6.7))
        m.box(side * 5.32, -12.4, FLOOR, 0.4, 0.4, 0.96, CREAM)
        m.box(side * 5.32, -12.4, 5.26, 0.5, 0.5, 0.08, PALE)
        m.ellipsoid(side * 5.32, -12.4, 5.5, 0.17, 0.17, 0.17, OCHRE, 8 if m.detail else 5, 4)


def rear_wing(m):
    # Lower tiled wing. Its extent is mapped, its height and openings are estimates.
    m.box(4.35, 8.5, 0, 6.9, 8.8, 3.5, CREAM, top=False, bottom=False)
    hip(m, 0.6, 3.8, 8.1, 13.2, 3.6, 0.38)
    eaves(m, 0.6, 3.8, 8.1, 13.2, 3.6, "senw")
    wall = m.wall((7.8, 12.9), (0.9, 12.9))
    for i, s in enumerate((1.4, 3.45, 5.5)):
        opening(m, wall, s, 1.2, 1, 1.5, fan=False, lit=i == 1, open_=i == 1)


def grounds(m):
    # Forecourt pavers, with a central approach in the driveway color.
    for x0, x1, y0, y1 in ((-8.1, -2.5, -20.5, -12.6), (2.5, 8.1, -20.5, -12.6), (-2.5, 2.5, -14, -12.6),
                           (-8.1, -5.5, -12.6, 13.4), (5.5, 8.1, -12.6, 4.1)):
        m.quad((x0, y0, 0.05), (x1, y0, 0.05), (x1, y1, 0.05), (x0, y1, 0.05), pavers("8d6d66"))
    m.quad((-2.5, -20.5, 0.05), (2.5, -20.5, 0.05), (2.5, -14, 0.05), (-2.5, -14, 0.05), "8d6d66")
    m.box(0, -13.05, 0, 4.2, 0.95, 0.12, "9a9890", bottom=False)
    for side in (-1, 1):
        m.box(side * 2.5, -13.25, 0, 0.85, 0.85, 0.82, OCHRE, bottom=False)  # empty plinths
    m.box(-8, -3.4, 0, 0.2, 33.4, 1.7, CREAM, bottom=False)
    m.box(-8, -3.4, 1.7, 0.32, 33.4, 0.1, PALE)
    # Street wall with the green gate leaves folded back to the piers.
    for side in (-1, 1):
        m.box(side * 5.75, -20.1, 0, 4.3, 0.22, 1.05, CREAM, bottom=False)
        m.box(side * 5.75, -20.1, 1.05, 4.3, 0.34, 0.1, PALE)
        m.box(side * 3.45, -20.1, 0, 0.5, 0.5, 1.6, CREAM, bottom=False)
        m.box(side * 3.45, -20.1, 1.6, 0.62, 0.62, 0.12, OCHRE)
        for z in (0.15, 1.2):
            m.box(side * 3.1, -18.55, z, 0.07, 2.6, 0.08, GREEN)
        for i in range(12 if m.detail else 5):
            m.box(side * 3.1, -19.8 + i * 2.5 / (11 if m.detail else 4), 0.2, 0.05, 0.05, 1.05, GREEN)
    for i, (x, h) in enumerate(((-6.4, 1.7), (-5.2, 1.1), (-3.55, 2.3), (3.55, 2.3), (5.2, 1.1), (6.4, 1.7))):
        n = 9 if m.detail else 5
        m.column(x, -13.55, 0, 0.2, 0.42, "6b5140" if i % 2 else "a14a37", n, 0.29)
        r = 0.3 + h * 0.12
        m.ellipsoid(x, -13.55, 0.2 + h / 2, r, r, h / 2 - 0.15, leaf("4f7a3c"), n, 5 if m.detail else 3)


def build(m):
    ground_floor(m)
    upper(m)
    roofs(m)
    rear_wing(m)
    grounds(m)
