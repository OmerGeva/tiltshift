"""Central Fire Station, 62 Hill Street, Singapore, 1909.

Hill Street is on the negative Y side and +X runs north along it. The origin is
on the axis of the main block. The north wing follows one inferred outline.
Everything else is proportioned by eye from street photos.
"""
from math import cos, pi, sin, tau

from art import brick, glass, metal, rectangle, warm

PLACE = dict(
    name="Central Fire Station",
    at=[103.84914168, 1.29202346],
    angle=64.2,
    group="attraction",
    view=[12, 0, 9, 19.45, 54, -128],
    detail=60,
    replace=[
        [-14.2, -7.6, 14.2, 5.5], [-18.2, -.8, -14.2, 7.5], [-6, 5.5, 14.2, 9.7], [-5.2, 9.7, .2, 14.2],
        [14.2, -2.4, 44.1, 7.3], [14.2, 7.3, 44.1, 9.7],
    ],
    lot=dict(ground=[[-19.2, -1.8], [-15.4, -1.8], [-15.4, -10.6], [15.4, -10.6], [15.4, -3.6],
                     [45.1, -3.6], [45.1, 10.4], [1.2, 10.4],
                     [1.2, 15.2], [-7, 15.2], [-7, 8.5], [-19.2, 8.5]], surface="plaza"),
)

BRICK = brick("a4543f")
BAND = "a4543f"                     # small brick stripes stay untextured
WHITE = "f0ede6"
SHADE = "d9d5cc"
GRANITE = "8d8982"
RED = "c3222b"
DARKRED = "8f1a20"
COPPER = "8fb3a2"
DECK = "a9a69e"
IRON = metal("5b5f61")
PANE = glass("35443f")
GREEN = "24513b"
DOORGLASS = glass("4a4f52")
LAMP = warm("4a4f52")
ROOM = warm("35443f")

HALF, FRONT = 14.2, -7.6            # main block
CENTRE = 5.9                        # raised middle
WING0, WING1, WFRONT = 14.2, 37.6, -2.4
ANNEX = 44.1
REAR = 9.7                          # back line of the wing and the low block
TX, TY, TW = -2.5, 11.5, 5.4        # watch tower
MAIN = [(-11.3, 3.0), (-7.2, 3.0), (-3.6, 2.1), (0, 3.0), (3.6, 2.1), (7.2, 3.0), (11.3, 3.0)]


def oval(m, w, s, z, half, spring, rise, tint, out, n):
    """A door-shaped panel under a flattened arch."""
    if spring > z:
        w.panel(s, z, 2 * half, spring - z, tint, out)
    c = w.pt(s, spring, out)
    for i in range(n):
        a, b = pi * i / n, pi * (i + 1) / n
        m.tri(c, w.pt(s + half * cos(a), spring + rise * sin(a), out),
              w.pt(s + half * cos(b), spring + rise * sin(b), out), tint)


def rays(m, w, s, half, spring, rise, grow, out, n, top=99):
    """Alternate brick wedges around an arch. The white between is the wall."""
    n = n if m.detail else 4
    for i in range(n):
        a, b = pi * (i + .27) / n, pi * (i + .73) / n
        p = [(s + (half + k) * cos(t), min(top, spring + (rise + k) * sin(t)))
             for k, t in ((.06, a), (grow, a), (grow, b), (.06, b))]
        m.quad(*[w.pt(x, z, out) for x, z in p], BAND)


def engine_door(m, w, s, width, top, lit):
    half, rise = width / 2, 1.05
    spring = top - rise
    n = 10 if m.detail else 5
    oval(m, w, s, 0, half, spring, rise, RED, .05, n)
    rays(m, w, s, half, spring, rise, .85, .045, 9 if width > 2.5 else 7, 4.6)
    leaves = 4 if width > 2.5 else 2
    step = width / leaves
    pane = LAMP if lit else DOORGLASS
    if not m.detail:
        w.panel(s, 1.35, width * .84, 1.0, pane, .07)
        return
    for i in range(leaves):
        x = s - half + step * (i + .5)
        edge = abs(x - s) / half
        w.panel(x, 1.3, step * .72, 1.05, pane, .08)
        w.panel(x, 1.8, step * .72, .06, RED, .1)
        h = .78 + rise * (1 - edge * edge) ** .5 * .62
        w.panel(x, 2.55, step * .72, h, DOORGLASS, .08)
        w.panel(x, 2.55, .05, h, RED, .1)
        for k in (.36, .72, 1.08):
            if k < h - .1:
                w.panel(x, 2.55 + k, step * .72, .05, RED, .1)
        w.panel(x, .22, step * .72, .8, DARKRED, .08)
    for i in range(1, leaves):
        w.panel(s - half + step * i, .05, .05, top - .5, DARKRED, .1)


