"""Eight attached houses on Columbus Avenue, between Clarendon and Chandler.

Local +x runs northeast along the row, +y faces Columbus Avenue. Zero is the
front sidewalk. Party lines, bays, cornices and roofs follow the city's 3D
model and USGS lidar. Openings, trim and rear windows are drawn by eye.
"""
from art import ashlar, brick, glass, metal, shingle, window
from math import cos, pi, sin

PLACE = dict(name="294–312 Columbus Avenue", at=[-71.07420914, 42.34639623],
             angle=47.542, group="building", view=[2, 3, 7, 18.95, 56, 197], detail=60,
             anchor=[0, 0, 19.5],
             replace=[[(-36, -5.5), (36, -5.5), (36, 5.5), (-36, 5.5)]])

RED, ORANGE, DEEP = brick("aa6553"), brick("bd7458"), brick("9c5c4d")
STUCCO = ashlar("c9b28d")
CREAM, BROWN, DARK = "ddd5c4", "8b7a69", "3d4143"
COPPER, SLATE, ROOF = metal("7f9c8c"), shingle("6e7377"), "5b6266"
PANE, LAMP = glass("40515a"), window("6f8088")
DOOR, IRON = "9a5b2c", "2f3335"
REAR, FRONT = -6.45, 6.3


def lit(house, floor, bay):
    """The same scattered rooms glow at both detail levels."""
    return (house*37 + floor*53 + bay*71 + house*floor*bay*13) % 100 < 19


def opening(m, w, s, z, wide, high, on, head=CREAM, sill=True, out=.05):
    w.panel(s, z, wide, high, LAMP if on else PANE, out)
    if not m.detail:
        return
    if head:
        w.box(s, z+high, wide+.26, .2, .24, head, .08)
    if sill:
        w.box(s, z-.13, wide+.18, .2, .13, head or BROWN, .08)
    w.panel(s, z+high*.5-.035, wide, .07, DARK, out+.03)


def bow(a, b, deep, y=FRONT):
    """Front outline of a rounded bay, listed from high x to low x."""
    return [(b+(a-b)*k, y+deep*d) for k, d in
            ((0, 0), (.09, .56), (.4, 1), (.6, 1), (.91, .56), (1, 0))]


def square(a, b, deep, y=FRONT):
    return [(b, y), (b, y+deep), (a, y+deep), (a, y)]


def grow(points, k):
    """Push a front outline toward the street, for cornices and water tables."""
    c = (points[0][0]+points[-1][0])/2
    return [(c+(x-c)*(1+k/2.2), y+k) for x, y in points]


def shell(m, x0, x1, z, top, paint, front=(), cap=False, y=FRONT, rear=REAR):
    ring = [(x0, rear), (x1, rear), (x1, y), *front, (x0, y)]
    clean = [p for i, p in enumerate(ring) if p != ring[i-1]]
    m.prism(clean, z, top, paint, cap)


def cornice(m, x0, x1, bay, z, paint, y=FRONT, h=.5):
    """A continuous eave that wraps the bay. Its lid also roofs the bay."""
    line = [(x1, y+.3), *(grow(bay, .3) if bay else ()), (x0, y+.3)]
    ring = [(x0, y-.4), (x1, y-.4), *line]
    m.prism(ring, z, z+h, paint)
    if m.detail and bay:
        for i in range(12):
            m.box(x0+(x1-x0)*(i+.5)/12, y+.1, z-.16, .16, .22, .16, paint, bottom=False) \
                if not bay[-1][0]-.1 < x0+(x1-x0)*(i+.5)/12 < bay[0][0]+.1 else None


def mansard(m, x0, x1, z, top, y=FRONT, slope=.85, rear=REAR, wall=RED):
    a = [(x0, rear), (x1, rear), (x1, y), (x0, y)]
    b = [(x0, rear), (x1, rear), (x1, y-slope), (x0, y-slope)]
    m.quad((*a[2], z), (*a[3], z), (*b[3], top), (*b[2], top), SLATE)
    for p, q, r in ((a[1], a[2], b[2]), (a[3], a[0], b[3])):
        if p == a[1]:
            m.quad((*p, z), (*q, z), (*r, top), (*p, top), wall)
        else:
            m.quad((*p, z), (*q, z), (*q, top), (*r, top), wall)
    m.quad((*a[0], z), (*a[1], z), (*a[1], top), (*a[0], top), wall)
    m.cap(b, top, ROOF)


