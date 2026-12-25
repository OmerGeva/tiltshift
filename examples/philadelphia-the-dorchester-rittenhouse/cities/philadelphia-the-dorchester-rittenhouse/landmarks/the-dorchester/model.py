"""The Dorchester, an L-shaped concrete apartment tower on Rittenhouse Square."""
from art import glass, leaf, metal, rectangle, warm, water

PLACE = dict(name="The Dorchester", at=[-75.17363, 39.94907], angle=-9.6,
             group="attraction", view=[4, 0, 43, 18.15, 60, -48], detail=70,
             replace=[[(-34.55, -16.9), (-14.85, -16.9), (-14.85, -11.6), (-6.2, -11.6),
                       (-6.2, -16.7), (40.5, -16.7), (40.5, 3.05), (-6.2, 3.05),
                       (-6.2, -.1), (-14.85, -.1), (-14.85, 20), (-34.55, 20)]],
             lot=dict(ground=[(-35.8, -18.2), (41.8, -18.2), (41.8, 4.6), (-7.2, 4.6),
                              (-7.2, 1), (-13.8, 1), (-13.8, 21), (-35.8, 21)], surface="plaza"))

CONCRETE = "cfc8b9"
PIER = "dad4c7"
SLAB = "c5beb0"
SHADE = "a39c90"
GLASS = glass("7d8580")
BACK = glass("41494d")
# Without frames, slabs and soffits the distant panes need a lighter tone.
FAR_GLASS, FAR_BACK = glass("8f9590"), glass("777b78")
FRAME = metal("b9bab4")
RAIL = metal("6c6b67")
BRICK = "93705d"
GRAVEL = "aaa192"
DECK = "ab8a7a"
WHITE = "e4e2db"
ROOMS = [warm(c) for c in ("968b78", "8e8a80", "9c8869")]

FLOOR, FIRST, STOREYS = 2.608, 5.38, 29
SOFFIT, CROWN = 5.1, 81.3
INSET, REACH = 1.25, 1.28


def level(k):
    return FIRST+k*FLOOR


def occupied(seed, k, bay):
    """Scattered, repeatable rooms, about one in eight."""
    h = (seed*7919+k*104729+bay*1299709) & 0xffffffff
    h = ((h ^ (h >> 13))*1274126177) & 0xffffffff
    h ^= h >> 16
    return h % 8 == 0, h >> 8


