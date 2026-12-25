"""Eastern State Penitentiary, Philadelphia. John Haviland, 1822-36, and later wings.

The origin is under the central guard tower. Fairmount Avenue is on the negative
Y side. Zero is the pavement at the front gate, 27.4 m above the survey datum.
Outlines, ridges and eaves follow the federal lidar. Openings are estimates.
"""
from math import atan2, cos, hypot, pi, sin

from art import (along, ashlar, brick, circle, edges, glass, leaf,
                 rectangle, standing_seam, warm)

PLACE = dict(
    name="Eastern State Penitentiary",
    at=[-75.17266, 39.96834],
    angle=-1.32,
    group="attraction",
    view=[0, -30, 6, 17.15, 57, -27],
    replace=[[[-103, -103.4], [103, -103.4], [103, 100.6], [-100.6, 100.6]]],
    lot=dict(ground=[-104, -105, 104, 101.6], surface="plaza"),
)

STONE = ashlar("958b7b")      # dressed front, towers
DARK = "746d63"               # weathered copings and crowns
COPING = "aaa294"
RUBBLE = ashlar("a1978a")     # yard side and long perimeter walls
WALL = "a89f8e"               # stuccoed and whitewashed wings
PALE = "c9c1b0"
SLATE = standing_seam("484d55")
ASPHALT = "50545a"
RED = standing_seam("935b50")
GREY = standing_seam("a9a498")
LIGHT = "c4bfb4"
RUST = standing_seam("80594b")
PANE = glass("2d3a45")
LAMP = warm("77766b")
YARD = 2.15                   # the yard stands above the avenue


def ccw(ring):
    area = sum(a*d-b*c for (a, b), (c, d) in edges(ring))
    return ring if area > 0 else ring[::-1]


def slab(m, ring, z, roof, wall=WALL, base=YARD):
    m.prism(ccw(ring), base, z, wall, cap=roof)


class Wing:
    """A pitched roof from ridge start a to ridge end b. d is positive to the left."""

    def __init__(self, a, b):
        self.a = a
        self.length = hypot(b[0]-a[0], b[1]-a[1])
        self.u = (b[0]-a[0])/self.length, (b[1]-a[1])/self.length
        self.angle = atan2(self.u[1], self.u[0])

    def at(self, s, d):
        (x, y), (u, v) = self.a, self.u
        return x+s*u-d*v, y+s*v+d*u

    def build(self, m, hw, eave, ridge, roof, wall=WALL, base=YARD, ends=(0, 0, 0, 0)):
        """hw and eave may differ right and left. ends skews the four corners."""
        right, left = roof if isinstance(roof, list) else (roof, roof)
        r, l = hw if isinstance(hw, tuple) else (hw, hw)
        er, el = eave if isinstance(eave, tuple) else (eave, eave)
        n = self.length
        q0, q1, p1, p0 = (self.at(ends[0], -r), self.at(n+ends[1], -r),
                          self.at(n+ends[2], l), self.at(ends[3], l))
        a, b = self.at(0, 0), self.at(n, 0)
        for (p, zp), (q, zq) in (((q0, er), (q1, er)), ((p1, el), (p0, el))):
            m.quad((*p, base), (*q, base), (*q, zq), (*p, zp), wall)
        for p, zp, q, zq, top in ((q1, er, p1, el, b), (p0, el, q0, er, a)):
            m.quad((*p, base), (*q, base), (*q, zq), (*p, zp), wall)
            m.tri((*p, zp), (*q, zq), (*top, ridge), wall)
        m.quad((*q0, er), (*q1, er), (*b, ridge), (*a, ridge), right)
        m.quad((*p1, el), (*p0, el), (*a, ridge), (*b, ridge), left)
        self.hw, self.eave, self.ridge = (r, l), (er, el), ridge
        return self

    def z(self, d):
        k = d > 0
        return self.ridge+(self.eave[k]-self.ridge)*abs(d)/self.hw[k]

    def lantern(self, m, s, length=6.5, width=3.3, rise=.75, tint=PANE):
        """A glazed monitor on the ridge."""
        x, y = self.at(s, 0)
        m.box(x, y, self.z(width/2)-.1, length, width, self.ridge+rise-self.z(width/2)+.1,
              PALE, self.angle, top=tint, bottom=False)
        if m.detail:
            for i in (-1, 0, 1):
                p, q = self.at(s+i*length/4, -width/2), self.at(s+i*length/4, width/2)
                z = self.ridge+rise+.04
                m.beam((*p, z), (*q, z), .06, PALE, 3)

    def cell_lights(self, m, d, start, end, n, tint=LIGHT, size=(2.1, .8)):
        """Skylights over the cells. A few stay lit, in both levels of detail."""
        for i in range(n):
            s = start+(end-start)*(i+.5)/n
            on = (i*7+int(abs(d)*3)) % 23 == 4
            if m.detail or on:
                x, y = self.at(s, d)
                m.box(x, y, max(self.z(d), 5.75)-.1, *size, .6, tint, self.angle,
                      top=LAMP if on else PANE, bottom=False)

    def windows(self, m, side, z, n, w=.8, h=1.2, seed=0, inset=2.5):
        """Rows of openings on a long wall. side is -1 for right and 1 for left."""
        d = self.hw[side > 0]*side
        a, b = (self.at(0, d), self.at(self.length, d))[::-side]
        wall = m.wall(a, b)
        for i in range(n):
            on = (i*5+seed*3) % 17 == 2
            if m.detail or on:
                wall.panel(inset+(wall.length-2*inset)*(i+.5)/n, z, w, h, LAMP if on else PANE, .06)


