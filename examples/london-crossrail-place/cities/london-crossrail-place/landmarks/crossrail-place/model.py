"""Crossrail Place, a timber gridshell moored in West India North Dock.

X runs along the building, east positive. Z = 0 is the promenade.
"""
from art import glass, leaf, metal, turf, warm, washed

# Half section of the shell from the crown to the lower hem: half width, height,
# and how far along the building the raking end reaches.
ARC = [(0, 22.7, 155.0), (5.9, 21.7, 152.3), (11.2, 18.7, 146.0),
       (15.2, 14.4, 138.0), (17.05, 9.0, 129.5), (15.6, 3.4, 121.0)]
ROWS = [(-w, z, e) for w, z, e in ARC[:0:-1]] + ARC      # south hem to north hem
GARDEN = 11.2
WALL = 14.0
OPEN = (-51, 45)            # roof opening over the garden
ROAD = (40, 64)             # Upper Bank Street passes through here
DECK = 146
DECK_TOP = .55             # boardwalk on piles, just proud of the dock

PLACE = dict(name="Crossrail Place", at=[-0.0174697, 51.506093], angle=-9.955,
             group="attraction", view=[0, 0, 9, 16.8, 57, 212], detail=90,
             replace=[[-142, -15, 142, 15]],
             lot=dict(ground=[-147, -19.8, 147, 19.8], surface="plaza"))

ETFE = [metal(c) for c in ("a6abae", "b1b5b7", "9ba1a5")]
LOUVRE = metal("666d72")
RIB = metal("dde0e1")
RING = metal("8c959b")
TIMBER = washed("c99559")
SOFFIT = washed("ddd8cd")
BRONZE = metal("8f8270")
BRONZE_DARK = "6b6257"
BLACK = "2b2c2e"
SHOP = glass("35424b")
SLAB = "b5b0a7"
PAVING = "b3aa9b"
LAWN = turf("6f8f50")
PATH = "c79a62"


def nodes(j):
    """Lattice points along one row: 6 m apart, staggered, then the raked end."""
    w, z, end = ROWS[j]
    first = 3 if j % 2 else 0
    xs = [6*i+first for i in range(-27, 27) if abs(6*i+first) < end-2.4]
    return [(x, w, z) for x in [-end]+xs+[end]]


def lattice():
    """(strip, triangle, upright) for every cell between neighbouring rows."""
    for j in range(10):
        a, b = nodes(j), nodes(j+1)
        i = k = 0
        while i < len(a)-1 or k < len(b)-1:
            if k == len(b)-1 or (i < len(a)-1 and
                                 abs(a[i+1][0]-b[k][0]) <= abs(b[k+1][0]-a[i][0])):
                yield j, (a[i], a[i+1], b[k]), j < 5
                i += 1
            else:
                yield j, (a[i], b[k+1], b[k]), j >= 5
                k += 1


def clad(j, x, upright):
    """Whether a cell carries a cushion. `upright` cells stand on the lower row."""
    level = min(j, 9-j)
    if level == 0:              # the lower hem wraps the two ends only
        return x > 63 or (x < -84 and not -114 < x < -103)
    if level == 2:
        if -64 < x < 58:
            return upright
        return not (72 < x < 100 or -102 < x < -76)
    if level > 2 and OPEN[0] < x < OPEN[1]:
        return level == 3 and upright
    return True


def inward(p, d):
    """Move a point off the shell towards the axis of the vault."""
    x, y, z = p
    r = (y*y+(z-7)**2)**.5
    return (x, y-d*y/r, z-d*(z-7)/r)


def shell(m):
    beams = set()
    for n, (j, cell, upright) in enumerate(lattice()):
        x, y, z = (sum(p[i] for p in cell)/3 for i in range(3))
        if not clad(j, x, upright):
            continue
        plant = j in (4, 5) and (72 < x < 97 or -99 < x < -84) or (j == 5 and 58 < x < 64)
        tint = LOUVRE if plant else ETFE[(n*7+j) % 3]
        if m.detail and not plant:
            top = inward((x, y, z), -.38)
            for a, b in zip(cell, cell[1:]+cell[:1]):
                m.tri(a, b, top, tint)
        else:
            m.tri(*cell, tint)
        end = abs(x) > 116
        garden = OPEN[0]-9 < x < OPEN[1]+9 and 1 <= j <= 8
        if end or garden:
            a, b, c = (inward(p, .3) for p in cell)
            m.tri(c, b, a, SOFFIT)
            if m.detail:
                for p, q in zip(cell, cell[1:]+cell[:1]):
                    beams.add((min(p, q), max(p, q)))
    for a, b in sorted(beams):
        m.beam(inward(a, .62), inward(b, .62), .33, TIMBER, 3)


