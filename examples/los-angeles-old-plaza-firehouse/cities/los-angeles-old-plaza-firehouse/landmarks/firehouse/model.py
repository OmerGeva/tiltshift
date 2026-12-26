"""Old Plaza Firehouse, 1884, on the south side of Los Angeles Plaza.

The origin is mid-plan at the level of the front sidewalk. The engine doors
face the plaza on the negative Y side, Los Angeles Street runs along negative
X, and the lower neighbor adjoins on positive X. Heights, wall lines and the
tapering plan follow the 2023 federal lidar.
"""
from math import cos, pi, sin

from art import brick, glass, metal, rectangle, shingle, warm, washed

PLACE = dict(
    name="Old Plaza Firehouse",
    at=[-118.23886616, 34.05596576],
    angle=149.32,
    group="attraction",
    view=[-.6, -3, 7.2, 20.75, 62, 244],
    detail=60,
    replace=[[[-4.7, -9.05], [3.9, -9.05], [3.9, 9.45], [-2.84, 9.45]]],
    lot=dict(ground=[[-5.75, -10.1], [3.98, -10.1], [3.98, 10.4], [-3.8, 10.4]], surface="plaza"),
)

BRICK = brick("a26553")
SHADE = brick("7d4a3f")
ARCH = brick("8c5143")
COPING = brick("8a5045")
GREEN = "28594f"
DEEP = "1d443d"
WHITE = washed("efece2")
CREAM = washed("e6dcbd")
DECK = "c3c6c4"
SHAKE = shingle("6f5847")
SHAKE_DARK = shingle("5c493c")
PANE = glass("35434a")
LAMP = warm("3f4b4e")                # dark by day, a lit room at night
IRON = metal("3a3d3e")

FRONT, BACK, EAST = -9.05, 9.45, 3.9
MID = -.4                            # axis of the engine door and the tower
THICK = .34


def west(y):
    """The street wall runs at a slight angle, so the plan narrows behind."""
    return -4.7 + (y - FRONT) * 1.86 / 18.5


def deck(y):
    return 10.72 - (y - FRONT) * .042


def arc(s, z, w, rise, n):
    """Points of a segmental head, right to left, with its crown at z + rise."""
    r = (w * w / 4 + rise * rise) / (2 * rise)
    half = []
    for i in range(n + 1):
        u = w / 2 - w * i / n
        half.append((s + u, z + rise - r + (r * r - u * u) ** .5))
    return half


def pierced(m, w, top, holes, deep=.16):
    """A brick wall with real segmental-headed openings. Holes are s, z, width, height, rise."""
    n = 6 if m.detail else 3
    cuts = sorted({0, w.length, *[s + d * b / 2 for s, _, b, _, _ in holes for d in (-1, 1)]})
    for a, b in zip(cuts, cuts[1:]):
        at = 0
        mine = sorted((z, z + h) for s, z, wide, h, _ in holes if s - wide / 2 < (a + b) / 2 < s + wide / 2)
        for low, high in mine + [(top, top)]:
            if low > at + .001:
                m.quad(w.pt(a, at), w.pt(b, at), w.pt(b, low), w.pt(a, low), BRICK)
            at = high
    for s, z, wide, h, rise in holes:
        l, r, crown, spring = s - wide / 2, s + wide / 2, z + h, z + h - rise
        head = arc(s, spring, wide, rise, n)
        for (a, za), (b, zb) in zip(head, head[1:]):
            m.quad(w.pt(b, zb), w.pt(a, za), w.pt(a, crown), w.pt(b, crown), BRICK)
            m.quad(w.pt(b, zb, -deep), w.pt(a, za, -deep), w.pt(a, za), w.pt(b, zb), SHADE)
        m.quad(w.pt(l, z), w.pt(l, z, -deep), w.pt(l, spring, -deep), w.pt(l, spring), SHADE)
        m.quad(w.pt(r, z, -deep), w.pt(r, z), w.pt(r, spring), w.pt(r, spring, -deep), SHADE)
        m.quad(w.pt(l, z), w.pt(r, z), w.pt(r, z, -deep), w.pt(l, z, -deep), SHADE)
        if m.detail:                 # a course of upright brick over the head
            t = .24
            wider = arc(s, spring + t * .8, wide + 2 * t, rise + .02, n)
            for (a, za), (b, zb), (c, zc), (d, zd) in zip(head, head[1:], wider, wider[1:]):
                m.quad(w.pt(b, zb, .025), w.pt(a, za, .025), w.pt(c, zc, .025), w.pt(d, zd, .025), ARCH)


