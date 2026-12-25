"""Miami City Hall, the 1934 seaplane terminal at Dinner Key.

The origin is near the middle of the two-storey block, and the entrance is on
the negative Y side. Roof levels and extents follow the 2024 federal lidar.
Height zero is the paving at the entrance. The lower ground behind is flat here.
"""
from math import cos, sin, tau

from art import glass, metal, warm

PLACE = dict(
    name="Miami City Hall",
    at=[-80.23381789, 25.72772208],
    angle=-133.5,
    group="attraction",
    view=[0, -5, 4.5, 19.85, 66, 112],
    detail=60,
    replace=[[[-24.1, -18.1], [-13.2, -18.1], [-13.2, -16], [13.2, -16], [13.2, -18.1], [23.9, -18.1],
              [23.9, -8.7], [25, -8.7], [25, 6.5], [23.9, 6.5], [23.9, 14.5], [12.8, 14.5], [10.1, 16.8],
              [10.1, 25.8], [-10.1, 25.8], [-10.1, 16.8], [-12.6, 14.5], [-24.1, 14.5], [-24.1, 6.5],
              [-25.3, 6.5], [-25.3, -8.7], [-24.1, -8.7]]],
    lot=dict(ground=[[-26.9, -19.9], [-14.2, -19.9], [-14.2, -22], [14.2, -22], [14.2, -19.9], [26.7, -19.9],
                     [26.7, 15.9], [11.2, 15.9], [11.2, 26.9], [-11.2, 26.9], [-11.2, 15.9], [-26.9, 15.9]],
             surface="plaza"),
)

WHITE = "f3f1ea"
TRIM = "fbfaf5"
SHADE = "dcdad2"
ROOF = "e6e5df"
DECK = "b39c88"                 # tiled promenade over the wings
BLUE = "1f5fae"
TAN = "a98a55"
GREEN = "4f7440"
AWNING = "86a3c0"
FRAME = metal("c9ccca")
STEEL = metal("a7adae")
PANE = glass("26323a")
BLOCK = glass("93a5a6")         # glass block, dark at night
BLOCK_LIT = warm("93a5a6")
LAMP = warm("26323a")

WING, RAIL = 4.27, 5.22         # deck and parapet of the one-storey wings
BROW = 4.05                     # top of the window canopies
PAV = 8.25                      # upper pavilions beside the block
MAIN, TOP = 9.26, 10.4          # roof and parapet of the block
X0, X1, Y0, Y1 = -12.95, 12.7, -13.2, 12.95

WINGS = PLACE["replace"][0][:12] + [[10.1, 16.8], [-10.1, 16.8]] + PLACE["replace"][0][16:]
LEFT = [(X0, 9.8), (-16.6, 9.3), (-20, 5.2), (-20, -8.3), (-15.6, -12.9), (X0, -12.9)]
RIGHT = [(X1, -12.9), (15.8, -12.9), (19.7, -9), (19.7, 4.8), (16.2, 9), (X1, 9)]
BUMP = [(2.9, Y1), (2.9, 16.9), (7.2, 16.9), (7.2, 18.3), (10.4, 18.3), (10.4, 16.9), (13, 14.5), (13, Y1)][::-1]


def inset(ring, d):
    """Offset a counterclockwise outline inward by d metres."""
    out = []
    for i, (x, y) in enumerate(ring):
        (a, b), (e, f) = ring[i - 1], ring[(i + 1) % len(ring)]
        n = []
        for u, v in ((x - a, y - b), (e - x, f - y)):
            k = (u * u + v * v) ** .5
            n.append((-v / k, u / k))
        s = d / (1 + n[0][0] * n[1][0] + n[0][1] * n[1][1])
        out.append((x + s * (n[0][0] + n[1][0]), y + s * (n[0][1] + n[1][1])))
    return out


def shell(m, ring, z, deck, top, roof, wall=WHITE, t=.32, skip=()):
    """Outer walls with a parapet standing around a recessed roof."""
    ring = [tuple(p) for p in ring]
    inner = inset(ring, t)
    n = len(ring)
    for i in range(n):
        j = (i + 1) % n
        if i in skip:
            continue
        (a, b), (c, d) = ring[i], ring[j]
        (e, f), (g, h) = inner[i], inner[j]
        m.quad((a, b, z), (c, d, z), (c, d, top), (a, b, top), wall)
        m.quad((a, b, top), (c, d, top), (g, h, top), (e, f, top), TRIM)
        m.quad((g, h, deck), (e, f, deck), (e, f, top), (g, h, top), SHADE)
    m.cap(inner, deck, roof)


