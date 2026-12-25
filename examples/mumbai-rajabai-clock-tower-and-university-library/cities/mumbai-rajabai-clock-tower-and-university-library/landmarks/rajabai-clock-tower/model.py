"""University Library and Rajabai Clock Tower, Fort campus, Mumbai, 1869-78.

The origin is the middle of the tower. The front is on the negative Y side and
faces west to the Oval Maidan. Positive X runs south along the library.
Stage heights are the published 68, 118 and 94 feet.
"""
from math import atan2, cos, hypot, pi, sin, sqrt, tau

from art import (ashlar, circle, clay, glass, metal, rectangle, warm, washed)

HALL = 23.1                     # half the length of the library
FRONT, WEST, EAST = 6.4, 10.4, 20.4   # loggia face, then the two hall walls
APSE = [(5, EAST), (5, 23.0), (2.3, 26.6), (-2.3, 26.6), (-5, 23.0), (-5, EAST)]
TURRET = (22.3, 7.7)

PLACE = dict(
    name="Rajabai Clock Tower and University Library",
    at=[72.83009, 18.92973],
    angle=-88.8,
    group="attraction",
    view=[2, 7, 30, 18.15, 60, 58],
    detail=60,
    # The mask runs 5 m past the free tower to the south and west, the position uncertainty.
    replace=[[[-6.5, -11.5], [11.5, -11.5], [11.5, 5.9], [24.5, 5.9], [24.5, 21], [5.4, 21], [5.4, 23.2],
              [2.5, 27], [-2.5, 27], [-5.4, 23.2], [-5.4, 21], [-24.5, 21], [-24.5, 5.9], [-6.5, 5.9]]],
    lot=dict(ground=[[-7.6, -12.6], [12.6, -12.6], [12.6, 4.6], [25.6, 4.6], [25.6, 22.2], [6.4, 22.2], [6.4, 23.8],
                     [3, 28.1], [-3, 28.1], [-6.4, 23.8], [-6.4, 22.2], [-25.6, 22.2], [-25.6, 4.6], [-7.6, 4.6]],
             surface="plaza"),
)

BUFF = ashlar("bd9460")
RUBBLE = ashlar("ad8658")
CREAM = ashlar("dccfb6")
TRIM = "d9ccb2"
SHADE = "8d7455"
WEATHER = ashlar("b3a78f")
TILE = clay("a2553f")
DECK = "9a8b76"
VOID = "2f2a28"
LOUVRE = metal("4d3630")
PANE = glass("3d4a52")
LAMP = warm("4a4d4c")
DIAL = washed("f6efdc")
IRON = metal("2b2d31")


def ledge(w, s, z, width, depth, h, tint, out=0.):
    """A block fixed to a wall: front, two ends and top only."""
    m, a, b, f, k = w.model, s - width / 2, s + width / 2, out + depth / 2, min(0, out - depth / 2)
    p = [w.pt(a, z, k), w.pt(a, z, f), w.pt(b, z, f), w.pt(b, z, k)]
    q = [(x, y, z + h) for x, y, _ in p]
    for i in range(3):
        m.quad(p[i], p[i + 1], q[i + 1], q[i], tint)
    m.quad(q[0], q[1], q[2], q[3], tint)


def rise(width):
    return .806 * width


def curve(s, spring, width, n):
    """A pointed arch from its right springing to its left one, 2n steps."""
    r = .9 * width
    c, top = width / 2 - r, sqrt(r * r - (r - width / 2) ** 2)

    right = []
    limit = atan2(top, -c)
    for i in range(n + 1):
        a = limit * i / n
        right.append((c + r * cos(a), spring + r * sin(a)))
    return [(s + u, z) for u, z in right] + [(s - u, z) for u, z in right[-2::-1]]


def lancet(m, w, s, z, width, h, tint, out, n=None):
    n = n or (3 if m.detail else 1)
    spring = z + h - rise(width)
    w.panel(s, z, width, spring - z, tint, out)
    arc = curve(s, spring, width, n)
    for a, b in zip(arc[:-1], arc[1:]):
        m.tri(w.pt(s, spring, out), w.pt(*a, out), w.pt(*b, out), tint)


def hood(m, w, s, z, width, h, t, tint, out, n=3):
    """The dressed stone band round an opening."""
    spring = z + h - rise(width)
    for d in (-1, 1):
        w.panel(s + d * (width + t) / 2, z, t, spring - z, tint, out)
    inner, outer = curve(s, spring, width, n), curve(s, spring, width + 2 * t, n)
    for a, b, c, d in zip(inner, outer, outer[1:], inner[1:]):
        m.quad(w.pt(*a, out), w.pt(*b, out), w.pt(*c, out), w.pt(*d, out), tint)


def disc(m, w, s, z, r, tint, out, n=8):
    for i in range(n):
        a, b = tau * i / n, tau * (i + 1) / n
        m.tri(w.pt(s, z, out), w.pt(s + r * cos(a), z + r * sin(a), out),
              w.pt(s + r * cos(b), z + r * sin(b), out), tint)


