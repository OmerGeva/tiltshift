"""Brickell Heights West, 55 SW 9th Street, Miami.

Plan and levels come from the 2024 federal laser survey. The origin is a point
near the middle of the tower. Survey points are given east and north of it and
turned into the street frame by `site`. Heights are above local grade.
"""
from math import atan2, cos, hypot, radians, sin
from art import (clear_glass, edges, glass, metal, pavers, rectangle, warm, water, window)

TURN = 1.86
WEST, SOUTH, EAST, NORTH = -27.6, -17.9, 26.0, 24.5

PLACE = dict(name="Brickell Heights West", at=[-80.19430436, 25.76567779],
             group="attraction", angle=TURN, view=[0, 0, 80, 17.95, 60, 32], detail=64,
             replace=[[WEST, SOUTH, EAST, NORTH]],
             lot=dict(ground=[WEST-.8, SOUTH-1, EAST+.6, NORTH+.8], surface="plaza"))

WHITE = "eeece6"
EDGE = "f7f5ef"
SOFFIT = "c9c8c4"
GREY = "9da1a3"
PANEL = "d3d3cf"
PANELS = ("d9d8d3", "c5c7c6", "cfcdc6")
GLASS = glass("2b3c4b")
PANE = glass("3d5568")
RAIL = glass("49657a")
DARK = metal("343c43")
FRAME = metal("6c757b")
GOLD = metal("b39660")
DECK = pavers("dcd6ca")
GREEN = "56783f"
POOL = water("52b9c9")
ROOMS = (window("d9b98b"), window("c9b79b"), warm("d6aa74"))

# Distance to the slab edge every ten degrees, counterclockwise from east.
PLATE = (19.5, 19.5, 20.4, 21.9, 23.06, 21.45, 19.0, 17.46, 16.6, 16.27, 16.4, 16.97,
         18.3, 20.4, 22.78, 22.8, 21.05, 20.0, 19.54, 19.7, 20.6, 22.15, 23.03, 21.45,
         19.0, 17.42, 16.5, 16.27, 16.4, 17.0, 18.25, 20.35, 22.77, 22.54, 20.85, 19.75)
# The northwest and southeast corners draw in toward the roof terrace.
CROWN_PLATE = (19.06, 19.18, 20.4, 21.8, 23.06, 21.6, 19.0, 17.46, 16.6, 16.25, 16.3, 16.95,
               18.0, 18.96, 19.41, 19.76, 19.97, 20.0, 19.6, 19.8, 20.6, 22.1, 22.9, 21.0,
               18.8, 17.35, 16.45, 16.2, 16.25, 16.9, 17.35, 17.91, 18.37, 18.75, 18.92, 19.11)
# Directions used for the outline, closer together around the four corners.
FINE = (0, 12, 23, 30, 36, 42, 48, 55, 65, 78, 90, 102, 113, 123, 130, 136, 142, 149, 157, 168,
        180, 192, 202, 209, 215, 221, 227, 234, 245, 258, 270, 282, 293, 303, 311, 317, 323, 330, 338, 349)
COARSE = (0, 28, 40, 53, 90, 126, 138, 152, 180, 207, 221, 235, 270, 308, 321, 337)

PODIUM = 36.55
SLABS = [40.75+2.95*i for i in range(31)] + [132.4, 135.65, 139.05, 142.5, 145.95]
TAPER = {28: .05, 29: .1, 30: .18, 31: .22, 32: .35, 33: .5, 34: .63, 35: .8}
TERRACE = 150.85
ROOF = 160.9

CROWN = [(-18.1, 1.2), (-17.7, -.4), (-16.1, -2), (-12.3, -3.3), (-9, -3.7), (-4, -4.1),
         (1.1, -3.9), (4.4, -3.4), (8.5, -2.2), (10, -1.2), (10.8, 1), (10.9, 5),
         (10.8, 12), (9.9, 14), (7.6, 15.1), (1.7, 14.9), (-4, 14.5), (-6.5, 14.4),
         (-9, 13.7), (-11.5, 12.5), (-13.9, 10.7), (-16, 8.2), (-17.5, 5)]


def site(x, y):
    a = radians(-TURN)
    return x*cos(a)-y*sin(a), x*sin(a)+y*cos(a)


