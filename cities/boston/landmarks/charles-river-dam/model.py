"""Three locks at the mouth of the Charles. The municipal massing closes
the shipping channels beneath the elevated gallery. Each lock stays open
beneath a separately drawn truss. USACE dimensions and city pier edges set the lock openings.
"""
from math import pi, sin, cos
from art import brick, glass, lit, metal, warm, water, standing_seam, rectangle
from harbor import fender, launch

PLACE=dict(name="Charles River Dam",group="bridge",order=33,
           at=[-71.06126900,42.36849320],angle=12.36,
           view=[-1,10,6.6,18.62,55,28],frame=705,detail=164,
           anchor=[22,5,13],area=[(-64,-48),(33,-48),(33,91),(-52,91)],
           replace=[[17.6,21,34,168]],clear=[[-7,12,151,138]],
           roadCut=[[-8,18,132,133]])
BRICK=brick("b46750")
REVEAL="8e5042"
IRON=metal("647781")
LIGHT="ecddc5"
CATCH="556365"
CLAD=standing_seam("948e82")
Z=2.58
def buildings(m):
    m.box(10.9,62.42,-2.07,29.42,59.91,16.33,BRICK,top="999a93")
    m.box(11.05,62.42,14.12,27.96,56.82,3.73,BRICK,top=CLAD)
    for i in (-1,1):
        m.box(10.96+i*14.82,62.42,13.97,.34,60.48,.43,LIGHT)
        m.box(11.05+i*14,62.44,14.46,.08,55.63,2.74,warm("405462"))
        for j in range(7):
            y=34.86+9.2*j
            m.box(11.05+i*14,y,14.12,.55,.64,3.86,LIGHT)
            m.box(11.05+i*14,y,14.12,.71,.41,3.88,BRICK)
        for j in range(6):
            y=37.91+9.91*j
            x=10.9+i*14.72
            m.box(x+i*4.76,y,Z-1.09,9.73,9.89,1.1,"d9ccb8")
            m.box(x+i*4.61,y-4.31,-1.96,9.78,1,3.67,"acaaa1")
            w=m.wall((x,y-i*4.28),(x,y+i*4.28))
            w.panel(4.28,Z-.11,8.39,2.58,glass("384f61"))
            c=w.pt(4.28,Z+2.42,.064)
            for l in range(10):
                def at(t):return w.pt(4.28+4.196*cos(pi*t/10),Z+2.42+.83*sin(pi*t/10),.066)
                m.tri(c,at(l),at(l+1),glass("384f61"))
            if m.detail:
                for k in (2,4.28,6.56):
                    w.box(k,Z,.16,.25,2.76,IRON,.14)
                w.box(4.28,Z+.915,8.52,.14,.139,LIGHT,.18)
                m.light(x+2*i,y,Z+3.6,8,"ffac65")
        m.box(10.91+13.64*i,62.4,17.85,.35,56.34,.24,LIGHT)
    m.box(18.48,96.33,Z,7,11.96,8.82,BRICK)
    m.box(19.84,-40.08,-1.93,24.06,19.06,15.38,BRICK,top=CLAD)
    m.box(20.27,-39.42,13.38,22.47,17.27,4.33,BRICK,top="adaba0")
    m.box(21.49,-39,17.71,11.63,7.63,1.25,"b0b2ab",top=CLAD)
    for y,d in ((-49.61,-1),(-30.53,1)):
        m.box(19.84,y,6.71,17.04,.19,3.13,warm("415569"))
        m.box(19.84,y,6.51,17.47,.59,.25,"dedbd1")
        if m.detail:
            m.box(18.45,y,Z,3.68,.24,3.51,glass("385066"))
            m.box(18.45,y+d,6.01,6.24,2.6,.18,LIGHT)
            m.light(18.45,y+1.22*d,5.59,6.25,"ffcb86")
            for i in range(9):m.box(11.33+i*2.13,y+d*.16,6.61,.113,.09,3.24,IRON)
    if m.detail:
        for i in range(6):
            y=41.33+i*8.44
            m.box(6.43,y,17.77,6.72,2.77,.66,"c6c3ba",top=IRON)
            for j in range(6):m.box(3.86+j,y,18.39,.16,2.74,.13,"a4aca2")
        m.box(15,63.41,17.81,4.76,36.14,.27,"c6c3ba",top=CLAD)
    for i in (-1,1):
        m.box(19.84+12.04*i,-40.1,6.71,.19,15.34,3.13,warm("415569"))
        m.box(19.84+12.13*i,-40.08,6.49,.73,15.91,.26,"dedbd1")
        m.box(19.84+12.1*i,-40.08,9.8,.43,15.91,.36,REVEAL)
        m.box(20.27+i*11.26,-39.42,13.51,.16,16.03,2.53,glass("355668"))
        if m.detail:
            for j in range(7):m.box(19.84+i*12.14,-47.75+2.53*j,6.64,.21,.11,3.19,"8d8482")
            m.light(19.84+i*14.66,-40.22,4.62,10.45,"ffbf7e")
    # A glass gallery bridges the open lock chambers.
    m.box(23.56,1.08,9.87,3.34,64.47,.61,IRON)
    m.box(23.56,1.08,10.45,2.88,64.47,2.57,warm("375162"))
    m.box(23.56,1.08,12.95,3.44,64.47,.27,"b9b9b0")
    for y in (-12.5,8.1):
        m.column(19.45,y,-1.37,1.97,15.73,BRICK,16,cap=LIGHT)
        m.box(21.36,y,-1.3,3.85,2.92,15.59,BRICK)
        m.box(23.67,y,-1.83,3.2,3.13,15.11,BRICK)
    if m.detail:
        for i in (-1,1):
            x=23.55+i*1.5
            for j in range(31):
                y=-30.56+j*2
                m.box(x,y,10.4,.175,.133,2.7,"d7d8c6")
                m.beam((x,y,10.49),(x,y+2,12.96),.072,LIGHT,4)
            for y in (-20,-1,20):m.light(x,y,9.63,11,"f7c79a")


