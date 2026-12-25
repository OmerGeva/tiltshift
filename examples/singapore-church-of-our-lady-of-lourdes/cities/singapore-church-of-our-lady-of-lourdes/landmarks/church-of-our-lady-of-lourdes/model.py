"""Church of Our Lady of Lourdes, 1888, at 50 Ophir Road, Singapore.

The origin is on the nave axis, 15 m behind the west gable wall. Ophir Road is
on the negative Y side. Plan extent follows one machine-inferred footprint.
Heights are estimates judged by eye. The angel over the porch, the date
numerals and the picture in the rose window are deliberately left out.
"""
from math import cos, pi, sin, sqrt, tau

from art import glass, metal, pavers, rectangle, standing_seam, warm

FRONT, REAR = -15.0, 14.6           # facade wall, back of the ambulatory
AISLE, NAVE = 8.1, 4.6              # half widths
EAVE, SILL, CORNICE, RIDGE = 8.4, 9.3, 13.0, 17.3
PORCH = -20.2
SX, SY, SW = 1.5, 21.0, 4.9         # sacristy centre, back wall, half width


def apse(r):
    """Front corners, then three sides of an octagon around the sanctuary."""
    k = r * (sqrt(2) - 1)
    return [(-r, FRONT), (r, FRONT), (r, 6.5 + k), (k, 6.5 + r), (-k, 6.5 + r), (-r, 6.5 + k)]


PLACE = dict(
    name="Church of Our Lady of Lourdes",
    at=[103.856052, 1.303211],
    angle=-44.2,
    group="attraction",
    view=[0, -1, 12, 19.75, 60, 12],
    detail=60,
    replace=[[[-9, -15.9], [-3.9, -15.9], [-3.9, -21], [3.9, -21], [3.9, -15.9], [9, -15.9],
              [9, 10.2], [6.4, 14], [6.4, 21], [-3.4, 21], [-3.6, 15.2], [-9, 10.2]]],
    lot=dict(ground=[[-10, -17], [-5, -17], [-5, -22], [5, -22], [5, -17], [10, -17],
                     [10, 11], [7.5, 15], [7.5, 22], [-4.5, 22], [-4.5, 15.8], [-10, 11]],
             surface="plaza"),
)

WHITE = "f2f0ea"
TRIM = "fbfaf5"
SHADE = "d9d7d0"
DEEP = "bdbcb7"
BASE = "b9bab7"
SPIRE = "f1f0ec"
ROOF = standing_seam("bf6e5b")
RIDGE_TILE = "a95c4b"
PANE = glass("33413f")
LAMP = warm("33413f")
LOUVRE = "5b5f5f"
DOOR = "8d989d"
IRON = metal("50555a")


def pointed(x, z, width, h, n):
    """An equilateral pointed arch, counterclockwise from its lower left."""
    r = width / 2
    spring = z + h - r * sqrt(3)
    right = [(x - r + width * cos(pi / 3 * i / n), spring + width * sin(pi / 3 * i / n)) for i in range(n + 1)]
    left = [(2 * x - a, b) for a, b in right[-2::-1]]
    return [(x - r, z), (x + r, z)] + right + left


def lancet(m, w, s, z, width, h, tint, out=.05, n=None):
    p = [w.pt(a, b, out) for a, b in pointed(s, z, width, h, n or (4 if m.detail else 2))]
    for a, b in zip(p[1:], p[2:]):
        m.tri(p[0], a, b, tint)


def window(m, w, s, z, width, h, lit=False):
    if m.detail:
        lancet(m, w, s, z - .12, width + .36, h + .36, TRIM, .06)
    lancet(m, w, s, z, width, h, LAMP if lit else PANE, .1)
    if m.detail:
        w.panel(s, z, .07, h - .15, TRIM, .13)
        for i in range(1, 4):
            w.panel(s, z + h * .19 * i, width, .05, TRIM, .13)
        w.box(s, z - .3, width + .5, .34, .16, TRIM)


