"""St. Botolph Apartments, 70 St. Botolph Street. Eight storeys of brown brick
cut by continuous stucco window strips, with folded bays toward the street.
+X runs along the slab toward Garrison Street, +Y faces St. Botolph Street.
"""
from art import brick, glass, warm, metal, lit

# The survey walls that bound the Follen Street patio.
GARDEN = [((-36.7, 8.3), (-36.7, -9.45)), ((-30.3, 8.3), (-36.45, 8.3)),
          ((-36.3, -16.2), (-19.2, -16.1)), ((-19.2, -16.1), (-15.6, -14.0)),
          ((-15.6, -14.0), (-13.2, -10.9)), ((-13.2, -10.9), (-12.1, -7.9))]

PLACE = dict(name="St. Botolph Apartments", at=[-71.0797331, 42.3455389], angle=47.58,
             group="building", view=[0, 0, 12, 18.6, 57, 68], detail=54,
             replace=[[0, 0, 50, 12]])

BRICK = brick("87523f")
STUCCO = "8c7d69"
CONCRETE = "beb4a4"
FRAME = "55443c"
PANE = glass("75858e")
ROOM = warm("75858e")
STORE = glass("4a565c")
LOBBY = warm("5d6260")
ROOF = "d3d2cb"
COPING = "5b4c43"
PLASTER = "7b7f62"
IRON = metal("353c40")
LOUVER = metal("9a9d98")
FAN = metal("8d9aa3")
HOOD = "343739"

BASE, FLOOR, TOP = 4.35, 3.0, 26.1
DECK = 25.86
EIGHTH = BASE+6*FLOOR
BAYS = [20.5, 14.95, 9.4, -9.35, -15.0, -20.65]


def outline(notch=False):
    """The surveyed roof edge, with matching folded bays."""
    ring = [(-30.1, -9.5), (-23.2, -9.5), (-23.2, -7.98), (-6.9, -7.98), (-6.9, -8.54),
            (7, -8.54), (7, -7.68), (23.28, -7.68), (23.28, -9.08), (30.18, -9.08),
            (30.18, 8.93), (23.28, 8.93), (23.28, 7.84)]
    for x in BAYS[:3]:
        ring += [(x+1.65, 7.84), (x, 8.62), (x-1.65, 7.84)]
    ring += [(6.8, 7.84), (6.8, 8.88)]
    if notch:
        ring += [(6.55, 8.88), (6.55, 6.8), (1.35, 6.8), (1.35, 8.88)]
    ring += [(-6.9, 8.88), (-6.9, 7.62)]
    for x in BAYS[3:]:
        ring += [(x+1.65, 7.62), (x, 8.57), (x-1.65, 7.62)]
    return ring + [(-23.2, 7.62), (-23.2, 8.55), (-30.1, 8.55)]


def pick(*key):
    """A stable, uneven pattern shared by both detail levels."""
    n = 2166136261
    for k in key:
        n = ((n ^ (int(k)+97))*16777619) & 0xffffffff
    return (n ^ (n >> 15)) % 100


def opening(m, w, s, z, wide, high, sashes, key):
    """One aluminium window. The room behind lights every sash together."""
    chance = pick(*key)
    w.panel(s, z, wide, high, FRAME, .09)
    w.panel(s, z+.09, wide-.18, high-.18, ROOM if chance < 19 else PANE, .13)
    if not m.detail:
        return
    for i in range(1, sashes):
        w.panel(s+wide*(i/sashes-.5), z, .13, high, FRAME, .16)
    w.panel(s, z+high*.52, wide-.1, .08, FRAME, .16)
    w.box(s, z-.09, wide+.12, .22, .09, FRAME, .11)
    if 35 < chance < 49:
        w.box(s-wide*(.5-.5/sashes), z+.1, .6, .42, .38, "c5c1b6", .27)


def strip(m, w, s, wide, sashes, key, floors=range(7), high=1.5, wide_window=None):
    lo, hi = BASE+floors[0]*FLOOR, BASE+(floors[-1]+1)*FLOOR
    w.panel(s, lo, wide, min(hi, TOP-.36)-lo if floors[-1] < 6 else TOP-.36-lo, STUCCO, .045)
    for f in floors:
        opening(m, w, s, BASE+f*FLOOR+.92, wide_window or wide-.06, high, sashes, (*key, f))


