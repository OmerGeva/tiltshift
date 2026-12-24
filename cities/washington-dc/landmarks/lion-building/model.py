"""The Lion Building: ribbon windows over a pillared base on 20th Street."""
from math import cos, hypot, sin, tau
from random import Random
from art import edges, glass, metal, rectangle, warm
from details import shrub

PLACE = dict(
    name='Lion Building',
    at=[-77.044535, 38.9066922],
    angle=0,
    group='landmark',
    order=99,
    detail=62,
    replace=[[0, 0, 4, 4]],
    view=[-3, 1, 13, 18.8, 47, 66],
)

STONE = "b88d7c"      # rose exposed-aggregate panels
COPING = "c9a594"
SOFFIT = "ddd6cb"
GRANITE = "2f3136"
FRAME = metal("3a3b3d")
STEEL = metal("66716f")
PANE = glass("4b565d")
SHOP = glass("3b464c")
ROOM = warm("5d625f")
GRAVEL = "dccaa6"
PAVER = "a89a86"
SEDUM = "7c805e"
MOSS = "6d7850"

# Survey outline, without the canopy and the low rear enclosure.
WEST, SOUTH = -17.2, -22.79
PLAN = [(WEST, SOUTH), (20.5, SOUTH), (20.5, 10.16), (10.73, 10.16),
        (10.73, 19.28), (5.17, 19.28), (5.17, 27.22), (WEST, 27.37)]
CANOPY = [(-14.8, -1.03), (-17.2, -1.03), (-18.1, -4.82), (-20.09, -13.37), (-14.8, -13.32)]
S, E, N, E2, PARTY, PARTY2, NORTH, W = range(8)

BASE = 7.1            # soffit of the third floor
RISE = 3.43
ROOF = 27.7
PARAPET = 28.5
SILL, HEAD = .95, 2.75
LOBBY = -14.8         # recessed ground-floor wall behind the pillars
REVEAL = .16


def inset(ring, d):
    """Parallel offset towards the inside, mitred at every corner."""
    out = []
    n = len(ring)
    for i, (x, y) in enumerate(ring):
        (ax, ay), (bx, by) = ring[i-1], ring[(i+1) % n]
        u, v = (x-ax, y-ay), (bx-x, by-y)
        lu, lv = hypot(*u), hypot(*v)
        p, q = (-u[1]/lu, u[0]/lu), (-v[1]/lv, v[0]/lv)
        k = d/(1+p[0]*q[0]+p[1]*q[1])
        out.append((x+(p[0]+q[0])*k, y+(p[1]+q[1])*k))
    return out


def occupied(side, floor, k):
    """A fixed scatter of rooms, the same at both levels of detail."""
    return (side*41+floor*67+k*29+(k*k*(floor+3)) % 23) % 13 < 2


def ledge(m, outer, inner, z, tint, sides, up):
    a, b = list(edges(outer)), list(edges(inner))
    for i in sides:
        (p, q), (r, s) = a[i], b[i]
        ring = [(*p, z), (*q, z), (*s, z), (*r, z)]
        m.quad(*(ring if up else ring[::-1]), tint)


def ribbons(m, ring, sides, blank, base, floors, first, top):
    """Continuous glazing set back between flush stone spandrels."""
    inner = inset(ring, REVEAL)
    walls, panes = m.walls(ring), m.walls(inner)
    for i in blank:
        walls[i].panel(walls[i].length/2, base, walls[i].length, top-base, STONE, 0)
    for j in range(floors+1):
        lo = base if j == 0 else base+(j-1)*RISE+HEAD
        hi = top if j == floors else base+j*RISE+SILL
        for i in sides:
            walls[i].panel(walls[i].length/2, lo, walls[i].length, hi-lo, STONE, 0)
        if m.detail:
            if j < floors:
                ledge(m, ring, inner, hi, COPING, sides, True)
            if j:
                ledge(m, ring, inner, lo, STONE, sides, False)
    for j in range(floors):
        z = base+j*RISE+SILL
        h = HEAD-SILL
        for i in sides:
            w = panes[i]
            w.panel(w.length/2, z, w.length, h, PANE, 0)
            n = max(2, round(w.length/1.56))
            step = w.length/n
            for k in range(n):
                if occupied(i, first+j, k):
                    w.panel((k+.5)*step, z+.07, step-.12, h-.14, ROOM, .025)
            if m.detail:
                for k in range(1, n):
                    w.panel(k*step, z, .075, h, FRAME, .05)


