"""Metropolitan United Church, 1872 tower and front, 1929 nave by J. Gibb Morton.

The origin is the middle of the nave rectangle in the City massing. The tower
and Queen Street are on the negative Y side. Plan and overall height are
surveyed. Heights between the ground and the spirelet tips are estimates.
"""
from math import asin, cos, pi, sin

from art import (ashlar, brick, circle, glass, metal, rectangle, shingle,
                 standing_seam, warm)

BODY = [(-11.41, -20.19), (11.25, -20.17), (11.25, 9.7), (16.85, 9.7), (16.85, 18.19),
        (12.28, 18.19), (12.28, 34.88), (10.36, 34.88), (10.36, 42.99), (4.6, 42.99),
        (4.6, 44.64), (-4.65, 44.63), (-4.65, 43.07), (-10.28, 43.06), (-10.28, 35.06),
        (-12.2, 35.06), (-12.2, 18.15), (-16.72, 18.14), (-16.72, 9.67), (-11.41, 9.67)]
PORCHES = [[(s * 11.0, -18.5), (s * 15.1, -18.5), (s * 15.1, -12.9), (s * 11.0, -12.9)] for s in (-1, 1)]
TOWER = [(-5.0, -20.19), (-5.0, -32.8), (5.56, -32.8), (5.56, -20.17)]      # with turrets, portal and steps

PLACE = dict(
    name="Metropolitan United Church",
    at=[-79.3766694, 43.6538517],
    angle=16.585,
    group="attraction",
    view=[0, -4, 19, 18.6, 60, 22],
    anchor=[.28, -23.4, 55.5],
    detail=70,
    replace=[BODY[:1] + TOWER + BODY[1:]] + PORCHES,
    lot=dict(ground=[[-16, -20.5], [-8, -33.6], [8.6, -33.6], [16.4, -20.5], [18, 8.5], [18, 19.4],
                     [13.6, 36], [11.6, 44.3], [5.8, 45.9], [-5.8, 45.9], [-11.6, 44.3], [-13.6, 36],
                     [-17.9, 19.4], [-17.9, 8.5]], surface="plaza"),
)

BRICK = brick("dcc592")
SHADE = brick("bda677")
STONE = ashlar("d3c8b1")
PALE = ashlar("dfd6c3")
BASE = ashlar("8d877c")
BAND = metal("3d4a47")
COPPER = metal("8ab5a3")
PATINA = metal("6fa08e")
SLATE = shingle("5d5e5b")
DECK = "a59f94"
PANE = glass("394653")
LAMP = warm("4a5058")
DARK = "2d2d2e"
LOUVRE = "cdbfae"
DOOR = "5e2a26"
UNIT = metal("bfc2c0")

XC, YC, HALF = .28, -23.45, 3.55        # tower axis and turret spacing
ROOF, RAIL = 11.4, 12.75                # aisle roof and balustrade
NAVE, EAVE, RIDGE = 8.09, 14.1, 23.1
CHOIR = 5.36
SLOPE = (RIDGE - EAVE) / NAVE
BAYS = [9.7 - 4.54 * (i + .5) for i in range(5)]   # north to south
LIT = {(-1, 0), (-1, 3), (1, 1), (1, 4)}


def pointed(width, h, rise, n):
    """Counterclockwise outline of a pointed opening, from its lower right."""
    a = width / 2
    r = (a * a + rise * rise) / (2 * a)
    end = asin(min(1, rise / r)) if rise <= r else pi / 2
    arc = [(a - r + r * cos(end * i / n), h - rise + r * sin(end * i / n)) for i in range(n)]
    return [(a, 0)] + arc + [(0, h)] + [(-x, z) for x, z in arc[::-1]] + [(-a, 0)]


def opening(m, w, s, z, width, h, paint, out=.05, rise=None, trim=.16, tint=STONE, lights=0, bars=0):
    """Glass, a raised stone surround and simple tracery."""
    rise = rise or width * .8
    n = 4 if m.detail else 2
    p = pointed(width, h, rise, n)
    q = pointed(width + 2 * trim, h + trim * 1.3, rise + trim * 1.3, n)
    if m.detail:
        for (a, b), (c, d) in zip(zip(p, p[1:]), zip(q, q[1:])):
            m.quad(*[w.pt(s + x, z + y, out + e) for (x, y), e in ((c, .09), (d, .09), (b, .09), (a, .09))], tint)
    elif trim:
        face(m, w, s, z, q, tint, out - .02)
        out += .05
    face(m, w, s, z, p, paint, out)
    if m.detail and lights:
        spring = h - rise
        t = .09 if width < 3 else .12
        for i in range(1, lights):
            x = -width / 2 + width * i / lights
            top = spring + rise * (1 - abs(2 * x / width)) * .93
            w.panel(s + x, z, t, top, tint, out + .05)
        for i in range(lights):
            x, a = -width / 2 + width * (i + .5) / lights, width / lights / 2
            for side in (-1, 1):
                line(m, w, (s + x + side * a, z + spring - .3), (s + x, z + spring + a * 1.1), t, tint, out + .06)
        for i in range(1, bars):
            w.panel(s, z + spring * i / bars, width, .05, DARK, out + .02)


