"""Eero Saarinen's windowless brick drum, its moat, glazed narthex and long wall.

Local -X looks across Kresge Oval. +X runs along the narthex to the wall.
Radii, levels and plan come from USGS laser returns. The arches and glazing
bars are drawn by eye. The Roszak bell tower is a sculpture and is left out.
"""
from random import Random
from math import cos, sin, pi, tau, sqrt, radians
from art import brick, metal, glass, warm, water, circle, rectangle

R = 8.24            # outer brick face
TOP, ROOF = 10.35, 9.6
MOAT, CURB = 11.25, 11.85
PASSAGE = 1.8       # half width of the narthex
WALL = 21.05        # inner face of the long wall
SKY = (-3.32, -.49)

PLACE = dict(
    name="MIT Chapel",
    at=[-71.0941493, 42.3583165],
    angle=24.3,
    group="landmark",
    order=70,
    detail=62,
    view=[2, 0, 4.6, 19.95, 63, 38],
    anchor=[0, 0, 11.6],
    # No survey building stands here. Clear only the trees and lamps that
    # would pierce the drum, moat, narthex, landings or the wall itself.
    replace=[],
    clear=[circle(0, 0, CURB, 20), [16.3, 0, 9.6, 4.4], [16.8, 0, 2.7, 23],
           [21.38, -.9, 1.3, 51.2]],
)

BRICK = brick("a2604d")
RING = "8a4b3e"
SOFFIT = "7d463a"
PLASTER = "d3c3a3"
CONCRETE = "c9c3b6"
COPING = metal("6d7573")
STEEL = metal("a9aba6")
DARK = glass("39474c")

# Bearing from the axis facing the oval, width, height. The tall openings
# are half circles. The low ones are shallow segments.
ARCHES = [(0, 1.45, 1.55), (-25, 4.2, 2.45), (25.5, 4.4, 2.55),
          (-56, 3.6, .95), (57, 3.3, .85), (-86, 4.3, 1.05), (85, 4.0, 1.0),
          (-113, 2.4, .8), (113, 3.4, .95), (-138, 3.5, .95), (137, 2.5, .8)]


def polar(a, r=R):
    return (-r*cos(a), -r*sin(a))


def profile(width, height, n):
    """Half-angle offsets and heights of one opening, left to right."""
    half = width/2
    rise = min(half, height)
    rad = (half*half+rise*rise)/(2*rise)
    yield -half/R, 0
    for i in range(n+1):
        t = -cos(pi*i/n)*half
        yield t/R, height-rise+sqrt(max(0, rad*rad-t*t))-rad+rise
    yield half/R, 0


def drum(m):
    n = 12 if m.detail else 6
    stops = []
    for deg, width, height in sorted(ARCHES):
        a = radians(deg)
        height += .22  # stand clear of the raised water
        stops.append([(a+t, z) for t, z in profile(width, height, n)])
    # One continuous skin. Its lower edge follows every opening.
    for k, arch in enumerate(stops):
        for (a, z), (b, w) in zip(arch, arch[1:]):
            p, q = polar(a), polar(b)
            m.quad((*p, z), (*q, w), (*q, TOP), (*p, TOP), BRICK)
            u, v = polar(a, 7.72), polar(b, 7.72)
            m.quad((*u, z), (*v, w), (*q, w), (*p, z), SOFFIT)
            m.quad((*u, .02), (*v, .02), (*v, w), (*u, z), PLASTER)
            if m.detail:
                # A flush ring of upright headers around the opening.
                def ring(t, h):
                    c = (arch[0][0]+arch[-1][0])/2
                    half = (arch[-1][0]-arch[0][0])/2
                    f = (t-c)/half
                    return (*polar(c+(t-c)*(1+.23/(half*R)), R+.045),
                            h+.27*sqrt(max(0, 1-f*f))+.03)
                m.quad((*polar(a, R+.045), z), (*polar(b, R+.045), w),
                       ring(b, w), ring(a, z), RING)
        a, b = arch[-1][0], stops[(k+1) % len(stops)][0][0]
        if b < a:
            b += tau
        steps = max(1, round((b-a)/(.055 if m.detail else .13)))
        for i in range(steps):
            p, q = polar(a+(b-a)*i/steps), polar(a+(b-a)*(i+1)/steps)
            m.quad((*p, 0), (*q, 0), (*q, TOP), (*p, TOP), BRICK)


def annulus(m, r1, r2, z1, z2, paint, n):
    a, b = circle(0, 0, r1, n), circle(0, 0, r2, n)
    for i in range(n):
        j = (i+1) % n
        m.quad((*a[i], z1), (*b[i], z2), (*b[j], z2), (*a[j], z1), paint)


def tube(m, r, z1, z2, paint, n, inward=False):
    a = circle(0, 0, r, n)
    for i in range(n):
        p, q = a[i], a[(i+1) % n]
        if inward:
            p, q = q, p
        m.quad((*p, z1), (*q, z1), (*q, z2), (*p, z2), paint)


