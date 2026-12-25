"""Sir J. J. School of Art, Mumbai. George Twigge Molecey's basalt range of 1878.

Local -Y is the garden front (southwest). The plan is symmetric about X = 0.
"""
from math import cos, sin, pi, tau, hypot
from art import Model, ashlar, clay, glass, metal, rectangle, warm

PLACE = dict(
    name="Sir J. J. School of Art", at=[72.8335709, 18.9449931], angle=-49.6,
    group="attraction", view=[0, -1, 5, 19.1, 58, 22], detail=70,
    replace=[[(-42, -10.1), (-32.9, -10.1), (-32.9, -6.2), (-5.3, -6.2), (-5.3, -10.1),
              (5.3, -10.1), (5.3, -6.2), (32.9, -6.2), (32.9, -10.1), (42, -10.1),
              (42, 6.5), (10.7, 6.5), (10.7, 12.9), (5.3, 12.9), (5.3, 13.8),
              (-5.3, 13.8), (-5.3, 12.9), (-10.7, 12.9), (-10.7, 6.5), (-42, 6.5)]],
    lot=dict(ground=[(-43, -11.2), (43, -11.2), (43, 7.6), (11.8, 7.6), (11.8, 15.6),
                     (-11.8, 15.6), (-11.8, 7.6), (-43, 7.6)], surface="plaza"))

BASALT = ashlar("77766f")
DEEP = ashlar("66665f")
BUFF = ashlar("d3b78f")
PALE = ashlar("e2d2b4")
RED = ashlar("a95f4c")
TILE = clay("a5745a")
AWNING = clay("94755f")
TIMBER = metal("80513a")
SHUTTER = metal("5f4a3c")
PANE = glass("3d4a52")
SHADE = "2d2c2a"
WHITE = metal("d9d8cd")

FRONT, REAR = -4.9, 6.4      # wing walls
PORCH, HALF = -10.1, 5.25    # central block
END, INNER, OUTER = -10.1, 32.9, 42
BACK, FLANK = 13.8, 12.9


def pointed(w, z, spring, n):
    """Equilateral arch outline from the sill, counterclockwise, centred on 0."""
    r = w
    right = [(-w/2 + r*cos(pi/3*i/n), spring + r*sin(pi/3*i/n)) for i in range(n+1)]
    left = [(-x, y) for x, y in right[-2::-1]]
    return [(-w/2, z), (w/2, z)] + right + left


def sheet(m, f, ring, tint, out=0., holes=()):
    """A flat wall panel in (distance, height), with optional true openings."""
    flat = Model()
    flat.cap(ring, 0, tint, holes)
    for a, b, c, _ in flat.faces:
        m.tri(f.pt(a[0], a[1], out), f.pt(b[0], b[1], out), f.pt(c[0], c[1], out), tint)


def arch(m, f, s, z, w, spring, tint, out, n=None):
    n = n or (3 if m.detail else 1)
    p = [f.pt(s+x, y, out) for x, y in pointed(w, z, spring, n)]
    for i in range(1, len(p)-1):
        m.tri(p[0], p[i], p[i+1], tint)


def opening(m, f, s, z, w, spring, fill, trim=BUFF, frame=TIMBER, border=.24, sill=True):
    """Buff dressing, dark or lit light and a timber cross."""
    lit = fill[1] == 72
    if m.detail:
        arch(m, f, s, z, w+2*border, spring, trim, .06)
    elif lit:
        f.panel(s, z, w, spring-z+w*.55, fill, .09)
        return
    else:
        arch(m, f, s, z, w+border, spring, fill, .06, 1)
        return
    arch(m, f, s, z, w, spring, fill, .11)
    f.panel(s, z, .09, spring-z+w*.7, frame, .15)
    f.panel(s, spring-.05, w, .1, frame, .16)
    if sill:
        f.box(s, z-.2, w+.6, .3, .2, trim, .1)


def disc(m, f, s, z, r, tint, out, n):
    p = [f.pt(s+r*cos(tau*i/n), z+r*sin(tau*i/n), out) for i in range(n)]
    for i in range(1, n-1):
        m.tri(p[0], p[i], p[i+1], tint)


