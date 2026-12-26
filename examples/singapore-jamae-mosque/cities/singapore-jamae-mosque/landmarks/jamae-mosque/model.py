"""Jamae Mosque: a twin-minaret street gate, covered porch and hipped prayer hall.

The local frame faces South Bridge Road on -Y. The hall keeps its own qibla
bearing, about 18 degrees off the street grid.
"""
from math import cos, pi, radians, sin, tau
from art import Model, glass, metal, shingle, warm

TURN = radians(17.72)


def H(a, b):
    """Prayer hall axes: a to the north side, b away from the street."""
    return (a*cos(TURN)-b*sin(TURN), a*sin(TURN)+b*cos(TURN))


def ring(a0, b0, a1, b1):
    return [H(a0, b0), H(a1, b0), H(a1, b1), H(a0, b1)]


HALL = (-12.36, -23.57, 12.36, 23.57)
WING = (-22.74, -2.5, -12.36, 7.6)
PORCH = (-2.1, -36.8, 4.8, -23.57)
GX, GY = 12.8, -39.05  # gate centre, beyond a flat terrace at the porch end
SIZE = .85  # the gate is drawn about its own centre, then set to this scale
WEST, NORTH, FRONT = -11.8, 23.2, -39.95

PLACE = dict(name="Jamae Mosque", at=[103.8453256, 1.2832025], angle=60,
             group="attraction", view=[3, -12, 4, 19.3, 55, 322], detail=54,
             replace=[ring(*HALL), ring(*WING), ring(*PORCH),
                      [(9.3, -40.6), (16.3, -40.6), (16.3, -34.5), (9.3, -34.5)]],
             lot=dict(surface="plaza", ground=[
                 (-12.2, -41), (16.6, -41), (16.6, -25), (23.6, -24), (23.6, 24.5),
                 (8, 24.5), (5.2, 27.3), (-20.5, 20), (-25.5, 1.5), (-22, -11.2),
                 (-12.2, -8.5)]))

GREEN = "98a766"  # smooth painted plaster
SHADE = "78874c"
WHITE = "eeeee2"
CREAM = "e2e4cc"
TRIM = metal("2f6248")
SHUTTER = glass("2b5746")
DARK = glass("26352f")
TILE = shingle("c4623f")
RIDGE = "d99b7c"
LAMP = warm("35604d")


def hip(m, a0, b0, a1, b1, eave, ridge, gable=False):
    """Tiled roof. Its long axis carries the ridge."""
    base = [H(a0, b0), H(a1, b0), H(a1, b1), H(a0, b1)]
    m.prism(base, eave-.3, eave, TRIM, cap=False, bottom=True)
    c = (a0+a1)/2
    run = 0 if gable else (a1-a0)/2
    p, q = (*H(c, b0+run), ridge), (*H(c, b1-run), ridge)
    w, x, y, z = [(*v, eave) for v in base]
    m.quad(x, y, q, p, TILE)
    m.quad(z, w, p, q, TILE)
    m.tri(w, x, p, WHITE if gable else TILE)
    m.tri(y, z, q, TILE)
    if m.detail:
        for a, b in [(p, q)]+([] if gable else [(w, p), (x, p), (y, q), (z, q)]):
            m.beam(a, b, .13, RIDGE, 4)


def arcade(m, wall, bays, top, seed, skip=()):
    """Arched shutters between plastered piers, low grilles under the sills."""
    pitch = wall.length/bays
    for i in range(bays):
        s = (i+.5)*pitch
        if i in skip:
            continue
        paint = LAMP if (i*7+seed*5+i*i)%11 < 2 else SHUTTER
        if m.detail:
            wall.arch(s, .1, 1.94, top-.85, WHITE, .05, 8)
            wall.arch(s, 1.02, 1.5, top-1.98, paint, .1, 8)
            wall.panel(s, .38, .9, .42, SHUTTER, .1)
            for k in range(1, 6):
                r = .74
                mid = wall.pt(s, top-1.71, .13)
                tip = wall.pt(s+r*cos(pi*k/6), top-1.71+r*sin(pi*k/6), .13)
                m.wire(mid, tip, .022, WHITE)
            wall.panel(s, top-1.76, 1.5, .1, TRIM, .13)
        else:
            wall.arch(s, 1.02, 1.5, top-1.98, paint, .08, 3)
    if m.detail:
        for i in range(bays+1):
            s = min(max(i*pitch, .28), wall.length-.28)
            wall.box(s, 0, .52, .4, top-1.65, CREAM, .1)
            wall.box(s, 0, .6, .52, .3, SHADE, .1)
            wall.box(s, top-1.65, .64, .52, .16, WHITE, .1)


