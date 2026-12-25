"""National University Hospital Main Building, Singapore.

A low 1985 teaching hospital: linked precast ranges with courts between them,
taller ward ranges uphill to the west and a white panelled front to the east.
"""
from art import glass, lit, metal, standing_seam, warm, window

ANGLE = .7

# Ground outlines. One solid per range, meeting at shared edges.
FRONT_LOW = [(51, -37.3), (105, -37.3), (105, -13), (89.5, -13), (89.5, -16.7), (51, -16.7)]
FRONT_HIGH = [(89.5, -13), (105, -13), (105, 41.5), (93.5, 41.5), (93.5, 35.2),
              (72.1, 35.2), (72.1, 14), (89.5, 14)]
HALL = [(43.6, -5.8), (89.5, -5.8), (89.5, 13.9), (43.6, 13.9)]
SOUTH = [(-13, -33.2), (2.8, -33.2), (2.8, -37.1), (21.3, -37.1), (21.3, -33.2),
         (51, -33.2), (51, -16.2), (27.8, -16.2), (27.8, 4.8), (-13, 4.8)]
CENTRE = [(3.8, 16.3), (62.8, 16.3), (62.8, 33.5), (16.3, 33.5), (16.3, 35.3), (3.8, 35.3)]
ANNEX = [(-28.3, -8), (-13, -8), (-13, 16.2), (-19.6, 16.2), (-19.6, 13.6), (-28.3, 13.6)]
NORTH = [(16.3, 43), (32.5, 43), (32.5, 83.5), (16.3, 83.5)]
NORTH_STEP = [(32.5, 43), (41, 43), (41, 59.9), (32.5, 59.9)]
NORTH_WEST = [(-13.2, 45), (3.7, 45), (3.7, 83.4), (-43.6, 83.4), (-43.6, 65.6),
              (-26.3, 65.6), (-26.3, 71.3), (-13.2, 71.3)]
WARD_NORTH = [(-122.6, 18), (-86.2, 18), (-86.2, -7.7), (-63.9, -7.7), (-63.9, 18),
              (-13.6, 18), (-13.6, 33.8), (-18.1, 33.8), (-18.1, 42.6), (-122.6, 42.6)]
WARD_WEST = [(-128, -32.5), (-95.4, -32.5), (-95.4, -8.8), (-124.6, -8.8), (-124.6, -27), (-128, -27)]
WARD_MID = [(-82.7, -62.1), (-66.1, -62.1), (-66.1, -31.7), (-82.7, -31.7)]
WARD_CROSS = [(-100.8, -82), (-53, -82), (-53, -62.1), (-98.8, -62.1), (-98.8, -68.5), (-100.8, -68.5)]
WARD_SOUTH = [(-85.6, -115.4), (-69.5, -115.4), (-69.5, -82), (-85.6, -82)]
LINKS = [[(-82.7, -31.7), (-66.1, -31.7), (-66.1, -7.7), (-82.7, -7.7)],
         [(-95.4, -25), (-82.7, -25), (-82.7, -14), (-95.4, -14)],
         [(-13.6, 20), (3.8, 20), (3.8, 31), (-13.6, 31)],
         [(3.8, 35.3), (16.3, 35.3), (16.3, 45), (3.8, 45)],
         [(16.3, 33.5), (26, 33.5), (26, 43), (16.3, 43)],
         [(3.8, 4.8), (22, 4.8), (22, 16.3), (3.8, 16.3)],
         [(27.8, -5.8), (43.6, -5.8), (43.6, 4.8), (27.8, 4.8)]]
CANOPY = [(105, -17), (127.5, -17), (121.7, 13.2), (111, 29), (105, 30)]
WALK = [(105.4, -31.5), (129, -31.5), (129, -17.4), (118, -17.4), (118, -26.5), (105.4, -26.5)]
AMBULANCE = [(-9.7, 83.9), (17.7, 83.9), (17.7, 92.3), (-9.7, 92.3)]

GROUND = [(-101.9, -83), (-86.7, -83), (-86.7, -116.5), (-68.4, -116.5), (-68.4, -83), (-52, -83),
          (-52, -61), (-65, -61), (-65, -9), (-14, -9), (-14, -38.4), (105.6, -38.4), (105.6, -32),
          (129.4, -32), (129.4, -17), (127.9, -16.8), (122.1, 13.4), (111.3, 29.4), (105.6, 30.4), (105.6, 42.2),
          (42.1, 42.2), (42.1, 61), (33.6, 61), (33.6, 84.1),
          (18.1, 84.1), (18.1, 92.7), (-10.1, 92.7), (-10.1, 84.1), (-44.7, 84.1), (-44.7, 64.5), (-14.3, 64.5), (-14.3, 43.7),
          (-123.7, 43.7), (-123.7, 17), (-87.2, 17), (-87.2, -7.7), (-129.1, -7.7), (-129.1, -33.6),
          (-83.8, -33.6), (-83.8, -61), (-101.9, -61)]

