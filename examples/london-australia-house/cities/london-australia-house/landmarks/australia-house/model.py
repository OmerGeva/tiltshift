"""Australia House, 1913-18, on the eastern point of the Aldwych island.

+X is east and +Y is north. The Strand is on the south side, Aldwych on the
north and Melbourne Place on the west. The entrance faces east. The plan
follows a generalized Ordnance Survey outline. Every height is an estimate.
"""
from math import cos, hypot, pi, sin, tau

from art import ashlar, brass, edges, glass, metal, shingle, warm

# Ordnance Survey plan, with its small step beside the entrance squared off.
SW, SE, NE = (-19.91, -30.27), (33.97, -6.64), (34.93, 5.68)
NORTH = [NE, (31.21, 8.12), (10.53, 19.22), (2.86, 22.52), (-5.31, 25.58), (-18.81, 29.57)]
WEST = (-25.84, -15.72)

PLACE = dict(
    name="Australia House",
    at=[-0.11566883, 51.51287099],
    angle=0,
    group="attraction",
    view=[5, -3, 12, 18.0, 62, -62],
    detail=60,
    replace=[[SW, SE] + NORTH + [WEST]],
    lot=dict(ground=[[-20.6, -31.9], [35.2, -7.5], [36.3, 6.2], [31.9, 9.3], [11.1, 20.5],
                     [3.3, 23.8], [-4.9, 26.9], [-19.7, 31.2], [-27.2, -15.8]], surface="plaza"),
)

STONE = ashlar("ded9cc")
PALE = "e4dfd3"
PLAIN = "dcd6c8"
SHADE = "c3bcad"
JOINT = "aaa396"
BASE = "7c756e"
BRONZE = "4b3b34"
STATUE = metal("3a3733")
COPPER = "82b19f"
VERDE = "699888"
SLATE = shingle("938d82")
LEAD = "8e9291"
PLANT = "a7aaa8"
PANE = glass("36454f")
LAMP = warm("3a4650")
GOLD = brass("a98a45")
FLAG = "26396e"

TERRACE = 9.2       # top of the podium, under the columns
HEAD = 19.0         # underside of the entablature
CORNICE = 21.6
RIDGE = 28.4
RECESS = 1.5        # depth of the colonnades


def lit(*key):
    """A fixed, irregular choice of occupied rooms, the same at both levels."""
    n = 17
    for k in key:
        n = (n * 31 + k * 53 + 7) % 1009
    return n % 10 < 3


def split(path, cuts):
    """Points at the given distances along a line, plus its two ends."""
    out, at, cuts = [path[0]], 0, list(cuts)
    for a, b in zip(path, path[1:]):
        d = hypot(b[0] - a[0], b[1] - a[1])
        while cuts and cuts[0] < at + d:
            t = (cuts.pop(0) - at) / d
            out.append((a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])))
        at += d
    return out + [path[-1]]


def inset(ring, d, front=None, entry=None):
    """Move every edge inward. The entrance edge can take its own distance."""
    lines = []
    for i, (a, b) in enumerate(edges(ring)):
        n = hypot(b[0] - a[0], b[1] - a[1])
        u, v = (b[0] - a[0]) / n, (b[1] - a[1]) / n
        k = front if front is not None and i in entry else d
        lines.append((a[0] - v * k, a[1] + u * k, u, v))
    out = []
    for (x, y, u, v), (p, q, r, s) in zip(lines[-1:] + lines[:-1], lines):
        det = u * s - v * r
        t = ((p - x) * s - (q - y) * r) / det if abs(det) > 1e-4 else None
        out.append((p, q) if t is None else (x + u * t, y + v * t))
    return out


def clip(ring, p, n):
    """Keep the part of a convex ring on the side of `p` that `n` points to."""
    out = []
    for a, b in edges(ring):
        d, e = ((q[0] - p[0]) * n[0] + (q[1] - p[1]) * n[1] for q in (a, b))
        if d >= 0:
            out.append(a)
        if d * e < 0:
            t = d / (d - e)
            out.append((a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])))
    return out


