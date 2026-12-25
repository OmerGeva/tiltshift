"""Boston Convention and Exhibition Center, 415 Summer Street.

A single arched roof runs the length of the hall and sails out over Summer
Street on raking steel columns. Lower wings mirror each other on both sides.
Local X follows the hall toward Summer Street. Z=0 is the entrance plaza,
10.4 m above the NAVD88 datum. City survey and USGS lidar set the masses.
"""
import numpy as np
from art import ashlar, floodlit, glass, metal, warm

HALF = 47.7          # half width of the main roof
FACE = 172           # lobby wall, under the canopy
FOOT = -8.0          # walls continue below the raised plaza to the lower ground
MODULES = (-105, 13.5)
TOWERS = (-123.5, -87, -5, 32, 114)
HOUSES = {1: (-174, -155.7, -137.4, -73.5, -55.2, -36.8, -18.6, 45.5, 63.7, 81.9, 100.2),
          -1: (-192, -173.8, -155.4, -137.2, -91.5, -73.3, -55, -36.6, -18.2,
               27.6, 45.7, 64, 82.3, 100.5)}

# Tight around the hall, its canopy and both wings. The hotel to the
# southeast shares the survey record, so its volumes stay outside.
MASK = [(-233, -114.5), (141, -114.5), (141, -58), (242, -58),
        (242, 58), (141, 58), (141, 113.5), (-233, 113.5)]

PLACE = dict(name="Boston Convention and Exhibition Center",
             at=[-71.04614549, 42.34574061], angle=48.9, group="attraction", order=40,
             view=[95, 0, 8, 16.75, 58, -172], anchor=[150, 0, 29],
             replace=[MASK], detail=150)

ROOF = "c6cbce"
RIM = "bcc2c5"
SOFFIT = floodlit("bcc3c6")
WHITE = "bfbdb8"
PANEL = "bfc3c3"
STONE = ashlar("c2b49b")
BASE = "b5b2aa"
GLASS = glass("4c6878")
DEEP = glass("38505f")
LAMP = warm("566b76")
MULLION = "dfe3e3"
STEEL = metal("aeb6ba")
JOINT = "8f989e"
LOUVER = "8f979a"


def crest(x):
    return float(np.interp(x, [-230.5, -204, -148, -92, -36, 20, 76, 132, 188, 240],
                           [18.8, 19.8, 21.6, 23.3, 24.7, 25.8, 26.7, 27.2, 27.6, 27.7]))


def top(x, y):
    rise = float(np.interp(x, [-230, -200, 0, 150, 225], [4, 4.2, 5.7, 6.3, 6.7]))
    return crest(x) - rise * (y / HALF) ** 2


def rim(y):
    """The rounded north edge over the street."""
    return 240 - 15 * (y / HALF) ** 2


def under(x, y):
    """The belly of the canopy. It deepens away from its knife edge."""
    t = max(0, min(1, min(HALF - abs(y), rim(y) - x) / 27))
    return top(x, y) - .8 - 4.6 * t * (2 - t) * .95


def occupied(*key):
    n = 17
    for k in key:
        n = (n * 131 + int(k) * 37 + 11) % 10007
    return n % 100


def block(m, x0, x1, y0, y1, z, h, side, roof=WHITE):
    m.box((x0 + x1) / 2, (y0 + y1) / 2, z, x1 - x0, abs(y1 - y0), h - z, side,
          top=roof, bottom=False)


def face(m, x0, x1, y, side):
    """An elevation facing local +Y or -Y."""
    return m.wall((x1, y), (x0, y)) if side > 0 else m.wall((x0, y), (x1, y))


def ribbon(m, w, a, b, z, h, key, pane=3.05, share=15, tint=GLASS):
    """A strip window. The same few rooms are lit at every distance."""
    n = max(1, round((b - a) / pane))
    step = (b - a) / n
    w.panel((a + b) / 2, z, b - a, h, tint, .05)
    for i in range(n):
        if occupied(key, i) < share:
            w.panel(a + (i + .5) * step, z + .12, step - .3, h - .24, LAMP, .1)
        if m.detail and i:
            w.panel(a + i * step, z, .16, h, MULLION, .15)


