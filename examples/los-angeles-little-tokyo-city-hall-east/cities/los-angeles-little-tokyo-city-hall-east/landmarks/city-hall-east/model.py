"""James K. Hahn City Hall East, 1972: a deep precast window grid on tall legs.

Main Street and the bridge to City Hall are on the negative Y side. Zero is the
Main Street plaza. Heights and extents follow the federal lidar.
"""
from math import cos, pi, radians, sin
from zlib import crc32

from art import ashlar, edges, glass, metal, rectangle, warm, window

HALF = 28.32                      # outer face of the grid and roof parapet
PLACE = dict(
    name="James K. Hahn City Hall East",
    at=[-118.24184691, 34.0530955],
    angle=-127.95,
    group="attraction",
    view=[0, -4, 40, 17.55, 60, 158],
    detail=60,
    replace=[[-28.4, -28.4, 28.4, 28.4]],
    lot=dict(ground=[-29.5, -29.5, 29.5, 29.5], surface="plaza"),
)

CAST = "d3cdc0"                   # precast concrete
FRAME = "dad4c7"
SPLAY = "cbc4b6"
HOOD = "b0a99c"
SILL = "d8d2c5"
JOINT = "8d877c"
SOFFIT = "a59f93"
GRANITE = ashlar("aaa59d")
BLANK = "6d675f"                  # plain panel in place of the entrance mosaic
DARK = metal("33373a")
PANE = glass("2f3a42")
ROOMS = (warm("35414a"), window("35414a"))
DECK = "b9c0c4"
PLANT = "c2c8ca"
PAD = "c9b69d"
MARK = "e8e2d8"

CUT = .45                         # small diagonal corner
BAYS, ROWS = 18, 15
RUN = 2 * (HALF - CUT)
BAY, RISE = RUN / BAYS, 4.27
UNDER, FIRST, HEAD = 9.4, 10.05, 74.1
RAIL, TERRACE = 75.85, 74.6       # lower parapet and the setback behind it
LID, ROOF, TOP = 77.4, 79.1, 80.3


def busy(face, i, j):
    """Rooms in use at night. Offices light in short runs on uneven floors."""
    group = crc32(f"room/{face}/{j}/{(i + j) // 2}".encode()) % 100
    single = crc32(f"{face}:{j}:{i}".encode()) % 100
    return group < (16 if (j * 7 + face * 5) % 11 < 4 else 8) or single < 5


def ring(h, c=0):
    if not c:
        return rectangle(0, 0, 2 * h, 2 * h)
    return [(-h + c, -h), (h - c, -h), (h, -h + c), (h, h - c), (h - c, h), (-h + c, h), (-h, h - c), (-h, -h + c)]


def parapet(m, outer, inner, floor, z, top, tint, back):
    m.sides(outer, z, outer, top, tint)
    m.sides(inner[::-1], floor, inner[::-1], top, back)
    for (a, b), (c, d) in zip(edges(outer), edges(inner)):
        m.quad((*a, top), (*b, top), (*d, top), (*c, top), tint)


