"""Bahen Centre for Information Technology, 40 St George Street, Toronto.

Wall lines follow building 699 in the City's 2026 massing file, turned onto the
building's own axes. +X faces St George Street and +Y faces Russell Street. The
older Koffler building in the southeast corner is a neighbour, not part of this.
Only the 38.2 m peak is recorded. Other levels are estimated from storeys.
"""
from math import cos, pi, radians, sin

from art import (ashlar, brick, clear_glass, glass, metal, shingle, warm)

OUTLINE = [[-61.2, -31.2], [-34.9, -31.2], [-34, -35.4], [-30.4, -39.6], [-25.2, -41.1], [-19.2, -40.2],
           [-18.5, -34.9], [-9.9, -34.9], [-9.9, -13.5], [-18.4, -13.5], [-18.4, -1.7], [33.6, -1.7],
           [33.6, 4.4], [32.3, 4.5], [32.3, 42.8], [22.3, 42.8], [22.3, 42.3], [7.4, 42.3], [7.4, 49.8],
           [14.5, 49.8], [14.5, 52], [25.2, 52], [25.2, 71.1], [2.2, 71.1], [2.2, 28.7], [-61.1, 27.6]]

PLACE = dict(
    name="Bahen Centre for Information Technology",
    at=[-79.39722, 43.65958],
    angle=16.31,
    group="attraction",
    view=[-4, 18, 12, 17.9, 57, 222],
    anchor=[-10, 15, 39],
    detail=75,
    replace=[OUTLINE],
    lot=dict(ground=[[-62.2, -32.2], [-36, -32.2], [-36, -42.2], [-17.5, -42.2], [-17.5, -36], [-8.9, -36],
                     [-8.9, -12.5], [-17.4, -12.5], [-17.4, -2.8], [36.6, -2.8], [36.6, 5.4], [33.4, 5.4],
                     [33.4, 44], [26.4, 44], [26.4, 72.4], [1.2, 72.4], [1.2, 29.8], [-62.2, 28.8]],
             surface="plaza"),
)

CREAM = brick("d9d0bd")
STONE = ashlar("cbc5b7")
FRAME = "c3beb1"
COPING = "e6e1d6"
ROOF = "85888a"
WELL = "746f69"
PANE = glass("3e525a")
BAND = glass("2f3d44")
LAMP = warm("4a5c62")
AQUA = clear_glass("9fcfca")
SKY = glass("86aeb0")
LOUVRE = metal("8fb0ab")
RIB = metal("b9c4c4")
GRANITE = "3c3d40"
STEEL = metal("9ba0a1")
FAN = "4b4f52"
SOLAR = metal("2b3850")
HOUSE = brick("c4ab7f")
RED = brick("a4553d")
SLATE = shingle("44474d")
WHITE = "e9e5da"

BAR, CORE, PEAK = 34.6, 36.2, 38.2     # Peak from the record, others by storey
LINK, NORTH, STREET = 21.6, 20.6, 14.0


def lit(*key):
    """The same scattered rooms at both levels of detail."""
    n = 17
    for k in key:
        n = (n * 31 + k * 57 + 11) % 1009
    return n % 100 < 27


def rect(a, b, c, d):
    return [(a, b), (c, b), (c, d), (a, d)]


def inset(ring, t):
    """Shrink a right-angled, counterclockwise outline."""
    out = []
    for i, p in enumerate(ring):
        x, y = p
        for a, b in ((ring[i - 1], p), (p, ring[(i + 1) % len(ring)])):
            dx, dy = b[0] - a[0], b[1] - a[1]
            k = t / (abs(dx) + abs(dy))
            x, y = x - dy * k, y + dx * k
        out.append((x, y))
    return out


def mass(m, ring, z, top, tint=CREAM, roof=ROOF, lip=.9, t=.45):
    """A block with a flat roof behind its parapet."""
    inner = inset(ring, t)
    m.prism(ring, z, top, tint, cap=False)
    m.cap(inner, top - lip, roof)
    n = len(ring)
    for i in range(n):
        j = (i + 1) % n
        a, b, c, d = ring[i], ring[j], inner[j], inner[i]
        m.quad((*a, top), (*b, top), (*c, top), (*d, top), COPING)
        if m.detail:
            m.quad((*c, top - lip), (*d, top - lip), (*d, top), (*c, top), COPING)


