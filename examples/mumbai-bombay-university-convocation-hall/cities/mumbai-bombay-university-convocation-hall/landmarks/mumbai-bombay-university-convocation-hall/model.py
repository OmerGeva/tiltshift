"""Sir Cowasji Jehangir Convocation Hall. Local -Y is the north porch, +Y the south apse."""

from math import acos, cos, pi, sin
from art import ashlar, clay, glass, warm

PLACE = dict(
    name="Bombay University Convocation Hall",
    at=[72.8302659, 18.9289462],
    angle=181.2,
    view=[0, 1, 9, 18.75, 60, 145],
    replace=[[-7.4, -23.4, 7.4, -16.7], [-11.7, -16.7, 11.7, 17.4],
             [-6.7, 17.4, 6.7, 27.2]],  # 2 m past the apse, for the uncertain position,
    lot=dict(ground=[[-12.1, -17.5], [-8, -18], [-8, -24.4], [8, -24.4], [8, -18], [12.1, -17.5],
                     [12.1, 18.2], [7.4, 19], [7.4, 27.5], [-7.4, 27.5], [-7.4, 19], [-12.1, 18.2]], surface="plaza"),
)

STONE = ashlar("b7945f")
TRIM = "ddd2bb"
PALE = "cbbfa8"
DARK = "41372f"
PANE = glass("34434c")
ROOF = clay("835c4e")
FLOOR = "6d6458"
SLATE = "a39a88"

FRONT, BACK = -16.75, 16.75
NAVE, AISLE = 7.5, 11.1
BAYS = 6
ARCADE = -10.9          # the side arcades start behind the stair towers
RIDGE = 22.4


def lancet(width, rise, n):
    """Left springing, apex, right springing of a two-centred pointed arch."""
    half = width / 2
    r = (rise * rise + half * half) / width
    end = acos(max(-1, min(1, (r - half) / r)))
    left = [(-half + r - r * cos(end * i / n), r * sin(end * i / n)) for i in range(n + 1)]
    return left + [(-x, z) for x, z in left[-2::-1]]


def pane(w, s, z, width, h, tint, out=.05, n=None):
    """A flat pointed opening. Its rise is .8 of the width."""
    m = w.model
    rise = width * .8
    ring = lancet(width, rise, n or (3 if m.detail else 2))
    spring = z + h - rise
    w.panel(s, z, width, h - rise, tint, out)
    for a, b in zip(ring, ring[1:]):
        m.tri(w.pt(s, spring, out), w.pt(s + b[0], spring + b[1], out), w.pt(s + a[0], spring + a[1], out), tint)


def hood(w, s, z, width, h, band, tint=TRIM, out=.12, n=None):
    """Stone band around the head of a pointed opening."""
    m = w.model
    n = n or (3 if m.detail else 2)
    rise = width * .8
    spring = z + h - rise
    inner = lancet(width, rise, n)
    outer = lancet(width + 2 * band, rise + 1.25 * band, n)
    for i in range(len(inner) - 1):
        a, b, c, d = inner[i], inner[i + 1], outer[i + 1], outer[i]
        m.quad(*[w.pt(s + x, spring + y, out) for x, y in (d, a, b, c)], tint)


def pierced(w, s0, s1, z0, z1, s, z, width, h, tint, depth=.55):
    """One bay of an open arcade, with real reveals."""
    m = w.model
    rise, half = width * .8, width / 2
    spring = z + h - rise
    for a, b in ((s0, s - half), (s + half, s1)):
        if b - a > .01:
            w.panel((a + b) / 2, z0, b - a, z1 - z0, tint, 0)
    if z > z0:
        w.panel(s, z0, width, z - z0, tint, 0)
    path = [(s + x, spring + y) for x, y in lancet(width, rise, 3)]
    for (a, za), (b, zb) in zip(path, path[1:]):
        m.quad(w.pt(a, za), w.pt(b, zb), w.pt(b, z1), w.pt(a, z1), tint)
    path = [(s - half, z)] + path + [(s + half, z)]
    for (a, za), (b, zb) in zip(path, path[1:]):
        m.quad(w.pt(a, za), w.pt(a, za, -depth), w.pt(b, zb, -depth), w.pt(b, zb), TRIM)


