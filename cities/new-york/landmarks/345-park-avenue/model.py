"""345 Park Avenue. Local X runs from Park toward Lexington."""
from art import glass, metal, pavers, warm, window

PLACE = dict(name="345 Park Avenue", at=[-73.9724264, 40.7577537], angle=-29.36,
             group="tower", detail=105, anchor=[7, 0, 194],
             view=[4, 0, 96, 16.95, 53, 83], replace=[[9.3, 6.5, 8, 8]])

SLAB = [(-32.6, -14.4), (28.2, -14.4), (28.2, -16.4), (51.2, -16.4),
        (51.2, 17.2), (-35, 17.2), (-35, 6.2), (-32.6, 6.2)]
BASE = SLAB[:3] + [(28.2, -23.7), (26.6, -23.7), (26.6, -30),
                  (57, -30), (57, 29.5), (-52.5, 29.5), (-52.5, 6.2)] + SLAB[-1:]
STONE = "ddd6c8"
SILL = "bebdb7"
SHADE = metal("414953")
GLAZING = glass("506678")


def elevation(m, wall, bays, side, low=False):
    length = wall.length
    if not bays:
        return
    span = length / bays
    # The narrow wing has deep punched windows. Wider tower bays share a ribbon.
    for i in range(bays + 1):
        s = min(length - .29, max(.29, span*i))
        if m.detail:
            wall.box(s, 27 if not low else .15, .58, .48,
                     166.9 if not low else 26.85, STONE, .12)
        else:
            wall.panel(s, 27 if not low else .15, .62,
                       166.9 if not low else 26.85, STONE, .29)

    for floor in range(5 if low else 43):
        if not low and floor < 5:
            continue
        z = 7 + floor * 4
        if floor in (5, 30):
            wall.panel(length/2, z+.25, length, 3.45, SHADE, .08)
            if m.detail:
                for k in range(1, 7):
                    wall.panel(length/2, z+.25+k*.5, length, .105, metal("899198"), .16)
            continue
        wall.panel(length/2, z+.48, length, 2.56, GLAZING, .06)
        if m.detail:
            wall.panel(length/2, z+.28, length, .2, metal("939896"), .17)
            wall.panel(length/2, z+2.99, length, .12, SHADE, .15)
        rooms = 1 if low else 3
        for j in range(bays * rooms):
            # Stable occupancy, including across the detail change.
            seed = (floor*173 + side*397 + j*47 + 11)**2 % 997
            width = span/rooms
            if seed < 152:
                wall.panel((j+.5)*width, z+.55, width-.62, 2.36,
                           warm("697b82") if seed < 52 else window("526979"), .12)
    if m.detail:
        for j in range(bays*(2 if low else 6)):
            if j % (2 if low else 6):
                wall.panel(j*span/(2 if low else 6), 7 if low else 27,
                           .105, 20 if low else 156, metal("909a9e"), .2)


def build(m):
    # The lower floors continue around the north and east sides of the slab.
    m.prism(BASE, -.4, 7, glass("374c56"), cap=False)
    m.prism(BASE, 7, 27, SILL, cap="98968d")
    for i, (wall, count) in enumerate(zip(m.walls(BASE), [6, 0, 2, 0, 2, 10, 19, 35, 7, 5, 2])):
        if not count:
            continue
        length = wall.length
        elevation(m, wall, count, i+10, True)
        wall.panel(length/2, 6.25, length, .75, STONE, .38)
        if m.detail:
            for j in range(count):
                wall.panel((j+.5)*length/count, 1, length/count*.64, 4.9,
                           warm("506469") if j % 4 == 1 else glass("425a63"), .09)
    m.prism(SLAB, 27, 183.5, SILL, cap="858a89")
    inner = [(-31.8, -13.5), (29, -13.5), (29, -15.4), (50.3, -15.4),
             (50.3, 16.2), (-34.1, 16.2), (-34.1, 7), (-31.8, 7)]
    m.sides(SLAB, 183.5, SLAB, 193.9, SHADE)
    m.sides(inner[::-1], 183.5, inner[::-1], 193.9, "878b88")
    m.cap(SLAB, 193.9, STONE, [inner])
    for i, (wall, count) in enumerate(zip(m.walls(SLAB), [6, 0, 2, 3, 8, 1, 0, 2])):
        elevation(m, wall, count, i)
        for z, h in [(183.5, 1.1), (191.3, .65), (193, .9)]:
            wall.panel(wall.length/2, z, wall.length, h, STONE, .18)
        if m.detail:
            for j in range(round(wall.length/.94)):
                wall.panel(j*.94+.4, 184.6, .16, 6.7, metal("76808a"), .1)

    for a, b, top in [(-14.7, -11.4, 188.7), (-11.4, 9, 192.6), (9, 23.1, 188.7)]:
        m.box((a+b)/2, 0, 183.5, b-a, 11.6, top-183.5, "a8a89e", top="cbc8be", bottom=False)
    if m.detail:
        for x in (12, 16, 20):
            for y in (-2.6, 2.6):
                m.column(x, y, 188.7, 1.7, .42, SHADE, 12)
                m.column(x, y, 189.12, .55, .18, metal("adb2af"), 8)

    # Park Avenue forecourt, side terrace and glazed vestibule.
    m.box(-45, -4, -.3, 24, 20, .53, pavers("c4baaa"))
    m.box(-14.5, -21, -.3, 85, 13.8, .53, pavers("c4baaa"))
    m.box(-33.4, -4, .23, 1.6, 10, 5.8, glass("627c83"))
    m.box(-34.9, -4, 5.88, 4.8, 11.3, .35, metal("c7c5b9"))
    for y in (-7, -4, -1):
        m.box(-34.35, y, .23, .34, 2.65, 3.65, warm("536a71"))
    if m.detail:
        for x in (-42, -26, -10, 6, 22):
            m.box(x, -25, .23, 9, 1.25, .65, "b6a492", top="e5d8c4")
