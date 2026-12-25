"""Admiralty Arch, between The Mall and Trafalgar Square, London.

Two concave stone fronts stand back to back. Each is an arc of about 29 m
radius. The Trafalgar Square arc is turned 15 degrees to hide the bend in
the processional route. +Y looks from The Mall towards the square.
"""
from math import cos, sin, pi, hypot, radians
from art import ashlar, glass, metal, standing_seam, warm, washed, along, edges, rectangle


class Arc:
    """A concave front, walked left to right as seen from outside.
    s is measured from the middle of the front, and out points to the viewer."""
    def __init__(self, x, y, r, middle, half):
        self.x, self.y, self.r, self.middle = x, y, r, radians(middle)
        self.half = half

    def xy(self, s, out=0):
        a = self.middle - s/self.r
        return (self.x+(self.r-out)*cos(a), self.y+(self.r-out)*sin(a))


class Flat:
    def __init__(self, a, b):
        self.a, self.b = a, b
        self.length = hypot(b[0]-a[0], b[1]-a[1])
        self.half = self.length/2
        self.u, self.v = (b[0]-a[0])/self.length, (b[1]-a[1])/self.length

    def xy(self, s, out=0):
        t = s+self.half
        return (self.a[0]+t*self.u+out*self.v, self.a[1]+t*self.v-out*self.u)


CENTRE, WING = 17.7, 32.8        # half lengths along each front
BAY = (WING-CENTRE)/6
ARCHES = (-8.6, 0, 8.6)          # carriage arches
FOOT = (-15.3, 15.3)             # pedestrian arches
COLUMNS = (-17.35, -12.95, -4.3, 4.3, 12.95, 17.35)
MALL = Arc(0, -34.9, 29.3, 90, WING)
SQUARE = Arc(-7.35, 33.6, 29, 284.7, WING)
FRONTS = (MALL, SQUARE)

STOPS = ([-WING+BAY*i for i in range(6)] + [-CENTRE, -12.95, -10.08, -7.18, -4.3, -1.43,
         1.43, 4.3, 7.18, 10.08, 12.95, CENTRE] + [CENTRE+BAY*(i+1) for i in range(6)])
MALL_LINE = [MALL.xy(s) for s in STOPS]
SQUARE_LINE = [SQUARE.xy(s) for s in STOPS]
SOUTH, SOUTH_KNEE, EAST = (30.9, -22.5), (41, 0), (47.8, 23.7)
EAST_END, WEST, WEST_END = (25.2, 31.7), (-46.8, -3), (-30.9, -22.5)
FOOTPRINT = MALL_LINE + [SOUTH, SOUTH_KNEE, EAST, EAST_END] + SQUARE_LINE + [WEST, WEST_END]
SIDES = [(Flat(SOUTH, SOUTH_KNEE), 3), (Flat(SOUTH_KNEE, EAST), 3), (Flat(EAST, EAST_END), 3),
         (Flat(SQUARE_LINE[-1], WEST), 2), (Flat(WEST, WEST_END), 2)]
ENDS = [Flat(WEST_END, MALL_LINE[0]), Flat(MALL_LINE[-1], SOUTH)]


def ground():
    """Paving beside the two wings. A narrow strip joins them under the arches,
    so that the live map keeps its own carriageways."""
    right = [MALL.xy(s, 3) for s in (CENTRE, 23, 28, WING)]
    left = [MALL.xy(s, 3) for s in (-WING, -28, -23, -CENTRE)]
    back_right = [SQUARE.xy(s, 2) for s in (-WING, -28, -23, -CENTRE)]
    back_left = [SQUARE.xy(s, 2) for s in (CENTRE, 23, 28, WING)]
    return (left + [(-13.6, -5.2), (-13.6, -.3), (13.6, -.3), (13.6, -5.2)] + right +
            [(25, -24), (31.6, -24), (42.2, -.4), (49.2, 24.5), (25, 33.2)] + back_right +
            [(13.6, 9), (13.6, .3), (-13.6, .3), (-13.6, 4)] + back_left +
            [(-30.2, 16.6), (-48.6, -3), (-31.6, -24), (-25, -24)])


