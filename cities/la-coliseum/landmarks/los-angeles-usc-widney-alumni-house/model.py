"""Widney Alumni House, 1880, the first building of the University of Southern California.

The origin is the middle of the square roof. Childs Way is on the negative Y
side. Roof forms and levels follow the federal lidar survey. Zero is the front pavement.
"""
from math import cos, pi, sin

from art import brick, glass, leaf, metal, pavers, shingle, warm

PLACE = dict(
    name="Widney Alumni House",
    at=[-118.28282859, 34.01951033],
    angle=-28.4,
    group="attraction",
    view=[0, -1, 5.8, 20.2, 60, 54],
    detail=60,
    replace=[[-7.62, -7.62, 7.62, 7.62]],
)

WHITE = "eeebe2"
TRIM = "f8f5ed"
GROOVE = "c9c7c0"
SOFFIT = "d5d2c9"
ROOF = shingle("a3a39e")
DECK = "b9b3a4"
WELL = "85847f"
BRICK = brick("9a5b4b")
COPING = "c2b5a2"
PATIO = pavers("a8705f")
HEDGE = leaf("5e7747")
PANE = glass("4b5a66")
LAMP = warm("4b5a66")            # the same glass by day, lit at night
IRON = metal("2d3033")
UNIT = metal("b7babb")

H = 7.62                         # wall face, half of a 50 ft square
E = 8.38                         # roof edge
EAVE = 10.9
K = 3.3                          # half width where the slopes meet the deck
CURB = 13.25
SLOPE = (CURB - EAVE) / (E - K)
BAYS = [-6.0, -3.02, 0, 3.02, 6.0]
LIT = {0: {(0, 1), (0, 4), (1, 2)}, 1: {(0, 0), (1, 3)},
       2: {(0, 3), (1, 1)}, 3: {(0, 2), (1, 4)}}


def sash(m, w, s, z, h, lit):
    """Tall two-over-two sash in a flat casing with a small hood."""
    w.panel(s, z - .12, 1.24, h + .4, TRIM, .06)
    w.panel(s, z, .84, h, LAMP if lit else PANE, .09)
    w.panel(s, z + h / 2 - .035, .84, .07, TRIM, .12)
    if m.detail:
        w.panel(s, z, .035, h, TRIM, .115)
        for t in (.25, .75):
            w.panel(s, z + h * t - .015, .84, .03, TRIM, .115)
        w.box(s, z + h + .24, 1.42, .26, .1, TRIM, .08)
        w.box(s, z - .2, 1.42, .28, .1, TRIM, .08)


def pediment(m, w):
    """Low gable on the eave line. Its roof dies into the main slope."""
    c, half, peak, face = w.length / 2, 2.7, 12.05, E - H
    back = E - (peak - EAVE) / SLOPE - H
    a, b, top = w.pt(c - half, EAVE, face), w.pt(c + half, EAVE, face), w.pt(c, peak, face)
    m.tri(a, b, top, WHITE)
    m.tri(a, top, w.pt(c, peak, back), ROOF)
    m.tri(b, w.pt(c, peak, back), top, ROOF)
    for s in (-1, 1):
        p = [w.pt(c + s * half, EAVE - .02, face + .06), w.pt(c + s * (half - .42), EAVE - .02, face + .06),
             w.pt(c, peak - .17, face + .06), w.pt(c, peak + .02, face + .06)]
        m.quad(*(p if s < 0 else p[::-1]), TRIM)
    if m.detail:
        n = 8
        for r, tint, out in ((.46, TRIM, .04), (.36, PANE, .07)):
            for i in range(n):
                m.tri(w.pt(c, 11.0, face + out),
                      w.pt(c + r * cos(pi * i / n), 11.0 + r * sin(pi * i / n), face + out),
                      w.pt(c + r * cos(pi * (i + 1) / n), 11.0 + r * sin(pi * (i + 1) / n), face + out), tint)