def east(m, x, a, b): return m.wall((x, a), (x, b))
def west(m, x, a, b): return m.wall((x, b), (x, a))
def south(m, y, a, b): return m.wall((a, y), (b, y))
def north(m, y, a, b): return m.wall((b, y), (a, y))


def grid(m, w, z, floors, rise, bays, seed, shade=True, halves=2):
    """Precast frame with glazed bays and glass sunshades."""
    L, H, b = w.length, floors * rise, w.length / bays
    w.panel(L / 2, z, L, H, PANE, .05)
    for f in range(floors):
        for i in range(bays):
            if lit(seed, f, i):
                w.panel((i + .5) * b, z + f * rise + .6, b - .5, rise - .95, LAMP, .09)
            if m.detail:
                for k in range(1, halves):
                    w.panel((i + k / halves) * b, z + f * rise + .5, .09, rise - .5, RIB, .12)
        if m.detail and shade:
            for k in range(2):
                w.panel(L / 2, z + f * rise + 2.0 + k * .62, L, .2, LOUVRE, .3)
    if m.detail:
        for f in range(floors + 1):
            w.box(L / 2, z + f * rise - .05, L, .75, .5, FRAME, .15)
        for i in range(bays + 1):
            w.panel(min(L - .17, max(.17, i * b)), z, .34, H, FRAME, .5)
            for side in (-.17, .17):
                s = min(L - .17, max(.17, i * b)) + side
                p = [w.pt(s, z, .05), w.pt(s, z, .5), w.pt(s, z + H, .5), w.pt(s, z + H, .05)]
                m.quad(*(p if side > 0 else p[::-1]), FRAME)
    else:
        for f in range(floors + 1):
            w.panel(L / 2, z + f * rise - .05, L, .5, FRAME, .13)
        for i in range(bays + 1):
            w.panel(min(L - .17, max(.17, i * b)), z, .34, H, FRAME, .16)


def opening(m, w, s, z, width, h, on=False, out=.05):
    w.panel(s, z, width, h, LAMP if on else PANE, out)
    if m.detail:
        w.panel(s, z - .14, width + .16, .14, STONE, out + .03)


def bar(m):
    ring = [(-61.2, 3.9), (-57.7, 3.9), (-57.7, 7.2), (-7.4, 7.2), (-7.4, 4.4), (22.3, 4.4), (22.3, 26.5), (-61.2, 26.5)]
    mass(m, ring, 0, BAR)
    # Seven projecting bays between slender recesses on the north side.
    bays = [(-57.8, -51.4), (-48.8, -42.4), (-39.8, -33.4), (-30.8, -24.4), (-21.8, -15.5), (-12.9, -6.5), (-3.9, 2.1)]
    for i, (a, b) in enumerate(bays):
        m.prism(rect(a, 26.5, b, 27.6), 4.6, 30, CREAM, bottom=True)
        w = north(m, 27.6, a, b)
        r = north(m, 26.5, a - 2.6, a)
        for f in range(6):
            z = 5.4 + f * 4.1
            w.panel(3.2 if i < 6 else 3, z + 2.65, 5.7, .72, LAMP if lit(3, f, i) else PANE, .05)
            opening(m, r, 1.3, z + .5, 1.8, 2.1, lit(4, f, i))
            if m.detail:
                w.panel(3.2 if i < 6 else 3, z + 2.65, .3, .72, STONE, .09)
                w.box(6.0, z + 2.3, .5, .9, 1.3, STONE, .3)
        if m.detail and i < 6:
            m.column(b + .6, 27, 0, .4, 4.6, STONE, 8, cap=False)
    w = north(m, 26.5, -61.2, 2.1)
    w.panel(w.length / 2, 30.7, w.length - .6, 2.4, BAND, .06)
    w.panel(w.length / 2, .3, w.length - 1, 3.8, BAND, .05)
    m.box(-29.6, 27.1, 33.3, 63.3, 1.3, .5, STONE)
    # St George end, seen above the lower wing.
    grid(m, east(m, 22.3, 4.6, 20.2), 14.2, 4, 4.1, 5, 21)
    # Lift core with slot windows and a notch below the parapet.
    mass(m, rect(7.8, 24, 16, 28.7), LINK - 1, CORE)
    w = north(m, 28.7, 7.8, 16)
    w.panel(3.5, 31.2, 4.6, 2.6, BAND, .05)
    for f in range(2):
        opening(m, w, 3.4, 23.7 + 3.5 * f, 4.2, .75, lit(5, f))
        opening(m, w, 7, 23.4 + 3.5 * f, 1.1, 2.4, lit(6, f))
    # Clerestory looking over the atrium roof.
    grid(m, south(m, 4.4, -5.6, 13.2), 18.6, 3, 4.1, 5, 23)
    w = west(m, -61.2, 3.9, 26.5)
    for f in range(7):
        opening(m, w, 5.6, 3.2 + f * 4.1, 6.2, .8, lit(7, f))
        opening(m, w, 13.2, 2.6 + f * 4.1, 1.9, 2.1, lit(8, f))
        opening(m, w, 19, 2.6 + f * 4.1, 1.9, 2.1, lit(9, f))
    solar(m)
    for x, y, a, b, h in ((-53.5, 21.5, 2.4, 6, 1.6), (-46.5, 14.3, 3, 3, 1.3), (-38.5, 11, 2.2, 2.6, 1.4),
                          (-59.2, 9, 1.8, 2.8, 1.3), (6.5, 23.5, 2, 1.8, 1.2)):
        m.box(x, y, BAR - .9, a, b, h, STEEL, bottom=False)


