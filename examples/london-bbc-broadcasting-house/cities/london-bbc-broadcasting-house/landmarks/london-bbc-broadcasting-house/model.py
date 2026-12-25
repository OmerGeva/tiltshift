"""Broadcasting House, Portland Place. The 1932 stone ship and its joined newer wings.

+Y runs up Portland Place. The clock and main door look down Regent Street.
"""
from math import atan2, cos, hypot, pi, radians, sin
from art import (along, ashlar, curtain, edges, floodlit, glass, lit, metal, pavers,
                 warm, washed)

STONE = ashlar("dcd5c3")
TRIM = ashlar("ece6d6")
SHADE = ashlar("bfb7a5")
NEW = ashlar("d9d5c9")
PANE = glass("46525a")
ROOM = warm("7f766a")
DARK = glass("2c3539")
OFFICE = curtain("4d6c74")
PALE = glass("a5cfcc")
BLUE = floodlit("3f63ff")
ROOF = metal("83868a")
FELT = "77797a"
STEEL = metal("3f4548")
MAST = metal("e9e9e4")
DIAL = washed("f3e8c8")

FLOOR = 3.5
def level(k): return 6.2+FLOOR*(k-1)

# West front, north to south, then the drum around the prow.
NORTH, EAST = 49.6, 14.4
WEST = [(-20.5, NORTH), (-20.5, 16), (-20.2, 8.5), (-19.3, .5), (-18, -7.2), (-16.4, -14.9), (-12.7, -22.7)]
HUB = (1.2, -20.7)
R, FRONT = 13.2, radians(246)


def drum(r, a=194, b=360, n=14):
    return [(HUB[0]+r*cos(radians(a+(b-a)*i/n)), HUB[1]+r*sin(radians(a+(b-a)*i/n))) for i in range(n+1)]


# Courtyard: the U of glass, then the stone prow of the John Peel Wing.
BEND = [(14.5, 13), (14.9, 17), (16.1, 20.2), (18, 22.2), (20.3, 22.8), (22.6, 22), (24.5, 19.8),
        (25.7, 16.5), (26.7, 12), (27.7, 6.5), (28.5, 1), (29.3, -5)]
PEEL = [(29.3, -5), (31, -17), (31.9, -20.4), (33.7, -23), (36.6, -24.5), (40.3, -24.6), (73.7, -23.9)]
NORTHWEST, NORTHEAST = (-20.5, 83.4), (56.7, 83.4)
CAMPUS = WEST+drum(R)+[(EAST, 13)]+BEND+PEEL[1:]+[(73.7, 5.9), (56.7, 5.9), NORTHEAST, NORTHWEST]

PLACE = dict(name="Broadcasting House", at=[-0.1437, 51.5185], angle=15.6,
             group="attraction", view=[8, 8, 13, 17.95, 57, 12], detail=95,
             replace=[CAMPUS],
             lot=dict(ground=[(-21.5, 84.4), (-21.5, 8), (-19, -7.5), (-17.3, -15.5), (-13.4, -23.8),
                              (-9.8, -30.6), (-4, -35.1), (3, -35.4), (10, -32.9), (15, -27.5), (31, -23.5),
                              (33.5, -23.4), (36.5, -24.65), (40.3, -24.72), (73.9, -24.02), (74.7, 6.9), (57.7, 6.9), (57.7, 84.4)],
                      surface="plaza"))


