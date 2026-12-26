"""Masonic Hall, 23A Coleman Street, Singapore. An original simplified rendering.

The street front faces negative Y. The front block, tiled rear hall and glazed
west range follow approximate Open Buildings footprints. Heights are estimates.
Every shield, cartouche and window is left blank, without emblems or lettering.
"""
from math import cos, pi, sin, tau

from art import clear_glass, glass, metal, shingle, warm

PLACE = dict(
    name="Masonic Hall",
    at=[103.8489901, 1.2925798],
    angle=153.2,
    group="attraction",
    view=[0, -3, 6, 20.5, 62, 236],
    detail=60,
    replace=[[-8.6, -14.6, 8.6, 15.4], [8.6, -6, 13.2, 13.5]],
    lot=dict(ground=[[-12.6, -15.9], [9.8, -15.9], [9.8, -7.2], [14.2, -7.2],
                     [14.2, 16.6], [-12.6, 16.6]], surface="plaza"),
)

WALL = "dcc4aa"
SHADE = "b7a493"
JOINT = "b5a08d"
WHITE = "f4f1ea"
TRIM = "f4f1ea"
BLUE = "1f3f93"
BASE = "2f7fc4"
PANE = glass("33424f")
LAMP = warm("33424f")
TILE = shingle("ad5a40")
FLAT = "a9a59c"
IRON = metal("2a2d33")

X = 8.6                         # half width of the front block
FRONT, CENTRE = -14.6, -14.1    # pavilions, and the slightly recessed middle
JOIN, REAR = -1.4, 15.4         # back of the front block, back of the hall
INNER = 3.45                    # inner edge of the two pavilions
MID = (INNER + X) / 2
PORCH = 4.2                     # depth of the open loggia
BELT, UPPER = 5.35, 6.15        # cornice between the storeys
CAP, CORNICE = 10.35, 11.75
RAIL = 12.75
APEX = 13.45
TERRACE = 4.5                   # flat strip west of the tiled roof


def pierced(m, w, z, top, half, spring, s, depth=.7, tint=WALL):
    """A wall with one open arch and visible reveals."""
    n = 12 if m.detail else 6
    a, b = s - half, s + half
    for d, face in ((0, tint), (-depth, SHADE)):
        def quad(*p):
            q = [w.pt(u, v, d) for u, v in p]
            m.quad(*(q if d == 0 else q[::-1]), face)
        quad((0, z), (a, z), (a, top), (0, top))
        quad((b, z), (w.length, z), (w.length, top), (b, top))
        arc = [(s - half * cos(pi * i / n), spring + half * sin(pi * i / n)) for i in range(n + 1)]
        for (u, h), (v, k) in zip(arc, arc[1:]):
            quad((u, h), (v, k), (v, top), (u, top))
    for (u, h), (v, k) in zip(arc, arc[1:]):
        m.quad(w.pt(v, k), w.pt(u, h), w.pt(u, h, -depth), w.pt(v, k, -depth), SHADE)
    m.quad(w.pt(a, z), w.pt(a, z, -depth), w.pt(a, spring, -depth), w.pt(a, spring), SHADE)
    m.quad(w.pt(b, z, -depth), w.pt(b, z), w.pt(b, spring), w.pt(b, spring, -depth), SHADE)
    for u, v in ((0, a), (b, w.length)):
        w.box((u + v) / 2, 0, v - u + .1, depth + .16, 1.05, BASE, -depth / 2)
        if m.detail:
            for i in range(9):
                w.panel((u + v) / 2, 1.42 + i * .44, v - u - .02, .055, JOINT, .02)
            c = (u + v) / 2
            wide = min(.95, v - u - .14)
            w.box(c, 2.65, wide, .1, 1.35, BLUE, .06)          # blank panel
            swag(m, w, c, 4.55, wide, .3)
    if m.detail:
        w.box(s, spring + half - .02, .42, .2, .55, WALL, .06)


