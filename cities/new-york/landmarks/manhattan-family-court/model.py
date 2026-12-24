"""Manhattan Family Court, 60 Lafayette Street.

Local -Y faces Lafayette Street, -X Leonard Street and +X Franklin Street.
Zero is the city's surveyed 20 ft grade, so roof levels are NAVD88 less 6.1 m.
"""
from art import ashlar, glass, metal, pavers, rectangle, warm, window

W, E, S, N = -30.2, 30.2, -26.5, 26.45
SOFFIT, STEP = 6.2, 2.7            # entrance overhang, lower wall by Franklin St
TERRACE, DECK, ROOF = 38.1, 47.2, 52.7
NOTCH, LID = 29.2, 39.5            # open corner behind the flags
NL, NR = -2.1, 5.7

PLACE = dict(name="Manhattan Family Court", at=[-74.0027401, 40.7166575], angle=57.31,
             group="building", view=[0, 0, 24, 18.15, 54, -36], anchor=[0, 0, 55],
             detail=66, replace=[[0, 0, 14, 14]])

GRANITE = ashlar("d0d0cb")
PALE = "ced3d4"
SEAM = "a5acae"
FRAME = "6f797c"
DARK = glass("2f3f49")
FROST = glass("8fa8a8")
MEMBRANE = "b7b5ae"
SHADE = "8b8f8f"

BLOCK = [(NL, S), (E, S), (E, N), (W, N), (W, 1.6)]
PENT = [(.5, -17.7), (25.3, -17.7), (25.3, 21.5), (-22.5, 21.5), (-22.5, 5.3)]


def pane(side, row, i):
    """The same occupied rooms at both scales."""
    h = (side*7919 + row*1543 + i*389 + row*i*61) % 1009
    h = (h*h + 71*h) % 101
    return warm("8b9794") if h < 11 else window("7f949c") if h < 16 else DARK


def ribbon(m, wall, side, row, a, b, z, h=1.12):
    """Frosted strip with small dark sashes, not one continuous light."""
    wall.panel((a+b)/2, z-h/2, b-a, h, FROST, .05)
    n = round((b-a)/2.45)
    pitch = (b-a)/n
    for i in range(n):
        wall.panel(a+(i+.5)*pitch, z-h/2+.1, 1.0, h-.2, pane(side, row, i), .1)
        if m.detail and i:
            wall.panel(a+i*pitch, z-h/2, .09, h, FRAME, .12)
    if m.detail:
        wall.box((a+b)/2, z-h/2-.16, b-a+.2, .2, .15, PALE, .08)
        wall.panel((a+b)/2, z+h/2, b-a+.1, .1, SEAM, .1)


def square(m, wall, side, row, s, z, w, h):
    wall.panel(s, z-h/2, w, h, FRAME, .05)
    wall.panel(s, z-h/2+.12, w-.24, h-.24, pane(side, row, int(s*3)), .1)
    if m.detail and w > 1.5:
        wall.panel(s, z-h/2, .1, h, PALE, .15)
        wall.panel(s, z+h*.18, w, .1, PALE, .15)


def parapet(m, ring, z, h, tint):
    for wall in m.walls(ring):
        wall.box(wall.length/2, z, wall.length, .36, h, tint, -.18)


def joints(m, wall, z, top, pitch=4.1):
    if m.detail:
        n = max(1, round(wall.length/pitch))
        for i in range(1, n):
            wall.panel(i*wall.length/n, z, .06, top-z, SEAM, .03)
        for j in range(1, round((top-z)/1.9)):
            wall.panel(wall.length/2, z+j*1.9, wall.length, .05, SEAM, .03)


def ceiling(m, x0, y0, x1, y1, z, tint):
    m.quad((x0, y0, z), (x0, y1, z), (x1, y1, z), (x1, y0, z), tint)


