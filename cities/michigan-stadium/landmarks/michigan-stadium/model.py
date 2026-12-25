"""Michigan Stadium · Ann Arbor. A sunken bowl between two long brick and glass stands."""
from math import cos, pi, radians, sin
from art import (along, brick, curtain, display, edges, lit, metal, rectangle, seats, turf,
                 window)

PLACE = dict(name="Michigan Stadium", at=[-83.74872729, 42.26587396], angle=0,
             group="attraction", order=1, view=[0, -4, 22, 16.85, 50, -28], detail=110,
             replace=[], anchor=[0, 0, 46],
             clear=[[(-118, -92), (-92, -98), (-50, -122), (50, -122), (92, -98), (118, -82),
                     (118, 64), (92, 96), (50, 122), (-50, 122), (-92, 94), (-118, 60)]])

# Survey easting, northing and elevation of the local origin.
EAST, NORTH, BASE = 22.5, -14, 255.5
LIFT = 3.9      # keeps the pitch above the map's coarse 32 m ground grid
PITCH = LIFT+.05
NAVY = metal("253b62")
ROOF = "e4e3dc"
CONCRETE = "b9b6ac"
BRICK = brick("ad654b")
TRIM = "d9c9b4"
STEEL = "7590a5"

# One quadrant of the bowl: point on the field wall, then bearing, radius
# and height of the rim. The survey repeats it in the other three to 2 m.
QUARTER = [((34, 0), 0, 88.5, 20.7), ((34, 11), 8.5, 89.3, 20.7), ((34, 22), 17, 92.8, 20.7),
           ((34, 33), 25, 98, 20.7), ((34, 43), 33, 104.5, 20.7), ((32.5, 50), 41.5, 111.3, 21.2),
           ((28.5, 55.5), 50, 121.5, 24.8), ((23, 58.6), 58.5, 124.3, 25.2), ((16.5, 59.5), 66, 126, 25.3),
           ((11, 59.5), 74, 125.2, 25.3), ((5.5, 59.5), 82, 122.6, 25.3), ((0, 59.5), 90, 120.5, 25.3)]
RAKE = [(0, 0), (.25, .16), (.5, .36), (.78, .65), (1, 1)]


def bowl():
    first = [(p, (r*cos(radians(a)), r*sin(radians(a))), z) for p, a, r, z in QUARTER]
    flip = lambda rows, u, v: [((u*p[0], v*p[1]), (u*q[0], v*q[1]), z) for p, q, z in rows]
    return (first + flip(first[-2::-1], -1, 1) + flip(first[1:], -1, -1)
            + flip(first[-2:0:-1], 1, -1))


def rise(t):
    for (a, u), (b, v) in zip(RAKE, RAKE[1:]):
        if t <= b:
            return u+(v-u)*(t-a)/(b-a)
    return 1


def seat(rib, t, up=0):
    """Point on the seating rake, from the field wall (0) to the rim (1)."""
    inner, outer, top = rib
    low = 1.2+LIFT
    return (*along(inner, outer, t), low+(top-low)*rise(t)+up)


def site(*points):
    """Survey coordinates to a counterclockwise local ring."""
    ring = [(x-EAST, y-NORTH) for x, y in points]
    area = sum(a*d-b*c for (a, b), (c, d) in edges(ring))
    return ring if area > 0 else ring[::-1]