def swag(m, w, s, z, width, drop, n=6):
    p = [w.pt(s + width * (i / n - .5), z - drop * sin(pi * i / n), .09) for i in range(n + 1)]
    m.rail(p, .065, TRIM, 4)
    for side in (-.5, .5):
        w.box(s + side * width, z - .42, .12, .1, .5, TRIM, .07)


def pilaster(m, w, s, z, top, width=.42):
    w.box(s, z, width, .24, top - z - .42, WHITE, .08)
    w.box(s, top - .42, width + .16, .34, .42, BLUE, .1)


def pair(m, w, s, gap=.36, out=.12):
    """Two white columns on one base, under a joined blue capital."""
    n = 12 if m.detail else 6
    for side in (-1, 1):
        x, y = w.xy(s + side * gap, out)
        m.column(x, y, UPPER + .3, .285, CAP - UPPER - .3, WHITE, n, .25, cap=False)
        if m.detail:
            m.column(x, y, UPPER + .3, .37, .16, WHITE, n)
    w.box(s, UPPER, 2 * gap + .8, .8, .3, WHITE, out)
    w.box(s, CAP, 2 * gap + .66, .66, .42, BLUE, out)


def bars(w, s, z, width, h, across, up, out):
    for i in range(1, across):
        w.panel(s - width / 2 + width * i / across, z, .05, h, TRIM, out)
    for i in range(1, up):
        w.panel(s, z + h * i / up, width, .05, TRIM, out + .004)


def arched(m, w, s, z, width, h, lit=False, frame=TRIM):
    n = 10 if m.detail else 5
    w.arch(s, z - .1, width + .42, h + .31, frame, .05, n)
    w.arch(s, z, width + .12, h + .06, BLUE, .08, n)
    w.arch(s, z, width, h, LAMP if lit else PANE, .11, n)
    if m.detail:
        bars(w, s, z, width, h - width / 2, 3, 3, .14)
        w.panel(s, z + h - width / 2 - .04, width, .08, TRIM, .15)
        w.box(s, z + h + .02, .26, .2, .55, TRIM, .06)


def square(m, w, s, z, width, h, lit=False, across=4, up=5):
    w.panel(s, z - .1, width + .28, h + .2, TRIM, .05)
    w.panel(s, z, width, h, LAMP if lit else PANE, .09)
    if m.detail:
        bars(w, s, z, width, h, across, up, .12)


def temple_window(m, w, s, lit):
    """Pavilion window with blocked jambs and a small pediment."""
    square(m, w, s, 7.3, 1.2, 2.05, lit)
    if m.detail:
        for i in range(4):
            for side in (-1, 1):
                w.box(s + side * .83, 7.25 + i * .58, .42, .14, .29, TRIM, .06)
        w.box(s, 7.0, 1.9, .24, .14, TRIM, .08)
        w.box(s, 9.35, .32, .2, .45, TRIM, .08)
    a, b, c = (s - 1.15, 9.62), (s + 1.15, 9.62), (s, 10.2)
    m.tri(w.pt(*a, .16), w.pt(*b, .16), w.pt(*c, .16), TRIM)
    if m.detail:
        for p, q in ((a, c), (c, b), (a, b)):
            m.beam(w.pt(*p, .2), w.pt(*q, .2), .075, TRIM, 4)


def venetian(m, w, s, lit):
    """The three-part side window above each loggia arch."""
    w.box(s, 6.9, 3.4, .22, .16, TRIM, .08)
    for side in (-1, 1):
        square(m, w, s + side * 1.15, 7.1, .6, 1.75, False, 2, 4)
        w.box(s + side * .68, 7.05, .2, .2, 1.65, WHITE, .1)
        w.box(s + side * .68, 8.7, .3, .28, .22, BLUE, .1)
        w.box(s + side * 1.2, 8.98, .95, .3, .16, TRIM, .1)
    arched(m, w, s, 7.1, .95, 2.6, lit)
    if m.detail:
        for side in (-1, 1):
            swag(m, w, s + side * 1.1, 10.0, .9, .25)