def masses(m):
    # The base steps back below the soffit, then returns to the street wall.
    foot = [(W, S+1.8), (-24.6, S+1.8), (-24.6, S+6), (-3.5, S+6), (-3.5, S+4.5), (7.2, S+2.2)]
    back = [(E, N), (W, N)]
    m.prism(foot+[(7.2, S+.9), (E, S+.9)]+back, -3, STEP, GRANITE, cap=False)
    m.prism(foot+[(7.2, S), (E, S)]+back, STEP, SOFFIT, GRANITE, cap=False)
    ceiling(m, 7.2, S, E, S+.9, STEP, SHADE)
    ceiling(m, W, S, 7.2, S+6, SOFFIT, "aeb2b1")

    # Two-storey window recess on the street front.
    box = rectangle(0, (S+N)/2, E-W, N-S)
    m.prism(box, SOFFIT, 12.9, GRANITE, cap=False)
    m.prism([(W, S), (-6.4, S), (-6.4, S+2.1), (6.8, S+2.1), (6.8, S), (E, S)]+back,
            12.9, 18.7, GRANITE, cap=False)
    m.quad((-6.4, S, 12.9), (6.8, S, 12.9), (6.8, S+2.1, 12.9), (-6.4, S+2.1, 12.9), GRANITE)
    ceiling(m, -6.4, S, 6.8, S+2.1, 18.7, SHADE)
    m.prism(box, 18.7, NOTCH, GRANITE, cap=False)

    # A corner is carved out below the raised diagonal volume.
    carve = [(NL, S), (NL, -18.8), (NR, -15), (NR, S)]
    m.prism([(W, S)]+carve+[(E, S)]+back, NOTCH, TERRACE, GRANITE, cap=False)
    m.cap([(NL, S), (NR, S), (NR, -15), (NL, -18.8)], NOTCH, pavers("bdbbb2"))
    m.cap([(W, S), (NL, S), (W, 1.6)], TERRACE, pavers("cbc5b8"))
    shell = [(NL, -18.8), (NR, -15), (NR, S), (E, S), (E, N), (W, N), (W, 1.6), (NL, S)]
    m.prism(shell, TERRACE, LID, GRANITE, cap=False)
    m.quad((NL, S, LID), (NL, -18.8, LID), (NR, -15, LID), (NR, S, LID), PALE)
    m.prism(BLOCK, LID, DECK, GRANITE, cap=MEMBRANE)
    parapet(m, BLOCK, DECK, 1.15, PALE)
    for a, b in (((W, S), (NL, S)), ((W, 1.6), (W, S))):
        wall = m.wall(a, b)
        wall.box(wall.length/2, TERRACE, wall.length, .36, .32, PALE, -.18)


def street_front(m):
    wall = m.wall((W, S), (E, S))
    at = lambda x: x-W
    rows = [
        (34.2, [(-28.4, -4.4)]), (30.1, [(-28.4, -4.4), (8.4, 28.4)]),
        (26.0, [(-28.4, 28.4)]), (21.9, [(-28.4, 28.4)]),
        (17.8, [(-28.4, -8.8), (9.6, 28.4)]), (13.7, [(-28.4, -8.8), (9.6, 28.4)]),
        (9.6, [(-28.4, -8.8), (-6.4, 6.8), (9.6, 28.4)]), (5.2, [(9.6, 28.4)]),
    ]
    for row, (z, spans) in enumerate(rows):
        for k, (a, b) in enumerate(spans):
            ribbon(m, wall, 1+k, row, at(a), at(b), z)

    # Open gallery, five square windows and the pierced mechanical screen.
    for i in range(9):
        x = 9.45+i*2.23
        wall.panel(at(x), 33.3, 1.62, 1.95, glass("26333b"), .05)
        if m.detail:
            wall.panel(at(x)-.62, 33.3, .3, 1.95, "aeb1ad", .09)
    for i in range(5):
        square(m, wall, 5, 1, at(9.55+i*4.47), 38.75, 2.15, 2.3)
    for x in (.8, 3.1, 7.9, 10.2):
        square(m, wall, 6, 2, at(x), 42.4, .95, .95)
    wall.panel(at(20.4), 41.9, 15.8, 2.5, "8f9493", .05)
    if m.detail:
        for i in range(33):
            wall.panel(at(12.5)+i*.494, 41.9, .21, 2.5, "c6c7c2", .1)
        for j in range(6):
            wall.panel(at(20.4), 41.9+j*.458, 15.8, .21, "c6c7c2", .11)

    # Pale metal wraps the raised corner and runs over the granite.
    wall.panel(at((NL+NR)/2), LID, NR-NL, DECK-LID, PALE, .03)
    wall.panel(at((NR+E)/2), 45.9, E-NR, DECK-45.9, PALE, .03)
    if m.detail:
        for z in (41.4, 43.3, 45.2):
            wall.panel(at((NL+NR)/2), z, NR-NL, .05, SEAM, .06)

    # The broad waiting-room window has slender horizontal sunshades.
    bay = m.wall((-6.4, S+2.1), (6.8, S+2.1))
    bay.panel(6.6, 12.9, 13.2, 5.8, glass("30414a"), .05)
    for i, j in ((1, 0), (4, 0), (3, 1), (6, 1)):
        bay.panel(.94+i*1.886, 13.2+j*2.9, 1.5, 1.9, warm("829493"), .1)
    for i in range(1, 7):
        bay.panel(i*1.886, 12.9, .13, 5.8, FRAME, .15)
    if m.detail:
        for j in range(1, 6):
            bay.box(6.6, 12.9+j*.96, 13.2, .42, .08, PALE, .5)
        for z in (13.4, 13.75, 14.1):
            wall.panel(at(.2), z, 13.2, .05, PALE, -.25)


