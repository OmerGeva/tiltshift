"""Church of Saints Peter and Paul, 225A Queen Street, Singapore.

Queen Street is on the negative Y side, Waterloo Street behind the apse.
The plan is regularized from one machine-inferred outline. Heights are
estimates by eye against the width of the front.
"""
from math import asin, cos, pi, sin, tau

from art import circle, glass, metal, rectangle, standing_seam, warm, window

PLACE = dict(
    name="Church of Saints Peter and Paul",
    at=[103.85125, 1.29791],
    angle=47.3,
    group="attraction",
    view=[0, -6, 11, 19.65, 60, -64],
    detail=60,
    replace=[[[-6.2, -25.9], [6.2, -25.9], [6.2, 4], [11.7, 4], [11.7, 14.6], [10.6, 14.6], [10.6, 18.5],
              [4.9, 18.5], [1.9, 21.8], [-1.9, 21.8], [-4.9, 18.5], [-10.6, 18.5], [-10.6, 14.6],
              [-11.7, 14.6], [-11.7, 4], [-6.2, 4]]],
    lot=dict(ground=[[-7.8, -27.6], [7.8, -27.6], [7.8, 2.8], [13, 2.8], [13, 19.6], [6, 19.6], [3, 23],
                     [-3, 23], [-6, 19.6], [-13, 19.6], [-13, 2.8], [-7.8, 2.8]], surface="plaza"),
)

WHITE = "f1efe9"
TRIM = "faf8f3"
SHADE = "cfccc5"
GRANITE = "8d8a83"
ROOF = standing_seam("a5adb2")
SPIRE = metal("555a62")
IRON = metal("cdd1d2")
DARK = "35373a"
LOUVER = "8f8f8b"
PANE = glass("44545e")
ROSE = warm("50626c")
GLOW = window("5b5246")
TILE = "8c5a4c"

HALF = 5.95                 # nave wall
FRONT, PORCH = -22.2, -25.65
EAVE, RIDGE = 10.0, 14.0
SHELF = 13.7                # foot of the belfry
TY0, TY1, TX = 4.0, 14.6, 11.6
TOWER = -19.7               # belfry centre


def lancet(s, z, w, h, n):
    """A pointed arch, counterclockwise from the lower left."""
    spring = z + h - w * .866
    right = [(s - w / 2 + w * cos(pi / 3 * i / n), spring + w * sin(pi / 3 * i / n)) for i in range(n + 1)]
    left = [(2 * s - u, v) for u, v in right[-2::-1]]
    return [(s - w / 2, z), (s + w / 2, z)] + right + left


def sheet(m, w, ring, tint, out):
    p = [w.pt(u, v, out) for u, v in ring]
    for b, c in zip(p[1:], p[2:]):
        if b != c:
            m.tri(p[0], b, c, tint)


def pointed(m, w, s, z, width, h, tint, out=.06, trim=.16):
    n = 4 if m.detail else 1
    if trim and m.detail:
        sheet(m, w, lancet(s, z - trim, width + 2 * trim, h + 2.2 * trim, n), TRIM, out)
    sheet(m, w, lancet(s, z, width, h, n), tint, out + .05)


def disc(m, w, s, z, r, tint, out, n):
    sheet(m, w, [(s + r * cos(tau * i / n), z + r * sin(tau * i / n)) for i in range(n)], tint, out)


def strip(m, w, path, t, near, far, tint):
    """A moulding below a line of points on a wall, from depth near to far."""
    for (a, za), (b, zb) in zip(path, path[1:]):
        p = [w.pt(a, za - t, far), w.pt(b, zb - t, far), w.pt(b, zb, far), w.pt(a, za, far)]
        q = [w.pt(a, za - t, near), w.pt(b, zb - t, near), w.pt(b, zb, near), w.pt(a, za, near)]
        m.quad(*p, tint)
        m.quad(p[3], p[2], q[2], q[3], tint)
        m.quad(q[0], q[1], p[1], p[0], tint)
        m.quad(q[1], q[0], q[3], q[2], tint)
    for (a, za), end in ((path[0], 0), (path[-1], 1)):
        p = [w.pt(a, za - t, near), w.pt(a, za - t, far), w.pt(a, za, far), w.pt(a, za, near)]
        m.quad(*(p[::-1] if end else p), tint)


