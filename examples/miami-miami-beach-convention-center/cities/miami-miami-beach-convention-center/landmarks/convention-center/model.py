"""Miami Beach Convention Center, as rebuilt in 2015-2018.

Local axes follow the exhibition hall, 1.58 degrees counterclockwise of true
north. West is Convention Center Drive, east is Washington Avenue. Levels and
extents follow the 2024 federal lidar. Each white fin is a separate plate up
close. From afar one broader plate stands for two.
"""
from math import cos, hypot, pi, sin

from art import clear_glass, glass, metal, rectangle, warm, washed

# Wall lines at the fins, counterclockwise from the southwest corner.
WEST = [(-136.3, -200.5), (-131.8, -128), (-128.7, -80), (-127.2, -60), (-125.5, -32),
        (-127.1, 0), (-130, 35), (-133.8, 90), (-136.5, 142)]
APEX = (3, 203.5)
NORTHEAST = (127.5, 160)
SOUTHEAST = (127.5, -206.5)
OUTLINE = [WEST[0], (59.5, -195.6), (62.5, -206.5), SOUTHEAST, NORTHEAST, APEX] + WEST[:0:-1]
TERRACE = [(83, 175), (127.5, 160), (127.5, 197), (81, 177.8)]
FORECOURT = [(5, 203.2), (38, 192), (38, 206), (24, 212.6)]
STAIR = [(38, 191.8), (57, 185.2), (57, 195), (38, 206)]

PLACE = dict(
    name="Miami Beach Convention Center",
    at=[-80.1334806, 25.7951729],
    angle=1.58,
    group="attraction",
    view=[-14, -6, 6, 16.75, 56, 52],
    replace=[OUTLINE],
    lot=dict(
        ground=[(-137.6, -201.8), (60.5, -196.9), (61.7, -207.8), (128.6, -207.8), (128.6, 160.8),
                (3.1, 204.7), (-137.8, 143), (-135.1, 90),
                (-131.3, 35), (-128.4, 0), (-126.8, -32), (-128.5, -60), (-130, -80), (-133.1, -128)],
        surface="plaza"),
)

WHITE = washed("f4f3ee")
FIN = washed("fbfaf6")
STONE = "e3dfd6"
ROOF = "d9d2c6"
PALE = "ecebe5"
DECK = "c3c0b9"
PAINT = "e4e2da"
PLANT = metal("8f989b")
DARK = "4d5559"
GLASS = glass("2f5964")
LOBBY = glass("39656c")
ROOM = warm("4b7880")
CANOPY = clear_glass("a5cfc6")
FRAME = metal("cdd1cf")


def chance(*key):
    """A repeatable value from 0 to 1, the same at both levels of detail."""
    n = 2166136261
    for k in key:
        n = ((n ^ (int(k) & 0xffff)) * 16777619) & 0xffffffff
    n ^= n >> 15
    return (n * 2246822519 & 0xffffffff) / 2**32


def smooth(t):
    t = min(1, max(0, t))
    return t * t * (3 - 2 * t)


class Line:
    """A run of wall. s is the distance along it, out is away from the hall."""

    def __init__(self, points):
        self.points = points
        self.lengths = [hypot(c - a, d - b) for (a, b), (c, d) in zip(points, points[1:])]
        self.length = sum(self.lengths)

    def at(self, s, out=0):
        i = 0
        while i < len(self.lengths) - 1 and s > self.lengths[i]:
            s -= self.lengths[i]
            i += 1
        (a, b), (c, d) = self.points[i:i + 2]
        u, v = (c - a) / self.lengths[i], (d - b) / self.lengths[i]
        return a + u * s + v * out, b + v * s - u * out

    def panel(self, m, s0, s1, z0, z1, tint, out=0):
        a, b = self.at(s0, out), self.at(s1, out)
        t0, t1 = z1 if isinstance(z1, tuple) else (z1, z1)
        m.quad((*a, z0), (*b, z0), (*b, t1), (*a, t0), tint)

    def stops(self):
        total = [0]
        for length in self.lengths:
            total.append(total[-1] + length)
        return total


