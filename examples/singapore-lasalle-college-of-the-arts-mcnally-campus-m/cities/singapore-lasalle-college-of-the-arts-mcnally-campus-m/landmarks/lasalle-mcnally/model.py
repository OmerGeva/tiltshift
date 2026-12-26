"""LASALLE McNally Campus. McNally Street is on the negative Y side, Prinsep Street on +X."""

from math import exp, pi, sin
from random import Random

from art import clear_glass, glass, metal, pavers, warm

X, Y0, Y1 = 46.0, -49.0, 43.0
PLACE = dict(
    name="LASALLE College of the Arts",
    at=[103.8516206, 1.3029149],
    angle=-40.5,
    view=[0, -4, 12, 18.45, 57, 22],
    replace=[[[-X, Y0], [X, Y0], [X, Y1], [-X, Y1]]],
    lot=dict(ground=[-X - 1, Y0 - 1, X + 1, Y1 + 1], surface="plaza"),
)

LEVELS = [0, 4.2, 7.9, 11.6, 15.3, 19, 22.7, 26.4]
ROOF, PARAPET = LEVELS[-1], 29.0
STONE, PALE, COURSE = "34373e", "50555e", "26292f"
VOID, FRAME, WHITE = "0f1216", "202429", "e9e8e2"
PANES = [glass(c) for c in ("41565c", "4c6266", "384c53", "566a6b")]
FABRIC = "efede4"
# How far the stone screens draw back from the canyon at each floor.
EDGE = [-1.75, -0.75, 0.25, 1.0, 1.75, 1.5, 0.5, -0.5]
ROWS = [(Y0, -20.5), (-17.5, 11.5), (14.5, Y1)]


def lerp(a, b, t):
    return tuple(p + (q - p) * t for p, q in zip(a, b))


class Facet:
    """One glazed storey between two floor plates, usually slightly twisted."""

    def __init__(self, a, b, c, d):
        self.p = a, b, c, d
        n = (b[1] - a[1], a[0] - b[0])
        k = (n[0] ** 2 + n[1] ** 2) ** 0.5
        self.n = n[0] / k, n[1] / k

    def at(self, u, v, out):
        a, b, c, d = self.p
        x, y, z = lerp(lerp(a, b, u), lerp(d, c, u), v)
        return x + self.n[0] * out, y + self.n[1] * out, z

    def patch(self, m, u0, u1, v0, v1, tint, out):
        m.quad(self.at(u0, v0, out), self.at(u1, v0, out),
               self.at(u1, v1, out), self.at(u0, v1, out), tint)


def plan(side, row, level, shifts):
    """Counterclockwise outline at one floor, with a tag for each edge."""
    y0, y1 = ROWS[row]
    front, back = row == 0, row == 2
    canyon = []
    for i in range(6):
        t = i / 5
        y = y0 + (y1 - y0) * t
        wide = round(4 * (10.2 + 2.6 * sin(pi * (y - Y0) / (Y1 - Y0)))) / 4
        outer = (front and i == 0) or (back and i == 5)
        canyon.append([wide + (EDGE[level] if outer else shifts[level][i]), y])
    if not front:
        canyon[0][1] += 1.3 + shifts[level][6] * 0.45
    if not back:
        canyon[-1][1] -= 1.3 + shifts[level][7] * 0.45
    ring, tags = [(X, y0), (X, y1)], ["wall"]
    if back:
        tags.append("wall")
    else:
        ring += [(35, y1 - 0.9 - 0.4 * shifts[level][8]), (24, y1 - 0.4 - 0.5 * shifts[level][9])]
        tags += ["alley"] * 3
    ring += [tuple(p) for p in reversed(canyon)]
    tags += ["glass"] * 5
    if front:
        tags.append("wall")
    else:
        ring += [(24, y0 + 0.4 + 0.5 * shifts[level][10]), (35, y0 + 0.9 + 0.4 * shifts[level][11])]
        tags += ["alley"] * 3
    if side < 0:
        ring = [(-x, y) for x, y in reversed(ring)]
        tags = tags[-2::-1] + tags[-1:]
    return ring, tags


