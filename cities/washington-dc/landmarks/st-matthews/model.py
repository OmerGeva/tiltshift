"""St. Matthew's Cathedral: a brick Latin cross under an octagonal copper dome."""
from math import pi, cos, sin, tau
from art import circle, rectangle, brick, warm, glass, lit, ashlar, shingle, metal, brass, standing_seam, ceramic
from architecture import bays, steps

PLACE = dict(
    name='Cathedral of St. Matthew the Apostle',
    at=[-77.04017372, 38.90643603],
    angle=24.15,
    group='landmark',
    order=77,
    detail=62,
    replace=[[-3.49, -2.33, 4, 4]],
    view=[-5, -5, 23, 18.75, 53, -50],
)

X, Y = -9.25, 4.5  # Crossing, centred on the surveyed transepts.
EAVE, RIDGE = 18.3, 26.8
red = brick("a2503f")
terra = "a3553f"
stone = ashlar("a67c66")
pale = ashlar("b98d74")
slate = shingle("5b6068")
patina = metal("6fa18f")
seam = standing_seam("70877f")
dome = metal("61756c")
rib = metal("4b5e57")
dark = glass("39434f")
glow = warm("4b4650")
door = "3b302c"
gold = brass("e0b550")
flat = "77736f"


def up(m, tint, *p):
    """A roof plane, wound to face the sky."""
    (a, b, _), (c, d, _), (e, f, _) = p[:3]
    if (c-a)*(f-b)-(d-b)*(e-a) < 0:
        p = p[::-1]
    (m.quad if len(p) == 4 else m.tri)(*p, tint)


def octagon(a):
    return circle(X, Y, a/cos(pi/8), 8, pi/8)


def cross(m, x, y, z, h, tint, side=False):
    t = h*.13
    m.box(x, y, z, t, t, h, tint)
    m.box(x, y, z+h*.62, *((t, h*.62) if side else (h*.62, t)), t, tint)


def arm(m, dx, dy, near, far, w, eave, ridge, wall, over=.5):
    """One gabled arm of the cross. Returns its end wall."""
    def pt(u, v, z):
        return X+u*dx-v*dy, Y+u*dy+v*dx, z
    ring = [pt(u, v, 0)[:2] for u, v in ((near, -w), (far, -w), (far, w), (near, w))]
    m.prism(ring, -3, eave, wall, False)
    m.tri(pt(far, -w, eave), pt(far, w, eave), pt(far, 0, ridge-.25), red)
    low = eave-.5*(ridge-eave)/w
    for s in (-1, 1):
        q = [pt(near, s*(w+.5), low), pt(far+over, s*(w+.5), low),
             pt(far+over, 0, ridge), pt(near, 0, ridge)]
        up(m, slate, *q)
        m.beam(q[0], q[1], .3, patina, 4)
    return m.wall(ring[1], ring[2]), pt


def windows(w, spots, z, width, h, lights=()):
    """Round-headed openings. The same rooms are lit at either distance."""
    for i, s in enumerate(spots):
        if w.model.detail:
            w.arch(s, z-.15, width+.42, h+.36, terra, .05, 8)
        w.arch(s, z, width, h, glow if i in lights else dark, .1, 8 if w.model.detail else 3)


def half_disc(w, s, z, r, tint, out, n=20):
    n = n if w.model.detail else 10
    p = [w.pt(s+r*cos(pi*i/n), z+r*sin(pi*i/n), out) for i in range(n+1)]
    for a, b in zip(p, p[1:]):
        w.model.tri(w.pt(s, z, out), a, b, tint)


