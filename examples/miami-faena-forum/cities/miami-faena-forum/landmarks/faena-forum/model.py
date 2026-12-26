"""Faena Forum, 3300 Collins Avenue, Miami Beach.

A drum and a block share one white perforated shell. An inclined plane slices
the foot of the drum to shelter the entry plaza, and the creek end of the block
twists outward as it rises. Collins Avenue is on the negative Y side.
"""
from math import atan2, cos, degrees, hypot, radians, sin

import mapbox_earcut as earcut
import numpy as np
from art import edges, glass, metal, pavers, warm, washed

WHITE = "f2f0ea"
ROOF = "e9e9e5"
SOFFIT = washed("e6ddcf")
FRAME = metal("4b5053")
LOUVRE = metal("5b6062")
PANES = [glass(c) for c in ("56656c", "4c5b63", "62707a")]
ROOMS = [warm("7d7868"), warm("89806b")]
SCREEN = [glass("8fa0a4"), glass("9aa9ab"), glass("83959a")]
PINK = "d99a8c"
STONE = pavers("d8d0c0")
GREEN = "5f7848"

# Survey fit, metres. Zero is the plaza, 0.8 m NAVD88.
CX, CY, R = -2.02, -16.04, 14.29
NORTH = CX + R                      # the drum runs tangent into the north wall
NW, SW, SE = (NORTH, 18.65), (-9.14, 18.71), (-13.585, -1.1)
BLOCK = 22.76
LEAN = 4.2                          # northwest corner, foot to roof
K = 109.9                           # drum meets the recess, local bearing
KNEE = (CX+R*cos(radians(K)), CY+R*sin(radians(K)))
_k = (NORTH-SE[0]) / (KNEE[0]-SE[0])
SEAM = (NORTH, SE[1]+_k*(KNEE[1]-SE[1]))
CUT = -99.2                         # the high side of the sliced foot
DRUM = [(CX+R*cos(radians(K+i*(360-K)/32)), CY+R*sin(radians(K+i*(360-K)/32)))
        for i in range(33)]

PLACE = dict(name="Faena Forum", at=[-80.12421039, 25.80817637], angle=82.22,
             group="attraction", view=[-2, -6, 8.5, 18.95, 64, -47],
             anchor=[-2, -6, BLOCK], detail=70,
             replace=[[NW, SW, SE] + DRUM[::2]],
             lot=dict(surface="plaza",
                      ground=[(13.6, 20), (-10.4, 20.1), (-15, -.8), (-18.2, -9), (-19.6, -20),
                              (-18.4, -27), (-12.8, -33), (-5, -34), (4, -33), (11, -28.5),
                              (13.8, -21)]))


def deck(x, y):
    """The drum roof is one tilted plane."""
    a = radians(82.22)
    u, v = x-CX, y-CY
    east, north = u*cos(a)-v*sin(a), u*sin(a)+v*cos(a)
    return min(BLOCK, 21.40-.0398*east+.0809*north)


def under(x, y):
    """Height of the plane sliced through the foot of the drum."""
    a = radians(CUT)
    return .51*((x-CX)*cos(a)+(y-CY)*sin(a)-1.74)


def clip(ring, a, b, c):
    """Keep the convex part where a*s + b*z >= c."""
    out = []
    for p, q in edges(ring) if ring else ():
        dp, dq = a*p[0]+b*p[1]-c, a*q[0]+b*q[1]-c
        if dp >= 0:
            out.append(p)
        if dp*dq < 0:
            t = dp/(dp-dq)
            out.append((p[0]+(q[0]-p[0])*t, p[1]+(q[1]-p[1])*t))
    return out


def area(ring):
    return sum(a[0]*b[1]-a[1]*b[0] for a, b in edges(ring))/2


