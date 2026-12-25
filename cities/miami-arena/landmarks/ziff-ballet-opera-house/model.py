"""Ziff Ballet Opera House, Miami. Stepped granite terraces around the stage tower.

The outlines, roof planes and leaning lobby wall follow USGS laser returns.
Metres from the middle of the building, with NE 13th Street to the south.
"""
from math import cos, sin, pi, hypot
from art import ashlar, convex_parts, edges, glass, metal, rectangle, warm

# Outlines run counterclockwise.
BASE = [(-42.73, -47.27), (-26.82, -47.27), (-23.61, -54.54), (-13.31, -54.93), (-13.31, -57.52),
        (23.51, -57.32), (23.82, -53.64), (37.62, -53.44), (43.93, -40.8), (43.93, -37.82),
        (42.23, -37.32), (42.23, -30.05), (31.2, -29.1), (30.6, -25.5), (29.5, -20.9),
        (27.6, -17.3), (24.2, -14.2), (23.1, -10.95), (24.42, -6.97), (28.52, 1.49),
        (35.42, 10.85), (40.23, 15.52), (45.03, 19.11), (51.03, 22.89), (56, 25.7),
        (56, 57.92), (35.52, 57.92), (35.52, 56.13), (-29.42, 55.13), (-59.04, 39.71),
        (-59.24, -12.64)]
BAND = [(-41.03, -43.59), (-27.32, -43.59), (14.01, -14.33), (15.81, -11.64), (18.81, -4.98),
        (21.21, 1.29), (25.02, 7.46), (29.72, 13.93), (35.52, 19.7), (41.53, 24.38), (46.53, 27.67),
        (51.03, 29.86), (55.33, 31.45), (55.33, 39.81), (35.42, 39.81), (35.42, 55.43),
        (-29.02, 54.34), (-57.74, 39.21), (-57.94, -9.26)]
SHELF = [(-40.23, -42.79), (-27.62, -42.79), (13.01, -11.94), (15.61, -1.99), (16.01, 5.97),
         (17.21, 13.44), (21.21, 23.88), (21.21, 54.54), (-28.82, 53.44), (-56.74, 38.71),
         (-56.94, -9.45)]
TERRACE = [(-31.42, -35.23), (11.41, -6.47), (7.6, 10.95), (5.7, 26.17), (-4.3, 49.66),
           (-26.62, 49.36), (-52.73, 35.73), (-53.03, -1.0), (-41.33, -25.08)]
WELL = [(-21.51, 47.57), (-16.51, 40.6), (-10.61, 35.43), (-5.0, 31.85), (1.4, 34.04), (-5.0, 48.17)]
HALL = [(-27.52, -43.29), (-21.51, -54.24), (32.62, -52.84), (-4.3, 24.28), (-27.42, 42.59),
        (-49.23, 30.85), (-50.03, 2.49)]
STAGE = [(-2.6, -49.86), (12.41, -42.3), (9.51, -38.31), (.8, 5.97), (-12.51, 25.28),
         (-27.72, 34.63), (-44.33, 26.07), (-48.43, 6.47), (-38.32, -13.63), (-7.6, -46.97)]
SKYLIGHT = [(-39.83, 11.64), (-21.61, 19.21), (-22.01, 21.2), (-29.82, 23.59), (-36.82, 20.3)]
# Ground-level outline. The entrance canopy projects past it, over the drop-off lane.
SITE = BASE[:3]+BASE[7:]
# About a metre of paving. The old tower at the plaza corner stays outside.
LOT = [(-27.5, -48.4), (-24.3, -55.7), (38.3, -54.5), (45.0, -41.1), (45.0, -37.0), (43.3,
       -36.5), (43.3, -29.0), (32.1, -28.1), (30.5, -20.5), (28.5, -16.6), (25.2, -13.6), (24.3,
       -10.9), (25.4, -7.4), (29.5, 0.9), (36.3, 10.1), (40.9, 14.7), (45.7, 18.2), (57.1, 25.1),
       (57.1, 59.0), (34.4, 59.0), (34.4, 57.2), (-29.7, 56.2), (-60.1, 40.4), (-60.3, -12.9),
       (-43.4, -48.4)]

