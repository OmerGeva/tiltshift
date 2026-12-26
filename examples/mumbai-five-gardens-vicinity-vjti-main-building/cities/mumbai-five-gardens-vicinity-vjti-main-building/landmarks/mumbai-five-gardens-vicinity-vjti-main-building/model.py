"""VJTI main building, H R Mahajani Marg, Matunga. The street is on -Y."""
from math import pi, sin
from art import clay, glass, metal, pavers, rectangle, warm


PLACE = dict(
    name="VJTI Main Building", at=[72.85655513, 19.02219352], angle=77.6,
    group="attraction", view=[0, -3, 8, 18.95, 57, -48], detail=54,
    replace=[[[-43.2, -7.6], [-32, -7.6], [-32, -10.2], [-23.6, -10.2], [-23.6, -8.6], [-6.1, -8.6],
              [-6.1, -16.6], [6.1, -16.6], [6.1, -8.6], [23.6, -8.6], [23.6, -10.2], [32, -10.2],
              [32, -7.6], [43.6, -7.6], [43.6, -2.4], [32, -2.4], [32, 13.8], [20.5, 13.8],
              [20.5, 6.6], [-20.5, 6.6], [-20.5, 13.8], [-32, 13.8], [-32, -2.4], [-43.2, -2.4]]],
    lot=dict(
        ground=[[-43.7, -25], [43.9, -25], [43.9, -1.9], [32.6, -1.9], [32.6, 14.3], [19.9, 14.3],
                [19.9, 7.2], [-19.9, 7.2], [-19.9, 14.3], [-32.6, 14.3], [-32.6, -1.9], [-43.7, -1.9]],
        driveway=dict(path=[[0, -13.7], [9, -14], [17, -16.5], [22.5, -20.5], [25, -25]], width=4.6, color="a18f7e")))

WALL = "ecd8ca"
TRIM = "f6f0e6"
SHADE = "d8c4b5"
CREAM = "ead9a8"
STONE = "6f665f"
RECESS = "4c423d"
DECK = "a9a297"
PANE = glass("3b454b")
LAMP = warm("8f7f69")
BAR = "e9e4da"
TILE = clay("a9573f")
RIDGE = clay("8b4433")
DOME = "b9604c"
PAVING = pavers("a18f7e")

EAVE, TOP = 12.0, 12.7
FRONT, BACK, REAR = -8.6, 6.6, 13.8
CENTRE = (0, -4.0)
CORE = [(-32, -10.2), (-23.6, -10.2), (-23.6, FRONT), (-6.1, FRONT), (-6.1, -10.7), (6.1, -10.7),
        (6.1, FRONT), (23.6, FRONT), (23.6, -10.2), (32, -10.2), (32, REAR), (20.5, REAR), (20.5, BACK),
        (-20.5, BACK), (-20.5, REAR), (-32, REAR)]


def occupied(face, bay, floor):
    return (face * 7 + bay * 5 + floor * 11 + bay * floor * 3) % 13 < 3


def arched(m, w, s, lit, width=2.0):
    """Ground floor opening with a moulded round head and a fanlight."""
    n = 10 if m.detail else 4
    w.arch(s, 1.35, width + .72, 4.15, TRIM, .05, n)
    w.arch(s, 1.35, width, 3.78, LAMP if lit else PANE, .1, n)
    if m.detail:
        for t in (-width / 6, width / 6):
            w.panel(s + t, 2.0, .06, 2.15, BAR, .13)
        for z in (3.05, 4.12):
            w.panel(s, z, width, .07, BAR, .13)
        for a in (.25, .5, .75):
            r = width * .47
            m.beam(w.pt(s, 4.15, .13), w.pt(s + r * (1 - 2 * a) * 1.1, 4.15 + r * sin(pi * a), .13), .035, BAR, 3)
        for t in (-1, 1):
            w.box(s + t * (width / 2 + .2), 3.95, .46, .2, .2, TRIM, .06)
        rail(m, w, s, 1.3, width, .65)


