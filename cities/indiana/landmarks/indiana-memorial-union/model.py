"""Indiana Memorial Union, Bloomington. Original geometry from a 2 m lidar surface.

Masses are written in the survey frame: metres east and north of the pack
origin, with heights above a 230 m datum. S() moves them to the model anchor.
The ground falls about 8 m from south to north, so each front meets grade at
its own level and the walls continue below the lawn.
"""
from art import ashlar, glass, metal, shingle, standing_seam, warm
from details import flag

AX, AY, AZ = -140, 64, 8.05
FOOT = -2.5

PLACE = dict(name='Indiana Memorial Union', at=[-86.52361995, 39.16757648], angle=0,
             group="attraction", view=[2, -2, 12, 17.85, 55, 24], detail=60,
             anchor=[-51, 2, 47], replace=[])

STONE = ashlar("d9cdb2")
PALE = ashlar("e6dcc5")
TRIM = "ece3cf"
SLATE = shingle("83868a")
DARK = shingle("74736f")
FLAT = "8b8a86"
DECK = "b9ab98"
PANE = glass("3c4c59")
ROOM = warm("6b6656")
COPPER = standing_seam("7fa596")
STEEL = metal("8e979b")


def S(x, y, z):
    return x-AX, y-AY, z-AZ


# Survey ground above the 230 m datum, every 16 m east from x -252 and north from y -20.
GRADE = (
    (9.6, 10.1, 10.4, 10.7, 11.0, 11.5, 12.0, 12.0, 11.4, 11.0, 10.7, 9.9, 8.7, 8.1, 7.7, 7.5),
    (9.8, 10.0, 10.1, 10.1, 10.1, 10.8, 11.2, 11.0, 10.4, 10.1, 10.0, 9.3, 8.4, 7.7, 6.6, 6.0),
    (9.1, 9.3, 9.2, 9.3, 9.4, 10.0, 10.4, 10.2, 9.8, 9.6, 9.4, 9.0, 8.4, 7.5, 5.8, 4.7),
    (7.8, 8.1, 8.2, 8.3, 8.5, 8.7, 8.9, 8.9, 8.8, 8.9, 9.1, 9.0, 8.4, 7.1, 5.0, 3.1),
    (5.4, 6.4, 6.7, 7.3, 8.1, 8.2, 8.3, 8.4, 8.4, 8.5, 8.9, 8.2, 6.4, 5.5, 3.2, 1.2),
    (3.4, 4.9, 5.7, 6.0, 6.6, 7.1, 7.4, 8.2, 8.2, 8.4, 8.5, 6.7, 5.1, 4.6, 2.2, 0.8),
    (1.3, 2.1, 3.8, 5.0, 5.2, 5.5, 5.9, 6.4, 6.1, 6.2, 5.6, 3.5, 3.0, 2.6, 1.8, 1.5),
    (-0.5, -0.3, 0.6, 2.8, 3.5, 3.2, 2.9, 2.1, 1.4, 1.4, 1.6, 1.9, 1.9, 1.7, 1.7, 1.8),
    (-1.4, -1.3, -0.6, 0.8, 2.0, 1.6, 0.9, 0.8, 1.0, 1.1, 1.3, 1.6, 1.8, 1.7, 1.9, 1.9),
    (-1.2, -1.2, -1.3, -1.0, -0.7, -0.8, -0.9, -0.3, 1.1, 1.4, 1.5, 1.5, 1.8, 1.8, 1.8, 2.0),
)


def grade(x, y):
    u, v = (x+252)/16, (y+20)/16
    i, j = min(max(int(u), 0), 14), min(max(int(v), 0), 8)
    a, b = u-i, v-j
    return ((GRADE[j][i]*(1-a)+GRADE[j][i+1]*a)*(1-b)
            + (GRADE[j+1][i]*(1-a)+GRADE[j+1][i+1]*a)*b)


def solid(m, faces):
    """Convex solid. Every face is turned away from the common centre."""
    pts = [p for ring, _ in faces for p in ring]
    c = [sum(v)/len(pts) for v in zip(*pts)]
    for ring, paint in faces:
        a, b, d = ring[:3]
        u, v = [[q-p for p, q in zip(a, e)] for e in (b, d)]
        n = (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])
        if sum(k*(p-q) for k, p, q in zip(n, a, c)) < 0:
            ring = ring[::-1]
        for i in range(1, len(ring)-1):
            m.tri(S(*ring[0]), S(*ring[i]), S(*ring[i+1]), paint)


