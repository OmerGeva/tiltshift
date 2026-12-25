"""901 Fifth Avenue, Seattle. Three interlocking ribbed shafts."""
from math import hypot
from zlib import crc32
from art import Paint, clear_glass, glass, leaf, metal, pavers, warm

# The outer rib line at street level, from federal lidar.
BASE = [(-26.45, -15.55), (-6.5, -15.55), (-6.5, -17.95), (21.4, -17.95), (21.4, -6.35),
        (26.5, -6.35), (26.5, 15.45), (6.2, 15.45), (6.2, 17.95), (-21.4, 17.95),
        (-21.4, 6.6), (-26.45, 6.6)]
MIDDLE = [(-26.45, -15.55), (12.4, -15.55), (12.4, -6.35), (26.5, -6.35), (26.5, 15.45),
          (-7.2, 15.45), (-7.2, 6.6), (-26.45, 6.6)]
TOP = [(-26.45, -15.55), (12.4, -15.55), (12.4, 6.6), (-26.45, 6.6)]

PLACE = dict(name="901 Fifth Avenue", at=[-122.33195783, 47.60579621], group="attraction", angle=30.8,
             view=[0, 0, 80, 17.35, 58, 4], detail=62, replace=[BASE],
             lot=dict(ground=[(-27.5, -16.6), (-7.55, -16.6), (-7.55, -19), (22.5, -19),
                              (22.5, -7.4), (32.8, -7.4), (32.8, 18.9), (-22.45, 18.9),
                              (-22.45, 7.65), (-27.5, 7.65)], surface="plaza"))

CONCRETE = Paint("c3ae90")
JOINT = Paint("a08d73")
PANE = glass("40586d")
BLIND = glass("71899a")
SPANDREL = glass("263440")
LOUVRE = Paint("292b2e")
ROOF = Paint("d9d8d2")
WHITE = Paint("e6e4dc")
STEEL = metal("8b9190")
GRANITE = Paint("3d4145")
PAVING = pavers("a5a6a3")
BAMBOO = leaf("6f9150")

FLOOR = 3.82
LOBBY = 5.8
BAY = 2.85
REACH = 1.05            # ribs in front of the glass
C_ROOF, B_ROOF, A_ROOF = 97.5, 139.9, 162.6
C_RIM, B_RIM, A_RIM = 98.05, 140.5, 163.65
RIB = 1.12
CORNER = 1.5
# One plane each: start, end, rim, corner at start, corner at end, and the
# height where each length of the wall comes clear of the lower roofs.
FACES = [
    ((-26.45, -15.55), (12.4, -15.55), A_RIM, 1, 1, [(19.95, 0), (99, C_ROOF)]),
    ((12.4, -15.55), (12.4, 6.6), A_RIM, 1, 1, [(9.2, C_ROOF), (99, B_ROOF)]),
    ((12.4, 6.6), (-26.45, 6.6), A_RIM, 1, 1, [(19.6, B_ROOF), (33.8, C_ROOF), (99, 0)]),
    ((-26.45, 6.6), (-26.45, -15.55), A_RIM, 1, 1, [(99, 0)]),
    ((12.4, -6.35), (26.5, -6.35), B_RIM, 0, 1, [(9, C_ROOF), (99, 0)]),
    ((26.5, -6.35), (26.5, 15.45), B_RIM, 1, 1, [(99, 0)]),
    ((26.5, 15.45), (-7.2, 15.45), B_RIM, 1, 1, [(20.3, 0), (99, C_ROOF)]),
    ((-7.2, 15.45), (-7.2, 6.6), B_RIM, 1, 0, [(99, C_ROOF)]),
    ((-6.5, -17.95), (21.4, -17.95), C_RIM, 1, 1, [(99, 0)]),
    ((21.4, -17.95), (21.4, -6.35), C_RIM, 1, 0, [(99, 0)]),
    ((6.2, 17.95), (-21.4, 17.95), C_RIM, 1, 1, [(99, 0)]),
    ((-21.4, 17.95), (-21.4, 6.6), C_RIM, 1, 0, [(99, 0)]),
]


def inset(ring, d):
    """Offset a rectilinear counterclockwise ring toward its inside."""
    out = []
    for p, q, r in zip(ring[-1:]+ring[:-1], ring, ring[1:]+ring[:1]):
        x, y = q
        for a, b in ((p, q), (q, r)):
            n = hypot(b[0]-a[0], b[1]-a[1])
            x -= d*(b[1]-a[1])/n
            y += d*(b[0]-a[0])/n
        out.append((x, y))
    return out


