"""313 Congress Street, an 1886 brick store with a two-storey stone arch.

Local -Y faces Congress Street, +Y the parking court. The survey rectangle and
the lidar roof levels are measured. Bays and openings are drawn by eye.
"""
from math import pi, sin, cos
from art import brick, glass, warm, metal, lit
from lofts import escape

PLACE = dict(name="313 Congress Street", group="building", order=60,
             at=[-71.05020135, 42.35111013], angle=138.97,
             view=[0, -5, 9, 19.15, 61, -93],
             replace=[[0, 0, 12, 12]], detail=60)

X, Y = 15.49, 19.33              # half the survey rectangle
EAVE, RIDGE = 20.7, 21.55        # lidar, above the pavement
BAND = 10.95                     # top of the plain lower storeys
HEAD = 19.75                     # top of the recessed wall panels
SET = .2                         # depth of those panels
FLOORS = (1.15, 4.55, 7.85, 11.35, 14.4, 17.45)

BRICK = brick("7c5049")
SIDE = brick("8d6156")
ARCH = brick("65443f")
STONE = "bdb5a7"
TRIM = "dedbd2"
SILL = "9a928a"
INFILL = metal("414b56")
SASH = "343c45"
WOOD = "b8793f"
DARK = glass("46545f")
ROOF = "575b60"
STEEL = metal("7d8387")
UNIT = "d3d3ce"
LIT = (warm("6d7072"), warm("77736a"))


def pane(face, bay, floor):
    """The same rooms are occupied in the near and far models."""
    k = (face*37+bay*bay*13+bay*29+floor*floor*17+floor*41) % 23
    return LIT[k % 2] if k < 6 else DARK


def slope(x):
    return RIDGE-(RIDGE-EAVE)*abs(x)/X


def old_window(w, s, z, span, h, tint, out=0, sill=True):
    """Segmental sash under a brick arch."""
    m = w.model
    if not m.detail:
        w.panel(s, z, span, h, tint, out+.05)
        return
    rise = .16
    def at(i, dz, grow=0):
        t = i/2-1
        return w.pt(s+t*(span/2+grow), z+h-rise+dz+rise*(1-t*t), out+(.045 if grow else .03))
    w.panel(s, z, span, h-rise, SASH, out+.03)
    for i in range(4):
        m.tri(w.pt(s, z+h-rise, out+.03), at(i+1, 0), at(i, 0), SASH)
        m.quad(at(i, .01, .1), at(i+1, .01, .1), at(i+1, .27, .1), at(i, .27, .1), ARCH)
    w.panel(s, z+.07, span-.14, h-.2, tint, out+.06)
    w.panel(s, z+h*.5, span-.1, .07, SASH, out+.08)
    w.panel(s, z+.07, .05, h-.2, SASH, out+.08)
    if sill:
        w.panel(s, z-.17, span+.24, .17, SILL, out+.1)
        m.quad(w.pt(s-span/2-.12, z, out+.1), w.pt(s+span/2+.12, z, out+.1),
               w.pt(s+span/2+.12, z, out), w.pt(s-span/2-.12, z, out), SILL)


def new_window(w, s, z, span, h, tint, out):
    """Square industrial sash in the metal infill."""
    w.panel(s, z, span, h, tint, out+.05)
    if w.model.detail:
        for k in (1, 2):
            w.panel(s+span*(k/3-.5), z, .05, h, SASH, out+.07)
        w.panel(s, z+h*.64, span, .06, SASH, out+.07)
        w.panel(s, z-.12, span+.1, .1, SASH, out+.07)


def infill(w, lo, hi, face, first, mid=.36):
    """Three windows on three floors between two brick piers."""
    w.panel((lo+hi)/2, BAND, hi-lo, HEAD-BAND, INFILL, -SET)
    room = hi-lo-.3
    parts = ((1-mid)/2, mid, (1-mid)/2)
    s = lo+.15
    for k, part in enumerate(parts):
        span = room*part
        for j in range(3):
            new_window(w, s+span/2, FLOORS[3+j]-.12, span-.38, 2.02,
                       pane(face, first+k, j+3), -SET)
        s += span
        if k < 2 and w.model.detail:
            w.box(s, BAND, .16, .12, HEAD-BAND, INFILL, -SET+.05, False)