def oculus(m, w, s, z, lit=False):
    n = 16 if m.detail else 8
    def disc(r, tint, out):
        p = [w.pt(s + r * cos(tau * i / n), z + r * sin(tau * i / n), out) for i in range(n)]
        for i in range(1, n - 1):
            m.tri(p[0], p[i], p[i + 1], tint)
    disc(.76, TRIM, .05)
    disc(.6, BLUE, .08)
    disc(.46, LAMP if lit else PANE, .11)
    if m.detail:
        bars(w, s, z - .32, .66, .64, 4, 4, .14)
        for u, v, a, b in ((0, .72, .2, .42), (0, -1.14, .2, .42), (.93, -.1, .42, .2), (-.93, -.1, .42, .2)):
            w.box(s + u, z + v, a, .16, b, TRIM, .06)


def cornice(m, w, z, a=0, b=None, big=False):
    """Stepped moulding, with dentils close up."""
    b = w.length if b is None else b
    s, run = (a + b) / 2, b - a
    if big:
        w.box(s, CAP + .42, run + .1, .3, .33, WHITE, .02)
        w.box(s, CORNICE - .36, run + .7, .9, .2, WHITE, .15)
        w.box(s, CORNICE - .16, run + .9, 1.1, .16, TRIM, .15)
        low = CORNICE - .54
    else:
        w.box(s, z, run + .1, .3, .3, WHITE, .02)
        w.box(s, z + .5, run + .6, .9, .3, WHITE, .1)
        low = z + .32
    if m.detail:
        n = int(run / .42)
        for i in range(n):
            w.box(a + run * (i + .5) / n, low, .17, .24, .17, TRIM, .24)


def balustrade(m, w, a, b, bays):
    s, run = (a + b) / 2, b - a
    w.box(s, CORNICE, run, .36, .2, WHITE, -.25)
    w.box(s, RAIL - .17, run, .4, .17, WHITE, -.25)
    for i in range(bays + 1):
        w.box(a + run * i / bays, CORNICE, .5, .5, RAIL - CORNICE + .1, WHITE, -.25)
    if m.detail:
        n = int(run / bays / .34)
        for j in range(bays):
            for i in range(n):
                x, y = w.xy(a + run * (j + (i + .75) / (n + .5)) / bays, -.25)
                m.lathe(x, y, [(.06, CORNICE + .2), (.12, CORNICE + .36), (.06, RAIL - .17)], TRIM, 5)
    else:
        w.box(s, CORNICE + .2, run, .1, RAIL - CORNICE - .37, SHADE, -.25)


def pediment(m, x):
    """Raking cornices, a blank oval cartouche and the attic block behind."""
    half, y, z = (X - INNER) / 2 + .42, FRONT - .32, CORNICE
    a, b, c = (x - half, z), (x + half, z), (x, APEX)
    m.tri((a[0], y + .2, z), (b[0], y + .2, z), (c[0], y + .2, APEX - .1), WALL)
    back = FRONT + 1.3
    m.quad((a[0], y, z), (c[0], y, APEX), (c[0], back, APEX), (a[0], back, z), WHITE)
    m.quad((c[0], y, APEX), (b[0], y, z), (b[0], back, z), (c[0], back, APEX), WHITE)
    m.tri((b[0], back, z), (a[0], back, z), (c[0], back, APEX), WHITE)
    d = .3                                            # face of the raking moulding
    for (u, v), (p, q) in ((a, c), (c, b)):
        m.quad((u, y, v - (d if v == z else d)), (p, y, q - d), (p, y, q), (u, y, v), TRIM)
        m.quad((u, y + .2, v - d), (p, y + .2, q - d), (p, y, q - d), (u, y, v - d), SHADE)
    n = 14 if m.detail else 8
    for r, k, out, tint in ((.42, .52, .16, TRIM), (.27, .37, .13, BLUE)):
        p = [(x + r * cos(tau * i / n), y + out, z + .62 + k * sin(tau * i / n)) for i in range(n)]
        for i in range(1, n - 1):
            m.tri(p[0], p[i], p[i + 1], tint)
    m.box(x, FRONT + 1.9, z, X - INNER - .2, 1.5, RAIL - z + .1, WHITE)


