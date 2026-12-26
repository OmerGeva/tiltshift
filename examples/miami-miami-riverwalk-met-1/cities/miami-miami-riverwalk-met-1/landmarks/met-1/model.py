"""Met 1, the L-shaped condominium tower at 300 South Biscayne Boulevard, Miami."""
from math import cos, sin, tau, radians, hypot
from art import circle, edges, glass, metal, pavers, turf, warm, water

# Local frame: S wing faces the river (-Y), E wing faces Biscayne Boulevard (+X).
S, E, N, W = -30.6, 31.5, 30.3, -28.4
PODIUM = [(-30.5, -11.1), (-18.05, -11.1), (-18.05, -12.6), (12.6, -12.6), (12.6, 27), (13.2, 27), (13.2, 33.1), (-30.5, 33.1)]
SITE = [(W, -27.4), (-24.8, -27.4), (-24.8, S), (13.6, S), (20.8, -29.6), (26.3, -26), (30.4, -19.8),
        (E, -13.6), (E, 27.3), (28.7, 27.3), (28.7, 33.1), (-30.5, 33.1), (-30.5, -11.1), (W, -11.1)]
PLACE = dict(name="Met 1", at=[-80.18773067, 25.77133356], angle=2, group="attraction",
             view=[0, 0, 66, 17.55, 60, -38], detail=68, replace=[SITE],
             lot=dict(ground=[(-31.5, -31.7), (14, -31.7), (21.5, -30.6), (27.2, -26.8), (31.5, -20.4),
                              (32.6, -13.6), (32.6, 34.1), (-31.5, 34.1)], surface="plaza"))

WHITE = "f3efe5"
SHADE = "dfdbd1"
ROOF = "d5d2c9"
TERRACE = pavers("cfc6b4")
TEAL = glass("3f8487")
DEEP = glass("2f6a70")
BLEND = glass("76a5a3")       # distant window bays, glass averaged with their spandrels
RAIL = "c1d0cc"
EDGE = "cdd8d3"             # distant slab edge and rail together
FRAME = metal("e2e6e1")
DARK = "454b4f"
STEEL = metal("aba99f")
LIT = [warm("4c8486"), warm("5b8d8b"), warm("437b80")]   # teal by day, lamplight after dark

LOFTS = [11.9, 17.9, 24.1, 30.1, 36.1, 43.1]
FLOORS = LOFTS + [49.4 + 3.043*i for i in range(24)]          # ends at 119.4
PENTHOUSES = [123.2, 126.9, 130.6]
SHOULDER, CREST, TOP = 123.2, 133.9, 134.8
LEVELS = [(a, b) for a, b in zip(FLOORS, FLOORS[1:]+[SHOULDER])]
UPPER = [(a, b) for a, b in zip(PENTHOUSES, PENTHOUSES[1:]+[TOP])]

ARC, INNER, OUTER = (13.9, -13.5), 15.5, 17.5
CROWN = (18.3, -17.7)
# Balcony recesses: centre, width along the S face. The E face mirrors them.
BAYS = [(8.6, 6.0, .6), (-13.1, 6.4, .6)]
END_BAY = (-21.15, 5.5, .15)
# Window columns on the S face: centre, width.
COLUMNS = [(12.55, 1.3), (3.75, 2.5), (-1.1, 1.45), (-4.1, 1.45), (-7.9, 2.8)]
END_COLUMNS = [(-17.45, 1.25)]


def occupied(face, bay, level):
    """The same rooms are lit in both versions."""
    h = (face*73 + bay*151 + level*89 + (level*level*7 ^ bay*29 + face*17)) % 101
    return LIT[h % 3] if h < 15 else None


def south(m):
    return m.wall((0, S), (1, S)), lambda c: c


def east(m):
    return m.wall((E, 0), (E, 1)), lambda c: -c


