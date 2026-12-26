"""2 Bloor East, the former Hudson's Bay Centre office tower, Toronto."""
from zlib import crc32
from art import glass, metal, rectangle, warm

# Outer pier faces, wall faces and corner notches come from City Planning
# record 2263. The storey heights and every rooftop part are estimates.
W, D = 17.18, 24.83
X, Y, NX, NY = 16.95, 24.59, 14.05, 23.21
BASE, UPPER, CROWN, TOP = 8.2, 21.35, 124.3, 133.9
SOUTH = -39.2

PLACE = dict(name="2 Bloor East", at=[-79.386570775, 43.670810425], angle=16.9426,
             group="attraction", view=[0, -3, 62, 17.65, 60, 202], detail=72,
             replace=[[(-17.2, SOUTH), (17.17, SOUTH), (17.2, D), (-17.17, D), (-17.17, 15.73),
                       (-21.35, 15.73), (-21.6, -16.9), (-17.2, -16.9)]],
             lot=dict(ground=[(-18.2, -40.2), (18.1, -40.2), (18.1, 25.8), (-18.2, 25.8), (-18.2, 16.7),
                              (-22.5, 16.7), (-22.5, -17.9), (-18.2, -17.9)], surface="plaza"))

PRECAST = "bcb09f"
PIER = "c5b9a8"
PALE = "d3c9b9"
SHADE = "8f8679"
GLASS = glass("2b5058")
DARK = glass("26363d")
FRAME = metal("9fb0ae")
STEEL = metal("a9b0b2")
DECK = "77766f"
MEMBRANE = "c9cdcc"
LAMPS = [warm("8f8a74"), warm("7f8b80"), warm("988b72")]

FLOORS = [(BASE+4.383*i, 2.3, 4.383) for i in range(3)] + [(UPPER+3.55*i, 1.68, 3.55) for i in range(29)]


def faces(m):
    """Main faces: wall, bay centres, pier spans. Distances run from the first corner."""
    long, short = [-18.3, -9.15, 0, 9.15, 18.3], [-9.15, 0, 9.15]
    for a, b, bays, half in [((-NX, -Y), (NX, -Y), short, NX), ((X, -NY), (X, NY), long, NY),
                             ((NX, Y), (-NX, Y), short, NX), ((-X, NY), (-X, -NY), long, NY)]:
        yield m.wall(a, b), [half+t for t in bays], 7.38, half


def corners(m):
    for a, b in [((-X, -NY), (-NX, -NY)), ((NX, -NY), (X, -NY)), ((X, NY), (NX, NY)), ((-NX, NY), (-X, NY))]:
        yield m.wall(a, b)


def band(m, wall, z, h, tint, out=0., back=-.42):
    """A spandrel. The sill is only worth drawing close up."""
    s = wall.length
    wall.panel(s/2, z, s, h, tint, out)
    if m.detail:
        m.quad(wall.pt(0, z+h, out), wall.pt(s, z+h, out), wall.pt(s, z+h, back), wall.pt(0, z+h, back), PALE)


