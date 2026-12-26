"""The Claridge on Rittenhouse Square, Philadelphia. A 1951 ribbon-window slab."""
from art import ashlar, brick, glass, leaf, metal, warm


def at(x, y):
    """Survey offsets run from the 18th Street sidewalk. Center them on the slab."""
    return x-25, y-15


SLAB = [at(*p) for p in [
    (8.3, -9.4), (15.2, -9.4), (15.2, -11.1), (27.1, -11.1), (27.1, 2.3), (29.8, 2.3),
    (29.8, 1.7), (46.9, 1.7), (46.9, 1.2), (50.9, 1.2), (50.9, 22.6), (46.9, 22.6),
    (46.9, 22.2), (29.8, 22.2), (29.8, 21.4), (26.3, 21.4), (26.3, 40.3), (8.3, 40.3)]]
NORTH_WING = [at(*p) for p in [(1.5, 26.1), (8.3, 26.1), (8.3, 40.3), (1.5, 40.3)]]
SOUTH_WING = [at(*p) for p in [(1.5, -9.4), (8.3, -9.4), (8.3, 4.7), (1.5, 4.7)]]
COURT = [at(*p) for p in [(1.5, 4.7), (8.3, 4.7), (8.3, 26.1), (1.5, 26.1)]]
SHOPS = [at(*p) for p in [(26.3, 21.4), (29.8, 21.4), (29.8, 22.2), (46.9, 22.2), (46.9, 22.6),
                          (50.9, 22.6), (50.9, 40.3), (26.3, 40.3)]]
SERVICE = [at(*p) for p in [(27.1, -6), (44.2, -6), (44.2, 1.7), (29.8, 1.7), (29.8, 2.3), (27.1, 2.3)]]
SITE = [at(*p) for p in [
    (1.4, -9.5), (15.1, -9.5), (15.1, -11.2), (27.2, -11.2), (27.2, -6.1), (44.3, -6.1),
    (44.3, 1.1), (50.95, 1.1), (50.95, 40.4), (1.4, 40.4)]]

PLACE = dict(name="The Claridge Rittenhouse", at=[-75.17038271, 39.94979711],
             group="attraction", angle=-9.2, view=[-4, 2, 34, 18.15, 58, 62],
             replace=[SITE],
             lot=dict(ground=[at(*p) for p in [
                 (.3, -9.7), (14.9, -9.7), (14.9, -11.35), (27.6, -11.35), (27.6, -6.5), (45, -6.5),
                 (45, .4), (51.05, .4), (51.05, 41.2), (.3, 41.2)]], surface="plaza"))

ROOF, WING_ROOF, SHOP_ROOF, BASE_ROOF = 72.9, 47.8, 10.25, 4.6
SILL, STOREY, HEAD = 4.95, 2.865, 1.5
FLOORS, WING_FLOORS = 24, 15

BRICK = brick("c6b69e")
PLAIN = "bfae95"
COPING = ashlar("d9d2c3")
FRAME = "dcdcd6"
GLASS = glass("52626e")
BLIND = "b9bfbf"
VENT = "4b5054"
LIT = [warm("f0cf9a"), warm("e6bd84"), warm("f3dcb4")]
TAR = "a9a8a2"
PALE = "cbc9c1"
DECK = "b7b89f"
GREEN = "5f7a68"
RED = ashlar("7c3032")
STONE = ashlar("8b8883")
DARK = metal("3d4043")
STEEL = metal("9ba1a3")
WOOD = "8a6a4b"
SHRUB = leaf("6d8455")


