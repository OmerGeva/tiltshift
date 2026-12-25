"""St. Peter's Church, Bandra West, Mumbai. Built 1938-39, E. C. Henriques.

The frame is turned so that the entrance front is on the negative Y side. It
faces a little north of east. Plan size follows the parish's 130 by 80 feet.
Heights are proportions judged by eye.
"""
from math import cos, pi, sin, tau

from art import ashlar, circle, glass, leaf, metal, pavers, shingle, warm

PLACE = dict(
    name="St. Peter's Church",
    at=[72.8295902, 19.0547255],
    angle=95.2,
    group="attraction",
    view=[0, -7, 8, 19.4, 62, -66],
    detail=60,
    replace=[[-12.2, -19.8, 12.2, 19.8]],
    lot=dict(
        ground=[-14.6, -36, 14.6, 21.6],
    ),
)

STONE = ashlar("c6aa85")          # buff basalt of the front
DARK = ashlar("a98d6d")           # reveals and weathered returns
DRESSED = "cbab84"        # carved arch, piers and lintels
CREAM = "ecdcb0"
PALE = "f2e8cc"
LINE = "cbb98d"                   # shadow lines in the cream plaster
LACE = "a99c80"                   # pierced strip on the towers
PANE = glass("4a4e4e")
LAMP = warm("4f4f49")             # the same glass by day, lit at night
STAIN = [glass("3d5f86"), glass("8c4a3c"), glass("4c7358")]
VOID = "3a2f28"
LOUVER = "6e5138"
ROOF = shingle("8d7f70")
DECK = "aaa292"
CROSS = "b9463c"
IRON = metal("2b2d2e")
PATH = "b5907a"

FRONT = -19.0                     # wall around the great arch
TOWER_Y = -17.2
BACK = 19.8
NAVE = 5.7                        # half width of the high roof
EAVE, RIDGE = 19.7, 22.2
SIDE = 11.8                       # outer face of the aisles
AISLE = 14.6
STEP = .45
RADIUS, SPRING = 4.4, 5.45        # great arch


def arch_points(x, z, r, n, a=0, b=pi):
    return [(x + r * cos(a + (b - a) * i / n), z + r * sin(a + (b - a) * i / n)) for i in range(n + 1)]


def band(m, y, x, z, r0, r1, tint, n, a=0, b=pi):
    """A flat ring facing the front."""
    inner, outer = arch_points(x, z, r0, n, a, b), arch_points(x, z, r1, n, a, b)
    for i in range(n):
        (p, q), (s, t) = (inner[i], inner[i + 1]), (outer[i], outer[i + 1])
        m.quad((q[0], y, q[1]), (p[0], y, p[1]), (s[0], y, s[1]), (t[0], y, t[1]), tint)


def fan(m, y, x, z, r, tint, n, a=0, b=pi):
    arc = arch_points(x, z, r, n, a, b)
    for p, q in zip(arc, arc[1:]):
        m.tri((x, y, z), (p[0], y, p[1]), (q[0], y, q[1]), tint)


def slab(m, y0, y1, points, tint):
    """Extrude a convex X-Z outline, counterclockwise from the front."""
    n = len(points)
    for i in range(1, n - 1):
        a, b, c = points[0], points[i], points[i + 1]
        m.tri((a[0], y0, a[1]), (b[0], y0, b[1]), (c[0], y0, c[1]), tint)
        m.tri((a[0], y1, a[1]), (c[0], y1, c[1]), (b[0], y1, b[1]), tint)
    for i in range(n):
        (ax, az), (bx, bz) = points[i], points[(i + 1) % n]
        m.quad((ax, y0, az), (ax, y1, az), (bx, y1, bz), (bx, y0, bz), tint)


def raking(m, y0, y1, half, eave, ridge, thick, tint):
    for s in (-1, 1):
        p = [(s * half, eave), (0, ridge), (0, ridge + thick), (s * half, eave + thick)]
        slab(m, y0, y1, p if s < 0 else p[::-1], tint)


def grid(w, s, z, width, h, across, up, out, tint=PALE, t=.06):
    for i in range(1, across):
        w.panel(s - width / 2 + width * i / across, z, t, h, tint, out)
    for i in range(1, up):
        w.panel(s, z + h * i / up, width, t, tint, out + .01)