def pinnacle(m, x, y, z, width, h, turn=0):
    """A plinth with a slender pyramid and a small crown of leaves."""
    cap = .22 * h
    m.box(x, y, z, width, width, cap, WHITE, turn, top=False, bottom=False)
    if m.detail:
        m.box(x, y, z, width + .2, width + .2, .14, TRIM, turn)
        m.box(x, y, z + cap, width + .1, width + .1, .1, TRIM, turn)
        for i in range(4):
            a = turn + i * pi / 2
            c, s = cos(a), sin(a)
            def at(u, v, q):
                return (x + v * c - u * s, y + v * s + u * c, q)
            r = width / 2
            m.tri(at(-r * .8, r + .06, z + cap), at(r * .8, r + .06, z + cap), at(0, r + .06, z + cap + width * .9), TRIM)
    m.column(x, y, z + cap, width * .66, h - cap, WHITE, 4, .05, False, turn + pi / 4)
    if m.detail:
        m.box(x, y, z + h - .3, .5, .12, .1, TRIM, turn)
        m.box(x, y, z + h - .3, .12, .5, .1, TRIM, turn)
        m.column(x, y, z + h - .2, .1, .34, TRIM, 4, .02)


def buttress(m, w, s, top, depth=.9, width=.68, rise=2.7):
    """Two diminishing stages against a wall, with a pinnacle above."""
    low = top * .5
    w.box(s, 0, width, depth, low, WHITE, depth / 2)
    a, b = width / 2, depth * .62
    m.quad(w.pt(s - a, low, depth), w.pt(s + a, low, depth), w.pt(s + a, low + .55, b), w.pt(s - a, low + .55, b), TRIM)
    w.box(s, low, width, b, top - low, WHITE, b / 2)
    if m.detail:
        w.box(s, low - .16, width + .2, depth + .1, .16, TRIM, depth / 2)
        w.box(s, 0, width + .14, depth + .1, .4, BASE, depth / 2)
    w.box(s, top, width + .16, b + .16, .2, TRIM, b / 2)
    x, y = w.xy(s, b / 2)
    pinnacle(m, x, y, top + .2, .52, rise, w.angle)


def corbels(m, w, z, a, b):
    """The little arcade below an eave."""
    if m.detail:
        n = max(1, round((b - a) / .55))
        for i in range(n):
            s = a + (b - a) * (i + .5) / n
            lancet(m, w, s, z, .34, .5, DEEP, .03, 1)
    w.box((a + b) / 2, z + .56, b - a, .3, .2, TRIM, .05)


def aisles(m):
    outer, inner = apse(AISLE), apse(NAVE)
    walls = m.walls(outer)
    y0, y1 = FRONT, outer[2][1]
    bay = (y1 - y0 - .5) / 7
    for k in range(1, 6):
        (a, b), (c, d) = (outer[k], outer[(k + 1) % 6]), (inner[k], inner[(k + 1) % 6])
        w = walls[k]
        m.quad((*a, 0), (*b, 0), (*b, EAVE), (*a, EAVE), WHITE)
        m.quad((*a, EAVE + .1), (*b, EAVE + .1), (*d, SILL), (*c, SILL), ROOF)
        w.box(w.length / 2, EAVE - .02, w.length, .5, .16, TRIM, .05)
        w.box(w.length / 2, 0, w.length, .16, .4, BASE)
        corbels(m, w, EAVE - .85, 0, w.length)
        if k in (1, 5):
            for i in range(7):
                s = .5 + bay * (i + .5)
                s = s if k == 1 else w.length - s
                window(m, w, s, 2.5, 1.25, 4.1, lit=(i * 3 + k) % 7 in (1, 4))
            for i in range(1, 8):
                s = .5 + bay * i - (.35 if i == 7 else 0)
                buttress(m, w, s if k == 1 else w.length - s, EAVE)
        elif k != 3:
            if k == 4:                  # the sacristy covers the east one
                window(m, w, w.length / 2, 2.5, 1.25, 4.1)
            buttress(m, w, w.length - .4 if k == 2 else .4, EAVE)


