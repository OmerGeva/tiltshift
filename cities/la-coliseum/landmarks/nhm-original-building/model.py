"""Natural History Museum of Los Angeles County, the 1913 building.

The origin is under the main dome. The rose garden front faces the negative Y
side, so +X is north and +Y is west. Heights and extents follow 2023 federal
lidar, measured from the ground at the foot of the east steps. The later wings
behind are joined to the 1913 building. They are plain measured masses.
"""
from math import cos, hypot, pi, radians, sin

from art import (ashlar, brick, glass, metal, rectangle, shingle, standing_seam,
                 warm, washed)

ADDED = [[-52.6, 7.6, -8.4, 164.6], [-55.3, 60.5, -52.6, 101.6], [-8.4, 42.6, 5.8, 157],
         [5.8, 42.6, 9.2, 62.5], [5.8, 71.2, 17.9, 91.2], [5.8, 113.5, 18.7, 144.2],
         [-53.6, 164.6, -15.8, 195.2], [-15.8, 157, -7.4, 177.6]]


def ring(w, s, e, n):
    return [[w, s], [e, s], [e, n], [w, n]]


PLACE = dict(
    name="Natural History Museum (1913 Building)",
    at=[-118.28792214, 34.0171355],
    angle=90,
    group="attraction",
    view=[0, 2, 6, 19.0, 60, -64],
    detail=200,
    replace=[ring(-45.8, -9.2, 45.3, 9.2), ring(-16.1, -17.1, 16.1, -9.2), ring(9.2, 9.2, 16.1, 16.1),
             ring(-9.0, 9.2, 9.2, 42.6)] + [ring(*r) for r in ADDED],
)

BRICK = brick("7e4339")
DARK = brick("6c382f")
TERRA = ashlar("dcbd97")
TRIM = "e2c7a3"
SHADE = "c6a37c"
PALE = "ecd9b8"
WHITE = "efe5cf"
GOLD = "e2c884"
BAND = "cfa78c"
COPPER = "5b8c7c"
TILE = shingle("b5674c")
RIB = glass("8fa3a8")
PANE = glass("35434a")
ROOM = warm("4a4a44")
STEP = "c9c6be"
IRON = metal("33403d")
GLOBE = warm("f4ecd9")
STUCCO = "e6dcc6"
DECK = "b9b5aa"
CROWN = "a9a69d"

WALL, EAVE = 8.25, 9.2            # half widths of a gallery wing
ZE, ZR = 9.15, 13.1               # eave and ridge
FLOOR = 2.4                       # entrance floor and water table
PC, PO, PI = 11.4, 15.35, 8.2     # corner pavilion: center, outer wall, inner wall


def extrude(m, w, outline, front, back, tint, edge=None):
    """A flat shape (s, z), seen counterclockwise from outside, given depth."""
    m2 = [w.pt(s, z, front) for s, z in outline]
    for i in range(1, len(m2)-1):
        m.tri(m2[0], m2[i], m2[i+1], tint)
    for (s, z), (t, y) in zip(outline, outline[1:]+outline[:1]):
        m.quad(w.pt(s, z, front), w.pt(s, z, back), w.pt(t, y, back), w.pt(t, y, front), edge or tint)


def arch(s, spring, r, base, n):
    """Outline of an arched opening."""
    return [(s-r, base), (s+r, base)] + [(s+r*cos(pi*i/n), spring+r*sin(pi*i/n)) for i in range(n+1)]


def annulus(m, w, s, z, r0, r1, out, tint, n, a0=0., a1=2*pi):
    for i in range(n):
        a, b = a0+(a1-a0)*i/n, a0+(a1-a0)*(i+1)/n
        m.quad(*[w.pt(s+r*cos(t), z+r*sin(t), out) for r, t in ((r0, a), (r1, a), (r1, b), (r0, b))], tint)


def disc(m, w, s, z, r, out, tint, n):
    c = w.pt(s, z, out)
    for i in range(n):
        a, b = 2*pi*i/n, 2*pi*(i+1)/n
        m.tri(c, w.pt(s+r*cos(a), z+r*sin(a), out), w.pt(s+r*cos(b), z+r*sin(b), out), tint)


def course(w, s0, s1, z, h, out, tint=TRIM):
    """A projecting stone course that stands off the wall face."""
    w.box((s0+s1)/2, z, s1-s0, out+.1, h, tint, (out-.1)/2)


# --- Gallery wings ---------------------------------------------------------

