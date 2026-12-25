"""Ontario Legislative Building, Queen's Park, Toronto. 1892, 1909 and 1913.

The origin lies on the axis of the entrance, inside the central block. The
front looks down University Avenue on the negative Y side. Plan extents follow
the City's 2026 massing survey. Intermediate heights are judged by eye.
"""
from math import cos, pi, sin, tau
from zlib import crc32

from art import ashlar, glass, metal, rectangle, shingle, standing_seam, warm

PLACE = dict(
    name="Ontario Legislative Building",
    at=[-79.39162686, 43.66248241],
    angle=17.5,
    group="attraction",
    view=[0, 2, 14, 17.75, 58, -44],
    detail=130,
    replace=[[-17.9, -44.7, 17.9, 10.2], [-12, -48.6, 12, -44.7], [-44.4, -25, -17.9, 6.2],
             [17.9, -27.3, 44.2, 8.1], [-65, -33.5, -44, 44.3], [44.2, -33.6, 65.1, 44.1],
             [-74.5, -10.2, -65, 1.2], [65.1, -10.2, 74.5, 1.2], [-44, 22.6, -41.2, 44.3], [-41.2, 27.8, -37, 36.2], [37.2, 27.8, 41.6, 36.2],
             [41, 22.5, 44.3, 44.2], [-3.7, 10.2, 3.3, 31.8], [-15.7, 31.8, 15.7, 41.1],
             [-18.4, 41.1, 19, 80.6],
             [-23.1, 50.5, -18.4, 59.9], [19, 50.5, 23.7, 59.9]],
    lot=dict(ground=[[-76, -12], [-67, -12], [-67, -35], [-19.5, -35], [-19.5, -50],
                     [19.5, -50], [19.5, -35], [67, -35], [67, -12], [76, -12],
                     [76, 2.5], [67, 2.5], [67, 45.5], [40, 45.5], [36.5, 38], [36.5, 11.5], [17, 11.5], [17, 40], [20.5, 40], [20.5, 49.5], [25, 49.5],
                     [25, 61], [20.5, 61], [20.5, 82], [-20, 82], [-20, 61], [-24.4, 61], [-24.4, 49.5],
                     [-20, 49.5], [-20, 40], [-17, 40], [-17, 30.5], [-5, 30.5], [-5, 15], [-36.5, 15], [-36.5, 38], [-40, 45.5], [-67, 45.5], [-67, 2.5], [-76, 2.5]], surface="plaza"),
)

STONE = ashlar("ad8a77")          # Credit Valley sandstone, rough faced
TRIM = "bd9a85"                   # the same stone, dressed
SHADE = "7d5d50"
BASE = ashlar("967566")
RED = ashlar("a06a58")            # the redder north wing
RED_TRIM = "b27b67"
SLATE = shingle("838a88")
COPPER = standing_seam("7ea292")
VERDIGRIS = metal("6f9585")
BRONZE = metal("4a524c")
DECK = "876b60"
COPING = "d6d1c6"
FRAME = "c9c1b1"
DARK = "352e2b"
SKY = glass("6f9aa0")
PANE = glass("404a50")
LAMP = warm("404a50")

SOUTH, EAST, NORTH, WEST = range(4)


def box(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def grow(r, d):
    (a, b), _, (c, e), _ = r
    return box(a - d, b - d, c + d, e + d)


def octagon(x, y, hx, hy, c):
    return [(x - hx + c, y - hy), (x + hx - c, y - hy), (x + hx, y - hy + c), (x + hx, y + hy - c),
            (x + hx - c, y + hy), (x - hx + c, y + hy), (x - hx, y + hy - c), (x - hx, y - hy + c)]


def mass(m, r, top, tint=STONE, bands=(), trim=TRIM, foot=2.0):
    """Walls, a battered plinth and stringcourses that run right around."""
    m.prism(r, 0, top, tint, cap=False)
    m.prism(grow(r, .3), 0, foot, BASE if tint is STONE else tint, trim)
    for z in bands if m.detail else ():
        m.prism(grow(r, .22), z, z + .38, trim)


def eaves(m, r, z, tint=BRONZE):
    m.prism(grow(r, .5), z - .5, z, tint, bottom=True)


def hip(m, r, z, top, i=0., j=0., along="y", tint=SLATE, end=STONE, ridge=True):
    """A ridged roof. An end with no inset becomes a stone gable."""
    (x0, y0), _, (x1, y1), _ = r
    a, b, c, d = [(*p, z) for p in r]
    if along == "y":
        p, q = ((x0 + x1) / 2, y0 + i, top), ((x0 + x1) / 2, y1 - j, top)
        m.quad(b, c, q, p, tint)
        m.quad(d, a, p, q, tint)
        m.tri(a, b, p, tint if i else end)
        m.tri(c, d, q, tint if j else end)
    else:
        p, q = (x0 + i, (y0 + y1) / 2, top), (x1 - j, (y0 + y1) / 2, top)
        m.quad(a, b, q, p, tint)
        m.quad(c, d, p, q, tint)
        m.tri(d, a, p, tint if i else end)
        m.tri(b, c, q, tint if j else end)
    if m.detail and ridge:
        m.beam(p, q, .13, VERDIGRIS, 4)
        for corner, tip, inset in ((a, p, i), (b, p if along == "y" else q, i if along == "y" else j),
                                   (c, q, j), (d, q if along == "y" else p, j if along == "y" else i)):
            if inset:
                m.beam(corner, tip, .11, VERDIGRIS, 4)
    return p, q


def coping(m, a, b, top, face):
    """Raking stone edge on a gable, with a ball on the apex. a and b are 3D."""
    if not m.detail:
        return
    tip = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, top)
    for p in (a, b):
        m.beam(p, tip, .3, face, 4 if m.detail else 3)
    if m.detail:
        m.ellipsoid(*tip[:2], top + .5, .5, .5, .6, face, 6, 4)


def finial(m, x, y, z, top):
    m.beam((x, y, z - .3), (x, y, top), .28, BRONZE, 5 if m.detail else 3, .08)
    if m.detail:
        m.ellipsoid(x, y, z + (top - z) * .45, .42, .42, .4, BRONZE, 6, 4)


