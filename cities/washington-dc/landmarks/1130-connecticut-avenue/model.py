"""1130 Connecticut Avenue: precast grid, bridged glass curve and glazed penthouse."""
from math import atan2, cos, hypot, sin
from art import along, edges, glass, metal, standing_seam, warm

# The District's surveyed roof outline, counterclockwise from the southeast.
SE, P0 = (33.62, -11.83), (28.49, -1.04)
N0, NE = (23.57, 10.55), (18.47, 21.81)
SITE = [SE, P0, N0, NE, (9.74, 18.28), (2.39, 15.3), (-4.97, 12.31), (-6.8, 16.85),
        (-25.7, 16.58), (-35.14, 16.45), (-35.16, -8.23), (-10.42, -7.92),
        (-2.32, -7.81), (-2.17, -26.4), (2.89, -26.17)]
CANOPY = [P0, (32.69, -.84), (31.98, 1.05), (31.08, 2.87), (30.02, 4.58),
          (28.78, 6.19), (27.4, 7.65), (25.87, 8.98), N0]

PLACE = dict(
    name='1130 Connecticut Avenue',
    at=[-77.0411219, 38.9046683],
    angle=0,
    group='building',
    detail=60,
    replace=[SITE],
    view=[6, 0, 21, 18.65, 56, -100],
)

ARCADE, STOREY, ROWS = 6.2, 3.18, 10
LOW = ARCADE + 2*STOREY          # sill of the curved glass
BRIDGE = LOW + 7*STOREY - .75    # underside of the top-floor bridge
DECK, TOP = 39.05, 39.6
PENT = 44.2

STONE, PANEL, JOINT = "cbc4b7", "b3ada3", "ddd6c8"
GRAVEL, STEEL = "c6baa1", metal("a9b4b9")
PANES = [glass("34506a"), glass("2d465e"), glass("3b5870"), glass("304b64")]
ROOMS = [warm("46535f"), warm("4e5860")]
SKY = [glass("5686ac"), glass("4f7ea5"), glass("5b8bb0")]


def occupied(i, j, face):
    return (i*i*37 + j*j*53 + i*j*29 + i*17 + j*71 + face*43) % 101 % 7 == 3


def pane(i, j, face):
    if occupied(i, j, face):
        return ROOMS[(i+j) % 2]
    return PANES[(i*3 + j*5 + face) % 4]


def arc(a, b, sag, n):
    """Points strictly between a and b, bowed to the right of the walk."""
    dx, dy = b[0]-a[0], b[1]-a[1]
    c = hypot(dx, dy)
    nx, ny = dy/c, -dx/c
    r = (c*c/4 + sag*sag)/(2*sag)
    cx, cy = (a[0]+b[0])/2 - nx*(r-sag), (a[1]+b[1])/2 - ny*(r-sag)
    u = atan2(a[1]-cy, a[0]-cx)
    turn = atan2(b[1]-cy, b[0]-cx) - u
    turn = (turn + 3.14159265) % 6.2831853 - 3.14159265
    return [(cx+r*cos(u+turn*i/n), cy+r*sin(u+turn*i/n)) for i in range(1, n)]


def inset(ring, d):
    """Mitred inward offset of a counterclockwise ring."""
    out = []
    for i, (x, y) in enumerate(ring):
        px, py = ring[i-1]
        qx, qy = ring[(i+1) % len(ring)]
        a, b = hypot(x-px, y-py), hypot(qx-x, qy-y)
        n1, n2 = (-(y-py)/a, (x-px)/a), (-(qy-y)/b, (qx-x)/b)
        k = d/max(.3, 1 + n1[0]*n2[0] + n1[1]*n2[1])
        out.append((x+(n1[0]+n2[0])*k, y+(n1[1]+n2[1])*k))
    return out


def grid(m, a, b, count, rows, face, start=0, step=None):
    """Punched square windows in a frame of pale joints and granite panels."""
    w = m.wall(a, b)
    step = step or w.length/count
    size = step*.56
    for j in rows:
        z = ARCADE + j*STOREY
        for i in range(count):
            s = start + step*(i+.5)
            w.panel(s, z+.88, size, 1.8, pane(i, j, face), .05)
            if m.detail:
                w.panel(s, z-.26, size, .92, PANEL, .04)
                w.panel(s-step/2+step*.13, z+.88, step*.2, 1.8, PANEL, .04)
                w.panel(s+step/2-step*.13, z+.88, step*.2, 1.8, PANEL, .04)
                w.panel(s, z+.79, size+.16, .09, JOINT, .07)


