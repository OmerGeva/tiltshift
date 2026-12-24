"""Sven at Queens Plaza. The inner sweep faces the old bank."""
from math import atan2, dist, pi, sin
from art import along, edges, glass, metal, silvered, warm, window

PLACE = dict(name="Sven", at=[-73.93626, 40.75026], angle=0, group="tower",
             view=[0, 0, 112, 16.95, 62, 28], detail=62, replace=[[0, 0, 22, 12]])

# NYC footprint in pack metres, starting at the western tip of the inner arc.
INNER = [(-26.15, -6.95), (-21.38, -6.61), (-18.22, -6.68), (-13.32, -7.02),
         (-8.01, -7.96), (-3.94, -8.95), (-.52, -10.29), (3.76, -12.48),
         (6.24, -14.2), (9.36, -16.42), (15.27, -21.61)]
OUTER = [(34.29, 2.64), (22.14, 5.74), (12.65, 8.6), (4.42, 11.26),
         (-13.64, 19.37), (-23.4, 24.64)]

ROOF, TOP = 221.9, 230.1            # surveyed roof, architect's overall height
FIRST, PITCH, PAIRS = 13.2, 6.25, 32  # a pale course every second storey
PLANT = 18                          # the one paired storey without rooms

WHITE = "dce4e4"
STEEL = metal("5f7886")
PANE = glass("4a6b7a")
PALE = glass("7898a5")
SCREEN = silvered("dcf1e6")


def smooth(path, step=5.2):
    """Round the long survey chords through the same surveyed points."""
    out = []
    for i in range(len(path)-1):
        b, c = path[i], path[i+1]
        a = path[i-1] if i else (2*b[0]-c[0], 2*b[1]-c[1])
        d = path[i+2] if i+2 < len(path) else (2*c[0]-b[0], 2*c[1]-b[1])
        n = max(1, round(dist(b, c)/step))
        for j in range(n):
            t = j/n
            out.append(tuple(.5*(2*q+(r-p)*t+(2*p-5*q+4*r-s)*t*t+(3*q-p-3*r+s)*t**3)
                             for p, q, r, s in zip(a, b, c, d)))
    return out+[path[-1]]


SWEEP, BACK = smooth(INNER), smooth(OUTER)
PLAN = SWEEP+BACK
EAST, WEST = len(SWEEP)-1, len(PLAN)-1


def offset(ring, d):
    """Move every wall outward by d with mitred corners."""
    out = []
    for i, b in enumerate(ring):
        a, c = ring[i-1], ring[(i+1) % len(ring)]
        u, v = dist(a, b), dist(b, c)
        n = ((b[1]-a[1])/u, (a[0]-b[0])/u)
        k = ((c[1]-b[1])/v, (b[0]-c[0])/v)
        s = d/(1+n[0]*k[0]+n[1]*k[1])
        out.append((b[0]+s*(n[0]+k[0]), b[1]+s*(n[1]+k[1])))
    return out


def rim(m, a, b, z, paint):
    for (p, q), (r, s) in zip(edges(a), edges(b)):
        m.quad((*p, z), (*q, z), (*s, z), (*r, z), paint)


def occupied(floor, bay):
    v = sin(floor*12.9898+bay*78.233+4.1)*43758.5453
    return v-v//1


def build(m):
    course = offset(PLAN, .26)
    plant = FIRST+PLANT*PITCH
    m.prism(PLAN, -2, .65, "53606a", cap=False)
    bay = 0
    for i, (a, b) in enumerate(edges(PLAN)):
        length = dist(a, b)
        nx, ny = (b[1]-a[1])/length, (a[0]-b[0])/length

        def panel(left, right, z, h, depth, paint):
            p, q = ((x+depth*nx, y+depth*ny)
                    for x, y in (along(a, b, left), along(a, b, right)))
            m.quad((*p, z), (*q, z), (*q, z+h), (*p, z+h), paint)

        # Dark rooms alternate with narrow pale panes. The colours share one
        # wall, so nothing overlaps or shimmers.
        rooms = max(1, round(length/2.7))
        for j in range(rooms):
            u, w, v = j/rooms, (j+.7)/rooms, (j+1)/rooms
            for z, top in ((.65, plant), (plant+PITCH, ROOF)):
                panel(u, w, z, top-z, 0, PANE)
                panel(w, v, z, top-z, 0, PALE)
            # The same rooms are lit in both meshes, aligned with the floors.
            for floor in range(2*PAIRS):
                if floor//2 == PLANT:
                    continue
                r = occupied(floor, bay)
                if r < .125:
                    panel(u+.04/rooms, w-.03/rooms, FIRST+floor*PITCH/2+.72, 2.05, .07,
                          (window if r < .06 else warm)("567586"))
            # Lobby glazing on the streets. The podium hides the inner sweep.
            if i >= EAST and bay % 3:
                panel(u+.06/rooms, v-.06/rooms, 1, 4.1, .07, warm("5d7c88"))
            bay += 1
        panel(0, 1, plant, PITCH, 0, PALE)

        # Grey service panels straddle the low courses behind the bank.
        if 2 <= i <= 6:
            for row in range(1, 6):
                panel(0, 1, FIRST+row*PITCH-1.25, 3, .12, "95a2a5")
        if i == WEST:
            panel(.1, .88, 216.2, 2.2, .12, metal("263a47"))
        if i == EAST:
            panel(.1, .55, plant+2.1, 2.2, .12, metal("263a47"))

        if m.detail:
            for floor in range(PAIRS):
                if floor != PLANT:
                    panel(0, 1, FIRST+(floor+.5)*PITCH, .34, .13, "6f8d9c")
            for z in (216.1, 219):
                panel(0, 1, z, .16, .1, STEEL)
            for j in range(rooms):
                for f in (0, .7):
                    u = (j+f)/rooms
                    panel(u, u+.09/length, .65, ROOF-.65, .17, STEEL)

    # Bright double-storey courses wrap every corner.
    for row in range(PAIRS+1):
        z = FIRST+row*PITCH
        m.prism(course, z, z+.5, WHITE, cap=False)
        if m.detail:
            rim(m, course, PLAN, z+.5, WHITE)
    m.prism(course, 5.6, 6.1, WHITE, cap=False)

    crown(m, course)


