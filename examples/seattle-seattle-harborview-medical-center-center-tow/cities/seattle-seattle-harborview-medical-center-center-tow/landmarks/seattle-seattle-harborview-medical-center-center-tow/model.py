"""The 1931 Center Wing and tower of Harborview Medical Center, Seattle.

Ninth Avenue is on the negative Y side. Local X runs north along the building.
"""
from math import cos, pi, sin, tau

from art import (ashlar, brick, clear_glass, glass, metal, pavers, rectangle,
                 shingle, standing_seam, warm)

W8, W9, W10, T = 41.7, 36.5, 26.65, 8.4       # half lengths of each tier
ENTRY = [[-41.85, -8.5], [-7.2, -8.5], [-7.2, -20.1], [7.2, -20.1], [7.2, -8.5],
         [41.85, -8.5], [41.85, 8.4], [7.3, 8.4], [7.3, 11.9], [-7.3, 11.9],
         [-7.3, 8.4], [-41.85, 8.4]]
PLACE = dict(name="Harborview Center Tower", at=[-122.323766979, 47.603994273],
             angle=121.5, group="attraction", view=[0, -2, 26, 18.45, 57, -92],
             detail=60,
             replace=[[[-41.7, -7.5], [-8.4, -7.7], [-8.4, -8.4], [-5.9, -8.4],
                       [-5.9, -19.9], [5.9, -19.9], [5.9, -8.4], [8.4, -8.4],
                       [8.4, -7.7], [41.7, -7.5], [41.7, 7.5], [6.3, 7.7],
                       [6.3, 11], [-6.3, 11], [-6.3, 7.7], [-41.7, 7.5]]],
             lot=dict(ground=ENTRY, surface="plaza"))

BUFF = brick("c9ae86")
PIER = brick("d6bd96")
WEAVE = brick("a98c68")
CREAM = ashlar("e6dac0")
SHADE = ashlar("c9b999")
GRANITE = ashlar("a9a59c")
ROOF = ashlar("b9b7b0")
GRAVEL = ashlar("a5a49d")
TILE = shingle("d3c6a0")
FLUTE = "d2c4a6"
REED = "ece1c9"
COPPER = standing_seam("5f9583")
GREEN = metal("55796f")
DARK = metal("3b3d3c")
MARBLE = metal("2b2a2c")
SASH = metal("c8c6bb")
PLANT = "b7b4aa"
STAFF = metal("c9c6ba")
GLASS = glass("46535d")
LIT = warm("a99773")

STOREY = 3.8
SILL = 1.95
HEAD = 2.0


def tier(m, half, y0, y1, z, roof, top, paint=BUFF, lid=ROOF):
    """A block with a real parapet standing around its roof."""
    outer = [(-half, y0), (half, y0), (half, y1), (-half, y1)]
    t = .45
    inner = [(-half+t, y0+t), (half-t, y0+t), (half-t, y1-t), (-half+t, y1-t)]
    m.prism(outer, z, top, paint, cap=False)
    m.cap(outer, top, CREAM, [inner[::-1]])
    m.sides(inner[::-1], roof, inner[::-1], top, SHADE)
    m.cap(inner, roof, lid)


def occupied(face, bay, floor):
    """About one room in eight, scattered without diagonal runs."""
    n = (face*73856093) ^ (bay*19349663) ^ (floor*83492791)
    return ((n*2654435761 & 0xffffffff) >> 16) % 100 < 13


def pane(m, wall, s, z, w, h, on, out=.05):
    wall.panel(s, z, w, h, LIT if on else GLASS, out)
    if m.detail:
        wall.panel(s, z-.15, w+.14, .15, CREAM, out+.03)
        wall.panel(s, z+h*.36, w, .08, SASH, out+.03)
        if w > 1:
            wall.panel(s, z, .08, h, SASH, out+.04)


def pier(m, wall, s, z, w, top, out, paint=PIER):
    """Three exposed sides. The buried back and foot are left out."""
    a, b = s-w/2, s+w/2
    wall.panel(s, z, w, top-z, paint, out)
    m.quad(wall.pt(a, z, 0), wall.pt(a, z, out), wall.pt(a, top, out), wall.pt(a, top, 0), paint)
    m.quad(wall.pt(b, z, out), wall.pt(b, z, 0), wall.pt(b, top, 0), wall.pt(b, top, out), paint)
    m.quad(wall.pt(a, top, out), wall.pt(b, top, out), wall.pt(b, top, 0), wall.pt(a, top, 0), CREAM)