def strip(m, f, a, b, w, tint, out):
    """A narrow raised line on a wall, from one (s, z) to another."""
    dx, dz = b[0]-a[0], b[1]-a[1]
    k = w/2/hypot(dx, dz)
    u, v = -dz*k, dx*k
    m.quad(f.pt(a[0]-u, a[1]-v, out), f.pt(b[0]-u, b[1]-v, out),
           f.pt(b[0]+u, b[1]+v, out), f.pt(a[0]+u, a[1]+v, out), tint)


def course(m, f, z, h, depth, tint, a=0., b=None):
    b = f.length if b is None else b
    f.box((a+b)/2, z, b-a, depth, h, tint, depth/2-.02)


def corbels(m, f, z, pitch=.8, a=0., b=None):
    if not m.detail:
        return
    b = f.length if b is None else b
    n = max(1, round((b-a)/pitch))
    for i in range(n):
        f.panel(a+(b-a)*(i+.5)/n, z, .3, .3, BUFF, .16)


def occupied(*key):
    """A few studios stay in use. The same rooms are lit at both scales."""
    v = 17
    for k in key:
        v = (v*37+k*k*29+k*53+11) % 211
        v = (v*v+7*v+5) % 211
    return v < 42


def pane(*key):
    return warm("8d7355") if occupied(*key) else PANE


def gable(m, f, z, eave, apex, tint=BASALT, shoulder=.9, thick=.55):
    """Coped gable with flat shoulders, standing proud of the roof."""
    L = f.length
    top = [(L, eave), (L-shoulder, eave), (L/2, apex), (shoulder, eave), (0, eave)]
    ring = [(0, z), (L, z)] + top
    sheet(m, f, ring, tint)
    back = [f.pt(s, h, -thick) for s, h in ring]
    flat = Model()
    flat.cap(ring, 0, tint)
    for a, b, c, _ in flat.faces:
        m.tri(*[f.pt(p[0], p[1], -thick) for p in (a, c, b)], tint)
    for i, (p, q) in enumerate(zip(ring[1:], ring[2:]+ring[:1])):
        if i in (0, len(ring)-2):
            paint = tint
        else:
            paint = PALE
        m.quad(f.pt(*p, .1), f.pt(*q, .1), f.pt(*q, -thick), f.pt(*p, -thick), paint)
    if m.detail:
        for p, q in zip(top[1:], top[2:-1]):
            strip(m, f, p, q, .28, PALE, .1)
    x, y = f.xy(L/2, -.2)
    n = 8 if m.detail else 4
    m.column(x, y, apex-.15, .3, .5, PALE, n, .2)
    m.column(x, y, apex+.35, .38, .3, PALE, n)
    m.column(x, y, apex+.65, .3, .45, PALE, n, .05)


def roof_y(m, x, half, y0, y1, eave, ridge, tint=TILE):
    """Pitched roof with its ridge along Y."""
    a, b, c, d = (x-half, y0, eave), (x-half, y1, eave), (x, y0, ridge), (x, y1, ridge)
    e, g = (x+half, y0, eave), (x+half, y1, eave)
    m.quad(a, c, d, b, tint)
    m.quad(c, e, g, d, tint)
    if m.detail:
        m.beam((x, y0, ridge), (x, y1, ridge), .14, TILE, 5)


