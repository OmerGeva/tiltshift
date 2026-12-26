"""Katong Shopping Centre, 865 Mountbatten Road, Singapore, 1973.

The origin is the middle of the main block, with Mountbatten Road on the
negative Y side and Haig Road to the west. Plan extents follow two approximate
Open Buildings outlines. Heights and facade divisions are estimates.
"""
from math import cos, pi, sin, tau

from art import Model, glass, metal, rectangle, standing_seam, warm, washed

W, E = -52.4, 52.4                # main block, over the overhanging boxes
S, N = -16.35, 16.35
WING = [-68.2, -8.55, -53.4, 16.05]
STEP = (N - S) / 8                # six portholes and two blank end bays fill the east end

PLACE = dict(
    name="Katong Shopping Centre",
    at=[103.90106073, 1.30389767],
    angle=27.51,
    group="attraction",
    view=[-9, 0, 12, 18.15, 58, 14],
    detail=70,
    # The west mask also takes in the stair, the lift and the open corner forecourt.
    replace=[[W, S, E, N], [-68.6, -16.7, -52.4, 16.1]],
    lot=dict(ground=[[-68.8, -16.9], [52.9, -16.9], [52.9, 16.6], [-68.8, 16.6]], surface="plaza"),
)

BLUE = standing_seam("4f93cc")    # corrugated concrete, painted
PLAIN = "4f93cc"
RIM = "3f7db3"
YELLOW = "eba73c"
SHADE = "cf8d2c"
SOFFIT = "d9d6cc"
ROOF = "a9aaa6"
DECK = "7d8082"
WHITE = washed("eceae2")
PANE = glass("33454b")
LAMP = warm("33454b")             # the same glass by day, an occupied room at night
SHOP = glass("4a585d")
OPEN = warm("4a585d")
VOID = "23282b"
CURTAIN = glass("a9c4bd")
HOME = warm("a9c4bd")
BAR = metal("2c3336")
STEEL = metal("d8dcdc")

BOX0, BOX1 = 9.4, 15.8            # lower blue box, parking on levels 3 and 4
TOP0, TOP1 = 23.6, 29.8           # upper blue box, level 7
DECK_Z = 13.2
SLAB_E = 41.0                     # east wall of levels 5 and 6


def disc(m, w, s, z, r, tint, out):
    n = 16 if m.detail else 8
    for i in range(1, n - 1):
        p = [w.pt(s + r * cos(tau * j / n), z + r * sin(tau * j / n), out) for j in (0, i, i + 1)]
        m.tri(*p, tint)


def skin(m, a, b, z0, z1, holes, r, z, tint=BLUE, depth=.5, back=VOID, lit=None, on=(), rails=False):
    """One wall with round openings, cut through up close and flat far away."""
    w = m.wall(a, b)
    if not m.detail:
        m.quad(w.pt(0, z0), w.pt(w.length, z0), w.pt(w.length, z1), w.pt(0, z1), tint)
        for i, s in enumerate(holes):
            disc(m, w, s, z, r, lit if i in on else back, .07)
        return w
    n = 16
    ring = [[(s + r * cos(tau * j / n), z + r * sin(tau * j / n)) for j in range(n)] for s in holes]
    flat = Model()
    flat.cap([(0, z0), (w.length, z0), (w.length, z1), (0, z1)], 0, PLAIN, [q[::-1] for q in ring])
    for p in flat.faces:
        m.tri(*[w.pt(q[0], q[1]) for q in p[:3]], tint)
    for i, (s, path) in enumerate(zip(holes, ring)):
        for (u, h), (v, k) in zip(path, path[1:] + path[:1]):
            m.quad(w.pt(u, h), w.pt(v, k), w.pt(v, k, -depth), w.pt(u, h, -depth), RIM)
        disc(m, w, s, z, r, lit if i in on else back, -depth)
        if rails:
            for h in (.42, .78):
                half = (r * r - (r - h) ** 2) ** .5
                w.panel(s, z - r + h, 2 * half, .09, YELLOW, -depth + .12)
        else:
            w.panel(s, z + r * .38, 1.84 * r, .08, BAR, -depth + .05)
            w.panel(s, z - r * .92, .07, r * 1.3, BAR, -depth + .05)
    return w


