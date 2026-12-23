"""A concave black glass wall with white marble ends and exposed dark braces."""
from art import ashlar, curtain, glass, metal, rectangle, warm
from architecture import arcade, mechanical, ribbon

PLACE = dict(name="Solow Building", at=[-73.97493568, 40.76383569], angle=-29.248,
             group="tower", order=103, detail=84, view=[0, 0, 110.6, 16.97, 55.0, 60],
             anchor=[0, 0, 204.8], replace=[[-0.02, 0.03, 9, 9]])


def build(m):
    marble = ashlar("edeae1")
    dark = metal("313846")
    glasswall = curtain("304455")
    lobby = rectangle(0,0,74.5,47.2)
    arcade(m,lobby,6.8,marble,warm("4b5059"),bay=6.74,margin=.14)
    levels = [(6.8,25),(10,23.3),(14,21.72),(18,20.4),(23,19.13),
              (28,18.24),(35,17.6),(44,17.28),(54,17.18),(204.8,17.18)]
    for (z,depth),(top,d) in zip(levels,levels[1:]):
        a,b = rectangle(0,0,77,depth*2),rectangle(0,0,77,d*2)
        for j,(w,v) in enumerate(zip(m.walls(a),m.walls(b))):
            if j%2:
                m.quad((*w.a,z),(*w.b,z),(*v.b,top),(*v.a,top),marble)
                continue
            m.quad((*w.a,z),(*w.b,z),(*v.b,top),(*v.a,top),glasswall)
            for u in (1,76):
                m.beam(w.pt(u,z,.18),v.pt(u,top,.18),1.32,marble,4)
            if m.detail:
                for i in range(1,32):
                    u = i*77/32
                    m.quad(w.pt(u-.07,z,.1),w.pt(u+.07,z,.1),
                           v.pt(u+.07,top,.1),v.pt(u-.07,top,.1),dark)
        ribbon(m,a,b,z,top,max(1,round((top-z)/4.1)),dark,.75)
    for s in (-1,1):
        x = 38.58*s
        m.box(x,0,6.8,.24,22.4,195,glass("263543"),bottom=False)
        for j in range(6):
            z = 6.9+j*32.46
            for k in (-1,1):
                m.beam((x+s*.25,k*10.6,z),(x+s*.25,-k*10.6,z+32.46),
                       .69,dark,5)
            m.box(x,0,z,.93,22,1.2,dark)
    rim = rectangle(0,0,77,34.36)
    m.edge(rim,204.5,.42,marble,4)
    m.cap(rim,201.6,"a5a29b")
    mechanical(m,0,0,201.6,30,25,2.7,"777f85",vents=4)
