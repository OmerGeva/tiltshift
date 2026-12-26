"""Armenian Church of Saint Gregory the Illuminator, 60 Hill Street, Singapore.

The origin is the crossing of the four arms. Hill Street and the steeple are
on the negative Y side, the main entrance on the positive Y side. Plan extents
are regularized from one machine-inferred footprint. All heights are by eye.
"""
from math import cos, pi, sin, tau

from art import Model, clay, metal, warm, washed

PLACE = dict(
    name="Armenian Church",
    at=[103.84941215, 1.29310089],
    angle=63.6,
    group="attraction",
    view=[0, 0, 8.5, 20.1, 60, -24],
    detail=60,
    replace=[[[-3.4, -12.65], [3.4, -12.65], [3.4, -6.95], [7.1, -6.95], [7.1, -3.3], [13.6, -3.3],
              [13.6, 3.3], [7.1, 3.3], [7.1, 12.52], [-7.1, 12.52], [-7.1, 3.3], [-13.6, 3.3],
              [-13.6, -3.3], [-7.1, -3.3], [-7.1, -6.95], [-3.4, -6.95]]],
    lot=dict(ground=[[-14.1, -4.2], [-7.9, -9], [-5, -16], [17, -16], [17, 19.5],
                     [-5.5, 19.5], [-8.2, 13], [-8.2, 8], [-14.1, 4.2]], surface="lawn"),
)

WHITE = "f4f1e8"
TRIM = "fbf8f0"
SHADE = "ddd9cf"
PLINTH = "e9e5db"
SPIRE = washed("f6f3ea")
FLOOR = "b9b1a4"
DECK = "c9c5bb"
TILE = clay("a9503c")
RIDGE = clay("bf6a50")
LOUVRE = "c9c8c1"
SLAT = "a5a59f"
TIMBER = "4c3429"
LAMP = warm("cbb995")
IRON = metal("3a3a3a")

BASE = 1.0            # top of the plinth and portico floor
HEAD = 6.0            # underside of the entablature
CORNICE = 7.55        # top of the cornice
PARAPET = 8.7
CORE = 6.75           # wall face of the square body


def turned(m, quarter, draw, *args):
    """Draw an arm facing -Y, then turn it by quarter turns."""
    part = Model(m.detail)
    draw(part, *args)
    c, s = ((1, 0), (0, 1), (-1, 0), (0, -1))[quarter % 4]
    for a, b, d, tint in part.faces:
        m.faces.append((*[(x * c - y * s, x * s + y * c, z) for x, y, z in (a, b, d)], tint))


def column(m, x, y, r=.36):
    """Tuscan Doric column with a square base block and capital."""
    n = 14 if m.detail else 6
    if m.detail:
        m.box(x, y, BASE, .92, .92, .16, TRIM, bottom=False)
        m.column(x, y, BASE + .16, r + .07, .14, TRIM, n)
        m.column(x, y, BASE + .3, r, HEAD - BASE - .74, WHITE, n, upper=r * .84, cap=False)
        m.column(x, y, HEAD - .44, r * .84, .2, TRIM, n, upper=r + .06, cap=False)
    else:
        m.column(x, y, BASE, r, HEAD - BASE - .24, WHITE, n, upper=r * .84, cap=False)
    m.box(x, y, HEAD - .24, .92, .92, .24, TRIM, top=False)


def pier(m, x, y, w=.8, d=.8):
    m.box(x, y, BASE, w, d, HEAD - BASE, WHITE, top=False, bottom=False)
    if m.detail:
        m.box(x, y, BASE, w + .14, d + .14, .28, TRIM, bottom=False)
        m.box(x, y, HEAD - .34, w + .1, d + .1, .12, TRIM)
        m.box(x, y, HEAD - .22, w + .2, d + .2, .22, TRIM, top=False)