def shaft(m):
    g = .42
    core = [(-X+g, -NY+g), (-NX, -NY+g), (-NX, -Y+g), (NX, -Y+g), (NX, -NY+g), (X-g, -NY+g),
            (X-g, NY-g), (NX, NY-g), (NX, Y-g), (-NX, Y-g), (-NX, NY-g), (-X+g, NY-g)]
    m.prism(core, 0, CROWN, GLASS, cap=False)

    for side, (wall, bays, width, half) in enumerate(faces(m)):
        # Three tall glazed bays break the lower storeys above the Yonge Street doors.
        for f, (z, sill, step) in enumerate(FLOORS):
            if side == 3 and f < 2:
                for t in (bays[0], bays[-1]):
                    wall.panel(t, z, width+.1, sill, PRECAST, 0)
            else:
                band(m, wall, z, sill, PRECAST)
            for b, t in enumerate(bays):
                n = crc32(bytes([f, b, side, 170])) % 41
                if n < 6 and not (side == 3 and f < 2):
                    # Occupied rooms span one, two or three of the five panes.
                    k = 1 + n % 3
                    first = (f*3 + b + side) % (6-k)
                    pane = width/5
                    wall.panel(t - width/2 + (first + k/2)*pane, z+sill, k*pane-.12, step-sill, LAMPS[n % 3], -.36)
            if side != 3 and f == 0 and m.detail:
                wall.panel(half, BASE-1.1, 2*half, 1.1, SHADE, 0)
        if m.detail:
            for t in bays:
                for j in range(1, 5):
                    wall.panel(t - width/2 + j*width/5, 0, .09, CROWN, FRAME, -.31)
                wall.panel(t, 4.3, width, .3, FRAME, -.29)

        # Piers. The outer pair on the short fronts also closes the corner notch.
        if side % 2:
            spans = [(-22.72, 1.44), (-13.72, 1.75), (-4.58, 1.76), (4.58, 1.76), (13.72, 1.75), (22.72, 1.44)]
        else:
            spans = [(-13.55, 1.44), (-4.58, 1.75), (4.58, 1.75), (13.55, 1.44)]
        for t, w in spans:
            outer = abs(t) > 13 and not side % 2
            depth = 2.05 if outer else .7
            x, y = wall.xy(half+t, .235-depth/2)
            m.box(x, y, 0, w, depth, CROWN, PIER, wall.angle, top=False, bottom=False)
            if m.detail and w > 1.5:
                wall.panel(half+t, BASE, .24, 67, SHADE, .27)

    for c, wall in enumerate(corners(m)):
        for f, (z, sill, step) in enumerate(FLOORS[3:]):
            band(m, wall, z, sill, PRECAST)
            if (f*29 + c*17) % 37 < 4:
                wall.panel(1.45, z+sill, 2.6, step-sill, LAMPS[f % 3], -.36)
        if m.detail:
            wall.panel(1.45, UPPER, .09, CROWN-UPPER, FRAME, -.31)
        # Smooth panels fill the corners below the first notched window.
        x, y = wall.xy(1.45, .1)
        m.box(x, y, 0, 3.06, .9, UPPER, PALE, wall.angle, bottom=False)
        if m.detail:
            for z in (BASE, 12.6, 17):
                wall.panel(1.45, z, 3.06, .08, SHADE, .57)


def crown(m):
    outer, inner = rectangle(0, 0, 2*W, 2*D), rectangle(0, 0, 2*W-3.6, 2*D-3.6)
    m.prism(outer, CROWN, TOP, PRECAST, cap=False, bottom=True)
    m.cap(outer, TOP, MEMBRANE, holes=[inner[::-1]])
    for a, b in zip(inner, inner[1:]+inner[:1]):
        m.quad((*b, 129.2), (*a, 129.2), (*a, TOP), (*b, TOP), SHADE)
    m.cap(inner, 129.2, DECK)
    if m.detail:
        for wall in m.walls(outer):
            for z in (127.5, 130.7):
                wall.panel(wall.length/2, z, wall.length, .07, "a99e8e", .015)

    # The long central roof divides an open plant trench on each side.
    m.box(-1.1, 0, 129.2, 13.2, 46, 4.3, MEMBRANE, bottom=False)
    m.box(-.2, 20.2, 133.5, 5.6, 3.2, .38, "b7bcbb", bottom=False)
    m.box(1.6, -20.4, 133.5, 7, 3.2, .38, "b7bcbb", bottom=False)
    if m.detail:
        walk = "8a6257"
        m.box(-1.1, 0, 133.5, .8, 32, .05, walk, bottom=False)
        m.box(1.7, -6.5, 133.5, 4.8, .8, .05, walk, bottom=False)
        m.box(-3, 16.4, 133.5, 3, .8, .05, walk, bottom=False)
        m.box(-3, -16.4, 133.5, 3, .8, .05, walk, bottom=False)

    # Five paired cooling units on the east, beneath the cross beams.
    for i in range(5):
        y = -17 + 8.5*i
        m.box(8.9, y, 129.2, 3.7, 6.6, 3.5, STEEL, bottom=False)
        if m.detail:
            for d in (-1.6, 1.6):
                m.box(8.9, y+d, 132.7, 2.7, 2.6, .5, "cbd0d0", top="3d474b", bottom=False)
                m.column(12.1, y+d, 129.2, .5, 2.8, STEEL, 8)
    for i in range(4):
        y = -12.75 + 8.5*i
        m.box(10.4, y, 133.05, 10, .5, .6, PALE)
        m.box(-11.6, y, 133.05, 8, .5, .6, PALE)
    for y, s in ((-23, 1), (23, -1)):
        m.beam((9.6, y, 133.5), (15.4, y+7*s, 133.5), .26, PALE, 4)

    # Low plant, a louvred enclosure and a small dish on the west.
    m.box(-9.4, -16.8, 129.2, 2, 9, 3.3, "cbbd9a", bottom=False)
    m.box(-12.6, 10.6, 129.2, 3.2, 4.2, 1.8, STEEL, bottom=False)
    m.box(-12.4, -8, 129.2, 3, 3.6, 2.1, STEEL, bottom=False)
    if m.detail:
        for y in (20, 17.4, 6, -14.6, -18.6):
            m.column(-12.8, y, 129.2, .55, 2.2, STEEL, 8)
        m.column(-13, -5, 131.3, .25, 1.5, STEEL, 6)
        m.column(-13, -5, 132.8, .3, .4, PALE, 10, .85)
    # Short whips on the south rim, seen in recent street photographs.
    for x in (-13.8, 1.2):
        m.wire((x, -23.8, TOP), (x, -23.8, TOP+1.9), .06, STEEL)


