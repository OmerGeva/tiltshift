"""Three shoulder-to-shoulder slabs lean back from both streets to separate ridges."""
from math import hypot
from art import curtain, glass, warm

PLACE = dict(name="53 West 53rd Street", at=[-73.97815555, 40.76180759], angle=-28.950,
             group="tower", order=82, detail=73, view=[0, 2, 172.8, 16.63, 55.0, -45],
             anchor=[-8, -5, 320], replace=[[-1.44, 1.44, 9, 9]])

SITE = [(-13.4, 30.6), (-13.4, -0.0), (-19.5, -0.0), (-19.5, -30.6), (7.1, -30.6), (7.1, 0.0),
        (19.5, 0.0), (19.5, 7.3), (11.7, 7.3), (11.7, 12.2), (19.5, 12.2), (19.5, 30.6)]

BASE = 24
FLOOR = 4.07  # the curtain shader spaces its rooms the same way
NODES = [38, 70, 100, 138, 176, 214, 250, 288]
BELTS = (140, 218)

FRAME = "87929a"
EDGE = "a2acb1"
PALE = "c3cbce"
GOLD = "b3a88a"
DARK = "343d46"
LOUVER = glass("27333d")
PANE = curtain("446280")
SOUTH = curtain("50718f")

# Each slab: west and east x, then (height, y) up its south and north sides.
# Both lists end at the ridge. The east and west walls stay vertical.
MAIN = (-13.4, -2, [(BASE, -30.6), (38, -30.6), (100, -24.5), (250, -15.5), (320, -5)],
        [(BASE, 30.6), (110, 22), (250, 16), (320, -5)])
EAST = (-2, 7.1, [(BASE, -30.6), (38, -30.6), (100, -21.8), (250, -13), (288, -9)],
        [(BASE, 9), (100, 9), (262, 3), (288, -9)])
WEST = (-19.5, -13.4, [(BASE, -30.6), (38, -30.6), (100, -21.8), (250, -12)],
        [(BASE, 0), (125, -9), (250, -12)])
# Two low peaks share the long slope above 54th Street.
INNER = (-2, 7.1, [(BASE, 4), (100, 9)], [(BASE, 30.6), (100, 9)])
OUTER = (7.1, 19.5, [(BASE, 0), (62, 0), (90, 11.85)], [(BASE, 30.6), (90, 11.85)])


def at(path, z):
    for (a, p), (b, q) in zip(path, path[1:]):
        if z <= b:
            return p+(q-p)*(z-a)/(b-a)
    return path[-1][1]


def rise(path, y):
    """Height at which one leaning side crosses y."""
    for (a, p), (b, q) in zip(path, path[1:]):
        if p != q and min(p, q) <= y <= max(p, q):
            return a+(b-a)*(y-p)/(q-p)
    return path[0][0]


def strip(m, a, b, width, normal, paint, out):
    """A flat bar on a facade plane, centred on the line from a to b."""
    d = [q-p for p, q in zip(a, b)]
    size = hypot(*d)
    if size < .05:
        return
    x, y, z = [v/size for v in d]
    u, v, w = normal
    side = [(v*z-w*y)*width/2, (w*x-u*z)*width/2, (u*y-v*x)*width/2]
    lift = [n*out for n in normal]
    def p(q, s):
        return tuple(c+s*k+n for c, k, n in zip(q, side, lift))
    m.quad(p(a, -1), p(b, -1), p(b, 1), p(a, 1), paint)


def slope(m, slab, face, low=BASE, pane=PANE, bays=5, trim=EDGE, flip=0, crown=None):
    """The street side of one slab, folded where its lean changes."""
    x0, x1, south, north = slab
    path = south if face < 0 else north
    def point(t, z):
        return (x0+(x1-x0)*t, at(path, z), z)
    for (a, p), (b, q) in zip(path, path[1:]):
        if b <= low:
            continue
        a, p = max(a, low), at(path, max(a, low))
        run = hypot(b-a, q-p)
        normal = (0, face*(b-a)/run, -face*(q-p)/run)
        paint = crown[1] if crown and a >= crown[0] else pane
        ring = [(x0, p, a), (x1, p, a), (x1, q, b), (x0, q, b)]
        m.quad(*(ring if face < 0 else ring[::-1]), paint)
        if m.detail:
            for k in range(1, bays):
                strip(m, point(k/bays, a), point(k/bays, b), .16, normal, FRAME, .04)
            for k in range(int(a/FLOOR)+1, int(b/FLOOR)+1):
                if k*FLOOR < b-.8:
                    strip(m, point(0, k*FLOOR), point(1, k*FLOOR), .42, normal, FRAME, .06)
        for z in BELTS:
            if a < z < b:
                strip(m, point(.08, z), point(.92, z), 1.5, normal, LOUVER, .15)
        # One long brace in every tier, broken only at the facade folds.
        levels = [z for z in [BASE]+NODES+[path[-1][0]] if low <= z <= path[-1][0]]
        for i, (l, h) in enumerate(zip(levels, levels[1:])):
            lo, hi = max(l, a), min(h, b)
            if hi-lo < 1 or h-l < 12:
                continue
            def brace(z):
                t = (z-l)/(h-l)
                return point(1-t if (i+flip) % 2 else t, z)
            strip(m, brace(lo), brace(hi), .72, normal, FRAME, .19)
        inset = .48/(x1-x0)
        for t in (inset, 1-inset):
            strip(m, point(t, a), point(t, b), .96, normal, trim, .24)
    top = path[-1][0]
    strip(m, point(0, top-.5), point(1, top-.5), 1, normal, trim, .24)


