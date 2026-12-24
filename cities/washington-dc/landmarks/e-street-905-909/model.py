"""Two-bay 1910 auction house with a set-back sixth floor and planted roof."""
from math import sqrt
from art import brick, glass, metal, rectangle, warm

PLACE = dict(
    name="905–909 E Street",
    at=[-77.0246491, 38.8964598],
    angle=0,
    group="building",
    detail=52,
    replace=[[0, 0, 4, 4]],
    view=[1, -17, 14, 20.4, 69, 20],
)

RED = brick("a85d45")
FLANK = brick("94523f")
STONE = "c6b08f"
CREAM = "eeeadd"
FRIEZE = "d2cdc0"
BLACK = metal("272b2d")
DARK = glass("34434a")
SHADE = glass("7f9a92")
ROOM = warm("3d494d")

SOUTH, NORTH = -22.35, 24.0
WEST, EAST = -6.45, 8.65
ALLEY, REAR = 5.5, 3.8
DECK = 21.8        # terrace over the fifth floor
GREEN = 25.87      # median 2024 roof return
CROWN = 30.16      # maximum 2024 roof return

SILLS = (6.0, 9.95, 13.9, 17.85)
BAYS = (4.1, 11.1)
SASHES = ((-1.95, 1.38), (0, 2.02), (1.95, 1.38))
FRONT_ON = {(0, 0, 1), (0, 1, 2), (1, 1, 1), (2, 1, 1), (3, 0, 1)}
FRONT_SHADES = {(0, 1, 1), (1, 0, 0), (1, 0, 1), (1, 1, 0), (2, 1, 2)}
ALLEY_ON = {(0, 3), (1, 1), (2, 4), (3, 2), (1, 6), (2, 7)}


def under_arch(w, centre, left, right, z, spring, rise, half, tint, out, n):
    """Fill one light whose head follows a shallow elliptical arch."""
    def head(s):
        return spring + rise * sqrt(max(0, 1 - ((s - centre) / half) ** 2))
    for i in range(n):
        a = left + (right - left) * i / n
        b = left + (right - left) * (i + 1) / n
        w.model.quad(w.pt(a, z, out), w.pt(b, z, out),
                     w.pt(b, head(b), out), w.pt(a, head(a), out), tint)


def front(m):
    w = m.wall((WEST, SOUTH), (EAST, SOUTH))
    mid = w.length / 2
    # Three brick piers carry the crown above the black shopfront.
    for s, width in ((.6, 1.2), (mid, 1.15), (w.length - .6, 1.2)):
        w.box(s, 4.9, width, .4, 15.6, RED, .2)
        w.box(s, 19.95, min(width, 1) + .12, .62, .55, FRIEZE, .31)
        if m.detail:
            w.box(s, 18.75, .24, .12, 1.2, FRIEZE, .46)
            w.box(s, 18.55, .42, .18, .2, FRIEZE, .49)
    for b, c in enumerate(BAYS):
        for f, z in enumerate(SILLS):
            top = f == 3
            if top:
                # Pale arch surround below a narrow brick course.
                w.panel(c, 18.85, 5.6, 1.42, FRIEZE, .035)
                w.panel(c, 20.27, 5.85, .23, RED, .035)
                under_arch(w, c, c - 2.78, c + 2.78, z, z + 1.12, 1.3, 2.85, CREAM, .06,
                           10 if m.detail else 6)
            else:
                w.panel(c, z, 5.55, 2.62, CREAM, .06)
            for k, (ds, width) in enumerate(SASHES):
                key = (f, b, k)
                paint = ROOM if key in FRONT_ON else SHADE if key in FRONT_SHADES else DARK
                l, r = c + ds - width / 2, c + ds + width / 2
                if top:
                    under_arch(w, c, l, r, z + .14, z + 1.02, 1.17, 2.68, paint, .12,
                               5 if m.detail else 3)
                else:
                    w.panel(c + ds, z + .14, width, 2.34, paint, .12)
                if m.detail:
                    w.panel(c + ds, z + 1.2, width, .1, CREAM, .17)
                    # Vertical muntins only in the upper sash.
                    count = 4 if k == 1 else 3
                    for j in range(1, count):
                        s = l + width * j / count
                        h = .72 if top and k != 1 else 1.0
                        w.panel(s, z + 1.3, .045, h, CREAM, .17)
            w.box(c, z - .2, 5.75, .3, .2, STONE, .15)
        if m.detail:
            w.box(c, 20.08, .34, .16, .42, CREAM, .1)
            for sign in (-1, 1):
                # Simplified swags in the arch corners.
                x = c + sign * 2.35
                pts = [(-.4, 20.2), (-.14, 20.0), (.14, 20.0), (.4, 20.2)]
                for (a, z1), (d, z2) in zip(pts, pts[1:]):
                    m.beam(w.pt(x + a, z1, .12), w.pt(x + d, z2, .12), .055, STONE, 4)

    # White terracotta entablature, ending in a deep cornice.
    w.box(mid, 20.5, w.length, .55, .42, FRIEZE, .18)
    w.box(mid, 20.92, w.length, .4, 1.12, FRIEZE, .1)
    w.box(mid, 22.04, w.length + .1, .85, .3, FRIEZE, .3)
    w.box(mid, 22.34, w.length + .1, 1.35, .34, FRIEZE, .5)
    w.box(mid, 22.68, w.length + .1, 1.6, .32, CREAM, .6, top="a5a9a4")
    if m.detail:
        for j in range(30):
            w.box(.3 + (w.length - .6) * j / 29, 22.12, .2, .2, .2, CREAM, .82)
        for j in range(11):
            w.panel(.75 + (w.length - 1.5) * j / 10, 21.02, .12, .92, CREAM, .34)

    # Shopfront: dark frame, shallow transoms and a recessed west entry.
    w.box(mid, 4.1, w.length + .05, .75, .55, BLACK, .37)
    w.box(mid, 4.65, w.length + .05, .95, .25, BLACK, .47)
    w.panel(mid, -1.4, w.length, 5.5, BLACK, .04)
    for s in (.35, 1.75, mid, w.length - .35):
        w.box(s, -1.4, .42, .4, 5.5, BLACK, .2)
    w.panel(1.05, .1, .92, 2.55, DARK, .09)
    for i, (a, b) in enumerate(((1.98, 7.32), (7.78, 14.52))):
        n = 3
        step = (b - a) / n
        for j in range(n):
            c = a + step * (j + .5)
            w.panel(c, .75, step - .16, 2.2, ROOM if (i, j) in {(0, 1), (1, 2)} else DARK, .09)
            w.panel(c, 3.1, step - .16, .8, SHADE, .09)
            if m.detail:
                for k in range(1, 6):
                    w.panel(c - step / 2 + step * k / 6, 3.1, .07, .8, BLACK, .13)


