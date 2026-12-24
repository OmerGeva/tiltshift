"""NC State Memorial Belltower. Tapered granite shaft on a stepped plinth.

Z is metres above the surrounding lawn. The survey fixes the centre, the
35.15 m top, the plinth and the ledge over the entrance stage. Heights between
those points are estimates.
"""
from math import cos, sin, pi
from art import circle, lit, lit_stone, metal, pavement, pavers, rectangle

PLACE = dict(name="Memorial Belltower", at=[-78.663502, 35.786144], angle=0,
             group="monument", view=[0, 0, 15, 19.1, 62, 28], detail=58,
             anchor=[0, 0, 36], replace=[])

TOP = 35.15
DECK = 1.1
GRANITE = lit_stone("dcd9d1")
TRIM = lit_stone("e8e4da")
SHADE = lit_stone("b9b6af")
PLAIN = "d3cfc5"
BRONZE = metal("6d5136")
VERDIGRIS = "47594f"
DARK = "2c2f30"
SIDES = [((0, -1), (1, 0), 0), ((1, 0), (0, 1), pi/2),
         ((0, 1), (-1, 0), pi), ((-1, 0), (0, -1), -pi/2)]  # normal, right, turn


def half(z):
    """Half width of the shaft. 18 ft at the foot, 14 ft at the head."""
    return 2.743 - .609 * (z - 5.05) / 20.35


def at(side, u, z, d):
    (nx, ny), (tx, ty), _ = side
    return nx*d + tx*u, ny*d + ty*u, z


def block(m, side, u, z, w, depth, h, tint, d, top=None):
    """Box centred on u, with its back at distance d from the tower axis."""
    x, y, _ = at(side, u, z, d + depth/2)
    m.box(x, y, z, w, depth, h, tint, side[2], top)


def sheet(m, side, u, w, z, top, d, tint, upper=None):
    e = d if upper is None else upper
    m.quad(at(side, u-w/2, z, d), at(side, u+w/2, z, d),
           at(side, u+w/2, top, e), at(side, u-w/2, top, e), tint)


def flutes(z):
    h, path = half(z), []
    for side in SIDES:
        path.append(at(side, -h, z, h)[:2])
        for c in (-.6, 0, .6):
            for u, d in ((-.26, 0), (-.13, .22), (.13, .22), (.26, 0)):
                path.append(at(side, c+u, z, h-d)[:2])
    return path


def square(h):
    return rectangle(0, 0, 2*h, 2*h)


def rounded(h, r, n):
    return [(sx*(h-r) + r*cos(a), sy*(h-r) + r*sin(a))
            for sx, sy, q in ((1, 1, 0), (-1, 1, 1), (-1, -1, 2), (1, -1, 3))
            for a in (pi/2*(q + i/n) for i in range(n+1))]


def plaza(m):
    walk = pavement("d8cfbd")
    with m.drape():
        m.cap(rounded(15.8, 9, 8 if m.detail else 4), .14, walk)
        m.cap([(-1.8, -23.5), (1.8, -23.5), (1.8, -15.8), (-1.8, -15.8)], .14, walk)
        m.cap(rectangle(0, 17.1, 3, 2.6), .14, walk)
        m.cap(rectangle(17.1, 0, 2.6, 3), .14, walk)
        m.cap(circle(0, 20.2, 2.5, 16), .17, walk)
        m.cap(circle(20.2, 0, 2.5, 16), .17, walk)
    # Raised terrace with a granite margin around warm paving.
    m.box(0, 0, -.8, 15.2, 15, DECK+.8, PLAIN, top="dedacf", bottom=False)
    m.cap(rectangle(0, 0, 13.9, 13.7), DECK+.03, pavers("c99f83"))
    m.cap(square(3.95), DECK+.06, "d9d4c8")
    m.cap(rectangle(5.45, 0, 3, 1.9), DECK+.06, "d9d4c8")
    count = 6
    for side, edge, width in zip(SIDES, (7.5, 7.6, 7.5, 7.6), (11, 9, 9, 9)):
        if m.detail:
            for i in range(count):
                block(m, side, 0, -.6, width, .36*(count-i),
                      .6+DECK*(i+1)/(count+1), PLAIN, edge, "e1ddd2")
        else:
            a, b = edge, edge+.36*count
            m.quad(at(side, -width/2, .1, b), at(side, width/2, .1, b),
                   at(side, width/2, DECK, a), at(side, -width/2, DECK, a), "d8d4ca")
            for s in (-1, 1):
                p = [at(side, s*width/2, z, d) for z, d in ((-.5, a), (-.5, b), (.1, b), (DECK, a))]
                m.quad(*(p if s > 0 else p[::-1]), PLAIN)
    # A long sloping walk divides the south steps.
    a, b = (-1.8, 1.8)
    m.quad((a, -15.7, .1), (b, -15.7, .1), (b, -7.5, DECK+.04), (a, -7.5, DECK+.04), "e3dfd4")
    for x, flip in ((a, 1), (b, 0)):
        p = [(x, -15.7, -.6), (x, -7.5, -.6), (x, -7.5, DECK+.04), (x, -15.7, .1)]
        m.quad(*(p[::-1] if flip else p), PLAIN)


