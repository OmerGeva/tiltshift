"""Kresge Auditorium at MIT. A thin copper shell on three points.

The roof is one sphere cut by three sloping planes through its centre. Each
third is described by u, metres across the opening, and a, the angle from the
vertical axis. Local +Y points at the north support. Local zero is 2.7 m
NAVD88, below grade, because the decoder pins vertices near zero to the ground.
The whole model is lifted 0.15 m to clear the map's coarser terrain.
"""
from math import asin, atan, cos, hypot, pi, radians, sin, sqrt, tau
from art import circle, edges, glass, lit, metal, pavers, rectangle, window

ANGLE = -5.72
PLACE = dict(name="Kresge Auditorium", group="civic", at=[-71.09505487, 42.35813298],
             angle=ANGLE, view=[0, 0, 6.2, 18.75, 62, -68], detail=80, offset=-1.05,
             replace=[[0, 0, 24, 24]],
             clear=[circle(0, 0, 32, 24), rectangle(-28.6, -16.5, 7, 15.6, pi/6)])

R = 35.29                       # copper surface, fitted to the survey returns
CENTRE = -18.89                 # sphere centre above local zero
EDGE = radians(33.92)           # slope of the three cutting planes
SOFFIT = R-.65
FLOOR = 1.60                    # brick podium
RIM = 29.85                     # top of the podium steps
TIP = 24.1                      # half span where a corner is cut off
CROWN = 6.1
ROW = 1.38

COPPER = "7c9f97"
SEAM = "62857d"
BATTEN = "93b0a8"
FLASHING = "70787a"
CAP = "626e6e"
CONCRETE = "aea493"
GLASS = glass("343a3e")
STEEL = metal("9b9e9b")
BLACK = "2d3032"
BRICK = pavers("a87565")
RISER = "8f5f51"
WHITE = "dcd9cd"


def polar(r, degrees):
    return r*cos(radians(degrees)), r*sin(radians(degrees))


def surveyed(x, y):
    """East and north of the axis, turned into the local frame."""
    c, s = cos(radians(ANGLE)), sin(radians(ANGLE))
    return x*c+y*s, y*c-x*s


class Third:
    """One opening and the part of the shell above it."""
    def __init__(self, middle):
        self.c, self.s = cos(radians(middle)), sin(radians(middle))

    def at(self, u, v, z):
        return v*self.c-u*self.s, v*self.s+u*self.c, z

    def shell(self, u, a, r=R):
        q = sqrt(r*r-u*u)
        return self.at(u, q*sin(a), CENTRE+q*cos(a))

    def inner(self, u):
        """Angle of the ridge, or the crown where that is farther out."""
        v = max(abs(u)/sqrt(3), sqrt(max(0, (CROWN-.6)**2-u*u)))
        return asin(v/sqrt(R*R-u*u))


def glazing(u):
    """Plan depth and head height of the glass, just inside the soffit."""
    q = sqrt(SOFFIT**2-u*u)
    a = EDGE-.5/R
    return q*sin(a), CENTRE+q*cos(a)


def bays(n, end=23.2):
    """Equal panes along the curved base."""
    fine = [-end+2*end*i/600 for i in range(601)]
    run = [0]
    for a, b in zip(fine, fine[1:]):
        run.append(run[-1]+hypot(b-a, glazing(b)[0]-glazing(a)[0]))
    result, j = [], 0
    for i in range(n+1):
        while j < 600 and run[j] < run[-1]*i/n-1e-9:
            j += 1
        result.append(fine[j])
    return result


def roof(m, side):
    n, steps = (48, 4) if m.detail else (16, 3)
    us = [-TIP+2*TIP*i/n for i in range(n+1)]
    def line(u, i):
        a = side.inner(u)
        return side.shell(u, a+(max(a, EDGE-1.25/R)-a)*i/steps)
    for u, w in zip(us, us[1:]):
        for i in range(steps):
            m.quad(line(u, i+1), line(w, i+1), line(w, i), line(u, i), COPPER)
    # A flashed gutter, raised copper lip and the exposed concrete edge.
    a, b, c = EDGE-1.25/R, EDGE-.55/R, EDGE
    for u, w in zip(us, us[1:]):
        for low, high, r1, r2, tint in ((a, b, R, R-.03, FLASHING), (b, c, R-.03, R+.3, COPPER)):
            m.quad(side.shell(u, high, r2), side.shell(w, high, r2),
                   side.shell(w, low, r1), side.shell(u, low, r1), tint)
        m.quad(side.shell(u, c, R+.1), side.shell(w, c, R+.1),
               side.shell(w, c, R+.3), side.shell(u, c, R+.3), SEAM)
        m.quad(side.shell(u, c, SOFFIT), side.shell(w, c, SOFFIT),
               side.shell(w, c, R+.1), side.shell(u, c, R+.1), CONCRETE)
        m.quad(side.shell(u, c-.7/R, SOFFIT), side.shell(w, c-.7/R, SOFFIT),
               side.shell(w, c, SOFFIT), side.shell(u, c, SOFFIT), CONCRETE)
    if not m.detail:
        return
    # Standing seams run from the ridges down to the gutter.
    for u in us[2:-2]:
        for i in range(steps):
            p, q = line(u-.055, i), line(u+.055, i)
            s, t = line(u-.055, i+1), line(u+.055, i+1)
            m.quad(*[(x, y, z+.035) for x, y, z in (s, t, q, p)], SEAM)


