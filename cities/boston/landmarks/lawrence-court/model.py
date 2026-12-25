"""Lawrence Court. Two brick mansard blocks over one garage, with a corner turret.

Local metres sit on the sidewalk at Columbus Avenue and Dartmouth Street.
The rings follow the city's survey. OUT moves each side from the surveyed roof
line to the wall, as measured in the 2021 lidar returns.
"""
from math import hypot, pi, cos, sin
from art import (brick, metal, glass, warm, washed, shingle, standing_seam,
                 turf, pavers, circle, edges)

PLACE = dict(
    name="Lawrence Court", at=[-71.0753605, 42.3455142], angle=0,
    group="building", detail=60,
    replace=[[0, 0, 4, 4], [13.4, -15.3, 4, 4]],
    view=[5, -3, 7, 19.25, 56, 207], anchor=[7.5, 13.5, 20],
)

RED = brick("ab604e")
STONE = "8d776a"
TRIM = "716a68"
SLATE = shingle("62646b")
BLUE = "71859a"
BRONZE = standing_seam("5d453c")
COPPER = standing_seam("9dbcab")
LEDGE = "8da396"
SASH = "3a3d44"
DARK = glass("46545f")
LIT = [warm("8a7350"), warm("7c7461"), warm("94784c")]
ROOF = "77767a"
DECK = "b3a899"
STEEL = metal("b9bdc0")

EAVE, PARAPET, FLAT = 11.4, 14.3, 13.75
FLOORS = ((2.0, 2.05), (5.4, 2.1), (8.55, 1.95))

# Counterclockwise surveyed roof lines. Edge 0 starts at the first point.
A = [(-13.4, -8.1), (-5.6, -14.5), (10.9, 3.75), (12.7, 4.2), (9.6, 12.6), (5.5, 12.6)]
A_OUT = [.3, .85, .4, .35, 0, .35]
B = [(11.08, -24.8), (20.34, -21.48), (14.9, -6.22), (5.48, -9.58)]
B_OUT = [.75, .4, .3, .4]
TOWER = (7.5, 13.5)
TERRACES = (8.0, 13.2, 18.8, 24.2)


def offset(ring, amounts):
    """Move each edge outward by its own distance and intersect neighbours."""
    lines = []
    for ((x, y), (u, v)), d in zip(edges(ring), amounts):
        n = hypot(u-x, v-y)
        dx, dy = (u-x)/n, (v-y)/n
        lines.append((x+dy*d, y-dx*d, dx, dy))
    out = []
    for (x, y, a, b), (u, v, c, d) in zip(lines[-1:]+lines[:-1], lines):
        t = ((u-x)*d-(v-y)*c)/(a*d-b*c)
        out.append((x+a*t, y+b*t))
    return out


def occupied(key):
    """The same few rooms are lit at both levels of detail."""
    n = (key*7919+key*key*31) % 101
    return LIT[n % 3] if n < 24 else DARK


def sash(m, w, s, z, wide, high, key, out=.04, stone=True, frame=SASH):
    w.panel(s, z, wide, high, occupied(key), out+.03)
    if not m.detail:
        return
    w.panel(s, z-.07, wide+.16, high+.14, frame, out)
    w.panel(s, z+high*.5, wide, .07, frame, out+.05)
    if stone:
        w.box(s, z-.22, wide+.36, .18, .15, STONE, .08)
        w.box(s, z+high+.07, wide+.36, .14, .2, STONE, .06)


def dormer(m, w, s, wide, front, key, count=1, back=-.75):
    """A flat-headed metal dormer standing on the eave."""
    depth = front-back
    w.box(s, EAVE+.05, wide, depth, 2.15, BLUE, (front+back)/2, False)
    w.box(s, EAVE+2.2, wide+.4, depth+.25, .2, TRIM, (front+back)/2+.1)
    each = (wide-.3)/count
    for i in range(count):
        sash(m, w, s+(i-(count-1)/2)*each, EAVE+.4, min(1.0, each-.2), 1.6,
             key+i, front, False, "c2ccd2")


