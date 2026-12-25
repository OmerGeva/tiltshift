"""The Eagle. A glass drum turns the corner between two stepped wings."""
from math import cos, sin, hypot, radians
from art import curtain, glass, metal, pavers, rectangle, turf, warm
from details import shrub

PLACE = dict(name="86 Fleet Place", at=[-73.9821722, 40.6932288], angle=-3.0,
             group="tower", order=186, detail=84, view=[2, 2, 58, 17.55, 52, 218],
             anchor=[9, 13, 117.5], replace=[[0, .5, 9, 9]])

# The drum shares one centre from the podium to the open crown.
CX, CY, R = 9.08, 13.1, 12.5
GLASS = curtain("6e91ab")
BAND = metal("5d6872")
MULLION = metal("8796a2")
GRILLE = "2f3943"
PALE = metal("c9cdcb")
CONCRETE = "d9d6cd"
STEP = 3.137


def level(j):
    return 23.66+STEP*j


def arc(x, y, r, a, b, n):
    return [(x+r*cos(radians(a+(b-a)*i/n)), y+r*sin(radians(a+(b-a)*i/n)))
            for i in range(n+1)]


def grow(ring, d):
    """Offset each edge to the outside and meet at a mitre."""
    out = []
    for i, (x, y) in enumerate(ring):
        (a, b), (c, e) = ring[i-1], ring[(i+1) % len(ring)]
        p, q = hypot(x-a, y-b), hypot(c-x, e-y)
        u, v = ((y-b)/p, (a-x)/p), ((e-y)/q, (x-c)/q)
        k = d/(1+u[0]*v[0]+u[1]*v[1])
        out.append((x+k*(u[0]+v[0]), y+k*(u[1]+v[1])))
    return out


def shaft(m, south):
    """Tower plan with rounded wing ends and the inside curve of the L."""
    n = 1 if not m.detail else 4
    ring = arc(-15.9, 7.0, 3.1, 184, 266, n+1)
    ring += arc(-2.6, .4, 4.45, 92, 2, n+1)
    ring += arc(5.7, south+3.6, 3.6, 180, 270, n+1)
    ring += arc(18.2, south+3.6, 3.6, 270, 360, n+1)
    ring += arc(CX, CY, R, 14, 82, 14 if m.detail else 7)
    return ring + [(-17.6, 24.05), (-19.0, 22.6), (-19.7, 20.4)]


def bands(m, ring, z, h, tint=BAND, out=.13):
    big = grow(ring, out)
    m.sides(big, z, big, z+h, tint)


def parapet(m, ring, z, h, tint, cap=PALE, thick=.38):
    outer, inner = grow(ring, .13), grow(ring, -thick)
    m.sides(outer, z-.42, outer, z+h, tint)
    m.cap(outer, z+h, cap, holes=[inner])
    if m.detail:
        back = inner[::-1]
        m.sides(back, z, back, z+h, tint)


def dress(m, ring, z, top, phase=0):
    """Continuous mullions and staggered heating grilles on the flat walls."""
    if not m.detail:
        return
    floors = round((top-z)/STEP)
    for k, w in enumerate(m.walls(ring)):
        if w.length < 6:
            w.panel(w.length/2, z, .1, top-z, MULLION, .09)
            continue
        n = max(3, round(w.length/1.55))
        s = w.length/n
        for i in range(n+1):
            pale = i % 7 == 3
            w.panel(min(w.length-.06, max(.06, i*s)), z, .42 if pale else .1, top-z,
                    metal("a5b7c1") if pale else MULLION, .08)
        for i in range(n):
            if (i+k+phase) % 5 not in (1, 3):
                continue
            for j in range(floors):
                w.panel((i+.5)*s, z+j*STEP+.38, s*.84, .62, GRILLE, .06)


