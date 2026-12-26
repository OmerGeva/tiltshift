"""National Museum of Singapore. Stamford Road is on the negative Y side.

The origin is under the rotunda. Three parallel ranges run along X: the 1887
front with its domed centre, the long 1907 range, and the 2006 glass and metal
extension with its round glass drum.
"""
from math import cos, hypot, pi, sin, tau

from art import (circle, clay, curtain, edges, floodlit, glass, metal, pavers,
                 rectangle, shingle, warm, washed)

PLACE = dict(
    name="National Museum of Singapore",
    at=[103.8487097, 1.2967428],
    angle=130.4,
    group="attraction",
    view=[0, 14, 7, 18.6, 58, 205],
    detail=60,
    replace=[
        [[-36.8, -7.3], [-10.4, -7.3], [-10.4, -11.5], [-6.6, -11.5], [-6.6, -18.7], [6.6, -18.7],
         [6.6, -11.5], [10.4, -11.5], [10.4, -7.3], [36.8, -7.3], [36.8, 5.7], [10.4, 5.7],
         [10.4, 10.6], [3.4, 10.6], [3.4, 22], [-3.4, 22], [-3.4, 10.6], [-10.4, 10.6], [-10.4, 5.7], [-36.8, 5.7]],
        [[-82.3, 19.8], [49.1, 19.8], [49.1, 13.2], [59.5, 13.2], [59.5, 19.8], [83.1, 19.8],
         [83.1, 34.5], [-82.3, 34.5]],
        [[-46, 43], [-36, 43], [-36, 34.5], [36.4, 34.5], [36.4, 46.8], [70.7, 46.8], [70.7, 67], [-46, 67]],
    ],
    lot=dict(
        ground=[[-83.2, 18.9], [-37.7, 18.9],
                [-37.7, -8.2], [-11.3, -8.2], [-11.3, -12.4], [-7.5, -12.4], [-7.5, -19.6], [7.5, -19.6],
                [7.5, -12.4], [11.3, -12.4], [11.3, -8.2], [37.7, -8.2], [37.7, 6.6], [22, 6.6],
                [22, 18.9], [48.2, 18.9], [48.2, 12.3], [60.4, 12.3],
                [60.4, 18.9], [84, 18.9], [84, 35.4], [71.6, 35.4], [71.6, 67.9], [-46.9, 67.9],
                [-46.9, 35.4], [-83.2, 35.4]],
        surface="plaza"),
)

WALL = "bbb4aa"
TRIM = "f3f0e8"
SHADOW = "948e87"
SHUTTER = "7f8b95"
DARK = glass("34434d")
ROOM = warm("7f8b95")             # a shutter by day, an occupied room at night
TILE = clay("9c5b49")
DECK = "a9a69f"
ZINC = metal("9fabb3")
SCALE = shingle("98a5ae")
STEEL = metal("8b9599")
GREEN = glass("35544f")
PANEL = metal("a5a79f")

BAND, UPPER, CORNICE, DECKZ, RAIL = 6.2, 7.25, 12.2, 13.2, 14.3
FRONT = [(-36.7, -7.2), (-24.7, -7.2), (-24.7, -6.3), (-10.35, -6.3), (-10.35, -11.4), (-6.5, -11.4),
         (-6.5, -18.6), (6.5, -18.6), (6.5, -11.4), (10.35, -11.4), (10.35, -6.3), (24.7, -6.3),
         (24.7, -7.2), (36.7, -7.2), (36.7, 5.6), (10.35, 5.6), (10.35, 10.5), (-10.35, 10.5),
         (-10.35, 5.6), (-36.7, 5.6)]
MIDDLE = [(-82.2, 19.9), (-71.6, 19.9), (-71.6, 22), (-36.1, 22), (-36.1, 19.9), (-31.4, 19.9), (-31.4, 22),
          (26, 22), (26, 19.9), (36.4, 19.9), (36.4, 22), (49.2, 22), (49.2, 13.3), (59.4, 13.3), (59.4, 22),
          (73, 22), (73, 19.9), (83, 19.9), (83, 34.4), (-82.2, 34.4)]
