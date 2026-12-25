"""Chhatrapati Shivaji Maharaj Vastu Sangrahalaya, George Wittet, 1914.

The origin is under the great dome. The garden front is on the negative Y side
and faces south-west. The east wing follows its pinned footprint. The 1914 block
continues the same line, with its sizes estimated from bays and proportions.
"""
from math import cos, pi, sin, sqrt, tau

from art import ashlar, circle, clay, glass, metal, rectangle, warm

EAST = [(54.5, -10.2), (86.0, -10.2), (86.0, -21.1), (96.8, -21.1), (96.8, 18.7), (54.5, 18.7)]

PLACE = dict(
    name="Chhatrapati Shivaji Maharaj Vastu Sangrahalaya",
    at=[72.832660, 18.926832],
    angle=-37.2,
    group="attraction",
    view=[27, -2, 9, 18.55, 58, 18],
    detail=70,
    replace=[
        [[-40.4, -10.4], [-11.2, -10.4], [-11.2, -15.2], [-5.6, -15.2], [-5.6, -20.4], [-3.4, -20.4],
         [-3.4, -25.6], [3.4, -25.6], [3.4, -20.4], [5.6, -20.4], [5.6, -15.2], [11.2, -15.2], [11.2, -10.4],
         [54.5, -10.4], [54.5, -3.5], [40.4, -3.5], [40.4, 10.5], [12.5, 10.5], [12.5, 22.5],
         [-12.5, 22.5], [-12.5, 10.5], [-40.4, 10.5]],
        [list(p) for p in EAST],
    ],
    lot=dict(ground=[[-42, -12], [-13, -12], [-13, -17], [-7, -17], [-7, -22], [-5, -22], [-5, -27],
                     [5, -27], [5, -22], [7, -22], [7, -17], [13, -17], [13, -12], [84.5, -12],
                     [84.5, -22.6], [98.3, -22.6], [98.3, 20.2], [53, 20.2], [53, -2], [42, -2],
                     [42, 12], [14, 12], [14, 24], [-14, 24], [-14, 12], [-42, 12]], surface="plaza"),
)

BASALT = ashlar("988a73")
DARK = ashlar("7d715e")
BUFF = ashlar("c6a877")
PALE = ashlar("b8ab92")
CREAM = "ded3ba"
SHADOW = "4b443b"
FLOOR = "a3988a"
SHELL = "e9e3d3"
BAND = "7fa3ad"
TERRACOTTA = "8e4b38"
TILE = clay("6d5a4e")
DECK = "938b7e"
RAIL = "d9d5c8"
PANE = glass("4a5357")
LAMP = warm("4a5357")

BAY = 4.85
BAYS = [11.1 + BAY * (i + .5) for i in range(5)]      # one side of the centre


def occupied(*key):
    """The same few rooms at both levels of detail."""
    n = 17
    for k in key:
        n = (n * 31 + int(k) * 7 + 5) % 101
    return n % 5 == 0


def curve(width, rise, n):
    """A two-centred pointed arch from the left springing to the right one."""
    r = (width * width / 4 + rise * rise) / width
    c = r - width / 2
    left = []
    for i in range(n + 1):
        x = -width / 2 * (1 - i / n)
        left.append((x, sqrt(max(0, r * r - (x - c) ** 2))))
    return left + [(-x, z) for x, z in left[-2::-1]]


def pointed(m, w, s, z, width, spring, rise, tint, out=.06):
    """A flat pointed panel, drawn as a fan."""
    pts = curve(width, rise, 5 if m.detail else 2)
    pts = [(-width / 2, 0)] + [(x, spring + h) for x, h in pts] + [(width / 2, 0)]
    base = w.pt(s, z, out)
    for (a, b), (c, d) in zip(pts, pts[1:]):
        m.tri(base, w.pt(s + c, z + d, out), w.pt(s + a, z + b, out), tint)


