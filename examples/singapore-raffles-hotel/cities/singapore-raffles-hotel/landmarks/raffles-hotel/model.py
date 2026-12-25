"""Raffles Hotel, Singapore: the 1899 main building, the Palm Court wing and
the attached rear range.

The origin is the middle of the Beach Road front, at the wall. The street is
on the negative Y side. The plan follows one machine-inferred footprint, with
heights and ornament estimated by eye. All signs are blank.
"""
from math import hypot

from art import edges, glass, leaf, masonry, metal, pavers, shingle, warm, washed

BODY = [(-19.9, 47.8), (-19.9, 0), (-22, -1.8), (-18.1, -5.8), (-12.3, 0),
        (12.3, 0), (18.1, -5.8), (22, -1.8), (19.9, 0), (19.9, 47.8)]
REAR = [(-20.9, 47.9), (10.3, 47.9), (10.3, 62.4), (8, 62.4), (8, 111.9), (-4.1, 111.9),
        (-4.1, 120.3), (-12.6, 120.3), (-12.6, 111.9), (-23.3, 111.9), (-23.3, 62.4), (-20.9, 62.4)]
PALM = [(19.9, 43.9), (56.1, 43.9), (56.1, -12.2), (75.2, -12.2), (75.2, 65.7),
        (32, 65.7), (32, 62.2), (13, 62.2), (13, 47.8), (19.9, 47.8)]
STAIR = [(48.4, 15.7), (56.1, 15.7), (56.1, 23.7), (48.4, 23.7)]

PLACE = dict(
    name="Raffles Hotel",
    at=[103.85469169, 1.29469516],
    angle=54.018,
    group="attraction",
    view=[8, 10, 7, 18.8, 57, -24],
    detail=70,
    replace=[[list(p) for p in ring] for ring in (BODY, REAR, PALM, STAIR)],
    lot=dict(ground=[[-23, -7.2], [22.6, -7.2], [22.6, -13.2], [76.2, -13.2], [76.2, 66.7], [31, 66.7], [31, 63.4], [9, 63.4],
                     [9, 112.9], [-3.1, 112.9], [-3.1, 121.3], [-13.6, 121.3], [-13.6, 112.9],
                     [-24.3, 112.9], [-24.3, 61.6], [-21.8, 61.6], [-21.8, 0], [-23, -1]],
             surface="plaza"),
)

WHITE = masonry("f2efe6")
FRONT = washed("f4f0e6")          # the Beach Road front is floodlit
TRIM = "fbf8ef"
CREAM = "e2d3a6"                  # shutters and window frames
GREEN = "3f6b57"                  # glazed balusters
SHADE = "8d8472"                  # back of the open verandahs
TILE = shingle("c4714b")
RIDGE = "a55637"
DECK = "b9b3a6"
IRON = metal("8d979b")
PANE = glass("4a5553")
LAMP = warm("75694f")
PAVE = pavers("b4a99a")

F1, F2, TOP, RAIL = 5.3, 10.5, 16.0, 17.2      # floors, main cornice, parapet
EAVE, CREST = 7.8, 12.0                        # two-storey Palm Court wing
BACK = 13.2                                    # three-storey rear range


def occupied(*key):
    """The same scattered rooms at both levels of detail."""
    n = 17
    for k in key:
        n = (n * 131 + int(round(k * 10)) + 7919) % 10007
    return n * 37 % 100 < 24


def grow(ring, d):
    """Offset a counterclockwise outline outward with mitred corners."""
    out = []
    for i, (x, y) in enumerate(ring):
        (a, b), (c, e) = ring[i - 1], ring[(i + 1) % len(ring)]
        l, r = hypot(x - a, y - b), hypot(c - x, e - y)
        n, k = ((y - b) / l, (a - x) / l), ((e - y) / r, (x - c) / r)
        s = d / (1 + n[0] * k[0] + n[1] * k[1])
        out.append((x + s * (n[0] + k[0]), y + s * (n[1] + k[1])))
    return out


def slope(m, points, tint=TILE):
    """A roof plane, turned to face the sky."""
    a, b, c = points[:3]
    up = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    p = points if up > 0 else points[::-1]
    m.tri(p[0], p[1], p[2], tint)
    if len(p) == 4:
        m.tri(p[0], p[2], p[3], tint)


