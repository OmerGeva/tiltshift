"""Berlin Cathedral. Weathered sandstone church with a copper dome, four towers and a deep west portal.

The 98 m height, 73 m width, 90 m length, 33 m dome and 50 m walkway are published. Wall levels,
towers, bays and roofs are rounded estimates judged by eye.
Metres, with the west front on -Y, so +X runs along the front to the south and +Y to the river.
"""
from math import cos, pi, sin, tau
from art import glass, metal, pavers, washed, window

LX, FRONT, BACK = 30, -34, 27
CORNICE = 30
WEST = [(-33.4, -30), (33.4, -30)]
EAST = [(-28.4, 24), (28.4, 24)]
DRUM = 19

PLACE = dict(name="Berlin Cathedral", at=[13.401111, 52.519133], angle=-57.5,
             group="attraction", view=[0, 0, 34, 17.3, 60, 88], detail=60, anchor=[0, 0, 101],
             replace=[[-46, -40.5, 46.5, 36]],
             lot=dict(ground=[-47, -41.5, 47.5, 36.5], surface="plaza"))

STONE = washed("b3a284")
STONE_LIGHT = washed("c4b595")
STONE_DARK = washed("85785f")
SOOT = washed("6f6553")
COPPER = washed("7fb59e")
COPPER_RIB = washed("6aa18b")
COPPER_ROOF = "86b5a2"
BRONZE = washed("5fa18a")
GOLD = metal("e2ad3b")
GUTTER = "8d8a80"
PANE = glass("46555c")
LIT = window("66706c")
DARK = "2f2c28"
MOSAIC = washed("cfae6b")
PAVING = pavers("c4bba9")


def arc(x, z, r, a, b, n):
    return [(x+r*cos(a+(b-a)*i/n), z+r*sin(a+(b-a)*i/n)) for i in range(n+1)]


def disc(m, p, a, tilt, r, tint, n):
    """Round window facing outward at angle a, leaning back by tilt."""
    def at(q):
        u, v = r*cos(q), r*sin(q)
        out = -v*sin(tilt)
        return (p[0]-u*sin(a)+out*cos(a), p[1]+u*cos(a)+out*sin(a), p[2]+v*cos(tilt))
    for i in range(n):
        m.tri(p, at(tau*i/n), at(tau*(i+1)/n), tint)


def pane(*key):
    n = 0
    for k in key:
        n = (n*31+int(round(k))*17+7) % 1009
    return LIT if n % 3 == 0 else PANE


def giant(m, x, y, z, r, h, tint=STONE_LIGHT, n=8):
    if not m.detail:
        m.column(x, y, z, r, h, tint, 4, r*.9, cap=False)
        return
    m.box(x, y, z, 2.4*r, 2.4*r, .6*r, tint, bottom=False)
    m.lathe(x, y, [(1.15*r, z+.6*r), (r, z+r), (.88*r, z+h-2.4*r), (1.3*r, z+h-.4*r)], tint, n)
    m.box(x, y, z+h-.4*r, 2.6*r, 2.6*r, .4*r, tint, top=False)


def gable(m, wall, s, z, w, h, tint, out, back=0):
    m.tri(wall.pt(s-w/2, z, out), wall.pt(s+w/2, z, out), wall.pt(s, z+h, out), tint)
    m.quad(wall.pt(s-w/2, z, back), wall.pt(s-w/2, z, out), wall.pt(s, z+h, out), wall.pt(s, z+h, back), tint)
    m.quad(wall.pt(s, z+h, back), wall.pt(s, z+h, out), wall.pt(s+w/2, z, out), wall.pt(s+w/2, z, back), tint)


def statue(m, x, y, z, h, tint):
    if not m.detail:
        m.column(x, y, z, .24*h, h, tint, 3, 0, cap=False)
        return
    m.lathe(x, y, [(.24*h, z), (.17*h, z+.45*h), (.2*h, z+.7*h), (.07*h, z+.82*h)], tint, 6)
    m.ellipsoid(x, y, z+.9*h, .08*h, .08*h, .1*h, tint, 5, 4)