def loggia(m):
    n = 14 if m.detail else 7
    back = FRONT + PORCH
    w = m.wall
    for x in (-MID, MID):
        pierced(m, w((x - 2.575, FRONT), (x + 2.575, FRONT)), 0, BELT, 1.35, 3.25, 2.575)
    pierced(m, w((X, FRONT), (X, back)), 0, BELT, 1.2, 3.25, 2.1)
    pierced(m, w((-X, back), (-X, FRONT)), 0, BELT, 1.2, 3.25, 2.1)
    # Paving, ceiling, back wall and the returns beside the middle opening.
    m.quad((-X, FRONT, .2), (X, FRONT, .2), (X, back, .2), (-X, back, .2), "9a7466")
    m.quad((-X, back, 5.2), (X, back, 5.2), (X, FRONT, 5.2), (-X, FRONT, 5.2), "e3ddd2")
    wall = w((-X, back), (X, back))
    wall.panel(X, 0, 2 * X, BELT, WALL, 0)
    wall.panel(X, 0, 2 * X, 1.05, BASE, .03)
    for x in (-INNER, INNER):
        m.box(x, FRONT + .35, 0, .5, .7, BELT, WHITE)
    m.box(0, back - .55, .2, 2.6, 1.1, .85, "9b8a7d")
    if m.detail:
        for i in range(4):
            m.box(0, back - 1.25 - .3 * i, .2, 2.6, .3, .68 - .17 * i, "9b8a7d")
    wall.panel(X, 1.05, 1.9, 3.5, TRIM, .05)
    wall.panel(X, 1.05, 1.4, 2.35, "4a3026", .08)
    wall.panel(X, 3.5, 1.4, .85, LAMP, .08)
    for x in (-2.5, 2.5):
        square(m, wall, X + x, 1.9, 1.1, 2.35, False)
    for x in (-MID, MID):
        wall.arch(X + x, .2, 1.9, 3.9, TRIM, .05, n)
        wall.panel(X + x, .2, 1.4, 2.6, "26345a", .09)
    for x in (-1.45, 1.45):                           # fluted porch columns
        y = CENTRE + .3
        m.box(x, y, 0, .85, .85, 1.05, BASE)
        m.column(x, y, 1.05, .43, .16, WHITE, n)
        m.column(x, y, 1.21, .34, 3.55, WHITE, n, .29, cap=False)
        m.column(x, y, 4.76, .3, .2, BLUE, n, .42)
        m.box(x, y, 4.96, .92, .92, .24, WHITE)
        if m.detail:
            for i in range(14):
                a = tau * i / 14
                m.beam((x + .345 * cos(a), y + .345 * sin(a), 1.25),
                       (x + .295 * cos(a), y + .295 * sin(a), 4.74), .026, SHADE, 3)
    m.box(0, CENTRE + .3, 5.1, 2 * INNER, .8, .3, WHITE)
    if m.detail:                                      # low rails in the front arches
        for x in (-MID, MID):
            m.box(x, FRONT + .35, .95, 2.7, .3, .12, WHITE)
            for i in range(8):
                m.column(x - 1.15 + 2.3 * i / 7, FRONT + .35, .2, .08, .75, TRIM, 5, cap=False)
    m.light(0, FRONT + 2, 4.2, 6, "ffd09a")