DRUM = (-33.9, 55, 12)


def grow(ring, d):
    """Offset a square-cornered counterclockwise outline."""
    out = []
    for i, (x, y) in enumerate(ring):
        (a, b), (c, e) = ring[i - 1], ring[(i + 1) % len(ring)]
        l, r = hypot(x - a, y - b), hypot(c - x, e - y)
        out.append((x + d * ((y - b) / l + (e - y) / r), y - d * ((x - a) / l + (c - x) / r)))
    return out


def band(m, ring, z, h, d, tint=TRIM, inner=None):
    outer = grow(ring, d)
    m.sides(outer, z, outer, z + h, tint)
    m.cap(outer, z + h, tint, [inner or ring])


def hip(m, x0, y0, x1, y1, z, top, run=None, tint=TILE):
    """A hipped roof with its ridge along the longer side."""
    if x1 - x0 >= y1 - y0:
        c, r = (y0 + y1) / 2, run if run is not None else (y1 - y0) / 2
        a, b = (x0 + r, c), (x1 - r, c)
        m.quad((x0, y0, z), (x1, y0, z), (*b, top), (*a, top), tint)
        m.quad((x1, y1, z), (x0, y1, z), (*a, top), (*b, top), tint)
        m.tri((x1, y0, z), (x1, y1, z), (*b, top), tint)
        m.tri((x0, y1, z), (x0, y0, z), (*a, top), tint)
    else:
        c, r = (x0 + x1) / 2, run if run is not None else (x1 - x0) / 2
        a, b = (c, y0 + r), (c, y1 - r)
        m.quad((x1, y0, z), (x1, y1, z), (*b, top), (*a, top), tint)
        m.quad((x0, y1, z), (x0, y0, z), (*a, top), (*b, top), tint)
        m.tri((x0, y0, z), (x1, y0, z), (*a, top), tint)
        m.tri((x1, y1, z), (x0, y1, z), (*b, top), tint)


def lit(seed, i, floor):
    """The same scattered rooms at both detail levels."""
    return (i * 7 + seed * 5 + floor * 3 + i * i) % 11 in (0, 4)


def bay(m, w, s, step, seed, i, front, ground=True, arched=False):
    """One bay: round-headed below, a hooded shuttered window and vent above."""
    n = 6 if m.detail and front else 4
    if ground:
        tint = ROOM if lit(seed, i, 0) else SHUTTER
        if m.detail:
            w.arch(s, 1.6, 2.05, 4.05, TRIM, .05, n)
            w.arch(s, 1.75, 1.4, 3.45, tint, .1, n)
            w.box(s, 1.45, 2.1, .4, .2, TRIM, top=TRIM)
            if front:                               # rusticated jambs
                for k in range(4):
                    w.panel(s, 1.95 + k * .68, 2.4, .3, TRIM, .04)
        else:
            w.panel(s, 1.75, 1.4, 3.3, tint, .12)
    tint = ROOM if lit(seed, i, 1) else SHUTTER if (i + seed) % 3 else DARK
    w.panel(s, 7.75, 1.75 if m.detail else 1.6, 2.95, TRIM, .05)
    if arched and m.detail:
        w.arch(s, 7.95, 1.15, 2.5, tint, .1, n)
    else:
        w.panel(s, 7.95, 1.15, 2.5, tint, .12)
    if m.detail:
        w.panel(s, 11.4, 1.35, .5, SHADOW, .05)
        if tint is not ROOM:
            w.panel(s, 7.95, .07, 2.5, TRIM, .13)
        if front:
            w.box(s, 7.55, 1.9, .4, .18, TRIM)
            w.box(s, 10.7, 2.05, .5, .14, TRIM)
            a, b, c = (w.pt(s + u, z, .22) for u, z in ((-1, 10.84), (1, 10.84), (0, 11.25)))
            m.tri(a, b, c, TRIM)