STRAND_CUTS = [10.1 + 6.2 * i for i in range(8)]
ALDWYCH_CUTS = [4.6 + 6.15 * i for i in range(7)] + [50.3]
S = split([SW, SE], STRAND_CUTS)
N = split(NORTH, ALDWYCH_CUTS)
H = split([NORTH[-1], WEST], [5.72 * i for i in range(1, 8)])
W = split([WEST, SW], [5.24, 10.48])
# One ring, with a point at every bay. Zones are ranges of its edges.
RING = S + N + H[1:] + W[1:-1]
S0, E0 = 0, len(S) - 1
N0 = len(S)
H0 = N0 + len(N) - 1
OUTLINE = [SW, SE] + NORTH + [WEST]          # plain ring for the roof


def band(m, out, z, top, tint, within=1.6, front=None):
    """A moulding around the walls, open in the middle for the light wells."""
    a = inset(OUTLINE, -out)
    b = inset(OUTLINE, within, front, {1})
    m.sides(a, z, a, top, tint)
    for (p, q), (u, v) in zip(edges(a), edges(b)):
        m.quad((*p, top), (*q, top), (*v, top), (*u, top), tint)
        if m.detail:
            m.quad((*q, z), (*p, z), (*u, z), (*v, z), tint)


def disc(m, w, s, z, r, out, tint, n=10):
    c = w.pt(s, z, out)
    p = [w.pt(s + r * cos(tau * i / n), z + r * sin(tau * i / n), out) for i in range(n)]
    for a, b in edges(p):
        m.tri(c, a, b, tint)


def arch(m, w, s, width, key):
    """A two-storey podium arch: shopfront below, mezzanine fanlight above."""
    n = 8 if m.detail else 4
    z, h = .5, 7.0
    w.arch(s, z, width + .7, h + .35, SHADE, .05, n)
    w.arch(s, z, width, h, PANE, .09, n)
    spring = z + h - width / 2
    if lit(key, 1):
        w.panel(s, z + .5, width - .5, 2.9, LAMP, .12)
    if lit(key, 2):
        w.panel(s, spring + .2, width * .62, 1.0, LAMP, .12)
    w.panel(s, spring - .35, width, .5, BRONZE, .14)
    if m.detail:
        for k in (-.17, .17):
            w.panel(s + width * k, z, .1, h - .6, BRONZE, .15)
        w.box(s, 7.35, .75, .5, 1.05, PLAIN, .2)


def tall_window(m, w, s, out, key, width=2.9):
    """Three storeys of windows in one bronze frame."""
    w.panel(s, TERRACE + .15, width, HEAD - TERRACE - .75, BRONZE, out)
    for k in range(3):
        z, h = TERRACE + .5 + k * 3.2, 2.45
        on = lit(key, k, 5)
        if m.detail:
            w.panel(s, z, width - .4, h, LAMP if on else PANE, out + .05)
            for t in (-.17, .17):
                w.panel(s + width * t, z, .09, h, BRONZE, out + .08)
        elif on:
            w.panel(s, z, width - .4, h, LAMP, out + .05)
        else:
            w.panel(s, z, width - .4, h, PANE, out + .05)


def column(m, w, s, out=-.72, r=.56):
    x, y = w.xy(s, out)
    if m.detail:
        m.box(x, y, TERRACE, 1.3, 1.3, .3, PLAIN, w.angle, bottom=False)
        m.column(x, y, TERRACE + .3, r, HEAD - TERRACE - .85, PALE, 10, r * .86, cap=False)
        m.box(x, y, HEAD - .55, 1.3, 1.3, .55, PLAIN, w.angle, top=False)
    else:
        m.column(x, y, TERRACE, r, HEAD - TERRACE, PALE, 5, r * .9, cap=False)


def courses(m, w, gap):
    """Channelled masonry beside a podium opening."""
    if not m.detail:
        return
    for i in range(7):
        z = 1.55 + i * .92
        if z > 7.6:
            break
        side = (w.length - gap) / 2
        if z > 5.6:
            side += .55
        for s in (side / 2, w.length - side / 2):
            w.panel(s, z, side, .09, JOINT, .03)


