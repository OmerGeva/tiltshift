"""One Farragut Square South, a ribbed bronze-glass office block by Vlastimil Koubek."""
from math import atan2, cos, hypot, pi, sin, tan
from art import along, brick, glass, metal, rectangle, warm

PLACE = dict(
    name="One Farragut Square South",
    at=[-77.0388990, 38.9010850],
    angle=0,
    group="attraction",
    detail=62,
    replace=[[-2.05, 1.67, 4, 4]],
    view=[0.5, 3, 18.5, 18.75, 58, 208],
)

# Survey control points: party walls, rear walls and the ends of both frontages.
WEST = (-14.49, 14.92)
EAST = (17.21, 0.74)
NOTCH = (1.38, -6.12)
REAR = [(-14.30, -9.04), (1.47, -8.97), NOTCH]
NORTH_DIR = (-1.0, -.0107)
EAST_DIR = (-.4256, .9049)

BASE, STOREY, ROOF = 4.40, 3.05, 37.95
SHAFT = BASE+9*STOREY
STEP = 1.4
BAYS = (9, 4, 15)               # Connecticut Avenue side, curve, I Street

PANE = glass("4c5b6e")
PALE_PANE = glass("65758a")
ROOM = warm("566172")
SHOP = warm("75634b")
SHOP_DARK = glass("39424a")
SPANDREL = "7c7d80"
RIB = "d2cabc"
BRONZE = metal("4d4849")
GRANITE = "2c2e34"
STONE = "d5d0c5"
BRICK = brick("b7a58c")
GRAVEL = "b5aa96"
MEMBRANE = "b9b8b2"


def meet(p, u, q, v):
    t = ((q[0]-p[0])*v[1]-(q[1]-p[1])*v[0])/(u[0]*v[1]-u[1]*v[0])
    return p[0]+t*u[0], p[1]+t*u[1]


def frontage(d):
    """Street outline set back by d, as straight east, curved and north runs."""
    e = (EAST[0]-d*EAST_DIR[1], EAST[1]+d*EAST_DIR[0])
    n = (WEST[0]-d*NORTH_DIR[1], WEST[1]+d*NORTH_DIR[0])
    size = hypot(EAST[0]-NOTCH[0], EAST[1]-NOTCH[1])
    diagonal = ((EAST[0]-NOTCH[0])/size, (EAST[1]-NOTCH[1])/size)
    start = meet(NOTCH, diagonal, e, EAST_DIR) if d else EAST
    corner = meet(e, EAST_DIR, n, NORTH_DIR)
    r = 5.0-d
    a0, a1 = atan2(EAST_DIR[1], EAST_DIR[0]), atan2(NORTH_DIR[1], NORTH_DIR[0])+2*pi
    cut = r*tan((a1-a0)/2)
    a = (corner[0]-cut*EAST_DIR[0], corner[1]-cut*EAST_DIR[1])
    centre = (a[0]-r*EAST_DIR[1], a[1]+r*EAST_DIR[0])
    arc = [(centre[0]+r*sin(a0+(a1-a0)*i/BAYS[1]),
            centre[1]-r*cos(a0+(a1-a0)*i/BAYS[1])) for i in range(BAYS[1]+1)]
    return [start]+arc+[n]


def occupied(bay, floor):
    # Small clusters of rooms, stable at both levels of detail.
    return (bay//2*7+floor*11+(bay//2)*floor*3) % 13 in (0, 5) and (bay+floor) % 5 != 0


def tier(m, path, z, floors, first):
    """Glass skin, spandrels and full-height concrete ribs on the two streets."""
    top = z+floors*STOREY
    ring = REAR+path
    m.cap(ring, top, GRAVEL)
    for i, (a, b) in enumerate(zip(ring, ring[1:]+ring[:1])):
        if not 3 <= i < len(ring)-1:
            m.quad((*a, z), (*b, z), (*b, top), (*a, top), BRICK)
    runs = [(path[0], path[1], BAYS[0])]
    runs += [(a, b, 1) for a, b in zip(path[1:-2], path[2:-1])]
    runs += [(path[-2], path[-1], BAYS[2])]
    bay = 0
    for a, b, count in runs:
        w = m.wall(a, b)
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), PANE)
        for j in range(floors):
            w.panel(w.length/2, z+j*STOREY, w.length, .78, SPANDREL, .06)
            if m.detail:
                w.panel(w.length/2, z+j*STOREY+.78, w.length, .07, BRONZE, .09)
        w.box(w.length/2, top-.16, w.length, .34, .30, BRONZE, .07)
        step = w.length/count
        for i in range(count):
            for j in range(floors):
                lit = occupied(bay, first+j)
                if lit or (m.detail and (bay*5+(first+j)*3) % 7 == 0):
                    w.panel(step*(i+.5), z+j*STOREY+.88, step-.34, STOREY-.98,
                            ROOM if lit else PALE_PANE, .06)
            ribs(m, w, step*i, z, top)
            bay += 1
    ribs(m, w, w.length-.13, z, top)