def merlons(m, ring, z, h, thick, part=.29, tint=DARK):
    """Blocks wrapped around each corner of a crown, open at mid face."""
    c = [sum(p[i] for p in ring)/len(ring) for i in (0, 1)]
    r = hypot(ring[0][0]-c[0], ring[0][1]-c[1])
    inner = [along(p, c, thick/r) for p in ring]
    n = len(ring)
    for i in range(n):
        j, k = (i-1) % n, (i+1) % n
        m.prism([along(ring[i], ring[j], part), ring[i], along(ring[i], ring[k], part),
                 along(inner[i], inner[k], part), inner[i], along(inner[i], inner[j], part)],
                z, z+h, tint, cap=COPING)


def parapet(m, ring, z, h, thick, tint=DARK):
    inner = [along(p, (sum(q[0] for q in ring)/len(ring), sum(q[1] for q in ring)/len(ring)),
                   thick/hypot(ring[0][0]-ring[2][0], ring[0][1]-ring[2][1])*2) for p in ring]
    m.sides(ring, z, ring, z+h, tint)
    m.sides(inner[::-1], z, inner[::-1], z+h, tint)
    for (a, b), (c, d) in zip(edges(ring), edges(inner)):
        m.quad((*a, z+h), (*b, z+h), (*d, z+h), (*c, z+h), COPING)


def lancet(m, wall, s, z, w, h, lit=False, out=.06, n=3):
    """A pointed slit: a panel under two arcs."""
    if m.detail:
        pointed(m, wall, s, z-.15, w+.4, h+.4, COPING, out, n)
        pointed(m, wall, s, z, w, h, LAMP if lit else PANE, out+.05, n)
        for i in range(1, int(h/1.1)):
            wall.panel(s, z+i*1.1, w, .09, DARK, out+.09)
    else:
        pointed(m, wall, s, z, w, h, LAMP if lit else PANE, out, 1)


def pointed(m, wall, s, z, w, h, tint, out, n=3):
    rise = w*.87
    wall.panel(s, z, w, h-rise, tint, out)
    base = z+h-rise

    def arc(t, side):
        a = t*pi/3
        return wall.pt(s+side*(w*cos(a)-w/2), base+rise*sin(a)/sin(pi/3), out)
    for i in range(n):
        a, b, c, d = arc(i/n, -1), arc(i/n, 1), arc((i+1)/n, 1), arc((i+1)/n, -1)
        m.tri(a, b, c, tint)
        if i < n-1:
            m.tri(a, c, d, tint)


