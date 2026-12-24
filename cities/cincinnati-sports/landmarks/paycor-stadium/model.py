"""Paycor Stadium. Two leaf-shaped canopies over an open-cornered football bowl.

Local +Y runs along the field toward the northwest end, +X toward downtown.
Section tables are smoothed readings of the USGS survey, in metres.
"""
from math import cos, sin, radians, hypot
from art import along, rectangle, seats, turf, metal, glass, curtain, display, lit, lit_stone

PLACE = dict(
    name='Paycor Stadium',
    at=[-84.51599065, 39.09539321],
    angle=39.5,
    group='stadium',
    order=1,
    detail=120,
    replace=[],
    view=[0, 2, 14, 16.95, 52, -48],
    anchor=[0, 5, 62],
)

green = "386653"
concrete = "c6c2b6"
white = "e9e8e1"
deck_tint = "bdb8aa"
fabric = lit_stone("f0f0ea")
steel = metal("dfe3e2")
mesh = metal("958b7d")
pane = glass("41616a")
rooms = curtain("56757c")

# Distance from the long axis at stations along it.
CLUB = {-73: 46.5, -65: 52, -55: 56.8, -45: 60.8, -35: 63.4, -25: 66.2, -15: 68.2,
        5: 68.4, 25: 68.2, 35: 65.8, 45: 65, 55: 61.6, 65: 59.2, 75: 55, 88: 46.5}
UPPER = {-75: 59.8, -65: 65, -55: 69.3, -45: 72.4, -35: 74.6, -25: 77, -15: 78.6,
         5: 79.8, 25: 78.4, 35: 76.8, 45: 75.8, 55: 73.2, 65: 70, 75: 66.5, 89: 60.6}
INNER = {-107.5: 71.4, -95: 69.4, -85: 70, -75: 72.3, -65: 77, -55: 80.2, -45: 83.5,
         -35: 86.5, -25: 88.7, -15: 89.5, 5: 90.5, 25: 89.7, 35: 88.7, 45: 86.8, 55: 84.2,
         65: 81.8, 75: 78, 85: 73.8, 95: 70.4, 121: 70.2}
TUBE = {-107.5: 73.2, -95: 85.8, -85: 94.3, -75: 101.7, -65: 107.2, -55: 112, -45: 115.3,
        -35: 118, -25: 120.7, -15: 122.5, 5: 123.6, 15: 123.5, 25: 122.2, 35: 120.8,
        45: 119.2, 55: 116.7, 65: 112.5, 75: 108.5, 85: 102.8, 95: 96.8, 105: 88.5, 121: 73}
SHELL = {-108.5: 80, -95: 92.2, -85: 99.3, -75: 105.5, -65: 110.8, -55: 116.5, -45: 120,
         -35: 121.6, -25: 123, 5: 124.5, 25: 123.6, 45: 121.3, 55: 120.4, 65: 117.2,
         75: 112.8, 85: 107.7, 95: 102, 105: 95, 121: 80}
GAP = {-107.5: .4, -85: 3, -65: 5, -45: 7, 5: 9, 45: 7, 65: 5, 85: 3, 121: .4}
# Heights above the playing field.
CREST = {-107.5: 47.6, -95: 49, -85: 50.4, -75: 51.7, -65: 53, -55: 54.7, -45: 56.2,
         -35: 57.6, -25: 58.8, -15: 59.7, 5: 60.6, 15: 60.2, 25: 59.4, 35: 58.5, 45: 57.5,
         55: 56.1, 65: 54.4, 75: 53, 85: 51.6, 95: 50.4, 105: 49.3, 121: 47.3}
EAVE = {-107.5: 47.3, -95: 48.3, -75: 49.8, -55: 51.8, -35: 53.8, 5: 54.8, 45: 53.3,
        65: 51.8, 85: 50.5, 105: 48.8, 121: 47}