def bay(m, wall, s, w, key):
    """One bay: open colonnade below, a pedimented window above, giant pilasters at both ends."""
    wall.panel(s, 3, w*.62, 8.6, DARK, .06)
    wall.panel(s, 18.4, 2.3, 4.4, pane(*key), .08)
    if m.detail:
        for t in (-1, 1):
            wall.box(s+t*w*.2, 3, .7, .8, 8.8, STONE_LIGHT, .2)
            wall.box(s+t*1.5, 18, .5, .5, 5.2, STONE_LIGHT, .1)
        wall.box(s, 17.6, 4, .6, .5, STONE_LIGHT, .1)
        wall.arch(s, 23.2, 3.8, 1.6, STONE_LIGHT, .4, 6)
        wall.panel(s, 18.4, .14, 4.4, STONE_LIGHT, .12)
        wall.panel(s, 20.4, 2.3, .14, STONE_LIGHT, .12)


def band(m, wall):
    """Plinth, storey course and the deep main cornice."""
    L = wall.length
    wall.box(L/2, 0, L, .8, 2.6, STONE_DARK, .2, top=STONE)
    wall.box(L/2, 12.6, L, .7, 1.6, STONE_LIGHT, .2, top=STONE)
    wall.box(L/2, 26.2, L, .7, 1.8, STONE, .2)
    wall.box(L/2, 28, L, 1.8, 1.2, STONE_LIGHT, .3, top=COPPER_ROOF)
    if m.detail:
        n = round(L/1.8)
        for i in range(n):
            wall.box(L*(i+.5)/n, 27.3, .55, .8, .7, STONE_LIGHT, .9, top=False)


def body(m):
    ring = [(-LX, FRONT), (LX, FRONT), (LX, BACK), (-LX, BACK)]
    m.prism(ring, 0, 29.2, STONE, cap=False)
    m.cap(ring, 29.2, COPPER_ROOF)
    # Raised copper roofs, and the grey walkway that runs around the dome.
    m.box(0, -2, 29.2, 47, 48, 1.6, GUTTER, bottom=False)
    m.box(0, -2, 30.8, 43, 44, .5, COPPER_ROOF, bottom=False)
    for s in (-1, 1):
        for t in (-1, 1):
            m.box(s*17, -2+t*16.6, 31.3, 6, 5, 1, STONE_DARK, top=PANE, bottom=False)
        slope(m, s)
    for wall, spots in ((m.wall((-26, FRONT), (-16, FRONT)), (5,)), (m.wall((16, FRONT), (26, FRONT)), (5,))):
        band(m, wall)
        for s in spots:
            bay(m, wall, s, 8, (wall.a[0], 4))
        for s in (1.2, 8.8):
            wall.box(s, 14.2, 1.3, .8, 12, STONE_LIGHT, .1, top=False)


def slope(m, s):
    """North and south fronts, with a pediment over a great blind arch."""
    a, b = (s*LX, -s*19.5), (s*LX, s*19.5)
    wall = m.wall(a, b) if s > 0 else m.wall((-LX, 19.5), (-LX, -21.5))
    band(m, wall)
    L = wall.length
    mid = L/2
    wall.box(mid, 14.2, 17, .9, 12, STONE, .1, top=False)
    if s < 0:
        wall.arch(mid, 3, 11.4, 21, STONE_LIGHT, 1.15, 14 if m.detail else 6)
        wall.arch(mid, 3, 9.6, 19.6, STONE_DARK, 1.2, 14 if m.detail else 6)
        wall.arch(mid, 14.8, 7.6, 6.6, PANE, 1.26, 12 if m.detail else 6)
        wall.panel(mid, 3, 4, 7.4, DARK, 1.26)
        for t in (-1, 1):
            x, y = wall.xy(mid+t*7.4, 1.6)
            giant(m, x, y, 2.6, .8, 23.6)
    m.quad(wall.pt(mid-10, 29.2, 1.6), wall.pt(mid, 34, 1.6), wall.pt(mid, 34, -8), wall.pt(mid-10, 29.2, -8), COPPER_ROOF)
    m.quad(wall.pt(mid, 34, 1.6), wall.pt(mid+10, 29.2, 1.6), wall.pt(mid+10, 29.2, -8), wall.pt(mid, 34, -8), COPPER_ROOF)
    m.tri(wall.pt(mid-10, 29.2, 1.6), wall.pt(mid+10, 29.2, 1.6), wall.pt(mid, 34, 1.6), STONE_LIGHT)
    if m.detail:
        m.tri(wall.pt(mid-7.6, 29.7, 1.65), wall.pt(mid+7.6, 29.7, 1.65), wall.pt(mid, 33.2, 1.65), STONE_DARK)
    for t in (-1, 1):
        for k, u in enumerate((11.6, 16.4)):
            c = mid+t*u
            wall.panel(c, 18.4, 2.2, 4.6, pane(s+2, t, k), .08)
            if s < 0:
                wall.arch(c, 4, 2.2, 6.4, pane(s+2, t, k+5), .08, 8 if m.detail else 3)
            if m.detail:
                wall.arch(c, 23.4, 3.4, 1.4, STONE_LIGHT, .4, 5)
                wall.box(c, 17.6, 3.6, .6, .5, STONE_LIGHT, .1)
            wall.box(mid+t*(u+2.4), 14.2, 1.1, .7, 12, STONE_LIGHT, .1, top=False)


