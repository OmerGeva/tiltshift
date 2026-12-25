"""The Bradbury Building, 1893, at Broadway and Third Street, Los Angeles.

Broadway is on the negative Y side and Third Street on the negative X side.
Outline, roof slopes, skylight and parapets follow the 2023 federal lidar.
Facade levels and bays are drawn by eye. Signs are left blank.
"""
from math import cos, hypot, pi, sin

from art import ashlar, brick, clay, glass, metal, warm

# Walls, counterclockwise from the west end of the corner entrance.
OUTLINE = [(-14.6, -36.5), (19.9, -36.5), (19.9, -30.9), (19.7, -30.9), (19.7, 5.4),
           (26.9, 5.4), (29, 7.5), (29, 16.7), (26.9, 18.8), (14, 18.8), (14, 16.5),
           (-3, 16.5), (-3, 18.8), (-17, 18.8), (-17, -34.1)]

PLACE = dict(
    name="Bradbury Building", at=[-118.24777, 34.0505], angle=231.9,
    group="attraction", view=[0, -10, 12, 19.05, 60, 172], detail=70,
    replace=[OUTLINE],
    lot=dict(surface="plaza", ground=[
        (-15, -37.5), (20.9, -37.5), (20.9, 4.4), (27.3, 4.4), (30, 7.1), (30, 17.1),
        (27.3, 19.8), (-18, 19.8), (-18, -34.5)]),
)

BRICK = brick("ad6f59")
PLAIN = brick("b87b55")
TERRA = clay("9a5641")
CARVED = clay("89493a")
STONE = ashlar("76524d")
PORTAL = ashlar("925d4d")
SHADOW = "3b2b28"
IRON = metal("384440")
ROOF = "d2cec5"
COPING = "a78471"
PANE = glass("35434a")
BLIND = glass("818b89")
ROOM = warm("565247")
SHOP = warm("6a6253")
SKY = glass("3a4340")

STREET = [OUTLINE[13], OUTLINE[14], OUTLINE[0], OUTLINE[1], OUTLINE[2]]
FLOORS = [(6.95, 2.85), (11.15, 2.6), (15.0, 2.6)]
ARCHED = (19.65, 2.45)
BELT, TOP, PARAPET, BED = 5.95, 24.3, 25.05, 23.4


def pane(key):
    n = (key*37 + key*key*11 + 5) % 29
    return ROOM if n < 6 else BLIND if n < 10 else PANE


def course(m, path, z0, z1, out, tint, inner=0., cap=None):
    """A mitred moulding along an open run of walls, street side on the right."""
    def shift(d):
        ring = []
        for i, p in enumerate(path):
            n = []
            for a, b in ((i-1, i), (i, i+1)):
                if 0 <= a and b < len(path):
                    dx, dy = path[b][0]-path[a][0], path[b][1]-path[a][1]
                    k = hypot(dx, dy)
                    n.append((dy/k, -dx/k))
            u, v = n[0], n[-1]
            k = 1 + u[0]*v[0] + u[1]*v[1]
            ring.append((p[0]+d*(u[0]+v[0])/k, p[1]+d*(u[1]+v[1])/k))
        return ring
    o, i = shift(out), shift(inner)
    for a, b, c, d in zip(o, o[1:], i[1:], i):
        m.quad((*a, z0), (*b, z0), (*b, z1), (*a, z1), tint)
        m.quad((*a, z1), (*b, z1), (*c, z1), (*d, z1), cap or tint)
        m.quad((*d, z0), (*c, z0), (*b, z0), (*a, z0), tint)
        if inner < 0:
            m.quad((*c, z0), (*d, z0), (*d, z1), (*c, z1), cap or tint)
    for a, d, flip in ((o[0], i[0], 0), (o[-1], i[-1], 1)):
        q = [(*d, z0), (*a, z0), (*a, z1), (*d, z1)]
        m.quad(*(q[::-1] if flip else q), tint)


def slab(m, w, s, z, width, depth, h, tint, out=0):
    m.box(*w.xy(s, out), z, width, depth, h, tint, w.angle, bottom=False)


def face(m, w, a, b, z0, z1, tint, out):
    if b-a > .01 and z1-z0 > .01:
        w.panel((a+b)/2, z0, b-a, z1-z0, tint, out)


