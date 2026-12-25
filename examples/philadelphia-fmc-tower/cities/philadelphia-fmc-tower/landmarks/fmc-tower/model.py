"""FMC Tower, 2929 Walnut Street. Two bowed glass walls joined by folded ends.

The frame points east and north. Heights run from the Walnut Street pavement.
Each wall is a function of position and height, so the glass, its mullions and
its lit rooms all follow the same folds.
"""
from math import hypot, sin, cos, tau
from random import Random
from art import glass, glow, leaf, lit, metal, silvered, warm, washed

STREET = 14.5          # elevation of the pavement in the survey
FOLD = 26-STREET       # the end walls are flat below this
TERRACE = 140-STREET
RIM = 144.1-STREET     # north parapet of the lower block
DECK = 211-STREET
OFFICE = [21.55-STREET+4.367*i for i in range(28)]
HOMES = [144.3-STREET+3.25*i for i in range(25)]

NORTH = [(-33.1, 20.95), (-25, 21.06), (-17, 20.77), (-9, 20.09), (-1, 18.99),
         (7, 17.47), (15, 15.53), (23, 13.3), (30.75, 10.8)]
SETBACK = [(-33.1, 5.9), (-25, 5.85), (-17, 5.43), (-9, 4.62), (-1, 3.4),
           (7, 1.75), (15, -.33), (20, -1.95), (25.7, -3.6)]
SOUTH = [(-38.8, -12.3, -12.4), (-30, -15, -15), (-24, -17.1, -17.1), (-18, -18.4, -18.6),
         (-12, -19.7, -19.8), (-6, -20.9, -21), (0, -21.6, -21.7), (6, -21.5, -22.25),
         (12, -20.8, -22.7), (18, -20.1, -22.85), (25.4, -19.2, -22.9)]
# Bottom edge of the glass along each wall, lifted over the entrances.
HEM_S = [(-38.8, 6.2), (-30, 5), (-24, 4.2), (-18, 3.2), (-6, 2.7), (6, 2.9), (12, 5.1), (18, 7.6), (25.4, 11.4)]
HEM_N = [(-33.1, 6.7), (-25, 5.5), (-17, 4.9), (-1, 5.7), (15, 6.4), (23, 7.9), (30.75, 13)]

PLACE = dict(name="FMC Tower", at=[-75.18347003, 39.95205025], group="tower", angle=0,
             view=[-3, -2, 99, 17.25, 60, -58], detail=90, anchor=[-6, -9, 212],
             replace=[[(-38.8, -12.3), (-24, -17.1), (-12, -19.7), (0, -21.6), (25.4, -19.2),
                       (30.75, 10.8), (15, 15.53), (-1, 18.99), (-17, 20.77), (-33.1, 20.95)]],
             lot=dict(ground=[(-39.9, -13.2), (-24.4, -18.3), (-12.2, -21), (0, -23), (12, -24),
                              (26.4, -24), (31.9, 4), (34.9, 10), (34.6, 18), (31, 23.4), (26.5, 26.5),
                              (-1, 25.4), (-34, 22.2)], surface="plaza"))

LINE = metal("8fabbd")
FINE = metal("6787a0")
STEEL = metal("a9b6bd")
SCREEN = metal("8a969d")
WOOD = washed("bd8147")
WHITE = washed("e6e5df")


def mix(a, b, t):
    return a+(b-a)*t


def read(path, s, column=1):
    for p, q in zip(path, path[1:]):
        if s <= q[0]:
            return mix(p[column], q[column], (s-p[0])/(q[0]-p[0]))
    return path[-1][column]


def up(z):
    return min(1, max(0, (z-FOLD)/(RIM-FOLD)))


def east(z):
    """South corner, two folds, crease and north corner as (x, y)."""
    base = lambda y: 28.9+.172*y
    t = up(z)
    corner = -19.2-.0187*(z-5.5)
    outer = max(corner+.02, -5-.095*max(0, z-FOLD))
    crease = -5+1.5*t
    depth = 28.04-1.74*t-.0162*max(0, z-RIM)
    north = mix(-4.98, 10.78, t)
    return [(base(corner), corner), (base(outer), outer), (depth, crease),
            (base(north), north), (30.75, 10.8)]


