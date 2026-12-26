"""CAA Ed Mirvish Theatre, between Victoria Street and Yonge Street, Toronto.

Local +X runs north along Victoria Street, -Y faces Victoria Street and +Y
faces Yonge Street. The entrance wing crosses O'Keefe Lane on a bridge.
"""
from math import cos, hypot, pi, sin
from art import ashlar, brass, brick, glass, lit, metal, standing_seam, warm, washed

PLACE = dict(name="CAA Ed Mirvish Theatre", at=[-79.3794974, 43.6552102],
             angle=106.7266, group="attraction", detail=54,
             view=[2, -2, 12, 18.7, 54, -82], anchor=[0, 0, 27],
             replace=[[-28.12, -18.36, 28.0, 18.3], [16.12, 18.4, 24.0, 63.08]],
             lot=dict(ground=[[-29, -19.4], [28.35, -19.4], [28.35, 18.9], [24.2, 18.9],
                              [24.2, 64], [15.9, 64], [15.9, 18.9], [-29, 18.9]],
                      surface="plaza"))

# Survey: plan lines, stage top, roof centre and wing height.
SOUTH, STAGE, FRONT, NORTH = -28.12, -16.4, 11.82, 28.0
EAST, WEST = -18.36, 18.3
SET = -16.02                      # auditorium wall behind the Victoria Street front
TOP, RIDGE, WING = 25.5, 24.1, 14.1
# Judged by eye against those heights.
EAVE, STUCCO, BUFF = 21.2, 18.1, 19.6

GREY = brick("8f8578")
YELLOW = brick("bda277")
STONE = ashlar("cfc2a8")
RENDER = "c3b8a2"
TRIM = "d8cdb6"
TAN = "bfa47c"
PIER = brick("a9744c")
PLINTH = "3d3833"
GRAVEL = "9c958a"
MEMBRANE = "c3c3bd"
STRIPE = "96604c"
DUCT = metal("b9bdbc")
RUST = metal("76574a")
STEEL = metal("a9aeb0")
CANOPY = metal("34474d")
SEAM = standing_seam("d7dad8")
MAROON = "551d2b"
NAVY = "2a3358"
GOLD = brass("c39345")
CHARCOAL = "45474a"
WOOD = "6d3f28"
DARK = glass("28313a")
BULB = lit("ffd690")
POSTER = warm("8d7a63")


def span(m, x0, y0, x1, y1, z, top, tint, cap=None):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, tint, top=cap, bottom=False)


def upstand(m, ring, inner, z, top, tint, roof, coping):
    """Walls to the parapet, with a sunken deck and a coping between them."""
    m.sides(ring, z, ring, top, tint)
    m.cap(ring, top, coping, [inner[::-1]])
    m.sides(inner[::-1], top-.75, inner[::-1], top, tint)
    m.cap(inner, top-.75, roof)


def frame(face, s, z, w, h, edge, fill, out=.1, rim=.14):
    face.panel(s, z, w, h, edge, out)
    face.panel(s, z+rim, w-2*rim, h-2*rim, fill, out+.05)