def perimeter(m):
    """The wall top is level along each street front and climbs to the north."""
    s, n = 11.2, 12.95
    c = {"sw": (-98.45, -98.5), "se": (98.6, -98.5), "ne": (98.6, 98.55), "nw": (-98.45, 98.55)}
    t = .85
    runs = [(c["sw"], (-30, -98.5), s, s), ((30.5, -98.5), c["se"], s, s),
            (c["se"], c["ne"], s, n), (c["ne"], c["nw"], n, n), (c["nw"], c["sw"], n, s)]
    for a, b, za, zb in runs:
        w = m.wall(a, b)
        L = w.length
        for out, p, q, zp, zq in ((t, 0, L, za, zb), (-t, L, 0, zb, za)):
            m.quad(w.pt(p, 0, out), w.pt(q, 0, out), w.pt(q, zq, out), w.pt(p, zp, out), RUBBLE)
        k = t+.12
        m.quad(w.pt(0, za, k), w.pt(L, zb, k), w.pt(L, zb, -k), w.pt(0, za, -k), COPING)
        for out, p, q, zp, zq in ((k, 0, L, za, zb), (-k, L, 0, zb, za)):
            m.quad(w.pt(p, zp-.4, out), w.pt(q, zq-.4, out), w.pt(q, zq, out), w.pt(p, zp, out), COPING)
        if m.detail:
            w.box(L/2, 0, L, .25, 1.5, DARK, t+.08)

    # Round-arched crowns on the two avenue corners.
    for x, y, inward in ((-98.4, -98.55, 1), (98.7, -98.75, -1)):
        shaft = circle(x, y, 3.75, 8, pi/8)
        crown = circle(x, y, 4.4, 8, pi/8)
        m.prism(shaft, 0, 12.6, STONE, cap=False)
        m.sides(shaft, 12.6, crown, 13.5, DARK)
        m.prism(crown, 13.5, 15.6, STONE, cap=ASPHALT)
        merlons(m, crown, 15.6, 1.6, .7)
        m.prism(circle(x, y, 4.15, 8, pi/8), 0, 1.7, DARK, cap=COPING)
        booth(m, x+2.7*inward, y+2.7, 10.9, 15.0, pi/4*inward)
        if m.detail:
            for w in m.walls(shaft):
                lancet(m, w, w.length/2, 6.2, .45, 2.8)
            for w in m.walls(crown):
                for k in (-.25, .25):
                    pointed(m, w, w.length*(.5+k), 13.7, .75, 1.35, PANE, .04, 2)
    # Square turrets, L-shaped in plan, on the rear corners.
    for sx, x in ((1, -98.9), (-1, 98.9)):
        for bx, by, w, d in ((x+sx*3.1, 99, 8.8, 2.8), (x, 95.2, 2.8, 5.2)):
            m.box(bx, by, 0, w, d, 14.5, STONE, top=ASPHALT, bottom=False)
            along_x = w > d
            for k in (-1, 0, 1) if along_x else (-1, 0):
                e = (max(w, d)/2-.8)*k
                px, py = (bx+e, by) if along_x else (bx, by+e)
                m.box(px, py, 14.5, 1.6 if along_x else 2.8, 2.8 if along_x else 1.4, 1.55,
                      DARK, top=COPING, bottom=False)
        booth(m, x+sx*3.6, 95.3, 12.4, 15.6, -pi/4*sx)


def booth(m, x, y, z, top, a):
    """A brick lookout set into the wall walk."""
    m.box(x, y, z, 3.1, 3.1, top-z, brick("8f5648"), a, top=ASPHALT)
    m.box(x, y, z+1.3, 3.2, 3.2, 1.25, PANE, a, top=False, bottom=False)
    m.box(x, y, top-.35, 3.4, 3.4, .35, COPING, a, bottom=False)