def block(m, x0, y0, x1, y1, z, base=FOOT, paint=STONE, cap=FLAT, rim=.55):
    """Flat roof with a raised stone parapet on the outside edge."""
    cx, cy = (x0+x1)/2, (y0+y1)/2
    m.box(*S(cx, cy, base), x1-x0, y1-y0, z-base, paint, top=cap, bottom=False)
    if rim:
        t = .5
        for x, y, w, d in ((cx, y0+t/2-.08, x1-x0+.16, t), (cx, y1-t/2+.08, x1-x0+.16, t),
                           (x0+t/2-.08, cy, t, y1-y0-2*t+.16), (x1-t/2+.08, cy, t, y1-y0-2*t+.16)):
            m.box(*S(x, y, z-.25), w, d, rim+.25, PALE, bottom=False)


def gable(m, axis, a, b, lo, hi, eave, ridge, base=FOOT, roof=SLATE, mid=None, ends=(0, 0), over=.55):
    """Pitched volume from a to b along its axis. ends marks raised stone gables."""
    mid = (lo+hi)/2 if mid is None else mid

    def p(s, t, z):
        return (s, t, z) if axis == 'x' else (t, s, z)

    def prism(s0, s1, up, cap, spread=0):
        sec = [(lo-spread, base), (hi+spread, base), (hi+spread, eave+up),
               (mid, ridge+up), (lo-spread, eave+up)]
        f = [([p(s, *q) for q in sec], STONE) for s in (s0, s1)]
        for i, paint in ((1, STONE), (2, cap), (3, cap), (4, STONE)):
            u, v = sec[i], sec[(i+1) % 5]
            f.append(([p(s0, *u), p(s1, *u), p(s1, *v), p(s0, *v)], paint))
        solid(m, f)
    prism(a, b, 0, roof)
    for s, on, d in ((a, ends[0], 1), (b, ends[1], -1)):
        if on and (m.detail or hi-lo > 6):
            prism(s-.12*d, s+.62*d, over, TRIM, .12)


class Front:
    """Wall in the survey frame. Outward is to the right of a to b."""

    def __init__(self, m, a, b, proud=0):
        """proud clears the raised stone face on a gable end."""
        self.m = m
        w = m.wall(S(*a, 0)[:2], S(*b, 0)[:2])
        self.w = m.wall(w.xy(0, proud), w.xy(w.length, proud)) if proud else w
        self.length = self.w.length

    def pane(self, s, z, w, h, seed, lights=2, bars=1, out=.1):
        """Limestone surround with a leaded casement. Rooms stay the same at both scales."""
        room = ROOM if (seed*37+seed*seed*11) % 19 < 3 else PANE
        # Keep sills above the sloping lawn and leave out rooms below it.
        x, y = self.w.xy(s)
        sill = max(z, grade(x+AX, y+AY)+.55)
        h -= sill-z
        z = sill-AZ
        if h < .9:
            return
        if self.m.detail:
            self.w.panel(s, z-.2, w+.44, h+.42, TRIM, .045)
        self.w.panel(s, z, w, h, room, out)
        if self.m.detail:
            for i in range(1, lights):
                self.w.panel(s-w/2+w*i/lights, z, .13, h, TRIM, out+.045)
            if bars and h > 1.9:
                self.w.panel(s, z+h*.6, w, .1, TRIM, out+.05)

    def grid(self, z0, z1, floors, bays, w=1.9, h=1.75, seed=0, lights=2, margin=1.2, skip=()):
        rise = (z1-z0)/floors
        for j in range(floors):
            for i in range(bays):
                if (i, j) not in skip:
                    self.pane(margin+(self.length-2*margin)*(i+.5)/bays, z0+rise*j+(rise-h)*.45,
                              w, h, seed+i*5+j*13, lights)

    def band(self, z, h=.3, out=.1):
        self.w.panel(self.length/2, z-AZ, self.length, h, TRIM, out)

    def tall(self, s, z, w, h, seed, out=.12):
        """Pointed traceried opening, simplified to one arch and two mullions."""
        w0, zz, n = self.w, z-AZ, 6 if self.m.detail else 2
        room = ROOM if seed % 3 == 0 else PANE
        for grow, lift, paint, o in ((.3, .3, TRIM, out-.06), (0, 0, room, out)):
            if grow and not self.m.detail:
                continue
            r, spring = w/2+grow, zz+h-w*.85
            w0.panel(s, zz-grow, 2*r, spring-zz+grow, paint, o)
            tip = w*.85+lift
            for i in range(n):
                t, u = i/n, (i+1)/n
                x1, x2 = r*(1-t**1.8), r*(1-u**1.8)
                w0.model.quad(w0.pt(s-x1, spring+tip*t, o), w0.pt(s+x1, spring+tip*t, o),
                              w0.pt(s+x2, spring+tip*u, o), w0.pt(s-x2, spring+tip*u, o), paint)
        if self.m.detail:
            for d in (-w/6, w/6):
                w0.panel(s+d, zz, .12, h-w*.42, TRIM, out+.05)
            w0.panel(s, zz+h*.48, w, .13, TRIM, out+.055)


