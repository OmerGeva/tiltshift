"""1666 K Street, a 1972 precast office block on Farragut Square.

Twelve storeys: an open two-storey colonnade, eight flush ribbon-window
floors between a recessed third floor and a recessed top floor, and a
stepped mechanical penthouse. North is K Street, west is 17th Street.
"""
from zlib import crc32
from art import glass, metal, warm, window, rectangle

PLACE = dict(
    name="1666 K Street",
    at=[-77.037999, 38.9021477],
    angle=0,
    group="building",
    detail=70,
    replace=[[0, 0, 4, 4]],
    view=[0, 0, 18, 18.6, 57, 138],
)

STONE = "cbc0b2"
PLAIN = "c9beaf"
JOINT = "aca194"
RIM = "e2dbd0"
GRAVEL = "b7a58a"
PANE = glass("4d6b78")
DEEP = glass("35474f")
FRAME = metal("3b4448")
STEEL = metal("a9b0b2")
BRONZE = metal("6d5648")
OCCUPIED = warm("5b6d70")
SHOP = window("8f8674")

# Survey corners. The two street fronts meet at the northwest.
NE, NW, SW = (30.70, 18.76), (-26.24, 18.99), (-26.37, -23.82)
REAR = [SW, (1.95, -23.90), (1.96, -22.84), (3.91, -22.84), (3.95, -11.95), (30.70, -12.02)]
BASE, SECOND, THIRD, STOREY, ROOF, TOP = -1.2, 4.5, 7.9, 3.29, 40.8, 41.6
FLOORS = [THIRD + i*STOREY for i in range(10)]
WIDE, PIER = 10.15, .96
SHELF, STRIP = -10.0, 37.5


def corner(d):
    """Street line set back by d metres. East end, corner, south end."""
    return (NE[0], NE[1]-d), (NW[0]+d, NW[1]-d), (SW[0]+d, SW[1])


def ledge(m, near, far, z, tint, up):
    a, b = corner(near), corner(far)
    for i in (0, 1):
        ring = [(*a[i], z), (*a[i+1], z), (*b[i+1], z), (*b[i], z)]
        m.quad(*(ring if up else ring[::-1]), tint)


def glazing(m, d, z, top, tint):
    a = corner(d)
    for p, q in zip(a, a[1:]):
        m.quad((*p, z), (*q, z), (*q, top), (*p, top), tint)


def lines(length, bays):
    """Narrow end bays outside equal structural bays."""
    end = (length-(bays-2)*WIDE)/2
    return [0] + [end+i*WIDE for i in range(bays-1)] + [length]