def pane(m, w, s, z, width, h, lit=False, across=1, up=1, trim=True):
    if trim:
        w.panel(s, z - .1, width + .24, h + .2, TRIM, .04)
    w.panel(s, z, width, h, LAMP if lit else PANE, .08)
    if m.detail:
        for i in range(1, across):
            w.panel(s - width / 2 + width * i / across, z, .07, h, FRAME, .11)
        for i in range(1, up):
            w.panel(s, z + h * i / up - .035, width, .07, FRAME, .115)


def roundel(m, w, s, z, r, out):
    """A plain disc. The historic relief is suggested, not copied."""
    n = 12 if m.detail else 6
    for i in range(n):
        a, b = tau * i / n, tau * (i + 1) / n
        m.tri(w.pt(s, z, out), w.pt(s + r * cos(a), z + r * sin(a), out),
              w.pt(s + r * cos(b), z + r * sin(b), out), BLUE)


def fan(m, w, s, z, r, out):
    """A few plain rays rising from the lower border."""
    for i in range(5):
        a = tau * (i + 1) / 12
        m.tri(w.pt(s, z, out), w.pt(s + r * cos(a - .09), z + r * sin(a - .09), out),
              w.pt(s + r * cos(a + .09), z + r * sin(a + .09), out), TRIM)


def ornament(m, w, a, b, z=8.12, h=.86):
    w.panel((a + b) / 2, z, b - a, h, TAN, .06)
    n = max(1, round((b - a) / 1.65))
    step = (b - a) / n
    for i in range(n):
        s = a + step * (i + .5)
        roundel(m, w, s + step * .22, z + h / 2, .36, .1)
        if m.detail:
            fan(m, w, s - step * .24, z + .05, .62, .1)


def frieze(m):
    for i, w in enumerate(m.walls([(X0, Y0), (X1, Y0), (X1, Y1), (X0, Y1)])):
        for z, tint in ((7.98, BLUE), (8.98, TAN)):
            w.panel(w.length / 2, z, w.length, .13, tint, .07)
        if i:
            ornament(m, w, .15, w.length - .15)
        else:
            ornament(m, w, .15, 5.2)
            ornament(m, w, w.length - 5.2, w.length - .15)
            # The name stood here. The panel stays blank.
            w.panel(w.length / 2, 8.13, w.length - 10.6, .83, TRIM, .06)
        if m.detail:
            n = round(w.length / .5)
            for j in range(n):
                w.panel((j + .5) * w.length / n, 9.11, .2, .13, TAN, .07)


def block(m):
    shell(m, [(X0, Y0), (X1, Y0), (X1, Y1), (X0, Y1)], WING, MAIN, TOP, ROOF)
    frieze(m)
    w = m.wall((X0, Y0), (X1, Y0))
    c = w.length / 2
    for s, width, n, lit in ((-5.05, 2.7, 7, False), (-1.4, 2.6, 7, True), (1.4, 2.6, 7, True), (5.05, 2.7, 7, False)):
        w.panel(c + s, 5.5, width, 2.45, BLOCK_LIT if lit else BLOCK, .05)
        if m.detail:
            for i in range(1, n):
                w.panel(c + s - width / 2 + width * i / n, 5.5, .035, 2.45, SHADE, .075)
            for i in range(1, 7):
                w.panel(c + s, 5.5 + 2.45 * i / 7, width, .035, SHADE, .08)
    for s in (-10, 10):
        pane(m, w, c + s, 5.65, 1.0, 1.4)
    # Penthouse, weather mast and flag.
    m.box(-.05, -1.9, MAIN, 5.85, 5.75, 13.4 - MAIN, WHITE, top=ROOF, bottom=False)
    m.box(-.05, -1.9, 13.4, 5.97, 5.87, .08, TRIM)
    m.beam((.3, .75, 13.4), (.3, .75, 15.3), .05, STEEL, 4)
    m.beam((-.35, .75, 14.6), (.95, .75, 14.6), .035, STEEL, 4)
    m.beam((0, -12.2, MAIN), (0, -12.2, 14.1), .055, TRIM, 5, .035)
    for a, b, tint in ((12.35, 12.72, GREEN), (12.72, 13.08, TRIM), (13.08, 13.45, "e58a3c")):
        # Miami's flag is three plain bands. Its seal is left out.
        m.quad((.05, -12.2, a), (1.6, -12.35, a - .12), (1.6, -12.35, b - .12), (.05, -12.2, b), tint)
        m.quad((1.6, -12.34, a - .12), (.05, -12.19, a), (.05, -12.19, b), (1.6, -12.34, b - .12), tint)
    for x, y, a, b, h in ((-10.4, 6.3, 5, .7, 1), (-.2, 6.5, 2.2, 1.6, 1.35), (-10.8, -1.6, 3, 1.4, 1.15),
                          (10.4, -3.8, 3, 1.7, 1.15), (-9.4, -10.8, 5, 1.2, 1.2)):
        m.box(x, y, MAIN, a, b, h, STEEL, bottom=False)