def opening(m, w, s, z, width, h, arch=False, trim=TRIM, out=0., bars=2):
    """One window. The same rooms are lit at both levels of detail."""
    x, y = w.xy(s)
    lit = crc32(f"{x:.0f}/{y:.0f}/{z:.0f}".encode()) % 100 < 19
    pane = LAMP if lit else PANE
    if not m.detail:
        w.panel(s, z, width, h - (width * .12 if arch else 0), pane, .1 + out)
        return
    if arch:
        w.arch(s, z - .15, width + .6, h + .45, trim, .06 + out, 7)
        w.arch(s, z, width, h, pane, .11 + out, 7)
        w.panel(s, z + h - width / 2 - .05, width, .1, FRAME, .15 + out)
    else:
        w.panel(s, z - .22, width + .5, h + .55, trim, .06 + out)
        w.panel(s, z, width, h, pane, .11 + out)
        w.panel(s, z + h * .52, width, .1, FRAME, .15 + out)
    top = h - width / 2 if arch else h
    for i in range(1, bars):
        w.panel(s - width / 2 + width * i / bars, z, .09, top, FRAME, .15 + out)


def grid(m, w, at, floors, trim=TRIM, out=0.):
    for s in at:
        for z, width, h, arch in floors:
            opening(m, w, s, z, width, h, arch, trim, out, 2 if width > 1.1 else 1)


def side(m, r, face):
    return m.wall(*list(zip(r, r[1:] + r[:1]))[face])


def spread(a, b, n):
    return [a + (b - a) * (i + .5) / n for i in range(n)]


def shaft(m, x, y, z, top, r=.62):
    """Rough round buttress with a stubby cap."""
    if not m.detail:
        m.column(x, y, z, r, top + 1 - z, STONE, 4)
        return
    m.column(x, y, z, r, top - z, STONE, 8, cap=False)
    m.column(x, y, top, r * 1.12, 1.0, TRIM, 8, upper=r * .55)
    if m.detail:
        for i in range(int((top - z) / 3)):
            m.column(x, y, z + .8 + i * 3, r * 1.13, .5, STONE, 6, cap=False)


def chimney(m, x, y, z, w, d, top, tint=STONE):
    m.box(x, y, z, w, d, top - z, tint, bottom=False)
    if m.detail:
        m.box(x, y, top - .7, w + .35, d + .35, .4, TRIM)


def dormer(m, w, s, z, width, h, peak, back, trim=TRIM, lit=True):
    """Stone wall dormer. Its ridge runs back into the main roof."""
    l, r = s - width / 2, s + width / 2
    f = .55
    m.quad(w.pt(l, z, f), w.pt(r, z, f), w.pt(r, z + h, f), w.pt(l, z + h, f), STONE)
    m.tri(w.pt(l, z + h, f), w.pt(r, z + h, f), w.pt(s, z + peak, f), trim)
    m.quad(w.pt(r, z, f), w.pt(r, z, -back), w.pt(r, z + h, -back), w.pt(r, z + h, f), STONE)
    m.quad(w.pt(l, z, -back), w.pt(l, z, f), w.pt(l, z + h, f), w.pt(l, z + h, -back), STONE)
    m.quad(w.pt(r, z + h, f), w.pt(r, z + h, -back), w.pt(s, z + peak, -back), w.pt(s, z + peak, f), SLATE)
    m.quad(w.pt(l, z + h, -back), w.pt(l, z + h, f), w.pt(s, z + peak, f), w.pt(s, z + peak, -back), SLATE)
    if width > 5:
        grid(m, w, (s - 1.9, s, s + 1.9), [(z + 1.3, 1.2, 2.3, True)], trim, f)
    else:
        opening(m, w, s, z + .5, width * .55, h - .3, True, trim, f)
    if m.detail:
        for e in (l, r):
            m.beam(w.pt(e, z + h, f), w.pt(s, z + peak, f), .13, TRIM, 4)
            m.beam(w.pt(e, z + h - 1.2, f), w.pt(e, z + h + 1.1, f), .2, TRIM, 5, .08)


# ---------------------------------------------------------------- centre

