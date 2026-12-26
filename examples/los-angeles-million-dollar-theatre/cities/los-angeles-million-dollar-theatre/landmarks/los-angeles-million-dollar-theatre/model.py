"""Million Dollar Theatre, 307 South Broadway, Los Angeles.

Local -Y faces Broadway and +X faces Third Street. Zero is the Broadway
sidewalk. Volumes follow USGS lidar. The ornament is an original, simplified
rhythm of shells, spirals and scallops without lettering or copied artwork.
"""
from math import cos, sin, pi, tau, hypot
from art import ashlar, brick, ceramic, clay, glass, lit, metal, rectangle, warm, washed, window

PLACE = dict(
    name="Million Dollar Theatre",
    at=[-118.24831063, 34.05085188],
    angle=52.4,
    group="attraction",
    view=[2, 20, 21, 18.75, 60, -82],
    detail=80,
    replace=[[(-19.0, 0), (17.5, 0), (17.5, 59.3), (-13.4, 59.3), (-13.4, 47.6),
              (-16.3, 47.6), (-16.3, 24.6), (-18.9, 24.6)]],
    lot=dict(ground=[(-19.1, -1.2), (18.6, -1.2), (18.6, 59.4), (-13.5, 59.4), (-13.5, 47.7),
                     (-16.4, 47.7), (-16.4, 24.7), (-19.1, 24.7)], surface="plaza"),
)

TERRA = ashlar("d5c2a8")
TRIM = "e2d1b7"
SHADE = "b7a286"
CROWN = washed("dfc7a0")
BRICK = brick("bda581")
PALE = "cfc3ae"
RED = clay("9c4f39")
ROOF = "918d86"
RED_ROOF = "8c4338"
STAGE_ROOF = "85443a"
IRON = metal("34363a")
PANE = glass("40505c")
VOID = "3b3733"
TILE = ceramic("8f9c74")
SIGN = lit("f3ead6")
LAMP = "ffc98a"

BASE, SHAFT = 14.8, 42.7      # balcony over floor 3, start of the terracotta crown
DECK, TOP = 46.7, 47.65       # roof and parapet
STOREY = (SHAFT-BASE)/8
CX = -.75                     # facade centre
GROUPS = ((-14.6, 3), (-8.45, 3), (0, 6), (8.45, 3), (14.6, 3))


def hashed(*v):
    n = 2166136261
    for k in v:
        n = ((n ^ (k+101))*16777619) & 0xffffffff
        n ^= n >> 13
    return (n*1540483477 & 0xffffffff) >> 12


def pane(face, floor, i):
    """Most rooms are dark. The same rooms are lit at both scales."""
    n = hashed(face, floor, i)
    return window(("d9b27c", "e6c08c", "c9a878")[n % 3]) if n % 100 < 15 else None


def windows(m, w, face, floor, s, n, z, wide=1.28, tall=1.95, pitch=1.72, sill=True, out=.05):
    """A group of sash windows. Dark panes merge into one quad far away."""
    left = s-(n-1)*pitch/2
    if m.detail:
        for i in range(n):
            x, light = left+i*pitch, pane(face, floor, i+int(s*10))
            w.panel(x, z, wide, tall, light or PANE, out)
            w.panel(x, z+tall*.49, wide, .09, IRON, out+.03)
            if sill:
                w.panel(x, z-.17, wide+.22, .17, TRIM, out+.05)
    else:
        w.panel(s, z, (n-1)*pitch+wide, tall, glass("5a5e60"), out)
        for i in range(n):
            light = pane(face, floor, i+int(s*10))
            if light:
                w.panel(left+i*pitch, z, wide, tall, light, out+.12)


def plate(m, w, points, back, front, tint):
    """Extrude a star-shaped outline, given as (along, up) counterclockwise."""
    cs = sum(p[0] for p in points)/len(points)
    cz = sum(p[1] for p in points)/len(points)
    c = w.pt(cs, cz, front)
    for (a, b), (d, e) in zip(points, points[1:]+points[:1]):
        m.tri(c, w.pt(a, b, front), w.pt(d, e, front), tint)
        m.quad(w.pt(a, b, back), w.pt(d, e, back), w.pt(d, e, front), w.pt(a, b, front), tint)


def hoop(m, w, s, z, r0, r1, back, front, tint, n=16, inside=True):
    """A raised half ring over an arch."""
    for i in range(n):
        a, b = pi*i/n, pi*(i+1)/n
        p = lambda r, t, out: w.pt(s+r*cos(t), z+r*sin(t), out)
        m.quad(p(r0, a, front), p(r1, a, front), p(r1, b, front), p(r0, b, front), tint)
        m.quad(p(r1, a, back), p(r1, b, back), p(r1, b, front), p(r1, a, front), tint)
        if inside:
            m.quad(p(r0, a, front), p(r0, b, front), p(r0, b, back), p(r0, a, back), tint)


