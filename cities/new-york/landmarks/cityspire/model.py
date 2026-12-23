"""An octagonal stone shaft, descending glass wings and ribbed dome."""
from math import cos, pi, sin
from art import ashlar, circle, curtain, masonry, metal, rectangle, warm, washed
from architecture import arcade, facade, outline

PLACE = dict(name="CitySpire", at=[-73.97984565, 40.76415853], angle=-29.085,
             group="tower", order=159, detail=84, view=[9, 14, 134.9, 17.07, 47.0, 131],
             anchor=[9, 14, 249.8], replace=[[2.83, 12.45, 9, 9]])

SITE = [(34.2, 30.3), (-34.2, 30.3), (-34.2, 6.5), (-19.1, 6.5), (-19.1, 0.1), (11.5, 0.1), (11.4,
        -30.3), (19.3, -30.3), (19.3, 0.1), (34.2, 0.1)]


def build(m):
    pearl, zinc = ashlar("d4cebd"), metal("94a6a6")
    arcade(m, SITE, 12.4, pearl, warm("666766"), bay=5)
    podium = [(34,30),(-34,30),(-34,7),(-19,7),(-19,.3),(34,.3)]
    facade(m, podium, 12.4, 27, masonry("c3b5a3"), pearl, bay=5.1, floors=4, belt=.76)
    plan = outline(rectangle(9,14,24,24),7)
    facade(m, plan, 27, 230, curtain("668292"), pearl, bay=2.66, pier=.64, floors=62,
           belt=.87, crown=pearl)
    for z,up,west,east,depth,n in ((27,96,-24,34,23,18),(96,157.4,-20,33,18.4,19),
                                    (157.4,205.5,-14,31,12,16)):
        for lo,hi in ((west,1),(17,east)):
            wing = outline(rectangle((lo+hi)/2,14,hi-lo,depth),2.9)
            facade(m, wing, z, up, curtain("638599"), zinc, bay=2.63, pier=.14,
                   floors=n, belt=1.13, rail=pearl, crown=pearl)
    for i,(start,rad) in enumerate(((230,10.85),(233.5,9.85))):
        m.column(9,14,start,rad,3.5,pearl,8,phase=pi/8)
    m.dome(9,14,237,9.1,12.8,metal("598482"),n=24,steps=7)
    for k in range(12 if m.detail else 6):
        a = k*pi/(6 if m.detail else 3)
        def rib(j):
            r = 9.16*cos(j*pi/14)
            return 9+r*cos(a),14+r*sin(a),237+12.8*sin(j*pi/14)
        for j in range(7):
            m.beam(rib(j),rib(j+1),.17,washed("bdd9ca"),4)
    m.edge(circle(9,14,9.2,24),237,.29,washed("ffe1ae"))
