"""Jefferson's brick drum and stepped white dome between two temple fronts.

Model zero is 174.0 m in the elevation survey. +Y is the building's own
north, toward the lower plaza. The long three-bay porch faces the Lawn.
"""
from math import asin, cos, pi, radians, sin, tau
from art import (brick, circle, edges, glass, leaf, pavers,
                 rectangle, washed, window)

PLACE = dict(
    name="The Rotunda",
    at=[-78.50339531, 38.03563826],
    angle=-23,
    offset=.119,
    group="monument",
    order=5,
    detail=62,
    replace=[],
    view=[1, -4, 8.5, 18.95, 60, -12],
)

RED = brick("a45a45")
DEEP = brick("864837")
WHITE = washed("f3f0e8")
TRIM = "f5f2ea"
SHADE = "dcd9d0"
MARBLE = "e9e6dd"
GRANITE = "c9aea2"
DECK = "bfc1be"
DARK = glass("46535a")
LIT = window("6d7173")
IRON = "30353a"
LAWN = leaf("93bd72")

FLOOR = 4.9            # portico floor and the wing roof terraces
SOFFIT, EAVE, APEX = 13.5, 15.5, 18.7
ROOF = 19.8            # top of the attic cornice, springing of the dome
SOUTH, NORTH = -1, 1


def shell(r, half, reach, n):
    """The drum joined to the square block behind each portico."""
    a = asin(half/r)
    side = [(r*cos(t), r*sin(t)) for t in
            (-(pi/2-a)+(pi-2*a)*i/n for i in range(n+1))]
    east = [(half, -reach)]+side+[(half, reach)]
    return east+[(-x, -y) for x, y in east]


def opening(m, w, s, z, width, height, lamp, head=False, bars=True):
    """White frame, dark sash, glazing bars and an optional small pediment."""
    w.panel(s, z-.17, width+.42, height+.36, TRIM, .07)
    w.panel(s, z, width, height, LIT if lamp else DARK, .12)
    if m.detail:
        w.box(s, z-.3, width+.6, .3, .16, TRIM, .12)
        if bars:
            for k in (-1, 1):
                w.panel(s+k*width/6, z, .05, height, TRIM, .15)
            for k in (1, 2, 3):
                w.panel(s, z+height*k/4-.03, width, .09 if k == 2 else .05, TRIM, .17)
    if head:
        b = z+height+.5
        w.box(s, b-.32, width+.75, .32, .32, TRIM, .14)
        a, c, top = (w.pt(s-width/2-.42, b, .32), w.pt(s+width/2+.42, b, .32),
                     w.pt(s, b+.55, .32))
        back = w.pt(s, b+.55, 0)
        m.tri(a, c, top, TRIM)
        m.quad(c, w.pt(s+width/2+.42, b, 0), back, top, TRIM)
        m.quad(a, top, back, w.pt(s-width/2-.42, b, 0), TRIM)


def fan(m, w, s, z, r, lamp):
    """Semicircular basement light with its brick arch and keystone."""
    n = 10 if m.detail else 5

    def disc(radius, tint, out, low=0):
        mid = w.pt(s, z-low, out)
        rim = [w.pt(s+radius*cos(pi*i/n), z+radius*sin(pi*i/n), out) for i in range(n+1)]
        for p, q in zip(rim, rim[1:]):
            m.tri(mid, p, q, tint)
    if m.detail:
        disc(r+.37, DEEP, .03)
    disc(r+.13, TRIM, .06)
    disc(r, LIT if lamp else DARK, .09)
    if m.detail:
        for i in range(1, 6):
            t = pi*i/6
            nx, nz = -sin(t)*.028, cos(t)*.028
            u, v = cos(t), sin(t)
            m.quad(*[w.pt(s+k*u*r+d*nx, z+k*v*r+d*nz, .12)
                     for k, d in ((.3, 1), (.3, -1), (1, -1), (1, 1))], TRIM)
        w.panel(s, z+r+.05, .3, .62, TRIM, .1)


def arched(m, w, s, z, width, h, tint, frame=TRIM):
    """Tall round-headed window, blind arch or passage."""
    n = 8 if m.detail else 4
    if m.detail:
        w.arch(s, z, width+.72, h+.36, DEEP, .03, n)
        w.panel(s, z+h+.02, .28, .5, TRIM, .12)
    if frame:
        w.arch(s, z, width+.26, h+.13, frame, .06, n)
    w.arch(s, z, width, h, tint, .09, n)
    if m.detail and frame:
        w.panel(s, z, .06, h, TRIM, .12)
        for k in (.33, .66):
            w.panel(s, z+h*k-.03, width, .06, TRIM, .14)


