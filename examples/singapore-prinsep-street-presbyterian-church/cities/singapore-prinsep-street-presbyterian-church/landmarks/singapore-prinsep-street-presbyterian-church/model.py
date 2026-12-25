"""Prinsep Street Presbyterian Church, 77 Prinsep Street, Singapore.

Local -Y is the street front. The sanctuary fits one 13.4 by 20.3 m outline.
The gate wings, heights and openings are estimates made by eye.
"""
from math import cos, pi, sin

from art import (Model, ashlar, brass, brick, clay, glass, leaf, metal, pavers,
                 warm)

W, FRONT, BACK = 4.95, -10.15, 10.15     # nave half width, facade, rear
AISLE = 6.69                             # half of the 13.4 m envelope
WING, WEST, EAST = -9.45, -19.0, 16.3    # wing wall line and outer ends
REAR_GABLE = 7.1

PLACE = dict(name="Prinsep Street Presbyterian Church", at=[103.85110628, 1.30175801],
             group="attraction", angle=50.06, view=[-1, -2, 6.5, 20.35, 57, -78],
             detail=54,
             replace=[[(WEST, WING), (-W, WING), (-W, FRONT), (W, FRONT), (W, WING), (EAST, WING),
                       (EAST, -5), (AISLE, -5), (AISLE, BACK), (-AISLE, BACK), (-AISLE, -5), (WEST, -5)]],
             lot=dict(ground=[(-20, -10.95), (17.3, -10.95), (17.3, -4), (7.65, -4), (7.65, 11.15),
                              (-7.65, 11.15), (-7.65, -4), (-20, -4)], surface="plaza"))

RED = brick("a87c70")
DEEP = brick("865a50")
STONE = ashlar("77736d")
COPE = ashlar("5f5c58")
CREAM = "e6dcc0"
WHITE = "e9e7df"
DOOR = "ddd3b8"
TILE = clay("86604f")
CANOPY = clay("a26d58")
COURSE = "6a4a3d"
FASCIA = metal("7d302c")
PANE = glass("30443f")
LIT = warm("a88e60")
FRAME = metal("d9d4b8")
DARK = metal("292826")
PAVE = pavers("aaa59b")


def upright(m, ring, y, tint, holes=(), back=False):
    """Triangulate an x/z outline and stand it up at y, facing the street."""
    flat = Model()
    flat.cap(ring, 0, tint, holes)
    for a, b, c, _ in flat.faces:
        a, b, c = ((p[0], y, p[1]) for p in (a, b, c))
        m.tri(*((a, c, b) if back else (a, b, c)), tint)


def slab(m, ring, y0, y1, tint, edge=None, holes=()):
    upright(m, ring, y0, tint, holes)
    upright(m, ring, y1, tint, holes, True)
    for path, turn in [(ring, False)] + [(h, True) for h in holes]:
        for a, b in zip(path, path[1:]+path[:1]):
            if turn:
                a, b = b, a
            m.quad((a[0], y0, a[1]), (a[0], y1, a[1]), (b[0], y1, b[1]), (b[0], y0, b[1]), edge or tint)


def arch_ring(x, z, w, h, n):
    r = w/2
    return [(x-r, z), (x+r, z)] + [(x+r*cos(pi*i/n), z+h-r+r*sin(pi*i/n)) for i in range(n+1)]


def surround(face, s, z, r, width, tint, out, n=10):
    """A flat radial brick band over an arched window."""
    def at(i, q):
        return face.pt(s+q*cos(pi*i/n), z+q*sin(pi*i/n), out)
    for i in range(n):
        face.model.quad(at(i, r), at(i, r+width), at(i+1, r+width), at(i+1, r), tint)


