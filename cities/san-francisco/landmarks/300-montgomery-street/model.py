"""300 Montgomery Street. Local metres, x across the block, y up Montgomery Street.

Planes, roof steps and bay centres come from public survey returns. See source.json.
"""
from math import cos, sin, tau

from art import ashlar, glass, metal, warm, window

PLACE = dict(
    name="300 Montgomery Street", at=[-122.4023967, 37.7923587], angle=8.976,
    group="building", order=118, view=[-2, 6, 27, 18.2, 47, 122], detail=54,
    replace=[[[23.16, -17.94], [23.22, -35.47], [-14.61, -35.52], [-14.61, 48.29], [-11.73, 48.3],
              [6.23, 47.54], [5.92, 2.78], [6.0, -5.77], [23.04, -5.83]]])

STONE = ashlar("d8d2c4")
GRANITE = ashlar("cac8c1")
PIER = "dcd6c8"
TRIM = "e2ddd0"
SPANDREL = "b9b1a1"
COURT = "c4bcac"
ROOF = metal("a5a39c")
PALE = "b3b8b7"
DARK = glass("34424a")
BRONZE = metal("6d5138")
IRON = metal("55585a")

W, E, S, N = -14.4, 23.1, -36.3, 47.2
FLOORS = [17.2 + 3.75 * i for i in range(8)]
WEST = [43.8, 39.9, 36.1, 32.2, 28.3, 24.4, 20.4, 16.5, 12.6, 8.8,
        4.8, .9, -3.2, -7.4, -11.5, -15.6, -19.75, -23.9, -28, -32.2]
SOUTH = [-11, -6.7, -2.4, 1.85, 6, 10.2, 14.35, 18.5]
NORTH = [2.64, -.84, -4.32, -7.8, -11.28]
WEST_COLUMNS = [41.8, 37.95, 34.05, 30.15, 26.25, 22.35, 18.45, 14.6, 10.7, 6.8, 2.8, -1.2, -5.2,
                -13.6, -17.7, -21.85, -25.95, -30.1]
SOUTH_COLUMNS = [-8.8, -4.55, -.25, 3.9, 8.1, 12.25, 16.3]
NORTH_COLUMNS = [.95, -2.55, -6.05, -9.55]
BACK = [(E, -21.6), (.6, -21.6), (.6, -6.9), (1.7, -6.9), (1.7, 6.9), (-1.2, 6.9), (-1.2, 33.4), (6.1, 33.4)]


def pane(seed, i, j, share=17):
    """The same few occupied rooms at both levels of detail."""
    k = (i * 73 + j * 151 + seed * 37 + i * j * 29) % 100
    return window("65717a") if k < share else DARK


def bar(w, a, b, z, top, back, out, paint, under=False, ends=True):
    """A projecting strip between two stations. The wall hides its back."""
    p = lambda s, h, o: w.pt(s, h, o)
    q = w.model.quad
    q(p(a, z, out), p(b, z, out), p(b, top, out), p(a, top, out), paint)
    q(p(a, top, out), p(b, top, out), p(b, top, back), p(a, top, back), paint)
    if ends:
        q(p(a, z, back), p(a, z, out), p(a, top, out), p(a, top, back), paint)
        q(p(b, z, out), p(b, z, back), p(b, top, back), p(b, top, out), paint)
    if under:
        q(p(a, z, back), p(b, z, back), p(b, z, out), p(a, z, out), paint)


def block(m, x0, x1, y0, y1, z, top, paint, roof=ROOF):
    m.box((x0 + x1) / 2, (y0 + y1) / 2, z, x1 - x0, y1 - y0, top - z, paint, top=roof, bottom=False)


def rim(m, x0, x1, y0, y1, z, h=.7, t=.35):
    for a, b, c, d in ((x0, x1, y0, y0 + t), (x0, x1, y1 - t, y1),
                       (x0, x0 + t, y0 + t, y1 - t), (x1 - t, x1, y0 + t, y1 - t)):
        block(m, a, b, c, d, z, z + h, COURT, COURT)


def ring(inset):
    return [(W + inset, S + inset), (E, S + inset)] + BACK + [(6.1, N - inset), (W + inset, N - inset)]


