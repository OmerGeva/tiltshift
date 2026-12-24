"""Kohl Building, 400 Montgomery Street. Local metres. See source.json."""
from math import cos, pi, sin
from art import ashlar, brick, glass, metal, window

PLACE = dict(
    name="Kohl Building", at=[-122.4025818, 37.7931566], angle=9.156,
    group="building", view=[0, -3, 23, 19.05, 50, 30], detail=54,
    replace=[[[14.39, .43], [7.17, .38], [7.32, -5.71], [14.16, -5.79], [14.28, -18.07],
              [-13.77, -18.07], [-13.89, -3.72], [-5.76, -3.61], [-5.68, -1.78],
              [-13.82, -1.89], [-13.93, 12.78], [-12.39, 12.75], [-12.22, 18.22],
              [14.39, 17.75]]])

STONE = ashlar("aca18d")
TRIM = "b8ae9a"
CARVED = "a0978a"
BASE = "85837d"
BASE_TRIM = "96938b"
PORTAL = "c9c3b4"
COURT = brick("b3a896")
ROOF = "cdc7b8"
PLANT = metal("b9bab4")
FRAME = metal("4b4a44")
DARK = glass("34424a")
SHOP = glass("2f3d45")

# The H, counterclockwise. The first six edges are the stone street fronts.
NW, SE = (-12.65, 11.85), (14.4, -17.6)
FRONT = [NW, (-12.65, -1.4), (-4.4, -1.4), (-4.4, -5.6), (-12.65, -5.6), (-12.65, -17.6), SE]
REAR = [(14.4, -6.3), (6.8, -6.3), (6.8, -1.2), (14.4, -1.2), (14.4, 8.75),
        (-3.6, 8.75), (-3.6, 11), (-8.9, 11), (-8.9, 11.85)]
# How each corner of FRONT moves when a course projects by one metre.
MITRE = [(-1, 0), (-1, -1), (-1, -1), (-1, 1), (-1, 1), (-1, -1), (0, -1)]
STREET = [(-12.65, 17.4), (-12.65, -17.6), SE]
STREET_MITRE = [(-1, 0), (-1, -1), (0, -1)]

SOUTH = [-10.1, -7.0, -3.8, .6, 4.7, 7.9, 11.0]     # x of each California Street bay
WEST_N, WEST_S = [7.7, 4.8, 1.6], [-8.9, -11.8, -15]  # y of each Montgomery Street bay
SILLS = [10.95, 14.75, 18.25, 21.75, 25.2, 28.7]


def course(m, z, top, out, tint, path=FRONT, mitre=MITRE, back=0, soffit=True):
    """A moulding that follows the street fronts with mitred corners."""
    def line(d):
        return [(x+d*u, y+d*v) for (x, y), (u, v) in zip(path, mitre)]
    a, b = line(out), line(back)
    for i in range(len(path)-1):
        m.quad((*a[i], z), (*a[i+1], z), (*a[i+1], top), (*a[i], top), tint)
        m.quad((*a[i], top), (*a[i+1], top), (*b[i+1], top), (*b[i], top), tint)
        if soffit:
            m.quad((*b[i], z), (*b[i+1], z), (*a[i+1], z), (*a[i], z), tint)
    m.quad((*b[0], z), (*a[0], z), (*a[0], top), (*b[0], top), tint)
    m.quad((*a[-1], z), (*b[-1], z), (*b[-1], top), (*a[-1], top), tint)


def pane(wall, floor, bay):
    """Roughly one room in five is occupied, scattered over floors and bays."""
    seed = (floor*37+bay*61+floor*bay*17+int(wall.length*10)) % 101
    return window("56636a") if seed < 20 else DARK


def sash(m, wall, s, z, w, h, floor, bay, trim=TRIM):
    wall.panel(s, z, w, h, pane(wall, floor, bay), .05)
    if m.detail:
        wall.panel(s, z+h*.49, w, .09, FRAME, .08)
        for side in (-1, 1):
            wall.box(s+side*(w/2+.11), z, .22, .16, h, trim, .06, False)
        wall.box(s, z+h, w+.44, .2, .24, trim, .08)
        wall.box(s, z-.2, w+.6, .36, .2, trim, .14)


