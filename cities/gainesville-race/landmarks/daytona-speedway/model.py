"""Daytona International Speedway · frontstretch grandstand and pit buildings.

The stand is laid out along the lidar midline: `s` runs in metres from the
northeast end to the southwest end, `o` runs outward from the track.
"""
from bisect import bisect_right
from math import atan2, cos, hypot, sin
from art import (curtain, display, glass, lit, metal, pavement, seats,
                 standing_seam, turf, window)

PLACE = dict(name='Daytona International Speedway', at=[-81.07198162, 29.18754133],
             angle=0, group='stadium', order=1, detail=300, replace=[],
             view=[-45, 20, 12, 15.87, 52, -48], anchor=[-105, 50, 58])

# s, x, y, outward angle, fence offset, fence grade, then offset and height of the
# lower tier front, lower break (below, above), upper break (below, above), ridge.
BAYS = [
    (13, 311.8, 360.6, 2.0939, -39.4, 0.8, -30.3, 2.1, -2.5, 14.0, 18.4, 17.3, 31.0, 34.4, 36.0, 46.0),
    (38, 290.3, 348.0, 2.1076, -39.8, 0.8, -30.3, 2.2, -2.5, 14.2, 18.7, 17.2, 31.2, 34.4, 35.7, 46.0),
    (60, 271.4, 336.6, 2.1154, -40.0, 0.8, -30.4, 2.3, -2.6, 15.0, 19.5, 17.2, 31.3, 34.4, 35.5, 46.0),
    (82, 252.6, 325.2, 2.1209, -40.2, 0.8, -30.4, 2.3, -2.6, 14.9, 19.4, 17.2, 31.1, 34.4, 35.1, 46.0),
    (104, 233.9, 313.6, 2.1250, -40.2, 0.8, -30.5, 2.3, -2.6, 15.3, 19.7, 17.1, 31.3, 34.4, 34.7, 46.0),
    (126, 215.2, 302.0, 2.1287, -40.4, 0.7, -30.5, 1.9, -2.6, 15.0, 19.5, 17.1, 31.5, 34.4, 34.6, 46.0),
    (148, 196.6, 290.4, 2.1326, -40.2, 0.7, -30.6, 1.9, -2.7, 14.8, 19.3, 17.0, 31.3, 34.4, 34.6, 46.0),
    (170, 178.0, 278.6, 2.1371, -40.4, 0.8, -30.6, 2.2, -2.7, 15.1, 19.6, 17.0, 31.2, 34.4, 34.6, 46.0),
    (192, 159.5, 266.7, 2.1429, -40.2, 0.9, -30.6, 2.3, -2.7, 14.9, 19.4, 16.9, 31.0, 34.4, 34.6, 46.0),
    (214, 141.0, 254.8, 2.1503, -40.0, 0.7, -30.7, 2.2, -2.7, 14.5, 19.1, 16.9, 30.8, 34.4, 34.6, 46.0),
    (236, 122.6, 242.6, 2.1594, -39.4, 0.7, -30.7, 2.0, -2.8, 14.8, 19.4, 16.8, 30.9, 34.4, 35.0, 46.0),
    (257, 105.2, 230.9, 2.1701, -38.8, 0.8, -30.8, 2.1, -2.8, 15.1, 19.7, 16.8, 31.0, 34.4, 35.3, 46.0),
    (279, 87.2, 218.4, 2.1834, -37.8, 0.9, -30.8, 2.2, -3.3, 15.2, 19.8, 16.0, 31.0, 34.4, 34.8, 46.0),
    (301, 69.2, 205.6, 2.1991, -37.0, 1.0, -30.2, 2.3, -3.9, 15.2, 19.9, 15.0, 31.3, 34.4, 34.4, 46.0),
    (323, 51.6, 192.5, 2.2170, -36.0, 1.2, -29.6, 2.6, -4.4, 14.8, 19.5, 13.7, 31.0, 34.4, 33.8, 46.0),
    (345, 34.1, 179.1, 2.2371, -35.2, 1.4, -29.0, 2.9, -5.0, 14.9, 19.7, 12.9, 31.3, 34.4, 32.9, 46.0),
    (367, 17.0, 165.3, 2.2595, -34.4, 1.6, -28.4, 3.3, -5.9, 14.9, 19.8, 12.5, 31.2, 34.4, 31.7, 46.0),
    (389, 0.2, 151.1, 2.2840, -33.8, 1.8, -27.8, 3.6, -6.8, 14.8, 19.8, 12.2, 30.8, 34.4, 31.2, 46.0),
    (411, -16.3, 136.5, 2.3104, -33.2, 2.0, -27.2, 3.9, -7.7, 14.7, 19.8, 11.0, 30.6, 34.4, 30.8, 46.0),
    (433, -32.3, 121.4, 2.3386, -32.8, 2.1, -27.0, 4.0, -8.2, 14.6, 19.8, 10.8, 30.9, 34.4, 30.6, 46.0),
    (454, -47.2, 106.6, 2.3671, -32.4, 2.1, -27.0, 4.0, -11.5, 13.1, 17.5, 10.6, 31.4, 34.4, 30.5, 46.0),
    (476, -62.4, 90.7, 2.3982, -32.0, 2.2, -27.0, 4.0, -16.0, 11.6, 14.7, 11.7, 28.4, 34.4, 30.3, 46.0),
    (498, -77.0, 74.2, 2.4306, -31.8, 2.2, -27.0, 3.9, -16.0, 11.5, 14.6, 11.7, 28.9, 34.4, 30.1, 46.0),
    (520, -91.1, 57.3, 2.4638, -31.8, 2.3, -27.0, 4.1, -16.0, 11.6, 14.7, 11.7, 30.4, 34.4, 29.9, 46.0),
    (542, -104.6, 40.0, 2.4977, -32.0, 2.2, -27.0, 4.0, -16.0, 11.6, 14.7, 11.7, 31.1, 34.4, 29.8, 46.0),
    (564, -117.5, 22.2, 2.5319, -32.2, 2.1, -27.0, 4.0, -16.0, 11.6, 14.7, 11.7, 30.3, 34.4, 29.6, 46.0),
    (586, -129.8, 3.9, 2.5662, -32.6, 2.1, -27.0, 4.0, -16.0, 11.6, 14.7, 11.7, 30.2, 34.4, 29.4, 46.0),
    (608, -141.4, -14.8, 2.6001, -32.8, 2.2, -27.0, 4.2, -16.0, 11.6, 14.7, 11.7, 29.3, 34.4, 29.2, 46.0),
    (630, -152.4, -33.8, 2.6335, -33.2, 2.2, -27.0, 4.3, -12.5, 13.2, 16.8, 10.9, 30.4, 34.4, 29.0, 46.0),
    (652, -162.8, -53.2, 2.6658, -33.6, 2.1, -27.3, 4.3, -8.8, 15.1, 19.9, 10.2, 31.3, 34.4, 29.2, 46.0),
    (673, -172.2, -72.0, 2.6955, -34.2, 2.1, -27.7, 4.2, -8.7, 14.8, 19.7, 10.1, 30.9, 34.4, 29.3, 46.0),
    (695, -181.4, -92.0, 2.7249, -35.0, 1.9, -28.2, 4.0, -8.6, 14.6, 19.7, 10.0, 30.9, 34.4, 29.5, 46.0),
    (717, -190.0, -112.2, 2.7525, -36.0, 1.7, -28.7, 3.8, -7.2, 14.6, 19.7, 11.3, 31.1, 34.4, 30.8, 46.0),
    (739, -198.1, -132.7, 2.7778, -37.0, 1.6, -29.1, 3.5, -5.8, 14.7, 19.8, 12.5, 31.3, 34.4, 32.5, 46.0),
    (761, -205.6, -153.3, 2.8007, -37.8, 1.3, -29.6, 3.0, -4.4, 14.7, 19.7, 14.5, 31.5, 34.4, 33.8, 46.0),
    (783, -212.8, -174.1, 2.8209, -38.6, 1.0, -29.9, 2.6, -3.0, 14.8, 19.5, 16.4, 31.7, 34.4, 35.0, 46.0),
    (805, -219.5, -195.1, 2.8384, -39.2, 0.9, -30.2, 2.3, -3.0, 14.9, 19.5, 16.7, 31.8, 34.4, 35.2, 46.0),
    (827, -225.9, -216.1, 2.8531, -39.6, 0.8, -30.5, 2.2, -2.9, 14.5, 19.1, 17.0, 31.2, 34.4, 35.5, 46.0),
    (849, -232.1, -237.3, 2.8649, -40.0, 0.8, -30.8, 2.2, -2.9, 14.3, 18.9, 17.0, 31.1, 34.4, 35.2, 46.0),
    (871, -238.0, -258.4, 2.8742, -40.4, 0.8, -31.1, 2.2, -2.9, 14.6, 19.2, 17.1, 31.1, 34.4, 35.0, 46.0),
    (892, -243.5, -278.7, 2.8808, -40.8, 0.7, -31.4, 2.1, -2.8, 14.6, 19.2, 17.1, 31.1, 34.4, 34.7, 46.0),
    (914, -249.1, -300.0, 2.8858, -41.2, 0.8, -31.4, 2.3, -2.8, 14.7, 19.3, 17.1, 31.2, 34.4, 34.6, 46.0),
    (936, -254.6, -321.3, 2.8894, -41.6, 0.7, -31.2, 2.2, -2.7, 14.9, 19.6, 17.2, 31.3, 34.4, 34.6, 46.0),
    (958, -260.1, -342.6, 2.8922, -41.6, 0.8, -31.0, 2.2, -2.7, 14.8, 19.5, 17.2, 31.3, 34.4, 34.6, 46.0),
    (980, -265.5, -363.9, 2.8952, -41.6, 0.8, -30.8, 2.2, -2.7, 14.9, 19.6, 17.2, 31.3, 34.4, 34.6, 46.0),
    (1002, -270.8, -385.3, 2.8996, -41.2, 0.7, -30.6, 2.2, -2.6, 15.1, 19.8, 17.3, 31.4, 34.4, 34.6, 46.0),
    (1024, -276.0, -406.6, 2.9070, -40.6, 0.8, -30.5, 2.2, -2.6, 14.8, 19.6, 17.3, 31.2, 34.4, 35.6, 46.0),
    (1046, -281.0, -428.1, 2.9192, -40.0, 0.8, -30.3, 2.2, -2.6, 14.4, 19.2, 17.3, 31.2, 34.4, 36.2, 46.0),
    (1078, -287.6, -459.4, 2.9516, -39.6, 0.7, -30.0, 2.1, -2.5, 14.3, 19.1, 17.4, 31.2, 34.4, 37.0, 46.0),
]
# Lidar positions of the floodlight heads (wide returns) and slim poles between.
HEADS = [16, 38, 60, 82, 104, 125, 148, 169, 191, 213, 235, 260, 282, 304, 325, 343, 363,
         384, 404, 426, 446, 646, 668, 690, 710, 731, 752, 771, 792, 813, 836, 858, 880,
         901, 922, 945, 967, 988, 1011, 1032, 1054, 1074]
