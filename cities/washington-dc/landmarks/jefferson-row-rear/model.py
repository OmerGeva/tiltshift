"""Seven-storey apartment block behind the 1880s fronts of Jefferson Row."""
from art import brick, metal, glass, warm, rectangle, edges
from details import planter

PLACE = dict(
    name='Jefferson Row Rear Building',
    at=[-77.0429567, 38.9061906],
    angle=0,
    group='building',
    detail=62,
    replace=[[0, 0, 4, 4]],
    view=[0, -1, 10, 19.35, 52, 24],
)

BRICK = brick("a8705c")
PENT = "c9c2b4"
TRIM = "ddd3c0"
FRAME = metal("3b4349")
DARK = glass("42535e")
LIT = warm("6d6350")
DECK = "bfb5a3"
ROOF = "8d9296"
WHITE = "e3e4e0"

FLOOR = 3.0           # six equal storeys below the roof terraces
PODIUM = 3*FLOOR      # terraces over the alley
TERRACE = 6*FLOOR
PARAPET = 19.08       # survey median
PENT_TOP = 21.4
SOUTH = -6.7          # upper wall, behind the alley terraces

# Survey roof outline, held 4 cm inside the shared party walls.
LOW = [(-11.8, -9.05), (12.06, -8.79), (12.04, SOUTH), (-11.84, SOUTH)]
MAIN = [(-11.84, SOUTH), (12.04, SOUTH), (11.92, 8.82), (-11.99, 9.01)]
# Set back behind terraces, with a recess at the middle of the alley side.
PENTHOUSE = [(-7.5, -6.1), (.5, -6.1), (.5, -5.1), (4, -5.1), (4, -6.1),
             (9.7, -6.1), (9.7, 2.8), (6.3, 2.8), (6.3, 6), (-6.2, 6),
             (-6.2, .5), (-7.5, .5)]


def inset(ring, d):
    """Offset for the nearly rectangular roof outline."""
    x0, x1 = min(p[0] for p in ring), max(p[0] for p in ring)
    y0, y1 = min(p[1] for p in ring), max(p[1] for p in ring)
    return [(x0+d+.1, y0+d), (x1-d-.1, y0+d), (x1-d-.1, y1-d-.15), (x0+d+.1, y1-d-.15)]


def windows(m, wall, spots, z, h, width, lit, lights=3):
    """Wide framed windows. The same rooms are lit at both scales."""
    for i, s in enumerate(spots):
        paint = LIT if i in lit else DARK
        if m.detail:
            wall.panel(s, z-.1, width+.24, h+.2, FRAME, .04)
            step = width/lights
            for j in range(lights):
                t = s+(j+.5)*step-width/2
                wall.panel(t, z, step-.1, h*.7-.04, paint, .08)
                wall.panel(t, z+h*.7+.04, step-.1, h*.3-.04, DARK, .08)
            wall.box(s, z-.26, width+.44, .2, .16, TRIM, .1)
        elif paint is LIT:
            wall.panel(s, z, width-.2, h*.7, paint, .08)
        else:
            wall.panel(s, z, width, h, paint, .06)


def parapet(m, ring, z, top, paint):
    inner = inset(ring, .28)
    m.sides(ring, z, ring, top, paint)
    m.sides(inner[::-1], z, inner[::-1], top, TRIM)
    m.cap(ring, top, TRIM, [inner[::-1]])


def condenser(m, x, y, z):
    m.box(x, y, z, .85, .85, .8, "c4c8c7", bottom=False)
    if m.detail:
        m.column(x, y, z+.8, .33, .05, "4d565b", 9)


def alley(m):
    m.prism(LOW, -1, PODIUM, BRICK, DECK)
    front = m.wall(LOW[0], LOW[1])
    bays = [front.length*(i+.5)/4 for i in range(4)]
    for f, lit in ((1, (2,)), (2, (0,))):
        windows(m, front, bays, f*FLOOR+.55, 2.05, 3.5, lit)
    # Garage entry, service door and two ground-floor windows.
    front.panel(bays[3], 0, 4.1, 2.55, FRAME, .05)
    front.panel(bays[0]-1.4, 0, 1.15, 2.3, FRAME, .05)
    windows(m, front, bays[1:3], .9, 1.5, 2.7, ())
    if m.detail:
        for j in range(1, 5):
            front.panel(bays[3], .5*j, 3.9, .06, "68727a", .08)
        front.box(front.length/2, FLOOR-.12, front.length, .14, .24, TRIM, .05)
        front.box(bays[0]-1.4, 2.5, 1.7, .8, .12, FRAME, .4)
        m.light(*front.xy(bays[0]-1.4, .8), 2.4, 3.5, "ffbf84")
    # Framed private terraces, divided on the bay lines.
    front.box(front.length/2, PODIUM, front.length, .16, .95, TRIM, -.12)
    for i in range(5):
        s = min(max(front.length*i/4, .12), front.length-.12)
        front.box(s, PODIUM, .14, 1.85, 1.9, WHITE if m.detail else TRIM, -1.2)
    if m.detail:
        for i in range(9):
            s = min(max(front.length*i/8, .12), front.length-.12)
            m.beam(front.pt(s, PODIUM+2.4, -.12), front.pt(s, PODIUM+2.4, -2.1), .06, FRAME, 4)
            if i % 2 == 0:
                m.beam(front.pt(s, PODIUM+.95, -.12), front.pt(s, PODIUM+2.4, -.12), .06, FRAME, 4)
        m.beam(front.pt(.12, PODIUM+2.4, -.12), front.pt(front.length-.12, PODIUM+2.4, -.12), .07, FRAME, 4)
        for i, s in enumerate((1.1, 4.7, 7.2, 13.1, 17.2, 22.7)):
            planter(m, *front.xy(s, -.85), PODIUM, .38, green=("5d8650", "6f8f4e")[i % 2])
        for s in (3, 9.6, 15.2, 20.6):
            m.box(*front.xy(s, -1.1), PODIUM, .9, .8, .7, "8d6c51", bottom=False)


