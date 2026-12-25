"""Downtown arena before its current reconstruction, on the 2023 footprint.

A raised white roof runs north to south between two bowed seating wings.
Limestone and glass pavilions hold the F Street corners, joined by a tall
glass entrance under a latticed canopy. Buff brick lines 6th and 7th Streets.
"""
from math import atan2, cos, sin
from art import brick, curtain, display, glass, metal, rectangle, warm

PLACE = dict(
    name='Capital One Arena',
    at=[-77.0209447, 38.89809569],
    angle=0,
    group='stadium',
    order=43,
    detail=62,
    replace=[[-1.16, -1.39, 4, 4]],
    view=[-10, -6, 12, 17.75, 58, 42],
)

LIME = "d3ccbd"
TRIM = "e3dfd5"
BUFF = brick("bfa587")
JOINT = "a08e78"
WHITE = "e6e8e5"
SHEET = metal("d2d7d7")
STEEL = metal("e4e6e3")
GRAVEL = "b3a68f"
PANE = curtain("4a6372")
SHOP = glass("2d3f4a")
LOBBY = warm("8a9189")
LOUVER = "8e8d86"
SCREEN = display("20344f")

BASE = -3.8     # carried below the sloping sidewalks
TERRACE = 19.5  # roof of the street ranges
EAVE = 27.0     # top of the bowed wall
SHOULDER = 29.4  # where a wing meets the raised roof
BAND = 30.0     # half width of the raised roof
STREET = 5.6    # top of the shopfronts


def mirror(ring, s):
    """Reflect a western outline to the east and keep it counterclockwise."""
    return ring if s < 0 else [(-x, y) for x, y in ring[::-1]]


def frame(w, s, z, width, height, rows, bay, out):
    """White horizontal rails over dark glass, with sparse uprights."""
    m = w.model
    for j in range(rows+1):
        if m.detail or j in (0, rows):
            w.panel(s, z+(height-.26)*j/rows, width, .26, TRIM, out+.1)
        if m.detail and j < rows:
            w.panel(s, z+height*(j+.38)/rows, width, .1, TRIM, out+.07)
    if m.detail:
        n = max(1, round(width/bay))
        for i in range(n+1):
            w.panel(s+(width-.2)*(i/n-.5), z, .2, height, TRIM, out+.08)


def shops(w, a, b, bay, seed=0):
    """Dark street openings between piers. The same few rooms stay lit."""
    n = max(1, round((b-a)/bay))
    step = (b-a)/n
    for i in range(n):
        s = a+step*(i+.5)
        w.panel(s, .25, step*.74, 4.5, LOBBY if (i*3+seed) % 5 == 0 else SHOP, .07)
        if w.model.detail:
            w.panel(s, 3.5, step*.74, .16, TRIM, .13)
            for k in (-.18, 0, .18):
                w.panel(s+k*step, .25, .1, 3.3, TRIM, .13)


