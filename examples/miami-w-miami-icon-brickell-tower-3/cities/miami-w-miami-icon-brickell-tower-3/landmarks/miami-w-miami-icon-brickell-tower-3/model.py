"""W Miami, the west tower of Icon Brickell, at 485 Brickell Avenue."""
from math import hypot
from art import (glass, leaf, metal, pavers, rectangle, warm, washed, water)

# Corners of the roof frame, from lidar. South-west, south-east, north-east, north-west.
OUTLINE = [(-16.39, -25.64), (18.0, -19.4), (16.43, 25.59), (-18.03, 19.45)]

PLACE = dict(name="W Miami", at=[-80.18958954, 25.76873529], angle=0, group="attraction",
             view=[0, 0, 76, 17.75, 60, 38], detail=60, replace=[OUTLINE],
             lot=dict(ground=[(-16.85, -26.12), (18.42, -19.72), (16.82, 26.07), (-18.45, 19.78)],
                      surface="plaza"))

WHITE = metal("e6e8e8")
SLAB = metal("d5d9da")
WALL = washed("8e959b")
SOFFIT = washed("7d8489")
GLASS = glass("33424f")
DOOR = glass("2a3640")
RAIL = glass("7d96a3")
LINE = metal("7f8c96")
ROOF = washed("c3c4c0")
DECK = pavers("b9ae9c")
STONE = washed("a9a59c")
DARK = metal("4c545a")
LAMP = warm("8b8375")

STOREY = 3.0
# Bottom, top and floor count of the four stacked frames. Recessed storeys lie between them.
TIERS = [(8.2, 41.2, 11), (46.2, 82.2, 12), (86.75, 119.75, 11), (124.3, 151.3, 9)]
TOP = 158.5
SLOT = (13.3, 21.0)
WEST = [0, 10.4, 16.0, 24.8, 32.8, 39.4, 45.12]   # north to south
EAST = [0, 9.7, 18.5, 26.4, 35.4, 45.0]           # south to north


def inset(w, e, s, n):
    """Move each side of the outline inwards by its own distance."""
    lines = []
    for (a, b), d in zip(zip(OUTLINE, OUTLINE[1:]+OUTLINE[:1]), (s, e, n, w)):
        dx, dy = b[0]-a[0], b[1]-a[1]
        k = hypot(dx, dy)
        lines.append((a[0]-dy/k*d, a[1]+dx/k*d, dx/k, dy/k))
    ring = []
    for (x, y, u, v), (p, q, r, t) in zip(lines[-1:]+lines[:-1], lines):
        k = ((p-x)*t-(q-y)*r)/(u*t-v*r)
        ring.append((x+u*k, y+v*k))
    return ring


def notched(m, side, end, slot):
    """The enclosed rooms, with an open balcony bay in the short faces."""
    a, b, c, d = inset(side, side, end, end)
    south, _, north, _ = m.walls(OUTLINE)
    cut = [(f.xy(SLOT[0], -end), f.xy(SLOT[0], -slot), f.xy(SLOT[1], -slot), f.xy(SLOT[1], -end))
           for f in (south, north)]
    return [a, *cut[0], b, c, *cut[1], d]


