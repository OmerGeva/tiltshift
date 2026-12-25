"""Church of Our Lady of Salvation, Dadar. Charles Correa, 1974 to 1977.

Four low square rooms share walls and courtyards. A concrete shell flares up
from each one to an off-centre oval skylight. The origin is the middle of the
nave and the S. K. Bole Road entrance is on the negative Y side.
"""
from math import cos, exp, pi, sin, tau

from art import (ashlar, brass, glass, leaf, metal, pavers, rectangle,
                 warm)

FRONT = -29.3
WEST, EAST = -25.0, 25.2
CORNER = -17.1                       # the lot steps in here, beside a neighbor
GROUND = [[CORNER, FRONT - .7], [EAST - 6, FRONT - .7], [EAST + .4, FRONT + 2.4],
          [EAST + .4, -2.4], [13.4, -2.4], [13.4, 12.4], [-1, 12.4], [-1, 23.4],
          [WEST - 2.5, 23.4], [WEST - .9, -12.5], [CORNER, -12.5]]

PLACE = dict(
    name="Portuguese Church",
    at=[72.83649083, 19.0184832],
    angle=-151.2756,
    group="attraction",
    view=[0, -4, 4.5, 19.2, 52, 126],
    detail=60,
    replace=[[[-12.3, -11.4], [12.3, -11.4], [12.3, 11.4], [-12.3, 11.4]],
             [[-16.9, -22.3], [-3.5, -22.3], [-3.5, -11.4], [-16.9, -11.4]],
             [[-15.4, 11.4], [-2, 11.4], [-2, 22.4], [-15.4, 22.4]],
             [[12.3, -15], [24.3, -15], [24.3, -3.5], [12.3, -3.5]],
             [[-2.4, -26], [12.3, -26], [12.3, -11.4], [-2.4, -11.4]]],
    lot=dict(ground=GROUND, surface="plaza"),
)

SHELL = "a6c8d3"
RIM = "4f86ad"
BLUE = "6f9fd2"
CAP = "2f55a4"
SOFFIT = "c9cdca"
FIN = "c3cbc8"
DECK = "a3b3b8"
BASALT = ashlar("4a4b4d")
TIMBER = "6f4129"
DARK = "2a2523"
LAMP = warm("4a372b")
PANE = glass("7f979e")
IRON = metal("39434c")
STONE = pavers("8d8f8b")
LAWN = "6d8b4c"
WHITE = "e8e9e4"
RED = "b8393a"

EAVE, TOP = 3.0, 3.75
INSET = 1.0

# west, south, east, north of the eaves, then skylight x, y, radii, turn, height, tilt
NAVE = (-12.3, -11.4, 12.3, 11.4), (4.2, 3.6, 3.6, 2.5, -.65, 11.5, .75)
BAPTISTERY = (-16.9, -22.3, -3.5, -11.4), (-12.1, -18.3, 2.3, 1.6, -.5, 7.9, .5)
SANCTUARY = (-15.4, 11.4, -2.0, 22.4), (-10.6, 18.4, 2.0, 1.45, .7, 8.3, .45)
ORATORY = (12.3, -15.0, 24.3, -3.5), (20.0, -10.9, 2.0, 1.45, .7, 7.5, .45)