class Path:
    """A facade line with its outside on the right."""
    def __init__(self, points):
        self.p, self.at = points, [0]
        for a, b in zip(points, points[1:]):
            self.at.append(self.at[-1]+hypot(b[0]-a[0], b[1]-a[1]))
        self.length = self.at[-1]

    def xy(self, s, out=0):
        i = max(0, min(len(self.p)-2, sum(q <= s for q in self.at)-1))
        a, b = self.p[i], self.p[i+1]
        d = self.at[i+1]-self.at[i]
        x, y = along(a, b, (s-self.at[i])/d)
        return x+out*(b[1]-a[1])/d, y-out*(b[0]-a[0])/d

    def cut(self, s, e, out=0):
        stops = [s]+[q for q in self.at if s+.4 < q < e-.4]+[e]
        return [self.xy(q, out) for q in stops]

    def pane(self, m, s, z, w, h, tint, out=.07):
        wall = m.wall(self.xy(s-w/2), self.xy(s+w/2))
        wall.panel(wall.length/2, z, w, h, tint, out)

    def slab(self, m, s, e, z, top, tint, out, back=0, cap=None, bottom=False):
        ring = self.cut(s, e, out)+self.cut(s, e, back)[::-1]
        m.prism(ring, z, top, tint, cap=cap, bottom=bottom)

    def lip(self, m, s, e, z, h, out, tint=TRIM):
        """A string course needs only its face and its top."""
        a, b = self.cut(s, e, out), self.cut(s, e)
        for i in range(len(a)-1):
            m.quad((*a[i], z), (*a[i+1], z), (*a[i+1], z+h), (*a[i], z+h), tint)
            m.quad((*a[i], z+h), (*a[i+1], z+h), (*b[i+1], z+h), (*b[i], z+h), tint)

    def rail(self, m, s, e, z, out=-.35):
        if m.detail:
            line = self.cut(s, e, out)
            for h in (.5, 1.05):
                for a, b in zip(line, line[1:]):
                    m.wire((*a, z+h), (*b, z+h), .035, STEEL)
            n = max(1, round((e-s)/2))
            for i in range(n+1):
                q = self.xy(s+(e-s)*i/n, out)
                m.wire((*q, z), (*q, z+1.05), .03, STEEL)


def room(i, k, salt=0):
    """The same occupied rooms at both scales."""
    return ROOM if (i*i*13+i*29+k*k*17+k*41+i*k*7+salt*3) % 31 < 5 else PANE


def portland(m, west):
    """Thirty-odd bays: a tower, five bays, fifteen, five, a tower."""
    n = west.length
    a, b = 19.6, n-19.6
    for s, e in ((0, 7.9), (n-8.3, n)):
        west.slab(m, s, e, 0, 31.9, STONE, .65, -4.5)
        west.slab(m, s+.6, e-.6, 31.9, 33, TRIM, .3, -4)
        mid = (s+e)/2
        for k in range(1, 8):
            for i, t in enumerate((-1.75, 0, 1.75)):
                if m.detail or t == 0 or room(i, k, s) is ROOM:
                    west.pane(m, mid+t, level(k)+.75, 1.15 if t else 1.35, 2 if k < 6 else 1.6,
                              room(i, k, int(s)), .72)
        west.pane(m, mid, .3, 4.6, 3.7, DARK, .72)
        west.pane(m, mid, 4.3, 3, 1.4, TRIM, .8)
        x, y = west.xy(mid, -.8)
        m.beam((x, y, 33), (x, y, 41.2), .09, MAST, 4)
        flag(m, x, y, 38.6)
    bays = [(8.6, 0)]+[(10.4+2.3*i, 1+i) for i in range(4)]
    bays += [(a+1.15+(b-a-2.3)*i/14, 5+i) for i in range(15)]
    bays += [(n-s, 24-i) for s, i in bays[:5]]
    for s, i in bays:
        slit = i in (0, 24)
        for k in range(1, 8):
            h = 2.25 if k < 6 else 1.65
            west.pane(m, s, level(k)+.7, .75 if slit else 1.3, h, room(i, k))
            if m.detail and not slit:
                west.pane(m, s, level(k)+.7+h*.62, 1.3, .07, TRIM, .11)
        if not slit and not 5 <= i < 20:
            west.pane(m, s, 31.05, 1.2, 1.35, room(i, 8), -1.93)
    # Shop-sized panes at the pavement. The middle opening is a service door.
    for i in range(7):
        s = a+2.6+(b-a-5.2)*i/6
        west.pane(m, s, .1 if i == 3 else 1.1, 2.2 if i == 3 else 3.7, 3.2 if i == 3 else 4,
                  DARK if i in (0, 3, 4) else ROOM if i == 5 else PANE)
        if m.detail and i != 3:
            for t in (-.62, .62):
                west.pane(m, s+t, 1.1, .09, 4, TRIM, .11)
            west.pane(m, s, 3.8, 3.7, .09, TRIM, .11)
    for s in (10.7, 15.2, n-15.2, n-10.7):
        west.pane(m, s, 1.1, 3.3, 4, PANE)
    for z, h, out in ((5.75, .3, .16), (level(2)+3.05, .25, .16), (level(7)-.3, .28, .2), (30.7, .75, .22)):
        west.lip(m, 7.9, n-8.3, z, h, out)
    # The long balcony, on brackets. Its carved birds are left as plain stone.
    west.slab(m, a-.5, b+.5, 13.1, 14.35, TRIM, 1.35, 0, bottom=True)
    if m.detail:
        for i in range(12):
            s = a+1.6+(b-a-3.2)*i/11
            west.slab(m, s-.25, s+.25, 12.55, 13.1, SHADE, 1, 0, cap=False)
    # Set-back attic, with seven round windows in its taller centre.
    west.slab(m, 6, n-6.5, 30.7, 33.3, STONE, -2, -10, cap=ROOF)
    west.slab(m, a-.2, b+.2, 30.7, 33.75, STONE, -.35, -9, cap=ROOF)
    west.slab(m, a+1, b-1, 33.75, 34.35, TRIM, -.7, -4)
    for i in range(7):
        s = a+3+(b-a-6)*i/6
        wall = m.wall(west.xy(s-1, -.35), west.xy(s+1, -.35))
        sides = 12 if m.detail else 6
        for r, out, tint in ((.98, .07, TRIM), (.68, .14, room(i, 9, 2))):
            ring = [wall.pt(1+r*cos(2*pi*j/sides), 32.35+r*sin(2*pi*j/sides), out) for j in range(sides)]
            for j in range(1, sides-1):
                m.tri(ring[0], ring[j], ring[j+1], tint)
    west.rail(m, 8, a-.4, 31.4)
    west.rail(m, b+.4, n-8.4, 31.4)
    # Small aerial above the north end of the raised attic.
    x, y = west.xy(a+3, -3)
    m.beam((x, y, 34.3), (x, y, 39.8), .16, MAST, 4, .06)
    for z, w in ((36.4, 1.5), (37.5, 1.2), (38.7, .8)):
        m.wire((x-w, y, z), (x+w, y, z), .035, MAST)


