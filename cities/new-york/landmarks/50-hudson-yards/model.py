"""Three stone-framed volumes and a luminous upper cornice at 34th Street."""
from art import ashlar, curtain, glass, metal, rectangle, warm, washed
from architecture import arcade, facade, mechanical

PLACE = dict(name="50 Hudson Yards", at=[-74.00010771, 40.75452941], angle=-28.779,
             group="tower", order=95, detail=84, view=[0, 0, 166.4, 16.5, 58.0, -98],
             anchor=[0, 0, 308.1], replace=[[-0.02, 0.02, 9, 9]])


def build(m):
    granite = ashlar("e5e1d8")
    glasswall = curtain("587891")
    mullion = metal("8196a3")
    arcade(m,rectangle(0,0,93.2,46.1),12.2,granite,warm("425866"),
           bay=7.6,margin=.12)
    for z,top,w,d,n in [(12.2,111.8,93.2,46.1,21),(111.8,210,83.8,42.7,21),
                        (210,296.3,73.6,38,18)]:
        rect = rectangle(0,0,w,d)
        facade(m,rect,z,top,glasswall,mullion,bay=2.05,pier=.115,floors=n,
               belt=.27,cap="b6b8b4")
        for j,side in enumerate(m.walls(rect)):
            count = 3 if j%2 else 6
            for i in range(count+1):
                u = .64+i*(side.length-1.28)/count
                side.box(u,z,1.3,.57,top-z,granite,.24)
            side.box(side.length/2,top-1.5,side.length,.75,1.5,granite,.23)
            if m.detail:
                side.panel(side.length/2,top-5.8,side.length,4,metal("455a6a"),.16)
                for i in range(8):
                    side.panel(side.length/2,top-5.8+.46*i,side.length,.1,mullion,.23)
    crown = rectangle(0,0,73.6,38)
    m.prism(crown,296.3,308.1,glass("a5bbc6"),cap=False)
    m.cap(crown,301,"949a9e")
    for j,wall in enumerate(m.walls(crown)):
        wall.row(3 if j%2 else 6,297.4,8.8,11,washed("c5d8df"))
    m.edge(crown,307.6,.51,washed("fbf5dc"),4)
    mechanical(m,0,0,301,46,16,5.8,mullion,vents=6)