def alley_windows(m):
    """Industrial sash on the parts of the shell facing the service alley."""
    sides = ((m.wall((ALLEY, -5.2), (ALLEY, 13.8)), 5, 0),
             (m.wall((REAR, 13.8), (REAR, NORTH)), 3, 5),
             (m.wall((REAR, NORTH), (WEST, NORTH)), 3, 8),
             (m.wall((EAST, -5.2), (ALLEY, -5.2)), 1, 11))
    for w, count, start in sides:
        for f, z in enumerate(SILLS):
            for j in range(count):
                s = w.length * (j + .5) / count
                on = (f, start + j) in ALLEY_ON
                w.panel(s, z, 1.6, 2.35, ROOM if on else DARK, .07)
                if m.detail:
                    w.box(s, z - .16, 1.85, .2, .16, STONE, .1)
                    for k in (-1, 1):
                        w.panel(s + k * .27, z, .05, 2.35, BLACK, .11)
                    for k in (.6, 1.18, 1.76):
                        w.panel(s, z + k, 1.6, .05, BLACK, .11)


def shell(m):
    plan = [(WEST, SOUTH), (EAST, SOUTH), (EAST, -5.2), (ALLEY, -5.2),
            (ALLEY, 13.8), (REAR, 13.8), (REAR, NORTH), (WEST, NORTH)]
    south, *others = zip(plan, plan[1:] + plan[:1])
    m.quad((*south[0], -1.4), (*south[1], -1.4), (*south[1], DECK), (*south[0], DECK), STONE)
    for a, b in others:
        m.quad((*a, -1.4), (*b, -1.4), (*b, DECK), (*a, DECK), FLANK)
    # Terrace pavers in front, membrane beside the set-back addition.
    m.cap(rectangle((WEST + EAST) / 2, -18.67, EAST - WEST, 7.34), DECK, "91877f")
    m.cap(rectangle((ALLEY + EAST) / 2, -10.1, EAST - ALLEY, 9.8), DECK, "777a78")
    # Brick side parapets rise behind the cornice with black copings.
    for x, y, d, top in ((EAST - .17, -13.4, 16.4, 23.9), (WEST + .17, -18.3, 6.6, 23.35)):
        m.box(x, y, DECK, .34, d, top - DECK, FLANK, top=False, bottom=False)
        m.box(x, y, top, .5, d + .1, .14, BLACK)
    m.box((ALLEY + EAST) / 2, -5.36, DECK, EAST - ALLEY, .32, .9, FLANK, top="55595a", bottom=False)
    # Low extension at the rear service alley.
    m.box(-1.35, 25.4, -1.4, 10.2, 2.8, 5.9, FLANK, top="898984")
    if m.detail:
        for j in range(3):
            m.box(-.8 + j * 1.05, 25.7, 4.5, .8, .65, .75, "c9cbc5")


