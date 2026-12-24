"""Basilica of the Sacred Heart, University of Notre Dame.

Local axes follow the measured ridges. +Y runs from the tower to the Lady Chapel.
Heights are above the paving at the tower, 0.25 m below the ground at PLACE.
"""
from math import cos, sin, pi, sqrt
from art import brick, ashlar, shingle, glass, warm, washed, brass, circle, rectangle

PLACE = dict(name='Basilica of the Sacred Heart', at=[-86.23972829, 41.70260112],
             angle=2.25, group='attraction', detail=62, replace=[],
             view=[0, -3, 29, 18.4, 57, -38], anchor=[0, -32.8, 70])

WALL = brick("e2c98f")
TRIM = ashlar("cbb797")
STONE = ashlar("b9a188")
SLATE = shingle("5c5965")
SPIRE = shingle("666371")
LOUVRE = "86715a"
SHADE = "4c443e"
WOOD = "7b482f"
DARK = glass("34424f")
ROOM = warm("3d4750")
GOLD = brass("d8b365")
BASE = -2.2
RIDGE = 25.4
TY = -32.8            # tower centre


def pointed(w, s, z, width, h, tint, out, n):
    """Fill below an equilateral pointed arch."""
    m = w.model
    spring = z+h-width*sqrt(3)/2
    head = [(s-width/2+width*cos(pi/3*i/n), spring+width*sin(pi/3*i/n)) for i in range(n+1)]
    head += [(2*s-a, b) for a, b in head[-2::-1]]
    path = [(s-width/2, z), (s+width/2, z)]+head
    for a, b in zip(path[1:], path[2:]):
        m.tri(w.pt(*path[0], out), w.pt(*a, out), w.pt(*b, out), tint)


def lancet(w, s, z, width, h, fill, out=.07, lights=2, trim=TRIM, slats=0):
    m = w.model
    n = 4 if m.detail else 2
    if m.detail:
        pointed(w, s, z-.14, width+.5, h+.42, trim, out, n)
    pointed(w, s, z, width, h, fill, out+.07, n)
    if not m.detail:
        return
    spring = z+h-width*sqrt(3)/2
    for i in range(1, lights):
        w.box(s-width/2+width*i/lights, z, .11, .1, spring-z+width*.3, trim, out+.1)
    if lights > 1:
        for q in (-1, 1):       # simple two-light head
            m.beam(w.pt(s+q*width*.48, spring, out+.1),
                   w.pt(s+q*width*.02, spring+width*.42, out+.1), .055, trim, 4)
    for i in range(slats):
        w.box(s, z+(i+.6)*(spring-z)/slats, width-.06, .12, .13, STONE, out+.12)
    w.box(s, z-.2, width+.6, .3, .18, trim, out+.1)


def buttress(w, s, width, steps, z=BASE, tint=WALL):
    """Stepped pier with a sloping weathering at every set-back."""
    m = w.model
    a, b = s-width/2, s+width/2
    for i, (top, d) in enumerate(steps):
        nxt = steps[i+1][1] if i+1 < len(steps) else 0
        rise = top+(d-nxt)*1.35
        m.quad(w.pt(a, z, d), w.pt(b, z, d), w.pt(b, top, d), w.pt(a, top, d), tint)
        m.quad(w.pt(b, z, d), w.pt(b, z, 0), w.pt(b, top, 0), w.pt(b, top, d), tint)
        m.quad(w.pt(a, z, 0), w.pt(a, z, d), w.pt(a, top, d), w.pt(a, top, 0), tint)
        m.quad(w.pt(a, top, d), w.pt(b, top, d), w.pt(b, rise, nxt), w.pt(a, rise, nxt), TRIM)
        for q, sign in ((a, -1), (b, 1)):
            t = [w.pt(q, top, d), w.pt(q, rise, nxt), w.pt(q, top, nxt)]
            m.tri(*(t if sign > 0 else t[::-1]), tint)
        z = top


def corbels(w, z, start=.2, end=.2, pitch=.75):
    """Little round-arched table under an eave, reduced to teeth and a course."""
    m = w.model
    L = w.length-start-end
    w.box(start+L/2, z, L, .3, .32, TRIM, .12)
    if m.detail:
        n = max(1, round(L/pitch))
        for i in range(n):
            w.box(start+(i+.5)*L/n, z-.45, .24, .2, .45, TRIM, .08)


