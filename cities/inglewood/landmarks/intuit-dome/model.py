"""Intuit Dome · Inglewood, California.

Metres from the centre of the measured shell. Heights were surveyed above 27.0 m
(plaza level); BASE lifts them from the map's 26.6 m ground at the origin.
"""
from math import atan2, cos, hypot, pi, sin, tau
from art import clear_glass, curtain, glass, lit, metal, warm, washed

PLACE = dict(name="Intuit Dome", at=[-118.342268, 33.943754], angle=0,
             group="attraction", view=[0, 0, 14, 17.55, 56, 122], detail=70,
             anchor=[0, 0, 42], replace=[])

BASE = .4
A, B = 114.2, 76.1       # semi axes at the widest level, 16 m up
CX = 12.9                # the roof ring sits east of the shell's centre
RA, RB = 63.8, 55.5      # roof ring semi axes
N = 48
# Shell height by normalised plan radius, median of the survey's top returns
PROFILE = [(0, 37.3), (.2, 37.15), (.3, 36.95), (.4, 36.65), (.5, 35.95), (.6, 34.6),
           (.7, 32.7), (.8, 30.3), (.9, 26.4), (.95, 23.2), (.985, 19.6), (1, 16)]
# Below the widest line the skin tucks back in
SKIRT = [(4.2, .962), (9.6, .989)]
LEVELS = [0, .05, .14, .26, .40, .56, .75, 1]

