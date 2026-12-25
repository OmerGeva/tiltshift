"""Seattle Convention Center, Summit building, 900 Pine Street.

Local +X follows Pine Street uphill from Ninth Avenue to Boren Avenue, and
Pine Street is on the negative Y side. Zero height is the grade at the Ninth
and Pine entrance. The real block climbs about ten metres toward Boren. This
flat lot keeps every roof level and lets the lowest glass storey absorb it.
"""
from math import cos, pi, sin

from art import ashlar, circle, glass, leaf, metal, pavers, warm, washed

# South and west streets, then clockwise steps back along Olive Way.
OUTLINE = [[-86.8, -17], [-53.5, -17], [-53.5, -27.2], [-10, -27.2], [-10, -34.4], [86, -34.4],
           [87, -7.5], [87, 66], [85.2, 83.4], [52, 83.4], [52, 80], [4.5, 80], [4.5, 77], [-50, 79], [-86.8, 79]]

PLACE = dict(name="Seattle Convention Center Summit", at=[-122.3312, 47.6143], angle=31.25,
             group="attraction", view=[0, 14, 20, 17.35, 58, -28], anchor=[0, 26, 64],
             detail=110, replace=[OUTLINE],
             lot=dict(ground=[[-88, -26], [-54, -28.4], [-11.5, -28.4], [-11, -35.4], [87.2, -35.4],
                              [88.2, -7.5], [88.2, 67], [86.4, 84.4], [51, 84.4], [-88, 80.2]],
                      surface="plaza"))

GLASS = glass("3f5563")
PALE = glass("5c7686")
SKY = glass("4c6974")
ATRIUM = glass("7d8a86")
STAIR = metal("15171a")
WOOD = washed("b67b45")
FRAME = metal("24272b")
BLACK = metal("2c2f34")
RIB = metal("3a3e44")
SILVER = metal("b9bcbd")
SEAM = metal("8d9192")
SOFFIT = washed("8a7a62")
ROOF = "e4e4df"
LOW_ROOF = "dcdcd6"
CONCRETE = ashlar("a9a8a2")
STONE = pavers("9b9a94")
SOIL = "4a4338"
TIMBER = "a77a4c"
PV = metal("26334a")
ROOMS = [warm(c) for c in ("8f7f60", "85735a", "988a6d")]


def slope(x):
    """Upper roof, 53.4 m at the west edge and 60.7 m at Boren Avenue."""
    return 53.4 + (x + 50) * .0533


def box_ring(w, s, e, n):
    return [(w, s), (e, s), (e, n), (w, n)]


def block(m, w, s, e, n, z, roof, tint, top=ROOF, lip=1.1, rim=BLACK):
    """A flat roof behind a real parapet."""
    outer = box_ring(w, s, e, n)
    inner = box_ring(w+.6, s+.6, e-.6, n-.6)
    m.sides(outer, z, outer, roof+lip, tint)
    m.cap(outer, roof+lip, rim, [inner])
    m.sides(inner[::-1], roof, inner[::-1], roof+lip, rim)
    m.cap(inner, roof, top)


def rooms(face, a, b, z0, z1, cols, rows, seed, share=6, out=.13):
    """A few occupied bays. The same ones appear at both detail levels."""
    du, dz = (b-a)/cols, (z1-z0)/rows
    for i in range(cols):
        for j in range(rows):
            k = (i*37 + j*61 + i*j*13 + seed*29) % 97
            if k % share == 0:
                face.panel(a+(i+.5)*du, z0+(j+.14)*dz, du*.88, dz*.7, ROOMS[k % 3], out)


def grid(m, face, a, b, z0, z1, cols, rows, major=4, fin=0, out=.2):
    """Black framing. Major members stay in the distant view."""
    du, dz = (b-a)/cols, (z1-z0)/rows
    for i in range(cols+1):
        heavy = i % major == 0
        if heavy or m.detail:
            s = a+i*du
            if fin and m.detail:
                face.box(s, z0, .2 if not heavy else .34, fin, z1-z0, FRAME, fin/2, top=False)
            else:
                face.panel(s, z0, .5 if heavy else .16, z1-z0, FRAME, out+.04)
    for j in range(rows+1):
        heavy = j % 3 == 0
        if heavy or m.detail:
            face.panel((a+b)/2, z0+j*dz-.15, b-a, .42 if heavy else .15, FRAME, out)


