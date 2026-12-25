"""Main Building · University of Kentucky, Lexington. Local -Y is the front."""
from math import cos, pi, sin, sqrt
from art import ashlar, brick, glass, metal, standing_seam, warm

PLACE = dict(name="Main Building", at=[-84.50488342, 38.03888267], angle=221.8,
             group="attraction", order=20, view=[0, -1, 10, 19.55, 57, 111],
             detail=52, anchor=[0, -8.2, 29.5], replace=[])

RED = brick("985c48")
PILASTER = "8e5442"
STONE = "e6ddc8"
BASE = ashlar("c6c0b0")
ROOF = standing_seam("8b9092")
COPPER = metal("6e6a65")
EDGE = metal("5b5d5e")
LOUVER = "3d4244"
STEEL = metal("7d8589")
SASH = "ece8dc"
DARK = glass("596e7a")
ROOM = warm("8d8a78")

# Metres above the local ground. Eaves, ridges and decks follow the lidar.
FLOOR, STRING, MID_EAVE, WING_EAVE = 2.7, 7.5, 16.65, 17.5
TOWER_EAVE, TOWER_TOP = 22.5, 28.0


def pane(key, floor, bay):
    """Same few occupied rooms at both levels of detail."""
    return ROOM if (key*7+floor*5+bay*11+key*bay*3) % 9 < 2 else DARK


def ring(w, s, z, r, t, out, n=8):
    """Projecting round hood: a face and its outer edge."""
    def p(i, rad, d):
        return w.pt(s+rad*cos(pi*i/n), z+rad*sin(pi*i/n), d)
    for i in range(n):
        w.model.quad(p(i, r, out), p(i, r+t, out), p(i+1, r+t, out), p(i+1, r, out), STONE)
        w.model.quad(p(i, r+t, out), p(i, r+t, 0), p(i+1, r+t, 0), p(i+1, r+t, out), STONE)


def arched(w, s, z, width, h, paint, hood=True, bars=3):
    m = w.model
    if not m.detail:
        if hood:
            w.arch(s, z, width+.6, h+.3, STONE, .05, 4)
        w.arch(s, z, width, h, paint, .1, 4)
        return
    w.arch(s, z, width+.2, h+.1, SASH, .05, 8)
    w.arch(s, z+.1, width, h-.1, paint, .09, 8)
    spring = z+h-width/2
    if hood:
        ring(w, s, spring, width/2+.12, .26, .2)
    w.box(s, z-.16, width+.5, .3, .18, STONE, .08)
    w.panel(s, z+.1, .07, h-.15, SASH, .12)
    for i in range(bars):
        w.panel(s, z+(spring-z)*(i+1)/bars-.04, width, .08, SASH, .125)


def sash(w, s, z, width, h, paint, hood=True, out=0):
    if not w.model.detail:
        w.panel(s, z, width, h, paint, out+.08)
        if hood:
            w.panel(s, z+h, width+.4, .3, STONE, .1)
        return
    w.panel(s, z, width+.18, h+.09, SASH, out+.05)
    w.panel(s, z+.09, width, h-.09, paint, out+.09)
    w.panel(s, z+.05, .07, h-.05, SASH, out+.12)
    w.panel(s, z+h/2-.05, width, .1, SASH, out+.125)
    w.box(s, z-.16, width+.45, .3, .18, STONE, out+.08)
    if hood:
        w.box(s, z+h+.08, width+.42, .3, .26, STONE, .08)
        w.box(s, z+h+.34, width+.66, .44, .12, STONE, .1)


def pilaster(w, s, top, width=.72):
    """Shallow brick pier, stone foot and blocked-out foliate capital."""
    if not w.model.detail:
        w.panel(s, STRING+.5, width, top-STRING-1.4, PILASTER, .12)
        w.panel(s, top-.95, width+.15, .95, STONE, .16)
        return
    w.box(s, STRING+.45, width, .5, top-STRING-1.3, PILASTER, 0, top=False)
    w.box(s, STRING+.45, width+.16, .62, .36, STONE)
    w.box(s, top-.95, width+.06, .6, .72, STONE, top=False)
    w.box(s, top-.23, width+.32, .82, .23, STONE)
    for i in (-1, 0, 1):
        w.box(s+i*.25, top-.72+.12*(i == 0), .16, .16, .36, "f4eddc", .33)


def band(m, x, y, w, d, z, h, paint, grow):
    m.box(x, y, z, w+2*grow, d+2*grow, h, paint)