def cross(m, x, y, z, h, r, tint):
    m.box(x, y, z, r*2, r*2, h, tint)
    m.box(x, y, z+h*.6, h*.62, r*2, r*2, tint)


def pinnacle(m, x, y, z, r, shaft, tip, n=8):
    """Octagonal shaft, projecting cap and slender stone point."""
    n = n if m.detail else 4
    q = pi/n
    m.column(x, y, z, r, shaft-z, STONE, n, phase=q, cap=False)
    m.column(x, y, shaft, r*1.3, .3, TRIM, n, phase=q)
    m.column(x, y, shaft+.3, r*1.02, tip-shaft-.3, STONE, n, .05, phase=q)
    if m.detail:
        m.column(x, y, tip-.75, r*.42, .16, TRIM, 6)
        cross(m, x, y, tip-.3, .6, .05, TRIM)


def coping(m, a, b, c, width=.55, tint=TRIM):
    for p, q in ((a, b), (b, c)):
        m.beam(p, q, width/2, tint, 4)


def main_roofs(m):
    half, eave = 10.45, 13.15
    y0, y1 = -28, 25
    ty, te = 6.05, 16.55                 # transept half depth and eave
    # walls
    m.box(0, (y0+y1)/2, BASE, 20.6, y1-y0, eave-BASE, WALL, top=False, bottom=False)
    x0, x1 = -18.7, 17.8
    m.box((x0+x1)/2, 0, BASE, x1-x0, 11.8, te-BASE, WALL, top=False, bottom=False)
    # nave slopes stop on the valleys where they meet the transept
    slope, cross_slope = (RIDGE-eave)/half, (RIDGE-te)/ty
    vx = (RIDGE-te)/slope                # nave slope reaches the transept eave here
    for s in (-1, 1):
        for q, end in ((-1, y0), (1, y1)):
            y = q*ty
            path = [(0, end, RIDGE), (0, 0, RIDGE), (s*vx, y, te), (s*half, y, eave), (s*half, end, eave)]
            if s*q > 0:
                path = path[::-1]
            for a, b in zip(path[1:], path[2:]):
                m.tri(path[0], a, b, SLATE)
            tip = x1 if s > 0 else x0
            c = [(0, 0, RIDGE), (tip, 0, RIDGE), (tip, y, te), (s*vx, y, te)]
            m.quad(*(c if s*q < 0 else c[::-1]), SLATE)
    # end gables: south nave, north choir, east and west transept
    for y, q in ((y0, -1), (y1, 1)):
        t = [(-10.3, y, eave), (10.3, y, eave), (0, y, RIDGE)]
        m.tri(*(t if q < 0 else (t[1], t[0], t[2])), WALL)
        coping(m, (-10.5, y, eave+.2), (0, y, RIDGE+.3), (10.5, y, eave+.2))
    for x, q in ((x0, -1), (x1, 1)):
        t = [(x, -5.9, te), (x, 5.9, te), (x, 0, RIDGE)]
        m.tri(*(t if q > 0 else (t[1], t[0], t[2])), WALL)
        coping(m, (x, -6.2, te), (x, 0, RIDGE+.25), (x, 6.2, te), .65)
        m.box(x, 0, RIDGE+.3, .24, .24, 1.9, TRIM)
        m.box(x, 0, RIDGE+1.35, .24, 1.2, .24, TRIM)
    if m.detail:
        m.beam((0, y0, RIDGE+.05), (0, y1, RIDGE+.05), .12, STONE, 4)
        m.beam((x0, 0, RIDGE+.05), (x1, 0, RIDGE+.05), .12, STONE, 4)
    # small triangular roof lights: four over the nave, three over the choir
    for s in (-1, 1):
        for i, y in enumerate((-24.6, -19.4, -14.2, -9, 9.6, 14.8, 20)):
            f, b = 7.75, 5.75
            zf, zb = RIDGE-slope*f, RIDGE-slope*b
            L, R, T, B = (s*f, y-.95, zf), (s*f, y+.95, zf), (s*(f+.12), y, zb), (s*b, y, zb)
            if s < 0:
                L, R = R, L
            m.tri(L, R, T, TRIM)
            m.tri(R, B, T, SLATE)
            m.tri(L, T, B, SLATE)
            if m.detail:
                o = s*(f+.13)
                g = [(o, L[1]*.62+y*.38, zf+.3), (o, R[1]*.62+y*.38, zf+.3), (o+s*.06, y, zb-.55)]
                m.tri(*g, DARK)


