"""SMU Lee Kong Chian School of Business, 50 Stamford Road, Singapore.

Two tiled wings step up toward a planted court. Striped stone stair towers
frame a serpentine glass front. +Y runs from Stamford Road into the block.
"""
from math import cos, hypot, pi, sin
from art import ashlar, clay, clear_glass, glass, metal, pavers, warm, washed

PLACE = dict(
    name="SMU Lee Kong Chian School of Business", at=[103.85053, 1.2953],
    angle=-38, group="attraction", view=[0, -4, 10, 18.75, 57, 62], detail=88,
    replace=[[(-37.4, -44.3), (-22.9, -43.6), (-18, -41.2), (-9, -41), (4, -36),
              (20.8, -37.1), (35.4, -38.3), (40.4, 52.3), (20.7, 53.5),
              (20.2, 27.4), (-40.5, 27.4)]],
    lot=dict(ground=[(-39, -48.4), (-17, -48.4), (18, -42.8), (36.8, -40),
                     (41.6, 53.3), (19.5, 54.5), (19.2, 28), (-41.4, 28)],
             surface="plaza"))

GREEN = glass("4f8b82")
PALE = glass("83aaa3")
DARK = glass("293b40")
ROOM = warm("8d9786")
GRANITE = ashlar("a5a6a4")
SLATE = ashlar("50545b")
BUFF = ashlar("cdb892")
WHITE = "dedfda"
FASCIA = metal("aeb4b5")
STEEL = metal("7c878a")
TILE = clay("80483f")
TERRACE = pavers("aaa9a2")
FLOORS = (9.8, 14.0, 18.1)
DECK = 22.3
EAVE, RIDGE = 20.65, 27.6


def ccw(ring):
    area = sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(ring, ring[1:]+ring[:1]))
    return list(ring) if area > 0 else list(ring)[::-1]


def front(x):
    """The serpentine curtain wall, bulging on the left and hollow at right."""
    t = (x+19)/35
    return -38.7+6.5*t-2.5*sin(2*pi*t)


class Wing:
    """s runs back from Stamford Road, u runs inward from the low eave."""
    def __init__(self, m, a, b, side):
        self.m, self.side = m, side
        self.o = a
        self.length = hypot(b[0]-a[0], b[1]-a[1])
        self.d = ((b[0]-a[0])/self.length, (b[1]-a[1])/self.length)
        self.n = (self.d[1]*side, -self.d[0]*side)

    def p(self, s, u):
        return (self.o[0]+s*self.d[0]+u*self.n[0], self.o[1]+s*self.d[1]+u*self.n[1])

    def rect(self, s0, s1, u0, u1):
        return ccw([self.p(s0, u0), self.p(s1, u0), self.p(s1, u1), self.p(s0, u1)])

    def block(self, s0, s1, u0, u1, z, top, tint, cap=None, bottom=False):
        self.m.prism(self.rect(s0, s1, u0, u1), z, top, tint, cap, bottom=bottom)

    def face(self, s0, s1, u):
        a, b = self.p(s0, u), self.p(s1, u)
        return self.m.wall(b, a) if self.side > 0 else self.m.wall(a, b)

    def slope(self, s0, s1, u0, z0, u1, z1, tint, down=False):
        ring = [(*self.p(s0, u0), z0), (*self.p(s0, u1), z1),
                (*self.p(s1, u1), z1), (*self.p(s1, u0), z0)]
        if (self.side < 0) != down:
            ring.reverse()
        self.m.quad(*ring, tint)


def glazing(m, wall, seed, z=12.55, inner=False):
    """Two office floors: teal spandrels, dark strips, thin metal sunshades."""
    n = max(2, round(wall.length/3))
    w = wall.length/n
    for f in range(2):
        base = z+f*3.78
        wall.panel(wall.length/2, base+1.45, wall.length, 2.1, DARK, .06)
        for i in range(n):
            if (i*7+f*11+seed*5+i*i*3) % 17 < 3:
                wall.panel((i+.5)*w, base+1.55, w*.82, 1.75, ROOM, .12)
        if m.detail:
            wall.panel(wall.length/2, base+.08, wall.length, .1, FASCIA, .1)
            wall.panel(wall.length/2, base+1.36, wall.length, .1, FASCIA, .1)
            if not inner:
                for h, out in ((2.5, .62), (3.0, .5), (3.45, .38)):
                    wall.box(wall.length/2, base+h, wall.length, .5, .07, STEEL, out)
    if m.detail:
        for i in range(1, n):
            wall.panel(i*w, z, .09, 7.4, STEEL, .14)