def solar(m):
    """Tilted rows, with the breaks around vents seen from overhead."""
    z = BAR - .75
    rows = [(9.2, [(-55, -49), (-46, -28), (-25, -8), (-4, 6), (9, 21)]),
            (11.6, [(-56, -51), (-34, -8), (-4, 1), (9, 21)]),
            (14.0, [(-59, -56), (-36, -8), (-4, 2), (11, 21)]),
            (16.4, [(-59.5, -55), (-34, -13), (-3, 5), (13, 21)]),
            (18.8, [(-59.5, -57), (-50, -18), (-14, -7), (-3, 6), (8, 21)]),
            (21.2, [(-59.5, -56), (-50, -7), (-3, 21)]),
            (23.6, [(-50, -42), (-38, -28), (-24, -16), (-12, -6), (13, 21)])]
    for y, runs in rows:
        for a, b in runs:
            m.quad((a, y - .85, z), (b, y - .85, z), (b, y + .85, z + .42), (a, y + .85, z + .42), SOLAR)
            if m.detail:
                m.quad((b, y + .85, z - .1), (a, y + .85, z - .1), (a, y + .85, z + .42), (b, y + .85, z + .42), STEEL)
                n = round((b - a) / 3)
                for i in range(1, n):
                    x = a + (b - a) * i / n
                    m.quad((x - .05, y - .85, z + .03), (x + .05, y - .85, z + .03),
                           (x + .05, y + .85, z + .45), (x - .05, y + .85, z + .45), "8d99a8")


def links(m):
    """Mid-rise ranges between the bar and the Russell Street block."""
    mass(m, rect(2.2, 26.4, 22.3, 42.3), 0, LINK)
    grid(m, east(m, 22.3, 27, 42.2), 14.2, 2, 3.5, 5, 31)
    grid(m, north(m, 42.3, 9.7, 22.2), 4.6, 4, 4.0, 4, 32)
    north(m, 42.3, 9.7, 22.2).panel(6.2, .2, 11.4, 3.8, BAND, .05)
    mass(m, rect(2.2, 42.2, 7.4, 60.6), 0, NORTH)
    grid(m, east(m, 7.4, 42.7, 49.7), 4.6, 4, 3.9, 2, 33)
    w = east(m, 7.4, 50, 60.4)
    w.panel(w.length / 2, 13.2, w.length, 6.2, SKY, .05)
    for i in range(6):
        w.panel(.1 + (w.length - .2) * i / 5, 13.2, .14, 6.2, RIB, .08)
    w.panel(w.length / 2, 16.2, w.length, .16, RIB, .09)
    w = west(m, 2.2, 28.8, 60)
    for f in range(5):
        for i in range(5):
            opening(m, w, 3.6 + i * 6, 2.4 + f * 3.9, 4.2, 1.0, lit(34, f, i))
    m.box(12, 34, LINK - .9, 2.2, 1.4, .7, STEEL)


