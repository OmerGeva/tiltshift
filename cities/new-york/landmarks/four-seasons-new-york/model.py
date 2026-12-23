"""A pale limestone hotel with a stepped profile and octagonal penthouse."""
from art import ashlar, curtain, glass, masonry, rectangle, warm, washed
from architecture import arcade, facade, outline

PLACE = dict(name="Four Seasons Hotel New York", at=[-73.97127102, 40.76229157], angle=-29.174,
             group="tower", order=173, detail=84, view=[-5, -1, 112.9, 17.13, 52.0, -101],
             anchor=[-5, -1, 209.1], replace=[[-2.46, 1.65, 9, 9]])

SITE = [(22.5, 1.9), (22.5, 27.6), (-22.5, 28.7), (-22.5, -28.8), (12.5, -28.7), (12.5, 1.8)]


def build(m):
    stone, pale = ashlar("dacdb5"), ashlar("efe3c9")
    arcade(m, SITE, 13.6, stone, warm("71665a"), bay=5.6, margin=.27)
    low = [(-21.7,-21.8),(12,-21.8),(12,1.8),(9,2),(9,22.6),(-20,22.6)]
    facade(m,low,13.6,22.6,masonry("cbbba2"),pale,bay=4.1,pier=.89,crown=stone)
    z = 22.6
    for width,depth,cut,up,n in ((25,46,5,60,9),(20,38,4.9,106,12),
                                  (20,30,5,174,17),(20,24,4.8,187.8,3),(20,17.6,5,202.7,3)):
        plan = outline(rectangle(-5,-1,width,depth),cut)
        facade(m,plan,z,up,curtain("66777a"),stone,bay=3.3,pier=1.11,floors=n,
               belt=1.74,rail=pale,crown=pale)
        for j,w in enumerate(m.walls(plan)):
            if j%2: continue
            for u in (.76,w.length-.76):
                w.panel(u,z,1.46,up-z,pale,.25)
            if up>180:
                w.panel(w.length/2,z,w.length*.51,up-z,stone,.31)
        z = up
    top = outline(rectangle(-5,-1,10,8),2.9)
    facade(m,top,202.7,209.1,glass("788381"),stone,bay=2.4,pier=.77,crown=washed("ffe3b5"))
