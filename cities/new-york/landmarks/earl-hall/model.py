"""Brick octagon under a copper dome, with a Doric porch facing the campus."""
from math import cos, hypot, pi, sin, tau
from art import (ashlar, brick, circle, edges, glass, lit, metal,
                 rectangle, standing_seam, window)

# Origin on the dome axis. Local +X runs down the front steps toward Low Library.
PLACE = dict(name="Earl Hall", at=[-73.962727, 40.80861], angle=-28.9,
             group="landmark", order=130, detail=60, view=[5, 0, 12.5, 19.25, 54, -42],
             anchor=[0, 0, 34.6], replace=[[2.6, 0, 8, 8]],
             clear=[[(-14.5, -10), (20, -10), (20, -7), (29.4, -7), (29.4, 7),
                     (20, 7), (20, 10), (-14.5, 10)]])

BRICK = brick("a56c5b")
BLIND = brick("8b584a")
STONE = ashlar("e6dcc6")
TRIM = "e6dbc6"
GRANITE = ashlar("c3beb4")
STEP = "cfc8ba"
COPPER = standing_seam("7fa797")
DOME = "b4c9bc"
PATINA = "8db3a1"
DARK = glass("46535a")
BRONZE = metal("4d5a52")
FRAME = "efe8d8"

# Survey eaves, ridge, attic, drum and dome levels in metres.
EAVE, RIDGE, ATTIC, DRUM = 15.0, 17.6, 19.9, 23.3
BELT = 4.0
HALF = 7.3          # half width of a wing roof including its cornice
PLAN = [(17.9, -6.85), (17.9, 6.85), (8.8, 6.85), (7.1, 8.9), (-7.1, 8.9), (-8.8, 6.85),
        (-13.6, 6.85), (-13.6, -6.85), (-8.8, -6.85), (-7.1, -8.9), (7.1, -8.9), (8.8, -6.85)]
# Rooms in use after dark, by wall, bay and storey.
OCCUPIED = {(0, 2, 1), (2, 0, 0), (3, 1, 2), (3, 2, 1), (6, 1, 1), (9, 0, 1),
            (9, 1, 2), (11, 0, 1), (11, 1, 2)}


def grow(ring, d):
    """Offset every edge outward by the same distance, keeping sharp corners."""
    out = []
    for p, q, r in zip(ring[-1:]+ring[:-1], ring, ring[1:]+ring[:1]):
        a, b = hypot(q[0]-p[0], q[1]-p[1]), hypot(r[0]-q[0], r[1]-q[1])
        n = ((q[1]-p[1])/a, (p[0]-q[0])/a)
        k = ((r[1]-q[1])/b, (q[0]-r[0])/b)
        s = d/(1+n[0]*k[0]+n[1]*k[1])
        out.append((q[0]+s*(n[0]+k[0]), q[1]+s*(n[1]+k[1])))
    return out


def opening(m, w, s, z, width, h, bright, trim=True):
    w.panel(s, z, width, h, window("d8bd8d") if bright else DARK, .06)
    if not m.detail:
        return
    if trim:
        w.box(s, z-.24, width+.5, .3, .24, TRIM, .1)
        w.panel(s, z+h, width+.55, .4, TRIM, .07)
    w.panel(s, z+h*.5-.05, width, .1, FRAME, .1)
    for side in (-1, 1):
        w.panel(s+side*(width/2-.05), z, .1, h, FRAME, .1)


def bays(m, w, number, stops, width=1.35, blind=False, ground=True):
    for j, s in enumerate(stops):
        if ground:
            opening(m, w, s, 1.15, width*.92, 1.75, (number, j, 0) in OCCUPIED, False)
        opening(m, w, s, 4.85, width, 2.75, (number, j, 1) in OCCUPIED)
        w.panel(s, 8.35, width+.1, .8, TRIM, .09)
        if blind:
            w.panel(s, 9.75, width, 2.15, BLIND, .05)
        else:
            opening(m, w, s, 9.75, width, 2.1, (number, j, 2) in OCCUPIED)


