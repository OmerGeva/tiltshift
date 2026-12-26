"""California Market Center, one block of the Los Angeles Fashion District.

Local +X runs toward East 9th Street, +Y toward Main Street. Street grade is
half a metre above the median survey ground. Towers A (Los Angeles Street) and
B (Main Street) share a pier rhythm. Tower C (Olympic) is a plain glass box.
"""
from math import cos, sin, tau
from art import glass, leaf, metal, pavers, warm

A = (-30.1, -36.3, 91.8, 6.95)
B = (-30.1, 18.2, 49.1, 62.1)
C = (-82.4, -34.8, -40.2, 61.5)
PAVILION = (65.9, 23.8, 79.5, 56.9)


def ring(r):
    x, y, u, v = r
    return [(x, y), (u, y), (u, v), (x, v)]


PLACE = dict(name="California Market Center", at=[-118.25535, 34.04048], angle=37.75,
             group="attraction", view=[8, 10, 22, 17.75, 56, 207], detail=110,
             replace=[ring(A), ring(B), ring(C), ring(PAVILION), ring((-30.1, 6.95, -2.1, 18.2))],
             lot=dict(ground=[-83.6, -37.5, 93, 63.3], surface="plaza"))

STONE = "d8cdbb"
PALE = "e6ddcd"
JOINT = "b7aa97"
GLASS = glass("3f5563")
BLACK = glass("2c3a44")
FRAME = metal("333c41")
SPANDREL = metal("28343b")
RIM = metal("9aa3a6")
WHITE = "d6d7d3"
PLANT = "c6c8c4"
GREY = "9fa19d"
STEEL = metal("8b9495")
FAN = metal("4a5355")
DECK = metal("6b665f")
LAMPS = [warm("6d6a5f"), warm("69706f"), warm("756b5b")]

ROOF, TOP = 50.5, 51.9
BELT, HEAD = 6.3, 49.3          # glazed part of the pier facade
FLOORS = 12
RISE = (HEAD-7.3)/FLOORS


def occupied(face, floor, bay, half=0):
    n = (face*7919+floor*104729+bay*1299709+half*15485863+97) & 0xffffffff
    n = ((n ^ (n >> 15))*2246822519) & 0xffffffff
    n = ((n ^ (n >> 13))*3266489917) & 0xffffffff
    return (n >> 16) % 100 < 14


def roof_edge(m, r, low, thick, tint):
    """Upstanding parapet. The outer face covers the head of the windows."""
    x, y, u, v = r
    inner = [(x+thick, y+thick), (u-thick, y+thick), (u-thick, v-thick), (x+thick, v-thick)]
    m.sides(ring(r), low, ring(r), TOP, tint)
    m.cap(ring(r), TOP, PALE, [inner[::-1]])
    m.sides(inner[::-1], ROOF, inner[::-1], TOP, tint)


def pier(m, face, s):
    """Tapered precast fin with a wider root in the glass line."""
    def side(a, b, low, top):
        m.quad(face.pt(a[0], low, a[1]), face.pt(b[0], low, b[1]),
               face.pt(b[0], top, b[1]), face.pt(a[0], top, a[1]), STONE)
    path = [(s-1.28, -.85), (s-.88, 0), (s+.88, 0), (s+1.28, -.85)]
    for a, b in zip(path, path[1:]):
        side(a, b, 0, HEAD)
    if m.detail:
        for z in (BELT+1, 14.6, 21.9, 29.2, 36.5, 43.8):
            face.panel(s, z, 1.76, .09, JOINT, .03)


