"""Former West Hollywood Branch Library, 1403 North Gardner Street. Honnold & Rex, 1959.

A square, flat-roofed pavilion with one corner left open as a pergola court.
Gardner Street, to the east, is on the negative Y side. +X points north and
the De Longpre Avenue wall is on the negative X side. Zero is the grade at the
entrance. Extents and roof heights follow the federal lidar.
"""
from math import cos, pi, sin

from art import brick, glass, leaf, metal, warm

SOUTH, NORTH = -10.9, 11.05       # outer faces of the roof fascia
STREET, REAR = -10.85, 10.85
HALL = -3.9                       # roof edge above the court glazing
WING = 1.4                        # south edge of the north wing
ROOF, FASCIA, BAND = 4.65, 4.9, 4.42

PLACE = dict(
    name="Former West Hollywood Branch Library",
    at=[-118.35311881, 34.09638037],
    angle=90,
    group="attraction",
    view=[-1.5, -3, 2.4, 20.35, 62, -52],
    detail=60,
    replace=[[SOUTH, STREET, NORTH, REAR], [2.85, 12.85, 8.65, 16.15]],
    lot=dict(
        ground=[-13.6, -14.7, 12.6, 17.2],
        driveway=dict(path=[[-1.45, -4.2], [-1.45, -14.6]], width=3.6, color="c8c0b2"),
    ),
)

BRICK = brick("a4513c")
LOW = brick("9c4c39")
COPE = "b8674f"
WHITE = "f1efe8"
SOFFIT = "ded8ca"
STUCCO = "e6e1d5"
DECK = "b9beb9"
ORANGE = "d9532c"
IRON = metal("2c2f31")
DUCT = "d3d6d2"
UNIT = "8d9596"
DARK = "46525c"
PANE = glass("33434d")
ROOM = warm("4a4f4c")
WALK = "c8c0b2"
MULCH = "a08a6c"
PAVING = "b9b5ac"
BED = "7c8252"
HEDGE = leaf("4f6b39")


def shell(m):
    """Walls stand slightly inside the white fascia that ties the square together."""
    i = .14
    w, e, s, n = REAR - i, STREET + i, SOUTH + i, NORTH - i
    top = BAND + .03
    # Brick to both streets, painted stucco to the court and the rear.
    m.quad((s, w, 0), (s, HALL, 0), (s, HALL, top), (s, w, top), BRICK)
    m.quad((WING, e, 0), (n, e, 0), (n, e, top), (WING, e, top), BRICK)
    m.quad((n, e, 0), (n, w, 0), (n, w, top), (n, e, top), BRICK)
    m.quad((n, w, 0), (s, w, 0), (s, w, top), (n, w, top), STUCCO)
    # Return of the De Longpre wall, then the brick pier beside the gate.
    m.quad((s, HALL, 0), (s + .4, HALL, 0), (s + .4, HALL, top), (s, HALL, top), BRICK)
    m.quad((s + .4, HALL, 0), (s + .4, HALL + .5, 0), (s + .4, HALL + .5, top), (s + .4, HALL, top), BRICK)
    m.box(WING + .02, e + .28, 0, .3, .56, top, BRICK, top=False, bottom=False)


def roof(m):
    outline = [(WING, STREET), (NORTH, STREET), (NORTH, REAR), (SOUTH, REAR), (SOUTH, HALL), (WING, HALL)]
    t = .22
    inner = [(WING + t, STREET + t), (NORTH - t, STREET + t), (NORTH - t, REAR - t),
             (SOUTH + t, REAR - t), (SOUTH + t, HALL + t), (WING + t, HALL + t)]
    m.sides(outline, BAND, outline, FASCIA, WHITE)
    m.cap(outline[::1], FASCIA, WHITE, holes=[inner])
    m.cap(inner, ROOF, DECK)
    m.sides(inner[::-1], ROOF, inner[::-1], FASCIA, WHITE)
    for a, b in ((SOUTH, WING),):          # shaded underside above the glazing
        m.quad((a, HALL + .55, BAND), (b, HALL + .55, BAND), (b, HALL, BAND), (a, HALL, BAND), SOFFIT)


