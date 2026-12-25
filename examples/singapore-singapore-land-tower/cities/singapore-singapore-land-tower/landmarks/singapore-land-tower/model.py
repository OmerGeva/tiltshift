"""Singapore Land Tower, 50 Raffles Place, after the 2025 recladding."""
from math import cos, sin, pi, tau
from art import (glass, leaf, lit, metal, pavers, rectangle,
                 warm, washed, window)

W, D = 36, 43                       # tower plan, estimated
HX, HY = W/2, D/2
ROOF, LOW, BAND, HIGH, TOP = 190, 16.2, 73.8, 80.2, 179.9

PODIUM = [(-24, -21.5), (33, -21.5), (33, 36), (4, 36), (4, 21.5), (-18, 21.5), (-18, 3), (-24, 3)]
PLACE = dict(name="Singapore Land Tower", at=[103.852, 1.2846], angle=-7.4,
             group="attraction", view=[0, 0, 96, 17.15, 60, 57], detail=60,
             replace=[PODIUM],
             lot=dict(ground=[(-25, -22.5), (34, -22.5), (34, 37), (-25, 37)], surface="plaza"))

FRIT = glass("c3d0d8")              # white ceramic frit behind clear glazing
VISION = glass("3f5a6e")
EDGE = metal("e3e8eb")
BLANK = metal("cdd4d8")
WHITE = metal("e6e8e8")
SOFFIT = metal("b9bdbe")
DARK = glass("26323c")
DECK = pavers("b9b6ae")
MESH = washed("cdd6e2")
FRAME = metal("cfd8df")
RIM = lit("e4eeff")
OFFICE = [window("8d9ba3"), window("a1957f"), window("8699a6")]


def floors():
    """Fifteen office floors below the plant band, twenty-six above."""
    low = (BAND-LOW)/15
    high = (TOP-HIGH)/26
    return [(LOW+i*low, low) for i in range(15)] + [(HIGH+i*high, high) for i in range(26)]


def occupied(j, f, b):
    """Scattered rooms, with no floor or bay filled from end to end."""
    v = (j*7919 + f*104729 + b*1299709 + 17) & 0xffffffff
    v = ((v ^ (v >> 13))*1274126177) & 0xffffffff
    return ((v ^ (v >> 16)) % 100) < 21


def shaft(m):
    m.box(0, 0, 0, W, D, ROOF-.8, FRIT, top=metal("a9b0b3"), bottom=False)
    # The slot opens on the east side near its south corner and turns the corner.
    for j, face in enumerate(m.walls(rectangle(0, 0, W, D))):
        n = 12 if j % 2 == 0 else 14
        pitch = face.length/n
        for f, (z, h) in enumerate(floors()):
            face.panel(face.length/2, z+1.25, face.length-.9, h-1.55, VISION, .05)
            for b in range(n):
                if occupied(j, f, b):
                    tint = OFFICE[(j+f*3+b) % 3]
                    face.panel((b+.5)*pitch, z+1.4, pitch-.42, h-1.85, tint, .1)
        face.panel(face.length/2, BAND+.2, face.length-.9, HIGH-BAND-.5, BLANK, .12)
        face.panel(face.length/2, TOP+.3, face.length-.9, ROOF-TOP-1.1, BLANK, .08)
        if m.detail:
            for b in range(1, n):
                s = b*pitch
                face.panel(s, LOW, .13, ROOF-LOW-1, EDGE, .19)
            for z in (BAND, HIGH-.35, TOP):
                face.panel(face.length/2, z, face.length-.4, .32, EDGE, .22)
    for x in (-1, 1):
        for y in (-1, 1):
            m.box(x*(HX-.1), y*(HY-.1), 0, .62, .62, ROOF, EDGE, bottom=False)
    for x in (-1, 1):
        m.box(x*(HX-.2), 0, ROOF-.8, .5, D, .8, EDGE)
    for y in (-1, 1):
        m.box(0, y*(HY-.2), ROOF-.8, W-1, .5, .8, EDGE)
    south, east, north, _ = m.walls(rectangle(0, 0, W, D))
    east.panel(12, 181.4, 23.2, 3, DARK, .16)
    south.panel(W-6, 181.4, 11.4, 3, DARK, .16)
    for k in range(5):
        east.panel(15.2+k*1.7, 181.8, 1.4, 1.9, warm("ffdca8"), .21)
    # Blank sign fields. No lettering or mark.
    east.panel(28, 185.4, 21, 3, WHITE, .16)
    north.panel(10, 184, 14, 3, WHITE, .16)


def crown(m):
    """One turn of metal mesh. The rim falls clockwise from a seam on the east."""
    r, n = 12.6, 32
    base = ROOF-.8

    def at(i, k=1.0):
        a = -tau*i/n
        return (r*cos(a), r*sin(a), base+(20.2-10.6*i/n)*k)

    for i in range(n):
        a, b, c, d = at(i, 0), at(i+1, 0), at(i+1), at(i)
        m.quad(b, a, d, c, MESH)
        m.quad(a, b, c, d, MESH)
        m.beam(d, c, .24, RIM, 4 if m.detail else 3)
        if m.detail:
            for k in (.33, .67):
                m.wire(at(i, k), at(i+1, k), .055, FRAME)
        if i % 2 == 0:
            for p, q in ((0, .5), (.5, 1)):
                m.wire(at(i, p), at(i+2, q), .07, FRAME)
                m.wire(at(i+2, p), at(i, q), .07, FRAME)
        if (i*7) % 5 < 2 and m.detail:
            x, y, z = at(i, .3+(i*11 % 7)/11)
            m.box(x*1.012, y*1.012, z, .3, .3, .3, lit("f3f7ff"))
    m.beam(at(0, 0), at(0), .34, FRAME, 5)
    m.beam(at(n, 0), at(n), .3, FRAME, 5)
    # Rooftop gallery inside the mesh, plant around it.
    m.column(0, 0, base, 9, 4.3, VISION, 16, cap=WHITE)
    m.box(0, 0, base+4.3, 8, 6, 3, BLANK, bottom=False)
    for x, y, w, d, h in [(-12.8, 16.4, 6, 5, 2.8), (12.4, 16.6, 7, 4.6, 2.4), (-12.6, -16.6, 6.6, 5, 2.6)]:
        m.box(x, y, base, w, d, h, SOFFIT, bottom=False)
        if m.detail:
            for t in (-1, 1):
                m.column(x+t*w/4, y, base+h, 1, .35, DARK, 10)


