"""North Station. Five island platforms and silver commuter equipment.
Centerlines fitted to the municipal rail plan. The trains are static illustrations.
"""
from math import atan,cos,sin,pi
from art import rectangle, metal, glass, lit, warm, glow, ashlar
from architecture import outline
PLACE=dict(name="North Station platforms",group="detail",at=[-71.06215700,42.36632010],
           angle=35.69,order=99,anchor=[-8,117,4],view=[-8,127,1.94,18.59,57,113],
           frame=536,detail=172)
PLAT="bfbec0"
DARK="353b47"
SAFETY="fdd865"
GOLD="f4c042"
IRON=metal("8093a0")
BODY=metal("c9d2d8")
CAB=glass("304052")
PLUM="894786"
GLAZE=warm("35465c")

# center at the buffers and track angle, metres in the TD Garden frame.
TRACK=[(-38.653,.00269),(-29.909,.00291),(-26.629,.00429),(-18.044,.00290),
       (-14.388,.00393),(-5.153,.00218),(-1.729,-.00010),(7.286,-.00376),
       (10.742,-.00162),(18.754,-.00034)]


def stock(m,index,start,count):
    x0,slope=TRACK[index]
    a=-atan(slope)
    def p(x,y):return x0+(y-47)*slope+x,y-x*slope
    def box(x,y,z,w,d,h,color):
        m.box(*p(x,y),z,w,d,h,color,a)
    for j in range(count+1):
        engine=j==count
        length=20.5 if engine else 25.18
        y=start+25.89*j+length/2
        roof=4.33 if engine else 4.64
        w0=3.03
        box(0,y,.38,2.51,length,.68,DARK)
        box(0,y,.98,w0,length,roof-.99,PLUM if engine else BODY)
        box(0,y,2.74,w0+.02,length,.704 if engine else .61,BODY if engine else PLUM)
        m.prism(rectangle(*p(0,y),w0+.04,length, a),roof-.08,roof+.324,IRON,cap=BODY,
                roof=rectangle(*p(0,y),2.34,length-.44,a))
        if not m.detail:continue
        box(0,y,2.64,w0+.039,length,.091,GOLD)
        box(0,y,3.32,w0+.039,length,.071,GOLD)
        for end in (-1,1):
            box(0,y+end*8.35,.19,2.91,3.14,.75,DARK)
            box(0,y+end*length/2,1.15,1.95,.52,2.71,DARK)
            if not engine:
                box(0,y+end*11.22,.86,3.084,1.41,3.07,"99a6ae")
                box(0,y+end*11.22,2.45,3.119,.96,.88,CAB)
        if not engine:
            for row in (1.46,3.47):
                for k in range(11):
                    box(0,y+(k-5)*1.77,row,3.071,1.48,.751,GLAZE if (k+j)%3==0 else CAB)
            for dy in (-6.79,6.79):box(0,y+dy,roof+.291,1.57,3.57,.22,IRON)
        else:
            box(0,y+9.18,1.06,3.12,2.34,3.27,SAFETY)
            box(0,y+9.73,2.71,3.16,1.33,1.27,CAB)
            for k in (-1,0,1):
                m.column(*p(0,y+k*3.33),roof+.22,.946,.38,DARK,9)
            for t in (-1,1):m.light(*p(t,y+10.56),2.03,6.21,"ffdf9f",True)


def build(m):
    with m.drape():
        for i in range(5):
            x1,s1=TRACK[i*2]
            x2,s2=TRACK[i*2+1]
            mid=(x1+x2)/2
            a=-atan(.5*(s1+s2))
            y0=46.38
            y1=222.7 if i>2 else 238.63
            def t(x,s,y):return x+s*(y-47),y
            def rect(l,r):
                return [t(x1+l,s1,y0),t(x2-r,s2,y0),t(x2-r,s2,y1),t(x1+l,s1,y1)]
            m.prism(rect(1.71,1.71),.209,1.26,"929698",cap=PLAT)
            for x,s,sense in [(x1,s1,1),(x2,s2,-1)]:
                m.cap([t(x+sense*d,s,y) for d,y in [(1.72,y0),(2.01,y0),(2.01,y1),(1.72,y1)]],
                      1.295,SAFETY)
            if m.detail:
                for j in range(9):
                    x,y=t(mid,(s1+s2)*.5,57.36+j*19.96)
                    m.column(x,y,1.04,.14,5.43,IRON,6)
                    m.box(x,y,6.37,4.33,.28,.17,IRON,a)
                    m.box(x,y,6.24,4.18,.31,.16,lit("fff5cc"),a)
                    if j%2:m.light(x,y,6.04,10.32,"ffce8c")
                    m.box(x,y+3.45,1.29,.74,3.42,.49,DARK,a)
                    m.box(x,y+3.45,1.79,.13,3.42,.82,IRON,a)
        stock(m,0,51,6)
        stock(m,3,64.1,5)
        stock(m,5,55.57,6)
        stock(m,8,52.17,5)