def lancet(m, face, s, z, w, h, on, out=.05):
    face.arch(s, z, w, h, LIT if on else PANE, out, 8 if m.detail else 5)
    if not m.detail:
        return
    r, spring = w/2, z+h-w/2
    for t in (-r+.03, -r/3, r/3, r-.03):
        face.panel(s+t, z, .06, h-r, FRAME, out+.03)
    for k in (0, .27, .47, .67, 1):
        face.panel(s, z+(h-r)*k, w, .1 if k in (.27, .47) else .055, FRAME, out+.035)
    surround(face, s, spring, r-.06, .07, FRAME, out+.03, 8)
    surround(face, s, spring, r*.42, .05, FRAME, out+.03, 6)
    for a in (pi/4, pi/2, 3*pi/4):
        m.wire(face.pt(s+r*.42*cos(a), spring+r*.42*sin(a), out+.04),
               face.pt(s+r*cos(a), spring+r*sin(a), out+.04), .022, FRAME)


def gable():
    """Half of the swept parapet, from the eaves shoulder toward the tower."""
    return [(W, 11.75), (4.35, 11.75), (2.15, 12.85), (1.6, 13.2), (1.25, 13.65), (1.12, 14.12)]


def facade(m):
    half = gable()
    top = half + [(-x, z) for x, z in reversed(half)]
    slab(m, [(-W, 0), (W, 0)]+top, FRONT, FRONT+.5, RED)
    # Dark coping follows the curve.
    for a, b in list(zip(half, half[1:])):
        for s in (1, -1):
            p, q = sorted([(a[0]*s, a[1]), (b[0]*s, b[1])])
            slab(m, [p, q, (q[0], q[1]+.17), (p[0], p[1]+.17)], FRONT-.09, FRONT+.59, COPE)
    m.box(0, FRONT+.18, 0, 2.1, .76, 14.0, RED, bottom=False)
    front = m.wall((-W, FRONT), (W, FRONT))
    mid = front.length/2
    for s in (-2.3, 2.3):
        if m.detail:
            surround(front, mid+s, 8.55, .55, .22, DEEP, .035)
            surround(front, mid+s, 8.55, .77, .33, brick("b58777"), .025)
            for t in (-.66, .66):
                front.panel(mid+s+t, 5.4, .22, 3.15, DEEP, .035)
            front.panel(mid+s, 3.72, 1.05, 1.4, STONE, .025)
            front.panel(mid+s, 3.9, .72, 1.04, DEEP, .04)
            front.panel(mid+s, 4.17, .4, .5, STONE, .055)
        lancet(m, front, mid+s, 5.4, 1.04, 3.67, s < 0, .06)
    # Stepped corbel table along each rake.
    for s in (1, -1):
        path = [(1.05, 11.42), (4.1, 10.02), (W+.08, 10.02)]
        for a, b in zip(path, path[1:]):
            p, q = sorted([(a[0]*s, a[1]), (b[0]*s, b[1])])
            slab(m, [p, q, (q[0], q[1]+.2), (p[0], p[1]+.2)], FRONT-.17, FRONT+.02, DEEP)
        if m.detail:
            for i in range(8):
                x = 1.35+i*.47
                z = 11.42-(min(x, 4.1)-1.05)*1.4/3.05
                m.box(x*s, FRONT-.075, z-.24, .2, .17, .27, STONE)
    shaft = m.wall((-1.05, FRONT-.2), (1.05, FRONT-.2))
    # White cross in its niche, below the little tiled canopy.
    shaft.arch(1.05, 3.85, .82, 2.75, STONE, .025, 6)
    shaft.box(1.05, 4.95, .17, .1, 1.4, WHITE, .1)
    shaft.box(1.05, 5.82, .74, .1, .17, WHITE, .11)
    if m.detail:
        shaft.box(1.05, 3.85, .82, .14, .62, COPE, .06)
        shaft.panel(1.05, .95, .8, .78, ashlar("c9c3b7"), .03)
        for t in (-.36, 0, .36):
            for i in range(6):
                shaft.box(1.05+t, 12.25+i*.12, .23, .07, .055, DEEP, .03)
        for x in (-2.45, 0, 2.45):
            f = shaft if x == 0 else front
            f.panel((1.05 if x == 0 else mid+x), 1.95, .32, .92, STONE, .025)
            f.panel((1.05 if x == 0 else mid+x), 2.0, .17, .82, DARK, .04)
    y = FRONT-.2
    m.box(0, y-.36, 6.98, 2.5, .74, .17, COPE)
    m.sides([(-1.42, y-.86), (1.42, y-.86), (1.42, y), (-1.42, y)], 7.15,
            [(-.75, y-.08), (.75, y-.08), (.75, y), (-.75, y)], 7.68, CANOPY)
    if m.detail:
        for x in (-.98, .98):
            m.box(x, y-.27, 6.55, .24, .54, .43, COPE)
    m.light(0, y-.5, 6.0, 2.2, "ffe0b0")


