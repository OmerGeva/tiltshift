"""Pacific Place, Seattle. Pine Street is on the negative Y side.

Roof levels and plan breaks follow USGS lidar. Z zero is a level datum near the
middle of the block's sloping perimeter. Facade subdivisions are estimates.
"""
from math import cos, pi, sin

from art import glass, metal, warm

PLACE = dict(
    name="Pacific Place",
    at=[-122.33527488, 47.61287245],
    angle=31.3,
    group="attraction",
    view=[0, -6, 15, 17.75, 56, 8],
    replace=[[(-39.3, -53.3), (39.3, -53.3), (39.3, 53.3), (-39.3, 53.3)]],
    lot=dict(ground=[-41, -55, 41, 55], surface="plaza"),
)

STONE, PALE, SHADE = "bfb09b", "d2c6b2", "a5988a"
OCHRE, BASE, STEEL = "c79f65", "8b8f8d", metal("89939a")
DARK, ROOF, UNIT, ROOM = "4b4e52", "b9b5aa", "a7aaa6", "c8c4b9"
PANE, SHOP = glass("405767"), glass("33454f")
LIT = [warm("edbd7d"), warm("e4c69a"), warm("d99e63")]
NORTH, WEST_ROOF, SOUTH = 34.9, 37.0, 26.7
W, E, S, N = -39.2, 39.0, -53.2, 53.1

# Lidar edge of the half-moon skylight, clockwise from its north west corner.
ARC = [(5, 18.6), (7.6, 17), (10.2, 14), (12.4, 11), (13.8, 8), (15.4, 2.5),
       (16.3, -4), (16.3, -8), (15.2, -14), (13.2, -19.5), (9.8, -25),
       (5, -30.5), (-1, -34), (-7.8, -35.7)]
FLAT = -7.8


def pane(seed, often=5):
    """A stable, sparse choice of occupied rooms."""
    k = (seed * 37 + seed * seed * 11) % 101
    return LIT[k % 3] if k % often == 0 else PANE


def window(m, w, s, z, wide, high, tint, frame=STEEL):
    w.panel(s, z, wide, high, tint, .09)
    if m.detail:
        w.box(s, z + high * .7, wide, .1, .11, frame, .13)
        w.box(s, z, .1, .1, high, frame, .13)
        w.box(s, z - .18, wide + .3, .35, .18, PALE, .14)


def bays(m, w, start, stop, count, levels, z=0, top=30, seed=1, pier=STONE, wide=1.15):
    """Piers with paired openings. A level is (kind, bottom, height)."""
    step = (stop - start) / count
    for i in range(count + 1):
        w.box(start + i * step, z, wide, .44, top - z, pier, .2)
    for i in range(count):
        s, clear = start + (i + .5) * step, step - wide - .3
        for j, (kind, low, high) in enumerate(levels):
            if kind == "blank":
                w.panel(s, low, clear, high, PALE, .06)
                if m.detail:
                    w.box(s, low, .13, .12, high, SHADE, .1)
                    for k in (1, 2):
                        w.box(s, low + high * k / 3, clear, .1, .07, SHADE, .09)
            elif kind == "vent":
                w.panel(s, low, clear, high, DARK, .06)
                if m.detail:
                    for k in range(1, 4):
                        w.box(s, low + high * k / 4, clear, .12, .08, STEEL, .1)
            elif kind == "shop":
                tint = LIT[(seed + i) % 3] if (seed + i * 2 + j) % 3 else SHOP
                w.panel(s, low, clear, high, tint, .09)
                if m.detail:
                    for k in (-.25, .25):
                        w.box(s + clear * k, low, .1, .12, high, DARK, .13)
                    w.box(s, low + high * .74, clear, .12, .12, DARK, .13)
            else:
                for side in (-1, 1):
                    x, tint = s + side * clear * .255, pane(seed * 13 + i * 5 + j * 3 + side)
                    if kind == "tall" and tint is not PANE:
                        # Light one storey of a two-storey opening.
                        w.panel(x, low + (.2 if i % 2 else high * .52), clear * .4, high * .4, tint, .12)
                        tint = PANE
                    window(m, w, x, low, clear * .44, high, tint)


def band(w, start, stop, z, high, deep, tint):
    w.box((start + stop) / 2, z, stop - start, deep, high, tint, deep / 2 - .1)


