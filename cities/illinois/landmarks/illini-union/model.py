"""Illini Union · Urbana, Illinois. Metres from the survey's anchor grade (222.2 m)."""
from math import pi, cos, sin, tau
from art import brick, ashlar, shingle, glass, warm, metal, standing_seam, circle

PLACE = dict(name="Illini Union", at=[-88.227211115, 40.109395252], angle=0,
             group="attraction", view=[-1, 6, 9, 18.15, 57, 152], detail=62,
             replace=[], anchor=[-1, 34, 36])

BRICK = brick("9c5a44")
STONE = ashlar("d9cdb6")
WHITE = "f1eee6"
ROOF = shingle("65544a")
DECK = "d3d3ce"
GRAVEL = "8d8781"
COPPER = metal("7fa596")
PURPLE = standing_seam("70404c")
IRON = "e9e8e2"
CLOCK = "6fa6c4"
EAVE = 13.6


def ring(x0, y0, x1, y1, grow=0):
    return [(x0-grow, y0-grow), (x1+grow, y0-grow), (x1+grow, y1+grow), (x0-grow, y1+grow)]


def pane(*key):
    """The same scattered rooms are occupied in both levels of detail."""
    n = 17
    for k in key:
        n = (n*131 + int(round(k*7)) + 1009) % 100003
    return warm("66696a") if (n*37 % 101) < 21 else glass("4b5a66")


def sash(m, f, s, z, w, h, stone=True):
    """White frame, dark room, and a few glazing bars close up."""
    p = pane(*f.xy(s), z)
    f.panel(s, z-.12, w+.34, h+.27, WHITE, .06)
    f.panel(s, z, w, h, p, .1)
    if m.detail:
        f.panel(s, z+h/2-.045, w, .09, WHITE, .13)
        for k in (-1, 1):
            f.panel(s+k*w/6, z, .05, h, WHITE, .125)
        if stone:
            f.panel(s, z+h+.15, .3, .5, STONE, .08)


def arched(m, f, s, z, w, h, tint=None, out=.07, trim=WHITE):
    n = 8 if m.detail else 4
    f.arch(s, z-.05, w+.4, h+.25, trim, out, n)
    f.arch(s, z, w, h, tint or pane(*f.xy(s), z), out+.05, n)
    if m.detail:
        f.panel(s, z, .07, h-.1, WHITE, out+.08)
        f.panel(s, z+h-w/2-.05, w, .1, WHITE, out+.09)


def dormer(m, f, s, slope, inset=.45):
    """Gabled dormer. `inset` is from the eave to its face, `slope` the roof's."""
    z0, z1, zr, half = EAVE+.1, 15.95, 16.6, .86
    o = .78-inset
    back = lambda z: -(z-EAVE)/slope + .75
    def p(k, z, out): return f.pt(s+k, z, out)
    f.panel(s, z0, 2*half, z1-z0, WHITE, o)
    if m.detail:
        arched(m, f, s, z0+.28, 1.0, 1.72, out=o+.02)
    else:
        f.panel(s, z0+.28, 1, 1.6, pane(*f.xy(s), z0+.28), o+.07)
    a, b, e = back(z1), back(zr), half+.2
    side = "5b4c44"
    m.tri(p(half, z0, o), p(half, z1, a), p(half, z1, o), side)
    m.tri(p(-half, z0, o), p(-half, z1, o), p(-half, z1, a), side)
    m.quad(p(e, z1, o+.2), p(e, z1, a), p(0, zr, b), p(0, zr, o+.2), ROOF)
    m.quad(p(-e, z1, a), p(-e, z1, o+.2), p(0, zr, o+.2), p(0, zr, b), ROOF)
    m.tri(p(-e, z1, o+.2), p(e, z1, o+.2), p(0, zr, o+.2), WHITE)
    if m.detail:
        f.panel(s, z1-.17, 2*e, .17, WHITE, o+.2)
        for k in (-1, 1):
            f.panel(s+k*.74, z0, .2, z1-z0, WHITE, o+.1)


