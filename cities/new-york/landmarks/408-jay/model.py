"""408 Jay Street: white-brick Deco corner on Fulton Mall. Local north is north."""
from math import hypot, radians
from art import along, brick, glass, metal, window

SITE = [(-13.59, -5.38), (9.39, -17.5), (10.9, 16.05), (-6.27, 16.82),
        (-6.41, 13.91), (-6.68, 7.93), (-9.05, 3.36)]
PLACE = dict(name="408 Jay Street", at=[-73.98759, 40.6918], angle=0,
             group="building", detail=70, view=[1, -3, 11, 18.7, 58, -38],
             anchor=[8, -14, 25], replace=[SITE])

ROOF, PARAPET = 20.35, 21.01
WHITE, TRIM = brick("d8d6cc"), "e5e2d8"
PARTY = brick("b5a899")
PANE, SASH = glass("4c6371"), metal("3e4548")
OCCUPIED = window("66757a")
FLOORS = (10.1, 13.6, 17.15)             # sills of the three office storeys
FULTON = [1.9+2.19*i for i in range(8)]
JAY = [8.05]+[10.1+2.04*i for i in range(12)]
CORNER_F, CORNER_J = (20.6, 21.95, 23.3), (2.5, 3.78, 5.06)
BULKHEAD = [(1.24, 16.42), (-6.21, 16.75), (-6.55, 10.23), (-4.36, 10.13),
            (-4.62, 4.45), (-1.9, 4.33), (-1.57, 11.79), (1.03, 11.67)]


def inset(ring, d):
    """Mitred offset toward the inside of a counterclockwise ring."""
    out = []
    for i, p in enumerate(ring):
        a, b = ring[i-1], ring[(i+1) % len(ring)]
        u = ((p[0]-a[0])/hypot(p[0]-a[0], p[1]-a[1]), (p[1]-a[1])/hypot(p[0]-a[0], p[1]-a[1]))
        v = ((b[0]-p[0])/hypot(b[0]-p[0], b[1]-p[1]), (b[1]-p[1])/hypot(b[0]-p[0], b[1]-p[1]))
        k = d/(1+u[0]*v[0]+u[1]*v[1])
        out.append((p[0]-k*(u[1]+v[1]), p[1]+k*(u[0]+v[0])))
    return out


def upper(m, w, side, bays, width, piers, crest):
    """Punched sash between projecting brick piers, on three equal storeys."""
    for i, s in enumerate(bays):
        for j, z in enumerate(FLOORS):
            lit = (i*7+j*11+side*5+i*j*4) % 19 < 4
            w.panel(s, z, width, 2.18, OCCUPIED if lit else PANE, .035)
            if m.detail:
                w.panel(s, z+1.05, width, .09, SASH, .06)
                w.box(s, z-.13, width+.14, .16, .13, TRIM, .08)
                for d in (-width/2, width/2):
                    w.panel(s+d, z, .07, 2.18, SASH, .06)
    for s in piers:
        w.box(s, 9.25, .34, .24, crest-9.25, WHITE, .12, top=TRIM)


def studio(m, w, s, width, lights, lit=False):
    """Wide steel sash on the second floor."""
    w.panel(s, 6.35, width, 2.15, OCCUPIED if lit else PANE, .035)
    if m.detail:
        for i in range(lights+1):
            w.panel(s-width/2+width*i/lights, 6.35, .09, 2.15, SASH, .06)
        w.panel(s, 7.85, width, .08, SASH, .07)
        w.box(s, 6.2, width+.15, .16, .15, TRIM, .08)


def chevrons(m, w, s, low, high, half):
    z = low
    while z < high:
        for d in (-half, half):
            m.beam(w.pt(s+d, z, .05), w.pt(s, z+.24, .05), .035, "bcb8ac", 3)
        z += .42


def shops(m, w, stores):
    for a, b, sign, lit in stores:
        s, width = (a+b)/2, b-a-.3
        w.panel(s, .45, width, 3.4, glass("36444b"), .05)
        # Light separate display bays, never the whole frontage.
        bays = max(2, round(width/1.7))
        for i in range(bays):
            if lit and i % 3 != 1:
                w.panel(s-width/2+width*(i+.5)/bays, .6, width/bays-.3, 2.3, window("56666b"), .07)
        w.box(s, 4.0, b-a-.06, .22, 1.95, sign, .11)
        if m.detail:
            for i in range(bays+1):
                w.panel(s-width/2+width*i/bays, .15, .1, 3.7, SASH, .08)
            w.panel(s, 3.05, width, .09, SASH, .09)
            w.box(s, .02, width, .14, .42, metal("4a4d4c"), .07)


