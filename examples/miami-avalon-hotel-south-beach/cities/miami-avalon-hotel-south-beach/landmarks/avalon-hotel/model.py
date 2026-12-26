"""Avalon Hotel, 700 Ocean Drive, Miami Beach. Albert Anis, 1941.

Ocean Drive is on the negative Y side and 7th Street on the negative X side.
Outline, roof, tower, canopy and ledge heights follow the federal lidar.
"""
from art import circle, glass, leaf, lit, metal, warm, washed

OUTLINE = [[-10.35, -14.55], [9.65, -14.55], [9.65, 23.75], [-11.75, 23.75],
           [-11.75, 19.8], [-10.45, 19.8], [-10.45, 16.55], [-7.95, 16.55],
           [-7.95, 13.6], [-6.75, 13.6], [-6.75, -1.4], [-10.35, -1.4]]

PLACE = dict(name="Avalon Hotel", at=[-80.13166, 25.77695], angle=78.9,
             group="attraction", view=[-1.5, -3, 6.5, 19.75, 64, -50], detail=52,
             replace=[OUTLINE],
             lot=dict(ground=[-12.6, -18.7, 10.3, 23.76], surface="plaza"))

WHITE = washed("f1f0ea")
YELLOW = washed("efcf7c")
GREEN = "2f8a6c"
SOFFIT = "dedcd4"
REVEAL = "c3c5cb"
GROOVE = "cfcfc9"
FRAME = "c9cdd0"
ROOF = "dfddd6"
UNIT = metal("b5b9ba")
POLE = metal("d5d7d6")
PANE = glass("36434c")
ROOM = warm("36434c")
SHOP = glass("2b363d")
DARK = "3b4143"
PAVING = "c9b3a6"

ROOFTOP = 11.57
CANOPY = 4.05
SOUTH_WALL, EAST_WALL = -8.6, -12.2        # ground floor behind the porch
FLOOR = .66


def bay(m, w, s, z, width, height, lit_room=False, out=.05, leaves=2):
    """A casement pair. The same rooms are lit at both scales."""
    if m.detail:
        w.panel(s, z-.07, width+.14, height+.14, FRAME, out)
    w.panel(s, z, width, height, ROOM if lit_room else PANE, out+.03)
    if m.detail:
        for i in range(1, leaves):
            w.panel(s-width/2+width*i/leaves, z, .09, height, FRAME, out+.05)
        for i in range(1, 4):
            w.panel(s, z+height*i/4-.02, width, .04, FRAME, out+.045)


def ledge(m, w, a, b, z, depth=.72, h=.16):
    w.box((a+b)/2, z, b-a, depth, h, GREEN, depth/2, WHITE)


def body(m):
    porch = [(4.6, -14.55)] + [tuple(p) for p in OUTLINE[1:]] + [
        (-10.35, -2.4), (SOUTH_WALL, -2.4), (SOUTH_WALL, EAST_WALL), (4.6, EAST_WALL)]
    m.prism(porch, 0, 3.8, WHITE, cap=False)
    ring = [tuple(p) for p in OUTLINE]
    m.prism(ring, 3.8, ROOFTOP, WHITE, cap=ROOF)
    walls = m.walls(ring)
    tops = [13, 12.55, 12.6, 12.6, 12.6, 12.6, 12.6, 12.6, 12.6, 12.6, 13, 13]
    for w, top in zip(walls, tops):
        w.box(w.length/2, ROOFTOP, w.length, .28, top-ROOFTOP, WHITE, -.14)
    return walls


def ocean_front(m, w):
    """Five wide bays between continuous ledges, north of the tower."""
    a, b = 4.15, 19.7
    for z in (7.3, 10.42):
        ledge(m, w, a, b, z)
    for z in (5.55, 8.65):
        ledge(m, w, a, b, z, .2, .11)
    for f, z in enumerate((5.72, 8.82)):
        for i in range(5):
            s = 5.4+3.2*i
            if m.detail:
                for t in (-1.1, 1.1):
                    w.panel(s+t, z-.05, .37, 1.6, REVEAL, .025)
            bay(m, w, s, z, 1.72, 1.5, (f, i) in ((0, 3), (1, 1)))
            if m.detail and f:
                w.panel(s, 10.86, .84, .1, DARK, .03)
    for i in range(4):
        ornament(m, w, 7+3.2*i)
    # Shop window and its plain white awning, beyond the canopy.
    s = 17.5
    bay(m, w, s, 1.35, 2.3, 1.95, True, leaves=3)
    m.quad(w.pt(s-1.75, 2.95, 1.35), w.pt(s+1.75, 2.95, 1.35),
           w.pt(s+1.75, 3.85, .05), w.pt(s-1.75, 3.85, .05), "f4f2ec")
    m.quad(w.pt(s-1.75, 2.72, 1.35), w.pt(s+1.75, 2.72, 1.35),
           w.pt(s+1.75, 2.95, 1.35), w.pt(s-1.75, 2.95, 1.35), "e6e4de")


