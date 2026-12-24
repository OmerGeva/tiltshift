"""Sanford Stadium · University of Georgia, Athens.

Local +X follows the field from the open west plaza to the closed east bowl.
Every contour is a list of (bearing in degrees, radius, height) read from 2018
USGS returns around midfield. Heights are metres above the pitch.
"""
from math import cos, hypot, pi, radians, sin

from art import along, display, glass, lit, metal, rectangle, seats, turf, window
from details import flag

PLACE = {
    "name": "Sanford Stadium",
    "at": [-83.37335813, 33.94979890],
    "angle": -25.3,
    # The map terrain samples this valley every 32 m and fills the edges of the bowl.
    # One uniform lift keeps every measured proportion and clears that surface.
    "offset": 4.3,
    "group": "attraction",
    "order": 9,
    "view": [4, 0, 15, 17.3, 50, -42],
    "detail": 200,
    "replace": [],
    "anchor": [0, 0, 54],
}

CONCRETE, PALE, SHADE = "c9c1b3", "ddd6c8", "a69f94"
SILVER, RED, ROSE = "bdc1c4", "b04a4c", "b9696a"
STEEL, INK = metal("4a5054"), "34373a"

# Wall at the foot of the seating, just behind the hedge and service walk.
FOOT = [(0, 71, 2.9), (7.5, 71.6, 2.8), (15, 73.5, 2.7), (22.5, 76.4, 1.9), (30, 70, 1.1),
        (37.5, 64.5, 1.2), (45, 59, 1.2), (52.5, 55, 1.1), (60, 51.5, 1.1), (67.5, 49, 1.1),
        (75, 47.5, 1.1), (82.5, 46.6, 1.1), (90, 46.5, 1.1), (97.5, 46.6, 1.1), (105, 47.5, 1.1),
        (112.5, 49, 1.2), (120, 51, 1.1), (127.5, 54, 1.1), (135, 58, 1.1), (142.5, 63, 1.1),
        (150, 71, 1.2), (157.5, 68.5, 1.6), (165, 65, 1.6), (172.5, 63.2, 1.4), (180, 62.7, 1.4),
        (187.5, 63.2, 1.4), (195, 65, 1.3), (202.5, 69, 1.4), (210, 71, 1.4), (217.5, 63, 1.1),
        (225, 58, 1.1), (232.5, 54, 1.1), (240, 51.5, 1.1), (247.5, 49, 1.1), (255, 47.5, 1.1),
        (262.5, 47, 1.1), (270, 46.8, 1.1), (277.5, 47, 1.1), (285, 48, 1.1), (292.5, 50, 1.2),
        (300, 52, 1.1), (307.5, 55.5, 1.1), (315, 60.5, 1.1), (322.5, 66, 1.1), (330, 72, 1.1),
        (337.5, 76.4, 2.4), (345, 73.5, 2.6), (352.5, 71.6, 2.7)]
CREST = [(0, 98.6, 12.4), (7.5, 99.4, 12.4), (15, 102.2, 12.4), (22.5, 105.2, 12.4), (30, 105.2, 12.4),
         (37.5, 101.2, 12.4), (45, 96.2, 12.5), (52.5, 90.6, 12.5), (60, 86.6, 12.6), (67.5, 83.3, 12.6),
         (75, 81.2, 12.6), (82.5, 80.2, 12.6), (90, 79.7, 12.6), (97.5, 80, 12.6), (105, 81.2, 12.6),
         (112.5, 83.3, 12.6), (120, 86.4, 12.6), (127.5, 90, 12.6), (135, 95.2, 12.6), (142.5, 98.6, 12.4),
         (150, 99, 11.8), (157.5, 97, 11.3), (165, 92.6, 11.3), (172.5, 90.6, 11.3), (180, 90, 11.3),
         (187.5, 91, 11.3), (195, 95, 11.3), (202.5, 99.4, 11.4), (210, 101, 11.6), (217.5, 99.6, 12.6),
         (225, 95.2, 12.6), (232.5, 90.2, 12.6), (240, 86.7, 12.6), (247.5, 83.2, 12.6), (255, 81.6, 12.6),
         (262.5, 80.6, 12.6), (270, 80.2, 12.6), (277.5, 80.7, 12.6), (285, 82.6, 12.6), (292.5, 84.8, 12.6),
         (300, 88.2, 12.6), (307.5, 92.7, 12.6), (315, 97.7, 12.5), (322.5, 102.2, 12.4), (330, 105.7, 12.4),
         (337.5, 105.7, 12.4), (345, 101.4, 12.4), (352.5, 99, 12.4)]
