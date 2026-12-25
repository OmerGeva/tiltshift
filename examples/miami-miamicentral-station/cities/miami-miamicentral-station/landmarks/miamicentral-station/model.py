"""MiamiCentral, the station building on NW 1st Avenue, Miami.

A white concrete zigzag carries the tracks over the street. Its nodes sit
6.05 m apart, and two of every three drop a leg to a shared foot. The south
half is a roofed hall. The north half is an open court of tracks that ends
at the garage deck, which belongs to the towers and is not part of this model.

X runs along NW 3rd Street, Y along NW 1st Avenue. Zero is the sidewalk.
"""
from art import glass, lit, metal, pavers, warm

W, E, S, N = -19.8, 46.9, -51.2, 34.3
PLACE = dict(name="MiamiCentral", at=[-80.19585, 25.7775], angle=2,
             group="attraction", view=[14, -9, 8, 18.75, 60, -38], anchor=[13, -28, 23],
             detail=110, replace=[[(W, S), (E, S), (E, N), (W, N)]],
             lot=dict(ground=[W-.8, S-.8, E+.8, N+.2], surface="plaza"))

WHITE = "efe9dc"
SHADE = "dcd4c4"
ROOF = "e9e7e0"
TAN = "b39c84"
SOFFIT = "a18b75"
GLASS = glass("34454c")
FRAME = metal("595a56")
YELLOW = "f0c02c"
DECK = "b9bbb8"
TRACK = "8d8a83"
PIT = "4b4a48"
RAIL = metal("6e655d")

NODE, TOP, ROOF_Z = 10.8, 21.35, 22.1      # underside of truss, roof slab, roof
COURT = (-13.3, -8.9, 36.2, N)             # open to the sky
PITCH = 6.05


def block(m, x0, y0, z0, x1, y1, z1, tint, top=None, bottom=False):
    m.box((x0+x1)/2, (y0+y1)/2, z0, x1-x0, y1-y0, z1-z0, tint, top=top, bottom=bottom)


class Side:
    """One truss face. s runs along it. Depths are measured outward."""
    def __init__(self, m, place, first, step, count, low, high, foot, legs, corner):
        self.corner = corner
        self.m, self.place = m, place
        self.nodes = [first+step*i for i in range(count)]
        self.step, self.low, self.high, self.foot, self.legs = step, low, high, foot, legs

    def slab(self, bottom, top, z0, z1, d0, d1):
        """A leaning slab. Each end is a (from, to) range along the face."""
        a, b, c, d = [self.place(s, o) for s, o in
                      ((bottom[0], d0[1]), (bottom[1], d0[1]), (bottom[1], d0[0]), (bottom[0], d0[0]))]
        e, f, g, h = [self.place(s, o) for s, o in
                      ((top[0], d1[1]), (top[1], d1[1]), (top[1], d1[0]), (top[0], d1[0]))]
        low, high = [a, b, c, d], [e, f, g, h]
        area = sum(p[0]*q[1]-q[0]*p[1] for p, q in zip(low, low[1:]+low[:1]))
        if area < 0:
            low, high = low[::-1], high[::-1]
        self.m.prism(low, z0, z1, WHITE, cap=False, roof=high)

    def build(self, last):
        half = self.step/2
        for i, s in enumerate(self.nodes):
            for way in (-1, 1):
                if (i == 0 and way < 0) or (i == len(self.nodes)-1 and way > 0 and not last):
                    continue
                unit = way*(1 if half > 0 else -1)
                # End members run on to the corner, where the two faces meet.
                end = s-unit*self.corner if i in (0, len(self.nodes)-1) and not (last and i) else s
                self.slab((end, s+unit*.88), (s+way*half-unit*.92, s+way*half), NODE, TOP, self.low, self.high)
        for i in self.legs:
            a, b = self.nodes[i], self.nodes[i+1]
            mid, unit = (a+b)/2, 1 if half > 0 else -1
            self.slab((mid-unit*1.12, mid), (a-unit*.72, a+unit*.72), 0, NODE, self.foot, self.low)
            self.slab((mid, mid+unit*1.12), (b-unit*.72, b+unit*.72), 0, NODE, self.foot, self.low)
        # Tan fascia panels hang between the nodes.
        for a, b in zip(self.nodes, self.nodes[1:]):
            unit = 1 if b > a else -1
            x0, y0 = self.place(a+unit*.9, self.low[0]+.15)
            x1, y1 = self.place(b-unit*.9, self.low[1]-.35)
            block(self.m, min(x0, x1), min(y0, y1), NODE+.22, max(x0, x1), max(y0, y1), 12.85, TAN, bottom=True)


