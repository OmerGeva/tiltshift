"""CHIJMES Hall, the 1903 convent chapel at 30 Victoria Street, Singapore.

The entrance front is on the negative Y side, facing Victoria Street. The
origin is the middle of the high nave roof. Heights are judged by eye from the
proportions of the front, scaled to the width of that roof.
"""
from math import cos, pi, sin, tau

from art import circle, glass, metal, rectangle, standing_seam, warm, washed

FRONT, BLOCK, AISLE, EAST, APSE, REAR = -17.7, -13.5, 8.2, 14.3, 17.2, 21.8
NAVE = 4.9                       # half width of the nave walls
FLOOR = .5
OUTLINE = [(-5.7, FRONT - .3), (5.7, FRONT - .3), (5.7, BLOCK - .3), (8.7, BLOCK - .3), (8.7, 13),
           (6.6, 15), (6.6, 18.3), (3, REAR + .4), (-3, REAR + .4), (-6.6, 18.3), (-6.6, 15),
           (-8.7, 13), (-8.7, BLOCK - .3), (-5.7, BLOCK - .3)]

PLACE = dict(
    name="CHIJMES Hall",
    at=[103.8518885, 1.2952086],
    angle=236.08,
    group="attraction",
    view=[0, 0, 13, 19.6, 60, 96],
    detail=58,
    replace=[OUTLINE],
    lot=dict(ground=[(-7.2, -20.4), (7.2, -20.4), (9.6, -15), (9.6, 13.6), (7.6, 15.6), (7.6, 18.9),
                     (3.6, 23.2), (-3.6, 23.2), (-7.6, 18.9), (-7.6, 15.6), (-9.6, 13.6), (-9.6, -15)],
             surface="plaza"),
)

WHITE = "f0ede5"
PORCH = washed("e6cfa4")          # lamplit wall inside the entrance arches
WALL = "e9e6dc"
SOFT = "d3cfc4"
TRIM = "c3beb2"
SHADE = "a7a69f"
ROOF = standing_seam("8b9298")
SPIRE = "868e95"
LEAD = "7d8388"
PANE = glass("3f4c57")
LAMP = warm("54606a")
LOUVER = "aeb1ae"
DOOR = "b9b8b2"
OCHRE = "d79a45"
IRON = metal("44494d")
GRANITE = "6e7072"


def lancet(s, z, width, h, n=4):
    """Outline of a pointed opening, from the lower left round to lower right."""
    r, spring = width, z + h - width * .866
    a = [pi - i / n * pi / 3 for i in range(n + 1)]
    left = [(s + width / 2 + r * cos(t), spring + r * sin(t)) for t in a]
    return [(s - width / 2, z)] + left + [(2 * s - x, y) for x, y in left[-2::-1]] + [(s + width / 2, z)]


def pointed(m, w, s, z, width, h, tint, out=.06, n=None):
    p = lancet(s, z, width, h, n or (4 if m.detail else 2))
    q = [w.pt(x, y, out) for x, y in p]
    for a, b in zip(q[1:-1], q[2:]):
        m.tri(q[0], b, a, tint)


def disc(m, w, s, z, r, tint, out, n=12):
    p = [w.pt(s + r * cos(tau * i / n), z + r * sin(tau * i / n), out) for i in range(n)]
    for a, b in zip(p[1:-1], p[2:]):
        m.tri(p[0], a, b, tint)


def light_pair(m, w, s, z, width, h, tint, out=.08, trim=TRIM):
    """Two lancets below a small round light, in one pointed surround."""
    pointed(m, w, s, z - .1, width + .42, h + .4, trim, out - .04)
    pointed(m, w, s, z, width, h, tint, out)
    if m.detail:
        spring = z + h - width * .866
        w.panel(s, z, .09, spring - z + .1, WALL, out + .03)
        for side in (-1, 1):
            a, b = (s, spring + .1), (s + side * width * .43, spring + width * .28)
            p = [w.pt(a[0], a[1] - .05, out + .03), w.pt(b[0], b[1] - .05, out + .03),
                 w.pt(b[0], b[1] + .05, out + .03), w.pt(a[0], a[1] + .05, out + .03)]
            m.quad(*(p if side > 0 else p[::-1]), WALL)


