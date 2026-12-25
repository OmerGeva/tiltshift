"""A pale limestone hotel. Four stepped arms carry lanterns below a louvred crown."""
from math import cos, pi, sin
from art import ashlar, circle, glass, lit, metal, scale, warm

PLACE = dict(name="Four Seasons Hotel New York", at=[-73.97127102, 40.76229157], angle=-29.174,
             group="tower", order=173, detail=84, view=[-5, -1, 112.9, 17.13, 52.0, -101],
             anchor=[-5, -1, 209.1], replace=[[-2.46, 1.65, 9, 9]])

STONE, PALE, SHADE = ashlar("dfd1b6"), ashlar("eadcc2"), ashlar("a79a84")
ROOF, BRONZE = "bdb5a5", metal("46474a")
PANE, LIT, FRAME = glass("4c606b"), warm("7b7566"), "6d675d"
LAMP = lit("e6e4cb")
FLOOR, FIRST = 3.46, 24.9        # room storeys, estimated from the published count
SOUTH, NORTH, MID = -28.7, 28.8, -5.5

# Surveyed roof planes, west, east, south, north, height. Small steps are squared up.
MASS = [
    # 58th Street podium with its tall roof screen, then the terraces beside the shaft
    (-.4,22.5,1.9,28.8,19.7), (-.4,21.9,2.5,28.2,13.6), (-22.5,-10.6,3.6,28.8,18),
    (-10.6,-.4,20.6,28.8,12.8), (-20.5,-15.7,3.6,24,22.4), (-22.5,-15.7,-21.6,9.2,22.4),
    (4.4,12.5,-12.3,1.9,22.9), (4.4,8.7,1.9,24,22.9),
    # 57th Street wall and the shoulders behind it
    (-22.5,-15.7,-28.7,-25.9,26), (-22.5,-15.7,-25.9,-21.6,33.9),
    (4.4,12.5,-28.7,-25.9,26.3), (4.4,12.5,-25.9,-21.6,32.6), (4.4,12.5,-21.6,-12.3,46.5),
    (-15.7,-10.6,-28.7,-25.9,34.7), (-.4,4.4,-28.7,-25.9,34.7), (-10.6,-.4,-28.7,-25.9,21.6),
    # South arm. Each pair of wings stops below the centre bay
    (-15.7,4.4,-25.9,-24,43.2), (-10.6,-.4,-24,-21.6,43.2),
    (-15.7,-10.6,-24,-15.8,60), (-.4,4.4,-24,-15.8,60), (-10.6,-.4,-21.6,-17.8,69.4),
    (-15.7,-10.6,-15.8,-9.9,107), (-.4,4.4,-15.8,-9.9,107), (-10.6,-.4,-17.8,-15.8,113.2),
    (-10.6,-.4,-15.8,-12.3,177.8),
    # North arm
    (-15.7,-10.6,15.3,24,29.3), (-.4,4.4,15.3,24,29.3), (-10.6,-.4,15.3,20.6,113.8),
    (-15.7,-10.6,9.2,15.3,106.5), (-.4,4.4,9.2,15.3,106.5), (-10.6,-.4,11.7,15.3,177.8),
    # Shaft
    (-15.7,4.4,-9.9,9.2,174.2), (-10.6,-.4,-12.3,11.7,187.6), (-18,6.9,-4.4,3.6,187.6),
]
# Clipped plant roof and the open octagonal cap, both from the survey.
HIP = [(-.9,-8.8),(4.3,-4.1),(4.3,3.2),(-.9,8.4),(-10.3,8.4),(-15.4,3.2),(-15.4,-4.1),(-10.3,-8.8)]
CAP = [(-4.2,-4.4),(-.5,-.8),(-.5,.3),(-4.4,4),(-7,4),(-10.8,.3),(-10.8,-.8),(-7,-4.4)]