def order(m, x, y):
    """A Corinthian column drawn as a bell and two ranks of plain leaves."""
    h = SOFFIT-FLOOR
    if not m.detail:
        m.column(x, y, FLOOR, .47, h, WHITE, 6, .43, cap=False)
        m.box(x, y, SOFFIT-.8, 1.12, 1.12, .8, TRIM, top=False)
        return
    m.box(x, y, FLOOR, 1.24, 1.24, .17, TRIM, bottom=False)
    m.lathe(x, y, [(.6, FLOOR+.17), (.6, FLOOR+.31), (.5, FLOOR+.44),
                   (.465, FLOOR+3), (.4, SOFFIT-1.02), (.47, SOFFIT-.98),
                   (.42, SOFFIT-.92), (.5, SOFFIT-.42), (.63, SOFFIT-.15)], WHITE, 10)
    for row, (z, rise, r, lip) in enumerate(((SOFFIT-.95, .4, .43, .61),
                                              (SOFFIT-.62, .42, .47, .72))):
        for i in range(8):
            t = (i+.5*row)*tau/8
            c, s = cos(t), sin(t)
            def at(d, e, zz): return (x+d*c-e*s, y+d*s+e*c, zz)
            m.quad(at(r, -.15, z), at(r, .15, z), at(lip, .11, z+rise),
                   at(lip, -.11, z+rise), SHADE)
    m.box(x, y, SOFFIT-.15, 1.3, 1.3, .15, TRIM, top=False)


def portico(m, side, front, floor, deep):
    """One temple front. 'side' turns the same drawing for the north porch."""
    s = 1 if side == SOUTH else -1
    def at(x, out, z=None):
        p = (s*x, -s*out)
        return p if z is None else (*p, z)
    def slab(half, a, b): return [at(-half, b), at(half, b), at(half, a), at(-half, a)]
    rows = [front-2.66*i for i in range(deep)]
    for x in (-6.7, -4.02, -1.34, 1.34, 4.02, 6.7):
        order(m, *at(x, front))
    for out in rows[1:]:
        for x in (-6.7, 6.7):
            order(m, *at(x, out))
    for x in (-6.98, 6.98):
        px, py = at(x, 12.27)
        m.box(px, py, FLOOR, 1.0, .6, SOFFIT-FLOOR-.8, WHITE, top=False, bottom=False)
        m.box(px, py, SOFFIT-.8, 1.24, .84, .8, TRIM, top=False)
    m.prism(slab(7.55, 11.9, floor), -2.6, FLOOR, TRIM, MARBLE)
    # Entablature with a real soffit, then the projecting cornice.
    face = front+.47
    m.prism(slab(7.17, 11.9, face), SOFFIT, 14.95, WHITE, cap=False, bottom=True)
    lip = face+.58
    m.prism(slab(7.95, 11.9, lip), 14.95, EAVE, TRIM, cap=False, bottom=True)
    if m.detail:
        w = m.wall(at(-7.17, face), at(7.17, face))
        sides = [w, m.wall(at(7.17, face), at(7.17, 12.6)),
                 m.wall(at(-7.17, 12.6), at(-7.17, face))]
        for k in sides:
            k.panel(k.length/2, 13.98, k.length, .09, SHADE, .05)
            n = round(k.length/.62)
            for i in range(n):
                k.box(k.length*(i+.5)/n, 14.68, .3, .34, .27, TRIM, .17, top=False)
    # Pediment. The tympanum stands behind the raking cornice.
    inner = 7.95-.5/.4025
    m.tri(at(-inner, face, EAVE), at(inner, face, EAVE), at(0, face, APEX-.5), WHITE)
    m.quad(at(-7.95, lip, EAVE), at(7.95, lip, EAVE), at(7.95, face, EAVE),
           at(-7.95, face, EAVE), SHADE)
    for k in (-1, 1):
        rake = [at(k*7.95, lip, EAVE), at(0, lip, APEX),
                at(0, lip, APEX-.5), at(k*inner, lip, EAVE)]
        under = [at(0, lip, APEX-.5), at(0, face, APEX-.5),
                 at(k*inner, face, EAVE), at(k*inner, lip, EAVE)]
        top = [at(k*7.95, 12.05, EAVE), at(0, 12.05, APEX),
               at(0, lip, APEX), at(k*7.95, lip, EAVE)]
        for face_, tint in ((rake, TRIM), (under, SHADE), (top, "e4e5e1")):
            m.quad(*(face_ if k < 0 else face_[::-1]), tint)
        if m.detail:
            for i in range(1, 11):
                x = inner*i/11.
                z = APEX-.5-.4025*x
                m.box(*at(k*x, face+.17), z-.2, .3, .34, .24, TRIM, top=False)
    w = m.wall(at(-6, face), at(6, face))
    if m.detail:
        n = 24
        ring = [w.pt(6+.93*cos(tau*i/n), 16.72+.93*sin(tau*i/n), .06) for i in range(n)]
        for p, q in edges(ring):
            m.tri(w.pt(6, 16.72, .06), p, q, TRIM)
        w.clock(6, 16.72, .76, .1, face="24282b", ink="efe9da", hour=10, minute=9)
    else:
        w.arch(6, 15.99, 1.46, 1.46, "24282b", .08, 5)
    # Door and windows of the block behind the columns.
    w = m.wall(at(-7.75, 12.1), at(7.75, 12.1))
    for x in (-2.68, 0, 2.68):
        if x:
            opening(m, w, 7.75+x, 5.5, 1.3, 2.75, x > 0, True)
        else:
            opening(m, w, 7.75, FLOOR+.17, 1.75, 3.2, False, True, bars=False)
            w.panel(7.75, FLOOR+.05, 1.7, 3.3, "ece8de", .19)
            if m.detail:
                w.panel(7.75, FLOOR+.05, .05, 3.3, SHADE, .22)
        opening(m, w, 7.75+x, 10.05, 1.3, 2.5, x <= 0 if side == SOUTH else x >= 0)
    for x in (-3.4, 3.4):
        m.light(*at(x, 13.6), 9.5, 8.5, "ffc98a")


