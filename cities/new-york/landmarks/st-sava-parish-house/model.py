"""Gothic school hall with canted ends, banded slate, bellcote and fleche."""
from math import cos, sin, pi, hypot
from art import ashlar, glass, warm, metal, shingle, washed

# Local -Y faces West 25th Street. The survey footprint is about 8.3 by 28.6 m.
PLACE = dict(name="St. Sava Parish House", at=[-73.9897165, 40.7435404],
             angle=-28.9, group="building", view=[0, -2, 8, 19.9, 26, 58],
             anchor=[0, -4, 25], detail=60, replace=[[0, 0, 5, 12]])

STONE = ashlar("a78583")
BUFF = ashlar("cdb692")
PALE = ashlar("bfae95")
SLATE = shingle("665765")
STRIPE = shingle("93858a")
LEAD = metal("a99f98")
IRON = metal("33323a")
DARK = glass("3d4d57")
ON = warm("8b7a55")

BELT, EAVE, RIDGE = 4.5, 14.0, 20.0
W, SOUTH, NORTH = 4.15, -14.07, 14.55
FRONT = 2.15                       # half width of the street gable
HIP = (0, -10.3, RIDGE)
BACK = (0, 10.4, RIDGE)
PITCH = (RIDGE-EAVE)/W

FOOT = [(-W, SOUTH), (W, SOUTH), (W, NORTH), (-1.4, NORTH), (-W, 11.87)]
HALL = [(-FRONT, SOUTH), (FRONT, SOUTH), (W, -11.5), (W, NORTH),
        (-1.4, NORTH), (-W, 11.87), (-W, -11.5)]


def inset(ring, d=.14):
    """Pull a convex counterclockwise ring inward."""
    out = []
    for i, (x, y) in enumerate(ring):
        px, py = ring[i-1]
        nx, ny = ring[(i+1) % len(ring)]
        a, b = hypot(x-px, y-py), hypot(nx-x, ny-y)
        ux, uy, vx, vy = (x-px)/a, (y-py)/a, (nx-x)/b, (ny-y)/b
        k = d/(1+ux*vx+uy*vy)
        out.append((x-(uy+vy)*k, y+(ux+vx)*k))
    return out


def slope(m, a, b, c, d, z=EAVE, top=RIDGE, cuts=4):
    """Slate face from eave a-b to upper edge d-c, with pale courses."""
    def at(p, q, t):
        return p[0]+(q[0]-p[0])*t, p[1]+(q[1]-p[1])*t, z+(top-z)*t
    if not m.detail:
        levels = [(0, 1, SLATE)]
    else:
        levels = []
        for i in range(cuts):
            levels += [(i/cuts, (i+.76)/cuts, SLATE), ((i+.76)/cuts, (i+1)/cuts, STRIPE)]
    for lo, hi, paint in levels:
        p, q, r, s = at(a, d, lo), at(b, c, lo), at(b, c, hi), at(a, d, hi)
        m.tri(p, q, r, paint)
        if hypot(r[0]-s[0], r[1]-s[1]) > .001:
            m.tri(p, r, s, paint)


def gothic(s, z, width, height, n):
    """Pointed opening, counterclockwise from the lower left."""
    r = width/2
    spring = z+height-width*.866
    pts = [(s-r, z), (s+r, z)]
    pts += [(s-r+width*cos(pi/3*i/n), spring+width*sin(pi/3*i/n)) for i in range(n+1)]
    pts += [(s+r-width*cos(pi/3*i/n), spring+width*sin(pi/3*i/n)) for i in range(n-1, -1, -1)]
    return pts


