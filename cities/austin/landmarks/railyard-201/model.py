"""Railyard, west building, 201 East 4th Street, Austin.

Local X runs along 4th Street toward San Jacinto and Y toward 4th Street.
Roof profiles list (cross position, elevation) pairs in metres.
"""
from math import cos, sin, pi
from art import ceramic, glass, metal, pavers, rectangle, standing_seam, warm, water

PLACE = {'name': 'Railyard · 201 East 4th',
         'at': [-97.7417166, 30.2654659],
         'angle': -17.9,
         'group': 'building',
         'view': [0, 2, 5, 19.0, 44, 226],
         'detail': 90,
         'replace': [[0, 0, 3, 3]],
         'anchor': [-4, 8.3, 15]}

STUCCO = "ece8df"
BLOCK = "80838a"
TILE = ceramic("34409a")
STEEL = metal("4d525a")
ROOF = standing_seam("d5d9da")
FRAME = "b9bab7"
DECK = "8f9292"
FOOT = -1.4      # Walls continue below the sloping sidewalks.
BAND = 2.0       # Top of the grey block base.
CARS = 2.9       # Underside of the rooms above the parking aisle.
AISLE = -8.9     # Back wall of the parking aisle.


def pane(seed):
    """A fixed scatter of occupied rooms, identical at both detail levels."""
    return warm("6d6350") if (seed*37+seed//3*11) % 19 < 4 else glass("38454f")


def loft(m, s0, s1, profile, axis="x", ends=(1, 1), sides=(1, 1), over=.22, open_to=None):
    """Extrude a roof section. Everything south of open_to stands on posts."""
    at = (lambda s, t, z: (s, t, z)) if axis == "x" else (lambda s, t, z: (-t, s, z))
    if open_to is not None:
        cut = []
        for (t, z), (u, w) in zip(profile, profile[1:]):
            cut.append((t, z))
            if t < open_to < u:
                cut.append((open_to, z+(w-z)*(open_to-t)/(u-t)))
        profile = cut+[profile[-1]]
    foot = lambda t: CARS if open_to is not None and t < open_to-.01 else FOOT
    for (t, z), (u, w) in zip(profile, profile[1:]):
        a, b = t, u
        za, zb = z, w
        if t == profile[0][0] and sides[0]:
            a, za = t-over, z-over*(w-z)/(u-t)
        if u == profile[-1][0] and sides[1]:
            b, zb = u+over, w+over*(w-z)/(u-t)
        m.quad(at(s0, a, za), at(s1, a, za), at(s1, b, zb), at(s0, b, zb), ROOF)
        f = foot(t)
        if ends[0]:
            m.quad(at(s0, u, f), at(s0, t, f), at(s0, t, z), at(s0, u, w), STUCCO)
        if ends[1]:
            m.quad(at(s1, t, f), at(s1, u, f), at(s1, u, w), at(s1, t, z), STUCCO)
    (t, z), (u, w) = profile[0], profile[-1]
    if sides[0]:
        m.quad(at(s0, t, foot(t)), at(s1, t, foot(t)), at(s1, t, z), at(s0, t, z), STUCCO)
    if sides[1]:
        m.quad(at(s1, u, FOOT), at(s0, u, FOOT), at(s0, u, w), at(s1, u, w), STUCCO)
    if m.detail:
        for on, e, h, k in ((sides[0], t-over, z, -1), (sides[1], u+over, w, 1)):
            if on:
                p, q = at(s0, e, h-over-.1), at(s1, e, h-over-.1)
                m.beam(p, q, .1, STEEL, 4)


def base(w, a=0, b=None):
    """Grey block to waist height and the cobalt tile course above it."""
    b = w.length if b is None else b
    w.panel((a+b)/2, FOOT, b-a, BAND-FOOT, BLOCK, .04)
    w.panel((a+b)/2, BAND, b-a, .24, TILE, .06)


def sash(m, w, s, z, wide, high, seed, rows=1):
    w.panel(s, z, wide, high, pane(seed), .09)
    if m.detail:
        for u in (-wide/2, 0, wide/2):
            w.panel(s+u, z, .07, high, FRAME, .125)
        for i in range(rows+1):
            w.panel(s, z+high*i/rows-.035, wide+.07, .07, FRAME, .125)


def balcony(m, w, s, z, r=1.25):
    """Semicircular steel balcony with four curved rails."""
    n = 8 if m.detail else 5
    arc = [(s-r*cos(pi*i/n), r*sin(pi*i/n)) for i in range(n+1)]
    ring = [w.xy(u, .05+d) for u, d in arc]
    m.prism(ring, z-.2, z, STEEL, bottom=True)
    levels = (.3, .55, .8, 1.05) if m.detail else (1.05,)
    for h in levels:
        path = [w.pt(u, z+h, .05+d) for u, d in arc]
        if m.detail:
            m.rail(path, .03, STEEL, 3)
        else:
            for p, q in zip(path, path[1:]):
                a, b = (*p[:2], p[2]-.13), (*q[:2], q[2]-.13)
                m.quad(a, b, q, p, STEEL)
    if m.detail:
        for u, d in arc[1:-1:2]:
            m.beam(w.pt(u, z, .05+d), w.pt(u, z+1.05, .05+d), .03, STEEL, 3)


def juliet(m, w, s, z, wide=1.35):
    if not m.detail:
        w.panel(s, z+.45, wide, .3, STEEL, .2)
        return
    for i in range(4):
        w.box(s, z+.1+.25*i, wide, .3, .055, STEEL, .2)


def balcony_bay(m, w, s, seed):
    w.panel(s, 5.3, 1.05, 2.3, pane(seed), .09)
    w.panel(s, 2.8, 1.05, 2.15, pane(seed+1), .09)
    if m.detail:
        for z, h in ((5.3, 2.3), (2.8, 2.15)):
            for u in (-.58, .58):
                w.panel(s+u, z, .12, h, STEEL, .12)
            w.panel(s, z+h, 1.28, .12, STEEL, .12)
    balcony(m, w, s, 5.3)
    juliet(m, w, s, 2.75)
    w.panel(s, .75, 1.05, 1.05, glass("3b434a"), .09)


def tall_bay(m, w, s, seed):
    sash(m, w, s, 6.6, 1.05, 1.0, seed, 2)
    sash(m, w, s, 1.9, 1.1, 3.0, seed+1, 5)
    if m.detail:
        w.panel(s, .7, 1.1, 1.1, "c9cac6", .09)


def street(m, w, start, stop, seed):
    """The 4th Street rhythm: balcony, tall sash, tile strip, tall sash, tile field."""
    s, i = start, 0
    steps = [("b", 3.1), ("t", 2.2), ("strip", 2.3), ("t", 3.1), ("b", 3.5), ("field", 3.4), ("t", 3.2)]
    while s < stop:
        kind, step = steps[i % len(steps)]
        if kind == "b":
            balcony_bay(m, w, s, seed+3*i)
        elif kind == "t":
            tall_bay(m, w, s, seed+3*i)
        elif kind == "strip":
            w.panel(s, .3, .42, 7.35, TILE, .08)
        else:
            w.panel(s, .9, 1.25, 4.1, TILE, .08)
            sash(m, w, s, 6.6, 1.05, 1.0, seed+3*i, 2)
        s += step
        i += 1


def disc(m, w, s, z, r, seed, half=False):
    """Round or half-round attic light."""
    n = (14 if m.detail else 8)
    span = pi if half else 2*pi
    c = w.pt(s, z, .09)
    pts = [w.pt(s+r*cos(span*i/n), z+r*sin(span*i/n), .09) for i in range(n+1)]
    for a, b in zip(pts, pts[1:]):
        m.tri(c, a, b, pane(seed))
    if m.detail:
        m.rail(pts, .06, FRAME, 3)
        w.panel(s, z if half else z-r, .07, r if half else 2*r, FRAME, .13)
        if not half:
            w.panel(s, z-.035, 2*r, .07, FRAME, .13)


def chimney(m, x, y, top, w=1.7, d=1.1, flues=3, z=8.6, along_y=False):
    if along_y:
        w, d = d, w
    m.box(x, y, z, w, d, top-.5-z, "d3cfc3", top=STEEL, bottom=False)
    span = d if along_y else w
    for i in range(flues):
        a = ((i+.5)/flues-.5)*span*.86
        p = (x, y+a) if along_y else (x+a, y)
        m.column(*p, top-.5, .19, .5, STEEL, 8 if m.detail else 5)
    if m.detail:
        m.box(x, y, top-.62, w+.16, d+.16, .12, STEEL)


def plant(m, x0, x1, y0, y1, z, count, foot=FOOT, h=.9):
    """Flat equipment well cut into the roof, with condensers in a row."""
    x, y = (x0+x1)/2, (y0+y1)/2
    m.box(x, y, foot, x1-x0, y1-y0, z-foot, STUCCO, top=DECK, bottom=False)
    long = x1-x0 > y1-y0
    size = min(.95, .8*max(x1-x0, y1-y0)/count)
    for i in range(count):
        t = (i+.5)/count
        p = (x0+(x1-x0)*t, y) if long else (x, y0+(y1-y0)*t)
        m.box(*p, z, size, size, h, "a4a9aa", top="596269", bottom=False)
        if m.detail:
            m.column(*p, z+h, size*.36, .07, "3f474d", 8)


def gallery(m, a, b, levels=(3.05, 5.95), deep=1.25):
    """Open steel walkways and posts around the pool court."""
    w = m.wall(a, b)
    n = max(1, round(w.length/3.4))
    for z in levels:
        w.box(w.length/2, z-.2, w.length, deep, .2, STEEL, deep/2, top="a9766a")
        if m.detail:
            for h in (.3, .55, .8, 1.05):
                m.beam(w.pt(0, z+h, deep), w.pt(w.length, z+h, deep), .028, STEEL, 3)
        w.panel(w.length/2, z+.95, w.length, .2, TILE, .06)
        for i in range(n):
            s = w.length*(i+.5)/n
            w.panel(s-.65, z+.05, .95, 2.05, "7b7f84", .08)
            sash(m, w, s+.65, z+.85, 1.1, 1.15, round(a[0]*3+a[1]+z*7)+i*5, 2)
    if m.detail:
        for i in range(n+1):
            s = min(w.length-.06, max(.06, w.length*i/n))
            m.beam(w.pt(s, 0, deep), w.pt(s, 7.1, deep), .06, STEEL, 4)


def attic(w, m, s, z, r, seed, half=False):
    disc(m, w, s, z, r, seed, half)


def build(m):
    # Roof sections measured from the 2017 point cloud.
    south_a = [(-14, 8.7), (-9.75, 12.9), (-6.4, 9.8), (-3.1, 12.25), (0, 9.4)]
    south_b = [(-14, 8.7), (-9.75, 12.7), (-6, 9.2), (-1.5, 9.1)]
    south_c = [(-14, 8.4), (-9.75, 12.5), (-6.4, 9.5), (-3.1, 11.95), (.2, 8.9)]
    south_d = [(-14, 8.3), (-9.75, 12.2), (-5.7, 8.4)]
    south_e = [(-14, 8.2), (-9.75, 12.2), (-6.2, 9.8), (-2.35, 12.05), (.6, 9.9)]
    for a, b, section in ((-42.2, -6.2, south_a), (-6.2, -4.2, south_b), (-4.2, 18.5, south_c),
                          (18.5, 30.6, south_d), (30.6, 42.6, south_e)):
        loft(m, a, b, section, open_to=AISLE)
    # Diamond crickets shed the long valley between the south gables.
    for x, half, peak, drop in ((-38.6, 3.4, 11.2, 0), (-29, 5, 11.4, 0), (-13.6, 6, 11.9, 0),
                                (7, 7, 11.7, .3)):
        low = 9.84-drop
        s = (-6.4-(peak-low)/.93, -6.4+(peak-low)/.76)
        a, b = (x, s[0], peak+.03), (x, s[1], peak+.03)
        m.tri((x-half, -6.4, low), a, b, ROOF)
        m.tri((x+half, -6.4, low), b, a, ROOF)

    # 4th Street range, split by the narrow passage at the middle of the block.
    west_n = [(5.4, 10.2), (8.3, 12.9), (13, 8.25)]
    east_n = [(5.4, 9.9), (8.3, 12.5), (13, 7.95)]
    loft(m, -37.4, -22.7, [(4.1, 9.7)]+west_n)
    loft(m, -22.7, -8.7, [(2.6, 9.1)]+west_n)
    loft(m, -8.7, -4.4, [(4.1, 9.7)]+west_n)
    loft(m, -2.4, 18.5, [(2.6, 8.8)]+east_n)
    loft(m, 18.5, 31.6, [(4.2, 9.35)]+east_n)
    # San Jacinto range. The cross coordinate is negative X.
    loft(m, .6, 13, [(-42.6, 8.4), (-38.5, 12.05), (-36.6, 10.3), (-34.5, 9.9)], axis="y", ends=(0, 1))
    m.box(33.1, 5.9, FOOT, 3, 11, 8.3-FOOT, STUCCO, top=DECK, bottom=False)

    # Parking beneath the south rooms.
    m.quad((-42.2, AISLE, CARS), (42.6, AISLE, CARS), (42.6, -14, CARS), (-42.2, -14, CARS), "bdbbb5")
    back = m.wall((-42.2, AISLE), (42.6, AISLE))
    back.panel(back.length/2, FOOT, back.length, CARS-FOOT, "a5a5a3", 0)
    for i in range(17):
        x = -41.9+84.2*i/16
        m.box(x, -13.65, FOOT, .42, .42, CARS-FOOT, BLOCK, top=False, bottom=False)
    for x in (-20.4, 10.4):
        m.box(x, -11.4, FOOT, 3, 5.0, CARS-FOOT, BLOCK, top=False, bottom=False)

    # South elevation: paired rooms between dark loggias.
    south = m.wall((-42.2, -14), (42.6, -14))
    for k in range(8):
        c = 5.3+10.6*k
        for level, z in enumerate((3.0, 5.75)):
            south.panel(c, z, 4.3, 2.3, "77797b", .05)
            for j in (-1, 1):
                south.panel(c+j*1.05, z+.05, 1.5, 2.05, pane(k*13+level*5+j), .08)
                sash(m, south, c+j*3.4, z+.85, 1.05, 1.25, k*17+level*7+j*3, 2)
            if m.detail:
                south.box(c, z-.1, 4.4, .4, .14, STEEL, .2)
                south.panel(c, z, .2, 2.3, STUCCO, .1)
                for h in (.3, .55, .8, 1.05):
                    a, b = south.pt(c-2.15, z+h, .36), south.pt(c+2.15, z+h, .36)
                    m.beam(a, b, .03, STEEL, 3)

    # 4th Street elevation.
    a = m.wall((-4.4, 13), (-37.4, 13))
    b = m.wall((31.6, 13), (-2.4, 13))
    for w, start, seed in ((a, 1.9, 5), (b, 2.1, 44)):
        base(w)
        street(m, w, start, w.length-1, seed)

    # Brazos elevation, with a curved garden gate between two gables.
    n = m.wall((-37.4, 13), (-37.4, 4.1))
    base(n, 0, 6.1)
    attic(n, m, 4.7, 10.5, .74, 3)
    balcony_bay(m, n, 2.7, 8)
    m.prism([(-42.2, -.2), (-35.9, -.2), (-35.9, 4.3), (-37.4, 4.3), (-42.2, 4.3)],
            FOOT, 7.3, STUCCO, cap=DECK)
    arc = [(-37.4, 7.2), (-38.4, 5.9), (-39.6, 5.0), (-40.9, 4.55), (-42.2, 4.4)]
    m.prism([(-37.4, 4.3)]+arc+[(-42.2, 4.3)], FOOT, 6.7, STUCCO, cap=DECK)
    for i, (p, q) in enumerate(zip(arc, arc[1:])):
        w = m.wall(p, q)
        base(w)
        w.panel(w.length/2, 2.24, w.length, 4.3, "4d7340", .1)
    gate = m.wall((-38.35, 5.98), (-40.75, 4.52))
    middle = gate.length/2
    gate.box(middle, FOOT, 3.5, .5, 4.7-FOOT, "e6e5e1", .15)
    gate.arch(middle, 3.0, 3.5, 3.35, "dfe0df", .44, 10 if m.detail else 6)
    gate.arch(middle, 3.55, 1.95, 1.35, "39424a", .5, 8 if m.detail else 5)
    gate.panel(middle, 0, 2.0, 2.65, "343a40", .46)
    if m.detail:
        gate.panel(middle, 3.33, 1.95, .22, TILE, .52)
        for i in range(9):
            gate.panel(middle-.9+i*.225, .1, .04, 2.45, "969a9c", .5)
        for s in (-1.3, 1.3):
            gate.box(middle+s, 2.9, .16, .16, .5, warm("d9b27e"), .52)
    m.light(-40.4, 6.5, 3.2, 4.5, "ffc081")
    front = m.wall((-42.2, 4.3), (-42.2, -14))
    base(front, 0, 13.1)
    for s, seed in ((5.35, 21), (7.95, 26)):
        sash(m, front, s, 1.45, 1.25 if s < 6 else .9, 4.15, seed, 6)
        sash(m, front, s, 7.35, 1.2 if s < 6 else .9, 1.1, seed+3, 2)
    attic(front, m, 7.4, 10.1, .93, 31, True)
    front.panel(11.3, 0, 1.05, 2.0, "363b41", .1)
    attic(front, m, 14.05, 10.6, .93, 34, True)
    for s in (12.2, 15.9):
        sash(m, front, s, 6.5, 1.1, 1.2, int(s*4), 2)
        sash(m, front, s, 3.6, 1.1, 1.2, int(s*5), 2)

    # San Jacinto elevation.
    e = m.wall((42.6, -14), (42.6, 13))
    base(e, 5.1)
    attic(e, m, 4.25, 10.1, .93, 40, True)
    attic(e, m, 11.65, 10.0, .93, 43, True)
    for s in (2.5, 6.1):
        sash(m, e, s, 6.2, 1.1, 1.2, int(s*9), 2)
        sash(m, e, s, 3.5, 1.1, 1.2, int(s*7), 2)
    tall_bay(m, e, 10.2, 51)
    tall_bay(m, e, 13.1, 55)
    balcony_bay(m, e, 16.4, 57)
    tall_bay(m, e, 19.3, 61)
    e.panel(21.2, .3, .42, 7.35, TILE, .08)
    balcony_bay(m, e, 23.4, 64)
    tall_bay(m, e, 25.8, 70)
    corner = m.wall((42.6, 13), (34.5, 13))
    base(corner)
    attic(corner, m, 4.1, 9.9, .7, 71)
    tall_bay(m, corner, 1.8, 73)
    balcony_bay(m, corner, 4.1, 78)
    tall_bay(m, corner, 6.5, 80)
    link = m.wall((34.5, 11.4), (31.6, 11.4))
    base(link)
    link.panel(1.45, 0, 1.8, 2.7, "343a40", .1)
    link.arch(1.45, 3.4, 1.9, 1.3, "39424a", .1, 8 if m.detail else 5)

    # Brick courts, pool and walkways.
    m.box(23.6, -.7, -.6, 14.0, 10.2, .72, pavers("b98a74"), bottom=False)
    m.box(-9.7, 2.1, -.6, 52.4, 4.6, 1.2, pavers("a98472"), bottom=False)
    m.box(23.6, .7, .12, 5.0, 7.2, .1, "c37b62", bottom=False)
    m.box(23.6, .7, .22, 4.3, 6.5, .03, water("67c9cc"), bottom=False)
    wall = m.wall((30.6, -5.7), (18.5, -5.7))
    for z in (2.2, 5.1, 7.4):
        wall.panel(wall.length/2, z, wall.length, .22, TILE, .06)
    for i in range(3):
        for z in (.9, 3.5, 6.2):
            sash(m, wall, 2+4*i, z, 1.4, 1.25, 90+i*7+int(z), 2)
    gallery(m, (18.5, 4.2), (31.6, 4.2))
    gallery(m, (18.5, -5.7), (18.5, .2))
    gallery(m, (31.6, 4.2), (31.6, .6))
    m.box(25.1, 2.75, .12, 11.5, .3, 1.3, "4f773e", bottom=False)
    for x, y in ((20.1, -3.9), (27.8, -1.6)):
        m.column(x, y, 2.2, 1.35, .55, "e8e7e2", 10 if m.detail else 6, upper=.05)
        if m.detail:
            m.beam((x, y, .1), (x, y, 2.6), .035, STEEL, 4)
            for j in range(5):
                q = 2*pi*j/5
                m.tri((x, y, 2.8), (x+1.36*cos(q), y+1.36*sin(q), 2.23),
                      (x+1.36*cos(q+.63), y+1.36*sin(q+.63), 2.23), "2f3867")
    if m.detail:
        for j in range(4):
            m.box(20.0, -.9+1.0*j, .12, 1.7, .62, .42, "33418d", bottom=False)
    m.light(23.6, .7, .6, 6, "79dce0")
    m.light(28.8, -3.6, 3, 4.5, "ffc081")

    # Roof equipment and flues, positioned from the point cloud.
    plant(m, -35, -31.6, -1.7, 1.4, 9.95, 3)
    plant(m, -29.8, -23, -1.7, 1.2, 9.9, 5)
    plant(m, -11.8, -6.9, -1.7, 1.3, 9.9, 4)
    plant(m, -28.4, -25, 3.8, 6.3, 10.45, 3, 8)
    plant(m, -2.3, 2.3, 2.7, 5, 9.75, 4, 8)
    plant(m, 7, 16.4, 2.7, 5.1, 9.75, 7, 8)
    plant(m, 26.8, 31.2, -13.9, -11.6, 10.3, 4, 8)
    for i in range(8):
        y = 1.6+1.35*i
        m.box(35.5, y, 10.05, .95, .95, 1.05, "a4a9aa", top="596269", bottom=False)
        if m.detail:
            m.column(35.5, y, 11.1, .34, .06, "3f474d", 8)
    for x, y, top, flues in ((-31.1, 8.9, 14.75, 3), (-11, 9.2, 14.75, 3), (4.7, 9.1, 14.45, 3),
                             (13.4, 9, 14.4, 2), (15.9, 9, 14.4, 2), (30.1, 9.1, 14.4, 3),
                             (-18.6, -9.2, 14.8, 3), (-5.4, -11.4, 13.6, 3), (18.6, -11.6, 13.3, 2),
                             (-23, -5.2, 13.1, 2), (-3.1, -5.1, 13.1, 2), (17.3, -5.3, 12.8, 2)):
        chimney(m, x, y, top, .85*flues if flues == 3 else 1.5, flues=flues)
    chimney(m, 41.6, 5, 12.8, 1.4, flues=2, z=8, along_y=True)
    chimney(m, 38.5, 11.6, 14.0, 1.8, flues=2)
    m.box(-38.1, -.55, 7, 2.3, 1.1, 6.95, STUCCO, top=FRAME, bottom=False)
