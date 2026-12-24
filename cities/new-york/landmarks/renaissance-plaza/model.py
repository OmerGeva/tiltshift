"""Pale office tower with stepped green corners beside a hotel around an open court."""
from zlib import crc32

from art import circle, glass, lit, metal, rectangle, warm, window

PLACE = dict(name="Brooklyn Renaissance Plaza", at=[-73.9880183, 40.69384917], angle=-2.159,
             group="tower", order=146, detail=84, view=[-4, -6, 52, 17.3, 57, 128],
             anchor=[-5, -25, 137.5], replace=[[-2.15, 1.58, 9, 9]])

PANEL = "dfe3e1"        # tower cladding
HOTEL = "cfcbc1"        # hotel precast
TRIM = "e9e9e3"
SLATE = "8798a6"        # hotel spandrels
RIBBON = glass("4f858c")
GREEN = glass("2f6468")
PALE = glass("5b9298")
ROOF = "8f918e"
PAVER = "c9c0ae"
OFFICE = (warm("558890"), window("5f9096"))

W, E, S, N = -34.4, 25, -47.3, -3.9     # tower limits
LOW, MID, TOP = 105.1, 116.7, 124.4     # corner terraces and main roof
FLOOR, FIRST = 3.74, 7.4


def outside(a, b):
    """An edge on the main tower plane, rather than inside a corner step."""
    return (a[0] == b[0] and a[0] in (W, E)) or (a[1] == b[1] and a[1] in (S, N))


def tier(m, ring, z, top):
    for a, b in zip(ring, ring[1:]+ring[:1]):
        flat = outside(a, b)
        w = m.wall(a, b)
        w.panel(w.length/2, z, w.length, top-z, PANEL if flat else GREEN, 0)
        if not flat and m.detail:
            for k in range(29):
                sill = FIRST+k*FLOOR+.95
                if z < sill and sill+1.95 < top:
                    w.panel(w.length/2, sill, w.length-.3, 1.95, PALE, .05)
        # White coping closes every roof step.
        w.panel(w.length/2, top-.55, w.length, .55, TRIM if flat else GREEN, .1)


def occupied(face, bay, k):
    """Repeatable scattered occupancy. The same rooms are lit at both scales."""
    return crc32(f"{face}/{bay}/{k}".encode()) % 19


def tower_face(m, w, face, cuts, wide, spine, ground):
    """Small corner windows, office ribbons and a full-height central glass spine."""
    a, b, c, d = cuts
    span = (c-b-spine)/2/wide
    bays = [(0, a, LOW, 0), (a, b, MID, 0)]
    bays += [(b+i*span, b+(i+1)*span, MID, 1) for i in range(wide)]
    mid = (b+c)/2
    bays += [(mid+spine/2+i*span, mid+spine/2+(i+1)*span, MID, 1) for i in range(wide)]
    bays += [(c, d, MID, 0), (d, w.length, LOW, 0)]
    for z, top, u, v in ((82.1, LOW-.55, 0, a), (93.3, MID-.55, a, b),
                         (93.3, MID-.55, c, d), (82.1, LOW-.55, d, w.length)):
        w.panel((u+v)/2, z, v-u, top-z, GREEN, .04)
    for j, (u, v, top, office) in enumerate(bays):
        for k in range(29):
            z = FIRST+k*FLOOR+.95
            if z+1.95 > top:
                continue
            u1, v1, _ = ground(u, v, z)
            if v1-u1 < 1.8:
                continue
            green = not office and z > (82 if top == LOW else 93)
            gap = .2 if green else .72
            s, width = (u1+v1)/2, v1-u1-2*gap
            w.panel(s, z, width, 1.95, PALE if green else RIBBON, .08)
            n = occupied(face, j, k)
            if n < 5:
                part = width/2 if office and n > 1 else width
                shift = (width-part)/2*(1 if n % 2 else -1)
                w.panel(s+shift, z+.1, part-.2, 1.75, OFFICE[n == 0], .12)
            if m.detail and office:
                for t in (-1, 0, 1):
                    w.panel(s+t*width/4, z, .13, 1.95, TRIM, .16)
    low = ground(mid-spine/2, mid+spine/2, 0)[2]
    w.panel(mid, low, spine-.3, 115.4-low, GREEN, .08)
    for k in range(29):
        z = FIRST+k*FLOOR+.95
        if z < low:
            continue
        if m.detail:
            w.panel(mid, z, spine-.5, 1.95, PALE, .11)
        n = occupied(face, 9, k)
        if n < 4:
            w.panel(mid+(n-1.5)*spine/5.4, z+.1, spine/3.6, 1.75, OFFICE[n == 0], .14)
    for t in (-1, 0, 1) if m.detail else ():
        w.panel(mid+t*spine/4, low, .17, 115.4-low, TRIM, .18)
    # Double-height openings under the roof line.
    count = 4*wide+2
    step = (c-b)/count
    for i in range(count):
        w.panel(b+(i+.5)*step, 117, step-1.15, 5.5, GREEN, .08)
        if m.detail:
            w.panel(b+(i+.5)*step, 119.6, step-1.15, .3, TRIM, .12)


