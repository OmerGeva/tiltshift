"""Tate Britain on Millbank, with its glazed roofs and the Clore wing.

The origin is the south end of the river front. +X runs along that front
toward the Clore wing. The Thames lies on the negative Y side.
"""
from math import cos, pi, sin, tau
from art import (ashlar, brick, circle, glass, metal, rectangle,
                 standing_seam, warm, washed)


PLACE = dict(name="Tate Britain", at=[-0.1273922, 51.4905431], group="attraction",
             angle=62.63, view=[58, 34, 7, 17.75, 57, -82], anchor=[42.3, 9.5, 30],
             detail=60,
             replace=[[[0, 0], [31.4, 0], [31.4, -18.5], [53.2, -18.5], [53.2, 0],
                       [85.7, 0], [85.7, 13.4], [113.8, 13.4], [113.8, -11],
                       [140.3, -11], [140.3, 35], [85.7, 35], [85.7, 119.4], [0, 119.4]]],
             lot=dict(ground=[[-1.45, -27.4], [87, -27.4], [87, -13], [141.6, -13],
                              [141.6, 36.3], [87.3, 36.3], [87.3, 121], [-1.45, 121]],
                      surface="plaza"))

CX, CY = 42.3, 9.5  # the axis of the portico, and the middle of the dome

STONE = ashlar("ddd3bf")
PLAIN = ashlar("dfd5c1")
EDGE = "ebe2d0"
BRIGHT = washed("e6dcc8")  # softly floodlit, portico only
FIGURE = "c9bfac"
RUSTIC = ashlar("c3b8a3")
SHADE = "a59b89"
NICHE = "beb3a0"
LEAD = standing_seam("98a1a4")
RIDGE = metal("b3babc")
DECK = "848b8d"
PANE = glass("60777f")
DARK = glass("35424a")
BARS = "aaa99f"
WHITE = "c5cac8"
BRONZE = metal("6f9184")
LIT = warm("d6b27c")
OCHRE = "c89f55"
BRICK = brick("ab5a42")
GRID = "ddd3bf"
BUFF = brick("c0aa7f")
GREEN = metal("3c9b4c")
LAWN = "71904f"
HEDGE = "4b6b3c"


def slab(m, w, s, e, n, z, top, tint, cap=None):
    m.box((w+e)/2, (s+n)/2, z, e-w, n-s, top-z, tint, top=cap, bottom=False)


def outline(w, s, e, n):
    return [(w, s), (e, s), (e, n), (w, n)]


def parapet(m, w, s, e, n, z, h, bays, corner=1.6, extra=.4):
    """Balustraded parapet around a sunken roof."""
    t = .6
    slab(m, w, s, e, s+t, z, z+h, PLAIN, EDGE)
    slab(m, w, n-t, e, n, z, z+h, PLAIN, EDGE)
    slab(m, w, s+t, w+t, n-t, z, z+h, PLAIN, EDGE)
    slab(m, e-t, s+t, e, n-t, z, z+h, PLAIN, EDGE)
    for x in (w+corner/2-.12, e-corner/2+.12):
        for y in (s+corner/2-.12, n-corner/2+.12):
            m.box(x, y, z, corner, corner, h+extra, PLAIN, top=EDGE, bottom=False)
    if m.detail:
        for face in m.walls(outline(w, s, e, n)):
            pitch = (face.length-2*corner)/bays
            for i in range(bays):
                face.panel(corner+pitch*(i+.5), z+.3, pitch*.68, h-.6, SHADE, .05)


def cone(m, x, y, z, r, h, tint=LEAD, n=8):
    m.column(x, y, z, r, h, tint, n, r*.16, RIDGE)


