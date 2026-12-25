"""555 California Street. Local measurements in metres. See source.json."""
from math import cos, hypot, pi, sin
from zlib import crc32
from art import edges, glass, metal, warm, window

PLACE = {'name': '555 California Street',
 'at': [-122.40375805, 37.792106],
 'angle': 9.1,
 'group': 'building',
 'order': 50,
 'view': [0, 0, 104.3, 16.76, 54, 23],
 'detail': 54,
 'replace': [[[34.58, 19.39], [30.56, 22.0], [27.32, 19.95], [24.38, 21.44], [21.47, 19.43],
              [18.24, 21.49], [15.48, 19.7], [12.38, 21.65], [8.85, 19.56], [6.21, 21.37], [3.48, 19.6],
              [0.1, 21.83], [-3.0, 19.76], [-6.2, 21.88], [-9.02, 19.75], [-12.09, 21.84],
              [-15.23, 19.84], [-18.32, 21.76], [-21.38, 19.8], [-24.47, 21.77], [-27.21, 19.89],
              [-30.37, 22.0], [-34.36, 19.35], [-36.9, 15.5], [-30.91, 6.33], [-32.98, 3.28],
              [-30.91, 0.26], [-32.96, -2.73], [-30.93, -5.76], [-37.07, -15.0], [-34.43, -18.9],
              [-30.44, -21.48], [-27.84, -19.76], [-24.59, -21.91], [-21.62, -19.85], [-18.36, -21.94],
              [-15.35, -19.91], [-12.31, -21.96], [-9.27, -19.93], [-6.09, -21.9], [-3.11, -19.85],
              [-0.15, -21.95], [2.76, -19.9], [5.87, -21.95], [9.06, -19.95], [12.06, -21.86],
              [15.07, -20.0], [18.17, -22.0], [21.24, -19.94], [24.22, -21.88], [27.55, -19.66],
              [30.4, -21.59], [34.55, -18.88], [37.07, -14.97], [30.94, -5.83], [33.05, -2.68],
              [30.96, 0.26], [33.06, 3.31], [30.91, 6.32], [37.06, 15.47]]]}

# The facades sit on a diamond lattice: bays every 6.1 m, stepping in 2.05 m at a time.
P = 6.1
Y = [21.85, 19.8, 17.65, 15.5]
X = [36.97, 34.95, 32.95, 30.9]
BASE, STOREY, ROOF = 15, 4, 225
LOUVRES = (14, 36)
# Tops of the outer and inner diamonds. North and south match. West to east, then north to south.
LONG = [187, 187, 187, 179, 179, 199, 199, 199, 199], [207] * 7 + [199]
WEST = [187, 179, 179, 187], [187, 179, 187]
EAST = [199, 191, 191, 199], [199, 191, 199]


def key(p):
    return round(p[0], 2), round(p[1], 2)


def ccw(ring):
    ring = [key(p) for p in ring]
    area = sum(a[0] * b[1] - b[0] * a[1] for a, b in edges(ring))
    return ring if area > 0 else ring[::-1]


def cells():
    """Every stepped diamond bay as (ring, top)."""
    out = []
    for s in (1, -1):
        for row, tops in enumerate(LONG):
            for i, top in enumerate(tops):
                x = (i - (len(tops) - 1) / 2) * P
                out.append((ccw([(x, s * Y[row]), (x - P / 2, s * Y[row + 1]),
                                 (x, s * Y[row + 2]), (x + P / 2, s * Y[row + 1])]), top))
    for s, side in ((-1, WEST), (1, EAST)):
        for row, tops in enumerate(side):
            for i, top in enumerate(tops):
                y = ((len(tops) - 1) / 2 - i) * P
                out.append((ccw([(s * X[row], y), (s * X[row + 1], y + P / 2),
                                 (s * X[row + 2], y), (s * X[row + 1], y - P / 2)]), top))
    return out


