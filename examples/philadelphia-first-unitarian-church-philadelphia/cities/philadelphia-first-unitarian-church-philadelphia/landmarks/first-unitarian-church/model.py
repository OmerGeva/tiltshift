"""First Unitarian Church of Philadelphia. Chestnut Street is on the negative Y side."""
from math import cos, sin, pi, tau
from art import ashlar, glass, leaf, metal, shingle, standing_seam, warm

WALLS = [(-8.1, -18.2), (8.1, -18.2), (8.1, -5.6), (11.3, -5.6), (11.3, 5.8), (8.2, 5.8), (8.2, 8.8),
         (17, 8.8), (17, 29.8), (-4.7, 29.8), (-4.7, 17.1), (-9.4, 15), (-10.6, 12.7), (-11.5, 7),
         (-11.5, -5.6), (-8.1, -5.6)]
PLACE = dict(
    name="First Unitarian Church of Philadelphia",
    at=[-75.17638934, 39.95266084], angle=-9.5, group="attraction",
    view=[1.5, -1, 7, 19.6, 57, -13], detail=60,
    replace=[WALLS],
    lot=dict(ground=[(-9.2, -19.7), (17.4, -19.7), (17.4, 30.3), (-5.2, 30.3), (-5.2, 18), (-11.9, 16),
                     (-11.9, -7.2), (-9.2, -7.2)], surface="plaza"),
)

STONE = ashlar("cbbb9e")
PALE = "ddd0b6"
EDGE = "b5a486"
ROOF = shingle("a2614a")
PORCH = shingle("96594a")
REAR = shingle("8a5b50")
MAROON = "74292f"
FLASH = "dedbd2"
COPPER = standing_seam("86bcac")
WHITE = "dcdad3"
PANE = glass("2f3c48")
BLUE = glass("4b6687")
LEADED = warm("6d86a6")
DARK = metal("2d2a2c")
AMBER = warm("d79a55")


def poly(w, pts, out, tint):
    """A convex face on a wall. Points are (along, height), counterclockwise from outside."""
    p = [w.pt(s, z, out) for s, z in pts]
    for i in range(1, len(p) - 1):
        w.model.tri(p[0], p[i], p[i + 1], tint)


def slab(w, pts, out, depth, tint, cap=None):
    """The same face as a solid block, `depth` deep, without its hidden back."""
    poly(w, pts, out, tint)
    n = len(pts)
    for i in range(n):
        a, b = pts[i], pts[(i + 1) % n]
        if a[1] < .1 and b[1] < .1:
            continue
        up = b[0] < a[0]
        w.model.quad(w.pt(*a, out), w.pt(*a, out - depth), w.pt(*b, out - depth), w.pt(*b, out),
                     (cap or tint) if up else tint)


def disc(w, s, z, r, out, tint, n):
    poly(w, [(s + r * cos(tau * i / n), z + r * sin(tau * i / n)) for i in range(n)], out, tint)


def opening(s, z, width, h, rise, n, pointed=False):
    """Outline of a window with a low cambered head, or a pointed one."""
    half = width / 2
    pts = [(s - half, z), (s + half, z)]
    for i in range(n + 1):
        t = 1 - 2 * i / n
        k = 1 - abs(t) ** 1.7 if pointed else 1 - t * t
        pts.append((s + half * t, z + h - rise + rise * k))
    return pts


def window(m, w, s, z, width, h, light=False, rise=None, pointed=False, out=.03, pane=PANE):
    rise = rise if rise is not None else width * (.62 if pointed else .2)
    n = (8 if pointed else 6) if m.detail else (4 if pointed else 2)
    if m.detail:
        poly(w, opening(s, z - .12, width + .5, h + .42, rise + .1, n, pointed), out, PALE)
        poly(w, opening(s, z, width + .1, h + .06, rise, n, pointed), out + .03, MAROON)
    poly(w, opening(s, z, width - .1, h - .05, rise, n, pointed), out + .06, AMBER if light else pane)
    if m.detail:
        w.panel(s, z, .09, h - .1, MAROON, out + .09)
        for k in range(1, 4):
            w.panel(s, z + (h - rise) * k / 3.4, width - .1, .05, MAROON, out + .085)
        w.box(s, z - .25, width + .55, .26, .16, PALE, out + .08)