def ornament(m, w, s):
    """A fluted green panel held in a yellow frame on the parapet."""
    w.panel(s, 11.83, .92, .8, YELLOW, .035)
    w.panel(s, 11.97, .66, .66, WHITE, .05)
    w.panel(s, 12.06, .42, .57, GREEN, .07)
    if m.detail:
        for t in (-.105, 0, .105):
            w.panel(s+t, 12.06, .03, .57, "1f6a52", .085)


def seventh_street(m, walls):
    front = walls[11]
    for z in (7.3, 10.42):
        ledge(m, front, 0, 8.85, z)
    for z in (5.55, 8.65):
        ledge(m, front, 0, 8.85, z, .2, .11)
    for f, z in enumerate((5.72, 8.82)):
        for i, (s, width) in enumerate(((1.65, 1.72), (4.3, .95), (6.9, 1.72))):
            bay(m, front, s, z, width, 1.5, (f, i) == (0, 2), leaves=2 if width > 1 else 1)
    for s in (2.9, 5.7):
        ornament(m, front, s)
    # The long wing steps back behind a planted court.
    courts = ((9, ((1.3, .95), (3.5, 1.72), (5.9, .95), (8.3, 1.72), (10.7, .95), (13.1, 1.72))),
              (7, ((1.45, 1.5),)), (5, ((1.6, 1.5),)), (3, ((1.95, 1.72),)))
    for k, bays in courts:
        w = walls[k]
        for z in (4.1, 7.2, 10.35):
            ledge(m, w, 0, w.length, z, .6, .14)
        for f, z in enumerate((2.45, 5.6, 8.7)):
            for i, (s, width) in enumerate(bays):
                bay(m, w, s, z, width, 1.42, (k*5+f*7+i*3) % 11 == 2, leaves=2 if width > 1 else 1)


def plain_sides(m, walls):
    for k, n in ((1, 11), (2, 6)):
        w = walls[k]
        for f, z in enumerate((1.6, 5.55, 8.75)):
            for i in range(n):
                s = w.length*(i+.5)/n
                bay(m, w, s, z, 1.02, 1.4, (k*3+f*5+i*7+f*i) % 13 == 4, leaves=1)