def canopy(m, w, start, stop, z, deep=2.1):
    """Steel and glass canopy, slightly separate from the wall."""
    mid, long = (start + stop) / 2, stop - start
    w.box(mid, z, long, deep, .16, glass("60747a"), deep / 2 + .1)
    w.box(mid, z - .08, long, .14, .34, DARK, deep + .15)
    if m.detail:
        n = max(2, round(long / 3.4))
        for i in range(n + 1):
            s = start + .1 + (long - .2) * i / n
            m.beam(w.pt(s, z + 1.7, .2), w.pt(s, z + .15, deep), .045, DARK, 4)


def eave(m, x0, y0, x1, y1, z):
    m.box((x0 + x1) / 2, (y0 + y1) / 2, z - .42, x1 - x0, y1 - y0, .42, metal("b8bdbd"))


def masses(m):
    well = [(FLAT, -23), (FLAT, 18.6)] + ARC[:8] + [(16.5, -21.6)]
    m.prism([(W, -23)] + well + [(E - .2, -21.6), (E - .2, N - .6), (W + .3, N - .6),
             (W + .3, 11.5)], 0, NORTH, SHADE, ROOF)
    m.box((W + FLAT) / 2, -5.75, NORTH, FLAT - W, 34.5, WEST_ROOF - NORTH, STONE, top=ROOF)
    # Southern half, with two recessed roof terraces above Pine Street.
    front = [(W, S), (-22, S), (-22, -49.5), (-14.5, -49.5), (-14.5, S), (4, S),
             (4, -49.2), (19, -49.2), (19, S), (E, S)]
    m.prism(front + [(E, -21.6), (FLAT, -21.6), (FLAT, -23), (W, -23)], 0, SOUTH, STONE, ROOF)
    m.box(-18.25, -51.2, 0, 7.5, 3.4, 22.8, DARK, top=ROOF)
    m.box(11.5, -51.05, 0, 15, 3.7, 18.8, STONE, top="9c9688")
    # Corner pavilions stand slightly proud of the long northern walls.
    for x0, x1 in ((W, -13.5), (13.2, E)):
        m.box((x0 + x1) / 2, N - .4, 0, x1 - x0, .8, 36.6, STONE, top=PALE)
        side = x0 + .3 if x0 < 0 else x1 - .3
        m.box(side, 41.4, 0, .6, 22.6, 36.6, STONE, top=PALE)


def eaves(m):
    eave(m, -40.4, 51.7, -13.5, 54.3, 37.0)
    eave(m, -40.4, 29.9, -37.9, 51.7, 37.0)
    eave(m, 13.2, 51.7, 39.9, 54.3, 36.9)
    eave(m, 37.4, 30.6, 39.9, 51.7, 36.9)
    eave(m, -40.1, -54.4, -22, -52, 30.0)
    eave(m, -40.1, -52, -37.7, -22.8, 30.0)
    eave(m, 18.7, -54.1, 40.3, -51.8, 28.2)
    eave(m, 37.9, -51.8, 40.3, -21.7, 28.2)
    # Parapets below those eaves, and simple copings elsewhere.
    for x, y, a, b, low, top in [
        (-30.6, S + .25, 17.2, .5, SOUTH, 29.6), (W + .25, -38.1, .5, 30, SOUTH, 29.6),
        (29, S + .25, 20, .5, SOUTH, 27.8), (E - .25, -37.4, .5, 31.6, SOUTH, 27.8),
        (-5.25, S + .25, 18.5, .5, SOUTH, 28.4),
        (-.1, N - .8, 27, .4, NORTH, 35.5),
        (E - .4, 4.4, .4, 52, NORTH, 35.6), (W + .5, 20.7, .4, 18.4, NORTH, 35.5),
        (W + .2, -5.75, .4, 34.5, WEST_ROOF, 37.35), (-23.5, -22.8, 31.4, .4, WEST_ROOF, 37.35),
        (27.7, -21.4, 22.2, .4, NORTH, 35.5),
    ]:
        m.box(x, y, low, a, b, top - low, PALE)


