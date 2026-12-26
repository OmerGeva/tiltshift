"""Old City Hall, Philadelphia, 1790-91. Seat of the U.S. Supreme Court to 1800.

The origin is under the cupola. Chestnut Street and the front door are on the
negative Y side, South 5th Street is on the negative X side and the polygonal
bay faces positive Y. Plan, roof planes and heights follow 2015 federal lidar.
"""
from math import cos, hypot, pi, sin, tau

from art import (ashlar, brass, brick, glass, metal, rectangle, shingle, warm)

FOOT = [(-7.7, -10.3), (-4.1, -10.3), (-4.1, -10.55), (4.1, -10.55), (4.1, -10.3), (7.7, -10.3),
        (7.7, 10.0), (4.1, 10.0), (1.6, 12.55), (-1.6, 12.55), (-4.1, 10.0), (-7.7, 10.0)]

PLACE = dict(
    name="Old City Hall",
    at=[-75.1494084, 39.9488589],
    angle=170.65,
    group="attraction",
    view=[0, -1, 10, 19.7, 60, 152],
    detail=60,
    replace=[[list(p) for p in FOOT]],
    lot=dict(ground=[-8.5, -13.6, 9.3, 13.3], surface="plaza"),
)

BRICK = brick("b0664e")
ARCH = "8c4735"
STONE = ashlar("bcae95")
MARBLE = "e2dccd"
TRIM = "eee6d5"
WHITE = "f0e9da"
SLATE = shingle("77756e")
LEAD = "8d8d88"
COPPER = metal("7fae9c")
IRON = metal("2b2d2e")
GOLD = brass("d9ae4c")
DOOR = "c8ad68"
PANE = glass("36434c")
LAMP = warm("36434c")            # the same glass by day, lit at night

BASE = 1.24                      # top of the stone water table, HABS 0'-0"
BELT = 7.2
EAVE = 12.98                     # top of the cornice, HABS 38'-6 1/4"
SILL, HEAD = 8.95, 11.55         # upper windows, 1.5 m over the belt, keystone to the frieze
LOW, CROWN = 2.7, 5.8            # arched windows, 1.5 m over the water table
BAYS = (-5.9, -8.2 / 3, 0, 8.2 / 3, 5.9)    # thirds of the pavilion, then each side strip centered
SIDE = [3.75 * k - .15 for k in range(-2, 3)]


def offset(ring, d):
    """Move each edge of a counterclockwise ring outward by d, with mitres."""
    out = []
    for i, p in enumerate(ring):
        a, b = ring[i - 1], ring[(i + 1) % len(ring)]
        n = []
        for q, r in ((a, p), (p, b)):
            k = hypot(r[0] - q[0], r[1] - q[1])
            n.append(((r[1] - q[1]) / k, (q[0] - r[0]) / k))
        s = d / (1 + n[0][0] * n[1][0] + n[0][1] * n[1][1])
        out.append((p[0] + s * (n[0][0] + n[1][0]), p[1] + s * (n[0][1] + n[1][1])))
    return out


def sash(m, w, s, z=SILL, top=HEAD, width=1.25, lit=False):
    """A twelve-over-twelve sash under a brick flat arch and marble keystone."""
    h = top - z
    w.panel(s, z - .06, width + .22, h + .14, TRIM, .04)
    w.panel(s, z, width, h, LAMP if lit else PANE, .07)
    w.box(s, z - .2, width + .45, .26, .16, MARBLE)
    w.box(s, top + .06, .24, .16, .5, MARBLE)
    if m.detail:
        a, b = width / 2 + .1, width / 2 + .32
        m.quad(w.pt(s - a, top + .08, .015), w.pt(s + a, top + .08, .015),
               w.pt(s + b, top + .5, .015), w.pt(s - b, top + .5, .015), ARCH)
        for i in (1, 2, 3):
            w.panel(s - width / 2 + width * i / 4, z, .04, h, TRIM, .09)
        for i in range(1, 6):
            w.panel(s, z + h * i / 6 - .02, width, .08 if i == 3 else .04, TRIM, .095)


