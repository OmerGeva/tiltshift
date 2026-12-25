"""Amazon Spheres, three intersecting glass conservatories of 2018.

The origin is under the crown of the middle dome. 7th Avenue is on the
negative Y side and 6th Avenue on the positive. Lidar fixes the centers and
radii. Every dome is the same mathematical solid: 60 pentagons, each glazed
here with 20 flat triangles.
"""
from math import atan2, cos, pi, sin, sqrt, tau

from art import (ashlar, circle, clear_glass, edges, glass, leaf, lit, metal,
                 pavers, warm)

OUTLINE = [
    [-18.8, 6.4], [-19.8, 1.3], [-19.7, -2.6], [-19.1, -5.1], [-17.8, -8.8], [-16.2, -11.4],
    [-18.3, -14.6], [-19.6, -18.4], [-19.8, -22.4], [-19.0, -26.3], [-17.8, -29.0], [-16.1,
    -31.4], [-13.9, -33.5], [-11.3, -35.0], [-8.5, -36.1], [-5.6, -36.6], [-2.6, -36.5], [0.3,
    -35.8], [4.7, -33.4], [8.1, -29.8], [9.8, -26.3], [10.5, -23.3], [10.6, -20.3], [10.0,
    -17.1], [14.9, -13.1], [16.5, -11.0], [18.3, -7.6], [19.1, -5.1], [19.8, -1.3], [19.6, 2.6],
    [18.8, 6.4], [16.5, 11.0], [14.0, 14.0], [11.0, 16.5], [7.1, 18.5], [6.2, 23.0], [3.9,
    26.6], [-0.1, 29.7], [-4.1, 30.9], [-7.5, 30.9], [-11.5, 29.7], [-14.3, 27.8], [-16.6,
    25.2], [-18.3, 21.4], [-18.7, 18.1], [-18.3, 14.7], [-16.6, 10.9]]
LOT = [
    [-22.0, 5.8], [-22.7, 0.1], [-22.0, -5.8], [-19.7, -11.3], [-21.8, -15.4], [-22.7, -20.1],
    [-22.4, -24.8], [-20.9, -29.3], [-19.1, -32.3], [-16.6, -34.9], [-13.8, -37.0], [-10.5,
    -38.5], [-7.1, -39.3], [-3.5, -39.5], [0.0, -38.9], [3.3, -37.7], [7.4, -34.9], [11.2,
    -30.3], [13.2, -24.8], [13.3, -18.4], [16.1, -16.0], [18.9, -12.5], [21.0, -8.8], [22.3,
    -4.5], [22.7, 1.6], [21.0, 8.6], [18.0, 13.9], [13.0, 18.6], [18.2, 18.6], [18.2, 27.6],
    [6.9, 27.6], [2.9, 31.3], [0.2, 32.7], [-2.8, 33.6], [-7.8, 33.8], [-11.9, 32.7], [-14.7,
    31.2], [-17.1, 29.2], [-19.5, 26.1], [-20.8, 23.2], [-21.5, 20.2], [-21.6, 17.1], [-21.1,
    13.9], [-20.0, 11.0]]

PLACE = dict(
    name="Amazon Spheres",
    at=[-122.3395010, 47.6156545],
    angle=139,
    group="attraction",
    view=[-3, -2, 9, 18.4, 52, -108],
    detail=60,
    replace=[OUTLINE],
    lot=dict(ground=LOT, surface="plaza"),
)

EQUATOR = 7.72                          # the three centers share one level
DOMES = [                               # x, y, radius, turn of the pattern
    (0.0, 0.0, 19.72, .21),
    (-4.60, -21.35, 15.15, .55),
    (-5.79, 18.05, 12.85, -.12),
]

PANE = clear_glass("3a8da8")
INNER = clear_glass("2f7f98")          # a second skin gives the glass some body
MULLION = "aab5b3"
STEEL = metal("eef1ec")
CONCRETE = ashlar("cdbf9f")
SLAB = "d8d2c2"
DECK = pavers("948b7b")
DARK = glass("3a4a4d")
ROOM = warm("8d8268")
GREEN = leaf("4f7d3c")
FERN = leaf("6f9a45")
MOSS = leaf("3e6a39")
PAVING = pavers("b9b6ac")


# Small vector helpers.
def add(a, b): return tuple(p + q for p, q in zip(a, b))
def sub(a, b): return tuple(p - q for p, q in zip(a, b))
def mul(a, k): return tuple(p * k for p in a)
def dot(a, b): return sum(p * q for p, q in zip(a, b))
def unit(a): return mul(a, 1 / sqrt(dot(a, a)))