def dormer(m, x, z, wide, high, on, y=FRONT, paint=CREAM, roof=COPPER, broad=False):
    """Photographs show a small dormer at the stair and a broad one on the bay."""
    face = y+(.55 if broad else -.02)
    back = y-1.2
    m.box(x, (face+back)/2, z, wide, face-back, high, paint, bottom=False, top=False)
    w = m.wall((x+wide/2, face), (x-wide/2, face))
    n = 2 if broad else 1
    for i in range(n):
        opening(m, w, wide*(i+.5)/n, z+.45, (wide-.3*(n+1))/n, high-.75, on if i == 0 else False, None, False)
    # Low arched lid, five facets.
    pts = [(x+(wide/2+.14)*cos(pi*i/5), z+high+.36*sin(pi*i/5)) for i in range(6)]
    for (a, h), (b, k) in zip(pts, pts[1:]):
        m.quad((a, face+.14, h), (a, back, h), (b, back, k), (b, face+.14, k), roof)
    for (a, h), (b, k) in zip(pts[1:-1], pts[2:]):
        m.tri((pts[0][0], face+.14, pts[0][1]), (a, face+.14, h), (b, face+.14, k), paint)


def stoop(m, x, rise, wide=1.7, y=FRONT, paint=BROWN, run=2.9):
    if not m.detail:
        m.box(x, y+run/2, 0, wide, run, rise*.55, paint, bottom=False)
        return
    n = round(rise/.2)
    m.box(x, y+.4, 0, wide, .8, rise, paint, bottom=False)
    for i in range(n-1):
        d = (run-.8)/(n-1)
        m.box(x, y+.8+d*(i+.5), 0, wide, d, rise*(n-1-i)/n, paint, bottom=False)
    for k in (-1, 1):
        u = x+k*(wide/2+.1)
        m.prism([(u-.11, y), (u+.11, y), (u+.11, y+.8), (u-.11, y+.8)], 0, rise+.22, paint)
        a, b = (y+.8, rise+.22), (y+run, .45)
        for v in (u-.11, u+.11):
            q = [(v, a[0], 0), (v, b[0], 0), (v, b[0], b[1]), (v, a[0], a[1])]
            m.quad(*(q if v > u else q[::-1]), paint)
        m.quad((u-.11, a[0], a[1]), (u+.11, a[0], a[1]), (u+.11, b[0], b[1]), (u-.11, b[0], b[1]), paint)
        m.quad((u+.11, b[0], 0), (u-.11, b[0], 0), (u-.11, b[0], b[1]), (u+.11, b[0], b[1]), paint)
        m.beam((u, a[0], a[1]+.65), (u, b[0], b[1]+.65), .03, IRON, 3)


def entry(m, w, s, z, stone, arched=True):
    w.panel(s, z, 1.75, 3.0, stone, .06)
    if arched:
        w.arch(s, z, 1.25, 2.75, PANE, .09, 6)
    else:
        w.panel(s, z, 1.25, 2.7, PANE, .09)
    w.panel(s, z, 1.2, 2.05, DOOR, .12)
    if m.detail:
        for k in (-1, 1):
            w.box(s+k*.8, z, .24, .28, 2.45, stone, .12)
            w.panel(s+k*.3, z+.85, .27, .9, PANE, .14)
        w.box(s, z+2.95, 2.0, .42, .2, stone, .16)


def yard(m, x0, x1, gap, y=9.25):
    """Low iron fence at the lot line, open at the front walk."""
    if not m.detail:
        return
    for a, b in ((x0+.15, gap-1.05), (gap+1.05, x1-.15)):
        if b-a < .5:
            continue
        m.box((a+b)/2, y, 0, b-a, .18, .22, BROWN, bottom=False)
        m.beam((a, y, .95), (b, y, .95), .028, IRON, 3)
        n = max(2, round((b-a)/.42))
        for i in range(n+1):
            m.beam((a+(b-a)*i/n, y, .2), (a+(b-a)*i/n, y, 1.03), .02, IRON, 3)


def back(m, house, x0, x1, floors, y=REAR, n=3, paint=BROWN):
    w = m.wall((x0, y), (x1, y))
    for f, z in enumerate(floors):
        for i in range(n):
            opening(m, w, (x1-x0)*(i+.5)/n, z, .95, 1.65, lit(house+9, f, i), None if f else paint, m.detail)


