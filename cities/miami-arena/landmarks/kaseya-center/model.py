"""Kaseya Center, the bayfront arena on Biscayne Boulevard, Miami.

A lens-shaped roof between two white sails. Each sail climbs along one flank
to a raked leading edge, leaving a tall glazed atrium facing the city and
another facing the bay. Radii and heights follow the 2019 USGS survey.

Coordinates here are metres from the pack origin. P() shifts them to the
roof centre. Heights are relative to the ground at that centre.
"""
from bisect import bisect_right
from math import cos, sin, radians, hypot
from art import glass, curved_glass, window, warm, lit, metal, pavers, standing_seam, along, circle

CX, CY = 10, 38
PLACE = dict(name="Kaseya Center", at=[-80.18790030170447, 25.781343007815916],
             angle=0, group="arena", view=[16, -2, 12, 17.65, 57, 62],
             anchor=[0, 0, 45], detail=120, replace=[])

WHITE = "eef0ed"
SEAM = "d3d8d8"
SHADOW = "c3c9cb"
ROOF = standing_seam("cdd3d6")
RIDGE = metal("b7c0c5")
FRAME = "b9b1a2"
STONE = "d8cbb2"
STONE_DARK = "bfb196"
DECK = pavers("d2cdc2")
STEP = pavers("c1bbaf")
BASE = "aaa79f"
DARK = "2c3439"
STEEL = metal("8b979d")
PANE = glass("315f6c")
NIGHTS = (warm("5d6455"), window("4e6a70"), warm("6b5f4c"))

# Surveyed outer edge: bearing counterclockwise from east, radius.
EDGE = [(0,77.8),(6,78),(12,76.8),(18,75.5),(24,73.8),(30,71.8),(36,71.5),
        (42,71.5),(48,71),(54,69.5),(60,69.2),(66,68.6),(72,67.6),(78,67.4),
        (84,67.8),(90,67.8),(96,68),(102,68),(108,69),(114,69.7),(120,70),
        (126,71.3),(132,71.7),(138,72.6),(144,74.6),(150,75.7),(156,76.6),
        (162,77.6),(168,78.2),(174,80),(180,82),(186,80.2),(192,77.6),
        (198,75.6),(204,74.2),(210,73.4),(216,71.8),(222,71.2),(228,69.7),
        (234,68),(240,66.8),(246,65.7),(252,65),(258,65),(264,64.3),(270,64),
        (276,64),(282,63.6),(288,64),(294,64.2),(300,65),(306,66),(312,65.8),
        (318,66),(324,67.8),(330,69.3),(336,70.8),(342,73.4),(348,75.5),
        (354,76.8),(360,77.8)]
# Survey roof heights just inside that edge.
RIM = [(0,36.2),(24,35.8),(48,36.4),(72,37.4),(90,37.7),(108,37.6),(132,37.3),
       (156,36.9),(180,36.2),(204,36),(228,36.9),(252,37.8),(270,37.9),
       (294,37.7),(318,37.2),(336,36.8),(360,36.2)]
# Sails: bearing, crest height, depth of the white coping.
NORTH = [(48,32.6,2.4),(54,33.9,2.8),(60,34.5,3.2),(72,35.8,3.6),(84,37.4,4.4),
         (96,38.6,5.5),(108,39.8,8),(120,41.2,10),(132,42.4,11.5),(144,43.5,13.5),
         (156,44.4,14),(163,45,13)]
SOUTH = [(209,32.7,2.2),(216,33.2,3),(228,33.8,3.6),(240,35.5,4.2),(252,37.8,6.4),
         (264,39.5,8.6),(276,41.1,9.4),(288,42.5,11),(300,44.1,11.5),(307.5,45,12)]
EAST = [(307.5,39.3,9),(318,40.8,9.4),(326,41.6,11),(334,42.8,12),(342,43.6,13),
        (350,45,14)]