def openings(s0, s1, lo, hi, bands, pier=.4, least=.6):
    """Cut a tall slot between piers with oblique bands. The scraps are windows."""
    a, b = s0+pier, s1-pier
    parts = [[(a, lo(a)), (b, lo(b)), (b, hi(b)), (a, hi(a))]]
    for f in bands:
        ends = f(a), f(b)
        if None in ends:
            continue
        (za, half), (zb, _) = ends
        k = (zb-za)/(b-a)
        c = za-k*a
        parts = [w for p in parts for w in (clip(p, -k, 1, c+half), clip(p, k, -1, half-c))
                 if len(w) > 2 and area(w) > least]
    return parts


def line(s, z, slope, half=.42, start=-99, end=99):
    return lambda t: (z+slope*(t-s), half*max(1, abs(slope)*.8)) if start <= t <= end else None


def tone(key, z):
    """One stable tint per window, shared by both levels of detail."""
    n = (key*37+int(z*2.3)*53+key*int(z)*7) % 97
    return ROOMS[n % 2] if n < 23 else PANES[n % 3]


def panel(m, at, outline, holes, recess=.42):
    """A flat piece of shell with real openings nearby and flush panes far off.

    at(s, z, depth) maps the elevation to the map, with depth going inward.
    """
    def fill(ring, paint, depth, inner=()):
        pts = [p for r in [ring, *inner] for p in r]
        ends = np.cumsum([len(r) for r in [ring, *inner]], dtype=np.uint32)
        for tri in earcut.triangulate_float64(np.array(pts, dtype=float), ends).reshape(-1, 3):
            t = [pts[i] for i in tri]
            if area(t) < 0:
                t.reverse()
            m.tri(*[at(*p, depth) for p in t], paint)
    fill(outline, WHITE, 0, [w for w, _ in holes] if m.detail else ())
    for w, paint in holes:
        fill(w, paint, recess if m.detail else -.07)
        if m.detail:
            for p, q in edges(w):
                m.quad(at(*p, 0), at(*q, 0), at(*q, recess), at(*p, recess), WHITE)


def flat(a, b):
    n = hypot(b[0]-a[0], b[1]-a[1])
    c, d = (b[0]-a[0])/n, (b[1]-a[1])/n
    return n, lambda s, z, depth: (a[0]+s*c-depth*d, a[1]+s*d+depth*c, z)


def drum(m):
    step = R*radians((360-K)/32)
    phi = lambda s: K+degrees(s/R)-CUT-360

    def row(k):
        def f(s):
            p = abs(phi(s))
            if p > 101:
                return None
            e = .51*(R*cos(radians(p))-1.74)
            return 9.75+2.6*k-(6.4-e)*(1-.17*k), .5
        return f
    bands = [row(k) for k in range(4)]
    bands += [line(2.4+i*5.9, 5, 1.55, .56, end=34) for i in range(-3, 6)]
    bands += [line(i*8.6, 19, -.95, .5) for i in range(0, 12)]
    bands += [line(46+i*6.4, 5, 1.7, .56, start=50) for i in range(-1, 4)]
    for i, (a, b) in enumerate(zip(DRUM, DRUM[1:])):
        n, at = flat(a, b)
        s0 = i*step
        ends = [max(0, under(*a)), max(0, under(*b))]
        tops = [deck(*a), deck(*b)]

        def lo(s):
            edge = max(0, .51*(R*cos(radians(phi(s)))-1.74))
            return max(edge+1.25, 4.7 if abs(phi(s)) > 62 else 0)
        found = openings(s0, s0+step, lo, lambda s: min(tops)-.85, bands)
        holes = [([((s-s0)*n/step, z) for s, z in w], tone(i, w[0][1])) for w in found]
        panel(m, at, [(0, ends[0]), (n, ends[1]), (n, tops[1]), (0, tops[0])], holes)


