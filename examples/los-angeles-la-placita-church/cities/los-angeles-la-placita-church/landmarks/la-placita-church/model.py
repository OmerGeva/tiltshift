"""La Placita, the 1861 Plaza Church, with its later nave, courtyard and parish wing.

The origin is on the sidewalk line under the front gable. Main Street is on the
negative Y side. Extents and heights follow the federal lidar.
"""
from math import cos, pi, sin, tau

import mapbox_earcut as earcut
import numpy as np

from art import brass, clay, glass, metal, warm, washed

PLACE = dict(
    name="La Placita Church",
    at=[-118.23926196, 34.05691052],
    angle=60,
    group="attraction",
    view=[8, 29, 4, 19.2, 55, -76],
    detail=60,
    replace=[[-10.3, -.7, 5.8, 24], [-12.5, 11, -5.8, 18.6], [-10, 23.5, 10, 30], [-12.4, 23.8, 9.6, 69.9],
             [[9.5, 30], [29.7, 30], [37.2, 30], [37.2, 67.2], [34.2, 72.8], [14.1, 72.8], [14.1, 68], [9.5, 68]]],
    lot=dict(
        ground=[[-14, -1.8], [17.5, -1.8], [25.3, 7.2], [38.4, 23.2], [38.4, 67.6], [35, 74], [13, 74], [13, 71.4], [-14, 71.4]],
        surface="plaza",
    ),
)

WALL = "e6cf8b"
SHADE = "d2ba76"
WHITE = "f4efe2"
FRONT = washed("ead490")            # the street front is softly floodlit
TRIM = "7d2a3c"
DOOR = "8c3040"
IRON = metal("2c2a2b")
BRONZE = brass("6f7a68")
TILE = clay("8d5f4c")
PARISH = clay("76594c")
COPE = clay("6d4038")
DECK = "a49d92"
CLOTH = "e9e2d4"
PANE = glass("35424c")
LAMP = warm("35424c")
VOID = "2b2526"

EAVE, RIDGE = 6.95, 10.72          # 1861 church
HIGH, TOP = 9.55, 12.48            # later nave
AXIS = .4                          # its ridge
WEST, EAST = -8.8, 9.5
BACK = 69.8
PARAPET = 7.8                      # belfry deck


def arc(s, z, r, a0, a1, n):
    return [(s + r * cos(a0 + (a1 - a0) * i / n), z + r * sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)]


def arch(s, z, w, h, n=8):
    """Outline of a round-headed opening, counterclockwise."""
    r = w / 2
    return [(s - r, z), (s + r, z)] + arc(s, z + h - r, r, 0, pi, n)


def disc(s, z, r, n=16):
    return arc(s, z, r, 0, tau, n)[:-1]


def slab(m, w, outline, front, back, tint, holes=(), edge=None, rear=True):
    """An upright plate of any outline with real openings, between two depths."""
    rings = [outline, *holes]
    pts = [p for r in rings for p in r]
    ends = np.cumsum([len(r) for r in rings], dtype=np.uint32)
    ids = earcut.triangulate_float64(np.array(pts, dtype=np.float64), ends)
    for i, j, k in np.array(ids).reshape(-1, 3):
        a, b, c = pts[i], pts[j], pts[k]
        if (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]) < 0:
            b, c = c, b
        m.tri(w.pt(*a, front), w.pt(*b, front), w.pt(*c, front), tint)
        if rear:
            m.tri(w.pt(*a, back), w.pt(*c, back), w.pt(*b, back), edge or tint)
    for n, ring in enumerate(rings):
        for a, b in zip(ring, ring[1:] + ring[:1]):
            if n:
                a, b = b, a
            m.quad(w.pt(*a, front), w.pt(*a, back), w.pt(*b, back), w.pt(*b, front), edge or tint)


def ring(m, w, s, z, r, wide, out, tint, n=16):
    a, b = disc(s, z, r, n), disc(s, z, r + wide, n)
    for i in range(n):
        j = (i + 1) % n
        m.quad(w.pt(*a[i], out), w.pt(*b[i], out), w.pt(*b[j], out), w.pt(*a[j], out), tint)
        m.quad(w.pt(*b[i], out), w.pt(*b[i], 0), w.pt(*b[j], 0), w.pt(*b[j], out), tint)


def cross(m, x, y, z, h, tint, r=.05, along=(1, 0)):
    m.beam((x, y, z), (x, y, z + h), r, tint, 4)
    a, b = along
    k = h * .3
    m.beam((x - a * k, y - b * k, z + h * .66), (x + a * k, y + b * k, z + h * .66), r, tint, 4)


def bell(m, x, y, z, r, n):
    """Hung from its crown at z."""
    h = r * 1.75
    if not m.detail:
        m.column(x, y, z - h, r, h, BRONZE, n, r * .4)
        return
    m.lathe(x, y, [(r, z - h), (r * .7, z - h * .7), (r * .55, z - h * .25), (r * .3, z), (.01, z + .03)], BRONZE, n)
    m.beam((x, y, z), (x, y, z + .28), .04, IRON, 4)


