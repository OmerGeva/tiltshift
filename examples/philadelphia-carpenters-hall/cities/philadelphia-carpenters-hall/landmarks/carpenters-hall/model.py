"""Carpenters' Hall, 1770-74, Philadelphia.

A two-storey brick Greek cross with four pediments and an octagonal cupola.
The origin is under the cupola. The entrance court is on the negative Y side,
which faces Chestnut Street, so positive X points roughly west. The roof, the
stages of the cupola, the chimneys and the fence follow the federal lidar.
"""
from math import cos, hypot, pi, sin, tau

from art import (ashlar, brass, brick, circle, glass, leaf, lit, metal,
                 pavers, rectangle, shingle, standing_seam, warm, washed)

L, A = 7.65, 4.65                 # half length and half width of each arm


def cross(o=0.):
    e, w = L + o, A + o
    return [(-w, -e), (w, -e), (w, -w), (e, -w), (e, w), (w, w),
            (w, e), (-w, e), (-w, w), (-e, w), (-e, -w), (-w, -w)]


PLACE = dict(
    name="Carpenters' Hall",
    at=[-75.14721766, 39.94813719],
    angle=170,
    group="attraction",
    view=[0, 0, 9.5, 20, 62, 204],
    detail=60,
    replace=[[list(p) for p in cross()]],
    lot=dict(ground=[-10.7, -15, 11.05, 14.4], surface="plaza"),
)

BRICK = brick("8a5243")
BASE = brick("76463a")
STACK = brick("7f4a3d")
TRIM = "ebe3cf"
SHADE = "b5ab95"
LINE = "cfc6b0"
LEDGE = "a79d8b"
STONE = ashlar("c9c3b4")
ROOF = shingle("66605a")
LEAD = standing_seam("8c989d")
CUPOLA = washed("ebe3cf")
LOUVER = "7d8078"
PANE = glass("34424c")
ROOM = warm("34424c")             # the same glass by day, lit at night
GOLD = brass("dcae48")
IRON = metal("2a2c2e")
WALK = pavers("a06f5f")
FLAG = pavers("8e9693")
FENCE = "e9e6dc"
HEDGE = leaf("55713f")

RIDGE, SLOPE = 12.64, .514        # fitted to 1,257 roof returns
OVER = .77
END, SIDE = L + OVER, A + OVER    # eaves
EAVE = RIDGE - SLOPE * SIDE
CORNICE = 9.12


def roof_z(t):
    return RIDGE - SLOPE * abs(t)


def turn(k, x, y, z):
    """Turn a point on the front arm by k quarter turns, counterclockwise."""
    for _ in range(k % 4):
        x, y = -y, x
    return x, y, z


def roof(m):
    for k in range(4):
        def q(tint, *pts):
            m.quad(*[turn(k, *p) for p in pts], tint)
        # Two slopes of the arm. The valleys meet under the cupola.
        q(ROOF, (0, 0, RIDGE), (-SIDE, -SIDE, EAVE), (-SIDE, -END, EAVE), (0, -END, RIDGE))
        q(ROOF, (0, 0, RIDGE), (0, -END, RIDGE), (SIDE, -END, EAVE), (SIDE, -SIDE, EAVE))
        # The brick gable, behind a raking cornice in two steps.
        m.tri(turn(k, -A, -L, 9.7), turn(k, A, -L, 9.7), turn(k, 0, -L, 9.7 + SLOPE * A + .02), BRICK)
        for y, back, top, low, x in ((END, L + .34, 0, .3, SIDE), (L + .34, L, .3, .62, A + .15)):
            for s in (-1, 1):
                a, b = (s * x, roof_z(x)), (0, RIDGE)
                pts = [(a[0], -y, a[1] - low), (0, -y, b[1] - low), (0, -y, b[1] - top), (a[0], -y, a[1] - top)]
                q(TRIM, *(pts if s < 0 else pts[::-1]))
                pts = [(a[0], -y, a[1] - low), (a[0], -back, a[1] - low), (0, -back, b[1] - low), (0, -y, b[1] - low)]
                q(LINE, *(pts if s < 0 else pts[::-1]))
        # Weathered ledge on top of the level cornice.
        q(LEDGE, (-SIDE, -END, 9.6), (SIDE, -END, 9.6), (A, -L, 9.74), (-A, -L, 9.74))
        if m.detail:
            # Fret blocks climb both sides of each pediment.
            for i in range(26):
                x = .16 + .176 * i
                for s in (-1, 1):
                    z = roof_z(x) - .58
                    pts = [(s * x - .05, -L - .36, z - .03), (s * x + .05, -L - .36, z - .03),
                           (s * x + .05, -L - .36, z + .11), (s * x - .05, -L - .36, z + .11)]
                    q(SHADE, *pts)


