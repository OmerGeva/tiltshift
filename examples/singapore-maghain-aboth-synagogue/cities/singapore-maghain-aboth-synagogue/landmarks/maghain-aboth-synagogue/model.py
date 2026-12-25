"""Maghain Aboth Synagogue, Waterloo Street. The carriage porch faces -Y."""
from math import cos, sin, pi, radians, tau
from art import glass, leaf, metal, rectangle, shingle, warm

PLACE = dict(name="Maghain Aboth Synagogue", at=[103.850664170, 1.298278505],
             group="attraction", angle=50.7, view=[0, -9, 4.6, 20.35, 57, -66],
             detail=62,
             replace=[[-10.65, -16.2, 10.65, 11.05], [-4.3, -21.6, 4.3, -16.2]],
             lot=dict(ground=[-12, -28, 13.2, 14.2],
                      driveway=dict(path=[[7.9, -17], [7.9, -28]], width=4.2, color="aaa298")))

WALL = "e8d4b6"
TRIM = "f6ead4"
SHADE = "cdb491"
WHITE = "f3f3ec"
LOUVRE = "d9ddd9"
TILE = shingle("ad5f42")
DARK = glass("38454d")
IRON = metal("2f3331")
PAVING = "aaa298"

HALL_X, FRONT, BACK = 10.05, -11.0, 11.05
EAVE, RIDGE = 8.15, 12.7
W, WING, PORCH, NOSE = 10.65, -16.2, 4.3, -21.6
BELT, DECK, TOP = 4.65, 8.45, 9.25
SLOPE = (RIDGE-EAVE)/W


def shutters(m, face, s, z, w, h, leaves=2, light=False, out=0):
    """White timber leaves under a row of small square panes."""
    if m.detail:
        face.box(s, z, w+.2, .16, h+.16, WHITE, out+.05)
    else:
        face.panel(s, z, w+.2, h+.16, WHITE, out+.13)
    pane = z+h*.68
    face.panel(s, pane, w-.08, h*.29, warm("a98c60") if light else DARK, out+.15)
    if not m.detail:
        face.panel(s, z+.1, w-.08, h*.54, LOUVRE, out+.15)
        return
    step = w/leaves
    for i in range(leaves):
        t = s-w/2+step*(i+.5)
        face.panel(t, z+.12, step-.16, h*.52, "bcc3c1", out+.15)
        for k in range(5):
            face.panel(t, z+.17+k*h*.103, step-.2, h*.055, WHITE, out+.18)
        face.panel(t, pane, .05, h*.29, WHITE, out+.18)
        if i:
            face.panel(t-step/2, pane, .09, h*.29, WHITE, out+.18)
    face.panel(s, pane+h*.14, w-.08, .045, WHITE, out+.19)
    for i in range(3):
        face.box(s+(i-1)*w*.42, z+h+.3, .17, .12, .17, TRIM, .04)


def sash(m, face, s, z, w, h, light=False):
    """Wide glazed window on the long sides."""
    face.box(s, z, w+.2, .16, h+.16, WHITE, .05)
    face.panel(s, z+.1, w-.05, h-.06, warm("a98c60") if light else DARK, .15)
    if m.detail:
        for i in range(1, 5):
            face.panel(s-w/2+w*i/5, z+.1, .1, h-.06, WHITE, .18)
        for f in (.36, .7):
            face.panel(s, z+h*f, w-.05, .06, WHITE, .19)


def star(face, s, z, r):
    """Raised plaster outline of two triangles."""
    for turn in (0, pi):
        p = [face.pt(s+r*sin(turn+tau*i/3), z+r*cos(turn+tau*i/3), .15) for i in range(3)]
        for a, b in ((0, 1), (1, 2), (2, 0)):
            face.model.beam(p[a], p[b], .06, WHITE, 4)


