"""One Bloor East, Toronto. A glass core wrapped by four pinwheeling balconies.

Local axes follow Bloor Street: +X runs east along Bloor, +Y runs north toward it.
Plate edges are adapted from City of Toronto 3D Massing 2026, building 2223.
"""
from art import circle, curtain, glass, metal, warm

PLACE = dict(name="One Bloor East", at=[-79.3862, 43.67], angle=17.1,
             group="attraction", view=[3, -8, 104, 16.6, 58, 24], detail=65,
             replace=[[(-24.8, -54.6), (25.1, -54.6), (25.6, -34.4), (26, -17.1), (39.4, -17.1),
                       (39.5, 17.4), (20, 22.7), (8, 22.3), (-4, 21.5), (-25.2, 21.5), (-25.3, -27.3)]],
             lot=dict(surface="plaza",
                      ground=[(-26.2, -55.5), (26, -55.5), (26.6, -34.9), (26.9, -18), (40.1, -18),
                              (40.1, 18), (20.2, 23.5), (7.8, 23.1), (-4, 22.4), (-26.2, 22.4)]))

# Balcony ends on each of the 72 tower levels, bottom to top, in decimetres.
# B1, B2 and E1 step along the north face. G1 starts the next balcony past the
# glass slot. W1, W2, E2 and G2 do the same on the west face. The south and
# east faces are the same plan turned by half a circle.
B1 = [-50, -53, -56, -59, -62, -65, -68, -70, -73, -75, -77, -79, -80, -82, -82, -83, -83, -82,
      -81, -80, -79, -77, -75, -73, -70, -67, -64, -61, -58, -55, -52, -48, -45, -41, -37, -33,
      -30, -27, -23, -20, -17, -14, -11, -9, -7, -6, -5, -5, -5, -5, -6, -7, -9, -11, -13, -16,
      -19, -22, -26, -30, -34, -39, -44, -49, -54, -59, -65, -71, -81, -90, -100, -111]
B2 = [22, 24, 26, 28, 29, 31, 32, 32, 32, 32, 32, 30, 29, 27, 25, 23, 20, 17, 14, 11, 9, 6, 4,
      2, 0, -1, -2, -3, -3, -3, -2, -2, 0, 1, 3, 6, 8, 11, 14, 17, 21, 24, 28, 33, 37, 41, 45,
      49, 53, 57, 60, 63, 65, 67, 68, 69, 69, 68, 66, 64, 61, 57, 52, 46, 39, 31, 22, 11, -8,
      -27, -51, -79]
E1 = [96, 93, 91, 88, 85, 83, 81, 79, 77, 75, 73, 72, 71, 70, 69, 69, 69, 69, 69, 70, 71, 72,
      74, 75, 77, 79, 80, 82, 84, 86, 88, 90, 92, 94, 96, 98, 99, 100, 101, 102, 103, 104, 105,
      105, 106, 106, 106, 106, 106, 105, 105, 104, 104, 103, 102, 101, 99, 97, 96, 94, 91, 89,
      86, 84, 81, 77, 74, 70, 65, 59, 53, 46]
G1 = [163, 166, 168, 170, 172, 174, 176, 177, 178, 178, 179, 179, 179, 179, 179, 178, 177, 176,
      175, 174, 173, 171, 170, 168, 166, 165, 163, 161, 159, 158, 156, 154, 152, 150, 149, 147,
      145, 144, 142, 141, 139, 138, 137, 136, 134, 133, 133, 132, 131, 131, 131, 131, 131, 131,
      132, 133, 134, 135, 137, 138, 140, 142, 144, 146, 148, 151, 153, 157, 161, 165, 170, 176]
W1 = [-110, -102, -95, -89, -82, -76, -70, -65, -59, -55, -50, -46, -42, -39, -36, -34, -32,
      -31, -30, -30, -31, -31, -33, -34, -37, -39, -42, -45, -48, -52, -56, -60, -64, -69, -74,
      -79, -83, -88, -92, -97, -101, -105, -109, -113, -116, -119, -121, -123, -125, -126, -127,
      -128, -128, -127, -127, -126, -124, -122, -120, -118, -115, -112, -108, -105, -101, -97,
      -93, -89, -82, -76, -70, -63]
W2 = [-13, 0, 11, 20, 29, 36, 41, 46, 50, 52, 54, 54, 54, 53, 51, 48, 44, 40, 35, 30, 25, 19,
      14, 9, 4, -1, -5, -9, -12, -16, -18, -21, -24, -26, -29, -31, -32, -33, -34, -34, -33,
      -32, -31, -29, -26, -24, -20, -17, -13, -10, -6, -3, 0, 3, 6, 8, 9, 11, 12, 12, 12, 12,
      11, 10, 8, 6, 4, 1, -5, -10, -17, -25]