# Centres of the solar arrays, found as raised patches in the 2023 survey
SOLAR = [
    (-46.3,-6), (-46.3,4.2), (-44.3,15.9), (-44.1,-16.7), (-43.6,-0.4), (-42.5,9.8), (-42.1,-10.8), (-40.5,20.3),
    (-40.3,26.1), (-40.2,-26.8), (-39.8,-5.3), (-39,4.4), (-38.6,-20.5), (-38.1,14.1), (-37,-14.6), (-36,8.7),
    (-35.6,-0.5), (-35.1,-9.3), (-34.8,28.9), (-34.3,-29.8), (-34.1,22.9), (-34,34.8), (-33.6,-35.6), (-33.5,-23.6),
    (-32.9,17.3), (-32.2,-18), (-31.9,3.7), (-31.4,-4.5), (-30.6,11.9), (-30.1,-12.7), (-29,25.4), (-28.9,-31.9),
    (-28.9,31), (-28.8,-26.4), (-28.4,-38.2), (-28.1,-0.4), (-27.9,36.6), (-27.5,7.2), (-27.4,-20.4), (-27.2,19.5),
    (-26.7,-7.9), (-25.8,42), (-25.7,-15.4), (-25.6,14.6), (-24.1,3.1), (-24,-3.8), (-23.4,-33.5), (-23.4,-27.8),
    (-23.3,32.3), (-23.2,9.9), (-23.1,26.7), (-22.6,-22.4), (-22.5,-39.3), (-22.2,21.3), (-22.1,-10.2), (-21.9,37.6),
    (-21.3,-17.4), (-20.6,16.3), (-20.5,5.8), (-20.3,-0.4), (-19.6,42.7), (-19.3,-6.5), (-18.8,11.8), (-18.4,-29),
    (-18.1,-23.7), (-17.9,-34.2), (-17.5,-12.3), (-17.2,-18.7), (-17.2,26.9), (-16.9,32.1), (-16.7,-39.8), (-16.7,2.8),
    (-16.6,8.1), (-16.5,21.7), (-16.4,47.7), (-15.8,-2.6), (-15.7,37), (-14.7,-7.8), (-14.5,16.4), (-13.6,42.2),
    (-13.4,-24.4), (-13.2,-29), (-13,-12.8), (-12.6,-19), (-12.6,12.9), (-12.5,-34.4), (-12.3,27.2), (-11.8,32.2),
    (-11.4,21.8), (-11.2,47.6), (-11.1,-39.4), (-10.4,37), (-9.9,17.3), (-8.5,-23.4), (-8.4,-28.8), (-8.2,-19.2),
    (-8.1,41.5), (-7.6,-33.8), (-7,25.8), (-6.6,30.8), (-6.4,21.3), (-5.9,-38.5), (-5.2,46.1), (-5.1,35.7),
    (-4.3,-22.8), (-3.6,-27.6), (-3,-32.5), (-2.9,40.3), (-2.7,25.1), (-1.8,29.4), (-1.7,50.1), (-1.1,-37),
    (-0.4,34.1), (-0.3,-25.8), (0.1,44.2), (1.1,-30.7), (1.7,38.5), (1.8,28.3), (2.9,-35.4), (3.3,32.5),
    (3.5,49.1), (3.7,-50.4), (4.7,-28), (4.8,42.9), (5.8,36.6), (7,-32.4), (8,28.1), (8.4,47.1),
    (8.6,-47.6), (9,40.8), (9.7,32.2), (9.8,-29.5), (12.7,44.1), (12.7,50), (12.9,36), (13,29),
    (13.1,-50.5), (13.1,-44.2), (15.7,32.4), (16.3,40), (16.9,-41.2), (17.2,47.5), (17.5,-47.8), (18.6,28.1),
    (19.6,35.6), (19.9,-37.1), (20.6,42.7), (21.3,-44.2), (21.9,31.4), (22,50), (22.3,-32.6), (22.4,-50.5),
    (23.4,-28.2), (23.9,39), (24,27.4), (24.4,-40.3), (25.7,45.9), (26.1,-46.6), (26.2,34.7), (26.5,-35.1),
    (27.8,-25.1), (27.9,-29.9), (27.9,30.4), (28.7,41.2), (28.9,25.1), (29.3,-42.5), (31.3,-37), (31.3,37.2),
    (31.3,48), (31.9,-48.9), (32,-21.7), (32.6,-31.8), (32.6,-26.4), (32.9,32.4), (33.4,27.4), (34.1,22.8),
    (34.2,42.9), (34.4,-43.6), (35.5,-17.5), (36.4,17.3), (36.5,38.4), (36.8,-22), (36.9,-38.4), (37,48.8),
    (37.4,-49.2), (37.7,-32.9), (37.7,-27.3), (38,33.4), (38.2,23.2), (38.3,-13.4), (38.3,28.3), (39.1,12.6),
    (39.8,44.1), (40.4,-44.4), (40.4,-8.2), (40.6,7.2), (40.8,-17.5), (41.1,17.5), (42,38.8), (42.1,-22.6),
    (42.2,-38.9), (42.4,2.2), (43.1,-33.2), (43.1,-27.7), (43.1,33.3), (43.2,23), (43.7,28.4), (43.9,-3.3),
    (44,-12.2), (44,12), (45.2,6), (45.8,44), (46.4,-44.3), (46.6,-16.8), (46.6,16.7), (47.1,-6.5),
    (47.1,-0.2), (47.5,38.1), (47.8,-38.3), (48,-21.9), (48.5,22.2), (48.6,32.8), (48.8,-27.4), (48.8,10),
    (49,27.5), (49.1,-33.1), (50.5,-10.8), (50.7,3.4), (51.1,-3.5), (51.3,42.4), (51.4,15), (51.8,-42.1),
    (52.9,-15.6), (53.6,37.3), (53.8,7.7), (53.8,20.5), (54.1,31.4), (54.3,-37.7), (54.4,25.8), (54.5,-20.8),
    (54.7,-7.9), (55,-31.7), (55,0), (55.2,-26.3), (56.6,12.5), (57.9,-12.9), (58.5,4.4), (58.6,-4.3),
    (58.9,17.9), (59.5,35.3), (59.6,-35.2), (59.8,23.5), (59.9,-18.1), (60.3,-23.8), (60.3,29.5), (60.9,-29.9),
    (61.2,9.1), (61.4,-0), (61.6,-9.2), (63.9,14.4), (64,-14.6), (64.7,4.8), (65.1,-4.9), (65.4,20.4),
    (65.7,26.6), (66,-20.7), (66.1,-26.5), (68.4,10.5), (68.7,-10.5), (68.8,-0.1), (69.8,-16.2), (69.9,16.3),
    (71.1,-5.3), (71.1,5.5),
]


def height(x, y):
    q = hypot(x/A, y/B)
    for (a, u), (b, v) in zip(PROFILE, PROFILE[1:]):
        if q <= b:
            return BASE+u+(v-u)*(q-a)/(b-a)
    return BASE+16


def node(j, i):
    """Row j runs from the skirt to the roof ring. Odd rows shift by half a bay."""
    a = tau*(i+.5*(j % 2))/N
    if j < len(SKIRT):
        z, k = SKIRT[j]
        return A*k*cos(a), B*k*sin(a), BASE+z
    t = LEVELS[j-len(SKIRT)]
    x, y = CX*t+(A+(RA-A)*t)*cos(a), (B+(RB-B)*t)*sin(a)
    return x, y, height(x, y)


ROWS = len(SKIRT)+len(LEVELS)


def raised(p, d):
    """Offset a point on the shell outward."""
    x, y, z = p
    q = hypot(x/A, y/B)
    k = max(0, q-.6)/.4
    r = hypot(x, y) or 1
    return x+d*k*x/r, y+d*k*y/r, z+d*(1-k*.8)


def zone(p):
    """Where the finished skin is open, sheer or solid. Reviewed against photos."""
    x, y, z = p
    a = atan2(y/B, x/A) % tau*180/pi
    if 130 < a < 157 and z < 25:
        return "open"
    if 118 < a < 243 and x < -46:
        return "sheer"
    return "solid"


