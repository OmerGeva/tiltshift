"""369 Pine Street, the Exchange Block. Original geometry in local metres. See source.json.

Local +Y faces Pine Street and local +X faces the courtyard beside 333 Pine Street.
"""
from math import cos, pi, sin
from art import ashlar, brick, glass, metal, window

W, E, N, S = -12.15, 11.55, 14.95, -19.7      # wall planes
SE = 11.8                                      # the rear wing is slightly wider
NW, NE = -6.8, 6.35                            # the neck between the wings
Y0, Y1 = .25, -12.45                           # light courts
PLAN = [(W, S), (SE, S), (SE, Y1), (NE, Y1), (NE, Y0), (E, Y0), (E, N), (W, N),
        (W, Y0), (NW, Y0), (NW, Y1), (W, Y1)]
GROUND = [(W, S), (SE, S), (SE, Y1), (E, Y1), (E, N), (W, N)]

PLACE = dict(name="369 Pine Street", at=[-122.4019966, 37.7917505], angle=9,
             group="building", view=[0, 2, 15, 19.05, 52, 218], detail=54, replace=[GROUND])

BRICK, PALE, STONE = brick("b39a7d"), "d6cfc2", ashlar("d8cdb8")
TRIM, SHADE, ROOF = "e2d8c4", "c3b69f", "b9b8b2"
DARK, ROOM, SHOP = glass("35444d"), window("5f6d70"), glass("3c4745")
FRAME, PLANT = metal("4a4943"), metal("a4a9a8")
AWNING, GREEN, POT = "4b5452", "68804d", "8f7a62"

SILLS = [7.2, 10.45, 13.8, 17.15, 20.55, 23.95, 27.35]   # second to eighth floor
FRONT = [-8.1, -4.15, -.2, 3.7, 7.6]                      # x of the Pine Street bays
SIDE = [3.3, 7.2, 11.1]                                   # y of the front wing's side bays
# The three finished fronts, with how each corner moves when a course projects.
PATH = [(10.2, Y0), (E, Y0), (E, N), (W, N), (W, Y0), (-10.2, Y0)]
MITRE = [(0, -1), (1, -1), (1, 1), (-1, 1), (-1, -1), (0, -1)]


def course(m, z, top, out, tint):
    """A moulding around the front wing, with mitred corners."""
    a = [(x+out*u, y+out*v) for (x, y), (u, v) in zip(PATH, MITRE)]
    for i in range(5):
        p, q, r, s = a[i], a[i+1], PATH[i+1], PATH[i]
        m.quad((*p, z), (*q, z), (*q, top), (*p, top), tint)
        m.quad((*p, top), (*q, top), (*r, top), (*s, top), tint)
        m.quad((*s, z), (*r, z), (*q, z), (*p, z), tint)
    for i, j in ((0, 0), (5, 5)):
        p, s = a[i], PATH[j]
        ends = ((*s, z), (*p, z), (*p, top), (*s, top))
        m.quad(*(ends if i == 0 else ends[::-1]), tint)


def occupied(seed, floor, bay, k):
    """About one sash in seven, scattered over floors, bays and facades."""
    return (seed*31+floor*47+bay*23+k*59+floor*bay*13) % 101 < 15


def pair(m, wall, s, z, h, seed, floor, bay, trim=TRIM):
    """Two sashes with a slim mullion. The same rooms are lit in both levels."""
    if not m.detail:
        wall.panel(s, z, 2.7, h, DARK, .05)
        wall.panel(s, z, .3, h, trim if trim == PALE else BRICK, .08)
    for k, d in enumerate((-.75, .75)):
        on = occupied(seed, floor, bay, k)
        if m.detail or on:
            wall.panel(s+d, z, 1.2, h, ROOM if on else DARK, .05 if m.detail else .09)
        if m.detail:
            wall.panel(s+d, z+h*.5, 1.2, .09, FRAME, .08)
    if m.detail:
        wall.box(s, z-.18, 3.0, .3, .18, trim, .1)


def arch_ring(m, wall, s, z, r, width, tint, out, n=8):
    for j in range(n):
        a, b = pi*j/n, pi*(j+1)/n
        p = [wall.pt(s+q*cos(t), z+q*sin(t), out) for q, t in
             ((r, a), (r+width, a), (r+width, b), (r, b))]
        m.quad(*p, tint)