def flag(m, x, y, z):
    def cloth(u, v, w, h, tint, d):
        m.quad((x+.1+u, y-d, z+v), (x+.1+u+w, y-d, z+v), (x+.1+u+w, y-d, z+v+h), (x+.1+u, y-d, z+v+h), tint)
    cloth(0, 0, 3, 1.7, "31466f", 0)
    for d in (-.02, .02):
        for v, w in ((0, 1.7), (1.7, 0)):
            m.quad((x+.1, y-d, z+v), (x+.55, y-d, z+v), (x+3.1, y-d, z+w), (x+2.65, y-d, z+w), "e8e5dd")
    for d in (-.05, .05):
        cloth(0, .56, 3, .58, "e8e5dd", d)
        cloth(1.2, 0, .6, 1.7, "e8e5dd", d)
        cloth(0, .69, 3, .32, "b23a3a", 2*d)
        cloth(1.34, 0, .32, 1.7, "b23a3a", 2*d)


def prow(m):
    n = (cos(FRONT), sin(FRONT))
    t = (-n[1], n[0])
    turn = atan2(t[1], t[0])

    def on(s, d):
        return HUB[0]+t[0]*s+n[0]*d, HUB[1]+t[1]*s+n[1]*d

    def block(s, d, z, w, deep, h, tint, top=None):
        m.box(*on(s, d-deep/2), z, w, deep, h, tint, turn, top, bottom=False)

    def face(s, d, z, w, h, tint):
        wall = m.wall(on(s-w/2, d), on(s+w/2, d))
        wall.panel(w/2, z, w, h, tint, .06)

    # Drum windows. The second storey is a blank band, as on the real front.
    for r, floors in ((R, (0, 2, 3, 4)), (R-1.7, (5, 6))):
        arc = Path(drum(r, n=28))
        per = r*pi/180
        for j, a in enumerate((202, 211.5, 221, 271, 282, 293, 304, 315, 327, 339, 351)):
            s = (a-194)*per
            for k in floors:
                if k == 0:
                    arc.pane(m, s, 1.1, 1.5, 3.9, ROOM if j in (3, 4, 6) else PANE)
                    if m.detail:
                        for dz in (2.3, 3.6):
                            arc.pane(m, s, dz, 1.5, .08, TRIM, .11)
                else:
                    h = 2.2 if k < 5 else 1.65
                    arc.pane(m, s, level(k)+.7, 1.4, h, room(j, k, 5))
                    if m.detail:
                        arc.pane(m, s, level(k)+.7+h*.62, 1.4, .07, TRIM, .11)
        end = arc.length
        if r == R:
            arc.lip(m, 0, end, 5.75, .3, .16)
            arc.lip(m, 0, end, 19.75, 1.1, .3)
            arc.rail(m, 0, end, 20.85, .1)
        else:
            arc.lip(m, 0, end, 26.85, 1.1, .25)
            arc.rail(m, 0, end, 27.95, .05)

    # Stepped clock tower, narrowing twice.
    d = R+.85
    block(0, d, 0, 8.7, 5, 24.9, STONE, TRIM)
    block(0, d-.25, 24.9, 7, 5, 4.6, STONE, TRIM)
    block(0, d-.15, 29.5, 4.9, 4.9, 4.85, TRIM, ROOF)
    if m.detail:
        for s in (-3.1, -2.75, 2.75, 3.1):
            face(s, d-.12, 25.4, .16, 3.9, SHADE)
        for s in (-2.18, 2.18):
            for i in range(5):
                face(s, d-.1, 30.6+i*.55, .42, .25, SHADE)
    face(0, d, .15, 6, 6.2, DARK)
    if m.detail:
        for s in (-1, 1):
            face(s, d+.04, .15, .12, 4.4, metal("8a7a5c"))
        face(0, d+.04, 4.5, 6, .14, metal("8a7a5c"))
    for s in (-3.65, 3.65):
        block(s, d+.35, 4.4, .95, .4, 2.3, TRIM)
    block(0, d+.75, 6.7, 9, .8, 1.35, TRIM)
    # The niche stays empty. The Gill figures are later than the artwork cutoff.
    face(0, d, 8.05, 4.1, 5.4, TRIM)
    face(0, d+.05, 8.05, 2, 5, SHADE)
    block(0, d+1, 13.5, 5.6, 1.05, 1.15, TRIM)
    for k in range(3, 8):
        z = level(k)+(.75 if k > 3 else 1.05)
        for i, s in enumerate((-2.9, -1.35, 0, 1.35, 2.9)):
            if k > 4 and i in (0, 4):
                continue
            w = 1.2 if i == 2 else .6
            face(s, d if k < 7 else d-.2, z, w, 1.75, room(i, k, 9))
    # Oval clock, no lettering.
    q = d-.09
    face(0, q, 30.5, 3.6, 3, SHADE)
    wall = m.wall(on(-2, q), on(2, q))
    def dial(a, k, out):
        return wall.pt(2+1.45*k*sin(a), 32+1.08*k*cos(a), out)
    sides = 24 if m.detail else 12
    for i in range(sides):
        p, r = 2*pi*i/sides, 2*pi*(i+1)/sides
        m.quad(dial(r, 1, .13), dial(p, 1, .13), dial(p, .66, .13), dial(r, .66, .13), DIAL)
    for a, k, w in ((radians(305), .5, .07), (radians(54), .82, .055)):
        m.wire(dial(a, -.1, .22), dial(a, k, .22), w, lit("e7bf61"))
    face(0, q, 29.6, 4.6, .55, TRIM)
    m.light(*on(0, d+2.5), 4.5, 7, "ffcf95")
    m.light(*on(0, d+2), 32, 4, "ffdca8")

    # Tapered lattice mast.
    c = on(0, d-2.6)
    foot, head, z0, z1 = .85, .26, 34.35, 44.7
    def leg(i, z):
        r = foot+(head-foot)*min(1, ((z-z0)/(z1-z0))**.72)
        a = turn+pi/4+i*pi/2
        return c[0]+r*cos(a), c[1]+r*sin(a), z
    stops = [z0, 36, 37.6, 39.2, 40.8, 42.2, 43.5, z1] if m.detail else [z0, 37.6, 41, z1]
    for i in range(4):
        for a, b in zip(stops, stops[1:]):
            m.wire(leg(i, a), leg(i, b), .085, MAST)
            m.wire(leg(i, a), leg(i+1, b), .05, MAST)
            if m.detail:
                m.wire(leg(i+1, a), leg(i, b), .05, MAST)
    m.box(*c, z1, .85, .85, .3, MAST, turn)
    return on