def front(m):
    y0, y1 = -99.75, -90.3
    # Main block, with a single pitch falling to the court.
    a = [(-22, y0), (22, y0), (22, y1), (-22, y1)]
    m.quad((*a[0], 0), (*a[1], 0), (*a[1], 13), (*a[0], 13), STONE)
    m.quad((*a[2], 0), (*a[3], 0), (*a[3], 10.85), (*a[2], 10.85), STONE)
    m.quad((-22, y0+.9, 12.8), (22, y0+.9, 12.8), (22, y1, 10.85), (-22, y1, 10.85), SLATE)
    m.quad((22, y0+.9, 12.7), (-22, y0+.9, 12.7), (-22, y0+.9, 13), (22, y0+.9, 13), STONE)
    m.quad((-22, y0, 13), (22, y0, 13), (22, y0+.9, 13), (-22, y0+.9, 13), COPING)
    for x, w in ((-18.6, 3.9), (-13.4, 4.9), (-8, 4.2), (0, 8.6), (8, 4.2), (13.4, 4.9), (18.6, 3.9)):
        m.box(x, y0+.45, 13, w, 1, .75, DARK, top=COPING, bottom=False)
    f = m.wall(a[0], a[1])
    f.box(22, 11.1, 44, .3, .35, COPING, .1)
    f.box(22, 0, 44, .5, 2.9, STONE, .2, top=COPING)
    for i, x in enumerate((-17.6, -13.2, -8.8, 9, 13.4, 17.8)):
        lancet(m, f, 22+x, 3.5, .95, 5.6, i in (1, 5))

    # The gate, behind a plain forebuilding of 1937.
    for x in (-4.6, 5):
        m.box(x, y0-.55, 0, 1.5, 1.3, 12.2, STONE, top=False, bottom=False)
        for sx in (-1, 1):
            e = x+sx*.95
            p, q = (e, y0-1.35), (e, y0+.3)
            if sx > 0:
                m.quad((*p, 12), (*q, 12), (x, q[1], 14.5), (x, p[1], 14.5), COPING)
            else:
                m.quad((*q, 12), (*p, 12), (x, p[1], 14.5), (x, q[1], 14.5), COPING)
        m.tri((x-.95, y0-1.35, 12), (x+.95, y0-1.35, 12), (x, y0-1.35, 14.5), DARK)
    f.box(22.2, 6.8, 6.9, .4, 3.8, DARK, .12)
    pointed(m, f, 22.2, 6.8, 4.4, 3.1, glass("20242a"), .36, 4)
    m.box(.3, -101.5, 0, 12.6, 3.7, 6.75, ashlar("989080"), top=ASPHALT, bottom=False)
    b = m.wall((-6, -103.35), (6.6, -103.35))
    b.box(6.3, 6.6, 12.9, .5, .4, COPING, 0)
    b.panel(6.1, .1, 3.5, 4, "17191c", .04)
    b.panel(9.6, .1, 1.3, 2.3, "17191c", .04)
    b.box(6.1, 4.1, 4.2, .3, .4, COPING, .05)
    if m.detail:
        for i in range(7):
            b.panel(4.65+i*.48, .1, .07, 4, "5a5a56", .08)
            f.panel(20.4+i*.6, 6.9, .08, 1.9, "6a6458", .42)
        for z in (1.2, 2.5):
            b.panel(6.1, z, 3.5, .08, "5a5a56", .08)
        for s in (2.6, 10.3):
            b.panel(s, 4.75, .65, .55, PALE, .05)
    m.light(.1, -104.1, 3.4, 6, "ffc583", False)

    # Rear face on the court. Two plain floors, three bays a side.
    r = m.wall(a[2], a[3])
    for i, x in enumerate((-17.4, -12.6, -7.8, 7.8, 12.6, 17.4)):
        for j, z in enumerate((3, 7.4)):
            if m.detail:
                r.panel(22+x, z-.15, 1.4, 2.1, COPING, .04)
            r.panel(22+x, z, 1.05, 1.8, LAMP if (i, j) in ((1, 1), (4, 0)) else PANE, .08)

    for x in (-25.75, 26.1):
        end_tower(m, x, -97.6)
    centre_tower(m)

    # Low walled courts and service rooms behind the front.
    slab(m, rectangle(-17.8, -77.2, 24.6, 6), 5, ASPHALT, STONE, .3)
    slab(m, rectangle(-26.2, -86.4, 8.4, 11.4), 4.3, ASPHALT, STONE, .3)
    slab(m, rectangle(11.4, -83.2, 11.2, 13), 4, LIGHT, STONE, .3)
    slab(m, rectangle(24, -89, 14.2, 7.6), 4, ASPHALT, STONE, .3)


def end_tower(m, x, y):
    shaft = rectangle(x, y, 9.4, 9.3)
    crown = rectangle(x, y, 10.2, 10.1)
    m.prism(shaft, 0, 13.6, STONE, cap=False)
    m.prism(rectangle(x, y, 9.9, 9.8), 0, 2.9, STONE, cap=COPING)
    m.sides(shaft, 13.6, crown, 14.3, DARK)
    m.sides(crown, 14.3, crown, 17, STONE)
    m.cap(rectangle(x, y, 9.4, 9.3), 16.45, ASPHALT)
    parapet(m, crown, 16.3, .75, .8)
    for i, w in enumerate(m.walls(crown)):
        for k in range(4):
            s = w.length*(k+.5)/4
            if k in (0, 3):
                s = .8 if k == 0 else w.length-.8
            if i % 2 and k in (0, 3):
                continue
            w.box(s, 17.05, 1.6, .8, 1.05, DARK, -.4, top=COPING)
        if m.detail:
            w.row(6, 14.45, 1.7, .85, glass("3b3c3b"), .7)
    for i, w in enumerate(m.walls(shaft)):
        if i == 2:
            for j, z in enumerate((3.2, 6.8, 10.4)):
                for k in (-1, 0, 1):
                    if m.detail or (j == 1 and k == 0):
                        w.panel(w.length/2+k*1.35, z, .75, 1.7, LAMP if (j, k) == (1, 0) else PANE, .06)
        else:
            for k in (-1, 0, 1):
                lancet(m, w, w.length/2+k*1.75, 3.5, .7, 8.6-abs(k)*.7, i == 0 and k == 0 and x > 0)


