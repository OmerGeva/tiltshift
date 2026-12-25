"""John Hay Library, a 1910 marble library with its 1939 brick wing.

Plan and roof levels were fitted to USGS lidar returns. Local +X points out of
the Prospect Street front and +Y runs up Prospect Street. Levels in E() are the
survey's elevations in metres. Facade divisions are visual estimates.
"""
from math import cos, pi, sin, tau

from art import ashlar, brick, circle, glass, metal, rectangle, shingle, warm
from details import hip, roundel, shrub

PLACE = dict(
    name="John Hay Library",
    at=[-71.40498613, 41.82636914],
    angle=5,
    group="museum",
    detail=58,
    replace=[],
    view=[1, 1, 8, 19.2, 58, -48],
)

GRADE = 33.49                 # map terrain at the origin
FOOT = -5.2                   # walls continue below the falling street


def E(level):
    return level-GRADE


marble = ashlar("efe1c6")
plinth = ashlar("dccdb3")
trim = "f7ecd6"
shade = "a9a293"
buff = ashlar("d8ccb4")
copper = metal("8db3a0")
membrane = "e6e5df"
slate = shingle("6d7776")
redbrick = brick("a4553f")
dark = glass("44596a")
room = warm("4c5a62")
lawn = "7f9f5c"

# Measured wall planes.
WEST, EAST, SOUTH, NORTH = -16.15, 14.7, -17.6, 18.7
WING, INNER = 3.9, -1.0       # west face and south end of the north arm
MID = .55                     # centre of the Prospect Street front


def block(m, x0, x1, y0, y1, z0, z1, paint, top=None):
    m.box((x0+x1)/2, (y0+y1)/2, z0, x1-x0, y1-y0, z1-z0, paint, top=top, bottom=False)


def pane(m, w, s, z0, z1, width, on, *, cols=4, rows=4, out=.05, arch=False, frame=trim):
    paint = room if on else dark
    if arch:
        w.arch(s, z0, width, z1-z0, paint, out, 10 if m.detail else 6)
    else:
        w.panel(s, z0, width, z1-z0, paint, out)
    if m.detail:
        for i in range(1, cols):
            x = (i/cols-.5)*width
            cut = (width/2-(width**2/4-x*x)**.5) if arch else 0
            w.panel(s+x, z0, .10 if i*2 == cols else .05, z1-z0-cut, frame, out+.03)
        for i in range(1, rows):
            w.panel(s, z0+(z1-z0)*i/rows, width*.98, .055, frame, out+.035)


def pilaster(m, w, s, width=1.02, out=0.):
    w.box(s, E(39.35), width, .24, E(49.6)-E(39.35), marble, out+.12, top=False)
    if m.detail:
        w.box(s, E(39.35), width+.24, .4, .4, trim, out+.14)
        # The carved capitals are reduced to a block and two plain scrolls.
        w.box(s, E(49.18), width+.08, .34, .42, trim, out+.17)
        for side in (-1, 1):
            w.box(s+side*width*.47, E(48.98), .3, .42, .38, trim, out+.21)


def bay(m, w, s, tall, upper, *, width=2., narrow=1.65):
    pane(m, w, s, E(39.45), E(44.5), width, tall, cols=4, rows=6)
    pane(m, w, s, E(46.75), E(48.9), narrow, upper, cols=4, rows=4)
    w.box(s, E(46.45), narrow+.6, .34, .24, trim, .17)
    if m.detail:
        w.box(s, E(46.0), narrow+.15, .12, .45, trim, .06)
        w.box(s, E(44.6), .46, .24, .95, trim, .12)


def balusters(m, w, s, z, width, h, gap=.36, out=.02):
    """A shadowed opening with evenly spaced balusters."""
    w.panel(s, z, width, h, shade, out)
    if m.detail:
        n = max(3, round(width/gap))
        for i in range(n):
            p = s+width*((i+.5)/n-.5)
            for lo, hi, r in ((0, .5, .10), (.5, 1, .06)):
                w.panel(p, z+h*lo, 2*r, h*(hi-lo), trim, out+.05)


