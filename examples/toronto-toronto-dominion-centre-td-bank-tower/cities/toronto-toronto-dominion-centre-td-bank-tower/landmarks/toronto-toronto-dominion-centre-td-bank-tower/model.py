"""TD Bank Tower, the 56-storey slab at 66 Wellington Street West, Toronto.

+X follows Wellington Street to the east-northeast, -Y faces the street.
Plan and height follow the City massing record. Levels are visual estimates.
"""
from math import cos, pi, sin, tau
from art import ashlar, circle, glass, metal, rectangle, warm

X, Y = 37.19, 18.94             # survey envelope, out to the mullion tips
GX, GY = 36.76, 18.51           # glass line
TOP = 222.8
Z0, FLOOR, ROWS = 10.5, 3.72, 54
CROWN = Z0 + FLOOR*ROWS         # blank louvres above the last office floor
BANDS = ((12, 14), (36, 38))    # louvred plant floors, as office row numbers
MODULE = 1.524
BAY_X, BAY_Y = 6*MODULE, 8*MODULE

PLACE = dict(name="TD Bank Tower", at=[-79.38106485, 43.64751841], angle=16.729,
             group="attraction", view=[0, 0, 110, 17, 58, 28], detail=72,
             replace=[[-X, -Y, X, Y]],
             lot=dict(ground=[-38.4, -25.2, 38.4, 25.2], surface="plaza"))

STEEL = "303338"
SPANDREL = "42464c"
MULLION = "3b3d41"
LOUVRE = "212327"
FIN = "2d3035"
PANE = glass("4a4038")
LOBBY = glass("6d5a45")
ROOF = "d9d9d4"
TRAVERTINE = ashlar("cdbb9c")
GRANITE = ashlar("8b8782")
ROOMS = (warm("e8bd7c"), warm("d9a764"), warm("f0d3a0"))


def noise(*v):
    n = 2166136261
    for a in v:
        n = ((n ^ (a+101))*16777619) & 0xffffffff
        n ^= n >> 13
    return (n*2654435761 & 0xffffffff)/2**32


def plant(row):
    return any(a <= row < b for a, b in BANDS)


def occupied(side, row, count):
    """Short runs of lit rooms. The same list serves both detail levels."""
    busy = .05 + .27*noise(side, row, 7)**2
    i = 0
    while i < count:
        n = min(1 + int(4*noise(side, row, i, 3)), count-i)
        if noise(side, row, i, 11) < busy:
            yield i, n, ROOMS[int(3*noise(side, row, i, 5))]
        i += n + (noise(side, row, i, 17) < .5)


def facade(m, side, wall, count):
    start = (wall.length-count*MODULE)/2
    mid = wall.length/2

    def strip(z, h, tint, out=.13):
        wall.panel(mid, z, wall.length, h, tint, out)

    # One continuous metal band per floor, from window head to the next sill.
    strip(Z0-.75, 1.4, STEEL)
    for row in range(1, ROWS):
        if not plant(row) and not plant(row-1):
            strip(Z0+row*FLOOR-.37, 1.02, SPANDREL)
    for a, b in BANDS:
        strip(Z0+a*FLOOR-.37, (b-a)*FLOOR+1.02, LOUVRE)
    strip(CROWN-.37, TOP-CROWN+.37, LOUVRE)

    for row in range(ROWS):
        if plant(row):
            continue
        for i, n, tint in occupied(side, row, count):
            wall.panel(start+(i+n/2)*MODULE, Z0+row*FLOOR+.65,
                       n*MODULE-.2, 2.7, tint, .06)

    # Vertical I sections rise unbroken. Structural lines are broader.
    bay = 6 if count == 48 else 8
    for i in range(count+1):
        s = start+i*MODULE
        main = i % bay == 0
        if m.detail:
            wall.box(s, Z0-.75, .46 if main else .17, .3, TOP-Z0+.75,
                     STEEL if main else MULLION, .28)
        elif main or i % 2 == 0:
            wall.panel(s, Z0-.75, .5 if main else .22, TOP-Z0+.75,
                       STEEL if main else MULLION, .43)
        # Paler vertical fins mark the blank plant floors.
        if m.detail and i < count:
            for z, h in [(Z0+a*FLOOR, (b-a)*FLOOR) for a, b in BANDS]+[(CROWN+.5, TOP-CROWN-1)]:
                wall.panel(s+MODULE/2, z, .34, h, FIN, .17)


def ground_floor(m):
    # Paved floor, then a glazed lobby one bay in from each end.
    m.box(0, 0, 0, 2*X, 2*Y, .1, GRANITE, bottom=False)
    lx, ly = 3*BAY_X, GY-3.8
    m.box(0, 0, .1, 2*lx, 2*ly, Z0-.85, LOBBY, top=False, bottom=False)
    # Travertine lift cores show behind the glass as pale panels.
    for side, wall in enumerate(m.walls(rectangle(0, 0, 2*lx, 2*ly))):
        long = side % 2 == 0
        for s in ((-18, -6, 6, 18) if long else (0,)):
            wall.panel(wall.length/2+s, .5, 7.4 if long else 11, 8.4, TRAVERTINE, .05)
        for s in ((-12, 0, 12) if long else ()):
            wall.panel(wall.length/2+s, .5, 3.5, 8.1, warm("d8a35d"), .07)
        if m.detail:
            n = 18 if long else 9
            for i in range(n+1):
                wall.panel(wall.length*i/n, .1, .16, Z0-.85, STEEL, .16)
            wall.panel(wall.length/2, 3.0, wall.length, .16, STEEL, .17)
        if long:
            for t in (-14, 14):
                m.light(*wall.xy(wall.length/2+t, 2.2), 5.5, 11, "ffcf90")
    # Pale soffit under the tower, and the open colonnade of 8 by 3 bays.
    m.cap(rectangle(0, 0, 2*GX, 2*GY)[::-1], Z0-.75, "aaa598")
    for i in range(9):
        for j in range(4):
            if i in (0, 8) or j in (0, 3):
                m.box((i-4)*BAY_X, (j-1.5)*BAY_Y, .1, .95, .95, Z0-.85,
                      STEEL, top=False, bottom=False)
    # A plain entrance canopy on each long side.
    for y in (-1, 1):
        m.box(0, y*(Y+2.1), 5.35, 27.4, 5.4, .5, STEEL, top="77787a")
        if m.detail:
            for x in (-13, -4.4, 4.4, 13):
                m.box(x, y*(Y+4.3), .1, .28, .28, 5.25, STEEL, top=False, bottom=False)


