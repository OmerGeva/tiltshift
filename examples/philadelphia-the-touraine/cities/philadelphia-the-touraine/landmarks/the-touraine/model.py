"""The Touraine, 1520 Spruce Street. The street is on the negative Y side."""

from art import ashlar, brick, glass, metal, pavers, rectangle, standing_seam, warm

PLACE = dict(
    name="The Touraine",
    at=[-75.16768059, 39.94693699],
    angle=171,
    view=[0, -14, 24, 18.55, 56, 187],
    detail=60,
    replace=[[
        [-17.25, -36.4], [17.25, -36.4], [17.25, -26.2], [14.75, -26.2], [14.75, -20.95], [6.3, -20.95],
        [6.3, 20.6], [8.85, 20.6], [8.85, 36.7], [-17.25, 36.7], [-17.25, 24.8], [-13.4, 20.6],
        [-11.75, 20.6], [-11.75, -20.9], [-13.8, -20.9], [-15.65, -23.2], [-17.25, -26.2],
    ]],
    lot=dict(
        ground=[[-17.8, -37.4], [17.6, -37.4], [17.6, -20.6], [9.3, -20.6], [9.3, 37.5], [-17.8, 37.5]],
        surface="plaza",
    ),
)

STONE = ashlar("cdc1aa")
PALE = ashlar("ddd2bd")
SHADE = ashlar("ab9f8a")
BUFF = brick("b8a88f")
COPING = "8f7263"
ROOF = "53534f"
IRON = metal("323a42")
GLASS = glass("3b4854")
LIT = warm("8f8a78")
STEEL = metal("b3b7b8")

FRONT, CENTRE, ROOFTOP = -36.3, -35.6, 48.4
EAST, WEST = -17.25, 17.25
FLOORS = [2.6, 6.5, 9.9, 13.3, 16.7, 20.1, 23.5, 26.9, 30.3, 33.7, 37.1, 40.5, 43.8]
# Anticlockwise plan. The first five edges are the limestone street front.
PLAN = [
    (EAST, FRONT), (-6.7, FRONT), (-6.7, CENTRE), (6.7, CENTRE), (6.7, FRONT),
    (WEST, FRONT), (WEST, -26.2), (14.75, -26.2), (14.75, -20.95), (5.55, -20.95),
    (5.55, -9.5), (6.3, -9.5), (6.3, 10), (5.55, 10), (5.55, 20.6), (8.85, 20.6),
    (8.85, 36.6), (-17.25, 36.6), (-17.25, 24.8), (-15.65, 24.8), (-15.65, 23.4),
    (-13.4, 20.6), (-11.1, 20.6), (-11.1, 10), (-11.75, 10), (-11.75, -9.5),
    (-11.1, -9.5), (-11.1, -20.9), (-13.8, -20.9), (-15.65, -23.2), (-15.65, -26.2),
    (EAST, -26.2),
]


def occupied(face, floor, bay):
    return (face * 37 + floor * 23 + bay * 41 + floor * bay * 7) % 19 < 4


def opening(m, wall, s, z, w, h, key, style="plain"):
    """One room window. The pane is identical at both detail levels."""
    wall.panel(s, z - h / 2, w, h, LIT if occupied(*key) else GLASS, 0.05)
    if not m.detail:
        return
    if style == "plain":
        wall.panel(s, z - 0.05, w, 0.1, PALE, 0.075)
        wall.panel(s, z - h / 2 - 0.2, w + 0.3, 0.2, PALE, 0.075)
        wall.panel(s, z + h / 2, w + 0.3, 0.24, PALE, 0.075)
        return
    wall.box(s, z - h / 2 - 0.2, w + 0.4, 0.34, 0.2, PALE, 0.1)
    for t in (-0.27, 0.27):
        wall.panel(s + t * w, z - h / 2, 0.13, h, IRON, 0.08)
    wall.panel(s, z + h * 0.2, w, 0.12, IRON, 0.085)


def band(m, z, h, out, tint, top=None):
    """A moulding that follows the two pavilions and the recessed centre."""
    side = out if z > 30 else 0
    for sign in (-1, 1):
        inner, outer = 6.7 - out, WEST + side
        m.box(sign * (inner + outer) / 2, (FRONT - out + CENTRE) / 2, z,
              outer - inner, CENTRE - FRONT + out, h, tint, top=top)
    m.box(0, CENTRE - out / 2 + 0.05, z, 13.4 - 2 * out, out + 0.1, h, tint, top=top)


