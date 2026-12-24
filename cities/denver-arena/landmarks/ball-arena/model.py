"""Ball Arena. A shallow oval roof on a brick drum, with precast outer walls,
two glass prows and a curved office front.

Outlines and levels were measured in the local USGS survey. The survey frame
is the city frame, and L() moves its metres to the centre of the roof.
"""
from math import atan2, cos, hypot, radians, sin
from art import curtain, edges, floodlit, glass, lit, metal, warm, window

PLACE = dict(name="Ball Arena", at=[-105.0076033, 39.74866], angle=0,
             group="arena", view=[6, -14, 12, 17.42, 58, -34], detail=46,
             anchor=[0, 0, 41], replace=[])

BASE = -2.6          # below the lowest grade on the site
TAN = "d3b49e"
TAN_DARK = "b8998a"
BRICK = "9c4438"
BRICK_DARK = "7f352d"
FRAME = metal("2c4a48")
TEAL = glass("3c7377")
DARK = glass("294b52")
ROOF = "d3d6d4"
FLAT = "8b9091"
FASCIA = metal("4d4842")
RIM_LIGHT = lit("607f90")
ROOM = window("ffd596")
# Normalized radius and height above the grade at the centre.
DOME = [(1, 31.45), (.9, 32.95), (.8, 34.7), (.7, 36.25), (.6, 37.55),
        (.5, 38.6), (.4, 39.35), (.3, 39.85), (.2, 40.08)]


def L(x, y):
    return x-34, y+37.75


def reach(t):
    """Roof edge, fitted to survey cells. The plan has point symmetry."""
    return (67.72+6.69*cos(2*t)+4.93*sin(2*t)-.54*cos(4*t)-1.10*sin(4*t))


def at(deg, off=0, k=1):
    t = radians(deg)
    r = reach(t)*k+off
    return r*cos(t), r*sin(t)


def crown_at(x, y):
    """Dome height at a point, between the measured rings."""
    t = atan2(y, x)
    k = hypot(x, y)/reach(t)
    for (c, high), (d, low) in zip(DOME[1:], DOME):
        if k >= c:
            return low+(high-low)*(d-k)/(d-c)+2*k*(1-k)*cos(2*t-radians(40))
    return DOME[-1][1]


def path(a, b, step, off):
    n = max(1, round((b-a)/step))
    return [at(a+(b-a)*i/n, off) for i in range(n+1)]


def strip(m, line, z, top, tint, out=None):
    """A curved wall. `out` is an optional second line for a sloping face."""
    for (a, b), (c, d) in zip(zip(line, line[1:]), zip(out or line, (out or line)[1:])):
        m.quad((*a, z), (*b, z), (*d, top), (*c, top), tint)


def deck(m, outer, inner, z, tint):
    for (a, b), (c, d) in zip(zip(outer, outer[1:]), zip(inner, inner[1:])):
        m.quad((*c, z), (*a, z), (*b, z), (*d, z), tint)


def arc(a, b, n, r):
    """The office front shares one centre with the glass storey behind it."""
    x, y = L(38, -42)
    return [(x+r*cos(radians(a+(b-a)*i/n)), y+r*sin(radians(a+(b-a)*i/n)))
            for i in range(n+1)]


def busy(i, j, k):
    """A fixed, uneven set of occupied rooms. The same at both scales."""
    return (i*7+j*11+k*5+i*j*3) % 13 < 3


def grid(m, w, z, top, bay, floor, tint=FRAME, start=0, end=None, size=.15):
    if not m.detail:
        return
    end = w.length if end is None else end
    n, k = max(1, round((end-start)/bay)), max(1, round((top-z)/floor))
    for i in range(n+1):
        w.panel(start+(end-start)*i/n, z, size, top-z, tint, .09)
    for j in range(1, k):
        w.panel((start+end)/2, z+(top-z)*j/k, end-start, size, tint, .11)


