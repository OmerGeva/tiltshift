"""Madison Square Park. Tree trunks, paths and benches use the open base layers."""
from art import rectangle,circle,along,glass,window,warm,lit,glow,washed,water,metal
from math import sin,cos,tau,pi
from details import flag,statue,lamp,bench,planter,jet,cafe,hip

PARK = [(66.01,122.09),(-62,120.94),(-61.27,38.72),(-22.25,-95.88),(67.95,-95.07)]
PLACE=dict(area=PARK,name="Madison Square Park",group="park",order=3,angle=-29.15,
           at=[-73.98816444,40.74208782],view=[4,8,5,17.18,43,77],
           replace=[[30,-56,13,13]],clear=[[30,-56,12,12],[-38,-26,8,8],[10.23,-40.55,11,11]],
           detail=127)
STONE="d5c1ab"
STEEL="354c4c"
WHITE="faeacf"
SEA=water("56c0d8")
BRONZE=metal("678779")


def fountain(m):
    x,y=10.23,-40.55
    with m.drape():
        m.cap(circle(x,y,10.28,40),.22,"e4d3b5")
        m.edge(circle(x,y,9.63,40),.23,.11,"b29987",5)
    m.column(x,y,0,5.82,.4,STONE,36)
    m.column(x,y,.4,5.37,.43,"997863",36,cap=SEA)
    m.edge(circle(x,y,5.14,36),.88,.29,STONE,6)
    m.lathe(x,y,[(1.07,.79),(.86,1.17),(.73,1.87),(1.17,2.04),(1.2,2.26),(.38,2.56),(.43,3.62),
                 (.97,3.81),(.98,4.06),(.22,4.21),(.13,4.91)],"b8997b",18)
    for k,(z,r) in enumerate([(2.42,2.11),(4.12,1.11),(4.83,.55)]):
        m.column(x,y,z-.28,r*.67,.28,STONE,22,r)
        m.column(x,y,z,r,.11,SEA,22)
        m.edge(circle(x,y,r,22),z+.08,.11,WHITE)
        if m.detail:
            for i,(u,v) in enumerate(circle(x,y,r,12)):
                jet(m,u,v,z+.05,.11,.47,i*tau/12,.055,n=4)
                m.beam((u,v,z),(u+.18*cos(i*tau/12),v+.18*sin(i*tau/12),z-1.36),.055,washed("b6edf1"),4)
    jet(m,x,y,4.95,1.21,width=.16,n=4)
    if m.detail:
        for i,(u,v) in enumerate(circle(x,y,4.16,12)):
            jet(m,u,v,.77,.87,2.7,pi+i*tau/12,.081,n=6)
        for u,v in circle(x,y,5.46,4):
            m.column(u,v,.2,.91,1.12,STONE,10,.81)
            planter(m,u,v,1.32,.61,WHITE,"73a349","fc815b")
            m.light(u,v,1.84,7.1,"fdd390")
        m.light(x,y,3.71,7.74,"aedaff")
    # Northern reflecting pool.
    x,y=1.8,66.1
    with m.drape():
        m.cap(circle(x,y,11.98,48),.26,"e8d8c2")
    m.column(x,y,0,7.67,.5,"8c8072",40,cap=SEA)
    m.edge(circle(x,y,7.44,40),.53,.26,STONE,6)
    if m.detail:
        for i,(u,v) in enumerate(circle(x,y,10.78,8,pi/8)):
            bench(m,u,v,.31,2.41,tau*i/8+pi/8-pi/2)
        for u,v in circle(x,y,10.84,4,pi*.28):
            lamp(m,u,v,.26)