def pine_street(m):
    w = m.wall((W, S), (E, S))
    at = lambda x: x - W
    base = [("shop", .6, 3.3), ("window", 5.1, 3.4)]
    upper = [("window", 10.9, 3.4), ("tall", 16.2, 8.6)]
    # Sixth and Pine corner, with its two-storey ochre base.
    for a, b, n, seed in ((W, -22, 3, 2),):
        w.panel(at((a + b) / 2), 0, b - a, 9.2, OCHRE, .03)
        bays(m, w, at(a) + .6, at(b) - .6, n, base, 0, 9.2, seed, OCHRE, 1.4)
        bays(m, w, at(a) + .6, at(b) - .6, n, upper, 9.9, 28.5, seed + 1)
        band(w, at(a) - .5, at(b), 9.2, .7, .8, OCHRE)
        band(w, at(a) - .1, at(b), 15, .35, .5, PALE)
        canopy(m, w, at(a), at(b), 4.3)
    # Middle and Seventh Avenue sections.
    for a, b, n, seed, top in ((-14.5, 4, 2, 5, 28.1), (19, E, 3, 9, 27.6)):
        bays(m, w, at(a) + .6, at(b) - .6, n, base + upper, 0, top, seed)
        band(w, at(a), at(b), 9.3, .45, .6, PALE)
        band(w, at(a), at(b), 15, .3, .5, PALE)
        canopy(m, w, at(a) + 1, at(b) - 1, 4.3)
    recessed_entry(m, w, at(-18.25))
    arched_entry(m, w, at(11.5))


def recessed_entry(m, w, s):
    """The 2020 entrance: dark portal, glass and hanging vertical fins."""
    w.panel(s, .2, 6.2, 5.2, warm("efd0a0"), .22)
    w.panel(s, 5.7, 6.2, 11.8, glass("477887"), .22)
    w.panel(s, 18.2, 6.2, 3.9, PANE, .22)
    for side in (-1, 1):
        w.box(s + side * 3.5, 0, .55, 1.1, 22.8, DARK, .3)
    w.box(s, 22.3, 7.5, 1.1, .6, DARK, .3)
    for z in (5.4, 17.6):
        w.box(s, z, 6.4, .35, .32, STEEL, .35)
    n = 9 if m.detail else 5
    for i in range(n):
        x = s + (i / (n - 1) - .5) * 5.5
        fin = warm("dfa765") if i % 2 == 0 else "ae7c4e"
        w.box(x, 8.4, .13, .14, 9.1, fin, .42)
        if m.detail:
            m.beam(w.pt(x, 8.4, .42), w.pt(s + (x - s) * .8, 6, .95), .06, fin, 4)


def arched_entry(m, w, s):
    """Older entrance: arched glass canopy below a dark upper terrace."""
    bays(m, w, s - 7.1, s + 7.1, 3, [("window", 10.2, 2.9), ("window", 14.2, 3)], 8.6, 18.6, 17)
    w.panel(s, .2, 8.8, 5.2, warm("ecc88c"), .1)
    for x in (-5, 5):
        w.box(s + x, 0, 1.2, .5, 8.6, PALE, .22)
        w.panel(s + x * 1.27, .6, 1.5, 3.6, SHOP, .1)
    band(w, s - 7.4, s + 7.4, 8.4, .4, .6, PALE)
    n = 8 if m.detail else 4
    for i in range(n):
        a, b = pi * i / n, pi * (i + 1) / n
        p, q = (s + 4.5 * cos(a), 5.1 + 1.8 * sin(a)), (s + 4.5 * cos(b), 5.1 + 1.8 * sin(b))
        m.quad(w.pt(*q, .1), w.pt(*p, .1), w.pt(*p, 2.9), w.pt(*q, 2.9), glass("81979a"))
        m.quad(w.pt(*p, .1), w.pt(*q, .1), w.pt(*q, 2.9), w.pt(*p, 2.9), glass("81979a"))
        m.beam(w.pt(*p, 2.9), w.pt(*q, 2.9), .14, DARK, 4)
    # Dark restaurant wall behind the terrace, then its rail.
    back = m.wall((4, -49.2), (19, -49.2))
    back.panel(7.5, 18.8, 15, 7.6, DARK, .04)
    for i in range(5):
        back.panel(1.7 + i * 2.9, 19.2, 2.3, 3.7, LIT[i % 3] if i in (1, 3) else PANE, .1)
    w.box(s, 19.8, 14.6, .12, .12, STEEL, -.2)
    if m.detail:
        for i in range(11):
            w.box(s - 7.2 + i * 1.44, 18.8, .09, .09, 1, STEEL, -.2)