def pier(m, x, y, w, d, low, top, tip, lean=.32):
    """Buttress with a sloped set-off and a pyramid cap. The street is on -Y."""
    front = y - d / 2
    m.box(x, y, 0, w, d, top, WHITE, bottom=False)
    if lean:
        m.box(x, front - lean / 2, 0, w, lean, low, WHITE, top=False, bottom=False)
        a, b = x - w / 2, x + w / 2
        m.quad((a, front - lean, low), (b, front - lean, low), (b, front, low + .42), (a, front, low + .42), WHITE)
        m.tri((a, front, low), (a, front - lean, low), (a, front, low + .42), WHITE)
        m.tri((b, front - lean, low), (b, front, low), (b, front, low + .42), WHITE)
    m.box(x, y - lean / 2, 0, w + .06, d + lean + .06, .95, TRIM, bottom=False)
    m.box(x, y, top, w + .16, d + .16, .14, TRIM)
    base = [(x - w / 2, y - d / 2), (x + w / 2, y - d / 2), (x + w / 2, y + d / 2), (x - w / 2, y + d / 2)]
    m.prism(base, top + .14, tip, WHITE, cap=False, roof=[(x, y)] * 4)


def front(m):
    n = 12 if m.detail else 6
    w = m.wall((-5, 0), (5, 0))
    peak = 10.95
    outline = [(0, 0), (10, 0), (10, 7.35), (5, peak), (0, 7.35)]
    portal = arch(5, .15, 2.7, 3.45, n)
    eye = disc(5, 8.85, .47, 16 if m.detail else 8)
    slab(m, w, outline, 0, -.55, FRONT, [portal, eye], WALL)
    m.quad((-1.4, .4, .15), (1.4, .4, .15), (1.4, .4, 3.7), (-1.4, .4, 3.7), DOOR)
    m.quad((-.6, .5, 8.3), (.6, .5, 8.3), (.6, .5, 9.4), (-.6, .5, 9.4), VOID)
    ring(m, w, 5, 8.85, .47, .15, .07, WHITE, len(eye))
    # Raking cornice, level cornice and stringcourse.
    for s, e in (((0, 7.42), (5, peak)), ((5, peak), (10, 7.42))):
        m.quad(w.pt(s[0], s[1] - .2, .16), w.pt(e[0], e[1] - .2, .16), w.pt(e[0], e[1] + .08, .16), w.pt(s[0], s[1] + .08, .16), TRIM)
        m.quad(w.pt(s[0], s[1] + .08, .16), w.pt(e[0], e[1] + .08, .16), w.pt(e[0], e[1] + .08, -.6), w.pt(s[0], s[1] + .08, -.6), WHITE)
        m.quad(w.pt(s[0], s[1] - .2, 0), w.pt(e[0], e[1] - .2, 0), w.pt(e[0], e[1] - .2, .16), w.pt(s[0], s[1] - .2, .16), TRIM)
    w.box(5, 7.14, 9, .26, .1, WHITE)
    w.box(5, 7.24, 9, .4, .16, TRIM)
    w.box(5, 4.72, 9, .2, .26, WHITE)
    w.box(5, 4.98, 9, .36, .14, TRIM)
    for a, b in ((.5, 3.2), (6.8, 9.5)):
        w.box((a + b) / 2, 0, b - a, .14, .95, TRIM)
    # White surround and imposts of the portal.
    outer, inner = arch(5, .15, 3.4, 3.8, n), portal
    for i in range(1, len(outer) - 1):
        m.quad(w.pt(*inner[i], .09), w.pt(*outer[i], .09), w.pt(*outer[i + 1], .09), w.pt(*inner[i + 1], .09), WHITE)
        m.quad(w.pt(*outer[i], .09), w.pt(*outer[i], 0), w.pt(*outer[i + 1], 0), w.pt(*outer[i + 1], .09), WHITE)
    m.quad(w.pt(3.3, .15, .09), w.pt(3.65, .15, .09), w.pt(3.65, 2.25, .09), w.pt(3.3, 2.25, .09), WHITE)
    for s in (3.47, 6.53):
        w.box(s, 2.12, .52, .34, .16, TRIM)
        if m.detail:
            w.box(s, .15, .42, .26, .8, TRIM)
    m.box(0, -.35, 0, 5.4, .9, .15, "9a6a58")
    if m.detail:
        # Waved iron straps on the red doors.
        for x in (-1.0, -.62, -.24, .24, .62, 1.0):
            top = 2.35 + (1.3 ** 2 - x * x) ** .5 - .12
            path = [(x + .07 * sin(i * 1.55), .36, .25 + (top - .25) * i / 9) for i in range(10)]
            m.rail(path, .025, IRON, 3)
        m.beam((0, .37, .15), (0, .37, 3.55), .02, IRON, 4)
    # Slim pilasters below, two windows and a blank picture panel above.
    for s in (1.65, 8.35):
        w.box(s, .95, .38, .16, 3.55, WHITE)
        w.box(s, 4.5, .52, .28, .16, TRIM)
    for s, tint in ((2.4, PANE), (7.6, LAMP)):
        w.panel(s, 5.2, 1.06, 1.88, WHITE, .03)
        w.panel(s, 5.26, .84, 1.74, tint, .06)
        w.panel(s, 6.1, .84, .07, WHITE, .09)
    w.panel(5, 5.17, 3.5, 1.93, "8c7a52", .05)
    w.panel(5, 5.29, 3.24, 1.69, "b9ab8d", .08)
    if m.detail:
        for s, z, a, b in ((1.05, 3.85, .72, .5), (8.95, 3.85, .72, .5), (5, 4.12, 1.0, .5)):
            w.panel(s, z, a, b, "d9cfb6", .04)
        for s in (2.75, 7.25):
            w.panel(s, 2.05, .62, .5, "4a3a34", .12)
        for s in (1.2, 3.0, 5, 7.0, 8.8):
            w.box(s, 5.12, .12, .2, .14, WHITE, out=.12)
    for x in (-4.95, 5):
        pier(m, x, .2, .98, .9, 3.5, 7.75, 8.72)
    # Pedestal and the ornate iron cross.
    m.box(0, .32, peak - .35, 1.15, .95, .75, WALL, bottom=False)
    m.box(0, .32, peak + .4, 1.4, 1.15, .14, TRIM)
    m.prism([(-.6, -.18), (.6, -.18), (.6, .82), (-.6, .82)], peak + .54, 11.8, WHITE, cap=False, roof=[(0, .32)] * 4)
    cross(m, 0, .32, 11.6, 1.6, metal("c9c3b4"), .055)
    if m.detail:
        for x in (-1, 1):
            m.rail([(0, .32, 11.8), (x * .22, .32, 11.95), (x * .2, .32, 12.15), (0, .32, 12.2)], .022, metal("c9c3b4"), 3)
        m.beam((-.2, .32, 12.45), (0, .32, 12.65), .02, metal("c9c3b4"), 3)
        m.beam((.2, .32, 12.45), (0, .32, 12.65), .02, metal("c9c3b4"), 3)


