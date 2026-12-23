"""North building of the Kent waterfront group."""
from art import metal, curtain, pavers, lit, water
from architecture import glass_stack

PLACE = dict(name="416 Kent Avenue",at=[-73.96893657,40.7104038],angle=-8.88,
             order=35,replace=[[-2,2,32,26]],anchor=[4,1,69],
             view=[-6,0,34,17.94,61,128], detail=65)
GLASS = [curtain(s) for s in ("5f849a","7c9fb3","6f97a9","87a9b6")]
FRAME = metal("465e70")
FLOORS = [0]+[4.53+3.05*i for i in range(22)]


def build(m):
    site=[(-31,-20.2),(23.7,-20.2),(26.9,-17.5),(19.1,24.4),
          (-10.7,30),(-14.5,-6.1),(-35.2,-2.6),(-36.3,-18.4),(-31,-18.4)]
    m.prism(site,-4,FLOORS[2],GLASS[0],pavers("c3b8a5"))
    for wall in m.walls(site):
        wall.panel(wall.length/2,4.11,wall.length,.34,FRAME)
        if m.detail:
            wall.row(max(1,round(wall.length/3.4)),.1,4,.24,"cdc8bd")
    # The tower turns the corner of the site, leaving the northern roof open.
    for y,blocks in [
        (-18.78,[(2,6,-30,21,0),(6,10,-28,24,1),(10,14,-34,21,2),
                 (14,17,-31,18,0),(17,20,-26,21,2),(20,22,-26,18,1)]),
        (-9.59,[(2,8,-27,22,1),(8,12,-32,19,0),(12,17,-27,16,1),
                (17,19,-30,19,0),(19,22,-18,16,2)]),
        (-.40,[(2,5,-12,20,1),(5,9,-14,16,2),(9,16,-10,20,3),(16,20,-8,17,1),(20,22,-7,17,0)]),
        (8.79,[(2,8,-8,14,2),(8,13,-4,17,0),(13,17,-7,14,2),(17,22,1,13,1)])]:
        glass_stack(m,y,9.19,FLOORS,blocks,GLASS,FRAME)
    z=FLOORS[22]
    m.box(1,-9,z,27,8.4,2.47,FRAME,top="a4a8a3",bottom=False)
    m.box(7,7,z,9,11,2.16,"7f8585",top="c2ccc8",bottom=False)
    m.box(-18,-8.8,z,6.64,8.12,.18,"d6d0bc",top=water("59bed5"))
    for i in range(6):
        m.tree(i*4.2-8,22.7-i*.4,FLOORS[2],3.8+(.7 if i%2 else 0),"linden")
    if m.detail:
        for i in range(5):
            m.column(4.6*i-9,-9,z+2.47,1.68,.28,"9ca8a8",12,cap="596f78")
        for i in range(3):
            m.box(-29+6.8*i,-6.63,FLOORS[2],4.22,1.17,.65,"6c935a")
        m.box(-32,-13,3.92,8.96,9.22,.27,FRAME)
        m.box(-36.54,-13,3.94,.1,9.11,.16,lit("ffde97"))
        for s in (-1,1):
            m.light(-30,s*15,4.1,10,"ffe2a1")
