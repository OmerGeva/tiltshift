"""Thompson Memorial Chapel, Williams College · Williamstown, Massachusetts.

Plan axes follow the building: +X is liturgical right, +Y runs up the nave.
Heights are written as metres over a 214.2 m survey datum, then moved onto the
map's ground at the anchor point in one step at the end of build().
"""
from math import atan2, sqrt
from art import ashlar, brick, glass, metal, rectangle, shingle, window

PLACE = dict(name='Thompson Memorial Chapel',
             at=[-73.20237645397832, 42.7124328776838], angle=-15.75,
             group="attraction", view=[-7, 9, 17, 18.75, 58, 38],
             anchor=[0, 0, 48], detail=60, replace=[])

GROUND = .42            # map terrain at the anchor, above the survey datum
FOOT = -4.2             # walls run below the falling north ground
RUBBLE = brick("8f836e")
TRIM = ashlar("cdc1a6")
PALE = ashlar("d6cab0")
WEATHER = "a59b87"
SLATE = shingle("56636a")
COPPER = metal("86b09c")
LEAD = "d8d8d2"
DARK = glass("28323d")
LOUVRE = "2b3430"
DOOR = "4d251f"
GLOW = window("574a3a")

RIDGE = -10.7           # nave centreline
TOWER = 4.35            # half width of the tower shaft
WEST, EAST = -24.5, 2.9 # transept gables
SOUTH, NORTH = 20.9, 34.3
CROSS = 27.6            # transept ridge


# --- drawing on a wall -------------------------------------------------------

def slab(w, s, z, width, h, tint, out, back=0.):
    """Projecting block without its hidden underside or back."""
    m = w.model
    a, b = s-width/2, s+width/2
    p = w.pt
    m.quad(p(a, z, out), p(b, z, out), p(b, z+h, out), p(a, z+h, out), tint)
    m.quad(p(a, z+h, out), p(b, z+h, out), p(b, z+h, back), p(a, z+h, back), tint)
    m.quad(p(a, z, back), p(a, z, out), p(a, z+h, out), p(a, z+h, back), tint)
    m.quad(p(b, z, out), p(b, z, back), p(b, z+h, back), p(b, z+h, out), tint)


def rise_of(width, h):
    return min(.86*width, .62*h)


def head(width, h, n):
    """Two-centred arch as (offset, height), from right spring to left spring."""
    r, rise = width/2, rise_of(width, h)
    big = (r*r+rise*rise)/(2*r)
    right = []
    for i in range(n+1):
        y = rise*i/n
        right.append((sqrt(max(0, big*big-y*y))-(big-r), h-rise+y))
    return right+[(-x, y) for x, y in right[-2::-1]]


def clearance(width, h, x):
    """Height of the arch over a point x from its axis."""
    r, rise = width/2, rise_of(width, h)
    big = (r*r+rise*rise)/(2*r)
    x = min(abs(x), r)
    return h-rise+sqrt(max(0, big*big-(x+big-r)**2))


def pointed(w, s, z, width, h, tint, out, n=4):
    pts = [(-width/2, 0), (width/2, 0)]+head(width, h, n)
    for a, b in zip(pts[1:], pts[2:]):
        w.model.tri(w.pt(s+pts[0][0], z, out), w.pt(s+a[0], z+a[1], out),
                    w.pt(s+b[0], z+b[1], out), tint)


def surround(w, s, z, width, h, band, out, tint, n=5, inner=.03):
    """Raised moulding round a pointed opening, with a reveal inside it."""
    m = w.model
    a = [(width/2, 0)]+head(width, h, n)+[(-width/2, 0)]
    b = [(width/2+band, 0)]+head(width+2*band, h+band*1.25, n)+[(-width/2-band, 0)]
    for i in range(len(a)-1):
        p, q, u, v = a[i], a[i+1], b[i], b[i+1]
        P = lambda k, o: w.pt(s+k[0], z+k[1], o)
        m.quad(P(p, out), P(u, out), P(v, out), P(q, out), tint)
        m.quad(P(p, inner), P(p, out), P(q, out), P(q, inner), tint)
        m.quad(P(u, out), P(u, 0), P(v, 0), P(v, out), tint)