def body(m):
    count = len(PLAN)
    for i, (a, b) in enumerate(zip(PLAN, PLAN[1:] + PLAN[:1])):
        z = 5.1 if i == 2 else 0
        m.quad((*a, z), (*b, z), (*b, ROOFTOP), (*a, ROOFTOP), STONE if i < 5 else BUFF)
        wall = m.wall(a, b)
        high = i < 5
        if not high:
            thick = 0.36
            wall.box(wall.length / 2, ROOFTOP, wall.length, thick, 0.78, BUFF, -thick / 2, COPING)
        if i in (5, count - 1):
            # Stone turns the corner before the party walls change to brick.
            s = 1.2 if i == 5 else wall.length - 0.8
            wall.panel(s, 0, 2.4 if i == 5 else 1.6, ROOFTOP, STONE, 0.02)
    m.cap(PLAN, ROOFTOP, ROOF)


def side_windows(m):
    for i, (a, b) in enumerate(zip(PLAN, PLAN[1:] + PLAN[:1])):
        wall = m.wall(a, b)
        # West party wall is blank. Short returns have no openings.
        if i < 6 or wall.length < 2.4:
            continue
        n = max(1, round(wall.length / 3.15))
        for floor, z in enumerate(FLOORS):
            if i in (8, 9) and z < 8:  # behind the neighboring one-storey hall
                continue
            if i in (29, 30, 31) and z < 19:  # against the attached eastern row
                continue
            for bay in range(n):
                s = wall.length * (bay + 0.5) / n
                opening(m, wall, s, z, 1.75 if i == 16 and bay in (1, 6) else 1.2, 1.85, (i, floor, bay))
    # Pale mouldings on the lane elevation.
    rear = m.wall(PLAN[16], PLAN[17])
    for z, h, out in ((0, 0.9, 0.16), (11.3, 0.55, 0.22), (45.6, 0.45, 0.3), (47.3, 1.0, 0.6)):
        rear.box(rear.length / 2, z, rear.length + (out if z > 30 else 0), out, h, PALE, out / 2)


def front_windows(m):
    for side, start in ((0, EAST), (1, 6.7)):
        wall = m.wall((start, FRONT), (start + 10.55, FRONT))
        for floor, z in enumerate(FLOORS):
            for bay, s in enumerate((3.25, 7.3)):
                h = 3.05 if floor == 0 else 2.15
                opening(m, wall, s, z, 2.1, h, (50 + side, floor, bay), "front")
        for s in (0.65, 5.28, 9.9):  # giant pilasters above the bracketed cornice
            wall.box(s, 39.5, 0.95, 0.2, 6.3, PALE, 0.1)
        for s in (1.1, 5.28, 9.45):
            for t in (-0.36, 0.36) if m.detail else (0,):
                wall.box(s + t, 36.8, 0.4 if m.detail else 1.12, 0.55, 2.1, PALE, 0.27)
    wall = m.wall((-6.7, CENTRE), (6.7, CENTRE))
    for floor, z in enumerate(FLOORS[1:], 1):
        for bay, s in enumerate((0.95, 12.45)):
            opening(m, wall, s, z, 0.65, 1.65, (60, floor, bay))
        for bay, s in enumerate((3.95, 9.45)):
            key = (61, floor, bay)
            if floor == 1:
                wall.arch(s, 5.75, 4.5, 2.27, PALE, 0.045, 12)
                wall.arch(s, 5.8, 3.9, 1.96, LIT if occupied(*key) else GLASS, 0.075, 12)
                wall.box(s, 7.72, 0.62, 0.3, 0.95, PALE, 0.15)
                if m.detail:
                    for t in (-1.05, 0, 1.05):
                        wall.panel(s + t, 5.8, 0.12, 1.68 if t else 1.93, IRON, 0.1)
                    wall.panel(s, 6.75, 3.4, 0.09, IRON, 0.1)
            elif floor < 11:
                opening(m, wall, s, z, 3.55, 2.35, key, "front")
                if floor > 3 and floor < 10:  # shallow iron balconettes
                    wall.box(s, z - 1.4, 3.85, 0.62, 0.13, SHADE, 0.31)
                    wall.panel(s, z - 0.55, 3.75, 0.09, IRON, 0.6)
                    if m.detail:
                        for t in range(9):
                            wall.panel(s - 1.8 + t * 0.45, z - 1.28, 0.055, 0.75, IRON, 0.6)
            else:
                opening(m, wall, s, z, 2.05, 2.1, key, "front")
    # Paired consoles carry the belt and the upper cornice.
    for s, gap, w in ((1.72, 0.21, 0.3), (6.7, 0.42, 0.45), (11.68, 0.21, 0.3)):
        for t in (-gap, gap) if m.detail else (0,):
            for z, h in ((10.0, 1.25), (36.8, 2.1)):
                wall.box(s + t, z, w if m.detail else 2 * gap + w, 0.5, h, PALE, 0.25)
    for s in (1.85, 5.95, 7.45, 11.55):
        wall.box(s, 39.5, 0.8, 0.2, 6.3, PALE, 0.1)
    for s in (3.95, 9.45):  # ornate upper windows, simplified hood and balcony
        wall.box(s, 45.05, 3.0, 0.62, 0.42, PALE, 0.31)
        wall.box(s, 41.75, 2.7, 0.62, 0.62, PALE, 0.31)