SOUTHSIDE = Line(OUTLINE[:4])
EAST = Line([SOUTHEAST, NORTHEAST])
NE = Line([NORTHEAST, APEX])
NW = Line([APEX, WEST[-1]])
WESTSIDE = Line(WEST[::-1])


def crest(line, s):
    """Top of the fins."""
    x, y = line.at(s)
    if line is EAST:
        return 16.4 + 7.7 * smooth((y - 74) / 34)
    if line is NE:
        return 24.1
    if line is NW:
        return 16.5 + 7.6 * smooth((x + 102) / 20)
    return 14.5 + 1.9 * smooth((y + 135) / 14)


def hem(line, s):
    """Bottom of the fins."""
    x, y = line.at(s)
    if line is EAST:
        return 4.6 + 9.6 * smooth((y - 70) / 80) + 4.2 * max(0, 1 - ((y + 33) / 30) ** 2)
    if line is NE:
        return 14.2 - .7 * sin(s * .11)
    if line is NW:
        return 5.2 + 8.6 * smooth(1 - s / 60)
    return 6.5


def canopy(line, s):
    """Reach of the entrance canopy, height at its lip and at the wall."""
    if line not in (EAST, WESTSIDE):
        return None
    y = line.at(s)[1]
    centre, half = (-32, 35) if line is WESTSIDE else (-33, 29)
    t = abs(y - centre) / half
    if t >= 1:
        return None
    k = cos(pi * t / 2)
    if line is WESTSIDE:
        return .9 + 8.9 * k ** .6, 7.1 + 3.6 * k, 9.2 + 3.5 * k
    return .7 + 3.9 * k ** .7, 5.6 + 4.4 * k, 6.1 + 5.3 * k


def depth(line, s, t):
    """The wave that runs through the outer edges, 0 at the hem, 1 at the crest."""
    k = 2 * pi * s
    wave = sin(k / 47 + 5.2 * t) + .55 * sin(k / 23 - 3.6 * t + 1)
    reach = 1.45 if line is WESTSIDE else 1.0
    ends = .6 + .4 * sin(pi * t)
    return reach * ends * (1 + .5 * wave)


def plate(m, line, s, nodes, skew):
    """An angled blade, given as height, depth and inner edge from the bottom up."""
    spots = []
    for z, d, back in nodes:
        a = line.at(s, back)
        b = line.at(min(line.length, max(0, s + skew * (d - back))), d)
        spots.append(((*a, z), (*b, z)))
    for lo, hi in zip(spots, spots[1:]):
        m.quad(lo[0], lo[1], hi[1], hi[0], FIN)
        m.quad(lo[1], lo[0], hi[0], hi[1], FIN)


def fins(m, line, spacing):
    # The spacing is wider on the quieter elevations. The total is close to 500.
    count = round(line.length / spacing)
    step = 1 if m.detail else 2
    rows = (0, .3, .66, 1) if m.detail and line is WESTSIDE else (0, .5, 1)
    for i in range(0, count, step):
        s = line.length * (i + .5 * step) / count
        top, low = crest(line, s), hem(line, s)
        hood = canopy(line, s)
        if hood:
            reach, lip, root = hood
            low = root + .1
        nodes = [(low + (top - low) * t, round(depth(line, s, t), 1), -.55) for t in rows]
        turn = -1 if line in (WESTSIDE, NW) else 1
        plate(m, line, s, nodes, turn * (.75 if m.detail else 1.3))
        if hood and reach > 1.6:
            # The west blades lie down over the canopy. The east side has slim ribs.
            w = .42 * line.length / count * step if line is WESTSIDE else .11 * step
            a, b = line.at(s - w, .1), line.at(s + w, .1)
            c, d = line.at(s + w, reach), line.at(s - w, reach)
            z0, z1 = root + .14, lip + .14
            m.quad((*a, z0), (*d, z1), (*c, z1), (*b, z0), PALE)
            m.quad((*a, z0), (*b, z0), (*c, z1), (*d, z1), PALE)


