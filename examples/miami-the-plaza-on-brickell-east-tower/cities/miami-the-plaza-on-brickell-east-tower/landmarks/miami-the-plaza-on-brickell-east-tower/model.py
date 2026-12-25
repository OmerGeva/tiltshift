"""The Plaza on Brickell, east tower. Local +X points along the slab toward the bay."""
from math import cos, pi
from zlib import crc32
from art import clear_glass, glass, metal, rectangle, warm
from shapely.geometry import Polygon

# West stub, main slab and stepped bay end, measured from lidar.
SOUTH = [(-30.5, -10.1), (-19.2, -10.1), (-19.2, -11.9), (19, -11.9), (19, -13.5),
         (26.5, -13.5), (26.5, -9), (28.8, -9), (28.8, -4.2), (30.3, -4.2)]
PLAN = SOUTH + [(x, -y) for x, y in SOUTH[::-1]]
MASK = [(-32.6, -10.2), (-19.2, -10.2), (-10, -13.6), (26.6, -13.6), (32, -8.5),
        (32, 8.5), (26.6, 13.6), (-10, 13.6), (-19.2, 10.2), (-32.6, 10.2)]

PLACE = dict(name="The Plaza on Brickell East", at=[-80.1901881, 25.7650281],
             group="attraction", angle=-12.93, view=[0, 0, 92, 17.6, 62, -48],
             detail=60, replace=[MASK],
             lot=dict(ground=[-33.7, -14.7, 33.1, 14.7], surface="plaza"))

WHITE, SHADE, FRAME = "eeece6", "d8d8d3", "f5f4ef"
TEAL = glass("2c7473")
DEEP = glass("2b4349")
RAIL = clear_glass("8fd0cb")
FAR_RAIL = "cbdcd9"                # slab edge and glass guard read as one band
LAMP = warm("4e8784")
GREY = metal("a9b0b2")
ROOF = "c9c8c2"

STOREY = 2.951                      # lidar slab spacing
WEST_ROOF, ROOF_B, ROOF_C = 166.9, 174.0, 177.2
BASE = WEST_ROOF - 53*STOREY        # top of the lobby storeys, about 10.5 m
LEVELS = [BASE + i*STOREY for i in range(54)] + [170.45]


def parapet(m, ring, z, roof, top, wall=WHITE, floor=ROOF):
    """Outer wall, coping, inner upstand and a sunken roof."""
    inner = list(Polygon(ring).buffer(-.36, join_style=2).exterior.coords)[:-1]
    if Polygon(inner).exterior.is_ccw is False:
        inner = inner[::-1]
    m.sides(ring, z, ring, top, wall)
    m.cap(ring, top, FRAME, [inner])
    m.sides(inner[::-1], roof, inner[::-1], top, SHADE)
    m.cap(inner, roof, floor)


def occupied(name, i):
    return crc32(f"{name}/{i}".encode()) % 100 < 11


def glazed(m, wall, name, s, width, floors, tint=TEAL, mullions=2, bands=True):
    """One vertical window strip, white floor edges and a few lit rooms."""
    top = floors[-1] + STOREY
    wall.panel(s, floors[0], width, top-floors[0], tint, .05)
    for i, z in enumerate(floors):
        if bands:
            wall.panel(s, z-.24, width, .48 if m.detail else .56, WHITE, .14)
        if occupied(name, i):
            side = -1 if crc32(f"{i}{name}".encode()) & 1 else 1
            wall.panel(s+side*width*.22, z+.3, min(width*.4, 3.4), 2.2, LAMP, .09)
        if m.detail and mullions:
            wall.panel(s, z+1.04, width, .09, FRAME, .12)
            wall.panel(s, z+1.9, width, .09, FRAME, .12)
    if m.detail:
        for j in range(1, mullions+1):
            wall.panel(s+width*(j/(mullions+1)-.5), floors[0], .1, top-floors[0], FRAME, .13)


