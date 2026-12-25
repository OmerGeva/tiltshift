"""Golden 1 Center, Sacramento. Folded silver skin, raised roof and lifted entry.

X follows the downtown street grid to the southeast. Heights are above the
survey ground at the centre, 9.8 m elevation. The plaza is about a metre
higher and L Street more than three metres lower.
"""
from math import atan2, degrees, hypot
from art import (along, ashlar, curtain, edges, glass, leaf, metal,
                 warm)

PLACE = dict(name="Golden 1 Center", at=[-121.4996261, 38.58026305],
             angle=-18.6, group="arena", order=20,
             view=[6, 2, 11, 17.5, 57, 140], anchor=[0, 0, 36], detail=110,
             replace=[])

# Outer limit of the lidar returns, counterclockwise from the K Street joint.
RIM = [(57,41.5),(50,48),(46,56),(38,64),(31,70),(24,74),(16,76.4),(8,77),
       (-8,77.4),(-16,77.5),(-25,76),(-33,73.5),(-41,70),(-50,67),(-58,62),
       (-64,56),(-68,48),(-71,41),(-73.5,33),(-75.5,25),(-76,16),(-76,8),
       (-75,0),(-74,-8),(-73,-15),(-71.5,-23),(-69,-31),(-65,-38),(-61,-44),
       (-56,-50),(-50,-56),(-44,-61),(-38,-65.5),(-30,-68.5),(-22,-70),
       (-14,-70.5),(0,-70.5),(103,-70.5)]
DRUM = [(62.5,27),(47.5,26.8),(14.2,62.5),(-22,62.7),(-62,25),(-62,-12),
        (-64.8,-14),(-64.8,-20.8),(-52.5,-20.2),(-14.5,-61.5),(23,-63),
        (62.5,-23.5)]
DRUM_OUTLINE = [(62.5,27),(14.2,62.5),(-22,62.7),(-62,25),(-64.8,-20.8),
                (-14.5,-61.5),(23,-63),(62.5,-23.5)]
WING = [(103,-70.5),(103,-14.5),(128,-13),(127,37),(95,37.5),(95,41),(57,41.5)]

RIM_TOP, WING_TOP, DECK, PARAPET = 24.6, 21.6, 19.4, 29.9
SOFFIT = 13.4

SILVER = [metal("c3c9cd"), metal("b2b9be"), metal("cdd2d4")]
LEAN = [metal("8f979e"), metal("9ea5ab")]
SHADOW = metal("7f878e")
SEAM = "7b838a"
FRIT = curtain("93a8ad")
TEAL = glass("2f6d66")
DARK = glass("263a44")
WARM = warm("8a7258")
STEEL = metal("8d959b")
DRUM_SKIN = metal("b4babf")
WHITE = "dcdfde"
KIT = metal("a3a9aa")
STONE = ashlar("b8b2a6")
VINE = leaf("57764a")

# Runs of two to four bays: count, fold family, glazed skin.
RUNS = [(3,0,0),(2,1,0),(3,2,0),(1,1,0),(2,0,0),(3,1,1),(2,2,0),(2,0,1),
        (1,1,0),(3,0,0),(2,2,1),(2,1,0),(2,0,0),(3,2,0)]
# Height as a fraction of the skin, then distance in from the survey limit.
FOLDS = [[(0,1.2),(.20,1.75),(.64,.05),(1,1.35)],
         [(0,1.7),(.30,.75),(.55,1.95),(1,1.35)],
         [(0,.8),(.14,1.55),(.44,.1),(1,1.35)]]


def roof_z(x, y):
    """Least-squares fit to the surveyed roof returns."""
    return 32.73-.00111*(x*x+y*y)


def resample(path, step):
    """Round the traced corners once, then divide into equal cladding bays."""
    q = [path[0]]
    for a, b in zip(path, path[1:]):
        k = min(.25, 2/hypot(b[0]-a[0], b[1]-a[1]))
        q += [along(a, b, k), along(a, b, 1-k)]
    q.append(path[-1])
    lengths = [hypot(b[0]-a[0], b[1]-a[1]) for a, b in zip(q, q[1:])]
    n = round(sum(lengths)/step)
    unit, out, i, used = sum(lengths)/n, [], 0, 0
    for j in range(n+1):
        s = j*unit
        while i < len(lengths)-1 and used+lengths[i] < s:
            used += lengths[i]
            i += 1
        out.append(along(q[i], q[i+1], min(1, (s-used)/lengths[i])))
    return out


