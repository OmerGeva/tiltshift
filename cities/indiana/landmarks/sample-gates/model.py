"""Sample Gates: two octagonal limestone piers, two pointed side arches.

The gate line runs north to south across the Kirkwood Avenue axis. Local
Y = 0 is that axis, so everything south is a mirror of the north half.
"""
from math import acos, cos, pi, sin

from art import ashlar, circle, lit, metal, pavers, turf

PLACE = dict(name="Sample Gates", at=[-86.5265995, 39.1665370], angle=0,
             group="attraction", view=[0, 0, 3.1, 20.3, 63, 62], detail=52, replace=[])

STONE = ashlar("d8cfbc")
TRIM = "e2dac8"
WEATHERED = "b9b1a1"
NICHE = "958d7e"
IRON = metal("23272a")
BRONZE = metal("4f3a2b")
BRICK = pavers("95604f")
CURB = "d3c8b2"

PIER = 3.7               # pier centre from the axis
ARCH, HALF = 6.3, 1.0    # side arch centre and half opening
SPRING, RISE = 1.95, 1.25
FACE = .4                # half thickness of the arch wall
WALL_END = 8.1


def octagon(y, apothem):
    return circle(0, y, apothem/cos(pi/8), 8, pi/8)


def face(m, points, normal, tint):
    """Fan a convex polygon and wind it towards the given normal."""
    a, b, c = points[:3]
    u = [q-p for p, q in zip(a, b)]
    v = [q-p for p, q in zip(a, c)]
    n = (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])
    if sum(p*q for p, q in zip(n, normal)) < 0:
        points = points[::-1]
    for b, c in zip(points[1:], points[2:]):
        m.tri(points[0], b, c, tint)


def pointed(half, rise, n, grow=0):
    """Two-centred arch from the left springing to the right, about zero."""
    r = (half*half+rise*rise)/(2*half)
    end = acos((r-half)/(r+grow))
    right = [(half-r+(r+grow)*cos(end*i/n), (r+grow)*sin(end*i/n)) for i in range(n+1)]
    return [(-u, v) for u, v in right] + right[-2::-1]


def niche(m, wall, z, width, height):
    """Blind lancet on one face of the upper pier."""
    n = 3 if m.detail else 1
    s, out = wall.length/2, .02
    rise = width*.8
    ring = [(-width/2, z), (width/2, z)]
    ring += [(u, z+height-rise+v) for u, v in pointed(width/2, rise, n)[::-1]]
    points = [wall.pt(s+u, h, out) for u, h in ring]
    face(m, points, (wall.sn, -wall.cs, 0), NICHE)
    if m.detail:
        wall.box(s, z, .035, .06, height-.09, TRIM, .03)
        wall.box(s, z-.07, width+.1, .1, .07, TRIM, .03)


def pier(m, side):
    y = side*PIER
    rings = [(1.12, -.35), (1.12, .42), (.99, .56), (.99, 4.5), (1.12, 4.62),
             (1.12, 4.78), (.77, 5.08), (.77, 6.72), (.89, 6.8), (.89, 6.93)]
    tints = [TRIM, TRIM, STONE, TRIM, TRIM, WEATHERED, STONE, TRIM, TRIM]
    for (a, z), (b, top), tint in zip(rings, rings[1:], tints):
        m.prism(octagon(y, a), z, top, tint, cap=False, roof=octagon(y, b))
    # Stepped stone cap, following the 7.1 to 7.7 m roof returns.
    for a, b, z, top in ((.89, .69, 6.93, 7.12), (.63, .47, 7.12, 7.32),
                         (.41, .27, 7.32, 7.52), (.21, .1, 7.52, 7.68)):
        m.prism(octagon(y, a), z, top, WEATHERED, roof=octagon(y, b))
    # Foliate cross reduced to plain blocks.
    m.box(0, y, 7.68, .13, .13, .38, WEATHERED, bottom=False)
    m.box(0, y, 7.8, .15, .42, .13, WEATHERED)
    m.box(0, y, 7.8, .42, .15, .13, WEATHERED)
    for wall in m.walls(octagon(y, .77)):
        niche(m, wall, 5.24, .36, 1.32)
    for x in (-1, 1):
        lantern(m, x*.99, y, x)
    # Blank bronze tablet on the passage side.
    inner = y-side*1.015
    face(m, [(-.24, inner, 1.35), (.24, inner, 1.35), (.24, inner, 2.05),
             (-.24, inner, 2.05)], (0, -side, 0), BRONZE)