# The middle deck runs clockwise from the southwest end, past east, to the northwest.
# Paired stations: front bearing, front radius, back bearing, back radius, back height.
MIDDLE = [(-139.9, 100.1, -135.9, 117.6, 33.9), (-135, 95.5, -131.5, 113.9, 33.9), (-127.5, 90.5, -126, 109, 33.4),
          (-120, 87, -120, 103.5, 31.4), (-112.5, 83.5, -112.5, 100, 31.4), (-105, 82, -105, 98, 31.4),
          (-97.5, 81, -97.5, 97, 31.4), (-90, 80.5, -90, 96.4, 31.4), (-82.5, 81, -82.5, 97, 31.4),
          (-75, 83, -75, 98.6, 31.4), (-67.5, 85, -67.5, 101.4, 31.4), (-60, 88.5, -60, 105, 31.6),
          (-52.5, 93, -52.5, 114.4, 33.9), (-45, 98, -45, 120.2, 33.9), (-37.5, 102.5, -37.5, 124.8, 33.9),
          (-30, 106, -30, 127.2, 33.9), (-22.5, 106, -22.5, 126.8, 33.9), (-15, 101.7, -15, 123.4, 34.2),
          (-7.5, 99.3, -7.5, 121.4, 34.4), (0, 99, 0, 120.3, 34.4), (7.5, 99.7, 7.5, 121.4, 34.4),
          (15, 102.5, 15, 124.6, 34.2), (22.5, 105.5, 22.5, 127, 33.9), (30, 105.5, 30, 126.8, 33.9),
          (37.5, 101.5, 37.5, 123.9, 33.9), (45, 96.5, 45, 118.8, 33.9), (52.5, 91, 52.5, 112, 32.9),
          (60, 87, 60, 104.5, 31.9), (67.5, 83.6, 67.5, 101, 31.9), (75, 81.5, 75, 98.7, 31.9),
          (82.5, 80.5, 82.5, 97.4, 31.9), (90, 80, 90, 96.9, 31.9), (97.5, 80.3, 97.5, 97.4, 31.9),
          (105, 81.5, 105, 98.7, 31.9), (112.5, 83.6, 112.5, 101, 31.9), (120, 86.7, 120, 104, 31.9),
          (127.5, 90.3, 127.5, 108.2, 31.9), (138.7, 100.3, 135.5, 115, 31.9)]
UPPER = [(53, 111.5, 55.7, 129.5), (60, 104.2, 60, 123.8), (67.5, 100.7, 67.5, 119.8), (75, 98.5, 75, 116.9),
         (82.5, 97.1, 82.5, 115.5), (90, 96.7, 90, 114.9), (97.5, 97.1, 97.5, 115.2), (105, 98.5, 105, 116.8),
         (112.5, 100.7, 112.5, 119.3), (120, 103.7, 120, 122.8), (127.5, 108, 127.5, 127.9), (135.3, 114.9, 132.7, 131.7)]
# Suites. The first three stations are the 2024 tower, whose extent is estimated.
SUITES = [(-137, 118.5, -137, 129.5), (-132.5, 114.6, -132.5, 126), (-126, 109.4, -126, 119.6),
          (-120, 103.8, -120, 117.4), (-112.5, 100.3, -112.5, 114), (-105, 98.2, -105, 112.6),
          (-97.5, 97.1, -97.5, 112.7), (-90, 96.5, -90, 113.4), (-82.5, 97.1, -82.5, 114.2),
          (-75, 98.7, -75, 115), (-67.5, 101.5, -67.5, 115.3), (-60, 105.1, -60, 117.7), (-54, 109.4, -54, 120.5)]