def block(m, w, s, z, width, depth, h, tint, out=0, top=None):
    """A box on a wall. Its underside is never seen from the map."""
    m.box(*w.xy(s, out), z, width, depth, h, tint, w.angle, top, bottom=False)


def face(m, w, s, z, ring, paint, out):
    p = [w.pt(s + x, z + y, out) for x, y in ring]
    for a, b in zip(p[1:], p[2:]):
        m.tri(p[0], a, b, paint)


def line(m, w, a, b, t, tint, out):
    """A flat strip on a wall, between two points of (along, up)."""
    dx, dz = b[0] - a[0], b[1] - a[1]
    k = t / 2 / (dx * dx + dz * dz) ** .5
    u, v = -dz * k, dx * k
    p = [(a[0] - u, a[1] - v), (b[0] - u, b[1] - v), (b[0] + u, b[1] + v), (a[0] + u, a[1] + v)]
    m.quad(*[w.pt(*q, out) for q in p], tint)


def disk(m, w, s, z, r, paint, out, n=8):
    face(m, w, s, z, circle(0, 0, r, n if m.detail else 6, pi / 8), paint, out)


def foil(m, w, s, z, r, n, out):
    """A pierced roundel with n lobes."""
    disk(m, w, s, z, r * 1.22, STONE, out)
    if m.detail:
        for x, y in circle(0, 0, r * .55, n, pi / 2):
            disk(m, w, s + x, z + y, r * .42, DARK, out + .03, 6)
    disk(m, w, s, z, r * .6, DARK, out + .04)


def gable(m, y, thick, base, profile, tint, north=False):
    """An upright wall along X with a coped top. Profile runs west to east."""
    back, front = y + thick / 2, y - thick / 2
    for (a, za), (b, zb) in zip(profile, profile[1:]):
        if b > a:
            m.quad((a, front, base), (b, front, base), (b, front, zb), (a, front, za), tint)
            m.quad((b, back, base), (a, back, base), (a, back, za), (b, back, zb), tint)
        e = .1
        m.quad((a, front - e, za + .12), (b, front - e, zb + .12), (b, back + e, zb + .12), (a, back + e, za + .12), PALE)
        if b > a:
            for f, flip in ((front - e, 0), (back + e, 1)):
                p = [(a, f, za - .2), (b, f, zb - .2), (b, f, zb + .12), (a, f, za + .12)]
                m.quad(*(p[::-1] if flip else p), PALE)
    for x, z, flip in ((profile[0][0], profile[0][1], 0), (profile[-1][0], profile[-1][1], 1)):
        p = [(x, back, base), (x, front, base), (x, front, z), (x, back, z)]
        m.quad(*(p[::-1] if flip else p), tint)


def turret(m, x, y, z0, top, r, cap=1.7):
    """Small octagonal turret with a stone lantern and a blunt cap."""
    m.column(x, y, z0, r, top - z0, BRICK, 8 if m.detail else 6, cap=False, phase=pi / 8 if m.detail else 0)
    if not m.detail:
        m.column(x, y, top, r * .95, 1.6, STONE, 6, cap=False)
        m.column(x, y, top + 1.6, r * .9, cap + .08, PALE, 6, .12, cap=False)
        return
    m.column(x, y, top, r + .12, .25, STONE, 8, phase=pi / 8)
    m.column(x, y, top + .25, r * .82, 1.25, STONE, 8, cap=False, phase=pi / 8)
    m.column(x, y, top + 1.5, r * .95, .18, PALE, 8, phase=pi / 8)
    m.column(x, y, top + 1.68, r * .85, cap, PALE, 8, .12, phase=pi / 8)