def traceried(w, s, z, width, h, lights, lit=(), transom=None, band=.3):
    """Pale stone tracery with dark pointed lights. Selected lights glow."""
    m = w.model
    pitch = width/lights
    lw = pitch*.74
    if m.detail:
        surround(w, s, z, width, h, band, .2, TRIM, 6 if width > 3 else 4)
        slab(w, s, z-.3, width+2*band, .3, TRIM, .28)
        pointed(w, s, z, width, h, PALE, .03, 6)
    else:
        pointed(w, s, z-.2, width+2*band, h+.2+band, TRIM, .06, 3)
        pointed(w, s, z, width*.9, h*.95, DARK, .13, 3)
    for i in range(lights):
        x = (i+.5)*pitch-width/2
        top = clearance(width, h, abs(x)+lw/2)-.12
        if width > 3:
            top *= .8
        tiers = [(.1, top)]
        if transom:
            tiers = [(.1, transom-.12), (transom+.12, top)]
        for k, (a, b) in enumerate(tiers):
            on = (i, k) in lit
            if m.detail:
                pointed(w, s+x, z+a, lw, b-a, GLOW if on else DARK, .07, 3)
            elif on:
                w.panel(s+x, z+a, lw, (b-a)*.88, GLOW, .19)
        if m.detail and width > 3 and i:
            # paired eyelets in the tracery head
            x = i*pitch-width/2
            low = clearance(width, h, abs(x)+pitch/2)*.8+.02
            high = clearance(width, h, abs(x)+lw*.28)-.2
            if high-low > .5:
                pointed(w, s+x, z+low, lw*.62, high-low, DARK, .07, 3)


def lancet(w, s, z, width, h, tint=DARK):
    """Small opening in a dressed block surround."""
    if w.model.detail:
        surround(w, s, z, width, h, .3, .14, TRIM, 3)
        slab(w, s, z-.26, width+.75, .26, TRIM, .2)
    else:
        pointed(w, s, z-.2, width+.6, h+.5, TRIM, .06, 2)
    pointed(w, s, z, width, h, tint, .05 if w.model.detail else .13, 3)


def buttress(w, s, width, stages, top=0., quoin=True, slope=.75):
    """Stages of (bottom, top, projection), each finished by a weathering."""
    m = w.model
    a, b = s-width/2, s+width/2
    p = w.pt
    for i, (z, zt, d) in enumerate(stages):
        nxt = stages[i+1][2] if i+1 < len(stages) else top
        e = zt+slope
        m.quad(p(a, z, d), p(b, z, d), p(b, zt, d), p(a, zt, d), RUBBLE)
        m.quad(p(a, z, 0), p(a, z, d), p(a, zt, d), p(a, zt, 0), RUBBLE)
        m.quad(p(b, z, d), p(b, z, 0), p(b, zt, 0), p(b, zt, d), RUBBLE)
        m.quad(p(a, zt, d), p(b, zt, d), p(b, e, nxt), p(a, e, nxt), WEATHER)
        m.quad(p(a, zt, 0), p(a, zt, d), p(a, e, nxt), p(a, e, 0), TRIM)
        m.quad(p(b, zt, d), p(b, zt, 0), p(b, e, 0), p(b, e, nxt), TRIM)
        if not quoin:
            continue
        low = max(z, 1.2)
        if m.detail:
            n = max(1, round((zt-low)/1.0))
            step = (zt-low)/n
            q = width*.27
            for k in range(n):
                h, t = low+(k+.25)*step, step*.5
                for c, sg in ((a, 1), (b, -1)):
                    m.quad(*(p(x, y, d+.035) for x, y in
                             ((min(c, c+sg*q), h), (max(c, c+sg*q), h),
                              (max(c, c+sg*q), h+t), (min(c, c+sg*q), h+t))), TRIM)
                    o = c-sg*.035
                    near, far = d+.035, max(.05, d-.45)
                    r = (far, near) if sg > 0 else (near, far)
                    m.quad(p(o, h, r[0]), p(o, h, r[1]), p(o, h+t, r[1]), p(o, h+t, r[0]), TRIM)
        else:
            for c in (a+width*.1, b-width*.1):
                w.panel(c, low, width*.2, zt-low, TRIM, d+.05)


