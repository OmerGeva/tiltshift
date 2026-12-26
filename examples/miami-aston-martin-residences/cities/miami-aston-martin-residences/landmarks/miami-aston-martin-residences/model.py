"""A sail over the mouth of the Miami River, floor by floor.

Each outline row is (height, west tip, east tip, south edge, north edge),
sampled at the same 13 stations between the tips. East and north are positive.
Below 57 m a neighbor hid the north east edge from the laser, so those rows
continue the flank measured above.
"""
from math import cos, hypot, pi
from random import Random
from art import (circle, clear_glass, glass, metal, pavers, rectangle, warm, water)

TOWER = [
    (13.5, -52.3, 48.8, [-14, -15.4, -18.6, -19.5, -18.8, -16.9, -13.4, -9.1, -4.7, -.4, 3.4, 6.6, 7.5],
     [2, 3.4, 6.7, 9.6, 12.5, 15.2, 16.9, 17.9, 18.3, 18.5, 18.3, 16.6, 15.6]),
    (30.1, -52.3, 51.6, [-14, -15.4, -18.7, -19.5, -18.8, -16.7, -12.9, -8.5, -3.8, .7, 4.7, 7.9, 9.1],
     [2, 3.5, 6.7, 9.7, 12.7, 15.4, 17.1, 17.9, 18.4, 18.6, 18.5, 17, 16.2]),
    (47, -52.3, 53.8, [-14, -15.5, -18.7, -19.5, -18.7, -16.6, -12.4, -7.8, -2.8, 1.8, 6.1, 9.5, 10.5],
     [2, 3.5, 6.8, 9.8, 12.8, 15.6, 17.1, 17.9, 18.4, 18.7, 18.6, 17.3, 16.6]),
    (57.3, -53, 54.6, [-12, -15.3, -18.7, -19.5, -18.7, -16.4, -12.5, -7.8, -2.9, 1.9, 6.2, 9.7, 10.8],
     [-1, 2.5, 6.7, 10, 12.9, 15.6, 17.2, 17.9, 18.4, 18.7, 18.7, 17.4, 16.8]),
    (80.7, -55, 56.1, [-11.6, -13.9, -18.4, -19.5, -18.8, -16.6, -12.7, -7.9, -2.8, 2.2, 6.8, 10.5, 11.4],
     [-1.9, 1.6, 5.9, 9.2, 12.5, 15.4, 17.2, 17.9, 18.5, 18.7, 18.7, 17.7, 17.2]),
    (110.9, -55.4, 56.6, [-11.6, -14.3, -18.3, -19.5, -18.9, -16.7, -12.7, -7.8, -2.7, 2.4, 7.1, 10.5, 11.6],
     [-1.4, 1.4, 5.7, 9, 12.4, 15.4, 17.2, 17.9, 18.4, 18.7, 18.8, 18.1, 17.2]),
    (141, -54.3, 55.4, [-10.8, -13.6, -18, -19.4, -18.9, -16.6, -12.8, -8, -3, 2, 6.5, 10, 10.9],
     [-1.8, 1.3, 5.9, 9.2, 12.6, 15.4, 17.1, 17.9, 18.4, 18.7, 18.7, 17.9, 16.8]),
    (157.8, -51.7, 53.9, [-9.5, -13.6, -18, -19.5, -18.8, -16.4, -12.6, -8, -3.1, 1.5, 5.8, 9.1, 10.1],
     [-.8, 1.9, 6.7, 9.9, 12.9, 15.6, 17.2, 17.9, 18.4, 18.7, 18.7, 17.5, 16.2]),
    (167.8, -47.9, 52.9, [-8, -14.2, -18.6, -19.4, -18.2, -15.9, -12.2, -7.7, -3, 1.4, 5.4, 8.7, 9.8],
     [1.5, 4, 8.2, 10.8, 13.5, 15.9, 17.3, 18, 18.4, 18.7, 18.7, 16.8, 15.7]),
    (174.8, -43.4, 52, [-7, -13.6, -18.7, -19.1, -17.6, -15.3, -11.6, -7.4, -3, 1.2, 5, 8.2, 9.8],
     [3, 5.2, 9.2, 11.8, 14.2, 16.2, 17.4, 18, 18.4, 18.7, 18.7, 16.7, 15.3]),
]
DECK = (183.7, -56.3, 50.7, [-9.2, -12.8, -18.1, -19.8, -19.5, -17.6, -13.9, -9.4, -4.5, -.1, 3.9, 7.4, 8.7],
        [-3, .3, 5.4, 8.8, 12.3, 15, 16.8, 17.6, 18.1, 18.4, 18.4, 16.4, 15.1])