def slits(m, wall, rng, start, end):
    """Staggered letterbox openings in the stone rainscreen."""
    if m.detail:
        for i in range(1, 14):
            wall.panel((start + end) / 2, i * 2, end - start, 0.05, COURSE, 0.03)
    for k in range(17):
        z = 2.1 + k * 1.52
        s = start + 1 + rng.randrange(14) / 2
        while s < end - 3.4:
            w = rng.choice((1, 1.5, 2, 3))
            tall = w > 1.5 and rng.random() < 0.35
            lit, pale = rng.random() < 0.10, rng.random() < 0.34
            if pale and m.detail:
                wall.panel(s + w / 2 + 0.4, z - 0.7, w + 0.7, 0.45, PALE, 0.05)
            if m.detail or w > 1.5 or lit:
                wall.panel(s + w / 2, z, w, 0.95 if tall else 0.52, warm("8b8d86") if lit else VOID, 0.07)
            s += w + 3 + rng.randrange(22) / 2


def block(m, side, row):
    rng = Random(410 + row * 7 + (side > 0))
    shifts = []
    for level in range(8):
        sign = 1 if level % 2 else -1
        shifts.append([sign * rng.randrange(1, 5) / 4 + rng.randrange(-1, 2) / 4 for _ in range(12)])
    plans = [plan(side, row, k, shifts) for k in range(8)]
    tags = plans[0][1]
    n = len(tags)
    for level in range(7):
        low, high = plans[level][0], plans[level + 1][0]
        z, top = LEVELS[level], LEVELS[level + 1]
        for i, tag in enumerate(tags):
            j = (i + 1) % n
            f = Facet((*low[i], z), (*low[j], z), (*high[j], top), (*high[i], top))
            pane, room, bay = rng.choice(PANES), rng.random(), rng.randrange(3)
            if tag == "wall":
                m.quad(*f.p, STONE)
                continue
            m.quad(*f.p, pane)
            if room < (0.38 if tag == "glass" else 0.2):
                f.patch(m, bay / 3 + 0.03, (bay + 1) / 3 - 0.03, 0.12, 0.88, warm("71827f"), 0.06)
            if m.detail:
                f.patch(m, 0, 1, 0.92, 1, FRAME, 0.12)
                for u in (1 / 3, 2 / 3, 1) if tag == "glass" else (0.5, 1):
                    f.patch(m, u - 0.012, u + 0.012, 0, 0.92, FRAME, 0.1)
                if tag == "glass":
                    f.patch(m, 0, 1, 0.48, 0.505, FRAME, 0.1)
            else:
                f.patch(m, 0, 1, 0.9, 1, FRAME, 0.12)
    crown = plans[-1][0]
    m.cap(crown, ROOF, "a5a7a4")
    # The stone rises past the roof as a thin screen.
    for i, tag in enumerate(tags):
        if tag != "wall":
            continue
        a, b = crown[i], crown[(i + 1) % n]
        w = m.wall(a, b)
        w.box(w.length / 2, ROOF, w.length, 0.5, PARAPET - ROOF, STONE, out=-0.25)
        slits(m, m.wall(a, b), rng,
              3.2 if tags[i - 1] == "glass" else 0.4,
              w.length - (3.2 if tags[(i + 1) % n] == "glass" else 0.4))
    y0, y1 = ROWS[row]
    y = (y0 + y1) / 2
    m.box(side * 33, y - 3, ROOF, 9, 7, 1.7, "8d918f")
    m.box(side * 33, y + 7, ROOF, 6, 4.5, 1.3, metal("b4b8b7"))
    if m.detail:
        for k in range(3):
            m.column(side * (30 + k * 3), y - 3, ROOF + 1.7, 1.0, 0.3, "4a4e50", 10)
        for k in range(4):
            m.box(side * 40, y - 9 + k * 5.5, ROOF, 2.6, 2, 1.1, metal("c4c7c4"))


def stair(m):
    """White edge fin and stepped escape stair on the west block's opening."""
    x, y = -9.2, -46.2
    m.box(x - 0.6, y, 0, 2.8, 0.55, ROOF + 0.8, WHITE)
    m.box(x - 0.6, y - 1.3, ROOF, 2.8, 3.1, 0.8, WHITE)
    if m.detail:
        for k in range(1, 7):
            z = LEVELS[k]
            m.box(x - 0.5, y - 1.4, z - 0.2, 2.6, 2.0, 0.2, FRAME)
            m.beam((x + 0.9, y - 2.4, z + 1), (x + 0.9, y - 0.4, z + 1), 0.05, "555b60", 4)
            m.beam((x + 0.8, y - 2.4, z - 3.6), (x + 0.8, y - 0.4, z), 0.14, "42474c", 4)