def centre_tower(m):
    x, y = .25, -90.75
    base = rectangle(x, y, 8.3, 8.3)
    m.prism(base, .3, 14.2, STONE, cap=False)
    # Broached from square to octagon.
    o = circle(x, y, 4.05, 8, pi/8)
    for i in range(4):
        p, q = base[i], base[(i+1) % 4]
        j = (2*i+5) % 8
        u, v, w = o[j], o[(j+1) % 8], o[(j+2) % 8]
        m.quad((*p, 14.2), (*q, 14.2), (*v, 16), (*u, 16), STONE)
        m.tri((*q, 14.2), (*w, 17), (*v, 16), DARK)
    m.sides(o, 16, o, 20.6, STONE)
    crown = circle(x, y, 4.62, 8, pi/8)
    m.sides(o, 20.6, crown, 21.3, DARK)
    m.prism(crown, 21.3, 23.2, DARK, cap=ASPHALT)
    merlons(m, crown, 23.2, 1.5, .75, .31)
    for i, w in enumerate(m.walls(o)):
        if i % 2 == 0 or m.detail:
            lancet(m, w, w.length/2, 17.1, .7, 2.7, i == 2, n=2)
    back = m.wall(base[2], base[3])
    pointed(m, back, 4.15, .3, 3.6, 5, "1b1d20", .06, 3)
    for k in (-1, 0, 1):
        back.panel(4.15+k*1.7, 8.7, .4, 2.6, PANE, .06)


def hub(m):
    rim, ring = circle(0, 0, 6.5, 8, pi/8), circle(0, 0, 2.35, 8, pi/8)
    m.prism(rim, YARD, 11.9, WALL, cap=False)
    m.sides(rim, 11.9, ring, 13.6, RED)
    m.prism(ring, 13.4, 17.5, standing_seam("d1cdc0"), cap=False)
    deck = circle(0, 0, 3.15, 8, pi/8)
    m.sides(ring, 17.2, deck, 17.6, "5c5f61")
    m.cap(deck, 17.6, "777977")
    cab = circle(0, 0, 2.05, 8, pi/8)
    m.prism(cab, 17.6, 18.7, "ddd8ca", cap=False)
    m.prism(cab, 18.7, 20.3, glass("46606c"), cap=False)
    eave = circle(0, 0, 2.95, 8, pi/8)
    m.prism(eave, 20.3, 20.6, "e6e1d4", cap=False, bottom=True)
    m.sides(eave, 20.6, circle(0, 0, .15, 8, pi/8), 21.2, "c6c4bb")
    m.box(0, 0, 21.1, .16, .16, 1.3, "777977", bottom=False)
    m.light(0, 0, 19.6, 4.5, "ffdca2")
    if m.detail:
        for z in (18.15, 18.7):
            m.edge(deck, z, .04, "5c5f61", 3)
        for p in deck:
            m.box(*p, 17.6, .08, .08, 1.1, "5c5f61", bottom=False)
        for p in cab:
            m.box(*p, 18.7, .22, .22, 1.6, "ddd8ca", top=False, bottom=False)
        for sx in (-1, 1):
            m.box(sx*3.1, -.6, 18.7, .5, .4, .5, "33363a")


