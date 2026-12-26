"""Pérez Art Museum Miami, a raised deck and hanging gardens under one slatted canopy."""
from math import hypot, sin
from art import glass, leaf, metal, pavers, warm


# The deck stair to the bay is on +X and the park approach on -Y.
PLACE = dict(name="Pérez Art Museum Miami", at=[-80.18625006, 25.78602215], angle=25.6,
             group="attraction", view=[0, -3, 9, 18.6, 68, -58], detail=95,
             replace=[[-58.7, -36.4, 58.7, 36.4]])

CONCRETE = "d8d0c1"
SMOOTH = "cec7ba"
SHADE = "a59f94"
SOFFIT = "b9b1a3"
DECK = pavers("bdb5a6")
STEP = "c8c0b2"
TIMBER = "9a8a74"
PALE_SLAT = "e4e2da"
OAK = "8b6545"
ROOF = "ebe9e2"
DARK = metal("34363a")
PANE = glass("3c5560")
LIT = warm("a88f68")
LEAF = [leaf("4d7440"), leaf("668a45"), leaf("3c6340"), leaf("7b8f4b")]

# Heights above the lower ground on the bay side.
PLATFORM, TERRACE, SOFFIT_Z, GALLERY, LOW_ROOF, HIGH_ROOF = 3.75, 5.4, 8.9, 15.7, 19.12, 21.0
LOW, HIGH = 19.2, 20.5          # slat tops, middle bays and corner bays
LOW_BEAM, HIGH_BEAM = 20.1, 21.4

GALLERIES = [(-51, -32), (-25, -32), (-25, -27), (23.5, -27), (23.5, -32), (36.3, -32), (36.3, -7),
             (30, -7), (30, 18), (42.4, 18), (42.4, 32.2), (11, 32.2), (11, 29.1), (-16, 29.1),
             (-16, 32.2), (-50, 32.2), (-50, 3.3), (-29.5, 3.3), (-29.5, -14.5), (-51, -14.5)]
UPPER = [(-25, -21), (27.3, -21), (27.3, 26.6), (-32.5, 26.6), (-32.5, 17), (-42, 17), (-42, 8), (-25, 8)]
CROWN = [(-25, -18.5), (20.4, -18.5), (20.4, 18.75), (-16, 18.75), (-16, 26.6), (-32.5, 26.6),
         (-32.5, 17), (-42, 17), (-42, 8), (-16, 8), (-16, -8), (-25, -8)]


def slab(m, x0, y0, x1, y1, z, top, tint, cap=None, bottom=False):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, tint, top=cap, bottom=bottom)


def slat(m, x0, y0, x1, y1, top, tint, h=.34):
    """The ends and underside matter only up close."""
    if m.detail:
        slab(m, x0, y0, x1, y1, top-h, top, tint, bottom=True)
    else:
        m.quad((x0, y0, top), (x1, y0, top), (x1, y1, top), (x0, y1, top), tint)
        a, b = ((x0, y0), (x1, y0)) if x1-x0 > y1-y0 else ((x1, y0), (x1, y1))
        m.quad((*a, top-h), (*b, top-h), (*b, top), (*a, top), tint)


