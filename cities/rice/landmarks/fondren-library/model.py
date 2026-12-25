"""Fondren Library, Rice University. Original geometry from USGS lidar sections.

+X is the quadrangle front, +Y the north end. Roof levels, wall lines, the
eight projecting bays on the west and the rooftop plant are measured. Window
rhythm and arch profiles are drawn by eye.
"""
from math import cos, pi, sin
from art import brick, glass, metal, rectangle, warm

PLACE = dict(name="Fondren Library", at=[-95.40004134, 29.71814572], angle=24.3,
             group="attraction", order=1, view=[-3, 0, 7, 18.35, 55, 283],
             anchor=[0, 0, 25.5], offset=.25, detail=60, replace=[])

BRICK = brick("cfa383")
STONE = "e4dac6"
TRIM = "ebe3d2"
BAND = "c79a7c"
SLATE = "6b7076"
FRAME = "33413f"
WHITE = "dcdad3"
GREY = "a9a9a6"
UNIT = metal("a7aeb0")
DARK = [glass("4b6470"), glass("566f79"), glass("425a67")]
LIT = [warm("e8c48e"), warm("dcb67f")]

# South and north ends of each brick projection on the west front.
BAYS = [(-41.1, -35.2), (-30.9, -24.3), (-20, -13.7), (-9.4, -2.7),
        (2, 8.3), (13.1, 19.6), (23.9, 30.9), (34.7, 41.1)]
WEST, RECESS, SPINE = -41.5, -39.75, -18.35


def pane(*key):
    """The same scattered rooms stay occupied at either level of detail."""
    n = 17
    for k in key:
        n = (n*31+k*k*7+k*13+5) % 1009
    return LIT[n % 2] if n % 10 < 3 else DARK[n % 3]


def inset(ring, d):
    """Offset a rectilinear counterclockwise ring. Positive moves inward."""
    out = []
    for i, (x, y) in enumerate(ring):
        a, c = ring[i-1], ring[(i+1) % len(ring)]
        dx = dy = 0
        for (px, py), (qx, qy) in ((a, (x, y)), ((x, y), c)):
            if abs(px-qx) > abs(py-qy):
                dy = d if qx > px else -d
            else:
                dx = -d if qy > py else d
        out.append((x+dx, y+dy))
    return out


def block(m, ring, roof, top, wall=BRICK, deck=WHITE, base=-1, rim=.34):
    """Walls, a pale stone coping and a roof sunk behind the parapet."""
    m.sides(ring, base, ring, top-rim, wall)
    lip, inner = inset(ring, -.09), inset(ring, .42)
    m.sides(lip, top-rim, lip, top, TRIM)
    m.cap(lip, top, TRIM, [inner])
    m.sides(inner[::-1], roof, inner[::-1], top, WHITE)
    m.cap(inner, roof, deck)


def opening(m, w, s, z, width, h, paint, bars=1, edge=.24):
    w.panel(s, z-edge, width+2*edge, h+2*edge, TRIM, .05)
    w.panel(s, z, width, h, paint, .1)
    if m.detail:
        for j in range(1, bars+1):
            w.panel(s, z+h*j/(bars+1)-.05, width, .1, FRAME, .14)


def stack(m, w, s, z, width, floors, pitch, h, key):
    """One stone-framed vertical strip of windows over slate panels."""
    total = floors*pitch
    w.panel(s, z, width+.5, total, TRIM, .05)
    w.panel(s, z+.12, width, total-.24, SLATE, .08)
    for j in range(floors):
        b = z+pitch*j+(pitch-h)*.35
        w.panel(s, b, width, h, pane(key, j), .12)
        if m.detail:
            w.panel(s, b-.09, width, .09, TRIM, .15)
            w.panel(s, b+h/2-.04, width, .08, FRAME, .15)