def balustrade(m, a, b, z, h=1.05, step=.55):
    w = m.wall(a, b)
    L = w.length
    if m.detail:
        w.box(L / 2, z, L, .3, .16, TRIM)
        w.box(L / 2, z + h - .2, L + .12, .36, .2, TRIM)
        n = max(2, round(L / step))
        for i in range(n):
            x, y = w.xy(L * (i + .5) / n)
            m.box(x, y, z + .16, .2, .2, h - .36, TRIM, w.angle, top=False, bottom=False)
    else:
        w.box(L / 2, z, L, .3, h, "bfb39c", top=TRIM)


def pinnacle(m, x, y, z, r, h, tint=PALE):
    if not m.detail:
        m.column(x, y, z, r * 1.2, h, tint, 4, upper=0, phase=pi / 4)
        return
    m.box(x, y, z, r * 1.7, r * 1.7, h * .42, tint)
    m.column(x, y, z + h * .42, r * 1.15, h * .58, tint, 4, upper=0, phase=pi / 4)


def nave(m):
    ring = [(-NAVE, FRONT), (NAVE, FRONT), (NAVE, BACK), (-NAVE, BACK)]
    m.prism(ring, 0, 15.3, STONE, cap=False)
    for y, out in ((FRONT, -1), (BACK, 1)):
        for off, side in ((0, out), (-.5 * out, -out)):
            p = [(-NAVE, y + off, 15.3), (NAVE, y + off, 15.3), (0, y + off, RIDGE + .55)]
            m.tri(*(p if side < 0 else p[::-1]), STONE)
        for s in (-1, 1):
            m.beam((s * NAVE, y - .2 * out, 15.4), (0, y - .2 * out, RIDGE + .6), .32, TRIM, 4)
        m.box(0, y - .25 * out, RIDGE + .45, 1.0, .8, .95, PALE)
        m.box(0, y - .25 * out, RIDGE + 1.4, 1.25, 1.0, .2, TRIM)
    for s in (-1, 1):
        a, b = (s * 7.1, FRONT + .4, 15.45), (s * 7.1, BACK - .4, 15.45)
        c, d = (0, BACK - .4, RIDGE), (0, FRONT + .4, RIDGE)
        m.quad(*((a, b, c, d) if s > 0 else (d, c, b, a)), ROOF)
        m.box(s * NAVE, 0, 14.95, .55, BACK - FRONT - 2, .35, TRIM)
        ends = [(s * NAVE, FRONT + 1.2), (s * NAVE, BACK - 1.2)]
        balustrade(m, *(ends if s > 0 else ends[::-1]), 15.3, 1.05, .9)
        w = m.wall(*(ends if s > 0 else ends[::-1]))
        if m.detail:     # small arches below the nave parapet
            for i in range(30):
                pane(w, w.length * (i + .5) / 30, 13.55, .6, 1.05, DARK, .05, 2)
            w.box(w.length / 2, 13.3, w.length, .3, .16, TRIM)
        else:
            w.panel(w.length / 2, 13.6, w.length, .75, "8f7857", .05)
    m.box(0, 0, RIDGE - .05, .3, BACK - FRONT - 1, .2, "7a5041")


