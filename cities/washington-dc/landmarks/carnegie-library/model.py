"""Carnegie Library’s Beaux-Arts marble facade."""
from art import rectangle, ashlar, warm, washed, glass, metal
from architecture import bays, steps, pillar
from details import hip, sash, roundel

PLACE = dict(
    name='Carnegie Library at Mount Vernon Square',
    at=[-77.02294513, 38.90263064],
    angle=0.48,
    group='landmark',
    order=86,
    detail=62,
    replace=[[-0.03, -2.4, 4, 4]],
    view=[0.0, 0.37, 7.71, 19.018, 48, -24.48],
)


marble = ashlar("ede5d8")
base = "c7bba5"
trim = washed("f4e8ce")
glasswork = warm("4a5658")
copper = metal("84a097")


def build(m):
    wings = rectangle(0,-5.98,67.61,17.91)
    m.prism(wings,-2.3,3.37,base)
    m.prism(wings,3.37,13.07,marble,copper)
    for wall in m.walls(wings):
        c = wall.length/2
        n = round(wall.length/5.56)
        for z in (3.35,11.87,12.99):
            wall.box(c,z,wall.length+.76,.87,.49,trim,.17)
        for j in range(n):
            s = (j+.5)*wall.length/n
            sash(wall,s,4.31,3.18,6.54,glasswork,trim)
            wall.panel(s,1.05,2.57,1.61,"616566",.13)
            if m.detail and j:
                wall.box(s-wall.length/n*.5,3.84,.64,.58,7.94,marble,.24)
    hip(m,0,-5.98,13.12,68.37,18.78,3.64,copper)
    bays(m,(0,9.91,29.31,15.78),3.51,14.02,marble,trim,glasswork,bay=4.66,
         floors=2,arch=True,cap=copper)
    hip(m,0,9.91,14.02,29.84,16.18,3.51,copper)
    m.box(0,-6.04,12.02,24.56,17.51,4.89,marble,top="b1b9b7")
    m.box(0,-5.56,16.91,18.71,10.18,1.32,copper,top=glass("94b6c2"))
    if m.detail:
        for j in range(-5,6):
            m.box(j*1.62,-5.56,18.23,.14,10.15,.12,trim)
    south = m.walls(wings)[0]
    c = south.length/2
    south.box(c,-2.21,24.33,1.65,19.11,marble,.89)
    south.box(c,15.98,25.11,2.83,1.01,trim,1.38)
    for j in range(4):
        pillar(m,*south.xy(c+(j-1.5)*5.33,2.01),3.41,9.27,.56,marble,trim)
    for j in range(-1,2):
        u = c+5.33*j
        south.arch(u,3.41,4.02,7.91,"beaa8f",1.89)
        south.arch(u,3.41,3.41,7.45,glasswork,2.04)
        south.panel(u,3.41,.14,5.74,trim,2.21)
        roundel(south,u,14.27,.81,"d8c9b5",trim,2.03,.22)
        m.light(*south.xy(u,4.87),5.17,6.54,"ecc180")
    steps(south,c,3.38,19.67,7.71,3.58,base,count=17,out=1.76,rails=1.18)
    north = m.walls(rectangle(0,9.91,29.31,15.78))[2]
    steps(north,14.66,3.51,12.63,7.34,3.11,base,count=15,rails=.74)