# Recessed openings in the sails: from, to, sill, head.
NORTH_CUTS = [(68,116,7.6,14.2),(92,104,16.2,19.4)]
SOUTH_CUTS = [(260,284,7.6,13.6)]
EAST_CUTS = [(334,346,12.4,17),(334,346,20,26.5)]


def P(x, y): return (x-CX, y-CY)


def pick(table, a, i=1):
    k = max(1, min(len(table)-1, bisect_right([r[0] for r in table], a)))
    u, v = table[k-1], table[k]
    t = max(0, min(1, (a-u[0])/(v[0]-u[0])))
    return u[i]+(v[i]-u[i])*t


def polar(a, r): return (r*cos(radians(a)), r*sin(radians(a)))
def edge(a, inset=0): return polar(a, pick(EDGE, a % 360)-inset)


def occupied(bay, floor, salt=0):
    n = (bay*37+floor*61+salt*17+bay*floor*11) % 101
    return NIGHTS[n % 3] if n < 29 else PANE


def stops(a, b, step, extra=()):
    n = max(1, round((b-a)/step))
    return sorted({round(a+(b-a)*i/n, 3) for i in range(n+1)} | {e for e in extra if a < e < b})


def roof(m):
    # The metal roof slips behind a sail and overhangs an atrium. Each change
    # is a square step hidden inside the raked end of the sail.
    zones = [(50, 161.5, NORTH), (211, 348.5, SOUTH[:-1]+EAST)]
    points = []
    for a in range(0, 360, 6):
        if not any(u <= a <= v for u, v, _ in zones): points.append((a, 0, False))
    for u, v, table in zones:
        points += [(u-.001, 0, False), (v+.001, 0, False)]
        points += [(a, max(1.2, pick(table, a, 2)-1.5), True) for a in stops(u, v, 6)]
    points.sort()
    count = len(points)
    levels = [(1, None), (.8, 38.2), (.52, 39.9), (.22, 41.2)]
    rings = []
    for k, height in levels:
        ring = []
        for a, inset, _ in points:
            if k < 1: inset = 0  # the steps end beneath the sails
            x, y = edge(a, inset)
            ring.append((x*k, y*k, height or pick(RIM, a) + .06*inset))
        rings.append(ring)
    for low, high in zip(rings, rings[1:]):
        for i in range(count):
            j = (i+1) % count
            m.quad(low[i], low[j], high[j], high[i], ROOF)
    for i in range(count):
        j = (i+1) % count
        m.tri(rings[-1][i], rings[-1][j], (0, 0, 41.9), ROOF)
        # Close the step where the roof stands above the low end of a sail.
        if points[i][2] and points[j][2]:
            a, b = rings[0][i], rings[0][j]
            m.quad((*a[:2], 31), (*b[:2], 31), b, a, WHITE)
    # Thick white eaves with a rising soffit, only between the sails.
    for a0, a1 in ((-11.5, 50), (161.5, 211)):
        aa = stops(a0, a1, 6, (0, 180))
        for a, b in zip(aa, aa[1:]):
            u, v = edge(a), edge(b)
            zu, zv = pick(RIM, a % 360), pick(RIM, b % 360)
            m.quad((*u, zu-1.9), (*v, zv-1.9), (*v, zv), (*u, zu), WHITE)
            p, q = edge(a, overhang(a)+.6), edge(b, overhang(b)+.6)
            m.quad((*p, 33.4), (*q, 33.4), (*v, zv-1.9), (*u, zu-1.9), "dfe3e2")
    # Ridge line between the two pointed ends.
    west = [a for a, _, _ in points].index(180)
    ridge = [(x, y, z+.14) for x, y, z in [r[west] for r in rings]+[(0, 0, 41.9)]+[r[0] for r in rings[::-1]]]
    if m.detail:
        m.rail(ridge, .16, RIDGE, 4)
    # Two raised roof units measured behind the north sail, about 3.5 m tall.
    for x, y in ((-4, 97.5), (-18, 95)):
        px, py = P(x, y)
        m.column(px, py, 37.6, .35, 2.6, STEEL, 6)
        m.column(px, py, 39.6, .5, 2.2, "e4e7e6", 10, upper=2.1)


