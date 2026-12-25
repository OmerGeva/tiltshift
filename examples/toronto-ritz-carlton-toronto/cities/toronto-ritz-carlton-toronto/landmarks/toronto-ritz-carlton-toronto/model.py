"""Leaning glass tower and floating podium. Wellington Street is on the negative Y side.

Local +X runs toward the CBC building and +Y toward Simcoe Park. Plan sizes
follow City Planning building 2616. Levels between grade and roof are estimates.
"""
from art import glass, metal, pavers, warm, washed, window

PLACE = dict(
    name="The Ritz-Carlton, Toronto", at=[-79.38703, 43.64533], angle=-163.5,
    group="building", view=[5, 4, 100, 17.2, 60, -34], detail=58,
    replace=[[(-18.1, -36), (27.7, -36), (27.7, 31.9), (-18.1, 31.9)]],
    lot=dict(ground=[-19.2, -37.1, 28.8, 37.1], surface="plaza"),
)

RIM = metal("b9c2c4")
STEEL = metal("7f898d")
DARK = metal("4a5357")
STONE = "cdb9a0"
SPANDREL = glass("4a5e62")
GREEN = [glass(c) for c in ("86aaa3", "9abbb3", "6f9690", "a9c5bd")]
BODY = glass("7c9f99")
PALE = [glass(c) for c in ("a9bfc1", "bccdce", "9bb3b7")]
ROOM = [window("93aca3"), warm("a3a48f"), window("a6bab2")]

HOTEL, TERRACE, EAVE, PEAK, TOP = 26.2, 80, 191.6, 203.4, 209.5
STEP, ROOMS = 3.6, 3.34          # residential and hotel storeys
WEST, EAST = 27.5, -17.8
NOTCH = (-8.1, 17.8)             # recessed terrace in the glass crown


def south(z):
    """The park front moves out as the residential floors grow."""
    return 25 + 4.2*(z-TERRACE)/(EAVE-TERRACE)


def north(z):
    """The slot behind the street blade widens with height."""
    return 7 + 4.4*max(0, z-TERRACE)/(PEAK-TERRACE)


def crown(y):
    return PEAK - (PEAK-EAVE)*(y-11.4)/(29.2-11.4)


class Face:
    """A front whose two vertical edges may lean. Edges are functions of height."""
    def __init__(self, m, a, b):
        self.m, self.a, self.b = m, a, b
        (x, y), (u, v) = a(0), b(0)
        n = ((u-x)**2+(v-y)**2)**.5
        self.nx, self.ny = (v-y)/n, -(u-x)/n

    def pt(self, t, z, out=0):
        (x, y), (u, v) = self.a(z), self.b(z)
        return (x+(u-x)*t+out*self.nx, y+(v-y)*t+out*self.ny, z)

    def pane(self, t, u, z, top, tint, out=.06):
        self.m.quad(self.pt(t, z, out), self.pt(u, z, out),
                    self.pt(u, top, out), self.pt(t, top, out), tint)

    def shelf(self, z, h, depth, tint):
        """A slab edge with its visible face, top and soffit."""
        self.pane(0, 1, z, z+h, tint, depth)
        if self.m.detail:
            for q, flip in ((z+h, False), (z, True)):
                p = [self.pt(0, q, depth), self.pt(1, q, depth), self.pt(1, q), self.pt(0, q)]
                self.m.quad(*(p[::-1] if flip else p), tint)