def portal(m):
    """Triumphal arch over the west doors, between two piers with giant columns."""
    deep, face = -34.2, -38
    # Three-sided frame around the recess, so the arch really opens.
    for s in (-1, 1):
        m.box(s*12.6, -36.4, 0, 10.4, 5, 28, STONE, bottom=False, top=False)
        m.box(s*12.6, -36.6, 28, 11.6, 6.6, 1.6, STONE_LIGHT, top=STONE_DARK)
        m.box(s*12.6, -38.6, 0, 7.4, 2.6, 5.4, STONE_DARK, top=STONE, bottom=False)
        m.box(s*12.6, -38.7, 26, 7.4, 2.8, 2, STONE_LIGHT, top=False)
        for t in (-1, 1):
            giant(m, s*12.6+t*2.4, -39.1, 5.4, 1, 20.6, SOOT, 10)
        wall = m.wall((s*12.6-1.4, -38.9), (s*12.6+1.4, -38.9))
        wall.panel(1.4, 18.4, 1.6, 3.2, pane(s, 7, 3), .05)
        statue(m, s*12.6, -39.3, 5.4, 3.6, BRONZE)
        # Pavilion with a crown over each pier.
        x = s*12.6
        m.box(x, -35, 29.6, 6, 5.4, 5.6, STONE, bottom=False)
        m.box(x, -35, 35.2, 6.8, 6.2, .7, STONE_LIGHT, top=STONE_DARK)
        m.lathe(x, -35, [(2.7, 35.9), (2.9, 37.4), (1.7, 39.2), (.9, 40.2), (1, 41)], SOOT, 8)
        m.ellipsoid(x, -35, 41.8, .9, .9, 1.1, BRONZE, 7 if m.detail else 4, 5 if m.detail else 3)
        for t in (-1, 1):
            statue(m, x+t*2.6, -38.2, 29.6, 4.6, STONE_DARK)
    n = 16 if m.detail else 8
    spring, r = 16.2, 7.4
    curve = arc(0, spring, r, 0, pi, n)
    top = 28
    for (x0, z0), (x1, z1) in zip(curve, curve[1:]):
        # Front spandrel strip, then the barrel under the arch.
        m.quad((x1, face, z1), (x0, face, z0), (x0, face, top), (x1, face, top), STONE)
        m.quad((x0, face, z0), (x1, face, z1), (x1, deep, z1), (x0, deep, z0), STONE_LIGHT)
    if m.detail:
        ring = arc(0, spring, r+1, 0, pi, n)
        for (x0, z0), (x1, z1), (u0, w0), (u1, w1) in zip(curve, curve[1:], ring, ring[1:]):
            m.quad((x1, face-.25, z1), (x0, face-.25, z0), (u0, face-.25, w0), (u1, face-.25, w1), STONE_LIGHT)
    back = m.wall((-7.4, deep), (7.4, deep))
    back.panel(7.4, 0, 14.8, 24, STONE, .02)
    back.arch(7.4, 16.6, 12.6, 6.3, MOSAIC, .1, n)
    back.box(7.4, 14.6, 14.8, 1, 1.4, STONE_LIGHT, .1)
    for i in range(3):
        back.panel(7.4+4.4*(i-1), 2, 2.4, 6 if i == 1 else 4.6, DARK, .1)
    if m.detail:
        # The mosaic is only suggested by a few plain figures.
        for x, h, tint in ((-3.6, 2.6, "8a5a44"), (-2, 3, "5d6b73"), (0, 4.2, "eadfc4"), (2, 3, "7a4a3e"), (3.6, 2.6, "63705e")):
            back.panel(7.4+x, 16.8, 1, h, washed(tint), .16)
        for i in range(4):
            back.box(7.4+4.4*(i-1.5), 2, .8, .9, 12.4, STONE_LIGHT, .1)
    m.box(0, -36.6, 28, 14, 6.6, 1.6, STONE_LIGHT, top=STONE_DARK)
    m.ellipsoid(0, -38.4, 25.6, 3, .5, 1.6, BRONZE, 10 if m.detail else 5, 5 if m.detail else 3)
    for s in (-1, 1):
        statue(m, s*8.3, -38.6, 17, 4, BRONZE)
    # Attic with two gold inscription fields, Christ in the niche and the group above.
    m.box(0, -35.2, 29.6, 19.4, 3, 5, STONE, top=STONE_DARK, bottom=False)
    m.box(0, -35.6, 29.6, 6.2, 3.6, 9, STONE, bottom=False)
    attic = m.wall((-9.7, -36.7), (9.7, -36.7))
    for s in (-1, 1):
        attic.panel(9.7+s*6.2, 32, 4.2, 1.2, GOLD, .05)
    niche = m.wall((-3.1, -37.4), (3.1, -37.4))
    niche.arch(3.1, 30.4, 3, 6.4, DARK, .04, 10 if m.detail else 4)
    m.box(0, -35.6, 38.6, 7, 4.2, .6, STONE_LIGHT)
    gable(m, m.wall((-3.5, -37.7), (3.5, -37.7)), 3.5, 39.2, 7, 1.8, STONE, 0, -4)
    statue(m, 0, -37.7, 30.6, 5, BRONZE)
    if m.detail:
        for s in (-1, 1):
            m.beam((s*3, -36.4, 39.8), (s*.7, -36.4, 42), .8, BRONZE, 5, .5)
            m.beam((s*1.4, -36.4, 41.4), (s*2.6, -36.4, 43), .25, BRONZE, 4, .1)
    m.ellipsoid(0, -36.4, 41.8, 1, .8, 1.2, BRONZE, 6, 4)
    m.box(0, -36.4, 42.6, .3, .3, 3.2, GOLD)
    m.box(0, -36.4, 44.2, 1.7, .3, .3, GOLD)
    n = 6 if m.detail else 3
    for i in range(n):
        m.box(0, -36.6-(2.2+2.2*(n-i)/n)/2, 2*i/n, 15.6, 2.2+2.2*(n-i)/n, 2/n, STONE_LIGHT, bottom=False)