def ribbon(m, a, b, z, h, on, step=2.9, margin=.35):
    """A long office window: one dark sheet, with single rooms lit."""
    w = m.wall(a, b)
    n = max(1, round((w.length - 2 * margin) / step))
    step = (w.length - 2 * margin) / n
    w.panel(w.length / 2, z, w.length - 2 * margin, h, PANE, .05)
    for i in on:
        if i < n:
            w.panel(margin + (i + .5) * step, z + .08, step - .12, h - .16, LAMP, .08)
    if m.detail:
        for i in range(n + 1):
            w.panel(margin + i * step, z, .1, h, BAR, .11)
    return w


def parapet(m, box, z, top, floor, tint=PLAIN, t=.35):
    """Inner faces, coping and floor behind an outer wall already drawn."""
    x0, y0, x1, y1 = box
    outer = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    inner = [(x0 + t, y0 + t), (x1 - t, y0 + t), (x1 - t, y1 - t), (x0 + t, y1 - t)]
    m.cap(outer, top, tint, [inner[::-1]])
    for a, b in zip(inner, inner[1:] + inner[:1]):
        m.quad((*b, z), (*a, z), (*a, top), (*b, top), tint)
    m.cap(inner, z, floor)


def shops(m):
    """Two raised shop floors behind blue piers, under the overhanging box."""
    x0, x1, y0, y1 = -50, 44.5, -13.3, 14.9
    m.sides(rectangle((x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0), 0,
            rectangle((x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0), BOX0, YELLOW)
    w = m.wall((x0, y0), (x1, y0))
    bays, bay = 13, w.length / 13
    door = 9
    for i in range(bays):
        s = (i + .5) * bay
        if i == door:
            continue
        w.panel(s, .1, bay - .9, 1.35, SHOP, .04)
        for k, z in enumerate((2.5, 6.4)):
            w.panel(s, z, bay - .7, 2.35, SHOP, .05)
            for j in range(3):
                if (i * 5 + k * 3 + j * 7) % 11 < 3:
                    w.panel(s + (j - 1) * (bay - .7) / 3, z + .08, (bay - .7) / 3 - .14, 2.19, OPEN, .08)
            if m.detail:
                for j in range(7):
                    w.panel(s + (j - 3) * (bay - .7) / 6, z, .08, 2.35, BAR, .11)
    for i in range(bays + 1):
        w.box(i * bay, 0, .62, .7, BOX0, PLAIN, out=.2, top=False)
    # The gray awning over the sunken front shops.
    for a, b in ((0, door), (door + 1, bays)):
        p, q = a * bay, b * bay
        m.quad(w.pt(p, 1.55, 2.6), w.pt(q, 1.55, 2.6), w.pt(q, 2.05, .56), w.pt(p, 2.05, .56), "8b9498")
        m.quad(w.pt(p, 1.42, 2.6), w.pt(q, 1.42, 2.6), w.pt(q, 1.55, 2.6), w.pt(p, 1.55, 2.6), "6f787c")
        m.quad(w.pt(q, 1.42, 2.6), w.pt(p, 1.42, 2.6), w.pt(p, 1.9, .56), w.pt(q, 1.9, .56), "777d7f")
    # Entrance: a grand stair, glass doors, and a blank fascia panel.
    s = (door + .5) * bay
    w.panel(s, 1.6, bay - .7, 7.4, SHOP, .05)
    w.panel(s, 1.7, bay - 1.6, 2.5, OPEN, .09)
    w.panel(s, 4.75, bay - .7, 1.15, WHITE, .16)
    steps = 8 if m.detail else 3
    for i in range(steps):
        d = 3.0 * (i + 1) / steps
        w.box(s, 0, bay - .7, d, 1.6 * (steps - i) / steps, "cfc4b2", out=d / 2)
    if m.detail:
        for z in (6.9, 7.9):
            w.panel(s, z, bay - .7, .1, BAR, .11)
        for j in range(5):
            w.panel(s + (j - 2) * (bay - .7) / 5, 5.95, .09, 3.0, BAR, .11)
    m.light(w.xy(s, 1.5)[0], w.xy(s, 1.5)[1], 4.2, 6, "ffd9a0")
    # East end: shops set back behind a loggia on tall piers.
    e = m.wall((x1, y0), (x1, y1))
    for z in (2.5, 6.4):
        e.panel(11.5, z, 21, 2.35, SHOP, .05)
        for j in ((1, 4) if z < 3 else (2,)):
            e.panel(2.5 + j * 3.5, z + .08, 3.3, 2.19, OPEN, .08)
        if m.detail:
            for j in range(13):
                e.panel(1 + j * 1.75, z, .08, 2.35, BAR, .11)
    m.box(47.6, .8, 0, 6.2, 28.2, 1.6, YELLOW)
    for y in (-12.9, -4.6, 3.7, 12):
        m.box(50.2, y, 1.6, .8, .8, BOX0 - 1.6, PLAIN, top=False, bottom=False)
    if m.detail:
        for z in (2.15, 2.6):
            m.rail([(44.8, -13.1, z), (50.5, -13.1, z), (50.5, 14.6, z)], .035, STEEL, 4)
    # North: plain painted walls between blue piers.
    n = m.wall((x1, y1), (x0, y1))
    for i in range(14):
        n.box(i * n.length / 13, 0, .62, .5, BOX0, PLAIN, out=.1, top=False)


def lower_box(m):
    x0 = -50.0
    long = [4.9 + STEP * i for i in range(24)]
    r, z = 1.36, 12.0
    kw = dict(lit=warm("5c5a4e"), rails=True)
    skin(m, (x0, S), (E, S), BOX0, BOX1, long, r, z, on=(4, 11, 18), **kw)
    skin(m, (E, S), (E, N), BOX0, BOX1, [6.05 + STEP * i for i in range(6)], r, z, on=(3,), **kw)
    # The north side is cut by the stair tower.
    skin(m, (E, N), (-16, N), BOX0, BOX1, [5.6 + STEP * i for i in range(15)], r, z, on=(2, 9), **kw)
    skin(m, (-24, N), (x0, N), BOX0, BOX1, [3.0, 7.05], r, z, **kw)
    m.wall((-16, N), (-24, N)).panel(4, BOX0, 8, BOX1 - BOX0, BLUE, 0)
    skin(m, (x0, N), (x0, S), BOX0, BOX1, [], r, z)
    m.cap([(x0, S), (x0, N), (E, N), (E, S)], BOX0, SOFFIT)
    parapet(m, (x0, S, E, N), DECK_Z, BOX1, DECK)
    if m.detail:
        for i in range(11):
            m.box(49.6, -14 + 2.6 * i, DECK_Z + .01, 4.8, .1, .02, "d9d9d2", bottom=False)
    for x, y in ((51.4, -8), (51.4, 6), (46, -15.6), (46, 15.6), (51.4, 15.2)):
        m.column(x, y, BOX1, .06, 1.5, STEEL, 5, cap=False)
        m.dome(x, y, BOX1 + 1.4, .3, .5, warm("eef0ec"), 7, 3)
    for y in (-14.7, -12.6, -10.4):
        m.box(52.1, y, BOX1, .22, .4, 2.2, STEEL)


def offices(m):
    """Levels 5 and 6, set back between the two blue boxes."""
    x0, x1, y0, y1 = -49.6, SLAB_E, -14.2, 14.2
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    low = BOX1 - 1.0
    m.sides(ring, low, ring, TOP0, YELLOW)
    m.sides(ring, DECK_Z, ring, low, "4a4f52")
    m.cap([(x0, y0), (x0, y1), (x1, y1), (x1, y0)], low, SHADE)
    for y in (-13.8, -4.6, 4.6, 13.8):
        m.box(x1 + .1, y, DECK_Z, .7, .7, BOX1 - DECK_Z, PLAIN)
    lit = (((3, 4, 11, 19, 25), (1, 7, 14, 15, 22, 28)),
           ((2, 8), (5,)), ((4, 13, 14, 27), (6, 18, 24)), ((3, 9), (6, 7)))
    for (a, b), rows in zip(zip(ring, ring[1:] + ring[:1]), lit):
        for z, on in zip((17.3, 21.3), rows):
            ribbon(m, a, b, z, 2.15, on)
    if m.detail:
        w = m.wall(ring[0], ring[1])
        for i, s in enumerate((9, 17, 25.5, 28, 37, 40, 49, 52, 58, 61, 67, 73, 80, 86)):
            w.box(s, 16.35 + 4 * (i % 3 == 1), .95, .45, .75, "d3d4cf", out=.35)


def upper_box(m):
    x1, r, z = 43.0, 1.36, 26.4
    kw = dict(back=CURTAIN, lit=HOME, depth=.3)
    # Blank wall is left at the corner that carries a sign on the real building.
    south = [15.8 + STEP * i for i in list(range(10)) + [16, 17, 18]]
    skin(m, (W, S), (x1, S), TOP0, TOP1, south, r, z, on=(1, 2, 7, 11), **kw)
    skin(m, (x1, S), (x1, N), TOP0, TOP1, [6, 10.05, 22.6, 26.65], r, z, on=(2,), **kw)
    skin(m, (x1, N), (-16, N), TOP0, TOP1, [6 + STEP * i for i in (0, 1, 2, 5, 6, 7, 10, 11, 12)], r, z,
         on=(3, 7), **kw)
    skin(m, (-24, N), (W, N), TOP0, TOP1, [2.6 + STEP * i for i in range(4)], r, z, on=(1,), **kw)
    m.wall((-16, N), (-24, N)).panel(4, TOP0, 8, TOP1 - TOP0, BLUE, 0)
    skin(m, (W, N), (W, S), TOP0, TOP1, [3.2 + STEP * i for i in range(6)], r, z, on=(0, 4), **kw)
    m.cap([(W, S), (W, N), (x1, N), (x1, S)], TOP0, SOFFIT)
    parapet(m, (W, S, x1, N), TOP1 - .55, TOP1, ROOF)
    # Rooftop plant and masts, kept at both levels of detail.
    for x, y, a, b, h in ((9, -9, 5, 2.2, 1.3), (16, -9, 3.2, 2.2, 1.1), (-6, 6, 6, 4, 1.7), (28, 5, 4.5, 3, 1.4)):
        m.box(x, y, TOP1 - .55, a, b, h, "b9bdbc")
    for x, y, h in ((-46, -11, 2.4), (38.5, 3, 3.6)):
        m.beam((x, y, TOP1 - .55), (x, y, TOP1 + h), .07, STEEL, 4)
        m.beam((x - .8, y, TOP1 + h - .4), (x + .8, y, TOP1 + h - .4), .05, STEEL, 4)
    for i in range(4):                      # floodlight arms at the corner
        a = 2 + 3.2 * i
        for p, q in (((W + a, S + .2), (W + a, S - 1.5)), ((W + .2, S + a), (W - 1.5, S + a))):
            m.beam((*p, TOP1), (*q, TOP1 + .7), .05, BAR, 4)
            m.box(*q, TOP1 + .6, .34, .34, .2, BAR)


def east_stair(m):
    """Zigzag escape stair from the parking deck up the east wall."""
    x, d = SLAB_E + 1.25, 2.0
    m.box(x - .3, 1.3, DECK_Z, 1.4, .5, TOP0 + 3.2 - DECK_Z, YELLOW)
    lo, hi, z = -2.6, 4.4, DECK_Z
    for i in range(3):
        a, b, t = z, z + 4.0, 1.05
        out = x + d / 2 + 1.1
        p = [(lo, b), (hi, a)]
        for f in (out, out - 1.5):
            face = [(f, p[0][0], p[0][1]), (f, p[1][0], p[1][1]), (f, p[1][0], p[1][1] + t), (f, p[0][0], p[0][1] + t)]
            m.quad(*face, YELLOW)
            m.quad(*face[::-1], SHADE)
        m.quad((out - 1.5, lo, b), (out - 1.5, hi, a), (out, hi, a), (out, lo, b), SHADE)
        m.quad((out, lo, b + .2), (out, hi, a + .2), (out - 1.5, hi, a + .2), (out - 1.5, lo, b + .2), "d8b277")
        m.box(x + .6, lo - .75, b, 3.0, 1.5, 1.05, YELLOW)
        z += 4.0


def west_wing(m):
    x0, y0, x1, y1 = WING
    z0, z1, r = 5.0, 13.6, 1.36
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.sides(ring, 0, ring, z0, YELLOW)
    skin(m, (x0, y0), (x1, y0), z0, z1, [5.4, 9.8], r + .1, 8.2, back=PANE, lit=LAMP, on=(1,))
    skin(m, (x1, y0), (x1, y1), z0, z1, [], r, 8)
    n = skin(m, (x1, y1), (x0, y1), z0, z1, [], r, 8)
    skin(m, (x0, y1), (x0, y0), z0, z1, [2.2 + STEP * i for i in range(6)], r, 8.2, back=PANE, lit=LAMP, on=(1, 4))
    parapet(m, (x0, y0, x1, y1), z1 - .6, z1, ROOF)
    for s in (3.2, 5.6, 8.0, 10.4):
        n.panel(s, 10.6, 1.2, .8, PANE, .05)
    # Restaurant windows under the wing, and its open side entrance.
    w = m.wall((x0, y1), (x0, y0))
    w.panel(13.4, 2.3, 21.6, 2.2, PANE, .05)
    for i in (1, 5, 6):
        w.panel(2.6 + 2.7 * i + 1.35, 2.38, 2.5, 2.04, LAMP, .08)
    if m.detail:
        for i in range(9):
            w.panel(2.6 + 2.7 * i, 2.3, .1, 2.2, BAR, .11)
    m.quad(w.pt(1.5, 4.35, 1.1), w.pt(24.1, 4.35, 1.1), w.pt(24.1, 4.95, .1), w.pt(1.5, 4.95, .1), "dedcd4")
    m.quad(w.pt(24.1, 4.35, 1.1), w.pt(1.5, 4.35, 1.1), w.pt(1.5, 4.9, .1), w.pt(24.1, 4.9, .1), SOFFIT)
    w = m.wall((x0, y0), (x1, y0))
    w.panel(8.9, 0, 10.4, 4.7, PLAIN, .05)
    w.panel(8.9, .1, 9.2, 4.1, SHOP, .09)
    w.panel(6.2, .3, 3.2, 2.6, OPEN, .13)
    # Low link into the main block.
    m.box(-51.6, 7.5, 0, 3.8, 15, 12.2, YELLOW, top=ROOF)
    m.box(-51.6, 15.05, 5, 3.6, .2, 7.2, BLUE)


def south_west_towers(m):
    # Faceted yellow stair with dark window bands.
    c = .8
    x0, x1, y0, y1 = -54.9, -50.1, -12.7, -8.4
    ring = [(x0 + c, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0 + c)]
    z = 0
    for h, tint in ((.9, YELLOW), (2.3, PANE), (1.7, YELLOW), (2.1, PANE), (1.7, YELLOW), (2.1, PANE)):
        m.sides(ring, z, ring, z + h, tint)
        z += h
    m.prism(ring, z, 14.3, YELLOW, cap=SHADE)
    disc(m, m.wall(ring[0], ring[1]), 1.9, 12.7, .5, VOID, .06)
    # Glass lift in a blue frame, up to level 5.
    x0, x1, y0, y1 = -53.6, -50.05, -16.3, -12.75
    top = 18.6
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.prism(ring, 0, top, PLAIN)
    m.prism([(x0 - .2, y0 - .2), (x1 + .2, y0 - .2), (x1 + .2, y1 + .2), (x0 - .2, y1 + .2)], top - .4, top + .1, PLAIN,
            bottom=True)
    for a, b in ((ring[0], ring[1]), (ring[3], ring[0])):
        w = m.wall(a, b)
        for i in range(4):
            w.panel(w.length / 2, .5 + 4.0 * i, 2.7, 3.55, LAMP if i == 1 else glass("6d838b"), .05)
            if m.detail:
                w.panel(w.length / 2, .5 + 4.0 * i, .09, 3.55, BAR, .09)
                w.panel(w.length / 2, 2.7 + 4.0 * i, 2.7, .09, BAR, .09)


def north_tower(m):
    y0, y1, top = 14.2, 17.0, 30.9
    m.box(-17.9, (y0 + y1) / 2, 0, 3.8, y1 - y0, top, YELLOW)
    m.box(-22, (y0 + y1) / 2, 0, 4.4, y1 - y0, top, BLUE, top=PLAIN)
    m.box(-18, 15.5, top, 2.4, 1.9, .9, YELLOW)
    w = m.wall((-16, y1), (-19.8, y1))
    for i in range(7):
        w.panel(1.9, 2.2 + 4.0 * i, 1.7, 2.1, VOID, .04)
        w.box(1.9, 1.4 + 4.0 * i, 2.2, .3, .85, YELLOW, out=.12)
        if i in (1, 4):
            w.panel(1.9, 3.7 + 4.0 * i, 1.1, .3, warm("d8d0bd"), .07)


def canopy(m):
    """Space-frame canopy over the drop-off, with sloping glass above it."""
    x = -50 + 9.5 * 94.5 / 13
    y0, y1, w = -24.6, -14.9, 14.0
    lo, hi = 6.0, 7.1
    nx, ny = 4, 3
    top = [[(x + w * (i / nx - .5), y0 + (y1 - y0) * j / ny, hi) for j in range(ny + 1)] for i in range(nx + 1)]
    low = [[(x + w * ((i + .5) / nx - .5), y0 + (y1 - y0) * (j + .5) / ny, lo) for j in range(ny)] for i in range(nx)]
    if m.detail:
        for g, r in ((top, .06), (low, .06)):
            for i in range(len(g)):
                for j in range(len(g[0])):
                    if i + 1 < len(g):
                        m.beam(g[i][j], g[i + 1][j], r, STEEL, 3)
                    if j + 1 < len(g[0]):
                        m.beam(g[i][j], g[i][j + 1], r, STEEL, 3)
        for i in range(nx):
            for j in range(ny):
                for a, b in ((0, 0), (1, 0), (0, 1), (1, 1)):
                    m.beam(low[i][j], top[i + a][j + b], .045, STEEL, 3)
    m.box(x, (y0 + y1) / 2, hi + .06, w + .3, y1 - y0 + .3, .1, "bcc6c7")
    if not m.detail:
        m.box(x, (y0 + y1) / 2, lo, w - 2, y1 - y0 - 2, .3, "b8c0c1")
    for d in (-4.6, 4.6):
        m.column(x + d, -20.6, 0, .75, 3.0, "8d857a", 12 if m.detail else 7)
        m.column(x + d, -20.6, 3.0, .42, lo - 3, STEEL, 10 if m.detail else 6, cap=False)
    # Sloping glass from the blue box down to the canopy.
    a, b = x - 5.4, x + 5.4
    tilt = glass("7f989c")
    p = [(a, -18.9, 7.3), (b, -18.9, 7.3), (b, -16.5, BOX0 + .3), (a, -16.5, BOX0 + .3)]
    m.quad(*p, tilt)
    m.quad(*p[::-1], tilt)
    if m.detail:
        for i in range(7):
            u = a + (b - a) * i / 6
            m.beam((u, -18.95, 7.32), (u, -16.5, BOX0 + .36), .05, BAR, 4)
    m.light(x, -20, 5.4, 7, "ffe2b8")


def build(m):
    m.box(-7.95, -.15, 0, 121.5, 33.3, .07, "b7a393", bottom=False)
    shops(m)
    lower_box(m)
    offices(m)
    upper_box(m)
    east_stair(m)
    west_wing(m)
    south_west_towers(m)
    north_tower(m)
    canopy(m)
