"""Griffith Observatory, 1935, on the south slope of Mount Hollywood.

The origin is the center of the entrance rotunda and +Y faces the front lawn.
Zero is the paving beside the north walls. The hill really falls away to the
south, but the lot is flat, so the walls all stop at zero. Plan and heights
follow the 2023 federal lidar. Openings and ornament are drawn by eye.
"""
from math import cos, pi, radians, sin, sqrt, tau

from art import circle, edges, glass, leaf, metal, standing_seam, warm, washed

HALL = [(-29.3, -6.6), (-10.3, -6.6), (-10.3, -21.5), (10.3, -21.5), (10.3, -6.6), (29.3, -6.6),
        (29.3, 6.6), (10.3, 6.6), (10.3, 9.8), (4.8, 9.8), (4.8, 6.6), (-4.8, 6.6),
        (-4.8, 9.8), (-10.3, 9.8), (-10.3, 6.6), (-29.3, 6.6)]

PLACE = dict(
    name="Griffith Observatory",
    at=[-118.3003618, 34.118368],
    angle=0,
    group="attraction",
    view=[0, -10, 6, 18.9, 57, 152],
    detail=60,
    replace=[[(-35.9, -20.6), (-17.8, -20.6), (-17.8, -31), (-15, -33), (-11, -39.6), (-4, -43.8),
              (4, -43.8), (11, -39.6), (15, -33), (17.8, -31), (17.8, -20.6), (30.2, -20.6),
              (30.2, -6.6), (35.8, -3), (35.8, 3), (29.3, 6.6), (10.3, 6.6), (10.3, 9.8),
              (-10.3, 9.8), (-10.3, 6.6), (-29.3, 6.6), (-35.8, 3), (-35.8, -3), (-35.9, -6.6)]],
    lot=dict(ground=[(-37, -21.7), (-19, -21.7), (-19, -32), (-15.6, -36), (-11.6, -40.8), (-4.4, -45),
                     (4.4, -45), (11.6, -40.8), (15.6, -36), (18.2, -31.6), (18.2, -21), (30.5, -21.0),
                     (30.5, -8.6), (35, -6.4), (37.9, 0), (36, 6), (31, 8.8), (13, 8.8), (13, 18.4),
                     (-13, 18.4), (-13, 11), (-34, 11), (-39.5, 7), (-41.2, 0), (-39.5, -7.5),
                     (-37, -9.5)], surface="plaza"),
)

WHITE = "f3efe5"
TRIM = "fbf8f0"
PIER = washed("f3efe5")              # upper piers of the drum, lit at night
SHADE = "c9c8c4"
GROOVE = "cfcdc6"
DECK = "c3c1bb"
COPPER = metal("75665d")           # the great dome, re-clad in 2004
SEAM = "53483f"
BRONZE = metal("59625a")           # the two telescope domes
RIDGE = metal("454d47")
GREEN = standing_seam("86b7a0")     # verdigris over the rotunda
VERDI = metal("6d9b87")
TIN = standing_seam("7f766f")
PANE = glass("35443f")
LAMP = warm("35443f")               # the same glass by day
VOID = "3d4040"
HEDGE = leaf("5f8048")

ROOF, PARAPET = 7.2, 8.2
CX, CY = 0, -28.95                  # axis of the planetarium
WALK = 1.8                          # floor of the promenade round it
PIERS = [11.25+22.5*i for i in range(16)]
FREE = range(6, 18)                 # piers that stand clear of the hall
TOWER = 29.3


def inset(ring, d):
    """Offset a ring with square corners, toward the inside."""
    out = []
    n = len(ring)
    for i, (x, y) in enumerate(ring):
        (a, b), (e, f) = ring[i-1], ring[(i+1) % n]
        ux, uy, vx, vy = x-a, y-b, e-x, f-y
        l, k = sqrt(ux*ux+uy*uy), sqrt(vx*vx+vy*vy)
        out.append((x-d*(uy/l+vy/k), y+d*(ux/l+vx/k)))
    return out


def tray(m, ring, z, roof, top, floor=DECK, t=.45, skip=()):
    """Walls, coping and a sunk flat roof. Skipped edges have no parapet."""
    inner = inset(ring, t)
    for i, ((a, b), (c, d)) in enumerate(zip(edges(ring), edges(inner))):
        h = roof if i in skip else top
        m.quad((*a, z), (*b, z), (*b, h), (*a, h), WHITE)
        if i not in skip:
            m.quad((*a, top), (*b, top), (*d, top), (*c, top), TRIM)
            m.quad((*d, roof), (*c, roof), (*c, top), (*d, top), WHITE)
    m.cap(ring if skip else inner, roof, floor)