def pier(m, w, s, width, z, top, n, out=.16, depth=.62, base=0):
    """White pier with projecting brick courses, on a granite foot."""
    w.box(s, z, width, depth, top - z, WHITE, out=out, top=False)
    if base:
        w.box(s, z, width + .1, depth + .1, base, GRANITE, out=out)
    low = z + base
    step = (top - low) / n
    for i in range(n):
        if m.detail:
            w.box(s, low + step * (i + .05), width + .05, depth + .05, step * .5, BAND, out=out, top=False)
        else:
            w.panel(s, low + step * (i + .05), width, step * .5, BAND, out + depth / 2 + .03)


def casement(m, w, s, z, width, h, leaves, lit=False, low=GREEN):
    """Small-paned lights above a row of shutters or green doors."""
    if m.detail:
        w.panel(s, z, width, h, WHITE, .05)
    split = z + h * .6
    glow = ROOM if lit else PANE
    if not m.detail:
        w.panel(s, z + .1, width * .88, h * .52, low, .08)
        w.panel(s, split + .1, width * .88, h * .32, glow, .08)
        return
    step = width / leaves
    for i in range(leaves):
        x = s - width / 2 + step * (i + .5)
        w.panel(x, z + .1, step * .76, h * .54, low, .08)
        w.panel(x, split + .06, step * .82, h * .35, glow, .08)
        w.panel(x, split + .06, .05, h * .35, WHITE, .1)
        w.panel(x, split + h * .18 + .03, step * .82, .05, WHITE, .1)


def baluster_run(m, w, a, b, z, h, out, step=.36):
    """Coping and balusters, with a dark gap behind so the row reads."""
    mid, long = (a + b) / 2, b - a
    w.box(mid, z + h - .16, long, .36, .16, WHITE, out=out)
    if m.detail:
        w.box(mid, z, long, .1, h - .16, "7d817b", out=out, top=False)
    else:
        w.panel(mid, z, long, h - .16, "b4b5ae", out + .05)
        m.quad(w.pt(b, z, out - .05), w.pt(a, z, out - .05), w.pt(a, z + h - .16, out - .05), w.pt(b, z + h - .16, out - .05), "b4b5ae")
    n = max(2, round(long / step))
    if m.detail:
        for i in range(n):
            w.panel(a + long * (i + .5) / n, z, .17, h - .16, WHITE, out + .09)


def pinnacle(m, x, y, z, r=.3, h=1.35):
    base = rectangle(x, y, 1.6 * r, 1.6 * r)
    if m.detail:
        m.box(x, y, z, 2 * r, 2 * r, h * .28, WHITE, bottom=False)
    else:
        z, h = z - h * .28, h * 1.28
    for a, b in zip(base, base[1:] + base[:1]):
        m.tri((*a, z + h * .28), (*b, z + h * .28), (x, y, z + h), WHITE)


def slab(m, x0, x1, y0, y1, z, h, tint=WHITE):
    m.box((x0 + x1) / 2, (y0 + y1) / 2, z, x1 - x0, y1 - y0, h, tint)