def old_house(m):
    west = Path(WEST)
    m.prism(WEST+drum(R)+[(EAST, NORTH)], 0, 20.2, STONE, cap=ROOF)
    m.prism(WEST+drum(R-1.7)+[(EAST-.2, -20.6), (EAST-.2, NORTH)], 20.2, 27.2, STONE, cap=ROOF)
    m.prism(WEST+[(-10.6, -23.2), (-3.2, -26.5), (0, -19), (EAST-.2, -13), (EAST-.2, NORTH)],
            27.2, 30.7, STONE, cap=ROOF)
    portland(m, west)
    on = prow(m)
    # Flat attic wall beside the clock, and the dark pavilion across from it.
    m.prism([(-12.2, -19), (-10.6, -23.2), (-3.2, -26.5), (0, -19), (0, -9), (-9, -9)], 30.7, 33.9, STONE, cap=ROOF)
    wall = m.wall((-10.6, -23.2), (-3.2, -26.5))
    for i in range(3):
        for z in (28.1, 31.4):
            wall.panel(2.2+i*1.8, z, 1.1, 1.5, room(i, int(z), 3))
    m.prism([(-1, -25.2), (4.5, -26.3), (9.4, -23), (11.4, -17.5), (11.4, -12.5), (0, -18)], 27.2, 30.3, DARK, cap=False)
    m.prism([(-1.2, -25.9), (4.8, -27.1), (10.2, -23.4), (12.2, -17.4), (12.2, -12.5), (0, -17.8)], 30.3, 30.75,
            STEEL, cap=ROOF, bottom=True)
    m.box(14.6, -16.4, 20.4, 2.4, .9, 12.6, NEW)
    # Studio tower, plant and terrace kit.
    m.box(2.6, 11, 30.7, 14, 17, 3.2, NEW, top=ROOF)
    m.box(3.5, 32, 30.7, 13, 15, 2.5, metal("a9aeae"), top=ROOF)
    if m.detail:
        for x, y in ((-1, 6), (5.5, 7), (2, 16)):
            m.box(x, y, 33.9, 2.6, 2, .45, metal("9ba0a1"))
        for i in range(4):
            m.box(3.5, 26.7+i*3.4, 33.2, 10.5, 1.5, .4, STEEL, bottom=False)

    # Courtyard side: stone to the fourth floor, then the glass that replaced the slate slope.
    east = Path([(EAST, -20.7), (EAST, 21.5)])
    for i in range(16):
        s = 2.4+i*2.36
        for k in range(1, 5):
            east.pane(m, s, level(k)+.75, 1.25, 2, room(i, k, 13))
            if m.detail:
                east.pane(m, s, level(k)+1.95, 1.25, .07, TRIM, .11)
    for i in range(8):
        east.pane(m, 4.5+i*4.2, .3, 2.7, 3.9, ROOM if i in (4, 5) else DARK)
    east.lip(m, 0, 38, 5.75, .3, .16)
    m.quad((EAST+.1, -12, 20.6), (EAST+.1, 21, 20.6), (EAST+.1, 21, 31.3), (EAST+.1, -12, 31.3), OFFICE)
    m.quad((EAST-.3, -12, 31.3), (EAST+.1, -12, 31.3), (EAST+.1, 21, 31.3), (EAST-.3, 21, 31.3), STEEL)
    for k in range(4):
        z = 19.7+k*3.15
        for j, (s, e) in enumerate(((-15.8, -6), (-6, 4), (4, 14), (14, 20.5))):
            if (j, k) in ((1, 1), (2, 2)):
                s += 4
            screen(m, (EAST+1.15, s), (EAST+1.15, e), z, 2.05 if k < 3 else 2.5, (j+k) % 3 == 0)
    canopy(m, [(EAST, -11), (EAST, 13.5)], 3)
    return on