def arched(m, w, s, z=LOW, top=CROWN, width=1.25, lit=False):
    """A round-headed window with interlaced glazing, keystone and imposts."""
    n = 10 if m.detail else 5
    r, spring = width / 2, top - width / 2
    if m.detail:
        w.arch(s, spring - .1, width + .72, r + .46, ARCH, .012, n)
        w.arch(s, spring - .1, width + .2, r + .2, TRIM, .04, n)
        w.panel(s, z - .06, width + .2, spring - z, TRIM, .04)
    else:
        w.arch(s, z - .06, width + .2, top - z + .16, TRIM, .04, n)
    w.arch(s, z, width, top - z, LAMP if lit else PANE, .07, n)
    w.box(s, z - .2, width + .45, .26, .16, MARBLE)
    w.box(s, top + .05, .25, .18, .42, MARBLE)
    for d in (-1, 1):
        w.box(s + d * (r + .27), spring - .1, .34, .12, .2, MARBLE)
    if m.detail:
        for i in (1, 2, 3):
            w.panel(s - r + width * i / 4, z, .04, spring - z, TRIM, .09)
        for i in range(1, 6):
            w.panel(s, z + (spring - z) * i / 5 - .02, width, .08 if i == 3 else .04, TRIM, .095)
        # Curved bars rise from each mullion and cross in the arch.
        for i in (1, 2, 3):
            x = -r + width * i / 4
            for d in (-1, 1):
                bar(m, w, s, spring, x, d, r)


def bar(m, w, s, spring, x, d, r, steps=3):
    """One interlacing bar: an arc of the window's radius, cut at the frame."""
    path = []
    for j in range(steps * 3 + 1):
        a = pi / 2 * j / (steps * 3)
        p = (x + d * r * (1 - cos(a)), r * sin(a))
        if hypot(*p) > r * .985:
            break
        path.append(p)
    path = path[::2] if len(path) > 4 else path
    for (a, b), (c, e) in zip(path, path[1:]):
        k = hypot(c - a, e - b) or 1
        u, v = -(e - b) / k * .02, (c - a) / k * .02
        m.quad(*[w.pt(s + x0, spring + z0, .092) for x0, z0 in
                 ((a - u, b - v), (c - u, e - v), (c + u, e + v), (a + u, b + v))], TRIM)


def grate(m, w, s):
    w.panel(s, .3, 1.3, .62, "24282a", .1)
    if m.detail:
        for i in range(7):
            w.panel(s - .54 + i * .18, .3, .035, .62, "6d6c66", .12)


def doorway(m, w, s, width, top, surround):
    """Panelled double doors below a fanlight, in a marble arch."""
    n = 12 if m.detail else 6
    r, spring = width / 2, top - width / 2
    w.arch(s, BASE, width + 2 * surround, top - BASE + surround, MARBLE, .16, n)
    for d in (-1, 1):
        x = s + d * (r + surround / 2)
        w.box(x, BASE, surround, .36, .3, MARBLE)
        w.box(x, spring - .16, surround + .1, .42, .2, MARBLE)
    w.box(s, top - .02, .34, .5, surround + .16, MARBLE)
    w.arch(s, spring, width, r, LAMP, .19, n)
    w.panel(s, BASE, width, spring - BASE, DOOR, .19)
    w.panel(s, spring - .1, width, .16, TRIM, .22)
    w.panel(s, BASE, .04, spring - BASE - .1, "7a6a42", .21)
    if m.detail:
        for d in (-1, 1):
            for z, h in ((.2, .5), (.85, .75), (1.75, .55)):
                w.panel(s + d * width / 4, BASE + z, width / 2 - .24, h, "b59a58", .205)
        for i in range(1, 6):
            a = pi * i / 6
            c, e = cos(a) * r, sin(a) * r
            u, v = -sin(a) * .018, cos(a) * .018
            m.quad(*[w.pt(s + x, spring + z, .215) for x, z in
                     ((-u, -v), (c - u, e - v), (c + u, e + v), (u, v))], TRIM)