def canopy(m):
    def along_x(x0, x1, y0, y1, top, white=()):
        n = round((y1-y0)/1.52)
        for i in range(n):
            y = y0+(i+.5)*(y1-y0)/n
            cuts = [x0, x1]
            for a, b, c, d in white:
                if c < y < d:
                    cuts = [x0, a, b, x1]
            for j, (a, b) in enumerate(zip(cuts, cuts[1:])):
                pale = len(cuts) == 4 and j == 1
                if b-a > .1:
                    w = .62 if pale else .41
                    slat(m, a, y-w, b, y+w, top, PALE_SLAT if pale else TIMBER)
            # Offset boards in the lower layer vary the shade.
            if m.detail and i < n-1:
                for k in range(int((x1-x0)/6.1)):
                    if (k*7+i*5+int(x0+90)) % 11 < 4:
                        s = x0+3.05+k*6.1
                        slab(m, s-1.7, y+.45, s+1.7, y+1.03, top-.72, top-.48, TIMBER, bottom=True)

    def along_y(x0, x1, y0, y1, top):
        n = round((x1-x0)/1.52)
        for i in range(n):
            x = x0+(i+.5)*(x1-x0)/n
            slat(m, x-.47, y0, x+.47, y1, top, TIMBER)
            if m.detail and i % 3 != 1 and i < n-1:
                y = y0+4+(i*5 % 11)*(y1-y0-8)/10
                slab(m, x+.47, y-1.8, x+1.05, y+1.8, top-.72, top-.48, TIMBER, bottom=True)

    along_x(-58.7, -25.4, -36.4, -15.4, HIGH, [(-37.7, -25.4, -34, -17.5)])
    along_x(25.6, 58.7, -36.4, -15.4, HIGH, [(25.6, 37.6, -33.5, -17)])
    along_x(27.8, 58.7, 15.4, 26.8, HIGH)
    along_x(25.6, 58.7, 26.8, 36.4, HIGH)
    along_x(-58.7, -42.4, 3.9, 26.8, HIGH)
    along_x(-58.7, -25.4, 26.8, 36.4, HIGH)
    along_x(-25.2, 25.4, -37.4, -21.2, LOW)
    along_x(-25.2, 25.4, 26.8, 37.4, LOW)
    along_y(27.5, 58.7, -14.2, 14.2, LOW)
    along_y(-58.7, -25.2, -14.2, 2.7, LOW)

    def beam(x0, y0, x1, y1, top, depth=1.45, w=.52):
        if x0 == x1:
            slab(m, x0-w, y0, x0+w, y1, top-depth, top, SMOOTH, bottom=m.detail)
        else:
            slab(m, x0, y0-w, x1, y0+w, top-depth, top, SMOOTH, bottom=m.detail)
    for x in (-53, -43.6, -31.4):
        beam(x, -36.1, x, -15.3, HIGH_BEAM)
    for x, y in ((-53, 3.8), (-43, 3.8), (-31.2, 26.7)):
        beam(x, y, x, 36.1, HIGH_BEAM)
    for x in (29.9, 41.9, 54):
        beam(x, -36.1, x, -15.3, HIGH_BEAM)
        beam(x, 15.3 if x > 30 else 26.7, x, 36.1, HIGH_BEAM)
    for x in (-19.2, -7.1, 5.2, 17.3):
        beam(x, -37.1, x, -21, LOW_BEAM)
        beam(x, 26.6, x, 37.1, LOW_BEAM)
    for y in (-4.7, 4.3):
        beam(27.3, y, 58.4, y, LOW_BEAM)
    beam(-58.4, -4.7, -25, -4.7, LOW_BEAM)
    for x0, x1, y in ((-58.4, -25, -14.8), (-58.4, -42, 3.3), (27.3, 58.4, -14.8), (27.3, 58.4, 14.8)):
        beam(x0, y, x1, y, 21.2, 2.2)


def column(m, x, y, z, top, i):
    if not m.detail:
        m.box(x, y, z, .7, .92, top-z, SMOOTH, top=False, bottom=False)
        return
    # Many supports change to charcoal partway up.
    lo, hi = (11.2, 14.3) if i % 3 == 0 else (8.8, 12.2) if i % 3 == 1 else (13.7, 16.6)
    for a, b, tint in ((z, lo, SMOOTH), (lo, hi, DARK), (hi, top, SMOOTH)):
        m.box(x, y, a, .7, .92, b-a, tint, top=False, bottom=False)


def columns(m):
    spots = []
    for x in (-53, -43.3, -31.3, 29.9, 41.9, 54):
        spots += [(x, -34.2, 20), (x, 34.2, 20)]
    for x in (-19.2, -7.1, 5.2, 17.3):
        spots += [(x, -34.2, 18.7), (x, 34.2, 18.7)]
    spots += [(x, y, 20) for x in (-53, 54) for y in (-24.5, 24.5)]
    spots += [(x, y, 19) for x in (54, 43.4) for y in (-14.8, -4.7, 4.3, 14.8)]
    spots += [(-53, -14.8, 19), (-53, -4.7, 18.7), (-41, -4.7, 18.7), (-53, 3.3, 19), (41.9, -24.5, 20)]
    for i, (x, y, top) in enumerate(spots):
        column(m, x, y, 0, top, i)
    for x, y in ((-49, -30.4), (-38, -30.4), (-27, -30.4), (-49, -16), (-38, -16), (25.4, -30.4), (34.6, -30.4),
                 (34.6, -20), (34.6, -9), (13, 30.4), (27, 30.4), (40.6, 30.4), (40.6, 20),
                 (-48.3, 30.4), (-38, 30.4), (-27, 30.4), (-18, 30.4), (-48.3, 18), (-48.3, 5)):
        z = TERRACE if x < -22 and y > 9.5 else PLATFORM
        m.box(x, y, z, 1.05, .85, SOFFIT_Z-z, SMOOTH, top=False, bottom=False)