def west(z):
    base = lambda y: -36.7+.172*y
    t = up(z)
    outer = max(-12.28, 6-.0905*max(0, z-FOLD))
    north = mix(6.02, 20.93, t)
    return [(-38.8, mix(-12.3, -12.4, min(1, z/205))), (base(outer), outer),
            (mix(-35.67, -33.1, t), 5.9), (base(north), north), (-33.1, 20.95)]


def spot(side, s, z):
    if side == "S":
        t = min(1, max(0, (z-5.5)/200))
        return s, mix(read(SOUTH, s, 1), read(SOUTH, s, 2), t)
    if side == "N":
        return s, read(NORTH, s)
    if side == "U":
        return s, read(SETBACK, s)
    ring = [(y, x) for x, y in (east(z) if side == "E" else west(z))]
    return read(ring, s), s


def crown(x, y):
    """The sloping plane of the roof, a constant pitch rising to the south."""
    return 217.2-STREET-.335*y


def outward(side, s, z):
    d = .05
    a, b = spot(side, s-d, z), spot(side, s+d, z)
    dx, dy = b[0]-a[0], b[1]-a[1]
    n = hypot(dx, dy)
    return (dy/n, -dx/n) if side in "SE" else (-dy/n, dx/n)


def put(side, s, z, out):
    x, y = spot(side, s, z)
    if not out:
        return x, y, z
    u, v = outward(side, s, z)
    return x+u*out, y+v*out, z


def patch(m, side, a, b, z, top, tint, out=.09):
    """A flat piece of the wall. a and b run in increasing east or north."""
    p, q = put(side, a, z, out), put(side, b, z, out)
    r, t = put(side, b, top, out), put(side, a, top, out)
    if side in "SE":
        m.quad(p, q, r, t, tint)
    else:
        m.quad(q, p, t, r, tint)


def shade(color, z):
    """The glass grows paler with height."""
    t = min(1, z/205)*.42
    return "".join("%02x" % round(mix(int(color[i:i+2], 16), c, t)) for i, c in ((0, 172), (2, 198), (4, 214)))


def strips(side, z):
    """Breakpoints of a wall at one height, with a tint for each facet."""
    if side == "S":
        return [p[0] for p in SOUTH[:-1]]+[east(z)[0][0]], ["54758f"]*10
    if side == "N":
        return [p[0] for p in NORTH], ["4f7089"]*8
    if side == "U":
        return [p[0] for p in SETBACK[:-1]]+[east(z)[2][0]], ["577b95"]*8
    points = [p[1] for p in (east(z) if side == "E" else west(z))]
    return points, (["6e91a8", "4c6b82", "9fbfce", "587991"] if side == "E" else
                    ["6485a0", "87a9bc", "a5c2d0", "52738c"])


def limit(side, s, z):
    x, y = spot(side, s, z)
    if side == "N":
        return RIM
    if side in "EW":
        edge = spot(side, -3.5 if side == "E" else 5.9, z)
        if y > edge[1]:
            top = 10.8 if side == "E" else 20.95
            return mix(TERRACE+.8, RIM, (y-edge[1])/(top-edge[1]))
    return crown(x, y)


def shell(m):
    # Panes run between the folds. Four short lifts keep the leaning south wall true.
    lifts = [FOLD, 44, 85, TERRACE]
    for side in "SENW":
        for lo, hi in zip(lifts, lifts[1:]):
            a, tint = strips(side, lo)
            b, _ = strips(side, hi)
            for i in range(len(a)-1):
                wall(m, side, a[i:i+2], b[i:i+2], lo, hi, tint[i])
        a, tint = strips(side, FOLD)
        for i in range(len(a)-1):
            zs = [hem(side, s) for s in a[i:i+2]]
            if min(zs) < FOLD-.05 or max(zs) > FOLD+.05:
                wall(m, side, a[i:i+2], a[i:i+2], zs, FOLD, tint[i])
    lifts = [TERRACE, 153, 181, None]
    for side in "SEUW":
        for lo, hi in zip(lifts, lifts[1:]):
            keep = slice(0, 3) if side in "EW" else slice(None)
            a, tint = strips(side, lo)
            b = strips(side, hi if hi else 208)[0][keep]
            a = a[keep]
            for i in range(len(a)-1):
                top = hi if hi else [crown(*spot(side, s, 205)) for s in b[i:i+2]]
                wall(m, side, a[i:i+2], b[i:i+2], lo, top, tint[i])