def dormer(m, axis, c, wall, inward, half, eave, ridge, base, roof=SLATE, seed=0, reach=6.5):
    """Wall dormer: a small gable flush with the facade and running into the main slope."""
    face = wall-inward*.14
    a, b = sorted((face, wall+inward*reach))
    gable(m, axis, a, b, c-half, c+half, eave, ridge, base, roof,
          ends=(inward > 0, inward < 0), over=.28)
    if axis == 'x':
        f = Front(m, *(((face, c+half), (face, c-half)) if inward > 0
                       else ((face, c-half), (face, c+half))))
    else:
        f = Front(m, *(((c-half, face), (c+half, face)) if inward > 0
                       else ((c+half, face), (c-half, face))))
    f.pane(half, eave-1, 1.45, 1.8, seed, out=.24)


def west_wing(m):
    # Terrace block toward the meadow, with a lower open deck on its north edge.
    block(m, -245, 79, -197, 98, 14.0)
    block(m, -245, 98, -197, 107, 9.5, cap=DECK, rim=.9)
    block(m, -238, 107, -228, 110, 12.7, rim=.3)
    block(m, -234, 87.5, -203, 97, 14.35, base=13.8, rim=.12, paint=FLAT)
    for a, b, top, bays, seed in (((-245, 98), (-245, 79), 13.3, 5, 2),
                                  ((-197, 80), (-197, 98), 13.3, 4, 4)):
        f = Front(m, a, b)
        f.grid(9.7 if seed == 4 else 1.4, top, 1 if seed == 4 else 3, bays, seed=seed)
    f = Front(m, (-197, 98), (-245, 98))
    f.grid(9.8, 13.6, 1, 11, 2.3, 2.5, 7, 3)
    f = Front(m, (-197, 107), (-228, 107))
    f.grid(1.4, 8.8, 2, 8, 2, 2.1, 9)
    f = Front(m, (-245, 107), (-245, 98))
    f.grid(1.2, 8.8, 2, 2, seed=3)
    Front(m, (-228, 110), (-238, 110)).pane(5, 2, 2.4, 3.2, 5, 3)
    # Cafe terrace between the west and central roofs, over the lower path.
    block(m, -197, 79, -183, 97, 9.7, cap=DECK, rim=.9)
    for i in range(6 if m.detail else 3):
        n = 6 if m.detail else 3
        m.box(*S(-190, 97.6+(i+.5)*7/n, FOOT), 5, 7/n, 9.2-5.6*(i+.5)/n-FOOT, PALE, bottom=False)
    # Pitched hall and its flat stone end.
    gable(m, 'x', -233, -199, 58, 78.5, 19.0, 27.3)
    block(m, -240.3, 57, -232, 79.5, 26.4, rim=1.6)
    gable(m, 'x', -245, -240, 59.5, 78, 15.8, 20.9, roof=DARK)
    f = Front(m, (-232, 58), (-200, 58))
    for i in range(6):
        s = 2.5+4.9*i
        f.tall(s+2, 9.2, 2.3, 7.4, i+1)
        m.box(*S(-232+s-.45, 57.55, FOOT), .85, 1.1, 18.1-FOOT, PALE, bottom=False)
    f.band(18.3, .35)
    f = Front(m, (-240.3, 57), (-232, 57))
    f.grid(7.2, 24.6, 5, 2, 1.5, 1.8, 3, margin=.8)
    f = Front(m, (-240.3, 79.5), (-240.3, 57))
    f.pane(11.2, 21.9, 1.5, 2.6, 4)
    f = Front(m, (-245, 78), (-245, 59.5))
    f.grid(6.2, 15.2, 2, 4, seed=5)
    f.pane(9.2, 16.2, 1.2, 2.2, 8, 1)