def lancet(w, s, z, width, height, pane=DARK, rim=.27, lights=2, rows=2):
    m, n = w.model, 5 if w.model.detail else 2
    inner = gothic(s, z, width, height, n)
    outer = gothic(s, z-rim, width+2*rim, height+rim*2.2, n)
    for i in range(len(inner)):
        j = (i+1) % len(inner)
        m.quad(w.pt(*outer[i], .1), w.pt(*outer[j], .1),
               w.pt(*inner[j], .1), w.pt(*inner[i], .1), BUFF)
    for i in range(1, len(inner)-1):
        m.tri(w.pt(*inner[0], .06), w.pt(*inner[i], .06), w.pt(*inner[i+1], .06), pane)
    if not m.detail:
        return
    w.box(s, z-rim-.1, width+rim*2.4, .3, .16, BUFF, .12)
    if lights < 2:
        return
    spring = z+height-width*.866
    w.panel(s, z, .1, spring-z+width*.25, PALE, .115)
    for i in range(1, rows+1):
        w.panel(s, z+(spring-z)*i/(rows+1), width, .11 if i < rows else .34, PALE, .12)
    # Two small pointed heads and an open circle make the tracery.
    for sign in (-1, 1):
        for a, b in (((0, 0), (.25, .34)), ((.25, .34), (.5, 0))):
            m.beam(w.pt(s+sign*a[0]*width, spring+a[1]*width, .13),
                   w.pt(s+sign*b[0]*width, spring+b[1]*width, .13), .045, PALE, 4)
    for i in range(8):
        p, q = pi*i/4, pi*(i+1)/4
        m.beam(w.pt(s+.17*width*cos(p), spring+(.5+.17*sin(p))*width, .13),
               w.pt(s+.17*width*cos(q), spring+(.5+.17*sin(q))*width, .13), .035, PALE, 4)


def oculus(w, s, z, r):
    n = 12 if w.model.detail else 6
    def at(i, k, out): return w.pt(s+k*cos(2*pi*i/n), z+k*sin(2*pi*i/n), out)
    for i in range(n):
        w.model.tri(w.pt(s, z, .06), at(i, r, .06), at(i+1, r, .06), DARK)
        w.model.quad(at(i, r, .1), at(i, r+.17, .1), at(i+1, r+.17, .1), at(i+1, r, .1), BUFF)


def bands(m, walls):
    for w in walls:
        for z in (8.25, 11.35):
            w.panel(w.length/2, z, w.length, .42, BUFF, .03)


def porch(m, sign):
    """Low slate hip tucked against the canted corner."""
    a, k, b = (sign*W, -11.5, BELT+.2), (sign*W, SOUTH, BELT+.2), (sign*FRONT, SOUTH, BELT+.2)
    top = (sign*3.05, -12.7, 6)
    for p, q in ((a, k), (k, b)):
        m.tri(*((p, q, top) if sign < 0 else (q, p, top)), SLATE)


def bellcote(m):
    y = SOUTH-.02
    for x in (-.78, .78):
        m.box(x, y-.12, 13.5, .3, .5, 1.1, BUFF)
    m.box(0, y, 14.55, 2, .86, 4.1, BUFF)
    m.box(0, y, 18.65, 2.3, 1.1, .3, PALE)
    for x in (-.7, .7):
        m.box(x, y, 18.95, .42, .7, 2.05, BUFF)
    # A pointed arch joins the posts below a steep stone gable.
    n = 4 if m.detail else 2
    hole = [(-.49+.98*cos(pi/3*i/n), 21+.98*sin(pi/3*i/n)) for i in range(n+1)]
    hole += [(-x, z) for x, z in hole[-2::-1]]
    top = [(.91-1.82*i/(2*n), 23.35-1.6*abs(1-i/n)) for i in range(2*n+1)]
    for i in range(2*n):
        (a, za), (b, zb) = hole[i], hole[i+1]
        (c, zc), (d, zd) = top[i], top[i+1]
        f, r = y-.35, y+.35
        m.quad((a, f, za), (c, f, zc), (d, f, zd), (b, f, zb), BUFF)
        m.quad((a, r, za), (b, r, zb), (d, r, zd), (c, r, zc), BUFF)
        m.quad((a, f, za), (b, f, zb), (b, r, zb), (a, r, za), PALE)
    for x in (-.91, .91):
        s = 1 if x > 0 else -1
        v = [(x, y-.35, 21), (x, y+.35, 21), (x, y+.35, 21.75), (x, y-.35, 21.75)]
        m.quad(*(v if s > 0 else v[::-1]), BUFF)
        for q in (y-.35, y+.35):
            face = [(x, q, 21), (s*.49, q, 21), (x, q, 21.75)]
            m.tri(*(face if (s < 0) == (q < y) else face[::-1]), BUFF)
        lo, hi = (s*1.1, 21.6), (0, 23.6)
        v = [(lo[0], y-.5, lo[1]), (lo[0], y+.5, lo[1]), (0, y+.5, hi[1]), (0, y-.5, hi[1])]
        m.quad(*(v if s > 0 else v[::-1]), PALE)
    if m.detail:
        w = m.wall((-1, y-.43), (1, y-.43))
        for i in range(10):
            p, q = pi*i/5, pi*(i+1)/5
            m.beam(w.pt(1+.48*cos(p), 17.2+.48*sin(p), .03),
                   w.pt(1+.48*cos(q), 17.2+.48*sin(q), .03), .06, PALE, 4)
        for z in (15.35, 16.25, 18.1):
            w.box(1, z, 2.1, .16, .15, PALE, .05)
        for x in (-.7, .7):
            m.box(x, y-.42, 18.95, .16, .16, 2, PALE)
        m.column(0, y, 23.5, .1, .5, PALE, 6, 0)
        m.wire((0, y+.4, 21.2), HIP, .035, IRON)