def facades(m):
    # Studio Place, southeast. Three pairs of bedrooms on either wing.
    for n, (a, b) in enumerate([((-23.2, -7.98), (-6.9, -7.98)), ((7, -7.68), (23.28, -7.68))]):
        w = m.wall(a, b)
        for i in range(6):
            s = w.length*((i//2+.5)/3)+(-1.18 if i % 2 == 0 else 1.18)
            strip(m, w, s, 1.25, 1, (3+n, i))
    w = m.wall((-6.9, -8.54), (7, -8.54))
    for i, (s, wide) in enumerate([(2.15, 1.9), (5.4, 1.25), (8.5, 1.25), (11.75, 1.9)]):
        strip(m, w, s, wide, 2 if wide > 1.5 else 1, (7, i))
    # Each projecting end block has a broader living room strip.
    for i, (a, b) in enumerate([((-30.1, -9.5), (-23.2, -9.5)), ((23.28, -9.08), (30.18, -9.08)),
                                ((30.18, 8.93), (23.28, 8.93)), ((-23.2, 8.55), (-30.1, 8.55))]):
        w = m.wall(a, b)
        strip(m, w, w.length/2, 2.5, 2, (11, i))
    # Nearly blank gables with three narrow corridors of windows.
    for i, (a, b) in enumerate([((30.18, -9.08), (30.18, 8.93)), ((-30.1, 8.55), (-30.1, -9.5))]):
        w = m.wall(a, b)
        for j, t in enumerate([.16, .5, .84]):
            strip(m, w, w.length*t, 1.3, 1, (17+i, j))
    # St. Botolph Street. Two canted windows meet at the nose of every bay.
    for i, x in enumerate(BAYS):
        y, out = (7.84, 8.62) if i < 3 else (7.62, 8.57)
        for j, (a, b) in enumerate([((x+1.65, y), (x, out)), ((x, out), (x-1.65, y))]):
            w = m.wall(a, b)
            strip(m, w, w.length/2, w.length+.05, 1, (23+i, j), high=1.75, wide_window=1.62)
    w = m.wall((6.8, 8.88), (-6.9, 8.88))
    strip(m, w, 8.6, 1.9, 2, (31, 0))
    strip(m, w, 11.7, 1.25, 1, (31, 1))
    # Common rooms over the entrance form one broad horizontal stack.
    w.panel(2.85, BASE, 5.2, EIGHTH-BASE, STUCCO, .045)
    for f in range(6):
        for j in range(3):
            opening(m, w, 1.12+j*1.73, BASE+f*FLOOR+.92, 1.62, 1.5, 2, (37, f, j))


def balcony(m):
    # The eighth floor lounge opens through the street front.
    front = m.wall((6.55, 8.88), (1.35, 8.88))
    front.box(2.6, EIGHTH, 5.2, .18, 1.02, STUCCO, -.1)
    back = m.wall((6.55, 6.8), (1.35, 6.8))
    back.panel(2.6, EIGHTH+.02, 5.2, DECK-EIGHTH, PLASTER, .03)
    back.panel(1.8, EIGHTH+.08, 2.7, 2.25, ROOM, .08)
    if m.detail:
        for s in (.45, 1.8, 3.15):
            back.panel(s, EIGHTH+.08, .1, 2.25, FRAME, .12)
        m.beam((1.4, 8.93, EIGHTH+1.3), (6.5, 8.93, EIGHTH+1.3), .035, LOUVER, 4)
        for i in range(5):
            m.beam((1.5+i*1.22, 8.93, EIGHTH+1), (1.5+i*1.22, 8.93, EIGHTH+1.3), .025, LOUVER, 3)


def ground(m):
    # Brick infill sits behind the exposed frame. The Follen bay is open below.
    core = [(-23.2, -7.55), (-6.9, -7.55), (-6.9, -8.1), (7, -8.1), (7, -7.25),
            (23.28, -7.25), (23.28, -8.65), (29.75, -8.65), (29.75, 8.5), (23.28, 8.5),
            (23.28, 7.35), (6.8, 7.35), (6.8, 6.6), (1.35, 6.6), (1.35, 7.35), (-23.2, 7.35)]
    m.prism(core, -1.4, BASE-.75, BRICK, cap=False)
    # A continuous concrete beam carries the brick and points below the bays.
    m.prism(outline(), BASE-.8, BASE, CONCRETE, cap=False, bottom=True)
    for x in [-23.2, -17.75, -12.25, -6.9, 6.95, 12.2, 17.75, 23.28]:
        m.box(x, 7.42 if x < 0 else 7.6, -1.4, .62, .56, BASE-.6, CONCRETE, top=False, bottom=False)
        m.box(x, -7.68 if x < 0 else -7.42, -1.4, .62, .56, BASE-.6, CONCRETE, top=False, bottom=False)
    for x, y in [(-29.75, 8.2), (-29.75, -9.15), (-29.75, -.4), (29.86, 8.6), (29.86, -8.76),
                 (29.86, 0), (1.05, 8.55), (0, -8.2)]:
        m.box(x, y, -1.4, .62, .62, BASE-.6, CONCRETE, top=False, bottom=False)
    # Street rooms use dark storefronts, with a glazed recessed entrance.
    street = m.wall((23.28, 7.35), (6.8, 7.35))
    for i in range(3):
        s = 2.75+5.5*i
        street.panel(s, .82, 4.4, 2.6, FRAME, .07)
        for j in range(3):
            street.panel(s+(j-1)*1.45, .92, 1.32, 2.4, LOBBY if (i, j) in ((1, 0), (2, 2)) else STORE, .12)
    street = m.wall((1.35, 7.35), (-23.2, 7.35))
    for i, s in enumerate([2.9, 5.95]):
        street.panel(s, .5, 2.7, 2.95, FRAME, .07)
        street.panel(s, .6, 2.5, 2.75, LOBBY if i == 0 else STORE, .12)
    for i, s in enumerate([10.95, 16.4]):
        street.panel(s, .9, 3.5, 2.45, FRAME, .07)
        street.panel(s, 1, 3.3, 2.25, STORE, .12)
    door = m.wall((6.8, 6.6), (1.35, 6.6))
    door.panel(2.72, .02, 5.2, 3.45, FRAME, .05)
    for i in range(4):
        door.panel(.75+i*1.31, .1, 1.18, 3.2, LOBBY if i in (1, 2) else STORE, .1)
    if m.detail:
        door.panel(2.72, 2.35, 5.1, .1, FRAME, .14)
        for i in (-1, 1):
            m.beam((4.08+i*.14, 6.35, .9), (4.08+i*.14, 6.35, 1.5), .025, LOUVER, 4)
    m.box(4.08, 7.75, -.6, 5.3, 2.5, .64, "aaa294")
    m.light(4.08, 7.3, 3.3, 5, "ffc78a")
    # Garrison Street has a storefront near the corner and brick beside parking.
    gable = m.wall((29.75, -8.65), (29.75, 8.5))
    for i in range(4):
        gable.panel(10.3+i*1.72, .82, 1.6, 2.55, FRAME, .07)
        gable.panel(10.3+i*1.72, .92, 1.44, 2.35, STORE, .12)
    # Parking frontage. Small paired windows, a rear door and service louvers.
    for n, (a, b) in enumerate([((-23.2, -7.55), (-6.9, -7.55)), ((7, -7.25), (23.28, -7.25))]):
        w = m.wall(a, b)
        w.panel(w.length/2, -1.4, w.length, 1.75, CONCRETE, .06)
        for i in range(6):
            s = w.length*((i//2+.5)/3)+(-1.18 if i % 2 == 0 else 1.18)
            if n == 1 and i in (2, 3):
                if i == 2:
                    w.panel(s+1.18, 1, 3.8, 2.1, HOOD, .08)
                    for j in range(7 if m.detail else 0):
                        w.panel(s+1.18, 1.15+j*.28, 3.7, .07, LOUVER, .12)
                continue
            opening(m, w, s, 1.55, 1.25, 1.35, 1, (43+n, i))
    w = m.wall((-6.9, -8.1), (7, -8.1))
    w.panel(w.length/2, -1.4, w.length, 1.75, CONCRETE, .06)
    w.panel(4.6, -1.1, 1.55, 4.1, HOOD, .1)
    w.panel(4.6, -1.1, 1.15, 2.2, STORE, .15)
    for s in (9.2, 11.6):
        opening(m, w, s, 1.55, 1.25, 1.35, 1, (47, s*2))
    if m.detail:
        w.panel(4.6, 1.3, 1.15, 1.4, LOBBY, .15)
        w.box(4.6, 3.12, .32, .22, .15, lit("ffd6a0"), .2)
        m.light(-2.3, -8.7, 2.8, 3.2, "ffc78a")


def patio(m):
    for a, b in GARDEN:
        w = m.wall(a, b)
        w.box(w.length/2, -1.3, w.length+.18, .36, 3.2, BRICK)
        w.box(w.length/2, 1.9, w.length+.26, .5, .12, COPING)


def roof(m):
    ring = outline(True)
    m.cap(ring, DECK, ROOF)
    for w in m.walls(ring):
        w.box(w.length/2, DECK-.12, w.length+.08, .3, TOP-DECK+.12, COPING, -.1)
    # Elevator room, at the measured upper roof.
    x, y, wide, deep = 4.0, 4.4, 5.3, 4.8
    m.box(x, y, DECK, wide, deep, 31.27-DECK, PLASTER, top=False, bottom=False)
    m.box(x, y, 31.27, wide+.24, deep+.24, .23, COPING, top=ROOF)
    # Sheet walkway beside two irregular lines of exhaust fans.
    m.box(14.6, -.95, DECK, 22, .75, .06, "7d807e", bottom=False)
    fans = [(9.3, .7), (12.7, .7), (16.2, .8), (19.8, .8), (25.8, 3.0),
            (-3.4, -2.5), (-6.2, 1.5), (-11.1, -1.5), (-15.2, 1.2), (-19.9, -1.6), (-24.6, .7)]
    for a, b in fans:
        m.box(a, b, DECK, .95, .9, .42, "cbc9c0", top=False, bottom=False)
        m.box(a, b, DECK+.42, .92, .87, .78, HOOD, bottom=False)
        if m.detail:
            m.box(a+.95, b, DECK, .62, .7, .35, "a59a8d", bottom=False)
            m.beam((a+.95, b-.28, DECK+.78), (a+.95, b+.28, DECK+.78), .42, FAN, 10)
            m.box(a+1.25, b, DECK+.5, .45, .5, .62, FAN)
    if m.detail:
        for i in range(12):
            a = -27+i*4.7
            if 1 < a < 7.5:
                continue
            m.column(a, -3.7 if i % 2 else 3.2, DECK, .1, .85, "5a4a42", 6)
        side = m.wall((1.35, 2), (6.65, 2))
        end = m.wall((6.65, 2), (6.65, 6.8))
        for w, s, z in ((side, 3.9, 29.55), (end, 2.5, 29.75)):
            w.panel(s, z, .95, .85, LOUVER, .05)
            for j in range(4):
                w.panel(s, z+.1+j*.19, .83, .07, "646966", .08)
        side.panel(1.8, 28.35, .95, 2.05, "8b3e42", .05)
        side.panel(3.6, DECK+.05, .95, 2.05, "aeb7b5", .05)
        # A short steel flight reaches the raised machine room door.
        m.box(3.15, 1.4, 28.2, 1.15, 1.2, .1, IRON)
        for q in (2.65, 3.65):
            m.beam((q, .82, 28.22), (q, -1.55, DECK+.05), .07, IRON, 4)
            m.beam((q, .82, 29.22), (q, -1.55, DECK+1.05), .035, IRON, 4)
            m.beam((q, 1.95, 29.22), (q, .82, 29.22), .035, IRON, 4)
            for y, z in ((.82, 28.22), (-.4, 27.02), (-1.55, DECK+.05)):
                m.beam((q, y, z), (q, y, z+1), .03, IRON, 4)
        for i in range(9):
            t = (i+.5)/9
            m.box(3.15, .82-2.37*t, 28.22-(28.22-DECK)*t, .98, .27, .04, IRON)
    m.beam((5.9, 5.8, 31.5), (5.9, 5.8, 33.4), .035, LOUVER, 4)


def build(m):
    ground(m)
    m.prism(outline(), BASE, EIGHTH, BRICK, cap=False)
    m.cap([(1.35, 6.8), (6.55, 6.8), (6.55, 8.88), (1.35, 8.88)], EIGHTH+.02, "8f938f")
    m.prism(outline(True), EIGHTH, DECK, BRICK, cap=False)
    facades(m)
    balcony(m)
    patio(m)
    roof(m)