def truss(m):
    # Node lines: east x 43.6, west -16.9, south y -47.3.
    Side(m, lambda s, o: (43.0+o, s), -47.3, PITCH, 14, (0, 1.6), (1.4, 3.75), (-.7, .8),
         (2, 5, 8, 11), 1.3).build(True)
    Side(m, lambda s, o: (-16.1-o, s), -47.3, PITCH, 14, (0, 1.6), (1.3, 3.55), (-.7, .8),
         (2, 5, 8, 11), 1.3).build(True)
    Side(m, lambda s, o: (s, -46.9-o), 43.6, -PITCH, 11, (0, 1.7), (2.1, 4.15), (-.7, .8),
         (1, 4, 7), .9).build(False)


def roof(m):
    outline = [(W, S), (E, S), (E, N), (W, N)]
    x0, y0, x1, y1 = COURT
    court = [(x0, y0), (x0, y1-.35), (x1, y1-.35), (x1, y0)]
    slots = [(42.4, a, 44.0, b) for a, b in ((-48.1, -38.2), (-36.8, -26.0), (-24.8, -19.8))]
    slots += [(-17.9, a, -16.9, b) for a, b in ((-48.1, -38.2), (-36.8, -26.0), (-24.8, -19.8))]
    slots += [(a, -49.1, b, -48.3) for a, b in ((-16.4, -9.6), (-8.4, 2.2), (3.4, 8.6), (27.8, 38.6), (39.8, 42.0))]
    holes = [court]+[[(a, b), (a, d), (c, d), (c, b)] for a, b, c, d in slots]
    m.cap(outline, ROOF_Z, ROOF, holes)
    # The underside follows the same openings. Reverse the winding.
    before = len(m.faces)
    m.cap([(x, y) for x, y in outline], TOP, SHADE, holes)
    m.faces[before:] = [(a, c, b, t) for a, b, c, t in m.faces[before:]]
    m.sides(outline, TOP, outline, ROOF_Z, WHITE)
    for hole in holes:
        m.sides(hole, TOP, hole, ROOF_Z, SHADE)
    # Raised lip beside the slots, and the few vents found in the survey.
    block(m, 42.02, -47.9, ROOF_Z, 42.36, -19.8, 22.5, WHITE)
    block(m, -16.86, -47.9, ROOF_Z, -16.5, -19.8, 22.5, WHITE)
    for x, y, r, h in VENTS:
        m.column(x, y, ROOF_Z, r, h, metal("b9bbb8"), 8)


VENTS = [(13.8, -29.4, .35, .9), (35.1, -31.4, .45, 1.95), (5.2, -33.4, .4, 1.9), (15.7, -37.9, .45, 2.35),
         (20.2, -37.7, .45, 2.4), (-11.2, -26.4, .3, .8), (-11.3, -38.6, .3, .8)]


def hall(m):
    """Waiting hall behind the truss, with a continuous window band."""
    x0, x1, y0, y1 = -15.9, 41.8, -46.6, COURT[1]-.3
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.prism(ring, 12.7, 16.1, TAN, cap=False)
    m.prism(ring, 16.1, 19.75, GLASS, cap=False)
    m.prism(ring, 19.75, TOP, TAN, cap=False)
    for f, face in enumerate(m.walls(ring)):
        n = round(face.length/3.02)
        w = face.length/n
        for i in range(n):
            if (i*7+f*5+i*i) % 11 < 3:
                face.panel((i+.5)*w, 16.35, w-.3, 3.1, warm("8c8a7b"), .06)
            if m.detail and i:
                face.panel(i*w, 16.1, .13, 3.65, FRAME, .09)
        if f == 2:
            # Doors from the hall to the platforms.
            for s in (9, 20, 31, 44):
                face.panel(s, 16.15, 4.2, 2.6, lit("d7bd8d"), .1)


