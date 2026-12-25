"""Lincoln Financial Field · South Philadelphia, Pennsylvania.

The bowl is a twelve-sided figure that maps onto itself after a half turn.
Tiers are parallel offsets of one contour. Heights are NAVD88 metres measured
in the lidar and Z() takes them to the ground at midfield.
"""
from math import cos, hypot, pi, sin
from art import (
    along, brick, circle, curtain, display, edges, glass, lit, metal, pavers,
    rectangle, seats, turf, window,
)

PLACE = dict(name="Lincoln Financial Field", at=[-75.16746249432995, 39.90079735705082],
             angle=0, group="attraction", view=[0, 0, 14, 16.95, 50, -24],
             detail=205, anchor=[0, 0, 60], replace=[])

GROUND = 3.25
HALF = [(40.7, -73.5), (54.9, -60.1), (60.5, -20.9), (52, 37.5), (35, 73), (16.5, 82.5)]
BASE = HALF + [(-x, -y) for x, y in HALF]
TILT = .1588  # field axis, west of north

GREEN = "24564f"
CLUB = "77736f"
CONCRETE = "bdb5a6"
PALE = "d3cab8"
STEEL = metal("3b464e")
GREY = metal("8f9596")
DARK = metal("33393d")
SOFFIT = "4a4f50"


def Z(h):
    return h-GROUND


def frame(i):
    """Tangent, outward normal and contour distance of one side."""
    a, b = BASE[i % 12], BASE[(i+1) % 12]
    n = hypot(b[0]-a[0], b[1]-a[1])
    t = (b[0]-a[0])/n, (b[1]-a[1])/n
    n = t[1], -t[0]
    return t, n, a[0]*n[0]+a[1]*n[1]


def off(i, d):
    """Corner i of the bowl contour moved outward by d."""
    _, p, a = frame(i-1)
    _, q, b = frame(i)
    k = p[0]*q[1]-p[1]*q[0]
    return ((a+d)*q[1]-(b+d)*p[1])/k, ((b+d)*p[0]-(a+d)*q[0])/k


def pt(i, u, d):
    t, n, c = frame(i)
    return u*t[0]+(c+d)*n[0], u*t[1]+(c+d)*n[1]


def span(i, d, a=None, b=None):
    """One side at offset d. a and b cut it square at a tangent position."""
    return (off(i, d) if a is None else pt(i, a, d),
            off(i+1, d) if b is None else pt(i, b, d))


def strip(m, i, d0, z0, d1, z1, tint, a=None, b=None):
    p, q = span(i, d0, a, b)
    r, s = span(i, d1, a, b)
    m.quad((*p, Z(z0)), (*q, Z(z0)), (*s, Z(z1)), (*r, Z(z1)), tint)


def face(m, i, d, z0, z1, tint, a=None, b=None):
    strip(m, i, d, z0, d, z1, tint, a, b)


def rake(m, i, d0, z0, d1, z1, color, rows, aisles, a=None, b=None, ports=True):
    """Stepped seating with radial aisles, kept to a plain slope far away."""
    p, q = span(i, d0, a, b)
    r, s = span(i, d1, a, b)
    n = rows if m.detail else 1
    rise = (z1-z0)/n
    riser = "46685f" if color == GREEN else "6b6763"
    for j in range(n):
        k, l = j/n, (j+1)/n
        z = Z(z0+j*rise)
        e, f = along(p, r, k), along(q, s, k)
        g, h = along(p, r, l), along(q, s, l)
        if m.detail:
            m.quad((*e, z), (*f, z), (*f, z+rise), (*e, z+rise), riser)
            m.quad((*e, z+rise), (*f, z+rise), (*h, z+rise), (*g, z+rise), seats(color))
        else:
            m.quad((*e, z), (*f, z), (*h, z+rise), (*g, z+rise), seats(color))
    if not m.detail:
        return
    length = hypot(q[0]-p[0], q[1]-p[1])

    def mark(x, w, k, l, tint, up):
        def at(k, side):
            return (*along(along(p, r, k), along(q, s, k), x+side*w/length),
                    Z(z0+k*(z1-z0))+rise+up)
        m.quad(at(k, -1), at(k, 1), at(l, 1), at(l, -1), tint)
    for j in range(aisles):
        x = (j+.5)/aisles
        mark(x, .62, 0, 1, PALE, .05)
        if ports and j % 3 == 1:
            mark(x, 1.7, .16, .27, "34393a", .13)