def front_block(m):
    w = m.wall
    back = FRONT + PORCH
    # Side walls behind the loggia, then the complete upper storey.
    m.quad((X, back, 0), (X, JOIN, 0), (X, JOIN, BELT), (X, back, BELT), WALL)
    m.quad((-X, JOIN, 0), (-X, back, 0), (-X, back, BELT), (-X, JOIN, BELT), WALL)
    ring = [(-X, FRONT), (-INNER, FRONT), (-INNER, CENTRE), (INNER, CENTRE), (INNER, FRONT),
            (X, FRONT), (X, JOIN), (-X, JOIN)]
    m.prism(ring, BELT, CORNICE, WALL, FLAT)
    left = w((-X, FRONT), (-INNER, FRONT))
    right = w((INNER, FRONT), (X, FRONT))
    mid = w((-INNER, CENTRE), (INNER, CENTRE))
    west = w((X, FRONT), (X, JOIN))
    east = w((-X, JOIN), (-X, FRONT))
    for i, f in enumerate((left, right)):
        cornice(m, f, BELT)
        cornice(m, f, 0, big=True)
        pair(m, f, .72)
        pair(m, f, f.length - .72)
        temple_window(m, f, f.length / 2, i == 0)
        pediment(m, (-MID, MID)[i])
    cornice(m, mid, BELT)
    cornice(m, mid, 0, big=True)
    for i, s in enumerate((1.15, 3.45, 5.75)):
        arched(m, mid, s, 7.45, 1.3, 2.75, i == 1)
        if m.detail:
            swag(m, mid, s, 7.05, 2.2, .35)
    if m.detail:
        for s in (2.3, 4.6):
            swag(m, mid, s, 10.2, .85, .25)
    balustrade(m, mid, .2, mid.length - .2, 3)
    for side, f in ((1, west), (-1, east)):
        at = (lambda s: s) if side > 0 else (lambda s: f.length - s)
        cornice(m, f, BELT)
        cornice(m, f, 0, big=True)
        pair(m, f, at(.72))
        pair(m, f, at(5.3))
        venetian(m, f, at(3.0), side < 0)
        for i, s in enumerate((7.3, 10.6)):
            arched(m, f, at(s), 7.0, 1.1, 2.9, side > 0 and i == 1)
            square(m, f, at(s), 2.2, 1.1, 1.9, side < 0 and i == 0)
        pilaster(m, f, at(9.0), UPPER, CAP + .42)
        pilaster(m, f, at(12.6), UPPER, CAP + .42)
        f.panel(at((PORCH + f.length) / 2), 0, f.length - PORCH, 1.05, BASE, .03)
        a, b = sorted((at(2.8), at(f.length - .3)))
        balustrade(m, f, a, b, 3)
        if m.detail:
            f.box(at(6.35), .6, .12, .14, 10.4, "cdbba9", .1)          # downpipe
    rear = w((X, JOIN), (-X, JOIN))
    balustrade(m, rear, .3, rear.length - .3, 4)


def hall(m):
    """Main meeting room, under a low clay-tiled hip roof with deep eaves."""
    w = m.wall
    eave, top = 10.6, 10.35
    ring = [(-X, JOIN), (X, JOIN), (X, REAR), (-X, REAR)]
    m.prism(ring, 0, top, WALL, FLAT)
    west, rear, east = (w(ring[1], ring[2]), w(ring[2], ring[3]), w(ring[3], ring[0]))
    for f, k in ((west, 1), (east, 0)):
        f.box(f.length / 2, BELT, f.length, .4, .5, WHITE, .08)
        f.panel(f.length / 2, 0, f.length, .85, BASE, .03)
        for i in range(5):
            pilaster(m, f, .5 + (f.length - 1) * i / 4, UPPER - .3, top)
        for i in range(4):
            s = .5 + (f.length - 1) * (i + .5) / 4
            oculus(m, f, s, 8.25, i == 1 + k)
            if k == 0:
                square(m, f, s, 2.2, 1.0, 1.7, i == 2, 3, 4)
            elif m.detail:
                square(m, f, s, 4.5, .9, .6, False, 3, 2)
    for i in range(3):
        s = rear.length * (i + .5) / 3
        square(m, rear, s, 7.2, 1.2, 1.9, i == 2)
        square(m, rear, s, 2.2, 1.2, 1.9, i == 0)
    # West parapet beside the flat roof strip.
    west.box(west.length / 2, top - .1, west.length + .2, .8, .3, WHITE, .1)
    west.box(west.length / 2, top + .2, west.length, .35, .75, WHITE, -.2)
    # Tiled hip, one eave over the east wall.
    x0, x1, y0, y1, ridge = -10.1, TERRACE, JOIN, REAR + .8, 12.95
    cx, r = (x0 + x1) / 2, 6.2
    a, b, c, d = (x0, y0, eave), (x1, y0, eave), (x1, y1, eave), (x0, y1, eave)
    p, q = (cx, y0, ridge), (cx, y1 - r, ridge)
    m.quad(d, a, p, q, TILE)
    m.quad(b, c, q, p, TILE)
    m.tri(c, d, q, TILE)
    m.tri(a, b, p, WALL)
    m.tri(p, b, a, WALL)
    m.quad(a, d, c, b, "7a5a49")                      # soffit
    m.quad((x1, y0, top), (x1, y1, top), c, b, WHITE)
    for u, v in ((d, a), (c, d)):
        m.beam(u, v, .11, "57483f", 4)
    m.beam(p, q, .15, "93452f", 4)
    m.beam(q, c, .12, "93452f", 4)
    m.beam(q, d, .12, "93452f", 4)
    if m.detail:
        for i in range(13):                           # eaves brackets
            y = JOIN + .5 + (REAR - JOIN - 1) * i / 12
            m.beam((-X, y, 9.95), (-9.9, y, eave - .08), .06, "5d4a3f", 4)
    for y in (3.2, 9.0):                              # estimated roof plant
        m.box(6.4, y, top, 1.5, 1.2, 1.0, "c9c8c2")
        if m.detail:
            m.column(6.4, y, top + 1, .42, .06, IRON, 12)


