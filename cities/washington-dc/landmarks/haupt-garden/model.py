"""Haupt Garden parterre between the two museum entrances."""
from math import pi, sin, cos
from art import rectangle, circle, pavers, ashlar, glass, metal, washed, warm, water
from architecture import bays, steps
from details import hip, bench, jet, lamp

PLACE = dict(
    name='Enid A. Haupt Garden and Museum Pavilions',
    at=[-77.02598526, 38.88814977],
    angle=0,
    group='park',
    order=38,
    detail=62,
    replace=[[41.15, -20.2, 4, 4], [-41.23, -20.21, 4, 4], [40.89, -36.49, 4, 4], [-41.14, -36.31, 4, 4]],
    clear=[[0, 0, 124, 73]],
    area=[[-62, -38], [62, -38], [62, 37], [-62, 37]],
    view=[0.0, 0.0, 4.8, 18.054, 42, -22],
)


brick = pavers("cb9680")
green = "508347"
stone = ashlar("d7c1a3")
cap = washed("ead8b4")
copper = metal("64918a")


def parterre(m):
    # Symmetrical parterre, with a low scrolling hedge around warm flower beds.
    for a in (-1,1):
        for b in (-1,1):
            x,y = a*9.84,b*12.19
            m.box(x,y,.54,15.43,18.83,.31,green,top="749548")
            m.box(x,y,.85,13.58,16.82,.073,"adb964")
            for j in (-1,1):
                u,v = x+3.03*j,y+3.92*j*a*b
                m.column(u,v,.923,3.39,.44,"477544",16)
                m.column(u,v,1.363,2.62,.08,"d25555" if j==1 else "f1ce6d",16)
                m.column(u,v,1.443,1.15,.28,green,12)
                if m.detail:
                    for px,py in circle(u,v,2.09,12):
                        m.dome(px,py,1.52,.29,.27,"ffe5c8",5,2)
                u = x+3.03*j
                v = y-3.62*j*a*b
                m.column(u,v,.923,2.83,.18,"876366",12)
                m.column(u,v,1.103,2.14,.12,"efb790",12)
            m.column(x,y,.92,1.21,2.62,green,8,.31)


def build(m):
    with m.drape():
        for i in range(-3,3):
            for j in range(-2,2):
                m.cap(rectangle(21*i+10.5,18.5*j+9.25,21,18.5),.26,brick)
        for side in (-1,1):
            for x in (24,56):
                for y in (-5,8,21,32):
                    m.tree(x*side,y,.27,7.5+(y%3),"Magnolia")
            for j in range(4):
                x = side*21.06
                y = (j-1.5)*13.67
                if m.detail:
                    bench(m,x,y,.26,2.42,pi*side/2)
                    lamp(m,x,y+3.51,.26)
                else:
                    m.light(x,y+3.51,3.6,6,"ffc179",True)
    m.box(0,0,-1.03,37.81,46.35,1.57,"ba8c7a",top="d1a284")
    parterre(m)
    for side in (-1,1):
        x = side*41.13
        plan = rectangle(x,-20.31,27.93,18.99)
        bays(m,plan,1.12,7.41,stone,cap,warm("495b56"),floors=1,bay=4.74,
             arch=True,piers=True,cap=copper)
        m.box(x,-20.31,7.41,27.32,18.13,.73,cap,top=copper)
        hip(m,x,-20.31,8.14,24.11,15.73,2.85,copper,ridge=14.53)
        m.box(x,-20.31,10.96,14.28,3.11,.46,cap,top=glass("81aaa5"))
        face = m.walls(plan)[2]
        steps(face,13.97,1.23,17.27,2.93,.92,"e8d7b7",base=-2.06,count=5)
        m.light(x,-9.34,2.61,7.4,"ffc67a")
        m.box(x,-34.98,-.97,45.4,1.86,2.73,stone,top=cap)
        for dx in (-21.82,-15,15,21.82):
            m.box(x+dx,-34.94,-.6,1.92,2.34,3.51,stone,top=cap)
    # The round moon gate to the west and a shallow fountain to the east.
    m.column(41,12,-.77,10,1.73,stone,32)
    m.column(41,12,.96,9.38,.12,water("4b999d"),32)
    m.column(41,12,1.08,2,.83,cap,14)
    jet(m,41,12,1.91,2.46,width=.15)
    for a in range(8):
        t = a*pi/4
        jet(m,41+5.61*cos(t),12+5.61*sin(t),1.08,1.44,2.63,t+pi,n=5 if m.detail else 2)
    m.light(41,12,1.5,9.3,"90dbed")
    m.box(-41,11,-.7,23.37,22.23,1.27,stone,top="a19680")
    m.box(-41,11,.57,16.28,15.3,.12,water("679088"))
    for x in (-49,-33):
        m.box(x,11,.69,1.74,17,.44,stone)
        m.rail([(x,11+2.52*cos(j*pi/10),3.64+2.52*sin(j*pi/10)) for j in range(20)],
               .44,"88857c",6,True)