E2 = [66, 70, 73, 75, 78, 80, 82, 83, 84, 86, 86, 87, 87, 87, 87, 86, 86, 85, 84, 83, 81, 80,
      78, 76, 74, 72, 70, 68, 66, 64, 62, 60, 59, 57, 55, 53, 52, 50, 49, 48, 47, 47, 46, 46,
      45, 45, 45, 46, 46, 47, 48, 49, 50, 51, 52, 53, 55, 56, 58, 60, 62, 64, 66, 68, 70, 72,
      74, 77, 81, 85, 89, 93]
G2 = [154, 149, 145, 142, 138, 135, 132, 129, 126, 123, 121, 118, 116, 115, 113, 112, 111, 111,
      110, 111, 111, 112, 114, 115, 117, 120, 122, 125, 128, 131, 134, 137, 141, 144, 148, 152,
      155, 158, 161, 165, 167, 170, 173, 175, 177, 179, 181, 182, 183, 184, 184, 184, 184, 183,
      182, 181, 179, 177, 175, 172, 170, 166, 163, 160, 156, 152, 148, 144, 137, 130, 122, 114]

LEVELS = len(B1)
BASE, TOP = 34, 257.3        # first balcony (estimated) and surveyed overall height
STEP = (TOP-BASE)/(LEVELS-1)
CROWN = 66                   # the fritted screen runs unbroken from here up

FRIT = "dce7ea"
FRIT_EDGE = "bccdd3"
DECK = "8fa1a8"
SCREEN = metal("d5e2e6")
CORE = curtain("4d7482")
SHOP = curtain("6f949b")
RECESS = curtain("3f5c67")
STONE = "d9d7cf"
STEEL = metal("8d9ba1")

BOX = [(-10.9, -14.3), (16.7, -14.3), (16.7, 17.9), (-10.9, 17.9)]


def turned(path):
    """Half a turn about the middle of the tower."""
    return [(5.8-x, 3.6-y) for x, y in path]


def balconies(i, fine):
    """Four open outlines, each from glass to glass around one corner, counterclockwise."""
    b1, b2, e1, g1, w1, w2, e2, g2 = (t[i]/10 for t in (B1, B2, E1, G1, W1, W2, E2, G2))
    if fine:
        a = [(e1, 17.9), (e1-.5, 19), (e1-1.7, 19.65), (b2, 19.7), (b2-.7, 20.6),
             (b1, 20.6), (b1-.7, 21.5), (-12.6, 21.5), (-12.6, g2+1.5), (-12.1, g2+.5), (-10.9, g2)]
        b = [(-10.9, e2), (-12.1, e2-.5), (-12.6, e2-1.3), (-12.7, w2), (-13.6, w2-.7),
             (-13.6, w1), (-14.5, w1-.7), (-14.5, -16.1), (5.8-g1-1.5, -16.1),
             (5.8-g1-.4, -15.4), (5.8-g1, -14.3)]
    else:
        a = [(e1, 17.9), (e1-1, 19.6), (-12.6, 21.5), (-12.6, g2+1), (-10.9, g2)]
        b = [(-10.9, e2), (-12.6, e2-1), (-14.5, -16.1), (5.8-g1-1, -16.1), (5.8-g1, -14.3)]
    return [a, b, turned(a), turned(b)]


def strip(m, low, high, z, top, tint):
    for a, b, c, d in zip(low, low[1:], high, high[1:]):
        m.quad((*a, z), (*b, z), (*d, top), (*c, top), tint)


def corners():
    """The glass box corner that closes the back of each balcony outline."""
    return [(-10.9, 17.9), (-10.9, -14.3), (16.7, -14.3), (16.7, 17.9)]


def tower(m):
    m.prism(BOX, 13.5, TOP, CORE, cap=False)

    # Amenity storey. Glass fills the corners out to the lines of the first balconies.
    for path in balconies(0, m.detail):
        strip(m, path, path, 28 if path[0][1] < 17 else 13.5, BASE, SHOP)

    for i in range(CROWN-1):
        z = BASE+i*STEP
        for path, back in zip(balconies(i, m.detail), corners()):
            strip(m, path, path, z-.25, z+1.15, FRIT)
            m.cap(path+[back], z+1.15, DECK if m.detail else FRIT_EDGE)

    # Fritted screen. It follows the last measured plates as the glass slots flare open.
    levels = range(CROWN, LEVELS) if m.detail else (CROWN, CROWN+2, LEVELS-1)
    rings = [balconies(i, m.detail) for i in levels]
    heights = [BASE+i*STEP for i in levels]
    for low, high, z, top in zip(rings, rings[1:], heights, heights[1:]):
        for a, b in zip(low, high):
            strip(m, a, b, z, top, SCREEN)
            if m.detail:
                for (p, q), (r, s) in zip(zip(a, a[1:]), zip(b, b[1:])):
                    n = int(((q[0]-p[0])**2+(q[1]-p[1])**2)**.5/3.4)
                    for k in range(1, n+1):
                        t = k/(n+1)
                        m.wire((p[0]+(q[0]-p[0])*t, p[1]+(q[1]-p[1])*t, z),
                               (r[0]+(s[0]-r[0])*t, r[1]+(s[1]-r[1])*t, top), .035, "9eb1b9")
    roof(m, rings[-1])