def court(m):
    """Full-height glazing on the hall and a clerestory on the wing."""
    y = HALL + .5
    a, b = SOUTH + .54, WING
    w = m.wall((a, y), (b, y))
    w.panel(w.length / 2, 0, w.length, BAND, WHITE, 0)
    n = 10
    pitch = w.length / n
    for i in range(n):
        s = pitch * (i + .5)
        lamp = i in (1, 2, 5, 8)
        w.panel(s, .12, pitch - .16, 2.0, ROOM if lamp else PANE, .04)
        w.panel(s, 2.24, pitch - .16, 1.35, ROOM if i in (2, 5) else PANE, .04)
        if m.detail:
            w.box(s - pitch / 2, 0, .09, .16, 3.65, WHITE, .06)
    if m.detail:
        w.box(w.length / 2, 3.6, w.length, .2, .1, WHITE, .06)
        for i in (7, 8):                   # entrance doors below the canopy
            w.panel(pitch * (i + .5) - .02, .12, .05, 2.0, WHITE, .07)
            w.panel(pitch * (i + .5) + .16, .95, .04, .35, IRON, .1)
    w = m.wall((WING + .02, HALL + .5), (WING + .02, STREET + .7))
    w.panel(w.length / 2, 0, w.length, BAND + .02, STUCCO, 0)
    n = 6
    pitch = (w.length - .4) / n
    for i in range(n):
        w.panel(.2 + pitch * (i + .5), 2.15, pitch - .1, .72, ROOM if i in (1, 4) else PANE, .04)
    if m.detail:
        for z in (2.08, 2.87):
            w.box(w.length / 2, z, w.length - .2, .12, .07, WHITE, .05)


def pergola(m):
    """White steel carries the roof edge around the open corner."""
    d, h = .2, FASCIA - BAND
    m.box((SOUTH + WING) / 2, STREET + d / 2, BAND, WING - SOUTH, d, h, WHITE)
    m.box(SOUTH + d / 2, (STREET + HALL) / 2 + d / 2, BAND, d, HALL - STREET - d, h, WHITE)
    for x in (-8.45, -6.1, -3.75, -1.2):
        m.box(x, (STREET + HALL) / 2 + d / 2, BAND + .1, .16, HALL - STREET - d, h - .12, WHITE)
    for x in (SOUTH + .12, -3.75):
        m.box(x, STREET + .12, 0, .16, .16, BAND, WHITE, top=False, bottom=False)


def screen(m):
    """Honeycomb breeze screen: deep fins with staggered square blocks."""
    y, x0, x1, z0, z1 = STREET + .13, SOUTH + .32, -3.95, .2, 3.92
    cols, rows = 15, 10
    p, q = (x1 - x0) / cols, (z1 - z0) / rows
    for i in range(cols + 1):
        m.box(x0 + p * i, y, z0, .045, .24, z1 - z0, WHITE, top=False, bottom=False)
    for z in (z0 - .04, z1):
        m.box((x0 + x1) / 2, y, z, x1 - x0 + .05, .25, .05, WHITE)
    for i in range(cols):
        for j in range(rows):
            if (i + j) % 2 == 0:
                a, b, z = x0 + p * i, x0 + p * (i + 1), z0 + q * j
                if m.detail:
                    m.box((a + b) / 2, y, z, p - .04, .17, q, WHITE)
                else:
                    m.quad((a, y - .08, z), (b, y - .08, z), (b, y - .08, z + q), (a, y - .08, z + q), WHITE)
                    m.quad((b, y + .08, z), (a, y + .08, z), (a, y + .08, z + q), (b, y + .08, z + q), WHITE)


