"""State Farm Arena. A diagonal vaulted roof over a lower, crossing vault,
a stone service block and the raking steel colonnade on the street.

Points are written in the site frame of the local survey (metres east and
north of the pack origin) and in absolute elevation, then moved to PLACE.
"""
from math import hypot
from art import along, curtain, glass, metal, standing_seam, warm

X0, Y0, Z0 = 160, 128, 316.5  # anchor and its terrain elevation
PLACE = dict(name="State Farm Arena", at=[-84.39627303518124, 33.75715400580169], angle=0,
             group="arena", order=5, detail=78, view=[-6, -8, 14, 17.4, 56, -34],
             anchor=[-10, 6, 39.5], replace=[])

ROOF = standing_seam("d3d8da")
LOWER = standing_seam("c6cdd1")
MEMBRANE = "e6e7e4"
FASCIA = metal("dfe3e5")
STEEL = metal("e3e6e8")
SOFFIT = "8d9498"
FRAME = metal("a9b3ba")
STONE = "cdbba6"
JOINT = "b3a28f"
DARK = glass("2c3d4b")
GLASS = curtain("55809c")
DECK = "bdb8af"

# Survey corners of the main roof, then of the glass and panel wall below it.
S, E, N, W = (133.5, 58), (221, 144.5), (156, 213), (76.5, 141)
S1, E1, N1, W1 = (134.5, 64.5), (215, 144.2), (155.6, 207), (82.5, 141)
# The colonnade follows the street. q is the distance back from this line.
A0, T = (134, 47), (.92012, .39165)


def street(s, q):
    return A0[0]+s*T[0]-q*T[1], A0[1]+s*T[1]+q*T[0]


def main_roof(x, y):
    u = (x-148)*.7234+(y-138)*.6904
    return 354.67+.04897*u-.0015614*u*u


def low_roof(x, y):
    d = x-179.7
    return 349.45-.003138*d*d


def canopy(x, y):
    s = (x-A0[0])*T[0]+(y-A0[1])*T[1]-32
    return 343.35+.0402*s-.002642*s*s


def p(x, y, z):
    return x-X0, y-Y0, z-Z0


def ring(points):
    return [(x-X0, y-Y0) for x, y in points]


def slab(m, stations, z, thick, top):
    """A thin curved roof. Each station runs from the right to the left edge."""
    def at(q, down=0):
        return p(*q, z(*q)-down)
    def rim(a, b):
        m.quad(at(a, thick), at(b, thick), at(b), at(a), FASCIA)
    for (a, d), (b, c) in zip(stations, stations[1:]):
        m.quad(at(a), at(b), at(c), at(d), top)
        m.quad(at(d, thick), at(c, thick), at(b, thick), at(a, thick), SOFFIT)
        rim(a, b)
        rim(c, d)
    rim(stations[0][1], stations[0][0])
    rim(*stations[-1])


def under(m, a, b, low, roof, paint, thick, bay=0, floor=0):
    """A wall from A to B whose top follows a curved roof's underside."""
    length = hypot(b[0]-a[0], b[1]-a[1])
    n = max(1, round(length/(8 if m.detail else 16)))
    pts = [along(a, b, i/n) for i in range(n+1)]
    for c, d in zip(pts, pts[1:]):
        m.quad(p(*c, low), p(*d, low), p(*d, roof(*d)-thick+.05), p(*c, roof(*c)-thick+.05), paint)
    if not (bay and m.detail):
        return
    nx, ny = (b[1]-a[1])/length*.1, -(b[0]-a[0])/length*.1
    k = round(length/bay)
    for i in range(k+1):
        x, y = along(a, b, i/k)
        m.beam(p(x+nx, y+ny, low), p(x+nx, y+ny, roof(x, y)-thick), .1, FRAME, 4)
    z = low+floor
    while z < max(roof(*q) for q in pts)-thick-.6:
        # Stop each transom where the arched soffit comes down to meet it.
        run = [q for q in (along(a, b, i/24) for i in range(25)) if roof(*q)-thick > z]
        c, d = run[0], run[-1]
        m.beam(p(c[0]+nx, c[1]+ny, z), p(d[0]+nx, d[1]+ny, z), .085, FRAME, 4)
        z += floor