def buttress(m, w, s, top=RAIL + .3, deep=.95):
    """Two weathered steps, then a pier through the balustrade."""
    if not m.detail:
        block(m, w, s, 0, .9, deep * 1.7, 7.4, BRICK, top=STONE)
        block(m, w, s, 7.4, .7, deep * .9, top - 7.4, STONE)
        return
    block(m, w, s, 0, .95, deep * 2, 5.6, BRICK, top=STONE)
    block(m, w, s, 5.6, .8, deep * 1.2, 4.6, BRICK, top=STONE)
    block(m, w, s, 10.2, .62, .5, top - 10.2, STONE, top=PALE)
    if m.detail:
        block(m, w, s, 0, 1.05, deep * 2 + .12, .9, BASE, top=STONE)
        for z, d in ((5.6, deep), (10.2, deep * .6)):
            p = [w.pt(s - .42, z, d), w.pt(s + .42, z, d), w.pt(s + .42, z + .6, .1), w.pt(s - .42, z + .6, .1)]
            m.quad(*p, PALE)


def balustrade(m, w):
    if not m.detail:
        block(m, w, w.length / 2, ROOF - .1, w.length, .3, RAIL - ROOF + .07, STONE, -.1, top=COPPER)
        return
    n = max(1, round(w.length / 1.5))
    block(m, w, w.length / 2, ROOF - .3, w.length, .42, .45, STONE, -.1)
    block(m, w, w.length / 2, ROOF + .15, w.length, .2, .95, STONE, -.12, top=False)
    block(m, w, w.length / 2, RAIL - .25, w.length, .42, .22, PALE, -.1, top=COPPER)
    if m.detail:
        for i in range(n):
            for d in (-.33, .33):
                w.panel((i + .5) * w.length / n + d * w.length / n / 1.5, ROOF + .3, .42, .62, "8f8778", .02)


def body(m):
    m.prism(BODY, 0, ROOF, BRICK, DECK)
    walls = m.walls(BODY)
    for i, w in enumerate(walls):
        if i:
            balustrade(m, w)
        if not m.detail:
            w.panel(w.length / 2, 0, w.length, .9, BASE, .05)
        else:
            block(m, w, w.length / 2, 0, w.length, .24, .9, BASE, top=STONE)
            block(m, w, w.length / 2, 2.55, w.length, .16, .18, STONE)
    for side, w in ((1, walls[1]), (-1, walls[-1])):
        along = (lambda y: y + 20.17) if side > 0 else (lambda y: 9.67 - y)
        for i, y in enumerate(BAYS):
            opening(m, w, along(y), 3.1, 2.35, 7.1, LAMP if (side, i) in LIT else PANE,
                    rise=1.5, trim=.24, lights=3, bars=4)
            buttress(m, w, along(y - 2.27))
    # Chancel sides, then the north wall in three planes.
    for side, w in ((1, walls[5]), (-1, walls[15])):
        for k in range(3):
            s = w.length * (k + .5) / 3
            opening(m, w, s, 3.1, 2.1, 6.9, LAMP if k == 1 and side < 0 else PANE,
                    rise=1.3, trim=.22, lights=3, bars=4)
            if k:
                buttress(m, w, w.length * k / 3)
        buttress(m, w, .5 if side < 0 else w.length - .5)
    for i in (7, 17 - 4):
        w = walls[i]
        opening(m, w, w.length / 2, 3.4, 1.9, 6.4, PANE, rise=1.2, trim=.2, lights=2, bars=3)
    for i in (8, 12):
        w = walls[i]
        opening(m, w, w.length / 2, 5.2, 2.4, 4.9, PANE, rise=1.6, trim=.2, lights=3, bars=2)
        opening(m, w, w.length / 2, .2, 1.8, 3.3, DOOR, rise=.8, trim=.22)
    w = walls[10]
    for k in range(3):
        opening(m, w, w.length * (k + .5) / 3, 3.2, 1.7, 6.8, LAMP if k == 1 else PANE,
                rise=1.1, trim=.2, lights=2, bars=4)
        if k:
            buttress(m, w, w.length * k / 3, deep=.6)
    for x, y in ((4.6, 44.64), (-4.65, 44.63), (10.36, 42.99), (-10.28, 43.06)):
        m.box(x, y, 0, 1.15, 1.15, RAIL + .5, BRICK, top=PALE)


