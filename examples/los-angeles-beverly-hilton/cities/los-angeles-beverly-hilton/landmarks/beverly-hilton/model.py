"""The Beverly Hilton's three-winged guest tower on Wilshire Boulevard."""
from math import cos, hypot, radians, sin
from art import circle, clear_glass, edges, glass, metal, turf, warm


def wing(angle, u, v):
    """A point u metres out along a wing and v metres to its left."""
    a = radians(angle)
    return (u*cos(a)-v*sin(a), u*sin(a)+v*cos(a))


NORTH, SOUTH = 109.6, 219.5
RING = [(.73, -9.27), (60.05, -9.27), (60.05, 9.85), (2.76, 9.93),
        wing(NORTH, 52.3, -5.93), wing(NORTH, 52.3, 5.8),
        wing(NORTH, 54.3, 5.8), wing(NORTH, 54.3, 12.55), (-15.11, 5),
        wing(SOUTH, 55.8, -13.49), wing(SOUTH, 55.8, .8),
        wing(SOUTH, 57.9, .8), wing(SOUTH, 57.9, 7.63)]
# Depth from the slab edge to the room wall on each side. End walls stay near flush.
DEPTH = [1.6, .3, .95, .95, .3, .3, 1.6, 1.6, 1.6, .3, .3, 1.6, 1.6]
ROOMS = [i for i, d in enumerate(DEPTH) if d > .5]

# Attached low blocks that survived the 2024 clearance.
HALL = [(2.85, 10), (60.15, 10), (60.15, -9.4), (78.7, -9.4),
        (78.7, 44.7), (45.4, 44.7), (45.4, 52.2), (36.9, 52.2), (36.9, 39), (-7.5, 39)]
FAN = [(-13.1, -25.2), (10.9, -53.6), (27, -41.5), (31.4, -36.8),
       (35.2, -30.2), (38.4, -21), (40.4, -9.35), (0.75, -9.35)]
SITE = [(78.7, -6.9), (78.7, 44.7), (45.4, 44.7), (45.4, 52.2), (36.9, 52.2), (36.9, 39),
        (-7.6, 39), (-12, 51.3), (-23, 47.3), (-23.7, 49.2), (-30, 46.9), (-15.1, 5),
        (-51.6, -25.1), (-42.5, -36.1), (-44.2, -37.4), (-39.8, -42.7), (0.2, -9.7),
        (0.3, -9.8), (-13.1, -25.2), (10.9, -53.6), (27, -41.5), (31.4, -36.8),
        (35.2, -30.2), (38.4, -21), (39.7, -13.2), (39.9, -13.2), (40, -27), (65.6, -27),
        (69, -31.2), (86.6, -16.5)]
GROUND = [(-13.9, -25.2), (10.8, -54.4), (27.4, -41.9), (31.9, -37.2), (35.7, -30.5),
          (39, -21.1), (39.3, -19), (39.4, -27.6), (65.3, -27.6), (68.9, -32.1),
          (87.4, -16.6), (79.3, -6.7), (79.3, 45.3), (46, 45.3), (46, 52.8), (36.3, 52.8),
          (36.3, 39.6), (-7.2, 39.6), (-11.6, 52.1), (-22.6, 48.1), (-23.3, 50),
          (-30.8, 47.3), (-15.8, 5.2), (-52.4, -25), (-43.4, -36), (-45.1, -37.3),
          (-39.9, -43.5), (-4.4, -14.2)]

PLACE = dict(name="The Beverly Hilton", at=[-118.41283013, 34.06635271], angle=0,
             group="building", view=[12, 0, 10, 18.15, 57, 20], detail=100,
             replace=[SITE],
             lot=dict(surface="plaza", ground=GROUND))

WHITE, SLAB, SOFFIT = "f0eee7", "f7f5ef", "d5d5d0"
SHADE, JOINT, GRAVEL, TAN = "dddcd5", "c8c8c2", "aaa8a0", "b5977a"
GLASS, FRAME = glass("3d505a"), metal("bcc3c4")
ROOM = [warm("8e8573"), warm("847d70"), warm("968a74")]
CURTAIN = ["b9c0bf", "a4adad"]