def turret(m, x, y):
    m.box(x, y, 0, 2.5, 2.5, 16.4, STONE)
    for z in (6.4, 13.0, 16.3) if m.detail else (16.3,):
        m.box(x, y, z, 2.8, 2.8, .28, TRIM)
    # Open belfry on clustered shafts
    m.box(x, y, 16.58, 2.35, 2.35, .7, PALE)
    for u in (-1, 1):
        for v in (-1, 1):
            m.box(x + u * .93, y + v * .93, 17.28, .42, .42, 3.2, PALE, top=False, bottom=False)
            pinnacle(m, x + u * 1.12, y + v * 1.12, 21.1, .2, 1.6)
    for a, b in (((-1, -1), (1, -1)), ((1, -1), (1, 1)), ((1, 1), (-1, 1)), ((-1, 1), (-1, -1))):
        w = m.wall((x + a[0] * 1.14, y + a[1] * 1.14), (x + b[0] * 1.14, y + b[1] * 1.14))
        if m.detail:
            for k in (0, 1):
                pierced(w, k * w.length / 2, (k + 1) * w.length / 2, 19.0, 20.6,
                        (k + .5) * w.length / 2, 19.0, .72, 1.1, PALE, .25)
            m.box(*w.xy(w.length / 2, -.18), 17.28, .17, .17, 1.8, PALE, top=False, bottom=False)
        else:
            w.panel(w.length / 2, 19.9, w.length, .7, PALE, 0)
    m.box(x, y, 20.6, 2.85, 2.85, .5, TRIM)
    m.column(x, y, 21.1, 1.32, 6.0, SLATE, 8, upper=.1, phase=pi / 8)
    if m.detail:
        for z, r in ((22.6, 1.06), (24.1, .73), (25.5, .43)):
            m.column(x, y, z, r, .13, PALE, 8, upper=r - .04, phase=pi / 8)
    m.box(x, y, 27.1, .16, .16, 1.0, TRIM)
    m.box(x, y, 27.5, .62, .16, .2, TRIM)
    if m.detail:
        m.box(x, y, 27.5, .16, .62, .2, TRIM)


def disc(w, s, z, r, tint, out, n):
    pts = [(s + r * cos(2 * pi * i / n), z + r * sin(2 * pi * i / n)) for i in range(n)]
    for a, b in zip(pts, pts[1:] + pts[:1]):
        w.model.tri(w.pt(s, z, out), w.pt(*a, out), w.pt(*b, out), tint)


def rose(m, w, s, z):
    """Twelve outer lights around twelve petals. The stained designs are omitted."""
    n = 36 if m.detail else 18
    disc(w, s, z, 3.55, TRIM, .10, n)
    if m.detail:
        for r, t in ((3.42, .14), (1.62, .09)):
            ring = [w.pt(s + r * cos(2 * pi * i / n), z + r * sin(2 * pi * i / n), .16) for i in range(n)]
            m.rail(ring, t, PALE, 4, True)
    for i in range(12):
        a = 2 * pi * (i + .5) / 12
        lights = warm("c98f58") if i in (1, 4, 5, 8, 10) else PANE
        disc(w, s + 2.42 * cos(a), z + 2.42 * sin(a), .5, lights, .17, 8 if m.detail else 5)
        lights = warm("b77a59") if i in (0, 3, 7, 8) else PANE
        p = [(.5, -.13), (1.18, -.24), (1.42, 0), (1.18, .24), (.5, .13)]
        q = [w.pt(s + u * cos(a) - v * sin(a), z + u * sin(a) + v * cos(a), .17) for u, v in p]
        for j in range(1, 4):
            m.tri(q[0], q[j], q[j + 1], lights)
    disc(w, s, z, .26, PANE, .17, 8)


def facade(m):
    w = m.wall((-NAVE, FRONT), (NAVE, FRONT))
    rose(m, w, NAVE, 13.0)
    w.box(NAVE, 16.85, 9.6, .3, .18, TRIM)
    pane(w, NAVE, 17.6, .95, 2.3, TRIM, .06)
    pane(w, NAVE, 17.8, .55, 1.8, DARK, .10)
    w.box(NAVE, 9.05, 12.4, .35, .2, TRIM)
    for i in range(12):
        s = 2 + 11 * (i + .5) / 12
        pane(w, s, 7.75, .68, 1.15, DARK, .06, None if m.detail else 1)
        if m.detail:
            hood(w, s, 7.75, .68, 1.15, .11, out=.1, n=2)
    for s in (2.0, 13.0):
        w.panel(s + (.75 if s < 7 else -.75), 10.4, .2, 1.5, DARK, .05)
    if m.detail:         # stepped corbels under the gable
        for side in (-1, 1):
            for i in range(9):
                t = (i + .8) / 10.2
                w.box(NAVE + side * NAVE * (1 - t), 14.55 + 7.4 * t, .42, .22, .5, TRIM, .06)
    # Entrance doors behind the porch
    for i, s in enumerate((2.9, 7.5, 12.1)):
        pane(w, s, .5, 2.2, 4.0, warm("a77b4d") if i == 1 else DARK, .06)


