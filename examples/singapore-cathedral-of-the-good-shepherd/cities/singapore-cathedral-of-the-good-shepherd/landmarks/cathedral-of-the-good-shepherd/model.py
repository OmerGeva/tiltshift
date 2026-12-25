"""Cathedral of the Good Shepherd, a Latin-cross church of 1847 with a later nave.

The origin is on the nave axis. Queen Street and the carriage porch are on the
negative Y side, Victoria Street and the steeple on the positive Y side.
Plan extents follow one Open Buildings outline. Heights are estimates.
"""
from math import cos, pi, sin, tau

from art import circle, glass, leaf, metal, shingle, warm, washed

NAVE, FRONT, EAST = 8.5, -31.25, 26.95      # faces of the entablature
ARM, ARM0, ARM1 = 16.3, 4.5, 18.85          # transepts
PORCH, PORCH0, PORCH1 = 12.15, -11.9, -5.9  # small side porticos
OVER = .76                                  # cornice overhang


def cross(o=0, front=FRONT, east=EAST, arm=ARM, porch=PORCH):
    """The plan outline, pushed out by o metres."""
    right = [(NAVE+o, front-o), (NAVE+o, PORCH0-o), (porch+o, PORCH0-o), (porch+o, PORCH1+o),
             (NAVE+o, PORCH1+o), (NAVE+o, ARM0-o), (arm+o, ARM0-o), (arm+o, ARM1+o),
             (NAVE+o, ARM1+o), (NAVE+o, east+o)]
    return right + [(-x, y) for x, y in right[::-1]]


PLACE = dict(
    name="Cathedral of the Good Shepherd",
    at=[103.85123312, 1.29607182],
    angle=-128.86,
    group="attraction",
    view=[0, -1, 11, 19.55, 62, 93],
    detail=60,
    replace=[cross(OVER)],
    lot=dict(ground=cross(.95), surface="plaza"),
)

WALL = "e6dabb"
PALE = "eee4ca"
WHITE = "f5f2e9"
TRIM = washed("f6f0e0")
SHADE = "cfc6b1"
TILE = shingle("b8674c")
STEP = "a9a59b"
DARK = "3a2f2b"
PANE = glass("35493f")
LAMP = warm("4a5a48")
LOUVRE = "a3a59c"
IRON = metal("3a3b3a")

BASE = .55              # floor of the church, three steps up
BEAM = 6.9              # underside of the entablature
EAVE = 9.0
PITCH = .66
HALF = NAVE + OVER
RIDGE = EAVE + HALF*PITCH
TOWER = 22.9            # centre of the steeple on the nave axis


class Side:
    """One face, seen from outside: u runs right, v runs outward."""
    def __init__(self, m, x, y, turn):
        self.m, self.x, self.y, self.a = m, x, y, turn*pi/2
        self.c, self.s = round(cos(self.a)), round(sin(self.a))

    def xy(self, u, v=0):
        return self.x+u*self.c+v*self.s, self.y+u*self.s-v*self.c

    def p(self, u, v, z):
        return (*self.xy(u, v), z)

    def quad(self, points, tint):
        self.m.quad(*[self.p(*q) for q in points], tint)

    def box(self, u, v, z, w, d, h, tint, bottom=False, top=None):
        self.m.box(*self.xy(u, v), z, w, d, h, tint, self.a, top, bottom)

    def wall(self, w, v=0):
        return self.m.wall(self.xy(-w, v), self.xy(w, v))


def column(m, x, y, z, top, r=.46):
    n = 14 if m.detail else 6
    m.box(x, y, z, r*2.7, r*2.7, .22, TRIM, bottom=False)
    if m.detail:
        m.lathe(x, y, [(r*1.3, z+.22), (r*1.25, z+.36), (r, z+.46), (r*.97, z+2.4), (r*.82, top-.42),
                       (r*.98, top-.36), (r*.84, top-.3), (r*1.25, top-.16)], TRIM, n)
    else:
        m.column(x, y, z+.22, r, top-z-.38, TRIM, n, r*.85, cap=False)
    m.box(x, y, top-.17, r*2.6, r*2.6, .17, TRIM, top=False)


def pillar(m, x, y, z, top, w=1.0):
    m.box(x, y, z, w+.3, w+.3, .4, TRIM, bottom=False)
    m.box(x, y, z+.4, w, w, top-z-.4, TRIM, top=False, bottom=False)
    if m.detail:
        m.box(x, y, top-.62, w+.1, w+.1, .1, TRIM)
    m.box(x, y, top-.3, w+.24, w+.24, .3, TRIM, top=False)


