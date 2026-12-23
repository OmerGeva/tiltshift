"""A ribbed limestone slab climbing out of a block of low broadcast studios."""
from art import ashlar, curtain, glow, metal, pavers, rectangle, warm, washed
from architecture import arcade, facade, mechanical

PLACE = dict(name="30 Rockefeller Plaza", at=[-73.97965853, 40.75916129], angle=-29.290,
             group="tower", order=80, detail=98, view=[38, 0, 139.9, 16.72, 57.0, 75],
             anchor=[38, 0, 259], replace=[[0.3, 0.74, 9, 9]])

SITE = [(-60.5, 29.9), (-60.5, 23.1), (-81.4, 23.1), (-81.4, -29.9), (-61.4, -29.9), (-61.4,
        -27.3), (79.6, -27.3), (79.6, -15.1), (81.4, -15.1), (81.4, 17.2), (79.6, 17.2), (79.6,
        29.9)]


LIME = ashlar("e7d9bf")
GOLD = washed("f7ce85")
BAY = curtain("605f5e")


def slab(m, shape, z, h, levels):
    # Dark, continuous narrow valleys between the limestone piers.
    facade(m, shape, z, h, BAY, LIME, bay=3.07, pier=1.46,
           floors=levels, belt=.92, rail="a08b76", crown=GOLD, cap="bfad97")
    for w in m.walls(shape):
        for end in (1, w.length-1):
            w.box(end, z, 2.1, .76, h-z, LIME, .27)
        if m.detail:
            count = round(w.length/6.14)
            for j in range(1,count):
                w.box(w.length*j/count, z, .76, .51, h-z+.41, LIME, .33)


def build(m):
    arcade(m, SITE, 11.6, LIME, warm("624f3c"), bay=5.5, margin=.32)
    slab(m, rectangle(-13,0,133,45), 11.6, 45.2, 8)
    slab(m, rectangle(-68,0,24,43), 45.2, 63.4, 4)
    m.box(-44,0,45.2,23,42,1.8,"c0ab97",bottom=False)
    slab(m, rectangle(66,0,27,46), 11.6, 45.2, 8)
    for lower,top,x,width,depth,floors in [
            (45.2,91,32,94,40,12), (91,133,34,88,37,11),
            (133,180,37,81,33,12), (180,231,39,76,30,13),
            (231,245,40,70,25,4), (245,253,39,66,20,2)]:
        slab(m, rectangle(x,0,width,depth),lower,top,floors)
    for z,w,d,top in [(253,61,14,256.8),(256.8,58,8.3,259)]:
        ring = rectangle(39,0,w,d)
        m.prism(ring,z,top,LIME,pavers("e1cead"))
        m.edge(ring,top-.31,.33,GOLD,4)
        if m.detail:
            m.edge(ring,top+1,.12,metal("d6e2e6"),4)
            for wall in m.walls(ring):
                for j in range(round(wall.length/2)):
                    wall.box(2*j,top,.09,.09,1,"cad5d7")
    for x in (9,39,68):
        m.column(x,0,259,.33,4.3,metal("858886"),8,.2)
        m.column(x,0,263.3,.18,1.3,glow("ffc584"),8)
    if m.detail:
        for y in (-15,15):
            for x in (-51,-36,-23):
                mechanical(m,x,y,47,8,9,2,"807974",vents=1)