POLES = [28, 49, 71, 93, 114, 137, 158, 180, 202, 223, 247, 272, 294, 314, 334, 353, 374,
         394, 416, 436, 456, 639, 657, 678, 699, 721, 741, 762, 782, 803, 826, 847, 870,
         890, 912, 934, 956, 978, 1000, 1021, 1043, 1064]
KEYS = [b[0] for b in BAYS]

WHITE, SILVER, BRONZE = metal('e6e8ea'), metal('b9bec3'), metal('a59a88')
STEEL, DARK, DECK = metal('8d949b'), '343a42', 'b9b8b2'
UNDER, CONCRETE = metal('8f959b'), 'c6c4bc'
SEATS = ['a9a9b9', '9fa3ba', 'b1afba', '99a1bd', 'a6a6b2']
ACCENT = ['b08c98', 'b5ac93', '96a9a0', '8b9cc4']


def row(s):
    """Interpolated bay values at a distance along the stand."""
    i = max(0, min(len(BAYS)-2, bisect_right(KEYS, s)-1))
    a, b = BAYS[i], BAYS[i+1]
    t = (s-a[0])/(b[0]-a[0])
    return [p+t*(q-p) for p, q in zip(a, b)]


def at(s, o):
    r = row(s)
    return r[1]+o*cos(r[3]), r[2]+o*sin(r[3])


