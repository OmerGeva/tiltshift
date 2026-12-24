"""655 Montgomery Street (Montgomery Washington Tower). Metres. See source.json.

The plan is a coarse grid of roof heights. Each storey band draws only the
faces that separate a taller cell from a lower one, so every setback, terrace
and sawtooth corner comes from the one table below.
"""
from art import ashlar, glass, lit, metal, water, window

PLACE = {'name': '655 Montgomery Street',
 'at': [-122.4036044, 37.7952446],
 'angle': 9.33,
 'group': 'building',
 'view': [0, 0, 47, 17.75, 52, 218],
 'detail': 54,
 'replace': [[[-19.8, -19.3], [15.3, -19.3], [15.4, -15.8], [17.8, -15.8], [17.8, -13.4],
              [19.8, -13.4], [19.8, 12.0], [17.3, 12.1], [17.3, 14.7], [15.0, 14.7],
              [15.0, 16.8], [12.6, 16.9], [12.6, 19.3], [-19.7, 19.3]]]}

# Setback elevations above local ground.
BASE, A, B, N, C, D, E, F, G, H = 10, 48.8, 60.5, 68.2, 72.1, 75.3, 78.6, 81.8, 88.5, 91.8
FLOORS = [(BASE, A, 10), (A, B, 3), (B, N, 2), (N, C, 1), (C, D, 1), (D, E, 1),
          (E, F, 1), (F, G, 2), (G, H, 1)]
PENT = 96.6

# West, east, south, north, roof. Later entries replace earlier ones.
W0, E0, S0, N0 = -20.2, 20.1, -19.7, 19.7
ZONES = [
    (W0, E0, S0, N0, H),
    # Southwest terrace behind a storey-high screen
    (W0, -15.2, S0, -6.3, D), (W0, -10.4, S0, -11.1, D), (W0, -5.65, S0, -16.1, D),
    (-19, -15.2, -18.5, -6.3, C), (-19, -10.4, -18.5, -11.1, C), (-19, -5.65, -18.5, -16.1, C),
    # Sunken pool deck
    (-9.2, 1.8, -18.5, -11.6, G),
    # Northwest steps
    (W0, -19.1, 4.95, 17.2, E), (-19.1, -17.7, 4.95, 14.7, F), (-19.1, -17.7, 14.7, 17.2, E),
    (-17.7, -15.4, 4.95, 17.2, G),
    (W0, -17.7, 17.2, N0, N), (-17.7, -15.4, 17.2, N0, E), (-15.4, -12.9, 17.2, N0, F),
    # Recess and lower pier facing Washington Street
    (-4, -.6, 17.2, N0, E), (-4, -.6, 14.7, 17.2, G),
    (-.6, 5.6, 17.2, N0, F), (-.6, 5.6, 14.7, 17.2, G),
    # The northeast corner grows wider from one group of floors to the next
    (5.6, E0, 4.95, N0, 0),
    (5.6, 10.35, 9.8, 14.7, G), (5.6, 15.35, 4.95, 9.8, G),
    (5.6, 8.1, 14.7, 17.2, F), (15.35, 17.7, 4.95, 7.2, F),
    (5.6, 8.1, 17.2, N0, C), (8.1, 10.35, 14.7, 17.2, C), (10.35, 12.85, 12.2, 14.7, C),
    (10.35, 15.35, 9.8, 12.2, C), (15.35, 17.7, 7.2, 9.8, C), (17.7, E0, 4.95, 7.2, C),
    (8.1, 10.35, 17.2, N0, B), (10.35, 12.85, 14.7, 17.2, B), (12.85, 15.35, 12.2, 14.7, B),
    (15.35, 17.7, 9.8, 12.2, B), (17.7, E0, 7.2, 9.8, B),
    (10.35, 12.85, 17.2, N0, A), (12.85, 15.35, 14.7, 17.2, A), (15.35, 17.7, 12.2, 14.7, A),
    (17.7, E0, 9.8, 12.2, A),
    # Recess and lower pier facing Montgomery Street
    (16.1, 17.7, -4.8, 4.95, G), (17.7, E0, -1.3, 4.95, F), (17.7, E0, -4.8, -1.3, E),
    # Southeast steps
    (17.7, E0, -16.3, -13.55, G), (15.35, 17.7, S0, -16.3, F), (17.7, E0, S0, -16.3, E),
]
XS = sorted({x for z in ZONES for x in z[:2]})
YS = sorted({y for z in ZONES for y in z[2:4]})