def awning(m, wall, s):
    """A round-headed fabric hood, 5.1 m at the crown."""
    n, rows = (10, 4) if m.detail else (6, 2)

    def at(i, j):
        t, u = pi*i/n, pi/2*j/rows
        return wall.pt(s+1.32*cos(t), 3.85+1.25*sin(t)*cos(u), .08+1.2*sin(t)*sin(u))
    for i in range(n):
        for j in range(rows):
            m.quad(at(i+1, j), at(i+1, j+1), at(i, j+1), at(i, j), AWNING)
        a, b = at(i, rows), at(i+1, rows)
        m.quad((*b[:2], 3.0), (*a[:2], 3.0), a, b, AWNING)


def shop(m, wall, s, seed, hood=False, door=False):
    wall.arch(s, 0 if door else .5, 2.5, 5.0 if door else 4.5, SHOP, .05, 10 if m.detail else 6)
    if (seed*7) % 5 < 2:
        wall.panel(s+.55, .9, .95, 1.9, window("8a7b60"), .09)
    if m.detail:
        arch_ring(m, wall, s, 3.75, 1.25, .3, TRIM, .1)
        wall.box(s, 5.0, .42, .4, .75, TRIM, .12)
        wall.box(s, 2.95, 2.5, .14, .14, FRAME, .09)
        for d in (-.42, .42):
            wall.box(s+d, .1, .08, .12, 2.9, FRAME, .09)
        if door:
            for d in (-1.55, 1.55):
                wall.box(s+d, 0, .5, .35, 3.75, TRIM, .12)
    if hood:
        awning(m, wall, s)


def finished(m, wall, bays, seed):
    """Paired sashes between shallow brick pilasters."""
    for f, z in enumerate(SILLS):
        for b, s in enumerate(bays):
            pair(m, wall, s, z, 2.1 if f else 2.2, seed, f, b)
    gap = abs(bays[1]-bays[0])
    lines = [(a+b)/2 for a, b in zip(bays, bays[1:])]
    lines = [bays[0]-gap/2] + lines + [bays[-1]+gap/2]
    for s in lines:
        wall.box(s, 10.4, .85, .18, 18.45, BRICK, .09, False)
        wall.box(s, 28.75, 1.02, .34, .75, TRIM, .12)
        if m.detail:
            wall.box(s, 28.2, .92, .24, .16, TRIM, .11)
            wall.box(s, 7.35, .55, .16, 1.95, SHADE, .06)
    # Plain oval plaques stand in for the carved shields at the corners.
    if m.detail:
        for s in (min(bays)-2.75, max(bays)+2.75):
            if .5 < s < wall.length-.5:
                x, y = wall.xy(s, .06)
                wall.box(s, 7.45, .95, .16, 1.85, TRIM, .06)
                ring = [wall.pt(s+.32*cos(pi*i/5), 8.37+.65*sin(pi*i/5), .17) for i in range(10)]
                for i in range(1, 9):
                    m.tri(ring[0], ring[i], ring[i+1], SHADE)


def parapet(m):
    """Coping and inner face, following the whole plan."""
    n, inner = len(PLAN), []
    for i, (x, y) in enumerate(PLAN):
        (a, b), (c, d) = PLAN[i-1], PLAN[(i+1) % n]
        u = (x-a, y-b) if abs(x-a) > abs(y-b) else (c-x, d-y)       # the edge along X
        v = (c-x, d-y) if u == (x-a, y-b) else (x-a, y-b)           # the edge along Y
        inner.append((x-.5*(1 if v[1] > 0 else -1), y+.5*(1 if u[0] > 0 else -1)))
    for i in range(n):
        a, b, c, d = PLAN[i], PLAN[(i+1) % n], inner[(i+1) % n], inner[i]
        m.quad((*a, 32), (*b, 32), (*c, 32), (*d, 32), TRIM)
        m.quad((*c, 30.9), (*d, 30.9), (*d, 32), (*c, 32), PALE)
    m.cap(inner, 30.9, ROOF)


