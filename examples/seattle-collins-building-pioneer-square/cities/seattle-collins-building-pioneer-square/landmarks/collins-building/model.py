"""Collins Building, 1893-94, Second Avenue and James Street, Seattle.

Second Avenue is on the negative Y side and James Street on the negative X
side. Zero is the Second Avenue sidewalk. Plan, roof levels and rooftop
volumes follow the 2021 federal lidar. Window heights are estimates.
"""
from math import cos, pi, sin

from art import ashlar, brick, glass, metal, standing_seam, warm

W, E, S, N = -12.0, 12.4, -16.2, 16.6          # wall planes
PLACE = dict(
    name="Collins Building",
    at=[-122.33202393, 47.60227938],
    angle=-58.2,
    group="attraction",
    view=[0, -2, 11, 19.35, 60, 98],
    detail=60,
    replace=[[[W, S], [E, S], [E, N], [W, N]]],
    lot=dict(ground=[-13.4, -17.6, 12.7, 17.3], surface="plaza"),
)

BUFF = brick("b0826a")
PANEL = brick("a0725b")
SHADE = "7d4f3c"
RED = brick("98503f")
STONE = ashlar("9b9384")
SILL = "a08d78"
FRAME = "35424a"
IRON = metal("2b3034")
CAST = "c9d1d2"
CAPITAL = "8f9ca3"
OLIVE = "4a4942"
PANE = glass("3f4e59")
LAMP = warm("3f4e59")
BLIND = "cbbf9c"
ROOF = "777a78"
SHEET = standing_seam("66706f")

BELT, PIER0, SPRING, TOP = 5.35, 10.65, 19.4, 25.2
FLOORS = [(10.75, 2.4), (14.65, 2.4)]
HALF = 1.62                                  # half of one bay opening


def lit(face, floor, bay, part=0):
    return (face * 5 + floor * 7 + bay * 11 + part * 3 + floor * bay) % 9 in (1, 5)


def el(out, inner=.8):
    """An L-shaped plan along both street walls."""
    return [(W - out, N), (W - out, S - out), (E, S - out), (E, S + inner), (W + inner, S + inner), (W + inner, N)]


def rect(w, a, b, z, top, paint, out=0):
    if b - a > .001 and top - z > .001:
        w.panel((a + b) / 2, z, b - a, top - z, paint, out)


def reveal(m, w, a, b, z, top, near, far, paint, head=True):
    m.quad(w.pt(a, z, near), w.pt(a, z, far), w.pt(a, top, far), w.pt(a, top, near), paint)
    m.quad(w.pt(b, z, far), w.pt(b, z, near), w.pt(b, top, near), w.pt(b, top, far), paint)
    m.quad(w.pt(a, z, near), w.pt(b, z, near), w.pt(b, z, far), w.pt(a, z, far), SILL)
    if head:
        m.quad(w.pt(a, top, far), w.pt(b, top, far), w.pt(b, top, near), w.pt(a, top, near), paint)


def strip(m, w, a, b, z, top, holes, paint, out=0, depth=.2):
    """A wall band with real openings up close and flat windows far away."""
    if not m.detail:
        rect(w, a, b, z, top, paint, out)
        return
    at = a
    for c, d, lo, hi in holes:
        rect(w, at, c, z, top, paint, out)
        rect(w, c, d, z, lo, paint, out)
        rect(w, c, d, hi, top, paint, out)
        reveal(m, w, c, d, lo, hi, out, out - depth, paint)
        at = d
    rect(w, at, b, z, top, paint, out)


def sash(m, w, s, z, width, h, on, out, blind=0):
    d = out - .2 if m.detail else out + .03
    if m.detail:
        w.panel(s, z, width, h, FRAME, d)
        w.panel(s, z + .09, width - .18, h - .18, LAMP if on else PANE, d + .03)
        if blind and not on:
            w.panel(s, z + h - .09 - blind, width - .18, blind, BLIND, d + .045)
        w.panel(s, z + h / 2 - .035, width - .18, .07, FRAME, d + .06)
    else:
        w.panel(s, z, width, h, LAMP if on else PANE, d)