def rosette(m, w, s, z, r, petals):
    """Tracery wheel: pale ring, dark glass and simple spokes."""
    n = 24 if m.detail else 10
    disc(m, w, s, z, r * 1.18, TRIM, .07, n)
    disc(m, w, s, z, r, ROSE, .12, n)
    if m.detail:
        disc(m, w, s, z, r * .2, TRIM, .19, 10)
        for i in range(petals):
            a = tau * i / petals
            m.beam(w.pt(s + r * .15 * cos(a), z + r * .15 * sin(a), .16),
                   w.pt(s + r * cos(a), z + r * sin(a), .16), .035, TRIM, 4)


def pinnacle(m, x, y, z, w, body, spike, open_=False):
    """Square Gothic pinnacle, with corner shafts when open."""
    if open_ and m.detail:
        for a in (-1, 1):
            for b in (-1, 1):
                m.column(x + a * w * .36, y + b * w * .36, z, w * .13, body, TRIM, 6, cap=False)
    else:
        m.box(x, y, z, w * .84, w * .84, body, TRIM, top=False, bottom=False)
    m.box(x, y, z + body, w * 1.12, w * 1.12, .14, TRIM)
    top = z + body + .14
    m.column(x, y, top, w * .62, spike, TRIM, 4, upper=.05, phase=pi / 4)
    if m.detail:
        for i in range(4):
            a = pi / 2 * i
            m.column(x + w * .42 * cos(a), y + w * .42 * sin(a), top, w * .2, w * .7, TRIM, 4, upper=0)
        for k in (.35, .62):
            m.box(x, y, top + spike * k, w * .95 * (1 - k) + .1, w * .95 * (1 - k) + .1, .07, TRIM)
        m.dome(x, y, top + spike - .06, .13, .24, TRIM, 6, 2)


def arcade(m, w, bays):
    """Open pointed arches under steep gables, in a wall half a metre thick."""
    bay = w.length / bays
    n = 12 if m.detail else 6
    spring, valley, peak = 4.4, 5.35, 7.65
    half, rise = bay / 2 - .38, 1.95
    for k in range(bays):
        c = bay * (k + .5)

        def under(u):
            t = min(1, abs(u) / half)
            return spring + rise * (cos(asin(t)) * .45 + (1 - t) * .55)
        us = [-bay / 2] + [half * sin(pi / 2 * (2 * i / n - 1)) for i in range(n + 1)] + [bay / 2]
        for i, (a, b) in enumerate(zip(us, us[1:])):
            edge = i in (0, n + 1)
            za, zb = (spring, spring) if edge else (under(a), under(b))
            ta, tb = (peak - (peak - valley) * abs(v) / (bay / 2) for v in (a, b))
            m.quad(w.pt(c + a, za), w.pt(c + b, zb), w.pt(c + b, tb), w.pt(c + a, ta), WHITE)
            m.quad(w.pt(c + b, zb, -.5), w.pt(c + a, za, -.5), w.pt(c + a, ta, -.5), w.pt(c + b, tb, -.5), WHITE)
            m.quad(w.pt(c + a, za, -.5), w.pt(c + b, zb, -.5), w.pt(c + b, zb), w.pt(c + a, za), SHADE)
        strip(m, w, [(c - bay / 2, valley), (c, peak), (c + bay / 2, valley)], .2, -.5, .13, TRIM)
        x, y = w.xy(c, -.1)
        if bays == 3 and k == 1:
            # Stone cross over the middle arch.
            m.box(x, y, peak - .05, .3, .3, .3, TRIM, w.angle)
            m.box(x, y, peak + .2, .15, .14, 1.15, TRIM, w.angle)
            m.box(x, y, peak + .75, .85, .14, .15, TRIM, w.angle)
        else:
            m.column(x, y, peak - .05, .1, .3, TRIM, 6, upper=.2)
            m.column(x, y, peak + .25, .2, .42, TRIM, 6, upper=.02)
        if m.detail:
            arc = [half * sin(pi / 2 * (i / 5 - 1)) for i in range(11)]
            for a, b in zip(arc, arc[1:]):
                m.beam(w.pt(c + a, under(a) + .12, .03), w.pt(c + b, under(b) + .12, .03), .07, TRIM, 4)
            # Ironwork screen across the head of the arch.
            m.beam(w.pt(c - half, spring, -.25), w.pt(c + half, spring, -.25), .035, DARK, 4)
            for side in (-1, 1):
                for r, u in ((.42, .5), (.28, 1.15)):
                    if u + r < half:
                        ring = [w.pt(c + side * u + r * cos(tau * i / 8), spring + r + .02 + r * sin(tau * i / 8), -.25)
                                for i in range(8)]
                        m.rail(ring, .022, DARK, 3, True)
            m.beam(w.pt(c, spring, -.25), w.pt(c, spring + 1.8, -.25), .025, DARK, 3)