def disc(w, s, z, r, out, tint, n):
    for i in range(n):
        a, b = tau*i/n, tau*(i+1)/n
        w.model.tri(w.pt(s, z, out), w.pt(s+r*cos(a), z+r*sin(a), out), w.pt(s+r*cos(b), z+r*sin(b), out), tint)


def pediment(f, half, vent=.62):
    """Tympanum, raking cornice and pale coping. The frame lies on the beam face."""
    m, rz = f.m, EAVE+half*PITCH
    v0, v1, back = OVER, .06, OVER-1.15
    f.quad([(-half, v1, EAVE-.1), (half, v1, EAVE-.1), (half*.01, v1, rz), (-half*.01, v1, rz)], PALE)
    lo, hi = -.5, .2
    for side in (-1, 1):
        a, b = ((-half, EAVE), (0, rz)) if side < 0 else ((0, rz), (half, EAVE))
        (u0, z0), (u1, z1) = a, b
        f.quad([(u0, v0, z0+lo), (u1, v0, z1+lo), (u1, v0, z1+hi), (u0, v0, z0+hi)], TRIM)
        f.quad([(u0, v0, z0+hi), (u1, v0, z1+hi), (u1, back, z1+hi), (u0, back, z0+hi)], WHITE)
        f.quad([(u0, v1, z0+lo), (u1, v1, z1+lo), (u1, v0, z1+lo), (u0, v0, z0+lo)], SHADE)
        f.quad([(u1, back, z1), (u0, back, z0), (u0, back, z0+hi), (u1, back, z1+hi)], SHADE)
        f.quad([(side*half, v0 if side > 0 else back, EAVE), (side*half, back if side > 0 else v0, EAVE),
                (side*half, back if side > 0 else v0, EAVE+hi), (side*half, v0 if side > 0 else back, EAVE+hi)], TRIM)
        if m.detail:      # a second, inner fillet follows the slope
            f.quad([(u0, .3, z0-.78), (u1, .3, z1-.78), (u1, .3, z1+lo), (u0, .3, z0+lo)], WHITE)
    w, z = f.wall(half), EAVE+half*PITCH*.4
    n = 20 if m.detail else 8
    disc(w, half, z, vent, .12, TRIM, n)
    disc(w, half, z, vent*.72, .16, SHADE, n)


def crucifix(m, x, y, z, h, across, r=.09, tint=WHITE, turn=0):
    m.box(x, y, z, r*2, r*2, h, tint, turn, bottom=False)
    m.box(x, y, z+h*.62, across, r*2, r*2, tint, turn)


def frieze(f, half):
    """Paired triglyph blocks above the supports."""
    if f.m.detail:
        n = max(3, round(half/1.05))
        for i in range(-n, n+1):
            u = i*(half-.55)/n
            for d in (-.16, .16):
                f.box(u+d, .06, 7.5, .2, .1, .72, WHITE, top=False)


def entablature(m):
    m.prism(cross(), BEAM, 7.32, TRIM, cap=False, bottom=True)
    m.prism(cross(.1), 7.32, 7.46, TRIM, cap=False, bottom=False)
    m.prism(cross(), 7.46, 8.25, PALE, cap=False)
    if m.detail:
        m.prism(cross(.28), 8.25, 8.5, TRIM, cap=False, bottom=True)
        m.prism(cross(.5), 8.5, 8.68, TRIM, cap=False, bottom=True)
    m.prism(cross(OVER), 8.68 if m.detail else 8.4, EAVE, TRIM, cap=False, bottom=True)


def arched(m, w, s, z, width, h, lamp=False, kind="glass", trim=.27):
    n = 12 if m.detail else 5
    w.arch(s, z-.12, width+trim*2, h+trim+.12, TRIM, .07, n)
    if kind == "blind":
        w.arch(s, z, width, h, PALE, .11, n)
        return
    w.arch(s, z, width, h, (LAMP if lamp else PANE) if kind == "glass" else LOUVRE, .11, n)
    spring = z+h-width/2
    w.panel(s, spring-.06, width, .12, WHITE, .15)
    if not m.detail:
        return
    w.box(s, z-.26, width+trim*2+.2, .36, .16, TRIM)
    if kind == "glass":
        w.panel(s, z, .055, spring-z, WHITE, .15)
        for i in range(1, 8):
            w.panel(s, z+(spring-z)*i/8, width, .055, WHITE, .155)
        for i in range(1, 6):
            a, r = pi*i/6, width/2
            c, d = cos(a)*.025, sin(a)*.025
            p = [(s+d, spring-c), (s+r*cos(a)+d, spring+r*sin(a)-c),
                 (s+r*cos(a)-d, spring+r*sin(a)+c), (s-d, spring+c)]
            m.quad(*[w.pt(u, v, .15) for u, v in p], WHITE)
    else:
        w.panel(s, z, .09, h-.02, WHITE, .16)
        for i in range(1, 10):
            w.panel(s, z+(h-.35)*i/10, width*.92, .045, SHADE, .14)