def cornice(m):
    """Frieze, fret and overhanging crown around the whole cross."""
    m.prism(cross(.06), CORNICE - .12, CORNICE + .2, TRIM, cap=False)
    m.sides(cross(.2), CORNICE + .2, cross(.2), CORNICE + .32, TRIM)
    m.sides(cross(.06), CORNICE + .2, cross(.2), CORNICE + .2, LINE)
    m.sides(cross(.2), CORNICE + .32, cross(.62), CORNICE + .36, LINE)
    m.sides(cross(.62), CORNICE + .36, cross(OVER), 9.6, TRIM)
    # Gutter boards on the long eaves only. The gables carry raking cornices.
    for k in range(4):
        for s in (-1, 1):
            pts = [turn(k, s * SIDE, -END, 9.6), turn(k, s * SIDE, -SIDE, 9.6),
                   turn(k, s * SIDE, -SIDE, EAVE), turn(k, s * SIDE, -END, EAVE)]
            m.quad(*(pts if s > 0 else pts[::-1]), TRIM)
    if m.detail:
        for w in m.walls(cross(.06)):
            n = round(w.length / .3)
            for i in range(n):
                s = w.length * (i + .5) / n
                w.panel(s, CORNICE + .03, .12, .13, SHADE, .02)


def bars(w, s, z, width, h, across, up, out=.125):
    for i in range(1, across):
        w.panel(s - width / 2 + width * i / across, z, .035, h, TRIM, out)
    for i in range(1, up):
        w.panel(s, z + h * i / up - .0175, width, .05 if 2 * i == up else .035, TRIM, out + .004)


def sash(m, w, s, z, shutters=False, on=False, width=1.02, h=2.0):
    """A twelve-over-twelve sash with a keystone, and panelled shutters below."""
    w.panel(s, z - .08, width + .34, h + .28, TRIM, .06)
    w.panel(s, z, width, h, ROOM if on else PANE, .1)
    if shutters:
        for side in (-1, 1):
            c = s + side * (width / 2 + .4)
            if m.detail:
                w.box(c, z - .04, .56, .09, h + .08, TRIM, .11)
                for y, t in ((.1, .85), (1.08, .82)):
                    w.panel(c, z + y, .38, t, LINE, .162)
            else:
                w.panel(c, z - .04, .56, h + .08, TRIM, .1)
    if m.detail:
        bars(w, s, z, width, h, 4, 6)
        w.box(s, z - .2, width + .5, .22, .13, STONE, .06)
        w.box(s, z + h + .1, .24, .16, .34, TRIM, .06)


def arched(m, w, s, z, on):
    """The tall upper windows of the front, each over a blind balustrade."""
    n = 12 if m.detail else 6
    w.arch(s, z - .02, 1.42, 2.52, TRIM, .06, n)
    w.arch(s, z, 1.0, 2.3, ROOM if on else PANE, .1, n)
    if m.detail:
        bars(w, s, z, 1.0, 1.8, 4, 5)
        # Interlaced glazing bars in the head.
        for c, r, a0, a1 in ((-.5, .5, 0, .5), (.5, .5, .5, 1), (-.5, .75, 0, .29), (.5, .75, .71, 1)):
            p = [(s + c + r * cos(pi * (a0 + (a1 - a0) * i / 4)), z + 1.8 + r * sin(pi * (a0 + (a1 - a0) * i / 4)))
                 for i in range(5)]
            for a, b in zip(p, p[1:]):
                dx, dy = b[0] - a[0], b[1] - a[1]
                q = hypot(dx, dy)
                u, v = -dy / q * .016, dx / q * .016
                m.quad(*[w.pt(x, y, .13) for x, y in ((a[0] - u, a[1] - v), (b[0] - u, b[1] - v),
                                                      (b[0] + u, b[1] + v), (a[0] + u, a[1] + v))][::-1], TRIM)
        w.box(s, z + 2.36, .26, .2, .36, TRIM, .06)
        for side in (-1, 1):
            w.box(s + side * .66, z + 1.7, .3, .18, .11, TRIM, .06)
    for side in (-1, 1):
        w.box(s + side * .66, 5.72, .3, .24, .86, TRIM, .06)
    w.box(s, 6.46, 1.06, .2, .12, TRIM, .06)
    w.panel(s, 5.72, 1.04, .76, SHADE, .02)
    for i in range(5):
        x = s - .4 + .2 * i
        if m.detail:
            c = w.xy(x, .09)
            m.lathe(*c, [(.05, 5.72), (.075, 5.95), (.035, 6.2), (.06, 6.46)], TRIM, 6)
        else:
            w.panel(x, 5.72, .1, .74, TRIM, .07)


