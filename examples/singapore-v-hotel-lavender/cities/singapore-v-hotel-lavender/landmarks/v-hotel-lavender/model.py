"""V Hotel Lavender, 70 Jellicoe Road. Kallang Road is on the negative Y side.

+X runs north-east to Jellicoe Road. The rounded podium corner faces north.
"""
from math import atan2, cos, hypot, pi, sin
from zlib import crc32
from art import clear_glass, curtain, glass, leaf, metal, pavers, warm, water

W, D = 38.0, 22.4            # podium half extents
R = 10.6                     # rounded corner
SOFFIT, DECK = 5.0, 15.8     # cladding from the arcade to the garden deck
BAND, ROOMS, STOREY, FLOORS = 20.0, 23.5, 3.05, 11
TOP = 58.2
X0, X1 = -38.0, 35.5         # both slabs, 73.5 m
HALF = 6.15                  # half of the 12.3 m slab depth
SLABS = (-8.25, 12.35)       # centre lines
BAYS = 10
PITCH = (X1 - X0 - 1.8) / BAYS

PLACE = dict(
    name="V Hotel Lavender",
    at=[103.862515, 1.307805],
    angle=41.94,
    group="attraction",
    view=[0, 0, 27, 18.45, 61, 158],
    detail=95,
    replace=[[[-38, -22.4], [38, -22.4], [38, 11.8], [34.9, 19.3], [27.4, 22.4], [-38, 22.4]]],
    lot=dict(
        ground=[[-39, -23.4], [39, -23.4], [39, 12.2], [35.6, 20], [27.8, 23.4], [-39, 23.4]],
        surface="plaza",
    ),
)

WALL = "b9b0a3"
TRIM = "cdc5b8"
JOINT = "9a9288"
GLASS = glass("34537d")
DARK = glass("28333f")
PALE = clear_glass("a9c0c2")
LINE = "d9dcdb"
LOUVRE = "c3c8c9"
CLAD = "77767a"
TONES = ("6b6b72", "828186", "626269")
RIBBON = "c9ab74"
CONCRETE = "a5a19b"
BLANK = "e9e8e4"
GREEN = metal("31594a")
HEDGE = leaf("55793f")


def outline():
    cx, cy = W - R, D - R
    arc = [(cx + R * cos(pi * i / 20), cy + R * sin(pi * i / 20)) for i in range(11)]
    return [(-W, -D), (W, -D)] + arc + [(-W, D)]


RING = outline()


def inset(d):
    r = max(R - d, 1)
    cx, cy = W - R, D - R
    arc = [(cx + r * cos(pi * i / 12), cy + r * sin(pi * i / 12)) for i in range(7)]
    return [(-W + d, -D + d), (W - d, -D + d)] + arc + [(-W + d, D - d)]


class Skin:
    """Distance along the podium wall, counterclockwise from its west end."""

    def __init__(self):
        self.runs, s = [], 0
        for a, b in zip(RING, RING[1:] + RING[:1]):
            n = hypot(b[0] - a[0], b[1] - a[1])
            self.runs.append((s, n, a, b))
            s += n
        self.length = s

    def at(self, s, out=0):
        s %= self.length
        for start, n, a, b in self.runs:
            if s <= start + n + 1e-9:
                t = (s - start) / n
                dx, dy = (b[0] - a[0]) / n, (b[1] - a[1]) / n
                return (a[0] + (b[0] - a[0]) * t + dy * out,
                        a[1] + (b[1] - a[1]) * t - dx * out)

    def strip(self, m, low, high, z, top, tint, out):
        """A leaning panel between two pairs of wall distances."""
        n = 2
        for i in range(n):
            p, q = i / n, (i + 1) / n
            a, b = (low[0] + (low[1] - low[0]) * t for t in (p, q))
            c, d = (high[0] + (high[1] - high[0]) * t for t in (p, q))
            m.quad((*self.at(a, out), z), (*self.at(b, out), z),
                   (*self.at(d, out), top), (*self.at(c, out), top), tint)