def door(m, w, s, z, width, h, tint=WHITE):
    w.panel(s, z, width+.5, h+.28, TRIM, .06)
    w.panel(s, z, width, h, tint, .1)
    if m.detail:
        w.panel(s, z, .05, h, SHADE, .14)
        for d in (-.25, .25):
            for a, b in ((.06, .26), (.36, .28), (.68, .26)):
                w.panel(s+d*width, z+h*a, width*.32, h*b, SHADE, .13)


def flank(m, f, half, spacing, v, z, r=.46):
    """Square corner piers, then single, paired and single round columns."""
    for side in (-1, 1):
        pillar(m, *f.xy(side*half, v), z, BEAM)
        for u in spacing:
            column(m, *f.xy(side*u, v), z, BEAM, r)


def body(m):
    n, front, arm, east = NAVE-.35, -24.8, 13.2, 23.7
    right = [(n, front), (n, ARM0+.35), (arm, ARM0+.35), (arm, ARM1-.35), (n, ARM1-.35), (n, east)]
    m.prism(right+[(-x, y) for x, y in right[::-1]], 0, BEAM, WALL, cap=False)
    right = [(NAVE+.1, front-.1), (NAVE+.1, ARM0-.1), (arm+.1, ARM0-.1), (arm+.1, ARM1+.1),
             (NAVE+.1, ARM1+.1), (NAVE+.1, east+.1)]
    m.prism(right+[(-x, y) for x, y in right[::-1]], 0, 1.0, TRIM)


def pilaster(m, f, u, v, w=.85, d=.55):
    f.box(u, v-d/2, 1.0, w, d, BEAM-1.0, TRIM, top=False)
    if m.detail:
        f.box(u, v-d/2+.06, BEAM-.3, w+.2, d+.12, .3, TRIM, bottom=True)


def nave_side(m, f, dark):
    """Four arched windows and a tall door under the little portico."""
    mid = (PORCH0+PORCH1)/2
    sign = f.s                                  # u increases with y on the right side
    w = f.wall(1, -.35)
    for i, y in enumerate((-20.6, -15.0, -2.8, 1.8)):
        arched(m, w, 1+sign*y, 1.55, 1.5, 4.25, lamp=i in dark)
    for y in (-24.3, -17.8, PORCH0+.5, PORCH1-.5, -.55, 4.0):
        pilaster(m, f, sign*y, 0)
    arched(m, w, 1+sign*mid, BASE, 1.5, 5.4, lamp=True)
    w.panel(1+sign*mid, BASE, 1.5, 4.55, WHITE, .15)
    if m.detail:
        for d in (-.37, .37):
            for z in (.75, 2.2, 3.7):
                w.panel(1+sign*mid+d, z, .5, 1.2, SHADE, .17)
    g = Side(m, f.xy(0, PORCH-NAVE)[0], mid, 1 if sign > 0 else 3)
    half = (PORCH1-PORCH0)/2
    g.box(0, -1.85, 0, 2*half, 3.7, .36, STEP)
    g.box(0, .35, 0, 3.2, .8, .18, STEP)
    for u in (-half+.5, half-.5):
        pillar(m, *g.xy(u, -.5), .36, BEAM, .95)
    frieze(g, half)
    pediment(g, half+OVER, .34)
    x, y = g.xy(0, OVER-.55)
    crucifix(m, x, y, EAVE+(half+OVER)*PITCH+.15, 1.15, .7, .08, turn=pi/2)
    m.light(*g.xy(0, -1.8), 5.6, 3.2, "ffd39a")


