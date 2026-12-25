"""The Ritz London, 150 Piccadilly. Piccadilly is on the negative Y side,
Arlington Street at -X and Green Park at +X. Heights are estimates."""

from math import cos, pi, sin

from art import ashlar, brass, clear_glass, glass, metal, shingle, warm

FOOT = [(-35.2, 0), (35.2, 0), (38.2, 26.8), (17, 26.3), (17, 20),
        (-12, 20), (-12, 32.8), (-30.9, 34.7)]
PLACE = dict(
    name="The Ritz London",
    at=[-0.14176267, 51.50717551],
    angle=-141.582,
    group="attraction",
    view=[4, 9, 15, 17.8, 58, 106],
    detail=52,
    replace=[[list(p) for p in FOOT]],
    lot=dict(
        ground=[[-35.6, -.3], [35.5, -.3], [38.6, 27.3], [17, 27.3],
                [-11.6, 27.3], [-11.6, 33.2], [-31.2, 35.1]],
        surface="plaza",
    ),
)

GRANITE = ashlar("aeaaa3")
STONE = ashlar("dcd3c1")
TRIM = "e6dcc8"
SHADE = "b9ad97"
SLATE = shingle("565b57")
LEAD = "757b7b"
COPPER = metal("5fa88c")
COPPER_DARK = metal("4b8f78")
IRON = "263448"
NAVY = "24365c"
FRAME = "eee9dc"

BASE, CORNICE, FOURTH, ATTIC = 6.9, 18.2, 22.0, 25.2
LINK_TOP, PAVILION_TOP = 32.0, 33.6
FLOORS = [(7.8, 2.45), (11.15, 2.85), (14.8, 2.5), (18.95, 2.4), (22.75, 1.85)]
FRONT = [g * 14.08 + d for g in (-2, -1, 0, 1, 2) for d in (-4.5, 0, 4.5)]


def inset(ring, k):
    """Move each edge of a convex ring inwards by k, or by one value per edge."""
    n = len(ring)
    ks = k if isinstance(k, (list, tuple)) else [k] * n
    lines = []
    for i in range(n):
        (x, y), (u, v) = ring[i], ring[(i + 1) % n]
        size = ((u - x) ** 2 + (v - y) ** 2) ** .5
        a, b = -(v - y) / size, (u - x) / size
        lines.append((a, b, a * x + b * y + ks[i]))
    out = []
    for i in range(n):
        a, b, c = lines[i - 1]
        d, e, f = lines[i]
        t = a * e - b * d
        out.append(((c * e - b * f) / t, (a * f - c * d) / t))
    return out


def arlington(y):
    return -35.2 + y * 4.3 / 34.7


def park(y):
    return 35.2 + y * 3 / 26.8