def pavilion(m, s):
    """One F Street corner with its wraparound glass and rooftop plant."""
    outer = mirror([(-72.2, -68.2), (-22, -68.2), (-22, -58.2), (-62.4, -58.2),
                    (-62.4, -52), (-72.2, -52)], s)
    inner = mirror([(-71.3, -67.3), (-22.9, -67.3), (-22.9, -59.1), (-63.3, -59.1),
                    (-63.3, -52.9), (-71.3, -52.9)], s)
    m.prism(outer, BASE, 23.4, LIME, cap=False)
    m.cap(outer, 23.4, TRIM, [inner])
    m.sides(inner[::-1], 21, inner[::-1], 23.4, LIME)
    m.cap(inner, 21, GRAVEL)

    south = m.wall((-72.2, -68.2), (-22, -68.2)) if s < 0 else m.wall((22, -68.2), (72.2, -68.2))
    side = m.wall((-72.2, -52), (-72.2, -68.2)) if s < 0 else m.wall((72.2, -68.2), (72.2, -52))
    def u(d):  # distance from the street corner along F Street
        return d if s < 0 else 50.2-d
    def v(d):  # distance from the corner along the side street
        return 16.2-d if s < 0 else d

    # A projecting glass corner shares one crisp shell between both streets.
    ring = mirror([(-72.7, -68.7), (-31, -68.7), (-31, -68.1), (-72.1, -68.1),
                   (-72.1, -57), (-72.7, -57)], s)
    m.prism(ring, 6.6, 17.7, PANE, TRIM, bottom=True)
    frame(south, u(20.6), 6.6, 42.2, 11.1, 4, 3.5, .5)
    frame(side, v(5.35), 6.6, 11.7, 11.1, 4, 3.6, .5)
    # A cornice above the glass and four louvred openings in the attic.
    south.box(u(20.6), 17.7, 42.7, .9, .75, TRIM, .45)
    side.box(v(5.35), 17.7, 11.7, .9, .75, TRIM, .45)
    for i in range(4):
        d = 8.6+i*9.5
        south.panel(u(d), 19.3, 8.5, 2.9, LOUVER, .06)
        if m.detail:
            for j in range(1, 7):
                south.panel(u(d), 19.3+j*.41, 8.5, .1, "aaa89f", .1)
    if m.detail:
        for z in (9.4, 12.6, 15.8, 19, 21.6):
            south.panel(u(45.9), z, 8.2, .1, "aaa496", .05)
            side.panel(v(13.9), z, 4.3, .1, "aaa496", .05)
    # Glazed sidewalk canopy, limestone piers and shops.
    south.box(u(24.6), STREET, 53, 2, .42, STEEL, 1, top=TRIM)
    side.box(v(8.1), STREET, 16.2, 1.9, .42, STEEL, .95, top=TRIM)
    shops(south, 1.2, 49, 6, 1 if s < 0 else 3)
    shops(side, 1, 15.2, 5, 2)
    if s < 0:  # blank screens at the 7th Street corner
        south.panel(u(8.4), 12.1, 17.8, 5.5, SCREEN, .72)
        side.panel(v(5.35), 12.1, 11.7, 5.5, SCREEN, .72)

    # Cooling plant stands in the well behind the parapet.
    for i, x in enumerate((-66.5, -57, -45.4, -30.5) if s < 0 else (30.5, 50, 58.7, 66.5)):
        m.box(x, -63.4, 21, 6.2, 5.2, 1.9, metal("a5abaa"), top="c8cbc7")
        if m.detail:
            m.column(x, -63.4, 22.9, 2, .35, "59636a", 14, cap="414b52")
            for a in (.4, 1.97):
                m.box(x, -63.4, 23.26, 3.8, .2, .1, "c2c6c4", a, bottom=False)


def entrance(m):
    """Tall glass hall, white columns and a rising lattice over F Street."""
    m.prism(rectangle(0, -60.6, 44, 5), BASE, 23.4, PANE, GRAVEL)
    w = m.wall((-22, -63.1), (22, -63.1))
    w.panel(22, 21, 44, 2.4, LIME, .12)
    w.panel(22, 14.2, 44, 1.4, LIME, .12)
    frame(w, 22, 6.6, 44, 7.6, 3, 3.67, .02)
    frame(w, 22, 15.6, 44, 5.4, 2, 3.67, .02)
    # Deep dark canopy with separate doorway lights and blank message panels.
    m.box(0, -67.4, STREET, 43.6, 8.6, 1.1, "39444f", top="77807f")
    w.panel(22, STREET+.18, 43.6, .2, TRIM, 8.64)
    for i in range(3):
        s = 7.6+14.4*i
        w.panel(s, .2, 11.4, 3.1, LOBBY, .1)
        w.panel(s, 3.6, 11.4, 1.7, SCREEN, .14)
        if m.detail:
            for j in range(9):
                w.panel(s-5.6+j*1.4, .2, .16, 3.1, "68716f", .16)
    for i, x in enumerate((-18, -6, 6, 18)):
        m.column(x, -66.6, BASE, 1.05, 24.6, TRIM, 14 if m.detail else 8)
        for dx, y in ((-3, -70), (3, -70), (-3, -62.8), (3, -62.8)):
            m.beam((x, -66.6, 20.5), (x+dx, y, lattice(y)-.3), .2, STEEL, 4)
        m.light(x, -68.4, 7.2, 7, "ffe3bd")
    trellis(m, -72, -59.2, lattice)


def lattice(y):
    return 25.2+(-59.2-y)*.24


def trellis(m, front, back, height):
    """Open white sunscreen. Keep fewer, broader slats at a distance."""
    n = 18 if m.detail else 7
    size = .17 if m.detail else .42
    for i in range(n+1):
        y = front+(back-front)*i/n
        m.beam((-22, y, height(y)), (22, y, height(y)), size, STEEL, 4)
    for x in (-21.8, -15, -9, -3, 3, 9, 15, 21.8):
        if m.detail or abs(x) in (9, 21.8):
            m.beam((x, front, height(front)-.35), (x, back, height(back)-.35), .24, STEEL, 4)