def giant_order(m, wall, bays, first):
    """Ninth and tenth floors, tall arches between banded half columns."""
    for i, s in enumerate(bays):
        k = first+i
        wall.panel(s, 32.55, 1.65, 1.75, pane(wall, 9, k), .05)
        if not m.detail:
            wall.panel(s, 35.05, 1.65, 3.15, pane(wall, 10, k), .05)
            continue
        wall.arch(s, 35.05, 1.65, 3.3, pane(wall, 10, k), .05, 8)
        wall.panel(s, 36.35, 1.65, .1, FRAME, .08)
        wall.box(s, 34.3, 1.75, .24, .7, CARVED, .08)
        for side in (-1, 1):
            wall.box(s+side*.95, 32.2, .24, .24, 5.35, TRIM, .08, False)
        # A raised archivolt, with a keystone.
        z, r0, r1, n = 37.53, .83, 1.12, 8
        for j in range(n):
            t, u = pi*j/n, pi*(j+1)/n
            inner = [wall.pt(s+r0*cos(q), z+r0*sin(q), .2) for q in (t, u)]
            outer = [wall.pt(s+r1*cos(q), z+r1*sin(q), .2) for q in (t, u)]
            m.quad(inner[0], outer[0], outer[1], inner[1], TRIM)
        wall.box(s, 38.3, .34, .5, .75, CARVED, .15)
    for a, b in zip(bays, bays[1:]):
        middle, gap = (a+b)/2, abs(b-a)
        # The wide middle piers on California Street carry pairs.
        for s in ((middle-.62, middle+.62) if gap > 3.9 else (middle,)):
            x, y = wall.xy(s, .12)
            m.column(x, y, 32.2, .36, 6.6, TRIM, 8 if m.detail else 5, .31, False)
            if m.detail:
                for j in range(5):
                    m.column(x, y, 32.75+j*1.15, .43, .45, TRIM, 8, None)
                wall.box(s, 38.55, .95, .95, .5, CARVED, .1)


def attic(m, wall, bays, first):
    """Eleventh floor, small windows set in the carved frieze."""
    for i, s in enumerate(bays):
        wall.panel(s, 40.65, 1.5, 1.3, pane(wall, 11, first+i), .05)
        if m.detail:
            for side in (-1, 1):
                wall.box(s+side*.88, 40.4, .2, .2, 1.75, TRIM, .08, False)
    if m.detail:
        ends = sorted(bays)
        for a, b in zip(ends, ends[1:]):
            wall.box((a+b)/2, 40.5, max(.5, b-a-2.35), .22, 1.45, CARVED, .06)


def modillions(m, wall):
    n = max(2, round(wall.length/.95))
    for i in range(n):
        wall.box((i+.5)*wall.length/n, 42.95, .34, .85, .4, TRIM, .68, False)


def shopfronts(m, wall, bays, width):
    for i, s in enumerate(bays):
        wall.panel(s, .55, width, 7.55, SHOP, .05)
        # A few shop and mezzanine lights, never a continuous band.
        if (i*5+len(bays)) % 4 == 1:
            wall.panel(s-width*.25, 5.05, width*.42, 2.7, window("5a666b"), .09)
        if m.detail:
            wall.box(s, 4.35, width, .22, .45, FRAME, .1)
            for t in (-.5, 0, .5):
                wall.box(s+t*width, .5, .12, .2, 7.6, FRAME, .1, False)
            wall.box(s, 0, width, .3, .55, BASE, .1)


def pier(m, wall, s, w):
    wall.box(s, -3, w, .5, 11.35, BASE, .2, False)
    if m.detail:
        wall.box(s, 0, w+.16, .7, .7, BASE_TRIM, .2)
        wall.box(s, 7.95, w+.16, .68, .4, BASE_TRIM, .22)


def entrance(m, wall, s):
    """The arched Montgomery Street portal in the bridge across the H."""
    wall.box(s, -3, 4.1, .8, 11.4, PORTAL, .1)
    wall.panel(s, .1, 2.35, 3.9, SHOP, .54)
    wall.panel(s, .3, 1.5, 2.5, window("c49b5d"), .58)
    if not m.detail:
        wall.panel(s, 5.2, 2.3, 1.6, SHOP, .54)
        return
    for side in (-1, 1):
        wall.box(s+side*1.42, 0, .42, .4, 4.3, PORTAL, .62, False)
    wall.box(s, 4.3, 3.5, .55, .7, PORTAL, .66)
    z, r = 5.2, 1.2
    ring = [(s+r*cos(pi*j/10), z+r*1.1*sin(pi*j/10)) for j in range(11)]
    outer = [(s+(r+.4)*cos(pi*j/10), z+(r+.4)*1.1*sin(pi*j/10)) for j in range(11)]
    for j in range(10):
        m.tri(wall.pt(s, z, .54), wall.pt(*ring[j], .54), wall.pt(*ring[j+1], .54), SHOP)
        m.quad(wall.pt(*ring[j], .68), wall.pt(*outer[j], .68),
               wall.pt(*outer[j+1], .68), wall.pt(*ring[j+1], .68), CARVED)
    wall.box(s, 6.4, .55, .5, 1.1, PORTAL, .75)