def roof(m):
    angles = list(range(0, 360, 5))
    # The crown is slightly longer along the wide axis, as in the survey.
    rings = [([(*at(a, 0, k), z+2*k*(1-k)*cos(radians(2*a-40))) for a in angles])
             for k, z in DOME if m.detail or k in (1, .9, .7, .5, .3)]
    for low, high in zip(rings, rings[1:]):
        for (a, b), (c, d) in zip(edges(low), edges(high)):
            m.quad(a, b, d, c, ROOF)
    crown = 0, 0, DOME[-1][1]+.04
    for a, b in edges(rings[-1]):
        m.tri(a, b, crown, ROOF)
    rim = [q[:2] for q in rings[0]]
    under = [at(a, -.55) for a in angles]
    drum = [at(a, -5) for a in angles]
    m.sides(rim, 30.75, rim, 31.45, FASCIA)
    m.sides(rim, 30.35, rim, 30.75, RIM_LIGHT)
    m.sides(under, 29.95, rim, 30.35, RIM_LIGHT)
    m.sides(drum, 28.1, under, 29.95, metal("8d867c"))
    m.sides(drum, BASE, drum, 28.1, BRICK)
    if not m.detail:
        return
    for a in range(0, 360, 5):      # raised gutter line just inside the edge
        p, q = at(a, 0, .955), at(a+5, 0, .955)
        m.beam((*p, 32.16), (*q, 32.16), .15, "81888a", 3)
    # Short parallel ribs on two sides of the membrane, as in the overhead photo.
    for side in (1, -1):
        for deg in (66, 77, 88, 99):
            x, y = at(deg, 0, .92)
            line = [(side*(x+.24*q), side*(y-.97*q)) for q in (0, 7, 14, 21)]
            m.rail([(*q, crown_at(*q)+.12) for q in line], .13, "aab0b0", 3)


def precast(m, a, b, top):
    """Outer wall, parapet and the low roof between it and the brick drum."""
    step = 5
    outer, inner = path(a, b, step, 4), path(a, b, step, 3.3)
    strip(m, outer, BASE, top, TAN)
    deck(m, outer, inner, top, TAN_DARK)
    strip(m, inner[::-1], top-2.2, top, TAN_DARK)
    deck(m, inner, path(a, b, step, -5), top-2.2, FLAT)
    if m.detail:
        for z in (6.2, 9.4, 15.6, 18.1, 20.6, 23.1):
            strip(m, path(a, b, step, 4.07), z, z+.13, TAN_DARK)
        n = round((b-a)/5)
        for i in range(n):
            w = m.wall(at(a+(b-a)*i/n, 4), at(a+(b-a)*(i+1)/n, 4))
            w.panel(.06, 6.2, .12, top-6.2, TAN_DARK, .08)


def stair(m, a, b, top):
    """Glazed stair where the precast stops short of the exposed brick."""
    ring = [at(a, -5), at(a, 4.3), at(b, 4.3), at(b, -5)]
    m.prism(ring, BASE, top, TEAL, FLAT)
    for w in m.walls(ring)[:3]:
        grid(m, w, 0, top, 1.9, 2.6)
        w.panel(w.length/2, top-.35, w.length, .35, FRAME, .1)


def terrace(m):
    """Cantilevered west balcony with a glazed concourse behind it."""
    step = 5
    a, b = 168, 208
    outer, wall = path(a, b, step, 7.3), path(a, b, step, 4)
    strip(m, outer, 11.55, 12.35, TAN_DARK)
    deck(m, outer, wall, 12.35, "aaa294")
    deck(m, outer[::-1], wall[::-1], 11.55, TAN_DARK)
    for d in (a, b):
        p, q = at(d, 4), at(d, 7.3)
        if d == b:
            p, q = q, p
        m.quad((*p, 11.55), (*q, 11.55), (*q, 12.35), (*p, 12.35), TAN_DARK)
    strip(m, path(a, b, step, 4.2), 12.4, 15.2, DARK)
    strip(m, path(a, b, step, 4.2), 1, 5.2, DARK)
    for i in range(16):
        d = a+(b-a)*(i+.5)/16
        w = m.wall(at(d-.9, 4), at(d+.9, 4))
        if busy(i, 2, 3):
            w.panel(w.length/2, 12.6, w.length*.86, 2.3, ROOM, .34)
        if m.detail:
            p = at(d, 7.15)
            m.box(*p, 12.35, .14, .14, 1.2, FRAME)
            m.beam((*at(d, 4), 9.2), (*at(d, 6.9), 11.5), .2, TAN_DARK, 4)
    if m.detail:
        m.rail([(*p, 13.55) for p in outer], .08, FRAME, 4)