PLACE = dict(name="Ziff Ballet Opera House", at=[-80.1898995, 25.7876144], angle=0,
             group="attraction", view=[0, 0, 13, 18.25, 57, -34], detail=60,
             replace=[SITE])

GRANITE = ashlar("d6cfc3")
PINK = ashlar("ae8d7c")
COPING = ashlar("e9e3d8")
LINE = "8d877e"
ROOF = "bdbfbc"
MEMBRANE = "c8cbca"
PALE = "cdd0ce"
SEAM = "70777a"
FRAME = metal("e6ebea")
STEEL = metal("b9c0c2")
PANE = glass("5d9294")
DARK = glass("3d4d54")
GLOW = warm("8fa79c")
SOFFIT = "6d6058"

# Roof planes z = ax+by+c in this frame.
FRONT, MID, BACK = (-.1015, .2004, 43.45), (-.0306, .0601, 44.12), (.2837, -.5635, 63.)
DROP = (-.4095, .8078, 69.23)
RING, NORTH, LOW = (.0275, -.0521, 35.99), (.0875, -.1854, 39.93), (.0157, -.0297, 32.13)
EAST, WEST = (-.1632, .3165, 45.33), (-.2219, .4348, 48.14)
FLAT = (0, 0, 30.)


def at(p, plane):
    return plane[0]*p[0]+plane[1]*p[1]+plane[2]


def below(ring, one, other):
    """Keep the part of a convex outline where one roof lies under another."""
    out = []
    for p, q in edges(ring):
        u, v = at(p, one)-at(p, other), at(q, one)-at(q, other)
        if u <= 0:
            out.append(p)
        if u*v < 0:
            t = u/(u-v)
            out.append((p[0]+(q[0]-p[0])*t, p[1]+(q[1]-p[1])*t))
    return out


def lowest(ring, planes):
    for one in planes:
        part = ring
        for other in planes:
            if other is not one and len(part) > 2:
                part = below(part, one, other)
        if len(part) > 2:
            yield part, one


def facet(m, a, b, shape, tint, out=0):
    """A flat polygon on a wall, drawn as (distance along, height)."""
    face = m.wall(a, b)
    for part in convex_parts(shape):
        points = [face.pt(s, z, out) for s, z in part]
        for i in range(1, len(points)-1):
            m.tri(points[0], points[i], points[i+1], tint)


def fold(m, cells, outline, foot, skip=()):
    """Sloping roof cells, plus the granite wall under each outer edge."""
    for cell, plane, tint in cells:
        top = [(*p, at(p, plane)) for p in cell]
        for i in range(1, len(top)-1):
            m.tri(top[0], top[i], top[i+1], tint)
        for p, q in edges(cell):
            if hypot(q[0]-p[0], q[1]-p[1]) < .3:
                continue
            for n, (a, b) in enumerate(edges(outline)):
                face = m.wall(a, b)
                off = [abs((x-a[0])*face.sn-(y-a[1])*face.cs) for x, y in (p, q)]
                if max(off) > .03:
                    continue
                g, h = at(p, plane), at(q, plane)
                if n not in skip:
                    m.quad((*p, foot), (*q, foot), (*q, h), (*p, g), GRANITE)
                trim(m, p, q, g, h, n not in skip)


def trim(m, a, b, g, h, line=True):
    """Pale coping and the dark reveal that runs below it."""
    face = m.wall(a, b)
    n = face.length
    m.quad(face.pt(0, g-.35, .12), face.pt(n, h-.35, .12), face.pt(n, h+.35, .12), face.pt(0, g+.35, .12), COPING)
    m.quad(face.pt(0, g+.35, .12), face.pt(n, h+.35, .12), face.pt(n, h+.35, -.45), face.pt(0, g+.35, -.45), COPING)
    if m.detail:
        m.quad(face.pt(n, h, -.45), face.pt(0, g, -.45), face.pt(0, g+.35, -.45), face.pt(n, h+.35, -.45), COPING)
        if line:
            m.quad(face.pt(0, g-2.1, .05), face.pt(n, h-2.1, .05), face.pt(n, h-1.8, .05), face.pt(0, g-1.8, .05), LINE)