def hoods(m):
    """The two entrance canopies, translucent between their white ribs."""
    for line, y0, y1 in ((WESTSIDE, 3, -67), (EAST, -62, -4)):
        n = 20 if m.detail else 10
        spots = []
        for i in range(n + 1):
            y = y0 + (y1 - y0) * i / n
            s = min(range(int(line.length)), key=lambda q: abs(line.at(q)[1] - y))
            reach, lip, root = canopy(line, s) or ((.9, 7.1, 9.2) if line is WESTSIDE else (.7, 5.6, 6.1))
            spots.append(((*line.at(s, -.4), root), (*line.at(s, reach), lip)))
        for (a, b), (c, d) in zip(spots, spots[1:]):
            m.quad(b, d, c, a, CANOPY)
            m.quad(*[(x, y, z - .12) for x, y, z in (a, c, d, b)], CANOPY)
            m.beam(b, d, .17, FIN, 4 if m.detail else 3)


def walls(m):
    """Glass behind the fins, a stone base and the few occupied rooms."""
    back = -.75
    for line in (WESTSIDE, NW, NE, EAST):
        stops = line.stops()
        if line is EAST:
            stops = [0, 280, 288, 297, 306, 314, line.length]
        if line is NW:
            stops = [0, 95, 105, 113, line.length]
        for s0, s1 in zip(stops, stops[1:]):
            tops = tuple(crest(line, s) - .75 for s in (s0, s1))
            base = 0 if line is WESTSIDE else 4.2
            if line is NE:
                base = 0
            if base:
                line.panel(m, s0, s1, 0, base, STONE, back + .12)
            line.panel(m, s0, s1, base, tops, GLASS if base else LOBBY, back)
            # A coping gives the parapet a top and an inner face.
            a, b, c, d = (line.at(s, o) for s, o in ((s0, back), (s1, back), (s1, back - .4), (s0, back - .4)))
            t0, t1 = tops
            m.quad((*a, t0), (*b, t1), (*c, t1), (*d, t0), WHITE)
            deck = 13
            m.quad((*c, deck), (*d, deck), (*d, t0), (*c, t1), STONE)
        # Floor lines and mullions. The glazing bays are about 9 m between piers.
        for z in ((6.3, 10.6) if line is WESTSIDE else (7.0, 12, 17.5) if line is NE else (10.4,)):
            for s0, s1 in zip(stops, stops[1:]):
                line.panel(m, s0, s1, z, z + .32, FRAME, back + .1)
        piers = round(line.length / 9)
        for i in range(piers + 1):
            s = min(line.length - .4, max(.4, line.length * i / piers))
            if m.detail or i % 2 == 0:
                line.panel(m, s - .32, s + .32, 0, min(crest(line, s) - .9, 14 if line is not NE else 23),
                           FRAME, back + .16)
        if m.detail:
            for i in range(round(line.length / 3)):
                if i % 3:
                    s = 3 * i
                    line.panel(m, s - .05, s + .05, 0 if line in (WESTSIDE, NE) else 4.2,
                               6.3 if line in (WESTSIDE,) else 10.4, FRAME, back + .08)
        # Small lit rooms in a scattered pattern, shared by both versions.
        for i in range(round(line.length / 4.5) - 1):
            s = 4.5 * i + 2.4
            floors = ((.6, 4.9, .3), (7.2, 2.7, .1)) if line is WESTSIDE else \
                     ((.8, 4.6, .24), (8, 3.2, .12), (13, 3.2, .1)) if line is NE else ((6, 3, .13),)
            for j, (z, h, share) in enumerate(floors):
                if chance(i, j, len(line.points), line.length) < share:
                    line.panel(m, s - 1.25, s + 1.25, z, z + h, ROOM, back + .06)
    # Doors under the east canopy, with a blank panel where the name would go.
    line = EAST
    line.panel(m, 148, 199, .7, 4.0, LOBBY, back + .2)
    line.panel(m, 148, 199, 4.0, 5.1, FRAME, back + .22)
    for i in range(9):
        if chance(i, 77) < .4:
            line.panel(m, 150.4 + 5.6 * i, 153.4 + 5.6 * i, .9, 3.3, ROOM, back + .26)
    if m.detail:
        for i in range(18):
            line.panel(m, 148.1 + 2.98 * i, 148.45 + 2.98 * i, .7, 4, FRAME, back + .27)
    # The garage mouth beside the northeast terrace.
    NE.panel(m, 4, 16, 0, 4.1, DARK, back + .2)
    NE.panel(m, .5, 21, 4.1, 5.8, STONE, back + .2)