def membrane(x, y):
    t = 1 - (x / 17.5) ** 2
    z = 27.3 + 5.2 * t + 0.7 * t * sin((y - Y0) * pi / 14)
    for px, py in ((-3.5, -28.14), (3.5, -3), (-3.5, 22.14)):
        z += 0.9 * exp(-((x - px) ** 2 + (y - py) ** 2) / 45)
    return x, y, z


def canopy(m):
    xs = [-17.5 + 35 * i / 10 for i in range(11)]
    ys = [-47 + 88 * j / 14 for j in range(15)]
    for a, b in zip(xs, xs[1:]):
        for c, d in zip(ys, ys[1:]):
            q = [membrane(a, c), membrane(b, c), membrane(b, d), membrane(a, d)]
            m.quad(*q, FABRIC)
            m.quad(*[(x, y, z - 0.12) for x, y, z in (q[0], q[3], q[2], q[1])], "dcd9cf")
    for y in (ys[0], ys[-1]):
        arc = [membrane(x, y) for x in xs]
        under = [(x, y, z - 0.9) for x, y, z in arc]
        m.rail(arc, 0.17, WHITE, 5 if m.detail else 3)
        m.rail(under, 0.13, WHITE, 4 if m.detail else 3)
        if m.detail:
            for i in range(10):
                m.beam(arc[i], under[i + 1], 0.07, WHITE, 3)
    for i, y in enumerate(ys[::2]):
        for side in (-1, 1):
            m.beam((side * 18.6, y, ROOF), membrane(side * 17.5, y), 0.16, WHITE, 5 if m.detail else 3)
        if m.detail and 0 < i < 7:
            m.rail([(x, a, z + 0.04) for x, a, z in (membrane(v, y) for v in xs)], 0.06, "c4c3bb", 3)


def bridge(m, a, b, width=2.4):
    z = a[2]
    w = m.wall(a[:2], b[:2])
    w.box(w.length / 2, z - 0.7, w.length, width, 0.7, "2b2f34")
    for out in (-width / 2, width / 2):
        if m.detail:
            m.beam(w.pt(0, z + 1.1, out), w.pt(w.length, z + 1.1, out), 0.05, "b9c0c1", 4)
            for k in range(1, 8):
                p = w.length * k / 8
                m.beam(w.pt(p, z, out), w.pt(p, z + 1.1, out), 0.035, "b9c0c1", 3)


def grounds(m):
    m.box(0, -3, 0, 26, 91.6, 0.05, pavers("c5b9a6"), bottom=False)
    for y in (-19, 13):
        m.box(0, y, 0, 91, 3.4, 0.06, pavers("b5ab9b"), bottom=False)
    m.box(0, -14, 0.05, 11, 26, 0.07, "6f8f55", bottom=False)
    # Glass porch in the McNally Street opening.
    m.box(-2.2, -43.8, 6.0, 11.2, 9.4, 0.4, "2d3338")
    m.box(-2.2, -43.8, 6.45, 12, 10, 0.1, clear_glass("9fc9c5"))
    m.box(-2.2, -48.2, 0.1, 10.4, 0.1, 5.9, clear_glass("8fbcb9"))
    for x in (-7.4, 3):
        for y in (-48.1, -39.6):
            m.box(x, y, 0, 0.4, 0.4, 6, FRAME)
    if m.detail:
        for x in (-5.3, -3.2, -1.1, 1):
            m.box(x, -48.1, 0, 0.12, 0.3, 6, FRAME)
        for y in (-22, -8, 6, 20, 34):
            for x in (-7.6, 7.6):
                m.column(x, y, 0, 0.13, 4.6, WHITE, 6)
    for y in (-36, -12, 12, 34):
        m.light(0, y, 4.5, 11, "ffd9a0")


def build(m):
    grounds(m)
    for side in (-1, 1):
        for row in range(3):
            block(m, side, row)
    stair(m)
    canopy(m)
    bridge(m, (-13, 1, 19), (13, -5, 19))
    bridge(m, (-12.5, 27, 11.6), (12.5, 29, 11.6), 2)
    for side in (-1, 1):
        for y, z in ((-19, 15.3), (13, 11.6)):
            bridge(m, (side * 28, y - 3.6, z), (side * 28, y + 3.6, z), 2)