def upper(m):
    """The set-back rooms beside the block, once glazed lounges over the deck."""
    for ring, edges in ((LEFT, {1: (1, 0), 2: (0, 3), 3: (2, 1)}), (RIGHT, {1: (2, 1), 2: (4, 1), 3: (2, 0)})):
        m.prism(ring, WING, PAV - .3, WHITE, cap=False)
        # A thin roof slab that oversails the glass, as in the early views.
        slab = inset(ring, -.45)
        m.prism(slab, PAV - .3, PAV, TRIM, cap=ROOF, bottom=True)
        for i, (n, on) in edges.items():
            if not n:
                continue
            w = m.wall(ring[i], ring[i + 1])
            for j in range(n):
                pane(m, w, w.length * (j + .5) / n, 5.4, min(1.9, w.length / n - .5), 1.65, j == on, 2)
    # Later room reaching the outer wall on the northeast side.
    m.box(-22.7, -1.3, WING, 5.2, 13, 3.2, WHITE, top=ROOF, bottom=False)
    m.box(-22.75, -1.3, 7.47, 5.6, 13.4, .14, TRIM)
    w = m.wall((-25.3, 5.2), (-25.3, -7.8))
    for j in range(4):
        pane(m, w, 13 * (j + .5) / 4, 5.5, 2.1, 1.45, j == 2, 2)
    # Rear stair and offices, then the small room on the southwest deck.
    m.prism(BUMP, WING, 8.57, WHITE, cap=ROOF)
    w = m.wall((7.2, 16.9), (2.9, 16.9))
    pane(m, w, 2.15, 5.3, 2.4, 1.8, True, 2, 2)
    w = m.wall((13, 14.5), (10.4, 16.9))
    pane(m, w, w.length / 2, 5.0, 2.2, 2.1, False, 2, 2)
    m.box(13.85, 11.75, WING, 2.3, 5.5, 3.6, WHITE, top=ROOF, bottom=False)
    # Fabric shades over both ends of the deck.
    for a, b, c, d, lo, hi in (((15, 9.4), (19, 9.4), (19, 14.1), (15, 14.1), 7.05, 7.6),
                               ((-18.2, 11.4), (-21.4, 8.2), (-18.9, 6.6), (-15.6, 9.6), 7.0, 7.65)):
        if a[0] > 0:
            p = [(*a, hi), (*b, lo), (*c, lo), (*d, hi)]
        else:
            p = [(*a, lo), (*b, lo), (*c, hi), (*d, hi)]
        m.quad(*p, AWNING)
        m.quad(*[(x, y, z - .05) for x, y, z in p[::-1]], AWNING)
        if m.detail:
            for x, y, z in p:
                m.beam((x, y, WING), (x, y, z - .05), .04, TRIM, 4)


def brow(m, w, a, b):
    """Window canopy with the belt course running along its edge."""
    s = (a + b) / 2
    w.box(s, BROW - .27, b - a, 1.0, .27, TRIM, .5)
    if m.detail:
        n = round((b - a) / .42)
        for i in range(n):
            w.panel(a + (i + .5) * (b - a) / n, BROW - .2, .19, .13, SHADE, 1.015)