def mouldings(m):
    for side in (-1, 1):  # granite plinth
        m.box(side * 11.975, FRONT - 0.09, 0, 10.55, 0.18, 0.85, SHADE)
    band(m, 11.35, 0.85, 0.24, PALE)
    band(m, 12.2, 0.22, 0.42, PALE)
    band(m, 35.25, 0.24, 0.2, PALE)
    band(m, 38.9, 0.28, 0.62, PALE)
    band(m, 39.18, 0.3, 0.82, PALE)
    band(m, 45.85, 0.75, 0.22, PALE)
    band(m, 47.4, 0.55, 0.62, PALE)
    band(m, 47.95, 1.25, 0.8, PALE)
    # Parapet crest behind the projecting cornice.
    for x, w, y in ((-11.975, 10.55, FRONT), (0, 13.4, CENTRE), (11.975, 10.55, FRONT)):
        m.box(x, y + 0.25, ROOFTOP, w, 0.5, 1.5, PALE)
    if not m.detail:
        return
    spans = [(EAST, -6.7, FRONT), (-6.7, 6.7, CENTRE), (6.7, WEST, FRONT)]
    for a, b, y in spans:
        wall = m.wall((a, y), (b, y))
        n = round((b - a) / 0.88)
        for k in range(n):  # modillions
            wall.box((b - a) * (k + 0.5) / n, 46.85, 0.36, 0.5, 0.55, PALE, 0.25)
        k = round((b - a) / 1.05)
        for j in range(k):  # abstract raised lattice, not a copy of the ornament
            wall.panel((b - a) * (j + 0.5) / k, 11.55, 0.62, 0.45, SHADE, 0.26)


def entrance(m):
    """Open carriage court behind three piers, under a hung iron canopy."""
    back, top = -29.6, 5.1
    m.quad((-6.7, back, 0), (6.7, back, 0), (6.7, back, top), (-6.7, back, top), STONE)
    m.quad((-6.7, CENTRE, 0), (-6.7, back, 0), (-6.7, back, top), (-6.7, CENTRE, top), STONE)
    m.quad((6.7, back, 0), (6.7, CENTRE, 0), (6.7, CENTRE, top), (6.7, back, top), STONE)
    m.quad((-6.7, back, top), (6.7, back, top), (6.7, CENTRE, top), (-6.7, CENTRE, top), SHADE)
    m.box(0, -32.6, 0, 13.4, 6, 0.06, pavers("8c7467"))
    for x, w in ((-4.75, 1.15), (0, 1.55), (4.75, 1.15)):
        m.box(x, CENTRE + 0.6, 0, w, 1.2, top, STONE)
        m.box(x, CENTRE + 0.6, 0, w + 0.3, 1.5, 1.05, SHADE)
    wall = m.wall((-6.7, back), (6.7, back))
    for k, s in enumerate((1.6, 3.7, 6.7, 9.7, 11.8)):
        wall.panel(s, 0.1 if k in (0, 2, 4) else 1.0, 1.35, 3.6 if k in (0, 2, 4) else 2.7,
                   LIT if k in (1, 2, 4) else GLASS, 0.06)
        if m.detail:
            wall.panel(s, 0.1, 0.09, 3.6, IRON, 0.09)
            wall.panel(s, 2.7, 1.35, 0.1, IRON, 0.09)
    m.box(0, CENTRE - 0.95, 4.75, 13.3, 2.1, 0.3, IRON)
    m.box(0, CENTRE - 1.98, 4.4, 13.3, 0.08, 0.36, IRON)
    if m.detail:
        for k in range(25):
            m.box(-6.4 + k * 0.533, CENTRE - 1.98, 4.18, 0.2, 0.08, 0.22, IRON)
        for x in (-4.75, 0, 4.75):
            m.wire((x, CENTRE - 1.8, 5.05), (x, CENTRE - 0.05, 6.35), 0.045, IRON)
        m.column(0, CENTRE - 1.45, 3.2, 0.2, 0.75, warm("d9b67c"), 6)
    m.light(-2.4, -32.8, 3.7, 5.2, "ffc783")
    m.light(2.4, -32.8, 3.7, 5.2, "ffc783")