def band(m, w, a, b, z0, z1, tint, openings, z, h, out=0., deep=.3, arch=False, key=0, fill=None):
    """One storey of wall with real window reveals up close and flush panes afar."""
    n = 4 if m.detail else 2
    if not m.detail:
        face(m, w, a, b, z0, z1, tint, out)
        for i, (s, width) in enumerate(openings):
            t = fill or pane(key+i)
            if arch:
                w.arch(s, z, width, h, t, out+.05, n*2)
            else:
                w.panel(s, z, width, h, t, out+.05)
        return
    face(m, w, a, b, z0, z, tint, out)
    face(m, w, a, b, z+h, z1, tint, out)
    last = a
    for i, (s, width) in enumerate(openings):
        r = width/2
        l, e = s-r, s+r
        face(m, w, last, l, z, z+h, tint, out)
        last = e
        spring = z+h-r if arch else z+h
        back = out-deep
        m.quad(w.pt(l, z, out), w.pt(l, z, back), w.pt(l, spring, back), w.pt(l, spring, out), tint)
        m.quad(w.pt(e, z, back), w.pt(e, z, out), w.pt(e, spring, out), w.pt(e, spring, back), tint)
        m.quad(w.pt(l, z, out), w.pt(e, z, out), w.pt(e, z, back), w.pt(l, z, back), TERRA)
        t = fill or pane(key+i)
        if arch:
            w.arch(s, z, width, h, t, back, 2*n)
            for j in range(2*n):
                p, q = pi*j/(2*n), pi*(j+1)/(2*n)
                (x, y), (u, v) = ((s+r*cos(c), spring+r*sin(c)) for c in (p, q))
                m.quad(w.pt(x, y, out), w.pt(u, v, out), w.pt(u, v, back), w.pt(x, y, back), tint)
                m.tri(w.pt(e if j < n else l, z+h, out), w.pt(u, v, out), w.pt(x, y, out), tint)
            face(m, w, l, e, spring-.05, spring+.05, IRON, back+.04)
        else:
            m.quad(w.pt(l, z+h, back), w.pt(e, z+h, back), w.pt(e, z+h, out), w.pt(l, z+h, out), tint)
            w.panel(s, z, width, h, t, back)
            w.panel(s, z+h*.5-.04, width, .08, IRON, back+.04)
    face(m, w, last, b, z, z+h, tint, out)


def hood(m, w, s, z, h, width, out):
    """The round moulding above a fifth floor window."""
    r0, r1, n = width/2+.06, width/2+.34, 8 if m.detail else 4
    c = z+h-width/2
    for j in range(n):
        p, q = pi*j/n, pi*(j+1)/n
        m.quad(w.pt(s+r0*cos(p), c+r0*sin(p), out), w.pt(s+r1*cos(p), c+r1*sin(p), out),
               w.pt(s+r1*cos(q), c+r1*sin(q), out), w.pt(s+r0*cos(q), c+r0*sin(q), out), TERRA)


def upper(m, w, a, b, windows, wide, raised, key):
    """Floors two to five of one bay. Raised bays are the plain pavilions."""
    out = 0 if raised else -.28
    holes = [(s, wide) for s in windows]
    levels = [6.55, 10.5, 14.4, 18.2]
    for f, (z, h) in enumerate(FLOORS):
        band(m, w, a, b, levels[f], levels[f+1], BRICK, holes, z, h, out, key=key+f*17)
        if m.detail:
            l, e = windows[0]-wide/2-.2, windows[-1]+wide/2+.2
            face(m, w, l, e, z+h+.02, z+h+.4, TERRA, out+.05)
            slab(m, w, (l+e)/2, z-.2, e-l, .2, .18, TERRA, out+.1)
    if raised:
        face(m, w, a, b, 18.2, 19.3, BRICK, out)
    else:
        face(m, w, a, b, 18.2, 19.3, CARVED, 0)
        # Close the step to the frieze above and the pavilions at either end.
        m.quad(w.pt(a, 18.2, out), w.pt(b, 18.2, out), w.pt(b, 18.2, 0), w.pt(a, 18.2, 0), TERRA)
        m.quad(w.pt(a, 6.55, 0), w.pt(a, 6.55, out), w.pt(a, 18.2, out), w.pt(a, 18.2, 0), BRICK)
        m.quad(w.pt(b, 6.55, out), w.pt(b, 6.55, 0), w.pt(b, 18.2, 0), w.pt(b, 18.2, out), BRICK)
        if m.detail:
            n = max(3, round((b-a)/.55))
            for i in range(n):
                s = a+(b-a)*(i+.5)/n
                slab(m, w, s, 17.88, .24, .3, .32, TERRA, -.15)
                face(m, w, s-.16, s+.16, 18.55, 18.95, TERRA, .04)
    z, h = ARCHED
    band(m, w, a, b, 19.3, 22.45, BRICK, holes, z, h, 0, arch=True, key=key+71)
    for s in windows:
        hood(m, w, s, z, h, wide, .07)
    if m.detail:
        edge = [a]+[v for s in windows for v in (s-wide/2, s+wide/2)]+[b]
        for l, e in zip(edge[::2], edge[1::2]):
            face(m, w, l, e, 21.3, 21.48, TERRA, .06)