def occupied(side, floor, bay, pane):
    n = crc32(bytes((side, floor, bay, pane//2)))
    return n % 100 < 17


def street(m, side, wall, bays):
    grid = lines(wall.length, bays)
    for i, s in enumerate(grid):
        if i == 0 and side:
            continue            # the K Street front owns the shared corner
        if i == bays and not side:
            wall.box(s-PIER/2, BASE, PIER, PIER, 39.9-BASE, STONE, -PIER/2)
            continue
        c = s + (PIER/2 if i == 0 else -PIER/2 if i == bays else 0)
        wall.box(c, BASE, PIER, 1.3, 39.9-BASE, STONE, -.65)
    wall.box(wall.length/2, 39.9, wall.length, .32, TOP-39.9, STONE, -.16, RIM)
    for b in range(bays):
        left = grid[b] + (PIER if b == 0 else PIER/2)
        right = grid[b+1] - (PIER if b == bays-1 else PIER/2)
        mid, width = (left+right)/2, right-left
        spans = [(7.2, 8.85)] + [(z-.42, z+.76) for z in FLOORS[1:]]
        for z, top in spans:
            wall.box(mid, z, width, .32, top-z, STONE, -.16, PLAIN)
        panes = max(3, round(width/1.85))
        step = width/panes
        if m.detail:            # precast panel joints line up with the mullions
            for z, top in [*spans, (39.9, TOP)]:
                for k in range(1, panes):
                    wall.panel(left+k*step, z, .05, top-z, JOINT, .03)
        for j, z in enumerate(FLOORS):
            low = z + (.95 if j == 0 else .76)
            high = 39.9 if j == 9 else z+STOREY-.42
            back = -1.2 if j in (0, 9) else -.3
            for k in range(panes):
                if occupied(side, j, b, k):
                    wall.panel(left+(k+.5)*step, low+.06, step-.1, high-low-.12, OCCUPIED, back+.05)
                if m.detail and k:
                    wall.panel(left+k*step, low, .07, high-low, FRAME, back+.08)
        shop(m, wall, side, b, mid, width)


def shop(m, wall, side, b, mid, width):
    """Glazed shops slipped between the columns below a thin metal canopy."""
    entry = (side == 0 and b == 3) or (side == 1 and b == 2)
    ramp = side == 1 and b == 4
    if ramp:
        wall.panel(mid, 0, width-1, 3.5, "42474a", -2.13)
        return
    if entry:
        wall.panel(mid, 0, 4.4, 3.5, SHOP, -2.12)
        wall.box(mid, 3.55, 6.2, 1.9, .28, "8d897f", -1.2)
        if m.detail:
            for k in range(-2, 3):
                wall.panel(mid+k*1.1, 0, .09, 3.5, STEEL, -2.06)
        return
    wall.box(mid, BASE, width-.1, 1.8, 3.75-BASE, DEEP, -1.3)
    wall.box(mid, 3.75, width-.06, 2.5, .3, "8d897f", -.95)
    n = max(3, round(width/2.1))
    step = (width-.1)/n
    for k in range(n):
        s = mid+(k-(n-1)/2)*step
        if (k+b+side) % 3 != 1:
            wall.panel(s, .5, step-.18, 2.55, SHOP, -.35)
        if m.detail and k:
            wall.panel(s-step/2, 0, .1, 3.7, STEEL, -.31)
    if m.detail:
        wall.panel(mid, 0, width-.1, .4, BRONZE, -.33)


def rear(m):
    """Plain service elevations. Their bay and window spacing is an estimate."""
    for i, (a, b) in enumerate(zip(REAR, REAR[1:])):
        top = STRIP if i == 4 else ROOF
        m.quad((*a, BASE), (*b, BASE), (*b, top), (*a, top), STONE)
        w = m.wall(a, b)
        if i == 4:
            w.box(w.length/2, top, w.length, .3, .45, PLAIN, -.15, RIM)
        else:
            w.box(w.length/2, top, w.length, .3, TOP-top, PLAIN, -.15, RIM)
        if w.length < 9:
            continue
        n = max(1, round(w.length/9))
        for j, z in enumerate(FLOORS):
            if z+2.9 > top:
                continue
            for k in range(n):
                s, width = w.length*(k+.5)/n, w.length/n-1.4
                w.panel(s, z+.85, width, 1.9, PANE, .04)
                if (j*7+k*5+i*3) % 11 == 0:
                    w.panel(s-width/4, z+.92, width/4, 1.76, OCCUPIED, .09)
    # East party wall, exposed only above the attached neighbour.
    a, b = REAR[-1], NE
    m.quad((*a, BASE), (b[0], SHELF, BASE), (b[0], SHELF, STRIP), (*a, STRIP), PLAIN)
    m.quad((b[0], SHELF, BASE), (*b, BASE), (*b, ROOF), (b[0], SHELF, ROOF), PLAIN)
    m.box(b[0]-.15, (SHELF+b[1]-.32)/2, ROOF, .3, b[1]-.32-SHELF, TOP-ROOF, PLAIN, 0, RIM)
    # Lower roof strip behind the K Street wing.
    m.quad((3.95, -11.95, STRIP), (30.7, -12.02, STRIP), (30.7, SHELF, STRIP), (3.95, SHELF, STRIP), GRAVEL)
    m.quad((3.95, SHELF, STRIP), (30.7, SHELF, STRIP), (30.7, SHELF, ROOF), (3.95, SHELF, ROOF), STONE)
    m.box(17.3, SHELF+.15, ROOF, 26.7, .3, TOP-ROOF, PLAIN, 0, RIM)


def roofscape(m):
    a = corner(.3)
    m.cap([*a, *REAR[1:4], (3.95, SHELF), (30.7, SHELF)], ROOF, GRAVEL)
    # Mechanical floor: a dark louvred reveal below a broad solid band.
    band = [(24, 13), (-16, 13), (-16, -11.6), (-2, -11.6), (-2, -6), (24, -6)]
    inner = [(23.2, 12.2), (-15.2, 12.2), (-15.2, -11.2), (-2.4, -11.2), (-2.4, -5.6), (23.2, -5.6)]
    m.prism(inner, ROOF, 42.3, metal("5a5d5c"), False)
    m.prism(band, 42.3, 45.5, STONE, GRAVEL, bottom=True)
    m.box(3, 2, 45.5, 22, 11, 2.4, STONE, 0, GRAVEL)
    # Cooling-tower well on the 17th Street leg.
    for x, y, w, d in ((-9, -17.85, 14, .3), (-15.85, -14.6, .3, 6), (-2.15, -14.6, .3, 6)):
        m.box(x, y, ROOF, w, d, 4.1, STONE, 0, RIM)
    for x in (-12.2, -5.8):
        m.box(x, -14.8, ROOF, 5.8, 4.2, 2.7, metal("454c50"))
    # Equipment beside the east party wall, and a packaged unit on the west.
    m.box(27.2, 4.4, ROOF+.4, 5.4, 6.4, 1.4, metal("50575b"))
    m.box(-21.2, -14.4, ROOF+.3, 2.6, 4.2, 2.3, metal("7d8588"))
    if m.detail:
        for ring, z in ((band, 45.5), (rectangle(3, 2, 22, 11), 47.9)):
            for w in m.walls(ring):
                w.box(w.length/2, z, w.length, .24, .22, RIM, -.12)
        for w in m.walls(inner):
            n = max(1, round(w.length/4))
            for k in range(n):
                w.panel(w.length*(k+.5)/n, ROOF, .8, 1.5, PLAIN, .1)
        for x in (-12.2, -5.8):
            for y in (-15.8, -13.8):
                m.column(x, y, 43.5, .85, .22, metal("2e3336"), 10)
                m.column(x+1.9, y, 43.5, .55, .22, metal("2e3336"), 8)
        # Exposed duct following the penthouse edge.
        path = [(22.7, 12.0), (22.7, -4.0), (21.7, -5.0), (-9.0, -5.0), (-15.2, -10.6)]
        m.rail([(*p, 45.85) for p in path], .26, STEEL, 4)
        m.box(-24.6, -14.4, ROOF, .15, 8.5, 2.1, metal("596062"))
        m.box(1.0, -9.0, ROOF, 3.2, 2.0, 1.3, metal("8b9294"))
        for x, y in ((25.5, -8), (12, -8), (0, -21.8), (-19, -21.8), (-24.4, 13), (22, 16.8)):
            m.box(x, y, ROOF, .8, .8, .5, metal("c3c6c3"))
        for x in (17.5, 18.6, 19.7, 21.4):       # antennas over K Street
            m.box(x, 12.6, 45.7, .3, .18, 2.0, RIM)
    m.column(-24.6, 17.3, ROOF, .09, 8.6, "e8e8e4", 6, .05)


def canopy(m):
    """Vaulted bronze restaurant canopy at the projection in the survey."""
    from math import cos, sin, pi
    x, r, back, front, z = 16.78, 2.17, 18.5, 21.88, 3.0
    n = 10 if m.detail else 6
    arc = [(x+r*cos(pi*i/n), z+.45+1.3*sin(pi*i/n)) for i in range(n+1)]
    for (a, h), (b, k) in zip(arc, arc[1:]):
        m.quad((a, front, h), (a, back, h), (b, back, k), (b, front, k), BRONZE)
        m.tri((x, front, z+.45), (a, front, h), (b, front, k), BRONZE)
    m.box(x, (back+front)/2, z, 2*r, front-back, .45, BRONZE)
    for side in (-1, 1):
        m.box(x+side*(r-.12), front-.15, BASE, .16, .16, z-BASE, BRONZE)


def build(m):
    glazing(m, 2.2, BASE, 7.2, DEEP)
    ledge(m, 0.02, 2.25, 7.2, PLAIN, False)
    glazing(m, 1.2, 8.85, FLOORS[1]-.42, PANE)
    ledge(m, .3, 1.2, 8.85, PLAIN, True)
    ledge(m, .3, 1.2, FLOORS[1]-.42, PLAIN, False)
    glazing(m, .3, FLOORS[1]-.42, FLOORS[9]+.76, PANE)
    glazing(m, 1.2, FLOORS[9]+.76, 39.9, PANE)
    ledge(m, .3, 1.2, FLOORS[9]+.76, PLAIN, True)
    ledge(m, .3, 1.2, 39.9, PLAIN, False)
    street(m, 0, m.wall(NE, NW), 6)
    street(m, 1, m.wall(NW, SW), 5)
    rear(m)
    roofscape(m)
    canopy(m)
    for x in (-22, -13, 7.3, 26):
        m.light(x, 20.2, 3.2, 4, "e8b478")
    for y in (15.8, 7.7, -12.5):
        m.light(-27.6, y, 3.2, 4, "e8b478")