def pier_facade(m, r, key, bays, hidden=()):
    for j, face in enumerate(m.walls(ring(r))):
        n = bays[j % 2]
        lap = 1.25
        pitch = (face.length-2*lap)/n
        skip = [i for i in range(n) if (j, i) in hidden]
        for i in range(n+1):
            if 0 < i < n and not (i in skip and i-1 in skip):
                pier(m, face, lap+i*pitch)
        first, last = min(set(range(n))-set(skip)), max(set(range(n))-set(skip))
        a, b = lap+first*pitch, lap+(last+1)*pitch
        mid, width = (a+b)/2, b-a
        # Precast belt over the street arcade, with a sloping sill.
        face.panel(mid, BELT-.4, width, 1.1, STONE, 0)
        m.quad(face.pt(a, BELT+.7, 0), face.pt(b, BELT+.7, 0),
               face.pt(b, 7.45, -.8), face.pt(a, 7.45, -.8), PALE)
        if m.detail:
            m.quad(face.pt(a, BELT-.4, -2.3), face.pt(b, BELT-.4, -2.3),
                   face.pt(b, BELT-.4, 0), face.pt(a, BELT-.4, 0), JOINT)
        for f in range(FLOORS):
            z = 7.3+f*RISE
            if m.detail:
                face.panel(mid, z-.03, width, .72, SPANDREL, -.74)
                face.panel(mid, z+2.95, width, .07, FRAME, -.72)
        for i in range(n):
            if i in skip:
                continue
            s = lap+(i+.5)*pitch
            # The slim central fin stops just above the roof edge.
            if m.detail:
                m.box(*face.xy(s, -.3), 7.1, .42, .86, 45.7, PALE, face.angle, bottom=False)
            else:
                face.panel(s, 7.1, .42, 44.9, PALE, .08)
            half = pitch/2-.21-1.28
            for q, t in enumerate((-1, 1)):
                c = s+t*(.21+half/2)
                if m.detail:
                    # Splayed window heads and shoulders.
                    lo, hi = c-t*half/2, c+t*(half/2+.42)
                    pts = [face.pt(lo, HEAD, .0), face.pt(hi, HEAD-1.15, .0), face.pt(hi, HEAD, .0)]
                    m.tri(*(pts if t > 0 else pts[::-1]), STONE)
                    pts = [face.pt(lo, BELT-.4, .0), face.pt(hi, BELT-1.35, .0), face.pt(hi, BELT-.4, .0)]
                    m.tri(*(pts if t > 0 else pts[::-1]), STONE)
                for f in range(FLOORS):
                    if occupied(key+j, f, i, q):
                        face.panel(c, 7.3+f*RISE+.72, half-.12, RISE-.86,
                                   LAMPS[(f+i+q) % 3], -.66)
            # A few open shopfronts in the arcade, dark in between.
            if (i*5+j*3+key) % 4 < 2:
                face.panel(s, .7, pitch-3.3, 3.5, LAMPS[(i+j) % 3], -2.2)
            if m.detail:
                face.panel(s, 4.35, pitch-2.1, .8, FRAME, -2.1)
                for t in (-1.5, 0, 1.5):
                    face.panel(s+t, .15, .11, 4.2, FRAME, -2.08)
    # Corner piers turn both faces.
    x, y, u, v = r
    for cx, sx in ((x, 1), (u, -1)):
        for cy, sy in ((y, 1), (v, -1)):
            m.box(cx+sx*1.07, cy+sy*1.07, 0, 2.14, 2.14, HEAD, STONE, top=False, bottom=False)


def inset(r, d):
    x, y, u, v = r
    return (x+d, y+d, u-d, v-d)


def slab(m, r, low, top, tint, cap=None):
    m.prism(ring(r), low, top, tint, cap)


def fans(m, r, low, top, along_x=True):
    """Cooling tower cells. A dark fan well sits in each lid."""
    slab(m, r, low, top-.5, STEEL, GREY)
    x, y, u, v = r
    for t in (.27, .73):
        cx, cy = (x+(u-x)*t, (y+v)/2) if along_x else ((x+u)/2, y+(v-y)*t)
        rad = .4*min(v-y if along_x else u-x, (u-x if along_x else v-y)/2)
        m.column(cx, cy, top-.5, rad, .5, STEEL, 12 if m.detail else 6, cap=FAN)


def tower_a(m):
    slab(m, inset(A, 2.4), 0, BELT, BLACK)
    m.prism(ring(inset(A, .8)), BELT, ROOF, GLASS, WHITE)
    hidden = {(2, i) for i in (11, 12, 13)}
    pier_facade(m, A, 0, (14, 5), hidden)
    roof_edge(m, A, HEAD, .85, STONE)
    slab(m, (-20.8, -26.3, 5.8, 3.1), ROOF, 55.6, PLANT, WHITE)
    slab(m, (-18.3, 3.1, -11.4, 12.5), ROOF, 56.3, PLANT, WHITE)
    slab(m, (21.8, -28, 82.2, -1), ROOF, 55.5, PLANT, WHITE)
    slab(m, (30, -10.6, 41, 2.4), ROOF, 58.4, PLANT, WHITE)
    slab(m, (19, -19.6, 25, -9.4), ROOF, 58.6, PLANT, WHITE)
    fans(m, (-2.6, -16.5, 7.3, -9.8), ROOF, 57.9)
    for x in (67.5, 71.5, 75.5):
        slab(m, (x-1.1, -20.6, x+1.1, -7.6), 55.5, 57.3, STEEL, GREY)
    slab(m, (78.4, -21, 81.6, -10.5), 55.5, 57.5, PLANT, GREY)
    if m.detail:
        for x in (43, 50):
            slab(m, (x, -19.5, x+4.6, -17.4), 55.5, 56.1, STEEL, FAN)
        for x, y in ((9.5, -4), (13, -20), (16.5, -9)):
            slab(m, (x, y, x+2.5, y+2.2), ROOF, 52.3, STEEL, GREY)
        for x in (47, 53, 59):
            slab(m, (x, -7.4, x+3.4, -4), 55.5, 56.9, PLANT, GREY)
        slab(m, (60, .5, 81.5, .75), ROOF, 54.7, STEEL)
        slab(m, (44.5, .2, 57, 2.6), ROOF, 51.7, leaf("6c7b57"))