def flight(m, side, half, a, za, b, zb, count, tint, base):
    s = 1 if side == SOUTH else -1
    n = count if m.detail else 5
    run = (b-a)/n
    for j in range(n):
        z = za-(za-zb)*(j+1)/(n+1)
        m.box(0, -s*(a+run*(j+.5)), base, 2*half, run, z-base, tint, bottom=False)


def handrail(m, side, xs, a, za, b, zb):
    s = 1 if side == SOUTH else -1
    for x in xs:
        p, q = (s*x, -s*a), (s*x, -s*b)
        m.beam((*p, za+.95), (*q, zb+.95), .045, IRON, 4)
        for t in (0, .33, .67, 1):
            y = p[1]+(q[1]-p[1])*t
            z = za+(zb-za)*t
            m.beam((p[0], y, z-.1), (p[0], y, z+.95), .035, IRON, 4)


def balustrade(m, a, b):
    """Marble posts and urn balusters. Distant view keeps the pale rail."""
    w = m.wall(a, b)
    if not m.detail:
        w.box(w.length/2, FLOOR, w.length, .3, 1.05, MARBLE)
        return
    n = max(1, round(w.length/3.3))
    step = w.length/n
    w.box(w.length/2, FLOOR, w.length, .36, .2, MARBLE)
    w.box(w.length/2, FLOOR+.86, w.length, .38, .17, MARBLE)
    for i in range(n+1):
        w.box(i*step, FLOOR, .5, .5, 1.09, MARBLE)
    for i in range(n):
        for j in range(5):
            x, y = w.xy(step*(i+(j+.9)/5.8))
            m.column(x, y, FLOOR+.2, .13, .66, TRIM, 4, .075, cap=False)