def wall(m, side, a, b, z, top, tint):
    lo = z if isinstance(z, list) else [z, z]
    hi = top if isinstance(top, list) else [top, top]
    p, q = (put(side, s, h, 0) for s, h in zip(a, lo))
    r, t = (put(side, s, h, 0) for s, h in zip(b[::-1], hi[::-1]))
    paint = silvered(shade(tint, (sum(lo)+sum(hi))/4))
    if side in "SE":
        m.quad(p, q, r, t, paint)
    else:
        m.quad(q, p, t, r, paint)


def hem(side, s):
    if side == "S":
        return read(HEM_S, s)
    if side == "N":
        return read(HEM_N, s)
    if side == "E":
        return mix(11.4, 13, (s+19.2)/30) if s > 4 else 11.4
    return 6.45


def grid(m):
    """Aluminium lines at each floor. The survey caught two transoms per storey."""
    for floors, sides, gap in ((OFFICE, "SENW", 1.6), (HOMES, "SEUW", .93)):
        for k, base in enumerate(floors):
            if not m.detail and k % 3:
                continue
            for z, h, tint in ((base, .26, LINE), (base+gap, .16, FINE)):
                if not m.detail and h < .2:
                    continue
                for side in sides:
                    cuts, _ = strips(side, z)
                    if sides == "SEUW" and side in "EW":
                        cuts = cuts[:3]
                    for a, b in zip(cuts, cuts[1:]):
                        if b-a < .3:
                            continue
                        if min(limit(side, a+.01, z), limit(side, b-.01, z)) < z+h+.15:
                            continue
                        if max(hem(side, a), hem(side, b)) > z:
                            continue
                        strip(m, side, a, b, z, h, tint)
    if not m.detail:
        return
    pitch = 1.524
    for side, lo, hi in (("S", -38.8, 25.1), ("N", -33.1, 30.75), ("U", -33.1, 25), ("E", -22.4, 10.8), ("W", -12.3, 20.9)):
        n = round((hi-lo)/pitch)
        step = {"E": 17.5, "W": 17.5, "S": 60}.get(side, 250)
        for i in range(1, n):
            s = mix(lo, hi, i/n)
            z = TERRACE if side == "U" else hem(side, s)+.1
            if side == "E" and s < -19.2:
                z = max(z, 5.7+(-19.2-s)/.0187)
            top = limit(side, s, 125)-.2
            while z < top-.3:
                h = min(top, z+step)
                m.wire(put(side, s, z, .07), put(side, s, h, .07), .055, FINE)
                z = h


def strip(m, side, a, b, z, h, tint):
    # Offset at the facet's own normal, so adjoining facets do not cross.
    c = (a+b)/2
    u, v = outward(side, c, z)
    pts = []
    for s, q in ((a, z), (b, z), (b, z+h), (a, z+h)):
        x, y = spot(side, s, q)
        pts.append((x+u*.1, y+v*.1, q))
    if side in "NUW":
        pts = [pts[1], pts[0], pts[3], pts[2]]
    m.quad(*pts, tint)


def rooms(m):
    """The same occupied rooms at both levels, with a few teal light strips."""
    dice = Random(2929)
    tints = ((warm, "7597b0"), (warm, "6f90a9"), (glow, "7ea0b8"), (warm, "7a9ab1"))
    for floors, sides, rise, sill in ((OFFICE[1:27], "SENW", 2.45, 1.8), (HOMES[:21], "SEUW", 2.0, 1.1)):
        for k, base in enumerate(floors):
            busy = dice.choice((.05, .09, .14, .2))
            for side in sides:
                cuts, _ = strips(side, base+2)
                if sides == "SEUW" and side in "EW":
                    cuts = cuts[:3]
                n = round((cuts[-1]-cuts[0])/3.05)
                for i in range(n):
                    roll, size, tone, band = dice.random(), dice.random(), dice.randrange(4), dice.random()
                    a = mix(cuts[0], cuts[-1], i/n)+.12
                    b = a+(1.3 if size < .5 else 2.8)
                    if any(a-.15 < c < b+.15 for c in cuts) and side in "EW":
                        continue
                    if any(a < c < b for c in cuts):
                        continue
                    if b > cuts[-1] or hem(side, a) > base or hem(side, b) > base:
                        continue
                    if min(limit(side, a, base), limit(side, b, base)) < base+sill+rise+.5:
                        continue
                    if roll < busy:
                        patch(m, side, a, b, base+sill, base+sill+rise,
                              tints[tone][0](shade(tints[tone][1], base*1.4)), .085)
                    elif side in "SN" and band < .018:
                        patch(m, side, a, b, base+.3, base+.52, glow("6fc3c6"), .13)