def brick_bays(m):
    """Tall east windows, then the plainer brick wall beside the main entry."""
    n = 7
    for i in range(n):
        d = 11.5+(i+.5)*27/n
        w = m.wall(at(d-1.42, -5), at(d+1.42, -5))
        c = w.length/2
        w.panel(c, 7.4, w.length, 16.4, TEAL, .1)
        w.panel(c, 0, w.length, 5.9, DARK, .1)
        w.panel(c, 6, w.length+.7, 1.2, TAN, .13)
        for j in range(5):
            if busy(i, j, 1):
                w.panel(c+(.25-.5*(j % 2))*w.length, 7.8+j*3.2, w.length*.42, 2.5, ROOM, .16)
        grid(m, w, 7.4, 23.8, 1.8, 3.2)
    for i in range(n+1):
        d = 11.5+i*27/n
        p = at(d, -4.75)
        m.box(*p, BASE, 1, 1.35, 7.2-BASE, TAN, radians(d))
    for i in range(4):
        d = 236.8+i*3.1
        w = m.wall(at(d, -5), at(d+2.4, -5))
        w.panel(w.length/2, 0, w.length, 6.6, DARK, .1)
        p = at(d-.35, -4.75)
        m.box(*p, BASE, 1, 1.1, 7-BASE, TAN, radians(d))
        if m.detail:
            w.panel(-.3, 7.2, .22, 20.4, BRICK_DARK, .1)
    if m.detail:
        for a, b, off in ((8, 39, -4.9), (236, 252, -4.9)):
            for z in ((25, 26.6) if a == 8 else (8.6, 12.4, 16.2, 20, 23.8, 26.6)):
                strip(m, path(a, b, 5, off), z, z+.2, BRICK_DARK)


def south_atrium(m):
    """The main glass prow and the upper storey that sweeps east from it."""
    west, elbow, tip = L(8.4, -94), L(12.6, -108.2), L(23.4, -138)
    turn = L(52, -109)
    curve = arc(-71, -23, 12 if m.detail else 6, 65)
    ring = [west, elbow, tip, turn]+curve+[L(80, -60), L(36, -78)]
    m.cap(ring, 24.35, FLAT)
    a = m.wall(west, elbow)
    a.panel(a.length/2, BASE, a.length, 25.2-BASE, TAN, 0)
    if m.detail:
        for z in range(5, 25, 4):
            a.panel(a.length/2, z, a.length, .13, TAN_DARK, .06)
    # Five tall entry bays. Each has a projecting fin and its own raised eave.
    w = m.wall(elbow, tip)
    w.panel(w.length/2, BASE, w.length, 5-BASE, DARK, 0)
    w.panel(w.length/2, 5, w.length, 20.2, curtain("2f686d"), 0)
    bay = w.length/5
    for i in range(5):
        s = i*bay
        w.box(s+.22, 10.2, .42, 1.7, 15.7, FRAME, .85)
        w.box(s+.22, BASE, .95, 1.5, 10.2-BASE, TAN, .75)
        u, v, t = w.pt(s+.4, 24.6, .15), w.pt(s+bay, 24.6, .15), w.pt(s+.4, 24.6, 1.7)
        m.tri(t, v, (u), FRAME)
        m.tri((*u[:2], 25.4), (*t[:2], 25.4), (*v[:2], 25.4), FRAME)
        m.quad(t, v, (*v[:2], 25.4), (*t[:2], 25.4), FRAME)
        w.panel(s+bay*.55, .2, bay*.56, 3, warm("e8c795"), .08)
        if m.detail:
            grid(m, w, 5, 24.6, 1.85, 2.45, start=s+.45, end=s+bay)
        m.light(*w.xy(s+bay/2, 2.6), 4.1, 9, "ffd49a")
    w.box(w.length/2, 4.55, w.length+.8, 4.4, .7, TAN_DARK, 2.2, top=FRAME)
    # The long glass side facing the street, with a masonry corner at its foot.
    w = m.wall(tip, turn)
    w.panel(w.length/2, BASE, w.length, 25.4-BASE, curtain("2f686d"), 0)
    w.box(1.35, BASE, 2.7, .7, 12.4-BASE, TAN, .1)
    w.panel(w.length/2, 24.75, w.length, .65, FRAME, .07)
    grid(m, w, 0, 24.7, 2.5, 2.45, start=2.8)
    line = [turn]+curve
    strip(m, line, 20.5, 25.4, TEAL)
    for i, (p, q) in enumerate(zip(line, line[1:])):
        v = m.wall(p, q)
        v.panel(v.length/2, 24.85, v.length, .55, FRAME, .07)
        grid(m, v, 21.6, 24.8, 2.4, 3.2)
    # Back of the raised edge.
    whole = [elbow, tip, turn]+curve
    strip(m, whole[::-1], 24.35, 25.4, FRAME)