def pane(m, w, s, z, width, spring, rise, lamp=False, trim=.22, out=.05, bars=2):
    if m.detail:
        pointed(m, w, s, z - trim * .5, width + 2 * trim, spring + trim * .5, rise + trim, BUFF, out)
    pointed(m, w, s, z, width, spring, rise, LAMP if lamp else PANE, out + .05)
    if m.detail:
        for i in range(1, bars + 1):
            x = -width / 2 + width * i / (bars + 1)
            w.panel(s + x, z, .09, spring + rise * .45, CREAM, out + .09)
        w.panel(s, z + spring - .06, width, .1, CREAM, out + .1)


def arcade(m, w, centres, z0, z1, width, spring, rise, tint, trim=BUFF, deep=1.0):
    """A row of open pointed arches. The distant version keeps dark panels."""
    if not m.detail:
        w.panel(w.length / 2, z0, w.length, z1 - z0, tint, 0)
        for s in centres:
            pointed(m, w, s, z0, width, spring, rise, SHADOW)
        return
    cuts = [0] + [e for s in centres for e in (s - width / 2, s + width / 2)] + [w.length]
    for a, b in zip(cuts[::2], cuts[1::2]):
        if b - a > .01:
            w.panel((a + b) / 2, z0, b - a, z1 - z0, tint, 0)
    pts = curve(width, rise, 6)
    ring = curve(width + .7, rise + .35, 6)
    for s in centres:
        for (a, b), (c, d) in zip(pts, pts[1:]):
            zb, zd = z0 + spring + b, z0 + spring + d
            m.quad(w.pt(s + a, zb), w.pt(s + c, zd), w.pt(s + c, z1), w.pt(s + a, z1), tint)
            m.quad(w.pt(s + a, zb), w.pt(s + a, zb, -deep), w.pt(s + c, zd, -deep), w.pt(s + c, zd), DARK)
        for (p, q), (r, t) in zip(zip(pts, pts[1:]), zip(ring, ring[1:])):
            m.quad(w.pt(s + p[0], z0 + spring + p[1], .06), w.pt(s + q[0], z0 + spring + q[1], .06),
                   w.pt(s + t[0], z0 + spring + t[1], .06), w.pt(s + r[0], z0 + spring + r[1], .06), trim)
        l, r = s - width / 2, s + width / 2
        m.quad(w.pt(l, z0), w.pt(l, z0, -deep), w.pt(l, z0 + spring, -deep), w.pt(l, z0 + spring), DARK)
        m.quad(w.pt(r, z0, -deep), w.pt(r, z0), w.pt(r, z0 + spring), w.pt(r, z0 + spring, -deep), DARK)
        w.panel(s, z0, width, .95, RAIL, -.3)
    w.panel(w.length / 2, z0, w.length, z1 - z0, SHADOW, -deep - 1.6)


def bulb(m, x, y, z, r, tint, tip=TERRACOTTA, n=None):
    """A small onion dome with its finial. Total height is about 3.3 r."""
    n = n or (8 if m.detail else 4)
    shape = [(r * .8, 0), (r * 1.04, r * .45), (r * .9, r * 1.05), (r * .45, r * 1.6), (r * .1, r * 1.95)]
    if not m.detail:
        shape = [shape[0], shape[1], shape[4]]
    m.lathe(x, y, [(a, z + b) for a, b in shape], tint, n)
    m.column(x, y, z + r * 1.9, r * .16, r * 1.4, tip, 5 if m.detail else 3, upper=0)


def turret(m, x, y, z, top, r=.55, tint=BASALT):
    """A pinnacle: shaft, ringed neck and miniature dome."""
    n = 8 if m.detail else 4
    neck = top - 3.3 * r
    m.column(x, y, z, r, neck - z, tint, n, cap=False)
    if m.detail:
        for h in (z + (neck - z) * .45, neck - .16):
            m.column(x, y, h, r * 1.35, .2, BUFF, 8)
    bulb(m, x, y, neck, r, DARK, DARK)