def glazed(m, face, a, b, z0, z1, cols, rows, seed, tint=GLASS, share=6, **kw):
    face.panel((a+b)/2, z0, b-a, z1-z0, tint, .07)
    rooms(face, a, b, z0, z1, max(2, cols//2), max(1, rows//2), seed, share)
    grid(m, face, a, b, z0, z1, cols, rows, **kw)


def ribs(m, face, a, b, z0, z1, step=1.6):
    if m.detail:
        n = max(2, round((b-a)/step))
        for i in range(n):
            face.panel(a+(b-a)*(i+.5)/n, z0, .3, z1-z0, RIB, .08)


# Underside of the public stair, as distance along Pine Street and height.
CLIMB = [(-10, 13.4), (0, 13.4), (10, 18.4), (16, 18.8), (27, 23.9), (34, 24.4), (47, 30.4),
         (52, 30.9), (64, 36.2), (84.5, 36.2)]


def hillclimb(m):
    front, back, top = -31.7, -27.5, 48.9
    block(m, -10, back, 84.5, -7.5, 0, 47.7, BLACK)
    wall = m.wall((-10, back), (84.5, back))
    # Double-height lobby below the stair.
    wall.panel(47.25, 0, 94.5, 37, ATRIUM, .07)
    for i in range(18):
        a = i*5.25
        x = -10+a+2.6
        limit = next(z0+(z1-z0)*(x-x0)/(x1-x0) for (x0, z0), (x1, z1) in zip(CLIMB, CLIMB[1:]) if x0 <= x <= x1)
        for j in range(9):
            k = (i*41+j*23+i*j*7) % 53
            if 1+j*4+3.4 < limit and k % (4 if j < 3 else 6) == 0:
                wall.panel(a+2.62, 1+j*4, 4.5, 3, ROOMS[k % 3], .13)
        wall.panel(a, 0, .46, 37, FRAME, .26)
        if m.detail:
            for t in (1.75, 3.5):
                wall.panel(a+t, 0, .15, 37, FRAME, .22)
    for j in range(1, 10):
        if m.detail or j % 3 == 0:
            wall.panel(47.25, j*4, 94.5, .34 if j % 3 == 0 else .15, FRAME, .2)
    for s in (23, 45, 62, 79, 92):
        x, y = wall.xy(s, 2.2)
        height = next(z0+(z1-z0)*(s-10-x0)/(x1-x0) for (x0, z0), (x1, z1) in zip(CLIMB, CLIMB[1:]) if x0 <= s-10 <= x1)
        m.column(x, y, 0, .55, height, BLACK, 8 if m.detail else 4, cap=False)

    # The projecting glass follows the stair's folded underside.
    face = m.wall((-10, front), (84.5, front))
    for (x0, z0), (x1, z1) in zip(CLIMB, CLIMB[1:]):
        m.quad((x0, front, z0), (x1, front, z1), (x1, front, 45.6), (x0, front, 45.6), PALE)
        m.quad((x0, back, z0), (x1, back, z1), (x1, front, z1), (x0, front, z0), SEAM)
        m.quad((x0, front-.22, z0-.25), (x1, front-.22, z1-.25), (x1, front-.22, z1+2), (x0, front-.22, z0+2), STAIR)
        # The timber stair shows through the glass just above its dark stringer.
        m.quad((x0, front-.12, z0+2), (x1, front-.12, z1+2), (x1, front-.12, z1+3.3), (x0, front-.12, z0+3.3), WOOD)
        if m.detail and z1-z0 > 2:
            # Shallow folds catch light on the soffit.
            for t in (.25, .5, .75):
                x, z = x0+(x1-x0)*t, z0+(z1-z0)*t
                m.quad((x-.9, back, z-.5), (x+.3, back, z-.5), (x+.3, front, z-.7), (x-.9, front, z-.7), SEAM)

    def under(x):
        return next(z0+(z1-z0)*(x-x0)/(x1-x0) for (x0, z0), (x1, z1) in zip(CLIMB, CLIMB[1:]) if x0 <= x <= x1)

    n = 54
    for i in range(n+1):
        x = -10+94.5*i/n
        heavy = i % 9 == 0
        if heavy or m.detail:
            z = under(min(x, 84.5))+1.7
            s = x+10
            if m.detail:
                face.box(s, z, .36 if heavy else .17, .75 if heavy else .4, 45.7-z, FRAME, .36 if heavy else .2, top=False)
            else:
                face.panel(s, z, .5, 45.7-z, FRAME, .3)
    levels = [17.6+4*j for j in range(7)]
    for z in levels:
        if not m.detail and z not in levels[::2]:
            continue
        start = next((x0+(x1-x0)*(z-2-z0)/(z1-z0) for (x0, z0), (x1, z1) in zip(CLIMB, CLIMB[1:]) if z0 <= z-2 < z1), 84.5)
        end = start if z-2 < 36.2 else 84.5
        if end > -9:
            face.panel((end+10)/2, z, end+10, .3, FRAME, .24)
    for i in range(18):
        x = -10+5.25*(i+.5)
        for j in range(7):
            z = 18+j*4
            k = (i*31+j*17+i*j*11) % 47
            if z > under(x)+3.6 and k % 6 == 0:
                face.panel(x+10, z+.4, 4.5, 2.9, ROOMS[k % 3], .13)
    # Deep metal fascia, small outriggers and returns at both ends.
    m.box(37.25, (front+back)/2, 45.6, 94.5, back-front, top-45.6, BLACK, bottom=False)
    for x, z, side in ((-10, 13.4, 1), (84.5, 36.2, -1)):
        a, b = ((x, back), (x, front)) if side > 0 else ((x, front), (x, back))
        end = m.wall(a, b)
        end.panel(end.length/2, z, end.length, 45.7-z, GLASS, 0)
        end.panel(end.length/2, z, end.length, 2, BLACK, .06)
        for t in (.12, end.length/2, end.length-.12):
            end.panel(t, z, .25, 45.7-z, FRAME, .1)
    if m.detail:
        for i in range(27):
            face.box(1.75+i*3.5, 47.1, .24, 1.3, .24, FRAME, .65)

    # Boren corner retail pavilion and flat canopies over the Pine Street doors.
    m.box(74.2, -31, 0, 23.6, 6.8, 8.4, BLACK)
    m.box(74.2, -30.9, 8.4, 24, 7, .6, FRAME)
    shop = m.wall((62.4, -34.4), (86, -34.4))
    glazed(m, shop, .7, 22.9, .5, 3.6, 10, 2, 3, PALE, share=4, major=5)
    glazed(m, shop, .7, 22.9, 4.7, 7.9, 10, 2, 5, PALE, share=5, major=5)
    side = m.wall((86, -34.4), (86, -27.6))
    side.panel(3.4, 4.7, 5.6, 3.2, PALE, .07)
    side.panel(3.4, .5, 5.6, 3.1, PALE, .07)
    for x, w in ((22, 25), (49, 17)):
        m.box(x, -31.2, 4.7, w, 6.4, .55, FRAME)
        m.quad((x-w/2+.4, -28, 4.66), (x+w/2-.4, -28, 4.66), (x+w/2-.4, -34, 4.66), (x-w/2+.4, -34, 4.66), SOFFIT)
        m.light(x, -31, 3.9, 8, "ffc887")


def pine_bar(m):
    """The dense western glass bar with its cantilevered top."""
    # Lower body stops short of the overhanging upper box.
    m.sides(box_ring(-48.5, -27.2, -10, -7.5), 0, box_ring(-48.5, -27.2, -10, -7.5), 32.8, BLACK)
    # One L-shaped roof, as surveyed, wrapped by one parapet.
    outer = [(-53.5, -27.2), (-10, -27.2), (-10, -7.5), (-48.9, -7.5), (-48.9, -15.5), (-53.5, -15.5)]
    inner = [(-52.9, -26.6), (-10.6, -26.6), (-10.6, -8.1), (-48.3, -8.1), (-48.3, -16.1), (-52.9, -16.1)]
    m.sides(outer, 32.8, outer, 46.3, BLACK)
    m.cap(outer, 46.3, BLACK, [inner])
    m.sides(inner[::-1], 45.2, inner[::-1], 46.3, BLACK)
    m.cap(inner, 45.2, ROOF)
    m.cap(box_ring(-53.5, -27.2, -48.5, -15.5)[::-1], 32.8, RIB)
    low = m.wall((-48.5, -27.2), (-10, -27.2))
    high = m.wall((-53.5, -27.2), (-10, -27.2))
    glazed(m, low, .2, 38.3, .5, 32.8, 26, 9, 1, share=6, major=13, fin=.62)
    glazed(m, high, .2, 43.3, 33.3, 45.4, 30, 3, 2, share=6, major=15, fin=.62)
    west = m.wall((-53.5, -15.5), (-53.5, -27.2))
    glazed(m, west, .3, 11.4, 33.5, 45.2, 4, 6, 4, PALE, share=4, major=4)
    recess = m.wall((-48.5, -7.5), (-48.5, -27.2))
    glazed(m, recess, 9.7, 19.5, .5, 32.4, 4, 9, 6, PALE, share=4, major=4)


def upper_hall(m):
    w, s, e, n = -50, -7.5, 87, 64
    lip = .55
    ring = box_ring(w, s, e, n)
    top = lambda x: slope(x)+lip
    # The roof rises steadily uphill, so its corners are explicit.
    for (a, b), (c, d) in zip(ring, ring[1:]+ring[:1]):
        m.quad((a, b, 0), (c, d, 0), (c, d, top(c)), (a, b, top(a)), BLACK)
    inner = box_ring(w+.7, s+.7, e-.7, n-.7)
    m.quad(*[(x, y, slope(x)) for x, y in inner], ROOF)
    for (a, b), (c, d), (p, q), (r, t) in zip(ring, ring[1:]+ring[:1], inner, inner[1:]+inner[:1]):
        m.quad((a, b, top(a)), (c, d, top(c)), (r, t, top(r)), (p, q, top(p)), RIB)
        m.quad((r, t, slope(r)), (p, q, slope(p)), (p, q, top(p)), (r, t, top(r)), RIB)
    south = m.wall((w, s), (e, s))
    if m.detail:
        for i in range(56):
            t = 1.2+i*2.43
            base = 46.4 if t < 40 else 49
            south.panel(t, base, .28, slope(w+t)-base, RIB, .07)

    # Atrium wall above the Ninth Avenue garden.
    west = m.wall((-50, 64), (-50, -7.5))
    glazed(m, west, 26, 71, 22.6, 32, 15, 4, 8, PALE, share=4, major=3)
    glazed(m, west, 26, 61, 36, 53, 10, 6, 9, SKY, share=6, major=5)
    ribs(m, west, 26, 71, 32.2, 35.8, 1.2)
    ribs(m, west, 61.6, 71, 36, 52.6, 1.2)
    ribs(m, west, 1, 25, 46.8, 52.6, 1.6)

    # Large skylight in line with that glass wall.
    x0, x1, y0, y1 = -49, -31.5, 3.5, 38
    z = lambda x: slope(x)+.75
    m.quad((x0, y0, z(x0)), (x1, y0, z(x1)), (x1, y1, z(x1)), (x0, y1, z(x0)), SKY)
    for (a, b), (c, d) in zip(box_ring(x0, y0, x1, y1), box_ring(x0, y0, x1, y1)[1:]+[(x0, y0)]):
        m.quad((a, b, slope(a)), (c, d, slope(c)), (c, d, z(c)), (a, b, z(a)), RIB)
    bars = 12 if m.detail else 4
    for i in range(bars+1):
        y = y0+(y1-y0)*i/bars
        m.quad((x0, y-.12, z(x0)+.1), (x1, y-.12, z(x1)+.1), (x1, y+.12, z(x1)+.1), (x0, y+.12, z(x0)+.1), "c9d2d4")
    cross = 6 if m.detail else 2
    for i in range(cross+1):
        x = x0+(x1-x0)*i/cross
        m.quad((x-.1, y0, z(x)+.12), (x+.1, y0, z(x)+.12), (x+.1, y1, z(x)+.12), (x-.1, y1, z(x)+.12), "c9d2d4")

    # Roof ventilators, and three fields of diagonal solar rows.
    for x, y in ((-43.3, 46.2), (-33.5, 46.2), (-25, 46.2), (-19, 46.2), (-33.5, 55.8), (-24, 9),
                 (-42, -2), (-13, 0), (5, 0), (38, 0), (47, 0), (56, 0), (66, 0)):
        m.box(x, y, slope(x)-.1, 3.9, 2.4, 1.5, SILVER, bottom=False)
    for group in (10, 29, 48):
        for i in range(4):
            x = group+(i-1.5)*3.6
            c, d = cos(-pi/4), sin(-pi/4)
            half, p = 15.2, .72
            pts = [(x+u*c-v*d, 43.4+u*d+v*c, v) for u, v in ((-half, -p), (half, -p), (half, p), (-half, p))]
            m.quad(*[(a, b, slope(a)+.55+v*.25) for a, b, v in pts], PV)


def olive_and_boren(m):
    """Service side. Roof levels are surveyed, the street face is simplified."""
    block(m, -50, 63.8, 4.5, 77, 0, 45.2, BLACK, LOW_ROOF)
    olive = m.wall((4.5, 77), (-50, 77))
    glazed(m, olive, 1, 53, 9, 43, 20, 8, 11, share=6, major=5)
    olive.panel(27, .4, 52, 7.6, CONCRETE, .08)
    for s in (9, 20, 31, 42):
        olive.panel(s, .4, 6.4, 5.2, RIB, .14)
    for i in range(5):
        x = -27+i*6.4
        m.box(x, 72.2, 45.2, .5, 13.6, 2.2, BLACK, bottom=False)
    if m.detail:
        for x, y, a, b in ((-43, 69, 6, 4), (-33, 70, 4, 5), (-20.5, 69, 3, 5), (-7, 70, 3.4, 6)):
            m.box(x, y, 45.2, a, b, 1.8, SEAM, bottom=False)

    # Raised plant room, with the three-fan cooling well above Olive Way.
    w, s, e, n = 4.5, 57, 84, 80
    m.sides(box_ring(w, s, e, n), 0, box_ring(w, s, e, n), 63.2, BLACK)
    well = box_ring(16, 66.4, 36.4, 78.6)
    m.cap(box_ring(w, s, e, n), 63.2, LOW_ROOF, [well])
    m.sides(well[::-1], 60.8, well[::-1], 63.2, RIB)
    m.cap(well, 60.8, RIB)
    rim = box_ring(15.4, 65.8, 37, 79.2)
    m.sides(rim, 63.2, rim, 65.1, BLACK)
    m.cap(rim, 65.1, RIB, [well])
    m.sides(well[::-1], 63.2, well[::-1], 65.1, RIB)
    for x in (19.8, 26.2, 32.6):
        m.column(x, 72.5, 60.8, 2.75, 3.6, SILVER, 16 if m.detail else 8)
        m.column(x, 72.5, 64.42, 2.2, .06, FRAME, 16 if m.detail else 8)
        if m.detail:
            for a in range(3):
                m.box(x, 72.5, 64.5, 4.3, .4, .06, SEAM, a*pi/3, bottom=False)
    m.box(10, 72.5, 63.2, 7, 9, 1.5, SILVER, bottom=False)
    for x, y, a, b, h in ((44, 72, 7, 8, 1.3), (56, 73, 8, 6, 1.7), (67, 72, 6, 8, 1.4), (77, 72, 5, 7, 1.6),
                          (60, 62, 5, 3, 1.1), (12, 61, 4, 2.4, 1.1)):
        m.box(x, y, 63.2, a, b, h, SEAM, bottom=False)
    block(m, 52, 79.9, 85.2, 83.4, 0, 55.6, BLACK, LOW_ROOF, .5)
    north = m.wall((52, 80), (4.5, 80))
    glazed(m, north, 1, 46.5, 9, 44, 18, 8, 13, share=7, major=6)
    ribs(m, north, 1, 46.5, 46, 62.5, 2.2)
    north.panel(23.7, .4, 46, 7.6, CONCRETE, .08)
    for s in (9, 21, 33):
        north.panel(s, .4, 7, 5.4, RIB, .14)
    corner = m.wall((85.2, 83.4), (52, 83.4))
    glazed(m, corner, 1, 32.2, 9, 44, 12, 8, 17, share=6, major=4)
    corner.panel(16.6, .4, 31, 7.6, CONCRETE, .08)
    ribs(m, corner, 1, 32.2, 46, 55, 2.2)

    boren = m.wall((87, -7.5), (87, 64))
    for a, b in ((2, 24), (28, 46), (50, 68)):
        glazed(m, boren, a, b, 10, 38, 8, 7, 19+a, share=7, major=4)
    boren.panel(35.7, .4, 69, 8, CONCRETE, .08)
    ribs(m, boren, 1, 70.5, 41, 58.5, 2)
    end = m.wall((84.5, -27.5), (84.5, -7.5))
    glazed(m, end, 1, 19, 9.5, 36, 6, 7, 23, PALE, share=5, major=3)
    ribs(m, end, 1, 19, 37, 47, 1.8)


def ninth_avenue(m):
    # Glazed ground floor, set back beneath the metal-clad hall.
    base = [(-83, -11), (-50, -11), (-50, 77), (-83, 77)]
    m.sides(base, 0, base, 7.2, BLACK)
    south, _, _, west = m.walls(base)
    for face, a, b, cols, seed in ((south, .4, 32.6, 14, 2), (west, 1, 87, 30, 3)):
        face.panel((a+b)/2, .3, b-a, 6.2, PALE, .07)
        rooms(face, a, b, .5, 6, cols//2, 1, seed, 3)
        for i in range(cols+1):
            if m.detail or i % 5 == 0:
                face.panel(a+(b-a)*i/cols, .2, .26, 6.5, TIMBER, .22)
        if m.detail:
            face.panel((a+b)/2, 3.2, b-a, .16, FRAME, .2)
    hall = box_ring(-86.8, -17, -50, 79)
    m.cap(hall[::-1], 7.2, SOFFIT)
    m.sides(hall, 7.2, hall, 23.4, SILVER)
    m.cap(hall, 22.2, STONE)
    inner = box_ring(-86.2, -16.4, -50, 78.4)
    m.cap(hall, 23.4, SEAM, [inner])
    m.sides(inner[::-1], 22.2, inner[::-1], 23.4, SEAM)
    for x, y in ((-84.5, -15), (-71, -15), (-57, -15), (-85, 12), (-85, 34), (-85, 56)):
        m.column(x, y, 0, .5, 7.2, BLACK, 8 if m.detail else 4, cap=False)
    street, _, _, avenue = m.walls(hall)
    glazed(m, street, .3, 33, 10.4, 16.2, 9, 6, 5, share=4, major=3)
    glazed(m, avenue, 86.5, 95.7, 10.4, 16.2, 3, 6, 7, share=4, major=3)
    glazed(m, avenue, 40, 62, 9.4, 13.8, 8, 3, 8, share=5, major=4)
    glazed(m, avenue, 6, 26, 10.4, 16.2, 6, 3, 4, share=5, major=3)
    if m.detail:
        for z in (8.8, 18, 19.8, 21.6):
            street.panel(18.2, z, 36.4, .08, SEAM, .05)
            avenue.panel(48, z, 96, .08, SEAM, .05)
        for z, h in ((7.2, 3.1), (16.4, 7)):
            for i in range(1, 9):
                street.panel(i*4.08, z, .08, h, SEAM, .05)
        for i in range(1, 24):
            avenue.panel(i*4, 16.4, .08, 7, SEAM, .05)
        # Glass guard along the garden edge.
        for face, a, b in ((street, .5, 34), (avenue, 42, 95.5)):
            face.panel((a+b)/2, 24.35, b-a, .07, SILVER, -.3)
            for i in range(13):
                face.panel(a+(b-a)*i/12, 23.4, .07, 1, SILVER, -.3)
    for x in (-78, -64):
        m.light(x, -14, 5.8, 10, "ffcb8a")
    m.light(-85, 20, 5.2, 8, "ffcb8a")

    # Garden beds, paths and pale stone seats.
    beds = [[(-84.5, -14.5), (-72, -14.5), (-66, -5), (-77, 3), (-84.5, 0)],
            [(-68, -14.5), (-56, -14.5), (-54, -6), (-62.5, -4.5)],
            [(-84.5, 4), (-76.5, 7), (-70, 19), (-76, 28), (-84.5, 28)],
            [(-73, 5), (-63, -1), (-56, 2), (-56, 13), (-65.5, 18)],
            [(-62, 21), (-54.5, 17), (-54.5, 31), (-66, 31)]]
    for i, bed in enumerate(beds):
        m.prism(bed, 22.2, 22.85, CONCRETE, SOIL)
        cx, cy = (sum(p[k] for p in bed)/len(bed) for k in (0, 1))
        for j in range(7 if m.detail else 2):
            x, y = bed[j % len(bed)]
            t = .3+.09*(j % 5)
            m.ellipsoid(x+(cx-x)*t, y+(cy-y)*t, 23, 1.7, 1.3, .75,
                        leaf(("768a54", "8b8a56", "7b5a50")[(i+j) % 3]), 6, 3, j)
    for x, y, r in ((-70, 1.5, 1.9), (-67.5, 21, 2.1), (-59, 15.2, 1.6)):
        m.prism(circle(x, y, r, 10 if m.detail else 6), 22.2, 22.95, "e4e2da")
    for x, y in ((-80, -9), (-61, -10), (-79, 17), (-60, 7), (-59, 27)):
        m.tree(x, y, 22.8, 4.6)

    # A framed glass room floats above the north end of the garden.
    m.sides(box_ring(-82, 44, -50, 78), 22.2, box_ring(-82, 44, -50, 78), 28.8, BLACK)
    lobby = m.wall((-82, 44), (-50, 44))
    glazed(m, lobby, .5, 31.5, 22.5, 28.4, 12, 2, 12, PALE, share=3, major=4)
    for x in (-80, -66, -55):
        m.box(x, 40, 22.2, .9, .9, 6.6, BLACK, bottom=False)
    room = box_ring(-88, 39.2, -52.4, 62)
    m.sides(room, 28.8, room, 46.4, BLACK)
    m.cap(room[::-1], 28.8, RIB)
    m.cap(room, 46.4, ROOF)
    for y in (38.6,):   # projecting rectangular hood
        for x, z, a, h in ((-70.2, 28.8, 35.6, 1), (-70.2, 45.3, 35.6, 1.1),
                           (-87.5, 29.8, 1, 15.5), (-52.9, 29.8, 1, 15.5)):
            m.box(x, y, z, a, 1.3, h, FRAME)
    pane = m.wall((-87, 39.2), (-53.4, 39.2))
    glazed(m, pane, 0, 33.6, 29.8, 45.3, 11, 6, 10, share=4, major=11)
    avenue = m.wall((-88, 62), (-88, 39.2))
    glazed(m, avenue, 1.2, 21.6, 30.4, 44.6, 7, 6, 14, share=5, major=7)
    block(m, -86.8, 62, -50, 79, 22.2, 44, BLACK, ROOF, .8)
    olive = m.wall((-50, 79), (-86.8, 79))
    glazed(m, olive, 1.5, 35.3, 24, 42, 12, 6, 16, share=6, major=4)
    glazed(m, olive, 1.5, 35.3, 10.4, 16.2, 12, 3, 18, share=6, major=4)
    # Recessed connection to the main hall.
    m.box(-51.2, 52, 28.8, 2.4, 20, 16.4, RIB, bottom=False)


def forecourt(m):
    m.cap([(-87.2, -25.2), (-54.8, -25.2), (-54.8, -11), (-87.2, -11)], .06, STONE)
    for ring in ([(-66, -24.6), (-55.6, -24.6), (-55.6, -19), (-63, -19)],
                 [(-86.4, -24.6), (-80, -24.6), (-82.5, -19), (-86.4, -19)]):
        m.prism(ring, 0, .55, CONCRETE, SOIL)
        if m.detail:
            cx, cy = (sum(p[k] for p in ring)/4 for k in (0, 1))
            for i, (x, y) in enumerate(ring):
                m.ellipsoid((x+cx)/2, (y+cy)/2, .8, 1.2, .9, .8, leaf("7c8a58"), 6, 3, i)
    m.box(-73, -17.4, .06, 11, 7, .3, TIMBER, bottom=False)


def build(m):
    upper_hall(m)
    hillclimb(m)
    pine_bar(m)
    olive_and_boren(m)
    ninth_avenue(m)
    forecourt(m)