def canopy(m):
    """Thin orange-edged slab from the doors out past the street line."""
    a, b, back, front, z, top = -3.45, .7, HALL + .5, -12.2, 3.0, 3.3
    ring = [(a, front), (b, front), (b, back), (a, back)]
    m.sides(ring, z, ring, top, ORANGE)
    m.cap(ring, top, "cfc9bd")
    m.quad((a, back, z), (b, back, z), (b, front, z), (a, front, z), SOFFIT)
    if m.detail:
        for x in (-2.4, -.35):
            for y in (-10.8, -8.3, -5.8):
                m.quad((x - .11, y + .11, z - .01), (x + .11, y + .11, z - .01),
                       (x + .11, y - .11, z - .01), (x - .11, y - .11, z - .01), warm("f5dfb4"))
    m.light(-1.4, -8.5, 2.7, 5.2, "ffc98d")


def pickets(m, a, b, h=1.9, step=.16):
    """Dark steel fence between two points."""
    w = m.wall(a, b)
    for z in (.16, h - .1):
        w.box(w.length / 2, z, w.length, .045, .05, IRON)
    n = max(2, round(w.length / (step if m.detail else step * 3)))
    for i in range(n + 1):
        w.box(w.length * i / n, .05, .025 if m.detail else .05, .025, h - .05, IRON, top=False)


def rear(m):
    """Plain service sides. Openings here are estimates."""
    w = m.wall((NORTH - .14, REAR - .14), (SOUTH + .14, REAR - .14))
    for i in range(7):
        s = 2.2 + 2.9 * i
        w.panel(s, 2.75, 1.7, .8, WHITE, .03)
        w.panel(s, 2.83, 1.54, .64, ROOM if i in (2, 5) else PANE, .06)
    w = m.wall((NORTH - .14, STREET + .14), (NORTH - .14, REAR - .14))
    for i, s in enumerate((9.2, 11.0, 14.6, 16.4, 18.2)):
        w.panel(s, 2.75, 1.5, .8, WHITE, .03)
        w.panel(s, 2.83, 1.34, .64, ROOM if i == 3 else PANE, .06)
    w.panel(12.8, 0, 1.15, 2.25, WHITE, .03)
    w.panel(12.8, 0, .95, 2.12, "77827f", .06)