def height(i, j):
    if not (0 <= i < len(XS) - 1 and 0 <= j < len(YS) - 1):
        return 0
    x, y = (XS[i] + XS[i + 1]) / 2, (YS[j] + YS[j + 1]) / 2
    h = 0
    for w, e, s, n, z in ZONES:
        if w < x < e and s < y < n:
            h = z
    return h


GRID = [[height(i, j) for j in range(len(YS) - 1)] for i in range(len(XS) - 1)]


def cell(i, j):
    return GRID[i][j] if 0 <= i < len(XS) - 1 and 0 <= j < len(YS) - 1 else 0


def boundary(inside):
    """Straight runs with the building on the left. inside(i, j) picks cells."""
    out = []
    nx, ny = len(XS) - 1, len(YS) - 1
    for side in (-1, 1):
        for j in range(ny):
            run = None
            for i in range(nx + 1):
                if i < nx and inside(i, j) and not inside(i, j + side):
                    run = i if run is None else run
                elif run is not None:
                    y = YS[j + (side > 0)]
                    a, b = (XS[run], y), (XS[i], y)
                    out.append((a, b) if side < 0 else (b, a))
                    run = None
        for i in range(nx):
            run = None
            for j in range(ny + 1):
                if j < ny and inside(i, j) and not inside(i + side, j):
                    run = j if run is None else run
                elif run is not None:
                    x = XS[i + (side > 0)]
                    a, b = (x, YS[run]), (x, YS[j])
                    out.append((a, b) if side > 0 else (b, a))
                    run = None
    return out


def patches(level):
    """Cover the cells at one height with a few rectangles."""
    todo = {(i, j) for i, col in enumerate(GRID) for j, h in enumerate(col) if h == level}
    while todo:
        i, j = min(todo)
        k = j
        while (i, k + 1) in todo:
            k += 1
        n = i
        while all((n + 1, q) in todo for q in range(j, k + 1)):
            n += 1
        todo -= {(p, q) for p in range(i, n + 1) for q in range(j, k + 1)}
        yield XS[i], XS[n + 1], YS[j], YS[k + 1]


def glazed(a, b):
    """The zigzag corner and the recessed upper bays have continuous glass."""
    x, y = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    if a[1] == b[1]:
        north = b[0] < a[0]
        return north and 4 < y < 19.6 and x > -4
    east = b[1] > a[1]
    return (east and x < 20 and y > -4.8) or (not east and -20.1 < x < -15 and y > 4.9)


