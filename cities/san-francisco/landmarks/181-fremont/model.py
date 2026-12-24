"""181 Fremont. Local measurements in metres. See source.json."""
import numpy as np
from art import curtain, edges, glass, metal, window

PLACE = {'name': '181 Fremont',
 'at': [-122.39528311, 37.78975985],
 'angle': 44.984,
 'group': 'building',
 'order': 49,
 'view': [0, 0, 108.7, 16.87, 54, -13],
 'detail': 54,
 'replace': [[[19.85, -3.59], [19.93, 19.11], [-19.78, 18.99], [-19.93, -3.69]],
             [[10.68, -19.11], [10.68, -3.86], [-19.92, -3.86], [-19.92, -19.11]]]}

# Corners at each node, clockwise from the street corner in map terms:
# A south, B east, C north, D west. Fitted to lidar returns.
BASE, NODE, LOW, HIGH = 13.5, 78, 145, 152
FOOT = dict(A=(-20.6, -19.4), B=(9.7, -19.4), C=(21.1, 18.8), D=(-20.7, 18.6))
MID = dict(A=(-18.9, -17.8), B=(9.7, -19.4), C=(16.8, 15.7), D=(-20.7, 18.6))
WAIST = dict(A=(-18.8, -17.5), B=(9.7, -17.5), C=(9.7, 17), D=(-18.8, 17))
RIM = dict(A=(-17.8, -15.7, 214), B=(7.7, -15.6, 224), C=(8.5, 15.2, 214), D=(-18.9, 17.2, 230))
STEP = -4  # The north-east bay leans in from the street and dies at the waist.
DECK = 213

FRAME = metal('dfe3e6')
SKIN = curtain('92bdb5')


def bar(m, a, b, out, width, proud=0.4):
    """A flat cladding strip, standing proud of the facet it lies on."""
    a, b, out = (np.array(v, float) for v in (a, b, out))
    out /= np.linalg.norm(out)
    side = np.cross(b - a, out)
    side *= width / 2 / np.linalg.norm(side)
    lift, sink = out * proud, out * -0.3
    ring = [(-side, sink), (-side, lift), (side, lift), (side, sink)]
    for (s, h), (t, k) in zip(ring, ring[1:]):
        m.quad(*(tuple(p) for p in (a + s + h, a + t + k, b + t + k, b + s + h)), FRAME)


def cut(face, axis, value):
    """The segment where a plane at one coordinate crosses a convex facet."""
    hits = []
    for p, q in edges(face):
        s, t = p @ axis - value, q @ axis - value
        if (s < 0) != (t < 0):
            hits.append(p + (q - p) * s / (s - t))
    return hits


def facet(m, points, floors=4.07):
    """One plane of the folded curtain wall, wound counterclockwise outside."""
    face = [np.array(p, float) for p in points]
    for i in range(1, len(face) - 1):
        m.tri(*(tuple(p) for p in (face[0], face[i], face[i + 1])), SKIN)
    if not m.detail:
        return
    out = np.cross(face[1] - face[0], face[2] - face[0])
    out /= np.linalg.norm(out)
    up = np.array((0, 0, 1.))
    along = np.cross(up, out)
    along /= np.linalg.norm(along)

    def strips(axis, step, width, lift, tint):
        reach = [p @ axis for p in face]
        for i in range(int(np.ceil(min(reach) / step)), int(max(reach) / step) + 1):
            hits = cut(face, axis, i * step)
            if len(hits) != 2 or np.linalg.norm(hits[1] - hits[0]) < 1:
                continue
            a, b = hits
            side = np.cross(out, b - a)
            side *= width / 2 / np.linalg.norm(side)
            m.quad(*(tuple(p + out * lift) for p in (a - side, b - side, b + side, a + side)), tint)
    strips(up, floors, 0.5, 0.12, metal('a9c6c1'))
    strips(along, 3.05, 0.26, 0.2, metal('cfdfdc'))