def pier(m, x, y):
    m.box(x, y, 0, 1.02, 1.02, .22, GRANITE)
    m.box(x, y, .22, .86, .86, 1.0, GRANITE)
    m.box(x, y, 1.22, .98, .98, .14, GRANITE)
    m.column(x, y, 1.36, .37, 2.54, GRANITE, 12 if m.detail else 6, upper=.33, cap=False)
    m.prism(rectangle(x, y, .62, .62), 3.86, 4.26, GRANITE, roof=rectangle(x, y, .96, .96))
    m.box(x, y, 4.26, 1.02, 1.02, .16, GRANITE)


def porch(m):
    x, y0, y1 = 6.15, PORCH, FRONT
    m.box(0, (y0 + y1) / 2 - .12, 0, 2 * x + .8, y1 - y0 + .5, .24, TILE)
    for a, b, bays in (((-x, y0), (x, y0), 3), ((x, y0), (x, y1), 1), ((-x, y1), (-x, y0), 1)):
        w = m.wall(a, b)
        arcade(m, w, bays)
        # Parapet between the gables.
        i, j = .15, w.length - .15
        strip(m, w, [(i, 7.25), (j, 7.25)], 1.85, -.4, -.12, WHITE)
        strip(m, w, [(i, 7.3), (j, 7.3)], .16, -.5, .06, TRIM)
        if m.detail:
            strip(m, w, [(i, 6.15), (j, 6.15)], .14, -.4, .03, TRIM)
    for i in range(4):
        pier(m, -x + 4.1 * i, y0 + .25)
    for side in (-1, 1):
        pier(m, side * (x - .25), y1 - .45)
        if m.detail:
            m.box(side * 2.05, y1 - .2, .16, .6, .5, 4.2, GRANITE)
    m.quad((-x, y0 + .4, 6.9), (x, y0 + .4, 6.9), (x, y1, 6.9), (-x, y1, 6.9), SHADE)
    m.quad((-x, y1, 6.6), (x, y1, 6.6), (x, y0 + .4, 6.6), (-x, y0 + .4, 6.6), WHITE)
    w = m.wall((-HALF, FRONT), (HALF, FRONT))
    for k, s in enumerate((-4.1, 0, 4.1)):
        width = 1.9 if k == 1 else 1.7
        m.box(s, FRONT - .3, .16, width + .7, .6, .16, GRANITE)
        pointed(m, w, HALF + s, .32, width, 4.7, DARK, .05, .2)
        w.panel(HALF + s, .32, width * .56, 2.9, GLOW if k == 1 else DARK, .16)
        if m.detail:
            for a, b in ((-.3, 3.75), (.3, 3.75), (0, 4.25)):
                disc(m, w, HALF + s + a, b, .2, ROSE, .17, 8)
    m.light(0, (y0 + y1) / 2, 4.6, 5, "ffcf94")