def transept(m, f, dark):
    half = (ARM1-ARM0)/2
    # Broad steps and floor of the end portico.
    for i in range(3 if m.detail else 1):
        k = i if m.detail else 1
        f.box(0, -1.55+.22*(1-k), 0, 2*half+.9-.5*k, 3.1+.9-.5*k, BASE*(i+1)/3 if m.detail else BASE, STEP)
    flank(m, f, half-.5, (half-1.75, 2.85, 1.65), -.5, BASE)
    w = f.wall(half-.35, 13.2-ARM)
    c = half-.35
    door(m, w, c, BASE, 1.45, 3.3)
    arched(m, w, c, 4.7, 1.3, 1.6, lamp=True, trim=.2)
    for i, s in enumerate((-3.7, 3.7)):
        arched(m, w, c+s, 1.55, 1.5, 4.25, lamp=i in dark)
    for u in (-half+.45, half-.45):
        f.box(u, 13.2-ARM-.05, 1.0, .85, .5, BEAM-1.0, TRIM, top=False)
    frieze(f, half)
    pediment(f, half+OVER, .5)
    m.light(*f.xy(0, -1.6), 5.6, 4, "ffd39a")
    # The long sides of the arm: glazed towards Queen Street, walled up behind.
    right = f.s > 0
    for y, turn, kind in ((ARM0+.35, 0, "glass"), (ARM1-.35, 2, "blind")):
        g = Side(m, (1 if right else -1)*(NAVE+13.2)/2, y, turn)
        arched(m, g.wall(2.0), 2.0, 1.55, 1.5, 4.25, lamp=right, kind=kind)
        for u in (-1.9, 1.9):
            pilaster(m, g, u, .35, .8)


def west(m):
    f = Side(m, 0, FRONT, 0)
    # Cars pass between these supports, so the porch floor is at grade.
    flank(m, f, 7.95, (6.6, 2.95, 1.65), -.5, .06, .5)
    m.box(0, -28, 0, 17.4, 7, .06, "8f8c85", bottom=False)
    for i in range(3):
        m.box(0, -25.2-.17*(3-i), 0, 15.6, 1.2+.34*(3-i), BASE*(i+1)/3, STEP, bottom=False)
    w = f.wall(NAVE-.35, FRONT+24.8)
    c = NAVE-.35
    for s in (-5.0, 0, 5.0):
        door(m, w, c+s, BASE, 1.75, 2.95, DARK if s == 0 else WHITE)
    w.box(c, 3.95, 2*c, .22, .2, TRIM)
    for s in (-5.0, 5.0):
        arched(m, w, c+s, 4.25, 1.45, 2.35, kind="louvre", trim=.2)
    w.arch(c, 4.2, 1.7, 2.6, TRIM, .07, 12 if m.detail else 5)
    w.arch(c, 4.4, 1.05, 2.05, warm("b9a98a"), .11, 12 if m.detail else 5)   # blank niche
    for s in (-7.6, -2.5, 2.5, 7.6):
        w.box(c+s, BASE, .85, .5, BEAM-BASE, TRIM)
    frieze(f, NAVE)
    pediment(f, HALF, .72)
    crucifix(m, 0, FRONT-OVER+.6, RIDGE+.15, 1.75, 1.1, .11)
    for x in (-4.5, 4.5):
        m.light(x, -28, 5.8, 5, "ffd39a")


def east(m):
    f = Side(m, 0, EAST, 2)
    for i in range(3 if m.detail else 1):
        k = i if m.detail else 1
        f.box(0, -1.6+.2*(1-k), 0, 2*NAVE+.9-.45*k, 3.2+.8-.4*k, BASE*(i+1)/3 if m.detail else BASE, STEP)
    flank(m, f, 7.95, (6.6, 2.95, 1.65), -.5, BASE)
    w, c = f.wall(NAVE-.35, 23.7-EAST), NAVE-.35
    for s in (-5.0, 5.0):
        door(m, w, c+s, BASE, 1.4, 2.7)
    for s in (-5.0, 0, 5.0):
        w.panel(c+s, 4.5, 1.5, 1.4, TRIM, .06)
        w.panel(c+s, 4.65, 1.1, 1.1, PANE, .1)
    for u in (-NAVE+.4, NAVE-.4):
        f.box(u, 23.7-EAST-.05, 1.0, .85, .5, BEAM-1.0, TRIM, top=False)
    for x, turn, on in ((NAVE-.35, 1, False), (-NAVE+.35, 3, True)):
        g = Side(m, x, 21.1, turn)
        arched(m, g.wall(1.5), 1.5, 1.55, 1.4, 4.1, lamp=on)
    frieze(f, NAVE)
    pediment(f, HALF, .6)
    m.light(0, 25.2, 5.8, 4.5, "ffd39a")