def curve(m, points, z, top, face):
    """Curved curtain wall, two lights to a storey, with a few occupied rooms."""
    floors = round((top-z)/STOREY)
    for i, (a, b) in enumerate(zip(points, points[1:])):
        w = m.wall(a, b)
        w.panel(w.length/2, z, w.length, top-z, SKY[i % 3], 0)
        for j in range(floors):
            if (i*5 + j*7 + face + i*j) % 17 in (0, 5):
                h = min(STOREY-.5, top-z-j*STOREY-.4)
                w.panel(w.length/2, z+j*STOREY+.25, w.length-.2, h, warm("547c9e"), .03)
        if m.detail:
            w.panel(.05, z, .1, top-z, STEEL, .07)
            for j in range(1, 2*floors):
                if z+j*STOREY/2 < top-.2:
                    w.panel(w.length/2, z+j*STOREY/2-.04, w.length, .08, STEEL, .06)


def arcade(m, a, b, count, depth, face, doors=()):
    """Full-height piers in front of a recessed, two-level shopfront."""
    w = m.wall(a, b)
    step = w.length/count
    for i in range(count+1):
        s = min(max(i*step, .45), w.length-.45)
        w.box(s, -3, .9, .9, ARCADE+3, STONE, -.45, top=False)
    for i in range(count):
        s = step*(i+.5)
        shop = warm("776a55") if i in doors else PANES[(i+face) % 4]
        w.panel(s, .35, step-.5, 3.5, shop, -depth+.05)
        w.panel(s, 4.15, step-.5, 1.6, PANES[(i*3+face) % 4], -depth+.05)
        if m.detail:
            w.panel(s, 3.85, step, .3, STEEL, -depth+.1)
            w.panel(s, .35, .1, 5.4, STEEL, -depth+.1)


def penthouse(m):
    """Screened plant with a bowed glass front, a cooling well and a light shaft."""
    south, tip = (8.8, -16.2), (26.0, -8.5)
    bow = [tip, (24.9, -5.4), (23.7, -2.8), (21.9, .3), (19.6, 2.8), (16.4, 4.8),
           (12.4, 5.7), (8.4, 5.3)]
    ring = bow + [(.7, 1.6), (6.1, -10.2), south]
    for i, (a, b) in enumerate(edges(ring)):
        w = m.wall(a, b)
        face = SKY[i % 3] if i < len(bow)-1 else metal("aeb1ad")
        w.panel(w.length/2, DECK, w.length, PENT-DECK, face, 0)
        w.panel(w.length/2, PENT-.32, w.length, .32, JOINT, .06)
        if m.detail:
            n = max(1, round(w.length/1.7))
            for j in range(n):
                w.panel(w.length*(j+.5)/n, DECK, .09, PENT-DECK-.32, STEEL, .05)
            for z in (40.7, 42.35):
                w.panel(w.length/2, z, w.length, .08, STEEL, .05)
    well = [(9.5, -14.4), (20.9, -9.3), (18.8, -4.9), (7.4, -10.0)]
    shaft = [(12.8, -4.7), (16.0, -3.3), (14.6, -.1), (11.4, -1.5)]
    seam = standing_seam("8c8f8d")
    rim = inset(ring, .35)
    m.cap(ring, PENT, JOINT, holes=[rim[::-1]])
    m.cap(rim, PENT, seam, holes=[well[::-1], shaft[::-1]])
    for hole, floor in ((well, 41.2), (shaft, 41.8)):
        m.cap(hole, floor, "5b6164")
        back = hole[::-1]
        m.sides(back, floor, back, PENT, "858b8b")
    # Four cooling-tower fans sit below the screen.
    tilt = atan2(5.1, 11.4)
    m.box(13.6, -9.9, 41.2, 9.0, 3.2, 2.2, metal("a3afb5"), tilt)
    for i in range(4):
        s = (i-1.5)*2.1
        x, y = 13.6+s*cos(tilt), -9.9+s*sin(tilt)
        m.column(x, y, 43.4, .86, .3, "cbd1d1", 14 if m.detail else 8, cap="39464f")
        if m.detail:
            for k in range(3):
                m.box(x, y, 43.72, 1.5, .16, .05, "cbd1d1", tilt+k*1.0472, bottom=False)
    # Valley gutters radiate from the shaft.
    for a, b in (((11.4, -4.0), (7.0, -9.3)), ((16.0, -3.0), (24.6, -7.8)), ((14.9, -.3), (17.2, 4.0))):
        w = m.wall(a, b)
        w.box(w.length/2, PENT, w.length, .38, .16, "c3cdd1")
    # Antenna masts reach the surveyed maximum. The lattice stands in the shaft.
    for x, y in ((18.3, 3.0), (20.2, 1.6), (25.0, -8.3), (22.4, -9.7)):
        m.box(x, y, PENT, .32, .32, .83, "dfe1dd")
    legs = [(12.9, -3.2), (14.5, -2.5), (13.8, -.9), (12.2, -1.6)]
    for x, y in legs:
        m.beam((x, y, 41.8), (x, y, 45.03), .08, "6d6c64", 4)
    for z in ((44.95, 43.4) if m.detail else (44.95,)):
        m.edge(legs, z, .06, "6d6c64", 4)
    if m.detail:
        for x, y in ((17.2, 3.6), (19.3, 2.2), (21.3, .3), (23.6, -9.1), (6.3, -9.6), (8.8, -15.6)):
            m.box(x, y, PENT, .2, .2, .6, "e4e4df")


