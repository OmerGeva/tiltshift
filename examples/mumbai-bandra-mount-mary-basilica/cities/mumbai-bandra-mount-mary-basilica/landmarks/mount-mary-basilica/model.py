"""Basilica of Our Lady of the Mount, Bandra, inaugurated in 1904.

The origin is the middle of the plan, estimated from a rounded public position and
two neighboring buildings. The twin-towered front is on the
negative Y side and faces roughly west. Positive X is the south flank.
"""
from math import acos, cos, pi, sin

from art import ashlar, glass, rectangle, shingle, warm, washed

PLACE = dict(
    name="Mount Mary Basilica",
    at=[72.8225285, 19.0465447],
    angle=-86.3,
    group="attraction",
    view=[0, -5, 11.5, 19.15, 60, 122],
    detail=60,
    replace=[[[-10.6, -17.4], [10.6, -17.4], [10.6, 11.8], [6.8, 17.3], [-6.8, 17.3], [-10.6, 11.8]]],
    lot=dict(ground=[-11.8, -21.2, 11.8, 18.2], surface="plaza"),
)

STONE = ashlar("6b5d53")            # dark local stone with pale joints
DARK = "594b43"
CREAM = washed("efe8d9")
SHADE = "d2c8b5"
SHAFT = "8d7663"
TILE = shingle("70473a")
PANE = glass("56686f")
LAMP = warm("56686f")
DOOR = "42352e"
PAVE = "a59f95"
STEP = "beb6a8"

FRONT, BACK = -17.0, 17.2
T = 5.64                            # published 18 1/2 ft square towers
EDGE = 10.29                        # published 67 1/2 ft front
TX = EDGE - T / 2
TY = FRONT + T / 2
NAVE = 6.5
N0, N1 = FRONT + T, 9.0
EAVE, RIDGE = 10.7, 14.6
CORNICE, SPIRE, TOP = 16.9, 27.9, 29.87
BAY = (N1 - N0) / 5
LIT = {("n", 1, 0), ("n", 3, 1), ("s", 2, 1), ("s", 4, 0), ("t", 1, 1), ("f", 0, 0)}


def pointed(w, s, z, width, h, pane, trim=.36, out=.06, lights=1, steps=5):
    """A lancet with alternating pale and dark arch stones."""
    m = w.model
    n = steps if m.detail else 2
    rise = width * .866
    spring = z + h - rise
    half = width / 2

    def arc(r, i, side):
        t = acos(half / r) * i / n
        return s + side * (r * cos(t) - half), spring + r * sin(t)

    w.panel(s, z, width, spring - z, pane, out)
    for side in (1, -1):
        for i in range(n):
            a, b = arc(width, i, side), arc(width, i + 1, side)
            c, d = arc(width + trim, i + 1, side), arc(width + trim, i, side)
            p = [w.pt(s, spring, out), w.pt(*a, out), w.pt(*b, out)]
            m.tri(*(p if side > 0 else p[::-1]), pane)
            q = [w.pt(*v, out + .03) for v in (a, d, c, b)]
            tint = (DARK if i % 2 else CREAM) if m.detail else SHADE
            m.quad(*(q if side > 0 else q[::-1]), tint)
        w.panel(s + side * (half + trim * .35), z, trim * .7, spring - z, CREAM, out + .03)
    if m.detail:
        w.box(s, z - .2, width + 2 * trim, .3, .2, CREAM, .08)
        for i in range(1, lights):
            w.panel(s - half + width * i / lights, z, .13, spring - z + rise * .45, CREAM, out + .05)
        if lights > 1:
            w.panel(s, spring - .06, width, .12, CREAM, out + .055)


def cross(m, x, y, z, h):
    t = h * .11
    m.box(x, y, z, t, t, h, CREAM, bottom=False)
    m.box(x, y, z + h * .58, h * .58, t * .9, t, CREAM)
    if m.detail:
        for u in (-.29, .29):
            m.box(x + u * h, y, z + h * .54, t * .9, t * 1.2, t * 1.8, CREAM)


def pinnacle(m, x, y, z, r, shaft, tip):
    m.box(x, y, z, 2 * r, 2 * r, shaft, CREAM, bottom=False, top=False)
    if m.detail:
        m.box(x, y, z + shaft - .1, 2.5 * r, 2.5 * r, .14, CREAM)
    m.column(x, y, z + shaft, r * 1.3, tip, CREAM, n=4, upper=0, phase=pi / 4)
    if m.detail:
        m.box(x, y, z + shaft + tip * .82, r * .7, r * .7, r * .7, CREAM)