def entrance(m):
    glassy = m.wall((-24.6, S+6), (-3.5, S+6))
    glassy.panel(10.55, -1.7, 21.1, 7.9, glass("40535b"), .05)
    for i in range(9):
        s = 1.17+i*2.344
        if i in (1, 3, 4, 6, 8):
            glassy.panel(s, -1.5, 1.95, 3.0, warm("a39a83"), .1)
        if i in (2, 5):
            glassy.panel(s, 2.0, 1.95, 2.6, warm("a39a83"), .1)
        if m.detail:
            glassy.panel(s+1.17, -1.7, .13, 7.9, PALE, .16)
    if m.detail:
        for z in (1.6, 4.7):
            glassy.panel(10.55, z, 21.1, .14, PALE, .17)
    for x in (-22.6, -18, -13.4, -8.8):
        m.box(x, S+2.4, -3, .95, 3.6, SOFFIT+3, GRANITE, top=False, bottom=False)
    m.box(-14.9, S-1.35, 4.95, 22.6, 4.7, .42, "bcc2c3")
    for x in (-22.6, -18, -13.4, -8.8):
        m.box(x, S-1.6, 4.9, 1.1, 1.1, .04, warm("d9cfb4"), top=False)
        m.light(x, S-1.6, .2, 3.6, "ffcf94")
    if m.detail:
        base = m.wall((7.2, S+.9), (E, S+.9))
        base.panel(base.length/2, -3, base.length, 1.9, "6f7473", .04)
        for s in (4, 11, 18):
            base.panel(s, .1, 4.2, 1.1, "7f8584", .05)


def other_fronts(m):
    # Regular ribbons on the side streets are an estimate from the street front.
    for side, a, b, start in ((11, (E, S), (E, N), 0), (12, (E, N), (W, N), 0), (13, (W, N), (W, S), 1)):
        wall = m.wall(a, b)
        for row in range(start, 8):
            z = (34.2, 30.1, 26, 21.9, 17.8, 13.7, 9.6, 5.2)[row]
            if row in (4, 5):
                ribbon(m, wall, side, row, 2, wall.length*.39, z)
                ribbon(m, wall, side+3, row, wall.length*.61, wall.length-2, z)
            else:
                ribbon(m, wall, side, row, 2, wall.length-2, z)
        if side == 13:
            ribbon(m, wall, side, 0, 2, wall.length-2, 34.2)
        # Upper rooms, below the metal cap.
        length = N-1.6 if side == 13 else wall.length
        n = round(length/4.6)
        if side == 13:
            wall.panel(length/2, TERRACE, length, DECK-TERRACE, PALE, .03)
        else:
            wall.panel(length/2, 45.9, length, DECK-45.9, PALE, .03)
        for i in range(n):
            square(m, wall, side, 20, (i+.5)*length/n, 40.5 if side == 13 else 38.75, 2.15, 2.3)
        if m.detail:
            wall.panel(wall.length/2, -3, wall.length, 2.6, "777c7b", .04)