def battlement(w, z, sill, top, n, thick=.45, a=0, b=None, middle=None):
    """Pierced parapet simplified to a wall with merlons and pale copings."""
    m = w.model
    b = w.length if b is None else b
    mid, length = (a+b)/2, b-a
    slab(w, mid, z, length, sill-z, TRIM, .1, -thick)
    m.quad(w.pt(b, z, -thick), w.pt(a, z, -thick), w.pt(a, sill, -thick), w.pt(b, sill, -thick), TRIM)
    pitch = length/n
    for i in range(n):
        h = middle if middle and i == n//2 else top
        x, y = w.xy(a+(i+.5)*pitch, .1-(thick+.1)/2)
        m.box(x, y, sill, pitch*.58, thick+.1, h-sill, TRIM, w.angle, bottom=False)


def gable(w, profile, base, depth=.7, lift=.55):
    """A wall rising past its roof, finished by a sloping stone coping."""
    m = w.model
    crest = [(s, z+lift) for s, z in profile]
    ring = [(crest[0][0], base), (crest[-1][0], base)]+crest[::-1]
    c = (w.length/2 if len(crest) % 2 == 0 else crest[len(crest)//2][0], base)
    for a, b in zip(ring[1:], ring[2:]+ring[:1]):
        if a[1] == b[1] == base:
            continue
        m.tri(w.pt(*c, 0), w.pt(*a, 0), w.pt(*b, 0), RUBBLE)
    for a, b in zip(crest, crest[1:]):
        P = lambda k, o, d=0: w.pt(k[0], k[1]+d, o)
        m.quad(P(a, .14, .16), P(b, .14, .16), P(b, -depth, .16), P(a, -depth, .16), TRIM)
        m.quad(P(a, .14, -.22), P(b, .14, -.22), P(b, .14, .16), P(a, .14, .16), TRIM)
        m.quad(P(b, -depth, -1.1), P(a, -depth, -1.1), P(a, -depth, .16), P(b, -depth, .16), TRIM)


# --- parts -------------------------------------------------------------------

def ridge(m, a, b, z):
    """Copper capping with standing battens."""
    dx, dy = b[0]-a[0], b[1]-a[1]
    n = sqrt(dx*dx+dy*dy)
    ang = atan2(dy, dx)
    m.box((a[0]+b[0])/2, (a[1]+b[1])/2, z-.12, n, .5, .3, COPPER, ang, bottom=False)
    if m.detail:
        for i in range(int(n/1.6)):
            t = (i+.5)/int(n/1.6)
            m.box(a[0]+dx*t, a[1]+dy*t, z-.1, .14, .72, .4, COPPER, ang, bottom=False)


def roof(m, sections, a, b, along):
    """Slate over a symmetric or kicked profile, extruded along one axis."""
    def p(c, t, z):
        return (c, t, z) if along == 'y' else (t, c, z)
    for (c, z), (d, y) in zip(sections, sections[1:]):
        q = (p(c, a, z), p(d, a, y), p(d, b, y), p(c, b, z))
        m.quad(*(q if along == 'y' else q[::-1]), SLATE)


def tower(m):
    t = TOWER
    ring = rectangle(0, 0, 2*t, 2*t)
    m.prism(ring, FOOT, 37.7, RUBBLE, cap=LEAD)
    walls = m.walls(ring)
    c = t
    inside = 3.0
    for k, w in enumerate(walls):       # south, east, north, west
        hidden = k in (2, 3)            # lower stages meet the nave or narthex
        for s in (.7, 2*t-.7):
            buttress(w, s, 1.36, [(FOOT, 4.2, 1.72), (4.2, 11.7, 1.5), (11.7, 21, 1.25),
                                  (21, 27.4, .92), (27.4, 32.6, .62)], top=.16)
            slab(w, s, 32.6, 1.36, 4.6, TRIM, .16)
            if m.detail:                 # blind gablet on the upper pier
                pointed(w, s, 33.7, .7, 2.6, WEATHER, .2, 2)
                pointed(w, s, 33.85, .46, 2.2, PALE, .24, 2)
        # upper stage: pale panelling, two tall openings, copper bands, louvres
        for z, h, d in ((36.95, .4, .36), (22.9, .3, .3)):
            slab(w, c, z, 2*t+.3 if z > 30 else 2*inside-.1, h, TRIM, d)
        a, b = c-inside+.05, c+inside-.05
        m.quad(w.pt(a, 23.2, .3), w.pt(b, 23.2, .3), w.pt(b, 24.2, .05), w.pt(a, 24.2, .05), PALE)
        for s in (c-1.38, c+1.38):
            if m.detail:
                surround(w, s, 24.1, 2.1, 11.9, .27, .24, TRIM, 6)
            else:
                pointed(w, s, 24.1, 2.64, 12.2, TRIM, .06, 3)
            pointed(w, s, 24.1, 2.1, 11.9, PALE, .05 if m.detail else .12, 6 if m.detail else 3)
            for i in (-1, 0, 1):
                x, top = s+i*.66, 3.55 if i else 4.0
                if m.detail:
                    pointed(w, x, 31.35, .46, top, LOUVRE, .1, 3)
                    slab(w, x, 30.45, .5, .85, COPPER, .11, .05)
                else:
                    w.panel(x, 31.35, .46, top-.2, LOUVRE, .19)
            if m.detail:
                for i in (-.5, .5):
                    slab(w, s+i*.66, 24.3, .13, 10.4, PALE, .16, .05)
                for i in (-.24, .24):
                    pointed(w, s+i, 34.75, .28, .72, LOUVRE, .1, 2)
                w.panel(s, 24.9, .2, 1.9, LOUVRE, .1)
            else:
                w.panel(s, 30.45, 1.85, .85, COPPER, .19)
        # parapet between the pinnacles
        battlement(w, 37.35, 38.8, 39.35, 5, .42, c-inside+.05, c+inside-.05, 39.85)
        if m.detail:
            for i in range(10):
                pointed(w, c-2.6+i*5.2/9, 37.6, .3, .95, WEATHER, .14, 2)
        if k == 0:
            continue
        if not hidden or k == 3:
            for s in (c-.95, c+.95):
                lancet(w, s, 13.6, .62, 1.9)
            slab(w, c, 11.7, 2*inside, .3, TRIM, .24)
        if k == 1:
            lancet(w, c, 5.2, .8, 2.6)
    # entrance front
    w = walls[0]
    portal = 1.35
    w.panel(c, FOOT, 2*inside, 8.5-FOOT, TRIM, .04)
    for i, (width, h, out) in enumerate(((4.5, 5.9, .5), (3.9, 5.45, .36), (3.3, 5.0, .22))):
        if m.detail:
            surround(w, c, portal, width, h, .27, out, PALE if i % 2 else TRIM, 6, .06)
        elif i == 0:
            pointed(w, c, portal, width+.4, h+.3, PALE, .1, 4)
    pointed(w, c, portal, 3.3, 5.0, DOOR, .08 if m.detail else .17, 6 if m.detail else 3)
    if m.detail:
        w.panel(c, portal, .07, 4.3, "24110e", .11)
        for s in (c-.8, c+.8):
            for z in (2.2, 4.1):
                w.panel(s, z, 1.25, .1, "25201e", .11)
        for i in range(9):               # corbels under the sill course
            slab(w, c-2.6+i*.65, 8.15, .28, .4, TRIM, .3)
        for i in range(3):
            m.box(0, -TOWER-1.15+i*.18-.2, FOOT, 5.6-i*.5, 2.6-i*.6, 1.0+i*.12-FOOT, TRIM, bottom=False)
    else:
        m.box(0, -TOWER-1.2, FOOT, 5.2, 2.2, 1.15-FOOT, TRIM, bottom=False)
    slab(w, c, 8.5, 2*inside, .4, TRIM, .42)
    for s in (c-1.25, c+1.25):
        lancet(w, s, 9.35, .95, 2.15, GLOW if s > c else DARK)
    slab(w, c, 12.5, 2*inside, .32, TRIM, .28)
    lancet(w, c, 17.4, .72, 2.3)
    # pinnacles
    for x in (-3.65, 3.65):
        for y in (-3.65, 3.65):
            m.box(x, y, 37.35, 1.36, 1.36, 4.15, TRIM, bottom=False)
            m.box(x, y, 37.1, 1.62, 1.62, .32, TRIM, bottom=False)
            if m.detail:
                for w in m.walls(rectangle(x, y, 1.36, 1.36)):
                    pointed(w, .68, 38.5, .74, 2.4, WEATHER, .04, 2)
                    pointed(w, .68, 38.62, .5, 2.05, PALE, .08, 2)
                    m.tri(w.pt(-.04, 41.0, .12), w.pt(1.4, 41.0, .12), w.pt(.68, 42.55, .12), TRIM)
                    m.tri(w.pt(-.04, 41.0, .12), w.pt(.68, 42.55, .12), w.pt(.68, 42.2, -.4), WEATHER)
                    m.tri(w.pt(.68, 42.55, .12), w.pt(1.4, 41.0, .12), w.pt(.68, 42.2, -.4), WEATHER)
                for i in (-1, 1):
                    for j in (-1, 1):
                        m.column(x+i*.66, y+j*.66, 40.5, .15, 1.95, TRIM, 4, 0)
            m.column(x, y, 41.4, .74, 4.65, WEATHER, 8 if m.detail else 4, .1, cap=False, phase=.7853982)
            m.column(x, y, 45.75, .2, .65, TRIM, 4, .1)
            if m.detail:                 # crockets step up the spirelet arrises
                for j in range(6):
                    z = 42.05+j*.6
                    r = .74-(z-41.4)*.64/4.65+.05
                    for i, k in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
                        m.box(x+i*r*.707, y+k*r*.707, z, .2, .2, .24, TRIM, bottom=False)


def nave(m):
    half = 8.25
    a, b = RIDGE-half, RIDGE+half
    south = 3.35
    m.sides([(a, south), (b, south), (b, SOUTH+1), (a, SOUTH+1)], FOOT,
            [(a, south), (b, south), (b, SOUTH+1), (a, SOUTH+1)], 13.35, RUBBLE)
    prof = [(b+.35, 13.25), (RIDGE+4.6, 15.3), (RIDGE, 21.65), (RIDGE-4.6, 15.3), (a-.35, 13.25)]
    roof(m, prof, south+.4, CROSS, 'y')
    ridge(m, (RIDGE, south+.8), (RIDGE, CROSS), 21.65)
    # south gable, partly behind the tower
    front = m.wall((a, south), (b, south))
    gable(front, [(0, 13.4), (half-4.6, 15.4), (half, 21.8), (half+4.6, 15.4), (2*half, 13.4)], FOOT)
    traceried(front, half-.25, 9.3, 4.7, 6.3, 5, {(1, 0), (2, 0)}, None, .36)
    front.panel(half, 18.6, .42, 1.5, DARK, .14)
    if m.detail:
        slab(front, half, 18.3, 6.2, .26, TRIM, .12)
        for s in (half-.4, half+.4):
            front.panel(s, 18.6, .3, 1.6, TRIM, .06)
    slab(front, .55, 7.6, 1.1, 6.3, TRIM, .3)
    # four bays on each side, with set-off buttresses and drip course
    west = m.wall((a, SOUTH), (a, south))
    east = m.wall((b, south), (b, SOUTH))
    for w, first in ((west, 0), (east, 1)):
        bay = w.length/4
        for i in range(4):
            s = (i+.5)*bay
            if w is east and i == 0:
                continue                 # tower stands here
            lamp = {(1, 0)} if (i+first) % 2 else set()
            traceried(w, s, 4.1, 2.35, 7.6, 3, lamp)
        for i in range(1 if w is west else 2, 4+(w is west)):
            s = min(i*bay, w.length-.5)
            buttress(w, s, .85, [(FOOT, 4.9, 1.25), (4.9, 9.2, .95), (9.2, 11.5, .6)], top=.1, slope=.5)
        slab(w, w.length/2, 12.25, w.length, .2, TRIM, .14)
        slab(w, w.length/2, 13.05, w.length, .24, COPPER, .5)
        slab(w, w.length/2, FOOT, w.length, 1.7-FOOT, TRIM, .2)


def transepts(m):
    half = CROSS-SOUTH
    ring = [(WEST, SOUTH), (EAST, SOUTH), (EAST, NORTH), (WEST, NORTH)]
    m.sides(ring, FOOT, ring, 13.3, RUBBLE)
    prof = [(SOUTH-.35, 13.1), (SOUTH+1.0, 14.1), (CROSS, 21.75), (NORTH-1.0, 14.1), (NORTH+.35, 13.1)]
    roof(m, prof, WEST+.4, EAST-.4, 'x')
    ridge(m, (WEST+.7, CROSS), (EAST-.7, CROSS), 21.75)
    for k, w in enumerate((m.wall((WEST, NORTH), (WEST, SOUTH)), m.wall((EAST, SOUTH), (EAST, NORTH)))):
        n = w.length
        gable(w, [(0, 13.3), (1, 14.1), (n/2, 21.8), (n-1, 14.1), (n, 13.3)], FOOT)
        traceried(w, n/2, 4.0, 5.5, 11.0, 5, {(1, 0), (3, 1)} if k == 0 else {(2, 0), (3, 0)}, 4.6, .42)
        w.panel(n/2, 18.6, .42, 1.4, DARK, .14)
        if m.detail:
            slab(w, n/2, 18.3, 5.6, .26, TRIM, .12)
            for s in (n/2-.4, n/2+.4):
                w.panel(s, 18.6, .3, 1.5, TRIM, .06)
        slab(w, n/2, FOOT, n, 1.2-FOOT, TRIM, .22)
        slab(w, n/2, 3.3, n-2, .25, TRIM, .16)
        for s in (.6, n-.6):
            buttress(w, s, 1.2, [(FOOT, 4.2, 1.3), (4.2, 9.2, 1.0), (9.2, 12.2, .65)], top=.12, slope=.6)
            slab(w, s, 12.8, 1.2, 1.2, TRIM, .2, -.7)
    # returns south of each arm
    for k, w in enumerate((m.wall((WEST, SOUTH), (RIDGE-8.25, SOUTH)), m.wall((RIDGE+8.25, SOUTH), (EAST, SOUTH)))):
        traceried(w, w.length/2, 4.1, 2.3, 7.4, 3, {(2, 0)} if k else set())
        slab(w, w.length/2, 13.0, w.length, .24, COPPER, .5)
        slab(w, w.length/2, FOOT, w.length, 1.4-FOOT, TRIM, .2)
        s = .6 if k == 0 else w.length-.6
        buttress(w, s, 1.1, [(FOOT, 4.2, 1.1), (4.2, 9.2, .85), (9.2, 12.0, .5)], top=.1, slope=.5)


def chancel(m):
    r = RIDGE
    w1, w2, y1, y2 = 5.75, 2.9, 39.0, 42.0
    ring = [(r+w1, NORTH-1), (r+w1, y1), (r+w2, y2), (r-w2, y2), (r-w1, y1), (r-w1, NORTH-1)]
    m.sides(ring, FOOT, ring, 13.95, RUBBLE)
    apex, z = (r, 37.0, 21.7), 13.75
    eave = [(r+w1+.3, NORTH), (r+w1+.3, y1+.13), (r+w2+.13, y2+.3), (r-w2-.13, y2+.3),
            (r-w1-.3, y1+.13), (r-w1-.3, NORTH)]
    e = [(*p, z) for p in eave]
    top = (r, CROSS, 21.7)
    for s, i, j in ((1, 0, 1), (-1, 4, 5)):
        low = (r+s*(w1+.3), CROSS, z)
        q = (low, e[1], apex, top) if s > 0 else (e[4], low, top, apex)
        m.quad(*q, SLATE)
    for i in (1, 2, 3):
        m.tri(e[i], e[i+1], apex, SLATE)
    ridge(m, (r, CROSS), (r, 37.0), 21.7)
    if m.detail:
        for i in (1, 2, 3, 4):
            m.beam(e[i], apex, .1, "4d595f", 4)
    # stone gable between crossing and sanctuary
    w = m.wall((r-w1-.4, NORTH), (r+w1+.4, NORTH))
    n = w.length
    for a, b in (((0, 14.0), (n/2, 22.35)), ((n/2, 22.35), (n, 14.0))):
        P = lambda k, o, d=0.: w.pt(k[0], k[1]+d, o)
        m.quad(P(a, .4), P(b, .4), P(b, -.4), P(a, -.4), TRIM)
        m.quad(P(a, .4, -1.2), P(b, .4, -1.2), P(b, .4), P(a, .4), TRIM)
        m.quad(P(b, -.4, -1.2), P(a, -.4, -1.2), P(a, -.4), P(b, -.4), TRIM)
    walls = [m.wall(a, b) for a, b in zip(ring, ring[1:])]
    for i, w in enumerate(walls):
        slab(w, w.length/2, 13.5, w.length+.2, .26, COPPER, .42)
        if i in (1, 2, 3):
            traceried(w, w.length/2, 4.6, 3.3 if i == 2 else 2.1, 8.0, 4 if i == 2 else 2,
                      {(1, 0)} if i == 2 else set())
            slab(w, w.length/2, FOOT, w.length, .4-FOOT, TRIM, .2)
    for i in (1, 2, 3):                  # one pier at each angle of the apse
        w = walls[i]
        buttress(w, .42, .8, [(FOOT, 5, 1.15), (5, 12.4, .8)], top=.1, slope=.6)
        buttress(w, w.length-.42, .8, [(FOOT, 5, 1.15), (5, 12.4, .8)], top=.1, slope=.6)
    # stepped service rooms in both corners
    for x0, x1, h, cap in ((WEST+.4, -20.1, 6.5, COPPER), (-20.1, r-w1, 8.9, LEAD),
                           (r+w1, -1.9, 9.0, LEAD), (-1.9, EAST, 6.5, COPPER)):
        box = [(x0, NORTH), (x1, NORTH), (x1, 39.4), (x0, 39.4)]
        m.prism(box, FOOT, h, RUBBLE, cap=cap)
        for k in (1, 2, 3):
            if (k == 1 and x1 != EAST) or (k == 3 and x0 != WEST+.4):
                continue
            w = m.wall(box[k], box[(k+1) % 4])
            slab(w, w.length/2, h-.35, w.length+.2, .5, TRIM, .12, -.25)
            for s in (w.length*.28, w.length*.72):
                lancet(w, s, 1.6 if h < 8 else 4.4, .7, 2.1, GLOW if (k == 2 and x0 == -1.9 and s > 2) else DARK)
            slab(w, w.length/2, FOOT, w.length, -.6-FOOT, TRIM, .16)


def narthex(m):
    x0, x1, y0, y1 = -19.3, -TOWER, -2.45, 3.35
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.prism(ring, FOOT, 7.7, RUBBLE, cap=LEAD)
    w = m.wall((x0, y0), (x1, y0))
    side = m.wall((x0, y1), (x0, y0))
    n = w.length-1.1
    battlement(w, 7.0, 8.15, 8.65, 12, .35, 0, n)
    battlement(side, 7.0, 8.15, 8.65, 4, .35)
    slab(w, w.length/2, 6.75, w.length, .25, TRIM, .3)
    slab(w, w.length/2, FOOT, w.length, 1.75-FOOT, TRIM, .28)
    if m.detail:
        for i in range(24):
            w.panel((i+.5)*n/24, 7.2, .3, .7, WEATHER, .13)
    for i in range(3):
        s = (i+.5)*n/3
        traceried(w, s, 2.35, 2.3, 3.6, 3, {(0, 0), (1, 0)} if i == 1 else set())
    for i in range(3):
        buttress(w, max(.5, i*n/3), .8, [(FOOT, 3.0, 1.0), (3.0, 5.6, .72)], top=.12, slope=.5)
    # west porch, a low copper roof behind a gabled stone front
    a, b, c, d = -23.5, x0, -1.9, 2.75
    mid = (c+d)/2
    m.sides([(a, c), (b, c), (b, d), (a, d)], FOOT, [(a, c), (b, c), (b, d), (a, d)], 5.9, RUBBLE)
    m.quad((a, c-.25, 5.85), (b, c-.25, 5.85), (b, mid, 7.05), (a, mid, 7.05), COPPER)
    m.quad((a, mid, 7.05), (b, mid, 7.05), (b, d+.25, 5.85), (a, d+.25, 5.85), COPPER)
    w = m.wall((a, d), (a, c))
    n = w.length
    gable(w, [(0, 5.85), (n/2, 7.0), (n, 5.85)], FOOT, .5, .4)
    for i, (width, h, out) in enumerate(((2.75, 3.95, .34), (2.3, 3.6, .2))):
        if m.detail:
            surround(w, n/2, 1.15, width, h, .22, out, PALE if i else TRIM, 5, .05)
        elif i == 0:
            pointed(w, n/2, 1.15, width+.4, h+.25, TRIM, .07, 3)
    pointed(w, n/2, 1.15, 2.3, 3.6, DOOR, .07 if m.detail else .14, 5 if m.detail else 3)
    for s in (.42, n-.42):
        buttress(w, s, .8, [(FOOT, 3.4, .95), (3.4, 5.0, .6)], top=.1, slope=.4)
    south = m.wall((a, c), (b, c))
    traceried(south, south.length*.52, 2.5, 1.35, 2.3, 2, {(1, 0)})
    slab(south, south.length/2, FOOT, south.length, 1.75-FOOT, TRIM, .2)
    m.box(a-1.5, mid, FOOT, 3, 4.2, 1.0-FOOT, TRIM, bottom=False)
    if m.detail:
        for i in range(4):
            m.box(a-3.2-i*.36, mid, FOOT, .4, 3.4, .8-i*.24-FOOT, TRIM, bottom=False)


def build(m):
    tower(m)
    nave(m)
    transepts(m)
    chancel(m)
    narthex(m)
    m.faces = [tuple((x, y, z-GROUND) for x, y, z in f[:3])+(f[3],) for f in m.faces]