def arcade(m, w, s0, s1, top, holes, tint, depth=.65, fill=None, bottom=0):
    """A pierced wall. Each hole is (centre, radius, springing height)."""
    n = 12 if m.detail else 6
    x = s0
    for k, (s, r, spring) in enumerate(holes):
        m.quad(w.pt(x, bottom), w.pt(s-r, bottom), w.pt(s-r, top), w.pt(x, top), tint)
        curve = [(s-r*cos(pi*i/n), spring+r*sin(pi*i/n)) for i in range(n+1)]
        for (a, b), (c, d) in zip(curve, curve[1:]):
            m.quad(w.pt(a, b), w.pt(c, d), w.pt(c, top), w.pt(a, top), tint)
            m.quad(w.pt(a, b), w.pt(a, b, -depth), w.pt(c, d, -depth), w.pt(c, d), SHADE)
        m.quad(w.pt(s-r, bottom), w.pt(s-r, bottom, -depth), w.pt(s-r, spring, -depth), w.pt(s-r, spring), SHADE)
        m.quad(w.pt(s+r, bottom, -depth), w.pt(s+r, bottom), w.pt(s+r, spring), w.pt(s+r, spring, -depth), SHADE)
        paint = fill[k] if fill else PANE
        c = w.pt(s, spring, -depth+.04)
        for (a, b), (d, e) in zip(curve, curve[1:]):
            m.tri(c, w.pt(d, e, -depth+.04), w.pt(a, b, -depth+.04), paint)
        w.panel(s, bottom, 2*r, spring-bottom, paint, -depth+.04)
        x = s+r
    m.quad(w.pt(x, bottom), w.pt(s1, bottom), w.pt(s1, top), w.pt(x, top), tint)


def shop(m, w, s, r, spring, k, red=False):
    """Iron storefront in a tall arch, with a red spandrel in two bays."""
    w.box(s, 0, 2*r+.3, .62, 3.95, IRON, .05)
    w.panel(s, .55, 2*r-.5, 2.35, warm("a98a61") if k % 3 == 0 else glass("4c4943"), .4)
    w.box(s, 3.55, 2*r+.55, .95, .42, IRON, .15)
    if red:
        w.box(s, 4.25, 2*r, .3, 3.2, RED, -.35)
        w.panel(s, 4.25, 2*r-1.5, 1.6, PANE, -.16)
        if m.detail:
            hoop(m, w, s, 5.35, r*.62, r*.62+.42, -.2, .1, RED, 10)
            for d in (-r*.74, r*.74):
                m.ellipsoid(*w.xy(s+d, -.08), 6.75, .3, .3, .36, RED, 6, 4)
    if m.detail:
        w.box(s, spring-.12, 2*r, .16, .3, IRON, -.5)
        for d in (-r*.4, r*.4):
            w.box(s+d, 7.45 if red else 4, .15, .14, spring+r*.88-(7.45 if red else 4), IRON, -.5)
        if not red:
            w.box(s, 6.0, 2*r, .14, .14, IRON, -.5)


def figure(m, x, y, z):
    """An anonymous standing form, reduced to a few turned masses."""
    m.column(x, y, z, .3, .16, TRIM, 6)
    m.column(x, y, z+.16, .28, 1.25, TRIM, 6, upper=.2)
    m.ellipsoid(x, y, z+1.6, .32, .27, .42, TRIM, 6, 4)
    m.ellipsoid(x, y, z+2.16, .17, .17, .2, TRIM, 6, 3)


def bracket(m, w, s, z):
    """Tapered head-like bracket below the figures."""
    m.lathe(*w.xy(s, .12), [(.06, z), (.24, z+.35), (.42, z+.95), (.5, z+1.2)], TRIM, 6)


def finial(m, x, y, big=False):
    """Pendant, spiral shaft and urn that break the parapet line."""
    low = 39.9 if big else 41.6
    r = .56 if big else .44
    high = 48.75 if big else 48.35
    n = 8 if m.detail else 5
    m.lathe(x, y, [(.08, low), (r*.9, low+1.1), (r*.62, low+1.7), (r, low+2.4), (r, 43.4)], CROWN, n)
    if m.detail:
        z = 43.4
        for i in range(7):                    # stacked turns read as a spiral
            m.lathe(x, y, [(r*.62, z), (r*.9, z+.24), (r*.62, z+.48)], CROWN, n)
            z += .48
        m.lathe(x, y, [(r*.62, z), (r*1.35, z+.18), (r*1.35, z+.42), (r*.6, z+.6),
                       (r*.95, z+.95), (r*.5, high-.25), (0, high)], CROWN, n)
    else:
        m.lathe(x, y, [(r*.8, 43.4), (r*.8, 46.7), (r*1.3, 47), (r*.8, 47.6), (0, high)], CROWN, n)