def positions(length, first, last):
    """Rib centres between corner piers, keeping the measured bay."""
    if first and last:
        n = round((length-CORNER)/BAY)
        return [CORNER/2+(length-CORNER)*i/n for i in range(1, n)]
    run = [CORNER/2+BAY*i for i in range(1, 20)]
    run = [s for s in run if s < length-.3]
    return run if first else [length-s for s in reversed(run)]


def volume(m, ring, z, rim, roof):
    core = inset(ring, REACH)
    m.prism(core, z, rim, PANE, cap=False)
    lip = inset(core, .4)
    m.cap(core, rim, CONCRETE, holes=[lip])
    m.sides(lip[::-1], roof, lip[::-1], rim, WHITE)
    m.cap(lip, roof, ROOF)
    for wall in m.walls(core):
        s, w = wall.length/2, wall.length
        # The dark plant floors share a level around all three shafts.
        for a, b in ((90.7, 95.2), (155.4, 159.7)):
            if z <= a < rim:
                wall.panel(s, a, w, b-a, LOUVRE, .06)
        if m.detail:
            for f in range(41):
                y = LOBBY+f*FLOOR-1.42
                if z <= y and y+1.42 < rim-.4 and not (89.4 < y < 95.2 or 154.1 < y < 159.7):
                    wall.panel(s, y, w, 1.42, SPANDREL, .035)


def rib(m, wall, s, z, top):
    a, b = s-RIB/2, s+RIB/2
    p = [wall.xy(a, -REACH), wall.xy(a), wall.xy(b), wall.xy(b, -REACH)]
    for u, v in zip(p, p[1:]):
        m.quad((*u, z), (*v, z), (*v, top), (*u, top), CONCRETE)
    m.quad(*[(*q, top) for q in p[::-1]], CONCRETE)
    if m.detail:
        for f in range(2, 41, 4):
            y = LOBBY+f*FLOOR
            if z+1 < y < top-1:
                wall.panel(s, y, RIB, .11, JOINT, .025)


def facade(m, j, face):
    a, b, rim, first, last, spans = face
    wall = m.wall(a, b)
    ribs = positions(wall.length, first, last)

    def base(s):
        return next(z for end, z in spans if s < end)

    for s in ribs:
        rib(m, wall, s, base(s), rim+.12)
    stops = ([CORNER/2] if first else [])+ribs+([wall.length-CORNER/2] if last else [])
    for i, (s, t) in enumerate(zip(stops, stops[1:])):
        c, z = (s+t)/2, max(base(s), base(t))
        for f in range(41):
            y = LOBBY+f*FLOOR
            if y < z+.4 or y+2.3 > rim-.4 or 89 < y < 95.2 or 154 < y < 159.7:
                continue
            seed = crc32(f"{j}/{i}/{f}".encode()) % 1009
            if seed < 76:
                wall.panel(c, y+.1, 1.62, 2.12, warm("8d8674" if seed % 3 else "a08e6d"), .09-REACH)
            elif m.detail and seed < 175:
                wall.panel(c, y+.1, 1.62, 2.12, BLIND, .09-REACH)


def corners(m):
    # Each point sits on the outside corner. The signs lead into the building.
    for x, y, i, j, z, top in [
        (-26.45, -15.55, 1, 1, 0, A_RIM), (12.4, -15.55, -1, 1, C_ROOF, A_RIM),
        (12.4, 6.6, -1, -1, B_ROOF, A_RIM), (-26.45, 6.6, 1, -1, 0, A_RIM),
        (26.5, -6.35, -1, 1, 0, B_RIM), (26.5, 15.45, -1, -1, 0, B_RIM),
        (-7.2, 15.45, 1, -1, C_ROOF, B_RIM),
        (-6.5, -17.95, 1, 1, 0, C_RIM), (21.4, -17.95, -1, 1, 0, C_RIM),
        (6.2, 17.95, -1, -1, 0, C_RIM), (-21.4, 17.95, 1, -1, 0, C_RIM)]:
        m.box(x+i*CORNER/2, y+j*CORNER/2, z, CORNER, CORNER, top+.12-z, CONCRETE, bottom=False)


