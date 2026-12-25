"""235 Pine Street. Local metres, +Y faces Pine. See source.json."""
from zlib import crc32
from math import cos, pi, sin
from art import ashlar, glass, lit, metal, warm, window, edges, scale

PLACE = dict(name="235 Pine Street", at=[-122.4002918, 37.7919138], angle=9,
             group="building", view=[0, 2, 47, 17.95, 50, 212], detail=54,
             replace=[[(-10.6, -20), (10.8, -20), (10.8, 19.4), (-10.6, 19.4)]])

STONE, PALE, TRIM = ashlar("dccbbb"), "e0d3c5", "cdbbaa"
SIDE, ROOF, DECK = "d3c5b7", "e6e5e0", "bcb6ad"
GLASS, SLOT = glass("3f6f8d"), "4a4642"
BRONZE, DARKBRONZE, STEEL = metal("9a7748"), metal("54422f"), metal("7d746b")
LIT = (window("6b8590"), window("7b8786"), window("65808f"))

E, W, N, S = 9.4, -9.75, 20.3, -19.45     # shaft planes
PITCH, FLOOR, ROWS = 2.3, 3.83, 18        # window bay, storey, office rows
SILL0, PANE, WIDE = 19.36, 1.95, 1.48     # lowest sill, glass height and width
BASE, SHAFT, STEP1, STEP2, TOP = 19.5, 88.1, 91.9, 95.72, 99.35
NX = [3.35, 1.05, -1.25, -3.55]           # points of the folded Pine bays
UP, DOWN = [11.95, 14.25], [-13.35, -11.05]
DEEP, HALF = 1.05, PITCH/2


def fold(points, at):
    """Folded bays: valley, point, valley ... at(s, inset) gives a corner."""
    out = [at(points[0]-(points[1]-points[0])/2, DEEP)]
    for a in points:
        out += [at(a, 0), at(a+(points[1]-points[0])/2, DEEP)]
    return out


def east(s, d): return (E-d, s)
def north(s, d): return (s, N-d)
def west(s, d): return (W+d, s)
def south(s, d): return (s, S+d)


# Each group of folded bays as (name, corner function, points along the wall).
FOLDS = [("e", east, DOWN), ("e", east, UP), ("n", north, NX),
         ("w", west, UP[::-1]), ("w", west, DOWN[::-1]), ("s", south, NX[::-1])]


def shaft_ring():
    ring = [(E, S)]
    for i, (_, at, pts) in enumerate(FOLDS):
        f = fold(pts, at)
        first, last = pts[0]-(pts[1]-pts[0])/2, pts[-1]+(pts[1]-pts[0])/2
        ring += [at(first, 0)]+f+[at(last, 0)]
        if i in (1, 2, 4):
            ring.append({1: (E, N), 2: (W, N), 4: (W, S)}[i])
    return ring


def step_one():
    ring = []
    for k in range(13):
        ring.append((E, -13.35+k*PITCH))
        if k < 12:
            ring.append((E-DEEP, -13.35+(k+.5)*PITCH))
    for pts, at in ((NX, north), (UP[::-1], west), (DOWN[::-1], west), (NX[::-1], south)):
        ring += fold(pts, at)[1:-1]
    return ring


def step_two():
    ring = []
    for k in range(6):
        ring.append((E, -11.05+k*2*PITCH))
        if k < 5:
            ring.append((E-2.1, -11.05+(k+.5)*2*PITCH))
    return ring+[(1.05, N), (-.1, N-DEEP), (-1.25, N), (W, 11.95), (W, -11.05),
                 (-1.25, S), (-.1, S+DEEP), (1.05, S)]


CROWN = [(7.2, -11), (7.2, 11.85), (-.1, 19.35), (-7.4, 11.85), (-7.4, -11), (-.1, -18.4)]


def tier(m, ring, z, top, deck, k=.965, tint=STONE, floor=DECK):
    """Stone walls, a level parapet and a sunken terrace behind it."""
    inner = scale(ring, k, *[(1-k)*c for c in (-.15, .43)])
    m.sides(ring, z, ring, top, tint)
    m.cap(ring, top, PALE, [inner[::-1]])
    m.sides(inner[::-1], deck, inner[::-1], top, PALE)
    m.cap(inner, deck, floor)