def offices(m):
    """Eighteen glazed bays between pale piers, with an open steel eave."""
    n = 18
    first, last = -78.8, -10.2
    face = arc(first, last, n, 70.4)
    m.cap(face+arc(last, first, 9, 62), 21.45, FLAT)
    floors = 5
    for i, (a, b) in enumerate(zip(face, face[1:])):
        w = m.wall(a, b)
        w.panel(w.length/2, BASE, w.length, 21.5-BASE, DARK, 0)
        for j in range(floors):
            if busy(i, j, 4):
                side = .23 if (i+j) % 2 else -.23
                w.panel(w.length*(.5+side*.62), 1+j*4.1, w.length*.27, 2.9, ROOM, .09)
        if m.detail:
            w.panel(w.length/2, BASE, .13, 21.3-BASE, FRAME, .12)
            for j in range(1, floors):
                w.panel(w.length/2, .1+j*4.1, w.length, .5, FRAME, .11)
    x, y = L(38, -42)
    for i in range(n+1):
        t = radians(first+(last-first)*i/n)
        def p(r, z):
            return x+r*cos(t), y+r*sin(t), z
        m.box(*p(70.75, BASE), 1.25, 1.55, 7.2-BASE, TAN_DARK, t)
        m.box(*p(70.65, 7.2), 1, 1.2, 11.9, floodlit("dcc3b1"), t)
        m.beam(p(70.6, 21.95), p(73.4, 21.95), .17, FRAME, 4)
        if m.detail:
            m.beam(p(71, 19.1), p(72.8, 21.8), .13, FRAME, 4)
        if i % 3 == 1:
            m.light(*p(72.2, 7.6), 6, "e6d9ff")
    k = n if m.detail else 9
    outer, inner = arc(first, last, k, 73.5), arc(first, last, k, 70.3)
    strip(m, outer, 21.75, 22.2, FRAME)
    deck(m, outer, inner, 22.2, FRAME)
    deck(m, outer[::-1], inner[::-1], 21.75, FRAME)
    end = m.wall(arc(first, last, 1, 62)[0], face[0])
    end.panel(end.length/2, BASE, end.length, 21.45-BASE, TEAL, 0)


def east_atrium(m):
    ring = [L(100, -60), L(110, -52.4), L(128.8, -29.4), L(128, -28), L(99, -28)]
    m.cap(ring, 23, FLAT)
    walls = m.walls(ring)
    for i, w in enumerate(walls[:4]):
        w.panel(w.length/2, BASE, w.length, 23.75-BASE, curtain("2f686d"), 0)
        w.panel(w.length/2, 23.1, w.length, .65, FRAME, .07)
        if i != 2:
            grid(m, w, 0, 23.1, 2.5, 2.55, end=20 if i == 3 else None)
    strip(m, ring[::-1][:4], 23, 23.75, FRAME)
    w = walls[3]
    w.box(23.2, BASE, 5.6, .8, 21.6-BASE, TAN, .25)       # pier beside the brick
    w.box(11.4, 4, 9.6, 2.5, .6, FRAME, 1.25)              # east door canopy
    for i in range(3):
        w.panel(8.4+3*i, .2, 2.2, 3, warm("e8c795"), .14)
    m.light(*w.xy(11.4, 2), 3.6, 9, "ffd49a")
    low = [L(110, -53.8), L(111.8, -53.6), L(121.8, -41), L(119.8, -40.6)]
    m.prism(low, BASE, 17.6, TEAL, FLAT)
    for w in m.walls(low)[:3]:
        grid(m, w, 0, 17.6, 2.4, 2.55)
        w.panel(w.length/2, 17.1, w.length, .5, FRAME, .1)


