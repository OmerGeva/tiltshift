"""St Lawrence Market South, Toronto: the 1845 City Hall front inside the 1904 market.

The origin is the middle of the surveyed wall outline. Front Street is on the
negative Y side, Lower Jarvis Street on negative X, Market Street on positive X
and The Esplanade on positive Y. Zero is the surveyed base at the low south end.
"""
from math import cos, pi, sin, sqrt

from art import ashlar, brick, glass, lit, metal, standing_seam, warm, washed

HX, HY = 21.16, 52.45             # surveyed half width and half length

PLACE = dict(
    name="St Lawrence Market South",
    at=[-79.3715476, 43.6486803],
    angle=197.96,
    group="attraction",
    view=[0, -30, 8, 18.7, 60, 132],
    detail=70,
    replace=[[[-HX, -HY], [HX, -HY], [HX, HY], [-HX, HY]]],
    lot=dict(ground=[-25.6, -53.7, 25.6, 57], surface="plaza"),
)

BRICK = brick("985d4b")
PIER = brick("8a5142")
DARK = brick("6b3a2f")
OLD = brick("c39a72")             # the paler 1845 centre block
STONE = ashlar("d9ceb6")
ROOF = standing_seam("6f5d58")
CLAD = standing_seam("67534a")
TRIM = metal("54443f")
GREEN = "2c5a48"
COPPER = metal("4f8069")
CONCRETE = "bcb3a2"
DECK = "a39a8b"
PANE = glass("33444c")
ROOM = warm("4c4a40")
VENT = "9c5540"

EAVE, CROWN = 10.5, 20.0
SPAN = 21.65                      # roof edge, just past the walls
RADIUS = (SPAN**2 + (CROWN - EAVE)**2) / (2 * (CROWN - EAVE))
MON, MON0, MON1 = 7.65, 21.25, 22.25   # raised glazed strip: half width, eave, ridge
MON_END = 44.4
FLOOR = 3.9                       # terrace and main floor
PAV = -43.4                       # south side of the corner entrances
BAYS = 15
STEP = (HY - PAV) / BAYS


def arch(x):
    return CROWN - RADIUS + sqrt(RADIUS**2 - x * x)


def deck(y):
    """The street falls beside a level terrace. On flat ground the terrace rises."""
    return .12 + (FLOOR - .12) * min(1, max(0, (y + HY) / 40))


def opening(m, w, s, z, width, h, rise, tint, out, n):
    """A flat panel with a segmental or round head."""
    w.panel(s, z, width, h - rise, tint, out)
    r = (width**2 / 4 + rise**2) / (2 * rise)
    def at(i):
        u = -width / 2 + width * i / n
        return w.pt(s + u, z + h - r + sqrt(max(0, r * r - u * u)), out)
    base = w.pt(s, z + h - rise, out)
    for i in range(n):
        m.tri(base, at(i + 1), at(i), tint)


def market_window(m, w, s, z, width, h, room=False, across=5, up=3):
    """Green-framed arched sash with a small-pane grid and a stone sill."""
    n = 6 if m.detail else 4
    rise = width * .16
    if m.detail:
        opening(m, w, s, z - .12, width + .5, h + .45, rise, DARK, .03, n)
    opening(m, w, s, z, width, h, rise, GREEN, .06, n)
    opening(m, w, s, z + .12, width - .26, h - .26, rise, ROOM if room else PANE, .09, n)
    if m.detail:
        for i in range(1, across):
            u = -width / 2 + width * i / across
            w.panel(s + u, z + .1, .08, h - .32 - rise * (2 * u / width)**2, GREEN, .12)
        for i in range(1, up + 1):
            w.panel(s, z + (h - rise) * i / up - .04, width - .2, .08, GREEN, .125)
        w.box(s, z - .3, width + .5, .4, .2, STONE)


def awning(m, w, s, z, width):
    a, b = w.pt(s - width / 2, z, .08), w.pt(s + width / 2, z, .08)
    c, d = w.pt(s + width / 2, z - .75, 1.35), w.pt(s - width / 2, z - .75, 1.35)
    m.quad(d, c, b, a, GREEN)
    m.quad(a, b, c, d, GREEN)