def main_block(m):
    y = FRONT
    # Plain brick sides and back, white front.
    body = [(-HALF, y), (HALF, y), (HALF, 5.5), (-HALF, 5.5)]
    m.prism(body, 0, 9.45, BRICK, cap=DECK)
    w = m.wall((-HALF, y - .05), (HALF, y - .05))
    w.panel(HALF, 0, 2 * HALF, 9.45, WHITE, 0)
    lit = {1, 5}
    for i, (x, width) in enumerate(MAIN):
        engine_door(m, w, HALF + x, width, 3.95, i in (2, 4, 6))
    for x in (-13.5, -9.25, -5.25, -2.0, 2.0, 5.25, 9.25, 13.5):
        pier(m, w, HALF + x, 1.0 if abs(x) > 3 else .8, 0, 4.7, 6, base=1.35)
    for x in (-13.5, -9.25, -5.35, 5.35, 9.25, 13.5):
        pier(m, w, HALF + x, 1.05, 5.05, 8.35, 5)
    for i, (x, width) in enumerate(MAIN):
        casement(m, w, HALF + x, 5.15, 2.9 if width > 2.5 else 2.2, 3.1, 4 if width > 2.5 else 3, i in lit)
    # Slim pairs beside the middle window.
    for x in (-1.75, -1.2, 1.2, 1.75):
        if m.detail:
            w.box(HALF + x, 5.05, .26, .36, 3.3, WHITE, out=.18, top=False)
        else:
            w.panel(HALF + x, 5.05, .26, 3.3, SHADE, .1)
    # Entablature, cornice and roof terrace balustrade.
    slab(m, -HALF - .2, HALF + .2, y - .35, y + .3, 8.35, .8)
    slab(m, -HALF - .35, HALF + .35, y - .65, y + .3, 9.15, .25)
    for a, b in ((-13.0, -9.7), (-8.8, -6.1), (6.1, 8.8), (9.7, 13.0)):
        baluster_run(m, w, HALF + a, HALF + b, 9.45, 1.0, -.05)
    for x in (-13.6, 13.6):
        slab(m, x - .75, x + .75, y - .3, y + .4, 9.4, 1.2)
        for d in (-.4, .4):
            pinnacle(m, x + d, y + .05, 10.6)
    for x in (-9.25, 9.25):
        slab(m, x - .45, x + .45, y - .3, y + .4, 9.4, 1.15)
        pinnacle(m, x, y + .05, 10.55, .34, 1.4)
    # White cornices and brick parapets along both sides of the terraces.
    for side in (-1, 1):
        x = side * HALF
        slab(m, x - .22, x + .22, y + .4, 5.5, 8.5, .7)
        slab(m, x - .18, x + .18, y + .4, 5.5, 9.2, .9, BAND)
        slab(m, x - .25, x + .25, y + .4, 5.7, 10.1, .16)
        slab(m, min(side * CENTRE, x), max(side * CENTRE, x), 5.3, 5.7, 9.2, 1.0, BAND)
        slab(m, min(side * CENTRE, x), max(side * CENTRE, x), 5.25, 5.75, 10.1, .16)
    for w2, spots in ((m.wall((-HALF, 5.5), (-HALF, y)), (8, 10)), (m.wall((HALF, y), (HALF, 5.5)), (3.2,))):
        for s in spots:
            for z, h in ((.9, 2.2), (5.7, 2.1)):
                w2.panel(s, z, 1.05, h, WHITE, .05)
                w2.panel(s, z + .12, .8, h - .24, PANE if z < 2 else SHADE, .08)
                w2.box(s, z + h, 1.5, .24, .26, WHITE, out=.05)
        s = .5 if w2.b[1] > w2.a[1] else w2.length - .5
        for i in range(9 if m.detail else 5):
            k = 9.0 / (9 if m.detail else 5)
            w2.panel(s, .25 + i * k * .9, 1.0, k * .42, WHITE, .05)