def hall(m):
    a0, b0, a1, b1 = HALL
    k = .95
    body = ring(a0+k, b0+k, a1-k, b1-k)
    m.prism(body, 0, 4.25, CREAM, cap=False)
    for j, wall in enumerate(m.walls(body)):
        # The porch and side wing cover a few bays.
        arcade(m, wall, (9, 17, 9, 17)[j], 4.05, j+1,
               {0: (4, 5), 3: (6, 7, 8, 9)}.get(j, ()))
        if m.detail:
            wall.box(wall.length/2, 3.83, wall.length, .3, .16, WHITE, .06)
    hip(m, *HALL, 4.45, 9.5)


def wing(m):
    a0, b0, a1, b1 = WING
    hip(m, a0, b0, a1-2.9, b1, 3.75, 6.0)
    # Lower link between the side pavilion and the hall.
    r = [H(a1-2.9, b0+2.4), H(a1+.9, b0+2.4), H(a1+.9, b1-2.4), H(a1-2.9, b1-2.4)]
    m.prism(r, 3.35, 3.95, TILE, bottom=True)
    core = ring(a0+1.3, b0+1.3, a1-4.2, b1-1.3)
    m.prism(core, 0, 3.5, CREAM, cap=False)
    for j, wall in enumerate(m.walls(core)):
        for i in range(3 if j % 2 else 2):
            n = 3 if j % 2 else 2
            wall.arch(wall.length*(i+.5)/n, .15, 1.25, 2.7,
                      LAMP if (i+j*2) % 7 == 1 else DARK, .06, 6 if m.detail else 3)
    for a in (a0+.35, a1-3.25):
        for b in (b0+.35, (b0+b1)/2, b1-.35):
            m.box(*H(a, b), 0, .42, .42, 3.47, GREEN, TURN, top=False, bottom=False)


def porch(m):
    a0, b0, a1, b1 = PORCH
    hip(m, a0, b0, a1, b1+.9, 3.85, 5.55, gable=True)
    for a in (a0+.4, a1-.4):
        for i in range(5):
            x, y = H(a, b0+1.1+i*(b1-b0-1.7)/4)
            m.column(x, y, 0, .2, 3.56, GREEN, 10 if m.detail else 5, cap=False)
            if m.detail:
                m.column(x, y, 0, .29, .22, SHADE, 10)
                m.column(x, y, 3.3, .29, .25, WHITE, 10)
        if m.detail:
            x, y = H(a, (b0+b1)/2+1.5)
            m.box(x, y, 0, .16, b1-b0-4.4, 1.0, WHITE, TURN)
    m.light(*H((a0+a1)/2, (b0+b1)/2), 2.6, 5.5, "ffd29a")


def octagon(x, y, flat):
    r = flat/2/cos(pi/8)
    return [(x+r*cos(tau*(i+.5)/8), y+r*sin(tau*(i+.5)/8)) for i in range(8)]


def minaret(m, x, y):
    base = octagon(x, y, 2.3)
    m.prism(base, 0, 5.3, GREEN, cap=False)
    for z in (.12, 1.3, 2.5, 3.7, 4.85):
        m.prism(octagon(x, y, 2.44), z, z+.13, WHITE, bottom=m.detail)
    # Seven stages, each a little narrower than the last.
    z = 6.3
    for i in range(7):
        width = 1.92-.075*i
        shaft = octagon(x, y, width)
        m.prism(octagon(x, y, width+.2), z, z+.13, WHITE, bottom=m.detail)
        m.prism(shaft, z+.13, z+1.1, GREEN, cap=False)
        for wall in m.walls(shaft):
            for s in (-.155, .155):
                if m.detail:
                    wall.arch(wall.length/2+s, z+.42, .17, .37, DARK, .025, 4)
                else:
                    wall.panel(wall.length/2+s, z+.42, .16, .34, DARK, .05)
        z += 1.1
    for h, w in ((0, 1.62), (.45, 1.58), (1.12, 1.6)):
        m.prism(octagon(x, y, w), z+h, z+h+.13, WHITE, bottom=m.detail)
    top = octagon(x, y, 1.34)
    m.prism(top, z+.13, z+1.12, GREEN, cap=False)
    if m.detail:
        for wall in m.walls(top):
            wall.panel(wall.length/2, z+.62, .42, .44, DARK, .02)
            for d in (-.21, 0, .21):
                for e in (-1, 1):
                    lo, hi = max(-.21, min(.21, d-e*.21)), max(-.21, min(.21, d+e*.21))
                    m.wire(wall.pt(wall.length/2+lo, z+.84+(lo-d)*e, .04),
                           wall.pt(wall.length/2+hi, z+.84+(hi-d)*e, .04), .018, GREEN)
    # Ribbed onion cap and a turned finial.
    z += 1.25
    n = 16 if m.detail else 8
    m.lathe(x, y, [(.62, z), (.7, z+.24), (.62, z+.55), (.38, z+.84), (.12, z+1.02)], GREEN, n)
    if m.detail:
        for i in range(8):
            c, s = cos(tau*i/8), sin(tau*i/8)
            path = [(x+r*c, y+r*s, z+h) for r, h in ((.63, 0), (.71, .24), (.63, .55), (.39, .84))]
            m.rail(path, .025, SHADE, 4)
    m.lathe(x, y, [(.12, z+1), (.15, z+1.14), (.07, z+1.24), (.11, z+1.36), (.03, z+1.48), (0, z+1.95)],
            metal("4c5140"), 8 if m.detail else 4)