def hip(m, at, start, end, slope_end, inset, h=3.5, tint=RIB):
    """Hipped tile roof. `at` turns (along, across, z) into a point."""
    a, r = (start, end, slope_end), EAVE
    m.quad(at(a[0], -r, ZE), at(a[1], -r, ZE), at(a[2], 0, ZR), at(a[0], 0, ZR), TILE)
    m.quad(at(a[1], r, ZE), at(a[0], r, ZE), at(a[0], 0, ZR), at(a[2], 0, ZR), TILE)
    m.tri(at(a[1], -r, ZE), at(a[1], r, ZE), at(a[2], 0, ZR), TILE)
    for p, q in (((a[0], -r), (a[1], -r)), ((a[1], -r), (a[1], r)), ((a[1], r), (a[0], r))):
        m.quad(at(*p, ZE-.28), at(*q, ZE-.28), at(*q, ZE), at(*p, ZE), SHADE)
    e, u = a[1]-.95, WALL              # soffit
    for p, q, s, t in (((a[0], -u), (e, -u), (a[1], -r), (a[0], -r)), ((e, u), (a[0], u), (a[0], r), (a[1], r)),
                       ((e, -u), (e, u), (a[1], r), (a[1], -r))):
        m.quad(*[at(*c, ZE-.28) for c in (p, q, s, t)], SHADE)
    # A ribbed glass skylight, or the later gray covering on the west wing.
    s0, lift = inset, .1
    z = ZR-h*(ZR-ZE)/r+lift
    s1 = a[1]-(a[1]-a[2])*(r-h)/r
    m.quad(at(s0, -h, z), at(s1, -h, z), at(a[2], 0, ZR+lift), at(s0, 0, ZR+lift), tint)
    m.quad(at(s1, h, z), at(s0, h, z), at(s0, 0, ZR+lift), at(a[2], 0, ZR+lift), tint)
    m.tri(at(s1, -h, z), at(s1, h, z), at(a[2], 0, ZR+lift), tint)
    if m.detail and tint == RIB:
        for i in range(1, 12):
            s = s0+(a[2]-s0)*i/12
            for k in (-1, 1):
                p, q = at(s-.05, k*h, z+.03), at(s+.05, k*h, z+.03)
                c, d = at(s+.05, 0, ZR+lift+.03), at(s-.05, 0, ZR+lift+.03)
                m.quad(*((p, q, c, d) if k < 0 else (q, p, d, c)), PALE)


def gallery(m, a, b, s0, s1, groups, seed):
    """One long brick wall with a low arcade of small arched windows."""
    w = m.wall(a, b)
    m.quad(w.pt(0, FLOOR), w.pt(w.length, FLOOR), w.pt(w.length, ZE-.28), w.pt(0, ZE-.28), BRICK)
    m.quad(w.pt(0, 0), w.pt(w.length, 0), w.pt(w.length, 1.75), w.pt(0, 1.75), DARK)
    course(w, 0, w.length, 1.75, .65, .16)
    n = 8 if m.detail else 3
    pitch = (s1-s0)/groups
    for g in range(groups):
        c = s0+pitch*(g+.5)
        for k in (-1, 0, 1):
            s, lit = c+k*1.42, (g*5+k*3+seed*7) % 9 == 0
            out = arch(s, 4.55, .46, 2.95, n)
            face = [w.pt(p, z, .05) for p, z in out]
            for i in range(1, len(face)-1):
                m.tri(face[0], face[i], face[i+1], ROOM if lit else PANE)
            if m.detail:
                annulus(m, w, s, 4.55, .46, .7, .09, TRIM, 8, 0, pi)
                w.panel(s, 2.82, 1.2, .13, TRIM, .1)
                w.panel(s, 3.9, .92, .06, TRIM, .08)
        if m.detail:
            for k in (-1.5, -.5, .5, 1.5):
                w.panel(c+k*1.42, 2.95, .3, 1.65, TRIM, .07)
        else:
            w.panel(c, 5.12, 4.2, .16, TRIM, .07)
    if m.detail:
        course(w, 0, w.length, 7.55, .2, .1, DARK)
        count = round(w.length/1.05)
        for i in range(count):
            w.box(w.length*(i+.5)/count, ZE-.95, .24, .8, .62, SHADE, .4)


# --- Corner pavilions ------------------------------------------------------