def deck(m):
    slab(m, -56.5, -35.4, 52.1, 36, 2.95, PLATFORM, SMOOTH, DECK, True)
    # Open parking, with its deep interior kept in shade.
    slab(m, -48, -27, 45, 28, .05, 2.95, "4b4b49", False)
    m.prism([(-56.4, 9.5), (-27, 9.5), (-27, 26), (-22, 26), (-22, 35.9), (-56.4, 35.9)],
            PLATFORM, TERRACE, SMOOTH, DECK)
    n = 4 if m.detail else 2
    for i in range(n):
        slab(m, -22+i*3/n, 26.6, -22+(i+1)*3/n, 35.5, PLATFORM, TERRACE-(i+1)*1.65/(n+1), STEP)
        slab(m, -40, 9.5-(i+1)*3/n, -29, 9.5-i*3/n, PLATFORM, TERRACE-(i+1)*1.65/(n+1), STEP)
    n = 10 if m.detail else 5
    for i in range(n):
        top = PLATFORM*(1-(i+1)/(n+1))
        x, y = 52.1+i*7.4/n, -35.4-i*7.4/n
        slab(m, x, -27, x+7.4/n, 20, .04, top, STEP)
        slab(m, -16, y-7.4/n, -4, y, .04, top, STEP)
    if m.detail:
        for x in (-43.3, -31.3, -19.2, -7.1, 5.2, 17.3, 29.9, 41.9):
            for y in (-30.5, 31.5):
                m.box(x, y, .05, .7, .7, 2.9, SHADE, top=False, bottom=False)
        for i in range(30):
            x = -55+i*3.65
            if not -17 < x < -3:
                m.box(x, -35.62, 2.5, .5, .5, .85, SHADE)
            m.box(x, 36.2, 2.5, .5, .5, .85, SHADE)

    def rail(a, b, z):
        length = hypot(b[0]-a[0], b[1]-a[1])
        for h, r in ((1.08, .055), (.55, .02)):
            m.wire((*a, z+h), (*b, z+h), r, metal("8c8a84"))
        k = max(1, round(length/4))
        for i in range(k+1):
            x, y = a[0]+(b[0]-a[0])*i/k, a[1]+(b[1]-a[1])*i/k
            m.wire((x, y, z), (x, y, z+1.08), .03, DARK)
    if m.detail:
        for a, b in (((-56.2, -35.1), (-16, -35.1)), ((-4, -35.1), (51.8, -35.1)), ((51.8, -35.1), (51.8, -27)),
                     ((51.8, 20), (51.8, 35.7)), ((51.8, 35.7), (-19, 35.7)), ((-56.2, -13.5), (-56.2, -35.1))):
            rail(a, b, PLATFORM)
        for a, b in (((-22, 35.7), (-56.1, 35.7)), ((-56.1, 35.7), (-56.1, 9.7)), ((-56.1, 9.7), (-40, 9.7))):
            rail(a, b, TERRACE)
        for x in (-16, -10, -4):
            m.wire((x, -35.4, PLATFORM+1), (x, -42.6, 1.1), .05, DARK)
        for y in (-27, -11.5, 4, 20):
            m.wire((52.1, y, PLATFORM+1), (59.3, y, 1.1), .05, DARK)


def glazing(m, a, b, z, h, bays, seed, frame=DARK, out=.05):
    """One dark sheet with isolated occupied rooms, shared by both levels."""
    face = m.wall(a, b)
    s, w = face.length/2, face.length/bays
    face.panel(s, z, face.length, h, PANE, out)
    for i in range(bays):
        if (i*7+seed*5+i*i*3) % 13 < 3:
            face.panel((i+.5)*w, z+.12, w-.28, h-.24, LIT, out+.05)
        if m.detail:
            face.box(i*w+.07, z, .14, .22, h, frame, out+.08)
    if m.detail:
        face.box(face.length-.07, z, .14, .22, h, frame, out+.08)
        for t in (z, z+h-.16):
            face.panel(s, t, face.length, .16, frame, out+.13)