def arc(r, n, a0=-92, a1=2):
    return [(ARC[0]+r*cos(radians(a0+(a1-a0)*i/n)), ARC[1]+r*sin(radians(a0+(a1-a0)*i/n))) for i in range(n+1)]


def notch(bays, sign):
    """Points along a straight face with 1.5 m deep balcony recesses."""
    result = []
    for c, w, _ in sorted(bays, key=lambda b: b[0]*sign):
        c *= sign
        for t, d in ((c-w/2, 0), (c-w/2, 1.5), (c+w/2, 1.5), (c+w/2, 0)):
            result.append((t, S+d) if sign > 0 else (E-d, t))
    return result


def body(m, ring, z, top, roof, parapet=1.3):
    """White walls with a recessed roof and glazed balcony backs."""
    m.prism(ring, z, top+parapet, WHITE, cap=False)
    m.sides(ring[::-1], top, ring[::-1], top+parapet, SHADE)
    m.cap(ring, top, roof)


def main_ring(m, crest=False):
    n = 12 if m.detail else 6
    curve = arc(OUTER, n, -88, -2) if crest else arc(INNER, n)
    return ([(-18.05, S)] + notch(BAYS, 1) + [(13.7, S)] + curve + [(E, -13.4)] + notch(BAYS, -1) +
            [(E, 18.05), (12.6, 18.05), (12.6, -7.3), (11.1, -11), (7.4, -12.6), (-18.05, -12.6)])


def towers(m):
    m.prism(main_ring(m), 11.9, CREST, WHITE, cap=False)
    # The roof reaches out over the rounded balconies.
    body(m, main_ring(m, True), CREST, TOP, ROOF)
    inner, outer = arc(INNER, 8, -88, -2), arc(OUTER, 8, -88, -2)
    for a, b, c, d in zip(outer, outer[1:], inner[1:], inner):
        m.quad((*b, CREST), (*a, CREST), (*d, CREST), (*c, CREST), SHADE)
    west = [(W, -27.4), (-24.8, -27.4), (-24.8, S)] + notch([END_BAY], 1) + \
           [(-18.05, S), (-18.05, -11.1), (W, -11.1)]
    north = [(E, 18.05)] + notch([END_BAY], -1) + \
            [(E, 27.3), (28.7, 27.3), (28.7, N), (18.7, N), (18.7, 27), (10.8, 27), (10.8, 18.05)]
    body(m, west, 0, SHOULDER, TERRACE)
    body(m, north, 0, SHOULDER, TERRACE)
    # Loft tier on the north end, half the height of the garage deck again.
    m.prism([(13.2, 27), (18.7, 27), (18.7, N), (22.3, N), (22.3, 33.1), (13.2, 33.1)], 0, 49.4, WHITE, ROOF)
    m.prism([(22.3, N), (27.5, N), (27.5, 33.1), (22.3, 33.1)], 0, 43.2, WHITE, TERRACE)


def base(m):
    """Two tall public floors, with glass set between the wing ends."""
    ring = [(-18.05, S), (13.7, S)] + arc(INNER, 10 if m.detail else 6) + \
           [(E, -13.4), (E, 18.05), (12.6, 18.05), (12.6, -12.6), (-18.05, -12.6)]
    m.prism(ring, 0, 11.9, WHITE, cap=False)
    m.box(-21.15, S+.75, 0, 5.5, 1.5, 11.9, WHITE, bottom=False)
    m.box(E-.75, 21.15, 0, 1.5, 5.5, 11.9, WHITE, bottom=False)
    for f, (wall, at) in enumerate((south(m), east(m))):
        for i, c in enumerate((8.6, 1.6, -5.4, -13.1, -21.15)):
            for z, h in ((.4, 4.7), (6.3, 4.4)):
                wall.panel(at(c), z, 5.1, h, LIT[i % 3] if (i+f+int(z)) % 3 == 0 else DEEP, .06)
                if m.detail:
                    for t in (-1.7, 0, 1.7):
                        wall.box(at(c)+t, z, .12, .16, h, FRAME, .09)
    n = 10 if m.detail else 5
    ring = arc(INNER+.06, n)
    for i, (a, b) in enumerate(zip(ring, ring[1:])):
        for z, h in ((.4, 5), (6.3, 4.4)):
            m.wall(a, b).panel(hypot(b[0]-a[0], b[1]-a[1])/2, z, 14/n*1.55, h, LIT[1] if i % 4 == 1 else DEEP, .04)
    if m.detail:
        for x, y in arc(OUTER-.7, 6):
            m.column(x, y, 0, .48, 11.9, WHITE, 8, cap=False)


