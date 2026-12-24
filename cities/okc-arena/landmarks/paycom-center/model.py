"""Paycom Center, Oklahoma City.

Local axes follow the roof. +X points north-east along the raised barrel vault,
+Y north-west along the long axis of the oval. Heights are above the street,
which the survey puts at 364.8 m.
"""
from math import cos, radians, sin
from art import along, brick, display, edges, glass, lit, metal, window

PLACE = {'name': 'Paycom Center',
 'at': [-97.51508696, 35.46345549],
 'angle': 44.65,
 'group': 'attraction',
 'view': [-10, 2, 8, 18.0, 56, 20],
 'detail': 67,
 'anchor': [0, 0, 36],
 'replace': []}

TAN = brick("c08d66")
BROWN = brick("76554a")
CREAM = "dfd3bf"
CONCRETE = "c9c7c0"
PALE = "dcdbd5"
ROOF = "e9e8e4"
DECK = "d6d3cb"
WHITE = metal("e8ebec")
SHADE = "aebdc3"
TEAL = metal("275a69")
PANE = glass("3f7185")
DARK = glass("34434e")
LOUVRE = "4a4d50"
GREEN = lit("7fdc9b")

# Radii every five degrees from +X to +Y. The survey repeats them in each quadrant.
OUTER = [56.2, 56.4, 57.2, 58.3, 60.1, 62, 63.9, 65.9, 67.5, 69, 70.4, 71.7, 72.6,
         73.2, 73.9, 74.3, 74.3, 74.2, 73.9]
DRUM = [50.4, 50.6, 51.2, 52.2, 53.7, 55.8, 58.2, 60, 61.7, 63.1, 64.5, 65.7, 66.9,
        67.5, 68.1, 68.4, 68.5, 68.3, 67.9]
# The upper deck of the ring stands four metres higher in these sectors.
RAISED = [(-68, 70), (114, 126), (234, 247)]


def radius(table, a):
    a %= 180
    a = min(a, 180-a)/5
    i = min(int(a), 17)
    return table[i]+(table[i+1]-table[i])*(a-i)


def polar(table, a, out=0):
    r = radius(table, a)+out
    return r*cos(radians(a)), r*sin(radians(a))


def strip(m, a, b, z, top, tint, out=.08, table=OUTER, step=5):
    """A panel that follows the curved wall between two bearings."""
    n = max(1, round((b-a)/step))
    for i in range(n):
        p, q = (polar(table, a+(b-a)*(i+k)/n, out) for k in (0, 1))
        m.quad((*p, z), (*q, z), (*q, top), (*p, top), tint)


def glazed(m, a, b, z, top, bays, rooms=()):
    """Windows on the brick oval, with selected rooms occupied at night."""
    strip(m, a, b, z, top, DARK, .1, step=2.5)
    for i in rooms:
        s = (b-a)/bays
        strip(m, a+s*(i+.12), a+s*(i+.88), z+.25, top-.25, window("695f4d"), .16)
    if m.detail:
        for i in range(bays+1):
            p = polar(OUTER, a+(b-a)*i/bays, .17)
            m.wire((*p, z), (*p, top), .06, "aeb2b0")