RING = {-107.5: 47.4, -85: 50, -65: 51.9, -45: 54, -25: 55.3, 5: 56.2, 35: 55.3,
        55: 54.2, 75: 52.5, 95: 50, 121: 47.1}
# Lower bowl radii about (0, 4), every ten degrees.
RAIL = [42, 43, 43.5, 46, 50, 57, 65, 69, 67.5, 66.5, 67.5, 71, 65.5, 56, 50.5, 46.5, 43.5, 42,
        42, 42, 44, 47, 49.5, 54, 62, 64, 62.5, 62, 62.5, 64, 60, 54, 50, 46.5, 43.5, 42.5]
WALK = [69, 70, 73, 76, 81, 90, 94, 96, 94, 93, 94, 95, 93.5, 89, 82, 75, 72, 70,
        69, 70, 72, 75, 81, 87, 91, 91, 89, 87.5, 88, 90, 90, 85, 79, 74, 72, 70]
PLAZA = 10.6


def read(table, v):
    keys = list(table)
    if v <= keys[0]:
        return table[keys[0]]
    for a, b in zip(keys, keys[1:]):
        if v <= b:
            return table[a]+(table[b]-table[a])*(v-a)/(b-a)
    return table[keys[-1]]


def spread(a, b, n):
    return [a+(b-a)*i/n for i in range(n+1)]


def route(s, points):
    """Mirror points given south to north, then walk clockwise round the field."""
    return points[::-1] if s > 0 else [(-p[0], *p[1:]) for p in points]


def pairs(line):
    return zip(line, line[1:])


def face(m, a, b, low, high, tint):
    """A vertical panel seen from the right of A to B. Heights may be pairs."""
    l1, l2 = low if isinstance(low, tuple) else (low, low)
    h1, h2 = high if isinstance(high, tuple) else (high, high)
    m.quad((*a[:2], l1), (*b[:2], l2), (*b[:2], h2), (*a[:2], h1), tint)


def both(m, a, b, low, high, tint):
    face(m, a, b, low, high, tint)
    flip = lambda z: z[::-1] if isinstance(z, tuple) else z
    face(m, b, a, flip(low), flip(high), tint)


def tier(m, front, back, rows, aisles=2, portals=False):
    """Seating between matching clockwise lines. Rows close up, a rake afar."""
    paint = seats(green)
    for i, ((a, b), (p, q)) in enumerate(zip(pairs(front), pairs(back))):
        n = rows if m.detail else 1
        for j in range(n):
            l, r = along(a, p, j/n), along(b, q, j/n)
            u, v = along(a, p, (j+1)/n), along(b, q, (j+1)/n)
            if m.detail:
                lift, right = (*l[:2], u[2]), (*r[:2], v[2])
                m.quad(l, r, right, lift, green)
                l, r = lift, right
            m.quad(l, r, v, u, paint)
        if not m.detail:
            continue
        rise = (p[2]-a[2])/rows+.07
        for k in range(aisles):
            t = (k+.5)/aisles
            w = .55/max(1, hypot(b[0]-a[0], b[1]-a[1]))
            w2 = .55/max(1, hypot(q[0]-p[0], q[1]-p[1]))
            def at(e, d, up=0):
                x, y, z = along(along(a, b, t+d*w), along(p, q, t+d*w2), e)
                return x, y, z+rise+up
            m.quad(at(0, -1), at(0, 1), at(1-1/rows, 1), at(1-1/rows, -1), "c9c5b8")
            if portals and k == 0:
                m.quad(at(.27, -2.6, .1), at(.27, 2.6, .1), at(.36, 2.6, .1), at(.36, -2.6, .1), "343b3a")