def skylight(m, w, s, e, n, z, h, along="y", hip=0, curb=.7):
    """A glazed gallery roof. Lead skirts, broad panes and a metal ridge."""
    slab(m, w, s, e, n, z, z+curb, LEAD, False)
    z += curb
    if along == "y":
        a, b, half, c = s, n, (e-w)/2, (w+e)/2
        def p(u, v, k): return (c+v*half, u, z+h*k)
    else:
        a, b, half, c = w, e, (n-s)/2, (s+n)/2
        def p(u, v, k): return (u, c-v*half, z+h*k)
    marks = [(1, 0), (.72, .28), (.12, .88), (0, 1)]
    for side in (-1, 1):
        for (v0, k0), (v1, k1), tint in zip(marks, marks[1:], (LEAD, PANE, RIDGE)):
            q = [p(a+hip*k0, side*v0, k0), p(b-hip*k0, side*v0, k0),
                 p(b-hip*k1, side*v1, k1), p(a+hip*k1, side*v1, k1)]
            m.quad(*(q if side < 0 else q[::-1])[::-1], tint)
    ends = LEAD if hip else PLAIN
    m.tri(p(a, -1, 0), p(a, 1, 0), p(a+hip, 0, 1), ends)
    m.tri(p(b, 1, 0), p(b, -1, 0), p(b-hip, 0, 1), ends)
    if m.detail:
        count = max(2, round((b-a-2*hip)/4.2))
        for i in range(1, count):
            u = a+hip+(b-a-2*hip)*i/count
            for side in (-1, 1):
                x0, y0, z0 = p(u, side*.98, .02)
                x1, y1, z1 = p(u, side*.05, .95)
                m.wire((x0, y0, z0+.07), (x1, y1, z1+.07), .06, RIDGE)


def basement(m, face, spots, wide=1.5):
    """Low barred openings in the rusticated base."""
    for i, s in enumerate(spots):
        lit = i % 5 == 2
        if m.detail:
            face.panel(s, .65, wide+.7, 2.25, SHADE, .3)
        if m.detail or lit:
            face.panel(s, .85, wide, 1.8, LIT if lit else DARK, .35)


def temple(m, face, s, z, w, h, d=.5, niche=True):
    """A shallow pediment, with paired pilasters around a blind arch."""
    def tri(k, rise, out, tint):
        m.tri(face.pt(s-w*k, z+h, out), face.pt(s+w*k, z+h, out), face.pt(s, z+h+rise, out), tint)
    tri(.54, w*.19, d+.1, EDGE)
    if m.detail:
        tri(.4, w*.125, d+.14, NICHE)
        back = [face.pt(s-w*.54, z+h, 0), face.pt(s, z+h+w*.19, 0), face.pt(s+w*.54, z+h, 0)]
        front = [face.pt(s-w*.54, z+h, d+.1), face.pt(s, z+h+w*.19, d+.1), face.pt(s+w*.54, z+h, d+.1)]
        m.quad(front[0], front[1], back[1], back[0], EDGE)
        m.quad(front[1], front[2], back[2], back[1], EDGE)
    face.box(s, z+h-.65, w*1.08, d+.1, .65, EDGE, (d+.1)/2)
    for side in (-1, 1):
        for u in ((.44, .32) if m.detail else (.38,)):
            face.box(s+side*w*u, z, w*(.075 if m.detail else .17), d, h-.65, EDGE, d/2)
    if niche:
        face.arch(s, z+.45, w*.36, h-1.7, SHADE, .07, 8 if m.detail else 4)
        if m.detail:
            face.arch(s, z+.45, w*.25, h-2.4, NICHE, .13, 8)


def pavilion(m, w, s, e, n, sides):
    """Corner pavilion with a square attic around a round glazed roof."""
    slab(m, w, s, e, n, 0, 11.7, STONE, False)
    slab(m, w-.3, s-.3, e+.3, n+.3, 0, 3.4, RUSTIC, EDGE)
    slab(m, w-.65, s-.65, e+.65, n+.65, 11.7, 12.6, EDGE, DECK)
    parapet(m, w+.4, s+.4, e-.4, n-.4, 12.6, 1.8, 3, 2.7, .5)
    x, y = (w+e)/2, (s+n)/2
    m.column(x, y, 12.6, 5.1, 1.9, PANE, 16 if m.detail else 8, 2.1, WHITE)
    cone(m, x, y, 14.5, .9, .6, RIDGE, 8 if m.detail else 5)
    if m.detail:
        for i in range(16):
            a = tau*i/16
            m.wire((x+5.1*cos(a), y+5.1*sin(a), 12.72), (x+2.1*cos(a), y+2.1*sin(a), 14.58), .06, RIDGE)
    walls = m.walls(outline(w, s, e, n))
    for j in sides:
        face = walls[j]
        temple(m, face, face.length/2, 3.4, 9.4, 8.6)
        basement(m, face, [face.length/2])
        if m.detail:
            for t in (.75, face.length-.75):
                face.box(t, 3.4, 1.05, .3, 8.3, EDGE, .15)