def belfry(m):
    y0, y1 = FRONT-.17, FRONT+1.55
    m.box(0, (y0+y1)/2, 13.0, 2.16, y1-y0+.05, 1.12, RED, bottom=False)
    m.box(0, (y0+y1)/2, 14.02, 2.26, y1-y0+.14, .17, COPE)
    hole = arch_ring(0, 14.52, .62, 1.12, 8 if m.detail else 4)
    slab(m, [(-.93, 14.19), (.93, 14.19), (.93, 16.05), (-.93, 16.05)], y0+.04, y1-.04, RED, holes=[hole])
    if m.detail:
        surround(m.wall((-.93, y0+.04), (.93, y0+.04)), .93, 15.33, .31, .19, DEEP, .025, 8)
        m.lathe(0, (y0+y1)/2, [(.24, 14.78), (.17, 14.9), (.13, 15.12), (0, 15.2)], brass("51483b"), 8)
        m.wire((0, (y0+y1)/2, 15.15), (0, (y0+y1)/2, 15.62), .03, DARK)
    yc = (y0+y1)/2
    m.box(0, yc, 15.93, 2.1, 1.95, .15, DEEP)
    m.box(0, yc, 16.08, 2.5, 2.35, .16, CREAM)
    eave = [(-1.36, yc-1.28), (1.36, yc-1.28), (1.36, yc+1.28), (-1.36, yc+1.28)]
    m.cap(eave[::-1], 16.24, CREAM)
    m.prism(eave, 16.24, 16.32, FASCIA, cap=False)
    m.sides(eave, 16.32, [(-.03, yc-.03), (.03, yc-.03), (.03, yc+.03), (-.03, yc+.03)], 16.97, TILE)
    m.box(0, yc, 16.92, .13, .13, .16, TILE)


def roof(m, y0, y1, w, eave, ridge, over):
    """Gabled tile roof with a visible soffit and a maroon eaves board."""
    k = (ridge-eave)/w
    x, z = w+over, eave-over*k
    m.quad((x, y0, z), (x, y1, z), (0, y1, ridge), (0, y0, ridge), TILE)
    m.quad((-x, y1, z), (-x, y0, z), (0, y0, ridge), (0, y1, ridge), TILE)
    for s in (1, -1):
        m.box(s*(x-.04), (y0+y1)/2, z-.2, .1, y1-y0, .21, FASCIA)
        a, b = sorted((s*w, s*x))
        m.quad((a, y0, z-.12), (a, y1, z-.12), (b, y1, z-.12), (b, y0, z-.12), CREAM)
    if m.detail:
        m.beam((0, y0, ridge+.03), (0, y1, ridge+.03), .12, TILE, 6)
        # Shallow tile courses keep the broad slopes from reading as flat sheets.
        for i in range(1, 9):
            t = i/9
            for s in (1, -1):
                m.wire((s*x*t, y0, ridge+(z-ridge)*t+.025), (s*x*t, y1, ridge+(z-ridge)*t+.025), .018, COURSE)