def west_front(m):
    w, pt = arm(m, 0, -1, 28.7, 30.6, 10.2, 18.9, 27, stone, .55)
    c = w.length/2
    w.panel(c, 9.8, 15.2, 9.1, red, .05)
    for s in (-1, 1):
        w.box(c+s*8.95, -3, 2.6, .7, 19.2, stone, .05)
    # Paired columns, three doors and the broad entablature.
    w.box(c, -3, 17.6, .5, 12, stone, .2)
    for i, s in enumerate((-5.7, 0, 5.7)):
        w.panel(c+s, 1.9, 3.5, 6.2, pale, .49)
        w.panel(c+s, 1.9, 2.65, 5.5, door, .55)
        if m.detail:
            w.panel(c+s, 1.9, .09, 5.5, "78614e", .59)
            w.panel(c+s, 5.9, 2.65, .1, "78614e", .59)
    for s in (-8.2, -3.05, 3.05, 8.2):
        w.box(c+s, -3, 1.9, 1.15, 5.75, stone, .75)
        w.box(c+s, 8.35, 2.05, 1.25, 1.5, stone, .75)
        for k in (-.48, .48):
            m.column(*w.xy(c+s+k, .87), 2.75, .33, 5.6, pale, 10 if m.detail else 5, .28, cap=False)
        w.box(c+s, 4.9, .36, .36, .85, lit("ffd9a0"), 1.5)
        m.light(*w.xy(c+s, 2), 4.7, 4.2, "f3ac70")
    w.box(c, 8.5, 17.8, .9, 1.35, stone, .55)
    w.box(c, 9.85, 18.7, 1.75, .4, pale, .75)
    # The lunette is a plain red and gold field. Its artwork is omitted.
    for r, tint, out in ((3.75, stone, .11), (2.75, "654a40", .16),
                         (2.5, gold, .21), (2.3, ceramic("a92e31"), .26)):
        half_disc(w, c, 10.25, r, tint, out)
    w.box(c, 16.2, 21, 1, .42, pale, .2)
    for s in (-5, -.8, .8, 5):
        if m.detail:
            w.arch(c+s, 16.62, 1.42, 2, terra, .09, 8)
        w.arch(c+s, 16.62, .92, 1.7, "74392f", .13, 8 if m.detail else 3)
    w.box(c, 18.6, 21.6, 1.2, .55, terra, .25)
    for s in (-1, 1):
        a, b = w.pt(c+s*10.75, 18.95, .4), w.pt(c, 27, .4)
        m.beam(a, b, .42, terra, 4)
        if m.detail:
            for j in range(1, 14):
                t = j/14
                w.box(c+s*10.4*(1-t), 18.05+8.05*t, .36, .55, .5, terra, .3)
    m.box(X, Y-30.4, 26.7, 1.3, 1, .75, terra)
    cross(m, X, Y-30.4, 27.4, 2.3, gold)
    steps(w, c, 1.9, 20.6, 5.2, 1.9, "bdb7ae", count=12, out=1.35, rails=.7, base=-3)


def cross_arms(m):
    for dx, dy, far, eave in ((0, -1, 28.9, EAVE), (-1, 0, 19.9, EAVE),
                              (1, 0, 19.9, EAVE), (0, 1, 19.1, EAVE)):
        w, pt = arm(m, dx, dy, 9, far, 9.6, eave, 26.5 if dy < 0 else RIDGE, red)
        if dy < 0:
            for s in (-1, 1):
                a, b = pt(9.8, s*9.6, 0)[:2], pt(28.7, s*9.6, 0)[:2]
                side = m.wall(a, b) if s < 0 else m.wall(b, a)
                L = side.length
                near = (lambda t: t) if s < 0 else (lambda t: L-t)
                side.panel(L/2, 15.25, L, .3, pale, .09)
                windows(side, [near(t) for t in (5.2, 6.8, 14.4)], 15.65, 1.05, 1.85, (0,) if s < 0 else (2,))
            continue
        c = w.length/2
        for s in (-1, 1):
            w.box(c+s*8.65, -3, 1.95, .7, 19.4, stone, .08)
            m.beam(pt(far+.4, s*10.1, eave-.4), pt(far+.4, 0, RIDGE), .32, patina, 4)
        w.box(c, 15.2, 19.3, .75, .34, pale, .1)
        # The chancel gable is blank. The transepts have three tall windows
        # beneath blind clerestory arches.
        if dx:
            windows(w, [c-4, c, c+4], 9.6, 1.9, 4.6, (1,) if dx < 0 else (0,))
            for s in (-5, -.8, .8, 5):
                w.arch(c+s, 15.75, 1, 1.9, "74392f", .1, 8 if m.detail else 3)
        if dx < 0:
            w.box(c, -3, 4.2, .9, 7.4, stone, .2)
            w.arch(c, .4, 2, 3.2, door, .72, 8 if m.detail else 4)
        cross(m, *pt(far+.1, 0, 0)[:2], RIDGE-.1, 1.9, patina, bool(dx))