def cross(m, x, y, z, h, along=(1, 0), r=.05):
    u, v = along
    m.beam((x, y, z), (x, y, z + h), r, IRON, 4)
    a = h * .31
    m.beam((x - u * a, y - v * a, z + h * .66), (x + u * a, y + v * a, z + h * .66), r, IRON, 4)


def pinnacle(m, x, y, z, size, body, point, tint=WALL):
    """A square turret with a steep stone cap."""
    m.box(x, y, z, size, size, body, tint, top=False, bottom=False)
    if m.detail:
        m.box(x, y, z + body - .12, size + .2, size + .2, .14, TRIM)
    s = rectangle(x, y, size * .92, size * .92)
    top = z + body
    for a, b in zip(s, s[1:] + s[:1]):
        m.tri((*a, top), (*b, top), (x, y, top + point), tint)
    if m.detail:
        cross(m, x, y, top + point - .1, .5, r=.025)


def balustrade(m, w, a, b, z, h, tint=WALL, out=0):
    """Solid backing with shaded pointed slots, and a projecting rail."""
    s, length = (a + b) / 2, b - a
    w.box(s, z, length, .24, h, tint, out)
    if m.detail:
        w.box(s, z + h - .1, length, .38, .12, TRIM, out)
        n = max(2, round(length / .5))
        for i in range(n):
            pointed(m, w, a + length * (i + .5) / n, z + .12, length / n * .56, h - .28, SHADE, out + .14, 1)


def pierced(m, w, top, z0, holes, depth, tint, ends):
    """A wall face with real pointed openings and their reveals."""
    at = ends[0]
    for s, width, spring_top in holes:
        x0, x1 = s - width / 2, s + width / 2
        m.quad(w.pt(at, z0), w.pt(x0, z0), w.pt(x0, top), w.pt(at, top), tint)
        p = lancet(s, z0, width, spring_top - z0, 5 if m.detail else 2)
        for (a, za), (b, zb) in zip(p, p[1:]):
            if b - a > 1e-6:
                m.quad(w.pt(a, za), w.pt(b, zb), w.pt(b, top), w.pt(a, top), tint)
            m.quad(w.pt(b, zb), w.pt(a, za), w.pt(a, za, -depth), w.pt(b, zb, -depth), SOFT)
        at = x1
    m.quad(w.pt(at, z0), w.pt(ends[1], z0), w.pt(ends[1], top), w.pt(at, top), tint)


def buttress(m, w, s, z, width, depth, h, tint, gable=True, out=0):
    w.box(s, z, width, depth, h, tint, out + depth / 2 - .02)
    if m.detail:
        w.box(s, z, width + .16, depth + .12, .5, tint, out + depth / 2 - .02)
        if gable:
            d = out + depth + .03
            m.tri(w.pt(s - width * .62, z + h - .1, d), w.pt(s + width * .62, z + h - .1, d),
                  w.pt(s, z + h + .6, d), tint)