def band(m, x, y, r0, r1, z0, z1, tint, a=0, b=360, n=24, ends=False, foot=None, inside=True):
    """A curved wall. Heights may run from one end to the other."""
    def at(v, t):
        return v[0]+(v[1]-v[0])*t if isinstance(v, tuple) else v
    for i in range(n):
        p = [(radians(a+(b-a)*t), at(z0, t), at(z1, t)) for t in (i/n, (i+1)/n)]
        if b < a:
            p = p[::-1]
        (s, l0, h0), (e, l1, h1) = p
        def q(r, u, z):
            return (x+r*cos(u), y+r*sin(u), z)
        m.quad(q(r1, s, l0), q(r1, e, l1), q(r1, e, h1), q(r1, s, h0), tint)
        m.quad(q(r1, s, h0), q(r1, e, h1), q(r0, e, h1), q(r0, s, h0), tint)
        if inside:
            m.quad(q(r0, e, l1), q(r0, s, l0), q(r0, s, h0), q(r0, e, h1), tint)
        if foot:
            m.quad(q(r0, s, l0), q(r0, e, l1), q(r1, e, l1), q(r1, s, l0), foot)
    if ends:
        for t, flip in ((0, b < a), (1, b > a)):
            u, l, h = radians(a+(b-a)*t), at(z0, t), at(z1, t)
            f = [(x+r*cos(u), y+r*sin(u), z) for r, z in ((r0, l), (r1, l), (r1, h), (r0, h))]
            m.quad(*(f[::-1] if flip else f), tint)


def opening(m, w, s, z, width, h, lamp=False, cols=2, rows=5):
    """A tall window behind a bronze grille, in a shallow reveal."""
    if m.detail:
        w.panel(s, z-.14, width+.3, h+.28, GROOVE, .03)
    w.panel(s, z, width, h, LAMP if lamp else PANE, .06)
    if m.detail:
        for i in range(1, cols+1):
            w.panel(s-width/2+width*i/(cols+1), z, .07, h, VERDI, .1)
        for i in range(1, rows):
            w.panel(s, z+h*i/rows-.03, width, .06, VERDI, .105)
        w.box(s, z-.3, width+.4, .22, .16, TRIM)


def grooves(m, a, b, z=.6, top=6.2, step=.8):
    """The sunk courses that run round the 1935 walls."""
    if m.detail:
        w = m.wall(a, b)
        while z < top:
            w.panel(w.length/2, z, w.length, .06, GROOVE, .015)
            z += step


def hall(m):
    tray(m, HALL, 0, ROOF, PARAPET, skip=(2, 5, 10, 15))
    for side in (-1, 1):
        front = [(side*29.3, 6.6), (side*10.3, 6.6)][::side]
        back = [(side*10.3, -6.6), (side*29.3, -6.6)][::side]
        n, s = m.wall(*front), m.wall(*back)
        grooves(m, *front)
        grooves(m, *back, z=1.7)
        if m.detail:
            for w in (n, s):
                w.box(w.length/2, 6.75, w.length, .16, .16, TRIM)
        for i in range(5):
            x = side*(12.7+2.8*i)
            opening(m, n, abs(x-front[0][0]), 2.3, 1.15, 2.9, (side, i) in ((-1, 1), (-1, 4), (1, 0), (1, 3)))
        for i, x in enumerate((19.4, 22.2)):
            opening(m, s, abs(side*x-back[0][0]), 2.5, 1.15, 2.7, (side, i) == (-1, 0))
        d = abs(side*25-back[0][0])
        s.panel(d, 1.2, 1.7, 3.1, TRIM, .04)
        s.panel(d, 1.2, 1.3, 2.9, PANE, .08)
        # Projecting blocks either side of the door, each with its cypress.
        x0, x1 = sorted((side*4.8, side*10.3))
        for a, b in (((x1, 9.8), (x0, 9.8)), ((x1, 6.6), (x1, 9.8)), ((x0, 9.8), (x0, 6.6))):
            grooves(m, a, b)
        m.column(side*7.6, 10.5, .7, .5, 1.6, HEDGE, 7, .62, cap=False)
        m.column(side*7.6, 10.5, 2.3, .62, 4.1, HEDGE, 7, 0)
        # Planting below the windows.
        m.box(side*19.6, 7.7, 0, 17.6, 1.7, .5, HEDGE, bottom=False)
    m.column(12.3, 4.3, ROOF, .4, 3.3, metal("6b5140"), 8)