def balustrade(m, a, b, z, h=.88, piers=3, foot=None):
    """A low terrace wall with panels on both faces, following a sloping top."""
    w = m.wall(a, b)
    L = w.length
    w.box(L/2, z, L, .34, h, trim)
    for i in range(piers+1):
        w.box(L*i/piers, z, .58, .52, h+.07, plinth)
    if m.detail:
        for face in (w, m.wall(b, a)):
            for i in range(piers):
                balusters(m, face, L*(i+.5)/piers, z+.17, L/piers-.85, h-.34, out=.19)
        w.box(L/2, z+h, L, .46, .10, trim)


def urn(m, x, y, z, r=.36):
    n = 10 if m.detail else 6
    m.lathe(x, y, [(r*.55, z), (r*.3, z+r*.45), (r, z+r*1.25), (r*1.08, z+r*1.6),
                   (0, z+r*1.62)], trim, n)


def main_block(m):
    # The measured L is two solids because their roof decks differ.
    block(m, WEST, EAST, SOUTH, INNER, FOOT, E(51.95), marble, membrane)
    block(m, WING, EAST, INNER, NORTH, FOOT, E(51.2), marble, membrane)

    south = m.wall((WEST, SOUTH), (EAST, SOUTH))
    east = m.wall((EAST, SOUTH), (EAST, NORTH))
    north = m.wall((EAST, NORTH), (WING, NORTH))
    west = m.wall((WEST, INNER), (WEST, SOUTH))
    c = MID-SOUTH                       # east wall distance to the entrance

    for w in (south, east, north, west):
        w.box(w.length/2, FOOT, w.length+.5, .25, E(37.15)-FOOT, plinth, .125)
        w.box(w.length/2, E(39.0), w.length+.36, .18, .35, trim, .09)
        w.box(w.length/2, E(49.6), w.length+.5, .3, .42, trim, .15)

    # College Street, seven even bays above a separate lower door.
    lit_tall, lit_up = {1, 2, 5}, {4}
    for i in range(7):
        s = south.length/2+(i-3)*3.75
        bay(m, south, s, i in lit_tall, i in lit_up)
        if i < 6:
            pilaster(m, south, s+1.875)
        if i != 3:
            south.panel(s, E(34.9), 1.5, 1.25, dark, .29)
    for s in (.75, 2.32, south.length-2.32, south.length-.75):
        pilaster(m, south, s)
    s = south.length/2
    south.box(s, E(33.1), 2.7, .2, 3.0, trim, .35)
    south.panel(s, E(33.1), 1.85, 2.0, "a9a78c", .47)
    south.panel(s, E(35.1), 1.85, .7, room, .47)

    # Prospect Street, three bays on each side of the projecting entrance.
    for side in (-1, 1):
        for j, d in enumerate((6.4, 10., 13.6)):
            bay(m, east, c+side*d, (side, j) in {(-1, 1), (1, 0)}, (side, j) == (1, 2))
        for d in (8.2, 11.8, 15.75, 17.35):
            pilaster(m, east, c+side*d)
    east.box(c, FOOT, 9.5, .3, E(49.6)-FOOT, marble, .15)
    east.box(c, FOOT, 9.8, .3, E(37.15)-FOOT, plinth, .32)
    east.box(c, E(49.6), 9.8, .34, 1.4, marble, .33)
    for side in (-1, 1):
        for d in (2.78, 4.05):
            pilaster(m, east, c+side*d, .96, .3)
    entrance(m, east, c)

    # Garden end, with two upper windows, blind panels and basement openings.
    for i, s in enumerate((3.78, 7.02)):
        pane(m, north, s, E(46.75), E(48.9), 1.25, False, cols=3)
        north.box(s, E(46.45), 1.8, .3, .24, trim, .15)
        north.panel(s, E(42.6), 1.35, 2.9, trim, .04)
        north.arch(s, E(36.65), 1.3, 2.2, dark, .29, 8)
    for s in (.75, 2.1, 5.4, 8.7, 10.05):
        pilaster(m, north, s, .92)

    # The west face is barely visible beside the art center, so its bays are estimates.
    for i in range(3):
        pane(m, west, 4.3+i*4, E(46.75), E(48.9), 1.4, i == 1, cols=3)
        pane(m, west, 4.3+i*4, E(39.45), E(44.5), 1.5, False, cols=3, rows=6)
    for s in (.75, 6.3, 10.3, 15.8):
        pilaster(m, west, s)

    crown(m, south, east, north, west, c)