def nave(m):
    y0, y1 = FRONT+.5, REAR_GABLE
    m.prism([(-W+.12, y0), (W-.12, y0), (W-.12, y1), (-W+.12, y1)], 0, 9.72, CREAM, cap=False)
    roof(m, y0, y1, W-.12, 9.75, 12.55, .72)
    # White rear parapet, then the lower chancel.
    slab(m, [(-5.65, 9.3), (-4.6, 9.3), (4.6, 9.3), (5.65, 9.3), (5.65, 9.95), (0, 13.0), (-5.65, 9.95)],
         y1, y1+.32, CREAM)
    for s in (1, -1):
        a, b = sorted([(0, 13.0), (s*5.65, 9.95)])
        slab(m, [a, b, (b[0], b[1]+.16), (a[0], a[1]+.16)], y1-.08, y1+.42, WHITE)
    upright(m, [(-W+.12, 0), (W-.12, 0), (W-.12, 9.4), (-W+.12, 9.4)], y1+.02, CREAM, back=True)
    c = 4.6
    m.prism([(-c, y1), (c, y1), (c, BACK-.1), (-c, BACK-.1)], 0, 7.4, CREAM, cap=False)
    upright(m, [(-c, 7.4), (c, 7.4), (0, 9.5)], BACK-.1, CREAM, back=True)
    roof(m, y1+.32, BACK, c, 7.42, 9.55, .3)
    bay = (y1-y0)/5
    for side in (1, -1):
        x = side*(W-.12)
        wall = m.wall((x, y0), (x, y1)) if side > 0 else m.wall((x, y1), (x, y0))
        for i in range(5):
            s = (i+.5)*bay
            along = i if side > 0 else 4-i      # bays counted from the street
            if m.detail:
                surround(wall, s, 8.4, .52, .27, RED, .04, 8)
            else:
                surround(wall, s, 8.4, .52, .27, RED, .04, 4)
            lancet(m, wall, s, 5.25, 1.02, 3.66, (along, side) in {(1, -1), (3, -1), (2, 1)})
        for i in range(6):
            wall.box(min(max(i*bay, .2), wall.length-.2), 4.5, .36, .22, 5.15, CREAM, .06, top=False)
        if m.detail:
            wall.panel(wall.length/2, 4.95, wall.length, .1, WHITE, .06)
            px, py = wall.xy(.55 if side > 0 else wall.length-.55, .2)
            m.beam((px, py, 4.6), (px, py, 9.45), .06, CREAM, 6)
        aisle(m, side)


def aisle(m, side):
    """Lean-to along the court, with glazing set between square piers."""
    y0, y1 = -5.0, BACK-.1
    x0, x1 = side*4.6, side*(AISLE-.3)
    a, b = sorted((x0, x1))
    wall = m.wall((x1, y0), (x1, y1)) if side > 0 else m.wall((x1, y1), (x1, y0))
    wall.panel(wall.length/2, 0, wall.length, .85, RED, 0)
    wall.panel(wall.length/2, .85, wall.length, 2.45, PANE, 0)
    n = 5
    for i in range(n+1):
        wall.box(min(max(i*wall.length/n, .22), wall.length-.22), 0, .44, .3, 3.3, WHITE, .02, top=False)
    if m.detail:
        wall.panel(wall.length/2, .85, wall.length, .1, STONE, .03)
    m.quad((b, y1, 0), (a, y1, 0), (a, y1, 4.55 if side > 0 else 3.2), (b, y1, 3.2 if side > 0 else 4.55), CREAM)
    e = side*AISLE
    p = [(e, WING+.6, 3.12), (e, BACK, 3.12), (x0, BACK, 4.72), (x0, WING+.6, 4.72)]
    m.quad(*(p if side > 0 else p[::-1]), CANOPY)
    m.box(e-side*.04, (y0+BACK)/2, 2.97, .09, BACK-y0, .16, FASCIA)
    if m.detail:
        for i in range(1, 5):
            t = i/5
            m.wire((e+(x0-e)*t, WING+.6, 3.14+1.6*t), (e+(x0-e)*t, BACK, 3.14+1.6*t), .018, COURSE)