def deck(m, x, y, z, w, d, tone="a98f73", rail=CREAM):
    m.box(x, y, z, w, d, .28, tone, bottom=False)
    if m.detail:
        ring = [(x-w/2, y-d/2), (x+w/2, y-d/2), (x+w/2, y+d/2), (x-w/2, y+d/2)]
        m.rail([(*p, z+1.2) for p in ring], .045, rail, 4, True)
        for i in range(4):
            for k in (0, .5):
                p, q = ring[i], ring[(i+1) % 4]
                u, v = p[0]+(q[0]-p[0])*k, p[1]+(q[1]-p[1])*k
                m.beam((u, v, z+.28), (u, v, z+1.2), .04, rail, 4)


def chimney(m, x, y, z, h, w=.75, d=1.1):
    m.box(x, y, z, w, d, h, DEEP, bottom=False)
    if m.detail:
        m.box(x, y, z+h, w+.16, d+.16, .14, BROWN)
        for k in (-.25, .25):
            m.column(x, y+k, z+h+.14, .13, .34, "a9694f", 6)


def victorian(m, i, x0, x1, bay, paint, trim, stone, rounded):
    """Raised basement, three brick floors and a slated top story."""
    a, b = bay
    front = bow(a, b, .92) if rounded else square(a, b, .88)
    shell(m, x0, x1, 0, 13.1, paint, front)
    cornice(m, x0, x1, front, 12.6, COPPER)
    mansard(m, x0, x1, 13.1, 15.6, wall=paint)
    door = (b+x1)/2
    # Stone base course on the bay. The floor heights are estimates.
    if m.detail:
        line = [(x1, FRONT+.05), *grow(front, .05), (x0, FRONT+.05)]
        m.prism([(x0, FRONT-.2), (x1, FRONT-.2), *line], 1.8, 2.08, trim)
    w = m.wall((x1, FRONT), (b, FRONT))
    mid = w.length/2
    entry(m, w, mid, 1.85, stone, rounded)
    for f, z in enumerate((6.15, 9.35)):
        opening(m, w, mid, z, 1.0, 2.05, lit(i, f+1, 0), trim)
    faces = [(front[1], front[2]), (front[3], front[4])] if rounded else [(front[1], front[2])]*2
    for j, (p, q) in enumerate(faces):
        w = m.wall(p, q)
        s = w.length/2 if rounded else w.length*(.27+.46*j)
        wide = .95
        opening(m, w, s, .4, wide, 1.05, lit(i, 7, j), None)
        for f, (z, h) in enumerate(((2.65, 2.45), (6.15, 2.05), (9.35, 2.05))):
            opening(m, w, s, z, wide, h, lit(i, f, j+1), trim)
    dormer(m, (a+b)/2, 13.1, 2.5, 1.85, lit(i, 4, 1), broad=True)
    dormer(m, door, 13.1, 1.25, 1.7, lit(i, 4, 0))
    stoop(m, door, 1.85)
    yard(m, x0, x1, door)
    back(m, i, x0, x1, (1.0, 4.1, 7.2, 10.3, 13.0))


