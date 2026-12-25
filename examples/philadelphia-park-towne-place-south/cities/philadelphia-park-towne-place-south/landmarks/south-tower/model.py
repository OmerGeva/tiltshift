"""Park Towne Place South, a 1950s apartment slab off the Benjamin Franklin Parkway.

+X runs along the slab toward the courtyard entrance (northeast), +Y faces the
river. Heights start at the courtyard grade, 7.65 m in the survey.
"""
from art import brick, glass, metal, rectangle, warm, washed

HALF, DEEP = 30.95, 10.37            # half length and half depth of the slab
ROOF, HOUSE = 48.98, 54.78           # main roof and penthouse roof
FLOORS, PITCH, TOP = 18, 2.63, 48.25  # top is the highest balcony canopy

PLACE = dict(name="Park Towne Place South", at=[-75.1778366, 39.9605796],
             group="attraction", angle=53.5, view=[0, 0, 25, 18.45, 58, -72], detail=60,
             replace=[[-HALF, -DEEP, HALF, DEEP], [HALF, -2.95, HALF+7.9, 2.95]],
             lot=dict(ground=[[-31.5, -10.9], [31.5, -10.9], [31.5, -3.3], [39.1, -3.3],
                              [39.1, 3.3], [31.5, 3.3], [31.5, 10.9], [-31.5, 10.9]],
                      surface="plaza"))

TAN = brick("cdbb97")
HOUSE_TAN = brick("bba98a")
MEMBRANE = "c3c6c4"
ALUMINUM = metal("d3d8d8")
CONCRETE = "d5d1c5"
SOFFIT = "a29f97"
PANE = glass("5b7f88")
DEEP_PANE = glass("40606b")
RAIL_GLASS = glass("7e9da6")
DARK = metal("4b4d4c")
LAMPS = [warm(c) for c in ("8b9793", "9a9c91", "7f9092")]

STACKS = ((-23.2, -16.9), (19.3, 25.65))   # surveyed balcony bays along X
MODULES = 40
EDGE = .7                                  # brick return at each end of a window band
SILL, HEAD = .92, 2.4


def level(k):
    """Top of the slab above floor k. Level zero is the first floor."""
    return TOP-PITCH*(FLOORS-k)


def occupied(side, k):
    """Lit window runs as (first module, count, lamp). Stable at both scales."""
    runs, i = [], (side*5+k*7) % 6
    while i < MODULES-1:
        seed = (i*37+k*101+side*59+i*k*13) % 97
        if seed < 27:
            n = 1+seed % 3
            runs.append((i, min(n, MODULES-i), LAMPS[seed % 3]))
            i += n
        i += 2+seed % 4
    return runs


def long_face(m, face, side):
    step = (face.length-2*EDGE)/MODULES
    for k in range(1, FLOORS+1):
        z, h = level(k-1)+SILL, HEAD-SILL
        i = 0
        for first, n, lamp in occupied(side, k)+[(MODULES, 0, None)]:
            if first > i:
                face.panel(EDGE+step*(i+first)/2, z, step*(first-i), h, PANE, .05)
            if n:
                face.panel(EDGE+step*(first+n/2), z, step*n, h, lamp, .05)
            i = first+n
        # Bright aluminum line under each ribbon.
        face.panel(face.length/2, z-.17, face.length-2*EDGE+.1, .17, ALUMINUM, .06)
        if m.detail:
            face.panel(face.length/2, z+h, face.length-2*EDGE+.1, .08, ALUMINUM, .06)
            for j in range(MODULES+1):
                face.panel(EDGE+step*j, z, .17 if j % 2 == 0 else .09, h, ALUMINUM, .085)
    for a, b in STACKS:
        s = face.length/2+(a+b)/2*(1 if side == 0 else -1)
        balconies(m, face, s, b-a)


def balconies(m, face, s, w):
    """Two open balconies under a canopy, then two plain floors, four times over."""
    reach = 1.55
    for top in (18, 14, 10, 6):
        face.box(s, level(top)-.2, w, reach, .2, CONCRETE, reach/2)
        for k in (top-1, top-2):
            z = level(k)
            face.box(s, z-.2, w, reach, .2, CONCRETE, reach/2)
            # Solid end cheeks and a glazed front.
            for e in (-1, 1):
                face.box(s+e*(w/2-.06), z, .12, reach, 1.02, CONCRETE, reach/2)
            face.box(s, z, w-.24, .07, .95, RAIL_GLASS, reach-.06)
            if m.detail:
                face.box(s, z+.95, w-.24, .1, .07, ALUMINUM, reach-.06)
                for t in (-.25, 0, .25):
                    face.panel(s+t*w, z, .06, .95, ALUMINUM, reach+.005)
                # The recess is glazed down to the balcony floor.
                face.panel(s, z+.02, w-.3, SILL-.2, DEEP_PANE, .07)