def crown(m, course):
    """An open glass screen with the plant standing in the well behind it."""
    inside = offset(PLAN, -.4)
    middle = (ROOF+TOP)/2
    m.prism(course, ROOF-.3, ROOF+.15, WHITE, cap=False)
    m.prism(PLAN, ROOF+.15, middle-.1, SCREEN, cap=False)
    m.prism(PLAN, middle-.1, middle+.1, STEEL, cap=False)
    m.prism(PLAN, middle+.1, TOP, SCREEN, cap=False)
    for a, b in edges(inside):
        m.quad((*b, ROOF), (*a, ROOF), (*a, TOP), (*b, TOP), "a9bfbe")
    rim(m, PLAN, inside, TOP, WHITE)
    m.cap(inside, ROOF, "8b9699")
    if m.detail:
        for a, b in edges(PLAN):
            length = dist(a, b)
            nx, ny = (b[1]-a[1])/length, (a[0]-b[0])/length
            n = max(1, round(length/1.35))
            for j in range(n):
                (x, y), (p, q) = along(a, b, j/n), along(a, b, j/n+.08/length)
                x, y, p, q = x+.06*nx, y+.06*ny, p+.06*nx, q+.06*ny
                m.quad((x, y, ROOF+.15), (p, q, ROOF+.15), (p, q, TOP), (x, y, TOP), STEEL)

    sides = 14 if m.detail else 8
    # Four cooling cells in two pairs beside the western screen.
    for y in (1.1, 11.7):
        m.box(-17.7, y, ROOF+1, 6.2, 9.6, 4.7, "b4bfc1", bottom=False)
        for dy in (-2.4, 2.4):
            m.column(-17.7, y+dy, ROOF+5.7, 2.05, .9, "d4dbdb", sides, cap="33424b")
            if m.detail:
                for t in (0, pi/2):
                    m.box(-17.7, y+dy, ROOF+6.62, 3.7, .3, .07, "8f9da2", t+.4, bottom=False)
    # Two round tanks with shallow conical lids.
    for y in (1.2, 6.4):
        m.column(-10, y, ROOF, 1.75, 4.3, "806a55", sides, cap=False)
        m.column(-10, y, ROOF+4.3, 1.95, 1.1, "9c866d", sides, upper=0)
    # Lift penthouse, turned with the eastern wing.
    m.box(9.4, -1.3, ROOF, 9, 8.2, 6, "a7b0b1", -.55, top="d5dad8", bottom=False)
    # Folded facade-maintenance arm.
    m.box(-1.6, -.6, ROOF, 2, 2, 3.4, "c7cdca", .55, bottom=False)
    m.beam((-6.6, -3.7, ROOF+3.8), (3, 2.3, ROOF+3.8), .32, "dde1dc", 4)
    if m.detail:
        # Small condenser units follow the outer sweep.
        inner = offset(PLAN, -3.1)[len(SWEEP):]
        for (a, b) in list(zip(inner, inner[1:]))[2:-2]:
            turn = atan2(b[1]-a[1], b[0]-a[0])
            count = max(1, int(dist(a, b)/2.4))
            for j in range(count):
                x, y = along(a, b, (j+.5)/count)
                m.box(x, y, ROOF, 1.8, 1.5, 2, "c9d0cf", turn, bottom=False)