def occupied(floor, bay, side):
    """The same scattered rooms at both levels of detail."""
    k = floor*73856093 ^ (bay+1)*19349663 ^ (side+1)*83492791
    k = ((k ^ k >> 13)*1274126177 & 0xffffffff) >> 8
    return ROOM[k//100 % 3] if k % 100 < 15 else None


def storeys(m, face, z, count, step, bays, side, tones, slab, rows=.86, depth=.16):
    for f in range(count):
        base = z+f*step
        if m.detail:
            face.shelf(base, .34, depth, slab)
        elif f % 3 == 0:
            face.pane(0, 1, base, base+.6, slab, .12)
        for j in range(bays):
            tint = occupied(f+int(z), j, side)
            if tint:
                face.pane((j+.12)/bays, (j+.88)/bays, base+.62, base+step*rows, tint, .1)
            elif m.detail and tones and (f*7+j*5+f*j) % 5 < 2:
                face.pane((j+.04)/bays, (j+.96)/bays, base+.42, base+step-.08,
                          tones[(f+j*3) % len(tones)], .07)


def mullions(m, face, z, top, n):
    if m.detail:
        for j in range(n+1):
            t = j/n
            face.pane(max(0, t-.0016), min(1, t+.0016), z, top, RIM, .13)


def tower(m):
    # Hotel storeys, a broad base below the leaning residential glass.
    ring = [(EAST+.5, 5.5), (WEST-.6, 5.5), (WEST-.6, 30.4), (EAST+.5, 30.4)]
    m.prism(ring, 0, 72.8, glass("6b8a85"), cap=DARK)
    for side, (a, b, bays) in enumerate([(ring[1], ring[2], 7), (ring[2], ring[3], 14), (ring[3], ring[0], 7)]):
        f = Face(m, lambda z, a=a: a, lambda z, b=b: b)
        storeys(m, f, HOTEL, 14, ROOMS, bays, side, GREEN, STONE, .84, .3)
        f.pane(0, 1, 0, 5, glass("26343a"), .05)
        # Broken blue tiles mark the ballroom and spa storeys.
        for row in range(4):
            z = 5.4+row*5.1
            f.pane(0, 1, z, z+.4, STONE if row == 3 else RIM, .22)
            if m.detail:
                for j in range(bays*2):
                    if (j*5+row*3) % 4:
                        f.pane((j+.04)/(bays*2), (j+.96)/(bays*2), z+.55, z+4.95,
                               glass(("456b78", "6f97a2", "37565f")[(j+row) % 3]), .07)
    if m.detail:
        for x in range(7):
            m.box(-15+x*6.6, 33.7, 0, .22, .22, 4.8, STEEL, top=False, bottom=False)
    m.box(4.85, 33.4, 4.8, 46.3, 5.2, .35, STEEL)

    # Double-height club terrace, with stone piers beneath a projecting slab.
    m.box(4.85, 15.9, 72.8, 45, 18.2, 6.2, glass("3d5557"), top=False, bottom=False)
    m.box(4.85, 18.7, 78.9, 45.6, 26.4, 1.1, washed("d9cbb7"), top=STEEL)
    m.box(4.85, 30.3, 72.8, 44.6, .12, 1.15, GREEN[1])
    for j in range(6):
        x = EAST+1.2+j*8.58
        m.box(x, 29.6, 72.8, .95, 1.5, 6.1, washed(STONE), top=False, bottom=False)
        if j < 5:
            m.light(x+4.3, 28.4, 77.6, 6.5, "ffc27d")
            if j % 2 == 0:
                m.quad((x+5.8, 25.1, 73.4), (x+2.8, 25.1, 73.4), (x+2.8, 25.1, 77.6), (x+5.8, 25.1, 77.6), warm("b39a72"))

    # Residential volume. Both long edges lean toward the park.
    corner = dict(sw=lambda z: (WEST, south(z)), se=lambda z: (EAST, south(z)),
                  ne=lambda z: (EAST, north(z)), nw=lambda z: (WEST, north(z)))
    sweep = EAVE-STEP
    front = Face(m, corner["sw"], corner["se"])
    flank = Face(m, corner["nw"], corner["sw"])
    other = Face(m, corner["se"], corner["ne"])
    rear = Face(m, corner["ne"], corner["nw"])
    front.pane(0, 1, TERRACE, sweep, BODY, 0)
    rear.pane(0, 1, TERRACE, PEAK, STEEL, 0)
    storeys(m, front, TERRACE, 30, STEP, 15, 3, GREEN, RIM)
    mullions(m, front, TERRACE, sweep, 30)
    for side, face in ((4, flank), (5, other)):
        face.pane(0, 1, TERRACE, EAVE, BODY, 0)
        storeys(m, face, TERRACE, 31, STEP, 6, side, GREEN, RIM)
        mullions(m, face, TERRACE, EAVE, 10)
    glazed_crown(m)


def glazed_crown(m):
    tint, y0, y1 = glass("9ab5ae"), north(PEAK), 29.2
    left, right = NOTCH
    floor, back = EAVE-STEP, 25
    edge = south(floor)
    # Corner bays continue to the eave. The middle opens onto a high terrace.
    for a, b in ((EAST, left), (right, WEST)):
        m.quad((b, edge, floor), (a, edge, floor), (a, y1, EAVE), (b, y1, EAVE), BODY)
        m.quad((a, y1, EAVE), (a, back, crown(back)), (b, back, crown(back)), (b, y1, EAVE), tint)
    m.quad((EAST, back, crown(back)), (EAST, y0, PEAK), (WEST, y0, PEAK), (WEST, back, crown(back)), tint)
    m.quad((right, back, floor), (left, back, floor), (left, back, crown(back)), (right, back, crown(back)), glass("42605f"))
    m.quad((left, back, floor), (right, back, floor), (right, edge, floor), (left, edge, floor), "8d8a83")
    for x, s in ((left, 1), (right, -1)):
        p = [(x, back, floor), (x, edge, floor), (x, y1, EAVE), (x, back, crown(back))]
        m.quad(*(p if s > 0 else p[::-1]), BODY)
    m.box((left+right)/2, edge-.1, floor, right-left, .1, 1.1, GREEN[1])
    m.quad((13, back+.07, floor+.4), (9, back+.07, floor+.4), (9, back+.07, floor+3.4), (13, back+.07, floor+3.4), ROOM[1])
    for x, s in ((WEST, 1), (EAST, -1)):
        p = [(x, y0, EAVE), (x, y1, EAVE), (x, y0, PEAK)]
        m.tri(*(p if s > 0 else (p[0], p[2], p[1])), BODY)
        m.beam((x, y1, EAVE), (x, y0, PEAK), .2, RIM, 4)
    m.beam((EAST, y0, PEAK), (WEST, y0, PEAK), .22, RIM, 4)
    for a, b in ((EAST, left), (right, WEST)):
        m.beam((a, y1, EAVE), (b, y1, EAVE), .2, RIM, 4)
    if m.detail:
        lift = .1

        def bar(x0, x1, y2, y3):
            m.quad((x0, y2, crown(y2)+lift), (x1, y2, crown(y2)+lift),
                   (x1, y3, crown(y3)+lift), (x0, y3, crown(y3)+lift), RIM)
        for j in range(31):
            x = EAST+.1+j*(WEST-EAST-.2)/30
            bar(x-.07, x+.07, y0, back if left < x < right else y1)
        for j in range(1, 10):
            y = y0+j*(y1-y0)/10
            for a, b in ((EAST, WEST),) if y < back else ((EAST, left), (right, WEST)):
                bar(a, b, y-.07, y+.07)
        for x in range(1, 13):
            t = left+x*2
            m.quad((t+.08, back+.09, floor), (t-.08, back+.09, floor), (t-.08, back+.09, crown(back)), (t+.08, back+.09, crown(back)), RIM)


def blade(m):
    """A thin street front, a dark slot and the machinery between them."""
    m.prism([(-15.6, 4.3), (25.2, 4.3), (25.2, 11.35), (-15.6, 11.35)], 0, 196, DARK, cap="a49c8d")
    m.box(4.8, 3.15, 0, 45, 2.5, TOP-.4, glass("8ba4a7"), top=False, bottom=False)
    m.box(4.8, 3.2, TOP-.4, 45.2, 2.7, .4, "e1e3df")
    ring = [(EAST+.1, 1.9), (WEST-.2, 1.9), (WEST-.2, 4.4), (EAST+.1, 4.4)]
    face = Face(m, lambda z: ring[0], lambda z: ring[1])
    storeys(m, face, HOTEL, 16, ROOMS, 15, 6, PALE, SPANDREL, .84, .1)
    storeys(m, face, HOTEL+16*ROOMS, 35, STEP, 15, 7, PALE, SPANDREL, .84, .1)
    mullions(m, face, HOTEL, TOP-.4, 30)
    for i, x, u in ((1, WEST, WEST-.2), (3, EAST, EAST+.1)):
        f = Face(m, lambda z, i=i: ring[i], lambda z, i=i: ring[(i+1) % 4])
        if m.detail:
            for k in range(51):
                f.pane(0, 1, HOTEL+k*3.58, HOTEL+k*3.58+.8, SPANDREL, .07)
        # Bright service rail at the mouth of the slot.
        m.box(x-(.7 if x > 0 else -.7), 4.75, 0, .45, .45, 197, RIM, bottom=False)
    # Pale panels face the open rooftop well.
    m.quad((WEST-.3, 4.46, 196), (EAST+.2, 4.46, 196), (EAST+.2, 4.46, TOP-.4), (WEST-.3, 4.46, TOP-.4), metal("a9b1b3"))
    # Louvres fill the widening ends of the slot, stopping below the roof.
    for x, s in ((25.25, 1), (-15.65, -1)):
        if m.detail:
            for k in range(48):
                z = HOTEL+k*3.5
                m.box(x, (4.6+north(z))/2, z, .16, north(z)-4.6, .3, STEEL, top=False, bottom=False)
            for k in range(9):
                y = 4.8+k*.75
                m.box(x+s*.9, y, 194, .12, .12, 13-k*.62, STEEL, bottom=False)
        m.box(x+s*.9, 7.9, 193.6, .18, 6.9, .4, STEEL)
    # Window-cleaning cradle, rail and plant, kept in the overview.
    m.box(4.8, 9.6, 200.2, 37, .4, .4, RIM)
    for x in (-12, 4.8, 21.6):
        m.box(x, 9.6, 196, .35, .35, 4.2, STEEL, top=False, bottom=False)
    m.box(-7.5, 9.2, 200.6, 2.6, 1.7, 1.8, "d8dad4")
    m.beam((-7.5, 9.2, 202.2), (-1.5, 7.6, 206.2), .24, "d8dad4", 5)
    m.box(-1.5, 7.6, 205.8, 1.6, .9, .8, "d8dad4")
    for x, w in ((-11, 5), (-3, 4), (12, 7), (20, 4)):
        m.box(x, 7, 196, w, 2.2, 2.1, STEEL, bottom=False)


def podium(m):
    # The lobby stands back so the ballrooms float over the motor court.
    m.box(6.7, -8.55, 0, 33, 21.3, 6.6, glass("2c3a3f"), top=False, bottom=False)
    lobby = Face(m, lambda z: (-9.8, -19.2), lambda z: (23.2, -19.2))
    for j in range(11):
        if j % 3 != 1:
            lobby.pane((j+.08)/11, (j+.92)/11, .3, 4.6, warm("a88860"), .08)
    for x in (-7, 1, 9, 17, 24):
        m.beam((x, -19.9, 0), (x, -28.6, 6.7), .72, DARK, 4)

    m.box(5.6, -14.1, 6.6, 43.6, 32.2, 1, STEEL, top=False)
    m.prism([(-16.2, -30.2), (25.7, -30.2), (25.7, 2.1), (-16.2, 2.1)], 7.6, 21.8, glass("97adb0"), cap="8f8b84")
    m.box(26.5, -17.45, 6.6, 1.8, 25.5, 6.8, glass("8fa5a6"), top=RIM)
    # A deep lower gallery and a shallow upper one wrap opposite corners.
    m.box(12.3, -32.25, 6.6, 30.2, 4.1, 6.8, glass("8a9c9b"), top=RIM, bottom=STEEL)
    m.box(-3, -30.6, 13.9, 27.6, .8, 4.8, glass("a4b8b9"), top=RIM)
    m.box(-16.5, -24.65, 13.9, .6, 12.7, 4.8, glass("a4b8b9"), top=RIM)
    for z in (6.6, 12.7):
        m.box(12.3, -32.3, z, 30.4, 4.3, .7, RIM)
        m.box(27.35, -17.45, z, .3, 25.5, .7, RIM)
    for z in (13.9, 18.4):
        m.box(-3, -30.7, z, 27.8, .9, .4, RIM)
        m.box(-16.6, -24.65, z, .6, 12.8, .4, RIM)
    m.box(10.7, -30.8, 13.9, .5, 1.3, 4.9, RIM)

    gallery = Face(m, lambda z: (-2.8, -34.3), lambda z: (27.4, -34.3))
    side = Face(m, lambda z: (27.4, -34.3), lambda z: (27.4, -4.7))
    for face, n in ((gallery, 14), (side, 14)):
        for j in range(n):
            if j % 5 in (1, 2) or j == 9:
                face.pane((j+.08)/n, (j+.92)/n, 7.5, 12.5, warm("b09b7d"), .09)
            if m.detail:
                face.pane(j/n, j/n+.004, 7.3, 12.7, STEEL, .12)
    walls = [((-16.2, -30.2), (25.7, -30.2), 20), ((25.7, -30.2), (25.7, 2.1), 15), ((-16.2, 2.1), (-16.2, -30.2), 15)]
    if m.detail:
        for a, b, n in walls:
            face = Face(m, lambda z, a=a: a, lambda z, b=b: b)
            for j in range(n+1):
                face.pane(max(0, j/n-.0014), min(1, j/n+.0014), 7.7, 21.7, RIM, .06)
            for z in (13.6, 17.6):
                face.pane(0, 1, z, z+.1, RIM, .07)
        for j in range(18):
            x = -16.4+j*1.55
            m.box(x, -31.12, 14.3, .08, .08, 4.1, RIM, top=False, bottom=False)

    # Shadow storey and broad roof, open over a row of garden bays.
    m.box(4.8, -15.7, 21.8, 37.6, 25, 2.9, glass("334247"), top=False, bottom=False)
    m.box(4.8, -19.6, 24.7, 45.8, 32.8, 1.5, STEEL, top="d2d4d0")
    m.box(4.8, -19.4, 26.2, 40.6, 28.2, .1, "a5a5a2", bottom=False)
    for x in (-17.3, 26.9):
        m.box(x, .35, 24.7, 1.6, 7.1, 1.5, STEEL, top="d2d4d0")
    m.box(4.8, -.55, 21.5, 45.2, 5.1, .4, RIM, top="8f8b84")
    for j in range(1, 10):
        m.box(-17.3+j*4.42, -.6, 25.2, .4, 5.2, .7, RIM)
        if m.detail:
            m.box(-19.2+j*4.42, -.6, 21.9, 1.7, 1.1, .7, "6b665e")
    m.box(4.8, -3.1, 21.8, 45, .3, 2.9, DARK, top=False, bottom=False)
    # Rooflight.
    m.box(4.2, -22.6, 26.3, 15.4, 5.4, .7, "d2d4d0")
    m.box(4.2, -22.6, 27, 14.6, 4.6, .12, glass("4c696c"))
    if m.detail:
        for j in range(1, 10):
            m.box(-3.1+j*1.46, -22.6, 27.1, .12, 4.6, .12, RIM)
        m.box(-8.5, -25.5, 26.3, 4.2, 3.6, .15, "c2c2bd")

    # Paving stays flat. The entrance fascia is deliberately blank.
    m.box(-7.6, -31.3, 5.35, 9, .35, .95, washed("c8c6be"))
    m.box(-7.6, -26.6, 5.9, 9, 9.2, .5, DARK)
    m.box(4.8, -28, 0, 46, 17.5, .05, pavers("aaa699"), bottom=False)
    if m.detail:
        for j in range(8):
            m.box(-17+j*6.2, -28, .05, .7, 17.5, .02, "5b5c5c", bottom=False)
        for y in (-35, -29, -23):
            m.box(4.8, y, .05, 46, .7, .02, "5b5c5c", bottom=False)
    for x in (-13, 22):
        m.column(x, -34.6, .05, 1.3, .9, "c9c1b2", 10, cap="5b7a48")
    for x in (-3, 5, 13):
        m.light(x, -25.5, 5.9, 8, "ffbf84")


def build(m):
    tower(m)
    blade(m)
    podium(m)