def end_face(m, face, side, columns):
    for j, t in enumerate(columns):
        for k in range(1, FLOORS+1):
            if side == 0 and k == 1:
                continue
            z = level(k-1)+SILL
            on = (j*29+k*41+side*17+j*k*7) % 11 < 2
            if m.detail:
                face.panel(face.length*t, z-.1, 2.36, HEAD-SILL+.18, ALUMINUM, .04)
            face.panel(face.length*t, z, 2.16, HEAD-SILL, LAMPS[(j+k) % 3] if on else PANE, .075)
            if m.detail:
                face.panel(face.length*t, z, .09, HEAD-SILL, ALUMINUM, .1)


def entrance(m, face):
    """Glazed lobby and the long flat canopy toward the courtyard drive."""
    s = face.length/2
    face.panel(s, .1, 8.4, 2.75, DEEP_PANE, .06)
    face.panel(s, .1, 2.4, 2.4, LAMPS[1], .09)
    m.box(HALF+3.95, 0, 2.95, 7.9, 5.9, .35, CONCRETE, top=MEMBRANE)
    for y in (-2.45, 2.45):
        m.box(HALF+7.2, y, 0, .3, .3, 2.95, ALUMINUM, top=False, bottom=False)
        if m.detail:
            m.box(HALF+3.6, y, 0, .3, .3, 2.95, ALUMINUM, top=False, bottom=False)
    if m.detail:
        for t in (-4.2, -2.6, -1.2, 0, 1.2, 2.6, 4.2):
            face.panel(s+t, .1, .1, 2.75, ALUMINUM, .11)
        face.panel(s, 2.85, 8.5, .12, ALUMINUM, .11)
    m.light(HALF+4, 0, 2.6, 7, "ffd9a0")


def penthouse(m):
    """Brick house over the lifts, with two open wells for cooling plant."""
    west, east, y = -14.1, 17.7, 3.98
    outer = [(west, -y), (east, -y), (east, y), (west, y)]
    wells = [(-7.2, -3.7, 2.35), (.55, 1.95, 2.2)]
    m.sides(outer, ROOF, outer, HOUSE, HOUSE_TAN)
    holes = [[(a, -d), (a, d), (b, d), (b, -d)] for a, b, d in wells]
    m.cap(outer, HOUSE, MEMBRANE, holes)
    for hole, (a, b, d) in zip(holes, wells):
        m.sides(hole, 50.05, hole, HOUSE, HOUSE_TAN)
        m.cap(hole[::-1], 50.05, SOFFIT)
    # Louvred openings beside the wells, seen as dark slots from the ground.
    for face in (m.wall((west, -y), (east, -y)), m.wall((east, y), (west, y))):
        for x in (-5.45, 1.25):
            s = x-west if face.cs > 0 else east-x
            face.panel(s, ROOF+.45, 1.35, 4.9, DARK, .05)
            if m.detail:
                for i in range(6):
                    face.panel(s, ROOF+.8+i*.75, 1.35, .1, HOUSE_TAN, .08)
        if m.detail:
            for x in (-10.4, 7, 12.4):
                s = x-west if face.cs > 0 else east-x
                face.panel(s, ROOF+.1, .07, 5.6, SOFFIT, .035)
    # Cooling fan in the large well. Its ring stays below the roof edge.
    m.box(-5.45, 0, 50.05, 3, 3.6, 2.9, ALUMINUM, bottom=False)
    m.column(-5.45, 0, 52.95, 1.3, 1, "e1e3e0", 16 if m.detail else 8, cap=DARK)
    # Small vents and boxes on the penthouse roof.
    for x, v, w, d, h in ((-10.2, -1.5, 1.7, 1.3, 1.05), (6.1, -.9, .9, .9, .95),
                          (9.2, -.5, 1.4, 1, 1), (12.6, .7, 1, 1, .95)):
        m.box(x, v, HOUSE, w, d, h, SOFFIT, top=DARK, bottom=False)
    if m.detail:
        for a, b in zip(outer, outer[1:]+outer[:1]):
            m.beam((*a, HOUSE), (*b, HOUSE), .09, ALUMINUM, 4)


def build(m):
    body = rectangle(0, 0, 2*HALF, 2*DEEP)
    m.prism(body, -.4, ROOF, TAN, cap=MEMBRANE)
    south, east, north, west = m.walls(body)
    for face in (south, east, north, west):
        # Bright metal coping seen in photos as a thin pale roof line.
        face.box(face.length/2, ROOF-.22, face.length+.12, .3, .34, ALUMINUM, -.09)
    long_face(m, south, 0)
    long_face(m, north, 1)
    end_face(m, east, 0, (.4, .6))
    end_face(m, west, 1, (.3, .52, .74))
    entrance(m, east)
    penthouse(m)