def face(m, w, c, s0, s1, turn, flat):
    """An outer pavilion face centered on c, visible from s0 to s1."""
    course(w, s0, s1+(.16 if turn else 0), 1.75, .65, .16)
    # Tall framed window with a blank panel between its two floors.
    w.box(c, FLOOR, 1.95, .24, 5.7, TRIM, .04)
    for z, h in ((2.8, 1.65), (6.1, 1.5)):
        w.panel(c, z, 1.3, h, ROOM if flat and z > 5 else PANE, .18)
        if m.detail:
            w.panel(c, z+h/2-.04, 1.3, .08, PALE, .2)
    if m.detail:
        w.panel(c, 4.78, 1.3, .95, SHADE, .18)
        w.panel(c, 4.9, 1.05, .71, TRIM, .2)
        for k in (-1.22, 1.22):
            w.box(c+k, 7.1, .3, .36, .95, TRIM, .18)
            w.box(c+k, 6.5, .18, .22, .6, SHADE, .1)
    w.box(c, 8.05, 2.75, .5, .8, TRIM, .2)
    course(w, c-1.6, c+1.6, 8.85, .25, .6)
    for k in (-1, 1) if m.detail else ():
        shape = [(c+k*1.6, 9.1), (c+k*1.45, 9.38), (c+k*1.0, 9.78), (c+k*.5, 9.98), (c+k*.5, 9.68), (c+k*.95, 9.42)]
        extrude(m, w, shape if k > 0 else shape[::-1], .5, .0, TRIM)
    if m.detail:
        m.ellipsoid(*w.pt(c, 9.6, .25), .26, .22, .42, PALE, 7, 4)
    # The cornice stops at the louvered gable, which rises into the dome.
    ends = ((s0, c-.95), (c+.95, s1+(.7 if turn else 0)))
    for a, b in ends:
        if m.detail:
            course(w, a, b, 10.35, .4, .35, SHADE)
        course(w, a, b, 10.75, .55, .7)
    n = 10 if m.detail else 6
    extrude(m, w, arch(c, 11.75, 1.22, 11.3, n), .0, -2.7, TRIM, PALE)
    f = [w.pt(s, z, .06) for s, z in arch(c, 11.75, .92, 10.3, n)]
    for i in range(1, len(f)-1):
        m.tri(f[0], f[i], f[i+1], BRICK)
    if m.detail:
        w.arch(c, 9.95, .5, 2.4, PANE, .1, 6)


def pavilion(m, sx, sy):
    x, y = sorted((sx*PI, sx*PO)), sorted((sy*PI, sy*PO))
    box = [(x[0], y[0]), (x[1], y[0]), (x[1], y[1]), (x[0], y[1])]
    m.prism(box, 0, 11.3, BRICK, cap=CROWN)
    cx, cy = sx*PC, sy*PC
    m.box(cx, cy, 11.3, 6.7, 6.7, .5, BRICK, top=False, bottom=False)
    m.box(cx, cy, 11.8, 7.0, 7.0, .3, TRIM)
    m.dome(cx, cy, 12.1, 3.3, 2.7, GOLD, 28 if m.detail else 12, 7 if m.detail else 3)
    # Walls run so that each face looks outward. The front face turns the corner.
    if sy < 0:
        w = m.wall((x[0], y[0]), (x[1], y[0]))
        s = cx-x[0]
        if sx > 0:
            face(m, w, s, 0, PO-PI, True, False)
            face(m, m.wall((PO, -PO), (PO, -PI)), PO-PC, 0, PO-PI, False, True)
        else:
            w = m.wall((-PO, -PO), (-PI, -PO))
            face(m, w, PO-PC, 0, PO-PI, False, True)
            face(m, m.wall((-PO, -PI), (-PO, -PO)), PC-PI, 0, PO-PI, True, False)
    else:
        face(m, m.wall((PO, PI), (PO, PO)), PC-PI, 0, PO-PI, True, False)
        face(m, m.wall((PO, PO), (PI, PO)), PO-PC, 0, PO-PI, False, False)


# --- Rotunda ---------------------------------------------------------------

def octagon(a):
    r = a/cos(pi/8)
    return [(r*cos(pi/8+k*pi/4), r*sin(pi/8+k*pi/4)) for k in range(8)]


DOME = [(10.55, 15.6), (10.3, 16.0), (9.75, 16.95), (9.0, 17.85), (8.25, 18.7), (7.25, 19.66), (6.25, 20.42),
        (5.25, 21.04), (4.4, 21.5)]
FAR = [DOME[i] for i in (0, 2, 4, 6, 8)]