def mask():
    half = len(STOPS)//2
    left = [p for s, p in zip(STOPS, MALL_LINE) if s <= -CENTRE]
    right = [p for s, p in zip(STOPS, MALL_LINE) if s >= CENTRE]
    back_right = [p for s, p in zip(STOPS, SQUARE_LINE) if s <= -CENTRE]
    back_left = [p for s, p in zip(STOPS, SQUARE_LINE) if s >= CENTRE]
    middle = [MALL.xy(-CENTRE), MALL.xy(CENTRE), SQUARE.xy(-CENTRE), SQUARE.xy(CENTRE)]
    return [left+back_left+[WEST, WEST_END], right+[SOUTH, SOUTH_KNEE, EAST, EAST_END]+back_right, middle]


PLACE = dict(name="Admiralty Arch", at=[-0.128663, 51.506741], angle=-56.7,
             group="attraction", view=[0, -4, 11, 18.15, 57, 34], detail=70,
             replace=mask(), lot=dict(ground=ground(), surface="plaza"))

STONE = ashlar("d9d1c0")
PALE = ashlar("e8e1d2")
SHADE = ashlar("b9b09f")
VAULT = washed("d8cbb0")
LEAD = standing_seam("b4b5b1")
SLATE = standing_seam("747b83")
PANE = glass("46535e")
LAMP = warm("c9a878")
SASH = "e9e6dc"
IRON = metal("2c2f31")
MAST = metal("e6e6e2")

CORNICE, ATTIC, RAIL, CROWN = 13.5, 17.2, 19.2, 24.2


def offset(ring, d):
    """Move each edge of a counterclockwise ring outwards by d."""
    result = []
    for i, (x, y) in enumerate(ring):
        a, c = ring[i-1], ring[(i+1) % len(ring)]
        l1, l2 = hypot(x-a[0], y-a[1]), hypot(c[0]-x, c[1]-y)
        n1 = ((y-a[1])/l1, (a[0]-x)/l1)
        n2 = ((c[1]-y)/l2, (x-c[0])/l2)
        k = d/max(.35, 1+n1[0]*n2[0]+n1[1]*n2[1])
        result.append((x+k*(n1[0]+n2[0]), y+k*(n1[1]+n2[1])))
    return result


def band(m, ring, z, top, out, tint, under=True):
    outer = offset(ring, out)
    m.sides(outer, z, outer, top, tint)
    m.sides(outer, top, ring, top, tint)
    if under and m.detail:
        m.sides(ring, z, outer, z, SHADE)


def patch(m, face, s, z, w, h, tint, out):
    a, b = face.xy(s-w/2, out), face.xy(s+w/2, out)
    m.quad((*a, z), (*b, z), (*b, z+h), (*a, z+h), tint)


def block(m, face, s, z, w, h, depth, tint, back=0):
    """A projecting block with an open back against the wall."""
    a, b = face.xy(s-w/2, back), face.xy(s+w/2, back)
    c, d = face.xy(s+w/2, depth), face.xy(s-w/2, depth)
    for p, q in ((d, c), (c, b), (a, d)):
        m.quad((*p, z), (*q, z), (*q, z+h), (*p, z+h), tint)
    m.quad((*d, z+h), (*c, z+h), (*b, z+h), (*a, z+h), tint)
    if m.detail and z > 3 and h > .5:
        m.quad((*a, z), (*b, z), (*c, z), (*d, z), tint)


def window(m, face, s, z, w, h, key, hood=False):
    lit = key*37 % 101 % 8 == 0
    patch(m, face, s, z, w, h, LAMP if lit else PANE, .13)
    if m.detail:
        patch(m, face, s, z-.2, w+.44, h+.42, PALE, .08)
        patch(m, face, s, z, .07, h, SASH, .16)
        for t in (.33, .66):
            patch(m, face, s, z+h*t, w, .07, SASH, .16)
        block(m, face, s, z-.34, w+.6, .18, .3, PALE)
        if hood:
            block(m, face, s, z+h+.2, w+.7, .3, .42, PALE)


