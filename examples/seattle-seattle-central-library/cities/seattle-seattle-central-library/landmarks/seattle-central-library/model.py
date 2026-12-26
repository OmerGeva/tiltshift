"""Seattle Central Library, 1000 Fourth Avenue. Local -Y faces Fourth Avenue.

The skin is a chain of flat facets between corners measured from lidar.
Heights are metres above the Fourth Avenue pavement.
"""
from math import ceil, floor
import numpy as np
from art import ashlar, circle, edges, glass, leaf, metal, rectangle, warm, window

PLACE = dict(name="Seattle Central Library", at=[-122.33266359, 47.60667558],
             group="attraction", angle=-58.25, view=[0, 0, 23, 17.75, 62, 102],
             detail=60,
             replace=[[(-35.6, -33), (-31.6, -36.9), (4.2, -36.9), (35.7, -24.9),
                       (35.7, 36.6), (-17.2, 37), (-35.6, 28.6)]],
             lot=dict(ground=[(-36.7, -33.4), (-32, -38), (4.4, -38), (36.8, -25.7),
                              (36.8, 38), (-17.4, 38.1), (-36.7, 29.3)], surface="plaza"))

SKY = glass("9db4c1")        # facets that face the sky
WALL = glass("7890a0")
UNDER = glass("3d5058")      # raking soffits
DEEP = glass("2d3c44")
STEEL = metal("dce5ea")
EDGE = metal("eef2f3")
ROOMS = {WALL: window("74899a"),
         UNDER: window("41535b"), DEEP: window("33434b")}
CONCRETE = ashlar("b9b6ae")
JOINT = "a3a098"
ROOF = "d9d7d0"
CLAD = metal("b7bdc0")
DARK = metal("41484d")

# Headhouse, books box and lower platform, in order of height.
R = [(-17.2, -19.2, 50.55), (27, -19.2, 50.55), (27, 37, 50.55), (-17.2, 37, 50.55)]
H1, H2, H3 = (27, -19.2, 45), (27, 37, 45), (-17.2, 37, 45)
T = [(-35.65, -33.05, 37.45), (19, -33.05, 37.45), (19, 28.6, 37.9), (-35.65, 28.6, 39.3)]
M = [(-35.65, -33.05, 24.3), (19, -33.05, 24.5), (19, 28.6, 25.35), (-35.65, 28.6, 26.05)]
F, FB = (4.2, -36.95, 18.4), (4.2, -36.95, 14.2)
L, LB = (-31.6, -36.95, 18.4), (-31.6, -36.95, 14.2)
K, KB = (-31.6, 18, 19.5), (-31.6, 18, 15.4)
D = (35.7, -24.9, 9.8)
N, G = (35.7, 28.2, 9.8), (35.7, 36.6, 9.8)
C = (-29.4, 34.4, 14.4)      # the crease on Fifth Avenue
E = (25.9, 32, 18.5)
B = (-25.9, 36.6, 9.8)
P = (-25.9, 29.7, 9.8)
Q = (-20.7, -22.5, 9.8)

FACETS = [
    # points, tint, lattice, lit share
    ((T[0], T[1], R[1], R[0]), SKY, 1, 0),
    ((T[3], T[0], R[0], R[3]), SKY, 1, 0),
    ((T[1], H1, R[1]), WALL, 1, 0),
    ((H1, H2, R[2], R[1]), WALL, 1, .05),
    ((H2, H3, R[3], R[2]), WALL, 1, .05),
    ((H3, T[3], R[3]), WALL, 1, 0),
    ((T[1], T[2], H2, H1), UNDER, 1, .04),
    ((T[2], T[3], H3, H2), UNDER, 1, .04),
    ((M[0], M[1], T[1], T[0]), WALL, 1, .13),
    ((M[1], M[2], T[2], T[1]), WALL, 1, .13),
    ((M[2], M[3], T[3], T[2]), WALL, 1, .13),
    ((M[3], M[0], T[0], T[3]), WALL, 1, .13),
    ((L, F, M[1], M[0]), SKY, 1, 0),
    ((F, D, M[1]), DEEP, 1, .16),
    ((D, N, E, M[2], M[1]), SKY, 1, 0),
    ((E, C, M[3], M[2]), SKY, 1, 0),
    ((G, B, C, E), WALL, 1, .12),
    ((N, G, E), DEEP, 0, 0),
    ((K, L, M[0], M[3]), UNDER, 1, .1),
    ((LB, FB, F, L), WALL, 1, .05),
    ((FB, D, F), WALL, 1, 0),
    ((KB, LB, L, K), WALL, 1, .05),
    ((P, KB, K), WALL, 1, 0),
    ((P, K, M[3]), DEEP, 1, .1),
    ((P, M[3], C), DEEP, 1, .1),
    ((B, P, C), DEEP, 0, 0),
    ((Q, D, FB, LB), UNDER, 1, .05),
    ((P, Q, LB, KB), UNDER, 1, .05),
]
HEART = np.array([0, 0, 25.])
CELL, RISE = 1.3, 2.28       # one diamond pane, by eye