def parapet(m, a, b, z, h=.95, gap=.62):
    w = m.wall(a, b)
    w.box(w.length / 2, z, w.length, .24, h, CREAM)
    if m.detail:
        n = max(2, int(w.length / gap))
        w.row(n, z + .22, h - .44, w.length / n * .5, DARK, out=.15)


def tower(m, side):
    x = side * TX
    ring = rectangle(x, TY, T - .3, T - .3)
    m.prism(ring, 0, CORNICE, STONE, cap=SHADE)
    walls = m.walls(ring)             # west front, south, east, north
    L = walls[0].length
    m.box(x, TY, 0, T + .1, T + .1, 1.1, ashlar("7b6d62"), bottom=False)
    for z, h, k in ((5.45, .28, 0), (10.75, .95, .04), (CORNICE - .55, .55, .16), (CORNICE, .3, .4)):
        m.box(x, TY, z, T - .1 + k, T - .1 + k, h, CREAM)
    outer = 1 if side > 0 else 3
    for i, w in enumerate(walls):
        street = i in (0, outer)
        if street:
            pointed(w, L / 2, 1.5, 1.45, 3.35, PANE, lights=2)
            pointed(w, L / 2, 6.0, 1.75, 4.1, LAMP if ("t", i, 1) in LIT and side > 0 else PANE, lights=2)
        if i != 2 or m.detail:
            pointed(w, L / 2, 12.2, 2.1, 3.75, PANE, lights=3)
        if m.detail:
            w.row(9, CORNICE - .95, .42, .28, CREAM, .2, .07)       # corbels
            if street:
                w.row(11, 11.0, .42, .26, SHADE, .55, .10)          # frieze
                for s in (.42, L - .42):
                    for z in (2.6, 4.2, 7.3, 9.0):
                        w.panel(s, z, .7, .3, CREAM, .03)
                for s in (.95, L - .95):
                    w.box(s, 11.9, .38, .3, 1.3, CREAM, .14)
                    m.column(*w.xy(s, .14), 13.2, .25, 1.5, CREAM, n=4, upper=0)
    q = T / 2 - .12
    for u in (-1, 1):
        for v in (-1, 1):
            a, b = x + u * q, TY + v * q
            m.column(a, b, 1.1, .2, CORNICE - 2.0, SHAFT, n=8 if m.detail else 4, cap=False)
            if m.detail:
                m.column(a, b, CORNICE - 1.15, .2, .6, CREAM, n=8, upper=.38, cap=False)
            m.column(a, b, CORNICE + .3, .42, 2.3, CREAM, n=8 if m.detail else 4, phase=pi / 8)
            m.column(a, b, CORNICE + 2.6, .5, 1.7, CREAM, n=8 if m.detail else 4, upper=0, phase=pi / 8)
            if m.detail:
                m.box(a, b, CORNICE + 4.05, .09, .09, .75, CREAM)
                m.box(a, b, CORNICE + 4.4, .38, .08, .09, CREAM)
    g = rectangle(x, TY, T - .2, T - .2)
    for a, b in zip(g, g[1:] + g[:1]):
        parapet(m, a, b, CORNICE + .3, 1.05)
    base = CORNICE + .3
    m.column(x, TY, base, 1.95, .8, CREAM, n=8, cap=False, phase=pi / 8)
    m.column(x, TY, base + .8, 1.95, SPIRE - base - .8, CREAM, n=8, upper=.12, phase=pi / 8)
    for i in range(4):                # gabled openings at the foot of the steeple
        a = pi / 2 * i
        c, s = cos(a), sin(a)

        def at(u, d, z):
            return x + c * d - s * u, TY + s * d + c * u, z
        lo, hi, tip = base + .6, base + 2.2, base + 3.5
        m.quad(at(-.55, 1.95, lo), at(.55, 1.95, lo), at(.55, 1.95, hi), at(-.55, 1.95, hi), CREAM)
        m.tri(at(-.7, 1.95, hi), at(.7, 1.95, hi), at(0, 1.95, tip), CREAM)
        m.quad(at(.7, 1.95, hi), at(.7, 1.2, hi), at(0, .9, tip), at(0, 1.95, tip), SHADE)
        m.quad(at(-.7, 1.2, hi), at(-.7, 1.95, hi), at(0, 1.95, tip), at(0, .9, tip), SHADE)
        for u in (-.55, .55):
            p = [at(u, 1.95, lo), at(u, 1.2, lo), at(u, 1.2, hi), at(u, 1.95, hi)]
            m.quad(*(p if u > 0 else p[::-1]), CREAM)
        if m.detail:
            m.quad(at(-.27, 1.99, lo + .45), at(.27, 1.99, lo + .45), at(.27, 1.99, hi), at(-.27, 1.99, hi), DARK)
            m.tri(at(-.27, 1.99, hi), at(.27, 1.99, hi), at(0, 1.99, hi + .55), DARK)
    if m.detail:
        for z in (21.7, 23.8, 25.7):
            r = .12 + 1.83 * (SPIRE - z) / (SPIRE - base - .8)
            m.column(x, TY, z, r + .07, .13, SHADE, n=8, phase=pi / 8)
    m.column(x, TY, SPIRE - .15, .26, .3, CREAM, n=8 if m.detail else 4)
    cross(m, x, TY, SPIRE + .1, TOP - SPIRE - .1)


