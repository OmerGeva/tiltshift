"""First Presbyterian Church in Philadelphia, 1872, with its 1900 tower and
the attached parish house.

The origin is on the nave ridge beside the transepts. Walnut Street is on the
negative Y side and 21st Street on the positive X side. Plan, roof planes and
heights follow federal lidar. Openings and ornament are original estimates.
"""
from math import acos, cos, hypot, pi, sin, tau

import mapbox_earcut as earcut
import numpy as np

from art import ashlar, circle, glass, metal, rectangle, shingle, standing_seam, warm

PLACE = dict(
    name="First Presbyterian Church in Philadelphia",
    at=[-75.17559543, 39.95038],
    angle=170.7,
    group="attraction",
    view=[2, -8, 14, 18.8, 48, 173],
    detail=60,
    replace=[[[-5.9, -30.5], [4.6, -30.5], [4.6, -31.2], [11.7, -31.2], [11.7, -23.8],
              [10.1, -23.8], [10.1, -7.2], [10.9, -7.2], [10.9, 11], [8.7, 11], [8.7, 21.3],
              [11.9, 22.5], [11.9, 27.2], [9.4, 29.9], [-8.7, 29.9], [-8.7, 18.2],
              [-11.5, 18.2], [-11.5, 3], [-10.8, 3], [-10.8, -7.2], [-10.1, -7.2],
              [-10.1, -29.8], [-5.9, -29.8]]],
    lot=dict(ground=[[-12, -33], [13.1, -33], [13.1, 30.6], [-12, 30.6]], surface="plaza"),
)

STONE = ashlar("a78a7b")            # rock-faced Trenton stone
WARM = ashlar("977a69")             # the same stone on the parish house
DRESSED = "7f6258"                  # smooth brown trim and copings
BASE = ashlar("b9aa98")             # granite foundation
CREAM = "d5c5a2"
PINK = "b9796c"
CARVED = "b7a287"                    # weathered cream stone
SLATE = shingle("5f6b75")
PALE = shingle("7c858a")
COPPER = standing_seam("839c8c")
GUTTER = metal("7b9486")
FLAT = "a5a8a7"
PAVE = "bdb7ad"
OAK = "4b342b"
IRON = metal("2b2d30")
LOUVER = "5b8478"
DARK = "39363a"
PANE = glass("46525f")
LAMP = warm("46525f")               # the same glass by day, lit at night

EAVE, RIDGE = 14.1, 24.2
TX, TY = 8.05, -27.5                # centre of the tower
TURN = -1                           # the visible slopes face away from the ridge


def pointed(s, z, w, h, n):
    """Outline of an equilateral-type pointed opening, counterclockwise."""
    rise = min(.95 * w, .62 * h)
    r = (rise * rise + w * w / 4) / w
    top = acos((r - w / 2) / r)
    right = [(s + w / 2 - r + r * cos(top * i / n), z + h - rise + r * sin(top * i / n))
             for i in range(n + 1)]
    left = [(2 * s - u, v) for u, v in right[-2::-1]]
    return [(s - w / 2, z), (s + w / 2, z)] + right + left


def disc(s, z, r, n):
    return [(s + r * cos(tau * i / n), z + r * sin(tau * i / n)) for i in range(n)]


def sheet(w, ring, tint, out=0, holes=()):
    """A flat face on a wall, optionally pierced by openings."""
    pts = list(ring) + [p for h in holes for p in h]
    ends = np.cumsum([len(ring)] + [len(h) for h in holes], dtype=np.uint32)
    cells = earcut.triangulate_float64(np.array(pts, dtype=np.float64), ends).reshape(-1, 3)
    for tri in cells:
        a, b, c = (pts[i] for i in tri)
        if (b[0] - a[0]) * (c[1] - a[1]) < (b[1] - a[1]) * (c[0] - a[0]):
            b, c = c, b
        w.model.tri(*[w.pt(u, v, out) for u, v in (a, b, c)], tint)


def reveal(w, ring, near, far, tint):
    """The inner sides of an opening, facing its centre."""
    for (a, za), (b, zb) in zip(ring, ring[1:] + ring[:1]):
        w.model.quad(w.pt(a, za, near), w.pt(a, za, far), w.pt(b, zb, far), w.pt(b, zb, near), tint)


def lancet(m, w, s, z, width, h, lit=False, lights=1, trim=DRESSED, frame=.2, hood=None):
    n = 4 if m.detail else 2
    pane = LAMP if lit else PANE
    if m.detail and hood:
        sheet(w, pointed(s, z + .5 * h, width + 4 * frame, h * .5 + 2.2 * frame, n), hood, .035)
    if m.detail:
        sheet(w, pointed(s, z - frame, width + 2 * frame, h + 2.1 * frame, n), trim, .075)
    if m.detail and lights == 2:
        # Two pointed lights and a round eye, cut through a pale stone head.
        rise = min(.95 * width, .62 * h)
        sheet(w, pointed(s, z, width, h, n), CREAM, .115)
        for d in (-.245, .245):
            sheet(w, pointed(s + d * width, z + .06, width * .4, h - rise * .72, 3), pane, .155)
        sheet(w, disc(s, z + h - rise * .5, width * .2, 8), pane, .155)
    else:
        sheet(w, pointed(s, z, width, h, n), pane, .115)