def gate_wing(m, inner, outer, gate, lit_room):
    """Brick street wall with one open vehicle passage and two pairs of doors."""
    a, b = sorted((inner, outer))
    y0, y1, top = WING, -5.0, 5.0
    hole = [(gate-1.45, .001), (gate+1.45, .001), (gate+1.45, 3.05), (gate-1.45, 3.05)]
    ring = [(a, 0), (hole[0][0], 0), (hole[0][0], 3.05), (hole[1][0], 3.05), (hole[1][0], 0),
            (b, 0), (b, top), (a, top)]
    slab(m, ring, y0, y0+.42, RED)
    m.box((a+b)/2, y0+.2, top, b-a, .58, .14, WHITE)
    wall = m.wall((a, y0), (b, y0))
    g = gate-a
    # Blank recessed sign field above the concrete doorway.
    wall.box(g, 3.92, 7.2, .1, .1, DEEP, .03)
    wall.panel(g, 4.07, 6.7, .62, DEEP, .03)
    wall.box(g, 3.05, 7.3, .3, .48, STONE, .07)
    for t in (-3.45, -1.67, 1.67, 3.45):
        wall.box(g+t, 0, .42, .3, 3.05, STONE, .07, top=False)
    for t in (-2.56, 2.56):
        wall.panel(g+t, .08, 1.36, 2.12, DOOR, .05)
        wall.panel(g+t, 2.2, 1.36, .2, STONE, .06)
        wall.panel(g+t, 2.4, 1.36, .62, WHITE, .05)
        if m.detail:
            wall.panel(g+t, .08, .035, 2.12, DARK, .07)
            for u in (-.34, .34):
                wall.panel(g+t+u, 1.22, .42, .8, WHITE, .07)
                wall.panel(g+t+u, .25, .42, .75, WHITE, .07)
            for i in range(4):
                u = -.51+i*.34
                for p, q in ((-.15, .15), (.15, -.15)):
                    m.wire(wall.pt(g+t+u+p, 2.45, .08), wall.pt(g+t+u+q, 2.97, .08), .025, STONE)
    if m.detail:
        for i in range(5):
            wall.box(g, 4.05+i*.15, 6.7, .035, .025, RED, .04)
        for t in (-3.75, 3.75):
            if .2 < g+t < b-a-.2:
                wall.box(g+t, 0, .26, .1, 4.95, DEEP, .02, top=False)
    # Tiled lean-to behind the wall, open to the court on piers.
    m.quad((b, y1+.35, 3.12), (a, y1+.35, 3.12), (a, y0+.42, 4.72), (b, y0+.42, 4.72), CANOPY)
    m.quad((a, y0+.42, 3.1), (a, y1, 3.1), (b, y1, 3.1), (b, y0+.42, 3.1), CREAM)
    m.box((a+b)/2, y1+.3, 2.94, b-a, .1, .18, FASCIA)
    ox = outer+(.1 if outer < 0 else -.1)
    m.box(ox, (y0+.42+y1+.4)/2, 0, .24, y1-y0-.02, 3.1, WHITE, top=False, bottom=False)
    # The outer return keeps the wall height, as seen from the street.
    m.box(ox, (y0+.42+y1+.4)/2, 3.1, .24, y1-y0-.02, 1.92, WHITE, bottom=False)
    for t in (-1.75, 1.75):
        m.box(gate+t, y1-.2, 0, .4, .4, 3.1, WHITE, top=False, bottom=False)
        m.box(gate+t, (y0+.42+y1)/2, 0, .16, y1-y0-.42, 3.1, CREAM, top=False, bottom=False)
    back = m.wall((b, y1), (a, y1))
    for lo, hi in ((a, gate-1.75), (gate+1.75, b)):
        back.panel(b-(lo+hi)/2, 0, hi-lo, 3.1, CREAM, 0)
        back.panel(b-(lo+hi)/2, 1.0, 1.1, 1.3, LIT if lit_room and lo == a else PANE, .04)
    m.light(gate, -8.0, 1.5, 2.3, "ffd49a")


def build(m):
    m.cap([(-19.8, -10.85), (17.1, -10.85), (17.1, -4.2), (7.45, -4.2), (7.45, 10.95),
           (-7.45, 10.95), (-7.45, -4.2), (-19.8, -4.2)], .04, PAVE)
    facade(m)
    belfry(m)
    nave(m)
    gate_wing(m, -W, WEST, -11.55, True)
    gate_wing(m, W, EAST, 10.85, False)
    if m.detail:
        for i in range(13):
            m.ellipsoid(-6+i, FRONT-.42, .33, .5, .23, .3, leaf("8b9a4c" if i % 3 else "71853f"), 6, 3)