def clerestory(m):
    ring = apse(NAVE)
    walls = m.walls(ring)
    span = ring[2][1] - FRONT
    bay = (span - .6) / 7
    for k in range(1, 6):
        w = walls[k]
        a, b = ring[k], ring[(k + 1) % 6]
        m.quad((*a, SILL - .1), (*b, SILL - .1), (*b, CORNICE), (*a, CORNICE), WHITE)
        w.box(w.length / 2, SILL, w.length, .24, .16, TRIM)
        if k in (1, 5):
            for i in range(7):
                s = .6 + bay * (i + .5)
                s = s if k == 1 else w.length - s
                window(m, w, s, SILL + .45, 1.3, 2.85, lit=(i * 5 + k) % 7 in (0, 2, 5))
                if m.detail and i:
                    t = .6 + bay * i
                    w.box(t if k == 1 else w.length - t, SILL, .42, .3, 3.5, TRIM)
        else:
            window(m, w, w.length / 2, SILL + .45, 1.45, 2.85, lit=k == 3)
    eave = apse(NAVE + .55)
    eave[0], eave[1] = (-NAVE - .55, FRONT + .4), (NAVE + .55, FRONT + .4)
    m.prism(eave, CORNICE - .12, CORNICE + .16, TRIM, bottom=True)
    r = apse(NAVE + .3)
    z, y, end = CORNICE + .17, FRONT + .3, 6.5
    a, b, c, d, e, f = [(p[0], y if i < 2 else p[1], z) for i, p in enumerate(r)]
    top, tip = (0, y, RIDGE), (0, end, RIDGE)
    m.quad(b, c, tip, top, ROOF)
    m.quad(f, a, top, tip, ROOF)
    for p, q in ((c, d), (d, e), (e, f)):
        m.tri(p, q, tip, ROOF)
        m.beam((p[0], p[1], p[2] + .02), tip, .09, RIDGE_TILE, 4)
    m.beam(f, tip, .09, RIDGE_TILE, 4)
    m.beam(top, tip, .12, RIDGE_TILE, 4)
    # Turned metal finial over the sanctuary.
    m.column(0, end, RIDGE, .3, .5, IRON, 6, .12, False)
    m.beam((0, end, RIDGE + .3), (0, end, RIDGE + 3.3), .07, IRON, 4, .025)
    for h, q in ((.8, .28), (1.4, .22), (1.95, .16)) if m.detail else ((.9, .26),):
        m.ellipsoid(0, end, RIDGE + h, q, q, .13, IRON, 6, 4)


def raking(m, y, half, base, apex, width, tint=TRIM, teeth=0):
    """Coping along a gable, and the cusped band just beneath it."""
    for side in (-1, 1):
        a, b = (side * half, base), (0, apex)
        n = (half ** 2 + (apex - base) ** 2) ** .5
        m.beam((a[0], y, a[1]), (0, y, apex), width, tint, 4)
        ux, uz = -side * half / n, (apex - base) / n
        px, pz = -side * uz, -half / n
        for i in range(teeth if m.detail else 0):
            t = n * (i + .5) / teeth
            q = n / teeth * .36
            cx, cz = a[0] + ux * t + px * .22, base + uz * t + pz * .22
            tri = [(cx - ux * q, cz - uz * q), (cx + ux * q, cz + uz * q), (cx + px * .36, cz + pz * .36)]
            if side > 0:
                tri = tri[::-1]
            m.tri(*[(u, y - .05, v) for u, v in tri], DEEP)


def rose(m, w, s, z, r):
    n = 24 if m.detail else 12
    def disc(cx, cz, rx, rz, a, tint, out, k):
        def at(t):
            u, v = rx * cos(t), rz * sin(t)
            return w.pt(cx + u * cos(a) - v * sin(a), cz + u * sin(a) + v * cos(a), out)
        for i in range(k):
            m.tri(w.pt(cx, cz, out), at(tau * i / k), at(tau * (i + 1) / k), tint)
    disc(s, z, r + .2, r + .2, 0, TRIM, .06, n)
    if m.detail:
        for i in range(8):
            a = tau * (i + .5) / 8
            disc(s + r * .63 * cos(a), z + r * .63 * sin(a), r * .33, r * .215, a, LAMP, .1, 10)
        disc(s, z, r * .22, r * .22, 0, LAMP, .1, 8)
    else:
        disc(s, z, r * .92, r * .92, 0, LAMP, .1, n)
        for i in range(4):
            a = pi * i / 4
            c, d = cos(a), sin(a)
            p = [(-r, -.05), (r, -.05), (r, .05), (-r, .05)]
            m.quad(*[w.pt(s + u * c - v * d, z + u * d + v * c, .13) for u, v in p], TRIM)