def polar(a, r):
    return r*cos(radians(a)), r*sin(radians(a))


def lift(p, z):
    return (*p, z)


def bank(m, a, b, c, d, low, high, tint, rows, aisle=True):
    """One seating wedge: a, b along the foot and d, c along the back."""
    paint = seats(tint)
    lo_a, lo_b = low
    hi_d, hi_c = high
    n = rows if m.detail else 1
    for i in range(n):
        s, t = i/n, (i+1)/n
        p, q, u, v = along(a, d, s), along(b, c, s), along(b, c, t), along(a, d, t)
        zp, zq = lo_a+(hi_d-lo_a)*s, lo_b+(hi_c-lo_b)*s
        zv, zu = lo_a+(hi_d-lo_a)*t, lo_b+(hi_c-lo_b)*t
        if m.detail:
            # Treads sit half a riser either side of the measured slope.
            ra, rb = (hi_d-lo_a)/n/2, (hi_c-lo_b)/n/2
            m.quad(lift(q, zq-rb), lift(p, zp-ra), lift(p, zp+ra), lift(q, zq+rb), paint)
            zp, zq, zv, zu = zp+ra, zq+rb, zp+ra, zq+rb
        m.quad(lift(q, zq), lift(p, zp), lift(v, zv), lift(u, zu), paint)
    if aisle and m.detail:
        # Aisles keep one width as the wedge fans out, and stop below the rim.
        near, back = .85/hypot(b[0]-a[0], b[1]-a[1]), .85/hypot(c[0]-d[0], c[1]-d[1])
        for t in (0, .5):
            foot, head = (along(a, b, t), along(a, b, t+near)), (along(d, c, t), along(d, c, t+back))
            z0, z1 = lo_a+(lo_b-lo_a)*t, hi_d+(hi_c-hi_d)*t
            rise = (z1-z0)/rows/2+.06
            p, q = (along(f, h, .96) for f, h in zip(foot, head))
            z1 = z0+(z1-z0)*.96
            m.quad(lift(foot[1], z0+rise), lift(foot[0], z0+rise), lift(p, z1+rise), lift(q, z1+rise), "cdc8bd")


def slab(m, a, b, c, d, low, high, s, t, x, y, tint, up=.2):
    """A marked rectangle in the plane of a wedge. s, t climb it and x, y cross it."""
    def at(i, j):
        p, q = along(a, b, j), along(d, c, j)
        return (*along(p, q, i), low+(high-low)*i+up)
    m.quad(at(s, y), at(s, x), at(t, x), at(t, y), tint)


def wall(m, a, b, z, top, tint):
    m.quad(lift(a, z), lift(b, z), lift(b, top), lift(a, top), tint)


def curb(m, a, b, c, d, z, top, tint, close=()):
    """A thin upstand. a, b face midfield and d, c face the street."""
    wall(m, b, a, z, top, tint)
    wall(m, d, c, z, top, tint)
    m.quad(lift(d, top), lift(c, top), lift(b, top), lift(a, top), tint)
    if 0 in close:
        wall(m, a, d, z, top, tint)
    if 1 in close:
        wall(m, c, b, z, top, tint)