def pilaster(m, w, s, front, ground=True):
    if m.detail:
        if ground:
            w.panel(s, 1.2, .72, BAND - 1.2, TRIM, .12)
            if front:
                for k in range(6):
                    w.panel(s, 1.85 + k * .7, .72, .07, SHADOW, .14)
        w.box(s, UPPER, .62, .36, CORNICE - UPPER, TRIM)
        if front:
            w.box(s, CORNICE - .42, .92, .5, .34, TRIM)
    else:
        w.panel(s, UPPER, .62, CORNICE - UPPER, TRIM, .14)
        if ground:
            w.panel(s, 1.2, .7, BAND - 1.2, TRIM, .12)


def balustrade(m, ring, front, skip=()):
    """Open balusters between posts. Skipped edges carry a pediment."""
    for i, w in enumerate(m.walls(ring)):
        if i in skip:
            continue
        L = w.length
        if not m.detail:                            # the same rail as a slim closed strip
            a, b, c, d = (w.pt(s, z, o) for s, z, o in ((0, RAIL, 0), (L, RAIL, 0), (L, RAIL, -.38), (0, RAIL, -.38)))
            w.panel(L / 2, DECKZ, L, RAIL - DECKZ, "dedbd3", 0)
            m.quad(a, b, c, d, TRIM)
            m.quad(w.pt(L, DECKZ, -.38), w.pt(0, DECKZ, -.38), d, c, "dedbd3")
            for k in range(max(1, round(L / 7.6))):
                w.panel(min(max(L * k / max(1, round(L / 7.6)), .3), L - .3), DECKZ, .6, RAIL - DECKZ, TRIM, .05)
            continue
        w.box(L / 2, RAIL - .2, L, .36, .2, TRIM, out=-.2)
        w.box(L / 2, DECKZ, L, .32, .24, TRIM, out=-.2)
        if m.detail and front(i):
            n = max(2, round(L / .62))
            for k in range(n):
                s = L * (k + .5) / n
                m.quad(w.pt(s - .13, DECKZ + .2, -.1), w.pt(s + .13, DECKZ + .2, -.1),
                       w.pt(s + .13, RAIL - .2, -.1), w.pt(s - .13, RAIL - .2, -.1), TRIM)
                m.quad(w.pt(s + .13, DECKZ + .2, -.3), w.pt(s - .13, DECKZ + .2, -.3),
                       w.pt(s - .13, RAIL - .2, -.3), w.pt(s + .13, RAIL - .2, -.3), TRIM)
        else:
            w.box(L / 2, DECKZ + .2, L, .1, RAIL - DECKZ - .4, "d3cfc7", out=-.2)
        n = max(1, round(L / 7.6))
        for k in range(n):
            s = min(max(L * k / n, .2), L - .2)
            w.box(s, DECKZ, .6, .55, RAIL - DECKZ + .12, TRIM, out=-.2)
            if m.detail:
                x, y = w.xy(s, -.2)
                m.ellipsoid(x, y, RAIL + .42, .28, .28, .34, TRIM, 5, 3)


def palace(m, ring, base, seed, counts, front, plain=()):
    """Walls, storeys and cornices shared by both classical ranges."""
    m.sides(base, 0, base, BAND, WALL)
    m.sides(ring, BAND, ring, DECKZ, WALL)
    m.cap(ring, DECKZ, DECK)
    if m.detail:
        band(m, base, 0, 1.2, .16)
        band(m, ring, BAND, .55, .12)
        band(m, ring, CORNICE, .5, .14)
    band(m, ring, BAND + .55, .5, .42)
    band(m, ring, CORNICE + .5, .5, .62)
    if m.detail:                                    # shadow line under each cornice
        for i, w in enumerate(m.walls(ring)):
            if front(i) and w.length > 2.5:
                n = round(w.length / .72)
                for k in range(n):
                    w.panel(w.length * (k + .5) / n, BAND + .2, .3, .33, SHADOW, .14)
    for i, w in enumerate(m.walls(ring)):
        if w.length < 2.5:
            continue
        n = counts.get(i, max(1, round(w.length / 3.93)))
        step = w.length / n
        for k in range(n):
            s = (k + .5) * step
            x, y = w.xy(s)
            if any(a < x < c and b < y < d for a, b, c, d in plain):
                continue
            below = ring is MIDDLE or i not in (5, 6, 7)
            bay(m, w, s, step, seed + i, k, front(i), below, ring is FRONT and i in (2, 6, 10))
        for k in range(n + 1):
            s = min(max(k * step, .36), w.length - .36)
            x, y = w.xy(s)
            if not any(a < x < c and b < y < d for a, b, c, d in plain):
                pilaster(m, w, s, front(i), ring is MIDDLE or i not in (5, 6, 7))