def room(m, w, s, z, width, paint):
    """A three-part window above a projecting stone ledge."""
    w.panel(s, z, width, 1.95, paint, .06)
    if not m.detail:
        return
    for sign in (-1, 1):
        w.panel(s+sign*width*.29, z, .17, 1.95, FRAME, .1)
    a, b = s-width/2-.2, s+width/2+.2
    m.quad(w.pt(a,z-.32,.36), w.pt(b,z-.32,.36), w.pt(b,z,.36), w.pt(a,z,.36), PALE)
    m.quad(w.pt(a,z,.36), w.pt(b,z,.36), w.pt(b,z,.03), w.pt(a,z,.03), PALE)


def dress(m, w, low, high, side, tag):
    """Rooms align across every setback. Returns and party walls stay blank."""
    w.panel(w.length/2, high-.55, w.length, .55, PALE, .1)
    if w.length < 4 or high < 29 or (side and high < 47):
        return
    n = max(1, round(w.length/5.1)) if not side else max(1, round(w.length/8))
    width = 2.75 if not side else 3.5 if w.length > 7.5 else 1.75
    for k in range(47):
        z = FIRST+k*FLOOR
        if z < max(low+.7, 27 if low < 0 else 0) or z+2.6 > high:
            continue
        for j in range(n):
            lamp = (k*k*7+k*13+j*29+tag*17+k*j*5) % 23 < 4
            room(m, w, w.length*(j+.5)/n, z, width, LIT if lamp else PANE)


def massing(m):
    """Resolve the steps to one shell, so no wall or roof is drawn twice."""
    xs = sorted({v for r in MASS for v in r[:2]})
    ys = sorted({v for r in MASS for v in r[2:4]})
    def height(i, j):
        if not (0 <= i < len(xs)-1 and 0 <= j < len(ys)-1):
            return -3.4
        x, y, top = (xs[i]+xs[i+1])/2, (ys[j]+ys[j+1])/2, -3.4
        for a,b,c,d,h in MASS:
            if a < x < b and c < y < d:
                # The podium roof is the one plane set below its surrounding screen.
                top = h if h == 13.6 else max(top, h)
        return top
    for side, lines, along in ((1,xs,ys), (0,ys,xs)):
        for i, at in enumerate(lines):
            run = None
            for j in range(len(along)):
                pair = (height(i-1,j), height(i,j)) if side else (height(j,i-1), height(j,i))
                if j == len(along)-1 or pair[0] == pair[1]:
                    pair = None
                if run and pair != run[1]:
                    a, b = along[run[0]], along[j]
                    before, after = run[1]
                    if (before > after) != bool(side):
                        a, b = b, a
                    p, q = ((at,a),(at,b)) if side else ((a,at),(b,at))
                    w, low, high = m.wall(p,q), min(run[1]), max(run[1])
                    w.panel(w.length/2, low, w.length, high-low, STONE, 0)
                    dress(m, w, low, high, side, i+3*j)
                    run = None
                if pair and not run:
                    run = (j, pair)
    for j in range(len(ys)-1):
        start = 0
        for i in range(1, len(xs)):
            if height(i,j) != height(start,j):
                if height(start,j) > 0:
                    m.cap([(xs[start],ys[j]),(xs[i],ys[j]),(xs[i],ys[j+1]),(xs[start],ys[j+1])],
                          height(start,j), ROOF)
                start = i


def lantern(m, x, y, z, foot):
    """Corner pier, dark open frame and a faceted glass hood."""
    m.box(x, y, foot, 1.25, 1.25, z+.9-foot, PALE, bottom=False)
    z += .9
    if m.detail:
        for a in (-.42,.42):
            for b in (-.42,.42):
                m.box(x+a, y+b, z, .17, .17, 1.7, BRONZE, top=False, bottom=False)
        m.box(x, y, z+1.6, 1.6, 1.6, .16, BRONZE)
    else:
        m.box(x, y, z, .7, .7, 1.76, BRONZE, top=False, bottom=False)
    m.column(x, y, z+1.76, 1.05, .85, LAMP, 4, .5, phase=pi/4)
    m.column(x, y, z+2.61, .5, .75, LAMP, 4, .06, phase=pi/4)


