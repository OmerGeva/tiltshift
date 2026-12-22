"""Central Park Tower. The silvery residential shaft projects east over
the Art Students League. Keep that building independent at every scale.
"""
from math import sin, tau
from art import rectangle, metal, curtain, glass, warm, washed, glow, lit
from architecture import ribbon, fins
from details import planter

PLACE=dict(name="Central Park Tower", at=[-73.98101077,40.76642974], angle=-28.64,
           group="tower",order=33, replace=[[0,0,36,37]], detail=29,
           view=[19,4,268,16.12,66,-112],anchor=[21,5,476])
ICE=metal("d5e4eb")
FRAME=metal("7891a4")
GLASS=curtain("4a82a8")
LIGHT=curtain("72a1b8")
BLUE=curtain("396688")
SLATE="46586a"
SOFT=washed("c3ecff")
BASE=[(-46.4,-16.8),(-16.8,-16.8),(-16.8,-31.8),(28.8,-31.8),
      (29.1,23.05),(-30.3,23.05),(-30.3,-1.35),(-46.2,-1.35)]


def store(m,w,z,n):
    # James Carpenter's fluted storefront. A continuous run of folded lights.
    count=n*8
    for i in range(count):
        def p(j,h):return w.pt(w.length*j/count,h,.48+.44*sin(tau*j/8))
        m.quad(p(i,.1),p(i+1,.1),p(i+1,z),p(i,z),
               (glass("799da9"),glass("5e8494"),glass("48829b"),glass("91b2be"))[i%8//2])
        if i%4==0:m.beam(p(i,.1),p(i,z),.104,ICE,4)
    for j in range(6):
        w.box(w.length/2,z*(j+1)/6-.4,w.length,.94,.45,FRAME,.25)
    for i in range(n):
        w.panel(w.length*(i+.5)/n,1.12,w.length/n-.51,5.2,warm("436379"),.97)
    w.box(w.length*.45,6.54,w.length*.55,3.1,.79,ICE,1.24)
    for i in range(3):
        m.light(*w.xy((.27+.19*i)*w.length,2.63),6.1,12,"ffdc92")


def shaft(m,x,y,w,d,z,h,paint,vertical):
    shape=rectangle(x,y,w,d)
    m.prism(shape,z,h,paint,FRAME)
    fins(m,shape,shape,z,h,ICE,.315,3.06 if vertical else 0)
    if not vertical:ribbon(m,shape,shape,z,h,round((h-z)/4.53),FRAME,.54,.14)
    for a in (-1,1):
        x1=x+a*w*.5
        m.box(x1,y+d*.5,z,.56,.56,h-z,ICE)
        if m.detail and vertical:
            m.box(x1,y+d*.5-3.88,z,.57,.34,h-z,ICE)


def build(m):
    # Block dimensions and cantilever limits from the city footprint.
    m.prism(BASE,-1,41,BLUE,cap="a2adb7")
    m.box(-.6,26.35,-1.2,59.5,6.6,25.2,GLASS,top=FRAME)
    if m.detail:
        store(m,m.wall((29.1,29.7),(-30.3,29.7)),24,17)
        store(m,m.wall((-16.75,-31.83),(28.8,-31.83)),41,13)
        for j in range(5):
            planter(m,-24.7+j*6.3,-13.6,41,1.1)

    # The lot has an eight-and-a-half metre projection on its east edge.
    # Estimate terrace and screen breaks on a normalized vertical grid.
    height=472.44
    west, joint, east = 7.2, 29, 37.5
    crown=height*.918
    shoulder=height*.694
    change=height*.51
    shaft(m,-3.7,14,21.4,13,41,height*.346,GLASS,False)
    shaft(m,18.1,-14,21.4,8,41,height*.273,LIGHT,False)
    shaft(m,(west+joint)/2,5.5,joint-west,30.5,41,change,GLASS,False)
    m.box(33.25,4,90,8.5,25,1.46,ICE)
    shaft(m,33.25,4,east-joint,25,91.46,change,BLUE,True)
    finspec=[(8.8,6,3.2,20,LIGHT),
             (19.7,5.5,18.6,30.5,GLASS),
             (33.25,4,8.5,25,BLUE)]
    for x,y,w,d,tint in finspec:
        shaft(m,x,y,w,d,change,shoulder,tint,True)
    cap=[(8.8,6,3.2,20,GLASS),
         (19.7,3.2,18.6,25.9,GLASS),
         (33.25,4,8.5,25,LIGHT),
         (20.4,17.95,17.2,3.6,BLUE)]
    for x,y,w,d,tint in cap:
        shaft(m,x,y,w,d,shoulder,crown,tint,True)
        m.box(x,y,crown,w,d,height-crown-.68,glass("7493a9"),top="55657b")
        m.box(x,y,height-.68,w+.22,d+.23,.68,SOFT)
        for wall in m.walls(rectangle(x,y,w,d)):
            n=max(1,round(wall.length/(1.22 if m.detail else 2.86)))
            for j in range(n):
                wall.box(wall.length*(j+.5)/n,crown,.54 if m.detail else 1.26,
                         .52,height-crown-.31,ICE if j%3==1 else glow("a6d7ec"),.18)
    for z in (height*.343,change-5,shoulder-4,crown-15):
        for x,y,w,d in [(19.7,5.5,18.94,30.8),(33.25,4,8.83,25.4)]:
            m.box(x,y,z,w,d,4.45,SLATE,top=ICE)
            for h in (0,4.25):
                m.box(x,y,z+h,w+.16,d+.2,.46,SOFT)
            if m.detail:
                for j in range(5):
                    m.box(x,y,z+.64+.72*j,w+.13,d+.17,.23,FRAME)
    if m.detail:
        for s in (-1,1):
            m.light(22,5+s*16,height-12,20,"aedfff")
            m.light(22+s*12,14,height,4.3,"ff5853",True)