def reach(table, angle):
    """A smooth curve through the measured distances."""
    i, t = divmod(angle/10, 1)
    a, b, c, d = (table[(int(i)+k) % 36] for k in (-1, 0, 1, 2))
    return b+.5*t*(c-a+t*(2*a-5*b+4*c-d+t*(3*(b-c)+d-a)))


def plate(m, taper=0, inset=0):
    ring = []
    for angle in FINE if m.detail else COARSE:
        r = reach(PLATE, angle)*(1-taper)+reach(CROWN_PLATE, angle)*taper-inset
        a = radians(angle-TURN)
        ring.append((r*cos(a), r*sin(a)))
    return ring


def inward(ring, d, x=0, y=0):
    return [(x+(a-x)*(1-d/hypot(a-x, b-y)), y+(b-y)*(1-d/hypot(a-x, b-y))) for a, b in ring]


def annulus(m, outer, inner, z, tint):
    for (a, b), (c, d) in zip(edges(outer), edges(inner)):
        m.quad((*a, z), (*b, z), (*d, z), (*c, z), tint)


def at(ring, t):
    """A point on the outline in a given direction, with the outward normal."""
    c, s = cos(t), sin(t)
    for (ax, ay), (bx, by) in edges(ring):
        dx, dy = bx-ax, by-ay
        den = c*dy-s*dx
        if abs(den) < 1e-9:
            continue
        r = (ax*dy-ay*dx)/den
        k = (ax*s-ay*c)/den
        if r > 0 and -1e-6 <= k <= 1+1e-6:
            n = hypot(dx, dy)
            return (r*c, r*s), (dy/n, -dx/n)
    raise ValueError("direction misses the outline")