def balconies(m, wall, name, s, width, depth, bow, n, floors, roof):
    """Bowed slabs over a dark recess. `depth` is at the ends, `bow` adds the middle."""
    def front(j, k):
        t = 2*j/k - 1
        return s + width*t/2, depth + bow*(1-t*t)

    glazed(m, wall, name, s, width, floors, DEEP, 0, False)
    k = n if m.detail else max(1, n-1)
    pts = [front(j, k) for j in range(k+1)]
    a, b = s-width/2, s+width/2
    for z in floors[1:] + [roof]:
        last = z == roof
        for (s0, d0), (s1, d1) in zip(pts, pts[1:]):
            def face(z0, z1, tint, out=0):
                m.quad(wall.pt(s0, z0, d0+out), wall.pt(s1, z0, d1+out),
                       wall.pt(s1, z1, d1+out), wall.pt(s0, z1, d0+out), tint)
            if m.detail or last:
                face(z-.34, z+.06, FRAME)
            else:
                face(z-.34, z+.95, FAR_RAIL)
            if m.detail and not last:
                face(z+.06, z+1.04, RAIL)
                face(z+1.04, z+1.15, FRAME, .02)
        if m.detail or last:
            outline = [wall.xy(a)] + [wall.xy(p, d) for p, d in pts] + [wall.xy(b)]
            m.cap(outline, z+.06, SHADE if not last else ROOF)
            for p, d, turn in ((a, depth, 0), (b, depth, 1)):
                q = [wall.pt(p, z-.34), wall.pt(p, z-.34, d), wall.pt(p, z+.06, d), wall.pt(p, z+.06)]
                m.quad(*(q[::-1] if turn else q), FRAME)
    # Privacy wall between the paired apartments.
    if width > 8:
        m.box(*wall.xy(s, (depth+bow)*.42), floors[0], .22, (depth+bow)*.84,
              roof-floors[0], WHITE, wall.angle, False, False)


def lobby(m):
    m.sides(PLAN, 0, PLAN, BASE, WHITE)
    for f, wall in enumerate(m.walls(PLAN)):
        if wall.length < 4:
            continue
        n = max(1, round(wall.length/4.6))
        step = wall.length/n
        for i in range(n):
            s = (i+.5)*step
            wall.panel(s, .25, step-.9, 4.35, DEEP, .05)
            wall.panel(s, 5.6, step-.9, 3.9, TEAL, .05)
            if (i*3+f) % 4 == 0:
                wall.panel(s, .5, step-1.5, 3.4, LAMP, .1)
            if m.detail:
                wall.panel(s, .25, .12, 9.25, FRAME, .13)
                wall.panel(s, 7.5, step-.9, .1, FRAME, .12)
    # Flat entrance canopy on the bay side.
    m.box(31.1, 0, 4.7, 1.7, 9.4, .35, FRAME)
    for y in (-4.2, 4.2):
        m.box(31.6, y, 0, .32, .32, 4.7, FRAME, top=False, bottom=False)
    m.light(31.6, 0, 4.4, 6, "ffd3a0")


def shaft(m):
    low, high = LEVELS[:-2], LEVELS
    m.sides(PLAN, BASE, PLAN, WEST_ROOF, WHITE)
    for name, sign in (("s", -1), ("n", 1)):
        def side(x0, x1, y):
            return m.wall((x0, sign*y), (x1, sign*y)) if sign < 0 else m.wall((x1, sign*y), (x0, sign*y))

        def strip(x0, x1, y, floors, mullions):
            wall = side(x0, x1, y)
            glazed(m, wall, f"{name}{x0}", wall.length/2, wall.length, floors, mullions=mullions,
                   bands=m.detail)
        strip(-30.2, -26.7, 10.1, low, 2)
        strip(-24.6, -21.3, 10.1, low, 1)
        strip(-18.8, -15.6, 11.9, high, 2)
        strip(-13.7, -11.4, 11.9, high, 1)
        strip(8.4, 11.9, 11.9, high, 1)
        strip(19.5, 21.7, 13.5, high, 1)
        strip(23.1, 26.2, 13.5, high, 2)
        if not m.detail:
            # Paired strips share one white wall, so one floor line serves both.
            for x0, x1, y, floors in ((-30.2, -21.3, 10.1, low), (-18.8, -11.4, 11.9, high),
                                      (8.4, 11.9, 11.9, high), (19.5, 26.2, 13.5, high)):
                wall = side(x0, x1, y)
                for z in floors:
                    wall.panel(wall.length/2, z-.24, wall.length, .56, WHITE, .14)
        wall = side(-10.3, 7, 11.9)
        balconies(m, wall, f"{name}bow", wall.length/2, wall.length, 1.05, .7, 4, high, ROOF_B)
        wall = side(13.3, 19, 11.9)
        balconies(m, wall, f"{name}bay", wall.length/2, wall.length, 1.55, 0, 1, high, ROOF_B)
    west = m.wall((-30.5, 10.1), (-30.5, -10.1))
    for s in (1.75, west.length-1.75):
        glazed(m, west, f"w{s:.0f}", s, 2.9, low)
    balconies(m, west, "west", west.length/2, 12.3, .95, 1.1, 4, low, WEST_ROOF)
    east = m.wall((28.8, -9.9), (28.8, 9.9))
    # The recess glass follows the stepped wall; bowed slabs cross all of it.
    glazed(m, m.wall((30.3, -4.2), (30.3, 4.2)), "east", 4.2, 7.6, high, DEEP, 0, False)
    for y in (-6.6, 6.6):
        glazed(m, east, f"east{y}", 9.9+y, 4.4, high, DEEP, 0, False)
    bay_balconies(m, high)


