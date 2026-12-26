"""IKEA Alexandra, Singapore. Alexandra Road is on the negative Y side.

The street bearing and frontage line come from the neighboring survey
footprint. Plan size and heights are estimates, listed in source.json.
Every sign is left blank.
"""

from art import curved_glass, glass, leaf, warm

PLACE = dict(
    name="IKEA Alexandra",
    at=[103.8059957, 1.2880784],
    angle=-130.7,
    group="attraction",
    view=[3, -12, 10, 18.85, 60, 98],
    detail=60,
    replace=[
        [(-44, -38), (43, -38), (43, -12), (47, -12), (47, 42), (-44, 42)],
    ],
    lot=dict(
        ground=[-47, -53, 50, 45],
        surface="plaza",
        driveway=dict(path=[[-8, -45], [-8, -53]], width=8, color="8f9496"),
    ),
)

FRONT = -38
BLUE = "164a9e"
RIB = "103c86"
YELLOW = "f6bd16"
SEAM = "d19a0b"
PANEL = "c3c8ca"
JOINT = "9da5a9"
LOUVER = "7f888c"
FRAME = "737b80"
DARK = glass("26333d")
ROOF = "a9adac"
DRIVE = "8f9496"
CONCRETE = "d0cec7"

SOFFIT, FASCIA, BASE, TOP, TOWER = 10.4, 14.6, 21.0, 32.0, 34.0


def parapet(m, ring, z, tint, deck):
    """A solid block with a low rim, so the roof reads as a tray."""
    m.prism(ring, z[0], z[1], tint, cap=False)
    cx = sum(p[0] for p in ring) / len(ring)
    cy = sum(p[1] for p in ring) / len(ring)
    inner = [(x + (0.45 if x < cx else -0.45), y + (0.45 if y < cy else -0.45)) for x, y in ring]
    m.cap(ring, z[1], tint, holes=[inner[::-1]])
    m.sides(inner[::-1], z[1] - 0.9, inner[::-1], z[1], tint)
    m.cap(inner, z[1] - 0.9, deck)


def ribs(m, a, b, z, top, tint, pitch, width=0.13):
    wall = m.wall(a, b)
    n = max(1, round(wall.length / pitch))
    for i in range(1, n):
        wall.panel(wall.length * i / n, z, width, top - z, tint, 0.04)


def courses(m, a, b, levels, tint, height=0.1):
    wall = m.wall(a, b)
    for z in levels:
        wall.panel(wall.length / 2, z, wall.length, height, tint, 0.045)


def base(m):
    # Ground storeys, notched behind the entrance portal.
    m.prism(
        [
            (-44, FRONT), (8, FRONT), (8, -29), (39, -29), (39, FRONT), (43, FRONT),
            (43, -12), (47, -12), (47, 42), (-44, 42),
        ],
        0, SOFFIT, BLUE, cap=False,
    )
    m.quad((8, -29, SOFFIT), (39, -29, SOFFIT), (39, FRONT, SOFFIT), (8, FRONT, SOFFIT), "e8e4d8")
    # The rim follows the stepped southwest side.
    outer = [(-44, FRONT), (43, FRONT), (43, -12), (47, -12), (47, 42), (-44, 42)]
    inner = [(-43.5, -37.5), (42.5, -37.5), (42.5, -11.5), (46.5, -11.5), (46.5, 41.5), (-43.5, 41.5)]
    m.prism(outer, SOFFIT, BASE, BLUE, cap=False)
    m.cap(outer, BASE, BLUE, holes=[inner[::-1]])
    m.sides(inner[::-1], BASE - 0.8, inner[::-1], BASE, BLUE)
    m.cap(inner, BASE - 0.8, ROOF)
    if m.detail:
        ribs(m, (-44, FRONT), (-3, FRONT), 0.9, BASE, RIB, 1.05)
        ribs(m, (-3, FRONT), (43, FRONT), FASCIA, BASE, RIB, 1.05)
        ribs(m, (43, FRONT), (43, -12), FASCIA, BASE, RIB, 1.05)
        ribs(m, (47, -12), (47, 42), 0.9, BASE, RIB, 1.5)
        ribs(m, (47, 42), (-44, 42), 0.9, BASE, RIB, 1.9)
        ribs(m, (-44, 42), (-44, FRONT), 0.9, BASE, RIB, 1.9)
    # Pale plinth.
    for a, b in [((-44, FRONT), (-3, FRONT)), ((47, -12), (47, 42)), ((47, 42), (-44, 42)), ((-44, 42), (-44, FRONT))]:
        w = m.wall(a, b)
        w.panel(w.length / 2, 0, w.length, 0.9, CONCRETE, 0.06)
    # Louvres beside the front corner.
    side = m.wall((43, FRONT), (43, -12))
    side.panel(19.5, 16.1, 9.6, 3.1, LOUVER, 0.09)
    if m.detail:
        for i in range(6):
            side.panel(19.5, 16.35 + i * 0.48, 9.3, 0.14, "566167", 0.12)