def arched(m, w, s, z, width, h, tint, out=.12, frame=CREAM):
    if not m.detail:
        w.panel(s, z, width, h - width * .12, tint, out)
        return
    w.arch(s, z - .08, width + .24, h + .2, frame, out - .06, 6)
    w.arch(s, z, width, h, tint, out, 6)
    w.panel(s, z, .07, h - .05, frame, out + .03)
    w.panel(s, z + (h - width / 2) * .55, width, .09, frame, out + .04)


def sash(m, w, s, z, width, h, tint, out=.12):
    if m.detail:
        w.panel(s, z - .1, width + .22, h + .2, CREAM, out - .06)
    w.panel(s, z, width, h, tint, out)
    if m.detail:
        w.panel(s, z, .07, h, CREAM, out + .03)
        w.panel(s, z + h * .6, width, .09, CREAM, out + .04)


def pane(w, s, z):
    x, y = w.xy(s)
    return LAMP if occupied(x, y, z) else PANE


def triple(m, w, s):
    """Three round-headed lights on the top floor."""
    for i in (-1, 0, 1):
        arched(m, w, s + i * 1.22, F2 + 1.15, .8, 2.75, pane(w, s + i, F2))


def palladian(m, w, s):
    """An arch between two narrow lights on the first floor."""
    if m.detail:
        w.arch(s, F1 + .8, 2.05, 3.85, TRIM, .06, 8)
    arched(m, w, s, F1 + .95, 1.4, 3.35, pane(w, s, F1), .16)
    for i in (-1, 1):
        sash(m, w, s + i * 1.42, F1 + .95, .5, 1.95, PANE, .1)
        if m.detail:
            w.panel(s + i * 1.42, F1 + 3.3, .5, .6, CREAM, .1)


def arcade(m, w, s, width, h, z=.35, glow=None):
    """An open arch on the ground floor, drawn as a shaded recess."""
    tint = glow or SHADE
    if m.detail:
        w.arch(s, z, width, h, tint, .05, 8)
        w.panel(s, z, width * .45, h * .62, LAMP if occupied(s, w.a[0], w.a[1]) else PANE, .1)
        w.box(s, z + h, .4, .3, .45, TRIM)
    else:
        w.panel(s, z, width, h * .92, tint, .05)


def balusters(m, w, s, z, width, h=.62, out=.1):
    """Green balusters in a white rail."""
    w.panel(s, z, width, h, GREEN, out)
    if m.detail:
        n = max(2, round(width / .42))
        for i in range(n):
            w.panel(s + width * ((i + .5) / n - .5), z, .13, h, TRIM, out + .035)


def parapet(m, w, bays, z=TOP):
    """Low wall with a baluster panel over each bay."""
    w.box(w.length / 2, z, w.length, .4, RAIL - z, TRIM, -.2)
    step = w.length / bays
    for i in range(bays):
        balusters(m, w, step * (i + .5), z + .3, step - .9, out=.05)