def roofline(m):
    """Roof membrane, white upstand ring, blue disc and solar field."""
    pale = "d2d0c9"
    rings = [[node(ROWS-1, i) for i in range(N)]]
    for r in (.78, .58):
        rings.append([(CX+RA*r*cos(a), RB*r*sin(a), height(CX+RA*r*cos(a), RB*r*sin(a)))
                      for a in (tau*(i+.5*((ROWS-1) % 2))/N for i in range(N))])
    rings.append([(CX+25*cos(a), 25*sin(a), BASE+36.55)
                  for a in (tau*(i+.5*((ROWS-1) % 2))/N for i in range(N))])
    for low, high in zip(rings, rings[1:]):
        for i in range(N):
            k = (i+1) % N
            m.quad(low[i], low[k], high[k], high[i], pale)
    white = washed("eeece4")
    n = 48 if m.detail else 28
    m.lathe(CX, 0, [(25, BASE+36.4), (24.6, BASE+38.4), (22.6, BASE+38.4), (22.2, BASE+36.9)],
            white, n)
    m.column(CX, 0, BASE+36.5, 22.3, .5, washed("2c78c4"), n)
    # Low gutter curb where the shell panels meet the roof
    for i in range(N):
        a, b = rings[0][i], rings[0][(i+1) % N]
        m.quad(a, b, (*b[:2], b[2]+.55), (*a[:2], a[2]+.55), white)
    panel = glass("202a3a")
    for i, (x, y) in enumerate(SOLAR):
        t = atan2(y, x-CX)
        c = []
        for k in range(4):
            u, v = x+3*cos(t+k*pi/2), y+3*sin(t+k*pi/2)
            c.append((u, v, height(u, v)+.9))
        m.quad(*c, panel)
        if m.detail:
            # A seam splits each patch into a pair of module rows
            s = [tuple((p+q)/2 for p, q in zip(c[k], c[(k+1) % 4])) for k in range(4)]
            p, q = s[0], s[2]
            m.wire((*p[:2], p[2]+.04), (*q[:2], q[2]+.04), .08, "9aa3ab")