def field(m):
    ribs = bowl()
    m.cap([p for p, _, _ in ribs], PITCH, "a95f4c")
    m.cap(rectangle(0, 0, 59, 116), PITCH+.07, turf("3f7a45"))
    white = "f4f2e4"
    z = PITCH+.14
    for s in (-1, 1):
        m.cap(rectangle(0, s*50.29, 48.77, 9.14), z, "263d66")
        m.cap(rectangle(s*25.2, 0, 1.6, 112.9), z, white)
        m.cap(rectangle(0, s*55.65, 48.8, 1.6), z, white)
        y = s*54.86
        gold = "f2ca45"
        m.column(0, s*56.6, PITCH, .2, 3.1, gold, 6)
        m.wire((0, s*56.6, PITCH+3), (0, y, PITCH+3.05), .15, gold)
        m.wire((-2.82, y, PITCH+3.05), (2.82, y, PITCH+3.05), .13, gold)
        for x in (-2.82, 2.82):
            m.wire((x, y, PITCH+3.05), (x, y, PITCH+13.7), .13, gold)
    for j in range(-10, 11):
        m.cap(rectangle(0, j*4.572, 48.77, .36 if j % 10 == 0 or not j % 2 else .2), z+.05, white)
    if m.detail:
        for j in range(-49, 50):
            if j % 5:
                for x in (-6.1, 6.1):
                    m.cap(rectangle(x, j*.9144, .7, .16), z+.05, white)


def seating(m):
    ribs = bowl()
    rows = 30
    lower, upper = seats("7488a8"), seats("5b86b6")
    for i, (a, b) in enumerate(edges(ribs)):
        # Brick field wall, then stepped benches.
        m.quad((*a[0], PITCH-1), (*a[0], 1.2+LIFT), (*b[0], 1.2+LIFT), (*b[0], PITCH-1), BRICK)
        if m.detail:
            for j in range(rows):
                s, t = j/rows, (j+1)/rows
                tint = lower if t <= .78 else upper
                p, q, u, v = seat(a, s), seat(b, s), seat(b, t), seat(a, t)
                e, f = (*p[:2], v[2]), (*q[:2], u[2])
                m.quad(q, p, e, f, tint)
                m.quad(f, e, v, u, tint)
        else:
            for (s, _), (t, _) in zip(RAKE, RAKE[1:]):
                m.quad(seat(b, s), seat(a, s), seat(a, t), seat(b, t), lower if t < .8 else upper)
    # Radial stairs and the pale cross aisle under the upper rows.
    for i, r in enumerate(ribs):
        p, q = ribs[i-1], ribs[(i+1) % len(ribs)]
        def side(t, w):
            c, u, v = seat(r, t, .75 if m.detail else .16), seat(p, t), seat(q, t)
            dx, dy = v[0]-u[0], v[1]-u[1]
            k = w/(dx*dx+dy*dy)**.5
            return c[0]+dx*k, c[1]+dy*k, c[2]
        for (s, _), (t, _) in zip(RAKE, RAKE[1:]):
            m.quad(side(s, .55), side(s, -.55), side(t, -.55), side(t, .55), "bdb5a4")
        up = .85 if m.detail else .22
        m.quad(seat(q, .772, up), seat(r, .772, up), seat(r, .796, up), seat(q, .796, up), "cfd3d2")
    # The players' tunnel opens at midfield on the east side.
    for a, b, z0, z1 in (((34, -2.6), (46, -2.6), 5.8, 8.1), ((46, 2.6), (34, 2.6), 8.1, 5.8)):
        m.quad((*a, PITCH), (*b, PITCH), (*b, z1), (*a, z0), BRICK)
    m.quad((34, -2.6, 5.8), (46, -2.6, 8.1), (46, 2.6, 8.1), (34, 2.6, 5.8), "39404a")
    m.quad((33.9, 2.4, PITCH), (33.9, -2.4, PITCH), (33.9, -2.4, 5.7), (33.9, 2.4, 5.7), "262a30")