def tower(m):
    """Student tower. Raised corners, stepped north shoulders and rooftop masts."""
    x0, x1, y0, y1 = -200.2, -181.3, 56.4, 74.4
    cx, cy = (x0+x1)/2, (y0+y1)/2
    block(m, x0, y0, x1, y1, 43.0, rim=.7)
    block(m, x0+.7, 74.3, x1-.7, 76.6, 26.8, rim=.4)
    block(m, x0+1.4, 76.5, x1-1.4, 80, 23.1, rim=.4)
    c = 4.7
    for x in (x0+c/2-.18, x1-c/2+.18):
        for y in (y0+c/2-.18, y1-c/2+.18):
            m.box(*S(x, y, FOOT), c, c, 44.5-FOOT, STONE, top=PALE, bottom=False)
    for k, (a, b) in enumerate((((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)),
                                ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0)))):
        f = Front(m, a, b)
        mid = f.length/2
        low = (20.5, 29.4, 30.8, 29.4)[k]
        floors = round((38.2-low)/3.55)
        for j in range(floors):
            z = low+(38.2-low)*j/floors+.7
            for i, d in enumerate((-1.8, 1.8)):
                f.pane(mid+d, z, 1.7, 1.95, k*7+j*5+i)
            for i, s in enumerate((1.7, f.length-1.7)):
                f.pane(s, z, 1.25, 1.95, k*11+j*3+i+2, out=.29)
        # The upper stage has a close row of tall lights under a blank parapet.
        for i in range(4):
            f.pane(mid+(i-1.5)*1.75, 38.5, 1.15, 2.5, k*3+i+1, out=.1)
        for s in (1.7, f.length-1.7):
            f.pane(s, 38.6, .95, 2.3, 6+k, 1, out=.29)
        f.band(41.7, .25)
    # South porch: a deep pointed doorway above broad steps.
    f = Front(m, (x0, y0), (x1, y0))
    s = f.length/2
    f.w.box(s, FOOT-AZ, 8.4, 1, 20.4-FOOT, PALE, .4)
    f.tall(s, 8.9, 5.2, 9.2, 1, 1.0)
    f.w.panel(s, 8.9-AZ, 2.9, 3.4, "6b4933", 1.18)
    if m.detail:
        f.w.panel(s, 8.9-AZ, .12, 3.4, TRIM, 1.22)
        f.w.panel(s, 18.7-AZ, 6.6, 1.1, TRIM, .96)
    for i, u in enumerate((1.7, f.length-1.7)):
        for j in range(3):
            f.pane(u, 9.8+3.6*j, 1.25, 1.95, i*5+j*4+9, out=.29)
    n = 6 if m.detail else 3
    for i in range(n):
        m.box(*S(cx, y0-1-4*(i+.5)/n, 6), 12, 4/n, 2.8-1.7*(i+1)/n, "d2c9b8", bottom=False)
    m.light(*S(cx, y0-2.2, 13), 7, "ffd49a")
    # Penthouse, chimney, antenna and flag measured or compared at the roof.
    m.box(*S(-187.8, 69, 43), 5, 10.5, 4.6, STONE, top=False, bottom=False)
    top = [(-190.6, 63.5), (-185, 63.5), (-185, 74.3), (-190.6, 74.3)]
    solid(m, [([(*p, 47.6) for p in top], COPPER),
              *[([(*top[i], 47.6), (*top[(i+1) % 4], 47.6), (-187.8, 72 if i in (1, 2) else 66, 49.1),
                  (-187.8, 72 if i in (2, 3) else 66, 49.1)][:4], COPPER) for i in (1, 3)],
              ([(*top[0], 47.6), (*top[1], 47.6), (-187.8, 66, 49.1)], COPPER),
              ([(*top[2], 47.6), (*top[3], 47.6), (-187.8, 72, 49.1)], COPPER)])
    m.box(*S(-191.4, 62.2, 43), 1.4, 1.4, 5, STEEL, bottom=False)
    m.beam(S(-196, 70, 43), S(-196, 70, 50.6), .16, STEEL, 4)
    m.beam(S(-199, 70, 50.2), S(-193, 70, 50.2), .1, STEEL, 4)
    if m.detail:
        for i in range(5):
            u = -198.6+1.3*i
            m.beam(S(u, 69, 50.2), S(u, 71, 50.2), .045, STEEL, 3)
    flag(m, *S(-195, 57.8, 43), 8.7, 1.1)