def crown(m, w, bays, face, posts):
    """Shell-headed twelfth floor below a tall plain parapet."""
    length = w.length
    m.quad(w.pt(0, SHAFT), w.pt(length, SHAFT), w.pt(length, TOP), w.pt(0, TOP), CROWN)
    w.box(length/2, TOP-.22, length+.3, .4, .22, TRIM, .12)
    for s, n in bays:
        pitch = 1.72
        windows(m, w, face, 12, s, n, 43.55, 1.2, 1.55, pitch, False, .06)
        left = s-(n-1)*pitch/2
        if m.detail:
            for i in range(n):
                hoop(m, w, left+i*pitch, 45.0, .56, .86, .02, .42, TRIM, 6)
            for i in range(n+1):
                m.column(*w.xy(left+(i-.5)*pitch, .2), 43.3, .17, 1.75, TRIM, 6)
        else:
            w.box(s, 45.1, n*pitch, .4, .55, TRIM, .2)
    # The course below steps up and down with the window heads.
    if m.detail:
        n = max(3, round(length/.86))
        step = length/n
        for i in range(n):
            w.box((i+.5)*step, SHAFT+(.14 if i % 2 else -.12), step, .55, .4, CROWN, .22)
    else:
        w.box(length/2, SHAFT, length, .5, .4, CROWN, .22)
    for s, big in posts:
        finial(m, *w.xy(s, .35), big)


def brickface(m, w, bays, face, z0=BASE):
    m.quad(w.pt(0, z0), w.pt(w.length, z0), w.pt(w.length, SHAFT), w.pt(0, SHAFT), BRICK)
    for f in range(8):
        for s, n in bays:
            windows(m, w, face, f+4, s, n, BASE+.75+f*STOREY)


def quoin(m, w, s):
    """Pale corner strip with a gently waving edge."""
    if m.detail:
        for i in range(22):
            w.panel(s, BASE+i*1.268, .78 if i % 2 else 1.06, 1.268, TRIM, .05)
    else:
        w.panel(s, BASE, .92, SHAFT-BASE, TRIM, .05)


def third_floor(m, w, bays, face, statues, skip=()):
    length = w.length
    w.box(length/2, 10.75, length+.2, .62, .42, TRIM, .22)
    for s, n in bays:
        windows(m, w, face, 3, s, n, 11.65, 1.1, 1.75, 1.72, False, .06)
        if m.detail:
            for i in range(n):
                w.box(s+(i-(n-1)/2)*1.72, 13.42, 1.45, .3, .24, TRIM, .12)
            for i in range(n+1):
                w.box(s+(i-n/2)*1.72, 11.5, .3, .3, 1.95, TRIM, .1)
    for s in statues:
        if m.detail:
            bracket(m, w, s, 9.45)
            figure(m, *w.xy(s, .34), 11.17)
        else:
            w.box(s, 9.7, .55, .5, 3.7, TRIM, .2)


def portal(m, w, s):
    """Great scalloped arch over the Broadway marquee."""
    n = 18 if m.detail else 8
    # curved gable breaks the string course
    gable = [(s-5.1, 9.6), (s+5.1, 9.6), (s+5.1, 10.9), (s+3.9, 11.05), (s+2.5, 11.75), (s+1.1, 12.35),
             (s, 12.5), (s-1.1, 12.35), (s-2.5, 11.75), (s-3.9, 11.05), (s-5.1, 10.9)]
    plate(m, w, gable, 0, .62, TERRA)
    hoop(m, w, s, 6.2, 3.18, 4.25, 0, .66, TRIM, n)
    hoop(m, w, s, 6.2, 2.45, 3.2, -.6, .2, SHADE, n)
    hoop(m, w, s, 6.0, 1.2, 1.65, -.6, .3, TRIM, 10 if m.detail else 5)
    if m.detail:
        for i in range(13):                   # scallops
            a = pi*(i+.5)/13
            m.ellipsoid(*w.xy(s+4.02*cos(a), .68), 6.2+4.02*sin(a), .46, .27, .46, TRIM, 6, 4)
        for i in range(9):                    # radiating fan
            a = pi*(i+.5)/9
            m.beam(w.pt(s+1.65*cos(a), 6.1+1.65*sin(a), -.25), w.pt(s+2.55*cos(a), 6.15+2.55*sin(a), -.1), .2, TRIM, 5)
        rim = gable[3:10]
        for a, b in zip(rim, rim[1:]):
            m.beam(w.pt(*a, .66), w.pt(*b, .66), .16, TRIM, 5)
        w.box(s, 10.0, .85, .7, 1.75, TRIM, .72)
    for d in (-4.85, 4.85):
        x, y = w.xy(s+d, .5)
        k = 8 if m.detail else 5
        m.lathe(x, y, [(.15, 5.1), (.72, 5.9), (.72, 9.3), (.95, 9.6), (.8, 10.4), (1.0, 11.0), (1.0, 11.4)], TRIM, k)
        m.cap([(x+cos(tau*i/k), y+sin(tau*i/k)) for i in range(k)], 11.4, TRIM)


