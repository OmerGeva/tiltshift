"""500 Brickell West, 55 SE 6th Street, Miami. South is the street front.

Only the west tower is here. The base and the open roof ring are shared with
the east tower, so both stop on the centerline of the ring.
"""
from math import cos, pi, sin

from art import (glass, metal, pavers, rectangle, warm,
                 washed, water)

WEST, SPLIT = -29.0, 36.5                 # base, from the lane to the centerline
SOUTH, NORTH = -18.1, 18.2
PLACE = dict(name="500 Brickell West", at=[-80.191363366, 25.76845957], angle=-13.4,
             group="attraction", view=[4, 0, 64, 18.05, 60, 24], detail=70,
             replace=[[WEST, SOUTH, 36.4, NORTH]],
             lot=dict(ground=[WEST-.3, SOUTH-1, SPLIT, NORTH+1], surface="plaza"))

WHITE, TRIM, SHADE = "eeeee8", "fafaf5", "c9cdcb"
WALL = "8f9d9d"
GLASS, TEAL, DARK = glass("3d5a5e"), glass("5f9695"), glass("26343a")
RAIL = glass("8db4b2")
ROOF, DECK, PLANT, UNIT = "bfc2be", pavers("cbbfae"), "d5d6d2", metal("9aa09f")

X0, X1, Y = -22.45, 22.45, 13.75          # tower walls
BALCONY = 15.1
TERRACE, SLAB0, STOREY, FLOORS = 33.35, 37.25, 2.867, 31
EAVE, ROOFTOP, CREST = 126.65, 126.8, 130.3
RING, POOL = 10.65, 9.15
BAYS = {-1: (-20.55, -12.0, -3.4, 5.1, 13.5, 22.3),
        1: (-20.55, -11.0, 1.6, 14.0, 22.3)}


def slab(i):
    return SLAB0+i*STOREY


def occupied(floor, room, side):
    # Mixed bits, so no whole level or column ever lights up together.
    n = (floor*73856093) ^ (room*19349663) ^ ((side+2)*83492791)
    n = (n ^ (n >> 13))*1274126177 & 0xffffffff
    return (n ^ (n >> 16)) % 100 < 17


def balconies(m, side):
    """White slabs, glass rails and party walls in front of a dark glazed wall."""
    fins = BAYS[side]
    a, b = fins[0], fins[-1]
    wall = m.wall((X0, -Y), (X1, -Y)) if side < 0 else m.wall((X1, Y), (X0, Y))
    at = (lambda x: x-X0) if side < 0 else (lambda x: X1-x)
    mid, span, reach = at((a+b)/2), b-a, BALCONY-Y

    wall.panel(mid, TERRACE, span, EAVE-TERRACE, GLASS, .02)
    for i in range(FLOORS):
        z, strong = slab(i), i % 5 == 0
        h = .5 if strong else .26
        out = reach+(.1 if strong else 0)
        # No hidden ends or back. The party walls close each bay.
        p, q = mid-span/2, mid+span/2
        m.quad(wall.pt(p, z-h, out), wall.pt(q, z-h, out), wall.pt(q, z, out), wall.pt(p, z, out), TRIM)
        m.quad(wall.pt(p, z, out), wall.pt(q, z, out), wall.pt(q, z, 0), wall.pt(p, z, 0), SHADE)
        if m.detail:
            m.quad(wall.pt(p, z-h, 0), wall.pt(q, z-h, 0), wall.pt(q, z-h, out), wall.pt(p, z-h, out), WHITE)
        wall.panel(mid, z+.1, span, .98, RAIL, reach-.04)
        room = 0
        for left, right in zip(fins, fins[1:]):
            rooms = 3 if right-left > 11 else 2
            width = (right-left)/rooms
            for k in range(rooms):
                s = at(left+width*(k+.5))
                if occupied(i, room, side):
                    wall.panel(s, z+.05, width*.52, 2.3, warm("8c8068"), .07)
                if m.detail:
                    wall.panel(s+width*.4, z, width*.17, 2.6, WALL, .06)
                room += 1
    for x in fins:
        wall.box(at(x), TERRACE, .32, reach+.12, EAVE-TERRACE, TRIM, (reach+.12)/2)
    wall.box(mid, EAVE-.45, span+.32, reach+.12, .45, TRIM, (reach+.12)/2)

    # The glazed northwest and southwest corners turn onto the west front.
    s, w = at((X0+a)/2), a-X0
    wall.panel(s, TERRACE, w, EAVE-TERRACE, TEAL, .03)
    if m.detail:
        for i in range(FLOORS):
            wall.panel(s, slab(i)-.22, w, .3, TRIM, .08)
        wall.panel(s, TERRACE, .1, EAVE-TERRACE, TRIM, .1)