def glazing(face, s, z, w, h, out):
    """Pale bars divide each arched pane without adding another surface."""
    for u in (-w/6, w/6):
        face.model.wire(face.pt(s+u, z, out), face.pt(s+u, z+h-.12*w, out), .035, BARS)
    for k in (.25, .5, .75):
        face.model.wire(face.pt(s-w*.48, z+h*k, out), face.pt(s+w*.48, z+h*k, out), .035, BARS)


def arcade(m, face, s, lit):
    """An upper and lower arched window in the taller entrance block."""
    for z, w, h, on in ((4.35, 1.9, 3.7, lit), (10, 1.7, 3.6, False)):
        if m.detail:
            face.arch(s, z-.25, w+.7, h+.6, EDGE, .06, 8)
        if m.detail or on:
            face.arch(s, z, w, h, LIT if on else DARK, .12, 8 if m.detail else 4)
        if m.detail:
            glazing(face, s, z, w, h, .16)


def dome_block(m):
    w, s, e, n = CX-15.2, -6, CX+15.2, 25
    slab(m, w, s, e, n, 0, 15.1, STONE, False)
    slab(m, w-.3, s-.3, e+.3, n+.3, 0, 3.4, RUSTIC, EDGE)
    slab(m, w-.2, s-.2, e+.2, n+.2, 9, 9.45, EDGE)
    slab(m, w-.65, s-.65, e+.65, n+.65, 15.1, 16, EDGE, LEAD)
    parapet(m, w, s, e, n, 16, 1.6, 5, 2.3, .3)
    walls = m.walls(outline(w, s, e, n))
    for j in (1, 3):
        for i, t in enumerate((3.4, walls[j].length-3.4)):
            arcade(m, walls[j], t, (i+j) % 4 == 1)
    if m.detail:
        for face in walls:
            for t in (.7, 6.1, face.length-6.1, face.length-.7):
                face.box(t, 9.45, 1.05, .28, 5.65, EDGE, .14)
    # Ventilated lead cones stand around the great dome.
    for i in range(5):
        y = s+3+(n-s-6)*i/4
        for x in (w+2.6, e-2.6):
            cone(m, x, y, 16, 1.55 if i % 2 == 0 else 1.25, 1.35, n=8 if m.detail else 5)
    if m.detail:
        for y in (s+2.2, n-2.2):
            for x in (CX-5.4, CX, CX+5.4):
                cone(m, x, y, 16, 1.2, 1.2)
    ribs = 32 if m.detail else 12
    m.column(CX, CY, 16, 9.5, .8, LEAD, ribs, 9.1)
    m.column(CX, CY, 16.8, 8.9, 1.1, RIDGE, ribs, 8.75, False)
    steps = 7 if m.detail else 4
    arc = [(8.75*cos(a), 17.9+7.1*sin(a)) for a in (1.31*i/steps for i in range(steps+1))]
    m.lathe(CX, CY, arc, PANE, ribs)
    if m.detail:
        for i in range(ribs):
            a = tau*i/ribs
            for (r0, z0), (r1, z1) in zip(arc, arc[1:]):
                m.wire((CX+(r0+.05)*cos(a), CY+(r0+.05)*sin(a), z0+.05),
                       (CX+(r1+.05)*cos(a), CY+(r1+.05)*sin(a), z1+.05),
                       .15 if i % 4 == 0 else .085, RIDGE)
    r, z = arc[-1]
    n = 16 if m.detail else 8
    m.column(CX, CY, z-.15, r+.45, .35, RIDGE, n)
    m.column(CX, CY, z+.2, 1.35, .75, DARK, n)
    m.column(CX, CY, z+.95, 1.9, .28, RIDGE, n, 1.3)
    m.dome(CX, CY, z+1.23, .85, .8, PANE, 8, 3)
    # Roof flagstaff behind the portico.
    fx, fy = CX+2.4, s+1.3
    m.column(fx, fy, 16, .13, 13.8, WHITE, 5, .07)
    for x0, x1, z0, z1, tint, out in ((0, 2.7, 28, 29.5, "31456f", 0),
                                      (0, 2.7, 28.55, 28.95, "e6e2da", .04),
                                      (1.15, 1.55, 28, 29.5, "e6e2da", .05),
                                      (0, 2.7, 28.65, 28.85, "b04440", .08)):
        if not m.detail and out:
            continue
        for d in (-1, 1):
            q = [(fx, fy+x0, z0), (fx, fy+x1, z0), (fx, fy+x1, z1), (fx, fy+x0, z1)]
            q = [(x+d*(out+.02), y, z) for x, y, z in q]
            m.quad(*(q if d > 0 else q[::-1]), tint)


