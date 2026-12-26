"""Harbour Plaza West, 100 Harbour Street. White balconies woven around a glass shaft."""
from math import hypot
from art import along, glass, metal, pavers, warm


# Local X follows Harbour Street. The outline is the tower alone, without the podium it shares.
RING = [(-13.51, -19.14), (9.19, -15.35), (14.14, -5.15), (14.14, 18.55), (-13.51, 13.93)]
CROWN = [(-10.61, -13.14), (7.95, -13.13), (11.25, -5.32), (11.24, 12.0), (-10.61, 11.97)]

PLACE = dict(name="Harbour Plaza West", at=[-79.3796614, 43.6418716], angle=25.84,
             group="attraction", view=[0, 0, 112, 16.95, 61, -14], detail=60,
             replace=[RING],
             lot=dict(ground=[(-14.7, -20.6), (9.95, -16.5), (15.3, -5.4), (15.3, 19.95), (-14.7, 14.95)],
                      surface="plaza"))

WHITE = "eeece6"
SLAB = "b9b9b5"
SHAFT = glass("435159")
LOBBY = glass("49616b")
FRAME = metal("59646a")
BLACK = metal("25292c")
SCREEN = glass("b4c3c7")
DECK = pavers("d6d1c5")
STEEL = metal("c3c7c7")

DEPTH = 1.7          # balcony projection
FIRST, STEP, FLOORS = 24.6, 3.0, 62
TERRACE = FIRST + STEP*FLOORS      # 210.6
TOP = 224.0
# Open bays on each face: (centre, drift) as fractions of its length.
WEAVE = [[(.33, .1), (.68, .09)], [], [(.31, .09), (.7, .1)],
         [(.3, .08), (.7, .09)], [(.24, .07), (.52, .08), (.8, .06)]]
DRIFT = [-1, -.4, .3, 1, .6, -.1, -.7, 0]


def inset(ring, d):
    out = []
    for i, b in enumerate(ring):
        a, c = ring[i-1], ring[(i+1) % len(ring)]
        u = [(b[0]-a[0]), (b[1]-a[1])]
        v = [(c[0]-b[0]), (c[1]-b[1])]
        u = [t/hypot(*u) for t in u]
        v = [t/hypot(*v) for t in v]
        k = d/(1+u[0]*v[0]+u[1]*v[1])
        out.append((b[0]-k*(u[1]+v[1]), b[1]+k*(u[0]+v[0])))
    return out


CORE = inset(RING, DEPTH)


def openings(face, floor, length):
    """Gaps hold for a floor or two, then step sideways."""
    gaps = []
    for k, (centre, drift) in enumerate(WEAVE[face]):
        step = (floor + k*3 + face)//2
        if (floor*5 + k*7 + face*3 + step) % 9 in (0, 2, 4, 7):
            continue
        s = length*(centre + drift*DRIFT[(step*(1 if k % 2 else 3) + face*2) % 8])
        half = .7 + .3*((floor + k + face) % 3)
        gaps.append((s-half, s+half))
    return gaps


def balconies(m, walls, floor):
    z = FIRST + STEP*floor
    taper = 1.3
    for j, wall in enumerate(walls):
        n = wall.length
        start, first = 0, True
        for left, right in openings(j, floor, n) + [(n, None)]:
            last = right is None
            inner_a = CORE[j] if first else wall.xy(start, -DEPTH)
            inner_b = CORE[(j+1) % 5] if last else wall.xy(left, -DEPTH)
            path = [(wall.xy(start), inner_a), (wall.xy(left), inner_b)]
            if m.detail:
                # Balcony ends fold back diagonally to the glass.
                if not first:
                    path = [(inner_a, inner_a), (wall.xy(start+taper), wall.xy(start+taper, -DEPTH)), path[1]]
                if not last:
                    path[-1:] = [(wall.xy(left-taper), wall.xy(left-taper, -DEPTH)), (inner_b, inner_b)]
            else:
                # One leaning face stands in for the rail and the floor behind it.
                (a, qa), (b, qb) = path
                m.quad((*a, z-.2), (*b, z-.2), (*along(b, qb, .3), z+1.25), (*along(a, qa, .3), z+1.25), WHITE)
                start, first = right, False
                continue
            for (a, qa), (b, qb) in zip(path, path[1:]):
                m.quad((*a, z-.2), (*b, z-.2), (*b, z+1.12), (*a, z+1.12), WHITE)
                if a == qa:
                    m.tri((*a, z), (*b, z), (*qb, z), SLAB)
                elif b == qb:
                    m.tri((*a, z), (*b, z), (*qa, z), SLAB)
                else:
                    m.quad((*a, z), (*b, z), (*qb, z), (*qa, z), SLAB)
            start, first = right, False


