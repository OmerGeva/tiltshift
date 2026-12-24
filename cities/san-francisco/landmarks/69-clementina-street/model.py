"""69 Clementina Street. Local metres, +Y faces Clementina Street. See source.json."""
from art import clear_glass, edges, glass, lit, metal, warm, window

PLACE = dict(name="69 Clementina Street", at=[-122.3963963, 37.7864388], angle=45.8,
             group="building", view=[0, 2, 11.5, 19.75, 52, 168], detail=54,
             replace=[[(-7.2, -8.6), (7.1, -8.6), (7.1, 8.6), (-7.2, 8.6)]])

WHITE, PANEL, LILAC, DARK = "d5cec5", "e2ddd6", "cbc9cf", "747a77"
JOINT, DECK, TRIM = "bdb7ae", "bdbab2", metal("d9dcda")
STEEL, WOOD = metal("8c9aa3"), "cf8638"
PANE, SHADE = glass("5d8580"), glass("43605f")
FLOORS = [2.3, 5.1, 8.0, 10.8, 13.5, 16.4, 19.2]
ROOF, TOWER, EAST, WEST, FRONT, BACK = 22.2, 24.8, 7.45, -7.5, 9.15, -9.0

# Rooms with the lights on, by facade and opening. The same at both scales.
ON = {("bay", 1), ("flush", 3), ("balcony", 2, 1), ("arc", 0, 3), ("loft", 1),
      ("terrace", 2), ("rear", 0, 2), ("rear", 1, 4), ("rear", 2, 1), ("rear", 3, 3)}


def slope(x, y):
    """The top of the raised canopy, fitted to the laser returns."""
    return 22.8 + .125*(x+1.05) + .19*(y-5)