SAIL = [
    (183.7, -10.5, 50.7, [-16, -15.8, -15, -13.5, -11.4, -9, -6, -2.9, .1, 3, 5.7, 8.4, 9.3],
     [16, 16.1, 16.4, 16.9, 17.3, 17.6, 18, 18.3, 18.4, 18.5, 17.9, 15.5, 14.3]),
    (197, -12.8, 48.3, [-15.6, -15.5, -14.7, -13.5, -11.7, -9.2, -6.4, -3.4, -.4, 2.4, 4.9, 7.5, 9.1],
     [14.6, 14.9, 15.5, 16.3, 16.8, 17.2, 17.5, 17.8, 18, 17.9, 17.4, 14.5, 13.5]),
    (209.8, -15.5, 45.2, [-15.3, -15.1, -14.7, -13.5, -11.8, -9.4, -6.7, -3.7, -.8, 1.9, 4.3, 6.7, 7.8],
     [13.1, 13.7, 14.3, 15.2, 15.8, 16.3, 16.7, 17, 17.2, 17.3, 16.7, 14, 12.8]),
    (223.3, -19.1, 41.7, [-14.9, -14.7, -14.1, -13.2, -11.6, -9.4, -6.7, -3.9, -1.1, 1.5, 3.7, 6.2, 7.3],
     [11.3, 11.8, 12.6, 13.7, 14.4, 14.9, 15.3, 15.6, 15.9, 15.9, 15.4, 13.1, 12]),
    (228.4, -20.7, 40.1, [-14.9, -14.8, -14.4, -13.4, -11.6, -9.4, -6.8, -4.1, -1.2, 1.4, 3.5, 5.9, 6.9],
     [10.9, 11.2, 12.1, 12.9, 13.7, 14.3, 14.6, 15, 15.3, 15.5, 15.2, 12.7, 11.8]),
]
CROWN = [
    (232.3, -16, 38.5, [-.1, -2.6, -6.6, -9.4, -9.9, -8.1, -5.8, -3.2, -.6, 1.6, 3.6, 5.9, 7.2],
     [4.3, 6.2, 10, 12.7, 13.5, 13.9, 14.3, 14.5, 14.7, 14.8, 14.4, 12.1, 11]),
    (236, -14.9, 36.4, [-.5, -2.7, -6.1, -8.8, -9.5, -7.8, -5.5, -3.1, -.7, 1.4, 3.1, 5.5, 6.5],
     [4.3, 6.2, 9.8, 12.3, 13, 13.4, 13.8, 14.1, 14.3, 14.4, 13.9, 11.7, 10.8]),
    (239.6, -13.5, 33.9, [.1, -2.3, -5.6, -7.9, -8.3, -7.1, -5, -2.8, -.7, 1.3, 2.9, 5.1, 6.2],
     [4.4, 6.2, 9.4, 11.6, 12.4, 12.8, 13.1, 13.4, 13.6, 13.7, 13.1, 10.9, 10.1]),
    (243.4, -10.5, 30.9, [-2.4, -3.2, -5.4, -7.2, -7.3, -6, -4.2, -2.3, -.4, 1.3, 2.8, 4.8, 5.9],
     [6.9, 7.6, 9.8, 11.3, 11.8, 12.1, 12.3, 12.6, 12.8, 12.9, 12.1, 10, 9.3]),
]
# Tops of the balcony slabs. Typical storey 3.35 m, taller in the upper sail.
FLOORS = ([13.5, 16.8, 20.1, 23.5, 26.8, 30.1, 33.5, 36.8, 40.2, 43.5, 47, 50.6] +
          [round(53.9+3.351*i, 2) for i in range(36)] + [174.8])