def football(m):
    x, y, z = 0, 6, .8  # just clear of the smoothed map terrain
    front = [(r*cos(radians(10*i)), 4+r*sin(radians(10*i))) for i, r in enumerate(RAIL)]
    m.prism(front, -1.2, z-.06, "527a4a", turf("4f7d48"))
    for j in range(10):
        m.cap(rectangle(x, y+(j-4.5)*9.144, 48.77, 9.144), z, turf("659552" if j % 2 else "5a8a4b"))
    chalk = "f4f3e6"
    for s in (-1, 1):
        m.cap(rectangle(x, y+s*50.292, 48.77, 9.144), z, turf("cc6530"))
        m.cap(rectangle(s*25.2, y, 1.65, 113), z+.05, chalk)
        m.cap(rectangle(x, y+s*55.68, 48.7, 1.65), z+.05, chalk)
        gold = "efc545"
        m.column(x, y+s*57, z, .2, 3.05, gold, 5)
        m.beam((x, y+s*57, z+3.05), (x, y+s*54.86, z+3.05), .14, gold, 4)
        m.beam((-2.82, y+s*54.86, z+3.05), (2.82, y+s*54.86, z+3.05), .13, gold, 4)
        for t in (-2.82, 2.82):
            m.wire((t, y+s*54.86, z+3.05), (t, y+s*54.86, z+13.7), .11, gold)
    for j in range(-10, 11):
        m.cap(rectangle(x, y+j*4.572, 48.77, .3 if j % 2 else .42), z+.05, chalk)
    if m.detail:
        for j in range(-49, 50):
            if j % 5 and j % 2:
                for t in (-2.82, 2.82):
                    m.cap(rectangle(t, y+j*.9144, .7, .18), z+.05, chalk)


def lower_bowl(m):
    def ring(radii, z):
        return [(r*cos(radians(-10*i)), 4+r*sin(radians(-10*i)), z)
                for i, r in enumerate(radii[:1]+radii[:0:-1]+radii[:1])]
    front, back = ring(RAIL, 2.2), ring(WALK, 8.7)
    tier(m, front, back, 6)
    for a, b in pairs(front):
        face(m, a, b, .2, 2.2, "2e5847")
    # The seats continue up toward the southeast display.
    a = [(39, -78, 8.75), (20, -83.5, 8.75), (0, -83.5, 8.75), (-28, -80, 8.75)]
    b = [(39, -110, 16.8), (20, -108, 17), (0, -106, 16.6), (-27, -99.5, 15)]
    tier(m, a, b, 7, 3)
    both(m, b[0], a[0], (6, 6), (16.8, 8.75), concrete)
    both(m, a[-1], b[-1], (6, 6), (8.75, 15), concrete)
    for p, q in pairs(b):
        face(m, q, p, PLAZA, (q[2]+.9, p[2]+.9), concrete)
        face(m, p, q, (p[2], q[2]), (p[2]+.9, q[2]+.9), concrete)


def north_stands(m):
    # Broad northwest-end deck, cut off by the open corner on its right.
    left, right = (-27.5, 96.5), (30, 96.5)
    front = [(*along(left, right, i/4), 14.2) for i in range(5)]
    tops = [(-32, 135.5, 32), (-15.5, 132.2, 30.7), (1, 129, 29.2), (17.5, 125.5, 27.6), (34, 122, 26)]
    tier(m, front, tops, 9, 2, True)
    for p, q in pairs(front):
        face(m, p, q, 6, 14.2, white)
    for p, q in pairs(tops):
        face(m, q, p, PLAZA, (q[2]+1, p[2]+1), white)
        face(m, p, q, (p[2], q[2]), (p[2]+1, q[2]+1), concrete)
    both(m, front[0], tops[0], (6, PLAZA), (14.2, 32), white)
    both(m, front[-1], tops[-1], (6, PLAZA), (14.2, 26), white)
    # The angled section left of the gap runs into the western club deck.
    front = [(-46.5, 88, 13.8), (-41, 92.4, 13.8), (-35.5, 96.4, 13.8)]
    tops = [(-66, 108.5, 22), (-51, 114.5, 22), (-36.5, 119, 22)]
    tier(m, front, tops, 5, 2)
    for p, q in pairs(front):
        face(m, p, q, 5, 13.8, white)
    both(m, front[-1], tops[-1], (6, PLAZA), (13.8, 22), white)
    m.prism([(-36.5, 119), (-36, 134), (-50, 129.5), (-65, 118.5), (-66, 108.5), (-51, 114.5)],
            3, 22, white, deck_tint)