def sixth_avenue(m):
    w = m.wall((W, N), (W, S))
    at = lambda y: N - y
    base = [("shop", .6, 3.3), ("window", 5.1, 3.4)]
    a, b = at(-23), at(S)
    w.panel((a + b) / 2, 0, b - a, 9.2, OCHRE, .03)
    bays(m, w, a + .6, b - .6, 5, base, 0, 9.2, 3, OCHRE, 1.4)
    bays(m, w, a + .6, b - .6, 5, [("window", 10.9, 3.4), ("tall", 16.2, 8.6)], 9.9, 28.5, 4)
    band(w, a, b + .5, 9.2, .7, .8, OCHRE)
    band(w, a, b + .1, 15, .35, .5, PALE)
    canopy(m, w, a, b, 4.3)
    # Cinema walls, mainly blank precast panels.
    bays(m, w, at(30) + .7, a - .7, 7, [("shop", .6, 4.2), ("vent", 6.7, 1.8), ("blank", 10.3, 6.9),
         ("blank", 18.6, 7), ("blank", 27, 6.6)], 0, 34.6, 8)
    for z in (9.3, 17.7, 26.1):
        band(w, at(30), a, z, .4, .5, STONE)
    canopy(m, w, at(24), at(-7), 6.7)
    northwest(m, w, .6, at(30))


def northwest(m, w, a, b):
    """Windowed Sixth and Olive pavilion above an ochre restaurant base."""
    w.panel((a + b) / 2, 0, b - a + .6, 9.2, OCHRE, .03)
    bays(m, w, a, b, 3, [("shop", .6, 3.3), ("window", 5.1, 3.4)], 0, 9.2, 6, OCHRE, 1.4)
    bays(m, w, a, b, 3, [("window", 10.8, 3.1), ("window", 15.4, 3.4), ("tall", 20.6, 5.7),
         ("blank", 28, 6.6)], 9.9, 36.5, 12)
    band(w, a - .6, b, 9.2, .7, .8, OCHRE)
    for z in (14.4, 19.4, 26.9):
        band(w, a, b, z, .4, .5, PALE)
    canopy(m, w, a, b, 4.3)


def olive_way(m):
    w = m.wall((E, N), (W, N))
    at = lambda x: E - x
    northwest(m, w, at(-13.5), at(W) - .6)
    northeast(m, w, .6, at(13.2))
    # Long wall between the pavilions is set back.
    r = m.wall((13.2, N - .6), (-13.5, N - .6))
    bays(m, r, .6, 5, 1, [("shop", .6, 4), ("vent", 6.7, 1.8), ("blank", 10.3, 11), ("blank", 23, 10.5)], 0, 34.6, 3)
    bays(m, r, 21.6, 26.1, 1, [("shop", .6, 4), ("vent", 6.7, 1.8), ("blank", 10.3, 11), ("blank", 23, 10.5)], 0, 34.6, 4)
    # Projecting glazed stair bay, 15 m wide and just below the main roof.
    m.box(-.5, 53.6, 6.2, 15, 2.2, 27.2, glass("557080"), top=ROOF)
    g = m.wall((7, 54.7), (-8, 54.7))
    for i in range(7):
        g.box(i * 2.5, 6.2, .24, .24, 27.2, STEEL, .06)
    for j in range(8 if m.detail else 5):
        g.box(7.5, 6.2 + 26.9 * j / (7 if m.detail else 4), 15, .22, .3, STEEL, .05)
    for i, j in ((0, 1), (4, 0), (2, 3), (5, 2)):
        g.panel(1.25 + i * 2.5, 7.1 + j * 6.7, 2, 2.8, LIT[(i + j) % 3], .03)
    r.panel(13.2, .3, 13, 5.2, SHOP, .1)
    for i in (0, 2, 3):
        r.panel(8.6 + i * 3.1, .5, 2.6, 3.7, LIT[i % 3], .16)


def northeast(m, w, a, b):
    bays(m, w, a, b, 3, [("vent", 14.3, 1.2), ("blank", 16.8, 7.8), ("blank", 26.2, 8.6)],
         13.4, 36.5, 15)
    band(w, a, b, 25, .4, .5, PALE)