def deep_window(m, a, b, s, z, w, h, seed):
    face = m.wall(a, b)
    face.panel(s, z, w, h, OAK, .05)
    face.panel(s, z+.28, w-.56, h-.56, LIT if seed else PANE, .1)
    if m.detail:
        for d in (-1, 1):
            face.box(s+d*(w/2-.1), z, .2, .4, h, OAK, .16)
        for t in (z, z+h-.2):
            face.box(s, t, w, .4, .2, OAK, .16)
        face.box(s, z, .1, .2, h, DARK, .14)


def museum(m):
    # Set back entrance floor.
    ground = [(-27, -22.5), (28, -22.5), (28, 26), (-27, 26)]
    m.prism(ground, PLATFORM, SOFFIT_Z, SMOOTH, cap=False)
    for i, (a, b) in enumerate((((-25, -22.5), (-4, -22.5)), ((1, -22.5), (27, -22.5)), ((28, -20), (28, 3)),
                                ((28, 9), (28, 24)), ((25, 26), (4, 26)), ((-27, 6), (-27, -19)))):
        bays = round(hypot(b[0]-a[0], b[1]-a[1])/2.1)
        glazing(m, a, b, PLATFORM+.12, 4.75, bays, i+2, OAK)

    # Projecting galleries, a single concrete outline.
    m.prism(GALLERIES, SOFFIT_Z, GALLERY, CONCRETE, "c9c3b7")
    m.cap(GALLERIES[::-1], SOFFIT_Z, SOFFIT)
    if m.detail:
        for x0, x1, y0, y1 in ((-50.5, -25.5, -31.6, -23), (-49.5, -27.5, 27, 31.8), (28.6, 35.8, -31.6, -7.4),
                               (30.3, 41.9, 18.4, 31.8), (-49.5, -27.5, 4, 26.5)):
            x = x0
            while x < x1:
                m.quad((x, y0, 8.86), (x, y1, 8.86), (x+.16, y1, 8.86), (x+.16, y0, 8.86), SHADE)
                x += 1.52
    glazing(m, (-24.4, -27), (-2.2, -27), 10.1, 4.9, 8, 3)
    glazing(m, (4.5, -27), (22.9, -27), 10.1, 4.9, 7, 1)
    glazing(m, (30, -5.8), (30, 16.8), 10.1, 4.9, 8, 4)
    glazing(m, (9.8, 29.1), (-15, 29.1), 10.1, 4.9, 9, 6)
    glazing(m, (-29.5, 2.4), (-29.5, -13.6), 10.1, 4.9, 6, 5)
    deep_window(m, (36.3, -32), (36.3, -7), 16, 10.3, 6.2, 3.7, 1)
    deep_window(m, (42.4, 18), (42.4, 32.2), 6.6, 10.5, 5.8, 3.4, 0)
    deep_window(m, (42.4, 32.2), (11, 32.2), 21, 10.7, 4.2, 3.1, 0)
    deep_window(m, (-16, 32.2), (-50, 32.2), 9, 10.7, 4.8, 3.1, 1)
    deep_window(m, (-50, 32.2), (-50, 3.3), 18, 10.3, 6.2, 3.7, 0)
    deep_window(m, (-51, -14.5), (-51, -32), 7, 10.4, 5.2, 3.4, 1)

    # Offices and education rooms open onto the gallery roof.
    m.prism(UPPER, GALLERY, LOW_ROOF, SMOOTH, ROOF)
    m.prism(CROWN, LOW_ROOF, HIGH_ROOF, "dedbd3", ROOF)
    for i, (a, b, n) in enumerate((((-24, -21), (26.3, -21), 17), ((27.3, -20), (27.3, 25.6), 15),
                                  ((26.3, 26.6), (-31.5, 26.6), 19), ((-25, 7), (-25, -20), 9),
                                  ((-42, 16), (-42, 9), 3))):
        glazing(m, a, b, GALLERY+.35, 2.7, n, i+1)
    # Condensers in the open roof well.
    slab(m, -41.2, 17.8, -34, 24.8, GALLERY, 19.7, "9b9d9b", "b7b9b6")
    for y in (19.6, 23):
        for x in (-39.4, -35.9):
            m.column(x, y, 19.7, 1.35, 2.05, metal("a9adac"), 10 if m.detail else 6, cap=DARK)
    if m.detail:
        for ring, top in ((CROWN, HIGH_ROOF), (UPPER, LOW_ROOF)):
            for a, b in zip(ring, ring[1:]+ring[:1]):
                m.wire((*a, top+.05), (*b, top+.05), .07, "bdbbb4")
        for x, y in ((-10, 12), (3, 13), (13, 9), (-3, 3), (6, -3), (12, -8), (-8, -10), (-20, -14),
                     (-22, 14), (-29, 11), (1, -14), (16, 2)):
            m.box(x, y, HIGH_ROOF, .9, .9, .42, "c3c4c0", bottom=False)
        for x0, x1, y in ((3, 19.5, 5), (3, 19.5, .5), (3, 19.5, -4), (-15.5, 20, -16.5)):
            slab(m, x0, y-.07, x1, y+.07, HIGH_ROOF, HIGH_ROOF+.12, "c9c8c2")
        for a, b in zip(GALLERIES, GALLERIES[1:]+GALLERIES[:1]):
            m.wire((*a, 16.72), (*b, 16.72), .04, DARK)