def stand(m, s):
    """One long side: club level, suites, upper deck, shell and canopy."""
    n = 14
    front = route(s, [(read(CLUB, v), v, 13.7) for v in spread(-73, 88, n)])
    wall = route(s, [(read(INNER, v)-3, v, 13.7+.33*(read(INNER, v)-3-read(CLUB, max(-73, min(88, v*.8)))))
                     for v in spread(-95, 108.5, n)])
    tier(m, front, wall, 5)
    for i, (p, q) in enumerate(pairs(front)):
        face(m, p, q, 5, 13.7, concrete)
        x = m.wall(p[:2], q[:2])
        x.panel(x.length/2, 9.2, x.length, 2.7, "46534f", .06)
        x.panel(x.length/2, 12.4, x.length, 1.3, white, .1)
        if m.detail:
            x.panel(x.length*.3, 9.6, 1.9, 1.7, lit("ffe0a8"), .13)
    for p, q in ((front[0], wall[0]), (front[-1], wall[-1])):
        both(m, p, q, (5, PLAZA-1), (p[2], q[2]), white)
    for i, (p, q) in enumerate(pairs(wall)):
        face(m, p, q, 15, 27, pane)
        x = m.wall(p[:2], q[:2])
        x.panel(x.length/2, 23.2, x.length, .8, white, .12)
        for k in range(3):
            if (i*5+k*3+(s > 0)) % 7 < 2:
                x.panel(x.length*(k+.5)/3, 24.1, 2.7, 2.1, lit("ffd99a"), .14)

    # Upper deck, with the edge cantilevered over the club seats.
    low = [(read(UPPER, v), v, 28.4) for v in spread(-75, 89, n)]
    high = []
    for v in spread(-97, 110, n):
        u = read(TUBE, v)-12.5
        high.append((u, v, min(49.4, read(EAVE, v)-3.2)))
    low, high = route(s, low), route(s, high)
    tier(m, low, high, 8, 2, True)
    for (p, q), (c, d), (a, b) in zip(pairs(low), pairs(high), pairs(wall)):
        face(m, p, q, 26.6, 29.3, white)
        face(m, q, p, 28.4, 29.3, concrete)
        m.quad((*q[:2], 26.6), (*p[:2], 26.6), (*a[:2], 26.6), (*b[:2], 26.6), "a9a9a1")
        face(m, d, c, 33.4, (d[2]+1, c[2]+1), white)
        face(m, c, d, (c[2], d[2]), (c[2]+1, d[2]+1), concrete)
    for p, q in ((low[0], high[0]), (low[-1], high[-1])):
        k = along(p, q, .42)
        both(m, p, k, 26.6, (p[2], k[2]), white)
        both(m, k, q, (26.6, 33.4), (k[2], q[2]), white)

    shell(m, s, wall)
    canopy(m, s)