def aisles(m):
    for s in (-1, 1):
        a, b = (10.3, -27.2), (10.3, -6.1)
        w = m.wall(a, b) if s > 0 else m.wall((-10.3, -6.1), (-10.3, -27.2))
        corbels(w, 12.35)
        n, start = 4, 1.2 if s > 0 else .4
        bay = (w.length-1.6)/n
        for i in range(n+1):
            if i == (0 if s > 0 else n):
                continue            # the front turret takes this corner
            buttress(w, start+i*bay, .85, [(5.6, 1.25), (9.9, .7)])
        for i in range(n):
            lancet(w, start+(i+.5)*bay, 3.3, 1.85, 7.3, ROOM if (i+(s > 0)) % 4 == 1 else DARK)
        # transept flank walls
        for q in (-1, 1):
            x0, x1 = 10.3, 17.6 if s > 0 else 18.5
            p, r = (s*x0, q*5.9), (s*x1, q*5.9)
            w = m.wall(p, r) if s*q < 0 else m.wall(r, p)
            corbels(w, 15.75)
            lancet(w, w.length/2, 5, 1.7, 7.9, DARK)
        # great transept window and paired corner piers
        x = 17.8 if s > 0 else -18.7
        w = m.wall((x, -5.9), (x, 5.9)) if s > 0 else m.wall((x, 5.9), (x, -5.9))
        lancet(w, 5.9, 10.3, 4.3, 8.9, ROOM if s > 0 else DARK, lights=4)
        if m.detail:
            pts = circle(5.9, 16.9, .95, 12)
            for a, b in zip(pts, pts[1:]+pts[:1]):
                m.beam(w.pt(*a, .2), w.pt(*b, .2), .07, TRIM, 4)
        corbels(w, 9.1, 1.1, 1.1)
        for u in (.5, w.length-.5):
            buttress(w, u, 1, [(7.4, 1.2), (14.6, .65)])
        for u in (2.4, 9.4):
            lancet(w, u, 2.6, 1.05, 4.6, DARK, lights=1)
    # low gabled east entrance
    y, x0, x1 = -.1, 17.6, 20.6
    m.box((x0+x1)/2, y, BASE, x1-x0, 4.4, 3.9-BASE, WALL, top=False, bottom=False)
    for q in (-1, 1):
        c = [(x0, y, 6), (x1+.15, y, 6), (x1+.15, y+q*2.4, 3.75), (x0, y+q*2.4, 3.75)]
        m.quad(*(c if q < 0 else c[::-1]), SLATE)
    m.tri((x1, y-2.2, 3.9), (x1, y+2.2, 3.9), (x1, y, 5.95), WALL)
    w = m.wall((x1, y-2.2), (x1, y+2.2))
    lancet(w, 2.2, .25, 2.2, 4.1, STONE, lights=1)
    pointed(w, 2.2, .25, 1.7, 3.3, WOOD, .2, 3)
    m.light(x1+1.2, y, 3, 5, "ffc27c")