def canopy(m):
    """First-floor gallery over the engine doors."""
    a, b = FRONT, FRONT - 2.35
    slab(m, -14.5, 14.5, b, a, 4.78, .27)
    slab(m, -CENTRE, CENTRE, b - .12, b + .15, 4.7, .5)
    n = 15
    for i in range(n if m.detail else 0):
        x = -14 + 28 * i / (n - 1)
        m.box(x, (a + b) / 2, 4.52, .24, 2.1, .26, SHADE)
    w = m.wall((-14.5, b + .05), (14.5, b + .05))
    # White middle parapet. The name panel is left blank.
    for x0, x1 in ((-5.9, -4.9), (-1.95, 1.95), (4.9, 5.9)):
        slab(m, x0, x1, b - .08, b + .16, 5.05, 1.1)
    w.panel(14.5, 5.2, 3.3, .75, SHADE, .16)
    for x0, x1 in ((-4.9, -1.95), (1.95, 4.9)):
        baluster_run(m, w, 14.5 + x0, 14.5 + x1, 5.05, 1.1, -.04)
    for side in (-1, 1):
        x0, x1 = side * 5.9, side * 14.45
        p, q = (x1, b + .05), (x1, a)
        for z in (5.2, 6.12):
            m.beam((x0, b + .05, z), (*p, z), .045, RED, 4 if m.detail else 3)
            m.beam((*p, z), (*q, z), .045, RED, 4 if m.detail else 3)
        for i in range(29):
            if m.detail or i % 7 == 0:
                x = x0 + (x1 - x0) * i / 28
                m.quad((x - .03, b + .04, 5.05), (x + .03, b + .04, 5.05),
                       (x + .03, b + .04, 6.12), (x - .03, b + .04, 6.12), RED)
                m.quad((x + .03, b + .06, 5.05), (x - .03, b + .06, 5.05),
                       (x - .03, b + .06, 6.12), (x + .03, b + .06, 6.12), RED)
        for i in range(8 if m.detail else 0):
            yy = b + .05 + 2.3 * (i + 1) / 9
            m.beam((x1, yy, 5.05), (x1, yy, 6.12), .025, RED, 3)
        m.beam((side * 5.55, b + .2, 0), (side * 5.55, b + .2, 4.75), .075, WHITE, 6 if m.detail else 4)


def centre(m):
    """Raised third storey, pediment and the two domed lanterns."""
    y, c = FRONT, CENTRE
    m.prism([(-c, y), (c, y), (c, 8.8), (-c, 8.8)], 9.4, 13.0, BRICK, cap=DECK)
    w = m.wall((-c, y - .06), (c, y - .06))
    w.panel(c, 9.4, 2 * c, 3.7, WHITE, 0)
    # Side windows sit behind balconies; the middle one stands taller.
    for x in (-3.65, 3.65):
        rays(m, w, c + x, .95, 10.95, .95, .72, .05, 9)
        for z in (9.65, 10.25, 10.85):
            for d in (-1.5, 1.5):
                w.panel(c + x + d, z, .85, .3, BAND, .05)
        fan(m, w, c + x, 10.0, .95, x > 0)
    fan(m, w, c, 10.6, 1.15, True)
    w.box(c, 9.35, 2.7, .3, .28, WHITE, out=.1)
    for x in (-1.75, 1.75):
        w.box(c + x, 9.3, .7, .42, 3.7, WHITE, out=.12, top=False)
        for z in (9.9, 10.6, 11.3, 12.0) if m.detail else ():
            w.box(c + x, z, .74, .46, .07, SHADE, out=.12)
    w.box(c, 12.0, .5, .5, 1.0, WHITE, out=.12)
    for x in (-5.45, 5.45):
        pier(m, w, c + x, .95, 9.4, 12.6, 5)
    for x in (-3.65, 3.65):
        slab(m, x - 1.75, x + 1.75, y - 1.5, y, 9.2, .3)
        for d in (-1.1, 1.1):
            m.box(x + d, y - .6, 8.75, .35, 1.1, .45, WHITE)
        w2 = m.wall((x - 1.75, y - 1.35), (x + 1.75, y - 1.35))
        baluster_run(m, w2, .3, 3.2, 9.5, .95, 0)
        for d in (-1.6, 1.6):
            slab(m, x + d - .18, x + d + .18, y - 1.5, y - .1, 9.5, .95)
    # Entablature and attic.
    slab(m, -c - .15, c + .15, y - .4, y + .4, 12.6, .55)
    slab(m, -c - .4, c + .4, y - .75, y + 3.3, 13.15, .24)
    for x in (-4.1, 4.1):
        slab(m, x - 1.75, x + 1.75, y - .1, y + 3.2, 13.39, 1.15)
        slab(m, x - 1.85, x + 1.85, y - .2, y + 3.3, 14.5, .14)
        lantern(m, x, y + 1.5)
    # Pediment, with a plain disc where the monogram would be.
    f, b = y - .6, y + 1.2
    m.tri((-2.45, f, 13.39), (2.45, f, 13.39), (0, f, 14.75), WHITE)
    m.quad((2.45, f, 13.39), (2.45, b, 13.39), (0, b, 14.75), (0, f, 14.75), WHITE)
    m.quad((-2.45, b, 13.39), (-2.45, f, 13.39), (0, f, 14.75), (0, b, 14.75), WHITE)
    m.tri((2.45, b, 13.39), (-2.45, b, 13.39), (0, b, 14.75), WHITE)
    for s in (-1, 1):
        m.beam((s * 2.6, f - .05, 13.42), (0, f - .05, 14.85), .13, SHADE, 4)
    if m.detail:
        m.beam((0, f, 13.95), (0, f - .1, 13.95), .3, SHADE, 12)
    # Brick flanks of the long upper storey, coped in white.
    for side in (-1, 1):
        x = side * c
        slab(m, x - .2, x + .2, y + 3.2, 8.9, 12.7, .75)
        slab(m, x - .28, x + .28, y + 3.2, 9.0, 13.45, .16)
        w2 = m.wall((x, y), (x, 8.8)) if side > 0 else m.wall((x, 8.8), (x, y))
        for s in (5.2, 8.6, 12.0):
            s = s if side > 0 else w2.length - s
            w2.panel(s, 10.5, 1.2, 1.5, WHITE, .05)
            w2.panel(s, 10.6, .95, 1.3, ROOM if (s < 6) else PANE, .08)
            w2.box(s, 12.0, 1.6, .22, .24, WHITE, out=.05)
        for i in range(5):
            w2.panel(.75 if side > 0 else w2.length - .75, 9.7 + i * .6, 1.5, .3, WHITE, .05)
    slab(m, -c - .2, c + .2, 8.6, 9.0, 12.7, .9)
    m.box(3.2, 4.6, 13.0, 1.3, .9, 1.4, WHITE)
    m.box(-3.4, 1.5, 13.0, 1.7, 1.1, .8, metal("b9bcba"))