def rail(m, w, s, z, width, h):
    w.panel(s, z, width, h, SHADE, .14)
    w.box(s, z + h, width + .1, .2, .1, TRIM, .14)
    n = round(width / .24)
    for i in range(n):
        w.panel(s - width / 2 + (i + .5) * width / n, z, .12, h, TRIM, .18)


def upper(m, w, s, lit, width=1.7):
    """Rectangular first floor window standing on a small balustrade."""
    w.panel(s, 6.3, width + .34, 3.35, TRIM, .05)
    w.panel(s, 6.45, width, 3.05, LAMP if lit else PANE, .1)
    if m.detail:
        for t in (-width / 6, width / 6):
            w.panel(s + t, 7.2, .055, 2.3, BAR, .13)
        w.panel(s, 8.7, width, .06, BAR, .13)
        rail(m, w, s, 6.4, width, .72)


def pilaster(m, w, s, width=.62, depth=.3):
    w.box(s, .95, width, depth, 9.0, WALL, .04)
    w.box(s, 9.85, width + .16, depth + .14, .5, TRIM, .04)
    if m.detail:
        w.box(s, .95, width + .16, depth + .12, .35, TRIM, .04)
        for t in (-1, 1):
            w.panel(s + t * width * .42, 9.88, .24, .24, SHADE, .27)


def bands(m, w, top=TOP, front=True):
    """Plinth, string course, entablature and parapet along one wall."""
    s, n = w.length / 2, w.length
    w.box(s, 0, n + .24, .24, .95, STONE, 0)
    w.box(s, 5.72, n + .2, .3, .26, TRIM, .04)
    w.box(s, top - 2.35, n + .16, .26, .3, TRIM, .02)
    w.box(s, top - 1.0, n + .9, .9, .3, TRIM, .03)
    w.box(s, top - .7, n, .36, .7, SHADE, -.18, TRIM)
    if m.detail and front:
        k = max(1, round(n / .62))
        for i in range(k):
            w.box((i + .5) * n / k, top - 1.25, .28, .34, .25, TRIM, .12, False)


def bay_row(m, w, bays, face):
    for i, s in enumerate(bays):
        arched(m, w, s, occupied(face, i, 0))
        upper(m, w, s, occupied(face, i, 1))


def core(m):
    m.prism(CORE, 0, EAVE, WALL, DECK)
    for j, w in enumerate(m.walls(CORE)):
        bands(m, w, front=j < 9)
        n = w.length
        if j in (2, 6):
            bay_row(m, w, [n * (i + .5) / 5 for i in range(5)], j)
            for i in range(1, 5):
                pilaster(m, w, n * i / 5)
        elif j in (0, 8):
            bay_row(m, w, [n / 2 - 1.42, n / 2 + 1.42], j)
            for s in (.5, 1.28, n - 1.28, n - .5):
                pilaster(m, w, s, .6, .4)
        elif j in (9, 15):
            # The connecting passage meets these ends nearer the street.
            for i, s in enumerate((10.3, 14.2, 18.1, 22.0)):
                rear_bay(m, w, s if j == 9 else n - s, occupied(j, i, 0), occupied(j, i, 1))
        elif j in (10, 14):
            for i in range(3):
                rear_bay(m, w, n * (i + .5) / 3, occupied(j, i, 0), occupied(j, i, 1))
        elif j == 12:
            for i in range(11):
                rear_bay(m, w, n * (i + .5) / 11, occupied(j, i, 0), occupied(j, i, 1))
        elif j in (11, 13):
            for i in range(2):
                rear_bay(m, w, n * (i + .5) / 2, occupied(j, i, 0), occupied(j, i, 1))