def front(m):
    y, h = FRONT + .75, EDGE - T + .1
    top, apex = 12.5, 17.0
    outline = [(-h, 0), (h, 0), (h, top), (0, apex), (-h, top)]
    for (a, b), (c, d) in zip(outline[2:4], outline[3:5]):          # coping with thickness
        m.quad((a, y - .15, b), (a, y + .5, b), (c, y + .5, d), (c, y - .15, d), CREAM)
    w = m.wall((-h, y), (h, y))
    L = 2 * h
    w.panel(h, 0, L, 10.6, STONE, 0)
    w.panel(h, 10.6, L, top - 10.6, CREAM, 0)
    m.tri((-h, y, top), (h, y, top), (0, y, apex), STONE)
    m.quad((h, y + .5, 11), (-h, y + .5, 11), (-h, y + .5, top), (h, y + .5, top), STONE)
    m.tri((h, y + .5, top), (-h, y + .5, top), (0, y + .5, apex), STONE)
    for side in (-1, 1):
        a, b = (side * h, y - .15), (0, y - .15)
        q = [(a[0], a[1], top - .5), (a[0], a[1], top), (0, b[1], apex), (0, b[1], apex - .55)]
        m.quad(*(q if side < 0 else q[::-1])[::-1], CREAM)
        m.box(side * 4.05, y - .15, 0, .75, .6, 12.2, CREAM, bottom=False)
        pinnacle(m, side * 4.05, y - .1, 12.2, .3, 1.2, 1.7)
        pointed(w, h + side * 2.15, 11.55, .7, 1.75, PANE, .16)
    w.box(h, 10.45, L, .3, .22, CREAM, .1)
    if m.detail:
        w.row(15, 10.85, .5, .32, SHADE, .9, .03)
    for i, s in enumerate((-1.95, 0, 1.95)):                        # the stepped triple window
        pointed(w, h + s, 5.7, 1.15, 3.1 + (.75 if i == 1 else 0), LAMP if i == 0 else PANE, .34, lights=1)
    n = 20 if m.detail else 10                                      # round window, its lettering left out
    disc = [w.pt(h + 1.28 * cos(2 * pi * i / n), 14.05 + 1.28 * sin(2 * pi * i / n), .06) for i in range(n)]
    for i in range(1, n - 1):
        m.tri(disc[0], disc[i], disc[i + 1], CREAM)
    for i in range(6):
        a = pi / 3 * i + pi / 6
        c = (h + .76 * cos(a), 14.05 + .76 * sin(a))
        k = [w.pt(c[0] + .24 * cos(2 * pi * j / 6), c[1] + .24 * sin(2 * pi * j / 6), .1) for j in range(6)]
        for j in range(1, 5 if m.detail else 1):
            m.tri(k[0], k[j], k[j + 1], PANE)
    cross(m, 0, y + .15, apex - .1, 1.75)

    # Gabled porch in front of the main door
    p, f = y - 1.35, 1.1
    r = 1.95
    for side in (-1, 1):
        m.box(side * 1.55, (p + y) / 2, f, .8, y - p, 3.0, STONE, bottom=False)
        pinnacle(m, side * 2.2, p + .15, f, .27, 4.1, 1.9)
        q = [(side * r, p, 4.1), (side * r, y, 4.1), (0, y, 7.6), (0, p, 7.6)]
        m.quad(*(q if side > 0 else q[::-1]), CREAM)
    pw = m.wall((-r, p), (r, p))
    m.tri((-r, p, 4.1), (r, p, 4.1), (0, p, 7.6), CREAM)
    pointed(pw, r, f, 1.75, 3.7, DOOR, .4, .05)
    if m.detail:
        ring = [pw.pt(r + .42 * cos(pi * i / 6), 5.95 + .42 * sin(pi * i / 6), .1) for i in range(12)]
        for i in range(1, 11):
            m.tri(ring[0], ring[i], ring[i + 1], SHAFT)             # blank roundel
    cross(m, 0, p + .1, 7.45, 1.2)
    steps = 6 if m.detail else 2
    for i in range(steps):
        d = 2.4 * (1 - i / steps)
        lo, hi = 1.1 * i / steps, 1.1 * (i + 1) / steps
        m.box(0, (p - .5 - d + y) / 2, lo, 5.2, y - (p - .5 - d), hi - lo, STEP, bottom=False)


