"""Olympiastadion Berlin. Limestone oval of 1936 with a two-tier bowl and the 2004 membrane roof.

The 304.26 by 230.73 m plan, 16.37 m walls, 21.26 m roof edge, 24.65 m Marathon Gate, 68 m roof width, 77 membrane bays, 132 small and 20 large roof supports are published.
The rest is rounded and judged by eye. The real field lies 15 m below ground. The map surface is solid,
so here it sits at street level under flatter tiers. Metres, with the origin on the pitch. +X runs east, away from the gate.
"""
from math import asin, cos, pi, sin, tau
from art import clear_glass, glass, metal, pavers, seats, turf, washed, window

A, B = 152.1, 115.4
WALL, EDGE, FIELD = 16.37, 21.26, .12
GATE = 12.3
BAYS = 77

PLACE = dict(name="Olympiastadion Berlin", at=[13.23951, 52.514653], angle=8.6,
             group="attraction", view=[0, 0, 8, 16.4, 56, 52], detail=90, anchor=[0, 0, 32],
             replace=[[(152.4*cos(tau*i/40), 115.7*sin(tau*i/40)) for i in range(40)]],
             lot=dict(ground=[(158.5*cos(tau*i/48), 121.8*sin(tau*i/48)) for i in range(48)]))

STONE = washed("c9bda3")
STONE_LIGHT = washed("d8cdb5")
STONE_DARK = washed("9f9480")
PATH = pavers("b5a48f")
SHADE = "4b4740"
DARK = "2a2a2b"
LIT = window("6c675c")
MEMBRANE = washed("f4f3ee")
CREASE = washed("dddcd6")
UNDER = washed("d9d5c9")
RING = "a3a6a6"
SOLAR = "2f3a4a"
GLASS = clear_glass("a9c6cf")
STEEL = metal("a5adb0")
SEATS = seats("63686d")
SEATS_DARK = seats("53585d")
AISLE = "a19f98"
TRACK = "2c4fa8"
LINE = "dfe5ee"
GRASS = turf("4f8f3c")
GRASS_LIGHT = turf("5c9d45")
CONCRETE = "a8a69e"
BRONZE = metal("8a6242")

# Lower tier, walkway and upper tier as half length, half width and height.
LOWER = [(95, 58, 1.2), (124, 87.5, 7)]
UPPER = [(125, 88.5, 9), (146.5, 110, 15.8)]
# Roof from its solid rim over the membrane to the glass ring.
ROOF = [(150, 113.2, EDGE), (141.5, 104.6, 21.7), (127, 90.5, 23.6), (111, 74.5, 24.9), (96.5, 60.5, 25), (85.8, 46, 23.6)]
GAP = [18.2, 17.6, 16.2, 14.6, 13, 11.8]


def sweep(b, half, n):
    """Angles around the oval, from one side of the Marathon Gate to the other."""
    e = asin(half/b)
    return [-pi+e+(tau-2*e)*i/n for i in range(n+1)]


def at(a, b, q, z):
    return a*cos(q), b*sin(q), z


def ring(m, inner, outer, n, tint, half=GATE, below=False):
    """Band between two ovals, open at the gate."""
    p = [at(inner[0], inner[1], q, inner[2]) for q in sweep(inner[1], half, n)]
    r = [at(outer[0], outer[1], q, outer[2]) for q in sweep(outer[1], half, n)]
    for i in range(n):
        t = tint(i) if callable(tint) else tint
        if below:
            m.quad(p[i+1], r[i+1], r[i], p[i], t)
        else:
            m.quad(p[i], r[i], r[i+1], p[i+1], t)


def upright(m, a, b, z0, z1, n, tint, half=GATE, inward=False):
    q = sweep(b, half, n)
    for u, v in zip(q, q[1:]):
        p = (at(a, b, u, z0), at(a, b, v, z0), at(a, b, v, z1), at(a, b, u, z1))
        m.quad(*(p[::-1] if inward else p), tint)


def oval(length, r, n):
    """Running track shape: two straights and two half circles."""
    half = length/2
    pts = [(half+r*cos(t), r*sin(t)) for t in [-pi/2+pi*i/n for i in range(n+1)]]
    return pts+[(-x, -y) for x, y in pts]