def gate(target):
    m = Model(target.detail)
    draw_gate(m)

    def fit(p):
        return (GX+(p[0]-GX)*SIZE, GY+(p[1]-GY)*SIZE, p[2]*SIZE)
    target.faces += [(fit(a), fit(b), fit(c), tint) for a, b, c, tint in m.faces]
    target.wires += [(fit(a), fit(b), r*SIZE, tint) for a, b, r, tint in m.wires]
    # Flat terrace joining the gate to the gabled porch.
    target.box(GX, -36.1, 4.15, 5.3, 3.9, .3, WHITE, top="c9c8b8")
    for e in (-1, 1):
        target.box(GX+e*2.4, -36.1, 0, .3, 3.0, 4.15, CREAM, top=False, bottom=False)
    target.light(GX, GY-2, 2.7, 5, "ffd6a0")
    target.light(GX, GY-2.3, 8.2, 7, "e8e6b0")


def draw_gate(m):
    front, back = GY-1.35, GY+1.7
    half, w, spring, rise = 2.1, 3.7, 2.75, 1.75
    n = 14 if m.detail else 8
    curve = [(w/2*cos(pi*i/n), spring+rise*sin(pi*i/n)) for i in range(n+1)]
    top = 5.25
    # A real opening, with a rounded soffit through the thickness of the gate.
    for y, side in ((front, 1), (back, -1)):
        def face(points):
            p = [(GX+u*side, y, z) for u, z in points]
            m.quad(*p, WHITE)
        face([(-half, 0), (-w/2, 0), (-w/2, spring), (-half, spring)])
        face([(w/2, 0), (half, 0), (half, spring), (w/2, spring)])
        face([(-half, spring), (-w/2, spring), (-w/2, top), (-half, top)])
        face([(w/2, spring), (half, spring), (half, top), (w/2, top)])
        for (u0, z0), (u1, z1) in zip(curve, curve[1:]):
            face([(u1, z1), (u0, z0), (u0, top), (u1, top)])
    path = [(w/2, 0)]+curve+[(-w/2, 0)]
    for (u0, z0), (u1, z1) in zip(path, path[1:]):
        m.quad((GX+u0, front, z0), (GX+u1, front, z1), (GX+u1, back, z1), (GX+u0, back, z0), CREAM)
    # Side blocks behind the octagonal bastions, then the overhanging hood.
    for e in (-1, 1):
        m.box(GX+e*3.0, GY+.7, 0, 1.8, 2.0, 5.3, GREEN, top=False, bottom=False)
    hood = [(-4.4, .1), (-3.65, -1.8), (-2.35, -1.8), (-1.95, -2.1), (1.95, -2.1),
            (2.35, -1.8), (3.65, -1.8), (4.4, .1), (4.4, 1.75), (-4.4, 1.75)]
    def grown(k):
        return [(GX+u*k, GY+.1+(v-.1)*k) for u, v in hood]
    levels = [(5.2, .93), (5.5, .95), (5.62, 1), (6.08, 1), (6.3, .94)]
    for (z0, k0), (z1, k1) in zip(levels, levels[1:]):
        m.prism(grown(k0), z0, z1, SHADE if z0 < 5.5 else GREEN, cap=False, roof=grown(k1))
    m.cap(grown(.94), 6.3, SHADE)
    m.cap(grown(.93)[::-1], 5.2, SHADE)
    for e in (-1, 1):
        minaret(m, GX+e*2.95, GY-.35)
    screen(m, GY-.4)
    # Stepped shoulder on the forecourt side, with a blank notice panel.
    m.box(GX-4.65, GY-.2, 0, 1.5, .5, 6.1, GREEN)
    m.box(GX-5.85, GY-.2, 0, .95, .5, 4.4, GREEN)
    if m.detail:
        m.wall((GX-5.3, GY-.45), (GX-4, GY-.45)).panel(.65, 1, .75, 1.9, "a5854c", .04)