def belfry(m):
    n = 10 if m.detail else 6
    x0, x1, y1 = -9.75, -5.2, 5.2
    walls = [m.wall((x0, 0), (x1, 0)), m.wall((x0, y1), (x0, 0)), m.wall((x1, y1), (x0, y1))]
    for i, w in enumerate(walls):
        w.panel(w.length / 2, 0, w.length, PARAPET, FRONT if i == 0 else WALL, 0)
        w.box(w.length / 2, 7.5, w.length, .3, .2, TRIM)
        if i < 2:
            w.box(w.length / 2, 4.72, w.length, .16, .26, WHITE)
            w.box(w.length / 2, 4.98, w.length, .3, .14, TRIM)
            mid = w.length / 2 - (.15 if i == 0 else 0)
            k = 14 if m.detail else 8
            pts = disc(mid, 6.2, .5, k)
            for a, b in zip(pts, pts[1:] + pts[:1]):
                m.tri(w.pt(mid, 6.2, .03), w.pt(*a, .03), w.pt(*b, .03), VOID)
            ring(m, w, mid, 6.2, .5, .17, .08, WHITE, k)
        w.box(w.length / 2, 0, w.length, .16, .95, TRIM)
    # Battered plinth between the two front piers.
    m.quad((-9.2, -.45, .95), (-5.4, -.45, .95), (-5.4, 0, 1.6), (-9.2, 0, 1.6), WALL)
    m.quad((-9.2, -.45, 0), (-5.4, -.45, 0), (-5.4, -.45, .95), (-9.2, -.45, .95), TRIM)
    m.quad((x0, 0, PARAPET - .1), (x1, 0, PARAPET - .1), (x1, y1, PARAPET - .1), (x0, y1, PARAPET - .1), DECK)
    pier(m, -9.7, .2, .98, .9, 3.5, 7.75, 8.72)
    pier(m, -9.7, y1 - .3, .9, .9, 3.5, 7.6, 8.5, 0)
    # Front bell wall: two arches below, one small arch in the round gable.
    a, b, c = -9.35, -4.75, -7.05
    w = m.wall((a, .1), (b, .1))
    mid, half, r = w.length / 2, w.length / 2, 1.52
    shoulder = 9.42
    outline = [(0, PARAPET - .1), (2 * half, PARAPET - .1), (2 * half, shoulder), (mid + r, shoulder)]
    outline += arc(mid, 9.13, r, .19, pi - .19, 14 if m.detail else 8) + [(mid - r, shoulder), (0, shoulder)]
    lows = [arch(mid + s, PARAPET + .06, .9, 1.16, n) for s in (-1.02, 1.02)]
    small = arch(mid, 9.42, .62, .68, n)
    slab(m, w, outline, 0, -.46, FRONT, lows + [small], SHADE)
    crest = outline[2:]
    for p, q in zip(crest, crest[1:]):
        if abs(p[0] - q[0]) + abs(p[1] - q[1]) > .01:
            m.beam(w.pt(*p, -.23), w.pt(*q, -.23), .15, TRIM, 6 if m.detail else 4)
    for s, d in ((.33, .66), (mid, 1.1), (2 * half - .33, .66)) if m.detail else ():
        w.box(s, 8.58, d, .1, .12, TRIM)
    if m.detail:
        for hole in lows + [small]:
            for p, q in zip(hole[1:], hole[2:]):
                m.beam(w.pt(*p, .02), w.pt(*q, .02), .035, TRIM, 4)
    for s, z, k in ((-1.02, 8.72, .33), (1.02, 8.72, .28), (0, 9.88, .19)):
        bell(m, w.xy(mid + s)[0], .33, z, k, 10 if m.detail else 6)
    cross(m, c, .33, 10.75, .95, IRON, .045)
    # Side bell wall steps down in curves toward the back.
    w = m.wall((-9.35, 4.4), (-9.35, .5))
    L = w.length
    k = 4 if m.detail else 2
    out = [(0, PARAPET - .1), (L, PARAPET - .1), (L, shoulder), (1.5, shoulder), (1.5, 8.95)]
    out += [(.95 + .55 * (1 - sin(t)), 8.4 + .55 * cos(t)) for t in [pi / 2 * i / k for i in range(1, k + 1)]]
    out += [(.6, 8.4), (.6, 8.3)] + [(.6 * (1 - sin(t)), PARAPET + .5 * cos(t)) for t in [pi / 2 * i / k for i in range(1, k + 1)]]
    slab(m, w, out, 0, -.42, WALL, [arch(L - 1.3, PARAPET + .06, .9, 1.16, n)], SHADE)
    for p, q in zip(out[2:-1], out[3:]):
        if abs(p[0] - q[0]) + abs(p[1] - q[1]) > .01:
            m.beam(w.pt(*p, -.21), w.pt(*q, -.21), .13, TRIM, 4)
    bell(m, -9.14, 1.8, 8.72, .22, 10 if m.detail else 6)
    m.light(c, 1.6, 8.6, 4, "ffc987")