def walls(m):
    m.sides(FOOT, 0, FOOT, 12.3, BRICK)
    m.prism(offset(FOOT, .08), 0, BASE, STONE)
    m.prism(offset(FOOT, .05), BELT, BELT + .26, MARBLE, bottom=True)
    # Chestnut Street.
    for i, x in enumerate(BAYS):
        y = -10.55 if abs(x) < 4.1 else -10.3
        w = m.wall((-7.7, y), (7.7, y))
        if x:
            sash(m, w, 7.7 + x, lit=i == 1)
            arched(m, w, 7.7 + x, lit=i == 3)
            if abs(x) > 4.1:
                grate(m, w, 7.7 + x)
        else:
            sash(m, w, 7.7, 8.9, HEAD, 1.5, lit=True)
            w.box(7.7, 8.0, 1.95, .3, .16, MARBLE)
            w.panel(7.7, 8.14, 1.6, .7, TRIM, .05)
            if m.detail:
                for j in range(10):
                    w.panel(7.0 + j * .156, 8.22, .055, .54, "9a9384", .06)
            doorway(m, w, 7.7, 1.8, 5.1, .4)
    # South 5th Street: five regular bays over barred cellar windows.
    w = m.wall((-7.7, 10.0), (-7.7, -10.3))
    for i, y in enumerate(SIDE):
        sash(m, w, 10.0 - y, lit=i in (1, 4))
        arched(m, w, 10.0 - y, lit=i == 2)
        grate(m, w, 10.0 - y)
    # State House Yard: the second bay from Chestnut Street is a door.
    w = m.wall((7.7, -10.3), (7.7, 10.0))
    for i, y in enumerate(SIDE):
        sash(m, w, 10.3 + y, lit=i in (0, 3))
        if i == 1:
            doorway(m, w, 10.3 + y, 1.1, 4.7, .24)
        else:
            arched(m, w, 10.3 + y, lit=i == 3)
    # Rear wall on either side of the bay, with low service doors.
    for a, b in ((7.7, 4.1), (-4.1, -7.7)):
        w = m.wall((a, 10.0), (b, 10.0))
        sash(m, w, 1.75, width=1.15)
        arched(m, w, 1.75, z=3.9, top=6.4, width=1.15)
        w.panel(1.75, BASE, 1.15, 2.2, TRIM, .1)
        w.panel(1.75, BASE, .9, 2.05, "d6cdb8", .12)
    for i, (a, b) in enumerate(((FOOT[7], FOOT[8]), (FOOT[8], FOOT[9]), (FOOT[9], FOOT[10]))):
        w = m.wall(a, b)
        sash(m, w, w.length / 2, lit=i == 0)
        arched(m, w, w.length / 2, lit=i == 1)
    # Painted downspouts at the corners.
    for x, y in ((-7.85, -9.95), (7.85, -9.95), (-7.85, 9.65), (7.85, 9.65)):
        m.column(x, y, 0, .1, 12.3, TRIM, 6 if m.detail else 4, cap=False)
        m.box(x, y, 0, .26, .26, 2.3, TRIM)
        if m.detail:
            for z in (4.2, 6.2, 8.2, 10.2):
                m.box(x, y, z, .26, .26, .16, TRIM)
            m.box(x, y, 11.7, .36, .36, .45, TRIM)


def cornice(m):
    m.prism(offset(FOOT, .07), 12.05, 12.42, TRIM, bottom=True)
    m.prism(offset(FOOT, .2), 12.42, 12.56, TRIM, bottom=True)
    m.prism(offset(FOOT, .58), 12.72, EAVE, TRIM, cap=LEAD, bottom=True)
    m.sides(offset(FOOT, .24), 12.56, offset(FOOT, .24), 12.72, "cfc6b3")
    if m.detail:
        for w in m.walls(offset(FOOT, .2)):
            n = round(w.length / .62)
            for i in range(n if n > 1 else 0):
                w.box((i + .5) * w.length / n, 12.56, .22, .32, .16, TRIM, out=.16)