def rotunda(m):
    ring = [(-7.1, -8.9), (7.1, -8.9), (7.1, 7.1), (-7.1, 7.1)]
    tray(m, ring, ROOF-.1, 9.0, 9.9, floor="6d6864", t=.5)
    # Entrance wall between the two blocks. The panel above the door is blank.
    w = m.wall((4.8, 7.1), (-4.8, 7.1))
    m.quad((4.8, 7.1, 0), (-4.8, 7.1, 0), (-4.8, 7.1, ROOF), (4.8, 7.1, ROOF), WHITE)
    m.quad((4.8, 6.6, ROOF), (4.8, 7.1, ROOF), (-4.8, 7.1, ROOF), (-4.8, 6.6, ROOF), TRIM)
    for s in (-1, 1):
        w.box(4.8+s*2.75, 1.2, .75, .5, 5.3, TRIM, .2)
    w.box(4.8, 6.5, 6.25, .5, .6, TRIM, .2)
    w.panel(4.8, 1.2, 4.75, 5.3, PANE, .05)
    for i, s in enumerate((-1.55, 0, 1.55)):
        w.panel(4.8+s, 1.3, 1.25, 5.1, LAMP if i == 1 else PANE, .07)
        if m.detail:
            for k in (-.32, .32):
                w.panel(4.8+s+k, 1.3, .08, 5.1, VERDI, .11)
            for k in range(1, 7):
                w.panel(4.8+s, 1.3+k*.73, 1.25, .08, VERDI, .115)
    for s in (-.78, .78):
        w.panel(4.8+s, 1.2, .2, 5.3, VERDI, .13)
    if m.detail:
        w.panel(4.8, 7.75, 6.4, 1.1, TRIM, .03)
        for z in (7.6, 8.9):
            w.panel(4.8, z, 6.6, .07, GROOVE, .04)
    m.light(0, 8.6, 5.6, 5, "ffc98a")
    # Bronze octagon with a verdigris roof, cresting and lantern.
    k = 1/cos(pi/8)
    m.column(0, 0, 9.0, 5.85*k, 1.9, metal("3f4a44"), 8, cap=False, phase=pi/8)
    m.column(0, 0, 10.75, 5.95*k, .4, VERDI, 8, 6.2*k, cap=False, phase=pi/8)
    for r0, z0, r1, z1 in ((6.2, 11.15, 4.0, 12.17), (4.0, 12.17, 1.4, 12.85)):
        m.column(0, 0, z0, r0*k, z1-z0, GREEN, 8, r1*k, cap=False, phase=pi/8)
    m.column(0, 0, 12.75, 1.45*k, 1.0, VERDI, 8, 1.35*k, cap=False, phase=pi/8)
    m.column(0, 0, 13.75, 1.6*k, .25, metal("56665d"), 8, phase=pi/8)
    if m.detail:
        ring = circle(0, 0, 6.2*k, 8, pi/8)
        for w in m.walls(ring):
            for i in range(9):
                s = w.length*(i+.5)/9
                w.panel(s, 11.0, .34, .42, VERDI, .03)
                m.tri(w.pt(s+.17, 11.0, -.03), w.pt(s-.17, 11.0, -.03), w.pt(s, 11.55, -.03), VERDI)
    # Stair head in the southwest corner.
    m.box(-5.4, -7.5, ROOF, 3.6, 4.2, 4.15, WHITE, top=DECK, bottom=False)
    w = m.wall((-7.2, -9.6), (-3.6, -9.6))
    w.panel(1.8, ROOF, 1.5, 2.4, PANE, .05)
    w.box(1.8, 9.7, 2.1, .7, .16, RIDGE, .3)


