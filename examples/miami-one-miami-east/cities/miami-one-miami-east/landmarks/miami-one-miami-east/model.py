"""One Miami East, the thin bayfront slab where the Miami River meets Biscayne Bay."""
from math import hypot
from art import glass, metal, warm

FLOOR = 2.845             # storey pitch from the balcony edges in the survey
FIRST, LAST = 3, 43       # balcony slabs, counted from the ground
SLAB = .15                # height of slab zero
BASE, BAND, DECK, EAVE = 8.2, 125.3, 127.1, 128.05
DEEP = 1.5                # balcony recess


def inset(ring, d):
    """Parallel copy of a counterclockwise ring. Positive goes inward."""
    out, n = [], len(ring)
    for i in range(n):
        (ax, ay), (bx, by), (cx, cy) = ring[i-1], ring[i], ring[(i+1) % n]
        u, v = (bx-ax, by-ay), (cx-bx, cy-by)
        p, q = hypot(*u), hypot(*v)
        m, k = (-u[1]/p, u[0]/p), (-v[1]/q, v[0]/q)
        s = d/(1+m[0]*k[0]+m[1]*k[1])
        out.append((bx+s*(m[0]+k[0]), by+s*(m[1]+k[1])))
    return out


SOUTH, NORTH = -12.08, 12.36
PROW, NOSE = (30.6, -7.31), (35.58, NORTH)
OUTLINE = [(-34, SOUTH), (15.25, SOUTH), (15.31, -10.06), PROW, NOSE, (-34, NORTH),
           (-34, 8.24), (-35, 8.24), (-35, -8.18), (-34, -8.18)]
HULL = [(-35.05, SOUTH-.05), (15.3, SOUTH-.05), (30.65, -7.4), (35.65, NORTH+.05), (-35.05, NORTH+.05)]

# Roof screen. A folded wall that dips in the middle and climbs to the bay.
CROWN = [(-34.95, -8.18, 132.95), (-19.67, -5.32, 130.6), (-6.15, -5.02, 134.5),
         (9.36, -11.35, 133.6), (*PROW, 140.05), (*NOSE, 137.2), (20.38, NORTH, 134.4),
         (8.24, 8.06, 134.7), (-17.69, 10.83, 131.3), (-34.95, 8.24, 132.95)]

PLACE = dict(name="One Miami East", at=[-80.185409, 25.771711], angle=1.7,
             group="attraction", view=[0, 0, 68, 17.55, 62, -38], detail=62,
             replace=[HULL], lot=dict(ground=inset(HULL, -1), surface="plaza"))

WHITE = "f6f4ee"
CREAM = "ece9df"
SHADE = "c3c3bd"
BLUE = "b4c8e6"
DEEPBLUE = "9db8de"
EDGE = "e4e8ea"
GREEN = metal("6fb23c")
COBALT = metal("2f74b8")
PANE = glass("3c5a68")
TEAL = glass("3f8f98")
FRAME = metal("d5dcdf")
ROOF = "b9b8b2"
PLANT = metal("a5abad")
DARK = metal("50585d")
ROOMS = [warm("a08c70"), warm("94897a"), warm("a99676")]

# Widths from the west corner: b balcony, p blue pier, t tall window, w white.
RIVER = [("b", 5.2), ("d", 3.2), ("b", 5.2), ("p", 3.4), ("b", 5.6), ("p", 5.4), ("b", 5.6), ("p", 3.63)]
CITY = [("b", 5.4), ("p", 4), ("b", 5.4), ("d", 4), ("b", 5.4), ("p", 4),
        ("b", 5.4), ("p", 4), ("b", 5.4), ("d", 4), ("b", 5.4), ("p", 4)]


def level(k):
    return SLAB+k*FLOOR