def shell(m, s, wall):
    # East and west dressings follow the same order when walked clockwise.
    stops = spread(-108.5, 121, 20)
    outer = route(s, [(read(SHELL, v), v) for v in stops])
    base = 9 if s > 0 else 0
    floor = PLAZA if s > 0 else 6.4
    m.cap(outer[::-1]+[p[:2] for p in wall], 33.4, deck_tint)
    for a, b in ((outer[0], wall[0]), (outer[-1], wall[-1])):
        both(m, a, b, base, 33.4, white)
        w = m.wall(*((a, b[:2]) if a is outer[-1] else (b[:2], a)))
        for z in (12.5, 19, 25.5):
            w.panel(w.length*.52, z, w.length*.68, 3.9, "4a5554", .12)
    for i, (a, b) in enumerate(pairs(outer)):
        face(m, b, a, base, 34.5, white)
        face(m, a, b, 33.4, 34.5, white)
        w = m.wall(b, a)
        c, width = w.length/2, w.length
        # Recessed entry storey at the concourse.
        w.panel(c, floor, width, 4.5, pane, .06)
        for k in range(3 if m.detail else 1):
            if (i+k) % 3 == 0:
                w.panel(width*(k+.5)/3, floor+.1, 2.2, 2.9, lit("ffdc9f"), .12)
        w.panel(c, floor+4.5, width, .7, white, .5)
        if 2 <= i <= 5 or 14 <= i <= 17:
            z0 = floor+6.2
            w.panel(c, z0, width, 32.4-z0, mesh, .75)
            if m.detail:
                for j in range(1, 6):
                    w.panel(c, z0+j*(32.4-z0)/6, width, .16, "b0a798", .84)
                w.panel(.1, z0, .22, 32.4-z0, "b0a798", .84)
        elif 8 <= i <= 12:
            w.panel(c, floor+5.8, width, 26.2-(floor-6.4), rooms, .1)
            for j in range(1, 7 if m.detail else 3):
                w.panel(c, floor+5.8+j*(3.05 if m.detail else 7), width, .42, steel, .5)
            if m.detail:
                w.panel(.15, floor+5.8, .3, 26.2-(floor-6.4), steel, .4)
        else:
            for z in ((18, 23, 28) if m.detail else (23,)):
                w.panel(c, z, width*.62, 1.25, "4b5a5c", .1)
    # Raised lift core and roof plant, offset toward opposite ends.
    for v, size, top in ((-19 if s > 0 else 31, 17, 40.2), (90, 9, 39.2), (-73, 7, 38)):
        u = read(SHELL, v)-(7.4 if size > 10 else 5.2)
        t = s*(.24 if v > 25 else -.22)
        if v > 80:
            t = s*.62
        if v < -60:
            t = -s*.5
        m.box(s*u, v, 33.4, 7, size, top-33.4, "cfcdc4", t, top="aeb0aa", bottom=False)
        if size > 10:
            face_u = read(SHELL, v)+1.1
            m.box(s*face_u, v, base, 3.4, 12, 37-base, white, t, top=white, bottom=False)
            for z in (17, 22, 27, 32) if m.detail else (22, 32):
                m.box(s*(face_u+.1), v, z, 3.5, 7.4, .9, "4b5a5c", t, bottom=False)
    if s > 0:
        # Low projecting entrance roof on the downtown concourse.
        m.box(125, -36, 13.4, 9, 20, .7, white, .1)
        for y in (-44, -36, -28):
            m.column(128.4, y, PLAZA, .3, 2.8, steel, 6)