def front(m):
    """Gabled front, rose window, two empty niches and corner turrets."""
    w = m.wall((-6.1, FRONT), (6.1, FRONT))
    s = 6.1
    lean = [(0, EAVE), (3.45, SHELF), (8.75, SHELF), (12.2, EAVE)]
    sheet(m, w, [(0, 0), (12.2, 0)] + lean[::-1], WHITE, 0)
    m.quad((6.1, FRONT + .7, 0), (-6.1, FRONT + .7, 0), (-6.1, FRONT + .7, EAVE), (6.1, FRONT + .7, EAVE), WHITE)
    m.quad((6.1, FRONT + .7, EAVE), (-6.1, FRONT + .7, EAVE), (-2.65, FRONT + .7, SHELF), (2.65, FRONT + .7, SHELF), WHITE)
    for side in (-1, 1):
        a, b = (FRONT, FRONT + .7) if side > 0 else (FRONT + .7, FRONT)
        m.quad((side * 6.1, a, 0), (side * 6.1, b, 0), (side * 6.1, b, EAVE), (side * 6.1, a, EAVE), WHITE)
    strip(m, w, [(-.2, EAVE + .02), (3.4, SHELF + .16), (8.8, SHELF + .16), (12.4, EAVE + .02)], .34, -.8, .24, TRIM)
    if m.detail:
        strip(m, w, [(.05, EAVE - .42), (3.45, SHELF - .3), (8.75, SHELF - .3), (12.15, EAVE - .42)], .13, 0, .12, TRIM)
    rosette(m, w, s, 8.95, 1.0, 12)
    for side in (-1, 1):
        n = 14 if m.detail else 6
        disc(m, w, s + side * 3.85, 8.45, .52, TRIM, .05, n)
        disc(m, w, s + side * 3.85, 8.45, .38, PANE, .09, n)
    # Hood gable over the rose.
    strip(m, w, [(s - 1.55, 9.6), (s, 11.75), (s + 1.55, 9.6)], .24, 0, .32, TRIM)
    m.column(0, FRONT - .16, 11.7, .1, .55, TRIM, 6, upper=.2)
    if m.detail:
        arc = [(s + 1.42 * cos(pi * i / 12), 8.95 + 1.42 * sin(pi * i / 12)) for i in range(1, 12)]
        strip(m, w, arc[::-1], .14, 0, .2, TRIM)
        for a, b in ((-.14, 10.75), (.14, 10.75), (0, 10.98)):
            disc(m, w, s + a, b, .13, SHADE, .05, 8)
    for side in (-1, 1):
        x, y = side * 1.95, FRONT - .24
        m.box(x, y, 7.3, .72, .5, .5, TRIM)
        if m.detail:
            for d in (-.27, .27):
                m.column(x + d, y - .1, 7.8, .07, 1.5, TRIM, 6, cap=False)
            pointed(m, w, s + side * 1.95, 7.85, .46, 1.55, SHADE, 0, 0)
        else:
            m.box(x, y, 7.8, .6, .4, 1.5, TRIM, top=False, bottom=False)
        m.box(x, y, 9.3, .78, .56, .12, TRIM)
        m.prism(rectangle(x, y, .74, .5), 9.42, 11.5, TRIM, roof=rectangle(x, y, .07, .07))
        if m.detail:
            for d in (-.3, .3):
                m.column(x + d, y - .1, 9.42, .1, .65, TRIM, 4, upper=.01)
    for side in (-1, 1):
        x, y = side * 5.6, FRONT + .65
        m.box(x, y, 9.6, 1.05, 1.05, 1.5, WHITE)
        pinnacle(m, x, y, 11.1, .92, 1.55, 2.05, True)
        # Balustrade from the turret to the belfry.
        a, b = side * 5.15, side * 2.6
        m.box((a + b) / 2, y, 12.55, abs(a - b), .3, .2, TRIM)
        m.box((a + b) / 2, y, 11.2, abs(a - b), .26, .2, TRIM)
        m.box((a + b) / 2, y, 10, abs(a - b), .2, 1.2, WHITE)
        for i in range(7 if m.detail else 3):
            t = (i + .5) / (7 if m.detail else 3)
            m.box(a + (b - a) * t, y, 11.4, .15, .15, 1.15, TRIM, top=False, bottom=False)