def build(m):
    inward = (-.912, -.41)
    v = (N0[0]+3.9*inward[0], N0[1]+3.9*inward[1])
    east = [P0] + arc(P0, v, .99, 8) + [v]
    west_end = (-35.15, 1.02)
    west = [(-26.5, 12.0)] + arc((-26.5, 12.0), west_end, 2.42, 9) + [west_end]
    court = [(-10.4, -7.92), (-10.4, -.6), (.6, -.6), (4.9, -10.3), (2.0, -11.2), (-2.27, -12.8)]

    # Recessed ground level, then the two storeys that fill the whole site.
    a1, n1 = along(SE, SITE[-1], 1.4/33.9), along(NE, SITE[4], 1.4/9.42)
    p1, p2 = [(p[0]+1.4*inward[0], p[1]+1.4*inward[1]) for p in (P0, N0)]
    ground = [a1, p1, p2, n1] + SITE[4:9] + [(-33.76, 16.47), (-33.76, -8.2)] + SITE[11:]
    m.prism(ground, -3, ARCADE, STONE, cap=False)
    m.prism(SITE, ARCADE, LOW, STONE, cap="b9ad93", bottom=True)
    arcade(m, SE, P0, 4, 1.4, 0, (1,))
    arcade(m, P0, N0, 4, 1.4, 1, (1, 2))
    arcade(m, N0, NE, 4, 1.4, 2, (2,))
    arcade(m, SITE[9], SITE[10], 8, 1.39, 3, (2, 5))
    grid(m, P0, N0, 4, (0, 1), 1)
    grid(m, SITE[9], SITE[10], 8, (0, 1), 3)

    # Tower body. Curves are glazed and every other face is stone.
    tower = [SE] + east + [N0, NE] + SITE[4:7] + west + [(-35.16, -8.23)] + court + SITE[13:]
    glazed = set(zip(east, east[1:])) | set(zip(west, west[1:]))
    for a, b in edges(tower):
        w = m.wall(a, b)
        z = LOW
        if (a, b) in glazed:
            z = BRIDGE if a in east else 38
        w.panel(w.length/2, z, w.length, TOP-z, STONE, 0)
    curve(m, east, LOW, BRIDGE, 1)
    curve(m, west, LOW, 38, 4)
    grid(m, SE, P0, 4, range(ROWS), 0)
    grid(m, N0, NE, 4, range(ROWS), 2)
    grid(m, west_end, (-35.16, -8.23), 3, range(2, ROWS), 5)
    grid(m, v, N0, 1, range(2, 9), 6)
    grid(m, NE, SITE[4], 1, range(ROWS), 7, start=.35, step=3.1)
    grid(m, SITE[-1], SE, 2, range(ROWS), 8, start=27.5, step=3.1)

    # Parapet, gravel roof and round vents.
    inner = inset(tower, .55)
    m.cap(tower, TOP, JOINT, holes=[inner[::-1]])
    m.sides(inner[::-1], DECK, inner[::-1], TOP, STONE)
    m.cap(inner, DECK, GRAVEL)
    for x, y, r in ((-8.7, 10.6, .7), (-1.3, 9.0, .9), (3.6, 12.7, .75), (4.0, -22.3, .7)):
        m.column(x, y, DECK, r, .8, "dcddd6", 12 if m.detail else 7)

    # Top-floor bridge across the avenue front, with its deep soffit.
    q0, q1 = [(p[0]+1.05*inward[0], p[1]+1.05*inward[1]) for p in (P0, N0)]
    m.prism([P0, N0, q1, q0], BRIDGE, TOP, STONE, JOINT)
    m.prism([P0, N0] + east[:0:-1], BRIDGE-.06, BRIDGE+.55, "a39a8b", "c0b194", bottom=True)
    grid(m, P0, N0, 4, (9,), 1)

    # Narrow glazed light well and seamed roofs on the northern party line.
    strip = [(-26.5, 12.0), (-4.97, 12.31), (-6.8, 16.85), (-26.5, 16.57)]
    m.prism(strip, LOW, 37.4, STONE, "8d918f")
    m.quad((-26.2, 12.1, 38.7), (-26.2, 16.4, 37.5), (-15, 16.5, 37.5), (-15, 12.2, 38.7), "a5b9c1")
    m.quad((-26.2, 12.1, 38.75), (-15, 12.2, 38.75), (-15, 16.5, 37.55), (-26.2, 16.4, 37.55), glass("91a9b5"))
    m.quad((-14.7, 12.2, 38.9), (-5.4, 12.3, 38.9), (-7, 16.7, 37.9), (-14.7, 16.6, 37.9), standing_seam("8c8f8d"))
    if m.detail:
        for i in range(7):
            x = -26.2+i*11.2/6
            m.beam((x, 12.15, 38.8), (x, 16.45, 37.6), .07, "d5dcdc", 4)

    # Roof terrace cut into the southern side of the west wing.
    z = 32.9
    m.cap([court[0], (-2.32, -7.81), court[5], court[4], court[3], court[2], court[1]], z, "a7a59e")
    for a, b in ((court[0], (-2.32, -7.81)), ((-2.32, -7.81), court[5])):
        w = m.wall(a, b)
        w.panel(w.length/2, LOW, w.length, z+1-LOW, STONE, 0)
    for a, b in zip(court, court[1:4]):
        w = m.wall(a, b)
        n = round(w.length/2.6)
        for j in range(2):
            w.row(n, z+.4+j*3, 2.2, w.length/n*.78, lambda i, j=j: pane(i, j, 9), .1)
    m.box(-9.55, -4.2, z, 1.3, 6.2, .5, glass("7894a2"))
    if m.detail:
        for i in range(8):
            m.box(-9.55, -7.0+i*.8, z+.5, 1.35, .09, .07, "d5dcdc", bottom=False)
        for x, y in ((-6.6, -2.3), (-4.4, -5.3), (-1.6, -3.4)):
            m.column(x, y, z, .62, .75, "e5e2d8", 10)
            m.box(x+1.1, y, z, .5, .5, .8, "566066")

    # Swept entrance canopy on the surveyed curve.
    m.prism(CANOPY, 5.05, 5.6, metal("b4bfc3"), glass("8fa9b5"), bottom=True)
    for i in range(1, 8) if m.detail else ():
        w = m.wall(P0, N0)
        s = w.length*i/8
        a, b = w.xy(s, .15), along(CANOPY[i], CANOPY[i+1], i/8)
        m.beam((*a, 5.64), (*b, 5.64), .07, "d7dede", 4)
    m.edge(CANOPY, 5.6, .09, "d8dfdf", 4)
    for x, y in ((31.7, -.1), (27.1, 7.1)):
        m.column(x, y, -3, .17, 8.05, STEEL, 8)
    m.light(29.5, 2.8, 4.6, 7, "ffcf92")

    penthouse(m)
