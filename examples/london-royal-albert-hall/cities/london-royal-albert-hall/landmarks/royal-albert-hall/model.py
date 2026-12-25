"""Royal Albert Hall, Kensington Gore, London. Opened 1871.

An ellipse with its long axis close to north-south and a porch on each axis.
+Y is the Kensington Gore front. Bays are spaced evenly along the curve
between porches. Offsets named `d` are metres outward from the main wall.
"""
from math import cos, hypot, pi, sin, tau

from art import (ashlar, brass, brick, glass, metal, standing_seam, warm,
                 washed)

A, B = 36.27, 41.45                # half of the published 238 by 272 ft
EAVE = 3.2                         # canopy edge, near the surveyed outline
# Half width and outer face of each porch, east, north, west and south.
PORCH = [(7.1, 45.3, -.1), (7.4, 49.7, 0), (7.0, 45.0, 0), (7.9, 51.3, -.45)]


def rim(t, d=0):
    x, y = B * cos(t), A * sin(t)
    k = d / hypot(x, y)
    return (A * cos(t) + x * k, B * sin(t) + y * k)


def outline(d):
    """The site outline, an ellipse joined to four porches."""
    ring = []
    for i, (w, v, off) in enumerate(PORCH):
        c, s = ((1, 0), (0, 1), (-1, 0), (0, -1))[i]
        for r, l in ((None, -w - d), (v + d, -w - d), (v + d, w + d), (None, w + d)):
            if r is None:
                p, q = (A, B) if i % 2 == 0 else (B, A)
                r = (p + EAVE + d) * (1 - (l / (q + EAVE + d)) ** 2) ** .5
            l += off
            ring.append((round(r * c - l * s, 2), round(r * s + l * c, 2)))
        for j in range(1, 6):
            t = (i + .2 + .6 * j / 6) * pi / 2
            x, y = rim(t, EAVE + d)
            ring.append((round(x, 2), round(y, 2)))
    return ring


PLACE = dict(
    name="Royal Albert Hall",
    at=[-0.17741355, 51.50101829],
    angle=7,
    group="attraction",
    view=[0, 3, 15, 17.75, 60, 150],
    detail=150,
    replace=[outline(.1)],
    lot=dict(ground=outline(.6), surface="plaza"),
)

RED = brick("a8483a")
DEEP = brick("96402f")
BUFF = ashlar("dcbd8a")
TRIM = ashlar("e6cb9a")
GLOW = washed("e2b570")            # cornices caught by the amber floodlights
SHADE = "bd9a68"
CHOC = "6b4a42"
FIGURE = "c9ad80"
DECK = "8f8d88"
LEAD = "a9aca9"
RIB = "e9e8df"
GLAZE = [metal("7f8d90"), metal("9aa7a7")]
PANE = glass("33434d")
LAMP = warm("33434d")
IRON = metal("2b3034")
CANOPY = standing_seam("3a4045")
GOLD = brass("dcae48")

BAYS = 11


def stations():
    """Angles of the bay edges. Eleven equal bays between each pair of porches."""
    lo, hi = .182, pi / 2 - .215
    n = 400
    run = [0]
    for i in range(n):
        t = lo + (hi - lo) * (i + .5) / n
        run.append(run[-1] + hypot(A * sin(t), B * cos(t)))
    cut = []
    for j in range(BAYS + 1):
        goal = run[-1] * j / BAYS
        i = min(range(n + 1), key=lambda k: abs(run[k] - goal))
        cut.append(lo + (hi - lo) * i / n)
    out = []
    for q in range(4):
        part = cut if q % 2 == 0 else [pi / 2 - t for t in cut[::-1]]
        out += [(q * pi / 2 + t, i < BAYS) for i, t in enumerate(part)]
        # Two extra points carry the curve behind the next porch.
        a, b = q * pi / 2 + part[-1], (q + 1) * pi / 2 + (pi / 2 - cut[-1] if q % 2 == 0 else cut[0])
        out += [(a + (b - a) * f, False) for f in (1 / 3, 2 / 3)]
    return out


STOPS = stations()