def portico(m):
    """Three round arches in front of a deep porch, under the balcony."""
    y, back, floor, top = -44.7, -41.2, 1.4, 11.9
    arches = [(-6.7, 1.75, 5.0), (0, 2.6, 5.1), (6.7, 1.75, 5.0)]
    n = 12 if m.detail else 5
    at = -9.8
    for x, r, spring in arches + [(9.8, 0, 0)]:
        m.quad((at, y, 0), (x - r, y, 0), (x - r, y, top), (at, y, top), STONE)
        at = x + r
    w = m.wall((-9.8, y), (9.8, y))
    for x, r, spring in arches:
        arc = [(x + r * cos(pi * i / n), spring + r * sin(pi * i / n)) for i in range(n + 1)]
        rim = [(x + (r + .75) * cos(pi * i / n), spring + (r + .75) * sin(pi * i / n)) for i in range(n + 1)]
        for i in range(n):
            (a, za), (b, zb), (c, zc), (d, zd) = arc[i], arc[i + 1], rim[i], rim[i + 1]
            m.quad((b, y, zb), (a, y, za), (a, y, top), (b, y, top), STONE)
            m.quad((a, y, za), (b, y, zb), (b, back, zb), (a, back, za), SHADE)
            m.quad((a, y - .12, za), (c, y - .12, zc), (d, y - .12, zd), (b, y - .12, zb), TRIM)
        for e, s in ((x - r, 1), (x + r, -1)):
            p = [(e, y, 0), (e, back, 0), (e, back, spring), (e, y, spring)]
            m.quad(*(p if s > 0 else p[::-1]), SHADE)
            if m.detail:
                for k in (.32, .95):
                    m.column(e - s * k, y - .15, floor + 1.1, .27, spring - floor - 1.5, TRIM, 7, cap=False)
        w.box(9.8 + x - r - .6, spring - .4, 1.7, .7, .5, TRIM)
        w.box(9.8 + x + r + .6, spring - .4, 1.7, .7, .5, TRIM)
    m.quad((-9.8, y, floor), (9.8, y, floor), (9.8, back, floor), (-9.8, back, floor), TRIM)
    m.quad((-9.8, back, floor), (9.8, back, floor), (9.8, back, top), (-9.8, back, top), SHADE)
    inner = m.wall((-9.8, back), (9.8, back))
    for x, width, h in ((-6.7, 2.3, 4.6), (0, 3.6, 5.4), (6.7, 2.3, 4.6)):
        inner.arch(9.8 + x, floor, width, h, LAMP, .06, 8 if m.detail else 4)
        if m.detail:
            for k in (-.5, 0, .5):
                inner.panel(9.8 + x + k * width * .5, floor, .1, h * .62, "5c3a2c", .1)
            inner.panel(9.8 + x, floor + h * .6, width, .12, "5c3a2c", .11)
    # Balcony floor and stone balustrade
    m.quad((-9.8, y, top), (9.8, y, top), (9.8, -39.7, top), (-9.8, -39.7, top), TRIM)
    m.box(0, y + .1, top - .5, 19.6, .7, .5, TRIM)
    m.box(0, y + .1, top + 1.0, 19.6, .5, .2, TRIM)
    if m.detail:
        for x in spread(-9.6, 9.6, 38):
            m.column(x, y + .1, top, .13, 1.0, TRIM, 5, cap=False)
    else:
        m.box(0, y + .1, top, 19.6, .12, 1.0, SHADE, top=False, bottom=False)
    for x in (-3.4, 3.4):
        m.box(x, y + .1, top, .8, .8, 1.35, TRIM)
        # Plain cloths. No emblems.
        for k, tint in ((-1, "c23a36"), (0, "eee9df"), (1, "4c8a55")):
            tip = (x + k * 1.35, y - 1.5, top + 3.6)
            m.beam((x + k * .2, y, top + 1.2), tip, .06, "e8e3d8", 4 if m.detail else 3)
            u, v = (tip[0], tip[1] + .1, tip[2] - .1), (tip[0] - k * .35, tip[1] + .95, tip[2] - 1.5)
            p = [u, v, (v[0] + .75, v[1] - .1, v[2] - .95), (u[0] + .85, u[1] - .1, u[2] - .95)]
            m.quad(*p, tint)
            m.quad(*p[::-1], tint)
    # Entrance steps
    for i in range(5):
        m.box(0, -45.0 - .36 * (i + 1), 0, 20.6, .72 * (i + 1), floor - .27 * i, TRIM if i % 2 else "bd9783", bottom=False)
    for x in (-10.9, 10.9):
        m.box(x, -46.4, 0, 1.2, 3.4, 1.9, STONE)


def hall(m):
    """The chamber: three great arches, a row of roundels and the steep roof."""
    body = box(-17.9, -39.7, 17.9, -9.3)
    m.prism(body, 0, 31, STONE, cap=False)
    y = -39.7
    w = m.wall((-17.9, y), (17.9, y))
    c = 17.9
    for x in (-6.3, 0, 6.3):
        n = 12 if m.detail else 6
        w.arch(c + x, 12.2, 5.7, 11.2, TRIM, .05, n)
        w.arch(c + x, 12.2, 4.5, 10.4, SHADE, .1, n)
        w.arch(c + x, 12.5, 4.1, 9.9, PANE if x else LAMP, .14, n)
        w.panel(c + x, 19.4, 4.4, .75, TRIM, .2)
        if m.detail:
            for k in (-.68, .68):
                w.panel(c + x + k, 12.5, .13, 6.9, FRAME, .19)
            w.panel(c + x, 16.6, 4.1, .13, FRAME, .19)
            for i in range(1, 6):
                a = pi * i / 6
                m.beam(w.pt(c + x + .5 * cos(a), 20.35 + .5 * sin(a), .19),
                       w.pt(c + x + 1.95 * cos(a), 20.35 + 1.95 * sin(a), .19), .05, FRAME, 3)
            for e in (-2.95, 2.95):
                for k in (-.27, .27):
                    m.column(*w.xy(c + x + e + k, .2), 12, .24, 7.6, TRIM, 7, cap=False)
                w.box(c + x + e, 19.5, 1.3, .7, .55, TRIM)
    w.panel(c, 23.7, 19.6, .3, TRIM, .1)
    for x in (-7.6, -4.1, 0, 4.1, 7.6):
        n = 14 if m.detail else 6
        for r, tint, out in ((1.45, TRIM, .06), (1.05, TRIM if not x else PANE, .1)):
            for i in range(n):
                a, b = tau * i / n, tau * (i + 1) / n
                m.tri(w.pt(c + x, 25.7, out), w.pt(c + x + r * cos(a), 25.7 + r * sin(a), out),
                      w.pt(c + x + r * cos(b), 25.7 + r * sin(b), out), tint if r < 1.2 or x else SHADE)
        if m.detail and x:
            w.panel(c + x, 24.65, .09, 2.1, FRAME, .13)
            w.panel(c + x, 25.65, 2.1, .09, FRAME, .13)
    w.panel(c, 27.6, 19.6, .45, TRIM, .15)
    w.panel(c, 29.3, 19.6, .3, TRIM, .15)
    # Long side walls, above and beside the lower links.
    for s, face in ((-1, WEST), (1, EAST)):
        q = side(m, body, face)
        for z in (7.9, 12, 23.2, 28.5):
            q.panel(q.length / 2, z, q.length, .4, TRIM, .12)
        for t in (-24.3, -27, -29.7, -32.4):
            d = (t + 39.7) if s > 0 else (-9.3 - t)
            opening(m, q, d, 3, 1.2, 4, False)
            opening(m, q, d, 13.6, 1.15, 7.4, True)
            opening(m, q, d, 24.6, 1.15, 2.6, True)
    eaves(m, body, 31.2)
    p, q = hip(m, grow(body, .5), 31.2, 52.4, 15.2, 15.2, "x")
    # hip() along X insets both ends, leaving the short ridge under two finials.
    for v in (p, q):
        finial(m, *v[:2], v[2], 55.4)
    # Front dormer
    d = box(-3.1, -40.0, 3.1, -31)
    m.prism(d, 30.4, 35, STONE, cap=False)
    hip(m, grow(d, .25), 35, 38.6, 0, 0, end=TRIM, ridge=False)
    e = side(m, d, SOUTH)
    coping(m, (-3.4, -40.2, 35), (3.4, -40.2, 35), 38.6, TRIM)
    grid(m, e, (1.45, 3.1, 4.75), [(32.2, 1.1, 2.0, False)])
    e.panel(3.1, 34.7, 6.2, .35, TRIM, .12)
    for x in (-3.4, 3.4):
        m.column(x, -40.0, 30.8, .4, 4.6, TRIM, 6 if m.detail else 4, upper=.3)