def street(m):
    """Low St George wing. A blank brick upper wall over a glazed ground floor."""
    mass(m, rect(22.3, 4.5, 32.2, 42.8), 4.8, STREET)
    m.quad((22.3, 42.8, 4.8), (32.2, 42.8, 4.8), (32.2, 4.5, 4.8), (22.3, 4.5, 4.8), FRAME)
    m.prism(rect(22.3, 5.3, 30.6, 41.7), 0, 4.8, PANE, cap=False)
    w = east(m, 30.6, 5.3, 41.7)
    for i in range(18):
        if lit(41, i):
            w.panel(2.02 * (i + .5), .5, 1.8, 3.6, LAMP, .04)
        if m.detail:
            w.panel(2.02 * i + .1, 0, .12, 4.8, RIB, .08)
    for y in (4.9, 10.9, 16.9, 23, 29, 35, 41.1):
        m.column(31.45, y, 0, .42, 4.8, GRANITE, 10 if m.detail else 5, cap=False)
    w = east(m, 32.2, 4.5, 42.8)
    w.panel(17.5, 6.2, 5.6, 6.6, SKY, .06)
    for i in range(11 if m.detail else 4):                    # glass brise-soleil
        z = 6.4 + i * (.6 if m.detail else 1.75)
        p, q = w.pt(14.6, z, .75), w.pt(20.4, z, .75)
        m.quad(p, q, w.pt(20.4, z + .34, .3), w.pt(14.6, z + .34, .3), LOUVRE)
    if m.detail:
        for s in (14.7, 17.5, 20.3):
            w.box(s, 6.2, .12, .5, 6.7, RIB, .4)
    opening(m, w, 6.6, 6.4, 1.7, 3.0, True)
    opening(m, w, 24.4, 6.8, 2.6, 2.6)
    opening(m, w, 23.6, 10.6, 1.5, 2.2, True)
    w.box(35, 5.6, 7.0, 1.0, 6.6, STONE, .5)
    for i in range(3):
        w.panel(32.7 + i * 2.3, 6.0, 1.9, 5.8, LAMP if i == 1 else PANE, 1.04)
    w = north(m, 42.8, 22.3, 32.2)
    opening(m, w, 6.2, 7.0, 5.2, 2.2)