def stage(m):
    x0, x1, y0, y1, t = SOUTH, STAGE, EAST, WEST, .42
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    inner = [(x0+t, y0+t), (x1-t, y0+t), (x1-t, y1-t), (x0+t, y1-t)]
    upstand(m, ring, inner, 0, TOP, GREY, GRAVEL, STONE)
    street, side, lane = m.wall(ring[0], ring[1]), m.wall(ring[3], ring[0]), m.wall(ring[2], ring[3])
    # A blind arch and shallow recesses on the tall blank street wall.
    street.arch(7.15, 7.1, 2.35, 6.3, TRIM, .07, 10 if m.detail else 5)
    if m.detail:
        street.arch(7.15, 7.32, 1.85, 5.8, RENDER, .12)
        for s in (2.1, 4.75, 9.55):
            street.panel(s, 7, .16, 13.8, brick("766d62"), .04)
        for z in (20.8, 23.6):
            street.panel(5.86, z, 11.7, .22, brick("766d62"), .05)
        for face in (side, lane):
            face.panel(face.length/2, 23.6, face.length, .2, brick("766d62"), .05)
        lane.panel(5.8, 0, 3.6, 4.4, metal("5d6264"), .06)
        lane.panel(5.8, 4.45, 3.9, .2, TRIM, .09)
    # Square ring of ventilation ducts on the deck.
    z, h = 24.75, .7
    for a, b, c, d, tint in [(-26.4, -15.8, -25.4, 13.8, DUCT), (-19.0, -15.8, -18, 13.8, RUST),
                             (-25.4, -15.8, -19, -14.8, DUCT), (-25.4, 12.8, -19, 13.8, RUST),
                             (-25.4, -3.6, -19, -2.5, DUCT), (-25.4, 3.2, -19, 4.3, RUST)]:
        span(m, a, b, c, d, z, z+h, tint)


def auditorium(m):
    ring = [(STAGE, SET), (18.2, SET), (NORTH, -7), (NORTH, WEST), (STAGE, WEST)]
    m.sides(ring, 0, ring, EAVE, GREY)
    # Low gable with a clipped north end, meeting the stage house at the south.
    a, b, c, d, e = [(x, y, EAVE) for x, y in ring]
    r, s = (STAGE, .5, RIDGE), (23.8, .5, RIDGE)
    m.quad(a, b, s, r, MEMBRANE)
    m.tri(b, c, s, MEMBRANE)
    m.tri(c, d, s, MEMBRANE)
    m.quad(d, e, r, s, MEMBRANE)
    m.box(3.4, .5, RIDGE-.04, 39.6, .8, .1, STRIPE, bottom=False)

    def roof(y):
        return EAVE+(RIDGE-EAVE)*(1-(abs(y-.5)/(16.52 if y < .5 else 17.8)))

    def duct(x0, y0, x1, y1, tint, lift=1.05):
        low = min(roof(y0), roof(y1))
        span(m, x0, y0, x1, y1, low+.02, max(roof(y0), roof(y1))+lift, tint)

    # Rusting ducts along the lane, silver ones above Victoria Street.
    for x0, x1, tint in [(-15.6, -11.2, DUCT), (-11.2, -3, RUST), (-3, 1.2, DUCT),
                         (12.6, 20.8, RUST), (20.8, 26.4, DUCT)]:
        duct(x0, 15.7, x1, 17.2, tint)
    duct(11.6, 11.4, 13, 15.7, RUST, .6)
    duct(20.2, 11, 22.6, 13, DUCT, .8)
    for x0, x1, tint in [(-12.6, -6, DUCT), (-6, 2.4, RUST), (2.4, 7.4, DUCT)]:
        duct(x0, -15.4, x1, -13.9, tint)
    duct(16.2, -12.2, 17.5, -7.2, RUST, .5)
    # Light vent housings that rise above the street front.
    span(m, -15.9, -15.9, -13, -13.9, EAVE-1, 24.9, "d5d2c8")
    span(m, 8.3, -15.9, 10.8, -13.9, EAVE-1, 24.2, "d5d2c8")
    if m.detail:
        for x, w in ((-14.45, 2.9), (9.55, 2.5)):
            for z in (21.6, 22.3, 23, 23.7):
                m.box(x, -14.9, z, w+.14, 2.14, .1, "a9a59b", bottom=False)
        # Service trusses at the two ends of the ridge.
        for x0, x1 in ((-16.2, -8.6), (18.6, 25.2)):
            for y in (0, 1):
                m.beam((x0, y, 24.95), (x1, y, 24.95), .07, STEEL, 4)
                for i in range(5):
                    q = x0+(x1-x0)*i/5
                    m.beam((q, y, 24.2), (q+(x1-x0)/5, 1-y, 24.95), .05, STEEL, 3)
        for face in m.walls(ring)[:4]:
            face.box(face.length/2, EAVE-.1, face.length, .34, .34, STONE, -.1)
        # Lane side: doors, iron escape and bricked-up openings.
        lane = m.wall((NORTH, WEST), (STAGE, WEST))
        for s in (17.5, 24, 30.5, 37):
            lane.panel(s, 8.2, 1.5, 3.1, brick("756b60"), .05)
            lane.panel(s, 13.9, 1.5, 2.8, brick("756b60"), .05)
            lane.panel(s, 0, 1.5, 2.5, metal("514a44"), .06)
        for z in (7.5, 13.2):
            lane.box(27.2, z, 21.5, 1.1, .14, metal("4a4b4c"), .56)
            m.beam(lane.pt(16.5, z+1.05, 1.08), lane.pt(37.9, z+1.05, 1.08), .05, metal("4a4b4c"), 4)
        m.beam(lane.pt(18, 7.6, .7), lane.pt(27, 13.3, .7), .16, metal("4a4b4c"), 4)
        m.beam(lane.pt(36, 2.4, .7), lane.pt(28, 7.6, .7), .16, metal("4a4b4c"), 4)