def rooms(m, i, d, z0, h, bays, seed, a=None, b=None):
    """Dark suite glazing. The same few rooms are occupied at both scales."""
    p, q = span(i, d, a, b)
    # Inward faces run clockwise so that the panels look at the field.
    wall = m.wall(q, p)
    wall.panel(wall.length/2, Z(z0), wall.length, h, glass("2c3a40"), .02)
    w = wall.length/bays
    for j in range(bays):
        if (j*7+seed*5) % 11 < 3:
            wall.panel((j+.5)*w, Z(z0)+.35, w*.72, h-.8, window("e6c48c"), .12)


def board(m, i, d, z0, z1, a, b):
    """A blank video board framed in steel."""
    wall = m.wall(pt(i, b, d), pt(i, a, d))
    wall.panel(wall.length/2, Z(z0), wall.length, z1-z0, DARK, .1)
    wall.panel(wall.length/2, Z(z0)+.7, wall.length-2, z1-z0-1.4, display("2d6b66"), .22)


def gridiron(m, z):
    c, s = cos(TILT), sin(TILT)
    white = "f3f5ea"

    def spin(x, y):
        return x*c-y*s, x*s+y*c

    def mark(x, y, w, d, tint=white, up=.06):
        m.cap([spin(*p) for p in rectangle(x, y, w, d)], z+up, tint)
    ring = [(-37, 52.5), (-42, 27.5), (-31.4, -36.2), (-19, -61.2),
            (37, -52.5), (42, -27.5), (31.4, 36.2), (19, 61.2)]
    m.cap(ring, z, turf("4c8344"))
    for j in range(10):
        mark(0, (j-4.5)*9.144, 48.77, 9.144, turf("5f9a4c" if j % 2 else "548d45"), .03)
    for e in (-1, 1):
        mark(0, e*50.29, 48.77, 9.144, turf("1f5a50"), .03)
        mark(0, e*55.6, 52.3, 1.5)
        mark(e*25.3, 0, 1.8, 112.7)
        x, y = spin(0, e*56.9)
        u, v = spin(0, e*54.86)
        gold = "f0cf4a"
        m.wire((x, y, z), (x, y, z+3.05), .15, gold)
        m.wire((x, y, z+3.05), (u, v, z+3.05), .12, gold)
        l, r = spin(-2.82, e*54.86), spin(2.82, e*54.86)
        m.wire((*l, z+3.05), (*r, z+3.05), .1, gold)
        for p in (l, r):
            m.wire((*p, z+3.05), (*p, z+13.7), .1, gold)
    for j in range(-10, 11):
        if m.detail or j % 2 == 0:
            mark(0, j*4.572, 48.77, .3)
    if m.detail:
        for j in range(-9, 10):
            if j % 2 == 0:
                for x in (-14, 14):
                    mark(x, j*4.572+1.1, 1.3, .7)


# Roof edges on the east side: north tip, two folds, south tip.
INNER = [(63, 108), (81.5, 47), (92.5, -20.5), (92.5, -93)]
RIDGE = [(64.5, 124.5), (96, 51.5), (107, -20.5), (99, -97.5)]
EAVE = [(66, 126), (101.5, 53.5), (112.5, -20.5), (101, -100)]
TUBE = [(66, 130.5), (104.3, 57), (117, -22), (102, -104.5)]