def ground(m, w, a, b, shops, key):
    """Sandstone piers and shopfronts. Every sign board is blank."""
    last = a
    for i, (l, e) in enumerate(shops):
        s, width = (l+e)/2, e-l
        lamp = (key+i) % 3 == 0
        face(m, w, last, l, -.5, BELT, STONE, 0)
        face(m, w, l, e, 4.95, BELT, STONE, 0)
        last = e
        back = -.65 if m.detail else -.12
        face(m, w, l, e, -.5, .4, SHADOW, back)
        face(m, w, l, e, .4, 3.35, SHOP if lamp else PANE, back)
        face(m, w, l, e, 3.35, 3.85, SHADOW, back)
        face(m, w, l, e, 3.85, 4.95, BLIND, back)
        if m.detail:
            for p, q in ((l, 1), (e, 0)):
                r = [w.pt(p, -.5, 0), w.pt(p, -.5, back), w.pt(p, 4.95, back), w.pt(p, 4.95, 0)]
                m.quad(*(r if q else r[::-1]), STONE)
            m.quad(w.pt(l, 4.95, back), w.pt(e, 4.95, back), w.pt(e, 4.95, 0), w.pt(l, 4.95, 0), STONE)
            for k in range(1, 3 if width < 4 else 4):
                face(m, w, l+width*k/(3 if width < 4 else 4)-.04,
                     l+width*k/(3 if width < 4 else 4)+.04, .4, 4.95, IRON, back+.05)
            if width > 4.4:
                m.column(*w.xy(s, -.25), -.5, .17, 5.45, IRON, 8, cap=False)
    face(m, w, last, b, -.5, BELT, STONE, 0)


def portal(m, w, s):
    """The round sandstone entrance arch, flanked by broad pilasters."""
    n = 14 if m.detail else 6
    w.arch(s, -.3, 3.1, 4.75, SHADOW, .06, n)
    w.panel(s, -.3, 1.7, 2.7, SHOP, .1)
    c, r0, r1 = 2.9, 1.55, 2.05
    for j in range(n):
        p, q = pi*j/n, pi*(j+1)/n
        A, B, C, D = [(s+r*cos(t), c+r*sin(t)) for r, t in ((r0, p), (r1, p), (r1, q), (r0, q))]
        m.quad(*[w.pt(*v, .32) for v in (A, B, C, D)], PORTAL)
        m.quad(w.pt(*A, .32), w.pt(*D, .32), w.pt(*D, .06), w.pt(*A, .06), PORTAL)
        if m.detail:
            m.quad(w.pt(*B, .06), w.pt(*C, .06), w.pt(*C, .32), w.pt(*B, .32), PORTAL)
    for side in (-1, 1):
        slab(m, w, s+side*1.8, -.5, .5, .36, 3.4, PORTAL, .14)
        slab(m, w, s+side*2.5, -.5, .84, .7, 4.75, PORTAL, .15)
        slab(m, w, s+side*2.5, 4.25, 1.06, .9, .85, CARVED, .17)
        if m.detail:
            face(m, w, s+side*2.5-.25, s+side*2.5+.25, .5, 3.9, TERRA, .53)
    slab(m, w, s, 5.1, 6.1, .6, .85, PORTAL, .15)
    if m.detail:
        face(m, w, s-1.75, s+1.75, 5.22, 5.8, TERRA, .47)
        slab(m, w, s, 4.45, .34, .3, .65, CARVED, .38)
    m.light(*w.xy(s, .8), 2.9, 4.8, "ffc987")