def facade(m, a, b, bays, slope=0, floors=(0, 1, 2), dormers=(), ovals=()):
    """Regular storeys. Bays are a count, or measured local X or Y positions."""
    f = m.wall(a, b)
    k = 0 if abs(b[0]-a[0]) > abs(b[1]-a[1]) else 1
    if isinstance(bays, int):
        bays = [a[k]+(b[k]-a[k])*(i+.5)/bays for i in range(bays)]
    levels = ((.75, 3.25, 1.5), (5.95, 2.75, 1.5), (10.05, 1.95, 1.4))
    for i, q in enumerate(bays):
        for j in floors:
            z, h, w = levels[j]
            s = abs(q-a[k])
            if j == 2 and i in ovals:
                n = 12 if m.detail else 6
                for r, tint, o in ((.95, WHITE, .07), (.66, glass("4b5a66"), .11)):
                    for u in range(n):
                        c = [f.pt(s+.85*r*cos(tau*v/n), 11+r*sin(tau*v/n), o) for v in (u, u+1)]
                        m.tri(f.pt(s, 11, o), *c, tint)
            else:
                sash(m, f, s, z, w, h)
    for q in dormers:
        dormer(m, f, abs(q-a[k]), slope)
    return f


def mass(m, x0, y0, x1, y1, base=-1.2, top=EAVE-.5):
    """Brick block with a stone belt and a projecting white cornice."""
    r = ring(x0, y0, x1, y1)
    m.prism(r, base, top, BRICK, cap=False)
    m.sides(ring(x0, y0, x1, y1, .1), 4.8, ring(x0, y0, x1, y1, .1), 5.2, STONE)
    if m.detail:
        m.prism(ring(x0, y0, x1, y1, .4), EAVE-.75, EAVE-.3, WHITE, cap=False, bottom=True)
    m.prism(ring(x0, y0, x1, y1, .78), EAVE-.3, EAVE+.03, WHITE, cap=False, bottom=True)


def slopes(m, low, z, high, top, cap=None):
    m.prism(ring(*low), z, top, ROOF, cap=cap if cap else False, roof=ring(*high))


def hip(m, x0, y0, x1, y1, z, rx0, ry0, rx1, ry1, top):
    """Four roof planes meeting on a straight ridge."""
    A, B, C, D = [(*p, z) for p in ring(x0, y0, x1, y1)]
    P, Q = (rx0, ry0, top), (rx1, ry1, top)
    if ry0 == ry1:
        m.quad(A, B, Q, P, ROOF); m.tri(B, C, Q, ROOF)
        m.quad(C, D, P, Q, ROOF); m.tri(D, A, P, ROOF)
    else:
        m.tri(A, B, P, ROOF); m.quad(B, C, Q, P, ROOF)
        m.tri(C, D, Q, ROOF); m.quad(D, A, P, Q, ROOF)


def chimney(m, x, y, w, d, z, top):
    m.box(x, y, z, w, d, top-.35-z, BRICK, top=False, bottom=False)
    m.box(x, y, top-.35, w+.35, d+.35, .35, STONE)
    if m.detail:
        m.box(x, y, top-2.6, w+.18, d+.18, .22, STONE)


def octagon(x, y, r):
    return circle(x, y, r, 8, pi/8)


