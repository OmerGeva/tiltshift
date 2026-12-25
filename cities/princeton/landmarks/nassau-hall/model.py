"""Nassau Hall. Local +X runs along the ridge, +Y faces the front lawn."""
from math import cos, sin, pi, tau
from zlib import crc32
from art import (ashlar, metal, shingle, standing_seam, glass, window,
                 leaf, washed, circle, scale, edges)

PLACE = dict(name="Nassau Hall", at=[-74.659323, 40.348716], angle=18.95,
             group="landmark", view=[0, 2, 11, 18.9, 57, 138], detail=60,
             replace=[])

STONE = ashlar("a98a6e")
BASE = ashlar("937963")
TRIM = ashlar("8b6a58")
CREAM = "e6d5a6"
SASH = "d9c59a"
SLATE = shingle("5d656e")
DECK = standing_seam("87909a")
COPPER = "2f4640"
VERDI = metal("5c8d7e")
DOME = standing_seam("625654")
DARK = glass("2c353d")
STEP = "75665d"
IVY = leaf("566b45")

# Roof edges and levels from the lidar fit. Walls sit OVER inside them.
OVER = .7
MX, MY = 27.5, 8.6          # main block, half length and half depth
PX, PY = 7.5, 9.7           # front pavilion
RX, RY, RC = 6.5, 25.6, -.4   # rear wing, its end and its centre line
EX, EY = 29.5, 3.8          # stair bays on the short ends
EAVE, TOP = 10.0, 13.3
FRONT, REAR = 12.9, 12.6
DECKY = 1.4
SOFFIT = 9.52
SLOPE = (TOP-EAVE)/(MY+OVER-DECKY)


def outline(o):
    return [(-MX-o, -MY-o), (RC-RX-o, -MY-o), (RC-RX-o, -RY-o),
            (RC+RX+o, -RY-o), (RC+RX+o, -MY-o), (MX+o, -MY-o),
            (MX+o, -EY-o), (EX+o, -EY-o), (EX+o, EY+o), (MX+o, EY+o),
            (MX+o, MY+o), (PX+o, MY+o), (PX+o, PY+o), (-PX-o, PY+o),
            (-PX-o, MY+o), (-MX-o, MY+o), (-MX-o, EY+o), (-EX-o, EY+o),
            (-EX-o, -EY-o), (-MX-o, -EY-o)]


GABLES = (2, 12)


def pick(*key):
    return crc32(repr(key).encode()) % 100


def opening(m, w, s, z, wide, high, key, basement=False):
    """One sash window. The same rooms are lit at both levels of detail."""
    on = pick(*key) < 15 and not basement
    pane = window("6f6248") if on else DARK
    if not m.detail:
        w.panel(s, z, wide, high, pane, .05)
        return
    if basement:
        w.panel(s, z, wide, high, SASH, .04)
        w.panel(s, z+.08, wide-.2, high-.16, pane, .07)
        return
    w.panel(s, z+high-.02, wide+.34, .34, TRIM, .04)
    w.panel(s, z-.05, wide+.04, high+.05, SASH, .05)
    w.panel(s, z+.08, wide-.22, high-.18, pane, .08)
    w.panel(s, z+high*.5-.04, wide-.2, .09, SASH, .11)
    w.panel(s, z+.08, .07, high-.18, SASH, .1)
    w.box(s, z-.19, wide+.26, .22, .15, TRIM, .1)


ROWS = ((2.05, 1.85), (4.95, 1.7), (7.45, 1.45))


def bays(m, w, name, places, wide=1.12):
    for i, s in enumerate(places):
        if name != 12 or i in (0, 3):  # the entrance plinths cover two
            opening(m, w, s, .3, wide*.85, .72, (name, i, "b"), True)
        for f, (z, high) in enumerate(ROWS):
            opening(m, w, s, z, wide, high, (name, i, f))


def ivy(m, w, name, places, pitch):
    """Climbers on the stone piers. They spread below sills and stay off the
    glass, so the stems widen between storeys and end at uneven heights."""
    # Height, then half width as a share of the clear pier and of the bay.
    stops = ((0, .62), (1.05, .8), (1.75, 1.25), (2.1, .84), (3.8, .8),
             (4.4, 1.4), (4.95, .82), (6.55, .78), (7.0, 1.3), (7.45, .7), (8.7, .42))
    clear = (pitch-1.46)/2
    for i, s in enumerate(places):
        p = pick(name, i, "ivy")
        if p > 74:
            continue
        rows = stops[:(6, 8, 9, 11, 10)[p % 5]]
        tone = IVY if p % 2 else leaf("65744a")
        half = [min(clear*k*(.9+.1*(pick(name, i, j) % 3)), pitch/2) for j, (_, k) in enumerate(rows)]
        for (z0, _), (z1, _), h0, h1 in zip(rows, rows[1:], half, half[1:]):
            m.quad(w.pt(s-h0, z0, .035), w.pt(s+h0, z0, .035),
                   w.pt(s+h1, z1, .035), w.pt(s-h1, z1, .035), tone)