def wing(m, k):
    """Roof terrace on four low ranges around one garden court."""
    def side(ring): return [(k*x, y) for x, y in (ring if k > 0 else ring[::-1])]
    def plan(o, i):
        return side([(7.55, -20.6-o), (33.8+o, -20.6-o), (33.8+o, 20.6+o), (7.55, 20.6+o),
                     (7.55, 10.5-i), (29.5-i, 10.5-i), (29.5-i, -10.5+i), (7.55, -10.5+i)])
    m.prism(plan(0, 0), -2.7, 4.42, RED, cap=False)
    m.prism(plan(.2, .2), 4.42, FLOOR, TRIM, DECK, bottom=True)
    lines = [((7.9, -20.3), (33.5, -20.3)), ((33.5, -20.3), (33.5, 20.3)),
             ((33.5, 20.3), (7.9, 20.3)),
             ((8.6, 10.75), (29.75, 10.75)), ((29.75, 10.75), (29.75, -10.75)),
             ((29.75, -10.75), (8.6, -10.75))]
    for a, b in lines:
        balustrade(m, (k*a[0], a[1]), (k*b[0], b[1]))

    def wall(a, b):
        p, q = (k*a[0], a[1]), (k*b[0], b[1])
        return m.wall(p, q) if k > 0 else m.wall(q, p)
    def place(w, s): return s if k > 0 else w.length-s

    # Lawn side: a passage beside the steps, then the row of fanlights.
    w = wall((7.55, -20.6), (33.8, -20.6))
    w.panel(w.length/2, -1.6, w.length, 4.26, TRIM, .05)
    arched(m, w, place(w, 2.35), 2.36, 1.6, 1.75, "39383a", None)
    for i in range(8):
        fan(m, w, place(w, 5.15+2.75*i), 2.72, .98, (i*3+(k > 0)) % 5 in (0, 2))
    # Plaza side: door with a fanlight, then sashes between blind arches.
    w = wall((33.8, 20.6), (7.55, 20.6))
    w.panel(w.length/2, -.5, w.length, .8, TRIM, .05)
    for i in range(9):
        s = w.length-(2.2+2.82*i)
        if i == 0:
            arched(m, w, place(w, s), .35, 1.7, 3.5, "e6e2d8")
        elif i % 2:
            arched(m, w, place(w, s), 1.2, 1.3, 2.65, LIT if (i+k) % 4 == 0 else DARK)
        else:
            arched(m, w, place(w, s), 1.2, 1.3, 2.65, DEEP, None)
    # The outer ends and the courts are quieter. Bay spacing is estimated.
    w = wall((33.8, -20.6), (33.8, 20.6))
    w.panel(w.length/2, -1.6, w.length, 2, TRIM, .05)
    for i in range(11):
        arched(m, w, place(w, 3.1+3.5*i), 1.2, 1.3, 2.65,
               DEEP if i % 2 else (LIT if i == 4 else DARK), None if i % 2 else TRIM)
    for a, b in (((12.5, -10.5), (29.5, -10.5)), ((29.5, 10.5), (12.5, 10.5)),
                 ((29.5, -10.5), (29.5, 10.5))):
        w = wall(b, a)
        n = round(w.length/3.5)
        for i in range(n):
            if m.detail or i == 2:
                arched(m, w, w.length*(i+.5)/n, 1.15, 1.3, 2.7, LIT if i == 2 else DARK)

    # Garden court at its surveyed level, with a brick walk around the lawn.
    m.cap(rectangle(k*18.6, 0, 21.8, 21), .55, pavers("b58773"))
    m.cap(rectangle(k*21, 0, 13.6, 15.4), .62, LAWN)
    if m.detail:
        m.box(k*21.4, 0, .62, 3.6, 3.6, .12, pavers("cfc7ba"), .4, bottom=False)
        for x, y in ((16, -5.4), (26, -5.4), (16, 5.4), (26, 5.4)):
            m.ellipsoid(k*x, y, 1.1, 1.3, 1.1, .85, leaf("64804e"), 7, 3)
    if k < 0:
        for x, y, h in ((-19, -3.6, 5.2), (-23.5, 3.2, 4.8)):
            m.tree(x, y, .6, h, "dogwood")
    # Planted bank from the wing down to the lower plaza.
    top, foot = .15, -2.35
    green = leaf("7fa564")
    m.cap(side([(8.7, 20.6), (33.8, 20.6), (33.8, 21.9), (8.7, 21.9)]), top, green)
    near = [(k*8.7, 21.9), (k*33.8, 21.9), (k*36.4, 28.2), (k*8.7, 28.2)]
    bank = [(*near[0], top), (*near[1], top), (*near[2], foot), (*near[3], foot)]
    m.quad(*(bank[::-1] if k > 0 else bank), green)
    end = [(k*33.8, 20.6, top), (k*36.4, 20.6, foot), (k*36.4, 28.2, foot), (k*33.8, 21.9, top)]
    m.quad(*(end if k > 0 else end[::-1]), green)