def oval(m):
    marks = sorted({float(a) for a in range(-65, 295, 5)} | {-68., 114., 126., 234., 247.})
    def raised(a):
        return any(lo < a < hi for lo, hi in RAISED)
    spans = list(zip(marks, marks[1:]+[marks[0]+360]))
    for a, b in spans:
        p, q = polar(OUTER, a), polar(OUTER, b)
        u, v = polar(DRUM, a, -.1), polar(DRUM, b, -.1)
        floor = -8 if 235 < a < 300 else -3
        wall = 19.5 if 155 <= a < 210 else 20.3
        m.quad((*p, floor), (*q, floor), (*q, wall), (*p, wall), TAN)
        if raised((a+b)/2):
            m.quad((*p, 20.3), (*q, 20.3), (*q, 23.4), (*p, 23.4), CONCRETE)
            m.quad((*p, 23.4), (*q, 23.4), (*v, 23.55), (*u, 23.55), DECK)
        else:
            g, h = polar(OUTER, a, -.45), polar(OUTER, b, -.45)
            if not 155 <= a < 210:  # the atrium roof covers the parapet here
                m.quad((*p, 20.3), (*q, 20.3), (*q, 20.65), (*p, 20.65), PALE)
                m.quad((*p, 20.65), (*q, 20.65), (*h, 20.65), (*g, 20.65), PALE)
                m.quad((*h, 19.5), (*g, 19.5), (*g, 20.65), (*h, 20.65), CONCRETE)
            m.quad((*g, 19.5), (*h, 19.5), (*v, 19.5), (*u, 19.5), DECK)
    for lo, hi in RAISED:
        for a, side in ((lo, 0), (hi, 1)):
            p, q = polar(OUTER, a), polar(DRUM, a)
            if not side:
                p, q = q, p
            m.quad((*p, 19.5), (*q, 19.5), (*q, 23.4), (*p, 23.4), CONCRETE)
            w = m.wall(p, q)
            w.panel(w.length/2, 20.75, w.length-1.6, 2, LOUVRE)
    # Louvred plant openings close to the ends of the high sectors.
    for a, b in ((58.6, 63.4), (64.6, 69.4), (-67, -62), (-60.8, -56), (115.2, 124.8), (235.2, 245.8)):
        strip(m, a, b, 20.95, 22.85, LOUVRE)
    # Continuous pale courses in the tan brick.
    courses = (7.1, 9.5, 11.9, 14.3, 16.7, 19)
    for z in courses if m.detail else courses[1::2]:
        for a, b in spans:
            if not 153 < (a+b)/2 < 208:
                strip(m, a, b, z, z+(.3 if m.detail else .38), CREAM, .045, step=9)
    for a, b, z, top, bays, rooms in (
            (-24, -20, 16.95, 18.8, 2, ()), (-10.5, -6, 16.95, 18.9, 2, (1,)),
            (-2.5, 9.5, 16.2, 18.9, 6, (1, 4)), (12, 17, 16.2, 18.9, 2, ()),
            (24.5, 29.5, 16.95, 18.9, 3, ()), (-2.5, 9.5, 11, 13.6, 6, (3,)), (12, 17, 11, 13.6, 2, ()),
            (75.8, 80.2, 16.95, 18.9, 3, ()), (85, 88, 16.2, 18.9, 2, (0,)), (90, 97, 16.2, 18.9, 4, (2,)),
            (99, 101.5, 16.2, 18.9, 2, ()), (106, 111.5, 16.95, 18.9, 3, (1,)),
            (90, 97, 11, 13.6, 4, (0,)), (76, 79, 7.6, 9.3, 2, ()), (80.2, 83.2, 7.6, 9.3, 2, (1,)),
            (133, 138, 16.95, 18.9, 3, (2,)), (143, 147, 16.95, 18.9, 2, ()),
            (222, 227, 16.95, 18.9, 3, ()), (237, 242, 16.95, 18.9, 3, (0,)),
            (257, 262, 16.95, 18.9, 3, ()), (279, 284, 16.95, 18.9, 3, (1,)),
            (302, 307, 16.95, 18.9, 3, ())):
        glazed(m, a, b, z, top, bays, rooms)