def front_door(m, w, s):
    f = .95
    n = 14 if m.detail else 7
    w.box(s, f, 2.5, .16, 3.62, TRIM, .08)
    w.arch(s, f, 1.86, 3.14, LINE, .175, n)
    w.arch(s, f, 1.4, 2.88, ROOM, .19, n)
    w.panel(s, f, 1.4, 2.14, TRIM, .2)
    w.box(s, f + 2.12, 1.86, .1, .12, TRIM, .2)
    for side in (-1, 1):
        x = s + side * 1.36
        m.column(*w.xy(x, .3), f, .17, 3.3, TRIM, 12 if m.detail else 5, .145)
        w.box(x, f, .46, .46, .16, TRIM, .26)
        w.box(x, f + 3.3, .46, .46, .34, TRIM, .26)
    # An open pediment on the two columns.
    lo, hi, out = f + 3.64, f + 4.42, .72
    w.box(s, lo - .02, 3.3, .72, .13, TRIM, .36)
    a, b, c = (s - 1.72, lo + .1), (s + 1.72, lo + .1), (s, hi)
    m.tri(w.pt(a[0] + .2, a[1], .5), w.pt(b[0] - .2, b[1], .5), w.pt(c[0], c[1] - .1, .5), LINE)
    for p, q in ((a, c), (c, b)):
        for z0, z1, o in ((-.02, .13, out),):
            m.quad(w.pt(p[0], p[1] + z0, o), w.pt(q[0], q[1] + z0, o), w.pt(q[0], q[1] + z1, o), w.pt(p[0], p[1] + z1, o), TRIM)
            m.quad(w.pt(p[0], p[1] + z1, o), w.pt(q[0], q[1] + z1, o), w.pt(q[0], q[1] + z1, 0), w.pt(p[0], p[1] + z1, 0), LEDGE)
            m.quad(w.pt(p[0], p[1] + z0, 0), w.pt(q[0], q[1] + z0, 0), w.pt(q[0], q[1] + z0, o), w.pt(p[0], p[1] + z0, o), LINE)
    if m.detail:
        w.panel(s, f, .035, 2.12, SHADE, .21)
        for x in (-.35, .35):
            for y, h in ((.15, .62), (.95, .62), (1.7, .3)):
                w.panel(s + x, f + y, .46, h, LINE, .21)
        for i in range(1, 6):
            t = pi * i / 6
            u, v = -sin(t) * .016, cos(t) * .016
            x, y = .68 * cos(t), .64 * sin(t)
            m.quad(*[w.pt(s + p, f + 2.2 + q, .215) for p, q in
                     ((u, v), (-u, -v), (x - u, y - v), (x + u, y + v))], TRIM)
        w.box(s, f + 3.06, .3, .24, .5, TRIM, .14)