def dormer(m, w, s):
    """Small gabled dormer with a dark three-part opening."""
    r, half, low, plate, peak = 6.5, .62, 11.62, 12.62, 13.15
    face, back = r - H, 4.55 - H
    mid = (face + back) / 2
    w.box(s, low, 2 * half, face - back, plate - low, WHITE, mid, None)
    m.tri(w.pt(s - half, plate, face), w.pt(s + half, plate, face), w.pt(s, peak - .08, face), WHITE)
    end = E - (peak - EAVE) / SLOPE - H
    drip, edge = face + .16, half + .16
    fall = plate - .06
    for q in (-1, 1):
        p = [w.pt(s, peak, drip), w.pt(s, peak, end), w.pt(s + q * edge, fall, back), w.pt(s + q * edge, fall, drip)]
        m.quad(*(p if q < 0 else p[::-1]), ROOF)
        t = [w.pt(s + q * edge, fall - .13, drip + .01), w.pt(s, peak - .13, drip + .01),
             w.pt(s, peak, drip + .01), w.pt(s + q * edge, fall, drip + .01)]
        m.quad(*(t[::-1] if q > 0 else t), TRIM)
    w.panel(s, 11.86, .86, .66, PANE, face + .03)
    if m.detail:
        for d in (-.145, .145):
            w.panel(s + d, 11.86, .05, .66, TRIM, face + .05)


def entrance(m, w):
    c = w.length / 2
    w.panel(c, .8, 3.1, 5.0, TRIM, .07)
    w.panel(c, 4.95, 2.6, .55, WHITE, .1)          # plain sign panel
    for d in (-1.12, 1.12):
        w.panel(c + d, 1.5, .4, 2.55, LAMP, .1)
        w.box(c + d * 1.27, .8, .26, .24, 4.7, TRIM, .1)
    w.panel(c, .82, 1.55, 3.23, SOFFIT, .1)
    w.panel(c, 4.2, 2.6, .5, LAMP, .1)
    w.box(c, 5.78, 4.4, 1.0, .16, TRIM, .45)
    w.box(c, 5.94, 4.6, 1.15, .14, TRIM, .5)
    for d in (-1.45, 1.45):
        w.box(c + d, 5.1, .26, .62, .68, TRIM, .3)
    if m.detail:
        for d in (-.38, .38):
            w.panel(c + d, .95, .62, 1.05, WHITE, .125)
            w.arch(c + d, 2.2, .62, 1.72, WHITE, .125, 8)
        w.panel(c, .82, .03, 3.23, GROOVE, .13)
        w.box(c + .1, 1.85, .05, .08, .16, IRON, .15)
        for d in (-1.12, 1.12):
            for z in (2.1, 2.75, 3.4):
                w.panel(c + d, z, .4, .035, TRIM, .12)
    m.light(0, -H - 1, 4.6, 5, "ffc987")


def facade(m, k, a, b):
    w = m.wall(a, b)
    c, front = w.length / 2, k == 0
    w.box(c, 6.02, w.length + .1, .2, .17, TRIM, .06)
    w.box(c, 9.98 + .14, w.length + .08, .12, .44, TRIM, .04)
    for s in (.17, w.length - .17):
        w.box(s, .45, .38, .12, 9.7, TRIM, .05)
    if k in (0, 1):
        for d in (-1.6, 1.6):
            w.box(c + d, 6.19, .32, .1, 4.0, TRIM, .05)
    for i, x in enumerate(BAYS):
        if not (front and i == 2):
            sash(m, w, c + x, 1.75, 2.95, (0, i) in LIT[k])
        sash(m, w, c + x, 7.05, 2.7, (1, i) in LIT[k])
    if m.detail:
        for i in range(31):
            z = .75 + i * .305
            if abs(z - 6.1) > .14:
                w.panel(c, z, w.length - .7, .028, GROOVE, .012)
        for i in range(11):
            s = .25 + (w.length - .5) * i / 10
            w.box(s, 10.36, .16, .6, .22, TRIM, .3)
        for s in (.17, w.length - .17):
            w.box(s, 9.25, .5, .22, .16, TRIM, .08)
    for d in (-2.6, 2.6):
        dormer(m, w, c + d)
    if front:
        entrance(m, w)
    if k in (0, 1):
        pediment(m, w)