def rear_bay(m, w, s, low, high):
    """Plain courtyard windows, one above the other."""
    for z, h, lit in ((1.7, 2.9, low), (6.9, 2.6, high)):
        w.panel(s, z - .14, 1.76, h + .28, TRIM, .05)
        w.panel(s, z, 1.45, h, LAMP if lit else PANE, .1)
        if m.detail:
            w.panel(s, z, .07, h, BAR, .13)
            w.panel(s, z + h * .66, 1.45, .07, BAR, .13)


def links(m):
    """Lower passages that join the building to the blocks on both sides."""
    for side, x0, x1 in ((-1, -43.2, -32), (1, 32, 43.6)):
        ring = [(x0, -7.6), (x1, -7.6), (x1, -2.4), (x0, -2.4)]
        m.prism(ring, 0, 10.7, WALL, DECK)
        for k, w in enumerate(m.walls(ring)):
            if k == (1 if side < 0 else 3):
                continue
            bands(m, w, 11.4, k == 0)
            for i in range(3 if k in (0, 2) else 0):
                s = w.length * (i + .5) / 3
                if k:
                    rear_bay(m, w, s, occupied(20 + side, i, 0), False)
                else:
                    arched(m, w, s, occupied(23 + side, i, 0))
                    w.panel(s, 6.4, 2.04, 2.35, TRIM, .05)
                    w.panel(s, 6.5, 1.7, 2.1, LAMP if occupied(23 + side, i, 1) else PANE, .1)
                    if m.detail:
                        w.panel(s, 6.5, .06, 2.1, BAR, .13)


def roofs(m):
    e, ridge = EAVE + .15, 15.3
    south, north, mid = FRONT + 1.7, BACK - .5, -.6
    for a, b in ((-26.25, -5.9), (5.9, 26.25)):
        m.quad((a, south, e), (b, south, e), (b, mid, ridge), (a, mid, ridge), TILE)
        m.quad((b, north, e), (a, north, e), (a, mid, ridge), (b, mid, ridge), TILE)
        m.beam((a, mid, ridge), (b, mid, ridge), .14, RIDGE, 5 if m.detail else 3)
    # Tiles continue behind the dome's square base.
    m.quad((5.9, north, e), (-5.9, north, e), (-5.9, 2.6, 13.75), (5.9, 2.6, 13.75), TILE)
    for x in (-26.25, 26.25):
        base = [(x - 5.1, -8.1), (x + 5.1, -8.1), (x + 5.1, 13.2), (x - 5.1, 13.2)]
        lo, hi = (x, -3.6, ridge), (x, 8.7, ridge)
        c = [(*p, e) for p in base]
        m.tri(c[0], c[1], lo, TILE)
        m.quad(c[1], c[2], hi, lo, TILE)
        m.tri(c[2], c[3], hi, TILE)
        m.quad(c[3], c[0], lo, hi, TILE)
        m.beam(lo, hi, .14, RIDGE, 5 if m.detail else 3)
        if m.detail:
            for p, q in ((c[0], lo), (c[1], lo), (c[2], hi), (c[3], hi)):
                m.beam(p, q, .12, RIDGE, 4)


def dome(m):
    x, y = CENTRE
    def octagon(w, d, c):
        return [(x - w + c, y - d), (x + w - c, y - d), (x + w, y - d + c), (x + w, y + d - c),
                (x + w - c, y + d), (x - w + c, y + d), (x - w, y + d - c), (x - w, y - d + c)]
    m.prism(octagon(5.95, 6.55, 1.5), EAVE, 15.55, WALL, DECK)
    m.prism(octagon(6.3, 6.9, 1.6), 15.2, 15.55, TRIM, DECK, bottom=True)
    for w in m.walls(octagon(5.95, 6.55, 1.5)):
        w.box(w.length / 2, 15.55, w.length, .3, .6, WALL, -.15, TRIM)
    n = 32 if m.detail else 16
    m.lathe(x, y, [(5.6, 15.5), (5.6, 16.75), (5.85, 16.85), (5.85, 17.1), (5.3, 17.15), (5.3, 17.5)], TRIM, n)
    m.dome(x, y, 17.5, 5.3, 4.1, DOME, n, 8 if m.detail else 5)
    m.column(x, y, 21.5, .5, .35, TRIM, 8, .32)
    m.column(x, y, 21.85, .13, 1.25, metal("8a7a5c"), 6, .03)
    if m.detail:
        m.ellipsoid(x, y, 22.2, .24, .24, .24, metal("8a7a5c"), 8, 4)


