"""Enterprise Center · St. Louis. A twisted white roof floats over stone drums
and a raked glass atrium. Outline and heights are measured from USGS lidar.
"""
from math import exp, hypot
from art import along, curtain, glass, metal, warm

PLACE = dict(name="Enterprise Center", at=[-90.2026210, 38.6268198], angle=0,
             group="arena", view=[6, -10, 14, 17.75, 62, -22], detail=110,
             anchor=[0, 0, 37], replace=[])

# Coordinates below are metres in the survey frame. O is the model origin.
O = (33, -20)
GRADE = 144.26              # surveyed ground elevation at the origin
BASE = -2.6                 # Clark Avenue falls about 1.4 m below the origin
LOW, HIGH, DECK, LINK = 21.3, 24.2, 19.7, 15.7

STONE = "d3c8b4"
COPING = "e0d8c8"
JOINT = "b9af9e"
ROOFING = "d9dcdc"
RIM = metal("424c52")
PANEL = metal("a9b1b4")
RIB = metal("5b666b")
LOUVER = metal("69747a")
FIN = "8d9aa1"
SILVER = "a3adb1"
BAND = metal("2f3a42")
ATRIUM = curtain("35566a")
LOBBY = glass("29404e")
ROOM = warm("a98f6c")
BLUE = metal("275b9b")

# Quartic surface fitted to 3,752 roof returns, RMS residual 0.13 m.
FIT = {
    (0, 0): 178.135, (0, 1): 0.575, (0, 2): -7.942, (0, 3): -0.942, (0, 4): 1.405,
    (1, 0): 1.930, (1, 1): 4.317, (1, 2): 0.727, (1, 3): -1.431, (2, 0): -0.936,
    (2, 1): -0.147, (2, 2): 1.214, (3, 0): -0.102, (3, 1): -0.053, (4, 0): 0.491,
}


def spline(path, n=2):
    """Pass a smooth curve through measured edge points."""
    p = [path[0]] + path + [path[-1]]
    out = []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):
        for i in range(n):
            t = i/n
            out.append(tuple(.5*(2*b[k]+(c[k]-a[k])*t+(2*a[k]-5*b[k]+4*c[k]-d[k])*t*t +
                                 (3*b[k]-a[k]-3*c[k]+d[k])*t**3) for k in (0, 1)))
    return out + [path[-1]]


def at(path):
    return [(x-O[0], y-O[1]) for x, y in path]


SE = (88.5, -76.5)
ROOF = at([SE] + spline([
    (102, -50), (107.5, -38), (110.2, -26), (110.4, -12), (108, 0), (104.5, 10), (99.3, 20),
    (91.5, 29.3), (81, 36.2), (68, 41), (55, 42.4), (40, 40.6), (20, 35.8), (2, 31.6),
    (-11, 27.6), (-22, 20.6), (-31.5, 10.5), (-39, -1.5), (-42.5, -16), (-42, -31),
    (-37.5, -46), (-28.5, -60.5), (-15.5, -73.5), (0, -80.8), (9, -82.2)]))

# Exterior wall, counterclockwise from the raked southeast corner.
PROW = (93, -90)
EAST = at(spline([(97, -60), (104, -48), (110.3, -36), (112.4, -22), (112.2, -7.5)]))
LINKWALL = at(spline([(116.5, -6.2), (118, 1), (120.3, 9), (122.6, 16.5), (125.4, 25.5)]))
NOTCH = at(spline([(112.2, -7.5), (109.6, 5), (105, 15.5), (99, 25), (90, 34.5)]))
NORTH = at(spline([(90, 34.5), (80, 39.5), (66, 43.8), (53, 44.6), (33, 41.8), (14, 38.2), (-4, 33.3)]))
NORTHWEST = at(spline([(-4, 33.3), (-15, 29.4), (-26, 23)]))
WEST = at(spline([(-26, 23), (-36, 12.6), (-42.6, -1), (-45.2, -18), (-44, -36), (-36.5, -57)]))
SOUTHWEST = at(spline([(-36.5, -57), (-28, -69.3), (-17, -77.2)]))
SOUTH = at(spline([(-17, -77.2), (-7, -82.2), (3, -84.7), (13, -85.7)]))


def height(p):
    u, v = p[0]/75, p[1]/60
    return sum(c*u**a*v**b for (a, b), c in FIT.items())-GRADE


def inward(path, d):
    """Offset an open wall line to its left, towards the building."""
    out = []
    for i, p in enumerate(path):
        a, b = path[max(0, i-1)], path[min(len(path)-1, i+1)]
        dx, dy = b[0]-a[0], b[1]-a[1]
        k = d/hypot(dx, dy)
        out.append((p[0]-dy*k, p[1]+dx*k))
    return out


