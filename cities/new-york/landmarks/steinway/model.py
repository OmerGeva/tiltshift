"""111 West 57th Street. The south face takes thirteen steps back.
The flat north sheet looks out over the older Steinway Hall to the park.
"""
from math import sin
from art import glass, metal, ceramic, curtain, rectangle, warm, window, washed, brass, masonry, glow
from architecture import outline
from details import sash, archway, hip

PLACE=dict(name="111 West 57th Street", group="tower",order=34,
           at=[-73.9775598,40.76495689],angle=-29.14,
           replace=[[0,0,23,47]],view=[6,1,257,16.22,68,82],detail=34,
           anchor=[6,8.95,439])
TERRA=[ceramic(i) for i in ("f1dfc9","e2c7af","efd6be","f4decd","dcb699","ffeece")]
BRONZE=brass("bf8756")
RIM=metal("e5bd8a")
SHAFT=curtain("2d5870")
STONE="e3cfb3"
CREAM="f4ebd9"
SHADE=glass("426279")
APEX=glow("ffeac7")


def hall(m):
    # The original west and rear roof masses flank the newer shaft.
    m.box(-6,-20.5,-1,18.4,20.2,50,masonry("e6cab1"),top=CREAM)
    m.box(-8.4,-.4,-1,13.2,19.9,56,masonry("d9c1a6"),top=CREAM)
    m.box(0,20.65,-1,30.3,20,41,masonry("dac2aa"),top=CREAM)
    for x,y,w,d,z,top in [(-6,-21,17.5,14,49,63),(-9,0,11,14,55,75),
                          (0,18.8,28.2,14,40,59)]:
        ring=outline(rectangle(x,y,w,d),2.15)
        m.prism(ring,z,top,masonry(STONE),cap=CREAM)
        m.edge(ring,top,.48,CREAM,5)
        if m.detail:
            for w1 in m.walls(ring):
                n=max(1,round(w1.length/2.32))
                w1.row(n,z+1.4,(top-z)*.63,1.1,SHADE)
    m.box(6.4,-22,.04,17.1,17,28,SHAFT)
    if not m.detail:
        return
    w=m.wall((-15.2,-30.65),(3.2,-30.65))
    w.arch(9.2,0,5.3,10.1,warm("474d52"),.22)
    archway(w,9.2,7.38,2.65,.44,.4,CREAM,STONE,.39)
    w.box(9.2,13,18.5,.58,.9,CREAM,.18)
    for i in range(9):
        for j in range(3):
            for s in (-.96,.96):
                w.panel(3.9+5.3*j+s,14.8+i*3.56,1.32,2.45,
                        window("657888") if (j+3*i)%7==0 else SHADE,.17)
    for x in (-10.8,-1.2):
        m.light(x,-32.9,4.8,9,"ffcb89")


def pier(m,i,y,top):
    # Change the relief along each fluted pier. Flush bronze strips sit
    # between the ivory mouldings and a narrow line of glazing.
    for side,x in [(-1,-3.10),(1,15.00)]:
        w=m.wall((x,y-side*.84),(x,y+side*.84))
        segments=max(2,round((top-30)/13.35))
        def section(j):
            z=30+(top-30)*j/segments
            lift=.5+.5*sin(.055*z+.66*i)
            d=.41+.28*lift
            h=.26+.38*(1-lift)
            return [w.pt(.11,z,.04),w.pt(h,z,d*.77),w.pt(.86,z,d),
                    w.pt(1.72-h,z,d*.77),w.pt(1.59,z,.037)]
        prev=section(0)
        for j in range(1,segments+1):
            line=section(j)
            for k in range(4):
                m.quad(prev[k],prev[k+1],line[k+1],line[k],TERRA[(i+k)%6])
            prev=line
        w.box(.015,30,.082,.21,top-30,BRONZE,.10)


def build(m):
    hall(m)
    # Each strip meets a single vertical plane on the park side. Vary
    # the intervals quadratically to suggest the feathered silhouette.
    h=435.26
    x=5.95
    width=18.1
    north=10.63
    stride=1.68
    depth=14*stride
    m.box(x,north-depth*.5,-1,width,depth,31,SHAFT)
    z=30
    for i in range(13):
        south=north-depth+i*stride
        a=i/12
        top=h*(1-.551*(1-a)**1.91)
        tint=SHAFT if i<10 else glass("6083a0")
        m.box(x,(south+north)/2,z,width,north-south,top-z,tint,top=RIM)
        if m.detail:
            pier(m,i,south+.84,top)
            if i==12:
                pier(m,i,south+2.52,top)
            for j in range(1,10):
                m.box(x-width/2+j*width/10,south,z,.099,.37,top-z,BRONZE)
            if i<12:
                m.box(x,south+.23,top,width+.11,.15,.94,glass("8dabb2"))
        else:
            for side in (-1,1):
                m.box(x+side*width/2,(south+north)/2,z,.52,north-south,top-z,TERRA[i%3])
        m.box(x,south+.12,top-.41,width+.31,.72,.41,APEX if i>7 else RIM)
        z=top
    for s in (-1,1):
        m.box(x+s*9.05,north-.32,30,.84,.8,h-30,RIM)
        m.box(x+s*9.05,north+.31,h-47,.4,.27,47,APEX)
        if m.detail:
            for k in range(5):
                m.light(x+s*9.97,north-1,h-32+7*k,7,"ffb670")
    if m.detail:
        for i in range(1,10):
            m.box(x-width/2+i*width/10,north,30,.11,.38,h-30,BRONZE)
    for f in (.232,.413,.607,.777,.89,.994):
        m.box(x,north+.2,h*f,width,.6,1.6,APEX if f>.8 else BRONZE)
    m.box(x,north-stride,h-.42,width,3.3,.42,APEX)