def sideline(m, s):
    """One long stand with its winged roof. s=-1 is the half turn to the west."""
    k = 1 if s > 0 else 7

    def turn(p):
        return s*p[0], s*p[1]

    def at(path, seg, t):
        return turn(along(path[seg], path[seg+1], t))
    for j in range(3):
        i = k+j
        n = (5, 7, 5)[j]
        rake(m, i, 8, 18, 24, 26, CLUB, 5, n)
        rake(m, i, 27.2, 35.3, 47, 48, GREEN, 7, n)
        face(m, i, 8, 16.9, 18.1, PALE)
        strip(m, i, 14, 17, 8, 16.9, SOFFIT)
        rooms(m, i, 14, 11, 6, 2*n, i)
        rooms(m, i, 24.6, 26.4, 5.4, 3*n, i+3)
        strip(m, i, 24.6, 31.8, 23, 32, SOFFIT)
        face(m, i, 23, 32, 33.5, PALE)
        if m.detail:
            wall = m.wall(*span(i, 22.9)[::-1])
            wall.panel(wall.length/2, Z(32.4), wall.length-1, .75, display("28645d"), .06)
        strip(m, i, 23, 33.5, 27.2, 33.5, CONCRETE)
        face(m, i, 27.2, 33.5, 35.3, PALE)
        # Pale underside of the top deck above the open terrace.
        strip(m, i, 47, 47, 31, 34.6, "c9c1b0")
        face(m, i, 47, 47, 49, PALE)
        face(m, i, 31, 33.5, 34.7, "777873")
        strip(m, i, 27.2, 33.45, 50.5, 33.45, "9c9b95")
    for i in (k, k+3):
        # End frames of the club block and the upper deck.
        def v(d, z):
            return (*off(i, d), Z(z))
        m.quad(v(14, 10.7), v(50.5, 10.7), v(50.5, 33.5), v(14, 21), "70797c")
        m.tri(v(14, 21), v(50.5, 33.5), v(24, 33.5), "70797c")
        # Glazed landings on the cut end, face outward at either corner.
        far = i != k
        p, q = off(i, 14), off(i, 50.5)
        wall = m.wall(q, p) if far else m.wall(p, q)
        for z in (12, 16.6, 21.2, 25.6):
            w = .9 if z < 20 else .58
            c = .5 if z < 20 else .32 if far else .68
            wall.panel(wall.length*c, Z(z), wall.length*w, 3.4, glass("33424a"), .12)
        m.quad(v(27.2, 33.9), v(47, 47), v(47, 48.4), v(27.2, 35.3), PALE)
    # Glazed club front: brick piers alternate with steel mullions over arches.
    for j in range(3):
        i = k+j
        a, b = span(i, 50.5)
        wall = m.wall(a, b)
        n = (6, 8, 8)[j]
        w = wall.length/n
        wall.panel(wall.length/2, Z(10.7), wall.length, 7, DARK, 0)
        wall.panel(wall.length/2, Z(17.7), wall.length, 14.8, curtain("6d8583"), 0)
        wall.panel(wall.length/2, Z(32.5), wall.length, 1.6, STEEL, .25)
        if m.detail:
            for z in (21.4, 25, 28.7):
                wall.panel(wall.length/2, Z(z), wall.length, .28, STEEL, .1)
        for u in range(n):
            if m.detail:
                wall.arch((u+.5)*w, Z(10.7), w-2, 5.9, glass("1f2629"), .08, 5)
            else:
                wall.panel((u+.5)*w, Z(10.7), w-2, 5, glass("1f2629"), .08)
        for u in range(n+1):
            if u % 2 == 0:
                wall.box(min(max(u*w, .9), wall.length-.9), Z(10.7), 1.8, 1.1, 23.6,
                         brick("b8683f"), .35)
            elif m.detail:
                wall.box(u*w, Z(10.7), .7, .7, 23, STEEL, .35)
        # Raking columns carry the tube outside the roof and stay it from above.
        seg = 2-j
        for u in range(n+(j == 2)):
            f = 1-u/n
            if seg == 0:
                f = .26+.74*f
            elif seg == 2:
                f *= .78
            foot = (*along(a, b, u/n), Z(33.5))
            top = (*at(TUBE, seg, f), Z(58.8))
            back = (*at(RIDGE, seg, f), Z(56.5))
            deck = (*along(*span(i, 45.5), u/n), Z(46))
            if m.detail:
                m.beam(foot, top, .46, STEEL, 3)
                m.wire(foot, deck, .3, STEEL)
                m.wire(top, back, .22, STEEL)
            elif u % 2 == 0:
                m.wire(foot, top, .42, STEEL)
    for q in range(3):
        a, b = at(INNER, q, 0), at(INNER, q, 1)
        c, d = at(RIDGE, q, 0), at(RIDGE, q, 1)
        e, f = at(EAVE, q, 0), at(EAVE, q, 1)
        white = metal("e2e4e0")
        m.quad((*a, Z(56.6)), (*c, Z(56)), (*d, Z(56)), (*b, Z(56.6)), white)
        m.quad((*c, Z(53.5)), (*e, Z(52.1)), (*f, Z(52.1)), (*d, Z(53.5)), white)
        m.quad((*c, Z(53.5)), (*d, Z(53.5)), (*d, Z(56)), (*c, Z(56)), GREY)
        m.quad((*a, Z(54.9)), (*b, Z(54.9)), (*d, Z(53.2)), (*c, Z(53.2)), SOFFIT)
        m.quad((*c, Z(53.2)), (*d, Z(53.2)), (*f, Z(51.6)), (*e, Z(51.6)), SOFFIT)
        m.quad((*b, Z(54.9)), (*a, Z(54.9)), (*a, Z(56.6)), (*b, Z(56.6)), STEEL)
        m.quad((*e, Z(51.6)), (*f, Z(51.6)), (*f, Z(52.1)), (*e, Z(52.1)), GREY)

        def on(t, r):
            return (*along(along(a, b, t), along(c, d, t), r), Z(56.6-.6*r)+.14)
        # Solar arrays at both ends flank a plain slate field.
        cells = [(.06, .94)] if q == 1 or not m.detail else [
            (.1+j*.275, .1+(j+1)*.275-.015) for j in range(3)]
        for lo, hi in cells:
            r0, r1 = (.12, .88) if q == 1 else (.26, .8)
            m.quad(on(lo, r0), on(lo, r1), on(hi, r1), on(hi, r0),
                   metal("7f8d94") if q == 1 else glass("26333f"))
        # Floodlights hang in a line from the inner edge.
        length = hypot(b[0]-a[0], b[1]-a[1])
        n = max(4, int(length/7.4))
        wall = m.wall(b, a)
        for j in range(n):
            if m.detail or j % 2 == 0:
                wall.panel((j+.5)*length/n, Z(53.7), 3.1, 1, lit("fff3d9"), .12)
        if m.detail:
            wall.panel(length/2, Z(53.3), length, .3, STEEL, .2)
    tips = [(*turn(p), Z(58.8)) for p in TUBE]
    if m.detail:
        m.rail(tips, .42, STEEL, 4)
    else:
        for a, b in zip(tips, tips[1:]):
            m.wire(a, b, .4, STEEL)
    for q in (0, -1):
        m.wire(tips[q], (*turn(EAVE[q]), Z(52)), .3, STEEL)
        m.wire(tips[q], (*turn(INNER[q]), Z(55)), .3, STEEL)
        # Tapered ends close under the last fold.
        a, c, e = turn(INNER[q]), turn(RIDGE[q]), turn(EAVE[q])
        m.quad((*a, Z(54.9)), (*c, Z(53.2)), (*c, Z(56)), (*a, Z(56.6)), STEEL)