def pilaster(m, w, s, broad=.8):
    slab(m, w, s, 6.55, broad, .42, 11.0, BRICK, -.17)
    slab(m, w, s, 17.55, broad+.16, .54, .7, CARVED, -.17)
    if m.detail:
        slab(m, w, s, 6.55, broad+.2, .5, .45, TERRA, -.15)


def street(m):
    walls = [m.wall(a, b) for a, b in zip(STREET, STREET[1:])]
    third, corner, broadway, side = walls
    # Third Street. Each entry gives wall limits, window centres and a pavilion flag.
    y = lambda v: 18.8-v
    bays = [(18.8, 13.2, (17.0, 14.95), 1), (13.2, 7.9, (12.3, 10.85, 9.4), 0),
            (7.9, 3.46, (6.5, 4.76), 0), (3.46, -.99, (2.0, .32), 0),
            (-.99, -5.35, (-2.3, -3.97), 0), (-5.35, -10.7, (-6.65, -8.35, -10.0), 0),
            (-10.7, -15.9, (-12.4, -14.25), 1), (-15.9, -20.8, (-17.3, -18.9), 0),
            (-20.8, -25.9, (-22.6, -24.2), 0), (-25.9, -30.5, (-27.6, -29.2), 0),
            (-30.5, -34.1, (-32.3,), 1)]
    for i, (a, b, win, raised) in enumerate(bays):
        upper(m, third, y(a), y(b), [y(v) for v in win], 1.2, raised, i*5+3)
    for v in (7.9, 3.46, -.99, -5.35, -20.8, -25.9):
        pilaster(m, third, y(v))
    shops = [(17.6, 14), (12.6, 8.6), (7.2, 4.4), (-1.6, -4.7), (-6, -10.1), (-11.6, -15),
             (-16.6, -20), (-21.6, -25.1), (-26.6, -29.9), (-31.2, -33.3)]
    ground(m, third, 0, third.length, [(y(a), y(b)) for a, b in shops], 1)
    portal(m, third, y(1.25))
    # Splayed corner.
    s = corner.length/2
    upper(m, corner, 0, corner.length, [s], 1.5, 1, 90)
    ground(m, corner, 0, corner.length, [(s-1.1, s+1.1)], 0)
    # Broadway.
    x = lambda v: v+14.6
    bays = [(-14.6, -11.5, (-12.8,), 1), (-11.5, -5.35, (-10.15, -8.4, -6.65), 0),
            (-5.35, -.64, (-3.76, -2.16), 0), (-.64, 3.77, (.66, 2.33), 0),
            (3.77, 8.27, (5.15, 6.9), 0), (8.27, 14.4, (9.7, 11.5, 13.3), 0),
            (14.4, 19.9, (15.95, 18.0), 1)]
    for i, (a, b, win, raised) in enumerate(bays):
        upper(m, broadway, x(a), x(b), [x(v) for v in win], 1.24, raised, i*7+121)
    for v in (-5.35, -.64, 3.77, 8.27):
        pilaster(m, broadway, x(v), .9)
    shops = [(-13.6, -12), (-10.9, -6), (-4.8, -1.8), (4.8, 7.7), (8.9, 14), (15.5, 18.6)]
    ground(m, broadway, 0, broadway.length, [(x(a), x(b)) for a, b in shops], 3)
    portal(m, broadway, x(1.5))
    # The dressed return at the south end of Broadway.
    upper(m, side, 0, side.length, [3.2], 1.2, 1, 190)
    face(m, side, 0, side.length, -.5, BELT, STONE, 0)

    course(m, STREET, BELT, 6.25, .16, STONE)
    course(m, STREET, 6.25, 6.55, .34, STONE, -.35)
    course(m, STREET, 19.12, 19.38, .14, TERRA)
    course(m, STREET, 22.45, 23.25, .06, CARVED)
    course(m, STREET, 23.25, 23.72, .2, TERRA)
    course(m, STREET, 23.72, TOP, .47, TERRA, -.42, COPING)
    if m.detail:
        course(m, STREET, 22.4, 22.56, .15, TERRA)
        for w in walls:
            n = round(w.length/.62)
            for i in range(n):
                slab(m, w, w.length*(i+.5)/n, 23.36, .24, .24, .36, CARVED, .31)
            k = round(w.length/1.05)
            for i in range(k):
                c = w.length*(i+.5)/k
                m.quad(*[w.pt(c+u, 22.92+v, .1) for u, v in ((-.3, 0), (0, -.22), (.3, 0), (0, .22))], TERRA)
    # Empty projecting sign cabinet on Broadway, near the corner.
    slab(m, broadway, .55, 6.9, .28, 1.15, 8.6, metal("26343a"), .98)
    if m.detail:
        slab(m, broadway, .55, 15.5, .34, .75, .4, metal("26343a"), .98)
        for z in (8, 11.2, 14.4):
            m.beam(broadway.pt(.55, z, 0), broadway.pt(.55, z, .5), .05, IRON)
    return third


