"""Brick piers and a projecting comb of metal above Carnegie Hall."""
from art import ashlar, masonry, metal, rectangle, warm, washed
from architecture import arcade, facade

PLACE = dict(name="Carnegie Hall Tower", at=[-73.9795902, 40.7648659], angle=-29.179,
             group="tower", order=160, detail=84, view=[0, 0, 124.7, 17.09, 50.0, 132],
             anchor=[0, 0, 230.9], replace=[[-0.01, 0.04, 9, 9]])

SITE = [(8.3, 30.8), (-8.3, 30.8), (-8.3, -30.8), (8.3, -29.9)]


def build(m):
    sand, copper = ashlar("c09871"), metal("637470")
    arcade(m, SITE, 8.3, "a96749", warm("634b42"), bay=4.7, margin=.35, arch=True)
    facade(m, SITE, 8.3, 29.3, masonry("af6847"), sand, bay=3.9, floors=6, belt=.62, crown=sand)
    plan = rectangle(0,.5,16.4,42.5)
    z = 29.3
    for top,shade,n in ((130,"b6704c",28),(142,"906a55",3),(205,"b87c57",18),
                        (224,"86614d",5),(230.9,"b58b6b",2)):
        facade(m, plan, z, top, masonry(shade), ashlar("c88c65"), bay=4, pier=.65,
               floors=n, belt=.36, rail="d5a776", crown=sand)
        z = top
    for k in (0,1,2):
        w = m.walls(plan)[k]
        for y in (229.2,230.7):
            m.beam(w.pt(-.5,y,1.2), w.pt(w.length+.5,y,1.2), .21, copper)
        count = round(w.length/(1.5 if m.detail else 3))
        for i in range(count+1):
            u = i*w.length/count
            m.beam(w.pt(u,226.6), w.pt(u,230.9,1.68), .17, copper)
            if m.detail:
                m.beam(w.pt(u,230.7), w.pt(u,230.7,1.65), .12, washed("dab789"))