def nave(m):
    def roof_z(x):
        return RIDGE - (RIDGE - EAVE) * x / (NAVE - .1)

    # Tiled roof, narrower where it runs between the towers, hipped at the back
    for a, b, half in ((FRONT + 1.2, N0, EDGE - T), (N0, N1, NAVE - .1)):
        z = roof_z(half)
        m.quad((half, a, z), (half, b, z), (0, b, RIDGE), (0, a, RIDGE), TILE)
        m.quad((-half, b, z), (-half, a, z), (0, a, RIDGE), (0, b, RIDGE), TILE)
    m.tri((-NAVE, N0, EAVE), (NAVE, N0, EAVE), (0, N0, RIDGE), STONE)
    for side in (-1, 1):
        key = "s" if side > 0 else "n"
        x = side * NAVE
        a, b = ((x, N0), (x, N1)) if side > 0 else ((x, N1), (x, N0))
        w = m.wall(a, b)
        L = w.length
        w.panel(L / 2, 0, L, EAVE, STONE, 0)
        w.box(L / 2, 0, L, .24, .9, ashlar("7b6d62"), .05)
        w.box(L / 2, 5.35, L, .16, .2, CREAM, .04)
        w.box(L / 2, EAVE - .3, L, .4, .3, CREAM, .08)
        parapet(m, *((a, b)), EAVE)
        for i in range(5):
            s = BAY * (i + .5) if side > 0 else L - BAY * (i + .5)
            y = N0 + BAY * (i + .5)
            for floor, z, wd, h in ((0, 1.0, 1.45, 3.6), (1, 6.0, 1.45, 3.7)):
                if i == 4 and floor == 0:
                    continue                                       # behind the side chapel
                pointed(w, s, z, wd, h, LAMP if (key, i, floor) in LIT else PANE, .36, lights=2)
            # Gabled dormer above each bay
            d, c = side * (NAVE - .75), side * (NAVE - 2.8)
            z0, z1, z2 = 11.0, 12.45, 13.55
            m.quad(*[(d, y + side * u, z) for u, z in ((-.62, z0), (.62, z0), (.62, z1), (-.62, z1))], CREAM)
            m.tri((d, y - side * .8, z1), (d, y + side * .8, z1), (d, y, z2), CREAM)
            for u in (-1, 1):
                q = [(d, y + u * .8, z1), (c, y + u * .8, z1), (c, y, z2), (d, y, z2)]
                m.quad(*(q if u * side > 0 else q[::-1]), TILE)
                q = [(d, y + u * .62, z0), (c, y + u * .62, z0), (c, y + u * .62, z1), (d, y + u * .62, z1)]
                m.quad(*(q if u * side > 0 else q[::-1]), CREAM)
            dw = m.wall((d, y - side * .62), (d, y + side * .62))
            if m.detail:
                pointed(dw, .62, z0 + .3, .62, 1.6, PANE, .1, .03, steps=3)
                m.box(d, y, z2 - .1, .12, .12, .65, CREAM)
                m.box(d, y, z2 + .22, .1, .4, .1, CREAM)
            else:
                dw.panel(.62, z0 + .3, .62, 1.3, PANE, .03)
        for i in range(1, 6):
            y = N0 + BAY * i
            m.box(x + side * .3, y, 0, .6, .62, 5.4, STONE, bottom=False, top=CREAM)
            m.box(x + side * .2, y, 5.4, .4, .55, EAVE - 5.4, STONE, bottom=False, top=False)
            if m.detail:
                for z in (2.4, 5.0, 7.4, 9.6):
                    m.box(x + side * .3, y, z, .68 if z < 5.4 else .5, .7, .3, CREAM)
            pinnacle(m, x + side * .12, y, EAVE - .3, .27, 1.7, 1.6)