def chapel(m, outer, inner, near, far, eave, lights):
    """A low corner chapel leaning on two high walls. Its free end is hipped."""
    x0, x1 = sorted((outer, inner))
    y0, y1 = sorted((near, far))
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.prism(ring, -3, eave, red, False)
    o = .4 if outer > inner else -.4
    e = .4 if far > near else -.4
    hip = far-(5.8 if far > near else -5.8)
    corner, end = (outer+o, far+e, eave), (inner, far+e, eave)
    p, q = (inner, hip, eave+3), (inner, near, eave+3)
    up(m, seam, (outer+o, near, eave), corner, p, q)
    up(m, seam, corner, end, p)
    m.rail([(outer+o, near, eave-.12), (*corner[:2], eave-.12), (*end[:2], eave-.12)], .3, patina, 4)
    if m.detail:
        m.beam(corner, p, .1, patina, 4)
    walls = m.walls(ring)
    end_wall = walls[0 if far < near else 2]
    side = walls[3 if outer < inner else 1]
    c = end_wall.length/2
    end_wall.panel(c, 8.95, end_wall.length, .26, pale, .07)
    windows(end_wall, [c-3, c, c+3], 9.25, 1.85, 2.65, lights)
    windows(side, [side.length*t for t in (.2, .4, .6, .8)], 8.4, 1.25, 3.2, lights)


def stone_wing(m, ring, tower, chapel_wall, passage, square, light):
    """The low sandstone chapels beside the front, with canted corners."""
    m.prism(ring, -3, 8.3, stone, flat)
    m.edge(ring, 7.35, .2, pale, 4)
    m.edge(ring, 8.3, .16, pale, 4)
    m.edge(ring, 2.2, .16, pale, 4)
    m.column(*tower, 8.05, 2.75, 1.75, metal("8b9294"), 8, 0, False, pi/8)
    cross(m, *tower, 9.7, 1.05, patina)
    walls = m.walls(ring)
    w = walls[chapel_wall]
    if m.detail:
        w.arch(w.length/2, 3, 2.9, 3.9, pale, .04, 10)
    windows(w, [w.length/2+k*.86 for k in (-1, 0, 1)], 3.2, .62, 2.7, (light,))
    w = walls[passage]
    for k in range(4):
        x = w.length/2+(k-1.5)*.8
        if square:
            w.panel(x, 3.2, .55, 2.2, dark, .1)
        else:
            w.arch(x, 3.2, .55, 2.4, dark, .1, 8 if m.detail else 3)


def crossing(m):
    # Squinches turn the square crossing into the octagonal drum.
    k, t = 10, 17.4
    body = [(X+x, Y+y) for x, y in ((k, k-t+k), (k, t-k), (t-k, k), (k-t, k),
                                   (-k, t-k), (-k, k-t), (k-t, -k), (t-k, -k))]
    body[0] = (X+k, Y+k-t)
    m.prism(body, 14, 24.3, red, False)
    m.edge(body, 24.3, .3, terra, 4)
    base = octagon(9.95)
    lower = body[1:]+body[:1]
    m.sides(lower, 24.4, [base[(i)] for i in range(8)], 26.7, shingle("a75f4a"))
    m.prism(base, 26.4, 28.3, terra)
    m.edge(base, 28.3, .24, terra, 4)
    drum = octagon(9.3)
    m.prism(drum, 28.2, 38.2, red, False)
    for i, w in enumerate(m.walls(drum)):
        c = w.length/2
        w.panel(c, 35.8, w.length, 1.3, terra, .05)
        for j, s in enumerate((-1.75, 0, 1.75)):
            if m.detail:
                w.arch(c+s, 29.5, 1.72, 5.85, terra, .07, 10)
            w.arch(c+s, 29.65, 1.2, 5.4, glow if (3*i+j) % 7 in (0, 3) else dark,
                   .13, 8 if m.detail else 4)
            if m.detail:
                for z in (31.2, 32.9):
                    w.panel(c+s, z, 1.2, .07, terra, .16)
        if m.detail:
            for s in (-.875, .875):
                m.column(*w.xy(c+s, .25), 29.6, .16, 4.75, terra, 6, cap=False)
        # Twin columns at each corner carry a broken entablature.
        for s in (.62, w.length-.62):
            m.column(*w.xy(s, .42), 28.5, .37, 8, terra, 8 if m.detail else 4, .33, cap=False)
            w.box(s, 28.2, 1.1, .95, .65, terra, .35)
            w.box(s, 36.3, 1.2, 1.1, 1.95, terra, .38)
    m.prism(octagon(9.6), 37.3, 37.9, terra, False)
    m.prism(octagon(9.9), 37.9, 38.7, terra)
    m.edge(octagon(10), 38.6, .2, terra, 4)