def cupola(m, x, y, z, ledge, cornice, dome, top, open_arch):
    """Clock stage, lantern, bell roof and arrow vane. Heights follow the returns."""
    m.box(x, y, z, 3.5, 3.5, ledge-.3-z, WHITE, top=False, bottom=False)
    m.box(x, y, ledge-.3, 4.25, 4.25, .3, WHITE)
    base = [(x-1.75, y-1.75), (x+1.75, y-1.75), (x+1.75, y+1.75), (x-1.75, y+1.75)]
    for f in m.walls(base):
        zc, n = ledge-1.35, 16 if m.detail else 8
        for r, tint, o in ((.92, "dfe5e6", .05), (.8, CLOCK, .09))[0 if m.detail else 1:]:
            for i in range(n):
                p = [f.pt(1.75+r*cos(tau*k/n), zc+r*sin(tau*k/n), o) for k in (i, i+1)]
                m.tri(f.pt(1.75, zc, o), *p, tint)
        if m.detail:
            f.panel(1.75, zc, .08, .62, "f4f4ee", .13)
            f.panel(1.97, zc-.04, .44, .08, "f4f4ee", .13)
    body = octagon(x, y, 1.72)
    if open_arch:
        # Bell stage: eight piers carry arches around real daylight.
        m.prism(octagon(x, y, 1.75), ledge, ledge+.4, WHITE)
        for px, py in body:
            m.column(px*.93+x*.07, py*.93+y*.07, ledge+.4, .27, cornice-ledge-1, WHITE,
                     8 if m.detail else 4, cap=False)
        spring, crown = cornice-1.25, cornice-.72
        for f in m.walls(body):
            half = f.length/2
            n = 6 if m.detail else 2
            for back in ((0, 1) if m.detail else (0,)):
                for i in range(n):
                    u = [-half*.8+half*1.6*k/n for k in (i, i+1)]
                    h = [spring+(crown-spring)*max(0, 1-(q/(half*.8))**2)**.5 for q in u]
                    q = [f.pt(half+u[0], h[0]), f.pt(half+u[1], h[1]),
                         f.pt(half+u[1], cornice-.4), f.pt(half+u[0], cornice-.4)]
                    m.quad(*(q[::-1] if back else q), WHITE)
        m.column(x, y, ledge+1.05, .62, .85, metal("8b7a55"), 8, .32)
    else:
        m.prism(body, ledge, cornice-.4, WHITE, cap=False)
        for i, f in enumerate(m.walls(body)):
            u, z0, h = f.length/2, ledge+1, cornice-ledge-2.1
            f.panel(u, z0, .78, h, glass("566570"), .05)
            if m.detail:
                f.panel(u, z0, .05, h, WHITE, .08)
                for k in (1, 2, 3):
                    f.panel(u, z0+h*k/4, .78, .05, WHITE, .085)
    m.prism(octagon(x, y, 1.95), cornice-.4, cornice-.18, WHITE, cap=False, bottom=True)
    m.prism(octagon(x, y, 2.25), cornice-.18, cornice, WHITE, bottom=True)
    h = dome-cornice
    profile = [(2.2, 0), (1.72, .24), (1.45, .52), (1.05, .8), (.25, 1)]
    if not m.detail:
        profile = [profile[0], profile[2], profile[4]]
    for (r, a), (q, b) in zip(profile, profile[1:]):
        m.sides(octagon(x, y, r), cornice+a*h, octagon(x, y, q), cornice+b*h, ROOF)
    m.dome(x, y, dome-.05, .3, .32, COPPER, 8, 2)
    m.column(x, y, dome-.35, .3, .3, COPPER, 8, cap=False)
    m.beam((x, y, dome), (x, y, top), .06, COPPER, 4)
    za = top-(top-dome)*.42
    m.beam((x-1.15, y, za), (x+1.15, y, za), .055, COPPER, 4)
    for s in (-1, 1):   # a plain two-sided fletching and point, without the cut lettering
        q = [(x+.35, y, za-.2), (x+1.2, y, za-.2), (x+1.2, y, za+.25), (x+.35, y, za+.25)]
        t = [(x-1.45, y, za), (x-1.05, y, za-.17), (x-1.05, y, za+.17)]
        m.quad(*(q if s < 0 else q[::-1]), COPPER)
        m.tri(*(t if s < 0 else t[::-1]), COPPER)


def railing(m, a, b, z, h=.95):
    f = m.wall(a, b)
    f.box(f.length/2, z+h-.09, f.length, .1, .09, IRON)
    f.box(f.length/2, z+.1, f.length, .08, .07, IRON)
    n = max(1, round(f.length/(.42 if m.detail else 3.5)))
    for i in range(n+1):
        f.panel(i*f.length/n, z, .07 if m.detail else .12, h, IRON, 0)