def wing(m, side):
    x0, x1 = (-INNER, -HALF) if side < 0 else (HALF, INNER)
    front = m.wall((x0, FRONT), (x1, FRONT))
    L = front.length
    n = 9
    step = L/n
    for z, top, tint in ((0, .7, DEEP), (.7, 10.4, BASALT)):
        front.panel(L/2, z, L, top-z, tint, .06 if z == 0 else 0)
    for i in range(n):
        s = (i+.5)*step
        opening(m, front, s, .9, 1.95, 2.95, pane(side+2, 1, i), frame=TIMBER, border=.26, sill=False)
        opening(m, front, s, 7.55, 1.4, 8.95, pane(side+2, 2, i), frame=SHUTTER, border=.3, sill=False)
        if m.detail:
            disc(m, front, s, 5.18, .48, BUFF, .05, 10)
            disc(m, front, s, 5.18, .3, SHADE, .1, 8)
            # Pierced balustrade under each upper arch.
            front.panel(s, 6.85, 1.8, .68, PALE, .12)
            for k in range(5):
                front.panel(s+(k-2)*.32, 6.96, .13, .42, DEEP, .15)
    for i in range(1, n):
        front.box(i*step, 6.7, .72, .3, 2.25, BASALT, .13)
        front.box(i*step, 8.9, .95, .4, .2, BUFF, .17)
        if m.detail:
            front.box(i*step, .7, .62, .26, 2.3, DEEP, .11)
            front.box(i*step, 2.95, .8, .34, .18, BUFF, .14)
            front.box(i*step, 4.5, .2, .8, .22, TIMBER, .4)
    course(m, front, 6.5, .22, .28, BUFF)
    # Lean-to tiled awning over the ground arcade.
    a, b = front.pt(0, 6.45, .05), front.pt(L, 6.45, .05)
    c, d = front.pt(L, 5.72, 1.65), front.pt(0, 5.72, 1.65)
    m.quad(d, c, b, a, AWNING)
    m.quad(*[(x, y, z-.12) for x, y, z in (a, b, c, d)], SHUTTER)
    front.box(L/2, 5.52, L, .07, .22, PALE, 1.65)
    # Cornice and pierced parapet.
    course(m, front, 10.4, .28, .34, BUFF)
    corbels(m, front, 10.12, .72)
    front.box(L/2, 10.68, L, .34, .74, BASALT, -.1)
    front.box(L/2, 11.42, L, .5, .16, PALE, -.1)
    if m.detail:
        k = round(L/1.02)
        for i in range(k):
            front.panel(L*(i+.5)/k, 10.82, .62, .44, PALE, .09)
            front.panel(L*(i+.5)/k, 10.9, .36, .28, SHADE, .12)

    # The rear wall begins beyond the entrance flank.
    r0, r1 = (-INNER, -10.7) if side < 0 else (10.7, INNER)
    rear = m.wall((r1, REAR), (r0, REAR))
    R = rear.length
    rear.panel(R/2, 0, R, .9, DEEP, .06)
    rear.panel(R/2, .9, R, 9.5, BASALT)
    for i in range(6):
        s = R*(i+.5)/6
        opening(m, rear, s, 1.9, 1.15, 3.35, pane(side+4, 1, i))
        opening(m, rear, s, 6.7, 1.75, 8.35, pane(side+4, 2, i), border=.34)
        if m.detail:
            disc(m, rear, s, 9.02, .3, PALE, .17, 8)
    course(m, rear, 5.75, .25, .24, BUFF)
    course(m, rear, 10.4, .28, .34, BUFF)
    corbels(m, rear, 10.12)
    rear.box(R/2, 10.68, R, .34, .74, BASALT, -.1)
    rear.box(R/2, 11.42, R, .5, .16, PALE, -.1)

    # Low tile roof, mostly hidden from the garden by the parapet.
    y0, y1, mid = FRONT+.45, REAR-.45, (FRONT+REAR)/2
    m.quad((x0, y0, 10.8), (x1, y0, 10.8), (x1, mid, 12.6), (x0, mid, 12.6), TILE)
    m.quad((x1, y1, 10.8), (x0, y1, 10.8), (x0, mid, 12.6), (x1, mid, 12.6), TILE)
    if m.detail:
        m.beam((x0, mid, 12.6), (x1, mid, 12.6), .14, TILE, 5)
    # Small gablet that shows above the parapet.
    x = side*17.2
    p, q, t = (x-1.5, -2.7, 11.45), (x+1.5, -2.7, 11.45), (x, -2.7, 13.0)
    m.tri(p, q, t, BUFF)
    peak = (x, mid, 13.0)
    m.quad(p, t, peak, (x-1.5, mid, 11.45), TILE)
    m.quad(t, q, (x+1.5, mid, 11.45), peak, TILE)
    if m.detail:
        m.tri((x-.8, -2.76, 11.7), (x+.8, -2.76, 11.7), (x, -2.76, 12.55), SHADE)