def galleries(m):
    """Lower rooms with pitched metal roofs, tucked behind the wings."""
    for side in (-1, 1):
        lo, hi = 6.2, 7.2 if side < 0 else 7.55
        a, b = side*10.3, side*16.2
        ring = [(min(a, b), -20.8), (max(a, b), -20.8), (max(a, b), -6.6), (min(a, b), -6.6)]
        inner = side*15.8
        for p, q in edges(ring):
            if p[0] == q[0] == a or p[1] == q[1] == -6.6:
                continue
            m.quad((*p, 0), (*q, 0), (*q, 6.7), (*p, 6.7), WHITE)
            grooves(m, p, q, 1.7, 5.9)
        m.box(side*16, -13.7, lo-.1, .4, 14.2, .6, TRIM, bottom=False)
        m.box(side*13.2, -20.6, lo-.1, 5.8, .4, .6, TRIM, bottom=False)
        slope = [(inner, -20.4, lo), (a, -20.4, hi), (a, -6.6, hi), (inner, -6.6, lo)]
        m.quad(*(slope if side < 0 else slope[::-1]), TIN)
        ends = [(inner, -20.4, lo-.1), (a, -20.4, lo-.1), (a, -20.4, hi), (inner, -20.4, lo)]
        m.quad(*(ends if side < 0 else ends[::-1]), WHITE)
        w = m.wall(*[(b, -6.6), (b, -20.8)][::-side])
        for i in range(4):
            opening(m, w, 2.2+3.2*i, 3.2, .6, 1.25, i == 2 and side < 0, 1, 2)
        w = m.wall(*[(a, -20.8), (b, -20.8)][::side])
        opening(m, w, w.length/2, 3.4, .6, 1.1, False, 1, 2)
    m.box(9.9, -12.6, ROOF, 1.1, 11.6, 1.45, WHITE, top=TRIM, bottom=False)
    m.quad((12.6, -14.6, 7.32), (14.3, -14.6, 6.95), (14.3, -11.8, 6.95), (12.6, -11.8, 7.32), glass("8fa3a4"))


def terraces(m):
    # West terrace, with four steps down to the paving at its open corner.
    tray(m, [(-36, -20.7), (-16.2, -20.7), (-16.2, -6.6), (-33, -6.6), (-33, -13), (-36, -13)],
         0, 1.2, 2.25, skip=(1, 2, 3))
    for i in range(3):
        m.box(-34.1+.35*i-.2, -9.8, 0, 1.8-.5*i, 6.4, .3*(i+1), DECK, bottom=False)
    # East wing roof, one storey above the service court.
    tray(m, [(16.2, -20.7), (30.3, -20.7), (30.3, -6.6), (16.2, -6.6)], 0, 1.2, 2.2, skip=(2, 3))
    # Raised courts beside the drum.
    for side in (-1, 1):
        ring = [(min(side*10, side*17.9), -31.1), (max(side*10, side*17.9), -31.1),
                (max(side*10, side*17.9), -20.7), (min(side*10, side*17.9), -20.7)]
        tray(m, ring, 0, WALK+.02, 2.9, skip=(1, 2) if side < 0 else (2, 3))
        m.box(side*16.9, -21.0, WALK, 1.9, .5, 1.1, WHITE, top=TRIM, bottom=False)
        x = side*14.8
        m.box(x, -22.2, WALK, 4.2, 1.3, .8, HEDGE, bottom=False)


def planetarium(m):
    n = 56 if m.detail else 28
    m.column(CX, CY, 0, 15.1, WALK, WHITE, n, cap=DECK)
    m.column(CX, CY, WALK, 13.15, 11.9-WALK, WHITE, n, cap=False)
    m.column(CX, CY, 11.9, 13.15, .001, TRIM, n, 12.5, cap=False)
    # Balustrade of the promenade, and its string course.
    k = 36 if m.detail else 18
    band(m, CX, CY, 14.95, 15.25, WALK-.35, 2.9, TRIM, 157, 383, k)
    # Upper drum: lower dentil course, ribbed frieze and coping.
    for z, h, out in ((7.95, .3, .16), (11.55, .35, .14)):
        band(m, CX, CY, 13.1, 13.15+out, z, z+h, TRIM, n=n, foot=SHADE, inside=False)
    if m.detail:
        for a in PIERS:
            for i in range(1, 7):
                t = a+22.5*i/7
                w = around(m, t, 13.16)
                w.panel(1, 8.5, .1, 2.45, GROOVE, .02)
                w.panel(1, 7.72, .5, .2, SHADE, .02)
                w.panel(1, 11.05, .55, .22, SHADE, .02)
                w.panel(1, 2.35, .4, .09, SHADE, 2.12) if 157 < t % 360 or t % 360 < 23 else None
    for i, a in enumerate(PIERS):
        t = radians(a)
        m.box(CX+13.2*cos(t), CY+13.2*sin(t), WALK if i in FREE or i+16 in FREE else ROOF, .75, 1.05,
              12.35-(WALK if i in FREE or i+16 in FREE else ROOF), PIER, t, bottom=False, top=False)
        m.box(CX+13.15*cos(t), CY+13.15*sin(t), 12.35, .95, 1.25, .35, TRIM, t)
        m.light(CX+13.9*cos(t), CY+13.9*sin(t), 9.3, 3.4, "ffcf8c")
        if m.detail:
            w = around(m, a, 13.58)
            for j in range(4):
                w.panel(1, 9.3+j*.6, .3, .22, SHADE, .02)
    for i in FREE:
        buttress(m, PIERS[i % 16])
    # Door to the promenade, due south.
    w = around(m, 270, 13.15)
    w.panel(1, WALK, 2.0, 2.9, TRIM, .05)
    w.panel(1, WALK, 1.6, 2.6, PANE, .1)
    dome(m, n)