def bay(m, face, s, rows, key, w=1.22):
    """One wing bay. The south-east wing fits three floors under the cornice."""
    if rows == 3:
        for j, (z, h) in enumerate(((1.95, 2.35), (5.55, 2.35), (9.2, 1.75))):
            window(m, face, s, z, w, h, key*7+j*13+2, j == 1)
    else:
        for j, (z, h) in enumerate(((1.95, 3.7), (7.15, 3.75))):
            window(m, face, s, z, w, h, key*7+j*13+5, j == 0)
    window(m, face, s, 14.25, 1.08, 1.85, key*7+41)


def pilaster(m, face, s, w=.82):
    if not m.detail:
        return patch(m, face, s, 1.3, w, 10.1, PALE, .12)
    block(m, face, s, 1.3, w, 10.1, .24, STONE)
    if m.detail:
        block(m, face, s, 1.3, w+.24, .5, .36, PALE)
        block(m, face, s, 10.75, w+.26, .72, .42, PALE)


def opening(m, front, back, s0, s1, s, half, crown, top, rich):
    """Wall with a round arch, and the vault through to the other front."""
    n = (14 if rich else 8) if m.detail else (8 if rich else 5)
    curve = [(s-half*cos(pi*i/n), crown-half+half*sin(pi*i/n)) for i in range(n+1)]
    for face, flip in ((front, 1), (back, -1)):
        def quad(a, b, tint=STONE):
            """a and b are (s, low, high), left to right on the front."""
            if flip < 0:
                a, b = (-b[0], *b[1:]), (-a[0], *a[1:])
            p, q = face.xy(a[0]), face.xy(b[0])
            m.quad((*p, a[1]), (*q, b[1]), (*q, b[2]), (*p, a[2]), tint)
        quad((s0, 0, top), (s-half, 0, top))
        quad((s+half, 0, top), (s1, 0, top))
        for (a, za), (b, zb) in zip(curve, curve[1:]):
            quad((a, za, top), (b, zb, top))
        if m.detail:
            stones = 11 if rich else 5
            deep = 1.0 if rich else .62
            for i in range(stones):
                a, b = (pi*(i+t)/stones for t in (.07, .93))
                r = half+deep*(1.18 if i % 2 == 0 else .86)
                ring = [(half, a), (r, a), (r, b), (half, b)]
                pts = [(*face.xy(flip*s-k*cos(t), .13), crown-half+k*sin(t)) for k, t in ring]
                m.quad(*pts[::-1], PALE if i % 2 == 0 else SHADE)
            block(m, face, flip*s, crown-.15, .78 if rich else .5, 1.25 if rich else .7, .5, PALE)
    line = [(s-half, 0)] + curve + [(s+half, 0)]
    for (a, za), (b, zb) in zip(line, line[1:]):
        p, q = front.xy(a), front.xy(b)
        r, t = back.xy(-b), back.xy(-a)
        m.quad((*p, za), (*t, za), (*r, zb), (*q, zb), VAULT)


def body(m):
    outer = list(edges(FOOTPRINT))
    n = len(STOPS)
    square = len(MALL_LINE)+4
    for i, (a, b) in enumerate(outer):
        k = i if i < n-1 else i-square
        middle = 0 <= k < n-1 and abs(STOPS[k]+STOPS[k+1]) < 2*CENTRE
        low = 11.9 if middle else 0
        m.quad((*a, low), (*b, low), (*b, ATTIC), (*a, ATTIC), STONE)
    for s in ARCHES:
        opening(m, MALL, SQUARE, s-4.3, s+4.3, s, 3.2, 10.1, 11.9, True)
    for s in FOOT:
        a, b = sorted((s-2.4 if s < 0 else s+2.4, 12.9 if s > 0 else -12.9))
        opening(m, MALL, SQUARE, a, b, s, 1.2, 4.6, 11.9, False)
    m.cap(FOOTPRINT, ATTIC+.3, LEAD)
    band(m, FOOTPRINT, 11.5, 12.7, .3, STONE)
    band(m, FOOTPRINT, 12.7, CORNICE, .85, PALE)
    band(m, FOOTPRINT, ATTIC-.1, ATTIC+.3, .35, PALE)