def upper(m):
    # Pale metal warehouse volume, set back from the blue parapet.
    parapet(m, [(-34, -34), (28, -34), (28, 38), (-34, 38)], (BASE - 0.8, TOP), PANEL, ROOF)
    parapet(m, [(28, -21), (41, -21), (41, -4), (28, -4)], (BASE - 0.8, TOWER), PANEL, ROOF)
    parapet(m, [(28, -4), (37, -4), (37, 38), (28, 38)], (BASE - 0.8, TOP - 1.0), PANEL, ROOF)
    rows = (23.7, 26.5, 29.3)
    faces = [
        ((-34, -34), (28, -34), TOP), ((28, -34), (28, -21), TOP),
        ((28, -21), (41, -21), TOWER), ((41, -21), (41, -4), TOWER),
        ((37, -4), (37, 38), TOP - 1), ((37, 38), (28, 38), TOP - 1),
        ((28, 38), (-34, 38), TOP), ((-34, 38), (-34, -34), TOP),
    ]
    for a, b, top in faces:
        if m.detail:
            ribs(m, a, b, BASE, top, JOINT, 2.1, 0.09)
        courses(m, a, b, rows + ((32.0,) if top == TOWER else ()), JOINT, 0.1 if m.detail else 0.14)
    # Paired bands of ventilation louvres on the southwest side.
    for a, b, spots in [
        ((28, -34), (28, -21), [(6.3, 9.8)]),
        ((37, -4), (37, 38), [(4.5, 4.2), (15, 4.2), (25.5, 4.2), (36, 4.2)]),
    ]:
        w = m.wall(a, b)
        for s, width in spots:
            for z in (22.2, 27.4):
                w.panel(s, z, width, 2.2, LOUVER, 0.09)
                if m.detail:
                    for i in range(4):
                        w.panel(s, z + 0.25 + i * 0.52, width - 0.25, 0.14, "59636a", 0.12)
    # Slim antennas along the road parapet.
    for x, h in ((-29, 2.4), (-15, 2.5), (-2, 2.6), (13, 2.7), (26.5, 3.4)):
        m.beam((x, -33.2, TOP - 0.9), (x, -33.2, TOP + h), 0.13, "8b9296", 4)
        m.box(x, -33.2, TOP + h - 1.5, 0.42, 0.3, 1.4, "e0e2e1")
    # Restrained rooftop plant. Its layout is an estimate.
    for x, y, w, d, h in ((-20, 12, 9, 5, 1.9), (-6, 12, 9, 5, 1.9), (10, 12, 9, 5, 1.9), (-13, 27, 14, 4, 1.5)):
        m.box(x, y, TOP - 0.9, w, d, h, "8f979a", top="b8bdbd", bottom=False)
        if m.detail:
            for dx in (-w / 4, w / 4):
                m.column(x + dx, y, TOP - 0.9 + h, 1.25, 0.35, "6d777c", 10, cap="4c565c")


