"""500 Howard Street, Foundry Square IV. Local measurements in metres.

+X runs northeast along Howard Street, +Y northwest along First Street.
See source.json for the survey records and the estimates.
"""
from math import ceil
from art import clear_glass, glass, leaf, metal, pavers, warm, window

PLACE = dict(
    name="500 Howard Street", at=[-122.39669, 37.78849], angle=45,
    group="building", view=[2, -2, 21, 18.5, 44, -92], detail=54,
    replace=[[[-32.6, -25.6], [20.9, -25.6], [20.9, -12.2], [33, -12.2],
              [33, 3], [29, 3], [29, 23], [-28.6, 23], [-32.6, 22]]])

# Floor lines. A tall lobby, six equal office floors, three set-back floors.
F = [0, 5.6] + [round(5.6 + 4.267 * i, 2) for i in range(1, 7)] + [35.4, 39.6]
TERRACE = 31.2
LIP = 32
SCREEN = 33.35

RED, RED_JOINT = "82483f", "633630"
TAN, TAN_JOINT = "cbbba3", "a99a85"
WHITE = "c5cac6"
STEEL = metal("a9b1ae")
PANE = glass("49656e")
GREEN = glass("4d726f")
DARK = glass("2c3a3f")
ROOF = "b3b5ae"
SOFFIT = metal("74766f")
STONE = "d8d3c5"
SHEET = clear_glass("84c8c3")
# Quiet by day. The materials supply the light after dark.
LAMPS = (window("6f7d7c"), window("7b8683"), warm("77796f"))

# Roof planes measured from the lidar: x0, x1, y0, y1, z at y0, z at y1.
S, A, B, C, D, N = -23.9, -15.2, -6.5, 3.0, 12.2, 21.7
W, E = -26.2, 16.3
PLANES = [
    (W, -7.5, S, A, 43.9, 46.5), (-7.5, E, S, A, 45.65, 46.5),
    (-23, 8, A, B, 46.5, 49.1), (-23, 8, B, C, 49.1, 49.1), (-23, 8, C, D, 49.1, 47.2),
    (W, -23, A, B, 46.5, 44.45), (W, -23, B, C, 44.45, 44.45), (W, -23, C, D, 44.45, 47.2),
    (8, E, A, B, 46.5, 44.45), (8, E, B, C, 44.45, 44.45), (8, E, C, D, 44.45, 47.2),
    (W, 3, D, N, 47.2, 45.3), (3, E, D, N, 47.2, 47.7)]
THICK = .5
WELL = (-21.8, -11.4, -5.8, 2.7)


def soffit(x, y):
    for x0, x1, y0, y1, a, b in PLANES:
        if x0 <= x <= x1 and y0 <= y <= y1:
            return a + (b - a) * (y - y0) / (y1 - y0) - THICK
    raise ValueError((x, y))


def lamp(seed, i, j, share=8):
    """Stable occupied rooms, shared by both levels of detail."""
    n = (i * 73 + j * 151 + seed * 199 + i * i * 37 + i * j * 61) % 97
    return LAMPS[n % 3] if n < share else None