def shell(m, room, light):
    """A square base easing into a tilted oval, one ring at a time."""
    w, s, e, n = room
    x, y, a, b, turn, high, tilt = light
    k = 1.35
    w, s, e, n = w + k, s + k, e - k, n - k
    side = 9 if m.detail else 4
    steps = 7 if m.detail else 3
    corner = [(w, s), (e, s), (e, n), (w, n)]
    base = [(p[0] + (q[0] - p[0]) * i / side, p[1] + (q[1] - p[1]) * i / side)
            for p, q in zip(corner, corner[1:] + corner[:1]) for i in range(side)]
    count = len(base)

    def oval(i, grow=1.0):
        t = tau * i / count - 3 * pi / 4 - turn
        u, v = a * grow * cos(t), b * grow * sin(t)
        return x + u * cos(turn) - v * sin(turn), y + u * sin(turn) + v * cos(turn)

    def level(i, grow=1.0):
        u, v = oval(i, grow)
        return high + tilt * ((u - x) * cos(turn) + (v - y) * sin(turn)) / a

    rings = []
    for j in range(steps + 1):
        t = j / steps
        blend = 1 - (1 - t) ** 1.28
        ring = []
        for i, p in enumerate(base):
            q = oval(i)
            ring.append((p[0] + (q[0] - p[0]) * blend, p[1] + (q[1] - p[1]) * blend,
                         TOP + (level(i) - TOP) * t))
        rings.append(ring)
    for lower, upper in zip(rings, rings[1:]):
        for i in range(count):
            j = (i + 1) % count
            m.quad(lower[i], lower[j], upper[j], upper[i], SHELL)
    # Raised collar around the glass.
    outer = [(*oval(i, 1.07), level(i) - .12) for i in range(count)]
    lip = [(*oval(i, 1.07), level(i) + .32) for i in range(count)]
    inner = [(*oval(i, .93), level(i) + .32) for i in range(count)]
    pane = [(*oval(i, .93), level(i) + .16) for i in range(count)]
    for i in range(count):
        j = (i + 1) % count
        m.quad(outer[i], outer[j], lip[j], lip[i], RIM)
        m.quad(lip[i], lip[j], inner[j], inner[i], RIM)
        m.tri((x, y, high + .16), pane[i], pane[j], PANE)
        if m.detail:
            m.quad(inner[i], inner[j], pane[j], pane[i], RIM)
    if m.detail:
        def on(u, v):
            return (x + u * cos(turn) - v * sin(turn), y + u * sin(turn) + v * cos(turn),
                    high + tilt * u / a + .2)
        for i in range(-3, 4):
            u = a * .93 * i / 4
            v = b * .93 * (1 - (i / 4) ** 2) ** .5
            m.beam(on(u, -v), on(u, v), .045, IRON, 4)
        for v in (-b * .32, b * .32):
            u = a * .93 * (1 - (.32 / .93) ** 2) ** .5
            m.beam(on(-u, v), on(u, v), .045, IRON, 4)


def slab(m, room):
    """The flat gutter that rings the foot of a shell."""
    w, s, e, n = room
    ring = rectangle((w + e) / 2, (s + n) / 2, e - w, n - s)
    m.prism(ring, EAVE, TOP, BLUE, cap=DECK)
    m.quad(*[(*p, EAVE) for p in ring[::-1]], SOFFIT)
    if m.detail:
        k = 1.28
        inner = rectangle((w + e) / 2, (s + n) / 2, e - w - 2 * k, n - s - 2 * k)
        m.sides(inner, TOP, inner, TOP + .16, RIM)


def drains(m, a, b, count):
    for i in range(count if m.detail else 0):
        t = (i + .5) / count
        m.column(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, TOP, .2, .13, SOFFIT, 8)


def doors(m, a, b, bays, lit=()):
    """Concrete fins with folding timber doors between them."""
    w = m.wall(a, b)
    step = w.length / bays
    w.panel(w.length / 2, .12, w.length, EAVE - .12, DARK, 0)
    for i in range(bays + 1):
        s = min(max(i * step, .14), w.length - .14)
        w.box(s, 0, .28, 1.0, EAVE, FIN, out=.35)
    for i in range(bays):
        s = (i + .5) * step
        if i in lit:
            w.panel(s, .9, step * .42, 1.75, LAMP, .05)
        else:
            w.panel(s, .14, step * .5, 2.6, TIMBER, .06)
            if m.detail:
                w.panel(s, .14, .05, 2.6, DARK, .09)
                for z in (1.0, 1.9):
                    w.panel(s, z, step * .5, .05, "553020", .085)
        for d in (-1, 1):
            w.box(s + d * step * .3, .14, .1, .85, 2.6, TIMBER, out=.42)
        if m.detail:
            w.panel(s, 2.76, step - .3, .2, TIMBER, .07)