def light(m, w, s, z, width, h, fill, t=.22, twin=True):
    """A traceried window. The far version keeps the frame and the pane."""
    if m.detail:
        hood(m, w, s, z, width, h, t, TRIM, .1)
        lancet(m, w, s, z, width, h, fill, .05)
        if twin:
            top = z + h - rise(width)
            w.panel(s, z, .15, top - z + .1, TRIM, .09)
            # Two small heads and a round light over them.
            for d in (-1, 1):
                a, b = s + d * .07, s + d * width / 2
                k = [w.pt(a, top - .3, .08), w.pt(b, top - .3, .08), w.pt((a + b) / 2, top + .32, .08)]
                q = [w.pt(a, top + .35, .08), w.pt(b, top + .35, .08)]
                if d < 0:
                    k[0], k[1] = k[1], k[0]
                    q = q[::-1]
                m.tri(k[0], k[2], q[0], TRIM)
                m.tri(k[1], q[1], k[2], TRIM)
            disc(m, w, s, top + .3 * width, .17 * width, TRIM, .1, 6)
            disc(m, w, s, top + .3 * width, .1 * width, "7c4a42", .12, 6)
        w.panel(s, z - .22, width + 2 * t + .2, .22, CREAM, .16)
    else:
        lancet(m, w, s, z - .15, width + 2 * t, h + .3, TRIM, .05)
        lancet(m, w, s, z, width, h, fill, .1)


def pierced(m, w, s0, s1, z0, z1, holes, tint, deep=.6, n=None):
    """A wall face with real pointed openings: (centre, sill, width, height)."""
    n = n or (4 if m.detail else 1)
    at = s0
    for s, z, width, h in holes:
        a, b, spring = s - width / 2, s + width / 2, z + h - rise(width)
        m.quad(w.pt(at, z0), w.pt(a, z0), w.pt(a, z1), w.pt(at, z1), tint)
        if z > z0:
            m.quad(w.pt(a, z0), w.pt(b, z0), w.pt(b, z), w.pt(a, z), tint)
        arc = curve(s, spring, width, n)
        for p, q in zip(arc, arc[1:]):
            m.quad(w.pt(*q), w.pt(*p), w.pt(p[0], z1), w.pt(q[0], z1), tint)
            m.quad(w.pt(*p), w.pt(*q), w.pt(*q, -deep), w.pt(*p, -deep), SHADE)
        m.quad(w.pt(a, z), w.pt(a, z, -deep), w.pt(a, spring, -deep), w.pt(a, spring), SHADE)
        m.quad(w.pt(b, z, -deep), w.pt(b, z), w.pt(b, spring), w.pt(b, spring, -deep), SHADE)
        at = b
    m.quad(w.pt(at, z0), w.pt(s1, z0), w.pt(s1, z1), w.pt(at, z1), tint)


def balustrade(m, w, a, b, z, h, out=0., step=.8):
    """A pierced stone parapet: solid cap and base with dark gaps between."""
    s, length = (a + b) / 2, b - a
    m.box(*w.xy(s, out), z, length, .3, h, CREAM, w.angle, bottom=False)
    if m.detail:
        n = max(1, round(length / step))
        for i in range(n):
            w.panel(a + (i + .5) * length / n, z + .22 * h, .5 * length / n, .5 * h, "6b5a47", out + .17)


def pinnacle(m, x, y, z, r, h, tint=CREAM, n=4):
    """A square or octagonal shaft under a tall stone point."""
    k = pi / 4 if n == 4 else pi / 8
    m.column(x, y, z, r, h * .42, tint, n, phase=k)
    m.column(x, y, z + h * .42, r * 1.25, h * .5, WEATHER, n, upper=.05, cap=False, phase=k)
    if m.detail:
        m.column(x, y, z + h * .9, .13, h * .1, WEATHER, 4, phase=k)
    else:
        m.column(x, y, z + h * .92, .09, h * .08, WEATHER, 3)


# ---------------------------------------------------------------- the tower

G1, G2, TOP = 20.73, 56.69, 85.34      # 68 ft, then 118 ft, then 94 ft
BODY = 5.15                            # wall plane of the square shaft
CORNER = 4.18                          # centres of the octagonal corner shafts


def octagon(x, y, r):
    return circle(x, y, r, 8, pi / 8)


