"""SIES College of Arts, Science and Commerce, Sion West, Mumbai.

Five levels of classrooms wrap a paved quadrangle. The street front is on the
negative Y side (south-east) and the entrance is in its left corner.
"""
from art import glass, leaf, metal, pavers, rectangle, warm, washed

PLACE = dict(
    name="SIES College of Arts, Science and Commerce",
    at=[72.86136627, 19.0412154],
    angle=55.8,
    group="attraction",
    view=[0, 0, 7, 18.55, 52, -14],
    detail=80,
    replace=[[[-26.3, -18.6], [-21.2, -18.6], [-21.2, -24.4], [24, -24.4], [24, -19.3],
              [26.3, -19.3], [26.3, 24.4], [-26.3, 24.4]]],
    lot=dict(ground=[-28.2, -27.6, 27, 26.4], surface="plaza"),
)

# Counterclockwise outer wall, then the quadrangle.
OUTER = [(-26.3, -18.6), (-21.2, -18.6), (-21.2, -24.4), (24, -24.4), (24, -19.3),
         (26.3, -19.3), (26.3, 24.4), (-26.3, 24.4)]
W, S, E, N = -15.0, -11.0, 15.0, 12.7
COURT = [(W, S), (W, N), (E, N), (E, S)]          # clockwise, so walls face inward
FLOOR, BASE, LEVELS = 3.55, .9, 5
EAVE = BASE + FLOOR * LEVELS                       # 18.65
TOP = EAVE + .5
TOWER = (12.55, 3.2, 4.9, 5.6)                     # lift shaft against the north-east wing
TOWER_TOP = 23.2

WHITE = "f0ebe0"
CREAM = "e6d6ac"
PIER = "f6f1e6"
RED = "a8323a"
PLINTH = "8f3135"
TILE = "a4604a"
SLAB = "b9ab92"
ROOF = "cdc4b1"
COPING = "ddd5c4"
SHADE = "6d6359"
PANE = glass("3d5963")
TEAL = glass("2f7480")
LAMP = warm("5b6460")
IRON = metal("b9bcbb")
SOLAR = glass("243a63")
GRID = "b7c1cc"
TANK = "25272a"
GATE = "d8602a"
WALL = "b0512f"
SHEET = "3f8f78"
PAVE = pavers("d9d0c0")
LEAF = leaf("50743b")


def occupied(face, bay, floor):
    return (face * 37 + bay * 53 + floor * 71 + (bay + 2) * (bay + face) * (floor + 3) * 5) % 101 < 13


def outside(m, k, w):
    """White bay grid, sill bands and dark sashes. The top floor sits over a ledge."""
    n = max(1, round(w.length / 3.77))
    step = w.length / n
    if w.length < 3:
        n = 0
    w.panel(w.length / 2, 0, w.length, BASE + .15, PLINTH, .05)
    for f in range(LEVELS):
        z = BASE + f * FLOOR + 1.05
        high = 1.7
        if n and not m.detail:
            w.panel(w.length / 2, z, w.length - .7, high, PANE, .04)
        for i in range(n):
            s = step * (i + .5)
            lit = occupied(k, i, f)
            if m.detail:
                w.panel(s, z, step - .95, high, LAMP if lit else PANE, .04)
                w.panel(s, z, .09, high, PIER, .07)
                w.panel(s, z + 1.2, step - .95, .07, PIER, .075)
                w.box(s, z + high, step - .6, .5, .1, SLAB, .25)
                if (i * 3 + f * 5 + k) % 13 == 0:
                    w.box(s + .8, z - .75, .85, .4, .6, COPING, .26)
            elif lit:
                w.panel(s, z, step - .95, high, LAMP, .06)
    for i in range(n + 1):
        s = min(max(step * i, .2), w.length - .2) if n else w.length * i
        if n:
            if m.detail:
                w.box(s, BASE, .4, .36, 4 * FLOOR - BASE + .9, PIER, .12)
                w.panel(s, 4 * FLOOR + BASE, .5, FLOOR, WHITE, .06)
            else:
                w.panel(s, BASE, .55, LEVELS * FLOOR, PIER, .1)
    # Ledge below the top floor and the roof slab.
    if m.detail:
        w.box(w.length / 2, 4 * FLOOR + BASE - .02, w.length + .6, .7, .16, SLAB, .3)


