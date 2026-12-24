"""The Old Well: eight fluted columns, a copper dome and the 2023 granite path.

Local -Y faces South Building across the street. +Y runs down the sloped path.
Position, grade and top come from lidar. Small parts are judged by eye.
"""
from math import cos, sin, pi, tau, sqrt
from art import circle, washed, metal, pavers, rectangle

PLACE = dict(name="Old Well", at=[-79.0512323, 35.9120648], angle=25,
             group="monument", view=[0, .6, 2.2, 21.45, 60, 128], detail=46,
             area=circle(0, 0, 7.6, 24), replace=[])

WHITE = "f5f2ea"
GLOW = washed("d9cdb6")     # the inside catches the light at night
TRIM = "f3f0e7"
CEILING = washed("e6d9c0")
COPPER = "879c8e"
SEAM = "667c6f"
GRANITE = "bcbbb4"
TREAD = "cbcac3"
JOINT = "a3a39d"
BLACK = "34373a"

FLOOR = .36      # two granite risers
SPRING = 3.62    # top of the columns
EAVE = 4.22      # foot of the dome
TOP = 5.36       # highest lidar return above the plaza
UPPER, LOWER = 2.06, 2.46
END = 6.2        # foot of the sloped path
PAVED = .14      # brick surface, clear of the lawn drawn over the pack grade


def ring(r, n):
    return circle(0, 0, r, n, pi/n)


def soffit(m, inner, outer, z, n, tint):
    """A horizontal surface seen from below."""
    a, b = ring(inner, n), ring(outer, n)
    for i in range(n):
        j = (i+1) % n
        m.quad((*a[i], z), (*a[j], z), (*b[j], z), (*b[i], z), tint)


def annulus(m, inner, outer, z, n, tint):
    a, b = ring(inner, n), ring(outer, n)
    for i in range(n):
        j = (i+1) % n
        m.quad((*b[i], z), (*b[j], z), (*a[j], z), (*a[i], z), tint)


def shaft(m, x, y, z, top, r):
    if not m.detail:
        m.column(x, y, z, r, top-z, WHITE, 8, r*.86, cap=False)
        return
    flutes = 16
    def section(k):
        return [(x+r*k*(1 if i % 2 else .885)*cos(tau*i/(2*flutes)),
                 y+r*k*(1 if i % 2 else .885)*sin(tau*i/(2*flutes)))
                for i in range(2*flutes)]
    middle = z+(top-z)*.38
    m.sides(section(1), z, section(.98), middle, WHITE)
    m.sides(section(.98), middle, section(.85), top, WHITE)


def columns(m):
    for i in range(8):
        a = tau*(i+.5)/8
        x, y = 1.62*cos(a), 1.62*sin(a)
        m.box(x, y, FLOOR, .45, .45, .09, TRIM, a, bottom=False)
        if m.detail:
            m.lathe(x, y, [(.205, .45), (.222, .49), (.205, .54), (.178, .555),
                           (.195, .585), (.17, .62)], TRIM, 16)
            m.lathe(x, y, [(.142, 3.40), (.16, 3.42), (.142, 3.44), (.145, 3.50),
                           (.2, 3.55)], TRIM, 16)
        shaft(m, x, y, .62 if m.detail else .45, 3.40 if m.detail else 3.55, .167)
        m.box(x, y, 3.55, .42, .42, SPRING-3.55, TRIM, a, top=False)


def entablature(m, n):
    profile = [(1.80, SPRING), (1.80, 3.76), (1.825, 3.765), (1.825, 4.0),
               (1.90, 4.03), (1.97, 4.10), (2.0, 4.13), (2.0, EAVE)]
    if not m.detail:
        profile = [(1.80, SPRING), (1.825, 4.0), (2.0, 4.12), (2.0, EAVE)]
    m_ring = [(ring(r, n), z) for r, z in profile]
    for (a, z), (b, top) in zip(m_ring, m_ring[1:]):
        m.sides(a, z, b, top, WHITE)
    soffit(m, 1.42, 1.80, SPRING, n, GLOW)
    # A shallow painted ceiling behind the inside face of the ring.
    inside = ring(1.42, n)
    for i in range(n):
        j = (i+1) % n
        m.quad((*inside[j], SPRING), (*inside[i], SPRING),
               (*inside[i], 3.80), (*inside[j], 3.80), GLOW)
        m.tri((0, 0, 3.86), (*inside[j], 3.80), (*inside[i], 3.80), CEILING)
    if m.detail:
        # Triple brackets sit over every column and midway between them.
        for i in range(16):
            for k in (-1, 0, 1):
                a = tau*i/16+k*.052
                for r, z, d, h in ((1.862, 3.89, .10, .13), (1.845, 3.80, .06, .09)):
                    m.box(r*cos(a), r*sin(a), z, d, .055, h, TRIM, a, top=False)