def block(m, ring, z, top, floors, roof=CONCRETE, phase=0):
    m.prism(ring, z, top, GLASS, roof)
    for j in range(floors):
        bands(m, ring, z+j*(top-z)/floors-.22, .55)
    dress(m, ring, z, top, phase)


def balcony(m, wall, s, width, depth, z):
    wall.box(s, z-.2, width, depth, .26, CONCRETE, depth/2)
    if not m.detail:
        wall.panel(s, z+.06, width, .95, glass("7f9fb0"), depth)
        return
    x, y = wall.xy(s, depth/2)
    plan = rectangle(x, y, width-.1, depth-.1, wall.angle)
    for i, w in enumerate(m.walls(plan)):
        if i != 2:
            w.panel(w.length/2, z+.06, w.length, 1.0, glass("86a9b9"), 0)
    front = m.wall(plan[0], plan[1])
    front.panel(front.length/2, z+1.03, front.length, .09, PALE, .03)


def podium(m):
    n = 9 if m.detail else 5
    ring = [(-24.3, -26.7), (26.8, -26.4)] + arc(14.3, 16.9, 12.15, 4, 88, n)
    ring += [(-22.6, 26.1), (-22.5, -1.6), (-24.1, -1.6)]
    m.prism(ring, -3.4, 7.4, "bab8b0", pavers("cfcabd"))
    parapet(m, ring, 7.4, 1.1, glass("7898b0"))
    street = m.walls(ring)
    for i, w in enumerate(street[1:n+3], 1):
        # Mirrored fascia, louvred transom and deep shopfronts.
        w.panel(w.length/2, 5.2, w.length, 2.25, glass("7898b0"), .13)
        w.panel(w.length/2, 4.45, w.length, .75, metal("56616b"), .11)
        if w.length < 6:
            w.panel(w.length/2, .4, w.length*.86, 3.95, warm("4c626e"), .07)
            continue
        slits = i == 1
        start = 23.0 if slits else 0
        bays = 6
        size = (w.length-start)/bays
        for j in range(bays):
            s = start+(j+.5)*size
            if slits and j == 0:
                continue
            w.panel(s, .4, size*.8, 3.95, warm("4c626e") if j % 3 != 1 else glass("40535f"), .07)
            if m.detail:
                w.panel(s, .4, .1, 3.95, MULLION, .1)
                w.panel(s, 3.25, size*.8, .12, MULLION, .12)
        if slits:
            for j in range(12):
                w.panel(1.4+1.8*j, .8, .75, 3.4, glass("40535f"), .07)
        if m.detail:
            for j in range(1, round(w.length/1.6)):
                w.panel(j*w.length/round(w.length/1.6), 5.2, .07, 3.3, MULLION, .17)
    # Entry frame on Fleet Place.
    e = street[1]
    s = 26.0
    e.box(s, 4.5, 6.5, 1.9, .42, metal("a28b72"), .95)
    for side in (-1, 1):
        e.box(s+side*3.05, -.6, .4, .75, 5.1, metal("a28b72"), .38)
    e.panel(s, 0, 5.6, 4.4, warm("6a7a7c"), .1)
    m.light(*e.xy(s, 2.4), 3.6, 7, "ffcf91")