def build(m):
    fine = m.detail

    def block(x0, x1, y0, y1, z0, z1, paint, top=None, bottom=True):
        m.box((x0+x1)/2, (y0+y1)/2, z0, x1-x0, y1-y0, z1-z0, paint, top=top, bottom=bottom)

    def street(x0, x1, z0, z1, y, paint):
        m.quad((x1, y, z0), (x0, y, z0), (x0, y, z1), (x1, y, z1), paint)

    def rear(x0, x1, z0, z1, y, paint):
        m.quad((x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1), paint)

    def east(y0, y1, z0, z1, x, paint):
        m.quad((x, y0, z0), (x, y1, z0), (x, y1, z1), (x, y0, z1), paint)

    def west(y0, y1, z0, z1, x, paint):
        m.quad((x, y1, z0), (x, y0, z0), (x, y0, z1), (x, y1, z1), paint)

    def opening(face, a, b, z0, z1, at, key, split=.5, out=1):
        """Aluminium frame and two panes. Only one pane carries room light."""
        cut = a+(b-a)*split
        if fine:
            face(a-.08, b+.08, z0-.08, z1+.08, at+.03*out, TRIM)
        face(a, cut-.035, z0, z1, at+.07*out, PANE)
        face(cut+.035, b, z0, z1, at+.07*out, warm("88a19a") if key in ON else PANE)

    def rail(points, z, h=1.05):
        """Metal guard with an open infill."""
        for a, b in zip(points, points[1:]):
            m.beam((*a, z+h), (*b, z+h), .045, TRIM, 4)
            m.beam((*a, z+.14), (*b, z+.14), .03, TRIM, 4)
            if fine:
                n = max(1, round(((a[0]-b[0])**2+(a[1]-b[1])**2)**.5/.42))
                for i in range(n+1):
                    x, y = (p+(q-p)*i/n for p, q in zip(a, b))
                    m.beam((x, y, z), (x, y, z+h), .026, TRIM, 4)
                m.beam((*a, z+.6), (*b, z+.6), .02, TRIM, 4)

    # Main shell. The northeast bay steps back behind the balconies.
    base = [(-5.1, BACK), (EAST, BACK), (EAST, FRONT), (-5.1, FRONT)]
    m.prism(base, -2, 2.3, WHITE, DECK)
    m.prism([(-5.1, BACK), (EAST, BACK), (EAST, FRONT), (7.12, FRONT), (7.12, 7.8),
             (3.6, 7.8), (3.6, FRONT), (-5.1, FRONT)], 2.3, 13.5, WHITE, DECK)
    arc = [(7.12, 7.8), (5.7, 8.35), (4.1, 8.75), (2.3, 9.02), (.2, FRONT)]
    m.prism([(-5.1, BACK), (EAST, BACK), (EAST, 7.8)] + arc + [(-5.1, FRONT)],
            13.5, 19.2, WHITE, DECK)
    upper = [(-5.1, BACK), (EAST, BACK), (EAST, 7.5), (-2.05, 7.5), (-2.05, FRONT), (-5.1, FRONT)]
    m.prism(upper, 19.2, ROOF, WHITE, DECK)

    # The southwest circulation slab stands above the roof.
    block(WEST, -5.1, -5.5, 9.2, -2, TOWER, DARK, "a6a8a3", False)
    block(WEST, -5.1, BACK, -5.5, -2, ROOF, WHITE, DECK, False)
    block(-5.1, -4.35, .4, 3.2, ROOF, 24.45, DARK, bottom=False)
    block(-5.75, -4.95, -.85, .05, TOWER-.2, 25.65, metal("b8bbb7"), bottom=False)

    # Raised front roof, a wood soffit and a tapered steel sun screen.
    x0, x1, y0, y1 = -2.05, EAST, 4.15, 8.75
    low = lambda x, y: (x, y, slope(x, y)-.32)
    high = lambda x, y: (x, y, slope(x, y))
    m.quad(high(x0, y0), high(x1, y0), high(x1, y1), high(x0, y1), "ece9e1")
    m.quad((x0, y0, ROOF), (x1, y0, ROOF), high(x1, y0), high(x0, y0), PANEL)
    m.quad((x1, y0, ROOF), (x1, 7.5, ROOF), high(x1, 7.5), high(x1, y0), WHITE)
    m.quad((x0, 7.5, ROOF), (x0, y0, ROOF), high(x0, y0), high(x0, 7.5), WHITE)
    m.quad((x1, 7.5, ROOF), (x0, 7.5, ROOF), low(x0, 7.5), low(x1, 7.5), WHITE)
    m.quad(low(x1, y1), low(x0, y1), high(x0, y1), high(x1, y1), WOOD)
    m.quad(low(x0, 7.5), low(x0, y1), low(x1, y1), low(x1, 7.5), WOOD)
    m.quad(low(x1, 7.5), low(x1, y1), high(x1, y1), high(x1, 7.5), WOOD)
    m.quad(low(x0, y1), low(x0, 7.5), high(x0, 7.5), high(x0, y1), WOOD)
    for i in range(1, 5):
        a, b = (7.4, 8.75+.33*i), (-.9+1.0*i, 8.8+.09*i)
        m.beam((*a, slope(*a)), (*b, slope(*b)), .05, STEEL, 4)
    for x, y in ((7.35, 10.1), (5.6, 9.86), (3.9, 9.53)):
        m.beam((x, 8.65, slope(x, 8.65)), (x, y, slope(x, y)), .05, STEEL, 4)

    # Curved top terrace. Its deep pale edge shades the glass below.
    sweep = [(7.3, 7.5), (7.3, 10.0), (5.6, 10.06), (4, 9.98), (2.3, 9.8), (.5, 9.5), (-1.9, 9.16), (-1.9, 7.5)]
    m.prism(sweep, 18.85, 19.3, PANEL, DECK, bottom=True)
    rail([(7.25, 7.6)]+[(x, y-.08) for x, y in sweep[1:-1]], 19.3)
    m.column(7.0, 9.45, 14.9, .15, slope(7, 8.7)-15.2, PANEL, 10 if fine else 6, cap=False)
    m.beam((7, 9.45, slope(7, 8.7)-.35), (7, 8.6, slope(7, 8.6)-.3), .1, STEEL, 4)
    for i in range(5):
        a = 7.15-1.78*i
        for z0, z1, paint in ((19.4, 21.55, warm("96a59a") if ("terrace", i) in ON else PANE),
                              (21.65, None, PANE)):
            b = a-1.7
            m.quad((a, 7.56, z0), (b, 7.56, z0), (b, 7.56, z1 or slope(b, 7.5)-.4),
                   (a, 7.56, z1 or slope(a, 7.5)-.4), paint)

    # Tall curved glazing between the last balcony and that terrace.
    for i, (a, b) in enumerate(zip(arc, arc[1:])):
        dx, dy = b[0]-a[0], b[1]-a[1]
        length = (dx*dx+dy*dy)**.5
        nx, ny = dy/length, -dx/length
        def on(t, z):
            return a[0]+dx*t+nx*.06, a[1]+dy*t+ny*.06, z
        for row, (z0, z1) in enumerate(((14.05, 16.25), (16.4, 18.75))):
            for half in (0, 1):
                t0, t1 = .5*half+.025, .5*half+.475
                lit_room = ("arc", row, i) in ON and half
                m.quad(on(t0, z0), on(t1, z0), on(t1, z1), on(t0, z1),
                       warm("96a59a") if lit_room else PANE)

    # Balconies: one closed parapet below, four open metal guards above.
    block(3.7, 7.3, 9.78, 10.0, 2.0, 3.4, PANEL)
    block(3.7, 3.9, 7.8, 9.78, 2.0, 3.4, PANEL)
    block(7.1, 7.3, 9.15, 9.78, 2.0, 3.4, PANEL)
    block(3.9, 7.1, 7.8, 9.78, 2.0, 2.35, DECK)
    for i, z in enumerate(FLOORS[:5]):
        if i:
            block(3.65, 7.32, 7.75, 10.02, z-.22, z+.05, PANEL, DECK)
            rail([(3.72, 9.15), (3.72, 9.95), (7.25, 9.95), (7.25, 9.2)], z+.05)
        if i < 4:
            opening(street, 3.95, 5.4, z+.12, z+2.35, 7.8, ("balcony", i, 0))
            opening(street, 5.65, 6.9, z+.12, z+2.35, 7.8, ("balcony", i, 1))

    # Three projecting window bays. Their undersides leave the lower windows clear.
    block(.4, 3.1, FRONT-.05, 10.1, 5.05, 14.0, PANEL)
    block(-4.95, -2.0, FRONT-.05, 10.1, 5.05, 10.85, PANEL)
    block(-4.75, -2.3, FRONT-.05, 9.95, 14.6, 21.95, LILAC)
    opening(street, .75, 2.65, 3.0, 4.75, FRONT, ("flush", 0))
    opening(street, -4.3, -2.45, 3.0, 4.75, FRONT, ("flush", 1))
    opening(street, -4.3, -2.7, 11.6, 13.25, FRONT, ("flush", 3))
    for i, z in enumerate(FLOORS[1:4]):
        opening(street, .65, 2.6, z+.95, z+2.5, 10.1, ("bay", i))
        east(9.3, 9.95, z+.95, z+2.5, 3.13, PANE)
    for i, z in enumerate(FLOORS[1:3]):
        opening(street, -4.6, -2.6, z+.95, z+2.5, 10.1, ("bay", 3+i))
        east(9.3, 9.95, z+.95, z+2.5, -1.97, PANE)
    for i, (z0, z1) in enumerate(((16.75, 18.2), (18.65, 20.95))):
        opening(street, -4.4, -2.65, z0, z1, 9.95, ("loft", i))
        street(-1.75, -.55, z0, z1 if i == 0 else 18.8, FRONT+.06, PANE)
    # The upright blade crosses the parapet.
    m.prism([(-2.28, FRONT), (-2.06, FRONT), (-2.06, 10.15), (-2.28, 10.15)],
            14.5, 24.05, PANEL, roof=[(-2.28, 9.0), (-2.06, 9.0), (-2.06, 9.95), (-2.28, 9.95)], bottom=True)

    # Street level from the service door to the frosted lobby screens.
    g = -.55
    street(6.6, 7.25, g, 1.75, 9.2, PANEL)
    street(3.55, 6.45, g, 1.85, 9.2, metal("9b9288"))
    street(.35, 3.2, g, 1.9, 9.2, "68645f")
    street(-1.95, .2, g, 2.0, 9.2, glass("7fb8b0"))
    street(-4.35, -2.1, g, 2.0, 9.2, SHADE)
    street(-7.3, -4.55, g, 2.0, 9.25, glass("7fb8b0"))
    street(-3.6, -2.75, g, 1.65, 9.25, warm("b5b98f"))
    block(-5.1, -1.35, 9.2, 10.35, 2.2, 2.28, clear_glass("a9d6dc"))
    if fine:
        for i in range(5):
            for j in range(4):
                street(3.68+.56*i, 4.14+.56*i, g+.12+.57*j, g+.57+.57*j, 9.23,
                       glass("8a9490") if j else metal("aaa39a"))
        for i in range(1, 5):
            street(.35+.57*i-.012, .35+.57*i+.012, g, 1.9, 9.22, "55524e")
        for z in (.25, 1.05):
            street(.35, 3.2, z-.012, z+.012, 9.22, "55524e")
        for x in (-6.4, -5.45, -.85):
            street(x-.02, x+.02, g, 2.0, 9.28, TRIM)
        for x in (-4.4, -2.0, .27, 3.38, 6.5):
            street(x-.09, x+.09, g, 2.1, 9.24, TRIM)
        for x in (-4.6, -1.85):
            m.beam((x, 9.2, 2.6), (x, 9.9, 2.29), .04, STEEL, 4)

    # Rear rooms and terraces, stepped at the surveyed levels.
    blocks = [(WEST, -3.35, 19.3, -11.15), (-3.35, 1.7, 13.6, -11.1),
              (1.7, 5.15, 19.3, -11.25), (5.15, 7.4, 16.5, -11.2)]
    for i, (a, b, z, y) in enumerate(blocks):
        block(a, b, y, BACK, -2, z, WHITE, DECK, False)
        h = .9
        block(a, b, y, y+.16, z, z+h, PANEL, bottom=False)
        block(a, a+.16, y+.16, BACK, z, z+h, PANEL, bottom=False)
        block(b-.16, b, y+.16, BACK, z, z+h, PANEL, bottom=False)
        for j, floor in enumerate(FLOORS[:-1]):
            if floor+2.5 > z:
                continue
            if b-a > 5:
                opening(rear, a+.5, a+2.2, floor+.8, floor+2.4, y, ("rear", i, j), out=-1)
                opening(rear, b-2.2, b-.5, floor+.8, floor+2.4, y, None, out=-1)
            else:
                opening(rear, a+.55, b-.55, floor+.8, floor+2.4, y, ("rear", i, j), .4, -1)
        for floor in FLOORS:
            if floor >= z-.3:
                opening(rear, a+.5, b-.5, floor+.15, floor+2.3, BACK, None, .55, -1)

    # Roof: lift house, low curbs, skylights and small extracts seen in the survey.
    block(-2.6, 1.0, -9.35, -5.85, ROOF, 24.0, WHITE, "c9c8bf")
    for a, b, c, d in ((WEST, -2.6, BACK, BACK+.2), (1.0, EAST, BACK, BACK+.2),
                       (EAST-.2, EAST, BACK+.2, 4.15), (WEST, WEST+.2, BACK+.2, -5.5)):
        block(a, b, c, d, ROOF, ROOF+.2, PANEL, bottom=False)
    for x, y, w, d, h, paint in ((-3.4, 1.0, .9, 1.4, .45, SHADE), (-2.6, -.25, .9, .8, .9, STEEL),
                                (.1, .8, .8, .7, .4, SHADE), (1.4, -1.25, .55, .8, .5, STEEL),
                                (5.4, -1.5, .6, 1.5, .6, STEEL), (3.15, -3, .55, .5, .9, STEEL),
                                (4.7, -3.75, .9, .8, .32, SHADE), (-2.8, -3.75, .9, .8, .3, SHADE),
                                (5.7, -5.8, 1.0, 1.1, .7, STEEL)):
        block(x-w/2, x+w/2, y-d/2, y+d/2, ROOF, ROOF+h, "aaaaa3", paint, False)

    if fine:
        # Construction joints, set only where the facade is plain.
        for z in FLOORS[1:]:
            east(BACK, FRONT, z-.09, z+.09, EAST+.07, "c8c1b8")
        for z in FLOORS+[22.1]:
            street(WEST, -5.12, z-.04, z+.04, 9.25, "626866")
            if z > 13.6:
                west(-5.5, 9.2, z-.07, z+.07, WEST-.07, "626866")
        for z in FLOORS[:5]:
            street(-1.9, .35, z-.04, z+.04, FRONT+.05, JOINT)
        for z in (8.0, 10.8):
            street(.4, 3.1, z-.04, z+.04, 10.15, JOINT)
        street(-4.95, -2.0, 7.96, 8.04, 10.15, JOINT)
        for z in FLOORS[1:5]:
            street(-.7, -.25, z-.65, z-.52, FRONT+.05, "8b8781")
    m.light(-3.2, 10.0, 1.9, 4.5, "ffcf94")
