"""One Liberty Place, 1650 Market Street, Philadelphia.

Local -Y faces Market Street and +X faces 17th Street. The tower is the same
on all four sides, so most parts are drawn once per side: t runs along a
face, o is the distance out from the centre and z is the height.
"""
from math import cos, pi, sin
from art import ashlar, glass, lit, metal, warm, washed

BASE_RING = [(-25.3, -26.2), (-12, -26.2), (-12, -23), (12, -23), (12, -26.2), (26, -26.2),
             (26, -12), (23, -12), (23, 12), (26, 12), (26, 24.9), (-25.3, 24.9),
             (-25.3, 12), (-23, 12), (-23, -12), (-25.3, -12)]

PLACE = dict(name="One Liberty Place", at=[-75.1681266, 39.9525667], angle=170.75,
             group="attraction", view=[0, 0, 139, 16.92, 62, 129], detail=60,
             anchor=[0, 0, 296], replace=[[-25.3, -26.2, 26, 24.9]],
             lot=dict(ground=[-26.9, -27.2, 27, 25.9], surface="plaza"))

GRANITE = ashlar("a39d97")
SHADE = ashlar("857f7b")
PLINTH = ashlar("70747b")
BLACK = ashlar("3c4149")
BLUE = glass("5c82a3")
DEEP = glass("436483")
CROWN = glass("6d9abf")
SKYLIGHT = glass("93aebf")
FRAME = metal("8297a8")
STEEL = metal("a9b4bd")
MAST = washed("aab7c2")
ROOF = "a9a9a5"
ROOM = warm("66879f")
LOBBY = warm("a79574")
TRIM = lit("fff0d2")

BASE = 15.9
STOREY = 3.81
SHOULDER = 176.0
FLOORS = 42
CORE, ARM, BAY = 18.35, 23.95, 24.75     # inner corner, shoulder face, centre bay
WIDE, NARROW = 12.2, 11.05               # half width of the bay below and above
LEDGE = SHOULDER+2*STOREY

# Half width, eave corner, slope of the gable, rise of the ridge towards the core
TIERS = [(18.35, 203.24, 1.043, .839), (13.85, 219.27, 1.043, .854), (9.25, 235.64, 1.03, .815)]
GABLE = (197.47, 1.04, .907)


def pick(*key):
    """The same rooms are occupied at both levels of detail."""
    n = 2166136261
    for k in key:
        n = ((n ^ (k+17))*16777619) & 0xffffffff
        n ^= n >> 13
    return (n & 0xffff)/65536


class Side:
    def __init__(self, m, i):
        self.m, self.i = m, i
        self.c, self.s = [(1, 0), (0, 1), (-1, 0), (0, -1)][i]

    def at(self, t, o, z):
        return (t*self.c+o*self.s, t*self.s-o*self.c, z)

    def face(self, points, tint):
        """A convex outline, anticlockwise as seen from outside."""
        p = [self.at(*q) for q in points]
        for a, b in zip(p[1:], p[2:]):
            self.m.tri(p[0], a, b, tint)

    def panel(self, a, b, o, z, top, tint):
        self.face([(a, o, z), (b, o, z), (b, o, top), (a, o, top)], tint)

    def cheek(self, k, t, a, b, z, top, tint):
        """A wall at right angles to the face, looking along +t or -t."""
        near, far = (b, a) if k > 0 else (a, b)
        self.face([(k*t, near, z), (k*t, far, z), (k*t, far, top), (k*t, near, top)], tint)

    def slope(self, o, peak, g, a, b, low, high, tint):
        """Both legs of a chevron, from |t|=a to |t|=b, `low` to `high` below its peak."""
        for k in (-1, 1):
            q = [(k*a, o, peak-g*a-low), (k*b, o, peak-g*b-low),
                 (k*b, o, peak-g*b-high), (k*a, o, peak-g*a-high)]
            self.face(q if k > 0 else q[::-1], tint)