def loggia(m):
    """Two open storeys behind the porch, with cream columns and a balcony."""
    w = m.wall((-6.1, -10.7), (6.1, -10.7))
    s = w.length / 2
    w.panel(s, .95, 8.2, 4.45, RECESS, .03)
    w.panel(s, 6.25, 8.2, 3.6, RECESS, .03)
    w.panel(s, .95, 2.4, 3.0, LAMP, .06)
    w.panel(s + 1.9, 6.6, 1.3, 2.6, LAMP, .06)
    w.box(s, 5.35, 8.9, .9, .75, TRIM, .3)
    w.box(s, 7.0, 8.2, .22, .14, TRIM, .55)
    if m.detail:
        for i in range(27):
            w.box(s - 4 + 8 * i / 26, 6.1, .13, .13, .9, TRIM, .55, False)
        for z in (.95, 6.1):
            for t in (-3.7, -2.4, 2.4, 3.7):
                a, b = w.xy(s + t, .24)
                m.column(a, b, z, .2, 4.3 if z < 1 else 3.7, CREAM, 8, .17, False)
    else:
        w.panel(s, 6.1, 8.2, .9, SHADE, .55)
    for i in range(3):
        w.box(s, .3 * i, 5.4, 1.5 - .45 * i, .3, STONE, .6 - .2 * i)