def porch(m):
    """Three open arches to the street and one at each side."""
    x = 5.0
    w = m.wall((-x, FRONT), (x, FRONT))
    pierced(m, w, 7.1, FLOOR, [(x - 3.3, 1.65, 4.9), (x, 2.7, 6.2), (x + 3.3, 1.65, 4.9)], .5, WHITE, (0, 2 * x))
    for side in (-1, 1):
        a, b = (side * x, FRONT), (side * x, BLOCK)
        v = m.wall(a, b) if side > 0 else m.wall(b, a)
        pierced(m, v, 7.1, FLOOR, [(v.length / 2, 2.2, 5.4)], .5, WHITE, (0, v.length))
    # Rooms behind the arches, with the main doors under a glazed tympanum.
    back = m.wall((-x, BLOCK), (x, BLOCK))
    m.quad(back.pt(0, FLOOR), back.pt(2 * x, FLOOR), back.pt(2 * x, 7), back.pt(0, 7), PORCH)
    m.quad((-x, FRONT, 6.7), (-x, BLOCK, 6.7), (x, BLOCK, 6.7), (x, FRONT, 6.7), SOFT)
    pointed(m, back, x, FLOOR, 2.2, 4.8, TRIM, .04)
    pointed(m, back, x, FLOOR, 1.75, 4.4, LAMP, .08)
    back.panel(x, FLOOR, 1.75, 2.8, DOOR, .12)
    if m.detail:
        back.panel(x, FLOOR, .05, 2.8, SHADE, .15)
        for s in (-3.3, 3.3):
            pointed(m, back, x + s, 1.7, .8, 2.7, PANE, .05)
    for s in (-2.6, 2.6):
        m.light(s, FRONT + 2.4, 3.6, 4, "ffcf92")
    for s, big in ((-4.65, .85), (-1.8, .8), (1.8, .8), (4.65, .85)):
        buttress(m, w, x + s, 0, big, .5, 6.2, WHITE)
    for side in (-1, 1):
        m.box(side * 5.1, FRONT + .35, 0, .45, .8, 6.6, WHITE, bottom=False)
    # Frieze, main cornice and the wide steps.
    m.box(0, (FRONT + BLOCK) / 2 - .1, 7.1, 10.4, 4.6, .3, TRIM)
    if m.detail:
        w.box(x, 6.42, 10.1, .16, .1, TRIM, .06)
        for s in (-3.75, -3.2, -2.65, -.88, -.44, 0, .44, .88, 2.65, 3.2, 3.75):
            disc(m, w, x + s, 6.78, .17, SOFT, .05, 8)
        for s in (-3.25, 3.25):
            disc(m, w, x + s, 5.72, .34, SOFT, .05)
        for s, big in ((-4.65, 1.1), (-1.8, 1.05), (1.8, 1.05), (4.65, 1.1)):
            w.box(x + s, 7.1, big, .9, .32, TRIM, .28)
    for i in range(4):
        d = .32 * (3 - i)
        m.box(0, (FRONT + BLOCK) / 2 - .45 - d / 2, .125 * i, 11.4 + 2 * d, 5.2 + d, .125, GRANITE, bottom=False)


