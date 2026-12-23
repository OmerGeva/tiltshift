"""1540 Broadway. Local west faces Times Square."""
from art import curtain, glass, lit, metal, window

PLACE = dict(name="Bertelsmann Building", at=[-73.98482, 40.75806],
             angle=-28.25, group="building", view=[-3, 0, 111, 17.32, 44, 54],
             anchor=[-10, -4, 185], detail=52, replace=[[-1.6, .9, 12, 12]])

steel = metal("9baeb9")
iron = metal("34435a")
deck = "778591"
blue = curtain("40648c")
jade = curtain("60999a")


def skin(m, ring, bottom, top, tint, band, floors):
    m.prism(ring, bottom, top, tint, deck)
    for wall in m.walls(ring):
        w = wall.length
        wall.panel(w/2, top-.55, w, .55, steel, .09)
        if not m.detail:
            continue
        for i in range(floors):
            wall.panel(w/2, bottom+i*3.93, w, .55, band, .09)
        bays = max(1, round(w/2.05))
        for j in range(bays):
            wall.panel((j+.5)*w/bays, bottom, .14, top-bottom, iron, .17)


def podium(m):
    plan = [(-33.7,-29.3),(22.8,-29.3),(22.8,.5),(33.8,.5),
            (33.8,31.2),(-2.1,31.2),(-2.1,25.3),(-33.7,25.3)]
    m.prism(plan, 0, 18.5, iron, deck)
    walls = m.walls(plan)
    for face in (0, 4, 7):
        wall = walls[face]
        n = round(wall.length/3.3)
        wall.row(n, .4, 6.7, wall.length/n-.35,
                 lambda i: (window if i%4==1 else glass)("568492"), out=.12)
        wall.box(wall.length/2, 7.4, wall.length, 1.6, .45, steel)
    # Abstract light boxes wrap the retail frontage.
    for wall, widths, colors in [
        (walls[7], [13, 18, 23.6], ["e56157","406ab4","ce456f"]),
        (walls[0], [17, 18], ["713f83","ec9759"])]:
        x = 0
        for width, color in zip(widths, colors):
            wall.box(x+width/2, 8, width-.2, .9, 11, iron, .4)
            wall.panel(x+width/2, 8.45, width-.9, 10, lit(color), 1)
            x += width
    for wall, s in [(walls[7],44),(walls[0],10)]:
        wall.box(s, 19, 19.8, .9, 10, iron)
        wall.panel(s, 19.6, 19, 8.9, lit("298aaa"), .6)
    entrance = walls[0]
    entrance.panel(42.5, .1, 10, 17.8, glass("80aaaa"), .24)
    entrance.box(42.5, 9, 11, 4, .45, steel, 1.8)
    if m.detail:
        for i in range(6):
            entrance.box(37.5+i*2, 0, .19, .5, 18, steel, .4)
            entrance.box(37.5+i*2, 9.5, .2, 4, .22, iron, 1.8)


def lattice(m):
    posts = [(-24,-6),(-16,-10),(-16,1)]
    for x,y in posts:
        m.column(x,y,163,.48,27,iron,6)
    for i in range(6):
        z = 163+i*4.5
        m.edge(posts,z,.36,steel,4)
        for a,b in zip(posts,posts[1:]+posts[:1]):
            m.beam((*a,z),(*b,z+4.5),.32,iron,4)
            if m.detail:
                m.beam((*b,z),(*a,z+4.5),.23,steel,4)
    m.edge(posts,190,.4,steel,4)
    for x,y in posts[1:]:
        m.beam((x,y,190),(-24,-6,196),.4,iron,5)
    m.column(-24,-6,163,.72,33,steel,8,.46)
    m.column(-24,-6,196,.42,26.5,steel,8,.16)
    m.column(-24,-6,222.5,.28,.5,lit("ff5948"),6)


def build(m):
    podium(m)
    # Joined L-shaped wing and taller shaft, with the glazing changing at 46th.
    wing = [(-9,11),(-5,11),(-5,10),(22.8,10),(22.8,.5),(33.8,.5),
            (33.8,23.6),(-9,23.6)]
    skin(m, wing, 18.5, 131.9, jade, steel, 29)
    shaft = [(-14,-23),(22.8,-23),(22.8,10),(-5,10),(-5,11),(-14,11)]
    skin(m, shaft, 18.5, 167.8, blue, iron, 38)
    # Broad bands of green behind a projecting blue grid on 45th Street.
    front = m.wall(shaft[0], shaft[1])
    for x,w in [(5,4.5),(21,11)]:
        for j in range(6):
            z = 26+j*23.58
            front.box(x,z,w+.7,.55,16.4,iron,.2)
            front.panel(x,z+.4,w,15.6,jade,.61)
            if m.detail:
                for k in range(1,4):
                    front.panel(x,z+.4+k*3.93,w,.36,steel,.74)
    for x in (1.2,9,13.5,29.5,35.5):
        front.box(x,18.5,1.7,.9,152,blue,.3)
    # Broadway prow and its narrow chamfered nose.
    prow = [(-24.5,-6),(-19,-11),(-14,-11),(-14,2),(-19,2),(-24.5,-2)]
    skin(m, prow,18.5,163,jade,iron,37)
    for x,y in prow:
        m.box(x,y,18.5,.45,.45,144.5,steel)
    m.box(-9.5,-4.5,167.8,9,13,4,blue,top=deck)
    m.box(8.9,-6,167.8,27.8,32,4.9,blue,top=deck)
    rim = [(-5,-22),(22.8,-22),(22.8,10),(-5,10)]
    for wall in m.walls(rim):
        wall.box(wall.length/2,172.7,wall.length,.46,3.9,iron)
        if m.detail:
            for j in range(4):
                wall.panel(wall.length/2,173+j*.9,wall.length,.23,steel,.34)
    m.box(5.5,-5,172.7,21,10,3.2,steel)
    if m.detail:
        for x in (0,5,10):
            m.column(x,-5,175.9,2,1,iron,12)
            m.column(x,-5,176.9,1.5,.15,deck,12)
        for x in (0,9,18,27):
            m.box(x,17,131.9,6,5,1.7,steel)
            m.box(x,17,133.6,5,4,.2,iron)
    lattice(m)