def eave(m, w, z, out=1.1, step=1.25, a=0, b=None):
    """The deep stone chhajja on its brackets."""
    b = w.length if b is None else b
    mid, span = (a + b) / 2, b - a
    p = [w.pt(a, z + .35, out), w.pt(b, z + .35, out), w.pt(b, z + .75, 0), w.pt(a, z + .75, 0)]
    m.quad(*p, BUFF)
    m.quad(w.pt(a, z + .2, 0), w.pt(b, z + .2, 0), w.pt(b, z + .2, out), w.pt(a, z + .2, out), DARK)
    m.quad(w.pt(a, z + .2, out), w.pt(b, z + .2, out), w.pt(b, z + .35, out), w.pt(a, z + .35, out), BUFF)
    if m.detail:
        n = max(2, round(span / step))
        for i in range(n):
            w.box(a + span * (i + .5) / n, z - .55, .24, out * .8, .75, BUFF, out * .4)
    else:
        w.panel(mid, z - .5, span, .6, DARK, .04)


def side_wing(m, side):
    """Five bays of arcade, windows and terrace beside the great hall."""
    lo, hi = (10.5, 40.0) if side > 0 else (-40.0, -10.5)
    centres = sorted(side * b for b in BAYS)
    mid, span = (lo + hi) / 2, hi - lo
    # upper gallery, set back behind a terrace on both long sides
    m.box(mid, .5, 0, span, 12, 17.0, BASALT, top=DECK, bottom=False)
    x0, x1 = lo + (.3 if side > 0 else .9), hi - (.9 if side > 0 else .3)
    m.prism([(x0, -5.0), (x1, -5.0), (x1, 6.0), (x0, 6.0)], 17.0, 19.2, TILE,
            roof=[(x0, -.7), (x1, -.7), (x1, 1.7), (x0, 1.7)])
    # galleries around it
    m.box(mid, 8.5, 0, span, 4, 10.4, BASALT, top=DECK, bottom=False)
    front = m.wall((lo, -9.5), (hi, -9.5))
    at = [c - lo for c in centres]
    tower = side * 37.7 - lo
    arcade(m, front, at, .5, 6.0, 3.5, 2.5, 2.0, BASALT)
    m.quad((lo, -9.5, 6.0), (hi, -9.5, 6.0), (hi, -9.5, 10.4), (lo, -9.5, 10.4), BASALT)
    m.quad((lo, -9.5, 10.4), (hi, -9.5, 10.4), (hi, -5.5, 10.4), (lo, -5.5, 10.4), DECK)
    m.box(mid, -7.5, 0, span, 4.1, .5, FLOOR, bottom=False)
    e = hi if side > 0 else lo
    w = m.wall((e, -9.5), (e, -5.5)) if side > 0 else m.wall((e, -5.5), (e, -9.5))
    w.panel(2, 0, 4, 10.4, BASALT, 0)
    # balcony course and terrace parapet
    m.box(mid, -9.75, 6.0, span, .7, .4, BUFF)
    m.box(mid, -9.6, 10.0, span, .75, .35, BUFF)
    m.box(mid, -9.6, 10.35, span, .25, .95, BASALT, top=BUFF)
    for i, s in enumerate(at):
        for k in (-1, 0, 1):
            lamp = occupied(side + 2, i, k + 2)
            if m.detail:
                pane(m, front, s + k * 1.25, 7.0, .95, 1.75, .6, lamp, .1, bars=1)
            elif lamp:
                front.panel(s + k * 1.25, 7.0, .95, 2.1, LAMP, .1)
        if not m.detail:
            front.panel(s, 7.0, 3.5, 2.2, PANE, .05)
    # piers with miniature domes between the bays
    for i in range(4):
        x = side * (11.1 + BAY * (i + 1))
        m.box(x, -9.85, 0, .95, .9, 11.3, DARK, top=BUFF, bottom=False)
        turret(m, x, -9.75, 11.3, 14.3, .5)
    upper = m.wall((lo, -5.5), (hi, -5.5))
    back = m.wall((hi, 6.5), (lo, 6.5))
    for w in (upper, back):
        eave(m, w, 15.4)
        if m.detail:
            w.panel(w.length / 2, 13.0, w.length, .25, BUFF, .05)
            for s in at:
                s = s if w is upper else w.length - s
                w.panel(s, 13.55, 2.5, 1.0, DARK, .05)
    rear = m.wall((hi, 10.5), (lo, 10.5))
    m.box(mid, 10.5, 10.0, span, .7, .5, BUFF)
    for i, s in enumerate(at):
        s = rear.length - s
        pane(m, rear, s, 1.4, 1.9, 2.4, 1.1, occupied(side + 5, i, 1))
        pane(m, rear, s, 6.6, 1.9, 1.7, 1.0, occupied(side + 5, i, 2))
    end = m.wall((40, -5.5), (40, 10.5)) if side > 0 else m.wall((-40, 10.5), (-40, -5.5))
    for i in range(3):
        s = 2.6 + 5.0 * i if side > 0 else 13.4 - 5.0 * i
        if side > 0 and i == 0:
            continue
        pane(m, end, s, 1.0, 2.6, 2.4, 1.5, False)
        pane(m, end, s, 6.8, 2.0, 1.6, 1.0, occupied(side + 8, i))
    end_tower(m, side * 37.7, -7.8, side)
    return tower


