"""Bronze fans, stepped north and south faces and exposed side braces."""
from art import curtain, glass, metal, washed, lit, rectangle, warm

PLACE = dict(name="270 Park Avenue", at=[-73.97598197,40.75599715], angle=-29.03,
             order=22, group="tower", replace=[[0,0,108,49]], detail=38,
             view=[0,0,215,16.05,62,-10], frame=394)

CAP = 1388 * .3048
PLATFORM = 21.5
BAY = 360 * .3048 / 9
BRONZE = metal("a27558")
HONEY = washed("f6bf82")
RIM = metal("d7a374")
EDGE = "66443c"
SPANDREL = metal("58403a")
PANE = (curtain("35465a"), curtain("374e5c"))
# Interpret the silhouette on a sixty-storey grid. Only the final
# elevation is published here. The intermediate setbacks are estimated.
STORIES = (60, 54, 46, 35, 16)


def level(floor):
    return PLATFORM + (CAP - PLATFORM - 1.5) * floor / 60


def arcade(m):
    m.box(0,0,-1,83,31,PLATFORM,glass("344e62"))
    m.box(0,0,PLATFORM-2.1,BAY*9,43,2.1,SPANDREL,top=RIM)
    for side in (-1,1):
        for col in range(-2,3):
            x = col*BAY*1.91
            m.column(x,side*16.4,-.4,1.61,2.6,EDGE,10)
            for n in (-1,0,1):
                low=(x,side*16.4,1.4)
                high=(x+n*BAY*.8,side*(21.25-.48*abs(col)),PLATFORM-1.65)
                m.beam(low,high,1.27,BRONZE,6,.64)
                if m.detail:
                    m.beam((x,side*17.59,1.4),(high[0],high[1]+side*.65,high[2]),.1,HONEY,4)
            if m.detail:
                m.light(x,side*18.9,2.6,9.8,"ffe0ae")
        for y in (-11,0,11):
            for n in (-1,1):
                m.beam((41*side,y,.1),(side*53.7,y+n*5.8,PLATFORM-1.8),1.12,BRONZE,6,.9)
        m.box(side*46.6,0,6.5,12.6,23.1,.9,BRONZE)
    if m.detail:
        for w in m.walls(rectangle(0,0,83.04,31.04)):
            for j in (0,1):
                w.row(round(w.length/2.55),.3+7*j,6.5+4*j,2.24,warm("495667"))


def build(m):
    arcade(m)
    for i in range(-4,5):
        j=abs(i)
        n=STORIES[j]
        x=i*BAY
        top=level(n)
        d=25.85-1.54*j
        ring=rectangle(x,0,BAY,d*2)
        m.prism(ring,PLATFORM,top,PANE[j%2],cap="50484b")
        for s in (-1,1):
            w=m.wall((x+s*BAY/2,s*d),(x-s*BAY/2,s*d))
            for u in (.35,BAY-.35):
                w.box(u,PLATFORM,.59,.74,top-PLATFORM,BRONZE,.3)
                w.panel(u,PLATFORM,.20,top-PLATFORM,HONEY,.71)
            if m.detail:
                for u in range(1,6):
                    w.panel(BAY*u/6,PLATFORM,.17,top-PLATFORM,BRONZE,.12)
                for k in range(1,n):
                    w.panel(BAY/2,level(k)-1,BAY,.94,SPANDREL,.076)
                m.light(*w.xy(BAY/2,1.28),top-1.15,10.4,"ffbf83")
        for k in STORIES[1:]:
            if n<=k:continue
            m.box(x,0,level(k)-1.15,BAY,2*d+.48,2.3,EDGE,top=RIM)
            for s in (-1,1):
                m.box(x,s*(d+.29),level(k)+.69,BAY,.18,.24,RIM)
        m.box(x,0,top-.68,BAY+.12,2*d+.28,.68,BRONZE,top="50484c")
        m.edge(ring,top,.19,HONEY,4)
        m.box(x,0,top,BAY-.85,2*d-1,1.5,SPANDREL,top="65666b")
        if i==0:
            for s in (-1,1):
                m.light(0,s*(d-1),CAP,4,"ff5941",True)
            continue
        side=x+(BAY*.5+.19)*(1 if i>0 else -1)
        start=level(STORIES[j+1])+1.5 if j<4 else PLATFORM
        count=max(1,round((top-start)/57))
        for k in range(count):
            z=start+(top-start)*k/count
            end=start+(top-start)*(k+1)/count
            for s in (-1,1):
                joint=(side,(d-.52)*s,(z+end)/2)
                m.beam((side,0,z),joint,.78,RIM,4)
                m.beam(joint,(side,0,end),.78,RIM,4)
            if k:
                m.beam((side,-d,z),(side,d,z),.47,BRONZE,4)
        if m.detail:
            for k in range(-6,7):
                m.beam((side,k*d/7,start),(side,k*d/7,top),.088,BRONZE,4)