def fronts(m):
    for f, face in enumerate(FRONTS):
        turn = 1 if f == 0 else -1
        for side in (-1, 1):
            rows = 3 if side*turn > 0 else 2
            for i in range(6):
                s = side*(CENTRE+BAY*(i+.5))
                bay(m, face, s, rows, 17*f+i+9*(side > 0))
            for i in range(1, 7):
                pilaster(m, face, side*(CENTRE+BAY*i-(.42 if i == 6 else 0)))
            s = side*15.3
            window(m, face, s, 6.45, 1.1, 1.95, 60+f*5+side, True)
            window(m, face, s, 9.55, 1.1, 1.3, 71+f*5+side)
            window(m, face, s, 14.25, 1.08, 1.85, 83+f*7+side)
        for i in range(9):
            window(m, face, -11.5+i*2.875, 14.25, 1.08, 1.85, 31+f*23+i*3)
        for s in COLUMNS:
            block(m, face, s, 0, 1.75, 2.15, 1.25, PALE)
            x, y = face.xy(s, .55)
            m.column(x, y, 2.15, .66, 8.5, STONE, 12 if m.detail else 6, upper=.57, cap=False)
            block(m, face, s, 10.65, 1.5, .85, 1.25, PALE)
            block(m, face, s, 11.5, 1.45, 1.3, .8, STONE)
            if m.detail:
                m.column(x, y, 2.15, .84, .35, PALE, 12)
        if m.detail:
            for s in (-4.3, 4.3):
                block(m, face, s, CORNICE, 1.5, 1.5, .85, PALE)
                block(m, face, s, CORNICE+1.5, 1.2, 1.5, .55, STONE)


def sides(m):
    for j, (face, rows) in enumerate(SIDES):
        n = 8
        step = (face.length-2)/n
        for i in range(n):
            bay(m, face, (i-(n-1)/2)*step, rows, 97+j*19+i)
        for i in range(n+1):
            pilaster(m, face, (i-n/2)*step)
    end = Flat(EAST_END, SQUARE_LINE[0])
    bay(m, end, 0, 3, 211)


def parapet(m, face, a, b, n):
    """Open balustrade between solid dies."""
    step = (b-a)/n
    for i in range(n):
        s = a+step*(i+.5)
        if not m.detail:
            block(m, face, s, ATTIC+.3, step, RAIL-ATTIC-.3, -.05, PALE, -.45)
            continue
        block(m, face, s, ATTIC+.3, step, .4, -.03, PALE, -.5)
        block(m, face, s, RAIL-.3, step, .3, .03, PALE, -.53)
        for t in (-.24, -.08, .08, .24):
            patch(m, face, s+t*step, ATTIC+.7, .17, .95, PALE, -.18)
        block(m, face, a+step*i, ATTIC+.3, .62, RAIL-ATTIC-.28, .06, STONE, -.56)
    # The roof side is plain. It closes the rail for the view from above.
    for i in range(n):
        p, q = face.xy(a+step*i, -.5), face.xy(a+step*(i+1), -.5)
        low = ATTIC+.3 if not m.detail else RAIL-.3
        m.quad((*q, low), (*p, low), (*p, RAIL), (*q, RAIL), PALE)