def parapet(m, x0, x1, y0, y1, z, h, tint=WHITE, t=.5):
    lo, hi = min(y0, y1), max(y0, y1)
    for y in (lo + t / 2, hi - t / 2):
        m.box((x0 + x1) / 2, y, z, x1 - x0, t, h, tint, bottom=False)
    for x in (x0 + t / 2, x1 - t / 2):
        m.box(x, (lo + hi) / 2, z, t, hi - lo - 2 * t, h, tint, bottom=False)


def roof(m):
    ys = np.linspace(-HALF, HALF, 17 if m.detail else 11)
    xs = [-230.5, -148, -92, -36, 20, 76, 132, FACE]
    tail = (.35, .7, 1)

    def line(y):
        return xs + [FACE + (rim(y) - FACE) * t for t in tail]

    for a, b in zip(ys, ys[1:]):
        p, q = line(a), line(b)
        for i in range(len(p) - 1):
            m.quad((p[i], a, top(p[i], a)), (p[i + 1], a, top(p[i + 1], a)),
                   (q[i + 1], b, top(q[i + 1], b)), (q[i], b, top(q[i], b)), ROOF)
        # South and street edges.
        x, u = p[0], p[-1]
        v = q[-1]
        m.quad((x, b, top(x, b) - .9), (x, a, top(x, a) - .9), (x, a, top(x, a)), (x, b, top(x, b)), RIM)
        m.quad((u, a, top(u, a) - .95), (v, b, top(v, b) - .95), (v, b, top(v, b)), (u, a, top(u, a)), RIM)
    for s in (-1, 1):
        y = s * HALF
        p = line(y)
        for u, v in zip(p, p[1:]):
            if s > 0:
                u, v = v, u
            m.quad((u, y, top(u, y) - .95), (v, y, top(v, y) - .95), (v, y, top(v, y)), (u, y, top(u, y)), RIM)
        # Narrow underside of the eave beside the hall.
        for u, v in zip(xs, xs[1:]):
            e, i = [(k, y, top(k, y) - .85) for k in (u, v)], [(k, s * 46.2, top(k, y) - .85) for k in (u, v)]
            m.quad(*((e[0], i[0], i[1], e[1]) if s < 0 else (e[0], e[1], i[1], i[0])), RIM)

    steps = (0, .25, .5, .72, .88, 1) if m.detail else (0, .4, .75, 1)
    for a, b in zip(ys, ys[1:]):
        for t, k in zip(steps, steps[1:]):
            pts = []
            for y, f in ((a, t), (b, t), (b, k), (a, k)):
                x = FACE - 4 + (rim(y) - FACE + 4) * f
                pts.append((x, y, under(x, y)))
            m.quad(*pts, SOFFIT)

    # Expansion joints line up with the repeated wing modules.
    for x in (*MODULES, 132):
        for a, b in zip(ys, ys[1:]):
            m.quad((x - .45, a, top(x, a) + .16), (x + .45, a, top(x, a) + .16),
                   (x + .45, b, top(x, b) + .16), (x - .45, b, top(x, b) + .16), JOINT)
    if m.detail:
        for x in (-192, -137, -75, -18, 43, 101, 157):
            for y in (-12, 12):
                m.box(x, y, top(x, y) - .3, 4.2, 1.5, 1.25, "a9b1b5", bottom=False)