def mass(m, x, y, w, d, top):
    """One brick volume with its limestone basement and horizontal courses."""
    band(m, x, y, w, d, -1.2, 1.2+FLOOR, BASE, .12)
    m.box(x, y, FLOOR, w, d, top-FLOOR, RED, top=False, bottom=False)
    band(m, x, y, w, d, STRING, .45, STONE, .17)
    band(m, x, y, w, d, top-1.1, .55, STONE, .2)
    if m.detail:
        band(m, x, y, w, d, FLOOR-.14, .2, STONE, .19)
        band(m, x, y, w, d, top-.62, .16, STONE, .4)


def bays(w, centres, key, top, tall=False, doors=()):
    """A column of windows at each bay centre."""
    for i, s in enumerate(centres):
        arched(w, s, 3.75, 1.4, 3.05, pane(key, 1, i), tall)
        if tall:
            arched(w, s, 8.5, 1.6, 5.7, pane(key, 2, i), bars=4)
        else:
            sash(w, s, 8.55, 1.3, 2.55, pane(key, 2, i))
            sash(w, s, 12.2, 1.3, 2.45, pane(key, 3, i))
        if i not in doors:
            sash(w, s, .65, 1.35, 1.45, pane(key, 0, i), False, .13)


def glazed(m, a, b, c, k, paint, rows=3, cols=2):
    """Glass inset on a triangular face. A to B is its base, C its apex."""
    u = [q-p for p, q in zip(a, b)]
    v = [q-p for p, q in zip(a, c)]
    n = (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])
    size = sqrt(sum(q*q for q in n))
    n = [q/size for q in n]
    g = [sum(p)/3 for p in zip(a, b, c)]

    def at(s, t, off):
        """S runs along the base, T rises to the apex."""
        p = [(a[i]+u[i]*s)*(1-t)+c[i]*t for i in range(3)]
        return tuple(g[i]+(p[i]-g[i])*k+n[i]*off for i in range(3))
    m.tri(at(0, 0, .06), at(1, 0, .06), at(0, 1, .06), paint)
    if not m.detail:
        return
    for s, t, s2, t2 in ((0, 0, 1, 0), (1, 0, 1, 1), (0, 1, 0, 0)):
        m.beam(at(s, t, .08), at(s2, t2, .08), .085, SASH, 4)
    for i in range(1, rows+1):
        t = i/(rows+1)
        m.beam(at(0, t, .08), at(1, t, .08), .045, SASH, 4)
    for i in range(cols):
        s = (i+1)/(cols+1)
        # Upright bars stop where they meet the sloping edge.
        t = 1-abs(2*s-1)
        m.beam(at(s, 0, .08), at(.5+(s-.5)/(1-t) if t < 1 else .5, t, .08), .045, SASH, 4)


def extrude(m, x0, x1, profile, paints, floor):
    """Roof section running along X, closed down to FLOOR at both ends."""
    for (a, b), (c, d), paint in zip(profile, profile[1:], paints):
        m.quad((x0, a, b), (x1, a, b), (x1, c, d), (x0, c, d), paint)
        if c > a:
            m.quad((x1, a, floor), (x1, c, floor), (x1, c, d), (x1, a, b), COPPER)
            m.quad((x0, c, floor), (x0, a, floor), (x0, a, b), (x0, c, d), COPPER)


