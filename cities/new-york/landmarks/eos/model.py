"""EOS, Sixth Avenue between 30th and 31st."""
from art import glass, metal, rectangle, window

PLACE = dict(name="EOS", at=[-73.989855, 40.7477931], angle=-29,
             group="building", view=[-3, 0, 75, 17.65, 51, 130],
             detail=65, replace=[[0, 0, 32, 36]])

LOT = [(-27.71, -30.75), (29.76, -30.68), (28.97, 29.4), (-9.25, 29.16),
       (-9.35, 23.12), (-32.7, 22.57), (-32.62, -3.26), (-33.76, -3.4)]
SILVER = metal("c2ced4")
FRAME = metal("e1e9e9")
STEEL = metal("475865")
ROOM = window("66859a")


def podium(m):
    m.prism(LOT, 0, 22, glass("547284"), cap="89918e")
    for side, wall in enumerate(m.walls(LOT)):
        w = wall.length
        if w < 7 or side in (4, 5, 7):
            wall.panel(w/2, 0, w, 22, metal("808c94"), .08)
            continue
        bays = round(w/3)
        step = w/bays
        for z in (4, 8, 12.7, 17.2, 21.6):
            wall.panel(w/2, z, w, .85 if z < 20 else .4,
                       STEEL if z < 9 else metal("819ba8"), .13)
        for j in range(bays):
            x = step*(j+.5)
            for k, z in enumerate((.3, 5, 9, 13.7, 18.2)):
                if (j*7 + k*3 + side) % 13 < 3:
                    wall.panel(x, z, step-.32, 3.25 if k != 1 else 2.8, ROOM, .08)
            if j % 3 == 0:
                wall.box(j*step, 0, .42, .4, 8.85, STEEL, .15)
            if m.detail:
                for dx in (0, .5):
                    wall.panel(step*(j+dx), 0, .11, 22, SILVER, .21)
        wall.box(w/2, 22, w, .16, 1, glass("a6bfc6"))
        wall.box(w/2, 23, w, .2, .1, FRAME)
    # Entrance hood on 31st and the planted edges of the office terrace.
    m.box(1, 30, 4.6, 10, 2.7, .34, STEEL)
    for x, y, w, d in [(25, 0, 2, 50), (8, -27, 32, 2), (10, 26, 26, 2)]:
        m.box(x, y, 22, w, d, .65, "626d6d", top=False)
        m.box(x, y, 22.65, w, d, .75, "638256", bottom=False)


def build(m):
    podium(m)
    slab = rectangle(-4, -1, 23, 39)
    m.prism(slab, 22, 29, SILVER, cap=False)
    m.prism(slab, 29, 141, glass("7494a8"), cap="8c9ca2")
    for side, wall in enumerate(m.walls(slab)):
        w = wall.length
        bays = (6, 10)[side % 2]
        step = w/bays
        for j in range(bays):
            x = (j+.5)*step
            if j % 4 in (0, 3):
                wall.panel(x, 29, step, 112, glass("57788e"), .07)
            if m.detail:
                for dx in (-.5, 0):
                    wall.panel(x+dx*step, 29, .088, 112, STEEL, .14)
            for k in range(35):
                z = 29 + k*3.2
                occupied = (k*13 + j*23 + side*31 + k*j*3 + k*k) % 53 < 10
                if occupied:
                    wall.panel(x+.89, z+.36, 1.58, 2.45, ROOM, .17)
                # White operable sash next to a tall fixed pane.
                if m.detail and (side % 2 or j not in (2, 3)):
                    wall.panel(x-.86, z+.65, 1.25, 1.89, FRAME, .2)
                    wall.panel(x-.86, z+.8, .97, 1.59, glass("405f75"), .28)
        for k in range(35):
            wall.panel(w/2, 29+k*3.2, w, .16, STEEL, .22)
        wall.panel(w/2, 140.55, w, .45, FRAME, .24)
    # Offset lounge, screen and lift bulkhead leave a lower terrace.
    m.box(-4, -5.5, 141, 23, 30, 3.6, glass("58798c"), top=False, bottom=False)
    m.box(-4, -5.5, 144.6, 23, 30, 6.9, SILVER, top="919da2", bottom=False)
    m.box(-6, -6, 151.5, 8, 7, 4.4, metal("959fa6"), top=SILVER, bottom=False)
    for wall in m.walls(rectangle(-4, -5.5, 23, 30)):
        w = wall.length
        wall.panel(w/2, 144.45, w, .35, FRAME, .14)
        if m.detail:
            wall.row(round(w/1.5), 141, 10.5, .085, metal("85939d"), out=.11)
    for y in (-16, 4):
        m.box(-4, y, 151.5, 12, 4, .8, STEEL, bottom=False)
        if m.detail:
            for x in (-8, -4, 0):
                m.column(x, y, 152.3, 1.45, .3, SILVER, 12)
                m.column(x, y, 152.6, 1.15, .08, STEEL, 12)