def end_tower(m, x, y, side):
    """A square stair tower with four pinnacles and a white dome."""
    a = 5.0
    m.box(x, y, 0, a, a, 20.4, BASALT, top=DECK, bottom=False)
    for u in (-1, 1):
        for v in (-1, 1):
            m.box(x + u * 2.35, y + v * 2.35, 0, .75, .75, 20.4, DARK, bottom=False)
            turret(m, x + u * 2.2, y + v * 2.2, 20.4, 24.3, .5)
    for z in (6.0, 11.6, 16.0, 19.9):
        m.box(x, y, z, a + .7, a + .7, .4, BUFF, bottom=m.detail)
    ring = rectangle(x, y, a, a)
    for i, w in enumerate(m.walls(ring)):
        pane(m, w, 2.5, .7, 2.6, 2.4, 1.6, i == 0 and side < 0)
        pane(m, w, 2.5, 7.3, 1.5, 2.0, .9, occupied(side + 3, i))
        if m.detail:
            pane(m, w, 2.5, 12.8, 1.0, 1.4, .7, False)
        pane(m, w, 2.5, 16.9, 1.5, 1.5, .9, False)
        if m.detail:
            w.box(2.5, 6.9, 2.3, .8, .25, BUFF, .4)
    n = 16 if m.detail else 8
    m.column(x, y, 20.4, 2.05, 1.1, CREAM, n, cap=False)
    m.lathe(x, y, [(2.0, 21.5), (2.2, 22.3), (2.05, 23.4), (1.5, 24.6), (.7, 25.4), (.15, 25.8)]
            if m.detail else [(2.0, 21.5), (2.2, 22.3), (1.5, 24.6), (.15, 25.8)], SHELL, n)
    finial(m, x, y, 25.7, 2.0)


def finial(m, x, y, z, h):
    shape = [(.10, 0), (.07, .12), (.13, .25), (.05, .4), (.09, .55), (.03, .7), (0, 1)]
    if not m.detail:
        shape = [(.12, 0), (.1, .5), (0, 1)]
    m.lathe(x, y, [(r * h, z + t * h) for r, t in shape], TERRACOTTA, 8 if m.detail else 4)