def lanterns(m):
    west, east, inner, outer = -15.2, 3.9, -10.1, -.9
    for x in (west, inner-.6, outer+.6, east):
        lantern(m, x, SOUTH+.5, 34.7, 26 if x in (west,east) else 21.6)
    for z, foot, south, north in ((60,43.2,-23.5,None), (107,60,-15.3,14.8), (174.2,107,-9.4,8.7)):
        for x in (west, east):
            for y in (south, north):
                if y is not None:
                    lantern(m, x, y, z, foot)
    for z, foot, south, north in ((69.4,43.2,-21.1,None), (113.4,69.4,-17.3,20.1),
                                  (177.8,113.4,-15.3,14.8)):
        for x in (inner, outer):
            for y in (south, north):
                if y is not None:
                    lantern(m, x, y, z, foot)


def crown(m):
    m.prism(HIP, 187.6, 190.4, STONE, cap=False)
    x, y = MID-.1, -.2
    top = scale(CAP, 1.13, x*(1-1.13), y*(1-1.13))
    m.prism(HIP, 190.4, 202.7, PALE, ROOF, roof=top)
    # Louvres fill the four broad slopes. The clipped corners are plain stone.
    for i in (1, 3, 5, 7):
        a, b, c, d = HIP[i], HIP[(i+1)%8], top[(i+1)%8], top[i]
        w = m.wall(a, b)
        def at(s, t):
            u = [a[k]+(b[k]-a[k])*s for k in (0,1)]
            v = [d[k]+(c[k]-d[k])*s for k in (0,1)]
            return (u[0]+(v[0]-u[0])*t+.1*w.sn, u[1]+(v[1]-u[1])*t-.1*w.cs, 190.4+12.3*t+.06)
        for j in range(4):
            t = .1+j*.17
            m.quad(at(.1,t), at(.9,t), at(.9,t+.09), at(.1,t+.09), BRONZE)
    # Open cap with a sunken well.
    inside = scale(CAP, .7, x*.3, y*.3)
    m.sides(CAP, 202.7, CAP, 209.1, STONE)
    for i in range(8):
        j = (i+1) % 8
        m.quad((*CAP[i],209.1), (*CAP[j],209.1), (*inside[j],209.1), (*inside[i],209.1), PALE)
        m.quad((*inside[j],206), (*inside[i],206), (*inside[i],209.1), (*inside[j],209.1), SHADE)
    m.cap(inside, 206, "55565a")
    for w in m.walls(CAP):
        if w.length > 2:
            w.panel(w.length/2, 204, w.length*.42, 3.5, PANE, .07)
    # Sloping skylights on the north and south terraces.
    for y, s in ((-8.8,-1), (8.4,1)):
        a, b = (MID-2.4*-s, y+s*2.9, 187.7), (MID+2.4*-s, y+s*2.9, 187.7)
        p = (MID, y+s*.05, 190)
        l, r = (a[0], y+s*.05, 187.7), (b[0], y+s*.05, 187.7)
        q = (MID, y+s*1.5, 189.6)
        for tri in ((a,b,q), (b,r,q), (r,p,q), (p,l,q), (l,a,q)):
            m.tri(*tri, glass("71888a"))