def roof(m, screen):
    inner = [(-9.8, -13.2), (15.6, -13.2), (15.6, 16.8), (-9.8, 16.8)]
    deck = TOP-3.2
    m.cap(BOX, TOP, FRIT_EDGE, [inner[::-1]])
    for path, back in zip(screen, corners()):
        m.cap(path+[back], TOP, FRIT)
    m.prism(inner[::-1], deck, TOP, "c3ced1", cap=False)
    m.cap(inner, deck, "e9ebe7")
    # Sunken plant bay, stair and vents, then the parked window-cleaning crane.
    m.box(-4.6, 13.4, deck, 9, 5.6, .12, "4a565b")
    m.column(-4.2, 13.4, deck+.12, 1.9, .5, "9aa7ab", 12 if m.detail else 6)
    m.box(9, 5, deck, 4.2, 3, 2.3, "ccd2d1")
    m.box(5.6, 6, deck, 1.6, 1.6, 3.4, STEEL)
    m.beam((6.8, 7.4, TOP+.35), (-8.6, -10.4, TOP+.35), .38, "dfe4e4", 4)
    if m.detail:
        m.column(-4.2, 13.4, deck+.62, .5, .3, "4a565b", 8)
        for x, y in ((1, -10), (4.5, -9.4), (12, -3), (11.6, 12), (-6, 2), (-7.6, 5)):
            m.box(x, y, deck, 1.1, .8, .8, "b7c0c2")
        m.box(7.3, 8, TOP-.5, 1.8, 1.4, 1, STEEL, .86)


# Podium decks rise to the west and south. The northwest corner peels back floor by floor.
WEST = [
    (17.1, [(-21.7, 21.5), (-21.7, 17.6), (-25.2, -22.4), (-25, -24.4), (-22.8, -34.8), (-23.8, -44.8), (-24.8, -45.6)]),
    (20.7, [(-18.3, 21.5), (-18.3, 13.7), (-24.6, -18.3), (-24.5, -21), (-22.5, -36.9), (-23.8, -46.9), (-24.8, -47.6)]),
    (24.3, [(-15.6, 21.5), (-14.9, 18.2), (-14.9, 9.6), (-23.6, -14.1), (-22.3, -39.1), (-23.8, -48.9), (-24.8, -49.6)]),
    (28.0, [(-10.9, 5.7), (-12.9, 4.9), (-20.9, -6.9), (-22.1, -10.2), (-22.3, -42), (-23.8, -50.9), (-24.8, -51.6)]),
]
WAVE = [8, 11.9, 15.4, 19]
NORTH = [[(24, 20.2), (16.3, 19.7)], [(27.6, 19.4), (16.1, 19.4)],
         [(30.9, 18.6), (16.6, 19.5)], [(30, 18.5), (18.4, 19.4)]]
GLASS_LINE = [(-20.2, -53.4), (3.4, -53.4), (3.4, -16.4), (17, -16), (28, -14.2), (34.8, -14.2),
              (34.8, 16.2), (16.7, 17.8), (-10.9, 17.8), (-10.9, 3.4), (-19.2, -8.4), (-20.4, -12)]