def clip(poly, axis, d):
    """Interval of a line {q: q.axis = d} within a convex polygon, as points."""
    hits = []
    for a, b in edges(poly):
        s, t = a @ axis-d, b @ axis-d
        if s*t < 0 or (s == 0) != (t == 0):
            hits.append(a+(b-a)*s/(s-t))
    if len(hits) < 2:
        return None
    i, j = max(((i, j) for i in range(len(hits)) for j in range(i)),
               key=lambda p: np.hypot(*(hits[p[0]]-hits[p[1]])))
    return hits[j], hits[i]


def holds(poly, q):
    return all((b-a)[0]*(q-a)[1]-(b-a)[1]*(q-a)[0] > -.02 for a, b in edges(poly))


def facet(m, index, points, tint, lattice, share):
    p = np.array(points, float)
    n = sum(np.cross(p[i]-p[0], p[i+1]-p[0]) for i in range(1, len(p)-1))
    n /= np.linalg.norm(n)
    if n @ (p.mean(0)-HEART) < 0:
        p, n = p[::-1], -n
    if max(abs((p-p[0]) @ n)) > .05:
        # A few soffits twist slightly. Keep the lattice on their real triangles.
        for i in range(1, len(p)-1):
            facet(m, index, (p[0], p[i], p[i+1]), tint, lattice, share)
        return
    for i in range(1, len(p)-1):
        m.tri(tuple(p[0]), tuple(p[i]), tuple(p[i+1]), tint)
    if not lattice:
        return
    u = np.cross([0, 0, 1.], n)
    u /= np.linalg.norm(u)
    v = np.cross(n, u)
    o = p[0]
    flat = [np.array([(q-o) @ u, (q-o) @ v]) for q in p]

    def lift(q, out):
        return tuple(o+u*q[0]+v*q[1]+n*out)

    step = 1 if m.detail else 3
    axes = [np.array([1/CELL, 1/RISE]), np.array([1/CELL, -1/RISE])]
    for axis in axes:
        d = [q @ axis for q in flat]
        for k in range(ceil(min(d)/step), floor(max(d)/step)+1):
            line = clip(flat, axis, k*step+1e-6)
            if line and np.hypot(*(line[1]-line[0])) > .8:
                m.wire(lift(line[0], .1), lift(line[1], .1), .055 if m.detail else .12, STEEL)
    if share:
        a, b = ([q @ x for q in flat] for x in axes)
        def corner(s, t):
            return np.array([(s+t)*CELL/2, (s-t)*RISE/2])

        def occupied(i, j):
            # Reading rooms gather in small patches instead of whole floors.
            patch = ((i//4)*37+(j//4)*61+index*29+(i//4)*(j//4)*11) % 100
            return (patch < share*170 and (i*7+j*5+index) % 9 < 5 and
                    all(holds(flat, corner(i+x, j+y)) for x in (0, 1) for y in (0, 1)))

        for i in range(floor(min(a)), ceil(max(a))):
            j, end = floor(min(b)), ceil(max(b))
            while j < end:
                k = j
                while k < end and occupied(i, k):
                    k += 1
                if k > j:
                    # Neighboring panes share one strip.
                    m.quad(*(lift(corner(*q), .05) for q in
                             ((i, j), (i, k), (i+1, k), (i+1, j))), ROOMS[tint])
                j = k+1


def skin(m):
    for i, item in enumerate(FACETS):
        facet(m, i, *item)
    # White edge members where two facets meet.
    seen = set()
    for points, *_ in FACETS:
        for a, b in edges(list(points)):
            key = tuple(sorted((a, b)))
            if key not in seen:
                seen.add(key)
                m.wire(a, b, .2, EDGE)


def base(m):
    ring = [q[:2] for q in (Q, D, G, B, P)]
    front, madison, fifth, entry, spring = m.walls(ring)
    m.sides(ring, 0, ring, 9.8, CONCRETE)
    # Two storeys of tall glass along Fourth Avenue and the first Madison bays.
    for wall, start, count in ((front, 0, 32), (madison, 0, 8)):
        width = front.length/32
        wall.panel(start+count*width/2, .25, count*width, 9.25, DEEP, .06)
        for i in range(count):
            s = (i+.5)*width
            for f, (z, h) in enumerate(((.35, 4.75), (5.5, 3.8))):
                if (i//3*5+f*4+i*(2-f)+count) % 7 < (3 if f == 0 else 2):
                    wall.panel(s, z, width-.24, h, warm("8d918c"), .11)
        for i in range(0, count+1, 1 if m.detail else 4):
            m.wire(wall.pt(i*width, .1, .2), wall.pt(i*width, 9.6, .2), .07, STEEL)
        m.wire(wall.pt(0, 5.3, .2), wall.pt(count*width, 5.3, .2), .1, STEEL)
    # Cast concrete rises beside the hill. The street climbs it, the map is flat.
    madison.panel(23.5, .2, 5.6, 5.2, DARK, .06)
    if m.detail:
        for wall, first in ((madison, 18.5), (fifth, 3), (spring, 3)):
            for i in range(int((wall.length-first)/6)+1):
                s = first+i*6
                if not (wall is madison and abs(s-23.5) < 3):
                    wall.panel(s, .1, .12, 9.6, JOINT, .05)
            wall.panel((wall.length+first)/2, 4.9 if wall is not madison else 6.3,
                       wall.length-first, .12, JOINT, .05)
    # Entry canopy and door toward Fourth Avenue. The sign face stays blank.
    front.box(36, 3.1, 7, 3, .35, CLAD, 1.5)
    for x, y, w, d in ((-20, -31.5, 15, 4.5), (10, -29.5, 12, 3)):
        m.box(x, y, .08, w, d, .55, leaf("64794d"), bottom=False)
    for s in (9, 27, 45):
        m.light(*front.xy(s, 2.5), 2.5, 9, "ffd9a0")


def roof(m):
    outer = [q[:2] for q in R]
    deck = [(-16.7, -18.7), (26.5, -18.7), (26.5, 36.5), (-16.7, 36.5)]
    well = rectangle(-8.1, 3.3, 16.2, 10.6)
    # Parapet, set-in deck and an open plant well.
    m.cap(outer, 50.6, EDGE, holes=[deck[::-1]])
    m.sides(deck[::-1], 50.35, deck[::-1], 50.6, ROOF)
    m.cap(deck, 50.35, ROOF, holes=[well[::-1]])
    m.sides(well[::-1], 46.5, well[::-1], 50.35, CLAD)
    m.cap(well, 46.5, "8f9496")
    for x, w in ((-11.6, 7.2), (-3.5, 5.4)):
        m.box(x, 4.4, 46.5, w, 6.6, 4.6 if x < -9 else 3.6, CLAD, bottom=False)
        if m.detail:
            for i in range(2):
                for j in range(2):
                    m.column(x+(i-.5)*w*.48, 4.4+(j-.5)*3.2, 51.1 if x < -9 else 50.1,
                             1.12, .35, DARK, 10)
    # Lift and stair tower, the highest point.
    x, y, w, d = 10.4, -12.2, 13.8, 7.3
    m.box(x, y, 50.35, w, d, 8.9, CLAD, bottom=False)
    m.box(x, y-1.8, 59.25, w, 3.7, .05, ROOF, bottom=False)
    if m.detail:
        for wall in m.walls(rectangle(x, y, w, d)):
            for i in range(1, int(wall.length/1.7)):
                wall.panel(i*wall.length/int(wall.length/1.7), 50.4, .07, 8.75, "a4abae", .04)
            wall.panel(wall.length/2, 59.05, wall.length, .16, EDGE, .05)
    # Slatted screen over the atrium, then the long plant box behind it.
    m.box(10.4, -2.3, 50.35, 13, 12.2, .75, glass("37444b"), bottom=False)
    for i in range(14 if m.detail else 5):
        s = 4.4+(i+.5)*12/(14 if m.detail else 5)
        m.box(s, -2.3, 51.1, .28, 12, .22, CLAD, bottom=False)
    m.box(10.4, 6.6, 50.35, 14, 4.6, 2.7, CLAD, top="cfd2d0", bottom=False)
    m.box(-11.7, -4.9, 50.35, 5.6, 2.1, 1.3, CLAD, bottom=False)
    m.box(-11.5, 18.9, 50.35, 2.8, 5.4, 1.3, CLAD, bottom=False)
    if m.detail:
        # Window washing rail.
        inner = [(-16.45, -17.2), (25.2, -17.2), (25.2, 35.2), (-16.45, 35.2)]
        for a, b in edges(inner):
            m.wire((*a, 50.7), (*b, 50.7), .07, DARK)


def build(m):
    base(m)
    skin(m)
    roof(m)