def tower(m, x, y, front, rose):
    lower = box(x - 4.05, y - 5.5, x + 4.05, y + 5.5)
    if front:
        m.prism(lower, 0, 15.4, STONE, TRIM)
        m.prism(grow(lower, .3), 0, 2.2, BASE, TRIM)
        for z in (7.9, 12.0, 15.3) if m.detail else ():
            m.prism(grow(lower, .2), z, z + .4, TRIM)
    r = box(x - 3.7, y - 5.1, x + 3.7, y + 5.1)
    m.prism(r, 15 if front else 28, 32.4, STONE, TRIM)
    cx, cy = .9, .9
    for px, py in r:
        shaft(m, px + (cx if px < x else -cx) * .25, py + (cy if py < y else -cy) * .25, 15.6 if front else 28, 34.0, .8)
    top = octagon(x, y, 3.5, 4.8, 1.9)
    m.prism(top, 32.4, 36.9, STONE, cap=False)
    m.prism(octagon(x, y, 3.95, 5.25, 2.1), 36.7, 37.2, BRONZE, bottom=True)
    # Elongated copper dome
    n, last, z0 = (6 if m.detail else 3), None, 37.2
    for i in range(n + 1):
        a = pi / 2 * i / n
        k = .22 + .78 * cos(a)
        ring, z = octagon(x, y, 3.65 * k, 4.95 * k, 2.0 * k), z0 + 4.7 * sin(a)
        if last:
            m.sides(last[0], last[1], ring, z, COPPER)
            if m.detail:
                for u, v in zip(last[0], ring):
                    m.beam((*u, last[1]), (*v, z), .1, VERDIGRIS, 3)
        last = ring, z
    m.prism(octagon(x, y, .85, 1.6, .5), 41.7, 42.7, BRONZE, cap=False)
    m.prism(octagon(x, y, 1.0, 1.75, .55), 42.7, 43.8, VERDIGRIS, roof=octagon(x, y, .3, .8, .15))
    walls = m.walls(top)
    for w in walls[::2]:
        opening(m, w, w.length / 2, 33.9, 1.0, 1.7, False)
    outer = EAST if x > 0 else WEST
    for face in (SOUTH, outer) if front else (outer, NORTH):
        w = side(m, r, face)
        c = w.length / 2
        w.panel(c, 22.9, w.length - 1, .4, TRIM, .1)
        w.panel(c, 31.6, w.length - 1, .5, TRIM, .1)
        if front:
            for k in (-1.45, 0, 1.45):
                opening(m, w, c + k, 17.2, .75, 4.6, True)
            b = side(m, lower, face)
            for k in (-1.05, 1.05):
                opening(m, b, b.length / 2 + k, 2.9, 1.0, 4.5, False)
                opening(m, b, b.length / 2 + k, 8.9, 1.0, 5.6, True)
        if face == SOUTH and rose:
            n = 20 if m.detail else 8
            for rad, tint, out in ((2.35, TRIM, .07), (1.95, SHADE, .11), (1.7, PANE, .15)):
                for i in range(n):
                    a, b = tau * i / n, tau * (i + 1) / n
                    m.tri(w.pt(c, 27.2, out), w.pt(c + rad * cos(a), 27.2 + rad * sin(a), out),
                          w.pt(c + rad * cos(b), 27.2 + rad * sin(b), out), tint)
            for i in range(10 if m.detail else 0):
                a = tau * i / 10
                m.beam(w.pt(c + .35 * cos(a), 27.2 + .35 * sin(a), .2),
                       w.pt(c + 1.72 * cos(a), 27.2 + 1.72 * sin(a), .2), .09, TRIM, 4)
        elif face == SOUTH:
            w.arch(c, 25.3, 3.5, 4.4, TRIM, .07, 10 if m.detail else 5)
            w.arch(c, 25.3, 2.4, 3.6, DARK, .12, 10 if m.detail else 5)
            m.box(x, r[0][1] - .5, 24.3, 7.6, 1.5, .55, TRIM)
            m.box(x, r[0][1] - 1.1, 25.6, 7.6, .25, .2, TRIM)
            for i in range(9 if m.detail else 3):
                m.box(x - 3.6 + 7.2 * i / (8 if m.detail else 2), r[0][1] - 1.1, 24.8, .2, .2, .85, TRIM)
        else:
            opening(m, w, c, 25.0, 1.6, 3.4, True)


def rear(m):
    """Stair hall north of the chamber, between two gabled blocks."""
    for x0, x1 in ((-17.9, -6.4), (6.4, 17.9)):
        r = box(x0, -9.4, x1, 10.2)
        mass(m, r, 25, bands=(8, 13))
        eaves(m, r, 25)
        hip(m, grow(r, .4), 25, 32.4, 8, 0)
        coping(m, (x0, 10.5, 25), (x1, 10.5, 25), 32.6, STONE)
        w = side(m, r, NORTH)
        grid(m, w, spread(1.2, 10.3, 3), [(3, 1.4, 3.4, False), (9, 1.4, 3.3, True), (14.5, 1.4, 3, False), (20, 1.3, 3, True)])
        w = side(m, r, WEST if x0 < 0 else EAST)
        grid(m, w, spread(2, 18, 4), [(20.4, 1.2, 2.8, False)])
    r = box(-6.4, -9.4, 6.4, 6.2)
    mass(m, r, 26)
    hip(m, box(-6.5, -9.4, 6.5, 6.4), 26, 28.2, 0, 5, tint=COPPER)
    for x in (-6.1, 6.1):
        n = 12 if m.detail else 6
        m.column(x, 8.4, 10, 1.45, 28.6, STONE, n, cap=False)
        m.lathe(x, 8.4, [(1.45, 38.4), (1.85, 39.3), (1.85, 41.4), (1.5, 41.9)], TRIM, n)
        m.column(x, 8.4, 41.3, 1.5, .4, DARK, n)