def great_hall(m):
    """The square domed hall, its rear gallery and the dome itself."""
    m.box(0, .3, 0, 21.4, 20.2, 22.4, BASALT, top=DECK, bottom=False)
    ring = rectangle(0, .3, 21.4, 20.2)
    m.box(0, .3, 17.0, 22.0, 20.8, .4, BUFF)
    for i, w in enumerate(m.walls(ring)):
        eave(m, w, 21.2, .8)
        for k in range(7):
            s = w.length * (k + .5) / 7
            lamp = occupied(i, k, 9)
            if m.detail:
                pane(m, w, s, 18.4, 1.2, 1.2, .8, lamp, .12, bars=1)
            else:
                w.panel(s, 18.4, 1.2, 1.8, LAMP if lamp else PANE, .1)
    m.box(0, .3, 22.4, 21.4, 20.2, .3, BUFF)
    for w in m.walls(rectangle(0, .3, 21.0, 19.8)):
        w.box(w.length / 2, 22.7, w.length, .3, 1.0, BASALT, top=BUFF)
    for u in (-1, 1):
        for v in (-1, 1):
            m.box(u * 9.9, .3 + v * 9.3, 17, 1.7, 1.7, 6.6, DARK, bottom=False)
            turret(m, u * 9.9, .3 + v * 9.3, 23.6, 28.0, .75)
        turret(m, u * 9.9, .3, 22.7, 26.4, .55)
        turret(m, u * 4.4, 9.6, 22.7, 26.4, .55)
    # octagonal base, lotus petals and shell
    m.prism(circle(0, 0, 9.7, 8, pi / 8), 22.4, 24.6, BASALT, cap=BUFF)
    n = 40 if m.detail else 20
    m.column(0, 0, 24.6, 8.35, 2.6, BAND, n, cap=False)
    for i in range(32):
        a, h = tau * (i + .5) / 32, tau / 64 * (.86 if m.detail else .7)
        def at(t, z, r):
            return r * cos(t), r * sin(t), z
        if m.detail:
            m.quad(at(a - h, 24.6, 8.45), at(a + h, 24.6, 8.45), at(a + h, 26.1, 8.62), at(a - h, 26.1, 8.62), SHELL)
        if m.detail or i % 2:
            m.tri(at(a - h, 26.1, 8.62), at(a + h, 26.1, 8.62), at(a, 27.1, 8.75), SHELL)
    m.column(0, 0, 27.2, 8.7, .25, BAND, n, cap=False)
    shell = [(8.6, 27.4), (8.85, 28.6), (8.8, 29.8), (8.4, 31.2), (7.6, 32.6), (6.4, 33.9),
             (4.8, 35.0), (3.0, 35.8), (1.4, 36.3), (.6, 36.9)]
    m.lathe(0, 0, shell if m.detail else shell[::3] + [], SHELL, n)
    finial(m, 0, 0, 36.7, 4.1)
    # rear gallery
    m.box(0, 16.2, 0, 25, 12, 12.6, BASALT, top=DECK, bottom=False)
    for w in m.walls(rectangle(0, 16.2, 24.7, 11.7)):
        w.box(w.length / 2, 12.6, w.length, .3, .8, BASALT, top=BUFF)
    for a, b, k in (((12.5, 22.2), (-12.5, 22.2), 5), ((12.5, 10.5), (12.5, 22.2), 2), ((-12.5, 22.2), (-12.5, 10.5), 2)):
        w = m.wall(a, b)
        w.box(w.length / 2, 6.0, w.length, .3, .35, BUFF, .1)
        eave(m, w, 11.4, .6)
        for i in range(k):
            s = w.length * (i + .5) / k
            pane(m, w, s, 1.4, 2.0, 2.2, 1.2, occupied(k, i, 4))
            pane(m, w, s, 7.0, 2.0, 1.9, 1.1, occupied(k, i, 6))