def solid(m, i, j, inner):
    """Fill the recess with plain wall between two points on the ring."""
    n = len(RING)
    for k in range(i, j):
        a, b = RING[k % n], RING[(k + 1) % n]
        m.quad((*a, TERRACE), (*b, TERRACE), (*b, HEAD), (*a, HEAD), STONE)
    for k, flip in ((i, True), (j, False)):
        a, b = RING[k % n], inner[k % n]
        if flip:
            a, b = b, a
        m.quad((*a, TERRACE), (*b, TERRACE), (*b, HEAD), (*a, HEAD), PLAIN)


def wall(m, i):
    return m.wall(RING[i % len(RING)], RING[(i + 1) % len(RING)])


def body(m):
    inner = inset(RING, RECESS)
    m.prism(RING, 0, 1.15, BASE, cap=False)
    m.prism(RING, 1.15, TERRACE, STONE, PLAIN)
    m.sides(inner, TERRACE, inner, HEAD, PALE)
    band(m, .35, 8.25, 8.75, PLAIN, .1)
    # Entablature, main cornice and the blocking course behind it.
    band(m, .08, HEAD, 20.85, PALE)
    band(m, .95, 20.85, 21.25, PLAIN, 0)
    band(m, .7, 21.25, CORNICE, PLAIN, 1.6, 3.1)
    if m.detail:
        band(m, .45, 20.5, 20.85, SHADE, 0)
        band(m, .2, 19.75, 19.95, PLAIN, 0)

    # Strand: seven bays between a plain western wing and the entrance pier.
    solid(m, S0, S0 + 1, inner)
    solid(m, E0 - 1, E0, inner)
    for i in range(S0 + 1, E0 - 1):
        colonnade(m, i, i - S0, first=i == S0 + 1, last=i == E0 - 2)
    # Aldwych: six bays on the curve, then two rusticated ones.
    solid(m, N0, N0 + 1, inner)
    for i in range(N0 + 1, N0 + 7):
        colonnade(m, i, 20 + i - N0, first=i == N0 + 1, last=i == N0 + 6)
    solid(m, N0 + 7, len(RING), inner)
    plain_bay(m, S0, 40, 6.0)
    for i in range(N0 + 7, len(RING)):
        plain_bay(m, i, 41 + i - N0, 4.3 if i < H0 else 3.5)
    for i in (E0 - 1, N0):
        w = wall(m, i)
        w.panel(w.length / 2, 1.15, 1.35, 3.0, BRONZE, .06)
        courses(m, w, 1.7)


def colonnade(m, i, key, first, last):
    w = wall(m, i)
    mid = w.length / 2
    arch(m, w, mid, 4.0, key)
    courses(m, w, 4.7)
    tall_window(m, w, mid, -RECESS + .05, key)
    column(m, w, .8)
    column(m, w, w.length - .8)
    if m.detail:
        w.panel(mid, TERRACE - .42, 3.0, .32, JOINT, .04)


def plain_bay(m, i, key, width):
    w = wall(m, i)
    mid = w.length / 2
    arch(m, w, mid, width, key)
    courses(m, w, width + .7)
    if w.length > 7.5:
        for s in (mid - 2.2, mid + 2.2):
            tall_window(m, w, s, .05, key + int(s), 2.0)
    else:
        tall_window(m, w, mid, .05, key, 2.1)
    if m.detail:
        for k in range(10):
            z = TERRACE + .9 + k * .92
            for s in (.45, w.length - .45):
                w.panel(s, z, .9, .08, JOINT, .03)


def person(m, x, y, z, h, tint, reach):
    """A loose standing figure, only a silhouette. It faces east."""
    n = 6 if m.detail else 4
    m.column(x, y, z, .16 * h, .55 * h, tint, n, .11 * h, cap=False)
    m.ellipsoid(x, y, z + .65 * h, .11 * h, .15 * h, .18 * h, tint, n, 4)
    m.ellipsoid(x, y, z + .91 * h, .07 * h, .07 * h, .09 * h, tint, n, 4)
    for side in (-1, 1):
        m.beam((x, y + side * .1 * h, z + .76 * h), (x + .1 * h, y + side * reach * h, z + .88 * h),
               .04 * h, tint, 4)