def pitch(m):
    """Unlettered gridiron, clipped hedge and the service walk behind it."""
    z = .34
    inner = [polar(a, r-6.1) for a, r, _ in FOOT]
    hedge = [polar(a, r-4.3) for a, r, _ in FOOT]
    foot = [polar(a, r) for a, r, _ in FOOT]
    m.cap(inner, z-.05, turf("63884b"))
    count = len(FOOT)
    for i in range(count):
        j = (i+1) % count
        m.quad(lift(foot[i], .8), lift(foot[j], .8), lift(hedge[j], .45), lift(hedge[i], .45), "c6bba6")
        wall(m, foot[j], foot[i], .5, FOOT[j][2]+.02, PALE)
        if abs(FOOT[j][2]-FOOT[i][2]) > .05:
            m.tri(lift(foot[j], FOOT[j][2]), lift(foot[i], FOOT[j][2]), lift(foot[i], FOOT[i][2]), PALE)
        # Openings where players and crews cross at the ends.
        if FOOT[i][0] in (0, 142.5, 150, 172.5, 180, 202.5, 210, 352.5):
            m.quad(lift(hedge[i], .45), lift(hedge[j], .45), lift(inner[j], .27), lift(inner[i], .27), "c6bba6")
            continue
        curb(m, inner[i], inner[j], hedge[j], hedge[i], .1, 1.25, "3f6237", close=(0, 1))
    white = "f4f2e6"
    for j in range(20):
        m.cap(rectangle((j-9.5)*4.572, 0, 4.572, 48.77), z, turf("5d8a48" if j % 2 else "699551"))
    for s in (-1, 1):
        m.cap(rectangle(s*50.292, 0, 9.144, 48.77), z, turf("547f42"))
        m.cap(rectangle(s*55.9, 0, 2.05, 53), z+.03, "a34a45")
        m.cap(rectangle(s*50.3, 25.45, 9.2, 2.05), z+.03, "a34a45")
        m.cap(rectangle(s*50.3, -25.45, 9.2, 2.05), z+.03, "a34a45")
        m.cap(rectangle(0, s*24.6, 109.7, .5), z+.07, white)
        m.cap(rectangle(s*54.86, 0, .5, 48.77), z+.07, white)
        # Goals. Lidar puts the crossbars 109.6 m apart and 3 m up.
        m.column(s*56.6, 0, z, .16, 2.75, "ece8d5", 6)
        m.wire((s*56.6, 0, z+2.7), (s*54.86, 0, z+3.05), .13, "f3efdc")
        m.wire((s*54.86, -2.82, z+3.05), (s*54.86, 2.82, z+3.05), .11, "f3efdc")
        for e in (-1, 1):
            m.wire((s*54.86, e*2.82, z+3.05), (s*54.86, e*2.82, z+12.2), .1, "f3efdc")
    for j in range(-10, 11):
        m.cap(rectangle(j*4.572, 0, .3 if j % 2 else .42, 48.77), z+.05, white)
    if m.detail:
        for j in range(-49, 50):
            if j % 5:
                for y in (-23.7, -6.1, 6.1, 23.7):
                    m.cap(rectangle(j*.9144, y, .16, .7), z+.06, white)
        for s in (-1, 1):
            m.cap(rectangle(0, s*27.2, 46, 3.1), z+.02, "9fbf98")
    # Field-level terrace and its dark canopies along the east wall.
    for j in range(4):
        m.box(69.1, -19.5+13*j, 3.05, 3.1, 11.6, .28, "3b3c3f")
        if m.detail:
            for e in (-5, 0, 5):
                m.box(67.9, -19.5+13*j+e, .3, .16, .16, 2.75, STEEL, bottom=False, top=False)


def lower_bowl(m):
    n = len(FOOT)
    for i in range(n):
        j = (i+1) % n
        (a0, r0, z0), (a1, r1, z1) = FOOT[i], FOOT[j]
        (_, s0, h0), (_, s1, h1) = CREST[i], CREST[j]
        a, b, c, d = polar(a0, r0), polar(a1, r1), polar(a1, s1), polar(a0, s0)
        mid = a0+3.75
        if mid < 60 or mid > 217 or 82 < mid < 121:
            tint = RED if mid > 217 or mid < 40 else ROSE
        else:
            tint = SILVER
        bank(m, a, b, c, d, (z0, z1), (h0, h1), tint, 7)
        # Players' tunnel in the west stand and the two corner gates.
        if a0 in (142.5, 172.5, 180, 210):
            low, high = (z0+z1)/2, (h0+h1)/2
            x, y = (.56, 1) if a0 in (142.5, 172.5) else (0, .44)
            slab(m, a, b, c, d, low, high, .02, .5, x, y, INK, .28)
            for e in (x, y):
                p, q = along(a, b, e), along(d, c, e)
                end = along(p, q, .53)
                m.beam(lift(p, low+.35), lift(end, low+(high-low)*.53+.35), .42, PALE, 4)