class Facade:
    """One straight wall. Bays and balconies are measured from its start."""

    def __init__(self, seed, a, b, windows=(), balconies=(), reach=REACH):
        self.seed, self.a, self.b, self.reach = seed, a, b, reach
        self.windows, self.balconies = windows, balconies

    def ring(self, m):
        w = m.wall(self.a, self.b)
        points = [self.a]
        for lo, hi in self.balconies:
            if lo > 0:
                points.append(w.xy(lo))
            points += [w.xy(lo, -INSET), w.xy(hi, -INSET)]
            if hi < w.length:
                points.append(w.xy(hi))
        # A recess spanning the full wall has no corner of its own.
        if self.balconies and self.balconies[0][0] <= 0:
            points = points[1:]
        return points

    def glaze(self, m, lo, hi, n, top=CROWN):
        w, mid, width = m.wall(self.a, self.b), (lo+hi)/2, hi-lo
        floors = round((top-CROWN)/FLOOR)+STOREYS
        w.panel(mid, FIRST, width, level(floors)-FIRST, GLASS if m.detail else FAR_GLASS, .05)
        bay = width/n
        for k in range(floors+1):
            z, h = level(k)-(.3 if k else .28), .92
            if k == floors:
                h = top-z
            if m.detail:
                p, q = [(w.pt(lo, t, .26), w.pt(hi, t, .26)) for t in (z, z+h)]
                r, s = [(w.pt(lo, t, .05), w.pt(hi, t, .05)) for t in (z, z+h)]
                m.quad(p[0], p[1], q[1], q[0], CONCRETE)
                m.quad(q[0], q[1], s[1], s[0], PIER)
                m.quad(r[0], r[1], p[1], p[0], SHADE)
                if k < floors:
                    w.panel(mid, z+1.35, width, .07, FRAME, .16)
            else:
                w.panel(mid, z, width, h, CONCRETE, .2)
            if k == floors:
                continue
            for i in range(n):
                on, h = occupied(self.seed+int(lo*3), k, i)
                if on:
                    half = h % 3 == 0
                    shift = bay/4*(1 if h & 8 else -1) if half else 0
                    w.panel(lo+bay*(i+.5)+shift, level(k)+.6, bay*(.47 if half else .94), 1.72,
                            ROOMS[h % len(ROOMS)], .1)
        if m.detail:
            lights = 4 if bay > 3 else 2
            for i in range(n):
                for j in range(1, lights):
                    w.panel(lo+bay*(i+j/lights), FIRST, .09, level(floors)-FIRST, FRAME, .16)
        for i in range(1, n):
            self.pier(m, w, lo+bay*i, .3, top)

    def pier(self, m, w, s, width, top, base=FIRST):
        if m.detail:
            m.prism([w.xy(s-width/2, .4), w.xy(s+width/2, .4), w.xy(s+width/2, 0),
                     w.xy(s-width/2, 0)], base, top, PIER)
        else:
            w.panel(s, base, width, top-base, PIER, .3)

    def balcony(self, m, lo, hi):
        w, mid, width = m.wall(self.a, self.b), (lo+hi)/2, hi-lo
        out = self.reach
        w.panel(mid, FIRST, width, CROWN-FIRST-.3, BACK if m.detail else FAR_BACK, -INSET+.06)
        for k in range(STOREYS):
            z = level(k)
            front = [w.pt(lo, z-.22, out), w.pt(hi, z-.22, out), w.pt(hi, z+1, out), w.pt(lo, z+1, out)]
            m.quad(*front, PIER)
            on, h = occupied(self.seed+77+int(lo*5), k, 0)
            if on:
                w.panel(mid+(width/4 if h & 8 else -width/4), z+.05, width*.44, 2.15,
                        ROOMS[h % len(ROOMS)], -INSET+.12)
            if not m.detail:
                continue
            m.quad(w.pt(lo, z, out), w.pt(hi, z, out), w.pt(hi, z, -INSET), w.pt(lo, z, -INSET), SLAB)
            m.quad(w.pt(lo, z-.22, -INSET), w.pt(hi, z-.22, -INSET), front[1], front[0], SHADE)
            m.quad(w.pt(hi, z, out-.14), w.pt(lo, z, out-.14), w.pt(lo, z+1, out-.14), w.pt(hi, z+1, out-.14), SLAB)
            m.quad(front[3], front[2], w.pt(hi, z+1, out-.14), w.pt(lo, z+1, out-.14), PIER)
            if out < .5:
                continue
            for s in (lo, hi):
                ends = [w.pt(s, z-.22, 0), w.pt(s, z-.22, out), w.pt(s, z, out), w.pt(s, z, 0)]
                rail = [w.pt(s, z+.9, 0), w.pt(s, z+.9, out), w.pt(s, z+1, out), w.pt(s, z+1, 0)]
                if s == lo:
                    ends, rail = ends[::-1], rail[::-1]
                m.quad(*ends, SLAB)
                m.quad(*rail, RAIL)
        # Thin roof slab over the top balcony and its recess.
        w.box(mid, CROWN-.28, width+.2, INSET+out+.05, .28, PIER, (out-INSET+.05)/2)

    def draw(self, m):
        for lo, hi, n in self.windows:
            self.glaze(m, lo, hi, n)
        for lo, hi in self.balconies:
            self.balcony(m, lo, hi)