def victoria(m):
    # Lower stucco front in three unequal bays.
    span(m, STAGE, EAST, FRONT, SET, 0, STUCCO, RENDER, GRAVEL)
    # Buff brick entrance end, with the lower roof showing at its clipped corner.
    ring = [(FRONT, EAST), (NORTH, EAST), (NORTH, -7), (18.2, SET), (FRONT, SET)]
    m.sides(ring[:3]+[(FRONT, SET)], 0, ring[:3]+[(FRONT, SET)], BUFF, YELLOW)
    m.cap(ring, BUFF-.4, GRAVEL)
    span(m, FRONT, EAST-.05, NORTH, EAST+.4, BUFF-.45, BUFF+.06, STONE)
    span(m, NORTH-.42, EAST+.4, NORTH+.02, -7, BUFF-.45, BUFF+.06, STONE)

    face = m.wall((STAGE, EAST), (NORTH, EAST))
    for s, w in ((.55, .9), (6.9, .8), (20.1, .9), (27.65, 1.1)):
        face.box(s, 5.9, w, .5, STUCCO-6.3, TRIM, -.05)
    face.box(14.11, STUCCO-.55, 28.2, .7, .6, TRIM, -.12)
    for s in (39, 43.3):
        face.box(s, 5.9, .95, .56, BUFF-6.5, STONE, -.08)
    if m.detail:
        for a, b in ((1.4, 6.1), (7.7, 19.2), (21, 26.7)):
            face.panel((a+b)/2, 16.65, b-a, .14, TRIM, .05)
            face.panel((a+b)/2, 7.2, b-a, .14, TRIM, .05)
            for q in (a, b):
                face.panel(q, 7.2, .14, 9.59, TRIM, .05)
        face.box(36.3, 17.1, 16, .4, .35, STONE, -.02)
    # One small-paned window in the buff brick.
    face.panel(33.6, 9.7, 1.95, 2.85, "4a4c4e", .05)
    face.panel(33.6, 9.85, 1.65, 2.55, warm("a08a69"), .09)
    if m.detail:
        for t in (-.28, .28):
            face.panel(33.6+t, 9.85, .07, 2.55, "4a4c4e", .12)
        for z in (10.65, 11.5):
            face.panel(33.6, z, 1.65, .07, "4a4c4e", .12)
        face.panel(33.6, 9.5, 2.3, .2, STONE, .12)

    # Ground floor beneath the canopy: posters, exits, then the lobby doors.
    base = m.wall((SOUTH, EAST), (NORTH, EAST))
    base.panel(30.8, .02, 50.4, 4.5, TAN, .06)
    base.panel(30.8, .02, 50.4, .95, PLINTH, .1)
    for s in (6.4, 12.4, 20.6, 29.2, 38.4):
        if m.detail:
            base.box(s, 0, .95, .34, 4.4, PIER, .1)
    for s in (9.2, 16.1, 26.6):
        base.panel(s, .02, 1.9, 2.75, DARK, .16)
    for s in (13.95, 23.5, 32.5, 36.2):
        frame(base, s, 1.15, 2.5 if s < 14 else 3.4 if s < 33 else 2.4, 1.9, GOLD, POSTER if s in (13.95, 32.5) else NAVY, .16)
    lobby = 47.5
    base.panel(lobby, .02, 12.4, 3.9, WOOD, .16)
    for i in range(6):
        s = lobby-5+i*2
        base.panel(s, .3, 1.45, 2.35, warm("a88552") if i in (1, 2, 4) else DARK, .22)
        if m.detail:
            base.panel(s, 2.95, 1.6, .7, warm("c6a56d"), .22)
            base.panel(s, .3, .08, 2.35, WOOD, .26)

    # Continuous pitched metal canopy, deeper over the lobby.
    def shelter(x0, x1, out, soffit):
        y = EAST-out
        top, low = 6.25, 5.2
        m.quad((x0, y, low), (x1, y, low), (x1, EAST-.06, top), (x0, EAST-.06, top), SEAM)
        for x, flip in ((x0, True), (x1, False)):
            p = [(x, y, low), (x, EAST-.06, low), (x, EAST-.06, top)]
            m.tri(*(p[::-1] if flip else p), CANOPY)
        span(m, x0, y, x1, EAST-.06, 4.05, low, CANOPY)
        m.quad((x0, EAST-.06, 4.04), (x1, EAST-.06, 4.04), (x1, y, 4.04), (x0, y, 4.04), soffit)
        front = m.wall((x0, y), (x1, y))
        n = max(2, round((x1-x0)/4.7))
        step = (x1-x0)/n
        for i in range(n):
            front.panel(step*(i+.5), 4.3, step-.7, .7, MAROON, .05)
            if m.detail:
                for z in (4.24, 4.98):
                    front.panel(step*(i+.5), z, step-.62, .06, GOLD, .08)
                front.panel(step*i+.18, 4.25, .24, .8, GOLD, .08)
        if m.detail:
            count = int((x1-x0)/.62)
            for i in range(count):
                front.box((i+.5)*(x1-x0)/count, 3.87, .3, .1, .2, CANOPY, -.02)
                if i % 2:
                    front.panel((i+.5)*(x1-x0)/count, 3.92, .13, .13, BULB, .09)

    shelter(-22.6, 12.6, 2.35, "8a765b")
    shelter(12.6, NORTH-.1, 3.7, "a58a60")
    for x in (-18, -10, -2, 6):
        m.light(x, EAST-1.2, 3.7, 4.6, "ffc986")
    for x in (15.8, 20.3, 24.8):
        m.light(x, EAST-1.9, 3.7, 6, "ffcd88")
        if m.detail:
            m.box(x, EAST-1.9, 3.94, .8, .8, .08, lit("ffd9a0"), top=False)