def bay_balconies(m, floors):
    n = 5 if m.detail else 3
    arc = [(30.25+1.7*cos(pi*(j/n-.5)), -9.9+19.8*j/n) for j in range(n+1)]
    ring = [(26.5, -9.9)] + arc + [(26.5, 9.9)]
    for z in floors[1:] + [ROOF_B]:
        last = z == ROOF_B
        for a, b in zip(ring, ring[1:]):
            if m.detail or last:
                m.quad((*a, z-.34), (*b, z-.34), (*b, z+.06), (*a, z+.06), FRAME)
            else:
                m.quad((*a, z-.34), (*b, z-.34), (*b, z+.95), (*a, z+.95), FAR_RAIL)
            if m.detail and not last:
                m.quad((*a, z+.06), (*b, z+.06), (*b, z+1.04), (*a, z+1.04), RAIL)
                m.quad((*a, z+1.04), (*b, z+1.04), (*b, z+1.15), (*a, z+1.15), FRAME)
        if m.detail or last:
            m.cap(ring, z+.06, ROOF if last else SHADE)


def crown(m):
    parapet(m, rectangle(-24.85, 0, 11.3, 20.2), WEST_ROOF, WEST_ROOF, 167.9)
    parapet(m, rectangle(-4.6, 0, 29.2, 23.8), WEST_ROOF, ROOF_B, 176.4)
    end = [(10, -11.9)] + SOUTH[3:]
    parapet(m, end + [(x, -y) for x, y in end[::-1]], WEST_ROOF, ROOF_C, 179.0)
    # Mechanical penthouse with an open cooling well at its west end.
    parapet(m, rectangle(3.9, 0, 22.8, 9.2), ROOF_B, 180.8, 184.3)
    parapet(m, rectangle(-13.9, 0, 12.8, 9.2), WEST_ROOF, 178.5, 184.3, floor="77797a")
    m.box(-12.6, 0, 178.5, 7.6, 6, 4.8, GREY, bottom=False)
    # The crown reads as a square grid from Brickell Avenue.
    dark = glass("536a70")
    end = m.wall((-20.3, 4.6), (-20.3, -4.6))
    for row in range(3):
        for i in range(3):
            end.panel(1.75+2.85*i, 176.2+2.65*row, 2.05, 1.95, dark, .05)
        for wall in (m.wall((-20.3, -4.6), (-7.5, -4.6)), m.wall((-7.5, 4.6), (-20.3, 4.6))):
            for i in range(4):
                wall.panel(1.75+3.1*i, 176.9+2.45*row, 2.2, 1.8, dark, .05)
    # Hoist frame, the highest measured point.
    for x in (-20.7, -16.9):
        m.box(x, 0, 183.6, .5, .7, 4.95, GREY, top=False, bottom=False)
    m.box(-18.8, 0, 188.5, 4.7, .8, .6, GREY)
    m.box(-18.8, 0, 186.3, 3.3, .5, .35, GREY)
    # Bay-side plant and the smaller roof units.
    m.box(21.55, -.65, ROOF_C, 3.1, 11.3, 3.3, GREY, bottom=False)
    for x, y, w, d, h in ((13.8, -7.6, 4.2, 1.2, 1.5), (16, -9.1, 1.2, 3.4, 1.5)):
        m.box(x, y, ROOF_C, w, d, h, GREY, bottom=False)
    if m.detail:
        for x, y in ((-6.7, 7.7), (5.4, 7.7), (-5.6, -7.7)):
            m.box(x, y, ROOF_B, 4, 2.8, .5, "8b8f8f", bottom=False)
        for y in (-3.9, -1.7, .5, 2.7):
            m.box(21.55, y, ROOF_C+3.3, 1.7, 1.3, .18, "6f7677", bottom=False)
        for x in (-14.4, -10.8):
            m.column(x, 0, 183.3, 1.45, .3, "59605f", 12, cap="3f4646")
        for x in (-2, 4, 10):
            m.box(x, 0, 180.8, 2.6, 3.4, 1.2, GREY, bottom=False)


def build(m):
    lobby(m)
    shaft(m)
    crown(m)