def marquee(m, x):
    """Rounded canopy with blank white panels."""
    def outline(e):
        n = 6 if m.detail else 3
        corner = lambda cx, a0: [(cx+(1.5+e)*cos(a0+i*pi/2/n), -1.9+(1.5+e)*sin(a0+i*pi/2/n)) for i in range(n+1)]
        return [(x-4.75-e, .1)] + corner(x-3.25, pi) + corner(x+3.25, -pi/2) + [(x+4.75+e, .1)]
    m.prism(outline(.13), 2.72, 3.04, IRON, bottom=True)
    m.prism(outline(0), 3.04, 4.42, SIGN, cap=False)
    m.prism(outline(.1), 4.42, 4.62, IRON)
    m.box(x, -3.44, 4.3, 5.4, .14, .52, IRON)
    m.quad((x-4.2, -.2, 2.7), (x-4.2, -2.9, 2.7), (x+4.2, -2.9, 2.7), (x+4.2, -.2, 2.7), lit("ffd9a0"))
    if m.detail:
        for z in (3.38, 3.72, 4.06):          # empty letter tracks
            m.box(x, -3.42, z, 6.4, .03, .035, "8c8779")
        for d in (-3.9, 3.9):
            m.beam((x+d, -2.2, 4.6), (x+d*1.12, -.4, 6.0), .05, IRON, 4)
    m.light(x, -2.0, 2.4, 8, LAMP)


def ring_wall(m, ring, z0, z1, paints):
    for (a, b), paint in zip(zip(ring, ring[1:]+ring[:1]), paints):
        if paint:
            m.quad((*a, z0), (*b, z0), (*b, z1), (*a, z1), paint)


def inset(ring, d):
    """Move each edge of a counterclockwise outline inward."""
    out = []
    for i, (x, y) in enumerate(ring):
        (a, b), (c, e) = ring[i-1], ring[(i+1) % len(ring)]
        l1, l2 = hypot(x-a, y-b), hypot(c-x, e-y)
        n1, n2 = (-(y-b)/l1, (x-a)/l1), (-(e-y)/l2, (c-x)/l2)
        k = d/(1+n1[0]*n2[0]+n1[1]*n2[1])
        out.append((x+(n1[0]+n2[0])*k, y+(n1[1]+n2[1])*k))
    return out


def roofed(m, ring, deck, top, tint, parapet=TRIM, width=.4):
    inner = inset(ring, width)
    m.cap(ring, top, parapet, [inner[::-1]])
    ring_wall(m, inner[::-1], deck, top, [parapet]*len(ring))
    m.cap(inner, deck, tint)