def pier(w, lo, hi, paint):
    """Brick flush with the lower wall. The sides are the panel reveals."""
    w.panel((lo+hi)/2, BAND, hi-lo, HEAD-BAND, paint, 0)
    for s, a, b in ((lo, -SET, 0), (hi, 0, -SET)):
        w.model.quad(w.pt(s, BAND, a), w.pt(s, BAND, b),
                     w.pt(s, HEAD, b), w.pt(s, HEAD, a), paint)


def lintel(w, s0, s1, paint):
    w.model.quad(w.pt(s0, HEAD, -SET), w.pt(s0, HEAD), w.pt(s1, HEAD), w.pt(s1, HEAD, -SET), paint)


def arc(r, n):
    return [(-r*cos(pi*i/n), SPRING+r*sin(pi*i/n)) for i in range(n+1)]


SPRING = 1.3
R0, R1, R2 = 6.2, 4.4, 3.15


def ring(m, w, outer, inner, out, n, paint):
    """A flat stone archivolt with its two jambs."""
    a, b = arc(outer, n), arc(inner, n)
    a = [(-outer, 0)]+a+[(outer, 0)]
    b = [(-inner, 0)]+b+[(inner, 0)]
    for p, q, r, s in zip(a, a[1:], b[1:], b):
        m.quad(*[w.pt(X+x, z, out) for x, z in (s, r, q, p)], paint)


def soffit(m, w, r, near, far, n, paint, jamb):
    path = [(-r, 0)]+arc(r, n)+[(r, 0)]
    for i, (p, q) in enumerate(zip(path, path[1:])):
        tint = jamb if i in (0, n+1) else paint
        m.quad(w.pt(X+p[0], p[1], near), w.pt(X+p[0], p[1], far),
               w.pt(X+q[0], q[1], far), w.pt(X+q[0], q[1], near), tint)


def entrance(m, w):
    n = 24 if m.detail else 12
    # Outer face stands proud of the brick, then two barrels step inward.
    ring(m, w, R0, R1, .26, n, STONE)
    path = [(-R0, 0)]+arc(R0, n)+[(R0, 0)]
    for p, q in zip(path, path[1:]):
        m.quad(w.pt(X+p[0], p[1], 0), w.pt(X+p[0], p[1], .26),
               w.pt(X+q[0], q[1], .26), w.pt(X+q[0], q[1], 0), STONE)
    soffit(m, w, R1, .26, -1.8, n, WOOD, STONE)
    ring(m, w, R1, R2, -1.8, n, STONE)
    soffit(m, w, R2, -1.8, -2.9, n, WOOD, STONE)
    # A dim glazed lobby, with one brighter doorway.
    back = [(-R2, 0)]+arc(R2, n)+[(R2, 0)]
    for p, q in zip(back, back[1:]):
        m.tri(w.pt(X, 0, -2.9), w.pt(X+q[0], q[1], -2.9), w.pt(X+p[0], p[1], -2.9), DARK)
    m.quad(w.pt(X-R1, .04, .26), w.pt(X+R1, .04, .26), w.pt(X+R1, .04, -2.9), w.pt(X-R1, .04, -2.9), "a39d95")
    for s in (-1.95, 1.95):
        w.panel(X+s, .1, 1.3, 2.5, warm("8f7a5d"), -2.85)
    x, y = w.xy(X, -2.35)
    m.column(x, y, .05, 1.05, 2.5, glass("5b6a72"), 12 if m.detail else 8, cap=SASH)
    if m.detail:
        # A raised outer moulding, vertical glazing bars and base courses.
        for r in (5.55,):
            pts = arc(r, n)
            for p, q in zip(pts, pts[1:]):
                m.beam(w.pt(X+p[0], p[1], .26), w.pt(X+q[0], q[1], .26), .055, "a39b8e", 4)
        for s in (-1.25, 1.25):
            w.panel(X+s, 0, .09, 4.15, SASH, -2.83)
        w.panel(X, 2.7, 6.0, .1, SASH, -2.83)
        for s in (-1, 1):
            w.box(X+s*(R0+R1)/2, 0, R0-R1+.12, .16, SPRING, "a9a194", .28)
            m.light(*w.pt(X+s*3.75, .35, -.7), 3.2, "ffbd78")