def occupied(side, bay, floor):
    n = (side*7919 + bay*104729 + floor*1299709 + bay*floor*31) & 0xffffffff
    n = ((n ^ n >> 13)*1274126177) & 0xffffffff
    n ^= n >> 16
    return ROOMS[n//100 % 3] if n % 100 < 17 else None


def screen(m, ring, tops, foot, thick, paint, inner, cope):
    """Closed parapet with a sloping top and a visible inside face."""
    back = inset(ring, thick)
    for i in range(len(ring)):
        j = (i+1) % len(ring)
        a, b, c, d = ring[i], ring[j], back[i], back[j]
        s, t = tops[i], tops[j]
        m.quad((*a, foot), (*b, foot), (*b, t), (*a, s), paint)
        m.quad((*d, foot), (*c, foot), (*c, s), (*d, t), inner)
        m.quad((*a, s), (*b, t), (*d, t), (*c, s), cope)


def balconies(m, wall, side, rooms, front=-.1):
    """A run of continuous slabs. The piers hide the parts between bays."""
    mid, run = wall.length/2, wall.length
    for k in range(FIRST, LAST+1):
        z = level(k)
        accent = {1: GREEN, 5: COBALT}.get(k % 8)
        if accent:
            wall.panel(mid, z-.24, run, .34, accent, max(front, 0)+.06)
        else:
            # The distant slab stands in for its railing too.
            wall.panel(mid, z-.24, run, .26 if m.detail else .72, EDGE, front)
        if m.detail:
            a, b, c, d = (wall.pt(s, z+.02, o) for s, o in ((0, front), (run, front), (run, -DEEP), (0, -DEEP)))
            m.quad(a, b, c, d, SHADE)
            e, f, g, h = ((*p[:2], z-.24) for p in (a, b, c, d))
            m.quad(h, g, f, e, WHITE)
            for h in (.42, .74, 1.08):
                m.wire(wall.pt(0, z+h, front-.05), wall.pt(run, z+h, front-.05), .035 if h > 1 else .018, FRAME)
        for j, (s, w) in enumerate(rooms):
            tint = occupied(side, j, k)
            if tint:
                wall.panel(s, z+.12, w*.84, 2.24, tint, .06-DEEP)
    if m.detail:
        for s, w in rooms:
            for t in (-w/2, 0):
                wall.panel(s+t, BASE, .11 if t else .07, BAND-BASE, FRAME, .1-DEEP)


def tall_window(m, wall, s, w, side, foot, out=.05):
    wall.panel(s, foot, w, BAND-foot, TEAL, out)
    for k in range(FIRST, LAST+1):
        z = level(k)
        if z < foot:
            continue
        tint = occupied(side, 60, k)
        if tint:
            wall.panel(s, z+.35, w*.8, 1.9, tint, out+.05)
        if m.detail:
            wall.panel(s, z-.2, w, .42, EDGE, out+.04)
    if m.detail:
        wall.panel(s, foot, .09, BAND-foot, FRAME, out+.09)


def long_side(m, wall, side, bays, start):
    s, rooms = start, []
    for kind, w in bays:
        c = s+w/2
        if kind == "b":
            rooms += [(c-w/4, w/2), (c+w/4, w/2)]
            wall.box(c, 0, w, 1.4, BASE, WHITE, -.72)
            if m.detail:
                wall.panel(c, 4.7, w-.5, 1.7, PANE, .04)
                wall.panel(c, .5, w-.9, 2.8, PANE, .04)
        else:
            wall.box(c, 0, w, DEEP+.1, BAND+.05, DEEPBLUE if kind == "d" else BLUE, -(DEEP+.1)/2, False)
        s += w
    part = m.wall(wall.xy(start), wall.xy(s))
    balconies(m, part, side, [(c-start, w) for c, w in rooms])


def tower(m):
    # Dark recessed volume, then the white end blocks which frame the balconies.
    south, bay = m.wall(OUTLINE[2], PROW), m.wall(PROW, NOSE)
    corner = inset(OUTLINE, DEEP)[3]
    cut = bay.length-4.2
    core = [(-31, SOUTH+DEEP), (9, SOUTH+DEEP), (9, -7.6), south.xy(9.3, -DEEP), corner,
            bay.xy(cut, -DEEP), (28, 8.1), (28, NORTH-DEEP), (-31, NORTH-DEEP)]
    m.prism(core, 0, BAND+.05, PANE, cap=False)
    west = [(-34, SOUTH), (-29.6, SOUTH), (-29.6, NORTH), (-34, NORTH)]
    m.prism(west, 0, BAND, WHITE, cap=False)
    m.box(-34, .03, 0, 2, 16.42, BAND, CREAM, top=False, bottom=False)
    m.prism([(7.63, SOUTH), (15.25, SOUTH), OUTLINE[2], south.xy(9.3), south.xy(9.3, -2.2), (7.63, -7)],
            0, BAND, CREAM, cap=False)
    m.prism([(26.8, 8.1), bay.xy(cut, -2.2), bay.xy(cut), NOSE, (26.8, NORTH)], 0, BAND, WHITE, cap=False)

    river = m.wall((-34, SOUTH), (15.25, SOUTH))
    city = m.wall(NOSE, (-34, NORTH))
    long_side(m, river, 0, RIVER, 4.4)
    long_side(m, city, 1, CITY[::-1], 8.78)
    for i, s in enumerate((42.45, 44.85)):
        tall_window(m, river, s, 1.6, 2+i, BASE+1)
    for i, s in enumerate((5.6, 7.9)):
        tall_window(m, city, s, 1.6, 4+i, BASE+1)
    tall_window(m, south, 1.3, 1.5, 6, BASE+1)
    # A narrow light slot runs up the west end above the neighbouring garage.
    tall_window(m, m.wall((-35, 8.24), (-35, -8.18)), 8.21, 2.5, 7, 35.7)

    # Balconies wrap the prow in one folded line.
    a = m.wall(south.xy(9.3), PROW)
    b = m.wall(PROW, bay.xy(cut))
    balconies(m, a, 8, [(a.length*(i+.5)/3, a.length/3) for i in range(2)], .18)
    balconies(m, b, 9, [(1.6+(b.length-1.6)*(i+.5)/7, (b.length-1.6)/7) for i in range(7)], .18)
    for wall in (a, b):
        wall.box(wall.length/2, BASE-.9, wall.length+.2, DEEP+.35, 1.25, WHITE, -(DEEP-.35)/2)
        n = 2 if wall is a else 4
        for i in range(n):
            x, y = wall.xy(wall.length*(i+.35)/n, -.6)
            m.column(x, y, 0, .55, BASE-.9, WHITE, 10 if m.detail else 6, cap=False)
        if m.detail:
            for z in (.1, 3.9):
                wall.panel(wall.length/2, z, wall.length, .16, FRAME, .06-DEEP)
            for i in range(round(wall.length/1.9)):
                wall.panel(1.9*i+.9, 0, .1, BASE-.9, FRAME, .07-DEEP)
        for i in range(2 if wall is a else 5):
            wall.panel(wall.length*(i+.5)/(2 if wall is a else 5), .4, 1.5, 3.1, ROOMS[i % 3], .1-DEEP)
        m.light(*wall.xy(wall.length/2, .8), 4, 8, "ffd6a0")


def summit(m):
    m.prism(OUTLINE, BAND, DECK, WHITE, cap=ROOF, bottom=True)
    screen(m, OUTLINE, [EAVE]*len(OUTLINE), DECK, .38, WHITE, SHADE, EDGE)
    ring = [p[:2] for p in CROWN]
    screen(m, inset(ring, .03), [p[2] for p in CROWN], DECK, .5, CREAM, SHADE, EDGE)
    # Roofs tucked behind the highest corner.
    m.prism([(24.6, 3), (32.6, 3), (34.8, 11.7), (25.6, 11.7)], DECK, 134.7, CREAM, ROOF)
    m.prism([(22.9, -7.9), (30, -6.6), (32.5, 3), (24.6, 3)], DECK, 131.9, CREAM, ROOF)
    for x, y, w, d, h in [(6, 4.7, 7.7, 5, 5.6), (16, 6.7, 7, 4.6, 5.8), (-2.3, -3, 8.6, 5.6, 5.4),
                          (-12, -1.2, 6, 5.8, 3), (6.5, -1.6, 5.4, 3, 2.9), (14.6, -1.6, 7.4, 3, 2.8)]:
        m.box(x, y, DECK, w, d, h, PLANT if h < 4 else CREAM, top=ROOF, bottom=False)
    for x in (7.5, 12.6, 17.6):
        m.box(x, -6, DECK, 3.6, 3.6, 2.7, PLANT, top=SHADE, bottom=False)
        if m.detail:
            m.box(x, -6, DECK+2.7, 2.6, 2.6, .12, DARK, bottom=False)
    for x, y, z in ((6, 4.7, DECK+5.6), (16, 6.7, DECK+5.8)):
        m.column(x, y, z, 1.75, .55, PLANT, 14 if m.detail else 8, cap=DARK)
    m.box(-24.6, 5.1, DECK, .4, 7, 5, SHADE, bottom=False)
    if m.detail:
        for x, y, w, d, h in [(-20.6, -1.8, 2.2, 2.2, 1.7), (-17, -1.6, 2.4, 3, 2.4), (-24, -5, 1.4, 1.2, 1.9),
                              (1, 2.6, 15, .5, 1.6), (20.6, 1, 1.2, 8, 2)]:
            m.box(x, y, DECK, w, d, h, PLANT, bottom=False)


def build(m):
    tower(m)
    summit(m)