def coped(m, a, b, z0, z1, peak, stone, thick=.75, lift=.12):
    """A gable wall rising above the roof behind it, with a stone coping."""
    w = m.wall(a, b)
    L = w.length
    for out, seq in ((0, 1), (-thick, -1)):
        ring = [(0, z0), (L, z0), (L, z1), (L / 2, peak), (0, z1)]
        if seq == 1:
            sheet(w, ring, stone, 0)
        else:
            pts = [w.pt(u, max(v, z1 - 1.5), out) for u, v in ring]
            m.quad(pts[4], pts[2], pts[1], pts[0], stone)
            m.tri(pts[3], pts[2], pts[4], stone)
    for s0, s1 in ((L + .12, L / 2), (L / 2, -.12)):
        za, zb = (z1 - .1, peak) if s0 > s1 and s1 == L / 2 else (peak, z1 - .1)
        o, i = .14, -thick - .1
        m.quad(w.pt(s0, za + lift, o), w.pt(s0, za + lift, i), w.pt(s1, zb + lift, i),
               w.pt(s1, zb + lift, o), DRESSED)
        d = .42
        m.quad(w.pt(s0, za - d, o), w.pt(s0, za + lift, o), w.pt(s1, zb + lift, o),
               w.pt(s1, zb - d, o), DRESSED)
    for s in (0, L):
        w.box(s, z0, .3, thick, z1 - z0 + .05, stone, -thick / 2)
    return w


def slope(m, pts, tint):
    """One roof plane. Its vertices are ordered to face the sky."""
    a, b, c = pts[:3]
    if (b[0] - a[0]) * (c[1] - a[1]) < (b[1] - a[1]) * (c[0] - a[0]):
        pts = pts[::-1]
    for i in range(1, len(pts) - 1):
        m.tri(pts[0], pts[i], pts[i + 1], tint)