def loop(d):
    return [rim(t, d) for t, _ in STOPS]


def sweep(m, profile):
    """Turn a wall section around the hall. Each step is (d, z, paint above)."""
    for (d, z, paint), (e, h, _) in zip(profile, profile[1:]):
        m.sides(loop(d), z, loop(e), h, paint)


def slab(m, w, s, z, wide, high, out, paint, back=0, top=True):
    """A raised block without hidden faces."""
    a, b = s - wide / 2, s + wide / 2
    if not m.detail:
        w.panel(s, z, wide, high, paint, out)
        return
    # The caller leaves out tops that a cornice or arch hides.
    p = [w.pt(a, z, back), w.pt(a, z, out), w.pt(b, z, out), w.pt(b, z, back)]
    q = [w.pt(a, z + high, back), w.pt(a, z + high, out), w.pt(b, z + high, out), w.pt(b, z + high, back)]
    for i in range(3):
        m.quad(p[i], p[i + 1], q[i + 1], q[i], paint)
    if top:
        m.quad(q[0], q[1], q[2], q[3], paint)


def hood(m, w, s, z, r, wide, out, paint, n):
    """A raised semicircular band with its centre at height z."""
    def at(i, k, o):
        return w.pt(s + k * cos(pi * i / n), z + k * sin(pi * i / n), o)
    for i in range(n):
        m.quad(at(i, r, out), at(i, r + wide, out), at(i + 1, r + wide, out), at(i + 1, r, out), paint)
        if m.detail:
            m.quad(at(i, r, 0), at(i, r, out), at(i + 1, r, out), at(i + 1, r, 0), SHADE)


def occupied(i, floor):
    return (i * 37 + floor * 23 + i * i * 5) % 11 < 4


def bay(m, i, a, b):
    w = m.wall(rim(a), rim(b))
    c = w.length / 2
    # First floor, square windows in broad terracotta frames.
    low = LAMP if occupied(i, 0) else PANE
    if m.detail:
        for side in (-1, 1):
            slab(m, w, c + side * 1.0, 5.1, .42, 3.65, .2, BUFF, top=False)
        slab(m, w, c, 8.35, 2.42, .5, .24, BUFF)
        slab(m, w, c, 8.75, .38, .55, .34, TRIM)
        w.panel(c, 7.55, 1.6, .08, IRON, .07)
    else:
        w.panel(c, 5.1, 2.3, 3.7, BUFF, .1)
    w.panel(c, 5.1, 1.6, 3.25, low, .045 if m.detail else .2)
    # Second floor, round-headed windows between pilasters.
    high = LAMP if occupied(i, 1) else PANE
    n = 6 if m.detail else 4
    spring = 14.75
    if m.detail:
        for side in (-1, 1):
            slab(m, w, c + side * .98, 11.4, .4, spring - 11.4, .22, BUFF, top=False)
    else:
        w.arch(c, 11.4, 2.36, spring + 1.18 - 11.4, BUFF, .1, n)
    if m.detail:
        hood(m, w, c, spring, .78, .4, .22, BUFF, n)
    w.arch(c, 11.4, 1.56, spring + .78 - 11.4, high, .045 if m.detail else .2, n)
    slab(m, w, 0, 11.4, .72, 5.2, .34, BUFF, top=False)
    if m.detail:
        w.panel(c, 14.7, 1.56, .08, IRON, .07)
        slab(m, w, c, 15.5, .3, .75, .32, TRIM)
        slab(m, w, 0, 16.0, .92, .5, .44, TRIM)
        slab(m, w, 0, 17.0, .4, .62, 1.0, SHADE, top=False)
    # Balcony piers and balusters.
    e = m.wall(rim(a, 1.12), rim(b, 1.12))
    if m.detail:
        slab(m, e, 0, 18.1, .6, 1.16, .1, TRIM, back=-.22)
        for j in range(6):
            s = e.length * (j + 1) / 7
            m.quad(e.pt(s - .11, 18.3), e.pt(s + .11, 18.3), e.pt(s + .11, 18.95), e.pt(s - .11, 18.95), BUFF)
    if i % 3 == 1:
        slab(m, w, c, 18.9, 1.35, 1.75, .14, BUFF)
        w.panel(c, 19.1, .8, 1.25, PANE, .17 if m.detail else .24)
    # Ground floor under the canopy.
    g = m.wall(rim(a, .2), rim(b, .2))
    door = i % 2 == 0
    if m.detail or i % 4 == 0:
        g.panel(c, .15 if door else 1.7, 1.5 if door else .9, 2.6 if door else 1.0,
                LAMP if i % 4 == 0 else PANE, .06)
    if m.detail:
        slab(m, g, 0, 1.0, .5, 2.5, .16, BUFF, top=False)
        o = m.wall(rim(a, EAVE), rim(b, EAVE))
        m.wire(g.pt(0, 2.3), o.pt(0, 3.4), .05, "c9c9c4")
    # The canopy itself.
    p, q = rim(a, .1), rim(b, .1)
    r, s = rim(a, EAVE), rim(b, EAVE)
    m.quad((*r, 3.55), (*s, 3.55), (*q, 4.35), (*p, 4.35), CANOPY)
    if m.detail:
        m.quad((*r, 3.27), (*s, 3.27), (*s, 3.55), (*r, 3.55), "8e3530")
        m.quad((*p, 4.1), (*q, 4.1), (*s, 3.27), (*r, 3.27), "4a4d4e")


