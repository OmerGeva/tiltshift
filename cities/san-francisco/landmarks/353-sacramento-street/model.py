"""353 Sacramento Street. Local measurements in metres. See source.json."""
from math import hypot

from art import ashlar, edges, glass, metal, warm, window

PLACE = {'name': '353 Sacramento Street',
 'at': [-122.3997619, 37.7939416],
 'angle': 8.9,
 'group': 'building',
 'view': [0, 0, 47, 18, 50, 128],
 'detail': 54,
 'replace': [[[-20.5, -20.1], [22.1, -20.1], [22.1, 19.9], [-20.5, 19.9]]]}

MAIN = [(-20, -.2), (-.8, -19.45), (9.95, -19.45), (9.95, 19.65), (-.5, 19.65)]
CORE = [(5.1, -9.95), (22, -9.95), (22, 10.35), (5.1, 10.35)]
FLOOR = 3.81
HEAD = 88.6         # head of the highest window row

PANEL = metal('9ba8ac')
SLATE = metal('587484')
GLASS = '6592a8'
TRIM = metal('354b57')
ROOF = 'aaa49a'
WALK = 'd9dbd6'
STONE = ashlar('d2cabb')


def inset(ring, d):
    """Move every edge of a convex ring inward by d."""
    lines = []
    for (x, y), (u, v) in edges(ring):
        n = hypot(u - x, v - y)
        a, b = -(v - y) / n, (u - x) / n
        lines.append((a, b, a * x + b * y + d))
    out = []
    for (a, b, c), (e, f, g) in zip(lines[-1:] + lines[:-1], lines):
        det = a * f - b * e
        out.append(((c * f - b * g) / det, (a * g - c * e) / det))
    return out


def roof(m, ring, z, top, paint, floor=ROOF, t=.4):
    inner = inset(ring, t)
    m.cap(ring, top, paint, [inner[::-1]])
    m.sides(inner[::-1], z, inner[::-1], top, paint)
    m.cap(inner, z, floor)


def occupied(face, floor, bay):
    n = (face * 7919 + floor * 104729 + bay * 1299709 + face * floor * bay * 31) % 1009
    return (n * n + 37 * n) % 101 < 17


def face(m, key, a, b, lo, hi, bays, left=.5, right=.5):
    """Flush panel wall with ribbon windows, slate sill bands and corner piers."""
    w = m.wall(a, b)
    mid = left + (w.length - left - right) / 2
    width = w.length - left - right
    step = width / bays
    for k in range(23):
        z = HEAD - k * FLOOR - 1.6
        if z < lo or z + 1.6 > hi:
            continue
        w.panel(mid, z, width, 1.6, glass(GLASS), .1)
        for i in range(bays):
            if occupied(key, k, i):
                w.panel(left + (i + .5) * step, z + .08, step - .22, 1.44, window('6592a8'), .18)
        if m.detail and z - 2.24 > lo:
            w.panel(w.length / 2, z - 2.21, w.length, .62, SLATE, .1)
    for s, p in ((left / 2, left), (w.length - right / 2, right)):
        if p > .7:
            w.panel(s, lo, p, hi - lo, SLATE, .18)
    if m.detail:
        for i in range(bays + 1):
            w.panel(left + i * step, lo, .1, hi - lo - .1, TRIM, .24)


def service(m, a, b, louvres):
    """Mostly blank mechanical core, with stacked air grilles below the top floors."""
    w = m.wall(a, b)
    if m.detail:
        for k in range(23):
            z = HEAD - k * FLOOR - 3.81
            if z > 11:
                w.panel(w.length / 2, z, w.length, .62, SLATE, .1)
        for i in range(1, 6):
            w.panel(w.length * i / 6, 10.6, .1, 87, TRIM, .22)
    for s in louvres:
        for k in range(3, 20):
            z = HEAD - k * FLOOR - 1.9
            w.panel(s, z, 1.9, 2.2, metal('3b4749'), .16)
            if m.detail:
                for j in range(4):
                    w.panel(s, z + .32 + j * .48, 1.8, .14, PANEL, .23)