def roof(m):
    for k, (x0, x1, y0, y1, a, b) in enumerate(PLANES):
        if k == 3:
            u0, u1, v0, v1 = WELL
            m.cap([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], a, ROOF,
                  [[(u0, v0), (u0, v1), (u1, v1), (u1, v0)]])
        else:
            m.quad((x0, y0, a), (x1, y0, a), (x1, y1, b), (x0, y1, b), ROOF)
        if x0 == W or x1 == E or y0 == S or y1 == N:
            a, b = a - THICK, b - THICK
            m.quad((x0, y1, b), (x1, y1, b), (x1, y0, a), (x0, y0, a), SOFFIT)
            a, b = a + THICK, b + THICK
        for x, p, q in ((x1, (y0, a), (y1, b)), (x0, (y1, b), (y0, a))):
            if x in (W, E):
                m.quad((x, p[0], p[1] - THICK), (x, q[0], q[1] - THICK),
                       (x, *q), (x, *p), SOFFIT)
        if y0 == S:
            m.quad((x0, S, a - THICK), (x1, S, a - THICK), (x1, S, a), (x0, S, a), SOFFIT)
        if y1 == N:
            m.quad((x1, N, b - THICK), (x0, N, b - THICK), (x0, N, b), (x1, N, b), SOFFIT)
    # The folds part company here, leaving tapered upstands.
    m.quad((-7.5, A, 46.5), (-7.5, S, 43.4), (-7.5, S, 45.65), (-7.5, A, 46.5), SOFFIT)
    m.quad((3, D, 47.2), (3, N, 44.8), (3, N, 47.7), (3, D, 47.2), SOFFIT)
    low = {A: 46.5, B: 44.45, C: 44.45, D: 47.2}
    high = {A: 46.5, B: 49.1, C: 49.1, D: 47.2}
    for p, q in ((A, B), (B, C), (C, D)):
        m.quad((8, p, low[p]), (8, q, low[q]), (8, q, high[q]), (8, p, high[p]), STEEL)
        m.quad((-23, q, low[q]), (-23, p, low[p]), (-23, p, high[p]), (-23, q, high[q]), STEEL)
    # Rooftop cooling plant sits down inside a well.
    u0, u1, v0, v1 = WELL
    well = [(u0, v0), (u0, v1), (u1, v1), (u1, v0)]
    m.sides(well, 46.4, well, 49.1, STEEL)
    m.cap(well[::-1], 46.4, "5c625f")
    m.box(-17.9, -1.55, 46.4, 7, 7.6, 1.95, "dcdcd4", bottom=False)
    for y in (-3.4, .3):
        m.column(-17.9, y, 48.37, 1.45, .12, metal("555e5e"), 16 if m.detail else 8)
        if m.detail:
            m.column(-17.9, y, 48.5, .35, .1, STEEL, 8)
            for w, d in ((2.7, .16), (.16, 2.7)):
                m.box(-17.9, y, 48.5, w, d, .06, STEEL, bottom=False)
    if m.detail:
        for i in range(5):
            m.box(-12.75, -4.9 + i * 1.65, 46.4, 1.8, .16, 1.6, STEEL, bottom=False)
        # Broad standing ribs on the measured ten-metre lines.
        for x in (-14.8, -4.8, 5.2):
            for x0, x1, y0, y1, a, b in PLANES:
                if not x0 < x < x1:
                    continue
                spans = [(y0, y1)]
                if y0 == B and u0 < x < u1:
                    spans = [(y0, v0), (v1, y1)]
                for p, q in spans:
                    h, k = (a + (b - a) * (t - y0) / (y1 - y0) + .09 for t in (p, q))
                    m.quad((x - .22, p, h), (x + .22, p, h), (x + .22, q, k),
                           (x - .22, q, k), "c0c1ba")