def seventh_avenue(m):
    w = m.wall((E, S), (E, N))
    at = lambda y: y - S
    a, b = .6, at(-22.2)
    bays(m, w, a, b, 5, [("shop", .6, 3.3), ("window", 5.1, 3.4), ("window", 10.9, 3.4),
         ("tall", 16.2, 8.6)], 0, 27.6, 21)
    band(w, .1, b, 9.3, .45, .6, PALE)
    band(w, .1, b, 15, .3, .5, PALE)
    canopy(m, w, 1, b, 7.8)
    q = m.wall((E - .2, -21.6), (E - .2, 30))
    bays(m, q, .8, 50.8, 7, [("vent", 5.2, 2), ("blank", 10.3, 6.9), ("blank", 18.6, 7),
         ("blank", 27, 6.6)], 0, 34.6, 14)
    for z in (9.3, 17.7, 26.1):
        band(q, 0, 51.4, z, .4, .5, STONE)
    canopy(m, q, 2, 42, 7.8)
    for i in range(7):
        s = .8 + 50 * (i + .5) / 7
        if i == 5:   # parking entrance
            q.panel(s, 0, 5.3, 4.5, "36332f", .1)
            q.panel(s, 3.6, 4.8, .7, warm("e2a34d"), .14)
            q.box(s, 4.5, 5.6, .6, .5, OCHRE, .25)
        else:
            q.panel(s, .6, 5, 3.8, LIT[i % 3] if i in (0, 3) else SHOP, .1)
    northeast(m, w, at(30.4), at(N) - .6)


def glass_corner(m):
    """Tall 2020 entrance at Seventh and Olive, projecting past the old wall."""
    x0, x1, y0, y1, top = 18, 40.7, 33, 54.7, 13.3
    outline = [(E, y0), (x1, y0), (x1, y1), (x0, y1), (x0, N), (E, N)]
    m.prism(outline, 0, top, glass("6f8b93"), metal("d3d7d5"))
    # Timber-coloured interior screens seen as separate vertical lit panels.
    for p, q, n in (((x1, y0), (x1, y1), 8), ((x1, y1), (x0, y1), 8)):
        w = m.wall(p, q)
        step = w.length / n
        for i in range(n + 1):
            if m.detail or i % 2 == 0:
                w.box(i * step, 0, .22 if i % 2 else .38, .24, top, metal("d3d7d5"), .08)
        for i in (0, 1, 3, 4, 6):
            w.panel((i + .5) * step, .7, step - .55, 3.2, LIT[1], .03)
        for i in (2, 3, 5):
            w.panel((i + .5) * step, 6.4, step * .62, 5, LIT[2], .03)
        for z in (4.6, top - .5):
            w.box(w.length / 2, z, w.length, .3, .5, metal("d3d7d5"), .1)
        w.box(w.length / 2, 5.2, w.length - 1, 1.5, .14, glass("72868b"), .8)