def transept(m, side):
    x = 16.85 if side > 0 else -16.72
    a, b = (9.7, 18.19) if side > 0 else (18.14, 9.67)
    w = m.wall((x, a), (x, b))
    s = w.length / 2
    # The gabled front stands a little proud of the flat-roofed arm.
    for u, v, zu, zv in ((-2.75, 0, 13.2, 16.3), (0, 2.75, 16.3, 13.2)):
        m.quad(w.pt(s + u, 0, .3), w.pt(s + v, 0, .3), w.pt(s + v, zv, .3), w.pt(s + u, zu, .3), BRICK)
        m.quad(w.pt(s + v, ROOF, -.35), w.pt(s + u, ROOF, -.35), w.pt(s + u, zu, -.35), w.pt(s + v, zv, -.35), BRICK)
        m.quad(w.pt(s + u, zu, .42), w.pt(s + v, zv, .42), w.pt(s + v, zv, -.45), w.pt(s + u, zu, -.45), PALE)
        line(m, w, (s + u, zu - .14), (s + v, zv - .14), .3, PALE, .42)
    for e in (-2.75, 2.75):
        p = [w.pt(s + e, 0, .3), w.pt(s + e, 0, -.35), w.pt(s + e, 13.2, -.35), w.pt(s + e, 13.2, .3)]
        m.quad(*(p if e > 0 else p[::-1]), BRICK)
        block(m, w, s + e, 0, 1.0, 2.3, 7.2, BRICK, top=STONE)
        block(m, w, s + e, 7.2, .85, 1.5, 5.2, BRICK, top=STONE)
        block(m, w, s + e, 12.4, .75, .9, 1.4, STONE, top=PALE)
    opening(m, w, s, 2.9, 3.5, 9.6, LAMP if side > 0 else PANE, out=.36, rise=2.2, trim=.3, lights=4, bars=5)
    for y in (9.7, 18.17):
        turret(m, side * 16.7, y, 0, 12.7, .62, .9)
        turret(m, side * 12.0, y, ROOF, 14.3, .9, 1.1)
    # Side windows of the arm, facing south.
    q = m.wall((12.0, 9.7), (16.2, 9.7)) if side > 0 else m.wall((-16.2, 9.67), (-12.0, 9.67))
    opening(m, q, 2.1, 3.6, 1.1, 5.6, PANE, trim=.16)


