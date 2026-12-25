"""Ten York, a wedge-shaped residential tower at 10 York Street, Toronto."""
from math import hypot
from zlib import crc32
from art import clear_glass, glass, metal, warm, water, window

# Podium corners. West tip, Harbour Street at York Street, north-east corner.
TIP, SE, NE = (-46.7, -28.5), (46.8, -7.0), (36.3, 28.5)

PLACE = dict(name="Ten York", at=[-79.381496, 43.641094], angle=0,
             group="attraction", view=[6, 0, 104, 17.05, 60, 38], detail=52,
             replace=[[TIP, SE, NE]],
             lot=dict(ground=[(-48.2, -28.6), (-46.6, -29.5), (47.9, -7.8),
                              (36.8, 29.9), (-47.4, -27.8)], surface="plaza"))

TOP, SHOULDER, ROOF = 224.0, 216.0, 219.6
SOFFIT, DECK, PARAPET = 6.6, 20.0, 23.6
FLOORS = 64
STEP = (SHOULDER-DECK)/FLOORS

GLASS = glass("6c9ab3")
DEEP = glass("4f7890")
CROWN = glass("7fa9be")
WHITE = metal("e6eaec")
SILVER = metal("b9c3c9")
SLAB = metal("a5b6c0")
DARK = glass("303d49")
SHADOW = metal("515c65")
STONE = "b9b8b3"
SCREEN = clear_glass("b5d3de")
ROOFING = "dadcda"

# Survey plan. The glass core rises above two lower shoulders with metal fins.
CORE = [(-6.8, -8.2), (-5, -12.4), (-.7, -13.1), (38.5, -4.2), (41.05, -3.9), (39, 5),
        (39.95, 5.5), (36.9, 12.6), (35.8, 12.3), (30.5, 19.3), (28.7, 18.1), (-4.4, -4.6)]
SOUTH = [(7.8, -11.17), (8.5, -14.2), (34.8, -8.2), (34.6, -7.1), (39.2, -6.1), (38.7, -4.18)]
NORTH = [(28.7, 18.1), (28.9, 18.7), (28, 19.9), (23.9, 17.3), (23.3, 18.1), (1, 2.9), (2.78, .33)]
INNER = [(-5.55, -6.32), (-3.15, -12.7)]
PROW = [(-6.8, -8.2), (-5, -12.4), INNER[1], INNER[0]]
BALCONIES = [[(39, -4.5), (39.4, -6), (41.3, -5.5), (41, -4.1)],
             [(28.9, 18.7), (30.45, 19.95), (29.7, 21.2), (28, 19.95)]]


def face(m, a, b, z, top, tint):
    m.wall(a, b).panel(hypot(b[0]-a[0], b[1]-a[1])/2, z, hypot(b[0]-a[0], b[1]-a[1]), top-z, tint, 0)


def occupied(*bay, share):
    return crc32(repr(bay).encode()) % 100 < share


def lamps(m, wall, seed, first=0, last=FLOORS, bay=3.2):
    """Occupied rooms. The same bays stay lit in the distant model."""
    n = max(1, round(wall.length/bay))
    w = wall.length/n
    for f in range(first, last):
        for i in range(n):
            if occupied(seed, f, i, share=9):
                wall.panel((i+.5)*w, DECK+f*STEP+.55, min(1.45, w*.55), 1.75, window("a9bdc4"), .09)


def glazed(m, a, b, seed, tint=GLASS, top=SHOULDER, bay=3.2):
    face(m, a, b, DECK, top, tint)
    wall = m.wall(a, b)
    lamps(m, wall, seed, bay=bay)
    for f in range(1 if m.detail else 2, FLOORS+1, 1 if m.detail else 2):
        wall.panel(wall.length/2, DECK+f*STEP-.2, wall.length, .32, SLAB, .05)
    if m.detail:
        n = round(wall.length/bay)
        for i in range(1, n):
            wall.panel(i*wall.length/n, DECK, .12, top-DECK, SILVER, .12)