def frontispiece(m):
    """Three tall bays, stepped forward, with the great arch and porch."""
    m.box(0, -12.3, 0, 21.6, 5.4, 17.8, BASALT, top=DECK, bottom=False)
    m.box(0, -17.4, 0, 10.6, 5.2, 19.8, BASALT, top=DECK, bottom=False)
    m.box(0, -11.9, 17.8, 10.6, 5.8, 2.0, BASALT, top=DECK, bottom=False)
    outer = m.wall((-10.8, -15), (10.8, -15))
    centre = m.wall((-5.3, -20), (5.3, -20))
    for side in (-1, 1):
        s = 10.8 + side * 8.05
        eave(m, outer, 15.8, .9, 1.1, s - 2.75, s + 2.75)
        pane(m, outer, s, 10.9, 2.8, 1.7, 1.7, side > 0, .35, bars=3)
        pane(m, outer, s, 7.2, 1.5, 2.0, .3, occupied(side + 4, 3), .3, bars=1)
        pane(m, outer, s, 1.8, 1.4, 2.0, .3, occupied(side + 4, 4), .2, bars=1)
        for z in (5.9, 10.2, 17.6):
            m.box(side * 8.05, -15.05, z, 5.5, .6, .35, BUFF, bottom=m.detail)
        if m.detail:
            outer.box(s, 6.85, 2.5, 1.0, .3, BUFF, .5)
        # corner buttresses and their pinnacles
        m.column(side * 10.5, -14.9, 0, 1.0, 20.6, DARK, 8 if m.detail else 6, cap=BUFF)
        turret(m, side * 10.5, -14.9, 20.6, 25.4, .8)
        m.column(side * 5.1, -19.8, 0, 1.0, 21.4, DARK, 8 if m.detail else 6, cap=BUFF)
        turret(m, side * 5.1, -19.8, 21.4, 26.4, .8)
        turret(m, side * 5.1, -10.0, 19.8, 24.4, .55)
        w = m.wall((5.3, -20), (5.3, -15)) if side > 0 else m.wall((-5.3, -15), (-5.3, -20))
        eave(m, w, 17.7, .9, 1.1)
        pane(m, w, 2.5, 10.9, 1.5, 1.9, 1.1, False)
        w = m.wall((10.8, -15), (10.8, -9.8)) if side > 0 else m.wall((-10.8, -9.8), (-10.8, -15))
        eave(m, w, 15.8, .9, 1.1)
        pane(m, w, 2.6, 11.0, 1.6, 1.7, 1.1, False)
    eave(m, centre, 17.7, .95, 1.0)
    m.box(0, -20.0, 19.5, 10.6, .7, .35, BUFF)
    m.box(0, -19.85, 19.8, 9.0, .3, 1.1, BASALT, top=BUFF)
    # the great arch: a buff field, then the white lattice window
    centre.panel(5.3, 8.8, 8.4, 8.2, BUFF, .05)
    pointed(m, centre, 5.3, 9.6, 7.4, 2.6, 3.9, DARK, .10)
    pointed(m, centre, 5.3, 9.9, 6.6, 2.3, 3.5, LAMP, .16)
    if m.detail:
        for i in range(1, 6):
            x = -3.3 + 1.1 * i
            centre.panel(5.3 + x, 9.9, .16, 2.3 + 3.3 * (1 - abs(x) / 3.6), CREAM, .22)
        for z in (11.0, 12.2, 13.3):
            centre.panel(5.3, z, 6.4 if z < 12.3 else 5.0, .14, CREAM, .24)
        centre.box(5.3, 9.3, 7.6, 1.1, .35, BUFF, .5)
    for x in (2.8, 5.3, 7.8):
        pane(m, centre, x, 7.4, 1.3, 1.0, .5, False, .12, bars=1)
    porch(m)


