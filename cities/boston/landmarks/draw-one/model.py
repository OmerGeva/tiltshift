"""North Station bascule spans. Existing bridges, before replacement.
Track offsets follow the city rail plan and the two skewed leaves follow Boston models
BOS-0DZOY-2V9XT-Z4A3B and BOS-VBLSC-QFMHT-VO7V2.
"""
from math import sin,cos,pi
from art import lit, metal
from bridges import girder
from harbor import fender

PLACE=dict(name="North Station Draw One",group="bridge",order=35,
           at=[-71.06528262,42.36899634],angle=46.1,view=[.31,4.04,5.61,19.48,54,-92],
           anchor=[.2,2,11.4],frame=632,detail=181,roadCut=[[0,4,24.4,92]],
           replace=[[0,5,23.9,82]],clear=[[0,4,27,104]],railCut=[[0,5,23.66,116]])
PAINT="ad7555"
DARK="6d5041"
BAND="d09b69"
WEB=metal("966c57")
PLATE=metal("555c65")
DECK="605c5a"
CONCRETE="aaa297"
BRASS="daa877"
Z=2.54


def track(m,x,y0,y1):
    for a,b,h,g in ((-53,y0,.08,Z),(y0,y1,Z,Z),(y1,63,Z,1.21)):
        girder(m,(x,a,h-.51),(x,b,g-.51),10.9,.98,DECK,PLATE)
        for i in (-1,1):
            u=x+5.1*i
            girder(m,(u,a,h-.38),(u,b,g-.38),.51,1.17,PAINT)
            if m.detail:
                girder(m,(u,a,h+1.2),(u,b,g+1.2),.077,.077,BRASS)
                for j in range(max(1,round((b-a)/3))):
                    t=j/round((b-a)/3)
                    m.column(u,a+t*(b-a),h+(g-h)*t,.047,1.22,PAINT,5)
        if m.detail:
            for side in (-1,1):
                u=x+side*1.99
                for s in (-1,1):
                    v=u+s*.721
                    girder(m,(v,a,h+.12),(v,b,g+.12),.119,.134,"c6c6bf",WEB)
            if h==Z==g:
                for j in range(round(b-a)):
                    m.box(x,a+j+.5,Z,8.81,.26,.093,"806b5a")


def leaf(m,x,y):
    # Direction of travel runs along +Y. Each leaf is offset at the skewed
    # shoreline. The rear ballast overhangs a pair of curved rolling frames.
    top=10.84
    rear=15.49
    track(m,x,y-22.48,y+25)
    for side in (-1,1):
        u=x+4.81*side
        def run(a,b,c,d,w=.47,h=.52):
            girder(m,(u,y+a,b),(u,y+c,d),w,h,PAINT,WEB)
        run(-22.6,Z,-16.46,top,.59,.78)
        run(-16.48,top,7.74,top,.66,.63)
        run(7.6,top,14.42,rear,.62,.78)
        run(-22.3,Z+.11,7.89,Z+.11,.63,.72)
        for j in range(4):
            v=-16.47+j*6.03
            run(v,Z,v,top,.49,.41)
            run(v,top if j%2 else Z,v+6.03,Z if j%2 else top,.39,.46)
            if m.detail:
                for h in (Z+.68,top-.3):m.box(u,y+v,h-.49,.56,.86,.98,BAND)
        run(7.55,Z,7.55,top,.68,.74)
        run(7.53,top,17.05,top,.66,.88)
        run(7.53,Z,16.89,top,.7,.91)
        run(7.53,top,12.98,top-3.98)
        run(14.48,rear,18.05,rear)
        run(18.12,rear,18.12,top)
        if m.detail:
            run(7.83,Z+6,12.86,Z+6,.34,.38)
            for i in range(11):
                t=pi*.5*i/11
                v=pi*.5*(i+1)/11
                run(7.55+7.62*sin(t),10.24-7.62*cos(t),
                    7.55+7.62*sin(v),10.24-7.62*cos(v),.73,.64)
            for i in range(4):
                m.box(u,y+9.61+i*2.18,Z-1.21,1.08,.83,1.48,"8e7461")
        m.box(u,y+13.56,.63,1.08,12,1.88,DARK)
        m.box(u,y-22,Z+.19,.23,.23,3.18,PAINT)
        m.box(u,y-22,Z+3.34,.32,.32,.36,lit("ff6e46"))
        m.light(u,y-22,Z+3.55,5.36,"ff7841",True)
    for j in range(5):
        v=y-16.46+6.05*j
        m.box(x,v,top-.88,9.73,.42,.88,PAINT)
        if m.detail and j<4:
            for side in (-1,1):
                girder(m,(x-4.81*side,v,top-.3),(x+4.81*side,v+6.05,top-.3),.182,.18,BAND)
                girder(m,(x-4.64*side,v,top-2.46),(x-2.58*side,v,top-.4),.26,.23,BAND)
        if j%2==0:m.light(x,v,top-1.13,10.4,"ffb05b",True)
    m.box(x,y+15.87,top,10.53,4.73,rear-top,PLATE,top="73777b")
    m.box(x,y+16.33,rear-.23,10.73,4,.29,"565860")
    for v in (-22.83,11.52,21.55):
        m.box(x,y+v,-2.61,10.81,2.6,4.1,CONCRETE)
        m.box(x,y+v,1.28,10.96,2.71,.47,"d0c3a6")
    for i in (-1,1):
        m.box(x+i*3.41,y+18.34,Z+.58,.61,.54,7.94,PAINT)
        m.box(x+i*3.41,y+17.83,Z+7.67,.94,.93,1.94,"828686")


def build(m):
    leaf(m,5.94,-1.52)
    leaf(m,-5.94,6.53)
    fender(m,(11.81,2.73),(40.02,-15.64),1.62,5.86)
    fender(m,(-11.32,14.73),(-44.1,36.26),1.26,1.66)
    fender(m,(-44.1,36.26),(-52.74,48.1),1.27,1.76)
    fender(m,(-46.38,10.71),(-25.37,-2.58),1.11,2.32)
    if m.detail:
        for x,y in ((-19,16),(-27,22),(-36,29),(-29,15),(-32,11),(-37,17),(-25,6),(-21,11)):
            m.column(x,y,-2.82,1.36,4.04,"89765f",10,cap="cabba6")
            m.column(x,y,1.08,1.41,.17,PLATE,10)