def fly(m, i, d, z, z1, n, a, b):
    """Raked ribs and raked light masts behind an open end stand."""
    for j in range(n):
        u = a+(b-a)*(j+.5)/n
        p, q = pt(i, u, d-9), pt(i, u, d)
        r = pt(i, u, d+1.5)
        if m.detail:
            m.beam((*p, Z(z1)), (*q, Z(z-1.2)), .4, STEEL, 3)
            m.wire((*q, Z(z-1.2)), (*r, Z(z+6)), .16, STEEL)
            x, y = pt(i, u, d+.7)
            m.box(x, y, Z(z+3.4), 1.3, 1, .9, lit("fff1d2"), frame(i)[0][1])
        else:
            m.wire((*q, Z(z-1.2)), (*r, Z(z+6)), .16, STEEL)


def south(m):
    # Second flight behind the south lower bowl, and the wrapped middle deck.
    rake(m, 11, 11.5, 11.9, 18.5, 14.6, GREEN, 3, 5, -31, 16, False)
    rake(m, 0, 8, 18, 24, 26, CLUB, 5, 2)
    rake(m, 11, 8, 18, 24, 26, CLUB, 5, 1, 17)
    for i, a in ((0, None), (11, 17)):
        face(m, i, 8, 16.9, 18.1, PALE, a)
        strip(m, i, 14, 17, 8, 16.9, SOFFIT, a)
        rooms(m, i, 14, 11, 6, 6 if i == 0 else 4, i, a)
    m.quad((*pt(11, 17, 8), Z(11)), (*pt(11, 17, 24), Z(11)),
           (*pt(11, 17, 24), Z(26)), (*pt(11, 17, 8), Z(18)), GREY)
    board(m, 11, 19.2, 15.6, 23.9, -31, 16.5)
    rake(m, 11, 19.5, 24.1, 24, 26, GREEN, 3, 6, None, 17, False)
    for i in (11, 0):
        n = 7 if i == 11 else 2
        rooms(m, i, 24.6, 26.4, 5.4, 3*n, i+1)
        strip(m, i, 24.6, 31.8, 23, 32, SOFFIT)
        face(m, i, 23, 32, 33.5, PALE)
        strip(m, i, 23, 33.5, 27.2, 33.5, CONCRETE)
        face(m, i, 27.2, 33.5, 35.4, PALE)
        rake(m, i, 27.2, 35.4, 41.5, 44.6, GREEN, 6, n)
        strip(m, i, 41.5, 43.6, 31, 34.6, "c9c1b0")
        face(m, i, 41.5, 43.6, 45.6, PALE)
        strip(m, i, 27.2, 33.45, 47.5, 33.45, "8f918e")
        # Woven dark screen. It leans out over the podium and is cut at an angle.
        c, d = span(i, 48.6)
        e, f = span(i, 45.6)
        if i == 11:
            c, e = (-75, -141.5), pt(11, -79, 45.6)
        else:
            d, f = (92.5, -92.6), along(e, f, .62)
        z0, z1 = Z(10.9), Z(34.4)
        m.quad((*e, z0), (*f, z0), (*d, z1), (*c, z1), DARK)
        if m.detail:
            n = 16 if i == 11 else 4
            _, out, _ = frame(i)

            def web(t, v):
                x, y = along(along(e, f, t), along(c, d, t), v)
                return x+out[0]*.18, y+out[1]*.18, z0+(z1-z0)*v
            k = 4
            for j in range(-k, n+1):
                lo, hi = max(0, -j/k), min(1, (n-j)/k)
                if hi-lo > .05:
                    m.wire(web((j+lo*k)/n, lo), web((j+hi*k)/n, hi), .15, "737c80")
                    m.wire(web(1-(j+lo*k)/n, lo), web(1-(j+hi*k)/n, hi), .15, "737c80")
        face(m, i, 40, 10.7, 33.4, SOFFIT)
        # Rooftop plant between the stand and screen.
        for u in ((-28, -8) if i == 11 else (0,)):
            x, y = pt(i, u, 40)
            m.box(x, y, Z(33.4), 17, 4.4, 3.9, GREY, frame(i)[0][1])
    wing = [(-67, -138.5), (-44, -134.8), (-45, -124.3), (-66.5, -127.7)]
    for z in ((15, 19.9, 24.4, 28.9) if m.detail else (19.9, 28.9)):
        t = (z-10.9)/23.5
        wing[0], wing[1] = pt(11, -76-14*t, 45+2.6*t), pt(11, -64, 45+2.6*t)
        wing[3] = -56.5-12*t, -126.2-1.6*t
        m.prism(wing, Z(z)-.4, Z(z), GREY, "92948f", bottom=True)
    for x, y in wing[2:3]+[(-56, -127)]:
        m.box(x*.985, y*.985, Z(10.7), .8, .8, 18.2, STEEL, top=False)
    fly(m, 11, 41.5, 45.6, 34.2, 7, -38, 38)
    fly(m, 0, 41.5, 45.6, 34.2, 3, -13, 15)
    # Stacked standing decks turn the open southwest corner.
    stack(m, 10, 20.5, 34, 5, 28, (16.4, 20.4))
    rake(m, 10, 20.3, 24.4, 36, 30, GREEN, 5, 3, 5, None, False)
    strip(m, 10, 36, 28.9, 20.3, 24, SOFFIT, 5)
    face(m, 10, 36, 28.6, 30.8, PALE, 5)
    rake(m, 10, 11.5, 11.9, 18.5, 14.6, GREEN, 3, 3, 5, None, False)
    a, b = (-63.5, -106.5), (-31, -121.5)
    m.box((a[0]+b[0])/2, (a[1]+b[1])/2, Z(32.8), hypot(b[0]-a[0], b[1]-a[1]), 3.2, .8,
          GREY, -.432)