def portal(m):
    # Yellow band wrapping the corner above the recessed entrance.
    band = [(-3, -39.4), (44.4, -39.4), (44.4, -25), (43, -25), (43, FRONT), (-3, FRONT)]
    m.prism(band, SOFFIT, FASCIA, YELLOW, bottom=True)
    # Battered yellow walls to either side.
    m.prism([(-1.6, -39.4), (8, -39.4), (8, FRONT), (-1.6, FRONT)], 0, SOFFIT, YELLOW, cap=False,
            roof=[(-3, -39.4), (8, -39.4), (8, FRONT), (-3, FRONT)])
    m.quad((8, FRONT, 0), (8, -29, 0), (8, -29, SOFFIT), (8, FRONT, SOFFIT), YELLOW)
    m.wall((8, FRONT), (8, -29)).panel(4.5, 0, 9, SOFFIT, YELLOW, 0.05)
    m.prism([(39, -39.4), (43.2, -39.4), (43.2, -25), (39, -25)], 0, SOFFIT, YELLOW, cap=False,
            roof=[(39, -39.4), (44.4, -39.4), (44.4, -25), (39, -25)])
    if m.detail:
        front = m.wall((-3, -39.4), (44.4, -39.4))
        side = m.wall((44.4, -39.4), (44.4, -25))
        for z in (12.45,):
            front.panel(23.7, z, 47.4, 0.07, SEAM, 0.03)
            side.panel(7.2, z, 14.4, 0.07, SEAM, 0.03)
        for i in range(1, 13):
            front.panel(47.4 * i / 13, SOFFIT, 0.07, FASCIA - SOFFIT, SEAM, 0.03)
        for i in range(1, 4):
            side.panel(3.6 * i, SOFFIT, 0.07, FASCIA - SOFFIT, SEAM, 0.03)
        for i in range(1, 6):
            z = SOFFIT * i / 6
            front.panel(6.6, z, 8.6, 0.07, SEAM, 0.03)
        for s in (4.6, 7.8):
            front.panel(s, 0, 0.07, SOFFIT, SEAM, 0.03)

    # Two-storey recessed glazing. A few bays stay lit at both scales.
    back = m.wall((8, -29), (39, -29))
    bays = 14
    step = back.length / bays
    back.panel(back.length / 2, 0.2, back.length, SOFFIT - 0.2, DARK, 0.05)
    for floor, bay in ((0, 1), (0, 2), (0, 4), (0, 6), (1, 0), (1, 3), (1, 7), (0, 8)):
        back.panel((bay + 0.5) * step, 0.5 + floor * 5.5, step - 0.35, 3.9, warm("67747a"), 0.09)
    back.panel(back.length / 2, 4.75, back.length, 0.75, "4a5358", 0.12)
    if m.detail:
        for i in range(bays + 1):
            back.panel(min(max(i * step, 0.1), back.length - 0.1), 0.2, 0.14, SOFFIT - 0.2, "4a5358", 0.14)
        back.panel(back.length / 2, 8.0, back.length, 0.12, "4a5358", 0.14)
    # Rounded glass bay near the corner.
    n = 20 if m.detail else 12
    m.column(31.5, -30.2, 0, 6.4, SOFFIT, curved_glass("394a55"), n, cap=False)
    for z in ((0, 2.6, 5.1, 7.8, 10.1) if m.detail else (5.1,)):
        m.column(31.5, -30.2, z, 6.47, 0.2, "4a5358", n, cap="4a5358")
    # Round columns, suspended canopy and blank sign panel.
    for x in (14.5, 29.5):
        m.column(x, -37.6, 0, 0.62, SOFFIT, "d6d4cb", 12 if m.detail else 8, cap=False)
    m.box(20, -42.2, 4.45, 33, 8.4, 0.75, YELLOW)
    m.box(22, -45.6, 5.2, 9.5, 0.35, 2.5, YELLOW)
    if m.detail:
        for x in (14.5, 29.5):
            for dx in (-4.5, 4.5):
                m.beam((x, -37.9, 9.3), (x + dx, -45.6, 5.2), 0.07, "d5d8d6", 4)
        for i in range(7):
            m.box(6 + i * 4.6, -42.4, 4.4, 0.45, 0.45, 0.05, warm("fff0ce"))
    for x in (9.5, 20, 30.5):
        m.light(x, -42.4, 4.1, 5, "ffd28e")