def porch(m):
    """The carriage porch, open to the north, west and south."""
    half = 5.75
    ring = rectangle(0, 0, 2 * half, 2 * half)
    walls = m.walls(ring)
    for i, w in enumerate(walls):
        if i == 2:
            m.quad(w.pt(0, 0), w.pt(2 * half, 0), w.pt(2 * half, G1 - 1), w.pt(0, G1 - 1), BUFF)
            continue
        pierced(m, w, 0, 2 * half, 0, G1 - 1, [(half, 0, 4.1, 6.4)], BUFF, 1.5, 5 if m.detail else 2)
        for d in (0, .42) if m.detail else (0,):
            hood(m, w, half, 0, 4.1 + 2 * d, 6.4 + d * 1.6, .38, TRIM if not d else RUBBLE, .1 - d * .1,
                 5 if m.detail else 2)
        # Balcony over the arch, then the tall traceried window.
        ledge(w, half, 7.35, 7.0, 1.3, .35, CREAM, .55)
        balustrade(m, w, half - 3.5, half + 3.5, 7.7, .95, 1.05)
        if m.detail:
            for k in range(8):
                ledge(w, half - 3.08 + k * .88, 6.8, .3, .95, .55, WEATHER, .45)
            for d in (-3.4, 3.4):
                ledge(w, half + d, 7.7, .28, 1.0, .95, CREAM, .55)
        hood(m, w, half, 8.3, 4.3, 9.3, .5, TRIM, .12, 5 if m.detail else 2)
        lancet(m, w, half, 8.3, 4.3, 9.3, CREAM, .04, 5 if m.detail else 2)
        for k, d in enumerate((-1.02, 1.02)):
            lancet(m, w, half + d, 8.5, 1.3, 1.95, LAMP if i == 0 else PANE, .09)
            lancet(m, w, half + d, 10.9, 1.45, 4.3, LAMP if (i, k) in ((0, 1), (1, 0)) else PANE, .09)
            if m.detail:
                w.panel(half + d, 10.9, .1, 3.3, TRIM, .12)
        if m.detail:
            disc(m, w, half, 15.75, .72, SHADE, .09, 10)
            for a in range(5):
                t = tau * a / 5 + pi / 2
                disc(m, w, half + .4 * cos(t), 15.75 + .4 * sin(t), .2, PANE, .12, 5)
            for d in (-1.02, 1.02):
                disc(m, w, half + d, 14.55, .24, SHADE, .1, 5)
    # Gabled buttresses clasp the free corners. Their figures are left out.
    for x in (-1, 1):
        for y in (-1, 1):
            if y > 0:
                continue
            m.box(x * 5.0, -6.05, 0, 1.7, .9, 9.2, BUFF)
            m.box(x * 6.05, -5.0, 0, .9, 1.7, 9.2, BUFF)
            for cx, cy in ((x * 5.0, -6.05), (x * 6.05, -5.0)):
                m.box(cx, cy, 9.2, 1.75, 1.0, .3, CREAM, 0 if cx == x * 5.0 else pi / 2)
                pinnacle(m, cx, cy, 9.5, .62, 7.6)
                if m.detail:
                    m.box(cx, cy, 5.2, 1.76, .96, .22, CREAM, 0 if cx == x * 5.0 else pi / 2)
        m.box(x * 6.05, 3.4, 0, .9, 1.4, 12.5, BUFF)
    # Vault and paving seen through the arches.
    m.quad((-half, half, 6.9), (half, half, 6.9), (half, -half, 6.9), (-half, -half, 6.9), SHADE)
    m.quad((half, 4.7, 0), (-half, 4.7, 0), (-half, 4.7, 6.9), (half, 4.7, 6.9), RUBBLE)
    w = m.wall((-half, 4.65), (half, 4.65))
    lancet(m, w, half, 0, 2.4, 4.6, LAMP, .04)
    m.box(0, 0, 0, 2 * half - .2, 2 * half - .2, .06, "a59a88", bottom=False)
    m.light(0, 0, 4.6, 6.5, "ffca85")


def around(k, reach=0., corner=2.):
    """Outline of the shaft and its octagonal corners, counterclockwise."""
    b, r = BODY + reach, corner
    f = r * .4142
    quarter = [(CORNER - r + .02, -b), (CORNER - f, -CORNER - r), (CORNER + f, -CORNER - r),
               (CORNER + r, -CORNER - f), (CORNER + r, -CORNER + f), (b, -CORNER + r - .02)]
    ring = []
    for i in range(4):
        for x, y in quarter:
            for _ in range(i):
                x, y = -y, x
            ring.append((x * k, y * k))
    return ring


def belt(m, z, h, reach, corner, tint, bottom=True):
    m.prism(around(1, reach, corner), z, z + h, tint, bottom=bottom)


