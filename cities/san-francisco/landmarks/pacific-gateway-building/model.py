"""Pacific Gateway Building, 201 Mission Street. Original geometry in metres.

+X runs southeast along Beale and Main, +Y faces northeast to Main Street.
The tower plan repeats after a half turn, so opposite faces share their sizes.
"""
from math import hypot
from art import edges, glass, leaf, metal, window

OUTLINE = [(-30.8, -33.8), (-16.6, -33.9), (-6.5, -24.6), (15, -24.6), (24.5, -10.6),
           (41.3, -10.6), (47.6, -3.3), (59.5, -3.4), (69.4, 8.1), (69.4, 18.6),
           (50, 19.4), (-30.8, 19.4)]
PLACE = dict(name='Pacific Gateway Building', at=[-122.3949953, 37.791232], angle=-45,
             group='building', order=84, view=[6, -2, 58, 17.75, 55, 318], detail=54,
             replace=[OUTLINE])

STONE, PIER, SPANDREL = 'e6e1d3', 'f1ece0', 'dcd7ca'
DECK, PODIUM, CONCRETE = 'b3b0a7', 'dbd7cb', 'c9c5ba'
DARK, RIBBON, LIT = glass('2b3843'), glass('2f3d46'), window('ffd49a')
STEEL = metal('8e979b')
FLOOR, TOP = 3.83, 127.0          # storey height and top slab

# West half of the plan. turn() supplies the matching east half.
ROOF = [(-24.3, .67), (-24.3, -19.6), (1, -19.6), (13, -13.8),
        (24.3, -.67), (24.3, 19.6), (-1, 19.6), (-13, 13.8)]
SHOULDER = [(1, -19.6), (8, -19.6), (13, -13.8)]
END = [(-30.3, -6.3), (-24.3, -19.6), (-24.3, .67)]
WING = [(-30.3, -6.3), (-30.3, -19.6), (-24.3, -19.6)]
PENTHOUSE = [(-17.8, -12), (-13.9, -12), (16.5, 2.7), (16.2, 11.3), (11, 11.3), (-17.8, -3)]
# Podium decks, upper then lower. Each has a planted edge behind a deep parapet.
UPPER = [(-25.6, -24.6), (15, -24.6), (25.6, -10), (39, 5), (39, 12.4), (42, 13.6),
         (42, 19.3), (-10, 19.3), (-14.5, 12.8), (-25.6, 12.8)]
LOWER = [(-30.8, -33.8), (-16.6, -33.9), (-6.5, -24.8), (15.2, -24.8), (24.5, -10.6),
         (41.3, -10.6), (47.6, -3.3), (53, -3.3), (53, 19.35), (-30.8, 19.35)]

# start, end, base, top: the exposed part of each tower face.
FACES = [((-24.3, -19.6), (1, -19.6), 19, 128.6), ((1, -19.6), (8, -19.6), 19, 113.6),
         ((8, -19.6), (13, -13.8), 19, 113.6), ((1, -19.6), (13, -13.8), 113, 128.6),
         ((13, -13.8), (24.3, -.67), 19, 128.6), ((24.3, -.67), (30.3, 6.3), 19, 122.4),
         ((30.3, 6.3), (24.3, 19.6), 43, 122.4), ((24.3, -.67), (24.3, 19.6), 122, 128.6),
         ((30.3, 6.3), (30.3, 19.6), 19, 43.8), ((30.3, 19.6), (24.3, 19.6), 1, 43.8)]


def turn(ring):
    return [(-x, -y) for x, y in ring]


def inset(ring, d):
    """Move every edge of a counterclockwise ring inward by d."""
    out = []
    for i, p in enumerate(ring):
        a, b = ring[i-1], ring[(i+1) % len(ring)]
        l1, l2 = hypot(p[0]-a[0], p[1]-a[1]), hypot(b[0]-p[0], b[1]-p[1])
        u, v = ((p[0]-a[0])/l1, (p[1]-a[1])/l1), ((b[0]-p[0])/l2, (b[1]-p[1])/l2)
        k = d/(1+u[0]*v[0]+u[1]*v[1])
        out.append((p[0]-k*(u[1]+v[1]), p[1]+k*(u[0]+v[0])))
    return out


def block(m, ring, z, top, drop, wall, width=.5, soffit=False):
    """Solid tier with a flat deck set below a real parapet."""
    inner = inset(ring, width)
    m.sides(ring, z, ring, top, wall)
    m.cap(ring, top, PIER, [inner])
    m.sides(inner[::-1], top-drop, inner[::-1], top, wall)
    m.cap(inner, top-drop, DECK)
    if soffit:
        m.cap(ring[::-1], z, CONCRETE)