def infill(m, w, hole, tint, out):
    s, z, wide, h, rise = hole
    head = arc(s, z + h - rise, wide, rise, 6 if m.detail else 3)
    m.quad(w.pt(s - wide / 2, z, out), w.pt(s + wide / 2, z, out),
           w.pt(*head[0], out), w.pt(*head[-1], out), tint)
    for a, b in zip(head[1:-1], head[2:]):
        m.tri(w.pt(*head[0], out), w.pt(*a, out), w.pt(*b, out), tint)


def sash(m, w, hole, lit=False):
    """Two tall sashes in a green frame."""
    s, z, wide, h, rise = hole
    infill(m, w, hole, GREEN, -.14)
    pane = LAMP if lit else PANE
    tall = h - rise - .16
    for low in (z + .1, z + .13 + tall / 2):
        w.panel(s, low, wide - .2, tall / 2 - .07, pane, -.11)
        if m.detail:
            w.panel(s, low, .045, tall / 2 - .07, GREEN, -.09)
    if m.detail:
        w.box(s, z - .1, wide + .22, .2, .1, GREEN, .03)


def door(m, w, hole, panels):
    s, z, wide, h, rise = hole
    infill(m, w, hole, DEEP, -.14)
    w.panel(s, z + .04, wide - .12, 2.25, GREEN, -.11)
    w.panel(s, z + 2.4, wide - .16, h - rise - 2.45, PANE, -.11)
    if panels and m.detail:
        for u in (-.17, .17):
            w.panel(s + u, z + .2, .22, .6, DEEP, -.09)
            w.panel(s + u, z + .95, .22, 1.2, DEEP, -.09)


def engine_door(m, w, hole):
    """Four folding leaves under a blank arched board."""
    s, z, wide, h, rise = hole
    infill(m, w, hole, CREAM, -.13)
    tall = h - rise
    w.panel(s, z, wide, tall, GREEN, -.12)
    w.panel(s, z + tall - .06, wide, .12, DEEP, -.07)
    leaf = wide / 4
    for i in range(4):
        c = s + (i - 1.5) * leaf
        if m.detail:
            for low, high in ((.12, .95), (1.1, 2.12), (2.27, tall - .2)):
                w.panel(c, z + low, leaf - .2, high - low, "33695d", -.1)
        if i in (1, 2):
            w.panel(c, z + 1.15, leaf - .3, .92, PANE, -.08)
    if m.detail:
        for i in range(1, 4):
            w.panel(s + (i - 2) * leaf, z, .035, tall, DEEP, -.09)


def front(m):
    a, b = (west(FRONT), FRONT), (EAST, FRONT)
    w = m.wall(a, b)
    at = lambda x: x + 4.7
    engine = (at(MID), 0, 3.5, 3.95, .55)
    low = (at(-3.65), .75, .92, 2.45, .16)
    side = (at(2.95), 0, .9, 2.95, .14)
    left = (at(-2.85), 5.5, 1.05, 2.5, .16)
    right = (at(2.05), 5.5, 1.05, 2.5, .16)
    porch = (at(MID), 5.02, .95, 2.95, .14)
    pierced(m, w, 9.9, [engine, low, side, left, right, porch])
    engine_door(m, w, engine)
    door(m, w, side, True)
    door(m, w, porch, True)
    sash(m, w, low)
    sash(m, w, left, True)
    sash(m, w, right)
    arcade(m, w)
    balcony(m)
    tower(m)