def balcony(m, wall, s, width, z, out, depth):
    """Slab edge and glass rail in one front face, with the walking surface behind."""
    a, b = s-width/2, s+width/2
    p, q = out-depth, out
    if m.detail:
        m.quad(wall.pt(a, z-.24, q), wall.pt(b, z-.24, q), wall.pt(b, z+.1, q), wall.pt(a, z+.1, q), WHITE)
        m.quad(wall.pt(a, z+.1, q), wall.pt(b, z+.1, q), wall.pt(b, z+1.1, q), wall.pt(a, z+1.1, q), RAIL)
    else:
        m.quad(wall.pt(a, z-.24, q), wall.pt(b, z-.24, q), wall.pt(b, z+1.1, q), wall.pt(a, z+1.1, q), EDGE)
    m.quad(wall.pt(a, z+.1, q), wall.pt(b, z+.1, q), wall.pt(b, z+.1, p), wall.pt(a, z+.1, p), SHADE)
    if m.detail:
        m.quad(wall.pt(b, z-.24, q), wall.pt(a, z-.24, q), wall.pt(a, z-.24, p), wall.pt(b, z-.24, p), SHADE)
        if out > 0:
            for t, u in ((a, 1), (b, -1)):
                r = [wall.pt(t, z-.24, q), wall.pt(t, z+1.1, q), wall.pt(t, z+1.1, 0), wall.pt(t, z-.24, 0)]
                m.quad(*(r if u > 0 else r[::-1]), RAIL)


def recesses(m, wall, at, f, bays, levels, first=0):
    """Sliding glass at the back of each recess, one lit room at a time."""
    z0, z1 = levels[0][0], levels[-1][1]
    for i, (c, w, out) in enumerate(bays):
        wall.panel(at(c)+.55, z0+.1, w-1.4, z1-z0-.4, TEAL, -1.44)
        for k, (z, top) in enumerate(levels):
            light = occupied(f, 20+i, first+k)
            if light:
                wall.panel(at(c)+.55, z+.15, w-1.4, top-z-.75, light, -1.38)
            balcony(m, wall, at(c), w, z, out, out+1.5)


def windows(m, wall, at, f, columns, levels, first=0, out=.05):
    """Stacked windows. Far away each column is one strip plus the lit rooms."""
    for i, (c, w) in enumerate(columns):
        if not m.detail:
            wall.panel(at(c), levels[0][0]+.8, w, levels[-1][1]-levels[0][0]-1.1,
                       TEAL if f < 2 and i else BLEND, out)
        for k, (z, top) in enumerate(levels):
            light = occupied(f, i, first+k)
            h = top-z-(1.05 if top-z < 5 else 1.3)
            if m.detail or light:
                tone = light or (DEEP if (i*5+k*3+f) % 7 < 3 else TEAL)
                wall.panel(at(c), z+.72, w, h, tone, out+.03)
            if m.detail:
                wall.panel(at(c), z+.72+h*.3, w, .09, FRAME, out+.06)
                if w > 2:
                    wall.panel(at(c), z+.72, .09, h, FRAME, out+.06)


