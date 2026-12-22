"""North and South Market Streets. Gabled stores, granite fronts and a
line of dormers face the glass galleries. Small parts stay local to the block.
"""
from art import standing_seam, rectangle, glass, warm, window, lit, washed
from details import hip, planter, lamp, cafe, bench, pediment
from math import pi
PLACE=dict(name="North & South Markets",group="detail",angle=7.74,
           at=[-71.05479357,42.36020874],view=[0,-22,6,18.12,49,115],
           replace=[[-1,36,158,17],[0,-48.56,160,18]],clear=[[0,22.76,163,7],[0,-27.3,162,17]],detail=116)
RED="a65544"
BROWN="a36150"
STONE="d5c9b8"
CORNICE="efe4cb"
SLATE=standing_seam("879098")
IRON="5f6d74"
GL=glass("44505b")
SHOP=warm("49545b")
PANE=window("4a5461")
CANOPIES=["d9a751","618f82","b76555","517285","a85450"]


def range_of_shops(m,side):
    x,y,d,width,z,top=(3.13,36.03,18.75,156.47,13.86,18.14) if side>0 else (1.21,-48.50,20.71,158.63,14.82,20.04)
    footprint=rectangle(x,y,width,d)
    m.prism(footprint,0,z,RED)
    hip(m,x,y,z,width+.19,d+.21,top-z,SLATE,width)
    m.box(x,y,top-.1,width,.46,.23,IRON)
    for i,w in enumerate(m.walls(footprint)):
        middle=w.length/2
        if i%2:
            pediment(w,middle,z-.1,d+.06,top-z+.22,RED,IRON,.23)
            w.panel(middle,z+.39,1.23,1.7,GL,.3)
            for j in range(4):
                for k in range(4):
                    w.panel((j+.5)*d/4,1.17+k*3.47,1.24,2.06,SHOP if k==0 else PANE,.12)
            if i==3:
                w.box(middle,.15,d*.78,7.3,4.08,GL,3.64)
                m.quad(w.pt(middle-d*.39,7.18,.24),w.pt(middle+d*.39,7.18,.24),w.pt(middle+d*.39,4.22,7.6),w.pt(middle-d*.39,4.22,7.6),glass("90adb6"))
            continue
        inside=(i==0)==(side>0)
        w.box(middle,z-.53,width+.32,.7,.51,CORNICE)
        if inside:w.panel(middle,.32,w.length,z-.82,STONE,.041)
        n=19
        step=w.length/n
        for j in range(n):
            a=(j+.5)*step
            if not m.detail:
                w.panel(a,.44,step-.66,3.43,SHOP,.087)
                for k in range(3):w.panel(a,4.89+3.03*k,step-2.21,1.87,PANE,.091)
                continue
            # Two windows on each storey per narrow historic lot.
            for t in [-1,1]:
                b=a+t*step*.25
                for k in range(3):
                    low=5.03+k*(z-5.24)/3
                    size=2.29 if inside else 1.46
                    if not k and inside:w.arch(b,low,size,2.15,PANE,.12,6)
                    else:w.panel(b,low,size,1.96,PANE,.12)
                    w.panel(b,low,.085,1.9,"c1b6a9",.19)
                w.panel(b,.42,step*.5-.64,3.61,SHOP,.18)
            w.box(a,.31,.76,.88,3.66,STONE,.13)
            w.box(a+step*.5,.24,.64,.66,z-.34,CORNICE if inside else BROWN,.16)
            if inside:
                tint=CANOPIES[(j+side)%len(CANOPIES)]
                m.quad(w.pt(a-step*.46,4.42,.29),w.pt(a+step*.46,4.42,.29),w.pt(a+step*.46,3.67,2.01),w.pt(a-step*.46,3.67,2.01),tint)
                w.panel(a,3.37,step*.92,.31,tint,2.01)
                m.light(*w.xy(a,1.69),3.08,6.63,"ffb27a")
            # Dormers, paired party walls and chimney caps.
            w.box(a,z+.94,1.95,4.1,1.93,STONE,-5.49,top=IRON)
            w.panel(a,z+1.39,1.39,1.16,PANE,-3.39)
            m.beam(w.pt(a+step*.5,z+.11),w.pt(a+step*.5,top+.11,-d/2),.163,"c7bab0",4)
            if i==0:
                w.box(a+step*.5,top-.14,1.28,1.13,1.39,BROWN,-d/2)
                w.box(a+step*.5,top+1.23,1.49,1.41,.21,STONE,-d/2,top=IRON)


def build(m):
    for side in (-1,1):
        range_of_shops(m,side)
    with m.drape():
        m.box(-2,-28.63,.088,166.32,19.76,.147,"cbab97")
        m.box(-2,23.66,.088,166.32,6.94,.147,"c7ad9c")
        if not m.detail:return
        for side in [-1,1]:
            for j in range(17):
                x=(j-8)*9.43
                y=22.35 if side==1 else -25.72
                if j in (7,8,9):continue
                m.tree(x,y,.244,9.52+(j*3+side)%5,"Honeylocust")
                if j%2:
                    lamp(m,x+3.72,y,.25,4.72)
                    if side==-1:bench(m,x,y+2.26,.266,3.12)
        for i in range(3):
            for j in range(2):
                x=23.64+i*4.56
                cafe(m,x,-33+4.03*j,.29,"ede1c9" if i%2 else "b9574a",i+j)
                cafe(m,-x,-33+4.03*j,.29,"598a81" if i%2 else "e7c070",i+j)