def roof(m, a, b, c, d, tint, under=.16):
    """One sloped plane, eave a-b then ridge c-d, with a visible fascia."""
    m.quad(a, b, c, d, tint)
    low = lambda p: (p[0], p[1], p[2] - under)
    m.quad(low(a), low(b), b, a, TRIM)
    if not m.detail:
        return
    m.quad(low(b), low(a), low(d), low(c), TRIM)


def opening(m, w, s, z, wd, h, lit, tall=False):
    """Window in a deep maroon reveal."""
    if tall:
        w.arch(s, z - .12, wd + .5, h + .4, TRIM, .03, 8 if m.detail else 4)
        w.panel(s, z, wd + .16, h, WHITE, .05)
    else:
        w.panel(s, z - .08, wd + .2, h + .16, TRIM, .03)
    w.panel(s, z, wd, h, LAMP if lit else PANE, .08)
    if m.detail:
        w.panel(s, z + h * .5, wd, .06, WHITE, .1)
        w.panel(s, z, .06, h, WHITE, .1)


def church(m):
    x, e = 5.0, 5.9
    for side in (-1, 1):
        a, b = ((side * x, .5), (side * x, 23.9))
        w = m.wall(a, b) if side > 0 else m.wall(b, a)
        w.panel(w.length / 2, 0, w.length, EAVE + .35, WALL, 0)
        w.box(w.length / 2, 0, w.length, .1, .95, TRIM)
        for y in ((10.4, 21.6) if side > 0 else (20.6,)):
            opening(m, w, y - .5 if side > 0 else 23.9 - y, 2.4, 1.05, 2.5, y == 10.4, True)
        eave = [(side * e, .55, EAVE), (side * e, 30, EAVE)]
        top = [(0, 30, RIDGE), (0, .55, RIDGE)]
        roof(m, *(eave + top if side > 0 else [eave[1], eave[0], top[1], top[0]]), TILE)
        if m.detail:
            m.beam((side * (e + .06), .6, EAVE - .05), (side * (e + .06), 23.4, EAVE - .05), .07, TRIM, 5)
    m.beam((0, .8, RIDGE + .02), (0, 28.2, RIDGE + .02), .12, COPE, 5 if m.detail else 3)
    portal(m)
    baptistry(m)


def portal(m):
    """White patio entrance with banded masonry and a scrolled pediment."""
    n = 10 if m.detail else 5
    w = m.wall((5, 12.9), (5, 20.1))
    c, h = 3.6, 4.55
    slab(m, w, [(c - 2.9, 0), (c + 2.9, 0), (c + 2.9, h), (c - 2.9, h)], .22, 0, WHITE, [arch(c, 0, 2.4, 3.05, n)], rear=False)
    w.arch(c, 0, 2.5, 3.1, DOOR, .03, n)
    for s in (c - 2.65, c + 2.65):
        w.box(s, 0, .62, .62, h, WHITE, out=.2)
        w.box(s, h, .85, .8, .18, WHITE, out=.2)
        x, y = w.xy(s, .2)
        if not m.detail:
            m.column(x, y, h + .18, .2, .9, WHITE, 4, .12)
            continue
        m.column(x, y, h + .18, .24, .3, WHITE, 6, .12)
        m.column(x, y, h + .48, .13, .5, WHITE, 6, .25)
        m.dome(x, y, h + .98, .2, .16, WHITE, 6, 2)
    w.box(c, h, 5.0, .36, .14, WHITE, out=.12)
    left = [(c - 2.1, h + .14), (c - .5, h + .14), (c - .5, h + 1.0), (c - .9, h + 1.02), (c - 1.3, h + .7), (c - 1.75, h + .36), (c - 2.1, h + .28)]
    right = [(2 * c - s, z) for s, z in left][::-1]
    for shape in (left, right):
        slab(m, w, shape, .26, 0, WHITE, rear=False)
    w.box(c, h + .14, .85, .4, 1.0, WHITE, out=.12)
    x, y = w.xy(c, .15)
    m.prism([(x - .2, y - .42), (x + .2, y - .42), (x + .2, y + .42), (x - .2, y + .42)], h + 1.14, h + 1.38, WHITE, cap=False, roof=[(x, y)] * 4)
    cross(m, x, y, h + 1.3, .72, WHITE, .06, (0, 1))
    if m.detail:
        joint = "b9bdc4"
        for i in range(1, 10):
            z = i * .45
            gap = 1.35 if z < 2.05 else (max(0, 1.5 ** 2 - (z - 1.85) ** 2) ** .5 if z < 3.3 else 0)
            for a, b in ((c - 2.3, c - gap), (c + gap, c + 2.3)) if gap else ((c - 2.3, c + 2.3),):
                w.panel((a + b) / 2, z, b - a, .03, joint, .235)
        for s in (c - 1.65, c + 1.65):
            ring(m, w, s, 3.75, .3, .1, .3, "7a5a44", 12)
    m.light(6.2, 16.5, 3, 4.5, "ffc987")