def roof(m):
    """A 61 m wide barrel vault above two lower, tapering end vaults."""
    ring = [polar(DRUM, a) for a in range(0, 360, 5)]
    lip = [polar(DRUM, a, -.5) for a in range(0, 360, 5)]
    m.prism(ring, 19.3, 26.8, CONCRETE, cap=False)
    m.sides(lip[::-1], 25.7, lip[::-1], 26.8, CONCRETE)
    for (a, b), (c, d) in zip(edges(ring), edges(lip)):
        m.quad((*a, 26.8), (*b, 26.8), (*d, 26.8), (*c, 26.8), PALE)

    def width(y):
        for (x, v), (u, w) in zip(lip[:18], lip[1:19]):
            if v <= y <= w:
                return x+(u-x)*(y-v)/(w-v)
        return .4
    def low(x, y, w):
        return 26+max(0, 7.25-.1117*abs(y))*(1-(x/w)**2)
    def high(x):
        return max(26, 33.1-.0031*x*x)
    n = 20 if m.detail else 12
    rows = [29.8, 35, 40, 45, 50, 55, 60, 64, 67.35] if m.detail else [29.8, 40, 50, 60, 67.35]
    for s in (-1, 1):
        lines = []
        for y in rows:
            w = width(y)
            lines.append([(s*w*(1-2*i/n), s*y, low(w*(1-2*i/n), y, w)) for i in range(n+1)])
        for p, q in zip(lines, lines[1:]):
            for i in range(n):
                m.quad(p[i], p[i+1], q[i+1], q[i], ROOF)
        # Wall between the two roof levels, and the four units beside it.
        w = width(30.5)
        end = 30.5 if s > 0 else 29.9
        for i in range(n):
            x, u = s*w*(1-2*i/n), s*w*(1-2*(i+1)/n)
            m.quad((u, s*end, low(u, 30.5, w)), (x, s*end, low(x, 30.5, w)),
                   (x, s*end, high(x)), (u, s*end, high(u)), CONCRETE)
        for x in (-9, -3, 3, 9):
            m.box(x, s*32.15, 29.2, 2.1, 2.7, 2.65, "bfc1bf", top="d4d5d2")
    for i in range(n):
        x, u = 49.9*(2*i/n-1), 49.9*(2*(i+1)/n-1)
        a, b = high(x), high(u)
        m.quad((x, -29.9, a), (u, -29.9, b), (u, 30.5, b), (x, 30.5, a), ROOF)
        if m.detail:
            for y in (-29.9, 30.5):
                m.wire((x, y, a+.06), (u, y, b+.06), .12, PALE)
    if m.detail:
        for y in range(-24, 25, 8):
            for i in range(n):
                x, u = 49.9*(2*i/n-1), 49.9*(2*(i+1)/n-1)
                m.wire((x, y, high(x)+.05), (u, y, high(u)+.05), .05, "d3d3cf")
    # Straight screen wall in front of the vault on the north-east side.
    m.box(52.65, .2, 23.4, 1.75, 57.6, 3.4, CONCRETE, top=PALE)
    for y in (-27.8, -12, 28.2):
        m.box(51, y, 23.4, 2, 1.6 if y != -12 else 5, 3, CONCRETE, top=PALE)
    # Light line and floodlights on the drum edge.
    for a, b in edges(ring):
        m.wire((*a, 26.92), (*b, 26.92), .1, GREEN)
    for a in range(22, 360, 5):
        if min(a % 180, 180-a % 180) > 34 and a % 10 == 2:
            m.light(*polar(DRUM, a, -2.6), 26.9, 7, "63dd90")
    for a in range(-65, 295, 12):
        if not 150 < a < 212:
            m.light(*polar(DRUM, a, 1.2), 23.7 if any(lo < a < hi for lo, hi in RAISED) else 19.8, 7.5, "3f8fff")


def masonry_arc(m, path, top, floors, out=0):
    """Dark brick screen, with deep openings between regular piers."""
    count = 0
    for a, b in zip(path, path[1:]):
        w = m.wall(a, b)
        w = m.wall(w.xy(0, out), w.xy(w.length, out))
        w.box(w.length/2, -3, w.length+.18, .9, top+3, BROWN, -.45, top=CREAM)
        n = max(1, round(w.length/4.6))
        step = w.length/n
        for f in range(floors):
            z, h = ((.25, 3.85), (6.25, 1.85), (10.65, 1.85))[f]
            for i in range(n):
                count += 1
                bright = count % 7 == 3
                w.panel(step*(i+.5), z, 2.65, h, window("8a7458") if bright else DARK, .05)
                if m.detail:
                    w.panel(step*(i+.5), z+h*(.68 if f == 0 else .5), 2.65, .09, "a7aaa5", .09)
        for z in (4.35, 5.9, 8.35, 10.25, 12.75):
            if z < top-.4 and (m.detail or z in (5.9, 10.25)):
                w.panel(w.length/2, z, w.length, .24, CREAM, .07)


def clerestory(m, a, b, z, top, rooms=()):
    """Glass above the brick, beneath a light metal fascia."""
    w = m.wall(a, b)
    w.panel(w.length/2, z, w.length, top-z-.95, DARK, .06)
    n = max(2, round(w.length/2.1))
    for i in rooms:
        if i < n:
            w.panel(w.length*(i+.5)/n, z+.2, w.length/n*.76, top-z-1.35, window("8f8469"), .1)
    if m.detail:
        for i in range(n+1):
            m.wire(w.pt(w.length*i/n, z, .1), w.pt(w.length*i/n, top-.95, .1), .05, "9ea7a8")