def arcade(m, w, n, half, spring, back=.95):
    """A pierced wall with round arches and deep reveals."""
    k = 8 if m.detail else 4
    step = w.length / n
    at = 0
    for i in range(n):
        s = (i + .5) * step
        w.panel((at + s - half) / 2, 0, s - half - at, BAND, TRIM, 0)
        at = s + half
        arc = [(s + half * cos(pi * j / k), spring + half * sin(pi * j / k)) for j in range(k + 1)]
        for (a, za), (b, zb) in edges(arc[:]):
            if (a, za) == arc[-1]:
                break
            m.quad(w.pt(b, zb), w.pt(a, za), w.pt(a, BAND), w.pt(b, BAND), TRIM)
            m.quad(w.pt(a, za), w.pt(b, zb), w.pt(b, zb, -back), w.pt(a, za, -back), WALL)
            m.quad(w.pt(a, za, -back), w.pt(b, zb, -back), w.pt(b, BAND, -back), w.pt(a, BAND, -back), WALL)
        for e, flip in ((s - half, 0), (s + half, 1)):
            p = [w.pt(e, 0), w.pt(e, 0, -back), w.pt(e, spring, -back), w.pt(e, spring)]
            m.quad(*(p[::-1] if flip else p), WALL)
        if m.detail:                                # voussoir joints
            for j in range(1, 8):
                a = pi * j / 8
                p, q = (w.pt(s + r * cos(a), spring + r * sin(a), .03) for r in (half + .06, half + .62))
                u, v = -.035 * sin(a), .035 * cos(a)
                dx, dy = w.cs * u, w.sn * u
                m.quad((p[0] - dx, p[1] - dy, p[2] - v), (q[0] - dx, q[1] - dy, q[2] - v),
                       (q[0] + dx, q[1] + dy, q[2] + v), (p[0] + dx, p[1] + dy, p[2] + v), SHADOW)
    w.panel((at + w.length) / 2, 0, w.length - at, BAND, TRIM, 0)
    if m.detail:
        ends = [0] + [e for i in range(n) for e in ((i + .5) * step - half, (i + .5) * step + half)] + [w.length]
        for a, b in zip(ends[::2], ends[1::2]):
            for j in range(5):
                w.panel((a + b) / 2, 1.3 + j * .62, b - a, .06, SHADOW, .02)