def service_block(m):
    """Offices and plant on the railway side, stepping down to the north."""
    main = [L(*p) for p in [(3, 15), (13, 16.5), (22, 20), (43, 25), (43.6, 32), (42, 38.5), (38, 42),
                            (37.5, 46), (18, 46), (11, 44.2), (7, 42), (1, 39.6),
                            (.6, 32.5), (-2.8, 32), (-3, 21)]]
    m.prism(main, BASE, 33.7, TAN, FLAT)
    for i, w in enumerate(m.walls(main)):
        if i not in range(5, 13):
            continue
        w.panel(w.length/2, 33.1, w.length, .6, TAN_DARK, .08)
        for j, z in enumerate((21.4, 25.4, 29.4)):
            if w.length < 4:
                continue
            w.panel(w.length/2, z, w.length*.9, 1.9, DARK, .08)
            n = max(1, round(w.length/3.2))
            for k in range(n):
                if busy(i+k, j, 2):
                    w.panel(w.length*(.05+.9*(k+.5)/n), z+.15, 1.7, 1.55, ROOM, .13)
    top = [L(*p) for p in [(20.6, 29.6), (33.6, 29.6), (42, 32), (42, 38), (38.4, 42),
                           (33, 44), (30, 44), (22, 41.6), (20, 37)]]
    m.prism(top, 33.7, 38.2, "9a9f9f", "b7bbb9")
    m.box(*L(35.6, 36.3), 38.2, 4.6, 4.4, 1.5, "7f8687")
    # Stair and lift tower against the roof, with its two lower shoulders.
    tower = [L(*p) for p in [(-7.6, 26), (-8, 21), (-6.4, 14), (-6, 8.2), (3, 8.2),
                             (4.4, 14.6), (.4, 20), (-1.4, 25.8)]]
    m.prism(tower, BASE, 38, TAN, "a9a59d")
    m.box(*L(-.2, 11), 38, 5.6, 4.4, .85, "7f8687")
    m.prism([L(-13.6, 7), L(-5, 6), L(-6, 13), L(-9.6, 11.6)], BASE, 29, TAN, FLAT)
    m.prism([L(-15.4, 9), L(-13, 7), L(-6, 12), L(-6.6, 19), L(-9, 18)],
            BASE, 27.1, TAN_DARK, FLAT)
    # East shoulder, loading level and the roof of the attached low annex.
    east = [L(43, 26), L(57.2, 24), L(57.4, 33), L(55.8, 40), L(54.4, 44), L(43, 44.6)]
    m.prism(east, BASE, 25.7, TAN, FLAT)
    m.box(*L(41.6, 41.4), 20, 5.2, 7.6, 9.8, TAN_DARK, top=FLAT)
    for w in m.walls(east)[1:5]:
        w.panel(w.length/2, 20.6, w.length*.86, 2, DARK, .08)
        w.panel(w.length/2, 15.2, w.length*.86, 2, DARK, .08)
        w.panel(w.length/2, 25, w.length, .7, TAN_DARK, .09)
    m.prism([L(12, 43), L(44, 43), L(43.4, 49.4), L(33, 49.6), L(16, 47.6)],
            BASE, 18.7, TAN, FLAT)
    m.prism([L(43, 42), L(54.6, 42), L(54, 47.8), L(43, 48)], BASE, 14, TAN_DARK, FLAT)
    m.prism([L(12, 46), L(34, 46), L(34, 58.4), L(20, 58), L(12.4, 54)],
            BASE, 8.8, TAN_DARK, FLAT)
    annex = [L(34, 40), L(60, 22), L(78, 16), L(87.6, 28.6), L(98, 29.6), L(88, 39.6),
             L(78.6, 47), L(69.6, 53.4), L(58, 58), L(34, 58.6)]
    m.prism(annex, BASE, 6.4, TAN_DARK, "6f7476")
    m.box(*L(94.6, 11), BASE, 7, 12, 6.4-BASE, TAN_DARK, top=FLAT)
    m.box(*L(60.4, 40), 6.4, 4.2, 17, .9, "b7a99a", top="a9a59d")
    if m.detail:
        for x, y, u, v, h in ((9, 34, 3.6, 5, 1), (15.6, 36.2, 2.4, 2.6, 1.2),
                              (13, 28, 5, 2.4, .8), (50, 34, 5.4, 3.4, 1),
                              (50, 40, 3, 3, .7)):
            m.box(*L(x, y), 25.7 if x > 44 else 33.7, u, v, h, "777e7f", top="a6abaa")
        for i in range(4):
            m.column(*L(25+3.2*i, 35), 38.2, 1.1, .6, "777e7f", 10, cap="4e5557")


def build(m):
    roof(m)
    precast(m, 134, 230.6, 25.5)
    precast(m, 43.2, 78, 25.1)
    stair(m, 230.6, 234.8, 23.2)
    stair(m, 39.6, 43.2, 23.4)
    terrace(m)
    brick_bays(m)
    south_atrium(m)
    offices(m)
    east_atrium(m)
    service_block(m)