def courtyard(m):
    z = 7.4
    m.prism([(-22, -25.8), (1.7, -25.8), (1.4, .2), (-3, 3.7), (-20.8, 2.6)], z, z+.12,
            pavers("ae967e"))
    lawn = [(-14.5, -.6), (-9, -2.2), (-5.4, .2), (-5.8, 2.9), (-14.3, 2.2)]
    m.prism(lawn, z+.12, z+.42, turf("6f9a55"))
    beds = ([(-8.7, -8), (-5.6, -5.4), (-2, -3.4), (-.9, -5.2), (-4.4, -8.2), (-5.7, -12),
             (-4.6, -16.4), (-6.2, -20.2), (-8.9, -18.6), (-9.7, -13.2)],
            [(-20.8, -25.2), (-5.4, -25.2), (-7.4, -23.9), (-13.4, -22.4), (-17.6, -22.9)])
    for bed in beds:
        m.prism(bed, z+.12, z+.5, turf("7c8757"))
    path = [(-1.2, -1.2), (-5.6, -3.4), (-9.7, -6.7), (-11.5, -12.6), (-10.5, -18.8),
            (-7, -22.3), (-1.2, -22.6)]
    for a, b in zip(path, path[1:]):
        w = m.wall(a, b)
        m.box((a[0]+b[0])/2, (a[1]+b[1])/2, z+.1, w.length+.9, 2, .14,
              pavers("e4ddcd"), w.angle, bottom=False)
    for x, y, h in ((-4, -5.4, 4.2), (-7.4, -11.4, 4.8), (-6.8, -17.6, 4), (-16, -23.9, 4.4)):
        m.tree(x, y, z+.4, h, "honeylocust")
    # Grill counter under a slender pergola.
    m.box(-17.7, -5.2, z+.12, 5, 1, 1, "6d6a66", .65)
    if m.detail:
        for j in range(5):
            m.box(-18.2+j*.85, -4.2+j*.65, z+2.7, .16, 3.4, .16, metal("4d5458"), .65)
        for j in range(6):
            m.box(-14.6+.35*(j % 2), -9.8-1.9*j, z+.12, 2, .75, .4, "f1efe8", .12)
            m.box(-19.3, -10.2-1.9*j, z+.12, 2, .75, .4, "f1efe8", -.1)
            m.box(-1.1, -7.2-2.5*j, z+.12, 1.9, 1, .75, "5b5b56")
        for j, (x, y) in enumerate(((-3, -4.6), (-7, -8), (-8.2, -14), (-7, -15), (-6.2, -13),
                                    (-7.8, -18), (-12, -24), (-9.6, -24.5), (-18.8, -24.4))):
            shrub(m, x, y, z+.45, .55+.08*(j % 3), "5f8650" if j % 3 else "a4736b", 6)
    for x, y in ((-12.8, -4.6), (-13.6, -15.8)):
        m.light(x, y, z+1.6, 6, "ffca88")


def mid(m):
    n = 9 if m.detail else 5
    ring = [(2.3, -26.4), (22.7, -26.2), (22.2, 17.0)]
    ring += arc(CX, CY, R, 18, 77.5, n)
    ring += [(11.75, 26.3), (-22.8, 23.5), (-21.2, 3.25)]
    ring += arc(-2.6, .4, 4.4, 92, 2, 5 if m.detail else 2)
    block(m, ring, 7.4, 23.4, 5, CONCRETE, 2)
    parapet(m, ring, 23.4, .55, BAND)
    if m.detail:
        # Private terraces on the low south roof.
        m.box(9.8, -21, 23.4, .16, 10.6, 1.5, PALE, bottom=False)
        for x, y in ((5, -23), (7.6, -18), (13.5, -22.4), (18.4, -19)):
            m.box(x, y, 23.4, 1.7, .9, .7, "777369", .3, bottom=False)


