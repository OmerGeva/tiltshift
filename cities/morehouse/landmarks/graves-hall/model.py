"""Graves Hall, Morehouse College. The 1889 red brick hall on Century Campus.

Local x points out of the entrance front (about east), y runs along the hall
(about north). Heights are above the ground under the middle of the building.
Roof planes, eaves and wall lines are fitted to USGS 3DEP lidar. Openings,
trim and floor levels are drawn by eye.
"""
from math import cos, pi, sin
from art import ashlar, brick, glass, metal, rectangle, shingle, standing_seam, warm

PLACE = dict(name="Graves Hall", at=[-84.41579494, 33.74874904], angle=4.67,
             group="attraction", view=[1, 0, 11, 19.45, 60, -62], detail=60,
             anchor=[6.1, 0, 30], replace=[])

RED = brick("a34f3c")
DEEP = "7f3a2e"
WHITE = "efebe0"
STONE = ashlar("cfc8b8")
SLATE = shingle("646a72")
PALE = "dfe0dc"
FOOT = -3.0          # walls run below the lawn, which falls to the south
EAVE, RIDGE = 14.4, 18.83
W, E, END = -6.35, 6.15, 21.77


def pane(key):
    """The same few rooms are lit in both detail levels."""
    return warm("6d6a62") if (key * 37 + key // 5 * 11) % 100 < 19 else glass("53636f")


class Rooms:
    """Counts openings so that each one keeps its own light."""
    def __init__(self, m):
        self.m, self.n = m, 0

    def __call__(self, f, s, z, w, h, sashes=1, arch=False, out=.05):
        m, g = self.m, .11
        self.n += 1
        fill = pane(self.n)
        if not m.detail:
            f.panel(s, z-g, w+2*g, h+2*g, WHITE, out)
            f.panel(s, z, w, h, fill, out+.06)
            return
        if arch:
            f.arch(s, z-g, w+2*g, h+2*g, WHITE, out, 8)
            f.arch(s, z, w, h, fill, out+.05, 8)
        else:
            f.panel(s, z-g, w+2*g, h+2*g, WHITE, out)
            f.panel(s, z, w, h, fill, out+.05)
        for j in range(1, sashes):
            f.panel(s-w/2+w*j/sashes, z, .15, h*(.86 if arch else 1), WHITE, out+.09)
        f.panel(s, z+h*.5, w, .08, WHITE, out+.09)
        f.box(s, z-g-.12, w+.5, .22, .13, WHITE, out+.05)

    def segment(self, f, s, z, w, h, sashes=1):
        """Shallow brick arch over a flat-headed window."""
        self(f, s, z, w, h, sashes)
        if self.m.detail:
            pts = [(s+(w/2+.2)*(2*i/6-1), z+h+.13+.24*(1-(2*i/6-1)**2)) for i in range(7)]
            for (a, u), (b, v) in zip(pts, pts[1:]):
                self.m.quad(f.pt(a, u, .07), f.pt(b, v, .07), f.pt(b, v+.26, .07), f.pt(a, u+.26, .07), DEEP)


def cross_gable(m, yc, half, eave, ridge, inner, face, low=None, high=None):
    """A gable whose ridge leaves the main roof and ends at x = face.

    low and high stop the roof at a neighbouring wall instead of an overhang.
    """
    side = 1 if face > 0 else -1
    m.box((inner+face)/2, yc, 13.9, abs(face-inner), 2*half, eave-13.9, RED, top=False, bottom=False)
    m.tri((face, yc-side*half, eave), (face, yc+side*half, eave), (face, yc, ridge-.06), RED)
    tip = face+.3*side
    for y in (yc-half-.2 if low is None else low, yc+half+.2 if high is None else high):
        z = ridge-abs(y-yc)*(ridge-eave)/half
        m.quad((inner, yc, ridge), (tip, yc, ridge), (tip, y, z), (inner, y, z), SLATE)
        m.beam((tip, y, z-.06), (tip, yc, ridge-.1), .17, WHITE, 4)


def tower(m, rooms):
    x, y, half = 6.1, 0, 2.3
    a, b = x-half, x+half
    m.box(x, y, FOOT, 2*half, 2*half, 19.6-FOOT, RED, top="5a5552", bottom=False)
    # The bell stage is open on four sides, under shallow brick arches.
    pier, sill, spring, head, top = .72, 19.95, 21.3, 22.15, 22.7
    for i in (-1, 1):
        for j in (-1, 1):
            m.box(x+i*(half-pier/2), y+j*(half-pier/2), 19.6, pier, pier, top-19.6, RED, top=False, bottom=False)
    ring = rectangle(x, y, 2*half, 2*half)
    clear = half-pier
    for f in m.walls(ring):
        f.box(half, 19.6, 2*clear, .4, sill-19.6, RED, -.2)
        f.box(half, sill, 2*clear, .5, .1, WHITE, -.2)
        n = 8 if m.detail else 4
        def arc(i):
            t = 2*i/n-1
            return half+clear*t, spring+(head-spring)*(1-t*t)
        for i in range(n):
            (s0, z0), (s1, z1) = arc(i), arc(i+1)
            for out in (0, -.45):
                m.quad(f.pt(s0, z0, out), f.pt(s1, z1, out), f.pt(s1, top, out), f.pt(s0, top, out), RED)
            m.quad(f.pt(s0, z0, 0), f.pt(s1, z1, 0), f.pt(s1, z1, -.45), f.pt(s0, z0, -.45), DEEP)
        # A pale lattice guards each opening.
        if m.detail:
            for i in range(9):
                s = half-clear+2*clear*i/9
                step = 2*clear/9
                m.wire(f.pt(s, sill+.1, -.12), f.pt(s+step, sill+.9, -.12), .03, WHITE)
                m.wire(f.pt(s+step, sill+.1, -.12), f.pt(s, sill+.9, -.12), .03, WHITE)
        f.box(half, sill+.88, 2*clear, .1, .09, WHITE, -.12)
        for z in (19.35, 21.15):
            if z < 20:
                f.box(half, z, 2*half+.12, .14, .2, WHITE, 0)
        # Bracketed cornice under the steep roof.
        f.box(half, top, 2*half+.24, .3, .32, WHITE, 0)
        if m.detail:
            for i in range(11):
                f.box(.2+(2*half-.4)*i/10, top+.3, .17, .42, .4, WHITE, .2)
    m.column(x, y, 20.5, .62, .75, metal("5a5144"), 10, .3)
    m.box(x, y, 21.25, .16, 2*half-.8, .16, "5a5144")
    eave = 2.82
    m.box(x, y, 23.05, 2*half+.3, 2*half+.3, .4, WHITE, top=False)
    m.box(x, y, 23.38, 2*eave, 2*eave, .2, WHITE)
    m.prism(rectangle(x, y, 2*eave, 2*eave), 23.58, 28.2, SLATE, cap=False,
            roof=rectangle(x, y, 1.24, 1.24))
    m.box(x, y, 28.2, 1.42, 1.42, .2, metal("7fa08f"))

    f = m.wall((b, -half), (b, half))
    c = half
    # Rough stone arch around the entrance. The sign above the door is left blank.
    f.box(c, .3, 4.55, .7, 5.25, STONE, .1)
    f.box(c, 5.45, 4.75, .85, .26, STONE, .1)
    out = .47
    if m.detail:
        r, z0 = 1.42, 3.45
        for i in range(9):
            t0, t1 = pi*i/9+.025, pi*(i+1)/9-.025
            p = [f.pt(c+q*cos(t), z0+q*sin(t), out) for q, t in ((r, t0), (r+.62, t0), (r+.62, t1), (r, t1))]
            m.quad(*p, "e0dacb" if i % 2 else "bdb5a5")
        for s in (-1, 1):
            m.column(*f.xy(c+s*1.75, .6), 1.45, .2, 1.85, STONE, 8)
            f.box(c+s*1.75, 3.25, .6, .55, .25, STONE, .55)
    f.arch(c, 1.45, 2.84, 3.42, WHITE, out+.03, 10 if m.detail else 5)
    f.arch(c, 3.45, 2.4, 1.2, warm("c9b58c"), out+.07, 10 if m.detail else 5)
    f.panel(c, 1.5, 1.3, 1.75, glass("55636a"), out+.07)
    if m.detail:
        f.panel(c, 1.5, .09, 1.75, WHITE, out+.1)
        for s in (-1, 1):
            f.panel(c+s*1.0, 1.7, .4, 1.5, glass("55636a"), out+.07)
        for i in range(1, 6):
            t = pi*i/6
            m.wire(f.pt(c, 3.47, out+.1), f.pt(c+1.2*cos(t), 3.45+1.2*sin(t), out+.1), .035, WHITE)
    for i in range(4):
        m.box(b+.45+.19*(4-i), 0, -.3, .9+.38*(4-i), 3.7, .87+.21*(i+1), "d6d1c5")
    rooms(f, c, 6.35, 3.1, 1.95, 3)
    rooms.segment(f, c, 9.6, 3.1, 1.55, 3)
    for s in (-1, 1):
        rooms(f, c+s*1.02, 12.75, 1.05, 2.55, 1, True)
    f.box(c, 14.55, .75, .12, .18, WHITE, .02)
    f.box(c, 12.35, 2*half, .1, .16, DEEP, .03)
    # Small plain terracotta relief, without its lettering.
    f.box(c, 17.35, 1.25, .1, .5, "b85540", .03)


def porch(m, rooms):
    """Long single-storey veranda on the south half of the front."""
    y0, y1, x0, x1 = -22.1, -7.0, E, 9.0
    mid, length = (y0+y1)/2, y1-y0
    m.box((x0+x1)/2, mid, 1.15, x1-x0, length, .3, "c9c5ba", bottom=False)
    m.box((x0+x1)/2, mid, FOOT+.8, x1-x0-.35, length-.35, 1.15-FOOT-.8, PALE, top=False, bottom=False)
    roof = standing_seam("7b8187")
    m.quad((x0, y0-.2, 6.95), (9.4, y0-.2, 5.72), (9.4, y1, 5.72), (x0, y1, 6.95), roof)
    m.quad((x0, y0, 5.35), (x1, y0, 5.35), (x1, y0, 5.8), (x0, y0, 6.9), PALE)
    m.box(x1-.05, mid, 5.3, .22, length, .42, WHITE)
    n = 6
    for i in range(n+1):
        y = y0+.15+(length-.3)*i/n
        m.box(x1-.05, y, 1.45, .2, .2, 3.9, WHITE, top=False, bottom=False)
        if m.detail:
            for s in (-1, 1):
                if 0 <= i+s <= n:
                    m.beam((x1-.05, y, 4.55), (x1-.05, y+.62*s, 5.3), .06, WHITE, 4)
    f = m.wall((x1-.05, y0), (x1-.05, y1))
    f.box(length/2, 2.3, length, .1, .1, WHITE)
    f.box(length/2, 1.62, length, .1, .08, WHITE)
    if m.detail:
        for i in range(76):
            f.panel(length*(i+.5)/76, 1.7, .085, .6, WHITE, 0)
        # Spindle frieze between the posts.
        for i in range(60):
            f.panel(length*(i+.5)/60, 5.02, .06, .28, WHITE, 0)
        f.box(length/2, 4.95, length, .08, .07, WHITE)
        end = m.wall((x0, y0+.05), (x1, y0+.05))
        for i in range(14):
            end.panel(end.length*(i+.5)/14, 1.7, .085, .6, WHITE, 0)
    m.box((x0+x1)/2, y0+.05, 2.3, x1-x0, .1, .1, WHITE)


def build(m):
    rooms = Rooms(m)
    mx, width = (W+E)/2, E-W
    m.box(mx, 0, FOOT, width, 2*END, EAVE-FOOT, RED, top=False, bottom=False)
    # Main pitched roof. The ridge is on x = 0.
    for x, edge in ((W, W-.3), (E, E+.35)):
        m.quad((0, -END-.3, RIDGE), (0, END+.3, RIDGE), (edge, END+.3, EAVE), (edge, -END-.3, EAVE), SLATE)
        m.box(edge, 0, EAVE-.24, .2, 2*END+.5, .24, WHITE)
        for y in (-END-.3, END+.3):
            m.beam((edge, y, EAVE-.08), (0, y, RIDGE-.1), .16, WHITE, 4)
    for y in (-END, END):
        m.tri((W, y, EAVE), (E, y, EAVE), (0, y, RIDGE-.1), RED)

    # Rear wing. Its cross roof is cut off by a wide, flat, pale deck.
    deep, flat = 6.7, 2.65
    m.box(-4.2, 0, FOOT, 8.4, 2*deep, EAVE-FOOT, RED, top=False, bottom=False)
    for s in (-1, 1):
        m.quad((-8.6, s*(deep+.25), EAVE-.1), (0, s*(deep+.25), EAVE-.1), (0, s*flat, 19.12), (-8.6, s*flat, 19.12), SLATE)
        m.beam((-8.6, s*(deep+.25), EAVE-.12), (-8.6, s*flat, 19.0), .15, WHITE, 4)
    m.quad((-8.4, deep, EAVE), (-8.4, -deep, EAVE), (-8.4, -flat, 19.1), (-8.4, flat, 19.1), RED)
    m.box(-2.3, 0, 18.4, 12.6, 2*flat, .8, WHITE, top="ece9e1")

    # Front: two end pavilions, two wall dormers and a gabled centre.
    for s in (-1, 1):
        m.box(3.4, s*18.85, FOOT, 6.8, 5.7, 14-FOOT, RED, top=False, bottom=False)
        cross_gable(m, s*18.85, 2.85, 15.65, 18.85, 0, 6.8, low=-21.7 if s < 0 else None, high=21.7 if s > 0 else None)
        cross_gable(m, s*11.3, 2.55, 16.4, 18.2, 0, 6.26)
        cross_gable(m, s*12.3, 2.9, 15.75, 18.75, 0, -6.5)
        cross_gable(m, s*4.5, 2.45, 16.1, 18.85, 0, 8.0, low=2.46 if s > 0 else None, high=-2.46 if s < 0 else None)
        # Copper-capped pier at the outer gable peak.
        m.box(6.85, s*18.85, 18.45, .55, .55, .75, RED)
        m.box(6.85, s*18.85, 19.2, .68, .68, .16, metal("7fa08f"))
    m.box(4, 0, FOOT, 8, 13.8, 14-FOOT, RED, top=False, bottom=False)

    f = m.wall((8.0, -6.95), (8.0, 6.95))
    for s in (-1, 1):
        c = 6.95+s*4.55
        rooms.segment(f, c, 1.95, 1.95, 2.75, 2)
        rooms(f, c, 6.35, 1.9, 1.95, 2)
        rooms(f, c, 9.6, 1.9, 1.75, 2)
        rooms(f, c, 12.75, 1.9, 2.1, 2)
        f.box(c, 15.55, 4.75, .5, .5, WHITE, .1)
        f.box(c, 12.3, 4.5, .12, .16, WHITE, .02)
        if m.detail:
            f.box(c, 5.6, 4.5, .12, .14, DEEP, .02)
            for i in range(9):
                f.box(c-2.1+4.2*i/8, 15.2, .17, .42, .36, WHITE, .1)
            centre = f.pt(c, 17.05, .06)
            ring = [f.pt(c+.36*cos(pi*i/6), 17.05+.36*sin(pi*i/6), .06) for i in range(12)]
            for a, b in zip(ring, ring[1:]+ring[:1]):
                m.tri(centre, a, b, WHITE)
        # Pale downpipe in the corner beside the tower.
        m.box(8.1, s*2.45, .8, .14, .14, 14.7, WHITE)

    f = m.wall((E, -END), (E, END))
    for s in (-1, 1):
        for y in (8.5, 11.3, 14.2):
            c = END+s*y
            rooms.segment(f, c, 2.0, 1.1, 2.65)
            rooms.segment(f, c, 7.25 if s < 0 else 6.35, 1.1, 1.75 if s < 0 else 2.3)
            rooms.segment(f, c, 9.75, 1.1, 2.15)
        g = m.wall((6.26, -END), (6.26, END))
        rooms(g, END+s*11.3, 14.45, 2.6, 1.35, 2)
        g.box(END+s*11.3, 16.2, 5.1, .3, .2, WHITE, .05)
        g = m.wall((6.8, s*18.85-2.9), (6.8, s*18.85+2.9))
        rooms.segment(g, 2.9, 2.0, 2.5, 2.65, 2)
        rooms(g, 2.9, 7.25 if s < 0 else 6.35, 2.5, 1.75 if s < 0 else 2.3, 2)
        rooms(g, 2.9, 10.0, 2.5, 2.0, 2)
        rooms(g, 2.9, 13.35, 2.6, 2.5, 3, True)
        for z in (12.6, 5.6):
            g.box(2.9, z, 5.8, .14, .22, WHITE, .02)

    # Ends and rear have plainer openings.
    for s in (-1, 1):
        g = m.wall((W, -END), (E, -END)) if s < 0 else m.wall((E, END), (W, END))
        for z, h in ((2.0, 2.5), (6.35, 2.2), (9.75, 2.15)):
            for x in (-3.9, 0, 3.6):
                if m.detail or x:
                    rooms.segment(g, g.length/2-s*x, z, 1.1, h)
                else:
                    rooms(g, g.length/2-s*x, z, 1.1, h)
        rooms(g, g.length/2, 13.7, 1.3, 2.1, 1, True)
    g = m.wall((W, END), (W, -END))
    for s in (-1, 1):
        for y in (9.2, 12.3, 15.4, 18.9):
            for z, h in ((2.0, 2.5), (6.35, 2.2), (9.75, 2.15)):
                if z == 2.0 and (s > 0 and y > 17 or s > 0 and y < 10):
                    continue
                rooms.segment(g, END-s*y, z, 1.1, h)
        d = m.wall((-6.5, END), (-6.5, -END))
        rooms(d, END-s*12.3, 14.75, 1.9, 1.55, 2)
    g = m.wall((-8.4, deep), (-8.4, -deep))
    for z, h in ((2.0, 2.5), (6.35, 2.2), (9.75, 2.15), (13.3, 2.0)):
        for y in (-4.4, -1.5, 1.5, 4.4):
            if z == 2.0 and y > 0 or z > 13 and abs(y) > 2:
                continue
            rooms.segment(g, deep-y, z, 1.1, h)

    tower(m, rooms)
    porch(m, rooms)

    # Low rear additions seen in the survey: a flat annex, a lean-to and a yard wall.
    m.box(-9.9, 4.2, FOOT, 3.0, 11.2, 5.0-FOOT, RED, top="b9b5aa", bottom=False)
    if m.detail:
        m.box(-9.9, 4.2, 4.9, 3.16, 11.36, .2, WHITE, top="b9b5aa")
    m.box(-8.25, 19.8, FOOT, 3.7, 4.7, 6.1-FOOT, RED, top=False, bottom=False)
    m.quad((-10.3, 17.3, 6.15), (-6.35, 17.3, 7.7), (-6.35, 22.3, 7.7), (-10.3, 22.3, 6.15), SLATE)
    for y in (17.45, 22.15):
        m.tri((-10.1, y, 6.1), (-6.4, y, 6.1), (-6.4, y, 7.6), RED)
    m.box(-11.1, -17.5, FOOT, .35, 12.2, 2.1-FOOT, RED, top=WHITE, bottom=False)
    m.box(-9.2, -23.6, FOOT, 4.15, .35, 2.1-FOOT, RED, top=WHITE, bottom=False)
    m.box(-8.65, -19.7, -.6, 4.5, 4.0, 2.4, "b9b5aa")

    # Entrance lantern and porch glow.
    m.light(9.6, 0, 3.4, 6.5, "ffc98a")
    for y in (-10.5, -18.5):
        m.light(8.2, y, 4.6, 4.5, "ffc98a")