def corner(m, k, z, top):
    """Rounded balconies and the glass behind them."""
    n = 10 if m.detail else 5
    ring, back = arc(OUTER, n), arc(INNER+.05, n)
    for i in range(n):
        a, b, c, d = ring[i], ring[i+1], back[i+1], back[i]
        m.quad((*a, z-.26), (*b, z-.26), (*b, z+.14), (*a, z+.14), WHITE)
        m.quad((*a, z+.14), (*b, z+.14), (*b, z+1.12), (*a, z+1.12), RAIL)
        m.quad((*a, z+.1), (*b, z+.1), (*c, z+.1), (*d, z+.1), SHADE)
        if m.detail:
            m.quad((*b, z-.26), (*a, z-.26), (*d, z-.26), (*c, z-.26), SHADE)
    rooms = arc(INNER+.07, 10)
    for i in range(10):
        light = occupied(5, i, k)
        if light and i % 5 != 2:
            a, b = rooms[i], rooms[i+1]
            m.quad((*a, z+.2), (*b, z+.2), (*b, top-.55), (*a, top-.55), light)


def corner_glass(m):
    n = 10 if m.detail else 5
    ring = arc(INNER+.04, n)
    for i, (a, b) in enumerate(zip(ring, ring[1:])):
        if m.detail and i % 5 == 2:
            continue                   # solid piers between the apartments
        m.quad((*a, 12.1), (*b, 12.1), (*b, CREST), (*a, CREST), TEAL)


def facades(m):
    for f, (wall, at) in enumerate((south(m), east(m))):
        recesses(m, wall, at, f, BAYS, LEVELS+UPPER)
        recesses(m, wall, at, f+6, [END_BAY], LEVELS)
        windows(m, wall, at, f, COLUMNS, LEVELS+UPPER)
        windows(m, wall, at, f+6, END_COLUMNS, LEVELS)
        if not m.detail:
            # Wall-colored bands restore the floor lines across the merged windows.
            for z, _ in (LEVELS+UPPER)[1:]:
                wall.panel(at(-2.2), z-.33, 14.6, 1.05, WHITE, .1)
        # Loft balconies cross the middle windows as well.
        for z in LOFTS[:5] if m.detail else ():
            for c, w in ((-1.0, 4.6), (-5.9, 4.6)):
                balcony(m, wall, at(c), w, z, .75, .75)
    for k, (z, top) in enumerate(LEVELS+UPPER):
        corner(m, k, z, top)
    corner_glass(m)

    # Ends of the wings.
    windows(m, m.wall((W, -27.4), (-24.8, -27.4)), lambda c: c, 8, [(1.8, 1.9)], LEVELS)
    windows(m, m.wall((E, 18.05), (E, 27.3)), lambda c: c, 9, [(7.6, 1.6)], LEVELS)
    windows(m, m.wall((W, -11.1), (W, -27.4)), lambda c: c, 10,
            [(2.2, 1.5), (6.3, 1.1), (8.3, 1.1), (12.7, 3.0)], LEVELS)
    windows(m, m.wall((28.7, N), (18.7, N)), lambda c: c, 11, [(2.4, 2.4), (6.9, 1.5)], LEVELS[6:], 6)
    windows(m, m.wall((27.5, 33.1), (13.2, 33.1)), lambda c: c, 12, [(2.5, 2.4), (7.4, 1.5), (11.5, 2.4)],
            LEVELS[:5])

    # Courtyard side, visible above the pool deck.
    tall, high = LEVELS[6:], LEVELS[6:]+UPPER
    wing = m.wall((7.4, -12.6), (-18.05, -12.6))
    windows(m, wing, lambda c: c, 13, [(4.9, 2.1), (15.6, 1.4), (19.8, 1.4)], high, 6)
    side = m.wall((12.6, 18.05), (12.6, -7.3))
    windows(m, side, lambda c: c, 14, [(3.2, 1.4), (8.0, 1.4), (20.5, 2.1)], high, 6)
    windows(m, m.wall((10.8, 27), (10.8, 18.05)), lambda c: c, 15, [(2.2, 1.6), (6.6, 1.6)], tall, 6)
    for f, wall, s, w in ((16, wing, 10.5, 5.6), (17, side, 15.3, 5.6)):
        recess_flat(m, f, wall, s, w, high)
    recess_flat(m, 18, m.wall((-18.05, -11.1), (W, -11.1)), 5.4, 5, tall)
    for i, (a, b) in enumerate((((12.6, -7.3), (11.1, -11)), ((11.1, -11), (7.4, -12.6)))):
        wall = m.wall(a, b)
        recess_flat(m, 19+i, wall, wall.length/2, wall.length-.1, high)