def lane_wing(m):
    """Gabled lobby range, carried over the lane at its east end."""
    x0, x1, mid = 16.12, 24.0, 20.06
    back, shop, front = WEST, 24.75, 63.08
    clear, eave, ridge = 4.7, 12.1, 13.9
    wall = brick("8d7d6d")
    # Bridge: open to vehicles below.
    m.quad((x0, shop, clear), (x1, shop, clear), (x1, back, clear), (x0, back, clear), "6e6861")
    for a, b in (((x1, back), (x1, shop)), ((x0, shop), (x0, back))):
        side = m.wall(a, b)
        side.panel(side.length/2, clear, side.length, eave-clear, wall, 0)
        if m.detail:
            side.panel(side.length/2, clear, side.length, .4, STEEL, .05)
            for s in (1.7, 4.7):
                side.panel(s, 7.3, 1.1, 2, DARK, .05)
    m.wall((x0, shop), (x1, shop)).panel(3.94, 0, 7.88, clear, wall, 0)
    for a, b in (((x1, shop), (x1, front-1)), ((x0, front-1), (x0, shop))):
        side = m.wall(a, b)
        side.panel(side.length/2, 0, side.length, eave, wall, 0)
    m.quad((x1, back, eave), (x1, front-1, eave), (mid, front-1, ridge), (mid, back, ridge), "a59d90")
    m.quad((x0, front-1, eave), (x0, back, eave), (mid, back, ridge), (mid, front-1, ridge), "988f83")
    if m.detail:
        m.box(mid, 40.1, ridge-.05, .4, 43.6, .14, STEEL, bottom=False)
        m.box(18.4, 46, 12.8, 1, 1, .7, "d2d0c8", bottom=False)
    m.box(22, 50.6, 12.6, 2.9, 2.3, 1.7, DUCT, bottom=False)
    m.box(18.3, 51.6, 12.6, 1.4, 2.7, 1.3, DUCT, bottom=False)