def bay(m, w, s, wide, front, depth, low, key, clad=False, dormers=True, high=EAVE):
    """A canted projection. Brick pavilions reach the ground, metal bays hang."""
    ring = [w.xy(s-wide/2), w.xy(s-front/2, depth), w.xy(s+front/2, depth), w.xy(s+wide/2)]
    m.prism(ring, low, high, BLUE if clad else RED, cap=TRIM, bottom=low > 1)
    faces = [m.wall(a, b) for a, b in list(edges(ring))[:3]]
    for j, (z, h) in enumerate(FLOORS):
        if z < low or z+h > high:
            continue
        for i, face in enumerate(faces):
            if face.length < .8:
                continue
            width = min(1.15, face.length-.4)
            sash(m, face, face.length/2, z, width, h, key+j*3+i, .04, not clad,
                 "aebac3" if clad else SASH)
            if clad and m.detail:
                face.panel(face.length/2, z-.95, face.length-.3, .55, "60748a", .04)
    grow = [w.xy(s-wide/2-.28), w.xy(s-front/2-.2, depth+.36),
            w.xy(s+front/2+.2, depth+.36), w.xy(s+wide/2+.28)]
    m.prism(grow, high-.22, high+.05, TRIM, cap=LEDGE, bottom=True)
    if clad and m.detail:
        for z in (low, 4.75, 7.95):
            if z >= low:
                m.prism([w.xy(s-wide/2-.08), w.xy(s-front/2-.06, depth+.1),
                         w.xy(s+front/2+.06, depth+.1), w.xy(s+wide/2+.08)],
                        z, z+.16, TRIM, bottom=True)
    if dormers:
        dormer(m, w, s, min(front, 2.3), depth-.2, key+11, 2 if front > 1.9 else 1)


def door(m, w, s, floor=1.15):
    w.panel(s, floor, 1.7, 2.9, STONE, .05)
    w.panel(s, floor+.05, 1.4, 2.2, "6d3522", .09)
    w.panel(s, floor+2.33, 1.4, .4, DARK, .09)
    steps = 6 if m.detail else 1
    for i in range(steps):
        h = floor*(i+1)/steps
        run = 1.75-i*.29 if m.detail else 1.1
        w.box(s, 0, 1.75, run, h, STONE, run/2, None)
    if m.detail:
        w.panel(s, floor+.1, .05, 2.1, "3f2018", .12)
        for x in (-.95, .95):
            m.beam(w.pt(s+x, .95, 1.75), w.pt(s+x, floor+.95, .1), .04, "2f3236", 4)
            for d in (.1, .9, 1.75):
                base = floor*(1.75-d)/1.75
                m.beam(w.pt(s+x, base, d), w.pt(s+x, base+.95, d), .03, "2f3236", 4)


def shell(m, ring, wall, top, inner, slopes):
    """Brick walls, a projecting eave, the steep top storey and its parapet."""
    m.prism(wall, 0, EAVE, RED, cap=False)
    m.prism(top["eave"], EAVE-.24, EAVE+.04, TRIM, cap=LEDGE, bottom=True)
    for (a, b), (c, d), paint in zip(edges(wall), edges(ring), slopes):
        m.quad((*a, EAVE), (*b, EAVE), (*d, PARAPET), (*c, PARAPET), paint)
    m.cap(ring, PARAPET, TRIM, holes=[inner])
    m.sides(inner[::-1], FLAT, inner[::-1], PARAPET, ROOF)
    m.cap(inner, FLAT, ROOF)


def sloping_arch(m, w, s, z, wide, high, paint, out):
    """An arched pane lying on the corner facet of the mansard."""
    r = wide/2
    points = [(-r, 0), (r, 0)]+[(r*cos(pi*i/8), high-r+r*sin(pi*i/8)) for i in range(9)]
    pts = [w.pt(s+x, z+y, out-.5*(z+y-EAVE)/(PARAPET-EAVE)) for x, y in points]
    for a, b in zip(pts[1:], pts[2:]):
        m.tri(pts[0], a, b, paint)


