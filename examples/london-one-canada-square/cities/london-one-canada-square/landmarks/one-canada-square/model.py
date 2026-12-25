"""One Canada Square, Canary Wharf. A notched steel shaft under a louvred pyramid.

The frame faces the wharf grid: +X looks to Canada Square, -X to Cabot Square.
"""
from math import pi
from zlib import crc32
from art import floodlit, glass, glow, metal, rectangle, warm, washed

PLACE = dict(name="One Canada Square", at=[-0.0194932, 51.5049409], angle=-9.95,
             group="tower", view=[0, 0, 112, 16.55, 60, 52], anchor=[0, 0, 236],
             detail=62, replace=[[(-29.6, -29.6), (29.6, -29.6), (29.6, 29.6), (-29.6, 29.6)]],
             lot=dict(ground=[-31.5, -31.5, 31.5, 31.5], surface="plaza"))

STEEL = metal("b4bbc0")
JOINT = metal("98a1a7")
TRIM = metal("ccd2d5")
PANE = glass("3b4b55")
FRAME = metal("36434b")
LOUVRE = metal("b2bdc2")
RIB = metal("d9e0e2")
STONE = metal("9aa0a2")
ROOM = [warm("87867a"), warm("8d8b80"), warm("7b8180")]

BAY = 3.0            # published column spacing of the perimeter tube
HALF = 28.5          # estimated main face plane
FACE = 7*BAY + .45   # half width of the fourteen-bay main face
BASE = 17.2          # filled corners around the lobby end here
STOREY = 3.96
FLOORS = 44
CORNER = BASE + 43*STOREY
SHAFT = BASE + FLOORS*STOREY + .9
CROWN = SHAFT + 4*STOREY + 1.7
APEX = 235.0
TIER = 24.75         # half width of the recessed crown storeys
PYRAMID = 21.3


def notched(face, corner_a, corner_b):
    """A square with two inward steps at every corner, counterclockwise."""
    a, b = corner_a, corner_b
    quarter = [(face, -a[0]), (face, a[0]), (a[1], a[0]), (a[1], b), (b, b), (b, a[1]), (a[0], a[1])]
    ring = []
    for i in range(4):
        for x, y in quarter[1:]:
            for _ in range(i):
                x, y = -y, x
            ring.append((x, y))
        # The next quarter starts with this face's far edge.
        x, y = a[0], face
        for _ in range(i):
            x, y = -y, x
        ring.append((x, y))
    return ring


def occupied(side, bay, floor):
    """Repeatable rooms. A few floors work late, most stay dark."""
    n = crc32(f"room {side}/{bay//2}/{bay}/{floor}".encode()) % 100
    busy = crc32(f"floor {side}/{floor}".encode()) % 9 == 0
    return n < (38 if busy else 8)


def posts(m, ring, z, top, size=.5):
    """Close the shallow gap between cladding planes at outward corners."""
    for i, (x, y) in enumerate(ring):
        (a, b), (c, d) = ring[i-1], ring[(i+1) % len(ring)]
        if (x-a)*(d-y) - (y-b)*(c-x) > 0:
            m.box(x, y, z, size, size, top-z, STEEL, bottom=False)


def grid(m, wall, side, z, floors, bays, margin, width, sill=1.12, head=.62, lights=True):
    """Punched windows made from one dark sheet, floor bands and piers."""
    pitch = (wall.length - 2*margin)/bays
    top = z + floors*STOREY
    s = wall.length/2
    for f in range(floors + 1):
        low = z + f*STOREY - (head if f else 0)
        high = z + f*STOREY + (sill if f < floors else 0)
        if high > low:
            wall.panel(s, low, wall.length, high-low, STEEL, .2)
    edges = [0] + [margin + pitch*(i+.5) for i in range(bays)] + [wall.length]
    for i in range(bays + 1):
        a = edges[i] + (width/2 if i else 0)
        b = edges[i+1] - (width/2 if i < bays else 0)
        wall.panel((a+b)/2, z, b-a, top-z, STEEL, .24)
        if m.detail and 0 < i < bays:
            wall.panel((a+b)/2, z, .13, top-z, JOINT, .29)
    for i in range(bays):
        t = margin + pitch*(i+.5)
        if m.detail:
            wall.panel(t, z, .12, top-z, FRAME, .12)
        for f in range(floors):
            if lights and occupied(side, i, f):
                wall.panel(t, z+f*STOREY+sill, width, STOREY-sill-head,
                           ROOM[(i+f+side) % 3], .08)