def great_window(m, w, s):
    """A tall three-part window below a paneled lunette."""
    z, wide, high = 2.0, 4.3, 7.0
    w.arch(s, z-.15, wide+.8, high+.55, TRIM, .04, 12)
    w.arch(s, z, wide, high, CREAM, .08, 12)
    w.panel(s, z-.95, wide+.3, .95, "b98f79", .07)
    for x, width in ((-1.55, .62), (0, 1.72), (1.55, .62)):
        w.panel(s+x, z+.35, width, 3.95, DARK, .12)
        if m.detail:
            for k in range(1, 6):
                w.panel(s+x, z+.35+k*.658-.025, width, .05, SASH, .14)
    if m.detail:
        for x in (-.43, 0, .43):
            w.panel(s+x, z+.35, .05, 3.95, SASH, .145)
        w.box(s, z+4.42, wide-.1, .16, .15, CREAM, .13)
        w.box(s, z-.02, wide+.4, .26, .16, TRIM, .13)
    w.arch(s, z+4.8, 1.6, .8, DARK, .13, 8)
    if m.detail:
        for a in (.25, .5, .75):
            c, q = cos(pi*a), sin(pi*a)
            m.beam(w.pt(s, z+4.82, .15), w.pt(s+.78*c, z+4.82+.78*q, .15), .03, SASH, 3)


def gable(m, x, wall, edge, half, peak, side, back):
    """Stone tympanum, two roof planes and a raking copper cornice.

    side is +1 for the front, -1 for the rear. The roof meets the main slope
    exactly along both valleys.
    """
    h = half-OVER
    at_wall = EAVE+(peak-EAVE)*OVER/half
    y0 = side*edge
    valley = side*(MY+OVER)
    m_ = 1 if side > 0 else -1

    def tri(a, b, c, t):
        m.tri(a, b, c, t) if m_ > 0 else m.tri(a, c, b, t)

    def quad(a, b, c, d, t):
        tri(a, b, c, t)
        tri(a, c, d, t)
    y = side*wall
    quad((x+h, y, SOFFIT), (x-h, y, SOFFIT), (x-h, y, at_wall), (x+h, y, at_wall), STONE)
    tri((x+h, y, at_wall), (x-h, y, at_wall), (x, y, peak), STONE)
    for s in (-1, 1):
        a, b = (x+s*half, y0), (x, y0)
        roof = [(*a, EAVE), (*b, peak), (x, side*back, peak), (x+s*half, valley, EAVE)]
        face = [(*a, EAVE-.48), (*b, peak-.48), (*b, peak), (*a, EAVE)]
        under = [(*a, EAVE-.48), (x+s*half, y, EAVE-.48), (x, y, peak-.48), (*b, peak-.48)]
        if s < 0:
            roof, face, under = roof[::-1], face[::-1], under[::-1]
        quad(*roof, SLATE)
        quad(*face, COPPER)
        quad(*under, COPPER)
        # Short level returns leave the middle of the pediment open.
        m.box(x+s*(half-1.15), side*(wall+OVER/2), SOFFIT-.1, 2.3, OVER+.04, .5, COPPER, top=VERDI)
        if m.detail:
            m.beam((x+s*half, y0, EAVE), (x, y0, peak), .075, VERDI, 4)
    if m.detail:
        m.beam((x, y0, peak), (x, side*back, peak), .1, metal("8f6250"), 4)