def room(face, floor, bay):
    """The same rooms are occupied at both levels of detail."""
    k = crc32(f"pine235/{face}/{floor}/{bay}".encode())
    return LIT[k // 100 % 3] if k % 100 < 17 else GLASS


def louvre(m, wall, s, z, w, h, fins=5):
    wall.panel(s, z, w, h, SLOT if m.detail else "8b8178", .03)
    if m.detail:
        for i in range(fins):
            q, a = wall.pt, s-w/2+w*(i+.5)/fins
            m.quad(q(a-.075, z, .16), q(a+.075, z, .16), q(a+.075, z+h, .16), q(a-.075, z+h, .16), PALE)
            for b in (a-.075, a+.075):
                f = (q(b, z, .03), q(b, z, .16), q(b, z+h, .16), q(b, z+h, .03))
                m.quad(*(f if b < a else f[::-1]), TRIM)


def pane(m, wall, s, z, w, tint):
    wall.panel(s, z, w, PANE, tint, .04)
    if m.detail:                          # projecting sill, seen from above
        q, a, b = wall.pt, s-w/2, s+w/2
        m.quad(q(a, z-.16, .11), q(b, z-.16, .11), q(b, z, .11), q(a, z, .11), TRIM)
        m.quad(q(a, z, .11), q(b, z, .11), q(b, z, .02), q(a, z, .02), PALE)


def flat_bays(m, name, wall, centres):
    """Punched square windows between slim vertical ribs."""
    for i, s in enumerate(centres):
        for f in range(ROWS):
            pane(m, wall, s, SILL0+f*FLOOR+(.2 if f == 0 else 0), WIDE, room(name, f, i))
    if m.detail:
        q = wall.pt
        for s in sorted({round(c+d*HALF, 2) for c in centres for d in (-1, 1)}):
            a, b, z = max(.02, s-.19), min(wall.length-.02, s+.19), BASE
            if b-a < .1:
                continue
            m.quad(q(a, z, .15), q(b, z, .15), q(b, SHAFT, .15), q(a, SHAFT, .15), PALE)
            m.quad(q(a, z, 0), q(a, z, .15), q(a, SHAFT, .15), q(a, SHAFT, 0), TRIM)
            m.quad(q(b, z, .15), q(b, z, 0), q(b, SHAFT, 0), q(b, SHAFT, .15), TRIM)
            m.quad(q(a, SHAFT, .15), q(b, SHAFT, .15), q(b, SHAFT, 0), q(a, SHAFT, 0), PALE)


def folded(m, wall_a, wall_b, z, tint):
    """Glass turning the point of one folded bay."""
    pane(m, wall_a, wall_a.length-.64, z, 1.2, tint)
    pane(m, wall_b, .64, z, 1.2, tint)


def shaft(m):
    ring = shaft_ring()
    m.sides(ring, 9.4, ring, SHAFT, STONE)
    inner = [(E-.35, S+1.4), (E-1.4, S+1.4), (E-1.4, N-1.4), (W+1.4, N-1.4), (W+1.4, S+1.4)][1:]
    m.cap(ring, SHAFT, PALE, [inner[::-1]])
    m.sides(inner[::-1], SHAFT-.55, inner[::-1], SHAFT, PALE)
    m.cap(inner, SHAFT-.55, DECK)
    ew = {"e": m.wall((E, S), (E, N)), "w": m.wall((W, N), (W, S)),
          "n": m.wall((E, N), (W, N)), "s": m.wall((W, S), (E, S))}
    corner = [-17.95, -15.65, 16.55, 18.85]
    flat_bays(m, "e", ew["e"], [y-S for y in corner[:2]])
    flat_bays(m, "em", ew["e"], [-8.75+i*PITCH-S for i in range(9)])
    flat_bays(m, "e2", ew["e"], [y-S for y in corner[2:]])
    flat_bays(m, "w", ew["w"], [N-y for y in corner[:1:-1]])
    flat_bays(m, "w2", ew["w"], [N-y for y in corner[1::-1]])
    for name in "ns":
        for k, xs in enumerate(((7.95, 5.65), (-5.85, -8.15))):
            c = [E-x if name == "n" else x-W for x in xs]
            flat_bays(m, name+str(k), ew[name], c)
    for g, (name, at, pts) in enumerate(FOLDS):
        c = fold(pts, at)
        for i in range(len(pts)):
            a, b = m.wall(c[2*i], c[2*i+1]), m.wall(c[2*i+1], c[2*i+2])
            for f in range(ROWS):
                folded(m, a, b, SILL0+f*FLOOR+(.2 if f == 0 else 0), room(f"fold{g}", f, i))
    # Blank service core against 180 Sansome Street.
    core = [(W+.1, 10.15), (-11.4, 10.15), (-11.4, -9.5), (W+.1, -9.5)]
    m.sides(core, 19, core, SHAFT-.02, SIDE)
    m.cap(core, SHAFT-.02, PALE)
    if m.detail:
        side = m.wall(core[1], core[2])
        for f in range(1, ROWS+1):
            side.panel(side.length/2, BASE+f*FLOOR-.6, side.length, .07, TRIM, .025)


def crown(m):
    one, two = step_one(), step_two()
    tier(m, one, SHAFT-.6, STEP1, STEP1-.5)
    tier(m, two, STEP1-.55, STEP2, STEP2-.42)
    tier(m, CROWN, STEP2-.45, TOP, 98., .94, PALE, ROOF)
    z = SILL0+ROWS*FLOOR+.1
    for i, (a, b) in enumerate(edges(one)):
        w = m.wall(a, b)
        if w.length < 2:                  # folded glass, lit in pairs
            point = b if i % 2 else a
            s = w.length-.64 if point == b else .64
            pane(m, w, s, z, 1.2, room("step", 0, i//2))
        elif w.length < 10:               # terrace glazing on the splayed walls
            for k in (-1, 0, 1):
                pane(m, w, w.length/2+k*PITCH, z, WIDE, room("splay", i, k))
    for a, b in edges(two):
        w = m.wall(a, b)
        if w.length < 2:
            louvre(m, w, w.length/2, STEP1+.35, 1.1, 2.7, 4)
        elif w.length < 4:
            louvre(m, w, w.length/2, STEP1+.35, 2.1, 2.7, 6)
    # Screened plant, exhaust duct and the half-round opening behind the north point.
    m.box(-3.35, .4, 98., 3.9, 16.2, 1.25, metal("cfd0cc"), top="d9d9d4", bottom=False)
    m.box(1.3, 7.1, 98., 1.4, 2.3, 2.2, metal("b9bcba"), bottom=False)
    m.box(1.55, 2.2, 99.2, .7, 7.5, .7, metal("c3c6c4"))
    m.box(2.6, -2.2, 98., 1.9, 2.1, 3.65, metal("b4b8b6"), bottom=False)
    half = [(-.1+2.7*cos(pi*i/8), 11.3+3*sin(pi*i/8)) for i in range(9)]
    m.prism(half, 98., 98.45, PALE, cap="4c5258")
    if m.detail:
        for y in (-4.45, -1.2, 2.05, 5.3):
            m.box(-3.35, y, 99.25, 3.9, .1, .06, "aeb1ae", bottom=False)
        for x in (-1.4, -.1, 1.2):
            m.box(x, 12.5, 98.45, .16, 2.3, .14, PALE, bottom=False)
        m.box(1.55, 0, 98., .3, .3, 1.2, STEEL, bottom=False)
        m.box(1.55, 4.4, 98., .3, .3, 1.2, STEEL, bottom=False)


def base(m):
    plinth = [(-11.2, -20.6), (11.25, -20.6), (11.25, 19.9), (9, 19.9), (9, 18.5),
              (-9, 18.5), (-9, 19.9), (-11.2, 19.9)]
    m.sides(plinth, -1, plinth, BASE, SIDE)
    m.cap(plinth, BASE-.45, DECK)
    for x, y, w, d in ((11.05, -.35, .4, 40.5), (-11., -.35, .4, 40.5), (0, -20.4, 21.7, .4)):
        m.box(x, y, BASE-.45, w, d, .47, PALE, bottom=False)
    # Two street piers, each with a garage portal and stone louvres.
    for a, b, bays, mid in ((E, 4.5, (5.65, 7.95), 7.15), (-4.7, W, (-5.85, -8.15), -7.4)):
        w = m.wall((a, N), (b, N))
        lo, hi = a-mid-1.9, a-mid+1.9
        q = w.pt
        for s0, s1, z0, z1 in ((0, lo, -1, 4.5), (hi, w.length, -1, 4.5), (0, w.length, 4.5, 9.4)):
            m.quad(q(s0, z0), q(s1, z0), q(s1, z1), q(s0, z1), STONE)
        m.quad(q(lo, -1), q(lo, -1, -1.6), q(lo, 4.5, -1.6), q(lo, 4.5), SIDE)
        m.quad(q(hi, -1, -1.6), q(hi, -1), q(hi, 4.5), q(hi, 4.5, -1.6), SIDE)
        m.quad(q(lo, 4.5, -1.6), q(hi, 4.5, -1.6), q(hi, 4.5), q(lo, 4.5), TRIM)
        m.quad(q(lo, -1, -1.6), q(hi, -1, -1.6), q(hi, 4.5, -1.6), q(lo, 4.5, -1.6), metal("6f655b"))
        for x, y0, y1 in ((a, 19, N), (b, 18.4, N)):
            f = ((x, y0, -1), (x, y1, -1), (x, y1, 9.4), (x, y0, 9.4))
            # East and west cheeks of the pier.
            m.quad(*(f if x == a else f[::-1]), STONE)
        w.box(w.length/2, 9.22, w.length+.1, .4, .3, PALE, .1)
        for x in bays:
            louvre(m, w, a-x, 5.35, 1.4, 3.)
            louvre(m, w, a-x, 10.2, 1.4, 8.2)
        if m.detail:
            for z in (12.9, 15.7):
                for x in bays:
                    w.panel(a-x, z, 1.4, .16, TRIM, .17)
            for s0, s1 in ((0, lo), (hi, w.length)):
                w.panel((s0+s1)/2, 0, s1-s0, .7, "5b6064", .03)
    # Splayed entrance under the folded shaft. The bronze panels are left blank.
    P = [(4.5, 19.8), (3.5, 19.8), (2.3, 18.6), (-2.5, 18.6), (-3.7, 19.8), (-4.7, 19.8)]
    for i in (0, 1, 3, 4):
        a, b = P[i], P[i+1]
        m.quad((*a, -1), (*b, -1), (*b, 8.6), (*a, 8.6), STONE)
    lintel = m.wall(P[0], P[5])
    lintel.panel(4.6, 8.6, 9.2, .8, PALE, 0)
    m.quad((4.5, 18.6, 8.6), (-4.7, 18.6, 8.6), (-4.7, 19.8, 8.6), (4.5, 19.8, 8.6), TRIM)
    m.quad((4.5, 19.8, 9.4), (-4.7, 19.8, 9.4), (-4.7, 18.5, 9.4), (4.5, 18.5, 9.4), PALE)
    door = m.wall(P[2], P[3])
    door.panel(2.4, 0, 4.8, 8.6, DARKBRONZE, 0)
    door.panel(2.4, .6, 4.5, 3.5, warm("c98f50"), .04)
    if m.detail:
        for i in range(5):
            door.panel(.12+i*1.14, 0, .12, 8.4, BRONZE, .1)
        for i in range(10):
            door.panel(2.4, .5+i*.86, 4.8, .1, BRONZE, .1)
    for i in (1, 3):                      # tall lanterns on the splays
        w = m.wall(P[i], P[i+1])
        w.box(w.length/2, 2.1, .62, .3, 2.3, DARKBRONZE, .16)
        w.panel(w.length/2, 2.25, .46, 2., lit("ffdca8"), .33)
        if m.detail:
            for z in (2.85, 3.6):
                w.panel(w.length/2, z, .5, .06, DARKBRONZE, .35)
        m.light(*w.pt(w.length/2, 3.2, .9), 4.5, "ffc98d")
    # Bowed steel canopy, without its street number.
    n = 8 if m.detail else 4
    arc = [(-.1+3.6*(1-2*i/n), 20.0+1.35*(1-(1-2*i/n)**2)) for i in range(n+1)]
    for a, b in zip(arc, arc[1:]):
        m.quad((*a, 8.75), (*b, 8.75), (*b, 9.45), (*a, 9.45), STEEL)
        m.quad((*b, 8.75), (*a, 8.75), (*a, 9.45), (*b, 9.45), STEEL)
    ring = [(x, y) for x, y in arc]+[(-3.7, 19.8), (3.5, 19.8)]
    m.cap(ring, 9.2, STEEL)
    m.cap(ring[::-1], 9.18, STEEL)
    # Two plain cloth flags on angled staffs, no emblems.
    for x, cloth in ((4.95, "a94d50"), (-5.15, "ece9e2")):
        m.beam((x, 20.3, 8.8), (x, 22.7, 11.1), .06, STEEL, 4)
        c = [(x, 21.2, 9.65), (x+.12, 21.35, 7.9), (x-.1, 22.45, 9.), (x, 22.65, 11.)]
        m.quad(*c, cloth)
        m.quad(*c[::-1], cloth)
    if m.detail:
        for x in (2.75, -2.95):
            m.box(x, 20.2, -.3, 1.3, .7, .95, "5f5853", bottom=False)
            m.ellipsoid(x, 20.2, .95, .75, .42, .45, "4f7048", 7, 4)


def build(m):
    base(m)
    shaft(m)
    crown(m)