def upper_front(m):
    """Rose window between paired lights, with the blank ochre panel above."""
    x, y = 4.75, FRONT + .25
    ring = [(-x, y), (x, y), (x, BLOCK), (-x, BLOCK)]
    m.prism(ring, 7.3, 13.9, WHITE, cap=LEAD)
    w = m.wall((-x, y), (x, y))
    balustrade(m, w, x - 1.5, x + 1.5, 7.4, .95, WHITE, .12)
    if m.detail:
        for s in (-3.35, -2.6, 2.6, 3.35):
            disc(m, w, x + s, 7.85, .27, SOFT, .05, 8)
    for s in (-2.95, 2.95):
        light_pair(m, w, x + s, 8.9, 1.12, 3.5, PANE if s < 0 else LAMP)
    n = 24 if m.detail else 10
    disc(m, w, x, 10.4, 1.32, SOFT, .05, n)
    disc(m, w, x, 10.4, 1.02, PANE, .1, n)
    if m.detail:
        for i in range(4):
            a = pi * i / 4
            c, d = .98 * cos(a), .98 * sin(a)
            m.beam(w.pt(x - c, 10.4 - d, .13), w.pt(x + c, 10.4 + d, .13), .03, WALL, 3)
        for r in (.36, .72):
            for i in range(12):
                a, b = tau * i / 12, tau * (i + 1) / 12
                m.beam(w.pt(x + r * cos(a), 10.4 + r * sin(a), .13),
                       w.pt(x + r * cos(b), 10.4 + r * sin(b), .13), .025, WALL, 3)
    w.panel(x, 12.15, 2.7, .95, OCHRE, .06)
    for s, a, h in ((-1.7, .6, 3.0), (1.7, .6, 3.0), (-4.4, .75, 2.2), (4.4, .75, 2.2)):
        buttress(m, w, x + s, 7.3, a, .32, h, WHITE)
        w.box(x + s, 10.2, a * .9, .2, 3.6, WHITE, .06)
    m.box(0, (y + BLOCK) / 2, 13.75, 2 * x + .4, BLOCK - y + .4, .28, TRIM)
    # Side windows of the block, then the parapet and its four turrets.
    for side in (-1, 1):
        a, b = (side * x, y), (side * x, BLOCK)
        v = m.wall(a, b) if side > 0 else m.wall(b, a)
        light_pair(m, v, v.length / 2, 8.9, 1.2, 3.5, PANE)
        balustrade(m, v, .4, v.length - .4, 14.03, .65, WHITE, -.12)
        for yy in (y + .32, BLOCK - .32):
            pinnacle(m, side * 4.38, yy, 14.0, .72, 1.7, 1.8, WHITE)
        balustrade(m, w, x + (2.3 if side > 0 else -4), x + (4 if side > 0 else -2.3), 14.03, .65, WHITE, -.12)


def tower(m):
    cy, h = FRONT + 2.55, 2.12
    lower, upper = rectangle(0, cy, 2 * h, 2 * h), rectangle(0, cy, 2 * h - .12, 2 * h - .12)
    m.prism(lower, 13.9, 19.1, WHITE, cap=False)
    m.prism(upper, 19.1, 23.5, WHITE, cap=False)
    for z, r, t in ((18.95, .24, .3), (23.4, .3, .36)):
        m.box(0, cy, z, 2 * (h + r), 2 * (h + r), t, TRIM)
        if m.detail:
            m.box(0, cy, z - .2, 2 * h + .2, 2 * h + .2, .2, SOFT, top=False)
    for i, w in enumerate(m.walls(lower)):
        s = w.length / 2
        for d in (-.68, .68):
            pointed(m, w, s + d, 15.15, .95, 3.05, SOFT, .04)
            pointed(m, w, s + d, 15.25, .62, 2.6, LOUVER, .08)
        if m.detail:
            balustrade(m, w, .5, w.length - .5, 14.0, .75, WHITE, .16)
            for d in (-.68, .68):
                for j in range(6):
                    w.panel(s + d, 15.4 + j * .3, .56, .05, SHADE, .1)
        if i != 2 or m.detail:
            for e in (.14, w.length - .14):
                buttress(m, w, e, 14.0, .5, .26, 2.6, WHITE)
    for w in m.walls(upper):
        s = w.length / 2
        pointed(m, w, s, 20.05, 1.35, 2.75, SOFT, .04)
        pointed(m, w, s, 20.1, .98, 2.4, LOUVER, .08)
        if m.detail:
            w.panel(s, 20.1, .1, 1.7, WALL, .12)
            disc(m, w, s, 21.95, .2, PANE, .12, 8)
            for d in (-.26, .26):
                for j in range(6):
                    w.panel(s + d, 20.25 + j * .25, .36, .045, SHADE, .1)
        balustrade(m, w, .3, w.length - .3, 23.76, .75, WHITE, .1)
    for x in (-1, 1):
        for y in (-1, 1):
            pinnacle(m, x * 2.02, cy + y * 2.02, 23.76, .6, 1.5, 2.5, WHITE)
    m.column(0, cy, 23.76, 1.62, 11.3, SPIRE, 8, .1, phase=pi / 8)
    if m.detail:
        a, b = circle(0, cy, 1.64, 8, pi / 8), circle(0, cy, .11, 8, pi / 8)
        for p, q in zip(a, b):
            m.beam((*p, 23.76), (*q, 35.06), .045, LEAD, 3)
        for i in range(1, 9):
            t = i / 9
            m.edge(circle(0, cy, 1.63 - 1.52 * t, 8, pi / 8), 23.76 + 11.3 * t, .03, LEAD, 3)
    cross(m, 0, cy, 34.9, 2.5, r=.085)
    # Floodlights on the steps and the block roof pick out the white front.
    m.light(0, FRONT - 1.6, 9.5, 9, "ffe6bd")
    for x in (-3.6, 3.6):
        m.light(x, cy - 1.8, 16.5, 7, "ffe6bd")
        m.light(x, cy + 1, 21.5, 6, "ffe6bd")