def west_tower(m, x, y, s):
    """Bell tower: columned base, oculus storey, open belfry and copper dome."""
    m.box(x, y, 0, 15.4, 15.4, 28, STONE, top=False, bottom=False)
    walls = m.walls([(x-7.7, y-7.7), (x+7.7, y-7.7), (x+7.7, y+7.7), (x-7.7, y+7.7)])
    for i, wall in enumerate(walls):
        outward = i == 0 or (i == 1 and s > 0) or (i == 3 and s < 0)
        wall.box(7.7, 26.2, 15.4, .7, 1.8, STONE, .2)
        if not outward:
            continue
        wall.box(7.7, 0, 16.4, 1, 2.6, STONE_DARK, .2, top=STONE)
        for t in (-6.4, -4, 4, 6.4):
            px, py = wall.xy(7.7+t, .35)
            if abs(t) > 5:
                giant(m, px, py, 2.6, .95, 23.6, SOOT)
            else:
                wall.box(7.7+t, 14.2, 1.2, .7, 12, STONE_LIGHT, .1, top=False)
        wall.panel(7.7, 18.4, 2.6, 4.6, pane(i, s, 2), .08)
        # Porch with a pediment.
        px, py = wall.xy(7.7, .9)
        wall.box(7.7, 11.4, 9.4, 2.4, 1.6, STONE_LIGHT, .1)
        gable(m, wall, 7.7, 13, 9.8, 2.4, STONE_LIGHT, 2.6)
        wall.panel(7.7, 2.6, 5, 8.6, DARK, .06)
        for t in (-3.8, 3.8):
            wall.box(7.7+t, 0, 1.7, 2, 11.4, STONE, .1, top=False)
        if m.detail:
            wall.arch(7.7, 23.4, 4.2, 1.7, STONE_LIGHT, .4, 6)
            wall.box(7.7, 17.6, 4.4, .6, .5, STONE_LIGHT, .1)
            wall.panel(7.7, 18.4, .14, 4.6, STONE_LIGHT, .12)
            wall.panel(7.7, 20.4, 2.6, .14, STONE_LIGHT, .12)
            for k in range(8):
                wall.box(15.4*(k+.5)/8, 27.3, .55, .8, .7, STONE_LIGHT, .9, top=False)
    m.box(x, y, 28, 18, 18, 1.4, STONE_LIGHT, top=STONE_DARK)
    m.box(x, y, 29.4, 14.6, 14.6, 1.2, STONE_DARK, bottom=False)
    belfry(m, x, y, 30.6, 13, 6, 9, 5.9, s, True)