def fins(m, a, b, n, seed):
    """White triangular blades with a narrower pier in the middle of each bay."""
    face(m, a, b, DECK, SHOULDER, DEEP)
    wall = m.wall(a, b)
    w = wall.length/n
    for i in range(n+1):
        s = min(max(i*w, .4), wall.length-.4)
        ring = [wall.xy(s-.4), wall.xy(s+.15, .8), wall.xy(s+.4)]
        for p, q in ((ring[0], ring[1]), (ring[1], ring[2])):
            face(m, p, q, DECK, SHOULDER+.9, WHITE)
        m.cap(ring, SHOULDER+.9, WHITE)
        if i < n:
            wall.panel((i+.5)*w, DECK, .5, SHOULDER-DECK, WHITE, .15)
    for f in range(FLOORS):
        z = DECK+f*STEP
        if m.detail:
            wall.panel(wall.length/2, z, wall.length, .5, WHITE, .1)
        for i in range(n*2):
            if occupied(seed, f, i, share=8):
                wall.panel((i+.5)*w/2+(.08 if i % 2 else -.02), z+.62, .82, 1.9, window("b7c3c5"), .07)


def shoulders(m):
    face(m, SOUTH[0], SOUTH[1], DECK, SHOULDER+.9, WHITE)
    face(m, NORTH[5], NORTH[6], DECK, SHOULDER+.9, WHITE)
    fins(m, SOUTH[1], SOUTH[2], 8, 3)
    fins(m, NORTH[4], NORTH[5], 9, 8)
    face(m, SOUTH[2], SOUTH[3], DECK, SHOULDER, WHITE)
    glazed(m, SOUTH[3], SOUTH[4], 5, bay=2.3)
    face(m, SOUTH[4], SOUTH[5], DECK, SHOULDER, GLASS)
    face(m, NORTH[0], NORTH[1], DECK, SHOULDER, GLASS)
    face(m, NORTH[1], NORTH[2], DECK, SHOULDER, GLASS)
    glazed(m, NORTH[2], NORTH[3], 6, bay=2.4)
    face(m, NORTH[3], NORTH[4], DECK, SHOULDER, WHITE)
    m.cap(SOUTH, SHOULDER, ROOFING)
    m.cap(NORTH, SHOULDER, ROOFING)
    if m.detail:
        # White joints across the blank end panels.
        for a, b in (SOUTH[:2], NORTH[5:7]):
            wall = m.wall(a, b)
            for f in range(2, FLOORS, 2):
                wall.panel(wall.length/2, DECK+f*STEP, wall.length, .1, SILVER, .04)


def core(m):
    glazed(m, CORE[2], SOUTH[0], 11, bay=2.8)
    glazed(m, NORTH[6], CORE[11], 12, bay=2.9)
    for i in (4, 6, 8):
        glazed(m, CORE[i], CORE[i+1], 13+i, bay=3)
    for i in (3, 5, 7, 9):
        face(m, CORE[i], CORE[i+1], DECK, SHOULDER, WHITE if i == 5 else GLASS)
    # Side glass wraps past the recessed prow terraces.
    for a, b, seed in ((CORE[1], CORE[2], 21), (CORE[11], CORE[0], 22)):
        glazed(m, a, b, seed, bay=2.2)
    face(m, *INNER, DECK, 213, SHADOW)

    # Tall glazed parapet around the recessed roof, open at the western prow.
    for i, (a, b) in enumerate(zip(CORE, CORE[1:]+CORE[:1])):
        if i == 0:
            continue
        face(m, a, b, SHOULDER, TOP, CROWN)
        # The inner lining sits clear of the outer glass.
        low, back = ROOF if i not in (1, 11) else 213, m.wall(b, a)
        back.panel(back.length/2, low, back.length-.3, TOP-low, SILVER, .22)
        m.beam((*a, TOP-.2), (*b, TOP-.2), .2, WHITE, 4)
        if m.detail:
            wall = m.wall(a, b)
            for j in range(1, round(wall.length/3)):
                wall.panel(j*wall.length/round(wall.length/3), SHOULDER, .13, TOP-SHOULDER, WHITE, .06)
            wall.panel(wall.length/2, ROOF, wall.length, .16, WHITE, .08)
    roof = [(2.6, -12.35), *CORE[3:11], (-.3, -1.79)]
    m.cap(roof, ROOF, ROOFING)
    face(m, roof[-1], roof[0], 213, ROOF, SHADOW)
    m.cap([CORE[0], CORE[1], CORE[2], roof[0], roof[-1], CORE[11]], 213, SHADOW)


