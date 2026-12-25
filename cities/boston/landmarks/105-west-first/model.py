"""105 West First Street. Five laboratory floors wrapped in glass and folded
blue terracotta float over a recessed lobby and a board-marked concrete podium.
Local +X runs along West First Street, +Y towards it. Z=0 is map ground.
"""
from math import hypot
from art import glass, window, metal, ceramic, washed, standing_seam
from details import cafe, shrub

PLACE = dict(name="105 West First", at=[-71.0530767, 42.3429124], angle=-17.1,
             group="building", view=[3, 0, 15, 18.05, 61, 298], detail=90,
             replace=[[0, 0, 12, 12]], clear=[[-32.35, -31.7, 3, 2.4]])

# Slab edges and levels from the April 2021 lidar, relative to map ground.
TOWER = [(-29.4, -28.9), (23.7, -28.9), (38.7, 7.1), (26.4, 25.8), (-29.4, 25.8)]
PIERS = [15, 11, 6, 16, 16]
LEVELS = [9.05, 14.1, 18.6, 23.0, 27.6]
ROOF, TOP = 32.1, 33.8
DECK, SCREEN, PEAK = 37.5, 38.2, 39.9
LOBBY = [(-27, -26.6), (21.8, -26.6), (35.4, 6.2), (24.8, 22.6), (-9, 22.6), (-9, 19.5), (-27, 19.5)]

PANES = [glass("7199bd"), glass("83a9c8"), glass("6489ae")]
UPPER = glass("6c92b5")
ROOM = window("8dadc6")
SMOOTH = ceramic("34517f")
RIBBED = ceramic("4f74a5")
LINE = "263a55"
FASCIA = metal("d5dade")
WOOD = washed("c18a55")
CONCRETE = "bdb8ad"
BOARD = "aaa59b"
STEEL = "555d63"
DOOR = "464e55"
MEMBRANE = "cdd1d1"
CORRUGATED = standing_seam("a3afb8")
UNIT = metal("bcc6cc")
DARK = "3c474f"


def inset(ring, d):
    """Parallel offset of a convex counterclockwise outline."""
    out = []
    for i, b in enumerate(ring):
        a, c = ring[i-1], ring[(i+1) % len(ring)]
        u = ((b[0]-a[0]), (b[1]-a[1]))
        v = ((c[0]-b[0]), (c[1]-b[1]))
        lu, lv = hypot(*u), hypot(*v)
        n, k = (-u[1]/lu, u[0]/lu), (-v[1]/lv, v[0]/lv)
        s = d/(1+n[0]*k[0]+n[1]*k[1])
        out.append((b[0]+s*(n[0]+k[0]), b[1]+s*(n[1]+k[1])))
    return out