def fan(m, w, s, z, half, lit):
    """Half-round window with white glazing bars."""
    spring = z + .75
    n = 10 if m.detail else 6
    oval(m, w, s, z, half + .13, spring, half + .13, WHITE, .08, n)
    oval(m, w, s, z + .1, half, spring, half, ROOM if lit else PANE, .1, n)
    if m.detail:
        for d in (-.5, 0, .5):
            h = (1 - d * d) ** .5 * half + .65
            w.panel(s + d * half, z + .1, .07, h, WHITE, .13)
        for k in (.55, 1.05):
            w.panel(s, z + k, 1.7 * half, .06, WHITE, .13)


def lantern(m, x, y):
    """Open aedicule, copper dome and spike."""
    z = 14.64
    m.box(x, y, z, 2.3, 2.1, .5, WHITE)
    for sx in (-1, 1):
        # Side walls carry the round openings seen from north and south.
        m.box(x + sx * .72, y, z + .5, .34, 1.7, 1.75, WHITE, top=False, bottom=False)
        w = m.wall((x + sx * .89, y - .85), (x + sx * .89, y + .85)) if sx > 0 else \
            m.wall((x + sx * .89, y + .85), (x + sx * .89, y - .85))
        n = 12 if m.detail else 6
        for r, tint, out in ((.42, SHADE, .02), (.3, "3c4244", .04))[0 if m.detail else 1:]:
            for i in range(n):
                a, b = tau * i / n, tau * (i + 1) / n
                m.tri(w.pt(.85, z + 1.4, out), w.pt(.85 + r * cos(a), z + 1.4 + r * sin(a), out),
                      w.pt(.85 + r * cos(b), z + 1.4 + r * sin(b), out), tint)
        if m.detail:
            for sy in (-1, 1):
                m.column(x + sx * .72, y + sy * .95, z + .5, .13, 1.75, WHITE, 8, cap=False)
            m.beam((x + sx * 1.25, y - .7, z + .72), (x + sx * 1.25, y + .7, z + .72), .3, WHITE, 8)
    m.box(x, y, z + 2.25, 2.0, 2.15, .28, WHITE)
    m.box(x, y, z + 2.53, 2.4, 2.45, .16, WHITE)
    m.column(x, y, z + 2.69, .98, .15, COPPER, 16 if m.detail else 8)
    m.dome(x, y, z + 2.8, .92, .85, COPPER, 18 if m.detail else 8, 6 if m.detail else 3)
    m.beam((x, y, z + 3.6), (x, y, z + 5.6), .06, WHITE, 5 if m.detail else 3, .03)