def quiet(m, wall, floors, seed):
    """Plain strip windows with a few occupied rooms."""
    bays = max(2, round(wall.length/3.2))
    for z in floors:
        wall.panel(wall.length/2, z, wall.length-.4, 2.4, DARK, .06)
        for i in range(bays):
            if (i*5+seed*7+int(z)*3+i*i) % 19 < 3:
                wall.panel((i+.5)*wall.length/bays, z+.2, 2.3, 2.0, ROOM, .12)


def drum(m, wing, s0, s1, seed):
    """A buff lecture-room drum tucked under the overhanging offices."""
    n = 7 if m.detail else 3
    arc = [wing.p(s0+(s1-s0)*i/n, 6.5-2.3*sin(pi*i/n)) for i in range(n+1)]
    ring = ccw(arc+[wing.p(s1, 9), wing.p(s0, 9)])
    m.prism(ring, 4.2, 5.45, SLATE, cap=False)
    levels = 7 if m.detail else 1
    for i in range(levels):
        z = 5.45+i*7.1/levels
        m.prism(ring, z, z+7.1/levels, BUFF if i % 2 == 0 else ashlar("bca580"), cap=False)
    m.prism(ring, .1, 4.2, metal("9aa19f"), cap=False)
    if m.detail:
        wall = wing.face(s0+1.6, s1-1.6, 4.45)
        for k, z in enumerate((6.7, 8.4, 10.6)):
            wall.panel(wall.length*(.3+.17*((k+seed) % 3)), z, 2.1, .16, SLATE, .16)
    x, y = wing.p((s0+s1)/2, 3.4)
    m.light(x, y, 5.2, 6.5, "ffc987")


def bay(m, wing, s0, s1, seed):
    """Raked glass bays lean out between neighbouring drums."""
    low, high = wing.rect(s0, s1, 5.7, 9), wing.rect(s0, s1, 3.7, 9)
    def at(z):
        t = (z-4.6)/7.95
        return [(a+(c-a)*t, b+(d-b)*t) for (a, b), (c, d) in zip(low, high)]
    bands = ((4.6, 5.6, GREEN), (5.6, 8.1, DARK), (8.1, 9.2, GREEN), (9.2, 12.55, DARK))
    for z0, z1, tint in bands if m.detail else ((4.6, 9.2, GREEN), (9.2, 12.55, DARK)):
        m.prism(at(z0), z0, z1, tint, cap=False, roof=at(z1))
    m.prism(wing.rect(s0, s1, 7.2, 9), .1, 4.6, DARK, cap=False)
    if seed % 2 == 0:
        t = (10.8-4.6)/7.95
        wall = wing.face(s0+.4, s0+(s1-s0)*.48, 5.7-2*t)
        wall.panel(wall.length/2, 9.6, wall.length, 1.8, ROOM, .42)