def tower(m):
    south, north, front = -18.75, 17.05, .35
    shaft = [(south, front), (north, front), (north, 12.0), (8.0, 12.0), (8.0, 15.6),
             (-7.5, 15.6), (-11, 18.2), (south, 18.2)]
    # Base: pierced arcades on both streets
    b = m.wall((-19, 0), (17.5, 0))
    mid = b.length/2
    shops = [(mid+s, 2.3, 7.85) for s in (-14.6, -8.45)] + [(mid, 2.45, 6.2)] + \
            [(mid+s, 2.3, 7.85) for s in (8.45, 14.6)]
    arcade(m, b, 0, b.length, 10.8, shops, TERRA,
           fill=[PANE, PANE, "8f8069", PANE, PANE])
    for k, (s, r, spring) in enumerate(shops):
        if k != 2:
            shop(m, b, s, r, spring, k+1, k < 2)
        if m.detail and k != 2:
            hoop(m, b, s, spring, r, r+.35, 0, .12, TRIM, 12, False)
    b.box(mid, 0, 9.3, .3, 3.4, IRON, .05)
    b.panel(mid, .1, 8.5, 2.55, glass("35302b"), .24)
    for d in (-2.9, -1.0, 1.0, 2.9):
        b.panel(mid+d, .2, 1.2, 2.2, warm("b58a55"), .28)
    portal(m, b, mid)
    marquee(m, CX)
    ring_wall(m, [(-19, 0), (17.5, 0), (17.5, 21.2), (-19, 21.2)], 10.8, BASE, [TERRA, TERRA, None, None])
    third_floor(m, b, [(mid+s, n) for s, n in GROUPS], 1,
                [mid+s for s in (-17.6, -11.55, 11.55, 17.6)])
    # south party wall and the hidden core behind the pierced base
    m.quad((-19, 24.6, 0), (-19, 0, 0), (-19, 0, BASE), (-19, 24.6, BASE), PALE)

    e = m.wall((17.5, 0), (17.5, 21.2))
    bays = [(3.55, 3), (8.95, 3)]
    arcade(m, e, 0, 21.2, 10.8, [(3.55, 2.0, 7.85), (8.95, 2.0, 7.85), (16.3, 1.35, 5.6)], TERRA,
           fill=[PANE, PANE, VOID])
    for k, (s, n) in enumerate(bays):
        shop(m, e, s, 2.0, 7.85, k+3)
        if m.detail:
            hoop(m, e, s, 7.85, 2.0, 2.35, 0, .12, TRIM, 12, False)
    third_floor(m, e, bays, 2, [.8, 6.25, 11.7])
    entry(m, e, 16.3)

    # projecting balcony at the fourth floor
    for (x, y, w, d) in ((-.75, -.2, 37.3, 1.3), (17.45, 5.6, 1.35, 11.9)):
        m.box(x, y, BASE-.32, w, d, .32, TRIM)
    if m.detail:
        path = [(-19.3, -.75), (18.0, -.75), (18.0, 11.4)]
        for (a, c), (d, f) in zip(path, path[1:]):
            m.beam((a, c, BASE+.95), (d, f, BASE+.95), .045, IRON, 4)
            n = round(hypot(d-a, f-c)/.62)
            for i in range(n+1):
                m.wire((a+(d-a)*i/n, c+(f-c)*i/n, BASE), (a+(d-a)*i/n, c+(f-c)*i/n, BASE+.95), .022, IRON)

    # Brick shaft, windows and terracotta crown
    f = m.wall((south, front), (north, front))
    fm = CX-south
    brickface(m, f, [(fm+s, n) for s, n in GROUPS], 1)
    crown(m, f, [(fm+s, n) for s, n in GROUPS], 1,
          [(fm+s, abs(s) < 6) for s in (-17.65, -11.55, -5.6, 5.6, 11.55, 17.65)])
    r = m.wall((north, front), (north, 12.0))
    brickface(m, r, [(3.2, 3), (8.6, 3)], 2)
    crown(m, r, [(3.2, 3), (8.6, 3)], 2, [(.35, False), (5.9, False), (10.9, False)])
    l = m.wall((south, 5.6), (south, front))
    brickface(m, l, [], 3)
    crown(m, l, [(2.6, 2)], 3, [(.35, False), (4.9, False)])
    for w, s in ((f, .5), (f, f.length-.5), (r, .5), (l, l.length-.5)):
        quoin(m, w, s)
    # shield at the centre of the parapet, left blank
    x, y = f.xy(fm, .3)
    m.ellipsoid(x, y, 46.95, 1.15, .32, 1.5, TRIM, 12 if m.detail else 6, 6 if m.detail else 4)
    if m.detail:
        m.ellipsoid(x, y-.22, 46.95, .72, .28, 1.0, CROWN, 10, 5)

    # Painted party and court walls
    paints = [None, None, None, None, PALE, PALE, PALE, None]
    ring_wall(m, shaft, 14, TOP, paints)
    s = m.wall((south, 18.2), (south, 5.6))
    m.quad(s.pt(0, BASE), s.pt(s.length, BASE), s.pt(s.length, TOP), s.pt(0, TOP), BRICK)
    for floor in range(8):
        if BASE+.75+floor*STOREY < 29.6:       # the neighbor covers these floors
            continue
        z = BASE+.75+floor*STOREY
        windows(m, s, 3, floor+4, 10.4, 1, z)
        windows(m, s, 3, floor+4, 6.1, 2, z, pitch=2.4)
        windows(m, l, 3, floor+4, 2.6, 1, z)
    c = m.wall((8.0, 15.6), (-7.5, 15.6))
    d = m.wall((-11, 18.2), (south, 18.2))
    for floor in range(9):
        z = BASE+.75+floor*STOREY
        if z < 17:
            continue
        for g, x in enumerate((3.0, 7.2, 11.4)):
            windows(m, c, 4, floor+4, x+.3, 2, z, pitch=1.62, sill=False)
        windows(m, c, 4, floor+4, .8, 1, z, wide=.95, sill=False)
        windows(m, d, 5, floor+4, 3.9, 3, z, pitch=2.0, sill=False)
    # Old painted sign field, with no wording
    red = "8d5145"
    c.panel(c.length/2+.6, 45.75, c.length-1.2, .95, red, .06)
    m.quad((-7.5, 15.66, 45.75), (-11, 18.26, 45.75), (-11, 18.26, 46.7), (-7.5, 15.66, 46.7), red)
    d.panel(d.length/2, 45.75, d.length, .95, red, .06)
    roofed(m, shaft, DECK, TOP, ROOF)

    # Rooftop equipment located from lidar returns
    m.box(-14.1, 10.2, DECK, 4.7, 3.5, 2.97, "aaa59a", top="c3c0b8")
    for x, y, w, d, h in ((1.2, 9.6, 2.3, 2.6, 1.95), (5.3, 10.3, 1.7, 2.4, 2.3), (11.2, 6.7, 3.3, 1.8, 2.0)):
        m.box(x, y, DECK, w, d, h, metal("9ca1a2"))
    if m.detail:
        for i in range(12):
            m.box(-10+i*1.75, 4.0+(i % 3)*1.1, DECK, .8, .8, .75, metal("a8abaa"))
        for x in (-7, -4.6, 13.5):
            m.column(x, 10.8, DECK, .16, 1.1, IRON, 6)