def beam_run(m, a, b):
    """Entablature on one eave: architrave, frieze and stepped cornice."""
    w = m.wall(a, b)
    mid, n = w.length / 2, w.length
    w.box(mid, HEAD, n, .7, .98, WHITE, -.35, top=False)
    if m.detail:
        w.box(mid, HEAD + .34, n + .1, .12, .09, TRIM, .02)
    w.box(mid, HEAD + .98, n + .36, .7, .24, TRIM, -.17)
    w.box(mid, HEAD + 1.22, n + .7, .9, CORNICE - HEAD - 1.22, TRIM, -.1)


def parapet(m, a, b):
    """Solid end blocks with a run of white balusters between them."""
    w = m.wall(a, b)
    n, mid = w.length, w.length / 2
    w.box(mid, CORNICE, n, .32, .26, TRIM, -.25)
    w.box(mid, PARAPET - .2, n, .4, .2, TRIM, -.25)
    end = min(.75, n * .18)
    for s in (end / 2, n - end / 2):
        w.box(s, CORNICE + .26, end, .32, .69, WHITE, -.25, top=False)
    span = n - 2 * end
    if m.detail:
        k = max(2, round(span / .4))
        for i in range(k):
            x, y = w.xy(end + span * (i + .5) / k, -.25)
            m.lathe(x, y, [(.07, CORNICE + .26), (.13, CORNICE + .5), (.06, CORNICE + .95)], TRIM, 5)
    else:
        w.box(mid, CORNICE + .26, span, .1, .69, "d9c4b8", -.25, top=False)


def pediment(m, half, y, rise, depth):
    """Low gable over the front at y, thickness running inward."""
    z, h = CORNICE, half + .3
    lo, hi = y - .02, y + depth
    m.tri((-h, lo, z), (h, lo, z), (0, lo, z + rise), WHITE)
    m.tri((h, hi, z), (-h, hi, z), (0, hi, z + rise), SHADE)
    for s in (-1, 1):
        # A raking cornice as a sloped slab, standing out from the face.
        a, b = (s * h, z), (0, z + rise)
        t = .34
        front = y - .32
        p = [(a[0], front, a[1]), (b[0], front, b[1]), (b[0], front, b[1] + t), (a[0], front, a[1] + t)]
        q = [(x, hi, k) for x, _, k in p]
        for i, j in ((0, 1), (1, 2), (2, 3), (3, 0)):
            f = [p[i], q[i], q[j], p[j]]
            m.quad(*(f if s < 0 else f[::-1]), TRIM)
        m.quad(*(p if s < 0 else p[::-1]), TRIM)
        m.quad(*(q[::-1] if s < 0 else q), TRIM)
        if m.detail:
            y2 = y - .12
            r = [(a[0] * .955, y2, z + .02), (0, y2, z + rise - .2), (0, y2, z + rise + .02), (a[0], y2, z + .02)]
            m.quad(*(r if s < 0 else r[::-1]), SHADE)


def steps(m, x, y, w, face):
    """Four risers down from the floor. face is the outward direction."""
    k = 5 if m.detail else 2
    for i in range(k - 1):
        h = BASE * (k - 1 - i) / k
        run = .26 * (i + 1) if m.detail else .65
        if face[0]:
            m.box(x + face[0] * run / 2, y, 0, run, w, h, PLINTH, bottom=False)
        else:
            m.box(x, y + face[1] * run / 2, 0, w, run, h, PLINTH, bottom=False)


def opening(m, w, s, lit=False, door=False):
    """Louvred vent over a round-headed louvred window."""
    n = 10 if m.detail else 5
    width, h = (1.25, 2.95) if door else (1.05, 2.45)
    z = BASE + (.02 if door else .5)
    w.arch(s, z - .06, width + .3, h + .2, TRIM, .04, n)
    w.arch(s, z, width, h, LAMP if lit else LOUVRE, .08, n)
    w.panel(s, 4.72, 1.15, .7, TRIM, .04)
    w.panel(s, 4.8, .95, .54, SLAT, .08)
    if m.detail:
        for i in range(8):
            w.panel(s, z + .16 + i * .23, width - .14, .06, SLAT, .11)
        for i in range(3):
            w.panel(s, 4.88 + i * .16, .95, .07, LOUVRE, .11)