def field(m):
    z = FIELD
    n = 48 if m.detail else 24
    m.cap([(95.5*cos(tau*i/n), 58.5*sin(tau*i/n)) for i in range(n)], z, CONCRETE)
    k = 14 if m.detail else 7
    m.cap(oval(84.4, 46.4, k), z+.06, TRACK)
    m.cap(oval(84.4, 36.8, k), z+.12, "b9b7ae")
    if m.detail:
        # Lanes, and the runways in both curved ends.
        for r in (38, 39.9, 41.8, 43.7, 45.6):
            a, b = oval(84.4, r, k), oval(84.4, r+.16, k)
            for i in range(len(a)):
                j = (i+1) % len(a)
                m.quad((*a[i], z+.1), (*b[i], z+.1), (*b[j], z+.1), (*a[j], z+.1), LINE)
        for s in (-1, 1):
            m.box(s*62, 0, z+.14, 1.6, 56, .03, TRACK, bottom=False)
            m.box(s*68, 0, z+.14, 1.6, 40, .03, TRACK, bottom=False)
            m.box(s*67, 0, z+.18, 21, 3.6, .03, TRACK, bottom=False)
    strips = 14 if m.detail else 2
    w = 109/strips
    for i in range(strips):
        m.box(-54.5+w*(i+.5), 0, z+.1, w, 69, .1, GRASS if i % 2 else GRASS_LIGHT, bottom=False)
    if m.detail:
        def line(x0, y0, x1, y1):
            m.box((x0+x1)/2, (y0+y1)/2, z+.2, abs(x1-x0)+.22, abs(y1-y0)+.22, .04, "eef2ea", bottom=False)
        for s in (-1, 1):
            line(-52.5, s*34, 52.5, s*34)
            line(s*52.5, -34, s*52.5, 34)
            for d, h in ((16.5, 20.16), (5.5, 9.16)):
                line(s*(52.5-d), -h, s*(52.5-d), h)
                line(s*(52.5-d), -h, s*52.5, -h)
                line(s*(52.5-d), h, s*52.5, h)
            for t in (-3.66, 3.66):
                m.beam((s*52.6, t, z+.2), (s*52.6, t, z+2.7), .09, "f2f2f0", 4)
            m.beam((s*52.6, -3.7, z+2.7), (s*52.6, 3.7, z+2.7), .09, "f2f2f0", 4)
        line(0, -34, 0, 34)
        for i in range(24):
            a, b = tau*i/24, tau*(i+1)/24
            m.quad(*[(r*cos(q), r*sin(q), z+.24) for r, q in ((9.05, a), (9.27, a), (9.27, b), (9.05, b))], "eef2ea")