def wing(m, sx):
    x, side = 15.5*sx, 20.5*sx
    mass(m, x, 0, 10, 20.1, WING_EAVE)
    mass(m, 20.6*sx, 0, 1.3, 4.6, WING_EAVE)
    # Shadow gap under the metal eave, then the gable and rear hip.
    m.box(x, 0, WING_EAVE-.48, 10.1, 20.2, .3, LOUVER, top=False)
    m.box(x, 0, WING_EAVE-.2, 10.8, 20.9, .2, EDGE)
    e, ridge = WING_EAVE, 20.35
    f, r = -10.45, 10.45
    m.quad((x+5.4, f, e), (x+5.4, r, e), (x, 6.2, ridge), (x, f, ridge), ROOF)
    m.quad((x-5.4, r, e), (x-5.4, f, e), (x, f, ridge), (x, 6.2, ridge), ROOF)
    m.tri((x+5.4, r, e), (x-5.4, r, e), (x, 6.2, ridge), ROOF)
    m.tri((x-5.4, f, e), (x+5.4, f, e), (x, f, ridge), EDGE)
    m.tri((x-4.35, f-.05, e+.25), (x+4.35, f-.05, e+.25), (x, f-.05, ridge-.36), LOUVER)
    rake = .13
    for q in (-1, 1):
        m.beam((x+5.45*q, f-.05, e), (x, f-.05, ridge), rake, STEEL, 4)
    if m.detail:
        m.beam((x-5.4, f-.05, e+.06), (x+5.4, f-.05, e+.06), .12, STEEL, 4)
        for q in (-2.6, -1.3, 0, 1.3, 2.6):
            m.beam((x+q, f-.08, e+.2), (x+q, f-.08, ridge-.3-abs(q)*.52), .05, STEEL, 4)
        m.beam((x, f, ridge), (x, 6.2, ridge), .08, STEEL, 4)
        for q in (-5.4, 5.4):
            m.beam((x+q, r, e), (x, 6.2, ridge), .08, STEEL, 4)
    # Small cross gable over the projecting bay on the end wall.
    out, high = 21.7*sx, 19.4
    m.box(21.1*sx, 0, e-.2, 1.2, 4.9, .2, EDGE)
    lo, hi = (out, -2.45, e), (out, 2.45, e)
    top, back = (out, 0, high), (17.3*sx, 0, high)
    for p, q in ((lo, (20.85*sx, -2.45, e)), ((20.85*sx, 2.45, e), hi)):
        a, b = (q, p) if sx < 0 else (p, q)
        (m.quad)(*((a, b, back, top) if (p is lo) == (sx > 0) else (a, b, top, back)), ROOF)
    a, b = (lo, hi) if sx > 0 else (hi, lo)
    m.tri(a, b, top, EDGE)
    m.tri(*[(out+.05*sx, p[1]*.76, e+.2+(p[2]-e)*.74) for p in (a, b, top)], LOUVER)

    ends = (.42, 3.45, 6.55, 9.58)
    middle = (1.94, 5, 8.06)
    front = m.wall((x-5, -10.05), (x+5, -10.05))
    rear = m.wall((x+5, 10.05), (x-5, 10.05))
    for k, w in enumerate((front, rear)):
        bays(w, middle, 1+k+(sx > 0)*2, WING_EAVE)
        for s in ends:
            pilaster(w, s, WING_EAVE-1.1)
    # End elevation: two bays on either side of the shallow centre bay.
    for k, y in enumerate((-10.05, 2.3)):
        a, b = (side, y), (side, y+7.75)
        w = m.wall(a, b) if sx > 0 else m.wall(b, a)
        bays(w, (2.15, 5.6), 5+k+(sx > 0)*2, WING_EAVE)
        for s in (.42, 3.88, 7.33):
            pilaster(w, s, WING_EAVE-1.1)
    a, b = (21.25*sx, -2.3), (21.25*sx, 2.3)
    w = m.wall(a, b) if sx > 0 else m.wall(b, a)
    bays(w, (2.3,), 9+(sx > 0), WING_EAVE)
    for s in (.42, 4.18):
        pilaster(w, s, WING_EAVE-1.1)


def centre(m):
    mass(m, 0, 0, 21, 16.6, MID_EAVE)
    m.box(0, 0, MID_EAVE-.46, 21, 16.8, .28, LOUVER, top=False)
    m.box(0, 0, MID_EAVE-.18, 21, 17.4, .18, EDGE, top=False)
    # The measured roof section: low front slope, louvred step, ridge, rear slope.
    main = [(-8.7, 16.65), (-5.9, 17.85), (-5.9, 20.05), (-2.9, 20.2), (-.2, 21.5),
            (1.3, 20.75), (2.6, 19.35), (8.7, 17.0)]
    extrude(m, -10.4, 10.4, main, (ROOF, COPPER, ROOF, ROOF, ROOF, metal("b2babb"), ROOF), 16.6)
    m.quad((10.4, 8.7, 16.6), (-10.4, 8.7, 16.6), (-10.4, 8.7, 17), (10.4, 8.7, 17), EDGE)
    cross = [(-5.5, 17.7), (0, 20.2), (2.5, 19.3), (8.7, 17.0)]
    for x0, x1 in ((-15.5, -10.4), (10.4, 15.5)):
        extrude(m, x0, x1, cross, (ROOF,)*3, 17)
    step = m.wall((-10.4, -5.9), (10.4, -5.9))
    for s in (3.75, 17.05):
        step.panel(s, 18.75, 6.3, .95, LOUVER, .05)
        if m.detail:
            for i in range(4):
                step.panel(s-3.15+i*2.1, 18.75, .1, .95, STEEL, .08)
            step.box(s, 19.8, 6.9, .3, .18, EDGE, .05)
    for x in (-5.3, -7.3):
        m.box(x, -4.6, 20.05, 1.1, 1.1, .4, STEEL, top=glass("9db4bc"))
    # Two arched bays either side of the entrance.
    for k, (a, b) in enumerate(((-10.5, -3.1), (3.1, 10.5))):
        w = m.wall((a, -8.3), (b, -8.3))
        bays(w, (2.05, 5.4) if k == 0 else (2.0, 5.35), 11+k, MID_EAVE, True)
        for s in (.4, 3.7, 7.0):
            pilaster(w, s, MID_EAVE-1.1, .62)
    # Six bays behind the open decks.
    w = m.wall((10.5, 8.3), (-10.5, 8.3))
    bays(w, [10.5+3.4*(i-2.5) for i in range(6)], 14, MID_EAVE, True, (2, 3))
    for i in range(7):
        pilaster(w, 10.5+3.4*(i-3), MID_EAVE-1.1, .62)
    w.panel(10.5, -.45, 5.6, 2.55, SASH, .14)
    for i in range(4):
        w.panel(10.5+(i-1.5)*1.36, -.35, 1.2, 2.35, ROOM if i in (1, 2) else DARK, .18)