def entrance(m, w, c):
    o = .3
    w.box(c, E(37.3), 4.0, .42, 4.95, trim, o+.2)
    w.panel(c, E(37.35), 2.65, 4.2, "6f3f2c", o+.43)
    if m.detail:
        w.panel(c, E(37.35), .07, 4.2, "3e241b", o+.46)
        for side in (-1, 1):
            for z, h in ((.35, .95), (1.55, .5), (2.3, 1.45)):
                w.panel(c+side*.65, E(37.35)+z, .92, h, "85503a", o+.46)
            w.box(c+side*1.78, E(40.9), .3, .7, 1.2, trim, o+.5)
    # Blank lintel, hood and a simplified scrolled crest.
    w.box(c, E(42.1), 4.5, 1.15, .3, trim, o+.55)
    if m.detail:
        w.box(c, E(41.55), 1.6, .1, .42, marble, o+.45)
        for side in (-1, 1):
            a, b = c+side*1.8, c+side*.35
            m.tri(*[w.pt(s, z, o+.72) for s, z in sorted(((a, E(42.4)), (b, E(42.4)), (b, E(43.05))))],
                  trim)
            m.tri(*[w.pt(s, z, o+.72) for s, z in
                    sorted(((a, E(42.4)), (b, E(42.4)), (b, E(43.05))), reverse=True)], trim)
        urn(m, *w.xy(c, o+.6), E(42.4), .42)
    # Tall round-headed window in a moulded surround.
    w.arch(c, E(43.35), 3.05, 5.75, trim, o+.05, 12 if m.detail else 6)
    pane(m, w, c, E(43.5), E(48.55), 2.05, True, cols=4, rows=7, out=o+.09, arch=True)
    w.box(c, E(48.4), .62, .5, 1.05, trim, o+.25)
    for side in (-1, 1):
        x, y = w.xy(c+side*3.35, o+.52)
        m.box(x, y, E(39.1), .3, .3, .62, warm("ffc77c"), w.angle, top="33463f")
        m.light(x, y, E(39.4), 3.2, "ffc27d")