def block(m):
    # North, one plane from the drum's tangent to the raked corner.
    n, at = flat((NORTH, CY), NW)
    seam = SEAM[1]-CY
    count = 19
    step = n/count
    bands = [line(0, z, 0, .62) for z in (4.15, 8.05, 12.35, 16.65)]
    bands += [line(s, z, k, .55, s-r, s+r) for s, z, k, r in
              [(4, 18.6, -1.5, 4), (12, 19.2, 1.7, 3.8), (20.5, 19, -1.6, 4), (29, 19.4, 1.5, 3),
               (7, 14.4, 1.4, 3.4), (16, 14.5, -1.3, 3.6), (25.5, 14.4, 1.5, 3.2),
               (3.2, 10.2, -1.7, 3.2), (12.2, 10, 1.5, 3.4), (22, 10.2, -1.4, 3.2),
               (10, 6.1, -1.2, 3), (19, 6, 1.3, 3.2), (27, 6.1, -1.3, 3), (24, 2.4, 1.2, 3.4)]]
    rake = n-LEAN, LEAN/BLOCK
    for i in range(count):
        a, b = i*step, (i+1)*step
        top = [deck(NORTH, CY+s) if s < seam else BLOCK for s in (a, b)]
        ring = clip([(a, 0), (b, 0), (b, top[1]), (a, top[0])], -1, rake[1], -rake[0])
        base = 5 if b < 13 else .85
        holes = []
        for w in openings(a, b, lambda s: base, lambda s: min(top)-1, bands, .45):
            w = clip(w, -1, rake[1], .8-rake[0])
            if len(w) > 2 and area(w) > .5 and (i*5+int(w[0][1]))%13:
                holes.append((w, tone(i+40, w[0][1])))
        panel(m, at, ring, holes)
        if m.detail and i in (3, 5):
            m.wall((NORTH, CY), NW).panel((a+b)/2, .03, 1.35, 2.5, "dfddd6", .04)

    # South, a loose lattice with six-sided openings. Plant louvres at the top.
    n, at = flat(SW, SE)
    bands = [line(1.2+i*5.1, 3.2, 1.45, .62) for i in range(-4, 5)]
    bands += [line(-1.5+i*5.1, 21, -1.45, .62) for i in range(-1, 9)]
    lattice(m, at, n, 11, bands, 80, 14.5)
    # The recess beside the drum.
    n, at = flat(SE, KNEE)
    bands = [line(1, 6.1, .5, .6), line(1, 9.8, -.35, .6), line(3, 13.7, -.3, .9),
             line(2, 3, .3, .6)]
    lattice(m, at, n, 4, bands, 60, 0)


def lattice(m, at, n, count, bands, key, plant):
    step = n/count
    for i in range(count):
        a, b = i*step, (i+1)*step
        holes = []
        for w in openings(a, b, lambda s: 1.1, lambda s: BLOCK-1.1, bands, .4):
            z = sum(p[1] for p in w)/len(w)
            holes.append((w, LOUVRE if z > 15.5 and a >= plant else tone(i+key, w[0][1])))
        panel(m, at, [(a, 0), (b, 0), (b, BLOCK), (a, BLOCK)], holes)