def roofs(m):
    a, b = FRONT-.4, EAST+.4
    for side in (-1, 1):
        q = [(side*HALF, a, EAVE), (side*HALF, b, EAVE), (0, b, RIDGE), (0, a, RIDGE)]
        m.quad(*(q if side > 0 else q[::-1]), TILE)
        # Cross roofs meet the nave slope in straight valleys.
        for y0, y1, out in ((ARM0, ARM1, ARM), (PORCH0, PORCH1, PORCH)):
            half, mid = (y1-y0)/2+OVER, (y0+y1)/2
            rz, x0, x1 = EAVE+half*PITCH, side*(HALF-half), side*(out+.4)
            for d in (-1, 1):
                q = [(side*HALF, mid+d*half, EAVE), (x1, mid+d*half, EAVE), (x1, mid, rz), (x0, mid, rz)]
                m.quad(*(q if side*d < 0 else q[::-1]), TILE)
            if m.detail:
                m.beam((x0, mid, rz+.03), (x1, mid, rz+.03), .1, TILE, 5)
    # The raised strip along the ridge, open below its eaves for ventilation.
    y0, y1, half, up = -20.0, TOWER-3, 2.9, .72
    for side in (-1, 1):
        low = RIDGE-half*PITCH
        x, inner = side*half, side*(half-.45)
        q = [(x, y0, low+up), (x, y1, low+up), (0, y1, RIDGE+up), (0, y0, RIDGE+up)]
        m.quad(*(q if side > 0 else q[::-1]), TILE)
        q = [(inner, y0, low), (inner, y1, low), (inner, y1, low+up), (inner, y0, low+up)]
        m.quad(*(q if side > 0 else q[::-1]), DARK)
        q = [(x, y0, low+up-.2), (x, y1, low+up-.2), (x, y1, low+up), (x, y0, low+up)]
        m.quad(*(q if side > 0 else q[::-1]), "8b4a38")
    m.beam((0, y0, RIDGE+up+.03), (0, y1, RIDGE+up+.03), .11, WHITE, 5 if m.detail else 3)
    # A pale gable wall and full-width coping close the raised strip.
    y, t = y0-.35, .7
    for side in (-1, 1):
        for u0, u1, lift in ((0, half+.25, up+.28), (half+.25, HALF, .24)):
            z = lambda u: RIDGE-u*PITCH
            p, q = (side*u0, z(u0)), (side*u1, z(u1))
            if side < 0:
                p, q = q, p
            (xa, za), (xb, zb) = p, q
            for yy, flip in ((y, False), (y+t, True)):
                r = [(xa, yy, za-.02), (xb, yy, zb-.02), (xb, yy, zb+lift), (xa, yy, za+lift)]
                m.quad(*(r[::-1] if flip else r), WHITE)
            m.quad((xa, y, za+lift), (xb, y, zb+lift), (xb, y+t, zb+lift), (xa, y+t, za+lift), WHITE)
        u, z0 = side*(half+.25), RIDGE-(half+.25)*PITCH
        q = [(u, y, z0+.2), (u, y+t, z0+.2), (u, y+t, z0+up+.28), (u, y, z0+up+.28)]
        m.quad(*(q if side > 0 else q[::-1]), WHITE)