def cuts(a, b, step=1):
    return [a]+[k for k in KEYS[::step] if a+4 < k < b-4]+[b]


def strip(m, stops, inner, outer, tint):
    """Quads between two (offset, height) lines, facing up or toward the track."""
    for i, (a, b) in enumerate(zip(stops, stops[1:])):
        (o1, z1), (o2, z2) = inner(a), outer(a)
        (o3, z3), (o4, z4) = inner(b), outer(b)
        m.quad((*at(b, o3), z3), (*at(a, o1), z1), (*at(a, o2), z2), (*at(b, o4), z4),
               tint(i) if callable(tint) else tint)


def wall(m, a, b, o, low, high, tint, step=1):
    """A curved wall facing away from the track."""
    strip(m, cuts(a, b, step), lambda s: (o, high), lambda s: (o, low), tint)


def plan(points):
    ring = [at(*p) for p in points]
    turn = sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(ring, ring[1:]+ring[:1]))
    return ring if turn > 0 else ring[::-1]


def block(m, a, b, near, far, low, high, tint, cap=None):
    """A curved block with its walls split at the structural bays."""
    stops = cuts(a, b)
    m.prism(plan([(s, near) for s in stops]+[(s, far) for s in stops[::-1]]), low, high, tint, cap)


def bowl(m):
    near = m.detail
    tiers = [((13, 1078), 6, 7, 8, 9, 5), ((13, 1078), 8, 10, 11, 12, 5),
             ((13, 465), 11, 13, 14, 15, 4), ((633, 1078), 11, 13, 14, 15, 4)]
    for n, ((a, b), io, iz, jo, jz, steps) in enumerate(tiers):
        ends = cuts(a, b, 1 if near else 2)
        if n == 0:
            ends = sorted({*ends, 121, 155})
        steps = steps if near else 1
        for k in range(steps):
            def line(s, t, lift=0):
                r = row(s)
                if n == 0 and 121 <= s <= 155:
                    t = max(t, .3)
                return (r[io]+t*(r[jo]-r[io]), r[iz]+(t+lift)*(r[jz]-r[iz]))
            def tint(i):
                h = (i*7+k*5+n*11+i*k*3) % 13
                return seats(ACCENT[(i+k) % 4] if near and h == 0 else SEATS[h % 5])
            t, u = k/steps, (k+1)/steps
            if near:
                rise = .55/steps
                strip(m, ends, lambda s: line(s, t), lambda s: line(s, t, rise), tint)
                strip(m, ends, lambda s: line(s, t, rise), lambda s: line(s, u), tint)
            else:
                strip(m, ends, lambda s: line(s, t), lambda s: line(s, u), tint)
        if near:
            # Stairs divide every bay into two seating sections.
            for p, q in zip(ends, ends[1:]):
                if q-p < 10:
                    continue
                for c in (p+.7, (p+q)/2):
                    r = row(c)
                    lift = .55*(r[jz]-r[iz])/steps+.12
                    t = .3 if n == 0 and 121 < c < 155 else 0
                    o, z = r[io]+t*(r[jo]-r[io]), r[iz]+t*(r[jz]-r[iz])
                    m.quad((*at(c+.6, o), z+lift), (*at(c-.6, o), z+lift),
                           (*at(c-.6, r[jo]), r[jz]+.12), (*at(c+.6, r[jo]), r[jz]+.12), 'cfd0d2')
    # Track-level opening through the lower tier.
    def sill(s, low):
        v = row(s)
        return v[6]+.3*(v[8]-v[6]), low if low is not None else v[7]+.3*(v[9]-v[7])
    strip(m, [121, 138, 155], lambda s: sill(s, 0), lambda s: sill(s, None), DARK)
    # The concourse mouths and fascias between tiers.
    for (a, b), io, low, high in [((13, 1078), 8, 9, 10), ((13, 465), 11, 12, 13), ((633, 1078), 11, 12, 13)]:
        e = cuts(a, b, 1 if near else 2)
        strip(m, e, lambda s: (row(s)[io]+.5, row(s)[low]-.2),
              lambda s: (row(s)[io]+.5, row(s)[high]-1), DARK)
        strip(m, e, lambda s: (row(s)[io]-.35, row(s)[high]-1.15),
              lambda s: (row(s)[io]-.35, row(s)[high]+.35), WHITE)
        strip(m, e, lambda s: (row(s)[io]-.35, row(s)[high]+.35),
              lambda s: (row(s)[io]+.25, row(s)[high]+.35), WHITE)
        if near:
            strip(m, e, lambda s: (row(s)[io]+.5, row(s)[high]-1.15),
                  lambda s: (row(s)[io]-.35, row(s)[high]-1.15), DARK)
    # Front parapet, and the exposed underside of the leaning upper deck.
    for a, b in ((13, 121), (155, 1078)):
        strip(m, cuts(a, b, 1 if near else 2), lambda s: (row(s)[6]-.25, row(s)[7]-3),
              lambda s: (row(s)[6]-.25, row(s)[7]+.7), CONCRETE)
    for a, b in ((13, 465), (633, 1078)):
        e = cuts(a, b, 1 if near else 2)
        strip(m, e, lambda s: (row(s)[14], row(s)[15]), lambda s: (row(s)[14]+.6, row(s)[15]), WHITE)
        strip(m, e, lambda s: (row(s)[14]+.6, row(s)[15]), lambda s: (row(s)[14]+.6, row(s)[15]-1.3), SILVER)
        strip(m, e, lambda s: (row(s)[14]+.6, row(s)[15]-1.3), lambda s: (row(s)[11]+1, row(s)[13]-3.2), UNDER)
        if near:
            for s in e[1:-1]:
                v = row(s)
                m.beam((*at(s, v[11]+5), 30.8), (*at(s, v[14]-.2), v[15]-2), .3, STEEL, 3)
    # Closed side profiles at both ends and beside the central tower.
    for s, face in ((13, 1), (465, -1), (633, 1), (1078, -1)):
        r = row(s)
        low = 0 if s in (13, 1078) else 26
        p = [(r[11], low), (r[14], 31 if low else 0), (r[14], r[15]), (r[11], r[13])]
        if not low:
            for q in ([(r[6], 0), (r[8], 0), (r[8], r[9]), (r[6], r[7])],
                      [(r[8], 0), (r[11], 0), (r[11], r[12]), (r[8], r[10])]):
                v = [(*at(s, o), z) for o, z in q]
                m.quad(*(v if face < 0 else v[::-1]), SILVER)
        v = [(*at(s, o), z) for o, z in p]
        m.quad(*(v if face < 0 else v[::-1]), SILVER)