def build(m):
    # Party lines, southwest to northeast: 312, 310, 308, 306, 304 ... 294.
    P = [-36.8, -25.0, -18.2, -11.25, -4.2, 2.8, 9.7, 16.6, 23.3, 30.1, 36.8]

    # 298 and 300 have round bows. 302 and 304 have square bays.
    victorian(m, 3, -4.2, 2.8, (-4.05, -.75), STUCCO, "b39c7a", BROWN, False)
    victorian(m, 4, 2.8, 9.7, (2.95, 6.3), RED, CREAM, CREAM, False)
    victorian(m, 5, 9.7, 16.6, (9.85, 13.4), RED, CREAM, BROWN, True)
    victorian(m, 6, 16.6, 23.3, (16.75, 20.2), DEEP, "bab2a5", BROWN, True)

    # 306, a plain modern brick front with wide grouped windows.
    x0, x1 = -11.25, -4.2
    front = square(-11.2, -7.1, .65)
    shell(m, x0, x1, 0, 15.75, ORANGE, front)
    m.cap([(x0, REAR), (x1, REAR), (x1, FRONT), *front, (x0, FRONT)], 15.6, ROOF)
    m.prism([(x0, FRONT-.25), (x1, FRONT-.25), (x1, FRONT+.08), (-7.02, FRONT+.08), (-7.02, FRONT+.73),
             (x0, FRONT+.73)], 15.75, 15.9, BROWN, bottom=True)
    w, v = m.wall((x1, FRONT), (-7.1, FRONT)), m.wall(front[1], front[2])
    for f, z in enumerate((1.15, 4.35, 7.5, 10.6, 13.2)):
        h = 1.9 if f < 4 else 1.65
        opening(m, w, .85, z, .85, h, lit(2, f, 0), None)
        for j in range(3):
            opening(m, v, 2.05+(j-1)*1.12, z, 1.02, h, lit(2, f, j+1), None, False)
        if m.detail:
            v.box(2.05, z-.14, 3.5, .16, .13, "a2543d", .06)
            for e in (-.56, .56):
                v.box(2.05+e, z, .1, .1, h, DARK, .1)
    w.panel(2.2, .1, 1.05, 2.85, PANE, .06)
    w.panel(2.2, .1, .95, 2.1, DOOR, .09)
    yard(m, x0, x1, x1-2.2)
    back(m, 2, x0, x1, (1.0, 4.1, 7.2, 10.3, 13.0))

    # 308 steps back above its second floor.
    x0, x1 = -18.2, -11.25
    shell(m, x0, x1, 0, 6.6, ORANGE, y=FRONT+.2)
    m.cap([(x0, FRONT-.8), (x1, FRONT-.8), (x1, FRONT+.2), (x0, FRONT+.2)], 6.6, BROWN)
    shell(m, x0, x1, 6.6, 15.0, ORANGE, y=FRONT-.8)
    m.cap([(x0, REAR), (x1, REAR), (x1, FRONT-.8), (x0, FRONT-.8)], 14.9, ROOF)
    for y, floors in ((FRONT+.2, (1.15, 4.2)), (FRONT-.8, (7.5, 10.4, 12.7))):
        w = m.wall((x1, y), (x0, y))
        for f, z in enumerate(floors):
            k = f+(0 if y > FRONT else 2)
            opening(m, w, 1.1 if k else .75, z, 1.0, 1.75, lit(1, k, 0), None)
            for j in range(3):
                opening(m, w, 4.5+(j-1)*1.08, z, .98, 1.75, lit(1, k, j+1), None, False)
    w = m.wall((x1, FRONT+.2), (x0, FRONT+.2))
    w.panel(2.05, .1, 1.05, 2.85, PANE, .06)
    w.panel(2.05, .1, .95, 2.1, DOOR, .09)
    yard(m, x0, x1, x1-2.05)
    back(m, 1, x0, x1, (1.0, 4.1, 7.2, 10.3, 12.7))

    # 310 has a one-story front room in the yard and a bay above it.
    x0, x1 = -25.0, -18.2
    front = square(-24.8, -21.1, .75)
    shell(m, x0, x1, 0, 11.85, ORANGE, front)
    cornice(m, x0, x1, front, 11.4, DARK, h=.45)
    mansard(m, x0, x1, 11.85, 15.35, wall=ORANGE)
    m.box(-21.65, 7.95, 0, 5.9, 3.3, 4.65, ORANGE, bottom=False, top=ROOF)
    m.box(-21.65, 7.95, 4.65, 6.05, 3.45, .18, BROWN, bottom=True)
    w = m.wall((-18.7, 9.6), (-24.6, 9.6))
    w.panel(1.1, .1, 1.05, 2.85, PANE, .06)
    w.panel(1.1, .1, .95, 2.1, DOOR, .09)
    for j in range(3):
        opening(m, w, 3.95+(j-1)*1.1, 1.15, 1.0, 1.9, lit(8, 0, j), None, False)
    w, v = m.wall((x1, FRONT), (-21.1, FRONT)), m.wall(front[1], front[2])
    for f, z in enumerate((5.5, 8.7)):
        opening(m, w, 1.45, z, 1.0, 1.85, lit(8, f+1, 0), None)
        for j in range(2):
            opening(m, v, 1.0+j*1.7, z, 1.05, 1.85, lit(8, f+1, j+1), None)
    dormer(m, -22.95, 11.85, 2.5, 1.9, lit(8, 3, 1), broad=True)
    dormer(m, -19.7, 11.85, 1.25, 1.75, lit(8, 3, 0))
    back(m, 8, x0, x1, (1.0, 4.1, 7.2, 10.3, 12.9))

    # 312 is the wide, lower corner house beside the Chandler Street garden.
    x0, x1 = -36.8, -25.0
    ring = [(x0, REAR), (-35.8, REAR-.75), (-34.1, REAR-.75), (-33.0, REAR), (-28.7, REAR),
            (-28.7, -4.95), (x1, -4.95), (x1, FRONT)]
    bays = [square(-30.0, -27.4, .55), square(-35.9, -33.2, .55)]
    walls = ring+bays[0]+bays[1]+[(x0, FRONT)]
    m.prism(walls, 0, 9.98, RED, False)
    lid = [(x0-.1, FRONT-.4), (x1, FRONT-.4), (x1, FRONT+.28), (-27.1, FRONT+.28), (-27.1, FRONT+.83), (-30.3, FRONT+.83),
                     (-30.3, FRONT+.28), (-32.9, FRONT+.28), (-32.9, FRONT+.83), (-36.2, FRONT+.83),
                     (-36.2, FRONT+.28), (x0-.1, FRONT+.28)]
    m.prism(lid, 9.55, 9.98, CREAM)
    a = ring+[(x0, FRONT)]
    b = ring[:-1]+[(x1, FRONT-.8), (x0, FRONT-.8)]
    m.quad((x1, FRONT, 9.98), (x0, FRONT, 9.98), (x0, FRONT-.8, 12.9), (x1, FRONT-.8, 12.9), SLATE)
    for i, (p, q) in enumerate(zip(a, a[1:]+a[:1])):
        if i != len(ring)-1:
            m.quad((*p, 9.98), (*q, 9.98), (*b[(i+1) % len(b)], 12.9), (*b[i], 12.9), RED)
    m.cap(b, 12.9, ROOF)
    w = m.wall((x1, FRONT), (x0, FRONT))
    entry(m, w, 1.15, 1.25, BROWN, False)
    opening(m, w, 6.7, 2.05, .95, 2.2, lit(0, 0, 3), CREAM)
    for f, z in enumerate((5.0, 7.55)):
        for j, s in enumerate((1.15, 6.7)):
            opening(m, w, s, z, .95, 1.7 if f == 0 else 1.55, lit(0, f+1, j), CREAM)
    for k, line in enumerate(bays):
        v = m.wall(line[1], line[2])
        for f, (z, h) in enumerate(((2.05, 2.2), (5.0, 1.7), (7.55, 1.55))):
            for j in range(2):
                opening(m, v, v.length*(.27+.46*j), z, .9, h, lit(0, f, 4+k*2+j), CREAM)
        dormer(m, (line[0][0]+line[-1][0])/2, 9.98, 2.0, 1.95, lit(0, 4, k), broad=False)
    dormer(m, -26.15, 9.98, 1.2, 1.8, False)
    stoop(m, x1-1.15, 1.25, 1.9, run=2.1)
    yard(m, x0, x1, x1-1.15)
    # Sparse openings on the exposed garden wall.
    w = m.wall((x0, FRONT), (x0, REAR))
    for f, z in enumerate((2.05, 5.0, 7.55, 10.35)):
        for j, s in enumerate((3.2, 9.6)):
            opening(m, w, s, z, .9, 1.65, lit(11, f, j), CREAM)
    back(m, 12, -33.0, -28.7, (1.0, 4.2, 7.3, 10.3), n=2)
    back(m, 13, -28.7, x1, (1.0, 4.2, 7.3, 10.3), y=-4.95, n=2)

    # 296 is flat with four main floors and no slate story.
    x0, x1, y = 23.3, 30.1, 6.95
    shell(m, x0, x1, 0, 13.15, RED, y=y)
    m.cap([(x0, REAR), (x1, REAR), (x1, y), (x0, y)], 13.0, "a4a9a8")
    m.box((x0+x1)/2, y+.05, 12.75, x1-x0, .5, .45, CREAM)
    w = m.wall((x1, y), (x0, y))
    entry(m, w, 1.2, 1.1, BROWN, False)
    for f, z in enumerate((1.75, 4.95, 7.85, 10.55)):
        for j, s in enumerate((1.2, 3.55, 5.6)):
            if f or j:
                opening(m, w, s, z, 1.0, 1.95 if f < 2 else 1.75, lit(7, f, j), CREAM)
    stoop(m, x1-1.2, 1.1, 1.7, y=y, run=1.8)
    yard(m, x0, x1, x1-1.2)
    back(m, 7, x0, x1, (1.0, 4.3, 7.5, 10.5))

    # 294 ends the row with a full-width bow at the front and the rear.
    x0, x1 = 30.1, 36.8
    shape = [(1, 5.85), (.95, 6.35), (.78, 6.95), (.62, 7.15), (.38, 7.15), (.22, 6.95), (.05, 6.35), (0, 5.85)]
    face = [(x0+(x1-x0)*k, v) for k, v in shape]
    tail = [(x0+(x1-x0)*(1-k), -v-.35) for k, v in shape]
    ring = tail+face
    m.prism(ring, 0, 13.8, DEEP, False)
    c = ((x0+x1)/2, 0)
    inner = [(c[0]+(x-c[0])*.9, v*.955) for x, v in ring]
    m.cap(inner, 12.75, ROOF)
    m.sides(inner[::-1], 12.75, inner[::-1], 13.8, DEEP)
    for (p, q), (r, s) in zip(zip(ring, ring[1:]+ring[:1]), zip(inner, inner[1:]+inner[:1])):
        m.quad((*p, 13.8), (*q, 13.8), (*s, 13.8), (*r, 13.8), CREAM)
    for side, line in enumerate((face, tail)):
        spots = ((1, .95), (3, 1.0), (5, .95))
        for j, (k, wide) in enumerate(spots):
            w = m.wall(line[k], line[k+1])
            for f, z in enumerate((1.75, 4.95, 7.85, 10.55)):
                if side == 0 and f == 0 and j == 0:
                    entry(m, w, w.length/2, .3, BROWN, False)
                    continue
                opening(m, w, w.length/2, z, wide, 1.85, lit(14+side, f, j), CREAM if side == 0 else None)
    w = m.wall((x1, -6.2), (x1, 5.85))
    for f, z in enumerate((1.75, 4.95, 7.85, 10.55)):
        for j, s in enumerate((2.8, 6.1, 9.4)):
            opening(m, w, s, z, .95, 1.75, lit(16, f, j), CREAM)
    yard(m, x0, x1, x1-1.0)

    # Rooftop masses at the positions and heights recorded by lidar.
    m.box(21.6, -.95, 15.6, 3.2, 4.0, 3.65, "8d8f8c", bottom=False, top="c4c6c1")
    deck(m, -7.7, -1.0, 15.6, 5.2, 4.4, "b4bbbb")
    deck(m, 5.6, -1.7, 15.6, 3.9, 5.2, "a59b8d")
    deck(m, -15.0, -2.4, 14.9, 4.4, 4.2, "9dacb1")
    deck(m, -21.8, -2.2, 15.35, 3.8, 3.8, "b08a62")
    deck(m, -34.2, -2.3, 12.9, 3.6, 5.0, "a78d72")
    for x, y, z, h in ((-4.2, 1.9, 15.6, 1.45), (2.55, 2.7, 15.6, 1.35), (9.2, 2.7, 15.6, 1.35),
                       (15.9, 2.7, 15.6, 2.0), (-11.2, 2.0, 15.6, 1.3), (-25.3, 2.0, 12.9, 3.1)):
        chimney(m, x, y, z, h)
    m.box(1.0, -.6, 15.6, 1.6, 1.8, 2.3, "9b7564", bottom=False)
    if m.detail:
        # Slatted canopy at the rear of 298, plus skylights and condensers.
        for i in range(8):
            m.box(15.2+i*.72, -4.6, 16.75, .16, 2.1, .12, CREAM)
        for y in (-3.6, -5.6):
            m.beam((14.9, y, 16.72), (20.6, y, 16.72), .06, CREAM, 4)
            for x in (15.0, 17.7, 20.5):
                m.beam((x, y, 15.6), (x, y, 16.7), .06, CREAM, 4)
        for x, y, z in ((-1.7, 2.2, 15.6), (12.6, .6, 15.6), (26.0, 1.0, 13.0), (33.2, 1.5, 12.75)):
            m.box(x, y, z, 1.2, 1.5, .28, CREAM, bottom=False, top=glass("7f98a3"))
        for x, y, z in ((8.8, -1.1, 15.6), (8.8, -3.4, 15.6), (-17.4, 1.6, 14.9), (-27.4, 1.5, 12.9),
                        (31.8, -2.8, 12.75), (28.6, -3.6, 13.0)):
            m.box(x, y, z, 1.0, .8, .85, "bfc4c2", bottom=False)