def order(m, x, y, z, h, r):
    """A Corinthian column, simplified to its base, shaft and flared capital."""
    n = 12 if m.detail else 6
    if m.detail:
        m.column(x, y, z, r*1.3, .32, EDGE, n)
        m.column(x, y, z+h-1.15, r*.9, .95, EDGE, 8, r*1.4)
        m.box(x, y, z+h-.2, r*2.7, r*2.7, .2, EDGE, bottom=False)
    m.column(x, y, z, r, h, BRIGHT, n, r*.87, False)


def beasts(m):
    """The roofline figures of 1897, reduced to small stone masses."""
    k = dict(n=7, rows=4) if m.detail else dict(n=4, rows=3)
    for side in (-1, 1):
        x = CX+side*9.3
        m.box(x, -17.3, 16.3, 2.3, 3, 1.35, PLAIN, top=EDGE, bottom=False)
        m.ellipsoid(x, -16.8, 18.2, .56, 1.35, .56, FIGURE, **k)
        m.ellipsoid(x, -17.9, 18.95, .5 if side < 0 else .34, .5, .72, FIGURE, **k)
        if m.detail:
            m.ellipsoid(x, -18.25, 19.45, .3, .45, .3, FIGURE, n=6, rows=4)
            for u in (-.32, .32):
                m.beam((x+u, -17.7, 18.5), (x+u, -18.4, 17.75), .15, FIGURE, 5)
            if side > 0:
                m.beam((x, -18.35, 19.65), (x, -18.85, 20.4), .07, FIGURE, 4, .02)
    m.box(CX, -17.2, 18.9, 2.7, 2.6, 2, PLAIN, top=EDGE, bottom=False)
    sides = 8 if m.detail else 5
    m.column(CX, -17, 20.9, .95, 1.25, FIGURE, sides, .72)
    m.column(CX, -17, 22.15, .5, 1.35, FIGURE, sides, .36)
    m.ellipsoid(CX, -17.05, 23.9, .27, .3, .36, FIGURE, **k)
    if m.detail:
        m.box(CX, -17.95, 21.6, 1.15, .9, .45, FIGURE)
        m.beam((CX-.35, -17.05, 23.25), (CX-1.1, -17.5, 22.7), .14, FIGURE, 5)
        m.beam((CX+.35, -17.05, 23.25), (CX+.85, -17.45, 22.4), .14, FIGURE, 5)
        m.box(CX, -17, 24.15, .1, .62, .32, FIGURE)
    m.beam((CX-1.1, -17.5, 20.9), (CX-1.1, -17.5, 25), .08, BRONZE, 4)
    if m.detail:
        m.beam((CX-1.5, -17.5, 24.5), (CX-.7, -17.5, 24.5), .06, BRONZE, 4)
        for t in (-1.5, -.7):
            m.beam((CX+t, -17.5, 24.5), (CX+t, -17.5, 25), .05, BRONZE, 4)