def opening(m):
    """Clad diagonal arches that cross over the garden."""
    def arch(path, r, tint):        # run past each joint so that the elbows close
        for a, b in zip(path, path[1:]):
            e = [(q-p)*.045 for p, q in zip(a, b)]
            m.beam([p-d for p, d in zip(a, e)], [q+d for q, d in zip(b, e)], r, tint, 4)

    k0, k1, k2 = ARC[0], ARC[1], ARC[2]
    for x in range(OPEN[0], OPEN[1]+1, 12):
        for side in (-1, 1):
            for d in (-1, 1):
                if not OPEN[0] <= x+6*d <= OPEN[1]:
                    continue
                path = [(x, 0, k0[1]), (x+3*d, side*k1[0], k1[1]), (x+6*d, side*k2[0], k2[1])]
                arch(path, .62, RIB)
                if m.detail:
                    arch([inward(p, .72) for p in path], .4, TIMBER)


def rings(m):
    """Curved steel edge around each cantilevered mouth."""
    pts = [(e, w, z) for w, z, e in ROWS]
    path = []
    for i in range(10):
        a, b, c, d = pts[max(i-1, 0)], pts[i], pts[i+1], pts[min(i+2, 10)]
        steps = 3 if m.detail else 1
        for s in range(steps):
            t = s/steps
            path.append(tuple(.5*(2*q+(r-p)*t+(2*p-5*q+4*r-s2)*t*t+(3*q-p-3*r+s2)*t**3)
                              for p, q, r, s2 in zip(a, b, c, d)))
    path.append(pts[-1])
    for side in (-1, 1):
        m.rail([(side*x, y, z) for x, y, z in path], .52, RING, 6 if m.detail else 4)


def block(m, west, east, seed):
    """Two storeys of shops between the promenade and the garden slab."""
    mid, length = (west+east)/2, east-west
    m.box(mid, 0, .1, length, 2*WALL, 9.9, SHOP, top=False, bottom=False)
    m.box(mid, 0, 4.75, length, 2*WALL+.9, .75, BRONZE)
    n = round(length/6)
    for f, wall in enumerate((m.wall((west, -WALL), (east, -WALL)),
                              m.wall((east, WALL), (west, WALL)))):
        for i in range(n):
            s = (i+.5)*length/n
            for level, z, h in ((0, .8, 3.5), (1, 5.95, 3.4)):
                if (i*7+level*5+f*3+seed) % 11 < 4:
                    wide = 2.5 if (i+level) % 3 else 4.6
                    wall.panel(s+(i % 3-1)*.4, z, wide, h, warm("a39a88"), .06)
            if m.detail:
                wall.box(s-length/n/2, .1, .55, .6, 9.9, BRONZE_DARK, .2, top=False)
                wall.panel(s, .1, .09, 9.9, BLACK, .1)


def prow(m, side):
    """Overhanging terrace, dark plant louvres and the stepped bank below."""
    def face(p, q, y1, y2, tint, out=0):
        (x1, z1), (x2, z2) = p, q
        a, b = (side*(x1+out), y1, z1), (side*(x1+out), y2, z1)
        c, d = (side*(x2+out), y2, z2), (side*(x2+out), y1, z2)
        m.quad(a, b, c, d, tint) if side > 0 else m.quad(b, a, d, c, tint)

    foot, waist, lip, top = (142, .1), (133.5, 4.2), (139.6, 10), (140, GARDEN)
    w = 13.6
    hull = [(124, .1), foot, waist, lip, top, (124, GARDEN)]
    for s in (-1, 1):
        for (x1, z1), (x2, z2) in zip(hull, hull[1:]):
            tri = [(side*124, s*w, 4.2), (side*x1, s*w, z1), (side*x2, s*w, z2)]
            m.tri(*(tri if s*side < 0 else tri[::-1]), BRONZE)
    face(lip, top, -w, w, BRONZE)
    face(waist, lip, -w, w, BLACK)
    steps = 9 if m.detail else 4
    for i in range(steps):
        a = tuple(p+(q-p)*i/steps for p, q in zip(foot, waist))
        b = tuple(p+(q-p)*(i+1)/steps for p, q in zip(foot, waist))
        mid = tuple(p+(q-p)*.55 for p, q in zip(a, b))
        face(a, mid, -w, w, BRONZE)
        face(mid, b, -w, w, BLACK)
    # Three framed bays, with striped wings on either side.
    def lean(t):
        return tuple(p+(q-p)*t for p, q in zip(waist, lip))
    for y in (-6.3, 0, 6.3):
        for y1, y2, t1, t2 in ((y-2.9, y-2.55, .06, .94), (y+2.55, y+2.9, .06, .94),
                               (y-2.9, y+2.9, .87, .94)):
            face(lean(t1), lean(t2), y1, y2, RING, .12)
    for i in range(7 if m.detail else 3):
        n = 7 if m.detail else 3
        for y in (-11.6, 11.6):
            face(lean((i+.1)/n), lean((i+.62)/n), y-2, y+2, BRONZE, .1)
    if m.detail:
        for z, x in ((1.6, 144.6), (GARDEN+1.05, 139.6)):
            half = 17.6 if z < 5 else w-.3
            m.rail([(side*(x-7), -half, z), (side*x, -half, z), (side*x, half, z),
                    (side*(x-7), half, z)], .06, RING, 3)
        for y in (-7, 7):
            m.beam((side*142.2, y, .9), (side*133.9, y, 5), .1, RING, 3)