def turret(m):
    x, y = TOWER
    ring = circle(x, y, 2.5, 8)
    m.prism(ring, 0, 15.2, RED, cap=False)
    storeys = (*FLOORS, (11.95, 1.95))
    for i, w in enumerate(m.walls(ring)):
        # Three rear faces are inside the block below the roof.
        if i in (4, 5, 6):
            continue
        for j, (z, h) in enumerate(storeys):
            sash(m, w, w.length/2, z, 1.05, h, 211+i*5+j*3)
            if m.detail:
                w.panel(w.length/2, z-1.0, 1.15, .6, brick("8a4738"), .03)
        if m.detail:
            w.panel(w.length/2, 14.35, 1.15, .4, brick("8a4738"), .03)
    # A flared skirt carries the small round windows below the spire.
    eave, waist = circle(x, y, 2.98, 8), circle(x, y, 2.3, 8)
    m.prism(circle(x, y, 2.75, 8), 14.9, 15.2, TRIM, cap=False)
    m.prism(eave, 15.15, 15.32, TRIM, cap=False, bottom=True)
    m.prism(eave, 15.32, 16.5, COPPER, cap=False, roof=waist)
    m.column(x, y, 16.5, 2.42, 2.95, COPPER, 8, 0)
    m.column(x, y, 19.35, .07, .5, metal("7f9f90"), 5, .01)
    for i in range(8):
        a = pi/8+i*pi/4
        u, v = cos(a), sin(a)
        cx, cy = x+2.3*u, y+2.3*v
        m.box(cx, cy, 15.62, .5, 1.05, .8, BLUE, a, COPPER)
        if m.detail:
            w = m.wall((cx+.26*u+.4*v, cy+.26*v-.4*u), (cx+.26*u-.4*v, cy+.26*v+.4*u))
            w.arch(.4, 15.75, .56, .56, DARK, .03, 6)


def columbus_block(m):
    wall = offset(A, A_OUT)
    ring = offset(A, [-.2, .85, -.1, -.1, 0, -.1])
    inner = offset(A, [-.5, .55, -.4, -.4, -.3, -.4])
    eave = offset(A, [.6, .87, .75, .75, 0, .75])
    shell(m, ring, wall, dict(eave=eave), inner,
          (SLATE, BRONZE, SLATE, SLATE, SLATE, SLATE))
    end, rear, corner, dart, _, front = m.walls(wall)

    # Four stacked homes face the avenue, one pavilion and one stoop each.
    for i, s in enumerate((6.0, 12.0, 18.2, 24.3)):
        bay(m, front, s, 3.5, 2.35, 1.05, 0, 17+i*23)
        gate = s-2.75
        for j, (z, h) in enumerate(FLOORS):
            if j:
                sash(m, front, gate-.55, z, .8, h, 31+i*9+j*5)
                sash(m, front, gate+.6, z, .65, h, 33+i*11+j*7)
        door(m, front, gate)
        dormer(m, front, gate, 1.35, .25, 40+i*13)

    # The entrance arch is cut below a hanging bay beside the turret.
    for s in (1.2, 3.1):
        for j, (z, h) in enumerate(FLOORS):
            sash(m, dart, s, z, .95, h, int(s*10)+j*8)
    dormer(m, dart, 2.15, 1.35, .25, 61)
    bay(m, dart, 5.75, 2.6, 2.2, 1.05, 4.6, 73, True)
    dart.arch(6.0, .1, 2.2, 4.1, STONE, .05, 10)
    dart.arch(6.0, .1, 1.9, 3.95, "2b2628", .08, 10)

    for j, (z, h) in enumerate(FLOORS):
        sash(m, corner, corner.length/2, z, .8, h, 90+j*4)
    sloping_arch(m, corner, corner.length/2, EAVE+.35, 1.05, 2.0, "d5dad8", .06)
    sloping_arch(m, corner, corner.length/2, EAVE+.47, .8, 1.76, DARK, .1)

    # The garden side is flush, with bronze cladding at the top storey.
    for i, s in enumerate((2.3, 10.3, 13.5, 21.7)):
        bay(m, rear, s, 1.95, 1.75, .65, 1.9, 101+i*17, True, dormers=False, high=13.6)
        w = m.wall(rear.xy(s-.87, .65), rear.xy(s+.87, .65))
        sash(m, w, .87, EAVE+.2, 1.0, 1.7, 131+i*7, .04, False, "aebac3")
    for i, s in enumerate((4.6, 6.3, 7.8, 15.8, 17.3, 19.4)):
        for j, (z, h) in enumerate(FLOORS):
            sash(m, rear, s, z+(.4 if not j else 0), .85, h-(.4 if not j else 0), 140+i*6+j*11)
        if i % 2 == 0:
            sash(m, rear, s, EAVE+.35, .85, 1.6, 170+i*5, .04, False)
    for s in (2.6, 5.4, 7.6):
        for j, (z, h) in enumerate(FLOORS[1:]):
            sash(m, end, s, z, .8, h, 190+int(s*4)+j*7)


