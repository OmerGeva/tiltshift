"""An octagonal office shaft with a glowing glass lantern above Madison."""
from art import ashlar, curtain, edges, metal, rectangle, warm, washed
from architecture import arcade, facade, mechanical, outline

PLACE = dict(name="383 Madison Avenue", at=[-73.97672773, 40.75547974], angle=-28.964,
             group="tower", order=102, detail=84, view=[0, -1, 123.8, 16.98, 51.0, 80],
             anchor=[0, -1, 229.3], replace=[[-0.1, -0.1, 9, 9]])

SITE = [(31.9, -30.1), (31.9, 24.9), (27.0, 30.1), (-31.9, 30.1), (-31.9, -30.1)]


def build(m):
    stone = ashlar("c4b3a2")
    glasswall = curtain("778c95")
    silver = metal("bdbab0")
    arcade(m,SITE,10.7,stone,warm("6b6865"),bay=6.1)
    facade(m,SITE,10.7,46.8,glasswall,stone,bay=3.33,floors=8,belt=.78,pier=.64)
    for z,top,w,d,cut in [(46.8,62.1,57.4,53.3,3.6),(62.1,87.6,57.4,53.3,13),
                           (87.6,208.8,50.2,46.8,15.1)]:
        plan = outline(rectangle(.2,-.7,w,d),cut)
        facade(m,plan,z,top,glasswall,stone,bay=3.64,pier=.54,
               floors=round((top-z)/4),belt=.56,crown=stone)
        for x,y in plan:
            m.box(x,y,z,1.05,1.05,top-z,stone,bottom=False)
    lamp = outline(rectangle(.2,-.7,42.7,39.4),12.3)
    m.sides(lamp,208.8,lamp,229.3,washed("ffe7b2"))
    for w in m.walls(lamp):
        n = round(w.length/(1.56 if m.detail else 4))
        for i in range(n):
            w.panel(w.length*i/n,208.8,.23,20.5,silver,.17)
        for j in range(1,5):
            w.panel(w.length*.5,208.8+4.1*j,w.length,.18,silver,.11)
    m.edge(lamp,229.15,.21,silver,4)
    mechanical(m,-1,0,208.8,23,21,12.5,"8a9291",vents=3)
    if m.detail:
        for a,b in edges(lamp):
            m.rail([(*a,229.2),(0,0,225),(*b,229.2)],.24,silver,4)