def shaft(m, sides):
    ring = []
    for s in sides:
        for t, o in [(-CORE, CORE), (-CORE, ARM), (-WIDE, ARM), (-WIDE, BAY),
                     (WIDE, BAY), (WIDE, ARM), (CORE, ARM)]:
            ring.append(s.at(t, o, 0)[:2])
    m.prism(ring, 0, SHOULDER, BLUE, cap=ROOF)
    for s in sides:
        # Banded shoulders, with bands every second floor in the glass notches
        for f in range(FLOORS):
            z = BASE+f*STOREY+.08
            for k in (-1, 1):
                a, b = sorted((k*(WIDE-.1), k*(CORE+.14)))
                s.panel(a, b, ARM+.14, z, z+1.72, GRANITE)
                a, b = sorted((k*9.7, k*(WIDE+.12)))
                s.panel(a, b, BAY+.14, z, z+1.72, GRANITE)
                if f % 2 == 0:
                    s.cheek(k, CORE+.14, CORE+.14, ARM+.14, z, z+1.72, GRANITE)
                elif m.detail:
                    s.cheek(k, CORE+.12, CORE+.12, ARM, z+.6, z+.86, FRAME)
                if m.detail:
                    a, b = sorted((k*(WIDE-.1), k*(CORE+.2)))
                    s.panel(a, b, ARM+.22, z+1.02, z+1.2, SHADE)
        for f in range(FLOORS):
            z = BASE+f*STOREY+1.98
            for k in (-1, 1):
                for j in range(2):
                    if pick(s.i, f, j, k) < .17:
                        c = k*(13.85+j*2.95)
                        s.panel(c-1.3, c+1.3, ARM+.09, z, z+1.62, ROOM)
                if pick(s.i, f, 9, k) < .11:
                    s.cheek(k, CORE+.09, 20.1, 22.7, z, z+1.62, ROOM)
        # Joints in the ribbon windows, behind the stone bands
        if m.detail:
            for k in (-1, 1):
                for j in range(4):
                    t = k*(12.38+j*1.475)
                    s.panel(t-.07, t+.07, ARM+.115, BASE, SHOULDER, FRAME)
                for j in range(1, 4):
                    s.cheek(k, CORE+.1, CORE+j*1.4-.1, CORE+j*1.4+.1, BASE, SHOULDER, FRAME)
        # Parapet around the two shoulders of this side
        for k in (-1, 1):
            a, b = sorted((k*WIDE, k*(CORE+.14)))
            s.panel(a, b, ARM+.14, SHOULDER-.1, SHOULDER+.75, GRANITE)
            s.cheek(k, CORE+.14, CORE, ARM+.14, SHOULDER-.1, SHOULDER+.75, GRANITE)
            s.panel(-b, -a, -ARM+.25, SHOULDER, SHOULDER+.75, SHADE)
            s.face([(a, ARM-.25, SHOULDER+.75), (a, ARM+.14, SHOULDER+.75),
                    (b, ARM+.14, SHOULDER+.75), (b, ARM-.25, SHOULDER+.75)], GRANITE)


def bay(m, s):
    """The curtain wall in the middle of each side, from the street to its gable."""
    eave, g, rise = GABLE
    peak = eave+g*NARROW
    point = 191.4
    # Two storeys at full width, then the narrower gabled arm
    s.panel(-WIDE, WIDE, BAY, SHOULDER, LEDGE, BLUE)
    s.face([(-WIDE, CORE, LEDGE), (-WIDE, BAY, LEDGE), (WIDE, BAY, LEDGE), (WIDE, CORE, LEDGE)], ROOF)
    s.face([(-NARROW, BAY, LEDGE), (NARROW, BAY, LEDGE), (NARROW, BAY, eave),
            (0, BAY, peak), (-NARROW, BAY, eave)], BLUE)
    depth = BAY-CORE
    for k in (-1, 1):
        s.cheek(k, WIDE, CORE, BAY, SHOULDER, LEDGE, BLUE)
        q = [(k*NARROW, BAY, LEDGE), (k*NARROW, CORE, LEDGE),
             (k*NARROW, CORE, eave+rise*depth), (k*NARROW, BAY, eave)]
        s.face(q if k > 0 else q[::-1], DEEP)
        roof(m, s, k, [(k*NARROW, BAY, eave), (0, BAY, peak),
                       (0, CORE, peak+rise*depth), (k*NARROW, CORE, eave+rise*depth)])
        # Granite edge of the gable face
        a, b = sorted((k*9.7, k*NARROW))
        for f in range(2):
            z = SHOULDER+f*STOREY+.08
            u, v = sorted((k*9.7, k*(WIDE+.12)))
            s.panel(u, v, BAY+.14, z, z+1.72, GRANITE)
            s.cheek(k, WIDE+.12, CORE, BAY+.14, z, z+1.72, GRANITE)
        s.panel(a, b, BAY+.16, LEDGE, eave+.3, GRANITE)
        if m.detail:
            for f in range(4):
                z = LEDGE+f*STOREY
                s.cheek(k, NARROW+.1, CORE, BAY, z+.2, z+.55, FRAME)
                s.panel(a, b, BAY+.21, z+1.95, z+3.3, BLUE)
    s.slope(BAY+.2, peak, g, 0, NARROW, 1.5, 0, GRANITE)
    s.slope(BAY+.2, point, g, 0, 9.7, 1.6, 0, GRANITE)
    # Mullions run up to the inner chevron. Stone ribs carry on above it.
    pitch = 19.4/12
    for i in range(13):
        t = -9.7+i*pitch
        w = .3 if i in (0, 12) else .15
        s.panel(t-w, t+w, BAY+.12, 7, point-g*abs(t)-1.2, FRAME)
        if i % 12:
            s.panel(t-.34, t+.34, BAY+.17, point-g*abs(t)-.3, peak-g*abs(t)-1.1, GRANITE)
    # A stone band ties the curtain wall together every fourth floor
    for f in range(FLOORS+1):
        z = BASE+f*STOREY+.08
        if f % 4 == 2:
            s.panel(-9.7, 9.7, BAY+.2, z, z+1.72, GRANITE)
        elif m.detail:
            s.panel(-9.7, 9.7, BAY+.08, z+.3, z+.62, FRAME)
    for f in range(FLOORS):
        z = BASE+f*STOREY+1.98
        for j in range(12):
            if pick(s.i, f, j, 5) < .10:
                t = -9.7+(j+.5)*pitch
                s.panel(t-.62, t+.62, BAY+.05, z, z+1.62, ROOM)