def wing(m, x0, y0, x1, y1, h, sides):
    x, y, w, d = (x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0
    m.box(x, y, 0, w, d, h, WHITE, top=DECK, bottom=False)
    for j, face in enumerate(m.walls(rectangle(x, y, w, d))):
        if j not in sides:
            continue
        n = max(3, round(face.length/4))
        step = face.length/n
        face.panel(face.length/2, .5, face.length-1.2, 3.7, DARK, .06)
        for k, z in enumerate((5.6, 9.5)):
            face.panel(face.length/2, z, face.length-2, 2.3, VISION, .06)
            for b in range(n):
                if (b*5+k*3+j) % 7 < 2:
                    face.panel((b+.5)*step, z+.15, step-.7, 2, warm("b3a184"), .11)
        for b in range(n):
            if (b+j) % 3 == 0:
                face.panel((b+.5)*step, .8, step-.6, 3, warm("bd9f74"), .11)
        if m.detail:
            for b in range(1, n):
                face.panel(b*step, .5, .16, 11.3, EDGE, .16)
    m.edge([(x0+.2, y0+.2), (x1-.2, y0+.2), (x1-.2, y1-.2), (x0+.2, y1-.2)], h+.95, .07, EDGE, 3)


def podium(m):
    wing(m, 18.4, -21.5, 33, 36, 13.6, (0, 1, 2))
    wing(m, 4, 21.9, 18.4, 36, 13.6, (2, 3))
    wing(m, -24, -21.5, -18.4, 3, 13.6, (0, 2, 3))
    # Curved glass pavilion facing the park across the planted terrace.
    ring = [(-18.3, -20)]+[(-18.3-4.2*sin(pi*i/8), -20+21*i/8) for i in range(1, 8)]+[(-18.3, 1)]
    m.prism(ring[::-1], 13.6, 18.4, VISION, cap=False)
    m.prism([(x-(.6 if 0 < i < 8 else 0), y) for i, (x, y) in enumerate(ring)][::-1], 18.4, 19.3, WHITE)
    # Tall lobby glass, turning from the entrance side to the park side.
    walls = m.walls(rectangle(0, 0, W, D))
    for face, a, b in ((walls[2], 14.4, 35.4), (walls[3], .6, 18)):
        n = round((b-a)/3)
        step = (b-a)/n
        face.panel((a+b)/2, .4, b-a, 13.4, DARK, .12)
        for k in range(n):
            if k % 3 != 2:
                face.panel(a+(k+.5)*step, .7, step-.5, 9.8, warm("d0ab78"), .17)
            if m.detail:
                face.panel(a+k*step, .4, .24, 13.4, EDGE, .24)
    # Rear glazing on the lane toward the neighboring tower.
    for z in (.5, 5.6, 9.5):
        walls[0].panel(W/2, z, W-2, 3.7 if z < 1 else 2.3, DARK if z < 1 else VISION, .06)
    # Folded entrance canopy, rising toward the corner of the plaza.
    low = [(3.6, 21.9), (3.6, 33.6), (-24.4, 34.8), (-24.4, 3.6), (-18.3, 3.6), (-18.3, 21.9)]
    lift = [14.2, 15.2, 18.2, 15.2, 14.2, 14.2]
    under = [(x, y, z) for (x, y), z in zip(low, lift)]
    over = [(x, y, z+.7) for x, y, z in under]
    for a, b, c in ((0, 1, 2), (0, 2, 5), (5, 2, 3), (5, 3, 4)):
        m.tri(over[a], over[b], over[c], WHITE)
        m.tri(under[c], under[b], under[a], SOFFIT)
    for i in range(6):
        k = (i+1) % 6
        m.quad(under[i], under[k], over[k], over[i], EDGE)
    for x, y, h in [(-21.8, 6, 14.6), (-21.8, 17, 15.7), (-21.6, 28, 16.8), (-12, 31, 16.3), (-2, 31, 15.3)]:
        m.column(x, y, 0, .42, h, WHITE, 10 if m.detail else 6, cap=False)
    m.light(-14, 27, 3, 15, "ffd9a6")


def garden(m):
    # Planting on the podium roof and at the plaza edge.
    for x, y, w, d in [(-23, -9, 1.2, 22), (31.8, 8, 1.6, 50), (12, 34.8, 13, 1.6)]:
        m.box(x, y, 13.6, w, d, .7, leaf("5f7f4d"), bottom=False)
    for x, y, h in [(-23, -17, 4), (-23, -1, 3.8), (31.6, -14, 4.4), (31.6, 0, 4), (31.6, 14, 4.5),
                    (31.6, 28, 4), (14, 34.6, 3.8)]:
        m.tree(x, y, 14.2, h)
    for x, y, w, d in [(-10, 35.6, 9, 1.6)]:
        m.box(x, y, 0, w, d, .6, leaf("567846"), bottom=False)


def build(m):
    shaft(m)
    crown(m)
    podium(m)
    garden(m)
