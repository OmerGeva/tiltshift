"""Wilkie D. Ferguson Jr. U.S. Courthouse, 2007.

Two limestone slabs on columns, wrapped in bent glass bays, with a tall glass
hull running north to south between them. The origin is the round skylight.
Outline, heights and roof equipment follow the 2019 federal lidar.
"""
from math import cos, hypot, sin, tau
from zlib import crc32

from art import glass, metal, pavers, warm

OUTLINE = [(-21.3, -61.2), (-3.0, -61.0), (1.7, -68.4), (2.4, -68.4), (6.8, -60.2), (22.6, -59.7),
           (24.2, -39), (21.1, -15.3), (20.1, -11.7), (14.0, -11.7), (12.0, 5.8), (19.8, 5.9),
           (22.7, 8.4), (20.1, 32), (21.5, 54.1), (11.4, 54.0), (11.4, 57.9), (-14.8, 57.2), (-14.8, 52.9),
           (-23.1, 52.7), (-24.3, 31.5), (-21.6, 7.3), (-20.6, 4.6), (-12.7, 4.6), (-13.4, -13.0),
           (-19.4, -13.0), (-22.9, -14.3), (-20.0, -39)]

PLACE = dict(
    name="Wilkie D. Ferguson Jr. U.S. Courthouse",
    at=[-80.19469904, 25.77800985],
    angle=0,
    group="attraction",
    view=[0, -4, 32, 18.0, 62, -66],
    detail=110,
    replace=[OUTLINE],
)

STONE = "e6dfd2"
SOFFIT = "cfc8ba"
PIER = ("ddd3c1", "cfc0a6", "c6c6c0")          # limestone in several shades
ROOF = "d8d7d1"
WHITE = metal("d3d8d8")
LEDGE = metal("a9b5b6")
COPPER = metal("7d6c62")
FRAME = metal("3a474d")
DARK = glass("263840")
SPANDREL = glass("304852")
VISION = "4a7580"
PALE = "68919a"
TEAL = glass("2f8f8b")
PLANT = metal("b9bdbb")

SOFFIT_Z = 11.0
BAY = 12.6                                     # sill of the glass bays
LOW = [BAY + 4.46 * i for i in range(6)]       # five office floors
HIGH = [34.9, 41.2, 47.7, 54.1, 60.35]         # four tall courtroom floors
DECK, SIDE, END = 60.4, 61.3, 62.35            # slab roof and its parapets
HULL_DECK, HULL = 66.65, 68.7

SOUTH = [(-17.5, -60.9), (20.9, -59.6), (20.0, -11.9), (-19.3, -13.2)]
NORTH = [(-20.4, 4.8), (19.7, 6.1), (18.1, 53.8), (-21.7, 52.5)]

# The hull at its parapet, and at the ground where the bow is blunt.
WEST = [(-7.8, 53), (-9.4, 41), (-10.8, 29), (-11.7, 17), (-12.62, 4.6), (-13, -3), (-13.35, -13.4),
        (-13.1, -19), (-12.5, -27), (-11.4, -35), (-9.4, -43), (-7.2, -51), (-5.7, -55), (-3.9, -59)]
EAST = [(7.5, -59), (8.9, -55), (10, -51), (11.9, -43), (13.5, -35), (14.1, -27), (14.2, -19), (13.8, -12.5),
        (12.8, -3), (11.85, 6.2), (10.4, 17), (8.6, 29), (6.3, 41), (3.8, 53)]
BOW = [(-1.9, -63), (1.85, -68.3), (2.25, -68.3), (6, -63)]
BLUNT = [(-2.9, -61.4), (.1, -63.0), (3.9, -62.9), (6.6, -61.3)]
STERN = [(2.5, 56.1), (-7.1, 57.3)]
HEEL = [(2.5, 53.3), (-7.1, 54.5)]
TOP = WEST + BOW + EAST + STERN
FOOT = WEST + BLUNT + EAST + HEEL


def chance(*key):
    return crc32(repr(key).encode()) % 1000 / 1000