def roof(m, s, k, q):
    """One sloping glass facet: eave corner, front peak, back of the ridge, inner corner."""
    s.face(q if k > 0 else q[::-1], SKYLIGHT)
    if m.detail:
        for f in (.2, .4, .6, .8):
            a, b = [[p+(r-p)*f for p, r in zip(u, v)] for u, v in ((q[0], q[3]), (q[1], q[2]))]
            strip = [(a[0], a[1]+.12, a[2]+.14), (b[0], b[1]+.12, b[2]+.14),
                     (b[0], b[1]-.12, b[2]+.14), (a[0], a[1]-.12, a[2]+.14)]
            s.face(strip if k > 0 else strip[::-1], STEEL)


def crown(m, sides):
    eave, g, rise = GABLE
    # Ridge height, slope and half width of the roof in front of each wall
    front = (eave+g*NARROW+rise*(BAY-CORE), g, NARROW)
    bottom = SHOULDER
    for n, (half, eave, g, rise) in enumerate(TIERS):
        inner = TIERS[n+1][0] if n < 2 else 1
        peak, step = eave+g*half, half-inner
        for s in sides:
            s.face([(-half, half, bottom), (half, half, bottom), (half, half, eave),
                    (0, half, peak), (-half, half, eave)], CROWN)
            for k in (-1, 1):
                roof(m, s, k, [(k*half, half, eave), (0, half, peak), (0, inner, peak+rise*step),
                               (k*inner, inner, eave+(g+rise)*step)])
                m.beam(s.at(k*half, half+.1, eave), s.at(0, half+.1, peak), .27, TRIM, 4)
            rows = int((peak-bottom)/STOREY)
            for f in range(1, rows+1):
                z = bottom+f*STOREY
                b = min(half, (peak-z)/g-.3)
                a = 0 if z > front[0] else min(front[2], (front[0]-z)/front[1])
                if b-a < .6:
                    continue
                if m.detail:
                    for u, v in ((-b, -a), (a, b)):
                        s.panel(u, v, half+.1, z-.16, z+.16, FRAME)
                if pick(s.i, f, n, 77) < .16 and b-a > 3.4 and z+3.9 < eave:
                    s.panel(b-2.8, b-.9, half+.06, z+.8, z+2.4, ROOM)
            # Whip aerials on the ridges
            if n:
                z = eave
                m.wire(s.at(half-.3, half-.3, z), s.at(half-.3, half-.3, z+4.2), .06, STEEL)
        front = (peak+rise*step, g, inner)
        bottom = eave+(g+rise)*step