def middle_deck(m):
    """Raked deck over a shaded concourse, with the club balcony tucked between."""
    ribbon = display("8c3034")
    last = len(MIDDLE)-2
    for i, (one, two) in enumerate(zip(MIDDLE, MIDDLE[1:])):
        a, b = polar(*one[:2]), polar(*two[:2])
        d, c = polar(*one[2:4]), polar(*two[2:4])
        mid = (one[0]+two[0])/2
        north = mid > 52
        bank(m, a, b, c, d, (23.35, 23.35), (one[4], two[4]), SILVER if north else ROSE, 5)
        slab(m, a, b, c, d, 23.35, (one[4]+two[4])/2, .3, .46, .43, .59, INK, .3)
        # Front beam, lit ribbon and the soffit.
        wall(m, b, a, 21.2, 23.35, PALE)
        o, p = polar(one[0], one[1]-.14), polar(two[0], two[1]-.14)
        wall(m, p, o, 21.75, 22.85, ribbon)
        e, f = polar(one[0], one[1]+7), polar(two[0], two[1]+7)
        m.quad(lift(a, 21.2), lift(b, 21.2), lift(f, 21.2), lift(e, 21.2), SHADE)
        # Balcony row under the deck. Its height is judged from photographs.
        g, h = polar(one[0], one[1]+1.1), polar(two[0], two[1]+1.1)
        wall(m, h, g, 16.1, 17.5, PALE)
        m.quad(lift(h, 17.5), lift(g, 17.5), lift(e, 19.4), lift(f, 19.4), seats(RED))
        m.quad(lift(g, 16.1), lift(h, 16.1), lift(f, 16.1), lift(e, 16.1), SHADE)
        wall(m, f, e, 11.8, 21.2, glass("494a49"))
        k, l = polar(one[0], one[1]-.6), polar(two[0], two[1]-.6)
        m.quad(lift(l, 12.62), lift(k, 12.62), lift(e, 13.1), lift(f, 13.1), SHADE)
        if m.detail:
            for t in (.02, .5):
                x, y = along(g, h, t)
                m.box(x, y, 12.6, .55, .55, 8.6, CONCRETE, radians(mid), top=False, bottom=False)
        if i in (0, last):
            q, r, back = (a, d, e) if i == 0 else (b, c, f)
            top = one[4] if i == 0 else two[4]
            pts = [lift(q, 21.2), lift(r, top-4.4), lift(r, top), lift(q, 23.35)]
            m.quad(*(pts if i == 0 else pts[::-1]), PALE)
            pts = [lift(q, 0), lift(back, 0), lift(back, 21.2), lift(q, 16)]
            m.quad(*(pts if i == 0 else pts[::-1]), CONCRETE)
        # The bare rim, wherever no higher structure sits on it.
        if -53 < mid < 53 or mid < -126:
            top = 36.7 if -20 < mid < 20 else 35.3
            u, v = polar(one[2], one[3]+.55), polar(two[2], two[3]+.55)
            curb(m, d, c, v, u, min(one[4], two[4])-.5, top, PALE, close=(0, 1))
            exterior(m, u, v, 0, top-1.2, 4)


def exterior(m, a, b, base, top, bays):
    """Concrete frame around open ramps. The bay rhythm is illustrative."""
    wall(m, a, b, base, top+1.2, CONCRETE)
    w = m.wall(a, b)
    levels = [(11.5, 4.2), (17.6, 4.2), (23.7, 4.2)] if top < 40 else [(17.4, 4.6), (24, 4.6), (30.6, 4.6), (37.2, 4.6)]
    for z, h in levels:
        w.panel(w.length/2, z, w.length, h, "615e59", .1)
    count = bays if m.detail else 2
    for j in range(count):
        s = w.length*(j+.5)/count
        w.panel(s, base, 1.15 if m.detail else 1.5, top-base, PALE, .5)
        if m.detail:
            for e in (-1, 1):
                p, q = w.xy(s+e*.575, .5), w.xy(s+e*.575, 0)
                wall(m, *((p, q) if e > 0 else (q, p)), base, top, SHADE)