def solid(m, a, b):
    """Random black basalt, as on the street wall."""
    w = m.wall(a, b)
    w.panel(w.length / 2, 0, w.length, EAVE, BASALT, .1)


def ribbon(m, path, low, crest, thick=.24):
    """The curved parapets that were added in the 1980s."""
    a, b = path
    w = m.wall(a, b)
    n = 16 if m.detail else 7
    for i in range(n):
        s, t = w.length * i / n, w.length * (i + 1) / n
        p, q = crest(i / n), crest((i + 1) / n)
        m.quad(w.pt(s, low), w.pt(t, low), w.pt(t, q - .16), w.pt(s, p - .16), BLUE)
        m.quad(w.pt(s, p - .16, .02), w.pt(t, q - .16, .02), w.pt(t, q, .02), w.pt(s, p, .02), CAP)
        m.quad(w.pt(s, p, .02), w.pt(t, q, .02), w.pt(t, q, -thick), w.pt(s, p, -thick), CAP)
        m.quad(w.pt(t, low, -thick), w.pt(s, low, -thick), w.pt(s, p, -thick), w.pt(t, q, -thick), BLUE)
    for s, t in ((0, 0), (w.length, 1)):
        z = crest(t)
        v = [w.pt(s, low, -thick), w.pt(s, low), w.pt(s, z), w.pt(s, z, -thick)]
        m.quad(*(v if s == 0 else v[::-1]), BLUE)


def frame(m, a, b, posts):
    """Concrete beam on piers that carries a room's edge across a garden."""
    w = m.wall(a, b)
    w.box(w.length / 2, EAVE, w.length, .9, .62, BLUE, top=DECK)
    m.quad(*[w.pt(s, EAVE - .01, d) for s, d in
             ((0, -.45), (w.length, -.45), (w.length, .45), (0, .45))], SOFFIT)
    for s in posts:
        w.box(w.length * s, 0, .3, .9, EAVE, FIN)


def rooms(m):
    for room, light in (NAVE, BAPTISTERY, SANCTUARY, ORATORY):
        slab(m, room)
        shell(m, room, light)
    # Nave
    doors(m, (-4.5, -10.4), (13.3, -10.4), 5, (1, 2))
    doors(m, (-11.3, 10.4), (-11.3, -10.4), 6, (1, 4))
    doors(m, (11.3, -4.5), (11.3, 10.4), 4, (2,))
    solid(m, (11.3, 10.4), (-3, 10.4))
    # Baptistery
    doors(m, (-15.9, -21.3), (-4.5, -21.3), 3, (1,))
    doors(m, (-4.5, -21.3), (-4.5, -10.4), 3, (2,))
    doors(m, (-15.9, -12.4), (-15.9, -21.3), 3)
    solid(m, (-11.3, -12.4), (-15.9, -12.4))
    # Sanctuary
    doors(m, (-14.4, 21.4), (-14.4, 12.4), 3, (1,))
    solid(m, (-3, 21.4), (-14.4, 21.4))
    solid(m, (-3, 10.4), (-3, 21.4))
    solid(m, (-14.4, 12.4), (-11.3, 12.4))
    # Oratory
    doors(m, (13.3, -14), (23.3, -14), 3, (0,))
    doors(m, (23.3, -14), (23.3, -4.5), 3, (1,))
    doors(m, (13.3, -10.4), (13.3, -14), 1)
    solid(m, (23.3, -4.5), (11.3, -4.5))
    for a, b, n in (((-3, -10.75 - .05), (11.8, -10.8), 5), ((-11.65, 9), (-11.65, -9), 6),
                    ((-15.4, -21.65), (-5, -21.65), 3), ((-16.25, -13), (-16.25, -21), 3),
                    ((13.5, -14.35), (23, -14.35), 3)):
        drains(m, a, b, n)
    # Painted parapet, rising and falling around the entrance court.
    wave = [lambda t: 3.95 + .75 * t ** 3 + .28 * (1 - t) ** 3,
            lambda t: 4.2 + .55 * sin(pi * t) ** 2,
            lambda t: 4.7 - .5 * t]
    ribbon(m, ((-3.5, -22.3), (-3.5, -11.4)), TOP, lambda t: 4.75 - .55 * t + .3 * sin(pi * t))
    ribbon(m, ((-3.5, -11.4), (12.3, -11.4)), TOP, wave[0])
    ribbon(m, ((12.3, -11.4), (12.3, -15)), TOP, wave[2])