def grid(m):
    """Fifteen floors of coffered windows on four identical faces."""
    outline = ring(HALF, CUT)
    walls = m.walls(outline)
    m.sides(outline, UNDER, outline, FIRST, CAST)
    m.cap(outline[::-1], UNDER, SOFFIT)
    parapet(m, outline, ring(HALF - .35, CUT), TERRACE, HEAD, RAIL, CAST, SPLAY)
    for w in walls[1::2]:
        w.panel(w.length / 2, FIRST, w.length, HEAD - FIRST, FRAME, 0)
    lip, half, deep = .17, .93, -1.0
    for face, w in enumerate(walls[::2]):
        for j in range(ROWS):
            z = FIRST + j * RISE
            for i in range(BAYS):
                s = (i + .5) * BAY
                room = ROOMS[(i * 3 + j + face) % 4 == 0] if busy(face, i, j) else PANE
                if m.detail:
                    a, b, lo, hi = s - BAY / 2 + lip, s + BAY / 2 - lip, z + lip, z + RISE - lip
                    p = [w.pt(a, lo), w.pt(b, lo), w.pt(b, hi), w.pt(a, hi)]
                    q = [w.pt(s - half, z + .62, deep), w.pt(s + half, z + .62, deep),
                         w.pt(s + half, z + 3.22, deep), w.pt(s - half, z + 3.22, deep)]
                    for k, tint in enumerate((SILL, SPLAY, HOOD, SPLAY)):
                        n = (k + 1) % 4
                        m.quad(p[k], p[n], q[n], q[k], tint)
                    m.quad(*q, room)
                    # The lip of each panel meets its neighbor at a dark joint.
                    w.panel(s, z, BAY - 2 * lip, lip, FRAME, 0)
                    w.panel(s, z + RISE - lip, BAY - 2 * lip, lip, FRAME, 0)
                else:
                    w.panel(s, z + .7, 1.7, 2.4, room, .05)
        if m.detail:
            for i in range(BAYS + 1):
                a, b = max(0, i * BAY - lip), min(RUN, i * BAY + lip)
                w.panel((a + b) / 2, FIRST, b - a, HEAD - FIRST, FRAME, 0)
                w.panel(min(max(i * BAY, .03), RUN - .03), FIRST, .055, HEAD - FIRST, JOINT, .02)
            for j in range(ROWS + 1):
                w.panel(RUN / 2, FIRST + j * RISE - .027, RUN, .055, JOINT, .025)
        else:
            w.panel(RUN / 2, FIRST, RUN, HEAD - FIRST, SPLAY, 0)
            for j in range(ROWS):
                w.panel(RUN / 2, FIRST + j * RISE + 3.22, RUN, .82, HOOD, .03)
            for i in range(BAYS + 1):
                w.panel(min(max(i * BAY, .18), RUN - .18), FIRST, .36, HEAD - FIRST, FRAME, .06)


def crown(m):
    """A shadowed top floor under the broad roof band."""
    inner = ring(HALF - 2.3)
    m.cap(ring(HALF - .35, CUT), TERRACE, SOFFIT)
    m.sides(inner, TERRACE, inner, LID, PANE)
    for face, w in enumerate(m.walls(inner)):
        n = 18
        for i in range(n):
            if busy(face, i, 16):
                w.panel((i + .5) * w.length / n, TERRACE + .9, w.length / n - .3, 1.5, ROOMS[0], .05)
            if m.detail:
                w.box(i * w.length / n, TERRACE, .16, .2, LID - TERRACE, DARK, .05)
    edge = ring(HALF)
    m.cap(edge[::-1], LID, SOFFIT)
    lining = ring(HALF - .4)
    parapet(m, edge, lining, ROOF, LID, TOP, CAST, SPLAY)
    m.cap(lining, ROOF, DECK)
    if m.detail:
        for w in m.walls(edge):
            for i in range(1, 9):
                w.panel(i * w.length / 9, LID, .05, TOP - LID, HOOD, .02)