def tower_b(m):
    deck = (41.3, 21, 47.9, 59.8)
    well = ring(deck)[::-1]
    slab(m, inset(B, 2.4), 0, BELT, BLACK)
    body = ring(inset(B, .8))
    m.sides(body, BELT, body, ROOF, GLASS)
    m.cap(body, ROOF, WHITE, [well])
    # Open roof terrace set one floor down behind the 9th Street frame.
    m.sides(well, 46.9, well, ROOF, BLACK)
    m.cap(ring(deck), 46.9, "9c8d78")
    pier_facade(m, B, 11, (9, 5), {(0, i) for i in (0, 1, 2)})
    roof_edge(m, B, HEAD, .85, STONE)
    m.prism([(-20.7, 24.9), (40.6, 24.9), (40.6, 45), (14.5, 45), (14.5, 53.6), (-20.7, 53.6)],
            ROOF, 55.9, PLANT, WHITE)
    slab(m, (-18.2, 31, -11.4, 48.5), 55.9, 58.7, PLANT, WHITE)
    slab(m, (29.9, 23.3, 41, 36.4), ROOF, 58.4, PLANT, WHITE)
    fans(m, (18.2, 46, 24, 50.4), ROOF, 57.2)
    fans(m, (28.2, 46, 34, 50.4), ROOF, 57.2)
    slab(m, (14.5, 53.2, 40.6, 53.6), ROOF, 55.9, PLANT)
    if m.detail:
        slab(m, (40.2, 45, 40.6, 53.2), ROOF, 55.9, PLANT)
        for y in (25, 33, 41, 49, 57):
            slab(m, (42.2, y-2.2, 43.4, y+1.6), 46.9, 47.9, PALE, leaf("6f8457"))
        for x, y in ((-6, 34), (-1, 44), (6, 29), (17, 36), (22, 28)):
            slab(m, (x, y, x+3.4, y+2), 55.9, 56.8, STEEL, GREY)


def links(m):
    # The west link joins A and B. A narrower one reaches C over the alley.
    x, y, u, v = -29.4, 6.95, -2.2, 18.2
    slab(m, (x, y, u, v), 6.6, ROOF, GLASS, WHITE)
    slab(m, (-40.2, 9.4, x, 17.1), 6.6, ROOF, BLACK, WHITE)
    for (a, b), key in ((((u, y), (u, v)), 23), (((-40.2, 9.4), (x, 9.4)), 25), (((x, 17.1), (-40.2, 17.1)), 26)):
        face = m.wall(a, b)
        s = face.length/2
        for f in range(FLOORS):
            z = 7.3+f*RISE
            face.panel(s, z, face.length, .5, STONE if key == 23 else FRAME, .08)
            for i in range(3):
                if occupied(key, f, i):
                    face.panel(face.length*(i+.5)/3, z+.65, face.length/3-.35, 2.5, LAMPS[i], .06)
    m.wall((u, y), (u, v)).box(5.62, ROOF-.6, 11.2, .4, 1.6, STONE, -.1)
    # Six open sky bridges, one at every second floor.
    for i, z in enumerate((10.5, 17.6, 24.8, 32.1, 39.4, 46.8)):
        m.box(35.15, 12.58, z-.7, 7.5, 12.8, .7, FRAME, top=DECK)
        for x in (31.45, 38.85):
            if m.detail:
                for h in (.55, 1.1):
                    m.wire((x, 7, z+h), (x, 18.2, z+h), .045, RIM)
                for y in (7.4, 10.1, 12.6, 15.1, 17.8):
                    m.wire((x, y, z), (x, y, z+1.1), .045, RIM)
            m.light(x, 12.6, z+2, 4.5, "ffcf98")
    # Raised walk around the passage between the towers.
    m.box(14.5, 7.6, 9.9, 33.4, 1.3, .6, STONE)
    m.box(14.5, 17.55, 9.9, 33.4, 1.3, .6, STONE)