def wing_body(m, wing, seed):
    L = wing.length
    # Lower wall sits behind the drums. The glazed offices float over columns.
    wing.block(5, L-1.5, 8.7, 20, .05, 12.55, WHITE, cap=False)
    wing.block(2.5, L-1.2, 2.5, 20, 12.55, EAVE-.45, GREEN, cap=False)
    wing.block(2.5, L-1.2, 2.5, 8.8, 12.32, 12.55, WHITE, cap=False, bottom=True)
    glazing(m, wing.face(2.5, L-1.2, 2.5), seed)
    a, b = wing.p(2.5, 2.5), wing.p(2.5, 12.2)
    glazing(m, m.wall(a, b) if wing.side > 0 else m.wall(b, a), seed+3)
    a, b = wing.p(L-1.2, 2.5), wing.p(L-1.2, 19.9)
    glazing(m, m.wall(b, a) if wing.side > 0 else m.wall(a, b), seed+5, inner=True)

    # The same buff stone turns the corner beside each stair tower.
    n = 6 if m.detail else 3
    ring = ccw([wing.p(5.2-2*sin(pi*i/n), 5.2+8*i/n) for i in range(n+1)])
    levels = 7 if m.detail else 1
    m.prism(ring, .1, 5.45, SLATE, cap=False)
    for i in range(levels):
        z = 5.45+i*7.1/levels
        m.prism(ring, z, z+7.1/levels, BUFF if i % 2 == 0 else ashlar("bca580"), cap=False)
    # Rear and court elevations carry quieter window strips.
    a, b = wing.p(L-1.5, 8.7), wing.p(L-1.5, 20)
    quiet(m, m.wall(b, a) if wing.side > 0 else m.wall(a, b), (1.4, 5.6, 9.6), seed+7)
    if wing.side < 0:
        inner = m.wall(wing.p(L-1.5, 20), wing.p(66.5, 20))
        quiet(m, inner, (1.4, 5.6, 9.6), seed+9)
        glazing(m, inner, seed+11, inner=True)
    count = round((L-8)/16)
    step = (L-8)/count
    for i in range(count):
        s = 5+i*step
        drum(m, wing, s, s+step*.62, i+seed)
        bay(m, wing, s+step*.65, s+step*.97, i+seed)
    for i in range(count*2+1):
        s = 3.7+i*(L-6.4)/(count*2)
        x, y = wing.p(s, 3.25)
        m.column(x, y, 0, .43, 12.35, WHITE, 12 if m.detail else 4, cap=False)
    # A broken line of grey rain canopies follows the pavement.
    sections = 12 if m.detail else 1
    for i in range(sections):
        s0, s1 = 3+i*(L-6)/sections, 3+(i+(.9 if m.detail else 1))*(L-6)/sections
        wing.block(s0, s1, .9, 5.3, 4.0, 4.18, STEEL, FASCIA, bottom=True)

    # Shallow stepped courses of brown clay tile. Same ridge in both meshes.
    split = 14.5
    wing.block(0, L, 0, split, EAVE-.45, EAVE, FASCIA, cap=False, bottom=True)
    courses = 5 if m.detail else 1
    for i in range(courses):
        u0, u1 = split*i/courses, split*(i+1)/courses
        z0 = EAVE+(RIDGE-EAVE)*i/courses+(.2 if i else 0)
        z1 = EAVE+(RIDGE-EAVE)*(i+1)/courses
        wing.slope(0, L, u0, z0, u1, z1, TILE)
        if i:
            wall = wing.face(0, L, u0)
            wall.panel(L/2, z0-.2, L, .2, metal("633a35"), 0)
    for s, flip in ((.35, False), (L-.35, True)):
        tri = [(*wing.p(s, .3), EAVE), (*wing.p(s, split), EAVE), (*wing.p(s, split), RIDGE-.05)]
        if (wing.side < 0) != flip:
            tri.reverse()
        m.tri(*tri, metal("a3a9aa"))
        if m.detail:
            e = -.06 if not flip else .06
            pane = [(*wing.p(s+e, 11.1), EAVE+.6), (*wing.p(s+e, 14.1), EAVE+.6),
                    (*wing.p(s+e, 14.1), RIDGE-.9), (*wing.p(s+e, 11.1), RIDGE-2.3)]
            if (wing.side < 0) != flip:
                pane.reverse()
            m.quad(*pane, GREEN)
    if m.detail:
        for s in (0, L):
            m.beam((*wing.p(s, 0), EAVE+.05), (*wing.p(s, split), RIDGE+.02), .17, metal("70423a"), 4)
    # Clerestory at the ridge, then the flat inner terrace.
    clear = [(*wing.p(0, split), DECK), (*wing.p(L, split), DECK),
             (*wing.p(L, split), RIDGE), (*wing.p(0, split), RIDGE)]
    if wing.side > 0:
        clear.reverse()
    m.quad(*clear, metal("8b999a"))
    wing.block(12.5, L-1.2, split-.3, 20, EAVE-.45, DECK, PALE, TERRACE)


def tower(m, ring, z0, top):
    """Granite and slate courses of uneven height wrap the stair towers."""
    heights = (1.05, .62, .92, .7, 1.12, .55, .84, .78)
    m.prism(ring, 0, z0, GRANITE, cap=False)
    z, i = z0, 0
    while z < top-.01:
        end = min(top, z+heights[i % 8]*(1 if m.detail else 2.3))
        if top-end < .35:
            end = top
        m.prism(ring, z, end, SLATE if i % 2 == 0 else GRANITE, cap=False)
        z, i = end, i+1
    m.cap(ring, top, TERRACE)