def penthouse(m):
    """Sloped plant screen on short piers, open fan deck and helipad."""
    low, high = ring(19.55), ring(19.0)
    base, deck, top = 80.05, 84.35, 85.6
    m.prism(ring(18.4), ROOF, base, "5d6265", cap=False)
    m.sides(low, base, high, top, PLANT)
    m.cap(low[::-1], base, SOFFIT)
    lining = ring(18.65)
    m.sides(lining[::-1], deck, lining[::-1], top, SPLAY)
    for (a, b), (c, d) in zip(edges(high), edges(lining)):
        m.quad((*a, top), (*b, top), (*d, top), (*c, top), FRAME)
    m.cap(lining, deck, DECK)
    for w in m.walls(low) if m.detail else ():
        for i in range(14):
            w.box(.25 + (w.length - .5) * i / 13, ROOF, .4, .5, base - ROOF, CAST, -.3)
        for i in range(1, 6):
            s = w.length * i / 6
            m.quad(w.pt(s - .03, base, .02), w.pt(s + .03, base, .02),
                   w.pt(s + .03, top, -.53), w.pt(s - .03, top, -.53), HOOD)
    # Helipad: painted outline and a triangle pointing north, with no lettering.
    m.box(2.15, 0, deck, 23.7, 28, .9, "a39a8b", top=PAD, bottom=False)
    z = deck + .94
    a = b = 8.3
    for x, y, w, d in ((0, -b, 2 * a, .4), (0, b, 2 * a, .4), (-a + .2, 0, .4, 2 * b - .4), (a - .2, 0, .4, 2 * b - .4)):
        m.quad(*[(*p, z) for p in rectangle(2.15 + x, y, w, d)], MARK)
    north = radians(90 - PLACE["angle"])
    m.tri(*[(2.15 + r * cos(north + t), r * sin(north + t), z) for r, t in ((4.4, 0), (4.6, 2.2), (4.6, -2.2))], MARK)
    # Four pairs of cooling fans on the side away from First Street.
    n = 14 if m.detail else 6
    for y in (13.7, 5.35, -5.3, -13.7):
        m.box(-13.35, y, deck, 7.0, 3.7, .3, "9da5a8", bottom=False)
        for x in (-15.1, -11.6):
            m.column(x, y, deck + .3, 1.4, .3, "8a9396", n, cap="3c4347")
            if m.detail:
                for a in range(2):
                    c, s = cos(a * pi / 2), sin(a * pi / 2)
                    m.beam((x - 1.3 * c, y - 1.3 * s, deck + .66), (x + 1.3 * c, y + 1.3 * s, deck + .66), .06, DARK, 4)
                m.column(x, y, deck + .6, .3, .14, PLANT, 8)


def aerials(m):
    """Radio masts on the screen, with the equipment around the roof."""
    n = 5 if m.detail else 3
    masts = [(-19.35, y, 86.5) for y in (13.9, 9.2, 6.6, .7)]
    masts += [(x, 19.35, 86.3) for x in (1.2, 6.6, 12.0)] + [(18.9, 14.6, 86.6), (19.5, -14.6, 86.0)]
    for x, y, top in masts:
        m.beam((x, y, 82.3), (x, y, top), .09, DARK, n)
        if m.detail:
            bx, by = (x - (.5 if x > 0 else -.5), y) if abs(x) > abs(y) else (x, y - .5)
            m.beam((x, y, 83), (bx, by, 83), .05, DARK, 4)
            for d in (-.45, .45):
                p = (x, y + d) if abs(x) > abs(y) else (x + d, y)
                m.beam((*p, 84.4), (*p, top - .35), .045, MARK, 4)
            q = ((x, y - .5), (x, y + .5)) if abs(x) > abs(y) else ((x - .5, y), (x + .5, y))
            m.beam((*q[0], 85), (*q[1], 85), .04, DARK, 4)
    for i in range(12 if m.detail else 4):
        x = -4 + i * (22 / (11 if m.detail else 3))
        m.beam((x, -19.6, 82.6), (x, -19.6, 85.1), .06, DARK, n)
    m.beam((-4, -19.55, 83.3), (18, -19.55, 83.3), .06, DARK, n)
    # Window-washing carriage over the Main Street parapet corner.
    m.box(15.6, -24.3, ROOF + .3, 3.6, 2.2, 1.7, metal("7c8284"))
    m.box(14.6, -26.4, ROOF + 1.6, 4.4, .7, .9, metal("8f9698"))
    # Low units on the Los Angeles Street side.
    for x, y, w, d, h in ((.5, 23.6, 2.8, 2.5, 2), (4.0, 23.6, 2.6, 2.4, 2),
                          (7.6, 23, 2.5, 1.0, 1.5), (10.2, 24, 2.8, 1.0, 1.7), (12.8, 23, 2.4, 1.0, 1.5)):
        m.box(x, y, ROOF, w, d, h, metal("9aa3a6"), bottom=False)


