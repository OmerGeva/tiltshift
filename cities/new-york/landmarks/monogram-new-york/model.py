"""Monogram New York. Navy terracotta piers, gilt fins and a hollow stepped crown."""
from art import glass, metal, window, warm, ceramic, ashlar

PLACE = dict(name="Monogram New York", at=[-73.9729391, 40.754553],
             angle=-29.05, group="building", view=[0, 0, 92, 17.75, 48, -24],
             detail=115, replace=[[0, 0, 12, 12]])

# Local X follows East 47th Street, local Y runs north into the block.
BASE = [(-14.6, -14.43), (8.91, -14.43), (8.91, -11.22), (13.86, -11.22),
        (13.86, 4.24), (17.19, 4.24), (17.19, 13.18), (-14.6, 13.18)]
SHAFT = [(-13.4, -11.22), (13.86, -11.22), (13.86, 4.24), (17.19, 4.24),
         (17.19, 13.18), (-13.4, 13.18)]
NECK = [(-12.2, -8.4), (13.86, -8.4), (13.86, 13.18), (-12.2, 13.18)]
CROWN = [(-10.55, -5), (12.6, -5), (12.6, 13.18), (-10.55, 13.18)]
FRONT = [(-10.55, -10.1), (4.45, -10.1), (4.45, -5), (-10.55, -5)]
SIDE = [(12.6, 1.2), (13.82, 1.2), (13.82, 7), (12.6, 7)]

GROUND, PITCH, ROOF = 5.2, 3.5, 124.2
BRONZE, RIB = metal("6a615a"), metal("857a70")
NAVY, BAND = ceramic("30476f"), ceramic("345384")
GOLD = metal("d6b663")
PANE = glass("53626f")
LIT = (window("6d6252"), window("776750"), window("625d55"))
DECK = "a5a29b"


def level(n):
    """Top of storey n."""
    return GROUND + (n-1)*PITCH


def pier(m, wall, s, z, top, gilt=0, w=.82):
    """Projecting pier, optionally with a gilt fin over its upper part."""
    x, y = wall.xy(s, .2)
    m.box(x, y, z, w, .62, top-z, NAVY, wall.angle, bottom=False)
    if gilt:
        wall.panel(s, top-gilt, .34, gilt-.35, GOLD, .56)
        if m.detail:
            for side in (-1, 1):
                wall.panel(s+side*.31, z, .07, top-z-.2, metal("4a689b"), .54)


def bays(wall, first=.35, last=.35, count=None):
    n = count or max(1, round((wall.length-first-last)/3.75))
    return [first+(wall.length-first-last)*i/n for i in range(n+1)]


def windows(m, wall, stops, lo, hi, face, hidden=0):
    """Storeys lo..hi. The same rooms are occupied at both detail levels."""
    for floor in range(lo, hi+1):
        z = level(floor-1)
        if z < hidden:
            continue
        for bay, (a, b) in enumerate(zip(stops, stops[1:])):
            s, w = (a+b)/2, b-a-.98
            if w < .8:
                continue
            seed = (floor*73+bay*41+face*97+floor*bay*13) & 1023
            on = (seed ^ seed >> 3) % 17 < 3
            louver = floor == 2
            paint = glass("292b2d") if louver else LIT[seed % 3] if on else PANE
            wall.panel(s, z+.52, w, 2.52, paint, .1)
            if not m.detail:
                continue
            if louver:
                for j in range(4):
                    wall.panel(s, z+.82+j*.55, w, .1, RIB, .14)
                continue
            wall.panel(s+w*.12, z+.52, .1, 2.52, RIB, .14)
            wall.panel(s, z+1.08, w, .08, RIB, .14)
            if floor in (4, 5):
                wall.panel(s, z-.62, w+.16, 1.05, BAND, .2)
                for j in range(2):
                    wall.panel(s, z-.33+j*.35, w+.16, .06, "152747", .23)
            else:
                wall.panel(s, z-.5, w+.16, .8, RIB, .13)
        if not m.detail and floor in (4, 5):
            wall.panel(wall.length/2, z-.62, wall.length, 1.05, BAND, .08)