def shrub(m, x, y, top, r):
    n, rows = (8, 5) if m.detail else (5, 3)
    m.box(x, y, 30.9, .9, .9, .7, POT, bottom=False)
    m.ellipsoid(x, y, 31.5, r, r, top-31.5, GREEN, n, rows)


def roofscape(m):
    x0, x1, y0, y1 = NW-.04, NE+.04, -2.8, 9.5
    cx, cy, w, d = (x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0
    m.box(cx, cy, 30.9, w, d, 4.1, PALE, top=ROOF, bottom=False)
    for x, y, a, b in ((cx, y0+.2, w, .4), (cx, y1-.2, w, .4),
                       (x0+.2, cy, .4, d-.8), (x1-.2, cy, .4, d-.8)):
        m.box(x, y, 35, a, b, .4, TRIM, bottom=False)
    # Long plant unit and smaller boxes on the penthouse.
    m.box(-3.65, 4.0, 35, 2.0, 6.0, 1.4, PLANT, bottom=False)
    m.box(-1.9, 7.8, 35, 2.4, 1.0, 1.0, PLANT, bottom=False)
    for x, y in ((-1.2, 2.9), (-1.2, 1.6), (1.25, 3.5)):
        m.box(x, y, 35, 1, 1, .6, PLANT, bottom=False)
    # Hedge planters around the front terrace, then a rear sitting area.
    for x, y, a, b in ((5.6, 13.9, 8.2, .9), (1.1, 11.7, .8, 3.4), (9.5, 11.6, .9, 3.6),
                       (7.6, 9.7, 2.9, .8), (1.6, -6.5, 6, .7), (-2.1, -4.6, .7, 3)):
        m.box(x, y, 30.9, a, b, .5, POT, bottom=False)
        m.box(x, y, 31.4, a-.12, b-.12, .7, GREEN, bottom=False)
    for x, y, top, r in ((1.6, 13.7, 33.2, .85), (9.3, 14.05, 33.2, .85), (9.5, 9.1, 33, .85),
                         (1.2, 10.1, 33.2, 1), (-2.3, -6.7, 32.9, 1.05), (5.1, -6.8, 32.9, .95),
                         (-10.5, .95, 33.2, .7)):
        shrub(m, x, y, top, r)
    north = m.wall((x1, y1), (x0, y1))
    for i, s in enumerate((2.2, 5.0, 8.1, 10.9)):
        north.panel(s, 32.3, 1.7, 1.7, ROOM if i == 1 else DARK, .05)
    for wall, k in ((m.wall((x1, y0), (x1, y1)), 2), (m.wall((x0, y1), (x0, y0)), 0)):
        for i, s in enumerate((3, 6.2, 9.4)):
            wall.panel(s, 32.5, 1.6, 1.5, ROOM if i == k else DARK, .05)
    if m.detail:
        for i in range(9):
            m.box(-3.65, 1.4+i*.65, 36.4, 1.7, .14, .1, FRAME, bottom=False)


def escape(m, wall, s, w):
    """Fire escape: a landing at each floor with a gooseneck ladder over the parapet."""
    for z in SILLS[1:]:
        wall.box(s, z-.35, w, 1.0, .12, FRAME, .55)
        if m.detail:
            rail = [wall.pt(s+a*w/2, z+.6, o) for a, o in ((-1, .08), (-1, 1.02), (1, 1.02), (1, .08))]
            m.rail(rail, .035, FRAME, 3)
            for p in rail[1:3]:
                m.beam((*p[:2], z-.25), p, .035, FRAME, 3)
            if z < 27:
                for d in (0, .5):
                    m.beam(wall.pt(s-w*.3, z-.25, .3+d), wall.pt(s+w*.3, z+3.05, .3+d), .04, FRAME, 3)
    for d in (-.22, .22):
        path = [wall.pt(s+d, 27, .5), wall.pt(s+d, 32.9, .5), wall.pt(s+d, 32.9, -.8), wall.pt(s+d, 31, -.8)]
        m.rail(path, .05, FRAME, 4 if m.detail else 3)


def build(m):
    # Pale ground floor fills the plot. Its roof is the floor of both light courts.
    m.prism(GROUND, -1.5, 6.95, STONE, ROOF)
    for i, (a, b) in enumerate(zip(PLAN, PLAN[1:]+PLAN[:1])):
        paint = BRICK if i in (5, 6, 7) else PALE
        m.quad((*a, 6.95), (*b, 6.95), (*b, 32), (*a, 32), paint)
    parapet(m)

    north, east = m.wall((E, N), (W, N)), m.wall((E, Y0), (E, N))
    west = m.wall((W, N), (W, Y0))
    finished(m, north, [E-x for x in FRONT], 1)
    finished(m, east, [y-Y0 for y in SIDE], 2)
    finished(m, west, [N-y for y in SIDE], 3)

    # Courses measured at 6.95, 10.3 and 31.25 m, with a plain stone frieze.
    course(m, 6.45, 6.75, .15, TRIM)
    course(m, 6.75, 7.0, .42, TRIM)
    course(m, 9.65, 10.05, .12, TRIM)
    course(m, 10.05, 10.35, .4, TRIM)
    course(m, 29.5, 30.75, .2, TRIM)
    course(m, 30.75, 31.25, .8, TRIM)
    course(m, 31.25, 32.0, .06, TRIM)
    if m.detail:
        course(m, 29.35, 29.5, .3, SHADE)
        for wall in (north, east, west):
            n = round(wall.length/.7)
            for i in range(n):
                wall.box((i+.5)*wall.length/n, 30.48, .3, .32, .27, TRIM, .36, False)
        # Shallow joints in the ground floor masonry at the corner piers.
        for wall in (north, east, west):
            for s in (.6, wall.length-.6):
                for i in range(6):
                    wall.panel(s, .9+i*.9, 1.1, .05, SHADE, .04)

    # Street arches: four hoods and an open middle entrance.
    for i, x in enumerate(FRONT):
        shop(m, north, E-x, i+1, hood=i != 2, door=i == 2)
    for i, y in enumerate(SIDE):
        shop(m, east, y-Y0, i+3)
        shop(m, west, N-y, i+5)
    # Broad windows below the light court, and the courtyard door canopy.
    low, back = m.wall((E, Y1), (E, Y0)), m.wall((W, Y0), (W, Y1))
    for wall, k in ((low, 0), (back, 2)):
        for i, s in enumerate((1.7, 4.8, 8.4, 11.2)):
            door = wall is low and i == 1
            wall.panel(s, 0 if door else .85, 2.2, 4.4 if door else 3.55, SHOP, .05)
            if i == k:
                wall.panel(s-.5, 1.1, .95, 1.9, window("8a7b60"), .09)
            if m.detail:
                wall.box(s, 2.9, 2.2, .14, .12, FRAME, .09)
                wall.box(s, .67 if not door else 4.4, 2.4, .24, .16, TRIM, .1)
    a, b = low.pt(3.3, 3.6, .08), low.pt(5.9, 3.6, .08)
    c, d = low.pt(5.9, 2.6, 1.5), low.pt(3.3, 2.6, 1.5)
    m.quad(d, c, b, a, AWNING)
    m.quad(a, b, c, d, AWNING)

    # Rear wing, light courts and south wall. Bays there are partly estimated.
    walls = m.walls(PLAN)
    for index, bays in ((1, [3.6]), (11, [3.65]), (0, [2.6, 6.9, 17.1, 21.3]),
                        (2, [2.75]), (10, [2.65]), (4, [2.6]), (8, [2.7]),
                        (3, [2.4, 6.35, 10.3]), (9, [2.4, 6.35, 10.3])):
        for f, z in enumerate(SILLS):
            if f == 0:
                continue
            for i, s in enumerate(bays):
                pair(m, walls[index], s, z, 2.05, index+4, f, i, PALE)
    escape(m, walls[0], 11.75, 4.6)
    escape(m, west, 7.75, 2.6)
    # Low skylights on the court roofs.
    for x in (-8.9, 8.2):
        for y in (-4, -8):
            m.box(x, y, 6.95, 2, 2, .7, PLANT, top=DARK, bottom=False)
    roofscape(m)

    # Two blank blade signs on the Pine Street corner.
    for s in (.25, 1.2):
        north.box(s, 4.75, .1, .8, 1.0, SHADE, .6)