def crown(m):
    """Three glazed floors under the folded roof, in a deep white grid."""
    x0, x1, y0, y1 = -24.1, 14.6, -22, 19.3
    walls = [((x0, y0), (x1, y0), (-7.5,)), ((x1, y0), (x1, y1), (A, B, C, D)),
             ((x1, y1), (x0, y1), (3,)), ((x0, y1), (x0, y0), (D, C, B, A))]
    for n, (a, b, folds) in enumerate(walls):
        w = m.wall(a, b)
        origin = a[n % 2]
        eps = .001

        def top(s):
            x, y = w.xy(min(max(s, 0), w.length))
            return soffit(x, y)
        stops = [0] + [abs(t - origin) for t in folds] + [w.length]
        core = (abs(C - origin), abs(B - origin)) if n == 3 else None
        for p, q in zip(stops, stops[1:]):
            tint = TAN if core and p == core[0] else PANE
            m.quad(w.pt(p, TERRACE), w.pt(q, TERRACE), w.pt(q, top(q - eps)),
                   w.pt(p, top(p + eps)), tint)
        if core:
            # The stair and lift core breaks the west glazing.
            mid = sum(core) / 2
            w.box(mid, TERRACE, core[1] - core[0], 1.1, top(mid) - TERRACE, TAN, .35)
        clear = lambda s, r=0: not core or s + r <= core[0] or s - r >= core[1]
        bays = round(w.length / 4.85)
        step = w.length / bays
        for i in range(bays):
            for f in range(3):
                z = F[7 + f] + 1.05
                s = (i + .5) * step
                c = lamp(n + 3, i, f, 13)
                if c and clear(s, step / 2) and top(s - step / 2 + eps) > z + 2.2 < top(s + step / 2 - eps):
                    w.panel(s - step * .16, z, step * .56, 1.7, c, .04)
        if m.detail:
            for i in range(bays * 3 + 1):
                s = i * step / 3
                if clear(s):
                    main = i % 3 == 0
                    h = min(top(s - .05), top(s + .05)) - TERRACE
                    w.panel(min(max(s, .12), w.length - .12), TERRACE,
                            .24 if main else .09, h, WHITE, .3 if main else .12)
        # Rails follow each floor and stop where the roof falls below them.
        levels = [F[7 + f] + z for f in range(3) for z in ((.12, 1.05, 2.05, 3.05) if m.detail else (.12, 2.05))]
        cells = int(ceil(w.length / .4))
        for z in levels + [43.7, 44.7, 45.7]:
            slab = abs(z - .12 - round(z - .12, 1)) < .001 and any(abs(z - .12 - v) < .001 for v in F)
            start = None
            for i in range(cells + 1):
                s = i * w.length / cells
                good = i < cells and top(s + eps) > z + .3 and top(s + w.length / cells - eps) > z + .3 \
                    and clear(s + .2, .2)
                if good and start is None:
                    start = s
                if not good and start is not None:
                    if s - start > .8:
                        mid, run = (s + start) / 2, s - start
                        if m.detail and not slab:
                            w.box(mid, z, run, .34, .1, WHITE, .2)
                        else:
                            w.panel(mid, z, run, .38 if slab else .16, WHITE, .22)
                    start = None


def field(m, w, s0, s1, floors, columns, seed, tint=PANE, sill=.5, bars=WHITE, share=9, group=False):
    """A run of office glazing, floor by floor. Dark panes stay merged."""
    width, mid = s1 - s0, (s0 + s1) / 2
    for f in floors:
        z, h = F[f] + sill, F[f + 1] - F[f] - sill
        w.panel(mid, z, width, h, tint, .05)
        for i in range(columns):
            c = lamp(seed, i, f, share)
            if c:
                w.panel(s0 + (i + .5) * width / columns, z + .3, width / columns * .82, h - 1.35, c, .075)
        if m.detail:
            w.panel(mid, z + h - .92, width, .09, bars, .11)
            w.panel(mid, z + .85, width, .06, STEEL, .11)
            for i in range(columns + 1):
                w.panel(min(max(s0 + i * width / columns, s0 + .05), s1 - .05), z, .09, h, bars, .1)
        if group and f != floors[0]:
            w.panel(mid, z - sill, width, sill, bars, .06)


def joints(m, w, s0, s1, z0, z1, tint, verticals=(), gap=1.42):
    if m.detail:
        for i in range(1, int((z1 - z0) / gap)):
            w.panel((s0 + s1) / 2, z0 + i * gap, s1 - s0, .05, tint, .025)
        for s in verticals:
            w.panel(s, z0, .06, z1 - z0, tint, .03)


def punched(m, w, centres, seed, width=3.05, floors=range(2, 7)):
    for i, s in enumerate(centres):
        for f in floors:
            z = F[f] + .95
            w.panel(s, z - .15, width + .3, 2.85, metal("6d7f83"), .05)
            w.panel(s, z, width, 2.55, lamp(seed, i, f, 14) or PANE, .08)
            if m.detail:
                w.panel(s, z, .08, 2.55, WHITE, .12)
                w.panel(s, z + 1.9, width, .09, WHITE, .12)
                w.panel(s, z + .72, width, .05, STEEL, .11)
                w.box(s, z - .17, width + .3, .3, .14, metal("a18d79"), .1)