def pilaster(m, face, s, w=.72, finial=True):
    face.box(s, 0, w, .24, TOP, WALL, .02)
    if m.detail:
        face.box(s, 0, w+.14, .34, .55, TRIM, .02)
        face.box(s, 3.86, w+.2, .4, .16, TRIM, .04)
        face.box(s, 4.02, w+.34, .5, .2, TRIM, .04)
        face.box(s, 7.72, w+.2, .4, .13, TRIM, .04)
        face.box(s, 7.98, w+.32, .5, .22, TRIM, .04)
    if finial:
        face.box(s, TOP, w, .5, .4, WALL, -.12)
        face.box(s, TOP+.4, w+.2, .7, .14, TRIM, -.12)


def courses(m, face):
    """String courses, dentils and the parapet garland."""
    n = face.length
    face.box(n/2, BELT, n+.2, .3, .26, TRIM, .03)
    face.box(n/2, 8.05, n+.2, .3, .16, TRIM, .03)
    if not m.detail:
        return
    face.box(n/2, BELT-.17, n+.1, .2, .13, SHADE, .02)
    face.box(n/2, 5.42, n, .18, .12, TRIM, .03)
    count = max(4, int(n/.34))
    for i in range(count):
        face.panel(n*(i+.5)/count, 7.88, .16, .16, TRIM, .09)
    count = max(3, round(n/.85))
    for i in range(count):
        a, b = n*i/count, n*(i+1)/count
        face.model.wire(face.pt(a, 8.88, .06), face.pt((a+b)/2, 8.7, .06), .035, TRIM)
        face.model.wire(face.pt((a+b)/2, 8.7, .06), face.pt(b, 8.88, .06), .035, TRIM)


def pierced(m, face, s, w, h, top, tint, thick=.5):
    """A wall with one real arched opening, including its reveal."""
    n, r, spring = (12 if m.detail else 6), w/2, h-w/2
    curve = [(s-r, 0)]+[(s-r*cos(pi*i/n), spring+r*sin(pi*i/n)) for i in range(n+1)]+[(s+r, 0)]
    for out, flip in ((0, False), (-thick, True)):
        def quad(a, b, c, d):
            p = [face.pt(*q, out) for q in (a, b, c, d)]
            m.quad(*(p[::-1] if flip else p), tint)
        quad((0, 0), (s-r, 0), (s-r, top), (0, top))
        quad((s+r, 0), (face.length, 0), (face.length, top), (s+r, top))
        for a, b in zip(curve[1:-1], curve[2:-1]):
            quad(a, b, (b[0], top), (a[0], top))
    for a, b in zip(curve, curve[1:]):
        m.quad(face.pt(*a, -thick), face.pt(*b, -thick), face.pt(*b, 0), face.pt(*a, 0), SHADE)


def arch_trim(m, face, s, w, h):
    n, r, spring = (10 if m.detail else 5), w/2+.1, h-w/2
    for i in range(n):
        a, b = pi*i/n, pi*(i+1)/n
        m.quad(face.pt(s+r*cos(a), spring+r*sin(a), .09), face.pt(s+(r+.24)*cos(a), spring+(r+.24)*sin(a), .09),
               face.pt(s+(r+.24)*cos(b), spring+(r+.24)*sin(b), .09), face.pt(s+r*cos(b), spring+r*sin(b), .09), TRIM)
    if m.detail:
        face.box(s, h-.02, .34, .3, .56, WHITE, .04)
        for side in (-1, 1):
            face.box(s+side*(w/2+.2), spring-.2, .42, .3, .2, TRIM, .03)


