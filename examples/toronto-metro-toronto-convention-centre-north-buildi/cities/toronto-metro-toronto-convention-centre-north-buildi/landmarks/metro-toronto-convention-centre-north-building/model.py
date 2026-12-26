"""Metro Toronto Convention Centre North Building, 1984.

A long exhibition hall behind a stepped, raked glass front. Front Street West
is on the negative Y side, so +X runs west along the street. Plan positions
follow the City of Toronto massing outlines. Heights are estimates.
"""
from art import ashlar, glass, metal, standing_seam, warm

PLACE = dict(
    name="Metro Toronto Convention Centre North Building",
    at=[-79.38670838, 43.64385794],
    angle=196.142,
    group="attraction",
    view=[0, -8, 8, 17.45, 56, 139],
    detail=60,
    replace=[],
    lot=dict(ground=[], surface="plaza"),
)

# Hall walls, from the survey. The zigzags meet the two attached towers.
HALL = [(94.9, -31.8), (-93, -31.8), (-93, -29), (-110.4, -11.9), (-110.4, 13),
        (-124.1, 26.5), (-110.2, 40.6), (111, 40.6), (111.1, 21.6), (108.9, 19.4),
        (109, 3.8), (111.9, .9), (111.9, -12.6), (109.8, -12.6), (107.7, -14.7),
        (107.7, -16.9), (105.5, -16.9), (103.4, -19), (103.4, -21.1), (101.3, -21.2),
        (99.2, -23.3), (99.2, -25.4), (97, -25.4), (94.9, -27.6)]
# The glass front reaches the street in steps. It is drawn at ground level.
FRONT = [(95.9, -42.4), (76, -42.4), (76, -46.4), (56, -46.4), (56, -43.4), (42, -43.4),
         (42, -46.4), (-42, -46.4), (-42, -43.4), (-56, -43.4), (-56, -46.4), (-76, -46.4),
         (-76, -42.4), (-97.2, -42.4), (-93, -38.2), (-93, -31.8)]
REAR = [(-124.1, 26.5), (-110.2, 40.6), (-105.8, 45.1), (110.9, 45.1), (111, 40.6)]
PLACE["replace"] = [[*HALL[1:5], *REAR, *HALL[8:], (92.9, -31.8), (92.9, -38.4), *FRONT[:-1]]]
PLACE["lot"]["ground"] = [
    (-125.6, 26.5), (-106.3, 46.3), (112.1, 46.3), (113, 1), (113, -13.5), (97, -30),
    (97.2, -43.4), (77, -43.4), (77, -47.5), (-77, -47.5), (-77, -43.4), (-98.6, -43.4),
    (-94.2, -38.4), (-94.2, -29.6), (-111.6, -12.4), (-111.6, 12.5)]

CONCRETE = ashlar("bda68a")
SOFFIT = "9b856b"
PANEL = "c9b89f"
FRAME = metal("cabfac")
COPING = "ddd2bf"
ROOF = "b3a797"
SEAM = standing_seam("d9ccb2")
RAKED = glass("465560")
MULLION = "aba394"
PANE = glass("35434d")
SIDE = glass("2c3840")
LAMP = warm("4a4e4c")
DARK = "3b3a38"
VENT = metal("a79c8c")

BACK = -31.8                      # hall front wall
ROOFTOP = 24.0                    # main roof, estimated
STREET = 4.1                      # underside of the concrete band
DECK = 5.0
# Left, right, front line, eave, top of rake, foot of the hanging glass.
CENTRE = (-15, 15, -46.4, 15.5, 28.0, 10.8)
HALFWAY = [(15, 32, -46.4, 12.4, 24.9, 7.8), (32, 42, -46.4, 9.3, 21.8, DECK),
           (42, 56, -43.4, 9.3, 19.2, DECK), (56, 76, -46.4, 9.3, 21.8, DECK),
           (76, 93, -42.4, 8.0, 17.0, DECK)]
BAYS = [CENTRE] + HALFWAY + [(-b, -a, *rest) for a, b, *rest in HALFWAY]