def north_deck(m):
    """The 2003 third tier floats above a glazed row of suites."""
    last = len(UPPER)-2
    for i, (one, two) in enumerate(zip(UPPER, UPPER[1:])):
        a, b = polar(*one[:2]), polar(*two[:2])
        d, c = polar(*one[2:]), polar(*two[2:])
        bank(m, a, b, c, d, (39.9, 39.9), (50.4, 50.4), "c5c5c2", 5)
        slab(m, a, b, c, d, 39.9, 50.4, .22, .37, .44, .58, INK, .3)
        wall(m, b, a, 37.7, 39.95, PALE)
        e, f = polar(one[0], one[1]+3.2), polar(two[0], two[1]+3.2)
        m.quad(lift(a, 37.7), lift(b, 37.7), lift(f, 37.7), lift(e, 37.7), SHADE)
        wall(m, f, e, 31.2, 37.7, glass("4c5a60"))
        g, h = polar(one[0], one[1]-1.5), polar(two[0], two[1]-1.5)
        m.quad(lift(h, 31.7), lift(g, 31.7), lift(e, 31.7), lift(f, 31.7), SHADE)
        w = m.wall(f, e)
        for j in range(4):
            if (i*5+j*3) % 7 in (0, 3):
                w.panel(w.length*(j+.5)/4, 33.3, w.length*.17, 1.9, window("6b665a"), .12)
        w.panel(w.length/2, 35.9, w.length, .5, PALE, .14)
        if m.detail:
            for j in range(5):
                w.panel(w.length*(j+.03)/5, 31.7, .28, 6, SHADE, .2)
        u, v = polar(one[2], one[3]+.6), polar(two[2], two[3]+.6)
        curb(m, d, c, v, u, 48.8, 52, PALE, close=(0, 1))
        exterior(m, u, v, 7, 50.8, 3)
        if i in (0, last):
            q, r, back = (a, d, e) if i == 0 else (b, c, f)
            pts = [lift(q, 37.7), lift(r, 44.5), lift(r, 50.4), lift(q, 39.95)]
            m.quad(*(pts if i == 0 else pts[::-1]), PALE)
            pts = [lift(back, 7), lift(r, 7), lift(r, 46), lift(back, 38.8)]
            m.quad(*(pts if i == 0 else pts[::-1]), SHADE)


def suites(m):
    """Three stacked dark glass bands under one long white roof."""
    last = len(SUITES)-2
    pane, frame = glass("38454c"), "777b7d"
    for i, (one, two) in enumerate(zip(SUITES, SUITES[1:])):
        a, b = polar(*one[:2]), polar(*two[:2])
        d, c = polar(*one[2:]), polar(*two[2:])
        tower = i < 2
        base = 5 if tower else 30.5
        wall(m, b, a, base, 47.9, frame)
        front = m.wall(b, a)
        n = 4
        for k, (z, h) in enumerate(((32.7, 3.2), (37, 3.1), (41.2, 3))):
            front.panel(front.length/2, z, front.length, h, pane, .1)
            for j in range(n):
                if (i*7+j*3+k*5) % 9 in (1, 4):
                    front.panel(front.length*(j+.5)/n, z+.5, front.length*.16, 1.8, window("777064"), .2)
            if tower:
                front.panel(front.length/2, z-.3, front.length, .75, "e5e3dc", .3)
        if m.detail:
            for j in range(6):
                front.panel(front.length*(j+.02)/6, 32.4, .16, 12, "555c60", .24)
        m.quad(lift(d, 46.3), lift(c, 46.3), lift(b, 46.3), lift(a, 46.3), "dedcd5")
        # Inside faces of the parapet, so the roof reads as a shallow tray.
        wall(m, a, b, 46.3, 47.9, PALE)
        wall(m, c, d, 46.3, 47.9, PALE)
        base = 4 if tower else 14
        wall(m, d, c, base, 47.9, CONCRETE)
        back = m.wall(d, c)
        for k, z in enumerate((27.6, 32.4, 37.2, 42)):
            back.panel(back.length/2, z, back.length, 2.5, glass("515d62"), .1)
            for j in range(n):
                if (i*4+j*7+k*3) % 11 in (2, 6):
                    back.panel(back.length*(j+.5)/n, z+.3, back.length*.13, 1.7, window("777064"), .2)
        if m.detail:
            for j in range(4):
                back.panel(back.length*(j+.03)/4, 24, .7, 22, PALE, .3)
        if i in (0, last):
            q, r = (a, d) if i == 0 else (b, c)
            pts = [lift(q, 4), lift(r, 4), lift(r, 47.9), lift(q, 47.9)]
            m.quad(*(pts if i == 0 else pts[::-1]), "6d7072" if i == 0 else CONCRETE)
    # Low plant and the light banks on the roof, below 50 m.
    for a, r, w in ((-114, 107.5, 9), (-94, 105.5, 12), (-70, 108, 9)):
        m.box(*polar(a, r), 46.3, w, 4.6, 2.9, metal("979c9d"), radians(a+90), top="c1c3c0", bottom=False)
    for a in (-104, -80):
        x, y = polar(a, 100.6)
        rack(m, x, y, 47.6, radians(a+90), 9, 1.9, 6)