def arcade(m, w, centres):
    """Tall brick piers joined by round arches, with recessed window bays."""
    n = 12 if m.detail else 6
    low, top = PIER0, 22.0
    back = -.12 if m.detail else .02
    if not m.detail:
        rect(w, 0, w.length, low, top, BUFF)
    at = 0
    for i, s in enumerate(centres):
        a, b = s - HALF, s + HALF
        arc = [(s + HALF * cos(pi * j / n), SPRING + HALF * sin(pi * j / n)) for j in range(n + 1)]
        if m.detail:
            rect(w, at, a, low, top, BUFF)
            for (u, zu), (v, zv) in zip(arc, arc[1:]):
                m.quad(w.pt(v, zv), w.pt(u, zu), w.pt(u, top), w.pt(v, top), BUFF)
                m.quad(w.pt(u, zu), w.pt(v, zv), w.pt(v, zv, -.32), w.pt(u, zu, -.32), SHADE)
            reveal(m, w, a, b, low, SPRING, 0, -.32, BUFF, False)
        # brick backing of the two paired-window floors
        holes = [(s + k * .93 - .69, s + k * .93 + .69) for k in (-1, 1)]
        for z, h in FLOORS:
            strip(m, w, a, b, z - .1, z + 3.8, [(c, d, z, z + h) for c, d in holes], PANEL, back)
        # arched window
        o = -.3 if m.detail else .05
        z = 18.5
        w.arch(s, z, 2 * HALF, SPRING - z + HALF, FRAME, o, n)
        on = lit(w.a[1] < 0 and w.b[0] > 0, 4, i)
        g = o + .03
        w.arch(s, z + .1, 2 * HALF - .24, SPRING - z + HALF - .22, LAMP if on else PANE, g, n)
        if m.detail:
            for k in (-.62, .62):
                rect(w, s + k - .06, s + k + .06, z, SPRING + 1.38, FRAME, g + .03)
            rect(w, a, b, SPRING - .03, SPRING + .08, FRAME, g + .035)
        w.box(s, z - .16, 2 * HALF, .44, .19, SILL, -.14 if m.detail else -.05)
        # moulded brick rings
        for r, t, out in ((HALF + .02, .2, .05), (HALF + .24, .2, .09)) if m.detail else ((HALF, .42, .05),):
            for j in range(n):
                p, q = pi * j / n, pi * (j + 1) / n
                m.quad(*[w.pt(s + e * cos(k), SPRING + e * sin(k), out)
                         for e, k in ((r, p), (r + t, p), (r + t, q), (r, q))], PANEL if t == .2 and out < .06 else BUFF)
        at = b
    if m.detail:
        rect(w, at, w.length, low, top, BUFF)
    ends = [0] + [v for s in centres for v in (s - HALF, s + HALF)] + [w.length]
    for a, b in zip(ends[::2], ends[1::2]):
        a, b = max(a, .05), min(b, w.length - .05)
        w.box((a + b) / 2, SPRING - .2, b - a, .2, .2, PANEL, .04)
        if m.detail:
            w.box((a + b) / 2, SPRING - .42, b - a, .12, .1, PANEL, .02)


def paired(m, w, face, i, s):
    out = -.12 if m.detail else .02
    for f, (z, h) in enumerate(FLOORS):
        for k in (-1, 1):
            blind = (0, .7, 1.15, 0, 1.8)[(i * 3 + f * 2 + k + face) % 5]
            sash(m, w, s + k * .93, z, 1.38, h, lit(face, f + 2, i, k), out, blind)
        if m.detail:                              # basket-weave brick panels
            for r in range(3):
                for c in range(9):
                    w.panel(s - 1.36 + c * .32 + (r % 2) * .16, z + 2.72 + r * .25, .17, .12, SHADE, out + .015)
            w.box(s, z + 3.62, 2 * HALF, .22, .12, SILL, -.06) if f == 0 else None