def roof(m):
    n = 7
    xs = [MON + (SPAN - MON) * i / n for i in range(n + 1)]
    north = -HY + .3
    for side in (-1, 1):
        for a, b in zip(xs, xs[1:]):
            p = [(side * a, north, arch(a)), (side * b, north, arch(b)),
                 (side * b, HY + .6, arch(b)), (side * a, HY + .6, arch(a))]
            m.quad(*(p if side > 0 else p[::-1]), ROOF)
        # the eave edge and its soffit
        x = side * SPAN
        p = [(x, north, EAVE - .4), (x, HY + .6, EAVE - .4), (x, HY + .6, EAVE), (x, north, EAVE)]
        m.quad(*(p if side > 0 else p[::-1]), COPPER)
        q = side * HX
        p = [(q, north, EAVE - .4), (q, HY + .6, EAVE - .4), (x, HY + .6, EAVE - .4), (x, north, EAVE - .4)]
        m.quad(*(p if side > 0 else p[::-1]), TRIM)
    # the arch closes over the last bays, south of the raised strip
    mid = [-MON, -3.9, 0, 3.9, MON]
    for a, b in zip(mid, mid[1:]):
        m.quad((a, MON_END, arch(a)), (b, MON_END, arch(b)),
               (b, HY + .6, arch(b)), (a, HY + .6, arch(a)), ROOF)
    whole = [-x for x in xs[::-1]] + mid[1:-1] + xs
    y = HY + .6
    for a, b in zip(whole, whole[1:]):
        m.quad((b, y, arch(b) - .4), (a, y, arch(a) - .4), (a, y, arch(a)), (b, y, arch(b)), TRIM)
        m.quad((a, HY, arch(a) - .4), (a, y, arch(a) - .4), (b, y, arch(b) - .4), (b, HY, arch(b) - .4), TRIM)
        # metal-clad south gable
        a, b = max(-HX, a), min(HX, b)
        m.quad((b, HY, EAVE - .4), (a, HY, EAVE - .4), (a, HY, arch(a) - .3), (b, HY, arch(b) - .3), CLAD)


def monitor(m):
    """The long glazed strip along the ridge."""
    y0, y1 = -HY + .3, MON_END
    low = arch(MON) - .05
    for side in (-1, 1):
        w = m.wall((MON, y0), (MON, y1)) if side > 0 else m.wall((-MON, y1), (-MON, y0))
        length = y1 - y0
        w.panel(length / 2, low, length, MON0 - low, GREEN, 0)
        bays = 16
        step = length / bays
        for i in range(bays):
            k = i if side > 0 else bays - 1 - i
            tint = TRIM if k == 0 and side > 0 else ROOM if (k * 5 + (side > 0) * 3) % 8 == 1 else PANE
            w.panel(step * (i + .5), low + .4, step - .3, MON0 - low - .75, tint, .05)
            if m.detail:
                for j in range(1, 5):
                    w.panel(step * i + .15 + (step - .3) * j / 5, low + .4, .07, MON0 - low - .75, GREEN, .08)
        if m.detail:
            w.panel(length / 2, low + 1.15, length, .07, GREEN, .085)
        e = side * (MON + .4)
        p = [(0, y0, MON1), (e, y0, MON0), (e, y1 + .4, MON0), (0, y1 + .4, MON1)]
        m.quad(*(p if side > 0 else p[::-1]), ROOF)
        p = [(e, y0, MON0 - .22), (e, y1 + .4, MON0 - .22), (e, y1 + .4, MON0), (e, y0, MON0)]
        m.quad(*(p if side > 0 else p[::-1]), COPPER)
    for a, b in ((-MON, 0), (0, MON)):
        za, zb = (MON0, MON1) if a < 0 else (MON1, MON0)
        m.quad((b, y1, arch(b) - .1), (a, y1, arch(a) - .1), (a, y1, za), (b, y1, zb), CLAD)
    # brick-red ventilators east of the ridge, and the fan near Front Street
    for f, size in ((.26, 2.5), (.38, 2), (.43, 1.7), (.49, 1.5), (.63, 1.8), (.69, 1.7), (.75, 1.5), (.87, 2.4)):
        m.box(-2.6, -HY + 2 * HY * f, 21.4, size, size, 1.35, VENT, bottom=False)
        if m.detail:
            for side in (-1, 1):
                m.box(-2.6 + side * size * .25, -HY + 2 * HY * f, 22.75, .12, size, .06, DARK, bottom=False)
    m.box(4.1, -45.6, 21.2, 3.4, 3.6, 1.25, metal("b9bab4"), bottom=False)
    m.column(4.1, -45.6, 22.45, 1.35, .08, "4a4b4a", 12)
    if m.detail:
        for i in range(3):
            m.box(4.1, -45.6, 22.53, 2.5, .32, .05, "d5d4cc", pi * i / 3, bottom=False)
    m.box(-4.3, -47.4, 21.5, 1.6, 1.8, .55, TRIM, bottom=False)