def crest(m, a, b, z, step=1.0):
    """Terracotta ridge tiles with small upright knobs."""
    L = hypot(b[0] - a[0], b[1] - a[1])
    ang = np.arctan2(b[1] - a[1], b[0] - a[0])
    m.box((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, z - .1, L, .26, .22, "a98a7d", ang, bottom=False)
    if m.detail:
        n = max(1, round(L / step))
        for i in range(n):
            t = (i + .5) / n
            m.box(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, z + .12, .26, .12, .2,
                  "a98a7d", ang, bottom=False)


def buttress(m, w, s, z0, z1, width, depth, stone=STONE):
    """Two weathered stages, the upper one half as deep."""
    k = z0 + (z1 - z0) * .56
    for lo, hi, d, up in ((z0, k, depth, depth * .52), (k, z1, depth * .52, .05)):
        cut = hi - (d - up) * 1.5
        l, r = s - width / 2, s + width / 2
        m.quad(w.pt(l, lo, d), w.pt(r, lo, d), w.pt(r, cut, d), w.pt(l, cut, d), stone)
        m.quad(w.pt(l, cut, d), w.pt(r, cut, d), w.pt(r, hi, up), w.pt(l, hi, up), DRESSED)
        for e, order in ((l, 1), (r, -1)):
            p = [w.pt(e, lo, 0), w.pt(e, lo, d), w.pt(e, cut, d), w.pt(e, hi, up), w.pt(e, hi, 0)]
            p = p[::order]
            for i in range(1, 4):
                m.tri(p[0], p[i], p[i + 1], stone)


def finial(m, x, y, z, h, r):
    """A stem and four leafy arms, kept in both levels of detail."""
    m.column(x, y, z, r * .32, h * .5, DRESSED, 5, r * .24, cap=False)
    for a in (0, pi / 2) if m.detail else (0,):
        m.box(x, y, z + h * .2, 2 * r, r * .5, h * .26, DRESSED, a + pi / 4)
    m.column(x, y, z + h * .46, r * .3, h * .3, DRESSED, 5, r * .42, cap=False)
    m.column(x, y, z + h * .76, r * .42, h * .24, DRESSED, 5, 0)


def pinnacle(m, x, y, z, r, lantern, cornice, spire, top, arms):
    """An octagonal open lantern, its projecting cornice and a stone spire."""
    n, ph = 8 if m.detail else 6, pi / 8
    m.column(x, y, z, r * 1.08, .35, DRESSED, n, phase=ph)
    m.column(x, y, z + .3, r, lantern - z - .3, STONE, n, cap=False, phase=ph)
    m.column(x, y, lantern, r, cornice - lantern, CARVED, n, cap=False, upper=r * 1.42, phase=ph)
    m.column(x, y, cornice, r * 1.5, .22, DRESSED, n, phase=ph)
    m.column(x, y, cornice + .22, r * 1.08, spire - cornice - .22, DRESSED, n, upper=r * .16,
             cap=False, phase=ph)
    finial(m, x, y, spire - .1, top - spire + .1, arms)
    ring = circle(x, y, r, n, ph)
    if m.detail:
        for w in m.walls(ring):
            sheet(w, pointed(w.length / 2, z + .75, w.length * .5, (lantern - z) - .85, 3), DARK, .04)


def nave(m):
    a = [(5.9 * cos(pi * i / 5), 2.5 + 5.9 * sin(pi * i / 5)) for i in range(6)]
    body = [(-5.9, -30.5), (5.9, -30.5)] + a
    m.prism(body, 0, EAVE, STONE, cap=False)
    m.prism([(x * 1.02, y) for x, y in body[:2]] + [(x * 1.02, 2.5 + (y - 2.5) * 1.02) for x, y in a],
            0, 1.5, BASE)
    e, z = 5.78, EAVE + .02
    for s in (-1, 1):
        slope(m, [(s * e, -29.8, z), (s * e, 2.5, z), (0, 2.5, RIDGE), (0, -29.8, RIDGE)], SLATE)
        m.box(s * 6.02, -13.6, EAVE - .32, .5, 32.2, .36, GUTTER)
    eave = [(5.78 * cos(pi * i / 5), 2.5 + 5.78 * sin(pi * i / 5)) for i in range(6)]
    for p, q in zip(eave, eave[1:]):
        slope(m, [(*p, z), (*q, z), (0, 2.5, RIDGE)], SLATE)
        w = m.wall(p, q)
        w.box(w.length / 2, EAVE - .32, w.length + .3, .5, .36, GUTTER, .3)
    crest(m, (0, -29.6), (0, 2.5), RIDGE)
    m.column(0, 2.5, RIDGE, .16, .9, DRESSED, 5, 0)

    # Five tall windows light the chancel.
    for i, w in enumerate(m.walls(body)[2:7]):
        lancet(m, w, w.length / 2, 7.4, 1.9, 5.3, i in (1, 2), 2, CREAM)
        if i < 4:
            buttress(m, w, w.length, 0, 12.6, .7, .8)
    # Paired clerestory lights above each aisle bay.
    for side in (-1, 1):
        w = m.wall((-5.9, -7.2), (-5.9, -30.5)) if side < 0 else m.wall((5.9, -23.8), (5.9, -7.2))
        bays = [2.1 + 4.13 * i for i in range(5 if side < 0 else 4)]
        for i, s in enumerate(bays):
            for d in (-.62, .62):
                lancet(m, w, s + d, 9.9, .82, 3.3, (i + side) % 4 == 2, 1, CREAM, .13)


def aisles(m):
    for side, y0 in ((1, -23.8), (-1, -25.2)):
        x0, x1 = 5.9, 10.0
        a, b = ((x1, y0), (x1, -7)) if side > 0 else ((-x1, -7), (-x1, y0))
        w = m.wall(a, b)
        L = w.length
        w.panel(L / 2, 0, L, 7.0, STONE, 0)
        w.box(L / 2, 0, L, .3, 1.5, BASE, .1)
        w.box(L / 2, 6.78, L, .42, .26, GUTTER, .12)
        slope(m, [(side * x1, y0, 7.05), (side * x1, -7, 7.05), (side * x0, -7, 9.2),
                  (side * x0, y0, 9.2)], COPPER)
        n = 4
        for i in range(n):
            s = L * (i + .5) / n
            lancet(m, w, s, 2.35, 1.3, 3.75, i == (1 if side > 0 else 2), 2, DRESSED, .22)
            if i or side < 0:
                buttress(m, w, L * i / n + (.4 if not i else 0), 0, 6.3, .75, .85)
    # The slate bay behind the northeast turret.
    x0, x1, y0, y1 = -10.1, -5.9, -29.8, -25.2
    m.prism([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], 0, 7.05, STONE, cap=False)
    m.box(-8, -27.5, 0, 4.4, 4.8, 1.5, BASE)
    a, b = (-8.4, -27.5, 8.8), (-5.9, -27.5, 8.8)
    slope(m, [(x0 - .15, y0 - .15, 7.05), (x1, y0 - .15, 7.05), b, a], SLATE)
    slope(m, [(x0 - .15, y1, 7.05), (x1, y1, 7.05), b, a], SLATE)
    slope(m, [(x0 - .15, y0 - .15, 7.05), (x0 - .15, y1, 7.05), a], SLATE)
    w = m.wall((x0, y0), (x1, y0))
    lancet(m, w, 1.9, 2.5, 1.1, 3.3, False, 1, DRESSED)


def transepts(m):
    y, half, peak, low = -2.05, 5.0, 19.25, 11.2
    for side in (-1, 1):
        x1 = 10.85
        plan = [(4.5, y - half), (x1 - .4, y - half), (x1 - .4, y + half), (4.5, y + half)]
        if side < 0:
            plan = [(-a, b) for a, b in plan[::-1]]
        m.prism(plan, 0, low, STONE, cap=False)
        a, b = (side * x1, y - side * half), (side * x1, y + side * half)
        w = coped(m, a, b, 0, low + .5, peak + .45, STONE, .8)
        w.box(half, 0, 2 * half + .5, .3, 1.5, BASE, .1)
        k = (RIDGE - peak) / (RIDGE - EAVE) * 5.78
        v = (peak - EAVE) / (peak - low) * half
        for s in (-1, 1):
            slope(m, [(side * x1 - side * .75, y + s * (half + .2), low - .1), (side * 5.8, y + s * (half + .2), low - .1),
                      (side * 5.8, y + s * v, EAVE), (side * k, y, peak),
                      (side * x1 - side * .75, y, peak)], SLATE)
            m.box(side * 8.0, y + s * (half + .3), low - .38, 4.1, .35, .28, GUTTER)
        crest(m, (side * (k + .2), y), (side * (x1 - .8), y), peak)
        # A rose over an arcaded window.
        n = 16 if m.detail else 10
        if m.detail:
            sheet(w, disc(half, 11.6, 2.15, n), DRESSED, .06)
            sheet(w, disc(half, 11.6, 1.8, n), CREAM, .10)
        sheet(w, disc(half, 11.6, 1.62, n), LAMP if side > 0 else PANE, .14)
        if m.detail:
            for i in range(8):
                t = tau * i / 8
                p = [(half + r * cos(t + d), 11.6 + r * sin(t + d))
                     for r, d in ((.5, -.12), (1.62, -.04), (1.62, .04), (.5, .12))]
                m.quad(*[w.pt(u, q, .18) for u, q in p], CREAM)
            sheet(w, disc(half, 11.6, .55, 8), CREAM, .20)
            sheet(w, disc(half, 11.6, .34, 8), PANE, .24)
            w.box(half, 7.55, 2 * half - 1.6, .24, .28, CREAM, .1)
            w.box(half, 2.1, 6.0, .3, .22, DRESSED, .1)
        for i in range(5):
            lancet(m, w, half + (i - 2) * 1.08, 2.6, .76, 3.2, side > 0 and i in (1, 2), 1, CREAM, .12)
        for s in (.45, 2 * half - .45):
            buttress(m, w, s, 0, 9.4, .85, .8)
        w.panel(half, 16.3, .3, 1.3, DARK, .05)


def front(m):
    """The Walnut Street gable, its great window, turret and porch."""
    y = -30.6
    w = coped(m, (-5.9, y), (5.9, y), 14.1, 15.0, 25.3, STONE, .8)
    m.box(0, y + .4, 25.1, .85, 1.0, .75, DRESSED)
    m.column(0, y + .4, 25.85, .5, .35, DRESSED, 6, .08)
    c = 5.9
    w.panel(c, 1.4, 11.8, 12.8, STONE, .0)
    w.box(c, 8.35, 11.8, .5, .35, DRESSED, .1)
    # Four lights, with three foiled circles in the head.
    n = 7 if m.detail else 4
    if m.detail:
        sheet(w, pointed(c, 13.0, 6.1, 5.6, n), PINK, .035)
    sheet(w, pointed(c, 9.4, 5.3, 8.8, n), DRESSED, .07)
    sheet(w, pointed(c, 9.6, 4.5, 8.1, n), CREAM if m.detail else PANE, .11)
    for i in range(4):
        s = c + (i - 1.5) * 1.08
        if m.detail:
            sheet(w, pointed(s, 9.75, .86, 4.6, 3), LAMP if i in (0, 2) else PANE, .16)
        elif i in (0, 2):
            w.panel(s, 9.75, .86, 3.9, LAMP, .16)
    if m.detail:
        for s, z, r in ((-1.03, 14.6, .78), (1.03, 14.6, .78), (0, 16.0, .7)):
            sheet(w, disc(c + s, z, r, 10), DRESSED, .15)
            sheet(w, disc(c + s, z, r * .84, 10), PANE, .19)
    # The small arcaded opening high in the gable.
    if m.detail:
        sheet(w, pointed(c, 19.3, 2.5, 3.6, 4), DRESSED, .06)
        w.box(c, 19.15, 2.7, .35, .2, DRESSED, .1)
    sheet(w, pointed(c, 19.5, 2.0, 3.0, 4 if m.detail else 2), DARK, .10)
    if m.detail:
        for i in range(5):
            w.panel(c - .92 + .46 * i, 19.5, .11, 1.35, CREAM, .15)
        w.panel(c, 20.8, 1.9, .12, CREAM, .155)
        for s, z in ((-.43, 21.25), (.43, 21.25), (0, 21.85)):
            sheet(w, disc(c + s, z, .3, 7), CREAM, .14)
            sheet(w, disc(c + s, z, .2, 7), DARK, .18)

    # Stair turret at the northeast corner.
    x, v = -5.35, -30.1
    k, ph = (8, pi / 8) if m.detail else (6, pi / 8)
    m.column(x, v, 0, 1.7, 1.9, BASE, k, upper=1.45, phase=ph)
    m.column(x, v, 1.9, 1.32, 16.3, STONE, k, phase=ph, cap=False)
    m.column(x, v, 8.4, 1.5, .35, DRESSED, k, phase=ph)
    m.column(x, v, 18.0, 1.45, .3, DRESSED, k, phase=ph)
    pinnacle(m, x, v, 18.3, 1.12, 21.4, 22.1, 27.0, 28.4, .5)
    if m.detail:
        t = m.walls(circle(x, v, 1.32, 8, pi / 8))[5]
        for z in (3.2, 9.8, 12.2, 14.6):
            t.panel(t.length / 2, z, .3, .95, DARK, .04)
    porch(m, w, c)


def porch(m, w, c):
    """A gabled, deeply moulded doorway above a flight of steps."""
    out, floor, half = 1.15, 1.0, 3.15
    n = 6 if m.detail else 3
    arch = pointed(c, floor, 4.9, 6.1, n)
    # The opening reaches the floor, so the face is one bent ring.
    head = arch[2:]                       # right springing, over the point, to the left
    face = [(c + 2.45, floor), (c + half, floor), (c + half, 4.9), (c, 9.5), (c - half, 4.9),
            (c - half, floor), (c - 2.45, floor)] + head[::-1]
    sheet(w, face, CREAM, out)
    for s in (-1, 1):
        a, b = c + s * half, c
        p = [w.pt(c + s * (half + .35), 4.55, out + .16), w.pt(c + s * (half + .35), 4.55, 0),
             w.pt(c, 9.72, 0), w.pt(c, 9.72, out + .16)]
        slope(m, p, DRESSED)
        q = [w.pt(c + s * (half + .35), 4.15, out + .16), w.pt(c + s * (half + .35), 4.55, out + .16),
             w.pt(c, 9.72, out + .16), w.pt(c, 9.32, out + .16)]
        m.quad(*(q if s > 0 else q[::-1]), DRESSED)
        side = [w.pt(a, 0, out), w.pt(a, 0, 0), w.pt(a, 4.9, 0), w.pt(a, 4.9, out)]
        m.quad(*(side if s > 0 else side[::-1]), CREAM)
        w.box(c + s * 2.8, 0, .95, out + .15, floor, BASE, (out + .15) / 2)
    if m.detail:
        w.box(c, 9.55, .4, .4, .55, DRESSED, out)
        sheet(w, disc(c, 8.05, .42, 8), DRESSED, out + .05)
        for i, (width, h, tint) in enumerate(((4.9, 6.1, CREAM), (4.35, 5.7, "c4b28d"), (3.8, 5.3, CREAM))):
            d0, d1 = out - .32 * i, out - .32 * (i + 1)
            ring = pointed(c, floor, width, h, n)
            reveal(w, ring[1:] + ring[:1], d0, d1, tint)
            inner = pointed(c, floor, width - .55, h - .4, n)
            band = ring[1:] + [ring[0]]
            sheet(w, band + (inner[1:] + [inner[0]])[::-1], tint, d1)
        for s in (-1, 1):
            for j, (d, u, tint) in enumerate(((2.92, 1.32, PINK), (2.58, 1.32, PINK),
                                             (2.3, .95, CREAM), (2.02, .62, CREAM))):
                m.column(*w.xy(c + s * d, u), floor, .13, 2.75, tint, 6, cap=False)
                w.box(c + s * d, floor + 2.75, .36, .36, .3, CREAM, u)
    # Two oak doors under a carved tympanum.
    sheet(w, pointed(c, floor, 3.3, 4.95, n), CREAM, .16)
    for s in (-.72, .72):
        sheet(w, pointed(c + s, floor, 1.2, 2.95, n // 2), OAK, .2)
        if m.detail:
            w.panel(c + s, floor, .05, 2.3, "6d4e3f", .23)
    if m.detail:
        m.column(*w.xy(c, .3), floor, .13, 2.5, PINK, 6, cap=False)
        m.column(*w.xy(c, out + .2), 4.35, .16, .55, IRON, 6, .22)
        m.light(*w.xy(c, out + .2), 4.4, 5, "ffca86", True)
    count = 6 if m.detail else 2
    for i in range(count):
        w.box(c, 0, 4.65, 1.75 * (i + 1) / count, floor * (count - i) / count, PAVE,
              .875 * (i + 1) / count)
    if m.detail:
        for s in (-1.75, 0, 1.75):
            m.beam(w.pt(c + s, 1.95, .35), w.pt(c + s, 1.05, 1.75), .03, IRON, 4)
            m.beam(w.pt(c + s, 0, 1.75), w.pt(c + s, 1.05, 1.75), .03, IRON, 4)


def tower(m):
    """Furness and Evans tower. Three stages, open belfry and four pinnacles."""
    def square(r):
        return [(TX - r, TY - r), (TX + r, TY - r), (TX + r, TY + r), (TX - r, TY + r)]
    def taper(r0, z0, r1, z1, tint):
        m.prism(square(r0), z0, z1, tint, cap=False, roof=square(r1))
    taper(3.85, 0, 3.75, 1.1, BASE)
    taper(3.75, 1.1, 3.5, 1.5, BASE)
    taper(3.5, 1.5, 3.5, 3.3, BASE)
    taper(3.5, 3.3, 3.45, 8.3, STONE)
    taper(3.62, 8.3, 3.62, 8.6, DRESSED)
    taper(3.62, 8.6, 3.35, 9.0, DRESSED)
    taper(3.35, 9.0, 3.35, 18.6, STONE)
    taper(3.52, 18.6, 3.52, 18.9, DRESSED)
    taper(3.52, 18.9, 3.25, 19.4, DRESSED)
    walls = m.walls(square(3.25))
    for i, w in enumerate(walls):
        # A cream louvred opening on each face.
        c, n = 3.25, (6 if m.detail else 3)
        hole = pointed(c, 20.4, 3.1, 6.7, n)
        wall = [(0, 19.4), (6.5, 19.4), (6.5, 29.0), (0, 29.0)]
        if m.detail:
            sheet(w, wall, STONE, 0, [hole])
            sheet(w, pointed(c, 20.4, 3.75, 7.2, n)[2:] + pointed(c, 20.4, 3.15, 6.75, n)[:1:-1], PINK, .03)
            reveal(w, hole, 0, -.28, CREAM)
            inner = pointed(c, 20.4, 2.5, 6.3, n)
            sheet(w, hole, CREAM, -.28, [inner])
            sheet(w, inner, DARK, -.42)
            reveal(w, inner, -.28, -.42, CREAM)
            for s in (-.62, .62):
                for j in range(6):
                    w.box(c + s, 20.65 + j * .55, 1.05, .1, .2, LOUVER, -.32)
            w.panel(c, 20.4, .16, 3.9, PINK, -.2)
            for s in (-.62, .62):
                sheet(w, pointed(c + s, 23.6, 1.24, 1.35, 3), CREAM, -.26,
                      [pointed(c + s, 23.62, .96, 1.08, 3)])
            sheet(w, disc(c, 25.2, .72, 10), CREAM, -.24, [disc(c, 25.2, .5, 10)])
            for s in (-1.42, -1.12, 1.12, 1.42):
                m.column(*w.xy(c + s, .02 if abs(s) > 1.3 else -.12), 20.4, .1, 3.75, PINK, 5, cap=False)
                w.box(c + s, 24.1, .28, .28, .3, CREAM, .02 if abs(s) > 1.3 else -.12)
            w.box(c, 20.15, 3.6, .3, .25, DRESSED, .06)
        else:
            sheet(w, wall, STONE, 0)
            sheet(w, hole, CREAM, .05)
            sheet(w, pointed(c, 20.4, 2.4, 6.1, n), "465350", .1)
        # Clasping corner strips rise from weathered buttresses.
        for s in (.42, 6.08):
            w.box(s, 19.4, .85, .5, 9.6, STONE, 0)
            if m.detail:
                for z in (20.5, 23.3):
                    w.box(s, z, .92, .62, .3, DRESSED, .04)
        lower = m.wall(w.xy(-.1, .1), w.xy(6.6, .1))
        if i in (0, 1):
            for s in (.45, 6.25):
                buttress(m, lower, s, 0, 18.4, 1.0, .72)
        if i in (0, 1, 2):
            lancet(m, lower, 3.35, 11.0, 1.35, 4.1, i == 1, 2, DRESSED, .32, PINK)
        w.box(c, 29.0, 6.9, .42, .3, DRESSED, .02)
        # Leafy corbel course under the cornice.
        w.panel(c, 29.3, 6.7, .55, CARVED, .1)
        if m.detail:
            for j in range(8):
                w.box(.45 + j * .8, 29.28, .34, .42, .55, CARVED, .2)
    m.prism(square(3.25), 29.0, 29.8, STONE, cap=False)
    m.prism(square(3.78), 29.8, 30.1, DRESSED)
    m.cap(square(3.3), 30.42, FLAT)
    for i, w in enumerate(m.walls(square(3.5))):
        w.box(3.5, 30.1, 7, .4, 1.4, DRESSED, -.2)
        if m.detail:
            for j in range(9):
                w.panel(1.3 + .55 * j, 30.75, .3, .45, DARK, .03)
    pinnacle(m, 10.55, -30.0, 30.1, 1.18, 33.4, 34.15, 40.0, 43.25, .68)
    for x, y in ((5.5, -30.05), (5.5, -25.05), (10.55, -25.0)):
        pinnacle(m, x, y, 30.1, .74, 31.8, 32.3, 34.9, 36.35, .62)
    if m.detail:
        # Plain projecting spouts stand in for the carved beasts.
        for (x, y), a in zip(square(3.65), (225, 315, 45, 135)):
            if (x > TX) and (y < TY):
                continue
            a = a * pi / 180
            m.beam((x, y, 29.6), (x + .95 * cos(a), y + .95 * sin(a), 29.8), .17, DRESSED, 5, .1)
    # Ground floor openings and the 21st Street door.
    north = m.wall((TX - 3.47, TY - 3.47), (TX + 3.47, TY - 3.47))
    if m.detail:
        sheet(north, pointed(3.47, 5.2, 3.5, 2.9, 5), PINK, .05)
        sheet(north, pointed(3.47, 3.6, 2.9, 4.2, 5), DRESSED, .09)
    for s in (-.65, .65):
        sheet(north, pointed(3.47 + s, 4.0, .75, 2.4, 3), PANE, .14)
    if m.detail:
        north.box(3.47, 1.75, 2.2, .14, 1.3, OAK, .2)
        for s in (-.52, .52):
            north.panel(3.47 + s, 1.9, .92, 1.0, "d9d6cb", .3)      # blank notice panels
    west = m.wall((TX + 3.47, TY - 3.47), (TX + 3.47, TY + 3.47))
    if m.detail:
        sheet(west, pointed(3.47, 3.6, 3.3, 3.9, 5), PINK, .05)
        sheet(west, pointed(3.47, 1.3, 2.7, 5.6, 5), CREAM, .09)
        sheet(west, pointed(3.47, 1.3, 2.2, 5.1, 5), "c4b28d", .13)
    sheet(west, pointed(3.47, 1.3, 1.6, 4.0, 3), OAK, .17)
    k = 5 if m.detail else 2
    for i in range(k):
        west.box(3.47, 0, 2.9, 1.35 * (i + 1) / k, 1.3 * (k - i) / k, PAVE, .675 * (i + 1) / k)
    if m.detail:
        for s in (-1.3, 1.3):
            m.beam(west.pt(3.47 + s, 2.2, .3), west.pt(3.47 + s, 1.0, 1.35), .03, IRON, 4)
            m.beam(west.pt(3.47 + s, 0, 1.35), west.pt(3.47 + s, 1.0, 1.35), .03, IRON, 4)


def annexes(m):
    """Low rooms around the chancel and the court behind it."""
    # Southwest vestry, a cross gable with coped ends on 21st Street.
    m.prism([(4.5, 2.9), (9.7, 2.9), (9.7, 5.4), (4.5, 5.4)], 0, 5.3, WARM, cap=False)
    slope(m, [(9.8, 2.95, 5.2), (9.8, 7.7, 5.2), (7.5, 7.7, 9.15), (7.5, 2.95, 9.15)], SLATE)
    slope(m, [(7.5, 2.95, 9.15), (7.5, 7.7, 9.15), (6.6, 7.7, 7.65), (6.6, 2.95, 7.65)], SLATE)
    m.quad((5.4, 2.95, 7.65), (6.6, 2.95, 7.65), (6.6, 7.7, 7.65), (5.4, 7.7, 7.65), FLAT)
    crest(m, (7.5, 3.1), (7.5, 7.5), 9.15)
    m.prism([(4.6, 5.2), (10.6, 5.2), (10.6, 10.6), (4.6, 10.6)], 0, 5.6, WARM, cap=False)
    w = coped(m, (11.0, 5.1), (11.0, 10.7), 0, 5.7, 10.3, WARM, .6)
    coped(m, (4.6, 10.7), (4.6, 5.1), 0, 5.7, 10.3, WARM, .6)
    for s in (-1, 1):
        slope(m, [(4.9, 7.9 + 2.9 * s, 5.4), (10.5, 7.9 + 2.9 * s, 5.4), (10.5, 7.9, 9.95), (4.9, 7.9, 9.95)],
              SLATE)
    w.box(2.8, 0, 5.8, .24, 1.3, BASE, .06)
    for s in (1.75, 3.85):
        lancet(m, w, s, 2.2, 1.15, 3.1, s < 2, 2, CREAM, .16)
    # Southeast room under a shallow leaded roof.
    m.prism([(-11.2, 2.9), (-5.2, 2.9), (-5.2, 7.5), (-11.2, 7.5)], 0, 7.7, STONE, cap=False)
    r = [(-11.3, 2.95, 7.7), (-5.2, 2.95, 7.7), (-5.2, 7.6, 7.7), (-11.3, 7.6, 7.7)]
    p, q = (-9.3, 5.2, 8.95), (-7.1, 5.2, 8.95)
    for f in ([r[0], r[1], q, p], [r[1], r[2], q], [r[2], r[3], p, q], [r[3], r[0], p]):
        slope(m, f, PALE)
    # One-storey court with three skylights.
    m.box(-3.0, 10.9, 0, 16.4, 7.0, 4.45, WARM, top=FLAT)
    for x in (-5.1, -2.45, .4):
        m.box(x, 10.9, 4.45, 1.0, 1.35, .25, "c9ccc9")
        slope(m, [(x - .5, 10.2, 4.7), (x + .5, 10.2, 4.7), (x + .5, 10.9, 5.12), (x - .5, 10.9, 5.12)], PANE)
        slope(m, [(x - .5, 11.6, 4.7), (x + .5, 11.6, 4.7), (x + .5, 10.9, 5.12), (x - .5, 10.9, 5.12)], PANE)
    # Link on 21st Street and the narrow east range.
    for x, y, a, b, z, stone in ((5.2, 12.7, 6.8, 3.6, 9.05, WARM), (-10.0, 14.6, 3.2, 7.1, 8.78, WARM)):
        m.box(x, y, 0, a, b, z, stone, top=FLAT)
        if m.detail:
            for i, u in enumerate(m.walls(rectangle(x, y, a - .1, b - .1))):
                u.box(u.length / 2, z, u.length, .3, .45, DRESSED, -.12)
    w = m.wall((8.6, 11.0), (8.6, 14.4))
    for z in (1.6, 5.4):
        w.panel(1.7, z, 1.5, 2.1, PANE if z < 3 else LAMP, .09)
        if m.detail:
            w.panel(1.7, z - .15, 1.8, 2.4, CREAM, .05)
            w.panel(1.7, z, .1, 2.1, CREAM, .13)
            w.panel(1.7, z + 1.35, 1.5, .1, CREAM, .13)


def bank(m, w, s, z, width, h, lights, lit=()):
    """Mullioned window in the parish house. Occupied lights match at any scale."""
    if m.detail:
        w.panel(s, z - .15, width + .36, h + .33, CREAM, .05)
    w.panel(s, z, width, h, PANE, .09)
    step = width / lights
    for i in range(lights):
        x = s + (i + .5) * step - width / 2
        if i in lit:
            w.panel(x, z, step - .1, h, LAMP, .115)
        if m.detail and i:
            w.panel(x - step / 2, z, .11, h, CREAM, .14)
    if m.detail:
        w.panel(s, z + h * .66, width, .1, CREAM, .14)
        w.box(s, z - .3, width + .5, .3, .16, DRESSED, .06)


def parish(m):
    """The 1880s parish house, with four gabled dormers on Chancellor Street."""
    y, top = 24.8, 15.3
    plan = [(-8.6, 14.4), (-8.6, 29.8), (9.4, 29.8), (11.8, 27.3), (11.8, 22.4), (8.7, 21.2), (8.7, 14.4)][::-1]
    m.prism(plan, 0, 8.85, WARM, cap=False)
    m.prism([(-8.75, 14.4), (-8.75, 29.95), (9.5, 29.95), (11.95, 27.4), (11.95, 22.3), (8.85, 21.1), (8.85, 14.4)][::-1],
            0, 1.3, BASE)
    # Flat north roof behind steep slate edges.
    m.quad((-6.8, 14.5, 10.6), (6.9, 14.5, 10.6), (6.9, 21.6, 10.8), (-6.8, 21.6, 10.8), FLAT)
    slope(m, [(8.8, 14.4, 8.8), (8.8, 21.6, 8.8), (6.55, 21.6, 12.0), (6.55, 14.4, 12.0)], SLATE)
    slope(m, [(6.55, 14.4, 12.0), (6.55, 23, 12.0), (5.7, 23, 10.7), (5.7, 14.4, 10.7)], SLATE)
    slope(m, [(-8.7, 14.4, 8.8), (-8.7, 21.6, 8.8), (-6.8, 21.6, 10.8), (-6.8, 14.4, 10.6)], SLATE)
    for s in (-1, 1):
        slope(m, [(2.6, 16.6, 11.75), (2.6, 22.6, 11.75), (2.6 + s * .95, 22.6, 10.7), (2.6 + s * .95, 16.6, 10.7)], SLATE)
    m.tri((1.65, 16.6, 10.7), (3.55, 16.6, 10.7), (2.6, 16.6, 11.75), DRESSED)
    back = m.wall((-8.6, 14.38), (8.7, 14.38))
    back.panel(back.length / 2, 8.8, 13.6, 1.95, WARM, 0)
    m.tri((8.7, 14.38, 8.8), (6.55, 14.38, 12.0), (5.7, 14.38, 10.75), WARM)
    m.tri((8.7, 14.38, 8.8), (5.7, 14.38, 10.75), (5.7, 14.38, 8.8), WARM)
    # Main hipped slate roof and its lower gabled ends.
    west, east = 8.2, -5.1
    slope(m, [(west, y, top), (east, y, top), (-6.9, 21.45, 10.85), (9.6, 21.45, 10.85)], SLATE)
    slope(m, [(west, y, top), (east, y, top), (-8.75, 29.95, 8.8), (9.6, 29.95, 8.8)], PALE)
    slope(m, [(east, y, top), (-6.9, 21.45, 10.85), (-8.75, 21.45, 8.8), (-8.75, 29.95, 8.8)], SLATE)
    slope(m, [(west, y, top), (9.6, 29.95, 8.8), (11.9, 27.4, 8.8), (11.9, 22.3, 8.8), (9.6, 21.45, 10.85)], SLATE)
    slope(m, [(9.6, 21.45, 10.85), (11.9, 22.3, 8.8), (8.75, 21.1, 8.8)], SLATE)
    for x0, x1, half in ((8.6, 11.85, 2.45), (-5.2, -8.65, 3.2)):
        a, b = (x1, y - half), (x1, y + half)
        if x1 < 0:
            a, b = b, a
        w = coped(m, a, b, 8.8, 9.6, 13.35, WARM, .45, .06)
        for s in (-1, 1):
            slope(m, [(x0, y + s * (half + .15), 9.3), (x1 * .97, y + s * (half + .15), 9.3), (x1 * .97, y, 13.15), (x0, y, 13.15)], SLATE)
        lancet(m, w, half, 9.4, 1.5, 2.6, x1 > 0, 2, CREAM, .16)
    crest(m, (east, y), (west, y), top)
    if m.detail:
        for x in (-1.6, 4.6):                                   # small roof vents
            slope(m, [(x - .55, 22.7, 12.45), (x, 22.2, 12.9), (x, 23.5, 13.5)], PALE)
            slope(m, [(x + .55, 22.7, 12.45), (x, 22.2, 12.9), (x, 23.5, 13.5)], PALE)
    # Chancellor Street front.
    w = m.wall((9.4, 29.8), (-8.6, 29.8))
    for i, x in enumerate((5.4, 1.75, -1.95, -5.6)):
        s = 9.4 - x
        ring = [(s - 1.35, 8.7), (s + 1.35, 8.7), (s + 1.35, 9.6), (s, 11.7), (s - 1.35, 9.6)]
        sheet(w, ring, WARM, .12)
        for e in (-1, 1):
            slope(m, [(x + e * 1.5, 30.05, 9.5), (x, 30.05, 11.8), (x, 27.6, 11.75), (x + e * 1.5, 29.1, 9.45)], SLATE)
            q = [w.pt(s + e * 1.5, 9.25, .2), w.pt(s + e * 1.5, 9.5, .2), w.pt(s, 11.8, .2), w.pt(s, 11.5, .2)]
            m.quad(*(q if e > 0 else q[::-1]), DRESSED)
            if e:
                p = [(x + e * 1.35, 29.9, 8.75), (x + e * 1.35, 29.9, 9.6), (x + e * 1.35, 29.0, 9.6)]
                m.tri(*(p if e < 0 else p[::-1]), WARM)
        bank(m, w, s, 7.5, 1.7, 2.3, 2, (i % 2,) if i != 1 else ())
        bank(m, w, s, 4.55, 2.1, 1.9, 3, (1,) if i == 1 else (0, 2) if i == 3 else ())
        bank(m, w, s, 1.7, 2.1, 1.9, 3, (2,) if i == 0 else ())
        if i:
            buttress(m, w, s - 1.83, 0, 8.3, .6, .6, WARM)
    if m.detail:
        for u in m.walls(plan):
            if u.length > 2:
                u.box(u.length / 2, 4.1, u.length, .16, .2, DRESSED, .04)
                u.box(u.length / 2, 8.55, u.length + .2, .34, .26, DRESSED, .1)
    # 21st Street end and its canted corners.
    w = m.wall((11.8, 22.4), (11.8, 27.3))
    bank(m, w, 2.45, 4.7, 2.6, 2.4, 4, (1, 2))
    bank(m, w, 2.45, 1.7, 2.6, 1.9, 4, (3,))
    for a, b in (((11.8, 27.3), (9.4, 29.8)), ((8.7, 21.2), (11.8, 22.4))):
        u = m.wall(a, b)
        bank(m, u, u.length / 2, 4.7, 1.3, 2.2, 2, ())
        bank(m, u, u.length / 2, 1.7, 1.3, 1.9, 2, (0,) if a[0] > 11 else ())
    w = m.wall((8.7, 14.5), (8.7, 21.2))
    lancet(m, w, 1.9, .9, 1.5, 3.0, False, 1, CREAM, .2)
    bank(m, w, 4.9, 1.7, 1.7, 1.9, 3, (1,))
    for s in (1.9, 4.9):
        bank(m, w, s, 5.0, 1.7, 2.2, 3, (0,) if s < 2 else ())


def build(m):
    nave(m)
    aisles(m)
    transepts(m)
    front(m)
    tower(m)
    annexes(m)
    parish(m)