def howard(m):
    # Red precast hangs over a tall entry portico at its east end.
    w = m.wall((-28.4, -24.9), (19.1, -24.9))
    at = lambda x: x + 28.4
    red = at(15)
    m.quad(w.pt(0, -1.5), w.pt(at(-3.4), -1.5), w.pt(at(-3.4), F[2]), w.pt(0, F[2]), RED)
    m.quad(w.pt(0, F[2]), w.pt(red, F[2]), w.pt(red, LIP), w.pt(0, LIP), RED)
    m.quad(w.pt(red, F[2]), w.pt(w.length, F[2]), w.pt(w.length, LIP), w.pt(red, LIP), STEEL)
    joints(m, w, 0, red, F[2], LIP, RED_JOINT, [at(x) for x in (-27.4, -11.7, -4.2, -3.6, 1, 5.6, 10.2, 14.2)])
    for floors in ((2, 3, 4), (5, 6)):
        field(m, w, at(-26.5), at(-12.6), floors, 9, 1, group=True)
        field(m, w, at(-10.8), at(-5.3), floors, 3, 2, group=True)
        w.panel(at(-15.3), F[floors[0]] + .5, .26, F[floors[-1] + 1] - F[floors[0]] - .5, WHITE, .13)
    punched(m, w, [at(x) for x in (-1.3, 3.3, 7.9, 12.5)], 4)
    # Corner bay with close white rails.
    field(m, w, red + .25, w.length - .1, range(2, 7), 2, 5, GREEN, .35, group=True)
    # Two-storey street windows west of the portico.
    s0, s1 = at(-26.5), at(-5.3)
    w.panel((s0 + s1) / 2, .55, s1 - s0, 4.3, DARK, .05)
    w.panel((s0 + s1) / 2, 5.55, s1 - s0, 3.35, PANE, .05)
    w.panel((s0 + s1) / 2, 4.85, s1 - s0, .7, WHITE, .07)
    for i in (1, 4, 6):
        w.panel(s0 + (i + .5) * (s1 - s0) / 8, .75, 2.1, 3, LAMPS[i % 3], .08)
    if m.detail:
        for i in range(17):
            w.panel(s0 + .05 + i * (s1 - s0 - .1) / 16, .55, .1, 8.35, WHITE if i % 2 == 0 else STEEL, .1)
        w.panel((s0 + s1) / 2, 7.8, s1 - s0, .09, WHITE, .11)


def lobby(m):
    """Recessed ground storeys, columns and the open corner arcade."""
    inner = [(-3.4, -24.9), (-3.4, -20.6), (15.3, -20.6), (15.3, -6.9), (28.3, -6.9), (28.3, 2.6)]
    for n, (a, b) in enumerate(zip(inner, inner[1:])):
        w = m.wall(a, b)
        m.quad(w.pt(0, -1.5), w.pt(w.length, -1.5), w.pt(w.length, F[2]), w.pt(0, F[2]),
               RED if n == 0 else DARK)
        if n == 0:
            continue
        w.panel(w.length / 2, F[1] - .2, w.length, .45, STEEL, .06)
        panes = round(w.length / 1.55)
        for i in range(panes):
            if (i * 5 + n * 3) % 7 < 2:
                w.panel((i + .5) * w.length / panes, .4, 1.2, 3.1, LAMPS[(i + n) % 3], .05)
            if m.detail:
                w.panel((i + .5) * w.length / panes + .75, 0, .09, F[2], STEEL, .09)
        if m.detail:
            for z in (2.6, 3.9, 7.3):
                w.panel(w.length / 2, z, w.length, .07, STEEL, .08)
    # Undersides of the overhanging office floors.
    for x0, x1, y0, y1 in ((-3.4, 15.3, -24.9, -20.6), (15.3, 19.1, -24.9, -6.9),
                           (19.1, 28.3, -10.4, -6.9), (28.3, 31.9, -10.4, 2.6)):
        m.quad((x0, y1, F[2]), (x1, y1, F[2]), (x1, y0, F[2]), (x0, y0, F[2]), "a9aaa2")
    for x in (.9, 5.5, 10.1, 14.4):
        m.box(x, -24.2, -1.5, 1.35, 1.35, F[2] + 1.5, STONE, top=False, bottom=False)
    n = 12 if m.detail else 6
    for x, y in ((18.3, -23.6), (18.3, -19.2), (18.3, -14.8), (18.3, -10), (22.8, -9.6),
                 (27.2, -9.6), (31.2, -9.6), (31.2, -5.3), (31.2, -1), (31.2, 2)):
        m.column(x, y, -1.5, .38, F[2] + 1.5, STONE, n, cap=False)
    # Entrance canopy, seen in the survey at 5.4 m. Its street number is omitted.
    m.box(8.8, -26.1, 5.25, 7.5, 2.3, .14, metal("a4c6c2"))
    if m.detail:
        for x in (5.5, 8.8, 12.1):
            m.beam((x, -27.1, 5.4), (x, -24.9, 6.9), .05, STEEL, 4)