# Counterclockwise. South and north are the local street directions.
FACADES = [
    Facade(1, (-34.55, -16.9), (-14.85, -16.9), [(5.85, 14.35, 2)], [(1.15, 5.85), (14.35, 18.75)]),
    Facade(2, (-14.85, -16.9), (-14.85, -11.6), [(.9, 5.1, 1)]),
    Facade(3, (-14.85, -11.6), (-6.2, -11.6), [], [(0, 8.65)], .1),
    Facade(4, (-6.2, -11.6), (-6.2, -16.7), [(.2, 4.2, 1)]),
    Facade(5, (-6.2, -16.7), (40.5, -16.7), [(.9, 12.9, 3), (17.4, 21.2, 1), (25.7, 29.8, 1), (34.2, 45.7, 3)],
           [(12.9, 17.4), (21.2, 25.7), (29.8, 34.2)]),
    Facade(6, (40.5, -16.7), (40.5, 3.05), [(5.9, 14.4, 2)], [(1.5, 5.9), (14.4, 18.7)]),
    Facade(7, (40.5, 3.05), (-6.2, 3.05), [(.9, 16.8, 4), (33.9, 45.9, 3)]),
    Facade(8, (-6.2, 3.05), (-6.2, -.1)),
    Facade(9, (-6.2, -.1), (-14.85, -.1), [(.2, 8.45, 2)]),
    Facade(10, (-14.85, -.1), (-14.85, 20), [(.3, 19.2, 4)]),
    Facade(11, (-14.85, 20), (-34.55, 20), [(5.8, 14.35, 2)], [(1.4, 5.8), (14.35, 18.8)]),
    Facade(12, (-34.55, 20), (-34.55, -16.9), [(1, 9.7, 2), (14.2, 22.8, 2), (27.3, 35.9, 2)],
           [(9.7, 14.2), (22.8, 27.3)]),
]
BAY_ROOF = 78.8


def oriel(m, seed, x):
    """Triangular bay turned toward the square."""
    ring = [(x+2.65, 3.05), (x, 4.52), (x-2.65, 3.05)]
    m.prism(ring, SOFFIT, BAY_ROOF, CONCRETE, PIER, bottom=m.detail)
    for i in (0, 1):
        f = Facade(seed+i, ring[i], ring[i+1])
        f.glaze(m, .22, 2.81, 1, BAY_ROOF)


def parapet(m, x0, y0, x1, y1, floor, top, tint, t=.32, lower=CROWN):
    outer = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    inner = [(x0+t, y0+t), (x1-t, y0+t), (x1-t, y1-t), (x0+t, y1-t)]
    m.sides(outer, lower, outer, top, tint)
    m.sides(inner[::-1], floor, inner[::-1], top, SHADE)
    m.sides(outer, top, inner, top, PIER)


def street_level(m):
    """Open piers, recessed shops and a glazed lobby toward the square."""
    base = [(-33.3, -15.7), (-15.9, -15.7), (-15.9, -11), (-5.2, -11), (-5.2, -15.5),
            (34, -15.5), (34, -10.9), (39.2, -10.9), (39.2, -2.2), (34, -2.2),
            (34, 1.9), (-7, 1.9), (-7, -.4), (-15.4, -.4), (-15.4, 18.8), (-33.3, 18.8)]
    m.prism(base, 0, SOFFIT, SHADE, cap=False)
    # Piers repeat the window bays. The two outer bays by the lobby stay open.
    lines = {0: (.6, 5.85, 10.1, 14.35, 19.1), 4: (.5, 4.9, 8.9, 12.9, 17.4, 21.2, 25.7, 29.8, 34.2, 38, 42, 45.95),
             5: (.75, 5.9, 10.15, 14.4, 19.15), 6: (4.9, 8.9, 12.9, 16.8, 22.5, 28.2, 33.9, 38, 42, 46.1),
             9: (.6, 5, 9.75, 14.5, 19.5), 10: (.6, 5.8, 10.1, 14.35, 19.1),
             11: (.6, 5.3, 9.7, 14.2, 18.5, 22.8, 27.3, 31.6, 36.2)}
    for i, stops in lines.items():
        f = FACADES[i]
        w = m.wall(f.a, f.b)
        for s in stops:
            corner = s < 1.2 or s > w.length-1.2
            m.box(*w.xy(s, -.36), 0, 1.1 if corner else .55, .7, SOFFIT+.1, PIER, w.angle, top=False, bottom=False)
    for i, w in enumerate(m.walls(base)):
        if i in (0, 5, 14, 15):       # shop windows and lobby glass on the streets
            n = max(2, round(w.length/4.3))
            for j in range(n):
                s = w.length*(j+.5)/n
                lit = i == 15 and j in (0, 1, 4, 6) or i == 14 and j in (0, 3) or i == 0 and j == 1
                if i == 5:
                    continue
                w.panel(s, .55, w.length/n-.6, 3, warm("b7a27c") if lit else BACK, .07)
        if i == 4:
            for j in range(9):
                w.panel(2.2+j*4.3, 1, 3.3, 2.5, warm("a99878") if j in (2, 6, 7) else BACK, .07)
        if i == 7:                    # lobby
            w.panel(w.length/2, .15, 8.1, 3.7, warm("c0a881"), .07)
            if m.detail:
                for s in (.3, 2.3, 3.5, 5.2, 6.4, 8.4):
                    w.panel(s, .15, .12, 3.7, FRAME, .14)
                w.panel(w.length/2, 2.75, 8.1, .1, FRAME, .14)
    # Lobby canopy with a timber edge and no lettering.
    m.box(41.7, -6.55, 3.86, 5, 7.7, .28, "a87950", top=PIER)
    m.light(41.6, -6.55, 1.2, 2.6, "ffd197")
    # Light glass canopy at the side entry and plain shop awnings.
    m.box(-36.4, -8.7, 3.42, 4, 3.9, .16, metal("a8bdc4"))
    m.light(-35.8, -8.7, 1.1, 2.2, "ffd197")
    awning = "35564a"
    for i, stops in ((11, (3, 7.5, 12, 16.4, 20.6)), (10, (8, 12.2))):
        w = m.wall(FACADES[i].a, FACADES[i].b)
        for s in stops:
            m.quad(w.pt(s-1.75, 2.75, .75), w.pt(s+1.75, 2.75, .75), w.pt(s+1.75, 3.7, -.6), w.pt(s-1.75, 3.7, -.6), awning)
    m.box(-10.5, -14.6, .02, 6.8, 2.8, .75, leaf("648455"), bottom=False)