def tower(m):
    tier(m, [(W, S), (E, S), (E, N), (W, N)], -3.4, LOW)
    second = [(-29, S), (20.2, S), (20.2, -43.5), (E, -43.5), (E, -8.1), (19.9, -8.1),
              (19.9, N), (-29.1, N), (-29.1, -8), (W, -8), (W, -43.2), (-29, -43.2)]
    tier(m, second, LOW, MID)
    main = [(-23.5, S), (14.6, S), (14.6, -43), (19.4, -43), (19.4, -40.4), (E, -40.4),
            (E, -10.9), (18.8, -10.9), (18.8, -8), (14.5, -8), (14.5, N), (-23.9, N),
            (-23.9, -7.9), (-28, -7.9), (-28, -10.8), (W, -10.8), (W, -40.6),
            (-27.9, -40.6), (-27.9, -43.4), (-23.5, -43.4)]
    tier(m, main, MID, TOP)
    # Only the exposed parts of the corner terraces need a roof.
    for x0, x1, y0, y1 in ((W, -29, S, -43.2), (20.2, E, S, -43.5),
                           (19.9, E, -8.1, N), (W, -29.1, -8, N)):
        m.cap([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], LOW, PAVER)
    m.cap(second, MID, PAVER)
    inner = [(-22, -45.6), (13, -45.6), (13, -41.4), (17.8, -41.4), (17.8, -38.8), (23.3, -38.8),
             (23.3, -12.5), (17.2, -12.5), (17.2, -9.6), (12.9, -9.6), (12.9, -5.6), (-22.3, -5.6),
             (-22.3, -9.5), (-26.4, -9.5), (-26.4, -12.4), (-32.7, -12.4), (-32.7, -39),
             (-26.3, -39), (-26.3, -41.8), (-22, -41.8)]
    m.cap(main, TOP, PAVER, [inner[::-1]])
    m.cap(inner, TOP, ROOF, [CROSS[::-1]])

    # Limits hide windows behind the hotel, its court floor and the low podium.
    south = lambda u, v, z: (u, v, 1.2)
    east = lambda u, v, z: (u, min(v, 16.3), 32.9) if z < 33.2 else (u, v, 32.9)
    north = lambda u, v, z: (u, v if z > (33.2 if u < 10 or v > 49 else 18.4) else u, 18.7)
    west = lambda u, v, z: (max(u, 27.7), v, 32.9) if z < 33.2 else (u, v, 32.9)
    tower_face(m, m.wall((W, S), (E, S)), 0, (5.4, 10.9, 49, 54.6), 2, 7, south)
    tower_face(m, m.wall((E, S), (E, N)), 1, (3.8, 6.9, 36.4, 39.2), 1, 6.6, east)
    tower_face(m, m.wall((E, N), (W, N)), 2, (5.1, 10.5, 48.9, 54.1), 2, 7, north)
    tower_face(m, m.wall((W, N), (W, S)), 3, (4.1, 6.9, 36.7, 39.3), 1, 6.6, west)


CROSS = [(8.8, -11.3), (-17.5, -11.3), (-17.5, -21.1), (-26.2, -21.1), (-26.2, -30.3),
         (-17.6, -30.3), (-17.6, -40.2), (8.8, -40.2), (8.8, -30.3), (17.1, -30.3),
         (17.1, -21.1), (8.8, -21.1)]