def body(m):
    m.prism(BODY, 0, TOP, WHITE, DECK)
    front = m.walls(BODY)
    for w in front[2:7]:
        w.panel(w.length / 2, 0, w.length, TOP, FRONT, .02)
    for z, top, d in ((4.75, 5.05, .22), (5.05, F1, .42), (9.95, 10.22, .2), (10.22, F2, .4),
                      (15.05, 15.45, .22), (15.45, TOP, .62)):
        if m.detail or d > .3:
            m.prism(grow(BODY, d), z, top, TRIM)
    if m.detail:
        m.prism(grow(BODY, .15), 0, .5, TRIM)

    # Beach Road, two bays each side of the pedimented centre.
    w = front[4]
    for s in (2.05, 6.15, 18.45, 22.55):
        triple(m, w, s)
        palladian(m, w, s)
        arcade(m, w, s, 3, 3.9, glow=warm("9c8a68"))
    if m.detail:
        for s in (.15, 4.1, 20.5, 24.45):
            for z, h in ((.5, 4.2), (F1, 4.6), (F2, 4.5)):
                w.box(s, z, .5, .26, h, TRIM, .1)
    parapet(m, front[4], 6)

    # The canted pavilions at both ends.
    for w in (front[2], front[3], front[5], front[6]):
        mid = w.length / 2
        triple(m, w, mid)
        for i in (-1, 1):
            sash(m, w, mid + i * 1.15, F1 + 1, 1.5, 2.9, pane(w, mid + i, F1))
        arcade(m, w, mid, 3.4, 3.7)
        parapet(m, w, 1)
        if m.detail:
            for s in (.45, w.length - .45):
                for z, h in ((.5, 4.2), (F1, 4.6), (F2, 4.5)):
                    w.box(s, z, .7, .24, h, TRIM, .09)
    for w in (front[1], front[7]):
        w.box(w.length / 2, TOP, w.length, .4, RAIL - TOP, TRIM, -.2)

    # Verandahs along the sides and rear, over the lower wings.
    for w in (front[0], front[8], front[9]):
        n = 9 if w.length > 45 else 8
        for i in range(n):
            s = w.length * (i + .5) / n
            arcade(m, w, s, 3.2, 3.9)
            x, y = w.xy(s)
            arched(m, w, s, F1 + .3, 2.9, 3.9, SHADE, .06, TRIM)
            balusters(m, w, s, F1 + .3, 2.9, .85, .14)
            if occupied(x, y, 5):
                w.panel(s, F1 + 1.2, 1.1, 1.9, LAMP, .11)
            for k in (-1, 0, 1):
                arched(m, w, s + k * 1.45, F2 + 1.2, .9, 2.3,
                       LAMP if occupied(x + k, y, F2) else PANE, .12, TRIM)
            if m.detail:
                w.box(w.length * i / n + .3, .5, .55, .3, 14.6, TRIM, .1)
        parapet(m, w, n)


def pediment(m):
    """Projecting centre with superposed columns and a blank frieze."""
    half, y = 4.1, -.95
    m.box(0, y / 2, 4.75, 2 * half + .5, -y + .1, F1 - 4.65, FRONT)
    m.box(0, y / 2, 9.9, 2 * half + .5, -y + .1, F2 - 9.8, FRONT)
    m.box(0, y / 2 - .05, 14.4, 2 * half + .5, -y + .25, 1.3, FRONT)
    m.box(0, y / 2 - .15, 15.7, 2 * half + 1.1, -y + .75, .35, TRIM)
    w = m.wall((-half, 0), (half, 0))
    for z in (F1, F2):
        for side in (-1, 1):
            s = half + side * 2.05
            sash(m, w, s, z + .75, 1.2, 2.55, pane(w, s, z))
            for i in (-1, 1):
                sash(m, w, s + i * 1.25, z + .75, .42, 2.55, PANE)
            if m.detail:
                a, b, c = w.pt(s - 1.2, z + 3.45, .16), w.pt(s + 1.2, z + 3.45, .16), w.pt(s, z + 3.95, .16)
                m.tri(a, b, c, TRIM)
        for x in (-half, 0, half):
            if m.detail:
                m.box(x, y + .2, z, .66, .6, .85, TRIM)
                m.column(x, y + .2, z + .85, .25, 2.75, TRIM, 8, .21, cap=False)
                m.box(x, y + .2, z + 3.55, .62, .56, .4, TRIM)
            else:
                m.box(x, y + .2, z, .5, .5, 4, TRIM, top=False, bottom=False)
    # The gable runs back into the roof.
    a, z, peak, back = half + .55, 16.05, 18.75, 3.2
    front = y - .45
    m.tri((-a, front, z), (a, front, z), (0, front, peak), FRONT)
    for side in (-1, 1):
        slope(m, [(side * a, front, z), (0, front, peak), (0, back, peak), (side * a, back, z)], TRIM)
        if m.detail:
            m.beam((side * a, front - .05, z + .1), (0, front - .05, peak + .05), .17, TRIM, 4)
    if m.detail:
        m.quad((-a, front, z), (-a, back, z), (a, back, z), (a, front, z), TRIM)