def stone(m, path, top, floor, base=BASE, joints=True):
    """One surface each for the outside, coping and parapet back."""
    back = inward(path, 1.4)
    for a, b, c, d in zip(path, path[1:], back, back[1:]):
        m.quad((*a, base), (*b, base), (*b, top), (*a, top), STONE)
        m.quad((*a, top), (*b, top), (*d, top), (*c, top), COPING)
        m.quad((*d, floor), (*c, floor), (*c, top), (*d, top), STONE)
        if m.detail and joints:
            w = m.wall(a, b)
            for z in (4.7, 7.8, 10.9, 14, 17.1, 20.2):
                w.panel(w.length/2, z, w.length, .13, JOINT)
            w.panel(w.length/2, 4.7, .13, top-4.7, JOINT, .04)
    # Close the two ends, where a neighbouring stretch can be lower.
    m.quad((*back[0], floor), (*path[0], floor), (*path[0], top), (*back[0], top), STONE)
    m.quad((*path[-1], floor), (*back[-1], floor), (*back[-1], top), (*path[-1], top), STONE)


def roof(m):
    n = len(ROOF)
    rings = [[(x*k, y*k) for x, y in ROOF] for k in (1, .8, .55, .28)]
    top = [[(*p, height(p)) for p in ring] for ring in rings]
    for a, b in zip(top, top[1:]):
        for i in range(n):
            j = (i+1) % n
            m.quad(a[i], a[j], b[j], b[i], ROOFING)
    peak = (0, 0, height((0, 0)))
    for i in range(n):
        m.tri(top[-1][i], top[-1][(i+1) % n], peak, ROOFING)
    # The shell overhangs most above the southeast corner.
    corner = ROOF[0]
    drum = []
    for x, y in ROOF:
        r = hypot(x, y)
        d = 4.3+11*exp(-(hypot(x-corner[0], y-corner[1])/31)**2)+3*(y < -50)
        drum.append((x*(1-d/r), y*(1-d/r)))
    for i in range(n):
        j = (i+1) % n
        p, q = top[0][i], top[0][j]
        low, high = (*p[:2], p[2]-.95), (*q[:2], q[2]-.95)
        m.quad(low, high, q, p, RIM)
        a, b = drum[i], drum[j]
        m.quad((*a, DECK), (*b, DECK), (*b, 23.6), (*a, 23.6), LOUVER)
        m.quad((*a, 23.6), (*b, 23.6), high, low, PANEL)
        if m.detail:
            w = m.wall(a, b)
            for z in (20.9, 22.1):
                w.panel(w.length/2, z, w.length, .16, RIB, .05)
            if i % 2 == 0:
                m.beam((*a, 23.6), low, .15, RIB, 3)


class Atrium:
    """A glass bay whose foot can sit inside its head, leaning outward."""
    def __init__(self, m, foot, head):
        self.m, self.foot, self.head = m, foot, head
        dx, dy = head[1][0]-head[0][0], head[1][1]-head[0][1]
        self.length = hypot(dx, dy)
        self.out = dy/self.length, -dx/self.length

    def pt(self, t, z, out=0):
        k = min(1, max(0, (z+1.4)/(LOW+1.4)))
        a, b = along(self.foot[0], self.foot[1], t), along(self.head[0], self.head[1], t)
        x, y = along(a, b, k)
        return x+out*self.out[0], y+out*self.out[1], z

    def panel(self, s, e, z, top, tint, out=0):
        self.m.quad(self.pt(s, z, out), self.pt(e, z, out), self.pt(e, top, out), self.pt(s, top, out), tint)

    def shelf(self, s, e, z, h, d, tint):
        self.panel(s, e, z, z+h, tint, d)
        self.m.quad(self.pt(s, z+h, d), self.pt(e, z+h, d), self.pt(e, z+h), self.pt(s, z+h), tint)
        self.m.quad(self.pt(s, z), self.pt(e, z), self.pt(e, z, d), self.pt(s, z, d), tint)


def atrium(m, foot, head, silver=(), lit=()):
    w = Atrium(m, foot, head)
    bays = max(3, round(w.length/5.7))
    w.panel(0, 1, BASE, 4.3, LOBBY)
    w.shelf(0, 1, 4.3, .75, .55, BAND)
    for i in range(4):
        w.panel(i/4, (i+1)/4, 5.05, 17.7, ATRIUM)
    w.shelf(0, 1, 17.7, LOW-17.7, .4, BAND)
    rows = 6
    rise = (17.7-5.05)/rows
    for i in range(rows):
        z = 5.05+i*rise
        if i:
            w.shelf(0, 1, z-.11, .22, .34, FIN)
        if i < len(silver):
            w.panel(0, silver[i], z+.12, z+rise*.62, SILVER, .1)
    for i in lit:
        w.panel((i+.12)/bays, (i+.88)/bays, -.9, 2.7, ROOM, .07)
    if not m.detail:
        return w
    for i in range(1, rows*2, 2):
        w.panel(0, 1, 5.05+i*rise/2, 5.05+i*rise/2+.1, FIN, .13)
    for i in range(bays*2):
        t = i/(bays*2)
        k = .045/w.length
        w.panel(t, t+2*k, 5.05, 17.7, RIB, .06)
        w.panel(t, t+3*k, -1.6, 4.3, FIN, .11)
    w.panel(0, 1, 2.8, 2.98, FIN, .12)
    for i in range(1, 6):
        z = 17.8+i*.57
        w.panel(0, 1, z, z+.09, RIB, .43)
    return w