def apse_ring(half, y0, face, y1):
    return [(half, y0), (face, y1), (-face, y1), (-half, y0)]


def nave(m):
    eave = 13.0
    ring = [(-NAVE, BLOCK), (NAVE, BLOCK)] + apse_ring(NAVE, EAST, 2.05, APSE)
    m.prism(ring, 5.6, eave, WALL, cap=False)
    walls = m.walls(ring)
    # Slate-coloured metal roof, closed by three hips over the apse.
    r = [(-5.42, BLOCK), (5.42, BLOCK)] + apse_ring(5.42, EAST + .2, 2.27, 17.7)
    ridge, apex = (0, BLOCK, 16.0), (0, EAST - .6, 16.0)
    m.quad((*r[1], eave), (*r[2], eave), apex, ridge, ROOF)
    m.quad((*r[5], eave), (*r[0], eave), ridge, apex, ROOF)
    for a, b in ((2, 3), (3, 4), (4, 5)):
        m.tri((*r[a], eave), (*r[b], eave), apex, ROOF)
    m.sides(r, eave - .22, r, eave, LEAD)
    m.cap(r[::-1], eave - .22, SOFT)
    if m.detail:
        for i in range(29):
            y = BLOCK + .6 + i * .92
            m.beam((0, y, 15.95), (0, y, 16.42), .05, IRON, 3)
            m.beam((0, y - .17, 16.24), (0, y + .17, 16.24), .05, IRON, 3)
    else:
        m.beam((0, BLOCK, 16.15), (0, EAST - .6, 16.15), .1, IRON, 3)
    cross(m, 0, EAST - .6, 15.95, 1.35, r=.055)
    # Nine clerestory bays, most of them dark at night.
    for side, w in ((0, walls[1]), (1, walls[5])):
        for i in range(9):
            j = 8 - i if side else i
            s = (i + .5) * w.length / 9
            light_pair(m, w, s, 9.25, 1.05, 2.45, LAMP if j in ((2, 6) if side else (1, 4, 7)) else PANE)
            if m.detail:
                for d in (-.75, 0, .75):
                    disc(m, w, s + d, 12.3, .17, SOFT, .04, 6)
            if i:
                w.box(i * w.length / 9, 8, .4, .3, 4.5, WALL, .1)
        if m.detail:
            w.box(w.length / 2, 11.98, w.length, .12, .1, TRIM, .05)
    for i in (2, 3, 4):
        w = walls[i]
        s = w.length / 2
        pointed(m, w, s, 6.5, 1.5, 3.9, SOFT, .04)
        pointed(m, w, s, 6.6, 1.05, 3.5, LAMP if i == 3 else PANE, .08)
        for z in (10.62, 12.0):
            w.box(s, z, w.length, .2, .12, TRIM, .06)
        balustrade(m, w, .3, w.length - .3, 10.75, 1.15, WALL, -.05)
        for e in (0, w.length) if i == 3 else ():
            w.box(e, 5.8, .55, .55, 7.0, SOFT)
        if m.detail:
            pointed(m, w, s, 6.6, .06, 3.3, WALL, .1, 1)
            for z in (7.4, 8.2, 9.0):
                w.panel(s, z, 1.02, .05, WALL, .11)
            for d in (-1.1, -.37, .37, 1.1):
                disc(m, w, s + d, 12.4, .18, SOFT, .04, 6)