def court_windows(m, wall, columns, low=0):
    for bay, s in enumerate(columns):
        for floor, z in enumerate(SILLS[low:]+[32.4, 35.7, 39.7], 3+low):
            wall.panel(s, z, 1.25, 1.9, pane(wall, floor, bay+3), .05)
            if m.detail:
                wall.panel(s, z+.93, 1.25, .08, FRAME, .08)
                wall.box(s, z-.16, 1.5, .24, .16, TRIM, .1)


def roofscape(m):
    ring = FRONT+REAR
    m.cap(ring, 43.95, ROOF)
    # Low parapet behind the cornice.
    course(m, 43.95, 45.25, 0, TRIM, back=-.35, soffit=False)
    inner = [(x-.35*u, y-.35*v) for (x, y), (u, v) in zip(FRONT, MITRE)]
    for a, b in zip(inner, inner[1:]):
        m.quad((*b, 43.95), (*a, 43.95), (*a, 45.25), (*b, 45.25), ROOF)
    # Penthouse over the north wing, crossbar rooms and the elevator bulkhead.
    m.prism([(-8.4, -.8), (14.4, -.8), (14.4, 8.75), (-8.4, 8.75)], 43.95, 47.7, COURT, ROOF)
    m.prism([(-3.5, -8.2), (-.8, -8.2), (-.8, -10), (2.8, -10), (2.8, -.8), (-3.5, -.8)],
            43.95, 47.2, COURT, ROOF)
    m.box(4.75, -3.6, 43.95, 5.9, 6.7, 7.75, COURT, top=ROOF)
    # Sunken plant enclosure south of the bulkhead.
    for x, y, w, d in ((-.65, -11.55, .3, 3.1), (7.05, -11.55, .3, 3.1), (3.2, -13, 8, .3)):
        m.box(x, y, 43.95, w, d, 1.1, TRIM, bottom=False)
    m.box(3.9, -11.35, 43.95, 5.1, 1.9, .75, metal("77797a"), bottom=False)
    if m.detail:
        for x, y, w, d in ((4.75, -.4, 5.9, .3), (4.75, -6.8, 5.9, .3),
                           (1.95, -3.6, .3, 6.1), (7.55, -3.6, .3, 6.1)):
            m.box(x, y, 51.7, w, d, .65, TRIM, bottom=False)
        for i in range(9):
            m.box(1.65+i*.56, -11.35, 44.7, .16, 1.9, .16, PLANT, bottom=False)
        for x in (9.05, 10.6):
            m.box(x, -11.7, 43.95, .75, 2.7, 1.35, PLANT, bottom=False)
        for y in (-8.5, -9.6):
            m.box(-3.95, y, 43.95, .9, .75, 1.3, PLANT, bottom=False)
        m.box(-1.2, -7, 47.2, 2.6, 1.9, .9, PLANT, bottom=False)
        m.box(-1.6, -.1, 47.7, 2.1, 1.1, .8, PLANT, bottom=False)
        for x in (-3, -.6, 1.9):
            m.box(x, 5.8, 47.7, 1.1, 1.1, .7, PLANT, bottom=False)
        m.box(-4.7, 3.9, 47.7, 2.4, 1.2, .65, PLANT, bottom=False)
    m.column(7.2, -3.4, 51.7, .28, 2.3, metal("6f7374"), 8)
    if not m.detail:
        return
    # Pipe run on the northwest corner and the davit frame over Montgomery Street.
    m.rail([(-8.8, 3.6, 45), (-10.5, 3.6, 45), (-10.5, 11, 45)], .13, PLANT, 4)
    m.rail([(-12, -9.7, 45.2), (-11.2, -6.2, 45.2)], .1, FRAME, 4)
    for x, y in ((-12, -9.7), (-11.2, -6.2), (-10.5, 3.6), (-10.5, 11)):
        m.beam((x, y, 43.95), (x, y, 45.2), .08, FRAME, 4)