def cornice(m, w, z, s0=0, s1=None):
    """Stone band, dentil blocks and the dark painted gutter."""
    s1 = w.length if s1 is None else s1
    s, n = (s0 + s1) / 2, max(1, round((s1 - s0) / 1.15))
    w.box(s, z - .17, s1 - s0 + .5, .56, .19, MAROON, .22)
    if m.detail:
        w.box(s, z - .62, s1 - s0, .2, .13, PALE, .06)
        for i in range(n):
            w.box(s0 + (s1 - s0) * (i + .5) / n, z - .45, .32, .34, .28, EDGE, .13)


def ridge_x(m, x0, x1, y, half, eave, peak, tint, lip=.2):
    """Roof with a ridge along X."""
    e = eave - (peak - eave) / half * lip
    m.quad((x0, y - half - lip, e), (x1, y - half - lip, e), (x1, y, peak), (x0, y, peak), tint)
    m.quad((x1, y + half + lip, e), (x0, y + half + lip, e), (x0, y, peak), (x1, y, peak), tint)


def ridge_y(m, y0, y1, x, half, eave, peak, tint, lip=.2):
    """Roof with a ridge along Y."""
    e = eave - (peak - eave) / half * lip
    m.quad((x - half - lip, y1, e), (x - half - lip, y0, e), (x, y0, peak), (x, y1, peak), tint)
    m.quad((x + half + lip, y0, e), (x + half + lip, y1, e), (x, y1, peak), (x, y0, peak), tint)


def gable(m, w, half, eave, peak, base=0, steps=9, depth=.75, sides=(-1, 1)):
    """Stone end wall that stands a little above its roof, with stepped copings."""
    s = w.length / 2
    left = [(s - half, eave + .35)] if -1 in sides else [(s, base)]
    slab(w, [(left[0][0], base), (s + half, base), (s + half, eave + .35), (s, peak + .42)] +
         (left if -1 in sides else []), 0, depth, STONE, PALE)
    if m.detail:
        rise = (peak - eave) / steps
        for side in sides:
            for i in range(steps - 1):
                t = (i + .5) / steps
                w.box(s + side * half * (1 - t), eave + .18 + rise * i, half / steps + .1, depth + .16,
                      rise * .72 + .2, PALE, .08 - depth / 2)
            w.box(s + side * (half - .06), eave - .5, .62, depth + .3, .55, PALE, .06 - depth / 2)


def nave(m):
    ring = [(-8.05, -14.5), (8.05, -14.5), (8.05, 14.5), (-8.05, 14.5)]
    m.prism(ring, 0, 7.6, STONE, cap=False)
    a = [(-8.42, -14.8, 7.7), (8.42, -14.8, 7.7), (8.42, 14.8, 7.7), (-8.42, 14.8, 7.7)]
    s, n = (0, -6.65, 17.2), (0, 6.65, 17.2)
    m.tri(a[0], a[1], s, ROOF)
    m.quad(a[1], a[2], n, s, ROOF)
    m.tri(a[2], a[3], n, ROOF)
    m.quad(a[3], a[0], s, n, ROOF)
    south, east, north, west = m.walls(ring)
    # The front gable interrupts the gutter.
    for s0, s1 in ((0, 3.3), (12.8, 16.1)):
        cornice(m, south, 7.7, s0, s1)
    for wall, parts in ((east, ((0, 8.7), (20.5, 24.2))), (west, ((21.4, 29),))):
        for s0, s1 in parts:
            cornice(m, wall, 7.7, s0, s1)
    for i, t in enumerate((3.15, 6.7)):
        window(m, east, t, 2, 1.45, 4.5, light=i == 1)
        window(m, west, 29 - t, 2, 1.45, 4.5)
    window(m, east, 21.7, 2, 1.45, 4.5)
    # Stepped buttress between the paired side windows.
    for wall, t in ((east, 4.95), (west, 24.05)):
        for h, d in ((3.1, 1.25), (4.6, .9), (5.9, .5)) if m.detail else ((4.6, 1),):
            wall.box(t, 0, .8, d, h, STONE, d / 2, PALE)
    if m.detail:
        for wall, t in ((east, .4), (east, 5.6), (west, 28.6)):
            wall.box(t, .2, .13, .13, 7.2, WHITE, .12)