def arches(m, a, b, count, top=5.1, radius=1.62, spring=2.75, depth=.75, back=True):
    """Open round arches with real thickness and a brick ring."""
    w = m.wall(a, b)
    step, n = w.length/count, 10 if m.detail else 6
    for i in range(count):
        c = step*(i+.5)
        arc = [(c-radius*cos(pi*j/n), spring+radius*sin(pi*j/n)) for j in range(n+1)]
        for out, flip in ((0, False), (-depth, True)):
            if flip and not (back and m.detail):
                continue
            def face(*p):
                p = [w.pt(s, z, out) for s, z in p]
                m.quad(*(p[::-1] if flip else p), STONE)
            face((step*i, -1), (c-radius, -1), (c-radius, top), (step*i, top))
            face((c+radius, -1), (step*(i+1), -1), (step*(i+1), top), (c+radius, top))
            for (s, z), (t, y) in zip(arc, arc[1:]):
                face((s, z), (t, y), (t, top), (s, top))
        reveal = [(c-radius, 0)]+arc+[(c+radius, 0)]
        for (s, z), (t, y) in zip(reveal, reveal[1:]):
            m.quad(w.pt(s, z), w.pt(s, z, -depth), w.pt(t, y, -depth), w.pt(t, y), TRIM)
        for (s, z), (t, y) in zip(arc, arc[1:]):
            k = 1+.26/radius
            p, q = ((c+(u-c)*k, spring+(v-spring)*k) for u, v in ((s, z), (t, y)))
            m.quad(w.pt(s, z, .04), w.pt(t, y, .04), w.pt(*q, .04), w.pt(*p, .04), BAND)
    # Courses of brick laid between the limestone blocks.
    if m.detail:
        for z in (4.72, 5.12):
            w.panel(w.length/2, z, w.length, .1, BAND, .06)


def stacks_wing(m):
    ring = []
    for south, north in BAYS[::-1]:
        ring += [(RECESS, north), (WEST, north), (WEST, south), (RECESS, south)]
    ring = [(SPINE, -41.1), (SPINE, 41.1)]+ring[1:-1]
    block(m, ring, 12.7, 13.95)
    plinth = inset(ring, -.06)
    m.sides(plinth, -1, plinth, 1.3, STONE)
    m.cap(plinth, 1.3, STONE, [ring])
    for i, (south, _) in enumerate(BAYS):
        # Slots face sideways out of each projection, away from the west sun.
        w = m.wall((WEST, south), (RECESS, south))
        if i:
            stack(m, w, w.length/2, 1.4, 1, 4, 2.95, 1.35, 20+i)
    for k, w in enumerate((m.wall((WEST, -41.1), (SPINE, -41.1)),
                           m.wall((SPINE, 41.1), (WEST, 41.1)))):
        stack(m, w, w.length*(.62 if k else .38)+4, 1.4, 1.2, 4, 2.95, 1.35, 40+k)
    # The older east side shows above and beyond the two reading rooms.
    w = m.wall((SPINE, -41.1), (SPINE, 41.1))
    for i in range(7):
        s = 1.7+2.92*i
        low = s < 11.3
        stack(m, w, s, 1.5 if low else 7.6, 1.35, 4 if low else 2, 2.95, 1.7, 50+i)
    for i in range(4):
        stack(m, w, 72+2.7*i, 7.6, 1.35, 2, 2.95, 1.7, 60+i)
    # The west door occupies the central recess, below a thin steel canopy.
    w = m.wall((RECESS, 2), (RECESS, -2.7))
    w.panel(2.35, 0, 4.1, 3.05, FRAME, .1)
    for i in range(4):
        w.panel(.85+i, .1, .88, 2.8, warm("d9b27c") if i in (1, 2) else DARK[0], .15)
    m.box(-41.6, -.2, 3.13, 3.7, 3.7, .14, metal("cfd3d2"))
    for y in (-1.9, 1.5):
        m.beam((-43.2, y, -.5), (-43.2, y, 3.13), .06, metal("bfc5c5"), 4)
    m.light(-41.7, -.2, .4, 2.6, "ffd09a")
    # Small walled service yard at the southwest corner.
    block(m, rectangle(-35.4, -42.2, 4.2, 2.7), 3.45, 3.85, rim=.2)