def roundel(m, wall, s, z, w):
    """Cream cornice block with the round tenth floor window and plain rays."""
    wall.panel(s, z-1.0, w, 2.35, CREAM, .07)
    n = 10 if m.detail else 6
    c = wall.pt(s, z, .12)
    ring = [wall.pt(s+.43*cos(tau*i/n), z+.43*sin(tau*i/n), .12) for i in range(n)]
    for a, b in zip(ring, ring[1:]+ring[:1]):
        m.tri(c, a, b, DARK)
    if m.detail:
        for i in range(8):
            a = tau*(i+.5)/8
            m.wire(wall.pt(s+.52*cos(a), z+.52*sin(a), .13),
                   wall.pt(s+.88*cos(a), z+.88*sin(a), .13), .045, SHADE)


def bays(m, wall, face, start, end, n, floors, top, base, crown=False, blank=(), skip=()):
    """Evenly spaced windows with vertical piers between the bays."""
    step = (end-start)/n
    for i in range(n):
        s = start+(i+.5)*step
        if m.detail:
            # The woven spandrels sit one shade darker than the piers.
            wall.panel(s, base, step-.7, top-base-(2.6 if crown else .8), WEAVE, .02)
        if i not in blank:
            for f in floors:
                if (i, f) not in skip:
                    pane(m, wall, s, SILL+f*STOREY, step-.98, HEAD, occupied(face, i+int(start), f))
        if crown and i not in blank:
            roundel(m, wall, s, 40.0, step-.74)
        elif crown:
            wall.panel(s, 39.0, step-.74, 2.35, CREAM, .07)
        elif m.detail:
            wall.panel(s, top-.8, step-.74, .7, CREAM, .07)
    for i in range(n+1):
        pier(m, wall, start+i*step, base, .76, top, .32)


def slot(m, wall, face, s, floors):
    """The solitary deep window in each wide end bay."""
    for f in floors:
        z = SILL+f*STOREY
        if m.detail:
            wall.panel(s, z-.12, 1.14, HEAD+.3, DARK, .03)
        pane(m, wall, s, z, .86, HEAD-.1, occupied(face, int(s)+5, f), .07)


def long_side(m, back):
    """One street or garden elevation, stepping down from the tower."""
    low = 1 if back else 0
    base = 1.55
    face = 5 if back else 0

    def wall(y):
        return m.wall((60, y), (-60, y)) if back else m.wall((-60, y), (60, y))

    for side in (-1, 1):
        def span(a, b):
            return sorted((60+side*a, 60+side*b))
        # Tenth floor range: three rooms, a blank stair bay, then two rooms.
        w = wall(7.7 if back else -7.7)
        a, b = span(T+.38, 23.95)
        blank = (3,) if side < 0 else (2,)
        bays(m, w, face+side+1, a, b, 6, range(low, 10), 41.7, base, True, blank)
        slot(m, w, face+side+1, 60+side*25.3, range(low, 10))
        # Ninth and eighth floor ranges stand slightly behind.
        w = wall(7.3 if back else -7.3)
        a, b = span(W10+.38, W9-.38)
        bays(m, w, face+side+1, a, b, 4, range(low, 9), 36.9, base)
        a, b = span(W9+.38, W8-.38)
        bays(m, w, face+side+1, a, b, 2, range(low, 8), 32.4, base)


def shaft_front(m):
    """The full height front of the tower, with its five central bays."""
    w = m.wall((-T, -T), (T, -T))
    entrance = {(i, 0) for i in range(5)}
    bays(m, w, 11, 2.72, 2*T-2.72, 5, range(12), 46.4, 1.55, skip=entrance)
    for s in (1.36, 2*T-1.36):
        slot(m, w, 11, s, range(12))


def shaft_back(m):
    # A shallow service bay rises to the tenth floor and hides the tower foot.
    ring = [(-6.25, T), (6.25, T), (6.25, 10.75), (-6.25, 10.75)]
    m.prism(ring, -1.5, 40.9, BUFF, cap=CREAM)
    w = m.wall((6.25, 10.75), (-6.25, 10.75))
    bays(m, w, 13, .5, 12, 5, range(1, 10), 40.4, 1.55)
    w = m.wall((T, T), (-T, T))
    bays(m, w, 12, 2.72, 2*T-2.72, 5, (10, 11), 46.4, 41)
    for s in (1.06, 2*T-1.06):
        slot(m, w, 12, s, range(2, 10, 2))