def monitor(m):
    """Copper skylight along the crown of the roof."""
    for x in (-1.9, 1.9):
        m.quad(*[(x, y, z) for y, z in (((-6.5, 14.8), (6.5, 14.8), (6.5, 16.1), (-6.5, 16.1)) if x > 0 else
                                        ((6.5, 14.8), (-6.5, 14.8), (-6.5, 16.1), (6.5, 16.1)))], glass("4a5a5c"))
        if m.detail:
            for i in range(14):
                m.box(x, -6.4 + i * .985, 14.85, .1, .1, 1.25, COPPER)
    for y, k in ((-6.5, 1), (6.5, -1)):
        p = [(-1.9, y, 14.8), (1.9, y, 14.8), (1.9, y, 16.1), (0, y, 17.2), (-1.9, y, 16.1)][::k]
        for i in range(1, 4):
            m.tri(p[0], p[i], p[i + 1], COPPER)
    ridge_y(m, -6.7, 6.7, 0, 1.9, 16.13, 17.27, COPPER, .15)


def flashing(m):
    for x in (-1, 1):
        for a, b in (((x * 1.9, .1, 15.12), (x * 7.8, -5.31, 8.45)), ((x * 1.9, .1, 15.12), (x * 7.8, 5.51, 8.45)),
                     ((0, -8.5, 15.1), (x * 4.6, -13.34, 9.46)), ((0, 8.5, 15.1), (x * 4.5, 13.3, 9.46))):
            m.beam(a, b, .13, FLASH, 4)


def rose(m, w, s, z):
    n = 28 if m.detail else 12
    disc(w, s, z, 2.3, .07, PALE, n)
    disc(w, s, z, .98, .12, glass("55636e"), 18 if m.detail else 8)
    for i in range(10):
        a = tau * i / 10 + pi / 10
        disc(w, s + 1.42 * cos(a), z + 1.42 * sin(a), .4, .12, LEADED if i % 3 == 0 else BLUE, 10 if m.detail else 5)
        if m.detail:
            a += pi / 10
            disc(w, s + 1.96 * cos(a), z + 1.96 * sin(a), .17, .12, BLUE, 6)
    if m.detail:
        for i in range(17):
            a, b = pi * (i + .06) / 17, pi * (i + .94) / 17
            poly(w, [(s + r * cos(t), z + r * sin(t)) for r, t in
                     ((2.45, b), (2.45, a), (3 + .14 * (i % 2), a), (3 + .14 * (i % 2), b))], .1, EDGE)


def front(m):
    ridge_y(m, -14.1, -6, 0, 4.6, 9.4, 15.05, ROOF)
    for x in (-1, 1):   # wall between the hipped eave and the gable eave
        w = m.wall((4.55, -14.3), (4.55, -12)) if x > 0 else m.wall((-4.55, -12), (-4.55, -14.3))
        w.panel(w.length / 2, 7.6, w.length, 1.8, STONE, 0)
    w = m.wall((-4.75, -14.7), (4.75, -14.7))
    gable(m, w, 4.75, 9.3, 15.05, 6)
    rose(m, w, 4.75, 9.15)
    # Corbelled ledge beneath the bell turret.
    w.box(4.75, 13.25, 3.2, 1.05, .5, PALE, -.2)
    w.box(4.75, 13.75, 2.5, 1, .55, STONE, -.3)
    if m.detail:
        for i in range(7):
            w.box(3.4 + i * .45, 12.6, .24, .5, .66, EDGE, .1)
    y = -13.95
    m.box(0, y, 14.2, 1.95, 1.5, .85, STONE, top=PALE)
    m.box(0, y, 15.05, 1.35, 1.35, 1.3, STONE)
    m.box(0, y, 16.3, 1.62, 1.62, .15, PALE)
    m.box(0, y, 16.4, .7, .7, 1, DARK)
    for i in (-.5, .5):
        for j in (-.5, .5):
            m.box(i, y + j, 16.4, .36, .36, 1, STONE)
    if m.detail:
        for z in (15.35, 15.8):
            m.box(0, y, z, 1.48, 1.48, .12, PALE)
        for a in range(4):   # low arches over the belfry openings
            c, s = cos(a * pi / 2), sin(a * pi / 2)
            m.box(.55 * c, y + .55 * s, 17.12, .27, .7, .28, STONE, a * pi / 2)
    m.box(0, y, 17.38, 1.95, 1.95, .2, PALE)
    for i, k in enumerate((1.6, 1.15, .7)):
        m.box(0, y, 17.58 + i * .2, k, k, .2, STONE)
    m.column(0, y, 18.18, .13, .42, EDGE, 6)
    m.column(0, y, 18.42, .24, .2, PALE, 6)
    m.column(0, y, 18.62, .16, .28, EDGE, 6, upper=0)