def sixth_floor(m):
    a, b, y = WEST + .08, ALLEY - .08, -15.0
    plan = [(a, y), (b, y), (b, 13.72), (REAR - .08, 13.72),
            (REAR - .08, NORTH - .08), (a, NORTH - .08)]
    m.prism(plan, DECK, GREEN, metal("454c4e"), cap="c7c8c0")
    # Terrace glazing, individual rooms kept separate at night.
    w = m.wall(plan[0], plan[1])
    n = 10
    for j in range(n):
        w.panel(w.length * (j + .5) / n, DECK + .2, w.length / n - .14, 3.1,
                ROOM if j in (4, 8) else DARK, .06)
    east = m.wall(plan[1], plan[2])
    for j in range(7):
        w = east
        w.panel(w.length * (j + .5) / 7, DECK + .9, 2.9, 2.2,
                ROOM if j in (3,) else DARK, .06)
    # Planted roof wraps around the paler equipment deck.
    m.cap([(-.35, -14.5), (4.95, -14.5), (4.95, 13.25), (3.3, 13.25),
           (3.3, 16.4), (-.35, 16.4)], GREEN + .05, "71845a")
    m.quad((-5.7, 16.75, GREEN + .05), (3.3, 16.75, GREEN + .05),
           (3.3, 23.4, GREEN + .05), (-5.7, 23.4, GREEN + .05), "71845a")
    for p, q in zip(plan, plan[1:] + plan[:1]):
        w = m.wall(p, q)
        w.box(w.length / 2, GREEN, w.length, .3, .26, "c9c6ba", -.15)
    if m.detail:
        for x, y, u, v, c in ((1, -9, 2.7, 4.2, "7d8d5d"), (3.4, -1, 2.1, 5.5, "667c50"),
                              (1.2, 7, 2.4, 6.1, "80905f"), (-2.6, 20.2, 4.2, 2.8, "667c50"),
                              (3.7, 11.3, 1.8, 3.2, "7d8d5d")):
            m.cap(rectangle(x, y, u, v), GREEN + .1, c)

    # Long skylight against the east side of the addition.
    m.box(6.15, -10.2, DECK, 1.1, 9, .95, metal("b9c1c2"), top=glass("6f93a3"), bottom=False)
    if m.detail:
        for j in range(1, 7):
            m.box(6.15, -14.7 + j * 9 / 7, DECK + .95, 1.12, .08, .05, "d4d8d5")


def equipment(m):
    # Open-topped screen on the west third of the roof.
    x0, x1, y0, y1 = -6.2, -.65, -5.1, 16.2
    screen = metal("aeb5b5")
    m.box(x1, (y0 + y1) / 2, GREEN, .16, y1 - y0, 2.05, screen, bottom=False)
    m.box(x0, (y0 + y1) / 2, GREEN, .16, y1 - y0, 2.05, screen, bottom=False)
    m.box((x0 + x1) / 2, y1, GREEN, x1 - x0, .16, 2.05, screen, bottom=False)
    for i in range(3):
        for j in range(2):
            x, y = -5.2 + i * 1.78, 14.5 - j * 2.9
            m.box(x, y, GREEN + .25, 1.12, 2.1, 1.5, "b9c0bf", bottom=False)
            if m.detail:
                for k in (-.5, .5):
                    m.column(x, y + k, GREEN + 1.75, .4, .06, "4b5559", 8)
    m.box(-3.55, 6.5, GREEN + .15, 1.35, 3.3, 1.55, "e0ded4", bottom=False)
    m.box(-4.55, -.95, GREEN, 3.0, 5.0, 1.75, "c5bfb2", bottom=False)
    m.box(-1.75, -.5, GREEN + .3, .85, 6.4, .65, "cfd3d0")
    if m.detail:
        m.column(-4.3, -2.5, GREEN + 1.75, .42, .22, "525b5d", 10)
        m.rail([(-4.8, 8.7, GREEN + .65), (-4.8, 4.6, GREEN + .65),
                (-3.8, 4.6, GREEN + .65)], .14, "d7dad7", 5)
    # Pale stair and lift heads. The taller one is the measured maximum.
    m.box(-5.05, -8.2, GREEN, 2.55, 5.4, CROWN - GREEN, "e4e1d7", bottom=False)
    m.box(-5.05, -12.4, GREEN, 2.45, 2.8, 1.8, "d8d5cb", top="6e7474", bottom=False)
    if m.detail:
        m.box(-3.75, -7, GREEN + .05, .07, 1.0, 2.1, "59605f")


def terrace(m):
    n = 8 if m.detail else 6
    for x, y in ((-1.1, -18.9), (2.5, -18.7)):
        m.column(x, y, DECK, .06, 2.45, "9da19e", 5, cap=False)
        m.column(x, y, DECK + 2.25, 1.35, .5, "3d4547", n, .08)
        if m.detail:
            m.column(x, y, DECK + .72, .55, .06, "b1a692", 8)
            for u, v in ((-.95, 0), (.95, 0), (0, .95), (0, -.95)):
                m.box(x + u, y + v, DECK, .45, .45, .48, "c0b8aa", bottom=False)
    for x, y, w, d in ((-5.5, -18.3, .7, 3.6), (5.5, -20.4, 2.2, .6), (6.9, -17.3, .7, 2.2)):
        m.box(x, y, DECK, w, d, .65, "b8ad9c", top="687b50", bottom=False)


def build(m):
    shell(m)
    front(m)
    alley_windows(m)
    sixth_floor(m)
    equipment(m)
    terrace(m)