def chevet(m):
    """Three polygonal chapels on each side, then the long Lady Chapel."""
    eave, r = 10.65, 4.45
    for s in (-1, 1):
        for k, (x, y, apex) in enumerate(((10.7, 14.75, 15.15), (10.7, 21.1, 15.15), (8.5, 25.4, 15.5))):
            ring = circle(s*x, y, r, 8, pi/8)
            m.prism(ring, BASE, eave, WALL, cap=False)
            hood = circle(s*x, y, r+.25, 8, pi/8)
            for a, b in zip(hood, hood[1:]+hood[:1]):
                m.tri((*a, eave), (*b, eave), (s*x, y, apex), SLATE)
            if k < 2:               # short ridge back to the main slope
                for q in (-1, 1):
                    c = [(s*8.6, y, apex), (s*x, y, apex), (s*x, y+q*r*.99, eave), (s*8.6, y+q*r*.99, eave)]
                    m.quad(*(c if s*q < 0 else c[::-1]), SLATE)
            for j, w in enumerate(m.walls(ring)):
                nx, ny = w.sn, -w.cs
                if nx*s < .5 if k < 2 else (nx*s < -.2 or ny < .2):
                    continue
                w.box(w.length/2, eave-.45, w.length, .24, .4, TRIM, .08)
                lancet(w, w.length/2, 3.4, 1.35, 5.4,
                       ROOM if (j+k*3+(s > 0)) % 7 == 2 else DARK)
                if m.detail:
                    buttress(w, .05, .5, [(7.6, .5)])
    # Lady Chapel
    h, eave, top = 6.1, 13.25, 20.3
    ring = [(-h, 24.8), (h, 24.8)]+[(h*cos(pi*i/5), 36.4+h*sin(pi*i/5)) for i in range(6)]
    m.prism(ring, BASE, eave, WALL, cap=False)
    k = 1.045
    over = [(x*k, 36.4+(y-36.4)*k if y > 30 else y) for x, y in ring]
    apex = (0, 35.6, top)
    for a, b in zip(over[2:], over[3:]):
        m.tri((*a, eave), (*b, eave), apex, SLATE)
    back = (0, 24.8, top)
    m.quad((*over[1], eave), (*over[2], eave), apex, back, SLATE)
    m.quad((*over[-1], eave), (*over[0], eave), back, apex, SLATE)
    for j, w in enumerate(m.walls(ring)):
        if j == 0 or w.length < .1:
            continue
        corbels(w, eave-.75, 0, 0)
        if w.length > 6:
            for u in ((8.1,) if j == 1 else (w.length-8.1,)):
                lancet(w, u, 4, 1.7, 7.4, DARK)
        else:
            lancet(w, w.length/2, 4, 1.55, 7.4, ROOM if j == 4 else DARK)
        buttress(w, .1 if j > 1 else w.length-.1, .65, [(6, .95), (10, .5)])


def turret(m, x, y):
    """Octagonal stair turret beside the tower, with an open lantern."""
    n = 8
    q = pi/8
    m.column(x, y, BASE, 1.95, 3.2-BASE, WALL, n, phase=q)
    m.column(x, y, 3.2, 1.62, 17.1, WALL, n, phase=q, cap=False)
    for z, r in ((14.5, 1.74), (20.1, 1.9)):
        m.column(x, y, z, r, .4, TRIM, n, phase=q)
    m.column(x, y, 20.5, .85, 3.4, SHADE, n, phase=q, cap=False)
    ring = circle(x, y, 1.55, n, q)
    for px, py in ring:
        if m.detail:
            m.column(px, py, 20.5, .17, 2.5, STONE, 5, cap=False)
        else:
            m.box(px, py, 20.5, .34, .34, 2.5, STONE, top=False, bottom=False)
    for w in m.walls(ring):
        L = w.length
        m.quad(w.pt(0, 22.6), w.pt(L, 22.6), w.pt(L, 23.3), w.pt(0, 23.3), STONE)
        m.tri(w.pt(0, 23.3, .04), w.pt(L, 23.3, .04), w.pt(L/2, 24.7, .04), STONE)
    m.column(x, y, 23.3, 1.5, 7.2, SPIRE, n, .2, phase=q)
    m.column(x, y, 30.5, .36, .3, TRIM, 6)
    m.column(x, y, 30.8, .2, .9, STONE, 6, .08)
    cross(m, x, y, 31.6, 1, .07, TRIM)
    if m.detail:
        for j, w in enumerate(m.walls(circle(x, y, 1.62, n, q))):
            for z in ((4.2, 10.6, 16) if j % 2 else (7.4, 16)):
                lancet(w, w.length/2, z, .38, 1.9, DARK, lights=1)