def occupied(seed):
    return (seed * 37 + seed // 5 * 11) % 17 in (2, 7, 11, 13)


def sash(m, w, s, z, width, h, seed, out=.05, rail=True, plain=False):
    if m.detail and not plain:
        w.panel(s, z - .12, width + .5, h + .4, TRIM, out)
    w.panel(s, z, width, h, warm("8a8d86") if occupied(seed) else glass("3d4b55"), out + .05)
    if m.detail:
        w.panel(s, z, .1, h, FRAME, out + .09)
        w.panel(s, z + h * .66, width, .1, FRAME, out + .1)
        if rail:
            w.panel(s, z, width + .3, .1, IRON, out + .32)
            w.panel(s, z + .75, width + .3, .09, IRON, out + .32)
            for i in range(5):
                w.panel(s + (i - 2) * width * .27, z, .06, .8, IRON, out + .32)


def arch_bay(m, w, s, left, right, width, top, tint, thick=0.):
    """Wall from left to right with one round opening. Thick adds the reveal."""
    r, spring, n = width / 2, top - width / 2, 10 if m.detail else 6
    for a, b in ((left, s - r), (s + r, right)):
        if b - a > .02:
            w.panel((a + b) / 2, 0, b - a, BASE, tint, 0)
    pts = [(s - r * cos(pi * i / n), spring + r * sin(pi * i / n)) for i in range(n + 1)]
    for (a, za), (b, zb) in zip(pts, pts[1:]):
        m.quad(w.pt(a, za), w.pt(b, zb), w.pt(b, BASE), w.pt(a, BASE), tint)
    if thick:
        reveal = [(s - r, 0)] + pts + [(s + r, 0)]
        for (a, za), (b, zb) in zip(reveal, reveal[1:]):
            m.quad(w.pt(a, za), w.pt(a, za, -thick), w.pt(b, zb, -thick), w.pt(b, zb), SHADE)
    if m.detail:
        w.box(s, top - .35, .62, .34, 1.2, TRIM, .1)
        for i in range(1, n):
            t = pi * i / n
            if i != n // 2:
                a = w.pt(s - (r + .12) * cos(t), spring + (r + .12) * sin(t), .02)
                b = w.pt(s - (r + .85) * cos(t), min(BASE - .25, spring + (r + .85) * sin(t)), .02)
                m.beam(a, b, .025, "85817b", 3)


def glazed_arch(m, w, s, width, top, seed):
    pane = warm("7e7968") if seed % 2 else glass("2f3b46")
    w.arch(s, .9, width, top - .9, pane, -.3, 10 if m.detail else 6)
    w.panel(s, 0, width, .9, SHADE, -.28)
    if m.detail:
        w.panel(s, 3.5, width, .16, NAVY, -.25)
        for d in (-.25, .25):
            w.panel(s + d * width, .9, .1, top - 1.6, NAVY, -.25)


def ground_floor(m):
    front = m.wall((-35.2, 0), (35.2, 0))
    edges = [0] + [(a + b) / 2 + 35.2 for a, b in zip(FRONT, FRONT[1:])] + [70.4]
    for i, x in enumerate(FRONT):
        arch_bay(m, front, x + 35.2, edges[i], edges[i + 1], 3.15, 5.5, GRANITE, .85)
    # Covered walk: rear wall with shop fronts, ceiling and back of the piers.
    back = m.wall((arlington(4.6), 4.6), (park(4.6), 4.6))
    back.panel(back.length / 2, 0, back.length, BASE, SHADE, 0)
    for i, x in enumerate(FRONT):
        s = x - arlington(4.6)
        back.panel(s, .5, 2.9, 3.9, warm("827661") if i % 3 != 1 else glass("333c43"), .05)
        if m.detail:
            back.panel(s, 3.3, 2.9, .13, brass("a88b52"), .09)
            back.panel(s, .5, .12, 3.9, brass("a88b52"), .09)
    m.quad((-35, .1, 6.1), (-34.5, 4.6, 6.1), (35.6, 4.6, 6.1), (35.1, .1, 6.1), "d8cfbd")
    m.quad((-35.1, .05, .18), (35.1, .05, .18), (35.6, 4.55, .18), (-34.5, 4.55, .18), "a9a49b")
    if m.detail:
        for i, x in enumerate(FRONT):
            if i % 2 == 0:
                m.box(x, 2.6, 4.5, .34, .34, .6, warm("d9b878"))
        for x in (-28, -14, 0, 14, 28):
            m.light(x, 1.4, 4.4, 5.5, "ffc27a")
    # Arlington Street, listed from the garden end to the corner.
    side = m.wall(FOOT[-1], FOOT[0])
    for s, a, b, width in ((3, 0, 5.2, 2.7), (7.4, 5.2, 9.6, 2.7)):
        arch_bay(m, side, s, a, b, width, 5.2, GRANITE)
        glazed_arch(m, side, s, width, 5.2, int(s))
    side.panel(15.6, 0, 12, BASE, GRANITE, 0)
    arch_bay(m, side, 25.2, 21.6, 28.9, 3.7, 5.4, GRANITE)
    glazed_arch(m, side, 25.2, 3.7, 5.4, 1)
    arch_bay(m, side, side.length - 2.75, 28.9, side.length, 3.3, 5.5, GRANITE, .85)
    # Green Park end.
    side = m.wall(FOOT[1], FOOT[2])
    arch_bay(m, side, 2.75, 0, 5.2, 3.3, 5.5, GRANITE, .85)
    for i in range(4):
        s = 7.9 + i * 5.4
        arch_bay(m, side, s, 5.2 + i * 5.4, side.length if i == 3 else 10.6 + i * 5.4, 3.5, 5.5, GRANITE)
        glazed_arch(m, side, s, 3.5, 5.5, i + 1)


def walls(m):
    # Piccadilly range and Green Park wing form one full-height block.
    bar = [(-35.2, 0), (35.2, 0), (38.2, 26.8), (17, 26.3), (17, 20), (-12, 20),
           (arlington(20) + 8, 20), (arlington(12.6) + 8, 12.6), (arlington(12.6), 12.6)]
    m.prism(bar, BASE, CORNICE, STONE, cap=False)
    m.prism(bar, CORNICE, FOURTH, STONE, cap=LEAD)
    upper = [(-34.6, .6), (34.7, .6), (37.5, 26.2), (17.6, 25.7), (17.6, 19.4), (-26, 19.4),
             (-26, 12), (arlington(12) + .6, 12)]
    m.prism(upper, FOURTH, ATTIC, STONE, cap=LEAD)
    # Rear walls below the arcade storey.
    for a, b in zip(FOOT[2:7], FOOT[3:8]):
        m.wall(a, b).panel(*[(((a[0]-b[0])**2+(a[1]-b[1])**2)**.5) * k for k in (.5,)], 0,
                           ((a[0]-b[0])**2+(a[1]-b[1])**2)**.5, BASE, STONE, 0)
    # Arlington Street wing: low entrance range, then a taller end bay.
    middle = [(arlington(12.6), 12.6), (-12, 12.6), (-12, 25), (arlington(25), 25)]
    m.prism(middle, BASE, 16.2, STONE, cap=LEAD)
    end = [(arlington(25), 25), (-12, 25), (-12, 32.8), (-30.9, 34.7)]
    m.prism(end, BASE, CORNICE, STONE, cap=LEAD)
    m.prism(inset(middle, [0, .5, 0, .8]), 16.2, 23.6, SLATE, LEAD, inset(middle, [0, 2, 0, 4.6]))
    m.prism(inset(end, .7), CORNICE, 24.4, SLATE, LEAD, inset(end, [1, 2.4, 2.4, 3.2]))


def bands(m):
    """Cornices and balustrades on the three public faces."""
    runs = [((arlington(12.6), 12.6), (-35.2, 0)), ((-35.2, 0), (35.2, 0)), ((35.2, 0), (38.2, 26.8))]
    for a, b in runs:
        w = m.wall(a, b)
        mid, size = w.length / 2, w.length
        w.box(mid, BASE - .3, size + .5, .9, .42, TRIM)
        w.box(mid, CORNICE - .3, size + 1.3, 1.5, .5, TRIM)
        w.box(mid, FOURTH - .25, size + .7, .9, .35, TRIM)
        w.box(mid, ATTIC - .2, size - .8, .8, .35, TRIM, -.6)
        if m.detail:
            w.box(mid, CORNICE - .6, size + .5, .8, .3, SHADE)
            w.box(mid, FOURTH + .85, size + .3, .32, .16, TRIM, -.1)
            for i in range(int(size / .75)):
                w.box(.4 + i * .75, FOURTH + .1, .2, .2, .78, TRIM, -.1)
            w.panel(mid, ATTIC + 1.05, size - 1, .08, IRON, -.35)
            w.panel(mid, ATTIC + .6, size - 1, .06, IRON, -.35)
            for i in range(int(size / 1.1)):
                w.panel(.8 + i * 1.1, ATTIC + .15, .07, .95, IRON, -.35)
    w = m.wall((-30.9, 34.7), (arlington(12.6), 12.6))
    w.box(w.length / 2, BASE - .3, w.length, .7, .42, TRIM)
    w.box(15.9, 15.9, 12.2, 1, .45, TRIM)
    w.box(4.9, CORNICE - .3, 9.8, 1.1, .5, TRIM)
    if m.detail:
        w.box(15.9, 17.2, 12, .3, .16, TRIM)
        for i in range(16):
            w.box(10.3 + i * .75, 16.35, .2, .2, .86, TRIM)


def pier(m, w, s, width=1.1):
    """Channelled stone strip that closes each group of bays."""
    w.box(s, BASE + .1, width, .3, CORNICE - BASE - .4, STONE, .05)
    if m.detail:
        for i in range(13):
            w.panel(s, BASE + .8 + i * .82, width, .06, SHADE, .22)


def facades(m):
    front = m.wall((-35.2, 0), (35.2, 0))
    for f, (z, h) in enumerate(FLOORS):
        for i, x in enumerate(FRONT):
            sash(m, front, x + 35.2, z, 1.55, h, i * 5 + f * 23, -.55 if f == 4 else .05, f in (1, 2, 3))
    for s in (.75, 13.55, 14.75, 27.7, 28.75, 41.7, 42.75, 55.7, 56.9, 69.65):
        pier(m, front, s, .95)
    side = m.wall(FOOT[1], FOOT[2])
    for f, (z, h) in enumerate(FLOORS):
        for i, s in enumerate((2.9, 7.9, 13.5, 19, 24.1)):
            sash(m, side, s, z, 1.9 if 0 < i < 4 else 1.55, h, i * 7 + f * 19 + 4,
                 -.55 if f == 4 else .05, f in (1, 2, 3))
    for s in (.75, 5.4, 21.6, 26.2):
        pier(m, side, s, .95)
    corner = m.wall((arlington(12.6), 12.6), (-35.2, 0))
    for f, (z, h) in enumerate(FLOORS):
        for i, s in enumerate((3, 9.6)):
            sash(m, corner, s, z, 1.55, h, i * 11 + f * 13 + 8, -.5 if f == 4 else .05, f in (1, 2, 3))
    for s in (.7, 11.95):
        pier(m, corner, s, .95)
    corner.panel(6.3, 8.3, 3.2, 7.6, TRIM, .06)
    if m.detail:
        corner.panel(6.3, 8.6, 2.8, 7, STONE, .1)
    wing = m.wall((-30.9, 34.7), (arlington(12.6), 12.6))
    for f, (z, h) in enumerate(FLOORS[:3]):
        for i, s in enumerate((3, 7.2, 12, 15.9, 19.8)):
            if i < 2 or f < 2:
                sash(m, wing, s, z, 1.5, h, i * 9 + f * 21 + 3, rail=f > 0)
    # Plainer courtyard elevations.
    for a, b, stops, rows in (((17, 20), (-12, 20), (3, 7, 11, 15, 19, 23, 27), 5),
                              ((38.2, 26.8), (17, 26.3), (4.5, 9, 13.5, 18), 5),
                              ((17, 26.3), (17, 20), (3.1,), 5),
                              ((-12, 20), (-12, 32.8), (4, 9), 3)):
        w = m.wall(a, b)
        for f, (z, h) in enumerate(FLOORS[:rows]):
            for i, s in enumerate(stops):
                sash(m, w, s, z, 1.3, h - .3, i * 5 + f * 17 + int(a[0]) + 20,
                     -.55 if f == 4 else .05, False, True)


def lion(m, x, y, z, dx, dy):
    """Simplified seated copper beast facing outwards from a roof corner."""
    if m.detail:
        m.box(x, y, z - .5, 1, 1, .6, COPPER_DARK)
        m.ellipsoid(x, y, z + .55, .5, .5, .75, COPPER, 7, 4)
        m.ellipsoid(x + dx * .3, y + dy * .3, z + 1.25, .5, .5, .52, COPPER, 7, 4)
        m.ellipsoid(x + dx * .72, y + dy * .72, z + 1.15, .24, .24, .24, COPPER_DARK, 5, 3)
    else:
        m.column(x, y, z - .5, .6, 2.25, COPPER, 5, upper=.3)


def pavilion(m, ring, slope, top):
    base = inset(ring, .95)
    peak = inset(base, slope)
    m.prism(base, ATTIC, top, SLATE, LEAD, peak)
    cx, cy = sum(p[0] for p in peak) / 4, sum(p[1] for p in peak) / 4
    for i, (a, b) in enumerate(zip(base, peak)):
        m.beam((*a, ATTIC), (*b, top), .36, COPPER, 5 if m.detail else 3)
        c = peak[(i + 1) % 4]
        w = m.wall(b, c)
        w.box(w.length / 2, top - .55, w.length, .4, .85, COPPER)
        if m.detail:
            w.panel(w.length / 2, top - .3, w.length, .1, COPPER_DARK, .24)
            for j in range(int(w.length / .9)):
                w.box(.5 + j * .9, top + .3, .4, .22, .28, COPPER_DARK)
        dx, dy = b[0] - cx, b[1] - cy
        d = (dx * dx + dy * dy) ** .5
        lion(m, *b, top + .3, dx / d, dy / d)
    return base


def dormer(m, w, s, z, width, h, back, depth, seed):
    """Boxed window that leaves the roof slope. Back is its face offset."""
    w.box(s, z, width + .4, depth, h + .3, TRIM if m.detail else LEAD, back - depth / 2)
    w.panel(s, z + .15, width, h - .05, warm("8a8d86") if occupied(seed) else glass("3d4b55"), back + .04)
    if m.detail:
        w.panel(s, z + .15, .09, h - .05, FRAME, back + .08)


def great_dormer(m, w, s, seed):
    """Pedimented stone bay that rises through the attic on each pavilion."""
    z, top = FOURTH + .1, 28.7
    w.box(s, z, 3.9, 2.6, top - z, STONE, -1.15)
    face = .15
    w.panel(s, 25.4, 1.7, 2.5, warm("8a8d86") if occupied(seed) else glass("3d4b55"), face + .06)
    w.panel(s, 22.75, 1.7, 1.8, warm("8a8d86") if occupied(seed + 3) else glass("3d4b55"), face + .06)
    for d in (-1.5, 1.5):
        w.box(s + d, z, .65, .5, top - z, TRIM, face + .1)
    w.box(s, top, 4.7, 3.1, .3, TRIM, -1.05)
    a, b, c = (s - 2.35, top + .3), (s + 2.35, top + .3), (s, top + 1.65)
    f = [w.pt(*p, .5) for p in (a, b, c)]
    r = [w.pt(*p, -2.6) for p in (a, b, c)]
    m.tri(*f, TRIM)
    m.tri(r[1], r[0], r[2], TRIM)
    m.quad(f[1], r[1], r[2], f[2], LEAD)
    m.quad(f[2], r[2], r[0], f[0], LEAD)
    x, y = w.xy(s, .1)
    if m.detail:
        m.lathe(x, y, [(.35, top + 1.4), (.22, top + 1.9), (.6, top + 2.3), (.55, top + 2.6), (.12, top + 3)], TRIM, 8)
        for d in (-.9, 0, .9):
            w.panel(s + d * .9, 25.4, .09, 2.5, FRAME, face + .1)
        w.panel(s, 22.75, .1, 1.8, FRAME, face + .1)
        w.panel(s, 26.2, 2, .1, IRON, face + .3)
        w.panel(s, 25.4, 2, .1, IRON, face + .3)
        for i in range(6):
            w.panel(s - .9 + i * .36, 25.4, .06, .85, IRON, face + .3)
        m.ellipsoid(*w.pt(s, top + .75, .5), .42, .42, .42, TRIM, 7, 4)
    else:
        m.column(x, y, top + 1.4, .45, 1.6, TRIM, 4)


def chimney(m, x, y, width, depth, top, base=28.):
    m.box(x, y, base, width, depth, top - base - .6, STONE, bottom=False)
    m.box(x, y, top - .85, width + .6, depth + .6, .3, TRIM)
    m.box(x, y, top - .55, width + .1, depth + .1, .55, SHADE)
    if m.detail:
        n = max(2, int(max(width, depth) / .7))
        for i in range(n):
            d = ((i + .5) / n - .5) * (max(width, depth) - .3)
            m.column(x + (d if width > depth else 0), y + (0 if width > depth else d), top - .02, .17, .02, "9c6f55", 6)


def roof(m):
    # Connecting mansard, a little lower and further back than the pavilions.
    link = [(-28, 1.7), (30, 1.7), (30, 18.8), (-25.5, 18.8)]
    m.prism(link, ATTIC, LINK_TOP, SLATE, LEAD, [(-25, 4.4), (28, 4.4), (28, 16.1), (-24, 16.1)])
    pavilion(m, [(-35.2, 0), (-21.1, 0), (-21.1, 12.6), (arlington(12.6), 12.6)], 2.5, PAVILION_TOP)
    pavilion(m, [(-7, 0), (7, 0), (7, 11.5), (-7, 11.5)], 2.5, PAVILION_TOP)
    pavilion(m, [(21.1, 0), (35.2, 0), (38.2, 26.8), (18.2, 26.3)], 2.5, PAVILION_TOP)
    front = m.wall((-35.2, 0), (35.2, 0))
    side = m.wall(FOOT[1], FOOT[2])
    corner = m.wall((arlington(12.6), 12.6), (-35.2, 0))
    for i, s in enumerate((7.04, 35.2, 63.36)):
        great_dormer(m, front, s, i * 4 + 2)
    great_dormer(m, side, 13.5, 9)
    great_dormer(m, corner, 6.3, 6)
    for g in (0, 1):
        for i in (-1, 0, 1):
            s = (21.12 if g == 0 else 49.28) + i * 4.5
            dormer(m, front, s, 25.6, 1.45, 2.1, -1.55, 1.6, i + g * 7 + 5)
            dormer(m, front, s, 29.1, 1.25, 1.35, -2.9, 1.5, i + g * 5 + 12)
    for s in (31.1, 39.3, 59.3, 67.2):
        dormer(m, front, s, 25.6, 1.2, 1.9, -.95, 1.5, int(s))
        dormer(m, front, s + (.4 if s < 35 or 50 < s < 63 else -.4), 29.6, 1.05, 1.35, -2.05, 1.5, int(s) + 9)
    for s in (3.2, 8.2, 18.8, 23.6):
        dormer(m, side, s, 25.6, 1.3, 1.9, -.95, 1.5, int(s) + 2)
        dormer(m, side, s + (.6 if s < 5 else -.6 if s > 20 else 0), 29.6, 1.1, 1.35, -2.05, 1.5, int(s) + 21)
    dormer(m, corner, 6.3, 30.4, 1.8, 1.2, -2.2, 1.2, 4)
    # Copper ribs that divide the long Green Park slope.
    for s in (5.6, 21.2):
        m.beam(side.pt(s, ATTIC, -.95), side.pt(s + (.7 if s < 9 else -.7), PAVILION_TOP, -3.4), .33, COPPER,
               5 if m.detail else 3)
        lion(m, *side.xy(s + (.7 if s < 9 else -.7), -3.4), PAVILION_TOP + .3, 1, 0)
    # Rear dormers in the long roof.
    rear = m.wall((30, 18.8), (-25.5, 18.8))
    for i in range(7):
        dormer(m, rear, 16 + i * 4, 26, 1.25, 1.9, .05, 1.9, i * 3 + 1)
    for x, y, w, d in ((-22.6, 10.8, 1.5, 3.4), (-16, 9.5, 1.3, 3.2), (-9.4, 9.5, 1.3, 3.2), (9.4, 9.5, 1.3, 3.2),
                       (16, 9.5, 1.3, 3.2), (25, 8, 1.4, 2.6), (30.5, 18.5, 2.6, 1.4), (26, 24.2, 3.6, 1.4)):
        chimney(m, x, y, w, d, 37.2, ATTIC if y > 20 else 28.)
    # Small plant and lift housings on the leads, kept behind the parapet line.
    m.box(-2, 14, LINK_TOP, 5, 2.8, 1.8, "8d9290")
    m.box(21, 14, LINK_TOP, 3.4, 2.6, 1.5, "a19a8b")
    if m.detail:
        for i in range(4):
            m.box(-3.8 + i * 1.2, 14, LINK_TOP + 1.8, .8, 2, .12, "5f6666")
    m.column(0, 6, PAVILION_TOP, .11, 8.4, "e7e5dc", 6)
    m.box(1.25, 6, 40.1, 2.3, .06, 1.4, "3c5680")
    # Skylights in the Arlington Street slope.
    wing = m.wall((-30.9, 34.7), (arlington(12.6), 12.6))
    for s in (12.6, 18.6):
        def on(t, z):
            return wing.pt(s + t, z, -(.8 + (z - 16.2) * 3.8 / 7.4) + .1)
        m.quad(on(-1.2, 18.6), on(1.2, 18.6), on(1.2, 21.2), on(-1.2, 21.2), glass("5b727a"))


def court(m):
    """Low roof behind the Piccadilly range, over the garden end of the court."""
    m.box(2.5, 23.6, 0, 28.9, 7.2, 5.4, STONE, top=LEAD)
    m.box(2.5, 23.6, 5.4, 15, 4, .5, TRIM)
    m.box(2.5, 23.6, 5.9, 14.4, 3.4, .2, glass("5f7a82"))
    if m.detail:
        for i in range(9):
            m.box(-4.1 + i * 1.65, 23.6, 6.1, .1, 3.4, .06, FRAME)


def entrance(m):
    """Arlington Street door, glass canopy and awnings, without lettering."""
    w = m.wall((-30.9, 34.7), (arlington(12.6), 12.6))
    s = 15.7
    w.panel(s, .7, 2.6, 3.4, warm("8d7146"), .05)
    for d in (-3.4, 3.4):
        w.panel(s + d, 1.1, 1.7, 4, glass("2f3b46"), .05)
        a, b = s + d - 1.1, s + d + 1.1
        m.quad(w.pt(a, 3.1, 1.1), w.pt(b, 3.1, 1.1), w.pt(b, 4.1, .1), w.pt(a, 4.1, .1), NAVY)
    n = 8 if m.detail else 4
    # Rounded awning over the door.
    for i in range(n):
        p, q = (pi * k / n for k in (i, i + 1))
        m.tri(w.pt(s - 1.9 * cos(p), 3.3, .1 + 1.5 * sin(p)), w.pt(s - 1.9 * cos(q), 3.3, .1 + 1.5 * sin(q)),
              w.pt(s, 4.9, .1), NAVY)
    # Curved canopy, shown from above and below.
    for i in range(n):
        p, q = (-1 + 2 * k / n for k in (i, i + 1))
        o = [w.pt(s + 5 * t, z, out) for t, z, out in
             ((p, 5.75, .1), (p, 5.35, 1.3 + 1.3 * (1 - p * p)), (q, 5.35, 1.3 + 1.3 * (1 - q * q)), (q, 5.75, .1))]
        m.quad(o[0], o[1], o[2], o[3], clear_glass("9fb8b4"))
        m.beam(o[1], o[2], .13, NAVY, 4 if m.detail else 3)
        if m.detail:
            m.beam(o[0], o[1], .05, IRON, 3)
            m.box(*o[1][:2], 5.05, .14, .14, .22, brass("c2a052"))
    for d in (-4.7, 4.7):
        m.beam(w.pt(s + d, 3.4, .1), w.pt(s + d, 5.3, 1.35), .07, IRON, 4)
        if m.detail:
            m.light(*w.pt(s + d * .55, 4.2, 1.2), 3.4, "ffc985", True)
    for i in range(3):
        w.box(s, 0, 3.6, 1.05 - i * .3, .2 + i * .2, "cfc8bb", .1)


def build(m):
    ground_floor(m)
    walls(m)
    bands(m)
    facades(m)
    roof(m)
    court(m)
    entrance(m)