def west_front(m):
    wall = m.wall((X0, Y), (X0, -Y))
    at = lambda y: Y-y
    for y in (-12.82, 12.82):
        wall.panel(at(y), TERRACE, 1.86, EAVE-TERRACE, TEAL, .03)
        if m.detail:
            for i in range(FLOORS):
                wall.panel(at(y), slab(i)-.22, 1.86, .3, TRIM, .08)
    # One central stack of balconies, from the lidar profile.
    low, high, out = -4.35, 4.6, 1.75
    mid, w = at((low+high)/2), high-low
    wall.panel(mid, TERRACE, w, EAVE-TERRACE, GLASS, .03)
    for i in range(FLOORS):
        z = slab(i)
        wall.box(mid, z-.26, w, out, .26, TRIM, out/2, SHADE)
        wall.panel(mid, z+.08, w, 1.0, RAIL, out-.05)
        for k in (0, 1):
            s = mid+(k-.5)*w/2
            if occupied(i, k+11, 0):
                wall.panel(s, z+.05, 2.2, 2.3, warm("8c8068"), .08)
        for k, y in enumerate((-6.25, 6.1)):
            on = occupied(i, k+17, 0)
            wall.panel(at(y), z+.72, 1.35, 1.5, warm("8c8068") if on else DARK, .05)
    for y in (low, high):
        wall.box(at(y), TERRACE, .3, out+.05, EAVE-TERRACE, TRIM, (out+.05)/2)
    wall.box(mid, EAVE-.4, w+.3, out+.05, .4, TRIM, (out+.05)/2)


def court_front(m):
    """The plain east wall faces its twin across the pool terrace."""
    wall = m.wall((X1, -Y), (X1, Y))
    for i in range(FLOORS):
        for k, (y, w) in enumerate(((-10.7, 1.3), (-5.6, 1.1), (-1.7, .9), (1.7, .9), (5.6, 1.1), (10.7, 1.3))):
            on = occupied(i, k+23, 1) and i < FLOORS-2
            if i > FLOORS-3 and 0 < k < 5:
                continue
            wall.panel(y+Y, slab(i)+.75, w, 1.4, warm("8c8068") if on else DARK, .05)
    wall.panel(Y-.6, 121.7, 8.4, 2.1, UNIT, .06)


def tower(m):
    m.prism(rectangle(0, 0, X1-X0, 2*Y), TERRACE, CREST, WHITE, cap=False)
    balconies(m, -1)
    balconies(m, 1)
    west_front(m)
    court_front(m)

    # Parapet, sunken roof and rooftop plant.
    t = .5
    outer, inner = rectangle(0, 0, X1-X0, 2*Y), rectangle(0, 0, X1-X0-2*t, 2*(Y-t))
    m.cap(outer, CREST, TRIM, [inner])
    m.sides(inner[::-1], ROOFTOP, inner[::-1], CREST, WHITE)
    m.cap(inner, ROOFTOP, ROOF)

    def plant(x0, y0, x1, y1, top, tint=PLANT):
        m.box((x0+x1)/2, (y0+y1)/2, ROOFTOP, x1-x0, y1-y0, top-ROOFTOP, tint, bottom=False)
    plant(-9, -1.6, 12, 5.4, 129.7)
    plant(-3.2, -2.2, 5.5, 5.5, 133.3, WHITE)
    plant(-9, -4.9, 6.5, -3.1, 128.9)
    plant(-14.7, -10.5, -4.7, -6.2, 129.35, UNIT)
    plant(.2, -10.5, 9.6, -6.2, 129.35, UNIT)
    plant(17.2, -3.2, 20.9, 4.7, 130.9)
    if m.detail:
        for x in (-13, -9.7, -6.4, 2.0, 4.9, 7.8):
            m.column(x, -8.35, 129.35, 1.15, .28, "6d7473", 10)
        for x in (-6.8, -.4, 1.9, 8.6):
            plant(x-.7, 8.2, x+.7, 9.4, 128.2, UNIT)
        for x in (-7.2, 8.4):
            m.box(x, 1.9, 129.7, 2.2, 3.4, .35, UNIT, bottom=False)


def ring(m):
    """Half of the open roof ring, cut cleanly on the centerline."""
    n = 24 if m.detail else 14
    arc = [(SPLIT-RING*sin(pi*i/n), RING*cos(pi*i/n)) for i in range(n+1)]
    base = 126.2
    outline = [(X1, -Y), (SPLIT, -Y)]+arc[::-1]+[(SPLIT, Y), (X1, Y)]
    m.cap(outline, CREST, TRIM)
    m.cap(outline, base, WHITE)
    m.quad((X1, -Y, base), (SPLIT, -Y, base), (SPLIT, -Y, CREST), (X1, -Y, CREST), WHITE)
    m.quad((SPLIT, Y, base), (X1, Y, base), (X1, Y, CREST), (SPLIT, Y, CREST), WHITE)
    for s in (-1, 1):
        lo, hi = sorted((s*RING, s*Y))
        m.quad((SPLIT, lo, base), (SPLIT, hi, base), (SPLIT, hi, CREST), (SPLIT, lo, CREST), WHITE)
    for a, b in zip(arc, arc[1:]):
        m.quad((*a, base), (*b, base), (*b, CREST), (*a, CREST), washed("f2ecdc"))


def blend(stops, t):
    t *= len(stops)-1
    i = min(int(t), len(stops)-2)
    a, b = stops[i], stops[i+1]
    return "".join(f"{round(int(a[k:k+2], 16)*(1-t+i)+int(b[k:k+2], 16)*(t-i)):02x}" for k in (0, 2, 4))