def front(m):
    base = FRONT[:6] + FRONT[8:]
    base = [p for p in base if p not in ((-6.5, -11.4), (6.5, -11.4))]
    street = lambda i: i <= 13
    palace(m, FRONT, base, 1, {0: 3, 2: 5, 10: 5, 12: 3, 16: 5}, street, [(-3.4, 10, 3.4, 11)])
    balustrade(m, FRONT, street, (0, 12))
    # Porte-cochere: three arches to the street, one at each side.
    arcade(m, m.wall((-6.5, -18.6), (6.5, -18.6)), 3, 1.55, 3.9)
    arcade(m, m.wall((-6.5, -11.4), (-6.5, -18.6)), 1, 1.9, 3.6)
    arcade(m, m.wall((6.5, -18.6), (6.5, -11.4)), 1, 1.9, 3.6)
    w = m.wall((-6.5, -11.4), (6.5, -11.4))
    w.arch(6.5, 1.1, 2.7, 4.6, TRIM, .2, 8)
    w.arch(6.5, 1.1, 2.1, 4.25, warm("3a3d3e"), .24, 8)
    for s in (2.2, 10.8):
        w.arch(s, 1.7, 1.9, 3.7, TRIM, .2, 6)
        w.arch(s, 1.85, 1.3, 3.2, SHUTTER, .24, 6)
    for k in range(5 if m.detail else 2):
        q = 5 if m.detail else 2
        m.box(0, -11.6 - .19 * (q - k), 0, 4.6 + .7 * (q - k), .38 * (q - k), 1.1 * (k + 1) / q, "a8a39b", bottom=False)
    m.light(0, -14.8, 4.6, 7, "ffc987")
    # A solid attic panel interrupts the parapet above the entrance.
    m.box(0, -18.45, DECKZ, 5.2, .7, 1.5, TRIM)
    m.box(0, -18.45, DECKZ + 1.5, 5.5, .95, .16, TRIM)
    for x in (-5.9, 5.9):
        m.beam((x, -17.9, DECKZ), (x, -17.9, 20.6), .07, "e8e8e4", 4)
        m.box(x, -17.9, 20.6, .24, .24, .22, "e8e8e4")
    hip(m, -5.6, -17.6, 5.6, -9.2, DECKZ, 14.7)
    for side in (-1, 1):
        wing(m, side)
    # Glazed corridor back to the 1907 range.
    link = glass("7f9ba4")
    for x in (-3.1, 3.1):
        a, b = ((10.5, 22) if x > 0 else (22, 10.5))
        w = m.wall((x, a), (x, b))
        w.panel(5.75, 0, 11.5, 9.6, WALL, 0)
        for s in (2, 5.75, 9.5):
            w.panel(s, 1.8, 1.3, 3, ROOM if s == 5.75 else DARK, .06)
            w.panel(s, 6.6, 1.3, 2, DARK, .06)
    m.quad((3.3, 10.5, 9.6), (3.3, 22, 9.6), (0, 22, 11.4), (0, 10.5, 11.4), link)
    m.quad((-3.3, 22, 9.6), (-3.3, 10.5, 9.6), (0, 10.5, 11.4), (0, 22, 11.4), link)
    for k in range(9 if m.detail else 0):
        y = 10.9 + k * 1.33
        for x in (-3.3, 3.3):
            m.beam((x, y, 9.66), (0, y, 11.46), .05, TRIM, 3)


def wing(m, side):
    """A tiled wing that ends in a pedimented three-bay pavilion."""
    def f(x, y, z): return (side * x, y, z)
    def q(a, b, c, d, t): m.quad(*((a, b, c, d) if side > 0 else (d, c, b, a)), t)
    def t3(a, b, c, t): m.tri(*((a, b, c) if side > 0 else (c, b, a)), t)
    lo, ridge, mid = DECKZ, 15.6, -.35
    q(f(10.8, -5.4, lo), f(30.7, -5.4, lo), f(30.7, mid, ridge), f(10.8, mid, ridge), TILE)
    q(f(30.7, 4.7, lo), f(10.8, 4.7, lo), f(10.8, mid, ridge), f(30.7, mid, ridge), TILE)
    t3(f(10.8, 4.7, lo), f(10.8, -5.4, lo), f(10.8, mid, ridge), WALL)
    # Pavilion roof runs back from the pediment and is hipped at the rear.
    c, h, top, y0, y1 = 30.7, 6.0, 15.95, -7.2, 4.8
    e = h - .75
    zc = lo + (top - lo) * .06
    q(f(c + e, y0, zc), f(c + e, y1, zc), f(c, y1 - 4.5, top), f(c, y0, top), TILE)
    q(f(c - e, y1, zc), f(c - e, y0, zc), f(c, y0, top), f(c, y1 - 4.5, top), TILE)
    t3(f(c + e, y1, zc), f(c - e, y1, zc), f(c, y1 - 4.5, top), TILE)
    # Pediment, deliberately without its heraldic relief.
    f0, b0, eave, apex = -7.45, -6.6, DECKZ, 16.15
    t3(f(c - h, f0, eave), f(c + h, f0, eave), f(c, f0, apex), TRIM)
    t3(f(c + h, b0, eave), f(c - h, b0, eave), f(c, b0, apex), TRIM)
    t3(f(c - h * .74, f0 - .03, eave + .3), f(c + h * .74, f0 - .03, eave + .3), f(c, f0 - .03, apex - .55), WALL)
    for a, b in ((c - h - .55, c), (c, c + h + .55)):
        za, zb = (eave, apex + .1) if b == c else (apex + .1, eave)
        yf, yb, d = f0 - .4, b0, .32
        q(f(a, yf, za + d), f(b, yf, zb + d), f(b, yb, zb + d), f(a, yb, za + d), TRIM)
        q(f(a, yf, za), f(b, yf, zb), f(b, yf, zb + d), f(a, yf, za + d), TRIM)
        q(f(b, yb, zb), f(a, yb, za), f(a, yb, za + d), f(b, yb, zb + d), TRIM)