def base(m):
    """Glazed lobby behind a folded timber ceiling, with the corners cut away."""
    ring = []
    for side in "SENW":
        cuts, _ = strips(side, 5.5)
        if side in "EW":
            cuts = [cuts[0], -5 if side == "E" else 6, cuts[-1]]
        points = [(spot(side, s, 5.5), hem(side, s)) for s in cuts]
        ring += (points if side in "SE" else points[::-1])[:-1]
    inner = []
    for (x, y), h in ring:
        d = hypot(x+4, y)
        k = 1-(.5+.62*max(0, h-2.8))/d
        inner.append(((-4+(x+4)*k, y*k), max(2.6, h-.55)))
    n = len(ring)
    for i in range(n):
        (p, a), (q, b) = ring[i], ring[(i+1) % n]
        (r, c), (s, d) = inner[i], inner[(i+1) % n]
        m.quad((*q, b), (*p, a), (*r, c), (*s, d), WOOD)
        m.quad((*r, 0), (*s, 0), (*s, d), (*r, c), warm("a8926f") if min(c, d) > 3.3 else glass("3c5468"))
        if m.detail:
            w = m.wall(p, q)
            m.quad((*w.xy(0, .1), a-.05), (*w.xy(w.length, .1), b-.05),
                   (*w.xy(w.length, .1), b+.42), (*w.xy(0, .1), a+.42), STEEL)
            g = m.wall(r, s)
            steps = max(1, round(g.length/2.2))
            for j in range(steps):
                t = j/steps
                g.panel(max(.06, t*g.length), 0, .11, mix(c, d, t), metal("4c5559"), .05)
            for h in (2.6, 5.2):
                if min(c, d) > h+.4:
                    g.panel(g.length/2, h, g.length, .09, metal("4c5559"), .05)
    for x, y, h in ((22.6, -16.6, 10.9), (25.5, -2, 11), (27.4, 9.2, 12), (19.5, 11.6, 7.1), (-34, -9.5, 5.7), (-30.4, 17.6, 6)):
        m.column(x, y, 0, .62, h, WHITE, 10 if m.detail else 6, cap=False)
    for x, y in ((25, -14), (27.5, 5), (-34.5, 3), (-20, 20)):
        m.light(x, y, 3, 8, "ffc27c")


def canopy(m):
    """The glass shelter curling round the northeast drop-off."""
    line = [(25.4, 24), (28.4, 21.6), (30.7, 18), (31.8, 14), (32, 10.4)]
    inside = [(23.6, 21.2), (26, 19.3), (27.6, 16.8), (28.5, 13.7), (31, 10.2)]
    for i in range(4):
        a, b, c, d = inside[i], line[i], line[i+1], inside[i+1]
        m.quad((*d, 4.6), (*c, 4.6), (*b, 4.6), (*a, 4.6), glass("8a9a9f"))
        m.quad((*a, 4.42), (*b, 4.42), (*c, 4.42), (*d, 4.42), WHITE)
    for ring in (line, inside):
        for a, b in zip(ring, ring[1:]):
            m.beam((*a, 4.51), (*b, 4.51), .13, WHITE, 4)
    for x, y in ((25.9, 23), (28.4, 20.6), (30.2, 17.4), (31.1, 13.8)):
        m.column(x, y, 0, .3, 4.4, WHITE, 8 if m.detail else 5, cap=False)
    if m.detail:
        for a, b in zip(line, inside):
            m.beam((*a, 4.34), (*b, 4.34), .1, STEEL, 4)