def yonge(m):
    x0, x1, y = 16.12, 24.0, 63.08
    span(m, x0, y-1.05, x1, y, 0, WING-.5, CHARCOAL)
    face = m.wall((x1, y), (x0, y))
    mid = face.length/2
    # Deep cornice, paired brackets and rusticated cream piers.
    face.box(mid, WING-.62, face.length+.02, 1.75, .62, "35383b", -.05)
    for s in (.72, face.length-.72):
        face.box(s, 5.3, 1.26, .4, 6.9, STONE, .06)
        face.box(s, 12.2, 1.34, .55, .24, TRIM, .06)
        for q in (-.36, .36):
            face.box(s+q, 12.44, .4, .8, 1.06, "35383b", .1)
        if m.detail:
            face.panel(s, 5.3, .3, 6.7, ashlar("aa9d85"), .29)
            for k in range(11):
                face.panel(s, 5.9+k*.58, 1.26, .045, "9b8f79", .3)
            face.box(s, 11.65, .42, .3, .4, metal("4f8a73"), .3)
    # Central window, pale shade behind small panes.
    face.box(mid, 6.3, 1.75, .3, 2.25, WOOD, .05)
    face.box(mid, 8.5, 2.05, .5, .28, WOOD, .08)
    face.panel(mid, 6.4, 1.4, 2.0, warm("cbbd9d"), .23)
    if m.detail:
        face.panel(mid, 6.4, .1, 2, WOOD, .26)
        for z in (7.05, 7.7):
            face.panel(mid, z, 1.4, .05, WOOD, .26)
    # Blank show panel in its bulb-lit surround, with turned poles.
    face.box(mid, 8.95, 4.05, .4, 1.62, GOLD, .22)
    face.panel(mid, 9.17, 3.55, 1.18, NAVY, .46)
    face.panel(mid, 10.57, 2.2, .22, GOLD, .35)
    if m.detail:
        face.panel(mid, 10.79, .6, .2, GOLD, .35)
        for i in range(13):
            for z in (9.02, 10.41):
                face.panel(mid-1.86+i*.31, z, .1, .1, BULB, .47)
        for z in (9.33, 9.6, 9.87, 10.14):
            for q in (-1.9, 1.9):
                face.panel(mid+q, z, .1, .1, BULB, .47)
        for q in (-2.18, 2.18):
            m.beam(face.pt(mid+q, 8.4, .4), face.pt(mid+q, 11.2, .4), .07, metal("b45f37"), 6)

    # Timber lobby front.
    face.panel(mid, .02, 7.7, 3.75, WOOD, .05)
    for i, q in enumerate((-1.5, -.5, .5, 1.5)):
        face.panel(mid+q, .35, .74, 2.05, warm("a4814f") if i in (0, 2) else DARK, .1)
    face.panel(mid, 2.72, 3.9, .75, warm("d2ae72"), .1)
    for q in (-3.2, -2.35, 2.35, 3.2):
        frame(face, mid+q, .7, .72, 1.95, GOLD, NAVY, .1, .07)
    if m.detail:
        face.panel(mid, 2.72, .1, .75, WOOD, .14)
        face.panel(mid, 3.85, 6.6, .5, GOLD, .07)

    marquee(m, mid, face)
    blade(m)
    skyframe(m)


