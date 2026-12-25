"""Bitexco Financial Tower, a folded glass petal around a shorter lobe.

Local +X points along the helipad and +Y along the podium.
"""
from math import acos, cos, pi, sin, tau
from art import (along, brass, curved_glass, glass, lit, metal, pavement, pavers,
                 standing_seam, warm, washed)

FLOOR = 3.9
LOBE = 183         # Roof of the lower lobe, under the helipad.
PAD = 191.4
FRONT, TOP = 255, 262.5

PODIUM = [(-16, 10), (22, 8), (28, 27), (31, 52), (25, 63), (-6, 60), (-13, 38)]

PLACE = dict(name="Bitexco Financial Tower", at=[106.70444444444, 10.771666666667],
             angle=-40, group="tower", view=[4, 6, 131, 17.3, 62, 22], detail=60, frame=250,
             # Wikidata rounds this position to an arc second, up to 15 m either way.
             # An even margin of that size lets the map drop every part of its own tower.
             replace=[[(42*cos(tau*i/16), 35*sin(tau*i/16)) for i in range(16)], PODIUM],
             lot=dict(ground=[(-43, -14), (-31, -27), (-14, -36), (14, -36), (31, -27),
                              (43, -14), (43, 14), (35, 53), (26, 67), (-9, 64), (-31, 27), (-43, 14)],
                      surface="plaza"))

SKIN = curved_glass("7d98a6")
INNER = curved_glass("5c7584")
SLOPE = curved_glass("8aa1ac")
FIN = metal("a9b9c1")
EDGE = metal("c3cdd2")
DARK = metal("343c43")
DECK = metal("bcc4c7")
SOFFIT = metal("8b8880")
BRONZE = brass("8b6f55")


def ramp(z, points):
    """Straight interpolation through (height, value) stations."""
    for (z0, a), (z1, b) in zip(points, points[1:]):
        if z <= z1:
            return a+(b-a)*max(0, z-z0)/(z1-z0)
    return points[-1][1]


# The outline, judged by eye against the published helipad and roof heights.
BACK = [(0, -25), (50, -27), (110, -26), (191, -21.5), (262.5, -14.5)]
FACE = [(0, 25), (50, 27), (120, 24.5), (155, 23.5), (183, 26), (262.5, 26)]
SIDE = [(0, 18), (50, 20), (120, 19.5), (191, 16), (262.5, 9)]
# Where the petal's free edge crosses the plan on its two sides.
NORTH = [(28, 25.5), (90, 25), (141, 21), (191, 7.5), (262.5, -7)]
SOUTH = [(28, -25), (54, 8), (120, 7.5), (191, 3), (262.5, -8.5)]


def plan(z, t, out=0):
    a, b, s = ramp(z, BACK), ramp(z, FACE), ramp(z, SIDE)
    return ((a+b)/2+((b-a)/2+out)*cos(t), (s+out)*sin(t))


def turn(z, x):
    a, b = ramp(z, BACK), ramp(z, FACE)
    return acos(max(-1, min(1, (2*x-a-b)/(b-a))))


def spread(a, b, first, last, n):
    """Even steps around the plan, held at the moving edges of the glass.

    Panes stay upright because only the two outer columns follow the seam.
    """
    return [max(a, min(b, first+(last-first)*i/n)) for i in range(n+1)]


def petal(z, n, out=.9):
    a, b = turn(z, ramp(z, NORTH)), tau-turn(z, ramp(z, SOUTH))
    return [plan(z, t, out) for t in spread(a, b, 0, 1.68*pi, n)]


def lobe(z, n):
    if z <= 54:
        return [plan(z, tau*i/n-pi) for i in range(n+1)]
    a, b = -turn(z, ramp(z, SOUTH))-.08, turn(z, ramp(z, NORTH))+.08
    return [plan(z, t) for t in spread(a, b, -.62*pi, .62*pi, n)]


def slope(z, n):
    """The raked, slightly dished face above the helipad."""
    p = petal(z, 8)
    a, b = p[-1], p[0]
    return [(x-1.7*sin(pi*i/n), y) for i in range(n+1)
            for x, y in (along(a, b, i/n),)]


def crown(p, z):
    """Slice the last few metres off at an angle, high at the back."""
    if z < TOP:
        return [(*q, z) for q in p]
    return [(x, y, FRONT+(TOP-FRONT)*max(0, min(1, (-5-x)/9.5))) for x, y in p]


