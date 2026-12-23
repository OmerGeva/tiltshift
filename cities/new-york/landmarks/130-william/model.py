"""Charcoal arched bays which turn upside down beneath the highest loggias."""
from math import cos, pi, sin
from art import ashlar, brass, curtain, glass, rectangle, warm
from architecture import arcade, facade

PLACE = dict(name="130 William Street", at=[-74.00627419, 40.70913632], angle=-39.780,
             group="tower", order=117, detail=82, view=[5, 0, 135.0, 17.17, 56.0, -105],
             anchor=[5, 0, 230.1], replace=[[2.75, -2.19, 9, 9]])

SITE = [(-13.7, -25.3), (16.0, -22.4), (16.0, 25.3), (-5.2, 23.3), (-2.9, -1.1), (-16.0, -2.3)]


CHARCOAL = ashlar("554e49")
BRONZE = brass("9f7950")


def openings(m,wall,z,top,floors,inverted):
    count = max(1,round(wall.length/4.1))
    width = wall.length/count
    rise = (top-z)/floors
    for j in range(count+1):
        wall.panel(j*width,z,.61,top-z,CHARCOAL,.21)
    for i in range(floors):
        s = -1 if inverted else 1
        level = z+rise*(i+int(not inverted))
        wall.panel(wall.length/2,level-.25,wall.length,.5,CHARCOAL,.15)
        if not m.detail:
            continue
        for j in range(count):
            u = width*(j+.5)
            r = width*.5-.3
            def sample(a):
                return wall.pt(u+r*cos(a),level-s*(.23+r*(1-sin(a))),.16)
            for k in range(4):
                a,b = sample(pi*k/4),sample(pi*(k+1)/4)
                m.quad(a,b,(*b[:2],level),(*a[:2],level),CHARCOAL)
            wall.panel(u,z+i*rise,.105,rise-.3,BRONZE,.11)


def build(m):
    arcade(m,SITE,9.7,CHARCOAL,warm("675443"),bay=5.2,arch=True)
    facade(m,SITE,9.7,21,curtain("4c4c4e"),CHARCOAL,bay=3.9,pier=.72,
           floors=3,belt=.62)
    plan = [(-5.8,-22),(15.6,-21.7),(15.6,22.1),(-4.7,21.9),(-2.5,-1.54),(-5.8,-1.9)]
    m.prism(plan,21,218,curtain("433e3c"),"64605c")
    for w in m.walls(plan):
        openings(m,w,21,177,44,False)
        openings(m,w,177,218,10,True)
    top = rectangle(6.4,0,17.5,28)
    facade(m,top,218,230.1,glass("584d45"),CHARCOAL,bay=1.61,pier=.82,
           cap="776f67",crown=BRONZE)
