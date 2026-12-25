"""Jasper, 45 Lansing Street. Local measurements in metres. See source.json.

-Y faces Harrison Street, +Y Lansing Street, +X First Street.
"""
from math import hypot
from art import glass, leaf, metal, window

PLACE = dict(name='Jasper', at=[-122.3937431, 37.7858886], angle=45, group='building',
             view=[-2, -2, 64, 17.75, 56, -14], detail=54,
             replace=[[[-16.4, -22.9], [13.9, -22.9], [13.9, 23.3], [-16.4, 23.3]]])

F = 3.02             # storey height
ROOF = 122.5         # main roof deck
RIM = 126.1          # white parapet at its high corners
PEAK = 131.6         # glass corner on Lansing Street
BODY = [(-15.9, -21.5), (10, -21.5), (10, 4.2), (11.2, 15.4), (-15.9, 15.4)]

# Bays along each face: kind, start, end, in metres from the wall's first point.
# w = window strip, p = white pier, b = balcony stack, g = curtain wall.
SOUTH = [('p', 0, .7), ('w', .7, 3.4), ('p', 3.4, 4.7), ('b', 4.7, 8.7), ('p', 8.7, 9.8),
         ('w', 9.8, 12.1), ('p', 12.1, 13.2), ('b', 13.2, 18), ('p', 18, 19.2),
         ('w', 19.2, 21.6), ('p', 21.6, 22.7), ('w', 22.7, 25), ('p', 25, 25.9)]
EAST = [('p', 0, 1.6), ('w', 1.6, 4.2), ('p', 4.2, 6), ('w', 6, 8.2), ('p', 8.2, 9.5),
        ('w', 9.5, 11.3), ('p', 11.3, 13.5), ('b', 13.5, 17.3), ('p', 17.3, 19.2),
        ('w', 19.2, 21.8), ('b', 21.8, 25.7)]
NORTH = [('g', 0, 8.5), ('b', 8.5, 12.2), ('w', 12.2, 16.2), ('p', 16.2, 18),
         ('b', 18, 22), ('p', 22, 23.2), ('w', 23.2, 25.6), ('p', 25.6, 27.1)]
WEST = [('w', 0, 3), ('w', 3, 6.6), ('p', 6.6, 10.8), ('w', 10.8, 17.4), ('p', 17.4, 19.6),
        ('w', 19.6, 20.6), ('p', 20.6, 23), ('w', 23, 25.7), ('p', 25.7, 30.4),
        ('w', 30.4, 36.9)]


def chance(*key):
    n = 2166136261
    for k in key:
        n = ((n ^ (k+17))*16777619) & 0xffffffff
    n ^= n >> 15
    n = (n*2246822519) & 0xffffffff
    return ((n ^ (n >> 13)) & 0xffff)/65536