def wings(m):
    ring = [tuple(p) for p in WINGS]
    shell(m, ring, 0, WING, RAIL, DECK)
    sides = m.walls(ring)
    front_l, front_r, front_c = sides[0], sides[4], sides[2]
    belt = [w for i, w in enumerate(sides) if i not in (2, 12)]
    for w in belt:
        w.panel(w.length / 2, BROW - .27, w.length, .27, TRIM, .04)
    # Each entrance wing: two broad windows with a narrow one between.
    for w, flip, lit in ((front_l, True, 0), (front_r, False, 2)):
        for i, (s, width) in enumerate(((2.8, 2.0), (5.1, 1.05), (8.1, 2.1))):
            pane(m, w, w.length - s if flip else s, .75, width, 2.6, i == lit, 2 if width > 1.5 else 1, 2)
        brow(m, w, .2 if not flip else 1.4, w.length - (1.4 if not flip else .2))
    # Long sides, southwest then northeast.
    for k, lit in ((5, (1,)), (7, (0, 3)), (9, ()), (15, (0,)), (17, (2,)), (19, (1,))):
        w = sides[k]
        n = max(2, round(w.length / 3.9))
        for i in range(n):
            pane(m, w, w.length * (i + .5) / n, .75, 2.1, 2.6, i in lit, 3)
        brow(m, w, .5, w.length - .5)
    # Rear walls and the angled corners either side of the addition.
    for k, lit in ((10, 1), (14, 0)):
        w = sides[k]
        for i in range(3):
            pane(m, w, w.length * (i + .5) / 3, .75, 2.1, 2.5, i == lit, 2)
        brow(m, w, .5, w.length - .5)
    for k in (11, 13):
        w = sides[k]
        if w.length > 2:
            w.panel(w.length / 2, .1, 1.5, 2.4, "2a6a78", .06)
    entrance(m, front_c)


def entrance(m, w):
    c = w.length / 2
    # Glazed front in three groups with a decorated pier at the middle.
    for a, b, n, lit in ((-8.6, -4.25, 3, False), (-3.7, -.65, 2, True), (.65, 3.7, 2, True), (4.25, 8.6, 3, False)):
        s = c + (a + b) / 2
        w.panel(s, .08, b - a + .2, 3.0, TRIM, .04)
        w.panel(s, .15, b - a, 2.8, LAMP if lit else PANE, .08)
        for i in range(1, n):
            w.panel(c + a + (b - a) * i / n, .15, .09, 2.8, FRAME, .11)
        if m.detail:
            w.panel(s, 2.25, b - a, .08, FRAME, .115)
    for s in (-11.1, 11.1):
        pane(m, w, c + s, .85, 1.1, 2.0)
    w.panel(c, .1, 1.15, 2.9, TAN, .09)
    for i in range(3):
        roundel(m, w, c + .15, .6 + i * .97, .33, .13)
        w.panel(c, 1.02 + i * .97, 1.15, .08, BLUE if i < 2 else TRIM, .12)
    for s in (-3.98, 3.98):
        w.box(c + s, 0, .34, .5, 3.7, WHITE, .3, top=False)
    # The canopy curves inward to follow the round forecourt.
    n = 14 if m.detail else 8
    pts = [(-13.2 + 26.4 * i / n, -19.75 - 1.65 * (2 * i / n - 1) ** 2) for i in range(n + 1)]
    back = -16.0
    for (x, y), (u, v) in zip(pts, pts[1:]):
        m.quad((x, y, 3.72), (u, v, 3.72), (u, v, 4.3), (x, y, 4.3), BLUE)
        m.quad((x, y, 4.3), (u, v, 4.3), (u, back, 4.3), (x, back, 4.3), ROOF)
        m.quad((u, v, 3.72), (x, y, 3.72), (x, back, 3.72), (u, back, 3.72), WHITE)
    for x, y0, y1 in ((-13.2, back, -21.4), (13.2, -21.4, back)):
        m.quad((x, y0, 3.72), (x, y1, 3.72), (x, y1, 4.3), (x, y0, 4.3), BLUE)
    if m.detail:
        for x in (-7.5, -2.5, 2.5, 7.5):
            m.box(x, -18, 3.68, .4, .4, .05, warm("f4ead2"))


def rear(m):
    """One-storey addition of 1958 across the back."""
    ring = [(10.1, 16.8), (10.1, 25.85), (-10.1, 25.85), (-10.1, 16.8)]
    shell(m, ring, 0, 4.42, RAIL, ROOF, skip=(3,))
    for i, (a, b) in enumerate(zip(ring, ring[1:])):
        w = m.wall(a, b)
        w.panel(w.length / 2, 3.78, w.length, .16, TRIM, .04)
        n = (2, 5, 2)[i]
        for j in range(n):
            pane(m, w, w.length * (j + .5) / n, 1.0, 1.9, 2.0, (i, j) in ((0, 1), (1, 1), (1, 4)), 2)
            if m.detail:
                w.box(w.length * (j + .5) / n, 3.2, 2.5, .4, .12, TRIM, .2)


def planting(m):
    if not m.detail:
        return
    for a, b, y in ((-23.4, -14.2, -18.65), (14.2, 23.2, -18.65)):
        m.box((a + b) / 2, y, 0, b - a, .8, .6, GREEN, bottom=False)


def build(m):
    wings(m)
    rear(m)
    upper(m)
    block(m)
    planting(m)