def pavilion(m, side):
    c = side*(INNER+OUTER)/2
    w = OUTER-INNER
    ring = [(c-w/2, END), (c+w/2, END), (c+w/2, REAR+.1), (c-w/2, REAR+.1)]
    front, right, rear, left = m.walls(ring)
    outside, inside = (right, left) if side > 0 else (left, right)
    for f in (outside, inside):
        f.panel(f.length/2, 0, f.length, .9, DEEP, .06)
        f.panel(f.length/2, .9, f.length, 10.6, BASALT)
        course(m, f, 11.4, .3, .42, BUFF)
        corbels(m, f, 11.1)
    for f in (front, rear):
        gable(m, f, 0, 12.1, 15.8, shoulder=.7)
        f.panel(w/2, 0, w, .9, DEEP, .06)
        course(m, f, 6.55, .26, .26, BUFF)
        # Triple upper window, wide centre light, and an attic lancet.
        for i, (s, ww, sp) in enumerate(((-2.05, .95, 9.1), (0, 1.35, 9.45), (2.05, .95, 9.1))):
            opening(m, f, w/2+s, 7.35, ww, sp, pane(side+7, 3, i, int(f is front)), PALE)
        opening(m, f, w/2, 12.05, .85, 12.85, PANE, PALE)
        for i, s in enumerate((-1.6, 1.6)):
            opening(m, f, w/2+s, 1.5, 1.35, 3.7, pane(side+7, 4, i, int(f is front)))
    course(m, outside, 6.55, .26, .26, BUFF)
    n = 4
    for i in range(n):
        s = outside.length*(i+.5)/n
        opening(m, outside, s, 1.6, 1.2, 3.5, pane(side+9, 1, i))
        opening(m, outside, s, 7.35, 1.5, 8.9, pane(side+9, 2, i), PALE, border=.32)
    # Return wall between the pavilion front and the recessed wing.
    s = inside.length-2.6 if side > 0 else 2.6
    opening(m, inside, s, 7.35, 1.2, 8.9, pane(side+9, 5), PALE)
    opening(m, inside, s, 1.6, 1.2, 3.5, pane(side+9, 6))
    roof_y(m, c, w/2+.35, END+.4, REAR-.3, 11.6, 15.1)
    # Octagonal stair turret at the inner front corner.
    x, y = c-side*(w/2-.15), END+.15
    k = 8
    m.column(x, y, 0, 1.12, 6.6, BASALT, k, cap=False, phase=pi/8)
    m.column(x, y, 6.6, 1.22, .3, BUFF, k, phase=pi/8)
    m.column(x, y, 6.9, 1.02, 5.1, BASALT, k, cap=False, phase=pi/8)
    m.column(x, y, 12, 1.22, .34, BUFF, k, phase=pi/8)
    m.column(x, y, 12.34, .98, 1.5, BASALT, k, cap=False, phase=pi/8)
    m.column(x, y, 13.84, 1.2, .24, PALE, k, phase=pi/8)
    m.column(x, y, 14.08, 1.08, 3.5, DEEP, k, .1, phase=pi/8)
    m.column(x, y, 17.5, .2, .4, PALE, 6 if m.detail else 4, .03)
    m.wire((x, y, 17.8), (x, y, 18.6), .035, SHUTTER)
    if m.detail:
        for a in range(8):
            t = tau*a/8+pi/2
            px, py = x+.98*cos(t), y+.98*sin(t)
            m.box(px, py, 12.6, .05, .34, .95, SHADE, t)