def build(m):
    # Shafts of the H. The front starts above the base, the courts reach their roofs.
    for a, b in zip(FRONT, FRONT[1:]):
        m.quad((*a, 5.5), (*b, 5.5), (*b, 43.95), (*a, 43.95), STONE)
    back = [SE]+REAR+[NW]
    for a, b in zip(back, back[1:]):
        m.quad((*a, -3), (*b, -3), (*b, 43.95), (*a, 43.95), COURT)

    # Two storey base, running past the tower to the low north annex.
    north, south = m.wall(*STREET[:2]), m.wall(*STREET[1:])
    for a, b in zip(STREET, STREET[1:]):
        m.quad((*a, -3), (*b, -3), (*b, 10.1), (*a, 10.1), BASE)
    m.prism([(-12.65, -5.6), (-11.05, -5.6), (-11.05, -1.4), (-12.65, -1.4)], 5.5, 10.35, BASE)
    m.cap([(-11.05, -5.6), (-4.4, -5.6), (-4.4, -1.4), (-11.05, -1.4)], 6.2, ROOF)
    m.cap([(6.8, -6.3), (14.4, -6.3), (14.4, -1.2), (6.8, -1.2)], 5.2, ROOF)
    m.prism([(-12.65, 11.85), (-8.9, 11.85), (-8.9, 17.4), (-12.65, 17.4)], -3, 10.1, BASE, ROOF)
    m.prism([(-8.9, 11), (-3.6, 11), (-3.6, 17.3), (-8.9, 17.3)], -3, 13.3, COURT, ROOF)
    m.prism([(-3.6, 8.75), (14.4, 8.75), (14.4, 17.4), (-3.6, 17.4)], -3, 6.2, COURT, ROOF)

    def y(v): return 17.4-v
    def x(v): return v+12.65
    shopfronts(m, north, [y(v) for v in WEST_N+WEST_S], 2.35)
    shopfronts(m, north, [y(14.1)], 3.7)
    shopfronts(m, south, [x(v) for v in SOUTH], 2.45)
    for v, w in ((16.75, 1.2), (10.6, 2.6), (6.25, .5), (3.2, .5), (-.55, 1.7),
                 (-6.7, 1.7), (-10.35, .5), (-13.4, .5), (-16.95, 1.3)):
        pier(m, north, y(v), w)
    for v, w in ((-11.95, 1.4), (-8.55, .5), (-5.4, .5), (-1.6, 1.6), (2.65, 1.6),
                 (6.3, .5), (9.45, .5), (13.35, 2)):
        pier(m, south, x(v), w)
    entrance(m, north, y(-3.55))
    street = dict(path=STREET, mitre=STREET_MITRE)
    course(m, 8.35, 9.55, .42, BASE, **street)
    course(m, 9.55, 10.35, .85, BASE_TRIM, **street)
    if m.detail:
        course(m, 9.3, 9.55, .6, BASE_TRIM, **street)

    walls = [m.wall(a, b) for a, b in zip(FRONT, FRONT[1:])]
    fronts = [(walls[0], [11.85-v for v in WEST_N], 0),
              (walls[4], [-5.6-v for v in WEST_S], 3),
              (walls[5], [x(v) for v in SOUTH], 7)]
    for wall, bays, first in fronts:
        for floor, z in enumerate(SILLS, 3):
            for i, s in enumerate(bays):
                sash(m, wall, s, z, 1.6, 2.15 if floor > 3 else 2.05, floor, first+i)
        giant_order(m, wall, bays, first)
        attic(m, wall, bays, first)
    # The recess has one bay at the back and plainer returns.
    court_windows(m, walls[2], [2.1])
    court_windows(m, walls[1], [2.6, 6])
    court_windows(m, walls[3], [2.2, 5.6])
    # Rear courts, where the bay count is an estimate.
    rear = [m.wall(a, b) for a, b in zip(back, back[1:])]
    court_windows(m, rear[1], [2.2, 5.4])
    court_windows(m, rear[2], [2.55])
    court_windows(m, rear[3], [2.2, 5.4])
    court_windows(m, rear[5], [2, 5.5, 9, 12.5, 16])

    course(m, 13.65, 14.3, .4, CARVED)              # lion head belt
    course(m, 31.65, 32.15, .5, TRIM)               # water table below the arches
    course(m, 39.1, 39.75, .22, CARVED)
    course(m, 39.75, 40.2, .6, TRIM)
    course(m, 42.35, 43.35, .28, CARVED)
    course(m, 43.35, 44.05, 1.42, TRIM)             # main cornice
    if m.detail:
        course(m, 14.3, 14.45, .55, TRIM)
        course(m, 42.6, 42.85, .45, TRIM)
        for wall in walls:
            modillions(m, wall)
        for wall, bays, _ in fronts:
            n = round(wall.length/.62)
            for i in range(n):
                wall.box((i+.5)*wall.length/n, 13.78, .3, .2, .36, TRIM, .45, False)
    roofscape(m)