def plain(m):
    """Tan brick side and rear walls, with simpler windows."""
    rows = [7.0, 11.1, 15.0, 19.4]
    corners = list(zip(OUTLINE, OUTLINE[1:]))[3:13]
    for j, (a, b) in enumerate(corners):
        w = m.wall(a, b)
        n = {0: 14, 1: 2, 3: 3, 5: 4, 7: 5, 9: 4}.get(j, 1 if w.length > 2.5 else 0)
        span = w.length/max(n, 1)
        holes = [(span*(i+.5), 1.08) for i in range(n)]
        face(m, w, 0, w.length, -.5, 6.2, PLAIN, 0)
        for i, (s, width) in enumerate(holes):
            if i % 2 == 0 and j != 0:
                w.panel(s, 2.0, width, 2.2, PANE, .05)
        for f, z in enumerate(rows):
            top = rows[f+1]-.8 if f < 3 else 23.6
            low = 6.2 if f == 0 else z-.8
            if n:
                band(m, w, 0, w.length, low, top, PLAIN, holes, z, 2.35, 0, .22,
                     arch=f == 3, key=j*23+f*19+200)
            else:
                face(m, w, 0, w.length, low, top, PLAIN, 0)
        if m.detail and j == 0:
            for s in (.25, 5*span, 10*span, w.length-.25):
                m.beam(w.pt(s, .1, .12), w.pt(s, 23.5, .12), .07, PLAIN, 4)
    step = m.wall(OUTLINE[2], OUTLINE[3])
    face(m, step, 0, step.length, -.5, 23.6, BRICK, 0)
    run = OUTLINE[3:14]
    course(m, run, 23.6, 24.05, .16, PLAIN)
    course(m, run, 24.05, PARAPET, .06, PLAIN, -.36, COPING)


def escape(m, w, s):
    """Iron landings, rails and flights against the wall."""
    stops = [6.65, 10.85, 14.7, 19.1]
    for i, z in enumerate(stops):
        slab(m, w, s, z, 3.5, 1.05, .09, IRON, .62)
        for up in (.5, 1.0) if m.detail else (1.0,):
            m.wire(w.pt(s-1.75, z+up, 1.13), w.pt(s+1.75, z+up, 1.13), .03, IRON)
        if m.detail:
            for e in (-1.75, 1.75):
                m.wire(w.pt(s+e, z+1, 0), w.pt(s+e, z+1, 1.13), .03, IRON)
            for k in range(8):
                u = s-1.75+k*.5
                m.wire(w.pt(u, z, 1.13), w.pt(u, z+1, 1.13), .022, IRON)
        if i < 3:
            for d in (.45, 1.0):
                m.wire(w.pt(s-1.2, z+.1, d), w.pt(s+1.1, stops[i+1], d), .05, IRON)
    if m.detail:
        for d in (-.22, .22):
            m.wire(w.pt(s+1.3+d, 19.2, .55), w.pt(s+1.3+d, 24.9, .55), .035, IRON)


