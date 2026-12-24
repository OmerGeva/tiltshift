"""AT&T Stadium · Arlington, Texas. Two box-truss arches carry a closed white roof
over outward-leaning glass. Local +x follows the long axis toward the east plaza."""
from math import hypot
from art import (along, circle, clear_glass, display, edges, glass, metal, pavers,
                 seats, silvered, warm, window)

PLACE = {'name': 'AT&T Stadium',
 'at': [-97.09283069, 32.74783679],
 'angle': 21,
 'group': 'arena',
 'order': 9,
 'view': [28, 0, 24, 16.95, 63, -78],
 'detail': 190,
 'replace': [],
 'anchor': [0, 0, 86]}

# The survey's plaza datum (174.1 m) is 1.1 m above the interpolated ground at the centre.
UP = 1.1
LEDGE = 30.3
END = 142.5       # straight roof edge over each plaza
GLASS = 137.      # recessed end wall
BAY = 48.         # half width of the central roof bay

# Half outlines read from the four symmetric quadrants of the survey (u, v).
WALL = [(159, 50.5), (157.8, 57.3), (155, 61), (152, 64.4), (149, 68), (146, 71.5), (143, 74.8),
        (140, 77.7), (135, 82), (130, 86.3), (120, 93.7), (110, 100), (100, 104.2), (90, 109),
        (80, 112.4), (60, 118), (40, 120.8), (20, 122), (0, 122.2)]
EAVE = [(151, 50.5), (149, 54.5), (146, 58), (143, 61), (140, 64), (135, 68.5), (130, 73), (125, 77),
        (120, 80.5), (110, 86.7), (100, 92.8), (80, 102.4), (60, 109), (40, 113.9), (20, 116.7), (0, 117.5)]
ARCH = [(137, 44.2), (142, 41), (150, 35.8), (155, 32.9), (160, 29.8), (165, 26.9), (170, 24),
        (175, 20.3), (180, 15), (184, 9)]

ROOF = "e8eae7"
ROOF2 = "e1e4e2"
WHITE = metal("eff1ee")
SOFFIT = "aeb5b7"
STEEL = metal("d3d9da")
MULLION = metal("aebabd")
CONCRETE = "b9b6ae"
DARK = glass("3d525b")
PANES = [silvered("7fa2aa"), silvered("8badb3"), silvered("7698a2"), silvered("94b3b7")]
ROOM = window("84a0a4")
NAVY = seats("34465f")


def shell(x, y):
    """Fixed roof surface, a least-squares fit to the survey."""
    a, b = (x/100)**2, (y/100)**2
    return UP+78.2-15.3*a-20.6*b-.6*a*a-1.8*a*b-2.2*b*b


def leaf_top(x, y):
    """Closed retractable panels, fitted separately."""
    a, b = (x/100)**2, (y/100)**2
    return UP+82.6-15.9*a-20.6*b+2.1*a*a-3.1*a*b+1.6*b*b


def resample(half, n):
    """Mirror a half outline and space n edges evenly, east tip to west tip."""
    path = half+[(-x, y) for x, y in half[-2::-1]]
    run = [0]
    for a, b in zip(path, path[1:]):
        run.append(run[-1]+hypot(b[0]-a[0], b[1]-a[1]))
    out, k = [], 0
    for i in range(n+1):
        s = run[-1]*i/n
        while k < len(path)-2 and run[k+1] < s:
            k += 1
        out.append(along(path[k], path[k+1], (s-run[k])/(run[k+1]-run[k])))
    return out


def inset(path, d):
    """Move an outline toward the field, keeping both ends on their inner wall."""
    out = []
    for i, p in enumerate(path):
        a, b = path[max(0, i-1)], path[min(len(path)-1, i+1)]
        k = hypot(b[0]-a[0], b[1]-a[1])
        out.append((p[0]-(b[1]-a[1])/k*d, p[1]+(b[0]-a[0])/k*d))
    out[0], out[-1] = (out[0][0], 50.5), (out[-1][0], 50.5)
    return out


def turn(s, p):
    return (s*p[0], s*p[1], *p[2:])


def patch(m, s, a, b, c, d, tint):
    m.quad(*(turn(s, p) for p in (a, b, c, d)), tint)