def gate(m,x,y,r):
    # Two mitred leaves carry a narrow pedestrian crossing.
    side=1 if x>0 else -1
    for i in (-1,1):
        a=(x,y+i*r)
        b=(x+r*.417*side,y)
        w=m.wall(a,b)
        w.box(w.length/2,-1.71,w.length+.34,1.32,Z+1.46,CATCH)
        w.box(w.length/2,Z-.26,w.length+.33,1.67,.33,"c3bca8")
        if m.detail:
            for j in (-1,1):
                w.box(w.length/2,Z+.08,w.length,.083,1,IRON,j*.77)
                m.beam(w.pt(0,Z+1.11,j*.77),w.pt(w.length,Z+1.11,j*.77),.071,LIGHT,5)
            m.column(*a,Z,.37,.67,"f5c765",7)
            m.light(*a,Z+1.35,4.18,"fcaa54")


def build(m):
    # Follow the existing shore at both ends so there is no vertical
    # step where the chamber water meets the wider channel.
    with m.drape():
        m.cap(rectangle(-.11,1,166.76,61.97),.284,water("54b4d5"))
    m.box(4.02,65.1,-2.48,80.75,65.05,Z+2.44,"a89f91",top="dfd4bf")
    m.box(-4.62,-41.64,-2.36,79.14,32.14,Z+2.31,"a89f91",top="d1c7b8")
    for side in (-1,1):
        m.box(-7.32,98.11 if side>0 else -51.04,1.39,54.18,3.84,1.2,"d9caae")
        if m.detail:
            for j in range(7):
                y=39.93+8.41*j if side>0 else -43.25
                x=-33.34 if side>0 else -37.04+5.7*j
                m.box(x,y,Z,.37,2.63,.055,"fff4df")
                if j%2==0:
                    m.column(x+2,y,Z,.111,5.41,IRON,6)
                    m.box(x+2,y,Z+5.38,.52,.52,.38,lit("ffe497"))
                    m.light(x+2,y,Z+5.67,10.73,"ffd09a",True)
    if m.detail:
        for j in range(6):
            y=39.83+9.16*j
            m.box(-18.86,y,Z,10.22,6.27,.3,"c3b6a0",top="adac9f")
            for v in (-1.98,0,1.98):
                m.box(-17.96,y+v,Z+.31,6.11,.77,.11,"727b74")
            m.box(-18.86,y,Z+.42,.33,5.91,.13,"bfbdb0")
        for j in range(6):m.box(-4.61-3.62*j,-35.34,Z,.106,4.67,.045,LIGHT)
        for j in range(4):m.box(-14.37,96.46-j*.71,2.06-j*.49,4.2,.75,.53,LIGHT)
    # Concrete quays between the individual lock chambers.
    for x,y,w,d in [(0,7.8,121.3,10.65),(0,-10.43,80.07,12.48),
                    (0,29,120.8,7.21),(0,-26.86,79.98,7.11)]:
        m.box(x,y,-2.27,w,d,Z+2.27,"a19684",top="e5d7bb")
        if m.detail:
            for i in range(7):
                u=x-w*.419+.139*w*i
                m.box(u,y,Z,.051,d,.035,"b4a88c")
    buildings(m)
    for y,width,end in [(19.25,12.192,45.72),(-.86,6.706,30.48),(-19.99,6.706,30.48)]:
        r=width*.5
        m.cap(rectangle(-.11,y,2*end+1.47,width+.17),1.02,water("58aaba"))
        for sign in (-1,1):
            gate(m,sign*end,y,r+.16)
            v=y+r*sign
            m.box(0,v+.21*sign,-2,2*end+14,.53,Z+2.04,"aaa391",top=LIGHT)
            if m.detail:
                for j in range(-int(end/3),int(end/3)+1):
                    m.column(j*3,v+sign*.35,Z,.057,.95,IRON,5)
                m.box(0,v+sign*.35,Z+.83,2*end,.064,.061,LIGHT)
                m.box(0,v,-.22,2*end,.66,1.3,"928a70")
                for j in range(5):
                    u=sign*(end*.88-j*end*.34)
                    m.column(u,v+sign*.96,Z,.215,.55,CATCH,7,.29)
            for side in (-1,1):
                a=(side*(end+6.72),v+.22*sign)
                b=(side*(end+(22 if width>10 else 16)),v+sign*3.13)
                c=(side*(end+10.5),v+sign*(6.25 if width>10 else 4.56))
                fender(m,a,b,1.98,1.37)
                fender(m,b,c,1.98,1.38)
        for j in (-1,1):
            x=j*(end+7)
            m.column(x,y+r+2,Z,.114,4.86,CATCH,6)
            m.box(x,y+r+2,Z+4.73,.45,.45,.38,lit("ffda9c"))
            m.light(x,y+r+2,Z+4.77,9.23,"ffb266",True)
    # Protection piles and timber fenders upstream of the pumps.
    fender(m,(-88.5,65.45),(-65.62,71.03),1.67,2.3)
    fender(m,(-88.5,65.45),(-84.91,64.22),1.55,1.82)
    fender(m,(-85.31,64.22),(-65.62,69.32),1.49,1.68)
    m.box(39.1,-55.16,-1.87,40.48,1.70,1.45,"d9ba8c")
    for x in (30.52,41.44,52.36):m.box(x,-60.36,-2.03,1.36,10.60,1.59,"e1ce9e")
    for i,(x,tint) in enumerate(((33.51,"35668b"),(38.19,"ba483a"),(44.43,"18526f"))):
        launch(m,x,-61.75,-1.16,10.7+i*.46,pi,tint)
    for i in (-1,1):
        for k in range(5):
            x=-27.6+13.03*k
            y=7.8 if i>0 else -10.43
            if k==4:continue
            if m.detail:
                m.column(x,y,Z,.113,4.41,IRON,6)
                m.column(x,y,Z+4.33,.243,.36,lit("ffdbaf"),6)
                m.light(x,y,Z+4.56,8.6,"ffb268",True)