def body(m):
    m.prism(MAIN, -1, TERRACE, BRICK, DECK)
    parapet(m, MAIN, TERRACE, PARAPET, BRICK)
    south, east, north, west = m.walls(MAIN)
    bays = [south.length*(i+.5)/4 for i in range(4)]
    for f, lit in ((3, (1,)), (4, (3,)), (5, (0,))):
        windows(m, south, bays, f*FLOOR+.35, 2.25, 3.9, lit)
    # Two storeys rise above the roof deck of the old row.
    back = [north.length*(i+.5)/4 for i in range(4)]
    windows(m, north, back, 13.8, 1.1, 2.8, (2,))
    windows(m, north, back, 15.5, 1.95, 2.8, (1,))
    if m.detail:
        for w in (south, east, north, west):
            w.box(w.length/2, TERRACE-.12, w.length, .1, .22, TRIM, .03)
        for f in (4, 5):
            south.box(south.length/2, f*FLOOR-.1, south.length, .08, .16, TRIM, .03)


def penthouse(m):
    m.prism(PENTHOUSE, TERRACE, PENT_TOP, PENT, ROOF)
    for i, w in enumerate(m.walls(PENTHOUSE)):
        if i == 0:
            windows(m, w, (2, 6), 19.15, 1.75, 2.7, (1,))
        elif i == 4:
            windows(m, w, (2.85,), 19.15, 1.75, 3.4, ())
        elif i == 5:
            windows(m, w, (2.2, 6.5), 18.25, 2.5, 2.9, (0,))
        elif i in (2, 7):
            windows(m, w, (w.length/2,), 18.25, 2.5, 2.1, ())
        elif i == 8:
            windows(m, w, (3, 9.5), 19.15, 1.75, 3, ())
        elif i in (9, 11):
            windows(m, w, (w.length/2,), 18.25, 2.5, 3, (0,) if i == 11 else ())
        if m.detail:
            w.box(w.length/2, PENT_TOP-.02, w.length+.12, .24, .2, WHITE, .02)


def roof(m):
    z = PENT_TOP
    # Air handler with a bent duct, three condensers and a masonry shaft.
    m.box(-3.4, 1.2, z+.15, 1.6, 2.4, 23.07-z-.15, WHITE, bottom=False)
    m.box(-3.1, 3.3, z+.15, 2.5, .9, .95, "cdd1cf", bottom=False)
    m.box(-.8, 1.7, z+.3, 3.6, .65, .6, "cdd1cf")
    m.box(.7, 3.1, z+.3, .65, 2.15, .6, "cdd1cf")
    for x in (1.6, 2.8, 4):
        condenser(m, x, -2.1, z)
    m.box(5, 5.3, z, 2.3, .85, .75, brick("9b5145"), top="8a4a40", bottom=False)
    # Sheltered plant strip between the two northern terraces.
    for x in (-5.4, 5.8):
        m.box(x, 7.35, TERRACE, .18, 2.45, 1.08, TRIM, bottom=False)
    for x in (-4.4, -3, 3.1, 4.6):
        condenser(m, x, 7.4, TERRACE)
    if not m.detail:
        return
    m.column(-3.4, .7, 23.07, .4, .02, "4d565b", 10)
    m.column(-3.4, 1.7, 23.07, .4, .02, "4d565b", 10)
    for x, y in ((-6.2, -.9), (-.6, -.3), (-.9, -1.5), (4.4, 1.2), (8.3, -.9), (-.3, -3.8), (7.5, 2.1)):
        m.column(x, y, z, .16, .65, WHITE, 7)
        m.column(x, y, z+.65, .26, .12, WHITE, 7)
    # Terrace dividers, furniture and planting.
    m.box(-9.6, 3.1, TERRACE, 3.7, .08, 1, FRAME, bottom=False)
    m.box(10.7, 2.8, TERRACE, 1.9, .08, 1, FRAME, bottom=False)
    m.column(-10.1, 6.6, TERRACE, 1.1, .06, "d3bd9d", 16)
    for x, y, w, d in ((-8.2, 8.1, 1.6, .7), (-10.2, 1.2, .8, 1.6), (-10.3, -.9, 1.1, .7),
                       (-10.3, -2.6, .8, 1.7), (8.3, 5.6, 1.5, .9), (2.2, -5.7, 1.3, .6)):
        m.box(x, y, TERRACE+.62, w, d, .1, WHITE)
        m.box(x, y, TERRACE, w*.35, d*.35, .62, "8b8174", top=False, bottom=False)
    for i, (x, y) in enumerate(((11.1, 7.8), (8.7, 7.9), (11.1, 6.2), (11.1, 1.7),
                                (11.1, -4), (11, -5.6), (-11, 4.4), (-11, -5.4))):
        planter(m, x, y, TERRACE, .42, green=("5d8650", "78934f")[i % 2])


def build(m):
    alley(m)
    body(m)
    penthouse(m)
    roof(m)