def podium(m):
    shop = [(-22.9, -54.2), (25, -54.2), (25, -34.5), (26, -34.4), (26, -17.1), (36, -17.1), (36, 16.7),
            (18.5, 20.3), (-23.4, 20.1), (-23.4, -27), (-21.6, -33), (-21.8, -43.4)]
    m.prism(shop, 0, 12.4, SHOP, cap=False)
    fascia = [(-24.8, -54.6), (25.1, -54.6), (25.2, -34.5), (26.1, -34.4), (26.2, -17.1), (36.1, -17.1),
              (36.1, 17.6), (18.5, 21.4), (-1.9, 20.6), (-2.8, 21.5), (-25.2, 21.5), (-25.3, -27.3),
              (-23.3, -32.8), (-23.5, -42.7), (-24.8, -43.6)]
    m.prism(fascia, 12.4, 13.7, FRIT, cap=STONE, bottom=m.detail)
    # Street canopy, a blank glass shelf along Yonge and Bloor. The bow on the
    # Bloor side is estimated from the overhead view.
    shelf = fascia[:4]+[(26, -17.2), (39.4, -17.2), (39.5, 17.4), (20, 22.7), (8, 22.3), (-4, 21.5)]+fascia[10:]
    m.prism(shelf, 5.3, 5.75, metal("a9bfc2"), cap=glass("7f9ca3"), bottom=m.detail)

    m.prism(GLASS_LINE, 13.7, 27, RECESS, cap=False)
    for (z, west), wave, north in zip(WEST, WAVE, NORTH):
        south = [(-24.8, -54.6), (4.5, -54.6), (4.6, -18.5), (5.3, -17.9), (wave, -17.7),
                 (wave+8, -15.5), (36, -15.4), (36.1, 17.6)]
        if not m.detail:
            west, south = west[:3]+west[4:5]+west[-1:], south[:3]+south[5:]
        path = west+south+north+[(17 if z == 28 else 16.2, 17.8)]
        if west[0][1] > 20:
            path = [(-12.6, 21.5)]+path
        tall = 1.5 if z == 28 else 1.2
        strip(m, path, path, z-.35, z+tall-.35, FRIT)
        m.cap(path+[(-10.9, 17.9)], z+tall-.35, STONE if z == 28 else DECK)
        if m.detail:
            m.cap((path+[(-10.9, 17.9)])[::-1], z-.35, DECK)

    street(m, shop)
    terrace(m)


def street(m, shop):
    """Blank shopfront bays, a few of them lit, in the same places at both scales."""
    for wall, n, seed in ((m.wall(shop[8], shop[9]), 10, 3), (m.wall(shop[7], shop[8]), 9, 1),
                          (m.wall(shop[0], shop[1]), 9, 5), (m.wall(shop[11], shop[0]), 2, 2)):
        step = wall.length/n
        for k in range(n):
            for z, h, row in ((.5, 4.5, 0), (6.5, 5.4, 1)):
                if (k*3+row*2+seed) % 5 < 2:
                    wall.panel((k+.5)*step, z, step*.8, h, warm("d8b98a"), .08)
            if m.detail:
                wall.box(k*step, 0, .22, .3, 12.4, STEEL, .1, top=False)
                wall.panel((k+.5)*step, 9, step, .1, STEEL, .11)
    if m.detail:
        # Main doors on Bloor and at the Yonge corner.
        for s in (16, 38):
            m.walls(shop)[7].box(s, 0, 4.2, .5, 3.2, metal("5d6a70"), .2)


def terrace(m):
    z = 29.15
    m.cap([(-21, -52.4), (-9.6, -52.4), (-9.6, -24), (-21, -14)], z+.05, "ebe9e1")
    # Pool court northeast, sun terrace south, both seen in the overhead view.
    m.cap(circle(26.6, 1.8, 4.6, 20 if m.detail else 10), z+.06, glass("4f9fb3"))
    m.cap([(21.2, -10.4), (29.4, -10.6), (29.4, -7), (21.2, -8)], z+.06, glass("63b3c0"))
    m.column(-11.8, -22.6, z+2.6, 3.2, .3, FRIT, 10)
    m.column(-11.8, -22.6, z, .35, 2.6, STEEL, 5, cap=False)
    for x, y, w, d in ((1.9, -36, 3.2, 30), (-19.8, -40, 1.6, 9), (-19.6, -21, 1.6, 9), (33.4, 4, 2.4, 20)):
        m.box(x, y, z, w, d, .8, "6f8757", bottom=False)
    for x, y, h in ((-13.7, -35.7, 4.5), (-7.8, -40.9, 4), (-13.8, -43, 4), (1.6, -28, 4.5), (2, -34, 5),
                    (1.6, -41, 5.5), (1.8, -48, 4.5), (33, 12, 5), (33.2, 5, 4.5), (33, -3, 5)):
        m.tree(x, y, z, h, "maple")
    # Service block and its two fans on the low roof southeast.
    m.box(14.6, -42, 13.7, 14, 22, 3.6, "cbc3b2", bottom=False)
    for x in (12, 18):
        m.column(x, -50, 17.3, 2.1, .7, "808a8c", 12 if m.detail else 6)
        if m.detail:
            m.column(x, -50, 18, .6, .15, "4b5457", 8)
    m.box(6.2, -36, 13.7, 1.6, 32, .7, "718a5b", bottom=False)
    if m.detail:
        for x, y in ((-17, -47), (-15, -48.4), (-10.8, -31), (-10.8, -34), (23, -4), (30.6, -3)):
            m.box(x, y, z+.05, 1.9, .7, .35, "f2f1ec", .4, bottom=False)
        m.column(-8, -47.5, z, 2.7, .7, "8a5f48", 12)
        m.column(-8, -47.5, z+.7, 1.2, .5, "c9ccc8", 8)


def build(m):
    podium(m)
    tower(m)