def bowl(m):
    """Two tiers of grey seats, split by a dark walkway and pale aisles."""
    n = 80 if m.detail else 32
    upright(m, 95, 58, FIELD, 1.2, n if m.detail else 24, CONCRETE, inward=True)
    for (low, high), rows in ((LOWER, 5), (UPPER, 4)):
        rows = rows if m.detail else 1
        steps = [tuple(p+(q-p)*i/rows for p, q in zip(low, high)) for i in range(rows+1)]
        for j, (p, q) in enumerate(zip(steps, steps[1:])):
            ring(m, p, q, n, lambda i: SEATS_DARK if (i//2+j) % 5 == 0 else SEATS)
        if m.detail:
            # Stairs between the blocks lie just above the seats.
            for a in sweep(high[1], GATE+3, 38):
                u, v = at(low[0], low[1], a, low[2]+.25), at(high[0], high[1], a, high[2]+.25)
                dx, dy = -sin(a)*.55, cos(a)*.55
                m.quad((u[0]-dx, u[1]-dy, u[2]), (v[0]-dx, v[1]-dy, v[2]), (v[0]+dx, v[1]+dy, v[2]), (u[0]+dx, u[1]+dy, u[2]), AISLE)
    upright(m, 125, 88.5, 7, 8.2, n, DARK, inward=True)
    upright(m, 124.6, 88.1, 8.2, 9.1, n, STONE_LIGHT, inward=True)
    # The back of the upper tier shows between the outer wall and the roof.
    ring(m, (UPPER[0][0], UPPER[0][1], 8.6), (146.5, 110, 15.4), n//2, SHADE, below=True)
    # Cut faces beside the gate.
    for s in (-1, 1):
        prof = LOWER+UPPER+[(149, 112, 15.8)]
        pts = [(-(a*(1-(GATE/b)**2)**.5), s*GATE, z) for a, b, z in prof]
        base = [(pts[0][0], s*GATE, FIELD), (pts[-1][0], s*GATE, FIELD)]
        path = [base[0]]+pts+[base[1]]
        for p, q in zip(path[1:], path[2:]):
            t = (base[0], p, q) if s < 0 else (base[0], q, p)
            m.tri(*t, STONE)


def marathon_gate(m):
    """Open west end: two stone pylons and a terrace with the fire bowl."""
    for s in (-1, 1):
        m.box(-150, s*(GATE+3.6), 0, 7.6, 7.2, 18.2, STONE_LIGHT, bottom=False)
        if m.detail:
            for z in (3, 6, 9, 12, 15):
                m.box(-150, s*(GATE+3.6), z, 7.66, 7.26, .08, STONE_DARK, top=False, bottom=False)
    m.box(-124, 0, .14, 60, 2*GATE, .1, PATH, bottom=False)
    m.box(-151, 0, .2, 4, 2*GATE, .3, STONE_LIGHT, bottom=False)
    m.box(-123, 0, .15, 8, 7.4, 1.4, STONE_LIGHT, bottom=False)
    for i in range(3):
        a = tau*i/3
        m.beam((-123+1.1*cos(a), 1.1*sin(a), 1.5), (-123+1.1*cos(a), 1.1*sin(a), 4.2), .17, "6d6a64", 4)
    m.lathe(-123, 0, [(.2, 4), (1.4, 4.2), (1.7, 5)], BRONZE, 14 if m.detail else 6)
    m.lathe(-123, 0, [(1.6, 5), (.2, 4.6)], DARK, 14 if m.detail else 6)


def facade(m):
    """Colonnade of square limestone piers around two open walkways."""
    n = 132 if m.detail else 66
    q = sweep(B, GATE+7.4, n)
    back = n//2 if m.detail else 33
    upright(m, A-6.4, B-6.4, 0, 14.9, back, STONE_DARK, GATE+6)
    ring(m, (A-6.6, B-6.6, 7), (A-1.2, B-1.2, 7), back, STONE, GATE+6)
    upright(m, A-1.2, B-1.2, 6.3, 7.1, back, STONE_LIGHT, GATE+6)
    if m.detail:
        ring(m, (A-6.6, B-6.6, 6.3), (A-1.2, B-1.2, 6.3), back, SHADE, GATE+6, True)
    # Main cornice, the terrace on top and its inner parapet.
    upright(m, A, B, 14.7, WALL, back, STONE_LIGHT, GATE+6)
    ring(m, (A-6.6, B-6.6, 14.7), (A, B, 14.7), back, SHADE, GATE+6, True)
    ring(m, (A-5.8, B-5.8, WALL), (A, B, WALL), back, STONE_LIGHT, GATE+6)
    for i, a in enumerate(q):
        x, y, _ = at(A-1, B-1, a, 0)
        # Each pier faces straight out from the oval.
        nx, ny = cos(a)/A, sin(a)/B
        k = (nx*nx+ny*ny)**.5
        nx, ny = nx/k, ny/k
        ring4 = [(x+u*nx-v*ny, y+u*ny+v*nx) for u, v in ((-1.1, -.8), (1.1, -.8), (1.1, .8), (-1.1, .8))]
        m.prism(ring4, 0, 14.8, STONE_LIGHT if i % 7 else STONE, cap=False)
        if i == len(q)-1:
            break
        b = (a+q[i+1])/2
        x, y, _ = at(A-6.3, B-6.3, b, 0)
        w = m.wall((x+ny*2, y-nx*2), (x-ny*2, y+nx*2))
        w.panel(2, 0, 2.6, 4.2, DARK if (i*5) % 7 else LIT, .1)
        if m.detail:
            w.panel(2, 8.4, 1.5, 3.4, LIT if (i*3) % 8 < 3 else DARK, .1)


def roof(m):
    """Membrane in shallow bays between a grey rim and the clear glass ring."""
    n = BAYS if m.detail else 38

    def grid(j, count, lift=0):
        a, b, z = ROOF[j]
        return [at(a, b, q, z+lift*(i % 2)) for i, q in enumerate(sweep(b, GAP[j], count))]
    # Solid rim with the solar panels laid on it since the renovation.
    p, r = grid(0, n), grid(1, n)
    for i in range(n):
        m.quad(r[i], p[i], p[i+1], r[i+1], RING)
        m.quad(r[i+1], p[i+1], p[i], r[i], UNDER)
        lift = [tuple(c+(0, 0, .22)[k] for k, c in enumerate(v)) for v in (r[i], p[i], p[i+1], r[i+1])]

        def mix(u, v):
            return tuple((lift[0][k]*(1-u)+lift[1][k]*u)*(1-v)+(lift[3][k]*(1-u)+lift[2][k]*u)*v for k in range(3))
        if (i*3) % 11:
            m.quad(mix(.28, .12), mix(.8, .12), mix(.8, .88), mix(.28, .88), SOLAR)
    upright(m, 150, 113.2, EDGE-1, EDGE, n, RING, GAP[0])
    upright(m, 150, 113.2, EDGE-1, EDGE, n, SHADE, GAP[0], True)
    # Each bay swells between its two steel trusses.
    k = 2 if m.detail else 1
    swell = (.2, 1, 1.1, .5)
    rows = [grid(j, n*k, swell[j-1] if m.detail else 0) for j in range(1, 5)]
    for p, r in zip(rows[1:], rows):
        for i in range(n*k):
            m.quad(p[i], r[i], r[i+1], p[i+1], MEMBRANE)
    flat = [grid(1, n), grid(4, n)]
    for i in range(n):
        q = [(x, y, z-2.6*(j in (1, 2))-.5) for j, (x, y, z) in enumerate((flat[1][i+1], flat[0][i+1], flat[0][i], flat[1][i]))]
        m.quad(*q, UNDER)
    if m.detail:
        for i in range(0, n+1):
            path = [rows[j][i*k] for j in range(4)]
            for u, v in zip(path, path[1:]):
                m.quad((u[0], u[1], u[2]+.12), (v[0], v[1], v[2]+.12), (v[0]+.35, v[1]+.35, v[2]+.12), (u[0]+.35, u[1]+.35, u[2]+.12), CREASE)
                m.quad((u[0]+.35, u[1]+.35, u[2]+.12), (v[0]+.35, v[1]+.35, v[2]+.12), (v[0], v[1], v[2]+.12), (u[0], u[1], u[2]+.12), CREASE)
    p, r = grid(5, n), grid(4, n)
    for i in range(n):
        m.quad(p[i], r[i], r[i+1], p[i+1], GLASS)
    # Steel grid that carries the glass.
    for f, w in (((0, .3), (.33, .13), (.66, .13), (1, .26)) if m.detail else ((0, .4), (1, .4))):
        path = [tuple(a+(b-a)*f for a, b in zip(u, v)) for u, v in zip(r, p)]
        for u, v in zip(path, path[1:]):
            m.beam(u, v, w, STEEL, 3)
    for i in range(0, n+1, 1 if m.detail else 3):
        m.beam(r[i], p[i], .12 if m.detail else .25, STEEL, 3)
    # Trusses close both ends beside the gate.
    for e in (0, -1):
        ends = [grid(j, n)[e] for j in range(6)]
        for u, v in zip(ends, ends[1:]):
            m.beam(u, v, .4, STEEL, 4 if m.detail else 3)
            if m.detail:
                m.beam((u[0], u[1], u[2]-2), (v[0], v[1], v[2]-2 if v[2] > 24 else v[2]), .22, STEEL, 4)
                m.beam(u, (v[0], v[1], v[2]-1.6), .15, STEEL, 3)


def supports(m):
    """Twenty slim columns branch under the roof. Small posts line the outer wall."""
    for a in sweep(103, 26, 19):
        x, y, _ = at(139, 102, a, 0)
        m.beam((x, y, 10.6), (x, y, 17.5), .2, STEEL, 5 if m.detail else 3)
        if m.detail:
            for u, v in ((-3, -3), (3, -3), (3, 3), (-3, 3)):
                m.beam((x, y, 17.5), (x+u, y+v, 21), .13, STEEL, 3)
    for a in sweep(112, 18, 131 if m.detail else 44):
        x, y, _ = at(148, 111.2, a, 0)
        m.beam((x, y, WALL), (x, y, EDGE-.6), .13 if m.detail else .22, STEEL, 3)
    if m.detail:
        for a in sweep(112, 20, 60):
            x, y, _ = at(149.4, 112.6, a, 0)
            m.wire((x, y, EDGE), (x, y, EDGE+10), .07, "d9dcdc")


def lights(m):
    for i in range(22):
        a = -pi+.2+(tau-.4)*i/21
        x, y, _ = at(A-3.5, B-3.5, a, 0)
        m.light(x, y, 2, 11, "ffd9a2")
    for i in range(16):
        a = -pi+.3+(tau-.6)*i/15
        x, y, _ = at(112, 76, a, 0)
        m.light(x, y, 19, 22, "eaf1ff")
    for x in (-45, -15, 15, 45):
        for y in (-20, 20):
            m.light(x, y, 9, 28, "eef4ff")
    for y in (-8, 8):
        m.light(-140, y, 2, 9, "ffd9a2")
    m.light(-123, 0, 6, 6, "ffb45e")


def build(m):
    n = 64 if m.detail else 32
    ring(m, (A-6, B-6, .2), (157.5, 120.8, .2), n, PATH, .01)
    field(m)
    bowl(m)
    marathon_gate(m)
    facade(m)
    roof(m)
    supports(m)
    lights(m)