def roofs(m):
    e, n, s, z = 7.8, -10.35, 10.05, 13.0
    a, b, top = (0, -2.5, 16.95), (0, 1.9, 16.95), 16.95
    m.quad((e, n, z), (e, s, z), b, a, SLATE)
    m.quad((-e, s, z), (-e, n, z), a, b, SLATE)
    m.tri((-e, n, z), (e, n, z), a, SLATE)
    m.tri((e, s, z), (-e, s, z), b, SLATE)
    m.sides(rectangle(0, (n + s) / 2, 2 * e, s - n), EAVE, rectangle(0, (n + s) / 2, 2 * e, s - n), z, LEAD)
    # Low roof over the bay.
    ring = offset(FOOT, .5)[7:11]
    p, q, r, t = [(*c, EAVE + .02) for c in ring]
    u, v = (3.4, 9.9, 13.2), (-3.4, 9.9, 13.2)
    m.tri(p, q, u, LEAD)
    m.quad(q, r, v, u, LEAD)
    m.tri(r, t, v, LEAD)
    # Front pediment and the cross gable behind it.
    y0, y1, half, foot, ridge = -11.13, -10.55, 4.68, 12.98, 15.3
    back, end = -5.75, -10.35
    m.quad((half, y0, foot), (half, end, foot), (0, back, ridge), (0, y0, ridge), SLATE)
    m.quad((-half, end, foot), (-half, y0, foot), (0, y0, ridge), (0, back, ridge), SLATE)
    m.tri((-4.1, y1, EAVE), (4.1, y1, EAVE), (0, y1, 15.1), BRICK)
    drop = .34
    for d in (-1, 1):
        f = [(d * half, foot), (0, ridge), (0, ridge - drop), (d * (half - .7), foot)]
        f = f if d < 0 else f[::-1]
        m.quad(*[(x, y0, h) for x, h in f[::-1]], TRIM)
        g = [(d * (half - .7), y0, foot), (0, y0, ridge - drop), (0, y1, ridge - drop), (d * (half - .7), y1, foot)]
        m.quad(*(g if d < 0 else g[::-1]), TRIM)
        band = [(d * (half - .7), foot), (0, ridge - drop), (0, ridge - drop - .2), (d * (half - 1.1), foot)]
        band = band if d > 0 else band[::-1]
        m.quad(*[(x, y1 - .1, h) for x, h in band], TRIM)
        if m.detail:
            for i in range(7):
                x = .45 + i * .5
                h = ridge - drop - x * (ridge - drop - foot) / (half - .7)
                m.box(d * x, y1 - .3, h - .17, .2, .34, .17, TRIM)
    w = m.wall((-4.1, y1), (4.1, y1))
    k = 12 if m.detail else 6
    w.arch(4.1, 13.25, 1.75, .875, TRIM, .04, k)
    w.arch(4.1, 13.31, 1.45, .725, PANE, .07, k)
    w.box(4.1, 13.13, 2.05, .22, .13, MARBLE)
    w.box(4.1, 14.08, .24, .16, .36, MARBLE)
    if m.detail:
        for i in range(1, 5):
            t = pi * i / 5
            c, h, u, v = .72 * cos(t), .72 * sin(t), -.016 * sin(t), .016 * cos(t)
            m.quad(*[w.pt(4.1 + x, 13.31 + z, .09) for x, z in ((-u, -v), (c - u, h - v), (c + u, h + v), (u, v))], TRIM)
    # A clapboard roof house runs from the ridge to the rear wall.
    x, face, low, high = 1.45, 9.95, 15.55, 16.15
    m.quad((x, 4.4, 13), (x, face, 13), (x, face, low), (x, 4.4, low), "d9d1c0")
    m.quad((-x, face, 13), (-x, 4.4, 13), (-x, 4.4, low), (-x, face, low), "d9d1c0")
    m.quad((x, face, 13), (-x, face, 13), (-x, face, low), (x, face, low), "d9d1c0")
    m.tri((x, face, low), (-x, face, low), (0, face, high), "d9d1c0")
    o, f = x + .18, face + .2
    m.quad((o, 3.4, low), (o, f, low), (0, f, high + .06), (0, 3.4, high + .06), SLATE)
    m.quad((-o, f, low), (-o, 3.4, low), (0, 3.4, high + .06), (0, f, high + .06), SLATE)
    m.box(0, face + .08, low - .16, 2 * o, .24, .16, TRIM)
    for d in (-1, 1):
        m.box(d * (x + .07), 7.3, low - .16, .18, 5.3, .16, TRIM)
        g = [(0, f, high + .06), (d * o, f, low), (d * (o - .3), f, low), (0, f, high - .12)]
        m.quad(*(g[::-1] if d > 0 else g), TRIM)
    w = m.wall((x, face), (-x, face))
    w.panel(x, 13.55, 1.15, 1.6, TRIM, .04)
    w.panel(x, 13.65, .95, 1.4, PANE, .07)
    if m.detail:
        w.panel(x, 13.65, .04, 1.4, TRIM, .09)
        w.panel(x, 14.32, .95, .06, TRIM, .09)
        for d in (-1, 1):
            w = m.wall((x, 4.4), (x, face)) if d > 0 else m.wall((-x, face), (-x, 4.4))
            for i in range(8):
                w.panel(w.length / 2, 13.3 + i * .27, w.length, .025, "aaa28f", .012)