def screens(m, wall, at, stops):
    """Round garage vents on the measured 2.75 by 2.86 m grid. Plain color fields."""
    n = 10 if m.detail else 6
    for c in range(20):
        tint = blend(stops, (c//2)/9)
        s = at(-18.05+2.75*c)
        for r in range(9):
            z = 32.5-2.86*r
            if m.detail:                  # shadowed upper lip of each opening
                lip = [wall.pt(s+1.06*cos(2*pi*j/n), z+.13+1.06*sin(2*pi*j/n), .03) for j in range(n)]
                for j in range(1, n-1):
                    m.tri(lip[0], lip[j], lip[j+1], "59595c")
            disc = [wall.pt(s+1.0*cos(2*pi*j/n), z+1.0*sin(2*pi*j/n), .06) for j in range(n)]
            for j in range(1, n-1):
                m.tri(disc[0], disc[j], disc[j+1], tint)


def base(m):
    foot = [(WEST, SOUTH), (SPLIT, SOUTH), (SPLIT, NORTH), (WEST, NORTH)]
    inset = [(WEST+.8, SOUTH+.8), (SPLIT, SOUTH+.8), (SPLIT, NORTH-.8), (WEST+.8, NORTH-.8)]
    m.prism(inset, 0, 5, DARK, cap=False)
    m.prism(foot, 5, 33.9, WHITE, cap=False, bottom=True)
    t = .45
    lip = [(WEST+t, SOUTH+t), (SPLIT, SOUTH+t), (SPLIT, NORTH-t), (WEST+t, NORTH-t)]
    for i in (3, 0, 2):                   # the split side stays open
        j = (i+1) % 4
        m.quad((*foot[i], 33.9), (*foot[j], 33.9), (*lip[j], 33.9), (*lip[i], 33.9), TRIM)
        m.quad((*lip[j], TERRACE), (*lip[i], TERRACE), (*lip[i], 33.9), (*lip[j], 33.9), WHITE)
    # The round pool below the ring shares its center, so half of it is here.
    n = 20 if m.detail else 10
    arc = [(SPLIT-POOL*sin(pi*i/n), POOL*cos(pi*i/n)) for i in range(n+1)]
    m.cap([lip[0], lip[1]]+arc[::-1]+[lip[2], lip[3]], TERRACE, DECK)
    m.cap(arc, TERRACE, water("3f8da0"))
    if m.detail:
        rim = [(SPLIT-(POOL+.5)*sin(pi*i/n), (POOL+.5)*cos(pi*i/n)) for i in range(n+1)]
        for i in range(n):
            m.quad((*arc[i], 33.5), (*rim[i], 33.5), (*rim[i+1], 33.5), (*arc[i+1], 33.5), TRIM)
    for y in (-15.6, 15.6):
        m.box(27.5, y, TERRACE, 1.8, 1.8, .8, TRIM, bottom=False)
        m.tree(27.5, y, TERRACE+.8, 5.5, "Sabal palmetto")

    south, north = m.wall(foot[0], foot[1]), m.wall(foot[2], foot[3])
    screens(m, south, lambda x: x-WEST, ("cda64b", "c08d48", "8d4d74", "a23b60", "bd3c42"))
    screens(m, north, lambda x: SPLIT-x, ("8c7738", "85603a", "7c4138", "8b323b"))
    west = m.wall(foot[3], foot[0])
    for s, w in ((4.2, 2.6), (11.6, 3.4), (21.4, 2.2), (29.2, 3.8)):
        west.panel(s, 7.2, w, 26, "c3cad0", .05)

    # Street rooms behind plain piers. No sign lettering.
    for side, (a, b) in enumerate(((foot[0], foot[1]), (foot[2], foot[3]))):
        wall = m.wall(a, b)
        bays = 12
        pitch = wall.length/bays
        for i in range(bays):
            s = pitch*(i+.5)
            if (i*5+side*3) % 7 in (0, 3):
                wall.panel(s, .5, pitch-1.1, 3.4, warm("a59273"), -.72)
            if m.detail:
                wall.panel(s, 3.98, pitch-.6, .16, TRIM, -.66)
                wall.panel(s, 0, .12, 4.9, TRIM, -.66)
        for i in range(bays+1):
            s = min(max(pitch*i, .35), wall.length-.35)
            wall.box(s, 0, .7, .8, 5, WHITE, -.4, False)
    wall = west
    for s in (.35, 9.2, 18.15, 27.1, 35.95):
        wall.box(s, 0, .7, .8, 5, WHITE, -.4, False)
    for s in (13.7, 22.6):
        wall.panel(s, 0, 7.4, 4.4, metal("737b7d"), -.7)

    if m.detail:
        for x in (-20, -4, 12, 28):
            m.light(x, SOUTH-1, 3.4, 6, "ffcf94")
            m.light(x, NORTH+1, 3.4, 6, "ffcf94")
    m.light(SPLIT-5, 0, 127.5, 11, "ffe2b4")


def build(m):
    base(m)
    tower(m)
    ring(m)