def terrace(m):
    z = TERRACE
    e, w = east(z), west(z)
    deck = [w[2]]+SETBACK[1:-1]+[e[2], e[3], e[4]]+NORTH[-2:0:-1]+[w[4], w[3]]
    m.cap(deck, z, "a9a79c")
    # Inside face of the raking parapet. It falls away beside the tall tower.
    rim = [(e[2], z+.8), (e[4], RIM)]+[(p, RIM) for p in NORTH[-2:0:-1]]+[(w[4], RIM), (w[2], z+.8)]
    for i, ((p, a), (q, b)) in enumerate(zip(rim, rim[1:])):
        tint = shade("9fbfce" if i in (0, len(rim)-2) else "4f7089", 125)
        m.quad((*p, z), (*q, z), (*q, b), (*p, a), silvered(tint))
        u = m.wall(p, q)
        r, s = u.xy(0, -.35), u.xy(u.length, -.35)
        m.quad((*s, z), (*r, z), (*r, a), (*s, b), STEEL)
        m.quad((*p, a), (*q, b), (*s, b), (*r, a), LINE)
    # Two framed wells drop through the ends of the garden.
    for x, y, turn in ((-26.4, 13.2, 0), (21.9, 5.6, -.29)):
        m.box(x, y, z, 8, 7.6, .55, STEEL, turn, top=glass("26343d"), bottom=False)
        m.box(x, y, z+.55, 8, .4, .3, LINE, turn, bottom=False)
    for x, y, d, turn in ((-13, 15.8, 3, -.08), (0, 13.6, 3, -.17), (11, 10.6, 3, -.25), (-8, 8.2, 1.6, -.12), (6, 5.6, 1.6, -.21)):
        m.box(x, y, z, 10, d, .6, "8b8073", turn, top=leaf("5f7d47"), bottom=False)
        if m.detail:
            for j in (-3.5, 0, 3.5):
                m.box(x+j*cos(turn), y+j*sin(turn), z+.6, 1.6, 1.2, .9, leaf("4f713f"), turn, bottom=False)


def roof(m):
    """An open steel screen on the slope, with the plant visible beneath it."""
    top = 205
    s = [(x, spot("S", x, top)[1]) for x in [p[0] for p in SOUTH[:-1]]]+[east(top)[0]]
    n = SETBACK[:-1]+[east(top)[2]]
    ring = s+n[::-1]
    m.cap(ring, DECK, "7b8285")
    for p, q in zip(ring, ring[1:]+ring[:1]):
        w = m.wall(p, q)
        a, b = w.xy(0, -.4), w.xy(w.length, -.4)
        zp, zq = crown(*p), crown(*q)
        m.quad((*b, DECK), (*a, DECK), (*a, zp), (*b, zq), SCREEN)
        m.quad((*p, zp), (*q, zq), (*b, zq), (*a, zp), LINE)
    for x, y in ((-9, -14), (6.5, -16)):
        m.box(x, y, DECK, 7, 8.4, 6, "a5a49b", -.1, bottom=False)
        for dy in (-2.05, 2.05):
            m.column(x+dy*.1, y+dy, DECK+6, 1.65, .35, STEEL, 12 if m.detail else 6, cap="35393b")
    m.box(-2, -4.6, DECK, 46, 1.1, 5, "b5b1a3", -.13, bottom=False)
    south = lambda x: read(s, x)
    north = lambda x: read(n, x)
    count = 15 if m.detail else 7
    for i in range(count):
        x = mix(-32.5, 24, i/(count-1))
        a, b = south(x)+.2, north(x)-.2
        m.beam((x, a, crown(x, a)-.4), (x, b, crown(x, b)-.4), .2, STEEL, 4)
    for i in range(10 if m.detail else 4):
        t = (i+1)/(11 if m.detail else 5)
        path = []
        for x in (mix(-38.5, -33.3, t), -20, -6, 8, 24.6):
            y = mix(south(x), north(x), t) if x > -33 else mix(-12.4, 5.9, t)
            path.append((x, y, crown(x, y)-.4))
        for a, b in zip(path, path[1:]):
            m.beam(a, b, .13, SCREEN, 3)
    for x, y in (s[0], s[6], s[-1]):
        x, y = x*.985, y*.985
        m.box(x, y, crown(x, y)-.2, .5, .5, .6, lit("ff5a48"), bottom=False)
        m.light(x, y, crown(x, y)+.4, 3, "ff5a48", True)


def build(m):
    shell(m)
    grid(m)
    rooms(m)
    base(m)
    canopy(m)
    terrace(m)
    roof(m)