def torchiere(m, x, y):
    m.box(x, y, -.6, 1.2, 1.2, 2.4, PLAIN, top="e1ddd2", bottom=False)
    m.box(x, y, 1.8, .86, .86, .16, BRONZE, bottom=False)
    if m.detail:
        m.box(x, y, 1.96, .2, .2, 2.1, BRONZE, bottom=False, top=False)
        for i in (-1, 1):
            for j in (-1, 1):
                m.column(x+.25*i, y+.25*j, 1.96, .08, 2.1, BRONZE, 6, cap=False)
    else:
        m.box(x, y, 1.96, .55, .55, 2.1, BRONZE, bottom=False, top=False)
    n = 14 if m.detail else 8
    m.column(x, y, 4.06, .38, .5, BRONZE, n, .78, cap=lit("ffd394"))
    if m.detail:
        m.edge(circle(x, y, .78, n), 4.57, .05, BRONZE, 4)
    m.light(x, y, 4.8, 7, "ffc987", True)


def flagpole(m, x, y, flag):
    m.column(x, y, -.5, .09, 10.5, metal("c8cbc8"), 6, .05)
    m.column(x, y, 10, .12, .16, metal("c9aa62"), 6)
    if flag == "stripes":
        for i in range(5):
            m.box(x+1.0, y, 8.3+.24*i, 1.84, .035, .24, "b8393d" if i % 2 == 0 else "f2efe8")
        m.box(x+.45, y, 8.8, .76, .06, .72, "34466f")
    else:
        m.box(x+1.0, y, 8.3, 1.84, .035, 1.2, "f2efe8")
        m.box(x+1.0, y, 8.3, 1.86, .05, .17, "bf3439")
        m.box(x+1.0, y, 9.33, 1.86, .05, .17, "bf3439")


def entrance(m):
    m.prism(square(3.4), DECK, 1.55, TRIM, roof=square(3.36))
    m.prism(square(3.2), 1.55, 4.3, GRANITE, cap=False, roof=square(3.14))
    m.prism(square(3.3), 4.3, 4.6, TRIM, bottom=True)
    # The surveyed return at 4.85 m sits on this slope.
    m.prism(square(3.3), 4.6, 5.05, TRIM, cap=False, roof=square(2.743))
    for i, side in enumerate(SIDES):
        block(m, side, 0, DECK, 1.95, .75, 3.85, GRANITE, 2.8, TRIM)
        a, b = (at(side, s, 4.95, 3.55) for s in (-.975, .975))
        c, d = (at(side, s, 5.3, 2.72) for s in (.975, -.975))
        m.quad(a, b, c, d, TRIM)
        for s, p, q in ((.975, b, c), (-.975, a, d)):
            r = at(side, s, 4.95, 2.72)
            m.tri(*((p, r, q) if s > 0 else (r, p, q)), TRIM)
        door = metal("76603c") if i == 1 else SHADE
        sheet(m, side, 0, 1.08, DECK+.12, 3.3, 3.57, door)
        if m.detail:
            for s in (-.62, .62):
                block(m, side, s, DECK, .16, .12, 2.3, TRIM, 3.55)
            block(m, side, 0, 3.4, 1.4, .12, .16, TRIM, 3.55)
            block(m, side, 0, 3.72, 1.05, .06, .85, TRIM, 3.55)
            block(m, side, 0, DECK, 1.3, .32, .12, TRIM, 3.55)
            if i == 1:
                sheet(m, side, 0, .035, DECK+.14, 3.28, 3.59, "493b27")
            for s in (-2.08, 2.08):
                for z in (2.2, 2.9, 3.6):
                    sheet(m, side, s, 2.1, z, z+.055, 3.2, "9c9a94")