def rooftop(m):
    # Hall over the northern end of the wing.
    m.box(-5.55, -15.8, ROOFTOP, 11.0, 14.6, 3.35, BUFF, top=ROOF, bottom=False)
    ring = rectangle(-5.55, -15.8, 11.0, 14.6)
    for wall in m.walls(ring):
        wall.box(wall.length / 2, ROOFTOP + 3.35, wall.length, 0.36, 0.25, COPING, -0.18)
    # Mechanical room, chimney and fan units above Spruce Street.
    m.box(-3.0, -29.2, ROOFTOP, 8, 3.5, 3.1, STEEL, top=standing_seam("aeb0b2"), bottom=False)
    m.box(0.8, -32.2, ROOFTOP, 1.7, 1.3, 3.7, BUFF, top=COPING, bottom=False)
    m.box(-9.4, -29.2, ROOFTOP + 0.35, 4.2, 2.3, 1.35, STEEL)
    for x in (-10.4, -8.4):
        m.column(x, -29.2, ROOFTOP + 1.7, 0.75, 0.12, IRON, 10)
    # Cooling tower with four dark fan bays.
    m.box(-2.7, 0, ROOFTOP, 6.4, 4.2, 4.4, metal("8f9ba5"), bottom=False, top=False)
    m.prism(rectangle(-2.7, 0, 6.9, 5.2), ROOFTOP + 4.4, ROOFTOP + 6.4, metal("9ba7b1"),
            roof=rectangle(-2.7, 0, 5.8, 3.7))
    for x in (-4.0, -1.4):
        for y in (-0.8, 0.8):
            m.box(x, y, ROOFTOP + 6.4, 2.35, 1.35, 0.06, "24282b", bottom=False)
    m.column(-0.6, -6.3, ROOFTOP, 0.95, 1.9, STEEL, 10)
    # Stair and lift blocks, then the raised rooms at the lane end.
    white = "deded8"
    for x, y, w, d, h in (
        (-2.4, 15.6, 9.0, 7.6, 3.6),
        (-0.6, 21.8, 12.8, 7.2, 3.75),
        (-5.1, 27.0, 13.8, 7.6, 4.5),
        (-2.2, 32.9, 8.2, 4.2, 4.4),
        (4.9, 28.6, 6.0, 3.4, 2.7),
    ):
        m.box(x, y, ROOFTOP, w, d, h, white if y < 24 else "b9b3a7",
              top="686864" if y < 24 else "9c9382", bottom=False)
        if y < 24:
            for wall in m.walls(rectangle(x, y, w, d)):
                wall.box(wall.length / 2, ROOFTOP + h, wall.length, 0.32, 0.2, white, -0.16)
    m.box(-5.4, 21.2, ROOFTOP + 3.75, 2.2, 1.9, 1.8, STEEL, bottom=False)
    m.column(-2.1, 34.0, ROOFTOP, 0.55, 9.6, STEEL, 10)
    glazing = m.wall((1.9, 35.02), (-6.3, 35.02))
    for k in range(4):
        glazing.panel(1.1 + k * 2.0, ROOFTOP + 0.4, 1.7, 2.7, LIT if k == 2 else GLASS, 0.05)
    vents = [(10.2, -31.3), (4.9, -22.6), (2.4, -18.7), (2.7, -16.8), (3.2, -12.3),
             (-3.6, -7.2), (-5.7, -6.9), (3.8, 1.6), (2.2, 1.7), (-6.4, 3.0), (-8.0, 3.1),
             (3.8, 10.2), (-8.1, 10.6), (-10.6, -32.6), (-4.7, -33.0)]
    for x, y in vents:
        if m.detail:
            m.column(x, y, ROOFTOP, 0.28, 0.65, STEEL, 6, cap=False)
        m.column(x, y, ROOFTOP + 0.65, 0.45, 0.3, STEEL, 8 if m.detail else 6)
    if m.detail:
        path = pavers("aaa69c")
        for x, y, w, d in ((3.0, 1.6, 0.9, 19), (-8.9, 2.4, 1.0, 17), (-2.9, -7.6, 11, 0.8),
                           (-2.9, 4.3, 11, 0.7)):
            m.box(x, y, ROOFTOP + 0.01, w, d, 0.05, path, bottom=False)
        pipe = metal("4d5355")
        m.rail([(-6.1, -1.2, 51.2), (-7.2, -1.2, 51.2), (-7.2, -4.4, 51.2),
                (-3.8, -4.4, 51.2), (-3.8, -4.4, 48.5)], 0.13, pipe, 5)
        for x in (6.5, -14.5):  # window-cleaning davits seen in the overhead photo
            m.beam((x, -29.5, 48.5), (x + 1.6, -34.4, 51.2), 0.1, STEEL, 4)


def build(m):
    body(m)
    side_windows(m)
    front_windows(m)
    mouldings(m)
    entrance(m)
    rooftop(m)