def decks(m):
    for top in (3.05, 7.95):
        m.box(0, 10.35, top-.26, 20.6, 4.1, .26, STEEL, top="aaa79c")
        for z in ((top+1.02, top+.55) if m.detail else (top+1.02,)):
            m.rail([(-10.25, 8.4, z), (-10.25, 12.35, z), (10.25, 12.35, z), (10.25, 8.4, z)],
                   .045, STEEL, 4)
        if m.detail:
            for i in range(25):
                m.wire((-10.2+i*.85, 12.35, top), (-10.2+i*.85, 12.35, top+1), .025, STEEL)
            for i in range(7):
                m.box(-10.2+3.4*i, 10.3, top-.5, .16, 4, .25, STEEL, top=False)
    for i in range(7):
        m.box(-10.2+3.4*i, 12.6, -.9, .22, .22, 13.3, STEEL)


def tower(m):
    mass(m, 0, -9.2, 6.2, 3.8, MID_EAVE)
    w = m.wall((-3.1, -11.1), (3.1, -11.1))
    for s in (.38, 1.2, 5.0, 5.82):
        pilaster(w, s, MID_EAVE-1.1, .56)
    arched(w, 3.1, 9.1, 1.7, 5.3, ROOM, bars=4)
    # Small stone balustrade below the central window.
    w.box(3.1, 8.05, 2.5, .8, .18, STONE, .3)
    w.box(3.1, 8.8, 2.5, .3, .16, STONE, .5)
    if m.detail:
        for i in range(7):
            w.box(3.1+(i-3)*.36, 8.2, .16, .2, .62, "8a7a6b", .5)
    # Limestone portal with a wide arched entrance and brick inlays.
    w.box(3.1, 1.2, 6.5, .9, 6.35, STONE, .2, top=False)
    w.box(3.1, 7.5, 6.9, 1.2, .45, STONE, .2)
    p = m.wall((-3.1, -11.75), (3.1, -11.75))
    for s in (.95, 5.25):
        p.panel(s, 2.9, .75, 3.9, RED, .03)
        if m.detail:
            for i in range(4):
                p.box(s, 3.35+i*.95, .95, .14, .34, STONE)
    p.arch(3.1, 2.0, 3.5, 5.05, "f4ecda", .05, 12 if m.detail else 6)
    p.arch(3.1, 2.0, 2.75, 4.6, ROOM, .1, 12 if m.detail else 6)
    p.panel(3.1, 4.75, 2.75, .2, SASH, .14)
    for s in (1.78, 3.1, 4.42):
        p.panel(s, 2.0, .14, 2.8, SASH, .14)
    if m.detail:
        ring(p, 3.1, 5.22, 1.42, .34, .24, 12)
        for s in (2.45, 3.75):
            p.panel(s, 4.95, .07, 1.35, SASH, .14)
    # Metal lantern above the masonry.
    z, e = 16.5, TOWER_EAVE
    m.box(0, -8.22, z, 6.55, 6.6, .25, EDGE)
    m.box(0, -8.22, z+.25, 6.3, 6.4, e-z-.25, COPPER, top=False)
    m.box(0, -8.22, e-.12, 6.6, 6.65, .16, EDGE)
    f, b, y = -11.5, -4.95, -8.22
    c = {(i, j): (3.25*i, f if j < 0 else b, e) for i in (-1, 1) for j in (-1, 1)}
    left, right = (-2.1, y, 27.85), (2.1, y, 27.85)
    apex, inner = (0, f, TOWER_TOP), (0, y, TOWER_TOP-.1)
    m.quad(c[-1, -1], c[1, -1], right, left, ROOF)
    m.quad(c[1, 1], c[-1, 1], left, right, ROOF)
    m.tri(c[1, -1], c[1, 1], right, ROOF)
    m.tri(c[-1, 1], c[-1, -1], left, ROOF)
    m.quad(c[1, -1], (3.25, y, e), inner, apex, ROOF)
    m.quad((-3.25, y, e), c[-1, -1], apex, inner, ROOF)
    m.tri(c[-1, -1], c[1, -1], apex, COPPER)
    glazed(m, c[-1, -1], c[1, -1], apex, .8, ROOM, 4, 3)
    glazed(m, c[1, -1], c[1, 1], right, .74, DARK)
    glazed(m, c[-1, 1], c[-1, -1], left, .74, DARK)
    glazed(m, (1.75, b-.05, e+.08), (-1.75, b-.05, e+.08), (0, -6.75, 25.45), .92, DARK, 2, 1)
    for a, q in ((c[-1, -1], apex), (c[1, -1], apex), (left, right), (apex, inner)):
        m.beam(a, q, .13, STEEL, 4)
    shaft = m.wall((-3.15, -11.42), (3.15, -11.42))
    shaft.panel(3.15, 17.55, 2.2, 3.75, SASH, .05)
    shaft.panel(3.15, 17.67, 1.96, 3.5, ROOM, .1)
    if m.detail:
        for i in (-1, 0, 1):
            shaft.panel(3.15+i*.49, 17.67, .06, 3.5, SASH, .13)
        for i in range(1, 5):
            shaft.panel(3.15, 17.64+i*.7, 1.96, .06, SASH, .135)
        # Folded seams between the wall panels.
        for w, holes in ((shaft, True), (m.wall((3.15, -11.42), (3.15, -5.02)), False),
                         (m.wall((-3.15, -5.02), (-3.15, -11.42)), False),
                         (m.wall((3.15, -5.02), (-3.15, -5.02)), False)):
            for s in (.08, 1.6, w.length-1.6, w.length-.08):
                w.box(s, z+.25, .08, .12, e-z-.35, EDGE, top=False)
            for h in (18.45, 20.4):
                for s in ((.8, w.length-.8) if holes else (w.length/2,)):
                    w.panel(s, h, 1.5 if holes else w.length, .07, EDGE, .04)