def atrium(m):
    """Glazed street between the bar and the older Koffler building."""
    a, b, y0, y1, z0, z1 = -6, 27.1, -1.7, 4.4, 16.4, 17.6
    m.quad((a, y0, 0), (b, y0, 0), (b, y0, 11.4), (a, y0, 11.4), CREAM)
    m.quad((a, y0, 11.4), (b, y0, 11.4), (b, y0, z0), (a, y0, z0), PANE)
    w = south(m, y0, a, b)
    for h in (11.4, 13.8, z0 - .2):
        w.panel(w.length / 2, h, w.length, .2, RIB, .06)
    for i in range(12):
        w.panel(.1 + (w.length - .2) * i / 11, 11.4, .14, z0 - 11.4, RIB, .05)
        if i < 11 and lit(42, i):
            w.panel(3 * (i + .5), 11.8, 2.6, 1.8, LAMP, .03)
    m.quad((a, y0, z0), (b, y0, z0), (b, y1, z1), (a, y1, z1), SKY)
    m.quad((b, y0, 0), (b, y1, 0), (b, y1, z1), (b, y0, z0), PANE)
    for i in range(20 if m.detail else 0):
        x = a + (b - a) * i / 19
        m.beam((x, y0, z0 + .05), (x, y1, z1 + .05), .06, RIB, 4)
    if m.detail:
        for t in (.02, .5):
            y, z = y0 + (y1 - y0) * t, z0 + (z1 - z0) * t + .06
            m.beam((a, y, z), (b, y, z), .07, RIB, 4)
    mass(m, rect(-18.5, -1.7, -6, 4.5), 0, 18.6)
    # Transparent corner bay hung over the entrance.
    x0, x1, z, top = 27.1, 33.6, 5.4, 18.4
    m.quad((x0, y1, z), (x1, y1, z), (x1, y0, z), (x0, y0, z), STONE)
    for h in (9.7, 14.0):
        m.box((x0 + x1) / 2 - .2, (y0 + y1) / 2, h, x1 - x0 - .7, y1 - y0 - .4, .35, FRAME)
    m.box(29.4, 1.3, z, 3.4, 4.6, 8, warm("6f7f7c"))
    ring = rect(x0, y0, x1, y1)
    m.prism(ring, z, top, AQUA, cap=False)
    m.cap(ring, top, SKY)
    for w in m.walls(ring)[:3]:
        n = 4
        for i in range(n + 1):
            if m.detail or i in (0, n):
                w.panel(w.length * i / n, z, .09, top - z, RIB, .04)
        for h in (z, 9.8, 14.1, top - .25):
            w.panel(w.length / 2, h, w.length, .2, RIB, .05)
    # Doors, black columns, tilted canopy and a blank sign board.
    w = east(m, 27.2, y0, y1)
    w.panel(3.05, .5, 5.6, 2.9, LAMP, .05)
    for i in range(6 if m.detail else 0):
        w.panel(.3 + i * 1.1, .5, .12, 2.9, STEEL, .1)
    for y in (-1.1, 3.8):
        m.column(31.6, y, 0, .5, z, GRANITE, 10 if m.detail else 5, cap=False)
    m.box(33.9, 1.3, 3.7, .16, 5.6, .55, "26282a")
    p = [(29.6, -1.6, 3.9), (36, -1.6, 5.2), (36, 4.2, 5.2), (29.6, 4.2, 3.9)]
    m.quad(*p, SKY)
    m.quad(*[(x, y, h - .06) for x, y, h in p[::-1]], SKY)
    for i in range(6 if m.detail else 2):
        y = -1.6 + 5.8 * i / (5 if m.detail else 1)
        m.beam((29.6, y, 3.8), (36, y, 5.1), .09, "4b423b", 4)
    for i in range(3):
        m.box(30.4 + (2 - i) * .2, 1.3, .16 * i, 6.2 + (2 - i) * .4, 5.8, .16, "57585a", bottom=False)
    m.light(31.5, 1.3, 4.6, 7, "ffcf94")


def russell(m):
    """North block at the corner, with glazed bays carved from pale brick."""
    mass(m, rect(2.2, 60.5, 24.7, 71.1), 0, NORTH)
    w = east(m, 24.7, 60.5, 71.1)
    m.prism(rect(24.7, 60.8, 25.4, 67.2), 12.4, NORTH - .2, FRAME, bottom=True)
    grid(m, east(m, 25.4, 60.9, 67.1), 12.6, 2, 3.65, 2, 51, shade=False, halves=3)
    opening(m, w, 3.6, 7.2, 1.9, 2.1)
    opening(m, w, 3.2, .4, 1.9, 2.8, True)
    opening(m, w, 6.4, 1.3, 2.2, .75)
    # Glass stair tower turning the corner.
    m.prism(rect(20.4, 67.3, 25.1, 71.5), 3.4, NORTH + .4, SKY, bottom=True)
    for w in (east(m, 25.1, 67.3, 71.5), north(m, 71.5, 20.4, 25.1)):
        for z in range(5):
            w.panel(w.length / 2, 3.4 + z * 4.3, w.length, .28, RIB, .05)
            if z < 4 and lit(52, z):
                w.panel(w.length * .3, 3.9 + z * 4.3, w.length * .45, 3.4, LAMP, .04)
        for i in range(4 if m.detail else 0):
            w.panel(.05 + (w.length - .1) * i / 3, 3.4, .1, 17.6, RIB, .06)
    w = north(m, 71.1, 2.2, 20.4)
    w.panel(8.4, 16.4, 12.6, 1.5, PANE, .05)
    w.panel(4.8, 16.4, 2.6, 1.5, LAMP, .08)
    m.prism(rect(11.5, 71.1, 16.7, 71.9), 3.8, 11, PANE, bottom=True)
    v = north(m, 71.9, 11.5, 16.7)
    v.panel(1.35, 7.2, 2.3, 3.3, LAMP, .04)
    for i in range(3):
        v.panel(.08 + 2.52 * i, 3.8, .14, 7.2, RIB, .07)
    v.panel(2.6, 7, 5.2, .16, RIB, .08)
    for i in range(4):
        opening(m, w, 2.3 + i * 4.3, .7, 2.9, 2.0, lit(53, i))
    m.box(3.2, 70.4, 0, 2.4, 1.8, NORTH + .7, SKY)
    w = west(m, 2.2, 60.6, 69)
    for f in range(5):
        opening(m, w, 4, 2.4 + f * 3.9, 4.4, 1.0, lit(54, f))
    if m.detail:
        m.box(14, 66, NORTH - .9, 1.2, 1.2, .6, STEEL)