def bar(m, a, b, o, top, seed, roof=None):
    """Concourse decks behind alternating solid and perforated bands."""
    near = m.detail
    e = cuts(a, b, 1 if near else 2)
    wall(m, a, b, o-2.4, 0, top-.3, DARK, 1 if near else 2)
    inner = 10
    strip(m, e, lambda s: (row(s)[14]-inner if roof is None else roof, top), lambda s: (o, top), DECK)
    levels = [z for z in (6.4, 14.4, 22.4, 30.6) if z < top-2]
    for k, z in enumerate(levels):
        high = min(z+4.4, top)
        def tint(i):
            h = ((i+k)//2*5+k*3+seed) % 7
            return WHITE if h in (0, 3, 5) else (BRONZE if h in (1, 4) else SILVER)
        strip(m, e, lambda s: (o, high), lambda s: (o, z), tint)
        if near:
            strip(m, e, lambda s: (o, z), lambda s: (o-2.4, z), DARK)
            strip(m, e, lambda s: (o-2.4, high), lambda s: (o, high), DECK)
            # Upright ribs give the bands their corrugated rhythm.
            for p, q in zip(e, e[1:]):
                n = max(1, round((q-p)/5.4))
                for j in range(n):
                    c = p+(j+.5)*(q-p)/n
                    m.quad((*at(c+.16, o+.1), z), (*at(c-.16, o+.1), z),
                           (*at(c-.16, o+.1), high), (*at(c+.16, o+.1), high), 'a4abb1')
        # A few concourse bays glow; the rest stay dark at night.
        bays = cuts(a, b)
        for i, (p, q) in enumerate(zip(bays, bays[1:])):
            if k and (i*3+k*5+seed) % 4 == 0:
                c = (p+q)/2
                strip(m, [c-2.6, c+2.6], lambda s: (o-2.3, z-.6), lambda s: (o-2.3, z-2.4), window('e8c48f'))
    for s in (a, b):
        m.quad(*[(*at(s, u), z) for u, z in (((o-12, 0), (o, 0), (o, top), (o-12, top)) if s == b
               else ((o, 0), (o-12, 0), (o-12, top), (o, top)))], SILVER)
    if near:
        for s in e[1:-1]:
            m.beam((*at(s, o-.5), 0), (*at(s, o-.5), 6.4), .38, STEEL, 4)


def decks(m):
    bar(m, 13, 70, 32.6, 31, 1)
    bar(m, 138, 196, 44, 35, 2)
    bar(m, 138, 196, 52, 24.6, 5, 43)
    bar(m, 196, 243, 32, 31, 3)
    bar(m, 243, 262, 52, 31.2, 0)
    bar(m, 262, 336, 53, 35.2, 4)
    bar(m, 397, 478, 41.5, 35, 1)
    bar(m, 620, 697, 39.5, 35, 6)
    bar(m, 760, 845, 52, 35.2, 2)
    bar(m, 845, 861, 52, 31.4, 5)
    bar(m, 861, 911, 32, 31, 0)
    bar(m, 911, 968, 44, 35, 3)
    bar(m, 911, 968, 52, 24.6, 1, 43)
    bar(m, 1034, 1078, 33.6, 31, 4)
    # Lower stair tower beyond the southwest end.
    block(m, 1078.4, 1089, 5, 38, 0, 20.3, SILVER, DECK)


GATES = [  # recess, tower block, tapering wing, colours
    ((98, 122), (122, 138, 50), [(69, 34), (98, 34), (77, 58.5), (70, 58.5)], '2447a0', 'e9bd3a', '2447a0'),
    ((346, 366), (336, 346, 51), [(366, 30), (397, 30), (395, 53.5), (389, 53.5)], 'c33a40', 'e6e8ea', 'e6e8ea'),
    ((717, 748), (748, 760, 48), [(697, 29), (727, 29), (706, 52), (698, 52)], '2d6fc4', '2d6fc4', 'e6e8ea'),
    ((984, 1006), (968, 984, 48), [(1004, 34), (1034, 34), (1033, 58.5), (1026, 58.5)], '3d8f9b', 'e6e8ea', 'e6e8ea'),
]


def entries(m):
    near = m.detail
    for (a, b), (c, d, far), wing, back, band, skin in GATES:
        r = row((a+b)/2)
        o = r[14]-4
        e = [a, (a+b)/2, b]
        # The deep recess frames broad stairs up to the first concourse.
        strip(m, e, lambda s: (o, 31), lambda s: (o, 22.5), metal(back))
        strip(m, e, lambda s: (o-1, 22.5), lambda s: (o-1, 5.5), DARK)
        strip(m, e, lambda s: (o+7, 19.4), lambda s: (o+7, 14.6), metal(band))
        strip(m, e, lambda s: (o-1, 19.4), lambda s: (o+7, 19.4), WHITE)
        strip(m, e, lambda s: (o+7, 14.6), lambda s: (o-1, 14.6), DARK)
        n = 6 if near else 1
        for k in range(n):
            u, v = o+20*k/n, o+20*(k+1)/n
            z, w = 6-5.7*k/n, 6-5.7*(k+1)/n
            if near:
                strip(m, [a, b], lambda s: (u, z), lambda s: (v, z), CONCRETE)
                strip(m, [a, b], lambda s: (v, z), lambda s: (v, w), 'a3a49f')
            else:
                strip(m, [a, b], lambda s: (u, z), lambda s: (v, w), CONCRETE)
        strip(m, [(a+b)/2-5, (a+b)/2+5], lambda s: (o-.9, 10), lambda s: (o-.9, 6.2), window('f0cf99'))
        block(m, c, d, o-2, far, 0, 37, WHITE, DECK)
        # A colour return and a glazed lift lobby on the block.
        mid = (c+d)/2
        strip(m, [mid-3.5, mid+3.5], lambda s: (far+.12, 19), lambda s: (far+.12, 2), metal(back))
        strip(m, [mid-3.5, mid+3.5], lambda s: (far+.12, 35.6), lambda s: (far+.12, 30), glass('4d6f84'))
        ring = plan(wing)
        m.prism(ring, 11.5, 36.8, metal(skin), DECK, bottom=near)
        mx, my = sum(p[0] for p in ring)/4, sum(p[1] for p in ring)/4
        base = [(mx+.72*(x-mx), my+.72*(y-my)) for x, y in ring]
        m.prism(base, 0, 9 if near else 11.5, WHITE, DECK)
        if near:
            for x, y in ring:
                m.beam((mx+.9*(x-mx), my+.9*(y-my), 0), (mx+.9*(x-mx), my+.9*(y-my), 11.6), .5, STEEL, 5)
            for w in m.walls(ring):
                if w.length > 15:
                    w.panel(w.length*.5, 15, w.length*.72, 6.5, metal(back))


def tower(m):
    """Suites and press levels rising through the middle of the stand."""
    near = m.detail
    # Low terraces on either side.
    for a, b in ((465, 478), (618, 633)):
        block(m, a, b, 11.7, 38, 10, 30.9, WHITE, DECK)
    front = 11.8
    stops = cuts(478, 618)
    back = [(618, 36), (606, 39), (575, 41), (548, 43), (529, 51.5), (510, 41), (478, 35)]
    ring = plan([(s, front) for s in stops]+back)
    m.prism(ring, 14, 45.4, WHITE, DECK)
    # Broad smoked glazing under a deep white eave.
    strip(m, stops, lambda s: (front-.18, 30.6), lambda s: (front-.18, 42),
          curtain('49606f'))
    strip(m, stops, lambda s: (front-2.2, 42), lambda s: (front-2.2, 47.8), WHITE)
    strip(m, stops, lambda s: (front-2.2, 47.8), lambda s: (front+.3, 47.8), WHITE)
    strip(m, stops, lambda s: (front-.18, 42), lambda s: (front-2.2, 42), SILVER)
    if near:
        for z in (34.4, 38.2):
            strip(m, stops, lambda s: (front-.34, z-.16), lambda s: (front-.34, z+.16), SILVER)
        for i in range(29):
            s = 480.5+i*4.9
            m.quad(*[(*at(s+q, front-.36), z) for q, z in ((.13, 30.6), (-.13, 30.6), (-.13, 42), (.13, 42))], SILVER)
    strip(m, stops, lambda s: (front+.3, 47.8), lambda s: (front+.3, 45.4), SILVER)
    # Penthouse and mechanical volumes. The tallest reaches 51 m in the lidar.
    block(m, 482, 500, 16, 22, 45.6, 47.6, WHITE, DECK)
    block(m, 510, 575, 27, 36, 45.6, 46.9, SILVER, DECK)
    block(m, 577, 602, 30, 40.5, 40, 51.2, WHITE, DECK)
    if near:
        for i in range(5):
            block(m, 514+i*12, 519+i*12, 18, 22, 45.6, 47.1, SILVER, UNDER)
    # Rear glass bay above the main gate.
    e = [480, 494, 508]
    strip(m, e, lambda s: (35.4+(s-478)*.19, 44.6), lambda s: (35.4+(s-478)*.19, 35.4), curtain('5b8197'))
    # Two floating coloured ribbons wrap the main gate's outer wing.
    wing = [(487, 41), (540, 41), (518, 72.5), (489, 72.5)]
    core = [(489, 41), (536, 41), (515, 69), (492, 69)]
    m.prism(plan(core), 0, 34.5, DARK, False)
    m.prism(plan(wing), 34.4, 36.2, WHITE, DECK)
    for low, high, paints in ((24.4, 34.4, ('3f9c58', 'e9c447')), (12.2, 20.6, ('cf4146', '4c96c4'))):
        ring = plan(wing)
        m.prism(ring, low, high, WHITE, DECK)
        for w in m.walls(ring):
            if w.length < 24 or max(hypot(*w.a), hypot(*w.b)) < 1:
                continue
            h = high-low-3
            w.panel(w.length*.3, low+1.5, w.length*.4, h, metal(paints[0]), .12)
            w.panel(w.length*.72, low+1.5, w.length*.4, h, metal(paints[1]), .12)
    # The main entrance stair spills toward the boulevard.
    n = 8 if near else 1
    for k in range(n):
        t, u = k/n, (k+1)/n
        a, b = 538+12*t, 604-24*t
        z, w = 11.5-10.5*t, 11.5-10.5*u
        o, p = 42+27*t, 42+27*u
        if near:
            strip(m, [a, b], lambda s: (o, z), lambda s: (p, z), CONCRETE)
            strip(m, [a, b], lambda s: (p, z), lambda s: (p, w), 'a3a49f')
        else:
            m.quad((*at(604, 42), z), (*at(538, 42), z), (*at(550, 69), w), (*at(580, 69), w), CONCRETE)
    for s, t in ((538, 550), (604, 580)):
        v = [(*at(s, 42), 0), (*at(t, 69), 0), (*at(t, 69), 1.5), (*at(s, 42), 12.5)]
        m.quad(*v, WHITE)
        m.quad(*v[::-1], WHITE)
    block(m, 604, 620, 30, 39, 0, 35, WHITE, DECK)
    strip(m, [548, 566, 584, 600], lambda s: (43.2, 23.4), lambda s: (43.2, 12.6), DARK)
    strip(m, [548, 566, 584, 600], lambda s: (43.6, 31), lambda s: (43.6, 24), metal('dfe3e6'))


def masts(m):
    near = m.detail
    for i, s in enumerate(HEADS):
        r = row(s)
        o, foot, top = r[14]-.9, r[15]-12, r[15]+7.4
        x, y = at(s, o+1.7)
        a = r[3]+1.5708
        m.beam((x, y, foot if not near else 28), (x, y, top-1.8), .24 if near else .34, STEEL, 4 if near else 3)
        m.box(x, y, top-2, 5.6, .5, 2, metal('646c74'), a, bottom=near)
        # Lamps face the racing surface.
        c, d = cos(r[3]), sin(r[3])
        lamp = lit('fff3d8')
        for j in ((-1, 0, 1) if near else (0,)):
            for z in ((top-1.8, top-.9) if near else (top-1.6,)):
                w, h = (.8, .65) if near else (2.5, 1.2)
                u = j*1.85
                q = [(x-.32*c-d*(u+k*w), y-.32*d+c*(u+k*w)) for k in (1, -1)]
                m.quad((*q[0], z), (*q[1], z), (*q[1], z+h), (*q[0], z+h), lamp)
        if i % 2 == 0:
            m.light(*at(s, r[4]-14), r[5]+1, 46, '8f8a7c')
    for s in POLES:
        r = row(s)
        x, y = at(s, r[14]+.8)
        m.beam((x, y, 28 if near else r[15]-2), (x, y, r[15]+7.4), .13 if near else .2, STEEL, 3)
        if near:
            m.box(x, y, r[15]+6.6, .9, .4, .5, metal('646c74'), r[3], bottom=False)


# Pit wall traced from low lidar returns; end points beyond it are estimated.
PIT = [(359, 284), (253, 217), (107, 125), (-40, -55), (-143, -221), (-168, -310), (-196, -500)]


def pit_reach(s, start):
    """Distance from an offset on the stand toward the pit wall."""
    x, y = at(s, start)
    a = row(s)[3]
    c, d = -cos(a), -sin(a)
    best = 999
    for (px, py), (qx, qy) in zip(PIT, PIT[1:]):
        u, v = qx-px, qy-py
        det = c*v-d*u
        if abs(det) < 1e-9:
            continue
        t = ((px-x)*v-(py-y)*u)/det
        k = ((px-x)*d-(py-y)*c)/det
        if t > 0 and -.001 <= k <= 1.001:
            best = min(best, t)
    return min(best, 150)


def track(m):
    near = m.detail
    e = KEYS if near else KEYS[::2]
    road, lane = pavement('70747a'), pavement('8b8e90')
    edge = {}
    for s in e:
        o = row(s)[4]-.8
        # Pit road merges with the racing surface toward both turns.
        edge[s] = o, min(pit_reach(s, o), 32+max(0, min(s-13, 1078-s))*.16)
    def line(s, k):
        o, d = edge[s]
        a = min(13+4, d-.2)                  # 40 ft racing surface and an apron
        b = d-18                             # pit road
        lawn = max(0, min(1, (s-235)/70, (800-s)/70))
        b = a+max(0, b-a)*lawn
        return (o-(0, 12.2, a, b, d)[k], .06)
    with m.drape():
        # Paved spectator apron between the seats and the outer wall.
        strip(m, e, lambda s: (row(s)[4]+.1, .1), lambda s: (row(s)[6]-.3, .1), pavement('b5b4ae'))
        strip(m, [111, 126, 148, 165], lambda s: (row(s)[6]-.2, .1), lambda s: (row(s)[6]+8.3, .1), pavement('b5b4ae'))
        for k, tint in ((0, road), (1, lane), (3, lane)):
            strip(m, e, lambda s: line(s, k+1), lambda s: line(s, k), tint)
        for i, (p, q) in enumerate(zip(e, e[1:])):
            if min(line(p, 2)[0]-line(p, 3)[0], line(q, 2)[0]-line(q, 3)[0]) >= 0 and \
               max(line(p, 2)[0]-line(p, 3)[0], line(q, 2)[0]-line(q, 3)[0]) > .5:
                strip(m, [p, q], lambda s: line(s, 3), lambda s: line(s, 2), turf('6f9c4c' if i % 2 else '78a553'))
        def stripe(k, width, tint, shift=0):
            strip(m, e, lambda s: (line(s, k)[0]-width+shift, .13), lambda s: (line(s, k)[0]+shift, .13), tint)
        stripe(1, .5, 'e9c34a')
        if near:
            stripe(0, .35, 'f2f2ee', -.6)
            stripe(3, .35, 'f2f2ee', -.3)
        # An unlettered chequered start and finish line.
        o = row(545)[4]-.8
        n, rows = (8, 2) if near else (1, 1)
        for j in range(rows):
            for k in range(n):
                p, q = 545+1.5*j, 545+1.5*(j+1) if near else 548
                u, v = o-12*k/n, o-12*(k+1)/n
                strip(m, [p, q], lambda s: (v, .17), lambda s: (u, .17), 'f5f5f1' if (j+k) % 2 == 0 else '24282d')
    # Outer wall and catch fence.
    strip(m, e, lambda s: (row(s)[4]-.4, row(s)[5]-.6), lambda s: (row(s)[4]-.4, row(s)[5]+1.2), 'eeeeea')
    strip(m, e, lambda s: (row(s)[4]-.4, row(s)[5]+1.2), lambda s: (row(s)[4], row(s)[5]+1.2), 'eeeeea')
    strip(m, e, lambda s: (row(s)[4], row(s)[5]+1.2), lambda s: (row(s)[4], row(s)[5]-.6), 'd8d8d3')
    posts = [p+(q-p)*t for p, q in zip(e, e[1:]) for t in ((0, .5) if near else (0,))]
    for s in posts:
        r = row(s)
        z = r[5]
        m.beam((*at(s, r[4]-.1), z+1), (*at(s, r[4]-.1), z+5.3), .11 if near else .16, STEEL, 3)
        if near:
            m.beam((*at(s, r[4]-.1), z+5.3), (*at(s, r[4]-1.5), z+6.7), .1, STEEL, 3)
    if near:
        for p, q in zip(e, e[1:]):
            for h, o in ((2.6, -.1), (4, -.1), (5.3, -.1), (6.7, -1.5)):
                m.wire((*at(p, row(p)[4]+o), row(p)[5]+h), (*at(q, row(q)[4]+o), row(q)[5]+h), .035, 'aab0b5')


def shed(m, x, y, length, width, angle, eave, ridge, tint='d3d1c9', doors=0, base=0):
    """A long low gable, with its ridge on the measured axis."""
    c, d = cos(angle), sin(angle)
    def p(u, v, z):
        return (x+u*c-v*d, y+u*d+v*c, z)
    a, b = length/2, width/2
    for side in (-1, 1):
        q = [p(-a*side, -b*side, base), p(a*side, -b*side, base), p(a*side, -b*side, eave), p(-a*side, -b*side, eave)]
        m.quad(*q, 'd9d6cd')
        m.quad(p(-a*side, -b*side, eave), p(a*side, -b*side, eave), p(a*side, 0, ridge), p(-a*side, 0, ridge),
               standing_seam(tint))
        m.quad(p(a*side, -b*side, base), p(a*side, b*side, base), p(a*side, b*side, eave), p(a*side, -b*side, eave), 'd9d6cd')
        m.tri(p(a*side, -b*side, eave), p(a*side, b*side, eave), p(a*side, 0, ridge), 'd9d6cd')
        for i in range(doors):
            occupied = (i*5+side) % 7 == 0
            if m.detail or occupied:
                u = -a+(i+.5)*length/doors
                w = length/doors*.36
                v = -(b+.06)*side
                q = [p(u-w*side, v, .1), p(u+w*side, v, .1), p(u+w*side, v, eave*.8), p(u-w*side, v, eave*.8)]
                m.quad(*q, window('f0cf9a') if occupied else metal('6d8297'))


def board(m, x, y, length, angle, low, high, face, mast=None):
    """A free-standing screen, optionally with the taller scoring pylon."""
    c, d = cos(angle), sin(angle)
    for u in (-.36, .36):
        m.box(x+u*length*c, y+u*length*d, 0, .9, .9, low, STEEL, angle, top=False, bottom=False)
    m.box(x, y, low, length, 1.6, high-low, metal('4b535c'), angle)
    s = .88*face
    ox, oy = -d*s, c*s
    a = length*.46*face
    p, q = (x+ox+a*c, y+oy+a*d), (x+ox-a*c, y+oy-a*d)
    m.quad((*p, low+.6), (*q, low+.6), (*q, high-.6), (*p, high-.6), display('3d5f79'))
    if mast:
        k = length/2+2.4
        px, py = x+k*c, y+k*d
        m.box(px, py, 0, 3.4, 3, mast-5, metal('3b434c'), angle, bottom=False)
        m.box(px, py, mast-5, 6.4, 3.4, 5, metal('59626b'), angle)
        if m.detail:
            for sgn in (-1, 1):
                for i in range(7):
                    m.box(px-d*1.56*sgn, py+c*1.56*sgn, 7+i*3, 2.6, .12, 1.7, glass('26323c'), angle)
            for sgn in (-1, 1):
                m.box(px-d*1.75*sgn, py+c*1.75*sgn, mast-4.4, 5.6, .12, 3.8, display('466a83'), angle)


def paddock(m):
    near = m.detail
    with m.drape():
        m.cap([*PIT[1:6], (-110, -325), (-15, -262), (50, -215), (140, -80), (235, -5),
               (256, 60), (376, 236), (345, 268)], .1, pavement('b9b7af'))
    # Three long gabled garages, then the pit-side garage and viewing decks.
    shed(m, 93, -96, 122, 23.5, .967, 3.2, 3.95, doors=20)
    shed(m, 22, -191, 88, 24, .932, 3.1, 3.95, doors=14)
    shed(m, 317.5, 205.5, 104, 22.5, .758, 3.2, 3.95, doors=16)
    shed(m, 185, 116, 157, 13.5, .554, 4.2, 4.5, 'c9c5b8', 22)
    shed(m, -109.5, -196.5, 138, 8, .961, 6.5, 6.95, 'c9c5b8', 18)
    shed(m, -154, -274, 43, 7, 1.337, 6.6, 7, 'c9c5b8', 5)
    # Narrow raised viewing deck by pit exit.
    x, y, a = 180, 171, .562
    m.box(x, y, 3.4 if near else 0, 172, 4.6, 1, 'b9bcbd', a)
    if near:
        for i in range(22):
            u = -84+i*8
            m.box(x+u*cos(a), y+u*sin(a), 0, .35, 3.6, 3.4, STEEL, a, top=False, bottom=False)
    # Four-storey infield building and its lower annexes.
    a = .977
    m.box(15.5, -66.3, 0, 49, 12.5, 16.6, metal('dfe2e4'), a, DECK, bottom=False)
    m.box(15.5, -66.3, 16.6, 30, 8, 1.6, SILVER, a, bottom=False)
    m.box(27.5, -74.5, 0, 28, 15, 13.3, metal('cfd4d8'), a, DECK, bottom=False)
    c, d = cos(a), sin(a)
    for sgn in ((1, -1) if near else (1,)):
        w = m.wall((15.5+24.6*c*sgn-6.3*d*sgn, -66.3+24.6*d*sgn+6.3*c*sgn),
                   (15.5-24.6*c*sgn-6.3*d*sgn, -66.3-24.6*d*sgn+6.3*c*sgn))
        for z in (4.4, 8.4, 12.4):
            w.panel(w.length/2, z, 45, 2.5, curtain('46657c') if sgn > 0 else glass('46657c'))
    m.box(-24.5, -123, 0, 28, 13, 8.7, 'd8d5cb', .65, DECK, bottom=False)
    # The broad fan-zone hall and circular red canopy.
    m.box(183, 4, 0, 50, 58, 4, 'dcd9d0', -.709+1.5708, 'e4e1d8', bottom=False)
    m.box(182, 3, 4, 30, 32, .9, 'd2cfc6', -.709+1.5708, 'dedbd2', bottom=False)
    n = 16 if near else 8
    m.column(113, 39, 0, 5.4, 3.5, 'd8c8b4', n, cap=False)
    m.column(113, 39, 3.5, 10, 2, metal('c9584a'), n, upper=3.2)
    m.column(113, 39, 5.5, 2.6, .8, metal('b84a40'), 8, upper=.5)
    # Two infield screens and two screens joined to scoring pylons.
    board(m, -53.5, -159, 23, .97, 14, 23.8, 1)
    board(m, 86, 35, 25, .87, 14, 23.6, 1)
    board(m, 235, 123.5, 15, .93, 9, 19.4, 1, 34.2)
    board(m, -137, -311, 16, 1.08, 9, 19.8, 1, 34.2)


def build(m):
    bowl(m)
    decks(m)
    entries(m)
    tower(m)
    masts(m)
    track(m)
    paddock(m)