def pilasters(m, w, stops, width=.75):
    for s in stops:
        w.box(s, BELT, width, .3, 8.7, BRICK, .1)
        if m.detail:
            w.box(s, BELT, width+.16, .42, .3, TRIM, .12)
            w.box(s, 12.35, width+.16, .42, .35, TRIM, .12)


def frame(side):
    """Facade axes: u to the viewer's right, v outward, z up."""
    c, s = ((1, 0), (0, 1), (-1, 0), (0, -1))[side]
    return lambda u, v, z: (v*c-u*s, v*s+u*c, z)


def gable(m, side, half, back, front, face, base, top, brickwork=True):
    p = frame(side)
    m.quad(p(half, front, base), p(half, back, base), p(0, back, top), p(0, front, top), COPPER)
    m.quad(p(0, front, top), p(0, back, top), p(-half, back, base), p(-half, front, base), COPPER)
    if not brickwork:
        m.tri(p(-half, front, base), p(half, front, base), p(0, front, top), TRIM)
        return
    d = .52
    inner = half*(1-d/(top-base))
    m.tri(p(-inner, face, base), p(inner, face, base), p(0, face, top-d), BRICK)
    m.quad(p(inner, front, base), p(half, front, base), p(0, front, top), p(0, front, top-d), TRIM)
    m.quad(p(-half, front, base), p(-inner, front, base), p(0, front, top-d), p(0, front, top), TRIM)
    m.quad(p(inner, front, base), p(0, front, top-d), p(0, face, top-d), p(inner, face, base), TRIM)
    m.quad(p(-inner, face, base), p(0, face, top-d), p(0, front, top-d), p(-inner, front, base), TRIM)


def frieze(m, w, s, out, spread):
    """Triglyphs flank a plain diamond. The carved name is omitted."""
    if not m.detail:
        return
    for k in (-1, 1):
        for i in range(3):
            for t in (-.17, 0, .17):
                w.panel(s+k*spread*(.42+.27*i)+t, 13.5, .1, .85, TRIM, out)
    c = [w.pt(s-1.0, 13.93, out), w.pt(s, 13.6, out), w.pt(s+1.0, 13.93, out), w.pt(s, 14.26, out)]
    m.quad(*c, TRIM)