def dartmouth_block(m):
    wall = offset(B, B_OUT)
    ring = offset(B, [.35, -.1, -.1, 0])
    inner = offset(B, [.05, -.4, -.4, -.3])
    eave = offset(B, [1.2, .8, .7, .8])
    shell(m, ring, wall, dict(eave=eave), inner, (SLATE,)*4)
    south, street, north, garden = m.walls(wall)
    n = street.length
    bay(m, street, 2.0, 3.3, 2.5, 1.1, 0, 307)
    bay(m, street, n/2, 2.7, 2.2, 1.0, 4.6, 331, True)
    bay(m, street, n-2.0, 3.3, 2.5, 1.1, 0, 353)
    for s in (4.75, n/2, n-4.75):
        door(m, street, s)
    for i, s in enumerate((4.6, 6.1, n-6.1, n-4.6)):
        for j, (z, h) in enumerate(FLOORS):
            if j or i in (1, 2):
                sash(m, street, s, z, .72, h, 370+i*7+j*5)
    for i, s in enumerate((5.1, n-5.1)):
        dormer(m, street, s, 1.35, .25, 391+i*4)
    # One small metal bay hangs from the second storey at each end.
    for i, w in enumerate((south, north)):
        s = w.length/2
        bay(m, w, s, 2.6, 2.1, .75, 4.55, 402+i*9, True, dormers=False, high=7.7)
        for x in (1.7, w.length-1.7):
            for j in (0, 2):
                z, h = FLOORS[j]
                sash(m, w, x, z, .85, h, 415+i*13+j*3+int(x))
        dormer(m, w, s, 1.35, .15, 431+i*6)
    for i, s in enumerate((2.2, 5.4, 8.1, 10.8, garden.length-2.2)):
        for j, (z, h) in enumerate(FLOORS):
            sash(m, garden, s, z+.1, .95, h-.1, 441+i*5+j*13)
        if i % 2 == 0:
            dormer(m, garden, s, 1.35, .15, 470+i*3)