def rotunda(m):
    m.prism(octagon(11.2), 9, 13.1, BRICK, cap=False)
    for a, z0, z1, tint in ((11.5, 13.1, 13.5, SHADE), (11.35, 13.5, 14.2, TRIM), (11.75, 14.2, 14.55, SHADE)):
        m.prism(octagon(a), z0, z1, tint)
    m.prism(octagon(12.1), 14.55, 14.95, TRIM, bottom=True)
    m.column(0, 0, 14.95, 10.75, .65, TRIM, 32)
    # Eight pairs of pale ribs, each around a tan band, over gold tile fields.
    half = radians(22.5)
    if m.detail:
        cuts = [(-4.6, WHITE), (-3.1, BAND), (3.1, WHITE), (4.6, COPPER), (5.2, GOLD), (15, GOLD), (30, GOLD),
                (39.8, COPPER), (40.4, None)]
    else:
        cuts = [(-4.6, WHITE), (-3.1, BAND), (3.1, WHITE), (4.6, GOLD), (22.5, GOLD), (40.4, None)]
    profile = DOME if m.detail else FAR
    for k in range(8):
        for (a, tint), (b, _) in zip(cuts, cuts[1:]):
            a, b = half+radians(a)+k*pi/4, half+radians(b)+k*pi/4
            for (r, z), (q, y) in zip(profile, profile[1:]):
                m.quad((r*cos(a), r*sin(a), z), (r*cos(b), r*sin(b), z),
                       (q*cos(b), q*sin(b), y), (q*cos(a), q*sin(a), y), tint)
    n = 32 if m.detail else 16
    m.lathe(0, 0, [(4.4, 21.45), (4.3, 21.95), (4.6, 22.05), (4.6, 22.35), (3.7, 22.35), (3.5, 21.0)]
            if m.detail else [(4.4, 21.45), (4.6, 22.35), (3.7, 22.35), (3.5, 21.0)], COPPER, n)
    m.column(0, 0, 21.0, 3.5, .75, RIB, 16 if m.detail else 8, .6)
    m.column(0, 0, 21.75, .45, .45, COPPER, 8 if m.detail else 5, .15)


# --- Entrance --------------------------------------------------------------

FRONT = -16.25                    # face of the entrance block
BAYS = (-3.55, 0, 3.55)
R, SPRING = 1.32, 5.55