def arcade(m, w):
    """Sixteen small arches under the coping. The middle six step up with the parapet."""
    pitch, out = w.length / 16, .11
    n = 6
    for first, count, rise, top in ((0, 5, 0, 11.15), (5, 6, .27, None), (11, 5, 0, 11.15)):
        a, b = first * pitch, (first + count) * pitch
        base, spring = 9.95 + rise, 10.42 + rise
        crown = spring + .22
        high = 11.15
        m.quad(w.pt(a, crown, out), w.pt(b, crown, out), w.pt(b, high, out), w.pt(a, high, out), BRICK)
        if not m.detail:
            m.quad(w.pt(a, base), w.pt(b, base), w.pt(b, crown, out), w.pt(a, crown, out), BRICK)
            for i in range(count):
                w.panel(a + (i + .5) * pitch, base + .2, .3, .42, SHADE, .115)
            continue
        for i in range(count):
            c, r = a + (i + .5) * pitch, .17
            for l, q in ((c - pitch / 2, c - r), (c + r, c + pitch / 2)):
                m.quad(w.pt(l, base + .1, out), w.pt(q, base + .1, out), w.pt(q, crown, out), w.pt(l, crown, out), BRICK)
                m.quad(w.pt(l, base - .12), w.pt(q, base - .12), w.pt(q, base + .1, out), w.pt(l, base + .1, out), SHADE)
            for d in (-r, r):
                p = [w.pt(c + d, base + .1, out), w.pt(c + d, base + .1), w.pt(c + d, spring), w.pt(c + d, spring, out)]
                m.quad(*(p if d < 0 else p[::-1]), SHADE)
            curve = [(c + r * cos(pi * k / n), spring + r * sin(pi * k / n)) for k in range(n + 1)]
            for (u, zu), (v, zv) in zip(curve, curve[1:]):
                m.quad(w.pt(v, zv, out), w.pt(u, zu, out), w.pt(u, crown, out), w.pt(v, crown, out), BRICK)
                m.quad(w.pt(v, zv), w.pt(u, zu), w.pt(u, zu, out), w.pt(v, zv, out), SHADE)
    # Wall behind the arches, then the solid parapet with its raised centre.
    x0, x1 = west(FRONT), EAST
    m.quad((x0, FRONT, 9.9), (x1, FRONT, 9.9), (x1, FRONT, 11), (x0, FRONT, 11), ARCH)
    y0, y1 = FRONT - out, FRONT + THICK
    m.box((x0 + x1) / 2, (FRONT + .01 + y1) / 2, 10.4, x1 - x0, THICK - .01, .75, BRICK, top=False, bottom=False)
    for l, r, z in ((x0, MID - 2.35, 11.09), (MID + 2.35, x1, 11.09)):
        m.box((l + r) / 2, (y0 + y1) / 2, z, r - l + .06, y1 - y0 + .08, .09, COPING)
    m.box(MID, (y0 + y1) / 2, 11.09, 4.7, y1 - y0, .36, BRICK, bottom=False)
    m.box(MID, (y0 + y1) / 2, 11.43, 4.78, y1 - y0 + .08, .09, COPING)
    for x, sign in ((x0, -1), (x1, 1)):          # returns of the projecting band
        p = [(x, y0, 10.2), (x, FRONT, 10.0), (x, FRONT, 11.12), (x, y0, 11.12)]
        m.quad(*(p if sign > 0 else p[::-1]), BRICK)


def balcony(m):
    half, y0, y1 = 1.95, FRONT - 1.4, FRONT
    m.box(MID, (y0 + y1) / 2, 4.82, 2 * half, y1 - y0, .2, GREEN, top="8b8578")
    for x in (MID - half + .1, MID + half - .1):
        # Tapered brackets under the deck.
        p = [(y1, 4.3), (y0 + .15, 4.82), (y1, 4.82)]
        for d in (-.07, .07):
            q = [(x + d, y, z) for y, z in p]
            m.tri(*(q if d < 0 else q[::-1]), GREEN)
        m.quad((x - .07, y1, 4.3), (x - .07, y0 + .15, 4.82), (x + .07, y0 + .15, 4.82), (x + .07, y1, 4.3), DEEP)
        m.box(x, y0 + .1, 5.02, .14, .14, 2.62, GREEN, bottom=False)
        m.box(x, y1 - .06, 5.02, .1, .12, 3.1, GREEN, bottom=False)
        m.beam((x, y0 + .1, 7.55), (x, y1, 7.55), .055, GREEN, 4)
        m.beam((x, y0 + .1, 5.92), (x, y1, 5.92), .045, GREEN, 4)
        m.box(x, (y0 + y1) / 2, 5.25, .05, 1.2, .36, WHITE)
    m.box(MID, y0 + .1, 7.5, 2 * half, .13, .16, GREEN)
    m.box(MID, y0 + .1, 5.88, 2 * half, .1, .08, GREEN)
    m.box(MID, y0 + .1, 5.25, 2 * half - .3, .05, .36, WHITE)
    if m.detail:
        for x in (MID - .95, MID, MID + .95):       # looped uprights in the railing
            for d in (-.11, .11):
                m.box(x + d, y0 + .06, 5.06, .06, .06, .62, WHITE)
            hoop = [(x + .11 * cos(pi * i / 5), y0 + .06, 5.68 + .11 * sin(pi * i / 5)) for i in range(6)]
            m.rail(hoop, .035, WHITE, 4)
        for x, s in ((MID - half + .1, 1), (MID + half - .1, -1)):
            m.beam((x, y0 + .1, 7.05), (x + s * .4, y0 + .1, 7.5), .04, GREEN, 4)
            m.beam((x, y0 + .1, 7.05), (x, y0 + .5, 7.5), .04, GREEN, 4)
    # Shingled canopy, sloping out from the wall.
    x0, x1, out = MID - 2.3, MID + 2.3, FRONT - 1.82
    for d, tint in ((0, SHAKE_DARK), (-.1, GREEN)):
        p = [(x0, out, 7.66 + d), (x1, out, 7.66 + d), (x1, FRONT, 8.38 + d), (x0, FRONT, 8.38 + d)]
        m.quad(*(p if d == 0 else p[::-1]), tint)
    m.quad((x0, out, 7.56), (x1, out, 7.56), (x1, out, 7.66), (x0, out, 7.66), GREEN)
    m.quad((x0, FRONT, 8.28), (x0, out, 7.56), (x0, out, 7.66), (x0, FRONT, 8.38), GREEN)
    m.quad((x1, out, 7.56), (x1, FRONT, 8.28), (x1, FRONT, 8.38), (x1, out, 7.66), GREEN)