def copper_dome(m):
    """Eight broad gores soften the octagon into a nearly round outline."""
    n, rows = (48, 12) if m.detail else (24, 7)
    z, rise, r = 38.6, 11.4, 9.75

    def point(a, t, out=0):
        turn = (a+pi/8) % (pi/4)-pi/8
        q = r*(.55+.45/cos(turn))*cos(t)+out*cos(t)
        return X+q*cos(a), Y+q*sin(a), z+rise*sin(t)+out*sin(t)
    top = pi/2*.89
    for j in range(rows):
        t, u = top*j/rows, top*(j+1)/rows
        for i in range(n):
            a, b = tau*i/n, tau*(i+1)/n
            m.quad(point(a, t), point(b, t), point(b, u), point(a, u), dome)
    for i in range(8):
        a = pi/8+i*pi/4
        for j in range(rows):
            t, u = top*j/rows, top*(j+1)/rows
            e = .035
            m.quad(point(a-e, t, .13), point(a+e, t, .13), point(a+e, u, .13), point(a-e, u, .13), rib)
    if m.detail:
        # Narrow standing seams follow the gore edges, thinning toward the crown.
        for i in range(n):
            if i % 6 == 3:
                continue
            a, e = tau*i/n, .0065
            for j in range(rows if i % 2 == 0 else rows-3):
                t, u = top*j/rows, top*(j+1)/rows
                m.quad(point(a-e, t, .06), point(a+e, t, .06), point(a+e, u, .06), point(a-e, u, .06), rib)


def lantern(m):
    n = 8
    p = pi/8
    m.column(X, Y, 49.6, 2.5, 1.3, patina, n, 2.05, phase=p)
    m.column(X, Y, 50.9, 1.4, 4.4, glass("35564f"), n, cap=False, phase=p)
    for x, y in circle(X, Y, 1.65, n, p):
        m.column(x, y, 50.9, .28, 4.4, patina, 6 if m.detail else 4, .24, cap=False)
    m.column(X, Y, 55.1, 2.05, .3, patina, n, 2.3, phase=p)
    m.column(X, Y, 55.4, 2.3, .3, patina, n, phase=p)
    m.dome(X, Y, 55.7, 1.8, 1.9, patina, 16 if m.detail else 8, 5 if m.detail else 3)
    if m.detail:
        for x, y in circle(X, Y, 2, n, p):
            m.column(x, y, 55.7, .2, .75, patina, 5, .06)
    m.column(X, Y, 57.5, .32, .55, patina, 6)
    cross(m, X, Y, 57.96, 3, patina)