def belfry(m, x, y, z, w, low, high, r, key, big):
    """Chamfered square stage with corner columns, then an attic ring and a dome."""
    h, c = w/2, w*.2

    def ring(e):
        a, b = h+e, h+e-c
        return [(x-b, y-a), (x+b, y-a), (x+a, y-b), (x+a, y+b), (x+b, y+a), (x-b, y+a), (x-a, y+b), (x-a, y-b)]
    a, b, d = z+low, z+low+high, z+low+high+1.6
    m.prism(ring(0), z, a, STONE, cap=False)
    m.prism(ring(.6), a-.6, a, STONE_LIGHT, STONE_DARK, bottom=True)
    m.prism(ring(-.6), a, b, SOOT, cap=False)
    m.prism(ring(.7), b, d, STONE_LIGHT, STONE_DARK, bottom=True)
    for i, wall in enumerate(m.walls(ring(0))):
        if i % 2:
            # Paired columns on the cut corners, and a figure below them.
            for t in ((-1, 1) if m.detail and big else (0,)):
                px, py = wall.xy(wall.length/2+t*wall.length*.3, -.2)
                giant(m, px, py, a, w*.045, high, STONE)
            px, py = wall.xy(wall.length/2, .5)
            if big:
                statue(m, px, py, z, 4.4, STONE_DARK)
                m.lathe(px, py, [(.8, d), (.5, d+1), (.8, d+1.6), (.1, d+3)], SOOT, 5 if m.detail else 3)
            continue
        L = wall.length
        wall.arch(L/2, a+.4, w*.27, high*.72, DARK, -.52, 10 if m.detail else 4)
        for t in (-1, 1):
            wall.box(L/2+t*L*.34, a, w*.085, .9, high, STONE_LIGHT, -.5, top=False)
        if m.detail:
            wall.arch(L/2, a+high*.72-w*.1, w*.36, w*.24, STONE_LIGHT, -.54, 8)
            gable(m, wall, L/2, d, L*.92, w*.13, STONE, .7, -2)
            if big:
                a0 = wall.angle-pi/2
                disc(m, wall.pt(L/2, z+low*.5, .1), a0, 0, 1.5, STONE_LIGHT, 12)
                disc(m, wall.pt(L/2, z+low*.5, .16), a0, 0, 1.05, PANE, 12)
    n = (24 if big else 16) if m.detail else 8
    e = d+(2.4 if big else 1.2)
    m.lathe(x, y, [(r+.5, d), (r+.5, e-.4), (r+.8, e)], STONE_DARK, n)
    prof = [(r*cos(t*pi/12), e+r*1.08*sin(t*pi/12)) for t in (range(6) if m.detail else (0, 2, 4))]
    m.lathe(x, y, prof+[(.35, e+r*1.08)], COPPER, n)
    if m.detail:
        for i in range(16 if big else 10):
            q = tau*i/(16 if big else 10)
            pts = [((p+.04)*cos(q), (p+.04)*sin(q), zz) for p, zz in prof]
            for u, v in zip(pts, pts[1:]):
                m.beam((x+u[0], y+u[1], u[2]), (x+v[0], y+v[1], v[2]), .1, COPPER_RIB, 3)
    tip = e+r*1.08
    m.column(x, y, tip-.1, .4, r*.28, COPPER_RIB, 6, .2)
    m.ellipsoid(x, y, tip+r*.4, r*.14, r*.14, r*.14, GOLD, 8 if m.detail else 5, 6 if m.detail else 3)
    m.column(x, y, tip+r*.5, .1, r*.4, GOLD, 4, .03)