def entrance(m):
    """The 57th Street wall: portal, false oculus, fan canopy and four flags."""
    w = m.wall((-22.5,SOUTH), (12.5,SOUTH))
    mid = 17
    n = 28 if m.detail else 14
    # Blind circle, breaking the sill of the recessed centre bay.
    z, r, R = 20.2, 2.55, 3.25
    def ring(radius, a, out):
        return w.pt(mid+radius*cos(a), z+radius*sin(a), out)
    for i in range(n):
        a, b = 2*pi*i/n, 2*pi*(i+1)/n
        m.tri(w.pt(mid,z,.16), ring(r,a,.16), ring(r,b,.16), SHADE)
        m.quad(ring(r,a,.45), ring(R,a,.45), ring(R,b,.45), ring(r,b,.45), PALE)
        m.quad(ring(R,a,.45), ring(R,a,-.6), ring(R,b,-.6), ring(R,b,.45), PALE)
        m.quad(ring(r,b,.45), ring(r,b,.16), ring(r,a,.16), ring(r,a,.45), SHADE)
        if sin((a+b)/2) > 0:
            m.tri(w.pt(mid,z,-.6), ring(R,b,-.6), ring(R,a,-.6), STONE)
    for s in (mid-4.2, mid+4.2):
        w.box(s, 21.3, 2.1, .55, .5, PALE, .2)
    # Tall dark portal with a glazed lobby below the canopy.
    w.panel(mid, 0, 7.6, 10.6, glass("29343a"), .06)
    w.panel(mid, .1, 5.6, 3.5, warm("9c7d50"), .1)
    for s in (-1, 1):
        w.box(mid+s*4.25, 0, .9, .4, 10.6, PALE, .18)
        for k, q in enumerate((8.1, 13.2)):
            w.panel(mid+s*q, 4.6, 2.2, 4.6, glass("35434a"), .06)
            w.panel(mid+s*q, .5, 4.3 if not k else 2.4, 2.5, LIT if (s<0) != bool(k) else PANE, .06)
    if m.detail:
        for k in range(1, 6):
            w.panel(mid-3.8+7.6*k/6, 3.6, .1, 7, BRONZE, .12)
        for k in range(4):
            w.panel(mid, 4.6+1.5*k, 7.6, .1, BRONZE, .12)
    fan = 15 if m.detail else 7
    x, y = w.xy(mid)
    def rim(k, radius, z):
        a = pi+pi*k/fan
        return (x+radius*cos(a), y-.1+radius*sin(a), z)
    for k in range(fan):
        m.quad(rim(k,2.9,3.9), rim(k+1,2.9,3.9), rim(k+1,2.9,4.4), rim(k,2.9,4.4), LAMP)
        m.quad(rim(k,2.9,4.4), rim(k+1,2.9,4.4), rim(k+1,4.2,4.9), rim(k,4.2,4.9), "b9c6c2")
        m.quad(rim(k+1,2.9,4.38), rim(k,2.9,4.38), rim(k,4.2,4.88), rim(k+1,4.2,4.88), "8d9997")
        m.tri((x,y,4.42), rim(k,2.9,4.42), rim(k+1,2.9,4.42), BRONZE)
        m.tri((x,y,3.9), rim(k+1,2.9,3.9), rim(k,2.9,3.9), BRONZE)
        if m.detail:
            m.beam(rim(k,2.9,4.46), rim(k,4.3,5), .06, BRONZE, 3)
    m.light(x, y-2, 3.6, 7, "ffc67c")
    # Plain cloths stand in for the flags.
    for s, cloth in ((3,"a8474a"), (6,"d9d0c4"), (28,"33466f"), (31,"5a719c")):
        lean = -1 if s < mid else 1
        a, b = w.pt(s, 11.8, 0), w.pt(s+lean*2.2, 17.4, 3)
        m.beam(a, b, .11, BRONZE, 4 if m.detail else 3)
        c, d = w.pt(s+lean*1, 14.4, 1.4), w.pt(s+lean*2.1, 17.1, 2.85)
        e, f = (c[0],c[1],c[2]-2.4), (d[0],d[1],d[2]-3)
        m.quad(c, e, f, d, cloth)
        m.quad(d, f, e, c, cloth)


def fiftyeighth(m):
    """A quieter back frontage. Openings here are estimates."""
    w = m.wall((22.5,NORTH), (-22.5,NORTH))
    for j in range(8):
        s = 45*(j+.5)/8
        door = j == 4
        w.panel(s, .3, 3.2, 4.2, warm("9c7d50") if door else PANE, .06)
        w.panel(s, 6.6, 2.4, 3, PANE, .06)
        if door:
            w.box(s, 4.8, 5.4, 2.4, .35, BRONZE, 1.2)


def build(m):
    massing(m)
    lanterns(m)
    crown(m)
    entrance(m)
    fiftyeighth(m)