def corner(m, side):
    """The brick corner entrance with its glazed pediment on the side street."""
    y0, y1, yc = -HY, PAV, (PAV - HY) / 2
    out = HX + .55
    base, peak = 11.3, 14.9
    for y in (y0 + 1, y1 - 1):
        m.box(side * (out - .8), y, 0, 1.7, 2, base + .25, PIER, top=STONE, bottom=False)
    w = m.wall((out, y0), (out, y1)) if side > 0 else m.wall((-out, y1), (-out, y0))
    mid = w.length / 2
    w.box(mid, 9.75, w.length, .5, 1.45, GREEN, .02)          # blank sign board
    if m.detail:
        w.panel(mid, 9.95, w.length - .5, 1.05, "3a6d58", .3)
    a, b, c = w.pt(0, base - .1, .2), w.pt(w.length, base - .1, .2), w.pt(mid, peak, .2)
    m.tri(a, b, c, STONE)
    a, b, c = w.pt(1.3, base + .2, .24), w.pt(w.length - 1.3, base + .2, .24), w.pt(mid, peak - .6, .24)
    m.tri(a, b, c, PANE)
    if m.detail:
        for k in (-.5, -.25, 0, .25, .5):
            h = (peak - .8 - base - .2) * (1 - abs(k) * 1.25)
            w.panel(mid + k * 5.4, base + .2, .09, h, GREEN, .28)
    # two slopes that run back into the big roof
    def back(z):
        return sqrt(RADIUS**2 - (z - CROWN + RADIUS)**2) - .15
    e = side * (out + .35)
    for y, turn in ((y0 - .05, 1), (y1 + .15, -1)):
        p = [(e, y, base - .05), (e, yc, peak + .15), (side * back(peak + .15), yc, peak + .15), (side * back(base), y, base - .05)]
        m.quad(*(p if side * turn > 0 else p[::-1]), ROOF)
        p = [(e, y, base - .3), (e, yc, peak - .1), (e, yc, peak + .15), (e, y, base - .05)]
        m.quad(*(p if side * turn > 0 else p[::-1]), COPPER)
    face = m.wall((HX, y0), (HX, y1)) if side > 0 else m.wall((-HX, y1), (-HX, y0))
    market_window(m, face, mid, 5.1, 5, 4.2, True)
    face.panel(mid, .5, 3.6, 3.3, GREEN, .06)
    face.panel(mid, .5, 3.1, 3, ROOM, .1)
    if m.detail:
        face.panel(mid, .5, .14, 3, GREEN, .13)
    awning(m, face, mid, 4.75, 4.6)


def sides(m):
    lit_bays = {1: (2, 6, 11), -1: (1, 5, 8, 13)}
    shades = {1: (0, 1, 3, 7, 12), -1: (2, 4, 5, 9, 11, 12)}
    for side in (-1, 1):
        w = m.wall((HX, -HY), (HX, HY)) if side > 0 else m.wall((-HX, HY), (-HX, -HY))
        def along(y):
            return y + HY if side > 0 else HY - y
        w.panel(HY, 0, 2 * HY, EAVE, BRICK, 0)
        for i in range(BAYS):
            y = PAV + STEP * (i + .5)
            s = along(y)
            market_window(m, w, s, 5.6, 4.3, 3.9, i in lit_bays[side])
            if i in shades[side]:
                awning(m, w, s, 5.5, 4.2)
            if y > -20 and i % 2:
                w.panel(s, .1, 3.6, 2.9, GREEN, .05)            # market dock doors
        for i in range(1, BAYS + 1):
            y = PAV + STEP * i - (.6 if i == BAYS else 0)
            w.box(along(y), 0, 1.25, 1, 9.75, PIER, top=False)
            w.box(along(y), 9.75, 1.45, 1.2, .35, STONE)