def lantern(m):
    """Fluted tower crown, tile pyramid, flame finial, flag and aerials."""
    # Below the ledge the shaft is a little wider than above it.
    m.box(0, 0, -1.5, 2*T, 2*T, 51.2, BUFF, top=CREAM, bottom=False)
    u = 8.08
    tier(m, u, -u, u, 49.7, 53.7, 54.8)
    for j, wall in enumerate(m.walls(rectangle(0, 0, 2*T, 2*T))):
        half = T
        if j in (1, 3):
            # The sides clear the wings and carry three rooms on two floors.
            step = 3.8
            for i in range(3):
                for f in (10, 11):
                    pane(m, wall, half+(i-1)*step, SILL+f*STOREY+.35, 1.5, HEAD-.1, occupied(14+j, i, f))
            for i in range(4):
                pier(m, wall, half+(i-1.5)*step, 41.9, .76, 46.4, .3)
        wall.panel(half, 46.4, 11.9, .55, CREAM, .34)
    for wall in m.walls(rectangle(0, 0, 2*u, 2*u)):
        s = u
        # The terra cotta flutes run between brick corners. T-u is .32 m.
        wall.panel(s, 46.95, 11.6, 7.15, FLUTE, .36)
        for i in range(6):
            t = s+(i-2.5)*2.27
            pier(m, wall, t, 46.95, .8, 54.95, .56, REED)
            if m.detail and i < 5:
                for d in (-.42, 0, .42):
                    wall.panel(t+1.135+d, 47.2, .17, 6.5, REED, .42)
        if m.detail:
            wall.panel(s, 54.1, 11.6, .55, CREAM, .4)
            for t in (1.05, 2*u-1.05):
                wall.panel(t, 53.7, 1.9, .28, CREAM, .05)
    # The pyramid stands on a low vented attic, well inside the parapet.
    m.box(0, 0, 53.7, 12.3, 12.3, 2.35, SHADE, top=False, bottom=False)
    eaves = rectangle(0, 0, 12.9, 12.9)
    m.prism(rectangle(0, 0, 12.9, 12.9), 56.05, 56.3, CREAM, cap=False, bottom=True)
    m.prism(eaves, 56.3, 60.25, TILE, roof=rectangle(0, 0, 1.9, 1.9))
    if m.detail:
        for wall in m.walls(rectangle(0, 0, 12.3, 12.3)):
            wall.row(9, 54.35, 1.1, .72, DARK, .4, .04)
        for (x, y), (p, q) in zip(eaves, rectangle(0, 0, 1.9, 1.9)):
            m.beam((x, y, 56.33), (p, q, 60.28), .11, CREAM, 4)
    # Copper flame on a ring of small posts.
    m.box(0, 0, 60.25, 2.0, 2.0, .3, COPPER, bottom=False)
    m.box(0, 0, 60.55, 1.15, 1.15, 1.05, DARK, top=False, bottom=False)
    if m.detail:
        for x in (-.72, 0, .72):
            for y in (-.72, 0, .72):
                if x or y:
                    m.box(x, y, 60.55, .2, .2, 1.05, COPPER, top=False, bottom=False)
    m.box(0, 0, 61.6, 1.9, 1.9, .22, COPPER)
    m.column(0, 0, 61.82, .82, 1.15, COPPER, 8, .6, False, pi/8)
    m.column(0, 0, 62.97, .6, 1.2, COPPER, 8, 0, False, pi/8)
    if m.detail:
        for i in range(4):
            a = pi/4+i*pi/2
            x, y = .72*cos(a), .72*sin(a)
            m.column(x, y, 61.82, .24, 1.35, COPPER, 4, 0, False)
    # The laser survey caught the flag flying south from the west parapet.
    m.beam((4.75, 7.2, 53.7), (4.75, 7.2, 66.3), .1, STAFF, 5)
    flag(m)
    for x, y, top in ((-6.9, -5.7, 58.5), (-6.9, 1.8, 57.4), (-6.7, 6.2, 57.2), (6.3, -6.6, 56.7)):
        m.wire((x, y, 53.7), (x, y, top), .05, STAFF)


def flag(m):
    """Plain cloth stripes, drawn on both faces."""
    n = 7 if m.detail else 3
    x0, x1, xm = 4.65, 1.35, 3.25
    for i in range(n):
        z0, z1 = 63.9+1.9*i/n, 63.9+1.9*(i+1)/n
        tint = "b8443f" if i % 2 == 0 else "eee9dc"
        for (a, ya), (b, yb) in (((x0, 7.2), (xm, 7.5)), ((xm, 7.5), (x1, 7.25))):
            q = [(a, ya, z0), (b, yb, z0), (b, yb, z1), (a, ya, z1)]
            m.quad(*q, tint)
            m.quad(*q[::-1], tint)
    for d in (.03, -.03):
        q = [(x0, 7.2+d, 64.85), (xm, 7.5+d, 64.85), (xm, 7.5+d, 65.8), (x0, 7.2+d, 65.8)]
        m.quad(*(q[::-1] if d > 0 else q), "35496f")


