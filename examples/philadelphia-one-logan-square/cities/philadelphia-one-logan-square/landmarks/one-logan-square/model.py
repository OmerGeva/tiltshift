"""One Logan Square, 130 North 18th Street. The granite wedge on Cherry Street.

Measured from 2024 federal lidar. Z is zero at the mean sidewalk, 7.4 m NAVD88.
+X runs along Cherry Street toward 18th. The street is on the negative Y side.
"""
from math import hypot

from art import glass, metal, warm

FOOT = [(-43.97, -10.2), (48.52, -10.24), (51.23, -6.42), (19.88, 15.27), (-43.97, 15.27)]

PLACE = dict(name="One Logan Square", at=[-75.170307269, 39.956397612], angle=-9.09,
             group="building", view=[2, 0, 55, 17.75, 60, 238], detail=90,
             replace=[[list(p) for p in FOOT]],
             lot=dict(ground=[[-44.9, -11.1], [49, -11.14], [52.5, -6.2], [20.2, 16.2], [-44.9, 16.2]],
                      surface="plaza"))

GRANITE = "b7aca2"
POLISHED = "9a918b"                  # elevator core on Cherry Street
BASE = "beb4a9"
COPING = "cbc3b8"
JOINT = "978d85"
PAVER = "bdb6a8"
GRAVEL = "9c9484"
PANE = glass("35414e")
SHADOW = glass("20272f")
LAMP = warm("35414e")                # same tinted glass by day
LOBBY = warm("5a564f")
FRAME = metal("7f8488")
STEEL = metal("b4babd")
DARK = metal("33383c")

PITCH = 3.556
HEAD = 113.05                        # head of the 30th-floor windows
ROWS = 28
SOFFIT = 7.1
SLOTS = 15.0                         # foot of the recesses beside the core
ROOF, WALL_TOP = 114.45, 114.65
PENT, PENT_TOP = 121.55, 121.85
LOW_CORE = 69.3                      # the core narrows above the 17th floor
PIER = 1.1
PENTHOUSE = [(-43.97, -10.2), (32.7, -10.23), (35.8, -6.1), (17.5, 6.55), (-43.97, 6.55)]
WELL = [(-42, -8), (-29, -8), (-29, 5.9), (-42, 5.9)]


def inset(ring, d):
    """Offset a convex counterclockwise ring inward, by one or several depths."""
    lines = []
    depths = d if isinstance(d, tuple) else (d,)*len(ring)
    for (x, y), (u, v), d in zip(ring, ring[1:]+ring[:1], depths):
        n = hypot(u-x, v-y)
        a, b = -(v-y)/n, (u-x)/n
        lines.append((a, b, a*x+b*y+d))
    out = []
    for (a, b, c), (p, q, r) in zip(lines[-1:]+lines[:-1], lines):
        k = a*q-b*p
        out.append(((c*q-b*r)/k, (a*r-c*p)/k))
    return out


def notched(core_end):
    """The south wall has a slot at each end of the elevator core."""
    y = -10.21
    s = []
    for a, b in ((-11.95, -10.65), (core_end, core_end+1.35)):
        s += [(a, y), (a, y+1.15), (b, y+1.15), (b, y)]
    return [FOOT[0]] + s + FOOT[1:]


def parapet(m, ring, roof, top, holes=()):
    inner = inset(ring, .4)
    m.cap(ring, top, COPING, [inner[::-1]])
    m.sides(inner[::-1], roof, inner[::-1], top, GRANITE)
    m.cap(inner, roof, GRAVEL, [h[::-1] for h in holes])


def rail(m, path, z):
    for h in (.45, .85):
        for a, b in zip(path, path[1:]):
            m.wire((*a, z+h), (*b, z+h), .03, STEEL)
    for a, b in zip(path, path[1:]):
        n = max(1, round(hypot(b[0]-a[0], b[1]-a[1])/4.57))
        for i in range(n+1):
            p = [q+(r-q)*i/n for q, r in zip(a, b)]
            m.wire((*p, z), (*p, z+.85), .035, STEEL)