def garden_door(m, w, s):
    """The south door, under a fanlight that spans its whole surround."""
    f = 1.02
    n = 16 if m.detail else 8
    w.arch(s, f, 2.9, 3.85, TRIM, .06, n)
    w.arch(s, f, 2.5, 3.6, ROOM, .1, n)
    w.panel(s, f, 2.5, 2.3, TRIM, .12)
    w.box(s, f + 2.26, 2.95, .26, .16, TRIM, .1)
    if m.detail:
        w.panel(s, f, .035, 2.2, SHADE, .13)
        for x in (-.36, .36):
            for y, h in ((.15, .65), (1.0, .65), (1.8, .3)):
                w.panel(s + x, f + y, .48, h, LINE, .13)
        for side in (-1, 1):
            w.box(s + side * 1.02, f, .26, .2, 2.26, TRIM, .12)
        z = f + 2.35
        for i in range(1, 8):
            t = pi * i / 8
            u, v = -sin(t) * .018, cos(t) * .018
            x, y = 1.24 * cos(t), 1.24 * sin(t)
            m.quad(*[w.pt(s + p, z + q, .13) for p, q in
                     ((u, v), (-u, -v), (x - u, y - v), (x + u, y + v))], TRIM)
        w.box(s, f + 3.55, .3, .22, .4, TRIM, .06)


def walls(m):
    m.sides(cross(), 0, cross(), CORNICE, BRICK)
    m.sides(cross(.08), 0, cross(.08), 1.3, BASE)
    m.sides(cross(.08), 1.3, cross(), 1.36, BASE)
    faces = m.walls(cross())
    front, back = faces[0], faces[6]
    for i, w in enumerate(faces):
        if i:
            w.box(w.length / 2, 5.42, w.length + .1, .1, .3, BASE)
    # Front: an ivory shelf runs below three arched windows.
    w = front
    w.box(A, 5.44, 2 * A + .3, .44, .12, LINE, .1)
    w.box(A, 5.56, 2 * A + .5, .6, .15, TRIM, .12)
    w.box(A, 6.46, 2 * A, .07, .11, TRIM, .02)
    for x in (-2.72, 0, 2.72):
        arched(m, w, A + x, 6.6, True)
    for x, on in ((-2.85, False), (2.85, True)):
        sash(m, w, A + x, 2.0, True, on)
    front_door(m, w, A)
    # The eight walls in the angles of the cross have one window per floor.
    for i, up, down in ((1, 0, 0), (2, 1, 0), (4, 0, 1), (5, 0, 0), (7, 1, 0), (8, 0, 0), (10, 0, 0), (11, 0, 1)):
        w = faces[i]
        sash(m, w, w.length / 2, 6.55, on=bool(up))
        sash(m, w, w.length / 2, 2.0, True, bool(down))
        w.panel(w.length / 2, .3, 1.05, .62, TRIM, .1)
        w.panel(w.length / 2, .36, .9, .5, PANE, .12)
    # Chimney ends, with blank brick between the pairs of windows.
    for i, lights in ((3, ((1, 0), (0, 0))), (9, ((0, 1), (0, 0)))):
        for x, (up, down) in zip((-2.75, 2.75), lights):
            sash(m, faces[i], A + x, 6.55, on=bool(up))
            sash(m, faces[i], A + x, 2.0, True, bool(down))
    for x, on in ((-2.95, True), (0, False), (2.95, False)):
        sash(m, back, A + x, 6.55, on=on)
        if m.detail:
            back.box(A + x, 8.68, 1.6, .3, .13, TRIM, .1)
    for x in (-3.05, 3.05):
        sash(m, back, A + x, 2.0, True)
    garden_door(m, back, A)
    # The round window in the south pediment.
    n = 20 if m.detail else 10
    for r, tint, out in ((.62, TRIM, .05), (.42, PANE, .08)):
        ring = [back.pt(A + r * cos(tau * i / n), 10.95 + r * sin(tau * i / n), out) for i in range(n)]
        for a, b in zip(ring, ring[1:] + ring[:1]):
            m.tri(back.pt(A, 10.95, out), a, b, tint)
    for dx, dz in ((.66, 0), (-.66, 0), (0, .66), (0, -.66)):
        back.box(A + dx, 10.95 + dz - .13, .26, .14, .26, TRIM, .05)
    if m.detail:
        for i in range(4):
            t = pi * i / 4
            u, v = -sin(t) * .02, cos(t) * .02
            x, y = .42 * cos(t), .42 * sin(t)
            m.quad(*[back.pt(A + p, 10.95 + q, .1) for p, q in
                     ((-x + u, -y + v), (-x - u, -y - v), (x - u, y - v), (x + u, y + v))], TRIM)