def rotunda(m):
    n = 32 if m.detail else 16
    m.column(0, 0, DECKZ, 7.9, .9, TRIM, n)
    m.column(0, 0, DECKZ + .9, 7.4, 4.3, floodlit(WALL), n, cap=False)
    for i in range(8):
        a = tau * i / 8 - pi / 2
        r = 7.44
        c, s = cos(a), sin(a)
        w = m.wall((r * c + 1.6 * s, r * s - 1.6 * c), (r * c - 1.6 * s, r * s + 1.6 * c))
        w.arch(1.6, 14.35, 2.1, 3.35, TRIM, .06, 8 if m.detail else 4)
        w.arch(1.6, 14.45, 1.5, 2.95, warm("566773"), .12, 8 if m.detail else 4)
        if m.detail:
            w.panel(1.6, 14.45, .08, 2.9, TRIM, .15)
            w.panel(1.6, 16.55, 1.5, .1, TRIM, .15)
        for d in (-.095, .095) if m.detail else (0,):
            b = a + pi / 8 + d
            m.box(7.42 * cos(b), 7.42 * sin(b), 14.1, .5, .42 if d else 1.4, 4.1, TRIM, b, top=False, bottom=False)
    for z, r, h in ((18.1, 7.75, .35), (18.45, 8.3, .4), (18.85, 7.9, .3)):
        m.column(0, 0, z, r, h, TRIM, n)
    if m.detail:
        for i in range(16):
            a = tau * (i + .5) / 16
            m.column(8.0 * cos(a), 8.0 * sin(a), 18.85, .17, .75, TRIM, 5, .06)
    # Zinc fish-scale skirt, a ring of coloured lights, then a smooth crown.
    R, H, z0 = 7.35, 6.75, 19.15
    n = 36 if m.detail else 18
    ring = lambda t: (R * cos(t), z0 + H * sin(t))
    deg = pi / 180
    skirt = [0, 12, 24, 36] if m.detail else [0, 18, 36]
    m.lathe(0, 0, [ring(t * deg) for t in skirt], SCALE, n)
    lights = [36, 49, 62] if m.detail else [36, 62]
    amber, teal = warm("a59a80"), warm("7f9499")
    for t, u in zip(lights, lights[1:]):
        (r1, z1), (r2, z2) = ring(t * deg), ring(u * deg)
        for i in range(n):
            a, b = tau * i / n, tau * (i + 1) / n
            c = a + (b - a) * .62
            for p, q, tint in ((a, c, amber if i % 2 else teal), (c, b, ZINC)):
                m.quad((r1 * cos(p), r1 * sin(p), z1), (r1 * cos(q), r1 * sin(q), z1),
                       (r2 * cos(q), r2 * sin(q), z2), (r2 * cos(p), r2 * sin(p), z2), tint)
    m.lathe(0, 0, [ring(t * deg) for t in ([62, 71, 81, 90] if m.detail else [62, 76, 90])], ZINC, n)
    m.column(0, 0, 25.8, .55, .3, ZINC, 8)
    m.ellipsoid(0, 0, 26.55, .46, .46, .45, ZINC, 8, 5 if m.detail else 3)
    m.beam((0, 0, 26.9), (0, 0, 28.3), .05, ZINC, 4)