def strip(m, face, side, bay, a, b, row, h):
    """One bay of ribbon glazing, with the occupied rooms picked per pane."""
    z = HEAD-row*PITCH-h
    w = b-a
    face.panel((a+b)/2, z, w, h, PANE, .05)
    n = max(1, round(w/1.6))
    key = ((row+3)*7919 ^ (bay+5)*104729 ^ (side+2)*31337) * 2654435761 % 2**32 >> 16
    key %= 97
    if key < 17:
        size = min(n, 1+key % 3)
        start = (key*5+row) % (n-size+1)
        s = a+w*(start+size/2)/n
        face.panel(s, z+.06, w*size/n-.1, h-.12, LAMP, .085)
    if m.detail:
        for i in range(1, n):
            face.panel(a+w*i/n, z, .085, h, FRAME, .12)


def bays(length, piers, skip=()):
    """Glass between piers, leaving slivers of granite at the corners."""
    stops = [-PIER/2+.18] + list(piers) + [length+PIER/2-.18]
    return [(a+PIER/2, b-PIER/2) for a, b in zip(stops, stops[1:])]


def facades(m):
    south, tip, east, north, west = m.walls(FOOT)
    # Distances along each wall, from the measured pier lines.
    e = [4.63+9.144*i for i in range(4)]
    n = [3.38+9.144*i for i in range(7)]
    w = [1.98, 13.58, 23.28]
    if m.detail:
        # Slab joints follow the window mullions down the plain bands.
        for face, piers in ((east, e), (north, n)):
            for a, b in bays(face.length, piers):
                k = max(1, round((b-a)/1.6))
                for i in range(1, k):
                    face.panel(a+(b-a)*i/k, 15, .05, 99.6, JOINT, .025)
    for row in range(ROWS):
        z = HEAD-row*PITCH
        low = z < LOW_CORE
        for i, (a, b) in enumerate(bays(east.length, e)):
            strip(m, east, 1, i, a, b, row, 2.0)
        for i, (a, b) in enumerate(bays(north.length, n)):
            strip(m, north, 2, i, a, b, row, 2.0)
        for i, (a, b) in enumerate(bays(west.length, w)):
            strip(m, west, 3, i, a, b, row, 1.45)
        strip(m, tip, 4, 0, .12, tip.length-.12, row, 2.0)
        # West flank, then the east flank from the core slot to the tip.
        for i, (a, b) in enumerate([(.18, 5), (6.1, 14.15), (15.25, 23.3), (24.4, 31.6)]):
            strip(m, south, 5, i, a, b, row, 1.45)
        flank = [(63.5, 69.05)] if low else [(57.2, 59.9), (61, 69.05)]
        flank += [(70.15, 78.2), (79.3, 87.35), (88.45, 92.3)]
        for i, (a, b) in enumerate(flank):
            strip(m, south, 6, i, a, b, row, 1.45)


def shaft(m):
    low, high = notched(17.6), notched(11.3)
    m.prism(FOOT, SOFFIT, SLOTS, GRANITE, cap=False, bottom=True)
    m.prism(low, SLOTS, LOW_CORE, GRANITE)
    m.prism(high, LOW_CORE, WALL_TOP, GRANITE, cap=False)
    # Darker polished stone on the core, and dark glazing in the slots.
    y = -10.21
    for a, b, z, top in ((-10.65, 17.6, SLOTS, LOW_CORE), (-10.65, 11.3, LOW_CORE, PENT_TOP)):
        m.quad((a, y-.05, z), (b, y-.05, z), (b, y-.05, top), (a, y-.05, top), POLISHED)
    for a, b, z, top in ((-11.95, -10.65, SLOTS, 113.3), (17.6, 18.95, SLOTS, LOW_CORE),
                         (11.3, 12.65, LOW_CORE, 113.3)):
        m.quad((a+.1, y+1.1, z), (b-.1, y+1.1, z), (b-.1, y+1.1, top), (a+.1, y+1.1, top), SHADOW)
    facades(m)