def canopy(m, s):
    n = 20
    dz = 0 if s > 0 else -.8
    stops = spread(-107.5, 121, n)
    lift = lambda v: dz*(1-abs(v-6)/115)
    inner = route(s, [(read(INNER, v), v, read(CREST, v)+lift(v)) for v in stops])
    outer = route(s, [(read(TUBE, v)-read(GAP, v), v, read(EAVE, v)+lift(v)) for v in stops])
    ring = route(s, [(read(TUBE, v), v, read(RING, v)+lift(v)) for v in stops])
    feet = route(s, [(read(TUBE, v)-8.5, v, 33.4) for v in stops])
    sink = lambda p, d=.75: (p[0], p[1], p[2]-d)
    for i in range(n):
        a, b, p, q = inner[i], inner[i+1], outer[i], outer[i+1]
        m.quad(a, b, q, p, fabric)
        m.quad(sink(b), sink(a), sink(p), sink(q), "c9cdc8")
        m.quad(sink(a), sink(b), b, a, steel)
        m.quad(sink(q), sink(p), p, q, steel)
        m.beam(ring[i], ring[i+1], .42, steel, 5 if m.detail else 3)
    for i in range(1, n):
        a, p, r, f = inner[i], outer[i], ring[i], feet[i]
        if m.detail:
            up = lambda c: (c[0], c[1], c[2]+.06)
            m.beam(up(a), up(p), .17, "cfd3d0", 4)
        if 2 <= i <= n-2:
            m.beam(f, r, .75, steel, 5 if m.detail else 3, .34)
            m.beam(p, r, .27, steel, 4 if m.detail else 3)
            if m.detail:
                m.beam((*f[:2], 34), sink(p), .33, steel, 4)
                nxt = feet[i+1]
                m.wire(r, (*nxt[:2], 33.6), .12, steel)
        if i % 2:
            w = m.wall(sink(inner[i], 1)[:2], inner[i+1][:2])
            w.panel(w.length/2, a[2]-1.55, 3.6, .7, lit("fff7df"), .1)
            m.light(a[0]-s*6, a[1], a[2]-3, 24, "fff2d2")


def board(m, a, b, spine, low, high, wing, legs):
    """A blank video display with a slim pointed roof behind and over it.

    A to B runs left to right as seen from the field.
    """
    w = m.wall(a, b)
    c = w.length/2
    width = w.length*.8
    w.box(c, low, width, 2.4, high-low, "39444a", -1.3, top="6b7476")
    w.panel(c, low+1.1, width-1.8, high-low-2.2, display("8a4a2c"), .02)
    if m.detail:
        for k in range(1, 6):
            w.panel(c-width/2+k*width/6, low, .24, 1.1, steel, .03)
            m.beam(w.pt(c-width/2+k*width/6, high, -1.3),
                   (*w.xy(c-width/2+k*width/6, -2), wing-.4), .16, steel, 4)
    rim = [w.xy(0, 0), w.xy(w.length, 0), spine]
    m.prism(rim, wing-.55, wing, steel, fabric, bottom=True)
    for t in legs:
        x, y = w.xy(w.length*t, -3.4)
        m.column(x, y, PLAZA-1, 1.1, wing-PLAZA, white, 8)