def tower(m):
    h, x, y = TW / 2, TX, TY
    shaft = rectangle(x, y, TW, TW)
    m.prism(shaft, 0, 25.4, BRICK, cap=False)
    step = .9
    for k, w in enumerate(m.walls(shaft)):
        # White courses wrap each corner of the brick shaft.
        for i in range(17 if m.detail else 17):
            z = 8.95 + i * step
            for s in (.75, TW - .75):
                w.panel(s, z, 1.5, step * .46, WHITE, .06)
        # Louvred belfry stage with stout little columns.
        w.panel(TW / 2, 23.05, 2.3, 2.35, "4b4a47", .05)
        w.box(TW / 2, 22.85, 2.9, .4, .2, WHITE, out=.12)
        for s in (-1.0, 0, 1.0):
            if not m.detail:
                w.panel(TW / 2 + s, 23.05, .4, 2.35, WHITE, .12)
            else:
                w.box(TW / 2 + s, 23.05, .34, .34, 2.35, WHITE, out=.14, top=False)
                for z in (23.6, 24.35):
                    w.box(TW / 2 + s, z, .5, .46, .36, WHITE, out=.14)
        if k in (1, 3):
            for s in (-1.0, 1.0):
                w.panel(TW / 2 + s, 17.4, .3, 1.7, "38302c", .05)
        # Lunette in the white upper stage.
        s = 2.6
        n = 10 if m.detail else 6
        w2 = m.wall((w.a[0] + (.1 * (x - w.a[0]) / h), w.a[1] + (.1 * (y - w.a[1]) / h)),
                    (w.b[0] + (.1 * (x - w.b[0]) / h), w.b[1] + (.1 * (y - w.b[1]) / h)))
        oval(m, w2, s, 28.45, 1.12, 28.45, 1.12, SHADE, .04, n)
        oval(m, w2, s, 28.5, .88, 28.5, .88, ROOM if k in (0, 2) else PANE, .07, n)
        if m.detail:
            for d in (-.42, 0, .42):
                w2.panel(s + d, 28.5, .06, (.77 - d * d) ** .5, WHITE, .1)
            w2.panel(s, 28.85, 1.5, .06, WHITE, .1)
    m.box(x, y, 25.3, TW + .3, TW + .3, .18, WHITE)
    m.box(x, y, 25.48, TW + .1, TW + .1, 1.45, WHITE, top=False)
    for i in range(7 if m.detail else 0):
        d = -h + TW * i / 6
        for s in (-1, 1):
            m.box(x + d, y + s * (h + .28), 26.78, .3, .5, .18, WHITE)
            m.box(x + s * (h + .28), y + d, 26.78, .5, .3, .18, WHITE)
    m.box(x, y, 26.93, TW + 1.3, TW + 1.3, .28, WHITE)
    m.box(x, y, 27.21, TW - .2, TW - .2, 2.75, WHITE, top=False, bottom=False)
    m.box(x, y, 28.25, TW + .05, TW + .05, .16, WHITE)
    m.box(x, y, 29.9, TW + .15, TW + .15, .22, WHITE)
    # Copper roof and glazed lantern, to 34 m overall.
    a, b = rectangle(x, y, TW, TW), rectangle(x, y, 1.65, 1.65)
    for i in range(4):
        j = (i + 1) % 4
        m.quad((*a[i], 30.12), (*a[j], 30.12), (*b[j], 31.7), (*b[i], 31.7), COPPER)
    m.box(x, y, 31.65, 1.6, 1.6, 1.15, WHITE)
    for w in m.walls(rectangle(x, y, 1.6, 1.6)):
        for s in (.45, 1.15):
            w.panel(s, 31.85, .45, .8, PANE, .04)
    m.box(x, y, 32.8, 1.85, 1.85, .14, COPPER)
    m.dome(x, y, 32.94, .95, .72, COPPER, 8, 4 if m.detail else 3)
    m.beam((x, y, 33.6), (x, y, 34.0), .07, COPPER, 4)
    # Raked pole and national colours, without the emblem.
    p, q = (x + 1.6, y - h - .3, 27.2), (x + 1.6, y - h - 4.2, 32.9)
    m.beam(p, q, .06, metal("c9cbca"), 5 if m.detail else 3)
    for z, tint in ((32.0, "d22f38"), (31.3, "f4f2ee")):
        k0, k1 = (z - 27.2) / 5.7, (z + .7 - 27.2) / 5.7
        y0, y1 = p[1] + (q[1] - p[1]) * k0, p[1] + (q[1] - p[1]) * k1
        f = [(p[0], y0, z), (p[0] + 1.9, y0 - .5, z - .25), (p[0] + 1.9, y1 - .5, z + .45), (p[0], y1, z + .7)]
        m.quad(*f, tint)
        m.quad(*f[::-1], tint)