def founders(m):
    """Original range, central entry and cross roofs east of the student tower."""
    block(m, -183, 78, -159.5, 94, 14.8, rim=.7)
    block(m, -160, 78, -150, 94, 17.6, rim=.6)
    gable(m, 'x', -182, -154.8, 59.3, 76, 21.3, 29.6, mid=67.6, ends=(0, 1))
    gable(m, 'y', 68, 83, -172.8, -162.6, 20.2, 25.9, roof=DARK, ends=(0, 1))
    gable(m, 'y', 58, 67, -170.8, -162.2, 22.2, 28.1, ends=(1, 0))
    block(m, -156.4, 66.4, -154, 69.8, 33.6, rim=.4)
    f = Front(m, (-181.3, 59.3), (-155, 59.3))
    for i, s in enumerate((2.3, 6, 9, 20.8, 24.3)):
        for j in range(4):
            f.pane(s, 8.6+3.2*j, 2, 1.95, i*5+j*9+3)
    f.band(20.6)
    f = Front(m, (-170.8, 58), (-162.2, 58), .13)
    for j in range(3):
        for i in (0, 1):
            f.pane(2.4+3.8*i, 8.6+3.5*j, 2.2, 2.1, j*5+i*3+11, 3)
    f.tall(4.3, 19.3, 2.6, 5, 3)
    if m.detail:
        for x in (-179.6, -176, -158.3):
            solid(m, [([(x+u, y, 22.9+(y-60.9)*1.0+o) for u, y, o in
                        ((-.8, 60.9, .1), (.8, 60.9, .1), (.8, 62.9, .1), (-.8, 62.9, .1))], COPPER),
                      ([(x+u, y, 22.7+(y-60.9)*1.0-.6) for u, y in
                        ((-.8, 60.9), (.8, 60.9), (.8, 62.9), (-.8, 62.9))], COPPER)])
    f = Front(m, (-150, 94), (-183, 94))
    f.grid(3.6, 14.1, 3, 8, 2.1, 2, 6, 3)
    # Link and south entry gable.
    gable(m, 'x', -156, -146, 59, 74.6, 16.1, 20.7, mid=66)
    f = Front(m, (-155, 59), (-149.6, 59))
    f.grid(8.7, 15.5, 2, 2, 1.7, 2, 4, margin=.2)
    gable(m, 'y', 50, 68, -149.6, -136.4, 14.6, 20.5, roof=DARK, ends=(1, 0), over=1.3)
    f = Front(m, (-149.6, 50), (-136.4, 50), .13)
    f.w.box(6.6, FOOT-AZ, 6, .8, 15.3-FOOT, PALE, .3)
    f.tall(6.6, 8.6, 3.7, 5.6, 2, .8)
    f.w.panel(6.6, 8.6-AZ, 2.2, 2.9, "6b4933", .98)
    for i, s in enumerate((1.8, 11.4)):
        for j in range(2):
            f.pane(s, 9.1+3.2*j, 1.5, 1.9, i*3+j*5+1)
    for a, b in (((-149.6, 58), (-149.6, 50)), ((-136.4, 50), (-136.4, 59))):
        Front(m, a, b).grid(8.6, 14.4, 2, 2, seed=8)
    m.light(*S(-143, 48, 11), 6, "ffd49a")
    # Long north cross-gable, with flat service bays at its feet.
    gable(m, 'y', 78.8, 112, -150.2, -135.2, 19.1, 25.5, roof=DARK, ends=(1, 1))
    block(m, -156, 94, -150, 110.5, 14.1, rim=.4)
    block(m, -135.4, 93, -131, 111, 14.4, rim=.4)
    block(m, -131, 92.5, -120, 105, 13.5, cap=COPPER, rim=.3)
    f = Front(m, (-135.2, 112), (-150.2, 112), .13)
    f.grid(1.4, 18, 5, 3, 2.3, 2, 5, 3)
    f.tall(7.5, 18.6, 2, 3.7, 3)
    Front(m, (-156, 110.5), (-156, 94)).grid(2.6, 13.4, 3, 4, seed=4)
    Front(m, (-150.2, 110.6), (-150.2, 95)).grid(14.9, 18.6, 1, 4, seed=7)
    Front(m, (-120, 105), (-131, 105)).grid(1.6, 12.8, 3, 3, seed=2)