def front(m, w):
    # Lower wall, cut cleanly around the arch.
    n = 24 if m.detail else 12
    left = X-R0
    w.panel(left/2, -.3, left, BAND+.3, BRICK, 0)
    w.panel(2*X-left/2, -.3, left, BAND+.3, BRICK, 0)
    pts = arc(R0, n)
    for p, q in zip(pts, pts[1:]):
        m.quad(w.pt(X+p[0], p[1]), w.pt(X+q[0], q[1]), w.pt(X+q[0], BAND), w.pt(X+p[0], BAND), BRICK)
    # Granite plinth and the pale belt course.
    for s in (left/2, 2*X-left/2):
        w.box(s, -.3, left, .16, 1.15, STONE, .08)
    m.box(0, -Y-.02, BAND-.5, 2*X+.72, .72, .5, TRIM)
    # Five upper bays. The outer pair are the widest.
    spans = (5.1, 3.9, 4.6, 3.9, 5.1)
    gap = (2*X-2.8-sum(spans))/4
    s, edge = 1.4, 0
    for b, span in enumerate(spans):
        pier(w, edge, s, BRICK)
        infill(w, s, s+span, 0, b*3, .4 if b % 2 == 0 else .34)
        lintel(w, s, s+span, BRICK)
        edge = s+span
        s = edge+gap
    pier(w, edge, 2*X, BRICK)
    # Gabled brick head with stepped corbels.
    for a, b in ((0, X), (X, 2*X)):
        m.quad(w.pt(a, HEAD), w.pt(b, HEAD), w.pt(b, slope(b-X)), w.pt(a, slope(a-X)), BRICK)
        steps = ((.42, .3, .1), (.16, .22, .22)) if m.detail else ((.16, .26, .2),)
        for down, h, out in steps:
            lo = [w.pt(a, slope(a-X)-down-h, 0), w.pt(b, slope(b-X)-down-h, 0)]
            m.quad(lo[0], lo[1], w.pt(b, slope(b-X)-down-h, out), w.pt(a, slope(a-X)-down-h, out), ARCH)
            m.quad(w.pt(a, slope(a-X)-down-h, out), w.pt(b, slope(b-X)-down-h, out),
                   w.pt(b, slope(b-X)-down, out), w.pt(a, slope(a-X)-down, out), ARCH)
            m.quad(w.pt(a, slope(a-X)-down, out), w.pt(b, slope(b-X)-down, out),
                   w.pt(b, slope(b-X)-down, 0), w.pt(a, slope(a-X)-down, 0), ARCH)
    # Irregular segmental windows. The arch interrupts the two lower rows.
    third = (2.0, 4.0, 5.95, 9.8, 11.8, 15.49, 19.18, 21.18, 25.03, 26.98, 28.98)
    for i, s in enumerate(third):
        old_window(w, s, FLOORS[2], 1.04, 2.1, pane(1, i, 2))
        if i < 3 or i > 7:
            old_window(w, s, FLOORS[1], 1.04, 2.1, pane(1, i, 1))
            old_window(w, s, FLOORS[0], 1.04, 2.15, pane(1, i, 0))
    for i, s in enumerate((9.8, 21.18)):
        old_window(w, s, FLOORS[1]+1.05, 1.04, 1.05, pane(2, i, 1))
    for i, s in enumerate((7.9, 23.08)):
        old_window(w, s, FLOORS[0], 1.04, 2.15, pane(2, i, 0))