PLACE = dict(name="National University Hospital Main Building", at=[103.78316, 1.29443], angle=ANGLE,
             group="attraction", view=[4, -8, 8, 17.35, 54, 238], detail=150,
             replace=[FRONT_LOW, FRONT_HIGH, HALL, SOUTH, CENTRE, ANNEX, NORTH, NORTH_STEP,
                      NORTH_WEST, WARD_NORTH, WARD_WEST, WARD_MID, WARD_CROSS, WARD_SOUTH, *LINKS,
                      CANOPY, WALK, AMBULANCE],
             lot=dict(ground=GROUND, surface="plaza"))

PANEL, SEAM, PIER = "e3e6e6", "b4babc", "d6dada"
CAST, BAND, FIN = "cfccc3", "dddad2", "bebab0"
ROOF, PALE, LOUVRE = "a9a69e", "e6e8e6", "55575a"
RED, SLATE, STEEL = "7d2430", standing_seam("a3a9ad"), metal("b7bec1")
PANE = glass("36424b")
GLOW = [window("e7c088"), window("d9d6bd"), warm("e0b67c")]


def occupied(k, floor, i):
    """One stable choice of lit rooms, shared by both detail levels."""
    v = (k*73+floor*151+i*97+i*i*31+k*floor*17) % 101
    return GLOW[v % 3] if v < 19 else None


def inside(ring, x, y):
    hit = False
    for (p, q), (r, s) in zip(ring, ring[1:]+ring[:1]):
        if (q > y) != (s > y) and x < (r-p)*(y-q)/(s-q)+p:
            hit = not hit
    return hit


def covered(ring, x, y):
    """Height of a neighbouring range standing against this point."""
    return max([top for r, top in HEIGHTS if r is not ring and inside(r, x, y)], default=0)


def facade(m, ring, key, floors, pitch, cast, solid=()):
    """Ribbon windows between piers on every bay that stands free of a neighbour."""
    for n, w in enumerate(m.walls(ring)):
        k = key*16+n
        if w.length < 6 or n in solid:
            continue
        bays = max(1, round(w.length/7.2))
        step = w.length/bays
        base = [max(covered(ring, *w.xy((i+t)*step, .6)) for t in (.15, .5, .85)) for i in range(bays)]
        for f in range(floors):
            z = f*pitch+(1.55 if cast else 2.1)
            h = 1.75 if cast else 1.35
            free = [i for i in range(bays) if base[i] < z]
            if not m.detail:
                # Join neighbouring dark bays into one ribbon.
                start = None
                for i in range(bays+1):
                    if i in free and start is None:
                        start = i
                    elif i not in free and start is not None:
                        w.panel((start+i)*step/2, z, (i-start)*step-1.1, h, PANE, .06)
                        start = None
            for i in free:
                s = (i+.5)*step
                if m.detail:
                    w.panel(s, z, step-1.1, h, PANE, .06)
                paint = occupied(k, f, i)
                if paint:
                    side = (-1, 1)[(k+f+i) % 2]
                    w.panel(s+side*step*.2, z+.12, step*.34, h-.24, paint, .11)
                if m.detail and cast:
                    # Sloping precast hood, seen as a light band above the glass.
                    w.panel(s, z+h+.12, step-1.1, .8, BAND, .3)
        if m.detail:
            for i in range(bays+1):
                s = min(max(i*step, .45), w.length-.45)
                foot, top = max(base[max(i-1, 0)], base[min(i, bays-1)]), floors*pitch
                if foot > top-1:
                    continue
                a, b, out = s-.4, s+.4, .5 if cast else .28
                paint = FIN if cast else PIER
                m.quad(w.pt(a, foot, out), w.pt(b, foot, out), w.pt(b, top, out), w.pt(a, top, out), paint)
                m.quad(w.pt(a, foot, 0), w.pt(a, foot, out), w.pt(a, top, out), w.pt(a, top, 0), paint)
                m.quad(w.pt(b, foot, out), w.pt(b, foot, 0), w.pt(b, top, 0), w.pt(b, top, out), paint)