def pavilion(m):
    x,y=30,-55.56
    a=44.02*pi/180
    corners=rectangle(x,y,10.15,9.74,a)
    m.prism(corners,0,3.42,"41564f",cap="698577")
    m.box(x,y,3.39,11.37,11.46,.42,STEEL,a)
    outline=rectangle(x,y,10.21,9.75,a)
    z=(5.85,5.85,3.94,3.94)
    top=[(*q,t) for q,t in zip(outline,z)]
    m.quad(*top,"7ea150")
    for i in range(4):
        j=(i+1)%4
        m.quad((*outline[i],3.64),(*outline[j],3.64),top[j],top[i],"42554c")
    if not m.detail:return
    for i,w in enumerate(m.walls(corners)):
        w.row(6,1.23,1.5,1.39,lambda k:window("799385") if k%3==1 else warm("648a80"))
        w.box(w.length/2,1.17,w.length,.4,.17,WHITE,.15)
        w.box(w.length/2,3.33,w.length,.64,.14,lit("ffe3ac"),.37)
    with m.drape():
        for x,y in [(20.51,-60.8),(19,-57.16),(26,-47.2),(29.43,-44.61),(35.69,-48.18),
                    (22.7,-47.74),(32.86,-46.57),(25.94,-43.48),(23.75,-64.76)]:
            cafe(m,x,y,.25,None,.76,"5b6453")
        # Strings of bulbs over the seating area.
        for a,b in [((18.23,-51.25),(21.88,-36.12)),((21.88,-36.12),(38.27,-46.31)),((18.23,-51.25),(38.27,-46.31))]:
            def pt(i):
                t=i/12
                return (*along(a,b,t),4.52-3.64*t*(1-t))
            m.column(*a,0,.083,4.51,STEEL,5)
            m.rail([pt(i) for i in range(13)],.038,STEEL,4)
            for j in range(1,12):
                u,v,z=pt(j)
                m.column(u,v,z-.16,.11,.17,lit("fff7b2"),7,.057)
                if j%3==1:m.light(u,v,z-.06,5.85,"e9b058",True)
    m.light(25.75,-51.13,2.75,10.62,"eda758")


def flagstaff(m):
    x,y=-38.35,-26.09
    with m.drape():
        m.cap(circle(x,y,7.31,24),.22,"ded1b9")
    for w,z,h in [(5.1,0,.67),(4.72,.67,.4),(3.84,1.07,2.65),(4.53,3.72,.71),(2.23,4.43,.71)]:
        m.box(x,y,z,w,w,h,"ae9278")
    m.column(x,y,5.11,.52,2.32,BRONZE,10,.22)
    flag(m,x,y,6.62,31.47,2.09)
    m.column(x,y,38.12,.46,.49,washed("ffc659"),8,.224)
    for i in range(5):
        t=i*tau/5
        m.tri((x+.85*sin(t),y,38.75+.85*cos(t)),(x+.29*sin(t-.64),y,38.75+.29*cos(t-.64)),
              (x+.29*sin(t+.64),y,38.75+.29*cos(t+.64)),lit("fff9b3"))
    m.light(x,y,38.73,5.47,"ffd56f",True)
    m.light(x,y-1.4,3.3,9.8,"ffad5e")


def playground(m):
    for x,y,h in [(36.61,78.9,2.22),(31.5,80.2,2.02),(40.2,74.21,1.83)]:
        m.box(x,y,h,2.37,2.38,.22,"b47142")
        for a,b in rectangle(x,y,2.15,2.15):
            m.column(a,b,.18,.087,h+1.82,"495f4c",6)
        hip(m,x,y,h+1.97,2.86,2.87,.84,"4f9a80")
        m.beam((x,y-1,h+.27),(x-1.1,y-4,.41),.51,"dd9454",6)
    m.box(34,79.44,2.14,5.47,1.18,.16,"b3754e",-.27)
    for u in (42.54,47.63):
        for v in (79.15,82.45):
            m.beam((u,v,.28),(u,80.8,3.2),.09,"416459",5)
    m.beam((42.54,80.8,3.2),(47.63,80.8,3.2),.11,"416459",5)
    for u in (43.8,46.31):
        m.box(u,80.8,.87,.81,.34,.16,"e99557")
        for v in (-.34,.34):m.column(u+v,80.8,.93,.037,2.28,STEEL,5)


def build(m):
    fountain(m)
    pavilion(m)
    flagstaff(m)
    if not m.detail:return
    with m.drape():
        playground(m)
        statue(m,42.8,-84.34,.12,1.33)
        for x,y in [(-39,100),(46.3,105.5),(-33,-46),(-16,-47),(19,-35),(-2,-40.5),(7,-57),(-8,-74),(55,-71)]:
            lamp(m,x,y,.22,4.56)
        # The park's pair of long parallel paths shape the Oval Lawn.
        for i in range(16):
            t=i*tau/16+.37
            lamp(m,4+30.15*cos(t),14.11+46.27*sin(t),.19,4.24)
        x,y=-94.83,31.15
        for w,z,t in [(4.74,.2,.57),(3.87,.77,2.72),(4.02,3.49,.34),(2.73,3.83,1.52)]:
            m.box(x,y,z,w,w,t,"c5b9ac")
        m.prism(rectangle(x,y,2.17,2.17),5.33,15.12,WHITE,roof=rectangle(x,y,1.37,1.37))
        hip(m,x,y,15.12,1.37,1.37,1.2,WHITE)
        m.light(x,y-1,3,8,"e9c380")