def side(m, w, face):
    """Six panelled bays. Alternate bays keep a tier of former goods doors."""
    west = face == 3                      # this wall runs front to back
    bay = w.length/6
    w.panel(w.length/2, -.3, w.length, BAND+.3, SIDE, 0)
    m.quad(w.pt(0, BAND), w.pt(w.length, BAND), w.pt(w.length, BAND, -SET), w.pt(0, BAND, -SET), SILL)
    w.panel(w.length/2, HEAD, w.length, EAVE-HEAD, SIDE, 0)
    lintel(w, 0, w.length, SIDE)
    for i in range(7):
        s = min(max(i*bay, .55), w.length-.55)
        pier(w, s-.55, s+.55, SIDE)
    for b in range(6):
        k = b if west else 5-b            # count from Congress Street
        lo, hi = b*bay+.55, (b+1)*bay-.55
        if b == 0: lo = 1.1
        if b == 5: hi = w.length-1.1
        mid = (lo+hi)/2
        if k == 0:
            infill(w, lo, hi, face, 0)
        else:
            w.panel(mid, BAND, hi-lo, HEAD-BAND, SIDE, -SET)
        goods = k % 2 == 1
        for j, z in enumerate(FLOORS):
            if k == 0 and j > 2:
                continue
            out = -SET if j > 2 else 0
            at = (-1.85, 1.85) if goods else (-1.2, 1.2)
            for q, d in enumerate(at):
                old_window(w, mid+d, z, 1.02, 2.0, pane(face, k*3+q, j), out)
            if goods:                     # former hoistway, now a wider window
                if m.detail:
                    w.panel(mid, z-.17, 1.66, 2.39, SASH, out+.03)
                w.panel(mid, z-.05, 1.42, 2.15, pane(face, k*3+2, j), out+.055)
                if m.detail:
                    w.panel(mid, z-.05, .07, 2.15, SASH, out+.075)
                    w.panel(mid, z+1.35, 1.42, .07, SASH, out+.075)
    if m.detail:
        w.box(w.length/2, EAVE-.3, w.length, .16, .2, ARCH, .08)
        for i in (1, 3, 5):               # downpipes on the piers
            w.box(i*bay, .2, .13, .13, EAVE-.5, "6d6865", .09, False)


def rear(m, w):
    m.quad(w.pt(0, -.3), w.pt(2*X, -.3), w.pt(2*X, EAVE), w.pt(0, EAVE), SIDE)
    m.tri(w.pt(0, EAVE), w.pt(2*X, EAVE), w.pt(X, RIDGE), SIDE)
    for i, s in enumerate((2.4, 6.2, 10.1, 14.0, 18.2, 22.6, 27.8)):
        for j, z in enumerate(FLOORS[1:]):
            old_window(w, s, z, 1.02, 2.0, pane(5, i, j+1))
    # Wide paired openings at the parking court.
    for i, s in enumerate((4.2, 10.1, 16.1, 22.1, 27.6)):
        w.panel(s, .75, 2.9, 2.35, TRIM, .03)
        for q, d in enumerate((-.7, .7)):
            w.panel(s+d, .9, 1.22, 2.05, pane(6, i*2+q, 0), .06)
    if m.detail:
        escape(w, 8.15, 5.2, [z-.25 for z in FLOORS[1:]], 1.2)