def crown():
    """The full-height core with its four flared corners."""
    north = [(5 * P, Y[0]), (4.5 * P, Y[1])]
    north += [(i * P / 2, Y[2 if i % 2 == 0 else 3]) for i in range(8, -9, -1)]
    north += [(-4.5 * P, Y[1]), (-5 * P, Y[0])]
    west = [(-X[0], 2.5 * P), (-X[1], 2 * P), (-X[2], 1.5 * P), (-X[3], P), (-X[2], P / 2),
            (-X[3], 0), (-X[2], -P / 2), (-X[3], -P), (-X[2], -1.5 * P), (-X[1], -2 * P),
            (-X[0], -2.5 * P)]
    half = north + west
    return [key(p) for p in half + [(-x, -y) for x, y in north]
            + [(-x, -y) for x, y in west]]


def inset(ring, d):
    out = []
    for i, (x, y) in enumerate(ring):
        a, b = ring[i - 1], ring[(i + 1) % len(ring)]
        u, v = (x - a[0], y - a[1]), (b[0] - x, b[1] - y)
        k, q = hypot(*u), hypot(*v)
        n, o = (-u[1] / k, u[0] / k), (-v[1] / q, v[0] / q)
        w = d / (1 + n[0] * o[0] + n[1] * o[1])
        out.append((x + w * (n[0] + o[0]), y + w * (n[1] + o[1])))
    return out


def roll(*seed):
    return crc32(repr(seed).encode()) / 2**32