def plaza(m):
    polar = lambda r, t: (r*cos(radians(t)), r*sin(radians(t)))
    # Upper concourse from the south corner, past downtown, to the northwest.
    edge = {-126: 108, -112: 113, -98: 118, -85: 122, -80: 158, -70: 160, -60: 168, -50: 157, -40: 160, -30: 154, -20: 156,
            -10: 159, 0: 162, 10: 150, 20: 150, 30: 150, 40: 153, 50: 157, 60: 160, 70: 155,
            80: 152, 90: 161, 100: 164, 110: 162, 120: 154, 130: 147}
    ease = {t: (read(edge, t-8)+2*read(edge, t)+read(edge, t+8))/4 for t in range(-72, 124, 6)}
    ease = {-80: 146, **ease, 130: 147}
    out = [polar(read(ease, t), t) for t in range(-80, 131, 7)]
    out = [polar(r, t) for t, r in edge.items() if t < -80]+out
    inside = [(WALK[i % 36]-.6, 10*i) for i in range(13, -14, -1)]
    inn = [(r*cos(radians(t)), 4+r*sin(radians(t))) for r, t in inside]
    # Step round the raised southeast rows.
    inn[20:23] = [(39, -78), (39, -110), (20, -108), (0, -106), (-27, -99.5), (-28, -80)]
    m.cap(out+inn, PLAZA, deck_tint)
    for i, (a, b) in enumerate(pairs(out)):
        face(m, a, b, 8.9, PLAZA+1.05, concrete)
        face(m, b, a, PLAZA, PLAZA+1.05, concrete)
        lean = lambda p: (p[0]*.965, p[1]*.965)
        face(m, lean(a), lean(b), -2, 9, "757a76")
        if i > 4 and m.detail:
            for t in (.5,):
                x, y = along(a, b, t)
                m.column(x*.988, y*.988, -2, .55, 11, concrete, 6, cap=False)
    # Wall beneath the walkway where it meets the seating gaps.
    for a, b in [*pairs(inn[:21]), *pairs(inn[25:])]:
        face(m, a, b, 5, PLAZA+1, concrete)
    # Lower terrace along the river side.
    west = {130: 146, 140: 144, 150: 140, 160: 141, 170: 147, 180: 146, 190: 134, 200: 132,
            210: 133, 220: 133, 230: 139, 240: 140}
    line = [polar(r, t) for t, r in west.items()]
    back = [(-46, -92), (-76, -100), (-100, -78), (-114, -52), (-120, 6), (-114, 60), (-98, 90), (-72, 116)]
    m.cap(line+back, 6.4, deck_tint)
    for a, b in pairs(line):
        face(m, a, b, -3, 7.4, concrete)
        face(m, b, a, 6.4, 7.4, concrete)
    both(m, line[0], (-72, 116), 0, PLAZA, concrete)
    # Curving roofed walk behind the northwest stand, with its row of masts.
    outer = [(69.5, 109), (55, 121), (37.5, 134), (15, 141.5), (-10, 146.5), (-34, 147)]
    inner = [(-31.5, 137), (2, 130), (34, 124), (47.5, 119), (66, 107)]
    m.prism(outer+inner, 15.7, 16.5, white, "cbc9c0", bottom=True)
    for a, b in pairs(outer):
        for k in ((.25, .75) if m.detail else (.5,)):
            x, y = along(a, b, k)
            m.column(x*.985, y*.985, PLAZA, .4, 5.1, concrete, 6, cap=False)
            m.column(x*.985, y*.985, 16.5, .16, 4.5, steel, 4)
            m.light(x*.985, y*.985, 20.6, 7, "ffd49a", True)
    for t in range(-55, 60, 23):
        r = 143
        x, y = polar(r, t)
        if m.detail:
            m.column(x, y, PLAZA, .13, 6, "56605f", 5)
        m.light(x, y, PLAZA+6, 11, "ffcf91", True)


def south_building(m):
    """The pointed riverside wing below the southeast display."""
    main = [(-46, -104), (-58, -120), (-46, -131), (-30, -138.5), (-12, -146), (8, -152), (31, -157),
            (22, -132), (0, -124), (-26, -109)]
    m.prism(main, -1, 19.6, white, "dddcd4")
    m.prism([(-62, -96), (-67, -108), (-58, -120), (-46, -104), (-46, -97)], -1, 15.3, white, deck_tint)
    for i, (a, b) in enumerate(list(pairs(main))[1:6]):
        w = m.wall(a, b)
        c = w.length/2
        if i in (1, 2):
            w.panel(c, 8.5, w.length-.5, 10, mesh, .5)
            if m.detail:
                for j in range(1, 5):
                    w.panel(c, 8.5+2*j, w.length-.5, .15, "b0a798", .58)
        else:
            w.panel(c, 13, w.length*.8, 3.2, rooms, .1)
            w.panel(c, 8, w.length*.8, 2.4, rooms, .1)
    m.box(-2, -133, 19.6, 7, 4, 2.4, "b6bab6", -.4, bottom=False)


def build(m):
    football(m)
    lower_bowl(m)
    north_stands(m)
    for s in (-1, 1):
        stand(m, s)
    plaza(m)
    south_building(m)
    board(m, (28, -114.5), (-32, -113), (-2, -123.5), 22.5, 36.8, 40, (.3, .7))
    board(m, (-67, 105.5), (-15, 125.5), (-49, 122.5), 28.5, 43, 46.2, (.36, .72))
    m.column(-.5, -122, 38, .2, 13.9, steel, 5)