def frieze(m, i, a, b):
    """Pale figures on a chocolate ground, as an abstract rhythm."""
    w = m.wall(rim(a, .1), rim(b, .1))
    s, j = .12, 0
    while s < w.length - .45:
        k = (i * 29 + j * 17 + i * j * 7) % 13
        wide = .34 + (k * 5 % 7) * .11
        h = (1.42, .82, 1.3, 1.5, .62, 1.22, 1.38)[(k + j) % 7]
        lean, neck = (k % 5 - 2) * .09, .12 + (k % 3) * .07
        m.quad(w.pt(s, 21.27, .03), w.pt(s + wide, 21.27, .03),
               w.pt(s + wide * (.5 + neck) + lean, 21.27 + h, .03), w.pt(s + wide * (.5 - neck) + lean, 21.27 + h, .03), FIGURE)
        c, z = s + wide / 2 + lean * 1.3, 21.24 + h
        m.quad(w.pt(c, z - .02, .03), w.pt(c + .13, z + .15, .03), w.pt(c, z + .32, .03), w.pt(c - .13, z + .15, .03), FIGURE)
        if k % 3 == 0:                          # an outstretched arm or a staff
            m.tri(w.pt(c, z - .4, .03), w.pt(c + .5, z - .02, .03), w.pt(c, z - .12, .03), FIGURE)
        s += wide + .05 + (k % 4) * .06
        j += 1
    if i % 4 == 0:
        w.panel(0, 21.2, .16, 2.0, TRIM, .04)