def entry(m, w, s):
    """Third Street entrance with a balcony niche stacked above it."""
    n = 14 if m.detail else 6
    hoop(m, w, s, 5.6, 1.35, 2.15, 0, .5, TRIM, n)
    for d in (-1.75, 1.75):
        w.box(s+d, 0, .8, .5, 5.6, TRIM, .25)
    w.panel(s, .1, 2.0, 3.2, warm("a47b4e"), -.55)
    w.box(s, 8.35, 5.4, .95, .5, TRIM, .4)
    w.box(s, 10.7, 7.4, .5, .42, TRIM, .2)
    w.panel(s, 11.2, 2.0, 2.9, VOID, .18)
    hoop(m, w, s, 14.1, 1.0, 1.55, 0, .55, TRIM, n//2)
    # pointed ornamental crest climbs the brick shaft
    plate(m, w, [(s-2.6, 14.8), (s+2.6, 14.8), (s+1.8, 16.0), (s+.9, 16.5), (s, 18.2), (s-.9, 16.5), (s-1.8, 16.0)],
          -.3, .22, TRIM)
    for d in (-2.75, 2.75):
        for z0, z1 in ((5.0, 8.3), (11.1, 15.2)):
            h = z1-z0
            if m.detail:
                m.lathe(*w.xy(s+d, .5), [(.22, z0), (.5, z0+.3), (.3, z0+.7), (.52, z0+h*.36), (.3, z0+h*.5),
                                         (.52, z0+h*.66), (.36, z0+h*.82), (.6, z0+h*.9), (.6, z1)], TRIM, 7)
            else:
                m.column(*w.xy(s+d, .5), z0, .42, h, TRIM, 5)
    if m.detail:
        hoop(m, w, s, 14.1, 1.8, 2.15, 0, .7, TRIM, 10)
        for i in range(7):
            a = pi*(i+.5)/7
            m.ellipsoid(*w.xy(s+1.95*cos(a), .5), 5.6+1.95*sin(a), .28, .28, .28, TRIM, 6, 4)
        w.box(s, 11.12, 2.2, .06, .9, IRON, .8)
        for d in (-1.75, 1.75):
            m.ellipsoid(*w.xy(s+d, .6), 9.6, .55, .35, .75, TRIM, 7, 5)
        m.ellipsoid(*w.xy(s, .55), 9.7, .8, .4, .85, TRIM, 8, 5)
        m.ellipsoid(*w.xy(s, .1), 18.2, .3, .3, .45, TRIM, 6, 4)
    m.light(*w.xy(s, 1.4), 3.2, 5, LAMP)


def campanile(m):
    """Elevator tower with its open balcony stage and shallow ribbed dome."""
    x0, x1, y0, y1 = 7.8, 17.25, 11.55, 20.95
    cx, cy = (x0+x1)/2, (y0+y1)/2
    w, d = x1-x0, y1-y0
    m.box(cx, cy, BASE-1, w, d, 38.2-BASE+1, BRICK, top=False, bottom=False)
    faces = {"n": m.wall((x1, y0), (x1, y1)), "r": m.wall((x1, y1), (x0, y1))}
    for floor in range(1, 6):
        windows(m, faces["n"], 6, floor+4, 4.7, 2, BASE+.75+floor*STOREY, 1.05, 1.8, 1.9)
    for floor in range(1, 7):
        windows(m, faces["r"], 7, floor+4, 2.0, 1, BASE+.75+floor*STOREY, 1.0, 1.7)
        windows(m, faces["r"], 7, floor+5, 7.0, 1, BASE+.75+floor*STOREY, 1.0, 1.7)
    # cornice, tiled stage, cornice
    m.box(cx, cy, 38.0, w+.9, d+.6, .35, TRIM)
    m.box(cx, cy, 38.35, w+1.6, d+1.1, .4, TRIM)
    m.box(cx, cy, 38.75, w-.3, d-.3, 10.6, TERRA, top=False, bottom=False)
    m.box(cx, cy, 49.25, w+.5, d+.4, .5, TRIM)
    m.box(cx, cy, 49.75, w+.1, d, .8, TRIM)
    ring = [(x0+.15, y0+.15), (x1-.15, y0+.15), (x1-.15, y1-.15), (x0+.15, y1-.15)]
    for i, wall in enumerate(m.walls(ring)):
        mid = wall.length/2
        if i in (0, 3):                         # partly hidden by the main crown
            wall.panel(mid, 48.0, 5.8, .8, TILE, .05)
            continue
        for s in (mid-3.1, mid+3.1):
            wall.panel(s, 40.0, 1.55, 6.6, TILE, .05)
        wall.arch(mid, 40.1, 1.7, 4.6, VOID, .06, 10 if m.detail else 5)
        hoop(m, wall, mid, 43.85, .85, 1.3, 0, .45, TRIM, 10 if m.detail else 5)
        wall.box(mid, 39.2, 3.0, 1.5, .35, TRIM, .55)
        plate(m, wall, [(mid-1.9, 45.5), (mid+1.9, 45.5), (mid, 47.0)], 0, .4, TRIM)
        for s in (mid-1.7, mid+1.7, mid-4.3, mid+4.3):
            wall.box(s, 39.0, .55, .5, 7.4, TRIM, .2)
        m.lathe(*wall.xy(mid, .3), [(.1, 36.3), (.75, 37.6), (1.0, 38.1)], TRIM, 7)
        if m.detail:
            wall.box(mid, 39.55, 2.8, .06, .95, IRON, 1.15)
            for s in (mid-4.0, mid+4.0):        # turned shafts and urns
                x, y = wall.xy(s, .55)
                m.lathe(x, y, [(.2, 40.3), (.42, 40.8), (.27, 41.5), (.42, 42.4), (.27, 43.3), (.42, 44.2),
                               (.3, 45.2), (.52, 46), (.2, 46.8), (0, 47.3)], TRIM, 7)
            c = wall.pt(mid, 48.15, .1)
            for j in range(10):                # round opening in the attic
                p = [wall.pt(mid+.5*cos(tau*q/10), 48.15+.5*sin(tau*q/10), .1) for q in (j, j+1)]
                m.tri(c, *p, VOID)
    n = 16 if m.detail else 8
    ph = pi/n
    m.column(cx, cy, 50.55, 4.75, .35, TRIM, n, phase=ph)
    m.column(cx, cy, 50.9, 4.35, 1.2, TERRA, n, phase=ph, cap=False)
    m.column(cx, cy, 52.05, 4.6, .3, TRIM, n, phase=ph)
    m.lathe(cx, cy, [(4.2, 52.35), (4.0, 52.7), (3.0, 53.05), (1.6, 53.45), (.8, 53.6), (0, 53.66)], "cdbfa8", n)
    if m.detail:
        for i in range(n):
            a = ph+tau*i/n
            m.beam((cx+4.05*cos(a), cy+4.05*sin(a), 52.7), (cx+.8*cos(a), cy+.8*sin(a), 53.6), .07, TRIM, 4)


def theatre(m):
    """Auditorium and stage behind the Third Street arcade."""
    # low link behind the office floors, and a stair block at its south end
    m.box(-5.4, 20.2, 0, 26.6, 9.2, 17.0, PALE, top="77736c", bottom=False)
    m.box(-13.7, 23.05, 17.0, 9.8, 3.4, 4.1, PALE, top=ROOF, bottom=False)
    # Auditorium. The ridge runs away from Broadway.
    x0, x1, y0, y1, eave, ridge, rx = -16.3, 14.75, 24.6, 47.6, 19.35, 21.75, -.9
    for y, flip in ((y0, False), (y1, True)):
        pts = [(x0, y, 0), (x1, y, 0), (x1, y, eave), (rx, y, ridge), (x0, y, eave)]
        pts = pts[::-1] if flip else pts
        for i in range(1, 4):
            m.tri(pts[0], pts[i], pts[i+1], PALE)
    m.quad((x0, y1, 0), (x0, y0, 0), (x0, y0, eave), (x0, y1, eave), PALE)
    m.quad((x1, y0, eave), (x1, y1, eave), (rx, y1, ridge), (rx, y0, ridge), RED_ROOF)
    m.quad((x0, y1, eave), (x0, y0, eave), (rx, y0, ridge), (rx, y1, ridge), RED_ROOF)
    m.box(15.0, 34.4, 13.5, .55, 26.4, 6.5, BRICK, top=TRIM, bottom=False)
    # branching roof ducts
    for a, b in (((.2, 32.5), (.2, 46.8)), ((.2, 38.6), (-5.2, 32.8)), ((.2, 39.4), (5.6, 34.4)), ((.2, 45.6), (6.5, 45.6))):
        z = lambda p: ridge-abs(p[0]-rx)*.158+.65
        m.beam((*a, z(a)), (*b, z(b)), .5, "71605a", 6 if m.detail else 4)

    # Stagehouse, its taller street-side room and stepped street gable
    stage = [(-13.4, 47.6), (6.0, 47.6), (6.0, 59.2), (-13.4, 59.2)]
    ring_wall(m, stage, 0, 28.0, [brick("9b6b57"), None, PALE, PALE])
    roofed(m, stage, 26.95, 28.0, STAGE_ROOF, "a9917c", .35)
    m.box(9.4, 53.4, 0, 6.8, 11.6, 29.9, brick("9b6b57"), top=STAGE_ROOF, bottom=False)
    g = m.wall((12.8, 47.6), (12.8, 59.2))
    plate(m, g, [(0, 13.5), (11.6, 13.5), (11.6, 29.6), (8.6, 30.4), (5.8, 31.1), (3.0, 30.4), (0, 29.6)], -.05, .35, BRICK)
    # equipment
    for x, y, h in ((-2.6, 51.6, 4.2), (-7.4, 53.2, 1.5)):
        m.box(x, y, 26.95, 1.7, 1.6, h, metal("8f8d88"))
    m.box(9.4, 51.8, 29.9, 2.3, 2.8, .85, metal("b5b8b5"))
    # single tall niche on the gable
    hoop(m, g, 5.8, 23.6, .6, 1.05, .35, .75, TRIM, 8 if m.detail else 4)
    g.panel(5.8, 20.6, 1.2, 3.5, SHADE, .4)
    for d in (-.95, .95):
        g.box(5.8+d, 20.2, .4, .4, 3.5, TRIM, .5)
    m.lathe(*g.xy(5.8, .4), [(.1, 18.6), (.7, 19.6), (.95, 20.2)], TRIM, 7)
    plate(m, g, [(4.7, 24.7), (6.9, 24.7), (5.8, 27.2)], .3, .6, TRIM)

    # Street arcade and its set-back upper gallery
    w = m.wall((17.5, 21.2), (17.5, 59.3))
    pitch = w.length/7
    holes = [((i+.5)*pitch, 1.9, 6.35) for i in range(6)] + [(6.5*pitch, .95, 3.0)]
    arcade(m, w, 0, w.length, 10.3, holes, TERRA, 1.35 if m.detail else .7,
           [TERRA, "8c7962"]+[VOID]*3+["8c7962", IRON])
    m.quad((17.5, 59.3, 0), (12.8, 59.3, 0), (12.8, 59.3, 14), (17.5, 59.3, 14), PALE)
    w.box(w.length/2, 10.3, w.length, .95, .4, TRIM, .2)
    u = m.wall((17.0, 21.2), (17.0, 59.3))
    m.quad(u.pt(0, 10.7), u.pt(u.length, 10.7), u.pt(u.length, 14.7), u.pt(0, 14.7), TERRA)
    m.quad((15.2, 21.0, 14.0), (17.0, 21.0, 14.0), (17.0, 59.3, 14.0), (15.2, 59.3, 14.0), ROOF)
    m.quad((12.8, 47.6, 14.0), (15.2, 47.6, 14.0), (15.2, 59.3, 14.0), (12.8, 59.3, 14.0), ROOF)
    u.box(u.length/2, 14.35, u.length, .5, .4, TRIM, 0)
    # taller return next to the office entrance
    m.box(12.2, 22.9, 0, 8.8, 3.4, 19.5, TERRA, top=ROOF, bottom=False)
    m.box(12.2, 22.9, 19.3, 9.0, 3.6, .3, TRIM)
    for i in range(7):
        s = (i+.5)*pitch
        if i < 6:
            u.panel(s, 11.25, 1.05, 2.2, PANE if hashed(8, i) % 4 else window("d9b27c"), .06)
        if m.detail:
            if i < 6:
                hoop(m, w, s, 6.35, 1.9, 2.22, 0, .1, TRIM, 12, False)
            u.box(s, 11.05, 1.6, .06, .85, IRON, .45)
            for d in (-1.45, 1.45):
                u.box(s+d, 11.2, .75, .16, 2.1, TRIM, .08)
        if i:
            u.box(i*pitch, 10.7, .75, .55, 4.55, TRIM, .2)
            if m.detail:
                bracket(m, w, i*pitch, 9.05)
                m.ellipsoid(*u.xy(i*pitch, .1), 15.4, .38, .3, .3, TRIM, 6, 4)
    first = m.wall((17.5, 21.2), (17.5, 26.6))
    if m.detail:                                # smaller blind arch in the first bay
        first.arch(pitch/2, .1, 2.0, 4.8, SHADE, -1.25, 10)
        hoop(m, first, pitch/2, 3.9, 1.0, 1.3, -1.3, -1.05, TRIM, 10)
    w.box(6.5*pitch, 0, 2.7, .3, .5, TRIM, .15)
    w.box(6.5*pitch, 4.3, 2.7, .4, .4, TRIM, .2)
    for i in (2.5, 4.5):
        m.light(*w.xy(i*pitch, -.4), 3.6, 6, LAMP)


def build(m):
    # inner core closes the building behind each recessed opening
    m.quad((-18.95, 24.6, 14), (-18.95, 21, 14), (-16.3, 21, 14), (-16.3, 24.6, 14), ROOF)
    m.quad((-16.3, 24.6, 0), (-19, 24.6, 0), (-19, 24.6, 14.8), (-16.3, 24.6, 14.8), PALE)
    m.cap([(-19, 0), (17.5, 0), (17.5, 21.2), (-19, 21.2)], BASE-.02, TRIM)
    tower(m)
    campanile(m)
    theatre(m)
    for s in (-17.6, -11.55, 11.55, 17.6):
        m.light(CX+s, -.9, 11.8, 4.5, LAMP)
    # warm uplights along the brick piers, as installed in 2017
    for s in (-17.6, -11.55, -5.6, 5.6, 11.55, 17.6):
        m.light(CX+s, -.5, 16.6, 6.5, LAMP)
        m.light(CX+s, -.6, 41.0, 5, LAMP)
    for y in (.6, 6.3):
        m.light(18.0, y, 16.6, 6, LAMP)