def frontage(m):
    """Eight pillared bays, the entrance and the garage on 20th Street."""
    front = m.wall((LOBBY, 27.35), (LOBBY, SOUTH))
    bay = 50.16/8
    m.box((WEST+LOBBY)/2, 2.29, -3, LOBBY-WEST, 50.1, 3.08, "b9aa98", bottom=False)
    front.panel(front.length/2, -1, front.length, BASE+1, SHOP, 0)
    # A black granite band divides the storefronts from the second floor.
    front.panel(front.length/2, 3.45, front.length, .62, GRANITE, .06)
    for k in range(8):
        c = (k+.5)*bay
        if k in (0, 3):                      # solid granite infill
            front.panel(c, .08, bay, 3.37, GRANITE, .06)
        elif k == 5:                         # entrance under the canopy
            for side in (-1, 1):
                front.panel(c+side*1.62, .16, 1.28, 2.75, warm("6b5f50"), .05)
            front.panel(c, .16, 1.62, 2.6, warm("7a6850"), .05)
        elif k == 6:
            front.panel(c, .08, bay, 3.37, GRANITE, .06)
        elif k == 7:                         # roll-down garage door
            front.panel(c, .08, bay-1.1, 3.37, "8b8e8f", .06)
            if m.detail:
                for j in range(1, 8):
                    front.panel(c, .08+j*.42, bay-1.1, .06, "6c7072", .085)
        elif k in (1, 4):
            front.panel(c-1.5, .5, 1.36, 2.5, ROOM, .05)
        if k in (2, 7):
            front.panel(c+.78, 4.35, 1.4, 2.1, ROOM, .05)
        if m.detail:
            for j in range(4):
                front.panel(c+(j-1.5)*bay/4, 4.07, .08, BASE-4.07, FRAME, .08)
                if k in (1, 2, 4, 5):
                    front.panel(c+(j-1.5)*bay/4, .08, .08, 3.37, FRAME, .08)
    m.quad((WEST, SOUTH, BASE), (WEST, 27.37, BASE), (LOBBY, 27.37, BASE), (LOBBY, SOUTH, BASE), SOFFIT)
    for k in range(9):
        y = min(27.37-.55, max(SOUTH+.55, 27.37-k*bay))
        m.box(WEST+.56, y, -3, 1.08, 1.08, BASE+3, STONE, top=False, bottom=False)
    # Canopy on its surveyed oblique line. The address blades are left blank.
    m.prism(CANOPY, 3.75, 4.5, STEEL, metal("4d5655"))
    m.cap(CANOPY[::-1], 3.74, SOFFIT)
    blades = ((-2.75, .1, 7.3), (-9.1, 3.0, 8.2))
    for y, lo, hi in blades:
        a, b = rectangle(WEST-.2, y, .2, .95), rectangle(WEST-.5, y, .2, 1.5)
        m.prism(a, lo, hi, metal("8b9190"), roof=b, bottom=True)
    m.box(WEST-.55, -16.6, 4.1, .95, .22, 3.6, GRANITE)
    if m.detail:
        m.box(WEST-.75, -7.1, -1, 1.25, 4.7, 1.72, GRANITE, top="54483b")
        for j in range(5):
            shrub(m, WEST-.75, -8.9+j*.9, .7, .43, "71893f", 7)
        for y in (-11.4, -7.1, -3.4):
            m.column(-16.2, y, 3.66, .13, .07, warm("fff0cf"), 6)
        front.box(5.5*bay, 2.86, 5.0, .3, .16, FRAME, .16)
    m.light(-16.3, -7.1, 3.3, 7, "ffd19a")
    m.light(-16.2, -19.6, 5.8, 5, "ffd9ac")


def service(m):
    """Rear ground floor, doors and the low enclosure in the survey outline."""
    m.box(22.25, 8.79, -3, 3.5, 2.74, 5.9, "8d8178", top="6d6a66", bottom=False)
    rear = m.wall((20.5, SOUTH), (20.5, 10.16))
    for s in (5.2, 11.4, 24.6):
        rear.panel(s, .1, 3.1, 2.75, "777a7b", .05)
    if m.detail:
        rear.panel(17.8, .1, 1.1, 2.3, GRANITE, .05)


def opening(m, x, y, w, d, floor, top, tint):
    """Inside faces and floor of a well cut into a roof."""
    ring = rectangle(x, y, w, d)
    m.sides(ring[::-1], floor, ring[::-1], top, tint)
    m.cap(ring, floor, "4a4a4b")
    return ring[::-1]


def planted(m, field, z, count, seed):
    """Sedum with many small, low-contrast drifts kept inside the bed."""
    m.cap(field, z, SEDUM)
    if not m.detail:
        return
    rand = Random(seed)
    xs, ys = zip(*field)
    placed = []
    for _ in range(count*30):
        x, y = rand.uniform(min(xs), max(xs)), rand.uniform(min(ys), max(ys))
        a = rand.uniform(.45, 1.35)
        if len(placed) == count:
            break
        if any(hypot(x-u, y-v) < a+c+.1 for u, v, c in placed):
            continue
        if not all(inside(field, x+a*i, y+a*j) for i in (-1, 0, 1) for j in (-1, 0, 1)):
            continue
        placed.append((x, y, a))
        t = rand.uniform(0, 6.28)
        m.cap([(x+a*k*cos(t+i*tau/7), y+a*k*sin(t+i*tau/7))
               for i, k in enumerate((1, .7, .95, .62, .9, .74, .85))], z+.05, MOSS)