def roofs(m):
    # Taller west wing: patio slab to the south and a sunken cooling yard.
    parapet(m, -34.55, -16.9, -14.85, 20, 82, 85.42, CONCRETE)
    m.cap([(-34.23, -16.58), (-15.17, -16.58), (-15.17, 7), (-34.23, 7)], 85.25, GRAVEL)
    m.cap([(-34.23, 7), (-15.17, 7), (-15.17, 19.68), (-34.23, 19.68)], 82.02, SHADE)
    m.quad((-15.17, 7, 82), (-34.23, 7, 82), (-34.23, 7, 85.25), (-15.17, 7, 85.25), CONCRETE)
    for i, spans in ((10, ((1.4, 5.8), (5.8, 10.1), (10.1, 14.35), (14.35, 18.8))),
                     (11, ((1, 5.3), (5.3, 9.7), (9.7, 14.2))),
                     (9, ((10, 14.4), (14.4, 19)))):
        w = m.wall(FACADES[i].a, FACADES[i].b)
        for lo, hi in spans:
            w.panel((lo+hi)/2, 82.35, hi-lo-.5, 1.75, "46433f", .07)
            if m.detail:
                for z in (82.8, 83.25, 83.7):
                    w.panel((lo+hi)/2, z, hi-lo-.5, .08, SHADE, .13)
    for i, spans in ((11, ((14.2, 18.5), (18.5, 22.8), (22.8, 27.3), (27.3, 31.6), (31.6, 35.9))),
                     (0, ((1.15, 5.85), (5.85, 10.1), (10.1, 14.35), (14.35, 18.75)))):
        w = m.wall(FACADES[i].a, FACADES[i].b)
        for j, (lo, hi) in enumerate(spans):
            w.panel((lo+hi)/2, 82.35, hi-lo-.5, 1.75, ROOMS[0] if (i+j) % 5 == 0 else GLASS, .07)
            if m.detail:
                for t in (.33, .67):
                    w.panel(lo+(hi-lo)*t, 82.35, .1, 1.75, FRAME, .13)
    # Three banks of coolers, each with two rows of fans.
    for x in (-29.7, -25, -20.3):
        m.box(x, 15.1, 82.02, 3.9, 6.4, 3.04, "bcbbb4", bottom=False)
        for i in range(2):
            if m.detail:
                for j in range(6):
                    m.cap([(x-.95+1.9*i+dx, 12.45+j*1.06+dy) for dx, dy in
                           ((.4, -.2), (.4, .2), (.17, .43), (-.17, .43), (-.4, .2), (-.4, -.2), (-.17, -.43), (.17, -.43))],
                          85.12, "3f4344")
            else:
                m.cap(rectangle(x-.95+1.9*i, 15.1, .7, 5.9), 85.12, "6a6d6c")
    m.box(-20.5, 9.2, 82.02, 3.6, 1.5, 1.9, metal("c5c9c8"), bottom=False)
    m.box(-27.5, 9, 82.02, 5, 1.2, 1.2, metal("aeb1af"), bottom=False)

    # Lower east wing with its pool terrace.
    parapet(m, -6.2, -16.7, 40.5, 3.05, 82, 83.05, CONCRETE)
    pool = [(.4, -5.1), (17.6, -5.1), (17.6, .1), (.4, .1)]
    m.cap([(-5.88, -16.38), (40.18, -16.38), (40.18, 2.73), (-5.88, 2.73)], 82, DECK, [pool])
    rim = [(.05, -5.45), (17.95, -5.45), (17.95, .45), (.05, .45)]
    m.sides(rim, 82, rim, 82.12, WHITE)
    m.sides(rim, 82.12, pool, 82.12, WHITE)
    m.sides(pool[::-1], 81.7, pool[::-1], 82.12, "a9ced3")
    m.cap(pool, 81.75, water("6fc3d6"))
    if m.detail:
        for y in (-3.8, -2.5, -1.2):
            m.cap(rectangle(9, y, 13.6, .16), 81.8, "3f7c91")
        for y in (-8.1, -10.3):
            for i in range(11):
                m.box(2+i*2.05, y, 82, .65, 1.75, .38, WHITE if i % 4 else "7f8c8c", bottom=False)
        for x, y in ((-1.2, 1.6), (19.4, 1.6), (19.4, -6.5), (28, -14.8), (37.8, -14.8), (37.8, 1.3)):
            m.column(x, y, 82, .45, .5, "a8674c", 6)
            m.column(x, y, 82.5, .55, .7, leaf("64874f"), 6, .25)
    m.box(26.55, -4.55, 82, 6.9, 2.9, 3.25, BRICK, top=GRAVEL, bottom=False)
    m.sides([(-14.85, -11.6), (-6.2, -11.6), (-6.2, -.1), (-14.85, -.1)], CROWN,
            [(-14.85, -11.6), (-6.2, -11.6), (-6.2, -.1), (-14.85, -.1)], 82.05, CONCRETE)
    m.cap([(-14.85, -2), (-6.2, -2), (-6.2, -.1), (-14.85, -.1)], 82.05, GRAVEL)

    # Stepped lift and plant house. Its pool wall is plain, without the mural.
    for x0, y0, x1, y1, z0, top in ((-15, -11.6, -6.2, -2.1, 82, 91.35), (-23.6, -8.4, -15, -2.1, 85.2, 90.75),
                                    (-6.2, -7.7, -3.05, -2.3, 82, 90.75)):
        m.box((x0+x1)/2, (y0+y1)/2, z0, x1-x0, y1-y0, top-z0-.45, BRICK, top=GRAVEL, bottom=False)
        m.box((x0+x1)/2, (y0+y1)/2, top-.45, x1-x0+.16, y1-y0+.16, .45, CONCRETE, top=GRAVEL, bottom=False)
        for x in (x0, x1):
            for y in (y0, y1):
                m.box(x, y, z0, .6, .6, top-z0, PIER, bottom=False)
    m.box(-10.6, -11.62, 84.6, 4.6, .16, 4.6, SHADE, bottom=False)
    m.box(-4.85, -3.5, 90.7, 1.3, 1.5, 1.75, BRICK, bottom=False)
    m.box(-4.85, -3.5, 92.45, 1.75, 1.95, .3, "53504b")
    m.box(-19.6, -2.7, 90.75, .5, .5, 2, RAIL, bottom=False)
    if m.detail:
        for x, y in ((-22.6, -7.6), (-16.4, -7.5)):
            m.wire((x, y, 90.7), (x, y, 92.4), .05, RAIL)
        rail = [(-5.7, -16.5), (40.3, -16.5), (40.3, 2.85), (-5.7, 2.85)]
        for a, b in zip(rail, rail[1:]):
            m.wire((*a, 83.5), (*b, 83.5), .045, FRAME)


def build(m):
    outline = [p for f in FACADES for p in f.ring(m)]
    m.sides(outline, SOFFIT, outline, CROWN, CONCRETE)
    if m.detail:
        m.cap(outline, SOFFIT, SHADE)
    for f in FACADES:
        f.draw(m)
    for i, x in enumerate((9.3, 15, 20.7)):
        oriel(m, 40+i*2, x)
    street_level(m)
    roofs(m)