def base(m):
    # The ground floor steps back behind a colonnade at the tip and northeast.
    south, tip, east, north, west = m.walls(FOOT)
    ring = inset(FOOT, (0, 3.1, 3.1, 0, 0))
    m.prism(ring, -.35, SOFFIT, BASE, cap=False)
    m.wall(ring[1], ring[2]).panel(2.1, .25, 3.4, 5.9, LOBBY, .06)
    lobby = m.wall(ring[2], ring[3])
    n = 9
    for i in range(n):
        q = lobby.length*(i+.5)/n
        lobby.panel(q, .25, lobby.length/n-.55, 5.9, LOBBY if i % 3 == 1 else SHADOW, .06)
        if m.detail:
            lobby.panel(q, 3.1, lobby.length/n-.55, .14, FRAME, .11)
            lobby.panel(q, .25, .1, 5.9, FRAME, .11)
    for q in (.75, 4.63, 13.77, 22.92, 32.06, east.length-.75):
        east.box(q, -.35, 1.5, 1.1, SOFFIT+.35, BASE, -.57, False)
    tip.box(.62, -.35, 1.1, 1.1, SOFFIT+.35, BASE, -.6, False)
    # Two rows of small windows sit in the plain granite above the street.
    for i, q in enumerate((3, 10.1, 19.2, 27.9, 66.3, 74.2, 83.3)):
        for j, z in enumerate((12.05, 8.45)):
            south.panel(q, z, 4.6, 1.4, LAMP if (i*3+j) % 7 == 2 else PANE, .06)
            if m.detail:
                for t in (-.77, .77):
                    south.panel(q+t, z, .09, 1.4, FRAME, .11)
    # Service doors to the west, tall glazing toward 18th Street.
    for q, w, h, paint in ((5, 5.2, 4.4, DARK), (12.4, 5.2, 4.4, DARK), (21, 3.4, 3.2, SHADOW),
                           (28, 3.4, 3.2, SHADOW), (66.5, 3.4, 5.6, SHADOW), (74.3, 3.4, 5.6, LOBBY),
                           (81.4, 3.4, 5.6, SHADOW)):
        south.panel(q, .1, w, h, paint, .06)
        if m.detail:
            for z in ((1.1, 2.1, 3.1) if paint is DARK else (h*.5,)):
                south.panel(q, z, w, .1, FRAME, .11)
            if paint is not DARK:
                south.panel(q, .1, .1, h, FRAME, .11)
    for i, q in enumerate((3.4, 7.8, 17.2, 21.8)):
        west.panel(q, 12.05, 3.6, 1.4, PANE, .06)
        west.panel(q, .3, 3.1, 4.1, LOBBY if i == 1 else SHADOW, .06)
    for i, c in enumerate((7.95, 17.1, 26.24, 35.4, 44.5, 53.6)):
        for t in (-2.05, 2.05):
            north.panel(c+t, .35, 3.2, 4.6, LOBBY if (i*2+(t > 0)) % 5 == 1 else SHADOW, .06)
            if m.detail:
                north.panel(c+t, .35, .1, 4.6, FRAME, .11)
                north.panel(c+t, 3.3, 3.2, .1, FRAME, .11)
    # Shallow reveals mark the change from the base to the office floors.
    for face in (south, tip, east, north, west):
        face.panel(face.length/2, 14.62, face.length, .13, "81786f", .03)
        if m.detail:
            face.panel(face.length/2, SOFFIT+.25, face.length, .1, "81786f", .03)
    for q in (9, 19, 29):
        m.light(*east.xy(q, -1.4), 5.5, 7, "ffd7a0")


