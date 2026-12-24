"""SEVEN Apartments, 615 West 7th Street · Austin, Texas.

Local +X follows West 7th Street toward Nueces. Heights are above the median
2017 lidar ground on the block. The south, southeast and prow faces are glass,
the two street faces are white panels with stacked balconies.
"""
from math import hypot
from art import ashlar, clear_glass, edges, glass, metal, warm, water, window
from details import shrub

PLACE = {'name': 'SEVEN Apartments',
 'at': [-97.7488475, 30.2704887],
 'angle': -17.8,
 'group': 'building',
 'order': 140,
 'view': [0, 0, 36, 18.05, 58, -112],
 'detail': 67,
 'replace': [[0, 0, 4, 4]],
 'anchor': [0, 0, 78.4]}

DECK, FIRST, LOFT, SOFFIT, ROOF = 19.3, 23.6, 68.9, 74.95, 75.55
FLOORS = 14
RISE = (LOFT-FIRST)/FLOORS

PODIUM = [(-30.5,-18.2),(-1,-18.2),(-1,-19.6),(27.1,-19.6),(27.1,-1),
          (28.6,-1),(28.6,18.7),(-30.5,18.7)]
SHAFT = [(-27.8,-16.8),(2.8,-16.8),(28.9,13.9),(24.3,17.7),(21.2,18.2),
         (16,16.4),(12,14.4),(-27.8,14.4)]
TERRACE = [(-28.8,-17),(3,-17.1),(29.4,14),(24.4,18.4),(21.1,18.9),
           (15.7,16.9),(12.4,15.4),(-28.8,15.4)]
CROWN = [(-27.9,-17),(-24.6,-17.8),(-13.3,-16.8),(-7.3,-17.9),(-1,-16.9),
         (3.3,-17.2),(30.1,14.4),(27.3,15.9),(24.2,18.7),(21.2,19.1),
         (17.2,17.3),(13.5,17.2),(11.8,14.7),(-27.9,14.7)]
SCREEN = [(-21.3,-10.8),(1.6,-10.8),(17.5,7.4),(17.5,10.7),(-21.3,10.7)]

WHITE = "e9e8e1"
SLAB = "d9dad5"
CONCRETE = "bdb9ae"
STEEL = metal("9aa4a7")
RUST = "b9673a"
BRONZE = "66453a"
PANE = glass("6c969e")
DEEP = glass("4c6f78")
ROOMS = [warm("7f8880"), warm("78827d"), window("74898a")]


def inset(ring, d):
    """Move every edge of a counterclockwise footprint inward by d."""
    out = []
    for i, (x, y) in enumerate(ring):
        (a, b), (c, e) = ring[i-1], ring[(i+1) % len(ring)]
        p = hypot(x-a, y-b)
        q = hypot(c-x, e-y)
        n1 = (-(y-b)/p, (x-a)/p)
        n2 = (-(e-y)/q, (c-x)/q)
        k = d/(1+n1[0]*n2[0]+n1[1]*n2[1])
        out.append((x+k*(n1[0]+n2[0]), y+k*(n1[1]+n2[1])))
    return out


def occupied(face, bay, floor):
    """The same few rooms are lit at both levels of detail."""
    v = (bay*37+floor*61+face*101+bay*floor*13+(floor*floor*7) % 29) % 97
    return ROOMS[v % 3] if v < 17 else None


def balcony(m, wall, s, z, w, deep=1.12):
    """Thin concrete tray with a metal picket guard."""
    if m.detail:
        guard = clear_glass("a9b9bb")
        wall.box(s, z-.2, w, deep, .2, SLAB, deep/2)
        wall.panel(s, z+.02, w, .92, guard, deep-.03)
        wall.panel(s, z+.93, w, .11, STEEL, deep)
        for e in (-1, 1):
            a, b = wall.xy(s+e*w/2, 0), wall.xy(s+e*w/2, deep)
            if e < 0:
                a, b = b, a
            # Side guards face outward from the tray.
            m.quad((*b, z+.02), (*a, z+.02), (*a, z+1.04), (*b, z+1.04), guard)
    else:
        wall.panel(s, z-.2, w, .3, SLAB, deep)
        m.quad(wall.pt(s-w/2, z+.1, 0), wall.pt(s-w/2, z+.1, deep),
               wall.pt(s+w/2, z+.1, deep), wall.pt(s+w/2, z+.1, 0), SLAB)