def base(m):
    """Raised floor, glass lobby and the soffit that slopes back to it."""
    x0, x1, y0, y1 = -12.4, 38.2, -43.2, N-.1
    low = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    high = [(x0-1.2, y0-1.3), (x1+1.3, y0-1.3), (x1+1.3, y1), (x0-1.2, y1)]
    top = 9.75
    block(m, W+.6, -45.6, 0, E-.9, N, .6, pavers("b7b2a8"))
    for i in range(3):
        block(m, W+3+i*.02, -45.6-.55*(3-i), 0, E-5-i*.02, -45.6-.55*(2-i), .15*(i+1), pavers("c8c3b8"))
    m.sides(low, .6, high, top, GLASS)
    outer = [(-17.0, -48.0), (43.9, -48.0), (43.9, N), (-17.0, N)]
    for i in (3, 0, 1):
        a, b = outer[i], outer[(i+1) % 4]
        c, d = high[(i+1) % 4], high[i]
        m.quad((*b, NODE+.12), (*a, NODE+.12), (*d, top), (*c, top), SOFFIT)

    def on(face, s, h, out=.06):
        """A point on the leaning glass. s is a fraction of its length."""
        a, b = low[face], low[(face+1) % 4]
        c, d = high[face], high[(face+1) % 4]
        t = (h-.6)/(top-.6)
        n = ((0, -1), (1, 0), (0, 1), (-1, 0))[face]
        p = [a[k]+(b[k]-a[k])*s for k in (0, 1)]
        q = [c[k]+(d[k]-c[k])*s for k in (0, 1)]
        return tuple(p[k]+(q[k]-p[k])*t+n[k]*out for k in (0, 1))+(h,)

    def pane(face, s0, s1, h0, h1, tint, out=.06):
        m.quad(on(face, s0, h0, out), on(face, s1, h0, out), on(face, s1, h1, out), on(face, s0, h1, out), tint)

    for face, length, n in ((0, 50.6, 30), (1, 77.4, 46), (3, 77.4, 46)):
        for i in range(n):
            for r, (h0, h1) in enumerate(((.75, 3.3), (3.6, 6.2), (6.5, 9.5))):
                if (i*5+r*7+face*3+i*i*(r+1)) % 17 < 3:
                    pane(face, (i+.08)/n, (i+.92)/n, h0, h1, warm("7f8176"))
            if m.detail:
                pane(face, (i-.035)/n if i else 0, (i+.035)/n, .6, top, FRAME, .1)
        for h in (3.4, 6.3):
            pane(face, 0, 1, h, h+.2, FRAME, .11)
        # Portals with a yellow reveal. The sign rail above stays blank.
        for s in {0: (.3, .82), 1: (.13, .5, .86), 3: (.5,)}[face]:
            w = 2.5/length
            pane(face, s-w, s+w, .6, 3.95, TAN, .5)
            pane(face, s-w*.86, s+w*.86, .6, 3.65, YELLOW, .53)
            pane(face, s-w*.72, s+w*.72, .6, 3.3, lit("dfc48f"), .56)
            if m.detail:
                for t in (-.24, 0, .24):
                    pane(face, s+w*t*1.5-.05/length, s+w*t*1.5+.05/length, .6, 3.3, FRAME, .6)
                pane(face, s-w*.9, s+w*.9, 4.6, 5.0, metal("8b8d8c"), .4)
    if m.detail:
        # White ribs cross the soffit from the nodes to the glass.
        def rib(a, b):
            m.beam((*a, NODE+.02), (*b, top+.02), .2, WHITE, 4)
        for i in range(13):
            y = -47.3+PITCH*i
            for t in (y, y+PITCH):
                if t < N and y+PITCH/2 > high[0][1]:
                    rib((43.4, t), (high[1][0], y+PITCH/2))
                    rib((-16.5, t), (high[0][0], y+PITCH/2))
        for i in range(10):
            x = 43.6-PITCH*i
            for t in (x, x-PITCH):
                if high[0][0] < x-PITCH/2 < high[1][0]:
                    rib((t, -47.4), (x-PITCH/2, high[0][1]))