def facade(m):
    y, apex = FRONT, RIDGE + .45
    w = m.wall((-AISLE, y), (AISLE, y))
    c = AISLE
    # Nave gable and the two sloping aisle fronts, with their backs above the roofs.
    m.quad((-NAVE, y, 0), (NAVE, y, 0), (NAVE, y, CORNICE), (-NAVE, y, CORNICE), WHITE)
    m.tri((-NAVE, y, CORNICE), (NAVE, y, CORNICE), (0, y, apex), WHITE)
    b = y + .5
    m.tri((NAVE, b, CORNICE), (-NAVE, b, CORNICE), (0, b, apex), WHITE)
    for side in (-1, 1):
        p = [(side * NAVE, CORNICE), (0, apex)][::side]
        m.quad((p[0][0], y, p[0][1]), (p[0][0], b, p[0][1]), (p[1][0], b, p[1][1]), (p[1][0], y, p[1][1]), TRIM)
        lo, hi = 9.0, 9.9
        q = [(side * NAVE, hi), (side * AISLE, lo)][::side]
        (u, zu), (v, zv) = q
        m.quad((u, y, 0), (v, y, 0), (v, y, zv), (u, y, zu), WHITE)
        m.quad((v, b, EAVE), (u, b, EAVE), (u, b, zu), (v, b, zv), WHITE)
        m.quad((u, y, zu), (v, y, zv), (v, b, zv), (u, b, zu), TRIM)
        e = side * AISLE
        p = [(e, y, EAVE), (e, b, EAVE), (e, b, lo), (e, y, lo)]
        m.quad(*(p if side > 0 else p[::-1]), WHITE)
        m.beam((side * NAVE, y - .05, hi), (e, y - .05, lo), .1, TRIM, 4)
        if m.detail:
            for i in range(7):
                t = (i + .5) / 7
                lancet(m, w, c + side * (NAVE + .5 + (AISLE - NAVE - .9) * t), hi - .75 - (hi - lo) * t, .32, .46, DEEP, .03, 1)
        # Aisle portal under a steep gablet.
        s = c + side * 6.25
        portal(m, w, s, 1.75, 4.5)
        x = side * 6.25
        g = [(x - 1.35, 4.0), (x + 1.35, 4.0), (x, 7.6)]
        for a, d in ((0, 2), (1, 2)):
            m.beam((g[a][0], y - .14, g[a][1]), (g[d][0], y - .14, g[d][1]), .13, TRIM, 4)
        if m.detail:
            for d in (-1.35, 1.35):
                w.box(s + d, 3.75, .3, .34, .3, TRIM)
            roundel(m, w, s, 6.05, .34)
        # Corner piers carry a pair of pinnacles, the gable piers a tall single one.
        buttress(m, w, c + side * 7.75, 9.0, .9, .7, 3.1)
        w.box(c + side * 4.75, 0, .95, .8, CORNICE + .2, WHITE, .2)
        w.box(c + side * 4.75, CORNICE + .2, 1.2, 1.05, .22, TRIM, .2)
        w.box(c + side * 4.75, 8.0, 1.15, .95, .2, TRIM, .2)
        pinnacle(m, side * 4.75, y - .2, CORNICE + .42, .75, 3.5)
        side_wall = m.wall((e, FRONT), (e, FRONT + 5)) if side > 0 else m.wall((e, FRONT + 5), (e, FRONT))
        buttress(m, side_wall, .35 if side > 0 else 4.65, 9.0, .9, .7, 3.1)
    raking(m, y - .06, NAVE + .1, CORNICE, apex, .13, teeth=18)
    w.box(c, 8.2, 2 * NAVE, .2, .18, TRIM)
    rose(m, w, c, 10.05, 1.5)
    # Blind tracery fills the gable above the rose.
    lancet(m, w, c, 12.0, 4.3, 4.35, TRIM, .05, 6 if m.detail else 3)
    lancet(m, w, c, 12.1, 4.0, 4.1, SHADE, .08, 6 if m.detail else 3)
    for i in range(4):
        s = c - 1.35 + .9 * i
        lancet(m, w, s, 12.25, .68, 1.9, WHITE, .12, 2)
        if m.detail:
            lancet(m, w, s, 12.32, .5, .45, SHADE, .15, 2)
            w.panel(s, 12.85, .78, .08, TRIM, .15)
    if m.detail:
        for d in (-.9, .9):
            roundel(m, w, c + d, 14.45, .3)
        roundel(m, w, c, 15.2, .3)
        w.box(c, 0, 2 * AISLE, .2, .4, BASE)
    # Ringed stone cross on the gable.
    m.box(0, y + .2, apex - .1, .24, .22, 1.75, TRIM)
    m.box(0, y + .2, apex + .95, 1.1, .22, .24, TRIM)
    if m.detail:
        ring = [(.38 * cos(tau * i / 10), y + .2, apex + 1.07 + .38 * sin(tau * i / 10)) for i in range(10)]
        m.rail(ring, .06, TRIM, 4, True)


