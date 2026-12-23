"""A bronze frame, amber glazing and a low stepped wing at Park Avenue."""
from art import brass, curtain, metal, rectangle, warm
from architecture import facade

PLACE = dict(name="Seagram Building", at=[-73.9720043, 40.75839647], angle=-28.642,
             group="tower", order=101, detail=84, view=[-12, 0, 86.6, 17.22, 52, 80],
             anchor=[-12, 0, 160.4], replace=[[2.55, 0.18, 9, 9]])


def build(m):
    frame = metal("714d37")
    bronze = brass("926843")
    amber = curtain("725e53")
    slab = rectangle(-12.1,0,34.9,43.2)
    m.prism(rectangle(-12.1,0,28.8,37.3),-3.5,8.5,warm("7c543c"))
    for w in m.walls(slab):
        bays = round(w.length/7.7)
        for i in range(bays):
            w.box((i+.5)*w.length/bays,-3,.87,.87,11.5,frame,-.48)
    m.prism(slab,8.5,9.2,frame,bottom=True)
    facade(m,slab,9.2,149.2,amber,frame,bay=1.48,pier=.25,floors=35,
           belt=1.17,rail=metal("493a32"))
    for w in m.walls(slab):
        for i in range(6):
            w.panel(.22+(w.length-.44)*i/5,9.2,.39,140,bronze,.22)
    facade(m,slab,149.2,160.4,metal("433733"),frame,bay=.86,
           pier=.24,cap="7c756d",crown=bronze)
    for y,d,top in [(0,26.2,43.5),(-21.5,16.8,22.5),(21.5,16.8,22.5)]:
        wing = rectangle(17.55,y,24.4,d)
        facade(m,wing,-3.5,top,amber,frame,bay=1.6,pier=.19,
               floors=round(top/4),belt=.86,crown=bronze,sides=(0,1,2))
    if m.detail:
        for j in range(4):
            m.column(-21,-11+7.3*j,160.4,2.6,.47,"4e4947",14)
