"""Low pink granite galleries and interior fountain court."""
from art import rectangle, ashlar, warm, water, glass, metal, washed
from architecture import steps, pillar
from details import jet, hip, shrub

PLACE = dict(
    name='Freer Gallery of Art',
    at=[-77.02735274, 38.88811322],
    angle=0.88,
    group='museum',
    order=26,
    detail=62,
    replace=[[-0.03, 0.06, 4, 4]],
    view=[0.0, 2.8, 5.81, 18.372, 43, 150.12],
)


pink = ashlar("deb6a5")
cap = "efdbc0"
roof = metal("95a39c")
light = warm("5a5550")


def build(m):
    for x,y,w,d in [(0,17.03,70.19,23.91),(0,-22.48,70.19,14.91),
                    (-22.08,-4.97,26.13,20.12),(22.08,-4.97,26.13,20.12)]:
        m.box(x,y,-3,w,d,14.4,pink,top="bcb4a5")
        m.box(x,y,11.4,w+.55,d+.57,.56,cap,top=roof)
        hip(m,x,y,11.96,w-3.2,d-4.22,1.49,roof)
        count = round(w/14)
        for j in range(count):
            m.box(x+w*((j+.5)/count-.5),y,13.19,8.3,d*.37,.64,"c3b3a1",top=glass("88a19e"))
    for i,wall in enumerate(m.walls(rectangle(0,-.5,70.26,59.12))):
        s = wall.length/2
        wall.box(s,2.23,wall.length+.16,.35,.51,cap,.14)
        wall.box(s,10.28,wall.length+.51,.59,.41,cap,.23)
        for j in range(11):
            p = s+(j-5)*4.85
            if i==2 and abs(j-5)<3:
                continue
            wall.box(p,3.15,3.27,.26,5.7,"c59586",.13)
            wall.panel(p,3.49,2.84,4.81,"dab4a3",.32)
            if m.detail:
                wall.panel(p,1.04,2.04,.89,light,.19)
    front = m.walls(rectangle(0,-.5,70.26,59.12))[2]
    for j in range(-2,3):
        front.arch(35.13+5*j,2.74,3.21,6.34,light,.38,8)
    steps(front,35.13,2.84,27.81,7.12,3.34,cap,count=12,base=-3.17,rails=.72)
    for x in (-10,10):
        m.light(x,31.4,3.65,8,"ffd8a8")
    m.box(0,-5,-2,18.1,20.23,2.28,"b5aa94",top="c7cba0")
    for wall in m.walls(rectangle(0,-5,17.62,19.61)):
        for j in range(5):
            pillar(m,*wall.xy((j+.5)*wall.length/5,-.45),.24,8.54,.36,washed("fff4e0"),cap)
    m.column(0,-5,.28,3.5,.57,"a55d46",20)
    m.column(0,-5,.85,3.14,.03,water("66afae"),20)
    jet(m,0,-5,.9,2.46,width=.14)
    if m.detail:
        for x,y in rectangle(0,-5,11,13):
            shrub(m,x,y,.32,1.65)