def roof(m):
    inner = [(-14.4, -36.1), (19.5, -36.1), (19.5, 5.8), (26.7, 5.8), (28.6, 7.7), (28.6, 16.5),
             (26.7, 18.4), (14.4, 18.4), (14.4, 16.1), (-3.4, 16.1), (-3.4, 18.4), (-16.6, 18.4),
             (-16.6, -33.9)]
    m.cap(inner, BED, ROOF)
    # Two shallow planes shed water from the court to the perimeter.
    low = [(-14.4, -34), (19.2, -34), (19.2, 15.8), (-14.4, 15.8)]
    base = [(-6.5, -26.2), (8.9, -26.2), (8.9, 11.9), (-6.5, 11.9)]
    m.sides(low, BED+.03, base, 25.0, ROOF)
    m.sides(base, 25.0, base, 27.15, COPING)
    eave = [(-6.7, -26.4), (9.1, -26.4), (9.1, 12.1), (-6.7, 12.1)]
    m.sides(eave, 27.15, eave, 27.4, IRON)
    r0, r1 = (1.2, -18.6), (1.2, 4.3)
    z0, z1 = 27.4, 31.25
    e = [(*p, z0) for p in eave]
    a, b = (*r0, z1), (*r1, z1)
    m.tri(e[0], e[1], a, SKY)
    m.quad(e[1], e[2], b, a, SKY)
    m.tri(e[2], e[3], b, SKY)
    m.quad(e[3], e[0], a, b, SKY)
    # Glazing bars, thin enough to blend with distance.
    bar = metal("77837a")
    for p, q in ((e[0], a), (e[1], a), (e[2], b), (e[3], b), (a, b)):
        m.wire(p, q, .09, bar)
    step = 2.29 if m.detail else 4.58
    for i in range(1, round(22.9/step)):
        y = r0[1]+i*step
        for x in (eave[0][0], eave[1][0]):
            m.wire((x, y, z0+.04), (1.2, y, z1+.04), .05, bar)
    if m.detail:
        for t in (.35, .7):
            z = z0+(z1-z0)*t+.05
            ring = [tuple(p[k]+(q[k]-p[k])*t for k in (0, 1)) for p, q in zip(e, (a, a, b, b))]
            for p, q in zip(ring, ring[1:]+ring[:1]):
                m.wire((*p, z), (*q, z), .035, bar)
    # Low clerestory lights beneath the skylight.
    for j, w in enumerate(m.walls(base)):
        n = 12 if j % 2 else 5
        for i in range(n):
            lamp = (i*5+j*7) % 8 < 2
            if m.detail or lamp:
                w.panel(w.length*(i+.5)/n, 25.6, 1.35, .95, ROOM if lamp else PANE, .05)
    # Louvred ventilator on the south end of the ridge.
    m.box(1.5, 2.6, 30.4, 1.35, 1.35, 1.95, metal("a4a69c"), bottom=False)
    m.prism([(.65, 1.75), (2.35, 1.75), (2.35, 3.45), (.65, 3.45)], 32.35, 33.05,
            metal("7d837c"), cap=False, roof=[(1.5, 2.6)]*4)
    if m.detail:
        for z in (30.95, 31.4, 31.85):
            m.box(1.5, 2.6, z, 1.43, 1.43, .12, IRON, bottom=False)
    # Chimneys and curbs at surveyed positions. Shapes are simplified.
    for x, y, w, d, top, tint in ((19.0, -29.4, 1.2, 1.9, 26.35, TERRA), (-.4, -32.7, 1.6, 1.5, 26.4, ROOF),
                                  (-11.1, -24.3, 1.3, .9, 26.7, COPING), (-13.2, 3.7, 1.5, 1.3, 26.5, COPING),
                                  (16.5, 4.2, 1.5, 1.6, 26.25, COPING), (-13.7, -.2, 1.0, 2.6, 25.6, ROOF)):
        m.box(x, y, BED, w, d, top-BED, tint, bottom=False)
        if m.detail:
            m.box(x, y, top-.22, w+.18, d+.18, .18, STONE)
    if m.detail:
        for x, y in ((13.2, -22.2), (13.3, -19.8), (13.2, -9), (13.3, -3.6), (13.3, 5), (-10.3, -22.5),
                     (-10.3, -9), (-10.2, 5.5), (16.5, 11.5), (25.2, 12.1), (3.9, 13.2)):
            m.column(x, y, BED, .28, 1.65, metal("a4a69c"), 8)


def build(m):
    third = street(m)
    plain(m)
    roof(m)
    for y in (-23.4, -3.13):
        escape(m, third, 18.8-y)
    south = m.wall(OUTLINE[3], OUTLINE[4])
    for y in (-23.6, 2.1):
        escape(m, south, y+30.9)