def screen(m, y):
    """Miniature palace front between the minarets, open to the sky."""
    def bar(x, z, w, h, d=.2):
        m.box(GX+x, y, z, w, d, h, WHITE)
    if not m.detail:
        bar(0, 6.3, 4.0, .2)
        for z in (6.95, 7.4):
            bar(0, z, 4.0, .16)
        for x in (-1.75, -1.25, 1.25, 1.75):
            bar(x, 6.5, .16, .9)
        for e in (-1, 1):
            m.quad(*[(GX+e*1.4+u*e*.6*e, y, z) for u, z in ((-1, 7.56), (1, 7.56), (1, 8.1), (-1, 8.1))], WHITE)
    else:
        bar(0, 6.3, 4.0, .18)
        for z in (6.95, 7.42):
            bar(0, z, 4.0, .13, .26)
        for e in (-1, 1):
            for i in range(5):
                bar(e*(.95+i*.24), 6.48, .09, .47)
                bar(e*(.95+i*.24), 7.08, .1, .34)
            # Diamond lattice with a zigzag crest.
            for i in range(4):
                a, b = .88+i*.27, 1.15+i*.27
                for z in (7.55, 7.82):
                    m.beam((GX+e*a, y, z), (GX+e*b, y, z+.27), .042, WHITE, 4)
                    m.beam((GX+e*a, y, z+.27), (GX+e*b, y, z), .042, WHITE, 4)
        for x in (-.3, 0, .3):
            bar(x, 7.55, .1, .3)
        bar(0, 7.85, .8, .12)
        for i in range(3):
            x = -.27+i*.27
            m.beam((GX+x-.13, y, 7.97), (GX+x, y, 8.13), .042, WHITE, 4)
            m.beam((GX+x, y, 8.13), (GX+x+.13, y, 7.97), .042, WHITE, 4)
        for e in (-1, 1):
            bar(e*.32, 6.48, .14, .5)
    for e in (-1, 1):
        x = GX+e*.64
        sides = 10 if m.detail else 6
        m.column(x, y, 6.3, .27, 1.9, WHITE, sides, cap=False)
        m.lathe(x, y, [(.33, 8.15), (.33, 8.28), (.25, 8.32), (.28, 8.45), (.2, 8.64), (0, 8.74)], WHITE, sides)
        if m.detail:
            m.column(x, y, 6.93, .35, .14, WHITE, sides)
            m.column(x, y, 7.41, .35, .14, WHITE, sides)
            m.wall((x-.3, y-.27), (x+.3, y-.27)).arch(.3, 6.52, .16, .34, DARK, .01, 4)


def compound(m):
    """Boundary walls stop at the lot line."""
    left = GX-6.3*SIZE
    length = left-WEST
    m.box((left+WEST)/2, FRONT+.12, 0, length, .24, 2.25, CREAM, top=WHITE)
    m.box(NORTH, 0, 0, .24, 46, 2.7, CREAM, top=WHITE)
    if not m.detail:
        return
    wall = m.wall((WEST, FRONT), (left, FRONT))
    n = 6
    for i in range(n+1):
        wall.box(min(max(length*i/n, .25), length-.25), 0, .5, .4, 2.36, GREEN, .02)
    for i in range(n):
        s, z, r = length*(i+.5)/n, 1.25, .5
        c = wall.pt(s, z, .04)
        for k in range(16):
            p, q = [wall.pt(s+r*cos(tau*j/16), z+r*sin(tau*j/16), .04) for j in (k, k+1)]
            m.tri(c, p, q, SHADE)
            m.beam(p, q, .05, WHITE, 4)
        for d in (-.4, -.2, 0, .2, .4):
            t = (r*r-d*d/2)**.5/2**.5
            for e in (-1, 1):
                m.wire(wall.pt(s+d/2-t, z-e*(d/2+t), .09),
                       wall.pt(s+d/2+t, z+e*(t-d/2), .09), .025, WHITE)
    side = m.wall((NORTH+.12, -23), (NORTH+.12, 23))
    for i in range(12):
        side.box(.3+i*side.length/12.15, 0, .5, .12, 2.6, GREEN, .03)


def build(m):
    hall(m)
    wing(m)
    porch(m)
    gate(m)
    compound(m)