def hall(m):
    xs = [-229.3, -148, -92, -36, 20, 76, 132, FACE]
    for s in (-1, 1):
        for j, (u, v) in enumerate(zip(xs, xs[1:])):
            w = face(m, u, v, s * 46.2, s)
            left, right = (u, v) if s < 0 else (v, u)

            def strip(a, b, za, zb, tint, out):
                hs = [top(left + (right - left) * k / w.length, HALF) - .85 for k in (a, b)]
                lo = [za if za is not None else hs[i] - 3.5 for i in (0, 1)]
                hi = [hs[i] - zb for i in (0, 1)]
                m.quad(w.pt(a, lo[0], out), w.pt(b, lo[1], out), w.pt(b, hi[1], out), w.pt(a, hi[0], out), tint)
            strip(0, w.length, FOOT if u < -221 else 6, 0, PANEL, 0)
            # Clerestory glazing sits in the shadow of the eave.
            n = round(w.length / 6.1)
            strip(0, w.length, None, .45, DEEP, .06)
            for i in range(n):
                a = i * w.length / n
                if occupied(j, s + 3, i) < 14:
                    strip(a + .15, a + w.length / n - .15, None, .55, LAMP, .11)
                if m.detail and i:
                    strip(a - .1, a + .1, None, .45, MULLION, .15)

    # South wall, down to the lower road.
    ys = np.linspace(-46.2, 46.2, 13)
    x = -229.3
    for i, (a, b) in enumerate(zip(ys, ys[1:])):
        m.quad((x, b, FOOT), (x, a, FOOT), (x, a, top(x, a) - .8), (x, b, top(x, b) - .8), PANEL)
        if 0 < i < 11:
            m.quad((x - .06, b - .15, 9.2), (x - .06, a + .15, 9.2),
                   (x - .06, a + .15, top(x, a) - 1.7), (x - .06, b - .15, top(x, b) - 1.7),
                   LAMP if i in (4, 9) else DEEP)
    w = m.wall((x, 46.2), (x, -46.2))
    if m.detail:
        for z in (0, 4.4, 8.6):
            w.panel(w.length / 2, z, w.length, .2, "b3babd", .07)
        for i in range(10):
            w.panel(8 + i * 8.5, -4.6, 4.6, 4.1, "89979d", .2)


def entrance(m):
    # Tall lobby glazing, well back beneath the ballroom.
    w = m.wall((FACE, -46.2), (FACE, 46.2))
    w.panel(w.length / 2, FOOT, w.length, 18.2, DEEP, 0)
    n = 20
    for i in range(n):
        s = (i + .5) * w.length / n
        for k, z in enumerate((-2.2, 4)):
            if occupied(i, k, 5) < 38:
                w.panel(s, z, w.length / n - .35, 5.6, LAMP, .07)
        if m.detail and i:
            w.panel(i * w.length / n, -2.5, .17, 12.4, MULLION, .12)
    if m.detail:
        w.panel(w.length / 2, 3.55, w.length, .32, MULLION, .13)

    # The ballroom floor is a deep plate held above the forecourt.
    m.box(184, 0, 9.4, 27, 88, 1.25, PANEL)
    for a, b, bays, key in (((172, -41), (194.5, -41), 5, 1), ((194.5, -41), (194.5, 41), 18, 2),
                            ((194.5, 41), (172, 41), 5, 3)):
        w = m.wall(a, b)
        for i in range(bays):
            p, q = i * w.length / bays, (i + 1) * w.length / bays
            zs = [under(*w.xy(k)) + .08 for k in (p, q)]
            m.quad(w.pt(p, 10.6), w.pt(q, 10.6), w.pt(q, zs[1]), w.pt(p, zs[0]), GLASS)
            if occupied(key, i, 9) < 34:
                w.panel((p + q) / 2, 10.9, q - p - .4, 3.1, LAMP, .08)
            if m.detail:
                m.quad(w.pt(p - .09, 10.6, .12), w.pt(p + .09, 10.6, .12),
                       w.pt(p + .09, zs[0], .12), w.pt(p - .09, zs[0], .12), MULLION)
        if m.detail:
            for z in (14.2, 17.4):
                w.panel(w.length / 2, z, w.length, .15, MULLION, .14)

    # A framed bay leans out from the ballroom toward the street.
    lo, hi = 10.5, 15.7
    y = 25.5
    base, lip = 203.5, 207
    m.quad((194, -y, lo), (194, y, lo), (base, y, lo), (base, -y, lo), PANEL)
    m.quad((194, -y, hi), (lip, -y, hi), (lip, y, hi), (194, y, hi), PANEL)
    m.quad((194, -y, lo), (base, -y, lo), (lip, -y, hi), (194, -y, hi), PANEL)
    m.quad((base, y, lo), (194, y, lo), (194, y, hi), (lip, y, hi), PANEL)
    m.quad((base, -y, lo), (base, y, lo), (lip, y, hi), (lip, -y, hi), PANEL)

    def lean(a, b, c, d, tint, out):
        def p(v, t):
            return (base + (lip - base) * t + out, v, lo + (hi - lo) * t)
        m.quad(p(a, c), p(b, c), p(b, d), p(a, d), tint)
    lean(-y + .9, y - .9, .16, .86, GLASS, .07)
    for i in range(16):
        a = -y + .9 + i * (2 * y - 1.8) / 16
        if occupied(i, 71) < 30:
            lean(a + .15, a + 2.95, .19, .83, LAMP, .14)
        if m.detail and i:
            lean(a - .08, a + .08, .16, .86, MULLION, .2)

    # Raking V columns. Pairs meet at low round plinths.
    for s in (-1, 1):
        for foot, heads, r in (((199, 40), ((184, 45.4), (213, 38.5)), .95),
                               ((200, 23), ((195, 31), (196, 16)), .72),
                               ((200, 7.6), ((196, 13.5), (196, 2)), .72),
                               ((183, 37), ((178, 42), (190, 42)), .72),
                               ((183, 15), ((178, 21), (188, 9)), .72)):
            fx, fy = foot
            tall = r > .8
            if not (tall or m.detail or fx == 200):
                continue
            for hx, hy in heads:
                z = under(hx, hy) + .3 if tall else 9.6
                m.beam((fx, s * fy, -3), (hx, s * hy, z), r, STEEL, 8 if m.detail else 5, r * .82)
            m.column(fx, s * fy, -4.5, 2.1, 2.7, BASE, 12 if m.detail else 6)
        m.light(199, s * 31, 1.5, 13, "ffe0b4")
    m.light(190, 0, 1.5, 13, "ffd8a2")