def skin(m, shape, levels, n, tint):
    rows = [crown(shape(z, n), z) for z in levels]
    for low, high in zip(rows, rows[1:]):
        for i in range(n):
            a, b, c, d = low[i], low[i+1], high[i+1], high[i]
            if a != b:
                m.tri(a, b, c, tint)
            if c != d:
                m.tri(a, c, d, tint)
    return rows


def fin(m, path, z, out, h, tint=FIN):
    """A thin sunshade at one floor, with a lit top edge."""
    for (a, b), (c, d) in zip(path, path[1:]):
        x, y = c-a, d-b
        if x*x+y*y < .01:
            continue
        k = out/((x*x+y*y)**.5 or 1)
        u, v = y*k, -x*k
        m.quad((a+u, b+v, z), (c+u, d+v, z), (c+u, d+v, z+h), (a+u, b+v, z+h), tint)


def tower(m):
    n, k = (30, 16) if m.detail else (16, 9)
    skin(m, lobe, [0, 27, 54] if m.detail else [0, 54], 2*k, INNER)
    rise = [54.01, 80, 106, 132, 150, 168, LOBE]
    skin(m, lobe, rise if m.detail else rise[::2], k, INNER)
    m.cap(lobe(LOBE, k), LOBE, DARK)
    high = [28, 36, 45, 54, 80, 106, 132, 158, 184, 200, 216, 232, 246, 254, TOP]
    rows = skin(m, petal, high if m.detail else [28, 41, 54, 106, 158, 184, 216, 246, TOP], n, SKIN)
    s = 6 if m.detail else 3
    top = [z for z in high if z >= 184]
    face = skin(m, slope, top if m.detail else [184, 216, 246, TOP], s, SLOPE)
    rim = rows[-1]
    middle = tuple(sum(q[i] for q in rim)/len(rim) for i in range(3))
    middle = (*middle[:2], middle[2]-2.5)
    loop = rim+face[-1][1:-1]
    for a, b in zip(loop, loop[1:]+loop[:1]):
        m.tri(middle, a, b, DARK)

    # Both free edges of the petal stand proud of the lobe.
    for side in (0, -1):
        for a, b in zip(rows, rows[1:]):
            m.beam(a[side], b[side], .34, EDGE, 4 if m.detail else 3)
    m.rail(rows[0], .34, EDGE, 4 if m.detail else 3)
    m.rail(rim, .3, EDGE, 4 if m.detail else 3)

    # Continuous horizontal shades give the tower its fine grain.
    step = 2 if m.detail else 5
    for f in range(2, 66, step):
        z = f*FLOOR
        if z < 54:
            fin(m, lobe(z, 2*k), z, .4, .4 if m.detail else .7)
        elif z < LOBE:
            fin(m, lobe(z, k), z, .4, .36 if m.detail else .7)
        if 32 < z < 252:
            fin(m, petal(z, n), z, .5, .36 if m.detail else .7)
        if LOBE+12 < z < 243:
            fin(m, slope(z, s), z, .3, .3 if m.detail else .6)

    # Plant floors read as dark louvres on the north side and at the summit.
    def patch(shape, z0, z1, i0, i1, count, out, tint):
        a, b = shape(z0, count), shape(z1, count)
        fin_low, fin_high = [], []
        for p, q in ((a, fin_low), (b, fin_high)):
            for i in range(i0, i1+1):
                x, y = p[max(0, i-1)], p[min(count, i+1)]
                dx, dy = y[0]-x[0], y[1]-x[1]
                r = out/((dx*dx+dy*dy)**.5 or 1)
                q.append((p[i][0]+dy*r, p[i][1]-dx*r))
        for i in range(i1-i0):
            m.quad((*fin_low[i], z0), (*fin_low[i+1], z0),
                   (*fin_high[i+1], z1), (*fin_high[i], z1), tint)
    patch(petal, 105, 113, n//6, n//2-n//10, n, .7, DARK)
    patch(slope, 243, 253.5, 0, s, s, .5, DARK)

    # Points of light on the back of the summit.
    for f in range(8 if m.detail else 4):
        z = 206+f*(6 if m.detail else 12)
        row = petal(z, 30)
        for i in range(5, 28, 2 if m.detail else 4):
            a, b = row[i], row[i+1]
            if a == b:
                continue
            fin(m, [a, along(a, b, .45 if m.detail else .8)], z, .6, .6 if m.detail else .9, lit("e9f3f8"))


def helipad(m):
    n = 36 if m.detail else 18
    cx, cy = 25, 0

    def ring(rx, ry, x=cx):
        return [(x+rx*cos(tau*i/n), cy+ry*sin(tau*i/n)) for i in range(n)]
    # A glazed neck, then a shallow hull tapering toward the tip.
    neck = [(ramp(LOBE, FACE)-11+10*cos(tau*i/n), 12.5*sin(tau*i/n)) for i in range(n)]
    m.prism(neck, LOBE, 187.6, INNER, cap=False)
    m.sides(neck, 187.2, ring(16.2, 13.6), 190.2, SOFFIT)
    m.sides(ring(16.2, 13.6), 190.2, ring(17, 14.3), 190.7, EDGE)
    m.sides(ring(17, 14.3), 190.7, ring(17, 14.3), PAD, EDGE)
    m.cap(ring(17, 14.3), PAD, DECK)
    net = ring(18.4, 15.7)
    m.rail([(*p, PAD-.1) for p in net], .12, EDGE, 3, True)
    if m.detail:
        for i in range(0, n, 2):
            m.wire((*ring(17, 14.3)[i], PAD-.4), (*net[i], PAD-.1), .08, EDGE)
    # Painted landing circle and letter.
    paint = washed("d9b45c")
    outer, inner = ring(8.2, 8.2), ring(7.5, 7.5)
    for i in range(n):
        j = (i+1) % n
        m.quad((*inner[i], PAD+.12), (*outer[i], PAD+.12), (*outer[j], PAD+.12), (*inner[j], PAD+.12), paint)
    for x, y, w, d in ((cx, 1.7, 5.6, .9), (cx, -1.7, 5.6, .9), (cx, 0, .9, 2.5)):
        m.quad((x-w/2, y-d/2, PAD+.12), (x+w/2, y-d/2, PAD+.12),
               (x+w/2, y+d/2, PAD+.12), (x-w/2, y+d/2, PAD+.12), paint)
    m.beam((38.5, 5, PAD), (38.5, 5, PAD+9), .11, EDGE, 4)
    m.quad((38.6, 5, PAD+6.6), (42, 5.6, PAD+6.6), (42, 5.6, PAD+8.8), (38.6, 5, PAD+8.8), washed("c9302c"))
    m.quad((38.6, 5, PAD+8.8), (42, 5.6, PAD+8.8), (42, 5.6, PAD+6.6), (38.6, 5, PAD+6.6), washed("c9302c"))
    for i in range(0, n, n//6):
        m.light(*ring(16.5, 13.8)[i], PAD+.2, 1.6, "ffe2b0", True)


def podium(m):
    m.prism(PODIUM, 0, 26, standing_seam("6c5f55"), cap=metal("8d9294"))
    m.box(8, 40, 26, 22, 26, 3.4, metal("a7acad"), -.1, bottom=False)
    for a, b in zip(PODIUM[1:5], PODIUM[2:6]):
        w = m.wall(a, b)
        s = w.length
        w.panel(s/2, .2, s-.6, 5.6, glass("3e4c55"), .12)
        w.panel(s/2, 8.6, s-1.4, 11, BRONZE, .16)
        w.panel(s/2, 21.2, s-.8, 2.4, glass("4c5d67"), .14)
        count = max(1, round(s/5))
        w.row(count, .6, 4.4, s/count-1, lambda i: warm("d8bd92") if i % 3 != 1 else glass("3e4c55"), out=.2)
        # Glazed canopy above the pavement.
        w.box(s/2, 6.6, s, 1.7, .35, EDGE, .85)
        m.light(*w.xy(s/2, 1.2), 4.5, 11, "ffc98a")
        if m.detail:
            for z in (11.4, 14.2, 17):
                w.panel(s/2, z, s-1.4, .22, DARK, .24)


def build(m):
    ground = PLACE["lot"]["ground"]
    m.prism(ground, 0, .08, pavers("b3aca2"))
    podium(m)
    tower(m)
    helipad(m)
    m.box(-12.5, 0, 258, 1.5, 3.4, 5.6, DARK, bottom=False)
    m.light(-12.5, 0, 264, 2.6, "ff5a48", True)
    for x, y in ((-20, -18), (0, -21), (18, -18)):
        m.light(x, y, 4.5, 11, "ffc98a")