def towers(m):
    n = 6 if m.detail else 3
    # Flat outer edge and a generous quarter round beside the glass.
    for sign, outer, inner, y, back in ((1, -25.1, -17.8, -41.1, -29), (-1, 22.7, 15.0, -36.1, -24)):
        r = 3.1
        curve = [(inner-sign*r+sign*r*sin(pi*i/(2*n)), y+r-r*cos(pi*i/(2*n))) for i in range(n+1)]
        ring = ccw([(outer, y-.35)]+curve+[(inner, back), (outer, back)])
        tower(m, ring, 2.7, 23.55)
        # The narrow stair window between tower and wing.
        x = outer-sign*1.05
        m.box(x, y+3.4, 4.4, 2.1, 3.2, 15.8, GREEN, top=False)
        wall = m.wall((x-1.05, y+1.8), (x+1.05, y+1.8))
        for f in range(4):
            wall.panel(1.05, 5+f*3.8, 1.7, 2.5, ROOM if f in (0, 2) else DARK, .08)
            if m.detail:
                for q in range(1, 3):
                    wall.panel(1.05, 5+f*3.8+q*.83, 1.8, .07, FASCIA, .14)
        # A blank brass-coloured plate. Lettering is intentionally absent.
        mid = (outer+inner-sign*r)/2
        m.box(mid, y-.4, 3.55, 3.7, .18, .95, metal("957645"))
        m.light(mid, y-1.2, 3.4, 8, "ffe0b0")


def strip(m, x0, x1, n, z, h, tint, out=0.0):
    """One vertical band following the serpentine front."""
    xs = [x0+(x1-x0)*i/n for i in range(n+1)]
    for a, b in zip(xs, xs[1:]):
        m.quad((a, front(a)-out, z), (b, front(b)-out, z),
               (b, front(b)-out, z+h), (a, front(a)-out, z+h), tint)


def shelf(m, x0, x1, n, z, near, far, tint, lift=0.0, thick=.1):
    """A curved horizontal blade with a top, soffit and front lip."""
    xs = [x0+(x1-x0)*i/n for i in range(n+1)]
    for a, b in zip(xs, xs[1:]):
        p, q = (a, front(a)-near), (b, front(b)-near)
        r, s = (b, front(b)-far), (a, front(a)-far)
        m.quad((*s, z+lift+thick), (*r, z+lift+thick), (*q, z+thick), (*p, z+thick), tint)
        m.quad((*p, z), (*q, z), (*r, z+lift), (*s, z+lift), tint)
        m.quad((*s, z+lift), (*r, z+lift), (*r, z+lift+thick), (*s, z+lift+thick), tint)