def around(m, deg, r):
    """A two metre stretch of wall, tangent to the drum. Its middle is at 1."""
    t = radians(deg)
    x, y = CX+r*cos(t), CY+r*sin(t)
    return m.wall((x+sin(t), y-cos(t)), (x-sin(t), y+cos(t)))


def buttress(m, deg):
    """A sloped fin with an arch through it for the promenade."""
    t, half = radians(deg), .5
    c, s = cos(t), sin(t)

    def p(r, z, side):
        return (CX+r*c-side*half*s, CY+r*s+side*half*c, z)
    a, b, r0, r1 = 13.3, 15.55, 13.55, 14.75
    mid, rad, spring = (r0+r1)/2, (r1-r0)/2, 4.1
    n = 6 if m.detail else 3

    def lid(r):
        return 8.6 if r < 13.4 else 8.6-1.4*(r-13.4)/(b-13.4)
    arc = [(mid-rad*cos(pi*i/n), spring+rad*sin(pi*i/n)) for i in range(n+1)]
    for side in (-1, 1):
        def face(*q):
            v = [p(r, z, side) for r, z in q]
            m.quad(*(v if side < 0 else v[::-1]), WHITE)
        face((a, WALK), (r0, WALK), (r0, lid(r0)), (a, lid(a)))
        face((r1, 0), (b, 0), (b, lid(b)), (r1, lid(r1)))
        for (u, v), (x, y) in zip(arc, arc[1:]):
            face((u, v), (x, y), (x, lid(x)), (u, lid(u)))
    def across(q, w, tint):
        m.quad(p(*q, -1), p(*w, -1), p(*w, 1), p(*q, 1), tint)
    across((b, 0), (b, lid(b)), WHITE)
    across((b, lid(b)), (a, lid(a)), TRIM)
    across((r0, spring), (r0, WALK), SHADE)
    across((r1, WALK), (r1, spring), SHADE)
    for q, w in zip(arc, arc[1:]):
        across(q, w, SHADE)


def dome(m, n):
    """Copper over the planetarium: 12.8 m radius, a little taller than round."""
    z0, r, h = 9.73, 12.8, 13.2
    rows = 10 if m.detail else 6
    first = .115
    prof = [(r*cos(t), z0+h*sin(t)) for t in (first+(pi/2-.05-first)*i/rows for i in range(rows+1))]
    m.lathe(CX, CY, prof, COPPER, n)
    if m.detail:
        # Lapped courses, wider toward the bottom.
        for q in (.27, .42, .57, .72, .87, 1.02, 1.17, 1.32):
            a, b = q-.006, q+.006
            m.lathe(CX, CY, [((r+.05)*cos(a), z0+(h+.05)*sin(a)), ((r+.05)*cos(b), z0+(h+.05)*sin(b))], SEAM, n)
    m.column(CX, CY, 22.8, 1.35, .22, SEAM, 12)
    m.column(CX, CY, 23.0, .8, .4, COPPER, 12)