def cross(a, b):
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])


def spin(p, axis, angle):
    c, s = cos(angle), sin(angle)
    return add(add(mul(p, c), mul(cross(axis, p), s)), mul(axis, dot(axis, p) * (1 - c)))


def pentagons():
    """The 60 faces of a pentagonal hexecontahedron, on a unit sphere.

    Its face centers are the corners of a snub dodecahedron. Move one point
    under the icosahedral rotations until its five neighbors are equidistant.
    """
    top = (0., 0., 1.)
    ring = [(2/sqrt(5)*cos(tau*i/5), 2/sqrt(5)*sin(tau*i/5), 1/sqrt(5)) for i in range(5)]
    poles = [top] + ring + [mul(p, -1) for p in [top] + ring]
    a, b = top, ring[0]
    third = unit(add(add(a, b), ring[1]))
    mid = unit(add(a, b))

    def spread(p):
        d = [dot(p, spin(p, a, tau/5)), dot(p, spin(p, third, tau/3)), dot(p, spin(p, mid, pi))]
        return max(d) - min(d)

    seed, step = unit(add(add(mul(a, .5), mul(third, .3)), mul(mid, .2))), .1
    while step > 1e-9:
        u = unit(cross(seed, (0., 1., 0.)))
        v = cross(seed, u)
        tries = [unit(add(seed, add(mul(u, step*cos(tau*i/12)), mul(v, step*sin(tau*i/12)))))
                 for i in range(12)]
        best = min(tries, key=spread)
        if spread(best) < spread(seed):
            seed = best
        else:
            step /= 2
    points = [seed]
    for p in points:                    # grow the orbit to all 60 corners
        for q in (spin(p, a, tau/5), spin(p, third, tau/3)):
            if all(dot(q, r) < 1 - 1e-6 for r in points):
                points.append(q)
    assert len(points) == 60
    faces = []
    for p in points:
        near = sorted(points, key=lambda q: -dot(p, q))[1:6]
        u = unit(cross((.31, .52, .79), p))
        v = cross(p, u)
        near.sort(key=lambda q: atan2(dot(q, v), dot(q, u)))
        edge = max(dot(p, q) for q in near)
        ring = []
        for q, r in edges(near):
            if dot(q, r) > edge - .02:  # three faces meet
                ring.append(unit(add(add(p, q), r)))
            else:                       # five faces meet, on an axis
                ring.append(max(poles, key=lambda t: dot(t, add(add(p, q), r))))
        faces.append((p, ring))
    return faces


FACES = pentagons()


def clip(poly, planes):
    """Keep the part of a convex polygon with n.p >= d for each plane."""
    for n, d in planes:
        out = []
        for a, b in edges(poly):
            s, t = dot(n, a) - d, dot(n, b) - d
            if s >= 0:
                out.append(a)
            if s * t < 0:
                out.append(add(a, mul(sub(b, a), s / (s - t))))
        poly = out
        if len(poly) < 3:
            return []
    return poly


def cut(a, b, planes):
    """The same for a segment."""
    for n, d in planes:
        s, t = dot(n, a) - d, dot(n, b) - d
        if s <= 0 and t <= 0:
            return None
        if s * t < 0:
            p = add(a, mul(sub(b, a), s / (s - t)))
            a, b = (a, p) if s > 0 else (p, b)
    return a, b


def meeting(i, j):
    """Center, axis and radius of the circle shared by two domes."""
    (x, y, r, _), (u, v, s, _) = DOMES[i], DOMES[j]
    span = sqrt((u-x)**2 + (v-y)**2)
    k = (span*span + r*r - s*s) / (2*span)
    n = ((u-x)/span, (v-y)/span, 0.)
    return (x + n[0]*k, y + n[1]*k, EQUATOR), n, sqrt(r*r - k*k)


def limits(i):
    planes = [((0., 0., 1.), 0.)]
    for j in ((1, 2) if i == 0 else (0,)):
        c, n, _ = meeting(i, j)
        planes.append((mul(n, -1), -dot(n, c)))
    return planes


