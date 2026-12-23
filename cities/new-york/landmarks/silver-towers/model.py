"""Two offset glass shafts with silver cheeks framing a garden court."""
from art import curtain, metal, rectangle, turf, warm
from architecture import arcade, facade, mechanical

PLACE = dict(name="Silver Towers", at=[-73.99914766, 40.7607414], angle=-30.095,
             group="tower", order=175, detail=84, view=[12.0, 7.0, 120.0, 16.94, 51.0, 5],
             anchor=[0, 0, 205.1], replace=[[-1.19, 1.1, 9, 9]])

SITE = [(29.1, 24.3), (8.1, 23.4), (8.1, 27.7), (-22.0, 27.7), (-22.0, 0.2), (-38.1, 0.2), (-38.1,
        -16.3), (-34.5, -16.3), (-34.5, -27.7), (-7.2, -27.7), (-7.2, -21.6), (15.3, -21.4), (15.1,
        -5.2), (29.5, -5.0), (29.5, -3.3), (38.0, -3.2), (38.1, 20.4), (33.1, 20.0), (33.0, 22.9),
        (29.2, 22.7)]


def build(m):
    trim, pale = metal("a4b3ba"), metal("c4cdd0")
    arcade(m,SITE,6.8,"9c9287",warm("68757a"),bay=4.3)
    facade(m,SITE,6.8,20,curtain("647f90"),trim,bay=3.8,pier=.66,floors=4,belt=.74)
    green = rectangle(-.2,1,12,21)
    m.prism(green,20,20.35,"a1a796",turf("63966c"))
    if m.detail:
        for y in (-6,1,8):
            for x in (-4.5,4.5):
                m.tree(x,y,20.35,3.7,"oak")
    for x,y in ((-21,-13.3),(21.8,9.6)):
        z = 20
        for width,depth,up,n in ((26.8,25.1,172.5,46),(23.2,22,190.4,5),(20,18,199,3)):
            plan = rectangle(x,y,width,depth)
            facade(m,plan,z,up,curtain("7290a7"),trim,bay=2.4,pier=.18,
                   floors=n,belt=.72,rail=pale,crown=pale)
            for k,w in enumerate(m.walls(plan)):
                if k%2:
                    w.panel(w.length*.2,z,2.7,up-z,pale,.21)
                    w.panel(w.length*.8,z,2.7,up-z,pale,.21)
                elif m.detail:
                    w.panel(w.length/2,z,3,up-z,curtain("557282"),.27)
            z = up
        mechanical(m,x,y,199,16,13,6.1,"93a1a6")