def gable(m, slab, face, start=BASE, trim=EDGE, tip=None):
    """The upright end wall. Its triangular head makes the skyline peak."""
    x0, x1, south, north = slab
    x = x1 if face > 0 else x0
    top = south[-1][0]
    normal = (face, 0, 0)
    levels = sorted({z for z, _ in south+north if z > start} | {start} | ({tip} if tip else set()))
    for a, b in zip(levels, levels[1:]):
        ring = [(x, at(south, a), a), (x, at(north, a), a),
                (x, at(north, b), b), (x, at(south, b), b)]
        if face < 0:
            ring = ring[::-1]
        paint = PALE if tip and a >= tip else PANE
        m.tri(*ring[:3], paint)
        m.tri(ring[0], ring[2], ring[3], paint)
        # Edge panels narrow to a clean point where the two sides meet.
        for path, s in ((south, 1), (north, -1)):
            foot, head = [s*min(1, (at(north, z)-at(south, z))/2) for z in (a, b)]
            p, q, o = at(path, a), at(path, b), x+face*.24
            ring = [(o, p, a), (o, p+foot, a), (o, q+head, b), (o, q, b)]
            if face*s < 0:
                ring = ring[::-1]
            m.tri(*ring[:3], trim)
            m.tri(ring[0], ring[2], ring[3], trim)
    def across(t, z):
        p, q = at(south, z), at(north, z)
        return (x, p+(q-p)*t, z)
    end = tip or top
    if m.detail:
        for k in range(int(start/FLOOR)+1, int(end/FLOOR)+1):
            strip(m, across(0, k*FLOOR), across(1, k*FLOOR), .42, normal, FRAME, .06)
        for k in range(-13, 14):
            y = k*2.25
            if at(south, start) < y < at(north, start):
                head = min(rise(south, y) if y < south[-1][1] else rise(north, y), end)
                if head > start+1:
                    strip(m, (x, y, start), (x, y, head), .16, normal, FRAME, .04)
    for z in BELTS:
        if start < z < top-20:
            strip(m, across(.06, z), across(.94, z), 1.5, normal, LOUVER, .15)
    # Braces gather at a wandering middle column instead of forming a regular lattice.
    tiers = [z for z in NODES if start <= z < end-12]
    tiers = [start]*(not tiers or tiers[0]-start > 12) + tiers + [end-4]
    drift = (.5, .38, .56, .44, .6, .42, .52, .5, .46, .5)
    for i, (a, b) in enumerate(zip(tiers, tiers[1:])):
        c, d = across(drift[i], a), across(drift[i+1], b)
        strip(m, c, d, .6, normal, FRAME, .17)
        for side in (.03, .97):
            if i % 2:
                strip(m, across(side, a), d, .82, normal, FRAME, .19)
            else:
                strip(m, c, across(side, b), .82, normal, FRAME, .19)


def ridge(m, slab, trim=EDGE):
    x0, x1, south, _ = slab
    z, y = south[-1]
    m.box((x0+x1)/2, y, z-.6, x1-x0+.48, .76, .7, trim, bottom=False)


def base(m):
    m.prism(SITE, -3, BASE, DARK, DARK)
    # The outer wedge spans the notch over the generator building.
    m.quad((11.7, 7.3, BASE), (11.7, 12.2, BASE), (19.5, 12.2, BASE), (19.5, 7.3, BASE), DARK)
    for y, x0, x1, face in ((-30.6, -19.5, 7.1, -1), (30.6, -13.4, 19.5, 1)):
        n = (0, face, 0)
        wall = m.wall((x0, y), (x1, y)) if face < 0 else m.wall((x1, y), (x0, y))
        wide = x1-x0
        wall.panel(wide/2, 6, wide-1.4, BASE-6, glass("303e4a"), .05)
        bays = 9
        for k in range(bays):
            wall.panel((k+.5)*wide/bays, .3, wide/bays-.6, 4.2,
                       warm("77756d") if k in (2, 3, 6) else glass("344550"), .05)
        # Heavy exposed braces meet the pavement under the galleries.
        feet = [x0+wide*t for t in (.02, .24, .62, .98)]
        for x in feet:
            strip(m, (x, y, 5.6), (x, y, BASE), 1.05, n, EDGE, .24)
        for i, (a, b) in enumerate(zip(feet, feet[1:])):
            p, q = (b, a) if i % 2 else (a, b)
            strip(m, (p, y, 5.6), (q, y, BASE), 1.05, n, EDGE, .20)
        strip(m, (x0, y, BASE), (x1, y, BASE), 1.1, n, EDGE, .24)
        wall.box(wide/2, 4.9, wide-.8, 2.4, .42, PALE, 1.2)


def build(m):
    base(m)
    slope(m, MAIN, -1, pane=SOUTH)
    slope(m, MAIN, 1, crown=(250, LOUVER))
    gable(m, MAIN, -1, tip=309)
    gable(m, MAIN, 1, start=62, tip=309)
    slope(m, EAST, -1, pane=SOUTH, bays=4, flip=1)
    slope(m, EAST, 1, low=100, bays=4, flip=1, trim=PALE)
    gable(m, EAST, 1, trim=EDGE)
    slope(m, WEST, -1, pane=SOUTH, bays=3, trim=GOLD)
    slope(m, WEST, 1, bays=3, trim=GOLD)
    gable(m, WEST, -1, trim=GOLD)
    slope(m, INNER, 1, bays=4)
    gable(m, INNER, 1, start=88)
    slope(m, OUTER, 1, bays=6, flip=1)
    slope(m, OUTER, -1, bays=6)
    gable(m, OUTER, 1)
    for slab, trim in ((MAIN, EDGE), (EAST, PALE), (WEST, GOLD), (INNER, EDGE), (OUTER, EDGE)):
        ridge(m, slab, trim)
    for x in (-13, -2.4):
        m.light(x, -5, 320.4, 2.4, "ff8b71", True)
