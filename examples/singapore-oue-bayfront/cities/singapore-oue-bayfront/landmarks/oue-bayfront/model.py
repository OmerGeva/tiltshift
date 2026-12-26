"""OUE Bayfront, 50 Collyer Quay. A dark glass block lifted over a covered forecourt."""
from zlib import crc32

from art import clear_glass, glass, leaf, lit, metal, pavers, rectangle, warm, washed, window

# Local X runs toward the bay, Y along Collyer Quay. The outline is approximate.
# Trimmed on the street side to agree with the published floor plate.
OUTLINE = [(-28.1, -32.8), (28.6, -32.8), (28.6, 33.3), (-12.1, 33.3), (-12.1, -11.6), (-28.1, -11.6)]
PLACE = dict(name="OUE Bayfront", at=[103.8528765, 1.28300837], angle=-3,
             group="attraction", view=[2, 0, 40, 17.9, 60, -52], detail=60,
             replace=[OUTLINE],
             lot=dict(ground=[(-28.6, -33.3), (29.1, -33.3), (29.1, 33.8), (-12.6, 33.8),
                              (-12.6, -11.1), (-28.6, -11.1)], surface="plaza"))

GLASS = glass("323b4a")
DEEP = glass("202936")
PANE = glass("465164")
SPANDREL = metal("353b46")
FRAME = metal("454a55")
LEDGE = washed("9299a4")
FIN = metal("b4b8bc")
STEEL = metal("d0d3d3")
SOFFIT = metal("a7a59f")
ROOF = metal("a3a7a8")
SOLAR = metal("59636f")
STONE = pavers("aaa59b")
GREEN = leaf("55713f")

FLOOR = 4.1
BASE = 10.5                    # underside of the raised block
NOTCH = BASE + 3 * FLOOR       # open sky garden, three storeys tall
UPPER = NOTCH + 3 * FLOOR
DECK = BASE + 15 * FLOOR       # rooftop terrace
CROWN = 79.0
TOP = 82.5

# The front block. Its south-west corner gives way to the finned wing.
BLOCK = [(28.5, -32.7), (28.5, 33.2), (-10, 33.2), (-10, -11.7), (1.5, -11.7), (1.5, -32.7)]
CUT = [(28.5, -4), (28.5, 33.2), (-10, 33.2), (-10, -11.7), (1.5, -11.7), (1.5, -26.5),
       (21.5, -26.5), (21.5, -4)]