def dome(m, i):
    x, y, radius, turn = DOMES[i]
    planes = limits(i)

    def at(p, k=1.):
        c, s = cos(turn), sin(turn)
        r = radius * k
        return (x + r*(p[0]*c - p[1]*s), y + r*(p[0]*s + p[1]*c), EQUATOR + r*p[2])

    lines, arms = {}, {}
    for hub, ring in FACES:
        for a, b in edges(ring):
            poly = clip([at(p, .975) for p in (a, b, hub)], planes)
            for k in range(1, len(poly) - 1):
                m.tri(poly[0], poly[k], poly[k+1], INNER)
            ab, bh, ha = unit(add(a, b)), unit(add(b, hub)), unit(add(hub, a))
            fan = ((a, ab, ha), (ab, b, bh), (ha, bh, hub), (ha, ab, bh)) if m.detail else (
                (a, ab, hub), (ab, b, hub))
            for tri in fan:
                poly = clip([at(p) for p in tri], planes)
                for k in range(1, len(poly) - 1):
                    m.tri(poly[0], poly[k], poly[k+1], PANE)
                for p, q in edges(tri):
                    key = tuple(sorted((tuple(round(t, 5) for t in p), tuple(round(t, 5) for t in q))))
                    lines[key] = p, q
            arms[tuple(round(t, 5) for t in add(ab, hub))] = hub, ab
    if m.detail:
        for p, q in lines.values():
            piece = cut(at(p, 1.002), at(q, 1.002), planes)
            if piece:
                m.wire(*piece, .075, MULLION)
    else:
        for hub, ring in FACES:         # the pentagons alone from far away
            for a, b in edges(ring):
                if a < b:
                    for p, q in ((a, unit(add(a, b))), (unit(add(a, b)), b)):
                        piece = cut(at(p, 1.002), at(q, 1.002), planes)
                        if piece:
                            m.wire(*piece, .11, MULLION)
    # White branching steel behind the glass, one star in each pentagon.
    for p, q in arms.values():
        piece = cut(at(p, .95), at(q, .955), planes)
        if not piece:
            continue
        if m.detail:
            m.beam(*piece, .36, STEEL, 3, .24)
        else:
            a, b = piece                # a flat strip that faces outward
            side = mul(unit(cross(sub(b, a), sub(a, (x, y, EQUATOR)))), .3)
            m.quad(sub(a, side), add(a, side), add(b, side), sub(b, side), STEEL)


def collar(m, i, j):
    """The heavy steel ring where two domes meet."""
    c, n, r = meeting(i, j)
    side = (-n[1], n[0], 0.)
    count = 40 if m.detail else 20
    ring = [add(c, add(mul(side, r*cos(tau*k/count)), (0., 0., r*sin(tau*k/count))))
            for k in range(count)]
    for a, b in edges(ring):
        piece = cut(a, b, [((0., 0., 1.), 0.)])
        if piece:
            m.beam(*piece, .3, STEEL, 4 if m.detail else 3)


def interior(m):
    n = 28 if m.detail else 12
    m.cap([(x*.985, y*.985) for x, y in floor_line()], .05, "a79f8c")
    # Middle dome: open decks around a core.
    m.column(-1, 0, 0, 5.2, 20.6, CONCRETE, n, cap=DECK)
    for level, (z, r) in enumerate(((4.4, 13.6), (8.8, 12.6), (13.2, 10.6))):
        ring = circle(0, 0, r, n)
        m.prism(ring, z, z + .6, SLAB, cap=DECK, bottom=True)
        inner = circle(0, 0, r - 2.2, n)
        m.sides(inner, z - 3.8, inner, z, CONCRETE)
        # A few occupied bays, the same ones at both levels of detail.
        for k in range(12):
            if (k*5 + level*7) % 12 in (0, 3, 6, 8):
                a = tau * (k + .5) / 12
                w = m.wall(*[((r - 2.1)*cos(t), (r - 2.1)*sin(t)) for t in (a - .17, a + .17)])
                w.panel(w.length/2, z - 3.3, w.length, 2.9, ROOM, .1)
        if m.detail:
            m.edge(ring, z + 1.6, .05, "55605f", 3)
            for k in range(5):
                a = tau*(k*.381966 + level*.17)
                m.ellipsoid((r - .9)*cos(a), (r - .9)*sin(a), z + 1.3, 1.2, .8, .9,
                            (GREEN, FERN)[k % 2], 5, 3, a)
    # The planted wall rises past every deck, toward 6th Avenue.
    for k in range(6 if m.detail else 3):
        step = .13 if m.detail else .26
        a = 1.9 + step*(k + .5)
        m.box(14*cos(a), 14*sin(a), .3, .7, 14*step, 17.2 - (k % 2)*.6,
              (GREEN, MOSS, FERN)[k % 3], a)
    # Side domes: terraces of planting.
    for x, y, r, h in ((-5.2, -24, 8.4, 2.2), (-6.4, -25, 5.0, 5.4), (-6.2, 20.6, 6.6, 2.2),
                       (-6.6, 21.2, 3.8, 5.0)):
        m.column(x, y, 0, r, h, CONCRETE, 16 if m.detail else 8, cap=GREEN)
    for x, y, z, h in ((-10.5, -26, 2.2, 7.5), (1, -25.5, 2.2, 7), (-4.5, -30, 2.2, 6),
                       (-5.5, -23.5, 5.4, 7.5), (-9.5, 18.2, 2.2, 6.5), (-2.2, 21.5, 2.2, 6.5),
                       (-6.6, 21.6, 5, 6)):
        m.tree(x, y, z, h, "Ficus")
    for x, y, z, r in ((-9, -9, 5, 16), (9, 8, 5, 16), (-5, -23, 8.5, 16), (-6, 20, 8, 14)):
        m.light(x, y, z, r, "ffd9a0", False)


