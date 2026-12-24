"""21 Rio · 2101 Rio Grande Street, Austin, Texas."""
from art import ashlar, curtain, glass, metal, pavers, window
from details import planter

PLACE = {'name': '21 Rio',
 'at': [-97.7447368, 30.2842926],
 'angle': -4.8,
 'group': 'building',
 'order': 101,
 'view': [0, 0, 35, 18.75, 57, 38],
 'detail': 67,
 'replace': [[0, 0, 3, 3]],
 'anchor': [0, 4, 74]}

STUCCO = "e9e5da"
GREY = "bcb4a7"
STONE = ashlar("dbc79f")
TAN = "c9ac86"
CONCRETE = "d8d2c5"
ORANGE = "b96a43"
ROOF = "e6e4dd"
SHADE = "393633"
FRAME = metal("d5d7d3")

DECK, ROOFLINE, PARAPET = 18.2, 66.6, 67.55     # USGS returns
FLOORS, STOREY = 15, (66.12-18.2)/15


def level(i):
    return DECK+i*STOREY


def pane(i, bay, face):
    """The same scattered rooms are occupied at both levels of detail."""
    if face == 3:   # the tall corner bay stays mostly dark
        return window("a2b3b4") if (i, bay) in ((2, 1), (6, 0), (9, 1), (13, 0)) else glass("7fa6b3")
    lit = (i*37+bay*53+face*29+i*i*11+bay*i*7) % 23 < 5
    return window("a2b3b4" if (i+bay) % 3 else "b5b4a6") if lit else glass("71929f")


def inset(ring, d):
    """Shrink a counterclockwise ring made of square corners."""
    out = []
    for i, (x, y) in enumerate(ring):
        (a, b), (c, e) = ring[i-1], ring[(i+1) % len(ring)]
        nx = ny = 0
        for dx, dy in ((x-a, y-b), (c-x, e-y)):
            if abs(dx) > abs(dy):
                ny = 1 if dx > 0 else -1
            else:
                nx = -1 if dy > 0 else 1
        out.append((x+nx*d, y+ny*d))
    return out


def coping(m, ring, z, top, thick, paint, cap):
    inner = inset(ring, thick)
    m.sides(ring, z, ring, top, paint)
    m.sides(inner[::-1], z, inner[::-1], top, paint)
    m.cap(ring, top, cap, holes=(inner,))


def opening(m, wall, s, z, w, h, paint, out=.05, split=True):
    wall.panel(s, z, w, h, paint, out)
    if m.detail and split:
        wall.panel(s, z, .09, h, FRAME, out+.03)
        wall.panel(s, z-.12, w+.16, .12, FRAME, out+.05)


def balcony(m, wall, s, z, w, deep):
    """Projecting tray with a solid curb below an orange rail."""
    wall.box(s, z-.22, w, deep, .78, CONCRETE, deep/2)
    if m.detail:
        path = [wall.pt(s-w/2+.06, z+1.12, .02), wall.pt(s-w/2+.06, z+1.12, deep-.06),
                wall.pt(s+w/2-.06, z+1.12, deep-.06), wall.pt(s+w/2-.06, z+1.12, .02)]
        m.rail(path, .055, ORANGE, 3)
        for j in range(8):
            wall.panel(s+(w-.2)*(j/7-.5), z+.56, .055, .56, ORANGE, deep-.06)
    else:
        wall.panel(s, z+1.02, w, .13, ORANGE, deep-.04)


def crown(m, wall, lo, hi, deep):
    """Open steel shade at the roof, braced back to the wall."""
    z, n = 65.86, 4 if m.detail else 3
    for d in ([deep, deep*.75, deep*.5, deep*.25] if m.detail else [deep, deep*.5]):
        m.beam(wall.pt(lo, z, d), wall.pt(hi, z, d), .1 if d == deep else .065, ORANGE, n)
    count = max(2, round((hi-lo)/3.4))
    for j in range(count+1):
        s = lo+(hi-lo)*j/count
        m.beam(wall.pt(s, z, 0), wall.pt(s, z, deep), .1, ORANGE, n)
        m.beam(wall.pt(s, 63.45, .05), wall.pt(s, z, deep*.78), .08, ORANGE, n)


def garage(m, wall, s, w, z0=0, rows=5, trellis=False, columns=1):
    """Open parking slots, with the orange screen that marks the street bays."""
    each = w/columns
    for i in range(z0, rows):
        z = 5.35+2.72*i
        for c in range(columns):
            u = s-w/2+each*(c+.5)
            ww = each-(.9 if columns > 1 else 0)
            wall.panel(u, z, ww, 1.38, SHADE, .04)
            if m.detail:
                wall.box(u, z-.16, ww+.2, .2, .16, CONCRETE, .1)
    if trellis:
        w += .35
        for j in range(5):
            u = s+w*(j/4-.5)
            low = 7.55 if j in (0, 4) else 4.6
            wall.box(u, low, .17, .2, 18.55-low if 0 < j < 4 else 10.35, ORANGE, .62)
        for z in (7.55, 17.75):
            wall.box(s, z, w, .16, .17, ORANGE, .62)
        if m.detail:
            for i in range(20):
                wall.panel(s, 8.05+i*.485, w, .065, ORANGE, .6)
            for i in range(4):
                for j in (1, 2, 3):
                    wall.box(s+w*(j/4-.5), 7.75+i*2.72, .15, .6, .16, ORANGE, .3, )