def north(m):
    # 1941 building. Bar with two cross wings and the projecting centre.
    mass(m, -34, 23.75, 32.5, 44.2)
    slopes(m, (-34, 23, 32.5, 45), EAVE, (-34, 29.75, 32.5, 38.6), 19.1, DECK)
    hip(m, -19.3, 29.75, 18.8, 38.6, 19.1, -17, 34.2, 15.5, 34.2, 22.9)
    mass(m, -43.75, 13.75, -27.75, 50.75)
    hip(m, -44.5, 13, -27, 51.5, EAVE, -35.7, 21.6, -35.7, 42.8, 21.0)
    mass(m, 25.75, 14.75, 42.25, 53.25, -5)
    hip(m, 25, 14, 43, 54, EAVE, 34, 22.8, 34, 45.2, 22.1)
    mass(m, -49.8, 27.75, -43, 36.25)
    slopes(m, (-50.55, 27, -43, 37), EAVE, (-46.5, 30.5, -40, 33.5), 15.3, ROOF)

    # Dormer positions follow separate rises above the measured roof slopes.
    s, left, right = .82, (-24.2, -19.9, -15.6, -11.6), (9.8, 14, 18.2, 22.5)
    facade(m, (-10.7, 44.2), (-27.75, 44.2), left[:3]+(-12.3,), s, dormers=left)
    facade(m, (25.75, 44.2), (8.8, 44.2), (10.4,)+right[1:], s, dormers=right)
    back = [-24.2+4.74*i for i in range(11)]
    facade(m, (-27.75, 23.75), (25.75, 23.75), back, s, floors=(1, 2), dormers=back)
    # West wing and its shallow bay.
    three = (-39.3, -35.75, -32.2)
    facade(m, (-27.75, 50.75), (-43.75, 50.75), 4, .88, dormers=three)
    facade(m, (-43.75, 50.75), (-43.75, 36.25), (47.6, 42.8, 38.5), .84, dormers=(42.8, 37.6))
    facade(m, (-43.75, 27.75), (-43.75, 13.75), (25.3, 21.4, 17), .84, dormers=(28.2, 22.8))
    facade(m, (-49.8, 36.25), (-49.8, 27.75), 2)
    facade(m, (-43.75, 36.25), (-49.8, 36.25), 1)
    facade(m, (-49.8, 27.75), (-43.75, 27.75), 1)
    facade(m, (-43.75, 13.75), (-27.75, 13.75), 4, .88, dormers=three, ovals=(0, 3))
    facade(m, (-27.75, 13.75), (-27.75, 23.0), 2, floors=(1, 2))
    facade(m, (-27.75, 45.2), (-27.75, 50.75), 1)
    # East wing rises from the lower service grade.
    east = [19.3+4.95*i for i in range(7)]
    facade(m, (42.25, 14.75), (42.25, 53.25), east, .94, dormers=east[1:6])
    three = (30.4, 34, 37.6)
    facade(m, (42.25, 53.25), (25.75, 53.25), 4, .96, dormers=three)
    facade(m, (25.75, 53.25), (25.75, 45.2), 2)
    facade(m, (25.75, 14.75), (42.25, 14.75), 4, .96, dormers=three)
    facade(m, (25.75, 23.0), (25.75, 14.75), 2, floors=(1, 2))

    # Entrance pavilion, pediment and two-metre-deep intersecting roof.
    x0, x1, cx, zr = -10.7, 8.8, -.95, 18.4
    mass(m, x0, 40, x1, 45.2)
    e0, e1, y, back = x0-.78, x1+.78, 46, 39.2
    m.quad((e1, y, EAVE), (e1, y-.9, EAVE), (cx, back, zr), (cx, y, zr), ROOF)
    m.quad((e0, y-.9, EAVE), (e0, y, EAVE), (cx, y, zr), (cx, back, zr), ROOF)
    f = m.wall((e1, y), (e0, y))
    w = f.length
    m.tri(f.pt(0, EAVE, -.7), f.pt(w, EAVE, -.7), f.pt(w/2, zr, -.7), WHITE)
    for a, b in ((0, w/2), (w, w/2)):    # raking cornices, front face and soffit
        k = 1 if b > a else -1
        p = [f.pt(a, EAVE, 0), f.pt(a+k*1.2, EAVE, 0), f.pt(b, zr-.6, 0), f.pt(b, zr, 0)]
        m.quad(*(p if k > 0 else p[::-1]), WHITE)
        q = [f.pt(a+k*1.2, EAVE, 0), f.pt(a+k*1.2, EAVE, -.7),
             f.pt(b, zr-.6, -.7), f.pt(b, zr-.6, 0)]
        m.quad(*(q if k > 0 else q[::-1]), WHITE)
    n = 16 if m.detail else 8
    for r, tint, o in ((1.1, "d9d6cd", -.66), (.72, glass("4b5a66"), -.62)):
        for i in range(n):
            p = [f.pt(w/2+r*.85*cos(tau*k/n), 15.5+r*sin(tau*k/n), o) for k in (i, i+1)]
            m.tri(f.pt(w/2, 15.5, o), *p, tint)
    facade(m, (x1, 45.2), (x0, 45.2), 5, floors=(1, 2))

    # Portico: four pairs of columns, three arched entries and the pale balcony.
    f = m.wall((8.05, 45.2), (-9.95, 45.2))
    m.box(-.95, 47.9, -.65, 18.6, 5.8, .3, STONE)
    m.box(-.95, 47.85, 4.65, 18, 5.4, .8, WHITE, top=GRAVEL)
    m.box(-.95, 47.95, 5.2, 18.6, 5.8, .24, WHITE, top=GRAVEL)
    for i in range(4):
        for k in (-.52, .52):
            s = 1.05+i*(f.length-2.1)/3+k
            x, y = f.xy(s, 4.75)
            m.column(x, y, -.35, .43, 5, WHITE, 12 if m.detail else 6, .37, cap=False)
            if m.detail:
                m.box(x, y, -.35, 1, 1, .22, WHITE, bottom=False)
                m.box(x, y, 4.42, .94, .94, .23, WHITE, top=False)
        f.box(1.05+i*(f.length-2.1)/3, -.35, .8, .25, 5, WHITE, .12)
    for i in range(3):
        s = f.length/2+(i-1)*5.3
        arched(m, f, s, -.3, 2.5, 4.1, warm("66696a") if i == 1 else glass("56616a"))
        f.panel(s, -.3, 2.3, 2.55, WHITE, .17)
        for k in (-.55, .55):
            f.panel(s+k, .65, .62, 1.35, glass("4b5a66"), .2)
        m.light(*f.pt(s, 3.6, 2.6), 5, "ffd39a")
    railing(m, (8.05, 50.55), (-9.95, 50.55), 5.44)
    railing(m, (8.05, 45.3), (8.05, 50.55), 5.44)
    railing(m, (-9.95, 50.55), (-9.95, 45.3), 5.44)

    for x, y, z in ((-12.8, 38.6, 17), (11.4, 38.6, 17), (-12.8, 29.8, 17), (11.4, 29.8, 17)):
        chimney(m, x, y, 1.6, 2.7, z, 25.1)
    chimney(m, -40.6, 40.1, 2.7, 1.6, 14.5, 23.3)
    chimney(m, -40.4, 25.8, 2.7, 1.6, 14.5, 23.3)
    cupola(m, -.85, 34, 21, 25.5, 29.5, 31.9, 35.2, True)


