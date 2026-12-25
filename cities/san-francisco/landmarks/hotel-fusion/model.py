"""Hotel Fusion, 140 Ellis Street (1908), with its low Cyril Magnin wedge.

Metres. +X runs east along Ellis Street, +Y runs north into the block. Heights
are survey elevations less 15.8 m, the map's ground at the origin. Plan, roof
levels, parapet rhythm and the larger rooftop pieces are measured. Window
sizes, storefronts and trim are original estimates. See source.json.
"""
from art import Wall, glass, metal, standing_seam, warm, washed, window

S, W, E, E2, N = -24.0, -7.4, 14.45, 16.15, 18.45
WING_S, WING_N, BACK = 17.6, 24.3, 23.1
TALL = [(W, S), (E, S), (E, 13.5), (E2, 13.5), (E2, N), (3.0, N), (3.0, BACK),
        (-7.0, BACK), (-7.0, WING_N), (-15.5, WING_N), (-15.7, WING_S), (W, WING_S)]
# Street line of the low wedge, from north to south.
BEND = [(-15.2, WING_S), (-14.5, 12.5), (-14.2, 8), (-13.3, 2.5), (-12.45, -2),
        (-11.4, -7), (-10.35, -12), (-9.2, -18), (-7.9, S)]
WELLS = [(-.4, 4.9, 4.6, 11.4), (-.4, -10.6, 4.6, -6.6)]

PLACE = dict(
    name='Hotel Fusion', at=[-122.4085361, 37.7857282], angle=9.3,
    group='building', order=97, anchor=[3, -4, 21], detail=52,
    view=[-1, -4, 8, 19.15, 44, 14],
    replace=[[(-7.6, -23.7), (14.2, -23.7), (14.2, 13.7), (15.9, 13.7), (15.9, 18.2),
              (2.8, 18.2), (2.8, 22.8), (-7.2, 22.8), (-7.2, 24.0), (-15.2, 24.0),
              (-15.2, 8), (-13.9, 0), (-9.9, -18.4)]])

BASE = -2.5
LOW, LOW_TOP = 5.0, 5.8                    # wedge roof and parapet
ROOF, PARAPET = 17.9, 19.0
DIP, CREST = 19.66, 19.93                  # wavy Ellis Street parapet
WELL = 4.5
FLOORS = [5.75+3.05*i for i in range(4)]
BAYS = [3.64+3.42*(i-2.5) for i in range(6)]

CREAM = 'e9e1cf'
STONE = 'd9d3c5'
TRIM = 'f3eddf'
TAN = 'd8c39c'
SIDE = 'c9baa0'
REVEAL = 'b9ad96'
WHITE = 'dedcd4'
MEMBRANE = 'c9cbcb'
LOWROOF = 'bdb6a8'
RED = standing_seam('93343c')
IRON = metal('2b2e31')
GEAR = metal('a9afaf')
PANE = glass('4d626c')
SHOP = glass('35444b')
ROOM = window('70828a')
OPEN = warm('5d6460')


def grade(x, y):
    """The map's sloping sidewalk, relative to the origin."""
    return .09-.030*x+.0373*y


def punched(m, a, b, cols, rows, z0, z1, tint, pane, depth=.24):
    """A wall with set-back openings up close and flat panes at a distance."""
    w = Wall(m, a, b)
    if not m.detail:
        w.panel(w.length/2, z0, w.length, z1-z0, tint, 0)
        for i, (p, q) in enumerate(cols):
            for j, (lo, hi) in enumerate(rows):
                w.panel((p+q)/2, lo, q-p, hi-lo, pane(j, i), .05)
        return w
    s = [0, *[v for c in cols for v in c], w.length]
    z = [z0, *[v for r in rows for v in r], z1]
    for lo, hi in zip(z[::2], z[1::2]):
        m.quad(w.pt(0, lo), w.pt(w.length, lo), w.pt(w.length, hi), w.pt(0, hi), tint)
    for j, (lo, hi) in enumerate(rows):
        for p, q in zip(s[::2], s[1::2]):
            m.quad(w.pt(p, lo), w.pt(q, lo), w.pt(q, hi), w.pt(p, hi), tint)
        for i, (p, q) in enumerate(cols):
            d = -depth
            w.panel((p+q)/2, lo, q-p, hi-lo, pane(j, i), d)
            m.quad(w.pt(p, lo), w.pt(p, lo, d), w.pt(p, hi, d), w.pt(p, hi), REVEAL)
            m.quad(w.pt(q, lo, d), w.pt(q, lo), w.pt(q, hi), w.pt(q, hi, d), REVEAL)
            m.quad(w.pt(p, hi, d), w.pt(q, hi, d), w.pt(q, hi), w.pt(p, hi), REVEAL)
            m.quad(w.pt(p, lo), w.pt(q, lo), w.pt(q, lo, d), w.pt(p, lo, d), TRIM)
    return w