def crown(m, w, face):
    """Patterned frieze, corbel arcade and dentils above the arches."""
    rect(w, 0, w.length, 22.0, TOP, BUFF)
    if not m.detail:
        rect(w, .4, w.length - .4, 21.95, 22.1, PANEL, .03)
        rect(w, 0, w.length, 23.45, 24.05, SHADE, .03)
        return
    w.box(w.length / 2, 22.0, w.length - 1, .1, .1, PANEL, .03)
    count = round((w.length - 1) / .5)
    for i in range(count):
        w.panel(.5 + (i + .5) * (w.length - 1) / count, 21.82, .2, .16, SHADE, .02)
    bays = centres(w)
    for a, b in zip(bays, bays[1:]):              # woven brick between arches
        mid = (a + b) / 2
        for r in range(6):
            z = 20.35 + r * .25
            for c in range(-5, 6):
                x = c * .32 + (r % 2) * .16
                if (abs(x) - (b - a) / 2) ** 2 + (z + .1 - SPRING) ** 2 > 2.2 ** 2 and abs(x) < (b - a) / 2:
                    w.panel(mid + x, z, .17, .12, SHADE, .015)
    n = round(w.length / .77)
    step = w.length / n
    for i in range(n):
        s = (i + .5) * step
        t, b, o = .15, .04, .36                  # stepped bracket, drawn as a taper
        z, y = 22.75, 24.0
        m.quad(w.pt(s - b, z, .01), w.pt(s + b, z, .01), w.pt(s + t, y, o), w.pt(s - t, y, o), BUFF)
        m.tri(w.pt(s - b, z, .01), w.pt(s - t, y, o), w.pt(s - t, y, 0), SHADE)
        m.tri(w.pt(s + b, z, .01), w.pt(s + t, y, 0), w.pt(s + t, y, o), SHADE)
        if i < n - 1:
            w.arch(s + step / 2, 24.0, .44, .32, SHADE, .385, 4)
    n = round(w.length / .4)
    for i in range(n):
        w.panel((i + .5) * w.length / n, 24.62, .19, .17, SHADE, .385)


def centres(w):
    n, gap = (5, 4.45) if w.length < 28 else (7, 4.5)
    return [w.length / 2 + gap * (i - (n - 1) / 2) for i in range(n)]


def shop(m, w, a, b, doors, on):
    """Iron and glass shopfront between two cast-iron columns."""
    o = -.45
    s, wide = (a + b) / 2, b - a
    rect(w, a, b, 0, .45, OLIVE, o)
    rect(w, a, b, .45, 3.05, LAMP if on else PANE, o)
    rect(w, a, b, 3.05, 3.55, OLIVE, o + .04)
    rect(w, a, b, 3.55, 4.9, glass("70736a"), o)
    if not m.detail:
        return
    for i in range(1, 6):
        rect(w, a + wide * i / 6 - .03, a + wide * i / 6 + .03, .45, 3.05, OLIVE, o + .03)
    for i in range(1, 4):
        rect(w, a + wide * i / 4 - .035, a + wide * i / 4 + .035, 3.55, 4.9, FRAME, o + .03)
    rect(w, a, b, 4.2, 4.27, FRAME, o + .035)
    w.box(s, 3.4, wide, .3, .13, OLIVE, o + .12)
    if doors:
        w.panel(s + .35, .05, 1.9, 2.5, "74543c", o + .05)
        for k in (-.45, .45):
            w.panel(s + .35 + k, .4, .62, 1.95, PANE, o + .08)


def post(m, w, s, wide):
    w.box(s, 0, wide, .4, 4.4, CAST, -.12, top=False)
    w.box(s, 0, wide + .12, .5, .4, CAPITAL, -.1)
    w.box(s, 4.35, wide + .22, .56, .55, CAPITAL, -.08)
    if m.detail:
        w.box(s, 4.25, wide + .1, .48, .08, CAST, -.09)