def duct(m):
    """White boxed run along the north roof edge that turns to the annex."""
    half, lo, hi = .57, 4.95, 5.85
    n = 6 if m.detail else 3
    cx, cy, r = 8.7, 13.25, 1.2
    line = [(9.9, -3.85), (9.9, cy)]
    line += [(cx + r * cos(pi / 2 * i / n), cy + r * sin(pi / 2 * i / n)) for i in range(1, n + 1)]
    line += [(5.75, cy + r)]
    sides = []
    for k, (x, y) in enumerate(line):
        a, b = line[max(k - 1, 0)], line[min(k + 1, len(line) - 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        q = (dx * dx + dy * dy) ** .5
        u, v = dy / q, -dx / q             # to the right of travel
        c = .16
        sides.append([(x + u * o, y + v * o, z) for o, z in
                      ((half, lo), (half, hi - c), (half - c, hi), (c - half, hi), (-half, hi - c), (-half, lo))])
    for p, q in zip(sides, sides[1:]):
        for i in range(6):
            j = (i + 1) % 6
            m.quad(p[i], q[i], q[j], p[j], DUCT)
    for ring, flip in ((sides[0], False), (sides[-1], True)):
        ring = ring[::-1] if flip else ring
        for i in range(1, 5):
            m.tri(ring[0], ring[i], ring[i + 1], DUCT)
    m.box(6.35, cy + r, 4.0, .9, .9, lo - 4.0 + .02, DUCT, top=False, bottom=False)
    for y in (-3, .5, 4, 7.5, 10.4):
        m.box(9.9, y, ROOF, .9, .14, lo - ROOF, UNIT, top=False, bottom=False)


def equipment(m):
    for x, y, w, d, top in ((2.8, 4.65, 4.1, 2.0, 6.55), (6.15, -6.45, 3.2, 2.4, 6.45)):
        m.box(x, y, ROOF, w - .3, d - .3, .25, "8b7c68", top=False, bottom=False)
        m.box(x, y, ROOF + .25, w, d, top - ROOF - .25, UNIT, top=DARK)
        if m.detail:
            for k in (-.27, .27):
                m.column(x + k * w, y, top, .55, .07, IRON, 12)
            for side in (-1, 1):
                for i in range(5):
                    m.box(x, y + side * (d / 2 + .012), ROOF + .5 + i * .24, w - .4, .03, .05, DARK)
    if m.detail:
        for x, y in ((-7.5, 6.4), (-4.2, 1.2), (-2.6, 8.3), (6.3, 1.6)):
            m.column(x, y, ROOF, .09, .5, UNIT, 6)
        m.box(-6.4, 9.3, ROOF, .9, .9, .35, WHITE)


def annex(m):
    m.box(5.75, 14.5, 0, 5.8, 3.3, 4.0, STUCCO, top=DECK, bottom=False)
    w = m.wall((2.85, 16.15), (2.85, 12.85))
    w.panel(1.65, 0, 1.0, 2.1, "77827f", .04)
    pickets(m, (11, 10.9), (11, 17), 2.2)


def garden(m):
    """Low brick planters, the taller garden wall and the entrance walk."""
    def flat(x0, y0, x1, y1, z, tint):
        m.quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), tint)

    flat(-3.25, -14.6, .35, HALL + .5, .13, WALK)
    flat(SOUTH + .3, STREET + .3, -3.25, HALL + .5, .11, MULCH)
    flat(.35, STREET + .3, WING, HALL + .5, .11, MULCH)
    flat(SOUTH, REAR - .2, NORTH + 1.4, 17.1, .1, PAVING)
    flat(NORTH - .2, STREET, NORTH + 1.4, REAR - .2, .1, PAVING)
    # Planter along De Longpre, around the corner to the walk.
    outer = [(-13.2, 9.9), (-13.2, -13.5), (-5.0, -13.5), (-3.45, -11.4)]
    for a, b in zip(outer, outer[1:]):
        w = m.wall(a, b)
        w.box(w.length / 2, 0, w.length + .2, .24, .42, LOW, top=COPE)
    m.cap([(-13.1, -13.4), (-5.05, -13.4), (-3.55, -11.4), (-3.55, STREET + .05),
           (SOUTH + .05, STREET + .05), (SOUTH + .05, 9.9), (-13.1, 9.9)], .34, MULCH)
    # Clipped hedge below the blank south wall, looser shrubs by the screen.
    m.box(-12.0, 3.0, .34, 1.5, 13.4, 1.05, HEDGE, bottom=False)
    shrubs = [(-12.2, -5.4, 1.2, 1.7), (-12.1, -8, 1.15, 1.9), (-12.0, -10.7, 1.2, 1.8),
              (-9.9, -12.2, .95, 1.5), (-7.6, -12.1, 1.0, 1.65), (-5.6, -12.0, .85, 1.35)]
    for x, y, r, h in shrubs:
        m.dome(x, y, .3, r, h - .3, HEDGE, 9 if m.detail else 6, 4 if m.detail else 2)
    # Garden wall in front of the wing.
    m.box(5.0, -13.95, 0, 6.2, .3, .9, LOW, top=COPE)
    m.box(2.05, -12.7, 0, .3, 2.5, .9, LOW, top=COPE)
    flat(2.2, -13.8, 11, STREET + .1, .2, BED)
    if m.detail:
        for i in range(11):
            m.dome(2.9 + i * .72, -13.2 + .3 * sin(i * 2.4), .02, .24, .32, leaf("7f8f5b"), 6, 2)
    pickets(m, (SOUTH + .1, HALL - .05), (SOUTH + .1, STREET + .3))
    pickets(m, (-3.6, STREET + .13), (WING - .1, STREET + .13), 2.0)
    m.tree(-6.6, -7.0, .1, 10.5, "jacaranda")
    m.tree(8.8, -12.5, .1, 11.5, "ficus")


def build(m):
    shell(m)
    roof(m)
    court(m)
    pergola(m)
    screen(m)
    canopy(m)
    rear(m)
    duct(m)
    equipment(m)
    annex(m)
    garden(m)