def street(m):
    """Seven legs a side in front of the recessed granite lobby."""
    h = HALF - .95
    step = RUN / 6
    spots = {(round(a, 3), round(b, 3)) for k in range(7) for t in (-RUN / 2 + k * step,)
             for a, b in ((t, -h), (t, h), (-h, t), (h, t)) if abs(t) < h - 1}
    spots |= {(x, y) for x in (-h, h) for y in (-h, h)}
    for x, y in sorted(spots):
        corner = abs(abs(x) - abs(y)) < .1
        w, d = (1.5, 1.5) if corner else (1.1, 1.8) if abs(y) > abs(x) else (1.8, 1.1)
        m.prism(rectangle(x, y, w, d), 0, UNDER, CAST, cap=False)
    core = 21.0
    lobby = ring(core)
    m.sides(lobby, 0, lobby, UNDER, GRANITE)
    for face, w in enumerate(m.walls(lobby)):
        mid = core
        if face % 2 == 0:
            # Entrance: doors under a plain framed panel. The mosaic is left out.
            w.panel(mid, .05, 12.8, 3.3, DARK, .05)
            for i in range(8):
                w.panel(mid - 5.6 + i * 1.6, .15, 1.4, 3.05, ROOMS[0] if i not in (2, 6) else PANE, .1)
            w.box(mid, 3.5, 12.8, .4, 5.4, DARK, .05)
            w.panel(mid, 3.65, 12.3, 5.1, BLANK, .3)
            spots = (-15.5, -11, 11, 15.5)
        else:
            spots = (-15.5, -9.3, -3.1, 3.1, 9.3, 15.5)
        for i, s in enumerate(spots):
            w.panel(mid + s, .5, 2.9, 6.8, ROOMS[0] if (i + face) % 3 == 1 else PANE, .06)
            if m.detail:
                for d in (-.75, .75):
                    w.panel(mid + s + d, .5, .08, 6.8, DARK, .1)
                w.panel(mid + s, 3.6, 2.9, .12, DARK, .11)
        if m.detail:
            for z in (2.35, 4.7, 7.05):
                w.panel(mid, z, 2 * core, .03, JOINT, .015)
    for x, y in ((-10, -24.6), (0, -24.6), (10, -24.6), (-10, 24.6), (0, 24.6), (10, 24.6)):
        m.light(x, y, .3, 5.5, "ffd6a0")


def bridge(m):
    """Enclosed walkway over Main Street, ending just short of City Hall."""
    near, far, x = -HALF + .1, -68.1, 3.05
    mid, length = (near + far) / 2, near - far
    m.box(0, mid, 9.6, 2 * x + .3, length, .8, CAST)
    m.box(0, mid, 10.4, 2 * x - .2, length, 2.1, SPLAY, bottom=False)
    m.box(0, mid, 12.5, 2 * x + .1, length, .2, FRAME)
    m.box(0, mid, 12.7, 2 * x - .5, length, 1.95, PANE, top=False, bottom=False)
    m.box(0, mid, 14.65, 2 * x + .1, length, .65, CAST, top="c5c1b8")
    for side in (-1, 1):
        a, b = (far, near) if side > 0 else (near, far)
        w = m.wall((side * (x - .25), a), (side * (x - .25), b))
        n = 12
        for i in range(n):
            if i % 5 == 2:
                w.panel((i + .5) * length / n, 12.75, length / n - .3, 1.85, ROOMS[0], .04)
            if m.detail:
                w.box(i * length / n, 12.7, .22, .3, 1.95, CAST, .08)


def build(m):
    street(m)
    grid(m)
    crown(m)
    penthouse(m)
    aerials(m)
    bridge(m)