def shop(m, wall, s, w, awning=True):
    """Glazed street bay below a thin steel canopy."""
    wall.panel(s, -.2, w, 3.45, curtain("5b7480"), .05)
    if m.detail:
        for j in range(5):
            wall.panel(s+w*(j/4-.5)*.985, -.2, .1, 3.45, FRAME, .09)
        wall.panel(s, 2.35, w, .1, FRAME, .09)
    if awning:
        wall.box(s, 3.5, w+.7, 1.75, .3, ORANGE, .9)
        if m.detail:
            for j in (-1, 0, 1):
                m.beam(wall.pt(s+j*w*.42, 3.8, 1.6), wall.pt(s+j*w*.42, 4.9, .05), .05, ORANGE, 3)
        m.light(*wall.xy(s, 1.1), 3.3, 4.2, "ffc684")


def podium(m):
    ring = [(-18.4, -23), (18.9, -23), (18.9, 21.2), (-18.4, 21.2)]
    m.sides(ring, -1.7, ring, DECK, STONE)
    m.cap(ring, DECK, pavers("c9bda7"))
    coping(m, ring, DECK, 19.55, .35, STONE, "cdbd9c")
    south, east, north, west = m.walls(ring)
    # West on Rio Grande. Distances run north to south.
    for y in (8.3, -.5, -9.3, -18.1):
        s = 21.2-y
        garage(m, west, s, 6.1, trellis=True)
        shop(m, west, s, 6.1)
    garage(m, west, 4.4, 3.4)
    west.panel(4.4, -.2, 5.1, 3.7, SHADE, .05)
    west.box(4.4, 3.55, 5.7, 1.5, .3, ORANGE, .75)
    # South on 21st, stepping from street screens to square garage bays.
    garage(m, south, 4.95, 5.5, trellis=True)
    shop(m, south, 4.95, 5.5)
    garage(m, south, 12.35, 5)
    shop(m, south, 12.35, 5)
    south.panel(28.9, -1.4, 16.8, 20.8, TAN, .025)
    garage(m, south, 28.9, 15.4, columns=4)
    for j in range(4):
        south.panel(28.9+15.4*((j+.5)/4-.5), -.4, 2.7, 3.2, glass("546d78"), .05)
    # Service sides
    garage(m, east, 14, 19, columns=3)
    garage(m, east, 34.5, 9, columns=2)
    if m.detail:
        # Alternating split-face bands and tan inserts on the street piers.
        for y in (12.75, 3.9, -4.9, -13.7):
            for i in range(5):
                west.panel(21.2-y, 5.5+2.72*i, 1.75, 1.15, TAN, .03)
        for i in range(5):
            west.panel(west.length/2, 7.18+2.72*i, west.length, .16, "c9b388", .035)
            south.panel(10.2, 7.18+2.72*i, 20.4, .16, "c9b388", .035)
            south.panel(8.6, 5.5+2.72*i, 1.3, 1.15, TAN, .03)
        # Sun deck facing Rio Grande
        for y in (-20.6, -18.9, -17.2, -15.5):
            m.box(-16.4, y, DECK+.3, 1.9, .66, .12, "377fc0")
        for x, y in ((-17.2, -13), (-17.2, -5), (-17.2, 5.5), (-14.6, -22), (15, -22)):
            planter(m, x, y, DECK, .5)
    for y in (-18.1, -9.3, -.5, 8.3):
        west.box(21.2-y, 19.55, 5.6, .09, .5, ORANGE, -.18)