def front(m):
    w = m.wall((W, S), (E, S))
    lines = [.4 + i * (w.length - .8) / 5 for i in range(6)]
    for i in range(4):
        shop(m, w, lines[i], lines[i + 1], i != 1, i in (1, 3))
    # The fifth bay is the deep office entrance.
    a, b, deep = lines[4], lines[5], -2.4
    for u, sign in ((a, 1), (b, -1)):
        p = [w.pt(u, 0, -.1), w.pt(u, 0, deep), w.pt(u, 4.9, deep), w.pt(u, 4.9, -.1)]
        m.quad(*(p if sign > 0 else p[::-1]), OLIVE)
    m.quad(w.pt(a, .03, 0), w.pt(b, .03, 0), w.pt(b, .03, deep), w.pt(a, .03, deep), "87827a")
    m.quad(w.pt(a, 4.9, deep), w.pt(b, 4.9, deep), w.pt(b, 4.9, 0), w.pt(a, 4.9, 0), OLIVE)
    rect(w, a, b, 0, 4.9, "625c52", deep)
    mid = (a + b) / 2 + .5
    w.panel(mid, .05, 2, 2.5, "74543c", deep + .04)
    w.arch(mid, 2.9, 2.5, 1.45, LAMP, deep + .04, 8 if m.detail else 4)
    if m.detail:
        for k in (-.48, .48):
            w.panel(mid + k, .4, .66, 1.95, LAMP, deep + .07)
        for k in (.25, .5, .75):
            w.panel(mid + 1.2 * cos(pi * k) * .55, 2.95, .06, .55 + .75 * sin(pi * k), "625c52", deep + .07)
    for i, s in enumerate(lines):
        post(m, w, s, .5 if i in (0, 5) else .3)
    bays = centres(w)
    strip(m, w, 0, w.length, BELT, PIER0, [(s - HALF, s + HALF, 6.55, 9.2) for s in bays], BUFF)
    for i, s in enumerate(bays):
        o = -.2 if m.detail else .03
        w.panel(s, 6.55, 2 * HALF, 2.65, FRAME, o)
        w.panel(s, 6.66, 3.0, 1.82, LAMP if lit(0, 1, i) else PANE, o + .03)
        if m.detail:
            if i in (0, 1, 3) and not lit(0, 1, i):
                w.panel(s, 8.48 - (1.1, .8, 0, 1.2)[i], 3.0, (1.1, .8, 0, 1.2)[i], BLIND, o + .045)
            for k in (-1, 0, 1):
                w.panel(s + k * 1.03, 8.64, .92, .43, PANE, o + .03)
        paired(m, w, 0, i, s)
    # Blank name panel. The carved lettering is left out.
    w.box(w.length / 2, 9.55, 3.5, .1, .74, SILL, .04)
    if m.detail:
        w.panel(w.length / 2, 9.65, 3.24, .54, "87715e", .1)
    arcade(m, w, bays)
    crown(m, w, 0)
    for s in (4.8, 9.6, 14.4, 19.2):
        m.light(*w.pt(s, 2.6, 1.0), 5, "ffc48a")


def james(m):
    w = m.wall((W, N), (W, S))
    bays, shopside = centres(w), w.length - 4.9
    small = [(s + k * .93 - .5, s + k * .93 + .5, 4.05, 4.95) for s in bays[1:5] for k in (-1, 1)]
    strip(m, w, 0, shopside, 0, BELT, small, STONE, .03, .25)
    for a, b, z, top in small:
        w.panel((a + b) / 2, z, b - a, top - z, PANE, -.2 if m.detail else .06)
    shop(m, w, shopside + .35, w.length - .3, False, True)
    post(m, w, shopside + .2, .4)
    holes = [(s + k * .93 - .69, s + k * .93 + .69, 6.55, 9.2) for s in bays for k in (-1, 1)]
    strip(m, w, 0, w.length, BELT, PIER0, holes, BUFF)
    for i, s in enumerate(bays):
        for k in (-1, 1):
            if i == 0 and k < 0:                 # the iron gate at the uphill end
                x, o = s - .93, -.2 if m.detail else .03
                w.panel(x, 6.55, 1.38, 2.65, "20262a", o)
                if m.detail:
                    for j in range(5):
                        w.panel(x - .5 + j * .25, 6.55, .04, 2.65, "59605f", o + .05)
                continue
            sash(m, w, s + k * .93, 6.55, 1.38, 2.65, lit(1, 1, i, k), 0)
        paired(m, w, 1, i, s)
    arcade(m, w, bays)
    crown(m, w, 1)