def ribs(m, w, s, z, top):
    if m.detail:
        x, y = w.xy(s, .10)
        m.box(x, y, z, .25, .30, top-z-.16, RIB, w.angle, top=False, bottom=False)
    else:
        w.panel(s, z, .27, top-z-.16, RIB, .20)


def shopfront(m, w, s, width, night=True):
    """A bronze-framed shop window split into separate panes."""
    n = max(1, round(width/1.35))
    for i in range(n):
        w.panel(s-width/2+width*(i+.5)/n, .35, width/n-.10, 2.75,
                SHOP if night and i % 3 != 1 else SHOP_DARK, .13)
    if m.detail:
        w.panel(s, 2.42, width, .08, BRONZE, .17)
        w.panel(s, .23, width, .12, BRONZE, .17)


def ground(m, path):
    ring = REAR+path
    for i, (a, b) in enumerate(zip(ring, ring[1:]+ring[:1])):
        street = 3 <= i < len(ring)-1
        m.quad((*a, -1.8), (*b, -1.8), (*b, BASE), (*a, BASE), GRANITE if street else BRICK)
    walls = [m.wall(a, b) for a, b in zip(path, path[1:])]
    for w in walls:
        w.box(w.length/2, 3.48, w.length+.05, .30, .92, GRANITE, .05)
    east, north = walls[0], walls[-1]
    for k, s in enumerate((2.0, 5.9, 9.8)):
        shopfront(m, east, s, 3.1, k != 0)
    for w in walls[1:-1]:
        w.panel(w.length/2, .35, w.length-.16, 2.75, SHOP if w is not walls[2] else SHOP_DARK, .09)
    for k, s in enumerate((2.0, 6.0, 10.0)):
        shopfront(m, north, s, 3.2, k != 1)
    # Splayed granite portal around the office lobby.
    c = 14.35
    points = [(-1.75, .10), (1.75, .10), (1.45, 2.75), (.05, 3.12), (-1.45, 2.75)]
    for i in range(1, 4):
        m.tri(*[north.pt(c+u, z, .11) for u, z in (points[0], points[i], points[i+1])], SHOP)
    if m.detail:
        for u, v in zip(points[1:], points[2:]+points[:1]):
            m.beam(north.pt(c+u[0], u[1], .13), north.pt(c+v[0], v[1], .13), .13, "3b3d44", 4)
        for u in (-.45, .5):
            north.panel(c+u, .10, .07, 2.75, metal("b7b7b2"), .16)
        north.panel(c, 2.18, 2.95, .08, metal("b7b7b2"), .16)
    # Pale stone surround at the shop beside the hotel.
    s = north.length-2.45
    for u in (-2.2, 0, 2.2):
        north.box(s+u, -1.8, .42, .24, 5.25, STONE, .09)
    for u in (-1.1, 1.1):
        north.panel(s+u, .35, 1.7, 2.75, SHOP if u < 0 else SHOP_DARK, .13)
    for w, t in ((east, 6), (north, 6), (north, c)):
        m.light(*w.xy(t, 1.1), 2.6, 6, "ffc583")


def rear(m):
    """Low service range in the court and plain window bays above it."""
    yard = [(-14.26, -16.52), (-6.17, -16.64), (-3.67, -16.68), (-4.01, -15.61),
            (1.56, -12.21), (1.47, -9.02), (-14.30, -9.09)]
    m.prism(yard, -1.8, 4.2, BRICK, "8f8c86")
    w = m.wall(*REAR[:2])
    for j in range(11):
        z = BASE+j*STOREY+.95
        if not m.detail:
            w.panel(w.length/2, z, w.length-2, 1.45, PANE, .05)
        for i in range(5):
            lit = (i*4+j*7) % 11 == 0
            if m.detail or lit:
                w.panel(1.7+i*3.1, z, 1.75, 1.45, ROOM if lit else PANE, .07)
    if m.detail:
        for x, y in ((-9.4, -12.1), (-9.4, -13.9), (-7.4, -12.6)):
            m.box(x, y, 4.2, 1.05, 1.05, .95, "aaa9a3", bottom=False)
            m.column(x, y, 5.15, .38, .05, "4b5055", 8)