SKIN = Skin()
EAST = 2 * W                 # wall distance at the Kallang Road and Jellicoe Road corner
ARC = EAST + 2 * D - R       # start of the rounded corner


def podium(m):
    m.prism(RING, SOFFIT, DECK, CLAD, cap=pavers("a69f92"), bottom=True)
    m.sides(inset(3.4), 0, inset(3.4), SOFFIT, DARK)
    # Square arcade columns, clear of the corners.
    for i in range(27):
        s = 3.2 + i * SKIN.length / 27
        x, y = SKIN.at(s, -1.2)
        m.box(x, y, 0, 1.15, 1.15, SOFFIT, CONCRETE, top=False, bottom=False)
    # Occupied shops and the lobby at the round corner.
    lobby = inset(3.4)
    for a, b in zip(lobby[1:-1], lobby[2:]):
        wall = m.wall(a, b)
        count = max(1, round(wall.length / 4.6))
        for i in range(count):
            if wall.length < 6 or i % 4 == 1:
                w = wall.length / count
                wall.panel((i + .5) * w, .5, w * .82, 3.5, warm("8a7a62"), .06)
    front = m.wall(*lobby[:2])
    for i in range(12):
        if i in (1, 2, 5, 8, 9):
            front.panel((i + .5) * front.length / 12, .5, 4.6, 3.3, warm("807565"), .06)
    # Broad tonal panels, then the tapered ribbons that cross the cladding.
    for i in range(16):
        s = 4 + i * SKIN.length / 16
        w = 4.1 + 1.8 * (i % 3)
        SKIN.strip(m, (s, s + w), (s + .5, s + w), SOFFIT, DECK, TONES[i % 3], .05)
    for i, (s, w) in enumerate([
        (9, 1.7), (25, 1.1), (43, 1.9), (60, 1.2), (EAST + 11, 1.6), (EAST + 20, 1.1),
        (ARC - 4, 1.8), (ARC + 3.2, 1.2), (ARC + 13.2, 2), (ARC + 19.5, 1.5),
        (ARC + 30, 1.2), (ARC + 43, 1.8), (ARC + 56, 1.1), (ARC + 69, 1.7),
        (ARC + 91, 1.3), (ARC + 111, 1.8),
    ]):
        lean = 1 if i % 2 else -1
        mid = SOFFIT + (.42 if i % 3 else .6) * (DECK - SOFFIT)
        foot, waist, head = (s, s + w), (s + .7 * lean, s + .7 * lean + w * .72), (s + .2 * lean, s + .2 * lean + w * 1.3)
        SKIN.strip(m, foot, waist, SOFFIT, mid, RIBBON, .12)
        SKIN.strip(m, waist, head, mid, DECK, RIBBON, .12)
    # Blank panels keep the framing of the podium signs. No lettering.
    for s in (EAST - 4.2, EAST + 4.2, ARC + 9.4):
        x, y = SKIN.at(s, .16)
        u, v = SKIN.at(s, 1.16)
        angle = atan2(v - y, u - x) + pi / 2
        m.box(x, y, 9.4 if s < ARC else 6.4, 4.5, .24, 4.7, BLANK, angle)
    if m.detail:
        for z in (6.8, 8.6, 10.4, 12.2, 14.0):
            for s0, n, a, b in SKIN.runs:
                m.wall(a, b).panel(n / 2, z, n, .045, "50525c", .135)
        for i in range(1, 86):
            s = i * SKIN.length / 86
            SKIN.strip(m, (s, s + .045), (s, s + .045), SOFFIT, DECK, "565863", .14)
        m.edge(RING, SOFFIT, .16, metal("8b8e93"), 4)