UPPER = [188.5, 192.8, 197, 201.3, 205.6, 209.8, 214.1, 218.3, 223.3, 228.4]

PODIUM = [(-61.5, -34.6), (-9.5, -16.7), (-9, 17.4), (-63, 15.5)]
PLACE = dict(name="Aston Martin Residences", at=[-80.18820888, 25.77067973], angle=0,
             group="attraction", view=[-4, 0, 108, 17.3, 60, 34], detail=60,
             replace=[PODIUM, [(-9.5, -16.7), (6, -11.8), (24, -4.8), (42, 3), (52, 8.6),
                               (53.5, 12), (50, 16.5), (30, 18.4), (-9, 17.4)]],
             lot=dict(ground=[(-63.2, 16.8), (-61.7, -36.2), (-8.5, -18), (7, -13), (25, -6), (43, 1.7),
                              (55, 7.6), (56.6, 11.6), (55, 17), (49, 19.9), (30, 19.8), (-9, 18.7)],
                      surface="plaza"))

WHITE = "dfe1dd"
EDGE = "eceeea"
DARK = metal("23282d")
CHARCOAL = metal("3b4248")
PANE = glass("6d92a5")
DRUM = glass("6a9ab0")
DEEP = glass("35505f")
FIN = "8f918e"
STONE = "d6d2c8"
LIT = [warm("8b9698"), warm("7e9099")]

STATIONS = [(1-cos(pi*i/12))/2 for i in range(13)]
STATIONS[0], STATIONS[-1] = .004, .992
# Glass sits behind the balconies on both long sides, flush at the ends.
BALCONY = [.35, .35, .5, 1.75, 1.85, .95, 1.75, 1.85, 1, 1.75, 1.5, .4, .35]


def ring(rows, z, inset=0, every=1):
    """The outline at one height, counterclockwise from the south west."""
    a = b = rows[0]
    for a, b in zip(rows, rows[1:]):
        if z <= b[0]:
            break
    t = min(1, max(0, (z-a[0])/(b[0]-a[0]))) if b is not a else 0

    def mix(p, q):
        return p+(q-p)*t
    w, e = mix(a[1], b[1]), mix(a[2], b[2])
    at = [w+(e-w)*u for u in STATIONS]
    south = [(x, mix(p, q)) for x, p, q in zip(at, a[3], b[3])]
    north = [(x, mix(p, q)) for x, p, q in zip(at, a[4], b[4])]
    depth = [inset]*13 if isinstance(inset, (int, float)) else inset
    if every > 1:
        south, north, depth = south[::every], north[::every], depth[::every]
    path, depth = south+north[::-1], depth+depth[::-1]
    return shrink(path, depth) if any(depth) else path


def shrink(path, depth):
    out, n = [], len(path)
    for i, (x, y) in enumerate(path):
        (a, b), (c, d) = path[i-1], path[(i+1) % n]
        p, q = hypot(x-a, y-b), hypot(c-x, d-y)
        u, v = (x-a)/p+(c-x)/q, (y-b)/p+(d-y)/q
        k = hypot(u, v)
        # Bisector, stretched a little at sharp corners.
        r = depth[i]*min(1.5, 2/k)
        out.append((x-v/k*r, y+u/k*r))
    return out


def loft(m, low, z, high, top, tint, skip=()):
    n = len(low)
    for i in range(n):
        if i not in skip:
            j = (i+1) % n
            m.quad((*low[i], z), (*low[j], z), (*high[j], top), (*high[i], top),
                   tint(i) if callable(tint) else tint)


def shelf(m, outer, inner, z, tint, skip=()):
    loft(m, outer, z, inner, z, tint, skip)


def hidden(path, z):
    """Edges buried inside the podium."""
    if z > 47.2:
        return ()
    n = len(path)
    return {i for i in range(n) if path[i][0] < -8 and path[(i+1) % n][0] < -8}