def marquee(m, mid, face):
    """Segmental arched canopy. The name band is deliberately empty."""
    half, out, n = 4.45, 3.2, 14 if m.detail else 6

    def low(t): return 3.85+.72*cos(t*pi/2)

    def high(t): return 5.3+1.05*cos(t*pi/2)

    steps = [-1+2*i/n for i in range(n+1)]
    for t, u in zip(steps, steps[1:]):
        a, b = mid+t*half, mid+u*half
        p, q = face.pt(a, 0, out), face.pt(b, 0, out)
        v, w = face.pt(a, 0, .05), face.pt(b, 0, .05)
        at = lambda k, z: (k[0], k[1], z)
        m.quad(at(p, low(t)), at(q, low(u)), at(q, high(u)), at(p, high(t)), CANOPY)
        m.quad(at(p, high(t)), at(q, high(u)), at(w, high(u)), at(v, high(t)), metal("596a6e"))
        m.quad(at(v, low(t)), at(w, low(u)), at(q, low(u)), at(p, low(t)), warm("9a7a48"))
        if abs(t+u)/2 < .8:
            g = [face.pt(k, z, out+.05) for k, z in ((a, low(t)+.42), (b, low(u)+.42),
                                                  (b, high(u)-.42), (a, high(t)-.42))]
            m.quad(*g, MAROON)
            if m.detail:
                for f, d in ((low, .36), (high, -.42)):
                    m.quad(*[face.pt(k, z, out+.07) for k, z in
                             ((a, f(t)+d), (b, f(u)+d), (b, f(u)+d+.06), (a, f(t)+d+.06))], GOLD)
    for side in (-1, 1):
        s = mid+side*half
        g = [face.pt(s, 3.85, .05), face.pt(s, 3.85, out), face.pt(s, 5.3, out), face.pt(s, 5.3, .05)]
        m.quad(*(g if side < 0 else g[::-1]), CANOPY)
        g = [face.pt(s+side*.05, z, d) for d, z in ((.5, 4.25), (out-.45, 4.25), (out-.45, 4.95), (.5, 4.95))]
        m.quad(*(g if side < 0 else g[::-1]), MAROON)
        face.panel(mid+side*(half-.42), 4.35, .5, .75, GOLD, out+.06)
    if m.detail:
        for i in range(19):
            t = -1+i/9
            s, z = mid+t*half, high(t)
            k, h = (.2, .42) if i % 2 else (.13, .27)
            m.tri(face.pt(s-k, z, out), face.pt(s+k, z, out), face.pt(s, z+h, out), metal("6c7c7c"))
            m.tri(face.pt(s+k, z, out-.02), face.pt(s-k, z, out-.02), face.pt(s, z+h, out-.02), metal("6c7c7c"))
        for i in range(24):
            t = -1+2*(i+.5)/24
            face.panel(mid+t*half, low(t)-.12, .14, .2, BULB, out+.03)
        for q in (-2.6, 2.6):
            m.wire(face.pt(mid+q, high(q/half), out-.3), face.pt(mid+q, 8.9, .3), .03, STEEL)
    for q in (-2.4, 0, 2.4):
        m.light(*face.xy(mid+q, 1.7), 3.7, 5.2, "ffc77d")