def storefront(m, a, b, bays, z=4.4, h=4.3, seed=0):
    w = m.wall(a, b)
    step = w.length / bays
    w.panel(w.length / 2, .4, w.length - .8, 3.5, glass('41545c'), .12)
    w.panel(w.length / 2, z + .5, w.length - .8, h - 1.1, glass('48606b'), .12)
    for i in range(bays):
        if (i * 3 + seed) % 4 == 0:
            w.panel((i + .5) * step, .65, step - .5, 2.7, warm('d9b98a'), .2)
        if m.detail:
            w.panel((i + .5) * step - step / 2 + .1, .3, .2, z + h - .6, TRIM, .26)


def bank(m):
    """Low stone corner building, built into the base of the tower."""
    ring = [(-20.3, .9), (-19.1, .9), (-5.6, 14.4), (-5.6, 19.75), (-20.3, 19.75)]
    m.sides(ring, -3, ring, 11.4, STONE)
    roof(m, ring, 10, 11.4, STONE, 'b9b5aa', .5)
    for a, b, bays in ((ring[4], ring[0], 4), (ring[3], ring[4], 3)):
        w = m.wall(a, b)
        step = (w.length - 1.6) / bays
        for i in range(bays):
            s = .8 + (i + .5) * step
            w.panel(s, .7, step - 1.15, 3.9, glass('46545a'), .1)
            w.panel(s, 5.6, step - 1.15, 2.9, glass('4d5d63'), .1)
            if i == 1:
                w.panel(s, .95, step - 1.7, 2.8, warm('e0bd87'), .18)
            if m.detail:
                for q in (-1, 1):
                    w.box(s + q * (step / 2 - .72), .7, .22, .22, 7.8, STONE, .16)
                w.box(s, 4.75, step - 1.1, .22, .55, STONE, .13)
        w.box(w.length / 2, 9.35, w.length + .7, .7, .42, STONE, .3)
        if m.detail:
            w.box(w.length / 2, 8.75, w.length, .2, .16, STONE, .12)
            for i in range(round(w.length / .8)):
                w.box(.4 + i * .8, 9.1, .32, .4, .25, STONE, .2)
    # A plain block stands in for the carved shield on the parapet.
    m.box(-20.25, 15.6, 11.4, .7, 1.5, 1.7, STONE)


def rooftop(m):
    # Pale walkways over the flat roof, connected to a wide border.
    border = inset(MAIN, .4)
    m.cap(border, 90.06, WALK, [inset(MAIN, 2.1)[::-1]])
    for a, b in (((-9.5, .1), (5, .1)), ((-9.5, .1), (-13, 4.6)), ((-9.5, .1), (-13, -4.8))):
        n = hypot(b[0] - a[0], b[1] - a[1])
        dx, dy = (b[1] - a[1]) / n * .6, -(b[0] - a[0]) / n * .6
        m.quad(*((x, y, 90.12) for x, y in ((a[0] + dx, a[1] + dy), (b[0] + dx, b[1] + dy),
                                            (b[0] - dx, b[1] - dy), (a[0] - dx, a[1] - dy))), WALK)
    # Mechanical level: screen wall, cooling equipment and one raised unit.
    m.box(14, 1.6, 96.1, .7, 15, 3.6, metal('a4aaa8'))
    m.box(18, 2.3, 96.1, 5.6, 12.4, .85, metal('66706f'))
    m.box(17, -6.3, 96.1, 3.6, 2.6, 2.25, metal('8d9695'))
    m.box(9.6, 3.5, 96.1, 1.2, 1.2, 1.25, metal('b7bab5'))
    if m.detail:
        for i in range(4):
            m.column(18, -2.2 + i * 3, 96.95, 1.15, .28, metal('3f4a4b'), 12)
        for x, y in ((-1, 10), (3, 13), (2, -10), (-3, -7)):
            m.box(x, y, 90, .7, .7, .75, WALK)