def lantern(m, x, y, out):
    cx = x+out*.36
    m.box(x+out*.03, y, 2.5, .06, .16, .42, IRON)
    m.box(x+out*.2, y, 2.62, .36, .06, .06, IRON)
    m.column(cx, y, 2.6, .05, .16, IRON, 6)
    m.column(cx, y, 2.76, .11, .48, lit("ffd08a"), 6, upper=.19, cap=False)
    m.column(cx, y, 3.24, .25, .2, IRON, 6, upper=.07)
    m.column(cx, y, 3.44, .05, .2, IRON, 6, upper=0)
    if m.detail:
        m.column(cx, y, 3.2, .25, .04, IRON, 6)
        for a, b in zip(circle(cx, y, .12, 6), circle(cx, y, .2, 6)):
            m.beam((*a, 2.76), (*b, 3.24), .014, IRON, 3)
    m.light(cx+out*.12, y, 2.95, 4.2, "ffc680")


def arch_wall(m, side):
    n = 7 if m.detail else 4
    at = lambda x, u, z: (x, side*(ARCH+u), z)
    inner = [(-HALF, -.3)] + [(u, SPRING+v) for u, v in pointed(HALF, RISE, n)] + [(HALF, -.3)]
    outer = [(-HALF-.2, -.3)] + [(u, SPRING+v) for u, v in pointed(HALF, RISE, n, .2)] + [(HALF+.2, -.3)]
    left, right, top = PIER+.9-ARCH, WALL_END-ARCH, 4.12
    for x in (-1, 1):
        f = x*FACE
        normal = (x, 0, 0)
        for a, b in ((left, -HALF-.2), (HALF+.2, right)):
            face(m, [at(f, a, -.3), at(f, b, -.3), at(f, b, top), at(f, a, top)], normal, STONE)
        for (a, z), (b, h) in zip(outer[1:-1], outer[2:-1]):
            face(m, [at(f, a, z), at(f, b, h), at(f, b, top), at(f, a, top)], normal, STONE)
        # Splayed order between the wall face and the inner opening.
        for (a, z), (b, h), (c, w), (d, t) in zip(outer, outer[1:], inner, inner[1:]):
            mid = ((a+b)/2, (z+h)/2)
            inward = (x*.5, -side*mid[0], min(0, SPRING-mid[1]))
            face(m, [at(f, a, z), at(f, b, h), at(x*.2, d, t), at(x*.2, c, w)], inward, TRIM)
        # Projecting hood mould with its two label stops.
        lo = pointed(HALF, RISE, n, .24)
        hi = pointed(HALF, RISE, n, .37)
        g = x*(FACE+.08)
        for (a, z), (b, h), (c, w), (d, t) in zip(lo, lo[1:], hi, hi[1:]):
            p = [(a, SPRING+z), (b, SPRING+h), (d, SPRING+t), (c, SPRING+w)]
            face(m, [at(g, *q) for q in p], normal, WEATHERED)
            up = (0, side*(c+d)/2, (w+t)/2)
            face(m, [at(f, *p[3]), at(f, *p[2]), at(g, *p[2]), at(g, *p[3])], up, WEATHERED)
            if m.detail:
                face(m, [at(f, *p[0]), at(f, *p[1]), at(g, *p[1]), at(g, *p[0])],
                     tuple(-q for q in up), WEATHERED)
        for u in (-HALF-.305, HALF+.305):
            m.box(x*(FACE+.05), side*(ARCH+u), SPRING-.13, .12, .18, .14, WEATHERED)
    for (a, z), (b, h) in zip(inner, inner[1:]):
        inward = (0, -side*(a+b)/2, min(0, SPRING-(z+h)/2))
        face(m, [at(-.2, a, z), at(-.2, b, h), at(.2, b, h), at(.2, a, z)], inward, TRIM)
    # Coping over a corbel table. Its crown is the 4.4 m survey level.
    start, end = PIER+.9, WALL_END+.08
    mid, length = side*(start+end)/2, end-start
    m.box(0, mid, 4.12, 1.0, length, .16, TRIM)
    a = [(-.5, mid-length/2), (.5, mid-length/2), (.5, mid+length/2), (-.5, mid+length/2)]
    b = [(u*.6, v) for u, v in a]
    m.prism(a, 4.28, 4.45, WEATHERED, roof=b)
    if m.detail:
        for x in (-1, 1):
            for i in range(6):
                m.box(x*(FACE+.04), side*(4.95+i*.58), 3.99, .08, .2, .13, TRIM)
    # Outer buttress: two offsets, then the low wall into the planting.
    y0, y1 = sorted((side*(WALL_END-.02), side*8.62))
    yc, d = (y0+y1)/2, y1-y0
    m.box(0, yc, -.3, 1.14, d, .8, TRIM)
    m.box(0, yc, .5, 1.0, d, 2.75, STONE)
    ring = [(-.55, y0), (.55, y0), (.55, y1), (-.55, y1)]
    inner_y, outer_y = side*(WALL_END-.02), side*(WALL_END+.1)
    lean = [(u, outer_y if abs(v) > WALL_END+.1 else inner_y) for u, v in ring]
    m.prism(ring, 3.25, 3.6, WEATHERED, roof=lean)
    # The exposed end of the arch wall, above the buttress.
    e = side*WALL_END
    face(m, [(-FACE, e, 3.2), (FACE, e, 3.2), (FACE, e, 4.12), (-FACE, e, 4.12)],
         (0, side, 0), STONE)
    far = 13.6 if side < 0 else 12.9
    m.box(0, side*(8.6+far)/2, -.3, .42, far-8.6, 1.4, STONE, top=False)
    m.box(0, side*(8.6+far)/2, 1.1, .58, far-8.6, .15, TRIM)


