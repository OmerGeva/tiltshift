"""The Superdome: a white shallow dome above a bronze hourglass drum.

Radii and levels come from the 2021 USGS lidar returns, about one drum axis.
The bowed square base has its corners on the local diagonals. The roof is
closed, so the field, bowl and tiers inside cannot be seen from the map.
"""
from math import cos, pi, sin, tau
from art import brass, edges, glass, metal, pavers, warm, washed, window

PLACE = dict(name="Caesars Superdome", at=[-90.0811001, 29.951045], angle=-23.2,
             group="arena", view=[6, 2, 30, 16.75, 63, 152], anchor=[0, 0, 85],
             detail=190, replace=[], clear=[[0, 0, 250, 250]])

BRONZE = [brass(c) for c in ("c3b294", "cbba9c", "bcab8e", "c7b698")]
BASE = [metal(c) for c in ("b5a07e", "bba685", "b09b79")]
SHADE = [washed(c) for c in ("ab926a", "b49a70", "a58c65", "b0966d")]
SEAM = metal("8a7658")
WHITE = "e8eae7"
CONCRETE = "bdb5a7"
DARK = glass("2b3238")
DECK = 7.8       # walk-around terrace
LEDGE = 19.0     # roof of the bowed square base
SKIN = 11.4      # underside of the metal base, above the gates

# Base radius every 3 degrees from a corner to the middle of a side.
BOW = [137.6, 135.5, 133.2, 131.2, 129.2, 127.6, 126.1, 124.7,
       123.5, 122.3, 121.1, 120.2, 119.6, 119.2, 118.9, 118.9]
# Below the waist the wall is measured. Between 35.5 and 50.9 m it is hidden
# from above by its own overhang and eased between the two surveyed ends.
LOWER = [(117.05, 19), (108.7, 30.5), (107.25, 32.5), (106.3, 34.6)]
UPPER = [(105.8, 37), (106.2, 39.6), (107.5, 42.4), (109.6, 45.9), (111.5, 48.7), (113, 50.9)]
DOME = [(105.4, 49.95), (98.5, 55.2), (91.5, 59.4), (84.5, 63.2), (77.5, 66.65),
        (70.5, 69.75), (63.5, 72.45), (56.5, 74.85), (49.5, 77), (42.5, 78.75),
        (35.5, 80.3), (28.5, 81.5), (21.5, 82.5), (14.5, 83.25), (7.5, 83.6), (0, 83.8)]


def polar(r, a, z):
    return r*cos(a), r*sin(a), z


def bow(a):
    d = abs((a*180/pi) % 90-45)/3
    i = min(14, int(d))
    return BOW[i]+(BOW[i+1]-BOW[i])*(d-i)


def outline(n, inset=0):
    return [polar(bow(tau*i/n)-inset, tau*i/n, 0)[:2] for i in range(n)]