def hall(m):
    """Central hall: slate skirts north and south around a skylit flat roof."""
    x0, x1 = -136, -90
    # Profile follows the survey section, joined into one roof surface.
    sec = [(60, FOOT), (92.2, FOOT), (92.2, 18.7), (88.2, 24.7), (74.4, 24.5),
           (74.2, 23.3), (67.2, 23.3), (60, 16.3)]
    paint = [None, STONE, DARK, FLAT, STONE, FLAT, SLATE, STONE]
    for i, tint in enumerate(paint):
        if tint:
            (y, z), (v, w) = sec[i], sec[(i+1) % len(sec)]
            # The south slope stops at the annex, short of the cross-gable.
            x = -97.6 if i >= 6 else x1
            m.quad(S(x, y, z), S(x0, y, z), S(x0, v, w), S(x, v, w), tint)
    end = [(60, FOOT), (67.2, FOOT), (67.2, 23.3), (60, 16.3)]
    m.quad(*[S(-97.6, *p) for p in end], STONE)
    m.quad(*[S(x0, *p) for p in end[::-1]], STONE)
    # The west end slopes down over the link to the original range.
    a, b = 66, 79.2
    low, high, back = (-149.4, 16.2), (-140, 23.7), (-135.9, 23.7)
    solid(m, [([(x, y, z) for y in (a, b) for x, z in (pair if y == a else pair[::-1])], tint)
              for pair, tint in (((low, high), SLATE), ((high, back), FLAT),
                                 (((-149.4, FOOT), low), STONE), (((-135.9, FOOT), back), STONE))]
          + [([(x, y, z) for x, z in ((-149.4, FOOT), low, high, back, (-135.9, FOOT))], STONE)
             for y in (a, b)])
    # Two groups of three pyramidal skylights.
    for x in (-131, -125.8, -120.6, -109.8, -104.6, -99.4):
        m.box(*S(x, 77, 24.3), 3.9, 3.9, .75, TRIM, top=False, bottom=False)
        ring = [(x-1.95, 75.05), (x+1.95, 75.05), (x+1.95, 78.95), (x-1.95, 78.95)]
        for i in range(4):
            m.tri(S(*ring[i], 25.05), S(*ring[(i+1) % 4], 25.05), S(x, 77, 26.2), glass("8fb0ac"))
    m.box(*S(-115, 70.7, 23.2), 8, 1.7, .55, glass("8fb0ac"), bottom=False)
    m.box(*S(-118, 82.8, 24.4), 2.6, 1.6, 3.5, STONE, top=DARK, bottom=False)
    m.box(*S(-129.5, 82.5, 24.4), 2, 2, 1.7, STEEL, bottom=False)
    f = Front(m, (-136, 60), (-98, 60))
    for i in range(10):
        if i != 7:
            for j in range(2):
                f.pane(2+3.72*i, 8.7+3.6*j, 2.2, 2.2, i*5+j*3+2, 3)
    f.band(15.7)
    dormer(m, 'y', -109, 60, 1, 4.1, 17.4, 22.2, 8, seed=6)
    f = Front(m, (-113.1, 59.72), (-104.9, 59.72))
    for j in range(2):
        f.pane(4.1, 8.8+3.6*j, 3, 2.3, j*4+3, 4)
    f = Front(m, (-97.5, 92.2), (-131, 92.2))
    f.grid(1.9, 18, 5, 8, 2.1, 2, 3, 3, skip={(i, j) for i in (6, 7) for j in range(4)})
    f.band(18.2)