def blade(m):
    """Projecting vertical sign: empty roundels between scalloped gold edges."""
    x, y, r = 20.06, 64.7, .66
    zs = [11.6+i*1.17 for i in range(8)]
    m.box(x, y, 10.85, .46, .95, 10, CHARCOAL)
    n = 14 if m.detail else 7

    def disc(z, radius, off, tint):
        for side in (-1, 1):
            c = (x+side*off, y, z)
            ring = [(x+side*off, y+radius*cos(2*pi*i/n), z+radius*sin(2*pi*i/n)) for i in range(n)]
            for a, b in zip(ring, ring[1:]+ring[:1]):
                m.tri(c, *((a, b) if side > 0 else (b, a)), tint)

    def drum(z, radius, w):
        ring = [(y+radius*cos(2*pi*i/n), z+radius*sin(2*pi*i/n)) for i in range(n)]
        for (a, b), (c, d) in zip(ring, ring[1:]+ring[:1]):
            m.quad((x-w, a, b), (x+w, a, b), (x+w, c, d), (x-w, c, d), GOLD)

    for z, k in [(z, r) for z in zs]+[(21.0, 1.0)]:
        drum(z, k, .3)
        disc(z, k, .3, GOLD)
        disc(z, k*.8, .33, "7c2430")
        if m.detail:
            for i in range(10):
                a = 2*pi*i/10+.3
                for side in (-1, 1):
                    px, py, pz = x+side*.35, y+k*.9*cos(a), z+k*.9*sin(a)
                    g = [(px, py-.05, pz-.05), (px, py+.05, pz-.05), (px, py+.05, pz+.05), (px, py-.05, pz+.05)]
                    m.quad(*(g if side > 0 else g[::-1]), BULB)
    m.light(x, y, 16, 4.5, "ffb870")
    for z in (12.6, 15.6, 19):
        m.beam((x, 61.2, z), (x, y-.4, z), .09, STEEL, 4)


def skyframe(m):
    """Open steel tower on the wing roof that carries the blade."""
    xs, ys, zs = (17.5, 22.6), (56.6, 61.4), (13.2, 16.9, 20.4)
    r = .11
    for a in xs:
        for b in ys:
            m.beam((a, b, 12.2), (a, b, zs[-1]), r, STEEL, 4)
    for lo, hi in zip(zs, zs[1:]):
        for a in xs:
            m.beam((a, ys[0], hi), (a, ys[1], hi), r, STEEL, 4)
            m.beam((a, ys[0], lo), (a, ys[1], hi), .08, STEEL, 4)
        for b in ys:
            m.beam((xs[0], b, hi), (xs[1], b, hi), r, STEEL, 4)
            m.beam((xs[0], b, lo), (xs[1], b, hi), .08, STEEL, 4)
            if m.detail:
                m.beam((xs[1], b, lo), (xs[0], b, hi), .08, STEEL, 4)
    # Two round-headed boards, turned toward traffic. Both faces are blank.
    for sx, turn in ((16.75, 1), (23.35, -1)):
        a = turn*pi*.36
        u, v = cos(a), sin(a)
        prof = [(-1.4, 14.7), (1.4, 14.7), (1.4, 17.6)]
        prof += [(1.4*cos(pi*i/6), 17.6+1.1*sin(pi*i/6)) for i in range(1, 6)]+[(-1.4, 17.6)]
        for side in (-1, 1):
            for k, off, tint in ((1, .16, GOLD), (.87, .2, NAVY)):
                pts = [(sx+q*k*u-side*off*v, 61.7+q*k*v+side*off*u, 16.6+(z-16.6)*k) for q, z in prof]
                if side > 0:
                    pts = pts[::-1]
                for i in range(1, len(pts)-1):
                    m.tri(pts[0], pts[i], pts[i+1], tint)
        rims = [[(sx+q*u-s*.16*v, 61.7+q*v+s*.16*u, z) for q, z in prof] for s in (-1, 1)]
        for i in range(len(prof)):
            j = (i+1) % len(prof)
            m.quad(rims[1][i], rims[1][j], rims[0][j], rims[0][i], GOLD)
        m.beam((sx, 61.7, 16), (17.5 if turn > 0 else 22.6, 61.4, 16), .1, STEEL, 4)


def build(m):
    stage(m)
    auditorium(m)
    victoria(m)
    lane_wing(m)
    yonge(m)
