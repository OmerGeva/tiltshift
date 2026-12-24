"""70 Columbus. The street and courtyard faces diverge towards the east."""
from art import glass, metal, window, warm

PLACE = dict(name="70 Columbus", at=[-74.04037052, 40.71904388], angle=-22,
             group="building", view=[-4, -4, 82, 17.48, 57, -4], detail=130,
             replace=[[(-20, -13), (16, -13), (16, 11), (-20, 3)]])

PLAN = [(-25, -16), (16, -16), (16, 12), (-28, 0)]
IVORY = metal("e5e6de")
SILVER = metal("b0bdbe")
SLATE = metal("657584")
BLUE = glass("48657b")
STEP = 144 / 48


def elevation(m, wall, side, count):
    width = wall.length
    bay = width / count
    # Pale piers run through the slab edges. Narrower mullions subdivide
    # the dark lights between piers.
    wall.panel(width/2, 8, width, 144, BLUE, .04)
    for floor in range(48):
        z = 8 + floor * STEP
        wall.panel(width/2, z, width, .64, SLATE, .11)
        if m.detail:
            wall.panel(width/2, z+.57, width, .12, SILVER, .18)
            wall.panel(width/2, z+2.33, width, .075, SILVER, .18)
        for i in range(count):
            key = (floor*71 + i*43 + side*37 + floor*i*19 + i*i*7 + floor**2*3) % 137
            if key < 24:
                paint = warm("708393") if key < 9 else window("617d90")
                wall.panel((i+.5)*bay, z+.72, bay-.99, 2.13, paint, .14)
    for i in range(count+1):
        s = i*bay
        w = .78 if i not in (0, count) else .39
        s = min(width-w/2, max(w/2, s))
        wall.box(s, 7.8, w, .46, 144.4, IVORY, .13)
        if m.detail and i<count:
            wall.panel((i+.5)*bay, 8, .10, 144, SILVER, .24)
            wall.box(i*bay+.44, 1, .25, .3, 6.8, SILVER, .08)
    wall.box(width/2, 6.7, width, .8, 1.3, IVORY, .2)
    wall.box(width/2, 152, width, .65, .55, SILVER, .1)
    if side in (0, 1):
        for i in range(0, count, 2):
            wall.box((i+.5)*bay, 0, .8, .9, 6.7, IVORY, .25)


def oriel(m, wall, center, span, start, levels):
    z = 8 + start*STEP
    wall.box(center, z, span, 2.55, levels*STEP, glass("394f65"), 1.13)
    bays = 9 if span > 10 else 2
    pitch = span / bays
    for i in range(levels):
        sill = z+i*STEP
        wall.panel(center, sill, span, .73, SILVER, 2.48)
        for j in range(bays):
            if (i*31 + j*53 + i*j*11 + i*i*13 + start) % 97 < 16:
                x = center-span/2+(j+.5)*pitch
                wall.panel(x, sill+.8, pitch-.91, 2, window("567085"), 2.5)
        if m.detail:
            wall.panel(center, sill+2.31, span, .11, SILVER, 2.55)
    for i in range(bays+1):
        x = center-span/2+i*pitch
        width = .68 if span > 10 and 0 < i < bays else .15
        wall.panel(x, z, width, levels*STEP, IVORY, 2.61)
        if m.detail and i < bays:
            wall.panel(x+pitch/2, z, .11, levels*STEP, SILVER, 2.58)
    wall.box(center, z+levels*STEP, span+.2, 2.58, .3, IVORY, 1.15)
    for shift in (-1, 1):
        wall.box(center+shift*span*.32, z-1.5, .23, 1.65, 1.5, SLATE, 1.05)


def build(m):
    m.prism(PLAN, -.5, 152, glass("314e61"), cap=metal("929da1"))
    walls = m.walls(PLAN)
    for side, count in enumerate((12, 8, 13, 5)):
        elevation(m, walls[side], side, count)
    oriel(m, walls[0], 25.8, 30, 9, 38)
    oriel(m, walls[1], 14, 6, 15, 33)
    oriel(m, walls[3], 5, 6.2, 13, 32)

    # Recessed entry glazing and the floating white entrance hood.
    street = walls[0]
    street.box(32, 4.7, 12, 4.2, .54, IVORY, 2)
    street.panel(32, .15, 7, 4.4, warm("886f54"), .13)
    if m.detail:
        for i in range(6):
            street.box(28.5+i*1.4, 0, .14, .23, 4.6, SLATE, .28)
        m.light(*street.xy(32, 2), 4, 8, "ffcc97", True)

    # Service rooms sit behind three freestanding, unequal screen walls.
    m.box(-3, -9, 152, 23, 11, 4.1, SILVER, bottom=False)
    m.box(1, -5, 152, 14.4, 12.2, 9.1, SLATE, bottom=False, top=SILVER)
    for index, height in [(0, 5.2), (1, 9.2), (2, 7.4)]:
        wall = walls[index]
        wall.box(wall.length/2, 152.3, wall.length, .54, height, IVORY, -.22)
        if m.detail:
            for j in range(1, int(wall.length/1.3)):
                wall.panel(j*1.3, 152.6, .08, height-.35, SILVER, .15)
    if m.detail:
        for i in range(3):
            m.box(-11, -12+3*i, 156.1, 4, 2.4, 1, SLATE, bottom=False)
            for x in (-12, -10):
                m.column(x, -12+3*i, 157.1, .84, .22, SILVER, 10, cap=SLATE)