def body(m):
    if m.detail:
        sweep(m, [(.55, 0, BUFF), (.55, .9, BUFF), (.2, 1.1, BUFF), (.2, 4.25, BUFF), (.42, 4.4, TRIM),
                  (.42, 4.85, TRIM), (0, 5.0, RED), (0, 9.8, BUFF), (.14, 9.85, BUFF), (.14, 10.55, TRIM),
                  (.6, 10.8, GLOW), (.6, 11.1, TRIM), (.1, 11.3, TRIM), (0, 11.31, RED), (0, 16.5, BUFF),
                  (.16, 16.55, BUFF), (.16, 17.3, SHADE), (1.24, 17.6, GLOW), (1.24, 18.1, DECK),
                  (0, 18.12, RED), (0, 20.8, TRIM), (.2, 20.95, TRIM), (.2, 21.15, TRIM), (.1, 21.2, CHOC),
                  (.1, 23.2, TRIM), (.2, 23.25, BUFF), (.2, 23.85, SHADE), (.75, 24.2, TRIM),
                  (1.05, 24.4, TRIM), (1.05, 24.85, TRIM), (.8, 25.0, DECK), (-5.2, 24.7, DEEP),
                  (-5.2, 26.55, TRIM), (-5.08, 26.6, TRIM), (-5.08, 26.85, TRIM), (-5.2, 26.9, DEEP),
                  (-5.2, 28.9, TRIM), (-4.95, 29.0, TRIM), (-4.95, 29.3, SHADE), (-4.35, 29.6, GLOW),
                  (-4.35, 30.0, TRIM), (-4.7, 30.15, DECK), (-6.6, 30.0, DECK)])
        # Top rail and foot of the balcony balustrade.
        for z, h in ((18.1, .2), (18.95, .22)):
            m.sides(loop(1.2), z, loop(1.2), z + h, TRIM)
            m.sides(loop(1.2), z + h, loop(.94), z + h, TRIM)
            m.sides(loop(.94)[::-1], z, loop(.94)[::-1], z + h, SHADE)
    else:
        sweep(m, [(0, 0, BUFF), (0, 5.0, RED), (0, 9.8, BUFF), (.6, 11.0, TRIM), (0, 11.3, RED),
                  (0, 16.5, BUFF), (1.24, 17.6, TRIM), (1.24, 19.15, DECK), (0, 19.1, RED), (.1, 21.0, CHOC),
                  (.1, 23.2, TRIM), (1.05, 24.9, DECK), (-5.2, 24.7, DEEP), (-5.2, 28.9, GLOW),
                  (-4.35, 30.0, DECK), (-6.6, 30.0, DECK)])
    ends = STOPS[1:] + [(STOPS[0][0] + tau, False)]
    count = 0
    for i, ((a, face), (b, _)) in enumerate(zip(STOPS, ends)):
        if face:
            bay(m, count, a, b)
            count += 1
        if not m.detail:
            continue
        frieze(m, i, a, b)
        w = m.wall(rim(a, .2), rim(b, .2))
        for j in range(5):
            s = w.length * (j + .5) / 5
            m.quad(w.pt(s - .16, 23.86, .06), w.pt(s + .16, 23.86, .06),
                   w.pt(s + .16, 24.22, .62), w.pt(s - .16, 24.22, .62), TRIM)
        # Blind arches and downpipes on the setback drum.
        w = m.wall(rim(a, -5.2), rim(b, -5.2))
        c, r = w.length / 2, min(1.35, w.length * .36)
        for j in range(5):
            def at(k, g):
                return w.pt(c + g * cos(pi * k / 5), 25.2 + .78 * g * sin(pi * k / 5), .06)
            m.quad(at(j, r), at(j, r + .24), at(j + 1, r + .24), at(j + 1, r), TRIM)
        if i % 2:
            w.panel(0, 24.8, .16, 4.2, IRON, .16)
    # The last pilaster in each quarter closes the arcade.
    for q in range(4):
        a, b = STOPS[q * (BAYS + 3) + BAYS][0], STOPS[q * (BAYS + 3) + BAYS + 1][0]
        slab(m, m.wall(rim(a), rim(b)), .1, 11.4, .72, 5.2, .34, BUFF, top=False)