def fleche(m, y):
    m.box(0, y, 18.9, 1.5, 1.5, 1.75, LEAD)
    m.box(0, y, 20.65, 1.8, 1.8, .16, PALE)
    m.box(0, y, 20.81, 1.24, 1.24, 1.5, PALE)
    for w in m.walls([(-.62, y-.62), (.62, y-.62), (.62, y+.62), (-.62, y+.62)]):
        w.panel(.62, 21, .62, 1.12, IRON, .03)
        if m.detail:
            for i in range(4):
                w.panel(.62, 21.12+i*.27, .62, .07, LEAD, .05)
    m.box(0, y, 22.31, 1.75, 1.75, .22, LEAD)
    m.column(0, y, 22.53, .62, 3.9, PALE, 8, .05, phase=pi/8)


def transept(m):
    """Shallow west cross gable, raised window and corbelled oriel."""
    c, half, face, peak = -.9, 2.8, -4.38, 18.7
    m.box((face-3.9)/2, c, 0, -3.9-face, 2*half, EAVE, STONE, top=False)
    m.tri((face, c+half, EAVE), (face, c-half, EAVE), (face, c, peak), STONE)
    inner = -W+(peak-EAVE)/PITCH
    slope(m, (face, c-half), (-W, c-half), (inner, c), (face, c), top=peak, cuts=3)
    slope(m, (-W, c+half), (face, c+half), (face, c), (inner, c), top=peak, cuts=3)
    for s in (-1, 1):
        m.beam((face-.02, c+s*(half+.08), EAVE-.1), (face-.02, c, peak+.12), .19, BUFF, 4)
        m.box(face, c+s*half, EAVE-.75, .45, .5, .7, BUFF)
    m.column(face, c, peak, .17, .75, BUFF, 6, .03)
    w = m.wall((face, c+half), (face, c-half))
    bands(m, [w])
    lancet(w, half, 9.5, 1.8, 5.7, rows=3)
    lancet(w, half, 16, .34, 1.15, rim=.12, lights=1)
    # Oriel. Tapered corbel, glazed bay and an iron-railed top.
    def bay(d, r): return [(face, c+r), (face-d, c+r*.62), (face-d, c-r*.62), (face, c-r)]
    top = bay(1.15, 1.75)
    m.prism(bay(.12, .4), 4.55, 5.9, BUFF, cap=False, roof=top)
    m.prism(top, 5.9, 8.9, BUFF, cap=PALE)
    for i, q in enumerate(m.walls(top)[:3]):
        if i == 1:
            for s in (.58, 1.59):
                q.panel(s, 6.45, .74, 1.95, ON if s < 1 else DARK, .04)
        else:
            q.panel(q.length/2, 6.45, .8, 1.95, DARK, .04)
        if m.detail:
            q.box(q.length/2, 5.9, q.length, .14, .22, PALE, .05)
            q.box(q.length/2, 8.68, q.length, .2, .24, PALE, .06)
            q.panel(q.length/2, 7.75, q.length-.2, .09, PALE, .07)
            for z in (9.3, 9.8):
                m.wire(q.pt(0, z), q.pt(q.length, z), .03, IRON)
            for j in range(7):
                m.wire(q.pt(q.length*j/6, 8.9), q.pt(q.length*j/6, 9.8), .018, IRON)
    if m.detail:
        for s in (-1, 1):
            escape(m, c, s)