def entrance(m):
    w = m.wall((0, FRONT), (1, FRONT))   # s is simply x
    for k in (-1, 1):
        # Brick piers with an oval window and a slit.
        m.box(k*6.95, -14.05, 0, 2.6, 4.4, 8.9, BRICK, top=False, bottom=False)
        lo, hi = sorted((k*5.65, k*8.25))
        course(w, lo, hi, 1.75, .65, .16)
        side = m.wall((8.25, FRONT), (8.25, -PO)) if k > 0 else m.wall((-8.25, -PO), (-8.25, FRONT))
        for z, h, out, tint in ((7.65, .35, .2, TRIM), (8.9, .5, .75, TRIM)):
            m.box(k*(6.95+out/2-.05), (FRONT-out-11.9)/2, z, 2.6+out+.1, -11.9-FRONT+out, h, tint)
        if m.detail:
            annulus(m, w, k*6.95, 6.3, .3, .55, .1, TRIM, 14)
            disc(m, w, k*6.95, 6.3, .3, .06, PANE, 10)
            w.panel(k*6.95, 5.35, .34, .4, TRIM, .08)
            w.panel(k*6.95, 4.05, .3, 1.3, PANE, .05)
            w.panel(k*6.95, 3.9, .5, .14, TRIM, .08)
            w.panel(k*6.95, 8.22, .8, .4, DARK, .04)
        else:
            w.panel(k*6.95, 5.85, .9, .9, TRIM, .06)
        # Attic blocks, their corner posts and stone balls.
        m.box(k*6.9, -13.7, 9.4, 2.5, 4.3, 1.6, BRICK, top=False, bottom=False)
        m.box(k*6.9, -13.75, 11.0, 2.75, 4.65, .3, TRIM)
        for s in (5.95, 7.85):
            m.box(k*s, -15.75, 9.4, .62, .62, 1.9, DARK, top=False, bottom=False)
            m.box(k*s, -15.75, 11.25, .8, .8, .2, TRIM)
            m.ellipsoid(k*s, -15.75, 11.78, .36, .36, .36, PALE, 10 if m.detail else 5, 6 if m.detail else 3)
    # Vestibule roof between the loggia and the rotunda.
    m.box(0, -10.3, 0, 16.4, 4.55, 8.9, BRICK, top=CROWN, bottom=False)
    # Loggia behind the arcade.
    m.box(0, -14.4, 0, 11.3, 3.8, FLOOR, TERRA, top=STEP, bottom=False)
    m.quad((-5.65, -12.6, FLOOR), (5.65, -12.6, FLOOR), (5.65, -12.6, 7.4), (-5.65, -12.6, 7.4), TERRA)
    m.quad((-5.65, FRONT, 7.4), (-5.65, -12.6, 7.4), (5.65, -12.6, 7.4), (5.65, FRONT, 7.4), SHADE)
    for k in (-1, 1):
        ends = [(k*5.65, FRONT), (k*5.65, -12.6)][::k]
        inner = m.wall(ends[1], ends[0])
        inner.panel(inner.length/2, FLOOR, inner.length, 5, TERRA, .0)
    back = m.wall((0, -12.6), (1, -12.6))
    back.panel(0, FLOOR, 1.9, 2.75, PANE, .1)
    back.panel(0, 4.35, 1.7, .55, GLOBE, .13)
    if m.detail:
        for x in BAYS:
            annulus(m, back, x, 5.2, 1.2, 1.45, .08, SHADE, 10, 0, pi)
        back.panel(0, 5.2, 2.3, .16, TRIM, .12)
        back.panel(0, FLOOR, .08, 2, TRIM, .14)
        for x in BAYS:
            m.light(x, -14.6, 6.6, 3.2, "ffbf84", True)
    else:
        m.light(0, -14.6, 6, 4.5, "ffbf84")
    # Arcade wall cut by three round arches.
    n, back_y = 14 if m.detail else 6, .8
    for x in BAYS:
        pts = [(x-R*cos(pi*i/n), SPRING+R*sin(pi*i/n)) for i in range(n+1)]
        left, right = x-1.775 if x > -3 else -5.65, x+1.775 if x < 3 else 5.65
        for (a, za), (b, zb) in zip([(left, SPRING)]+pts, pts+[(right, SPRING)]):
            if b-a > 1e-6:
                m.quad(w.pt(a, za), w.pt(b, zb), w.pt(b, 7.65), w.pt(a, 7.65), TERRA)
        for (a, za), (b, zb) in zip(pts, pts[1:]):
            m.quad(w.pt(a, za), w.pt(a, za, -back_y), w.pt(b, zb, -back_y), w.pt(b, zb), SHADE)
        annulus(m, w, x, SPRING, R, 1.62, .08, PALE, n, 0, pi)
        if m.detail:
            w.box(x, 6.85, .36, .24, .62, TRIM, .12)
    for x in (-5.3, -1.775, 1.775, 5.3):
        y = FRONT-.02+.45
        if m.detail:
            m.box(x, y, FLOOR, 1.15, 1.15, .2, TRIM, bottom=False)
        m.column(x, y, FLOOR, .5, 2.5, TRIM, 14 if m.detail else 8, .46, cap=False)
        m.column(x, y, 4.85, .48, .5, PALE, 12 if m.detail else 6, .66, cap=False)
        m.box(x, y, 5.33, 1.35, 1.3, .24, PALE)
        w.box(x, SPRING, .42, .2, 2.1, PALE, .08)
        w.box(x, 8.0, .42, .2, .9, PALE, .08)
        w.box(x, 9.4, .5, .3, 1.9, TRIM, .1)
    # Entablature. The inscription frieze stays blank.
    course(w, -5.65, 5.65, 7.65, .35, .2)
    m.quad(w.pt(-5.65, 8), w.pt(5.65, 8), w.pt(5.65, 8.9), w.pt(-5.65, 8.9), TERRA)
    course(w, -5.65, 5.65, 8.9, .5, .62)
    m.box(0, -14.3, 8.7, 11.3, 3.6, .2, CROWN, bottom=False)
    m.box(0, -15.75, 9.4, 11.3, 1, 1.65, TERRA, top=False, bottom=False)
    course(w, -5.65, 5.65, 11.05, .25, .2)
    m.quad((-5.65, FRONT, 11.3), (5.65, FRONT, 11.3), (5.65, -15.25, 11.3), (-5.65, -15.25, 11.3), TRIM)
    if m.detail:
        for x in BAYS:
            w.panel(x, 8.12, 2.7, .66, TRIM, .03)
        for k in (-1, 1):
            w.panel(k*3.65, 9.75, 2.6, 1.0, SHADE, .04)
            w.panel(k*3.65, 9.87, 2.36, .76, TRIM, .07)
    # Raised center with a wreath around a blank disc.
    m.box(0, -15.72, 11.3, 4.3, 1.1, 1.3, TERRA, top=False, bottom=False)
    m.box(0, -15.72, 12.55, 4.75, 1.45, .35, TRIM)
    k = 20 if m.detail else 10
    disc(m, w, 0, 10.75, .98, .1, PALE, k)
    ringed = [w.pt(1.17*cos(2*pi*i/k), 10.75+1.17*sin(2*pi*i/k), .2) for i in range(k)]
    m.rail(ringed, .24, SHADE, 6 if m.detail else 3, True)
    w.box(0, 11.75, .5, .4, .85, PALE, .2)
    for k in (-1, 1):
        # Scrolled shoulders.
        curve = [(2.15, 11.3), (5.2, 11.3), (4.7, 11.55), (4.2, 12.0), (3.7, 11.95), (3.3, 12.3), (2.8, 12.6),
                 (2.15, 12.5)]
        fan = [(k*s, z) for s, z in curve]
        extrude(m, w, fan if k > 0 else fan[::-1], -.05, -.55, TRIM)
        if m.detail:
            for s, z, r in ((2.78, 11.98, .52), (4.12, 11.68, .28)):
                annulus(m, w, k*s, z, r*.55, r, .0, SHADE, 12)
                disc(m, w, k*s, z, r*.3, .0, SHADE, 6)
        # Finials beside the crest.
        m.lathe(k*1.9, -15.8, [(.2, 12.9), (.27, 13.15), (.14, 13.35), (.2, 13.5), (0.01, 13.95)], PALE,
                8 if m.detail else 4)
        crest = [(k*s, z) for s, z in ((0, 12.9), (1.55, 12.9), (1.45, 13.15), (.95, 13.2), (.5, 13.55), (.42, 14.1), (0, 14.15))]
        extrude(m, w, crest if k > 0 else crest[::-1], -.2, -.6, TRIM)
        # Eagle on its globe, facing the garden.
        wing = [(k*s, z) for s, z in ((.12, 14.75), (.5, 14.8), (.88, 14.6), (1.13, 14.4), (1.05, 15.05), (.72, 15.65), (.4, 15.72), (.15, 15.35))]
        extrude(m, w, wing if k > 0 else wing[::-1], -.28, -.5, SHADE)
    sides = (10, 6) if m.detail else (5, 3)
    m.ellipsoid(0, FRONT+.4, 14.4, .32, .32, .32, SHADE, *sides)
    m.ellipsoid(0, FRONT+.36, 15.1, .24, .28, .48, SHADE, *sides)
    m.ellipsoid(0, FRONT+.2, 15.62, .15, .22, .18, SHADE, *sides)
    # Flagpole behind the crest.
    m.beam((0, -14.4, 8.9), (0, -14.4, 23), .08, metal("d8d8d2"), 6 if m.detail else 4, .05)
    fly = m.wall((0, -14.4), (1.7, -14.05))
    for i in range(5 if m.detail else 1):
        h = .3 if m.detail else 1.5
        for out, turn in ((0, 1), (0, -1)):
            c = [fly.pt(*q, out) for q in ((0, 21.2+i*h), (fly.length, 21.2+i*h), (fly.length, 21.2+(i+1)*h), (0, 21.2+(i+1)*h))]
            m.quad(*c[::turn], "e8e4da" if i % 2 else "b5463f")
    for out, turn in ((.02, 1), (-.02, -1)):
        c = [fly.pt(*q, out) for q in ((0, 21.8), (.75, 21.8), (.75, 22.7), (0, 22.7))]
        m.quad(*c[::turn], "3a4a72")