def crown(m, south, east, north, west, c):
    # The cornice shelf is measured at 51.7 m and overhangs the wall by about 0.8 m.
    shelf = [(-17.05, -18.5), (15.45, -18.5), (15.45, MID-4.95), (15.75, MID-4.95),
             (15.75, MID+4.95), (15.45, MID+4.95), (15.45, 19.55), (3.5, 19.55),
             (3.5, INNER), (-17.05, INNER)]
    low = [(-16.7, -18.12), (15.1, -18.12), (15.1, MID-4.8), (15.4, MID-4.8),
           (15.4, MID+4.8), (15.1, MID+4.8), (15.1, 19.2), (3.7, 19.2),
           (3.7, INNER), (-16.7, INNER)]
    m.prism(low, E(50.75), E(51.2), trim, cap=False, bottom=True)
    m.prism(shelf, E(51.2), E(51.55), trim, cap=False, bottom=True)
    m.sides(shelf, E(51.55), shelf, E(51.7), copper)
    m.cap(shelf, E(51.7), copper, holes=[[(4.4, INNER+.1), (4.4, 18.2), (14.2, 18.2), (14.2, INNER+.1)]])
    if m.detail:
        for w in (south, east, north, west):
            n = round(w.length/.78)
            for i in range(n):
                s = w.length*(i+.5)/n
                o = .3 if w is east and abs(s-c) < 4.9 else 0
                w.box(s, E(50.93), .34, .3, .27, trim, .55+o, top=False)

    # Parapet, 53.55 m, with balusters over the windows.
    h = 53.55-51.7
    spans = [(-16.4, 14.85, -17.7, -17.25), (14.4, 14.85, -17.25, 18.5),
             (4.2, 14.85, 18.5, 18.95), (-16.4, -15.95, -17.25, INNER)]
    for x0, x1, y0, y1 in spans:
        block(m, x0, x1, y0, y1, E(51.6), E(53.55), marble, trim)
    faces = [(m.wall((-16.4, -17.7), (14.85, -17.7)), [15.62+(i-3)*3.75 for i in range(7)], 2.1),
             (m.wall((14.85, -17.7), (14.85, 18.95)),
              [MID+17.7+side*d for side in (-1, 1) for d in (6.4, 10., 13.6)], 2.2),
             (m.wall((14.85, 18.95), (4.2, 18.95)), [3.7, 7.], 1.7)]
    for w, places, width in faces:
        w.box(w.length/2, E(53.38), w.length+.16, .2, .17, trim, .06)
        w.box(w.length/2, E(51.7), w.length+.12, .16, .3, trim, .06)
        for s in places:
            balusters(m, w, s, E(52.12), width, 1.1, .34, out=.03)
    e = faces[1][0]
    e.box(MID+17.7, E(51.7), 9.4, .22, h, marble, .11, top=trim)
    for side in (-1, 1):                # Survey peaks reach 53.8 m at both medallions.
        s = MID+17.7+side*3.8
        e.box(s, E(51.7), 1.45, .3, 2.0, trim, .2)
        roundel(e, s, E(53.0), .82, marble, trim, .42, .17, 16 if m.detail else 8)
    # Low copper-edged coping along the court side.
    block(m, 3.5, 4.3, 6.6, 18.95, E(51.2), E(51.85), copper)


def roofs(m):
    # Shallow raised deck, long skylight and four ventilators over the reading room.
    base = [(-12.2, -16.4), (12, -16.4), (12, INNER), (-12.2, INNER)]
    top = [(-10.3, -15.7), (10.1, -15.7), (10.1, INNER), (-10.3, INNER)]
    m.prism(base, E(51.95), E(52.95), membrane, roof=top)
    block(m, -8.3, 7.1, -10.1, -4.5, E(52.95), E(53.2), copper)
    hip(m, -.6, -7.3, E(53.2), 15., 5.2, 1.4, glass("68736f"), ridge=10.4)
    if m.detail:
        for i in range(17):
            x = -5.6+i*10/16
            for y in (-4.7, -9.9):
                m.beam((x, -7.3, E(54.63)), (x, y, E(53.23)), .045, "9ba9a4", 3)
    for x, y, r, z in ((-10.9, -10.6, .62, 53.9), (9.3, -10.3, .62, 53.85),
                       (-4.2, -12.1, .34, 53.6), (3.3, -11.9, .34, 53.6)):
        n = 10 if m.detail else 6
        m.column(x, y, E(52.3), r*.62, E(z)-E(52.3)-.35, copper, n, cap=False)
        m.column(x, y, E(z)-.35, r, .35, copper, n, upper=r*.35)

    # Link, lift enclosure and rear stack block.
    block(m, -5.8, WING, INNER, 5., FOOT, E(51.05), buff, membrane)
    block(m, -5.8, 1.6, 4.65, 5.1, E(51.05), E(51.8), buff, copper)
    block(m, 1.6, 4.7, INNER, 6.6, E(46), E(52.8), buff, "cfcabd")
    x0, x1, y0, y1 = -16.3, -5.6, INNER, 15.4
    block(m, x0, x1, y0, y1, FOOT, E(50.2), buff, membrane)
    for a, b, c, d in ((x0-.35, x0+.35, y0, y1+.35), (x1-.35, x1+.35, 5, y1+.35),
                       (x0+.35, x1-.35, y1-.35, y1+.35)):
        block(m, a, b, c, d, E(50.2), E(51.6), buff)
        block(m, a, b, c, d, E(51.6), E(51.85), copper)
    # Two roof units, visible in the 2026 orthophoto but newer than the survey.
    for x in (-14., -8.3):
        block(m, x-1.3, x+1.3, 7., 12.6, E(50.2), E(51.75), "d9d8d2")
        if m.detail:
            for i in range(4):
                m.box(x, 7.8+i*1.3, E(51.75), 1.9, .5, .06, metal("8b9290"), bottom=False)
    # Narrow windows light the eight stack floors.
    w = m.wall((x0, y1), (x0, y0))
    v = m.wall((x1, y1), (x0, y1))
    for face, count, bottom in ((w, 5, 34.), (v, 3, 47.)):
        for i in range(count):
            s = face.length*(i+.5)/count
            face.panel(s, E(bottom), .85, E(49.4)-E(bottom), dark, .05)
            for j in range(1, int((49.4-bottom)/2.2)+1):
                face.panel(s, E(bottom)+j*2.2-.3, .95, .3, buff, .08)
    w.panel(w.length*.3, E(40.9), .85, 1.6, room, .08)