def plain(m):
    """Common red brick on the alley and over the low neighbour."""
    w = m.wall((E, N), (W, N))
    slots = [(3.2, 1.3), (7.6, 1.3), (12.2, 1.3), (14.6, .8), (16.1, .8), (17.9, 1.3), (20.9, .8)]
    holes = []
    for f, z in enumerate((9.6, 13.6, 17.6)):
        row = [(s, d) for s, d in slots if d > 1 or f == 1]
        cut = [(s - d / 2, s + d / 2, z, z + 2.35) for s, d in row]
        strip(m, w, 0, w.length, (0, 13, 17)[f], (13, 17, 23.1)[f], cut, RED)
        for i, (s, d) in enumerate(row):
            sash(m, w, s, z, d, 2.35, lit(2, f, i), 0)
            if m.detail:
                w.panel(s, z + 2.38, d + .3, .2, "7f3f33", .02)
                w.box(s, z - .13, d + .25, .2, .13, "7f3f33", .05)
    w = m.wall((E, S), (E, N))
    front_end = 12.0
    rect(w, 0, front_end, 0, 25.0, RED)
    rect(w, front_end, w.length, 0, 23.2, RED)


def rail(m, path, z):
    m.rail([(*p, z + 1.05) for p in path], .035, IRON, 3)
    for a, b in zip(path, path[1:]):
        length = abs(b[0] - a[0]) + abs(b[1] - a[1])
        n = max(1, round(length / (1.5 if m.detail else 4.5)))
        for i in range(n):
            x, y = (a[k] + (b[k] - a[k]) * i / n for k in (0, 1))
            m.box(x, y, z, .06, .06, 1.05, IRON, top=False, bottom=False)
    if m.detail:
        for h in (.3, .55, .8):
            m.rail([(*p, z + h) for p in path], .014, IRON, 3)


def block(m, w, s, e, n, z, top, paint, cap=None):
    m.box((w + e) / 2, (s + n) / 2, z, e - w, n - s, top - z, paint, top=cap, bottom=False)