def gallery(m, k, w, gap=None):
    """Quadrangle side: open corridors below, glazed corridors above, red lines."""
    n = round(w.length / 3.35)
    step = w.length / n
    mid = w.length / 2
    w.panel(mid, 0, w.length, BASE + .35, PLINTH, .06)
    for f in range(LEVELS):
        z = BASE + f * FLOOR
        tint = PANE if f == 0 else SHADE if f < 3 else TEAL
        w.panel(mid, z + 1.25, w.length, FLOOR - 1.25 - .3, tint, .03)
        if f and m.detail:
            # Deep white parapet, a red line at its foot and a yellow slab edge.
            w.box(mid, z + .02, w.length, .5, 1.23, WHITE, .27)
            w.panel(mid, z + .02, w.length, .15, RED, .54)
            w.box(mid, z - .2, w.length, .62, .2, CREAM, .31)
        elif f:
            w.panel(mid, z - .2, w.length, 1.45, WHITE, .1)
            w.panel(mid, z - .02, w.length, .2, RED, .14)
        for i in range(n):
            s = step * (i + .5)
            if occupied(k + 9, i, f) and not (gap and gap[0] < s < gap[1]):
                w.panel(s, z + 1.35, step * .5, 1.45, LAMP, .06)
            if m.detail:
                w.panel(s, z + 1.25, .08, FLOOR - 1.55, PIER, .08)
                if 0 < f < 3:                     # classroom door behind the parapet
                    w.panel(s + step * .27, z + 1.25, .8, 1.3, CREAM, .05)
    for i in range(n + 1):
        s = min(max(step * i, .2), w.length - .2)
        if m.detail:
            for f in range(LEVELS):
                z = BASE + f * FLOOR + 1.2
                w.box(s, z, .42, .3, FLOOR - 1.4, CREAM, .17)
        else:
            w.panel(s, BASE + .35, .42, LEVELS * FLOOR - .5, CREAM, .07)
    # Sloping tiled eave.
    a, b = w.pt(0, EAVE + .28, 0), w.pt(w.length, EAVE + .28, 0)
    c, d = w.pt(w.length - .8, EAVE - .16, .8), w.pt(.8, EAVE - .16, .8)
    m.quad(d, c, b, a, TILE)
    if m.detail:
        m.quad(a, b, c, d, SLAB)


def tower(m):
    x, y, w, d = TOWER
    m.box(x, y, 0, w, d, TOWER_TOP, WHITE, bottom=False)
    m.box(x, y, 0, w + .1, d + .1, BASE + .5, PLINTH, bottom=False, top=False)
    m.box(x, y, TOWER_TOP, w + 1, d + 1, .28, SLAB, top=TILE)
    m.prism(rectangle(x, y, w + 1, d + 1), TOWER_TOP + .28, TOWER_TOP + .8, TILE,
            roof=rectangle(x, y, .6, .6))
    # Red slot with white fins and small staggered panes, facing the quadrangle.
    face = m.wall((x - w / 2, y + d / 2), (x - w / 2, y - d / 2))
    s, low, high = face.length / 2, 1.7, 19.5
    face.panel(s, low - .12, 2.5, high + .24, PIER, .06)
    for i in (-1, 0, 1):
        face.panel(s + i * .74, low, .58, high, RED, .1)
        for f in range(LEVELS):
            face.panel(s + i * .74, 3.4 + f * FLOOR + i * .3, .56, 1.15,
                       LAMP if (f + i) % 4 == 1 else PANE, .14)
    if m.detail:
        for t in (-1.2, -.37, .37, 1.2):
            face.box(s + t, low, .14, .22, high, PIER, .14)


