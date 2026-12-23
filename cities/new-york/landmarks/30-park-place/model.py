"""A pale limestone tower stepping up from its hotel base to a split crown."""
from art import ashlar, glass, masonry, rectangle, warm, washed
from architecture import arcade, facade, mechanical, outline

PLACE = dict(name="30 Park Place", at=[-74.00915341, 40.71283884], angle=-30.184,
             group="tower", order=120, detail=84, view=[0, 0, 159.0, 16.88, 55.0, -105],
             anchor=[0, 0, 282.2], replace=[[0.11, 0.0, 9, 9]])

SITE = [(18.4, 22.1), (-15.4, 22.1), (-18.4, 18.8), (-18.4, -18.7), (-15.4, -22.1), (18.4, -22.1)]


LIME = ashlar("ebd7b9")
GOLD = washed("ffe3ac")
STONE = masonry("d7c0a3")


def build(m):
    arcade(m,SITE,9.1,LIME,warm("665146"),bay=4.7,arch=True)
    facade(m,SITE,9.1,76.1,STONE,LIME,bay=3.22,pier=.6,floors=20,
           belt=.25,crown=GOLD)
    for z,h,w,d,ch in [(76.1,84.1,35.1,40.1,3),(84.1,200.6,32.8,35.1,3.7),
                       (200.6,230.3,29.3,31.5,3.1),(230.3,253.2,24.5,28.2,2.6),
                       (253.2,267.5,20,24.2,2.4),(267.5,278,17.9,18.1,1.82)]:
        plan = outline(rectangle(-.2,.6,w,d),ch)
        facade(m,plan,z,h,STONE,LIME,bay=3.11,pier=.48,
               floors=round((h-z)/3.49),belt=.19,crown=GOLD)
        for wall in m.walls(plan):
            if wall.length<8:
                wall.panel(wall.length/2,z,wall.length,h-z,LIME,.32)
                continue
            for u in (1.2,wall.length-1.2):
                wall.box(u,z,.84,.91,h-z+.39,LIME,.34)
            if z>=230:
                n = round(wall.length/4)
                for i in range(n):
                    x = (i+.5)*wall.length/n
                    wall.panel(x,h-7.21,1.83,6,glass("656262"),.39)
                    if m.detail:
                        wall.panel(x,h-7.21,.19,6,GOLD,.48)
    for side in (-1,1):
        m.box(side*5.68,.6,278,4.6,14.4,4.2,LIME,top=GOLD,bottom=False)
    mechanical(m,0,.6,278,5.8,9,2.1,"a49480",vents=1)