def steps(m):
    """Landing at the door and the lower landing recorded in the lidar."""
    m.box(0, -12.2, -.6, 6, 1.2, 2.6, BASE, top="d5cebd")
    n = 7 if m.detail else 3
    for i in range(n):
        t = 1.2*(i+1)/(n+1)
        m.box(0, -12.8-1.9*(i+.5)/n, -.6, 5.2, 1.9/n, 2.6-t, "cfc8b8")
    m.box(0, -15.75, -.6, 5.2, 2.1, 1.4, "cfc8b8")
    for i in range(2):
        m.box(0, -16.95-.3*i, -.6, 5.2, .3, 1.2-.2*i, "cfc8b8")
    for x in (-2.75, 2.75):
        m.box(x, -13.75, -.6, .45, 1.9, 1.95, BASE, top=STONE)
    for x in ((-2.6, -.9, .9, 2.6) if m.detail else (-2.6, 2.6)):
        path = [(x, -12.2, 3.0), (x, -12.8, 3.0), (x, -14.7, 1.8), (x, -15.1, 1.8)]
        m.rail(path, .045, STEEL, 4)
        if m.detail:
            for y, a in ((-12.8, 2.0), (-13.75, 1.4), (-14.7, .8)):
                m.beam((x, y, a), (x, y, a+1), .035, STEEL, 4)
    for x in (-3.4, 3.4):
        m.light(x, -12.3, 4.6, 5.5, "ffc98a")


def build(m):
    centre(m)
    for sx in (-1, 1):
        wing(m, sx)
    tower(m)
    decks(m)
    steps(m)
