"""New Custom House, Ballard Estate, Mumbai. George Wittet, 1910s.

A U-shaped office block. The entrance pavilion is on the negative Y side.
Plan extents are regularized from one machine-inferred footprint. Heights,
storey levels and every opening are estimates.
"""
from math import cos, pi, sin, tau

from art import ashlar, clay, glass, metal, warm

W, E, S, N = -41.8, 41.8, -21.0, 28.1      # outer walls, 1 m inside the eaves
CW, CE, CS = -25.5, 24.7, -4.5             # court faces of the three ranges
PX, PH, PS = -.5, 9.7, -28.1               # pavilion centre, half width, front

PLACE = dict(
    name="New Custom House",
    at=[72.83959844, 18.93440025],
    angle=-11.86,
    group="attraction",
    view=[0, -6, 10, 18.8, 60, 40],
    detail=60,
    replace=[[[-42.8, -22], [-11.2, -22], [-11.2, -29.1], [10.2, -29.1], [10.2, -22],
              [42.8, -22], [42.8, 29.1], [19.2, 29.1], [19.2, 23.1], [23.7, 23.1],
              [23.7, 6.3], [-24.5, 6.3], [-24.5, 29.1], [-42.8, 29.1]]],
    lot=dict(ground=[-44, -30.3, 44, 30.3], surface="plaza"),
)

STONE = ashlar("c8ad80")
RECESS = "b0946c"
DRESS = "d3bd98"
SHADE = "a58c6b"
BASE = ashlar("b39c7c")
JOINT = "85715a"
ROOF = clay("8a5c48")
RIDGE = "80503f"
WOOD = "9a5a30"
VOID = "3c3630"
PANE = glass("43525a")
LAMP = warm("43525a")
IRON = metal("5b6467")

GROUND, SILL = 6.3, 6.8        # rusticated storey, belt course
SPRING, CROWN = 15.6, 17.4     # giant arches
STRING, EAVE = 18.0, 22.5
PEAK = 27.4
TOP = 23.4                     # pavilion eave

U = [(W, S), (E, S), (E, N), (CE, N), (CE, CS), (CW, CS), (CW, N), (W, N)]
PAV = [(PX - PH, PS), (PX + PH, PS), (PX + PH, -15), (PX - PH, -15)]


def grow(ring, d):
    """Offset a counterclockwise right-angled ring outward."""
    out = []
    for i, (x, y) in enumerate(ring):
        (a, b), (c, e) = ring[i - 1], ring[(i + 1) % len(ring)]
        dx = dy = 0
        for u, v in ((x - a, y - b), (c - x, e - y)):
            dx += (v > 0) - (v < 0)
            dy -= (u > 0) - (u < 0)
        out.append((x + d * dx, y + d * dy))
    return out


def band(m, ring, z, top, d, tint, under=True):
    outer = grow(ring, d)
    m.sides(outer, z, outer, top, tint)
    k = len(ring)
    for i in range(k):
        j = (i + 1) % k
        m.quad((*ring[i], top), (*outer[i], top), (*outer[j], top), (*ring[j], top), tint)
        if under:
            m.quad((*ring[j], z), (*outer[j], z), (*outer[i], z), (*ring[i], z), tint)


def occupied(seed):
    """The same rooms are lit at both levels of detail."""
    return (seed * 37 + seed * seed * 11) % 17 < 4


def pane(seed):
    return LAMP if occupied(seed) else PANE


def ring_band(m, w, s, z, r0, r1, out, tint, n, a0=0., a1=pi, back=0.):
    def at(r, i, o=out):
        a = a0 + (a1 - a0) * i / n
        return w.pt(s + r * cos(a), z + r * sin(a), o)
    for i in range(n):
        m.quad(at(r0, i), at(r1, i), at(r1, i + 1), at(r0, i + 1), tint)
        if m.detail and out > back:
            m.quad(at(r1, i, back), at(r1, i + 1, back), at(r1, i + 1), at(r1, i), tint)


def disc(m, w, s, z, r, out, tint, n):
    for i in range(n):
        m.tri(w.pt(s, z, out), w.pt(s + r * cos(tau * i / n), z + r * sin(tau * i / n), out),
              w.pt(s + r * cos(tau * (i + 1) / n), z + r * sin(tau * (i + 1) / n), out), tint)


def oculus(m, w, s, z, r=.55):
    n = 12 if m.detail else 6
    disc(m, w, s, z, r + .22, .08, DRESS, n)
    disc(m, w, s, z, r, .12, PANE, n)