def hall(m):
    body = rectangle(0, (FRONT+BACK)/2, 2*HALL_X, BACK-FRONT)
    m.sides(body, 0, body, EAVE, WALL)
    for side in (-1, 1):
        a, b = (side*W, FRONT+.3, EAVE), (side*W, BACK-.3, EAVE)
        c, d = (0, BACK-.3, RIDGE), (0, FRONT+.3, RIDGE)
        m.quad(*((a, b, c, d) if side > 0 else (a, d, c, b)), TILE)
        # Boxed eave above the brackets.
        x = side*(HALL_X+W)/2
        m.box(x, 0, EAVE-.16, W-HALL_X+.1, BACK-FRONT-.7, .14, TRIM)
        m.beam((side*W, FRONT+.3, EAVE), (side*W, BACK-.3, EAVE), .09, SHADE, 4)
    if m.detail:
        m.beam((0, FRONT+.3, RIDGE), (0, BACK-.3, RIDGE), .14, "8f4b35", 5)
    # Gable walls stand proud of the tiles, with a pale raking cornice.
    lift = .2
    for y0, y1, sign in ((FRONT, FRONT+.36, -1), (BACK-.36, BACK, 1)):
        p = [(-W, EAVE), (W, EAVE), (W, EAVE+lift), (0, RIDGE+lift), (-W, EAVE+lift)]
        for tri in ((0, 1, 2), (0, 2, 3), (0, 3, 4)):
            q = [p[i] for i in tri]
            m.tri(*[(x, y0, z) for x, z in q], WALL)
            m.tri(*[(x, y1, z) for x, z in q[::-1]], WALL)
        for i in (2, 3):
            (x0, z0), (x1, z1) = p[i], p[i+1]
            m.quad((x0, y0, z0), (x0, y1, z0), (x1, y1, z1), (x1, y0, z1), TRIM)
            y = y0-.02 if sign < 0 else y1+.02
            m.beam((x0, y, z0-.02), (x1, y, z1-.02), .17, WHITE, 4)
        if m.detail:
            y = y0-.1 if sign < 0 else y1+.1
            for side in (-1, 1):
                for i in range(1, 24):
                    x = W*i/24
                    m.box(side*x, y, RIDGE-SLOPE*x-.2, .2, .2, .2, TRIM)
    pediment(m)
    faces = m.walls(body)
    for index in (1, 3):
        face = faces[index]
        bay = face.length/4
        face.box(face.length/2, BELT, face.length, .3, .26, TRIM, .03)
        face.box(face.length/2, .0, face.length, .24, .5, SHADE, .03)
        for i in range(4):
            s = bay*(i+.5)
            sash(m, face, s, 5.65, 2.75, 1.78, light=(index, i) in ((1, 1), (3, 2)))
            sash(m, face, s, 1.35, 2.35, 1.9, light=(index, i) == (1, 2))
            if m.detail:
                face.box(s, 5.38, 3.3, .22, .13, TRIM, .04)
        for i in range(5):
            s = min(max(bay*i, .32), face.length-.32)
            face.box(s, .5, .55, .24, EAVE-.7, WALL, .03)
            if m.detail:
                face.box(s, 4.1, .72, .34, .2, TRIM, .04)
        if m.detail:
            for i in range(20):
                s = face.length*(i+.5)/20
                face.box(s, EAVE-.62, .17, .52, .46, TRIM, .2)
    rear = faces[2]
    rear.box(rear.length/2, BELT, rear.length, .3, .26, TRIM, .03)
    for s in (3.1, rear.length-3.1):
        shutters(m, rear, s, 5.65, 1.5, 1.75)
        shutters(m, rear, s, 1.35, 1.5, 1.9)
    # Ark recess on the west side of the prayer hall.
    m.column(0, BACK-.1, 0, 2.3, 5.6, WALL, 16 if m.detail else 8)
    m.column(0, BACK-.1, 5.6, 2.5, .22, TRIM, 16 if m.detail else 8)
    m.column(0, BACK-.1, 5.82, 2.4, .9, TILE, 16 if m.detail else 8, upper=0)