def pavilion(m, side):
    """Restaurant below the roof, wrapped in bronze slats."""
    a, b = side*60, side*127
    mid = (a+b)/2
    m.box(mid, 0, GARDEN, 67, 23, 2.7, SHOP, top=False, bottom=False)
    m.box(mid, 0, GARDEN+2.7, 67.8, 22, 3.2, BRONZE_DARK, bottom=False)
    if m.detail:
        for i in range(5):
            m.box(mid, 0, GARDEN+2.9+i*.6, 68.3, 22.5, .22, BRONZE)
    for y in (-8, -3.2, 4.8):
        x = b+side*.06
        q = [(x, y-1.5, GARDEN+.3), (x, y+1.5, GARDEN+.3), (x, y+1.5, GARDEN+2.4), (x, y-1.5, GARDEN+2.4)]
        m.quad(*(q if side > 0 else q[::-1]), warm("a89a80"))
    m.light(side*133, 0, GARDEN+1.6, 13, "ffc98c")


def garden(m):
    m.box(0, 0, 10, 250, 2*WALL+1.4, GARDEN-10, SLAB, top=PAVING)
    m.box(-4, 0, GARDEN, 112, 27.2, .35, LAWN, bottom=False)
    path = [(-60, 0), (-49, -5), (-36, -7), (-23, -2), (-10, 5), (3, 6.5), (16, 1),
            (28, -5.5), (40, -6), (52, 0)]
    for flip in ((1, -1) if m.detail else (1,)):
        for (x1, y1), (x2, y2) in zip(path, path[1:]):
            y1, y2, z = y1*flip, y2*flip, GARDEN+.42+.03*flip
            m.quad((x1, y1-1.1, z), (x2, y2-1.1, z), (x2, y2+1.1, z), (x1, y1+1.1, z), PATH)
    m.box(-7, 0, GARDEN, 8, 5, 3.2, BRONZE)
    for i in range(18):             # fern and bamboo beds between the paths
        x, y = -54+i*5.9, (11.2, -11.4, .4)[i % 3]
        if abs(x+7) > 8 or y != .4:
            r = 2.1+(i*5 % 4)*.35
            m.column(x, y, GARDEN+.3, r, .75+(i % 3)*.35, leaf(("4f7a3d", "7d9a48", "3f6b45")[i*7 % 3]),
                     7 if m.detail else 5, r*.72, phase=i)
    for i in range(26):
        x = -56+i*4.1
        y = (-10.2, 9.6, -2.6, 10.8, 2.4, -9.2)[i % 6]
        if abs(x+7) < 6 and abs(y) < 5:
            continue
        m.tree(x, y, GARDEN+.3, 4.2+(i*7 % 5)*.75, "palm" if i % 4 == 1 else "")
    for x in range(-48, 49, 16):
        m.light(x, 0, GARDEN+1.2, 11, "ffd09a")


def promenade(m):
    """Boardwalk around the hull. The road bridge keeps its gap."""
    for west, east in ((-DECK, ROAD[0]-1), (ROAD[1]+1, DECK)):
        m.box((west+east)/2, 0, -.3, east-west, 37.6, .3+DECK_TOP, "7c6e5e", top=PAVING, bottom=False)
        if m.detail:
            for y in (-18.5, 18.5):
                m.beam((west, y, 1.6), (east, y, 1.6), .06, RING, 3)
                for i in range(int((east-west)//6)+1):
                    m.box(west+.1+i*6, y, DECK_TOP, .12, .12, 1.05, RING, top=False, bottom=False)
    for x in (-120, -90, -60, -30, 0, 28, 76, 104):
        for y in (-16.2, 16.2):
            m.light(x, y, 3.2, 8, "ffc88a")


def build(m):
    promenade(m)
    block(m, -126, ROAD[0], 0)
    block(m, ROAD[1], 126, 4)
    garden(m)
    for side in (-1, 1):
        prow(m, side)
        pavilion(m, side)
    shell(m)
    opening(m)
    rings(m)