def column(m, w, s):
    x, y = w.xy(s, -.6)
    m.column(x, y, .3, .66, 9.25, GRANITE, 14 if m.detail else 6, .56, cap=False)
    w.box(s, 9.6, 1.62, 1.3, .5, TRIM, -.6)
    if m.detail:
        m.column(x, y, -1.2, .84, 1.5, GRANITE, 12)
        for side in (-.62, .62):
            m.beam(w.pt(s + side, 9.5, -1.2), w.pt(s + side, 9.5, .1), .33, TRIM, 8)
            m.quad(*[w.pt(s + side + u, 9.5 + v, .1)
                     for u, v in ((-.24, -.24), (.24, -.24), (.24, .24), (-.24, .24))], TRIM)


def bay(m, w, s, i, seed, back, width):
    """Tall banking hall window with a low shopfront pane."""
    w.panel(s, 1.2, width, 1.75, warm("a39070") if (i * 5 + seed) % 7 in (0, 3) else DARK, back + .06)
    w.panel(s, 3.3, width, 5.35, DARK, back + .06)
    w.panel(s, 2.95, width, .35, BRONZE, back + .08)
    if m.detail:
        for u in (-.5, -.25, 0, .25, .5):
            w.panel(s + u * width, 3.3, .1, 5.35, BRONZE, back + .12)
        for z in (4.6, 5.95, 7.3, 8.6):
            w.panel(s, z, width, .09, BRONZE, back + .14)


def street(m, w, centres, columns, cornice, seed, ends):
    """Entablature, square windows, eight-storey order and attic on one frontage."""
    a, b = cornice
    L = w.length
    for s in columns:
        column(m, w, s)
    bar(w, a, b, 10.1, 10.75, 0, .1, TRIM)
    bar(w, a, b, 12.0, 12.45, 0, .7, TRIM, True)
    bar(w, a, b, 12.45, 12.9, 0, 1.4, TRIM, True)
    lo, hi = ends
    bar(w, lo * .35, L + hi * .35, 16.5, 17.1, 0, .35, TRIM, True)
    bar(w, lo * .4, L + hi * .4, 47.7, 48.25, -.35, .4, TRIM, True)
    bar(w, lo * .95, L + hi * .95, 48.25, 49, -.35, .95, TRIM, True)
    edge = [0] + [v for s in centres for v in (s - .97, s + .97)] + [L]
    for p, q in zip(edge[::2], edge[1::2]):
        bar(w, p, q, 17.1, 47.7, -.35, 0, PIER)
    for i, s in enumerate(centres):
        w.panel(s, 13.15, 1.75, 2.55, pane(seed, i, 9), .04)
        w.panel(s, 49.9, 1.7, 2.3, pane(seed, i, 8, 12), -.2)
        for j, z in enumerate(FLOORS):
            w.panel(s, z + .05, 1.94, 2.5, pane(seed, i, j), -.29)
            if j < 7:
                w.panel(s, z + 2.55, 1.94, 1.25, SPANDREL, -.27)
        if m.detail:
            for side in (-.86, .86):
                bar(w, s + side - .11, s + side + .11, 17.1, 47.7, -.35, -.16, PIER)
            for j, z in enumerate(FLOORS[:7]):
                bar(w, s - .75, s + .75, z + 2.55, z + 2.7, -.27, -.17, TRIM, ends=False)
                bar(w, s - .75, s + .75, z + 3.62, z + 3.8, -.27, -.13, TRIM, ends=False)
            # The recessed attic window frames.
            for u in (-.97, .97):
                w.panel(s + u, 49.7, .22, 2.7, TRIM, -.17)
            w.panel(s, 52.2, 1.72, .2, TRIM, -.17)
    bar(w, 0, L, 53.4, 53.65, -.25, -.08, TRIM)
    if m.detail:
        n = round((b - a) / .85)
        for i in range(n):
            s = a + (b - a) * (i + .5) / n
            bar(w, s - .2, s + .2, 11.72, 12.0, 0, .42, TRIM, True)


def rooms(m, w, count, first, seed):
    """Plain sash openings around the light courts."""
    for i in range(count):
        s = w.length * (i + .5) / count
        for j, z in enumerate(FLOORS[first:]):
            w.panel(s, z + .5, 1.45, 2.05, pane(seed, i, j, 13), .06)