def wing(m, s):
    def b(x0, x1, y0, y1, h, side=PANEL, z=FOOT, roof=WHITE):
        block(m, x0, x1, s * y0, s * y1, z, h, side, roof)

    # Plant yard beside the hall, then the three-storey meeting room block.
    b(-221, 119, 46, 73, 6.9)
    b(-221, -147, 73, 106.4, 7.5)
    b(-147, 137, 72, 106.4, 15.1)
    b(119, 137, 46, 72, 15.5)
    b(119, FACE, 46, 55.5, 17.5, STONE)
    for x0, x1 in ((-78, -14), (41, 105)):
        b(x0, x1, 72.4, 102, 17.1, z=15)
        if m.detail:
            parapet(m, x0, x1, s * 72.4, s * 102, 17.1, .75)
    if m.detail:
        parapet(m, -147, 137, s * 72, s * 106.4, 15.1, .5)
        parapet(m, -221, -147.1, s * 73.2, s * 106.4, 7.5, .5)
    for i, x in enumerate(HOUSES[s]):
        b(x - 6.4, x + 6.4, 54.3, 70.8, 11.9, z=6.8)
        if m.detail:
            w = face(m, x - 6.4, x + 6.4, s * 70.8, s)
            w.panel(6.4, 7.6, 10.2, 3.2, LOUVER, .06)
            for q in (x - 3.2, x + 3.2):
                m.box(q, s * 62.5, 11.9, 2.7, 5.8, .7, "b4b6b4", bottom=False)
            for q in (62.2, 66.2):
                e = m.wall((x + 6.4, q * s - 1.7), (x + 6.4, q * s + 1.7))
                e.panel(1.7, 7.8, 2.8, 2.7, LOUVER, .06)
    for x in MODULES:
        m.box(x, s * 88.5, 15.05, 9.6, 15.6, 1.05, metal("cfd5d6"), top=glass("7598a2"), bottom=False)
        if m.detail:
            for k in range(1, 5):
                m.box(x, s * (80.7 + k * 3.12), 16.1, 9.6, .22, .12, MULLION, bottom=False)
            for q in (-1.6, 1.6):
                m.box(x + q, s * 88.5, 16.1, .22, 15.6, .14, MULLION, bottom=False)

    # Long outer elevation. Stone stair towers mark the module ends.
    y = 106.4
    for x in TOWERS:
        b(x - 5.2, x + 5.2, y - 1, 111, 18.2, STONE)
        w = face(m, x - 5.2, x + 5.2, s * 111, s)
        w.panel(5.2, 1, 1.5, 15.4, DEEP, .06)
        if m.detail:
            for z in (5.4, 10.4):
                w.panel(5.2, z, 1.5, .5, STONE, .1)
            m.box(x, s * 108.2, 18.2, 10.8, 5.9, .35, "cbbfa8")
    bays = [(-81.8, -10.2), (37.2, 108.8)]
    for k, (u, v) in enumerate(bays):
        b(u, v, y - .5, 108.6, 12.9)
        w = face(m, u, v, s * 108.6, s)
        for level, (z, h) in enumerate(((.6, 3.3), (5.6, 2.6), (9.6, 2.5))):
            ribbon(m, w, 1.4, w.length - 1.4, z, h, 100 * (s + 2) + 10 * k + level,
                   share=22 if level == 0 else 14)
        w.panel(w.length / 2, FOOT, w.length, 8, BASE, .06)
        w = face(m, u, v, s * y, s)
        w.panel(w.length / 2, 13.2, w.length - 2, 1.25, DEEP, .06)
    for k, x in enumerate(MODULES):
        u, v = x - 13.2, x + 13.2
        if k:
            v = 26.7
        u += .1
        b(u, v, y - .5, 109.2, 12.9, GLASS)
        w = face(m, u, v, s * 109.2, s)
        w.panel(w.length / 2, FOOT, w.length, 8, BASE, .06)
        for level, z in enumerate((.3, 4.7, 9)):
            ribbon(m, w, .5, w.length - .5, z, 3.7, 700 * (s + 2) + 10 * k + level, 2.6, 24)
            if level:
                w.panel(w.length / 2, z - .7, w.length, .65, PANEL, .13)
        m.box((u + v) / 2, s * 111, 3.9, v - u - 2, 3.6, .35, RIM)
        if m.detail:
            m.light(x, s * 111.5, 3.4, 9, "ffcf96")
    # North pavilion and the lower south block.
    for u, v, zs, key in ((119.4, 136.6, (1, 5.7, 10.4), 31), (-146.6, -128.9, (1, 5.7, 10.4), 32),
                          (-219, -198, (1,), 33)):
        w = face(m, u, v, s * y, s)
        for level, z in enumerate(zs):
            ribbon(m, w, .8, w.length - .8, z, 2.7, key * 10 + s + level * 5)
        w.panel(w.length / 2, FOOT, w.length, 7.9, BASE, .06)
    b(-197, -133, y - .5, 109.6, 9.2)
    w = face(m, -197, -133, s * 109.6, s)
    ribbon(m, w, 1.5, w.length - 1.5, 1, 2.8, 340 + s)
    ribbon(m, w, 1.5, w.length - 1.5, 5.5, 2.2, 350 + s)
    w.panel(w.length / 2, FOOT, w.length, 7.9, BASE, .06)

    # Street and south ends.
    ends = [(m.wall((137, 56), (137, y)) if s > 0 else m.wall((137, -y), (137, -56)), (1, 5.7, 10.4), 41),
            (m.wall((-221, y), (-221, 47)) if s > 0 else m.wall((-221, -47), (-221, -y)), (1.5,), 42)]
    for w, zs, key in ends:
        for level, z in enumerate(zs):
            ribbon(m, w, 2, w.length - 2, z, 2.9, key * 10 + s + level * 5, share=18)
        w.panel(w.length / 2, FOOT, w.length, 7.9, BASE, .06)
    w = m.wall((-147, s * 73 + (33.4 if s > 0 else 0)), (-147, s * 73 - (0 if s > 0 else 33.4)))
    ribbon(m, w, 2, w.length - 2, 9.6, 2.6, 430 + s)
    # Portal towers beside the canopy. The banner is deliberately blank.
    w = m.wall((FACE, 46), (FACE, 55.5)) if s > 0 else m.wall((FACE, -55.5), (FACE, -46))
    w.panel(4.75, 1.5, 1.9, 9.5, "9a3a34", .16)
    w = face(m, 137.3, FACE, s * 55.5, s)
    w.panel(w.length / 2, 1, w.length - 7, 5, DEEP, .06)
    if m.detail:
        for z in (2.5, 7.5, 12.5):
            w.panel(w.length / 2, z, w.length, .11, "aa9f8b", .1)


def build(m):
    roof(m)
    hall(m)
    entrance(m)
    for side in (-1, 1):
        wing(m, side)