def panelled(m, wall, key, balconies, singles):
    """White street face: balcony doors with a rust return, then small windows."""
    for f in range(-1, FLOORS):
        z = FIRST+f*RISE if f >= 0 else DECK
        h = 2.55 if f >= 0 else 3.4
        for i, s in enumerate(balconies):
            wall.panel(s+.2, z+.06, 2.65, h, occupied(key, i, f) or DEEP, .05)
            wall.panel(s-1.38, z+.06, .42, h, RUST, .06)
            if m.detail:
                wall.panel(s+.2, z+.06, .09, h, STEEL, .09)
            if f >= 0:
                balcony(m, wall, s, z, 3.4)
        for i, s in enumerate(singles):
            wall.panel(s, z+(.62 if f >= 0 else .3), 1.18, 1.85 if f >= 0 else 3,
                       occupied(key, 20+i, f) or PANE, .05)
            if m.detail and f >= 0:
                wall.panel(s, z+1.22, 1.18, .07, WHITE, .085)
    if m.detail:
        # Shallow panel joints at the floor lines.
        for f in range(FLOORS):
            wall.panel(wall.length/2, FIRST+f*RISE-.12, wall.length, .07, "c9cac5", .025)


def glazed(m, wall, key, bays, balconies=()):
    """Floor-height glass with white slab edges and full-height piers."""
    pitch = wall.length/bays
    for f in range(FLOORS+1):
        z = FIRST+f*RISE
        wall.panel(wall.length/2, z-.42, wall.length, .42, WHITE, .09)
    for i in range(bays+1):
        w = .5 if i in (0, bays) else .3
        s = min(max(i*pitch, w/2), wall.length-w/2)
        if m.detail:
            wall.box(s, DECK, w, .26, LOFT-DECK-.3, WHITE, .09)
        else:
            wall.panel(s, DECK, w, LOFT-DECK, WHITE, .12)
    for i in range(bays):
        if m.detail:
            for t in (1/3, 2/3):
                wall.panel((i+t)*pitch, DECK, .075, LOFT-DECK, STEEL, .075)
        for f in range(-1, FLOORS):
            z = FIRST+f*RISE if f >= 0 else DECK
            tint = occupied(key, i, f)
            if tint:
                t = (1+2*((i+f) % 3))/6
                wall.panel((i+t)*pitch, z+.1, pitch/3-.16, RISE-.62, tint, .055)
            if m.detail and f >= 0:
                wall.panel((i+.5)*pitch, z+.78, pitch-.3, .06, STEEL, .07)
    for s in balconies:
        for f in range(FLOORS):
            balcony(m, wall, s, FIRST+f*RISE, 2.7, 1.05)


def screen(m, wall, start, end, low, key):
    """Open garage decks behind irregular white and dark wood-toned fins."""
    mid, width = (start+end)/2, end-start
    for j in range(5):
        z = 4.35+j*3.02
        wall.panel(mid, z, width, .95, CONCRETE, .06)
        if m.detail:
            wall.panel(mid, z+1.22, width, .06, STEEL, .06)
            wall.panel(mid, z+1.52, width, .06, STEEL, .06)
    n = round(width/.92)
    for i in range(n):
        k = (i*i*5+i*3+key) % 11
        if k in (4, 9):
            continue
        s = start+width*(i+.5)/n
        w = (.2, .34, .26)[i % 3]
        tint = WHITE if k in (0, 3, 6) else BRONZE
        z = low+(k % 4)*.42
        top = DECK+.75-(k % 3)*.28
        if m.detail:
            wall.box(s, z, w, .34, top-z, tint, .34)
        else:
            wall.panel(s, z, w*1.15, top-z, tint, .4)