def square(r):
    return [(-r, -r), (r, -r), (r, r), (-r, r)]


def roof(m):
    m.prism(square(E), 10.58, EAVE, TRIM, cap=False)
    m.quad((-E, -E, 10.58), (-E, E, 10.58), (E, E, 10.58), (E, -E, 10.58), SOFFIT)
    m.prism(square(E), EAVE, CURB, ROOF, cap=False, roof=square(K))
    # Deck on the west, open equipment well on the east.
    x0, y0, x1, y1, floor = .35, -2.75, 2.65, 1.85, 11.75
    well = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.cap(square(K), CURB, DECK, [well[::-1]])
    m.sides(well[::-1], floor, well[::-1], CURB, WELL)
    m.cap(well, floor, WELL)
    m.box(-1.2, 0, CURB, 2.7, 5.4, .24, DECK, bottom=False)
    m.box(1.45, .7, floor, 1.4, 1.5, .85, UNIT, bottom=False)
    m.box(1.45, -1.55, floor, 1.4, 1.5, .6, UNIT, bottom=False)
    r = 3.15
    for x, y in square(r):
        m.box(x, y, CURB, .14, .14, 1.17, TRIM, bottom=False)
    for w in m.walls(square(r)):
        w.box(r, 14.22, 2 * r, .1, .08, TRIM)
        w.box(r, 13.4, 2 * r, .07, .07, TRIM)
        if m.detail:
            for i in range(1, 32):
                w.box(2 * r * i / 32, 13.46, .05, .05, .77, TRIM, 0, False)
        else:
            for i in range(1, 11):
                w.panel(2 * r * i / 11, 13.46, .14, .77, TRIM, 0)
                m.quad(*[w.pt(2 * r * i / 11 + d, z, -.02) for d, z in
                         ((.07, 13.46), (-.07, 13.46), (-.07, 14.23), (.07, 14.23))], TRIM)


def grounds(m):
    # Brick landing and steps between two planted beds.
    m.box(0, -9.75, 0, 4.3, 4.3, .8, PATIO, bottom=False)
    n = 5 if m.detail else 2
    for i in range(n):
        d = 1.5 * (n - i) / (n + 1)
        m.box(0, -11.9 - d / 2, 0, 4.3, d, .8 * (i + 1) / (n + 1), BRICK, bottom=False)
    for s in (-1, 1):
        m.box(s * 5.65, -12.2, 0, 6.1, .36, .82, BRICK, bottom=False)
        m.box(s * 5.65, -12.2, .82, 6.2, .46, .1, COPING, bottom=m.detail)
        m.box(s * 2.45, -12.65, 0, .62, .62, .95, BRICK, bottom=False)
        m.box(s * 2.45, -12.65, .95, .74, .74, .1, COPING, bottom=m.detail)
        m.box(s * 5.6, -9.85, 0, 6.2, 4.3, .4, leaf("6f7f50"), bottom=False)
        m.box(s * 5.6, -11.5, .4, 5.9, .8, .6, HEDGE, bottom=False)
        if m.detail:
            m.rail([(s * 1.35, -13.2, .95), (s * 1.35, -11.9, 1.7), (s * 1.35, -11.2, 1.7)], .03, IRON, 5)
            for y, z, top in ((-13.2, .05, .95), (-11.9, .8, 1.7), (-11.2, .8, 1.7)):
                m.beam((s * 1.35, y, z), (s * 1.35, y, top), .025, IRON, 5)
    m.tree(5.6, -11.0, .4, 10.6)


def build(m):
    m.prism(square(H), 0, 10.6, WHITE, cap=False)
    for k, (a, b) in enumerate(zip(square(H), square(H)[1:] + square(H)[:1])):
        facade(m, k, a, b)
    roof(m)
    grounds(m)