def shaft(m):
    m.prism(square(half(5.05)), 5.05, 6.5, GRANITE, cap=TRIM, roof=square(half(6.5)))
    low, high = flutes(6.5), flutes(25.45)
    for i in range(len(low)):
        j = (i+1) % len(low)
        # Recessed faces are a little darker, as in weathered joints.
        tint = SHADE if i % 13 in (2, 6, 10) else GRANITE
        m.quad((*low[i], 6.5), (*low[j], 6.5), (*high[j], 25.45), (*high[i], 25.45), tint)
    for side in SIDES:
        for z in (11.5, 18.5):
            sheet(m, side, 0, .5, z, z+1.55, half(z)+.02, DARK, half(z+1.55)+.02)
            block(m, side, 0, z-.2, .84, .34, .2, TRIM, half(z)-.2)
            block(m, side, 0, z+1.55, .84, .32, .2, TRIM, half(z+1.55)-.2)
            if m.detail:
                for s in (-.31, .31):
                    block(m, side, s, z, .12, .27, 1.55, GRANITE, half(z)-.2)
                sheet(m, side, 0, .035, z, z+1.55, half(z)+.04, "687276", half(z+1.55)+.04)
        if m.detail:
            for u in (-.6, 0, .6):
                # Plain tapered corbels stand in for the carved torches.
                x, y, _ = at(side, u, 0, half(24)-.08)
                m.column(x, y, 23.15, .05, 1.8, TRIM, 6, .14, cap=False)
                m.column(x, y, 24.95, .22, .42, TRIM, 6, .24)
            for u in (-1.65, 1.65):
                sheet(m, side, u, .85, 6.95, 7.2, half(7)+.03, SHADE)


def clock(m):
    m.prism(square(2.2), 25.4, 25.62, TRIM, cap=False, roof=square(2.36), bottom=True)
    m.prism(square(2.36), 25.62, 25.8, TRIM)
    m.prism(square(2.24), 25.8, 28.85, GRANITE, cap=False)
    m.prism(square(2.36), 28.85, 29.1, TRIM, bottom=True)
    ink = VERDIGRIS
    for side in SIDES:
        d = 2.24
        block(m, side, 0, 25.95, 1.92, .1, 2.75, TRIM, d)
        sheet(m, side, 0, 1.7, 26.1, 28.55, d+.12, lit_stone("f3ecdb"))
        block(m, side, 0, 28.85, 2.0, .2, .62, TRIM, 2.2)
        zc, face = 27.32, d+.15
        # Twelve blank bronze markers follow the upright rectangular dial.
        for i in range(12):
            a = pi*i/6
            k = min(.68/max(abs(sin(a)), .001), 1.02/max(abs(cos(a)), .001))
            u, z = k*sin(a), zc + k*cos(a)
            sheet(m, side, u, .13, z-.12, z+.12, face, ink)
        for a, length, w in ((pi*2*(10+9/60)/12, .5, .05), (pi*2*9/60, .72, .035)):
            m.beam(at(side, -.1*sin(a), zc-.1*cos(a), face+.03),
                   at(side, length*sin(a), zc+length*cos(a), face+.03), w, ink, 4)
        # Uncarved stepped relief keeps the rhythm of the flanking figures.
        for s in (-1, 1):
            if m.detail:
                for j, (z, top) in enumerate(((26.05, 28.6), (26.3, 28.35), (26.7, 28.0))):
                    block(m, side, s*(2.0-.33*j), z, .27, .13-.025*j, top-z, TRIM, d)
            else:
                block(m, side, s*1.67, 26.2, .93, .1, 2.25, TRIM, d)
        if m.detail:
            for i in range(15):
                block(m, side, -2.03+.29*i, 25.42, .14, .12, .16, TRIM, 2.21)