def shaft(m):
    ring = notched(HALF, (FACE, HALF-1.8), HALF-4)
    m.prism(ring, BASE-.6, CORNER, PANE, cap=STEEL)
    posts(m, ring, BASE, CORNER)
    for i, wall in enumerate(m.walls(ring)):
        if wall.length > 30:
            grid(m, wall, i//7, BASE, FLOORS, 14, .45, 1.92)
        elif wall.length > 2:
            grid(m, wall, 4+i, BASE, 43, 1, 0, min(1.7, wall.length-.6))
        else:
            wall.panel(wall.length/2, BASE, wall.length, CORNER-BASE, STEEL, .2)
    # The fourteen-bay faces stand one storey above the notched corners.
    for w, d in ((2*HALF, 2*FACE), (2*FACE, 2*HALF)):
        m.box(0, 0, CORNER, w, d, SHAFT-CORNER, STEEL, top=STONE, bottom=False)
    for wall in m.walls(ring):
        if wall.length > 30:
            wall.panel(wall.length/2, CORNER, wall.length-.6, STOREY, PANE, .04)
            wall.panel(wall.length/2, SHAFT-.9, wall.length, .9, TRIM, .26)


def crown(m):
    ring = rectangle(0, 0, 2*TIER, 2*TIER)
    m.prism(ring, SHAFT-3, CROWN, PANE, cap=STONE)
    posts(m, ring, SHAFT, CROWN)
    for i, wall in enumerate(m.walls(ring)):
        grid(m, wall, 40+i, SHAFT, 4, 16, .75, 2.3, .72, .42)
        wall.panel(wall.length/2, CROWN-1.7, wall.length, 1.7, TRIM, .26)
    if m.detail:
        m.edge(rectangle(0, 0, 2*TIER-.7, 2*TIER-.7), CROWN+1.0, .06, RIB, 4)
    pyramid(m)


def pyramid(m):
    foot = CROWN + 1.9
    m.box(0, 0, CROWN, 2*PYRAMID-1.4, 2*PYRAMID-1.4, 1.9, floodlit("c9d2d6"), top=False, bottom=False)
    base = rectangle(0, 0, 2*PYRAMID, 2*PYRAMID)
    tip = rectangle(0, 0, .5, .5)
    m.prism(base, foot, APEX-.7, washed("8f9ca3"), roof=tip)

    def at(side, u, t, lift=.1):
        """Point on one slope, u across from -1 to 1, t from foot to tip."""
        half = PYRAMID*(1-t) + .25*t
        x, y, z = half+lift, half*u, foot + (APEX-.7-foot)*t + lift
        for _ in range(side):
            x, y = -y, x
        return x, y, z

    for side in range(4):
        m.beam(at(side, 1, 0), at(side, 1, 1), .26, RIB, 4)
        m.beam(at(side, -1, 0), at(side, 1, 0), .3, RIB, 4)
        steps = 16 if m.detail else 8
        for j in range(1, steps):
            t = j/steps
            m.quad(at(side, -1, t-.012), at(side, 1, t-.012),
                   at(side, 1, t+.004), at(side, -1, t+.004), LOUVRE)
        if m.detail:
            for u in range(-6, 7):
                v = u/7
                # Vertical glazing ribs run up until they meet the hips.
                a, b = at(side, v, 0, .16), at(side, 1 if v > 0 else -1, 1-abs(v), .16)
                if u:
                    m.wire(a, b, .07, RIB)
                else:
                    m.wire(a, at(side, 0, 1, .16), .07, RIB)
    m.column(0, 0, APEX-.75, .34, .75, glow("ff4a3d"), 6)
    m.light(0, 0, APEX, 7, "ff5548", True)
    # Window-washing cradles and small aerials on the terrace.
    for x, y in ((-22.9, 17.5), (22.9, -17.5)):
        m.box(x, y, CROWN, 1.5, 4.2, 2.1, STONE, bottom=False)
        m.beam((x, y, CROWN+2), (x*1.05, y+(3 if y > 0 else -3), CROWN+4.2), .14, RIB, 4)
    m.beam((-23.2, 21.8, CROWN), (-23.2, 21.8, CROWN+4.6), .11, RIB, 4)


def base(m):
    ring = rectangle(0, 0, 58.4, 58.4)
    m.prism(rectangle(0, 0, 54, 54), .1, 11.2, glass("46565e"), cap=False)
    m.prism(ring, 11.2, BASE, PANE, cap=STONE, bottom=True)
    posts(m, ring, 11.2, BASE)
    m.box(0, 0, 0, 59, 59, .12, metal("a9a9a3"), bottom=False)
    for i, wall in enumerate(m.walls(ring)):
        s = wall.length/2
        n = 18
        pitch = wall.length/n
        wall.panel(s, 11.2, wall.length, 1.5, TRIM, .2)
        wall.panel(s, 15.9, wall.length, 1.3, STEEL, .2)
        for j in range(n+1):
            w = 1.1 if 0 < j < n else .8
            t = min(max(j*pitch, .4), wall.length-.4)
            wall.panel(t, 12.7, w, 3.2, STEEL, .2)
            if j < n:
                if occupied(50+i, j, 3):
                    wall.panel((j+.5)*pitch, 12.7, pitch-1.1, 3.2, ROOM[j % 3], .08)
                if m.detail:
                    wall.panel((j+.5)*pitch, 12.7, .12, 3.2, FRAME, .12)
        # Steel columns stand free of the tall lobby glass.
        for j in range(0, n+1, 2):
            t = min(max(j*pitch, .65), wall.length-.65)
            x, y = wall.xy(t, -.65)
            if m.detail:
                m.column(x, y, .12, .58, 11.08, TRIM, 10, cap=False, phase=pi/10)
            else:
                wall.panel(t, .12, 1.1, 11.08, TRIM, -.1)
        # Warm entrance bays, separated by dark lobby glazing.
        for j in (5, 8, 9, 12):
            wall.panel((j+.5)*pitch, .3, 2.1, 5.6, warm("a28d6b"), -2.12)
        if m.detail:
            for j in range(n+1):
                t = min(max(j*pitch, 2.4), wall.length-2.4)
                wall.panel(t, .12, .16, 11, FRAME, -2.05)
            for z in (3.4, 7.2):
                wall.panel(s, z, 54, .18, FRAME, -2.03)
            m.edge([wall.xy(.5, -.5), wall.xy(s*2-.5, -.5)], BASE+1, .05, RIB, 4)
        wall.box(s, 4.9, 12, 1.7, .4, TRIM, -.5)
        m.light(*wall.xy(s, -.6), 3.6, 8, "ffc98a")


def build(m):
    base(m)
    shaft(m)
    crown(m)