def porch(m):
    """Carriage porch with real openings and the principal garden gable."""
    t = .75
    y1 = FRONT
    floor = [(-HALF, PORCH), (HALF, PORCH), (HALF, y1), (-HALF, y1)]
    front, right, _, left = m.walls(floor)
    n = 5 if m.detail else 2

    def screen(f, spots, width):
        L = f.length
        holes = [[(s+x, y) for x, y in pointed(width, .02, 2.75, n)][::-1] for s in spots]
        sheet(m, f, [(0, 0), (L, 0), (L, 6.35), (0, 6.35)], BASALT, 0, holes)
        for s in spots:
            path = [(s+x, y) for x, y in pointed(width, .02, 2.75, n)]
            for p, q in zip(path[1:], path[2:]+path[:1]):
                m.quad(f.pt(*q), f.pt(*p), f.pt(*p, -t), f.pt(*q, -t), BUFF)
            if m.detail:
                wide = [(s+x, y) for x, y in pointed(width+.7, .02, 2.75, n)]
                for (p, q), (a, b) in zip(zip(path[2:], path[3:]), zip(wide[2:], wide[3:])):
                    m.quad(f.pt(*p, .07), f.pt(*a, .07), f.pt(*b, .07), f.pt(*q, .07), BUFF)
        for s in ([.55, L-.55] if len(spots) > 1 else []):
            f.box(s, 0, 1.1, .3, 2.7, DEEP, .1)
            f.box(s, 2.7, 1.2, .42, .2, BUFF, .1)

    screen(front, (HALF-1.72, HALF+1.72), 3.05)
    screen(right, (right.length/2,), 3.1)
    screen(left, (left.length/2,), 3.1)
    # Paired capital between the garden arches.
    x, y = 0, PORCH+.3
    k = 10 if m.detail else 6
    m.box(x, y, 0, .78, .78, .5, BUFF)
    m.column(x, y, .5, .27, 1.65, BUFF, k, cap=False)
    m.column(x, y, 2.15, .28, .45, PALE, k, .46)
    m.box(x, y, 2.6, .98, .9, .22, PALE)
    # Vault shadow, entrance wall and paving.
    m.box(0, (PORCH+y1)/2, .02, 2*HALF-.2, y1-PORCH, .1, "a69b89", bottom=False)
    m.quad((-HALF, y1, 5.9), (HALF, y1, 5.9), (HALF, PORCH, 5.9), (-HALF, PORCH, 5.9), SHUTTER)
    inner = m.wall((-HALF, y1), (HALF, y1))
    inner.panel(HALF, 0, 2*HALF, 6.35, DEEP)
    for i, s in enumerate((-2.6, 0, 2.6)):
        opening(m, inner, HALF+s, .15, 1.6, 2.7, warm("9a7d56") if i == 1 else PANE, sill=False)
    m.light(0, -7.2, 3.6, 5.5, "ffcf91")

    # Upper stage.
    for f in (right, left):
        f.panel(f.length/2, 6.35, f.length, 5.75, BASALT)
        for i, s in enumerate((-1.2, 1.2)):
            opening(m, f, f.length/2+s, 7.95, 1.15, 9.45, pane(21, i, int(f is right)), PALE, border=.3)
        course(m, f, 6.45, .28, .3, BUFF)
    gable(m, front, 6.35, 13.4, 16.1)
    L = front.length
    # Lattice band.
    for f in (front, right, left):
        K = f.length
        course(m, f, 6.42, .24, .42, BUFF)
        f.panel(K/2, 6.66, K, .78, RED if m.detail else BUFF, .06)
        course(m, f, 7.44, .2, .36, PALE)
        if m.detail:
            q = round(K/.88)
            for i in range(q):
                a, b = K*i/q, K*(i+1)/q
                strip(m, f, (a, 6.7), (b, 7.4), .12, PALE, .11)
                strip(m, f, (a, 7.4), (b, 6.7), .12, PALE, .12)
    for i, s in enumerate((-2.55, 0, 2.55)):
        at = L/2+s
        if m.detail:
            arch(m, front, at, 7.66, 2.2, 9.95, BUFF, .06, 4)
            arch(m, front, at, 7.66, 1.72, 9.95, PALE, .1, 4)
        else:
            arch(m, front, at, 7.66, 2.1, 9.95, PALE, .06, 2)
        front.panel(at, 7.8, 1.18, 2.05, pane(22, i) if i != 1 else warm("8d7355"), .15)
        if m.detail:
            front.panel(at, 7.8, .08, 2.05, SHUTTER, .19)
            front.panel(at, 9.15, 1.18, .08, SHUTTER, .19)
            disc(m, front, at, 10.62, .26, RED, .15, 8)
            for d in (-.98, .98):
                front.box(at+d, 7.66, .17, .22, 2.1, PALE, .12)
    for s in (1.28, 3.83):
        for d in (-1, 1):
            front.box(L/2+d*s, 9.72, .56 if s < 2 else .5, .42, .24, BUFF, .12)
    course(m, front, 12.05, .3, .44, BUFF)
    corbels(m, front, 11.72, .62)
    # Stone roundel. The shield is left blank.
    n = 20 if m.detail else 8
    disc(m, front, L/2, 13.72, 1.08, RED, .06, n)
    disc(m, front, L/2, 13.72, .82, PALE, .11, n)
    if m.detail:
        disc(m, front, L/2, 13.72, .5, BUFF, .15, 6)