def build(m):
    white = metal('e8e6df')
    cap = metal('d6d5cf')
    joint = metal('b9bab6')
    deck = metal('8e9291')
    pale = metal('c9cbc8')
    grey = metal('aeb2b1')
    plant = metal('9ba1a1')
    dark = metal('3a454b')
    pane = glass('557a8d')
    navy = glass('365a6e')
    spandrel = glass('3f5f6e')
    guard = glass('7ea6ab')
    room = window('5b8299')
    green = leaf('55693f')

    def screen(path, foot, tint, t=.45, inside=None):
        """A thin wall with a sloping top. Points are x, y, top; interior on the left."""
        inner = []
        for i, p in enumerate(path):
            n = []
            if i:
                a = path[i-1]
                d = hypot(p[0]-a[0], p[1]-a[1])
                n.append((-(p[1]-a[1])/d, (p[0]-a[0])/d))
            if i+1 < len(path):
                b = path[i+1]
                d = hypot(b[0]-p[0], b[1]-p[1])
                n.append((-(b[1]-p[1])/d, (b[0]-p[0])/d))
            k = t if len(n) == 1 else t/(1+n[0][0]*n[1][0]+n[0][1]*n[1][1])
            inner.append((p[0]+k*sum(q[0] for q in n), p[1]+k*sum(q[1] for q in n), p[2]))
        low = lambda p: (p[0], p[1], foot)
        for a, b, c, d in zip(path, path[1:], inner, inner[1:]):
            m.quad(low(a), low(b), b, a, tint)
            m.quad(low(d), low(c), c, d, inside or tint)
            m.quad(a, b, d, c, cap)
        m.quad(low(inner[0]), low(path[0]), path[0], inner[0], tint)
        m.quad(low(path[-1]), low(inner[-1]), inner[-1], path[-1], tint)

    def slab(w, s, z, wide, deep, h, tint):
        """A projecting slab without its hidden back face."""
        a, b = s-wide/2, s+wide/2
        p = [w.pt(a, z, 0), w.pt(a, z, deep), w.pt(b, z, deep), w.pt(b, z, 0)]
        q = [(x, y, z+h) for x, y, z in p]
        for i in range(3):
            m.quad(p[i], p[i+1], q[i+1], q[i], tint)
        m.quad(q[0], q[1], q[2], q[3], tint)
        m.quad(p[3], p[2], p[1], p[0], tint)

    # Shaft. Dark glass is the ground; white piers, slabs and rooms sit in front.
    m.sides(BODY, -2, BODY, ROOF, pane)
    m.cap(BODY, ROOF, deck)

    def face(a, b, bays, first, seed, deep=.9, belt=None):
        w = m.wall(a, b)
        # belt: upper storeys where continuous slabs replace the piers in [s0, s1].
        def cut(s0, s1):
            return belt[0] if belt and s0 >= belt[1]-.01 and s1 <= belt[2]+.01 else 0
        levels = [k for k in range(1, 40) if ROOF-k*F >= first-.01]
        foot = first-.6 if first > 12 else -2
        for i, (kind, s0, s1) in enumerate(bays):
            mid, wide = (s0+s1)/2, s1-s0
            if kind == 'p':
                top = ROOF-cut(s0, s1)*F
                slab(w, mid, foot, wide, .42, top-foot, white)
                if m.detail:
                    for k in levels:
                        if ROOF-k*F < top-1:
                            w.panel(mid, ROOF-k*F-.04, wide, .08, joint, .45)
                continue
            if kind == 'g':
                w.panel(mid, foot, wide, ROOF-foot, navy, .05)
            n = max(1, round(wide/2.6))
            for k in levels:
                z = ROOF-k*F
                if kind == 'b':
                    if m.detail or k % 2:
                        slab(w, mid, z-.2, wide, deep, .32 if m.detail else .7, white)
                    if m.detail:
                        w.panel(mid, z+.12, wide, .95, guard, deep-.06)
                elif m.detail:
                    if kind == 'w':
                        w.panel(mid, z-.25, wide, .8, spandrel, .06)
                    else:
                        w.panel(mid, z-.05, wide, .12, grey, .1)
                for j in range(n):
                    if chance(seed, i, k, j) < .17:
                        w.panel(s0+(j+.5)*wide/n, z+.65, wide/n*.82, 1.95, room, .12)
            if m.detail:
                for j in range(1, n+1 if kind != 'g' else 2*n):
                    s = s0+(j-.5)*wide/n if kind != 'g' else s0+j*wide/(2*n)
                    w.panel(s, foot, .13, ROOF-foot, cap if kind == 'w' else grey, .15)
        if belt:
            for k in range(1, belt[0]+1):
                if m.detail or k % 2:
                    slab(w, (belt[1]+belt[2])/2, ROOF-k*F-.2, belt[2]-belt[1], deep+.35,
                         .42 if m.detail else .8, white)
        return w

    s, e, bend, n, c = BODY
    # Eleven upper storeys wrap the Harrison and First Street corner in slabs.
    face(s, e, SOUTH, 25, 1, 1.25, (11, 13.2, 25.9))
    face(e, bend, EAST, 11.4, 2, .75, (11, 0, 8.2))
    splay = face(bend, n, [('g', 0, 11.264)], 19.6, 3)
    face(n, c, NORTH, 19.6, 4, .75)
    face(c, s, WEST, 17.5, 5)
    # White corner pier at the north-west stops well below the roof.
    west = m.wall(c, s)
    slab(west, 1.5, 0, 3, .42, 80, white)
    splay.box(.7, 10, .22, .2, 116, white, .1)

    # Sloping white rim. High at the south, falling north on both sides.
    screen([(-16.32, 15.8, RIM), (-16.32, -9, 124.2)], ROOF-.4, white)
    screen([(-16.32, -9, 129.0), (-16.32, -21.92, RIM), (10.42, -21.92, RIM), (10.42, .4, 124.1)],
           ROOF-.4, white, .7)
    screen([(-7.3, 15.8, RIM), (-16.32, 15.8, RIM)], ROOF-.4, white)
    # Glass corner and the grey screen that falls away from it.
    screen([(10.05, -8.5, 124.9), (10.05, 4.2, 128.4)], ROOF, grey, .4)
    screen([(10.05, 4.2, 128.4), (11.25, 15.46, PEAK), (2.7, 15.46, PEAK)], ROOF, navy, .4, grey)
    screen([(2.7, 15.46, PEAK), (-7.2, 15.46, PEAK), (-7.2, 2, 128.0)], ROOF, grey, .4)
    # White wedge over the core, highest at its north wall.
    screen([(-15.75, 1.9, PEAK), (-15.75, -18.3, 126.9), (-4.3, -18.3, 126.9), (-4.3, 1.9, PEAK),
            (-15.75, 1.9, PEAK)], ROOF, white, .4)
    m.box(-10, -3.25, ROOF, 11, 9.6, 6.6, pale, bottom=False)
    m.box(-9, -13.2, ROOF, 9, 9.3, 4.6, pale, bottom=False)

    # Plant between the screens.
    for x, y, a, b, h, t in ((1.2, -4.2, 10.4, 7.7, 3.8, pale), (1.2, 4.5, 10, 3.3, 5.2, plant),
                             (1.7, 9.1, 7.2, 2.9, 7.2, plant), (-11, 9.9, 2.6, 3.6, 2.3, plant),
                             (-10, 6.2, 4, 1.7, 1.8, plant), (3.3, -14, 1.5, 3, 2, plant)):
        m.box(x, y, ROOF, a, b, h, t, bottom=False)
    for x, y in ((-12.6, -2), (-9.9, -1.8), (-10, -6), (-7, -1.2)):
        m.box(x, y, ROOF+6.6, 1.4, 1.8, 1.8, plant, bottom=False)
    if m.detail:
        for x in (-.2, 1.7, 3.6):
            m.column(x, 9.1, ROOF+7.2, .75, .25, dark, 10)
        for x, y in ((-2, -3), (1, -5.5), (4, -2.6)):
            m.box(x, y, ROOF+3.8, 1.3, 1, .7, plant, bottom=False)
        for x in (-11.6, -8.6, -6):
            m.box(x, -12.8, ROOF+4.6, 1.2, 1.8, .7, plant, bottom=False)
    # Window-washing davits, folded over the Harrison and First Street edges.
    for x, y, u, v in ((-10.6, -20.6, 0, -1), (-5.4, -20.6, 0, -1), (0, -20.6, 0, -1),
                       (5.4, -20.6, 0, -1), (9, -17.5, 1, 0), (9, -11, 1, 0)):
        m.beam((x, y, ROOF), (x, y, 127.6), .13, white, 3)
        m.beam((x, y, 127.6), (x+2.6*u, y+2.6*v, 128.9), .1, white, 3)

    # Harrison Street base: garage storey, recessed pool floor, then curtain wall.
    m.box(-1.3, -21.6, -2, 30.4, 3.4, 8.7, white, top=pale, bottom=False)
    m.box(-1.3, -20.8, 6.7, 29.6, 1.6, 2.6, dark, bottom=False)
    m.box(-1.5, -21.4, 9.2, 29.6, 2.2, 15.8, pane, top=pale)
    h = m.wall((-16.5, -23.3), (13.9, -23.3))
    h.panel(14, -.2, 7.2, 4.4, dark, .06)          # garage mouth
    h.panel(4.4, .2, 3.4, 3.6, joint, .06)         # loading door
    h.panel(22.4, .8, 6.8, 2.5, pane, .06)
    h.panel(16.2, 4.35, 22.5, .95, joint, .05)
    h.panel(14, 4.5, 3.6, .65, dark, .1)           # blank sign panel
    for x in (3.4, 11.2, 19.4, 26.6):
        slab(m.wall((-16.1, -21.6), (13.5, -21.6)), x, 6.7, 1.1, .55, 2.6, white)
    g = m.wall((-16.3, -22.5), (13.3, -22.5))
    for z in (9.2, 24.7):
        g.panel(g.length/2, z, g.length, .35, white, .08)
    # Projecting white frame around three storeys of bays.
    for z in (12.6, 21.4):
        slab(g, 17.6, z, 25, 1.2, .6, white)
    slab(g, 5.2, 13.2, .4, 1.1, 8.2, white)
    for x in (7.6, 14, 20.4, 26.8):
        slab(g, x, 13.2, 2.7, .75, 8.2, navy)
    for i in range(1, 6):
        z = 9.4+3.05*i
        if m.detail:
            g.panel(g.length/2, z-.3, g.length, .75, spandrel, .05)
            for x in (7.6, 14, 20.4, 26.8):
                if 13 < z < 21:
                    g.panel(x, z-.1, 2.7, .12, grey, .8)
        for j in range(8):
            if chance(9, i, j) < .2 and z < 22:
                x = 1.6+j*3.2
                bay = any(abs(x-q) < 2.4 for q in (7.6, 14, 20.4, 26.8))
                g.panel(min((7.6, 14, 20.4, 26.8), key=lambda q: abs(x-q)) if bay and 13 < z < 21
                        else x, z+.55, 1.9, 1.85, room, .82 if 13 < z < 21 else .12)
    if m.detail:
        for i in range(1, 20):
            g.panel(i*g.length/20, 9.4, .1, 15.4, grey, .1)

    # First Street side: low white wing between two pylons with planted panels.
    m.box(12, -18.6, -2, 3.8, 7.6, 28.1, white, top=cap, bottom=False)
    m.box(12, -5.4, -2, 3.8, 18.8, 11.7, white, top=deck, bottom=False)
    screen([(13.9, -14.8, 10.8), (13.9, 4, 10.8)], 9.7, white, .3)
    m.box(12, 10.5, -2, 3.8, 13, 21.6, white, top=cap, bottom=False)
    r = m.wall((13.9, -22.4), (13.9, 17))
    for x, z, high in ((3.9, 2.6, 22.6), (33.4, 2.6, 15.6)):
        r.panel(x, z-.15, 3.7, high+.3, plant, .04)
        r.panel(x, z, 3.4, high, green, .08)
        if m.detail:
            for i in range(int(high/2)):
                r.panel(x+(-.85, .85, 0)[i % 3], z+.4+i*2, 1.5, 1.6,
                        leaf(('6f7f55', '7b5a45', '8b8a5e')[i % 3]), .12)
    r.panel(29.4, 11.5, .9, 7.4, pane, .05)

    # Lansing Street wing, with the higher strip against the tower.
    m.box(-1.3, 16.2, -2, 30.4, 1.8, 21.6, white, top=pale, bottom=False)
    m.box(-1.3, 20.2, -2, 30.4, 6.2, 14.8, white, top=deck, bottom=False)
    screen([(13.9, 17.1, 13.8), (13.9, 23.3, 13.8), (-16.5, 23.3, 13.8), (-16.5, 17.1, 13.8)],
           12.8, white, .35)
    q = m.wall((13.9, 23.3), (-16.5, 23.3))
    for i in range(7):
        x = 2.6+i*4.2
        for z, high in ((.5, 3.1), (4.7, 3.1), (8.6, 3.1)):
            q.panel(x, z, 3.1, high, dark if i == 3 and z < 1 else navy, .05)
            if chance(12, i, int(z)) < .25 or (z < 1 and i in (2, 4)):
                q.panel(x-.75, z+.2, 1.4, high-.5, room, .1)
            if m.detail:
                q.panel(x, z, .12, high, grey, .14)
                q.panel(x, z-.12, 3.3, .12, cap, .1)
    slab(q, 15.2, 3.9, 5, 1, .3, white)
    p = m.wall((13.9, 17.1), (-16.5, 17.1))
    for i in range(7):
        p.panel(2.6+i*4.2, 14.5, 2.8, 3.9, navy, .05)

    # Blank party-wall side below the neighbour's roof.
    m.box(-16.2, -2.5, -2, .7, 36, 19.5, white, bottom=False)