def chimneys(m):
    for x, y, d in ((-7.33, -6.4, 1.35), (-7.33, 1.55, 1.5), (-7.33, 5.9, 1.4), (7.33, 1.55, 1.35), (7.33, 5.9, 1.35)):
        m.box(x, y, 12.9, .74, d, 3.25, BRICK, top=False, bottom=False)
        m.box(x, y, 16.15, .84, d + .1, .14, BRICK)
        m.box(x, y, 16.29, .92, d + .18, .2, BRICK, top="5a4a42")
        m.box(x, y, 12.98, .8, d + .06, .22, LEAD)


def octagon(a):
    """An octagon with flat faces to the four fronts, by its apothem."""
    r = a / cos(pi / 8)
    return [(r * cos(pi / 8 + tau * i / 8), r * sin(pi / 8 + tau * i / 8)) for i in range(8)]


def arcade(m, a, z0, spring, top, half, flip):
    """One skin of the open lantern. The inner skin faces the middle."""
    n = 8 if m.detail else 4
    for w in m.walls(octagon(a)):
        c, h = w.length / 2, half

        def face(*p):
            p = [w.pt(s, z) for s, z in p]
            m.quad(*(p[::-1] if flip else p), WHITE)
        face((0, z0), (c - h, z0), (c - h, top), (0, top))
        face((c + h, z0), (w.length, z0), (w.length, top), (c + h, top))
        arc = [(c - h * cos(pi * i / n), spring + h * sin(pi * i / n)) for i in range(n + 1)]
        for (s, z), (t, y) in zip(arc, arc[1:]):
            face((s, z), (t, y), (t, top), (s, top))
            if not flip:
                m.quad(w.pt(t, y), w.pt(s, z), w.pt(s, z, -.24), w.pt(t, y, -.24), WHITE)
        if not flip:
            for s, d in ((c - h, 1), (c + h, -1)):
                p = [w.pt(s, z0), w.pt(s, z0, -.24), w.pt(s, spring, -.24), w.pt(s, spring)]
                m.quad(*(p if d > 0 else p[::-1]), WHITE)