def south(m):
    """The service side has plain panels and a low parapet."""
    stops = SOUTHSIDE.stops()
    for i, (s0, s1) in enumerate(zip(stops, stops[1:])):
        top = 14.4 if i == 0 else 14
        SOUTHSIDE.panel(m, s0, s1, 0, top, STONE)
        a, b, c, d = (SOUTHSIDE.at(s, o) for s, o in ((s0, 0), (s1, 0), (s1, -.4), (s0, -.4)))
        m.quad(*[(*p, top) for p in (a, b, c, d)], WHITE)
        m.quad((*c, 13), (*d, 13), (*d, top), (*c, top), STONE)
    for i in range(7):
        s = 74 + 14 * i
        SOUTHSIDE.panel(m, s, s + 6.4, 0, 4.6, PLANT, .06)
    if m.detail:
        for i in range(1, 22):
            s = 9 * i
            SOUTHSIDE.panel(m, s - .06, s + .06, 0, 13.9, "c9c5bb", .04)
        SOUTHSIDE.panel(m, 0, stops[1], 7.2, 7.34, "c9c5bb", .05)


def pit(m, x0, y0, x1, y1, floor, top, tint=ROOF, side=STONE):
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.sides(ring[::-1], floor, ring[::-1], top, side)
    m.cap(ring, floor, tint)
    return ring[::-1]


def slab(m, x0, y0, x1, y1, z0, z1, tint, side=STONE):
    m.box((x0 + x1) / 2, (y0 + y1) / 2, z0, x1 - x0, y1 - y0, z1 - z0, side, top=tint, bottom=False)