def crown(m):
    attic = [(8.9, -6.75), (8.9, 6.75), (7.0, 8.55), (-7.0, 8.55),
             (-8.9, 6.75), (-8.9, -6.75), (-7.0, -8.55), (7.0, -8.55)]
    m.prism(attic, 14.9, 19.35, BRICK, cap=False)
    if m.detail:
        for z in (18.3, 18.65, 19.0):
            m.prism(grow(attic, .06), z, z+.12, BLIND, bottom=True)
    m.prism(grow(attic, .2), 19.35, 19.62, TRIM, cap=False, bottom=True)
    m.prism(grow(attic, .42), 19.62, ATTIC, TRIM, "a9b9ae", bottom=True)

    r, n = 7.95, 20
    drum = circle(0, 0, r, n, -pi/n)
    m.prism(circle(0, 0, 8.2, n, -pi/n), ATTIC, 20.4, TRIM)
    m.prism(drum, 20.4, 22.7, BRICK, cap=False)
    for i, w in enumerate(m.walls(drum)):
        a = tau*i/n
        x, y = drum[i]
        m.box(x, y, 20.4, .3, .42, 2.3, BRICK if m.detail else TRIM, a-pi/n, top=False, bottom=False)
        if m.detail:
            m.box(x, y, 22.42, .4, .52, .28, TRIM, a-pi/n, top=False)
            m.box(x, y, 20.4, .4, .52, .2, TRIM, a-pi/n, bottom=False)
        # Ten round windows alternate with ten round stone panels.
        c, k = w.length/2, 14 if m.detail else 8
        for radius, tint, out in ((.8, TRIM, .06), (.52, DARK, .12))[:1 if i % 2 else 2]:
            rim = [w.pt(c+radius*cos(tau*j/k), 21.52+radius*sin(tau*j/k), out) for j in range(k)]
            mid = w.pt(c, 21.52, out)
            for p, q in edges(rim):
                m.tri(mid, p, q, tint)
    s = 40 if m.detail else 20
    ring = circle(0, 0, 8.12, s)
    m.prism(ring, 22.7, 23.0, TRIM, cap=False, bottom=True)
    m.prism(circle(0, 0, 8.36, s), 23.0, DRUM, TRIM, PATINA, bottom=True)
    # Shallow steps at the haunch, then the measured curve of the shell.
    profile = [(7.95, DRUM), (7.75, 23.62), (7.4, 23.66), (7.3, 23.98), (6.95, 24.02), (6.85, 24.32)]
    if not m.detail:
        profile = [(7.95, DRUM), (7.0, 24.15)]
    shell = [(6.15, 24.95), (5.2, 25.8), (4.15, 26.7), (3.25, 27.3), (2.5, 27.75), (1.6, 28.1)]
    m.lathe(0, 0, profile+(shell if m.detail else shell[1::2]), DOME, s)
    if m.detail:
        # Four broad panels and four narrow ones.
        for i in range(4):
            for off in (-.17, .17):
                a = tau*(i+.5)/4+off
                path = [(q*cos(a), q*sin(a), z+.03) for q, z in [(6.85, 24.32)]+shell]
                m.rail(path, .07, PATINA, 4)

    m.column(0, 0, 28.0, 1.5, .45, PATINA, 16 if m.detail else 8)
    m.column(0, 0, 28.45, .95, 2.25, DARK if m.detail else PATINA, 8, cap=False, phase=pi/8)
    if m.detail:
        for i in range(8):
            a = tau*(i+.5)/8
            m.box(.95*cos(a), .95*sin(a), 28.45, .3, .34, 2.25, PATINA, a, top=False, bottom=False)
        for i in range(4):
            a = tau*(i+.5)/4
            m.box(1.2*cos(a), 1.2*sin(a), 28.45, .5, .22, .5, PATINA, a, bottom=False)
    m.column(0, 0, 30.7, 1.08, .4, PATINA, 16 if m.detail else 8, cap=False)
    m.column(0, 0, 31.1, 1.3, .3, PATINA, 16 if m.detail else 8)
    m.lathe(0, 0, [(1.0, 31.4), (.52, 31.8), (.3, 32.4), (.22, 33.0)], PATINA, 12 if m.detail else 6)
    m.ellipsoid(0, 0, 33.45, .5, .5, .55, PATINA, 10 if m.detail else 6, 6 if m.detail else 4)