def rooms(occupied):
    return lambda j, i: ROOM if (j, i) in occupied else PANE


def sash(w, cols, rows, tint='e4dfd2'):
    """Double-hung meeting rail and a slim outer frame."""
    for p, q in cols:
        for lo, hi in rows:
            s = (p+q)/2
            w.panel(s, (lo+hi)/2-.05, q-p, .1, tint, -.17)
            for x in (p+.045, q-.045):
                w.panel(x, lo, .09, hi-lo, tint, -.18)
            w.panel(s, hi-.09, q-p, .09, tint, -.175)


def block(m, x0, y0, x1, y1, z, top, tint, cap=None):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, tint, top=cap, bottom=False)


def shops(m, w, cols, head, lit):
    """Dark storefront glazing between pale stone piers, stepping with the hill."""
    w.panel(w.length/2, BASE, w.length, LOW-BASE+.3, STONE, 0)
    for i, (p, q) in enumerate(cols):
        s, width = (p+q)/2, q-p
        floor = grade(*w.xy(s))
        w.panel(s, BASE, width, floor+.45-BASE, IRON, .05)
        w.panel(s, floor+.45, width, head-floor-.45, OPEN if i in lit else SHOP, .05)
        if m.detail:
            for x in (p+.05, q-.05, s):
                w.panel(x, floor+.45, .1, head-floor-.45, IRON, .09)
            w.panel(s, floor+2.45, width, .1, IRON, .1)
            w.panel(s, head-.1, width, .1, IRON, .1)


def ellis(m):
    """Cream front with six bays under the wavy parapet."""
    base = Wall(m, (-7.9, S), (E, S))
    edge = [BAYS[0]-1.71+3.42*i for i in range(7)]
    cols = [(x+7.9+.3, x+7.9+3.12) for x in edge[:-1]]
    shops(m, base, cols, 4.0, {2, 3})

    cols = [(x-W-.78, x-W+.78) for x in BAYS]
    rows = [(z+.75, z+2.6) for z in FLOORS]
    occupied = {(0, 1), (1, 4), (2, 0), (3, 3)}
    w = punched(m, (W, S), (E, S), cols, rows, LOW+.3, ROOF, CREAM, rooms(occupied))
    # Horizontal bands stay in both views, as they set the facade's scale.
    mid = w.length/2
    base.box(base.length/2, 4.55, base.length, .3, .75, TRIM, .15)
    w.box(mid, 14.55, w.length, .2, .24, TRIM, .1)
    w.box(mid, 17.75, w.length, .3, .32, TRIM, .15)
    if m.detail:
        sash(w, cols, rows)
        for p, q in cols:
            for j, (lo, hi) in enumerate(rows):
                w.box((p+q)/2, lo-.16, q-p+.3, .16, .16, TRIM, .08)
                if j < 3:
                    w.box((p+q)/2, hi+.05, q-p+.36, .1, .2, TRIM, .05)
        # Smooth strips mark the piers, rising to each crest of the parapet.
        for i in range(1, 6):
            s = edge[i]-W
            w.panel(s, 5.45, .9, 9.1, 'efe8d8', .03)
            w.panel(s, 14.95, .9, 2.55, 'dcd2bc', .03)
        for s in (.34, w.length-.34):
            for k in range(20):
                w.panel(s, 5.5+.6*k, .62 if k % 2 else .46, .5, 'dbd1bb', .03)

    # Parapet crests stand over the piers. The dips stand over the bays.
    points = [(W, CREST)]
    for x in BAYS:
        points += [(x-.95, CREST), (x-.5, DIP), (x+.5, DIP), (x+.95, CREST)]
    points += [(E, CREST)]
    for (a, p), (b, q) in zip(points, points[1:]):
        m.quad((a, S, ROOF), (b, S, ROOF), (b, S, q), (a, S, p), CREAM)
        m.quad((b, S+.4, ROOF), (a, S+.4, ROOF), (a, S+.4, p), (b, S+.4, q), WHITE)
        m.quad((a, S, p), (b, S, q), (b, S+.4, q), (a, S+.4, p), TRIM)

    # Entrance canopies at their measured spans.
    for x0, x1, y in ((3.6, 9.4, -26.0), (10.6, 13.3, -25.6), (-5.9, -2.6, -25.5)):
        block(m, x0, y, x1, S-.05, 2.12, 2.4, TRIM)
        m.quad((x0, S, 2.12), (x1, S, 2.12), (x1, y, 2.12), (x0, y, 2.12),
               warm('cfc6b2') if x0 == 3.6 else REVEAL)
        if m.detail:
            for x in (x0+.4, x1-.4):
                m.beam((x, S, 3.6), (x, y+.3, 2.4), .035, IRON, 4)

    # Corner slab and the tall blade sign. Its faces are left blank.
    block(m, -7.9, -26.1, -5.4, S-.02, 5.35, 5.85, TRIM)
    m.quad((-7.9, S, 5.35), (-5.4, S, 5.35), (-5.4, -26.1, 5.35), (-7.9, -26.1, 5.35), REVEAL)
    m.box(-6.2, -25.45, 7.2, .5, 1.9, 9.7, IRON)
    for x, flip in ((-6.47, False), (-5.93, True)):
        ends = [(-26.28, 7.35), (-24.62, 7.35), (-24.62, 16.75), (-26.28, 16.75)]
        q = [(x, y, z) for y, z in (ends if flip else ends[::-1])]
        m.quad(*q, washed('d9cba9'))
    for z in (8.4, 12.0, 15.6):
        block(m, -6.28, -24.5, -6.12, S, z, z+.16, IRON)
    m.box(-6.2, -25.2, 5.85, .2, .2, 1.35, IRON)