def shaft(m):
    # Lower gallery, corbelled out on the corners.
    m.prism(around(1, .75, 1.9), G1 - 1.35, G1 - .3, WEATHER, roof=around(1, 1.2, 2.35), cap=False)
    belt(m, G1 - .3, .3, 1.3, 2.45, CREAM)
    parapet(m, around(1, 1.15, 2.3), G1, 1.2)
    # Four walls and four corner shafts up to the second gallery.
    m.prism(around(1, 0, 1.48), G1, G2 - 1.6, BUFF, cap=False)
    for z, h, e in ((27.65, .3, .1), (34.2, .32, .16), (35.15, .3, .2), (43.1, .28, .08)):
        if m.detail and z < 40:
            belt(m, z, h, e, 1.48 + e, CREAM, False)
    if not m.detail:
        belt(m, 34.2, 1.25, .2, 1.68, CREAM, False)
    if m.detail:
        belt(m, 34.52, .63, .08, 1.56, CREAM)
    square = rectangle(0, 0, 2 * BODY, 2 * BODY)
    for i, w in enumerate(m.walls(square)):
        c = BODY
        for j, (z, h) in enumerate(((22.6, 4.3), (28.7, 4.5))):
            for k, d in enumerate((-1.38, 1.38)):
                light(m, w, c + d, z, 1.35, h, LAMP if (i * 3 + j * 5 + k * 2) % 7 == 1 else LOUVRE, .26)
        for d in (-1.35, 1.35):
            light(m, w, c + d, 35.7, 1.95, 8.1, LOUVRE, .34)
            if m.detail:
                for q in range(6):
                    w.panel(c + d, 36.3 + q * .98, 1.8, .1, "6f4b40", .07)
        # Balcony on brackets below the dial.
        ledge(w, c, 45.6, 5.2, 1.0, .3, CREAM, .5)
        balustrade(m, w, c - 2.6, c + 2.6, 45.9, .8, .85, .5)
        if m.detail:
            for q in range(9):
                ledge(w, c - 2.4 + q * .6, 44.9, .26, .7, .7, WEATHER, .35)
        gablet(m, w, c)
        for d in (-1, 1):
            if m.detail:
                for z in (24, 30, 38.5, 47, 51):
                    x, y = w.xy(c + d * CORNER, .52)
                    w.panel(c + d * CORNER, z, .16, .9, VOID, 1.48 - (BODY - CORNER) + .03)
    # Upper gallery: arcaded corbel table, frieze and gargoyles.
    m.prism(around(1, .02, 1.5), G2 - 1.6, G2 - .6, CREAM, roof=around(1, .5, 1.95), cap=False)
    belt(m, G2 - .6, .25, .6, 2.05, WEATHER)
    parapet(m, around(1, .5, 1.95), G2 - .35, 1.15)
    m.cap(around(1, .3, 1.7), G2 - .3, DECK)
    if m.detail:
        for w in m.walls(around(1, .27, 1.74)):
            n = max(1, round(w.length / .95))
            for q in range(n):
                lancet(m, w, (q + .5) * w.length / n, G2 - 1.5, .5, .85, SHADE, .06, 1)
        for i in range(4):
            a = pi / 4 + i * pi / 2
            r = CORNER * sqrt(2) + 1.9
            m.beam((r * cos(a), r * sin(a), G2 - .5), ((r + 1.1) * cos(a), (r + 1.1) * sin(a), G2 - .35),
                   .17, WEATHER, 4, .1)


def parapet(m, ring, z, h):
    """A thin wall with both faces, a coping and dark piercings."""
    if not m.detail:
        m.sides(ring, z, ring, z + h, CREAM)
        m.sides(ring[::-1], z, ring[::-1], z + h, CREAM)
        return
    inner = [(x * (1 - .3 / hypot(x, y)), y * (1 - .3 / hypot(x, y))) for x, y in ring]
    m.sides(ring, z, ring, z + h, CREAM)
    m.sides(inner[::-1], z, inner[::-1], z + h, CREAM)
    for a, b, c, d in zip(ring, ring[1:] + ring[:1], inner[1:] + inner[:1], inner):
        m.quad((*a, z + h), (*b, z + h), (*c, z + h), (*d, z + h), TRIM)
    if m.detail:
        for w in m.walls(ring):
            n = max(1, round(w.length / .8))
            for q in range(n):
                w.panel((q + .5) * w.length / n, z + .25 * h, .5 * w.length / n, .48 * h, "6b5a47", .03)


def gablet(m, w, c):
    """The dial in a round stone frame, under a steep traceried gable."""
    z, out = 50.55, .42
    n = 20 if m.detail else 8
    apex, foot, half = 58.3, 50.9, 2.75
    for side in (out, ):
        m.tri(w.pt(c - half, foot, side), w.pt(c + half, foot, side), w.pt(c, apex, side), CREAM)
        m.tri(w.pt(c + half, foot, -.3), w.pt(c - half, foot, -.3), w.pt(c, apex, -.3), CREAM)
    for d in (-1, 1):
        p = [w.pt(c + d * half, foot, out), w.pt(c + d * half, foot, -.3), w.pt(c, apex, -.3), w.pt(c, apex, out)]
        m.quad(*(p if d > 0 else p[::-1]), WEATHER)
        if m.detail:
            m.beam(w.pt(c + d * half, foot, out), w.pt(c, apex, out), .15, TRIM, 4)
            for q in range(1, 5):
                t = q / 5
                ledge(w, c + d * half * (1 - t) + d * .15, foot + (apex - foot) * t - .1, .24, .24, .3, WEATHER, out)
    ledge(w, c, apex - .15, .22, .22, .8, WEATHER, .1)
    # Frame, dial, ticks and hands. No numerals.
    for i in range(n):
        a, b = tau * i / n, tau * (i + 1) / n
        at = lambda t, r, o: w.pt(c + r * cos(t), z + r * sin(t), o)
        m.tri(w.pt(c, z, .56), at(a, 2.0, .56), at(b, 2.0, .56), DIAL)
        m.quad(at(a, 2.0, .62), at(a, 2.62, .62), at(b, 2.62, .62), at(b, 2.0, .62), CREAM)
        m.quad(at(a, 2.62, .62), at(a, 2.62, 0), at(b, 2.62, 0), at(b, 2.62, .62), WEATHER)
        if m.detail:
            m.quad(at(a, 1.32, .58), at(a, 1.39, .58), at(b, 1.39, .58), at(b, 1.32, .58), IRON)

    def bar(turn, r0, r1, t, o):
        s, k = sin(turn), cos(turn)
        p = [(c + r0 * s - t * k, z + r0 * k + t * s), (c + r0 * s + t * k, z + r0 * k - t * s),
             (c + r1 * s + t * k, z + r1 * k - t * s), (c + r1 * s - t * k, z + r1 * k + t * s)]
        m.quad(*[w.pt(*q, o) for q in p], IRON)
    for i in range(12 if m.detail else 0):
        bar(tau * i / 12, 1.45, 1.88, .06, .6)
    bar(tau * 10.15 / 12, -.3, 1.05, .12, .66)
    bar(tau * 9 / 60, -.35, 1.7, .08, .69)
    if m.detail:
        disc(m, w, c, 54.45, .78, TRIM, out + .03, 10)
        for i in range(6):
            t = tau * i / 6
            disc(m, w, c + .46 * cos(t), 54.45 + .46 * sin(t), .2, "7c4a42", out + .06, 5)
        disc(m, w, c, 56.1, .22, SHADE, out + .04, 5)
        for d in (-1.28, 1.28):
            disc(m, w, c + d, 53.35, .2, SHADE, out + .04, 5)