def block(m, ring, key, floors, pitch, top, cast=True, roof=ROOF, solid=()):
    m.prism(ring, 0, top, CAST if cast else PANEL, cap=False)
    m.cap(ring, top-.7 if m.detail else top, roof)
    if m.detail:
        # The parapet stands just above the roof, with its inner face visible.
        for w in m.walls(ring):
            m.quad(w.pt(w.length, top-.7), w.pt(0, top-.7), w.pt(0, top), w.pt(w.length, top), BAND)
    facade(m, ring, key, floors, pitch, cast, solid)


def plant(m, x0, y0, x1, y1, z, h, bays=True):
    """Set-back plant floor: dark louvres beneath a deep white band."""
    x, y, w, d = (x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0
    m.box(x, y, z, w-1.4, d-1.4, h*.58, LOUVRE, top=False, bottom=False)
    m.box(x, y, z+h*.58, w, d, h*.42, BAND, top=ROOF)
    if m.detail and bays:
        n = max(2, round(w/5))
        for i in range(n+1):
            for side in (y0+.35, y1-.35):
                m.box(x0+.3+i*(w-.6)/n, side, z, .35, .7, h*.58, BAND, top=False, bottom=False)


def stair(m, x, y, z, h, w=8, d=6.5):
    """Concrete lift and stair head with cut corners."""
    a, b, c = w/2, d/2, 1.7
    ring = [(x-a+c, y-b), (x+a-c, y-b), (x+a, y-b+c), (x+a, y+b-c),
            (x+a-c, y+b), (x-a+c, y+b), (x-a, y+b-c), (x-a, y-b+c)]
    m.prism(ring, z, z+h, "c3c0b7", cap=ROOF)


def unit(m, x, y, z, w=5, d=3, h=1.9):
    m.box(x, y, z, w, d, h, STEEL, bottom=False)
    if m.detail:
        for s in (-.25, .25):
            m.column(x+s*w, y, z+h, min(w, d)*.27, .3, LOUVRE, 8)


def flue(m, x, y, z, h):
    m.column(x, y, z, .45, h, STEEL, 8 if m.detail else 5)
    if m.detail:
        m.column(x, y, z+h-.7, .68, .5, STEEL, 8)


HEIGHTS = [(FRONT_LOW, 18), (FRONT_HIGH, 20.4), (HALL, 13.6), (SOUTH, 13.8), (CENTRE, 13.8),
           (ANNEX, 13.8), (NORTH, 14.4), (NORTH_STEP, 9.6), (NORTH_WEST, 14.4), (WARD_NORTH, 27),
           (WARD_WEST, 27), (WARD_MID, 22.7), (WARD_CROSS, 27), (WARD_SOUTH, 22.7),
           *((r, 9.4) for r in LINKS)]


def build(m):
    # White panelled front, with the taller parapet to the north.
    block(m, FRONT_LOW, 1, 3, 4.4, 18, cast=False, roof=PALE)
    block(m, FRONT_HIGH, 2, 3, 4.4, 20.4, cast=False, roof=PALE)
    block(m, HALL, 3, 2, 4.4, 13.6, cast=False, roof="f0f1ee")
    # Three-storey precast ranges with plant above.
    block(m, SOUTH, 4, 3, 4.4, 13.8)
    block(m, CENTRE, 5, 3, 4.4, 13.8)
    block(m, ANNEX, 6, 3, 4.4, 13.8)
    plant(m, -9, -29.5, 48.5, -20, 13.1, 4.7)
    plant(m, -8.5, -13, 23.5, 1, 13.1, 4.7)
    plant(m, 9, 19.5, 58, 30.5, 13.1, 4.7)
    # Emergency side to the north, mostly blind above the ambulance canopy.
    block(m, NORTH, 7, 3, 4.4, 14.4, cast=False, solid=(2,))
    block(m, NORTH_STEP, 8, 2, 4.4, 9.6, cast=False, roof=PALE)
    block(m, NORTH_WEST, 9, 3, 4.4, 14.4, cast=False, solid=(2,))
    # Ward ranges.
    block(m, WARD_NORTH, 10, 6, 4.3, 27)
    block(m, WARD_WEST, 11, 6, 4.3, 27)
    block(m, WARD_MID, 12, 5, 4.3, 22.7)
    block(m, WARD_CROSS, 13, 6, 4.3, 27)
    block(m, WARD_SOUTH, 14, 5, 4.3, 22.7, roof=PALE)
    for i, ring in enumerate(LINKS):
        block(m, ring, 15+i, 2, 4.4, 9.4, roof=PALE if i % 2 else ROOF)

    # Lift heads and plant rooms give the wards their stepped skyline.
    for x0, y0, x1, y1 in ((-112, 25, -88, 36), (-60, 24, -32, 36), (-117, -26, -103, -15), (-92, -78, -62, -67)):
        plant(m, x0, y0, x1, y1, 26.3, 3.9)
    for x, y in ((-75, 30), (-75, -2), (-99.5, -20), (-58, -72)):
        stair(m, x, y, 26.3, 5.2)
    for x, y, w in ((-74.4, -46, 8), (-80.8, -99, 6.4)):
        stair(m, x, y, 22, 4.2, w)
    for x, y, z in ((60, -23, 17.3), (71, -23, 17.3), (82, -23, 17.3), (97, 4, 19.7), (97, 14, 19.7),
                    (82, 25, 19.7), (54, 5, 12.9), (64, 5, 12.9), (24, 53, 13.7), (24, 67, 13.7),
                    (-4, 56, 13.7), (-28, 77, 13.7), (-22, 5, 13.1), (-81, -109, 22), (-74.4, -36.5, 22)):
        unit(m, x, y, z)
    for x, y, z, h in ((34, -31.4, 13.1, 6.8), (43, -31.4, 13.1, 6), (6, -31.4, 13.1, 6),
                       (-98, 22, 26.3, 5.4), (-46, 21, 26.3, 5.4), (-107, -29, 26.3, 5)):
        flue(m, x, y, z, h)

    # Panel joints and one blank red plaque on the east front.
    east = m.wall((105, -37.3), (105, 41.5))
    if m.detail:
        for z in (15.2, 16.7):
            east.panel(39.4, z, 78.6, .07, SEAM, .05)
        for z in (18.2, 19.4):
            east.panel(51.6, z, 54, .07, SEAM, .05)
        for i in range(27):
            east.panel(1.5+i*2.95, (13.7, 15.2)[i % 2], .1, 1.5, "4a5054" if i % 5 == 0 else SEAM, .055)
        south = m.wall((51, -37.3), (105, -37.3))
        for z in (15.2, 16.7):
            south.panel(27, z, 53.6, .07, SEAM, .05)
        for i in range(18):
            south.panel(1.5+i*3, (13.7, 15.2)[i % 2], .1, 1.5, "4a5054" if i % 5 == 0 else SEAM, .055)
        north = m.wall((3.7, 83.4), (-43.6, 83.4))
        for z in (6.6, 8.5, 10.4, 12.3):
            north.panel(23.6, z, 47, .07, SEAM, .05)
    east.panel(68, 16.2, 2.1, 2.6, "b5533c", .09)

    # Folded red entrance roof, its big raking pier and the covered walk to the station.
    m.prism(CANOPY, 5.3, 7.3, RED, cap=SLATE, bottom=True)
    m.prism([(121.4, -16.6), (127, -16.6), (126, -10.6), (122, -10.6)], 0, 5.3, RED, cap=False,
            roof=[(118, -16.8), (127.3, -16.8), (126, -9), (118, -9)])
    m.prism(WALK, 3.5, 4.1, "c9cdce", cap=SLATE, bottom=True)
    for x, y in ((119.6, 9), (112, 23)):
        for s in (-2.2, 2.2):
            m.beam((x, y, 0), (x-s*.2, y+s, 5.35), .28, "dfe2e2", 6 if m.detail else 4)
    for x, y in ((107, -30.3), (117, -30.3), (127.8, -30.3), (127.8, -18.6)):
        m.box(x, y, 0, .4, .4, 3.5, STEEL, top=False, bottom=False)
    lobby = m.wall((105, -13), (105, 28))
    lobby.panel(20, .4, 34, 3.1, glass("43525a"), .13)
    for i in (1, 4, 5, 8):
        lobby.panel(5+i*3.4, .5, 2.8, 2.8, warm("e8c795"), .19)

    # Ambulance canopy and a low service canopy.
    m.box(4, 88.1, 4.5, 27.4, 8.4, 1, "eceeed", top=PALE)
    for x in (-8.6, 4, 16.6):
        m.box(x, 91.5, 0, 1.1, 1.1, 4.5, "e2e4e3", top=False, bottom=False)
    m.box(68.7, 37.2, 3.6, 49.4, 3.6, .5, "d8dbda", top=PALE)
    for i in range(6):
        m.box(46+i*9, 38.5, 0, .4, .4, 3.6, STEEL, top=False, bottom=False)

    # Planting in the inner courts.
    for x, y, h in ((54, -11.3, 7), (66, -11, 8), (79, -11.4, 7), (30, 10.5, 6.5), (37, 10, 7.5)):
        m.tree(x, y, 0, h)
