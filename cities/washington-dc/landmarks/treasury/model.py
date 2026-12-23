"""Treasury wings joined by the long 15th Street colonnade."""
from art import rectangle, ashlar, warm, washed, metal, glass
from architecture import bays, portico, pillar
from details import hip, flag

PLACE = dict(
    name='Treasury Building',
    at=[-77.03433434, 38.89757866],
    angle=0,
    group='civic',
    order=46,
    detail=62,
    replace=[[1.8, 0.15, 4, 4]],
    view=[-3.73, 0.0, 15.99, 17.62, 52, -57],
)


stone = ashlar("d4cec2")
trim = washed("ece6d9")
roof = metal("979e9d")
windows = ["3c4a54",warm("545a61"),"424f56",warm("3d5260"),"404a51"]


def build(m):
    for sign in (-1,1):
        for x,y,w,d in [(-.35,60.4*sign,75.14,23.32),(26.4*sign,0,21.17,98.43)]:
            plan = rectangle(x,y,w,d)
            bays(m,plan,.81,21.73,stone,trim,windows,bay=4.71,floors=4,cornice=.84,base=-4.8,cap=roof)
            hip(m,x,y,21.73,w,d,2.7,roof)
            if w>d:
                m.box(x,y,24.42,39,7.2,.42,trim,top=glass("89a2a4"))
            else:
                for v in (-27,27):
                    m.box(x,y+v,24.42,6.3,23,.42,trim,top=glass("899fa3"))
        end = m.walls(rectangle(-.35,0,75.14,144.16))[2 if sign==1 else 0]
        portico(end,38,4.37,30,7.6,14.61,8,trim,trim,run=9.24,drop=5.57,
                radius=.82,base=-4.55,roof=roof,double=True)
        m.light(*end.xy(38,6.61),5.2,12,"ffdda9")
    bays(m,(0,0,32,24),.61,19.54,stone,trim,windows,floors=4,sides=[0,2],cap=roof)
    for x in (-9,9):
        m.box(x,0,19.54,8.3,16,2.54,"b4aea1",top="a9abad")
    east = m.walls(rectangle(0,0,73.98,140))[1]
    east.box(70,-4,143.01,6.94,8.18,stone,3.4)
    for j in range(30):
        s = 70+106.7*(j/29-.5)
        pillar(m,*east.xy(s,5.48),4.18,14.82,.78,trim,"f1eada")
    east.box(70,19,142.96,7.22,2.17,trim,3.54,top=roof)
    east.box(70,20.96,143.38,7.94,.84,"e6e1d2",3.6)
    for s in (8.63,131.37):
        east.box(s,4.18,16.3,6.76,14.82,stone,3.42)
        for j in (-1,0,1):
            for z in (5,10.11,15.12):
                east.panel(s+4.9*j,z,2.57,3.32,windows[j],6.94)
    west = m.walls(rectangle(0,0,73.98,144))[3]
    portico(west,72,4.29,29.14,7.21,14.77,8,trim,trim,run=7.83,drop=5.66,base=-4.71)
    flag(m,-27,0,23.2,14.71,.96)
    for y in (-42,-21,0,21,42):
        m.light(41.33,y,4.97,11.16,"ffd39b")