def lantern(m):
    """The octagonal belfry, its eight gables and pinnacles, and the spire."""
    r, z0, z1 = 3.75, G2 - .3, 66.2
    ring = octagon(0, 0, r)
    m.prism(octagon(0, 0, r + .35), z0, z0 + 1.0, CREAM)
    m.prism(ring, z0 + 1.0, z1, CREAM, cap=False)
    for i, w in enumerate(m.walls(ring)):
        c = w.length / 2
        fill = LOUVRE
        light(m, w, c, z0 + 1.7, 1.6, 6.6, fill, .22)
        if m.detail:
            for q in range(5):
                w.panel(c, z0 + 2.2 + q * .9, 1.45, .1, "7a5044", .07)
        # Steep gable with a round light.
        half, foot, apex = 1.42, 64.5, 69.7
        m.tri(w.pt(c - half, foot, .22), w.pt(c + half, foot, .22), w.pt(c, apex, .1), CREAM)
        for d in (-1, 1):
            p = [w.pt(c + d * half, foot, .22), w.pt(c + d * half, foot, -.5), w.pt(c, apex, -.9), w.pt(c, apex, .1)]
            m.quad(*(p if d > 0 else p[::-1]), WEATHER)
            if m.detail:
                m.beam(w.pt(c + d * half, foot, .24), w.pt(c, apex, .12), .1, TRIM, 4)
        if m.detail:
            disc(m, w, c, 66.3, .42, SHADE, .27, 7)
            disc(m, w, c, 66.3, .24, "7c4a42", .3, 6)
    for x, y in octagon(0, 0, r + .28):
        n = 6 if m.detail else 4
        m.column(x, y, z0 + 1, .36, 11.3, CREAM, n, cap=False)
        if m.detail:
            for z in (61.2, 65.4):
                m.column(x, y, z, .5, .28, WEATHER, 6)
        m.column(x, y, z0 + 12.3, .5, .4, WEATHER, n)
        m.column(x, y, z0 + 12.7, .3, 1.9, WEATHER, n, upper=.12)
    # The spire swells slightly at its foot and carries rows of crockets.
    profile = [(3.55, z1), (2.62, 69.6), (1.62, 73.6), (.86, 77.6), (.42, 80.6)]
    for (a, za), (b, zb) in zip(profile, profile[1:]):
        m.column(0, 0, za, a, zb - za, WEATHER, 8, upper=b, cap=False, phase=pi / 8)
    if m.detail:
        def radius(z):
            for (a, za), (b, zb) in zip(profile, profile[1:]):
                if za <= z <= zb:
                    return a + (b - a) * (z - za) / (zb - za)
        for j in range(9):
            z = 69.2 + j * 1.27
            q = radius(z)
            m.column(0, 0, z, q + .1, .2, CREAM, 8, phase=pi / 8, cap=False)
            for i in range(8):
                t = pi / 8 + i * pi / 4
                m.box(q * cos(t) + .1 * cos(t), q * sin(t) + .1 * sin(t), z, .3, .22, .36, CREAM, t, bottom=False)
    n = 8 if m.detail else 5
    m.lathe(0, 0, [(.42, 80.6), (.78, 81.1), (.5, 81.7), (.72, 82.3), (.4, 82.9), (.16, 83.6)], CREAM, n)
    m.column(0, 0, 83.6, .11, TOP - 83.6, IRON, 4, upper=.04)


# -------------------------------------------------------------- the library

EAVE, RAIL, RIDGE = 11.3, 12.3, 17.0
MID = (WEST + EAST) / 2