def horse(m, x, y, z, side, tint):
    """A rearing horse as a few tapered masses."""
    n = 6 if m.detail else 4
    d = side * .35
    m.beam((x - .55, y, z), (x - .45, y, z + 1.1), .3, tint, n, .5)
    m.beam((x - .5, y, z + .8), (x + .3, y + d, z + 2.5), .56, tint, n, .44)
    m.beam((x + .2, y + d, z + 2.2), (x + .5, y + d * 1.7, z + 3.6), .38, tint, n, .2)
    m.beam((x + .4, y + d * 1.7, z + 3.55), (x + 1.05, y + d * 2.1, z + 3.15), .22, tint, n, .12)
    for k in (-.24, .24):
        m.beam((x + .25, y + d + k, z + 2.2), (x + 1.15, y + d + k, z + 2.3), .15, tint, 4, .1)
        if m.detail:
            m.beam((x + 1.15, y + d + k, z + 2.3), (x + 1.2, y + d + k, z + 1.6), .1, tint, 4, .08)


def entrance(m):
    """The narrow east front: tall doorway, paired columns and bronze group."""
    inner = inset(RING, RECESS)
    w = wall(m, E0)
    L = w.length
    mid = L / 2
    a, b = mid - 3.3, mid + 3.3
    for s, t in ((0, a), (b, L)):
        w.box((s + t) / 2, TERRACE, t - s, RECESS, HEAD - TERRACE, STONE, -RECESS / 2 - .001)
        w.box((s + t) / 2, HEAD - .7, t - s + .1, .3, .35, PLAIN, .05)
    tall_window(m, w, mid, -RECESS + .05, 90, 3.3)
    column(m, w, a + .75)
    column(m, w, b - .75)
    # Doorway, consoles and the blank pedestals beside it.
    w.box(mid, 0, 5.3, .5, 7.3, PLAIN, .25)
    w.panel(mid, .3, 3.1, 5.6, BRONZE, .54)
    w.panel(mid, .5, 2.7, 5.1, LAMP, .58)
    if m.detail:
        for s in (-.9, 0, .9):
            w.panel(mid + s, .4, .12, 5.4, GOLD if s else BRONZE, .62)
        w.panel(mid, 3.9, 2.8, .16, GOLD, .63)
        w.box(mid, 0, 4.0, 1.0, .16, SHADE, .95)
        for s in (-2.2, 2.2):
            w.box(mid + s, 5.7, .5, .45, 1.6, SHADE, .65)
    w.box(mid, 7.3, 6.6, 1.1, .55, PLAIN, .5)
    w.box(mid, 7.85, 5.2, .7, .6, PLAIN, .3)
    for s in (mid - 4.35, mid + 4.35):
        w.box(s, 0, 3.0, 1.0, 1.0, BASE, .5)
        w.box(s, 1.0, 2.7, .9, 2.4, PLAIN, .45)
        w.box(s, 3.4, 3.0, 1.0, .25, SHADE, .5)
        n, rows = (7, 4) if m.detail else (5, 3)
        x, y = w.xy(s, .45)
        m.ellipsoid(x, y, 4.2, .5, 1.25, .75, SHADE, n, rows, 0)
        m.ellipsoid(x, y, 5.3, .42, .75, .95, SHADE, n, rows, 0)
        m.ellipsoid(x, y, 6.55, .3, .36, .6, SHADE, n, rows, 0)
    # The sun god and his horses stand on the cornice, in front of the attic.
    x, y = w.xy(mid, -.8)
    m.box(x, y, CORNICE, 2.2, 8.8, .25, SHADE, w.angle - pi / 2, bottom=False)
    person(m, x, y, CORNICE + .4, 4.2, STATUE, .36)
    for s, side in ((-3.3, -1), (-1.75, -1), (1.75, 1), (3.3, 1)):
        p, q = w.xy(mid + s, -.9)
        horse(m, p, q, CORNICE + .2, side, STATUE)
    m.light(*w.xy(mid, 2), 4.5, 6, "ffc987")