def tower_roof(m):
    parapet(m, FOOT, ROOF, WALL_TOP)
    # Paved walks cross the gravel terrace on the north and east.
    for x in (-29.5, 9.5):
        m.box(x, 9.95, ROOF, 1.5, 6.75, .07, PAVER, bottom=False)
    a, b = inset(FOOT, .42), inset(FOOT, 1.9)
    m.prism([a[2], a[3], a[4], b[4], b[3], b[2]], ROOF, ROOF+.06, PAVER)
    # Penthouse, flush with the west wall and the core on Cherry Street.
    m.prism(PENTHOUSE, WALL_TOP-.02, PENT_TOP, GRANITE, cap=False)
    parapet(m, PENTHOUSE, PENT, PENT_TOP, [WELL])
    m.sides(WELL[::-1], ROOF+.02, WELL[::-1], PENT, POLISHED)
    m.cap(WELL, ROOF+.02, "77736b")
    m.prism([(27, -9.6), (32.2, -9.6), (34.9, -6.1), (22.9, 2.2), (24.1, -1.2)], PENT, PENT+.06, PAVER)
    # Three cooling-tower cells stand in the open well.
    for y in (-5.75, -1.75, 2.35):
        m.box(-36, y, ROOF+1.3, 5, 3.6, 5.65, STEEL, top=metal("c9ced0"))
        m.column(-36, y, 121.4, 1.55, .4, STEEL, 16 if m.detail else 8, cap=DARK)
        if m.detail:
            for i in range(3):
                m.box(-36, y, 121.83, 2.8, .32, .05, STEEL, i*1.0472, bottom=False)
            m.column(-36, y, 121.8, .3, .2, STEEL, 8)
            m.box(-32.6, y, 116.8, 1.4, .35, .35, STEEL)
    m.box(-31.9, -1.7, ROOF+1, .5, 11.6, .5, STEEL)
    # Rooftop plant and the window-washing rig.
    m.box(-11, -1, PENT, 1.4, 1.6, 1.4, STEEL)
    m.box(-4.2, -.6, PENT, 7, 5, .7, GRAVEL)
    m.box(-4.4, 1.55, PENT+.7, 7, .5, .9, DARK)
    if m.detail:
        for x in (-7.3, -1.1):
            m.beam((x, -2.9, PENT+.7), (x, 1.6, PENT+1.7), .09, STEEL, 4)
        m.box(-7.6, -3.1, PENT, 1, 1.7, 1.2, STEEL)
        m.box(-1.4, -3, PENT, 1.7, 1, 1.2, STEEL)
    m.box(1, -6.6, PENT, 1.8, 1, .85, STEEL)
    m.box(2.6, -4.2, PENT, 1.4, 3.6, .1, DARK)           # long light slot
    for x, y, w, d, h in ((5.5, -.5, 2, .9, .8), (7, -2.3, 2, .9, .75), (10, -1, 1.6, 2.8, 1.05)):
        m.box(x, y, PENT, w, d, h, STEEL)
    m.column(-21.8, -3.5, PENT, 1.55, .4, "766f66", 7, cap=DARK)
    # The small antenna frame on the terrace.
    for z in (1.1, 1.9, 2.8):
        m.wire((-19.4, 8.2, ROOF+z), (-18, 9, ROOF+z), .05, STEEL)
    m.wire((-18.7, 8.6, ROOF), (-18.7, 8.6, ROOF+3), .07, STEEL)
    ring = inset(FOOT, .25)
    rail(m, [(33.2, ring[1][1]), ring[1], ring[2], ring[3], ring[4], (-43.72, 6.8)], WALL_TOP)
    ring = inset(PENTHOUSE, .25)
    rail(m, [ring[4], ring[0], ring[1], ring[2]], PENT_TOP)


def build(m):
    base(m)
    shaft(m)
    tower_roof(m)