def porch(m):
    ring = [(-8.05, -18.15), (8.05, -18.15), (8.05, -14.4), (-8.05, -14.4)]
    m.prism(ring, 0, 5.1, STONE, cap=False)
    e = [(-8.6, -18.65, 5.2), (8.6, -18.65, 5.2), (8.6, -14.5, 5.2), (-8.6, -14.5, 5.2)]
    a, b = (-5.3, -14.68, 6.5), (5.3, -14.68, 6.5)
    m.quad(e[0], e[1], b, a, PORCH)
    m.tri(e[1], e[2], b, PORCH)
    m.tri(e[3], e[0], a, PORCH)
    south, east, _, west = m.walls(ring)
    for w in (south, east, west):
        cornice(m, w, 5.2)
    # Three gated arches between two glazed end bays.
    for i, s in enumerate((1.45, 4.75, 8.05, 11.35, 14.65)):
        gate = 0 < i < 4
        width, z = (2.05, .9) if gate else (1.35, 1.5)
        n = 6 if m.detail else 2
        h = 4.05 - z
        poly(south, opening(s, z, width, h, .42, n), .03, DARK if gate else PANE)
        if gate:
            south.panel(s, .9, width * .62, 2.1, MAROON, .05)
        if m.detail:
            for k in range(7 if gate else 4):
                t = s + width * ((k + .5) / (7 if gate else 4) - .5)
                south.panel(t, z, .05, h - .4, DARK if gate else MAROON, .1)
            for k in (1.1, 2.3):
                south.panel(s, z + k, width, .06, DARK if gate else MAROON, .11)
    for i, s in enumerate((.35, 3.05, 6.4, 9.7, 13.05, 15.75)):
        south.box(s, 0, .72 if i in (0, 5) else 1.0, .62, .9, STONE, .3, PALE)
        south.box(s, .9, .62 if i in (0, 5) else .86, .36, 2.55, STONE, .17)
        south.box(s, 3.4, .8 if i in (0, 5) else 1.1, .5, .32, EDGE, .22, PALE)
        if i in (2, 3) and m.detail:   # blank notice panels
            south.box(s, 1.75, .8, .1, 1.05, MAROON, .4)
            south.panel(s, 1.85, .62, .85, "3b3a3c", .46)
    for x in (-3.3, 0, 3.3):
        m.light(x, -18.9, 3.2, 3.4, "ffc787")
    for i in range(4):
        m.box(0, -18.45 - i * .28, 0, 10.6, .62, .8 - i * .2, PALE, bottom=False)
    # Side door and stairs to the garden.
    poly(east, opening(1.75, 1.1, 1.75, 3, .4, 6 if m.detail else 2), .03, DARK)
    if m.detail:
        east.panel(1.75, 1.1, .9, 2.2, MAROON, .06)
        for s in (.3, 3.3):
            east.box(s, 3.2, .5, .55, .45, PALE, .25)
    window(m, west, 1.9, 1.6, 1.3, 2.4)
    m.box(9.05, -16.45, 0, 1.9, 2.5, 1.05, PALE)
    for i in range(3):
        m.box(10.15 + i * .3, -16.45, 0, .32, 1.9, .82 - i * .25, PALE)
    for y in (-17.65, -15.25):
        m.box(9.95, y, 0, 1.5, .55, 1.6, STONE, top=PALE)