def drum(m):
    """Colonnaded drum on eight buttress piers. The walkway sits 50 m up."""
    n = 48 if m.detail else 16
    m.lathe(0, 0, [(21.6, 30), (21.6, 34.4), (20.8, 35)], STONE_DARK, n)
    m.lathe(0, 0, [(DRUM, 35), (DRUM, 47)], STONE_DARK, n)
    m.lathe(0, 0, [(DRUM, 47), (20.2, 47.2), (20.2, 48.6), (21, 49), (21, 50), (19.3, 50)], STONE_LIGHT, n)
    m.lathe(0, 0, [(19.2, 50), (19.2, 53.4), (19.9, 53.8), (19.9, 54.6), (18.6, 54.7)], STONE, n)
    for i in range(8):
        a = tau*(i+.5)/8
        radial(m, 20.6, a, 35, 4.6, 3.2, 12, STONE)
        radial(m, 20.8, a, 47, 5.4, 4.2, 3, STONE_LIGHT)
        radial(m, 20.3, a, 50, 4.4, 3, 4.6, STONE)
        x, y = 20.6*cos(a), 20.6*sin(a)
        statue(m, x, y, 54.6, 4.6, BRONZE)
        if m.detail:
            for t in (-1, 1):
                c = a+t*.085
                giant(m, 22.2*cos(c), 22.2*sin(c), 35, .62, 12, SOOT, 7)
                # Wings of the angels.
                m.beam((x, y, 57.4), (x+1.5*t*-sin(a), y+1.5*t*cos(a), 59), .3, BRONZE, 4, .08)
        b = tau*i/8
        for t in (-1, 0, 1):
            c = b+t*.155
            w = m.wall(*around(DRUM+.05, c, 2))
            w.arch(1, 36.4, 2, 8.8, pane(i, t, 6), .12, 6 if m.detail else 1)
        if m.detail:
            for t in (-1.5, -.5, .5, 1.5):
                c = b+t*.155
                m.column(19.5*cos(c), 19.5*sin(c), 35, .55, 12, STONE_LIGHT, 6, .48, cap=False)
    if m.detail:
        for i in range(48):
            a = tau*(i+.5)/48
            m.box(20.7*cos(a), 20.7*sin(a), 50, .3, .3, 1, STONE_LIGHT, bottom=False)
        m.lathe(0, 0, [(20.9, 51), (20.9, 51.25), (20.5, 51.25), (20.5, 51)], STONE_LIGHT, 32)


def around(r, a, w):
    """Ends of a flat face of width w that looks outward at angle a."""
    x, y = r*cos(a), r*sin(a)
    return (x+sin(a)*w/2, y-cos(a)*w/2), (x-sin(a)*w/2, y+cos(a)*w/2)