def gardens(m):
    ring = [tuple(p) for p in GROUND]
    m.cap(ring, .09, LAWN)
    m.box(4.4, -19.9, 0, 15.8, 17.0, .12, STONE, bottom=False)
    m.box(17.7, -21.0, 0, 10.8, 12.0, .12, STONE, bottom=False)
    for room in (NAVE, BAPTISTERY, SANCTUARY, ORATORY):
        w, s, e, n = room[0]
        m.box((w + e) / 2, (s + n) / 2, 0, e - w - .5, n - s - .5, .14, "9b9b95", bottom=False)
    # Roofless garden rooms continue the building's grid to the edges of the lot.
    frame(m, (WEST + .4, -11.9), (-16.9, -11.9), (.04, .35, .67))
    frame(m, (WEST - .8, 11.9), (-15.4, 11.9), (.04, .35, .67))
    frame(m, (-16.4, FRONT + .5), (-16.4, -22.3), (.3, .75))
    frame(m, (-4.0, FRONT + 3.4), (-4.0, -22.3), (.5,))
    frame(m, (12.8, FRONT + 3.4), (12.8, -15), (.1, .4, .7))
    frame(m, (23.8, FRONT + 3.6), (23.8, -15), (.1, .4, .7))
    solid(m, (-15.4, 22.3), (WEST - 1.6, 22.3))
    m.box((WEST - 17) / 2, 22.05, 0, -15.4 - WEST + 1.6, .4, EAVE, BASALT)
    for x, y, h in ((3.2, -17.6, 7.6), (-20.6, 5.2, 7.2), (-20.0, -2.6, 8.0), (-20.4, -8.2, 5.4),
                    (-20.4, 17.0, 7.0), (-10.4, -26.2, 5.2), (21.4, -25.0, 5.0)):
        m.tree(x, y, .05, h)
    if m.detail:
        m.box(1.1, -17.1, .1, .7, .7, .95, "aba79c")
        for i in range(8):
            m.dome(WEST - .1, -9.6 + i * 3.6, .05, .75, .8 + .2 * sin(i * 2.3), leaf("55763f"), 7, 3)


