"""Ribbon-windowed office block stepping back from Livingston and Smith Streets.

Local +X follows Livingston Street toward Smith Street, +Y runs into the block.
"""
from math import hypot
from zlib import crc32
from art import brick, edges, glass, metal, warm, window

PLACE = dict(name="141 Livingston Street", at=[-73.98815, 40.6908429], angle=-26.75,
             group="tower", order=150, detail=84, view=[2, -2, 30, 18.35, 58, -14],
             anchor=[3, 3, 68.5], replace=[[0, 0, 9, 9]])

# Fifteen storeys. The two surveyed roofs both land on this floor grid.
BASE, STOREY, SPANDREL, PANE = 4.8, 3.48, 1.5, 1.98
TERRACE, ROOF, CROWN = 37.6, 55.0, 67.7

LOW = [(-18.8, -13.9), (25.74, -13.9), (22.95, 3.05), (21.56, 3.05),
       (21.56, 8.42), (-7.7, 8.42), (-7.7, 24.05), (-18.8, 24.05)]
HIGH = [(-18.8, -8.4), (19.3, -8.4), (18.38, 3.05), (17.95, 8.42),
        (-7.7, 8.42), (-7.7, 24.05), (-18.8, 24.05)]

CHARCOAL = metal("56545b")
GOLD = metal("c79d52")
SILVER = "8f9a9d"
WHITE = brick("d5d5cf")
GREY = brick("b6b7b5")
STEEL = "d8dad5"
DARK = glass("506d80")
BLIND = glass("9eb0b1")
SASH = glass("59686a")
ROOMS = (window("93a4a2"), window("8799a0"))


def pick(*key):
    return crc32("/".join(map(str, key)).encode()) % 1000


def sill(k):
    return BASE + k*STOREY + SPANDREL


def ribbon(m, w, first, last, start, top, bays, name):
    """Each face owns its strip of wall, so nothing lies behind the glass."""
    count = sum(bays)
    pane = w.length/count
    z = start
    for k in range(first, last):
        y = sill(k)
        w.panel(w.length/2, z, w.length, y-z, CHARCOAL, 0)
        z = y+PANE
        i = 0
        while i < count:
            n = min(count-i, 2+pick(name, k, i, "n") % 3)
            r = pick(name, k, i, "use")
            paint = ROOMS[r % 2] if r < 85 else BLIND if r < 370 else DARK
            w.panel((i+n/2)*pane, y, n*pane, PANE, paint, 0)
            i += n
        if m.detail:
            for i in range(count+1):
                w.panel(min(max(i*pane, .05), w.length-.05), y, .1, PANE, SILVER, .05)
    w.panel(w.length/2, z, w.length, top-z, CHARCOAL, 0)
    at = 0
    for n in bays[:-1]:
        at += n
        if m.detail:
            w.box(at*pane, start, .2, .24, top-start+.12, GOLD, .12)
        else:
            w.panel(at*pane, start, .24, top-start, GOLD, .1)


def blank(w, z, top, paint):
    w.panel(w.length/2, z, w.length, top-z, paint, 0)


def sashes(m, w, floors, places, width, name):
    """Broad steel windows on the brick party walls."""
    for k in floors:
        y = sill(k)-.15
        for i, s in enumerate(places):
            paint = window("7c8a88") if pick(name, k, i) < 60 else SASH
            w.panel(s, y, width, 1.9, paint, .07)
            if m.detail:
                w.box(s, y-.14, width+.2, .22, .14, "b9b9b2", .1)
                for j in range(1, 6):
                    w.panel(s-width/2+j*width/6, y, .07, 1.9, "8f9792", .11)
                w.panel(s, y+.92, width, .07, "8f9792", .12)


def inset(ring, d):
    """Parallel inner outline of a counterclockwise footprint."""
    lines = []
    for (x, y), (u, v) in edges(ring):
        n = hypot(u-x, v-y)
        a, b = (y-v)/n, (u-x)/n
        lines.append((a, b, a*x+b*y+d))
    out = []
    for (a, b, c), (p, q, r) in zip(lines[-1:]+lines[:-1], lines):
        t = a*q-b*p
        out.append(((c*q-b*r)/t, (a*r-c*p)/t))
    return out


def deck(m, ring, top, paint):
    inner = inset(ring, .34)
    m.cap(ring, top, "b7b9b5", [inner[::-1]])
    m.sides(inner[::-1], top-.75, inner[::-1], top, "8f918e")
    m.cap(inner, top-.75, paint)