def overhang(a):
    a = (a+180) % 360-180
    if -10 <= a <= 48:
        t = abs(a-19)/29
    else:
        t = abs(a % 360-186)/23
    return 8.4-5*min(1, t)**2


def sail(m, table, cuts, raked):
    """An upright curved wall. raked marks which ends lean outward with height."""
    a0, a1 = table[0][0], table[-1][0]
    marks = [e for c in cuts for e in c[:2]] + [r[0] for r in table]
    aa = stops(a0, a1, 5, marks)
    foot = 6.6
    def shift(a, z):
        # Pull the lower part of a free end back, which rakes the edge.
        f = max(0, (45-z)/40)
        if raked[1]: a -= 5.2*f*max(0, 1-(a1-a)/14)
        if raked[0]: a += 4.2*f*max(0, 1-(a-a0)/14)
        return a
    def pt(a, z, out=0):
        return (*edge(shift(a, z), -out), z)
    for a, b in zip(aa, aa[1:]):
        ta, tb = pick(table, a), pick(table, b)
        mid = (a+b)/2
        holes = sorted((c[2], c[3]) for c in cuts if c[0] < mid < c[1])
        z = foot
        for lo, hi in holes+[(None, None)]:
            za, zb = (ta, tb) if lo is None else (lo, lo)
            m.quad(pt(a, z), pt(b, z), pt(b, zb), pt(a, za), WHITE)
            if lo is not None:
                m.quad(pt(a, lo), pt(b, lo), pt(b, lo, -3), pt(a, lo, -3), SHADOW)
                m.quad(pt(b, hi), pt(a, hi), pt(a, hi, -3), pt(b, hi, -3), SHADOW)
                z = hi
        da, db = pick(table, a, 2), pick(table, b, 2)
        ia, ib = (*edge(shift(a, ta), da), ta-1.2), (*edge(shift(b, tb), db), tb-1.2)
        m.quad(pt(a, ta), pt(b, tb), ib, ia, "f4f5f2")
        ra = min(ta-1.3, pick(RIM, a)-.5)
        rb = min(tb-1.3, pick(RIM, b)-.5)
        m.quad((*ib[:2], rb), (*ia[:2], ra), ia, ib, SHADOW)
        # Underside of the floating wall and a glazed storefront behind it.
        m.quad(pt(b, foot), pt(a, foot), pt(a, foot, -3), pt(b, foot, -3), SHADOW)
    for a, sign in ((a0, 1), (a1, -1)):
        top, d = pick(table, a), pick(table, a, 2)
        end = [pt(a, foot), pt(a, top), (*edge(shift(a, top), d), top-1.2),
               (*edge(shift(a, foot), min(d, 5)), foot)]
        if sign < 0: end.reverse()
        m.quad(*end, "e2e6e5")
    for c in cuts:
        rows = max(1, round((c[3]-c[2])/3.3))
        glazing(m, c[0], c[1], 2.9, c[2], c[3], max(2, round((c[1]-c[0])/3.4)), rows,
                int(c[0]), fine=False)
        for a, flip in ((c[0], 0), (c[1], 1)):
            q = [pt(a, c[2]), pt(a, c[2], -3), pt(a, c[3], -3), pt(a, c[3])]
            m.quad(*(q if not flip else q[::-1]), SHADOW)
    if m.detail:
        # Wide metal courses, kept clear of the openings.
        for z in range(11, 45, 5):
            for a, b in zip(aa, aa[1:]):
                mid = (a+b)/2
                if min(pick(table, a), pick(table, b)) < z+.6: continue
                if any(c[0] < mid < c[1] and c[2]-.3 < z < c[3]+.3 for c in cuts): continue
                m.quad(pt(a, z, .05), pt(b, z, .05), pt(b, z+.16, .05), pt(a, z+.16, .05), SEAM)