def stack(m, i, d0, d1, a, b, levels):
    """Open party decks between two stands."""
    for z in levels:
        ring = [pt(i, a, d0), pt(i, b, d0), pt(i, b, d1), pt(i, a, d1)][::-1]
        m.prism(ring, Z(z)-.55, Z(z), PALE, CONCRETE, bottom=True)
        if m.detail:
            rake(m, i, d0+.3, z+.1, d0+4, z+1.5, GREEN, 2, 3, a, b, False)
    for u in (a+1, (a+b)/2, b-1):
        for d in (d0+4.8, d1-.6):
            x, y = pt(i, u, d)
            m.box(x, y, Z(10.7), .7, .7, levels[-1]-11.2, STEEL, top=False, bottom=False)


def north(m):
    board(m, 5, 13.3, 15.6, 25, -33, 25)
    # The seats start at the west wall and widen along the mitred east edge.
    # Sides run counterclockwise, so the high tangent end lies to the west.
    rake(m, 5, 13.5, 25.9, 17, 27.4, GREEN, 2, 6, None, 25, False)
    face(m, 5, 13.5, 25, 26, PALE, None, 25)
    face(m, 5, 17.3, 27.4, 29.2, PALE, None, 25)
    rake(m, 5, 17.3, 29.2, 38.5, 44.4, GREEN, 7, 6, None, 25)
    strip(m, 5, 38.5, 43.4, 24, 32, "c9c1b0", None, 25)
    face(m, 5, 38.5, 43.4, 45.6, PALE, None, 25)
    strip(m, 5, 13.5, 25.3, 24, 32, SOFFIT, None, 25)
    strip(m, 5, 24, 31.6, 46, 31.6, "93958f", None, 25)
    x, y = pt(5, 0, 37)
    m.box(x, y, Z(44.2), 6.4, 4.2, 2.9, PALE, frame(11)[0][1])
    for u in (None, 25):
        def v(d, z):
            return (*(off(5, d) if u is None else pt(5, u, d)), Z(z))
        m.quad(v(13.5, 10.7), v(46, 10.7), v(46, 31.6), v(13.5, 25.9), GREY)
        m.quad(v(13.5, 25.3), v(38.5, 43.4), v(38.5, 44.4), v(17.3, 29.2), PALE)
    a, b = span(5, 46, None, 25)
    wall = m.wall(a, b)
    L = wall.length
    wall.panel(L/2, Z(3), L, 7.7, "85898a", 0)
    wall.panel(L/2, Z(10.7), L, 15.6, DARK, 0)
    wall.panel(L/2, Z(26.3), L, 5.6, GREY, 0)
    for j in range(6):
        w = L/6
        if m.detail:
            wall.arch((j+.5)*w, Z(10.7), w-2.7, 14.5, curtain("73858a"), .1, 8)
        else:
            wall.panel((j+.5)*w, Z(10.7), w-2.7, 12.5, curtain("73858a"), .1)
    for j in range(7):
        s = min(max(j*L/6, 1.2), L-1.2)
        wall.box(s, Z(4), 2.1, 1.2, 22.8, brick("b8683f"), .4)
    # Low gate canopies in three runs.
    for j in range(3):
        x, y = wall.xy(L*(j+.5)/3, 3.8)
        m.box(x, y, Z(9.1), L/3-2, 6.6, .8, GREY, wall.angle)
        m.box(x, y, Z(4), L/3-4, .5, 5.1, glass("35444a"), wall.angle, top=False)
    fly(m, 5, 38.5, 45.4, 32, 8, -39, 24)
    # Northeast party decks beneath a canopy.
    stack(m, 4, 15.7, 27, 4, 25, (15, 19, 23, 27.4))
    ring = [pt(4, 4, 25.8), pt(4, 25, 25.8), pt(4, 25, 32), pt(4, 4, 32)][::-1]
    m.prism(ring, Z(31.4), Z(32.3), DARK, GREY, bottom=True)
    for u in (5, 24):
        for d in (26.6, 31.2):
            x, y = pt(4, u, d)
            m.box(x, y, Z(10.7), .6, .6, 20.8, STEEL, top=False, bottom=False)
    # Extra rows at the plaza rim to the northwest.
    rake(m, 6, 14, 13.8, 20.5, 16.8, GREEN, 4, 1, None, -10, False)
    face(m, 6, 14, 10.7, 13.8, PALE, None, -10)
    face(m, 6, 20.5, 10.7, 17, PALE, None, -10)