def street(m, s):
    """Buff brick, a recessed glass hall and round columns on a side street."""
    north = 67.1 if s < 0 else 62.3
    w = m.wall((-70.9, north), (-70.9, -52)) if s < 0 else m.wall((70.9, -52), (70.9, north))
    def u(y):
        return north-y if s < 0 else y+52
    def x(d):  # distance outside the wall line
        return s*(70.9+d)
    # Recessed window wall over the shopfronts, under a continuous brick head.
    hall = m.wall((-68.2, 18), (-68.2, -22)) if s < 0 else m.wall((68.2, -22), (68.2, 18))
    hall.panel(20, STREET+.8, 40, 11.1, PANE, .03)
    frame(hall, 20, STREET+.8, 40, 11.1, 5, 4, .04)
    shops(hall, .5, 39.5, 6.5, 2)
    m.box(x(-1.35), -2, 17.3, 2.7, 40, TERRACE-17.3, BUFF)
    m.box(x(-1.1), -2, STREET, 3.4, 40, .8, LIME)
    for i in range(6):
        m.column(x(-.85), -20.6+i*7.44, BASE, .82, 17.3-BASE, TRIM, 12 if m.detail else 7, cap=False)
    slot = m.wall((s*69.3, -46), (s*69.3, -52)) if s < 0 else m.wall((69.3, -52), (69.3, -46))
    slot.panel(3, STREET, 6, TERRACE-STREET, PANE, .03)
    frame(slot, 3, STREET, 6, TERRACE-STREET, 5, 3, .04)

    for a, b in ((-46, -22), (18, north)):
        c, width = u((a+b)/2), b-a
        w.panel(c, BASE, width, STREET-BASE, LIME, .05)
        w.panel(c, STREET, width, .8, TRIM, .12)
        shops(w, c-width/2+.8, c+width/2-.8, 6, 3)
        if m.detail:
            for j in range(1, 5):
                w.panel(c, 6.4+j*2.6, width, .13, JOINT, .05)
    # A blank screen on the southern brick panel and one upright sign blade.
    w.box(u(-33), 8.6, 13.5, .5, 7.6, "343b42", .3)
    w.panel(u(-33), 8.9, 12.9, 7, SCREEN, .6)
    w.box(u(2), 8.4, 2.8, .9, 15.4, display("294a75"), 1.2)
    # Low parapet and the light steel sunshade along its edge.
    for a, b in ((-52, north),):
        m.box(x(-.25), (a+b)/2, TERRACE, .5, b-a, .75, LIME, bottom=False)
    for a, b in ((-46, -12), (16, north)):
        for j in range(4 if m.detail else 1):
            d = .25+.45*j
            m.beam((x(d), a, 20.35+.2*j), (x(d), b, 20.35+.2*j), .11, STEEL, 4)
        if m.detail:
            n = round((b-a)/5.5)
            for i in range(n+1):
                y = a+(b-a)*i/n
                m.beam((x(-.4), y, 20.1), (x(1.7), y, 21), .11, STEEL, 4)
    # Small air handlers on the gravel terraces.
    for y in (43, 49, 55) if s < 0 else (42, 46, 50, 54):
        m.box(s*66.5, y, TERRACE, 3.1, 1.9, 1.5, metal("a9afad"), top="d0d3cf")