def face(m, points, toward, tint):
    """A flat polygon, wound to face the given direction."""
    a, b, c = points[:3]
    u = [q - p for p, q in zip(a, b)]
    v = [q - p for p, q in zip(a, c)]
    n = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
    if sum(p * q for p, q in zip(n, toward)) < 0:
        points = points[::-1]
    for i in range(1, len(points) - 1):
        m.tri(points[0], points[i], points[i + 1], tint)


def occupied(i, row, salt):
    """The same few rooms are lit at both levels of detail."""
    return (i * 37 + row * 53 + salt * 29 + i * row * 7) % 11 < 3


def street_glass(m, a, b, y, low, high, rows, salt, pitch=2.45):
    """A glazed wall facing the street, with a few lit panes and slim mullions."""
    face(m, [(a, y, low), (b, y, low), (b, y, high), (a, y, high)], (0, -1, 0), PANE)
    n = max(1, round((b - a) / pitch))
    w, h = (b - a) / n, (high - low) / rows
    for i in range(n):
        for j in range(rows):
            if occupied(i, j, salt):
                x, z = a + w * i, low + h * j
                face(m, [(x + .12, y - .04, z + .1), (x + w - .12, y - .04, z + .1),
                         (x + w - .12, y - .04, z + h - .1), (x + .12, y - .04, z + h - .1)],
                     (0, -1, 0), LAMP)
    if m.detail:
        for i in range(1, n):
            m.box(a + w * i, y - .07, low, .1, .1, high - low, DARK, top=False, bottom=False)
        for j in range(1, rows):
            m.box((a + b) / 2, y - .09, low + h * j - .05, b - a, .1, .1, DARK)


def rake(m, bay, salt):
    a, b, y, eave, top, foot = bay
    run = BACK - y

    def at(x, t, lift=0.):
        return (x, y + run * t, eave + (top - eave) * t + lift)

    face(m, [at(a, 0), at(b, 0), at(b, 1), at(a, 1)], (0, -1, 1), RAKED)
    # Wide metal frames carry the stepped outline of each bay.
    for x, s in ((a, 1), (b, -1)):
        face(m, [(x, y, foot), (x, BACK, foot), (x, BACK, top), (x, y, eave)], (-s, 0, 0), SIDE)
        face(m, [at(x, 0, .22), at(x + s * .55, 0, .22), at(x + s * .55, 1, .22), at(x, 1, .22)],
             (0, -1, 1), FRAME)
        face(m, [at(x, 0, .22), at(x, 1, .22), at(x, 1, -.55), at(x, 0, -.55)], (-s, 0, 0), FRAME)
        face(m, [at(x + s * .55, 0, .22), at(x + s * .55, 1, .22), at(x + s * .55, 1), at(x + s * .55, 0)],
             (s, 0, 0), FRAME)
        m.box(x + s * .275, y - .1, foot, .55, .3, eave - foot + .22, FRAME)
        if m.detail:
            for i in range(1, 6):
                yy, z = y + run * i / 6, eave + (top - eave) * i / 6
                m.box(x - s * .05, yy, foot, .1, .12, z - foot, DARK, top=False, bottom=False)
    m.box((a + b) / 2, y - .1, eave - .28, b - a, .34, .5, FRAME)
    m.box((a + b) / 2, BACK - .1, top - .3, b - a, .5, .55, FRAME)
    if m.detail:
        n = round((b - a) / 2.45)
        for i in range(1, n):
            x = a + (b - a) * i / n
            face(m, [at(x - .06, 0, .07), at(x + .06, 0, .07), at(x + .06, .985, .07), at(x - .06, .985, .07)],
                 (0, -1, 1), MULLION)
        for i in range(1, 6):
            t = i / 6
            face(m, [at(a, t - .004, .09), at(b, t - .004, .09), at(b, t + .004, .09), at(a, t + .004, .09)],
                 (0, -1, 1), MULLION)
    street_glass(m, a + .55, b - .55, y, foot, eave - .28, 2 if eave - foot > 3.5 else 1, salt)