def crown(m):
    """The tall blind attic, blank where the building carries its inscription."""
    for face in FRONTS:
        for a, b in ((-WING, -CENTRE), (CENTRE, WING)):
            parapet(m, face, a, b, 6)
        parapet(m, face, -12.7, 12.7, 9)
    for face, _ in SIDES:
        parapet(m, face, -face.half, face.half, 8)
    stops = [s for s in STOPS if abs(s) <= CENTRE]
    ring = [MALL.xy(s, -1.15) for s in stops]+[SQUARE.xy(s, -1.15) for s in stops]
    m.prism(ring, ATTIC+.3, CROWN, STONE, cap=LEAD)
    band(m, ring, CROWN-.95, CROWN-.35, .5, PALE)
    for face in FRONTS:
        for a, b in zip(stops, stops[1:]):
            if m.detail and abs(a+b) < 25.5:
                s, w = (a+b)/2, b-a
                patch(m, face, s, 19.75, w+.01, 3.05, PALE, -1.06)
        for s in (-15.33, 15.33):
            pavilion(m, face, s)


def pavilion(m, face, s):
    def base(w, front, back):
        return [face.xy(s-w/2, front), face.xy(s+w/2, front), face.xy(s+w/2, back), face.xy(s-w/2, back)]
    m.prism(base(4.75, .12, -3.4), ATTIC+.3, 23.5, STONE, cap=False)
    m.prism(base(5.6, .55, -3.8), 23.5, 24.1, PALE, bottom=m.detail)
    m.prism(base(4.3, -.1, -3.2), 24.1, 25, STONE, cap=LEAD)
    # Plain oval in place of the carved royal cipher.
    n = 14 if m.detail else 8
    pts = [(*face.xy(s+.82*cos(2*pi*i/n), .28), 21.25+1.25*sin(2*pi*i/n)) for i in range(n)]
    for i in range(1, n-1):
        m.tri(pts[0], pts[i], pts[i+1], PALE)
    if m.detail:
        block(m, face, s, 19.3, 4.75, .3, .3, PALE)


def pedimented_end(m, face, right):
    """The single bay at each end of the forecourt, with its seated figure."""
    w = 2*face.half
    patch(m, face, 0, 2.7, 1.75, 8.5, SHADE, .06)
    for s in (-w/2+.62, w/2-.62):
        block(m, face, s, 1.2, 1.1, 10.1, .22, PALE)
    # Pediment over the cornice
    a, b, c = face.xy(-w/2-.7, .95), face.xy(w/2+.7, .95), face.xy(0, .95)
    d, e, f = face.xy(-w/2-.7, -.02), face.xy(w/2+.7, -.02), face.xy(0, -.02)
    z, p = CORNICE, CORNICE+1.75
    m.tri((*a, z), (*b, z), (*c, p), STONE)
    m.quad((*b, z), (*e, z), (*f, p), (*c, p), LEAD)
    m.quad((*a, z), (*c, p), (*f, p), (*d, z), LEAD)
    if m.detail:
        for q in (a, b):
            m.beam((*q, z+.1), (*c, p+.05), .17, PALE, 4)
    # Raised corner block over the end bay
    ring = [face.xy(-w/2, 0), face.xy(w/2, 0), face.xy(w/2, -3.6), face.xy(-w/2, -3.6)]
    m.prism(ring, ATTIC+.3, 20.4, STONE, cap=False)
    m.prism(offset(ring, .3), 20.4, 20.8, PALE, bottom=m.detail)
    m.prism(offset(ring, -.45), 20.8, 21.4, STONE, cap=LEAD)
    # Seated stone figure, reduced to a few masses
    block(m, face, 0, 0, 2.5, 2.1, 1.35, PALE)
    if m.detail:
        x, y = face.xy(0, .55)
        m.ellipsoid(x, y, 2.95, .98, .72, .95, PALE, 9, 6)
        m.ellipsoid(x, y, 4.25, .62, .46, .95, PALE, 8, 6)
        m.ellipsoid(x, y, 5.4, .27, .29, .36, PALE, 8, 5)
        x, y = face.xy(.28 if right else -.28, .95)
        m.ellipsoid(x, y, 2.75, .36, .45, .8, PALE, 7, 5)
        n = 12
        pts = [(*face.xy(.68*cos(2*pi*i/n), .2), 10+.95*sin(2*pi*i/n)) for i in range(n)]
        for i in range(1, n-1):
            m.tri(pts[0], pts[i], pts[i+1], PALE)
    else:
        block(m, face, 0, 2.1, 1.4, 3.4, .9, PALE)