def wings(m):
    """Two stepped entry wings facing the street corners on the north side."""
    # North-east, facing the plaza.
    m.prism([(67.5, 7), (84.4, 5), (84.4, 15), (67.5, 15.4)], 4.35, 5.35, PALE, DECK, bottom=True)
    m.prism([(67.4, -8.5), (79.6, -12.4), (82.9, -1), (84, 5), (67.4, 7)], -3, 9.65, PALE, DECK)
    m.prism([(54.5, -5), (67.5, -8.5), (67.5, 11), (65.6, 23.7), (62, 34.6), (59.8, 31), (54.5, 31)],
            -3, 10, PALE, DECK)
    m.prism([(54.5, -5), (54.5, -30), (50.5, -42.5), (46.5, -52), (48.7, -58.2), (58.4, -49.7), (64.6, -42.2),
             (71, -33.5), (76.4, -23.6), (78, -18), (79.6, -12.4), (67.5, -8.5)], -3, 13.75, PALE, DECK)
    m.prism([(46.5, -52), (31.5, -65), (33.2, -68.2), (40.4, -64.5), (48.7, -58.2)], -3, 9.7, PALE, DECK)
    masonry_arc(m, [(33, -68.7), (40.6, -65), (48.9, -58.7)], 10.35, 2)
    masonry_arc(m, [(48.9, -58.7), (58.7, -50), (65, -42.5), (71.4, -33.7), (76.9, -23.7), (78.5, -18)], 14.45, 3)
    masonry_arc(m, [(78.5, -18), (80, -12.5)], 10.3, 2)
    masonry_arc(m, [(80, -12.5), (83.4, -1), (84.9, 6), (85, 13), (84.9, 20)], 6.25, 1)
    masonry_arc(m, [(67.6, 7.2), (67.6, 11), (65.7, 23.7), (62, 35)], 10.4, 2)
    clerestory(m, (78, -18), (79.6, -12.4), 10.35, 13.75)
    clerestory(m, (79.6, -12.4), (82.9, -1), 6.3, 9.65, (1, 4))
    clerestory(m, (82.9, -1), (84, 5), 6.3, 9.65)
    clerestory(m, (84, 5), (67.4, 7), 5.4, 9.65, (0, 3, 6))
    clerestory(m, (79.6, -12.4), (67.5, -8.5), 9.8, 13.75, (2,))
    clerestory(m, (67.5, -8.5), (54.5, -5), 10.1, 13.75, (4,))

    m.prism([(37.5, -65), (39.5, -69), (44, -68.6), (45.6, -65.5), (44.5, -62)], -3, 5, BROWN, DECK)

    clerestory(m, (62, 34.6), (59.8, 31), 6, 10)
    m.wall((62, 34.6), (59.8, 31)).panel(2.1, .2, 3.4, 3.9, DARK, .08)

    # North-west, a narrower counterpart.
    m.prism([(-2, 72), (6.9, 74), (6.9, 78), (2.5, 92), (-7.9, 88.9)], 4.35, 5.35, PALE, DECK, bottom=True)
    m.prism([(-18, 70), (-2, 72), (-7.9, 88.9), (-15.8, 85.1), (-23.6, 80.5)], -3, 9.65, PALE, DECK)
    m.prism([(-18, 70), (-23.6, 80.5), (-33.5, 74.5), (-39.7, 68.3), (-45.9, 61.5), (-53.3, 53.4), (-56.2, 46),
             (-49, 46), (-44.2, 53), (-35.5, 61.8), (-24.5, 68.5)], -3, 13.75, PALE, DECK)
    masonry_arc(m, [(6.2, 94.4), (2.3, 93.1), (-8.7, 89.4), (-16, 85.6), (-20.8, 82.8)], 6.25, 1, .4)
    masonry_arc(m, [(-20.8, 82.8), (-24.5, 80.6)], 10.3, 2, .4)
    masonry_arc(m, [(-24.5, 80.6), (-33.7, 75), (-40, 68.7), (-46.2, 61.9), (-53.7, 53.7), (-56.5, 45.2)], 14.45, 3, .4)
    clerestory(m, (-2, 73.6), (-7.9, 88.9), 5.4, 9.65, (1, 5))
    clerestory(m, (-7.9, 88.9), (-15.8, 85.1), 6.3, 9.65, (2,))
    clerestory(m, (-15.8, 85.1), (-23.6, 80.5), 6.3, 9.65)
    clerestory(m, (-18.8, 71.5), (-23.6, 80.5), 9.75, 13.75, (2,))
    # Entry doors under the low roofs.
    for a, b in (((82, 7.3), (67.7, 9)), ((-1, 76.5), (-5.7, 87.5))):
        w = m.wall(a, b)
        w.panel(w.length/2, .2, w.length, 3.9, DARK, .1)
        for i in range(7):
            w.panel(w.length*(i+.5)/7, .25, w.length/7*.72, 2.5, window("c2a171"), .16)
        m.light(*w.xy(w.length/2, 5), 3.8, 11, "ffd08b")