def reading_rooms(m):
    south = [(-19.4, -29.5), (24.9, -29.5), (24.9, -7), (16.8, -7), (16.8, -17.6), (-19.4, -17.6)]
    north = [(-19.4, 28.2), (17.9, 28.2), (17.9, 40.1), (-19.4, 40.1)]
    block(m, south, 7, 7.35)
    block(m, north, 6.7, 7.1)
    for k, (a, b, n) in enumerate((((SPINE, -29.5), (24.3, -29.5), 9),
                                   ((17.9, 40.1), (SPINE, 40.1), 8))):
        w = m.wall(a, b)
        w.panel(w.length/2, -1, w.length, 2.1, STONE, .06)
        for i in range(n):
            opening(m, w, w.length*(i+.5)/n, 1.6, 1.75, 3.9, pane(70+k, i), 4, .32)
    # Tall reading room windows look out through the arcade.
    for k, (x, y, z, n) in enumerate(((24.9, -28.4, -8.2, 6), (17.9, 29.8, 39.4, 3), (17.75, 9, 28.6, 5))):
        w = m.wall((x, y), (x, z))
        for i in range(n):
            opening(m, w, w.length*(i+.5)/n, .7, 1.6, 3.7, pane(80+k, i), 4, .15)


def upper_blocks(m):
    north = [(-18.25, 7), (17.75, 7), (17.75, 29.25), (-18.25, 29.25)]
    south = [(-18.25, -18.6), (17.8, -18.6), (17.8, -7), (-18.25, -7)]
    block(m, north, 12.85, 13.8, deck=GREY)
    block(m, south, 15.7, 16.05)
    # Quadrangle front: five tall bays north, two beneath four small panes south.
    w = m.wall((17.75, 7.75), (17.75, 29.25))
    for i in range(5):
        opening(m, w, 2.75+3.42*i, 6.9, 1.45, 5, pane(10, i), 5, .22)
    w = m.wall((17.8, -18.6), (17.8, -7.75))
    for i in range(2):
        opening(m, w, 3.9+3.75*i, 7.8, 1.45, 4.1, pane(11, i), 4, .22)
    for i in range(4):
        opening(m, w, 2.95+1.88*i, 13.1, .78, 1.35, pane(12, i), 1, .06)
    # Garden sides, above the low roofs.
    w = m.wall((-18.25, -18.6), (17.8, -18.6))
    for i in range(9):
        s = 2.4+3.9*i
        opening(m, w, s, 9.2, 1.55, 1.65, pane(13, i), 1, .28)
        opening(m, w, s, 13.1, 1.15, 1.35, pane(14, i), 1, .06)
    w = m.wall((17.75, 29.25), (-18.25, 29.25))
    for i in range(9):
        opening(m, w, 2.4+3.9*i, 8.1, 1.45, 3.9, pane(15, i), 4, .22)


def tower(m):
    ring = [(-20, -7.75), (19.5, -7.75), (19.5, 7.75), (-20, 7.75)]
    block(m, ring, 18.65, 20.45, rim=.42)
    w = m.wall(ring[1], ring[2])
    c = w.length/2
    w.box(c, 6.6, 6.95, .3, 11.1, TRIM, .02)
    for i in range(3):
        s = c+(i-1)*2.25
        w.panel(s, 6.9, 1.42, 10.5, SLATE, .22)
        for j in range(4):
            z = 7.05+2.62*j
            w.panel(s, z, 1.42, 2.02, pane(30+i, j), .26)
            if m.detail:
                for k in (1, 2):
                    w.panel(s, z+.673*k-.04, 1.42, .08, FRAME, .3)
    if m.detail:
        for i in (-1, 1):
            w.box(c+i*1.125, 6.7, .3, .24, 11, TRIM, .3)
    # Entrance doors in the shade of the middle arches.
    for i in range(3):
        s = c+(i-1)*4.6
        w.panel(s, 0, 2.7, 3.9, TRIM, .06)
        w.panel(s, .1, 2.2, 3.55, warm("dcb47b") if i == 1 else DARK[1], .11)
        if m.detail:
            w.panel(s, .1, .09, 2.5, FRAME, .16)
            w.panel(s, 2.55, 2.2, .11, FRAME, .16)
    for k, (a, b, z) in enumerate((((-18, -7.75), (17.5, -7.75), 16.75), ((17.5, 7.75), (-18, 7.75), 15.5))):
        w = m.wall(a, b)
        for i in range(9):
            opening(m, w, w.length*(i+.5)/9, z, 1.25, 1.45, pane(33+k, i), 1, .08)
    if m.detail:
        for w in m.walls(ring):
            w.panel(w.length/2, 19.35, w.length, .13, TRIM, .04)