def rod(m, s, a, b, r, tint):
    m.wire(turn(s, a), turn(s, b), r, tint)


def side(m, s):
    """One long glass flank, its ledge, clerestory and overhanging roof edge."""
    n = 60 if m.detail else 20
    rows = 8 if m.detail else 3
    top, eave = resample(WALL, n), resample(EAVE, n)
    foot, inner = inset(top, 7.4), inset(eave, 3.6)
    hi, z0 = UP+LEDGE, UP
    def pt(i, t):
        return (*along(foot[i], top[i], t), z0+t*(hi-z0))
    for i in range(n):
        patch(m, s, (*foot[i], -8), (*foot[i+1], -8), pt(i+1, 0), pt(i, 0), CONCRETE)
        for r in range(rows):
            tone = PANES[(5*(i//2)+3*r+(i*r)//7) % 4] if m.detail else PANES[(i+r) % 2]
            patch(m, s, pt(i, r/rows), pt(i+1, r/rows), pt(i+1, (r+1)/rows), pt(i, (r+1)/rows), tone)
        patch(m, s, (*top[i], hi), (*top[i+1], hi), (*inner[i+1], hi), (*inner[i], hi), "c9cdca")
        e, f = shell(*eave[i]), shell(*eave[i+1])
        patch(m, s, (*inner[i], hi), (*inner[i+1], hi), (*inner[i+1], f-1.6), (*inner[i], e-1.6), DARK)
        patch(m, s, (*inner[i], e-1.6), (*inner[i+1], f-1.6), (*eave[i+1], f-1.6), (*eave[i], e-1.6), SOFFIT)
        patch(m, s, (*eave[i], e-1.6), (*eave[i+1], f-1.6), (*eave[i+1], f), (*eave[i], e), WHITE)
    # Occupied rooms keep the same places at both distances. The coarse facets
    # share every third vertex of the fine ones.
    fine = resample(WALL, 60)
    low = inset(fine, 7.4)
    step = 1 if m.detail else 3
    for i in range(1, 59):
        for r in range(1, 7):
            if (i*37+r*61+i*r*13+(29 if s < 0 else 0)) % 17 > 1:
                continue
            j = i//step*step
            def at(k, t, d):
                u = (k-j)/step
                p, q = along(low[j], fine[j], t), along(low[j+step], fine[j+step], t)
                x, y = along(p, q, u)
                w = hypot(q[0]-p[0], q[1]-p[1])
                return (x+(q[1]-p[1])/w*d, y-(q[0]-p[0])/w*d, z0+t*(hi-z0))
            a, b = (r+.2)/8, (r+.72)/8
            patch(m, s, at(i+.08, a, .12), at(i+.72, a, .12), at(i+.72, b, .12), at(i+.08, b, .12), ROOM)
    # Horn walls face the plaza beside each arch.
    for q in (0, -1):
        k = 1 if q == 0 else -1
        a, b, c = (k*GLASS, 50.5), foot[q], top[q]
        ring = [(*b, -8), (*a, -8), (*a, hi), (*c, hi), (*b, z0)]
        for j in range(1, 4):
            t = (ring[0], ring[j], ring[j+1]) if k > 0 else (ring[0], ring[j+1], ring[j])
            m.tri(*(turn(s, p) for p in t), PANES[0])
        # Clerestory return under the roof corner.
        p = inner[q]
        x = [(*p, hi), (*a, hi), (*a, shell(*a)-1.6), (*p, shell(*p)-1.6)]
        patch(m, s, *(x if k > 0 else x[::-1]), DARK)
        x = [(k*END, BAY), eave[q]]
        x = x if k > 0 else x[::-1]
        patch(m, s, *[(*v, shell(*v)-1.6) for v in x], *[(*v, shell(*v)) for v in x[::-1]], WHITE)
        x = [(k*GLASS, BAY), (*eave[q],), (k*END, BAY)]
        x = x if k > 0 else x[::-1]
        m.tri(*(turn(s, (*v, shell(*v)-1.6)) for v in x), SOFFIT)
        rod(m, s, (*b, z0), (*c, hi), .28, WHITE)
        if m.detail:
            for r in range(1, 8):
                t = r/8
                e = along(b, c, t)
                rod(m, s, (k*GLASS, 50.38, z0+t*LEDGE), (*e[:1], 50.38, z0+t*LEDGE), .09, MULLION)
    # Slim horizontal shades tie the canted panes together.
    bands = range(1, rows+1) if m.detail else (rows,)
    for r in bands:
        for i in range(n):
            a, b = pt(i, r/rows), pt(i+1, r/rows)
            rod(m, s, a, b, .3 if r == rows else .13, WHITE if r == rows else MULLION)
    if m.detail:
        for i in range(0, n+1, 2):
            rod(m, s, pt(i, 0), pt(i, 1), .1, MULLION)
        for i in range(1, n):
            rod(m, s, (*inner[i], hi), (*inner[i], shell(*eave[i])-1.6), .14, WHITE)
    # A schematic public entry at the middle of each flank. Its position is estimated.
    k = n*9//20
    a, b = foot[k], foot[k+n//20]
    door = m.wall(turn(s, a), turn(s, b))
    span = door.length
    base = -4.9 if s > 0 else 0
    door.box(span/2, base+5.5+UP, span+2, 5, .5, STEEL, 2.4)
    door.panel(span/2, base+UP, span, 5.4, DARK, 1.6)
    for j in range(9):
        if j % 3 != 1:
            door.panel(span*(j+.5)/9, base+UP+.2, span/11, 3.4, warm("b79a72"), 1.7)
    for j in range(4):
        m.light(*door.xy(span*(j+.5)/4, 6), base+UP+3, 9, "ffd6a3")
    return eave


def roof(m, eave):
    n = len(eave)-1
    steps = 7 if m.detail else 3
    ridge = [(max(-END, min(END, x)), BAY) for x, _ in eave]
    for s in (1, -1):
        for i in range(n):
            for j in range(steps):
                p = [along(eave[i], ridge[i], j/steps), along(eave[i+1], ridge[i+1], j/steps),
                     along(eave[i+1], ridge[i+1], (j+1)/steps), along(eave[i], ridge[i], (j+1)/steps)]
                patch(m, s, *[(*q, shell(*q)) for q in p], ROOF)
    # The middle bay stays below the closed panels.
    xs = [x for x, _ in ridge]
    cols = 8 if m.detail else 4
    for a, b in zip(xs, xs[1:]):
        if a-b < .01:
            continue
        if min(abs(a), abs(b)) < 58:
            # Close the narrow sill beside the panels, over the roof opening.
            for s in (1, -1):
                patch(m, s, *[(x, y, shell(x, y)) for x, y in ((b, 45.4), (a, 45.4), (a, BAY), (b, BAY))], ROOF2)
            continue
        for j in range(cols):
            c, d = BAY*(2*j/cols-1), BAY*(2*(j+1)/cols-1)
            m.quad(*[(x, y, shell(x, y)) for x, y in ((b, c), (a, c), (a, d), (b, d))], ROOF2)
    # Two panels meet over midfield.
    for s in (1, -1):
        nx, ny = (6, 10) if m.detail else (3, 6)
        gx = [.35+67.15*i/nx for i in range(nx+1)]
        gy = [92*j/ny-46 for j in range(ny+1)]
        for a, b in zip(gx, gx[1:]):
            for c, d in zip(gy, gy[1:]):
                patch(m, s, *[(x, y, leaf_top(x, y)) for x, y in ((a, c), (b, c), (b, d), (a, d))], "f3f4f0")
        rim = [(x, -46) for x in gx]+[(67.5, y) for y in gy[1:]]+[(x, 46) for x in gx[-2::-1]]
        rim += [(.35, y) for y in gy[-2:0:-1]]
        for a, b in edges(rim):
            patch(m, s, (*a, shell(*a)-.4), (*b, shell(*b)-.4), (*b, leaf_top(*b)), (*a, leaf_top(*a)), WHITE)
        if m.detail:
            for y in gy[1:-1]:
                for a, b in zip(gx, gx[1:]):
                    rod(m, s, (a, y, leaf_top(a, y)+.05), (b, y, leaf_top(b, y)+.05), .16, "d3d8d7")
        # Panel rails above the arches, ending at the roof edge.
        k = 14 if m.detail else 5
        for y in (-43.8, 43.8):
            for i in range(k):
                a, b = 67.5+75*i/k, 67.5+75*(i+1)/k
                m.beam(turn(s, (a, y, shell(a, y)+.35)), turn(s, (b, y, shell(b, y)+.35)), .5, metal("a5aeb1"), 4)
                if m.detail and i:
                    m.box(*turn(s, (a, y-1.3 if y > 0 else y+1.3)), shell(a, y), .9, 1.8, .7, STEEL)


def arch(m, s, y):
    """The exposed end of a box-truss arch, down to its concrete thrust block."""
    top, low = [], []
    for i, p in enumerate(ARCH):
        a, b = ARCH[max(0, i-1)], ARCH[min(len(ARCH)-1, i+1)]
        k = hypot(b[0]-a[0], b[1]-a[1])
        depth = 10 if i < 7 else [8.4, 6, 3.5][i-7]
        top.append((p[0], p[1]-.5+UP))
        low.append((p[0]+(b[1]-a[1])/k*depth, p[1]-.5-(b[0]-a[0])/k*depth+UP))
    n = 12 if m.detail else 6
    def sample(path, t):
        t *= len(path)-1
        i = min(len(path)-2, int(t))
        return along(path[i], path[i+1], t-i)
    up = [sample(top, i/n) for i in range(n+1)]
    dn = [sample(low, i/n) for i in range(n+1)]
    def p(q, v):
        return turn(s, (q[0], y+v, q[1]))
    k = 4 if m.detail else 3
    for v in (-2.6, 2.6):
        for i in range(n):
            m.beam(p(up[i], v), p(up[i+1], v), .62, STEEL, k)
            m.beam(p(dn[i], v), p(dn[i+1], v), .62, STEEL, k)
            a, b = (up[i], dn[i+1]) if i % 2 else (dn[i], up[i+1])
            m.beam(p(a, v), p(b, v), .3, STEEL, k)
            if m.detail:
                m.beam(p(up[i], v), p(dn[i], v), .27, STEEL, 4)
    for i in range(n+1):
        if m.detail or i % 2:
            m.beam(p(up[i], -2.6), p(up[i], 2.6), .28, STEEL, 4)
            m.beam(p(dn[i], -2.6), p(dn[i], 2.6), .28, STEEL, 4)
        if m.detail and i < n:
            m.beam(p(up[i], -2.6 if i % 2 else 2.6), p(up[i+1], 2.6 if i % 2 else -2.6), .22, STEEL, 4)
    prof = [(174, -3), (199.5, -3), (199, .5), (196, 6), (187, 7), (183, 8.6), (178.5, 4)]
    a = [turn(s, (x, y-5.2, z+UP)) for x, z in prof]
    b = [turn(s, (x, y+5.2, z+UP)) for x, z in prof]
    for i in range(1, len(prof)-1):
        m.tri(a[0], a[i], a[i+1], CONCRETE)
        m.tri(b[0], b[i+1], b[i], CONCRETE)
    for i in range(1, len(prof)):
        j = (i+1) % len(prof)
        m.quad(a[i], b[i], b[j], a[j], CONCRETE)
    m.light(*turn(s, (172, y, 5)), 13, "dfeaff")


def end(m, s):
    """A recessed glass end wall with five tall operable leaves."""
    x, head = GLASS, UP+36.6
    w = m.wall(turn(s, (x, -50.5)), turn(s, (x, 50.5)))
    clear = clear_glass("8fb4c0")
    cuts = [0, 11.5, 23, *[23+11*(i+1) for i in range(5)], 89.5, 101]
    for a, b in zip(cuts, cuts[1:]):
        w.panel((a+b)/2, 0, b-a, head, clear, 0)
    # Unlettered band between the door heads and the roof.
    ys = [-50.5+101*i/10 for i in range(11)]
    for a, b in zip(ys, ys[1:]):
        za, zb = shell(x, a)-1.6, shell(x, b)-1.6
        patch(m, s, (x, a, head), (x, b, head), (x, b, zb), (x, a, za), glass("5c717a"))
        if abs(a+b) < 2*BAY-2:
            c, d = max(-BAY, a), min(BAY, b)
            u, v = shell(END, c), shell(END, d)
            patch(m, s, (x, d, shell(x, d)-1.6), (x, c, shell(x, c)-1.6), (END, c, u-2.2), (END, d, v-2.2), SOFFIT)
            patch(m, s, (END, c, u-2.2), (END, d, v-2.2), (END, d, v), (END, c, u), WHITE)
    for c in cuts[1:-1]:
        w.box(c, 0, .75, 1.1, head, STEEL, .3, False)
    w.box(50.5, head-.5, 101, 1.3, 1.1, WHITE, .3)
    w.box(50.5, UP+6.2, 101, 1.1, .7, STEEL, .3)
    if m.detail:
        for a, b in zip(cuts, cuts[1:]):
            for j in (1, 2, 3):
                q = a+(b-a)*j/4
                m.wire(w.pt(q, 0, .2), w.pt(q, head, .2), .1, MULLION)
        for j in range(1, 9):
            z = UP+6.2+j*3.4
            m.wire(w.pt(0, z, .2), w.pt(101, z, .2), .11, MULLION)
        # Glazed entries below the first transom.
        for j in range(20):
            if j % 4 != 3:
                w.panel(3+j*5, UP+.2, 3.3, 3.5, warm("a98f6c"), .4)
    for j in range(7):
        m.light(*w.xy(8+j*14.2, 9), UP+3, 12, "ffdfb4")
    # Open steel plaza gateways, bent in plan as surveyed.
    for v in (-1, 1):
        path = [(167.5, v*25), (178, v*22), (182, v*32)]
        for z in (12.6, 9.4) if m.detail else (12.6,):
            for a, b in zip(path, path[1:]):
                m.beam(turn(s, (*a, z)), turn(s, (*b, z)), .42, STEEL, 4)
        for a in path+([(172.75, v*23.5), (180, v*27)] if m.detail else []):
            m.beam(turn(s, (*a, -2)), turn(s, (*a, 12.6)), .4, STEEL, 4)
    with m.drape():
        ring = [turn(s, q) for q in ((137, -50), (150, -50), (174, -35), (186, -34), (186, 34), (174, 35),
                                    (150, 50), (137, 50))]
        m.cap(ring, .12, pavers("cfc8ba"))


def bowl(m):
    """The upper seating and centre-hung screens that show through the end glass."""
    def oval(rx, ry, n=24):
        return [(rx*(1 if x > 0 else -1)*abs(x)**.75, ry*(1 if y > 0 else -1)*abs(y)**.75)
                for x, y in circle(0, 0, 1, n)]
    ring = inset(resample(WALL, 20), 9)
    ring = [(min(136.8, max(-136.8, x)), y) for x, y in ring]
    m.cap(ring+[(-x, -y) for x, y in ring], UP+.3, "646d70")
    for x in (-105, 105):
        for y in (-30, 0, 30):
            m.light(x, y, UP+14, 24, "dfe9ff")
    tiers = [((88, 52), (112, 70), 2.2, 11.5), ((100, 66), (118, 82), 15, 27), ]
    for lo, hi, z, h in tiers:
        a, b = oval(*lo), oval(*hi)
        for (p, q), (u, v) in zip(edges(a), edges(b)):
            m.quad((*u, h), (*p, z), (*q, z), (*v, h), NAVY)
            m.quad((*p, z-1.6), (*p, z), (*q, z), (*q, z-1.6), "d6d8d3")
            m.quad((*p, z-1.6), (*q, z-1.6), (*q, z), (*p, z), "d6d8d3")
            m.quad((*u, h-2), (*v, h-2), (*v, h), (*u, h), "8d979b")
    m.box(0, 0, 21, 49, 13, 22, metal("49535a"))
    for s in (1, -1):
        w = m.wall(turn(s, (24.5, -6.5)), turn(s, (24.5, 6.5)))
        w.panel(6.5, 24, 11.8, 9, display("5f87a5"), .1)
        w = m.wall(turn(s, (-24.5, -6.5)), turn(s, (24.5, -6.5)))
        w.panel(24.5, 22, 48, 20, display("5f87a5"), .1)


def build(m):
    eave = side(m, 1)
    side(m, -1)
    roof(m, eave)
    for s in (1, -1):
        end(m, s)
        for y in (-41.4, 41.4):
            arch(m, s, y)
    bowl(m)