def roof(m):
    mx, my = MX+OVER, MY+OVER
    run = my-DECKY
    lx = mx-run
    e = [(-mx, -my), (mx, -my), (mx, my), (-mx, my)]
    t = [(-lx, -DECKY), (lx, -DECKY), (lx, DECKY), (-lx, DECKY)]
    m.sides(e, EAVE, t, TOP, SLATE)
    m.cap(t, TOP, DECK)
    if m.detail:
        m.edge(t, TOP+.03, .1, metal("8f6250"), 4)
    gable(m, 0, PY, PY+OVER, PX+OVER, FRONT, 1, my-(FRONT-EAVE)/SLOPE)
    gable(m, RC, RY, RY+OVER, RX+OVER, REAR, -1, my-(REAR-EAVE)/SLOPE)
    # Stair bays have low hips that die into the end slopes.
    peak = 10.9
    for s in (-1, 1):
        a = s*(EX+OVER)
        b = s*mx
        n = EY+OVER
        r, q = (s*(EX-.7), 0, peak), (s*(mx-(peak-EAVE)/SLOPE), 0, peak)
        planes = [[(a, -n, EAVE), (a, n, EAVE), r],
                  [(a, n, EAVE), (b, n, EAVE), q, r],
                  [(b, -n, EAVE), (a, -n, EAVE), r, q]]
        for p in planes:
            if s < 0:
                p = p[::-1]
            m.tri(*p[:3], SLATE)
            if len(p) == 4:
                m.tri(p[0], p[2], p[3], SLATE)


def cornice(m):
    wall, eave = outline(0), outline(OVER)
    n = len(wall)
    for i in range(n):
        if i in GABLES:
            continue
        a, b, c, d = wall[i], wall[(i+1) % n], eave[(i+1) % n], eave[i]
        m.quad((*d, SOFFIT), (*c, SOFFIT), (*c, EAVE), (*d, EAVE), COPPER)
        m.quad((*a, SOFFIT), (*b, SOFFIT), (*c, SOFFIT), (*d, SOFFIT), COPPER)
        if not m.detail:
            continue
        w = m.wall(a, b)
        w.panel(w.length/2, 9.17, w.length, .35, COPPER, .12)
        m.beam((*d, EAVE-.05), (*c, EAVE-.05), .09, VERDI, 4)
        k = round(w.length/.62)
        for j in range(k):
            w.panel((j+.5)*w.length/k, 9.34, .2, .16, "50685c", .16)


def entrance(m, w):
    s = w.length/2
    # Rusticated arch around the paneled door.
    w.arch(s, 1.45, 3.5, 4.0, ashlar("bda27f"), .16, 12)
    w.arch(s, 1.45, 2.3, 3.35, SASH, .2, 12)
    w.panel(s, 1.45, 1.96, 2.35, "4c515c", .24)
    w.arch(s, 3.88, 1.9, .76, window("7d6b48"), .24, 8)
    # Balcony and tall arched window above.
    w.box(s, 5.78, 3.9, 1.1, .24, TRIM, .5)
    w.arch(s, 6.05, 2.95, 4.35, ashlar("bda27f"), .1, 12)
    w.arch(s, 6.15, 1.95, 3.75, SASH, .14, 12)
    w.arch(s, 6.3, 1.65, 3.45, DARK, .18, 10)
    if m.detail:
        w.panel(s, 1.45, .06, 2.35, "2f343d", .26)
        for x in (-.49, .49):
            for z in (1.7, 2.75):
                w.panel(s+x, z, .62, .85, "5d6370", .27)
        for i in range(9):
            w.box(s-1.72+i*.43, 6.02, .13, .13, .62, TRIM, .92)
        w.box(s, 6.62, 3.9, .24, .16, TRIM, .92)
        for x in (-1.6, 1.6):
            w.box(s+x, 5.2, .32, .7, .58, TRIM, .4)
        for z in (7.05, 7.8, 8.55):
            w.panel(s, z, 1.65, .06, SASH, .21)
        for x in (-.28, .28):
            w.panel(s+x, 6.3, .05, 3.0, SASH, .21)
        for x in (-2.15, 2.15):
            w.box(s+x, 3.0, .3, .3, .62, washed("d9b36e"), .35)
            m.light(*w.pt(s+x, 3.3, .8), 3.2, "ffbf84")
    # Steps between two plain granite plinths. The bronze animals are omitted.
    for i in range(8):
        w.box(s, -.4, 4.2, 3.6-i*.4, .4+(i+1)*.18, STEP, (3.6-i*.4)/2)
    for x in (-2.85, 2.85):
        w.box(s+x, -.4, 1.5, 3.9, 1.85, "655a55", 1.95)


def octagon(r):
    return circle(0, -.2, r, 8, pi/8)