class Facet:
    """One flat pane of a facade. It may lean between its foot and its top."""

    def __init__(self, m, a, b, c=None, d=None, z0=0, z1=1):
        self.m, self.a, self.b, self.c, self.d = m, a, b, c or a, d or b
        self.z0, self.z1 = z0, z1
        self.length = hypot(b[0] - a[0], b[1] - a[1])
        self.n = ((b[1] - a[1]) / self.length, (a[0] - b[0]) / self.length)

    def pt(self, u, z, out=0):
        t = (z - self.z0) / (self.z1 - self.z0)
        p = [self.a[i] + (self.b[i] - self.a[i]) * u for i in (0, 1)]
        q = [self.c[i] + (self.d[i] - self.c[i]) * u for i in (0, 1)]
        return tuple(p[i] + (q[i] - p[i]) * t + self.n[i] * out for i in (0, 1)) + (z,)

    def pane(self, u, v, z, top, tint, out=.05):
        self.m.quad(self.pt(u, z, out), self.pt(v, z, out), self.pt(v, top, out), self.pt(u, top, out), tint)

    def fin(self, u, z, top, width, depth, tint, out=.05):
        """A mullion that stands off the glass, open at the back."""
        w = width / self.length / 2
        p = [(u - w, out), (u - w, out + depth), (u + w, out + depth), (u + w, out)]
        for (s, e), (t, f) in zip(p, p[1:]):
            self.m.quad(self.pt(s, z, e), self.pt(t, z, f), self.pt(t, top, f), self.pt(s, top, e), tint)

    def shelf(self, u, v, z, depth, height, tint, out=.05):
        self.pane(u, v, z, z + height, tint, out + depth)
        self.m.quad(self.pt(u, z + height, out + depth), self.pt(v, z + height, out + depth),
                    self.pt(v, z + height, out), self.pt(u, z + height, out), tint)


def bay(m, name, inner, outer, top, strip):
    """A bent glass bay hung on one long side of a slab.

    Both lists run counterclockwise around the building. `strip` tells which
    end faces the passage, where a narrow framed strip rises the full height.
    """
    path = [inner[0]] + outer + [inner[1]]
    ring = [(*p, top) for p in path]
    for i in range(1, len(ring) - 1):
        m.tri(ring[0], ring[i], ring[i + 1], "dde0de")
        m.tri(*[(*path[j], BAY) for j in (0, i + 1, i)], SOFFIT)
    for a, b in ((path[0], path[1]), (path[3], path[4])):
        Facet(m, a, b).pane(0, 1, BAY, top, STONE, 0)
    floors = LOW[:-1] + HIGH[:-1] + [top]
    for k in (0, 1):
        f = Facet(m, outer[k], outer[k + 1])
        f.pane(0, 1, BAY, top, SPANDREL, 0)
        n = 3.0 / f.length
        s0, s1 = (n if strip == k == 0 else 0), (1 - n if strip == k == 1 else 1)
        cells = 9
        for j, (z, up) in enumerate(zip(floors, floors[1:])):
            tall = j > 4
            sill, head = (z + .25, up - 1.75) if tall else (z + 1.05, up - 1.1)
            if up == top:
                head = top - .7
            f.pane(s0, s1, sill, head, glass(PALE if tall and (k + j) % 2 else VISION), .03)
            for i in range(cells):
                if chance(name, k, j, i) < (.2 if tall else .15):
                    u = s0 + (s1 - s0) * (i + .08) / cells
                    f.pane(u, u + (s1 - s0) * .84 / cells, sill + .1, head - .1, warm(VISION), .06)
            if tall:
                f.shelf(s0, s1, z - .1, .22, .2, LEDGE)
                if m.detail:
                    f.pane(s0, s1, head, head + .12, LEDGE, .1)
                    slots = round(f.length * (s1 - s0) / 1.9)
                    for i in range(slots + 1):
                        if i % 5 == 0 or chance(name, "fin", k, j, i) < .5:
                            u = s0 + (s1 - s0) * min(max(i / slots, .006), .994)
                            f.fin(u, z + .1, head, .13, .24, COPPER if i % 3 else LEDGE)
            elif m.detail:
                # Offset short panes, laid like courses of brick.
                for r in range(4):
                    y = z + 1.115 * r
                    f.pane(s0, s1, y, y + .1, LEDGE, .12)
                    joints = 3
                    for i in range(joints):
                        u = s0 + (s1 - s0) * (i + .25 + .5 * ((r + j) % 2)) / joints
                        w = .05 / f.length
                        f.pane(u - w, u + w, y + .1, y + 1.115, LEDGE, .09)
            else:
                f.pane(s0, s1, z, z + .16, LEDGE, .08)
        if strip == k:
            u, v = (0, s0) if k == 0 else (s1, 1)
            f.pane(u, v, BAY, top, DARK, .02)
            for z in floors[:-1]:
                f.pane(u + .02, v - .02, z + .9, z + 2.9, glass(VISION), .05)
            for s in (u + .004, (u + v) / 2, v - .004) if m.detail else (s0 or s1,):
                f.fin(s, BAY, top, .16, .2, FRAME)
        f.pane(0, 1, top - .35, top, FRAME, .1)
    if m.detail:
        x, y = outer[1]
        m.beam((x, y, BAY), (x, y, top), .14, LEDGE, 4)