def side_arm(m, half, front, wide=False):
    """An open portico facing -Y, from the body out to the front."""
    back = -CORE
    depth = back - front
    mid = (front + back) / 2
    m.box(0, mid, 0, 2 * half, depth, BASE, PLINTH, top=FLOOR, bottom=False)
    if m.detail:
        for x in (-half, half):
            for y in (front + .8, back - .5):
                m.box(x, y, 0, .4, 1.6 if y < mid else 1.0, .42, PLINTH, bottom=False)
        m.box(0, front, 0, 2 * half + .4, .4, .42, PLINTH, bottom=False)
    # The soffit closes the open bay from below.
    m.quad((-half, front, HEAD + .3), (-half, back, HEAD + .3), (half, back, HEAD + .3), (half, front, HEAD + .3), SHADE)
    m.quad((-half, front, CORNICE - .02), (half, front, CORNICE - .02), (half, back, CORNICE - .02),
           (-half, back, CORNICE - .02), DECK)
    e, f = half - .42, front + .42
    for s in (-1, 1):
        pier(m, s * e, f)
        column(m, s * e, f + .98)
        column(m, s * e, back - .5)
    fronts = [e - 1.05, 2.55] if wide else [e * .6, e * .2]
    for x in fronts:
        column(m, x, f)
        column(m, -x, f)
    gap = depth - 3.0
    for s in (-1, 1):
        steps(m, s * half, mid + .35, gap, (s, 0))
    if wide:
        steps(m, 0, front, 4.2, (0, -1))
    w = m.wall((-half, back), (half, back))
    opening(m, w, half, lit=True, door=True)
    for s in ((-4.6, -2.3, 2.3, 4.6) if wide else (-1.95, 1.95)):
        opening(m, w, half + s, lit=abs(s) == 2.3)
    h = half - .06
    beam_run(m, (-h, front + .06), (h, front + .06))
    beam_run(m, (h, front + .06), (h, back))
    beam_run(m, (-h, back), (-h, front + .06))
    rise = 3.0 if wide else 1.6
    pediment(m, half, front + .02, rise, .7)
    parapet(m, (h, front + 1.0), (h, back + (0 if wide else .3)))
    parapet(m, (-h, back + (0 if wide else .3)), (-h, front + 1.0))
    if m.detail:
        # One hanging lantern under the portico ceiling.
        m.beam((0, mid, HEAD + .3), (0, mid, 5.2), .02, IRON, 4)
        m.column(0, mid, 4.85, .13, .38, warm("f2dba6"), 6)


def street_arm(m):
    """The east arm on Hill Street: a closed chancel between open columns."""
    half, front, back = 3.4, -12.65, -CORE
    mid, depth = (front + back) / 2, back - front
    m.box(0, mid, 0, 2 * half, depth, BASE, PLINTH, top=FLOOR, bottom=False)
    if m.detail:
        m.box(0, mid - .1, 0, 2 * half + .4, depth + .2, .42, PLINTH, bottom=False)
    m.box(0, mid + .2, BASE, 3.5, depth - .4, HEAD - BASE + .3, WHITE, top=False, bottom=False)
    m.quad((-half, front, HEAD + .3), (-half, back, HEAD + .3), (half, back, HEAD + .3), (half, front, HEAD + .3), SHADE)
    m.quad((-half, front, CORNICE - .02), (half, front, CORNICE - .02), (half, back, CORNICE - .02),
           (-half, back, CORNICE - .02), DECK)
    e, f = half - .42, front + .42
    for s in (-1, 1):
        pier(m, s * e, f)
        column(m, s * (e - .92), f)
        column(m, s * e, f + 1.0)
        column(m, s * e, back - 1.6)
        pier(m, s * 1.5, f + .02, .62, .62)
        pier(m, s * e, back - .35, .7, .5)
    w = m.wall((-1.75, front + .4), (1.75, front + .4))
    opening(m, w, 1.75)
    for s in (-1, 1):
        a, b = (1.75, front + .4), (1.75, back)
        w = m.wall(a, b) if s > 0 else m.wall((-b[0], b[1]), (-a[0], a[1]))
        opening(m, w, w.length / 2)
    h = half - .06
    beam_run(m, (-h, front + .06), (h, front + .06))
    beam_run(m, (h, front + .06), (h, back))
    beam_run(m, (-h, back), (-h, front + .06))
    pediment(m, half, front + .02, 1.6, .7)
    parapet(m, (h, front + 1.0), (h, back + .3))
    parapet(m, (-h, back + .3), (-h, front + 1.0))