def roof(m):
    n = 96 if m.detail else 40
    m.cap(circle(0, 0, 7.84, n), ROOF, "e6e5df")
    tube(m, 7.84, ROOF, TOP+.09, "c9c8c1", n, True)
    annulus(m, 7.84, R+.09, TOP+.09, TOP+.09, COPING, n)
    tube(m, R+.09, TOP-.09, TOP+.09, COPING, n)
    # Round skylight over the altar.
    x, y = SKY
    k = 24 if m.detail else 12
    m.column(x, y, ROOF, 1.72, .32, "bfc2bd", k)
    m.column(x, y, ROOF+.32, 1.55, .4, glass("8fa5a9"), k, .12)
    if m.detail:
        for i in range(8):
            a = tau*i/8
            m.beam((x+1.55*cos(a), y+1.55*sin(a), ROOF+.35),
                   (x+.12*cos(a), y+.12*sin(a), ROOF+.75), .035, STEEL, 3)
        # Seams of the white membrane, and small drains.
        for i in range(-3, 4):
            v = i*1.95+.4
            h = sqrt(7.7**2-v*v)
            spans = [(-h, h)]
            if abs(v-SKY[1]) < 1.95:
                w = sqrt(1.95**2-(v-SKY[1])**2)
                spans = [(-h, SKY[0]-w), (SKY[0]+w, h)]
            for s, e in spans:
                m.quad((s, v-.035, ROOF+.03), (e, v-.035, ROOF+.03),
                       (e, v+.035, ROOF+.03), (s, v+.035, ROOF+.03), "d3d3cd")
        for px, py in ((3.9, 3.7), (3.7, -4.1)):
            m.column(px, py, ROOF, .2, .1, STEEL, 8)


def moat(m):
    n = 80 if m.detail else 36
    # The real basin sits below grade. The map has no hole, so the water
    # rests just above the lawn inside a low curb.
    annulus(m, 7.6, MOAT, .26, .26, water("5f8583"), n)
    tube(m, MOAT, .2, .46, "aaa394", n, True)
    annulus(m, MOAT, CURB, .46, .46, CONCRETE, n)
    tube(m, CURB, -.4, .46, CONCRETE, n)


def narthex(m):
    x0, x1 = 7.95, WALL
    door = 16.75
    m.box((x0+x1)/2, 0, -.3, x1-x0, PASSAGE*2-.1, .75, CONCRETE)
    m.box((x0+x1)/2, 0, .45, x1-x0, PASSAGE*2-.22, 2.33, DARK, top=False, bottom=False)
    m.box((x0+x1+.15)/2, 0, 2.78, x1-x0+.15, PASSAGE*2+.12, .27, STEEL, top="d6d6cf")
    bays = 13
    for sign in (-1, 1):
        # Panels run left to right as seen from outside.
        w = m.wall((x0, -PASSAGE), (x1, -PASSAGE)) if sign < 0 else m.wall((x1, PASSAGE), (x0, PASSAGE))
        def at(x):
            return x-x0 if sign < 0 else x1-x
        step = (x1-x0)/bays
        for i in range(bays):
            x = x0+(i+.5)*step
            if abs(x-door) < step:
                continue
            # A few lit panes, the same ones at both levels of detail.
            for j in range(3):
                if (i*5+j*7+(sign > 0)*3) % 8 == 0:
                    w.panel(at(x), .52+j*.74, step-.2, .66, warm("5d6455"), -.02)
            if m.detail:
                for j in range(6):
                    z = .5+j*.37+.09*((i*7+j*5+(sign > 0)) % 4)
                    w.box(at(x), z, step-.1, .05, .04, STEEL, 0)
        for i in range(bays+1):
            if abs(x0+i*step-door) > .3 and x0+i*step > R+.05:
                w.box(at(x0+i*step), .4, .09, .16, 2.4, STEEL, .02)
        # Pair of oak doors, with the solid panel above.
        w.panel(at(door), .45, 1.86, 2.33, "c99442", .06)
        if m.detail:
            w.panel(at(door), .47, .035, 2.25, "8a6330", .085)
            for d in (-.13, .13):
                w.box(at(door)+d, 1.25, .035, .08, .42, metal("5d5a50"), .12)
            w.box(at(door), 2.62, .24, .26, .16, STEEL, .16)
        # Level landing and the long ramp to the grove path.
        y1, y2, y3 = sign*PASSAGE, sign*6.2, sign*13
        a, b = 15.45, 18.05
        ring = [(a, y1), (b, y1), (b, y2), (a, y2)]
        if sign < 0:
            ring.reverse()
        m.prism(ring, -.3, .44, CONCRETE)
        A, B, C, D = (a, y2, .44), (b, y2, .44), (b, y3, .14), (a, y3, .14)
        if sign < 0:
            A, B, C, D = B, A, D, C
        m.quad(A, B, C, D, CONCRETE)
        for p, q in ((B, C), (D, A)):
            m.quad((p[0], p[1], -.3), (q[0], q[1], -.3), q, p, CONCRETE)
        if m.detail:
            for x in (a+.12, b-.12):
                for y in (2.6, 4.4, 6.2):
                    m.column(x, sign*y, .44, .025, .9, STEEL, 5)
                m.beam((x, sign*2.6, 1.34), (x, sign*6.2, 1.34), .03, STEEL, 5)


def wall(m):
    y0, y1 = -26.45, 24.65
    x, y = 21.38, (y0+y1)/2
    m.box(x, y, -1.45, .56, y1-y0, 4.29, BRICK, top=False, bottom=False)
    m.box(x, y, 2.84, .7, y1-y0+.08, .12, CONCRETE)


def relief(m):
    """Saarinen's rough, uneven bricks, scattered with a fixed pattern."""
    rng = Random(1955)
    for i in range(260):
        a = rng.random()*tau
        z = 3.05+rng.random()*6.8
        if cos(a) < -.95 and z < 3.4:
            continue
        x, y = polar(a, R+.02)
        w, h = .3+.05*(i % 3), .075
        c, s = -cos(a), -sin(a)
        def p(t, dz):
            return (x-s*t+c*.035, y+c*t+s*.035, z+dz)
        m.quad(p(-w/2, 0), p(w/2, 0), p(w/2, h), p(-w/2, h),
               ("70392f", "5d3a35", "bd7a62")[i % 3])


def build(m):
    drum(m)
    roof(m)
    moat(m)
    narthex(m)
    wall(m)
    if m.detail:
        relief(m)