def flagstaffs(m):
    for x, z in ((-1.75, 8.55), (0, 9.05), (1.75, 8.55)):
        tip = (x, -L - (1.5 if x else 1.9), z)
        m.beam((x * .08, -L - .15, 6.75), tip, .035, TRIM, 4 if m.detail else 3)
        if m.detail:
            m.ellipsoid(*tip, .08, .08, .08, GOLD, 6, 4)


def chimneys(m):
    for s in (-1, 1):
        x = s * 7.1
        m.box(x, 0, 11.6, 1.08, 2.3, 2.45, STACK, top=False, bottom=False)
        m.box(x, 0, 14.05, 1.22, 2.44, .22, STACK)
        m.box(x, 0, 14.27, 1.1, 2.32, .13, BASE, bottom=False)
        if m.detail:
            m.box(x, 0, 14.4, .5, 1.5, .02, "3a3431", bottom=False)
            m.box(x, 0, 11.9, 1.16, 2.38, .3, LEAD, top=False, bottom=False)


def octagon(r):
    """Radius is measured to the flats."""
    return circle(0, 0, r / cos(pi / 8), 8, pi / 8)


def cupola(m):
    m.prism(rectangle(0, 0, 3.24, 3.24), 11.4, 13.32, TRIM, cap=False)
    m.prism(rectangle(0, 0, 3.46, 3.46), 13.32, 13.5, TRIM)
    m.prism(octagon(1.5), 13.5, 13.86, CUPOLA)
    m.prism(octagon(1.38), 13.86, 15.86, CUPOLA, cap=False)
    n = 8 if m.detail else 5
    for w in m.walls(octagon(1.38)):
        s = w.length / 2
        w.arch(s, 14.0, .7, 1.6, LOUVER, .03, n)
        if m.detail:
            for i in range(8):
                w.panel(s, 14.08 + .15 * i, .7, .045, "50544f", .05)
            for side in (-1, 1):
                w.box(s + side * .46, 13.9, .15, .1, 1.35, CUPOLA, .03)
                w.box(s + side * .46, 15.25, .2, .14, .08, CUPOLA, .03)
            w.box(s, 15.56, .16, .14, .26, CUPOLA, .03)
    # The crown spreads to the outer ring of returns at 16.55 m.
    for lo, hi, a, b, tint in ((15.86, 16.0, 1.5, 1.5, CUPOLA), (16.0, 16.3, 1.5, 1.62, CUPOLA),
                               (16.3, 16.38, 1.62, 1.84, CUPOLA), (16.38, 16.55, 1.84, 1.9, CUPOLA),
                               (16.55, 16.72, 1.9, 1.48, LEAD), (16.72, 16.84, 1.48, 1.48, CUPOLA)):
        m.sides(octagon(a), lo, octagon(b), hi, tint)
    m.cap(octagon(1.38), 15.86, LINE)
    m.cap(octagon(1.48), 16.84, LEAD)
    steps = 7 if m.detail else 4
    for i in range(steps):
        t, u = pi / 2 * i / steps, pi / 2 * (i + 1) / steps
        if i == steps - 1:
            m.prism(octagon(1.38 * cos(t)), 16.8 + 1.35 * sin(t), 18.15, LEAD, roof=octagon(.05))
        else:
            m.sides(octagon(1.38 * cos(t)), 16.8 + 1.35 * sin(t), octagon(1.38 * cos(u)), 16.8 + 1.35 * sin(u), LEAD)
    m.prism(octagon(.54), 17.95, 18.86, CUPOLA, cap=False)
    m.prism(octagon(.54), 18.86, 18.98, CUPOLA, roof=octagon(.72), cap=False)
    m.prism(octagon(.72), 18.98, 19.1, CUPOLA)
    curve = [(.46, 19.1), (.3, 19.4), (.2, 19.8), (.15, 20.2), (.2, 20.26), (.2, 20.36), (.06, 20.45), (.05, 20.7)]
    m.lathe(0, 0, curve if m.detail else [curve[0], curve[2], curve[-1]], CUPOLA, 8)
    m.ellipsoid(0, 0, 20.9, .26, .26, .26, GOLD, 12 if m.detail else 7, 7 if m.detail else 4)
    # The vane is thinner than the survey spacing. Its height is judged by eye.
    m.beam((0, 0, 21.1), (0, 0, 23.6), .035, IRON, 5, .02)
    for y in (-.012, .012):
        vane = [(-.62, 22.3), (.3, 22.2), (.95, 22.12), (.74, 22.34), (.95, 22.56), (.3, 22.5), (-.2, 22.42)]
        pts = [(x, y, z) for x, z in vane]
        for i, j, k in ((0, 1, 6), (1, 5, 6), (1, 3, 5), (1, 2, 3), (3, 4, 5)):
            t = (pts[i], pts[j], pts[k])
            m.tri(*(t if y < 0 else t[::-1]), GOLD)
    if m.detail:
        m.ellipsoid(0, 0, 21.7, .09, .09, .09, GOLD, 6, 4)
        m.ellipsoid(0, 0, 23.0, .07, .07, .07, GOLD, 6, 4)