def roofs(m):
    def rect(x, a, b):
        return [(-x, a), (x, a), (x, b), (-x, b)]
    m.prism(rect(18.4, 1.9, 46.2), 16.0, 20.2, TILE, cap=False, roof=rect(9.6, 10.6, 37.4))
    m.prism(rect(9.6, 10.6, 37.4), 20.2, 21.1, warm("b99c62"), cap=False)
    m.prism(rect(10.4, 9.8, 38.2), 21.1, 23.2, TILE, cap=False, roof=rect(6.6, 13.6, 34.4))
    m.prism(rect(6.6, 13.6, 34.4), 23.2, 24.1, TILE, cap=False, roof=[(0, 20.2), (0, 20.2), (0, 27.8), (0, 27.8)])
    m.prism(rect(10.45, 9.75, 38.25), 20.95, 21.12, RIDGE, cap=False)
    crest = rect(6.6, 13.6, 34.4)
    for (a, b), (c, d) in edges(crest):
        w = m.wall((a, b), (c, d))
        if m.detail:
            n = round(w.length / 1.1)
            for z in (23.35, 23.95):
                w.panel(w.length / 2, z, w.length, .07, IRON, 0)
                m.wall((c, d), (a, b)).panel(w.length / 2, z, w.length, .07, IRON, 0)
            for i in range(n):
                m.beam((*w.xy(w.length * i / n), 23.2), (*w.xy(w.length * (i + .5) / n), 24.05), .035, IRON, 3)
                m.beam((*w.xy(w.length * (i + .5) / n), 24.05), (*w.xy(w.length * (i + 1) / n), 23.2), .035, IRON, 3)
        m.column(a, b, 23.2, .1, 1.7, IRON, 4, 0)
    # Raised roofs over the two canted pavilions.
    for f in (-1, 1):
        q = [(-18.1, -4.2), (-13.9, 0), (-16.5, 2.6), (-20.7, -1.6)]
        q = [(f * x, y) for x, y in q][::f * -1]
        cx, cy = f * -17.3, -.8
        m.prism(q, TOP, 17.7, warm("b99c62"), cap=False)
        eave = grow(q, .45)
        for a, b in edges(eave):
            m.tri((*a, 17.7), (*b, 17.7), (cx, cy, 19.2), TILE)
        m.column(cx, cy, 19.1, .11, 1.5, IRON, 4, 0)
    # The flag is reduced to its two plain fields.
    m.column(0, 1.2, 17.9, .09, 9.6, TRIM, 5, .05)
    for z, tint in ((25.95, "d63b3f"), (25.2, "f6f3ec")):
        m.quad((.07, 1.2, z), (2.2, 1.35, z), (2.2, 1.35, z + .75), (.07, 1.2, z + .75), tint)
        m.quad((2.2, 1.36, z), (.07, 1.21, z), (.07, 1.21, z + .75), (2.2, 1.36, z + .75), tint)


def portico(m):
    """Cast-iron carriage porch, with a tiled roof inside a glazed fringe."""
    a, y0, y1 = 9.4, -6.9, -.45
    m.prism([(-a, y0), (a, y0), (a, y1), (-a, y1)], 4.15, 4.42, IRON, bottom=True)
    r = [(-a + .7, y0 + .7), (a - .7, y0 + .7), (a - .7, y1), (-a + .7, y1)]
    t = [(-a + 2.6, -3.2), (a - 2.6, -3.2), (a - 2.6, -1), (-a + 2.6, -1)]
    m.prism(r, 4.42, 5.35, TILE, roof=t)
    for x in (-7.8, -2.7, 2.7, 7.8):
        for y in ((y0 + .5, -3.4) if abs(x) > 5 else (y0 + .5,)):
            if m.detail:
                for d in (-.27, .27):
                    m.column(x + d, y, .12, .09, 4.05, IRON, 6, .07, cap=False)
                m.box(x, y, .12, .85, .35, .9, IRON)
                for d in (-1, 1):
                    m.beam((x + d * .27, y, 3.1), (x + d * 1.25, y, 4.12), .07, IRON, 4)
            else:
                m.box(x, y, 0, .4, .2, 4.2, IRON, top=False, bottom=False)
        if m.detail:
            m.column(x, y0 + .45, 4.42, .16, .5, IRON, 6, .32)
        m.light(x, -3.5, 3.5, 4.5, "ffc685")
    if m.detail:
        w = m.wall((-a + .3, y0 + .3), (a - .3, y0 + .3))
        for i in range(34):
            s = w.length * (i + .5) / 34
            m.beam(w.pt(s - .24, 4.42), w.pt(s + .24, 4.95), .025, IRON, 3)
        w.panel(w.length / 2, 4.93, w.length, .06, IRON, 0)
    m.box(0, -3.6, .02, 2 * a, 6.6, .1, PAVE, bottom=False)