def front(m, side, doors, seed):
    """The bowed glass wall. Doors are given by their distance across."""
    n = 60
    us = bays(n)
    def point(u, z, out=0):
        return side.at(u, glazing(u)[0]+out, z)
    group = 1 if m.detail else 3
    for i in range(0, n, group):
        u, w = us[i], us[i+group]
        m.quad(point(u, FLOOR), point(w, FLOOR), point(w, glazing(w)[1]+.03),
               point(u, glazing(u)[1]+.03), GLASS)
    # Lobby lamps show through scattered panes, mostly near the floor.
    for i in range(3, n-3):
        for row in range(5):
            z = FLOOR+ROW*row
            if z+ROW > min(glazing(us[i])[1], glazing(us[i+1])[1])-.1:
                continue
            pick = (i*37+row*59+seed*23+(i//4)*row*11) % 100
            if pick < (17, 13, 8, 3, 1)[row]:
                a, b = us[i]+.09, us[i+1]-.09
                m.quad(point(a, z+.08, .03), point(b, z+.08, .03), point(b, z+ROW-.08, .03),
                       point(a, z+ROW-.08, .03), window("66594a" if pick % 2 else "57504a"))
    for i in range(0, n+1, 1 if m.detail else 4):
        u, top = us[i], glazing(us[i])[1]
        h = .035 if m.detail else .055
        a, b = point(u-h, FLOOR, .11), point(u+h, FLOOR, .11)
        c, d = point(u+h, top, .11), point(u-h, top, .11)
        m.quad(a, b, c, d, STEEL)
        if m.detail:
            e, f = point(u-h, FLOOR), point(u-h, top)
            m.quad(e, a, d, f, STEEL)
            e, f = point(u+h, FLOOR), point(u+h, top)
            m.quad(b, e, f, c, STEEL)
    # Horizontal glazing bars stop where a pane meets the arch.
    for row in range(1, 6):
        z = FLOOR+ROW*row
        inside = [i for i in range(n+1) if glazing(us[i])[1] > z+.3]
        step = 2 if m.detail else 4
        for i in range(inside[0], inside[-1], step):
            u, w = us[i], us[min(i+step, inside[-1])]
            m.quad(point(u, z-.03, .08), point(w, z-.03, .08),
                   point(w, z+.03, .08), point(u, z+.03, .08), STEEL)
    for u in doors:
        entrance(m, side, u)
    lamps = bays(13, 22)[1:-1]
    for u in lamps:
        top = glazing(u)[1]
        x, y, _ = side.at(u, glazing(u)[0]+.72, 0)
        m.column(x, y, top-.62, .21, .56, BLACK, 7 if m.detail else 4, .1)
        if m.detail:
            m.cap(circle(x, y, .15, 6)[::-1], top-.625, lit("ffe6bd"))
            m.beam((x, y, top-.1), side.at(u, glazing(u)[0]+.35, top+.12), .025, BLACK, 3)
        # The downlight grazes the nearest steel upright.
        i = min(range(n+1), key=lambda k: abs(us[k]-u))
        s = us[i]
        low = max(FLOOR+.2, top-2.4)
        m.quad(point(s-.04, low, .125), point(s+.04, low, .125),
               point(s+.04, top-.55, .125), point(s-.04, top-.55, .125), lit("e8dcc4"))


def entrance(m, side, u):
    """Two pairs of glass doors in a pale steel frame."""
    v = glazing(u)[0]
    slope = -u*sin(EDGE-.5/R)/sqrt(SOFFIT**2-u*u)
    k = hypot(1, slope)
    a = side.at(u-1.65/k, v-1.65*slope/k, 0)
    b = side.at(u+1.65/k, v+1.65*slope/k, 0)
    w = m.wall(a[:2], b[:2])
    s = w.length/2
    w.box(s, FLOOR, 3.3, .42, 2.5, STEEL, .1)
    for d in (-1.2, -.42, .42, 1.2):
        w.panel(s+d, FLOOR+.1, .66, 2.02, glass("444b4d"), .33)
    w.box(s, FLOOR+2.28, 3.4, .5, .24, metal("d0d0ca"), .13)
    w.panel(s, FLOOR+2.17, 2.9, .07, lit("ffdda6"), .36)
    if m.detail:
        for d in (-.84, .84):
            w.box(s+d, FLOOR+1, .1, .06, .3, BLACK, .36)
        for d in (-1.95, 1.95):
            m.column(*w.xy(s+d, 1.15), FLOOR, .09, 1.05, metal("a8aaa6"), 7)
        x, y = w.xy(s, 1.6)
        m.light(x, y, FLOOR+.3, 5, "ffcf92")


def crown(m):
    """The darker copper disc, six battens and a small finial."""
    n, rings = (36, 3) if m.detail else (18, 2)
    def at(i, r, lift=.1):
        t = tau*i/n
        return r*cos(t), r*sin(t), CENTRE+sqrt((R+lift)**2-r*r)
    radii = [CROWN*1.02*i/rings for i in range(rings+1)]
    for i in range(n):
        m.tri(at(i, radii[1]), at(i+1, radii[1]), at(0, 0), CAP)
        for a, b in zip(radii[1:], radii[2:]):
            m.quad(at(i, b), at(i+1, b), at(i+1, a), at(i, a), CAP)
        m.quad(at(i, radii[-1], -.03), at(i+1, radii[-1], -.03),
               at(i+1, radii[-1]), at(i, radii[-1]), CAP)
    def batten(degrees, start, stop, steps, half, lift, tint):
        c, s = cos(radians(degrees)), sin(radians(degrees))
        def p(i, side):
            r = start+(stop-start)*i/steps
            return r*c-side*half*s, r*s+side*half*c, CENTRE+sqrt((R+lift)**2-r*r)
        for i in range(steps):
            m.quad(p(i, -1), p(i+1, -1), p(i+1, 1), p(i, 1), tint)
    for d in (90, 210, 330):
        batten(d, CROWN*.99, 26.2, 9 if m.detail else 4, .15, .1, BATTEN)
    if m.detail:
        for d in range(30, 390, 60):
            batten(d, .3, CROWN, 3, .07, .15, "7f8c8a")
        m.column(0, 0, CENTRE+R+.08, .3, .34, BATTEN, 8, .16)


def bearing(m, degrees):
    """The hinged steel shoe under one corner of the shell."""
    a = radians(degrees)
    def p(r, side, z):
        return r*cos(a)-side*sin(a), r*sin(a)+side*cos(a), z
    # Close the cut end of the shell between its two concrete edges.
    ends = [Third(degrees-60).shell(TIP, EDGE, r) for r in (R+.3, SOFFIT)]
    ends += [Third(degrees+60).shell(-TIP, EDGE, r) for r in (SOFFIT, R+.3)]
    m.quad(ends[1], ends[2], ends[3], ends[0], CONCRETE)
    if m.detail:
        ridge = p(2*TIP/sqrt(3), 0, CENTRE+sqrt(R*R-4*TIP**2/3))
        m.tri(ends[0], ends[3], ridge, FLASHING)
    lower, upper = [(26.9, -.55), (29.1, -.55), (29.1, .55), (26.9, .55)], \
                   [(27.0, -.42), (27.9, -.42), (27.9, .42), (27.0, .42)]
    foot = [p(r, s, FLOOR) for r, s in lower]
    head = [p(r, s, FLOOR+.5) for r, s in upper]
    for (q, r), (s, t) in zip(edges(foot), edges(head)):
        m.quad(q, r, t, s, WHITE)
    m.quad(*head, WHITE)
    m.beam(p(27.35, 0, FLOOR+.4), p(27.0, 0, FLOOR+1.15), .3, WHITE, 6)
    if m.detail:
        m.beam(p(27.6, -.5, FLOOR+.52), p(27.6, .5, FLOOR+.52), .1, metal("8b8e8b"), 7)
        m.quad(*[p(r, s, FLOOR+.025) for r, s in
                 ((26.6, -1.25), (29.4, -1.25), (29.4, 1.25), (26.6, 1.25))], BLACK)


def podium(m):
    n = 72 if m.detail else 36
    wells = [(*surveyed(-10.5, 23.4), 1.75, .32), (*surveyed(10.9, -23.75), 1.75, .32),
             (*surveyed(-2.5, 27.65), .95, .06), (*surveyed(19.2, -20.3), .95, .06)]
    sides = 20 if m.detail else 10
    m.cap(circle(0, 0, RIM, n), FLOOR, BRICK,
          [circle(x, y, r, sides)[::-1] for x, y, r, _ in wells])
    for x, y, r, curb in wells:
        outer, inside = circle(x, y, r+.32, sides), circle(x, y, r, sides)
        m.sides(outer, FLOOR, outer, FLOOR+curb, RISER)
        m.cap(outer, FLOOR+curb, BRICK, [inside[::-1]])
        for a, b in edges(inside):
            m.quad((*b, FLOOR-.1), (*a, FLOOR-.1), (*a, FLOOR+curb), (*b, FLOOR+curb), RISER)
        m.cap(inside, FLOOR-.1, BLACK)
    def ring(start, stop, count, r1, z1, r2, z2, tint):
        for i in range(count):
            a, b = (start+(stop-start)*k/count for k in (i, i+1))
            m.quad((*polar(r2, a), z2), (*polar(r2, b), z2), (*polar(r1, b), z1),
                   (*polar(r1, a), z1), tint)
    # Five broad steps where the lawn is lower. The oval side is level.
    for start, stop in ((117.5, 195.2), (224.8, 330)):
        count = round((stop-start)/(5 if m.detail else 10))
        if m.detail:
            for i in range(5):
                r, z = RIM+.34*i, FLOOR-.17*i
                ring(start, stop, count, r, z, r, z-.17, RISER)
                ring(start, stop, count, r, z-.17, r+.34, z-.17, BRICK)
            ring(start, stop, count, RIM+1.7, FLOOR-.85, RIM+1.7, -.4, RISER)
        else:
            ring(start, stop, count, RIM, FLOOR, RIM+1.7, FLOOR-.85, RISER)
            ring(start, stop, count, RIM+1.7, FLOOR-.85, RIM+1.7, -.4, RISER)
    # Brick continues to the paths, falling gently to the map's ground.
    ring(-30, 117.5, 30 if m.detail else 15, RIM, FLOOR, RIM+1.7, FLOOR-.06, BRICK)
    ring(-30, 117.5, 30 if m.detail else 15, RIM+1.7, FLOOR-.06, RIM+1.7, -.4, RISER)
    for angle, near, far in ((117.5, RIM+1.7, RIM), (-30, RIM, RIM+1.7)):
        p, q = polar(near, angle), polar(far, angle)
        m.quad((*p, -.4), (*q, -.4), (*q, FLOOR-.06*(far > RIM)), (*p, FLOOR-.06*(near > RIM)), RISER)


def dock(m):
    """Brick deck and service ramp below the southwest corner."""
    a = radians(210)
    def xy(r, side):
        return r*cos(a)-side*sin(a), r*sin(a)+side*cos(a)
    top = FLOOR-.1
    ring = [xy(28.6, -7.8), xy(35.1, -7.8), xy(35.1, 7.8), xy(28.6, 7.8)]
    m.prism(ring, -.4, top, WHITE, BRICK)
    x, y = xy(35.13, .5)
    m.box(x, y, -.2, .06, 9.6, 1.45, BLACK, a)
    with m.drape():
        m.quad(*[(*xy(r, s), .07) for r, s in ((35.2, -4.6), (47, -4.6), (47, 5.6), (35.2, 5.6))],
               "77797a")
        for s in (-4.85, 5.85):
            m.box(*xy(41.1, s), 0, 11.8, .4, .42, WHITE, a)
    rails = [xy(30.6, -7.6), xy(34.9, -7.6), xy(34.9, 7.6), xy(30.6, 7.6)]
    for p, q in zip(rails, rails[1:]):
        for z in ((.35, .65, 1.02) if m.detail else (1.02,)):
            m.beam((*p, top+z), (*q, top+z), .035 if z < 1 else .055, BLACK, 4)
        if m.detail:
            count = round(hypot(q[0]-p[0], q[1]-p[1])/1.45)
            for i in range(count+1):
                x, y = (g+(h-g)*i/count for g, h in zip(p, q))
                m.box(x, y, top, .06, .06, 1.02, BLACK, a)


def build(m):
    podium(m)
    dock(m)
    for i, (middle, doors) in enumerate(((30, (-15.5, 15.5)), (150, (-15.5,)), (270, (15.5,)))):
        side = Third(middle)
        roof(m, side)
        front(m, side, doors, i)
    crown(m)
    for d in (90, 210, 330):
        bearing(m, d)
    # A louvred roof outlet faces the oval.
    x, y, z = Third(30).shell(0, atan(17.5/30.6))
    m.box(x, y, z-.25, .75, 1.15, .62, BATTEN, pi/6)
    if m.detail:
        x, y, z = Third(30).shell(0, atan(17.89/30.4))
        m.box(x, y, z+.06, .06, .95, .26, BLACK, pi/6)