def slots(m, items):
    """The long, dark ledges which mark the white skin at staggered heights."""
    for a, b, z in items:
        aa = stops(a, b, 5)
        for u, v in zip(aa, aa[1:]):
            p, q, r, s = edge(u, -.5), edge(v, -.5), edge(v, .1), edge(u, .1)
            m.quad((*p, z), (*q, z), (*q, z+.95), (*p, z+.95), DARK)
            m.quad((*p, z+.95), (*q, z+.95), (*r, z+.95), (*s, z+.95), "49545a")


def glazing(m, a0, a1, inset, z0, z1, bays, floors, salt, fine=True):
    """Square panes in a deep pale grid, following the curved plan."""
    ins = inset if callable(inset) else lambda a: inset
    def at(a, z, out=0): return (*edge(a, ins(a)-out), z)
    da, dz = (a1-a0)/bays, (z1-z0)/floors
    for i in range(bays):
        a, b = a0+i*da, a0+(i+1)*da
        m.quad(at(a, z0), at(b, z0), at(b, z1), at(a, z1), FRAME)
        for f in range(floors):
            u, v = a+.1*da, b-.1*da
            lo, hi = z0+(f+.12)*dz, z0+(f+.88)*dz
            tint = occupied(i, f, salt)
            m.quad(at(u, lo, .07), at(v, lo, .07), at(v, hi, .07), at(u, hi, .07), tint)
            if m.detail and fine:
                for k in (1, 2, 3):
                    w = u+(v-u)*k/4
                    e = (v-u)*.013
                    m.quad(at(w-e, lo, .12), at(w+e, lo, .12), at(w+e, hi, .12), at(w-e, hi, .12), FRAME)
                h = (lo+hi)/2
                m.quad(at(u, h-.07, .13), at(v, h-.07, .13), at(v, h+.07, .13), at(u, h+.07, .13), FRAME)


def atria(m):
    for a0, a1, bays, salt in ((158, 214, 12, 3), (-16, 53, 14, 8)):
        glazing(m, a0, a1, overhang, 4.6, 30.8, bays, 6, salt)
        aa = stops(a0, a1, 6)
        for a, b in zip(aa, aa[1:]):
            p, q = edge(a, overhang(a)+.4), edge(b, overhang(b)+.4)
            m.quad((*p, 30.8), (*q, 30.8), (*q, 33.6), (*p, 33.6), DARK)
    # West doors, a slim canopy and a blank sign rail.
    for i in range(7):
        a = 174+i*4
        p = edge(a, overhang(a)-.18)
        t = radians(a)+1.5708
        m.box(*p, 4.5, 3.3, .16, 2.7, lit("d9b98a") if i in (1, 3, 5) else glass("294650"), t, bottom=False)
    aa = stops(168, 204, 6)
    for a, b in zip(aa, aa[1:]):
        p, q = edge(a, overhang(a)-3), edge(b, overhang(b)-3)
        r, s = edge(b, overhang(b)), edge(a, overhang(a))
        m.quad((*p, 8), (*q, 8), (*q, 8.45), (*p, 8.45), STEEL)
        m.quad((*p, 8.45), (*q, 8.45), (*r, 8.45), (*s, 8.45), "dfe2e0")
        m.quad((*q, 8), (*p, 8), (*s, 8), (*r, 8), "dfe2e0")
        if m.detail:
            m.beam((*p, 4), (*p, 8), .16, STEEL, 6)


def storefront(m):
    """Ground floor set back below both sails."""
    for a0, a1, z0, salt in ((52, 160, 0, 5), (212, 346, 4.2, 9)):
        aa = stops(a0, a1, 4)
        for i, (a, b) in enumerate(zip(aa, aa[1:])):
            p, q = edge(a, 2.9), edge(b, 2.9)
            m.quad((*p, z0-2), (*q, z0-2), (*q, 6.7), (*p, 6.7), BASE)
            u, v = along(p, q, .1), along(p, q, .9)
            k = hypot(*p)
            u, v = [(x*(1+.08/k), y*(1+.08/k)) for x, y in (u, v)]
            lo = 4.6 if z0 else 1
            if (i*7+salt) % 5 != 0:
                m.quad((*u, lo), (*v, lo), (*v, 6.2), (*u, 6.2), occupied(i, 2, salt))