def rack(m, x, y, z, axis, width, height, lamps):
    """A floodlight bank facing the pitch, dark steel behind the lamps."""
    ux, uy = cos(axis), sin(axis)
    m.box(x, y, z, width, 1.1, height, STEEL, axis)
    away = 1 if -uy*x+ux*y > 0 else -1
    nx, ny = uy*away, -ux*away
    for j in range(lamps if m.detail else 2):
        t = (j+.5)/(lamps if m.detail else 2)-.5
        size = width/lamps*.72 if m.detail else width*.42
        px, py = x+ux*t*width+nx*.6, y+uy*t*width+ny*.6
        hx, hy = ux*size/2, uy*size/2
        p, q = (px-hx, py-hy), (px+hx, py+hy)
        if away < 0:
            p, q = q, p
        # Two rows, wound so the lamps look back at midfield.
        for zz in (z+height*.14, z+height*.56):
            wall(m, q, p, zz, zz+height*.3, lit("fff3d6"))


def masts(m):
    """Lamp positions and tops come from isolated returns above each rim."""
    for x, y, axis, width, foot, top in ((1, 112.6, 0, 19.6, 49, 60.4), (-82.2, 96.6, radians(31), 15, 40, 60.3),
                                       (86.4, 87.4, radians(-27), 14.6, 5, 60.4), (92.2, -89.2, radians(45), 9.6, 16, 50.4)):
        ux, uy = cos(axis), sin(axis)
        under = top-2.7
        legs = []
        for s in (-1, 1):
            lx, ly = x+ux*s*width*.26, y+uy*s*width*.26
            m.beam((lx, ly, foot), (lx, ly, under+.2), .42, STEEL, 4)
            legs.append((lx, ly))
        n = max(1, round((under-foot)/8))
        for j in range(n):
            z0, z1 = foot+(under-foot)*j/n, foot+(under-foot)*(j+1)/n
            for p, q in (legs, legs[::-1]):
                m.wire(lift(p, z0), lift(q, z1), .13, "4a5054")
        for s in (-1, 1):
            rack(m, x+ux*s*width*.26, y+uy*s*width*.26, under, axis, width*.46, 2.7, 5)
        m.light(x*.93, y*.93, top-1, 34, "fff1d2")
    for x in (-36, 0, 36):
        for y in (-15, 15):
            m.light(x, y, 5, 27, "fff0d0")