def cupola(m):
    """Stepped octagon, open belfry with four dials, ribbed dome and lantern."""
    def drum(r, z, top, tint=CREAM, r2=None, cap=None):
        m.prism(octagon(r), z, top, tint, cap, octagon(r2) if r2 else None)
    drum(3.75, 11.7, 14.2)
    drum(3.55, 14.2, 15.0)
    drum(3.3, 15.0, 16.0)
    drum(3.12, 16.0, 17.1)
    drum(3.3, 17.1, 17.32, metal("6c6a68"))
    # Eight arched bays around the bell.
    r0, z0, z1 = 2.62, 17.32, 22.35
    ring = octagon(r0)
    for i, (a, b) in enumerate(edges(ring)):
        w = m.wall(a, b)
        c, k = w.length/2, .58
        spring = 20.35
        for s in (k/2-.08, w.length-k/2+.08):
            w.box(s, z0, k-.1, .5, spring-z0, CREAM, -.25)
        w.panel(c, z0, w.length-2*k+.2, .5, CREAM, 0)
        # Spandrel around the open arch, then the wall above it.
        half = c-k+.08
        n = 6 if m.detail else 3
        for side in (0, -.45):
            for j in range(n):
                t, u = pi*j/n, pi*(j+1)/n
                p = [(c+half*cos(t), spring+half*sin(t)), (c+half*cos(u), spring+half*sin(u))]
                q = [w.pt(p[1][0], p[1][1], side), w.pt(p[0][0], p[0][1], side),
                     w.pt(p[0][0], 21.3, side), w.pt(p[1][0], 21.3, side)]
                m.quad(*(q if side == 0 else q[::-1]), CREAM)
        for s in (c-half, w.length):
            u = s-(c-half)
            ends = (w.pt(u, spring, 0), w.pt(s, spring, 0), w.pt(s, 21.3, 0), w.pt(u, 21.3, 0))
            m.quad(*ends, CREAM)
            back = (w.pt(s, spring, -.45), w.pt(u, spring, -.45), w.pt(u, 21.3, -.45), w.pt(s, 21.3, -.45))
            m.quad(*back, CREAM)
        w.panel(c, 21.3, w.length, z1-21.3, CREAM, 0)
        # Columns stand on the eight corners.
        x, y = scale([a], 1.07, 0, -.2*-.07)[0]
        m.column(x, y, z0, .3, z1-z0-.5, CREAM, 10 if m.detail else 6, .26, False)
        m.column(x, y, z1-.5, .28, .5, "cdb782", 8 if m.detail else 4, .42, False)
        # Dials face the four sides of the building.
        if i % 2:
            if m.detail:
                w.clock(c, 21.45, .82, .5, "242b32", "efe3bd", 10, 9)
                p = [w.pt(c+1.0*cos(tau*j/16), 21.45+1.0*sin(tau*j/16), .46) for j in range(16)]
                for j in range(16):
                    m.tri(w.pt(c, 21.45, .46), p[j], p[(j+1) % 16], "f1ead6")
                for j in range(4):
                    o = tau*j/4
                    m.beam(w.pt(c+.95*cos(o), 21.45+.95*sin(o), .46),
                           w.pt(c+1.22*cos(o), 21.45+1.22*sin(o), .46), .11, "f1ead6", 4)
            else:
                for r, t, o in ((1.0, "f1ead6", .44), (.82, "242b32", .5)):
                    p = [w.pt(c+r*cos(tau*j/8), 21.45+r*sin(tau*j/8), o) for j in range(8)]
                    for j in range(1, 7):
                        m.tri(p[0], p[j], p[j+1], t)
    m.cap(octagon(2.6), z0+.02, "7d776a")
    if m.detail:
        m.lathe(0, -.2, [(.62, 18.2), (.5, 18.45), (.36, 19.0), (.3, 19.25), (0, 19.4)], metal("574a35"), 10)
        m.beam((-2.2, -.2, 19.5), (2.2, -.2, 19.5), .09, "4a4236", 4)
    drum(2.86, 22.35, 23.35)
    m.cap(octagon(2.86)[::-1], 22.35, CREAM)
    drum(2.95, 23.35, 23.7, CREAM, 3.3)
    drum(3.38, 23.7, 23.95)
    if m.detail:
        for w in m.walls(octagon(2.98)):
            w.row(9, 23.36, .18, .11, "bda978", .1, .14)
    drum(2.72, 23.95, 24.7)
    # The dome follows the 24.5 to 27.7 m returns, the ball the 33.2 m return.
    prof = [(2.68, 24.7), (2.6, 25.35), (2.38, 26.05), (2.02, 26.75), (1.58, 27.3), (1.3, 27.6)]
    for (a, za), (b, zb) in zip(prof, prof[1:]):
        m.sides(octagon(a), za, octagon(b), zb, DOME)
    if m.detail:
        for i in range(8):
            m.rail([(*octagon(r+.03)[i], z) for r, z in prof], .075, metal("4d3d39"), 4)
    drum(1.36, 27.6, 27.95, DOME)
    for x, y in octagon(1.05):
        m.column(x, y, 27.95, .19, 1.75, metal("5b4842"), 6 if m.detail else 4, cap=False)
    m.cap(octagon(1.2)[::-1], 29.5, metal("4d3d39"))
    drum(1.2, 29.5, 29.95, metal("5b4842"))
    drum(1.38, 29.95, 30.12, metal("5b4842"))
    cap = [(1.12, 30.12), (1.02, 30.6), (.72, 31.05), (.32, 31.35), (.17, 31.9)]
    for (a, za), (b, zb) in zip(cap, cap[1:]):
        m.sides(octagon(a), za, octagon(b), zb, DOME)
    m.column(0, -.2, 31.85, .4, .35, metal("4d3d39"), 8)
    m.ellipsoid(0, -.2, 32.78, .42, .42, .42, metal("8a5a42"), 10, 6)
    m.beam((0, -.2, 33.1), (0, -.2, 34.7), .045, metal("8a6f45"), 4)
    if m.detail:
        m.ellipsoid(0, -.2, 34.2, .15, .15, .15, metal("d3a84e"), 6, 4)