def podium(m):
    # The level garage roof, 4 m above the surveyed grade at the centre.
    ring = [P(*p) for p in ((-52,-9),(-22,-15),(-22,-37),(100,-37),(150,-34),(159,-24),
                            (159,58),(143,61),(92,63),(62,40),(-30,30))]
    m.prism(ring, -3.8, 4.2, BASE, DECK)
    if m.detail:
        for a, b in zip(ring[2:7], ring[3:8]):
            m.beam((*a, 5.2), (*b, 5.2), .07, STEEL, 4)
            n = round(hypot(a[0]-b[0], a[1]-b[1])/7)
            for i in range(n):
                p = along(a, b, i/n)
                m.beam((*p, 4.2), (*p, 5.2), .05, STEEL, 3)
    # Broad boulevard steps. The survey falls from the doors to the southwest.
    rows = [(-20,-88,.1,-34,.4),(-8,-91,.7,-46,2.6),(10,-94,1.8,-44,4.2),(28,-95,2.3,-52,4.8),
            (46,-94,3,-52,4.9),(64,-90,3.6,-48,4.6),(76,-86,3.2,-46,2.6),(87,-80,1.1,-44,.3)]
    n = 10 if m.detail else 4
    def at(j, t):
        y, xa, za, xb, zb = rows[j]
        return (*P(xa+(xb-xa)*t, y), za+(zb-za)*t)
    for j in range(len(rows)-1):
        for i in range(n):
            a, b = i/n, (i+1)/n
            m.quad(at(j, a), at(j, b), at(j+1, b), at(j+1, a), DECK if j % 2 else STEP)
        p, q = at(j+1, 0), at(j, 0)
        m.quad((*p[:2], -3), (*q[:2], -3), q, p, BASE)
        if m.detail:
            # Shadowed risers follow the curve of the boulevard front.
            for i in range(1, 10):
                a, b = at(j, i*.065), at(j+1, i*.065)
                m.quad((*a[:2], a[2]+.05), (a[0]+.45, a[1], a[2]+.05),
                       (b[0]+.45, b[1], b[2]+.05), (*b[:2], b[2]+.05), "9d988d")
    for j, flip in ((0, 0), (len(rows)-1, 1)):
        p, q = at(j, 0), at(j, 1)
        if flip: p, q = q, p
        m.quad((*p[:2], -3), (*q[:2], -3), q, p, BASE)
    # Planted bank below the steps, and four plain flags.
    bank = [(-10, .5), (10, 1.5), (28, 2.1), (46, 2.8), (60, 3.3)]
    for (y0, z0), (y1, z1) in zip(bank, bank[1:]):
        w0, w1 = pick(rows_x, y0), pick(rows_x, y1)
        m.quad((*P(w0-7, y0), -1.2), (*P(w0, y0), z0), (*P(w1, y1), z1), (*P(w1-7, y1), -1.2),
               "71864f" if y0 != 28 else "a2525a")
    for y, tint in ((22,"b8454d"),(29,"f0eee6"),(36,"47718d"),(43,"d9a052")):
        x, y = P(-91, y)
        m.column(x, y, 1.5, .13, 12, "e6e8e6", 5 if m.detail else 3)
        m.quad((x, y, 11.4), (x+1.2, y-2.8, 11.2), (x+1.2, y-2.8, 13), (x, y, 13.2), tint)
        m.quad((x, y, 13.2), (x+1.2, y-2.8, 13), (x+1.2, y-2.8, 11.2), (x, y, 11.4), tint)


rows_x = [(-20,-88),(-8,-91),(10,-94),(28,-95),(46,-94),(64,-90),(76,-86),(87,-80)]