def tower(m):
    hw = 4.35
    plan = rectangle(0, TY, 2*hw, 2*hw)
    m.prism(plan, BASE, 34.2, WALL, cap=False)
    walls = m.walls(plan)                      # south, east, north, west
    for j, w in enumerate(walls):
        c = hw
        # upper bell opening and wide wall gable
        if j == 2:
            lancet(w, c, 26.2, 2.6, 6, LOUVRE, lights=2, slats=7)
        else:
            lancet(w, c, 23.2, 2.7, 9.1, LOUVRE, lights=2, slats=12)
            lancet(w, c, 11.5, 2.8, 8.8, LOUVRE, lights=2, slats=11)
            for z in (10.3, 21.6):
                corbels(w, z, 1, 1)
        m.tri(w.pt(.5, 32.6, .1), w.pt(8.2, 32.6, .1), w.pt(c, 37.5, .1), WALL)
        coping(m, w.pt(.6, 32.8, .22), w.pt(c, 37.6, .22), w.pt(8.1, 32.8, .22), .5)
        if j in (1, 3):
            lancet(w, c, 2.6, 1.3, 5, DARK, lights=1)
        # corner piers step in with height
        for u in (.62, 2*hw-.62):
            if j == 2:
                buttress(w, u, 1.3, [(36.4, .35)], z=20)
            else:
                buttress(w, u, 1.3, [(10.6, 1.05), (20.4, .7), (29.2, .42), (36.4, .3)])
    # parapet, skirt roof and square clock stage
    m.prism(plan, 34.2, 36.6, STONE, cap=False)
    r = 2.85
    inner = rectangle(0, TY, 2*r, 2*r)
    m.prism(plan, 36.6, 39.3, SPIRE, cap=False, roof=inner)
    m.prism(inner, 36.7, 43.8, STONE, cap=False)
    for sx in (-1, 1):
        for sy in (-1, 1):
            m.box(sx*3.95, TY+sy*3.95, 35, 1.35, 1.35, 2.5, WALL, top=TRIM)
            pinnacle(m, sx*3.95, TY+sy*3.95, 37.5, .58, 40.2, 45.3)
            m.box(sx*2.75, TY+sy*2.75, 38, .75, .75, 6.2, STONE)
            pinnacle(m, sx*2.75, TY+sy*2.75, 44.2, .33, 45.3, 49)
    for w in m.walls(inner):
        m.tri(w.pt(.3, 43.4, .16), w.pt(2*r-.3, 43.4, .16), w.pt(r, 46.6, .16), STONE)
        m.quad(w.pt(.3, 38.8, .16), w.pt(2*r-.3, 38.8, .16), w.pt(2*r-.3, 43.4, .16), w.pt(.3, 43.4, .16), STONE)
        # gable roof returning into the spire
        for a, b in ((0, 1), (1, 0)):
            u = .3 if a == 0 else 2*r-.3
            t = [w.pt(u, 43.4, .16), w.pt(r, 46.6, .16), w.pt(r, 46.6, -1.6)]
            m.tri(*(t[::-1] if a else t), SPIRE)
        coping(m, w.pt(.3, 43.4, .2), w.pt(r, 46.65, .2), w.pt(2*r-.3, 43.4, .2), .34)
        lancet(w, r, 39.7, 2.1, 5.1, LOUVRE, .2, 2, TRIM, 5)
        if m.detail:
            w.clock(r, 43.1, .88, .48, washed("eceadf"), "39434b")
        else:
            pts = circle(r, 43.1, .88, 10)
            for a, b in zip(pts, pts[1:]+pts[:1]):
                m.tri(w.pt(r, 43.1, .42), w.pt(*a, .42), w.pt(*b, .42), washed("eceadf"))
    # tapering octagonal spire, arcaded collar, upper spire and cross
    q = pi/8
    m.column(0, TY, 43.6, 3.2, 10.1, SPIRE, 8, 1.72, phase=q, cap=False)
    m.column(0, TY, 53.7, 1.7, .4, TRIM, 8, 2, phase=q)
    m.column(0, TY, 54.1, 1.72, 1.3, STONE, 8, phase=q, cap=False)
    m.column(0, TY, 55.4, 1.95, .4, TRIM, 8, phase=q)
    m.column(0, TY, 55.8, 1.48, 8.3, SPIRE, 8, .62, phase=q, cap=False)
    if m.detail:
        for w in m.walls(circle(0, TY, 1.72, 8, q)):
            for u in (.35, .97):
                w.arch(u, 54.25, .4, .95, SHADE, .05, 5)
        lo, hi = circle(0, TY, 3.22, 8, q), circle(0, TY, 1.74, 8, q)
        for a, b in zip(lo, hi):
            m.beam((*a, 43.6), (*b, 53.7), .085, STONE, 4)
        lo, hi = circle(0, TY, 1.5, 8, q), circle(0, TY, .64, 8, q)
        for a, b in zip(lo, hi):
            m.beam((*a, 55.8), (*b, 64.1), .07, STONE, 4)
    m.column(0, TY, 64.1, .62, .4, TRIM, 8, .98, phase=q)
    m.column(0, TY, 64.5, .62, .7, STONE, 8, .5, phase=q)
    m.column(0, TY, 65.2, .5, .9, SPIRE, 8, .16, phase=q)
    m.box(0, TY, 65.9, .26, .26, 3.35, GOLD)
    m.box(0, TY, 68.05, 2.2, .26, .27, GOLD)