def occupied(face, floor, bay):
    """The same scattered rooms at both levels of detail."""
    n = (face*7919+(bay//2)*104729+floor*1299709) ^ (floor*31+face*17)
    n = (n*1103515245+12345) >> 7
    return n % 100 < 13 and (n >> 9)+bay & 1 == 0


def tower_face(m, index, a, b, base, top):
    w = m.wall(a, b)
    n = max(1, round(w.length/2.42))
    pitch = w.length/n
    bay = pitch*.52
    floors = [k for k in range(33) if TOP-FLOOR*(k+1)+.75 > base and TOP-FLOOR*k-.5 < top]
    zs = [TOP-FLOOR*(k+1)+.85 for k in floors]
    if m.detail:
        for i in range(n):
            for k, z in zip(floors, zs):
                w.panel(pitch*(i+.5), z, bay, 2.15,
                        LIT if occupied(index, k, i) else DARK, .04)
        # Projecting precast piers make the notched roofline.
        for i in range(n+1):
            s = pitch*i
            half = pitch*.24
            lo, hi = max(0, s-half), min(w.length, s+half)
            crown = top+.35
            p, q = w.xy(lo, .38), w.xy(hi, .38)
            c, d = w.xy(hi, -.1), w.xy(lo, -.1)
            m.quad((*p, base), (*q, base), (*q, crown), (*p, crown), PIER)
            m.quad((*q, base), (*c, base), (*c, crown), (*q, crown), PIER)
            m.quad((*d, base), (*p, base), (*p, crown), (*d, crown), PIER)
            m.quad((*p, crown), (*q, crown), (*c, crown), (*d, crown), PIER)
    else:
        # One dark strip per bay, crossed by a pale band at every storey.
        low, high = zs[-1], zs[0]+2.15
        for i in range(n):
            w.panel(pitch*(i+.5), low, bay, high-low, DARK, .12)
            for k, z in zip(floors, zs):
                if occupied(index, k, i):
                    w.panel(pitch*(i+.5), z, bay, 2.15, LIT, .3)
        for z in zs[:-1]:
            w.panel(w.length/2, z-(FLOOR-2.15), w.length, FLOOR-2.15, SPANDREL, .24)


def ribbon(m, ring, z, h, skip, seed):
    """Recessed-looking podium glazing between the deep concrete bands."""
    for j, (a, b) in enumerate(edges(ring)):
        if j in skip:
            continue
        w = m.wall(a, b)
        if w.length < 5:
            continue
        span = w.length-2.4
        w.panel(w.length/2, z, span, h, RIBBON, .1)
        n = max(2, round(span/3.2))
        for i in range(n):
            s = 1.2+span*(i+.5)/n
            if (i*5+j*3+seed) % 7 == 0:
                w.panel(s, z+.25, span/n*.8, h-.5, LIT, .2)
            if m.detail and i:
                w.panel(s-span/n/2, z, .16, h, STEEL, .26)


def build(m):
    # Tower: a tall core, two pairs of corner tiers and low end wings.
    block(m, ROOF, -3, 128.6, 1.2, STONE)
    for flip in (False, True):
        side = turn if flip else (lambda ring: ring)
        block(m, side(SHOULDER), -3, 113.6, .8, STONE, .35)
        block(m, side(END), 0, 122.4, .9, STONE, .35)
        block(m, side(WING), -3, 43.8, .8, STONE, .35)
        for i, (a, b, lo, hi) in enumerate(FACES):
            a, b = side([a, b])
            if flip:                       # Main and Mission sides meet lower decks
                lo = {19: 13.5 if i in (4, 5, 8) else 1, 1: 13.5}.get(lo, lo)
            tower_face(m, i+10*flip, a, b, lo, hi)

    # Terraced podium, larger toward Howard Street.
    block(m, OUTLINE, -3, 8.2, 1, PODIUM)
    block(m, LOWER, 7, 14.6, 1.2, PODIUM, .6, True)
    block(m, UPPER, 13, 20.7, 1.5, PODIUM, .6, True)
    ribbon(m, OUTLINE, 1.2, 3.9, (), 1)
    ribbon(m, LOWER, 9.1, 2.7, (7,), 3)
    ribbon(m, UPPER, 15.3, 2.4, (), 5)

    # Rooftop: angled plant room, open louvred cooling bay, lift overrun, crane.
    m.prism(PENTHOUSE, 127.4, 135.2, 'c8c5bb', cap='dddbd2')
    m.box(13.2, 1.4, 135.2, 5.2, 5.6, 4.1, 'd5d2c8', .45, 'c3c0b7', False)
    m.box(-13.5, -6.6, 135.2, 7, 5.6, .35, metal('4b5559'), .45, None, False)
    m.box(-1, -12.2, 127.4, 3, 2.4, 2.8, STEEL, .45, None, False)
    m.beam((-1, -12.2, 130.2), (-1, -12.2, 134.4), .28, STEEL, 4)
    m.beam((-8, -13.6, 133.4), (5, -11, 134.6), .24, STEEL, 4)
    if m.detail:
        for i in range(-1, 2):
            c, s = .9004, .4350
            x, y = -13.5+i*2.2*c, -6.6+i*2.2*s
            m.column(x, y, 135.55, .85, .35, metal('6d777b'), 10)
        m.box(-3, -2.2, 135.2, 3.4, 1.5, .5, STEEL, .45, None, False)
        # Planting behind the podium parapets.
        for x, y, z, w, d in ((-28.2, 2, 13.4, 1.6, 17), (-23, -29.6, 13.4, 9, 1.5),
                              (-18, -23, 19.2, 11, 1.2), (3, -23, 19.2, 13, 1.2),
                              (-22.6, 11, 19.2, 4, 1.4), (49.5, 6, 13.4, 1.8, 15),
                              (36, 17, 19.2, 7, 1.5), (62, 14, 7.2, 1.6, 6)):
            m.box(x, y, z, w, d, 1.9, leaf('64785a'), bottom=False)
