"""Canada’s embassy and the Rotunda of the Provinces."""
from art import rectangle, circle, washed, ashlar, curtain, glass, warm, metal, water
from architecture import facade, pillar, steps, mechanical
from details import hip

PLACE = dict(
    name='Embassy of Canada',
    at=[-77.01838375, 38.89300537],
    angle=0,
    group='civic',
    order=75,
    detail=62,
    replace=[[0.66, 4.98, 4, 4]],
    view=[0.02, -0.1, 14.05, 18.182, 53, -23],
)


stone = ashlar("ccc3b4")
light = washed("f1eade")
panes = curtain("63717a")
copper = metal("6d847f")


def wing(m,plan,top):
    m.prism(plan,-3.58,5.23,stone)
    facade(m,plan,5.23,top,panes,stone,pier=.98,bay=4.08,floors=5,
           rail=stone,belt=1.17,crown=light,cap="a2a39f")
    for w in m.walls(plan):
        w.box(w.length/2,5.11,w.length+.44,.83,.55,light,.18)
        if m.detail and w.length>3:
            n = round(w.length/4.41)
            w.row(n,.38,3.11,2.57,warm("424952"),out=.091)


def build(m):
    wing(m,[(-28.58,-19.31),(-25.87,-24.14),(-4.18,-31.46),(-4.18,23.14),(-28.58,23.14)],24.18)
    wing(m,rectangle(.3,32.77,56.69,21.81),25.21)
    wing(m,[(14.16,-17.48),(28.66,-23.14),(28.66,22.13),(14.16,22.13)],23.44)
    for x,y,w,d,h in [(-16.33,-.88,18.93,35.66,24.18),(0,32.77,46.19,16.38,25.21),
                       (21.41,1.85,11.25,32.17,23.44)]:
        hip(m,x,y,h,w,d,4.38,copper)
    mechanical(m,-16.28,7.13,27.91,8.61,14.27,5.17,"acaba7")
    # Sloped avenue edge and broad stairs leading to the ceremonial court.
    podium = [(-24,-24),(28.68,-43.71),(28.68,-12.51),(13.84,-7.3),(13.84,21.9),
              (-4.26,21.9),(-4.26,-15.37)]
    m.prism(podium,-4.17,1.51,stone,"e1dacb")
    f = m.walls(podium)[0]
    steps(f,28.32,1.51,32.82,5.12,3.62,"c9beb0",count=15,base=-4.61)
    for j in range(8):
        s = 10.11+j*4.11
        pillar(m,*f.xy(s,-4.54),1.51,12.96,.69,stone,light)
    f.box(24.51,14.47,33.13,4.73,1.54,light,-4.23,top=copper)
    m.box(4.63,3.17,1.51,12.81,20.6,.27,"918d82",top=water("688990"))
    # Rotunda of the Provinces. The twelve piers carry an open-sided dome.
    x,y = 20.39,-28.01
    m.column(x,y,1.51,8.14,.76,stone,24)
    for u,v in circle(x,y,6.92,12):
        pillar(m,u,v,2.27,12.58,.68,stone,light)
    m.column(x,y,14.85,8.06,1.59,light,24)
    m.dome(x,y,16.44,7.89,4.56,copper,24,6)
    m.column(x,y,21,.91,.32,glass("94b2bd"),12)
    m.light(x,y,7.32,12.47,"f0c78c")
    for j in (-1,1):
        m.column(-17+5.24*j,-27.38-j*1.93,-2,.116,19.86,metal("a9a698"),7)