CANOPY = [(29, 67), (37.4, 70), (47, 71.8), (56.3, 74.4), (66.8, 76.3), (76.6, 77.8), (85, 78.5)]


def reno_front(m):
    """The suspended street canopy, its raking struts and the blank video screen."""
    def edge(a, out=0):
        for (p, r), (q, s) in zip(CANOPY, CANOPY[1:]):
            if p <= a <= q:
                r += (s-r)*(a-p)/(q-p)+out
                return r*cos(radians(a)), r*sin(radians(a))
        raise ValueError(a)
    marks = [29+56*i/14 for i in range(15)]
    front = [edge(a) for a in marks]
    back = [polar(OUTER, a, -.3) for a in marks]
    m.prism(front+back[::-1], 4, 4.55, WHITE, metal("cfd5d7"), bottom=True)
    nodes = [29.6, 35, 41.5, 48, 54.5, 61, 67.5, 73.7, 81]
    for a, b in zip(nodes, nodes[1:]):
        apex = (*polar(OUTER, (a+b)/2, .3), 8.9)
        for q in (a, b):
            m.beam(apex, (*edge(q, -.7), 4.95), .16, WHITE, 5 if m.detail else 3)
        if m.detail:
            m.beam((*polar(OUTER, (a+b)/2, -.1), 8.9), apex, .3, WHITE, 6)
    for a in nodes:
        p = edge(a, -.7)
        m.box(*p, 4.5, .9, .9, .6, WHITE, radians(a))
        if m.detail:
            m.column(*edge(a, -3), -1, .16, 5.1, WHITE, 7)
        m.light(*edge(a, -1.6), 3.8, 7.5, "ffd59b")
    for i, a in enumerate(range(32, 84, 4)):
        strip(m, a, a+2.7, .2, 3.5, window("b79d74") if i in (2, 5, 9) else DARK)
    # Seventy-five feet wide, following the wall. The content is deliberately plain.
    n = 4
    pts = [polar(OUTER, 56+18.5*i/n, .8) for i in range(n+1)]
    rear = [polar(OUTER, 56+18.5*i/n, -.1) for i in range(n+1)]
    m.prism(pts+rear[::-1], 12.2, 18.75, "30363b", bottom=True)
    for a, b in zip(pts, pts[1:]):
        w = m.wall(a, b)
        w.panel(w.length/2, 12.5, w.length, 5.95, display("4f83a6"), .06)