def roofs(m):
    inset = 2.5
    ways = [s for s in STOPS if CENTRE < s < 30.5]
    left = ([(-31.6, -17.2)] + [MALL.xy(-s, -inset) for s in ways[::-1]] +
            [MALL.xy(-CENTRE-.6, -inset), SQUARE.xy(CENTRE+.6, -inset)] +
            [SQUARE.xy(s, -inset) for s in ways] + [(-43.1, -3.4)])
    right = ([SQUARE.xy(-CENTRE-.6, -inset), MALL.xy(CENTRE+.6, -inset)] +
             [MALL.xy(s, -inset) for s in ways] + [(31.1, -16), (38.4, .5), (44.6, 22),
              (26.6, 28.3)] + [SQUARE.xy(-s, -inset) for s in ways[::-1]])
    z = ATTIC+.3
    for ring in (left, right):
        m.prism(ring, z, 20.3, SLATE, cap=LEAD, roof=offset(ring, -1.35))
    # Dormers follow the bays behind the balustrade.
    for f, face in enumerate(FRONTS):
        for side in (-1, 1):
            for i in range(5):
                s = side*(CENTRE+BAY*(i+.5)+.3)
                block(m, face, s, z+.5, 1.3, 1.7, -2.35, PALE, -4)
                if m.detail:
                    patch(m, face, s, z+.8, .85, 1.1, PANE, -2.28)
    # Stone chimney stacks. Their number and size are estimates.
    for x, y, a in ((-33.2, -10.6, -.86), (-35.4, 2.6, .81), (-24.6, 5, .1),
                    (31.2, -7, 1.15), (40.4, 15.6, 1.29), (32.6, 22.6, -.33), (24.8, 11, .9)):
        m.box(x, y, 19.8, 3, 1.15, 2.6, STONE, a, bottom=False)
        if m.detail:
            m.box(x, y, 22.4, 3.3, 1.45, .28, PALE, a)
            for t in (-.95, 0, .95):
                m.column(x+t*cos(a), y+t*sin(a), 22.68, .2, .55, "a87b62", 6)
    # Glazed light over the north-west wing and plain plant housings.
    ring = rectangle(-30.6, -4.2, 8, 5, .12)
    m.prism(ring, 20.2, 20.7, PALE, cap=False)
    a, b = along(ring[0], ring[3], .5), along(ring[1], ring[2], .5)
    p, q = (*along(a, b, .12), 22), (*along(a, b, .88), 22)
    v = [(*r, 20.7) for r in ring]
    pane = glass("6d8792")
    m.quad(v[0], v[1], q, p, pane)
    m.quad(v[2], v[3], p, q, pane)
    m.tri(v[1], v[2], q, pane)
    m.tri(v[3], v[0], p, pane)
    if m.detail:
        for t in (.15, .32, .5, .68, .85):
            c, d, e = along(ring[0], ring[1], t), along(ring[3], ring[2], t), along(a, b, .12+.76*t)
            m.wire((*c, 20.74), (*e, 22.04), .06, MAST)
            m.wire((*d, 20.74), (*e, 22.04), .06, MAST)
    m.box(34.2, 6.6, 20.2, 7.2, 5, 1.5, LEAD, 1.29, bottom=False)
    for x in (-8.4, 8.4):
        m.box(x, 0, CROWN, 3.4, 2.4, .75, LEAD, bottom=False)