def wing(m):
    """Six engine bays, set back from the main front."""
    y = WFRONT
    m.prism([(WING0, y), (WING1, y), (WING1, 7.3), (WING0, 7.3)], 0, 9.2, BRICK, cap=DECK)
    long = WING1 - WING0
    w = m.wall((WING0, y - .05), (WING1, y - .05))
    w.panel(long / 2, 0, long, 9.2, WHITE, 0)
    pitch = long / 6
    for i in range(6):
        s = pitch * (i + .5)
        engine_door(m, w, s, 2.85, 3.85, i in (1, 4))
        casement(m, w, s, 5.75, 2.8, 2.35, 4, i in (2, 5), "e2e0d9")
        w.box(s, 4.85, 2.9, .2, .85, WHITE, out=.06)
        for j in range(5):
            if m.detail:
                w.panel(s - 1.12 + j * .56, 4.98, .36, .55, "8b8f8b", .18)
        if not m.detail:
            w.panel(s, 4.98, 2.5, .5, "aeb0aa", .18)
        baluster_run(m, w, s - 1.5, s + 1.5, 9.25, .8, -.05)
    for i in range(7):
        s = min(max(pitch * i, .5), long - .5)
        pier(m, w, s, .95, 0, 4.55, 6, base=1.35)
        pier(m, w, s, .85, 4.8, 8.15, 5)
        x = WING0 + s
        if i == 6:
            slab(m, x - .75, x + .5, y - .3, y + .4, 9.2, 1.0)
            for d in (-.5, .25):
                pinnacle(m, x + d, y + .05, 10.2)
        else:
            slab(m, x - .45, x + .45, y - .3, y + .4, 9.2, .95)
            pinnacle(m, x, y + .05, 10.15, .33, 1.3)
    slab(m, WING0, WING1 + .15, y - .5, y, 4.55, .25)
    slab(m, WING0, WING1 + .15, y - .35, y + .3, 8.15, .8)
    slab(m, WING0, WING1 + .3, y - .6, y + .3, 8.95, .28)
    # Plain brick end block, then the low strip behind.
    f = y + .7
    m.prism([(WING1, f), (ANNEX, f), (ANNEX, 7.3), (WING1, 7.3)], 0, 9.0, BRICK, cap=DECK)
    for a, b, c, d in ((WING1, ANNEX + .15, f - .2, f + .15), (ANNEX - .15, ANNEX + .2, f, 7.3)):
        slab(m, a, b, c, d, 7.9, .5)
        slab(m, a, b, c, d, 9.0, .35, BAND)
        slab(m, a, b, c, d, 9.35, .15)
    for w2, spots in ((m.wall((WING1, f), (ANNEX, f)), (2.0, 4.6)), (m.wall((ANNEX, f), (ANNEX, 7.3)), (2.4, 6.2))):
        for k, s in enumerate(spots):
            w2.panel(s, 5.2, 1.15, 2.1, WHITE, .05)
            w2.panel(s, 5.3, .92, 1.9, SHADE, .08)
            w2.box(s, 7.3, 1.6, .22, .24, WHITE, out=.05)
            w2.panel(s, 1.2, 1.1, 1.7, WHITE, .05)
            w2.panel(s, 1.3, .88, 1.5, ROOM if k else PANE, .08)
    m.prism([(HALF, 7.3), (ANNEX, 7.3), (ANNEX, 9.7), (HALF, 9.7)], 0, 7.6, BRICK, cap=DECK)
    slab(m, HALF - .2, ANNEX + .2, 9.5, 9.9, 7.4, .4)
    slab(m, ANNEX - .2, ANNEX + .2, 7.4, 9.6, 7.4, .4)
    w3 = m.wall((ANNEX, 9.7), (HALF, 9.7))
    for i in range(8):
        for z in (1.0, 4.6):
            if m.detail:
                w3.panel(2.2 + i * 3.65, z, 1.7, 1.9, WHITE, .05)
            w3.panel(2.2 + i * 3.65, z + .1, 1.45, 1.7, ROOM if (i * 5 + int(z)) % 7 == 0 else PANE, .08)
    # Rooftop plant and aerials.
    for x, yy, a, b, h in ((18, 3.6, 2.2, 1.3, .9), (26.5, 4.2, 1.6, 1.2, .8), (33, 3.4, 2.6, 1.4, 1.0)):
        m.box(x, yy, 9.2, a, b, h, metal("b9bcba"))
    for x in (15.4, 17.0):
        m.beam((x, 5.9, 9.2), (x, 5.9, 12.6), .045, IRON, 4 if m.detail else 3)