def windows(m, w, s, width, z, height, name, lit=.2, across=5, up=1):
    """A recessed dark opening in the stone, with a few occupied panes."""
    w.panel(s, z, width, height, DARK, .04)
    for i in range(across):
        for j in range(up):
            if chance(name, s, z, i, j) < lit:
                a, b = width / across, height / up
                w.panel(s - width / 2 + a * (i + .5), z + b * j + .15, a * .84, b - .3, warm(VISION), .07)
    if m.detail:
        for i in range(2 if across > 5 else 1, across, 2 if across > 5 else 1):
            w.panel(s - width / 2 + width * i / across, z, .08, height, FRAME, .09)
        for j in range(1, up, 2):
            w.panel(s, z + height * j / up, width, .12, FRAME, .09)


def tall(m, w, s, z, height, name, up):
    windows(m, w, s, 1.95, z, height, name, .14, 2, up)


def end(m, ring, side):
    """The street end of a slab. The two halves reverse each other's windows."""
    a, b = (ring[0], ring[1]) if side < 0 else (ring[2], ring[3])
    w = m.wall(a, b)
    for s in (3.05, 7.05, 11.05):
        tall(m, w, s, 36.9, 22.3, f"end{side}", 7)
    for i in range(5):
        windows(m, w, 6.95, 10.1, 15.4 + 4.3 * i, 2.05, f"end{side}", .16, 8)
    s = w.length - 6.85
    for i in range(4):
        windows(m, w, s, 10.1, 36.8 + 6.4 * i, 3.05, f"end{side}", .14, 8)
    for i in range(4):
        tall(m, w, s - 4.1 + 2.73 * i, 15.3, 19.1, f"end{side}", 9)
    if m.detail:
        for z in (14.2, 35.7, 60.4):
            for u in (7, w.length - 7):
                w.panel(u, z, 14, .07, "bdb5a6", .025)


def slab(m, ring, gap):
    for i, (a, b) in enumerate(zip(ring, ring[1:] + ring[:1])):
        top = SIDE if i % 2 else END
        m.quad((*a, SOFFIT_Z), (*b, SOFFIT_Z), (*b, top), (*a, top), STONE)
        w = m.wall(a, b)
        w.box(w.length / 2, DECK, w.length, .5, top - DECK, STONE, out=-.27)
    m.cap(ring, DECK, ROOF)
    m.quad(*[(*p, SOFFIT_Z) for p in ring[::-1]], SOFFIT)
    # Louvered slots in the stone returns beside the passage.
    w = m.wall(*((ring[2], ring[3]) if gap > 0 else (ring[0], ring[1])))
    for s in (2.9, w.length - 2.9):
        if m.detail:
            for i in range(17):
                w.panel(s, 14 + 2.7 * i, 3.7, .85 if i % 4 else 1.25, DARK, .04)
        else:
            for i in range(9):
                w.panel(s, 14.3 + 5.1 * i, 3.7, 2.1, DARK, .04)


def pier(m, x, y, i):
    r = .98
    if m.detail:
        c = .42
        ring = [(x - r + c, y - r), (x + r - c, y - r), (x + r, y - r + c), (x + r, y + r - c),
                (x + r - c, y + r), (x - r + c, y + r), (x - r, y + r - c), (x - r, y - r + c)]
        m.prism(ring, .06, SOFFIT_Z, PIER[i % 3], cap=False)
    else:
        m.box(x, y, .06, 2 * r, 2 * r, SOFFIT_Z - .06, PIER[i % 3], top=False, bottom=False)