def build(m):
    def at(ring, k, z=None):
        return ring[k] if z is None else (*ring[k], z)

    def normal(a, b):
        return (b[1] - a[1], a[0] - b[0], 0)

    foot = {k: at(FOOT, k, BASE) for k in 'ABCD'}
    mid = {k: at(MID, k, NODE) for k in 'ABCD'}
    low = {k: at(WAIST, k, LOW) for k in 'ABCD'}
    high = {k: at(WAIST, k, HIGH) for k in 'ABCD'}

    # Each face folds along one diagonal per tier. A and C carry the nodes at
    # the base and waist, B and D those at level 20 and the crown.
    def tier(a, b, lower, upper, rising):
        p, q, r, s = lower[a], lower[b], upper[b], upper[a]
        if rising:
            facet(m, (p, q, r)); facet(m, (p, r, s))
        else:
            facet(m, (p, q, s)); facet(m, (q, r, s))
        ends = (p, r) if rising else (q, s)
        bar(m, *ends, normal(p, q), 1.5, 0.6)

    for a, b, first in (('A', 'B', True), ('D', 'A', False), ('C', 'D', True)):
        tier(a, b, foot, mid, first)
        tier(a, b, mid, low, not first)
        tier(a, b, high, RIM, first)
        n = normal(mid[a], mid[b])
        bar(m, mid[a], mid[b], n, 1.2)
    tier('B', 'C', high, RIM, False)

    # North-east side: a flat wall, a side return and the leaning bay.
    x = FOOT['B'][0]
    inner = (x, STEP)
    toe, knee, head = (FOOT['C'][0], STEP, BASE), (MID['C'][0], STEP, NODE), (x, STEP, LOW)
    facet(m, (foot['B'], (*inner, BASE), head, low['B'], mid['B']))
    facet(m, ((*inner, BASE), toe, knee, head))
    facet(m, (toe, foot['C'], mid['C'], knee))
    facet(m, (knee, mid['C'], low['C'], head))
    bar(m, toe, knee, (1, -1, 0), 1.2)
    bar(m, knee, head, (1, -1, 0), 1.2)
    bar(m, knee, mid['C'], (1, 0, 0), 1.2)
    bar(m, (x, STEP, NODE), knee, (0, -1, 0), 1)

    # Corner columns run unbroken from the pavement to the slanted rim.
    for k, n in dict(A=(-1, -1, 0), B=(1, -1, 0), C=(1, 1, 0), D=(-1, 1, 0)).items():
        line = [at(FOOT, k, -3), foot[k], mid[k], low[k], high[k], RIM[k]]
        for p, q in zip(line, line[1:]):
            bar(m, p, q, n, 2.1 if q[2] <= NODE else 1.8, 0.75)
    bar(m, (FOOT['C'][0], STEP, -3), toe, (1, -1, 0), 1.8, 0.6)
    bar(m, (*FOOT['B'], -3), foot['B'], (1, 0, 0), 1.8, 0.6)

    # The open two-storey terrace, with its inverted chevrons.
    m.cap([WAIST[k] for k in 'ABCD'], LOW, metal('b9b8ae'))
    m.quad(*[(*WAIST[k], HIGH) for k in 'DCBA'], metal('c5cbcc'))
    m.sides([(-14.5, -13), (5.4, -13), (5.4, 12.6), (-14.5, 12.6)], LOW,
            [(-14.5, -13), (5.4, -13), (5.4, 12.6), (-14.5, 12.6)], HIGH, glass('3f5a5e'))
    for a, b in ('AB', 'BC', 'CD', 'DA'):
        n = normal(low[a], low[b])
        bar(m, low[a], low[b], n, 1.3)
        bar(m, high[a], high[b], n, 1.3)
        top = tuple((np.array(high[a]) + high[b]) / 2)
        for end in (low[a], low[b]):
            bar(m, end, top, n, 0.8, 0.2)

    # Street level: recessed lobby glass beneath the level 3 transfer truss.
    ring = [FOOT['A'], FOOT['B'], inner, (FOOT['C'][0], STEP), FOOT['C'], FOOT['D']]
    lobby = [(-18.7, -17.5), (7.8, -17.5), (7.8, STEP + 1.9), (19.2, STEP + 1.9), (19.2, 16.9), (-18.8, 16.7)]
    m.sides(lobby, -3, lobby, 8.5, glass('4b676b'))
    m.sides(ring, 8.5, ring, BASE, glass('6d8b8b'))
    for a, b, c, d in ((0, 1, 2, 5), (2, 3, 4, 5)):
        m.quad(*[(*ring[i], 8.5) for i in (d, c, b, a)], metal('b4babb'))
    for a, b in edges(ring):
        n = normal(a, b)
        span = np.hypot(n[0], n[1])
        bar(m, (*a, BASE), (*b, BASE), n, 1.1)
        bar(m, (*a, 8.5), (*b, 8.5), n, 1.1)
        bays = max(1, round(span / 10))
        pts = [np.array(a) + (np.array(b) - a) * i / (2 * bays) for i in range(2 * bays + 1)]
        for i, (p, q) in enumerate(zip(pts, pts[1:])):
            bar(m, (*p, BASE if i % 2 else 8.5), (*q, 8.5 if i % 2 else BASE), n, 0.7, 0.25)
    for j, w in enumerate(m.walls(lobby)):
        bays = max(1, round(w.length / 3.6))
        for i in range(bays):
            s = w.length * (i + 0.5) / bays
            if (i * 3 + j) % 4 == 1:
                w.panel(s, 0.4, 2.7, 4.2, window('c9b58a'), 0.06)
            if m.detail:
                w.box(s + w.length / bays / 2, 0, 0.22, 0.25, 8.5, metal('aab4b5'), 0.1)

    # An open crown: the skin rises past a sunken plant deck.
    rim = [RIM[k] for k in 'ABCD']
    inside = [(-16.5, -14.4), (6.5, -14.4), (7.2, 13.9), (-17.5, 15.7)]
    for i in range(4):
        j = (i + 1) % 4
        m.quad((*inside[j], DECK), (*inside[i], DECK), (*inside[i], rim[i][2]), (*inside[j], rim[j][2]), metal('a5afb0'))
        m.quad(rim[i], rim[j], (*inside[j], rim[j][2]), (*inside[i], rim[i][2]), FRAME)
    m.cap(inside, DECK, metal('77807f'))
    m.box(0, -8.8, DECK, 10, 8.6, 9, metal('8f9998'))
    m.box(-8.2, 2.2, DECK, 8.8, 6.4, 12, metal('d5d8d5'))
    if m.detail:
        m.box(-4.5, 7, 223.6, 18.5, 2.6, 1.3, metal('c3c9c9'))
        for px in (-12, 3):
            m.box(px, 7, DECK, 0.7, 0.7, 10.6, metal('aab1b1'), top=False, bottom=False)
        m.box(-8.4, -7, DECK, 4.6, 9, 4.6, metal('9ea7a6'))
        for px in (-2.4, 2.4):
            m.column(px, -8.8, 222, 2.1, 0.5, metal('c9cecd'), 14, cap=metal('4d5858'))
            for t in range(3):
                m.box(px, -8.8, 222.55, 3.8, 0.45, 0.12, metal('d9dddb'), t * np.pi / 3)
    m.beam((-18.6, 16.6, 228), (-18.6, 16.6, 247), 0.95, FRAME, 6, 0.32)