def street(m):
    """Glazed ground floor tucked beneath the projecting office block."""
    south, east = m.wall(LOW[0], LOW[1]), m.wall(LOW[1], LOW[2])
    ring = [(-18.8, -12.5), (24.0, -12.5), (21.56, 2.3), (21.56, 8.42)]
    m.quad((*LOW[0], 4.05), (*ring[0], 4.05), (*ring[1], 4.05), (*LOW[1], 4.05), "c3c2ba")
    m.quad((*LOW[1], 4.05), (*ring[1], 4.05), (*ring[2], 4.05), (*LOW[2], 4.05), "c3c2ba")
    m.quad((*LOW[2], 4.05), (*ring[2], 4.05), (21.56, 3.05, 4.05), (*LOW[2], 4.05), "c3c2ba")
    for w in (south, east):
        w.panel(w.length/2, 4.05, w.length, .75, metal("a9aca9"), 0)
        w.panel(w.length/2, 4.74, w.length, .17, GOLD, .1)

    w = m.wall(ring[0], ring[1])
    blank(w, -2, 4.05, "6a625d")
    step = w.length/8
    for i in range(8):
        s = (i+.5)*step
        if i == 0:                      # vehicle way beside the party wall
            w.panel(s, -.3, step-.9, 3.9, "2d3135", .06)
            continue
        paint = warm("6b7c80") if i in (3, 6, 7) else glass("48606b")
        w.panel(s, .25, step-.8, 3.55, paint, .06)
        if m.detail:
            for j in range(4):
                w.panel(s+(j/3-.5)*(step-.9), .25, .09, 3.55, SILVER, .1)
            w.panel(s, 2.75, step-.8, .09, SILVER, .11)
    for i in range(9):                  # stone piers
        w.box(min(max(i*step, .4), w.length-.4), -2, .75, .5, 6.05, "806f66", .2)

    w = m.wall(ring[1], ring[2])
    blank(w, -2, 4.05, GREY)
    w.panel(3.9, 0, 6.6, 3.8, warm("738488"), .06)
    if m.detail:
        for j in range(7):
            w.panel(.65+j*6.5/6, 0, .1, 3.8, SILVER, .1)
        w.panel(3.9, 2.45, 6.6, .13, SILVER, .11)
    blank(m.wall(ring[2], (21.56, 3.05)), -2, 4.05, GREY)
    m.light(23.6, -9, 3.6, 5, "ffd09a")
    m.light(8, -13.2, 3.6, 5, "ffd09a")


def tower_unit(m, x, y, z, w, d, h, fans=1):
    """Louvred cooling tower with its fan rings."""
    m.box(x, y, z, w, d, h, metal("9aa8ad"), bottom=False)
    if m.detail:
        for j in range(1, 4):
            m.box(x, y, z+h*j/4, w+.1, d+.1, .1, "77868c", bottom=False)
        for i in range(fans):
            v = y+d*((i+.5)/fans-.5)
            r = min(w, d/fans)*.4
            m.column(x, v, z+h, r, .32, "6b777b", 14, cap="38444a")
            m.box(x, v, z+h+.32, r*2, .15, .08, STEEL)
            m.box(x, v, z+h+.32, .15, r*2, .08, STEEL)


def plant(m):
    """Tall open-topped screen. Slats face the street; the other sides are solid."""
    west, east, south = -11.8, 18.79, -2.0
    north = 17.95
    m.prism([(west, south), (west+.45, south), (west+.45, 7.97), (north-.42, 7.97),
             (east-.45, south), (east, south), (north, 8.42), (west, 8.42)],
            ROOF, CROWN, GREY, "c9cbc7")
    # Only the free-standing end reaches the sunken roof deck.
    blank(m.wall((west, 8.08), (west, south)), ROOF-.75, ROOF, GREY)
    blank(m.wall((west, south), (west+.45, south)), ROOF-.75, ROOF, GREY)
    n = 13
    step = (east-west-.9)/n
    for i in range(n):
        x = west+.45+(i+.5)*step
        m.box(x, south+.22, ROOF-.75, step*.64, .44, CROWN-ROOF+.75, "777b7c", bottom=False)
    floor = 59.0
    m.cap([(west+.45, south+.44), (east-.45, south+.44), (north-.42, 7.97), (west+.45, 7.97)],
          floor, "5f6365")
    m.quad((west+.45, south+.5, ROOF-.75), (east-.45, south+.5, ROOF-.75),
           (east-.45, south+.5, floor), (west+.45, south+.5, floor), "4a4e51")
    tower_unit(m, 6.82, 2.82, floor, 2.5, 5.5, 4.6, 2)
    tower_unit(m, 11.03, 2.85, floor, 2.5, 5.5, 4.6, 2)
    m.column(-1.2, 2.9, floor+1.1, 2.25, 4.1, "8d6b4c", 18 if m.detail else 10, cap=False)
    m.column(-1.2, 2.9, floor+5.2, 2.42, 1.15, "c9a277", 18 if m.detail else 10, upper=0)
    m.box(-8.6, 4.8, floor, 3.4, 4.0, 3.2, "a7aaa6", bottom=False)
    if m.detail:
        for z in (.4, 1.5, 2.6, 3.6):
            m.column(-1.2, 2.9, floor+1.1+z, 2.29, .07, "5b4b40", 18, cap=False)
        for x, y in ((-2.6, 1.5), (.2, 1.5), (-2.6, 4.3), (.2, 4.3)):
            m.box(x, y, floor, .22, .22, 1.1, "555b5e", top=False, bottom=False)
        z = CROWN-.45
        for a, b in (((-4.4, south+.2), (-4.4, 8)), ((3.7, south+.2), (3.7, 8)),
                     ((8.9, south+.2), (8.9, 8)), ((14.3, south+.2), (14.3, 8)),
                     ((-11.4, 7.5), (-4.4, -1.7)), ((14.3, 7.6), (18.2, -1.7))):
            m.beam((*a, z), (*b, z), .13, STEEL, 4)