def creek(m):
    """West end. The foot of its north corner sits under the overhanging roof."""
    n = hypot(NW[0]-SW[0], NW[1]-SW[1])

    def at(s, z, depth):
        t = s/n
        return (NW[0]+(SW[0]-NW[0])*t,
                NW[1]+(SW[1]-NW[1])*t-LEAN*(1-t)*(1-z/BLOCK)-depth, z)

    first, last, sill, head = 1.0, 14.4, 8.7, 16.6
    step = (last-first)/6
    panel(m, at, [(0, 0), (first, 0), (first, BLOCK), (0, BLOCK)], [])
    strut = [line(1.2, 21.9, -.56, .42, end=9.7)]
    for i in range(6):
        a, b = first+i*step, first+(i+1)*step
        holes = [(w, tone(i+20, w[0][1])) for w in openings(
            a, b, lambda s: 1.0, lambda s: 7.75, [line(1, 3.5, .1, .5)], .33)]
        panel(m, at, [(a, 0), (b, 0), (b, sill), (a, sill)], holes, .7)
        porch = openings(a, b, lambda s: 17.35, lambda s: 21.85, strut, .24)
        panel(m, at, [(a, head), (b, head), (b, BLOCK), (a, BLOCK)],
              [(w, PANES[i % 3] if i % 4 else ROOMS[0]) for w in porch], 1.5)
        if m.detail:
            for w in porch:
                if min(p[1] for p in w) < 17.5:
                    m.quad(at(a+.26, 17.4, .1), at(b-.26, 17.4, .1),
                           at(b-.26, 18.35, .1), at(a+.26, 18.35, .1), glass("9db8b8"))
        for j in range(3):
            z, y = (sill+(head-sill)*k/3 for k in (j, j+1))
            m.quad(at(a, z, .45), at(b, z, .45), at(b, y, .45), at(a, y, .45),
                   ROOMS[0] if i == 3 and j < 2 else SCREEN[(i+j) % 3])
        if m.detail:
            m.beam(at(a, sill, .42), at(a, head, .42), .07, WHITE, 4)
    for j in (1, 2):
        z = sill+(head-sill)*j/3
        m.beam(at(first, z, .42), at(last, z, .42), .07, WHITE, 4)
    frame = [(first, sill), (last, sill), (last, head), (first, head)]
    for p, q in edges(frame):
        m.quad(at(*p, 0), at(*q, 0), at(*q, .45), at(*p, .45), WHITE)
    step = (n-last)/4
    for i in range(4):
        a, b = last+i*step, last+(i+1)*step
        holes = [(w, tone(i+30, w[0][1])) for w in openings(
            a, b, lambda s: 1.1, lambda s: 21.7,
            [line(0, 4.2, 0, .5), line(0, 8.1, 0, .6), line(0, 14.3, 0, 2.7)], .47)]
        panel(m, at, [(a, 0), (b, 0), (b, BLOCK), (a, BLOCK)], holes)


def roofs(m):
    wells = [(-7.1, 8.5, -3.7, 13.1), (3.6, 7.0, 5.6, 8.4), (3.9, -2.6, 6.6, 1.1),
             (-7.45, 2.6, -5.65, 4.2)]
    rings = [[(a, b), (c, b), (c, d), (a, d)] for a, b, c, d in wells]
    outline = [NW, SW, SE, KNEE, SEAM]
    m.cap(outline, BLOCK, ROOF, rings if m.detail else ())
    for (a, b, c, d), ring in zip(wells, rings):
        if m.detail:
            m.cap(ring, BLOCK-1.1, "8d8c87")
            for p, q in edges(ring):
                m.quad((*q, BLOCK-1.1), (*p, BLOCK-1.1), (*p, BLOCK), (*q, BLOCK), "cfcec8")
            m.box((a+c)/2, (b+d)/2, BLOCK-1.1, (c-a)*.6, (d-b)*.6, .85, metal("a3a8a8"), bottom=False)
            for p, q in edges(ring):
                m.wire((*p, BLOCK+.75), (*q, BLOCK+.75), .025, FRAME)
                m.wire((*p, BLOCK), (*p, BLOCK+.75), .025, FRAME)
        else:
            m.cap(ring, BLOCK+.06, "8d8c87")
    # Step from the level roof to the drum's tilted deck.
    m.quad((*SEAM, deck(*SEAM)), (*KNEE, deck(*KNEE)), (*KNEE, BLOCK), (*SEAM, BLOCK), WHITE)
    rim = DRUM + [SEAM]
    for a, b in edges(rim):
        m.tri((CX, CY, deck(CX, CY)), (*a, deck(*a)), (*b, deck(*b)), ROOF)
    # Narrow drain inside the rim.
    def inset(p, r):
        x, y = CX+(p[0]-CX)*r/R, CY+(p[1]-CY)*r/R
        return x, y, deck(x, y)+.05
    for a, b in zip(DRUM, DRUM[1:]) if m.detail else ():
        m.quad(inset(a, R-.62), inset(a, R-.34), inset(b, R-.34), inset(b, R-.62), "8b9092")
    z = deck(CX, CY)
    m.column(CX, CY, z-.05, 1.15, .27, "d8d9d6", 20 if m.detail else 10)
    m.column(CX, CY, z+.22, .92, .05, glass("6f8790"), 20 if m.detail else 10)