def street(m):
    """Basalt boundary wall, curved coping, gates and the portal cross."""
    gate = 3.2, 9.6
    m.box((gate[0] + gate[1] - .6) / 2, FRONT + 1.7, EAVE, 15.9, 3.4, .55, BLUE, top=DECK)
    runs = [((WEST - 2, 22.5), (WEST - .4, -12.1), 0), ((CORNER + .3, FRONT), (gate[0], FRONT), 1),
            ((gate[1], FRONT), (EAST - 6, FRONT), 2), ((EAST - 6, FRONT), (EAST, FRONT + 3), 0)]
    for a, b, kind in runs:
        w = m.wall(a, b)
        w.box(w.length / 2, 0, w.length, .42, 2.75, BASALT, out=-.2)
        def crest(t, kind=kind, length=w.length):
            d = (1 - t) * length if kind == 1 else t * length
            return 3.35 + (1.35 * exp(-(d / 5.5) ** 4) if kind else 0)
        ribbon(m, (w.xy(0, .06), w.xy(w.length, .06)), 2.75, crest, .5)
    # Sign band stays blank.
    middle, wide = (gate[0] + gate[1]) / 2, gate[1] - gate[0]
    m.box(middle, FRONT + .05, 2.72, wide + .5, .4, .85, BLUE)
    m.box(middle, FRONT - .2, 2.86, wide + .1, .1, .56, WHITE)
    # Rounded gable, blank framed panel and cross above the gate.
    cx, base, r = 5.2, 3.57, 1.95
    n = 16 if m.detail else 9
    arc = [(cx - r * cos(pi * i / n), base + .75 + r * sin(pi * i / n)) for i in range(n + 1)]
    outline = [(cx - r, base)] + arc + [(cx + r, base)]
    y0, y1 = FRONT - .1, FRONT + .3
    for (a, za), (b, zb) in zip(outline, outline[1:]):
        m.tri((cx, y0, base), (b, y0, zb), (a, y0, za), BLUE)
        m.tri((cx, y1, base), (a, y1, za), (b, y1, zb), BLUE)
        m.quad((a, y0, za), (b, y0, zb), (b, y1, zb), (a, y1, za), CAP)
    m.box(cx, y0 - .05, base + .42, 1.75, .12, 1.45, WHITE)
    m.box(cx, y0 - .12, base + .54, 1.5, .06, 1.2, "7d9fb5")
    m.box(cx, FRONT + .1, base + 2.6, .4, .36, 2.05, WHITE)
    m.box(cx, FRONT + .1, base + 3.5, 1.75, .34, .4, WHITE)
    # Four gate leaves of slanting slats.
    w = m.wall((gate[0], FRONT + .1), (gate[1], FRONT + .1))
    w.panel(w.length / 2, .1, w.length, 2.62, "33383d", -.35)
    leafs = 4
    size = w.length / leafs
    for i in range(leafs + 1):
        s = min(max(i * size, .05), w.length - .05)
        w.box(s, .1, .1, .1, 2.55, WHITE)
    for z in (.12, 2.55):
        w.box(w.length / 2, z, w.length, .08, .09, WHITE)
    slats = 7 if m.detail else 3
    for i in range(leafs):
        for j in range(slats):
            s = i * size + size * (j + .5) / slats
            lean = size * .45 * (1 if i % 2 else -1)
            a, b = min(max(s - lean, i * size), (i + 1) * size), min(max(s + lean, i * size), (i + 1) * size)
            m.beam(w.pt(a, .16), w.pt(b, 2.58), .035 if m.detail else .05, WHITE, 4 if m.detail else 3)


def belfry(m):
    """Four tubular frames around a post, with two bells and a red cross."""
    x, y, post = 17.6, -20.8, 8.9
    n = 10 if m.detail else 6
    for dx, dy in ((-.24, -.24), (.24, -.24), (.24, .24), (-.24, .24)) if m.detail else ((0, 0),):
        m.column(x + dx, y + dy, .09, .3 if m.detail else .52, post, BLUE, n)
    for i in range(4):
        a = pi / 4 + pi * i / 2
        c, s = cos(a), sin(a)
        path = [(x + .25 * c, y + .25 * s, 6.75), (x + 1.85 * c, y + 1.85 * s, 6.75),
                (x + 1.85 * c, y + 1.85 * s, 8.75), (x + .25 * c, y + .25 * s, 8.75)]
        m.rail(path, .2, BLUE, 8 if m.detail else 4)
        if i % 2 == 0:
            u, v = x + 1.08 * c, y + 1.08 * s
            m.column(u, v, 7.65, .36, .55, brass("a5793b"), 10 if m.detail else 6, upper=.14)
            if m.detail:
                m.beam((u, v, 8.15), (u, v, 8.6), .04, IRON, 4)
    m.box(x, y, post, .3, .3, 1.85, RED)
    m.box(x, y, post + 1.05, 1.15, .28, .3, RED)


def build(m):
    gardens(m)
    rooms(m)
    street(m)
    belfry(m)
    m.light(4.4, -14.2, 2.6, 7, "ffc58a")
    m.light(6.4, -28.0, 2.6, 5, "ffc58a")
    m.light(18.3, -17.0, 2.4, 5, "ffc58a")
    m.light(-14.0, 0, 2.4, 6, "ffc58a")