def roofs(m):
    inset = [WESTSIDE.at(s, -1.1) for s in WESTSIDE.stops()]
    ring = [(-135, -199.6), (59, -195.9), (62.9, -206.1), (126.4, -206.1), (126.4, 159.2), (3, 202.3)] + inset
    ring = [p for p in ring if p != inset[-1]]
    holes = [pit(m, 103, 29, 117, 103, 11.1, 13.05, PALE), pit(m, 103, -154, 117, -88.5, 11.1, 13.05, PALE),
             pit(m, -16.7, -177.7, 56.5, -167, 11.3, 13.05, DECK), pit(m, -16.7, -186.2, 56.5, -178.6, 5.6, 13.05, "a9aaa1")]
    m.cap(ring, 13.05, DECK, holes)
    # Exhibition halls. The west hall has a low ridge, the east hall is flat.
    x0, x1, x2, y0, y1 = -72.2, -25, 24, -166.5, 107
    m.quad((x0, y0, 15.45), (x1, y0, 15.98), (x1, y1, 15.98), (x0, y1, 15.45), ROOF)
    m.quad((x1, y0, 15.98), (x2, y0, 15.5), (x2, y1, 15.5), (x1, y1, 15.98), ROOF)
    slab(m, 24, y0, 103, y1, 13, 15.3, ROOF)
    m.quad((x0, y1, 13), (x0, y0, 13), (x0, y0, 15.45), (x0, y1, 15.45), STONE)
    m.quad((x0, y0, 13), (x2, y0, 13), (x2, y0, 15.5), (x0, y0, 15.45), STONE)
    slab(m, -72.3, -112.6, 19.7, -50, 15, 16.8, ROOF)
    slab(m, -54, -39.5, 38, -32, 15, 16.25, PALE)
    slab(m, 102.9, -88.4, 126.3, 28.9, 13, 16.1, ROOF)
    slab(m, 104.5, -39, 125, -11, 16, 16.35, PALE)
    # Lower roofs along the south side, and the raked strip above the east lobby.
    slab(m, -58.4, -194.8, -16.8, -166.6, 13, 13.5, PALE)
    slab(m, -16.8, -194.6, 56.6, -186.3, 13, 13.5, PALE)
    slab(m, 56.6, -204.8, 117, -154.1, 13, 13.95, ROOF)
    for a, b in ((-205.9, -88.5), (29, 104)):
        m.quad((117, a, 13.2), (121.5, a, 14.9), (121.5, b, 14.9), (117, b, 13.2), PALE)
        m.quad((121.5, a, 14.9), (126.4, a, 15.3), (126.4, b, 15.3), (121.5, b, 14.9), PALE)
        if a > 0:
            continue
        m.quad((117, a, 13), (126.4, a, 13), (126.4, a, 15.3), (121.5, a, 14.9), WHITE)
    # The high parking deck and the ramp up to it.
    high = [(-73.5, 107), (126.4, 107), (126.4, 159.2), (3, 202.3), (-81.7, 165.2), (-81.7, 139), (-73.5, 139)]
    m.prism(high, 13, 22.6, STONE, DECK)
    slab(m, -73.4, 106.7, 126.4, 107.1, 15.3, 23.3, WHITE, WHITE)
    m.quad((-81.7, 57, 13.1), (-73.5, 57, 13.1), (-73.5, 139, 22.6), (-81.7, 139, 22.6), DECK)
    m.tri((-81.7, 139, 13), (-81.7, 57, 13), (-81.7, 139, 22.6), STONE)
    m.tri((-73.5, 57, 13), (-73.5, 139, 13), (-73.5, 139, 22.6), STONE)
    slab(m, -73.6, 57, -73.2, 107, 13, 19.4, WHITE)


def helix(m, x, y, z, top, start, sweep, inner_start, inner_sweep):
    """The pale lids over the two spiral ramps are cut circles with a notch."""
    n = 22 if m.detail else 12
    arc = [(x + 17 * cos(start + sweep * i / n), y + 17 * sin(start + sweep * i / n)) for i in range(n + 1)]
    k = 5 if m.detail else 3
    notch = [(x + 6 * cos(inner_start + inner_sweep * i / k), y + 6 * sin(inner_start + inner_sweep * i / k))
             for i in range(k + 1)]
    m.prism(arc + notch, z, top, WHITE, PALE)


def ballroom(m):
    m.box(-91.3, -157.3, 13, 38.4, 73.4, 12.95, WHITE, top=PALE, bottom=False)
    slab(m, -72.2, -194, -58.5, -164.3, 13, 25.95, PALE, WHITE)
    low = [(-125, -198), (-110.5, -198), (-110.5, -114), (-118.2, -114)]
    m.prism(low, 13, 24.7, WHITE, PALE)
    room = Line([low[3], low[0]])
    room.panel(m, .4, room.length - .4, 13.2, 23.3, GLASS, .06)
    for i in range(round(room.length / 4.6) - 1):
        for j in range(2):
            if chance(i, j, 501) < .17:
                room.panel(m, 4.6 * i + 1.2, 4.6 * i + 4, 13.7 + 4.8 * j, 17.4 + 4.8 * j, ROOM, .11)
    room.panel(m, 0, room.length, 18, 18.25, FRAME, .13)
    # A flat sunshade of white slats, on the same 1.5 m rhythm as the fins.
    count = 54 if m.detail else 27
    for i in range(count):
        s = room.length * (i + .5) / count
        a, b = room.at(s, 0), room.at(s, 4.6)
        w = .11 if m.detail else .2
        m.beam((*a, 23.6), (*b, 23.6), w * 1.3, FIN, 3)
        if m.detail:
            room.panel(m, s - .06, s + .06, 13.2, 23.3, FRAME, .1)
    m.beam((*room.at(0, 4.6), 23.7), (*room.at(room.length, 4.6), 23.7), .2, FIN, 4)
    for x, y, w, d in ((-91.3, -194.2, 38.4, .35), (-91.3, -120.4, 38.4, .35)):
        m.box(x, y, 25, w, d, 1.3, WHITE, bottom=False)