def side_ranges(m):
    # Low glazed entrance range on the west side.
    x0, x1, y0, y1, h = X, 13.2, -6.0, 13.5, 4.2
    m.box((x0 + x1) / 2, (y0 + y1) / 2, 0, x1 - x0, y1 - y0, .9, WHITE)
    ring = [(x0, y0 + .15), (x1 - .15, y0 + .15), (x1 - .15, y1 - .15), (x0, y1 - .15)]
    m.sides(ring, .9, ring, h, glass("66808a"))
    m.box((x0 + x1) / 2 + .1, (y0 + y1) / 2, h, x1 - x0 + .2, y1 - y0 + .5, .22, "dfe3e2", top="aebfc0")
    south, west = m.wall(ring[0], ring[1]), m.wall(ring[1], ring[2])
    for f, n in ((south, 3), (west, 12)):
        for i in range(n + 1):
            if m.detail or i % 3 == 0:
                f.box(f.length * i / n, .9, .08, .1, h - .9, "e9eceb", .04)
        if m.detail:
            f.box(f.length / 2, 2.9, f.length, .08, .07, "e9eceb", .04)
    for i in (2, 6, 7):
        west.panel(west.length * (i + .5) / 12, .95, 1.4, 1.9, warm("66808a"), .02)
    # Small columned side porch by the east drive.
    y, z = -3.2, 3.3
    m.box(-10.15, y, 0, 3.1, 3.4, .45, WHITE)
    m.box(-9.4, y, .45, 1.6, 2.6, z - .45, clear_glass("9db4b5"))
    for v in (-1.4, 1.4):
        for x in (-11.4, -10.4):
            m.box(x, y + v, .45, .22, .22, z - .45, WHITE)
    m.box(-10.15, y, z, 3.3, 3.6, .35, WHITE)
    a, b, c = (-11.8, y + 1.8, z + .35), (-11.8, y - 1.8, z + .35), (-11.8, y, z + 1.0)
    d, e, f = [(-X, p[1], p[2]) for p in (a, b, c)]
    m.tri(a, b, c, WHITE)
    m.quad(b, e, f, c, "c9d2cf")
    m.quad(d, a, c, f, "c9d2cf")


def grounds(m):
    m.cap(PLACE["lot"]["ground"], .04, "b9b2a4")
    for x in (-MID, MID):
        m.box(x, -15.35, .04, 4.6, .5, .5 if m.detail else .6, "4f7d3d")
    for i, x in enumerate((-7.9, -4.3, 4.3, 7.9)):
        m.ellipsoid(x, -15.35, .8, .62, .45, .72, ("47733a", "527f40")[i % 2],
                    9 if m.detail else 5, 5 if m.detail else 3)


def build(m):
    grounds(m)
    loggia(m)
    front_block(m)
    hall(m)
    side_ranges(m)