# ----------------------------------------------------------------- wings

LINK = [(3.8, 1.9, 3.5, False), (9.0, 1.9, 3.3, True)]


def west_link(m):
    r = box(-44.4, -19.4, -17.9, 6.2)
    mass(m, r, 17.6, bands=(8.0, 12.9))
    s = side(m, r, SOUTH)
    at = [4.1, 10.3, 16.3, 22.5]        # survey dormer centres
    grid(m, s, at, LINK)
    for t in at:
        for k in (-.95, .95):
            opening(m, s, t + k, 13.7, 1.2, 2.5, False)
        dormer(m, s, t, 17.2, 3.8, 3.9, 6.6, 6.2)
    s.panel(s.length / 2, 16.8, s.length, .5, TRIM, .14)
    n = side(m, r, NORTH)
    grid(m, n, spread(1, 25, 6), LINK + [(13.7, 1.6, 2.5, False)])
    for t in (6, 13, 20):
        dormer(m, n, t, 17.2, 3.2, 3.3, 5.4, 5)
    x0, x1 = -44.6, -17.9
    a, b, z = -11.6, -2.4, 24.2
    m.quad((x0, -19.8, 17.6), (x1, -19.8, 17.6), (x1, a, z), (x0, a, z), SLATE)
    m.quad((x1, 6.6, 17.6), (x0, 6.6, 17.6), (x0, b, z), (x1, b, z), SLATE)
    m.quad((x0, a, z), (x1, a, z), (x1, b, z), (x0, b, z), "8b8d8b")
    # Glazed ridge over the wing's atrium
    g = box(-41.6, -10.8, -19.8, -3.2)
    p, q = hip(m, g, z + .5, z + 2.3, 0, 0, "x", tint=SKY, end=SKY, ridge=False)
    m.prism(g, z, z + .5, VERDIGRIS, cap=False)
    m.beam(p, q, .12, VERDIGRIS, 4)
    for x in spread(-41.6, -19.8, 10) if m.detail else ():
        for y in (-10.8, -3.2):
            m.beam((x, y, z + .55), (x, -7, z + 2.35), .06, VERDIGRIS, 3)
    chimney(m, -31, 1.5, 19, 1.8, 1.0, 27)
    # Low visitor entrance of 2021, in front of the ground floor
    v = box(-44.2, -24.2, -18.1, -19.4)
    m.prism(v, 0, 1.4, "cbbfa9", cap=False)
    m.prism(v, 1.4, 3.0, glass("7f9a92"), cap=False)
    m.prism(box(-44.3, -25.0, -18.0, -19.4), 3.0, 3.4, "6b5a50", "9d9791", bottom=True)


def east_link(m):
    r = box(17.9, -20.3, 47.1, 6.1)
    mass(m, r, 17.0, bands=(8.0, 12.6))
    s = side(m, r, SOUTH)
    at = [2.4, 4.7, 8.6, 13.3, 17.4, 19.9]
    for i, t in enumerate(at):
        width = 1.9 if i in (2, 3) else 1.45
        grid(m, s, [t], [(3.8, width, 3.5, False), (9.0, width, 3.2, True)])
    grid(m, s, [2.4, 4.7, 7.6, 9.7, 12.2, 14.3, 17.4, 19.9], [(13.3, 1.35, 2.6, False)])
    n = side(m, r, NORTH)
    grid(m, n, spread(9.7, 28.6, 5), [(3.8, 1.7, 3.5, False), (8.8, 1.7, 3.2, True), (13.3, 1.7, 2.6, True)])
    o = box(17.9, -20.3, 45.4, 6.1)
    eaves(m, o, 17.0)
    a, b, c = box(17.6, -20.8, 45.9, 6.6), box(23.2, -14.4, 38.8, .2), box(27.8, -10.3, 34.2, -3.9)
    m.sides(a, 17.0, b, 22.2, SLATE)
    m.sides(b, 22.2, c, 25.2, SKY)
    m.sides(c, 25.2, [(31, -7.1)] * 4, 27.6, SLATE)
    m.edge(b, 22.2, .16, VERDIGRIS, 4 if m.detail else 3)
    if m.detail:
        m.edge(c, 25.2, .14, VERDIGRIS, 4)
        for (p, q), (u, v) in zip(zip(b, b[1:] + b[:1]), zip(c, c[1:] + c[:1])):
            for i in range(9):
                k = i / 8
                m.beam((p[0] + (q[0] - p[0]) * k, p[1] + (q[1] - p[1]) * k, 22.25),
                       (u[0] + (v[0] - u[0]) * k, u[1] + (v[1] - u[1]) * k, 25.25), .07, VERDIGRIS, 3)
        for p, q in zip(a, b):
            m.beam((*p, 17), (*q, 22.2), .11, VERDIGRIS, 4)
    finial(m, 31, -7.1, 27.6, 29.0)