def inside(ring, x, y):
    hit = False
    for (a, b), (c, d) in edges(ring):
        if (b > y) != (d > y) and x < (c-a)*(y-b)/(d-b)+a:
            hit = not hit
    return hit


def roof(m):
    inner = inset(PLAN, .38)
    m.cap(PLAN, PARAPET, COPING, [inner[::-1]])
    m.sides(inner[::-1], ROOF, inner[::-1], PARAPET, STONE)
    m.cap(inner, ROOF, GRAVEL)
    # Green roof across the southern quarter, flush behind the parapet.
    bed = rectangle(1.65, -16.4, 35.7, 11.6)
    m.sides(bed, ROOF, bed, ROOF+.22, PAVER)
    field = inset(bed, .8)
    m.cap(bed, ROOF+.22, PAVER, [field[::-1]])
    planted(m, field, ROOF+.22, 46, 20)
    if m.detail:
        for x, y in ((-14.6, -12.7), (17.8, -12.7), (-13.6, -18.9), (16.6, -18.9), (-8.6, -13.9),
                     (12, -13.9), (-3, -12.7), (3, -12.7), (-7.5, -20), (10.8, -20)):
            m.box(x, y, ROOF+.22, .65, .65, .12, "e4d8bf", bottom=False)
        for j in range(4):
            m.box(2.5+j*1.25, -11.2, ROOF+.22, .85, .6, .55, "c9cdcc", bottom=False)
        for i, w in enumerate(m.walls(inner)):
            if i in (PARTY, PARTY2):
                continue
            n = max(1, round(w.length/6.2))
            for k in range(n):
                w.box((k+.5)*w.length/n, ROOF, .22, .22, .95, FRAME, -.3)
        m.box(-12.9, 22.8, ROOF, 1.1, 1.3, .6, "77726b", bottom=False)

    # L-shaped penthouse with its own planted roof and a sunken cooling plant.
    house = [(-11, -9.9), (14, -9.9), (14, 3), (5.2, 3), (5.2, 15.1), (-11, 15.1)]
    top = 33.2
    lip = inset(house, .42)
    m.sides(house, ROOF, house, top, STONE)
    m.cap(house, top, COPING, [lip[::-1]])
    deck = top-.45
    m.sides(lip[::-1], deck, lip[::-1], top, STONE)
    well = opening(m, .2, 11.4, 8.4, 5.2, 30.4, deck, "8f7064")
    shaft = opening(m, -5.6, 10.9, 1.3, 3.9, 30.4, deck, "a2503f")
    slot = opening(m, -3.8, -6.6, 1.9, 4.5, 30.4, deck, "8f7064")
    field = [(-9.7, -8.5), (-6.1, -8.5), (-6.1, -3), (-1.6, -3), (-1.6, -8.5), (12.7, -8.5),
             (12.7, 1.7), (3.9, 1.7), (3.9, 7.3), (-7.5, 7.3), (-7.5, 13.6), (-9.7, 13.6)]
    m.cap(lip, deck, PAVER, [well, shaft, slot, field[::-1]])
    planted(m, field, deck, 30, 33)
    if m.detail:
        for a, b in edges([(-6.35, 8.85), (-4.85, 8.85), (-4.85, 12.95), (-6.35, 12.95)]):
            m.beam((*a, deck+.12), (*b, deck+.12), .12, "a2503f", 4)
    m.box(1, 11.4, 30.4, 5.9, 3.5, 2.5, metal("a9b2b5"), bottom=False)
    m.column(1, 11.4, 32.9, 1.55, .4, metal("8f999d"), 16 if m.detail else 8, cap="3c4346")
    if m.detail:
        for a in range(3):
            m.box(1, 11.4, 33.31, 2.7, .3, .06, "b9c1c4", a*1.047)
        m.column(1, 11.4, 33.36, .32, .12, "7c868a", 8)


def build(m):
    ribbons(m, PLAN, [S, E, N, E2, NORTH, W], [PARTY, PARTY2], BASE, 6, 2, PARAPET)
    # The new building on N Street closes the east end of the north wall.
    north = m.wall(PLAN[6], PLAN[7])
    north.panel(3.35, BASE, 6.7, PARAPET-BASE-.02, STONE, .03)
    # Two lower floors stop at the recessed frontage.
    low = [(LOBBY, SOUTH)] + PLAN[1:7] + [(LOBBY, 27.354)]
    ribbons(m, low, [S, E, N, E2], [PARTY, PARTY2, NORTH], BASE-RISE, 1, 1, BASE)
    for i, w in enumerate(m.walls(low)):
        if i != W:
            w.panel(w.length/2, -3, w.length, BASE-RISE+3, STONE, 0)
    frontage(m)
    service(m)
    roof(m)