def portico(m):
    """Carriage porch: broad corner piers, two Ionic columns and a pediment."""
    y0, y1, half = -16.6, -10.7, 5.75
    for x in (-4.95, 4.95):
        for y, d in ((y0 + .85, 1.6), (y1 - .3, .7)):
            m.box(x, y, 0, 1.9, d + .3, 1.0, STONE, bottom=False)
            m.box(x, y, 1.0, 1.78, d + .16, .35, TRIM, bottom=False)
            m.box(x, y, 1.35, 1.6, d, 8.35, TRIM, bottom=False, top=False)
            m.box(x, y, 9.7, 1.76, d + .16, .6, TRIM)
    n = 16 if m.detail else 8
    for x in (-2.95, 2.95):
        y = y0 + .85
        m.box(x, y, 0, 1.6, 1.6, 1.0, STONE, bottom=False)
        m.lathe(x, y, [(.78, 1.0), (.78, 1.3), (.64, 1.4), (.62, 4.5), (.52, 9.7)], TRIM, n)
        m.box(x, y, 9.98, 1.35, 1.25, .32, TRIM)
        if m.detail:
            for t in (-.62, .62):
                m.beam((x + t, y - .62, 9.88), (x + t, y + .62, 9.88), .25, TRIM, 8)
                m.tri((x + t - .1, y - .64, 9.8), (x + t + .1, y - .64, 9.8), (x + t, y - .64, 9.98), SHADE)
    mid, depth = (y0 + y1) / 2, y1 - y0
    m.box(0, mid, 10.3, 2 * half, depth, 1.45, TRIM, top=False)
    m.box(0, mid - .1, 11.05, 2 * half + .2, depth + .1, .14, SHADE, top=False)
    m.box(0, mid - .2, 11.75, 2 * half + 1.0, depth + .8, .3, TRIM)
    if m.detail:
        w = m.wall((-half, y0), (half, y0))
        for i in range(24):
            w.box((i + .5) * w.length / 24, 11.52, .24, .3, .23, TRIM, .12, False)
        for a, b in (((-half, y1), (-half, y0)), ((half, y0), (half, y1))):
            w = m.wall(a, b)
            for i in range(12):
                w.box((i + .5) * w.length / 12, 11.52, .24, .3, .23, TRIM, .12, False)
    e, z, peak, f = half + .5, 12.05, 14.55, y0 - .6
    m.tri((-e, y0 + .1, z), (e, y0 + .1, z), (0, y0 + .1, peak), WALL)
    for s in (-1, 1):
        a, b = (s * e, z), (0, peak)
        # Raking cornice, then the tiled slope behind it.
        lo = [(a[0], f, a[1]), (b[0], f, b[1]), (b[0], f, b[1] + .36), (a[0], f, a[1] + .36)]
        back = [(p[0], y0 + .5, p[2]) for p in lo]
        m.quad(*(lo[::-1] if s > 0 else lo), TRIM) if s < 0 else m.quad(lo[1], lo[0], lo[3], lo[2], TRIM)
        under = (lo[0], lo[1], back[1], back[0])
        m.quad(*(under[::-1] if s < 0 else under), SHADE)
        cover = (lo[3], lo[2], back[2], back[3])
        m.quad(*(cover if s < 0 else cover[::-1]), TRIM)
        m.quad(*((lo[0], lo[3], back[3], back[0]) if s > 0 else (lo[3], lo[0], back[0], back[3])), TRIM)
        slope = ((a[0], y0 + .5, z + .3), (0, y0 + .5, peak + .3), (0, -9.9, peak + .3), (a[0], -9.9, z + .3))
        m.quad(*(slope if s < 0 else slope[::-1]), TILE)
        edge = ((a[0], y0 + .5, z), (a[0], y0 + .5, z + .3), (a[0], -9.9, z + .3), (a[0], -9.9, z))
        m.quad(*(edge[::-1] if s < 0 else edge), TRIM)
    m.beam((0, y0 + .4, peak + .33), (0, -9.9, peak + .33), .13, RIDGE, 4)
    # A plain roundel stands in for the carved crest.
    w = m.wall((-half, y0 + .1), (half, y0 + .1))
    if m.detail:
        c = w.pt(half, 13.05, .08)
        for i in range(16):
            p = [w.pt(half + .55 * sin(pi * j / 8 + pi / 2), 13.05 + .55 * sin(pi * j / 8), .08) for j in (i, i + 1)]
            m.tri(c, p[0], p[1], TRIM)
    m.light(0, -13.6, 4.8, 7, "ffd29a")


def grounds(m):
    """The crescent drive through the porch. Paving stays flat."""
    for s in (-1, 1):
        path = [(0, -13.7), (9, -14), (17, -16.5), (22.5, -20.5), (25, -25)]
        sides = []
        for i, (x, y) in enumerate(path):
            a, b = path[max(0, i - 1)], path[min(len(path) - 1, i + 1)]
            if i in (0, len(path) - 1):
                nx, ny = (0, 1) if i == 0 else (1, 0)
            else:
                dx, dy = b[0] - a[0], b[1] - a[1]
                k = (dx * dx + dy * dy) ** .5
                nx, ny = -dy / k, dx / k
            sides.append(((s * (x + 2.3 * nx), y + 2.3 * ny, .06), (s * (x - 2.3 * nx), y - 2.3 * ny, .06)))
        for (a, b), (c, d) in zip(sides, sides[1:]):
            m.quad(*((b, d, c, a) if s > 0 else (a, c, d, b)), PAVING)
    for x, y, h, kind in ((-14.5, -21.5, 8, ""), (13, -21.8, 7.5, ""), (-37.5, -16, 8.5, ""), (37, -17, 8, ""),
                          (-6.5, -21, 5, "palm"), (6, -21.5, 5.5, "palm")):
        m.tree(x, y, 0, h, kind)


def build(m):
    core(m)
    links(m)
    roofs(m)
    dome(m)
    loggia(m)
    portico(m)
    grounds(m)