def hotel(m):
    # West cross-gable beside the tower, its low annex and the arrival block.
    gable(m, 'y', 64, 100, -97.6, -79.6, 16.0, 25.4, roof=DARK, ends=(1, 1))
    f = Front(m, (-79.6, 100), (-97.6, 100), .13)
    f.grid(1.8, 15.6, 4, 4, 2, 2, 9)
    f.pane(9, 17.7, 1.1, 3.2, 4, 1)
    Front(m, (-97.6, 100), (-97.6, 92.4)).grid(1.8, 15.4, 4, 2, seed=1)
    Front(m, (-79.6, 80), (-79.6, 100)).grid(11.3, 15.4, 1, 5, seed=3)
    block(m, -98, 46, -86, 64, 14.6, rim=.5)
    f = Front(m, (-98, 46), (-86, 46))
    f.grid(9.2, 13.8, 1, 3, 2, 2.6, 2)
    Front(m, (-98, 60), (-98, 46)).grid(9.2, 13.8, 1, 3, 2, 2.6, 5)
    block(m, -79.8, 79, -61, 91.5, 10.5, rim=.8)
    f = Front(m, (-61, 91.5), (-79.8, 91.5))
    f.grid(5.2, 9.9, 1, 3, 3, 3.4, 5, 3)
    f = Front(m, (-61, 80), (-61, 91.5))
    f.grid(5.9, 9.9, 1, 2, 2.6, 2.9, 1, 3)
    for x in (-76.5, -72.5, -68.5, -64.5):
        m.beam(S(x, 91.2, 10.9), S(x, 93.2, 15), .07, "eee7d8", 4)
    # Diagonal arrival canopy with open arches and a pale copper roof.
    ring = [S(*p, 0)[:2] for p in ((-49, 79.2), (-43.4, 81), (-52, 93), (-61, 93), (-61, 88.5))]
    m.prism(ring, 4.9-AZ, 5.65-AZ, STONE, COPPER, bottom=True)
    f = Front(m, (-43.4, 81), (-52, 93))
    for i in range(5):
        f.w.box(.5+(f.length-1)*i/4, 0-AZ, .8, .8, 4.95, PALE, -.5)
    m.light(*S(-51, 88, 4.6), 7, "ffd49a")
    # Main hotel tower.
    x0, x1, y0, y1 = -80, -60.4, 58, 80
    block(m, x0, y0, x1, y1, 35.4, rim=.9)
    fronts = (((x0, y0), (x1, y0), 28.4), ((x1, y0), (x1, y1), 30.5),
              ((x1, y1), (x0, y1), 11.5), ((x0, y1), (x0, y0), 26.5))
    for k, (a, b, low) in enumerate(fronts):
        f = Front(m, a, b)
        n = round((31.4-low)/3.35)
        for j in range(n):
            z = low+(31.4-low)*j/n+.6
            for i, q in enumerate((.13, .38, .62, .87)):
                f.pane(f.length*q, z, 1.7, 1.9, k*7+j*11+i*4)
        f.band(32.1, .25, .12)
        for q in (.25, .5, .75):
            f.w.box(f.length*q, 27.5-AZ if k == 2 else 32.1-AZ, .55, .4, 35.6-(27.5 if k == 2 else 32.1), PALE, .08)
    # Louvred plant enclosure under a hipped slatted crown, with its short mast.
    cx, cy, w, d = (x0+x1)/2, (y0+y1)/2, 17.4, 19.8
    m.box(*S(cx, cy, 35.4), w, d, 2.3, "59646a", top=False, bottom=False)
    for i in range(4 if m.detail else 2):
        n = 4 if m.detail else 2
        m.box(*S(cx, cy, 35.9+2*i/n), w+.35, d+.35, .24, "ddd9cc")
    lo = [(cx-w/2-.4, cy-d/2-.4), (cx+w/2+.4, cy-d/2-.4), (cx+w/2+.4, cy+d/2+.4), (cx-w/2-.4, cy+d/2+.4)]

    def level(t):
        return [(cx+(x-cx)*(1-t), cy+(y-cy)*(1-t)) for x, y in lo]
    for i in range(4):
        m.tri(S(*lo[i], 37.7), S(*lo[(i+1) % 4], 37.7), S(cx, cy, 41.5), metal("858d8f"))
    n = 9 if m.detail else 3
    for j in range(n):
        t = j/n
        u, v = level(t), level(t+.45/n)
        for i in range(4):
            k = (i+1) % 4
            m.quad(S(*u[i], 37.78+3.8*t), S(*u[k], 37.78+3.8*t),
                   S(*v[k], 37.78+3.8*(t+.45/n)), S(*v[i], 37.78+3.8*(t+.45/n)), "dcd9cf")
    m.beam(S(cx, cy, 41.2), S(cx, cy, 44.5), .13, STEEL, 5)
    # South wing and chimney.
    gable(m, 'y', 42.4, 60, -86.6, -70.8, 19.2, 27.3, mid=-78.7, roof=DARK, ends=(1, 0), over=.8)
    block(m, -80.8, 42, -76.6, 44, 30.3, rim=.3)
    block(m, -83, 39, -74, 42.4, 19.6, rim=.5)
    f = Front(m, (-83, 39), (-74, 39))
    f.grid(9.2, 19, 3, 2, 2.2, 2.1, 7, 3)
    Front(m, (-70.8, 42.4), (-70.8, 58)).grid(8.6, 18.8, 3, 4, seed=2)
    Front(m, (-86.6, 46), (-86.6, 42.4)).grid(8.6, 18.8, 3, 1, seed=6, margin=.3)
    # Connector with paired wall dormers.
    gable(m, 'x', -61, -37, 60, 78.8, 20.9, 30.0)
    for x in (-56.7, -49.6):
        dormer(m, 'y', x, 60, 1, 2.4, 22.5, 25.6, 20.7, seed=int(-x))
        dormer(m, 'y', x, 78.8, -1, 2.4, 22.5, 25.6, 20.7, seed=int(-x)+3)
    f = Front(m, (-46.4, 78.8), (-60.4, 78.8))
    f.grid(5.9, 20.4, 5, 4, 1.95, 1.75, 1, margin=.2)
    f = Front(m, (-60.4, 60), (-46.4, 60))
    f.grid(6.6, 20.4, 4, 4, 1.95, 1.75, 6, margin=.2)


