"""Thian Hock Keng, 158 Telok Ayer Street, Singapore.

Three halls on one axis with long side halls. +X follows the street to the
north-northeast and +Y runs into the temple. The two octagonal pagodas next
door are separate buildings and are left out.
"""
from math import cos, pi, sin, tau
from art import ashlar, brass, ceramic, glass, lit, metal, pavers, warm

PLACE = dict(name="Thian Hock Keng", at=[103.847528, 1.281056], angle=59.6,
             group="attraction", view=[0, 2, 3, 19.75, 55, -8], detail=75,
             replace=[[-20.5, -16.6, 20.5, 25.4]],
             lot=dict(ground=[-21.3, -18.4, 21.3, 26.3], surface="plaza"))

BED, RIB = "a27c56", ceramic("6d8d68")
FAR = "8a7f5a"            # bed and glazed ribs seen together
RIDGE, TRIM = "56636b", "c3c9c4"
TIMBER, DARK = "5b2a27", "382321"
CORAL, PLASTER = "c9694a", "dbe0dc"
GRANITE, STEP = ashlar("a69c8e"), ashlar("b8afa1")
GOLD = brass("cfa24a")
IRON = metal("3c756a")
TILE, LANE = pavers("d2b3a3"), pavers("b98f80")
FLOOR = pavers("8f6256")
JADE = "648f80"
LANTERN = lit("e2402f")