def terraces(m):
    """Glazed solariums at the setbacks, plant and guard rails."""
    for side in (-1, 1):
        for x, w, y, z, h, faces in ((28.15, 3.0, 11.4, 35.3, 5.0, 3),
                                     (31.35, 3.4, 10.4, 35.3, 3.2, 3),
                                     (38.45, 3.9, 9.6, 31.5, 3.2, 3)):
            m.box(side*x, 0, z, w, y, h, PIER, top=ROOF, bottom=False)
            a, b = side*(x+w/2), y/2
            wall = m.wall((a, -b), (a, b)) if side > 0 else m.wall((a, b), (a, -b))
            for i in range(faces):
                s = y*(i+.5)/faces
                pane(m, wall, s, z+.75, y/faces-.65, 1.85, occupied(17, i, int(x)))
        # Lift and fan housings on the tenth floor roof.
        x = -17.65 if side < 0 else 16.7
        m.box(x, 1.8, 41.2, 5.5, 6.9, 3.0, PLANT, bottom=False)
        if m.detail:
            for dx, y, w, d, h in ((-5.0, -3.9, 2.2, 1.6, 1.5), (4.4, -4.3, 1.7, 1.7, 1.2),
                                   (6.6, 3.1, 1.5, 2.3, .9), (.6, -4.4, 2.6, 1.3, .8)):
                m.box(x+side*dx, y, 41.2, w, d, h, "9d9f99", bottom=False)
            for half, end, y, z in ((W9, W10, 7.1, 36.9), (W8, W9, 7.1, 32.7)):
                path = [(side*(end+.3), -y), (side*(half-.2), -y), (side*(half-.2), y), (side*(end+.3), y)]
                for lift in (.55, 1.05):
                    for a, b in zip(path, path[1:]):
                        m.wire((*a, z+lift), (*b, z+lift), .035, STAFF)
                for p in path:
                    m.wire((*p, z), (*p, z+1.05), .035, STAFF)


def entry(m):
    """Marble portal below the later vaulted canopy."""
    w = m.wall((-T, -T), (T, -T))
    s = T
    w.box(s, -.2, 7.4, .8, 5.0, GRANITE, .35)
    w.panel(s, .05, 5.9, 3.55, MARBLE, .78)
    w.panel(s, 3.65, 5.9, .85, CREAM, .8)
    for i, t in enumerate((-2.05, -.7, .7, 2.05)):
        w.panel(s+t, .1, 1.12, 2.55, LIT if i in (1, 2) else GLASS, .82)
        if m.detail:
            w.panel(s+t, 2.75, 1.12, .6, metal("8d7450"), .82)
            w.panel(s+t, .1, .06, 2.55, metal("8d7450"), .85)
    # Curved glass vault, 11.7 m wide and 11.4 m deep, on four posts.
    n = 8 if m.detail else 4
    front, rear, half = -19.75, -8.95, 5.85

    def rib(i):
        x = -half+2*half*i/n
        return x, 5.25-1.1*(x/half)**2

    for i in range(n):
        (x0, z0), (x1, z1) = rib(i), rib(i+1)
        m.quad((x0, front, z0), (x1, front, z1), (x1, rear, z1), (x0, rear, z0), clear_glass("a9c9bf"))
        for y in (front, rear):
            m.beam((x0, y, z0-.12), (x1, y, z1-.12), .15, GREEN, 4)
        if m.detail:
            m.beam((x1, front, z1-.12), (x1, rear, z1-.12), .07, GREEN, 4)
            for y in (-17.0, -14.3, -11.6):
                m.beam((x0, y, z0-.12), (x1, y, z1-.12), .07, GREEN, 4)
    for x in (-half, half):
        m.beam((x, front, 4.03), (x, rear, 4.03), .17, GREEN, 4)
    for x in (-3.4, 3.4):
        for y in (-17.6, -10.9):
            m.column(x, y, 0, .2, 4.72, GREEN, 8, cap=False)
    m.box(0, -14.4, 0, 9.4, 10.9, .05, pavers("bdb8ac"), bottom=False)
    m.light(0, -10.6, 3.4, 7.5, "ffd7a0")
    m.light(0, -16.2, 3.4, 6.5, "ffd7a0")


def build(m):
    tier(m, W8, -7.3, 7.3, -1.5, 31.5, 32.8)
    # The upper ranges widen by .4 m all the way to the ground.
    tier(m, W9, -7.3, 7.3, 31.5, 35.3, 37.2)
    tier(m, W10, -7.7, 7.7, -1.5, 41.2, 42.05)
    # Smooth granite at the foot of the street front.
    for a, b, y in ((-W8, -W10, -7.3), (-W10, -T, -7.7), (T, W10, -7.7), (W10, W8, -7.3)):
        wall = m.wall((a, y), (b, y))
        wall.panel(wall.length/2, -1.5, wall.length, 3.05, GRANITE, .36)
        m.quad(wall.pt(0, 1.55, .36), wall.pt(wall.length, 1.55, .36),
               wall.pt(wall.length, 1.55, 0), wall.pt(0, 1.55, 0), CREAM)
    long_side(m, False)
    long_side(m, True)
    lantern(m)
    shaft_front(m)
    shaft_back(m)
    terraces(m)
    entry(m)