def roofs(m):
    n = 24 if m.detail else 12
    slab(m, [(along(S, E, i/n), along(W, N, i/n)) for i in range(n+1)], main_roof, 1.7, ROOF)
    # The lower vault turns 45 degrees and shows on two sides of the main one.
    def south(x): return 50+(x-137)*.4887
    def north(x): return 190.5+(x-170)*.4325
    def se(x): return 58+(x-133.5)*.98857+4
    def ne(x): return 144.5+(221-x)*1.05385-4
    k = 12 if m.detail else 7
    xs = [137+(217-137)*i/k for i in range(k+1)]
    slab(m, [((x, south(x)), (x, se(x))) for x in xs], low_roof, 1.4, LOWER)
    k = 7 if m.detail else 4
    xs = [170+(217-170)*i/k for i in range(k+1)]
    slab(m, [((x, min(ne(x), north(x)-.1)), (x, north(x))) for x in xs], low_roof, 1.4, LOWER)
    slab(m, [((x, south(x)), (x, north(x))) for x in (217, 221.2, 225.5)], low_roof, 1.4, LOWER)
    k = 20 if m.detail else 10
    slab(m, [(street(8+96*i/k, -8.3), street(8+96*i/k, 4.2+4*i/k)) for i in range(k+1)],
         canopy, 1.25, LOWER)
    if not m.detail:
        return
    # Expansion joints near both ends of the main vault.
    for t in (.1, .9):
        a, b = along(S, E, t), along(W, N, t)
        m.beam(p(*a, main_roof(*a)+.05), p(*b, main_roof(*b)+.05), .16, "aeb5b8", 4)
    for i in range(4):
        y = 170+i*5
        m.box(*p(211, y, low_roof(211, y)-.15), 15, 2.3, .55, "eef0ee", bottom=False)
    for x, y in ((209, 164), (215, 159)):
        m.box(*p(x, y, low_roof(x, y)-.1), 2, 2.4, 1.2, FRAME, bottom=False)


def body(m):
    # Service block. The lower levels stand on the old rail-yard grade.
    block = [(75.5, 87.5), (118.3, 87.5), (150, 120), (197, 170), (197, 209), (75.5, 209)]
    m.prism(ring(block), 0, 343.1-Z0, STONE, MEMBRANE)
    under(m, (75.5, 209), (75.5, 87.5), 342.8, lambda x, y: 344, STONE, 0)
    for a, b in (((75.5, 87.5), (118, 87.5)), ((197, 209), (75.5, 209)), ((75.5, 209), (75.5, 87.5))):
        m.beam(p(*a, 343.5), p(*b, 343.5), .5, "dcd2c4", 4)
    # Five deep bays along the west drive with doors at the plaza level.
    w = m.wall(*ring([(75.5, 209), (75.5, 87.5)]))
    for i in range(5):
        s = w.length*(i+.5)/5
        w.panel(s, 326.5-Z0, 13.5, 13.2, DARK, .1)
        w.panel(s, 320.6-Z0, 13.5, 4.3, DARK, .1)
        w.panel(s-3+(i*5) % 7, 320.8-Z0, 3, 3.3, warm("a98f68"), .2)
        for j in (-1, 1):
            w.box(s+j*7.6, 320.4-Z0, 1.5, 2.2, 21, STONE, .9)
        if m.detail:
            w.box(s, 325.1-Z0, 13.7, 2.6, .5, FRAME, 1.1)
            for j in range(-2, 3):
                w.panel(s+j*2.7, 326.5-Z0, .22, 13.2, FRAME, .16)
            for j in range(1, 4):
                w.panel(s, 326.5-Z0+j*3.3, 13.5, .2, FRAME, .17)
    if m.detail:
        for a, b in (((75.5, 87.5), (118, 87.5)), ((197, 209), (75.5, 209))):
            w = m.wall(*ring([a, b]))
            for z in (326, 331.6, 337.2):
                w.panel(w.length/2, z-Z0, w.length, .22, JOINT, .06)
            for i in range(1, round(w.length/8)):
                w.panel(i*8, 321-Z0, .2, 22, JOINT, .07)
        w = m.wall(*ring([(223.5, 95.8), (223.5, 211)]))
        for i in range(1, 15):
            y = 95.8+i*7.68
            w.panel(i*7.68, 321.2-Z0, .2, low_roof(223.5, y)-1.4-321.2, "98a3aa", .07)
        for z in (327, 333):
            w.panel(w.length/2, z-Z0, w.length, .2, "98a3aa", .07)
    # Clerestory walls beneath the overhanging main vault.
    under(m, S1, E1, 343, main_roof, GLASS, 1.7, 5.7, 3.1)
    under(m, E1, N1, 343, main_roof, "b9c1c6", 1.7)
    under(m, N1, W1, 342.9, main_roof, "b9c1c6", 1.7)
    under(m, W1, (118.3, 87.8), 342.9, main_roof, "b9c1c6", 1.7)
    # The tall corner lobby, then the street front under the lower vault.
    corner = (141, 55.5)
    under(m, (118.3, 87.8), S1, 320.5, main_roof, GLASS, 1.7, 3.4, 3.6)
    under(m, S1, corner, 320.5, low_roof, GLASS, 1.4, 3.4, 3.6)
    under(m, corner, (223.5, 95.8), 324, low_roof, GLASS, 1.4, 4.6, 3.6)
    under(m, (223.5, 95.8), (223.5, 211), 321, low_roof, "b9c1c6", 1.4)
    under(m, (223.5, 211), (196.8, 199.6), 321, low_roof, "b9c1c6", 1.4)
    m.prism(ring([(140, 56), (223.5, 95.8), (223.5, 211), (197, 199.6), (150, 100)]),
            0, 321.05-Z0, STONE, cap=False)
    m.box(*p(201, 205, 316.5), 20, 11, 15.3, STONE, top=MEMBRANE)
    if m.detail:
        # Small roof units, placed from the photo and survey, sized by eye.
        for x, y, a, b in ((84, 201, 3, 2), (90, 197, 2.2, 2.2), (96, 202, 2.6, 2), (101, 197, 2, 2),
                           (81, 104, 2, 3), (80, 93, 3, 2), (99, 93, 2.4, 3), (93, 98, 2, 2),
                           (182, 201, 2.4, 2)):
            m.box(*p(x, y, 343), a, b, 1.4, FRAME, bottom=False)