def parapet(m, ring, z, h=.9):
    """A closed rim around a terrace: outside, inside and coping."""
    inner = inset(ring, .38)
    m.sides(ring, z, ring, z+h, BRONZE)
    m.sides(inner[::-1], z, inner[::-1], z+h, BRONZE)
    m.cap(ring, z+h, metal("8a8580"), holes=[inner])


def inset(ring, d):
    out = []
    for i, (x, y) in enumerate(ring):
        px, py = ring[i-1]
        nx, ny = ring[(i+1) % len(ring)]
        ax, ay = x-px, y-py
        bx, by = nx-x, ny-y
        la, lb = abs(ax)+abs(ay), abs(bx)+abs(by)
        out.append((x-d*ay/la-d*by/lb, y+d*ax/la+d*bx/lb))
    return out


def tier(m, ring, lo, hi, plans, start, gilt, hidden=()):
    top = level(hi)
    m.prism(ring, start, top, BRONZE, cap=DECK)
    parapet(m, ring, top)
    for i, wall in enumerate(m.walls(ring)):
        stops, posts = plans.get(i, (None, None))
        stops = stops or bays(wall)
        low = hidden[i] if i < len(hidden) else 0
        windows(m, wall, stops, lo, hi, i+lo, low)
        for s in stops if posts is None else posts:
            pier(m, wall, s, max(start, low), top+1.35, gilt)


def street(m, walls):
    for i, wall in walls:
        stops = PLANS[i][0] or bays(wall)
        for j, (a, b) in enumerate(zip(stops, stops[1:])):
            s, w = (a+b)/2, b-a-.98
            wall.panel(s, .35, w, 3.55, warm("8d7049") if (i*3+j) % 4 == 1 else PANE, .1)
            if m.detail:
                wall.panel(s, .35, .1, 3.55, RIB, .14)
                wall.panel(s, 3.05, w, .1, RIB, .14)
        for s in stops if PLANS[i][1] is None else PLANS[i][1]:
            wall.panel(s, 3, .46, level(4)+.4, GOLD, .56)
            if m.detail:
                wall.panel(s, 3, .2, level(3)-1.4, metal("ecd07e"), .62)
                wall.box(s, 0, .9, .7, 2.7, metal("26282c"), .24)


# The street front has five regular bays and one glazed corner bay.
FRONT_STOPS = [.35+3.75*i for i in range(6)]
PLANS = {0: (FRONT_STOPS+[23.75], FRONT_STOPS), 1: ([-.2, 3.4], []),
         2: ([.4, 5.1], [.4]), 3: (None, None), 4: ([.2, 3.2], [])}
SHAFT_STOPS = [.35, 2.85, 6.6, 10.35, 14.1, 17.85, 22.31]