def porch(m, side):
    """Two-storey side entrance beside the front corner."""
    x0, x1, y0, y1 = 11.2, 14.9, -18.3, -13.1
    ring = rectangle(side * (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0)
    m.prism(ring, 0, 7.6, BRICK, cap=False)
    ya, yb, mid = y0 - .2, y1 + .2, (y0 + y1) / 2
    xo, xi = side * (x1 + .2), side * x0
    for y, flip in ((ya, side < 0), (yb, side > 0)):
        p = [(xi, y, 7.6), (xo, y, 7.6), (side * (x1 - 1.3), mid, 9.9), (xi, mid, 9.9)]
        m.quad(*(p[::-1] if flip else p), SLATE)
    p = [(xo, ya, 7.6), (xo, yb, 7.6), (side * (x1 - 1.3), mid, 9.9)]
    m.tri(*(p if side > 0 else p[::-1]), SLATE)
    m.box(side * (x0 + x1 + .2) / 2, mid, 7.35, x1 - x0 + .2, y1 - y0 + .4, .26, PATINA, top=False)
    w = m.wall((side * x1, y0 if side > 0 else y1), (side * x1, y1 if side > 0 else y0))
    s = w.length / 2
    block(m, w, s, 0, w.length + .2, .3, .9, BASE, top=STONE)
    opening(m, w, s, .25, 2.3, 3.7, DOOR, out=.18, rise=1.2, trim=.32)
    if m.detail:
        w.panel(s, .25, .08, 2.9, DARK, .24)
        w.panel(s, 2.75, 2.2, .1, STONE, .25)
    opening(m, w, s, 4.7, 1.5, 2.4, LAMP, rise=1.1, trim=.2, lights=2)
    for e in (.35, w.length - .35):
        block(m, w, e, 0, .8, 1.5, 4.4, BRICK, top=STONE)
        block(m, w, e, 4.4, .7, .8, 2.2, BRICK, top=STONE)
    m.light(*w.xy(s, 1.0), 3.2, 4.5, "ffc98a")


def side_entry(m):
    """Low gabled vestibule on the parking side."""
    y, x0, x1 = -3.9, -11.3, -15.6
    m.box((x0 + x1) / 2, y, 0, x0 - x1, 3.6, 2.7, BRICK, top=False)
    for d in (-1, 1):
        p = [(x0, y + d * 2, 2.55), (x1 - .25, y + d * 2, 2.55), (x1 - .25, y, 4.5), (x0, y, 4.5)]
        m.quad(*(p if d > 0 else p[::-1]), SLATE)
    m.tri((x1, y + 1.8, 2.7), (x1, y - 1.8, 2.7), (x1, y, 4.4), BRICK)
    w = m.wall((x1, y + 1.8), (x1, y - 1.8))
    opening(m, w, 1.8, .15, 1.6, 2.6, DOOR, rise=.6, trim=.18)


def roofs(m):
    south, step, north = -19.9, 20.18, 34.5
    low = RIDGE - CHOIR * SLOPE
    for d in (-1, 1):
        for x, za, a, b in ((NAVE, EAVE, south, step), (CHOIR, low, step, north)):
            p = [(d * (x + .15), a, za - .15), (d * (x + .15), b, za - .15), (0, b, RIDGE), (0, a, RIDGE)]
            m.quad(*(p if d > 0 else p[::-1]), SLATE)
            p = [(d * x, a, ROOF), (d * x, b, ROOF), (d * x, b, za), (d * x, a, za)]
            m.quad(*(p if d > 0 else p[::-1]), BRICK)
            m.box(d * (x + .1), (a + b) / 2, za - .3, .24, b - a, .2, PATINA)
        # Return wall where the choir roof narrows.
        p = [(d * CHOIR, step, ROOF), (d * NAVE, step, ROOF), (d * NAVE, step, EAVE), (d * CHOIR, step, low)]
        m.quad(*(p[::-1] if d > 0 else p), BRICK)
        if m.detail:
            w = m.wall((NAVE, south), (NAVE, step)) if d > 0 else m.wall((-NAVE, step), (-NAVE, south))
            for i in range(8):
                s = w.length * (i + .5) / 8
                w.panel(s, ROOF + .75, 2.3, 1.2, PANE, .05)
                w.panel(s, ROOF + .75, .1, 1.2, STONE, .08)
                block(m, w, w.length * i / 8 + .15, ROOF, .5, .3, 2.3, STONE)
    m.beam((0, south, RIDGE), (0, north, RIDGE), .13, COPPER, 4)
    # South front with level shoulders, then the north gable over the choir.
    up = lambda x: RIDGE + .65 - abs(x) * SLOPE
    gable(m, -20.0, .7, 0, [(-10.7, 14.2), (-8.7, 14.2), (-8.7, 15.1), (-7.8, up(7.8)), (0, up(0)),
                            (7.8, up(7.8)), (8.7, 15.1), (8.7, 14.2), (10.7, 14.2)], BRICK)
    gable(m, 34.6, .6, ROOF, [(-CHOIR - .3, up(CHOIR)), (0, up(0) + .3), (CHOIR + .3, up(CHOIR))], BRICK)
    m.column(0, 34.6, RIDGE + .9, .28, .5, STONE, 6, cap=False)
    m.column(0, 34.6, RIDGE + 1.4, .2, 1.0, PALE, 6, .04)
    w = m.wall((CHOIR, 34.9), (-CHOIR, 34.9))
    opening(m, w, CHOIR, 12.6, 4.4, 7.4, LAMP, rise=3.2, trim=.3, lights=5, bars=3)
    for x in (-1, 1):
        turret(m, x * (CHOIR + .35), 34.6, ROOF, 17.4, .62, 1.0)
        turret(m, x * 10.75, -20.0, 0, 14.8, .98, 1.8)
    # Chimney midway across the surveyed west aisle, where the roof narrows. Plant by eye.
    m.column(-10.15, 20.18, ROOF, .95, 6.6, STONE, 8, .85, cap=DARK)
    m.column(-10.15, 20.18, ROOF + 6.0, 1.05, .3, PALE, 8)
    m.box(-2.2, 38.8, ROOF, 2.4, 3.2, 1.7, UNIT)
    m.box(1.0, 39.2, ROOF, 1.5, 1.6, 1.2, UNIT)
    m.box(0, 36.6, ROOF + .4, 8.6, .8, .8, UNIT)
    m.box(8.7, 22.0, ROOF + .3, .8, 4.6, .8, UNIT)
    m.box(7.6, 24.4, ROOF + .3, 2.6, .9, .9, UNIT)
    m.box(-9.4, 24.0, ROOF, 1.8, 2.0, 1.4, UNIT)


def louvres(m, w, s):
    """A tall belfry opening with scalloped boards, tracery and a gable."""
    z, width = 26.7, 1.72
    opening(m, w, s, z, width, 12.3, DARK, rise=1.55, trim=.17, tint=STONE)
    n = 10 if m.detail else 5
    for i in range(n):
        a = z + .15 + i * 9.0 / n
        h = 9.0 / n * .52
        if m.detail:
            for d in (-.43, .43):
                m.quad(w.pt(s + d - .36, a, .24), w.pt(s + d + .36, a, .24),
                       w.pt(s + d + .36, a + h, .08), w.pt(s + d - .36, a + h, .08), LOUVRE)
        else:
            w.panel(s, a, width - .12, h, LOUVRE, .16)
    w.panel(s, z, .15, 9.6, STONE, .3)
    if m.detail:
        for d in (-.43, .43):
            for e in (-1, 1):
                line(m, w, (s + d + e * .43, z + 9.3), (s + d, z + 10.0), .16, STONE, .28)
    foil(m, w, s, z + 10.85, .62, 5, .2)
    apex, foot = 42.5, 38.1
    p = [(s - 1.05, foot), (s, apex)], [(s + 1.05, foot), (s, apex)]
    m.tri(w.pt(s - .95, 40, .1), w.pt(s + .95, 40, .1), w.pt(s, apex, .1), BRICK)
    m.tri(w.pt(s + .95, 40, -.2), w.pt(s - .95, 40, -.2), w.pt(s, apex, -.2), BRICK)
    for a, b in p:
        m.beam(w.pt(*a, .2), w.pt(*b, .1), .13, PATINA, 4 if m.detail else 3)
    if m.detail:
        disk(m, w, s, 40.55, .36, SHADE, .14, 6)
        for x, y in circle(0, 0, .2, 3, pi / 2):
            disk(m, w, s + x, 40.55 + y, .16, DARK, .17, 6)


def spire(m, x, y):
    """Copper corner spirelet, up to the surveyed top."""
    m.column(x, y, 40.6, 1.55, 1.3, COPPER, 8, 1.02, cap=False, phase=pi / 8)
    m.column(x, y, 41.9, .98, 5.9, COPPER, 8, .82, cap=False, phase=pi / 8)
    m.column(x, y, 47.8, .92, .22, PATINA, 8, .76, cap=False, phase=pi / 8)
    m.column(x, y, 48.0, .78, 6.7, COPPER, 8, .03, phase=pi / 8)
    ring = circle(x, y, .92, 8, pi / 8)
    for i, w in enumerate(m.walls(ring)):
        if i % 2:
            a = w.length / 2
            m.tri(w.pt(0, 47.9, .06), w.pt(2 * a, 47.9, .06), w.pt(a, 49.9, -.12), PATINA)
            if m.detail:
                w.panel(a, 43.6, .26, 3.3, PATINA, .09)
    if m.detail:
        for u, v in circle(x, y, 1.05, 8, pi / 8)[::2]:
            m.column(u, v, 41.6, .13, 3.3, PATINA, 4, cap=False)
            m.column(u, v, 44.9, .15, 1.1, COPPER, 4, .02, cap=False)


def tower(m):
    ring = rectangle(XC, YC, 2 * HALF, 2 * HALF)
    m.prism(ring, 0, 40.4, BRICK, "5f6b66")
    levels = [(0, 14.5, 1.62), (14.5, 20.5, 1.54), (20.5, 26.2, 1.46), (26.2, 37.2, 1.38), (37.2, 40.6, 1.34)]
    for x, y in ring:
        if not m.detail:
            m.column(x, y, 0, 1.62, 40.6, BRICK, 8, 1.34, cap=False, phase=pi / 8)
        for a, b, r in levels:
            if not m.detail:
                m.column(x, y, b - .25, r + .13, .45, BAND, 8, r - .08, cap=False, phase=pi / 8)
                continue
            m.column(x, y, a, r, b - a, BRICK, 8, cap=False, phase=pi / 8)
            m.column(x, y, b - .22, r + .13, .4, BAND, 8, r + .02, phase=pi / 8)
        spire(m, x, y)
    for i, w in enumerate(m.walls(ring)):
        s = HALF
        for z in (20.5, 26.2):
            block(m, w, s, z - .2, 4.6, .42, .34, BAND)
        if i == 0:
            opening(m, w, s, 9.4, 3.1, 9.4, LAMP, rise=2.9, trim=.42, tint=SHADE, lights=4, bars=6)
        elif i != 2:
            for d in (-.95, .95):
                opening(m, w, s + d, 9.6, 1.05, 6.6, PANE, trim=.2, lights=2)
            foil(m, w, s, 18, .55, 6, .06)
        if m.detail and i != 2:
            for k in range(9):
                block(m, w, s - 2 + k * .5, 19.75, .26, .3, .55, SHADE)
        for k in range(5) if i != 2 else ():
            x = s - 1.8 + .9 * k
            if k % 2 == 0:
                opening(m, w, x, 21.2, .36, 3.3, PANE, out=.07, trim=.17 if m.detail else 0, tint=SHADE)
            elif m.detail:
                opening(m, w, x, 21.0, .5, 3.9, BRICK, out=.03, trim=.1, tint=SHADE)
        for d in (-1.12, 1.12):
            louvres(m, w, s + d)
        block(m, w, s, 26.3, .42, .5, 13.3, BRICK, top=PATINA)
        # Balustrade and the small spirelet between the gables.
        block(m, w, s, 41.75, 4.9, .3, .25, COPPER)
        if m.detail:
            block(m, w, s, 40.3, 4.9, .3, .25, COPPER)
            for k in range(15):
                block(m, w, s - 2.38 + k * .34, 40.5, .13, .13, 1.3, COPPER, top=False)
        else:
            w.panel(s, 40.5, 4.8, 1.3, PATINA, 0)
        block(m, w, s, 39.5, .62, .62, 5.0, COPPER, .12)
        x, y = w.xy(s, .12)
        m.column(x, y, 44.5, .46, .2, PATINA, 4, .36, cap=False, phase=w.angle + pi / 4)
        m.column(x, y, 44.7, .36, 4.2, COPPER, 4, .03, phase=w.angle + pi / 4)
    # Steel cross braces tie the four spirelets together.
    for d in (-1, 1):
        m.beam((XC - HALF, YC - d * HALF, 43.6), (XC + HALF, YC + d * HALF, 43.6), .13, UNIT, 4)
    if m.detail:
        w = m.walls(ring)[0]
        for z in (10.4, 16, 22.6, 29, 33.6, 38.4):       # stair slits, southeast turret
            w.panel(2 * HALF, z, .22, 1.1, DARK, 1.62 - (z - 10) * .008)


def entrance(m):
    """Gabled stone portal, twin doors and eight broad steps."""
    front, land, ledge = -28.9, 1.3, 7.6
    w = m.wall((XC - 5.1, front), (XC + 5.1, front))
    s, half, apex = 5.1, 3.9, 11.3
    for x, flip in ((XC - 5.1, 0), (XC + 5.1, 1)):
        p = [(x, -26.5, 0), (x, front, 0), (x, front, ledge), (x, -26.5, ledge)]
        m.quad(*(p[::-1] if flip else p), BRICK)
    for e in (-1, 1):
        # Lean-to copper beside the arch, and a low ridge that covers it.
        p = [(XC + e * 2.3, front, ledge), (XC + e * 5.1, front, ledge), (XC + e * 5.1, -26.8, 8.9), (XC + e * 2.3, -26.8, 8.9)]
        m.quad(*(p if e > 0 else p[::-1]), PATINA)
        p = [(XC + e * 2.7, front + .4, ledge), (XC + e * 2.7, -26.8, ledge), (XC, -26.8, 9.4), (XC, front + .4, 9.4)]
        m.quad(*(p if e > 0 else p[::-1]), "628a7c")
        block(m, w, s + e * 3.75, ledge - .15, 2.9, .3, .25, BAND)
    n = 7 if m.detail else 3
    orders = [pointed(6.1 - .62 * i, 7.35 - .42 * i, 4.2 - .3 * i, n) for i in range(4)]
    top = lambda x: max(ledge, apex - abs(x) * (apex - 5) / half)
    outer = orders[0]
    edge = [(x, land + z) for x, z in outer]
    m.quad(w.pt(0, 0), w.pt(s - 3.05, 0), w.pt(s - 3.05, ledge), w.pt(0, ledge), BRICK)
    m.quad(w.pt(s + 3.05, 0), w.pt(10.2, 0), w.pt(10.2, ledge), w.pt(s + 3.05, ledge), BRICK)
    for (a, za), (b, zb) in zip(edge, edge[1:]):
        if a > b:
            m.quad(w.pt(s + b, zb), w.pt(s + a, za), w.pt(s + a, top(a)), w.pt(s + b, top(b)), STONE)
    # Back of the free-standing gable above the ledge.
    m.tri(w.pt(s + 2.3, ledge, -.5), w.pt(s - 2.3, ledge, -.5), w.pt(s, apex, -.5), STONE)
    for k, (p, q) in enumerate(zip(orders, orders[1:])):
        for (a, b), (c, d) in zip(zip(p, p[1:]), zip(q, q[1:])):
            u, v = -.42 * k, -.42 * (k + 1)
            m.quad(w.pt(s + a[0], land + a[1], u), w.pt(s + b[0], land + b[1], u),
                   w.pt(s + d[0], land + d[1], v), w.pt(s + c[0], land + c[1], v), PALE if k % 2 else STONE)
        if m.detail:
            for e in (-1, 1):
                x, y = w.xy(s + e * (3.05 - .31 * (k + .7)), -.42 * k - .1)
                m.column(x, y, land, .11, 3.0, PALE, 6, cap=False)
                m.column(x, y, land + 3.0, .13, .3, STONE, 6, .22)
    deep = -1.26
    face(m, w, s, land, orders[3], PALE, deep)
    for d in (-1.0, 1.0):
        w.panel(s + d, land, 1.55, 2.75, DOOR, deep + .05)
        if m.detail:
            w.panel(s + d, land, .07, 2.75, DARK, deep + .08)
            for e in (-.38, .38):
                opening(m, w, s + d + e, land + 1.3, .36, 1.2, LAMP, out=deep + .08, trim=0)
    block(m, w, s, land, .3, .35, 2.95, STONE, deep + .15)
    foil(m, w, s, land + 4.55, .72, 8, deep + .06)
    for d in (-1.15, 1.15):
        foil(m, w, s + d, land + 3.6, .26, 4, deep + .06)
    for e in (-1, 1):
        a, b = w.pt(s + e * half, 5, .16), w.pt(s, apex + .1, .16)
        m.beam(a, b, .2, STONE, 4)
        if m.detail:
            for k in range(1, 7):                        # crockets
                t = k / 7
                m.column(*w.xy(s + e * half * (1 - t), .1), 5 + (apex - 5) * t + .1, .13, .36, PALE, 4, .2)
        m.box(XC + e * 4.75, front + .45, ledge, .55, .55, .5, PATINA)
        m.column(XC + e * 4.75, front + .45, ledge + .5, .36, 1.3, PATINA, 4, .02, phase=pi / 4)
    foil(m, w, s, 9.25, .5, 6, .06)
    m.column(XC, front - .05, apex, .14, .7, PALE, 6)
    m.column(XC, front - .05, apex + .7, .38, .3, PALE, 6, .14)
    m.column(XC, front - .05, apex + .95, .22, .65, PALE, 6, .04)
    # Landing, steps, side blocks and handrails.
    m.box(XC, front + .2, 0, 6.3, 2.6, land, STONE)
    for i in range(0, 8, 1 if m.detail else 2):
        m.box(XC, front - 1.1 - .17 * (i + 1), 0, 8.2 + .25 * i, .34 * (i + 1), land - .16 * (i + .5), PALE if i % 2 else STONE, bottom=False)
    m.box(XC - 5.9, front - .7, 0, 3.4, 1.4, 1.45, PALE)
    if m.detail:
        for x in (-2.5, 0, 2.5):
            a, b = (XC + x, front - 1.2, land), (XC + x, front - 3.7, .15)
            for p in (a, b):
                m.beam(p, (*p[:2], p[2] + .95), .035, DARK, 4)
            m.beam((*a[:2], a[2] + .95), (*b[:2], b[2] + .95), .04, DARK, 4)
    m.light(XC, front - .6, 4.2, 6.5, "ffc987")


def front_windows(m):
    w = m.wall((-11, -20.35), (11, -20.35))
    for x in (-7.35, 7.75):
        opening(m, w, 11 + x, 2.5, 2.4, 4.3, LAMP if x < 0 else PANE, rise=2.0, trim=.36, lights=3, bars=3)
    for a, b in ((0, 6.2), (16.4, 22)):
        block(m, w, (a + b) / 2, 7.9, b - a, .3, .22, BAND)
        block(m, w, (a + b) / 2, 0, b - a, .3, .9, BASE, top=STONE)


def build(m):
    body(m)
    for side in (-1, 1):
        transept(m, side)
        porch(m, side)
    side_entry(m)
    roofs(m)
    tower(m)
    entrance(m)
    front_windows(m)