def upper_wings(m):
    """The three tall ranges of the west side and the north range."""
    aisles = []
    n = Wing((0, 15.4), (0, 89)).build(m, 6.2, 9.4, 12.35, GREY)
    slab(m, [(-12.5, 88.6), (-12.5, 30), (-9, 20), (-5.6, 17), (-5.6, 88.6)], 5.4, ASPHALT)
    slab(m, [(5.6, 20), (8, 20), (12.5, 32), (12.5, 88.6), (5.6, 88.6)], 5.4, ASPHALT)
    for s in (16.4, 46.6):
        n.lantern(m, s)
    aisles += [(n, 9.4, 20, 72, 9, 5.4), (n, -9.4, 18, 58, 8, 5.4)]
    w = Wing((-89, 0), (-13.4, 0)).build(m, 6.2, 9.4, 12.35, SLATE)
    slab(m, [(-88.6, 5.6), (-20, 5.6), (-27, 10), (-34, 12.5), (-88.6, 12.5)], 5.4, ASPHALT)
    slab(m, [(-88.6, -12.5), (-57.5, -12.5), (-57.5, -5.6), (-88.6, -5.6)], 5.5, ASPHALT)
    for s in (27.2, 53.8):
        w.lantern(m, s, 7)
    aisles += [(w, 9.4, 2, 56, 10, 5.4), (w, -9.4, 1, 31, 6, 5.5)]
    nw = Wing((-80, 80.5), (-10.8, 9.8)).build(m, 6, 9.4, 12.5, SLATE)
    slab(m, [(-71.5, 89), (-22.5, 41), (-13, 27), (-9.8, 18), (-12, 18.3), (-76, 84)], 5.35, ASPHALT)
    slab(m, [(-88.3, 72), (-76, 55.3), (-59.5, 43), (-56.5, 49), (-83.6, 76.4)], 5.3, ASPHALT)
    slab(m, [(-37.5, 20.5), (-35, 17.5), (-25, 11.4), (-18.5, 11.4), (-20, 12.8), (-33, 25.5)], 5.4, ASPHALT)
    for s in (19.5, 52.6, 85.8):
        nw.lantern(m, s, 7)
    aisles += [(nw, 9.2, 2, 80, 13, 5.35), (nw, -9.4, 2, 28, 5, 5.3)]
    sw = Wing((-80, -80.5), (-9.4, -10.4)).build(m, 7.2, 10, 13.25, GREY)
    slab(m, [(-89.4, -70.4), (-52, -33.5), (-48, -29.7), (-43, -34.4), (-84.8, -76)], 5.4, ASPHALT)
    slab(m, [(-69.8, -89.3), (-34, -54), (-39.6, -50), (-75.3, -85.3)], 5.5, ASPHALT)
    for s in (22, 47.4, 75.4):
        sw.lantern(m, s, 7.6)
    aisles += [(sw, 10.4, 2, 50, 9, 5.4), (sw, -10.4, 2, 46, 8, 5.5)]
    if m.detail:
        for wing, d, s, e, k, z in aisles:
            for i in range(k):
                x, y = wing.at(s+(e-s)*(i+.5)/k, d)
                m.box(x, y, z, 1.7, 1.5, .55, LIGHT, wing.angle, top=PANE, bottom=False)
    for wing, seeds in ((n, (1, 5)), (w, (3, 9)), (nw, (2, 6)), (sw, (4, 8))):
        for side, seed in zip((-1, 1), seeds):
            wing.windows(m, side, 6.7, 15, .5, 1.5, seed)
    for a, b in (((0, 5), (0, 16)), ((-5, 0), (-14, 0)), ((-3.6, 3.4), (-12, 11.2)), ((-3.6, -4), (-12, -12.6))):
        Wing(a, b).build(m, 2.4, 12.9, 13.75, RED)

    # The three-floor range between them.
    c = Wing((-83.4, -34.3), (-33.6, -13.8)).build(m, 6.6, 11.6, 12.1, SLATE, PALE)
    slab(m, [(-34.8, -10.7), (-24.6, -8.6), (-24.4, -13), (-31.4, -16.3), (-34.8, -15)], 11.7, ASPHALT, PALE)
    for s, size in ((12, 6), (24, 6), (37, 6), (43, 4.5)):
        x, y = c.at(s, .6)
        m.box(x, y, 11.9, size, 1.7, 1.2, PALE, c.angle, top=PANE, bottom=False)
    for i, z in enumerate((3.4, 6.2, 9)):
        c.windows(m, -1, z, 17, .9, 1.3, i*2+1)
        c.windows(m, 1, z, 17, .9, 1.3, i*2+2)