def base(m):
    # Street apron on the viaduct level, west walk, and the lower entry court.
    apron = [street(-1, -10.5), street(105, -10.5), street(105, 8), (223.4, 97), (141, 57), street(-1, 6)]
    m.prism(ring(apron), 0, 324.7-Z0, DECK)
    m.prism(ring([(94, 87.4), (94, 60), (111, 42), street(-1, -10), street(-1, 6), (141, 57),
                  (135, 65), (119, 87.4)]), 0, 321-Z0, DECK)
    m.box(*p(71.6, 148.2, 316.5), 7.8, 121.5, 320.4-Z0, DECK)
    # A square shade lattice stands in the court.
    q = [(95.8, 63), (111.8, 47), (123.6, 59.6), (109.8, 77.6)]
    lattice = metal("c5c8c5")
    for a, b in zip(q, q[1:]+q[:1]):
        m.beam(p(*a, 326.8), p(*b, 326.8), .28, lattice, 4)
        m.beam(p(*a, 320.9), p(*a, 326.8), .22, lattice, 4)
    k = 11 if m.detail else 5
    for i in range(1, k):
        for a, b, c, d in ((q[0], q[1], q[3], q[2]), (q[1], q[2], q[0], q[3])):
            m.beam(p(*along(a, b, i/k), 326.8), p(*along(c, d, i/k), 326.8),
                   .24 if m.detail else .4, lattice, 4)


def colonnade(m):
    def post(s, t=None):
        """One square steel leg from the walk to the canopy."""
        t = s if t is None else t
        a, b = street(s, -6.6), street(t, -6.6)
        m.beam(p(*a, 324.6), p(*b, canopy(*b)-1.4), .92, STEEL, 4)
        if m.detail:
            m.box(*p(*a, 324.6), 2.3, 2.3, .9, "a9aaa7", .4027, bottom=False)
    # Raking pairs and plain posts alternate. An abstract rhythm, not letters.
    for s in (17, 43.5, 70, 94):
        w = 4.7 if s < 90 else 3.4
        post(s-w, s-.7)
        post(s+w, s+.7)
    for s in (26.5, 33.5, 53, 60, 79.5, 85.5):
        post(s)
    n = 16 if m.detail else 8
    pts = [street(9.5+92*i/n, -6.6) for i in range(n+1)]
    for a, b in zip(pts, pts[1:]):
        m.beam(p(*a, canopy(*a)-1.9), p(*b, canopy(*b)-1.9), .8, STEEL, 4)
    # Empty support frame for the rooftop sign.
    f = [street(24+34*i/8, -7.6) for i in range(9)]
    for a, b in ((f[0], f[-1]),):
        for z in (344.7, 346.8):
            m.beam(p(*a, z), p(*b, z), .16, FRAME, 4)
    for a in f[::1 if m.detail else 4]:
        m.beam(p(*a, canopy(*a)-.2), p(*a, 346.8), .13, FRAME, 4)
    # Entrances at the walk, a few of them occupied after dark.
    front = m.wall(*ring([(141, 55.5), (223.5, 95.8)]))
    for i in range(7):
        s = 9+i*11.6
        front.panel(s, 324.75-Z0, 8, 3.1, DARK, .16)
        if i % 3 != 1:
            front.panel(s-2, 324.75-Z0, 2, 2.8, warm("c7a673"), .22)
        if m.detail:
            front.box(s, 327.9-Z0, 8.6, 1.6, .32, STEEL, .8)
            for j in range(5):
                front.panel(s-4+j*2, 324.75-Z0, .14, 3.1, FRAME, .26)
    for i in range(6):
        m.light(*p(*street(14+i*15.5, -3), 331), 8, "ffdcae")


def build(m):
    roofs(m)
    body(m)
    base(m)
    colonnade(m)