def tower(m):
    low, high = shaft(m, -15.2), shaft(m, -9.0)
    a, b, c, d = 23.4, level(19), level(24), 106.9
    block(m, low, a, b, 19)
    parapet(m, low, b, .6, BAND)
    block(m, high, b, c, 5)
    parapet(m, high, c, .6, BAND)
    # Two tall floors remain in the west wing. Its east end is inside the drum.
    west = arc(-15.9, 7.0, 3.1, 184, 266, 5 if m.detail else 2)
    west += [(-.2, 4.95), (4, 9), (5.5, 25.1), (-17.6, 24.05), (-19.0, 22.6), (-19.7, 20.4)]
    m.prism(west, c, d, GLASS, pavers("d3cdbd"))
    for z in (c, (c+d)/2):
        bands(m, west, z-.22, .55)
    # Stop the parapet at the drum so its well stays clear.
    k = west.index((-.2, 4.95))
    outer, inner = grow(west, .13), grow(west, -.38)
    m.prism(outer[k+2:]+outer[:k+1]+inner[:k+1][::-1]+inner[k+2:][::-1], d-.42, d+.9, BAND, PALE)
    dress(m, west, c, d)
    # Garden with a pale perimeter walk.
    m.prism([(-15.6, 7.1), (-6.6, 7.8), (-4.9, 9.6), (-4.4, 20.2), (-5.8, 21.7),
             (-14.8, 21.2), (-16.6, 19.4), (-16.7, 8.4)], d, d+.24, turf("76965a"))
    for x, y, r in ((-8.2, 17.8, 3.2), (-9.4, 13.6, 2.7), (-12.8, 10.6, 3.1)):
        m.prism(arc(x, y, r, 0, 330, 11 if m.detail else 5), d+.24, d+.36, pavers("a79a8c"))
    if m.detail:
        for x, y in ((-15.2, 18.6), (-14.4, 15), (-6, 11), (-12, 19.6), (-7.4, 9.8)):
            shrub(m, x, y, d+.24, .65, "5f8650", 6)

    n, e = m.wall((10.7, 25.45), (-17.6, 24.05)), m.wall((21.8, -11.6), (21.3, 16.2))
    for j in range(1, 26):
        z = level(j) if j < 25 else 102.75
        balcony(m, n, 3.55, 7.4, 1.65, z)
        if j < 24:
            balcony(m, n, 18.7, 6.6, 1.55, z)
            balcony(m, e, 24.0, 7.8, 1.85, z)
        if 9 <= j <= 18:
            balcony(m, e, 9.95, 9.4, 1.75, z)


def crown(m):
    n = 48 if m.detail else 24
    z, well, top = level(24), 107.0, 115.3
    ring = arc(CX, CY, R, 0, 360*(n-1)/n, n-1)
    inner = arc(CX, CY, 10.4, 0, 360*(n-1)/n, n-1)
    m.sides(ring, z, ring, top, GLASS)
    for h, size in ((z-.2, .55), (102.8, .55), (106.6, .95), (111.4, .95), (top-.3, 1.15)):
        bands(m, ring, h, size)
    rim = grow(ring, .13)
    lip = grow(ring, -.35)
    m.cap(rim, top+.85, PALE, holes=[lip])
    back = lip[::-1]
    m.sides(back, top, back, top+.85, BAND)
    m.cap(lip, top, "b9bdbb", holes=[inner])
    back = inner[::-1]
    m.sides(back, well, back, top, "8f979a")
    m.cap(inner, well, "a9aaa5")
    if m.detail:
        for w in m.walls(ring):
            w.panel(.05, z, .1, top-z, MULLION, .1)
    # Elevator bulkhead, wooden tank and the plant sheltered by the drum.
    m.prism([(5.35, 3.6), (13.3, 11.8), (7.75, 17.5), (-.2, 9.3)], well, 116.9, "cfcfc9", "e8e6df")
    m.column(16.6, 14.3, well, 2.45, 5.6, "a9825e", 14 if m.detail else 8)
    m.column(16.6, 14.3, well+5.6, 2.6, 1.2, "bd9570", 14 if m.detail else 8, .1)
    m.box(12.2, 19.4, well, 5.4, 2.4, 3.6, metal("4f938c"), -.8)
    m.box(14.9, 6.8, well, 5, 2.6, 3.4, metal("98a09f"), .78)
    if m.detail:
        m.box(8.9, 10.8, 116.9, 3.2, 2.2, .5, "b4b6b1", .8)
        for k in (-1, 1):
            m.column(12.2+k*.92, 19.4-k*.95, well+3.6, .8, .2, "39484b", 9)


def build(m):
    podium(m)
    courtyard(m)
    mid(m)
    tower(m)
    crown(m)