def tower_c(m):
    slab(m, inset(C, 1.7), 0, 6, BLACK)
    m.prism(ring(C), 6, ROOF, BLACK, WHITE)
    x, y, u, v = C
    inner = ring(inset(C, .5))
    m.sides(ring(C), ROOF, ring(C), 51.1, RIM)
    m.cap(ring(C), 51.1, RIM, [inner[::-1]])
    m.sides(inner[::-1], ROOF, inner[::-1], 51.1, RIM)
    m.cap(ring(C)[::-1], 6, FRAME)
    for j, face in enumerate(m.walls(ring(C))):
        n = 10 if j % 2 == 0 else 23
        step = face.length/n
        if m.detail:
            for f in range(FLOORS+1):
                z = 6+f*3.68
                face.panel(face.length/2, z, face.length, .16, RIM, .1)
                if f < FLOORS:
                    face.panel(face.length/2, z+.95, face.length, .07, STEEL, .09)
            for i in range(1, n):
                face.panel(i*step, 6, .09, 44.4, FRAME, .07)
        for i in range(n):
            for f in range(FLOORS):
                if occupied(31+j, f, i):
                    face.panel((i+.5)*step, 6+f*3.68+1.05, step-.3, 2.45, LAMPS[(i+f) % 3], .05)
            if i % 2 == 0:
                m.box(*face.xy((i+.5)*step, -.7), 0, .9, .9, 6, STONE, face.angle, top=False, bottom=False)
            if (i*3+j) % 5 < 2:
                face.panel((i+.5)*step, .6, step-1.1, 3.7, LAMPS[i % 3], -1.6)
    m.prism([(-66.4, -8.4), (-47.6, -8.4), (-47.6, 49), (-61, 49), (-61, 50.5), (-70, 50.5),
             (-70, 27.6), (-75, 27.6), (-75, 0), (-66.4, 0)], ROOF, 57.4, PLANT, GREY)
    slab(m, (-69.8, 43, -61.3, 50.3), 57.4, 58.6, PLANT, GREY)
    # Rooftop landing square, with a plain ring in place of its letter.
    slab(m, (-65, 7.3, -53.2, 19.1), 57.4, 57.5, "e6e6e1")
    if m.detail:
        for i in range(20):
            a, b = i*tau/20, (i+1)*tau/20
            m.quad(*[(-59.1+r*cos(t), 13.2+r*sin(t), 57.56) for r, t in ((3.1, a), (3.6, a), (3.6, b), (3.1, b))],
                   "bd5c50")
    fans(m, (-55.8, -25, -49.8, -15.4), ROOF, 57.8, along_x=False)
    if m.detail:
        slab(m, (-57.5, -27, -56.9, -13.5), ROOF, 52.6, metal("6f9a8b"))
        slab(m, (-48.7, -27, -48.1, -13.5), ROOF, 52.6, metal("6f9a8b"))
        for bx, by in ((-73, -20), (-66, -25), (-78, 38)):
            slab(m, (bx, by, bx+4.5, by+2.4), ROOF, 52.1, STEEL, GREY)


def plaza(m):
    """Slatted canopy over a glazed kiosk and low planted islands."""
    x, y, u, v = PAVILION
    white = "dedcd5"
    slab(m, (68, 38.8, 77.6, 54.6), 0, 4.6, GLASS, PLANT)
    m.light(72.7, 32, 2, 7, "ffd19a")
    face = m.wall((77.6, 38.8), (77.6, 54.6))
    for i in (0, 2, 3):
        face.panel(2+i*3.9, .5, 3.3, 3, LAMPS[i % 3], .05)
    for a, b in ((x, x+.45), (u-.45, u)):
        slab(m, (a, y, b, v), 6.55, 7, white)
    n = 34 if m.detail else 9
    pitch = (v-y)/n
    for i in range(n):
        c = y+(i+.5)*pitch
        w = pitch*.3 if m.detail else pitch*.36
        m.box((x+u)/2, c, 6.66, u-x-.9, 2*w, .26, white, bottom=m.detail)
    for a in (68.4, 77):
        for b in (26.2, 36.4, 46.4, 55.8):
            m.column(a, b, 0, .2, 6.6, white, 8 if m.detail else 4, cap=False)
    beds = [(54, 40.5, 5.5, 3.2), (59.5, 30, 4.6, 5.4), (83.6, 27.5, 3.2, 6), (84, 43, 3.1, 6.4),
            (80.5, 58, 5, 2.4), (57, 11.4, 4, 1.7), (73.5, 11.4, 4.2, 1.7)]
    k = 14 if m.detail else 7
    for cx, cy, a, b in beds:
        path = [(cx+a*cos(i*tau/k), cy+b*sin(i*tau/k)) for i in range(k)]
        m.prism(path, 0, .55, "a99d8a", leaf("6d8454"))
    for tx, ty, h in ((53, 44, 6.8), (60, 32, 6.8), (85, 27, 8.3), (84.2, 45, 8.6),
                      (81.2, 57.5, 6.5), (56.4, 11.3, 6), (73.4, 11.3, 6.5), (-35.5, 42, 8.5)):
        m.tree(tx, ty, .4, h)
    if m.detail:
        for t in range(-26, 48, 6):
            m.box(t+3, 12.6, 0, .3, 9.4, .04, pavers("a59c8f"), bottom=False)


def build(m):
    tower_a(m)
    tower_b(m)
    links(m)
    tower_c(m)
    plaza(m)