def build(m):
    # Ground storey with the colonnades recessed on all three streets.
    base = ([(W, S), (-9.7, S), (-9.7, S + 1), (17.15, S + 1), (17.15, S), (E, S)] + BACK
            + [(6.1, N), (2.1, N), (2.1, 43.2), (-10.7, 43.2), (-10.7, N), (W, N),
               (W, 42.95), (W + 1, 42.95), (W + 1, -31.35), (W, -31.35)])
    m.sides(base, -3, base, 10.1, GRANITE)
    for x0, x1, y0, y1 in ((-9.7, 17.15, S, S + 1), (-10.7, 2.1, 43.2, N), (W, W + 1, -31.35, 42.95)):
        m.quad((x0, y0, 10.1), (x0, y1, 10.1), (x1, y1, 10.1), (x1, y0, 10.1), TRIM)
    m.sides(ring(0), 10.1, ring(0), 17.1, STONE)
    m.sides(ring(.35), 17.1, ring(.35), 49, SPANDREL)
    m.sides(ring(.25), 49, ring(.25), 54.3, STONE)

    west, south, north = m.wall((W, N), (W, S)), m.wall((W, S), (E, S)), m.wall((6.1, N), (W, N))
    street(m, west, [N - y for y in WEST], [N - y for y in WEST_COLUMNS], (N - 43.4, N + 31.8), 3, (-1, 1))
    street(m, south, [x - W for x in SOUTH], [x - W for x in SOUTH_COLUMNS], (4.3, 31.9), 5, (0, 1))
    street(m, north, [6.1 - x for x in NORTH], [6.1 - x for x in NORTH_COLUMNS], (3.6, 17.2), 8, (0, 0))
    for i, y in enumerate(WEST[1:13] + WEST[15:19]):
        bay(m, west, N - y, i, 1, -1, 2.55)
    for i in range(6):
        bay(m, south, (SOUTH_COLUMNS[i] + SOUTH_COLUMNS[i + 1]) / 2 - W, i, 2, -1, 2.8)

    # Montgomery Street entrance between two square piers.
    door = N + 9.4
    for s in (door - 2.95, door + 2.95):
        bar(west, s - .65, s + .65, -1.5, 10.1, -1, 0, GRANITE)
    west.panel(door, -.2, 4.5, 9.7, BRONZE, -.95)
    for i in (-1, 0, 1):
        west.panel(door + i * 1.45, .2, 1.2, 2.2, DARK, -.9)
        west.panel(door + i * 1.45, 3, 1.2, 4.2, DARK, -.9)
        west.panel(door + i * 1.45, 8, 1.2, 1.2, DARK, -.9)
        if i:
            west.panel(door + i * 1.3, 3.5, .3, 1.35, warm("d9a55c"), -.85)
    # Deep California Street porch.
    porch = m.wall((2.1, 43.2), (-10.7, 43.2))
    for i in range(3):
        s = 6.4 + (i - 1) * 3.6
        porch.panel(s, -.3, 2.7, 8.8, DARK, .06)
        porch.panel(s, 2.7, 2.7, .3, BRONZE, .1)
        if i == 1:
            porch.panel(s, .1, 1.9, 2.3, warm("a58a62"), .1)
    if m.detail:
        # A plain oval shield over the porch. The carved emblem is omitted.
        x, z = 6.1 + 4.32, 16.9
        oval = [north.pt(x + .85 * cos(tau * i / 14), z + 1.25 * sin(tau * i / 14), .55) for i in range(14)]
        back = [north.pt(x + .95 * cos(tau * i / 14), z + 1.4 * sin(tau * i / 14), .02) for i in range(14)]
        for i in range(14):
            k = (i + 1) % 14
            m.quad(back[i], back[k], oval[k], oval[i], TRIM)
            m.tri(north.pt(x, z, .55), oval[i], oval[k], SPANDREL)

    # Two roof levels behind the common parapet.
    m.cap([(W + .25, 6.9), (-1.2, 6.9), (-1.2, 33.4), (6.1, 33.4), (6.1, N - .25), (W + .25, N - .25)], 54.3, ROOF)
    lower = [(W + .25, S + .25), (E, S + .25), (E, -21.6), (.6, -21.6), (.6, -6.9), (1.7, -6.9), (1.7, 6.9), (W + .25, 6.9)]
    m.prism(lower, 54.3, 55.5, STONE, ROOF)
    t = .5
    block(m, W + .15, W + .15 + t, S + .15, N - .15, 54.3, 56.3, STONE, TRIM)
    block(m, W + .15 + t, E, S + .15, S + .15 + t, 54.3, 56.3, STONE, TRIM)
    block(m, W + .15 + t, .3, N - .15 - t, N - .15, 54.3, 56.3, STONE, TRIM)
    block(m, E - t, E, S + .15 + t, -21.6, 55.5, 56.3, STONE, TRIM)

    # Penthouses, from north to south.
    block(m, .3, 6.1, 33.4, 46.9, 54.3, 59.6, COURT)
    block(m, -10.2, .3, 33.4, 44.5, 54.3, 56.6, COURT)
    block(m, -9, -1.2, 6.9, 33.4, 54.3, 58.1, COURT)
    block(m, -13.6, -9, -31.5, 6.9, 55.5, 58.7, COURT, PALE)
    block(m, -9, 1.7, -6.9, 6.9, 55.5, 58.6, COURT)
    block(m, -9, .6, -21.6, -6.9, 55.5, 59.2, COURT)
    block(m, -9, 16.8, -33.3, -21.6, 55.5, 59.3, COURT)
    block(m, -7.2, .6, -16.2, -6.9, 59.2, 61.9, COURT)
    block(m, .6, 6.9, -16.3, -6.9, 24.4, 66.5, COURT)

    # Low roofs in the courts, and the wing behind Pine Street.
    block(m, .6, E, -21.6, -6.5, -3, 24.4, COURT)
    block(m, 1.7, 6.1, -6.5, 6.9, -3, 17.1, COURT)
    block(m, -1.2, 3.3, 6.9, 33.4, -3, 16.9, COURT)
    block(m, 3.3, 6.1, 6.9, 33.4, -3, 12.9, COURT)
    block(m, 12.5, 16.5, -12.7, -7.7, 24.4, 28.8, IRON)
    block(m, 17.5, 22.8, -13.5, -9.5, 24.4, 27.1, COURT)

    rooms(m, m.wall((E, -21.6), (6.9, -21.6)), 4, 3, 1)
    rooms(m, m.wall((E, S + .35), (E, -21.6)), 3, 3, 2)
    rooms(m, m.wall((1.7, -6.9), (1.7, 6.9)), 4, 0, 4)
    rooms(m, m.wall((-1.2, 6.9), (-1.2, 33.4)), 7, 0, 6)

    # Iron fire escape on Pine Street, set out from the survey landings.
    x = 19.7 - W
    for i, z in enumerate(FLOORS):
        bar(south, x - 2.5, x + 2.5, z + .02, z + .16, 0, 1.05, IRON, True)
        if m.detail:
            for h in (.55, 1.05):
                m.rail([south.pt(x - 2.5, z + h, 0), south.pt(x - 2.5, z + h, 1.05),
                        south.pt(x + 2.5, z + h, 1.05), south.pt(x + 2.5, z + h, 0)], .035, IRON, 3)
            if i < 7:
                m.beam(south.pt(x - 1.8, z + .16, .75), south.pt(x + 1.6, z + 3.77, .75), .11, IRON, 4)

    if m.detail:
        rim(m, -9, 1.7, -6.9, 6.9, 58.6)
        rim(m, -9, 16.8, -33.3, -21.6, 59.3)
        rim(m, .6, 6.9, -16.3, -6.9, 66.5, .6)
        rim(m, -7.2, .6, -16.2, -6.9, 61.9, .6)
        rim(m, .3, 6.1, 33.4, 46.9, 59.6, .6)
        rim(m, .6, E, -21.6, -6.5, 24.4, .6)
        block(m, -6.8, -4, 30, 32.4, 58.1, 60.6, COURT)
        block(m, -5.5, -4.4, -5.5, -.8, 58.6, 60.4, IRON)
        block(m, -.8, 2.6, 16, 20, 16.9, 18.3, IRON, PALE)
        for x, y, z in ((-3, 1.5, 58.6), (-1.6, 4, 58.6), (1, 43, 59.6), (5, -27, 59.3), (10.5, -29.5, 59.3)):
            m.box(x, y, z, 1.6, 1.3, 1, IRON, bottom=False)