def wedge(m):
    """The one-storey addition that follows the bend of Cyril Magnin Street."""
    m.cap(BEND+[(W, S), (W, WING_S)], LOW, LOWROOF)
    count = 0
    for i, (a, b) in enumerate(zip(BEND, BEND[1:])):
        w = Wall(m, a, b)
        half = w.length/2
        if w.length > 5.0:
            cols = [(.3, half-.22), (half+.22, w.length-.3)]
        else:
            cols = [(.3, w.length-.3)]
        lit = {k for k in range(len(cols)) if (count+k) in (3, 4, 9)}
        count += len(cols)
        shops(m, w, cols, 4.0, lit)
        # Parapet with a pale cap. Mitred ends share each bend.
        a2, b2 = (a[0]+.4, a[1]), (b[0]+.4, b[1])
        m.quad((*a, LOW+.3), (*b, LOW+.3), (*b, LOW_TOP), (*a, LOW_TOP), TRIM)
        m.quad((*b2, LOW), (*a2, LOW), (*a2, LOW_TOP), (*b2, LOW_TOP), WHITE)
        m.quad((*a, LOW_TOP), (*b, LOW_TOP), (*b2, LOW_TOP), (*a2, LOW_TOP), TRIM)
        if i == 0:
            continue
        # A continuous red canopy.
        def out(p, d):
            return p[0]-d, p[1]-.2*d
        c, d = out(a, .95), out(b, .95)
        m.quad((*c, 4.05), (*d, 4.05), (*b, 4.62), (*a, 4.62), RED)
        m.quad((*c, 3.75), (*d, 3.75), (*d, 4.05), (*c, 4.05), RED)
        m.quad((*b, 4.6), (*d, 4.03), (*c, 4.03), (*a, 4.6), '6d2a30')
        if i == 1:
            m.tri((*a, 4.05), (*a, 4.62), (*c, 4.05), RED)
        if i == len(BEND)-2:
            m.tri((*b, 4.05), (*d, 4.05), (*b, 4.62), RED)
    # Rounded canopy over the middle entrance.
    n = 10 if m.detail else 6
    m.column(-13.95, .6, 3.6, 1.35, .5, RED, n, 1.3, False)
    m.column(-13.95, .6, 4.1, 1.3, .55, RED, n, .5)
    # Low units on the wedge roof.
    block(m, -10.6, 4.4, -8.9, 6.6, LOW, 6.7, GEAR)
    block(m, -11.6, 14.6, -10.7, 16.4, LOW, 6.2, GEAR)
    if m.detail:
        m.column(-9.75, 5.5, 6.7, .55, .12, IRON, 10)
        for y in (-13, -9.5, -1):
            block(m, -8.9, y, -8.4, y+.6, LOW, 5.6, GEAR)