def steps(m):
    m.box(0, -17.4, 0, 12.4, 2.3, FLOOR, STEP, bottom=False)
    top, foot, n = -18.5, -23.9, 14
    if m.detail:
        for i in range(n-1):
            y0 = foot+(top-foot)*i/(n-1)
            z = FLOOR*(i+1)/n
            y1 = foot+(top-foot)*(i+1)/(n-1)
            m.quad((-6.4, y0, z-FLOOR/n), (6.4, y0, z-FLOOR/n), (6.4, y0, z), (-6.4, y0, z), "b4b1a9")
            m.quad((-6.4, y0, z), (6.4, y0, z), (6.4, y1, z), (-6.4, y1, z), STEP)
        for x in (-6.2, 0, 6.2):
            m.rail([(x, -18.3, 3.3), (x, -23.9, .95)], .035, metal("a9adad"), 4)
            for y in (-18.3, -20.2, -22.05, -23.9):
                z = FLOOR*(1-max(0, -18.5-y)/5.4)
                m.beam((x, y, z), (x, y, z+.92), .03, metal("a9adad"), 4)
    else:
        m.quad((-6.4, foot, 0), (6.4, foot, 0), (6.4, top, FLOOR), (-6.4, top, FLOOR), STEP)
    for k in (-1, 1):
        m.box(k*7.45, -19.05, 0, 2.1, 4.1, 2.45, TERRA, top=False, bottom=False)
        m.box(k*7.45, -19.05, 2.4, 2.35, 4.35, .4, TRIM)
        m.box(k*7.45, -22.6, 0, 2.1, 3.0, 1.45, TERRA, top=False, bottom=False)
        m.box(k*7.45, -22.55, 1.4, 2.35, 3.2, .4, TRIM)
        x, y = k*7.45, -23.0
        m.box(x, y, 1.8, .85, .85, .3, IRON, bottom=False)
        m.column(x, y, 2.1, .24, 1.95, IRON, 8 if m.detail else 5, .17)
        if m.detail:
            m.column(x, y, 2.1, .42, .5, IRON, 8, .24)
            m.column(x, y, 3.85, .18, .25, IRON, 8, .3)
        m.ellipsoid(x, y, 4.42, .33, .33, .33, GLOBE, *((10, 6) if m.detail else (5, 3)))
        m.light(x, y, 4.4, 5, "ffcf98")