def aisle(m, side):
    """Low side aisle with a balustraded flat roof and a turret on each bay."""
    pts = [(5.0, BLOCK), (AISLE, BLOCK), (AISLE, 12.6), (6.7, EAST), (NAVE, EAST), (NAVE, BLOCK)]
    ring = pts if side > 0 else [(-x, y) for x, y in pts][::-1]
    m.prism(ring, 0, 7.4, WALL, cap=LEAD)
    a, b = (side * AISLE, BLOCK), (side * AISLE, 12.6)
    w = m.wall(a, b) if side > 0 else m.wall(b, a)
    n, bay = 9, w.length / 9
    w.box(w.length / 2, 7.1, w.length, .36, .3, TRIM, .1)
    balustrade(m, w, 0, w.length, 7.4, .95, WALL, -.12)
    for i in range(n):
        j = i if side > 0 else n - 1 - i
        s = (i + .5) * bay
        door = j == 6
        pointed(m, w, s, FLOOR, 1.55, 4.45, SOFT, .04)
        pointed(m, w, s, FLOOR + .1, 1.12, 4.05, LAMP if j in ((1, 5) if side > 0 else (3, 7)) else PANE, .08)
        if m.detail:
            w.panel(s, FLOOR, .07 if not door else 1.12, 2.75, WALL if not door else DOOR, .11)
            w.panel(s, 3.25, 1.12, .1, WALL, .12)
            for d in (-.33, .33):
                w.panel(s + d, FLOOR + .1, .08, 2.7, LOUVER, .1)
            if door:
                w.box(s, 3.35, 1.9, .9, .12, TRIM, .4)
            for d in (-.62, 0, .62):
                disc(m, w, s + d, 6.35, .17, SOFT, .04, 6)
    if m.detail:
        w.box(w.length / 2, 5.95, w.length, .14, .1, TRIM, .05)
    for i in range(n + 1):
        s = min(max(i * bay, .22), w.length - .22)
        j = i if side > 0 else n - i
        if j:
            buttress(m, w, s, 0, .5, .36, 5.7, WALL)
        x, y = w.xy(s, -.05)
        pinnacle(m, x, y, 7.4, .5, 1.45, 1.7)
    # Cut corner at the rear, and the narrow front beside the porch.
    c, d = (side * AISLE, 12.6), (side * 6.7, EAST)
    v = m.wall(c, d) if side > 0 else m.wall(d, c)
    pointed(m, v, v.length / 2, 1.5, .8, 3.3, PANE, .06)
    v.box(v.length / 2, 7.1, v.length, .36, .3, TRIM, .1)
    balustrade(m, v, 0, v.length, 7.4, .95, WALL, -.12)
    c, d = (side * 5.0, BLOCK), (side * AISLE, BLOCK)
    f = m.wall(c, d) if side > 0 else m.wall(d, c)
    s = f.length / 2
    f.box(s, 7.1, f.length, .4, .3, TRIM, .12)
    balustrade(m, f, 0, f.length, 7.4, .95, WHITE, -.1)
    pointed(m, f, s, FLOOR, 2.0, 4.6, SOFT, .04)
    pointed(m, f, s, FLOOR, 1.5, 4.1, PANE, .08)
    f.panel(s, FLOOR, 1.5, 2.7, DOOR, .12)
    f.box(s, FLOOR + 2.7, 2.1, .35, .14, TRIM, .15)
    e = f.length - .32 if side > 0 else .32
    buttress(m, f, e, 0, .62, .34, 6.1, WHITE)
    if m.detail:
        f.panel(s, FLOOR, .05, 2.7, SHADE, .14)
        for q in (-1, 1):
            disc(m, f, s + q * .98, 5.6, .3, SOFT, .04)
            disc(m, f, s + q * .98, 5.6, .18, PANE, .07, 8)
        for q in (-.9, -.3, .3, .9):
            disc(m, f, s + q, 6.75, .17, SOFT, .04, 6)
    flying(m, side)
    m.light(side * 9, -6, 2.2, 6, "ffe0ae")
    m.light(side * 9, 6, 2.2, 6, "ffe0ae")