def rooms(m, walls):
    """Occupied rooms are the same at both levels of detail."""
    for j, wall in enumerate(walls):
        bays = max(3, round(wall.length/3.1))
        pitch = wall.length/bays
        for floor in range(FLOORS):
            for bay in range(bays):
                h = (floor*37 + bay*61 + j*89 + floor*bay*13 + (floor//3)*17) % 101
                if h < 8:
                    m.quad(*[wall.pt(pitch*(bay+.5)+s, FIRST+STEP*floor+t, .05)
                             for s, t in ((-1.05, .35), (1.05, .35), (1.05, 2.62), (-1.05, 2.62))],
                           warm(("a29078", "94877a", "ab9576")[h % 3]))


def frames(m, walls):
    """Window frames on the shaft and thin screens between neighbouring balconies."""
    for j, wall in enumerate(walls):
        bays = max(3, round(wall.length/3.1))
        pitch = wall.length/bays
        for i in range(1, bays):
            wall.panel(pitch*i, FIRST-.2, .16, STEP*FLOORS, FRAME, .09)
        for floor in range(FLOORS):
            z = FIRST + STEP*floor
            wall.panel(wall.length/2, z+2.62, wall.length, .18, FRAME, .07)
            # Only the long runs beside each corner, which are never open.
            for s in (pitch, wall.length-pitch):
                if (floor + j) % 2 and wall.length > 15:
                    a, b = wall.xy(s, .1), wall.xy(s, DEPTH-.25)
                    for c, d in ((a, b), (b, a)):
                        m.quad((*c, z), (*d, z), (*d, z+2), (*c, z+2), SCREEN)


def base(m):
    foot = inset(RING, .55)
    m.prism(foot, 0, 18.9, LOBBY, cap=False)
    for z, h in ((0, .45), (5.7, .7), (10.2, .5), (14.6, .5)):
        m.prism(inset(RING, .3), z, z+h, FRAME, cap=FRAME)
    # Pale folded fascia at the podium roof, with the amenity floor set back above.
    m.prism(inset(RING, .35), 18.4, 20.1, WHITE, cap=SLAB, roof=RING)
    m.prism(inset(RING, 1.9), 20.1, 23.5, LOBBY, cap=False)
    m.prism(inset(RING, 1.2), 23.0, FIRST-.2, WHITE, cap=SLAB, roof=RING)
    walls = m.walls(foot)
    for j, wall in enumerate(walls):
        bays = round(wall.length/3.7)
        for i in range(bays):
            s = wall.length*(i+.5)/bays
            if (i*5 + j*3) % 4 == 0:
                wall.panel(s, .7, 2.5, 3.9, warm("b39b78"), .06)
            if m.detail:
                wall.box(wall.length*i/bays + .1, .45, .16, .2, 18, FRAME, .06)
    front = walls[0]
    front.box(front.length*.55, 4.35, 6.2, .5, .3, WHITE, .28)
    if m.detail:
        for s in (-1.1, 1.1):
            front.panel(front.length*.55+s, .45, 1.9, 2.7, BLACK, .12)
    m.light(*front.xy(front.length*.55, .5), 3.6, 7, "ffd09a")


def crown(m):
    # Pale screened penthouse, then the black mechanical storey inside it.
    m.prism(inset(RING, .12), TERRACE-.2, TERRACE+1.1, WHITE, cap=SLAB)
    screen = inset(RING, .55)
    m.prism(screen, TERRACE+1.1, 217.4, SCREEN, cap=False)
    m.cap(screen, 216.4, DECK)
    m.prism(screen[::-1], 216.4, 217.4, SCREEN, cap=False)
    m.prism(CROWN, 216.4, TOP, BLACK, cap=False)
    lip = inset(CROWN, .45)
    m.cap(CROWN, TOP, BLACK, [lip[::-1]])
    m.prism(lip[::-1], 222.9, TOP, BLACK, cap=False)
    m.cap(lip, 222.9, DECK)
    # Cooling well along the north side, twin fans and a parked roof crane.
    m.box(-1.9, 8.55, 222.9, 15.6, 5.1, .12, BLACK, bottom=False)
    m.box(-1.9, 5.95, 222.9, 15.8, .25, .9, BLACK, bottom=False)
    for x in (-7.1, 3.3):
        m.box(x, 8.6, 223.02, 4.3, 3.7, .55, STEEL, bottom=False)
        m.column(x, 8.6, 223.57, 1.45, .28, STEEL, 16 if m.detail else 8, cap=BLACK)
        if m.detail:
            for a in (0, 1.047, 2.094):
                m.box(x, 8.6, 223.87, 2.5, .32, .05, STEEL, a, bottom=False)
            m.column(x, 8.6, 223.85, .3, .14, STEEL, 8)
    m.box(-.8, .6, 222.9, 2.1, 2.1, 1.3, STEEL, bottom=False)
    m.box(-.8, -2.6, 224.2, .85, 10.6, .7, STEEL)
    m.box(-.8, -7.6, 223.9, 2.6, .8, .75, STEEL)
    if m.detail:
        for x in (-1.75, .15):
            m.box(x, -3.2, 222.9, .16, 9.5, .16, FRAME, bottom=False)
        for i in range(7):
            m.box(5.6 + .35*(i % 2), 4.2-1.7*i, 222.9, .3, .3, .6, BLACK, bottom=False)
        for wall in m.walls(screen):
            bays = round(wall.length/2.4)
            for i in range(1, bays):
                wall.panel(wall.length*i/bays, TERRACE+1.1, .09, 5.7, STEEL, .03)


def build(m):
    base(m)
    m.prism(CORE, FIRST-.2, TERRACE-.2, SHAFT, cap=False)
    outer = m.walls(RING)
    for floor in range(FLOORS):
        balconies(m, outer, floor)
    rooms(m, m.walls(CORE))
    if m.detail:
        frames(m, m.walls(CORE))
    crown(m)