def roof(m):
    front = {1}                              # the entrance edge of OUTLINE
    foot = inset(OUTLINE, 1.0, 3.0, front)
    kerb = inset(OUTLINE, 1.2, 3.0, front)
    top = inset(OUTLINE, 4.0, 3.0, front)
    m.sides(foot, CORNICE, foot, 22.5, PLAIN)
    for (a, b), (p, q) in zip(edges(foot), edges(kerb)):
        m.quad((*a, 22.5), (*b, 22.5), (*q, 22.5), (*p, 22.5), PLAIN)
    for i, ((a, b), (c, d)) in enumerate(zip(edges(kerb), edges(top))):
        tint = STONE if i in front else SLATE
        m.quad((*a, 22.5), (*b, 22.5), (*d, 27.6), (*c, 27.6), tint)
    # Copper ridge, returning along the front.
    crest = inset(OUTLINE, 3.75, 2.8, front)
    back = inset(OUTLINE, 5.0, 4.2, front)
    m.sides(crest, 27.6, inset(OUTLINE, 4.0, 3.05, front), RIDGE, COPPER)
    m.sides(back[::-1], 27.6, back[::-1], RIDGE, VERDE)
    m.cap(inset(OUTLINE, 4.0, 3.05, front), RIDGE, COPPER, [back])
    deck = 27.6

    # Three light wells. Their number is documented, their shape is not.
    a = .16
    c, s = cos(a), sin(a)

    def turned(x, y, w, d):
        return [(x + u * c - v * s, y + u * s + v * c)
                for u, v in ((-w/2, -d/2), (w/2, -d/2), (w/2, d/2), (-w/2, d/2))]
    wells = [turned(-13, 0, 7, 16), turned(-1, .5, 7, 13), turned(10.5, 1.6, 6.5, 8)]
    cuts = [None, (-7.0, .25), (4.75, 1.05), None]
    for j, ring in enumerate(wells):
        part = back
        for cut, side in ((cuts[j], 1), (cuts[j + 1], -1)):
            if cut:
                part = clip(part, cut, (side * c, side * s))
        # Four convex pieces of deck around the opening.
        sw, se, ne, nw = ring
        middle = clip(clip(part, sw, (c, s)), se, (-c, -s))
        for piece in (clip(part, sw, (-c, -s)), clip(part, se, (c, s)),
                      clip(middle, sw, (s, -c)), clip(middle, nw, (-s, c))):
            m.cap(piece, deck, LEAD)
    for j, ring in enumerate(wells):
        hole = ring[::-1]
        m.sides(hole, 12, hole, deck, "c9c6bd")
        m.cap(ring, 12, "5d666b")
        for k, w in enumerate(m.walls(hole)):
            for f in range(3):
                z = 14.6 + f * 4.2
                if m.detail:
                    n = 3 if w.length > 9 else 2
                    for b in range(n):
                        w.panel(w.length * (b + .5) / n, z, 1.6, 2.1,
                                LAMP if lit(j, k, f, b) else PANE, .05)
        if m.detail:
            m.edge(ring, deck + .3, .13, "d1d0ca", 4)
    # Rooftop equipment stays below the ridge line from the street.
    m.box(18.7, 1.6, deck, 4.6, 5.2, 1.5, PLANT, .16, bottom=False)
    m.box(4.8, 1.0, deck, 2.3, 6.4, 1.2, PLANT, .16, bottom=False)
    m.box(-7.0, .4, deck, 2.4, 7.0, 1.6, "b9b6ad", .16, bottom=False)
    if m.detail:
        for x, y in ((17.6, 1.4), (19.8, 1.8)):
            m.column(x, y, deck + 1.5, .7, .2, "5f6666", 10)
        for x, y in ((-12, -13), (-9, 11.5), (4, 11)):
            m.box(x, y, deck, 1.8, 1.4, .9, PLANT, .16, bottom=False)

    # Stone attic behind the statues, with lower shoulders on both sides.
    w = m.wall(foot[1], foot[2])
    w.box(w.length / 2, 26.55, w.length - 2.2, .5, .4, PLAIN, .1)
    for t in (.55, w.length - .55):
        w.box(t, CORNICE, 1.9, 2.0, 3.0, STONE, .1)
        w.box(t, CORNICE + 3.0, 2.2, 2.3, .3, PLAIN, .1)

    # Dormers: a dark window in each bay, a stone block and round light between.
    for i in list(range(S0 + 1, E0 - 1)) + list(range(N0 + 1, len(RING))):
        w = wall(m, i)
        mid = w.length / 2
        w.box(mid, 22.4, 2.1, 1.9, 2.0, VERDE, -2.0, COPPER)
        w.panel(mid, 22.7, 1.6, 1.4, LAMP if lit(i, 8) else PANE, -1.0)
        edge = i in (N0 + 7, H0, H0 + 8)
        if i != H0:
            pier(m, w, 0 if not edge else .3)
    for i in (E0 - 1,):
        pier(m, wall(m, i), 0)

    # The older western wing carries a taller stone attic on the Strand corner.
    p = inset(OUTLINE, .75)
    q = inset(OUTLINE, 4.6)
    u, v = m.wall(OUTLINE[0], OUTLINE[1]), m.wall(OUTLINE[-1], OUTLINE[0])
    attic = [p[0], u.xy(9.6, -.75), u.xy(9.6, -4.6), q[0], v.xy(v.length - 10, -4.6), v.xy(v.length - 10, -.75)]
    m.prism(attic, CORNICE, 25.7, STONE, PLAIN)
    for t in (2.6, 5.0, 7.4):
        u.panel(t, 22.9, 1.2, 1.7, LAMP if t == 5.0 else PANE, -.7)
        v.panel(v.length - t - .2, 22.9, 1.2, 1.7, PANE, -.7)
    lip = inset(OUTLINE, .45)
    attic = [lip[0], u.xy(9.9, -.45), u.xy(9.9, -4.7), q[0], v.xy(v.length - 10.3, -4.7), v.xy(v.length - 10.3, -.45)]
    m.prism(attic, 25.3, 25.8, PLAIN, bottom=True)