def roundel(m, w, s, z, r):
    for q, tint, out in ((r, TRIM, .1), (r * .72, SHADE, .13)):
        for i in range(8):
            a, b = tau * i / 8, tau * (i + 1) / 8
            m.tri(w.pt(s, z, out), w.pt(s + q * cos(a), z + q * sin(a), out), w.pt(s + q * cos(b), z + q * sin(b), out), tint)


def portal(m, w, s, width, h):
    n = 5 if m.detail else 3
    lancet(m, w, s, 0, width + .6, h + .45, TRIM, .05, n)
    lancet(m, w, s, 0, width + .28, h + .2, SHADE, .08, n)
    lancet(m, w, s, .15, width, h - .15, LAMP, .11, n)
    w.panel(s, .15, width, 2.8, DOOR, .14)
    if m.detail:
        w.panel(s, .15, .07, 2.8, SHADE, .17)
        w.panel(s, 2.95, width, .12, TRIM, .17)
        for i in range(1, 4):
            a = pi * i / 4
            m.beam(w.pt(s, 3.1, .16), w.pt(s + .7 * cos(a), 3.1 + .75 * sin(a), .16), .03, TRIM, 4)


def porch(m):
    """The projecting porch added in 1902, open on three sides."""
    y, back, half, eave, apex = PORCH, FRONT, 2.75, 5.3, 8.7
    n = 7 if m.detail else 3
    slope = (apex - eave) / half
    arc = pointed(0, 0, 3.5, 5.7, n)[2:]
    def top(x):
        return apex - slope * abs(x)
    # Front wall, split around the tall pointed opening.
    for a, b in ((-half, -1.75), (1.75, half)):
        m.quad((a, y, 0), (b, y, 0), (b, y, top(b)), (a, y, top(a)), WHITE)
    for (a, za), (b, zb) in zip(arc, arc[1:]):
        m.quad((b, y, zb), (a, y, za), (a, y, top(a)), (b, y, top(b)), WHITE)
        m.quad((a, y, za), (b, y, zb), (b, y + .7, zb), (a, y + .7, za), SHADE)
    for side in (-1, 1):
        e = side * 1.75
        p = [(e, y, 0), (e, y + .7, 0), (e, y + .7, arc[0][1]), (e, y, arc[0][1])]
        m.quad(*(p if side < 0 else p[::-1]), SHADE)
    if m.detail:
        for r, o in ((.14, .05), (.42, .03)):
            path = [(x * (1 + r / 1.75), y - o, z + r * (z > arc[0][1] + .01)) for x, z in arc]
            path = [(path[0][0], y - o, 0)] + path + [(path[-1][0], y - o, 0)]
            m.rail(path, .07, TRIM, 4)
    raking(m, y - .04, half + .1, eave, apex, .13, teeth=11)
    front = m.wall((-half, y), (half, y))
    if m.detail:
        roundel(m, front, half, 7.0, .42)
    # Low gabled roof behind, then the stepped side parapets.
    ridge = 8.0
    m.quad((0, y, apex), (-half, y, eave), (-half, y + .45, eave), (0, y + .45, apex), TRIM)
    m.quad((half, y, eave), (0, y, apex), (0, y + .45, apex), (half, y + .45, eave), TRIM)
    m.tri((half, y + .45, eave), (-half, y + .45, eave), (0, y + .45, apex), WHITE)
    m.quad((half, y + .4, eave), (half, back, eave), (0, back, ridge), (0, y + .4, ridge), TRIM)
    m.quad((-half, back, eave), (-half, y + .4, eave), (0, y + .4, ridge), (0, back, ridge), TRIM)
    m.quad((-half, y + .7, 5.2), (-half, back, 5.2), (half, back, 5.2), (half, y + .7, 5.2), SHADE)
    for side in (-1, 1):
        x = side * half
        a, b = (x, y), (x, back)
        w = m.wall(a, b) if side > 0 else m.wall(b, a)
        length = back - y
        # Two pointed openings per side.
        cuts = [(1.95, 1.2), (3.55, 1.2)]
        if side < 0:
            cuts = [(length - s, q) for s, q in cuts[::-1]]
        at = 0
        for s, q in cuts:
            m.quad(w.pt(at, 0), w.pt(s - q / 2, 0), w.pt(s - q / 2, eave), w.pt(at, eave), WHITE)
            path = pointed(s, 0, q, 3.7, 3 if m.detail else 1)[2:]
            for (u, zu), (v, zv) in zip(path, path[1:]):
                m.quad(w.pt(v, zv), w.pt(u, zu), w.pt(u, eave), w.pt(v, eave), WHITE)
            at = s + q / 2
        m.quad(w.pt(at, 0), w.pt(length, 0), w.pt(length, eave), w.pt(at, eave), WHITE)
        w.box(length / 2, eave - .5, length, .25, .16, TRIM)
        # Tall narrow merlons with pointed heads.
        k = 7 if m.detail else 4
        for i in range(k):
            s = 1.25 + (length - 1.7) * (i + .5) / k
            q = (length - 1.7) / k * .66
            w.box(s, eave - .35, q, .26, 1.5, TRIM)
            if m.detail:
                r = q / 2
                m.tri(w.pt(s - r, eave + 1.15, .13), w.pt(s + r, eave + 1.15, .13), w.pt(s, eave + 1.5, 0), TRIM)
                m.tri(w.pt(s + r, eave + 1.15, -.13), w.pt(s - r, eave + 1.15, -.13), w.pt(s, eave + 1.5, 0), TRIM)
        # Clustered front pier with two pinnacles.
        px = side * 3.15
        m.box(px, y + .35, 0, 1.15, 1.35, 6.7, WHITE)
        m.box(px, y + .35, 6.7, 1.4, 1.6, .24, TRIM)
        m.box(px, y - .1, 0, 1.3, 1.0, 2.5, WHITE)
        if m.detail:
            m.box(px, y - .1, 2.5, 1.45, 1.1, .16, TRIM)
            m.box(px, y + .35, 5.5, 1.3, 1.5, .16, TRIM)
            m.box(px, y - .1, 0, 1.4, 1.1, .4, BASE)
        for dy in (-.05, .75):
            pinnacle(m, px, y + dy, 6.94, .56, 3.5)
    # Empty pedestal: the sculpture itself is not reproduced.
    m.column(0, y + .2, apex - .15, .13, .7, TRIM, 6, .3)
    m.box(0, (y + back) / 2, 0, 5.4, back - y, .12, pavers("cfcac0"))
    w = m.wall((-AISLE, FRONT), (AISLE, FRONT))
    portal(m, w, AISLE, 2.3, 4.9)
    m.light(0, -17.6, 4.4, 4.5, "ffca8c")