def build(m):
    stone = ashlar('e9e1d7')
    trim = ashlar('f0e9df')
    dark = glass('46545b')
    teal = glass('4c7472')
    roof = metal('b9b3a9')
    deck = metal('c5b9a8')
    mech = metal('aeb3b2')

    def occupied(floor, bay, side):
        # Whole rooms, clustered in short tenant suites on some office floors.
        n = (floor * 37 + (bay // 2) * 23 + side * 41 + floor * (bay // 2) * 11) % 29
        return n < (9 if floor in (3, 8, 13) else 4)

    def pier(w, z, h, tint, out, s, width):
        """Projecting stone in close-up. The far version keeps its front face."""
        w.panel(s, z, width, h, tint, out)
        if m.detail:
            l, r = s - width / 2, s + width / 2
            m.quad(w.pt(l, z, 0), w.pt(l, z, out), w.pt(l, z + h, out), w.pt(l, z + h, 0), tint)
            m.quad(w.pt(r, z, out), w.pt(r, z, 0), w.pt(r, z + h, 0), w.pt(r, z + h, out), tint)

    # Office and apartment floors
    storey = 0
    for lo, hi, count in FLOORS:
        step = (hi - lo) / count
        for a, b in boundary(lambda i, j: cell(i, j) >= hi):
            w = m.wall(a, b)
            zig = glazed(a, b)
            side = 0 if a[1] == b[1] else 1
            side += 2 if (b[0] - a[0] + b[1] - a[1]) < 0 else 0
            m.quad(w.pt(0, lo), w.pt(w.length, lo), w.pt(w.length, hi), w.pt(0, hi), teal if zig else dark)
            bays = max(1, round(w.length / 2.5))
            bay = w.length / bays
            sill = step * (.29 if zig else .44)
            for f in range(count):
                z = lo + f * step
                w.panel(w.length / 2, z, w.length, sill, trim if zig else stone, .2)
                origin = round((a[side % 2] + 25) / 2.5)
                for k in range(bays):
                    if occupied(storey + f, origin + k, side):
                        w.panel((k + .5) * bay, z + sill, bay * (.88 if zig else .64), step - sill,
                                window('87908b' if zig else '7c8381'), .09)
            if a[0] > -9.3 and b[0] < 1.9 and -18.6 < min(a[1], b[1]) and max(a[1], b[1]) < -11.5:
                continue  # Plain window bands around the sunken deck
            if zig:
                if m.detail:
                    for k in range(bays + 1):
                        s = min(max(k * bay, .06), w.length - .06)
                        w.panel(s, lo, .12, hi - lo, metal('d8d4cb'), .12)
            else:
                for k in range(bays + 1):
                    width = bay * (.36 if 0 < k < bays else .18)
                    s = min(max(k * bay, width / 2), w.length - width / 2)
                    pier(w, lo, hi - lo, stone, .27, s, width)
        storey += count

    # Terraces and roofs, each with a stone parapet
    for level in (A, B, N, C, D, E, F, G, H):
        for x0, x1, y0, y1 in patches(level):
            m.quad((x0, y0, level), (x1, y0, level), (x1, y1, level), (x0, y1, level),
                   deck if level in (A, B, C, G) else stone if level == D else roof)
        if level == D:
            continue
        rise = 1.1 if level == H else .9
        for a, b in boundary(lambda i, j: cell(i, j) >= level):
            for p, q in parapet(a, b, level):
                w = m.wall(p, q)
                n, top = w.length, level + rise
                w.panel(n / 2, level, n, rise, trim, .27)
                m.quad(w.pt(0, top, .27), w.pt(n, top, .27), w.pt(n, top, -.15), w.pt(0, top, -.15), trim)
                if m.detail or level == H:
                    m.quad(w.pt(n, level, -.15), w.pt(0, level, -.15), w.pt(0, top, -.15), w.pt(n, top, -.15), trim)

    # Sloped conservatory glazing beside the setbacks
    for p in (((-17.7, 14.7), (-17.7, 4.95), (-15.4, 4.95), (-15.4, 14.7)),
              ((5.6, 17.2), (-.6, 17.2), (-.6, 14.7), (5.6, 14.7)),
              ((17.7, -4.8), (17.7, 4.95), (16.1, 4.95), (16.1, -4.8))):
        a, b, c, d = p
        lo, hi = G + .25, H + .55
        m.quad((*a, lo), (*b, lo), (*c, hi), (*d, hi), teal)
        m.tri((*b, lo), (*c, lo), (*c, hi), teal)
        m.tri((*a, lo), (*d, hi), (*d, lo), teal)
        if m.detail:
            for k in range(5):
                t = k / 4
                m.beam((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, lo + .05),
                       (d[0] + (c[0] - d[0]) * t, d[1] + (c[1] - d[1]) * t, hi + .05), .08, metal('dedbd2'), 4)

    # Pool deck
    m.box(-2.9, -14.7, G + .02, 7.4, 3.8, .28, trim, bottom=False)
    m.quad((-6, -16, G + .36), (.2, -16, G + .36), (.2, -13.4, G + .36), (-6, -13.4, G + .36), water('55aab0'))

    # Mechanical penthouse. The east wing is open between its framing walls.
    m.box(-2.4, -.65, H, 16, 20.9, PENT - H - 1.4, stone, top=roof, bottom=False)
    z = PENT - 1.4
    for x, y, wide, deep in ((-10.2, -.65, .4, 20.9), (5.4, -.65, .4, 20.9),
                             (-2.4, 9.6, 15.2, .4), (-2.4, -10.9, 15.2, .4)):
        m.box(x, y, z, wide, deep, 1.4, trim, bottom=False)
    m.box(8.05, -.8, H, 4.9, 7, 4.35, stone, top=roof, bottom=False)
    m.box(8.05, 4.35, H, 4.9, 1.2, PENT - H, trim, bottom=False)
    m.box(8.05, -10.25, H, 4.9, 1.7, PENT - H, trim, bottom=False)
    m.box(10.3, -3.05, H, .4, 13.6, PENT - H, trim, bottom=False)
    m.box(-1.75, 1.85, z, 6.7, 5.1, 2, stone, top=roof, bottom=False)
    m.box(-8.2, -5.4, z, 3.5, 6.7, 1.15, mech, bottom=False)
    m.box(1.4, -6.1, z, 4.6, 3.6, .95, mech, bottom=False)
    m.box(-.6, 6.6, z, 6.6, 1.9, .8, mech, bottom=False)
    m.column(-3.2, 2.2, PENT + .6, .5, .55, mech, 8)
    if m.detail:
        for x in (-.1, 1.4, 2.9):
            m.column(x, -6.1, z + .95, .62, .3, metal('59666a'), 10)
        for x in (-2.8, -.6, 1.6):
            m.box(x, 6.6, z + .8, 1.5, 1.4, .2, metal('6a7576'), bottom=False)
        for y in (-7.4, -5.4, -3.4):
            m.box(-8.2, y, z + 1.15, 2.6, 1.3, .22, metal('6a7576'), bottom=False)
        # Panel joints on the plain penthouse walls
        for a, b in (((5.6, 9.8), (-10.4, 9.8)), ((-10.4, 9.8), (-10.4, -11.1))):
            w = m.wall(a, b)
            for k in range(1, 5):
                w.panel(k * w.length / 5, H + 1.2, .1, 3.3, metal('c9c0b4'), .05)

    # Street floors. The arcade follows Washington and Montgomery Streets.
    soffit = 5.4
    plan = lambda i, j: cell(i, j) > 0
    for a, b in boundary(plan):
        w = m.wall(a, b)
        street = b[0] < a[0] or b[1] > a[1]
        zig = glazed(a, b)
        lo = soffit if street else -2.5
        m.quad(w.pt(0, lo), w.pt(w.length, lo), w.pt(w.length, BASE), w.pt(0, BASE),
               teal if zig else stone)
        if zig:
            w.panel(w.length / 2, soffit, w.length, .7, trim, .1)
            continue
        n = max(1, round(w.length / 5))
        for k in range(n):
            s = (k + .5) * w.length / n
            w.panel(s, 6.6, 1.5, 1.7, dark, .1)
            if not street:
                w.panel(s, 1.7, 3.1, 2.7, dark if k % 3 else metal('7f8584'), .1)
        if street:
            for k in range(n + 1):
                s = min(max(k * w.length / n, .65), w.length - .65)
                w.box(s, -2.5, 1.3, 1.3, soffit + 2.5, stone, -.45, top=False)
    shop = [(E0 - .1, -15.7), (16.4, -15.7), (16.4, 7.4), (8.7, 15.9), (-16.2, 15.9), (-16.2, N0 - .1)]
    for k, (a, b) in enumerate(zip(shop, shop[1:])):
        w = m.wall(a, b)
        if k in (0, 4):
            m.box((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, -2.5, max(.3, abs(a[0] - b[0])),
                  max(.3, abs(a[1] - b[1])), soffit + 2.5, stone, top=False)
            continue
        w.panel(w.length / 2, -2.5, w.length, soffit + 2.5, dark, 0)
        n = max(2, round(w.length / 3.1))
        for i in range(n):
            s = (i + .5) * w.length / n
            if k == 2 or (i * 5 + k * 3) % 7 < 3:
                w.panel(s, 1.5, w.length / n - .35, 3.1, lit('d9ad74'), .1)
            if m.detail:
                w.panel(i * w.length / n + .1, -2.5, .2, soffit + 2.5, metal('453f3a'), .16)
    for x, y in ((-10, 17.6), (0, 17.6), (12, 14.2), (18.2, 4), (18.2, -7)):
        m.light(x, y, 4.6, 5, 'ffcf98')


def parapet(a, b, level):
    """Pieces of a wall line whose own roof is at this level."""
    horizontal = a[1] == b[1]
    axis = XS if horizontal else YS
    k = 0 if horizontal else 1
    lo, hi = sorted((a[k], b[k]))
    forward = b[k] > a[k]
    out, run = [], None
    for n, (p, q) in enumerate(zip(axis, axis[1:])):
        inside = False
        if lo <= p and q <= hi:
            if horizontal:
                j = YS.index(a[1]) - (0 if forward else 1)
                inside = cell(n, j) == level
            else:
                i = XS.index(a[0]) - (1 if forward else 0)
                inside = cell(i, n) == level
        if inside:
            run = (run[0], q) if run else (p, q)
        elif run:
            out.append(run)
            run = None
    if run:
        out.append(run)
    for p, q in out:
        if not forward:
            p, q = q, p
        yield ((p, a[1]), (q, a[1])) if horizontal else ((a[0], p), (a[0], q))