def porch(m):
    m.box(19.05, 0, -3, 2.3, 12.4, 6.75, GRANITE, bottom=False)
    m.box(19.1, 0, 3.75, 2.4, 12.5, .25, STEP, bottom=False)
    for y in (-5.1, -1.7, 1.7, 5.1):
        n = 20 if m.detail else 8
        m.column(19.3, y, BELT, .7, .2, STONE, n)
        m.column(19.3, y, 4.2, .56, 8.05, STONE, n, .44, cap=False)
        if m.detail:
            for i in range(20):         # dark flutes
                a = tau*(i+.5)/20
                lo, hi, h = .562, .444, .045
                m.quad(*[(19.3+q*cos(a+t), y+q*sin(a+t), z) for q, t, z in
                         ((lo, -h, 4.3), (lo, h, 4.3), (hi, h, 12.2), (hi, -h, 12.2))], "c9bfa9")
        m.column(19.3, y, 12.25, .44, .28, TRIM, n, .68, cap=False)
        m.box(19.3, y, 12.53, 1.42, 1.42, .22, TRIM)
    # Entablature over the columns, projecting from the wing.
    m.box(18.95, 0, 12.75, 2.0, 11.7, .65, TRIM, top=False)
    m.box(18.9, 0, 13.4, 1.98, 11.6, 1.1, STONE, top=False, bottom=False)
    frieze(m, m.wall((19.89, -5.8), (19.89, 5.8)), 5.8, .04, 5.5)
    base = EAVE+(HALF-6.4)*(RIDGE-EAVE)/HALF
    m.box(19.32, 0, 14.5, 2.06, 12.8, base-14.5, TRIM)
    gable(m, 0, 6.4, 18.35, 20.35, 19.8, base, RIDGE)
    if m.detail:
        for y, z in ((-6.1, base+.1), (0, RIDGE), (6.1, base+.1)):
            m.box(20.05, y, z-.05, .45, .7, .35, TRIM)
            m.ellipsoid(20.05, y, z+.6, .16, .42, .42, TRIM, 8, 4)

    # Twenty-two granite risers between stepped cheek walls.
    count = 22 if m.detail else 7
    run = 7.26/count
    m.box(20.75, 0, -1.5, 1.1, 9.8, 5.5, STEP, bottom=False)
    for j in range(count-1):
        m.box(21.3+(j+.5)*run, 0, -1.5, run, 9.8, 5.5-(j+1)*4/count, STEP, bottom=False)
    for k in (-1, 1):
        y = k*5.6
        for x0, x1, z in ((20.3, 23.1, 4.15), (23.1, 25.9, 2.75), (25.9, 28.8, 1.35)):
            m.box((x0+x1)/2, y, -1.5, x1-x0, 1.4, z+1.25, GRANITE, bottom=False, top=False)
            m.box((x0+x1)/2, y, z-.25, x1-x0, 1.6, .25, STEP)
        # Torchere: one globe above four.
        x, z = 21.9, 4.15
        n = 10 if m.detail else 5
        m.box(x, y, z, .95, .95, .35, BRONZE)
        m.lathe(x, y, [(.42, z+.35), (.24, z+.9), (.2, z+2.3), (.32, z+2.45)], BRONZE, n)
        globe = lit("ffe2ae")
        m.ellipsoid(x, y, z+3.0, .24, .24, .24, globe, 8 if m.detail else 5, 5 if m.detail else 3)
        if m.detail:
            for i in range(4):
                a = tau*i/4
                q = (x+.44*cos(a), y+.44*sin(a), z+2.7)
                m.beam((x, y, z+2.4), q, .05, BRONZE, 4)
                m.ellipsoid(*q, .19, .19, .19, globe, 7, 4)
            m.rail([(21.2, k*1.3, 4.95), (28.4, k*1.3, 1.0)], .035, BRONZE, 4)
            for t in (0, .5, 1):
                a, b = 21.2+7.2*t, 4.95-3.95*t
                m.beam((a, k*1.3, b-.95), (a, k*1.3, b), .03, BRONZE, 4)
        m.light(x, y, z+3.0, 7, "ffc680")