def terrace(m, bay):
    """The open balcony under the higher bays."""
    a, b, y, _, _, foot = bay
    back = y + 5
    face(m, [(a, y, foot), (b, y, foot), (b, back, foot), (a, back, foot)], (0, 0, -1), SOFFIT)
    face(m, [(a, y, DECK), (b, y, DECK), (b, back, DECK), (a, back, DECK)], (0, 0, 1), PANEL)
    street_glass(m, a, b, back, DECK, foot, 1, 5, 3.4)
    m.box((a + b) / 2, y - .05, foot, b - a, .4, .45, FRAME)
    m.box((a + b) / 2, y + .1, DECK, b - a, .12, 1.05, glass("60707a"))
    m.box((a + b) / 2, y + .1, DECK + 1.05, b - a, .2, .1, FRAME)


def street_level(m):
    """Shops and doors set back below a splayed concrete band."""
    for k, (a, b, y, *_) in enumerate(BAYS):
        m.box((a + b) / 2, y + .3, STREET, b - a, .8, DECK - STREET, CONCRETE)
        inner = y + 5.2
        face(m, [(a, y - .1, STREET), (b, y - .1, STREET), (b, inner, 3.35), (a, inner, 3.35)],
             (0, 0, -1), SOFFIT)
        street_glass(m, a, b, inner, .35, 3.35, 1, 11 + k, 3)
        m.box((a + b) / 2, inner, 0, b - a, .3, .35, CONCRETE)
        for x in (a, b):                # returns where a neighbour steps back
            s = 1 if x == a else -1
            face(m, [(x, y, STREET), (x, BACK, STREET), (x, BACK, DECK), (x, y, DECK)], (-s, 0, 0), CONCRETE)
            face(m, [(x, inner, 0), (x, BACK, 0), (x, BACK, STREET), (x, y, STREET), (x, inner, 3.35)],
                 (-s, 0, 0), CONCRETE)
        n = max(1, round((b - a) / 7))
        for i in range(n):
            x = a + (b - a) * (i + .5) / n
            if abs(x) < 30:             # round columns at the main doors
                m.column(x, y + 1.5, 0, .42, STREET + .1, CONCRETE, 12 if m.detail else 6, cap=False)
            else:
                m.box(x, inner - .25, 0, 1.1, .7, 3.5, CONCRETE)
    for x in (-66, -36, -12, 12, 36, 66):
        m.light(x, -44.2, 3.3, 6, "ffd29a")
    # A blank screen hangs under the raised centre.
    m.box(-17, -46.95, 5.5, 6.4, .5, 3.9, DARK)
    m.box(-17, -47.23, 5.75, 5.8, .06, 3.4, "6b7479")


def flags(m):
    """Plain cloth on two rows of poles. Emblems are left out."""
    colors = ("b9474a", "b9474a", "41669f", "e6e5e0")
    for side in (-1, 1):
        for i, tint in enumerate(colors):
            x = side * (44 + 3.4 * i)
            m.column(x, -45.6, 0, .09, 11.2, VENT, 8 if m.detail else 4, .06)
            m.box(x, -45.6, 11.2, .3, .3, .28, DARK)
            face(m, [(x + .08, -45.6, 8.4), (x + .75, -45.75, 7.9), (x + .75, -45.75, 10), (x + .08, -45.6, 10.9)],
                 (0, -1, 0), tint)
            face(m, [(x + .08, -45.59, 8.4), (x + .75, -45.74, 7.9), (x + .75, -45.74, 10), (x + .08, -45.59, 10.9)],
                 (0, 1, 0), tint)