def baptistry(m):
    # Tiled lean-to behind the belfry, then the flat-roofed chapel block.
    x0, x1 = -9.6, -5
    w = m.wall((x0, 11.2), (x0, 5.2))
    w.panel(3, 0, 6, 3.95, WALL, 0)
    w.box(3, 0, 6, .1, .95, TRIM)
    opening(m, w, 3, 1.7, .9, 1.2, True)
    roof(m, (-9.95, 11.2, 3.9), (-9.95, 5.2, 3.9), (x1, 5.2, 5.75), (x1, 11.2, 5.75), TILE)
    ringed = [(-12.3, 11.2), (x1, 11.2), (x1, 18.5), (-12.3, 18.5)]
    m.prism(ringed, 0, 4.9, WALL, cap=False)
    m.cap(ringed, 4.8, DECK)
    for w in (m.wall((-12.3, 11.2), (-5, 11.2)), m.wall((-5, 18.5), (-12.3, 18.5)), m.wall((-12.3, 18.5), (-12.3, 11.2))):
        w.box(w.length / 2, 4.86, w.length, .34, .16, TRIM)
        w.box(w.length / 2, 0, w.length, .1, .95, TRIM)
    w = m.wall((-12.3, 18.5), (-12.3, 11.2))
    for s, lit in ((1.8, False), (3.65, True), (5.5, False)):
        opening(m, w, s, 1.6, .95, 1.6, lit)
    # Garden wall between the chapel and the transept.
    m.box(-13, 21, 0, .3, 5, 2, WALL)
    m.box(-13, 21, 2, .44, 5.1, .12, TRIM)


def transept(m):
    y0, y1, x = 23.9, 30, 9.5
    m.prism([(-x, y0), (x, y0), (x, y1), (-x, y1)], 0, 7.1, WALL, cap=False)
    e, s, z, h = 9.9, 23.5, 6.95, 10.1
    roof(m, (-e, s, z), (e, s, z), (5, 28.2, h), (-5, 28.2, h), TILE)
    roof(m, (e, s, z), (e, y1, z), (5, y1, h), (5, 28.2, h), TILE)
    roof(m, (-e, y1, z), (-e, s, z), (-5, 28.2, h), (-5, y1, h), TILE)
    m.quad((-5, 28.2, h), (5, 28.2, h), (5, y1, 10.55), (-5, y1, 10.55), TILE)
    for p, q in (((e, s, z), (5, 28.2, h)), ((-e, s, z), (-5, 28.2, h))):
        m.beam(p, q, .1, COPE, 4 if m.detail else 3)
    w = m.wall((-x, y0), (-5, y0))
    w.box(2.2, 0, 4.4, .1, .95, TRIM)
    opening(m, w, 2.2, 2.6, 1.1, 2.4, True, True)
    w = m.wall((5, y0), (x, y0))
    w.box(2.2, 0, 4.4, .1, .95, TRIM)
    opening(m, w, 2.4, 2.6, 1.1, 2.4, False, True)


def nave(m):
    y0 = 30
    wx, ex = WEST + .35, EAST - .35
    fall = (TOP - HIGH) / (AXIS - WEST)
    lift = .22
    # Low gable parapet facing the old roof, then the long side walls.
    w = m.wall((wx, y0), (ex, y0))
    pro = [(0, 6.5), (w.length, 6.5), (w.length, HIGH + .3), (AXIS - wx, TOP + .22), (0, HIGH + .3)]
    slab(m, w, pro, .1, -.2, WALL)
    for p, q in ((pro[2], pro[3]), (pro[3], pro[4])):
        m.beam(w.pt(*p, -.05), w.pt(*q, -.05), .14, COPE, 4)
    bays = [33.1 + 4.18 * i for i in range(9)]
    for side in (-1, 1):
        x = ex if side > 0 else wx
        w = m.wall((x, y0), (x, BACK - .3)) if side > 0 else m.wall((x, BACK - .3), (x, y0))
        w.panel(w.length / 2, 0, w.length, HIGH + .1, WALL, 0)
        for i, y in enumerate(bays):
            m.box(x + side * .22, y, 0, .85, .8, 10.35, WALL, bottom=False)
            if m.detail:
                m.box(x + side * .22, y, 10.35, 1.0, .95, .14, TRIM)
            m.prism([(x + side * .22 + a, y + b) for a, b in ((-.42, -.4), (.42, -.4), (.42, .4), (-.42, .4))],
                    10.49 if m.detail else 10.35, 10.85, WHITE, cap=False, roof=[(x + side * .22, y)] * 4)
            if i < 8 and not (side > 0 and y > 48):
                s = y + 2.09 - y0 if side > 0 else BACK - .3 - y - 2.09
                w.arch(s, 6.05, 1.6, 2.95, WHITE, .04, 8 if m.detail else 4)
                w.arch(s, 6.15, 1.3, 2.7, LAMP if (i * 3 + side) % 4 in (1, 2) else PANE, .07, 8 if m.detail else 4)
                if m.detail:
                    w.panel(s, 6.15, .06, 2.6, TRIM, .1)
                    for z in (6.9, 7.65):
                        w.panel(s, z, 1.3, .05, TRIM, .1)
        edge = EAST if side > 0 else WEST
        eave = [(edge, y0 + .1, HIGH), (edge, BACK - .4, HIGH)]
        top = [(AXIS, BACK - .4, TOP), (AXIS, y0 + .1, TOP)]
        roof(m, *(eave + top if side > 0 else [eave[1], eave[0], top[1], top[0]]), TILE)
    m.beam((AXIS, y0 + .2, TOP + .02), (AXIS, 67.4, TOP + .02), .12, COPE, 5 if m.detail else 3)
    # Garden aisle: a flat roof behind a parapet, narrower toward the back.
    for x, a, b in ((-12.3, 23.9, 42), (-10.3, 42, 69.2)):
        r = [(x, a), (wx, a), (wx, b), (x, b)]
        m.cap(r, 4.45, DECK)
        w = m.wall((x, b), (x, a))
        w.panel(w.length / 2, 0, w.length, 5.35, WALL, 0)
        m.quad(w.pt(w.length, 4.4, -.25), w.pt(0, 4.4, -.25), w.pt(0, 5.35, -.25), w.pt(w.length, 5.35, -.25), SHADE)
        w.box(w.length / 2, 5.35, w.length, .4, .15, COPE, out=-.12)
        w.box(w.length / 2, 0, w.length, .1, .95, TRIM)
        k = round((b - a) / 4.18)
        for i in range(k):
            opening(m, w, w.length * (i + .5) / k, 1.7, 1.2, 1.9, i % 3 == 1)
        for y, p, q in ((a, x, -9.5 if a < 30 else -12.3), (b, wx, x)):
            u = m.wall((p, y), (q, y))
            if u.length > .1 and (y == b or q > p):
                u.panel(u.length / 2, 0, u.length, 5.35, WALL, 0)
                u.box(u.length / 2, 5.35, u.length, .3, .15, COPE)
    spring_front(m, wx, ex, fall, lift)