def low_wings(m):
    """The broad single-storey ranges on the avenue and east sides."""
    k = 2**.5/2
    a = Wing((0, -32), (-55, -89)).build(m, 8, 5.8, 7.2, SLATE, ends=(0, 8.2, -7.6, 0))
    b = Wing((0, -32), (57, -89)).build(m, 8, 5.8, 7.2, RED, ends=(0, -8, 0, 0))
    slab(m, [(0, -41), (-26, -66), (-21.5, -64.7), (21.5, -64.7), (26, -66)], 5.65, ASPHALT)
    Wing((0, -5), (0, -31)).build(m, 2.4, 6.5, 7.15, RED)
    m.box(0, -43.7, 6, 4.4, 4.6, 1.6, PALE, top=PANE, bottom=False)
    for w, tint in ((a, LIGHT), (b, "b0705f")):
        for d in (-6, -3, 3, 6):
            w.cell_lights(m, d, 15, 74, 15, tint)

    c = Wing((22.9, -23.8), (81.8, -82.8)).build(m, (11.4, 10.2), (6.2, 6.3), 9.45, SLATE, ends=(9, .5, .5, 0))
    slab(m, [(13, -28), (19, -22.5), (29, -32), (23, -37.5)], 6.9, ASPHALT)
    for s, n in ((9, 6), (17.5, 2.6), (26, 2.6), (34, 2.6), (41.5, 5), (55, 2.6), (62.5, 2.6), (70, 2.6), (78, 2.8)):
        c.lantern(m, s, n, 2.4, .55)

    d = Wing((38.5, -16.6), (89, -41)).build(m, (7.5, 7.5), (6, 6), 7.45, SLATE, ends=(4, 3.6, -3.6, 3.5))
    slab(m, [(69, -23), (75, -21.2), (88.8, -28.6), (88.8, -36), (69, -27)], 5, ASPHALT)
    slab(m, [(37, -18), (36, -26), (42, -36), (83, -76), (88, -71), (88.8, -58), (88.8, -42), (45, -21)], 5.75, ASPHALT)
    for off in (-5, 5):
        d.cell_lights(m, off, 5, 52, 13, "dedbd2")
    d.cell_lights(m, -10, 8, 48, 10, "dedbd2")

    e = Wing((32, 0), (89, 0)).build(m, 5.8, 6, 8.6, RED)
    slab(m, [(32, 5.3), (75.4, 5.3), (75.4, 12.4), (32, 12.4), (20, 9), (12, 4)], 5.75, ASPHALT)
    slab(m, [(75, -12.4), (88.8, -12.4), (88.8, -5.4), (75, -5.4)], 5, ASPHALT)
    m.box(62.4, 12.6, YARD, 26, .5, 6.3, WALL, top=COPING, bottom=False)
    m.box(54, -11.7, YARD, 42, .4, 2.8, WALL, top=COPING, bottom=False)
    e.lantern(m, 46.7, 6.2, 4, .5)
    for i in range(6):
        if m.detail:
            m.box(36+i*6.4, 9.2, 5.7, 2, 1.8, .55, LIGHT, top=PANE, bottom=False)
    slab(m, [(75, 28), (88.6, 34.3), (88.6, 5.2), (75, 5.2)], 8, SLATE, PALE)

    f = Wing((42.5, 18.3), (88.8, 42.5)).build(m, (8, 7.5), (6, 6), 7.35, [RUST, SLATE], ends=(4, -4.2, 3.9, 0))
    for off in (-5, 4.5):
        f.cell_lights(m, off, 8, 47, 9, LIGHT)

    # Three floors between the north-east pair, with one shifted end wall.
    block = [(34.5, 24), (40, 19), (44, 21), (43.6, 23), (60, 38.4), (65, 40), (88.4, 55.5), (88.4, 70.5), (55, 45)]
    slab(m, block, 11.75, LIGHT, PALE)
    Wing((29, 17.3), (37.5, 24.3)).build(m, 2.6, 7.6, 8.9, SLATE)
    for i, (p, q) in enumerate(edges(ccw(block))):
        w = m.wall(p, q)
        n = int(w.length/3.1)
        for j, z in enumerate((3.4, 6.2, 9)):
            for v in range(n):
                on = (v*5+j*7+i*3) % 19 == 3
                if n > 3 and (m.detail or on):
                    w.panel(w.length*(v+.5)/n, z, .9, 1.3, LAMP if on else PANE, .06)
    for x, y, s in ((81, 61.8, 6), (68.8, 52.4, 6), (46.5, 34.5, 6)):
        m.box(x, y, 11.7, s, 1.6, .9, PALE, .62, top=PANE, bottom=False)
    m.box(57.4, 46.8, 11.7, 2.2, 2.2, 1.7, DARK, .7, bottom=False)

    g = Wing((22.4, 23.6), (66, 66)).build(m, 6.5, 5.8, 8.45, GREY)
    Wing((66, 66), (83.6, 83.2)).build(m, 8.8, 6, 8.5, RUST)
    slab(m, [(62.5, 75), (56, 69.4), (69.4, 56), (75, 62.4)], 11.8, ASPHALT, PALE)
    m.box(55.6, 70, YARD, 1.7, 1.7, 11.4, brick("8f5648"), k, top=DARK, bottom=False)
    slab(m, [(10, 19.5), (15, 16), (24, 28), (31, 40), (26.5, 44), (15.5, 33)], 8.1, ASPHALT)
    slab(m, [(27, 43.6), (46, 61.6), (50, 58), (32, 40)], 5.2, ASPHALT)
    slab(m, [(14, 17), (21, 24), (27, 27), (34, 22), (25, 12.6), (19, 11.5)], 6, SLATE)
    for off in (-3.4, 3.4):
        g.cell_lights(m, off, 5, 54, 11, LIGHT)
    for p, q in (((4, 4.4), (20, 20.6)), ((5.5, 2.4), (43, 18)), ((5.5, 0), (33, 0)), ((5.5, -2.2), (39, -16.8)), ((4, -4.6), (23, -23.5))):
        Wing(p, q).build(m, 2.6, 6.5, 7.15, RED)
    slab(m, [(12, 3.6), (33, 11.8), (33, -11), (28, -10.6), (12, -3.8)], 6.45, SLATE)