def recess_flat(m, f, wall, s, w, levels):
    """Projecting balconies in front of a flat glazed bay."""
    wall.panel(s, levels[0][0]+.1, w-1, levels[-1][1]-levels[0][0]-.5, TEAL, .05)
    for k, (z, top) in enumerate(levels):
        light = occupied(f, 0, k)
        if light:
            wall.panel(s, z+.15, w-1, top-z-.75, light, .1)
        balcony(m, wall, s, w, z, 1.2, 1.2)


def garage(m):
    m.prism(PODIUM, 0, 44.3, WHITE, cap=False)
    m.sides(PODIUM[::-1], 43.2, PODIUM[::-1], 44.3, SHADE)
    m.cap(PODIUM, 43.2, TERRACE)
    # The taller amenity room in the northwest corner.
    m.prism([(-30.5, 18), (-27.6, 18), (-17.2, 29), (-19.6, 33.1), (-30.5, 33.1)], 43.2, 47.2, WHITE, ROOF)
    # Open parking levels, dark behind a white grid.
    for wall, start, bays, pitch in ((m.wall((-30.5, 33.1), (-30.5, -11.1)), 7.6, 8, 4.1),
                                     (m.wall((13.2, 33.1), (-30.5, 33.1)), 3.2, 8, 4.1)):
        for level in range(11):
            z = 4.7+level*3.42
            if m.detail:
                for i in range(bays):
                    wall.panel(start+pitch*(i+.5), z, 3.45, 1.75, DARK, .05)
            else:
                wall.panel(start+pitch*bays/2, z, pitch*bays-.65, 1.6, "5d6264", .05)
        for i in range(0, bays, 2):
            wall.panel(start+pitch*(i+.5), .3, 3.3, 3.2, DEEP, .06)


def pool_deck(m):
    n = 28 if m.detail else 12
    def lobe(k):
        return [(-6.9+(r+k)*cos(a), 8.2+(r+k)*sin(a)) for i in range(n)
                for a in [tau*i/n] for r in [7.1+1.0*cos(4*a+.5)]]
    if m.detail:
        m.prism(lobe(.45), 43.2, 43.42, "e9e5da")
    m.cap(lobe(0), 43.47, water("3f9fb5"))
    lawn = turf("78965f")
    m.cap([(-29.4, -9.8), (-17.5, -9.8), (-22.5, -5.5), (-26.6, .5), (-29.4, 7.5)], 43.3, lawn)
    m.box(-7.5, 30.2, 43.2, 11, 4.6, .3, lawn, bottom=False)
    m.box(5.2, 21.2, 43.2, 9.5, 5.2, .3, lawn, bottom=False)
    m.box(9.4, 5, 43.2, 3, 15, .3, lawn, bottom=False)
    for x, y, h in ((-19.2, -5.6, 7), (-9.1, -9.3, 6.5), (-5.4, -9, 7), (-10.6, 20.4, 6), (1.5, 20.5, 7.5),
                    (4.2, 14.2, 8), (3.6, 8, 7.5), (8.8, 11.5, 7), (8.6, 1.5, 7)):
        m.tree(x, y, 43.3, h, "palm")
    if m.detail:
        for i in range(9):
            m.box(-16.6+i*2.05, -2.6, 43.2, .75, 1.9, .42, "eee9dd", bottom=False)
            m.box(-16.6+i*2.05, 19.2 if i < 4 else 18.2, 43.2, .75, 1.9, .42, "eee9dd", bottom=False)


