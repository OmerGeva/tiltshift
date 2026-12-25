"""Commerce Court West, 199 Bay Street, Toronto. Local +Y follows Bay Street north."""
from math import cos, sin, tau
from art import circle, glass, glow, metal, rectangle, warm, window

W, D, TOP = 35.56, 69.71, 238.9

PLACE = dict(name="Commerce Court West", at=[-79.37951032, 43.6481708],
             group="attraction", angle=16.64, view=[0, 0, 128, 16.75, 60, 131],
             detail=70, replace=[[-W/2, -D/2, W/2, D/2]],
             lot=dict(ground=[-W/2-1, -D/2-1, W/2+1, D/2+1], surface="plaza"))

STEEL = metal("afb3b8")
PIER = metal("babec2")
SEAM = metal("949a9f")
MULLION = metal("a6acb1")
GLASS = glass("2f4a57")
SLOT = "20262b"
DECK = "a09d97"
PAVER = "b3afa8"
PLANT = "8f8a82"
WHITE = metal("e6e8e8")

PANES, PIER_W = 11, 1.02        # eleven panes in each structural bay
INSET = .42                     # glass plane behind the pier faces
FLOORS, FIRST = 53, 15.4        # regular office rows above the banking hall
PITCH = 3.935
TALL = FIRST+FLOORS*PITCH       # former observation floor, then a clerestory
WINDOW, SILL = 2.42, .92
SLOTS = {13, 14, 39, 40}        # louvred rows, counted down from the top


def rows():
    """Bottom, height and row number of every strip of office glass."""
    for f in range(FLOORS):
        yield FIRST+f*PITCH+SILL, WINDOW, f
    yield TALL+.75, 3.75, FLOORS
    yield TALL+5.65, 1.45, FLOORS+1


def faces(m):
    """Each glass wall with the start and width of its bays."""
    ring = rectangle(0, 0, W-2*INSET, D-2*INSET)
    for side, wall in enumerate(m.walls(ring)):
        n = 4 if side % 2 else 2
        full = wall.length+2*INSET
        bay = (full-(n+1)*PIER_W)/n
        yield side, wall, [-INSET+PIER_W+i*(bay+PIER_W) for i in range(n)], bay


def strip(m, wall, z, top, tint):
    """A steel band across the whole face. Reveals only show close up."""
    s, h, out = wall.length/2, top-z, .3
    wall.panel(s, z, wall.length+2*out, h, tint, out)
    if m.detail:
        a, b, half = -out, wall.length+out, .3
        for level, flip in ((z, True), (top, False)):
            q = [wall.pt(a, level, half), wall.pt(b, level, half),
                 wall.pt(b, level, 0), wall.pt(a, level, 0)]
            m.quad(*(q[::-1] if flip else q), SEAM)


def rooms(side, bay, row):
    """A repeatable set of occupied rooms, shared by both detail levels."""
    k = (side*37+bay*53+row*29+row*row*7+side*row*11+bay*row*17) % 101
    if row >= FLOORS or FLOORS-row in SLOTS or k > 33:
        return
    yield k*5 % 8, 1+k % 3
    if k % 5 == 0:
        yield (k*5+5) % 9, 1


def skin(m):
    bands, z = [], FIRST-1.55
    for low, height, _ in rows():
        bands.append((z, low))
        z = low+height
    crown = z
    for side, wall, bays, bay in faces(m):
        for low, high in bands:
            strip(m, wall, low, high, STEEL)
        strip(m, wall, crown, TOP-.35, STEEL)
        strip(m, wall, 4.25, 5.15, STEEL)
        n = len(bays)
        for i in range(n+1):
            s = -INSET+PIER_W/2+i*(bay+PIER_W)
            if 0 < i < n:
                wall.box(s, 0, PIER_W, .5, TOP-.35, PIER, .17, top=False)
                if m.detail:
                    wall.panel(s, 5, .1, TOP-5.4, SEAM, .46)
        pane = bay/PANES
        for i, start in enumerate(bays):
            for z, height, row in rows():
                for first, count in rooms(side, i, row):
                    paint = window if (row+i) % 3 else warm
                    wall.panel(start+(first+count/2)*pane, z+.12, count*pane-.16,
                               height-.24, paint("566a70"), .07)
                if m.detail and FLOORS-row in SLOTS:
                    wall.panel(start+bay/2, z, bay, .4, SLOT, .1)
            # The banking hall is a tall, softly lit room with some dark panes.
            for j in range(PANES):
                if (j*7+i*5+side*3) % 11 < 5:
                    wall.panel(start+(j+.5)*pane, 5.3, pane-.16, 8.35, warm("56605e"), .07)
            if m.detail:
                for j in range(1, PANES):
                    s = start+j*pane
                    wall.panel(s, 5.15, .11, crown-5.15, MULLION, .16)
                    wall.panel(s, crown+.2, .05, TOP-crown-.7, SEAM, .33)
                for j in (2, 4, 7, 9):
                    wall.panel(start+j*pane, 0, .12, 4.25, SEAM, .16)
            m.light(*wall.xy(start+bay/2, 1.6), 3.2, 8, "ffd9a0")