def dome(m, n):
    rows = 8 if m.detail else 5
    rise = TOP-EAVE
    def at(t, a, out=0):
        r = (1.95+out)*cos(t)
        return r*cos(a), r*sin(a), EAVE+(rise+out)*sin(t)
    annulus(m, 1.95, 2.0, EAVE, n, TRIM)
    for j in range(rows):
        s, t = pi*j/(2*rows), pi*(j+1)/(2*rows)
        for i in range(n):
            a, b = tau*(i+.5)/n, tau*(i+1.5)/n
            if j == rows-1:
                m.tri(at(s, a), at(s, b), (0, 0, TOP), COPPER)
            else:
                m.quad(at(s, a), at(s, b), at(t, b), at(t, a), COPPER)
    if m.detail:
        # Staggered sheet copper. Course joints follow alternate dome rings.
        for j in (2, 4, 6):
            t = pi*j/(2*rows)
            for i in range(n):
                m.wire(at(t, tau*(i+.5)/n, .006), at(t, tau*(i+1.5)/n, .006), .009, SEAM)
        for course, count in enumerate((24, 24, 12, 12)):
            for i in range(count):
                a = tau*(i+.5*(course % 2))/count
                # Meet the facets so that the seams stay on the surface.
                for j in (2*course, 2*course+1):
                    if j < rows-1:
                        m.wire(at(pi*j/(2*rows), a, .006),
                               at(pi*(j+1)/(2*rows), a, .006), .009, SEAM)


def fountain(m):
    n = 8
    if not m.detail:
        m.column(0, 0, FLOOR, .25, .92, BLACK, n, .23, phase=pi/8)
        return
    for (r, z), (s, t) in zip([(.31, FLOOR), (.31, .46), (.26, .51), (.225, 1.10),
                               (.25, 1.13), (.33, 1.20)],
                              [(.31, .46), (.26, .51), (.225, 1.10), (.25, 1.13),
                               (.33, 1.20), (.33, 1.28)]):
        m.column(0, 0, z, r, t-z, BLACK, n, s, cap=False, phase=pi/8)
    rim, bowl, drain = (circle(0, 0, r, n, pi/8) for r in (.33, .27, .07))
    for i in range(n):
        j = (i+1) % n
        m.quad((*rim[i], 1.28), (*rim[j], 1.28), (*bowl[j], 1.28), (*bowl[i], 1.28), "4a4e51")
        m.quad((*bowl[i], 1.28), (*bowl[j], 1.28), (*drain[j], 1.21), (*drain[i], 1.21), "565b5e")
    m.cap(drain, 1.21, metal("9a9d9e"))
    m.beam((0, .16, 1.24), (0, .14, 1.34), .018, metal("d2d6d8"), 6)
    m.beam((0, .14, 1.34), (0, .07, 1.37), .018, metal("d2d6d8"), 6)


def path(m):
    """Granite slope from the brick to the platform, with low flush curbs."""
    foot = 0
    def edge(u, v):
        """u crosses the path and v runs from the platform to the brick."""
        x = u*.86
        y = sqrt(UPPER*UPPER-x*x)
        return (x+(u*1.42-x)*v, y+(END-y)*v, FLOOR+(foot-FLOOR)*v)
    parts = 6 if m.detail else 2
    for i in range(parts):
        a, b = 2*i/parts-1, 2*(i+1)/parts-1
        m.quad(edge(b, 0), edge(a, 0), edge(a, 1), edge(b, 1), TREAD)
    x, y, z = edge(1, 1)
    m.quad((x, y, -.4), (-x, y, -.4), (-x, y, z), (x, y, z), GRANITE)
    for side in (-1, 1):
        inner = [edge(side, 0), edge(side, 1)]
        outer = [(px+side*.17, py, pz) for px, py, pz in inner]
        # Tuck the upper end into the platform and lift the curb above the path.
        (a, b), (d, c) = inner, outer
        up = [(p[0], p[1], p[2]+h) for p, h in ((a, .035), (b, .13), (c, .13), (d, .035))]
        low = [(p[0], p[1], -.4) for p in (a, b, c, d)]
        if side > 0:
            up, low = up[::-1], low[::-1]
        m.quad(*up, GRANITE)
        for i in range(4):
            j = (i+1) % 4
            m.quad(low[i], low[j], up[j], up[i], GRANITE)
    if m.detail:
        def lift(p): return p[0], p[1], p[2]+.006
        for v in (.2, .4, .6, .8):
            m.wire(lift(edge(-1, v)), lift(edge(1, v)), .008, JOINT)
        for i in range(5):
            u = (-.33, .33)[i % 2]
            m.wire(lift(edge(u, .2*i)), lift(edge(u, .2*i+.2)), .008, JOINT)


def build(m):
    n = 48 if m.detail else 24
    m.sides(ring(LOWER, n), -.4, ring(LOWER, n), .18, GRANITE)
    annulus(m, UPPER, LOWER, .18, n, TREAD)
    m.column(0, 0, .18, UPPER, .18, GRANITE, n, cap=TREAD, phase=pi/n)
    if m.detail:
        for i in range(8):
            a = tau*i/8
            m.wire((.5*cos(a), .5*sin(a), FLOOR+.006),
                   (2.04*cos(a), 2.04*sin(a), FLOOR+.006), .007, JOINT)
        m.edge(circle(0, 0, .5, 24), FLOOR+.002, .006, JOINT, 3)
    path(m)
    fountain(m)
    columns(m)
    entablature(m, n)
    dome(m, n)
    # One soft pool under the dome. The source is not drawn as a fitting.
    m.light(0, 0, 2.4+PAVED, 5.2, "ffdcae")
    # Heights above are measured from the brick. Stand everything on it.
    def up(p): return p[0], p[1], p[2]+PAVED
    m.faces = [(up(a), up(b), up(c), tint) for a, b, c, tint in m.faces]
    m.wires = [(up(a), up(b), radius, tint) for a, b, radius, tint in m.wires]
    with m.drape():
        annulus(m, 2.3, 7.3, PAVED-.005, n, pavers("a4685a"))
        annulus(m, 7.3, 7.6, PAVED-.005, n, "b98672")