def entry(m):
    """Vaulted shade, glazed doors and the pink stair below the drum."""
    low = [p for p in DRUM if under(*p) > 0]
    i, j = DRUM.index(low[0])-1, DRUM.index(low[-1])+1
    lip = [(*p, max(0, under(*p))) for p in DRUM[i:j+1]]
    for a, b in zip(lip[1:], lip[2:]):
        m.tri(lip[0], b, a, SOFFIT)
    a = radians(CUT)
    c, s = cos(a), sin(a)

    def spot(d, side):          # out from the drum centre, then toward the north
        return CX+d*c-side*s, CY+d*s+side*c
    m.cap([p[:2] for p in lip], .05, STONE)
    p, q = spot(3.75, -12.5), spot(3.75, 12.5)
    m.quad((*p, .05), (*q, .05), (*q, 1.0), (*p, 1.0), "3b3d3e")
    p, q = spot(7.5, -2.6), spot(7.5, 3.4)
    wall = m.wall(p, q)
    for k in range(5):
        wall.panel(wall.length*(k+.5)/5, .08, wall.length/5-.12, 2.6, ROOMS[0] if k in (1, 3) else PANES[1], 0)
    for side in (-2.6, 3.4):
        p, q = spot(5.3, side), spot(7.5, side)
        p, q = (p, q) if side < 0 else (q, p)
        m.quad((*p, .05), (*q, .05), (*q, 2.75), (*p, 2.75), WHITE)
    steps = 14 if m.detail else 5
    for k in range(steps):
        u, v = (radians(CUT+25+28*t/steps) for t in (k, k+1))
        ring = [(CX+r*cos(t), CY+r*sin(t)) for r, t in ((9.9, u), (12.5, u), (12.5, v), (9.9, v))]
        m.prism(ring, .05, .05+2.6*(k+1)/steps, PINK)
    if m.detail:
        for r in (9.9, 12.5):
            path = [(CX+r*cos(radians(CUT+25+7*k)), CY+r*sin(radians(CUT+25+7*k)), 1.0+.65*k)
                    for k in range(4)]
            for a1, b1 in zip(path, path[1:]):
                m.wire(a1, b1, .03, "f3efe8")
            for x, y, z in path:
                m.wire((x, y, z-.95), (x, y, z), .025, "f3efe8")
    for d, side in ((8.6, 0), (10, -6.5), (10, 6)):
        m.light(*spot(d, side), 1.5, 6.2, "ffbd74")


def bridge(m):
    """Glazed link across the recess, two storeys above the service court."""
    n, at = flat(SE, KNEE)
    a, b = at(2.4, 0, 0), at(5.7, 0, 0)
    wide = 3.3
    x, y = at(4.05, 0, -1.0)[:2]
    turn = atan2(b[1]-a[1], b[0]-a[0])
    m.box(x, y, 4.7, wide, 2.6, .35, WHITE, turn)
    m.box(x, y, 5.05, wide-.15, 2.45, 3.6, glass("60737a"), turn, bottom=False, top=False)
    m.box(x, y, 8.65, wide, 2.6, .4, WHITE, turn)


def garden(m):
    """Planting held close to the walls. The avenue and its footway stay live."""
    def bed(p0, p1, r0, r1):
        k = 8 if m.detail else 4
        angles = [radians(CUT+p0+(p1-p0)*i/k) for i in range(k+1)]
        ring = [(CX+r1*cos(t), CY+r1*sin(t)) for t in angles]
        ring += [(CX+r0*cos(t), CY+r0*sin(t)) for t in angles[::-1]]
        m.prism(ring, 0, .32, "6b5a49", GREEN)
    bed(-82, -34, R+.45, R+2.2)
    bed(46, 88, R+.35, R+1.9)
    for x, y, h in [(-17.5, -24.9, 17.4), (-12.7, -30.8, 15)]:
        m.tree(x, y, .1, h, "palm")


def build(m):
    drum(m)
    block(m)
    creek(m)
    roofs(m)
    entry(m)
    bridge(m)
    garden(m)