def spring_front(m, wx, ex, fall, lift):
    """Broad rear gable on Spring Street with its stepped center and niche."""
    n = 10 if m.detail else 5
    w = m.wall((ex, BACK), (wx, BACK))
    L, c = w.length, ex - AXIS
    z = lambda s: TOP + lift - fall * abs(s - c)
    k, lo, hi = 4.6, 12.7, 13.35
    niche = [(1.1, 13.55), (1.1, 13.95), (.85, 14.05), (.72, 14.45), (.45, 14.55), (.3, 14.88)]
    outline = [(0, 0), (L, 0), (L, z(L)), (c + k, z(c + k)), (c + k, lo), (c + 1.1, hi)]
    outline += [(c + a, b) for a, b in niche] + [(c - a, b) for a, b in niche[::-1]]
    outline += [(c - 1.1, hi), (c - k, lo), (c - k, z(c - k)), (0, z(0))]
    slab(m, w, outline, 0, -.4, WALL)
    # The raised center is a full block, about two metres deep.
    x0, x1 = AXIS - k, AXIS + k
    y = BACK - 2.1
    for a, b in ((x0, AXIS), (AXIS, x1)):
        za, zb = (lo, hi + .1) if a == x0 else (hi + .1, lo)
        m.quad((a, y, 10.9), (b, y, 10.9), (b, y, zb), (a, y, za), WALL)
        m.quad((a, y, za), (b, y, zb), (b, BACK - .3, zb), (a, BACK - .3, za), TILE)
    m.quad((x0, BACK, 10.8), (x0, y, 10.8), (x0, y, lo), (x0, BACK, lo), WALL)
    m.quad((x1, y, 10.8), (x1, BACK, 10.8), (x1, BACK, lo), (x1, y, lo), WALL)
    line = outline[2:]
    for p, q in zip(line, line[1:]):
        m.beam(w.pt(*p, -.12), w.pt(*q, -.12), .13, COPE, 5 if m.detail else 3)
    for s in (c - k, c + k):
        w.box(s, 0, .16, .3, lo, SHADE)
    w.panel(c, 12.55, 1.5, 1.75, WHITE, .04)
    w.arch(c, 12.85, .8, 1.35, "c9b98c", .07, n)
    cross(m, AXIS, BACK - .15, 14.85, 2.15, metal("6b6460"), .06)
    # Tall window in its white shouldered surround.
    w.panel(c, 4.9, 3.0, .75, WHITE, .05)
    w.panel(c, 5.65, 2.2, .7, WHITE, .05)
    w.arch(c, 5.4, 1.75, 4.1, WHITE, .06, n)
    w.arch(c, 5.55, .95, 3.55, LAMP, .1, n)
    if m.detail:
        for i in range(1, 6):
            w.panel(c, 5.55 + i * .56, .95, .09, WHITE, .13)
    # Doors under a thin canopy.
    w.box(c, 3.2, 9.4, 1.5, .22, WHITE, out=.7)
    for s in (-2.8, 0, 2.8):
        w.panel(c + s, .1, 1.9, 2.6, TRIM, .04)
        w.panel(c + s, .15, 1.7, 2.45, LAMP if s == 0 else DOOR, .07)
        w.panel(c + s, .15, .07, 2.45, IRON, .1)
    w.box(L / 2, 0, L, .08, .5, TRIM)


