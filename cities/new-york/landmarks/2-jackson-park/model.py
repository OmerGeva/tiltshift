"""2 Jackson Park. The shorter south face looks over the park."""
from art import glass, metal, window

PLACE = dict(name="2 Jackson Park", at=[-73.9379108, 40.74848314], angle=25.3,
             group="tower", view=[0, 0, 89, 17.32, 58, -10], detail=82,
             replace=[[-3, 0, 39, 16]])

PLAN = [(-27.45, -9.9), (18.7, -9.9), (18.7, .25), (27.45, .25),
        (27.45, 9.9), (-27.45, 9.9)]
ROOF = 169.8
SILL = 5.5
STEP = (ROOF-SILL)/53
ALLOY = metal("b2c3cc")
SHADE = metal("455363")
BLUE = glass("7493ac")
INK = glass("344e68")
LIGHTS = [window(c) for c in ("ffce95", "ffe1b7", "cadfeb")]


def facade(m, wall, face):
    span = wall.length
    count = round(span/2.55)
    bay = span/count
    wall.panel(span/2, .2, span, SILL-.2, INK, .08)
    for i in range(count):
        s = (i+.5)*bay
        wall.panel(s, .25, bay-.22, 4.55, glass("507083"), .17)
        if m.detail:
            wall.box(i*bay+.1, 0, .2, .38, SILL, ALLOY, .14)
            wall.panel(s, SILL, .1, ROOF-SILL, SHADE, .17)
        wall.panel(i*bay+.08, SILL, .16, ROOF-SILL, ALLOY, .19)
        for floor in range(53):
            z = SILL+floor*STEP
            seed = (i*701 + floor*317 + face*419 + floor*i*37) % 997
            occupied = seed < 132
            accent = (i+floor//2+face) % 3 == 0 and seed < 790
            if occupied or accent:
                tint = LIGHTS[seed % 3] if occupied else INK
                wall.panel(s+(.42 if floor % 2 else -.42), z+.48,
                           bay*.51, 1.95, tint, .13)
            if m.detail and seed > 800:
                wall.panel(s, z+.32, bay-.18, 2.48, glass("90adbf"), .08)
    if m.detail:
        for floor in range(53):
            wall.panel(span/2, SILL+floor*STEP, span, .34, metal("596f83"), .1)
    wall.panel(span/2, SILL-.5, span, .5, ALLOY, .23)


def build(m):
    m.prism(PLAN, 0, ROOF, BLUE, cap=SHADE)
    for face, wall in enumerate(m.walls(PLAN)):
        facade(m, wall, face)

    # A recessed-looking lobby in the long street elevation.
    m.box(-4, 11.25, 4.25, 13, 3.4, .36, ALLOY)
    for x in (-9, -4, 1):
        m.box(x, 10.15, 0, 3.75, .14, 4.15, window("deb887"))
        if m.detail:
            m.box(x, 10.28, 0, .12, .15, 4.15, SHADE)

    # Asymmetric raised glass wind screen around the service level.
    crown = [(-18.4, .5), (27.2, .5), (27.2, 9.65), (-18.4, 9.65)]
    m.prism(crown, ROOF, ROOF+7.6, glass("90abba"), cap=metal("87929c"))
    for wall in m.walls(crown):
        n = round(wall.length/1.4)
        wall.row(n, ROOF, 7.6, .15, SHADE, out=.1)
    m.box(-4, .4, ROOF, 16, 9, 8.15, SHADE)
    if m.detail:
        for i in range(12):
            m.box(-4, -4.2, ROOF+.45+i*.61, 15.6, .22, .12, metal("778997"))
        for x in (-23, 10, 15):
            m.box(x, -4, ROOF, 4, 4, 1.35, metal("8697a3"))
            m.column(x, -4, ROOF+1.35, 1.55, .25, SHADE, 12)