def build(m):
    m.prism(grow(PLAN, .16), -3, 3.55, GRANITE, cap=False)
    m.prism(grow(PLAN, .27), 3.55, BELT, TRIM, bottom=True)
    m.prism(PLAN, BELT, 12.75, BRICK, cap=False)
    m.prism(grow(PLAN, .15), 12.75, 13.4, TRIM, cap=False, bottom=True)
    m.prism(grow(PLAN, .08), 13.4, 14.45, STONE, cap=False)
    if m.detail:
        m.prism(grow(PLAN, .25), 14.45, 14.7, TRIM, cap=False, bottom=True)
    m.prism(grow(PLAN, .45), 14.7 if m.detail else 14.45, EAVE, TRIM, COPPER, bottom=True)

    walls = m.walls(PLAN)
    # East front, behind the porch.
    w = walls[0]
    mid = w.length/2
    for j, s in ((0, mid-3.4), (2, mid+3.4)):
        opening(m, w, s, 4.4, 1.6, 3.2, (0, j, 1) in OCCUPIED)
        w.panel(s, 8.2, 1.7, .85, TRIM, .09)
    for j in range(3):
        opening(m, w, mid+3.4*(j-1), 9.65, 1.5, 2.2, (0, j, 2) in OCCUPIED)
    w.box(mid, BELT, 2.6, .3, 3.9, TRIM, .1)
    w.panel(mid, 4.15, 1.75, 3.15, glass("3f3a35"), .28)
    w.box(mid, 7.9, 2.9, .5, .25, TRIM, .2)
    w.panel(mid, 8.2, 2.5, .95, TRIM, .09)
    pilasters(m, w, (.45, w.length-.45), .9)

    for i in (1, 11):                       # two-bay sides of the campus wing
        w = walls[i]
        bays(m, w, i, [w.length*.27, w.length*.73])
        pilasters(m, w, (.4, w.length/2, w.length-.4))
    for i in (2, 4, 8, 10):                 # narrow faces of the octagon
        w = walls[i]
        bays(m, w, i, [w.length/2], 1.05, True)
    for i in (3, 9):                        # three-bay transepts
        w = walls[i]
        mid = w.length/2
        bays(m, w, i, [mid-4.35, mid, mid+4.35], 1.5)
        pilasters(m, w, (.4, mid-2.18, mid+2.18, w.length-.4))
        frieze(m, w, mid, .13, 6.4)
    for i in (5, 7):                        # one-bay sides of the Broadway wing
        w = walls[i]
        bays(m, w, i, [w.length/2])
        pilasters(m, w, (.4, w.length-.4))
    w = walls[6]
    mid = w.length/2
    bays(m, w, 6, [mid-4.1, mid, mid+4.1], 1.55, True, False)
    for k in (-1, 1):
        opening(m, w, mid+4.1*k, 1.15, 1.3, 1.75, False, False)
    pilasters(m, w, (.4, mid-2.05, mid+2.05, w.length-.4))
    frieze(m, w, mid, .13, 6.2)
    w.box(mid, 0, 2.5, .4, 3.4, GRANITE, .25)
    w.panel(mid, .7, 1.7, 2.5, glass("6b4a33"), .47)
    for j in range(4):
        w.box(mid, -2, 3.2, .34, 2.7-.17*j, STEP, .6+.34*j)
    for k in (-1, 1):
        q = w.pt(mid+1.75*k, 2.45, .55)
        if m.detail:
            m.beam(w.pt(mid+1.75*k, 2.05, .12), w.pt(mid+1.75*k, 2.25, .55), .06, BRONZE, 4)
        m.ellipsoid(*q, .2, .2, .2, lit("ffe2ae"), 7 if m.detail else 5, 4 if m.detail else 3)

    if m.detail:                            # later iron fire stair on the north face
        w = walls[3]
        mid = w.length/2
        w.box(mid, 9.45, 2.2, 1.1, .1, BRONZE, .75)
        w.box(mid+4.4, 4.75, 1.6, 1.1, .1, BRONZE, .75)
        for a, b, z0, z1 in ((mid+1.1, mid+3.6, 9.5, 4.8), (mid+3.6, mid+1.1, 4.8, .1)):
            for out in (.3, 1.2):
                m.beam(w.pt(a, z0, out), w.pt(b, z1, out), .07, BRONZE, 4)
            m.beam(w.pt(a, z0+1, 1.25), w.pt(b, z1+1, 1.25), .035, BRONZE, 4)
            for j in range(1, 12):
                t = j/12
                w.box(a+(b-a)*t, z0+(z1-z0)*t, .24, .9, .04, BRONZE, .75)

    gable(m, 0, HALF, 8.6, 18.35, 0, EAVE, RIDGE, False)
    gable(m, 2, HALF, 8.6, 14.05, 13.65, EAVE, RIDGE)
    for side in (1, 3):
        gable(m, side, 7.35, 8.3, 9.35, 8.95, EAVE, RIDGE)
    if m.detail:                            # roof hatch on the campus wing
        m.box(13.6, 0, 16.9, 1.5, 1.5, 1.15, COPPER, top=PATINA, bottom=False)
    crown(m)
    porch(m)