def tower(m):
    """Open bell tower, astride the front parapet, with a flared shingle spire."""
    cy = -8.7
    fy, by, half = cy - .85, cy + .85, .66
    for x in (MID - half, MID + half):
        m.box(x, fy, 9.95, .17, .17, 2.15, GREEN)
        m.box(x, by, deck(by), .17, .17, 12.1 - deck(by), GREEN, bottom=False)
        m.box(x, (fy - .2 + FRONT) / 2, 9.95, .15, FRONT - fy + .2, .18, GREEN)
        curve = [(x, FRONT - .04, 9.12), (x, FRONT - .16, 9.5), (x, FRONT - .47, 9.95)]
        m.rail(curve if m.detail else curve[::2], .075, GREEN, 4)
        for i in range(3 if m.detail else 1):       # stepped brick corbel
            m.box(x, FRONT, 8.62 + i * .16, .3, .1 + .1 * i, .17 if m.detail else .5, SHADE)
    m.box(MID, fy, 9.98, 2 * half, .11, .15, GREEN)
    ring = rectangle(MID, cy, 2 * half + .17, 1.87)
    for (a, b), (c, d) in zip(ring, ring[1:] + ring[:1]):
        m.beam((a, b, 11.98), (c, d, 11.98), .08, GREEN, 4)
        if m.detail:                                # curved braces make a shallow arch
            for (p, q), (u, v) in (((a, b), (c, d)), ((c, d), (a, b))):
                t = .36
                m.beam((p, q, 11.35), (p + (u - p) * t * .4, q + (v - q) * t * .4, 11.72), .04, GREEN, 4)
                m.beam((p + (u - p) * t * .4, q + (v - q) * t * .4, 11.72),
                       (p + (u - p) * t, q + (v - q) * t, 11.95), .04, GREEN, 4)
    steps = [(1.4, 12.05), (1.14, 12.3), (.88, 12.62), (.68, 13.0), (.06, 14.85)]
    if not m.detail:
        steps = [steps[0], steps[2], steps[4]]
    m.quad(*[(x, y, 12.0) for x, y in rectangle(MID, cy, 2.8, 2.8)[::-1]], DEEP)
    m.sides(rectangle(MID, cy, 2.8, 2.8), 12.0, rectangle(MID, cy, 2.8, 2.8), 12.05, GREEN)
    for (r, z), (q, top) in zip(steps, steps[1:]):
        lower, upper = rectangle(MID, cy, 2 * r, 2 * r), rectangle(MID, cy, 2 * q, 2 * q)
        m.sides(lower, z, upper, top, SHAKE)
        if m.detail:
            for (a, b), (c, d) in zip(lower, upper):
                m.beam((a, b, z), (c, d, top), .035, SHAKE_DARK, 4)
    m.column(MID, cy, 14.8, .085, .14, WHITE, 6)
    m.beam((MID, cy, 14.9), (MID, cy, 18.0), .045 if m.detail else .06, WHITE, 5 if m.detail else 3)
    m.ellipsoid(MID, cy, 18.02, .18, .18, .18, CREAM, 10 if m.detail else 6, 6 if m.detail else 4)
    m.beam((MID, cy, 18.18), (MID, cy, 18.42), .03, IRON, 4)
    m.column(MID, cy, 18.4, .2, .05, IRON, 8 if m.detail else 5)
    m.column(MID, cy, 18.45, .12, .21, IRON, 8 if m.detail else 5, .05)