def rooms(m, wall, z, h, floor):
    """The same few occupied rooms at both scales."""
    for bay in range(24):
        if (floor*floor*5+bay*11+floor*bay*3+(bay//5)*floor) % 29 not in (3, 11, 20):
            continue
        (x, y), (nx, ny) = at(wall, radians(15*bay+5.5))
        out = .1
        w = 1.35 if (floor+bay) % 3 else 1.9
        a, b = x+nx*out, y+ny*out
        ux, uy = -ny*w/2, nx*w/2
        m.quad((a-ux, b-uy, z+.45), (a+ux, b+uy, z+.45), (a+ux, b+uy, z+h-.5),
               (a-ux, b-uy, z+h-.5), ROOMS[(floor+bay*2) % 3])


def tower(m):
    levels = [PODIUM]+SLABS+[TERRACE]
    base = plate(m, 0, 2.1)
    m.prism(base, PODIUM, SLABS[28], GLASS, cap=False)
    rooms(m, base, PODIUM+.3, 3.9, 40)
    for i, z in enumerate(SLABS):
        taper = TAPER.get(i, 0)
        outer, wall = plate(m, taper), plate(m, taper, 1.9 if i >= 28 else 2.1)
        above = levels[i+2]
        m.sides(outer, z-.45, outer, z+.12, EDGE)
        annulus(m, outer, wall, z+.12, SOFFIT)
        if i >= 28:
            m.sides(wall, z, wall, above-.2, GLASS)
        rooms(m, wall, z, above-z, i)
        if not m.detail:
            continue
        rail = inward(outer, .14)
        m.sides(rail, z+.12, rail, z+1.12, RAIL)
        # Party walls between the terraces, turned square to the facade.
        for k in range(12):
            t = radians(30*k+15+(6 if i % 2 else -2))
            (x, y), (nx, ny) = at(outer, t)
            a = atan2(ny, nx)
            mark = (i*2+k*7) % 31 < 3
            m.box(x-nx*1.2, y-ny*1.2, z+.12, 1.7, .22, 2.45, WHITE if mark else GREY,
                  a, top=False, bottom=False)


def terrace(m):
    ring = plate(m, 1)
    m.sides(ring, TERRACE-.75, ring, TERRACE+.45, EDGE)
    inner = inward(ring, .5)
    annulus(m, ring, inner, TERRACE+.45, WHITE)
    m.cap(inner, TERRACE, DECK)
    if m.detail:
        rim = inward(ring, .22)
        m.sides(rim, TERRACE+.45, rim, TERRACE+1.35, clear_glass("9fc4d2"))
    # Residents' pool on the south side.
    x, y = site(.75, -9.35)
    a = radians(-TURN)
    m.box(x, y, TERRACE, 13.7, 4.7, .3, WHITE, a, bottom=False)
    m.box(x, y, TERRACE+.3, 12.7, 3.8, .06, POOL, a, bottom=False)
    if m.detail:
        for i in range(9):
            m.box(*site(-4.6+i*1.4, -13.1), TERRACE, .65, 1.8, .4, "f4f3ee", a, bottom=False)
            m.box(*site(-3.6+i*1.4, -5.75), TERRACE, .65, 1.5, .4, "f4f3ee", a, bottom=False)
    # Planters and trees seen in the laser returns.
    for px, py, w, d in ((-14.6, -5.7, 6.4, 3.2), (15.6, -3.8, 3.2, 3), (15, 13.6, 4, 2.6)):
        m.box(*site(px, py), TERRACE, w, d, .75, WHITE, a, top=GREEN, bottom=False)
    for px, py, h in ((-16.4, -5.9, 4.6), (-12.8, -5.9, 5), (16, -3.9, 4.6), (14.5, 13.6, 5.2)):
        m.tree(*site(px, py), TERRACE+.7, h)
    # White slatted pergola on the east side.
    x, y = site(14.9, 5.3)
    for sx in (-2.8, 2.8):
        m.box(x+sx, y, TERRACE+3, .3, 11.6, .3, EDGE, a)
        for sy in (-5.5, 0, 5.5):
            m.box(x+sx, y+sy, TERRACE, .26, .26, 3, EDGE, a, top=False, bottom=False)
    for i in range(13 if m.detail else 5):
        n = 12 if m.detail else 4
        m.box(x, y-5.6+11.2*i/n, TERRACE+3.08, 5.6, .2, .2, EDGE, a, bottom=False)


def crown(m):
    a = radians(-TURN)
    drum = [site(*p) for p in (CROWN if m.detail else CROWN[::2])]
    neck = inward(drum, 1.1, *site(-3.6, 5.2))
    m.sides(neck, TERRACE, neck, 154.9, GREY)
    m.sides(drum, 154.7, drum, ROOF, EDGE)
    lip = inward(drum, .45, *site(-3.6, 5.2))
    annulus(m, drum, lip, ROOF, WHITE)
    # The plant well on the north side stays open. The south half is roofed.
    m.cap(lip, 155.7, GREY)
    m.sides(lip[::-1], 155.7, lip[::-1], ROOF, SOFFIT)
    cut = 4.55
    south, points = [], [site(x, y) for x, y in ((-30, cut), (30, cut))]
    lx, ly = points[0]
    kx, ky = points[1][0]-lx, points[1][1]-ly

    def side(p):
        return kx*(p[1]-ly)-ky*(p[0]-lx)
    for p, q in edges(lip):
        if side(p) <= 0:
            south.append(p)
        if side(p)*side(q) < 0:
            t = side(p)/(side(p)-side(q))
            south.append((p[0]+(q[0]-p[0])*t, p[1]+(q[1]-p[1])*t))
    m.prism(south, 155.7, ROOF-.1, SOFFIT, cap=WHITE)
    # Divider, stair block and paired cooling towers inside the well.
    m.box(*site(.3, 9.5), 155.7, .4, 9.7, 5.1, WHITE, a, bottom=False)
    m.box(*site(6.1, 10.9), 155.7, 7.9, 5, 4.9, WHITE, a, bottom=False)
    m.box(*site(-6.9, 9.2), 155.7, 8.8, 5.7, 3.1, FRAME, a, bottom=False)
    for sx in (-9.1, -4.7):
        m.column(*site(sx, 9.2), 158.8, 1.75, .35, DARK, 14 if m.detail else 8, cap=metal("555e64"))
    # Low plant units on the south roof, up to the surveyed maximum.
    for px, py, w, d, h in ((-9.2, 1.2, 5.6, 3.4, 1.7), (-5.8, -.6, 3.2, 2.4, 2.3), (-1.4, 1.4, 4.2, 3.6, 2.2),
                            (3.2, .6, 3.6, 3.2, 2.75), (8.1, 1.8, 2.6, 4, 2)):
        m.box(*site(px, py), ROOF-.1, w, d, h+.1, WHITE, a, top=SOFFIT, bottom=False)
    # Upright fins follow the curved south rim.
    rim = [p for p in inward(drum, .2, *site(-3.6, 5.2)) if side(p) <= 0]
    rim.sort(key=lambda p: p[0])
    step = 1.05 if m.detail else 3.6
    for p, q in zip(rim, rim[1:]):
        n = max(1, round(hypot(q[0]-p[0], q[1]-p[1])/step))
        for i in range(n):
            t = (i+.5)/n
            m.box(p[0]+(q[0]-p[0])*t, p[1]+(q[1]-p[1])*t, ROOF, .22 if m.detail else .4, .3, 2.1,
                  EDGE, atan2(q[1]-p[1], q[0]-p[0]), bottom=False)


def podium(m):
    outline = [(WEST, SOUTH), (EAST, SOUTH), (EAST, NORTH), (WEST, NORTH)]
    shop = [(WEST+.4, SOUTH+1.1), (EAST-.1, SOUTH+1.1), (EAST-.1, NORTH-.3), (WEST+.4, NORTH-.3)]
    m.sides(shop, 0, shop, 6.2, GLASS)
    m.prism(outline, 6.2, PODIUM, PANEL, cap=DECK)
    walls = m.walls(outline)
    south, east, north, west = walls
    length = south.length
    # Plain cladding courses stand in for the painted mural, which is left out.
    courses = 14 if m.detail else 5
    for face in walls:
        for i in range(courses):
            h = 29.1/courses
            face.panel(face.length/2, 6.7+i*h, face.length-.5, h-.22, PANELS[(i*2+i//3) % 3], .07)
    for face in walls:
        face.box(face.length/2, PODIUM, face.length, .3, .95, EDGE, -.17)
        face.box(face.length/2, 5.85, face.length, .5, .45, EDGE, -.1)
    if m.detail:
        # Small garage louvres, scattered through the panels.
        for i in range(14):
            for face in (south, north):
                s, z = 3.2+(i*i*7.7+i*13.1) % (length-6.4), 7.95+(i*5+i//3) % 13*2.08
                face.panel(s, z, 2, .85, DARK, .12)
    for i in range(9):
        s = 1+i*(length-2)/8
        south.box(s, 0, .85, .85, 5.9, WHITE, -.55, top=False)
    for i in range(8):
        s = 1+(i+.5)*(length-2)/8
        lobby = i in (6, 7)
        if lobby:
            south.panel(s, .2, 5.2, 4.7, warm("c9ab7e") if i == 6 else PANE, -1.02)
            south.box(s, 0, .55, .55, 5.9, GOLD, -.6, top=False)
        elif i in (1, 4):
            south.panel(s, .7, 2.6, 2.6, warm("bfa580"), -1.02)
        if m.detail:
            for t in (-2.1, -.7, .7, 2.1):
                south.panel(s+t, .1, .12, 5.6, FRAME, -.98)
            south.panel(s, 3.8, 6, .12, FRAME, -.97)
    # Deck planting along the west edge and the low roof at its north end.
    m.box(-25.2, 17.2, PODIUM, 3.2, 10.6, 3.25, WHITE, bottom=False)
    for y, d in ((5.2, 9), (-11, 8)):
        m.box(-25.9, y, PODIUM, 1.9, d, .8, EDGE, top=GREEN, bottom=False)
    for y in (-13, -9.4, 2.4, 6.6):
        m.tree(-25.8, y, PODIUM+.75, 3.7)
    for x, y in ((21.8, -9.5), (22.2, 14)):
        m.box(x, y, PODIUM, 1.6, 7, .75, EDGE, top=GREEN, bottom=False)
        m.tree(x, y, PODIUM+.7, 3.4)
    if m.detail:
        for i in range(6):
            m.box(24, -6+i*2.4, PODIUM, 1.8, .7, .4, "f4f3ee", bottom=False)
        for x, tint in ((-17.5, "7d4a4c"), (-9.5, "55688a")):
            m.column(x, 21, PODIUM, 2.2, .06, tint, 16)


def build(m):
    podium(m)
    tower(m)
    terrace(m)
    crown(m)