def podium(m):
    dark = "46464a"
    m.prism(PODIUM, -3, DECK, dark, cap="b9b2a4")
    walls = m.walls(PODIUM)
    south, jog, alley, east, ledge, side, north, west = walls
    screen(m, north, 9.6, north.length-.7, 4.1, 3)
    screen(m, west, .7, west.length-.7, 3.9, 6)
    screen(m, south, .7, south.length, 3.6, 1)
    # Cast concrete corner at Nueces and blank party walls to the east.
    north.panel(4.8, -3, 9.6, DECK+3.9, ashlar("c5c0b4"), .1)
    side.panel(15.1, -3, 9.2, DECK+3.9, ashlar("c5c0b4"), .1)
    for j in range(5):
        side.panel(5.25, 4.35+j*3.02, 10.5, .95, CONCRETE, .08)
    for w in (east, ledge):
        w.panel(w.length/2, -3, w.length, DECK+3.9, "dedcd4", .08)
    alley.panel(alley.length/2, 6.6, alley.length, DECK-5.7, "dedcd4", .08)
    jog.panel(jog.length/2, -3, jog.length, DECK+3.9, "dedcd4", .08)
    for w in (north, west, south):
        for s in (.35, w.length-.35):
            w.box(s, -3, .7, .3, DECK+3.9, CONCRETE, .12)
    # Service base on the alley.
    south.panel(south.length/2, -3, south.length, 6.4, CONCRETE, .08)
    for s in (6.2, 19.4):
        south.panel(s, -1.6, 4.6, 4.1, "55585a", .12)
    # Street level: residents' lobby on 7th, garage opening and shopfront piers.
    for wall, start, count, key in ((north, 10.4, 11, 71), (west, 1, 8, 83)):
        for i in range(count):
            s = start+4.35*(i+.5)
            garage = wall is north and i in (2, 3)
            tint = "2b2b2f" if garage else ROOMS[i % 3] if i in (1, 5, 6) else DEEP
            wall.panel(s, -1.4, 3.75, 5.1, tint, .07)
            wall.box(s-2.17, -3, .55, .36, 7.3, CONCRETE, .12)
            if m.detail and not garage:
                wall.panel(s, 2.45, 3.75, .1, STEEL, .1)
                for t in (-.62, .62):
                    wall.panel(s+t, -1.4, .08, 5.1, STEEL, .1)
    north.box(35.2, 3.5, 8.8, 2, .28, STEEL, 1)
    for s in (32.8, 37.6):
        m.light(*north.pt(s, 3.2, 1.2), 5, "ffc68a", True)
    # Raised rim and glass guard around the amenity deck.
    for w in walls:
        w.box(w.length/2, DECK, w.length, .28, .2, SLAB, -.14)
        if m.detail:
            w.panel(w.length/2, DECK+.2, w.length, .92, clear_glass("a5c1c3"), -.12)
            w.box(w.length/2, DECK+1.1, w.length, .07, .07, STEEL, -.12)


def garden(m):
    pool = [(7.3,-16.2),(25.8,-16.2),(25.4,-12.9),(16.2,-14),(8.2,-15.1)]
    rim = [(6.7,-16.6),(26.2,-16.6),(25.8,-12.4),(16.1,-13.5),(7.9,-14.65)]
    m.prism(rim, DECK, DECK+.28, "e3dfd2")
    m.cap(pool, DECK+.34, water("4ab3bf"))
    m.light(16, -15, DECK+.6, 7, "6fd6e6")
    # Planters and seating between the pool and the east edge.
    for x, y, w, d in ((25.6,-8,1.6,6.2),(20.4,-4.4,4.8,1.5),(8,-18.6,8.6,1),
                       (20,-18.6,8.6,1),(-17,-17.55,15,.7)):
        m.box(x, y, DECK, w, d, .62, "a79d8d", top="6f8b54", bottom=False)
        if m.detail:
            n = max(3, round(max(w, d)/1.25))
            for i in range(n):
                t = (i+.5)/n-.5
                shrub(m, x+(t*w if w > d else 0), y+(0 if w > d else t*d),
                      DECK+.55, .42+(i % 3)*.07, "5e8249", 6)
    m.box(20.6, -8.6, DECK+2.5, 5.2, 3.6, .2, BRONZE)
    for x in (18.2, 23):
        for y in (-10.2, -7):
            m.box(x, y, DECK, .16, .16, 2.5, BRONZE)
    m.light(20.6, -8.6, DECK+2.2, 5, "ffc485", True)
    if m.detail:
        for i in range(7):
            m.box(8.6+i*2.4, -17.35, DECK+.02, .75, 1.2, .34, "f0ece0")
        # Private patios on the two street sides.
        for x in (-24.9,-17.4,-10,-3,4,11):
            m.box(x, 16.5, DECK, .16, 3.8, 1.65, SLAB, bottom=False)
        for y in (-13.2,-6.8,0,7):
            m.box(-29.1, y, DECK, 2.4, .16, 1.65, SLAB, bottom=False)