def transepts(m):
    y = .1
    for x in (-1, 1):
        end = 11.35 if x > 0 else 11.55
        w = m.wall((end, y - 5.6), (end, y + 5.6)) if x > 0 else m.wall((-end, y + 5.6), (-end, y - 5.6))
        a, b = (1.6, end - .5) if x > 0 else (-end + .5, -1.6)
        ridge_x(m, a, b, y, 5.45, 8.35, 15.1, ROOF)
        gable(m, w, 5.6, 8.35, 15.1, steps=11, sides=(-1, 1) if x > 0 else (1,))
        for side in (-1, 1):
            f = m.wall((min(8 * x, end * x), y - 5.5), (max(8 * x, end * x), y - 5.5)) if side < 0 else \
                m.wall((max(8 * x, end * x), y + 5.5), (min(8 * x, end * x), y + 5.5))
            f.panel(f.length / 2, 0, f.length, 8.3, STONE, 0)
            if side < 0 or x > 0:
                window(m, f, f.length / 2 + .1, 2, 1.1, 3.9, light=x > 0 and side < 0)
                cornice(m, f, 8.2, 0, f.length - .5)
        # Louvered boxes stand across each transept ridge.
        c = 5.45 * x
        m.box(c, y, 11.9, 5, 5.1, 2.25, MAROON, top=False, bottom=False)
        for e in (2.95 * x, 7.95 * x):
            t = [(e, y - 2.55, 14.15), (e, y + 2.55, 14.15), (e, y, 15.22)]
            m.tri(*(t if e > c else t[::-1]), MAROON)
        ridge_x(m, c - 2.65, c + 2.65, y, 2.55, 14.17, 15.27, ROOF, .18)
        if m.detail:
            for side in (-1, 1):
                for k in range(6):
                    m.box(c, y + side * 2.58, 12.45 + k * .28, 4.7, .16, .08, "4e2226")
        if x > 0:
            # Broad upper arch over three garden windows.
            window(m, w, 5.6, 7.1, 3, 4.6, light=False, rise=1.4, pane=BLUE)
            for s, width in ((1.85, 1.15), (5.6, 2.7), (9.35, 1.15)):
                window(m, w, s, 1.7, width, 3.7, light=s == 1.85)
            if m.detail:
                for s in (3.35, 7.85):
                    w.box(s, 0, .7, .8, 5.6, STONE, .4, PALE)


def west_side(m):
    # Attic stair block, with a single slope falling toward the nave.
    w, e, s, n = -11.55, -6.95, .1, 7
    m.quad((w, n, 0), (w, s, 0), (w, s, 15.5), (w, n, 15.5), STONE)
    m.quad((e, n, 0), (w, n, 0), (w, n, 15.5), (e, n, 12.35), STONE)
    m.quad((e, s, 8), (e, n, 8), (e, n, 12.35), (e, s, 12.35), STONE)
    m.quad((w, s, 15.52), (e + .2, s, 12.25), (e + .2, n + .15, 12.25), (w, n + .15, 15.52), ROOF)
    # Low store beside the nave and the shoulder beside the memorial garden.
    m.quad((-8, 12.7, 0), (-10.6, 12.7, 0), (-10.6, 12.7, 5.1), (-8, 12.7, 5.1), STONE)
    m.quad((-10.6, 12.7, 0), (-10.6, 7, 0), (-10.6, 7, 7.75), (-10.6, 12.7, 5.1), STONE)
    m.quad((-10.75, 7, 7.8), (-8, 7, 7.8), (-8, 12.85, 5.1), (-10.75, 12.85, 5.1), REAR)
    m.box(-9.5, -6.1, 0, 2.9, 1.3, 7.65, STONE, top=REAR, bottom=False)
    # Tall stone chimney at the rear corner.
    m.box(-8.4, 13.95, 0, 1.7, 1.7, 15.6, STONE, bottom=False)
    m.box(-8.4, 13.95, 15.6, 2.05, 2.05, .3, PALE)
    m.box(-8.4, 13.95, 15.9, 1.5, 1.5, 1.1, STONE)
    m.box(-8.4, 13.95, 17, 1.95, 1.95, .5, PALE)