def sash(m, w, s, z, width, h, seed, out=.1, trim=.16, bars=3):
    w.panel(s, z - trim, width + 2 * trim, h + 2 * trim, DRESS, out - .04)
    w.panel(s, z, width, h, pane(seed), out)
    if m.detail:
        w.panel(s, z, .1, h, WOOD, out + .03)
        for i in range(1, bars):
            w.panel(s, z + h * i / bars, width, .06, WOOD, out + .025)


def arcade(m, w, s, wide=2.7, h=5.0, tint=VOID):
    """A deep round arch in the rusticated ground floor."""
    n = 10 if m.detail else 5
    r = wide / 2
    w.arch(s, .05, wide, h, tint, .3, n)
    if m.detail:
        z = .05 + h - r
        for i in range(9):          # separate wedge stones
            a = pi * i / 9
            ring_band(m, w, s, z, r, r + .75, .36, DRESS if i == 4 else BASE, 1,
                      a + .025, a + pi / 9 - .025, .25)
        w.panel(s, .05, wide, .8, SHADE, .34)


def courses(m, w, gaps):
    """Sunk joints of the ground floor, cut around the openings."""
    if not m.detail:
        return
    for i in range(1, 10):
        z = .62 * i
        at = .0
        for s, half, top, arched in sorted(gaps):
            if z > top:
                continue
            reach = half
            if arched and z > top - half:
                reach = max(0, half ** 2 - (z - top + half) ** 2) ** .5
            if s - reach > at:
                w.panel((at + s - reach) / 2, z, s - reach - at, .07, JOINT, .29)
            at = s + reach
        if w.length > at:
            w.panel((at + w.length) / 2, z, w.length - at, .07, JOINT, .29)


def giant_bay(m, w, s, p, seed):
    """Two tall storeys gathered under one round arch, with an attic above."""
    d = m.detail
    r = CROWN - SPRING
    w.arch(s, SILL, 2 * r, CROWN - SILL, RECESS, .05, 12 if d else 6)
    ring_band(m, w, s, SPRING, r, r + .36, .3 if d else .1, DRESS, 12 if d else 6)
    for k, side in enumerate((-1, 1)):
        x = s + side * .86
        sash(m, w, x, 7.7, 1.36, 2.7, seed + k, .13, .12, 4)
        n = 8 if d else 4
        if d:
            w.arch(x, 12.8, 1.62, 3.42, DRESS, .10, n)
        w.arch(x, 12.85, 1.36, 3.24, pane(seed + 40 + k), .15, n)
        if d:
            w.panel(x, 12.85, 1.36, .75, WOOD, .17)
            w.panel(x, 13.6, .09, 1.85, WOOD, .18)
            w.panel(x, 15.36, 1.36, .1, WOOD, .18)
            w.panel(x, 14.45, 1.36, .05, WOOD, .175)
            w.panel(x, 11.02, 1.5, 1.12, DRESS, .11)
            w.panel(x, 11.3, .92, .54, PANE, .15)
            w.panel(x, 13.62, 1.36, .06, IRON, .30)
    if d:
        w.box(s, 12.45, 2 * r, .34, .28, DRESS, .14)
        w.box(s, 10.62, 2 * r, .26, .2, DRESS, .11)
        w.box(s, SILL + .5, 2 * r, .24, .2, DRESS, .1)
        for x in (s - 1.68, s, s + 1.68):
            m.column(*w.xy(x, .2), 12.73, .12, 2.55, DRESS, 6, cap=False)
            w.box(x, 15.25, .34, .34, .2, DRESS, .18)
        w.panel(s, 7.5, .24, 3.1, DRESS, .16)
        disc(m, w, s, 16.62, .5, .1, DRESS, 10)
        disc(m, w, s, 16.62, .32, .14, PANE, 10)
    for k, side in enumerate((-1, 1)):
        sash(m, w, s + side * p / 4, 19.0, 1.15, 2.05, seed + 80 + k, .1, .12)
        if d:
            w.panel(s + side * p / 4 + .98, 19.0, .55, 2.05, SHADE, .06)


def pier(m, w, s, width):
    """The flat strip between two giant arches."""
    w.box(s, SILL, width, .3, SPRING - SILL - .3, STONE, .1)
    w.box(s, SPRING - .3, width + .3, .5, .36, DRESS, .15)