def palm_court(m):
    """The two-storey L of suites, its stair pavilion and the lawn."""
    m.prism(PALM, 0, EAVE, WHITE, cap=False)
    x0, x1, xr = 55.3, 76, 65.65
    ys, yn, yi, yr = -13, 66.5, 43.1, 54.8
    slope(m, [(x0, ys, EAVE), (x1, ys, EAVE), (xr, -2.6, CREST)])
    slope(m, [(x1, ys, EAVE), (x1, yn, EAVE), (xr, yr, CREST), (xr, -2.6, CREST)])
    slope(m, [(xr, -2.6, CREST), (xr, yr, CREST), (x0, yi, EAVE), (x0, ys, EAVE)])
    slope(m, [(19.9, yi, EAVE), (x0, yi, EAVE), (xr, yr, CREST), (19.9, yr, CREST)])
    k = (CREST - EAVE) / (yn - yr)
    zb = CREST - k * (63 - yr)
    slope(m, [(31.7, yr, CREST), (xr, yr, CREST), (x1, yn, EAVE), (31.7, yn, EAVE)])
    slope(m, [(12.6, yr, CREST), (31.7, yr, CREST), (31.7, 63, zb), (12.6, 63, zb)])
    zs = CREST - k * (yr - 47.8)
    slope(m, [(12.6, 47.8, zs), (19.9, 47.8, zs), (19.9, yr, CREST), (12.6, yr, CREST)])
    # Gable wall by the rear range, and the taller wall below the short slope.
    m.quad((13, 62.2, EAVE), (13, yr, EAVE), (13, yr, CREST - .05), (13, 62.2, zb + .2), WHITE)
    m.quad((13, yr, EAVE), (13, 47.8, EAVE), (13, 47.8, zs - .05), (13, yr, CREST - .05), WHITE)
    m.quad((32, 62.2, EAVE), (13, 62.2, EAVE), (13, 62.2, zb + .2), (32, 62.2, zb + .2), WHITE)
    m.quad((31.7, yn, EAVE), (31.7, 63, EAVE), (31.7, 63, zb), (31.7, yn, EAVE + .01), WHITE)
    if m.detail:
        m.rail([(xr, -2.6, CREST), (xr, yr, CREST), (12.6, yr, CREST)], .16, RIDGE, 4)
        # Low roof lights and vents on the court side.
        for x in (24, 33, 42, 51):
            m.box(x, 49, 9.75, 1.5, 1.5, 1, TRIM)
        for y in (-2, 8, 30, 39):
            m.box(60.2, y, 9.75, 1.5, 1.5, 1, TRIM)
    skip = {8, 9}
    for i, w in enumerate(m.walls(PALM)):
        if i in skip or w.length < 5:
            continue
        n = max(1, round(w.length / 4))
        court = i in (0, 1)
        for j in range(n):
            s = w.length * (j + .5) / n
            x, y = w.xy(s)
            if i == 1 and 15.4 < y < 24:
                continue
            arcade(m, w, s, 2.7, 3.1, .2)
            if court:                    # open verandah over the arches
                w.panel(s, 4.35, 3.1, 2.75, SHADE, .05)
                w.panel(s, 4.4, 1.25, 2.1, LAMP if occupied(x, y, 4) else PANE, .1)
                w.panel(s, 6.55, 3.1, .55, CREAM, .13)
                balusters(m, w, s, 4.35, 3.1, .8, .14)
            else:
                for d in (-.8, .8):
                    sash(m, w, s + d, 4.75, .95, 2, LAMP if occupied(x + d, y, 4) else PANE)
            if m.detail:
                w.box(w.length * j / n + .25, 0, .45, .3, 7.4, TRIM, .1)
        w.box(w.length / 2, 3.75, w.length, .4, .35, TRIM, .1)
        w.box(w.length / 2, EAVE - .45, w.length, .4, .4, TRIM, .1)

    # Stair pavilion: open loggia over an archway, with a gable to the court.
    m.prism(STAIR, 0, 4.1, WHITE)
    m.box(48.4, 19.7, 3.75, .5, 8.4, .4, TRIM)
    w = m.wall((48.4, 23.7), (48.4, 15.7))
    w.arch(4, .1, 3.4, 3.3, SHADE, .05, 8 if m.detail else 3)
    balusters(m, w, 4, 4.25, 6.6, .85, .02)
    m.quad((51.5, 23.4, 4.1), (51.5, 16, 4.1), (51.5, 16, 8), (51.5, 23.4, 8), SHADE)
    for y in (16.1, 17.2, 22.2, 23.3):
        m.box(48.75, y, 4.1, .5, .5, 3.9, TRIM, top=False, bottom=False)
    for y in (16.1, 23.3):
        m.box(52.3, y, 4.1, .5, .5, 3.9, TRIM, top=False, bottom=False)
    m.box(52.2, 19.7, 7.9, 7.9, 8.2, .4, TRIM)
    m.tri((48, 24.3, 8.3), (48, 15.1, 8.3), (48, 19.7, 10.6), TRIM)
    for y in (15.1, 24.3):
        slope(m, [(47.6, y, 8.25), (61.5, y, 8.25), (61.5, 19.7, 10.7), (47.6, 19.7, 10.7)])

    # Lawn, cross path and palms.
    m.box(39.2, -11.6, .02, 31.6, 2, .5, leaf("4f7a48"), bottom=False)
    for y, d in ((3.9, 25), (32.1, 21)):
        m.box(38, y, .02, 28, d, .1, "6f9452", bottom=False)
    for x in (27, 34.5, 42, 49):
        for y in (-5.5, 13, 25, 39):
            m.tree(x, y, .1, 13.5 if (x + y) % 2 else 11.5, "palm")
    for x in (23.5, 52.5):
        for y in (-7, 4, 34):
            m.tree(x, y, .1, 5.5, "plumeria")