def escape(m, c, s):
    """One flight from the oriel to a landing, then one to the yard."""
    x = -5.05
    m.box(-4.78, c+s*6, 5.15, 1.56, 2.3, .09, IRON)
    for a, b, z0, z1 in ((1.5, 4.95, 8.95, 5.2), (5.9, 3.2, 5.2, .1)):
        for dx in (-.33, .33):
            m.beam((x+dx, c+s*a, z0), (x+dx, c+s*b, z1), .05, IRON, 4)
            m.wire((x+dx, c+s*a, z0+.9), (x+dx, c+s*b, z1+.9), .025, IRON)
        for i in range(1, 13):
            t = i/13
            m.box(x, c+s*(a+(b-a)*t), z0+(z1-z0)*t, .62, .2, .04, IRON)
    for h in (.5, .95):
        m.wire((x-.5, c+s*4.85, 5.2+h), (x-.5, c+s*7.15, 5.2+h), .025, IRON)
        m.wire((x-.5, c+s*7.15, 5.2+h), (x+.5, c+s*7.15, 5.2+h), .025, IRON)
    for i in range(9):
        y = c+s*(4.85+2.3*i/8)
        m.wire((x-.5, y, 5.2), (x-.5, y, 6.15), .016, IRON)


def dormer(m, y):
    x, half = -3.65, .62
    z = EAVE+(x+W)*PITCH
    peak = z+1.6
    back = -W+(peak-EAVE)/PITCH
    m.tri((x, y+half, z), (x, y-half, z), (x, y, peak), LEAD)
    m.tri((x-.03, y+half*.66, z+.18), (x-.03, y-half*.66, z+.18), (x-.03, y, peak-.4), IRON)
    m.tri((x, y-half, z), (back, y, peak), (x, y, peak), SLATE)
    m.tri((x, y+half, z), (x, y, peak), (back, y, peak), SLATE)