def tower(m):
    y, r = -12.2, 2.1
    top = 21.6
    m.box(0, y, 13.4, 2 * r + .16, 2 * r + .16, 4.6, WHITE, top=False, bottom=False)
    m.box(0, y, 18.0, 2 * r + .34, 2 * r + .34, .2, TRIM)
    m.box(0, y, 18.2, 2 * r, 2 * r, top - 18.2, SPIRE, top=False, bottom=False)
    for w in m.walls(rectangle(0, y, 2 * r, 2 * r)):
        for i in (-1, 0, 1):
            s = r + i * 1.2
            lancet(m, w, s, 18.5, .58, 2.3, LOUVRE, .05)
            if m.detail:
                for j in range(6):
                    w.panel(s, 18.6 + j * .24, .54, .09, TRIM, .08)
                w.panel(s, 20.05, .05, .6, TRIM, .08)
    m.box(0, y, top, 2 * r + .3, 2 * r + .3, .16, TRIM)
    m.box(0, y, top + .16, 2 * r + .66, 2 * r + .66, .24, TRIM)
    m.box(0, y, top + .4, 2 * r + .2, 2 * r + .2, .5, SPIRE)
    for a in (-1, 1):
        for b in (-1, 1):
            x, q = a * (r - .1), y + b * (r - .1)
            m.box(x, q, top + .9, .46, .46, .34, TRIM, top=False)
            m.column(x, q, top + 1.24, .33, .3, TRIM, 4, 0, phase=pi / 4)
    base, tip = top + .9, 29.0
    m.column(0, y, base, 1.62, .35, SPIRE, 8, 1.42, False, pi / 8)
    m.column(0, y, base + .35, 1.42, tip - base - .35, SPIRE, 8, .1, False, pi / 8)
    if m.detail:
        for i in range(8):
            a = tau * i / 8 + pi / 8
            m.beam((1.42 * cos(a), y + 1.42 * sin(a), base + .35), (.1 * cos(a), y + .1 * sin(a), tip), .035, DEEP, 3)
        m.ellipsoid(0, y, tip + .05, .18, .18, .16, IRON, 6, 4)
    m.beam((0, y, tip - .1), (0, y, 31.6), .06, IRON, 4)
    m.beam((-.75, y, 30.75), (.75, y, 30.75), .055, IRON, 4)
    if m.detail:
        d = .3
        m.rail([(-d, y, 30.75), (0, y, 30.75 - d), (d, y, 30.75), (0, y, 30.75 + d)], .03, IRON, 4, True)


