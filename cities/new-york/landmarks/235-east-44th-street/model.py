"""235 East 44th Street. Local south (-Y) is the scalloped street front.

Slab edges and glass bow in opposite directions. The lower ten apartment
floors swell on the west side, the seven set-back floors swell on the east.
"""
from math import pi, sin

from art import curved_glass, glass, leaf, metal, pavers, warm, window

PLACE = dict(name="235 East 44th Street", at=[-73.9720763, 40.7516725],
             angle=-28.84, group="building", view=[0, -5, 31, 19.0, 48, 18],
             detail=60, replace=[[0, -.5, 8, 8]])

W, E, N = -10.86, 10.6, 8.25
CONCRETE = "c6bba8"
PALE = "d5cbb8"
SHADE = "aba191"
GLASS = curved_glass("40566a")
SIDE = glass("3c536b")
PODIUM = glass("27333f")
FRAME = metal("39424b")
RAIL = glass("b2cdc8")
DECK = "ddd4c3"
LAMP = window("647480")

LOW = [7.7+2.83*i for i in range(11)]
HIGH = [36, 38.9, 41.75, 44.6, 47.45, 50.3, 53.3, 56.4]


def bow(x, a, b, ya, yb, swell):
    """A shallow curve between two piers. Positive swell faces the street."""
    t = (x-a)/(b-a)
    return ya+(yb-ya)*t-swell*sin(pi*t)


def low_edge(x):
    return (bow(x, W, 3.5, -10.25, -10.5, .72) if x < 3.5
            else bow(x, 3.5, E, -10.5, -10.4, -.32))


def high_edge(x):
    return (bow(x, W, -3.5, -5.8, -5.9, -.2) if x < -3.5
            else bow(x, -3.5, E, -5.9, -6, .55))


def stops(a, b, n):
    return [a+(b-a)*i/n for i in range(n+1)]


def slab(m, xs, edge, back, z, depth=.25, top=PALE):
    for a, b in zip(xs, xs[1:]):
        p, q = (a, edge(a)), (b, edge(b))
        m.quad((*p, z-depth), (*q, z-depth), (*q, z), (*p, z), PALE)
        m.quad((*p, z), (*q, z), (b, back, z), (a, back, z), top)
        m.quad((a, back, z-depth), (b, back, z-depth), (*q, z-depth), (*p, z-depth), SHADE)