def base(m):
    # Banking hall: glass set back behind paired piers, below a blank fascia.
    y0, y1 = SOUTH, -D
    glazed = [(-16.5, -38.6), (-3.7, -38.6), (-3.7, -34.7), (3.67, -34.7), (3.67, -38.6), (16.5, -38.6),
              (16.5, y1), (-16.5, y1)]
    m.prism(glazed, 0, 6.2, DARK, cap=False)
    m.box(0, (y0+y1)/2, 6.2, 34.36, y1-y0, 2, PRECAST, top="aba191")
    if m.detail:
        rim = rectangle(0, (y0+y1)/2, 34.36, y1-y0)
        for wall in m.walls(rim)[:2]+m.walls(rim)[3:]:
            wall.panel(wall.length/2, 6.55, wall.length-1.2, 1.15, metal("596267"), .05)
            wall.box(wall.length/2, 8.2, wall.length, .35, .3, PALE, -.18)
    for x in (-13.72, -9.15, -4.6, 4.55, 9.1, 13.67):
        m.box(x, -38.75, 0, 1.76, .88, 6.2, PIER, top=False, bottom=False)
    for x in (-16.75, 16.75):
        for y in (-36.68, -32.1, -27.53):
            m.box(x, y, 0, .86, 1.78, 6.2, PIER, top=False, bottom=False)
    front = m.wall((-16.5, -38.6), (16.5, -38.6))
    for x in (-11.43, 11.4):
        front.panel(16.5+x, .7, 2.5, 3.6, LAMPS[0], .05)
    m.wall((-3.7, -34.7), (3.67, -34.7)).panel(3.7, .2, 4.6, 3.4, LAMPS[2], .05)

    # Yonge Street canopy and the glazed subway entrance beside it.
    m.box(-19.35, -6.2, 4.6, 4.3, 21.3, .55, metal("8f979a"))
    m.box(-19.25, 10.1, 0, 4.15, 11.25, 4.1, DARK, top=glass("41545b"), bottom=False)
    m.box(-19.25, 10.1, 4.1, 4.3, 11.4, .16, metal("798387"), top=glass("53666d"))
    if m.detail:
        for i in range(1, 6):
            m.box(-19.25, 4.5+i*1.87, 4.26, 4.2, .12, .08, STEEL, bottom=False)
        for x in (-20.6, -19.2, -17.9):
            m.box(x, 10.1, 4.26, .1, 11.2, .08, STEEL, bottom=False)
        west = m.wall((-21.325, 15.7), (-21.325, 4.5))
        for i in range(7):
            west.panel(i*11.2/6, 0, .1, 4.1, STEEL, .03)
        for y in (-15.8, -8.8, -1.8):
            m.column(-21, y, 0, .14, 4.6, STEEL, 8, cap=False)
    door = m.wall((-X, 4), (-X, -13))
    for s in (4, 13.2):
        door.panel(s, .2, 4.2, 3.4, LAMPS[0], -.3)
    m.light(-19.4, -6, 4.2, 8, "ffd09a")
    m.light(0, -37.4, 4.8, 7, "ffd09a")


def build(m):
    shaft(m)
    crown(m)
    base(m)