def sides(m):
    rows = [(z+.75, z+2.5) for z in FLOORS]
    # West wall above the wedge. Five widely spaced stacks.
    cols = [(2.2+7.5*i-.6, 2.2+7.5*i+.6) for i in range(5)]
    lights = {(0, 3), (2, 1), (3, 4)}
    w = punched(m, (W, WING_S), (W, S), cols, rows, LOW, PARAPET, TAN, rooms(lights))
    if m.detail:
        sash(w, cols, rows)
        for p, q in cols:
            for lo, hi in rows:
                w.box((p+q)/2, lo-.12, q-p+.2, .12, .12, CREAM, .06)

    # North wing on Cyril Magnin, full height to the sidewalk.
    a, b = (-15.5, WING_N), (-15.7, WING_S)
    street = Wall(m, a, b)
    shops(m, street, [(.45, 3.1), (3.6, 6.25)], 4.2, {1})
    cols = [(1.1, 2.4), (4.3, 5.6)]
    w = punched(m, a, b, cols, rows, LOW+.3, PARAPET, CREAM, rooms({(1, 0), (2, 1)}))
    w.box(w.length/2, 4.9, w.length, .24, .5, TRIM, .12)
    w.box(w.length/2, 17.75, w.length, .24, .3, TRIM, .12)
    if m.detail:
        sash(w, cols, rows)
    Wall(m, (-15.7, WING_S), (W, WING_S)).panel(4.15, LOW, 8.3, PARAPET-LOW, TAN, 0)

    # Lot-line walls. Only the upper storeys clear the neighbouring roofs.
    upper = rows[2:]
    def plain(a, b, cols, lights=()):
        v = punched(m, a, b, cols, upper, BASE, PARAPET, SIDE, rooms(set(lights)))
        if m.detail and cols:
            sash(v, cols, upper)
    plain((E, S), (E, 13.5), [(17+4.2*i, 18.1+4.2*i) for i in range(5)], [(0, 3), (1, 1)])
    plain((E, 13.5), (E2, 13.5), [])
    plain((E2, 13.5), (E2, N), [(1.9, 3.0)])
    plain((E2, N), (3.0, N), [(1.8+3.6*i, 2.9+3.6*i) for i in range(3)], [(0, 1)])
    plain((3.0, N), (3.0, BACK), [(1.8, 2.9)])
    plain((3.0, BACK), (-7.0, BACK), [])
    plain((-7.0, BACK), (-7.0, WING_N), [])
    plain((-7.0, WING_N), (-15.5, WING_N), [])