def pediment(m):
    """Fanlight and the sunray joints that spread across the gable."""
    y, z, r = FRONT-.03, 9.82, 1.12
    n = 10 if m.detail else 6
    for i in range(n):
        a, b = pi*i/n, pi*(i+1)/n
        p, q = (cos(a), sin(a)), (cos(b), sin(b))
        m.tri((0, y-.05, z), (r*p[0], y-.05, z+r*p[1]), (r*q[0], y-.05, z+r*q[1]), warm("a98c60"))
        k = r+.2
        m.quad((r*p[0], y-.07, z+r*p[1]), (k*p[0], y-.07, z+k*p[1]),
               (k*q[0], y-.07, z+k*q[1]), (r*q[0], y-.07, z+r*q[1]), WHITE)
        if m.detail and i:
            m.wire((.2*p[0], y-.1, z+.2*p[1]), (r*p[0], y-.1, z+r*p[1]), .03, WHITE)
    m.box(0, y-.05, z-.12, 2.8, .16, .12, WHITE)
    rays = 17 if m.detail else 9
    for i in range(rays):
        t = radians(5+170*i/(rays-1))
        reach = (RIDGE-.42-z)/(sin(t)+SLOPE*abs(cos(t)))
        dx, dz = cos(t), sin(t)
        u, v = -dz*.05, dx*.05
        a, b = 1.5, reach
        m.quad((a*dx-u, y, z+a*dz-v), (b*dx-u, y, z+b*dz-v),
               (b*dx+u, y, z+b*dz+v), (a*dx+u, y, z+a*dz+v), "b79b77")