def occupied(face, bay, floor):
    """Rooms cluster in short, irregular runs. The same at both detail levels."""
    def draw(*key):
        return crc32(bytes(key)) % 100
    return draw(face, floor, bay//3) < 28 and draw(face, floor, bay, 9) < 68


def rooms(m, wall, face, floors, start=0., end=None, bay=3.):
    end = wall.length if end is None else end
    n = max(1, round((end-start)/bay))
    w = (end-start)/n
    for f in floors:
        z = BASE + f*FLOOR
        for i in range(n):
            if occupied(face, i, f):
                tint = ("8f8b7f", "858b8f", "99907c")[(i+f) % 3]
                wall.panel(start+(i+.5)*w, z+1.05, w*.88, 2.25, window(tint), .07)


def mullions(m, wall, z, top, start, end, pitch=3.):
    n = round((end-start)/pitch)
    for i in range(n+1):
        wall.panel(start+(end-start)*i/n, z, .13, top-z, FRAME, .1)


def ledges(m, wall, floors, start, end):
    """Slim horizontal shades carry the facade rhythm."""
    for f in floors:
        z, s, w = BASE + f*FLOOR, (start+end)/2, end-start
        if m.detail:
            wall.panel(s, z-.55, w, 1.05, SPANDREL, .045)
            wall.box(s, z-.12, w, .62, .24, LEDGE, .33)
        else:
            wall.panel(s, z-.16, w, .34, LEDGE, .12)


def forecourt(m):
    m.prism(OUTLINE, .02, .12, STONE)
    # Set-back lobby. The north end comes closer to the ground line.
    m.box(5, -2, .12, 28, 34, BASE-.12, DEEP, top=False, bottom=False)
    m.box(9.2, 24.1, .12, 38.4, 18.1, BASE-.12, GLASS, top=False, bottom=False)
    lobby = m.wall((19, -19), (19, 15))
    for i in range(8):
        if i % 3 != 1:
            lobby.panel(2.2+i*4.2, .5, 3.5, 4.4, warm("9b8461"), .08)
    if m.detail:
        mullions(m, lobby, .15, BASE, 0, 34, 4.25)
        lobby.panel(17, 5.1, 34, .3, FRAME, .12)
        mullions(m, m.wall((28.4, 15.05), (28.4, 33.15)), .15, BASE, 0, 18.1)
    # Raking columns rise in pairs from a common foot.
    n = 8 if m.detail else 5
    for y in (-23.5, -9.5, 4.5):
        for d in (-3.8, 3.8):
            m.beam((24.6, y, .12), (26.6, y+d, BASE), .62, STEEL, n)
    m.beam((14, -29.5, .12), (18, -30.5, BASE), .62, STEEL, n)
    m.beam((14, -29.5, .12), (10, -30.5, BASE), .62, STEEL, n)
    for y in (-23.5, -9.5, 4.5):
        m.light(25, y, 5.5, 9, "ffd9a6")


def block(m):
    for ring, low, high in ((BLOCK, BASE, NOTCH), (CUT, NOTCH, UPPER), (BLOCK, UPPER, DECK)):
        m.prism(ring, low, high, GLASS, cap=False)
    m.cap(BLOCK[::-1], BASE, SOFFIT)
    m.cap(BLOCK, DECK, ROOF)
    # Sky garden floor and soffit cover only the cut corner.
    garden = [(1.5, -32.7), (28.5, -32.7), (28.5, -4), (21.5, -4), (21.5, -26.5), (1.5, -26.5)]
    m.cap(garden, NOTCH, STONE)
    m.cap(garden[::-1], UPPER, SOFFIT)
    n = 14 if m.detail else 6
    for y in (-31.5, -23.2, -14.9, -6.6):
        m.column(27.2, y, NOTCH, .72, UPPER-NOTCH, STEEL, n, cap=False)
    m.column(9.5, -31.5, NOTCH, .72, UPPER-NOTCH, STEEL, n, cap=False)
    m.box(25.1, -17.5, NOTCH, 1.2, 25, .85, GREEN, bottom=False)
    m.light(25, -18, NOTCH+4.5, 11, "ffe1b8")

    east = m.wall((28.5, -32.7), (28.5, 33.2))
    north = m.wall((28.5, 33.2), (-10, 33.2))
    south = m.wall((1.5, -32.7), (28.5, -32.7))
    low, middle, high = range(3), range(3, 6), range(6, 15)
    rooms(m, east, 0, low)
    rooms(m, east, 0, middle, 29.7)
    rooms(m, east, 0, high)
    rooms(m, south, 1, [*low, *high])
    rooms(m, north, 2, range(15))
    rooms(m, m.wall((21.5, -26.5), (21.5, -4)), 3, middle)
    ledges(m, east, [0, 1, 2, 3, *range(6, 16)], 0, 65.9)
    ledges(m, east, (4, 5), 28.7, 65.9)
    ledges(m, south, [0, 1, 2, 3, *range(6, 16)], 0, 27)
    ledges(m, north, range(16), 0, 31)
    if m.detail:
        for low_z, high_z, start in ((BASE, NOTCH, 0), (NOTCH, UPPER, 28.7), (UPPER, DECK, 0)):
            mullions(m, east, low_z, high_z, start, 65.9)
        mullions(m, north, BASE, DECK, 0, 38.5)
        mullions(m, south, BASE, NOTCH, 0, 27)
        mullions(m, south, UPPER, DECK, 0, 27)
        mullions(m, m.wall((21.5, -26.5), (21.5, -4)), NOTCH, UPPER, 0, 22.5, 3.75)
        for f in (4, 5):
            m.wall((21.5, -26.5), (21.5, -4)).panel(11.25, BASE+f*FLOOR-.2, 22.5, .4, FRAME, .13)
            m.wall((1.5, -26.5), (21.5, -26.5)).panel(10, BASE+f*FLOOR-.2, 20, .4, FRAME, .13)
        for a, b in (((28.2, -32.4), (28.2, -4.2)), ((1.8, -32.4), (28.2, -32.4))):
            m.wire((*a, NOTCH+1.15), (*b, NOTCH+1.15), .045, STEEL)


def crown(m):
    """A thin frame carries the roof across the open east and north terrace."""
    # Solid sign end, left blank.
    m.prism([(1.5, -32.7), (28.5, -32.7), (28.5, -12.5), (1.5, -12.5)], DECK, CROWN, GLASS, cap=False)
    sign = m.wall((28.5, -32.7), (28.5, -12.5))
    sign.panel(10.1, DECK+1.3, 13.2, 4.5, SPANDREL, .1)
    # Restaurant, set back behind the terrace.
    m.prism([(-10, -11.7), (21.5, -11.7), (21.5, 26.5), (-2.5, 26.5), (-2.5, 33.2), (-10, 33.2)],
            DECK, CROWN, DEEP, cap=False)
    hall = m.wall((21.5, -11.7), (21.5, 26.5))
    for i in range(9):
        if i % 4 != 2:
            hall.panel(2.3+i*4.2, DECK+.5, 3.4, 4.2, warm("937651"), .08)
    m.prism(BLOCK, CROWN, TOP, SPANDREL, cap=ROOF)
    m.cap(BLOCK[::-1], CROWN, SOFFIT)
    n = 12 if m.detail else 6
    for y in (-9, -.8, 7.4, 15.6, 23.8, 32):
        m.column(27.3, y, DECK, .58, CROWN-DECK, STEEL, n, cap=False)
    for x in (16.5, 4.5):
        m.column(x, 32, DECK, .58, CROWN-DECK, STEEL, n, cap=False)
    m.box(26, -4, DECK, 1.1, 14, .9, GREEN, bottom=False)
    m.light(24.5, 8, DECK+3, 10, "ffcf91")
    if m.detail:
        for a, b in (((28.35, -12.4), (28.35, 33.05)), ((28.35, 33.05), (-2.3, 33.05))):
            m.wire((*a, DECK+1.2), (*b, DECK+1.2), .045, STEEL)
        for a, b in zip(BLOCK, BLOCK[1:]+BLOCK[:1]):
            wall = m.wall(a, b)
            mullions(m, wall, CROWN, TOP, 0, wall.length, 6)
    # Low solar rows, access hatch and cooling plant behind the parapet line.
    for i in range(5):
        m.box(-4.5+i*6.7, 10, TOP+.02, 5, 38, .34, SOLAR, bottom=False)
    m.box(15, -20, TOP, 9, 11, .8, FRAME, bottom=False)
    if m.detail:
        for i in range(5):
            for y in (-2.7, 3.7, 10, 16.3, 22.7):
                m.box(-4.5+i*6.7, y, TOP+.365, 5, .18, .03, ROOF, bottom=False)
        for y in (-23, -17):
            m.column(15, y, TOP+.8, 1.8, .15, DEEP, 12)


def wing(m):
    """The lower street wing wears close vertical fins on its south and west sides."""
    ring = [(-28, -32.7), (-7, -32.7), (-7, -11.7), (-28, -11.7)]
    m.prism(ring, .12, 70, PANE, cap=ROOF)
    # Shadowed slot between the two blocks.
    m.box(-2.75, -20.7, .12, 8.5, 18, DECK-.12, DEEP, top=ROOF, bottom=False)
    # Narrow slab along Collyer Quay, a little below the crown.
    m.box(-11, 10.75, .12, 2, 44.9, 74, GLASS, top=ROOF, bottom=False)
    south = m.wall((-28, -32.7), (-7, -32.7))
    west = m.wall((-28, -11.7), (-28, -32.7))
    street = m.wall((-12, 33.2), (-12, -11.7))
    slot = m.wall((-7, -29.7), (1.5, -29.7))
    back = m.wall((-12, -11.7), (-28, -11.7))
    for wall, face in ((south, 4), (west, 5), (street, 6), (slot, 7), (back, 8)):
        rooms(m, wall, face, range(14))
    ledges(m, street, range(15), 0, street.length)
    ledges(m, back, range(15), 0, back.length)
    # Shallow fins. Deep ones shimmer in the shadow map at oblique angles.
    for wall in (south, west):
        for i in range(12):
            wall.panel(.4+(wall.length-.8)*i/11, 5, .72, 65, FIN, .12)
    if m.detail:
        mullions(m, street, .2, 74, 0, 44.9, 4.5)
        for f in range(15):
            slot.panel(4.25, BASE+f*FLOOR-.2, 8.5, .4, FRAME, .1)
    for i, x in enumerate((-25.5, -20.4, -15.3, -10.2)):
        m.box(x, -30, 70, 3.4, 2.6, .9, FRAME, top=GREEN, bottom=False)
        m.tree(x, -30, 70.9, 4.5+(i % 2)*.9)
    m.box(-17.5, -18, 70, 11, 7, 2.6, FRAME, top=ROOF, bottom=False)


def build(m):
    forecourt(m)
    block(m)
    crown(m)
    wing(m)