def theater(m):
    """The tapering stone hall whose splayed mouth looks toward the bay."""
    sw, se, ne, nw = P(94,65), P(139,75), P(136,102), P(87,86)
    SE, NE = P(146,75), P(140,105)
    zs = 15.6, 20.6
    def wall(a, b, top, za, zb):
        m.quad((*a, -2), (*b, -2), (*top, zb), (*a, za), STONE)
    wall(sw, se, SE, zs[0], zs[1])
    m.quad((*ne, -2), (*nw, -2), (*nw, zs[0]), (*NE, zs[1]), STONE)
    m.quad((*nw, -2), (*sw, -2), (*sw, zs[0]), (*nw, zs[0]), STONE)
    m.quad((*sw, zs[0]), (*SE, zs[1]), (*NE, zs[1]), (*nw, zs[0]), "e6dfcf")
    # A thick picture frame leans over a pane set four metres inside.
    def face(u, z, back=0):
        t = max(0, min(1, (z+2)/(zs[1]+2)))
        a, b = along(se, SE, t), along(ne, NE, t)
        x, y = along(a, b, u)
        return (x-back*.975, y+back*-.22, z)
    u0, u1, z0, z1 = .07, .93, 4.8, 18.9
    for q in ((0,-2,1,z0),(0,z1,1,zs[1]),(0,z0,u0,z1),(u1,z0,1,z1)):
        m.quad(face(q[0],q[1]), face(q[2],q[1]), face(q[2],q[3]), face(q[0],q[3]), STONE)
    d = 5
    m.quad(face(u0,z0), face(u1,z0), face(u1,z0,d), face(u0,z0,d), STONE_DARK)
    m.quad(face(u1,z1), face(u0,z1), face(u0,z1,d), face(u1,z1,d), STONE_DARK)
    m.quad(face(u0,z0), face(u0,z0,d), face(u0,z1,d), face(u0,z1), STONE_DARK)
    m.quad(face(u1,z0,d), face(u1,z0), face(u1,z1), face(u1,z1,d), STONE_DARK)
    m.quad(face(u0,z0,d), face(u1,z0,d), face(u1,z1,d), face(u0,z1,d), FRAME)
    for i in range(6):
        for f in range(4):
            a, b = u0+(u1-u0)*(i+.09)/6, u0+(u1-u0)*(i+.91)/6
            lo, hi = z0+(z1-z0)*(f+.09)/4, z0+(z1-z0)*(f+.91)/4
            k = d-.1
            m.quad(face(a,lo,k), face(b,lo,k), face(b,hi,k), face(a,hi,k), occupied(i, f, 4))
    # Low connector beside the north entry, open below its flat roof.
    link = [P(66,70), P(91,70), P(88,86), P(64,86)]
    m.prism(link, 11.9, 13.2, WHITE, bottom=True)
    inner = [P(68,72), P(90,72), P(87,81), P(68,81)]
    m.prism(inner, -1, 11.9, glass("49636a"), cap=False)
    for x in (67, 77, 86):
        m.column(*P(x, 84.6), -.5, .38, 12.4, STEEL, 8 if m.detail else 4)


def terrace(m):
    """White bayside canopy, punched by round skylights, above a dining terrace."""
    floor = [P(*p) for p in ((74,8),(104,5),(127,14),(129,30),(124,44),(129,60),(96,64),(70,52))]
    m.prism(floor, 4.2, 9, BASE, DECK)
    for i, (a, b) in enumerate(zip(floor[1:5], floor[2:6])):
        w = m.wall(a, b)
        n = max(2, round(w.length/4))
        w.row(n, 4.8, 3.2, w.length/n*.8, lambda k, i=i: occupied(k, i, 6))
        m.beam((*a, 10), (*b, 10), .07, STEEL, 4)
    top = [P(*p) for p in ((79,19),(92,15),(107,6),(122,13),(126,21),(118,33),(118,43),
                           (125,56),(121,65),(101,65),(84,60),(80,50),(76,38))]
    m.prism(top, 17.2, 18.3, WHITE, bottom=True)
    for i, (x, y) in enumerate(((95,57),(105,59),(116,59),(99,48),(111,50),(95,38),(106,40),(113,33),
                                (97,27),(107,29),(117,24),(107,17))):
        r = (1.7, 2.1, 1.8)[i % 3]
        px, py = P(x, y)
        if m.detail: m.column(px, py, 18.3, r+.25, .3, "c9ced0", 14)
        m.column(px, py, 18.3, r, .4, glass("5b7278"), 14 if m.detail else 8)
        if m.detail:
            for k in (-1, 0, 1):
                m.box(px, py+k*r*.5, 18.72, 2*r*(1 if k == 0 else .84), .14, .1, "d9dddc", bottom=False)
    for x, y in ((95,20),(108,12),(120,19),(112,32),(113,45),(119,56),(105,60),(92,50)):
        m.column(*P(x, y), 9, .42, 8.2, DARK, 8 if m.detail else 4)
    for x, y in ((116,24),(108,40),(114,52)):
        m.light(*P(x, y), 15.5, 9, "ffc987")