def build(m):
    granite, dark = '9d8079', '5c4a47'
    pane, blend = glass('363539'), '66564f'
    louvre, deck = metal('807a7b'), 'd3cec5'
    lights = window('4b4543'), warm('4b4543')

    def rooms(a, b, lo, hi):
        """Bronze bay windows in granite. The same rooms are lit at both levels."""
        w = m.wall(a, b)
        bays = 2 if w.length > 6 else 1
        first = max(0, -(-(lo - BASE) // STOREY))
        last = (hi - BASE) // STOREY
        width = w.length / bays - (1.5 if bays == 2 else .85)
        for i in range(bays):
            s = w.length * (i + .5) / bays
            if not m.detail and last > first:
                z = BASE + first * STOREY + 1
                w.panel(s, z, width, (last - first) * STOREY - 1.4, blend, .1)
            for f in range(first, last):
                z = BASE + f * STOREY
                if f in LOUVRES:
                    if m.detail:
                        w.panel(s, z + .3, width * .62, 3.4, louvre, .1)
                    continue
                busy = .05 + .22 * roll('floor', f)
                on = roll(a, b, i, f) < busy
                if on or m.detail:
                    tint = lights[roll(f, a, i) < .6] if on else pane
                    w.panel(s, z + 1, width, 2.4, tint, .1 if m.detail else .3)

    parts = cells()
    core = crown()
    tops = {e: top for ring, top in parts for e in edges(ring)}
    for ring, top in parts + [(core, ROOF)]:
        parapet = top + (1.1 if top == ROOF else 0)
        for a, b in edges(ring):
            below = tops.get((b, a), 0 if ring is not core else BASE)
            if (b, a) in tops:
                if below >= top:
                    continue
                lo = below
            else:
                lo = BASE
            m.quad((*a, lo), (*b, lo), (*b, parapet), (*a, parapet), granite)
            rooms(a, b, lo, top)
        if ring is not core:
            m.cap(ring, top, 'ae978e')
    rim(m, core, ROOF, ROOF + 1.1, granite, deck)
    base(m, granite, dark)
    roof(m, dark)


def rim(m, ring, floor, top, stone, deck):
    """A real parapet: coping, inner face and the deck below it."""
    if not m.detail:
        m.cap(ring, top, deck)
        return
    inner = inset(ring, .45)
    for (a, b), (c, d) in zip(edges(ring), edges(inner)):
        m.quad((*a, top), (*b, top), (*d, top), (*c, top), stone)
        m.quad((*d, floor), (*c, floor), (*c, top), (*d, top), stone)
    m.cap(inner, floor, deck)


def base(m, granite, dark):
    """Tall recessed openings between granite piers, under the lowest bays."""
    lobby, glow = glass('34383d'), warm('63564c')
    openings, piers = [], set()
    for s in (1, -1):
        for i in range(-4, 5):
            tip = (i * P, s * Y[0])
            pair = [(i * P + s * P / 2, s * Y[1]), (i * P - s * P / 2, s * Y[1])]
            openings.append((*pair, tip, s == 1 and i % 3 != 0))
        for y in (1.5, .5, -.5, -1.5):
            pair = [(s * X[1], (y - s * .5) * P), (s * X[1], (y + s * .5) * P)]
            openings.append((*pair, (s * X[0], y * P), False))
    for a, b, tip, open_late in openings:
        w = m.wall(a, b)
        # Granite plinth below the plaza follows Pine Street as it drops east.
        m.quad((*a, -6), (*b, -6), (*b, .3), (*a, .3), granite)
        m.quad((*a, .3), (*b, .3), (*b, BASE), (*a, BASE), lobby)
        m.tri((*a, BASE), (*b, BASE), (*tip, BASE), dark)
        w.panel(w.length / 2, 5.6, w.length, 1.9, granite, .3)
        if open_late:
            w.panel(w.length / 2, .6, w.length * .55, 4.4, glow, .12)
        if m.detail:
            w.panel(w.length / 2, 7.5, .16, BASE - 7.5, dark, .12)
        piers |= {key(a), key(b)}
    for x, y in sorted(piers):
        m.box(x, y, -6, 1.7, 1.7, BASE + 6, granite, top=False, bottom=False)
    for sx in (1, -1):
        for sy in (1, -1):
            path = [(sx * X[1], sy * 2 * P), (sx * X[0], sy * 2.5 * P),
                    (sx * 5 * P, sy * Y[0]), (sx * 4.5 * P, sy * Y[1])]
            for a, b in zip(path, path[1:]):
                if sx * sy < 0:
                    a, b = b, a
                m.quad((*a, -6), (*b, -6), (*b, BASE), (*a, BASE), granite)
                w = m.wall(a, b)
                if w.length > 6:
                    for t in (.27, .73):
                        w.panel(w.length * t, .6, 2.9, 4.8, lobby, .1)
                        w.panel(w.length * t, 7.5, 2.9, 6.3, lobby, .1)


def roof(m, dark):
    """Serrated screen, two plant blocks and the window-washing track."""
    top = [(i * P / 2, 11.2 if i % 2 else 9.1) for i in range(8, -9, -1)]
    left = [(-26.4 if i % 2 == 0 else -24.4, i * P / 2) for i in range(2, -3, -1)]
    screen = top + left
    screen += [(-x, -y) for x, y in screen]
    stone = '9d8079'
    m.sides(screen, ROOF, screen, 231.3, stone)
    rim(m, screen, 230.1, 231.3, stone, 'a9a49e')
    m.box(12.7, -.1, 230, 22.6, 15.4, 7, '8f8783', top='b9b4ac', bottom=False)
    m.box(-14.8, -2.6, 230, 14, 7.8, 8, '857b78', top='aaa5a0', bottom=False)
    if not m.detail:
        return
    for x in (-21.2, -16.8):
        m.column(x, 6, 230, 1.95, 4.8, metal('8c9193'), 12, cap=metal('4e5457'))
    rust, z = '8d4a40', ROOF + .22
    U, V = 29, 13.3
    for s in (1, -1):
        for g in (-.75, .75):
            m.box(0, s * V + g, ROOF, 2 * U - 5.4, .22, .22, rust, bottom=False)
            m.box(s * U + g, 0, ROOF, .22, 2 * V - 5.4, .22, rust, bottom=False)
        for i in range(-8, 9):
            m.box(i * P / 2, s * V, ROOF, .16, 1.3, .14, rust, bottom=False)
        for i in range(-3, 4):
            m.box(s * U, i * P / 2, ROOF, 1.3, .16, .14, rust, bottom=False)
        for t in (1, -1):
            x, y = s * U, t * V
            for i in range(12):
                a, b = i * pi / 6, (i + 1) * pi / 6
                m.quad(*[(x + r * cos(c), y + r * sin(c), z)
                         for r, c in ((2.35, a), (2.7, a), (2.7, b), (2.35, b))], rust)
            for i in range(4):
                m.box(x, y, ROOF, 4.8, .2, .2, rust, i * pi / 4, bottom=False)