def plant(m):
    """White cross-shaped screen with two fan wells and the raised tank room."""
    m.sides(CROSS, TOP, CROSS, 132.4, TRIM)
    rooms = [((-25.5, -20.4, -29.6, -21.8), 124.7, "56636c"),
             ((-19.6, -9.6, -29.6, -21.8), 131.1, ROOF),
             ((-16.8, -5.2, -20.4, -12), 126, "6f7674"),
             ((-4.4, 8.1, -20.4, -12), 130.8, ROOF),
             ((.8, 16.4, -29.6, -21.8), 130.8, ROOF),
             ((-16.9, 8.1, -39.5, -31), 126, "6f7674")]
    holes = [rectangle((a+b)/2, (c+d)/2, b-a, d-c) for (a, b, c, d), _, _ in rooms]
    m.cap(CROSS, 132.4, TRIM, [h[::-1] for h in holes])
    for hole, (_, floor, paint) in zip(holes, rooms):
        m.cap(hole, floor, paint)
        m.sides(hole[::-1], floor, hole[::-1], 132.4, "c4c8c5")
    for x, y in ((-13.4, -16.2), (-13.2, -35.3), (4, -35.3)):
        m.box(x, y, 126, 6.2, 7.4, 4.7, "b9bdb8", bottom=False)
        if m.detail:
            for dy in (-1.75, 1.75):
                m.column(x, y+dy, 130.7, 1.5, .22, "46535a", 12)
                m.column(x, y+dy, 130.92, .4, .16, "c9cecb", 6)
    # Water tank within its own square screen.
    shell, well = rectangle(-4.4, -25.7, 9.2, 9.2), rectangle(-4.4, -25.7, 8, 8)
    m.sides(shell, 132.4, shell, 136.5, TRIM)
    m.cap(shell, 136.5, TRIM, [well[::-1]])
    m.sides(well[::-1], 132.4, well[::-1], 136.5, "c4c8c5")
    m.cap(well, 132.4, ROOF)
    m.column(-4.4, -25.7, 132.4, 3.5, 2.4, "a98a66", 14 if m.detail else 8, cap=False)
    m.sides(circle(-4.4, -25.7, 3.5, 14 if m.detail else 8), 134.8,
            circle(-4.4, -25.7, .3, 14 if m.detail else 8), 136.3, "c09c70")
    if m.detail:
        for y in (-13.2, -15.4, -17.6, -19.6):
            m.box(13.6, y, 124.4, 6.8, 1.3, 1.9, metal("a9b1b2"), bottom=False)
        for x in (-25.4, -18.4):
            m.box(x, -35.3, 124.4, .3, 8.6, 4.8, TRIM, bottom=False)
        m.box(-21.9, -39.6, 124.4, 7.2, .3, 4.8, TRIM, bottom=False)


def rooms(m, w, face, first, last, rows, bay=4.5, z=16.35, start=0):
    """Hotel windows stacked over blue-grey spandrels, between plain precast piers."""
    n = max(1, round((last-first)/bay))
    step = (last-first)/n
    for i in range(n):
        s = first+(i+.5)*step
        base = z+start*3.13
        w.panel(s, base-.95, 2.75, (rows-start)*3.13-.33, SLATE, .05)
        for k in range(start, rows):
            sill = z+k*3.13
            night = occupied(face+4, i, k)
            w.panel(s, sill, 2.6, 1.85, warm("7399a1") if night < 5 else glass("6d929b"), .09)
            if m.detail:
                w.panel(s, sill, .13, 1.85, "5b6b74", .13)


def storefront(m, w, s, z, width, height, panes, lights=True, tint="5f858d"):
    w.panel(s, z, width, height, warm("6b7b78") if lights else glass(tint), .07)
    if m.detail:
        for i in range(panes+1):
            w.panel(s+width*(i/panes-.5), z, .14, height, TRIM, .11)
        w.panel(s, z+height*.72, width, .13, TRIM, .12)


def louvers(m, w, s, z, width, height):
    w.panel(s, z, width, height, "68706f", .06)
    if m.detail:
        for i in range(1, round(height/.5)):
            w.panel(s, z+i*.5, width, .15, "a6aaa6", .1)