def rear(m):
    # Chancel.
    ridge_y(m, 6, 16.7, 0, 4.5, 9.35, 15.05, ROOF)
    m.box(0, 15.4, 0, 9, 3, 9.35, STONE, top=False, bottom=False)
    gable(m, m.wall((4.6, 17.1), (-4.6, 17.1)), 4.6, 9.3, 15.05)
    window(m, m.wall((4.6, 17.1), (-4.6, 17.1)), 4.6, 9.7, 2.1, 2.9, pointed=True, pane=BLUE)
    # Lobby under a flat pale roof, and the stair roof that climbs to it.
    m.box(8.9, 17.3, 0, 9, 5.8, 9.75, STONE, top=WHITE, bottom=False)
    m.quad((8, 9.7, 0), (10.4, 9.7, 0), (10.4, 9.7, 5.6), (8, 9.7, 5.6), STONE)
    m.quad((8, 9.5, 5.6), (10.4, 9.5, 5.6), (10.4, 15, 9.1), (8, 15, 9.1), REAR)
    # Entry wing, ridge parallel to Van Pelt Street.
    m.prism([(10.3, 9), (16.8, 9), (16.8, 19), (10.3, 19)], 0, 7.2, STONE, cap=False)
    ridge_y(m, 9.2, 20.2, 13.5, 3.3, 7.2, 10, REAR)
    w = m.wall((10.2, 8.9), (16.9, 8.9))
    gable(m, w, 3.35, 7.2, 10, steps=6, depth=.6)
    poly(w, opening(3.35, .5, 1.9, 3.1, .8, 6 if m.detail else 3), .05, MAROON)
    window(m, w, 3.35, 5.1, 1.5, 2, light=True, pointed=True)
    m.light(13.5, 8.3, 3, 3, "ffc787")
    # Parish house, with a clipped west end.
    ring = [(-4.65, 18.1), (17, 18.1), (17, 29.7), (-4.65, 29.7)]
    m.prism(ring, 0, 8.5, STONE, cap=False)
    mid, top, clip = 23.9, 13.9, 3.75
    west = m.wall((-4.65, 29.7), (-4.65, 18.1))
    poly(west, [(0, 8.5), (11.6, 8.5), (5.8 + clip, 10.45), (5.8 - clip, 10.45)], 0, STONE)
    for k in (-1, 1):
        p = [(-4.9, mid + k * 6.1, 8.25), (16.9, mid + k * 6.1, 8.25), (16.9, mid, top), (.9, mid, top),
             (-4.9, mid + k * clip, 10.4)][::-k]
        for i in range(1, 4):
            m.tri(p[0], p[i], p[i + 1], REAR)
    m.tri((-4.9, mid + clip, 10.4), (-4.9, mid - clip, 10.4), (.9, mid, top), REAR)
    east = m.wall((17.05, 18.1), (17.05, 29.7))
    gable(m, east, 5.8, 8.5, top, steps=10, depth=.6)
    m.box(-3.45, 23.9, 9.5, 1.15, 1.5, 5.9, STONE, top=PALE)
    # Pointed windows on Van Pelt Street.
    wing = m.wall((16.8, 9), (16.8, 18.1))
    for i in range(3):
        window(m, wing, 2 + i * 2.6, 1.9, 1.35, 3.6, light=i == 1, pointed=True)
    cornice(m, wing, 7.15)
    for i in range(4):
        window(m, east, 1.7 + i * 2.7, 1.9, 1.4, 3.8, light=i == 2, pointed=True)
    for i in range(3):
        window(m, east, 4.1 + i * 1.7, 7.9, 1.15, 2.3, light=i == 0)
    # Five bays to the north, with low maroon dormers in the roof.
    north = m.wall((17, 29.7), (-4.65, 29.7))
    for i in range(5):
        window(m, north, 2.5 + i * 4.15, 2, 1.5, 3.9, light=i == 3, pointed=True)
        if i:
            x = 14.5 - i * 4.15
            m.box(x, 28.6, 8.3, 2.1, 2, 1.95, MAROON, top=REAR, bottom=False)
            if m.detail:
                m.box(x, 29.62, 9, 1.7, .06, .95, PANE)
    for i in range(2):
        window(m, west, 3.2 + i * 5.2, 2, 1.4, 3.8, light=i == 0, pointed=True)
    cornice(m, north, 8.35)


def garden(m):
    bed = [(8.9, -13.2), (16.9, -13.2), (16.9, 7.4), (11.7, 7.4), (11.7, -6.2), (8.9, -6.2)]
    m.prism(bed, 0, .45, STONE, cap=leaf("6f8a50"))
    m.box(17.05, -2.9, 0, .32, 20.9, .62, STONE, top=PALE)
    m.box(13, -13.35, 0, 8.3, .3, .62, STONE, top=PALE)
    for x, y, h in ((13.9, -10.2, 11.5), (14.3, 5.2, 11)):
        m.tree(x, y, .4, h, "oak")
    shrubs = [(-7, -19.1, .5), (-5.95, -19.15, .45), (6.1, -19.1, .5), (7.2, -19.1, .55), (9.7, -12.2, 1),
              (12.6, -12.3, .8), (15.9, -7.5, .7), (12.8, -4.4, .75), (15.6, -2.2, .8), (12.8, 3.2, .7)]
    if m.detail:
        for x, y, r in shrubs:
            m.dome(x, y, 0, r, r * 1.35, leaf("4c6a3c"), 8, 3)


def build(m):
    nave(m)
    monitor(m)
    flashing(m)
    front(m)
    porch(m)
    transepts(m)
    west_side(m)
    rear(m)
    garden(m)