def gardens(m):
    """Planted sleeves hang at mixed lengths, with low beds on the deck below."""
    zones = [(38, 57, -33, -17, HIGH, 11), (33, 56, -12.5, 12.5, LOW, 13), (44.5, 57, 17, 34, HIGH, 8),
             (-23, 22, -35, -29.5, LOW, 11), (-14, 9, 31, 35, LOW, 6), (-56, -33, -12.5, 1, LOW, 10),
             (-57, -52, 6, 33, HIGH, 5), (-57, -52, -33, -17, HIGH, 5)]
    k = 0
    for x0, x1, y0, y1, top, count in zones:
        for i in range(count):
            k += 1
            x = x0+(x1-x0)*((i*.618+.21) % 1)
            y = y0+(y1-y0)*((i*.382+k*.071+.3) % 1)
            drop = 4.8+5.2*((k*.618) % 1)
            z = top-.45
            if m.detail:
                m.lathe(x, y, [(.34, z-drop), (.62, z-drop+.9), (.5, z-drop*.5), (.64, z-1.4), (.36, z)],
                        LEAF[k % 4], 7)
                m.column(x, y, z-drop-.3, .27, .34, DARK, 6)
            elif k % 3:
                m.column(x, y, z-drop-.3, .54, drop+.3, LEAF[k % 4], 3, cap=False)
    beds = [(38, -31, 7, 3), (47, -21, 4, 5), (37, 9, 3.2, 8), (46, 27, 4.6, 6), (10, -31.6, 14, 2.6),
            (-40, -9.4, 8, 4), (-1, 32, 9, 2.6)]
    for j, (x, y, w, d) in enumerate(beds):
        m.box(x, y, PLATFORM, w, d, .34, SMOOTH, top="5b513f", bottom=False)
        n = 7 if m.detail else 1
        for i in range(n):
            u = x+w*.8*((i+.5)/n-.5)
            v = y+d*.22*sin(i*2.4+j)
            r = .55+.25*((i*5+j*3) % 4)
            m.ellipsoid(u, v, PLATFORM+.7+r*.4, max(r*1.15, w/(2.6*n)), min(r, d*.4), r*1.1, LEAF[(i+j) % 4],
                        6 if m.detail else 4, 4 if m.detail else 3)
        if j in (0, 1, 3, 4):
            m.tree(x+w*.2, y, PLATFORM+.3, 5.2+j*.4, "palm")


def lights(m):
    for x, y in ((-38, -24), (31, -26), (-10, -31), (12, -31), (36, 25), (47, 0), (47, -24), (-45, -5),
                 (-42, 20), (-2, 32)):
        m.light(x, y, 7.4, 7.5, "ffc98c")


def build(m):
    slab(m, -56.5, -35.4, 59.6, 36, 0, .04, "aaa498")
    deck(m)
    columns(m)
    museum(m)
    canopy(m)
    gardens(m)
    lights(m)