def undercroft(m):
    ground = [tuple(p) for p in [[-22.4, -62.4], [-3.6, -62.2], [.9, -69.6], [3.2, -69.6], [7.4, -61.4], [23.7, -60.9],
                     [25.4, -39], [23.9, 6], [23.9, 8], [21.4, 32], [22.7, 55.3], [12.6, 55.2], [12.6, 59.1],
                     [-16, 58.4], [-16, 54.1], [-24.2, 53.9], [-25.5, 31.5], [-22.8, 6.8], [-24.1, -14],
                     [-21.2, -39]]]
    m.cap(ground, .05, pavers("a3a099"))
    if m.detail:
        for i in range(9):
            x = -18 + 4.5 * i
            m.quad((x - .5, -10.1, .08), (x + .5, -10.1, .08), (x + .5, 2.9, .08), (x - .5, 2.9, .08), "c9c7c0")
    for ring in (SOUTH, NORTH):
        for side in (0, 1):
            a, b = (ring[0], ring[3]) if side == 0 else (ring[1], ring[2])
            for i in range(7):
                t = (i + .22) / 6.44
                inset = 1.45 if side == 0 else -1.45
                pier(m, a[0] + (b[0] - a[0]) * t + inset, a[1] + (b[1] - a[1]) * t, i + side)
    for i, (x, y) in enumerate([(-6.3, -59.2), (9.9, -58.7), (-9.5, 51.6), (6.2, 52.0)]):
        pier(m, x, y, i)
    # Ground floor of the north slab, set back behind its columns.
    hall = [(-15.8, 9.6), (14.6, 10.5), (13.3, 50.6), (-17, 49.7)]
    m.prism(hall, .05, SOFFIT_Z, STONE, cap=False)
    for k in (1, 3):
        f = Facet(m, hall[k], hall[(k + 1) % 4])
        for i in range(6):
            u, v = (i + .1) / 6, (i + .9) / 6
            f.pane(u, v, .4, 9.8, DARK, .05)
            for z in (3, 5.4, 7.6) if m.detail else ():
                f.pane(u, v, z, z + .1, FRAME, .08)
            if i in (1, 4):
                f.pane(u + .02, (u + v) / 2, .6, 2.9, warm(VISION), .08)
    # A low flat canopy over the north loading side.
    canopy = [(-14.6, 52.8), (11.2, 53.6), (11.2, 57.7), (-14.6, 57.0)]
    m.prism(canopy, 4.0, 4.5, STONE, cap=ROOF)
    m.quad(*[(*p, 4.0) for p in canopy[::-1]], SOFFIT)
    for i in range(5):
        m.box(-14 + 6.15 * i, 56.6 + .16 * i, .05, .5, .5, 3.95, STONE, top=False, bottom=False)
    m.light(0, -4, 7.5, 13, "ffdca6")
    m.light(1, -62, 6, 11, "ffdca6")