def porch(m):
    x, y0, y1 = 7.0, -23.0, FRONT
    m.box(0, (y0 + y1) / 2, 0, 14.6, y1 - y0 + .4, .45, "b9ad99", top=FLOOR)
    sides = [((-x, y0), (x, y0), 3), ((x, y0), (x, y1), 1), ((-x, y1), (-x, y0), 1)]
    for a, b, n in sides:
        w = m.wall(a, b)
        step = w.length / n
        for i in range(n):
            s = (i + .5) * step
            if m.detail:
                pierced(w, i * step, (i + 1) * step, .45, 6.2, s, .45, 3.35, 4.9, PALE, .6)
                hood(w, s, .45, 3.35, 4.9, .28, TRIM, .08)
            else:
                w.panel(s, .45, step, 5.75, PALE, 0)
                pane(w, s, .45, 3.35, 4.9, DARK, .05, 3)
        for i in range(n + 1):
            px, py = w.xy(i * step, -.1)
            m.box(px, py, .45, .75, .75, 2.4, "8f8778", w.angle)
            m.box(px, py, 2.75, 1.0, 1.0, .3, TRIM, w.angle)
        w.box(w.length / 2, 6.2, w.length + .5, .5, .3, TRIM)
        balustrade(m, a, b, 6.5, 1.1)
    m.box(0, (y0 + y1) / 2, 6.0, 13.6, y1 - y0, .45, "aaa08f")
    m.light(0, -20, 1.4, 3.6, "ffc27a")
    for i in range(2):
        m.box(0, y0 - .4 - .35 * i, 0, 5 + i, .7, .3 - .15 * i, "b9ad99")


def aisles(m):
    step = (BACK - ARCADE) / BAYS
    for side in (-1, 1):
        ends = [(side * AISLE, ARCADE), (side * AISLE, BACK)]
        w = m.wall(*(ends if side > 0 else ends[::-1]))
        inner = [(side * NAVE, ARCADE), (side * NAVE, BACK)]
        back = m.wall(*(inner if side > 0 else inner[::-1]))
        for i in range(BAYS):
            s = (i + .5) * step
            k = i if side > 0 else BAYS - 1 - i
            on = (k, side) in ((1, 1), (4, 1), (2, -1))
            if m.detail:
                pierced(w, i * step, s + step / 2, 0, 6.2, s, .2, 3.0, 5.0, STONE)
                hood(w, s, .2, 3.0, 5.0, .32, TRIM, .07)
                for q in (-1, 1):
                    c = s + q * step / 4
                    pierced(w, c - step / 4, c + step / 4, 6.2, 11.7, c, 6.75, 1.55, 4.3, STONE)
                    hood(w, c, 6.75, 1.55, 4.3, .24, TRIM, .07)
                    w.box(c, 7.55, 1.55, .22, .16, TRIM, -.2)
                    for j in range(4):
                        w.box(c - .6 + .4 * j, 6.75, .15, .15, .8, TRIM, -.2)
                w.box(s, 6.75, .3, .3, 2.6, "a9785f", .16)
                w.box(s, 9.35, .5, .42, .25, TRIM, .14)
                pane(back, s, .4, 1.9, 4.2, PANE, .06)
                pane(back, s, 6.7, 2.1, 4.3, warm("b98448") if on else PANE, .06)
            else:
                w.panel(s, 0, step, 11.7, STONE, 0)
                pane(w, s, .2, 3.0, 5.0, DARK, .05)
                hood(w, s, .2, 3.0, 5.0, .32, TRIM, .07)
                for q in (-1, 1):
                    c = s + q * step / 4
                    pane(w, c, 6.75, 1.55, 4.3, DARK, .05, 1)
                    hood(w, c, 6.75, 1.55, 4.3, .24, TRIM, .07, 1)
                    if on:
                        pane(w, c, 7.6, .7, 2.2, warm("b98448"), .1)
        for i in range(BAYS + 1):
            s = i * step
            w.box(s, 0, .95, 1.15, 5.6, STONE, .2, TRIM)
            if m.detail:
                w.box(s, 5.6, 1.05, 1.25, .28, TRIM, .2)
            w.box(s, 5.6, .75, .75, 5.9, STONE, .1, TRIM)
            if m.detail:
                w.box(s, 11.4, .9, .9, .3, TRIM, .1)
        w.box(w.length / 2, 5.95, w.length, .3, .28, TRIM)
        w.box(w.length / 2, 11.7, w.length, .55, .3, TRIM)
        ends = [(side * AISLE, ARCADE), (side * AISLE, BACK)]
        balustrade(m, *(ends if side > 0 else ends[::-1]), 12.0, .95, .8)
        mid = side * (NAVE + AISLE) / 2
        length = BACK - ARCADE
        m.box(mid, (BACK + ARCADE) / 2, 5.95, AISLE - NAVE - .1, length - .1, .25, FLOOR)
        m.box(mid, (BACK + ARCADE) / 2, 11.5, AISLE - NAVE - .1, length - .1, .35, "a99f8d")
        m.box(mid, (BACK + ARCADE) / 2, 0, AISLE - NAVE, length, .2, FLOOR)
        # South end, open on both levels
        ends = [(side * AISLE, BACK), (side * NAVE, BACK)]
        e = m.wall(*(ends if side > 0 else ends[::-1]))
        c = e.length / 2
        for z0, z1, z, h in ((0, 6.2, .2, 4.8), (6.2, 13.0, 6.9, 4.4)):
            if m.detail:
                pierced(e, 0, e.length, z0, z1, c, z, 1.8, h, STONE)
            else:
                e.panel(c, z0, e.length, z1 - z0, STONE, 0)
                pane(e, c, z, 1.8, h, DARK, .05)
            hood(e, c, z, 1.8, h, .26, TRIM, .07)
        e.box(c, 6.0, e.length, .3, .25, TRIM)
        e.box(c, 12.95, e.length, .6, .3, TRIM, -.15)
        # Heavy corner buttress with its group of pinnacles
        cx = side * (AISLE - .05)
        m.box(cx, BACK - .15, 0, 1.7, 1.7, 6.2, STONE)
        m.box(cx, BACK - .15, 6.2, 1.8, 1.8, .3, TRIM)
        m.box(cx, BACK - .15, 6.5, 1.35, 1.35, 6.4, STONE)
        m.box(cx, BACK - .15, 12.9, 1.6, 1.6, .35, TRIM)
        for u in (-.42, .42):
            for v in (-.42, .42):
                pinnacle(m, cx + u, BACK - .15 + v, 13.25, .26, 1.7)