def crown(m):
    top, screen = ROOF+12.95, metal("6b625b")
    inner = inset(CROWN, .75)
    m.prism(CROWN, level(33), ROOF, BRONZE, cap=False)
    m.sides(CROWN, ROOF, CROWN, top, screen)
    m.sides(inner[::-1], ROOF+1, inner[::-1], top, metal("4b4947"))
    m.cap(CROWN, top, "aaa69c", holes=[inner])
    m.cap(inner, ROOF+1, "55534f")
    for i, wall in enumerate(m.walls(CROWN)):
        n = 6 if i % 2 == 0 else 5
        stops = bays(wall, count=n)
        windows(m, wall, stops, 34, 35, i+40)
        for s in stops:
            pier(m, wall, s, level(33), top+1.25, 12.4)
        for a, b in zip(stops, stops[1:]):
            for t in (.3, .5, .7) if m.detail else (.5,):
                wall.panel(a+(b-a)*t, ROOF+1.4, .15 if m.detail else .3,
                           10.6, GOLD, .13)

    # Lower stages in front of the screen.
    high = ROOF+3.2
    m.prism(FRONT, level(32), high, BRONZE, cap="cbc5b8")
    for i, wall in enumerate(m.walls(FRONT)[:4]):
        if i == 2:
            continue
        stops = bays(wall, count=4 if i == 0 else 1)
        windows(m, wall, stops, 33, 34, i+50)
        for a, b in zip(stops, stops[1:]):
            wall.panel((a+b)/2, level(34)+.5, b-a-.95, 3.1, "20242a", .1)
        for s in stops:
            pier(m, wall, s, level(32), high+1.1, 9.5)
    high = ROOF+7.6
    m.prism(SIDE, level(34), high, screen, cap="aaa69c")
    wall = m.wall(SIDE[1], SIDE[2])
    windows(m, wall, [.4, 5.4], 35, 35, 60)
    for s in (.4, 5.4):
        pier(m, wall, s, level(34), high+1.1, 9)
    wall.panel(2.9, ROOF+.8, .22, 5.8, GOLD, .13)

    # Rooftop plant stays below the screen.
    z = ROOF+1
    m.box(.2, 2.6, z, 9, 10.4, 9.8, metal("77756f"), top="aaa8a0", bottom=False)
    m.box(9, 4, z, 4.1, 8.2, 7.2, metal("7e8587"), bottom=False)
    for y in (1.9, 6.1):
        m.column(9, y, z+7.2, 1.65, .7, metal("a8afb0"), 14 if m.detail else 6,
                 cap="34383a")
    m.box(-7.4, 10.2, z, 3.4, 3, 7.5, metal("8a8375"), bottom=False)
    m.column(-7.2, 1.2, z, 2.2, 5.2, "625f5a", 14 if m.detail else 6)
    if m.detail:
        for x, y, w, d, h in ((-2, 4.7, 2.2, 1.8, 1.4), (1.2, 5.2, 1.6, 2.4, 1.1),
                              (3, .6, 1.7, 4.2, 1.3), (-1.8, .4, 1.5, 1.5, .8)):
            m.box(x, y, z+9.8, w, d, h, metal("bbbab3"), bottom=False)
        for x in (-6, -4.4, -2.8, -1.2):
            m.column(x, -6, ROOF+3.2, .28, 1.2, "8f8d86", 8)


def entrance(m):
    """The set-back doors, canopy and pale side wall fill the east strip."""
    m.box(14.7, -9.7, 3.85, 4.6, 10.9, .62, NAVY)
    m.box(17.02, -5.5, 0, .32, 19.2, 4.9, ashlar("d5d0c5"), bottom=False)
    m.box(12.75, -14.2, 0, .42, .42, 3.85, metal("30343b"), top=False, bottom=False)
    wall = m.wall((13.86, 4.24), (17.19, 4.24))
    wall.panel(1.5, .1, 2.5, 3.3, warm("a67b48"), .16)
    if m.detail:
        wall.panel(1.5, .1, .1, 3.3, BRONZE, .2)
        for y in (-13, -9.5, -6):
            m.light(14.7, y, 3.7, 3.2, "ffd096")
        m.box(10.7, -13.3, 0, 2.6, 2, .95, "777a7b", top="4d4336", bottom=False)
        m.tree(10.7, -13.3, .95, 2.8, "Acer palmatum")
        for y in (-12.6, -10.4, -8.2):
            m.column(16.35, y, 0, .24, .85, "8d9294", 8, upper=.34, cap="56734a")


def build(m):
    tier(m, BASE, 2, 17, PLANS, 0, 6.6, (0, 0, 0, 0, 0, 12, 0, 15.5))
    street(m, [(i, w) for i, w in enumerate(m.walls(BASE)) if i < 4])
    tier(m, SHAFT, 18, 32, {0: (SHAFT_STOPS+[27.4], SHAFT_STOPS), 2: ([.2, 3.2], [])},
         level(17), 6.6)
    tier(m, NECK, 33, 34, {}, level(32), 5.6)
    crown(m)
    entrance(m)