def chancel(m):
    """Side chapel, sacristy and the lower canted east end."""
    ring = [(-5.4, N1), (5.4, N1), (5.4, 13.6), (2.6, BACK), (-2.6, BACK), (-5.4, 13.6)]
    m.prism(ring, 0, 9.6, STONE, cap=False)
    m.prism([(x * 1.03, y if y == N1 else y + .12) for x, y in ring], 9.3, 9.7, CREAM)
    peak = (0, 12.2, 13.0)
    for a, b in list(zip(ring, ring[1:] + ring[:1]))[1:]:
        if a[1] == b[1] == N1:
            continue
        m.tri((*a, 9.7), (*b, 9.7), peak, TILE)
    m.tri((5.4, N1, 9.7), peak, (0, N1, 13.0), TILE)
    m.tri((-5.4, N1, 9.7), (0, N1, 13.0), peak, TILE)
    m.tri((NAVE, N1, EAVE), (-NAVE, N1, EAVE), (0, N1, RIDGE), STONE)
    m.quad((NAVE, N1, 0), (-NAVE, N1, 0), (-NAVE, N1, EAVE), (NAVE, N1, EAVE), STONE)
    for a, b in ((ring[2], ring[3]), (ring[4], ring[5])):
        w = m.wall(a, b)
        pointed(w, w.length / 2, 4.6, 1.2, 3.6, PANE, .3)
    y0, y1 = N1 - BAY, 11.6
    yc = (y0 + y1) / 2
    for side in (-1, 1):
        a, b = side * (NAVE - 1.2), side * 9.7
        r = [(min(a, b), y0), (max(a, b), y0), (max(a, b), y1), (min(a, b), y1)]
        m.prism(r, 0, 4.9, STONE, cap=SHADE)
        m.prism([(x + (.1 if x > 0 else -.1) * (abs(x) > 9), y + (.1 if y == y1 else -.1)) for x, y in r],
                4.6, 4.9, CREAM)
        w = m.wall((b, y0 if side > 0 else y1), (b, y1 if side > 0 else y0))
        L = w.length
        m.tri(w.pt(.3, 4.9, .05), w.pt(L - .3, 4.9, .05), w.pt(L / 2, 7.2, .05), CREAM)
        m.tri(w.pt(L - .3, 4.9, -.3), w.pt(.3, 4.9, -.3), w.pt(L / 2, 7.2, -.3), CREAM)
        for s in (.3, L - .3):
            p = [w.pt(s, 4.9, .05), w.pt(s, 4.9, -.3), w.pt(L / 2, 7.2, -.3), w.pt(L / 2, 7.2, .05)]
            m.quad(*(p if s > 1 else p[::-1]), CREAM)
        pointed(w, L / 2, 1.0, 1.35, 3.3, PANE, .32, lights=2)
        parapet(m, *(((r[0], r[1])) if side > 0 else (r[0], r[1])), 4.9, .8)
        parapet(m, r[2], r[3], 4.9, .8)
        for y in (y0 + .1, y1 - .1):
            pinnacle(m, side * 9.6, y, 0, .3, 5.9, 1.3)
        front_wall = m.wall(r[0], r[1])
        pointed(front_wall, front_wall.length / 2 + side * .5, 1.0, 1.0, 3.0, PANE, .28)
        cross(m, side * 9.6, yc, 7.1, 1.0)


def build(m):
    m.box(0, -1.5, .02, 23.6, 39.4, .06, PAVE, bottom=False)
    nave(m)
    chancel(m)
    front(m)
    tower(m, -1)
    tower(m, 1)