def build(m):
    m.sides(MAIN, -3, MAIN, 90.6, PANEL)
    roof(m, MAIN, 90, 90.6, PANEL)
    m.sides(CORE, -3, CORE, 98, PANEL)
    roof(m, CORE, 96.1, 98, PANEL, 'b3a998')

    # The south-west wing. Its street face leans back above the last full floor.
    wing = [(-20, -19.45), (-.8, -19.45), (-20, -.2)]
    top = [(-19, -19.45), (-.8, -19.45), (-19, -1.2)]
    m.sides(wing[:2], -3, wing[:2], 56.2, PANEL)
    a, b = wing[2], wing[0]
    m.quad((*a, -3), (*b, -3), (*b, 56.2), (*a, 56.2), PANEL)
    m.quad((*wing[0], 56.2), (*wing[1], 56.2), (*top[1], 60.1), (*top[0], 60.1), PANEL)
    m.quad((*a, 56.2), (*b, 56.2), (*top[0], 60.1), (*top[2], 60.1), PANEL)
    m.tri((*a, 56.2), (*top[2], 60.1), (-19, -1.2, 56.2), PANEL)
    roof(m, top, 59.6, 60.1, PANEL, 'b5b3aa')

    # Two low terraces between the shaft, service core and property line.
    for x, y, u, v in ((9.95, 10.35, 22.1, 19.65), (9.95, -19.45, 22.1, -9.95)):
        ring = [(x, y), (u, y), (u, v), (x, v)]
        m.sides(ring, -3, ring, 10.6, PANEL)
        roof(m, ring, 10.1, 10.6, PANEL)
    entry = [(-5.6, 14.6), (-.5, 19.65), (-5.6, 19.65)]
    m.prism(entry, -3, 10, PANEL)

    # Counter-clockwise walls. Heights keep window rows aligned around the tower.
    south, sw, west = (-.8, -19.45), (-20, -.2), (-20, -19.45)
    face(m, 1, MAIN[4], MAIN[0], 11.5, 90.6, 8, 1.7, 1.7)
    face(m, 2, MAIN[3], MAIN[4], 10.7, 90.6, 4, .4, .5)
    face(m, 3, sw, south, 60.2, 90.6, 8, 1.7, 1.7)
    face(m, 4, south, MAIN[2], 10.7, 90.6, 4, .5, .4)
    face(m, 5, west, south, 10.7, 56.2, 7, .5, .3)
    face(m, 6, sw, west, 10.7, 56.2, 7, .5, .5)
    # East returns of the main shaft, beside the service core.
    face(m, 7, MAIN[2], (9.95, -9.95), 10.7, 90.6, 3, .4, .4)
    face(m, 8, (9.95, 10.35), MAIN[3], 10.7, 90.6, 3, .4, .4)
    # Sloped top row of the wing, on the same seven bays.
    for i in range(7):
        y0, y1 = -1.7 - i * 2.5, -1.7 - (i + 1) * 2.5 + .16
        paint = window('6592a8') if i in (2, 5) else glass(GLASS)
        p = [(-20 + (z - 56.2) / 3.9 - .12, y, z + .03) for y, z in
             ((y0, 56.7), (y1, 56.7), (y1, 59.1), (y0, 59.1))]
        m.quad(*p, paint)

    service(m, CORE[2], (9.95, 10.35), (8.9,))
    service(m, (9.95, -9.95), CORE[1], (3.1,))
    service(m, CORE[1], CORE[2], (5.2, 15.1))

    bank(m)
    storefront(m, sw, west, 7, seed=1)
    storefront(m, west, (22.1, -19.45), 13, seed=2)
    storefront(m, (22.1, 19.65), (-5.6, 19.65), 9, seed=3)
    m.box(-20.75, -10.2, 8.75, 1.5, 17.2, .22, metal('cfd4d3'))
    m.light(-3, 21, 3.4, 8, 'ffd2a0')
    rooftop(m)