def roof(m):
    holes = [[(a, b), (a, d), (c, d), (c, b)] for a, b, c, d in WELLS]
    m.cap(TALL, ROOF, MEMBRANE, holes)
    for k, (a, b, c, d) in enumerate(WELLS):
        m.cap([(a, b), (c, b), (c, d), (a, d)], WELL, '737673')
        ring = [(a, b), (a, d), (c, d), (c, b)]     # faces look into the well
        for i, (p, q) in enumerate(zip(ring, ring[1:]+ring[:1])):
            v = Wall(m, p, q)
            v.panel(v.length/2, WELL, v.length, ROOF+.35-WELL, WHITE, 0)
            for j, z in enumerate(FLOORS):
                if m.detail or j == 3:
                    v.row(2, z+.75, 1.7, .95, ROOM if (i, j) == (1+k, 3) else PANE, .5, .05)
        for x0, y0, x1, y1 in ((a-.25, b-.25, a, d+.25), (c, b-.25, c+.25, d+.25),
                               (a, b-.25, c, b), (a, d, c, d+.25)):
            block(m, x0, y0, x1, y1, ROOF, ROOF+.35, WHITE)

    # Parapet returns: outer faces belong to the walls below.
    t, inner = .35, []
    lines = list(zip(TALL, TALL[1:]+TALL[:1]))
    for i, (p, q) in enumerate(lines):
        o = lines[i-1]
        def shift(line):
            v = Wall(m, *line)
            return v.pt(0, 0, -t)[:2], v.pt(v.length, 0, -t)[:2]
        (x1, y1), (x2, y2) = shift(o)
        (x3, y3), (x4, y4) = shift((p, q))
        k = (x1-x2)*(y3-y4)-(y1-y2)*(x3-x4)
        u, v = x1*y2-y1*x2, x3*y4-y3*x4
        inner.append(((u*(x3-x4)-(x1-x2)*v)/k, (u*(y3-y4)-(y1-y2)*v)/k))
    for i, (p, q) in enumerate(lines):
        if i == 0:
            continue                               # wavy front is built separately
        a, b = inner[i], inner[(i+1) % len(inner)]
        m.quad((*b, ROOF), (*a, ROOF), (*a, PARAPET), (*b, PARAPET), WHITE)
        m.quad((*p, PARAPET), (*q, PARAPET), (*b, PARAPET), (*a, PARAPET), TRIM)
    for x0, x1 in ((W, W+t), (E-t, E)):            # shoulders behind the front
        block(m, x0, S+.4, x1, S+2.4, PARAPET, 19.7, TRIM)

    # Fire walls that divide the roof, then the measured rooftop masses.
    wall = 'd3d1ca'
    block(m, 6.0, 3.5, E-t, 4.0, ROOF, 20.1, wall)
    block(m, 1.6, 3.4, 6.0, 3.9, ROOF, 19.4, wall)
    block(m, 8.0, -4.6, E-t, -4.1, ROOF, 20.1, wall)
    block(m, 4.9, -4.6, 8.0, -4.1, ROOF, 19.4, wall)
    block(m, W+t, -11.9, E-t, -11.5, ROOF, 19.0, wall)
    block(m, 1.6, -3.4, 4.4, 2.2, ROOF, 20.2, 'c5bca8', 'd2cbb9')
    block(m, -2.4, -3.3, .1, 2.8, ROOF, 19.1, GEAR)
    block(m, 8.4, 1.2, 13.2, 2.5, ROOF+.25, 20.0, GEAR)
    block(m, 8.6, -10.0, 12.2, -7.9, ROOF, 19.7, 'cfc6b0')
    block(m, 4.95, -8.5, 8.6, -7.9, ROOF+.3, 19.4, GEAR)
    block(m, -5.2, -14.9, -2.6, -12.7, ROOF, 19.0, wall, glass('72868c'))
    block(m, 6.7, -14.7, 9.6, -13.0, ROOF, 19.0, 'cdbfa5')
    block(m, 5.7, 7.9, 6.5, 13.9, ROOF+.25, 18.95, GEAR)
    block(m, -5.2, -4.1, -2.4, -3.5, ROOF+.4, 19.1, GEAR)
    # Sloped stair hatch near the northwest corner.
    x0, x1, y0, y1, y2 = -5.4, -3.7, 10.2, 12.0, 14.3
    block(m, x0, y0, x1, y1, ROOF, 20.1, wall)
    m.quad((x0, y1, 20.1), (x1, y1, 20.1), (x1, y2, 18.3), (x0, y2, 18.3), wall)
    for x, flip in ((x0, True), (x1, False)):
        f = [(x, y1, ROOF), (x, y2, ROOF), (x, y2, 18.3), (x, y1, 20.1)]
        m.quad(*(f[::-1] if flip else f), wall)
    m.quad((x1, y2, ROOF), (x0, y2, ROOF), (x0, y2, 18.3), (x1, y2, 18.3), wall)
    m.column(1.7, 13.9, ROOF, .32, 2.1, GEAR, 8)
    m.column(6.1, 14.2, ROOF, .3, 1.7, GEAR, 8)
    if not m.detail:
        return
    m.column(-1.2, 13.3, ROOF, .2, 1.0, GEAR, 8)
    for x in (9.4, 10.8, 12.2):
        m.column(x, 1.85, 20.0, .45, .1, IRON, 10)
    for y in (-1.9, .8):
        m.column(-1.15, y, 19.1, .6, .12, IRON, 10)
    # Paired rows of low vents on the front roof.
    for x, y in ((8.5, -18.6), (10.7, -18.3), (.4, -21.2), (2.9, -20.9), (13.1, -17.6)):
        for i in range(3):
            m.column(x, y+.85*i, ROOF, .16, .5, GEAR, 6)
    m.beam((-6.2, -7.5, 18.2), (-.7, -7.3, 18.2), .09, GEAR, 5)
    m.beam((-4.6, -7.4, 18.2), (-4.6, -3.8, 18.4), .16, GEAR, 6)
    m.beam((6.6, 6.2, 18.3), (10.4, 6.5, 18.3), .16, GEAR, 6)


def build(m):
    ellis(m)
    wedge(m)
    sides(m)
    roof(m)