def lobby(m):
    """The later glass atrium on the south-west, below a canted white roof."""
    eaves = [(-51, 29.4), (-55, 30), (-63.7, 32.6), (-79.4, 36.5), (-85, 25), (-88.4, 12.5), (-89.1, 0), (-87.6, -13),
             (-83.7, -27.5), (-80, -35), (-55, -32.8), (-51, -30)]
    def top(p, dz=0):
        return *p, 21.6+.046*p[1]+dz
    def inset(p, d):
        x, y = p
        return (x+d if x < -78 else x, y-(d*.55 if y > 30 else -d*.55 if y < -30 else 0))
    # Fascia, parapet and the slightly tilted membrane.
    inner = [inset(p, .7) for p in eaves]
    under = [inset(p, 1.1) for p in eaves]
    for i, (a, b) in enumerate(edges(eaves)):
        c, d = inner[i], inner[(i+1) % len(inner)]
        e, f = under[i], under[(i+1) % len(under)]
        m.quad(top(e, -1.9), top(f, -1.9), top(b, .75), top(a, .75), WHITE)
        m.quad(top(a, .75), top(b, .75), top(d, .75), top(c, .75), WHITE)
        m.quad(top(d, 0), top(c, 0), top(c, .75), top(d, .75), PALE)
    def sheet(ring, dz, tint, flip=False):
        n = len(m.faces)
        m.cap(ring, 0, tint)
        for i in range(n, len(m.faces)):
            a, b, c, k = m.faces[i]
            a, b, c = (top(p[:2], dz) for p in (a, b, c))
            m.faces[i] = (a, c, b, k) if flip else (a, b, c, k)
    sheet(inner, 0, "d3d3ce")
    sheet(under, -1.9, PALE, True)
    for y in (-14, 4, 20):
        m.wire(top((-86, y), .1), top((-52, y), .1), .11, "b0b2b0")
    for x, y, w, d, h in ((-60, 24, 5, 3, .9), (-58, 16, 3, 3, .8), (-59, -14, 4, 3, .8), (-66, -20, 2.4, 2.4, .7)):
        m.box(x, y, 21.5+.046*y, w, d, h, "b9bcba")
    m.prism([(-52, 28), (-52, 34.7), (-62.3, 34.7), (-63.2, 31.5), (-55, 28)], -3, 19.5, TAN, DECK)
    # The glass leans outward toward the eaves.
    foot = [inset(p, 4.4) for p in eaves]
    head = [inset(p, 2.2) for p in eaves]
    for i in range(1, 10):
        a, b, c, d = foot[i], foot[i+1], head[i], head[i+1]
        if i == 1:
            continue
        def at(t, z):
            u, v = along(a, b, t), along(c, d, t)
            h = 21.6+.046*v[1]-1.95
            k = (z+3)/(h+3)
            return *along(u, v, k), z
        def high(t):
            return 21.6+.046*along(c, d, t)[1]-1.95
        m.quad(at(0, -3), at(1, -3), at(1, high(1)), at(0, high(0)), PANE)
        w = m.wall(a, b)
        n = max(2, round(w.length/2.6))
        def out(p, k):
            return p[0]+k*w.sn, p[1]-k*w.cs, p[2]
        floors = (5.7, 9.4, 13.1, 16.6)
        for f, z in enumerate(floors):
            for j in range(n):
                if (i*5+f*7+j*3) % 11 in (0, 4):
                    p = [out(at((j+u)/n, z+v), .09) for u, v in ((.1, .3), (.9, .3), (.9, 2.6), (.1, 2.6))]
                    m.quad(*p, window("8b9a91"))
        if m.detail:
            for j in range(n+1):
                m.wire(out(at(j/n, 0), .1), out(at(j/n, high(j/n)), .1), .075, WHITE)
            for z in (3.7, 5.6, 7.5, 9.35, 11.2, 13, 14.8, 16.5, 18.2):
                m.wire(out(at(0, z), .1), out(at(1, z), .1), .06 if z not in (9.35, 13, 16.5) else .1, WHITE)
        # Projecting sunshades mark three levels, either side of the portal.
        if i in (3, 4, 7, 8):
            for z in (9.35, 13, 16.5):
                p, q = at(0, z), at(1, z)
                m.quad(out(p, .1), out(p, 1.35), out(q, 1.35), out(q, .1), SHADE)
                m.quad(out(p, 1.35), out((*p[:2], z-.22), 1.35), out((*q[:2], z-.22), 1.35), out(q, 1.35), SHADE)
                m.quad(out((*p[:2], z-.22), .1), out((*q[:2], z-.22), .1), out((*q[:2], z-.22), 1.35),
                       out((*p[:2], z-.22), 1.35), SHADE)
    # Dark teal portal, with a tall window over the doors.
    m.box(-91.1, 0, -3, 3.8, 15, 24.5, TEAL)
    w = m.wall((-93, 7.5), (-93, -7.5))
    w.panel(7.5, 6.6, 9.8, 11.2, PANE, .06)
    for i, j in ((0, 2), (3, 0), (4, 1), (2, 3), (1, 1)):
        w.panel(2.6+(i+.5)*1.96, 6.6+2.8*j+.2, 1.7, 2.4, window("9b9880"), .1)
    for i in range(6):
        m.wire(w.pt(2.6+1.96*i, 6.6, .14), w.pt(2.6+1.96*i, 17.8, .14), .09, WHITE)
    for i in range(9 if m.detail else 3):
        z = 6.6+11.2*i/(8 if m.detail else 2)
        m.wire(w.pt(2.6, z, .14), w.pt(12.4, z, .14), .09, WHITE)
    # Long entry canopy on round columns.
    front = [(-100.6, 12.7), (-99.4, 0), (-94.6, -15), (-88.8, -27.5), (-80, -40.6), (-69.4, -38.7)]
    m.prism(front+[(-69.4, -31), (-79, -31), (-82.5, -14), (-84, 0), (-84, 11.5)], 4.35, 5.4,
            WHITE, "d0d1cd", bottom=True)
    for a, b in zip(front[:-1], front[1:]):
        m.wire((*a, 5.5), (*b, 5.5), .11, GREEN)
        w = m.wall(a, b)
        for i in range(2):
            p = w.xy(w.length*(i+.35)/2, -1.5)
            m.column(*p, -3, .38, 7.4, WHITE, 10 if m.detail else 6, cap=False)
        m.light(*w.xy(w.length/2, -3), 4, 9, "ffcf8f")
    for a, b in zip(eaves[3:9], eaves[4:10]):
        m.wire(top(a, .84), top(b, .84), .12, GREEN)
    w = m.wall((-93, 7.5), (-93, -7.5))
    for i in range(6):
        w.panel(2+2.2*(i+.5), -.9, 1.8, 3.3, window("d3b078"), .1)
    # Freestanding brick markers beside the approach.
    for x, y in ((-64.8, 38.7), (-63.5, 42), (-61.8, 45.4), (-60.3, 48.5), (-58.5, 51.8)):
        m.box(x, y, -2, 1.15, 1.15, 4.6, BROWN, .4, top=CREAM)
        m.box(x-.6, y+.05, .3, .12, .22, 1.9, lit("ffd6ec"), .4)