def roof(m):
    # Main roof plates, at the levels sampled by the survey.
    m.cap([(W, S), (E, S), (E, N), (W, N)], 22.6, ROOF)
    block(m, W + .5, S + .5, 2.4, 11.0, 22.6, 24.3, "81827d", "8c8e89")
    block(m, 2.4, S + .5, E - .3, -10.7, 22.6, 23.8, "81827d", "a3a49e")
    block(m, 5.0, -10.7, 6.35, 2.6, 22.6, 24.2, "81827d", "8c8e89")
    # Street parapets, then the lower alley and party-wall parapets.
    m.prism(el(0, .4), 22.6, 25.0, BUFF, cap=SILL)
    m.box((W + E) / 2 + .3, N - .2, 22.6, E - W - .7, .4, .5, RED, top=SILL)
    m.box(E - .2, 6.2, 22.6, .4, 20.4, .6, RED, top=SILL)
    m.box(E - .2, -9.9, 22.6, .4, 11.6, 2.4, RED, top=SILL)
    # Timber deck with its railing.
    deck = [(-9.45, -13.8), (-1.05, -13.8), (-1.05, -10.4), (2.6, -10.4), (2.6, -8.6), (-1.05, -8.6),
            (-1.05, 7.5), (3.4, 7.5), (3.4, 9.3), (-9.45, 9.3)]
    m.prism(deck, 24.3, 25.3, "85817a", cap="aaa396")
    rail(m, deck + deck[:1], 25.3)
    if m.detail:
        for i, (x, y) in enumerate([(-7.6, -11), (-4.6, -9.2), (-7.4, -6.6), (-3.8, -4), (-7, 0), (-4, 4.4)]):
            m.column(x, y, 25.98, .55, .06, "55585a", 8)
            m.box(x, y, 25.3, .09, .09, .7, "55585a", top=False, bottom=False)
            for k in (-1, 1):
                m.box(x + k * .85, y + .1, 25.3, .45, .45, .5, "666a6b", bottom=False)
        for i in range(1, 6):
            m.box(-5.25, -13.8 + i * 3.85, 25.31, 8.3, .035, .012, "8f897e", bottom=False)
    # Lean-to stair and skylight house, high along its western side.
    def lean(s, n, e, low):
        a, z = 6.35, 22.6
        m.quad((a, n, z), (a, s, z), (a, s, 26.85), (a, n, 26.85), SHEET)
        m.quad((a, s, z), (e, s, z), (e, s, low), (a, s, 26.85), SHEET)
        m.quad((e, n, z), (a, n, z), (a, n, 26.85), (e, n, low), SHEET)
        m.quad((e, s, z), (e, n, z), (e, n, low), (e, s, low), SHEET)
        m.quad((a, s, 26.85), (e, s, low), (e, n, low), (a, n, 26.85), standing_seam("8a9290"))
    lean(-10.7, -3.7, 12.0, 25.3)
    lean(-3.7, 3.1, 9.2, 26.45)
    w = m.wall((6.35, 3.1), (6.35, -10.7))
    for i, s in enumerate((2.2, 5.2, 8.2, 11.2)):
        w.panel(s, 25.1, 1.9, 1.15, LAMP if i == 2 else PANE, .04)
    # Penthouse, raised skylights and plant.
    block(m, 3.75, 12.3, 11.7, 16.0, 22.6, 25.5, SHEET, "a5a69f")
    block(m, 2.4, -7.7, 4.95, -5.0, 22.6, 25.6, SHEET, "959994")
    block(m, -11.4, 13.0, -4.8, 15.4, 22.6, 24.7, "8b8f8e", "a0a3a0")
    a, b, s, n = -4.8, 2.25, 13.0, 15.4
    m.quad((a, s, 22.6), (b, s, 22.6), (b, s, 25.5), (a, s, 23.6), SHEET)
    m.quad((b, n, 22.6), (a, n, 22.6), (a, n, 23.6), (b, n, 25.5), SHEET)
    m.quad((b, s, 22.6), (b, n, 22.6), (b, n, 25.5), (b, s, 25.5), SHEET)
    m.quad((a, s, 23.6), (b, s, 25.5), (b, n, 25.5), (a, n, 23.6), "8b9290")
    block(m, 2.4, 9.2, 9.9, 10.9, 22.6, 24.9, SHEET, "8f9592")
    block(m, 3.4, 7.6, 9.2, 9.2, 22.6, 24.35, SHEET, "8f9592")
    if m.detail:
        for x, y in ((8.2, -13.3), (4.6, -13.3), (.8, 1.0), (10.6, 0), (4, 4.6)):
            z = 23.8 if y < -11 else 24.3 if x < 2 else 22.6
            m.box(x, y, z, .9, .9, .55, "9da2a0", bottom=False)


def build(m):
    front(m)
    james(m)
    plain(m)
    roof(m)
    # Continuous courses turn the corner in one piece.
    lintel = [(W - .05, S + 4.9), (W - .05, S - .05), (E, S - .05), (E, S + .5), (W + .5, S + .5), (W + .5, S + 4.9)]
    m.prism(lintel, 4.9, BELT, "e3e6e2", bottom=True)
    for z, h, out in ((6.32, .2, .14), (10.38, .2, .14)):
        m.prism(el(out, 0), z, z + h, SILL, bottom=True)
    m.prism(el(.37, 0), 24.0, 25.0, BUFF, bottom=True)
    m.prism(el(.6, .1), 25.0, TOP, "857f6d", bottom=True)