def annex(m):
    """Gallery annex on the south side, and the block at the tower's foot."""
    x0, x1, y0, y1 = -18.2, -HALF, -.8, 7.5
    m.prism([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], 0, 8.4, BRICK, cap=DECK)
    m.box((x0 + x1) / 2, y0 - .02, 7.5, x1 - x0 + .3, .5, .6, WHITE)
    m.box(x0 + .02, (y0 + y1) / 2, 7.5, .5, y1 - y0 + .3, .6, WHITE)
    m.box((x0 + x1) / 2, y0 + .1, 8.4, x1 - x0, .3, .7, BAND)
    m.box(x0 + .15, (y0 + y1) / 2, 8.4, .3, y1 - y0, .7, BAND)
    w = m.wall((x0, y0), (x1, y0))
    w.panel(3.0, 4.6, 1.15, 2.6, WHITE, .05)
    w.panel(3.0, 4.7, .92, 2.4, SHADE, .08)
    w = m.wall((x0, y1), (x0, y0))
    w.panel(5.2, 5.0, .75, 1.3, WHITE, .05)
    w.panel(5.2, 5.1, .55, 1.1, SHADE, .08)
    w.box(5.2, 6.3, 1.3, .22, .35, WHITE, out=.05)
    # Rear block wraps the tower and closes the court.
    m.prism([(-6, 5.5), (HALF, 5.5), (HALF, REAR), (-6, REAR)], 0, 8.7, BRICK, cap=DECK)
    slab(m, -6.2, HALF + .2, REAR - .2, REAR + .2, 8.5, .55)
    slab(m, HALF - .2, HALF + .2, 5.7, REAR - .2, 8.5, .55)
    slab(m, -6.2, -5.8, 5.7, REAR - .2, 8.5, .55)
    for a, b in (((HALF, REAR), (.4, REAR)), ((-6, REAR), (-6, 5.5)), ((-6, 5.5), (-HALF, 5.5))):
        w = m.wall(a, b)
        n = round(w.length / 3.2)
        for i in range(n):
            for z in (1.0, 5.2):
                s = w.length * (i + .5) / n
                on = (i * 3 + int(z) + round(w.length)) % 8 == 0
                if m.detail:
                    w.panel(s, z, 1.5, 2.0, WHITE, .05)
                w.panel(s, z + .1, 1.25, 1.8, ROOM if on else PANE, .08)
    # Red spiral stair beside the tower.
    cx, cy = 7.3, 7.6
    m.beam((cx, cy, 8.7), (cx, cy, 14.6), .07, RED, 5 if m.detail else 3)
    n = 22 if m.detail else 5
    for i in range(n):
        a, b = tau * 1.75 * i / n, tau * 1.75 * (i + 1) / n
        za, zb = 8.8 + 4.6 * i / n, 8.8 + 4.6 * (i + 1) / n
        p, q = (cx + .95 * cos(a), cy + .95 * sin(a)), (cx + .95 * cos(b), cy + .95 * sin(b))
        m.tri((cx, cy, zb), (*p, zb), (*q, zb), DARKRED)
        if m.detail:
            m.beam((*p, za + .95), (*q, zb + .95), .035, RED, 3)
            m.beam((*p, za), (*p, za + .95), .025, RED, 3)


def build(m):
    main_block(m)
    canopy(m)
    centre(m)
    tower(m)
    wing(m)
    annex(m)
    if m.detail:
        for x in (-7.2, 0, 7.2):
            m.light(x, FRONT - 1.0, 1.9, 2.7, "ffcf94")
