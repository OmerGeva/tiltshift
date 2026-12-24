"""One Central Park West, with a south-facing prow over Columbus Circle."""
from art import glass, metal, warm, lit, rectangle

PLACE = dict(name="Trump International Hotel and Tower",
             at=[-73.9815502, 40.7691335], angle=-28.45,
             group="tower", detail=58, view=[0, 0, 90, 17.32, 57, -84],
             anchor=[0, 0, 178], replace=[[0, 0, 8, 8]])

PLAN = [(-7.3, -25.6), (7.2, -25.6), (7.2, -17.8), (12.6, -17.8),
        (12.6, -9.5), (13.9, -9.5), (13.9, 14), (13, 14),
        (13, 21.7), (-12.7, 21.7), (-12.7, 14), (-13.9, 14),
        (-13.9, -9.5), (-12.8, -9.5), (-12.8, -17.8), (-7.3, -17.8)]
BAYS = [4, 2, 1, 2, 0, 6, 0, 2, 7, 2, 0, 6, 0, 2, 1, 2]
BRONZE = metal("998368")
EDGE = metal("d9bd8d")
FRAME = metal("433d39")
PANE = glass("354959")
ROOMS = [warm("746653"), warm("646266"), warm("827866")]


def elevation(m, wall, side, count):
    width = wall.length / count
    step = (171 - 6) / 43
    # Fold narrow side panes back to the vertical metal piers.
    for i in range(count):
        s = (i + .5) * width
        half = width / 2 - .37
        face = half - .31
        wall.panel(s, 0, 2 * face, 173.5, PANE, .24)
        for sign in (-1, 1):
            a, b = sorted([(s + sign * half, 0), (s + sign * face, .24)])
            m.quad(wall.pt(a[0], 0, a[1]), wall.pt(b[0], 0, b[1]),
                   wall.pt(b[0], 173.5, b[1]), wall.pt(a[0], 173.5, a[1]),
                   glass("273542" if sign < 0 else "526272"))
        if m.detail:
            wall.panel(s, 1, .08, 170, FRAME, .31)
        for floor in range(43):
            z = 6 + floor * step
            seed = (floor * 127 + i * 61 + side * 337 + 113) ** 2 % 997
            if seed < 205:
                wall.panel(s, z + .25, 2 * face - .12, 2.54, ROOMS[seed % 3], .27)
            if m.detail:
                wall.panel(s, z + 2.96, 2 * face, .86, glass("202e3c"), .29)
                wall.panel(s, z + 2.87, 2 * face, .09, BRONZE, .33)
    for i in range(count + 1):
        end = i in (0, count)
        s = min(max(i * width, .19), wall.length - .19)
        w = .38 if end else .74
        wall.box(s, 0, w, .48, 173.8, FRAME, .18)
        wall.panel(s, 0, w - .08, 173.8, BRONZE, .47)
        if m.detail:
            wall.panel(s - w/2 + .06, 0, .09, 173.8, EDGE, .51)


def entrance(m):
    for j in range(5):
        m.box(16.6 - .18*j, 2, .22*j, 5.6 - .36*j, 17, .22, "ac9e89")
    m.box(17.3, 2, 5.3, 7, 18, .56, metal("b48a50"), top="786a58")
    m.box(17.4, 2, 5.2, 6.6, 17.6, .1, lit("ffd792"), top=False)
    for y in (-6, 10):
        m.column(18, y, 1.1, .17, 4.1, BRONZE, 8)
    for y in (-1, 2, 5):
        m.box(14.5, y, 1.1, .36, 2.85, 4.1, warm("786654"))
        if m.detail:
            m.box(14.73, y, 1.1, .12, .12, 4.1, EDGE)
    if m.detail:
        for y in range(-6, 11, 2):
            m.box(17.4, y, 5.08, 6.7, .11, .12, FRAME)
        for x in (16, 18, 20):
            m.box(x, 2, 5.07, .11, 17.7, .12, FRAME)
    m.light(16, 2, 4, 10, "ffce94")


def build(m):
    m.prism(PLAN, 0, 173.5, glass("242d36"), cap="726f68")
    for side, (wall, count) in enumerate(zip(m.walls(PLAN), BAYS)):
        if count:
            elevation(m, wall, side, count)
    entrance(m)
    # Narrow perimeter screen around the roof machinery.
    for wall in m.walls(rectangle(0, -.5, 18.8, 28.3)):
        wall.box(wall.length/2, 173.5, wall.length, .6, 4.2, metal("575755"))
        if m.detail:
            for i in range(6):
                wall.panel(wall.length/2, 174 + i*.56, wall.length, .15, FRAME, .36)
    plant = [(-7.4, -3), (-1.2, -3), (-1.2, 5.2), (6.9, 5.2),
             (6.9, 13.1), (-7.4, 13.1)]
    m.prism(plant, 173.5, 177.8, "857e70", cap="b5afa2")
    if m.detail:
        for y in (-10, -5, 0):
            m.box(4, y, 173.5, 4, 4, 1.3, "908e86")
            m.column(4, y, 174.8, 1.6, .3, FRAME, 12)
            m.column(4, y, 175.1, .45, .15, "b0ab9c", 8)