def gable_end(m, side):
    x = side * HALL
    a, b = (WEST, EAST) if side > 0 else (EAST, WEST)
    w = m.wall((x, a), (x, b))
    c = w.length / 2
    m.quad(w.pt(0, 0), w.pt(2 * c, 0), w.pt(2 * c, EAVE), w.pt(0, EAVE), BUFF)
    m.tri(w.pt(0, EAVE), w.pt(2 * c, EAVE), w.pt(c, RIDGE + .7), BUFF)
    m.tri(w.pt(2 * c, EAVE, -.6), w.pt(0, EAVE, -.6), w.pt(c, RIDGE + .7, -.6), RUBBLE)
    for d in (-1, 1):
        p = [w.pt(c + d * c, EAVE, .12), w.pt(c + d * c, EAVE, -.7), w.pt(c, RIDGE + .8, -.7), w.pt(c, RIDGE + .8, .12)]
        m.quad(*(p if d > 0 else p[::-1]), CREAM)
        if m.detail:
            m.beam(w.pt(c + d * c, EAVE, .05), w.pt(c, RIDGE + .7, .05), .16, CREAM, 4)
    pinnacle(m, *w.xy(c, -.3), RIDGE + .7, .2, 1.7)
    # Great traceried window over three small lancets.
    n = 5 if m.detail else 2
    hood(m, w, c, 6.0, 4.5, 8.1, .4, TRIM, .12, n)
    lancet(m, w, c, 6.0, 4.5, 8.1, CREAM, .04, n)
    for k in range(4):
        lancet(m, w, c + (k - 1.5) * 1.08, 6.2, .84, 4.6, LAMP if (k + (side > 0)) % 4 == 1 else PANE, .09)
    for u, z, r in () if not m.detail else ((0, 12.2, .72), (-.95, 11.15, .4), (.95, 11.15, .4)):
        disc(m, w, c + u, z, r, PANE, .09, 8)
    for k, u in enumerate((-3, 0, 3)):
        light(m, w, c + u, 1.7, 1.1, 2.9, LAMP if k == 1 and side > 0 else PANE)
    for z in (5.3, .0):
        ledge(w, c, z, 2 * c + .2, .4, .3 if z else 1.0, CREAM if z else RUBBLE)
    for u in (-4.55, -1.6, 1.6, 4.55):
        tall = 10.6 if abs(u) > 3 else 4.6
        ledge(w, c + u, 0, .75, 1.0, tall, BUFF, .3)
        if m.detail:
            ledge(w, c + u, tall, .8, .7, .3, CREAM, .25)


def bays(side):
    """Middles of the four windows between the projection and the end."""
    return [side * (7.35 + 4.15 * i) for i in range(4)]


def east(m):
    for side in (-1, 1):
        a, b = (5, HALL) if side > 0 else (-HALL, -5)
        w = m.wall((b, EAST), (a, EAST))
        m.quad(w.pt(0, 0), w.pt(w.length, 0), w.pt(w.length, EAVE), w.pt(0, EAVE), BUFF)
        ledge(w, w.length / 2, 5.3, w.length, .36, .28, CREAM)
        ledge(w, w.length / 2, 0, w.length, .4, 1.0, RUBBLE)
        ledge(w, w.length / 2, EAVE - .35, w.length, .5, .35, CREAM)
        balustrade(m, w, 0, w.length, EAVE, RAIL - EAVE, .1, .75)
        for i, x in enumerate(bays(side)):
            s = b - x
            light(m, w, s, 1.7, 1.35, 3.0, LAMP if (i, side) in ((1, 1), (3, -1)) else PANE)
            light(m, w, s, 6.3, 1.75, 4.1, LAMP if (i, side) in ((0, -1), (2, 1), (3, 1)) else PANE)
        for i in range(4):
            s = b - side * (9.42 + 4.15 * i)
            if 0 < s < w.length:
                ledge(w, s, 0, .75, .95, 5.6, BUFF, .3)
                ledge(w, s, 5.6, .6, .6, 4.6, BUFF, .15)
        m.box(side * (HALL - .25), EAST - .25, 0, 1.5, 1.5, EAVE + .6, BUFF)
        pinnacle(m, side * (HALL - .25), EAST - .25, EAVE + .6, .78, 6.2, n=8 if m.detail else 4)