class Roof:
    """A sagging gable roof with a swallowtail ridge. The ridge follows X, or Y if turned."""

    def __init__(self, m, x, y, length, depth, eave, ridge, lift=.7, turn=False):
        self.m, self.x, self.y, self.turn = m, x, y, turn
        self.l, self.d, self.eave, self.ridge, self.lift = length/2, depth/2, eave, ridge, lift

    def at(self, u, v, up=0, grow=0):
        s = 1-abs(v)
        a, b = u*(self.l+grow), v*self.d
        z = self.eave+(self.ridge-self.eave)*(.6*s+.4*s*s)+self.lift*abs(u)**2.6*(.35+.65*s)
        if self.turn:
            a, b = -b, a
        return (self.x+a, self.y+b, z+up)

    def draw(self, gable=CORAL, inset=.7, spacing=.58, tails=True, nu=8):
        m = self.m
        nu = nu if m.detail else max(2, nu//2)
        rows = (0, .45, 1) if m.detail else (0, .5, 1)
        us = [-1+2*i/nu for i in range(nu+1)]
        for side in (-1, 1):
            for a, b in zip(us, us[1:]):
                for v, w in zip(rows, rows[1:]):
                    q = [self.at(a, side*w), self.at(b, side*w), self.at(b, side*v), self.at(a, side*v)]
                    m.quad(*(q if side < 0 else q[::-1]), BED if m.detail else FAR)
                # A dark board closes the eave.
                q = [self.at(a, side, -.3), self.at(b, side, -.3), self.at(b, side), self.at(a, side)]
                m.quad(*(q if side < 0 else q[::-1]), TIMBER)
            if m.detail:
                n = round(2*self.l/spacing)
                half = .125/self.l
                for i in range(n):
                    u = -1+2*(i+.5)/n
                    for v, w in zip(rows, rows[1:]):
                        lo = [self.at(u+k, side*w, up) for k, up in ((-half, .02), (0, .15), (half, .02))]
                        hi = [self.at(u+k, side*v, up) for k, up in ((-half, .02), (0, .15), (half, .02))]
                        for k in (0, 1):
                            q = [lo[k], lo[k+1], hi[k+1], hi[k]]
                            m.quad(*(q if side < 0 else q[::-1]), RIB)
                # Underside of the overhang. It stops short of the sag in the slope.
                for a, b in zip(us[::2], us[2::2]):
                    q = [self.at(a, side, -.3), self.at(a, side*.45, -.45), self.at(b, side*.45, -.45), self.at(b, side, -.3)]
                    m.quad(*(q if side < 0 else q[::-1]), DARK)
        for end in (-1, 1):
            u = end*(1-inset/self.l)
            tri = [self.at(u, -.93, -.22), self.at(u, .93, -.22), self.at(u, .45, -.17),
                   self.at(u, 0, -.17), self.at(u, -.45, -.17)]
            if end < 0:
                tri = tri[::-1]
            for i in range(1, 4):
                m.tri(tri[0], tri[i], tri[i+1], gable)
            # Raking bands carry the grey ridge down the verge.
            for side in (-1, 1):
                for v, w in zip(rows, rows[1:]):
                    a = [self.at(end, side*w, .02), self.at(end, side*v, .02)]
                    m.beam((a[0][0], a[0][1], a[0][2]+.1), (a[1][0], a[1][1], a[1][2]+.1), .2, RIDGE, 4)
        self.crest(us, tails)

    def crest(self, us, tails):
        m = self.m
        h = .55 if tails else .3
        dx, dy = (.16, 0) if self.turn else (0, .16)

        def rib(p, q, z0, z1, tint, wide=1, taper=1):
            a = [(p[0]-dx*wide, p[1]-dy*wide), (p[0]+dx*wide, p[1]+dy*wide)]
            b = [(q[0]-dx*taper, q[1]-dy*taper), (q[0]+dx*taper, q[1]+dy*taper)]
            m.quad((*a[0], p[2]+z0), (*b[0], q[2]+z0), (*b[0], q[2]+z1), (*a[0], p[2]+z1), tint)
            m.quad((*b[1], q[2]+z0), (*a[1], p[2]+z0), (*a[1], p[2]+z1), (*b[1], q[2]+z1), tint)
            m.quad((*a[0], p[2]+z1), (*b[0], q[2]+z1), (*b[1], q[2]+z1), (*a[1], p[2]+z1), RIDGE)
        for a, b in zip(us, us[1:]):
            p, q = self.at(a, 0), self.at(b, 0)
            if self.turn:
                p, q = q, p
            rib(p, q, -.1, h, RIDGE)
            if m.detail and tails:
                rib(p, q, .16, .4, TRIM, 1.15, 1.15)
        if tails:
            # The upswept tail thins toward a point beyond the gable.
            for end in (-1, 1):
                p, q = self.at(end, 0, h*.45), self.at(end, 0, h*.45+.95, 1.15)
                m.beam(p, q, .3, RIDGE, 4, .05)


def dragon(m, x, y, z, face, size=1):
    """An original S-shaped finial, reduced to a coil, neck, head and tail."""
    path = [(-.95, .5), (-.55, .12), (.1, .2), (.42, .62), (.1, 1.05), (.12, 1.45), (.5, 1.62)]
    pts = [(x+face*a*size, y, z+b*size) for a, b in path]
    if not m.detail:
        pts = [pts[0], pts[2], pts[4], pts[6]]
    for p, q in zip(pts, pts[1:]):
        m.beam(p, q, .19*size, JADE, 5 if m.detail else 4, .19*size)
    if m.detail:
        for a, b, c, d in ((-.95, .5, -1.25, .95), (.1, 1.05, -.3, 1.2), (.42, .62, .8, .6), (.5, 1.62, .9, 1.5)):
            m.beam((x+face*a*size, y, z+b*size), (x+face*c*size, y, z+d*size), .09*size, TRIM, 3, .03)


def pearl(m, x, y, z):
    ring = [(x+.42*cos(tau*i/10), z+.42*sin(tau*i/10)) for i in range(10)]
    for side in (-1, 1):
        q = [(a, y+side*.1, b) for a, b in ring]
        if side > 0:
            q = q[::-1]
        for i in range(1, 9):
            m.tri(q[0], q[i], q[i+1], GOLD)


def lantern(m, x, y, z, r=.32):
    m.lathe(x, y, [(r*.45, z), (r, z+r*.7), (r*.45, z+r*1.4)], LANTERN, 8 if m.detail else 5)


def entrance(m):
    m.box(0, -11.7, 0, 19.8, 9.8, .42, STEP, top=FLOOR, bottom=False)
    # The porch is recessed behind four granite columns.
    wall = m.wall((-9.5, -13.6), (9.5, -13.6))
    m.box(0, -13.5, .42, 19, .22, 3.75, GRANITE, top=False, bottom=False)
    m.box(0, -7.7, .42, 19, .22, 3.75, TIMBER, top=False, bottom=False)
    for side in (-1, 1):
        m.box(side*9.45, -10.7, .42, .4, 6.1, 4, CORAL, top=False, bottom=False)
        m.box(side*9.6, -16.1, .42, .55, .7, 3.6, GRANITE, bottom=False)
        m.column(side*4.2, -16, .42, .27, 3.6, ashlar("b3aa9b"), 8 if m.detail else 5)
        if m.detail:
            # Carved relief winds round the column.
            coil = [(side*4.2+.29*cos(side*i*1.25), -16+.29*sin(side*i*1.25), .75+i*.29) for i in range(11)]
            m.rail(coil, .085, ashlar("cbc1b0"), 3)
            m.box(side*4.2, -16, .42, .75, .75, .25, STEP, bottom=False)
    for s, w, tint in ((9.5, 1.7, GOLD), (7.15, 1.05, TIMBER), (11.85, 1.05, TIMBER),
                       (3, 1.35, DARK), (16, 1.35, DARK)):
        wall.panel(s, .5, w, 2.75, tint, .06)
        if m.detail:
            wall.panel(s, .5, .07, 2.75, DARK, .09)
            wall.panel(s, 3.25, w+.35, .22, TIMBER, .1)
            for t in (-1, 1):
                wall.panel(s+t*(w/2+.1), .5, .18, 2.75, TIMBER, .1)
    for s in (1.05, 4.95, 14.05, 17.95):
        ring = [wall.pt(s+.62*cos(tau*i/12), 2.25+.62*sin(tau*i/12), .07) for i in range(12)]
        for i in range(1, 11):
            m.tri(ring[0], ring[i], ring[i+1], DARK)
        if m.detail:
            for t in (-.3, 0, .3):
                wall.panel(s+t, 1.73, .06, 1.04, GRANITE, .1)
                wall.panel(s, 2.22+t, 1.04, .06, GRANITE, .1)
    # Gilded brackets under the eave.
    m.box(0, -15.95, 3.75, 19.2, .24, .33, GOLD, bottom=True)
    if m.detail:
        for x in (-9.5, -7, -4.2, -1.9, 1.9, 4.2, 7, 9.5):
            m.box(x, -16.15, 3.35, .24, .5, .45, GOLD)
            m.box(x, -16.25, 4.05, .6, .7, .28, GOLD)
        for a, b in ((-9.3, -4.55), (-3.85, -.95), (.95, 3.85), (4.55, 9.3)):
            for z in (.72, 1.45):
                m.box((a+b)/2, -16.05, z, b-a, .06, .07, IRON)
            n = round((b-a)/.36)
            for i in range(n+1):
                m.wire((a+(b-a)*i/n, -16.05, .42), (a+(b-a)*i/n, -16.05, 1.72), .025, IRON)
        for x, w in ((0, 3.4), (-6.8, 2.4), (6.8, 2.4)):
            m.box(x, -16.95, 0, w, .7, .22, STEP, bottom=False)
    for x in (-2.7, 2.7):
        lantern(m, x, -15.4, 2.95, .42)
    for side in (-1, 1):
        r = Roof(m, side*7.25, -11.9, 6.6, 10.6, 4.25, 6.75, .75)
        r.draw(inset=.55, nu=6)
        dragon(m, side*9.2, -11.9, 7.5, -side, .8)
    r = Roof(m, 0, -11.9, 8.9, 10.9, 4.6, 7.55, .9)
    r.draw(inset=.35)
    for side in (-1, 1):
        dragon(m, side*3.1, -11.9, 8.25, -side)
    pearl(m, 0, -11.9, 8.4)
    m.light(0, -15.6, 2.9, 7, "ffb060")
    for x in (-6.8, 6.8):
        m.light(x, -15.6, 2.7, 5, "ffb060")


def skirt(m, x, y, w, d, w2, d2, z, top, lift):
    """Lower hipped tier with raised corners."""
    n = 6 if m.detail else 4
    for (ax, ay), (bx, by) in (((-1, -1), (1, -1)), ((1, -1), (1, 1)), ((1, 1), (-1, 1)), ((-1, 1), (-1, -1))):
        def p(t, s, up=0):
            u, v = ax+(bx-ax)*t, ay+(by-ay)*t
            e = abs(2*t-1)**3*lift*(1-s)
            k = .7*s+.3*s*s
            return (x+u*(w+(w2-w)*s)/2, y+v*(d+(d2-d)*s)/2, z+(top-z)*k+e+up)
        for i in range(n):
            a, b = i/n, (i+1)/n
            m.quad(p(a, 0), p(b, 0), p(b, 1), p(a, 1), BED if m.detail else FAR)
            m.quad(p(a, 0, -.28), p(b, 0, -.28), p(b, 0), p(a, 0), TIMBER)
            if m.detail:
                m.quad(p(b, 0, -.28), p(a, 0, -.28), p(a, 1, -.4), p(b, 1, -.4), DARK)
        if m.detail:
            count = round((w if ay == by else d)/.62)
            for i in range(count):
                t, h = (i+.5)/count, .12/(w if ay == by else d)
                m.quad(p(t-h, 0, .02), p(t, 0, .15), p(t, 1, .15), p(t-h, 1, .02), RIB)
                m.quad(p(t, 0, .15), p(t+h, 0, .02), p(t+h, 1, .02), p(t, 1, .15), RIB)
        q = p(0, 0, .1)
        m.beam(p(0, 1, .1), q, .2, RIDGE, 4)
        m.beam(q, (q[0]+ax*.6, q[1]+ay*.6, q[2]+.65), .18, RIDGE, 4, .05)


def main_hall(m):
    y = 7.4
    m.box(0, y, 0, 18, 14, .6, STEP, top=FLOOR, bottom=False)
    m.box(0, .15, 0, 6, .7, .3, STEP, bottom=False)
    # The front is open. Its sanctuary is a dark room behind gilded altars.
    m.box(0, 10.2, .6, 16.4, 7, 4.4, CORAL, top=False, bottom=False)
    front = m.wall((-8.2, 6.7), (8.2, 6.7))
    front.panel(8.2, .6, 16, 4, DARK, .04)
    for s, w in ((8.2, 3.2), (3.1, 2.2), (13.3, 2.2)):
        front.panel(s, .8, w, 2.5, GOLD, .1)
        front.panel(s, 1.35, w*.52, 1.25, warm("6d3522"), .16)
        if m.detail:
            front.box(s, .6, w*.8, .8, .95, TIMBER, .6, GOLD)
    for x in (-8, -4.6, -2.3, 2.3, 4.6, 8):
        m.column(x, 1.5, .6, .23, 4.1, GRANITE if abs(x) < 3 else TIMBER, 8 if m.detail else 4)
        if m.detail:
            m.box(x, 1.3, 4.1, .55, .65, .5, GOLD)
    m.box(0, 1.5, 4.35, 17, .28, .4, GOLD, bottom=True)
    for side in (-1, 1):
        # Lattice bays along the lanes.
        for j in range(4):
            yy = 2.3+j*1.25
            m.box(side*8.15, yy, .6, .16, .2 if j else .3, 4.2, TIMBER, bottom=False)
        if m.detail:
            m.box(side*8.15, 4.2, .6, .1, 4.2, .85, TIMBER)
        lantern(m, side*3.5, 1.1, 3.2, .34)
    skirt(m, 0, y, 19.4, 15.2, 14.8, 9.8, 4.85, 6.6, .75)
    m.box(0, y, 6.2, 14.4, 9.2, .95, TIMBER, top=False, bottom=False)
    r = Roof(m, 0, y, 16.2, 11, 6.95, 9.75, 1.05)
    r.draw(inset=.7, nu=10)
    for side in (-1, 1):
        dragon(m, side*5.2, y, 10.62, -side, 1.1)
    pearl(m, 0, y, 10.65)
    m.light(0, 3.4, 2.8, 6, "ffae5c")


def rear_hall(m):
    m.box(0, 21.3, 0, 19, 7.4, .5, STEP, top=FLOOR, bottom=False)
    m.box(0, 22.7, .5, 18.4, 4.4, 3.7, CORAL, top=False, bottom=False)
    front = m.wall((-9.2, 20.5), (9.2, 20.5))
    for s in (3.1, 9.2, 15.3):
        front.panel(s, .5, 4.6, 3.1, DARK, .05)
        front.panel(s, 1.1, 1.7, 1.5, GOLD if s != 9.2 else warm("8a4a2a"), .1)
    for x in (-9, -6, -3, 3, 6, 9):
        m.box(x, 18.4, .5, .3, .3, 3.5, TIMBER, bottom=False)
    for side in (-1, 1):
        Roof(m, side*7.2, 21.4, 5.8, 8, 4.1, 6.2, .5).draw(inset=.4, nu=6)
    Roof(m, 0, 21.4, 9, 8.2, 4.4, 6.9, .7).draw(inset=.35, nu=6)
    m.light(0, 18.9, 2.5, 4, "ffae5c")


def side_hall(m, side):
    x, y, length = side*17.6, 5.7, 38.6
    m.box(side*17.35, y, 0, 5.5, length, .35, STEP, top=FLOOR, bottom=False)
    m.box(side*19.95, y, .35, .3, length-.4, 3.4, CORAL, top=False, bottom=False)
    for end in (-1, 1):
        m.box(side*17.75, y+end*(length/2-.35), .35, 4.6, .35, 3.3, CORAL, top=False, bottom=False)
    # The side that faces the lane alternates plaster rooms and open altar bays.
    if side < 0:
        lane = m.wall((15.8*side, y-length/2+.4), (15.8*side, y+length/2-.4))
    else:
        lane = m.wall((15.8*side, y+length/2-.4), (15.8*side, y-length/2+.4))
    bays = 9
    step = lane.length/bays
    m.box(side*16, y, .35, .3, length-.8, 3.3, CORAL, top=False, bottom=False)
    for i in range(bays):
        s = (i+.5)*step
        k = i if side < 0 else bays-1-i
        if k % 3 == 1:
            lane.panel(s, .4, step-.5, 2.85, DARK, .1)
            lane.panel(s, 1, 1.15, 1.25, warm("7b4227") if k == 4 else GOLD, .16)
            if m.detail:
                for t in range(-4, 5):
                    lane.panel(s+t*.4, .4, .08, 1.05, TIMBER, .3)
                lane.panel(s, 1.35, step-.5, .1, TIMBER, .32)
        else:
            lane.panel(s, .4, 1.25, 2.45, TIMBER, .1)
            if m.detail:
                lane.panel(s, .5, .06, 2.3, GOLD, .13)
                for t in (-1.4, 1.4):
                    lane.panel(s+t, 1.45, .75, 1.1, glass("39443f"), .1)
        if m.detail:
            lane.box(s-step/2, .35, .24, .24, 3.35, TIMBER, .55)
    if m.detail:
        for i in (1, 4, 7):
            lantern(m, side*15.1, y-length/2+.4+(i+.5)*step, 2.75, .25)
    Roof(m, x, y, length+.4, 5.9, 3.65, 5.5, .22, True).draw(inset=.35, spacing=.66, tails=False, nu=6)
    m.light(side*14.7, y, 2.6, 4, "ffb468")


def front_wall(m, side):
    """Pale panels and a small roofed gate on each side of the entrance hall."""
    def box(a, b, z, h, tint, d=.4, y=-15.4, top=None):
        m.box(side*(a+b)/2, y, z, b-a, d, h, tint, top=top, bottom=False)
    for a, b in ((9.9, 12), (15.4, 20.1)):
        box(a, b, 0, 2.95, PLASTER)
        box(a, b, 0, .35, GRANITE, .5)
        box(a, b, .35, .65, ceramic("8b4540"), .46)
        box(a, b, 2.95, .28, RIDGE, .62)
        if m.detail:
            box(a, b, 1, .18, ceramic("5c8f6a"), .5)
            box(a+.3, b-.3, 1.4, 1.3, "c9d2d1", .47)
    for c in (12.05, 15.35):
        box(c-.2, c+.2, 0, 3.4, "4b5558", .7)
    # Two pale leaves flank the opening. The sign stays blank.
    for a, b in ((12.25, 12.85), (14.55, 15.15)):
        box(a, b, 0, 2.6, "c4cbc6", .2)
    box(12.25, 15.15, 2.6, .7, "d3bd7c", .3)
    Roof(m, side*13.7, -15.2, 4.5, 2.7, 3.35, 4.4, .4).draw(gable=PLASTER, inset=.25, spacing=.5, nu=4)
    m.light(side*13.7, -14.6, 2.3, 2.4, "ffb468")


def burner(m, x, y, k=1):
    bronze = metal("5d6357")
    m.column(x, y, .06, .8*k, .2, STEP, 8)
    m.lathe(x, y, [(.4*k, .26), (.75*k, .75*k), (.6*k, 1.15*k)], bronze, 8 if m.detail else 5)
    for a in range(4):
        t = pi/4+a*pi/2
        m.box(x+.5*k*cos(t), y+.5*k*sin(t), 1.1*k, .1, .1, 1.45*k, DARK)
    for z, r in ((2.5*k, 1.15*k), (3.1*k, .75*k)):
        m.column(x, y, z, r, .5*k, ceramic("6c9a86"), 6, .18*k)
    if m.detail:
        m.column(x, y, 3.6*k, .1*k, .5*k, bronze, 5, 0)


def build(m):
    # Tiled courts and lanes, all below curb height.
    m.box(0, 4.6, 0, 40.4, 41, .11, LANE, bottom=False)
    m.box(0, -3.3, .1, 24, 6.4, .04, TILE, bottom=False)
    m.box(0, 16, .1, 18, 3.1, .04, TILE, bottom=False)
    entrance(m)
    main_hall(m)
    rear_hall(m)
    for side in (-1, 1):
        side_hall(m, side)
        front_wall(m, side)
        burner(m, side*12.2, -4.6, .8)
    burner(m, 0, -3.8)