def drum(m, n):
    """Each of 96 bays curves in at the waist and out again to the eave."""
    profile = LOWER+UPPER if m.detail else [LOWER[0], LOWER[1], LOWER[3], UPPER[1], UPPER[3], UPPER[5]]
    for i in range(n):
        a, b = tau*i/n, tau*(i+1)/n
        tone = (i*7+i//5) % 4
        for (r, z), (s, t) in zip(profile, profile[1:]):
            m.quad(polar(r, a, z), polar(r, b, z), polar(s, b, t), polar(s, a, t),
                   BRONZE[tone] if t < 35 else SHADE[tone])
            if m.detail:
                h = .075/r
                m.quad(polar(r+.05, a-h, z), polar(r+.05, a+h, z),
                       polar(s+.05, a+h, t), polar(s+.05, a-h, t), SEAM)


def slot(m, n, bay, count, z, h, lit=()):
    """A run of dark openings lying in the sloped lower wall."""
    def radius(q):
        for (r, y), (s, t) in zip(LOWER, LOWER[1:]):
            if y <= q <= t:
                return r+(s-r)*(q-y)/(t-y)
    for i in range(bay, bay+count):
        ends = [tau*i/96, tau*(i+1)/96]
        # Stay on the coarser facet when the drum has 48 sides.
        a0 = tau*int(i*n/96)/n
        a1 = a0+tau/n
        def at(a, q):
            t = sin(a-a0)/(sin(a-a0)+sin(a1-a))
            r = radius(q)+.14
            p, o = polar(r, a0, q), polar(r, a1, q)
            return tuple(u+(v-u)*t for u, v in zip(p, o))
        k = .004
        a, b = ends[0]+k, ends[1]-k
        m.quad(at(a, z), at(b, z), at(b, z+h), at(a, z+h), DARK)
        if i in lit:
            c = a+(b-a)*.36
            m.quad(*[tuple(v+w for v, w in zip(at(t, q), polar(.08, a, .03)))
                     for t, q in ((a, z+.2), (c, z+.2), (c, z+h-.2), (a, z+h-.2))], window("d9b06f"))


def roof(m, n):
    # Eave, gutter and dome springing, in section from the outside.
    m.lathe(0, 0, [(113, 50.9), (112.9, 51.35), (110.7, 51.0)], "d8d3c6", n)
    m.lathe(0, 0, [(110.7, 51.0), (109.2, 46.4), (106, 45.7)], "a9a89f", n)
    m.lathe(0, 0, [(106, 45.7), DOME[0]], "d5d6d1", n)
    steps = DOME if m.detail else DOME[::3]
    m.lathe(0, 0, steps, WHITE, n)
    if not m.detail:
        return
    for i in range(0, 96, 2):
        # Splice frames across the drainage channel.
        a = tau*(i+.5)/96
        h = .17/108
        p, q = polar(105.7, a, 49.2), polar(110.5, a, 50.4)
        m.quad(polar(105.7, a-h, 49.2), polar(110.5, a-h, 50.4), polar(110.5, a+h, 50.4),
               polar(105.7, a+h, 49.2), "e6e5de")
    for degrees in (33.2, 145.2, 213.2, 324.2):
        # The survey shows the channel decked over at four stations.
        a = degrees*pi/180
        m.box(*polar(107.2, a, 45.8), 3.6, 7.4, 2.8, "d9d8d1", a, bottom=False)


def base(m, n):
    outer = outline(n)
    inner = outline(n, 2.8)
    m.cap(outer, LEDGE, "8f918d")
    for i, (a, b) in enumerate(edges(outer)):
        tint = BASE[(i*5+i//7) % 3]
        m.quad((*a, SKIN), (*b, SKIN), (*b, 19.75), (*a, 19.75), tint)
    # Thin parapet, soffit and the recessed line of gates.
    rim = outline(n, .55)
    for (a, b), (c, d) in zip(edges(outer), edges(rim)):
        m.quad((*a, 19.75), (*b, 19.75), (*d, 19.75), (*c, 19.75), "cfc3aa")
        m.quad((*d, LEDGE), (*c, LEDGE), (*c, 19.75), (*d, 19.75), "a9a08d")
    for (a, b), (c, d) in zip(edges(outer), edges(inner)):
        m.quad((*b, SKIN), (*a, SKIN), (*c, SKIN), (*d, SKIN), "80786b")
    m.sides(inner, DECK, inner, SKIN, "655e54")
    for i in range(96):
        a, b = tau*i/96, tau*(i+1)/96
        near = min((i-12) % 24, (12-i) % 24)      # bays from a corner
        gate = near <= 3 or i % 24 in (0, 23)
        if not gate and not m.detail:
            continue
        ring = outline(n, 2.8)
        k = int(i*n/96)
        w = m.wall(ring[k], ring[(k+1) % n])
        span = w.length*n/96
        s = span*(.5+(i % (96//n)))
        if gate:
            w.panel(s, DECK+.05, span*.86, 2.9, DARK, .06)
            on = (i*5+i//24) % 4 == 0
            for j in range(4 if m.detail else 2):
                q = s+span*.86*((j+.5)/(4 if m.detail else 2)-.5)
                if on and j % 2 == 0:
                    w.panel(q, DECK+.12, 1.15, 2.35, warm("c79a5c"), .1)
                if m.detail:
                    w.panel(q+.72, DECK+.05, .12, 2.9, SEAM, .13)
        elif i % 4 == 1:
            w.panel(s, DECK+.05, 2.2, 2.4, "4a4640", .06)
    if m.detail:
        for i, p in enumerate(outer):
            a = tau*i/n
            h = .07/bow(a)
            r = bow(a)+.05
            m.quad(polar(r, a-h, SKIN), polar(r, a+h, SKIN), polar(r, a+h, 19.75), polar(r, a-h, 19.75), SEAM)
            if i % 4 == 0:
                x, y, _ = polar(bow(a)-1.3, a, 0)
                m.box(x, y, DECK, .7, .7, SKIN-DECK, CONCRETE, a, top=False, bottom=False)
        # Louvres and the long ribbon window in the vertical base.
        walls = m.walls(outer)
        for i in (3, 4, 27, 28, 51, 52, 75, 76):
            walls[i].panel(walls[i].length/2, 13.1, walls[i].length*.82, 3.7, "6e6250", .09)
            for j in range(5):
                walls[i].panel(walls[i].length/2, 13.4+j*.7, walls[i].length*.8, .16, "95866b", .12)
        for i in (17, 18, 19, 41, 42, 43, 65, 66, 67, 89, 90, 91):
            walls[i].panel(walls[i].length/2, 15.5, walls[i].length*.94, .9, DARK, .09)
    # Air handlers, seen on all four corner roofs in the survey.
    for q in range(4):
        t = q*pi/2
        for r, d, w, l, h in ((127.5, 45, 5.2, 7.5, 2.5), (125.5, 38.5, 4, 5.5, 2.1), (125.5, 52, 4, 5.5, 2.3),
                              (121.6, 45, 2.6, 4, 1.5), (121.6, 32, 2.4, 3.6, 1.4), (121.4, 58.5, 2.4, 3.6, 1.5)):
            if not m.detail and r < 125:
                continue
            a = t+d*pi/180
            m.box(*polar(r, a, LEDGE), w, l, h, "c9cbc7", a, bottom=False)


def terrace(m):
    """The raised plaza at gate level, with its two broad ways down."""
    paving = pavers("b7a590")
    ring = [(-126, -128), (128, -128), (128, -45), (141, -42), (153, -33), (160, -21),
            (172, -21), (172, 21), (160, 23), (150, 32), (141, 42), (128, 45), (128, 128.5),
            (26, 128.5), (-22, 128.5), (-126, 128.5), (-126, 48), (-138.5, 48),
            (-138.5, -34), (-126, -34)]
    m.prism(ring, -1.2, DECK, CONCRETE, paving)
    for i, w in enumerate(m.walls(ring)):
        if i in (6, 13):       # head of the steps, head of the ramp
            continue
        m.box(*w.xy(w.length/2, -.2), DECK, w.length, .36, .85, "cdc5b6", w.angle, bottom=False)
        if w.length > 60:
            count = round(w.length/8.6)
            if m.detail:
                w.row(count, .7, 2.3, 6.5, "565653", 2, .08)
                w.row(count, 4.2, 2, 6.5, "565653", 2, .08)
            else:
                w.panel(w.length/2, .7, w.length-5, 2.3, "74726d", .08)
                w.panel(w.length/2, 4.2, w.length-5, 2, "74726d", .08)

    # Two flights east, separated by the measured landing at five metres.
    def flight(x, y, high, low, count):
        for j in range(count):
            u = x+(y-x)*j/count
            z = high-(high-low)*(j+1)/count
            m.box((u+(y-x)/count/2), 0, -1.2, (y-x)/count, 36, z+1.2, "c9c1b2", bottom=False)
    flight(172, 178, DECK, 5, 12 if m.detail else 3)
    m.box(186, 0, -1.2, 16, 36, 6.2, CONCRETE, top=paving, bottom=False)
    flight(194, 209, 5, .1, 20 if m.detail else 5)
    for y in (-19.5, 19.5):
        m.box(183, y, -1.2, 22, 3, 8.9, CONCRETE, bottom=False)
        m.prism([(194, y-1.5), (209, y-1.5), (209, y+1.5), (194, y+1.5)], -1.2, 1, CONCRETE)
    if m.detail:
        for y in (-9, 0, 9):
            m.rail([(172, y, 8.75), (178, y, 5.95), (194, y, 5.95), (209, y, 1.05)], .06, "737a7d", 4)

    # North approach, then ramps falling both ways beside the avenue.
    def slope(a, b, c, d, z0, z1, span=False):
        """Ruled deck: edge a-b at z0, edge c-d at z1. A span is open below."""
        m.quad((*a, z0), (*b, z0), (*c, z1), (*d, z1), paving)
        if span:
            m.quad((*b, z0-.6), (*a, z0-.6), (*d, z1-.6), (*c, z1-.6), "928c82")
        for p, q, u, v in ((b, c, z0, z1), (d, a, z1, z0)):
            low = (u-.6, v-.6) if span else (-1.2, -1.2)
            m.quad((*p, low[0]), (*q, low[1]), (*q, v+.85), (*p, u+.85), CONCRETE)
            m.quad((*q, low[1]), (*p, low[0]), (*p, u+.85), (*q, v+.85), CONCRETE)
    # Streets in the Census map pass below the higher spans.
    slope((-22, 128.5), (26, 128.5), (26, 152), (-22, 152), DECK, 6.1, True)
    for way in (-1, 1):
        pair = ((152, 165) if way < 0 else (165, 152))
        def edge(d):
            return [(2+way*d, v) for v in pair]
        reach = 30 if way < 0 else 20
        level = 6.1-reach*6/62
        near, mid, end = edge(0), edge(reach), edge(62)
        slope(*near, *mid[::-1], 6.1, level, True)
        slope(*mid, *end[::-1], level, .1)
        a, b = mid
        m.quad((*b, -1.2), (*a, -1.2), (*a, level), (*b, level), CONCRETE)
    if m.detail:
        # Eight small trees stand in the surveyed west planting line.
        for i in range(8):
            m.tree(-136, 34-i*9.4, DECK, 4.9)


def build(m):
    n = 96 if m.detail else 48
    terrace(m)
    base(m, n)
    drum(m, n)
    for q in range(4):
        slot(m, n, 24*q+1, 4, 28.9, 1.3, (24*q+2,) if q % 2 else ())
        slot(m, n, 24*q+8, 3, 28.9, 1.3, (24*q+9,) if q != 1 else ())
    roof(m, n)
    # Bronze walls are washed with gold from the ledge and from the waist.
    for i in range(48 if m.detail else 24):
        a = tau*(i+.5)/(48 if m.detail else 24)
        m.light(*polar(108.4, a, 38.5), 8.5 if m.detail else 11, "ffa938")
        if i % 2 == 0:
            m.light(*polar(117.6, a, 21), 7.5, "ffa93f")
            x, y, _ = polar(bow(a)+1.2, a, 0)
            m.light(x, y, DECK+.3, 6, "ffc98a")