def screen(m, a, b, z, h, glow=False):
    """One frameless sheet, a hand's width off the wall, with its courtyard lamp line."""
    wall = m.wall(a, b)
    wall.panel(wall.length/2, z, wall.length, h, PALE, 0)
    if glow:
        wall.panel(wall.length/2, z+.12, wall.length*.8, .34, BLUE, .05)
    if m.detail:
        n = max(1, round(wall.length/2.5))
        for i in range(1, n):
            wall.panel(wall.length*i/n, z, .06, h, STEEL, .04)


def canopy(m, line, reach):
    path = Path(line)
    path.slab(m, 0, path.length, 5.05, 5.3, metal("9eb3b2"), reach, .1, bottom=True)
    if m.detail:
        n = round(path.length/3)
        for i in range(n+1):
            s = path.length*i/n
            a, b = path.xy(s, .1), path.xy(s, reach+.4)
            m.beam((*a, 5.6), (*b, 5.42), .09, STEEL, 4)


def new_wings(m):
    bend, peel = Path(BEND), Path(PEEL)
    north = [(-20.5, NORTH), (EAST, NORTH)]+BEND[:8]+[(56.7, 16.5), NORTHEAST, NORTHWEST]
    south = [BEND[9], *BEND[10:], *PEEL[1:], (73.7, 5.9), (56.7, 5.9)]
    link = [(-20.5, NORTH), (EAST, NORTH)]+BEND+PEEL[1:]+[(73.7, 5.9), (56.7, 5.9), NORTHEAST, NORTHWEST]
    m.prism(north, 0, 7, NEW, cap=False)
    m.prism(south, 0, 7, NEW, cap=False)
    m.prism(link, 7, 27.3, NEW, cap=ROOF, bottom=True)
    # Upper floors step back from the church, and a dark top storey sits under a thin roof.
    upper = [(-20.5, NORTH), (EAST, NORTH)]+BEND[:10]+[(56.7, 6.5), NORTHEAST, NORTHWEST]
    m.prism(upper, 27.3, 31.2, NEW, cap=ROOF)
    crown = [(-16, NORTH), (EAST, NORTH), (15.5, 23.5), (20.3, 25), (26, 22), (30, 9), (53, 9), (53, 80), (-16, 80)]
    m.prism(crown, 31.2, 33.3, DARK, cap=False)
    lid = [(-17.3, NORTH), (14.2, NORTH), (14.7, 21.8), (20.3, 23.2), (25.2, 20.4), (28.8, 7.8), (54.3, 7.8), (54.3, 81.3), (-17.3, 81.3)]
    m.prism(lid, 33.3, 33.7, metal("b9bfbf"), cap=ROOF, bottom=True)
    m.box(38, 48, 33.7, 24, 38, 1.9, metal("c3c7c5"), top=ROOF)
    m.box(4, 66, 33.7, 24, 16, 1.7, metal("c3c7c5"), top=ROOF)
    if m.detail:
        for i in range(9):
            m.box(38, 32+i*4, 35.6, 21, 1.7, .35, STEEL, bottom=False)
        for x in (21, 24.4, 27.8):
            m.column(x, 73, 35.1, .12, 1, STEEL, 5)
            m.lathe(x, 73, [(.2, 36), (1.35, 36.7)], metal("eceeea"), 10)

    # Glass U: a wall of offices with frameless sheets hung in front.
    for a, b in zip(BEND, BEND[1:]):
        wall = m.wall(a, b)
        top = 31.2 if b[1] > 6 else 27.3
        z = 5.6 if a[1] > 16 else 7
        wall.panel(wall.length/2, z, wall.length, top-z, OFFICE, .06)
    n = len(BEND)-1
    for k in range(7):
        z = 6.4+k*FLOOR
        for i in range(n):
            if i in (3, 4) and k % 2 == 0 or (i*5+k*3) % 13 == 4 or k == 6 and i > 8:
                continue
            h = 2.2 if (i+k) % 5 else 1.5
            screen(m, bend.xy(bend.at[i], .85), bend.xy(bend.at[i+1], .85), z, h, (i+2*k) % 5 < 3)
    # Stone bay fronts in the middle, and the blank panel above the doors.
    s = bend.at[4]
    for z in (11.2, 18.2, 25.2):
        bend.slab(m, s-1.5, s+1.5, z, z+1.2, NEW, 1.5, .1, bottom=True)
    bend.slab(m, s-3.3, s+3.3, 6.2, 8.2, metal("dfe5e3"), 1.1, .9, bottom=True)
    for i in range(3, 6):
        bend.pane(m, (bend.at[i]+bend.at[i+1])/2, .2, 2.4, 4.5, ROOM if i != 4 else DARK, .1)
    canopy(m, BEND[1:7], 2.6)
    canopy(m, BEND[9:], 2.6)
    x, y = 20.3, 17.5
    m.light(x, y, 4.5, 11, "ffd2a0")
    m.light(23, 6, 9, 12, "4f6fff")

    # John Peel Wing: sheer stone, deep square openings and a swept eave.
    for i, k in ((0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4), (1, 5)):
        peel.pane(m, 3.4+i*5.6, 7.6+(k-1)*3.9, 1.3+i*.9, 1.6, ROOM if (i, k) == (1, 3) else DARK)
    peel.pane(m, 9, 1, 2.6, 7.2, OFFICE)
    face = peel.at[4]
    peel.pane(m, face, 6.5, 2.6, 6.6, OFFICE, .12)
    for t in (-3.4, -2.6, 2.6, 3.4):
        peel.pane(m, face+t, 6.5, .35, 2.6, DARK, .14)
    for z, w in ((15.5, 5), (19.3, 6.6)):
        peel.slab(m, face-w/2, face+w/2, z, z+1.6, DARK, .12, 0)
        peel.lip(m, face-w/2-.3, face+w/2+.3, z+1.6, .3, .7)
    peel.slab(m, face-1.2, face+1.2, 22, 27.9, OFFICE, .8, 0, bottom=True)
    if m.detail:
        for z in (6.3, 10.2, 14.1, 21.7):
            peel.lip(m, 0, 20, z, .1, .06, SHADE)
    peel.slab(m, 3, peel.length, 27.3, 27.75, metal("a8a9a4"), 1.1, -7, bottom=True)
    m.box(51, -7, 27.3, 34, 17, 3.6, NEW, top=ROOF)
    m.box(50, -7, 30.9, 24, 11, 1.1, STEEL, top=ROOF)
    for i in range(11):
        for k in range(1, 6):
            x = peel.at[-2]+2.5+i*2.9
            peel.pane(m, x, 3.9*k+3.6, 1.7, 1.5, room(i, k, 6))

    # The three street fronts are stone grids with recessed offices.
    street(m, Path([NORTHWEST, (-20.5, NORTH)]), 8, 1.5, 5.8)
    street(m, Path([NORTHEAST, NORTHWEST]), 18, 1.5, 1.5)
    street(m, Path([(56.7, 17), NORTHEAST]), 15, 1, 1.5)
    street(m, Path([(73.7, -23.9), (73.7, 5.9)]), 7, 1, 1, 6)
    street(m, Path([(73.7, 5.9), (56.7, 5.9)]), 4, 1, 1, 6)
    # Tall glazed joint between the old stone and the new.
    joint = Path([(-20.5, NORTH+5), (-20.5, NORTH)])
    joint.slab(m, .4, 4.8, 4.5, 30.4, OFFICE, .5, 0, cap=STEEL, bottom=True)


def street(m, path, bays, start, stop, floors=8):
    step = (path.length-start-stop)/bays
    for i in range(bays):
        s = start+step*(i+.5)
        for k in range(floors):
            z = 1 if k == 0 else 5.3+(k-1)*3.75
            if z+2 > 30:
                continue
            tint = room(i, k, int(path.length))
            path.pane(m, s, z, step*.62, 2.9 if k == 0 else 1.95, tint)
            if m.detail and k:
                path.pane(m, s+step*.1, z, .1, 1.95, STEEL, .1)
    if m.detail:
        for k in range(1, 8, 2):
            path.lip(m, 0, path.length, 4.75+(k-1)*3.75, .16, .12, SHADE)


def build(m):
    old_house(m)
    new_wings(m)
    for x, y in ((-24, 0), (-22, 25), (-21.8, 42)):
        m.light(x+2, y, 4, 7, "ffcd92")