def great_arch(m):
    """Stone wall with one wide arch, a recessed screen and the open porch."""
    n = 24 if m.detail else 12
    y, back, porch, top = FRONT, FRONT + 1.0, FRONT + 4.2, 11.9
    for a, b in ((-7.1, -RADIUS), (RADIUS, 7.1)):
        m.quad((a, y, 0), (b, y, 0), (b, y, top), (a, y, top), STONE)
    arc = arch_points(0, SPRING, RADIUS, n)
    for (a, za), (b, zb) in zip(arc, arc[1:]):
        m.quad((b, y, zb), (a, y, za), (a, y, top), (b, y, top), STONE)
        m.quad((a, y, za), (b, y, zb), (b, back, zb), (a, back, za), DRESSED)
    for s in (-1, 1):
        p = [(s * RADIUS, y, 0), (s * RADIUS, porch, 0), (s * RADIUS, porch, SPRING), (s * RADIUS, y, SPRING)]
        m.quad(*(p if s < 0 else p[::-1]), DARK)
    band(m, y - .14, 0, SPRING, RADIUS, 5.1, DRESSED, n)
    if m.detail:
        band(m, y - .17, 0, SPRING, 4.68, 4.84, "8f7253", n)
        outer = arch_points(0, SPRING, 5.1, n)
        for (a, za), (b, zb) in zip(outer, outer[1:]):
            m.quad((b, y - .14, zb), (a, y - .14, za), (a, y, za), (b, y, zb), DRESSED)
        for i in range(23):                      # scroll carving, simplified
            a = pi * (i + .5) / 23
            x, z = 4.76 * cos(a), SPRING + 4.76 * sin(a)
            m.box(x, y - .2, z - .1, .2, .1, .2, DRESSED)
    m.box(0, y - .22, 10.0, .68, .5, 1.75, DRESSED)          # blank keystone
    # Screen above the doors.
    m.quad((-RADIUS, back, 5.0), (RADIUS, back, 5.0), (RADIUS, back, SPRING), (-RADIUS, back, SPRING), DRESSED)
    fan(m, back, 0, SPRING, RADIUS, DRESSED, n)
    m.quad((-RADIUS, back, 5.0), (-RADIUS, porch, 5.0), (RADIUS, porch, 5.0), (RADIUS, back, 5.0), "cdbb98")
    w = m.wall((-RADIUS, back), (RADIUS, back))
    c = RADIUS
    w.box(c, 7.2, 4.9, .5, .3, DRESSED)
    w.panel(c, 5.75, 3.1, 1.15, CREAM, .05)
    k = 12 if m.detail else 6
    band(m, back - .16, 0, 7.5, 1.62, 2.1, DRESSED, k)
    fan(m, back - .08, 0, 7.5, 1.62, LAMP, k)
    for s in (-1, 1):
        fan(m, back - .06, s * 3.35, 5.75, .72, CREAM, k // 2)
        fan(m, back - .09, s * 3.35, 5.75, .6, PANE, k // 2)
        p = [(s * 2.55, 7.0), (s * 3.75, 7.0), (s * 2.55, 8.75)]
        if s < 0:
            p = [p[0], p[2], p[1]]
        m.tri(*[(x, back - .07, z) for x, z in p], PANE)
        if m.detail:
            for a, b in zip(p, p[1:] + p[:1]):
                m.beam((a[0], back - .09, a[1]), (b[0], back - .09, b[1]), .05, PALE, 4)
            m.box(s * 2.05, back - .25, 6.45, .28, .4, .8, DRESSED)
    # Porch: floor, two square piers and three dark doorways.
    m.box(0, (y + porch) / 2, 0, 2 * RADIUS, porch - y, STEP, "a58d75", bottom=False)
    m.quad((-RADIUS, porch, STEP), (RADIUS, porch, STEP), (RADIUS, porch, 5), (-RADIUS, porch, 5), "c7ae86")
    d = m.wall((-RADIUS, porch), (RADIUS, porch))
    for s, width in ((-3.4, 1.7), (0, 2.3), (3.4, 1.7)):
        d.panel(c + s, STEP, width, 3.4, VOID, .06)
    for s in (-1, 1):
        m.box(s * 2.1, back + .3, STEP, .85, .85, 4.55, DRESSED, top=False)
        if m.detail:
            m.box(s * 2.1, back + .3, STEP, 1.05, 1.05, .5, DRESSED)
            m.box(s * 2.1, back + .3, 4.55, 1.0, 1.0, .3, DRESSED)
    for i in range(3):
        m.box(0, y - .16 * (3 - i), 0, 7.4, .32 * (3 - i) + .3, .15 * (i + 1), "a58d75", bottom=False)
    m.light(0, back + 1.6, 3.6, 6, "ffc987")


def entablature(m):
    """Cream frieze with seven plain roundels, under a deep ledge."""
    y = FRONT
    m.box(0, y + .2, 11.9, 14.2, .8, 1.3, CREAM)
    m.box(0, y + .1, 13.2, 14.2, 1.3, .55, CREAM)
    if not m.detail:
        return
    w = m.wall((-7.1, y - .2), (7.1, y - .2))
    w.panel(7.1, 11.98, 14.1, .1, LINE, .02)
    for i in range(7):
        s = 7.1 + 2.0 * (i - 3)
        w.box(s, 12.05, .95, .16, .95, PALE)
        x, _ = w.xy(s)
        fan(m, y - .33, x, 12.52, .36, LINE, 10, 0, tau)
        fan(m, y - .36, x, 12.52, .27, CREAM, 10, 0, tau)
        if i < 6:
            for z in (12.3, 12.62):
                w.panel(s + 1.0, z, .85, .12, LINE, .03)


def gable(m):
    y, half, base = FRONT + .35, 5.1, 13.75
    slab(m, y, y + .8, [(-half, base), (half, base), (half, EAVE + .1), (0, RIDGE), (-half, EAVE + .1)], STONE)
    w = m.wall((-half, y), (half, y))
    w.panel(half, base, 8.5, 4.0, CREAM, .05)
    if m.detail:
        for s in (-1, 1):
            for i in range(4):                   # quoined edge of the plaster
                w.panel(half + s * 4.45, base + .3 + i, .5, .5, CREAM, .05)
    n = 24 if m.detail else 12
    z = 18.55
    fan(m, y - .09, 0, z, 2.05, CREAM, n, 0, tau)
    band(m, y - .16, 0, z, 1.06, 1.5, PALE, n, 0, tau)
    fan(m, y - .13, 0, z, 1.06, LAMP, n, 0, tau)
    fan(m, y - .2, 0, z, .3, PALE, 8, 0, tau)
    if m.detail:
        for i in range(12):
            a = tau * i / 12
            m.beam((.3 * cos(a), y - .2, z + .3 * sin(a)), (1.06 * cos(a), y - .2, z + 1.06 * sin(a)), .05, PALE, 4)
        for i in range(8):
            a = tau * (i + .5) / 8
            m.box(1.62 * cos(a), y - .12, z + 1.62 * sin(a) - .17, .34, .1, .34, PALE)
    for s in (-1, 1):
        x = half + s * 3.05
        w.panel(x, base + .15, 1.3, 3.5, PALE, .09)
        w.panel(x, base + .25, .92, 2.2, LAMP if s < 0 else PANE, .13)
        w.panel(x, base + 2.75, .92, .6, PANE, .13)
        w.box(x, base + 3.72, 2.0, .5, .24, CREAM)
        if m.detail:
            grid(w, x, base + .25, .92, 2.2, 4, 4, .15, LINE, .04)
    w.panel(half, base + .1, 2.3, 1.05, PALE, .09)
    w.panel(half, base + .2, 1.95, .8, VOID, .12)
    if m.detail:
        for i in range(7):
            w.box(half - .84 + i * .28, base + .2, .12, .14, .8, PALE, out=.14)
    raking(m, y - .55, y + .85, 5.75, EAVE - .12, RIDGE - .02, .42, CREAM)
    if m.detail:
        for s in (-1, 1):
            for i in range(9):                   # small corbels below the rake
                x = .5 + i * .55
                m.box(s * x, y - .12, RIDGE - .5 - x * (RIDGE - EAVE) / 5.75, .24, .26, .3, CREAM)
    m.box(0, y + .1, RIDGE + .25, .95, .8, .5, CREAM)
    cross(m, 0, y + .1, RIDGE + .75, 1.75)


def cross(m, x, y, z, h):
    m.box(x, y, z, .24, .24, h, CROSS)
    m.box(x, y, z + h * .56, 1.4, .22, .24, CROSS)
    if m.detail:
        for u, v in ((-.7, h * .56 + .12), (.7, h * .56 + .12), (0, h)):
            m.box(x + u, y, z + v - .19, .38, .3, .38, CROSS)


def tower(m, s):
    x, y = s * 9.05, TOWER_Y
    half = 2.6
    # The base leans in slightly on its outer face.
    low = [(x - half, y - half), (x + half, y - half), (x + half, y + half), (x - half, y + half)]
    grown = [(px + (.55 if (px - x) * s > 0 else 0) * s, py) for px, py in low]
    m.box(x + s * .27, y, 0, 5.75, 5.4, .75, DARK)
    m.prism(grown, 0, 14.2, STONE, cap=False, roof=low)
    m.prism(low, 14.2, 14.85, CREAM)
    # Cream pier with a pierced strip, running up into the octagon.
    m.box(x, y - half, .75, 1.75, .8, 17.6, CREAM)
    m.box(x, y - half - .42, 1.3, .92, .06, 16.2, LACE)
    if m.detail:
        w = m.wall((x - .46, y - half - .45), (x + .46, y - half - .45))
        for i in range(40):
            w.panel(.46, 1.4 + i * .4, .66, .2, PALE, .02)
        for u in (-1.75, 1.75):                  # raised stone rods
            m.beam((x + u, y - half - .04, 3.6), (x + u, y - half - .04, 13.0), .08, DARK, 4)
            m.box(x + u, y - half - .05, 13.0, .42, .2, .42, DARK)
        for v in (-1.75, 1.75):                  # and on the sloping outer face
            m.beam((x + s * 3.05, y + v, 3.6), (x + s * 2.68, y + v, 13.0), .08, DARK, 4)
    r = 2.12 / cos(pi / 8)
    phase = pi / 8
    ring = circle(x, y, r, 8, phase)
    m.prism(ring, 14.85, 18.5, CREAM, cap=False)
    for w in m.walls(ring):
        mx, my = w.xy(w.length / 2, 1)
        nx, ny = mx - x, my - y
        if abs(abs(nx) - abs(ny)) < .5 and (m.detail or ny < 0):
            w.arch(w.length / 2, 15.3, .8, 2.3, LINE, .03, 6 if m.detail else 3)
            w.arch(w.length / 2, 15.4, .62, 2.05, LOUVER, .06, 6 if m.detail else 3)
    m.prism(circle(x, y, r, 8, phase), 18.3, 18.85, CREAM, cap=False, roof=circle(x, y, r + .62, 8, phase))
    m.prism(circle(x, y, r + .62, 8, phase), 18.85, 19.2, PALE)
    m.column(x, y, 19.2, 1.95, .4, CREAM, 16 if m.detail else 8)
    m.dome(x, y, 19.6, 1.8, 1.65, CREAM, 20 if m.detail else 8, 6 if m.detail else 3)
    m.beam((x, y, 21.2), (x, y, 22.6), .04, IRON, 4)


def sides(m):
    """Six gallery bays. The parish lists ten windows of mysteries and two more."""
    a, b = TOWER_Y + 2.6, BACK - .3
    for s in (-1, 1):
        x0, x1 = sorted((s * 5.2, s * SIDE))
        m.box((x0 + x1) / 2, (a + b) / 2, 0, x1 - x0, b - a, AISLE, STONE, top=DECK, bottom=False)
        w = m.wall((s * SIDE, a if s > 0 else b), (s * SIDE, b if s > 0 else a))
        length = w.length
        w.box(length / 2, 0, length, .3, .7, DARK)
        w.box(length / 2, 4.5, length, .36, .4, CREAM)
        w.box(length / 2, 11.35, length, .4, .35, CREAM)
        w.box(length / 2, AISLE - .5, length + .2, .7, .5, CREAM)
        w.box(length / 2, AISLE, length, .3, .6, CREAM, out=-.2)
        for i in range(6):
            t = length * (i + .5) / 6
            on = (i * 5 + (s > 0) * 2) % 6 in (0, 2)
            w.panel(t, 4.9, 3.3, 6.45, CREAM, .05)
            w.arch(t, 5.45, 2.5, 5.4, PALE, .09, 10 if m.detail else 5)
            w.arch(t, 5.6, 2.1, 5.05, LAMP if on else PANE, .13, 10 if m.detail else 5)
            w.panel(t, 1.0, 1.35, 2.7, CREAM, .06)
            w.panel(t, 1.1, 1.1, 2.45, PANE, .1)
            w.panel(t, 12.2, 2.4, 1.2, CREAM, .05)
            w.panel(t, 12.3, 1.9, .95, PANE, .09)
            if m.detail:
                if not on:
                    for j in range(4):           # muted colour, no picture
                        w.panel(t, 6.0 + j * .95, .9, .75, STAIN[(i + j) % 3], .15)
                grid(w, t, 5.6, 2.1, 4.0, 4, 5, .18)
                grid(w, t, 1.1, 1.1, 2.45, 2, 3, .13)
                grid(w, t, 12.3, 1.9, .95, 4, 2, .12)
        if m.detail:
            for i in range(7):
                t = min(max(length * i / 6, .3), length - .3)
                w.box(t, .7, .55, .3, 10.7, STONE)
        # Clerestory wall between the aisle deck and the high roof.
        n = m.wall((s * 5.3, a if s > 0 else b), (s * 5.3, b if s > 0 else a))
        m.quad(n.pt(0, AISLE), n.pt(length, AISLE), n.pt(length, EAVE), n.pt(0, EAVE), CREAM)
        for i in range(6):
            t = length * (i + .5) / 6
            n.panel(t, 16.4, 2.4, 1.7, PALE, .04)
            n.panel(t, 16.55, 2.1, 1.4, LAMP if i == (4 if s > 0 else 1) else PANE, .08)
            if m.detail:
                grid(n, t, 16.55, 2.1, 1.4, 4, 2, .11)


def roof(m):
    y0, y1 = FRONT + 1.15, BACK
    m.quad((NAVE, y0, EAVE), (NAVE, y1, EAVE), (0, y1, RIDGE), (0, y0, RIDGE), ROOF)
    m.quad((0, y0, RIDGE), (0, y1, RIDGE), (-NAVE, y1, EAVE), (-NAVE, y0, EAVE), ROOF)
    m.beam((0, y0, RIDGE), (0, y1, RIDGE), .12, DECK, 4)
    for s in (-1, 1):
        m.box(s * (NAVE - .15), (y0 + y1) / 2, EAVE - .3, .5, y1 - y0, .32, CREAM)
        # Nave wall seen between the front gable and the towers.
        p = [(s * 5.3, y0 - .4, AISLE - 1), (s * 5.3, TOWER_Y + 2.7, AISLE - 1),
             (s * 5.3, TOWER_Y + 2.7, EAVE), (s * 5.3, y0 - .4, EAVE)]
        m.quad(*(p if s > 0 else p[::-1]), CREAM)
    # Low deck behind the frieze, joining the towers to the aisles.
    m.box(0, -16.4, 13.0, 13.6, 4.2, .5, DECK)


def rear(m):
    """Altar end: five tall arches with a blank one in the middle."""
    y, half = BACK, 5.7
    slab(m, y - .6, y, [(-half, 0), (half, 0), (half, EAVE), (0, RIDGE), (-half, EAVE)], CREAM)
    w = m.wall((half, y), (-half, y))
    k = 10 if m.detail else 5
    w.panel(half, .7, 2 * half, 3.7, STONE, .04)
    w.box(half, 0, 2 * half, .3, .7, DARK)
    for z, h, d in ((4.4, .35, .4), (11.1, .3, .4), (14.6, .3, .4)):
        w.box(half, z, 2 * half, d, h, PALE)
    for i in range(5):
        t = half + 2.15 * (i - 2)
        w.arch(t, 5.4, 1.75, 5.3, PALE if i == 2 else LINE, .04, k)
        if i != 2:
            w.arch(t, 5.5, 1.5, 5.05, LAMP if i in (1, 3) else PANE, .08, k)
            if m.detail:
                grid(w, t, 5.5, 1.5, 4.2, 3, 6, .11)
        w.panel(t, 12.0, 1.7, 2.0, LINE, .04)
        w.panel(t, 12.08, 1.55, 1.8, PALE, .07)
        if i in (0, 2, 4):
            w.panel(t, 1.1, 1.2, 2.5, PANE if i != 2 else VOID, .1)
    if m.detail:
        for i in range(6):
            t = half + 2.15 * (i - 2.5)
            x, yy = w.xy(t, .08)
            m.column(x, yy, 5.1, .2, 4.4, PALE, 8, cap=False)
            m.box(x, yy, 9.5, .52, .45, .3, PALE)
        for s, z in ((-2.9, 16.0), (0, 16.0), (2.9, 16.0)):
            w.panel(half + s, z, 2.3, 2.6, LINE, .04)
            w.panel(half + s, z + .1, 2.1, 2.4, PALE, .07)
    raking(m, y - .7, y + .5, half + .45, EAVE - .15, RIDGE - .02, .42, CREAM)
    # Flanking bays at the end of each aisle.
    for s in (-1, 1):
        a, b = sorted((s * 5.7, s * SIDE))
        v = m.wall((b, BACK - .3), (a, BACK - .3))
        c = v.length / 2
        v.box(c, 0, v.length, .3, .7, DARK)
        for z, h in ((4.4, .35), (11.1, .3), (AISLE - .4, .4)):
            v.box(c, z, v.length + .1, .4, h, CREAM)
        v.box(c, AISLE, v.length, .3, .6, CREAM, out=-.2)
        v.panel(c, 4.9, 3.0, 6.2, CREAM, .05)
        v.arch(c, 5.4, 1.9, 5.3, PALE, .08, k)
        v.arch(c, 5.5, 1.65, 5.05, LAMP if s > 0 else PANE, .12, k)
        v.panel(c, 1.0, 1.6, 2.6, PANE, .06)
        v.panel(c, 11.9, 2.3, 1.8, CREAM, .05)
        v.panel(c, 12.0, 1.7, 1.45, PANE, .1)
        v.box(c, 13.5, 2.1, .9, .18, CREAM)
        if m.detail:
            grid(v, c, 5.5, 1.65, 4.2, 3, 6, .15)
            grid(v, c, 12.0, 1.7, 1.45, 4, 2, .13)


def approach(m):
    """Paved walk through the churchyard. Its statue is left out."""
    m.box(0, -28.7, 0, 3.6, 14.6, .06, pavers(PATH), bottom=False)
    for s in (-1, 1):
        m.box(s * 2.6, -28.8, 0, 1.3, 13.4, .65, leaf("5f7f3f"), bottom=False)
        for y in (-23.4, -31.4):
            x = s * 2.05
            m.column(x, y, 0, .09, 3.1, IRON, 6, .05)
            m.column(x, y, 3.1, .13, .45, warm("e8d8b0"), 6, .22)
            if m.detail:
                m.column(x, y, 3.55, .28, .22, IRON, 6, 0)
            m.light(x, y, 3.3, 3.6, "ffcb8a", True)
    for x, y, h in ((-6.7, -23.2, 15), (6.3, -23.2, 15.5), (8.4, -24.6, 11.5)):
        m.tree(x, y, 0, h, "royal palm")
    if m.detail:                                  # plain, unlettered markers
        for i in range(18):
            s = -1 if i % 2 else 1
            x, y = s * (5.2 + 2.5 * (i // 2 % 3)), -25.6 - 3.3 * (i // 6)
            m.box(x, y - .9, 0, .95, 1.9, .22, "b9b7b0", bottom=False)
            if i % 3:
                m.box(x, y + .15, 0, .7, .14, 1.0, "e9e7e0", bottom=False)
            else:
                m.box(x, y + .15, 0, .16, .14, 1.4, "e9e7e0", bottom=False)
                m.box(x, y + .15, .85, .75, .14, .16, "e9e7e0")


def build(m):
    great_arch(m)
    entablature(m)
    gable(m)
    for s in (-1, 1):
        tower(m, s)
    sides(m)
    roof(m)
    rear(m)
    approach(m)