def pavilion(m, sign, plan, bay, eave, apex, peak):
    """The high corner pavilions that close the south front."""
    west = sign < 0
    mass(m, plan, eave, bands=(8.0, 17.6), foot=2.4)
    x0, x1 = plan[0][0], plan[1][0]
    y0, y1 = plan[0][1], plan[2][1]
    b0, b1, front = bay
    b = box(b0, front, b1, y0 + 9)
    mass(m, b, eave + 1.5, bands=(8.0,), foot=2.4)
    w = side(m, b, SOUTH)
    c = w.length / 2
    grid(m, w, (c - 2.1, c + 2.1), [(3.2, 1.8, 3.9, False)])
    if west:
        for k in (-2.0, 2.0):
            w.arch(c + k, 9.2, 3.3, 8.0, TRIM, .04, 8 if m.detail else 4)
            for d in (-.72, .72):
                opening(m, w, c + k + d, 9.5, 1.15, 2.7, False, out=.03)
                opening(m, w, c + k + d, 13.2, 1.15, 2.9, True, out=.03)
        grid(m, w, [c + k for k in (-2.7, -.9, .9, 2.7)], [(18.6, 1.1, 2.0, False)])
        grid(m, w, [c + k for k in (-2.8, -1.4, 0, 1.4, 2.8)], [(22.6, .95, 2.0, True)])
        w.panel(c, 21.7, w.length, .35, TRIM, .12)
    else:
        grid(m, w, (c - 2.1, c + 2.1), [(9.4, 1.7, 2.9, False), (13.5, 1.7, 3.0, True)])
        grid(m, w, (c - 2.2, c, c + 2.2), [(18.5, 1.5, 4.8, True)])
    eaves(m, plan, eave)
    p, q = hip(m, grow(plan, .5), eave, peak, 9.4, 8.0)
    for v in (p, q):
        finial(m, *v[:2], v[2], peak + 1.5)
    hip(m, box(b0, front, b1, y0 + 9), eave + 1.5, apex, 0, 0, ridge=False)
    coping(m, (b0, front, eave + 1.5), (b1, front, eave + 1.5), apex + .1, TRIM)
    w.panel(c, eave + 2.6, 3.6, .35, TRIM, .06)
    for x in (b0, b1):
        shaft(m, x, front, 8.4, eave + 2.6)
    # Side walls
    floors = [(3.2, 1.6, 3.9, False), (9.4, 1.4, 2.8, False), (13.3, 1.4, 3.1, True), (18.7, 1.4, 2.2, False)]
    outer = side(m, plan, WEST if west else EAST)
    inner = side(m, plan, EAST if west else WEST)
    grid(m, outer, spread(2.4, 19.2, 5), floors)
    grid(m, inner, spread(1.4, 11, 3) if west else [19.4], floors)


def range_(m, sign):
    """The long north-south ranges, with cross gables and north pavilions."""
    f = (lambda a, b: (a, b)) if sign > 0 else (lambda a, b: (-b, -a))
    outer, inner = (EAST, WEST) if sign > 0 else (WEST, EAST)

    def plan(a, y0, b, y1):
        a, b = f(a, b)
        return box(a, y0, b, y1)

    floors = [(3.4, 1.6, 3.5, False), (8.8, 1.6, 3.3, True), (13.7, 1.5, 2.6, False)]
    r = plan(44.1, -10.3, 62.1, 32.2)
    mass(m, r, 18.0, bands=(8.0, 12.9))
    eaves(m, r, 18.0)
    hip(m, grow(r, .4), 18.0, 26.4, .01, .01)
    w = side(m, r, outer)
    run = [t if sign > 0 else 42.5 - t for t in (19.2, 23.6, 28.0, 32.0)]
    grid(m, w, run, floors)
    for t in run:
        dormer(m, w, t, 17.6, 3.0, 3.0, 5.2, 4.6)
    w = side(m, r, inner)
    run = [t if sign < 0 else 42.5 - t for t in (18.6, 22.4, 26.2, 30.0)]
    grid(m, w, run, floors)
    if sign < 0:
        for t in run:
            dormer(m, w, t, 17.6, 2.8, 2.8, 4.8, 4.6)
    # Cross gable behind the carriage porch
    g = plan(53, -10.3, 65.05, 5.7)
    mass(m, g, 18.6, bands=(8.0,))
    hip(m, g, 18.6, 27.4, 0, 0, "x")
    w = side(m, g, outer)
    x = sign * 65.05
    coping(m, (x, -10.3, 18.6), (x, 5.7, 18.6), 27.5, TRIM)
    c = w.length / 2
    grid(m, w, (c - 5.2, c + 5.2), [(10, 1.6, 3.2, False), (14.4, 1.6, 2.8, True)])
    opening(m, w, c, 10, 2.0, 3.4, False)
    opening(m, w, c, 15.2, 2.0, 5.6, True)
    grid(m, w, (c - 3, c + 3), [(18.8, 1.2, 1.8, False)])
    # Carriage porch
    porch = plan(65.1, -10.2, 74.5, 1.2)
    m.prism(porch, 0, 8.0, STONE, "8d8f8c")
    m.prism(grow(porch, .25), 6.9, 7.3, TRIM)
    parapet(m, porch, 8.0, 9.0, TRIM)
    for face in (SOUTH, outer, NORTH):
        q = side(m, porch, face)
        n = 10 if m.detail else 5
        q.arch(q.length / 2, .1, 6.6, 6.1, TRIM, .06, n)
        q.arch(q.length / 2, .1, 5.2, 5.4, DARK, .1, n)
    # North pavilion
    p = plan(41.4, 22.6, 64.7, 41.7)
    mass(m, p, 20.4, bands=(8.0, 12.9))
    eaves(m, p, 20.4)
    hip(m, grow(p, .5), 20.4, 29.0, 9.4, 9.4, "x")
    tall = [(3.0, 1.5, 3.6, False), (8.9, 1.5, 3.2, False), (13.5, 1.5, 2.8, False)]
    w = side(m, p, outer)
    grid(m, w, spread(1.5, 17.6, 4), floors)
    dormer(m, w, w.length / 2, 19.6, 8.0, 3.2, 8.0, 8)
    b = plan(41.4, 32.1, 55.8, 44.2)
    mass(m, b, 21.0, bands=(8.0,))
    hip(m, b, 21.0, 31.0, 0, .01)
    n = side(m, b, NORTH)
    coping(m, (b[2][0], 44.2, 21), (b[3][0], 44.2, 21), 31.1, TRIM)
    c = n.length / 2
    grid(m, n, (c - 5, c - 1.5, c + 1.5, c + 5), tall)
    grid(m, n, (c - 2.4, c, c + 2.4), [(18.0, 1.3, 2.4, True)])
    grid(m, n, (c - .9, c + .9), [(23.4, .9, 2.0, True)])
    n = side(m, p, NORTH)
    grid(m, n, (4.6,) if sign > 0 else (n.length - 4.6,), tall)
    for x, y, top in ((43.2, 42.6, 33.5), (59.2, 40.6, 31.5)):
        chimney(m, sign * x, y, 19, 1.3, 2.4, top)
    # Round stair turret toward the court
    n = 14 if m.detail else 8
    x, y = sign * 41.4, 32
    m.column(x, y, 0, 4.15, 19.4, STONE, n, cap=False)
    for z in (8, 12.9, 18.9) if m.detail else (18.9,):
        m.column(x, y, z, 4.35, .45, TRIM, n)
    m.column(x, y, 19.4, 4.6, 5.2, SLATE, n, upper=0)
    for i in range(3):
        a = (pi if sign > 0 else 0) + (i - 1) * .9
        ca, sa = cos(a), sin(a)
        o = (x + 4.15 * ca, y + 4.15 * sa)
        q = m.wall((o[0] + sa * 1.2, o[1] - ca * 1.2), (o[0] - sa * 1.2, o[1] + ca * 1.2))
        grid(m, q, (1.2,), floors)