def court(m):
    """Tracks and platforms. Every level and strip follows the survey."""
    x0, y0, x1, y1 = COURT
    m.cap([(-16.2, -48), (43.1, -48), (43.1, N), (-16.2, N)], 12.7, PIT)
    s, n = y0-.2, y1-.35
    for a, b in ((-12.0, -8.6), (-6.3, -3.0), (11.0, 14.4), (27.4, 30.6), (32.7, 36.1)):
        block(m, a, s, 12.7, b, n, 15.05, TRACK)
        for r in (-.72, .72):
            c = (a+b)/2+r
            if m.detail:
                block(m, c-.06, s+1.6, 15.05, c+.06, n, 15.22, RAIL)
        block(m, (a+b)/2-1.1, s+1.0, 15.05, (a+b)/2+1.1, s+1.5, 16.0, YELLOW)
    for a, b, z, edges in ((-15.9, -12.0, 16.1, (-12.35,)), (-3.0, 1.7, 16.1, (-2.7,)),
                           (14.4, 27.4, 16.75, (14.7, 27.1)), (36.1, 41.8, 16.75, (36.4,))):
        block(m, a, s, 12.7, b, n, z, DECK)
        for e in edges:
            block(m, e-.3, s+1.2, z, e+.3, n, z+.04, YELLOW)
    # Centre strip with staggered low enclosures.
    block(m, 2.3, s, 12.7, 9.45, n, 15.55, DECK)
    for a, b, c, d in ((3.0, -8.0, 5.7, 5.4), (6.0, 5.6, 8.6, 19.6), (3.0, 19.8, 5.7, n)):
        block(m, a, b, 15.55, c, d, 18.05, metal("8f979a"), top=metal("a7adae"))
    # Platform canopies: thin white slabs on a row of posts.
    for a, b, z in ((-2.05, 1.65, 20.4), (14.5, 18.05, 20.95), (23.5, 27.3, 20.95)):
        block(m, a, s, z-.4, b, n, z, WHITE, top=ROOF, bottom=True)
        floor = 16.1 if a < 0 else 16.75
        for i in range(7):
            block(m, (a+b)/2-.25, y0+3+i*6.05, floor, (a+b)/2+.25, y0+3.5+i*6.05, z-.4, SHADE, top=False)
        if m.detail:
            for i in range(6):
                y = y0+5.5+i*6.05
                m.quad(((a+b)/2+.1, y+2, z-.43), ((a+b)/2+.1, y, z-.43), ((a+b)/2-.1, y, z-.43),
                       ((a+b)/2-.1, y+2, z-.43), lit("ffe6bd"))
        m.light((a+b)/2, 6, floor+1, 7, "ffdca8")
        m.light((a+b)/2, 24, floor+1, 7, "ffdca8")
    # Covered side platforms, open above a solid parapet.
    for x, wall in ((37.0, 41.8), (-14.2, -15.9)):
        lo, hi = sorted((wall, wall-.3 if wall > 0 else wall+.3))
        block(m, lo, y0-.2, 12.7, hi, N, 17.0, TAN)
        block(m, lo+.1, y0, 17.95, hi-.1, N, 18.05, FRAME, bottom=True)
        for i in range(7):
            block(m, x-.35, y0+2+i*6.05, 16.1 if x < 0 else 16.75, x+.35, y0+2.7+i*6.05, TOP, SHADE, top=False)
            if m.detail:
                for k in range(3):
                    block(m, lo+.1, y0+k*2+i*6.05, 17.0, hi-.1, y0+.1+k*2+i*6.05, 17.95, FRAME, top=False)
    # The deck carries on under the garage. Close the cut with one dark wall.
    block(m, -16.2, N-.35, 0, 43.1, N, TOP, "57585a", top=False)


def build(m):
    base(m)
    court(m)
    hall(m)
    truss(m)
    roof(m)
    # Soft light behind the zigzag, falling onto the sidewalk.
    for i in range(7):
        y = -42+i*12.1
        m.light(42.4, y, 8.8, 7, "ffe0b0")
        m.light(-15.6, y, 8.8, 6, "ffe0b0")
    for x in (-8, 4, 16, 28):
        m.light(x, -46.4, 8.8, 7, "ffe0b0")