def hall(m):
    m.prism(HALL[::-1] if area(HALL) < 0 else HALL, 0, ROOFTOP, PANEL, cap=ROOF)
    m.box(.95, BACK + .25, ROOFTOP, 187.9, .6, .75, COPING)
    for i in range(-5, 6):               # raised joints divide the roof
        x = i * 18
        rear = 40.4 if abs(x) > 78 else 26.5 if abs(x) > 34.5 else 25.5
        front = -31 if abs(x) > 32 else -27.2 if abs(x) > 15 else -26.4
        m.box(x, (front + rear) / 2, ROOFTOP, .42, rear - front, .3, COPING, bottom=False)
    # Rooflight monitor over the central bay, with lower wings.
    m.box(0, -29.9, ROOFTOP, 30, 3.8, 4.0, PANEL, top=ROOF)
    face(m, [(-15, -28, 28), (15, -28, 28), (15, -26.6, 25.2), (-15, -26.6, 25.2)], (0, 1, 1), RAKED)
    m.box(0, -27.3, ROOFTOP, 30, 1.4, 1.2, PANEL)
    for s in (-1, 1):
        face(m, [(s * 15, -28, 25.2), (s * 15, -26.6, 25.2), (s * 15, -28, 28)], (s, 0, 0), PANEL)
        m.box(s * 23.5, -29.5, ROOFTOP, 17, 4.4, .9, PANEL, top=ROOF)
        for x in (4, 7.5):
            mushroom(m, s * x, -30.2, 28)
    if m.detail:
        for i in range(1, 15):
            x = -15 + 2 * i
            m.beam((x, -27.9, 27.83), (x, -26.65, 25.33), .06, FRAME, 4)


def area(ring):
    return sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(ring, ring[1:] + ring[:1])) / 2


def mushroom(m, x, y, z):
    n = 10 if m.detail else 6
    m.column(x, y, z, .4, .7, VENT, n, cap=False)
    m.column(x, y, z + .7, .8, .55, VENT, n, .5)


def rear(m):
    """Seamed metal roof strips above the railway."""
    foot = 15.0
    face(m, [(-105.8, 45.1, 0), (110.9, 45.1, 0), (110.9, 45.1, foot), (-105.8, 45.1, foot)], (0, 1, 0), CONCRETE)
    face(m, [(-105.8, 45.1, 0), (-110.2, 40.6, 0), (-110.2, 40.6, ROOFTOP), (-105.8, 45.1, foot)], (-1, 1, 0), PANEL)
    face(m, [(111, 40.6, 0), (110.9, 45.1, 0), (110.9, 45.1, foot), (111, 40.6, ROOFTOP)], (1, 0, 0), PANEL)
    parts = [(-110.2, -78, ROOFTOP, None), (-78, -34.5, 27, 26.5), (-34.5, 34.5, 28.4, 25.5),
             (34.5, 78, 27, 26.5), (78, 111, ROOFTOP, None)]
    for a, b, top, start in parts:
        low = -105.8 if a < -100 else a
        face(m, [(low, 45.1, foot), (b, 45.1, foot), (b, 40.6, top), (a, 40.6, top)], (0, 1, 1), SEAM)
        if not start:
            continue
        m.box((a + b) / 2, (start + 40.6) / 2, ROOFTOP, b - a, 40.6 - start, top - ROOFTOP, PANEL, top=SEAM)
        for x, s in ((a, -1), (b, 1)):
            face(m, [(x, 45.1, foot), (x, 40.6, ROOFTOP - 9), (x, 40.6, top)], (s, 0, 0), PANEL)
        m.box((a + b) / 2, start + .1, top, b - a, .4, .35, COPING)
    for x, top in ((39, 27), (-30, 28.4)):   # louvred plant courts
        m.box(x, 31.4, top, 7.4, 8.6, .9, COPING, top=DARK)
        m.box(x, 31.4, top + .9, .5, 7.8, .15, VENT)
        if m.detail:
            for i in range(9):
                m.box(x, 27.8 + i * .9, top + .92, 6.6, .18, .16, VENT)
    for x in (50, 53, 56):
        for y in (31, 34):
            mushroom(m, x, y, 27)
    for x in (-69, -72, -75):
        mushroom(m, x, 30, 27)
    m.box(97, 37, ROOFTOP, 9, 1.8, .7, VENT)
    if m.detail:
        for i in range(36):
            x = -103 + 6 * i
            m.box(x, 45.14, 0, .35, .16, foot, SOFFIT, top=False)
        m.box(2.5, 45.16, 7.4, 216, .16, .3, SOFFIT)


def build(m):
    hall(m)
    for k, bay in enumerate(BAYS):
        rake(m, bay, k)
        if bay[5] > DECK:
            terrace(m, bay)
    street_level(m)
    flags(m)
    rear(m)