def junction(m):
    """Copper roof where the east link meets its range, and the inner turret."""
    r = box(38.6, -10.2, 53.6, 6.2)
    m.prism(r, 16.5, 19.0, COPPER, cap=False)
    p, q = hip(m, r, 19.0, 30.2, 6.8, 6.8, tint=COPPER)
    for v in (p, q):
        finial(m, *v[:2], v[2], 31.2)
    a = box(40.2, -27.3, 47, -20.2)
    mass(m, a, 19.6, bands=(8.0, 12.6, 16.2))
    eaves(m, a, 19.6)
    hip(m, grow(a, .4), 19.6, 23, 3.7, .01, ridge=False)
    chimney(m, 43.2, -22, 20, 1.8, 1.2, 26.4)
    chimney(m, 57.4, -22, 24, 1.8, 1.2, 34.5)
    floors = [(3.6, 1.1, 3.8, False), (9, 1.1, 3.0, True), (13.6, 1.1, 2.1, False), (16.9, 1.1, 1.8, False)]
    grid(m, side(m, a, SOUTH), (1.3, 3.2), floors)
    grid(m, side(m, a, WEST), (2.6, 4.6), floors)
    # Filler against the court
    mass(m, box(37.4, 6, 44.2, 8.1), 17)
    m.quad((44.2, 8.4, 17), (37.2, 8.4, 17), (37.2, 5.9, 18), (44.2, 5.9, 18), SLATE)
    # West junction: a small glazed lantern
    m.box(-47.6, -1, 21, 6.5, 6, 4.6, COPING, top=SKY)


def parapet(m, r, z, top, tint, t=.5):
    inner = grow(r, -t)
    m.sides(r, z, r, top, tint)
    m.cap(r, top, tint, holes=(inner[::-1],))
    m.sides(inner[::-1], z, inner[::-1], top, tint)


# ------------------------------------------------------------ north wing