def south(m):
    # 1960s Quad front, with a full west wing and a flat-topped east gable.
    mass(m, -34, -44.8, 26.2, -25)
    slopes(m, (-34, -45.6, 26.2, -24.2), EAVE, (-34, -39.2, 26.2, -28.4), 20.5, DECK)
    end = [(26.2, -44.8, 13), (26.2, -25, 13), (26.2, -25, 14.2), (26.2, -28.2, 21.6),
           (26.2, -39.3, 21.6), (26.2, -44.8, 14.7)]
    for x, tint in ((26.75, BRICK), (26.15, BRICK)):
        p = [(x, b, c) for _, b, c in end]
        p = p if x > 26.5 else p[::-1]
        for i in range(1, 5):
            m.tri(p[0], p[i], p[i+1], tint)
    for (_, a, b), (_, c, d) in zip(end[2:], end[3:]):
        m.quad((26.15, a, b), (26.75, a, b), (26.75, c, d), (26.15, c, d), STONE)
    hip(m, -22.2, -39.2, 22.5, -30.6, 20.5, -18.5, -34.6, 18.7, -34.6, 24.2)
    mass(m, -43.2, -53.2, -26.6, -17.8)
    hip(m, -44, -54, -25.8, -17, EAVE, -35, -45.4, -35, -25.6, 21.5)

    s = 1.08
    quad = (-21, -17.3, -13.7, -8.8, -5, -1.25, 2.5, 6.2, 9.8, 14.9, 18.6, 22.3)
    court = (-23.6, -20.2, -16.9, -13.5, -8.8, -5.1, -1.4, 2.2, 5.8, 9.5, 14.4, 17.7, 21, 24.4)
    facade(m, (-26.6, -44.8), (26.2, -44.8), quad, s, floors=(1, 2), dormers=quad)
    facade(m, (26.2, -25), (-26.6, -25), court, s, floors=(2,), dormers=court)
    facade(m, (26.75, -44.8), (26.75, -25), 5)
    west, three = [-21.8-3.83*i for i in range(8)], (-38, -34.3, -30.6)
    facade(m, (-43.2, -53.2), (-26.6, -53.2), 4, .9, dormers=three)
    facade(m, (-43.2, -17.8), (-43.2, -53.2), west, .86, dormers=west[1:7])
    facade(m, (-26.6, -17.8), (-43.2, -17.8), 4, .9, dormers=three)
    facade(m, (-26.6, -53.2), (-26.6, -45.6), 2)
    facade(m, (-26.6, -24.2), (-26.6, -17.8), 1, floors=(2,))

    # Quad terrace, three white bows below a balcony, and arched doors at each side.
    f = m.wall((-26.6, -44.8), (26.2, -44.8))
    c = 26.6+.6
    m.box(0, -48.8, -.7, 51, 8, .85, STONE, top="b9a999")
    for i in (-1, 0, 1):
        u, r = c+i*5.9, 2.45
        plan = [f.xy(u+r*t, o) for t, o in ((-1, -.1), (-.72, .75), (.72, .75), (1, -.1))]
        m.prism(plan, .1, 4.5, WHITE)
        for j in range(3):
            g = m.wall(plan[j], plan[j+1])
            q = pane(i+3, j, 5)
            g.panel(g.length/2, .65, g.length-.38, 3.1, q, .04)
            if m.detail:
                bars = 4 if j == 1 else 2
                for k in range(1, bars):
                    g.panel(k*g.length/bars, .65, .07, 3.1, WHITE, .07)
                for k in (1, 2, 3):
                    g.panel(g.length/2, .65+k*.775, g.length-.38, .06, WHITE, .075)
    f.box(c, 4.75, 18, 1.35, .35, WHITE, .68, top=GRAVEL)
    y = -46.1
    railing(m, (-8.4, y), (9.6, y), 5.1)
    railing(m, (-8.4, -44.9), (-8.4, y), 5.1)
    railing(m, (9.6, y), (9.6, -44.9), 5.1)
    for k in (-1, 1):
        for j in range(4):
            u = c+k*(11.2+j*3.75)
            arched(m, f, u, .15, 1.9, 3.9)
            if m.detail:
                f.panel(u, .2, 1.7, .8, WHITE, .16)
    if m.detail:
        for a, b in ((-25, -4.5), (5.5, 25)):
            g = m.wall((a, -52.6), (b, -52.6))
            g.box(g.length/2, .85, g.length, .3, .15, STONE)
            for i in range(int(g.length/1.3)+1):
                g.box(i*1.3+.1, .15, .22, .2, .7, STONE)
    for x in (-16, 0, 16):
        m.light(x, -46.5, 3.2, 5, "ffd39a")

    chimney(m, -11.4, -38.8, 1.6, 3.6, 18, 26.0)
    chimney(m, 11.8, -38.8, 1.6, 3.6, 18, 26.0)
    chimney(m, -39.3, -27.7, 2.7, 1.6, 14.5, 24.3)
    chimney(m, -38.9, -42.8, 2.7, 1.6, 14.5, 24.3)
    cupola(m, .6, -34.6, 22.5, 27.2, 32.3, 34.9, 37.3, False)