def skylight(m):
    hub = (FLAT, -8)
    lift = lambda x: 30.2 + .5 * (x - FLAT) / 24
    fan = [(FLAT, -35.7)] + ARC[-2::-1] + [(FLAT, 18.6)]
    tints = [glass("8aa29c"), glass("7c9690"), glass("96aba3")]
    for i, (a, b) in enumerate(zip(fan, fan[1:])):
        m.tri((*hub, 30.2), (*a, lift(a[0])), (*b, lift(b[0])), tints[i % 3])
    # Sparse atrium light seen through individual roof panes.
    lights = ((2, .5, .66), (6, .66, .83), (10, .34, .5), (12, .66, .83))
    point = lambda p, t, h: (hub[0] + (p[0] - hub[0]) * t, hub[1] + (p[1] - hub[1]) * t,
                             30.2 + (lift(p[0]) - 30.2) * t + h)
    for i, r, s in lights:
        a, b = fan[i], fan[i + 1]
        m.quad(point(a, r, .03), point(a, s, .03), point(b, s, .03), point(b, r, .03), warm("a9bdb0"))
    frame = metal("d5dad5")
    def strip(a, b, wide, h):
        dx, dy = b[0] - a[0], b[1] - a[1]
        k = wide / 2 / (dx * dx + dy * dy) ** .5
        u, v = -dy * k, dx * k
        m.quad((a[0] - u, a[1] - v, a[2] + h), (b[0] - u, b[1] - v, b[2] + h),
               (b[0] + u, b[1] + v, b[2] + h), (a[0] + u, a[1] + v, a[2] + h), frame)
    for i, p in enumerate(fan):
        if 0 < i < len(fan) - 1 and (m.detail or i % 2 == 0):
            strip(point(p, 0, 0), point(p, 1, 0), .22 if m.detail else .4, .07)
    for t in ((.18, .34, .5, .66, .83) if m.detail else (.34, .66)):
        for a, b in zip(fan, fan[1:]):
            strip(point(a, t, 0), point(b, t, 0), .18 if m.detail else .4, .1)
    # The southern drum and its raised curved rim clear the lower roof.
    south = [(FLAT, -23), (FLAT, -35.7)] + ARC[-2:8:-1] + [(16.5, -21.6)]
    for a, b in zip(south, south[1:]):
        m.quad((*a, SOUTH), (*b, SOUTH), (*b, 31.4), (*a, 31.4), PALE)
        m.quad((*b, 30.2), (*a, 30.2), (*a, 31.4), (*b, 31.4), PALE)
    rim = lambda p: (hub[0] + (p[0] - hub[0]) * .975, hub[1] + (p[1] - hub[1]) * .975, 31.4)
    for a, b in zip(south[1:-1], south[2:-1]):
        m.quad((*a, 31.4), (*b, 31.4), rim(b), rim(a), PALE)
    m.box(FLAT + .2, -29.35, 30, .4, 12.7, 1.4, PALE, bottom=False)
    # Close the wedge where the drum meets the northern roof wall.
    p, q, r = (15.2, -14), (13.2, -19.5), (16.5, -21.6)
    m.cap([(16.3, -8), p, q, r], 31.4, PALE)
    m.quad((*p, 30.2), (16.3, -8, 30.2), (16.3, -8, 31.4), (*p, 31.4), PALE)
    m.quad((*q, 30.2), (*p, 30.2), (*p, 31.4), (*q, 31.4), PALE)
    if m.detail:
        # Low equipment set in a fan around the drum.
        for x, y, a in ((-6.4, -40.5, .05), (-2.2, -41, .1), (1.8, -40, .25), (5.6, -37.5, .5),
                        (9.4, -34, .7), (12.8, -29.5, .9)):
            m.box(x, y, SOUTH, 1.7, 4.4, 1.7, UNIT, a)


def roof(m):
    # Large units, screened rooms and ducts remain at both scales.
    for x, y, a, b, z, h, tint in [
        (-25.5, -32.8, 11.6, 14.6, SOUTH, 4.9, ROOM), (31, -36.9, 11.6, 14.6, SOUTH, 4.9, ROOM),
        (20.2, -32.7, 7.4, 9, SOUTH, 5.0, UNIT), (31.6, 46.8, 10, 9.6, NORTH, 3.3, ROOM),
        (-15.3, 7, 7.2, 10.8, WEST_ROOF, 1.9, UNIT), (-12.8, -1.7, 2.4, 6.3, WEST_ROOF, 1.7, UNIT),
        (-35.4, 6.8, 3.4, 9.2, WEST_ROOF, 1.2, UNIT), (-11.2, 45, 14.4, 2.4, NORTH, 2.8, UNIT),
        (-1.8, 36.1, 10.4, 2.8, NORTH, 2.8, UNIT), (.8, 26.8, 9.6, 3.2, NORTH, 2.6, UNIT),
        (-17.2, 49.4, 5.6, 3.4, NORTH, 2.8, UNIT), (18.6, 49.7, 5, 3.4, NORTH, 2.9, UNIT),
        (8, 50, 13.6, 1.9, NORTH, 2.7, metal("aab0ae")), (20.4, 45.8, 10.4, 2.4, NORTH, 2.7, metal("aab0ae")),
        (35.5, 13.4, 3.8, 6.8, NORTH, 2.8, UNIT), (32.8, 2, 8.2, 1.9, NORTH, 2.2, UNIT),
        (31.8, -4, 9.4, 1.8, NORTH, 2.2, UNIT),
    ]:
        m.box(x, y, z, a, b, h, tint, bottom=False)
    if not m.detail:
        return
    for x, y, a, b, z, h in [
        (-8.5, 41, 3.8, 3, NORTH, 1.9), (-8.5, 30.6, 3.8, 3, NORTH, 1.8), (-8.5, 25.9, 3.8, 3, NORTH, 1.8),
        (-13, 33, 1.7, 9, NORTH, 1.4), (6.4, 36.8, 2.6, 6, NORTH, 2.1), (6, 44, 3, 2.4, NORTH, 1.8),
        (12, 41, 1.6, 9, NORTH, 1.7), (13.5, 33.7, 3.8, 1.8, NORTH, 1.8), (14.5, 28, 4.6, 1.4, NORTH, 1.6),
        (9.6, 24.8, 2.6, 3, NORTH, 1.6), (24, 17.6, 4.8, 1.8, NORTH, 1.9), (29.3, 15.8, 2.8, 7, NORTH, 1.8),
        (-27, 15.8, 9, 3.6, NORTH, 1.7), (-31.6, 5, 2, 10.6, WEST_ROOF, .8), (-30, -18.8, 7.6, 1.2, WEST_ROOF, .9),
        (-32.6, -14.2, 4, 2.6, WEST_ROOF, .9), (31.5, -13, 6.4, 9, NORTH, .9), (22.7, -24.7, 11, 3.6, SOUTH, 2.8),
        (-35.4, -33, 2.2, 13, SOUTH, 2.1), (-13.6, -30, 3.2, 9, SOUTH, 2.0), (-31.4, -45.5, 1.8, 3.8, SOUTH, 2),
        (-28.3, -47.6, 2.8, 3.4, SOUTH, 2.7), (18.4, -45, 3.4, 3, SOUTH, 2.9), (22.6, -40, 5, 4.2, SOUTH, 2.7),
        (34.8, -24.7, 3.2, 3, SOUTH, 2.4),
    ]:
        m.box(x, y, z, a, b, h, UNIT, bottom=False)
        if a > 2.5 and b > 2.3:
            m.column(x, y, z + h, .75, .28, DARK, 8)
    for x, y in ((-26, 38), (-31, 27), (25, 34), (30, 24), (22, 8), (-24, -8), (-30, -5)):
        m.column(x, y, WEST_ROOF if y < 11 and x < 0 else NORTH, .3, .9, STEEL, 6)