def house(m):
    """The Victorian house at No. 44, kept and joined to the new building."""
    x0, x1, y0, y1, eave, ridge, mid = 14.4, 24.5, 52.2, 60.4, 8.0, 13.4, 56.3
    m.prism(rect(x0, y0, x1, y1), 0, eave, HOUSE, cap=False)
    m.prism(rect(7.5, 49.8, x0, y1), 0, 7.4, HOUSE, cap=False)
    m.tri((x1, y0, eave), (x1, y1, eave), (x1, mid, ridge), WHITE)
    e, o = x1 + .5, .4
    k = o * (ridge - eave) / (mid - y0)
    m.quad((8, y0 - o, eave - k), (e, y0 - o, eave - k), (e, mid, ridge), (11, mid, ridge), SLATE)
    m.quad((e, y1 + .1, eave), (8, y1 + .1, eave), (11, mid, ridge), (e, mid, ridge), SLATE)
    # Rear range, crossing the front roof.
    m.quad((x0 + .3, 49.5, 7.2), (x0 + .3, y1, 7.2), (11, y1, 12), (11, 49.5, 12), SLATE)
    m.quad((7.4, y1, 7.2), (7.4, 49.5, 7.2), (11, 49.5, 12), (11, y1, 12), SLATE)
    m.tri((7.5, 49.8, 7.4), (x0, 49.8, 7.4), (11, 49.8, 11.8), HOUSE)
    # Gable dormer and chimney on the garden side.
    m.prism(rect(17.2, 52, 20, 55), eave - .3, 10, HOUSE, cap=False)
    m.tri((17.2, 52, 10), (20, 52, 10), (18.6, 52, 11.9), WHITE)
    m.quad((20.2, 51.8, 9.8), (20.2, 56, 9.8), (18.6, 56, 12), (18.6, 51.8, 12), SLATE)
    m.quad((17, 56, 9.8), (17, 51.8, 9.8), (18.6, 51.8, 12), (18.6, 56, 12), SLATE)
    m.box(15.6, 57.6, 11, .9, .9, 3.4, RED)
    for a, b in ((y0 - o, eave - k), (y1 + .1, eave)):
        m.beam((e + .02, a, b), (e + .02, mid, ridge), .17, WHITE, 4)
    w = east(m, x1, y0, y1)
    for z in (.7, 3.5, 4.5, 6.9) if m.detail else (3.5, 6.9):
        w.panel(w.length / 2, z, w.length, .2, RED, .03)
    n = 8 if m.detail else 4
    for s, z, wide, h, on in ((2.0, 1.2, 1.9, 2.1, False), (1.7, 4.8, 1.05, 1.9, False), (5.4, 4.8, 1.05, 1.9, True),
                              (3.3, 8.5, .8, 1.6, False), (4.9, 8.5, .8, 1.6, False)):
        if m.detail:
            w.arch(s, z - .1, wide + .5, h + .4, RED if z < 8 else HOUSE, .05, n)
        w.arch(s, z, wide, h, LAMP if on else PANE, .09, n)
        if m.detail:
            w.panel(s, z + h * .5, wide, .07, WHITE, .12)
            w.panel(s, z, .06, h, WHITE, .12)
    w.panel(5.6, .7, 1.7, 2.9, WHITE, .07)
    w.panel(5.6, .7, 1.05, 2.2, GRANITE, .1)
    m.box(25.2, 57.8, 0, 1.2, 2.4, .55, GRANITE)
    w = south(m, y0, x0, x1)
    for s in (2, 7.6):
        opening(m, w, s, 1.2, 1.1, 2.1, s > 5)
        opening(m, w, s, 4.8, 1.0, 1.9)
    w = south(m, 49.8, 7.5, x0)
    for z in (1.2, 4.7):
        opening(m, w, 3.4, z, 1.5, 1.9, z > 4)