def north_wing(m):
    main, neck = box(-18.4, 41.1, 19.0, 75.6), box(-15.7, 31.8, 15.7, 41.1)
    bands = (6.7, 11.6)
    for r in (neck, main):
        mass(m, r, 22.6, RED, bands, RED_TRIM)
        m.prism(grow(r, .3), 21.5, 22.2, RED_TRIM, cap=False)
    m.cap(main, 21.9, DECK)
    m.cap(neck, 21.9, DECK)
    parapet(m, main, 21.9, 23.1, COPING, .7)
    parapet(m, neck, 21.9, 23.1, COPING, .7)
    floors = [(2.6, 1.6, 3.1, False), (7.8, 1.6, 2.9, False), (12.6, 1.5, 3.2, False), (17.2, 1.5, 3.6, True)]
    n = 77.9
    for x0, x1 in ((-17.4, -6.1), (6.7, 18.0)):
        r = box(x0, 75.6, x1, n)
        mass(m, r, 22.6, RED, bands, RED_TRIM)
        m.prism(grow(r, .4), 21.5, 22.3, RED_TRIM, VERDIGRIS)
        grid(m, side(m, r, NORTH), spread(.9, 10.4, 3), floors, RED_TRIM)
    # Centre: tall triple bay below an arcaded gable
    w = m.wall((6.7, 75.7), (-6.1, 75.7))
    c = w.length / 2
    for k in (-3.7, 0, 3.7):
        w.arch(c + k, 11.9, 3.5, 9.5, RED_TRIM, .06, 8 if m.detail else 4)
        for z in (12.4, 16.6):
            opening(m, w, c + k, z, 2.6, 3.0, False, RED_TRIM, .06)
    grid(m, w, (c - 4.9, c + 4.9), [(8.0, 1.5, 1.6, False)], RED_TRIM)
    m.quad(w.pt(0, 21.5, 0), w.pt(w.length, 21.5, 0), w.pt(w.length, 24.2, 0), w.pt(0, 24.2, 0), RED)
    m.tri(w.pt(0, 24.2), w.pt(w.length, 24.2), w.pt(c, 26.3), RED)
    m.quad(w.pt(w.length, 21.9, -.7), w.pt(0, 21.9, -.7), w.pt(0, 24.2, -.7), w.pt(w.length, 24.2, -.7), RED)
    m.tri(w.pt(w.length, 24.2, -.7), w.pt(0, 24.2, -.7), w.pt(c, 26.3, -.7), RED)
    for a in (0, w.length):
        m.beam(w.pt(a, 24.2, -.35), w.pt(c, 26.3, -.35), .5, RED_TRIM, 4)
    for s in (.7, c, w.length - .7):
        m.box(*w.xy(s, -.35), 23.8 if s != c else 26, 1.5, 1.0, 1.1, RED)
    if m.detail:
        for k in range(-3, 4):
            w.arch(c + k * 1.35, 22.6, .8, 2.2 - .25 * abs(k), SHADE, .06, 6)
    # Entrance arch, blank shield omitted, with a balustraded balcony
    m.box(.3, 76.5, 0, 12.4, 1.8, 6.6, RED)
    m.box(.3, 77.2, 6.6, 12.4, .4, .9, RED_TRIM)
    d = m.wall((6.5, 77.4), (-5.9, 77.4))
    c = d.length / 2
    q = 12 if m.detail else 5
    d.arch(c, 1, 6.6, 5.4, RED_TRIM, .05, q)
    d.arch(c, 1, 4.4, 4.3, DARK, .1, q)
    d.panel(c, 1.1, 2.0, 2.9, LAMP, .14)
    for k in (-4.7, 4.7):
        d.arch(c + k, 1.2, 2.2, 3.4, RED_TRIM, .05, q // 2 + 1)
        d.arch(c + k, 1.3, 1.4, 2.8, PANE, .1, q // 2 + 1)
    for i in range(4):
        m.box(.3, 77.4 + .4 * (i + 1), 0, 9.6, .8 * (i + 1), 1 - .24 * i, RED_TRIM, bottom=False)
    # Side walls and round bays
    for s, face in ((-1, WEST), (1, EAST)):
        w = side(m, main, face)
        at = [y - 41.1 if s > 0 else 75.6 - y for y in (43.6, 47, 63.4, 66.6, 69.8, 73)]
        grid(m, w, at, floors, RED_TRIM)
        grid(m, side(m, neck, face), spread(1, 8.6, 2), floors, RED_TRIM)
        x, y, r = (19.0 if s > 0 else -18.4), 55.2, 4.7
        k = 16 if m.detail else 10
        m.column(x, y, 0, r + .3, 2, RED, k)
        m.column(x, y, 2, r, 21, RED, k, cap=DECK)
        for z in (6.7, 11.6, 21.5) if m.detail else (21.5,):
            m.column(x, y, z, r + .25, .5, RED_TRIM, k)
        m.lathe(x, y, [(r + .1, 23), (r + .1, 23.5), (r - .5, 23.5)], COPING, k)
        for i in (-1, 0, 1):
            a = (0 if s > 0 else pi) + i * .85
            ca, sa = cos(a), sin(a)
            o = (x + r * ca, y + r * sa)
            q = m.wall((o[0] + sa * 1.4, o[1] - ca * 1.4), (o[0] - sa * 1.4, o[1] + ca * 1.4))
            grid(m, q, (1.4,), floors, RED_TRIM)
        m.box(x - s * .4, y, 23.0, .8, 8.6, 1.5, RED)
    grid(m, side(m, neck, SOUTH), (2.4, 5.4, 8.4, 23, 26, 29), floors, RED_TRIM)
    # Copper rimmed light well with plant
    o, i = box(-7.6, 39.6, 3.2, 68.6), box(-5.4, 41.8, 1.0, 66.4)
    m.sides(o, 21.9, i, 24.6, COPPER)
    m.sides(i[::-1], 22.0, i[::-1], 24.6, SHADE)
    m.cap(i, 22.0, "5f5d5a")
    m.box(-2.2, 47, 22, 5, 7.6, 2.0, metal("d5d8d6"))
    m.box(-2.2, 63.6, 22, 5, 3, 2.1, metal("dfe1de"))
    for x in (-3.4, -1.0):
        for y in (45.2, 48.8):
            m.column(x, y, 24, 1.0, .25, metal("6f7674"), 10 if m.detail else 5)
    hip(m, box(-6.4, 70, -1.4, 75), 22, 24.8, 0, 0, tint=COPPER, end=COPPER, ridge=False)
    hip(m, box(3.6, 32.8, 9.8, 38.2), 22, 25, 0, 0, tint=COPPER, end=COPPER, ridge=False)
    for x, y in ((-12.6, 69.4), (12.2, 68), (9.4, 42.6)):
        m.box(x, y, 21.9, 2, 2, .8, COPING, top=SKY)
    # Covered link back to the main stair
    k = box(-3.7, 6.2, 3.2, 31.8)
    mass(m, k, 14.6, RED, (6.7,), RED_TRIM)
    m.cap(k, 14.2, DECK)
    m.prism(grow(k, .15), 14.2, 14.7, COPING, DECK)
    for face in (EAST, WEST):
        grid(m, side(m, k, face), spread(5, 25, 5), [(2.6, 1.7, 3, False), (8.4, 1.7, 3.4, False)], RED_TRIM)


def ground(m):
    """Lawns between the wings and a paved apron under the entrance steps. The map supplies the court and drives."""
    for x0, x1, y1 in ((-44.2, -19, -25), (19, 40, -20.4)):
        m.quad((x0, -34, .12), (x1, -34, .12), (x1, y1, .12), (x0, y1, .12), "a9c987")
    m.quad((-12, -49.6, .12), (12, -49.6, .12), (12, -44.6, .12), (-12, -44.6, .12), "b9b0a4")


def build(m):
    ground(m)
    portico(m)
    hall(m)
    for x in (-13.85, 13.85):
        tower(m, x, -39.2, True, x < 0)
        tower(m, x, -14.8, False, False)
    rear(m)
    west_link(m)
    east_link(m)
    pavilion(m, -1, box(-60.9, -31.5, -44.4, -10.1), (-56.9, -48.4, -33.5), 22.8, 32.4, 35.4)
    pavilion(m, 1, box(44.5, -31.6, 61.0, -10.2), (48.5, 57.0, -33.6), 22.2, 31.6, 34.6)
    range_(m, -1)
    range_(m, 1)
    junction(m)
    north_wing(m)
    for x, y, z, r in ((-6.7, -46.5, 3, 6), (0, -46.5, 3.5, 7), (6.7, -46.5, 3, 6), (0, -43, 14, 9),
                       (-14, -47, 4, 8), (14, -47, 4, 8), (-52.6, -36, 3, 7), (52.7, -36, 3, 7), (.3, 80, 3, 6)):
        m.light(x, y, z, r, "ffc98c")