def rooftop(m, path):
    z = ROOF
    ring = REAR+path
    # A narrow metal coping on every edge.
    for i, w in enumerate(m.walls(ring)):
        if w.length > .4 and not 3 <= i < len(ring)-1:
            w.box(w.length/2, z, w.length, .26, .28, "c9c8c2", -.14)
    # Grey membrane wing behind the diagonal wall. Gravel covers the remainder.
    p = path[0]
    q = (p[0]+5*EAST_DIR[0], p[1]+5*EAST_DIR[1])
    m.prism([(-4.2, -8.65), (1.18, -8.62), (1.10, -5.94), (p[0]-.3, p[1]+.12),
             (q[0]-.2, q[1]), (-4.2, -2.1)], z+.01, z+.14, MEMBRANE)
    # Main plant room, beside the hotel's party wall.
    plant = [(-14.12, -7.95), (-4.25, -7.95), (-4.25, -.1), (-2.75, 1.15),
             (-3.75, 7.55), (-14.2, 7.55)]
    m.prism(plant, z, 43.15, "c4beb2", "827c77")
    for w in m.walls(plant):
        w.box(w.length/2, 43.15, w.length, .22, .24, "dad8d0", -.11)
    for x, y, w, d in ((-9.0, -1.2, 1.7, 2.7), (-11.8, -2.0, 2.4, 1.4), (-9.0, -6.2, 1.7, 2.1)):
        m.box(x, y, 43.15, w, d, .85, metal("c9cdcc"), bottom=False)
    m.column(-9.3, 3.7, 43.15, .62, 1.1, metal("c2c5c3"), 10)
    # Cooling tower within a low, dark screened well.
    well = [(-2.45, 1.75), (2.75, 3.95), (1.35, 7.45), (-3.45, 7.45)]
    m.prism(well, z, z+.18, "44484d")
    for w in m.walls(well):
        w.box(w.length/2, z+.18, w.length, .16, 1.75, metal("6b6a69"), -.08)
    m.box(-.6, 5.2, z+.18, 2.9, 3.0, 3.0, "c8cbc8", bottom=False)
    m.column(-.6, 5.2, z+3.18, 1.25, .28, "42494f", 14)
    # Long pale duct crossing the south wing on low feet.
    m.box(-1.45, -5.05, z+.85, 5.4, .62, .5, "d5d3cb")
    for x in (-3.2, .7):
        m.box(x, -5.05, z+.14, .22, .4, .71, "9da09f", top=False, bottom=False)
    if m.detail:
        for a in (pi/4, -pi/4):
            m.box(-.6, 5.2, z+3.46, 2.2, .22, .08, "d7dbd8", a, bottom=False)
        m.column(-9.3, 3.7, 44.25-.35, .75, .35, metal("dadbd6"), 10, .2)
        m.box(6.2, 9.3, z, 1.0, 1.0, .32, "655a50", pi/4, bottom=False)
        m.box(.7, 9.1, z, .7, .7, .8, "a5a6a3", bottom=False)
        for x, y in ((3.0, -1.7), (6.3, -.2), (9.2, 1.2)):
            m.box(x, y, z+.14, .8, .7, .42, "d3d2cb", .41, bottom=False)
        for x, y in ((-3.2, -3.4), (-2.1, -2.9)):
            m.box(x, y, z+.14, .8, .8, .95, "a8aaa7", bottom=False)
            m.column(x, y, z+1.09, .3, .05, "4b5055", 8)


def build(m):
    paths = [frontage(0), frontage(STEP), frontage(2*STEP)]
    ground(m, paths[0])
    tier(m, paths[0], BASE, 9, 0)
    tier(m, paths[1], SHAFT, 1, 9)
    tier(m, paths[2], SHAFT+STOREY, 1, 10)
    rooftop(m, paths[2])
    rear(m)