def body(m, ring, z, roof, tint, parapet=.75):
    """Walls with an open parapet, so that the flat roof sits below its coping."""
    m.sides(ring, z, ring, roof+parapet, BRICK)
    m.cap(ring, roof, tint)
    n, inner = len(ring), []
    for i in range(n):
        (ax, ay), (bx, by), (cx, cy) = ring[i-1], ring[i], ring[(i+1) % n]
        d = .32
        # Every corner is square, so each inset is the sum of two inward normals.
        ux, uy = bx-ax, by-ay
        vx, vy = cx-bx, cy-by
        s, t = abs(ux)+abs(uy), abs(vx)+abs(vy)
        inner.append((bx-d*(uy/s+vy/t), by+d*(ux/s+vx/t)))
    for i in range(n):
        j = (i+1) % n
        a, b, c, e = ring[i], ring[j], inner[j], inner[i]
        z1 = roof+parapet
        m.quad((*a, z1), (*b, z1), (*c, z1), (*e, z1), COPING)
        m.quad((*c, roof), (*e, roof), (*e, z1), (*c, z1), PLAIN)


def ribbons(m, a, b, floors, seed, start=1.6, end=1.6):
    """A continuous window band on each floor, with plain brick at both ends."""
    face = m.wall(at(*a), at(*b))
    span = face.length-start-end
    pairs = max(1, round(span/2.5))
    step = span/pairs
    mid = start+span/2
    for f in floors:
        z = SILL+f*STOREY
        face.panel(mid, z, span, HEAD, GLASS, .05)
        if m.detail:
            face.panel(mid, z-.07, span+.1, .15, FRAME, .1)
            face.panel(mid, z+HEAD-.06, span+.1, .1, FRAME, .1)
        for i in range(pairs):
            s = start+(i+.5)*step
            h = (seed*37+f*53+i*29+(f*i*7) % 31+(f//3)*17) % 100
            if h < 13:
                face.panel(s, z+.08, step-.16, HEAD-.14, LIT[h % 3], .075)
            elif m.detail and h < 32:
                side = step/4*(1 if h % 2 else -1)
                face.panel(s+side, z+.55, step/2-.12, HEAD-.61, BLIND, .075)
            if m.detail:
                face.panel(start+i*step, z+.08, .15, HEAD-.14, FRAME, .1)
                face.panel(s, z+.08, .075, HEAD-.14, FRAME, .1)
                if h % 5 == 2:
                    face.panel(s-step/4, z+.08, step/2-.14, .43, VENT, .085)
        if m.detail:
            face.panel(start+span, z+.08, .15, HEAD-.14, FRAME, .1)


def facades(m):
    every, low, high = range(FLOORS), range(WING_FLOORS), range(WING_FLOORS, FLOORS)
    # Walnut Street. The wing and slab share one wall up to the lower roof.
    ribbons(m, (26.3, 40.3), (1.5, 40.3), low, 3)
    ribbons(m, (26.3, 40.3), (8.3, 40.3), high, 3)
    ribbons(m, (50.9, 40.3), (26.3, 40.3), range(2), 5, 1.6, -1.6)
    # Rittenhouse Square.
    ribbons(m, (1.5, 40.3), (1.5, 26.1), low, 11, 3.1, 3.1)
    ribbons(m, (1.5, 4.7), (1.5, -9.4), low, 17, 3.1, 3.1)
    ribbons(m, (8.3, 26.1), (8.3, 4.7), low, 23, .7, .7)
    ribbons(m, (8.3, 40.3), (8.3, -9.4), high, 23)
    ribbons(m, (1.5, 26.1), (8.3, 26.1), low, 29, 1.3, .7)
    ribbons(m, (8.3, 4.7), (1.5, 4.7), low, 31, .7, 1.3)
    # Rear alley and the sides of the east arm. The arm's end wall is plain.
    ribbons(m, (1.5, -9.4), (15.2, -9.4), low, 37, 1.6, .6)
    ribbons(m, (8.3, -9.4), (15.2, -9.4), high, 37, 1.6, .6)
    ribbons(m, (15.2, -11.1), (27.1, -11.1), every, 41)
    ribbons(m, (27.1, -11.1), (27.1, 2.3), range(1, FLOORS), 43)
    ribbons(m, (29.8, 1.7), (46.9, 1.7), range(1, FLOORS), 47, .9, .9)
    ribbons(m, (46.9, 22.2), (29.8, 22.2), range(3, FLOORS), 53, .9, .9)
    ribbons(m, (26.3, 21.4), (26.3, 40.3), range(3, FLOORS), 59, .9, 1.6)


def street(m):
    """Blank shopfront bands, the red entrance wall and the garage ramp."""
    walnut = m.wall(at(50.9, 40.3), at(1.5, 40.3))
    corner = m.wall(at(1.5, 40.3), at(1.5, 26.1))
    for face, bays, seed in ((walnut, 9, 1), (corner, 3, 4)):
        step = face.length/bays
        face.panel(face.length/2, -.5, face.length, 4.25, STONE, .05)
        for i in range(bays):
            s = (i+.5)*step
            lit = (i+seed) % 3 != 0
            face.panel(s, .45, step-.75, 2.55, warm("e9cd9e") if lit else GLASS, .1)
            if m.detail:
                for u in (-step/6, step/6):
                    face.panel(s+u, .45, .09, 2.55, DARK, .14)
                face.panel(s, 2.35, step-.75, .09, DARK, .14)
                if lit:
                    m.light(*face.xy(s, 1), 2.6, 4.2, "ffd9a0")
        face.box(face.length/2, 3.1, face.length+.2, .3, .95, "d8d6cf", .15)
    # The corner bank unit has the tallest, palest blank fascia.
    walnut.box(walnut.length-7.5, 3.06, 14.6, .42, 1.28, "ecebe6", .21)

    court = m.wall(at(1.5, 26.1), at(1.5, -9.4))
    court.panel(9.6, -.4, 19.2, 4.6, RED, .06)
    court.panel(28.9, -.4, 13.2, 4.6, RED, .06)
    court.panel(20.7, -.4, 3.2, 4.6, warm("ecd0a2"), .06)
    court.box(20.7, 3.3, 4.6, .75, .28, DARK, .35)
    court.box(7.4, 0, 11, .62, .75, RED, .36, SHRUB)
    court.box(7.4, .75, 10.2, .28, 2.05, SHRUB, .2)
    court.box(16.9, 0, 3.4, .7, .8, PALE, .38, SHRUB)
    if m.detail:
        for i in range(1, 12):
            court.panel(i*1.6, -.3, .035, 4.4, "9a5552", .075)
        for z in (1.45, 2.9):
            court.panel(9.6, z, 19.2, .035, "9a5552", .075)
            court.panel(28.9, z, 13.2, .035, "9a5552", .075)
        for u in (-1.55, -.55, .55, 1.55):
            court.panel(20.7+u, 0, .1, 3.3, STEEL, .1)
        court.panel(20.7, 2.4, 3.2, .1, STEEL, .1)
        court.box(20.7, -.02, 4, .7, .16, PALE, .35)
        for s in (26.2, 29.2, 32.2):
            court.panel(s, 1, 2, 2.1, GLASS, .1)
            court.panel(s, .9, 2.2, .1, STEEL, .13)
        m.light(*court.xy(20.7, 1), 3, 5.5, "ffd59b")

    rear = m.wall(at(29.8, 1.7), at(46.9, 1.7))
    rear.panel(15.7, -.5, 2.3, 3.5, DARK, .05)
    dock = m.wall(at(27.1, -6), at(44.2, -6))
    dock.panel(dock.length/2, .1, dock.length-1.4, 3, "4a4b4b", .05)
    if m.detail:
        for i in range(5):
            dock.box(.7+i*(dock.length-1.4)/4, -.5, .42, .25, 4.4, PLAIN, .12)
    alley = m.wall(at(15.2, -11.1), at(27.1, -11.1))
    alley.panel(6, 0, 2, 2.4, DARK, .05)


def terraces(m):
    # The planted court roof has a pale winding path.
    path = [(7.4, 5.4), (6.1, 8), (3.7, 11.2), (3, 14.3), (4.7, 17.2), (5.4, 20), (4.6, 22.8), (6.4, 25.4)]
    for i, ((x, y), (u, v)) in enumerate(zip(path, path[1:])):
        a, b, c, d = at(x-.45, y), at(x+.45, y), at(u+.45, v), at(u-.45, v)
        m.quad((*a, 4.72), (*b, 4.72), (*c, 4.72), (*d, 4.72), PALE)
    if m.detail:
        for x, y, r in [(2.7, 7, .55), (6.8, 12, .6), (2.7, 18.6, .6), (3, 24, .5), (7, 17.6, .5)]:
            m.dome(*at(x, y), 4.6, r, .8, SHRUB, 7, 2)

    # Shop roof: three planting beds and light pergolas on two sides.
    for x, y in ((32.4, 36.7), (43.2, 36.2), (37.9, 32.4)):
        m.box(*at(x, y), SHOP_ROOF, 4.5, 3.6, .55, PALE, top=SHRUB, bottom=False)
    for x, y, w, d in ((48.2, 34.6, 3, 4.6), (48.2, 27.6, 3, 4.6), (37.4, 24.6, 13, 1.9)):
        if m.detail:
            n = round(max(w, d)/.75)
            for i in range(n+1):
                t = i/n-.5
                if d > w:
                    m.box(*at(x, y+t*d), 12.65, w, .12, .14, WOOD, bottom=False)
                else:
                    m.box(*at(x+t*w, y), 12.65, .12, d, .14, WOOD, bottom=False)
            for u in (-.46, .46):
                for v in (-.44, .44):
                    m.box(*at(x+u*w, y+v*d), SHOP_ROOF, .16, .16, 2.4, WOOD, top=False, bottom=False)
        else:
            m.box(*at(x, y), 12.65, w, d, .12, WOOD)

    # Residents' deck along the square, with curved planters and a pergola.
    x, y = at(11, 10)
    m.box(x, y, ROOF, 4.7, 38.1, .09, DECK, bottom=False)
    for px, py, r in ((11.3, 19.7, .95), (13.2, 13.4, .9), (11.6, 10.7, .9), (10.2, 4.1, .9), (13.3, 28.3, .75)):
        m.column(*at(px, py), ROOF+.09, r, .6, "8d7a68", 7, r*.9, SHRUB)
    if m.detail:
        for i in range(17):
            m.box(*at(14.45, 17.4+i*.66), 75.55, 1.9, .13, .15, WOOD, bottom=False)
        for i in range(5):
            m.box(*at(13.6, 17.4+i*2.64), ROOF, .14, .14, 2.65, WOOD, top=False, bottom=False)
        for i in range(4):
            m.box(*at(9.9, -6.6+i*2.1), ROOF+.09, 1.7, .6, .34, "dfded8", bottom=False)
        fence = [(*at(8.5, -9.1), 74.3), (*at(8.5, 28.9), 74.3)]
        m.wire(*fence, .035, DARK)
        for i in range(20):
            m.wire((*at(8.5, -9.1+i*2), 73.6), (*at(8.5, -9.1+i*2), 74.3), .025, DARK)
        # A furnished terrace on the north wing, red paving on the south one.
        for px, py, w, d in ((4.8, 36.2, 1.8, .8), (4.8, 33.7, 1.2, 1.2), (5, 30.3, 2.2, 1.6)):
            m.box(*at(px, py), WING_ROOF, w, d, .5, "a28b70", bottom=False)
    else:
        m.box(*at(14.45, 22.7), 75.55, 1.9, 10.6, .12, WOOD)


def rooftop(m):
    for x, y, w, d, top in [(19.1, 24.4, 7, 7, 79.75), (19.1, 18.65, 7, 4.5, 76.65),
                            (20.75, 12.3, 10.3, 8.2, 79.75), (20.1, 6.3, 7.8, 3.8, 79.75)]:
        m.box(*at(x, y), ROOF, w, d, top-ROOF, BRICK, top=PALE, bottom=False)
        if m.detail:
            for u, v, a, b in ((0, d/2, w, .22), (0, -d/2, w, .22), (w/2, 0, .22, d), (-w/2, 0, .22, d)):
                m.box(*at(x+u, y+v), top-.12, a+.1, b, .22, COPING, bottom=False)
    # Four flues in one low chimney.
    m.box(*at(20.2, 6.2), 79.75, 4.4, 1.35, 1.5, BRICK, top=COPING, bottom=False)
    lounge = m.wall(at(15.6, 27.9), at(15.6, 4.4))
    lounge.panel(3.6, ROOF+.1, 5.5, 2.45, warm("e8c998"), .06)
    if m.detail:
        for i in range(4):
            m.box(*at(18.6+i*1.05, 6.2), 81.25, .55, .6, .22, DARK, bottom=False)
        for i in range(7):
            lounge.panel(.85+i*5.5/6, ROOF+.1, .09, 2.45, DARK, .1)
        for s in (12, 14.4, 16.8):
            lounge.panel(s, 74.2, 1.2, 1.4, GLASS, .06)
        m.box(*at(20.3, 3.2), ROOF, 3.6, 2.1, 1.5, STEEL, bottom=False)

    # Cooling tower and pipework on the east arm.
    x, y = at(35.25, 12.6)
    m.box(x, y, 74.1, 6.1, 5.5, 3.1, STEEL, top="c5c8c6")
    m.column(x, y, 77.2, 1.95, .25, DARK, 16 if m.detail else 8)
    m.box(*at(48.2, 8), ROOF, 2.6, 2.4, 2.6, PLAIN, top=PALE, bottom=False)
    for lane in (10.2, 5.5):
        m.box(*at(29, lane), 74, 6.5 if lane > 8 else 10, .38, .38, "c9cccb")
    if m.detail:
        for u in (-2.7, 2.7):
            for v in (-2.4, 2.4):
                m.box(x+u, y+v, ROOF, .22, .22, 1.2, DARK, top=False, bottom=False)
        for i in range(4):
            a = i*.785
            m.box(x, y, 77.45, 3.5, .3, .05, "d5d7d4", a, bottom=False)
        for i in range(5):
            m.box(*at(33+i*1.1, 7.8), 74.3, .18, 3.6, .2, STEEL, bottom=False)
        for u in (32.8, 37.5):
            m.box(*at(u, 7.8), 74.5, .18, 3.6, .2, STEEL, bottom=False)
        for u, v in ((31, 17.5), (33.4, 18.6), (41, 15.6), (42.3, 12.6), (41.2, 9.8), (44.8, 13.2),
                     (43.3, 7.1), (11.2, 36.7), (13.4, 34.8), (17.4, 37.3), (21.8, 36), (24, 32.5)):
            m.column(*at(u, v), ROOF, .33, .8, STEEL, 7)
            m.box(*at(u+.7, v), ROOF, .6, .5, .5, PALE, bottom=False)
        # The steel base is all that remains of the former roof mast.
        for v in (-7.4, -4.3, -1.2):
            m.box(*at(23, v), 73.05, 6.2, .26, .3, "7a5e54")
        for u in (20, 26):
            m.box(*at(u, -4.3), 73.05, .26, 6.2, .3, "7a5e54")
    # Condensers above the loading dock.
    for u, v, w, d in ((35.4, -4.3, 4.8, 1.3), (42.2, -2.8, 1.8, 2), (39.3, -2.8, 1.3, 2.4)):
        m.box(*at(u, v), BASE_ROOF, w, d, 1.35, STEEL, bottom=False)
    if m.detail:
        for u, v in ((29.2, -.7), (30.5, .2), (31.6, -2.8), (33.6, .1), (35.6, -.3), (29, -3), (32.4, -4.6)):
            m.box(*at(u, v), BASE_ROOF, 1, 1, .9, "b4b7b4", bottom=False)
            m.column(*at(u, v), BASE_ROOF+.9, .36, .05, DARK, 8)


def build(m):
    body(m, SLAB, -.6, ROOF, TAR)
    body(m, NORTH_WING, -.6, WING_ROOF, PALE)
    body(m, SOUTH_WING, -.6, WING_ROOF, "a87c69")
    body(m, COURT, -.6, BASE_ROOF, GREEN, .3)
    body(m, SHOPS, -.6, SHOP_ROOF, GREEN, .65)
    body(m, SERVICE, -.6, BASE_ROOF, "8c8b85", .45)
    facades(m)
    street(m)
    terraces(m)
    rooftop(m)