def tower(m):
    x0, x1, y0, y1 = -10.42, -6.2, -14.63, -10.2
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.prism(ring, 3.9, 13.6, YELLOW, cap=False)
    flare = [(13.6, 0), (14.05, .22), (14.32, 1)] if m.detail else [(13.6, 0), (14.32, 1)]
    slab = [(-11, -15.35), (-5.7, -15.35), (-5.7, -9.9), (-11, -9.9)]

    def at(k):
        return [(a+(c-a)*k, b+(d-b)*k) for (a, b), (c, d) in zip(ring, slab)]
    for (z, k), (top, j) in zip(flare, flare[1:]):
        m.prism(at(k), z, top, YELLOW, cap=False, roof=at(j))
    m.prism(slab, 14.32, 14.5, YELLOW, cap=ROOF)
    m.box(-6.45, -9.3, ROOFTOP, 2.9, 1.2, 14.05-ROOFTOP, WHITE, top=ROOF, bottom=False)

    # Corner bay: windows meet at the corner between projecting ledges.
    east, south = 1.95, 2.6
    q = .1
    bx, by = x0-q+(east+q)/2, y0-q+(south+q)/2
    m.box(bx, by, 5.55, east+q, south+q, 6.6, WHITE)
    e = m.wall((x0-q, y0-q), (x0+east, y0-q))
    s = m.wall((x0-q, y0+south), (x0-q, y0-q))
    for z, room in ((5.72, False), (8.82, True)):
        bay(m, e, e.length/2, z, e.length-.22, 1.5, room, .02)
        bay(m, s, s.length/2, z, s.length-.22, 1.5, room, .02)

    def corner(z, d, h, tint=GREEN):
        m.box((x0-d+x0+east)/2, (y0-d+y0+south)/2, z, east+d, south+d, h, tint, top=WHITE)
    for z in (5.48, 8.6):
        corner(z, .22, .13)
    for z in (7.3, 10.42):
        corner(z, .8, .17)
    for z in (12.1, 12.5, 12.9):
        corner(z, .68, .15)
        if m.detail:
            corner(z+.15, .5, .14, WHITE)
    if m.detail:
        for z in [7.72+.17*i for i in range(5)] + [10.85+.19*i for i in range(6)]:
            for w in (e, s):
                w.panel(w.length/2, z, w.length, .035, GROOVE, .02)

    # Stacked corbel, flagpole and flag.
    px, py = -7.3, -15.6
    for i, z in enumerate((12.45, 12.8, 13.15)):
        d = .72+.2*i
        m.box(px, y0-d/2, z, .85, d, .2, GREEN, top=WHITE)
        m.box(px, y0-d/2+.03, z+.2, .72, d-.06, .15, WHITE, bottom=False)
    m.beam((px, py, 13.4), (px, py, 17.7), .045, POLE, 5 if m.detail else 3)
    dx, dy = -1.9, -.55

    def cloth(a, b, z, h, tint):
        p = [(px+dx*t, py+dy*t, z+v-.28*t) for t, v in ((a, 0), (b, 0), (b, h), (a, h))]
        m.quad(*p, tint)
        m.quad(*p[::-1], tint)
    n = 7 if m.detail else 3
    for i in range(n):
        cloth(.02, 1, 16.5+1.12*i/n, 1.12/n, "b5353c" if i % 2 == 0 else "f3f0e9")
    # The canton sits proud of the stripes on both faces.
    for o in (-.025, .025):
        p = [(px+dx*t, py+dy*t+o, z-.28*t) for t, z in ((.02, 17.02), (.42, 17.02), (.42, 17.6), (.02, 17.6))]
        m.quad(*(p if o < 0 else p[::-1]), "35446f")


def porch(m):
    outer, inner, end = -16.4, EAST_WALL, 4.7
    # A single L of concrete wraps the corner. Both undersides are drawn.
    ring = [(-11.75, outer), (end, outer), (end, inner), (SOUTH_WALL, inner),
            (SOUTH_WALL, -1.35), (-11.75, -1.35)]
    m.prism(ring, 3.82, CANOPY, GREEN, cap=WHITE)
    for x0, y0, x1, y1 in ((-11.75, outer, end, inner), (-11.75, inner, SOUTH_WALL, -1.35)):
        m.quad((x0, y1, 3.8), (x1, y1, 3.8), (x1, y0, 3.8), (x0, y0, 3.8), SOFFIT)
    # Blank rails stand where the sign letters would be.
    m.box(-1.2, -15.6, CANOPY, 7.4, .1, .24, WHITE)
    m.box(-11, -6.2, CANOPY, .1, 5.4, .24, WHITE)
    # The raised terrace leaves a gap at the entrance steps.
    m.box(-3.65, -14.3, 0, 16.5, 4.2, FLOOR, PAVING, bottom=False)
    for x0, x1 in ((-11.9, -2.2), (2.3, 4.6)):
        m.box((x0+x1)/2, -17.15, 0, x1-x0, 1.5, FLOOR, PAVING, bottom=False)
    m.box(-10.25, -6.8, 0, 3.3, 10.8, FLOOR, PAVING, bottom=False)
    for x, y in ((-10.05, -14.25), (-3.4, -14.25), (3.1, -14.25), (-10.05, -8.2), (-10.05, -2.75)):
        m.box(x, y, FLOOR, .56, .56, 3.8-FLOOR, WHITE, top=False, bottom=False)

    e = m.wall((SOUTH_WALL, inner), (4.6, inner))
    s = m.wall((SOUTH_WALL, -2.4), (SOUTH_WALL, inner))
    for t, width, room in ((1.5, 2.1, True), (4.35, 2.1, False), (7.25, 2.1, True)):
        shopfront(m, e, t, width, 2.3, room)
    shopfront(m, e, 9.75, 1.85, 2.75, True, doors=True)
    m_disc(m, e, 12.15, 1.95, .42)
    for t, room in ((1.6, False), (4.7, True), (7.8, False)):
        shopfront(m, s, t, 1.8, 2.55, room, doors=True)
    for x, y in ((-6.6, -14.4), (-.1, -14.4), (-9.7, -5.4)):
        m.light(x, y, 3.1, 4.6, "ffd29a")
        if m.detail:
            m.cap(circle(x, y, .24, 10)[::-1], 3.78, lit("ffe2ae"))
    # Parapet of the terrace, with square openings, broken by the entrance steps.
    for a, b in (((-12, -17.95), (-2.2, -17.95)), ((2.3, -17.95), (4.8, -17.95)), ((-12, -1.4), (-12, -17.95))):
        w = m.wall(a, b)
        w.box(w.length/2, 0, w.length, .2, 1.1, WHITE)
        w.box(w.length/2, 1.1, w.length+.1, .32, .1, WHITE)
        if m.detail:
            n = round(w.length/.65)
            for i in range(n):
                q = w.length*(i+.5)/n
                w.panel(q, .72, .3, .27, DARK, .115)
    n = 3 if m.detail else 1
    for i in range(n):
        m.box(.05, -16.6-.36*i, 0, 4.5, .36, .5-.16*i, PAVING, bottom=False)
    if m.detail:
        for x in (-2.05, 2.15):
            m.rail([(x, -17.7, 0), (x, -17.7, .95), (x, -16.5, 1.55), (x, -16.5, .66)], .025,
                   metal("d9ad4a"), 4)