def flagstaff(m):
    x, y = 0, 0
    m.column(x, y, CROWN, .5, .5, PALE, 8)
    m.column(x, y, CROWN+.5, .15, 17.3, MAST, 6, upper=.08)
    m.column(x, y, 42, .17, .2, metal("c4a45b"), 6)
    for a in (.25, .75, 1.25, 1.75):
        m.wire((x, y, 31.4), (x+3.1*cos(a*pi), y+3.1*sin(a*pi), CROWN), .035, MAST)
    # A small, simplified Union Flag, held flat to one side.
    w, h, top = 3.2, 1.6, 41.6
    for tint, u0, u1, v0, v1, d in (("24386f", 0, 1, 0, 1, 0), ("eeeae0", .4, .6, 0, 1, .02),
                                    ("eeeae0", 0, 1, .33, .67, .02), ("b5303a", .44, .56, 0, 1, .04),
                                    ("b5303a", 0, 1, .4, .6, .04)):
        for k in (-1, 1):
            p = [(x+.1+w*u, y+k*(.02+d), top-h+h*v) for u, v in ((u0, v0), (u1, v0), (u1, v1), (u0, v1))]
            m.quad(*(p if k < 0 else p[::-1]), tint)


def gates(m):
    """Plain ironwork in the central carriage arch. The crest is left out."""
    half, spring = 3.12, 6.9
    n = 15 if m.detail else 7
    for i in range(n):
        x = half*(2*(i+.5)/n-1)
        top = spring+(half*half-x*x)**.5
        m.wire((x, -3.6, .15), (x, -3.6, top), .055 if m.detail else .08, IRON)
    for z in (.4, 2.4, 6.2, spring):
        m.wire((-half, -3.6, z), (half, -3.6, z), .08, IRON)
    for x in (-half, 0, half):
        m.box(x, -3.6, 0, .16, .16, 6.9, IRON, bottom=False)


def forecourt(m):
    """Low stone balustrades around the basement areas on the Mall side."""
    for side in (-1, 1):
        a, b = sorted((side*(CENTRE+1.6), side*(WING-.2)))
        n = 6
        step = (b-a)/n
        for i in range(n):
            s = a+step*(i+.5)
            if m.detail:
                block(m, MALL, s, 0, step, .32, 2.3, PALE, 1.95)
                block(m, MALL, s, .92, step, .2, 2.34, PALE, 1.9)
                for t in (-.3, -.1, .1, .3):
                    patch(m, MALL, s+t*step, .32, .18, .6, PALE, 2.15)
                for low, high in ((0, .32), (.92, 1.12)):
                    p, q = MALL.xy(s-step/2, 1.92), MALL.xy(s+step/2, 1.92)
                    m.quad((*q, low), (*p, low), (*p, high), (*q, high), PALE)
            else:
                patch(m, MALL, s, 0, step, 1.12, PALE, 2.3)
        if m.detail:
            for i in range(n+1):
                m.box(*MALL.xy(a+step*i, 2.13), 0, .56, .56, 1.3, STONE, MALL.middle-(a+step*i)/MALL.r, bottom=False)


def lights(m):
    for s in ARCHES:
        x, y = along(MALL.xy(s), SQUARE.xy(-s), .5)
        m.light(x, y, 6.6, 7.5, "ffc983", True)
        if m.detail:
            m.wire((x, y, 10), (x, y, 7), .03, IRON)
            m.column(x, y, 6.2, .22, .8, IRON, 6, upper=.3)
    for s in FOOT:
        x, y = along(MALL.xy(s), SQUARE.xy(-s), .5)
        m.light(x, y, 3.4, 4, "ffc983")
    for face in FRONTS:
        for s in COLUMNS:
            m.light(*face.xy(s, 1.6), 3.2, 5.6, "ffd8a0")
        for s in (-15.3, -8.6, 0, 8.6, 15.3):
            m.light(*face.xy(s, .9), 20.2, 5.2, "ffd8a0")


def build(m):
    body(m)
    fronts(m)
    sides(m)
    crown(m)
    pedimented_end(m, ENDS[0], False)
    pedimented_end(m, ENDS[1], True)
    roofs(m)
    flagstaff(m)
    gates(m)
    forecourt(m)
    lights(m)