def cupola(m):
    m.prism(octagon(1.95), 15.6, 17.0, WHITE)
    m.prism(octagon(2.06), 17.0, 17.2, WHITE, bottom=True)
    m.prism(octagon(1.62), 17.2, 18.15, WHITE, bottom=False)
    m.prism(octagon(1.74), 18.15, 18.3, WHITE, bottom=True)
    if m.detail:
        for w in m.walls(octagon(1.62)):
            w.panel(w.length / 2, 17.36, w.length - .36, .62, "d5cdbb", .015)
    arcade(m, 1.5, 18.3, 19.75, 20.55, .4, False)
    arcade(m, 1.26, 18.3, 19.75, 20.55, .4, True)
    m.cap(octagon(1.5)[::-1], 20.5, "cfc7b6")
    for w in m.walls(octagon(1.5)):
        if m.detail:
            c = w.length / 2
            w.box(c, 20.1, .14, .1, .3, WHITE, out=.02)
            for d in (-1, 1):
                w.box(c + d * .51, 19.65, .22, .12, .12, WHITE, out=.02)
        x, y = w.a
        m.column(x * 1.01, y * 1.01, 18.3, .13, 2.25, WHITE, 8 if m.detail else 4, cap=False)
    m.prism(octagon(1.6), 20.55, 20.85, WHITE, bottom=True)
    m.prism(octagon(1.72), 20.85, 21.0, WHITE, bottom=True)
    m.prism(octagon(1.93), 21.0, 21.25, WHITE, bottom=True)
    if m.detail:
        for w in m.walls(octagon(1.72)):
            for i in range(5):
                w.box((i + .5) * w.length / 5, 20.87, .1, .16, .13, WHITE, out=.06)
    # A shingled bell roof under a flared copper finial.
    rings = [(1.88, 21.25), (1.62, 21.55), (1.25, 21.88), (.74, 22.2)]
    for (a, z), (b, y) in zip(rings, rings[1:]):
        m.sides(octagon(a), z, octagon(b), y, shingle("8b8061"))
    n = 12 if m.detail else 6
    m.column(0, 0, 22.18, .82, .1, COPPER, n)
    m.lathe(0, 0, [(.7, 22.28), (.42, 22.5), (.24, 22.85), (.19, 23.2), (.3, 23.27), (.3, 23.38), (.1, 23.48)], COPPER, n)
    m.beam((0, 0, 23.4), (0, 0, 27.8), .045, IRON, 5, .025)
    m.ellipsoid(0, 0, 24.68, .27, .27, .27, GOLD, 10 if m.detail else 6, 6 if m.detail else 4)
    m.ellipsoid(0, 0, 27.8, .06, .06, .17, GOLD, 5, 4)
    vane(m, 26.35)
    m.light(0, 0, 19.2, 2.6, "ffd09a")


def vane(m, z):
    """A plain swallowtail banner with an arrow point, seen from both sides."""
    c, s = cos(.6), sin(.6)
    shape = [((-.95, -.22), (0, -.16), (0, .16), (-.7, 0)), ((-.7, 0), (0, .16), (0, .16), (-.95, .22)),
             ((0, -.13), (.55, -.13), (.55, .13), (0, .13)), ((.55, -.25), (1.05, 0), (1.05, 0), (.55, .25))]
    for q in shape:
        for d in (-1, 1):
            p = [(x * c + d * .012 * s, x * s - d * .012 * c, z + h) for x, h in q]
            m.quad(*(p if d > 0 else p[::-1]), GOLD)


def steps(m):
    # Four broad risers to the front door, one broad pair to the side door.
    for i in range(4):
        o = .37 * (3 - i)
        m.box(0, -10.55 - (1.3 + o) / 2, 0, 4.6 + 2 * o, 1.3 + o, .31 * (i + 1), MARBLE, bottom=False)
    for i in range(4):
        o = .3 * (3 - i)
        m.box(7.7 + (.55 + o) / 2, SIDE[1], 0, .55 + o, 2.0 + 1.2 * o, .31 * (i + 1), MARBLE, bottom=False)


def build(m):
    walls(m)
    cornice(m)
    roofs(m)
    chimneys(m)
    cupola(m)
    steps(m)