def build(m):
    n = 22 if m.detail else 9
    # Brick drum, continuous entablature, attic and the upper cornice.
    m.prism(shell(11.65, 7.75, 12.1, n), -.6, SOFFIT, RED, cap=False)
    m.prism(shell(11.77, 7.87, 12.2, n), SOFFIT, 14.95, TRIM, cap=False, bottom=True)
    m.prism(shell(12.4, 7.94, 12.3, n), 14.95, EAVE, TRIM, bottom=True)
    m.prism(shell(12.15, 7.6, 12.1, n), EAVE, 15.95, TRIM,
            roof=shell(11.45, 7.6, 12.1, n), cap=False)
    m.prism(shell(11.35, 7.6, 12.1, n), 15.5, 18.95, RED, cap=False)
    m.prism(shell(11.52, 7.72, 12.24, n), 18.95, 19.35, TRIM, cap=False, bottom=True)
    m.prism(shell(11.9, 7.95, 12.55, n), 19.35, ROOF, TRIM, "e4e5e1", bottom=True)
    if m.detail:
        for k in (-1, 1):
            for i in range(32):
                t = radians(-47+94*(i+.5)/32)
                m.box(k*11.92*cos(t), 11.92*sin(t), 14.68, .34, .3, .27, TRIM,
                      k*t, top=False)
    # Dome steps and curve follow the surveyed radial profile.
    rings = 56 if m.detail else 24
    steps = [(10.42, 19.8), (10.42, 20.74), (9.86, 20.78), (9.86, 21.14),
             (9.36, 21.2), (9.36, 21.52), (8.9, 21.6), (8.9, 21.92)]
    curve = [(8.9, 21.92), (8.25, 22.52), (7.6, 22.96), (6.75, 23.42), (5.75, 23.92),
             (4.75, 24.42), (3.75, 24.8), (2.5, 25.14)]
    bright, soft = "eceeea", "dfe2df"
    m.lathe(0, 0, steps, bright, rings)
    if m.detail:
        for i, pair in enumerate(zip(curve, curve[1:])):
            m.lathe(0, 0, pair, soft if i % 2 else bright, rings)
    else:
        m.lathe(0, 0, curve[::2]+curve[-1:], bright, rings)
    m.lathe(0, 0, [(2.5, 25.05), (2.5, 25.76), (2.3, 25.8)], TRIM, 24 if m.detail else 12)
    m.column(0, 0, 25.8, 2.3, .74, window("8fa0a6"), 16 if m.detail else 8, .2)
    if m.detail:
        for x, y in circle(0, 0, 1, 16):
            m.beam((2.3*x, 2.3*y, 25.84), (.2*x, .2*y, 26.57), .035, IRON, 3)

    for k in (-1, 1):
        for i, deg in enumerate((-36, -18, 0, 18, 36)):
            t = radians(deg) if k > 0 else pi+radians(deg)
            c, s = cos(t), sin(t)
            p, q = [(11.63*c-e*s, 11.63*s+e*c) for e in (-1.2, 1.2)]
            w = m.wall(p, q)
            opening(m, w, 1.2, 5.5, 1.3, 2.75, (i+k) % 5 == 2, True)
            opening(m, w, 1.2, 10.05, 1.3, 2.5, (2*i+k) % 5 == 3)

    portico(m, SOUTH, 19.9, 20.5, 3)
    portico(m, NORTH, 15.1, 15.7, 1)
    for k in (-1, 1):
        wing(m, k)

    # Marble steps to the Lawn. Two flights and a landing to the plaza.
    flight(m, SOUTH, 7.3, 20.5, FLOOR, 25.9, 2.3, 11, MARBLE, -.4)
    flight(m, NORTH, 7.3, 15.7, FLOOR, 22.6, .95, 14, MARBLE, -2.6)
    m.box(0, 24.8, -2.6, 14.6, 4.4, 3.55, MARBLE, top=pavers("cbbcae"), bottom=False)
    flight(m, NORTH, 7.3, 27, .95, 32.3, -2.2, 11, GRANITE, -3.4)
    for k in (-1, 1):
        m.box(k*8, 24.8, -2.6, 1.4, 4.4, 4.4, MARBLE, bottom=False)
        m.box(k*8, 28.6, -3.4, 1.4, 3.2, 4.1, GRANITE, bottom=False)
        m.box(k*8, 31.3, -3.4, 1.4, 2.2, 2.4, GRANITE, bottom=False)
    if m.detail:
        handrail(m, SOUTH, (-7, 7), 20.7, FLOOR, 25.9, 2.35)
        handrail(m, NORTH, (-7, 7), 15.9, FLOOR, 22.6, .95)
        handrail(m, NORTH, (-7, 7), 27, .95, 32.3, -2.15)
    # The Lawn meets the steps at the surveyed level, then eases to the map.
    top = [(-32.5, -34), (32.5, -34), (32.5, -20.62), (-32.5, -20.62)]
    foot = [(-37, -48), (37, -48), (37, -20.62), (-37, -20.62)]
    m.prism(foot, .55, 2.3, LAWN, roof=top)
    m.cap(rectangle(0, -27.3, 54, 2.8), 2.36, pavers("ab7462"))