def prow(m):
    for p in PROW[:2]:
        m.box(*p, DECK, .34, .34, TOP-DECK, WHITE, .4, bottom=False)
    for f in range(1, FLOORS-1):
        z = DECK+f*STEP
        w = m.wall(PROW[0], PROW[1])
        # Pale guard above a shadowed opening.
        w.panel(w.length/2, z-.2, w.length, 1.2, WHITE, .02)
        if m.detail:
            m.cap(PROW, z, STONE)
            m.cap(PROW[::-1], z-.2, SILVER)
        if occupied(31, f, share=14):
            q = m.wall(*INNER)
            q.panel(q.length*.34, z+.1, 1.5, 2.2, window("a9bdc4"), .06)
    # Exposed crown bracing seen from Harbour Street.
    a, b = PROW[:2]
    for z in (216.2, 219.8, 223.6):
        m.beam((*a, z), (*b, z), .14, SILVER, 4)
    mid = ((a[0]+b[0])/2, (a[1]+b[1])/2)
    for z in (216.2, 219.8):
        for p in (a, b):
            m.beam((*p, z+3.6), (*mid, z), .12, SILVER, 4)


def corner_balconies(m):
    for ring in BALCONIES:
        for f in range(1, FLOORS):
            z = DECK+f*STEP
            if m.detail:
                m.prism(ring, z-.18, z+1.02, SILVER, cap=STONE, bottom=True)
            else:
                # Three outer guards. The inner side faces the tower.
                for a, b in list(zip(ring, ring[1:]+ring[:1]))[:3]:
                    face(m, a, b, z-.18, z+1.02, SILVER)


def rooftop(m):
    # Placement of small plant is approximate.
    m.box(1.6, -6.7, 213, 4.6, 4.6, 7.6, SILVER, .4, ROOFING)
    m.column(1.6, -6.7, 220.6, 1.7, .7, SHADOW, 14, cap=DARK)
    m.box(14, 1.1, ROOF, 6.2, 2.6, 2.3, SILVER, .43, bottom=False)
    m.box(22, -4.7, ROOF, 9, 1.8, 1.7, WHITE, .225, bottom=False)
    if m.detail:
        m.beam((9.5, 0, ROOF+1), (15.5, 2.5, ROOF+3.2), .28, WHITE, 5)
        for x, y in ((8, -6), (9, .5), (18, 5), (24, 7), (29, 3), (30, 10), (33, -1), (26, 12)):
            m.box(x, y, ROOF, 1.2, 1, .8, SHADOW, .2, bottom=False)


def podium(m):
    # Enclosed eastern ground floor. The west end hovers above the entry court.
    base = [(-8.1, -18.3), (44.6, -6.2), (35.3, 25.6), (-14.4, -7.9)]
    south, east, north, west = m.walls(base)
    for wall, tint in ((south, DARK), (east, warm("e7c98e")), (north, SHADOW), (west, SHADOW)):
        wall.panel(wall.length/2, 0, wall.length, SOFFIT, tint, 0)
    m.cap([NE, SE, TIP], SOFFIT, SILVER)
    m.cap([TIP, SE, NE], DECK, STONE)
    for i in range(14):
        south.panel(south.length-3-i*2.9, .5, 2.2, 5.5, warm("e2c794") if i < 4 else DARK, .1)
    if m.detail:
        for i in range(12):
            east.panel((i+.5)*east.length/12, 0, .22, SOFFIT, SHADOW, .1)
        east.panel(east.length/2, 3.1, east.length, .16, SHADOW, .13)
        for x, y in ((-38, -24.2), (-31, -20.4), (-29.5, -23.2), (-22, -14.4), (-20.5, -21)):
            m.column(x, y, 0, .5, SOFFIT, SILVER, 10, cap=False)
    else:
        for x, y in ((-38, -24.2), (-22, -14.4), (-20.5, -21)):
            m.column(x, y, 0, .5, SOFFIT, SILVER, 6, cap=False)

    for k, (a, b) in enumerate(((TIP, SE), (SE, NE), (NE, TIP))):
        wall = m.wall(a, b)
        L = wall.length
        # Clear screen crowning the terrace, with a fine metal rim.
        wall.panel(L/2, DECK, L, PARAPET-DECK, SCREEN, 0)
        m.beam((*a, PARAPET), (*b, PARAPET), .11, WHITE, 4)
        wall.panel(L/2, DECK-.25, L, .4, WHITE, .1)
        if m.detail:
            for i in range(round(L/4.6)+1):
                x, y = wall.xy(i*L/round(L/4.6))
                m.beam((x, y, DECK), (x, y, PARAPET), .07, SILVER, 4)
        if k == 1:
            wall.panel(L/2, SOFFIT, L, DECK-SOFFIT, DARK, 0)
            lobby(m, wall, 0, L)
            continue
        # Glass at the tip and York Street end, closely spaced metal between.
        glass_end = ((0, 13.5), (L-15.5, L)) if k == 0 else ((0, 12), (L-10, L))
        wall.panel(L/2, SOFFIT, L, DECK-SOFFIT, DARK, 0)
        s0, s1 = glass_end[0][1], glass_end[1][0]
        wall.panel((s0+s1)/2, SOFFIT, s1-s0, DECK-SOFFIT, SILVER, .06)
        if m.detail:
            n = round((s1-s0)/1.62)
            for i in range(n+1):
                wall.box(s0+(s1-s0)*i/n, SOFFIT, .24, .42, DECK-SOFFIT-.35, WHITE, .27)
        else:
            for i in range(20):
                wall.panel(s0+(s1-s0)*(i+.5)/20, SOFFIT, .5, DECK-SOFFIT-.35, WHITE, .1)
        for i in range(9 if k == 0 else 6):
            wall.panel(s0+(s1-s0)*(.1+.095*i), 14.8, .72, 3.1, warm("b6b09c") if i % 3 == 0 else DARK, .12)
        if k == 0:
            lobby(m, wall, *glass_end[1])
        tip = glass_end[0] if k == 0 else glass_end[1]
        for i in range(7):
            s = tip[0]+(i+.5)*(tip[1]-tip[0])/7
            for z in (8.5, 15.2):
                if (i+int(z)) % 3 and .8 < s < L-.8:
                    wall.panel(s, z, 1.1, 2.6, warm("b39a68"), .08)
            if m.detail:
                wall.panel(s+.85, SOFFIT, .12, DECK-SOFFIT, SILVER, .11)
        if m.detail:
            for z in (SOFFIT, 13.2):
                wall.panel((tip[0]+tip[1])/2, z, tip[1]-tip[0], .22, SILVER, .13)


