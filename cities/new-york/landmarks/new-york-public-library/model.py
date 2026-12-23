"""The Fifth Avenue portico, twin light courts and a tall reading room."""
from art import ashlar, glass, pavers, rectangle, warm, washed

PLACE = dict(name="New York Public Library", at=[-73.98222085, 40.75319353], angle=-29.037,
             group="landmark", order=90, detail=64, view=[4, 0, 20, 17.96, 44.0, -57],
             anchor=[4, 0, 41.1], replace=[[-2.13, -0.24, 9, 9]])

SITE = [(-43.4, 58.7), (-44.2, -48.6), (-43.3, -48.6), (-43.3, -59.4), (37.7, -59.4), (37.7,
        -14.6), (44.2, -14.6), (44.2, 14.7), (38.0, 14.7), (38.0, 58.8)]


MARBLE = ashlar("efe4cd")
CORNICE = washed("fae8c3")
GLASS = glass("576373")


def pavilion(m, x,y,w,d,top):
    ring = rectangle(x,y,w,d)
    m.prism(ring,8.5,top,MARBLE,"b7b0a5")
    for wall in m.walls(ring):
        n = max(1,round(wall.length/5.1))
        for j in range(n):
            u = (j+.5)*wall.length/n
            wall.arch(u,13,2.8,12,GLASS,.11,7)
            if m.detail:
                wall.panel(u,13,.18,11.8,MARBLE,.15)
                wall.panel(u,21,2.8,.15,MARBLE,.18)
                wall.box(u-2.1,10,.67,.4,17,"dfd4c1",.23)
        wall.box(wall.length/2,top-2,wall.length+.7,1.7,.86,CORNICE)
    m.edge(ring,top,.39,CORNICE,4)


def build(m):
    m.prism(SITE,-3,4.5,MARBLE,pavers("d9d2bd"))
    m.prism(rectangle(-2.9,0,80.7,117.3),4.5,8.5,MARBLE,pavers("d9d2bd"))
    pavilion(m,-28.8,0,29,117,34)
    pavilion(m,24,0,27,117,33)
    pavilion(m,-2,0,25,27.6,34.5)
    for s in (-1,1):
        pavilion(m,-2,s*49.2,25,18.6,31)
        m.box(-1,s*27,8.5,20,23,.45,glass("849ca6"),bottom=False)
    pavilion(m,-35,0,13,91.6,41.1)
    for y in range(-41,42,9):
        m.box(-35,y,41.1,9.5,6.6,.34,glass("84a4b7"),bottom=False)
    m.prism(rectangle(-4,0,47,23),34.5,41.1,"bcbab0",glass("95aeba"),
            rectangle(-4,0,43,3))
    portico = rectangle(39.7,0,7.3,30)
    m.prism(portico,4.5,33.9,MARBLE,"c0b9ac")
    front = m.walls(portico)[1]
    for j in range(3):
        front.arch(5+10*j,4.5,7.27,22,warm("4e5053"),.11,12)
    for y in (-14.3,-5,5,14.3):
        for x in (43.9,45.5):
            m.column(x,y,4.5,.84,22.8,MARBLE,12,.7)
            m.column(x,y,27.3,1.04,1.15,CORNICE,12)
    m.box(44.6,0,28.45,4.6,31,2.2,CORNICE,bottom=False)
    m.box(45.4,0,-1,3.2,30,5.5,MARBLE,bottom=False)
    count = 26 if m.detail else 8
    run = 7.8/count
    for j in range(count):
        m.box(47+(j+.5)*run,0,-1,run,29,5.5-j*4.5/count,
              "d6cbb7",bottom=False)