def yard(m):
    ring = [(-97.7, -97.7), (-31.4, -97.7), (-31.4, -88), (-24.5, -72), (31.2, -72), (31.2, -97.7),
            (97.9, -97.7), (97.9, 97.8), (-97.7, 97.8)]
    m.cap(ring, YARD, "b3a892")
    for p, q in zip(ring[1:5], ring[2:6]):
        w = m.wall(p, q)
        m.quad(w.pt(0, .3), w.pt(w.length, .3), w.pt(w.length, YARD), w.pt(0, YARD), RUBBLE)
    m.cap(ccw([(-31.4, -97), (31.2, -97), (31.2, -72), (-24.5, -72), (-31.4, -88)]), .3, "b9b0a0")
    # Lawns, the ball field to the north and the west service yard.
    for patch, tint in (([(16, 47), (22, 48), (52, 77), (52, 92), (16, 92)], "8b9a5e"),
                        ([(-63, 90), (-47, 73), (-40, 90)], "8b9a5e"),
                        ([(-62, 22), (-41, 22), (-51, 38), (-62, 33)], "6b6b68"),
                        ([(78, -13.5), (88, -13.5), (88, -21), (78, -17)], "8b9a5e")):
        m.cap(ccw(patch), YARD+.07, tint)
    for box, tint in (((-17.6, -84.8, 7.4, 6), "7f9158"), ((23.4, -80.6, 11, 7), "7f9158")):
        m.cap(rectangle(*box), .38, tint)
    for x, y, h in ((-51, 88, 5), (-17, 45, 5.5), (-60, -38, 5), (66, -19, 5), (24, 36, 4.5)):
        m.tree(x, y, YARD, h, "maple")

    # Two later buildings in the north-west yard.
    a = Wing((-82.6, 16.4), (-82.6, 46)).build(m, 6, 10.6, 15, SLATE, RUBBLE)
    b = Wing((-77, 23.2), (-64.6, 23.2)).build(m, 5.2, 8.2, 11.7, SLATE, RUBBLE)
    c = Wing((-43.3, 74.7), (-22.6, 83.5)).build(m, 6.2, 10.2, 13.9, SLATE, RUBBLE)
    d = Wing((-32.3, 78), (-24.7, 61)).build(m, 3.7, 10.5, 13.5, SLATE, RUBBLE)
    slab(m, [(-31.4, 63), (-19, 61), (-15.8, 50), (-23, 46.6)], 6.6, ASPHALT, brick("8f5648"))
    slab(m, [(-40, 70), (-32, 67.5), (-34, 63.6), (-39, 63.6)], 6.8, ASPHALT, RUBBLE)
    for w, side, n in ((a, 1, 7), (a, -1, 7), (b, -1, 3), (b, 1, 3), (c, 1, 5), (c, -1, 5), (d, 1, 4)):
        for z in (3.8, 7.2):
            if z+1.7 < w.eave[side > 0]:
                w.windows(m, side, z, n, 1, 1.7, n+int(z))
    if m.detail:
        for y in (17, 31, 45.3):
            m.box(-82.6, y, 14.6, 1.3, .9, 1.8, brick("8f5648"), bottom=False)
    slab(m, [(-77, -44.5), (-88.5, -55.5), (-82.5, -61.5), (-71.5, -50.5)], 8.9, LIGHT, PALE)
    slab(m, [(-90.5, -66), (-84.5, -60), (-81, -63.6), (-86.4, -69.2)], 6.6, ASPHALT)
    slab(m, rectangle(83.6, -18, 10, 5.6), 4.2, glass("8fa5a5"), PALE)

    # The planted bank and its low wall along the avenue.
    for x0, x1 in ((-93.8, -6.3), (6.9, 94.2)):
        slab(m, [(x0, -104), (x1, -104), (x1, -99), (x0, -99)], 1.15, "7d8b56", RUBBLE, 0)
        m.box((x0+x1)/2, -104, 0, x1-x0, .45, 1.35, RUBBLE, top=COPING, bottom=False)
        n = 34 if m.detail else 0
        for i in range(n):
            x = x0+1.5+(x1-x0-3)*(i+.5+.3*sin(i*2.1))/n
            if not (20.8 < abs(x) < 31.4):
                m.dome(x, -101.6+.7*sin(i*1.7), 1.1, 1.05+.3*sin(i*3.3), .95+.35*cos(i*2.7),
                       leaf(("6a7d45", "7b8a4c", "8b8a58")[i % 3]), 6, 2)
    for x in (-18, 19):
        m.light(x, -103.2, 1.7, 5.5, "ffbd78")
    for x in (-72, -48, 48, 72):
        m.light(x, -103, 1.7, 5, "ffb870")


def build(m):
    yard(m)
    perimeter(m)
    front(m)
    hub(m)
    upper_wings(m)
    low_wings(m)
