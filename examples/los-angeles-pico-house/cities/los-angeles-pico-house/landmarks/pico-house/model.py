"""Pico House, 1870, on the south side of the Los Angeles Plaza.

The plaza front is on the negative Y side. Main Street runs along +X on a
slight skew and Sanchez Street along -X. The Merced Theatre stands against
the +Y party wall and is left to the map. Heights and wall lines follow
federal lidar.
"""
from math import cos, pi, sin

from art import brick, clay, glass, metal, warm

PLACE = dict(
    name="Pico House",
    at=[-118.23938821, 34.05613211],
    angle=148.4,
    group="attraction",
    view=[0, -2, 6.5, 19.45, 60, 184],
    detail=60,
    replace=[[[-13.5, -17.65], [12.4, -17.65], [15.6, 17.6], [-13.5, 17.6]]],
    lot=dict(ground=[[-14.4, -19.0], [13.5, -19.0], [16.8, 17.75], [-14.4, 17.75]], surface="plaza"),
)

STUCCO = "efeeea"
RECESS = "d5d9db"
TRIM = "8c99ab"                      # blue-gray cornices and spandrels
SHADE = "6f7c8f"
MAROON = "742b38"
DARK = "4f1f2a"
PANE = glass("33414b")
LAMP = warm("33414b")                # same glass by day, lit at night
BRICK = brick("a3614b")
COPING = clay("a8614d")
ROOF = "c9ccca"
DECK = "dcdedb"
IRON = metal("33383b")

EAST, FRONT, BACK = -13.5, -17.65, 17.6
WEST0, WEST1 = 12.4, 15.6             # Main Street wall at the front and back
SECOND, THIRD = 5.0, 9.3              # tops of the two string cornices
SPRING, RADIUS = 3.25, .8
FRIEZE, CORNICE, PARAPET = 12.8, 14.0, 14.8