# --- Later wings, plain measured masses -----------------------------------

def mass(m, w, s, e, n, z, tint=STUCCO, cap=DECK, z0=0):
    m.box((w+e)/2, (s+n)/2, z0, e-w, n-s, z-z0, tint, top=cap, bottom=False)


def windows(m, a, b, z, w, h, n, seed):
    side = m.wall(a, b)
    for i in range(n):
        side.panel(side.length*(i+.5)/n, z, w, h, ROOM if (i*7+seed*3) % 11 == 0 else PANE, .06)


def additions(m):
    # Aisles of the 1925 and 1930 halls: outer tile slopes, then a lower glazed strip.
    s, e = 7.6, 154
    for out, top, inner in ((-52.6, -45.4, -39), (-8.4, -14.6, -21.7)):
        k = 1 if out < inner else -1
        lo, hi = sorted((out, inner))
        ends = (s, e)
        def q(x0, z0, x1, z1, tint, y0=s, y1=e):
            p = [(x0, y0, z0), (x0, y1, z0), (x1, y1, z1), (x1, y0, z1)]
            m.quad(*(p[::-1] if k > 0 else p), tint)
        q(out, 0, out, 16.2, STUCCO)
        q(out, 16.2, top, 18.6, TILE)
        q(top, 18.6, top+k*.01, 15.7, STUCCO)
        q(top, 15.7, inner, 15.7, DECK)
        for y, f in ((s, 1), (e, -1)):
            p = [(out, y, 0), (inner, y, 0), (inner, y, 15.7), (top, y, 15.7), (top, y, 18.6), (out, y, 16.2)]
            if k*f < 0:
                p = p[::-1]
            for i in range(1, 5):
                m.tri(p[0], p[i], p[i+1], STUCCO) if k*f > 0 else m.tri(p[-1], p[i-1], p[i], STUCCO)
        mass(m, *((top, s, inner, 14.5) if k > 0 else (inner, s, top, 14.5)), 18.4, cap=TILE, z0=15.7)
        # Skylight bays between the ribs.
        a0, a1 = sorted((top+k*.9, inner-k*.5))
        for y0, y1 in ((16, 60), (102, 143)) if k > 0 else ((16, 71), (92, 143)):
            m.quad((a0, y0, 15.8), (a1, y0, 15.8), (a1, y1, 15.8), (a0, y1, 15.8), glass("a9b3ad"))
            if m.detail:
                count = round((y1-y0)/5.2)
                for i in range(count+1):
                    m.box((a0+a1)/2, y0+(y1-y0)*i/count, 15.7, a1-a0, .4, .95, STUCCO, bottom=False)
    mass(m, -39, 7.6, -21.7, 60.5, 24.3)
    mass(m, -39, 101.5, -21.7, 143, 24.3)
    mass(m, -39, 143, -21.7, 157, 22.6)
    # Center block with its tile roof, corner towers and the south entrance.
    mass(m, -39, 60.5, -21.7, 101.5, 24.4)
    a, b, y0, y1 = -39.2, -21.7, 60.5, 101.5
    r, zr = -29.6, 27.9
    m.quad((a, y1, 24.5), (a, y0, 24.5), (r, y0, zr), (r, y1, zr), TILE)
    m.quad((b, y0, 24.6), (b, y1, 24.6), (r, y1, zr), (r, y0, zr), TILE)
    m.tri((a, y0, 24.4), (b, y0, 24.4), (r, y0, zr), STUCCO)
    m.tri((b, y1, 24.4), (a, y1, 24.4), (r, y1, zr), STUCCO)
    mass(m, -29.4, 60.5, -21.5, 68, 27.9, z0=15.7)
    mass(m, -29.4, 94, -21.5, 101.5, 27.9, z0=15.7)
    mass(m, -55.3, 60.5, -39, 101.6, 17.8)
    windows(m, (-39, 101.5), (-39, 60.5), 20.6, 1.0, 1.7, 12, 1)
    south = m.wall((-55.3, 101.6), (-55.3, 60.5))
    c = south.length/2
    south.box(c, 13.9, 26, 1.7, .6, STUCCO, .8)
    south.box(c, 2.2, 9.6, .3, 5.8, PALE, .1)
    for i in (-1, 0, 1):
        south.panel(c+i*3, 2.3, 2.2, 5, PANE, .3)
    windows(m, (-21.7, 8), (-21.7, 60), 20.4, 1.6, 2.2, 11, 2)
    windows(m, (-21.7, 102), (-21.7, 143), 20.4, 1.6, 2.2, 9, 3)
    windows(m, (-39, 60), (-39, 8), 20.4, 1.6, 2.2, 7, 5)
    windows(m, (-39, 143), (-39, 102), 20.4, 1.6, 2.2, 6, 4)
    east = m.wall((-39, 7.6), (-21.7, 7.6))
    for i in (3.2, 7.2, 11.2):
        east.panel(i, 19.6, 1.4, 3.4, DARK, .06)
    if m.detail:
        mass(m, -30.5, 35, -24, 45.8, 25.5, z0=24.3)
        for x, y in ((-31, 118), (-26, 126), (-33, 132), (-29, 20), (-35, 24), (-35, 52)):
            m.box(x, y, 24.3, 1.3, 1.3, 1, "9d9b94", bottom=False)
    # Low north range, north stair tower and the glass entrance pavilion.
    mass(m, -8.4, 42.6, 9.2, 62.5, 9.7, cap=CROWN)
    mass(m, -8.4, 62.5, 5.8, 71.2, 9.6)
    mass(m, -8.4, 91.2, 5.8, 157, 9.6)
    mass(m, -4.4, 46, 4.4, 58, 12.4, z0=9.7)
    mass(m, 5.8, 113.5, 18.7, 144.2, 4.2)
    mass(m, -20, 71.2, 2.6, 91.2, 20.2)
    mass(m, 2.6, 71.4, 17.8, 91, 16.1, glass("8ea5ad"), PALE)
    if m.detail:
        mass(m, -6.5, 136.5, -4, 149.5, 12.2, z0=9.6)
        for x0, y0, x1, y1, out in ((17.8, 71.4, 17.8, 91, 1), (2.6, 71.4, 17.8, 71.4, 1), (17.8, 91, 2.6, 91, 1)):
            w = m.wall((x0, y0), (x1, y1))
            for i in range(1, 6):
                w.panel(w.length*i/6, 0, .14, 16.1, PALE, .05)
            for z in (4, 8, 12):
                w.panel(w.length/2, z, w.length, .14, PALE, .06)
        for i in range(5):
            m.box(5.8+i*1.7, 81, 16.1, .5, 12.5, .5, PALE, bottom=False)
    # West auditorium wing and its rooftop plant.
    mass(m, -42.5, 154, -13, 164.6, 15.8)
    mass(m, -52.6, 154, -42.5, 164.6, 12.4)
    mass(m, -53.6, 164.6, -15.8, 195.2, 9.5)
    mass(m, -15.8, 157, -7.4, 177.6, 9.5)
    mass(m, -45, 171, -38, 181.4, 12.6, z0=9.5)
    if m.detail:
        for x in (-34, -28, -25.5):
            m.box(x, 180, 9.5, 1.6, 12, 2.5, "a5a39b", bottom=False)


def build(m):
    north = lambda s, t, z: (s, t, z)
    south = lambda s, t, z: (-s, -t, z)
    west = lambda s, t, z: (-t, s, z)
    hip(m, north, 10.5, 45.3, 36.3, 15.5)
    hip(m, south, 10.5, 45.8, 36.8, 15.8)
    hip(m, west, 10.5, 43, 34.6, 10.6, 6.7, "96857a")
    gallery(m, (PO, -WALL), (44.4, -WALL), .8, 28.6, 6, 1)
    gallery(m, (44.4, -WALL), (44.4, WALL), .6, 15.9, 3, 2)
    gallery(m, (44.4, WALL), (PO, WALL), .4, 28.2, 6, 3)
    gallery(m, (-44.9, -WALL), (-PO, -WALL), .5, 28.7, 6, 4)
    gallery(m, (-44.9, WALL), (-44.9, -WALL), .6, 15.9, 3, 5)
    gallery(m, (WALL, PO), (WALL, 42.6), .6, 26.6, 5, 6)
    for x, y in ((1, -1), (-1, -1), (1, 1)):
        pavilion(m, x, y)
    rotunda(m)
    entrance(m)
    steps(m)
    additions(m)