def middle(m):
    street = lambda i: False
    palace(m, MIDDLE, MIDDLE, 4, {4: 1}, street, [(-3.4, 21, 3.4, 23), (-37, 34, 37, 35)])
    balustrade(m, MIDDLE, street)
    # Two-tier tiled roof with a dark ventilating gap.
    c = 28.2
    x0, x1, y0, y1 = -81.2, 82, 22.9, 33.5
    r, z1 = 2.4, 14.75
    low = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    high = [(x0 + r, y0 + r), (x1 - r, y0 + r), (x1 - r, y1 - r), (x0 + r, y1 - r)]
    m.sides(low, DECKZ, high, z1, TILE)
    m.sides(high, z1, high, 15.35, "54443c")
    hip(m, x0 + 1.7, y0 + 1.7, x1 - 1.7, y1 - 1.7, 15.3, 17.3)
    m.beam((x0 + 5.3, c, 17.32), (x1 - 5.3, c, 17.32), .13, clay("854a3b"), 4)
    m.quad((50.2, 25.3, DECKZ), (50.2, 17.8, DECKZ), (54.3, 17.8, 15.6), (54.3, 25.3, 15.6), TILE)
    m.quad((58.4, 17.8, DECKZ), (58.4, 25.3, DECKZ), (54.3, 25.3, 15.6), (54.3, 17.8, 15.6), TILE)
    m.quad((50.2, 14.3, DECKZ), (58.4, 14.3, DECKZ), (54.3, 17.8, 15.6), (54.3, 17.8, 15.6), TILE)
    m.tri((50.2, 17.8, DECKZ), (50.2, 14.3, DECKZ), (54.3, 17.8, 15.6), TILE)
    m.tri((58.4, 14.3, DECKZ), (58.4, 17.8, DECKZ), (54.3, 17.8, 15.6), TILE)


def extension(m):
    pane, roof = glass("4c656a"), glass("7d9ba6")
    # Glass concourse in the gap behind the 1907 range.
    x0, x1, y0, y1, z = -35.9, 36.3, 34.45, 46.9, 10.9
    m.quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), roof)
    m.quad((x1, y0, 0), (x1, y1, 0), (x1, y1, z), (x1, y0, z), pane)
    m.quad((x0, y1, 0), (x0, y0, 0), (x0, y0, z), (x0, y1, z), pane)
    m.quad((x1, y1, 0), (x0, y1, 0), (x0, y1, z), (x1, y1, z), pane)
    for a, b in (((x1, y0), (x1, y1)), ((x0, y1), (x0, y0))):
        w = m.wall(a, b)
        for k in range(1, 5):
            w.panel(w.length * k / 5, 0, .1, z, STEEL, .05)
        for h in (3.6, 7.2):
            w.panel(w.length / 2, h, w.length, .1, STEEL, .06)
        w.panel(w.length * .3, .2, 2.2, 3.2, warm("60767a"), .04)
        w.panel(w.length * .7, 3.8, 2.2, 3.2, warm("60767a"), .04)
    for k in range(19 if m.detail else 5):
        x = x0 + (x1 - x0) * k / (18 if m.detail else 4)
        m.box(x, (y0 + y1) / 2, z, .12, y1 - y0, .14, "d5dcdc", bottom=False)
    for k in range(1, 4 if m.detail else 1):
        m.box((x0 + x1) / 2, y0 + (y1 - y0) * k / 4, z, x1 - x0, .1, .1, "d5dcdc", bottom=False)
    # Low glazed wing beside the drum, facing Canning Rise.
    a, b, c, d, top = -33.9, 10.8, 46.9, 64.4, 9.6
    m.quad((a, c, top + .35), (b, c, top + .35), (b, d + 1, top + .35), (a, d + 1, top + .35), "8d989b")
    m.box((a + b) / 2, d + .85, top, b - a, .3, .35, STEEL)
    m.quad((b, d, top), (a, d, top), (a, d + 1, top), (b, d + 1, top), STEEL)
    m.quad((b, d, 0), (a, d, 0), (a, d, top), (b, d, top), glass("3a4f53"))
    w = m.wall((b, d), (a, d))
    for h in (3.1, 6.3):
        w.panel(w.length / 2, h, w.length, .11, STEEL, .05)
    for k in range(1, 12):
        w.panel(3.4 * k, 0, .1, top, STEEL, .06)
    for k, h in ((3, .1), (6, 3.25), (7, .1), (4, 6.45)):
        w.panel(3.4 * k + 1.7, h, 3.2, 2.9, warm("4d6568"), .035)
    w.box(4, 0, 7.4, .5, 4.8, "454c4f", out=.3)      # blank entrance wall
    for x, y, u, v, h in ((-12, 52, 9, 4, .7), (1, 57, 5, 6, .9), (-13, 59, 4, 3, .6)):
        m.box(x, y, top + .35, u, v, h, roof if h < .8 else "b9bfbf", bottom=False)
    drum(m)
    hall(m)