def body(m):
    """Square core with projecting corners between the arms."""
    c = CORE
    m.box(0, 0, 0, 2 * c + .5, 2 * c + .5, BASE, PLINTH, bottom=False)
    m.box(0, 0, BASE, 2 * c, 2 * c, CORNICE - BASE - .02, WHITE, top=DECK, bottom=False)
    # Corner bays, given as runs seen from outside in counterclockwise order.
    for a, b, eave in (((3.4, -c), (c, -c), 0), ((c, -c), (c, -3.3), 0), ((c, 3.3), (c, c), 1),
                       ((-c, c), (-c, 3.3), 1), ((-c, -3.3), (-c, -c), 0), ((-c, -c), (-3.4, -c), 0)):
        w = m.wall(a, b)
        opening(m, w, w.length / 2, lit=eave == 1)
        for s in (.42, w.length - .42):
            w.box(s, BASE, .66, .28, HEAD - BASE, TRIM, .1, top=False)
            if m.detail:
                w.box(s, HEAD - .24, .82, .42, .24, TRIM, .1, top=False)
                w.box(s, BASE, .8, .4, .26, TRIM, .1)
        out = c + .28
        k = out / c
        p = tuple(v * k if abs(v) == c else v for v in a)
        q = tuple(v * k if abs(v) == c else v for v in b)
        beam_run(m, p, q)
        parapet(m, p, q)


def roofs(m):
    """Red clay tiles behind the parapets, hipped toward the steeple."""
    z, top, e, y1, y0 = CORNICE + .1, 10.45, 6.0, 11.85, -6.2
    a, b, c, d = (-e, y0, z), (e, y0, z), (e, y1, z), (-e, y1, z)
    r, s = (0, -.2, top), (0, y1, top)
    m.tri(a, b, r, TILE)
    m.quad(b, c, s, r, TILE)
    m.quad(d, a, r, s, TILE)
    m.beam(r, s, .13, RIDGE, 6 if m.detail else 3)
    for p in (a, b):
        m.beam(r, p, .11, RIDGE, 5 if m.detail else 3)
    if m.detail:
        for i in range(1, 30):
            y = y0 + (y1 - y0) * i / 30
            t = min(1, (y - y0) / (-.2 - y0))
            for side in (-1, 1):
                m.beam((side * e, y, z + .02), (side * e * (1 - t), y, z + (top - z) * t + .02), .045, RIDGE, 3)
        for i in range(-9, 10):
            x = i * .6
            t = 1 - abs(x) / e
            m.beam((x, y0, z + .02), (x, y0 + (-.2 - y0) * t, z + (top - z) * t + .02), .045, RIDGE, 3)


def octagon(r):
    return [(r * cos(pi / 8 + tau * i / 8), TOWER + r * sin(pi / 8 + tau * i / 8)) for i in range(8)]


TOWER = -9.55


