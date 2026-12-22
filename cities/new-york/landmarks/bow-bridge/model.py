"""Bow Bridge over the Lake. A shallow cast-iron bow with
interlocking circles, six ribs and eight urns on the parapet."""
from math import pi, sin, cos, tau, sqrt
from art import metal, ashlar, washed, brass, rectangle
from details import shrub, willow, boulder
from harbor import skiff

PLACE=dict(name="Bow Bridge", at=[-73.97177882,40.77576209], angle=-59.295, group="bridge",
           roadCut=[[0,0,38,10.3]], overpassCut=[[0,0,34,10.3]],
           clear=[[0,0,42,8.6],[16,-8,7,8]], order=23, detail=69, view=[0,0,1.67,19.77,69,61],
           anchor=[0,0,4.16])
SPAN=30.32 - 2*1.85
A=SPAN/2
PALE="f5e8c7"
RIM=metal("ddb97e")
CREST=washed("ffd69c")
IRON="eadcbf"
STRIP="c9b697"
SHADOW="957c5f"
STONE=ashlar("968170")
WOOD="b59975"


def h(x):
    return 1.66+1.29*max(0,1-(x/A)**2)-.007*x


def urn(m,x,y,z,i):
    m.box(x,y,z-.21,.66,.64,1.34,PALE)
    m.box(x,y,z+.94,.82,.73,.22,STRIP)
    m.column(x,y,z+1.12,.37,.24,IRON,8,.26)
    m.lathe(x,y,[(.22,z+1.36),(.19,z+1.47),(.431,z+1.56),(.54,z+1.76),
                 (.41,z+1.95),(.551,z+2.07),(.53,z+2.15)],PALE,13)
    shrub(m,x,y,z+1.98,.627,"4c8555",9)
    if not m.detail:return
    for j in range(13):
        a=tau*j/13
        m.column(x+.422*cos(a),y+.422*sin(a),z+1.56,.052,.41,STRIP,5,.034)
        px=x+.59*cos(a)
        py=y+.59*sin(a)
        m.ellipsoid(px,py,z+2.12+.11*sin(j*3.1),.161,.15,.23,"578857",6,4)
        m.ellipsoid(px+.055*cos(a),py+.055*sin(a),z+2.28+.09*sin(j*3.1),.112,.099,.11,
                    ("ffd78d","dc5860","ffbc86","ff907f")[(i+j)%4],5,4)


def railing(m,y,start,end,n):
    for i in range(n):
        a=start+(end-start)*i/n
        b=start+(end-start)*(i+1)/n
        for z,width,color in [(.139,.14,IRON),(.93,.179,PALE),(1.055,.078,RIM)]:
            m.beam((a,y,h(a)+z),(b,y,h(b)+z),width,color,5)
        if not m.detail:
            m.beam((a,y,h(a)+.17),(b,y,h(b)+.96),.089,IRON,4)
            continue
        x=(a+b)*.5
        def loop(k,r,z=.524):
            t=tau*k/12
            u=x+r*cos(t)
            return u,y,h(u)+z+r*sin(t)
        m.rail([loop(k,.331) for k in range(12)],.055,PALE,5,True)
        m.rail([loop(k,.128) for k in range(12)],.049,IRON,4,True)
        for j in range(4):
            m.beam(loop(3*j,.12),loop(3*j,.303),.055,IRON,4)
        m.column(a,y,h(a)+.165,.041,.764,IRON,6)
        for z in (.289,.757):
            m.ellipsoid(a,y,h(a)+z,.105,.091,.109,PALE,6,4)


def build(m):
    # Allow a narrow footing between the iron end and each bank.
    for sign in (-1,1):
        x=sign*17.86
        m.box(x,0,-1.05,9.41,5.66,h(A*sign)+.899,STONE,top=STRIP)
        m.box(x,0,h(A*sign)-.182,9.57,5.69,.236,PALE)
        m.box(sign*13.35,0,-1.14,.96,5.99,h(A*sign)+1.1,STONE)
        for y in (-2.39,2.39):
            for u in [sign*A,sign*22.05]:
                urn(m,u,y,h(u),int(u))
            m.column(sign*A,y,-1,.475,h(sign*A)+.84,STRIP,10,.413)
            m.box(sign*A,y,h(sign*A)-.54,.956,1.14,.52,PALE)
            if m.detail:m.light(sign*A,y*1.37,h(sign*A)+.24,5.81,"ffd180")
        def r(u,v,dz):
            return u*sign,v,h(sign*22.3)+dz
        m.quad(r(22.18,-2.5,.031),r(22.18,2.5,.031),
                   (26.96*sign,1.16,2.27+.235*sign),(26.96*sign,-1.16,2.27+.235*sign),STRIP)
        for i in (-1,1):
            m.quad(r(22.18,2.5*i,.034),(26.96*sign,i*1.16,2.266+.235*sign),
                   (26.96*sign,i*1.16,-.81),r(22.18,2.5*i,-2.64),STONE)
    n=88 if m.detail else 22
    for j in range(n):
        a=SPAN*j/n-A
        b=SPAN*(j+1)/n-A
        m.quad((a,-2.51,h(a)),(b,-2.51,h(b)),(b,2.51,h(b)),(a,2.51,h(a)),WOOD if j%2 else "c6a584")
        m.quad((a,-2.47,h(a)-.21),(a,2.47,h(a)-.21),(b,2.47,h(b)-.21),(b,-2.47,h(b)-.21),SHADOW)
        for y in (-2.48,2.48):
            m.quad((a,y,h(a)),(b,y,h(b)),(b,y,h(b)-.27),(a,y,h(a)-.27),PALE)
        def keel(u):
            return h(u)-.258-.91*(abs(u)/A)**6
        for y in (-2.477,-1.5,-.5,.5,1.5,2.477):
            m.beam((a,y,keel(a)),(b,y,keel(b)),.103,PALE,5)
            if abs(y)>2 and m.detail and abs(a)>7:
                m.beam((a,y,keel(a)),(b,y,h(b)-.19),.055,IRON,4)
    for side in (-1,1):
        y=side*2.392
        railing(m,y,-A,A,36)
        for x in (-1,1):
            railing(m,y,A*x,22.05*x,12)
        if m.detail:
            for x in (-9,-5,0,5,9):m.light(x,y*1.184,h(x)+.54,4.9,"ffde99")
    with m.drape():
        willow(m,-17.29,5.94,.05,9.79,4)
        willow(m,18.97,7.95,.05,9.02,5)
        for x,y,r in [(-15.85,-4.67,1.29),(-16.34,-6.85,1.59),(-17.48,-8.79,1.16),
                      (-16.82,4.48,1.61),(-17.11,6.57,1.02),(-17.48,8.29,1.46),
                      (14.61,4.57,1.57),(16.40,6.12,1.48),(15.66,-6.53,1.9),
                      (15.37,-9.63,1.83),(16.95,-12.04,2.17)]:
            boulder(m,x,y,.04,r,.81*r,.54*r,int(y*191))
            if m.detail:
                shrub(m,x*1.03,y+.4,.54*r,.61,"659852")
        if m.detail:
            skiff(m,-6.42,-13.4,.16,-.71)
            skiff(m,3.81,9.34,.16,.35,"b37455")