def apse(m):
    """The canted bay on the east side, with its own hipped roof."""
    ring = APSE
    faces = [m.wall(a, b) for a, b in zip(ring, ring[1:])]
    for i, w in enumerate(faces):
        c = w.length / 2
        m.quad(w.pt(0, 0), w.pt(2 * c, 0), w.pt(2 * c, EAVE), w.pt(0, EAVE), BUFF)
        ledge(w, c, 0, 2 * c + .2, .4, 3.0, RUBBLE)
        ledge(w, c, 3.0, 2 * c + .2, .5, .22, CREAM)
        ledge(w, c, EAVE - .35, 2 * c + .2, .5, .35, CREAM)
        balustrade(m, w, 0, 2 * c, EAVE, RAIL - EAVE, .1, .75)
        if 1 <= i <= 3:
            light(m, w, c, 4.2, 2.1, 6.2, LAMP if i == 2 else PANE, .34)
    for x, y in ring[1:-1]:
        k = 1 + .25 / hypot(x, y - 21.8)
        m.box(x * k, 21.8 + (y - 21.8) * k, 0, .8, .8, 9.6, BUFF, .9 if x * (y - 24.8) > 0 else -.9)
        m.column(x * k, 21.8 + (y - 21.8) * k, 9.6, .5, 1.0, CREAM, 4, upper=.1, phase=pi / 4)
    tip = (0, 21.2, 15.9)
    for a, b in zip(ring, ring[1:]):
        m.tri((*a, EAVE + .2), (*b, EAVE + .2), tip, TILE)
    m.column(0, 21.4, 15.6, .12, 1.0, WEATHER, 4, upper=.03)


def roofs(m):
    e, z = HALL - .55, EAVE + .1
    for y, s in ((WEST, 1), (EAST, -1)):
        p = [(-e, y, z), (e, y, z), (e, MID, RIDGE), (-e, MID, RIDGE)]
        m.quad(*(p if s > 0 else p[::-1]), TILE)
    m.beam((-e, MID, RIDGE), (e, MID, RIDGE), .14, "8a4535", 4)
    # Cross gable over the vestibule.
    half, top = 5.0, RIDGE + .9
    m.box(0, 7.9, 0, 11.5, 4.9, z, BUFF, top=DECK, bottom=False)
    w = m.wall((half, EAST), (-half, EAST))
    m.tri(w.pt(0, EAVE, .03), w.pt(2 * half, EAVE, .03), w.pt(half, top, .03), BUFF)
    m.tri(w.pt(2 * half, EAVE, -.5), w.pt(0, EAVE, -.5), w.pt(half, top, -.5), RUBBLE)
    for d in (-1, 1):
        p = [w.pt(half + d * half, EAVE, .15), w.pt(half + d * half, EAVE, -.6), w.pt(half, top, -.6), w.pt(half, top, .15)]
        m.quad(*(p if d > 0 else p[::-1]), CREAM)
        q = [(d * half, EAST - .5, z), (d * half, 5.7, z), (0, 5.7, RIDGE), (0, EAST - .5, RIDGE)]
        m.quad(*(q[::-1] if d > 0 else q), TILE)
        # Coped cross walls over the main roof, on each side of the vestibule.
        for y0 in (WEST, EAST):
            m.beam((d * 5.3, y0, z + .1), (d * 5.3, MID, RIDGE + .15), .24, CREAM, 4)
    pinnacle(m, 0, EAST - .2, top - .1, .22, 1.8)
    if m.detail:
        for s in (-1, 1):
            for i in range(1, 5):
                t = i / 5
                for x0, x1 in ((5.6, e),):
                    y, zz = WEST + (MID - WEST) * t, z + (RIDGE - z) * t
                    for yy in (y, 2 * MID - y):
                        n = .03
                        m.beam((s * x0, yy, zz + n), (s * x1, yy, zz + n), .035, "8f4937", 3)