def garden(m):
    # Green railing around the deck, with planting just inside.
    rim = inset(.16)
    for a, b in zip(rim, rim[1:] + rim[:1]):
        wall = m.wall(a, b)
        wall.box(wall.length / 2, DECK + 1.02, wall.length, .1, .1, GREEN)
        if m.detail:
            wall.box(wall.length / 2, DECK + .12, wall.length, .07, .07, GREEN)
            n = max(1, round(wall.length / .55))
            for i in range(n):
                x, y = wall.xy((i + .5) * wall.length / n)
                m.wire((x, y, DECK), (x, y, DECK + 1.05), .025, "31594a")
    beds = [(-25, -19.7, 20, 2.5), (0, -19.7, 22, 2.5), (24.5, -19.7, 20, 2.5),
            (-22, 20.35, 28, 1.7), (9, 20.35, 24, 1.7), (36.6, -14, 1.5, 12), (36.6, 3, 1.5, 12)]
    for x, y, w, d in beds:
        m.box(x, y, DECK, w, d, .85, HEDGE, bottom=False)
        n = max(2, round(max(w, d) / (2.4 if m.detail else 14)))
        for i in range(n):
            t = (i + .5) / n - .5
            m.dome(x + (w * t if w > d else 0), y + (d * t if d > w else 0), DECK + .6,
                   .85, 1.0 + .5 * (i % 3) / 2, leaf(("4f7a3c", "638846", "476f3b")[i % 3]),
                   7 if m.detail else 5, 2 if m.detail else 1)
    for i, (x, y) in enumerate([(-31, -19.6), (-22, -19.4), (-9, -19.7), (3, -19.5), (14, -19.6),
                                (24, -19.4), (33, -19.3), (29.6, 18.9), (33.8, 14.8)]):
        m.tree(x, y, DECK + .4, 3.5 + .5 * (i % 3), "palm" if i % 3 == 1 else "oak")
    # The pool lies between the slabs, with the glass gym at its inner end.
    mid = (SLABS[0] + SLABS[1]) / 2
    m.box(6.5, mid, DECK, 37.4, 7.4, .16, "8c8378", bottom=False)
    m.quad((-11.6, mid - 3.1, DECK + .2), (24.6, mid - 3.1, DECK + .2),
           (24.6, mid + 3.1, DECK + .2), (-11.6, mid + 3.1, DECK + .2), water("3f8f97"))
    m.box(-16, mid, DECK, 7, 7.4, 3.4, curtain("a9c0c2"), top="b4b2ac", bottom=False)


def rooms(m, y, side):
    """One long elevation. Each structural bay holds two guest rooms."""
    a, b = (X0, X1) if side < 0 else (X1, X0)
    face = y + side * (HALF - .28)
    wall = m.wall((a, face), (b, face))
    top = ROOMS + FLOORS * STOREY
    wall.panel(wall.length / 2, ROOMS, wall.length, top - ROOMS, GLASS, 0)
    wall.panel(wall.length / 2, BAND, wall.length, 2.9, PALE, 0)
    margin = .9
    for f in range(FLOORS):
        z = ROOMS + f * STOREY
        if m.detail:
            wall.panel(wall.length / 2, z, wall.length, .1, LINE, .05)
            wall.panel(wall.length / 2, z + .68, wall.length, .1, LINE, .05)
        else:
            wall.panel(wall.length / 2, z + .02, wall.length, .2, LINE, .05)
        for i in range(BAYS):
            s = margin + (i + .5) * PITCH
            wall.panel(s, z + .12, 1.5, .54, LOUVRE, .07)
            for k in (-1, 1):
                if crc32(f"{int(y)}/{side}/{f}/{i}/{k}".encode()) % 100 < 21:
                    wall.panel(s + k * 1.84, z + .82, 2.5, 2.05, warm("4a6076"), .04)
    if m.detail:
        for i in range(BAYS):
            s = margin + (i + .5) * PITCH
            for dx in (-1.95, -.3, .3, 1.95):
                wall.panel(s + dx, ROOMS, .075, top - ROOMS, LINE, .06)
                wall.panel(s + dx, BAND, .06, 2.9, LINE, .05)
    for i in range(BAYS + 1):
        s = margin + i * PITCH
        x, _ = wall.xy(s)
        m.box(x, y + side * (HALF - .2), DECK, .74, .56, TOP - DECK - .55, WALL, top=False, bottom=False)