def yard(m):
    def flat(x0, y0, x1, y1, tint, z=.1):
        m.quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), tint)
    w, e, s, n = -10.2, 10.55, 13.9, -14.9
    flat(w, n, -4.4, s, WALK)
    flat(4.4, n, e, s, WALK)
    flat(-4.4, n, 4.4, -10.3, FLAG)
    flat(-4.4, -10.3, 4.4, -L, WALK)
    flat(-4.4, L, 4.4, s, WALK)
    # Stone steps to the front door.
    for i in range(6 if m.detail else 3):
        d = i if m.detail else 2 * i + .5
        m.box(0, -(L + 10.0 - .26 * d) / 2, 0, 3.7, 10.0 - .26 * d - L, .1583 * (d + 1), STONE, bottom=False)
    # The south landing, and its ramp down to the east.
    y, d = L + 1.35, 2.5
    m.box(-.15, y, 0, 5.7, d, 1.0, STONE, bottom=False)
    a, b = -8.6, -3.0
    for q in ((y - d / 2 + .7), (y + d / 2)):
        m.quad((a, q, 0), (b, q, 0), (b, q, 1.0), (a, q, .08), BASE)
        m.quad((b, q, 0), (a, q, 0), (a, q, .08), (b, q, 1.0), BASE)
    m.quad((a, y - d / 2 + .7, .08), (b, y - d / 2 + .7, 1.0), (b, y + d / 2, 1.0), (a, y + d / 2, .08), STONE)
    if m.detail:
        out = y + d / 2 - .06
        rail = [(a, out, .98), (b, out, 1.9), (2.6, out, 1.9)]
        m.rail(rail, .03, IRON, 4)
        for i in range(9):
            x = a + (2.6 - a) * i / 8
            z = min(1.0, .08 + (x - a) / (b - a) * .92)
            m.beam((x, out, z), (x, out, z + .9), .022, IRON, 4)
        for x in (-1.75, 1.75):
            m.rail([(x, -9.9, .16), (x, -9.9, 1.05), (x, -8.75, 1.8), (x, -8.75, .95)], .028, IRON, 5)
    for x in (-3.7, -2.65, 2.65, 3.7):
        m.ellipsoid(x, -8.55, .38, .5, .5, .42, HEDGE, 9 if m.detail else 5, 5 if m.detail else 3)
    # A white board fence follows the lot line on three sides.
    for x, y, a, b in ((w, (n + s) / 2, .07, s - n), (e, (n + s) / 2, .07, s - n), ((w + e) / 2, s, e - w, .07)):
        m.box(x, y, .05, a, b, 1.02, FENCE, bottom=False)
        m.box(x, y, 1.07, a + (.12 if a < 1 else 0), b + (.12 if b < 1 else 0), .08, FENCE, bottom=False)
        if m.detail:
            k = round(max(a, b) / 2.4)
            for i in range(k + 1):
                t = i / k - .5
                m.box(x + (t * a if a > 1 else 0), y + (t * b if b > 1 else 0), .05, .15, .15, 1.15, FENCE, bottom=False)
    for x in (-5.1, 5.1):
        c = (x, -11.6)
        m.column(*c, .05, .07, 2.75, IRON, 6, .05)
        m.column(*c, 2.8, .1, .42, lit("ffd596"), 4, .19, phase=pi / 4)
        m.column(*c, 3.22, .24, .26, IRON, 4, .05, phase=pi / 4)
        m.light(*c, 3.0, 5.5, "ffc987")


def build(m):
    walls(m)
    cornice(m)
    roof(m)
    chimneys(m)
    cupola(m)
    flagstaffs(m)
    yard(m)