def floor_line():
    """Where the glass meets the ground."""
    ring = []
    for k in range(48):
        a = tau * k / 48
        c, s = cos(a), sin(a)
        far = 0
        for x, y, r, _ in DOMES:
            q = r*r - EQUATOR**2
            along = x*c + y*s
            root = q - (x*x + y*y - along*along)
            if root > 0:
                far = max(far, along + sqrt(root))
        ring.append((far*c, far*s))
    return ring


def grounds(m):
    line = floor_line()
    outer = [(x*(1 + 2.6/sqrt(x*x+y*y)), y*(1 + 2.6/sqrt(x*x+y*y))) for x, y in line]
    m.cap(outer, .32, MOSS, [line[::-1]])
    m.sides(outer, 0, outer, .32, CONCRETE)
    m.prism([(x*1.008, y*1.008) for x, y in line], 0, .45, CONCRETE, cap=False)
    m.quad((1, 20.4, .4), (8.4, 20.4, .4), (8.4, 25.8, .4), (1, 25.8, .4), PAVING)
    m.quad((8.4, 20.4, .4), (17.4, 20.4, .1), (17.4, 25.8, .1), (8.4, 25.8, .4), PAVING)
    if m.detail:
        for k in range(46):
            a = tau * k * .381966
            x, y = line[int(a / tau * 48) % 48]
            f = 1 + (1.0 + .9*((k*7) % 5)/4) / sqrt(x*x + y*y)
            if 0 < x*f and 18 < y*f < 28:
                continue
            h = .45 + .4*((k*3) % 4)/3
            m.ellipsoid(x*f, y*f, h, .75 + .1*(k % 4), .7, h, (GREEN, FERN, MOSS)[k % 3], 5, 3, a)
    for x, y, h in ((-19.6, -10.6, 7), (-20.8, 1.6, 6.5), (-20.3, 13.2, 5)):
        m.tree(x, y, 0, h, "Acer")


def canopy(m):
    """The glass roof on white arched posts that leads to the side dome."""
    n = 6 if m.detail else 2
    for y0, y1, z0, z1 in ((19.8, 23.1, 4.9, 5.3), (23.1, 26.4, 5.3, 4.9)):
        m.quad((4.6, y0, z0), (17, y0, z0), (17, y1, z1), (4.6, y1, z1), PANE)
    for y, z in ((19.8, 4.9), (23.1, 5.3), (26.4, 4.9)):
        m.beam((4.6, y, z), (17, y, z), .13, STEEL, 4)
    for k in range(n + 1):
        x = 5 + 12*k/n
        m.beam((x, 19.8, 4.9), (x, 23.1, 5.3), .08, STEEL, 3)
        m.beam((x, 23.1, 5.3), (x, 26.4, 4.9), .08, STEEL, 3)
    for x in (9.5, 16.4):
        for y, d in ((20.6, 1), (25.6, -1)):
            m.beam((x, y, 0), (x, y, 3.2), .14, STEEL, 5 if m.detail else 3)
            m.beam((x, y, 3.2), (x, y - .8*d, 4.9), .1, STEEL, 3)
            if m.detail:
                m.beam((x, y, 3.2), (x, y + 1.6*d, 5.1), .1, STEEL, 3)
    # Portal through the glass. No lettering.
    m.box(4.2, 23.1, 0, 2.6, 4.2, 3.3, STEEL)
    w = m.wall((5.5, 21.0), (5.5, 25.2))
    w.panel(2.1, .1, 3.5, 2.9, DARK, .05)
    if m.detail:
        w.panel(2.1, .1, .1, 2.9, STEEL, .09)
    w.panel(2.1, 2.45, 3.3, .3, lit("ffe2b0"), .1)


def build(m):
    grounds(m)
    interior(m)
    canopy(m)
    collar(m, 0, 1)
    collar(m, 0, 2)
    for i in range(3):
        dome(m, i)