def belfry(m):
    c = TOWER
    m.box(0, c, 12.4, 5.5, 5.5, 1.75, WHITE)
    m.prism(rectangle(0, c, 5.5, 5.5), 14.15, 14.5, TRIM, roof=rectangle(0, c, 4.9, 4.9))
    body = rectangle(0, c, 4.7, 4.7)
    m.prism(body, 14.4, 19.8, WHITE, cap=False)
    for w in m.walls(body):
        s = w.length / 2
        for k in (-.82, .82):
            pointed(m, w, s + k, 14.95, .74, 3.7, LOUVER, .05, .2)
            if m.detail:
                for i in range(12):
                    w.panel(s + k, 15.08 + i * .25, .66, .1, TRIM, .15)
        if m.detail:
            # Shafts and small corbel heads frame the louvers.
            for k in (-1.72, 0, 1.72):
                w.box(s + k, 17.1, .13, .16, 2.4, TRIM, .06)
                w.box(s + k, 16.95, .22, .24, .17, TRIM, .06)
            for i in range(10):
                w.box(s - 1.62 + .36 * i, 19.25, .16, .14, .3, TRIM, .05)
    for a in (-1, 1):
        for b in (-1, 1):
            x, y = a * 2.3, c + b * 2.3
            m.box(x, y, 14.3, .72, .72, 2.2, WHITE)
            m.column(x, y, 16.5, .51, .55, TRIM, 4, upper=.3, phase=pi / 4)
            m.box(x, y, 16.6, .5, .5, 3.2, TRIM, top=False, bottom=False)
            pinnacle(m, a * 2.42, c + b * 2.42, 20.2, .56, .95, 1.75, True)
    m.prism(rectangle(0, c, 4.9, 4.9), 19.65, 19.95, TRIM, roof=rectangle(0, c, 5.5, 5.5))
    m.box(0, c, 19.95, 5.6, 5.6, .25, TRIM)
    crown = rectangle(0, c, 5.0, 5.0)
    for w in m.walls(crown):
        s = w.length / 2
        w.box(s, 20.2, 4.5, .2, .85, WHITE, -.1)
        w.box(s, 21.0, 4.6, .3, .12, TRIM, -.1)
        w.box(s, 20.2, .36, .36, 1.1, TRIM, -.1)
        x, y = w.xy(s, -.1)
        m.column(x, y, 21.3, .27, .65, TRIM, 4, upper=.03, phase=pi / 4)
        if m.detail:
            for k in (-1.15, 1.15):
                w.panel(s + k, 20.55, .5, .12, LOUVER, .03)
                w.panel(s + k, 20.36, .12, .5, LOUVER, .035)
            for k in (-1.8, -1.45, -1.1, -.75, .75, 1.1, 1.45, 1.8):
                x, y = w.xy(s + k, -.1)
                m.column(x, y, 21.12, .11, .24, TRIM, 4, upper=.01)
    m.column(0, c, 20.2, 2.2, 9.05, SPIRE, 8, upper=.1, phase=pi / 8)
    if m.detail:
        for k in (.25, .5, .75):
            m.edge(circle(0, c, 2.2 - 2.1 * k, 8, pi / 8), 20.2 + 9.05 * k, .025, metal("6d727a"), 3)
    # Openwork cross at the tip.
    m.dome(0, c, 29.1, .17, .3, IRON, 8, 2)
    m.beam((0, c, 29.2), (0, c, 31.0), .055, IRON, 5)
    m.beam((-.62, c, 30.35), (.62, c, 30.35), .055, IRON, 5)
    if m.detail:
        m.rail([(.33, c, 30.35), (0, c, 30.68), (-.33, c, 30.35), (0, c, 30.02)], .03, IRON, 4, True)
        for x, z in ((-.62, 30.35), (.62, 30.35), (0, 31.0)):
            m.box(x, c, z - .09, .2, .1, .18, IRON)


def cornice(m, w, z=EAVE, corbels=True):
    strip(m, w, [(0, z + .12), (w.length, z + .12)], .34, 0, .3, TRIM)
    if m.detail and corbels:
        n = round(w.length / .62)
        for i in range(n):
            s = w.length * (i + .5) / n
            p = [w.pt(s + d, zz, o) for zz, o in ((z - .56, .03), (z - .22, .24)) for d in (-.13, .13)]
            m.quad(p[0], p[1], p[3], p[2], TRIM)