def hotel(m):
    outer = [(35.5, -30.4), (35.5, 41.8), (-43.9, 41.8), (-43.9, -30.9), (W, -30.9)]
    court = [(W, -3.9), (-26, -3.9), (-28.9, -2.2), (-28.9, .4), (-25.8, .4), (-25.8, 23.3),
             (-21.7, 23.3), (-21.7, 22.7), (12.6, 22.7), (12.6, 25.3), (14.9, 25.3),
             (16.5, 22.9), (16.5, .4), (19.8, .4), (19.8, -2.3), (17.4, -3.9), (E, -3.9),
             (E, -30.4)]
    m.prism(outer+court, 6, 32.2, HOTEL, ROOF)
    # The Adams Street entrance runs beneath the rooms and the projecting lounge.
    lower = [(35.5, -30.4), (35.5, 41.8), (-43.9, 41.8), (-43.9, 5.1), (-38, 5.1), (-38, -30.9)]
    m.sides(lower, -3.4, lower, 6, HOTEL)
    m.quad((-43.9, 5.1, 6), (-38, 5.1, 6), (-38, -30.9, 6), (-43.9, -30.9, 6), "b6b4ac")
    m.cap(rectangle(-4.5, 10.7, 49, 29.4), 18, "7f8a84")
    # Raised lengths of parapet make the stepped skyline of the low wings.
    for x, y0, y1 in ((35.3, -30.4, 41.8), (-43.7, -30.9, 41.8)):
        m.box(x, (y0+y1)/2, 32.2, .4, y1-y0, .7, HOTEL, bottom=False)
        for a, b in ((-20, -7), (7, 21), (34, 41.8)):
            m.box(x, (a+b)/2, 32.2, .56, b-a, 1.6, HOTEL, bottom=False)
    m.box(-4.2, 41.6, 32.2, 78.6, .4, .7, HOTEL, bottom=False)
    m.box(21.2, 29.25, 32.2, 5.2, 5.1, 3, HOTEL, top=ROOF, bottom=False)
    m.prism([(-34.1, 24.6), (-30.5, 24.6), (-30.5, 26.7), (-16.9, 26.7), (-16.9, 31.8),
             (-34.1, 31.8)], 32.2, 38, HOTEL, ROOF)
    rooms(m, m.wall(*outer[0:2]), 0, .8, 69, 5)
    rooms(m, m.wall(*outer[1:3]), 1, 3, 76.4, 5)
    rooms(m, m.wall(*outer[2:4]), 2, 1.6, 71.2, 5)
    # Rooms also face the enclosed court.
    if m.detail:
        for a, b, i in (((-25.8, .4), (-25.8, 23.3), 3), ((-21.7, 22.7), (12.6, 22.7), 4),
                        ((16.5, 22.9), (16.5, .4), 5)):
            w = m.wall(a, b)
            rooms(m, w, i, .6, w.length-.6, 5, start=1)
        for i in range(18):
            m.column(-38+(i % 9)*8.8, (29.5 if i < 9 else 36.8), 32.2, .38, .8, "c2c5c1", 7)