def inward(path):
    """Unit direction into the building at each bay line."""
    out = []
    for i in range(len(path)):
        a, b = path[max(0, i-1)], path[min(len(path)-1, i+1)]
        d = hypot(b[0]-a[0], b[1]-a[1])
        out.append((-(b[1]-a[1])/d, (b[0]-a[0])/d))
    return out


def level(profile, z):
    for (a, p), (b, q) in zip(profile, profile[1:]):
        if z <= b+1e-6:
            return p+(q-p)*(z-a)/(b-a)
    return profile[-1][1]


def clip(poly, a, b):
    """Keep the part of a polygon to the left of the directed line a-b."""
    def f(p):
        return (b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0])
    out = []
    for p, q in edges(poly):
        u, v = f(p), f(q)
        if u >= 0:
            out.append(p)
        if u*v < 0:
            out.append(along(p, q, u/(u-v)))
    return out


def skin(m):
    path = resample(RIM, 3.1)
    normal = inward(path)
    n = len(path)-1

    def pt(i, z, d):
        return path[i][0]+normal[i][0]*d, path[i][1]+normal[i][1]*d, z

    def strip(i, z, d, top, e, tint):
        m.quad(pt(i,z,d), pt(i+1,z,d), pt(i+1,top,e), pt(i,top,e), tint)

    def ledge(i, z, d, e, tint, down=False):
        q = pt(i,z,d), pt(i+1,z,d), pt(i+1,z,e), pt(i,z,e)
        m.quad(*(q[::-1] if down else q), tint)

    bays, run = [], 0
    while len(bays) < n:
        count, fold, glazed = RUNS[run % len(RUNS)]
        for _ in range(count):
            i = len(bays)
            if i == n:
                break
            x, y = along(path[i], path[i+1], .5)
            a = degrees(atan2(y, x)) % 360
            entry = 60 < a < 150
            top = WING_TOP if y < -60 and x > 58 else RIM_TOP
            bottom = SOFFIT if entry else 1.7 if a < 205 and a > 60 else 2.7
            south = a > 222 or a < 1
            shape = [(0,1.05),(.45,.75),(1,1.35)] if entry else FOLDS[fold]
            shape = [(bottom+(top-bottom)*t, d) for t, d in shape]
            bays.append((shape, entry, top, bottom, south, glazed and not entry, run, x, y))
        run += 1

    for i, (shape, entry, top, bottom, south, glazed, group, x, y) in enumerate(bays):
        for k, ((z, d), (w, e)) in enumerate(zip(shape, shape[1:])):
            # Panels leaning out toward the top turn down and read darker.
            tint = FRIT if glazed else LEAN[group % 2] if d > e+.4 else SILVER[(group+k) % 3]
            strip(i, z, d, w, e, tint)
            if m.detail:
                # Dark joint beside each panel, plus its smaller horizontal joints.
                def on(t, s, out=.05):
                    a, b = pt(i,z+(w-z)*t,d+(e-d)*t-out), pt(i+1,z+(w-z)*t,d+(e-d)*t-out)
                    return along(a, b, s)
                m.quad(on(0,0), on(0,.035), on(1,.035), on(1,0), SEAM)
                rows = max(1, round((w-z)/3.7))
                for r in range(rows):
                    t = r/rows
                    f = t+.07/(w-z)
                    m.quad(on(t,.035), on(t,1), on(f,1), on(f,.035), SEAM)
        # Shallow coping, open back and roof-level steel catwalk.
        ledge(i, top, 1.35, 1.95, STEEL)
        m.quad(pt(i+1,DECK,1.95), pt(i,DECK,1.95), pt(i,top,1.95), pt(i+1,top,1.95), SHADOW)
        if top == RIM_TOP:
            ledge(i, top-.45, 4.5, 4.85, STEEL)
            if m.detail:
                m.quad(pt(i+1,top-.75,4.85), pt(i,top-.75,4.85), pt(i,top-.45,4.85), pt(i+1,top-.45,4.85), STEEL)
                m.beam(pt(i,top-.55,1.95), pt(i,top-.55,4.6), .1, STEEL, 3)
                m.beam(pt(i,top-.55,1.95), pt(i+1,top-.55,4.6), .07, STEEL, 3)
                if i % 3 == 0:
                    m.beam(pt(i,DECK,4.6), pt(i,top-.6,4.6), .11, STEEL, 4)
        if entry:
            ledge(i, SOFFIT, 1.05, 6.4, SHADOW, True)
        else:
            low = 1.1 if bottom > 2 else .9
            strip(i, -5, .7, low, .7, STONE)
            ledge(i, low, .7, 2.7, STONE)
            green = i % 13 in (2,3,4,5,6)
            strip(i, low, 2.7, bottom, 2.7, VINE if green else DARK)
            ledge(i, bottom, shape[0][1], 2.7, SHADOW, True)
            if south:
                # Street shops occupy the storey exposed by the falling grade.
                lit_bay = (i*7+i//5) % 5 < 2
                w = m.wall(pt(i,0,.7)[:2], pt(i+1,0,.7)[:2])
                # Vertices close to zero follow the terrain, so stop just above it.
                w.panel(w.length/2, -3.1, w.length*.86, 3.45, WARM if lit_bay else DARK, .06)

    # Triangular glass reveals where neighboring folds move past each other.
    for i in range(1, n):
        left, right = bays[i-1], bays[i]
        if left[0] == right[0]:
            continue
        lo = min(left[3], right[3])
        hi = max(left[2], right[2])
        def depth(b, z):
            return level(b[0], z) if b[3]-1e-6 <= z <= b[2]+1e-6 else 2.7
        cuts = sorted({lo, hi, *[z for b in (left, right) for z, _ in b[0]]})
        fine = [cuts[0]]
        for a, b in zip(cuts, cuts[1:]):
            e = 1e-5
            u = depth(left,a+e)-depth(right,a+e)
            v = depth(left,b-e)-depth(right,b-e)
            if u*v < 0:
                fine.append(a+(b-a)*u/(u-v))
            fine.append(b)
        for a, b in zip(fine, fine[1:]):
            e = 1e-5
            p, q = depth(left,a+e), depth(right,a+e)
            r, s = depth(left,b-e), depth(right,b-e)
            if abs(p-q)+abs(r-s) < (.1 if m.detail else .5):
                continue
            face = [pt(i,a,p), pt(i,a,q), pt(i,b,s), pt(i,b,r)]
            # A projecting left bay exposes its reveal toward the right.
            m.quad(*(face if p+r < q+s else face[::-1]), TEAL)
    entrance(m, pt, strip, ledge, [i for i, b in enumerate(bays) if b[1]])
    for i in (0, n):
        shape = bays[min(i, n-1)][0]
        for (z, d), (w, e) in zip(shape, shape[1:]):
            q = pt(i,z,d), pt(i,z,2.8), pt(i,w,2.8), pt(i,w,e)
            m.quad(*(q if i else q[::-1]), SHADOW)
    return path, bays, pt


def entrance(m, pt, strip, ledge, bays):
    """A recessed glass hall. Five taller doors sit between raking columns."""
    first, last = bays[0], bays[-1]+1
    middle = first+round((last-first)*.46)
    doors = range(middle-8, middle+7)       # five doors of three bays
    for i in bays:
        door = i in doors
        foot, head = (6.4, 4.3) if door else (6.4, 6.4)
        strip(i, -3, 6.4, 1, 6.4, STONE)
        strip(i, 1, foot, SOFFIT, head, DARK)
        for j in range(4):
            # Separate occupied panes, seen through the tall dark hall.
            if (i*5+j*3+i//4) % 7 in (0, 3):
                a, b = .06+j*.235, .06+j*.235+.19
                z, w = 1+(SOFFIT-1)*a, 1+(SOFFIT-1)*b
                d, e = foot+(head-foot)*a-.06, foot+(head-foot)*b-.06
                p, q = pt(i,z,d), pt(i+1,z,d)
                r, s = pt(i+1,w,e), pt(i,w,e)
                m.quad(along(p,q,.08), along(p,q,.92), along(s,r,.92), along(s,r,.08), WARM)
        if m.detail:
            m.beam(pt(i,1,foot-.12), pt(i,SOFFIT,head-.12), .08, STEEL, 4)
            for t in (.25,.42,.58,.75,.9):
                z, d = 1+(SOFFIT-1)*t, foot+(head-foot)*t-.1
                strip(i, z, d, z+.13, d, STEEL)
            strip(i, 1.05, foot-.16, 1.22, foot-.16, "d7d8d2")
        if door and (i-doors[0]) % 3 == 0 or i == doors[-1]+1 or (not door and i % 4 == 0):
            # Bent white supports: vertical feet, then a lean below the skin.
            m.beam(pt(i,.4,4.5), pt(i,5.5,4.7), .34, WHITE, 6 if m.detail else 4)
            m.beam(pt(i,5.5,4.7), pt(i,SOFFIT,2.3), .34, WHITE, 6 if m.detail else 4)
        if (i-doors[0]) % 5 == 2:
            m.light(*pt(i,7,3.2), 11, "ffc98c")
    for i, sign in ((first, 1), (last, -1)):
        q = pt(i,-3,1.0), pt(i,-3,6.4), pt(i,SOFFIT,6.4), pt(i,SOFFIT,1.0)
        m.quad(*(q if sign > 0 else q[::-1]), SILVER[1])


def raised_roof(m):
    m.sides(DRUM, DECK, DRUM, PARAPET, DRUM_SKIN)
    inner = [(x*.989, y*.989) for x, y in DRUM]
    for (a, b), (c, d) in zip(edges(DRUM), edges(inner)):
        m.quad((*a,PARAPET), (*b,PARAPET), (*d,PARAPET), (*c,PARAPET), "ced3d4")
        m.quad((*d,27.2), (*c,27.2), (*c,PARAPET), (*d,PARAPET), "c5c9c9")
        if m.detail:
            w = m.wall(a, b)
            count = max(1, round(w.length/2.6))
            for j in range(1, count):
                w.panel(w.length*j/count, DECK, .09, PARAPET-DECK-.35, "9ba3a8", .04)
            w.panel(w.length/2, PARAPET-.38, w.length, .3, "8f989e", .06)
    # Follow the measured crown instead of closing the parapet with a flat lid.
    ring = []
    for a, b in edges(inner):
        count = max(1, round(hypot(b[0]-a[0], b[1]-a[1])/(7 if m.detail else 14)))
        ring += [along(a, b, j/count) for j in range(count)]
    levels = 6 if m.detail else 3
    old = None
    for j in range(1, levels+1):
        t = j/levels
        row = [(x*t, y*t, roof_z(x*t, y*t)) for x, y in ring]
        for k in range(len(row)):
            q = (k+1) % len(row)
            if old is None:
                m.tri((0,0,roof_z(0,0)), row[k], row[q], WHITE)
            else:
                m.quad(old[k], row[k], row[q], old[q], WHITE)
        old = row
    solar(m)


def solar(m):
    """Sixteen fields on the diagonal truss grid, clipped by the roof edge."""
    limit = [(x*.93, y*.93) for x, y in DRUM_OUTLINE]
    h = .5**.5
    def world(p, q):
        return (p-q)*h, (p+q)*h
    pw, qw, gap = 22.2, 19.6, 1.7
    rows = 7 if m.detail else 1
    split = 2 if m.detail else 1
    for i in range(4):
        for j in range(4):
            p = (i-2)*pw+gap/2
            q = -57+j*qw+gap/2
            pitch = (qw-gap)/rows
            for r in range(rows):
                lo = q+r*pitch
                hi = lo+pitch*(.8 if m.detail else 1)
                for s in range(split):
                    left, right = p+s*(pw-gap)/split, p+(s+1)*(pw-gap)/split
                    cell = [world(left,lo), world(right,lo), world(right,hi), world(left,hi)]
                    # The two north corner fields are triangular.
                    cuts = [(world(44.4,2), world(22,22)), (world(-22,22), world(-44.4,2))]
                    for a, b in [*edges(limit), *cuts]:
                        cell = clip(cell, a, b)
                        if len(cell) < 3:
                            break
                    if len(cell) < 3:
                        continue
                    pts = [(x, y, roof_z(x, y)+.22) for x, y in cell]
                    for a, b in zip(pts[1:], pts[2:]):
                        m.tri(pts[0], a, b, metal("35424f"))
    if m.detail:
        # Low guard along the open north edge of the array.
        line = [world(-22+8.8*k, 23) for k in range(6)]
        m.rail([(x,y,roof_z(x,y)+.6) for x, y in line], .06, STEEL, 3)
        for x, y in line:
            m.beam((x,y,roof_z(x,y)), (x,y,roof_z(x,y)+.6), .05, STEEL, 3)


def wing(m):
    """The lower practice and service block toward Seventh Street."""
    for k, (a, b) in enumerate(zip(WING, WING[1:])):
        w = m.wall(a, b)
        top = 22.4 if k in (4, 5) else 20.7
        blind = k in (0, 1, 3, 4)
        m.quad(w.pt(0,-5), w.pt(w.length,-5), w.pt(w.length,top), w.pt(0,top),
               ashlar("c4c1b8") if blind else SILVER[1])
        m.quad(w.pt(w.length,DECK,-.45), w.pt(0,DECK,-.45), w.pt(0,top,-.45), w.pt(w.length,top,-.45), "c9cccb")
        m.quad(w.pt(0,top), w.pt(w.length,top), w.pt(w.length,top,-.45), w.pt(0,top,-.45), STEEL)
        if blind:
            continue
        n = round(w.length/4.2)
        for j in range(n):
            s = w.length*(j+.5)/n
            w.panel(s, -1.2, 3.5, 5.6, WARM if (j*5+k) % 7 in (1, 4) else DARK, .06)
            if j % 3:
                w.panel(s, 7.2, 2.6, 9.1, WARM if (j+k*2) % 9 == 4 else TEAL, .06)
            if m.detail:
                w.panel(w.length*j/n, 5.3, .11, top-5.6, SEAM, .05)
                w.panel(s, 1.5, 3.5, .14, STEEL, .09)
        if m.detail:
            for z in (5, 11.4, 17.3):
                w.panel(w.length/2, z, w.length, .16, SEAM, .075)


def unit(m, x, y, w, d, h, angle=0, tint=KIT):
    m.box(x, y, DECK, w, d, h, tint, angle, "bfc3c1", False)
    if m.detail:
        for a, b in edges([(x-w/2,y-d/2),(x+w/2,y-d/2),(x+w/2,y+d/2),(x-w/2,y+d/2)]):
            if not angle:
                p = m.wall(a, b)
                for j in range(4):
                    p.panel(p.length/2, DECK+h*(.18+.18*j), p.length*.82, .13, SHADOW, .04)
        for s in (-.25, .25):
            m.column(x+s*w*.7, y, DECK+h, min(w,d)*.19, .18, SHADOW, 8)


def equipment(m):
    # Heights use groups of raised returns. Case sizes and louvers are simplified.
    for x, y, w, d, h, a in [
            (-59,-29,7,4.2,3.4,-1.0), (-55,-36,8,4.4,3.5,-.9), (-49,-43,8,4.4,3.3,-.8),
            (-41,-50,8,4,3.1,-.75), (-33,-56,6,3.4,2.4,-.6),
            (36,55,7,4,3.3,-.8), (43,47,7,4,3.2,-.85), (30,61,5,3.4,2.4,-.75),
            (-47,57,4.6,3,2.3,.75), (-56,45,4,2.8,1.9,.8),
            (40,-60,9,4.6,3.4,0), (52,-60,8,4.6,3.2,0), (57,-46,6,5,2.7,.78),
            (101.5,9,7,9,4.4,0), (114,-2.5,10,5,4.1,0), (100.5,-7.5,5,7,3.9,0),
            (86.5,0,9,5.5,2.4,0), (84,-53,10,4,1.9,0), (81,-62,8,3.4,1.8,0),
            (68,-32,4,8,2.4,0), (94,-30,9,5,1.9,0), (97,-21,6,4,2.5,0)]:
        unit(m, x, y, w, d, h, a)
    # Screened mechanical well beside the K Street parapet.
    m.box(84, 27, DECK, 18, 10.4, 1.9, SILVER[1], 0, SHADOW, False)
    if m.detail:
        for x in range(77, 93, 2):
            m.box(x, 27, DECK+1.9, .22, 9.7, .2, STEEL, bottom=False)
        m.rail([(36,56,DECK+1),(44,45,DECK+1),(52,36,DECK+1)], .42, KIT, 6)
        m.rail([(-60,-27,DECK+1),(-51,-39,DECK+1),(-37,-52,DECK+1)], .42, KIT, 6)
        m.rail([(62,-40,DECK+.8),(76,-40,DECK+.8),(76,-12,DECK+.8)], .4, KIT, 6)


def signs(m, bays, pt):
    """Blank blades where the arena carries its tall vertical signs."""
    for angle in (166, 206, 250):
        i = min(range(len(bays)), key=lambda j: abs(degrees(atan2(bays[j][8], bays[j][7])) % 360-angle))
        (x, y, _), (u, v, _) = pt(i,0,1.2), pt(i,0,-1.7)
        a = atan2(v-y, u-x)
        m.box((x+u)/2, (y+v)/2, 6.6, 2.9, .5, 13.8, "28323a", a)


def build(m):
    path, bays, pt = skin(m)
    deck = [pt(i, 0, 1.9)[:2] for i in range(len(path))]+WING[1:-1]
    m.cap(deck, DECK, "c9cccb", holes=[DRUM[::-1]])
    raised_roof(m)
    wing(m)
    equipment(m)
    signs(m, bays, pt)
    for i, b in enumerate(bays):
        if not b[1] and i % 12 == 5:
            m.light(*pt(i, b[3]+.4, -1.2), 8, "d9e2ff")