def portal(m):
    """Projecting gabled entrance on the south face of the tower."""
    f = TY-4.35
    w = m.wall((-4.35, f), (4.35, f))
    c = 4.35
    # projecting gable between the front piers
    d = 1.25
    a, b, t = 1.3, 7.4, 9.9
    m.quad(w.pt(a, BASE, d), w.pt(b, BASE, d), w.pt(b, 6.2, d), w.pt(a, 6.2, d), WALL)
    m.tri(w.pt(a, 6.2, d), w.pt(b, 6.2, d), w.pt(c, t, d), WALL)
    m.quad(w.pt(a, 6.2, d), w.pt(c, t, d), w.pt(c, t, 0), w.pt(a, 6.2, 0), TRIM)
    m.quad(w.pt(c, t, d), w.pt(b, 6.2, d), w.pt(b, 6.2, 0), w.pt(c, t, 0), TRIM)
    for u, q in ((a, -1), (b, 1)):
        g = [w.pt(u, BASE, d), w.pt(u, BASE, 0), w.pt(u, 6.2, 0), w.pt(u, 6.2, d)]
        m.quad(*(g if q > 0 else g[::-1]), WALL)
    coping(m, w.pt(a, 6.2, d), w.pt(c, t, d), w.pt(b, 6.2, d), .4)
    n = 5 if m.detail else 2
    orders = [(4.9, 7.6, TRIM), (4.3, 7.0, STONE), (3.75, 6.5, TRIM), (3.2, 6.0, STONE)]
    for i, (wd, h, tint) in enumerate(orders if m.detail else orders[::3]):
        pointed(w, c, 0, wd, h, tint, d+.07+i*.07, n)
    pointed(w, c, 0, 2.7, 5.5, DARK, d+.36, n)
    w.panel(c, .05, 2.5, 2.95, WOOD, d+.42)
    if m.detail:
        w.box(c, .05, .1, .08, 2.95, STONE, d+.44)
        w.box(c, 3, 2.7, .12, .2, TRIM, d+.44)
        for u in (.62, 8.08):
            m.tri(w.pt(u-.8, 4.7, 1.12), w.pt(u+.8, 4.7, 1.12), w.pt(u, 6.4, 1.12), TRIM)
    for x in (-2.3, 2.3):
        m.light(x, f-2.4, 3.2, 6, "ffc27c")
    # facade beside the tower: round light, lancet and small door
    for s in (-1, 1):
        g = m.wall((-10.3, -28), (-4.35, -28)) if s < 0 else m.wall((4.35, -28), (10.3, -28))
        u = 2.95+(.45 if s < 0 else -.45)
        lancet(g, u, 5.4, 1.25, 4.6, ROOM if s > 0 else DARK, lights=1)
        lancet(g, u, .2, 1.25, 3.3, WOOD, lights=1)
        g.arch(u, 11.4, 1.3, 1.3, TRIM, .08, 8)
        pts, k = circle(u, 12.05, .75, 10), (u, 12.05)
        for a, b in zip(pts, pts[1:]+pts[:1]):
            m.tri(g.pt(*k, .14), g.pt(*a, .14), g.pt(*b, .14), DARK)


def build(m):
    main_roofs(m)
    aisles(m)
    chevet(m)
    tower(m)
    portal(m)
    for s in (-1, 1):
        turret(m, s*9.9, -29.4)
    # The survey datum at the tower lies .25 m below the terrain at PLACE.
    m.faces = [tuple((x, y, z-.25) for x, y, z in f[:3])+f[3:] for f in m.faces]
    m.lights = [(x, y, z-.25, *rest) for x, y, z, *rest in m.lights]