def rear_block(m):
    ring = [(-HALF, FRONT), (HALF, FRONT), (HALF, BACK), (-HALF, BACK)]
    _, right, rear, left = m.walls(ring)
    for f in (right, left):
        f.panel(f.length/2, 0, f.length, 12.1, BASALT)
    for f in (m.wall((HALF, PORCH), (HALF, BACK)), m.wall((-HALF, BACK), (-HALF, PORCH))):
        course(m, f, 11.95, .3, .44, BUFF)
        corbels(m, f, 11.65)
    roof_y(m, 0, HALF+.35, PORCH+.4, BACK-.4, 12.2, 15.3)
    gable(m, rear, 0, 13.4, 16.1)
    L = rear.length
    c = L/2
    rear.panel(c, 0, L, .95, DEEP, .08)
    course(m, rear, .95, .16, .2, RED)
    course(m, rear, 4.05, .22, .24, BUFF)
    course(m, rear, 7.75, .22, .24, BUFF)
    course(m, rear, 12.05, .3, .44, BUFF, 0, c-1.75)
    course(m, rear, 12.05, .3, .44, BUFF, c+1.75, L)
    corbels(m, rear, 11.72, .62, 0, c-1.75)
    corbels(m, rear, 11.72, .62, c+1.75, L)
    # Four-light screen above the arched door.
    if m.detail:
        rear.panel(c, 4.55, 5.35, 1.95, BUFF, .05)
        for s in (-2, -.68, .68, 2):
            arch(m, rear, c+s, 4.55, 1.34, 6.45, BUFF, .055)
    for i, s in enumerate((-2, 2)):
        opening(m, rear, c+s, 4.75, .82, 6.3, pane(31, i), border=.12, sill=False)
    for i, s in enumerate((-.68, .68)):
        opening(m, rear, c+s, 5.85, .74, 6.45, PANE, border=.1, sill=False)
    if m.detail:
        arch(m, rear, c, .95, 2.95, 4.0, BUFF, .19, 4)
    arch(m, rear, c, .95, 2.15, 4.0, warm("a5855a"), .24, 4 if m.detail else 2)
    rear.panel(c, .95, 1.95, 2.75, SHADE, .28)
    rear.panel(c, 3.7, 2.15, .18, TIMBER, .3)
    if m.detail:
        for s in (-.36, .36):
            rear.panel(c+s, 3.88, .07, 1.55, TIMBER, .3)
    # Tall stepped studio window with a red relieving arch.
    if m.detail:
        arch(m, rear, c, 10.2, 3.5, 11.15, RED, .13, 5)
        arch(m, rear, c, 8.35, 2.75, 11.15, PALE, .17, 5)
    else:
        arch(m, rear, c, 10.2, 3.4, 11.15, RED, .1, 2)
    arch(m, rear, c, 8.55, 2.1, 11.15, PANE, .22, 4 if m.detail else 2)
    for i, s in enumerate((-2.05, 2.05)):
        opening(m, rear, c+s, 8.45, .95, 10.35, pane(33, i), PALE)
    if m.detail:
        for z in (10.05, 11.15):
            rear.panel(c, z, 2.1, .13, TIMBER, .26)
        rear.panel(c, 8.55, .09, 4.2, TIMBER, .26)
    # Steps.
    for i in range(3 if m.detail else 1):
        m.box(0, BACK+.3*(3-i), 0, 5.6-i*.5, .6*(3-i), .3*(i+1) if m.detail else .9, DEEP, bottom=False)