def rooftop(m):
    z = ROOF-.75
    tower_unit(m, 2.19, -4.49, z, 2.3, 1.36, 1.7)
    tower_unit(m, -9.88, 15.45, z, 3.3, 2.0, 2.2)
    m.box(-9.2, 10.2, z, 2.6, 2.7, 3.0, "c5c6c0", bottom=False)
    m.box(-10.2, 20.6, z, 2.8, 2.2, 1.7, "d3d4ce", bottom=False)
    m.box(-14.6, 21.2, z, 1.7, 2.2, 1.5, "8d999d", bottom=False)
    m.box(20.0, 5.2, TERRACE-.75, 1.5, 1.4, 1.2, "c9cac4", bottom=False)
    if not m.detail:
        return
    m.rail([(17.3, -5.9, z+.45), (-15.2, -5.9, z+.45), (-15.2, 19, z+.45)], .16, STEEL, 5)
    for x, y in [(x, -7.7) for x in (-17.6, -16.4, -15.2, 15.6, 16.8, 18.0)] + [(17.9, -6.2)]:
        m.beam((x, y, z), (x, y, z+3.0), .06, STEEL, 4)
        m.box(x, y-.15, z+1.55, .32, .2, 1.45, "e2e2dc")


def build(m):
    street(m)
    low, high = m.walls(LOW), m.walls(HIGH)
    ribbon(m, low[0], 0, 9, BASE, TERRACE, [5]*6+[2], "south")
    ribbon(m, low[1], 0, 9, BASE, TERRACE, [2, 4, 4, 2], "east")
    ribbon(m, high[0], 9, 14, TERRACE-.75, ROOF, [5]*5+[2], "south")
    ribbon(m, high[1], 9, 14, TERRACE-.75, ROOF, [2, 4, 2], "east")

    # Service core and party walls.
    blank(low[2], 4.05, TERRACE, GREY)
    blank(low[3], -2, TERRACE, GREY)
    blank(high[2], TERRACE-.75, ROOF, GREY)
    for i in (4, 5, 6, 7):
        blank(low[i], -2, TERRACE, GREY if i == 4 else WHITE)
    for i in (3, 4, 5, 6):
        blank(high[i], TERRACE, ROOF, GREY if i == 3 else WHITE)
    for k in range(9):
        low[3].panel(1.95, sill(k)+.35, 2.7, .85, SASH, .07)
        if m.detail:
            low[3].box(1.95, sill(k)+1.2, 2.9, .16, .13, "8c8e8d", .08)
    west = low[7]                       # runs north to south
    sashes(m, west, range(6, 9), [west.length-4.4-6.5*i for i in range(5)], 5.0, "west")
    west = high[6]
    sashes(m, west, range(9, 14), [west.length-4.4-6.3*i for i in range(5)], 5.0, "west")
    sashes(m, low[5], range(1, 9), [4.0, 11.2], 4.2, "wing")
    sashes(m, high[4], range(9, 14), [4.0, 11.2], 4.2, "wing")

    deck(m, LOW, TERRACE, "a0a29d")
    deck(m, HIGH, ROOF, "918d86")
    plant(m)
    rooftop(m)

    if m.detail:
        for w, k, s in ((low[0], 2, 27.1), (low[1], 3, 10.7), (low[1], 5, 9.3), (high[1], 11, 7.8)):
            w.box(s, sill(k)+.05, .8, .7, .55, "b7b8b1", .35)
        for w, s in ((low[0], 38.4), (low[1], 4.3)):       # raking flagpoles
            m.beam(w.pt(s, 5.6, .1), w.pt(s, 9.2, 4.2), .07, STEEL, 5)
