"""Pleated limestone and a stepped cap at the head of Wall Street."""
from art import ashlar, curtain, glass, masonry, rectangle, warm, washed
from architecture import arcade, facade, outline

PLACE = dict(name="One Wall Street", at=[-74.01179419, 40.70716279], angle=-26.611,
             group="tower", order=110, detail=84, view=[0.5, 27, 107.6, 17.09, 49.0, -47],
             anchor=[0.5, 27, 199.3], replace=[[0.98, -0.83, 9, 9]])

SITE = [(16.8, 47.7), (15.0, 50.8), (-0.8, 53.2), (-9.2, 53.0), (-12.4, 50.4), (-17.1, -0.6),
        (-12.5, -1.1), (-17.1, -51.4), (17.1, -53.2)]


LIME = ashlar("e2d6bf")
RIM = washed("ffdfae")


def pleats(m,plan,z,top):
    m.prism(plan,z,top,masonry("d6c7ad"),"bcb3a5")
    for w in m.walls(plan):
        bays = max(1,round(w.length/3.25))
        step = w.length/bays
        for j in range(bays):
            u = j*step
            a,b,c = u+.7*step,u+.85*step,u+step
            for left,right,o1,o2 in [(a,b,.08,.56),(b,c,.56,.08)]:
                m.quad(w.pt(left,z,o1),w.pt(right,z,o2),w.pt(right,top,o2),
                       w.pt(left,top,o1),LIME)
            if m.detail:
                w.panel(u+step*.35,top-6,step*.51,4,glass("8d8279"),.19)
        w.panel(w.length/2,top-.6,w.length,.56,RIM,.42)


def build(m):
    arcade(m,SITE,14.5,LIME,warm("726253"),bay=4.61,arch=True)
    facade(m,SITE,14.5,44.2,masonry("d4c6b3"),LIME,bay=3.45,pier=.8,floors=7)
    south = [(-16,-50),(11,-51),(10,-2),(-11,-2)]
    facade(m,south,44.2,54.9,masonry("d9c8b5"),LIME,bay=3.2,pier=.8)
    facade(m,[(-14.5,-39),(8,-40),(9,-2),(-11,-2)],54.9,116,
           masonry("c7b8a3"),LIME,bay=3.3,pier=.81,floors=16)
    facade(m,rectangle(0,-23,26,30),116,124,curtain("8c8b7d"),LIME,bay=3.6,
           pier=.37,crown=RIM)
    north = [(-15.9,-2),(15.7,-2),(15.4,45),(12.6,48),(-9.5,50),(-12.1,47)]
    pleats(m,north,44.2,100)
    for w,d,x,y,z,h in [(25.4,47.9,.2,22.4,100,116),(22.8,42,.14,22,116,130),
                         (21.9,36,.3,23,130,141),(19.9,24,.61,27.4,141,187.2),
                         (16.8,22,.7,27.4,187.2,199.3)]:
        pleats(m,outline(rectangle(x,y,w,d,-.068),3.52),z,h)
    for side in (-1,1):
        m.box(side*5.32,27,197.9,1.82,15,.83,RIM,bottom=False)