def stair(m, x, y):
    r = 2.7
    ring = [(x + r * cos(pi / 8 + i * pi / 4), y + r * sin(pi / 8 + i * pi / 4)) for i in range(8)]
    m.prism(ring, 0, 12.3, STONE, cap="a99f8d")
    for z in (5.9, 12.3):
        m.prism([(x + (a - x) * 1.08, y + (b - y) * 1.08) for a, b in ring], z, z + .3, TRIM, bottom=m.detail)
    outward = 1 if x > 0 else -1
    for i, (a, b) in enumerate(zip(ring, ring[1:] + ring[:1])):
        w = m.wall(a, b)
        c = w.length / 2
        nx = w.xy(c, 1)[0] - w.xy(c)[0]
        balustrade(m, a, b, 12.6, 1.05, .6)
        if nx * outward < -.8:
            continue
        if not m.detail:
            for z, h in ((1.6, 3.6), (6.9, 4.6)):
                pane(w, c, z, 1.6, h, TRIM, .05, 1)
                for s in (c - .42, c + .42):
                    pane(w, s, z, .62, h - .3, DARK, .1, 1)
            continue
        for s in (c - .47, c + .47):
            for z, h in ((1.6, 3.6), (6.9, 4.6)):
                pane(w, s, z, .66, h, DARK, .05)
                hood(w, s, z, .66, h, .17, TRIM, .1, 2)
        if m.detail:
            for z, h in ((1.6, 3.0), (6.9, 3.9)):
                for s in (0, c):
                    m.column(*w.xy(s, .08), z, .12, h, "8f8778", 5, cap=False)
                    m.box(*w.xy(s, .08), z + h, .36, .36, .2, TRIM, w.angle)


