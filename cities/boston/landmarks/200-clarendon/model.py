"""200 Clarendon. The V-shaped reveals run up the short ends of the glass tower."""
from art import rectangle, scale, glass, mirror, warm, metal, lit

PLACE = dict(name="200 Clarendon", group="tower", order=4, at=[-71.07520616,42.34921056],
             angle=20.16,view=[8,3,118,16.75,61,178],
             reflect=[[(6.85,43.34),(-28.98,43.34)]],
             replace=[[0,0,51,60]],detail=38)
GLASS=mirror("468aba")
BLACK="22364b"
FRAME="407393"


def build(m):
    tower=[(10.4,-35.85),(28.14,-35.85),(32.04,-30.42),(34.52,-35.85),(45.97,-35.85),
           (6.85,43.34),(-11,43.34),(-14.74,37.91),(-17.37,43.34),(-28.98,43.34)]
    m.prism(tower,0,240.71,GLASS,cap=FRAME)
    m.edge(tower,240.7,.31,metal("99c1d2"))
    for i,w in enumerate(m.walls(tower)):
        if i in (1,2,6,7):
            w.panel(w.length*.5,.11,w.length,240.6,BLACK)
            continue
        if m.detail:
            for j in range(1,60):
                w.panel(w.length/2,j*4,w.length,.194,"39627e",.082)
            n=round(w.length/3.05)
            for j in range(1,n):
                w.panel(j*w.length/n,.12,.098,240.5,FRAME,.08)
        if w.length>60:
            w.panel(w.length*.5,229.14,54.14,3.52,BLACK,.253)
            w.panel(w.length*.5,225.4,54.14,.39,FRAME,.25)
            w.panel(w.length*.5,.1,w.length,9,glass("2a4753"))
            w.box(w.length*.5,7,27,3,.58,metal("95a9ae"),1)
            if m.detail:
                w.row(9,.28,5.7,2.33,warm("4b7c8b"),(w.length-24)*.5,.22)
    annex=[(-29,-35.85),(10.41,-35.85),(-28.97,43.44)]
    m.prism(annex,0,31.2,GLASS,cap="657780")
    m.edge(annex,31.16,.42,"bdcdd0")
    if m.detail:
        for y in (-26,-16,-6,4):
            m.box(-24,y,31.17,3.35,3.65,2.52,"7f9299")
            m.box(-24,y,33.67,3.6,3.82,.27,"43555e")
    m.cap(scale(tower,.88,8,4),240.93,"597583")
    m.box(10,0,240.81,9,12,1.25,"76959a")
    for x,y,h in ((0,16,12.32),(18,-14,7.57),(22,-19,5.3),(3,18,5.66)):
        m.column(x,y,240.85,.34,h,"9aadb1",6,.2)
        m.column(x,y,240.79+h,.34,.52,lit("ff6c61"),6)
        m.light(x,y,241.1+h,5.4,"ff5243",True)