def flying(m, side):
    """Quarter arch from the aisle turret up to the front block."""
    n, y0, y1 = (8 if m.detail else 3), BLOCK + .02, BLOCK + .5
    top, low = [], []
    for i in range(n + 1):
        t = i / n
        a = pi / 2 * t
        x = 8.0 - 3.3 * t
        top.append((side * x, 9.0 + 3.4 * sin(a * .92)))
        low.append((side * (7.85 - 3.15 * t), 8.35 + 3.3 * sin(a * .92)))
    for (a, za), (b, zb), (c, zc), (d, zd) in zip(low, low[1:], top[1:], top):
        q = [(a, y0, za), (b, y0, zb), (c, y0, zc), (d, y0, zd)]
        r = [(x, y1, z) for x, _, z in q]
        if side > 0:
            q, r = q[::-1], r[::-1]
        m.quad(*q, WHITE)
        m.quad(*r[::-1], WHITE)
        e = [(d, y0, zd), (c, y0, zc), (c, y1, zc), (d, y1, zd)]
        g = [(a, y1, za), (b, y1, zb), (b, y0, zb), (a, y0, za)]
        m.quad(*(e[::-1] if side > 0 else e), TRIM)
        m.quad(*(g[::-1] if side > 0 else g), SOFT)


def rear_rooms(m):
    """Lower rooms wrapped around the apse, with a plain lean-to roof."""
    out = [(6.1, EAST), (6.1, 18.0), (2.7, REAR), (-2.7, REAR), (-6.1, 18.0), (-6.1, EAST)]
    m.prism(out, 0, 5.9, WALL, cap=LEAD)
    for i in range(5):
        w = m.wall(out[i], out[i + 1])
        s = w.length / 2
        w.box(s, 5.7, w.length + .1, .4, .3, TRIM, .08)
        if m.detail:
            w.box(s, 4.55, w.length, .12, .1, TRIM, .04)
            k = round(w.length / .42)
            for j in range(k):
                pointed(m, w, w.length * (j + .5) / k, 4.75, .24, .75, SOFT, .04, 1)
        pointed(m, w, s, FLOOR, 1.6, 3.7, SOFT, .04)
        if i in (0, 2, 4):
            w.panel(s, FLOOR, 1.35, 2.2, DOOR, .08)
            if m.detail:
                w.panel(s, FLOOR, .05, 2.2, SHADE, .11)
                w.box(s, FLOOR + 2.2, 1.6, .2 if i == 2 else .8, .12, TRIM, .1 if i == 2 else .35)
        else:
            pointed(m, w, s, FLOOR + .2, 1.0, 3.1, LAMP if i == 1 else LOUVER, .08)
            if m.detail:
                for j in range(7):
                    w.panel(s, 1.0 + j * .27, .9, .04, SHADE, .1)
    for x, y in out[1:5]:
        m.box(x * .985, y * .985, 0, .75, .75, 6.0, SOFT, top=False, bottom=False)
        pinnacle(m, x * .985, y * .985, 6.0, .62, 1.0, 1.9)
    m.light(0, REAR + 1.2, 1.5, 6, "ffe0ae")


def build(m):
    porch(m)
    upper_front(m)
    tower(m)
    nave(m)
    for side in (-1, 1):
        aisle(m, side)
    rear_rooms(m)