def connector(m):
    # Lower brick arcades and roof lanterns between the two tall buildings.
    m.prism(ring(-23, -25.5, 22, 9.2), -1, 6.75, BRICK, cap=GRAVEL)
    m.prism(ring(-27, -25.5, -22.9, 24), -1, 4.7, BRICK, cap=GRAVEL)
    m.prism(ring(21.9, -25.5, 26, 24), -2.8, 4.2, BRICK, cap=GRAVEL)
    m.prism(ring(-23, 9.1, 22, 24), -1, 5.45, BRICK, cap=GRAVEL)
    for (a, b), z, d in ((((-23, 9.2), (-23, -24.2)), 6.75, .3), (((22, -24.2), (22, 9.2)), 6.75, .3),
                         (((-27, 13), (-27, -17)), 4.7, .3), (((26, -24.2), (26, 14)), 4.2, .3)):
        g = m.wall(a, b)
        g.box(g.length/2, z, g.length, d, .2, STONE, -.1)
    # Cross gallery with a continuous ridge.
    r, e = PURPLE, ((-22.4, 5.0), (21.4, 9.2))
    (a, y0), (b, y1) = e
    ym = (y0+y1)/2
    m.quad((a, y0, 6.9), (b, y0, 6.9), (b, ym, 8.8), (a, ym, 8.8), r)
    m.quad((b, y1, 6.9), (a, y1, 6.9), (a, ym, 8.8), (b, ym, 8.8), r)
    m.tri((a, y1, 6.9), (a, y0, 6.9), (a, ym, 8.8), WHITE)
    m.tri((b, y0, 6.9), (b, y1, 6.9), (b, ym, 8.8), WHITE)
    for x in (-10.1, -.4, 9.4):
        q = ring(x-2.7, 12, x+2.7, 20.8)
        m.prism(q, 5.4, 7.2, WHITE, cap=False)
        for g in m.walls(q):
            g.panel(g.length/2, 5.75, g.length-.5, 1.1, glass("60727c"), .04)
            if m.detail:
                for k in range(1, round(g.length/1.4)):
                    g.panel(k*1.4, 5.75, .1, 1.1, WHITE, .07)
        A, B, C, D = [(*p, 7.2) for p in ring(x-2.7, 12, x+2.7, 20.8, .3)]
        P, Q = (x, 15, 9.1), (x, 17.8, 9.1)
        m.tri(A, B, P, r); m.quad(B, C, Q, P, r); m.tri(C, D, Q, r); m.quad(D, A, P, Q, r)
    # West courtyard: brick arches with white doors and louvres in the upper wall.
    f = m.wall((-27, 13.6), (-27, -17.6))
    f.panel(f.length/2, 2.75, f.length, .3, STONE, .05)
    for i in range(8):
        s = (i+.5)*f.length/8
        f.arch(s, 0, 2.75, 4.05, brick("8b4c39"), .08, 8 if m.detail else 4)
        if m.detail:
            f.panel(s, 3.95, .38, .55, STONE, .11)
        f.panel(s, 0, 2.05, 2.75, WHITE, .12)
        f.panel(s, .25, 1.75, 2.3, pane(i, 11), .15)
        if m.detail:
            for k in (-.44, 0, .44):
                f.panel(s+k, .25, .07, 2.3, WHITE, .18)
            f.panel(s, 1.35, 1.75, .07, WHITE, .185)
    f = m.wall((-23, 4.8), (-23, -24.2))
    for i in range(7):
        f.panel((i+.5)*f.length/7, 5.25, 2, .7, "c9c6bd", .05)
    f = m.wall((26, -24.2), (26, 14))
    for i in range(9):
        sash(m, f, (i+.5)*f.length/9, .8, 1.5, 2.2, False)


def build(m):
    north(m)
    south(m)
    connector(m)