def pier(m, w, s):
    """Stone dormer block with a copper hood and a round window above."""
    w.box(s, CORNICE, 1.9, 1.9, 2.3, STONE, -1.35)
    w.box(s, CORNICE + 2.3, 2.3, 2.3, .3, VERDE, -1.35, COPPER)
    n = 10 if m.detail else 6
    disc(m, w, s, 25.25, .98, -1.55, COPPER, n)
    disc(m, w, s, 25.25, .6, -1.49, PANE, n)
    w.box(s, 24.4, 1.4, 1.7, 1.55, VERDE, -2.45, COPPER)
    if m.detail:
        w.box(s, 27.3, .9, .5, 1.35, COPPER, -3.8)


def flags(m):
    """Plain flags, with no emblem, on the ridge and along the Strand."""
    w = m.wall(OUTLINE[1], OUTLINE[2])
    x, y = w.xy(w.length / 2, -3.6)
    m.column(x, y, RIDGE - .1, .8, .7, COPPER, 8, .3)
    m.column(x, y, RIDGE + .5, .11, 9.3, "e9e8e2", 5, .07)
    m.ellipsoid(x, y, RIDGE + 9.85, .14, .14, .14, GOLD, 5, 4)
    path = [(0, 0), (1.1, .22), (2.2, -.1), (3.3, .15)]
    for (a, p), (b, q) in zip(path, path[1:]):
        f = [(x + .1 + a, y + p, RIDGE + 7.75 - a * .1), (x + .1 + b, y + q, RIDGE + 7.75 - b * .1),
             (x + .1 + b, y + q, RIDGE + 9.5 - b * .1), (x + .1 + a, y + p, RIDGE + 9.5 - a * .1)]
        m.quad(*f, FLAG)
        m.quad(*f[::-1], FLAG)
    for i in range(S0 + 2, E0 - 1):
        w = wall(m, i)
        m.beam(w.pt(0, 8.4, .2), w.pt(0, 9.8, 2.3), .05, "d8d5cc", 4)
        f = [w.pt(0, 6.9, 1.0), w.pt(0, 7.7, 2.2), w.pt(0, 9.7, 2.2), w.pt(0, 8.9, 1.0)]
        m.quad(*f, FLAG)
        m.quad(*f[::-1], FLAG)


def build(m):
    body(m)
    entrance(m)
    roof(m)
    flags(m)