def dome(m):
    """Thirty principals. Lead panels outside, folded glazing within."""
    top, base, count = 39.4, 30.0, 30

    def at(i, f, lift=0):
        t = tau * i / count
        x, y = (4.4 + (30.2 - 4.4) * f) * cos(t), (5.3 + (35.4 - 5.3) * f) * sin(t)
        return (x, y, base + (top - base) * (1 - f ** 2.15) + lift)

    edge = .765
    cuts = [edge, .57, .37, .18, 0] if m.detail else [edge, .4, 0]
    skirt = [1, .885, edge] if m.detail else [1, edge]

    def fold(f):
        return .28 + 1.05 * f / edge

    for i in range(count):
        for f, g in zip(skirt, skirt[1:]):
            m.quad(at(i, f), at(i + 1, f), at(i + 1, g), at(i, g), LEAD)
            if m.detail:
                m.wire(at(i, f, .12), at(i, g, .12), .13, RIB)
                m.wire(at(i + .5, f, .06), at(i + .5, g, .06), .05, "8f9492")
        m.tri(at(i, edge), at(i + 1, edge), at(i + .5, edge, fold(edge)), RIB)
        for f, g in zip(cuts, cuts[1:]):
            for u, v, k in ((i, i + .5, 0), (i + .5, i + 1, 1)):
                p, q = (0, 1) if k == 0 else (1, 0)
                m.quad(at(u, f, p * fold(f)), at(v, f, q * fold(f)),
                       at(v, g, q * fold(g)), at(u, g, p * fold(g)), GLAZE[k])
            m.wire(at(i + .5, f, fold(f) + .05), at(i + .5, g, fold(g) + .05), .13, RIB)
        if m.detail:
            for u, v, p, q in ((i, i + .5, 0, 1), (i + .5, i + 1, 1, 0)):
                m.wire(at(u, edge, p * fold(edge) + .05), at(v, edge, q * fold(edge) + .05), .12, RIB)

    # Vented lantern, shallow cap and gilded finial.
    n = 30 if m.detail else 15

    def ring(r):
        return [(r * .85 * cos(tau * i / n), r * sin(tau * i / n)) for i in range(n)]
    if not m.detail:
        m.sides(ring(6), 39.1, ring(6), 40.4, RIB)
        m.sides(ring(6), 40.4, ring(.3), 41.1, LEAD)
    for r, z, s, h, paint in [] if not m.detail else [(5.7, 39.1, 5.7, 40.1, RIB), (5.7, 40.1, 6.1, 40.2, RIB),
                              (6.1, 40.2, 6.1, 40.4, RIB), (6.1, 40.4, 1.0, 41.0, LEAD),
                              (1.0, 41.0, .3, 41.25, RIB)]:
        m.sides(ring(r), z, ring(s), h, paint)
    if m.detail:
        for a, b in list(zip(ring(5.72), ring(5.72)[1:] + ring(5.72)[:1])):
            m.wall(a, b).panel(m.wall(a, b).length / 2, 39.55, .75, .4, IRON, .05)
    m.column(0, 0, 41.2, .16, 1.5, GOLD, 6, .07)
    m.column(0, 0, 41.75, .34, .34, GOLD, 6, .34)