def rim(m):
    """Louvered back of the end stands on a steel frame, with the gate openings below."""
    ribs = bowl()
    n = len(ribs)
    for i, (a, b) in enumerate(edges(ribs)):
        if min(a[2], b[2]) < 21:
            continue
        (p, h), (q, k) = (a[1], a[2]), (b[1], b[2])
        m.quad((*p, h-3.4), (*q, k-3.4), (*q, k+1.1), (*p, h+1.1), NAVY)
        m.quad((*q, k), (*p, h), (*p, h+1.1), (*q, k+1.1), NAVY)
        c, d = along((0, 0), p, .935), along((0, 0), q, .935)
        m.quad((*d, k-3.4), (*q, k-3.4), (*p, h-3.4), (*c, h-3.4), "566477")
        w = m.wall(c, d)
        w.panel(w.length/2, 8, w.length, min(h, k)-11.4, BRICK, 0)
        for s in (.27, .73):
            w.panel(w.length*s, 12, w.length*.29, 6.4,
                    lit("e9bd86") if (i+s*10) % 5 < 1.4 else "39414b", .08)
        m.column(*along((0, 0), p, .992), 8, .34, h-11.4, STEEL, 6, cap=False)
        if m.detail:
            m.beam((*along((0, 0), p, .992), h-6.2), (*along((0, 0), q, .992), k-6.2), .15, STEEL, 4)
            m.beam((*along((0, 0), p, .992), h-6.2), (*along(p, q, .5), h-3.5), .13, STEEL, 4)
            m.beam((*along((0, 0), q, .992), k-6.2), (*along(p, q, .5), k-3.5), .13, STEEL, 4)
    for i in range(n):
        p, z = ribs[i][1], ribs[i][2]
        if z > 25 and abs(p[0]) > 32:
            x, y = along((0, 0), p, 1.003)
            m.wire((x, y, z), (x, y, z+9.5), .09, "e6e6df")
            m.quad((x, y, z+7.7), (x+2.7, y, z+7.5), (x+2.7, y, z+9.1), (x, y, z+9.3),
                   "f0c33e" if i % 2 else "2d4a7d")


def board(m, x, y, top, side):
    """Video board carried clear of the rim on eight round columns. No graphics."""
    m.box(x, y, top-16.76, 46.33, 2.8, 16.76, NAVY)
    # The screen faces the pitch: south from the north end, north from the south.
    w = m.wall((x-side*23.16, y-side*1.4), (x+side*23.16, y-side*1.4))
    w.panel(23.16, top-15.9, 40.6, 13.3, display("477bb4"), .12)
    for j in range(8):
        m.column(x+(j-3.5)*5.55, y, 9, .95, top-25.7, "a9c0cc", 10 if m.detail else 6, cap=False)
        if m.detail:
            m.column(x+(j-3.5)*5.55, y, 9, 1.45, 5.6, CONCRETE, 8)


def pavilion(m, ring, faces, top=45.7, sill=16):
    """Brick stair tower with one tall arched light on each named side."""
    m.prism(ring, 1, top, BRICK, ROOF)
    walls = m.walls(ring)
    for w in walls:
        w.panel(w.length/2, top-1.5, w.length, .5, TRIM, .1)
    for i in faces:
        w = walls[i]
        s, h = w.length/2, top-4.6-sill
        width = min(3.5, w.length*.4)
        w.arch(s, sill, width, h, curtain("47647f"), .1, 8 if m.detail else 4)
        if m.detail:
            for j in range(1, 6):
                w.panel(s, sill+j*h/6.3, width, .9, NAVY, .15)
            w.panel(s, sill, .2, h-width/2, TRIM, .2)


def screen(m, ring, faces, top, street, bays):
    """Two storeys of brick arches along the street."""
    m.prism(ring, 1, top, BRICK, ROOF)
    for i in faces:
        w = m.walls(ring)[i]
        step = w.length/bays
        mid = street+(top-street)*.44
        w.panel(w.length/2, mid, w.length, .55, TRIM, .12)
        w.panel(w.length/2, top-1.7, w.length, .6, TRIM, .12)
        for j in range(bays):
            s = step*(j+.5)
            n = 7 if m.detail else 3
            w.arch(s, street+.4, step*.6, mid-street-1.7, "353b43", .1, n)
            on = (7*j+i) % 5 == 0
            w.arch(s, mid+1.7, step*.6, top-mid-4.9, window("e6bd83")
                   if on else "50677a", .1, n)
            if m.detail:
                w.panel(s, mid+1.7, .2, top-mid-5.4, TRIM, .16)
                w.panel(s, mid+4.6, step*.6, .2, TRIM, .16)
                w.box(step*j+.5, street-3, 1, .7, top-street+1.3, BRICK, .3)