def south(m):
    w = m.wall((HX, HY), (-HX, HY))
    mid = HX
    w.panel(mid, 0, 2 * HX, EAVE, BRICK, 0)
    for s in (.65, 7.7, 13.1, 16.6):
        for t in (s, 2 * HX - s):
            w.box(t, 0, 1.2, .8, 9.7, PIER, top=False)
    for k, (s, width) in enumerate(((4.15, 5.2), (10.4, 3.9), (14.85, 2.3))):
        market_window(m, w, s, 5.6, width, 3.9, k == 1, 5 if width > 3 else 3)
        market_window(m, w, 2 * HX - s, 5.6, width, 3.9, k == 0, 5 if width > 3 else 3)
        if k:
            awning(m, w, s, 5.5, width)
            awning(m, w, 2 * HX - s, 5.5, width)
    n = 10 if m.detail else 6
    opening(m, w, mid, FLOOR, 6.4, 5.3, 3.1, DARK, .03, n)
    opening(m, w, mid, FLOOR, 5.7, 4.95, 2.8, BRICK, .06, n)
    opening(m, w, mid, FLOOR, 2.3, 3.7, 1.1, GREEN, .09, n)
    opening(m, w, mid, FLOOR + .1, 1.9, 3.35, .9, ROOM, .12, n)
    # green skirt roof under the metal gable, and the blank sign panel
    a, b = w.pt(-.4, EAVE - .75, 1.1), w.pt(2 * HX + .4, EAVE - .75, 1.1)
    c, d = w.pt(2 * HX + .4, EAVE + .35, .04), w.pt(-.4, EAVE + .35, .04)
    m.quad(a, b, c, d, COPPER)
    under = [(x, y, z - .08) for x, y, z in (d, c, b, a)]
    m.quad(*under, TRIM)
    w.box(mid, 13.1, 12.5, .2, 1.55, GREEN, .1)
    if m.detail:
        w.panel(mid, 13.27, 12.1, 1.2, "376a55", .23)
    for s in (9, 21.16, 33.3):
        w.panel(s, .1, 3.8, 2.9, GREEN, .05)


def front(m):
    """Brick gable on Front Street around the three-storey City Hall block."""
    y, back = -HY, -HY + .55
    line = [(HX, 11.2), (18.5, 13.95), (15.5, 16.5), (12, 18.95), (MON, 21.5), (0, 22.3)]
    line = [(-x, z) for x, z in line] + line[-2::-1]
    for (a, za), (b, zb) in zip(line, line[1:]):
        m.quad((a, y, 0), (b, y, 0), (b, y, zb), (a, y, za), BRICK)
        m.quad((b, back, EAVE), (a, back, EAVE), (a, back, za), (b, back, zb), DARK)
        m.quad((a, y - .14, za + .12), (b, y - .14, zb + .12), (b, back + .1, zb + .12), (a, back + .1, za + .12), COPPER)
        m.quad((a, y - .14, za - .2), (b, y - .14, zb - .2), (b, y - .14, zb + .12), (a, y - .14, za + .12), COPPER)
    for x in (-3.6, 3.6):
        m.box(x, y + .95, 20.5, 1.7, 1.5, 3.6, PIER, bottom=False)
        m.box(x, y + .95, 24.1, 2, 1.8, .3, STONE)
        m.box(x, y + .95, 24.4, 1.2, 1, .25, "5b4038", bottom=False)

    w = m.wall((-HX, y), (HX, y))
    mid = HX
    # the 1845 centre block
    w.box(mid, 0, 13.4, .5, 14.6, OLD, .05, STONE)
    w.box(mid, 14.6, 13.9, .8, .35, STONE, .1)
    w.box(mid, 6.5, 13.6, .7, .32, STONE, .08)
    if m.detail:
        w.box(mid, 10.45, 13.5, .6, .18, STONE, .08)
    n = 10 if m.detail else 6
    for k in (-1, 0, 1):
        s = mid + k * 4.25
        opening(m, w, s, 0, 3.7, 5.9, 1.85, STONE, .33, n)
        opening(m, w, s, 0, 2.9, 5.4, 1.45, GREEN, .36, n)
        opening(m, w, s, .1, 2.6, 5.15, 1.3, ROOM if k == 0 else PANE, .39, n)
        if m.detail:
            w.panel(s, 3.6, 2.7, .14, GREEN, .42)
            w.panel(s, .1, .12, 3.5, GREEN, .42)
            w.box(s, 5.55, .5, .25, .75, STONE, .36)
        for z, h, room in ((7.45, 2.4, k == 1), (11.15, 2.5, k == -1)):
            w.panel(s, z - .15, 2.05, h + .45, STONE, .33)
            w.panel(s, z, 1.55, h, "8c4a3b", .36)
            w.panel(s, z + .12, 1.3, h - .24, ROOM if room else PANE, .39)
            if m.detail:
                w.panel(s, z + h / 2, 1.3, .09, "8c4a3b", .42)
                w.panel(s, z + .12, .07, h - .24, "8c4a3b", .42)
    # blank band where the painted name runs
    w.panel(mid, 16.3, 15.6, 1.35, washed("d8c7a6"), .05)
    if m.detail:
        w.panel(mid, 16.45, 15.3, 1.05, "5f3a30", .07)
    # brick bays to each side
    for side in (-1, 1):
        for j, x in enumerate((10.1, 16.1)):
            s = mid + side * x
            market_window(m, w, s, 6.1, 3.9, 4.3, (side, j) in ((1, 0), (-1, 1)), 4)
            w.panel(s, 0, 3.1, 3.7, GREEN, .05)
            w.panel(s, .5, 2.75, 3, ROOM if j == 0 else PANE, .09)
            if m.detail:
                w.panel(s, .1, .12, 3.4, GREEN, .12)
                w.panel(s, 2.7, 2.8, .1, GREEN, .12)
        for x, h in ((7.35, 14.4), (13.1, 11.6), (19.9, 11.1)):
            w.box(mid + side * x, 0, 1.1 if x < 19 else 2.4, .6, h, PIER, top=STONE)
        for x in (7.35, 13.1):
            s = mid + side * x
            if m.detail:
                w.box(s, 3.6, .3, .45, .6, "26302c", .4)
            m.light(*w.xy(s, .9), 3.7, 4.2, "ffc98a", True)