def chimney(m, x, y, z, top, w=1.15, d=.95):
    m.box(x, y, z, w, d, top-z, CREAM, top="4c4640")
    if m.detail:
        m.box(x, y, top-.42, w+.24, d+.24, .22, CREAM)


def build(m):
    ring = outline(0)
    m.sides(ring, 1.35, ring, SOFFIT, STONE)
    foot = outline(.1)
    m.prism(foot, -.7, 1.35, BASE, cap=False)
    for a, b, c, d in zip(foot, foot[1:]+foot[:1], ring[1:]+ring[:1], ring):
        m.quad((*a, 1.35), (*b, 1.35), (*c, 1.35), (*d, 1.35), TRIM)
    roof(m)
    cornice(m)

    n = len(ring)
    walls = [m.wall(foot[i], foot[(i+1) % n]) for i in range(n)]
    # Nine bays on each long wing, front and rear.
    for i in (0, 4, 10, 14):
        w = walls[i]
        pitch = w.length/9
        bays(m, w, i, [(j+.5)*pitch for j in range(9)])
        ivy(m, w, i, [j*pitch for j in range(1, 9)], pitch)
    # Two bays each side of the entrance.
    w = walls[12]
    c = w.length/2
    bays(m, w, 12, [c-6.05, c-3.25, c+3.25, c+6.05])
    ivy(m, w, 12, [c-4.65, c+4.65], 2.8)
    entrance(m, w)
    # The Faculty Room wing.
    for i in (1, 3):
        w = walls[i]
        for t in (.31, .69):
            great_window(m, w, w.length*t)
        if m.detail:
            for t, width in ((.075, 2.0), (.5, 1.15), (.925, 2.0)):
                w.panel(w.length*t, 0, width, 8.7, IVY, .035)
    w = walls[2]
    great_window(m, w, w.length/2)
    for x in (-4.3, 0, 4.3):
        opening(m, w, w.length/2+x, .2, 1.3, .65, ("rear", x), True)
    if m.detail:
        for x in (-4.6, 4.6):
            w.panel(w.length/2+x, 1.0, 3.3, 7.7, IVY, .035)
    # Short ends, with an arched door in each stair bay.
    for i in (5, 9, 15, 19):
        w = walls[i]
        bays(m, w, i, [w.length/2])
    for i in (7, 17):
        w = walls[i]
        c = w.length/2
        w.arch(c, 0, 2.3, 3.5, TRIM, .05, 8)
        w.arch(c, 0, 1.6, 3.05, DARK, .09, 8)
        for f, (z, high) in enumerate(ROWS[1:]):
            opening(m, w, c, z, 1.12, high, (i, f))

    cupola(m)
    for s in (-1, 1):
        chimney(m, s*4.7, 4.2, 11.0, 15.0)
        chimney(m, RC+s*2.7, -24.6, 10.8, 13.6)
    if m.detail:
        # Walkway rail and flagpole on the front ridge.
        for s in (-.55, .55):
            for z in (FRONT+.55, FRONT+1.05):
                m.beam((s, 4.2, z), (s, 9.9, z), .03, "d9d2bd", 3)
            for y in (4.2, 6.1, 8.0, 9.9):
                m.beam((s, y, FRONT-.25), (s, y, FRONT+1.05), .03, "d9d2bd", 3)
        m.beam((0, 9.2, FRONT), (0, 9.2, FRONT+7), .06, "dddcd6", 5)