def stand(m, inner, outer, sign, raised):
    """Suites above an open concourse. The inner line faces the pitch."""
    plan = site(*inner, *outer[::-1])
    back = [(x+sign*4, y) for x, y in inner]
    m.prism(plan, 1, 20.7, CONCRETE)
    recess = site(*back, *outer[::-1])
    m.prism(recess, 20.7, 26, "3a434f", cap=False)
    m.prism(plan, 26, 40.5, NAVY, ROOF, bottom=True)
    # Parapets either side of the sunken plant roof.
    lip = site(*inner, *[(x+sign*2.6, y) for x, y in inner[::-1]])
    m.prism(lip, 40.5, 44.4, NAVY, ROOF)
    lean = site(*inner)
    if (lean[0][1] < lean[-1][1]) != (sign > 0):
        lean = lean[::-1]
    # Pitch side runs so that each wall's outside looks over the seats.
    for a, b in zip(lean[::-1], lean[-2::-1]):
        w = m.wall(a, b)
        for z, h in ((27.4, 3), (32.1, 3.1), (36.8, 2.9)):
            w.panel(w.length/2, z, w.length, h, curtain("58788f"), .1)
        w.panel(w.length/2, 20.8, w.length, 1.1, "d9dcd8", .15)
        if m.detail:
            count = max(1, round(w.length/4.6))
            for j in range(count):
                w.panel(w.length*(j+.5)/count, 27.4, .22, 12.3, NAVY, .17)
            for j in range(max(1, round(w.length/9))):
                w.box(w.length*(j+.5)/max(1, round(w.length/9)), 20.7, .8, .8, 5.3, CONCRETE, -.8)
    # Glazed end walls between the brick towers and the pitch.
    for a, b, flip in ((inner[0], outer[0], sign < 0), (inner[-1], outer[-1], sign > 0)):
        p, q = [(x-EAST, y-NORTH) for x, y in ((a, b) if flip else (b, a))]
        w = m.wall(p, q)
        for z, h in ((27.4, 3), (32.1, 3.1), (36.8, 2.9)):
            w.panel(w.length/2, z, w.length-2, h, curtain("58788f"), .1)
    x0 = (inner[len(inner)//2][0]+sign*9.4)-EAST
    if raised:
        lo, hi = raised
        m.box(x0+sign*.5, (lo+hi)/2-NORTH, 40.5, 14.6, hi-lo, 3.2, "c8d0d2", top=ROOF)
    for y, d, h in ((47, 9, 2.6), (30, 11, 3.2), (13, 9, 2.4), (-49, 12, 3), (-66, 8, 2.5)):
        m.box(x0+sign*(1.5 if y < 40 else -1), y-NORTH, 40.5, 6.2, d, h, "b4bdc0", top="d3d6d2")
        if m.detail:
            for k in (-1, 1):
                m.column(x0+sign*(1.5 if y < 40 else -1), y-NORTH+k*d*.24, 40.5+h, 1.25, .35, "6c7a82", 8)
    # Floodlight racks stand on the pitch-side parapet.
    for y in (36, 6, -34, -62):
        x = min(inner, key=lambda p: abs(p[1]-y))[0]+sign*1.6-EAST
        y -= NORTH
        for k in (-4.4, 4.4):
            m.column(x, y+k, 44.4, .16, 1.6, STEEL, 5, cap=False)
        m.box(x, y, 45.5, .8, 11.6, 1.6, "4c5963")
        w = m.wall((x-sign*.4, y+sign*5.8), (x-sign*.4, y-sign*5.8))
        if m.detail:
            for j in range(8):
                w.panel(1.45*(j+.5), 45.75, 1.05, 1.1, lit("fff4dc"), .08)
        else:
            w.panel(5.8, 45.75, 10.4, .85, lit("fff4dc"), .08)
        m.light(x-sign*2.2, y, 45.6, 15, "fff0d2", True)


WEST_IN = [(-62, 73), (-62.5, 62), (-66, 50), (-68.5, 36), (-68.5, -44), (-67, -56),
           (-64, -74), (-60.5, -88), (-58.5, -96.5)]
WEST_OUT = [(-72.5, 77.5), (-76, 70), (-79.5, 58), (-82, 45), (-85.5, 45), (-85.5, -71),
            (-80, -74), (-77, -92), (-72.5, -106)]
EAST_IN = [(104.5, 69.5), (106, 60), (110, 48), (113, 34), (113.5, 18), (114, -50),
           (113, -70), (108, -86), (104, -95)]
EAST_OUT = [(114.5, 78), (117, 70), (120, 60), (124, 46), (129, 46), (129, -67),
            (123.5, -76), (120, -90), (116, -104)]


def build(m):
    field(m)
    seating(m)
    rim(m)
    board(m, -.5, 124.5, 45.3, 1)
    board(m, 2.5, -123.6, 45.7, -1)
    stand(m, WEST_IN, WEST_OUT, -1, (-38, -2))
    stand(m, EAST_IN, EAST_OUT, 1, None)
    # Four brick corner towers, starting at the glazed end wall.
    towers = [([(-72.5, 77.5), (-80.5, 81.5), (-87, 72), (-90, 58), (-92, 45), (-82, 45), (-79.5, 58), (-76, 70)], (0, 2), 17),
              ([(-80, -73), (-92, -73), (-89.5, -88), (-85, -103), (-81.5, -110.5), (-72.5, -106), (-77, -92)], (1, 4), 17),
              ([(125, 84), (114.5, 78), (117, 70), (120, 60), (124, 46), (134, 46), (131.5, 60), (128.5, 73)], (0, 6), 12),
              ([(116, -104), (126, -110.5), (130.5, -98), (134.5, -84), (137, -67), (125, -67), (123.5, -76), (120, -90)], (0, 2), 13)]
    for points, faces, sill in towers:
        pavilion(m, site(*points), faces, sill=sill)
    # West: a detached brick screen along Main Street, tied back over an areaway.
    screen(m, site((-94.5, 45), (-94.5, -73), (-89.5, -73), (-89.5, 45)), (0,), 36.5, 14, 14)
    m.box(-87.5-EAST, -14-NORTH, 1, 4, 118, 24.5, CONCRETE)
    for j in range(11):
        m.box(-87.5-EAST, 39-j*10.6-NORTH, 34.6, 4, 2.2, 1.6, NAVY)
    # East: the arcaded concourse block has a taller entrance bay.
    screen(m, site((129, -67), (139, -67), (139, 46), (129, 46)), (1,), 36, 5.6, 14)
    pavilion(m, rectangle(131.8-EAST, 24-NORTH, 16.4, 12.4), (1,), 44.7, 7)
    # Low brick service buildings under the south stand.
    m.prism(site((57, -147), (77, -143), (75, -134), (57, -137.5)), 8, 20.4, BRICK, ROOF)
    m.prism(site((79, -142), (101, -129.5), (97, -122.5), (78, -133.5)), 8, 19.8, BRICK, ROOF)
    # Three slender rooftop masts reach the survey maximum.
    for x, y, z in ((-75, -99, 40.5), (-77, 67, 45.7), (125, 21, 44.7)):
        m.column(x-EAST, y-NORTH, z, .2, 49.6-z, STEEL, 5, .1)
        m.column(x-EAST, y-NORTH, 48.9, .34, .7, lit("ff5a49"), 6)