def penthouse(m):
    z = A_ROOF
    # A low plant deck between two taller enclosures, by the notch.
    m.box(3.2, .25, z, 12, 6.9, .72, STEEL, top=ROOF, bottom=False)
    m.box(-1.3, -1.05, z, 3, 4.1, 3.12, WHITE, bottom=False)
    m.box(7.2, -1.65, z, 4, 2.9, 3.12, WHITE, bottom=False)
    m.box(7.2, 1.85, z, 4, 4.1, 2.15, WHITE, bottom=False)
    m.box(-1.4, -2.4, z+3.12, 1.2, 1, 1.95, STEEL, bottom=False)
    m.beam((-.75, -.55, z+3.1), (-.75, -.55, z+6.2), .11, STEEL, 5)
    # Window washing rig on the open roof.
    m.box(-7.1, 1.35, z, 1.3, 1.5, 2.1, STEEL, bottom=False)
    m.box(-7.3, 1.35, z+2.1, 4.1, .55, .6, STEEL)
    for x in (1.6, 4):
        m.column(x, -.3, z+.72, .95, .55, LOUVRE, 12 if m.detail else 8)
    if m.detail:
        for x in (-1.3, 7.2):
            m.wall((x-1.3, -3.1), (x+1.3, -3.1)).panel(1.3, z+.6, 2.4, 1.7, LOUVRE)
        for s in range(5):
            m.box(1.1+s*.85, 2.5, z+.72, .45, 1.3, .5, STEEL, bottom=False)


def entrance(m):
    """Fifth Avenue pavilion. The canopy is measured, its glazing is by eye."""
    m.box(29.25, 13.1, 4.0, 5.5, 8.7, .32, STEEL, top=WHITE)
    hall = [(26.5, 10.2), (30.2, 10.2), (30.2, 16), (26.5, 16)]
    m.sides(hall[:4], .1, hall[:4], 4, clear_glass("86aab2"))
    m.box(27.1, 13.1, .1, .5, 5.4, 3.7, warm("d9a45c"), bottom=False)
    m.light(29.6, 13.1, 3.4, 7, "ffd09a")
    if m.detail:
        for x, y in hall+[(30.2, 12.1), (30.2, 14.1)]:
            m.box(x, y, .1, .12, .12, 3.9, STEEL, bottom=False)
        for w in m.walls(hall)[:3]:
            w.box(w.length/2, 2.65, w.length, .1, .12, STEEL)
    # Dark stone planters step along the glass wall.
    for y, d, h in ((-2.8, 6, 1.15), (3.4, 5.6, .8)):
        m.box(29.6, y, .1, 2.4, d, h, GRANITE, bottom=False)
        m.box(29.6, y, .1+h, 2, d-.4, .5, BAMBOO, bottom=False)


def street(m):
    m.prism([(-27.4, -16.5), (-7.45, -16.5), (-7.45, -18.9), (22.4, -18.9), (22.4, -7.3),
             (32.7, -7.3), (32.7, 18.8), (-22.35, 18.8), (-22.35, 7.55), (-27.4, 7.55)], 0, .1, PAVING)
    # Occupied ground floor bays, set between ribs.
    for wall, bays in ((m.wall(*FACES[3][:2]), (2, 3, 5)), (m.wall(*FACES[8][:2]), (2, 6)),
                       (m.wall(*FACES[5][:2]), (1, 3))):
        stops = [CORNER/2]+positions(wall.length, 1, 1)+[wall.length-CORNER/2]
        for i in bays:
            wall.panel((stops[i]+stops[i+1])/2, .6, 1.62, 3.3, warm("a88f68"), .09-REACH)
    # Low uplights wash the piers, as on the real tower.
    for x, y in ((-26.9, -4.5), (-16, -16), (7.5, -18.4), (26.9, -1), (-7.6, 18.4)):
        m.light(x, y, 2.5, 9, "ffdcae")


def build(m):
    volume(m, BASE, 0, C_RIM, C_ROOF)
    volume(m, MIDDLE, C_ROOF, B_RIM, B_ROOF)
    volume(m, TOP, B_ROOF, A_RIM, A_ROOF)
    for j, face in enumerate(FACES):
        facade(m, j, face)
    corners(m)
    penthouse(m)
    entrance(m)
    street(m)