def service(m):
    """Low southern rooms and the edge of the recessed loading court."""
    m.prism([(-69.4, -35.2), (-54, -33.4), (-49, -44.5), (-60, -53), (-68, -44.5)], -3, 6.35, TAN, DECK)
    m.prism([(-59.7, -52), (-49, -44.5), (-40, -57), (-34, -62.5), (-38.7, -67.5), (-47, -61), (-50.6, -65),
             (-60.2, -55.9)], -4, 5.25, TAN, DECK)
    m.wall((-59.7, -52), (-49, -44.5)).box(6.5, 5, 13, .7, 2.85, TAN, top=CREAM)
    for a, b, z in (((-68, -44.5), (-60, -53), 5.9), ((-60.2, -55.9), (-50.6, -65), 4.8)):
        w = m.wall(a, b)
        w.panel(w.length/2, z, w.length, .3, CREAM, .06)
        w.row(4, .4, 2.7, 1.8, lambda i: window("b49a72") if i == 2 else DARK)
    # Hidden behind the building at street level, seven metres lower at the docks.
    court = [(-23, -76.2), (-12.5, -79.4), (1.2, -79.7), (20, -77.7), (20, -68), (-23, -68)]
    m.prism(court, -8, .12, CONCRETE, DECK)
    for a, b in zip(court[:3], court[1:4]):
        w = m.wall(a, b)
        w.box(w.length/2, .1, w.length, .35, 1.6, CONCRETE, -.18)
        n = round(w.length/4.6)
        for i in range(n):
            w.panel(w.length*(i+.5)/n, -6.9, 3.2, 3.9, "777c7e")
    for a in (263, 270, 277):
        strip(m, a-1.4, a+1.4, .2, 4, "777c7e")


def build(m):
    oval(m)
    roof(m)
    wings(m)
    reno_front(m)
    lobby(m)
    service(m)