def tower(m):
    m.prism(SHAFT, DECK, LOFT-.2, PANE, cap=False)
    walls = m.walls(SHAFT)
    south, east, prow, tip, curve, turn, north, west = walls
    for w in (north, west):
        w.panel(w.length/2, DECK, w.length, LOFT-DECK-.2, WHITE, .02)
    # Tray centres come from the vertical bands in the lidar returns.
    centres = [12-x for x in (7.5,.5,-6.5,-13.5,-21.2)]
    panelled(m, north, 1, centres, [1.45]+[c+o for c in centres for o in (2.72,4.28)])
    centres = [14.4-y for y in (10.4,3.5,-3.5,-10)]
    panelled(m, west, 2, centres, [1.05]+[c+o for c in centres for o in (2.65,4.15)])
    glazed(m, south, 3, 7, (7.8,17.8,24.3))
    glazed(m, east, 4, 9, (3.1,9.1,16,25.9,33.7))
    glazed(m, prow, 5, 2)
    glazed(m, tip, 6, 1)
    glazed(m, curve, 7, 2)
    glazed(m, turn, 8, 1, (2.2,))
    # Two-storey lofts, set back behind a continuous terrace.
    m.prism(TERRACE, LOFT-.25, LOFT+.05, SLAB, cap="c4c1b8", bottom=True)
    lofts = inset(SHAFT, 1.15)
    m.prism(lofts, LOFT, SOFFIT, PANE, cap=False)
    for k, w in enumerate(m.walls(lofts)):
        n = max(1, round(w.length/3.6))
        for i in range(n+1):
            s = min(max(w.length*i/n, .25), w.length-.25)
            if m.detail:
                w.box(s, LOFT, .5, .3, SOFFIT-LOFT, WHITE, .08)
            else:
                w.panel(s, LOFT, .5, SOFFIT-LOFT, WHITE, .1)
        for i in range(n):
            tint = occupied(k+11, i, 3)
            if tint:
                w.panel(w.length*(i+.5)/n, LOFT+.2, w.length/n-.7, 2.6, tint, .05)
            if m.detail:
                w.panel(w.length*(i+.5)/n, LOFT, .08, SOFFIT-LOFT, STEEL, .07)
        if m.detail:
            w.panel(w.length/2, LOFT+3, w.length, .22, SLAB, .06)
    for w in m.walls(TERRACE):
        if m.detail:
            w.panel(w.length/2, LOFT+.1, w.length, .95, clear_glass("a5b8bb"), -.08)
        w.box(w.length/2, LOFT+1.05, w.length, .08, .08, STEEL, -.08)


def roof(m):
    """Folded-edge overhang, screened condenser field and central stair core."""
    m.prism(CROWN, SOFFIT, ROOF, "b7b3a9", cap="e9e7df", bottom=True)
    for w in m.walls(SCREEN):
        w.box(w.length/2, ROOF, w.length, .22, 1.95, "c9cac6", -.11)
    m.cap(inset(SCREEN, .22), ROOF+.12, "aaaaa6")
    m.box(-8, -2.8, ROOF, 12, 6.2, 2.1, "cfccc3", top="dedbd2", bottom=False)
    m.box(-10.6, -4.4, ROOF+2.12, 5.4, 1.3, .04, "56585a", bottom=False)
    m.box(4.2, 1.1, ROOF, 5, 3.6, 1.7, "babdbb", bottom=False)
    # Rows are kept clear of the core and follow the angled southeast screen.
    rows = [(y, -19.6, min(16, 1.6+(y+10.8)*.873-1.6)) for y in (-9.2,-7.4,2.4,4.4,6.8,9)]
    for r, (y, a, b) in enumerate(rows):
        if m.detail:
            n = int((b-a)/1.55)
            for i in range(n):
                x = a+(i+.5)*1.55
                if (i+r*3) % 9 == 4 or (1 < x < 7.4 and -1.4 < y < 3.6):
                    continue
                m.box(x, y, ROOF+.12, 1, .95, .95, "bfc3c1", top="747b7c", bottom=False)
        else:
            end = min(b, .9) if y == 2.4 else b
            m.box((a+end)/2, y, ROOF+.12, end-a, .9, .9, "a7acab", bottom=False)
    for y in (-4.6,-1.8):
        m.box(-17.6, y, ROOF+.12, 4.2, 1.4, 1, "bfc3c1", bottom=False)


def build(m):
    podium(m)
    garden(m)
    tower(m)
    roof(m)