def skybridge(m):
    """Glazed bridge over Sixth Avenue, stopping at the opposite facade."""
    x0, x1, y0, y1, low, high = -59.7, W, -19.6, -14, 14.7, 18.7
    mid, long = (x0 + x1) / 2, x1 - x0
    m.box(mid, -16.8, low, long, 5.6, .5, STEEL)
    m.box(mid, -16.8, high - .35, long, 5.6, .35, metal("a9b0b1"))
    for y, p, q in ((y0, (x0, y0 + .2), (x1, y0 + .2)), (y1, (x1, y1 - .2), (x0, y1 - .2))):
        w = m.wall(p, q)
        w.panel(long / 2, low + .5, long, 3.15, glass("7a959d"), 0)
        n = 10 if m.detail else 5
        for i in range(n + 1):
            w.box(long * i / n, low + .4, .15, .15, 3.3, STEEL, .06)
        for i in (1, 4, 7):
            w.panel(long * (i + .5) / 10, high - 1.25, long / 10 - .3, .5, LIT[1], .04)
        w.box(long / 2, low + 1.5, long, .1, .1, STEEL, .08)
        # Triangular truss under each side.
        if m.detail:
            for i in range(8):
                a, b = x0 + long * i / 8, x0 + long * (i + 1) / 8
                c = (a + b) / 2
                m.beam((a, y, low), (c, -16.8, low - 1.2), .09, STEEL, 4)
                m.beam((c, -16.8, low - 1.2), (b, y, low), .09, STEEL, 4)
        # Lidar shows a fan of stays rising from both edges to the wall.
        out = y + (3.6 if y > -16.8 else -3.6)
        for reach in ((.35, .68, .96) if m.detail else (.6, .96)):
            m.wire((x1 - long * reach, y, high), (W - .2, out, 28.2), .055, "c1c6c7")
    m.beam((x0, -16.8, low - 1.2), (x1, -16.8, low - 1.2), .16, STEEL, 4)


def build(m):
    masses(m)
    eaves(m)
    pine_street(m)
    sixth_avenue(m)
    olive_way(m)
    seventh_avenue(m)
    glass_corner(m)
    skylight(m)
    roof(m)
    skybridge(m)
    for x, y in ((-18.2, -54.4), (11.5, -54.6)):
        m.light(x, y, 3.8, 6, "ffd29a")
    m.light(39.9, 53.8, 4, 7, "ffd9a8")
