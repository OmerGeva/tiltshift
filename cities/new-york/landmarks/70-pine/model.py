"""Tapering limestone fins, a glass beacon and a long needle above Pine Street."""
from math import pi
from art import ashlar, circle, glass, masonry, metal, rectangle, washed
from architecture import arcade, facade, fins, outline, ribbon

PLACE = dict(name="70 Pine Street", at=[-74.00772657, 40.7064739], angle=-39.303,
             group="tower", order=107, detail=84, view=[8, 0, 162, 16.81, 54.0, -105],
             anchor=[8, 0, 290.2], replace=[[-0.24, 0.76, 9, 9]])

SITE = [(39.2, -16.4), (39.2, 18.9), (-39.2, 20.2), (-39.1, 2.9), (-37.2, 2.9), (-36.8, -20.2)]


LIME = ashlar("eddaba")
GOLD = washed("f2d4a5")
WALL = masonry("c8a98a")


def build(m):
    arcade(m,SITE,11,LIME,glass("514638"),bay=4.3)
    facade(m,SITE,11,41,WALL,LIME,bay=3.18,pier=.42,floors=8,crown=GOLD)
    for z,top,x1,x2,d in [(41,49.2,-37,38,34),(49.2,57,-36,34,31),
                          (57,70.2,-36,34,27.5),(70.2,89,-35,31,22.3),
                          (89,106.4,-34,28,18.9),(106.4,122.8,-33,22,13.1)]:
        plan = outline(rectangle((x1+x2)/2,0,x2-x1,d),2.32)
        facade(m,plan,z,top,WALL,LIME,bay=3.32,pier=.45,crown="e2c190")
    tower = outline(rectangle(8,0,32.8,31),6.1)
    facade(m,tower,57,201,WALL,LIME,bay=2.87,pier=.44,floors=37,belt=.17)
    for j,w in enumerate(m.walls(tower)):
        n = 3 if w.length>14 else 1
        for i in range(n):
            u = (i+.5)*w.length/n
            w.box(u,74,.93,1.5,137 if n==1 else 149,LIME,.37)
            if m.detail:
                w.panel(u,75,.27,125,"b39279",1.17)
    for z,top,w,d,chamfer in [(201,212,30.3,27.8,5.2),(212,223,26,24,5.8),
                              (223,231,23,21,4),(231,236,20.4,17.5,3.3),
                              (236,245,15.5,14.2,2.4),(245,251.8,11.4,9,1.9)]:
        rim = outline(rectangle(8,0,w,d),chamfer)
        facade(m,rim,z,top,masonry("d3b396"),LIME,bay=2.2,pier=.52,crown=GOLD)
        for x,y in rim:
            m.column(x,y,z,.61,top-z+2.3,GOLD,4,.37)
    for z,top,r,q in [(251.8,260.6,4.5,3.5),(260.6,269.6,3.5,1.4)]:
        base,neck = circle(8,0,r,8,pi/8),circle(8,0,q,8,pi/8)
        m.prism(base,z,top,washed("fce5bf"),roof=neck)
        fins(m,base,neck,z,top,metal("9b845e"),.21)
        if m.detail:
            ribbon(m,base,neck,z,top,5,metal("907f71"),.15,.07)
    m.column(8,0,269.6,.72,20.6,metal("b59f80"),8,.14)
    m.light(8,0,266,10,"ffe2b9",True)