def plant(m):
    """Stair heads, chillers and the small vents seen on the hall roof."""
    m.prism(rectangle(82, 171, 8.2, 6.4, -.33), 22.5, 27.2, WHITE, PALE)
    slab(m, 76, 107.2, 87, 111.8, 22.5, 27, PALE, WHITE)
    slab(m, -81.6, 153.4, -74.4, 164, 22.5, 27, PALE, WHITE)
    m.quad((-81.6, 153.4, 27.02), (-74.4, 153.4, 27.02), (-74.4, 164, 28.3), (-81.6, 164, 28.3), PALE)
    m.sides([(-81.6, 153.4), (-74.4, 153.4), (-74.4, 164), (-81.6, 164)], 26.9,
            [(-81.6, 153.4), (-74.4, 153.4), (-74.4, 164), (-81.6, 164)], 27.02, WHITE)
    m.tri((-74.4, 153.4, 27), (-74.4, 164, 27), (-74.4, 164, 28.3), WHITE)
    m.tri((-81.6, 164, 27), (-81.6, 153.4, 27), (-81.6, 164, 28.3), WHITE)
    m.quad((-74.4, 164, 27), (-81.6, 164, 27), (-81.6, 164, 28.3), (-74.4, 164, 28.3), WHITE)
    slab(m, -125.6, 94.6, -111.8, 103.3, 13, 16.7, PALE, WHITE)
    slab(m, -129, -97.4, -120.6, -90.4, 13, 19.2, PALE, WHITE)
    slab(m, -77.8, -32.4, -73, -24.8, 13, 18.4, PALE, WHITE)
    for x in (-3.4, 11.4, 24.6, 37.4, 49.6):
        slab(m, x - 3.9, -175.2, x + 3.9, -169.6, 12.2, 19.2, PLANT, PLANT)
        if m.detail:
            for dx in (-1.9, 1.9):
                for dy in (-1.35, 1.35):
                    m.column(x + dx, -172.4 + dy, 19.2, 1.05, .3, DARK, 6)
    for x0, y0, x1, y1 in ((-16.9, -178.6, 56.8, -178), (-16.9, -167, 56.8, -166.6)):
        slab(m, x0, y0, x1, y1, 13, 15.2, WHITE)
    for x in (-7.5, 2.4, 10.4, 18.6, 38.6, 48.4):
        slab(m, x - .35, -186, x + .35, -178.7, 12.2, 12.9, WHITE)
    for i in range(4):
        slab(m, -25.4, -190.2 + 5.2 * i, -21.8, -186.8 + 5.2 * i, 13.4, 15.9, PLANT, PLANT)
    if not m.detail:
        return
    for x in (-64, -28, 28, 64, 96):
        for y in (-140, -100, -66, -20, 16, 52, 88):
            if chance(x + 200, y + 200) < .72:
                z = 16.75 if x < 20 and -112 < y < -50 else 15.2 if x > 24 else 15.5
                m.box(x, y, z, 1.5, 1.9, 1.05, PLANT, bottom=False)
    # Roof joints and the marked aisles of both parking decks.
    for y in (-128, -4, 52):
        m.box(63, y, 15.3, 78, .22, .06, "bdb6aa", bottom=False)
    for y in (-206 + 40, 0):
        m.box(24, y / 2 + 24, 15.5, .3, 130, .08, "bdb6aa", bottom=False)
    for i in range(12):
        y = 48 - 13 * i
        m.box(-100, y, 13.05, 38, .16, .04, PAINT, bottom=False)
        for j in range(7):
            m.quad(*[(-118.7 + 6.2 * j + a, y + b, 13.1) for a, b in ((0, -5), (.14, -5), (.14, 5), (0, 5))], PAINT)
    for i in range(4):
        y = 118 + 14 * i
        for j in range(22):
            x = -66 + 6.2 * j
            if abs(x - 6) > 6 and y + 5 < 199 - abs(x - 3) * .44:
                m.quad(*[(x + a, y + b, 22.64) for a, b in ((0, -5), (.14, -5), (.14, 5), (0, 5))], PAINT)
    for i in range(24):
        m.quad(*[(5 + a, 110 + 3.6 * i + b, 22.65) for a, b in ((0, 0), (2.6, 0), (2.6, 1.3), (0, 1.3))], PAINT)