def corner(m, w, s, seed):
    """The solid bay at each end of a facade."""
    sash(m, w, s, 8.0, 1.2, 2.5, seed, .1, .2)
    n = 8 if m.detail else 4
    w.arch(s, 12.9, 1.4, 2.75, DRESS, .08, n)
    w.arch(s, 13.1, .85, 2.25, PANE, .13, n)
    if m.detail:
        w.box(s, 12.68, 1.8, .4, .24, DRESS, .15)
        w.box(s, 15.62, 1.6, .34, .16, DRESS, .12)
        w.box(s, 12.3, .8, .26, .38, DRESS, .1)
        w.box(s, 1.45, 2.0, .3, .2, DRESS, .35)
    oculus(m, w, s, 20.05)
    sash(m, w, s, 1.7, 1.2, 2.6, seed + 5, .34, .18)


def facade(m, a, b, bays, first, last, seed):
    """`first` and `last` are the widths of the plain ends."""
    w = m.wall(a, b)
    p = (w.length - first - last) / bays
    gaps = []
    for i in range(bays):
        s = first + p * (i + .5)
        giant_bay(m, w, s, p, seed + i * 5)
        arcade(m, w, s)
        gaps.append((s, 1.4, 5.05, True))
    for i in range(bays + 1):
        pier(m, w, first + p * i, p - 4.45)
    for s, width in ((first / 2, first), (w.length - last / 2, last)):
        if width > 3:
            corner(m, w, s, seed + int(s))
            gaps.append((s, .85, 4.5, False))
    courses(m, w, gaps)


def plain(m, a, b, n, seed, floors=(1.7, 7.9, 13.1, 19.0), wide=1.5):
    """Court and rear walls. No photograph was found, so they stay simple."""
    w = m.wall(a, b)
    for f, z in enumerate(floors):
        h = 2.0 if z > 18 else 2.8
        for i in range(n):
            s = w.length * (i + .5) / n
            sash(m, w, s, z, wide, h, seed + f * 13 + i * 3, .34 if z < 6 else .1, .15)


def brackets(m, w, z, h, out, a=.6, gap=1.5):
    if not m.detail:
        return
    n = max(2, round((w.length - 2 * a) / gap))
    for i in range(n + 1):
        s = a + (w.length - 2 * a) * i / n
        w.box(s, z, .3, out, h, DRESS, out / 2, top=False)


def main_block(m):
    m.prism(grow(U, .25), 0, GROUND, BASE, cap=False)
    m.prism(U, GROUND, EAVE, STONE, cap=False)
    band(m, U, GROUND, SILL, .45, DRESS)
    band(m, U, STRING, STRING + .35, .3, DRESS)
    band(m, U, 21.55, 21.85, .3, DRESS)
    band(m, U, 22.2, EAVE + .06, 1.0, DRESS)
    if m.detail:
        band(m, U, 0, .55, .42, SHADE, False)
        band(m, U, 18.62, 18.8, .16, DRESS)
    left, right = PX - PH, PX + PH
    facade(m, (W, S), (left, S), 5, 5.6, .5, 3)
    facade(m, (right, S), (E, S), 5, .5, 5.6, 11)
    facade(m, (E, S), (E, N), 7, 5.6, 5.6, 19)
    facade(m, (W, N), (W, S), 7, 5.6, 5.6, 29)
    plain(m, (E, N), (CE, N), 4, 7)
    plain(m, (CW, N), (W, N), 4, 15)
    plain(m, (CE, 22), (CE, 5.6), 5, 21)
    plain(m, (CW, 5.6), (CW, N), 6, 35)
    for i, w in enumerate(m.walls(U)):
        if i == 0:
            brackets(m, m.wall((W, S), (left, S)), 21.85, .35, .85)
            brackets(m, m.wall((right, S), (E, S)), 21.85, .35, .85)
        else:
            brackets(m, w, 21.85, .35, .85)
    # one continuous hipped roof, 18 m deep on the front range
    e = grow(U, 1.05)
    z = EAVE + .06
    ry, wx, ex = (S + CS) / 2, (W + CW) / 2, (E + CE) / 2
    r1, r2 = (wx, ry, PEAK), (ex, ry, PEAK)
    r3, r4 = (ex, N - 8.3, PEAK), (wx, N - 8.3, PEAK)
    c = [(*p, z) for p in e]
    m.quad(c[0], c[1], r2, r1, ROOF)
    m.quad(c[1], c[2], r3, r2, ROOF)
    m.tri(c[2], c[3], r3, ROOF)
    m.quad(c[3], c[4], r2, r3, ROOF)
    m.quad(c[4], c[5], r1, r2, ROOF)
    m.quad(c[5], c[6], r4, r1, ROOF)
    m.tri(c[6], c[7], r4, ROOF)
    m.quad(c[7], c[0], r1, r4, ROOF)
    if m.detail:
        for a, b in ((r1, r2), (r2, r3), (r1, r4), (c[0], r1), (c[1], r2), (c[2], r3),
                     (c[3], r3), (c[6], r4), (c[7], r4)):
            m.beam(a, b, .17, RIDGE, 5)