def screens(m):
    """Point-supported outer glass stands free around the corner plaza."""
    z0 = 8.7
    for a, b, inner in (((20.6, -24.9), (20.6, -11.9), 1.5), ((20.6, -11.9), (32.4, -11.9), 1.5)):
        w = m.wall(a, b)
        # Inner office glazing behind the air cavity.
        q = m.wall(w.xy(0, -inner), w.xy(w.length + (1.5 if a[1] < -20 else -.5), -inner))
        top = LIP
        if a[1] < -20:
            m.quad(q.pt(0, F[2]), q.pt(q.length, F[2]), q.pt(q.length, top), q.pt(0, top), GREEN)
        else:
            m.quad(q.pt(0, F[2]), q.pt(8.8, F[2]), q.pt(8.8, top), q.pt(0, top), GREEN)
            m.quad(q.pt(8.8, F[2]), q.pt(q.length, F[2]), q.pt(q.length, 27.7), q.pt(8.8, 27.7), GREEN)
        seed = 6 if a[1] < -20 else 7
        cols = 8
        for f in range(2, 7):
            for i in range(cols):
                c = lamp(seed, i, f, 13)
                if c and not (f == 6 and seed == 7):
                    q.panel((i + .5) * q.length / cols, F[f] + .85, q.length / cols * .8, 2.2, c, .05)
            end = 8.8 if f == 6 and seed == 7 else q.length
            q.panel(end / 2, F[f] - .1, end, .55, STEEL, .06)
            if m.detail:
                q.panel(end / 2, F[f] + 1.6, end, .1, WHITE, .07)
                q.panel(end / 2, F[f] + 3.1, end, .1, WHITE, .07)
        if m.detail:
            for i in range(cols + 1):
                q.panel(min(max(i * q.length / cols, .08), q.length - .08),
                        F[2], .13, 27.7 - F[2], WHITE, .08)
        # The clear sheet has two real faces.
        m.quad(w.pt(0, z0, .04), w.pt(w.length, z0, .04), w.pt(w.length, SCREEN, .04), w.pt(0, SCREEN, .04), SHEET)
        m.quad(w.pt(w.length, z0, -.04), w.pt(0, z0, -.04), w.pt(0, SCREEN, -.04), w.pt(w.length, SCREEN, -.04), SHEET)
        posts = 4 if m.detail else 2
        for i in range(posts):
            s = min(max(i * w.length / (posts - 1), .1), w.length - .1)
            x, y = w.xy(s, -.35)
            m.box(x, y, z0, .16, .16, SCREEN - z0 + .1, STEEL)
            if m.detail:
                m.beam(w.pt(s, SCREEN - .15, -1.45), w.pt(s, SCREEN + .4, .85), .09, STEEL, 5)
        if m.detail:
            for i in range(1, 16):
                w.panel(w.length / 2, z0 + i * (SCREEN - z0) / 16, w.length, .045, metal("9fc4c0"), .07)
            for i in range(1, 7):
                w.panel(i * w.length / 7, z0, .035, SCREEN - z0, metal("9fc4c0"), .07)
    # Broad edge fin where the screen meets the Howard corner bay.
    m.box(19.95, -24.95, z0, 1.5, .18, SCREEN - z0, metal("aebbb8"))