def terraces(m):
    """Raised decks at the two north corners, on round white columns."""
    for ring in (TERRACE, FORECOURT):
        m.prism(ring, 5.9, 7, GLASS, PALE, bottom=True)
    m.cap([(38, 191.8), (57, 185.2), (57, 195), (38, 206)], .12, PALE)
    steps = 12 if m.detail else 5
    for i in range(steps):
        a, b = i / steps, (i + 1) / steps
        x0, x1 = 38 + 19 * a, 38 + 19 * b
        ring = [(x0, 191.8 - 6.6 * a), (x1, 191.8 - 6.6 * b), (x1, 206 - 11 * b), (x0, 206 - 11 * a)]
        m.prism(ring, .1, 7 * (1 - a) - .3, STONE)
    for x, y in ((92, 180.4), (103.5, 185.1), (115, 189.9), (125.3, 194), (125.3, 182), (125.3, 170), (112, 176)):
        m.column(x, y, 0, .75, 5.9, WHITE, 12 if m.detail else 6, cap=False)
    m.column(24, 210.4, 0, .75, 5.9, WHITE, 12 if m.detail else 6, cap=False)
    if m.detail:
        for a, b in ((TERRACE[1], TERRACE[2]), (TERRACE[2], TERRACE[3]), (FORECOURT[2], FORECOURT[3]), (FORECOURT[3], FORECOURT[0])):
            for z in (7.55, 8.1):
                m.beam((*a, z), (*b, z), .04, FRAME, 3)
            n = round(hypot(b[0] - a[0], b[1] - a[1]) / 3)
            for i in range(n + 1):
                x, y = a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n
                m.beam((x, y, 7), (x, y, 8.1), .05, FRAME, 3)
    for x, y in ((98, 176), (116, 180)):
        m.light(x, y, 1.2, 5, "ffd6a0")


def build(m):
    walls(m)
    south(m)
    roofs(m)
    helix(m, -110.5, 122, 13, 16.6, pi * .18, pi * 1.31, pi * 1.5, -pi * .5)
    helix(m, 100.5, 134.5, 22.5, 25.8, -pi * .87, pi * 1.47, pi * .8, pi * .35)
    ballroom(m)
    plant(m)
    terraces(m)
    hoods(m)
    fins(m, WESTSIDE, 1.5)
    fins(m, NW, 3)
    fins(m, NE, 3)
    fins(m, EAST, 2)
    for y in (-52, -32, -12):
        m.light(-129.5, y, 1.2, 6, "ffdcb0")
    for y in (-46, -33, -20):
        m.light(129.2, y, 1.2, 5, "ffdcb0")