def rear(m):
    """The deeper middle of the footprint, as a lower flat-roofed range."""
    top = 18.6
    back = 5.3
    m.box((CW + CE) / 2, (CS + back) / 2 - .05, 0, CE - CW - .02, back - CS + .1, top, STONE,
          top="a49a89", bottom=False)
    w = m.wall((CE, back), (CW, back))
    w.box(w.length / 2, top, w.length, .4, .9, DRESS, -.2)
    plain(m, (CE, back), (CW, back), 11, 43, (1.7, 7.9, 13.1), 1.9)
    m.box(22.45, 25.1, 0, 4.5, 6, top, STONE, top="a49a89", bottom=False)
    w = m.wall((24.7, 28.1), (20.2, 28.1))
    for z in (3.5, 8.5, 13.5):
        w.panel(2.25, z, 1.1, 1.9, PANE, .05)


def pavilion(m):
    x, half, rec = PX, PH, 4.1
    y0, back, deep = PS, -15, PS + 2.2
    mid, depth = (y0 + back) / 2, back - y0
    d = m.detail
    m.box(x, mid, 0, 2 * half + .5, depth + .5, GROUND, BASE, top=False, bottom=False)
    band(m, PAV, GROUND, SILL, .5, DRESS)
    m.box(x, mid, SILL - .1, 2 * half - .02, depth - .02, .1, SHADE, bottom=False)
    for side in (-1, 1):
        m.box(x + side * (half + rec) / 2, mid, SILL, half - rec, depth, 18.1 - SILL, STONE,
              top=False, bottom=False)
    m.box(x, (deep + back) / 2, SILL, 2 * rec, back - deep, 18.1 - SILL, RECESS, top=False, bottom=False)
    m.box(x, mid, 18.1, 2 * half, depth, TOP - 18.1, STONE, top=False)
    band(m, PAV, 18.1, 18.6, .35, DRESS)
    band(m, PAV, 22.35, 22.65, .3, DRESS)
    band(m, PAV, TOP - .3, TOP + .06, 1.0, DRESS)
    walls = m.walls(PAV)
    for w in (walls[0], walls[1], walls[3]):
        brackets(m, w, 22.65, .45, .85)
    front = walls[0]
    c = half
    # recessed giant order with two columns
    for side in (-1, 1):
        cx, cy = x + side * 2.95, y0 + .75
        m.box(cx, cy, SILL, 1.5, 1.3, 1.15, DRESS, bottom=False)
        m.column(cx, cy, SILL + 1.15, .56, 9.35, DRESS, 14 if d else 7, upper=.48, cap=False)
        m.box(cx, cy, 17.3, 1.3, 1.25, .8, DRESS, top=False)
        if d:
            m.column(cx, cy, SILL + 1.15, .7, .25, DRESS, 14)
    m.box(x, y0 + .3, SILL + 1.0, 4.4, .3, .18, DRESS)
    if d:
        for i in range(10):
            m.box(x - 1.98 + i * .44, y0 + .3, SILL, .17, .17, 1.0, DRESS, top=False, bottom=False)
    inner = m.wall((x - rec, deep), (x + rec, deep))
    inner.arch(rec, 11.9, 3.5, 5.6, DRESS, .05, 12 if d else 6)
    inner.arch(rec, 12.1, 3.0, 5.15, LAMP, .1, 12 if d else 6)
    sash(m, inner, rec, SILL + .3, 2.6, 3.5, 2, .1, .2)
    if d:
        for dx in (-.75, 0, .75):
            inner.panel(rec + dx, 12.1, .09, 3.65, WOOD, .14)
        for z in (13.3, 14.5, 15.7):
            inner.panel(rec, z, 3.0, .08, WOOD, .145)
    # flanks of the order
    for side in (-1, 1):
        s = c + side * 6.9
        sash(m, front, s, 8.1, 1.0, 1.7, 61 + side, .1, .18)
        n = 8 if d else 4
        front.arch(s, 12.4, 1.4, 2.9, DRESS, .08, n)
        front.arch(s, 12.6, .85, 2.35, PANE, .13, n)
        if d:
            front.box(s, 12.18, 1.8, .4, .24, DRESS, .15)
            front.box(s, 15.3, 1.6, .34, .16, DRESS, .12)
        oculus(m, front, s, 20.5)
        sash(m, front, s, 2.0, 1.1, 2.4, 70 + side, .34, .18)
    front.panel(c, 19.35, 7.6, 2.3, DRESS, .06)
    front.panel(c, 19.6, 7.1, 1.8, STONE, .1)            # blank tablet
    # entrance, its sign panels left blank
    arcade(m, front, c, 3.3, 5.2, WOOD)
    if d:
        front.panel(c, 3.45, 3.3, .16, SHADE, .37)
        front.panel(c, .05, .08, 3.4, SHADE, .365)
        for i in range(4):
            for j in range(4):
                front.panel(c - 1.2 + i * .8, .45 + j * .75, .42, .42, "7f4724", .37)
    for side in (-1, 1):
        s = c + side * 3.15
        front.box(s, 0, 1.75, .75, .7, SHADE, .5)
        front.box(s, .7, 1.45, .55, 4.7, DRESS, .45)
        front.box(s, 5.4, 1.8, .8, .3, DRESS, .5)
        front.panel(s, 1.5, .75, 3.1, "ad8f55", .75)
        m.light(*front.xy(s, 1.2), 4.9, 3.2, "ffca88")
    front.box(c, 5.75, 8.2, .95, .55, DRESS, .5)
    courses(m, front, [(c, 4.1, 6, False), (c - 6.9, .85, 4.7, False), (c + 6.9, .85, 4.7, False)])
    for a, b in (((x + half, y0), (x + half, S)), ((x - half, S), (x - half, y0))):
        w = m.wall(a, b)
        mids = w.length / 2
        for z, h in ((2.0, 1.8), (8.1, 1.4), (13.2, 1.5)):
            sash(m, w, mids, z, 1.1, h, int(z * 3), .34 if z < 6 else .1, .16)
        oculus(m, w, mids, 20.5)
        courses(m, w, [(mids, .8, 4.0, False)])
    # hipped cap, ridge parallel to the front
    e = grow([(x - half, y0), (x + half, y0), (x + half, -7), (x - half, -7)], 1.05)
    z, peak, ry = TOP + .06, 29.2, -17.5
    a, b = (x - 4.4, ry, peak), (x + 4.4, ry, peak)
    q = [(*p, z) for p in e]
    m.quad(q[0], q[1], b, a, ROOF)
    m.tri(q[1], q[2], b, ROOF)
    m.quad(q[2], q[3], a, b, ROOF)
    m.tri(q[3], q[0], a, ROOF)
    if d:
        for u, v in ((a, b), (q[0], a), (q[1], b)):
            m.beam(u, v, .17, RIDGE, 5)