def first(m):
    # Projecting glazed bay, then red precast to the north corner.
    x0, x1, y0, y1, top = 27.9, 31.9, -10.4, 2.6, 27.7
    w = m.wall((x1, y0), (x1, y1))
    m.quad(w.pt(0, F[2]), w.pt(w.length, F[2]), w.pt(w.length, top), w.pt(0, top), PANE)
    m.quad((x1, y1, F[2]), (x0, y1, F[2]), (x0, y1, top), (x1, y1, top), PANE)
    m.quad((x0, y0, 27.15), (x1, y0, 27.15), (x1, y1, 27.15), (x0, y1, 27.15), pavers("aaa89d"))
    m.quad((x0, y0, 27.15), (x0, y1, 27.15), (x0, y1, LIP), (x0, y0, LIP), PANE)
    for f in range(2, 6):
        w.panel(w.length / 2, F[f] - .02, w.length, .42, WHITE, .06)
        for i in range(8):
            c = lamp(8, i, f, 12)
            if c:
                w.panel((i + .5) * w.length / 8, F[f] + .8, 1.35, 2.35, c, .05)
        if m.detail:
            for z in (1.15, 2.1, 3.15):
                w.box(w.length / 2, F[f] + z, w.length, .25, .09, WHITE, .16)
    w.panel(w.length / 2, top - .55, w.length, .6, WHITE, .07)
    if m.detail:
        for i in range(9):
            w.panel(min(max(i * w.length / 8, .1), w.length - .1), F[2], .18 if i % 4 == 0 else .09,
                    top - F[2], WHITE, .12)
    # The top office floor looks over the bay terrace.
    w = m.wall((x0, y0), (x0, y1))
    for z, h in ((27.15, .5), (31, 1)):
        w.panel(w.length / 2, z, w.length, h, WHITE, .06)
    for i in (2, 5):
        w.panel((i + .5) * w.length / 8, 28.2, 1.35, 2.1, LAMPS[i % 3], .05)
    if m.detail:
        for i in range(9):
            w.panel(min(max(i * w.length / 8, .1), w.length - .1), 27.65, .1, 3.35, WHITE, .1)
        w.panel(w.length / 2, 30, w.length, .09, WHITE, .11)
    w = m.wall((x0, y1), (x0, 22.3))
    m.quad(w.pt(0, -1.5), w.pt(w.length, -1.5), w.pt(w.length, LIP), w.pt(0, LIP), RED)
    joints(m, w, 0, w.length, F[2], LIP, RED_JOINT, [4.9, 9.85, 14.8])
    punched(m, w, (2.5, 7.4, 12.3, 17.2), 9)
    for i, s in enumerate((2.5, 7.4, 12.3, 17.2)):
        w.panel(s, .3, 3.7, 4.5, LAMPS[1] if i == 2 else DARK, .06)
        w.panel(s, 5.9, 3.7, 2.9, PANE, .06)
        if m.detail:
            w.panel(s, .3, .09, 8.5, STEEL, .09)
            w.panel(s, 3.4, 3.7, .09, STEEL, .09)