def serpentine(m):
    n = 13 if m.detail else 7
    lo, hi = -18.2, 15.4
    step = (hi-lo)/13
    curve = [(lo+(hi-lo)*i/n, front(lo+(hi-lo)*i/n)) for i in range(n+1)]
    plan = curve+[(hi, -22), (lo, -22)]
    # Three hanging glass floors, topped by the flat terrace.
    m.cap(plan[::-1], 9.65, WHITE)
    m.cap(plan, DECK, TERRACE)
    m.quad((hi, -22, 1.2), (lo, -22, 1.2), (lo, -22, DECK), (hi, -22, DECK), PALE)
    for f, z in enumerate(FLOORS):
        strip(m, lo, hi, n, z-.15, 1.25, GREEN)
        if f:
            strip(m, lo, hi, n, z+1.1, 3.0, DARK)
        else:
            # An open terrace is cut into the left half of the third floor.
            cut = lo+step*6
            strip(m, lo, lo+step, 1, z+1.1, 3.0, DARK)
            strip(m, cut, hi, n-6 if m.detail else 4, z+1.1, 3.0, DARK)
            strip(m, lo+step, cut, 5 if m.detail else 3, z+1.1, 3.0, metal("65706d"), -2.6)
            m.quad((cut, front(cut), z+1.1), (cut, front(cut)+2.6, z+1.1),
                   (cut, front(cut)+2.6, z+4.1), (cut, front(cut), z+4.1), WHITE)
        for i in range(13):
            if (i*5+f*7+i*i) % 13 < 3 and not (f == 0 and 1 <= i < 6):
                a = lo+i*step
                strip(m, a+.2, a+step-.2, 1, z+1.35, 2.45, ROOM, .12)
        if m.detail:
            strip(m, lo, hi, n, z+1.1, .1, FASCIA, .1)
            for h, reach in ((3.15, .95), (3.65, .75)):
                shelf(m, lo+step*(1 if not f else 0), hi, n, z+h, .1, reach, STEEL, thick=.06)
    strip(m, lo, hi, n, DECK-.15, .55, GREEN)
    if m.detail:
        for i in range(14):
            x = lo+i*step
            for z, h in ((9.65, 1.25), (14, 8.6)) if 1 <= i < 6 else ((9.65, 12.95),):
                m.quad((x-.05, front(x)-.16, z), (x+.05, front(x)-.16, z),
                       (x+.05, front(x)-.16, z+h), (x-.05, front(x)-.16, z+h), STEEL)
    # The long glass brow over the terrace.
    shelf(m, lo+.3, lo+step*6.4, 7 if m.detail else 4, 13.85, .1, 2.8, glass("76958f"), .45)
    # Upper projecting box near the right-hand tower.
    x0, x1 = 3.1, 11.0
    y0, y1 = front(x0)-1.9, front(x1)-2.6
    ring = [(x0, y0), (x1, y1), (x1, front(x1)+.3), (x0, front(x0)+.3)]
    m.prism(ring, 13.7, 21.85, GREEN, FASCIA, bottom=True)
    wall = m.wall(ring[0], ring[1])
    for f in range(2):
        wall.panel(wall.length/2, 15.05+f*3.7, wall.length-.2, 2.25, PALE, .07)
        if m.detail:
            for z in (14.95, 17.35):
                wall.panel(wall.length/2, z+f*3.7, wall.length, .1, FASCIA, .12)
    if m.detail:
        for i in range(1, 3):
            wall.panel(wall.length*i/3, 13.7, .1, 8.1, STEEL, .14)


def entrance(m):
    lo, hi = -18.2, 15.4
    n = 13 if m.detail else 5
    # Raised forecourt with a broad stair at right and a ramp at left.
    xs = [lo+(hi-lo)*i/n for i in range(n+1)]
    edge = [(x, front(x)-1.2) for x in xs]
    m.prism(edge+[(hi, -22), (lo, -22)], .04, 1.2, GRANITE, TERRACE)
    steps = 6 if m.detail else 2
    for i in range(steps):
        reach = 1.2+(i+1)*2.35/steps
        z = 1.2*(1-(i+1)/(steps+1))
        ring = [(x, front(x)-reach) for x in (-3, 1, 5, 9, 14.8)]
        ring += [(x, front(x)-1.1) for x in (14.8, 9, 5, 1, -3)]
        m.prism(ring, .04, z, GRANITE, TERRACE)
    a, b = -17.6, -3.2
    ya, yb = front(a)-1.15, front(b)-1.15
    m.quad((a, ya-3.7, .08), (b, yb-3.7, 1.18), (b, yb, 1.18), (a, ya, .08), TERRACE)
    m.quad((a, ya-3.7, .02), (b, yb-3.7, .02), (b, yb-3.7, 1.18), (a, ya-3.7, .08), GRANITE)
    m.quad((b, yb-3.7, .02), (b, yb, .02), (b, yb, 1.18), (b, yb-3.7, 1.18), GRANITE)
    # Set-back lobby, two floors behind the white columns.
    strip(m, lo, hi, n, 1.2, 8.45, DARK, -5.8)
    for i in (1, 3, 4, 8):
        a = lo+i*2.585
        strip(m, a+.25, a+2.3, 1, 1.5, 3.1, ROOM, -5.65)
    for i in (2, 6, 7, 10):
        a = lo+i*2.585
        strip(m, a+.25, a+2.3, 1, 6.1, 2.7, ROOM, -5.65)
    strip(m, 7, 12.6, 2, 1.2, 3.7, WHITE, -4.2)
    shelf(m, lo, hi, n, 5.4, -5.7, -1.3, WHITE, thick=.35)
    strip(m, 2, hi, 5 if m.detail else 2, 5.75, 3.9, GREEN, -1.35)
    if m.detail:
        strip(m, 2, hi, 5, 6.7, 2.4, DARK, -1.28)
    shelf(m, -18.4, 15.6, n, 5.05, .5, 3.6, clear_glass("6d9f96"), .4, .09)
    for i in range(6):
        x = -17+i*6.15
        y = front(x)+.65
        m.column(x, y, 1.2, .5, 8.5, WHITE, 14 if m.detail else 6, cap=False)
        m.wire((x, y-.55, 9.4), (x+.8, front(x+.8)-3.4, 5.55), .055, FASCIA)
        if m.detail:
            m.beam((x, y-.4, 5.05), (x, front(x)-3.5, 5.4), .13, STEEL, 4)
    if m.detail:
        for x in (-3, 6, 14.8):
            m.rail([(x, front(x)-3.7, 1.0), (x, front(x)-1.2, 2.15)], .05, FASCIA, 4)
        rail = [(a, front(a)-4.75, .08+1.1*(a+17.6)/14.4+.95) for a in (-17.6, -14, -10.4, -6.8, -3.2)]
        m.rail(rail, .05, FASCIA, 4)
        for x, y, z in rail:
            m.beam((x, y, z-.95), (x, y, z), .045, FASCIA, 4)
    for x in (-12, 0, 10):
        m.light(x, front(x)+1.5, 5, 8, "ffe2b7")
    # The freestanding directory is kept as an unmarked panel.
    m.box(.5, -41.9, .04, 1.7, .32, 2.7, "293453")
    m.box(.5, -41.9, 2.74, 1.7, .32, 1.2, metal("a88a5a"))