def flank(m, side):
    """Lower rear wing with a timber studio loggia over its quatrefoil parapet."""
    a, b = (HALF, 10.7) if side > 0 else (-10.7, -HALF)
    rear = m.wall((b, FLANK), (a, FLANK))
    out = m.wall((10.7, REAR), (10.7, FLANK)) if side > 0 else m.wall((-10.7, FLANK), (-10.7, REAR))
    for j, f in enumerate((rear, out)):
        L = f.length
        f.panel(L/2, 0, L, .95, DEEP, .08)
        f.panel(L/2, .95, L, 7.35, BASALT)
        course(m, f, .95, .16, .2, RED)
        course(m, f, 4.05, .22, .24, BUFF)
        for i, s in enumerate((L*.28, L*.72)):
            opening(m, f, s, 1.75, .85, 3.0, pane(side+41, j, i))
            opening(m, f, s, 5.3, .85, 6.55, pane(side+43, j, i))
        course(m, f, 8.0, .24, .4, BUFF)
        corbels(m, f, 7.72, .6)
        f.panel(L/2, 8.24, L, .86, BASALT, .02)
        course(m, f, 9.1, .16, .3, PALE)
        q = 6
        if m.detail:
            for i in range(q):
                s = L*(i+.5)/q
                disc(m, f, s, 8.67, .37, PALE, .07, 8)
                for dx, dz in ((.13, 0), (-.13, 0), (0, .13), (0, -.13)):
                    disc(m, f, s+dx, 8.67+dz, .13, SHADE, .1+abs(dz)*.1, 6)
        # Glazed timber screen, with a pale dado and mullions.
        lit = occupied(47, side+1, j)
        f.panel(L/2, 9.26, L, 1.94, PANE, -.12)
        if lit:
            f.panel(L*.3, 9.75, L*.22, .85, warm("8d7355"), -.07)
        f.panel(L/2, 9.26, L, .3, WHITE, -.05)
        if m.detail:
            f.panel(L/2, 10.15, L, .09, WHITE, -.03)
            for i in range(13):
                f.panel(.08+(L-.16)*i/12, 9.26, .16 if i % 3 == 0 else .07, 1.94, WHITE, -.02)
            for i in range(5):
                p = f.pt(.1+(L-.2)*i/4, 10.35, 0)
                m.beam(p, f.pt(.1+(L-.2)*i/4, 11.0, .75), .06, WHITE, 4)
    # Shed roof, high against the entrance block.
    x0, x1 = side*HALF, side*11.6
    y0, y1 = REAR-.3, FLANK+.85
    p = [(x0, y0, 12.0), (x1, y0, 11.0), (x1, y1, 11.0), (x0, y1, 12.0)]
    if side < 0:
        p = p[::-1]
    m.quad(*p, TILE)
    m.quad(*[(x, y, z-.12) for x, y, z in p[::-1]], SHUTTER)
    e = [(x1, y1, 11.0), (x0, y1, 12.0), (x0, y1, 11.0)]
    m.tri(*(e if side > 0 else e[::-1]), SHUTTER)
    if m.detail:
        m.beam((x1, y0, 11.0), (x1, y1, 11.0), .09, SHUTTER, 4)
        m.beam((x0, y1, 12.0), (x1, y1, 11.0), .09, SHUTTER, 4)


def tanks(m):
    """Rooftop water tanks beside the entrance block."""
    for x in (7.1, 9.0):
        m.box(x, 4.7, 11.2, 1.7, 1.7, .8, DEEP, bottom=False)
        n = 12 if m.detail else 6
        m.column(x, 4.7, 12.0, .72, 1.25, "383a3b", n, cap=False)
        m.column(x, 4.7, 13.25, .72, .22, "444748", n, .28)


def build(m):
    for side in (-1, 1):
        wing(m, side)
        pavilion(m, side)
        flank(m, side)
    porch(m)
    rear_block(m)
    tanks(m)