BEDS = [
    [(-14.5, 1.9), (-13.2, 1.9), (-10.4, 3.5), (-10.4, 4.6), (-14.5, 4.6)],
    [(-5.0, 1.9), (-3.6, 1.9), (-3.6, 4.6), (-7.4, 4.6), (-7.4, 3.8)],
    [(6.1, 1.8), (18.2, 1.8), (18.2, 4.5), (4.8, 4.5), (4.8, 3.1)],
]
BLOOMS = ("9c3a3c", "cfa64c", "d9d0bf", "b0683f")


def forecourt(m):
    """Brick mall and its six raised beds, laid on the 4.5 percent slope."""
    with m.drape():
        m.cap([(-23.8, -8), (20, -8), (20, 8), (-23.8, 8)], .17, BRICK)
        for side in (-1, 1):
            for k, bed in enumerate(BEDS):
                ring = [(x, side*y) for x, y in bed][::side]
                cx = sum(p[0] for p in ring)/len(ring)
                cy = sum(p[1] for p in ring)/len(ring)
                soil = [(cx+(x-cx)*(.95 if k == 2 else .82), cy+(y-cy)*.76) for x, y in ring]
                m.prism(ring, 0, .56, CURB, cap=False)
                m.cap(ring, .56, CURB, [soil[::-1]])
                m.cap(soil, .56, turf("566b3c"))
                if m.detail:
                    blooms(m, soil, k)


def inside(ring, x, y, gap=.22):
    for (a, b), (c, d) in zip(ring, ring[1:]+ring[:1]):
        length = ((c-a)**2+(d-b)**2)**.5
        if ((c-a)*(y-b)-(d-b)*(x-a))/length < gap:
            return False
    return True


def blooms(m, soil, k):
    x0, y0 = (min(p[i] for p in soil) for i in (0, 1))
    pitch = .85 if k == 2 else .55
    for i in range(16):
        for j in range(5):
            x, y = x0+.25+i*pitch+.2*(j % 2), y0+.25+j*.52
            if inside(soil, x, y):
                m.ellipsoid(x, y, .6, .21, .21, .14, BLOOMS[(i*3+j*5+k) % 4], 5, 3)


def build(m):
    for side in (-1, 1):
        pier(m, side)
        arch_wall(m, side)
    forecourt(m)