def rear(m):
    # North side: service base and ribbon glazing. This face is mostly estimated.
    w = m.wall((27.9, 22.3), (-28.4, 22.3))
    m.quad(w.pt(0, -1.5), w.pt(w.length, -1.5), w.pt(w.length, LIP), w.pt(0, LIP), TAN)
    field(m, w, 6, 27.6, range(2, 7), 12, 10, PANE, 1.05, share=7)
    field(m, w, 30, w.length - .3, range(2, 7), 14, 11, PANE, 1.05, share=7)
    joints(m, w, 0, w.length, 0, LIP, TAN_JOINT, (5, 28.8), 2.134)
    for s, wide in ((9, 5), (18, 5), (31, 6.5), (41, 6.5)):
        w.panel(s, 0, wide, 4.1, metal("747b78"), .06)
        if m.detail:
            for z in (.9, 1.8, 2.7, 3.6):
                w.panel(s, z, wide, .05, STEEL, .08)
    # Southwest side: glass to the north, blank core and a glazed south slot.
    w = m.wall((-28.4, 22.3), (-28.4, -24.9))
    at = lambda y: 22.3 - y
    m.quad(w.pt(0, -1.5), w.pt(at(-22.6), -1.5), w.pt(at(-22.6), LIP), w.pt(0, LIP), TAN)
    m.quad(w.pt(at(-22.6), -1.5), w.pt(w.length, -1.5), w.pt(w.length, LIP), w.pt(at(-22.6), LIP), RED)
    field(m, w, .3, at(3.1), range(2, 7), 12, 12, GREEN, .65, share=8)
    field(m, w, at(-19.6), at(-22.5), range(2, 7), 2, 13, GREEN, .45, group=True)
    w.panel(at(-21.05), .4, 2.9, 4.4, DARK, .05)
    w.panel(at(-21.05), 5.6, 2.9, 3.2, GREEN, .05)
    joints(m, w, at(3), at(-19.6), 0, LIP, TAN_JOINT, (at(-3), at(-11)))
    joints(m, w, at(-22.6), w.length, 0, LIP, RED_JOINT)
    # Low wing in the parking lot, measured at 9.8 m with a raised rim.
    x0, x1, y0, y1 = -32.3, -28.4, 1.5, 21.8
    ring = [(x1, y1), (x0, y1), (x0, y0), (x1, y0)]
    for a, b in zip(ring, ring[1:]):
        m.quad((*a, -1.5), (*b, -1.5), (*b, 10.4), (*a, 10.4), TAN)
        m.quad((*b, 9.8), (*a, 9.8), (*a, 10.4), (*b, 10.4), TAN)
    m.cap(ring, 9.8, "b9b8ae")
    joints(m, m.wall((x0, y1), (x0, y0)), 0, y1 - y0, 0, 10.4, TAN_JOINT, (6.8, 13.6))


def terrace(m):
    outer = [(-28.4, -24.9), (19.1, -24.9), (19.1, -10.4), (27.9, -10.4), (27.9, 22.3), (-28.4, 22.3)]
    crown_ring = [(-24.1, -22), (-24.1, 19.3), (14.6, 19.3), (14.6, -22)]
    m.cap(outer, TERRACE, pavers("b5b2a6"), [crown_ring])
    t = .3
    inner = [(-28.4 + t, -24.9 + t), (19.1 - t, -24.9 + t), (19.1 - t, -10.4 + t),
             (27.9 - t, -10.4 + t), (27.9 - t, 22.3 - t), (-28.4 + t, 22.3 - t)]
    tints = (RED, STEEL, STEEL, RED, TAN, TAN)
    for i, tint in enumerate(tints):
        a, b, c, d = outer[i], outer[(i + 1) % 6], inner[(i + 1) % 6], inner[i]
        m.quad((*a, LIP), (*b, LIP), (*c, LIP), (*d, LIP), tint)
        m.quad((*c, TERRACE), (*d, TERRACE), (*d, LIP), (*c, LIP), tint)
    # Planted north half and warm deck south, matching the overhead observations.
    m.box(21.2, -1.2, TERRACE, 8, 11, .1, "a98262", bottom=False)
    for x, y, w, d in ((18.2, 12.6, 3, 14.5), (24, 13.6, 3.6, 13), (25.6, 1.2, 1.3, 5), (17.2, -5, 1.2, 6)):
        m.box(x, y, TERRACE, w, d, .5, "9b9a8f", top=leaf("6e8450"), bottom=False)
    if m.detail:
        for i in range(13):
            x = (18.1, 24.1)[i % 2] + (i * 7 % 5 - 2) * .32
            y = 6.9 + i * 1.04
            m.ellipsoid(x, y, TERRACE + .95, .85, .75, .75 + i % 3 * .15, leaf(("738b51", "5f7a49", "8b9a5d")[i % 3]), 6, 3)
        for x, y in ((21.2, 1.7), (22, -2.4), (20.4, -5.2)):
            m.column(x, y, TERRACE + .1, .7, .72, STONE, 10)
        for x, y in ((29.9, -7), (29.9, -3.4), (29.9, .2)):
            m.box(x, y, 27.15, 1.6, 1.1, .55, "a98262", bottom=False)


def build(m):
    howard(m)
    lobby(m)
    screens(m)
    first(m)
    rear(m)
    terrace(m)
    crown(m)
    roof(m)