def front(m):
    """Two storeys, with the upper room carried over an open carriageway."""
    ring = [(-W, WING), (-PORCH, WING), (-PORCH, NOSE), (PORCH, NOSE),
            (PORCH, WING), (W, WING), (W, FRONT), (-W, FRONT)]
    t = .38
    inner = [(-W+t, WING+t), (-PORCH+t, WING+t), (-PORCH+t, NOSE+t), (PORCH-t, NOSE+t),
             (PORCH-t, WING+t), (W-t, WING+t), (W-t, FRONT-t), (-W+t, FRONT-t)]
    block = rectangle(0, (WING+FRONT)/2, 2*W, FRONT-WING)
    m.sides(block, 0, block, BELT, WALL)
    m.sides(ring, BELT, ring, TOP, WALL)
    m.cap(ring, TOP, TRIM, [inner[::-1]])
    m.sides(inner[::-1], DECK, inner[::-1], TOP, WALL)
    m.cap(inner, DECK, "b9aea0")
    m.quad((-PORCH, WING, BELT), (PORCH, WING, BELT), (PORCH, NOSE, BELT), (-PORCH, NOSE, BELT), TRIM)
    # Low tiled hip, half hidden by the porch parapet.
    m.prism(rectangle(0, -16.0, 7.0, 9.3), DECK+.02, 10.15, TILE, roof=rectangle(0, -15.6, .1, 3.8))
    m.prism(rectangle(0, -13.4, 13.4, 3.7), DECK+.02, 9.8, TILE, roof=rectangle(0, -13.0, 9.6, .1))
    f = m.walls(ring)
    for i in (0, 1, 2, 3, 4, 5, 7):
        courses(m, f[i])
    for face in (f[0], f[4]):
        # The left wing mirrors the right about the porch.
        def at(s):
            return s if face is f[4] else face.length-s
        pilaster(m, face, at(2.55), .62)
        pilaster(m, face, at(face.length-.42), .84)
        shutters(m, face, at(1.2), 5.7, 1.2, 1.75)
        shutters(m, face, at(4.25), 5.7, 1.3, 1.85, light=face is f[4])
        shutters(m, face, at(1.2), .75, 1.2, 2.35)
        s = at(4.25)
        star(face, s, 4.02, .52)
        face.box(s, .12, 1.5, .16, 2.35, WHITE, .05)
        face.panel(s, .14, 1.22, 2.2, "e4dccd", .15)
        face.arch(s, 2.52, 1.4, .7, warm("a98c60"), .12, 8 if m.detail else 4)
        arch_trim(m, face, s, 1.4, 3.22)
        face.box(s, 2.42, 2.5, 1.1, .13, TRIM, .5)
        if m.detail:
            for side in (-1, 1):
                face.box(s+side*1.05, 1.75, .16, .8, .67, TRIM, .4)
    for face in (f[5], f[7]):
        for s in (.42, face.length-.42):
            pilaster(m, face, s, .84)
        shutters(m, face, face.length/2, 5.7, 1.3, 1.85)
        shutters(m, face, face.length/2, 1.1, 1.2, 1.9)
    for face in (f[1], f[3]):
        pierced(m, face, face.length/2, 3.25, 3.95, BELT, WALL)
        arch_trim(m, face, face.length/2, 3.25, 3.95)
        for s in (.36, face.length-.36):
            pilaster(m, face, s)
        shutters(m, face, face.length/2, 5.7, 3.35, 1.85, 6)
    nose = f[2]
    nose.panel(nose.length/2, 0, nose.length, BELT, WALL, 0)
    nose.model.quad(nose.pt(nose.length, 0, -.5), nose.pt(0, 0, -.5), nose.pt(0, BELT, -.5),
                    nose.pt(nose.length, BELT, -.5), WALL)
    for s in (.42, nose.length-.42):
        pilaster(m, nose, s, .84)
    for i, u in enumerate((-2.3, 0, 2.3)):
        s = nose.length/2+u
        shutters(m, nose, s, 5.7, 1.35, 1.85, light=i == 0)
        nose.arch(s, .45, 1.62, 3.1, glass("8f8a80"), .05, 10 if m.detail else 6)
        spring, r = .45+3.1-.81, .8
        n = 8 if m.detail else 4
        for k in range(n):
            a, b = pi*k/n, pi*(k+1)/n
            m.tri(nose.pt(s, spring, .07), nose.pt(s+r*cos(a), spring+r*sin(a), .07),
                  nose.pt(s+r*cos(b), spring+r*sin(b), .07), glass("345f8f"))
        arch_trim(m, nose, s, 1.62, 3.55)
        if m.detail:
            for x in (-.4, 0, .4):
                nose.panel(s+x, .45, .05, spring-.45, WHITE, .1)
            for z in (1.0, 1.6, 2.2, spring):
                nose.panel(s, z, 1.62, .05, WHITE, .11)
            for k in (1, 2, 3):
                a = pi*k/4
                m.wire(nose.pt(s, spring, .12), nose.pt(s+r*cos(a), spring+r*sin(a), .12), .025, WHITE)
    star(nose, nose.length/2, 8.72, .6)
    m.box(0, WING-.06, .12, 2.3, .16, 2.9, "76513a", top=False)
    m.box(0, WING-.12, 3.02, 2.6, .24, .2, TRIM)
    m.light(0, (WING+NOSE)/2, 3.6, 6.5, "ffc98c", True)


def grounds(m):
    m.box(0, -18.9, 0, 21.4, 5.1, .06, PAVING, bottom=False)
    m.box(7.9, -24.7, 0, 4.2, 6.6, .06, PAVING, bottom=False)
    for x in (5.45, 10.35):
        m.box(x, -27.3, 0, .72, .72, 2.35, WALL)
        m.box(x, -27.3, 2.35, .95, .95, .17, TRIM)
        m.dome(x, -27.3, 2.52, .4, .5, TRIM, 8, 3 if m.detail else 1)
    m.box(-3.2, -27.0, 0, 16.4, 1.0, 1.75, leaf("5d7a3c"))
    if m.detail:
        # The gate leaves are folded back beside the drive.
        for x in (5.8, 10.0):
            for i in range(9):
                y = -26.8+i*.24
                m.wire((x, y, .15), (x, y, 1.75+.12*(i % 2)), .025, IRON)
            for z in (.3, 1.5):
                m.wire((x, -26.8, z), (x, -24.9, z), .035, IRON)
    m.tree(-7.4, -24.3, 0, 4.2)
    m.tree(3.3, -24.6, 0, 3.6)


def build(m):
    hall(m)
    front(m)
    grounds(m)