def courtyard(m):
    # Tiled walk beside the nave, then the pleated shade roofs on slim posts.
    y0, y1 = 20.3, 49
    roof(m, (13.5, 30, 3.62), (13.5, y1, 3.62), (9.2, y1, 4.75), (9.2, 30, 4.75), PARISH)
    folds = [(13.6, 3.55), (18.2, 5.7), (22.9, 3.75), (27.9, 5.4)]
    def end(x):
        return y0 if x <= 22.4 else y0 + (x - 22.4) * 1.18
    for (a, za), (b, zb) in zip(folds, folds[1:]):
        p = [(a, end(a), za), (b, end(b), zb), (b, y1, zb), (a, y1, za)]
        m.quad(*p, CLOTH)
        m.quad(*[(x, y, z - .05) for x, y, z in p[::-1]], "cfc6b5")
    p = [(22.1, 19.4, 4.05), (24.1, 16.7, 5.05), (30.9, 25.2, 5.05), (30.9, 30, 5.05), (28, 30, 4.05), (28, 26.6, 4.05)]
    for tri in ((0, 1, 2), (0, 2, 5), (5, 2, 3), (5, 3, 4)):
        m.tri(*[p[i] for i in tri], "dcd4c4")
        m.tri(*[(p[i][0], p[i][1], p[i][2] - .05) for i in tri[::-1]], "cfc6b5")
    # Market stall roof between the palms.
    x0, x1, a, b = 10, 16.1, 7, 20
    m.quad((x1, a, 3.4), (x1, b, 3.4), (13, b, 4.75), (13, a, 4.75), CLOTH)
    m.quad((x0, b, 3.4), (x0, a, 3.4), (13, a, 4.75), (13, b, 4.75), CLOTH)
    m.quad((x0, a, 3.35), (x0, b, 3.35), (13, b, 4.7), (13, a, 4.7), "cfc6b5")
    m.quad((x1, b, 3.35), (x1, a, 3.35), (13, a, 4.7), (13, b, 4.7), "cfc6b5")
    for y in (a + .1, 13.5, b - .1):
        for x in (x0 + .1, x1 - .1):
            m.box(x, y, 0, .14, .14, 3.38, "6b4a3c", top=False, bottom=False)
    for i in range(6 if m.detail else 3):
        y = y0 + .3 + i * (5.65 if m.detail else 14)
        for x, z in ((13.6, 3.5), (22.6, 3.7)):
            if y >= end(x):
                m.box(x, y, 0, .14, .14, z, "6b4a3c", top=False, bottom=False)
    for y in (26, 36, 46):
        m.light(18.2, y, 3.4, 6, "ffc987")
    # Low parish shop on the corner: flat roof inside a parapet.
    r = [(17, 13.1), (23.9, 8.8), (36.6, 24), (36.6, 30), (31.3, 30), (31.3, 25.2), (24, 16.5), (21.8, 18.7)]
    m.prism(r, 0, 5.2, WALL, cap=False)
    m.cap(r, 3.65, DECK)
    for p, q in zip(r, r[1:] + r[:1]):
        w = m.wall(p, q)
        m.quad(w.pt(w.length, 3.6, -.25), w.pt(0, 3.6, -.25), w.pt(0, 5.2, -.25), w.pt(w.length, 5.2, -.25), SHADE)
        w.box(w.length / 2, 5.14, w.length, .4, .16, COPE, out=-.1)
        w.box(w.length / 2, 0, w.length, .1, .95, TRIM)
    w = m.wall(r[1], r[2])
    for i, lit in enumerate((0, 1, 0, 0, 1, 0)):
        opening(m, w, 1.9 + i * 3.2, 1.35, 1.5, 1.8, lit)
    w = m.wall(r[0], r[1])
    opening(m, w, 2, 1.35, 1.4, 1.8, 0)
    w.panel(5.6, .1, 1.2, 2.4, TRIM, .06)
    m.box(33.1, 26, 3.6, 2.7, 4.1, 2.9, WALL)
    m.box(33.1, 26, 6.5, 3.0, 4.4, .16, COPE)
    if m.detail:
        for x, y in ((25.5, 14), (30.6, 20.5), (31.4, 23.2)):
            m.box(x, y, 3.65, 1.2, 1.1, 1.0, metal("b4b6b3"), .7)
    for x, y, h in ((10.4, 19.6, 14), (9.7, 12.7, 14.3), (9.7, 6.4, 13.8)):
        m.tree(x, y, 0, h, "palm")


def gate(m):
    """Street wall with a tiled coping and an open gateway."""
    y0, y1 = .55, 1.5
    for a, b in ((5.5, 8.6), (11.8, 15.3)):
        m.box((a + b) / 2, (y0 + y1) / 2, 0, b - a, y1 - y0, 3.75, WALL, bottom=False)
        m.box((a + b) / 2, y0, 0, b - a, .12, .95, TRIM)
        roof(m, (a, .1, 3.7), (b, .1, 3.7), (b, y1, 4.35), (a, y1, 4.35), TILE)
        m.quad((b, y1, 3.7), (a, y1, 3.7), (a, y1, 4.35), (b, y1, 4.35), WALL)
        for x, u, v in ((a, y1, y0), (b, y0, y1)):
            w = m.wall((x, u), (x, v))
            m.tri(w.pt(0, 3.7), w.pt(w.length, 3.7), w.pt(0 if x == a else w.length, 4.3), WALL)
        w = m.wall((a, y0), (b, y0))
        opening(m, w, w.length / 2, 1.5, 1.0, 1.5, a > 9)
        if m.detail:
            for i in range(6):
                w.panel(w.length / 2 - .42 + i * .168, 1.5, .03, 1.5, IRON, .14)
    # Lintel over the gateway. Its sign panel is left blank.
    m.box(10.2, 1, 3.05, 3.7, 1.15, 1.45, WALL)
    m.box(10.2, 1, 4.5, 4.0, 1.4, .16, TRIM)
    if m.detail:
        m.box(10.2, .4, 3.3, 2.9, .1, .9, SHADE)
    for x in (8.5, 11.9):
        m.box(x, .95, 0, .5, 1.25, 4.5, WHITE)
        m.box(x, .95, 4.66, .4, .4, .4, WHITE)
    m.prism([(9.6, .8), (10.8, .8), (10.8, 1.2), (9.6, 1.2)], 4.66, 5.1, WHITE, roof=[(10, .9), (10.4, .9), (10.4, 1.1), (10, 1.1)])
    m.light(10.2, .3, 2.6, 4, "ffc987")