def arc(x, y, r, a, b, n):
    return [(x + r * cos(radians(a + (b - a) * i / n)), y + r * sin(radians(a + (b - a) * i / n))) for i in range(n + 1)]


def ringwall(m, path, inner, z, low, top, tint):
    """A curved wall, its coping and the inside face of the parapet."""
    for i in range(len(path) - 1):
        a, b, c, d = path[i], path[i + 1], inner[i + 1], inner[i]
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), tint)
        m.quad((*c, low), (*d, low), (*d, top), (*c, top), COPING)
        m.quad((*a, top), (*b, top), (*c, top), (*d, top), COPING)


def cooler(m, x, y, z, w, d, h, fans):
    m.box(x, y, z, w, d, h, STEEL, bottom=False)
    for u, v in fans:
        m.column(x + u, y + v, z + h, 1.55, .35, COPING, 14 if m.detail else 8, cap=FAN)
        if m.detail:
            for i in range(6):
                a = pi * i / 3
                m.beam((x + u, y + v, z + h + .42), (x + u + 1.4 * cos(a), y + v + 1.4 * sin(a), z + h + .42), .13, STEEL, 3)


def drums(m):
    n = 26 if m.detail else 16
    # South drum. Pale brick, lifted over a recessed glazed base.
    x, y, r, lift = -25.1, -31.3, 9.8, 8.6
    path, inner = arc(x, y, r, 47.7, 312.3, n), arc(x, y, r - .5, 49.5, 310.5, n)
    m.column(x, y, 0, 7.4, lift, PANE, n // 2 + 2, cap=False)
    m.cap(path[::-1], lift, FRAME)
    ringwall(m, path, inner, lift, PEAK - 2.8, PEAK, CREAM)
    m.quad((*path[-1], lift), (*path[0], lift), (*path[0], PEAK), (*path[-1], PEAK), CREAM)
    m.quad((*inner[0], PEAK - 2.8), (*inner[-1], PEAK - 2.8), (*inner[-1], PEAK), (*inner[0], PEAK), COPING)
    m.quad((*path[-1], PEAK), (*path[0], PEAK), (*inner[0], PEAK), (*inner[-1], PEAK), COPING)
    m.cap(inner, PEAK - 2.8, ROOF)
    for f in range(6):
        z = 11 + f * 4.1
        for i in range(8 if m.detail else 4):
            step = 100 / (8 if m.detail else 4)
            a = 196 + i * step
            if a < 215 and f % 2:
                continue
            p, q = arc(x, y, r + (.06 if m.detail else .2), a, a + step, 1)
            m.quad((*p, z), (*q, z), (*q, z + 1.45), (*p, z + 1.45), LAMP if lit(61, f, int((a - 196) // 25)) else PANE)
    cooler(m, -22.6, -29.4, PEAK - 2.8, 5, 8.4, 1.9, ((0, -2), (0, 2)))
    # North drum. An open curved screen standing in the skylight.
    x, y, r = -33.6, -1.2, 7.2
    path, inner = arc(x, y, r, -28, 212, n), arc(x, y, r - .5, -28, 212, n)
    ringwall(m, path, inner, 29, 29, 37.2, CREAM)
    for i in (0, -1):
        a, b = (path[i], inner[i]) if i else (inner[i], path[i])
        m.quad((*a, 29), (*b, 29), (*b, 37.2), (*a, 37.2), CREAM)
    cooler(m, -33.6, -5.2, 29, 8.6, 5, 6, ((-2, 0), (2, 0)))


def south_range(m):
    # Terraced offices over the garden.
    mass(m, rect(-61.2, -31.2, -27, -22.6), 0, 25.2)
    ring = [(-61.2, -22.6), (-27, -22.6), (-27, -13.6), (-42.9, -13.6), (-42.9, -3.6), (-61.2, -3.6)]
    mass(m, ring, 0, 33.4, lip=2.2, t=.8)
    for x, y, a, b, h in ((-54, -13, 7, 2.2, 2.4), (-50, -8.8, 4, 3.6, 2.0), (-57, -8, 3, 4, 1.7), (-45.6, -9, 2.4, 4.4, 2.3)):
        m.box(x, y, 31.2, a, b, h, STEEL, bottom=False)
    if m.detail:
        m.beam((-57, -13, 33), (-47, -9, 33), .4, STEEL, 6)
    grid(m, south(m, -31.2, -60.8, -33.6), 10.2, 4, 3.6, 9, 71)
    grid(m, south(m, -22.6, -55.4, -29.5), 25.6, 2, 3.5, 9, 72)
    w = south(m, -31.2, -61.2, -33.4)
    w.panel(13.9, 9.05, 26.6, .7, BAND, .05)
    opening(m, w, 5, 5.9, 1.3, 1.4)
    opening(m, w, 11, 5.0, .8, 2.4, True)
    opening(m, w, 8.6, .3, 2.3, 3.0)
    w.panel(22.6, .2, 10, 3.1, LAMP, .05)                     # garden doors
    w.panel(22.6, 3.6, 10, 5.1, BAND, .05)
    for i in range(8 if m.detail else 4):
        w.panel(22.6, 3.6 + i * (.68 if m.detail else 1.36), 10, .22, RIB, .3)
    for i in range(8 if m.detail else 0):
        w.panel(17.65 + i * 1.41, .2, .13, 3.2, STEEL, .1)
    w = west(m, -61.2, -31, -4)
    for f in range(6):
        for i in range(4):
            if f < 6 and (f < 5 or i < 3):
                opening(m, w, 3.6 + i * 6.2, 3 + f * 4.1, 3.9, .85, lit(73, f, i))
    # Light wells beside the bar.
    m.prism(rect(-61.2, -3.6, -42.9, 7.3), 0, 8.4, CREAM, cap=WELL)
    m.box(-51.8, 1.8, 8.4, .4, 10.8, 1, CREAM)
    # Skylight around the north drum.
    a, b, c, d, z = -42.9, -13.6, -27, 7.2, 29.2
    m.cap(rect(a, b, c, d), z, SKY)
    m.quad((a, d, 8), (a, b, 8), (a, b, z), (a, d, z), PANE)
    if m.detail:
        for i in range(9):
            x = a + (c - a) * i / 8
            m.beam((x, b, z + .05), (x, d, z + .05), .07, RIB, 3)
        for i in range(8):
            y = b + (d - b) * i / 7
            m.beam((a, y, z + .05), (c, y, z + .05), .05, RIB, 3)


def spine(m):
    mass(m, rect(-27, -28.5, -18.5, 7.3), 0, BAR)
    w = east(m, -18.5, -13, -2)
    for f in range(4):
        for i in range(3):
            opening(m, w, 2 + i * 3.6, 14.6 + f * 4.1, 2.2, 1.7, lit(81, f, i))
    mass(m, rect(-18.6, -34.9, -9.9, -13.5), 0, 22.2)
    grid(m, east(m, -9.9, -33.6, -14.2), 5.2, 4, 4.1, 6, 82)
    w = south(m, -34.9, -18.4, -9.9)
    for f in range(5):
        opening(m, w, 5.4, 2.6 + f * 4, 3.6, .9, lit(83, f))
    # Stair wall closing the drum.
    m.box(-18.9, -37.4, 0, .8, 5.6, BAR, CREAM, bottom=False)
    for x, y in ((-22.7, -20), (-20.5, -10), (-24, -4)) if m.detail else ():
        m.box(x, y, BAR - .9, 1.3, 1.3, .7, STEEL, bottom=False)


def build(m):
    bar(m)
    links(m)
    street(m)
    atrium(m)
    russell(m)
    house(m)
    south_range(m)
    spine(m)
    drums(m)