def openings(m, path, count, z=-1.5, top=2.9, start=0):
    """Dark service and shop bays at the foot of the stone drums."""
    for i, (a, b) in enumerate(zip(path[start:], path[start+1:])):
        if i >= count:
            break
        w = m.wall(a, b)
        w.panel(w.length/2, z, w.length*.68, top-z, LOBBY, .08)
        if m.detail:
            w.box(w.length/2, top, w.length*.74, .3, .28, RIB, .14)
            for s in (.35, .5, .65):
                w.panel(w.length*s, z, .1, top-z, FIN, .1)


def build(m):
    sw, prow, bend, east = SOUTH[-1], *at([PROW, (87.5, -71)]), EAST[0]
    toe = at([(90.7, -88)])[0]
    # Main podium deck, with the lower northeast link beside it.
    m.cap([sw, prow, bend]+EAST+NOTCH[1:]+NORTH[1:]+NORTHWEST[1:]+WEST[1:]+SOUTHWEST[1:]+SOUTH[1:-1],
          DECK, "aeb2b0")
    party = at([(96, 33.5)])
    m.cap([NOTCH[0]]+LINKWALL+party+NOTCH[:0:-1], LINK, "a5a198")

    roof(m)
    stone(m, EAST, HIGH, DECK)
    stone(m, [EAST[-1]]+LINKWALL[:1], HIGH, LINK, joints=False)
    stone(m, LINKWALL, HIGH, LINK)
    stone(m, NORTH, LOW, DECK)
    stone(m, NORTHWEST, HIGH, DECK)
    stone(m, WEST, LOW, DECK)
    stone(m, SOUTHWEST, HIGH, DECK)
    stone(m, SOUTH, LOW, DECK)
    for a, b in zip(NOTCH, NOTCH[1:]):
        m.quad((*a, LINK), (*b, LINK), (*b, 20.8), (*a, 20.8), STONE)
    wall = [LINKWALL[-1]]+party+NOTCH[-1:]
    for a, b in zip(wall, wall[1:]):
        m.quad((*a, BASE), (*b, BASE), (*b, LINK), (*a, LINK), STONE)

    front = atrium(m, (sw, toe), (sw, prow), (.07, .17, .23, .17, .4, .6), (1, 2, 5, 6, 8, 11))
    atrium(m, (toe, bend), (prow, bend), lit=(1,))
    atrium(m, (bend, east), (bend, east), lit=(0,))
    # Blank blue entry pylons mark the Clark Avenue doors.
    for i in range(7):
        x, y, _ = front.pt(.2+i*.128, 0, 1)
        m.box(x, y, BASE, .85, .85, 6.6, BLUE, -.054, bottom=False)
        if i % 2:
            m.light(x, y-1.6, 2.8, 9, "ffd19a")

    # Tall ribbon window beside the opera house.
    for i, (a, b) in enumerate(zip(LINKWALL, LINKWALL[1:])):
        w = m.wall(a, b)
        w.panel(w.length/2, 5.2, w.length, 11.2, ATRIUM, .1)
        for z in ((7.4, 9.7, 12, 14.3) if m.detail else (9.7, 14.3)):
            w.panel(w.length/2, z, w.length, .2, FIN, .16)
        if m.detail:
            for j in range(2):
                w.panel(w.length*(j+.5)/2, 5.2, .1, 11.2, RIB, .13)
        # The survey records a narrow projection along the 14th Street foot.
        w.box(w.length/2, BASE, w.length+.3, 3, 3.8-BASE, STONE, 1.6, COPING)
    openings(m, SOUTHWEST+SOUTH[1:], 9)
    openings(m, EAST, 3, -1, 3.1, 1)

    # Rooftop plant under the wing, broadcast dishes and three plain flags.
    m.box(*at([(71, -71)])[0], DECK, 8, 5, 4.7, "cfd3d2", -.05)
    for x, y in at([(56, -83), (61, -83.3), (48, -82.6)]):
        m.column(x, y, DECK, .13, 1, RIB, 5)
        m.column(x, y, DECK+.8, .2, .55, "e6e8e6", 8, upper=1.05)
    for (x, y), tint in zip(at([(86.2, -86.8), (88.9, -86.6), (89, -83.3)]), ("315b91", "e4e2da", "b14a46")):
        m.beam((x, y, DECK), (x, y, 25.1), .1, "d8dcdc", 4)
        for s in (1, -1):
            a, b = (x, y, 23.7), (x+1.9, y+.5, 23.7)
            c, d = (b[0], b[1], 24.9), (x, y, 24.9)
            m.quad(*((a, b, c, d) if s == 1 else (b, a, d, c)), tint)