def bay(m, a, b, n, curve, levels, seed):
    """Dark curved glazing, mullions, and a few occupied rooms."""
    xs = stops(a, b, n)
    z, top = levels[0], levels[-1]
    for p, q in zip(xs, xs[1:]):
        m.quad((p, curve(p), z), (q, curve(q), z), (q, curve(q), top), (p, curve(p), top), GLASS)
    for f, (lo, hi) in enumerate(zip(levels, levels[1:])):
        for r in range(n//2):
            if (f*37+r*53+seed*29+f*r*11) % 100 < 17:
                for p, q in zip(xs[2*r:2*r+2], xs[2*r+1:2*r+3]):
                    m.quad((p+.07, curve(p)-.04, lo+.12), (q-.07, curve(q)-.04, lo+.12),
                           (q-.07, curve(q)-.04, hi-.32), (p+.07, curve(p)-.04, hi-.32), LAMP)
        if m.detail:
            for p, q in zip(xs, xs[1:]):
                y, v = curve(p)-.075, curve(q)-.075
                m.quad((p, y, lo+.78), (q, v, lo+.78), (q, v, lo+.86), (p, y, lo+.86), FRAME)
    if m.detail:
        for x in xs[1:-1]:
            y = curve(x)-.09
            m.quad((x-.05, y, z), (x+.05, y, z), (x+.05, y, top), (x-.05, y, top), FRAME)


def guard(m, a, b, edge, z, n, west=True, east=True):
    """Glass balcony front just inside the slab, with returns at open ends."""
    xs = stops(a, b, n)
    line = [(x, edge(x)+.16) for x in xs]
    if m.detail and west:
        line.insert(0, (a, edge(a)+.85))
    if m.detail and east:
        line.append((b, edge(b)+.85))
    for p, q in zip(line, line[1:]):
        m.quad((*p, z), (*q, z), (*q, z+1.02), (*p, z+1.02), RAIL)


def side_wall(m, a, b, z, levels, bays, seed, pier=.34):
    """Window wall with thin concrete piers and exposed slab edges."""
    w = m.wall(a, b)
    top = levels[-1]
    w.panel(w.length/2, z, w.length, top-z, SIDE, 0)
    step = w.length/bays
    for i in range(bays+1):
        s = min(max(i*step, pier/2), w.length-pier/2)
        w.box(s, z, pier, .28, top-z, CONCRETE)
    for f, (lo, hi) in enumerate(zip(levels, levels[1:])):
        w.panel(w.length/2, lo-.24, w.length, .24, PALE, .16)
        for i in range(bays):
            n = (f*41+i*67+seed*31+f*i*13) % 100
            if n < 17:
                w.panel((i+(.29 if n % 2 else .71))*step, lo+.1, step*.34, hi-lo-.45, LAMP, .035)
    w.panel(w.length/2, top-.24, w.length, .24, PALE, .16)
    if m.detail:
        for i in range(bays):
            for t in (.27, .5, .73):
                w.panel((i+t)*step, z, .075, top-z, FRAME, .06)


def pier_pair(m, x, y, z, top):
    m.box(x, y+.5, z, 1.45, .9, top-z, CONCRETE, bottom=False)
    n = 10 if m.detail else 6
    for dx in (-.38, .38):
        m.column(x+dx, y+.1, z, .38, top-z, CONCRETE, n, cap=PALE)


def podium(m):
    # Dark double-height base set back between the concrete end piers.
    m.quad((W, N, -.7), (W, -9.8, -.7), (W, -9.8, LOW[3]), (W, N, LOW[3]), CONCRETE)
    front = m.wall((-10, -9.65), (9.9, -9.65))
    front.panel(front.length/2, 4.05, front.length, 3.45, PODIUM, 0)
    entry = m.wall((-10, -8.8), (9.9, -8.8))
    entry.panel(entry.length/2, -.7, entry.length, 4.4, glass("202a34"), 0)
    front.box(front.length/2, 3.62, front.length, .95, .45, metal("2c343c"), -.35)
    for s in (2.5, 11.8, 16.2):
        front.panel(s, 4.4, 1.8, 2.65, LAMP, .04)
    entry.panel(9.6, .15, 2.4, 2.8, warm("a58e6c"), .04)
    entry.panel(3.1, .15, 1.5, 2.8, warm("8f8069"), .04)
    for x in (-3.6, 3.5):
        m.column(x, -9.15, -.7, .55, 4.35, CONCRETE, 10, cap=False)
    if m.detail:
        for i in range(1, 11):
            front.panel(i*front.length/11, 4.05, .09, 3.45, FRAME, .07)
        front.panel(front.length/2, 5.02, front.length, .09, FRAME, .08)
        front.panel(front.length/2, 6.75, front.length, .09, FRAME, .08)
        for i in range(1, 14):
            entry.panel(i*entry.length/14, -.2, .08, 3.8, FRAME, .07)
        for x in (-7, 6.6):
            m.light(x, -9.6, 3.3, 4.5, "ffd2a0")

    # Two-storey rear wing and the low rear extension over the full lot.
    rear = [(W, N), (E, N), (E, 14.4), (W, 14.4)]
    m.prism(rear, -.7, 7.7, CONCRETE, cap="c9c1b2")
    m.prism([(W, 14.4), (E, 14.4), (E, 20.2), (W, 20.2)], -.7, 3.6, SHADE, cap="b5b0a5")
    m.box(-.13, 14.25, 7.7, 21.46, .3, .85, PALE, bottom=False)
    back = m.wall((E, 14.4), (W, 14.4))
    back.row(5, 4.7, 2.1, 2.7, PODIUM, .7)


def roof(m):
    z = 56.4
    m.quad((W, -4.1, z), (E, -4.1, z), (E, N, z), (W, N, z), DECK)
    # Raised parapet at the exposed west and rear edges.
    m.box(W+.15, 1.1, z, .3, 14.1, 1.05, PALE, bottom=False)
    m.box(-7.5, N-.15, z, 6.4, .3, 1.05, PALE, bottom=False)
    m.box(E-.15, .9, z, .3, 13.7, 1, PALE, bottom=False)

    # Penthouse, elevator bulkhead and open plant well from the lidar tiers.
    m.box(-.25, 3.85, z, 3.5, 6.7, 6, CONCRETE, top="aaa69c", bottom=False)
    m.box(-.25, -1.1, z, 3.5, 3.2, 3, SHADE, top="69686a", bottom=False)
    for x in (-1.9, 1.4):
        m.box(x, -1.1, z+3, .2, 3.2, 1, PALE, bottom=False)
    m.box(-.25, -2.6, z+3, 3.1, .2, 1, PALE, bottom=False)
    m.box(4.05, 3.1, z, 3.8, 8.3, 4, CONCRETE, top="d0c8b9", bottom=False)
    m.box(5.05, 3.05, z+4, .95, 7, .7, metal("a7a59d"), bottom=False)
    m.box(1.95, 9, z, 8, 3.5, 2.9, CONCRETE, top="b5b0a5", bottom=False)
    m.box(1.95, 10.65, z+2.9, 8, .2, 1.1, PALE, bottom=False)
    for x in (-1.95, 5.85):
        m.box(x, 8.98, z+2.9, .2, 3.14, 1.1, PALE, bottom=False)
    m.box(2.75, 8.45, z+2.9, 3.4, 1.7, 2, PALE, bottom=False)

    # Repeated condenser modules on the east side.
    m.box(8.05, 2.35, z, 1.35, 9.6, 1.65, metal("c1c2bb"), bottom=False)
    m.box(9.7, .1, z, .95, 5.2, 1.65, metal("b7b9b3"), bottom=False)
    if m.detail:
        for x, start, count in ((8.05, -1.95, 12), (9.7, -2, 6)):
            for i in range(count):
                m.box(x, start+i*.8, z+1.65, .58, .5, .06, "3f4a4b", bottom=False)
        m.box(-.6, -1.4, z+3, 1.3, 1.6, .75, metal("aeb3b2"), bottom=False)
        m.column(.8, -2, z+3, .33, .85, metal("d2d0c7"), 8)
        m.box(4.6, 9.75, z+2.9, 1.7, 1, .12, "6fae9f", bottom=False)
        for y in (3.55, 5):
            m.box(-3.3, y, z, 1.1, 1, .85, metal("777d7e"), bottom=False)
        # Sundeck loungers and corner bench, simplified.
        for y in (4.9, 3.1, 2, .3):
            m.box(-9.3, y, z, 1.55, .58, .3, "6d5a50", bottom=False)
            m.box(-9.93, y, z+.3, .28, .58, .35, "7d6a5e", bottom=False)
        m.box(-9.1, 7.5, z, 2.4, .75, .5, "715f55", bottom=False)
        m.box(-10.1, 6.3, z, .75, 1.65, .5, "715f55", bottom=False)
        m.box(-8.7, 6.3, z, .7, .7, .38, "5e5049", bottom=False)


def build(m):
    podium(m)
    k = 2 if m.detail else 1

    # Lower ten floors: broad west bay and a smaller reversed east bay.
    xs = stops(W, 3.5, 6*k)+stops(3.5, E, 3*k)[1:]
    for i, z in enumerate(LOW):
        slab(m, xs, low_edge, -4 if i == 10 else -8.6, z, top=DECK if i == 10 else PALE)
        if i < 10:
            guard(m, -7.5, .4, low_edge, z, 4*k)
            guard(m, 7.9, 9.55, low_edge, z, 1, east=False)
    bay(m, -10.02, 2.78, 12, lambda x: bow(x, -10.02, 2.78, -9.85, -9.95, -1.1), LOW, 3)
    bay(m, 4.22, 9.55, 6, lambda x: bow(x, 4.22, 9.55, -9.9, -8.9, .42), LOW, 8)
    m.box(-10.55, -9.5, -.7, .62, 1.3, 37.6, CONCRETE, bottom=False)
    m.box(-10.13, -9.45, 0, .22, 1.1, 36.7, PALE, bottom=False)
    pier_pair(m, 3.5, -10, 7.45, 36.85)
    m.column(-3.6, -9.72, 7.45, .62, 28.4, CONCRETE, 14 if m.detail else 8, cap=False)
    m.column(-3.6, -10.35, 36, .42, .75, CONCRETE, 8, cap=PALE)
    m.column(10, -9.7, -.7, .58, 37.55, CONCRETE, 12 if m.detail else 8, cap=PALE)
    m.box(10.3, -9.3, -.7, .6, 1.1, 37.5, CONCRETE, bottom=False)

    # Setback terrace. Planting follows the curved front.
    guard(m, -9.9, 2.6, low_edge, 36, 5*k, False, False)
    guard(m, 4.4, 9.3, low_edge, 36, 2*k, False, False)
    for a, b in ((-8.8, -4.4), (-2.5, 2.2), (4.7, 9)):
        parts = stops(a, b, 3*k)
        for p, q in zip(parts, parts[1:]):
            x = (p+q)/2
            m.box(x, low_edge(x)+.62, 36, q-p, .5, 1.25, leaf("71824d"), bottom=False)

    # Upper seven floors turn the composition around.
    xs = stops(W, -3.5, 3*k)+stops(-3.5, E, 6*k)[1:]
    for i, z in enumerate(HIGH):
        if i:
            slab(m, xs, high_edge, -4, z, top=DECK if i == 7 else PALE)
        if i < 7:
            guard(m, -.6, 7.3, high_edge, z, 4*k)
            guard(m, -9.95, -8.3, high_edge, z, 1, west=False)
    bay(m, -10.02, -4.22, 6, lambda x: bow(x, -10.02, -4.22, -4.45, -5.4, .3), HIGH, 5)
    bay(m, -2.78, 9.9, 12, lambda x: bow(x, -2.78, 9.9, -5.35, -5.4, -1.05), HIGH, 13)
    m.box(-10.55, -5.05, 36, .62, 1.3, 21.3, CONCRETE, bottom=False)
    m.box(-10.13, -5, 36, .22, 1.1, 21.1, PALE, bottom=False)
    pier_pair(m, -3.5, -5.45, 36, 57.3)
    m.column(3.4, -5.1, 36, .62, 20.3, CONCRETE, 14 if m.detail else 8, cap=False)
    m.column(3.4, -5.75, 56.4, .42, .8, CONCRETE, 8, cap=PALE)
    m.box(10.25, -5.1, 36, .7, 1.3, 21.3, CONCRETE, bottom=False)
    guard(m, -10, -4.3, high_edge, 56.4, 2*k, False, False)
    guard(m, -2.7, 9.8, high_edge, 56.4, 4*k, False, False)

    # West window wall starts above the four-storey neighbour.
    side_wall(m, (W, -4.4), (W, -8.95), LOW[3], LOW[3:], 1, 2)
    side_wall(m, (W, N), (W, -4.4), LOW[3], LOW[3:]+HIGH[1:], 3, 4)
    # Party wall against the stepped building next door.
    m.quad((E, -8.8, -.7), (E, -4.4, -.7), (E, -4.4, 36), (E, -8.8, 36), CONCRETE)
    m.quad((E, -4.4, -.7), (E, N, -.7), (E, N, 56.4), (E, -4.4, 56.4), CONCRETE)

    # Rear wall and the shallow projecting stair and elevator core.
    levels = LOW+HIGH[1:]
    side_wall(m, (-4.1, N), (W, N), 7.7, levels, 2, 7)
    side_wall(m, (E, N), (7.17, N), 7.7, levels, 1, 9)
    core = [(-4.1, N), (7.17, N), (7.17, 11.05), (-4.1, 11.05)]
    m.prism(core, 7.7, 57.4, CONCRETE, cap="d0c8b9")
    w = m.wall(core[2], core[3])
    for s in (2.2, 9.05):
        w.panel(s, 8.3, 1.6, 47.4, SIDE, .05)
    for f, z in enumerate(levels[:-1]):
        w.panel(w.length/2, z-.24, w.length, .24, PALE, .1)
        if f % 5 == 1:
            w.panel(9.05 if f % 2 else 2.2, z+.7, 1.4, 1.75, LAMP, .085)
    roof(m)