def curve(m, w, s, z, inner, outer, a0, a1, front, back, tint, n):
    """A raised arch band, with elliptical inner and outer edges."""
    if not m.detail:
        n = max(3, n // 2)
    at = [a0 + (a1 - a0) * i / n for i in range(n + 1)]

    def p(r, a, out):
        return w.pt(s + r[0] * cos(a), z + r[1] * sin(a), out)
    for a, b in zip(at, at[1:]):
        m.quad(p(inner, a, front), p(outer, a, front), p(outer, b, front), p(inner, b, front), tint)
        if m.detail:
            m.quad(p(outer, a, front), p(outer, a, back), p(outer, b, back), p(outer, b, front), tint)
            m.quad(p(inner, a, back), p(inner, a, front), p(inner, b, front), p(inner, b, back), RECESS)


def block(m, w, s, z, wide, depth, h, tint, out=0, top=None):
    """A molding up close, and its front face alone in the overview."""
    if m.detail:
        w.box(s, z, wide, depth, h, tint, out, top)
    else:
        w.panel(s, z, wide, h, tint, out + depth / 2)


def bays(length, count, wide=None):
    """Bay centers. The entrance bay on Main Street is wider than the rest."""
    end = 1.77
    if wide is None:
        return [end + (length - 2 * end) * i / (count - 1) for i in range(count)]
    side = count // 2
    step = (length / 2 - end - wide) / (side - 1)
    return [end + step * i for i in range(side)] + [length / 2] + \
           [length - end - step * (side - 1 - i) for i in range(side)]


def arcade(m, w, at, entrance, lights):
    """Round arches with paneled maroon doors set back between the piers."""
    n = 10 if m.detail else 4
    half = [1.28 if i == entrance else RADIUS for i in range(len(at))]
    rise = [.98 if i == entrance else RADIUS for i in range(len(at))]
    top = 4.55
    w.panel(w.length / 2, 0, w.length - .1, top, DARK, -.46)
    stops = [0] + [e for s, h in zip(at, half) for e in (s - h, s + h)] + [w.length]
    for k, (a, b) in enumerate(zip(stops[::2], stops[1::2])):
        # Keep the skewed corner pier on its own wall line.
        w.box((a + b) / 2, 0, b - a, .5, top, STUCCO, -.25, top=False)
        block(m, w, (a + b) / 2, 0, b - a + .14, .34, .5, STUCCO, -.05)
        block(m, w, (a + b) / 2, SPRING - .24, b - a + .16, .34, .24, STUCCO, -.03)
        if m.detail:
            w.box((a + b) / 2, SPRING - .55, b - a + .08, .3, .08, STUCCO, -.05)
    for i, (s, h, v) in enumerate(zip(at, half, rise)):
        arc = [(s + h * cos(pi * j / n), SPRING + v * sin(pi * j / n)) for j in range(n + 1)]
        for (a, za), (b, zb) in zip(arc, arc[1:]):
            m.quad(w.pt(b, zb), w.pt(a, za), w.pt(a, top), w.pt(b, top), TRIM)
            if m.detail:
                m.quad(w.pt(a, za), w.pt(b, zb), w.pt(b, zb, -.46), w.pt(a, za, -.46), RECESS)
        curve(m, w, s, SPRING, (h, v), (h + .37, v + .37), 0, pi, .13, 0, STUCCO, n)
        # Joinery: a fanlight over two tall glazed leaves.
        pane = LAMP if i in lights else PANE
        w.arch(s, SPRING + .08, 2 * h - .22, v - .16, pane, -.40, n) if i != entrance else \
            fan(m, w, s, SPRING + .08, h - .14, v - .2, pane, n)
        for d in (-1, 1):
            w.panel(s + d * h * .47, .95, h * .72, 2.05, pane, -.40)
            if m.detail:
                w.panel(s + d * h * .47, .28, h * .66, .5, MAROON, -.41)
                w.panel(s + d * h * .47, 2.42, h * .72, .05, MAROON, -.37)
        w.panel(s, 0, .1, SPRING, MAROON, -.36)
        w.panel(s, SPRING - .18, 2 * h, .22, MAROON, -.36)
        if m.detail:
            for d in (-.3, .3):
                w.panel(s + d * h, SPRING + .05, .05, v * .84, MAROON, -.37)
    if entrance is not None:
        w.box(at[entrance], SPRING + .9, .34, .3, .5, STUCCO, .12)


def fan(m, w, s, z, rx, rz, tint, n):
    for i in range(n):
        a, b = pi * i / n, pi * (i + 1) / n
        m.tri(w.pt(s, z, -.40), w.pt(s + rx * cos(a), z + rz * sin(a), -.40),
              w.pt(s + rx * cos(b), z + rz * sin(b), -.40), tint)


def head(m, w, s, z, half, height, rise, tint, out):
    """A window outline with a segmental or round head."""
    n = 8 if m.detail else 4
    spring = z + height - rise
    w.panel(s, z, 2 * half, height - rise, tint, out)
    pts = [w.pt(s + half * cos(pi * i / n), spring + rise * sin(pi * i / n), out) for i in range(n + 1)]
    for a, b in zip(pts[1:], pts[2:]):
        m.tri(pts[0], a, b, tint)


def sash(m, w, s, z, half, height, rise, lit):
    head(m, w, s, z - .07, half + .09, height + .15, rise + .06, MAROON, -.13)
    head(m, w, s, z, half - .02, height, rise, LAMP if lit else PANE, -.09)
    w.panel(s, z + height * .48, 2 * half, .08, MAROON, -.06)
    if m.detail:
        w.panel(s, z, .045, height - .02, MAROON, -.065)
        for k in (.24, .72):
            w.panel(s, z + height * k, 2 * half - .04, .035, MAROON, -.07)


def storey(m, w, at, entrance, z0, z1, sill, height, rise, impost, lights):
    """Pilasters, impost moldings and arched hoods between two cornices."""
    reach = [1.42 if i == entrance else .8 for i in range(len(at))]
    stops = [0] + [e for s, r in zip(at, reach) for e in (s - r, s + r)] + [w.length]
    for a, b in zip(stops[::2], stops[1::2]):
        s, wide = (a + b) / 2, b - a
        block(m, w, s, z0, wide, .24, z1 - z0, STUCCO, -.08, top=False)
        block(m, w, s, impost, wide + .16, .34, .2, STUCCO, 0)
        if m.detail:
            w.box(s, z0, wide + .1, .3, .42, STUCCO, -.03)
            w.box(s, impost - .26, wide + .08, .3, .1, STUCCO, -.02)
            w.box(s, z1 - .34, wide + .42, .22, .34, STUCCO, -.08, top=False)
    spring = sill + height - rise
    for i, s in enumerate(at):
        centers = (s - .62, s + .62) if i == entrance else (s,)
        for c in centers:
            sash(m, w, c, sill, .5, height, rise, i in lights)
            if m.detail:
                w.box(c, sill - .2, 1.24, .2, .12, STUCCO, -.06)
            # Straight hood legs rise from the impost to the arch.
            legs = (-1, 1) if i != entrance else ((-1,) if c < s else (1,))
            foot = impost + .2
            if m.detail and spring - foot > .05:
                for d in legs:
                    w.box(c + d * .7, foot, .3, .2, spring - foot, STUCCO, -.05)
            curve(m, w, c, spring, (.55, rise + .06), (.86, rise + .36), 0, pi, .05, -.12, STUCCO, 8)
    if entrance is not None and z0 < 6:
        s = at[entrance]                 # shallow iron balcony over the door
        w.box(s, sill - .25, 2.7, .5, .1, IRON, .1)
        w.box(s, sill + .7, 2.7, .05, .05, IRON, .33)
        if m.detail:
            for i in range(15):
                w.box(s - 1.32 + 2.64 * i / 14, sill - .15, .03, .03, .85, IRON, .33)


def band(m, z, height, out, tint, back=None, bottom=False):
    """A molding that turns the plaza corner without a gap or overlap."""
    e = EAST - min(out, .35)
    f = FRONT - out

    def west(y, o):
        return WEST0 + (WEST1 - WEST0) * (y - FRONT) / (BACK - FRONT) + o
    inner = .3
    ring = [(e, f), (west(f, out), f), (west(BACK, out), BACK), (west(BACK, -inner), BACK),
            (west(FRONT + inner, -inner), FRONT + inner), (e, FRONT + inner)]
    m.prism(ring, z, z + height, tint, bottom=bottom)


def gable(m, w, s, half, shape):
    """The blank, curved sign panel with its two piers."""
    thick, base = .34, CORNICE
    for d in (-1, 1):
        w.box(s + d * (half - .36), base, .72, .5, 1.3, STUCCO, -.2)
        w.box(s + d * (half - .36), base + 1.3, .84, .62, .16, TRIM, -.2)
    n = len(shape) - 1
    for i in range(n):
        (a, za), (b, zb) = shape[i], shape[i + 1]
        a, b = s + a, s + b
        m.quad(w.pt(a, base), w.pt(b, base), w.pt(b, zb), w.pt(a, za), STUCCO)
        m.quad(w.pt(b, base, -thick), w.pt(a, base, -thick), w.pt(a, za, -thick), w.pt(b, zb, -thick), STUCCO)
        # A molded edge follows the curve.
        lo, hi, t = .09, -thick - .05, .14
        m.quad(w.pt(a, za, lo), w.pt(b, zb, lo), w.pt(b, zb, hi), w.pt(a, za, hi), TRIM)
        m.quad(w.pt(a, za - t, lo), w.pt(b, zb - t, lo), w.pt(b, zb, lo), w.pt(a, za, lo), TRIM)
        m.quad(w.pt(b, zb - t, hi), w.pt(a, za - t, hi), w.pt(a, za, hi), w.pt(b, zb, hi), TRIM)


def plaza_shape(m):
    n = 14 if m.detail else 8
    arc = [(-1.72 * cos(pi * i / n), 15.42 + .82 * sin(pi * i / n)) for i in range(n + 1)]
    return [(-2.2, 15.3)] + arc + [(2.2, 15.3)]


def main_shape(m):
    """Two shoulders meet in a slight dip at the center."""
    half = [(-4.2, 15.35), (-3.45, 15.45), (-2.95, 15.75), (-2.45, 16.25), (-1.95, 16.62),
            (-1.4, 16.83), (-.9, 16.83), (-.4, 16.72), (0, 16.66)]
    if not m.detail:
        half = [half[i] for i in (0, 1, 3, 5, 6, 8)]
    return half + [(-a, z) for a, z in half[-2::-1]]


def crown(m, w, at, entrance):
    """Frieze panels, paired brackets and the low parapet."""
    edges = [0.35] + [(a + b) / 2 for a, b in zip(at, at[1:])] + [w.length - .35]
    for a, b in zip(edges, edges[1:]):
        if m.detail:
            w.panel((a + b) / 2, 13.02, b - a - .75, .3, SHADE, .07)
            w.panel((a + b) / 2, 13.07, b - a - .87, .2, STUCCO, .09)
    for i, s in enumerate(edges):
        for d in (-.16, .16) if m.detail else (0,):
            wide = .16 if m.detail else .4
            block(m, w, s + d, 12.95, wide, .42, .6, SHADE, .2)
            if m.detail:
                w.box(s + d, 13.38, wide, .62, .18, SHADE, .32)
    if m.detail:
        count = round(w.length / .62)
        for i in range(count):
            w.box(w.length * (i + .5) / count, 13.42, .14, .5, .13, SHADE, .3)


def street_front(m, w, count, entrance, rooms):
    at = bays(w.length, count, 3.08 if entrance is not None else None)
    w.panel(w.length / 2, 4.5, w.length, 8.6, RECESS, -.17)
    arcade(m, w, at, entrance, rooms[0])
    storey(m, w, at, entrance, SECOND, 8.9, 5.55, 2.45, .3, 7.05, rooms[1])
    storey(m, w, at, entrance, THIRD, FRIEZE, 9.8, 2.3, .5, 11.0, rooms[2])
    crown(m, w, at, entrance)


def parapet(m, w, corners, sign):
    """A plain parapet on each side of the sign panel."""
    s, half = sign
    for a, b in ((.4, s - half), (s + half, w.length - (.4 if corners else .05))):
        w.box((a + b) / 2, CORNICE, b - a, .28, PARAPET - CORNICE - .12, STUCCO, -.2, top=False)
        w.box((a + b) / 2, PARAPET - .12, b - a, .4, .12, TRIM, -.2)


def sanchez(m):
    """The plain brick side, with stone sills and rectangular sash."""
    w = m.wall((EAST, BACK), (EAST, FRONT + .35))
    m.quad(w.pt(0, 0), w.pt(w.length, 0), w.pt(w.length, 14.0), w.pt(0, 14.0), BRICK)
    w.box(w.length / 2, 13.96, w.length, .42, .14, COPING, -.17)
    w.panel(w.length / 2, 0, w.length, .55, "8b7f74", .05)
    count = 12
    for level, (z, h) in enumerate(((1.1, 2.2), (5.9, 2.15), (10.0, 2.0))):
        for i in range(count):
            s = 1.9 + (w.length - 3.6) * i / (count - 1)
            if level == 0 and i == 4:
                n = 10 if m.detail else 5
                w.arch(s, 0, 3.0, 3.9, SHADE, .05, n)
                w.arch(s, 0, 2.6, 3.65, MAROON, .08, n)
                w.panel(s, .1, .07, 3.4, DARK, .11)
                continue
            lit = (level, i) in {(0, 9), (1, 2), (1, 7), (2, 5), (2, 10)}
            w.panel(s, z - .08, 1.0, h + .16, MAROON, .04)
            w.panel(s, z, .8, h, LAMP if lit else PANE, .08)
            w.panel(s, z + h / 2, .8, .07, MAROON, .11)
            if m.detail:
                w.panel(s, z, .045, h, MAROON, .11)
                w.box(s, z - .22, 1.15, .22, .13, "b3a598", .04)
    if m.detail:
        for s in (.5, 17.2):
            x, y = w.xy(s, .12)
            m.beam((x, y, .3), (x, y, 13.9), .07, metal("8a5548"), 5)


def lean(y):
    """Offset of the skewed west range at this distance from the front."""
    return (WEST1 - WEST0) / (BACK - FRONT) * y


def court(m):
    """The open court. Galleries step down from the main roof around it."""
    n0, n1 = -6.75, -4.1                 # outer and inner north edges
    s0, s1 = BACK, 14.5
    e0, e1 = -7.6, -5.3

    def wo(y): return 3.0 + lean(y)      # outer west edge, along the main roof
    def wi(y): return .65 + lean(y)
    curb, tall, low = 13.65, 12.1, 9.35
    # Main roof: three ranges falling gently toward the court.
    hi, lo = 13.72, 13.2
    f, x0 = FRONT + .3, EAST + .3
    xw, xs = WEST0 - .3, WEST1 - .3
    m.quad((x0, f, hi), (xw, f, hi), (wo(n0), n0, lo), (e0, n0, lo), ROOF)
    m.quad((xw, f, hi), (xs, BACK, hi), (wo(BACK), BACK, lo), (wo(n0), n0, lo), ROOF)
    m.quad((x0, BACK, hi), (x0, f, hi), (e0, n0, lo), (e0, BACK, lo), ROOF)
    # Court walls, facing in. The floor sits above the lot's ground fade.
    ring = [(e0, s0), (e0, n0), (wo(n0), n0), (wo(s0), s0)]
    for a, b in zip(ring, ring[1:]):
        w = m.wall(b, a)
        w.panel(w.length / 2, 0, w.length, curb, STUCCO, 0)
        w.box(w.length / 2, lo, w.length, .3, curb - lo, COPING, -.15)
        count = max(2, round(w.length / 3.1))
        for level in range(3):
            for i in range(count):
                s = w.length * (i + .5) / count
                z = (.1, 5.3, 9.75)[level]
                w.panel(s, z, .95, 2.4, MAROON, .03)
                w.panel(s, z + .1, .75, 2.2, LAMP if (i * 3 + level * 2) % 7 == 1 else PANE, .06)
    m.quad((e0, n0, .36), (wo(n0), n0, .36), (wo(s0), s0, .36), (e0, s0, .36), "b98f78")

    # Plaster and doors behind the south gallery, in front of the party wall.
    w = m.wall((e0, s0 - .15), (wo(s0), s0 - .15))
    for level, z in enumerate((.2, 5.3)):
        for s in (2.6, w.length / 2, w.length - 2.6):
            w.panel(s, z, .95, 2.4, MAROON, .03)
            w.panel(s, z + .1, .75, 2.2, PANE, .06)
    w.panel(w.length / 2, 0, w.length, tall, STUCCO, 0)

    def strip(a, b, c, d, z, drop=.18):
        """A flat gallery roof or floor with a face toward the court."""
        m.prism([a, b, c, d], z - drop, z, DECK, bottom=True)
    inner = [(e1, n1), (wi(n1), n1), (wi(s1), s1), (e1, s1)]
    north = ((e0, n0), (wo(n0), n0), (wi(n1), n1), (e1, n1))
    west = ((wi(n1), n1), (wo(n0), n0), (wo(s0), s0), (wi(s1), s1))
    south = ((e1, s1), (wi(s1), s1), (wo(s0), s0), (e0, s0))
    east = ((e0, n0), (e1, n1), (e1, s1), (e0, s0))
    for z, parts in ((5.25, (north, west, south, east)), (low, (north, west, south, east)),
                     (tall, (south, east))):
        for p in parts:
            strip(*p, z)
    for k, (a, b) in enumerate(zip(inner, inner[1:] + inner[:1])):
        top = low if k in (0, 1) else tall
        n = 3 if k in (0, 2) else 7
        for i in range(n):
            t = i / n
            x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
            m.box(x, y, 0, .18, .18, top - .18, STUCCO, top=False, bottom=False)
        for z in (5.25,) + ((low,) if k in (2, 3) else ()):
            m.beam((*a, z + .95), (*b, z + .95), .05, STUCCO, 4)
            if m.detail:
                m.beam((*a, z + .5), (*b, z + .5), .03, STUCCO, 4)
    m.light(-2.2, 5, 3.2, 6, "ffc98d")


def roof(m):
    # Stair or lift head measured on the Main Street range.
    m.box(8.8, 4.6, 13.35, 3.1, 3.5, 2.3, DECK)
    m.box(8.8, 4.6, 15.6, 3.3, 3.7, .1, ROOF)
    w = m.wall((WEST1 - .1, BACK), (EAST, BACK))
    m.quad(w.pt(0, 0), w.pt(w.length, 0), w.pt(w.length, 14.1), w.pt(0, 14.1), BRICK)
    w.box(w.length / 2, 14.0, w.length, .3, .14, COPING, -.15)
    for a, b in ((EAST + .15, -7.6), (5.9, WEST1 - .4)):
        m.quad((a, BACK - .3, 13.2), (b, BACK - .3, 13.2), (b, BACK - .3, 14.05), (a, BACK - .3, 14.05), BRICK)
    if m.detail:
        for x, y in ((-10.6, -12.5), (-10.4, -3), (-10.7, 6.5), (-4, -11), (2.6, -12.4), (7.6, -10.5),
                     (6.4, -3.2), (10.8, 11.2), (8.0, 13.5)):
            m.column(x, y, 13.2, .13, .85, metal("9aa19f"), 6)


def corner_piers(m):
    for x, y in ((EAST + .42, FRONT + .42), (WEST0 - .42, FRONT + .42), (WEST1 - .5, BACK - .5)):
        m.box(x, y, CORNICE, .85, .85, 1.3, STUCCO)
        m.box(x, y, CORNICE + 1.3, 1.02, 1.02, .16, TRIM)


def build(m):
    front = m.wall((EAST, FRONT), (WEST0, FRONT))
    main = m.wall((WEST0, FRONT), (WEST1, BACK))
    # Occupied rooms are illustrative and shared by both levels of detail.
    street_front(m, front, 10, None, ((2, 5, 6), (1, 7), (4, 8)))
    street_front(m, main, 13, 6, ((1, 6, 9), (3, 6, 10), (0, 5, 11)))
    band(m, 4.5, .2, .1, TRIM)
    band(m, 4.7, .3, .32, TRIM, bottom=True)
    band(m, 8.85, .2, .1, TRIM)
    band(m, 9.05, .25, .3, TRIM, bottom=True)
    band(m, 12.72, .85, .05, STUCCO)
    band(m, 13.55, .2, .72, TRIM, bottom=True)
    band(m, 13.75, .25, .95, TRIM, bottom=True)
    signs = ((front, front.length / 2, 2.9, plaza_shape(m)), (main, main.length / 2 + .2, 4.95, main_shape(m)))
    for w, s, half, shape in signs:
        gable(m, w, s, half, shape)
        parapet(m, w, True, (s, half))
    corner_piers(m)
    sanchez(m)
    court(m)
    roof(m)
    # Ground lights graze the piers on both street fronts.
    for w, n in ((front, 4), (main, 5)):
        for i in range(n):
            m.light(*w.xy(w.length * (i + .5) / n, .8), 1.2, 4.2, "ffc68a")