def occupied(face, floor, bay):
    k = (floor*37+bay*61+face*23+floor*bay*7+(floor//3)*19) % 41
    return k < 6


def lid(m, ring, z, tint):
    m.quad(*[(*p, z) for p in ring], tint)


def under(m, ring, z, tint):
    m.quad(*[(*p, z) for p in ring[::-1]], tint)


def frame(m, z, top, lintel=.8):
    """White border of one stacked block."""
    faces = m.walls(OUTLINE)
    for i, f in enumerate(faces):
        f.box(f.length/2, z, f.length, .7, .8, WHITE, -.35)
        f.box(f.length/2, top-lintel, f.length, .7, lintel, WHITE, -.35, False if top == TOP else None)
    for x, y in inset(.36, .36, .36, .36):
        m.box(x, y, z+.8, .76, .76, top-z-.8-lintel, WHITE, .16, top=False, bottom=False)


def balconies(m, j, face, stops, z, floors, first, top):
    """Deep fins, slabs and rails on the long faces."""
    for s in stops[1:-1]:
        face.box(s, z+.8, .42, 1.9, top-z-1.6, WHITE, -.98, False)
    for f in range(floors):
        level = z+f*STOREY
        if f:
            if m.detail:
                face.box(face.length/2, level-.24, face.length-.8, 1.72, .28, SLAB, -1.02)
            else:
                face.panel(face.length/2, level-.24, face.length-.8, .3, SLAB, -.16)
        face.panel(face.length/2, level+(.8 if not f else .1), face.length-.8,
                   .3 if not f else .98, RAIL, -.22)
        for b, (s, t) in enumerate(zip(stops, stops[1:])):
            on = occupied(j, first+f, b)
            w = t-s
            shift = (.13 if (b+j) % 2 else -.13)*w
            if m.detail:
                face.panel((s+t)/2+shift, level+.1, w*.55, 2.42, DOOR, -1.86)
                face.panel((s+t)/2-shift*2.4, level+.1, w*.17, 2.42, DOOR, -1.86)
                if w > 8:
                    face.box((s+t)/2-shift*1.35, level+.06, .16, 1.1, 2.66, WHITE, -1.36, False)
            if on:
                face.panel((s+t)/2+shift*1.4, level+.18, min(2.5, w*.34), 2.2, LAMP, -1.8)
    if not m.detail:
        for s, t in zip(stops, stops[1:]):
            face.panel((s+t)/2, z+.8, (t-s)*.62, top-z-1.6, DOOR, -1.84)


def curtain_wall(m, j, face, z, floors, first, top):
    """Dark glazing either side of a recessed column of balconies."""
    a, b = SLOT
    ends = (.7, face.length-.7)
    for s in SLOT:
        face.box(s, z+.8, .5, .62, top-z-1.6, WHITE, -.36, False)
    for s in (.7+.62, face.length-.7-.62):
        face.box(s, z+.8, 1.3, .3, top-z-1.6, GLASS, -.6, False)
    for s, t in ((ends[0], a), (b, ends[1])):
        n = 8
        if m.detail:
            for i in range(1, n):
                face.panel(s+(t-s)*i/n, z+.8, .11 if i != 4 else .2, top-z-1.6,
                           WHITE if i == 4 else LINE, -.41)
        for f in range(1, floors):
            strong = f % 4 == 0
            face.panel((s+t)/2, z+f*STOREY-.16, t-s, .3 if strong else .17,
                       WHITE if strong else LINE, -.38)
    for f in range(floors):
        level = z+f*STOREY
        if f:
            if m.detail:
                face.box((a+b)/2, level-.24, b-a-.5, 1.5, .28, SLAB, -.98)
            else:
                face.panel((a+b)/2, level-.24, b-a-.5, .3, SLAB, -.3)
        face.panel((a+b)/2, level+(.8 if not f else .1), b-a-.5, .3 if not f else .98, RAIL, -.28)
        for i in range(8):
            if occupied(j, first+f, i+2) and (i+f) % 3:
                s = ends[0]+(a-ends[0])*(i+.5)/8 if i % 2 else b+(ends[1]-b)*(i+.5)/8
                face.panel(s, level+.42, 1.28, 2.2, LAMP, -.4)
        if occupied(j, first+f, 1):
            face.panel((a+b)/2-1.5, level+.2, 2.1, 2.2, LAMP, -2.1)


def recess(m, z, top):
    """One taller storey set behind the frames."""
    ring = inset(2.05, 2.05, .85, .85)
    m.prism(ring, z, top, GLASS, cap=False)
    for j, f in enumerate(m.walls(ring)):
        n = 10 if j % 2 else 8
        f.panel(f.length/2, z+(top-z)*.56, f.length, .22, WHITE, .06)
        for i in range(n+1):
            if m.detail or i % 2 == 0:
                f.panel(min(max(f.length*i/n, .17), f.length-.17), z, .34, top-z, WHITE, .09)
        for i in range(n):
            if (i*7+j*5+int(z)) % 9 == 0:
                f.panel(f.length*(i+.5)/n, z+.2, 2.1, 1.9, LAMP, .05)


def entrance(m):
    """Glazed lobby behind an open colonnade. Plain shafts, no carved figures."""
    lobby = inset(6.2, .7, 4.6, .9)
    m.prism(lobby, 0, 7.5, GLASS, cap=False)
    under(m, OUTLINE, 7.45, SOFFIT)
    for j, f in enumerate(m.walls(lobby)):
        n = 10 if j % 2 else 7
        for i in range(n+1):
            if m.detail or i % 2 == 0:
                f.panel(min(max(f.length*i/n, .15), f.length-.15), 0, .3, 7.45, DARK, .05)
        f.panel(f.length/2, 3.7, f.length, .3, DARK, .07)
        for i in range(n):
            if (i+j) % 3 == 0:
                f.panel(f.length*(i+.5)/n, .3, 2.2, 3.1, LAMP, .06)
    south, _, _, west = m.walls(OUTLINE)
    n = 14 if m.detail else 8
    for s in (3.1, 11.0, 17.4, 24.6, 32.2, 38.2):
        m.column(*west.xy(s, -2.3), 0, 1.35, 7.45, STONE, n, cap=False)
    for s in (2.6, 11.6, 21.6, 31.4):
        m.column(*south.xy(s, -2.3), 0, 1.35, 7.45, STONE, n, cap=False)
    for s in (7.0, 21.0, 35.2):
        m.light(*west.xy(s, -3.4), 4.6, 7.5, "ffc27d")
    m.light(*south.xy(17, -2.8), 4.6, 7.5, "ffc27d")
    # Blank fascia. The hotel name is left out.
    for f in m.walls(OUTLINE):
        f.box(f.length/2, 7.4, f.length, .5, .8, SLAB, -.27, False)


def pit(m, ring, z, tint):
    """Inner walls and floor of an open roof court."""
    for a, b in zip(ring, ring[1:]+ring[:1]):
        m.quad((*b, z), (*a, z), (*a, TOP), (*b, TOP), WALL)
    m.cap(ring, z, tint)


POOL_COURT = [(-14.3, -23.9), (9.5, -19.6), (9.5, -12.2), (-6.9, -12.2), (-6.9, -3.2), (-14.8, -3.2)]
PLANT = [(-7.9, 12.6), (12.0, 12.6), (12.0, 23.5), (-7.9, 20.0)]


def crown(m):
    m.cap(OUTLINE, TOP, ROOF, [POOL_COURT, PLANT])
    # Underside of the open frame, seen from the street. It stops at the roof courts.
    m.cap(OUTLINE, TOP-.82, SOFFIT, [POOL_COURT, PLANT])
    pit(m, POOL_COURT, 155.0, DECK)
    pit(m, PLANT, 152.6, DARK)
    # Raised pool. The survey found its basin open to the sky.
    m.box(2.7, -16.35, 155.0, 13.4, 5.5, .5, WHITE, bottom=False)
    lid(m, rectangle(2.7, -16.35, 12.4, 4.5), 155.56, water("58b6c8"))
    m.box(-10.8, -7.6, 155.0, 7.1, 8.0, .42, WHITE, bottom=False)
    for i in range(3):
        for j in range(3):
            lid(m, rectangle(-10.8+(i-1)*2.35, -7.6+(j-1)*2.6, 1.75, 2.0), 155.48, leaf("6f9151"))
    # Cooling plant with four fans, and the ledge north of it.
    m.prism([(-7.9, 18.6), (12.0, 18.6), (12.0, 23.45), (-7.9, 19.95)], 152.6, 154.9, WALL, ROOF)
    m.box(4.3, 15.3, 152.6, 13.4, 3.9, 4.9, metal("aeb4b5"), bottom=False)
    for i in range(4):
        x = -.7+i*3.33
        m.column(x, 15.3, 157.5, 1.42, .35, DARK, 14 if m.detail else 8)
        if m.detail:
            for a in (0, 1.571):
                m.box(x, 15.3, 157.86, 2.5, .22, .05, WHITE, angle=a+.4, bottom=False)
    # Elevator and stair penthouse, the highest point.
    m.box(2.62, 3.05, TOP, 13.1, 13.3, 6.55, washed("d7d7d2"), top=ROOF, bottom=False)
    m.box(2.62, 3.05, 165.05, 13.5, 13.7, .45, WHITE)
    m.box(3.6, 10.45, TOP, 9.0, 1.3, 2.4, WALL, bottom=False)
    m.box(3.4, -5.4, TOP, 13.2, 2.6, .95, WALL, top=ROOF, bottom=False)
    if m.detail:
        ring = inset(.2, .2, .2, .2)
        for a, b in zip(ring, ring[1:]+ring[:1]):
            m.wire((*a, TOP+.12), (*b, TOP+.12), .06, WHITE)
        for i in range(12):
            m.box(-5.6+i*1.28, -10.0, TOP, .16, 3.6, .3, WHITE, bottom=False)
        for i, y in enumerate((-1.2, 1.6, 4.4)):
            m.box(8.1, y, 165.5, .55, 1.7, .35, DARK, bottom=False)


def build(m):
    entrance(m)
    first = 0
    for k, (z, end, floors) in enumerate(TIERS):
        top = TOP if k == 3 else end
        ring = notched(m, 1.9, .45, 2.15)
        m.prism(ring, z, end, GLASS, cap=False)
        if k == 3:
            m.prism(inset(1.9, 1.9, .45, .45), end, TOP-.8, GLASS, cap=False)
        # The long faces are painted wall behind their balconies.
        faces = m.walls(OUTLINE)
        for j, stops in ((1, EAST), (3, WEST)):
            face = faces[j]
            face.panel(face.length/2, z, face.length-1.0, top-z, WALL, -1.88)
            balconies(m, j, face, stops, z, floors, first, top)
        for j in (0, 2):
            curtain_wall(m, j, faces[j], z, floors, first, top)
        frame(m, z, top)
        if k:
            under(m, OUTLINE, z-.02, SOFFIT)
        if k < 3:
            lid(m, OUTLINE, top+.02, ROOF)
            recess(m, top, TIERS[k+1][0])
        else:
            # A tall open frame encloses the roof terrace.
            for face in faces:
                face.box(face.length/2, end-.3, face.length-.8, .6, .6, WHITE, -.36)
        first += floors+1
    crown(m)