def radial(m, r, a, z, w, d, h, tint):
    ux, uy = cos(a), sin(a)
    ring = [(r*ux+u*ux*d/2-v*uy*w/2, r*uy+u*uy*d/2+v*ux*w/2) for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    m.prism(ring, z, z+h, tint)


def dome(m):
    n = 48 if m.detail else 20
    base, top, r = 54.7, 79, 18.3
    prof = [(18.6, base), (18.4, base+1.6)]
    steps = 9 if m.detail else 4
    for i in range(1, steps+1):
        t = i/steps*1.41
        prof.append((r*cos(t)**.94, base+1.6+(top-base-1.6)*sin(t)/sin(1.41)))
    m.lathe(0, 0, prof[:2], COPPER_RIB, n)
    m.lathe(0, 0, prof[1:], COPPER, n)
    # Broad ribs in pairs rise from the piers, with thin seams between.
    ribs = [(tau*(i+.5)/8+t*.075, .34) for i in range(8) for t in (-1, 1)]
    if m.detail:
        ribs += [(tau*i/8+t*.15, .14) for i in range(8) for t in (-1, 0, 1)]
    for a, w in ribs:
        path = [((p+.05)*cos(a), (p+.05)*sin(a), z) for p, z in (prof[1:] if m.detail else prof[1::2])]
        for u, v in zip(path, path[1:]):
            m.beam(u, v, w, COPPER_RIB, 3)
    for i in range(8):
        a = tau*i/8
        for t, size in (((.42, 1.25), (1.02, .8)) if m.detail else ((.42, 1.25),)):
            p, z = r*cos(t)**.94, base+1.6+(top-base-1.6)*sin(t)/sin(1.41)
            m.beam(((p-.6)*cos(a), (p-.6)*sin(a), z), ((p+.45)*cos(a), (p+.45)*sin(a), z), size, COPPER_RIB, 10 if m.detail else 5)
            disc(m, ((p+.4)*cos(a), (p+.4)*sin(a), z), a, 0, size, COPPER, 10 if m.detail else 5)
            disc(m, ((p+.46)*cos(a), (p+.46)*sin(a), z), a, 0, size*.66, DARK, 8 if m.detail else 5)
    # Open copper lantern, gilded spire, ball and cross up to 98 m.
    m.lathe(0, 0, [(3.6, 78.4), (3.6, 79.4), (3, 79.6)], COPPER_RIB, 16 if m.detail else 8)
    m.column(0, 0, 79.4, 1.5, 5, LIT, 8, 1.4)
    for i in range(8):
        a = tau*(i+.5)/8
        m.beam((2.7*cos(a), 2.7*sin(a), 79.4), (2.5*cos(a), 2.5*sin(a), 84.6), .24, COPPER_RIB, 4 if m.detail else 3)
        if m.detail:
            m.beam((2.5*cos(a), 2.5*sin(a), 84.8), (1.1*cos(a), 1.1*sin(a), 87.4), .22, GOLD, 4)
    m.lathe(0, 0, [(3, 84.4), (3, 85), (1.9, 85.4), (1.2, 87.2), (.8, 90), (.6, 91.8)], GOLD, 12 if m.detail else 6)
    m.ellipsoid(0, 0, 92.4, .75, .75, .75, GOLD, 10 if m.detail else 5, 6 if m.detail else 3)
    m.box(0, 0, 93, .5, .5, 5, GOLD)
    m.box(0, 0, 95.6, 2.8, .5, .5, GOLD)


def river_front(m):
    """Curved choir between the two smaller towers."""
    n = 16 if m.detail else 8
    ring = [(11.4*cos(a)+.8, BACK+8*sin(a)) for a in [pi*i/n for i in range(n+1)]]
    m.prism(ring, 0, 28, STONE, cap=False)
    big = [(12.4*cos(a)+.8, BACK-.2+9*sin(a)) for a in [pi*i/n for i in range(n+1)]]
    m.prism(big, 28, 29.2, STONE_LIGHT, COPPER_ROOF, bottom=True)
    m.prism([(x*.96, BACK+(y-BACK)*.96) for x, y in ring], 13, 14.2, STONE_LIGHT, cap=False)
    for i in range(5):
        a = pi*(i+.5)/5
        c, s = cos(a)/11.4, sin(a)/8
        q = 1/(c*c+s*s)**.5
        nx, ny = c*q, s*q
        x, y = 11.4*cos(a)+.8, BACK+8*sin(a)
        wall = m.wall((x+ny*1.7, y-nx*1.7), (x-ny*1.7, y+nx*1.7))
        wall.panel(1.7, 15.6, 2.7, 6, pane(i, 8, 2), .28)
        wall.panel(1.7, 4, 2, 5, pane(i, 9, 2), .28)
        if m.detail:
            wall.arch(1.7, 22, 3.4, 1.6, STONE_LIGHT, .4, 6)
            wall.arch(1.7, 24.2, 1.6, 1.4, PANE, .3, 6)
    if m.detail:
        for i in range(6):
            a = pi*i/5
            x, y = 11.5*cos(a)+.8, BACK+8.1*sin(a)
            m.box(x, y, 14.2, 1.2, 1.2, 13.8, STONE_LIGHT, top=False, bottom=False)
    for a, b in ((23.6, 12.4), (-11, -23.6)):
        wall = m.wall((a, BACK), (b, BACK))
        band(m, wall)
        L = wall.length
        for k in range(2):
            for z, h in ((4, 4.4), (17, 5)):
                wall.panel(L*(k+.5)/2, z, 1.9, h, pane(a, k, z), .06)
    for x, y in EAST:
        m.box(x, y, 0, 9.4, 9.4, 28, STONE, top=False, bottom=False)
        m.box(x, y, 28, 10.8, 10.8, 1.3, STONE_LIGHT, top=STONE_DARK)
        s = 1 if x > 0 else -1
        for wall in (m.wall((x+4.7, y+4.7), (x-4.7, y+4.7)), m.wall((x+s*4.7, y-s*4.7), (x+s*4.7, y+s*4.7))):
            wall.box(4.7, 0, 9.8, .5, 2.6, STONE_DARK, .1, top=STONE)
            wall.box(4.7, 12.6, 9.6, .5, 1.6, STONE_LIGHT, .1)
            for t in (-3.8, 3.8):
                wall.box(4.7+t, 14.2, 1.1, .5, 12, STONE_LIGHT, .1, top=False)
            wall.panel(4.7, 17.4, 2, 5, pane(x, s, 4), .06)
            wall.panel(4.7, 4.4, 1.8, 4.4, pane(x, s, 5), .06)
        belfry(m, x, y, 29.3, 8, 2.4, 6.6, 3.5, s, False)


def south_wing(m):
    """Lower baptismal chapel and the imperial stair on the south side."""
    m.box(33.8, 0, 0, 7.8, 40, 18, STONE, top=COPPER_ROOF, bottom=False)
    m.box(33.8, 0, 17, 9, 41.2, 1, STONE_LIGHT, top=COPPER_ROOF)
    m.box(41.4, -3, 0, 8, 22, 14.6, STONE, top=COPPER_ROOF, bottom=False)
    m.box(41.4, -3, 13.8, 9, 23, 1, STONE_LIGHT, top=COPPER_ROOF)
    wall = m.wall((45.4, -14), (45.4, 8))
    for i in range(3):
        wall.arch(11+6*(i-1), 2.4, 3.2, 8.4, pane(i, 3, 9), .06, 10 if m.detail else 4)
    wall.box(11, 0, 22.4, .6, 2, STONE_DARK, .1, top=STONE)
    for i in range(4):
        x, y = wall.xy(11+6*(i-1.5), .3)
        giant(m, x, y, 2, .6, 11.8)
    for s, a, b in ((-1, -20, -14), (1, 8, 20)):
        side = m.wall((37.7, a), (37.7, b))
        L = side.length
        for k in range(round(L/6)):
            c = L*(k+.5)/round(L/6)
            side.arch(c, 3, 2.2, 5.4, pane(k, s, 1), .06, 8 if m.detail else 3)
            side.panel(c, 11, 2, 3.2, pane(k, s, 2), .06)
    for y in (-13, 7):
        m.column(41.4, y, 14.8, 1.6, 1.6, STONE_DARK, 8)
        m.lathe(41.4, y, [(1.8, 16.4), (1.5, 17.6), (.5, 18.6), (.1, 19.6)], BRONZE, 8 if m.detail else 5)


def lights(m):
    for x in (-33.4, -21, -12.6, 12.6, 21, 33.4):
        m.light(x, -41, 1, 9, "ffd59a")
    m.light(0, -36, 13, 9, "f2e6c4")
    m.light(0, -36, 3, 7, "ffdca0")
    for x, y in WEST:
        m.light(x, y, 39, 9, "ffdba6")
    for i in range(8):
        a = tau*i/8
        m.light(23*cos(a), 23*sin(a), 33.5, 10, "f3e3c0")
    m.light(0, 0, 82, 7, "ffe2a0")
    for t in (-14, 0, 14):
        m.light(-33, t, 1, 9, "ffd59a")
        m.light(t, 38, 1, 7, "ffd59a")


def build(m):
    body(m)
    portal(m)
    west_tower(m, *WEST[0], -1)
    west_tower(m, *WEST[1], 1)
    river_front(m)
    south_wing(m)
    drum(m)
    dome(m)
    lights(m)