def tier(m, ring, z, top, hidden=(), roof=ROOF, holes=()):
    for i, (a, b) in enumerate(edges(ring)):
        if i in hidden:
            continue
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), GRANITE)
        trim(m, a, b, top, top)
    m.cap(ring, top, roof, holes)


def ribbon(m, a, b, z, h, seed, start=0, stop=None):
    """Strip windows, paired mullions and a few occupied rooms."""
    face = m.wall(a, b)
    stop = face.length if stop is None else stop
    n = max(1, round((stop-start)/3.1))
    step = (stop-start)/n
    face.panel((start+stop)/2, z, stop-start, h, DARK, .06)
    for i in range(n):
        s = start+(i+.5)*step
        if (i*7+seed*5+i*i) % 11 < 3:
            face.panel(s, z+.2, step-.65, h-.4, GLOW, .11)
        if m.detail:
            face.panel(start+i*step+.3, z, .2, h, FRAME, .17)
            face.panel(start+i*step+.75, z, .1, h, FRAME, .17)
    if m.detail:
        for u in (.0, .62*h, h-.14):
            face.panel((start+stop)/2, z+u, stop-start, .13, FRAME, .15)


def screen(m, foot, head, n, rows, seed, share):
    """A glazed plane between a lower and an upper edge, each left to right."""
    (a, b), (e, f) = foot, head
    size, rise = hypot(b[0]-a[0], b[1]-a[1]), e[2]-a[2]
    nx, ny = (b[1]-a[1])/size, -(b[0]-a[0])/size

    def p(u, v, out=0):
        x, y, z = ((a[k]*(1-u)+b[k]*u)*(1-v)+(e[k]*(1-u)+f[k]*u)*v for k in range(3))
        return x+nx*out, y+ny*out, z

    def patch(u, v, w, h, tint, out):
        m.quad(p(u, v, out), p(u+w, v, out), p(u+w, v+h, out), p(u, v+h, out), tint)

    patch(0, 0, 1, 1, PANE, 0)
    for r in range(rows):
        for c in range(n):
            # The lobby is lit from within. Scattered panes stay dark between its galleries.
            if (c*7+r*11+c*r*3+seed+(c//2)*(r//3)) % 19 < share-3*(r % 5 == 4):
                patch((c+.08)/n, (r+.1)/rows, .84/n, .8/rows, GLOW, .06)
    wide, tall = .17/size, .17/rise
    for c in range(0, n+1, 1 if m.detail else 3):
        patch(c/n-wide/2, 0, wide*(1.5 if c % 3 == 0 else 1), 1, FRAME, .16)
    for r in range(0, rows+1, 1 if m.detail else 5):
        patch(0, r/rows-tall/2, 1, tall, FRAME, .13)


def arcade(m):
    """A shaded walk under the base, open on the streets and round the plaza."""
    for i, (a, b) in enumerate(edges(BASE)):
        face = m.wall(a, b)
        n = face.length
        m.quad((*a, 4.5), (*b, 4.5), (*b, 6.5), (*a, 6.5), GRANITE)
        trim(m, a, b, 6.5, 6.5, False)
        if n < 4:
            continue
        count = max(1, round(n/6.2))
        for c in range(count):
            s = (c+.5)*n/count
            x, y = face.xy(s, -.55)
            if m.detail:
                m.column(x, y, 0, .43, 4.55, PINK, 8, cap=False)
            elif c % 2 == 0:
                m.box(x, y, 0, .75, .75, 4.55, PINK, face.angle, top=False, bottom=False)
    m.cap(BASE, 6.5, ROOF)
    # Inner ground floor, about three metres behind the columns.
    inner = [(-41, -44.3), (-24.9, -44.3), (-21.5, -51.7), (22, -50.6), (36, -50.4), (40.9, -40.6),
             (39.2, -32.8), (29.6, -31.8), (29.3, -26.5), (28.2, -22.6), (26, -19.7), (21.9, -16.3),
             (20.2, -11), (21.5, -6), (26, 3.2), (33.2, 13), (38.3, 18), (43.2, 21.7), (54, 28),
             (54, 54.9), (38.5, 54.9), (38.5, 53.1), (-28.6, 52), (-56, 37.8), (-56.2, -12)]
    for i, (a, b) in enumerate(edges(inner)):
        face = m.wall(a, b)
        n = face.length
        m.quad((*a, 0), (*b, 0), (*b, 4.6), (*a, 4.6), PINK)
        if n < 3:
            continue
        bays = max(1, round(n/4.4))
        for c in range(bays):
            busy = i in (2, 3, 4, 13, 14, 15, 16) and c % 3 != 1 or (c*5+i*3) % 9 == 0
            if m.detail or busy:
                face.panel((c+.5)*n/bays, .35, n/bays-.8, 3.5, GLOW if busy else DARK, .08)
                if m.detail:
                    face.panel((c+.5)*n/bays, .35, .13, 3.5, FRAME, .14)
    if m.detail:
        for part in convex_parts(BASE):
            points = [(*p, 4.5) for p in part[::-1]]
            for i in range(1, len(points)-1):
                m.tri(points[0], points[i], points[i+1], SOFFIT)


def terraces(m):
    arcade(m)
    # Two continuous bands on the street sides. The lower one turns along the plaza curve.
    band = set(range(1, 3)) | {13, 14}
    tier(m, BAND, 6.4, 12.95, band)
    tier(m, SHELF, 12.8, 18.75, {1})
    for i in (3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 15, 16, 17, 18, 0):
        ribbon(m, BAND[i], BAND[(i+1) % len(BAND)], 7.05, 1.75, i)
    for i in (3, 4, 5, 6, 7, 8, 9, 10):
        ribbon(m, SHELF[i], SHELF[(i+1) % len(SHELF)], 13.3, 1.6, i+4)
    # Plain box at the boulevard corner. Its two display frames stay blank.
    m.box(45.42, 45.93, 6.4, 20.01, 22.39, 13.2, metal("c9c8c2"), top=ROOF, bottom=False)
    box = rectangle(45.42, 45.93, 20.01, 22.39)
    for i, (a, b) in enumerate(edges(box)):
        trim(m, a, b, 19.6, 19.6, False)
        if i in (1, 2):
            face = m.wall(a, b)
            face.panel(face.length/2, 7.6, face.length-1.6, 11, "dedcd5", .08)
            if m.detail:
                for z in (7.5, 18.5):
                    face.panel(face.length/2, z, face.length-1.4, .16, STEEL, .14)
                for s in (.8, face.length-.8):
                    face.panel(s, 7.5, .16, 11.1, STEEL, .14)


def plant(m):
    """Third terrace, its high corner screen and the open cooling yard."""
    tops = [25.1, 25.1, 25.1, 26.8, 30.3, 26.2, 25.1, 25.1, 25.1]
    m.cap(TERRACE, 25.1, ROOF, [WELL[::-1]])
    for i, (a, b) in enumerate(edges(TERRACE)):
        if i == 0:
            continue
        g, h = tops[i], tops[(i+1) % 9]
        m.quad((*a, 18.6), (*b, 18.6), (*b, h), (*a, g), GRANITE)
        if max(g, h) > 25.2:
            m.quad((*b, 25), (*a, 25), (*a, g), (*b, h), GRANITE)
        trim(m, a, b, g, h)
    ribbon(m, TERRACE[4], TERRACE[5], 19.3, 1.2, 3)
    for a, b in edges(WELL):
        m.quad((*b, 19), (*a, 19), (*a, 25.1), (*b, 25.1), GRANITE)
    m.cap(WELL, 19, "777d7c")
    # Raised cooling units. Six dark fan throats on one skid.
    a = 1.02
    m.box(-11, 41.3, 24.2, 13, 5.4, 5.6, metal("8d9c98"), a, top=metal("b8c1bd"))
    for u in (-4.2, 0, 4.2):
        for v in (-1.3, 1.3):
            x, y = -11+u*cos(a)-v*sin(a), 41.3+u*sin(a)+v*cos(a)
            if m.detail:
                m.column(x, y, 29.8, 1.05, .3, "4c5554", 10)
    if m.detail:
        for u in (-5.8, 5.8):
            for v in (-2.2, 2.2):
                m.box(-11+u*cos(a)-v*sin(a), 41.3+u*sin(a)+v*cos(a), 19, .3, .3, 5.2, STEEL, a, top=False, bottom=False)
        # Bracing behind the high screen wall.
        p, q = (-5.4, 47.4), (.6, 34.3)
        for i in range(5):
            f, g = i/5, (i+1)/5
            s = [(p[0]+(q[0]-p[0])*t, p[1]+(q[1]-p[1])*t) for t in (f, (f+g)/2, g)]
            m.wire((*s[0], 25.4), (*s[1], 28.6-2*f), .13, FRAME)
            m.wire((*s[1], 28.6-2*f), (*s[2], 25.4), .13, FRAME)


def hall(m):
    """Auditorium shoulder, stage tower and the folded roofs that fall to the lobby."""
    cells = []
    # The north corner is a lower shelf where it would dip under the inclined shoulder.
    cells.append((below(HALL, NORTH, LOW), LOW, ROOF))
    rest = below(HALL, LOW, NORTH)
    # The two shoulders fold down on their own side of the stage tower.
    axis = (.89, .46, 26.5)
    zero, back = (0, 0, 0), tuple(-v for v in axis)
    halves = (lowest(below(rest, back, zero), [RING, NORTH, EAST]), lowest(below(rest, axis, zero), [RING, NORTH, WEST]))
    for cell, plane in (item for half in halves for item in half):
        if plane in (EAST, WEST):
            level = below(cell, plane, FLAT)
            high = below(cell, FLAT, plane)
            if len(level) > 2:
                cells.append((level, FLAT, ROOF))
            if len(high) > 2:
                cells.append((high, plane, MEMBRANE))
        else:
            cells.append((cell, plane, ROOF))
    fold(m, cells, HALL, 18.5, {0, 1, 2})
    fold(m, [(c, p, PALE if p is not BACK else ROOF) for c, p in lowest(STAGE, [FRONT, MID, BACK, DROP])],
         STAGE, 28.5)
    lift = [(*p, at(p, BACK)+.14) for p in SKYLIGHT]
    for i in range(1, len(lift)-1):
        m.tri(lift[0], lift[i], lift[i+1], "4d5356")
    if m.detail:
        for one, other in ((FRONT, MID), (MID, BACK), (FRONT, DROP)):
            crease(m, one, other)
    flanks(m)


def crease(m, one, other):
    """A narrow dark expansion joint where two roof planes meet."""
    ends = []
    for p, q in edges(STAGE):
        u, v = at(p, one)-at(p, other), at(q, one)-at(q, other)
        if u*v < 0:
            t = u/(u-v)
            ends.append((p[0]+(q[0]-p[0])*t, p[1]+(q[1]-p[1])*t))
    if len(ends) == 2:
        a, b = [(*p, at(p, one)+.12) for p in ends]
        n = hypot(b[0]-a[0], b[1]-a[1])
        x, y = -(b[1]-a[1])/n*.35, (b[0]-a[0])/n*.35
        m.quad((a[0]-x, a[1]-y, a[2]), (b[0]-x, b[1]-y, b[2]), (b[0]+x, b[1]+y, b[2]), (a[0]+x, a[1]+y, a[2]), SEAM)


LEAN = 2.75  # The lobby glass overhangs by this much between the base and the roof.


def flanks(m):
    """Two long granite walls and the glazed lobby that leans out between them."""
    a, b, c, d = HALL[0], HALL[1], HALL[2], HALL[3]
    west, east = m.wall(a, b), m.wall(c, d)

    def height(p, plane):
        return max(30, min(at(p, plane), at(p, RING)))

    def slope(face, plane):
        points = []
        for i in range(241):
            s = face.length*i/240
            z = height(face.xy(s), plane)
            if i > 1 and abs((z-points[-1][1])/(s-points[-1][0])-(points[-1][1]-points[-2][1])/(points[-1][0]-points[-2][0])) < .004:
                points.pop()
            points.append((s, z))
        return points

    foot = LEAN/abs(west.sn)
    n = west.length
    facet(m, a, b, [(0, 6.4), (n-foot, 6.4), (n, 30)]+slope(west, WEST)[::-1][1:], GRANITE)
    foot, bay = LEAN/abs(east.sn), 8.6
    n = east.length
    facet(m, c, d, [(bay+foot, 6.4), (n, 6.4)]+[(s, z) for s, z in slope(east, EAST)[::-1] if s > bay]+[(bay, 30)], GRANITE)
    # South screen and its return on the boulevard side.
    p, q = west.xy(west.length-LEAN/abs(west.sn)), east.xy(foot)
    screen(m, ((*p, 6.5), (*q, 6.5)), ((*b, 29.9), (*c, 29.9)), 27, 15, 2, 8)
    r = east.xy(bay+foot)
    screen(m, ((*q, 6.5), (*r, 6.5)), ((*c, 29.9), (*east.xy(bay), 29.9)), 3, 15, 5, 9)
    # Small slots near the west edge of the lobby.
    for i in range(5):
        west.panel(west.length-3.9-i*.28, 21.6-i*3.4, 3.1, .75, DARK, .07)
    # The long reveal that turns down across both granite walls.
    if m.detail:
        for s, t, y, z in ((13, 29, 28.3, 27.2), (29, 52, 27.2, 20.4)):
            m.quad(east.pt(s, y, .06), east.pt(t, z, .06), east.pt(t, z+.32, .06), east.pt(s, y+.32, .06), LINE)
    lantern(m, east)


def lantern(m, wall):
    """Tapered glass bay over the plaza entrance, with two rounded balconies."""
    s, low, high = 31, 6.5, 25.1
    foot = [(s-5.4, 0), (s-3.7, 6.3), (s+3.7, 6.3), (s+5.4, 0)]
    head = [(s-3.9, 0), (s-2.6, 4.8), (s+2.6, 4.8), (s+3.9, 0)]
    for i, count in enumerate((3, 4, 3)):
        screen(m, [wall.pt(u, low, v) for u, v in foot[i:i+2]],
               [wall.pt(u, high, v) for u, v in head[i:i+2]], count, 11, i*3+1, 8)
    top = [wall.pt(u, high, v) for u, v in head]
    m.quad(*top, COPING)
    for z, out in ((6.6, 7.3), (15.6, 6.5)):
        arc = [(s+2.7*cos(pi*i/8), out-1.3+1.5*sin(pi*i/8)) for i in range(9)][::-1]
        for (u, v), (w, x) in zip(arc, arc[1:]):
            m.quad(wall.pt(u, z, v), wall.pt(w, z, x), wall.pt(w, z+.9, x), wall.pt(u, z+.9, v), STEEL)
            if m.detail:
                m.wire(wall.pt(u, z+1.9, v), wall.pt(w, z+1.9, x), .05, FRAME)
                m.wire(wall.pt(u, z+.9, v), wall.pt(u, z+1.9, v), .04, FRAME)
        floor = [wall.pt(u, z+.9, v) for u, v in arc]
        under = [wall.pt(u, z, v) for u, v in arc][::-1]
        for ring in (floor, under):
            for i in range(1, len(ring)-1):
                m.tri(ring[0], ring[i], ring[i+1], STEEL)


def canopies(m):
    """Blank metal fascias where the entrances have signs."""
    m.wall(BASE[4], BASE[5]).panel(18.4, 4.75, 28, 1.35, STEEL, .16)
    for i in (12, 13, 14):
        face = m.wall(BASE[i], BASE[i+1])
        face.panel(face.length/2, 4.65, face.length, 1.6, metal("d5dadb"), .16)
    if m.detail:
        path = [(*p, 7.75) for p in BASE[12:25]]
        for a, b in zip(path, path[1:]):
            m.wire(a, b, .05, FRAME)
            m.wire((a[0], a[1], 6.8), a, .05, FRAME)


def build(m):
    terraces(m)
    plant(m)
    hall(m)
    canopies(m)
    # Warm pools at the walks and entrances only. The terraces above stay dark.
    for x, y, r in ((5, -61, 9), (44, -47, 7), (35, -20, 6), (36, 4, 7), (50, 16, 7),
                    (-56, -30, 7), (-63, 14, 7), (-20, 60, 7), (30, 61, 7)):
        m.light(x, y, 2.4, r, "ffd9a0")