def wing(m, s):
    """Bowed white seating volume, sloping up to the raised roof."""
    n = 16 if m.detail else 8
    north = 66.3 if s < 0 else 61.5
    centre, chord, bow = 2., 35., 8.4
    r = (chord**2+bow**2)/(2*bow)
    a = atan2(chord, r-bow)
    arc = [(62.2+bow-r+r*cos(a*(2*i/n-1)), centre+r*sin(a*(2*i/n-1))) for i in range(n+1)]
    path = [(62.2, -58.2), *arc, (62.2, north)]
    for (x, y), (p, q) in zip(path, path[1:]):
        b, c = (s*x, y), (s*p, q)
        i, j = (s*BAND, y), (s*BAND, q)
        if s < 0:
            b, c, i, j = c, b, j, i
        m.quad((*b, TERRACE), (*c, TERRACE), (*c, EAVE), (*b, EAVE), SHEET)
        m.quad((*b, EAVE), (*c, EAVE), (*j, SHOULDER), (*i, SHOULDER), WHITE)
    for y, side in ((-58.2, 1), (north, -1)):
        a1, b1 = (s*62.2, y), (s*BAND, y)
        ends = [(*a1, TERRACE), (*b1, TERRACE), (*b1, SHOULDER), (*a1, EAVE)]
        m.quad(*(ends if s*side < 0 else ends[::-1]), SHEET)
    # Pale coping, seams and horizontal sunscreens around the curved wall.
    m.rail([(s*x, y, EAVE) for x, y in path], .2, TRIM, 4)
    if m.detail:
        for (x, y) in path[1:-1]:
            m.wire((s*x, y, EAVE+.05), (s*BAND, y, SHOULDER+.05), .05, "c3c9c8")
    for j in range(5 if m.detail else 2):
        z = 21.2+j*(1.25 if m.detail else 3.4)
        m.rail([(s*(x+1.25), y) + (z,) for x, y in arc[n//8:n-n//8+1]], .15, STEEL, 4)
    if m.detail:
        for x, y in arc[n//8:n-n//8+1:2]:
            m.beam((s*(x+1.25), y, 20.4), (s*(x+1.25), y, 26.4), .1, STEEL, 4)
            m.beam((s*x, y, 25.6), (s*(x+1.25), y, 25.6), .09, STEEL, 4)
    # Access hatches near the outer corners.
    for y in (-47, 47):
        z = EAVE+(SHOULDER-EAVE)*(62.2-57)/(62.2-BAND)
        m.box(s*57, y, z-.35, 5, 4.2, 2.5, SHEET, top=WHITE)


def raised_roof(m):
    """Long shallow crown, clearly stepped above both wings."""
    south, north = -59.2, 67.1
    section = [(-BAND, 33.2), (-15, 34.5), (0, 34.95), (15, 34.5), (BAND, 33.2)]
    for (a, z), (b, t) in zip(section, section[1:]):
        m.quad((a, south, z), (b, south, t), (b, north, t), (a, north, z), WHITE)
        m.quad((a, south, TERRACE), (b, south, TERRACE), (b, south, t), (a, south, z), SHEET)
        m.quad((b, north, TERRACE), (a, north, TERRACE), (a, north, z), (b, north, t), SHEET)
    m.quad((-BAND, north, TERRACE), (-BAND, south, TERRACE),
           (-BAND, south, 33.2), (-BAND, north, 33.2), SHEET)
    m.quad((BAND, south, TERRACE), (BAND, north, TERRACE),
           (BAND, north, 33.2), (BAND, south, 33.2), SHEET)
    for s in (-1, 1):
        m.beam((s*BAND, south, 33.2), (s*BAND, north, 33.2), .22, TRIM, 4)
    for y in (south, north):
        m.rail([(x, y, z) for x, z in section], .22, TRIM, 4)
    if not m.detail:
        return
    for y in range(-47, 67, 12):  # broad membrane laps
        for (a, z), (b, t) in zip(section, section[1:]):
            m.wire((a, y, z+.05), (b, y, t+.05), .05, "c6ccca")
    for y in (south+2.4, north-2.4):  # low ventilators along both ends
        for i in range(12):
            x = -24.2+4.4*i
            z = 34.95-abs(x)*.03 if abs(x) < 15 else 34.5-(abs(x)-15)*.0867
            m.box(x, y, z-.2, 2.7, .9, .65, "8b9292", top="c9cdca", bottom=False)


def build(m):
    # Street ranges. Notches leave real depth behind the columns and glass slots.
    body = [(-70.9, -57.9), (70.9, -57.9), (70.9, -52), (69.3, -52), (69.3, -46),
            (70.9, -46), (70.9, -22), (68.2, -22), (68.2, 18), (70.9, 18),
            (70.9, 62.3), (31.8, 62.3), (31.8, 67.1), (22.2, 67.1), (22.2, 71.7),
            (-37, 71.7), (-37, 67.1), (-70.9, 67.1), (-70.9, 18), (-68.2, 18),
            (-68.2, -22), (-70.9, -22), (-70.9, -46), (-69.3, -46), (-69.3, -52),
            (-70.9, -52)]
    m.prism(body, BASE, TERRACE, BUFF, GRAVEL)
    # Gallery Place side: limestone base, a few openings and the rear hall.
    rear = m.wall((22.2, 71.7), (-37, 71.7))
    rear.panel(29.6, BASE, 59.2, STREET-BASE, LIME, .05)
    rear.panel(29.6, STREET, 59.2, .8, TRIM, .12)
    rear.panel(22.2, 6.6, 35, 10.4, PANE, .08)
    frame(rear, 22.2, 6.6, 35, 10.4, 4, 3.9, .1)
    shops(rear, 1, 58.2, 6.4, 1)
    for a, b in (((70.9, 62.3), (31.8, 62.3)), ((-37, 67.1), (-70.9, 67.1))):
        w = m.wall(a, b)
        w.panel(w.length/2, BASE, w.length, STREET-BASE, LIME, .05)
        w.panel(w.length/2, STREET, w.length, .8, TRIM, .12)
        if m.detail:
            for j in range(1, 5):
                w.panel(w.length/2, 6.4+j*2.6, w.length, .13, JOINT, .05)
    m.box(-34, 69.2, TERRACE, 6, 4.6, 8.2, SHEET, top=WHITE)
    entrance(m)
    for s in (-1, 1):
        pavilion(m, s)
        street(m, s)
        wing(m, s)
    raised_roof(m)
    trellis(m, 67.6, 71.9, lambda y: 25.2+(y-67.6)*.24)