def beacon(m):
    """Open steel tower with a round lookout and a dark screen."""
    legs = [(-61.5, 112), (-59, 97.5), (-53, 98.5), (-55, 112.5)]
    m.prism([(-56, 97.5), (-45.5, 98.7), (-46.5, 116), (-56.5, 114.6)], Z(4), Z(35.5), GREY)
    m.column(-57, 100.5, Z(26.6), 8.6, 1.7, GREY, 14 if m.detail else 10, cap="9b8c78")
    if m.detail:
        m.edge(circle(-57, 100.5, 8.4, 14), Z(29.4), .09, "c5d3d2", 3)
    for x, y in legs:
        m.box(x, y, Z(10.7), .75, .75, 41.1, STEEL)
    for z in ((18, 31.8, 38.1, 42.6, 47.2, 51.7) if m.detail else (31.8, 51.7)):
        for (a, b) in edges(legs):
            m.wire((*a, Z(z)), (*b, Z(z)), .24, STEEL)
    m.box(-60, 105, Z(34), 1.2, 9, 17, display("2b5d63"), .17)


def stair(m, ring, top):
    """An open switchback stair, stacked landings held by a steel cage."""
    for z in ((15.3, 19.9, 24.4, top) if m.detail else (19.9, top)):
        m.prism(ring, Z(z)-.4, Z(z), GREY, "a2a39c", bottom=True)
    for x, y in ring:
        m.box(x, y, Z(3), .7, .7, top-3, STEEL)
    if m.detail:
        a, b, c, d = ring
        for j, z in enumerate((10.7, 15.3, 19.9, 24.4)):
            l, r = (along(a, d, .5), along(b, c, .5))
            if j % 2:
                l, r = r, l
            hi = (15.3, 19.9, 24.4, top)[j]
            m.beam((*along(l, r, .12), Z(z)), (*along(l, r, .88), Z(hi)-.3), .55, "aaa89f", 3)