def parish(m):
    """Two-story priests' house: a long wing and a hipped block around a roof well."""
    e, h = 6.85, 9.05
    x0, x1, x2, y0, y1, y2 = 14.6, 16.8, 36.8, 50.7, 30.5, 72.4
    body = [(16.8, y0), (30.1, y0), (30.1, y1), (x2, y1), (x2, 67.1), (33.9, y2), (x0, y2), (x0, 67.6), (9.2, 67.6), (9.2, 55.3), (16.8, 55.3)]
    m.prism(body, 0, 6.95, WALL, cap=False)
    # Wing: ridge at 33.5, hipped toward the street.
    r = 33.45
    top = 8.12
    roof(m, (29.7, 30.1, e), (37.2, 30.1, e), (r, 33, top), (r, 33, top), PARISH)
    roof(m, (37.2, 30.1, e), (37.2, 53.8, e), (33.6, 53.8, top), (r, 33, top), PARISH)
    roof(m, (29.7, 50.3, e), (29.7, 30.1, e), (r, 33, top), (33.6, 53.8, top), PARISH)
    # Main block rises from every eave to the rim of the well.
    a, b, c, d = 22.4, 31.3, 56.3, 66.6
    roof(m, (16.4, 50.3, e), (29.7, 50.3, e), (b, c, h), (a, c, h), PARISH)
    m.tri((29.7, 50.3, e), (33.6, 53.8, top), (b, c, h), PARISH)
    roof(m, (37.2, 53.8, e), (37.2, 67.2, e), (b, d, h), (b, c, h), PARISH)
    m.tri((37.2, 53.8, e), (b, c, h), (33.6, 53.8, top), PARISH)
    roof(m, (37.2, 67.2, e), (34.2, 72.8, e), (b, d, h), (b, d, h), PARISH)
    roof(m, (34.2, 72.8, e), (14.2, 72.8, e), (a, d, h), (b, d, h), PARISH)
    roof(m, (14.2, 72.8, e), (14.2, 67.9, e), (a, c, h), (a, d, h), PARISH)
    m.quad((14.2, 67.9, e), (14.2, 55, e), (16.4, 50.3, e), (a, c, h), PARISH)
    m.quad((a, c, h), (b, c, h), (b, c, 7.85), (a, c, 7.85), SHADE)
    m.cap([(a, c), (b, c), (b, d), (a, d)], 7.85, "b8b2a6")
    ringed = [(a, c), (b, c), (b, d), (a, d)]
    for p, q in zip(ringed, ringed[1:] + ringed[:1]):
        m.quad((*q, 7.85), (*p, 7.85), (*p, h), (*q, h), SHADE)
        m.beam((*p, h), (*q, h), .11, COPE, 4)
    steel = metal("c0c2bd")
    for x, y, w, l, t in ((27.3, 63.2, 1.9, 2.5, 1.0), (25.6, 60.3, 2.4, 1.6, .9), (25.7, 58.6, 1.8, 1.8, .95), (28.5, 58.4, 1.8, 2.8, .95), (24.7, 65.7, 1.3, 1.0, .9)):
        m.box(x, y, 7.85, w, l, t, steel, bottom=False)
    # Twin gables tie the house to the nave.
    for s, mid, t, z in ((55, 59.4, 62.1, 8.45), (62.1, 64.4, 67.9, 8.2)):
        g = 7.75 if s > 60 else e
        f = 7.75 if s < 60 else e
        far = 14.2 + (z - e) / (h - e) * 8.2 + 1.2
        m.quad((9.3, s, g), (far, s, g), (far, mid, z), (9.3, mid, z), PARISH)
        m.quad((far, t, f), (9.3, t, f), (9.3, mid, z), (far, mid, z), PARISH)
    # Flat one-story link behind the courtyard.
    link = [(9.2, 49.9), (16.8, 49.9), (16.8, 55.3), (9.2, 55.3)]
    m.prism(link, 0, 4.6, WALL, "b8b2a6")
    for i, w in enumerate(m.walls(body)):
        if w.length < 3 or i in (7, 8, 10):
            continue
        k = max(1, round(w.length / 3.35))
        if m.detail:
            w.box(w.length / 2, 3.35, w.length, .16, .14, TRIM)
        w.box(w.length / 2, 0, w.length, .1, .6, TRIM)
        for j in range(k):
            for f, z in enumerate((1.05, 4.3)):
                opening(m, w, w.length * (j + .5) / k, z, 1.15, 1.5, (j * 7 + f * 3 + i * 5) % 9 in (1, 4))
    # Courtyard balcony along the wing.
    m.box(29.7, 40.4, 3.2, .95, 17.6, .16, TRIM)
    m.box(29.27, 40.4, 4.15, .08, 17.6, .08, "6b4a3c")
    for i in range(36 if m.detail else 0):
        y = 31.7 + 17.4 * i / 35
        m.box(29.27, y, 3.36, .05, .05, .8, "6b4a3c", top=False, bottom=False)


def build(m):
    front(m)
    belfry(m)
    church(m)
    transept(m)
    nave(m)
    courtyard(m)
    gate(m)
    parish(m)