def penthouses(m):
    for x, y, w, d, z in ((-11.6, -16.3, 12.5, 7.4, TOP), (-14.2, -20.3, 7.6, 4.0, TOP),
                          (-21.25, -20.3, 6.5, 4.0, SHOULDER), (17.75, 11.9, 10.3, 12.3, TOP),
                          (20.95, 21.75, 3.9, 7.4, SHOULDER)):
        m.box(x, y, z, w, d, 140.6-z, WHITE, top=ROOF, bottom=False)
    if m.detail:
        for x, y in ((-6, -25), (1, -18), (4, -26), (26, 2), (27.5, 12), (17, 0)):
            m.box(x, y, TOP, 1.4, 1.1, .9, metal("c5c8c5"), bottom=False)
        for x, y in ((-10, -16), (18, 12)):
            m.box(x, y, 140.6, 2.1, 1.7, 1, metal("bfc3c1"), bottom=False)


def crown_top(x, y):
    return 146.2 + 2.8*((x-CROWN[0])-(y-CROWN[1]))/(9.9*2**.5)


def crown(m):
    """Ribbed screen around the cooling plant. Its rim rises toward the bay."""
    n = 36
    outer, inner = circle(*CROWN, 9.9, n), circle(*CROWN, 9.55, n)
    for (a, b), (c, d) in zip(edges(outer), edges(inner)):
        ta, tb = crown_top(*a), crown_top(*b)
        m.quad((*a, TOP), (*b, TOP), (*b, tb), (*a, ta), STEEL)
        m.quad((*d, 138), (*c, 138), (*c, ta), (*d, tb), metal("827f78"))
        m.quad((*a, ta), (*b, tb), (*d, tb), (*c, ta), FRAME)
    m.cap(inner, 138.3, "74777a")
    if m.detail:
        for i, (x, y) in enumerate(outer):
            u, v = (x-CROWN[0])/9.9, (y-CROWN[1])/9.9
            t = crown_top(x, y)
            m.box(x+.1*u, y+.1*v, TOP, .26, .16, t-TOP, FRAME, tau*i/n, bottom=False)
        ring = circle(*CROWN, 7.6, 18)
        rim = circle(*CROWN, 9.5, 18, tau/36)
        for i in range(18):
            a, b, c = ring[i], ring[(i+1) % 18], rim[i]
            pa, pb, pc = [(*p, crown_top(*p)-.5) for p in (a, b, c)]
            m.beam(pa, pb, .13, FRAME, 3)
            m.beam(pa, pc, .1, FRAME, 3)
            m.beam(pc, pb, .1, FRAME, 3)
    m.box(*CROWN, 138.3, 7.4, 7.4, 5.7, metal("8c9293"), tau/8, top="6c7274", bottom=False)
    for i in range(4):
        x, y = CROWN[0]+2.55*cos(tau*i/4), CROWN[1]+2.55*sin(tau*i/4)
        m.column(x, y, 144, 1.55, .85, metal("a9aeae"), 12 if m.detail else 6, cap="343a3e")


def canopy(m):
    """Glazed steel canopy over the boulevard entrance."""
    m.box(36.4, 12.3, 8.0, 9.6, 10.2, .22, glass("9fb7b6"))
    if m.detail:
        for i in range(6):
            m.box(36.4, 7.4+i*1.96, 8.22, 9.7, .16, .26, FRAME, bottom=False)
        for i in range(5):
            m.box(31.9+i*2.25, 12.3, 8.22, .16, 10.2, .26, FRAME, bottom=False)
    for y in (7.7, 16.9):
        m.box(40.7, y, 0, .32, .32, 8, FRAME, top=False, bottom=False)
    m.light(33.5, 12.3, 5, 6, "ffcf98")


def build(m):
    garage(m)
    base(m)
    towers(m)
    facades(m)
    pool_deck(m)
    penthouses(m)
    crown(m)
    canopy(m)