# Side parapets step down with the roof. Each run is y, y, height at both ends.
RUNS = [(-8.71, -7.85, 11.15, 11.15), (-7.85, -7.55, 11.15, 10.97), (-7.55, -7.2, 10.97, 10.9),
        (-7.2, -.75, 10.9, 10.88), (-.75, 5.85, 10.64, 10.62), (5.85, BACK, 10.36, 10.35)]


def parapets(m):
    for x, sign in ((west, -1), (lambda y: EAST, 1)):
        for y0, y1, z0, z1 in [(FRONT, -8.71, 11.12, 11.12)] + RUNS:
            o0, o1 = x(y0), x(y1)
            i0, i1 = o0 - sign * THICK, o1 - sign * THICK
            outer = [(o0, y0, 9.9), (o1, y1, 9.9), (o1, y1, z1), (o0, y0, z0)]
            m.quad(*(outer if sign > 0 else outer[::-1]), BRICK)
            if y0 == FRONT:
                continue
            inner = [(i1, y1, deck(y1) - .05), (i0, y0, deck(y0) - .05), (i0, y0, z0), (i1, y1, z1)]
            m.quad(*(inner if sign > 0 else inner[::-1]), SHADE)
            k0, k1 = o0 + sign * .04, o1 + sign * .04
            top = [(i0, y0, z0 + .03), (k0, y0, z0 + .03), (k1, y1, z1 + .03), (i1, y1, z1 + .03)]
            lip = [(k0, y0, z0 - .06), (k1, y1, z1 - .06), (k1, y1, z1 + .03), (k0, y0, z0 + .03)]
            m.quad(*(top if sign > 0 else top[::-1]), COPING)
            m.quad(*(lip if sign > 0 else lip[::-1]), COPING)
        for y, low, high in ((-.75, 10.6, 10.91), (5.85, 10.3, 10.65)):
            a, b = sorted((x(y) + sign * .04, x(y) - sign * THICK))
            m.quad((b, y, low), (a, y, low), (a, y, high), (b, y, high), COPING)
    a, b = west(BACK), EAST
    m.quad((b, BACK, 9.9), (a, BACK, 9.9), (a, BACK, 10.36), (b, BACK, 10.36), BRICK)
    m.box((a + b) / 2, BACK - THICK / 2, 9.85, b - a - 2 * THICK, THICK, .5, BRICK, bottom=False, top=COPING)


def roof(m):
    y0, y1 = FRONT + THICK, BACK - THICK
    m.quad((west(y0) + THICK, y0, deck(y0)), (EAST - THICK, y0, deck(y0)),
           (EAST - THICK, y1, deck(y1)), (west(y1) + THICK, y1, deck(y1)), DECK)
    m.box(-.95, -1.9, deck(-1.9) - .1, .95, .8, .28, "a9adab")
    m.box(1.93, 5.4, deck(5.4) - .1, 1.2, .5, .42, metal("aeb3b2"))
    if m.detail:
        m.column(1.93, 5.4, deck(5.4) + .3, .12, .16, IRON, 8)


def sides(m):
    # Los Angeles Street. Distances run from the rear corner to the front.
    w = m.wall((west(BACK), BACK), (west(FRONT), FRONT))
    upper = [(w.length - d, 5.45, .82, 2.5, .18) for d in (3.3, 6.8, 10.4, 14.0)]
    lower = [(w.length - 10.4, .75, .82, 2.45, .18), (w.length - 15.6, 0, .95, 2.75, .16)]
    pierced(m, w, 9.9, upper + lower)
    for i, hole in enumerate(upper):
        sash(m, w, hole, i in (0, 2))
    sash(m, w, lower[0], True)
    door(m, w, lower[1], True)
    m.quad((EAST, FRONT, 0), (EAST, BACK, 0), (EAST, BACK, 9.9), (EAST, FRONT, 9.9), BRICK)
    w = m.wall((EAST, BACK), (west(BACK), BACK))
    holes = [(1.9, 5.45, .85, 2.3, .16), (4.8, 5.45, .85, 2.3, .16), (4.8, 0, .95, 2.75, .16)]
    pierced(m, w, 9.9, holes)
    sash(m, w, holes[0])
    sash(m, w, holes[1], True)
    door(m, w, holes[2], True)


def build(m):
    front(m)
    sides(m)
    parapets(m)
    roof(m)