def rear(m):
    """Three storeys of open galleries under one tiled skirt roof."""
    m.prism(REAR, 0, BACK, WHITE, cap=False)
    m.prism(grow(REAR, .65), BACK, 16, TILE, cap=DECK, roof=grow(REAR, -4.1))
    m.prism(grow(REAR, .66), BACK - .2, BACK + .02, TRIM, cap=False)
    for i, w in enumerate(m.walls(REAR)):
        if i == 0 or w.length < 5:
            continue
        n = max(1, round(w.length / 4.6))
        for j in range(n):
            s = w.length * (j + .5) / n
            x, y = w.xy(s)
            arcade(m, w, s, 3.1, 3.7, .2)
            for z, h in ((4.8, 3.2), (9.1, 3.2)):
                w.panel(s, z, 3.4, h, SHADE, .05)
                w.panel(s, z, 1.4, 2.3, LAMP if occupied(x, y, z) else PANE, .1)
                w.panel(s, z + h - .8, 3.4, .8, CREAM, .13)
                balusters(m, w, s, z, 3.4, .8, .14)
            if m.detail:
                w.box(w.length * j / n + .28, 0, .5, .3, BACK - .3, TRIM, .1)
        for z in (4.35, 8.65):
            w.box(w.length / 2, z, w.length, .42, .36, TRIM, .1)
    for y in (58, 74, 90, 106):
        for x in (-16, 1.5):
            m.box(x, y, 15.6, 2, 2, 1.5, TRIM, bottom=False)
            if m.detail:
                m.box(x, y, 17.1, 2.6, 2.6, .25, TRIM)


def garden(m):
    """Two palms beside the carriage porch, clear of the hotel drive."""
    for x in (-11.5, 11.5):
        m.box(x, -4.6, .02, 2.2, 3.4, .5, leaf("47734a"), bottom=False)
        m.tree(x, -4.8, .3, 11, "palm")


def build(m):
    body(m)
    pediment(m)
    roofs(m)
    portico(m)
    palm_court(m)
    rear(m)
    garden(m)