def porch(m):
    """The entrance porch with its curved roof."""
    for x in (-2.85, 2.85):
        for y in (-25.0, -20.6):
            m.box(x, y, 0, .7, .7, 4.6, BUFF, bottom=False)
    m.box(0, -22.8, 0, 6.4, 5.2, .35, FLOOR, bottom=False)
    n = 8 if m.detail else 4
    arc = [(-3.4 + 6.8 * i / n, 5.0 + 1.5 * sin(pi * i / n)) for i in range(n + 1)]
    for (a, b), (c, d) in zip(arc, arc[1:]):
        m.quad((a, -25.5, b), (c, -25.5, d), (c, -20, d), (a, -20, b), CREAM)
        m.quad((c, -25.5, 4.6), (a, -25.5, 4.6), (a, -20, 4.6), (c, -20, 4.6), SHADOW)
        m.quad((a, -25.5, 4.6), (c, -25.5, 4.6), (c, -25.5, d), (a, -25.5, b), BUFF)
    for x, s in ((-3.4, -1), (3.4, 1)):
        p = [(x, -25.5, 4.6), (x, -20, 4.6), (x, -20, 5.0), (x, -25.5, 5.0)]
        m.quad(*(p if s > 0 else p[::-1]), BUFF)
    w = m.wall((-5.3, -20), (5.3, -20))
    pane(m, w, 5.3, .4, 2.6, 2.4, 1.4, True, bars=3)
    m.light(0, -23, 4.2, 6, "ffc987")


def link(m):
    """The three-bay arcaded link to the east wing."""
    m.box(47.25, -5.0, 0, 14.5, 3.0, 11.8, PALE, top=DECK, bottom=False)
    w = m.wall((40, -9.5), (54.5, -9.5))
    at = [2.6 + 4.65 * i for i in range(3)]
    arcade(m, w, at, .5, 5.6, 3.3, 2.2, 1.9, PALE)
    m.quad((40, -9.5, 5.6), (54.5, -9.5, 5.6), (54.5, -9.5, 11.8), (40, -9.5, 11.8), PALE)
    m.quad((40, -9.5, 11.8), (54.5, -9.5, 11.8), (54.5, -6.5, 11.8), (40, -6.5, 11.8), DECK)
    m.box(47.25, -8, 0, 14.5, 3.0, .5, FLOOR, bottom=False)
    for z in (5.7, 11.3):
        m.box(47.25, -9.55, z, 14.5, .6, .35, BUFF)
    for i, s in enumerate(at):
        pane(m, w, s, 6.8, 2.5, 2.3, 1.3, i == 1, bars=2)
    back = m.wall((54.5, -3.5), (40, -3.5))
    for i in range(3):
        pane(m, back, 2.6 + 4.65 * i, 6.8, 1.8, 1.8, 1.0, False)


def east_wing(m):
    """The plainer east wing on its pinned footprint."""
    m.prism(EAST, 0, 12.4, PALE, cap=DECK)
    for w in m.walls(EAST):
        w.box(w.length / 2, 5.8, w.length, .3, .35, BUFF, .1)
        w.box(w.length / 2, 11.3, w.length, .7, .3, BUFF, .15)
        w.box(w.length / 2, 12.4, w.length, .35, .8, PALE, -.18, top=BUFF)
    walls = m.walls(EAST)
    for i, w in enumerate(walls):
        n = {0: 7, 1: 2, 2: 2, 3: 8, 4: 9, 5: 6}[i]
        for k in range(n):
            s = w.length * (k + .5) / n
            if i == 0:
                pointed(m, w, s, .4, 3.4, 2.4, 1.9, BUFF, .04)
                pointed(m, w, s, .4, 2.9, 2.4, 1.6, SHADOW, .09)
                if m.detail:
                    w.panel(s, .4, 2.9, .9, RAIL, .14)
            else:
                pane(m, w, s, 1.5, 1.6, 2.2, .7, occupied(i, k, 1), .18)
            pane(m, w, s, 7.0, 1.7, 2.2, .9, occupied(i, k, 2), .18)
    # estimated roof plant, small and low
    m.box(66, 6, 12.4, 7, 4, 1.9, "b9b4a8", bottom=False)


def build(m):
    for side in (-1, 1):
        side_wing(m, side)
    great_hall(m)
    frontispiece(m)
    link(m)
    east_wing(m)
