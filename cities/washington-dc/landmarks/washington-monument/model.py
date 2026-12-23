"""Two courses of marble beneath a stone pyramidion."""
from math import tau
from art import rectangle, circle, washed, floodlit, ashlar, metal, pavers

PLACE = dict(
    name='Washington Monument',
    at=[-77.03524399, 38.88947692],
    angle=0,
    group='monument',
    order=3,
    detail=62,
    replace=[[-0.01, 0.0, 4, 4]],
    clear=[[0, 0, 85, 85]],
    view=[0.0, 0.0, 89.0, 17.597, 39, -31],
)


marble = floodlit("a39a88")
top = floodlit("ada698")


def build(m):
    # The change in quarry is legible even from across the river.
    for (z,w),(h,d),color in zip([(0,16.77),(45.72,14.87),(53.3,14.56)],
                                 [(45.72,14.87),(53.3,14.56),(152.4,10.46)],
                                 [marble,washed("e9deca"),floodlit("a49d90")]):
        m.sides(rectangle(0,0,w,w),z,rectangle(0,0,d,d),h,color)
    m.prism(rectangle(0,0,10.46,10.46),152.4,169.25,top,roof=rectangle(0,0,.18,.18))
    m.box(0,0,169.24,.22,.22,.075,metal("b9c3c8"))
    for w in m.walls(rectangle(0,0,10.68,10.68)):
        for s in (3.18,7.5):
            w.panel(s,150.2,1.16,1.33,"333c42",.10)
            if m.detail:
                w.panel(s,150.2,.082,1.33,"d5d3c8",.18)
    east = m.walls(rectangle(0,0,16.77,16.77))[1]
    east.panel(8.385,.19,2.65,4.31,"3f4b53",.06)
    if m.detail:
        east.box(8.385,4.43,3.72,.67,.46,marble,.19)
        m.box(9.95,0,-1,3.1,6,3.96,metal("a4a9a8"))
    with m.drape():
        m.cap(circle(0,0,38.5,64),.174,pavers("d9d3c3"))
        m.cap(circle(0,0,32,64),.195,"ede4d3")
        for i,(x,y) in enumerate(circle(0,0,36,50,tau/100)):
            m.column(x,y,.15,.59,.53,ashlar("c2b9a8"),6)
            m.column(x,y,.68,.094,7.1,metal("d9d5c3"),5,.067)
            if m.detail:
                # A few bold strokes stand in for the stripes at this scale.
                for j in range(5):
                    a,b = 7.64-j*.24,7.4-j*.24
                    m.quad((x,y,a),(x+2.25,y+.49,a-.23),(x+2.25,y+.49,b-.23),
                           (x,y,b),"b84440" if j%2==0 else "fff3e9")
                m.quad((x,y-.025,7.64),(x+.97,y+.17,7.54),(x+.97,y+.17,6.84),
                       (x,y-.025,6.94),"344e77")
                if i%5==0:
                    m.light(x,y,1,5,"ffe1b5",True)
    m.box(0,0,-1,17.04,17.04,1.28,marble)
    for x,y in circle(0,0,14,4):
        m.light(x,y,1,17,"ffe8c7")