FIRST, STOREY, TERRACE, ROOF, SCREEN = 6.5, 3.2, 25.8, 29.9, 36.2
LEVELS = [FIRST+STOREY*k for k in range(6)]+[TERRACE]
LOUNGE = (1.2, -9.6)


def inset(ring, depths):
    """Move each side of a counterclockwise outline inward by its own depth."""
    lines = []
    for ((x, y), (u, v)), d in zip(edges(ring), depths):
        n = hypot(u-x, v-y)
        a, b = -(v-y)/n, (u-x)/n
        lines.append((a, b, a*x+b*y+d))
    out = []
    for (a, b, c), (d, e, f) in zip(lines[-1:]+lines[:-1], lines):
        t = a*e-b*d
        out.append(((c*e-b*f)/t, (a*f-c*d)/t))
    return out


CORE = inset(RING, DEPTH)
# The east wing's top storey stops short and leaves an L of roof terrace.
STEP = [(31, 1.4), (21.4, 1.4)]
HIGH = [RING[0], (31, -9.27), *STEP, (21.4, 9.9), *RING[3:]]
HIGH_CORE = [CORE[0], (30.6, CORE[0][1]), (30.6, 1), (21, 1), (21, CORE[2][1]), *CORE[3:]]


def rooms(m, side, face, depth):
    """Balcony bays: a dark sliding door, a white pier and a solid divider."""
    n = max(1, round(face.length/4))
    bay = face.length/n

    for k, z in enumerate(LEVELS):
        top = k == 6
        h = 3.3 if top else 2.6
        length = {0: 30.3, 2: 17.4}.get(side, face.length) if top else face.length
        start = face.length-length if side == 2 else 0
        face.panel(start+length/2, z+.1, length-.3, h, GLASS, .05)
        for i in range(n):
            s = (i+.68)*bay
            if not start+1.4 < s < start+length-1.4:
                continue
            seed = ((side*31+i*17+k*43+7)**2//11+i*k*5) % 23
            if seed < 4:
                w = bay*(.29 if seed == 1 else .6)
                face.panel(s-(bay*.155 if seed == 1 else 0), z+.16, w, h-.12, ROOM[seed % 3], .12)
            elif m.detail and seed in (6, 11, 17):
                face.panel(s+bay*(.16 if seed == 11 else -.17), z+.16, bay*.24, h-.12,
                           CURTAIN[seed % 2], .12)
            if m.detail:
                for t in (-.1, .1) if not top else (-.16, .02, .2):
                    face.panel(s+t*bay, z+.1, .08, h, FRAME, .18)
    for i in range(n):
        s = (i+.17)*bay
        face.panel(s, FIRST, bay*.33, TERRACE-FIRST-.3, WHITE, .16)
        face.box(i*bay+.12, FIRST, .24, depth-.14, TERRACE-FIRST-.2, SHADE, depth/2-.05, False)
    if m.detail and side not in (0, 2):
        for i in range(0, n, 2):
            face.panel(i*bay+.3, TERRACE, .6, 3.6, WHITE, .16)


def railings(m, face):
    for z in LEVELS:
        s, w = face.length/2, face.length-.12
        if m.detail:
            face.panel(s, z+.14, w, .82, clear_glass("dce6e6"), -.09)
            face.box(s, z+1, w, .07, .08, FRAME, -.09)
            face.panel(s, z+.52, w, .05, FRAME, -.07)


def end_wall(m, a, b, top):
    """An unbroken white wall, slightly proud of the balcony slabs."""
    face = m.wall(a, b)
    face.box(face.length/2, 0, face.length+.1, .7, top, WHITE, -.18)
    if m.detail:
        face.panel(face.length/2, 6.1, face.length, .07, JOINT, .19)


def base(m):
    m.prism(CORE, 0, FIRST-.6, WHITE, cap=False)
    walls = m.walls(CORE)
    for side in (6, 7, 8, 11, 12):
        face = walls[side]
        n = max(1, round(face.length/8))
        bay = face.length/n
        public = side == 12
        for i in range(n):
            s = (i+.5)*bay
            entrance = (side == 7 and i > n-3) or (side == 8 and i < 2)
            if public or entrance:
                face.panel(s, .3, bay-1.1, 4.3, GLASS, .06)
                if entrance or (i*5+side) % 7 == 0:
                    for t in (-.28, .05) if entrance else (.2,):
                        face.panel(s+t*bay, .4, bay*.21, 2.9, ROOM[i % 3], .12)
                if m.detail:
                    for t in (-.3, -.1, .1, .3):
                        face.panel(s+t*bay, .3, .11, 4.3, FRAME, .19)
                    face.panel(s, 3.35, bay-1.1, .11, FRAME, .2)
            elif m.detail:
                face.panel(i*bay+.1, .3, .09, 5.4, JOINT, .06)
                face.panel(s, 4.5, bay*.44, .72, GLASS, .06)
        if m.detail:
            face.panel(face.length/2, .02, face.length-.3, .3, SOFFIT, .24)
    # Broad white band over the lowest storey of the north wing.
    band = m.wall(RING[7], RING[8])
    band.box(band.length/2-3, 3.4, band.length-9, 2.4, 1.2, SLAB, -.4)
    x, y = CORE[8]
    m.light(x-2.5, y+2, 3, 8, "ffd6a0")


def halls(m):
    """Low ballrooms against the tower, both at their surveyed roof heights."""
    m.prism(HALL, 0, 6.65, WHITE, cap=False)
    rim = inset(HALL, [.05, .05, .05]+[.5]*7)
    m.cap(HALL, 6.65, SLAB, [rim])
    m.cap(rim, 6.65, turf("5f8049"))
    m.box(41.15, 48.4, 6.65, 8.3, 7.4, .12, SHADE, bottom=False)
    m.box(41.7, 23.8, 6.65, 3.2, 3.4, .75, "a9b59c", bottom=False)
    m.box(21, 23.4, 6.65, 1.2, 14, .5, "a9b59c", bottom=False)
    m.prism(FAN, 0, 7.25, WHITE, cap=False)
    rim = inset(FAN, [.45]*6+[.05]*2)
    m.cap(FAN, 7.25, SLAB, [rim])
    m.cap(rim, 7.25, "c9ae8a")
    m.beam((8, -18.5, 7.2), (22, -35.5, 7.25), .5, SLAB, 4, .85)
    # Service range at the east: a paved deck, a link and a walled plant yard.
    m.box(52.8, -19.7, 0, 25.6, 14.8, 3.6, WHITE, top="cbb595", bottom=False)
    m.box(53, -10.85, 0, 25.2, 2.9, 6.5, WHITE, top="cbb595", bottom=False)
    yard = [(65.6, -27), (69, -31.2), (86.6, -16.5), (78.7, -6.9), (78.7, -9.4), (65.6, -9.4)]
    inner = inset(yard, [.35]*6)
    m.prism(yard, 0, 6.2, WHITE, cap=False)
    m.cap(yard, 6.2, SLAB, [inner])
    m.sides(inner[::-1], 3.4, inner[::-1], 6.2, SHADE)
    m.cap(inner, 3.4, GRAVEL)
    for y in (-13.3, -20):
        m.box(74, y, 3.4, 5.4, 5.6, 3.1, metal("aeb4b4"), bottom=False)
        if m.detail:
            for d in (-1.3, 1.3):
                m.column(74, y+d, 6.5, 1.05, .22, metal("6c7475"), 12)
    fan, hall = m.walls(FAN), m.walls(HALL)
    for j in (3, 8):
        face = hall[j]
        for i in range(6):
            s = (i+.5)*face.length/6
            if j == 8 or i in (1, 2, 4):
                w = face.length/6-1.5
                face.panel(s, .15, w, 3.1, GLASS, .06)
                if i in (1, 4):
                    face.panel(s-w*.2, .2, w*.36, 2.8, ROOM[i % 3], .12)
                if m.detail:
                    for t in (-.25, 0, .25):
                        face.panel(s+t*w, .15, .1, 3.1, FRAME, .18)
    if m.detail:
        for face in fan[1:6]:
            n = round(face.length/1.1)
            for i in range(n):
                face.panel((i+.5)*face.length/n, .6, .42, 6.2, JOINT, .06)
        for face in (fan[0], hall[3], hall[4]):
            for i in range(1, round(face.length/7)):
                face.panel(i*7, 3.6 if face is hall[3] else .3, .09, 2.8, JOINT, .06)
            face.panel(face.length/2, 5.9, face.length, .09, JOINT, .06)
        for x in (43, 46.5, 50, 53.5, 57):
            m.column(x, -15.5, 3.6, 1.15, .1, "e9e5dc", 10)


def tower(m):
    m.prism(CORE, FIRST-.6, TERRACE-.2, WHITE, cap=False)
    m.prism(HIGH_CORE, TERRACE, ROOF-.4, WHITE, cap=False)
    for k, z in enumerate(LEVELS):
        m.prism(RING, z-(.6 if k == 0 else .28), z, SLAB, cap="cfccc3", bottom=True)
    walls, outer = m.walls(CORE), m.walls(RING)
    for side in ROOMS:
        rooms(m, side, walls[side], DEPTH[side])
        railings(m, outer[side])
    end_wall(m, RING[1], RING[2], TERRACE+1)
    end_wall(m, RING[4], RING[5], ROOF+.08)
    end_wall(m, RING[9], RING[10], ROOF+.08)
    for i in (5, 10):
        end_wall(m, RING[i], RING[i+1], ROOF-.3)
    # A plain two-storey box encloses the lowest balconies at the south corner.
    corner = [wing(SOUTH, 52.7, .72), wing(SOUTH, 58.05, .72),
              wing(SOUTH, 58.05, 7.8), wing(SOUTH, 52.7, 7.8)]
    m.prism(corner, FIRST-.75, 13, WHITE, bottom=True)
    # Freestanding blade beyond the east wing, higher than its terrace.
    m.box(64.8, 1.3, 0, 9.6, 3, 28.9, WHITE, top=SLAB, bottom=False)
    if m.detail:
        for y in (-.24, 2.84):
            m.box(64.8, y, 6, 9.5, .05, .08, JOINT)


def roof(m):
    m.prism(HIGH, ROOF-.42, ROOF, SLAB, cap=False, bottom=True)
    border = inset(HIGH, [1.05]*len(HIGH))
    m.cap(HIGH, ROOF, TAN, [border])
    m.cap(border, ROOF, GRAVEL)
    # Ribbed screen: a covered penthouse to the east and an open plant well.
    screen = [(-25.6, -8.6), (-18.8, -17.2), (-7.6, -6.6), (-1.2, -3),
              (11, -3), (11, 8.4), (-5.4, 8.4)]
    m.prism(screen, ROOF, SCREEN, WHITE, cap=False)
    split = (-12.8, 2.17)
    m.cap([split, *screen[2:]], SCREEN, "c3c1ba")
    well = [screen[0], screen[1], screen[2], split]
    inner = inset(well, [.35]*4)
    m.cap(well, SCREEN, SLAB, [inner])
    m.sides(inner[::-1], ROOF+.5, inner[::-1], SCREEN, SHADE)
    m.cap(inner, ROOF+.5, TAN)
    a = radians(39.5)
    m.box(-19, -8.6, ROOF+.5, 5.4, 3.4, 2.6, metal("9ea5a5"), a)
    m.box(-12.7, -4.4, ROOF+.5, 3, 4, 3.1, metal("b3b8b6"), a)
    faces = m.walls(screen)
    for j, face in enumerate(faces):
        if m.detail:
            n = round(face.length/.85)
            blank = j == 6
            for i in range(n):
                s = (i+.5)*face.length/n
                if not (blank and 8.5 < s < 18.3):
                    face.panel(s, ROOF+.35, .34, SCREEN-ROOF-.7, JOINT, .06)
    # Blank sign panel, without lettering.
    faces[6].box(13.4, ROOF+2, 9.4, .2, 2.5, "e6e4dc", .1)
    if m.detail:
        for x, y, w, d, h, t in ((15.6, 5.4, 2, 2, 1.5, 0), (24.4, -5.6, 2.2, 1.6, .9, 0),
                                 (-37, -28.6, 4.2, 1.7, .9, a+1.571),
                                 (-20.7, 44, 5, 1.4, .8, .34), (-13, 44.6, 1.3, 1.3, .9, .34),
                                 (-9, 27, 1.5, 1.2, .8, .34), (-29, -20, 1.6, 1.6, .7, a)):
            m.box(x, y, ROOF, w, d, h, metal("c1c4c1"), t, bottom=False)
        for x, y in ((4, 1), (-2, 4)):
            m.box(x, y, SCREEN, 2.4, 1.8, .5, metal("adb1af"), bottom=False)


def lounge(m):
    """The round top-floor room is carried outside the wings on a white shaft."""
    x, y = LOUNGE
    n = 32 if m.detail else 20
    m.column(x-.4, y+.7, 0, 3.6, 25.2, WHITE, n, cap=False)
    m.column(x, y, 24.6, 3.6, .65, WHITE, n, 7, cap=False)
    m.column(x, y, 25.25, 7, 1.15, SLAB, n, cap=False)
    m.column(x, y, 26.4, 6.8, 3.05, GLASS, n, cap=False)
    m.column(x, y, 29.38, 7.05, ROOF+.03-29.38, SLAB, n, cap=GRAVEL)
    ring = circle(x, y, 6.86, n)
    for i, face in enumerate(m.walls(ring)):
        mx, my = face.xy(face.length/2)
        if my > -9.4:
            continue
        if i % 5 == 1:
            face.panel(face.length/2, 26.45, face.length*.8, 2.85, ROOM[i % 3], .05)
        if m.detail:
            face.panel(.06, 26.4, .13, 3, FRAME, .1)


def terrace(m):
    z = TERRACE
    outer = [(31, -9.1), (59.8, -9.1), (59.8, 9.7), (21.4, 9.7)]
    for a, b in zip(outer, outer[1:]):
        face = m.wall(a, b)
        face.box(face.length/2, z, face.length, .16, .38, SLAB, -.1)
        if a[0] != b[0] and not m.detail:
            face.box(face.length/2, z+.94, face.length, .1, .1, FRAME, -.1)
    # Pale glass roof, open at its sides, on a light white frame.
    for x0, x1, y0, y1 in ((31, 42.8, -8.1, 7.5), (21.4, 31, 1.4, 7.5)):
        m.box((x0+x1)/2, (y0+y1)/2, 28.66, x1-x0, y1-y0, .1, clear_glass("dfe7e6"))
        nx = 4 if m.detail else 2
        for i in range(nx+1):
            m.box(x0+.1+(x1-x0-.2)*i/nx, (y0+y1)/2, 28.42, .16, y1-y0, .23, SLAB)
        for y in ((y0+.1, (y0+y1)/2, y1-.1) if m.detail else (y0+.1, y1-.1)):
            m.box((x0+x1)/2, y, 28.42, x1-x0, .16, .23, SLAB)
        if m.detail:
            for x in (x0+.2, x1-.2):
                for y in (y0+.2, y1-.2):
                    m.box(x, y, z, .2, .2, 2.65, SLAB, top=False, bottom=False)
    for y, d in ((5, 5.6), (-4.9, 5.4)):
        m.box(50.6, y, z, 13.2, d, .14, turf("5f8049"), bottom=False)
    m.box(55.6, 5, z, 2.6, 2.6, 1.9, WHITE, bottom=False)
    if m.detail:
        for x in (46.3, 49.2, 52.1):
            m.box(x, -4.6, z+.14, 1.9, .8, .42, "e7e3d8", bottom=False)
            m.box(x, 4.9, z+.14, 1.9, .8, .42, "e7e3d8", bottom=False)
        for x in (34, 37, 40):
            for y in (-5, -1, 3.5):
                m.column(x, y, z, .55, .75, "d8d3c7", 8)
    m.light(37, -1, z+2.2, 6, "ffd7a5")


def build(m):
    base(m)
    halls(m)
    tower(m)
    roof(m)
    lounge(m)
    terrace(m)