def portico(m):
    w, e, front, back = CX-10.5, CX+10.5, -18.5, -6
    slab(m, w-.2, front-.1, e+.2, back, 0, 3.4, RUSTIC, EDGE)
    slab(m, w, -13.6, e, back, 3.4, 13.7, STONE, False)
    for x in (-9.2, -7.15, -2.55, 2.55, 7.15, 9.2):
        m.box(CX+x, -17.5, 3.4, 1.65, 1.65, 1.35, PLAIN, top=EDGE, bottom=False)
        order(m, CX+x, -17.5, 4.75, 8.95, .56)
    slab(m, w, front+.1, e, back, 13.7, 15.4, BRIGHT, False)
    m.quad((w, front+.1, 13.7), (w, -13.6, 13.7), (e, -13.6, 13.7), (e, front+.1, 13.7), SHADE)
    slab(m, w-.65, front-.6, e+.65, back, 15.4, 16.2, EDGE, LEAD)
    # Pediment, with a real raking cornice above its recessed face.
    a, b = front-.6, -14.6
    def p(k, y, z): return (CX+k*11.15, y, z)
    m.tri(p(-.86, a+.5, 16.2), p(.86, a+.5, 16.2), p(0, a+.5, 18.9), NICHE)
    for k in (-1, 1):
        q = [p(k, a, 16.2), p(k, b, 16.2), p(0, b, 19.5), p(0, a, 19.5)]
        m.quad(*(q if k > 0 else q[::-1]), LEAD)
        q = [p(k*.86, a, 16.2), p(k, a, 16.2), p(0, a, 19.5), p(0, a, 18.9)]
        m.quad(*(q if k > 0 else q[::-1]), EDGE)
    m.tri(p(1, b, 16.2), p(-1, b, 16.2), p(0, b, 19.5), PLAIN)
    slab(m, w, -14.4, w+.7, back, 16.2, 17.4, PLAIN, EDGE)
    slab(m, e-.7, -14.4, e, back, 16.2, 17.4, PLAIN, EDGE)
    skylight(m, w+2.2, -13.9, e-2.2, back-.8, 16.2, .75, "x", curb=.25)
    beasts(m)
    rear = m.wall((w, -13.6), (e, -13.6))
    for i, x in enumerate((-4.85, 0, 4.85)):
        s = 10.5+x
        rear.arch(s, 3.45, 2.1 if x else 2.7, 4.3, LIT, .08, 8 if m.detail else 4)
        if m.detail:
            rear.arch(s, 9.2, 1.7, 3.5, DARK, .08, 8)
            glazing(rear, s, 9.2, 1.7, 3.5, .12)
            glazing(rear, s, 3.45, 2.1 if x else 2.7, 4.3, .12)
            rear.panel(s, 8.6, 2.6, .35, EDGE, .1)
    for wall in (m.wall((w, back), (w, -13.6)), m.wall((e, -13.6), (e, back))):
        arcade(m, wall, wall.length/2, False)
        if m.detail:
            wall.panel(wall.length/2, 8.65, wall.length, .45, EDGE, .05)
            for t in (.6, 1.8, wall.length-.6):
                wall.box(t, 3.4, .85, .3, 10.3, EDGE, .15)
    m.light(CX, -15.4, 6.2, 9, "ffd49a")
    m.light(CX, -20, 5, 13, "ffd9a6")

    # The public steps end at the edge of the forecourt.
    count = 14 if m.detail else 4
    y0, y1, half = -26.3, front-.1, 7.2
    for i in range(count):
        a, b = y0+(y1-y0)*i/count, y0+(y1-y0)*(i+1)/count
        lo, hi = 3.4*i/count, 3.4*(i+1)/count
        m.quad((CX-half, a, lo), (CX+half, a, lo), (CX+half, a, hi), (CX-half, a, hi), NICHE)
        m.quad((CX-half, a, hi), (CX+half, a, hi), (CX+half, b, hi), (CX-half, b, hi), EDGE)
    for side in (-1, 1):
        x = CX+side*(half+.5)
        for u in (x-.45, x+.45):
            q = [(u, y0, 0), (u, y1, 0), (u, y1, 4.4), (u, y0, 1.1)]
            m.quad(*(q if u > x else q[::-1]), PLAIN)
        m.quad((x-.45, y0, 1.1), (x+.45, y0, 1.1), (x+.45, y1, 4.4), (x-.45, y1, 4.4), EDGE)
        m.box(CX+side*(half+1.6), y0+.9, 0, 3, 2.6, 2.7, PLAIN, top=EDGE, bottom=False)
        # Balustraded terraces fill the corners beside the portico.
        c = CX+side*13.6
        slab(m, c-2.9, -14.2, c+2.9, back-.3, 0, 2.6, RUSTIC, EDGE)
        slab(m, c-2.9, -14.2, c+2.9, -13.8, 2.6, 3.7, PLAIN, EDGE)
        o = c+side*2.7
        slab(m, o-.2, -13.8, o+.2, back-.3, 2.6, 3.7, PLAIN, EDGE)
        if m.detail:
            face = m.wall((c-2.9, -14.2), (c+2.9, -14.2))
            for t in (1.6, 4.2):
                face.panel(t, 2.85, 1.8, .6, SHADE, .05)


