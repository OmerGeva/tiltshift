"""The south tower, with the High Line running beneath the 60-foot opening.
The angled top and articulated shoulder counterbalance 30 Hudson Yards.
"""
from art import glass, curtain, metal, lit, warm, washed, rectangle
from skyline import tower, crown, SILVER, GLINT, CHARCOAL
from architecture import fins, ribbon

PLACE=dict(name="10 Hudson Yards",at=[-74.00137152,40.75256821],angle=-29,order=53,group="tower",
           view=[-2,0,161,16.11,62,-27],replace=[[-18,5,87,47]],detail=54)
BLUE=curtain("3879a0")
AQUA=curtain("558ca2")
DARK=glass("245271")
ICE=metal("c4dce8")
STONE="dbd5c8"


def build(m):
    # A folded seven-storey office base above a glazed corner atrium.
    base=[(-66.8,6.64),(-52.8,-20.94),(21.8,-20.94),(21.8,27.31),
          (17.4,27.31),(17.4,32.01),(-54.1,32.01),(-54.1,10.88)]
    m.prism(base,27.6,55.8,DARK,cap="a7b7bb",bottom=True)
    m.prism([(-54.1,2.5),(-44.6,-9.1),(21,-9.1),(21,26.87),(17.31,31.88),(-54.1,31.88)],
            -3,27.65,glass("477689"))
    low=rectangle(-.5,3.14,44.1,46.68)
    high=[(-15,-20.24),(20.48,-20.24),(20.48,19.36),(-20.34,19.36)]
    tower(m,low,high,26.61,241.42,BLUE,False,SILVER,46,metal("3b6886"))
    bronze=metal("aa7848")
    wing=rectangle(-33.2,8.51,40.71,40.24)
    balcony=rectangle(-21.4,9.94,23.52,33.92)
    tower(m,wing,balcony,26.73,195.44,AQUA,"98aebd",ICE,33,CHARCOAL)
    podium=rectangle(-28.1,-3.44,47,34.8)
    left=rectangle(-27.1,-3.24,43,33.15)
    tower(m,podium,left,51.29,109.25,curtain("679ab0"),"9daeb7",SILVER,11,CHARCOAL)
    m.prism(high,241.42,241.77,DARK,False)
    crown(m,high,243.33,[257.25,269.14,251.45,272.25],CHARCOAL,glass("44819d"),4)
    if not m.detail:return
    # The tall, recessed south-facing atrium with diagonal supports.
    w=m.wall((-52.7,-20.97),(21.74,-20.97))
    w.box(34.68,27.3,21.44,1.72,65.01,DARK,.62)
    w.panel(34.68,31,20.2,58.32,warm("6a8b91"),1.52)
    for i in range(14):
        w.panel(34.68,31.13+i*4.37,20.55,.23,ICE,1.66)
    for x in (24.2,45.2):
        m.beam(w.pt(x,27.38,1.71),w.pt(x,92.1,1.71),.46,SILVER,6)
    for i in range(3):
        x=23.91+10.65*i
        m.beam(w.pt(x,27.6,1.88),w.pt(x+(1 if not i else -1)*10.16,84,1.88),.237,bronze,5)
    for i in range(5):
        x=49.4+i*5.48
        m.beam(w.pt(x,-2.31,-5.5),w.pt(x-1.91,27.64,-2.2),1.03,STONE,4,2.3)
    for y in (4.2,10.2,16.2,22.2,28.2):
        m.beam((-57,y,-1.9),(-54.4,y,27.8),.94,STONE,5,2.1)
    # Lit underside of the public passage.
    for i in range(8):
        m.box(-22,-10.5-i*1.25,27.41,59,.88,.21,bronze)
        m.box(-22,-10.56-i*1.25,27.37,57,.083,.08,lit("fddca4"))
    for x in [-56,-32,-4,11]:
        m.light(x,-16,25.8,24,"ffb460")
    for j in range(4):
        m.box(-28+j*4.5,2,195.46,3.8,7.7,2.72,CHARCOAL,top="859aa3",bottom=False)
    m.column(13.4,11.3,243.33,.35,29.37,SILVER,7,.133)
    m.column(13.4,11.3,272.67,.19,.24,lit("ff5e4a"),6)
