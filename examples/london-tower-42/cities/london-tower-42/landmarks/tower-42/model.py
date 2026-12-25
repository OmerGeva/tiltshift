"""Tower 42, 25 Old Broad Street. Three staggered leaves carried by a taller core."""
from math import cos, sin, pi, radians, hypot
from art import ashlar, glass, lit, metal, pavers, warm


def trefoil(*sides):
    """Twelve edges with threefold rotation. Each lobe turns out, around and back in."""
    ring, x, y = [], 0, 0
    for lobe in range(3):
        for length, turn in zip(sides, (-90, -30, 30, 90)):
            ring.append((x, y))
            a = radians(turn+120*lobe)
            x, y = x+length*cos(a), y+length*sin(a)
    cx, cy = (sum(p[i] for p in ring[::4])/3 for i in (0, 1))
    return [(x-cx, y-cy) for x, y in ring]


def spread(ring, k):
    return [(x*k, y*k) for x, y in ring]


LEAF = trefoil(11.2, 16, 9.6, 8)
CORE = trefoil(5.6, 9.8, 5.6, 5.6)
BAYS = (7, 10, 6, 5)
FLOOR = 3.5
FIRST = 20.5            # underside of the lowest cantilevered level
STARTS = (0, 2, 4)      # south, north-east and north-west leaves
RISE = 38               # storeys in each leaf
BANDS = (7, 15, 24, 32) # dark plant storeys, counted from the lowest level

PLACE = dict(name="Tower 42", at=[-0.083752, 51.515189], angle=-11,
             group="attraction", view=[0, 0, 88, 16.95, 58, 38], detail=48,
             replace=[LEAF],
             lot=dict(ground=spread(LEAF, 1.06), surface="plaza"))

RIB = metal("c6c4bd")
DARK = glass("2f363d")
BROWN = metal("66574f")
PLANT = metal("25272a")
SOFFIT = ashlar("6f6257")
STRIP = ashlar("c9c1b1")
DECK = metal("6e6862")
CLAD = metal("48504b")
FIN = metal("3a403d")
ROD = lit("6a6496")
RAIL = metal("343a38")
LOUVRE = metal("23282a")
ROOF = metal("a9aaa5")
STEEL = metal("d0d2cf")
STONE = ashlar("8a7a6b")
CROWN = 181.2


def lobe(ring, k):
    """The four outer edges of one lobe as five points."""
    return [ring[(4*k+i) % 12] for i in range(5)]


def rounded(path, r):
    """Replace the three outward corners with short curved returns."""
    out = [path[0]]
    for a, b, c in zip(path, path[1:], path[2:]):
        u, v = (tuple((q-p)/hypot(e[0]-b[0], e[1]-b[1]) for p, q in zip(b, e)) for e in (a, c))
        p, q = ((b[0]+r*w[0], b[1]+r*w[1]) for w in (u, v))
        mid = tuple(.25*s+.5*t+.25*w for s, t, w in zip(p, b, q))
        out += [p, mid, q]
    return out+[path[-1]]


def fin(m, wall, s, z, width, depth, h, tint):
    """Three exposed faces and a lid. The back is against the wall."""
    a, b, c, d = (wall.xy(s+t*width/2, o) for t, o in ((-1, 0), (-1, depth), (1, depth), (1, 0)))
    for p, q in ((a, b), (b, c), (c, d)):
        m.quad((*p, z), (*q, z), (*q, z+h), (*p, z+h), tint)
    m.quad(*((*p, z+h) for p in (a, b, c, d)), tint)