def west_end(m):
    """Open plaza over the team rooms. Sanford Drive's separate bridge deck starts just west."""
    ring = [polar(a, r) for a, r, _ in CREST[22:29]]
    plaza = [(-105.5, 28), (-105.5, -49)]
    deck = ring + plaza[::-1]
    # The crest runs north to south, so the outline is already counterclockwise.
    m.cap(deck, 11.28, "d5cec0")
    street = [ring[0]]+plaza+[ring[-1]]
    for p, q in zip(street, street[1:]):
        wall(m, p, q, -6, 12.3, CONCRETE)
        wall(m, q, p, 11.28, 12.3, PALE)
    face = m.wall(*plaza)
    face.panel(face.length/2, 3.4, face.length*.96, 4.6, glass("4c575b"), .1)
    for j in range(13 if m.detail else 7):
        s = face.length*(j+.5)/(13 if m.detail else 7)
        face.panel(s, -6, 1.1, 17.4, PALE, .3)
    for j in (2, 5, 9):
        face.panel(face.length*(j+1)/13, 4.4, 3.4, 2.3, window("777064"), .2)
    # The board: 32 m wide between 16.2 and 35.6 m, standing on four piers.
    m.box(-102.1, .8, 16.2, 2.6, 32.2, 19.4, "55585a")
    m.quad((-100.7, -14.4, 17.2), (-100.7, 16, 17.2), (-100.7, 16, 31.6), (-100.7, -14.4, 31.6), display("9aa9ae"))
    m.quad((-100.7, -14.4, 32.2), (-100.7, 16, 32.2), (-100.7, 16, 35), (-100.7, -14.4, 35), "33373a")
    for y in (-11.5, -3.3, 4.9, 13.1):
        m.box(-102.1, y, 11.2, 1.7, 1.7, 5.1, PALE, top=False, bottom=False)
    flag(m, -97, 26, 11.3, 15, 1.5)
    for a in (12, 25):
        m.column(*polar(a, 125.2 if a < 20 else 127.7), 35, .14, 9.5, "e9e6dc", 6, .08)


def ramps(m):
    """Stair and ramp blocks that close the two ends of the north side."""
    def block(ring, base, top, floors, tint=CONCRETE):
        m.prism(ring, base, top, tint, "b9b3a8")
        for w in m.walls(ring):
            if w.length > 5:
                for z in floors:
                    w.panel(w.length/2, z, w.length-1.5, 2.3, INK, .12)
    block([(-93.1, 64.1), (-84.7, 67.5), (-91.4, 81.5), (-103.8, 75.1)], 4, 39.1, (17, 21.5, 26, 30.5, 35))
    block([(-85.6, 69.3), (-78.0, 72.9), (-82.3, 81.9), (-89.4, 77.4)], 4, 50.1, ())
    block([(-86.7, 79.8), (-82.3, 81.9), (-88.7, 95.5), (-93.1, 93.4)], 4, 41, ())
    m.prism([(82.2, 93.3), (93.4, 90.8), (94.3, 100.7), (73.7, 101.9), (70.3, 98.7)], 4, 38.8, CONCRETE, "b9b3a8")
    block([(73.7, 101.9), (89.4, 101.6), (88.1, 107.7), (69.8, 107.9)], 4, 49.6, (18, 23, 28, 33))
    # Southeast gate plaza and the small block at its northern edge.
    rim = [polar(a, r+.6) for a, r in ((-37.5, 124.8), (-30, 127.2), (-22.5, 126.8), (-15, 123.4))]
    m.cap(SOUTHEAST + rim[::-1], 24.75, "d0c6b5")
    for p, q in zip([rim[0]]+SOUTHEAST, SOUTHEAST+[rim[-1]]):
        wall(m, p, q, 2, 25.8, CONCRETE)
        wall(m, q, p, 24.75, 25.8, PALE)
    m.prism(GATE, 20, 28.9, CONCRETE, "dfdcd4")


SOUTHEAST = [(129.3, -84.6), (147.9, -53.7), (135.1, -26.6)]
GATE = [(120.6, -30.5), (134.6, -26.8), (123.6, -1.2), (121.4, -8.6)]


def build(m):
    pitch(m)
    lower_bowl(m)
    middle_deck(m)
    north_deck(m)
    suites(m)
    west_end(m)
    ramps(m)
    masts(m)