def table(m, x, y, z, w, d, rise, along):
    """One tilted solar table. `along` is the row direction. It faces south."""
    if along == "y":
        a = [(x - w / 2, y - d / 2, z), (x + w / 2, y - d / 2, z + rise),
             (x + w / 2, y + d / 2, z + rise), (x - w / 2, y + d / 2, z)]
    else:
        a = [(x - w / 2, y - d / 2, z), (x + w / 2, y - d / 2, z),
             (x + w / 2, y + d / 2, z + rise), (x - w / 2, y + d / 2, z + rise)]
    m.quad(*a, SOLAR)
    m.quad(*[(px, py, pz - .09) for px, py, pz in a[::-1]], COPING)
    if not m.detail:
        return

    def at(u, v):
        p = [a[0][i] + (a[1][i] - a[0][i]) * u + (a[3][i] - a[0][i]) * v for i in range(3)]
        return (p[0], p[1], p[2] + .03)

    long = d if along == "y" else w
    n = round(long)
    for i in range(n + 1):
        t = .035 / long
        c = min(max(i / n, t), 1 - t)
        if along == "y":
            m.quad(at(0, c - t), at(1, c - t), at(1, c + t), at(0, c + t), GRID)
        else:
            m.quad(at(c - t, 0), at(c + t, 0), at(c + t, 1), at(c - t, 1), GRID)
    if along == "y":
        m.quad(at(.49, 0), at(.51, 0), at(.51, 1), at(.49, 1), GRID)
    else:
        m.quad(at(0, .49), at(1, .49), at(1, .51), at(0, .51), GRID)
    for u in (.12, .88):
        for v in (.12, .88):
            p = at(u, v)
            m.box(p[0], p[1], TOP - .1, .16, .16, p[2] - TOP + .02, IRON, bottom=False, top=False)


def roof(m):
    m.cap(OUTER, TOP - .15, ROOF, [COURT[::-1]])
    for ring in (OUTER, COURT):
        for w in m.walls(ring):
            w.box(w.length / 2, EAVE - .05, w.length, .34, .55, COPING, -.17)
    z = TOP + .25
    for y in (-13.5, -6.6, .3, 7.2, 14.1):
        table(m, -20.7, y, z, 3.9, 6, 1.15, "y")
        table(m, 20.7, y, z, 3.9, 6, 1.15, "y")
    for x in (-13.2, -4.4, 4.4, 13.2):
        table(m, x, -17.4, z, 8, 3.9, 1.15, "x")
    for x in (-13.2, -4.4, 4.4):
        table(m, x, 18.3, z, 8, 3.9, 1.15, "x")
    # Black water tanks on a white plinth near the back corner.
    m.box(14.2, 19.6, TOP - .15, 6.4, 2.6, .55, WHITE, bottom=False)
    for x in (12.2, 14.2, 16.2):
        m.column(x, 19.6, TOP + .4, .88, 1.5, TANK, 12 if m.detail else 8, cap=False)
        m.column(x, 19.6, TOP + 1.9, .88, .25, TANK, 12 if m.detail else 8, upper=.3)
    if m.detail:
        for i, x in enumerate((-12, -10.9, -4, -2.9, -1.8, 5, 6.1)):
            m.box(x, 14.0, TOP - .15, .85, .38, .75, COPING, bottom=False)
            m.quad((x - .28, 13.8, TOP), (x + .28, 13.8, TOP), (x + .28, 13.8, TOP + .5),
                   (x - .28, 13.8, TOP + .5), SHADE)
        for x in range(-20, 24, 4):
            m.beam((x, -24.1, TOP), (x, -24.1, TOP + .9), .035, IRON, 4)
        m.beam((-20, -24.1, TOP + .9), (23, -24.1, TOP + .9), .035, IRON, 4)
        m.beam((-20, -24.1, TOP + .5), (23, -24.1, TOP + .5), .03, IRON, 4)