def m_disc(m, w, s, z, r):
    for q, tint, out in ((r+.09, FRAME, .03), (r, SHOP, .05)):
        ring = [w.pt(s+x, z+y, out) for x, y in circle(0, 0, q, 14 if m.detail else 8)]
        for a, b in zip(ring[1:], ring[2:]):
            m.tri(ring[0], a, b, tint)


def shopfront(m, w, s, width, height, room, doors=False):
    z = FLOOR+(.04 if doors else .5)
    if m.detail:
        w.panel(s, z-.04, width+.18, height+.13, FRAME, .03)
    w.panel(s, z, width, height, ROOM if room else SHOP, .055)
    if m.detail:
        if doors:
            w.panel(s, z, .1, height, FRAME, .075)
            w.panel(s, z+2.05, width, .08, FRAME, .07)


def rooftop(m):
    # Stair room, tall elevator housing, rear room and scattered plant.
    m.box(.25, -3.4, ROOFTOP, 6.5, 3.2, 14.15-ROOFTOP, WHITE, top=ROOF, bottom=False)
    m.box(-.25, -3.4, 14.15, 3.05, 3.1, 4.65, WHITE, top=ROOF, bottom=False)
    if m.detail:
        w = m.wall((-1.775, -4.95), (1.275, -4.95))
        for z in (14.35, 14.6, 14.85, 15.1):
            w.panel(w.length/2, z, w.length, .045, GROOVE, .02)
    m.box(-.75, 22.3, ROOFTOP, 4.4, 2.3, 14.15-ROOFTOP, WHITE, top=ROOF, bottom=False)
    for x, y in ((-2, 4.6), (-2, 6.3), (-2, 8), (-2, 9.7), (-2, 11.4), (0, 4.4), (1.1, 12.7), (8, -3.3)):
        m.box(x, y, ROOFTOP, .95, .95, .95, UNIT, bottom=False)
        if m.detail:
            m.cap(circle(x, y, .35, 8), ROOFTOP+.97, DARK)


def garden(m):
    for i in range(5):
        k = i % 2
        m.box(-11.15, .55+2.75*i, 0, 1.3+.15*k, 2.7, 1.95+.2*k, leaf("5a7d49"), bottom=False)
        # Square shades over the court.
        y = .5+2.75*i
        x0, x1, y0, y1 = -10.1, -7.45, y-1.25, y+1.25
        m.prism([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], 2.2, 2.55, "ece9df", roof=[(-8.78, y)]*4, cap=False)
        m.box(-8.78, y, 0, .1, .1, 2.4, POLE, top=False, bottom=False)
    for y, h in ((.9, 11.6), (5.3, 11.2), (9.5, 11.5), (13.9, 11.8)):
        m.tree(-11.4, y, 0, h, "palm")


def build(m):
    walls = body(m)
    ocean_front(m, walls[0])
    seventh_street(m, walls)
    plain_sides(m, walls)
    tower(m)
    porch(m)
    rooftop(m)
    garden(m)
    # Floodlights on the yellow corner, as seen after dark.
    m.light(-8, -15.5, 6.6, 3.6, "e0b565")
    m.light(-11.3, -12, 6.6, 3.4, "e0b565")