def showroom(m):
    # Projecting gray window box with fourteen panes.
    m.box(-22.5, -38.8, 6.3, 20.5, 1.7, 3.9, FRAME)
    w = m.wall((-32.75, -39.65), (-12.25, -39.65))
    w.panel(10.25, 7.35, 19.9, 2.05, DARK, 0.03)
    step = 19.9 / 14
    for i in (1, 2, 5, 8, 9, 12):
        w.panel(0.3 + (i + 0.5) * step, 7.45, step - 0.22, 1.85, warm("7c858a"), 0.06)
    if m.detail:
        for i in range(15):
            w.panel(0.3 + i * step, 7.35, 0.13, 2.05, "545d62", 0.09)
        for x in (-29, -24.5, -20, -15.5):
            m.box(x, -39.2, 10.2, 1.3, 0.3, 0.25, "5b6468")
    # Blank billboard with its frame and top lamps.
    m.box(-15.5, -38.25, 14.1, 15.5, 0.4, 6.9, "8f989c")
    m.wall((-23.25, -38.45), (-7.75, -38.45)).panel(7.75, 14.35, 15, 6.4, "e9ebe8", 0.04)
    if m.detail:
        for i in range(6):
            m.box(-22 + i * 2.6, -38.7, 21.0, 0.4, 0.75, 0.22, "59636a")
        for x in (-29.5, -4.8):
            m.wall((-44, FRONT), (43, FRONT)).panel(x + 44, 13.6, 1.3, 3.0, RIB, 0.07)


def service(m):
    # Sparse doors and a loading bank on the sides away from the road.
    rear = m.wall((47, 42), (-44, 42))
    for s in (16, 23, 30, 37):
        rear.panel(s, 0.5, 4.6, 4.6, "a4abad", 0.09)
        if m.detail:
            for i in range(1, 6):
                rear.panel(s, 0.5 + i * 0.75, 4.6, 0.07, "7c868a", 0.12)
    rear.box(26.5, 5.4, 28, 2.2, 0.3, "8c9599", 1.1)
    side = m.wall((47, -12), (47, 42))
    for s, lamp in ((7, False), (19, True), (34, False)):
        side.panel(s, 0.3, 1.5, 2.4, "9ba3a7", 0.09)
        if m.detail and lamp:
            m.light(*side.xy(s, 0.5), 3.1, 2.5, "ffd8a0", True)


def grounds(m):
    # Flat forecourt within the lot. The public road and footbridge stay out.
    m.box(-8, -49, 0.02, 8, 8, 0.06, DRIVE, bottom=False)
    m.box(-0.5, -42.4, 0.02, 85, 5.2, 0.06, DRIVE, bottom=False)
    m.box(23.5, -34.4, 0.02, 31, 10.8, 0.1, "7d8183", bottom=False)
    m.box(22, -49.3, 0.03, 5.5, 7.2, 0.09, "c9c4b8", bottom=False)
    green = leaf("4e7a37")
    for x, w in ((-26, 25), (7.5, 21), (35, 17)):
        m.box(x, -48.2, 0, w, 3.4, 0.35, "9b978c", bottom=False)
        m.box(x, -48.2, 0.35, w - 0.5, 2.9, 0.75, green, bottom=False)
        if m.detail:
            m.box(x, -48.9, 1.1, w - 1.4, 1.0, 0.35, leaf("5f8b40"), bottom=False)
    # Plain flags at the driveway and either side of the entrance path.
    poles = [(-36, "f6bd16"), (-34, "f6bd16"), (-32, "c9302c"), (-30, "c9302c"), (-28, "1d4d9d"), (-26, "1d4d9d")]
    for x, tint in poles:
        m.beam((x, -48.2, 0), (x, -48.2, 11), 0.075, "d9dcdb", 4)
        m.box(x + 0.65, -48.2, 7.0, 1.15, 0.06, 3.7, tint)
    for x, bands in ((18.3, ("eeeeea", "c9302c")), (25.7, ("1d4d9d", "1d4d9d"))):
        m.beam((x, -47.6, 0), (x, -47.6, 13.5), 0.09, "d9dcdb", 4)
        for i, tint in enumerate(bands):
            m.box(x + 0.75, -47.6, 10.2 + i * 1.4, 1.3, 0.06, 1.4, tint)
    for x, h in ((-39, 5.5), (8, 5.2), (38.5, 6)):
        m.tree(x, -48.2, 0.3, h, "oak")


def build(m):
    base(m)
    upper(m)
    portal(m)
    showroom(m)
    service(m)
    grounds(m)