def roof(m):
    cut = -Y+2*Y/3                       # the first party wall
    n = 9 if m.detail else 1
    pale = ("b7b4ad", "a5a39e", "bebbb4", "aeaba5", "9d9c98")
    for sign in (-1, 1):
        for i in range(n):
            a, b = X*i/n, X*(i+1)/n
            p = [(sign*a, -Y), (sign*b, -Y), (sign*b, cut), (sign*a, cut)]
            if sign < 0: p.reverse()
            m.quad(*[(x, y, slope(x)) for x, y in p], pale[(i*3+(sign > 0)*2) % 5] if n > 1 else "afaca6")
        p = [(0, cut), (sign*X, cut), (sign*X, Y), (0, Y)]
        if sign < 0: p.reverse()
        m.quad(*[(x, y, slope(x)) for x, y in p], ROOF)
        # Raised drainage wedges found in the lidar along both eaves.
        for y in (-10.7, 2, 14.3):
            e, inner = (sign*X, sign*12.2)
            a, b = (e, y-1.3*sign, EAVE+.62), (e, y+1.3*sign, EAVE+.62)
            c = (inner, y, slope(inner)+.02)
            tint = "aaa8a2" if y < cut else "62666a"
            m.tri(a, b, c, tint)
            low = [(q[0], q[1], EAVE) for q in (a, b)]
            m.quad(low[0], low[1], b, a, SIDE)
            m.tri(low[0], a, c, tint)
            m.tri(b, low[1], c, tint)
    if m.detail:
        for a, b in (((-X, -Y), (0, -Y)), ((0, -Y), (X, -Y)), ((X, -Y), (X, Y)),
                     ((X, Y), (0, Y)), ((0, Y), (-X, Y)), ((-X, Y), (-X, -Y))):
            m.beam((*a, slope(a[0])+.03), (*b, slope(b[0])+.03), .1, "4a4d50", 4)

    # Penthouse and mechanical plant, positioned from survey and lidar.
    m.box(-.25, .25, 20.9, 6.4, 12.9, 5.12, STEEL, top="5d6165", bottom=False)
    m.box(-.35, -4.95, 26.02, 5.7, 2.5, .28, glass("56656f"), bottom=False)
    for x, y, w, d, h in ((-6.5, -.4, 2.0, 3.7, 2.1), (-6.6, 12.9, 2.1, 3.6, 2.0),
                          (10.5, -8, 2.2, 2.6, 2.0), (5.6, 3.8, 2.2, 3.7, 1.05),
                          (8.6, 12.8, 1.9, 3.5, .7)):
        z = slope(x)-.1
        m.box(x, y, z, w, d, h+.1, UNIT, bottom=False)
    # Bent white duct around the east side of the penthouse.
    for x, y, w, d in ((-9, 4.7, .65, 9.4), (-6.35, 9.1, 4.65, .65), (-4.05, 11.1, .65, 3.35)):
        m.box(x, y, slope(x)-.1, w, d, 1.35, "e0e0dc", bottom=False)
    if m.detail:
        for x in (-2.2, -.95, .3, 1.55):
            m.box(x, -4.95, 26.3, .07, 2.5, .05, "aeb3b5", bottom=False)
        for x, y, w, d, h in ((-5, 3.6, 2.2, 1.5, 1), (-7.6, 5.7, 1.9, .8, 1.2),
                              (3.7, -.5, .9, 1.7, .9), (-4.9, 6.6, .9, .9, 1.1)):
            m.box(x, y, slope(x)-.08, w, d, h, "a6a9a8", bottom=False)
        for x, y in ((-12, -9), (-8, -9.5), (-3, -9), (4, -14), (8, -13), (11, 2), (9, -3), (6, -3)):
            m.box(x, y, slope(x)-.05, .8, .8, .24, "c3c6c5", bottom=False)
        for x, y in ((-6.5, -1.3), (-6.5, .5), (-6.6, 12), (-6.6, 13.8)):
            m.column(x, y, slope(x)+(2.1 if y < 5 else 2.0), .62, .1, "5b6063", 10)


def build(m):
    ring_ = [(-X, -Y), (X, -Y), (X, Y), (-X, Y)]
    f, r, b, l = m.walls(ring_)
    front(m, f)
    entrance(m, f)
    side(m, r, 3)
    rear(m, b)
    side(m, l, 4)
    roof(m)
