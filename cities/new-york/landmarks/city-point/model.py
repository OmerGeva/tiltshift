"""The retail block, 7 DeKalb and City Tower, south of Brooklyn Point."""
from math import radians
from art import glass, metal, curtain, masonry, rectangle, warm, washed, turf, pavers
from architecture import ribbon
from details import shrub

PLACE = dict(name="City Point",at=[-73.98293390,40.69106623],angle=-2.38,
             order=33,group="building",detail=87,view=[6,0,83,16.88,54,-104],
             replace=[[0,0,13,12]])
BASE = [(-29.45,-76), (2.5,-76.5),(46.9,-1.4),(43.4,.68),(49,9.2),
        (44,20),(46.8,20.8),(33.7,48.9),(24.4,65.8),(6.2,65.3),
        (6.2,68),(-24.6,68),(-24.6,65.1),(-28.3,65.1),(-29.6,-26)]
WEST = [(-28.6,-74.8),(2.4,-75.4),(16.8,-49.2),(4.7,-39.8),
        (-8.3,-49.7),(-28.4,-49.7)]
EAST = [(3.2,-34.7),(26,-37.9),(46.4,-1.8),(40.2,10.4),(19.5,21.8),(3.1,3.3)]
BRONZE = metal("c39963")
FRAME = washed("d1cfb5")
SAGE = metal("789f91")


def apartment(m,plan,top,skin,trim,levels):
    m.prism(plan,28.8,top,skin,"9babad")
    ribbon(m,plan,plan,29.2,top,levels,metal("517383"),.23,.09,far=6)
    for w in m.walls(plan):
        n = max(2,round(w.length/2.62))
        for i in range(n):
            step = w.length/n
            if m.detail:
                w.box(i*step,29.04,.39,.54,top-29,trim,.24)
                if i%4==2:
                    w.panel((i+.49)*step,29.1,step*.82,top-29.2,metal("6d9185"),.21)
            else:
                w.panel(i*step,29.04,.47,top-29,trim,.21)
        w.box(w.length*.5,top-.59,w.length,.7,.67,FRAME,.14)


def build(m):
    m.prism(BASE,-3.5,28.85,metal("939797"),pavers("c4c1ac"))
    for i,w in enumerate(m.walls(BASE)):
        if w.length<5:
            continue
        w.panel(w.length*.5,1.13,w.length,7.88,warm("435468"),.12)
        w.box(w.length*.5,9.1,w.length,1.31,.75,BRONZE,.58)
        if m.detail:
            n = round(w.length/3.8)
            for j in range(n):
                t = (j+.5)*w.length/n
                w.box(t,.3,.38,.59,8.74,"c7bca4",.16)
                w.panel(t,10,w.length/n-.35,17.12,
                        [metal("a77955"),metal("c9965d"),metal("cec6ab")][(i+j*5)%3],.16)
            w.panel(w.length*.5,26.83,w.length,.91,FRAME,.28)
    apartment(m,WEST,87.3,curtain("759b99"),SAGE,19)
    apartment(m,EAST,142.95,curtain("345e6e"),FRAME,36)
    m.box(-13.3,-62.6,87.25,16,14,3.25,metal("a4aba2"),bottom=False)
    m.box(23,-6,142.95,17,21,5.5,metal("8c958f"),radians(-29),bottom=False)
    # The roof garden fills the north and west of this block.
    for x,y,w,d in [(-10.1,41,32,37),(-16,-7,18,49),(14,42,15,32)]:
        m.box(x,y,28.86,w,d,.31,turf("77ac69"),bottom=False)
        if m.detail:
            for i in range(5):
                m.tree(x-w*.36,y+d*(i-2)*.18,29.17,4.55+(i%2)*.94,"oak")
                shrub(m,x+w*.3,y+d*(i-2)*.18,29.17,1.18)
    if m.detail:
        for x,y,z in [(-13,-62,90.6),(24,-6,148.5)]:
            for i in (-1,1):
                m.column(x+i*3.1,y,z,2.12,.83,"6a7475",12)