def hull(m):
    count = len(TOP)
    gaps = {4, 5, 7 + len(WEST) + len(BOW), 8 + len(WEST) + len(BOW)}
    bow = set(range(len(WEST) - 1, len(WEST) + len(BOW)))
    stern = set(range(count - 3, count))
    lobby = set(range(7, len(WEST) + len(BOW) + 6))
    rows = []
    for z, up in zip(LOW, LOW[1:]):
        rows += [(z, z + 2.6, 1), (z + 2.6, up, 0)]
    for z, up in zip(HIGH, HIGH[1:]):
        rows += [(z, z + 2.15, 1), (z + 2.15, z + 4.3, 2), (z + 4.3, up, 0)]
    rows += [(60.35, 62.5, 1), (62.5, 64.65, 2), (64.65, 66.8, 0)]
    for i in range(count):
        j = (i + 1) % count
        f = Facet(m, FOOT[i], FOOT[j], TOP[i], TOP[j], 0 if i not in stern else SOFFIT_Z, HULL)
        full = i in gaps | bow | stern
        base = 0.05 if i in bow else SOFFIT_Z if full else DECK
        # Stacked bands follow the twist of a leaning pane. One tall quad would not.
        if i in stern or i in gaps:
            f.pane(0, 1, SOFFIT_Z, BAY, SPANDREL, 0)
        elif i in bow:
            f.pane(0, 1, SOFFIT_Z, BAY, glass(VISION), 0)
        f.pane(0, 1, 66.8, HULL, SPANDREL, 0)
        f.pane(0, 1, HULL - .75, HULL, WHITE, .12)
        cells = max(1, round(f.length / 2.2))
        for r, (z, up, kind) in enumerate(rows):
            if z < base - .1:
                continue
            f.pane(0, 1, z, up, (SPANDREL, glass(VISION), glass(PALE))[kind], 0)
            if kind:
                if full and i in gaps and z < 60 and kind == 1:
                    # The turquoise light well shows through the middle.
                    west = i < 7
                    first = i in (4, 7 + len(WEST) + len(BOW))
                    f.pane(.5 if first else .06, .94 if first else .5, z + .3, up - .15, TEAL, .05)
                    if chance("well", west, r) < .75:
                        f.pane(.06 if first else .7, .3 if first else .94, z + .3, up - .15, warm(VISION), .05)
                elif cells > 1:
                    group = max(1, cells // 3)
                    for c in range(0, cells, group):
                        if chance("hull", i, r, c) < (.34 if i in bow else .15):
                            f.pane((c + .08) / cells, (min(c + group, cells) - .08) / cells,
                                   z + .15, up - .15, warm(VISION), .06)
            if (m.detail and kind != 2) or (full and kind == 1):
                if m.detail and full and kind == 1:
                    f.shelf(0, 1, z - .06, .28, .13, WHITE)
                else:
                    f.pane(0, 1, z - .06, z + .07, LEDGE, .1)
        if m.detail:
            for c in range(0, cells, 1 if full else 2):
                u, w = c / cells, .035 / max(f.length, .5)
                f.pane(max(0, u - w), u + w, max(base, SOFFIT_Z), HULL - .75, FRAME, .07)
        if i in lobby:
            g = Facet(m, FOOT[i], FOOT[j], TOP[i] if i in bow else None, TOP[j] if i in bow else None, 0, HULL)
            sills = (.05, .9, 3.0, 5.1, 7.2, 9.3, SOFFIT_Z)
            for z, up in zip(sills, sills[1:]):
                g.pane(0, 1, z, up, glass(VISION), 0)
            for c, z in enumerate(sills[1:-1]):
                if m.detail:
                    g.pane(0, 1, z, z + .14, WHITE, .2)
                if chance("lobby", i, c) < .4:
                    g.pane(.1, .9, z + .25, min(z + 1.95, 10.8), warm(PALE), .04)
            if m.detail:
                for c in range(0, cells, 2):
                    g.pane(c / cells, c / cells + .1 / g.length, .05, SOFFIT_Z, FRAME, .08)
    # Close the lobby at the passage, and the hull above it.
    a, b = EAST[6], WEST[7]
    m.quad((*a, .05), (*b, .05), (*b, SOFFIT_Z), (*a, SOFFIT_Z), STONE)
    w = m.wall(a, b)
    w.panel(w.length / 2, .1, 9, 6.6, DARK, .05)
    w.panel(w.length / 2 - 2, .3, 3, 2.8, warm(VISION), .08)
    under = [WEST[6], EAST[7], EAST[8], EAST[9], WEST[4], WEST[5]]
    for i in range(1, 5):
        m.tri(*[(*p, SOFFIT_Z) for p in (under[0], under[i + 1], under[i])], SOFFIT)
    a, b, c, d = EAST[-1], HEEL[0], HEEL[1], WEST[0]
    m.quad(*[(*p, SOFFIT_Z) for p in (d, c, b, a)], SOFFIT)


def inset(ring, d):
    """Offset a convex-ish loop inward by moving each corner along its bisector."""
    out = []
    n = len(ring)
    for i in range(n):
        a, b, c = ring[i - 1], ring[i], ring[(i + 1) % n]
        u, v = hypot(b[0] - a[0], b[1] - a[1]), hypot(c[0] - b[0], c[1] - b[1])
        p = (-(b[1] - a[1]) / u, (b[0] - a[0]) / u)
        q = (-(c[1] - b[1]) / v, (c[0] - b[0]) / v)
        k = d / max(.35, 1 + p[0] * q[0] + p[1] * q[1])
        out.append((b[0] + (p[0] + q[0]) * k, b[1] + (p[1] + q[1]) * k))
    return out


def roof(m):
    outer = WEST + BOW[:1] + [(2.05, -68.3)] + BOW[3:] + EAST + STERN
    inner = inset(outer, 1.05)
    for i in range(len(outer)):
        j = (i + 1) % len(outer)
        a, b, c, d = outer[i], outer[j], inner[j], inner[i]
        m.quad((*a, HULL), (*b, HULL), (*c, HULL - .12), (*d, HULL - .12), "e6e5df")
        m.quad((*c, HULL_DECK), (*d, HULL_DECK), (*d, HULL - .12), (*c, HULL - .12), ROOF)
    # The open plant well between the skylight and the north penthouse.
    well = [(-7.3, 13.3), (5.4, 13.3), (5.4, 31.3), (-7.3, 31.3)]
    m.cap(inner, HULL_DECK, ROOF, [well[::-1]])
    for a, b in zip(well, well[1:] + well[:1]):
        m.quad((*b, DECK), (*a, DECK), (*a, HULL_DECK), (*b, HULL_DECK), "aeb0ac")
    m.cap(well, DECK, "7f8482")
    m.box(-1.2, 24, DECK, 5.0, 14.5, 3.2, "a4a8a5")
    for x in (-4.85, 3.05):
        m.box(x, 19.2, DECK, 4.1, 6.9, 7.65, PLANT, top="c3c6c3")
        m.column(x, 19.2, 68.05, 1.65, .5, "8b9190", 16 if m.detail else 8, cap="3b4143")
        if m.detail:
            for a, b in ((3.0, .28), (.28, 3.0)):
                m.box(x, 19.2, 68.56, a, b, .05, "a9afad", bottom=False)
            for i in range(2):
                m.box(x, 19.2, 64.4 + 1.8 * i, 4.2, 7.0, .12, "8b9190", top=False, bottom=False)
    # Penthouses, with their heights from the survey.
    for x, y, a, b, top in ((2.1, 35.3, 5.2, 7.2, 69.8), (-3.2, 35.6, 2.2, 6.4, 69.3), (.3, -22.4, 11.6, 12.8, 69.85),
                            (4.0, -44.5, 5.4, 8.2, 69.85)):
        m.box(x, y, HULL_DECK, a, b, top - HULL_DECK, "cfcfc9", top="dededa", bottom=False)
    for x, y, a, b, h in ((3.2, -25.6, 2, 1.7, 1.0), (-3.5, -27.2, 1.3, 1.2, .9), (3.4, -46, 1.7, 1.4, 1.0)):
        m.box(x, y, 69.85, a, b, h, PLANT, bottom=False)
    if m.detail:
        for x, y, a, b, h in ((-6.8, -33.6, 5.2, 1.2, 1.6), (4.6, -33.6, 1.5, 1.2, 1.2), (4.7, -37, 1.2, 1.6, 1.3),
                              (-3.4, -37.5, 1.2, 1.1, .8), (1.0, -49.8, .9, 3.1, 1.0), (-.6, -45.4, .8, 1.3, .8),
                              (6.6, -11.3, 6.4, .8, 1.9), (4.6, 8.6, 6.6, .5, 1.1)):
            m.box(x, y, HULL_DECK, a, b, h, PLANT, bottom=False)
    # Skylight over the round light well.
    sky = glass("5da7b3")
    n = 20 if m.detail else 12
    m.column(0, 0, HULL_DECK, 3.35, .8, ROOF, n, cap=False)
    m.column(0, 0, 67.45, 3.1, 4.4, sky, n, 2.95, cap=False)
    m.dome(0, 0, 71.85, 2.95, 1.8, sky, n, 5 if m.detail else 3)
    m.box(-.6, 5.4, HULL_DECK, 4.2, 6.0, .35, sky, bottom=False)
    if m.detail:
        for i in range(6):
            a = tau * i / 6
            m.beam((3.14 * cos(a), 3.14 * sin(a), 67.45), (2.99 * cos(a), 2.99 * sin(a), 71.85), .06, WHITE, 3)
        for z in (69.6, 71.75):
            m.column(0, 0, z, 3.12, .14, WHITE, n, cap=False)


def build(m):
    undercroft(m)
    slab(m, SOUTH, 1)
    slab(m, NORTH, -1)
    end(m, SOUTH, -1)
    end(m, NORTH, 1)
    bay(m, "se", [(20.85, -59.5), (20.07, -15.5)], [(22.4, -59.5), (24.0, -39), (20.95, -15.5)], 60.35, 1)
    bay(m, "ne", [(19.6, 8.6), (18.1, 53.8)], [(22.5, 8.6), (19.95, 32), (21.3, 53.9)], 58.25, 0)
    bay(m, "nw", [(-21.65, 52.4), (-20.5, 7.5)], [(-22.9, 52.4), (-24.1, 31.5), (-21.45, 7.5)], 58.25, 1)
    bay(m, "sw", [(-19.2, -14.5), (-17.5, -60.8)], [(-22.7, -14.5), (-19.8, -39), (-21.15, -60.9)], 60.35, 0)
    hull(m)
    roof(m)
    m.faces.sort(key=lambda f: f[3])        # grouped by paint, the file packs smaller