def court(m):
    """Inner office ranges, bridges and louvred rooftop plant."""
    m.quad((-12, -22, .3), (10, -22, .3), (10, 17, .3), (-12, 17, .3), TERRACE)
    ranges = ((-20.5, -12, -22, 27), (10, 19.6, -22, 27), (-12, 10, 17, 27))
    for x0, x1, y0, y1 in ranges:
        m.box((x0+x1)/2, (y0+y1)/2, .1, x1-x0, y1-y0, DECK-.1, PALE, top=TERRACE, bottom=False)
    walls = [m.wall((-12, -22), (-12, 17)), m.wall((10, 17), (10, -22)),
             m.wall((-12, 17), (10, 17)), m.wall((19.6, 27), (-20.5, 27)),
             m.wall((10, -22), (-12, -22))]
    for j, wall in enumerate(walls):
        quiet(m, wall, (1.4, 5.8, 10.4, 14.6, 18.7), j)
    for y in (-10, 5):
        for z in (10.1, 14.3):
            m.box(-1, y, z, 22, 2.2, .3, WHITE)
            if m.detail:
                for e in (-1.05, 1.05):
                    m.box(-1, y+e, z+.3, 22, .06, 1.0, GREEN)
    # Close the narrow joints between splayed wings and the square court.
    for x0, x1 in ((-20.4, -17.9), (15.1, 18.2)):
        m.box((x0+x1)/2, -26.5, 1.2, x1-x0, 9.4, DECK-1.17, PALE, top=TERRACE, bottom=False)
    louvre = metal("a5adae")
    for x, y, w, d, top in ((-15.6, 2, 5.2, 39, 26.9), (14.2, 3, 5.2, 37, 26.9), (-1, -28.3, 17, 7, 26.0)):
        m.box(x, y, DECK, w, d, top-DECK, louvre, top=metal("b9bfbe"), bottom=False)
        if m.detail:
            for i in range(1, 6):
                m.box(x, y, DECK+(top-DECK)*i/6, w+.16, d+.16, .12, STEEL, bottom=False)
            for i in range(max(2, int(max(w, d)//7))):
                t = (i+.5)/max(2, int(max(w, d)//7))-.5
                px, py = (x+t*w, y) if w > d else (x, y+t*d)
                m.column(px, py, top, 1.0, .35, STEEL, 10, cap=DARK)
    if m.detail:
        path = [(x, front(x)+.7, 23.3) for x in (-17.5, -13, -8, -3, 2.5)]
        m.rail(path, .04, FASCIA, 4)
        for x, y, z in path:
            m.beam((x, y, DECK), (x, y, z), .04, FASCIA, 4)


def build(m):
    west = Wing(m, (-37.4, -44.3), (-40.5, 27.3), 1)
    east = Wing(m, (35.4, -38.3), (40.2, 52.3), -1)
    wing_body(m, west, 1)
    wing_body(m, east, 2)
    towers(m)
    serpentine(m)
    entrance(m)
    court(m)