def loop(x, y, r, n):
    """Rounded rectangle for the roof track, counterclockwise."""
    return [(sx*(x-r)+r*cos(a+q*pi/2), sy*(y-r)+r*sin(a+q*pi/2))
            for q, (sx, sy) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1)))
            for a in (k*pi/2/n for k in range(n+1))]


def ribbon(m, x, y, r, n, width, tint, z):
    outer, inner = loop(x, y, r, n), loop(x-width, y-width, r-width, n)
    for a, b, c, d in zip(outer, outer[1:]+outer[:1], inner[1:]+inner[:1], inner):
        m.quad((*a, z), (*b, z), (*c, z), (*d, z), tint)


def roof(m):
    deck = TOP-.42
    m.cap(rectangle(0, 0, 2*GX, 2*GY), deck, ROOF)
    # Low metal coping around the edge.
    for x, y, w, d in ((0, GY-.02, 2*GX+.3, .34), (0, -GY+.02, 2*GX+.3, .34),
                       (GX-.02, 0, .34, 2*GY-.3), (-GX+.02, 0, .34, 2*GY-.3)):
        m.box(x, y, deck-.1, w, d, .52, STEEL, top="8b8e91", bottom=False)
    # Window-cleaning track in two rails with rounded corners.
    n = 5 if m.detail else 2
    ribbon(m, GX-.9, GY-.9, 2.8, n, .24, "55595e", deck+.12)
    ribbon(m, GX-2.3, GY-2.3, 1.9, n, .24, "55595e", deck+.12)
    if m.detail:
        for i in range(-11, 12):
            for y in (-1, 1):
                m.box(i*2.95, y*(GY-1.7), deck, .14, 1.2, .1, "7b7f83", bottom=False)
        for j in range(-4, 5):
            for x in (-1, 1):
                m.box(x*(GX-1.7), j*3, deck, 1.2, .14, .1, "7b7f83", bottom=False)
    # Six cooling-tower openings in line across the east end.
    for i in range(6):
        y = (i-2.5)*5.05
        r = 1.62 if i in (0, 5) else 1.95
        k = 20 if m.detail else 10
        m.column(30.4, y, deck, r+.16, .3, metal("8f9498"), k)
        m.cap(circle(30.4, y, r, k), deck+.34, "26292c")
        if m.detail:
            for a in range(5):
                t = a*tau/5+i*.4
                m.tri((30.4+.25*cos(t), y+.25*sin(t), deck+.4),
                      (30.4+r*.93*cos(t), y+r*.93*sin(t), deck+.4),
                      (30.4+r*.93*cos(t+.42), y+r*.93*sin(t+.42), deck+.4), "565b60")
            m.column(30.4, y, deck+.34, .36, .16, "74797d", 8)
    # Long open plant slot, west of the fans.
    m.box(17.6, 2.2, deck, 3.4, 15.4, .16, "9b9d9c", bottom=False)
    m.box(17.6, 2.2, deck+.16, 2.75, 14.7, .05, "2c2e30", bottom=False)
    if m.detail:
        for i, y in enumerate((-3.5, -1.2, .7, 2.9, 4.6, 6.7, 8.2)):
            m.box(17.6+(i % 3-1)*.3, y, deck+.21, 1.7, .85, .22,
                  ("8e8d88", "6f5a50", "a3a29c")[i % 3], bottom=False)
    # Parked cleaning rig on its short spur, plus hatches and vents.
    m.box(-17.8, -9.8, deck+.35, 3.1, 6.2, 2.5, "6b6f73", top="c9cac6")
    m.box(-15.75, -9.6, deck+.35, .7, 8.2, 1.1, STEEL)
    m.box(-17.8, -5.6, deck+.35, 1.3, 2.4, .5, STEEL)
    m.box(-22.8, -12.9, deck, 2.1, 2.1, .22, "33363a", bottom=False)
    m.box(-17.9, .6, deck, .9, 2.7, .24, "4d5358", bottom=False)
    if m.detail:
        for x in (-18.6, -16.9):
            m.box(x, -14.35, deck, .2, 3.3, .14, "55595e", bottom=False)
        for x, y in ((9, -6), (-30, 1), (6, 3), (-4, 11), (-26, 11), (24, -11)):
            m.column(x, y, deck, .14, .7, "777b7e", 6)


def build(m):
    m.box(0, 0, Z0-.75, 2*GX, 2*GY, TOP-Z0+.33, PANE, top=False, bottom=False)
    for side, wall in enumerate(m.walls(rectangle(0, 0, 2*GX, 2*GY))):
        facade(m, side, wall, 48 if side % 2 == 0 else 24)
    ground_floor(m)
    roof(m)
