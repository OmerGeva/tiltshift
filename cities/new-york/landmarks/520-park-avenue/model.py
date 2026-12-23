"""A limestone campanile with bay windows and four raised corner piers."""
from art import ashlar, curtain, glass, metal, rectangle, warm, washed
from architecture import arcade, facade

PLACE = dict(name="520 Park Avenue", at=[-73.9700238, 40.76403084], angle=-28.831,
             group="tower", order=158, detail=84, view=[0, 0, 128.6, 16.92, 49.0, -46],
             anchor=[0, 0, 238.1], replace=[[0.05, -0.12, 9, 9]])

SITE = [(-9.2, -10.4), (9.2, -10.4), (9.1, 10.4), (-9.0, 10.1)]


def build(m):
    stone, shadow = ashlar("e4d7bb"), ashlar("cbbea4")
    arcade(m, SITE, 9, stone, warm("67635e"), bay=5, margin=.32, arch=True)
    plan = rectangle(0,0,18.2,20.3)
    facade(m, plan, 9, 210.2, curtain("7a8485"), stone, bay=3.26, pier=1.16,
           floors=46, belt=1.44, crown=stone)
    for j,w in enumerate(m.walls(plan)):
        for u in (.76,w.length-.76):
            w.panel(u,9,1.52,201.2,stone,.27)
        for z in (21,86,166.4,208):
            w.box(w.length/2,z,w.length+.3,.51,.81,shadow,.24,top=stone)
        if j==3: continue
        u = w.length/2
        oriel = [w.xy(u-3.5), w.xy(u-2.4,1.03), w.xy(u+2.4,1.03), w.xy(u+3.5)]
        facade(m, oriel, 21, 166.4, curtain("637982"), stone, bay=2.3, pier=.39,
               floors=33, belt=1.16, sides=(0,1,2), cap=stone)
        if j==2:
            for i in range(7):
                z = 174.6+i*4.41
                w.box(u,z,9.3,1.64,.34,stone,.75)
                w.panel(u,z+.34,9.3,.89,metal("a89f8a"),1.47)
    head = rectangle(0,0,15.9,17.8)
    facade(m, head, 210.2, 217, glass("626c6e"),stone,bay=3.8,pier=1.33,crown=stone)
    for w in m.walls(head):
        for u in (.74,w.length*.33,w.length*.67,w.length-.74):
            w.box(u,217,1.49,1.38,17.3,stone,-.6)
        w.box(w.length/2,232.1,w.length,1.6,2.25,washed("e5c694"),-.56)
    m.box(0,0,217,10,11,11.5,"a6977d",bottom=False)
    for x in (-7.1,7.1):
        for y in (-8,8):
            m.box(x,y,234.3,1.72,1.72,3.8,stone,bottom=False)