def tower(m, high, mid, low, h=42.6):
    """Corrugated service tower stepping down to its stair."""
    m.prism(high, Z(3), Z(h), metal("a1a5a5"))
    m.prism(mid, Z(3), Z(36), GREY)
    stair(m, low, 28.9)


def flight(m, a, b, out, run, z0, z1, n):
    """Broad entrance steps from edge ab, descending toward out."""
    n = n if m.detail else 3
    for j in range(n):
        p, q = j*run/n, (j+1)*run/n
        ring = [(a[0]+out[0]*p, a[1]+out[1]*p), (b[0]+out[0]*p, b[1]+out[1]*p),
                (b[0]+out[0]*q, b[1]+out[1]*q), (a[0]+out[0]*q, a[1]+out[1]*q)]
        m.prism(ring, Z(z0)-1, Z(z1+(z0-z1)*(j+1)/(n+1)), "b3ac9e", "c8c0b0")


def snap(m, q=.04):
    """Share a 4 cm lattice, finer than the survey, so the mesh packs well."""
    m.faces = [(*[tuple(round(v/q)*q for v in p) for p in f[:3]], f[3]) for f in m.faces]


def build(m):
    gridiron(m, .97)
    # Walkway round the turf and the continuous lower bowl.
    floor = [off(i, -15.9) for i in range(12)]
    m.cap(floor, .93, "a3a59f")
    rise = [.93]*12
    rise[4] = rise[5] = 1.3
    near = [off(i, -19) for i in range(12)]
    for i in range(3, 6):
        k = (i+1) % 12
        m.quad((*near[i], .93), (*floor[i], rise[i]), (*floor[k], rise[k]), (*near[k], .93), "a3a59f")
    for i in range(12):
        n = (2, 5, 7, 5, 3, 7, 2, 5, 7, 5, 3, 7)[i]
        rake(m, i, -16, 4.7, 10.2, 11, GREEN, 7, n)
        face(m, i, -16, 3.3, 4.8, "23413f")
    # Main concourse, with open plazas at the two northern corners.
    rim = ([off(i, 51) for i in (1, 2, 3, 4)]
           + [(58, 108.5), (49, 125), (36, 119), (29.5, 132), (24.5, 131.5)]
           + [pt(5, 25, 46), (-64, 104), (-72, 102.5), (-87, 95.5)]
           + [off(i, 51) for i in (7, 8, 9, 10)]
           + [pt(10, 5, 36), (-45, -124.3), (-64, -127.4), pt(11, -79, 45.6)]
           + [off(0, 45.6), along(off(0, 45.6), off(1, 45.6), .95)])
    hole = [off(i, 10) for i in range(12)][::-1]
    m.cap(rim, Z(10.7), pavers("bcb4a4"), [hole])
    band = "8a8e8e"
    m.sides(rim, Z(1), rim, Z(10.7), band)
    if m.detail:
        for z in (5.5, 8.5):
            for a, b in edges(rim):
                if hypot(b[0]-a[0], b[1]-a[1]) > 16:
                    m.wall(a, b).panel(hypot(b[0]-a[0], b[1]-a[1])/2, Z(z),
                                       hypot(b[0]-a[0], b[1]-a[1]), .35, "6e7375", .07)
    sideline(m, 1)
    sideline(m, -1)
    south(m)
    north(m)
    beacon(m)
    # East tower, then the pair on the street front.
    tower(m, [(110.5, 1.5), (121, 1.5), (124.5, 25), (111, 23.5)],
          [(111, 23.5), (124.5, 25), (126.5, 41), (113.5, 42.5)],
          [(114, 43), (127, 41.5), (128, 54), (115.5, 54.5)])
    tower(m, [(-108.5, -69.5), (-96, -67.5), (-103, -51.5), (-111, -52)],
          [(-106, -83.5), (-89, -81.5), (-96, -67.5), (-108.5, -69.5)],
          [(-104, -97.5), (-91.5, -95), (-90, -82), (-105.5, -84)])
    m.prism([(-121.5, 16.5), (-113, 17), (-112, 31.5), (-124, 30)], Z(3), Z(42.6), metal("a1a5a5"))
    m.prism([(-124, 30), (-111, 31.5), (-113, 50.5), (-127, 50)], Z(3), Z(33.5), GREY)
    stair(m, [(-127, 50.5), (-115.5, 51), (-117.5, 72), (-128.5, 70.5)], 28.9)
    stair(m, [(58, 108.5), (64, 125.5), (52, 145.5), (42.5, 141)], 28.9)
    # Blank dark banner frames on the tower fronts.
    for a, b, z, h in (((-108.5, -69.5), (-106, -83.5), 9, 20), ((-127, 50), (-124, 30), 9, 19),
                       ((124.5, 25), (126.5, 41), 9, 20)):
        wall = m.wall(a, b)
        wall.panel(wall.length/2, Z(z), wall.length-2.5, h, "4c5759", .15)
    # West club terrace and the stairs down to the forecourt.
    m.prism([pt(8, -30, 51), pt(8, -30, 59.3), pt(8, 32, 59.3), pt(8, 32, 51)][::-1],
            Z(2.5), Z(10.7), band, pavers("bcb4a4"))
    _, n, _ = frame(8)
    flight(m, pt(8, -17, 59.3), pt(8, 17, 59.3), n, 12, 4.5, 10.7, 10)
    flight(m, (-72, 102.5), (-87, 95.5), (-.42, .907), 12, 4.4, 10.7, 10)
    flight(m, (49, 125), (36, 119), (-.42, .907), 11.5, 4.3, 10.7, 10)
    # Forecourt trees at their surveyed positions.
    with m.drape():
        # Paved gate forecourt, simplified, from the west steps to the north gates.
        m.cap([(-138, -46), (-100, -46), (-100, 60), (-84, 92), (-40, 116), (56, 130),
               (50, 150), (-124, 126)], .1, pavers("c6bfb0"))
        for x, y, h in TREES:
            m.tree(x, y, 0, h, "oak")
    # Floodlit bowl.
    for s in (-1, 1):
        for x, y in ((14, 40), (17, 13), (22, -14), (14, -41)):
            m.light(s*x, s*y, Z(5), 33, "a9a999")
    for x, y in ((-80, 92), (45, 118), (-122, -4), (-8, 132)):
        m.light(x, y, Z(14), 15, "ffd6a0", True)
    snap(m)


TREES = [
    (-115.5, -80.0, 5.8), (-113.5, -89.5, 6.8), (-112.0, -98.0, 6.0), (-107.0, -107.0, 5.6),
    (-117.0, -110.5, 3.8), (-103.0, -115.5, 6.9), (-98.5, -123.5, 5.1), (-94.5, -132.0, 6.3),
    (-90.0, -141.0, 6.5), (-86.5, -149.5, 5.0), (-123.0, -91.5, 3.6), (-122.0, -98.5, 3.5),
    (-127.0, -82.0, 4.4), (-128.0, 141.0, 4.8), (-128.5, 132.5, 4.9), (-131.0, 123.0, 5.2),
    (-132.0, 114.0, 5.1), (-134.0, 105.0, 5.1), (91.0, 83.0, 6.2), (95.5, 77.5, 7.5),
]