def parish_house(m):
    """The rectory, arcaded link and low service roofs east of the church."""
    dim = [dark, dark, dark, glow, dark, dark, dark]
    m.prism([(10.9, 14), (18.6, 14), (18.5, 19.2), (10.9, 20.4)], -3, 3.2, red, flat)
    m.prism(rectangle(14.75, 4.3, 7.7, 19.4), -3, 5, red, False)
    for s in (-1, 1):
        up(m, slate, (14.75+s*4, -5.5, 4.9), (14.75+s*4, 14.2, 4.9), (14.75, 14.2, 8), (14.75, -5.5, 8))
    m.tri((18.6, 14, 5), (10.9, 14, 5), (14.75, 14, 7.95), red)
    m.tri((10.9, -5.4, 5), (18.6, -5.4, 5), (14.75, -5.4, 7.95), red)
    # A three-stage octagonal smokestack stands over the rear alley.
    for z, r, h in ((-3, 1.5, 12), (9, 1.28, 9), (18, 1.08, 6)):
        m.column(15.9, 17.7, z, r, h, red, 8, phase=pi/8)
        m.column(15.9, 17.7, z+h-.35, r+.17, .5, terra, 8, phase=pi/8)
    m.column(15.9, 17.7, 24.15, .75, .06, "35302d", 8, phase=pi/8)
    link = [(10.8, -19.5), (16.9, -19.5), (16.9, -5.2), (10.8, -5.2)]
    m.prism(link, -3, 7.8, red, "b3a08c")
    w = m.walls(link)[0]
    c = w.length/2
    w.box(c, 2.5, w.length, .55, .3, pale, .25)
    w.box(c, 6.5, w.length, .55, .35, pale, .25)
    w.panel(c, 0, 4.6, 2.3, "38332f", .06)
    windows(w, [c-1.45, c+1.45], 2.9, 1.5, 3.1, (1,))
    for s in (.4, c, w.length-.4):
        m.column(*w.xy(s, .4), 2.8, .24, 3.7, "ddd3c2", 8 if m.detail else 4, .2, cap=False)
    for y in (-7, -9.6):
        m.box(12.8, y, 7.8, 1.7, 1.7, 1.2, metal("a5a9a7"))
    x, y, a, b = 23.05, -16.6, 12.2, 18.3
    bays(m, (x, y, a, b), 1.2, 13.4, red, pale, dim, floors=3, bay=3.9, width=.36,
         sides=[0, 1, 2, 3], cap=flat)
    eave, inner = rectangle(x, y, a+1.1, b+1.1), rectangle(x, y, a-2.6, b-2.6)
    m.prism(eave, 13.2, 13.45, terra, False, bottom=True)
    m.sides(eave, 13.45, inner, 14.35, patina)
    m.cap(inner, 14.35, "dcdad2")
    m.box(x+.4, y+1.3, 14.35, 3.4, 3.8, 1.7, "8b8781")
    m.box(x-1.8, y-3.4, 14.35, 1.7, 2, 1.1, metal("a5a9a7"))
    m.box(x+5.5, y+5.8, 13.4, .9, 2.1, 2.8, red)
    # The rectory porch faces the avenue.
    f = m.wall((x-a/2, y-b/2), (x+a/2, y-b/2))
    c = f.length/2
    f.box(c, -3, 3.7, 1.7, 4.1, stone, .85)
    f.box(c, 5, 3.7, 1.7, .5, stone, .85)
    for s in (-1.4, 1.4):
        m.column(*f.xy(c+s, 1.3), 1.1, .27, 3.9, pale, 8 if m.detail else 4, cap=False)


def garden(m):
    """Raised lawns behind low brick walls frame the granite steps."""
    for ring, trees in (([(-28.7, -26), (-27.7, -31.4), (-20.7, -31.4), (-20.7, -24.6)], (-25.6, -22.3)),
                        ([(2.2, -24.5), (2.2, -31.4), (10.7, -31.4), (11.2, -26.2)], (3.7, 6.4))):
        m.prism(ring, -3, .85, brick("9c5745"), "7f9f5b")
        for x in trees:
            m.column(x, -27.5, .8, .95, 3, "4d7446", 8 if m.detail else 5, 0, False)


def build(m):
    garden(m)
    cross_arms(m)
    west_front(m)
    chapel(m, -29.1, -18.8, -5.3, -20.4, 12.6, (1,))
    chapel(m, 10.9, .3, -5.3, -20.3, 12.6, (0,))
    chapel(m, -29.1, -18.8, 14.3, 26.2, 11.8, (2,))
    # The northeast corner has a flat service roof and two red cooling units.
    m.prism([(.3, 14.2), (10.9, 14.2), (10.9, 21.1), (.3, 21.1)], -3, 11, red, flat)
    for x in (4.3, 7.6):
        m.box(x, 17.7, 11, 2.6, 4.6, 2, "a65541")
        if m.detail:
            for y in (16.6, 18.8):
                m.column(x, y, 13, .8, .25, "704238", 10)
    stone_wing(m, [(-29.46, -20.2), (-29.46, -24.68), (-28.17, -25.81), (-24.26, -25.81),
                   (-23.05, -24.47), (-19.2, -24.47), (-19.2, -20.2)], (-26.2, -22.9), 2, 4, True, 1)
    stone_wing(m, [(.7, -20.2), (.7, -24.38), (4.89, -24.38), (6.37, -26.1), (10.27, -26.09),
                   (11.54, -24.76), (11.55, -20.2)], (8.4, -23), 3, 1, False, 0)
    crossing(m)
    copper_dome(m)
    lantern(m)
    parish_house(m)