def porch(m, side):
    half, face, off = PORCH[side]
    c, s = ((1, 0), (0, 1), (-1, 0), (0, -1))[side]
    south, north = side == 3, side == 1
    root = (A if side % 2 == 0 else B) - 5

    def xy(v, l):
        l += off
        return (v * c - l * s, v * s + l * c)

    def rect(d):
        return [xy(root, -half - d), xy(face + d, -half - d), xy(face + d, half + d), xy(root, half + d)]

    top = 19.3 if not south else 18.6
    steps = [(.45, 0, BUFF), (.45, 1.2, BUFF), (.25, 1.4, BUFF), (.25, 4.3, TRIM), (.4, 4.4, TRIM),
             (.4, 4.8, TRIM), (0, 4.95, RED), (0, 9.8, BUFF), (.16, 9.85, BUFF), (.16, 10.55, TRIM),
             (.6, 10.8, TRIM), (.6, 11.1, TRIM), (0, 11.25, RED), (0, 16.5, BUFF), (.18, 16.55, BUFF),
             (.18, 17.3, TRIM), (.75, 17.65, TRIM), (.75, 18.0, TRIM), (.2, 18.1, BUFF), (.2, top, TRIM)]
    if not m.detail:
        steps = [(.35, 0, BUFF), (.4, 4.8, TRIM), (0, 4.95, RED), (0, 9.8, BUFF), (.6, 11.1, TRIM), (0, 11.25, RED),
                 (0, 16.5, BUFF), (.75, 17.65, TRIM), (.75, 18.0, TRIM), (.2, 18.1, BUFF), (.2, top, TRIM)]
    for (d, z, paint), (e, h, _) in zip(steps, steps[1:]):
        lo, hi = rect(d), rect(e)
        for i in range(3):
            m.quad((*lo[i], z), (*lo[i + 1], z), (*hi[i + 1], h), (*hi[i], h), paint)

    def curb(r, z, h):
        """A parapet with a visible inner face around the roof."""
        o, n = rect(.2), rect(-.35)
        for i in range(3):
            m.quad((*o[i], h), (*o[i + 1], h), (*n[i + 1], h), (*n[i], h), TRIM)
            m.quad((*n[i + 1], z), (*n[i], z), (*n[i], h), (*n[i + 1], h), SHADE)
        m.quad(*[(*p, z) for p in n], DECK)

    ring = rect(0)
    for i in range(3):
        w = m.wall(ring[i], ring[i + 1])
        front = i == 1
        # The arch sits midway along the part of each flank that stays visible.
        clear = w.length - 5 if not front else w.length
        mid = w.length / 2 if front else (w.length - clear / 2 + .2 if i == 0 else clear / 2 - .2)
        r = (3.35 if north or south else 2.7) if front else 2.3
        spring = 5.3 if front else 5.2
        n = 12 if m.detail else 6
        w.arch(mid, .1, 2 * r, spring + r - .1, PANE, .48, n)
        if front or i == 2:
            for j in range(-1, 2):              # a few glowing foyer panes behind the arch
                if (j + side) % 3 != 0:
                    w.panel(mid + j * r * .55, .4, r * .42, 2.7, LAMP, .52)
        hood(m, w, mid, spring, r, .62, .62, TRIM, n)
        for k in (-1, 1):
            slab(m, w, mid + k * (r + .31), 0, .62, spring, .62, BUFF, back=.2, top=False)
        if m.detail:
            slab(m, w, mid, spring + r + .05, .6, 1.0, .75, TRIM)
            for z in (3.3, spring):
                w.panel(mid, z, 2 * r, .12, IRON, .54)
            for j in range(-1, 2):
                w.panel(mid + j * r * .5, .1, .1, spring + r * .8, IRON, .54)
        # Upper storey.
        if north and front:
            for x, wide in ((-3.05, 1.5), (0, 2.6), (3.05, 1.5)):
                slab(m, w, mid + x, 11.35, wide + .5, 5.05, .15, BUFF)
                w.panel(mid + x, 12.55, wide, 3.5, LAMP if x >= 0 else PANE, .19)
                if m.detail:
                    w.panel(mid + x, 14.9, wide, .08, IRON, .22)
                    for j in range(round(wide / .32)):
                        w.panel(mid + x - wide / 2 + .32 * (j + .5), 11.65, .16, .7, TRIM, .2)
            posts = (-7.0, -5.95, -4.75, -1.9, 1.9, 4.75, 5.95, 7.0)
        elif south and front:
            slab(m, w, mid, 11.35, 5.0, 5.1, .15, BUFF)
            w.panel(mid, 11.9, 3.6, 4.0, PANE, .19)
            w.panel(mid + .9, 11.9, 1.5, 4.0, LAMP, .22)
            if m.detail:
                for x in (-.02, -1.0):
                    w.panel(mid + x, 11.9, .1, 4.0, IRON, .24)
            posts = (-7.4, -6.2, -4.4, -3.1, 3.1, 4.4, 6.2, 7.4)
        else:
            if south:
                slab(m, w, mid, 11.6, 1.9, 3.1, .15, BUFF)
                w.panel(mid, 11.75, 1.2, 2.7, PANE, .19)
                if m.detail:
                    pts = [(w, mid + .75 * cos(tau * j / 12), 15.55 + .48 * sin(tau * j / 12)) for j in range(12)]
                    for p, q in zip(pts, pts[1:] + pts[:1]):
                        m.tri(w.pt(mid, 15.55, .1), w.pt(p[1], p[2], .1), w.pt(q[1], q[2], .1), TRIM)
            else:
                slab(m, w, mid, 11.4, 2.3, 3.3, .14, BUFF)
                hood(m, w, mid, 14.7, .75, .4, .2, BUFF, n // 2)
                w.arch(mid, 11.5, 1.5, 3.95, LAMP if (side + i) % 3 == 0 else PANE, .22, n // 2)
            posts = (-3.6, -2.3, 2.3, 3.6) if not front else (-6.5, -5.2, -2.6, 2.6, 5.2, 6.5)
        for x in posts:
            slab(m, w, mid + x, 11.3, .62, 5.2, .28, BUFF, top=False)
            if m.detail:
                slab(m, w, mid + x, 15.95, .8, .5, .4, TRIM)
        if front and m.detail:
            for k in (-1, 1):                   # framed niches either side of the arch
                x = mid + k * (r + 2.35)
                slab(m, w, x, 5.0, 1.9 if north or south else 1.5, 3.9, .16, BUFF)
                w.arch(x, 5.5, .85, 2.4, SHADE, .2, 6)
                w.panel(x, 8.2, 1.3, .16, TRIM, .22)
        if m.detail and not (south and front):  # open work in the parapet
            span = clear - 1.6
            for j in range(round(span / .55)):
                x = mid + (j + .5 - round(span / .55) / 2) * .55
                w.panel(x, 18.45, .24, .55, SHADE, .24)

    if south:
        # Pedimented gable over the steps to Prince Consort Road.
        ridge, eave = 21.3, 18.6
        a, b = xy(face + .75, -half - .75), xy(face + .75, half + .75)
        d, e = xy(root, -half - .75), xy(root, half + .75)
        p, q = xy(face + .75, 0), xy(root, 0)
        m.quad((*a, eave), (*p, ridge), (*q, ridge), (*d, eave), standing_seam("747d82"))
        m.quad((*p, ridge), (*b, eave), (*e, eave), (*q, ridge), standing_seam("7d868b"))
        g, h, k = xy(face + .1, -half - .2), xy(face + .1, half + .2), xy(face + .1, 0)
        m.tri((*g, eave), (*h, eave), (*k, ridge - .4), BUFF)
        for u, v in ((a, p), (p, b)):
            z, y = (eave, ridge) if u is a else (ridge, eave)
            m.quad((*u, z - .5), (*v, y - .5), (*v, y), (*u, z), TRIM)
        # Cornice return closes the eaves below the slates.
        for u, v in ((d, a), (a, b), (b, e)):
            m.quad((*u, eave - .3), (*v, eave - .3), (*v, eave), (*u, eave), TRIM)
    else:
        curb(ring, 18.35, top)
        if north:
            x, y = xy(face - .7, 0)
            m.column(x, y, 18.3, .09, 8.0, "ecebe4", 5, .05)
            for u, v, z, h, paint, lift in ((0, 2.4, 24.6, 1.5, "2b407c", 0),
                                            (0, 2.4, 25.1, .5, "ece9e0", .02), (.95, 1.45, 24.6, 1.5, "ece9e0", .02),
                                            (0, 2.4, 25.22, .26, "c03a3c", .04), (1.07, 1.33, 24.6, 1.5, "c03a3c", .04)):
                for k in (-1, 1):
                    o = y + lift * k
                    p = [(x - u, o, z), (x - v, o, z), (x - v, o, z + h), (x - u, o, z + h)]
                    m.quad(*(p if k > 0 else p[::-1]), paint)
        else:
            # Low glazed hip inside the parapet.
            a = [xy(root, -half + 1), xy(face - 1.2, -half + 1), xy(face - 1.2, half - 1), xy(root, half - 1)]
            b = [xy(root, -.3), xy(face - 5, -.3), xy(face - 5, .3), xy(root, .3)]
            m.sides(a, 18.4, b, 20.6, standing_seam("8b9aa0"))
            m.cap(b, 20.6, RIB)


def build(m):
    body(m)
    for side in range(4):
        porch(m, side)
    dome(m)
    # Amber floodlights stand on the canopy and wash the brick after dark.
    for i, (t, face) in enumerate(STOPS):
        if face and i % 2:
            m.light(*rim(t, 1.6), 6.5, 9, "ff9c36")
            m.light(*rim(t, .9), 19.6, 6, "ff9c36")
        if i % 4 == 0:
            m.light(*rim(t, -4.2), 25.6, 6, "ff9c36")
    for side, (_, v, _) in enumerate(PORCH):
        a = side * pi / 2
        m.light((v + 1.5) * cos(a), (v + 1.5) * sin(a), 3, 7, "ffc27a")