def build(m):
    m.prism(SITE, -.6, ROOF, WHITE, cap="bdbbb2")
    walls, inner = m.walls(SITE), inset(SITE, .42)
    fulton, jay = walls[:2]

    def coping(k, a, b, z, top):
        """A mitred run of parapet, flush with the wall below."""
        w, n = walls[k], len(SITE)
        p, q = inner[k], inner[(k+1) % n]
        i0 = p if a <= 0 else w.xy(a, -.42)
        i1 = q if b >= w.length else w.xy(b, -.42)
        m.prism([w.xy(max(a, 0)), w.xy(min(b, w.length)), i1, i0], z, top, WHITE, cap=TRIM)

    for k in range(len(SITE)):
        coping(k, 0, 99, ROOF, PARAPET)

    # Ziggurat corner, stepping up from both streets. Heights are estimates.
    for a, z in ((17.95, 21.35), (18.8, 21.75), (19.65, 22.2), (20.5, 22.6),
                 (21.3, 23), (22.6, 23.4)):
        nexts = {17.95: 18.8, 18.8: 19.65, 19.65: 20.5, 20.5: 21.3, 21.3: 22.6, 22.6: 99}
        coping(0, a, nexts[a], PARAPET, z)
    for a, b, z in ((0, 3.1, 23.4), (3.1, 4.4, 23), (4.4, 5.15, 22.5), (5.15, 5.85, 22)):
        coping(1, a, b, PARAPET, z)

    piers = [(a+b)/2 for a, b in zip(FULTON[:7], FULTON[1:7])]
    upper(m, fulton, 0, FULTON, 1.12, [.75]+piers+[16.12, 16.55], 21.22)
    upper(m, fulton, 1, CORNER_F, .86, [21.27, 22.62], 22.5)
    upper(m, jay, 2, JAY, 1.14, [(a+b)/2 for a, b in zip(JAY, JAY[1:])], 19.75)
    upper(m, jay, 3, CORNER_J, .84, [3.14, 4.42], 22.4)

    studio(m, fulton, 3.0, 3.3, 3)
    studio(m, fulton, FULTON[3], 5.5, 5, True)
    studio(m, fulton, FULTON[6], 5.5, 5)
    studio(m, fulton, 21.95, 3.7, 3)
    studio(m, jay, 3.78, 3.7, 3)
    studio(m, jay, JAY[0], 1.2, 1)
    for i in range(4):
        studio(m, jay, JAY[2+3*i], 5.1, 5, i == 2)

    red, dark, pale = "8e2f2f", metal("34383b"), "c9c7c0"
    shops(m, fulton, [(.5, 5.4, dark, False), (5.4, 11.2, pale, True),
                      (11.2, 17.4, pale, False), (17.4, 25.85, red, True)])
    shops(m, jay, [(.15, 13.2, red, True), (13.2, 18.4, dark, False),
                   (18.4, 24.2, dark, False), (24.2, 30.6, dark, True)])
    # Surviving fluted base pier beside the low neighbor on Jay Street.
    jay.box(32.1, 0, 2.6, .16, 6.05, "a5a69f", .08)
    # Exposed party walls above the lower buildings to the north and west.
    for w in walls[2:]:
        w.panel(w.length/2, 0, w.length, ROOF-.1, PARTY, .025)

    if m.detail:
        for s in (30.95, 31.4, 32.8, 33.25):
            jay.box(s, .3, .14, .1, 5.5, "bdbdb5", .21)
        for s in FULTON[:7]:
            chevrons(m, fulton, s, 19.6, 20.7, .42)
        for s, top in zip(CORNER_F, (21.9, 22.3, 22.7)):
            chevrons(m, fulton, s, 19.6, top, .32)
        for s, top in zip(CORNER_J, (22.7, 22.3, 21.8)):
            chevrons(m, jay, s, 19.6, top, .32)
        for w, bays in ((fulton, (*FULTON, *CORNER_F)), (jay, (*JAY, *CORNER_J))):
            for s in bays:
                for d, h in ((-.28, .7), (0, 1), (.28, .7)):
                    w.panel(s+d, 9.8-h, .07, h, "b6b2a6", .05)

    # Surveyed stair and lift bulkhead.
    m.prism(BULKHEAD, ROOF, 25.32, PARTY, cap="8b9092")
    steel, pale = metal("9aa1a2"), metal("cdcfca")
    m.box(8, 12.9, ROOF+.9, 3.2, 3.2, .22, metal("6e787e"), radians(-38))
    for x, y in ((3.1, 7), (1, .4)):
        m.box(x, y, ROOF, 2.7, 2.2, .16, "6f6a68", radians(-10 if y < 1 else 0))
        m.box(x, y, ROOF+.16, 1, 1, .9, pale)
    for x in (2.6, 3.95, 5.3, 6.65):
        m.box(x, 9.4, ROOF, .95, .85, 1.05, pale)
    for x, y in ((-5.5, 8.5), (-6, 6.8), (-6.1, 5.1), (-4, 1.8), (-1.4, 1.3), (-3.4, -.4)):
        m.box(x, y, ROOF+.1, 1.15, .8, 1.35, pale)
    if m.detail:
        for x, y in ((8, 11), (6.1, 12.6), (8.2, 14.8), (9.8, 13)):
            m.box(x, y, ROOF, .13, .13, .95, steel)
        m.beam((-3.8, 2.7, ROOF+.35), (9.3, .9, ROOF+.35), .13, steel, 4)
        for x in (2.6, 3.95, 5.3, 6.65):
            m.column(x, 9.4, ROOF+1.05, .31, .06, metal("545b5e"), 8)
    # Plain antenna panels at the prow, joined by a rail, and on the west edge.
    posts = [fulton.xy(23.2, -.75), fulton.xy(25.1, -.75), jay.xy(2.7, -.75)]
    for x, y in posts:
        m.box(x, y, ROOF, .28, .2, 4.35, pale)
    if m.detail:
        for a, b in zip(posts, posts[1:]):
            m.beam((*a, 24), (*b, 24), .05, steel, 4)
        for t in (.25, .5, .75):
            x, y = along((-11.8, -4), (-8.4, 2.6), t)
            m.box(x, y, ROOF, .25, .2, 2.3, pale)