def quadrangle(m):
    m.cap(COURT[::-1], .06, PAVE)
    x, y = -2.2, .85

    def frame(w, d, t, tint):
        for s in (-1, 1):
            m.box(x, y + s * (d - t) / 2, .07, w, t, .03, tint, bottom=False)
            m.box(x + s * (w - t) / 2, y, .07, t, d - 2 * t, .03, tint, bottom=False)

    frame(20.5, 19, .8, "b8555a")
    if m.detail:
        frame(4.4, 4.4, .45, "b8555a")
        frame(1.7, 1.7, .5, "b8555a")
        for px in (-13.6, -11.8):
            m.ellipsoid(px, 11.4, .9, .7, .7, .85, LEAF, 7, 4)
    m.tree(12.6, -2.6, 0, 4.6)
    m.tree(12.8, 9.5, 0, 3.6)


def entrance(m):
    """Doorway in the recessed corner, green sheet canopy, orange gate and blank sign."""
    x, y = -23.75, -18.6
    w = m.wall((-26.3, y), (-21.2, y))
    w.panel(2.55, .3, 4.5, 3.6, PLINTH, .08)
    w.panel(2.55, .45, 3, 2.7, LAMP, .13)
    w.panel(2.55, 3.25, 2.4, .5, COPING, .13)
    for i in range(3 if m.detail else 1):
        m.box(x, y - .9 - .32 * i, .06, 4.4, 1.8, .42 - .14 * i, SLAB, bottom=False)
    a = [(-26.2, -24.6, 3.75), (-21.4, -24.6, 3.75), (-21.4, -18.65, 4.3), (-26.2, -18.65, 4.3)]
    m.quad(*a, SHEET)
    m.quad(*[(px, py, pz - .06) for px, py, pz in a[::-1]], SHEET)
    for px in (-26, -21.6):
        m.box(px, -24.4, 0, .14, .14, 3.8, COPING, bottom=False)
    # Gate portal at the lot line. The panel stays blank.
    g = -27.2
    for px in (-26.4, -21.1):
        m.box(px, g, 0, .28, .28, 4.1, GATE, bottom=False)
    m.box(x, g, 4.1, 5.9, .24, 1.7, GATE)
    for px, s in ((-26.2, 1), (-21.3, -1)):
        if m.detail:
            for z in (.2, 1.2, 2.1):
                m.box(px, g + 1.05, z, .08, 2, .12, GATE)
            for i in range(6):
                m.box(px, g + .1 + i * .38, .2, .07, .09, 2, GATE, bottom=False)
        else:
            m.box(px, g + 1.05, .2, .08, 2, 2, GATE)
    m.light(x, -21.6, 3.4, 6.5, "ffd79a")
    # Front boundary wall with its coping.
    m.box(2.9, g, 0, 47.6, .26, 1.25, WALL, bottom=False)
    m.box(2.9, g, 1.25, 47.8, .4, .1, COPING)
    m.box(-27.3, g, 0, 1.5, .26, 1.25, WALL, bottom=False)
    if m.detail:
        for i in range(13):
            m.box(-20.6 + i * 3.92, g, 1.35, .07, .07, .85, SHADE, bottom=False)
        for z in (1.7, 2.15):
            m.box(2.9, g, z, 47.4, .05, .05, SHADE)


def build(m):
    for k, w in enumerate(m.walls(OUTER)):
        m.quad(w.pt(0, 0), w.pt(w.length, 0), w.pt(w.length, EAVE), w.pt(0, EAVE), WHITE)
        outside(m, k, w)
    for k, w in enumerate(m.walls(COURT)):
        m.quad(w.pt(0, 0), w.pt(w.length, 0), w.pt(w.length, EAVE), w.pt(0, EAVE), CREAM)
        # The lift shaft hides part of the north-east side.
        gap = (N - 3.2 - 2.8, N - 3.2 + 2.8) if k == 2 else None
        gallery(m, k, w, gap)
    roof(m)
    tower(m)
    quadrangle(m)
    entrance(m)
    for i, (x, h) in enumerate(((-18.4, 9), (-12, 5.4), (-3, 9.8), (6, 5.6), (14, 8.8), (21, 5.2))):
        m.tree(x, -25.9, 0, h, "" if i % 2 else "palm")
    m.light(0, 1, 4.5, 11, "ffdca6")