def loggia(m):
    """Two storeys of open arches between the tower and the stair turrets."""
    x0, x1 = 5.75, 20.75
    for side in (-1, 1):
        a, b = (x0, x1) if side > 0 else (-x1, -x0)
        w = m.wall((a, FRONT), (b, FRONT))
        L = b - a
        low = [(L * (i + .5) / 4, 0, 2.75, 4.9) for i in range(4)]
        high = [(L * (i + .5) / 8, 6.9, 1.36, 3.55) for i in range(8)]
        if m.detail:
            pierced(m, w, 0, L, 0, 5.7, low, BUFF)
            pierced(m, w, 0, L, 5.7, EAVE - .3, high, CREAM)
        else:
            w.panel(L / 2, 0, L, 5.7, BUFF, 0)
            w.panel(L / 2, 5.7, L, EAVE - 6, CREAM, 0)
            lit = {(5, 1), (7, 1), (2, -1)}
            for i, hole in enumerate(high):
                lancet(m, w, *hole, LAMP if (i, side) in lit else VOID, .05)
        ledge(w, L / 2, 5.6, L, .5, .3, CREAM)
        ledge(w, L / 2, EAVE - .35, L, .7, .35, CREAM)
        balustrade(m, w, 0, L, EAVE, RAIL - EAVE, .12, .7)
        for i, (s, z, width, h) in enumerate(low):
            if m.detail:
                hood(m, w, s, z, width, h, .3, TRIM, .08, 4)
            else:
                lancet(m, w, s, z, width + .6, h + .4, TRIM, .04, 2)
                lancet(m, w, s, z, width, h, VOID, .08, 2)
            if i:
                ledge(w, L * i / 4, 0, .55, .8, 5.2, BUFF, .25)
        for i, (s, z, width, h) in enumerate(high):
            if m.detail:
                hood(m, w, s, z, width, h, .16, TRIM, .07, 2)
                for d in (-1, 1):
                    x, y = w.xy(s + d * (width / 2 + .02), .12)
                    m.column(x, y, 6.9, .13, 2.35, WEATHER, 4, cap=False)
                    ledge(w, s + d * (width / 2 + .02), 9.25, .36, .3, .2, TRIM, .12)
                disc(m, w, s + L / 16, 10.35, .22, SHADE, .06, 6) if i < 7 else None
            if m.detail:
                w.box(s, 6.75, width, .3, .85, CREAM, -.2)
                w.panel(s, 6.95, .8, .45, "6b5a47", -.03)
        # Floors, ceilings and the hall wall in shadow behind the arches.
        for z, up in () if not m.detail else ((5.65, False), (5.95, True), (EAVE - .05, False)):
            p = [(a, FRONT + .3, z), (b, FRONT + .3, z), (b, WEST, z), (a, WEST, z)]
            m.quad(*(p if up else p[::-1]), DECK if up else SHADE)
        m.quad((a, FRONT, EAVE + .1), (b, FRONT, EAVE + .1), (b, WEST, EAVE + .1), (a, WEST, EAVE + .1), DECK)
        v = m.wall((a, WEST), (b, WEST))
        if m.detail:
            v.panel(L / 2, 0, L, EAVE, RUBBLE, 0)
        for i in range(4 if m.detail else 0):
            s = L * (i + .5) / 4
            lancet(m, v, s, .1, 1.5, 3.6, LAMP if (i, side) in ((2, 1), (0, -1)) else PANE, .06)
            lancet(m, v, s, 6.0, 1.5, 3.9, LAMP if (i, side) in ((1, 1), (3, 1), (2, -1)) else PANE, .06)
        # Close the ends of the walkway against the turrets.
        k = side * x1
        p = [(k, FRONT, 0), (k, WEST, 0), (k, WEST, EAVE), (k, FRONT, EAVE)]
        m.quad(*(p if side > 0 else p[::-1]), BUFF)
        m.light(side * 13, FRONT + 1.5, 3.8, 6, "ffc987")
        m.box(side * 21.95, 9.7, 0, 2.3, 1.6, EAVE + .4, BUFF)


def turret(m, side):
    """A round open stair in five arcaded tiers under a stone cone."""
    x, y = side * TURRET[0], TURRET[1]
    n = 11 if m.detail else 7
    r = 2.0
    m.column(x, y, 0, r - .32, 14.4, VOID, n, cap=False)
    if m.detail:
        m.column(x, y, 0, r + .12, .8, RUBBLE, n)
    tiers = 5
    for i in range(tiers + 1):
        z = .8 + i * 2.55
        if not m.detail:
            m.column(x, y, z - .02, r + .1, .75, CREAM, n, cap=False)
            continue
        m.column(x, y, z - .02, r + .14, .3, CREAM, n)
        if i:
            m.column(x, y, z - .62, r, .6, CREAM, n, cap=False)
        if i < tiers:
            m.column(x, y, z + .28, r - .04, .5, CREAM, n)
            for q in range(n):
                t = tau * (q + .5) / n
                if side * cos(t) < -.75:
                    continue
                m.column(x + (r - .12) * cos(t), y + (r - .12) * sin(t), z + .3, .16, 1.7, TRIM, 4 if m.detail else 3, cap=False)
    top = .8 + tiers * 2.55 + .28
    m.column(x, y, top, r + .22, .8, CREAM, n)
    m.column(x, y, top + .8, r - .28, 1.5, CREAM, n, cap=False)
    m.column(x, y, top + 2.3, r + .1, .2, WEATHER, n)
    m.column(x, y, top + 2.5, r, 4.8, WEATHER, n, upper=.12, cap=False)
    m.column(x, y, top + 7.3, .24, .25, CREAM, 6 if m.detail else 4)
    m.column(x, y, top + 7.55, .1, .55, CREAM, 4, upper=.03)
    if m.detail:
        for q in range(n):
            t = tau * (q + .5) / n
            R = r - .28
            w = m.wall((x + R * cos(t - pi / n), y + R * sin(t - pi / n)), (x + R * cos(t + pi / n), y + R * sin(t + pi / n)))
            if q % 2:
                disc(m, w, w.length / 2, top + 1.6, .24, VOID, .03, 5)
        for q in range(1, 5):
            z = q * .93
            rr = r + (.12 - r) * z / 4.8
            m.column(x, y, top + 2.5 + z, rr + .05, .1, "8f8570", n, cap=False)


def build(m):
    porch(m)
    shaft(m)
    lantern(m)
    for side in (-1, 1):
        gable_end(m, side)
        turret(m, side)
    east(m)
    apse(m)
    loggia(m)
    roofs(m)
    for a in range(4):
        t = a * pi / 2
        m.light(6.3 * cos(t), 6.3 * sin(t), G1 + 3, 7, "ffcd8c")
        m.light(5.9 * cos(t), 5.9 * sin(t), 47.5, 6.5, "ffd59b")
        m.light(4.9 * cos(t), 4.9 * sin(t), G2 + 3, 6, "ffcd8c")