def apse(m):
    r, cy, n = 6.65, 18.65, 7
    bay = pi / n
    half = .93 / r
    ring = [(r, BACK)]
    for i in range(n):
        mid = (i + .5) * bay
        ring += [(r * cos(t), cy + r * sin(t)) for t in (i * bay, mid - half, mid + half)]
    ring += [(-r, cy), (-r, BACK)]
    m.prism(ring, 0, 16.2, STONE, cap="a99f8d")

    def swollen(z, out, h, tint=TRIM):
        if not m.detail and h < .28:
            return
        big = [(x * (r + out) / r, BACK if y == BACK else cy + (y - cy) * (r + out) / r) for x, y in ring]
        m.prism(big, z, z + h, tint, cap=None if m.detail or z == 0 or h > .4 else False)
        if m.detail:         # soffit
            for a, b, c, d in zip(big, big[1:], ring[1:], ring):
                m.quad((*b, z), (*a, z), (*d, z), (*c, z), tint)

    for z, out, h in ((0, .28, .8), (6.1, .2, .3), (12.75, .16, .25), (15.55, .38, .45)):
        swollen(z, out, h, STONE if z == 0 else TRIM)
    # Parapet runs all round the flat roof
    for a, b in zip(ring[1:-2], ring[2:-1]):
        balustrade(m, a, b, 16.2, 1.25, .5)

    def tangent(t, width=2.0):
        rr = r * cos(half)
        x, y = rr * cos(t), cy + rr * sin(t)
        u, v = -sin(t) * width / 2, cos(t) * width / 2
        return m.wall((x - u, y - v), (x + u, y + v))

    for i in range(n):
        w = tangent((i + .5) * bay)
        light = i in (1, 4)
        if m.detail:
            pane(w, 1, 6.75, 1.66, 4.75, TRIM, .06)
        pane(w, 1, 6.95, 1.22, 4.25, warm("bb8b58") if light else PANE, .11)
        hood(w, 1, 6.75, 1.66, 4.75, .42, TRIM, .17)
        for s in (.45, 1.55):          # paired blind arches at the ground
            pane(w, s, .85, .78, 3.5, "a5824f", .05)
            hood(w, s, .85, .78, 3.5, .24, TRIM, .12, 2 if m.detail else 1)
        for s in (.55, 1.45):          # upper gallery
            pane(w, s, 13.15, .52, 1.75, DARK, .06, 2 if m.detail else 1)
            if m.detail:
                hood(w, s, 13.15, .52, 1.75, .13, TRIM, .11, 2)
        if m.detail:
            w.box(1, 6.95, .07, .06, 3.6, TRIM, .12)
            w.box(1, 9.0, 1.2, .06, .08, TRIM, .12)
            for s in (0.0, 1.0, 2.0):
                m.column(*w.xy(s, .12), .85, .1, 2.7, "8f8778", 5, cap=False)
                m.box(*w.xy(s, .12), 3.55, .32, .32, .22, TRIM, w.angle)
            for j in range(4):         # corbels below the cornice
                w.box(.25 + .5 * j, 15.15, .2, .3, .4, TRIM, .1)
    for i in range(n + 1):
        w = tangent(i * bay)
        w.box(1, .8, .62, .5, 3.7, STONE, .02)
        if m.detail:
            w.box(1, 4.5, .7, .55, .45, TRIM, .02)
        if m.detail:
            w.box(1, 6.4, .55, .4, 3.4, STONE, .04)
            w.box(1, 9.8, .75, .52, .35, TRIM, .04)
        if 0 < i < n:
            pane(w, 1, 13.15, .52, 1.75, DARK, .12, 2 if m.detail else 1)
            if m.detail:
                hood(w, 1, 13.15, .52, 1.75, .13, TRIM, .17, 2)
    for x in (-4.2, 0, 4.2):
        m.light(x, 26 - abs(x) * .42, .5, 3.4, "ffc987")


def skip_undersides(m):
    """Drop unseen undersides of boxes in the distant mesh."""
    box = m.box
    m.box = lambda *a, **k: box(*a, **{**k, "bottom": False})


def build(m):
    if not m.detail:
        skip_undersides(m)
    nave(m)
    facade(m)
    for x in (-6.5, 6.5):
        turret(m, x, FRONT + .95)
        turret(m, x, BACK - .95)
        stair(m, x * 1.355, -13.6)
    porch(m)
    aisles(m)
    apse(m)