def build(m):
    m.prism(inset(FOOT), 0, BELT, STONE, cap=False)
    m.prism(FOOT, BELT, BELT+.2, BUFF, bottom=True)
    hall = inset(HALL)
    m.prism(hall, BELT+.2, EAVE-.45, STONE, cap=False)
    m.prism(HALL, EAVE-.45, EAVE, BUFF, cap=False, bottom=True)
    walls = m.walls(hall)
    south, southeast, _, north, northwest, west, southwest = walls
    bands(m, [south, southeast, north, northwest, west, southwest])

    # Main slate roof. The street gable cuts directly into the south hip.
    a, b = (-W, -11.5), (-W, 11.87)
    slope(m, b, a, HIP, BACK)
    slope(m, a, (-FRONT, SOUTH), HIP, HIP)
    slope(m, (FRONT, SOUTH), (W, -11.5), HIP, HIP)
    slope(m, (W, -11.5), (W, NORTH), BACK, HIP)
    slope(m, (W, NORTH), (-1.4, NORTH), BACK, BACK)
    slope(m, (-1.4, NORTH), b, BACK, BACK)
    gable = 17.4
    t = (gable-EAVE)/(RIDGE-EAVE)
    valley = (0, SOUTH+(HIP[1]-SOUTH)*t, gable)
    peak = (0, SOUTH, gable)
    for s in (-1, 1):
        foot = (s*FRONT, SOUTH, EAVE)
        m.tri(*((foot, peak, valley) if s < 0 else (foot, valley, peak)), SLATE)
        # The hip plane continues above the small gable's ridge.
        m.tri(*((foot, valley, HIP) if s < 0 else (foot, HIP, valley)), SLATE)
        m.beam((s*(FRONT+.1), SOUTH-.02, EAVE-.12), (0, SOUTH-.02, gable+.1), .17, BUFF, 4)
    m.tri((-FRONT, SOUTH, EAVE), (FRONT, SOUTH, EAVE), peak, STONE)
    m.beam(HIP, BACK, .11, LEAD, 4)
    for p, apex in ((a, HIP), ((-FRONT, SOUTH), HIP), ((FRONT, SOUTH), HIP), ((W, -11.5), HIP),
                    (b, BACK), ((-1.4, NORTH), BACK), ((W, NORTH), BACK)):
        if m.detail:
            m.beam((*p, EAVE), apex, .07, LEAD, 4)

    # Raised transverse coping, aligned with the west buttress and fleche.
    y = -8.6
    for s in (-1, 1):
        v = [(s*W, y-.4, EAVE+.09), (s*W, y+.4, EAVE+.09), (0, y+.4, RIDGE+.09), (0, y-.4, RIDGE+.09)]
        m.quad(*(v if s > 0 else v[::-1]), PALE)
    m.box(-W, y, 0, .5, .62, EAVE-.45, STONE)
    fleche(m, y)
    dormer(m, -6.2)

    # West face runs north to south. s is distance from the north corner.
    def at(q): return hall[5][1]-q
    lancet(west, at(-10.35), 6.2, 1.05, 6.5)
    for q in (-6.2, 4.4):
        for d in (-.68, .68):
            lancet(west, at(q+d), 6.1, .78, 3.7, ON if (q, d) == (-6.2, .68) else DARK, rim=.2, lights=1)
        for d in (-.92, 0, .92):
            oculus(west, at(q+d), 11.45, .28)
    lancet(west, at(8.7), 6.2, 1.05, 6.5)
    lancet(southwest, southwest.length/2, 6.55, 1.45, 6.35)
    lancet(southeast, southeast.length/2, 6.55, 1.45, 6.35)
    lancet(south, south.length/2, 6.2, 1.3, 7, rows=3)
    lancet(northwest, northwest.length/2, 6.4, 1.1, 5.8)
    lancet(north, north.length/2, 6.4, 1.1, 5.8)

    transept(m)
    bellcote(m)
    for s in (-1, 1):
        porch(m, s)

    ground = m.walls(inset(FOOT))
    street, side = ground[0], ground[4]
    c = street.length/2
    lancet(street, c, .35, 1.25, 3.35, rim=.24, lights=1)
    m.box(0, SOUTH-.25, 0, 1.9, .8, .22, BUFF)
    for d in (-3, 3):
        lancet(street, c+d, 1, .55, 1.95, rim=.17, lights=1)
        tile(street, c+d)
    def low(q): return ground[4].a[1]-q
    lancet(side, low(-12.75), 1, .55, 1.95, rim=.17, lights=1)
    tile(side, low(-12.75))
    for q in (-10.35, -6.9, -5.5, 3.7, 5.1, 8.7):
        lancet(side, low(q), 1, .8, 2.65, ON if q in (-5.5, 8.7) else DARK, rim=.2, lights=1)
    for q in (-2.4, -.9, .6):
        w = m.wall((-4.38, 1.9), (-4.38, -3.7))
        lancet(w, 1.9-q, 1, .7, 2.4, rim=.18, lights=1)


def tile(w, s):
    """Glazed lozenge panel over each porch light."""
    w.panel(s, 3.62, 1.1, .62, washed("ded5c8"), .05)
    if w.model.detail:
        for i in range(3):
            x = s+(i-1)*.34
            w.model.quad(w.pt(x-.15, 3.93, .08), w.pt(x, 3.7, .08),
                         w.pt(x+.15, 3.93, .08), w.pt(x, 4.16, .08), "9b5450")