def east_wing(m):
    """Hotel rooms in a long north-south range, dropping one storey at y 25."""
    x0, x1, mid = -46.4, -27.8, -37.1
    gable(m, 'y', 25, 79.6, x0, x1, 21.3, 30.3, roof=DARK, ends=(1, 1))
    gable(m, 'y', -10.4, 25, x0, x1, 18.3, 26.8, roof=DARK, ends=(1, 0))
    f = Front(m, (x1, 79.6), (x0, 79.6), .13)
    f.grid(1.9, 5.7, 1, 4, 2.1, 2.7, 3, margin=.8)
    f.grid(5.9, 22.4, 5, 4, 2.1, 1.75, 5, 3, margin=.8)
    for i, s in enumerate((7.6, 11)):
        f.pane(s, 23, 1.45, 2.7, 4+i)
    f.pane(9.3, 27, .4, 1.3, 2, 1, 0)
    f.band(5.7, .22)
    f = Front(m, (x0, -10.4), (x1, -10.4), .13)
    f.grid(7.4, 18.8, 4, 4, 2, 1.75, 8, 3, margin=.8)
    f.pane(9.3, 20.4, 1.5, 2.2, 3)
    # Paired rooms repeat between dormers. West grade rises toward the south.
    for a, b, low, top, n, bays in ((60, 25, 6.7, 20.9, 4, 9), (25, -10.4, 7.8, 17.9, 3, 9)):
        f = Front(m, (x0, a), (x0, b))
        f.grid(low, top, n, bays, 1.9, 1.7, 4+n)
    for a, b, low, top, n, bays in ((25, 79.6, 5.0, 20.9, 5, 14), (-10.4, 25, 6.6, 17.9, 3, 9)):
        f = Front(m, (x1, a), (x1, b))
        f.grid(low, top, n, bays, 1.9, 1.7, 7+n)
        f.band(low-.4, .22)
    for y in (72, 63.4, 52.4, 41.6, 32):
        dormer(m, 'x', y, x1, -1, 2.5, 22.8, 26.1, 20.8, DARK, int(y))
        if y < 58:
            dormer(m, 'x', y, x0, 1, 2.5, 22.8, 26.1, 20.8, DARK, int(y)+4)
    for y in (20.4, 11.6, 2.6, -5):
        for x, d in ((x1, -1), (x0, 1)):
            dormer(m, 'x', y, x, d, 2.4, 19.4, 22.6, 17.8, DARK, int(y)+9+d)


def build(m):
    west_wing(m)
    tower(m)
    founders(m)
    hall(m)
    hotel(m)
    east_wing(m)
    # The loader drops vertices within 0.1 m of anchor height to the terrain, as
    # foundations. Here that level is midway up the walls, so step just past it.
    m.faces = [(*[(x, y, (.14 if z >= 0 else -.14) if abs(z) < .14 else z) for x, y, z in f[:3]], f[3])
               for f in m.faces]