def diagonal(m):
    wall = m.wall((W, 1.6), (NL, S))
    wall.panel(wall.length/2, TERRACE, wall.length, DECK-TERRACE, PALE, .03)
    joints(m, wall, TERRACE, DECK)
    for i in range(8):
        square(m, wall, 21, 3, 3+i*4.25, 40.35, 2.7, 2.6)
    wall.panel(26.8, 44.85, 11.2, .55, "3d474c", .08)
    # Windows and guardrail in the carved corner below.
    inner = m.wall((NL, -18.8), (NR, -15))
    inner.panel(inner.length/2, NOTCH, inner.length, LID-NOTCH, PALE, .04)
    inner.panel(inner.length/2, 33.6, inner.length-1, 1.7, DARK, .1)
    if m.detail:
        for z in (29.75, 30.15, 30.5):
            m.beam((NL, S+.3, z), (NR, S+.3, z), .035, PALE, 4)

    # Three poles stand off the parapet. Flags are plain coloured cloth.
    for x, colors in ((0, ("38466e", "c65351", "ece5dc")), (2, ("30373f",)*3),
                      (4, ("4a6fa8", "ece5dc", "dc8240"))):
        y = S-.75
        m.column(x, y, 26.9, .085, 12.2, metal("e0e3e2"), 6)
        m.column(x, y, 39.1, .17, .22, metal("d6c48c"), 6)
        for z in (27.4, 28.7):
            m.box(x, S-.38, z, .14, .8, .14, PALE)
        for i, color in enumerate(colors):
            for a, b in (((x+.1+i*.5, y), (x+.6+i*.5, y-.1)), ((x+.6+i*.5, y-.1), (x+.1+i*.5, y))):
                z = 36.6-i*.22
                m.quad((*a, z), (*b, z-(.22 if a[0] < b[0] else -.22)),
                       (*b, z+(1.68 if a[0] < b[0] else 2.12)), (*a, z+1.9), color)


def rooftop(m):
    # Survey wells hold recessed plant below the penthouse rim.
    west = [(-18.9, 2.7), (-9.6, -6.6), (-8.0, -6.4), (-5.8, -4.2), (-5.8, -2.9), (-14.8, 6.0)]
    east = rectangle(22.1, 14.1, 5.2, 12.4)
    m.prism(PENT, DECK, ROOF, PALE, cap=False)
    m.cap(PENT, ROOF, MEMBRANE, [west[::-1], east[::-1]])
    for hole in (west, east):
        m.sides(hole[::-1], 49.1, hole[::-1], ROOF, SHADE)
        m.cap(hole, 49.1, "79756e")
    m.prism([(-16.9, 2.6), (-9.2, -5.1), (-6.8, -3.4), (-14.8, 4.6)], 49.1, 52.1,
            metal("8d8379"), cap=metal("a4978a"))
    m.box(22.2, 14.1, 49.1, 3.2, 10.6, 3, metal("8d8379"), top=metal("a4978a"), bottom=False)
    for wall in m.walls(PENT):
        joints(m, wall, DECK, ROOF, 5)

    # Hatches and air handlers, located and measured from the 2017 returns.
    for x, y, w, d, h in (
        (18.0, 17.8, 3.6, 3, 1.5), (17.9, 16.1, .9, .9, 1.1), (-18.5, 15.2, 3.2, 3, 1.85),
        (18.4, -1.2, 2.2, 3, 1.25), (18.5, -8, 2.3, 2.3, 1.25), (22.1, -9.3, 2.1, 2.1, 1.1),
        (22.3, -15.0, 1.8, 3, 1.3), (17.0, -15.1, 3.8, 1.7, 1.4), (2.1, -7.4, 3, 2.7, 1.5),
        (2, -15, 2, 2.2, 1.35), (-8.6, 10.4, 1.8, 1.8, 1.1), (2, 9.4, 1.8, 3, 1),
    ):
        m.box(x, y, ROOF, w, d, h, metal("c0c2bd"), top="d2d1ca", bottom=False)
    # The two city-surveyed cooling towers on the lower deck.
    for x, y in ((-7.8, -11.8), (-4.9, -14.9)):
        m.box(x, y, DECK, 3.3, 2.1, 2.4, metal("a8aba7"), -.785, bottom=False)
        if m.detail:
            for t in (-.8, .8):
                m.column(x+t*.707, y-t*.707, DECK+2.4, .62, .18, metal("5d6262"), 12)
    if m.detail:
        for z in (.55, 1.05):
            for a, b in zip(PENT, PENT[1:]+PENT[:1]):
                m.wire((*a, ROOF+z), (*b, ROOF+z), .025, metal("d4d7d6"))
        for x, y, w, d in ((12, -12.4, 15, .5), (4.9, 3, .5, 30), (-3, 18, 15, .5)):
            m.box(x, y, ROOF+.02, w, d, .05, "9a8375", bottom=False)
        for i in range(5):
            x, y = -13.5+i*2.4, 3.2-i*2.4
            m.beam((x-1.3, y-1.3, 52.6), (x+1.3, y+1.3, 52.6), .1, SEAM, 4)


def build(m):
    masses(m)
    street_front(m)
    entrance(m)
    other_fronts(m)
    diagonal(m)
    rooftop(m)