def ranges(m):
    """The blind, top-lit galleries. The attics and dome rise from this deck."""
    plan = outline(.3, .6, 85.4, 119.1)
    m.prism(plan, 0, 10.6, STONE, cap=False)
    m.cap(plan, 9.9, DECK)
    base = outline(0, .3, 85.7, 119.4)
    m.prism(base, 0, 3.4, RUSTIC, EDGE)
    # Coping hides the thin upper edge from above.
    m.cap(outline(-.05, .25, 85.75, 119.45), 10.6, EDGE, [outline(.9, 1.2, 84.8, 118.5)[::-1]])
    m.sides(outline(.9, 1.2, 84.8, 118.5)[::-1], 9.9, outline(.9, 1.2, 84.8, 118.5)[::-1], 10.6, PLAIN)
    walls = m.walls(plan)
    for face in walls:
        face.panel(face.length/2, 9.4, face.length, .55, EDGE, .22)
        if m.detail:
            face.panel(face.length/2, 4.5, face.length, .3, EDGE, .06)

    front, north, rear, south = walls
    for s in (20.4, 63.9):
        temple(m, front, s, 3.4, 4.9, 6.4, .45)
        basement(m, front, [s-3.8, s+3.8], 1.2)
    basement(m, south, [12+4.4*i for i in range(7)]+[70+4.4*i for i in range(8)], 2)
    basement(m, rear, [23+4.6*i for i in range(9)], 2)
    basement(m, north, [40+4.6*i for i in range(16)], 1.7)
    # Middle entrance on the south flank, under a segmental pediment.
    slab(m, -.75, 52, 5, 66, 0, 12.4, STONE, False)
    slab(m, -1.1, 51.7, 5.3, 66.3, 12.4, 13.1, EDGE, DECK)
    slab(m, -.95, 51.8, 5, 66.2, 0, 3.4, RUSTIC, EDGE)
    side = m.wall((-.75, 66), (-.75, 52))
    side.arch(7, 4.2, 4.2, 7.4, SHADE, .07, 8 if m.detail else 4)
    side.arch(7, .1, 2, 2.9, LIT, .28, 8 if m.detail else 4)
    n = 8 if m.detail else 4
    arc = [(7+5.4*cos(pi*i/n), 13.1+1.7*sin(pi*i/n)) for i in range(n+1)]
    for (a, b), (c, d) in zip(arc, arc[1:]):
        m.tri(side.pt(7, 13.1, .2), side.pt(a, b, .2), side.pt(c, d, .2), EDGE)
        m.quad(side.pt(a, b, .2), side.pt(a, b, -2.4), side.pt(c, d, -2.4), side.pt(c, d, .2), LEAD)
        m.tri(side.pt(7, 13.1, -2.4), side.pt(c, d, -2.4), side.pt(a, b, -2.4), PLAIN)
    if m.detail:
        for t in (.9, 2.6, 11.4, 13.1):
            side.box(t, 3.4, 1, .35, 9, EDGE, .17)

    z = 9.9
    skylight(m, 15.6, 2.2, 26.2, 13.2, z, 2.2, "x")
    skylight(m, 58.4, 2.2, 69.6, 13.2, z, 2.2, "x")
    skylight(m, 1.6, 16.2, 11.8, 50.4, z, 2)
    skylight(m, 1.6, 67.6, 11.8, 102.6, z, 2)
    for y in (27.8, 40.2):
        skylight(m, 14, y, 32.2, y+10.8, z, 2.3, "x", 3.4)
    for y in (69, 81.4, 93.8, 106.2):
        skylight(m, 18, y, 32.2, y+10.6, z, 2, "x", 3.4)
    for y in (28, 40.6):
        skylight(m, 53, y, 83.2, y+11, z, 3, "x")

    # The long sculpture hall, with an octagon at the middle.
    for a, b in ((25.7, 60.6), (79, 117.2)):
        slab(m, 34, a, 50.6, b, z, 13.4, PLAIN, LEAD)
        skylight(m, 35.1, a+.8, 49.5, b-.8, 13.4, 2.3, "y", 3.4, .4)
        if m.detail:
            for x0, x1, out in ((34, 34, -1), (50.6, 50.6, 1)):
                wall = m.wall((x0, b), (x0, a)) if out < 0 else m.wall((x0, a), (x0, b))
                wall.row(9, 11, 1.5, 2.2, DARK, 1)
    r = 9.7
    m.column(CX, 69.8, z, r, 5.5, PLAIN, 8, cap=EDGE, phase=pi/8)
    m.column(CX, 69.8, z+5.5, r*.93, 3.2, LEAD, 8, 2.9, False, pi/8)
    m.column(CX, 69.8, z+8.7, 2.9, .8, PANE, 8, 2.9, False, pi/8)
    m.column(CX, 69.8, z+9.5, 3.2, .9, RIDGE, 8, .4, None, pi/8)

    # Broad modern gallery grid in the north-west quarter.
    w, s, e, n = 53.4, 56.4, 84.4, 118
    slab(m, w, s, e, n, z, 12.2, WHITE, WHITE)
    nx, ny = (5, 10) if m.detail else (1, 5)
    for i in range(nx):
        for j in range(ny):
            dx, dy = (e-w-1)/nx, (n-s-1)/ny
            x, y = w+.5+dx*(i+.5), s+.5+dy*(j+.5)
            m.cap(rectangle(x, y, dx-.8, dy-.9), 12.29, glass("94a5a8"))
    if m.detail:
        for x, y, a, b, h in ((53, 53.8, 5, 2.4, 1.7), (61, 53.9, 4, 2, 1.3), (29, 63, 5, 3.6, 1.6)):
            m.box(x, y, z, a, b, h, WHITE, bottom=False)