def buttress(m, w, s, top, width=.62, deep=.5):
    w.box(s, 0, width + .12, deep + .16, .9, TRIM, deep / 2)
    w.box(s, .9, width, deep, top - .9, WHITE, deep / 2, top=False)
    a, b = s - width / 2 - .05, s + width / 2 + .05
    m.quad(w.pt(a, top, deep + .08), w.pt(b, top, deep + .08), w.pt(b, top + .5, 0), w.pt(a, top + .5, 0), TRIM)
    m.tri(w.pt(b, top, deep + .08), w.pt(b, top, 0), w.pt(b, top + .5, 0), TRIM)
    m.tri(w.pt(a, top, 0), w.pt(a, top, deep + .08), w.pt(a, top + .5, 0), TRIM)


def nave(m):
    y0 = FRONT + .7
    for side in (-1, 1):
        x = side * HALF
        ends = (y0, TY0) if side > 0 else (TY0, y0)
        w = m.wall((x, ends[0]), (x, ends[1]))
        m.quad(w.pt(0, 0), w.pt(w.length, 0), w.pt(w.length, EAVE), w.pt(0, EAVE), WHITE)
        cornice(m, w)
        bay = w.length / 7
        for i in range(7):
            s = bay * (i + .5)
            on = i in ((1, 4, 5) if side > 0 else (2, 3, 6))
            pointed(m, w, s, 5.3, 1.05, 1.85, ROSE if on else PANE)
            # Restored timber louvers in the tall openings below.
            w.panel(s, .55, 1.75, 3.75, TRIM, .05)
            w.panel(s, .6, 1.5, 3.55, LOUVER, .1)
            if m.detail:
                w.panel(s, .6, .07, 3.55, DARK, .15)
                for j in range(9):
                    w.panel(s, .85 + j * .38, 1.4, .09, DARK, .13)
                m.beam(w.pt(s, 5.35, .15), w.pt(s, 6.75, .15), .03, TRIM, 4)
            if i:
                buttress(m, w, bay * i, 6.6)
    e, z = HALF + .22, EAVE + .1
    m.quad((e, y0, z), (e, 16, z), (0, 16, RIDGE), (0, y0, RIDGE), ROOF)
    m.quad((-e, 16, z), (-e, y0, z), (0, y0, RIDGE), (0, 16, RIDGE), ROOF)
    m.beam((0, TOWER, RIDGE), (0, 16, RIDGE), .1, metal("8f979c"), 4)


def transepts(m):
    mid, half, top = (TY0 + TY1) / 2, (TY1 - TY0) / 2, 13.7
    for side in (-1, 1):
        x = side * TX
        a, b = (TY0, TY1) if side > 0 else (TY1, TY0)
        w = m.wall((x, a), (x, b))
        sheet(m, w, [(0, 0), (2 * half, 0), (2 * half, EAVE), (half, top), (0, EAVE)], WHITE, 0)
        strip(m, w, [(-.2, EAVE + .1), (half, top + .24), (2 * half + .2, EAVE + .1)], .34, -.5, .28, TRIM)
        if m.detail:
            for i in range(9):
                for k in (-1, 1):
                    u = half * (i + .6) / 9.4
                    z = top - (top - EAVE) * u / half
                    w.box(half + k * u, z - .58, .24, .22, .42, TRIM, .08)
        rosette(m, w, half, 8.35, 1.25, 8)
        pointed(m, w, half, .4, 2.3, 5.3, DARK, .05, .3)
        disc(m, w, half, 4.35, .5, ROSE, .14, 12 if m.detail else 6)
        w.panel(half, .4, 2.1, 2.9, "b9b6ae", .14)
        if m.detail:
            w.panel(half, .4, .06, 2.9, DARK, .17)
            for k in (-.55, .55):
                for z in (1.0, 1.75, 2.5):
                    w.panel(half + k, z, .75, .05, SHADE, .17)
        for k in (-3.55, 3.55):
            w.panel(half + k, 1.3, 1.15, 2.3, LOUVER, .06)
        for s in (.35, 3.35, 2 * half - 3.35, 2 * half - .35):
            buttress(m, w, s, 6.0, .56, .42)
        # Side walls back to the nave and to the sacristy.
        for y, near in ((TY0, side < 0), (TY1, side > 0)):
            p, q = ((x, y), (side * HALF, y))
            outward = y == TY0
            u = m.wall(*((p, q) if (side < 0) == outward else (q, p)))
            m.quad(u.pt(0, 0), u.pt(u.length, 0), u.pt(u.length, EAVE), u.pt(0, EAVE), WHITE)
            cornice(m, u)
            if outward:
                pointed(m, u, u.length / 2, 5.3, 1.05, 1.85, PANE)
        e, z = half + .22, EAVE + .1
        lo, hi = sorted((x - side * .4, 0))
        m.quad((lo, mid - e, z), (hi, mid - e, z), (hi, mid, top + .05), (lo, mid, top + .05), ROOF)
        m.quad((hi, mid + e, z), (lo, mid + e, z), (lo, mid, top + .05), (hi, mid, top + .05), ROOF)