def tower(m, side):
    """A telescope dome on its round tower, wrapped by the roof stair."""
    x, y = side*TOWER, 0
    n = 32 if m.detail else 16
    m.column(x, y, 0, 5.15, 9.45, WHITE, n, cap=False)
    m.column(x, y, 9.0, 5.3, .2, TRIM, n, cap=False)
    prof = [(5.3, 9.4), (5.35, 10.3), (5.05, 10.75)]
    rows = 7 if m.detail else 4
    prof += [(5.05*cos(t), 10.7+5.65*sin(t)) for t in (pi/2*i/rows for i in range(1, rows+1))]
    m.lathe(x, y, prof, BRONZE, n)
    m.lathe(x, y, [(5.15, 9.4), (5.3, 9.4)], RIDGE, n)
    if m.detail:
        for i in range(24):
            t = tau*(i+.5)/24
            m.box(x+5.35*cos(t), y+5.35*sin(t), 10.0, .16, .7, .3, RIDGE, t)
        for z in (2.2, 3.8, 5.4):
            m.lathe(x, y, [(5.17, z), (5.17, z+.07)], GROOVE, n)
    # Shutters: two raised leaves from the skirt to just past the zenith.
    turn = radians(90-side*12)
    c, s = cos(turn), sin(turn)

    def p(u, q, lift):
        a, b = 5.05+lift, 5.65+lift
        v = sqrt(max(0, 1-(u/a)**2))
        d = a*v*cos(q)
        return (x+d*c-u*s, y+d*s+u*c, 10.7+b*v*sin(q))
    steps = 9 if m.detail else 5
    qs = [radians(4+101*i/steps) for i in range(steps+1)]
    for u0, u1 in ((-1.35, -.12), (.12, 1.35)):
        for a, b in zip(qs, qs[1:]):
            m.quad(p(u0, a, .4), p(u1, a, .4), p(u1, b, .4), p(u0, b, .4), RIDGE)
            m.quad(p(u0, a, -.1), p(u0, a, .4), p(u0, b, .4), p(u0, b, -.1), RIDGE)
            m.quad(p(u1, a, .4), p(u1, a, -.1), p(u1, b, -.1), p(u1, b, .4), RIDGE)
        for a, flip in ((qs[0], False), (qs[-1], True)):
            f = [p(u0, a, -.1), p(u1, a, -.1), p(u1, a, .4), p(u0, a, .4)]
            m.quad(*(f[::-1] if flip else f), RIDGE)
    stair(m, side, x, y)


def stair(m, side, x, y):
    """The curved stair climbs from the front paving round to the roof."""
    def deg(a):
        return a if side < 0 else 180-a
    k = 2 if m.detail else 1
    # (start, end, tread at each, soffit at each), lowest flight first.
    runs = [(105, 150, 1.0, 2.8, 0, 0), (150, 195, 2.8, 4.3, 0, 0), (195, 262, 4.3, 7.2, 3.3, 6.2)]
    for a, b, z0, z1, l0, l1 in runs:
        p = (deg(a), deg(b))
        band(m, x, y, 6.35, 6.65, (l0, l1), (z0+1, z1+1), WHITE, *p, n=4*k, ends=True,
             foot=SHADE if l1 else None)
        band(m, x, y, 5.1, 6.4, (max(l0, 0), l1), (z0, z1), DECK, *p, n=4*k, foot=SHADE if l1 else None,
             inside=False)
    # Round the south side the parapet meets the wing.
    band(m, x, y, 6.2, 6.65, 6.2, PARAPET, WHITE, deg(262), deg(271), n=2)
    m.box(x, 6.35, 0, .5, .5, PARAPET, WHITE, bottom=False)
    # Curved ramp and its outer wall, rising to the terrace behind.
    r, a, b = (10.8, 128, 222) if side < 0 else (8.35, 118, 238)
    band(m, x, y, 6.6, r-.1, 0, (.04, 1.18), DECK, deg(a), deg(b), n=8*k, ends=True, inside=False)
    band(m, x, y, r-.3, r, 0, (1.1, 2.2), WHITE, deg(a), deg(b), n=8*k, ends=True)
    w = m.wall(*[(x+side*5.2, -1), (x+side*5.2, 1)][::side])
    w.panel(1, 1.6, .6, 1.3, LAMP if side > 0 else PANE, 1.5)


def forecourt(m):
    m.box(0, 10.8, 0, 20.6, 7.0, .7, DECK, bottom=False)
    for i, z in enumerate((.95, 1.2)):
        m.box(0, 8.5-.3*i, .7, 9.5, 3.2-.6*i, z-.7, DECK, bottom=False)
    for i in range(3):
        m.box(0, 14.6+.4*(2-i), 0, 9, .8, .175*(i+1), DECK, bottom=False)
    for side in (-1, 1):
        m.box(side*8.3, 15.8, 0, 7.2, 3.4, .45, WHITE, bottom=False)
        m.box(side*8.3, 15.8, .45, 6.4, 2.6, .5, HEDGE, bottom=False)
        if m.detail:
            m.column(side*5.1, 13.6, .7, .3, .55, WHITE, 8, .55)
            m.column(side*5.1, 13.6, 1.25, .5, .5, HEDGE, 8, .15)


def build(m):
    hall(m)
    rotunda(m)
    galleries(m)
    terraces(m)
    planetarium(m)
    for side in (-1, 1):
        tower(m, side)
    forecourt(m)