def rooms(m, rows, floors, depth, every, seed, rate):
    """The same occupied rooms at each level of detail, a few per floor."""
    pick = Random(seed)
    edges = 25
    for z, up in floors:
        fine = ring(rows, z+1.35, depth)
        gone = hidden(fine, z)
        coarse = ring(rows, z+1.35, .12, every) if every > 1 else fine
        for i in range(edges):
            chance, t, tone = pick.random(), .25+.5*pick.random(), pick.randrange(2)
            if chance > rate or i in gone or i == 12:
                continue
            a, b = fine[i], fine[i+1]
            span = hypot(b[0]-a[0], b[1]-a[1])
            w = min(3.1, span*.48)
            x, y = a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t
            if every > 1:   # Move the room out to the simplified wall.
                k = min(i//2, 5) if i < 12 else 7+min((i-13)//2, 5)
                a, b = coarse[k], coarse[(k+1) % len(coarse)]
                span = hypot(b[0]-a[0], b[1]-a[1])
                s = ((x-a[0])*(b[0]-a[0])+(y-a[1])*(b[1]-a[1]))/span
                s = min(span-w/2-.1, max(w/2+.1, s))
                x, y = a[0]+(b[0]-a[0])*s/span, a[1]+(b[1]-a[1])*s/span
            u, v = (b[0]-a[0])/span, (b[1]-a[1])/span
            x, y = x+v*.13, y-u*.13
            p, q = (x-u*w/2, y-v*w/2), (x+u*w/2, y+v*w/2)
            m.quad((*p, z+.2), (*q, z+.2), (*q, up-.65), (*p, up-.65), LIT[tone])


def storeys(m, rows, slabs, base, top, seed, rate, every):
    depth = BALCONY if m.detail else .12
    cuts = sorted({base, top} | {r[0] for r in rows if base < r[0] < top})
    n = 26 if every == 1 else 14
    for a, b in zip(cuts, cuts[1:]):
        low, high = ring(rows, a, depth, every), ring(rows, b, depth, every)
        ends = {0, 1, n-3, n-2, n-1}
        loft(m, low, a, high, b, lambda i: DRUM if i in ends else PANE, hidden(low, b))
    for z in slabs:
        out = ring(rows, z, 0, every)
        gone = hidden(out, z)
        loft(m, out, z-(.6 if m.detail else 1.1), out, z, EDGE, gone)
        if m.detail:
            shelf(m, out, ring(rows, z, [d+.15 for d in BALCONY]), z, WHITE, gone)
    levels = sorted([base]+[z for z in slabs if base < z < top]+[top])
    rooms(m, rows, list(zip(levels, levels[1:])), BALCONY, every, seed, rate)
    if m.detail:
        fins(m, rows, cuts)


def fins(m, rows, cuts):
    """Party walls between balconies, continuous from the podium to the deck."""
    for a, b in zip(cuts, cuts[1:]):
        rings = [(ring(rows, z, .22), ring(rows, z, 2), z) for z in (a, b)]
        for i in (3, 4, 5, 6, 7, 8, 9, 10, 16, 17, 18, 19, 20, 21, 22):
            (o, n, _), (p, r, _) = rings
            if a < 47 and o[i][0] < -8:
                continue
            m.quad((*o[i], a), (*n[i], a), (*r[i], b), (*p[i], b), FIN)
            m.quad((*n[i], a), (*o[i], a), (*p[i], b), (*r[i], b), FIN)


def lobby(m, every):
    """River side open under the overhang. Street side close to the upper wall."""
    base = ring(TOWER, 13.5, 0, every)
    south = [3, 5, 8, 8, 8, 8, 8, 7.5, 7, 5.5, 3.5, 2, 2]
    core = shrink(base, south[::every]+[2]*7+[1.5]*6 if every == 1 else south[::every]+[2]*7)
    loft(m, core, 0, core, 7.4, DEEP)
    loft(m, base, 7.2, base, 8.2, STONE, hidden(base, 0))
    skin = shrink(base, [.45]*len(base))
    loft(m, skin, 8.2, skin, 13.1, PANE, hidden(base, 0))
    out = shrink(base, [-.4]*len(base))
    loft(m, out, 9.5, out, 10.1, EDGE, hidden(base, 0))
    if m.detail:
        shelf(m, out, skin, 10.1, WHITE, hidden(base, 0))
    m.prism([(-61.5, -25.5), (-9.5, -8.5), (-9.5, 16.5), (-62.3, 14.8)], 0, 8.2, DEEP, cap=False)
    if m.detail:
        posts = [p for i, p in enumerate(shrink(ring(TOWER, 13.5), [1.5]*26)) if p[0] > -8]
        face = m.wall(*shrink(PODIUM, [1.3]*4)[:2])
        posts += [face.xy(face.length*(i+.15)/6) for i in range(6)]
        for x, y in posts:
            m.column(x, y, 0, .62, 8, STONE, 8, cap=False)
    for x, y in ((-50, 18), (-30, 19), (-10, 19.5), (18, 19.6), (-48, -29), (-24, -20.5), (6, -10.5), (32, -1)):
        m.light(x, y, 3.4, 7.5, "ffd29a")


def podium(m):
    m.prism(PODIUM, 8.2, 47.4, CHARCOAL, cap=pavers("c9c5ba"))
    south, _, north, west = m.walls(PODIUM)
    pick = Random(41)
    # Blue glass, stepped white balconies, then dark louvres toward the river mouth.
    south.panel(10.4, 9.3, 19.6, 37, PANE, .12)
    south.panel(30.2, 9.3, 20, 37, STONE, .12)
    south.panel(47.2, 9.3, 14, 37, glass("2c3338"), .12)
    west.panel(45.7, 9.3, 8.2, 37, PANE, .12)
    for f in range(11):
        z = 9.4+f*3.35
        for i in range(5):
            if pick.random() < .3:
                south.panel(2.6+i*3.9, z+.35, 3, 2.4, LIT[f % 2], .2)
        south.panel(30.2, z+3.35-.42, 19.8, .42, EDGE, .34)
        if m.detail:
            # Triangular balcony, deep at the west and running out at the east.
            y = z+3.3
            a, b, c = south.pt(21, y, .4), south.pt(38.4, y, .4), south.pt(21, y, 3.1)
            d, e, g = (south.pt(21, y-.5, .4), south.pt(38.4, y-.5, .4), south.pt(21, y-.5, 3.1))
            m.tri(a, c, b, WHITE)
            m.quad(g, e, b, c, EDGE)
            m.quad(d, g, c, a, EDGE)
            south.panel(10.4, z+3.1, 19.6, .22, metal("8fa4af"), .2)
        if m.detail or f % 2 == 0:
            south.panel(29.5, z+.3, 9, 2.35, DEEP, .3)
        if pick.random() < .45:
            south.panel(27+pick.random()*5, z+.4, 2.9, 2.2, LIT[1], .38)
    if m.detail:
        for i in range(25):
            south.panel(47.2, 10+i*1.45, 13.6, .5, metal("596269"), .3)
        for i in range(19):
            north.panel(28, 10+i*1.95, 47, .55, metal("667077"), .2)
        for i in range(13):
            west.panel(2.2+i*3.2, 9.3, .22, 37, metal("596269"), .16)
        for s in (5.8, 10.6, 15.5):
            south.panel(s, 9.3, .16, 37, metal("8fa4af"), .22)
    # The black picture frame on the river side, carried round as a parapet.
    south.box(47.2+7.5, 8.2, 1.3, 1.9, 40.1, DARK, .3)
    south.box(27.4, 46.2, 55.2, 1.9, 2.1, DARK, .3)
    south.box(27.4, 8.1, 55.2, 1.5, 1, STONE, .2)
    north.box(27, 46.5, 54.4, .8, 1.8, DARK, 0)
    west.box(25, 46.5, 50.6, .8, 1.8, DARK, 0)
    north.box(27, 8.1, 54.4, .8, .9, STONE, .1)
    west.box(25, 8.1, 50.2, .8, .9, STONE, .1)
    # Terrace pavilion and planted west edge.
    pavilion = [(-59.3, -30.4), (-46.7, -25.9), (-45, -20.6), (-50, -15.9), (-58.6, -15.9)]
    m.prism(pavilion, 47.4, 50.35, DEEP, cap=False)
    m.prism(shrink(pavilion, [-.35]*5), 50.1, 50.55, EDGE)
    m.box(-59.8, .5, 47.4, 3.4, 28, .7, "758f62", bottom=False)
    m.box(-52.5, 12.6, 47.4, 11, 3, .7, "758f62", bottom=False)
    for x, y, h in ((-59.6, -10, 4.6), (-59.8, -2, 5.6), (-60, 6, 4.8), (-57, 12.6, 5.8), (-50, 12.8, 4.4)):
        m.tree(x, y, 47.9, h, "palm")
    m.light(-52, -8, 48.6, 6, "ffd29a")


def halo(m, every):
    """The dark dish that carries the pool deck out past the tapering drum."""
    low, rim = ring(TOWER, 174.8, .5, every), ring([DECK], 183.7, 0, every)
    n = len(low)
    west = {i for i in range(n) if rim[i][0] < -3 and rim[(i+1) % n][0] < -3} | {n-1}
    east = set(range(n))-west
    loft(m, low, 174.8, low, 178.6, DRUM)
    loft(m, low, 178.6, rim, 182.5, DARK, east)
    loft(m, rim, 182.5, rim, 184.4, DARK, east)
    loft(m, low, 178.6, shrink(rim, [.5]*n), 183.2, PANE, west)
    for z in (178.6, 183.7):
        path = [((a*(183.7-z)+c*(z-178.6))/5.1, (b*(183.7-z)+d*(z-178.6))/5.1)
                for (a, b), (c, d) in zip(ring(TOWER, 174.8, 0, every), rim)]
        loft(m, path, z-.5, path, z, EDGE, west)
        if m.detail:
            shelf(m, path, shrink(path, [1.6]*n), z, WHITE, west)
    lip = shrink(rim, [.7]*n)
    shelf(m, rim, lip, 184.4, DARK, east)
    loft(m, lip[::-1], 183.7, lip[::-1], 184.4, STONE)
    m.cap(rim, 183.7, pavers("d3cdbf"))
    # Glow of the spa floor just under the dish, broken into rooms.
    for i in list(range(1, 4 if every > 1 else 7)):
        a, b = low[i], low[i+1]
        for t in (.22, .68):
            s = hypot(b[0]-a[0], b[1]-a[1])
            u, v = (b[0]-a[0])/s, (b[1]-a[1])/s
            x, y, w = a[0]+(b[0]-a[0])*t+v*.14, a[1]+(b[1]-a[1])*t-u*.14, min(3, s*.2)
            m.quad((x-u*w, y-v*w, 175.3), (x+u*w, y+v*w, 175.3),
                   (x+u*w, y+v*w, 178), (x-u*w, y-v*w, 178), LIT[0])
    pool = [(-38, -17), (-21, -14.7), (-21, -5.8), (-38, -11.7)]
    m.cap(shrink(pool, [-.7]*4), 183.78, WHITE)
    m.cap(pool, 183.86, water("52c4d8"))
    m.prism([(-46.3, -5.7), (-23.5, 2.1), (-23.5, 12.6), (-47.5, 3.6)], 183.7, 184.5, pavers("ded8ca"))
    for x, y, w, d, h in ((-43, 3.2, 4.2, 3, 2.4), (-36.5, 5.4, 4.4, 3, 2.4), (-29.5, 8, 4.4, 3, 2.4),
                          (-18.6, 7.6, 6.2, 5, 3.4)):
        base = 184.5 if x < -24 else 183.7
        m.box(x, y, base, w, d, h, WHITE, .34, bottom=False)
    m.prism([(-52.5, -10.5), (-46.5, -14.8), (-43.6, -11.2), (-50.2, -5.6)], 183.7, 184.6, "6f8c5e")
    if m.detail:
        for x, y, h in ((-50.4, -9, 3.2), (-46.4, -12.6, 3.8), (-48.6, -8, 3)):
            m.tree(x, y, 184.5, h, "palm")
        for i in range(6):
            m.box(-39+i*2.9, -8.6+i*1, 183.7, .8, 2, .4, EDGE, .34, bottom=False)
    for x, y in ((-40, 0), (-28, 3), (-16, -9), (-45, -8)):
        m.light(x, y, 185.2, 4.6, "ffc988")


def sail(m, every):
    """Slabs that lean west over the pool, trimmed by one black diagonal."""
    storeys(m, SAIL, UPPER[:-1], 183.7, 228, 97, .1, every)
    top = ring(SAIL, 228.4, 0, every)
    n = len(top)
    if m.detail:
        # Deep west terraces. Each slab reaches past recessed living rooms.
        for z in UPPER[:-1]:
            o = ring(SAIL, z)
            for t in (.33, .66):
                x, y = o[0][0]+.5, o[0][1]+(o[-1][1]-o[0][1])*t
                m.box(x, y, z, .9, .25, 3.1, STONE, bottom=False)
    skip = {n-1, 0} if every == 1 else {n-1}
    loft(m, top, 227.9, top, 228.4, EDGE, skip)
    m.cap(top, 228.4, pavers("d3cdbf"))
    # Fascia across the west edge and the diagonal down its south corner.
    a, b = top[0], top[-1]
    face = m.wall(b, a)
    face.box(face.length/2, 226.9, face.length+.5, .9, 1.8, DARK, .1)
    side = m.wall(top[0], top[1])
    side.box(side.length/2+(1.5 if every == 1 else .2), 226.9, 4.4, .7, 1.8, DARK, .1)
    foot = [(r[1], r[3][0], r[0]) for r in SAIL]
    for p, q in zip(foot, foot[1:]):
        m.beam((p[0]+.5, p[1]-.1, p[2]-.6), (q[0]+.5, q[1]-.1, q[2]-.6), .85, DARK, 4)


def crown(m, every):
    below = 228.4
    screen = metal("bcc6ca")
    for k, row in enumerate(CROWN):
        path = ring([row], row[0], 0, every)
        wall = shrink(path, [.75]*len(path))
        loft(m, wall, below, wall, row[0]-.45, PANE if k == 0 else screen)
        loft(m, path, row[0]-.45, path, row[0], EDGE)
        m.cap(path, row[0], WHITE if k < 3 else pavers("c4c6c2"))
        if m.detail and k:
            # Vertical ribs on the pale screens.
            for face in m.walls(wall):
                count = max(1, round(face.length/2.6))
                for i in range(count):
                    face.panel(face.length*(i+.5)/count, below, .34, row[0]-.45-below, metal("8d999f"), .1)
        below = row[0]
    # Louvred plant well, with two broad condenser fans.
    well = [(12, -.6), (23.4, 3.8), (21, 11), (10, 7.4)]
    m.prism(well, 243.4, 243.75, metal("697278"), cap=metal("454d53"))
    for x, y in ((13.8, 4), (19.4, 6)):
        m.column(x, y, 243.75, 2, .8, metal("aab1b3"), 12 if m.detail else 8, cap=metal("2f363b"))
    # Open drum of posts below the landing disc. The disc carries no markings.
    x, y = -3.1, 2.1
    m.column(x, y, 243.4, 3.6, 3.9, DEEP, 12, cap=False)
    for a, b in circle(x, y, 6.6, 8 if m.detail else 5, .2):
        m.box(a, b, 243.4, .7, .7, 3.9, WHITE, top=False, bottom=False)
    n = 32 if m.detail else 18
    m.column(x, y, 247.25, 8.35, .3, EDGE, n, 8.75, cap=False)
    m.column(x, y, 247.55, 8.75, .35, EDGE, n, cap=pavers("bfc3c1"))
    if m.detail:
        outer, inner = circle(x, y, 7.6, n), circle(x, y, 7.2, n)
        shelf(m, outer, inner, 247.96, WHITE)
        glassy = shrink(ring(SAIL, 228.4), [.4]*26)
        loft(m, glassy, 228.4, glassy, 229.5, clear_glass("b8dbe2"), range(3, 24))


def build(m):
    every = 1 if m.detail else 2
    lobby(m, every)
    podium(m)
    storeys(m, TOWER, FLOORS, 13, 174.8, 300, .12, every)
    halo(m, every)
    sail(m, every)
    crown(m, every)