def apse(m):
    """Five-sided apse and the two low, flat-roofed sacristies."""
    c, r = 16.0, HALF
    ring = [(r * cos(pi * i / 5), c + r * sin(pi * i / 5)) for i in range(6)]
    path = [(HALF, TY1)] + ring + [(-HALF, TY1)]
    for i, (a, b) in enumerate(zip(path, path[1:])):
        w = m.wall(a, b)
        m.quad(w.pt(0, 0), w.pt(w.length, 0), w.pt(w.length, EAVE), w.pt(0, EAVE), WHITE)
        cornice(m, w)
        if 2 <= i <= 4:
            s = w.length / 2
            pointed(m, w, s, 3.1, 1.25, 5.7, ROSE if i == 3 else PANE)
            if m.detail:
                for k in (-.21, .21):
                    w.panel(s + k, 3.1, .045, 4.9, TRIM, .15)
                for j in range(7):
                    w.panel(s, 3.7 + j * .62, 1.25, .045, TRIM, .15)
    for i in (2, 3):
        x, y = ring[i]
        a = pi * i / 5
        m.box(x + .2 * cos(a), y + .2 * sin(a), 0, .6, .6, 7.4, WHITE, a)
        m.box(x + .2 * cos(a), y + .2 * sin(a), 7.4, .74, .74, .2, TRIM, a)
    k = 1 + .22 / r
    lip = [(x * k, c + (y - c) * k) for x, y in ring]
    for (a, b) in zip(lip, lip[1:]):
        m.tri((*a, EAVE + .1), (*b, EAVE + .1), (0, c, RIDGE), ROOF)
    m.column(0, c, RIDGE - .1, .26, .4, metal("8f979c"), 8)
    for side in (-1, 1):
        x = side * 7.6
        m.box(x, 16.5, 0, 6.0, 4.0, 6.5, WHITE, top=SHADE)
        m.box(x, 16.55, 5.45, 6.16, 4.1, .16, TRIM)
        m.box(x, 18.4, 6.5, 6.2, .3, .3, TRIM)
        m.box(side * 10.5, 16.55, 6.5, .3, 4.0, .3, TRIM)
        back = m.wall((x + 3, 18.5), (x - 3, 18.5))
        pointed(m, back, 3 - side * .9, .9, 1.5, 3.7, SHADE, 0, .12)
        end = m.wall(*(((10.6, 14.6), (10.6, 18.5)) if side > 0 else ((-10.6, 18.5), (-10.6, 14.6))))
        pointed(m, end, 1.95, 1.0, .9, 2.1, PANE)
        disc(m, end, 1.95, 4.3, .34, PANE, .06, 10 if m.detail else 6)


def build(m):
    porch(m)
    front(m)
    belfry(m)
    nave(m)
    transepts(m)
    apse(m)
    m.light(0, FRONT - 1.2, 9.2, 6, "ffd9a6")
