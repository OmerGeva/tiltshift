"""The Atelier, West 42nd Street. Local x follows the street eastward."""
from art import glass, metal, window, warm, leaf, pavers

PLACE = dict(name="The Atelier", at=[-73.99965015, 40.76178182], angle=-28.9,
             group="building", view=[22, -11, 77, 17.48, 50, 245],
             detail=105, replace=[[1.3, 2.4, 9, 8]])

silver = metal("d4dbd8")
frame = metal("98afb6")
steel = metal("435866")
blue = glass("508398")
deep = glass("31566c")
slab = (146 - 14.4) / 43


def facade(m, a, b, bays, side, pale=False):
    wall = m.wall(a, b)
    w = wall.length / bays
    wall.panel(wall.length/2, 14.4, wall.length, 131.6,
               frame if pale else blue, 0)
    for floor in range(43):
        z = 14.4 + floor*slab
        if m.detail:
            wall.panel(wall.length/2, z, wall.length, .32,
                       silver if pale else steel, .06)
        for bay in range(bays):
            seed = floor*101 + bay*37 + side*539
            key = ((seed * 2654435761) ^ (seed*seed >> 3)) % 113
            lit = key < 19
            if not lit and not m.detail:
                continue
            tint = (warm("7094a4") if key < 12 else window("779eac")) if lit else (
                deep if key % 4 == 0 else glass("477589") if pale else glass("6293a3"))
            x = (bay+.5)*w
            width = w - (.47 if pale else .12)
            wall.panel(x, z+.47, width, 2.15 if pale else 2.44, tint, .09)
            if m.detail:
                wall.panel(x+.12*w, z+.47, .085, 2.2, steel, .16)
                if pale and bay % 2 == 0:
                    wall.panel(x+.24*w, z+.12, .66, .24, steel, .12)


def balconies(m, end, floor):
    # Thin L-shaped gallery decks return around both corners of one end.
    x = -4.4 if end < 0 else 49.4
    for f in (floor, floor+2):
        z = 14.4 + f*slab
        for sign in (-1, 1):
            y = -11 + sign*9.05
            m.box(x-end*5.4, y, z, 14.4, 2.1, .32, silver, top=frame)
            m.box(x-end*16.8, y, z+.05, 8.4, 2.1, .22, frame)
            m.box(x+end*.85, -11+sign*5.5, z+.02, 1.9, 5, .28, silver)
            if m.detail:
                m.box(x-end*5.4, y+sign*.93, z+.32, 14.3, .12, .85, blue)
                m.box(x-end*5.4, y+sign*.93, z+1.17, 14.3, .14, .09, silver)


def podium(m):
    plan = [(-27.6,-22), (4.7,-22), (4.7,-23.2), (58.3,-23.2),
            (58.3,-1.8), (35.7,-1.8), (35.7,7.4), (-1.4,7.4),
            (-1.4,17.3), (-27.6,17.3)]
    m.prism(plan, 0, 14.4, deep, cap=pavers("c3c3b8"))
    m.box(-20.8, 27.4, 0, 38.8, 20.2, 11.2, frame, top="959e9e", bottom=False)
    m.box(-33.9, 12.35, 0, 12.6, 9.9, 7, steel, bottom=False)
    for i, wall in enumerate(m.walls(plan)):
        if wall.length < 3:
            continue
        n = round(wall.length/3.4)
        for z in (6, 10, 13.8):
            wall.panel(wall.length/2, z, wall.length, .54, silver, .1)
        for j in range(n):
            x = (j+.5)*wall.length/n
            wall.panel(x, .35, wall.length/n-.26, 5.5,
                       window("7597a1") if (i+j)%5 == 0 else blue, .13)
            if m.detail:
                wall.panel(x, 6.6, wall.length/n-.36, 3.3, blue, .1)
                wall.panel(x, 10.6, wall.length/n-.36, 3, blue, .1)
    m.box(14,-25,4.6,12,4,.35,silver,top=blue)
    if m.detail:
        for x in (9,14,19):
            m.beam((x,-26.8,4.9), (x,-23.2,8), .065, steel)
    m.box(-7.9,8,14.4,6.2,6.5,3.8,frame,bottom=False)
    m.box(-26,-12.5,14.4,3.1,6,2.6,steel,bottom=False)
    m.box(-21,36,11.2,5.6,3,3,frame,bottom=False)
    for x in (-23,-14):
        for y in (-16,-6,4,12):
            m.box(x,y,14.4,5,4,.5,silver,bottom=False)
            m.box(x,y,14.9,4.7,3.7,.85,leaf("64864b"),bottom=False)
    m.box(17,3,14.4,32,5,.12,leaf("649361"),bottom=False)


def build(m):
    podium(m)
    for i, y in enumerate((-19.2, -2.8)):
        xs = [-4.4, 8.1, 37.4, 49.4]
        if i:
            xs.reverse()
        for j in range(3):
            outer = y if j != 1 else y + (1 if i else -1)
            facade(m, (xs[j],outer), (xs[j+1],outer), (5,11,5)[j], i*3+j, j==1)
            if j != 1:
                x = xs[1 if j == 0 else 2]
                m.box(x, (outer+y)/2 + (.5 if i else -.5), 14.4,
                      .24, 1.08, 131.6, silver, bottom=False)
    facade(m, (49.4,-19.2), (49.4,-2.8), 7, 6)
    facade(m, (-4.4,-2.8), (-4.4,-19.2), 7, 7)
    for i in range(4):
        balconies(m, -1 if i%2==0 else 1, 7+i*10)
    roof = [(-4.4,-19.2),(8.1,-19.2),(8.1,-20.2),(37.4,-20.2),
            (37.4,-19.2),(49.4,-19.2),(49.4,-2.8),(37.4,-2.8),
            (37.4,-1.8),(8.1,-1.8),(8.1,-2.8),(-4.4,-2.8)]
    m.cap(roof,146,"97a7a9")
    crown = [(8.1,-17),(25.8,-17),(25.8,-10.2),(37.5,-10.2),
             (37.5,-4.8),(8.1,-4.8)]
    m.prism(crown,146,156.3,blue,cap=frame)
    m.box(31.65,-13.6,146,11.7,6.8,4.9,deep,top="aab4b3",bottom=False)
    for wall in m.walls(crown):
        for z in (150.9,155.8):
            wall.panel(wall.length/2,z,wall.length,.45,silver,.12)
        if m.detail:
            wall.row(round(wall.length/1.5),151.5,4,.14,steel,out=.12)
    if m.detail:
        for x in (12, 18, 24):
            m.box(x,-10,156.3,4,5,.22,steel,bottom=False)
            for offset in (-1, 1):
                m.column(x,-10+offset,156.52,.84,.13,frame,10)
        m.box(31.65,-16.8,150.9,11.7,.25,1.1,frame,bottom=False)
    for x in (1.8,43.5):
        m.box(x,-11,146,12.1,16.6,.38,silver,bottom=False)
        m.box(x,-11,146.38,11.5,16,.9,blue,top="a3b1ae",bottom=False)