def steeple(m):
    """Square base, octagonal belfry with corner columns, spire, ball and cross."""
    m.box(0, TOWER, CORNICE - .1, 4.3, 4.3, 2.75, WHITE, bottom=False)
    m.box(0, TOWER, 10.05, 4.55, 4.55, .15, TRIM)
    m.box(0, TOWER, 10.2, 4.85, 4.85, .28, TRIM)
    body = octagon(1.62)
    m.prism(octagon(1.95), 10.48, 10.85, TRIM)
    m.prism(body, 10.85, 15.0, SPIRE, cap=False)
    for i, w in enumerate(m.walls(body)):
        mid = w.length / 2
        w.panel(mid, 11.4, .72, 2.95, TRIM, .03)
        w.panel(mid, 11.5, .56, 2.75, LOUVRE, .06)
        if m.detail:
            for j in range(12):
                w.panel(mid, 11.58 + j * .22, .56, .07, SLAT, .08)
    for x, y in octagon(1.72):
        n = 8 if m.detail else 5
        m.column(x, y, 10.85, .2, 3.9, SPIRE, n, upper=.17, cap=False)
        if m.detail:
            m.column(x, y, 10.85, .27, .16, TRIM, n)
            m.column(x, y, 14.6, .18, .2, TRIM, n, upper=.28)
    m.prism(octagon(1.95), 14.8, 15.45, SPIRE, bottom=True)
    m.prism(octagon(2.02), 15.45, 15.62, TRIM, roof=octagon(2.2), bottom=True)
    m.prism(octagon(2.2), 15.62, 15.8, TRIM)
    # Small gablets ring the foot of the spire.
    for w in m.walls(octagon(2.0)):
        s = w.length / 2
        p, q, r = w.pt(.08, 15.8), w.pt(w.length - .08, 15.8), w.pt(s, 16.35)
        k = w.pt(s, 16.35, -.75)
        m.tri(p, q, r, TRIM)
        m.tri(q, k, r, TRIM)
        m.tri(p, r, k, TRIM)
    m.prism(octagon(1.5), 15.8, 23.0, SPIRE, roof=octagon(.2), cap=TRIM)
    if m.detail:
        for z in (17.3, 18.7, 20.1, 21.5):
            r = 1.5 - 1.3 * (z - 15.8) / 7.2
            m.prism(octagon(r + .05), z, z + .07, SHADE)
    m.ellipsoid(0, TOWER, 23.25, .3, .3, .3, TRIM, 10 if m.detail else 6, 6 if m.detail else 4)
    m.box(0, TOWER, 23.5, .09, .09, 1.45, IRON)
    m.box(0, TOWER, 24.35, .85, .09, .09, IRON)
    if m.detail:
        for x, z in ((-.42, 24.33), (.42, 24.33), (0, 24.86)):
            m.box(x, TOWER, z, .17, .13, .13, IRON)


def canopy(m):
    """Later tiled carriage canopy in front of the main door."""
    y0, y1 = 12.4, 17.2
    for x in (-2.15, 2.15):
        for y in ((14.3, 16.7) if m.detail else (16.7,)):
            m.box(x, y, 0, .8, .8, .95, PLINTH, bottom=False)
            m.column(x, y, .95, .29, 3.25, WHITE, 12 if m.detail else 6, upper=.25, cap=False)
            m.box(x, y, 4.2, .74, .74, .2, TRIM)
    m.box(0, (y0 + y1) / 2, 4.4, 5.3, y1 - y0, .5, TIMBER)
    e = 3.05
    a, b, c, d = (-e, y0, 4.9), (e, y0, 4.9), (e, y1 + .4, 4.9), (-e, y1 + .4, 4.9)
    r, s = (0, y0, 5.9), (0, y1 - 1.3, 5.9)
    m.quad(b, c, s, r, TILE)
    m.quad(d, a, r, s, TILE)
    m.tri(c, d, s, TILE)
    m.quad(a, d, c, b, TIMBER)
    m.beam(r, s, .1, RIDGE, 5 if m.detail else 3)
    if m.detail:
        for x in (-e, e):
            m.box(x, (y0 + y1 + .4) / 2, 4.62, .06, y1 - y0 + .4, .3, TIMBER)
        m.box(0, y1 + .4, 4.62, 2 * e, .06, .3, TIMBER)


def build(m):
    body(m)
    roofs(m)
    street_arm(m)
    turned(m, 1, side_arm, 3.3, -13.6)
    turned(m, 3, side_arm, 3.3, -13.6)
    turned(m, 2, side_arm, 7.1, -12.52, True)
    canopy(m)
    steeple(m)
    m.light(0, 10, 4.9, 6, "ffcf92")
    m.light(-10.2, 0, 4.9, 4.5, "ffcf92")
    m.light(10.2, 0, 4.9, 4.5, "ffcf92")