def lobby(m, wall, s0, s1):
    """Double-height lobby, a blank panel band, then the amenity floor."""
    w, mid = s1-s0, (s0+s1)/2
    n = round(w/2.6)
    for i in range(n):
        s = s0+(i+.5)*w/n
        wall.panel(s, SOFFIT+.35, w/n-.22, 5.4, warm("ecd29c"), .06)
        if (i*5+n) % 7 < 2:
            wall.panel(s, 16.7, 1.6, 2.4, warm("a9a084"), .06)
        if m.detail:
            wall.box(s0+i*w/n, SOFFIT, .13, .38, 5.9, WHITE, .2)
            wall.panel(s0+i*w/n, 15.9, .12, DECK-15.9, SILVER, .1)
    wall.panel(mid, 12.7, w, 3.2, SHADOW, .14)
    wall.panel(mid, SOFFIT, w, .3, WHITE, .16)


def terrace(m):
    # Pool and furniture are approximate, fitted inside the surveyed deck.
    m.prism([(-37.4, -25), (-23.6, -21.6), (-24.7, -17.2), (-27, -18.4)], DECK, DECK+.1, water("55bccb"))
    if not m.detail:
        return
    south, _, north = m.walls([TIP, SE, NE])
    for i in range(19):
        s = 12+i*3.24
        m.column(*south.xy(s, -.8), DECK, .33, 3, WHITE, 8)
        s = north.length-14-i*2.25
        m.column(*north.xy(s, -.8), DECK, .33, 3, WHITE, 8)
    for i in range(5):
        for x, y in ((-20+i*2.1, -13.2+i*1.3), (-16+i*2.2, -18.3+i*.5)):
            m.box(x, y, DECK, 1.7, .6, .4, "f0eee8", .45, bottom=False)
    for a, b in (((-30, -23.9), (-10, -19.3)), ((-24, -14), (-13, -6.5))):
        wall = m.wall(a, b)
        wall.box(wall.length/2, DECK, wall.length, .55, .7, "6d8558")


def build(m):
    shoulders(m)
    core(m)
    prow(m)
    corner_balconies(m)
    rooftop(m)
    podium(m)
    terrace(m)
    m.light(43, 9, 5, 16, "ffd394")
    m.light(38, -10, 5, 12, "ffd394")
    m.light(-26, -20, 5, 11, "ffdcaa")
    m.light(-3, -10, 219, 9, "dcecff")