def pavilion(m):
    """Low white wing and the glazed drum on the southeast corner."""
    wing = [P(*p) for p in ((77,8),(84,1),(96,-4),(112,-11),(124,-8),(124,5),(108,4),(92,14),(82,18))]
    m.prism(wing, 4.2, 13, WHITE, "e9ebe7")
    body = [P(*p) for p in ((113,-9),(112,-20),(117,-26),(125,-27),(134,-23),(144,-17),(151,-10),
                            (152,-3),(148,2),(138,8),(128,7),(120,2))]
    m.prism(body, 4.2, 14.4, WHITE, "e5e7e2")
    if m.detail: m.edge(body, 14.4, .3, WHITE, 4)
    x, y = P(141.5, 6)
    n = 24
    ring = circle(x, y, 9.6, n)
    m.prism(ring, 4.2, 16.6, "c9cfcd", cap=False)
    outer = circle(x, y, 9.68, n)
    for i, (a, b) in enumerate(zip(outer, outer[1:]+outer[:1])):
        w = m.wall(a, b)
        for f in range(4):
            w.panel(w.length/2, 4.9+f*2.85, w.length*.86, 2.45, occupied(i, f, 11), .03)
    eave = circle(x, y, 11.3, n)
    # The disc tips up toward the bay, as in the survey.
    tip = lambda p: 17.5+(p[0]-x)*.07
    for a, b in zip(eave, eave[1:]+eave[:1]):
        m.quad((*a, tip(a)-.8), (*b, tip(b)-.8), (*b, tip(b)), (*a, tip(a)), WHITE)
        m.tri((*a, tip(a)), (*b, tip(b)), (x, y, 17.5), "f1f2ee")
        m.tri((*b, tip(b)-.8), (*a, tip(a)-.8), (x, y, 16.7), SHADOW)
    # Street windows and a short run of steps from the lower road.
    w = m.wall(body[2], body[4])
    w.row(4, 5.2, 3.6, 2.5, lambda k: occupied(k, 1, 7), 1.5, 1.4)
    for i in range(7 if m.detail else 3):
        k = 7 if m.detail else 3
        m.box(*P(108, -37-(i+.5)*7/k), -3.6, 9, 7/k, 7.4*(1-(i+.5)/k), STEP, bottom=False)


def build(m):
    podium(m)
    storefront(m)
    atria(m)
    sail(m, NORTH, NORTH_CUTS, (True, True))
    sail(m, SOUTH, SOUTH_CUTS, (True, False))
    sail(m, EAST, EAST_CUTS, (False, True))
    slots(m, [(137,157,35.5),(122,133,28),(136,149,23.5),(117,128,12.5),(106,115,20.5),(77,94,26.5)])
    roof(m)
    theater(m)
    terrace(m)
    pavilion(m)
    # Red aviation lamps on the two leading tips.
    for a in (162.3, 349.3):
        p = edge(a, 1)
        m.column(*p, 44.7, .28, .8, lit("ff4a3d"), 8)
        m.light(*p, 45.4, 5, "ff4a3d", True)