def belfry(m):
    base, pier = 29.1, 1.08
    c = 2.1-pier/2
    m.cap(square(2.0), base+.02, "8a8780")
    # Dark frame and bells inside, visible between the columns.
    m.box(0, 0, base, 1.35, 1.35, 4.5, "363938", bottom=False, top=False)
    for x in (-c, c):
        for y in (-c, c):
            m.box(x, y, base, pier, pier, 5.1, GRANITE, top=TRIM, bottom=False)
            m.box(x, y, 34.2, pier+.1, pier+.1, .4, TRIM)
            m.column(x, y, 34.6, .52, .35, TRIM, 8, .46, cap=False, phase=pi/8)
            m.column(x, y, 34.95, .46, TOP-34.95, TRIM, 8, .2, phase=pi/8)
    n = 8 if m.detail else 4
    arch = [(-.36*cos(pi*i/n), 32.95+.36*sin(pi*i/n)) for i in range(n+1)]
    lower = [(-1.02, 32.75), (-.36, 32.75)] + arch + [(.36, 32.75), (1.02, 32.75)]

    def crown(u):
        return 34.46 - .26*min(1, abs(u)/1.02)**1.6
    for side in SIDES:
        d = 2.04
        block(m, side, 0, base, 2.04, .5, .6, TRIM, d-.46)
        for (u, z), (v, w) in zip(lower, lower[1:]):
            if v-u > .0001:
                m.quad(at(side, u, z, d), at(side, v, w, d), at(side, v, crown(v), d), at(side, u, crown(u), d), GRANITE)
                m.quad(at(side, u, crown(u), d), at(side, v, crown(v), d),
                       at(side, v, crown(v), d-.45), at(side, u, crown(u), d-.45), TRIM)
                m.quad(at(side, v, crown(v), d-.45), at(side, u, crown(u), d-.45), at(side, u, 33.6, d-.45), at(side, v, 33.6, d-.45), SHADE)
            m.quad(at(side, u, z, d-.45), at(side, v, w, d-.45), at(side, v, w, d), at(side, u, z, d), SHADE)
        for u in (-.36, .36, -.92, .92):
            x, y, _ = at(side, u, 0, d-.24)
            if m.detail:
                m.column(x, y, 29.7, .2, .16, TRIM, 8)
                m.column(x, y, 29.86, .155, 2.62, TRIM, 10, .135, cap=False)
                m.column(x, y, 32.48, .14, .27, TRIM, 8, .22)
            else:
                m.column(x, y, 29.7, .16, 3.05, TRIM, 6, cap=False)
        if m.detail:
            m.rail([at(side, u*1.5, 32.95+(z-32.95)*1.5, d+.03) for u, z in arch], .06, TRIM, 4)
            for s in (-1, 1):
                block(m, side, s*.7, 32.75, .72, .09, .17, TRIM, d)
                block(m, side, s*c, 29.75, .34, .07, 4.1, TRIM, 2.1)
                x, y, _ = at(side, s*.64, 0, 1.2)
                m.lathe(x, y, [(.3, 30.6), (.2, 30.85), (.16, 31.15), (.04, 31.25)], metal("8a6a3d"), 8)
    m.prism(square(1.62), 33.7, 34.42, "6a4d40", roof=square(.03))


def build(m):
    plaza(m)
    for x in (-6.95, 6.95):
        for y in (-6.85, 6.85):
            torchiere(m, x, y)
    flagpole(m, 0, 20.2, "plain")
    flagpole(m, 20.2, 0, "stripes")
    if m.detail:
        for x in (-4.4, 4.4):
            m.box(x, -6.7, 1.5, 2.6, .55, .14, "e1ddd2")
            for s in (-.95, .95):
                m.box(x+s, -6.7, DECK, .3, .42, .4, PLAIN, bottom=False)
    entrance(m)
    shaft(m)
    clock(m)
    belfry(m)