def brick_wing(m):
    x0, x1, eave, deck = -16.2, 3.85, 42.1, 45.9
    y0, y1 = 15.75, 33.
    block(m, -5.25, WING, 5., 13., FOOT, E(46.7), buff, membrane)       # sunken court roof
    gravel = "bfb5a4"
    # The east half joins the court, the west half joins the stacks.
    block(m, x0, .1, y0, y1, FOOT, E(deck), redbrick, gravel)
    block(m, -5.25, x1, 13., y0, FOOT, E(deck), redbrick, gravel)
    block(m, .1, x1, y0, y1, FOOT, E(eave), redbrick)
    m.quad((4.2, y0, E(eave-.1)), (4.2, y1, E(eave-.1)), (.1, y1, E(deck)), (.1, y0, E(deck)), slate)
    m.quad((x1, y0, E(eave-.1)), (x1, y1, E(eave-.1)), (4.2, y1, E(eave-.1)), (4.2, y0, E(eave-.1)), trim)
    m.box(4.02, (NORTH+y1)/2, E(eave)-.45, .34, y1-NORTH, .36, trim, top=copper)
    m.box(.05, (y0+y1)/2, E(deck)-.05, .4, y1-y0, .2, copper)
    # Raised north fire wall, about 1.3 m above the deck, stepping down the roof slope.
    block(m, x0, .4, 31.9, 33.05, E(eave), E(47.2), redbrick, trim)
    for z0, z1, y in ((eave, deck, y1), ):
        m.tri((.1, y, E(z0)-.1), (.1, y, E(z1)), (4.1, y, E(z0)-.1), redbrick)
        m.tri((.1, y, E(z0)-.1), (4.1, y, E(z0)-.1), (.1, y, E(z1)), redbrick)
    # Dormer peaks appear in the returns every 2.8 m, at about 44.8 m.
    for i in range(5):
        y = 20.55+i*2.78
        front, back, half = 3.25, .75, .72
        f, g = E(42.75), E(44.2)
        ridge = E(44.85)
        m.quad((front, y-half, f), (front, y+half, f), (front, y+half, g), (front, y-half, g), trim)
        m.tri((front, y-half, g), (front, y+half, g), (front, y, ridge), trim)
        m.tri((front, y-half, f), (front, y-half, g), (1.7, y-half, g), slate)
        m.tri((front, y+half, f), (1.7, y+half, g), (front, y+half, g), slate)
        m.quad((3.42, y-half-.14, g-.1), (3.42, y, ridge), (back+.35, y, ridge), (1.6, y-half-.14, g-.1), copper)
        m.quad((3.42, y, ridge), (3.42, y+half+.14, g-.1), (1.6, y+half+.14, g-.1), (back+.35, y, ridge), copper)
        w = m.wall((front, y-half), (front, y+half))
        pane(m, w, half, f+.35, g-.05, .95, i == 3, cols=2, rows=3)
    # Tall white-framed sashes face the lawn.
    w = m.wall((x1, NORTH), (x1, y1))
    for i in range(5):
        s = 20.55+i*2.78-NORTH
        w.panel(s, E(37.55), 1.75, 3.5, trim, .05)
        pane(m, w, s, E(37.7), E(40.9), 1.45, i in (1, 4), cols=4, rows=5, out=.09)
    # The rear service face is an estimate with regular sashes.
    w = m.wall((x0, y1), (x0, y0))
    for floor, z in enumerate((34.2, 38.1, 42.)):
        for i in range(5):
            s = w.length*(i+.5)/5
            w.panel(s, E(z), 1.45, 2.2, trim, .04)
            pane(m, w, s, E(z)+.1, E(z)+2.1, 1.2, (i+3*floor) % 7 == 2, cols=2, rows=3, out=.08)
    # Low roof curbs seen in both the survey and orthophoto.
    for y in (18.6, 22.6, 26.9):
        block(m, -4.1, -1.7, y-.95, y+.95, E(deck), E(46.25), "8e8879", "d2c9b8")
    m.box(-10.4, 31.1, E(deck), 2.2, 2.4, 2.1, copper, top=glass("6c8791"), bottom=False)