def arcade(m):
    plan = [(24.3, -47.2), (30.1, -47.2), (30.1, -7.5), (30.65, -7.5), (30.65, 7.9),
            (24.5, 7.9), (24.5, 49.3), (17.2, 49.3), (17.2, 7), (19, 7), (19, -7.4), (24.3, -7.4)]
    m.prism(plan, -1, .32, "a5826b")
    block(m, plan, 5.77, 6.5, STONE, base=5.1, rim=.3)
    m.cap(plan[::-1], 5.1, "e6dfd1")
    arches(m, (30.1, -47.2), (30.1, -7.5), 8)
    arches(m, (30.65, -7.5), (30.65, 7.9), 3)
    arches(m, (24.5, 7.9), (24.5, 49.3), 8)
    arches(m, (30.65, 7.9), (24.5, 7.9), 1)
    arches(m, (24.3, -47.2), (30.1, -47.2), 1)
    arches(m, (24.5, 49.3), (17.2, 49.3), 1)
    arches(m, (24.3, -29.6), (24.3, -47.2), 4)
    arches(m, (17.2, 49.3), (17.2, 40.2), 2)
    for x, y in ([(27.3, -44.7+9.9*i) for i in range(4)] + [(27.5, -5), (27.5, 5)]
                 + [(21.2, 10.5+10.4*i) for i in range(4)]):
        m.light(x, y, .5, 4.6, "ffc88f")


def rooftop(m):
    for x0, x1, y0, y1, z, top, paint in (
            (-12.4, -5.9, -6.2, -1.2, 18.65, 21.15, "c5beb3"),
            (-5.9, .7, -6.1, -2.2, 18.65, 20.3, UNIT),
            (11.9, 19, -7.25, -2.5, 18.65, 20.25, WHITE),
            (-19.5, -16.7, -7.25, -2.5, 18.65, 20.25, WHITE),
            (-13.2, -11.1, 3.6, 7, 18.65, 20.4, UNIT),
            (-7.6, -4.3, 4, 7, 18.65, 20.4, UNIT),
            (-23, -19.1, 21.6, 25, 12.7, 13.8, WHITE),
            (-17.6, -13.6, 20.6, 24.3, 12.85, 13.9, WHITE),
            (-24.9, -20.1, -8.8, -5.4, 12.7, 13.8, WHITE),
            (-32.7, -31.3, 35.3, 37.6, 12.7, 13.4, UNIT),
            (-32.7, -31.3, -37.8, -35.5, 12.7, 13.4, UNIT)):
        m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, paint, bottom=False)
    # Vents and one slender mast, each supported by raised survey returns.
    for x, y, z, r, top in ((-12.1, 5.5, 20.4, .28, 22.7), (-6.4, 5.6, 20.4, .28, 21.7),
                            (6, -1.6, 18.65, .45, 22.4), (-10.3, -5.9, 21.15, .07, 25.3)):
        m.column(x, y, z, r, top-z, metal("b9bfc0"), 8 if m.detail else 4)
    if m.detail:
        for y in (-5, -2.4):
            m.column(-9.2, y, 21.15, .8, .18, "6d7678", 10)
        for x in (-4.3, -1):
            m.column(x, -4.1, 20.3, .9, .16, "5f696c", 10)


def build(m):
    stacks_wing(m)
    reading_rooms(m)
    upper_blocks(m)
    tower(m)
    arcade(m)
    rooftop(m)