def tower(m):
    ring = [(-13, -19.3), (18.9, -19.3), (18.9, -4.2), (16, -4.2), (16, 17), (15, 17),
            (15, 20.5), (-13, 20.5), (-13, 17), (-14, 17), (-14, -13.9), (-13, -13.9)]
    m.sides(ring, DECK, ring, ROOFLINE, STUCCO)
    m.cap(ring, ROOFLINE, ROOF)
    coping(m, ring, ROOFLINE, PARAPET, .32, GREY, "cfcac0")
    west = m.wall((-14, 22), (-14, -23))
    bay = m.wall((-13, 22), (-13, -23))
    south = m.wall((-20, -19.3), (20, -19.3))
    east = m.wall((18.9, -23), (18.9, 22))
    recess = m.wall((16, -23), (16, 22))
    north = m.wall((20, 20.5), (-20, 20.5))
    tall = ROOFLINE-DECK
    # Full-height color changes and the paired pilasters beside the glass bay
    west.box(22+12.9, DECK, 2, .3, tall+.6, GREY, .15)
    west.panel(22-5.15, DECK, 2.1, tall, GREY, .025)
    bay.panel(22+16.6, DECK, 5.2, tall, FRAME, .025)
    south.panel(29.9+6.7, DECK, 4.5, tall, GREY, .025)
    east.panel(6.1, DECK, 4.4, tall, GREY, .025)
    for i in range(FLOORS):
        z = level(i)
        for k, y in enumerate((-17.9, -15.3)):
            bay.panel(22-y, z+.4, 2.42, 2.65, pane(i, k, 3), .06)
            if m.detail:
                bay.panel(22-y, z+.4, .08, 2.65, FRAME, .09)
                bay.panel(22-y, z+1.25, 2.42, .08, FRAME, .09)
        for k, (y, w) in enumerate(((-5.6, 2), (2.6, 2), (5.15, 1.35))):
            opening(m, west, 22-y, z+.85, w, 1.65, pane(i, k+2, 0))
        for k, y in enumerate((-9.5, -1.5, 9.7, 14.7)):
            opening(m, west, 22-y, z+.08, 2.5, 2.35, pane(i, k+5, 0))
            if i:
                balcony(m, west, 22-y, z, 3.4, 2.2)
        for k, (x, w) in enumerate(((-6.6, 2), (-3.4, 1.5), (5.7, 2), (13.4, 1.3))):
            opening(m, south, 20+x, z+.85, w, 1.65, pane(i, k, 1))
        for k, (x, w) in enumerate(((-10.9, 3.4), (1.8, 2.6), (9.7, 2.6))):
            opening(m, south, 20+x, z+.08, w, 2.35, pane(i, k+4, 1))
            if i:
                balcony(m, south, 20+x, z, 4 if k == 0 else 3.4, 1.75)
        # Juliet doors, plain windows and one long tier of recessed terraces
        opening(m, east, 6.1, z+.1, 1.7, 2.3, pane(i, 0, 2))
        east.panel(6.1, z+.1, 1.9, .95, ORANGE, .14)
        opening(m, east, 23-6.1, z+.85, 1.6, 1.65, pane(i, 1, 2))
        for k, y in enumerate((-1.9, 1, 5.1, 8, 12.2, 15.1)):
            opening(m, recess, 23+y, z+.08, 2.1, 2.35, pane(i, k+2, 2), split=False)
        if i:
            m.box(17.47, 6.4, z-.22, 2.86, 21.1, .26, CONCRETE)
            east.panel(29.4, z+.98, 21.1, .12, ORANGE, -.05)
            if m.detail:
                for j in range(30):
                    east.panel(19.2+j*.7, z+.04, .055, .94, ORANGE, -.05)
        if i > 10:
            for x, w in ((-9.1, 7.8), (10.8, 8.2)):
                north.panel(20-x, z-.15, w, .3, GREY, .03)
    for y in (3.05, 10.1, 16.85):
        m.box(17.4, y, DECK, 2.8, .3, 66.05-DECK, STUCCO)
    m.box(17.46, 6.4, 66.05, 2.9, 21.2, .28, CONCRETE, top=ROOF)
    crown(m, west, 22-4.4, 22+11.7, 3.6)
    crown(m, west, 22-16.9, 22-6.7, 3.6)
    crown(m, south, 15.5, 32.4, 2.7)


def rooftop(m):
    """Service block and its open well, as recorded in the laser returns."""
    z, top = ROOFLINE, 71.78
    m.box(.75, 12.06, z, 11.5, 16.94, top-z, STUCCO, top=ROOF, bottom=False)
    m.box(.75, -6.35, z, 11.5, 2.7, top-z, GREY, top=ROOF, bottom=False)
    for x in (-4.8, 6.3):
        m.box(x, -.71, z, .4, 8.58, top-z, GREY, bottom=False)
    m.box(1, -.6, z+.9, 3.9, 6.6, 3.85, metal("a9b0b0"), bottom=False)
    if m.detail:
        for y in (-2.8, -.6, 1.6):
            for x in (.1, 1.95):
                m.column(x, y, z+4.75, .75, .16, "4b5254", 10)
        m.box(1, -.6, z+.1, 3.5, 6.2, .8, "555b5c", bottom=False)
    # Low plant on the south and west roof areas
    m.box(12, -11.3, z, 3.3, 4.8, 2.25, metal("aeb4b2"), bottom=False)
    m.box(-6.45, 13.6, z, 2.1, 4.7, 2.2, metal("b5b9b5"), bottom=False)
    if m.detail:
        for y in (-12.7, -11.3, -9.9):
            m.column(12, y, z+2.25, .5, .14, "555c5d", 10)
        for x, y in ((-10, -10), (-8, -15), (2, -13), (6, -16), (11, 3), (12, 9)):
            m.box(x, y, z, .8, .8, .6, metal("b2b7b5"), bottom=False)
    # Highest measured return stands near the west edge of the service well.
    m.column(-4.8, 3.2, top, .09, 73.2-top, metal("8b9294"), 5)


def street(m):
    """Sidewalk trees where the 2017 returns show separate crowns."""
    for x, y, h in ((-10.2, -25.9, 7.2), (-3.2, -25.9, 6.4), (3.6, -26, 8.4), (9.6, -26, 8.6),
                    (-22, 18.6, 7)):
        m.tree(x, y, -.6 if y < 0 else .1, h, "oak")


def build(m):
    street(m)
    podium(m)
    tower(m)
    rooftop(m)