def garden_and_garage(m):
    """The planted deck and driveway join the two blocks above one garage."""
    ring = [(-4.1, -15.4), (8.5, -25.6), (10.3, -24.95), (4.9, -9.75), (3.75, -5.75)]
    m.prism(ring, -.8, 1.85, RED, cap=turf("73805b"))
    walls = m.walls(ring)
    portal = walls[3]
    portal.panel(portal.length/2, 0, 3.0, 1.62, "393a3e", .05)
    lane = [(4.95, -9.5), (14.4, -6.15), (13.3, -2.5), (4.0, -5.75)]
    m.prism(lane, -.3, .09, pavers("6f6966"))
    # A brick planter follows the walk to the raised ground floor.
    for a, b in (((4.3, -5.2), (11.3, -2.2)),):
        w = m.wall(a, b)
        w.box(w.length/2, 0, w.length, .9, 1.5, RED, 0, "554639")
        w.box(w.length/2, 1.5, w.length-.3, .62, .5, "5f7a45", 0)
    if m.detail:
        path = m.wall((-1.4, -15.4), (4.2, -9.2))
        path.box(path.length/2, 1.86, path.length, 1.0, .05, pavers("a08a7d"), 0)
        for x, y, r in ((1.4, -18.2, .6), (4.2, -20.6, .75), (6.9, -22.5, .6),
                        (6.0, -17.0, .55), (3.6, -13.7, .6)):
            m.ellipsoid(x, y, 2.3, r, r, .55, "68814e", 7, 4)


def rooftops(m):
    wall = m.wall(A[5], A[0])
    street = m.wall(B[1], B[2])
    # Terraces and skylights are large enough to read from above at any scale.
    for i, s in enumerate(TERRACES):
        wide = (4.6, 4.0, 4.4, 3.9)[i]
        wall.box(s, FLAT+.02, wide, 3.2, .12, DECK, -7.6)
        wall.box(s-1.6, FLAT+.14, 1.0, 2.7, .55, STEEL, -6.6, glass("6d7d88"))
        wall.box(s-(.9, .3, 1.1, .5)[i], FLAT, .95, .95, .95, STEEL, -(2.4, 1.9, 2.1, 2.6)[i], "909598")
    # The corner home has its own deck behind the Dartmouth Street parapet.
    dart = m.wall(A[3], A[4])
    dart.box(4.2, FLAT+.02, 6.6, 2.5, .12, DECK, -1.9)
    street.box(8.1, FLAT+.02, 14.2, 6.3, .16, DECK, -4.2)
    for s in (4.8, 11.4):
        street.box(s, FLAT+.18, 1.7, 3.0, .55, STEEL, -4.6, glass("6d7d88"))
    for s in (1.6, 6.9, 13.9):
        street.box(s, FLAT, .95, .95, .95, STEEL, -8.6, "909598")
    if not m.detail:
        return
    for i, s in enumerate(TERRACES):
        wall.box(s+(.9, .5, 1.1, .7)[i], FLAT, .85, .85, .8, STEEL, -3.5, "909598")
        wall.box(s+.5, FLAT, 1.0, 2.2, .7, "c9ced0", -4.9, "dfe2e2")
        for k in range(3):
            m.column(*wall.xy(s+1.7+k*.3, -4.2), FLAT, .06, 1.5, "dcdcd8", 5)
        wall.box(s+2.25, FLAT+.1, .08, 3.0, .95, "a18c78", -7.6)
        wall.box(s+(.4, 1.0, .1, .7)[i], FLAT+.14, 1.3, .7, .45,
                 ("566276", "8b8175", "55595e", "8b8175")[i], -(8.2, 7.2, 8.4, 7.7)[i])
    for s in (3.2, 9.0, 12.6):
        m.column(*street.xy(s, -8.3), FLAT, .07, 1.5, "dcdcd8", 5)
        street.box(s, FLAT+.18, 1.4, .7, .45, "8b8175", -2.1)
    rail = [street.pt(s, FLAT+1.12, d) for s, d in ((1.1, -1.1), (1.1, -7.2), (15.1, -7.2), (15.1, -1.1))]
    m.rail(rail, .035, "4a4d52", 4)
    for s in range(1, 16, 2):
        m.beam(street.pt(s+.1, FLAT, -7.2), street.pt(s+.1, FLAT+1.1, -7.2), .03, "4a4d52", 4)


def build(m):
    columbus_block(m)
    dartmouth_block(m)
    turret(m)
    garden_and_garage(m)
    rooftops(m)
    x, y = m.wall(A[3], A[4]).xy(6.0, 1.2)
    m.light(x, y, 3.0, 4, "ffbd82")
