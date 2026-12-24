"""Navarre Building, Seventh Avenue and West 38th Street."""
from art import ashlar, brick, glass, metal, window

PLACE = dict(name="Navarre Building", at=[-73.98928664, 40.75344775],
             angle=-29, group="building", view=[0, 0, 82, 17.48, 56, -106],
             detail=110, replace=[[0, 0, 27, 29]])

BASE = [(-11.45,-18.6),(17.7,-18.6),(17.7,18.6),(-17.7,18.6),
        (-17.7,-11.5),(-11.45,-11.5)]
SHAFT = [(-11,-18.6),(15.4,-18.6),(15.4,-14),(17.3,-14),(17.3,4.3),
         (15.4,4.3),(15.4,9.5),(8.7,9.5),(8.7,11.2),(-10.8,11.2),
         (-10.8,9.5),(-17.2,9.5),(-17.2,-11.5),(-11,-11.5)]
SHOULDER = [(-11,-18.6),(8.7,-18.6),(8.7,-16.3),(11,-14),
            (17.3,-14),(17.3,4.3),(11,4.3),(8.7,6.6),(8.7,11.2),
            (-10.8,11.2),(-10.8,7),(-13.5,4.3),(-17.2,4.3),
            (-17.2,-11.5),(-11,-11.5)]
CROWN = [(-8,-16.5),(6,-16.5),(6,-14),(8.6,-11),(12.3,-11),
         (12.3,1.4),(8.6,1.4),(6,4),(6,6.4),(-8,6.4),(-8,4),
         (-10.7,1.4),(-14.4,1.4),(-14.4,-11),(-10.7,-11),(-8,-14)]

clay = brick("c58a69")
buff = ashlar("e6b58c")
terra = ashlar("af6951")
bronze = metal("533f39")
slate = metal("716a65")
pane = glass("394654")
light = window("64707a")


def elevation(m, wall, z, top, first, count, side):
    if wall.length < 2.8:
        return
    bays = max(1, round(wall.length / 4.85))
    step = wall.length / bays
    rise = (top-z) / count
    shop = first == 0
    for i in range(bays):
        x = step * (i+.5)
        width = step * (.77 if shop else .63)
        if m.detail:
            wall.panel(x, z+.2, width+.2, top-z-.6, terra if shop else brick("af7359"), .05)
            if not shop:
                wall.box(x, z+.05, width+.34, .47, .24, bronze, .11)
                wall.box(x+step*.42, z+.4, step*.11, .32, top-z-.22, buff, .04)
            else:
                wall.box(x, top-.65, .48, .52, .84, buff, .12)
                wall.panel(x, top-.54, .15, .55, terra, .41)
        for j in range(count):
            floor = first+j
            lit = (floor*31 + side*19 + i*43 + floor*i*7) % 29 < 5
            sill = z+j*rise+rise*.2
            height = rise*(.68 if shop else .59)
            tint = light if lit else pane
            if m.detail:
                wall.panel(x, sill-.11, width+.12, height+.22, bronze, .10)
                wall.panel(x, sill, width, height, tint, .15)
                wall.panel(x, sill, .13 if shop else .39, height,
                           bronze if shop else clay, .20)
                wall.panel(x, sill+height*.57, width, .095, bronze, .24)
            else:
                wall.panel(x, sill, width, height, tint, .09)


def build(m):
    # The avenue faces local east. The first setback recedes farther on 38th.
    terrace = SHAFT[:6]+[(15.4,14.9),(-17.2,14.9)]+SHAFT[-2:]
    neck = [(15.4,y) if x == 17.3 else (x,9.5 if y == 11.2 else y)
            for x,y in SHOULDER]
    for ring,z,top,first,count in [
        (BASE,0,17,0,4), (BASE,17,61.5,4,12), (terrace,61.5,70.5,16,2),
        (SHAFT,70.5,137.8,18,19), (SHOULDER,137.8,144.8,37,2),
        (neck,144.8,154.9,39,3), (CROWN,154.9,165.7,42,3)
    ]:
        m.prism(ring,z,top-.34,terra if not first else clay,cap=False)
        m.prism(ring,top-.34,top,buff,cap=slate if top != 17 else False)
        for side,wall in enumerate(m.walls(ring)):
            if first < 16 and side not in (1,2):
                continue
            elevation(m,wall,z,top,first,count,side)
    # Projecting entrance canopy and inset bronze doors.
    front = m.walls(BASE)[1]
    front.box(16.3, 0, 4.3, .55, 4, bronze, .12)
    for x in (15.4,17.2):
        front.panel(x,.15,1.6,3.3,glass("526470"),.46)
    front.box(16.3,4,5.6,2.3,.4,bronze,1)
    front.panel(16.3,4.15,5.4,.1,buff,2.2)
    m.box(-1,-5,165.7,9,8,1.4,slate,top=bronze,bottom=False)
    if m.detail:
        for x in (-3,1):
            m.column(x,-5,167.1,1.6,.46,metal("948778"),12,cap=bronze)