def leaf(m, k):
    z = FIRST+STARTS[k]*FLOOR
    top = z+RISE*FLOOR
    outer = lobe(LEAF, k)
    path = rounded(outer, 1.15)
    centre = (0, 0)
    plan = path+[centre]

    for a, b in zip(path, path[1:]):
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), DARK)
        if m.detail and hypot(b[0]-a[0], b[1]-a[1]) < 1.5:
            # Brown floor panels continue around the curved corners.
            turn = m.wall(a, b)
            for f in range(RISE):
                plant = f+STARTS[k] in BANDS
                turn.panel(turn.length/2, z+f*FLOOR, turn.length, FLOOR if plant else 1.25,
                           PLANT if plant else BROWN, .06)
    # Radial party walls show only above and below the neighbouring leaves.
    for a, b, other in ((path[-1], centre, (k+1) % 3), (centre, path[0], (k-1) % 3)):
        low = FIRST+STARTS[other]*FLOOR
        high = low+RISE*FLOOR
        for u, v in ((z, min(low, top)), (max(high, z), top)):
            if v > u:
                m.quad((*a, u), (*b, u), (*b, v), (*a, v), STRIP)
    m.cap(plan, top-.02, DECK)

    # The core flares into a deep bracket under the lowest office floor.
    foot = lobe(spread(CORE, 1.02), k)+[centre]
    lip = lobe(spread(LEAF, .93), k)+[centre]
    m.sides(foot, z-5.2, lip, z-.6, SOFFIT)
    m.sides(lip, z-.6, lip, z, SOFFIT)
    m.cap(plan[::-1], z, SOFFIT)

    storeys = [j-STARTS[k] for j in BANDS]
    for j, (a, b) in enumerate(zip(outer, outer[1:])):
        wall, n = m.wall(a, b), BAYS[j]
        inset = [0 if j == 0 else 1.15, 0 if j == 3 else 1.15]
        clear = wall.length-sum(inset)
        mid = inset[0]+clear/2
        pitch = wall.length/n
        for f in range(RISE):
            y = z+f*FLOOR
            if f in storeys:
                wall.panel(mid, y+.1, clear, FLOOR-.2, PLANT, .07)
            elif m.detail:
                wall.panel(mid, y, clear, 1.25, BROWN, .07)
        for i in range(n):
            s = (i+.5)*pitch
            for f in range(RISE):
                if f in storeys:
                    continue
                # Tenants light a few neighbouring rooms at a time.
                suite = ((k*31+j*17+f*13+(i//2)*7) * 37 + f*f*5) % 101
                if suite < 13 and (i+f+j) % 5:
                    wall.panel(s, z+f*FLOOR+1.35, pitch-.62, 1.85,
                               warm("57524a" if suite % 3 else "5a6062"), .09)
        for i in range(n+1):
            if (j and i == 0) or (j == 3 and i == n):
                continue
            s = i*pitch
            if j < 3 and i == n:
                s -= .95
            elif j and i == 1:
                s = min(s, 1.6)
            fin(m, wall, s, z-.35, .36, .48, top-z+1.05, RIB)
    # Pale full-height return beside the inward notch.
    wall = m.wall(*outer[-2:])
    fin(m, wall, wall.length-.65, z, 1.3, .62, top-z+.45, STRIP)


def crown(m):
    low = FIRST+RISE*FLOOR
    m.prism(CORE, low, CROWN-.75, CLAD, ROOF)
    for j, wall in enumerate(m.walls(CORE)):
        length = wall.length
        side, k = j % 4, j//4
        base = FIRST+(STARTS[k]+RISE)*FLOOR
        rows = (base+.3, base+5.6, base+10.9, CROWN-1.05)
        for z in rows if m.detail else rows[1:]:
            if z < CROWN:
                wall.panel(length/2, z, length, .3, RAIL, .13)
        # Plant louvres and maintenance hatches sit behind the light rods.
        wall.panel(length*.5, CROWN-5.5, length*.68, 3, LOUVRE, .07)
        if side in (0, 1):
            wall.panel(length*(.34 if side else .62), base+6.7, 1.9, 2.8, LOUVRE, .07)
        n = round(length/(.8 if m.detail else 1.6))
        for i in range(n):
            s = (i+.5)*length/n
            if m.detail:
                fin(m, wall, s, base+.3, .2, .3, CROWN-base-.3, FIN)
                wall.panel(s, base+.5, .16, CROWN-base-.7, ROD, .32)
            else:
                wall.panel(s, base+.5, .3, CROWN-base-.7, ROD, .3)


def rooftop(m):
    deck = CROWN-.75
    for k in range(3):
        a = radians(120*k-90)
        x, y = 7*cos(a), 7*sin(a)
        n = 20 if m.detail else 10
        # One cooling fan in each lobe, set in a dark circular well.
        m.column(x, y, deck, 2.75, .75, STEEL, n, cap=LOUVRE)
        for i in range(6 if m.detail else 3):
            t = pi*i/(6 if m.detail else 3)
            dx, dy = 2.45*cos(t), 2.45*sin(t)
            m.wire((x-dx, y-dy, deck+.95), (x+dx, y+dy, deck+.95), .13, STEEL)
        m.column(x, y, deck+.75, .55, .4, STEEL, 8)
        # Service frame outside the fan, with a red obstruction lamp.
        rail = lobe(spread(CORE, .9), k)
        for p, q in zip(rail, rail[1:]):
            m.beam((*p, CROWN+.55), (*q, CROWN+.55), .11, STEEL, 4 if m.detail else 3)
        for i, p in enumerate(rail[1:4]):
            m.beam((*p, deck), (*p, CROWN+.55), .1, STEEL, 4 if m.detail else 3)
            if i == 1:
                m.beam((*p, CROWN+.5), (*p, 182.7), .08, STEEL, 4)
                m.box(*p, 182.65, .42, .42, .35, lit("e5473d"))
        if m.detail:
            for t in (-.55, .55):
                u, v = 10.4*cos(a+t), 10.4*sin(a+t)
                m.beam((3*cos(a+t), 3*sin(a+t), deck+.55), (u, v, deck+.95), .13, STEEL, 4)
    m.box(0, 0, deck, 4.6, 3.4, 1.35, CLAD, .5, top=ROOF)
    if m.detail:
        for x, y, w, d, h in ((-2.9, 1.7, 1.7, 1.2, 1), (2.9, 1.9, 1.3, 1.8, .9), (.4, -2.6, 1.8, .9, 1.1)):
            m.box(x, y, deck, w, d, h, STEEL, .5)

    # Cleaning rigs stand on the south and north-east leaf roofs.
    for k, angle in ((0, -72), (1, 52)):
        z = FIRST+(STARTS[k]+RISE)*FLOOR
        a = radians(angle)
        x, y = 15.6*cos(a), 15.6*sin(a)
        m.box(x, y, z, 2.5, 1.9, 1.5, RAIL, a)
        for t in (-.7, .7):
            p = (x-t*sin(a), y+t*cos(a), z+1.4)
            m.beam(p, (p[0]+1.5*cos(a), p[1]+1.5*sin(a), z+3.7), .13, STEEL, 4)


def base(m):
    m.prism(spread(LEAF, 1.05), -.4, .08, pavers("b8ada0"))
    lobby = spread(CORE, 1.18)
    m.prism(lobby, .08, 7, glass("4b5a61"), STONE)
    m.prism(spread(CORE, 1.02), 7, FIRST+STARTS[2]*FLOOR-5, STONE, cap=False)
    m.prism(spread(CORE, 1.24), 7, 7.9, SOFFIT)
    for j, wall in enumerate(m.walls(lobby)):
        n = max(2, round(wall.length/2.4))
        for i in range(n+1):
            if i < n and (i*3+j) % 4 == 0:
                wall.panel((i+.5)*wall.length/n, .5, 1.5, 4.3, warm("a08a69"), .08)
            fin(m, wall, i*wall.length/n, .08, .4, .4, 6.92, STONE)
    for k in range(3):
        a = radians(120*k-90)
        m.light(15*cos(a), 15*sin(a), 4, 8, "ffd6a0")


def build(m):
    base(m)
    for k in range(3):
        leaf(m, k)
    crown(m)
    rooftop(m)