def steeple(m):
    y = TOWER
    m.box(0, y, 10.8, 6.0, 6.0, 4.1, PALE, bottom=False)
    m.box(0, y, 14.9, 6.5, 6.5, .3, TRIM)
    # Belfry, with three engaged columns on every corner.
    z, top, core = 15.2, 19.6, 2.1
    m.box(0, y, z, core*2, core*2, top-z, PALE, top=False, bottom=False)
    n = 9 if m.detail else 5
    for sx in (-1, 1):
        for sy in (-1, 1):
            for u, v in ((2.17, 2.17), (1.55, 2.17), (2.17, 1.55)):
                m.column(sx*u, y+sy*v, z, .29, top-z, TRIM, n, .25, cap=False)
                if m.detail:
                    m.box(sx*u, y+sy*v, z, .7, .7, .16, TRIM, bottom=False)
                    m.box(sx*u, y+sy*v, top-.25, .68, .68, .25, TRIM, top=False)
    m.box(0, y, top, 4.9, 4.9, .55, TRIM)
    m.box(0, y, top+.55, 5.7, 5.7, .22, TRIM)
    m.box(0, y, top+.77, 4.8, 4.8, 1.35, PALE, bottom=False)
    m.box(0, y, top+2.12, 5.0, 5.0, .16, TRIM)
    for turn in range(4):
        a = turn*pi/2
        f = Side(m, round(sin(a))*2.1, y-round(cos(a))*2.1, turn)
        arched(m, f.wall(1.0), 1.0, z+.2, 1.45, 3.75, kind="louvre", trim=.2)
        # Low pediment with its small round boss.
        g, zz, h = f, top+.77, 1.05
        m.tri(g.p(-2.85, .5, zz), g.p(2.85, .5, zz), g.p(0, .5, zz+h), PALE)
        for side in (-1, 1):
            p, q = ((-2.85, zz), (0, zz+h)) if side < 0 else ((0, zz+h), (2.85, zz))
            g.quad([(p[0], .75, p[1]), (q[0], .75, q[1]), (q[0], .75, q[1]+.18), (p[0], .75, p[1]+.18)], TRIM)
            g.quad([(p[0], .75, p[1]+.18), (q[0], .75, q[1]+.18), (q[0], .25, q[1]+.18), (p[0], .25, p[1]+.18)], WHITE)
        if m.detail:
            w = g.wall(1.0)
            disc(w, 1.0, zz+.42, .24, .54, TRIM, 12)
            disc(w, 1.0, zz+.42, .14, .57, SHADE, 10)
    # Octagonal lantern.
    z, top, ph = 21.88, 26.0, pi/8
    m.column(0, y, z, 1.85, top-z, PALE, 8, cap=False, phase=ph)
    m.column(0, y, z, 2.2, .25, TRIM, 8, phase=ph)
    ring = circle(0, y, 1.85, 8, ph)
    for w in m.walls(ring):
        s = w.length/2
        w.panel(s, z+.75, .78, 2.6, TRIM, .04)
        w.panel(s, z+.9, .5, 2.3, LOUVRE, .08)
        if m.detail:
            for i in range(1, 9):
                w.panel(s, z+.9+i*.255, .5, .045, SHADE, .1)
    for x, yy in circle(0, y, 1.9, 8, ph):
        m.column(x, yy, z+.25, .21, top-z-.25, TRIM, 8 if m.detail else 4, .18, cap=False)
    for r, a, b in ((2.13, top, top+.45), (2.55, top+.45, top+.7)):
        m.prism(circle(0, y, r, 8, ph), a, b, TRIM, bottom=True)
    # Eight little gables at the foot of the spire.
    for w in m.walls(circle(0, y, 2.4, 8, ph)):
        L, zz = w.length, top+.7
        m.tri(w.pt(0, zz), w.pt(L, zz), w.pt(L/2, zz+.6), TRIM)
        c = (0, y, zz+.6)
        m.tri(w.pt(0, zz), w.pt(L/2, zz+.6), c, WHITE)
        m.tri(w.pt(L/2, zz+.6), w.pt(L, zz), c, WHITE)
    m.column(0, y, top+.7, 1.75, 6.1, TRIM, 8, .24, phase=ph)
    m.column(0, y, top+6.75, .3, .22, TRIM, 8, phase=ph)
    if m.detail:
        m.ellipsoid(0, y, top+7.15, .24, .24, .24, IRON, 8, 5)
    m.box(0, y, top+6.95, .13, .13, 2.05, IRON)
    m.box(0, y, top+8.2, 1.05, .12, .13, IRON)


def grounds(m):
    """Low clipped hedges against the plinth, inside the paved margin."""
    if not m.detail:
        return
    green = leaf("55743c")
    for side in (-1, 1):
        for a, b in ((-23.8, -13.2), (-4.4, 3.2)):
            m.box(side*(NAVE+.6), (a+b)/2, 0, .6, b-a, .7, green, bottom=False)


def build(m):
    body(m)
    entablature(m)
    west(m)
    east(m)
    nave_side(m, Side(m, NAVE, 0, 1), (0, 2, 3))
    nave_side(m, Side(m, -NAVE, 0, 3), (1, 2))
    transept(m, Side(m, ARM, (ARM0+ARM1)/2, 1), (0,))
    transept(m, Side(m, -ARM, (ARM0+ARM1)/2, 3), (1,))
    roofs(m)
    steeple(m)
    grounds(m)