def sacristy(m):
    a, b, y0, y1, h = SX - SW, SX + SW, REAR - .2, SY, 5.0
    # The offset wing meets the slanting apse wall further forward on its east side.
    ring = [(b, 11.4), (b, y1), (a, y1), (a, y0)]
    for i, w in enumerate(m.walls(ring)[:3]):
        p, q = ring[i], ring[i + 1]
        m.quad((*p, 0), (*q, 0), (*q, h), (*p, h), WHITE)
        w.box(w.length / 2, h - .05, w.length, .4, .18, TRIM)
        w.box(w.length / 2, 0, w.length, .16, .4, BASE)
        for s in (.28, .72) if i == 1 else (.5,):
            s *= w.length
            window(m, w, s, 1.0, 1.0, 2.1, lit=i == 1 and s > w.length / 2)
            if m.detail:
                roundel(m, w, s, 4.05, .45)
    e = .3
    s, n, z, t = y0, y1 + e, h + .13, 6.7
    k = 2.0
    m.quad((a - e, n, z), (a + k, s, t), (b - k, 13.4, t), (b + e, n, z), ROOF)
    m.tri((b + e, 11.1, z), (b + e, n, z), (b - k, 13.4, t), ROOF)
    m.tri((a - e, n, z), (a - e, s, z), (a + k, s, t), ROOF)
    for x in (a, b):
        m.box(x, y1, 0, .85, .85, 5.4, WHITE)
        m.box(x, y1, 5.4, 1.05, 1.05, .2, TRIM)
        pinnacle(m, x, y1, 5.6, .66, 3.0)


def build(m):
    aisles(m)
    clerestory(m)
    facade(m)
    porch(m)
    tower(m)
    sacristy(m)