def occupied(side, floor, bay):
    # Pairs of bays read as rooms. The third and fourth levels are busier.
    share = (17, 34, 38, 14, 23)[floor]
    return (side*41+floor*67+(bay//2)*59+(bay//2)**2*23) % 100 < share


def facade(m):
    for side, w in enumerate(m.walls(TOWER)):
        count = PIERS[side]
        pitch = w.length/(count+.62)
        start = pitch*.81
        half = .62
        centres = [start+pitch*i for i in range(count)]
        cuts = [0]+[s for c in centres for s in (c-half, c+half)]+[w.length]
        for f, low in enumerate(LEVELS):
            last = f == 4
            high = ROOF-1.35 if last else LEVELS[f+1]
            crown = TOP if last else high
            for i in range(count+1):
                a, b = cuts[2*i], cuts[2*i+1]
                mid, wide = (a+b)/2, b-a
                if occupied(side, f, i):
                    sill = low+(.15 if last else 1.0)
                    w.panel(mid, low, wide, sill-low, UPPER, 0)
                    w.panel(mid, sill, wide, high-sill, ROOM, 0)
                else:
                    w.panel(mid, low, wide, high-low, PANES[(i*7+f*5+side*3) % 11 % 3], 0)
                if last:
                    w.panel(mid, high, wide, TOP-high, UPPER, 0)
            # Every pier folds inward. The crease swings from side to side.
            for i, c in enumerate(centres):
                lo, hi = (-.34, .34) if f % 2 else (.34, -.34)
                p, q = w.pt(c+lo, low, -.42), w.pt(c+hi, crown, -.42)
                m.quad(w.pt(c-half, low), p, q, w.pt(c-half, crown), SMOOTH)
                m.quad(p, w.pt(c+half, low), w.pt(c+half, crown), q, RIBBED)
        if m.detail:
            for z in LEVELS[1:]+[ROOF-1.35]:
                for i in range(count+1):
                    a, b = cuts[2*i], cuts[2*i+1]
                    w.panel((a+b)/2, z-.06, b-a, .12, LINE, .025)
            for s in cuts[1:-1]:
                w.panel(s, LEVELS[0], .075, TOP-LEVELS[0], LINE, .03)
    # Pale metal edge and timber soffit under the floating volume.
    edge = inset(TOWER, -.14)
    m.sides(edge, 8.55, edge, 9.05, FASCIA)
    m.cap(edge, 9.05, FASCIA)
    m.cap(edge[::-1], 8.55, WOOD)
    # Coping and the inside of the parapet.
    inner = inset(TOWER, .55)
    m.cap(TOWER, TOP, FASCIA, holes=[inner[::-1]])
    m.sides(inner[::-1], ROOF, inner[::-1], TOP, "c6cccf")
    m.cap(inner, ROOF, MEMBRANE)


def lobby(m):
    for side, w in enumerate(m.walls(LOBBY)):
        n = max(1, round(w.length/3.35))
        step = w.length/n
        above = side in (2, 3, 4)       # The podium hides the ground floor here.
        for i in range(n):
            s = (i+.5)*step
            on = (i*37+side*53+i*i*11) % 100
            if not above:
                w.panel(s, -1.6, step, 2.2, CONCRETE, 0)
                w.panel(s, .6, step, 3.9, window("836f56") if on < 42 else glass("435460"), 0)
                w.panel(s, 4.5, step, .65, STEEL, 0)
            w.panel(s, 5.15, step, 3.42, window("8c795f") if 25 < on < 62 else glass("4c5f6b"), 0)
        if m.detail:
            for i in range(n*2+1):
                w.panel(min(w.length-.05, max(.05, i*step/2)), 5.15 if above else .6, .07, 3.42 if above else 7.97, LINE, .03)
    # Perimeter columns outside the glass on the rail side.
    a, b = TOWER[1], TOWER[2]
    for i in range(4):
        t = .1+.235*i
        m.box(a[0]+(b[0]-a[0])*t-1.3, a[1]+(b[1]-a[1])*t+.54, -1.5, .5, .5, 10.05, "d9dcda", 1.176, top=False, bottom=False)


def podium(m):
    ring = [(-9, 22.6), (24.8, 22.6), (35.4, 6.2), (37.7, 5.5), (46, 25.5), (-9.2, 25.5)]
    m.prism(ring, -1.8, 5.9, CONCRETE, cap="6f7f52")
    north = m.wall(ring[4], ring[5])
    east = m.wall(ring[3], ring[4])
    for w in (north, east):
        w.box(w.length/2, 5.9, w.length, .4, .5, CONCRETE, -.2)
    # Leaning end of the street wall and the ramped wall beside the bypass.
    for y, sign in ((25.5, 1), (25.1, -1)):
        p = [(-9.2, y, 6.4), (-11.1, y, -1.8), (-9.2, y, -1.8)]
        m.tri(*(p if sign < 0 else p[::-1]), CONCRETE)
    m.quad((-9.2, 25.5, 6.4), (-9.2, 25.1, 6.4), (-11.1, 25.1, -1.8), (-11.1, 25.5, -1.8), CONCRETE)
    p, q = (37.7, 5.5), (28.4, -16.8)
    for d, flip in ((0, False), (-.45, True)):
        v = [(q[0]+d, q[1], -1.8), (p[0]+d, p[1], -1.8), (p[0]+d, p[1], 6.4), (q[0]+d, q[1], .7)]
        m.quad(*(v[::-1] if flip else v), CONCRETE)
    m.quad((q[0]-.45, q[1], .7), (*q, .7), (*p, 6.4), (p[0]-.45, p[1], 6.4), BOARD)
    m.quad((q[0]-.45, q[1], -1.8), (*q, -1.8), (*q, .7), (q[0]-.45, q[1], .7), CONCRETE)
    # Loading entrance, then a run of grey service doors.
    north.panel(9.6, -1.5, 9.2, 5.9, "20272c", .04)
    north.panel(29.3, -1.5, 30.2, 5.9, STEEL, .04)
    if m.detail:
        for s, width in ((17.2, 3.4), (21.1, 3.4), (28.4, 4.6), (35.2, 4.4), (40.1, 4.4)):
            north.panel(s, -1.4, width, 5.1, DOOR, .08)
        for i in range(1, 9):
            north.panel(14.2+i*3.355, -1.5, .07, 5.9, "343b40", .11)
        for i in range(21):
            north.panel(.5+i*2.7, 4.5, .06, 1.85, BOARD, .03)
        for i in range(4):
            north.panel(45.6+i*2.6, -1.5, .06, 5.95, BOARD, .035)
        for s in (17, 24, 31, 38):
            m.light(*north.xy(s, 1.1), 3.1, 5.2, "ffc985", True)
    # Terrace paving and planted edge at the open corner.
    terrace = [(35.4, 6.4), (37.6, 7.2), (40.8, 12.4), (40.6, 17.4), (36.6, 21.4), (28, 23.4), (25.4, 22.6)]
    m.prism(terrace, 5.9, 6.0, "b98867")
    if m.detail:
        for a, b in zip(terrace[1:], terrace[2:-1]):
            m.beam((*a, 6.28), (*b, 6.28), .27, "8c5b45", 4)
        for i, p in enumerate(((36.4, 11.2), (37.4, 15.4), (33.4, 18.6), (30.2, 20.8))):
            cafe(m, *p, 6.0, None, i)
        for x, y in ((42.3, 19.4), (43.4, 23.2), (39.4, 23.6), (34.4, 24.3), (18, 24.2), (9, 24.2), (0, 24.2)):
            shrub(m, x, y, 5.9, .55, "65824d", 6)
    for x, y, h in ((42.2, 16.4, 5.6), (41.4, 21.4, 6.2), (37.4, 23.8, 5.3), (32, 24.4, 3.4)):
        m.tree(x, y, 5.9, h, "Honeylocust")


def entrance(m):
    """The low lobby wing beside the neighbor, with a terrace on its roof."""
    wing = [(-35.1, -23.6), (-29.4, -23.6), (-29.4, 20.4), (-35.1, 20.4)]
    m.prism(wing, -1.6, 8.55, CORRUGATED, cap=False)
    south, north = m.wall(wing[0], wing[1]), m.wall(wing[2], wing[3])
    for w in (south, north):
        w.panel(2.85, .2, 5.3, 3.9, window("8d7555"), .04)
        w.panel(2.85, 4.3, 5.3, 4.1, glass("4c5f6b"), .04)
        if m.detail:
            for i in range(4):
                w.panel(.25+i*1.73, .2, .08, 8.2, LINE, .08)
    m.box(-32.32, -2.4, 8.55, 5.56, 58.6, .85, FASCIA, top="b08064", bottom=False)
    m.quad((-35.1, 26.9, 8.55), (-29.54, 26.9, 8.55), (-29.54, -31.7, 8.55), (-35.1, -31.7, 8.55), WOOD)
    # Timber-lined outer cheeks shelter both doors.
    for y, d in ((-27.65, 8.1), (23.65, 6.5)):
        m.box(-34.9, y, -1.4, .4, d, 9.95, "b58559", top=False, bottom=False)
    m.box(-34.95, -2.4, 9.4, .14, 58.2, 1.05, UNIT, bottom=False)
    for y in (-31.5, 26.7):
        m.box(-32.3, y, 9.4, 5.3, .14, 1.05, UNIT, bottom=False)


def rooftop(m):
    south = [(-23.5, -23), (18.9, -23), (29.4, 2.6), (22.2, 8.5), (-23.5, 8.5)]
    m.prism(south, ROOF, SCREEN, CORRUGATED, cap=False)
    well = inset(south, .3)
    m.cap(south, SCREEN, FASCIA, holes=[well[::-1]])
    m.sides(well[::-1], DECK, well[::-1], SCREEN, "bfc6c8")
    m.cap(well, DECK, MEMBRANE)
    for x, width in ((-13.75, 19.5), (12.7, 19)):
        ring = [(x-width/2, 8.5), (x+width/2, 8.5), (x+width/2, 19.6), (x-width/2, 19.6)]
        m.prism(ring, ROOF, SCREEN, CORRUGATED, cap="dcdedc")
        m.box(x, 20.45, ROOF, 9, 1.7, 1.25, UNIT, bottom=False)
        if m.detail:
            for i in range(9):
                m.box(x-4+i, 20.45, ROOF+1.25, .35, 1.5, .1, DARK, bottom=False)
    m.box(-.4, 13, ROOF, 7.2, 9, 2.4, "aab2b5", bottom=False)
    # Pitched air handlers, cooling towers and exhaust stacks.
    for x in (-8.8, 15.7):
        ring = [(x-2.3, -11), (x+2.3, -11), (x+2.3, 1.6), (x-2.3, 1.6)]
        m.prism(ring, DECK, DECK+1.75, UNIT, cap=standing_seam("9ba7ae"))
        for i in range(5):
            y = -9.3+i*2.2
            m.column(x-4.2, y, DECK, .42, 1.95, UNIT, 8 if m.detail else 5, cap=DARK)
            if m.detail:
                m.beam((x-4.2, y, DECK+.8), (x-2.3, y, DECK+.8), .3, UNIT, 5)
    m.box(1.7, -4.7, DECK, 5.6, 10.8, 1.95, CORRUGATED, top="aab5bb", bottom=False)
    for i in range(3):
        y = -8.2+i*3.5
        m.column(1.7, y, DECK+1.95, 1.48, PEAK-.06-DECK-1.95, "d5d9d8", 16 if m.detail else 8, cap="333d44")
        if m.detail:
            m.box(1.7, y, PEAK-.06, 2.6, .28, .06, UNIT, .6, bottom=False)
            m.box(1.7, y, PEAK-.06, .28, 2.6, .05, UNIT, .6, bottom=False)
    for x, y, a, b, h in ((-6, -18, 5.6, 3.2, 1.6), (4.2, -15, 6.2, 3.4, 1.9), (6, -19.6, 3, 1.8, 1.1), (21.4, -3.4, 2.8, 7.2, 1.2)):
        m.box(x, y, DECK, a, b, h, UNIT, bottom=False)
    # Pipe bridge between the open equipment deck and north rooms.
    m.box(1, 5.7, DECK+.55, 45, 1.7, .4, "97a5ad")
    if m.detail:
        for dy in (-.55, 0, .55):
            m.beam((-21, 5.7+dy, DECK+1.2), (23, 5.7+dy, DECK+1.2), .2, "d7dcdc", 5)
        for i in range(8):
            m.box(-20+i*6, 5.7, DECK, .25, 1.5, .55, DARK, top=False, bottom=False)
    # Blank sign box at the northwest corner. No lettering or logo.
    m.box(-27.7, 26.35, 30.5, 2.9, 1.0, 3.2, "4e5962", top=UNIT)


def build(m):
    facade(m)
    lobby(m)
    podium(m)
    entrance(m)
    rooftop(m)
    if m.detail:
        for x in (-22, -11, 0, 11, 20):
            m.light(x, -27.8, 6.6, 7, "ffbd76")
        for y in (-28, 23):
            m.light(-32.3, y, 6.4, 7, "ffbd76")