def podium(m):
    # Adams Street: a lounge over the driveway, and a grounded block to the north.
    lounge = rectangle(-46.15, -17.45, 4.5, 26.7)
    m.prism(lounge, 6, 15.2, HOTEL, PAVER, bottom=True)
    w = m.wall((-48.4, -4.1), (-48.4, -30.8))
    for i in range(4):
        storefront(m, w, 3.65+i*6.45, 8.4, 5.1, 4.7, 4, i in (1, 2))
    m.wall((-48.4, -30.8), (-43.9, -30.8)).panel(2.3, 8.8, 2.5, 4, glass("6d929b"), .06)
    entry = m.wall((-38, 5.1), (-38, -30.9))
    for i in range(6):
        storefront(m, entry, 3+i*6, .2, 5.2, 5, 4)
    for i in range(5):
        m.box(-43.3, -28.8+i*7.2, -3.4, 1.35, 1.35, 9.4, "b3aea4", bottom=False)
        if m.detail:
            m.light(-45, -25.2+i*7.2, 5.7, 5, "ffc98d")
    m.prism([(-48.6, 5.1), (-43.9, 5.1), (-43.9, 40.6), (-48.6, 40.6)], -3.4, 15.3, HOTEL, PAVER)
    w = m.wall((-48.6, 40.6), (-48.6, 5.1))
    for i in range(5):
        s = 3.9+i*6.95
        storefront(m, w, s, 8.6, 5.2, 4.4, 4, i in (0, 3))
        storefront(m, w, s, .5, 5.2, 4.6, 3, i in (1, 2, 4))

    # Jay Street: a set-back base and the three-storey projecting shop block.
    m.prism([(35.5, -30.4), (39.9, -30.4), (39.9, 32), (35.5, 32)], -3.4, 15.3, HOTEL, PAVER)
    m.prism(rectangle(37.6, 36.9, 4.2, 9.8), -3.4, 10.2, HOTEL, PAVER)
    m.prism([(E, -39), (39.9, -39), (39.9, -30.4), (E, -30.4)], -3.4, 7.5, HOTEL, PAVER)
    shops = [(39.9, -13.5), (48.9, -13.5), (48.9, 15), (39.9, 15)]
    m.prism(shops, -3.4, 15.3, HOTEL, PAVER)
    for i, w in enumerate(m.walls(shops)[:3]):
        count = 4 if i == 1 else 1
        for j in range(count):
            s = w.length*(j+.5)/count
            wide = w.length/count-1.7
            w.panel(s, 9.1, wide, 5, SLATE, .05)
            storefront(m, w, s, 10.1, wide, 3.1, 3, (i+j) % 3 == 1)
            storefront(m, w, s, 5.4, wide, 2.5, 3, False)
            storefront(m, w, s, .3, wide, 3.7, 3, i == 1)
    w = m.wall((39.9, -30.4), (39.9, 32))
    for s in (3.8, 9.4, 14, 48.9, 54.4, 59.6):
        w.panel(s, 9.1, 4.1, 5, SLATE, .05)
        storefront(m, w, s, 10.1, 4.1, 3.1, 3, s == 14)
        storefront(m, w, s, 5.4, 4.1, 2.5, 3, s == 54.4)
    w.panel(57.6, -.4, 7, 4, "9aa19f", .06)
    louvers(m, w, 7, 2.6, 9, 1.7)
    louvers(m, m.wall((39.7, 32), (39.7, 41.8)), 4.9, 6, 7.4, 2.8)
    # Tower loading entrance beside the shops.
    m.wall((39.9, -39), (39.9, -30.4)).panel(4.3, -.4, 6.4, 4.4, "a9afad", .06)
    # Service edge along the north side.
    m.prism(rectangle(-4.25, 43.65, 79.5, 3.7), -3.4, 10.7, HOTEL, PAVER)
    w = m.wall((35.5, 45.5), (-44, 45.5))
    for i in range(6):
        louvers(m, w, 7+i*13, 6.2, 8.4, 2.4)
        if i in (1, 2, 4):
            w.panel(7+i*13, -.4, 6.6, 4.8, "989f9d", .06)

    if m.detail:
        for x, y0, y1, z in ((-48.2, -30.8, -4.1, 15.2), (-48.4, 5.1, 40.6, 15.3),
                             (48.7, -13.5, 15, 15.3), (39.7, 15, 32, 15.3), (39.7, -30.4, -13.5, 15.3)):
            m.box(x, (y0+y1)/2, z, .35, y1-y0, .85, HOTEL, bottom=False)


def street(m):
    """Lobby fronts, blank stone bays and planting along the public passage."""
    w = m.wall((W, S), (E, S))
    for i, s in enumerate((3.2, 8.3, 15.2, 22.9)):
        storefront(m, w, s, .4, 4.2 if i < 2 else 6.4, 6.6, 3)
    storefront(m, w, 37, .4, 6.4, 6.6, 3, False)
    louvers(m, w, 45, 4.5, 6, 1.9)
    w = m.wall((W, -30.9), (W, S))
    storefront(m, w, 8.2, .2, 13, 6.8, 6)
    w.box(8.2, 7, 13.8, 1.4, .5, TRIM, .7)
    w = m.wall((E, S), (E, -39))
    storefront(m, w, 4.5, .2, 5.6, 6.2, 4)
    w.box(4.5, 6.5, 6.4, .5, 1, TRIM, .25)
    if not m.detail:
        return
    for x, width in ((-9.4, 9), (12, 11)):
        m.box(x, -49.1, -1, width, 1.7, 1.65, "bdb8ab", top="557c49", bottom=False)
    for y, depth in ((-23, 13), (24.5, 12)):
        m.box(41.3, y, -1, 1.8, depth, 1.65, "bdb8ab", top="557c49", bottom=False)
    for x in (-26, -12, 2, 16):
        m.column(x, -51.6, -1, .13, 6, metal("8d9799"), 6)
        m.column(x, -51.6, 4.55, .16, .62, lit("ffd9a0"), 8, .62)
        m.light(x, -51.6, 4.9, 7, "ffc98d")


def build(m):
    tower(m)
    plant(m)
    hotel(m)
    podium(m)
    street(m)