def skin(m):
    """Triangulated net of panels over red tube. Paired tints read as folded diamonds."""
    solid = ["cbc7bd", "b9b7b0", "d8d4c9", "afafab"]
    mesh, film = "c9c0b0", "adb1b3"
    sheer = [clear_glass(c) for c in ("c2c4c2", "b2b7b9")]
    red = washed("bd2630")
    seam = "e4e0d6"
    for j in range(ROWS-1):
        for i in range(N):
            s = j % 2
            a, b = node(j, i), node(j, (i+1) % N)
            c, d = node(j+1, i+s), node(j+1, i+s-1)
            # Upward triangle a-b-c and downward triangle a-c-d fill one bay
            for face, kind in (((a, b, c), 0), ((a, c, d), 1)):
                mid = tuple(sum(p[k] for p in face)/3 for k in range(3))
                where = zone(mid)
                if where == "solid":
                    m.tri(*face, solid[(kind+2*((i+j//2) % 2)) % 4])
                elif where == "sheer":
                    # Woven panels low on the net, clearer film above. The gaps show red.
                    low = 0 < j and mid[2] < 25
                    woven = low and (kind == 0 or (i+2*j) % 4) or not low and kind == 0
                    k = .86 if woven and m.detail else 1
                    m.tri(*[raised(tuple(v+(u-v)*k for u, v in zip(p, mid)), .5)
                            for p in face], (mesh if low else film) if woven else sheer[kind])
            for n, (p, q) in enumerate(((a, b), (a, c), (a, d))):
                mid = tuple((u+v)/2 for u, v in zip(p, q))
                where = zone(mid)
                if where == "solid":
                    if m.detail and n:
                        m.wire(raised(p, .12), raised(q, .12), .11, seam)
                elif m.detail:
                    m.beam(p, q, .42 if where == "open" else .27, red, 4)
                else:
                    m.wire(p, q, .42 if where == "open" else .24, red)


def legs(m):
    """Red V struts carry the skirt down to the plaza."""
    red = washed("bd2630")
    for i in range(N):
        x, y, z = node(0, i)
        for s in (-.5, .5) if m.detail else (.5,):
            t = tau*(i+s)/N
            foot = A*.94*cos(t), B*.94*sin(t), BASE-1.2
            if m.detail:
                m.beam((x, y, z), foot, .3, red, 3)
            else:
                m.wire((x, y, z), foot, .3, red)


def oval(k, n=N, half=.5):
    return [(A*k*cos(tau*(i+half)/n), B*k*sin(tau*(i+half)/n)) for i in range(n)]


def interior(m):
    """The parts seen below the skirt and through the western net."""
    stone = washed("aaa9ab")
    dark = glass("34424f")
    wall = oval(.925)
    for i, (a, b) in enumerate(zip(wall, wall[1:]+wall[:1])):
        turn = 360*(i+1)/N % 360
        west = 128 < turn < 235
        entry = 130 < turn < 157
        if entry:
            continue
        # Ground level doors north and south, plain service walls to the east
        paint = dark if west or 50 < turn < 128 or 235 < turn < 310 else stone
        m.quad((*a, -3), (*b, -3), (*b, BASE+4.6), (*a, BASE+4.6), paint)
        if paint is dark and (i*7+3) % 5 < 2:
            w = m.wall(a, b)
            w.panel(w.length/2, BASE+.3, w.length*.42, 2.9, warm("ffd9a0"), .12)
    m.cap(oval(.93), BASE+.6, washed("b9b5ac"))
    # Team offices and practice courts stand inside the west end, 19 m tall
    office = [(-99, -24), (-84, -43), (-66, -43), (-66, 8), (-74, 28), (-88, 28), (-99, 14)]
    m.prism(office, BASE, BASE+19, glass("4a5a68"), "bdbab4")
    faces = m.walls(office)
    for k, w in enumerate(faces):
        for f in range(4):
            z = BASE+4.7*(f+1)-.55
            if m.detail or f == 3:
                w.box(w.length/2, z, w.length, .5, .55, washed("dedbd3"), .12)
            n = max(1, round(w.length/6))
            for i in range(n):
                if (i*5+f*3+k*7) % 6 < 2:
                    w.panel(w.length*(i+.5)/n, BASE+4.7*f+.8, w.length/n*.72, 2.9,
                            warm("ffe2b4"), .1)
    # Arena drum beyond the open lobby, with its upper terrace
    drum = [(-56, -47), (20, -54), (20, 54), (-52, 48), (-58, 30), (-60, 0), (-60, -30)]
    m.prism(drum, BASE, BASE+19, washed("8d8a98"), "b5b2ae")
    m.prism([(-50, -44), (20, -50), (20, 50), (-46, 44), (-51, 26), (-53, 0), (-53, -26)],
            BASE+19, BASE+23, dark, "a7a5a2")
    for w in m.walls(drum)[3:]:
        n = max(2, round(w.length/6))
        for i in range(n):
            if i % 3 == 1:
                w.panel(w.length*(i+.5)/n, BASE+13.4, 3.4, 2.5, warm("ffe0b0"), .1)
        w.box(w.length/2, BASE+18.6, w.length, .35, .45, lit("cfdcff"), .3)
    # Main lobby: glazed doors under a dark canopy facing the northwest plaza
    a, b = (-54, 52), (-87, 29)
    door = m.wall(a, b)
    m.quad(door.pt(0, BASE), door.pt(door.length, BASE), door.pt(door.length, BASE+11),
           door.pt(0, BASE+11), washed("3d3a4c"))
    door.box(door.length/2, BASE+5.4, door.length*.9, 5, .6, washed("2c2f3a"), 2.5)
    door.row(7, BASE+.2, 4.4, 3.6, lambda i: warm("ffdca8") if i % 3 != 1 else glass("4b6272"),
             3, .15)


def lights(m):
    """Blue nodes in the net, red aviation beacons on the roof ring."""
    blue = lit("4a5cff")
    for j in range(ROWS-1):
        for i in range(N):
            if (i+j) % 2 or not m.detail and (i+j) % 6:
                continue
            p = node(j, i)
            if height(0, 0)-p[2] < 2.5:
                continue
            x, y, z = raised(p, .75)
            r = .55
            t = atan2(y, x)
            u, v = -sin(t)*r, cos(t)*r
            k = max(0, hypot(x/A, y/B)-.6)/.4
            # A small lozenge that lies in the skin
            up = (-cos(t)*r*(1-k), -sin(t)*r*(1-k), r*(.4+.6*k))
            m.quad((x-u, y-v, z), (x-up[0], y-up[1], z-up[2]), (x+u, y+v, z),
                   (x+up[0], y+up[1], z+up[2]), blue)
    for i in range(0, N, 6):
        x, y, z = node(ROWS-1, i)
        m.column(x, y, z, .18, 1.2, metal("d8d8d4"), 5)
        m.box(x, y, z+1.2, .6, .6, .5, lit("ff4030"))
    for i in range(0, N, 3):
        x, y, z = node(0, i)
        m.light(x*1.03, y*1.03, BASE+1, 11, "4456ff")
    m.light(-72, 47, BASE+3, 12, "ffc890")


def build(m):
    interior(m)
    legs(m)
    skin(m)
    roofline(m)
    lights(m)