def slab(m, y):
    mid, width = (X0 + X1) / 2, X1 - X0
    # Open pool deck, one glazed level, then eleven floors of rooms.
    for x in (-27, 22):
        m.box(x, y, DECK, 8.5, 7.4, BAND - DECK, WALL, top=False, bottom=False)
    m.box(mid, y, BAND - .65, width, 2 * HALF, .65, TRIM)
    m.box(mid, y, BAND + 2.9, width, 2 * HALF, .6, TRIM)
    for side in (-1, 1):
        rooms(m, y, side)
    for end, x in ((-1, X0), (1, X1)):
        a, b = (y + HALF, y - HALF) if end < 0 else (y - HALF, y + HALF)
        m.box(x - end * .55, y, ROOMS, 1.1, 2 * HALF, TOP - ROOMS - .5, WALL, top=False, bottom=False)
        wall = m.wall((x, a), (x, b))
        wall.panel(HALF, BAND, 2 * HALF - 1, 2.9, PALE, -.3)
        if m.detail:
            for i in range(1, 7):
                wall.panel(HALF + (i - 3.5) * 1.8, BAND, .08, 2.9, LINE, -.24)
        for f in range(FLOORS):
            z = ROOMS + f * STOREY
            wall.panel(HALF, z + .55, 1.45, 2, DARK if (f * 5 + int(y)) % 4 else warm("5a5349"), .04)
            if m.detail:
                wall.panel(HALF, z + .04, 2 * HALF, .055, JOINT, .03)
        for i in (.42, 2 * HALF - .42):
            px, py = wall.xy(i)
            m.box(px - end * .42, py, DECK, .84, .84, ROOMS - DECK, WALL, top=False, bottom=False)
    # The roof sits inside a parapet.
    m.box(mid, y, TOP - 1.5, width - .5, 2 * HALF - .5, .5, "a9a79f", bottom=False)
    outer = [(X0, y - HALF), (X1, y - HALF), (X1, y + HALF), (X0, y + HALF)]
    inner = [(X0 + .32, y - HALF + .32), (X1 - .32, y - HALF + .32),
             (X1 - .32, y + HALF - .32), (X0 + .32, y + HALF - .32)]
    m.sides(outer, TOP - 1.25, outer, TOP, TRIM)
    m.sides(inner[::-1], TOP - 1.1, inner[::-1], TOP, WALL)
    m.cap(outer, TOP, TRIM, [inner[::-1]])
    # Estimated plant: a tank room, condensers and screens.
    m.box(18, y, TOP - 1, 7.5, 6, 2.7, WALL, top="aaa79f", bottom=False)
    for i in range(6):
        m.box(-14 + i * 4.2, y, TOP - 1, 2.6, 3.6, 1.7, metal("8d9293"), bottom=False)
        if m.detail:
            for dy in (-.85, .85):
                m.column(-14 + i * 4.2, y + dy, TOP + .7, .62, .1, "4a4e50", 10)


def connector(m):
    # Lift core at the inner end of the pool. Extent and height are estimates.
    mid = (SLABS[0] + SLABS[1]) / 2
    gap = SLABS[1] - SLABS[0] - 2 * HALF
    m.box(-25.5, mid, DECK, 11, gap + .3, TOP + 1.9 - DECK, WALL, top="aaa79f", bottom=False)
    if m.detail:
        for x, end in ((-31, -1), (-20, 1)):
            for f in range(FLOORS + 1):
                m.box(x + end * .02, mid, ROOMS + f * STOREY, .05, gap, .055, JOINT)


def roof_frame(m):
    # The open, blank frame along the north-west parapet.
    y = SLABS[1] + HALF + .12
    for z in (TOP - .2, TOP + 1.5):
        m.box(-20, y, z, 26, .14, .14, metal("55585a"))
    n = 27 if m.detail else 9
    for i in range(n):
        m.box(-33 + 26 * i / (n - 1), y, TOP - .9, .1, .1, 2.45, metal("55585a"))


def build(m):
    podium(m)
    garden(m)
    for y in SLABS:
        slab(m, y)
    connector(m)
    roof_frame(m)
    for x, y in [(30, 17), (18, 20.6), (36, 0), (10, -20.6), (-14, -20.6)]:
        m.light(x, y, 3.6, 6.5, "ffd09a")