def grounds(m):
    m.box(0, 0, .01, 88, 60.6, .05, "b3aa9b", bottom=False)
    m.box(-2.6, 17, .06, 44, 22, .04, "a69c8c", bottom=False)
    # two round stone gate piers with ring motifs survive at the west corner
    for x in (-39.5, -34.6):
        m.column(x, -27.2, .06, 1.12, 1.35, DRESS, 14 if m.detail else 8)
        m.column(x, -27.2, 1.41, 1.25, .5, DRESS, 14 if m.detail else 8)
        m.column(x, -27.2, 1.91, 1.1, .4, DRESS, 14 if m.detail else 8, upper=.2)
        if m.detail:
            m.rail([(x + .3 * cos(tau * i / 8), -28.38, .95 + .3 * sin(tau * i / 8)) for i in range(8)],
                   .07, SHADE, 4, True)
    for a, b in ((-32.8, -12.5), (11.5, 41.5)):
        m.box((a + b) / 2, -28.6, .06, b - a, .4, .7, DRESS, bottom=False)
        if m.detail:
            n = round((b - a) / .55)
            for i in range(n + 1):
                m.box(a + (b - a) * i / n, -28.6, .76, .05, .05, .95, "33487f", bottom=False)
            m.box((a + b) / 2, -28.6, 1.5, b - a, .06, .06, "33487f")
    for x, h in ((-25, 7.5), (-16.5, 6.5), (18, 7), (30, 8)):
        m.tree(x, -25.6, .06, h, "oak")
    m.column(24, -26.6, .06, .09, 15, metal("d8d8d2"), 6)


def build(m):
    main_block(m)
    rear(m)
    pavilion(m)
    grounds(m)