def terrace(m):
    """Raised concrete walk on slim columns around three sides."""
    x, y1 = 25, 56.2
    r = 3.9
    ys = [-HY + .4, -HY + 40, 20, y1 - r]
    half = [((x, y), (HX, y)) for y in ys]
    half += [((x - r + r * cos(a), y1 - r + r * sin(a)), (HX, HY)) for a in (pi / 6, pi / 3)]
    half += [((x - r, y1), (HX - .1, HY))]
    path = half + [((-a, b), (-c, d)) for (a, b), (c, d) in half[::-1]]
    for (p, q), (u, v) in zip(path, path[1:]):
        zp, zu = deck(p[1]), deck(u[1])
        m.quad((*q, zp), (*p, zp), (*u, zu), (*v, zu), DECK)
        m.quad((*p, max(0, zp - .55)), (*u, zu - .55 if zu > .6 else 0), (*u, zu), (*p, zp), CONCRETE)
        m.quad((*v, zu - .5), (*u, zu - .5), (*p, max(.02, zp - .5)), (*q, max(.02, zp - .5)), "8d8679")
        steps = max(1, round(sqrt((u[0] - p[0])**2 + (u[1] - p[1])**2) / 1.6)) if m.detail else 1
        for i in range(steps):
            def at(k, up):
                t = k / steps
                px, py = p[0] + (u[0] - p[0]) * t, p[1] + (u[1] - p[1]) * t
                return (px * .995, py * .998, deck(py) + up)
            if i == 0:
                m.beam(at(0, 1.05), at(steps, 1.05), .06, GREEN, 3)
                if m.detail:
                    m.beam(at(0, .2), at(steps, .2), .04, GREEN, 3)
            if m.detail:
                m.beam(at(i, 0), at(i, 1.1), .045, GREEN, 3)
                m.beam(at(i, .2), at(i + 1, 1), .025, GREEN, 3)
                m.beam(at(i, 1), at(i + 1, .2), .025, GREEN, 3)
    # closed base where the street has not yet dropped away
    for side in (-1, 1):
        a, b = -HY + .4, -28
        p = [(side * 24.7, a, 0), (side * 24.7, b, 0), (side * 24.7, b, deck(b) - .5), (side * 24.7, a, .02)]
        m.quad(*(p if side > 0 else p[::-1]), CONCRETE)
        p = [(side * HX, b, 0), (side * 24.7, b, 0), (side * 24.7, b, deck(b) - .5), (side * HX, b, deck(b) - .5)]
        m.quad(*(p[::-1] if side > 0 else p), CONCRETE)
        for i in range(13):
            y = -26 + 6.4 * i
            if y < y1 - r:
                m.box(side * 24.6, y, 0, .5, .5, deck(y) - .5, CONCRETE, top=False, bottom=False)
    for i in range(7):
        m.box(-19.2 + 6.4 * i, y1 - .45, 0, .5, .5, FLOOR - .5, CONCRETE, top=False, bottom=False)
    for px, py in ((23.9, -18), (23.9, 14), (23.9, 46), (-23.9, -18), (-23.9, 14), (-23.9, 46), (0, 55.2)):
        z = deck(py)
        if m.detail:
            m.beam((px, py, z), (px, py, z + 3), .06, GREEN, 4)
            m.column(px, py, z + 3, .2, .45, lit("ffd9a0"), 6)
        m.light(px, py, z + 3.2, 4.5, "ffc98a")


def build(m):
    m.cap([(-25.5, -53.6), (25.5, -53.6), (25.5, 56.9), (-25.5, 56.9)], .04, "b3aa9c")
    sides(m)
    south(m)
    front(m)
    roof(m)
    monitor(m)
    for side in (-1, 1):
        corner(m, side)
    terrace(m)