def terraces(m):
    # Measured planted levels in front of both public faces.
    for x0, x1, y0, y1, z in ((EAST, 21.1, -18.1, -6., 36.55), (EAST, 21.1, 7.1, 18.6, 36.6),
                              (-15.2, -2.75, -22.9, SOUTH, 34.4), (1.35, 21.1, -22.9, -18.1, 34.7),
                              (1.35, EAST, -18.1, SOUTH, 34.7)):
        block(m, x0, x1, y0, y1, FOOT, E(z), plinth, lawn)
    for a, b, z, n in (((20.85, -17.85), (20.85, -6.2), 36.55, 4), ((15.1, -17.85), (20.85, -17.85), 36.55, 2),
                       ((15.6, -6.2), (20.85, -6.2), 36.55, 2),
                       ((20.85, 7.35), (20.85, 18.35), 36.6, 4), ((20.85, 18.35), (15.1, 18.35), 36.6, 2),
                       ((20.85, 7.35), (15.6, 7.35), 36.6, 2),
                       ((-14.95, -22.65), (-3., -22.65), 34.4, 4), ((1.6, -22.65), (20.85, -22.65), 34.7, 6),
                       ((20.85, -22.65), (20.85, -18.3), 34.7, 2), ((-14.95, -18.), (-14.95, -22.65), 34.4, 2),
                       ((-3., -22.65), (-3., -18.), 34.4, 2), ((1.6, -18.), (1.6, -22.65), 34.7, 2)):
        balustrade(m, a, b, E(z), piers=n)

    # Entrance landing between two flights that rise toward the building.
    block(m, EAST, 18.6, MID-2.1, MID+2.1, FOOT, E(37.32), plinth, trim)
    n = 9 if m.detail else 3
    for y0, y1, foot in ((-5.95, MID-4., 34.95), (MID+4., 7.05, 35.35)):
        block(m, EAST, 17.3, y0, y1, FOOT, E(36.5), plinth, trim)
        for i in range(n):
            x = 17.3+(i+.5)*3.6/n
            m.box(x, (y0+y1)/2, FOOT, 3.6/n, y1-y0, E(36.5-(36.5-foot)*(i+1)/(n+1))-FOOT, trim, bottom=False)
    k = 4 if m.detail else 2
    for side in (-1, 1):
        for i in range(k):
            y = MID+side*(2.1+(i+.5)*1.9/k)
            m.box(16.65, y, FOOT, 3.9, 1.9/k, E(37.32-.8*(i+1)/(k+1))-FOOT, trim, bottom=False)
        # Sloping cheek walls of the central screen.
        a, b = (18.55, MID+side*2.1), (18.55, MID+side*4.)
        w = m.wall(*((a, b) if side > 0 else (b, a)))
        hi, lo = E(38.1), E(37.4)
        za, zb = (hi, lo) if side > 0 else (lo, hi)
        L = w.length
        for out, order in ((.2, 1), (-.2, -1)):
            pts = [w.pt(0, FOOT, out), w.pt(L, FOOT, out), w.pt(L, zb, out), w.pt(0, za, out)]
            m.quad(*pts[::order], plinth)
        m.quad(w.pt(0, za, .2), w.pt(L, zb, .2), w.pt(L, zb, -.2), w.pt(0, za, -.2), trim)
        m.box(18.55, MID+side*2.1, FOOT, .72, .72, E(38.2)-FOOT, plinth, top=trim, bottom=False)
        m.box(18.55, MID+side*4., FOOT, .8, .72, E(37.55)-FOOT, plinth, top=trim, bottom=False)
        m.box(20.6, MID+side*4., FOOT, .75, .72, E(36.3)-FOOT, plinth, top=trim, bottom=False)
        w2 = m.wall((18.9, MID+side*4.), (20.3, MID+side*4.))
        m.box(*w2.xy(.7), FOOT, 1.4, .4, E(36.5)-FOOT, plinth, top=trim, bottom=False)
        urn(m, 18.55, MID+side*2.1, E(38.2))
    urn(m, 20.85, -6.2, E(37.5))
    urn(m, 20.85, 7.35, E(37.55))
    balustrade(m, (18.55, MID-1.75), (18.55, MID+1.75), E(37.32), .76, 1)
    block(m, 18.7, 21., MID-3.7, MID+3.7, FOOT, E(35.4), plinth, trim)
    m.box(19.05, MID, E(35.4), .55, 6.6, .45, trim, bottom=False)

    # Lower College Street doorway, steps and ball-topped gate piers.
    x = -.7
    block(m, -2.75, 1.35, -19.4, SOUTH, FOOT, E(33.1), plinth, trim)
    for i in range(n):
        y = -19.4-(i+.5)*3.8/n
        m.box(x, y, FOOT, 4.1, 3.8/n, E(33.1-1.15*(i+1)/(n+1))-FOOT, trim, bottom=False)
    for side in (-1, 1):
        p = x+side*2.35
        m.box(p, -22.9, FOOT, 1.05, 1.05, E(35.55)-FOOT, plinth, bottom=False)
        m.box(p, -22.9, E(35.55), 1.3, 1.3, .22, trim)
        m.ellipsoid(p, -22.9, E(36.18), .42, .42, .44, trim, 10 if m.detail else 6, 6 if m.detail else 4)

    # Loose planting follows what is present, without a survey of each shrub.
    for i, (x, y, r) in enumerate(((17.8, -15.4, 1.05), (18.4, -11.7, 1.25), (17.6, -8.6, .95),
                                   (18.2, 10., 1.1), (17.8, 13.1, 1.2), (18.3, 16.1, .95),
                                   (18.8, -20.4, .62), (17.3, -20.6, .62), (15.8, -20.4, .62),
                                   (14.3, -20.6, .62), (8., -20.3, .8), (4.2, -20.3, .7), (-9., -20.4, .75))):
        z = 34.7 if y < -18 else 36.55
        if x < 0:
            z = 34.4
        shrub(m, x, y, E(z), r, ("66894e", "769657", "58804b")[i % 3], 8 if m.detail else 5)


def build(m):
    main_block(m)
    roofs(m)
    brick_wing(m)
    terraces(m)