def tartan(m, face, s0, s1, z0, z1, nx, nz, tint):
    """Stirling's square stone grid. The infill sits behind one shared frame."""
    dx, dz = (s1-s0)/nx, (z1-z0)/nz
    if not m.detail:
        face.panel((s0+s1)/2, z0, s1-s0, z1-z0, tint(nx-1, 0) if callable(tint) else tint, .04)
        return
    for i in range(nx):
        for j in range(nz):
            face.panel(s0+dx*(i+.5), z0+dz*j+.17, dx-.34, dz-.34,
                       tint(i, j) if callable(tint) else tint, .05)


def clore(m):
    # Garden range, then the taller wing at its north end.
    slab(m, 85.7, 13.4, 114.2, 35, 0, 9.7, GRID, LEAD)
    court = m.wall((86.2, 13.4), (113.8, 13.4))
    tartan(m, court, .4, 27.2, 2.6, 8.8, 9, 2, OCHRE)
    court.box(13.8, 9.2, 27.6, .5, .5, EDGE, .1)
    court.box(6, 3.3, 2.5, .8, 3, DARK, .4, GREEN)
    if m.detail:
        for t in (4.75, 6, 7.25):
            court.panel(t, 3.2, .16, 3.2, GREEN, .83)
        for t in (10.4, 15.6, 20.8, 26):
            court.box(t, 0, .22, 1.1, 2.5, "9c3f3c", .6)
        court.box(18, 2.3, 16.6, 1.3, .22, "9c3f3c", .7)
    back = m.wall((114.2, 35), (87, 35))
    tartan(m, back, .4, 26.8, 2.6, 8.8, 9, 2, BUFF)
    for y in (15, 21.4, 27.8):
        skylight(m, 87.6, y, 112.8, y+5.6, 9.7, 1.8, "x", curb=.3)

    w, s, e, n = 113.8, -11, 140.3, 35
    slab(m, w, s, e, n, 0, 9.7, GRID, LEAD)
    slab(m, w-.12, s-.12, 131, s+11, 9.7, 13.3, GRID, DECK)
    slab(m, 131, -8, e-.2, 9, 9.7, 13.9, BUFF, DECK)
    river = m.wall((w, s), (e, s))
    tartan(m, river, .3, 12.9, 0, 9.1, 4, 3, BRICK)
    river.panel(19.9, 0, 12.9, 9.7, BUFF, .05)
    river.box(6.6, 9.1, 13.2, .5, .55, EDGE, .12)
    upper = m.wall((w-.12, s-.12), (131, s-.12))
    tartan(m, upper, .2, 13.1, 10.7, 13.2, 4, 1, BRICK)
    upper.panel(15.1, 9.7, 3.9, 3.6, BUFF, .05)
    # Entrance face toward the garden, normal to the river front.
    door = m.wall((w, 13.4), (w, s))
    tartan(m, door, 13.4, 24.1, 0, 9.1, 4, 3, lambda i, j: BRICK if i > 1 else OCHRE)
    door.box(12.2, 9.1, 24.4, .5, .55, EDGE, .12)
    attic = m.wall((w-.12, s+11), (w-.12, s-.12))
    tartan(m, attic, .2, 10.9, 10.7, 13.2, 4, 1, lambda i, j: BRICK if i > 2 else OCHRE)
    # A stepped triangular opening leads to the small green doors.
    m.tri(door.pt(3.2, .1, .07), door.pt(11.6, .1, .07), door.pt(7.4, 6.2, .07), SHADE)
    m.tri(door.pt(4.6, .1, .12), door.pt(10.2, .1, .12), door.pt(7.4, 4.2, .12), LIT)
    if m.detail:
        m.tri(door.pt(3.2, .1, .1), door.pt(3.2, 2, .1), door.pt(4.5, 2, .1), GRID)
        for t in (6, 7.4, 8.8):
            door.panel(t, .1, .17, 3.9-abs(t-7.4)*1.3, GREEN, .17)
        door.panel(7.4, 2.1, 3.1, .17, GREEN, .19)
        door.arch(7.4, 7.2, 1.3, 1.1, DARK, .08, 6)
        for t in (2, 5, 8, 11):
            upper.panel(t, 9.8, 1.3, .8, DARK, .08)
            attic.panel(t-.4, 9.8, 1.2, .8, DARK, .08)
    # Glazed reading-room corner, cut out below the brick grid.
    for face, a, b in ((river, 0, 6.5), (door, 20.4, 24.4)):
        mid, width = (a+b)/2, b-a
        face.panel(mid, .5, width, 4.9, DARK, .12)
        face.panel(mid, .75, width-.4, 1.55, LIT, .17)
        if m.detail:
            bars = max(2, round(width/1.6))
            for i in range(bars+1):
                face.panel(a+.1+(width-.2)*i/bars, .5, .17, 4.9, GREEN, .22)
            for z in (.45, 2.35, 3.85, 5.25):
                face.panel(mid, z, width, .17, GREEN, .24)
    for j, face in enumerate((m.wall((e, s), (e, n)), m.wall((e, n), (w, n)))):
        tartan(m, face, .5, face.length-.5, .4, 9.1, 9 if j == 0 else 5, 2, BUFF)
        for i in range(2, 9 if j == 0 else 5, 3):
            face.panel(face.length*i/(9 if j == 0 else 5), 5.4, 1.3, 1.5,
                       LIT if i == 5 else DARK, .1)
    # Roof plant is grouped at the north end, away from the galleries.
    for x, y, a, b, h in ((119.5, 6, 7, 6, 1.7), (133, 15.5, 8, 7, 2.1),
                          (121, 17, 8, 4.5, 1.5), (134, 27.5, 6, 6, 1.6)):
        m.box(x, y, 9.7, a, b, h, WHITE, bottom=False)
    skylight(m, 116.5, 23, 127.5, 32.5, 9.7, 2, "x", 3)
    m.light(117, -12.2, 2.4, 6, "ffd59a")
    m.light(112.7, 6, 2, 5, "ffd59a")


def gardens(m):
    """Private lawns either side of the steps, kept clear of the pavement."""
    for a, b in ((.4, CX-17.3), (CX+17.3, 85.2)):
        m.cap(outline(a, -25.4, b, -1.4), .14, LAWN)
        slab(m, a, -26.4, b, -25.4, 0, 1.2, HEDGE)
    for a, b in ((CX-17.3, CX-10.6), (CX+10.6, CX+17.3)):
        m.cap(outline(a, -25.4, b, -14.8), .14, LAWN)
        slab(m, a, -26.4, b, -25.4, 0, 1.2, HEDGE)


def build(m):
    ranges(m)
    pavilion(m, -.5, -.5, 14.2, 14.2, (0, 3))
    pavilion(m, 71.5, -.5, 86.2, 14.2, (0,))
    pavilion(m, -.5, 105.2, 14.2, 119.9, (2, 3))
    dome_block(m)
    portico(m)
    clore(m)
    gardens(m)