def corners(m):
    c = PIER_W
    for x in (-1, 1):
        for y in (-1, 1):
            m.box(x*(W-c)/2, y*(D-c)/2, 0, c, c, TOP-.35, PIER, top=False)


def roof(m):
    """A sunken service deck inside the blank crown."""
    deck = 235.1
    outer = rectangle(0, 0, W, D)
    inner = rectangle(0, 0, W-2.1, D-2.1)
    m.sides(outer, TOP-.35, outer, TOP, WHITE)
    m.cap(outer, TOP, WHITE, holes=[inner[::-1]])
    m.sides(inner[::-1], deck, inner[::-1], TOP, SEAM)
    m.cap(inner, deck, DECK)
    # Penthouse to the south, two banks of cooling towers to the north.
    m.box(0, -10.1, deck, 24.4, 32.6, 2.95, SEAM, top=PAVER, bottom=False)
    for x, y in ((-8.3, 16.7), (8.1, 17.3)):
        m.box(x, y, deck, 8.6, 18.2, 2.5, PLANT, top="9d968b", bottom=False)
        for j in (-1, 0, 1):
            fan = circle(x, y+j*5.7, 1.75, 16 if m.detail else 8)
            m.prism(fan, deck+2.5, deck+3.05, WHITE, cap=metal("52666a"))
            if m.detail:
                for a in range(4):
                    m.box(x, y+j*5.7, deck+3.06, 3.1, .3, .04, WHITE,
                          a*tau/8, bottom=False)
                m.column(x, y+j*5.7, deck+3.05, .42, .16, WHITE, 8)
    m.box(-.3, 19.6, deck, 3.1, 7.4, 2.1, WHITE, bottom=False)
    if m.detail:
        details(m, deck)
    mast(m, deck+2.95)


def details(m, deck):
    # Window-washing track with rounded corners.
    for inset in (2.05, 3.5):
        w, d, r = W/2-inset, D/2-inset, 4.6-(inset-2.05)*.7
        path = []
        for sx, sy, start in ((1, -1, -tau/4), (1, 1, 0), (-1, 1, tau/4), (-1, -1, tau/2)):
            for i in range(5):
                a = start+i*tau/16
                path.append((sx*(w-r)+r*cos(a), sy*(d-r)+r*sin(a)))
        for (ax, ay), (bx, by) in zip(path, path[1:]+path[:1]):
            m.beam((ax, ay, deck+.2), (bx, by, deck+.2), .11, SEAM, 4)
    # Parked cradle crane and its boom, kept below the parapet.
    for y in (15.6, 24.2):
        for x in (-1.1, .6):
            m.beam((x, 19.6, deck+2.1), (-.3+(y-19.6)*.12, y, deck+3.45), .1, WHITE, 4)
    m.beam((-1, 12.4, deck+2.9), (.7, 26.8, deck+3.3), .16, SEAM, 4)
    # Pipework between the towers and three small roof hatches.
    for y in (8.4, 9.3):
        m.beam((-4, y, deck+.7), (3.8, y, deck+.7), .33, PLANT, 6)
    for x, y in ((-7.4, -.4), (6.2, -.2), (1.2, -6.2)):
        m.box(x, y, deck+2.95, 1.9, 2.1, .28, WHITE, top=SLOT, bottom=False)
    m.box(-2.4, 3.6, deck+2.95, 7.6, .95, .65, WHITE, bottom=False)


def mast(m, base):
    x, y, tip = -.5, -17.4, 286.7
    n = 8 if m.detail else 5
    m.column(x, y, base, .42, 25, WHITE, n, upper=.27, cap=False)
    m.column(x, y, base+25, .27, tip-base-25.35, WHITE, n, upper=.12)
    m.column(x, y, tip-.35, .24, .35, glow("ff6250"), 6)
    for i in range(3):
        a = tau*(i/3+.1)
        m.beam((x+6*cos(a), y+6*sin(a), base+.1), (x, y, base+5.2), .22, WHITE, 5 if m.detail else 3)


def build(m):
    m.prism(rectangle(0, 0, W-2*INSET, D-2*INSET), 0, TOP-.35, GLASS, cap=False)
    skin(m)
    corners(m)
    roof(m)