def drum(m):
    x, y, r = DRUM
    n, top = 36, 13.4
    if not m.detail:
        n = 18
    k = 36 // n
    m.column(x, y, 0, r, top, GREEN, n, cap=False)
    m.column(x, y, top - .7, r - .5, .2, "87989b", n)
    ring = circle(x, y, r, n)
    m.sides(ring[::-1], top - .5, ring[::-1], top, STEEL)
    ws = m.walls(ring)
    for i, w in enumerate(ws):
        w.panel(0, 0, .14, top, STEEL, .05)
        for h in (4.3, 8.7, top - .2) if m.detail else ():
            w.panel(w.length / 2, h, w.length, .12, STEEL, .06)
        for f in range(3):
            if (i * k // 2 * 5 + f * 7) % 9 == 0 and i % (3 - k) == 0:
                w.panel(w.length / 2 if k == 2 else w.length, f * 4.4 + .15, (w.length if k == 2 else 2 * w.length) - .3,
                        4.0, warm("456660"), .03 if k == 2 else .12)
    m.column(x, y, top - .5, 9.4, .55, STEEL, n)    # head of the inner mesh drum
    for i in range(12 if m.detail else 4):
        a = tau * i / (12 if m.detail else 4)
        m.beam((x + 1.2 * cos(a), y + 1.2 * sin(a), top + .06), (x + r * cos(a), y + r * sin(a), top - .06),
               .09, "c3cbcb", 4)
    m.column(x, y, top, 1.3, .22, "c3cbcb", 12 if m.detail else 6)


def hall(m):
    """Perforated metal gallery floating on a dark recessed base."""
    a, b, c, d, z, top = 10.8, 70.6, 46.9, 66.9, 1.3, 11.8
    m.box((a + b) / 2, (c + d) / 2, 0, b - a - 1.2, d - c - 1.2, z, "3c4447", top=False, bottom=False)
    ring = [(a, c), (b, c), (b, d), (a, d)]
    m.sides(ring, z, ring, top, PANEL)
    m.cap(ring, top - .5, "c9c9c2")
    m.sides(ring[::-1], top - .5, ring[::-1], top, PANEL)
    band(m, ring, top - .02, .14, .08, STEEL, grow(ring, -.3))
    for i, w in enumerate(m.walls(ring)):
        w.panel(w.length / 2, 6.4, w.length, .1, "7f827b", .03)
        n = round(w.length / (1.1 if m.detail else 4))
        for k in range(1, n):
            w.panel(w.length * k / n, z, .16 if m.detail else .3, top - z, "888b84", .02)
    m.box(27, 57, top - .5, 13, 8, 1.2, glass("7d9ba6"), top=glass("7d9ba6"), bottom=False)
    for x, y, u, v, h in ((45, 60, 6, 4, 1.4), (53, 60, 5, 4, 1.4), (62, 53, 7, 5, 1.1), (44, 52, 4, 3, .9)):
        m.box(x, y, top - .5, u, v, h, metal("b4b8b6"), bottom=False)
        if m.detail:
            m.box(x, y, top - .5 + h, u * .6, v * .6, .15, STEEL, bottom=False)


def build(m):
    ground = PLACE["lot"]["ground"]
    m.cap([tuple(p) for p in ground], .05, pavers("cfc7ba"))
    front(m)
    rotunda(m)
    middle(m)
    extension(m)