def spire(m):
    # Four flared legs close into a tapering mast
    for (r, z), (q, top) in zip(*(lambda p: (p, p[1:]))(
            [(4.5, 247.6), (3.1, 252.4), (2.1, 256.6), (1.5, 260.6), (1.15, 277.2)])):
        m.column(0, 0, z, r, top-z, MAST, 4, q, cap=False)
    m.column(0, 0, 277.2, .95, 15.1, STEEL, 6, .5)
    for i, z in enumerate((262.2, 265.4, 268.6, 271.8)):
        m.column(0, 0, z, 1.85, 1.25, STEEL if m.detail else MAST, 8 if m.detail else 4)
        if m.detail:
            for j in range(4):
                a = pi/4+j*pi/2
                m.column(1.8*cos(a), 1.8*sin(a), z+.05, .62, 1.1, "d9dde0", 6)
    m.column(0, 0, 277.2, 2.5, .4, STEEL, 8)
    for j in range(4):
        a = pi/4+j*pi/2
        x, y = 1.75*cos(a), 1.75*sin(a)
        m.beam((x, y, 277.6), (x, y, 283.6), .13, STEEL, 3)
        if m.detail:
            c, d = 1.75*cos(a+pi/2), 1.75*sin(a+pi/2)
            for z in (279.6, 281.6, 283.5):
                m.beam((x, y, z), (c, d, z), .09, STEEL, 3)
    m.column(0, 0, 292.3, .34, 1.8, lit("ff4b3a"), 6)
    m.light(0, 0, 293.6, 11, "ff5140", True)


def base(m, sides):
    m.prism(BASE_RING, 0, BASE, PLINTH, cap=ROOF)
    for i, wall in enumerate(m.walls(BASE_RING)):
        if wall.length < 5:
            continue
        party = i == 10          # the retail podium stands against this side
        wall.panel(wall.length/2, BASE-1.3, wall.length+.2, 1.3, GRANITE, .12)
        if party:
            continue
        wall.panel(wall.length/2, 0, wall.length+.2, .8, BLACK, .12)
        wall.panel(wall.length/2, 7.3, wall.length+.2, .8, GRANITE, .12)
        n = 2
        w = wall.length/n
        for j in range(n):
            c = (j+.5)*w
            wall.panel(c, .8, w-1.7, 5.2, LOBBY if (i+j) % 3 == 0 else DEEP, .08)
            # Upper windows under small gables
            wall.panel(c, 9, w-1.7, 3.1, DEEP, .08)
            q = [wall.pt(c-w/2+.85, 12.1, .08), wall.pt(c+w/2-.85, 12.1, .08), wall.pt(c, 14.1, .08)]
            m.tri(*q, DEEP)
            if m.detail:
                for u in (-1, 0, 1):
                    wall.panel(c+u*w/4.4, .8, .16, 5.2, FRAME, .14)
                    wall.panel(c+u*w/4.4, 9, .16, 3.1, FRAME, .14)
                wall.panel(c, 4.3, w-1.7, .18, FRAME, .15)
                wall.panel(c, 10.6, w-1.7, .16, FRAME, .15)
    # Entrances on Market Street and 17th Street, below folded canopies
    for s in (sides[0], sides[1], sides[3]):
        s.panel(-9.7, 9.7, BAY+.06, .1, 5.6, LOBBY if s.i != 3 else DEEP)
        s.panel(-WIDE+.2, WIDE-.2, BAY+.13, 5.6, 7.1, BLACK)
        for k in (-1, 1):
            a, b = sorted((k*9.7, k*12))
            s.panel(a, b, BAY+.12, 0, BASE, PLINTH)
        if m.detail:
            for i in range(9):
                t = -9.7+i*19.4/8
                s.panel(t-.12, t+.12, BAY+.12, .1, 5.6, FRAME)
            s.panel(-9.7, 9.7, BAY+.14, 3, 3.18, FRAME)
        for k in (-1, 1):
            q = [(0, BAY+.1, 9.2), (0, BAY+1.9, 8.5), (k*6.2, BAY+1.4, 5.7), (k*6.2, BAY+.1, 6.1)]
            s.face(q if k > 0 else q[::-1], BLACK)
            s.face(q[::-1] if k > 0 else q, SHADE)
        if s.i != 3:
            x, y, _ = s.at(0, BAY+1.2, 0)
            m.light(x, y, 4.2, 10, "ffd08f")


def build(m):
    sides = [Side(m, i) for i in range(4)]
    base(m, sides)
    shaft(m, sides)
    for s in sides:
        bay(m, s)
    crown(m, sides)
    spire(m)
