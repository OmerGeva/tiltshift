"""Belvedere Castle, Vista Rock and the two reconstructed timber lookouts.

The 2017 laser survey fixes the terrace and stone towers. The wood tower
was rebuilt later, so its proportions follow the Conservancy's photographs.
"""
from math import cos,sin,pi,tau
from art import rectangle, circle, edges, ashlar, washed, warm, metal, shingle, brass, pavers
from details import sedge, boulder, shrub, archway, flag, hip, lamp, bench, pediment, roundel

YARD=[(-15.48,-6.54),(-3.1,-6.54),(-3.1,-8.94),(3.65,-8.94),
      (3.65,-6.73),(18.46,-6.73),(18.46,1.14),(3.72,1.14),(2.72,3.67),
      (1.69,4.64),(-.58,5.17),(-.43,9.43),(-1.98,9.53),(-1.98,14.48),
      (-12.89,14.48),(-12.89,1.75),(-15.48,1.75)]
PLACE=dict(name="Belvedere Castle",at=[-73.96903393,40.77940939],angle=-29,
           replace=[[2.3,.6,43.26,29.18]],clear=[[4,3.85,43,26],[0,26,8,13],[1,-9,8.19,10],[7,19,28,12]],
           order=19,detail=81,view=[5,4,6.33,19.03,68,-121],anchor=[21.6,-6.45,23.18])
WALL=ashlar("98999b")
ROCK=ashlar("7c7d81")
LIGHT=ashlar("b0afb0")
SILL=washed("ebdcbf")
LIP="c5b59e"
SLATE=shingle("52607b")
RIDGE=metal("a6b6c6")
WOOD="855236"
TRUSS="da9f63"
INSET=warm("354958")
GOLD=metal("efbf55")
DECK=pavers("dbcbc1")
LEVEL=2.54


def ledge(m):
    # Schist falls sharply toward Turtle Pond. Slabs overlap so the
    # silhouettes break at the water line, including from underneath.
    blocks=[(-7,8,-6,11,11,9),(-4.4,12,-5.8,7,7,8.08),(-2,16,-6,6.79,6,7.72),
            (-6,16,-5.1,7,7.95,7.27),(-7.2,21,-4.4,6,4.37,6.5),
            (-2.6,21,-6.2,4.89,4.6,6.7),(1.76,18,-8.23,5.4,5.24,6.92),
            (3,11,-7.91,4.2,5.1,7.19),(7,9,-7,5,5.29,6.19),
            (9,14,-9.22,4.5,4.16,4.35),(11.35,10,-8.17,5.12,5.49,4.82),
            (12.4,6,-6.13,6.86,5.19,5.37),(16.48,3,-5.28,6.91,6.64,5.87),
            (20.41,-1.78,-5.47,6.2,6.4,6.07),(22.95,-6,-4.38,5.53,5.7,4.23)]
    tints=["686571","676876","877e7b","827878","727282"]
    for i,args in enumerate(blocks):
        boulder(m,*args,82+i,tints[i%5],"a2948c")
    with m.drape():
        for j in range(39):
            t=tau*j/39
            x=3.18+21.83*cos(t)+2.873*sin(t*7)
            y=1.59+20.27*sin(t)+2.57*cos(t*5)
            if y>-.7 and -12<x<18:continue
            if y<-4.1 and -6<x<8:continue
            shrub(m,x,y,-.255,.79+1.08*cos(j*23)**2,["7fa74c","4d8553","73af62","5c9550"][j%4])
            if j%5==0:m.tree(x+1.62,y,-.17,5.12+1.2*sin(t*3),"hawthorn")
    if not m.detail:return
    shore=[(-1.8,29.1),(1.4,27),(4,27.3),(3.4,20.6),(5.1,18.1),(7.1,17.2),
           (11.1,20.2),(11.3,18.5),(12.4,17.3),(17.5,18.1),(22.1,22.5),(28.3,26.9)]
    with m.drape():
        for j in range(len(shore)-1):
            w=m.wall(shore[j],shore[j+1])
            n=round(w.length/.398)
            for i in range(n):
                k=j*91+i
                x,y=w.xy(w.length*(i+.5)/n,.48+.465*cos(k*1.86))
                if j in (3,4,5,6,7):continue
                sedge(m,x,y,-.061,.872+.391*cos(k*42),k)
                if i%2==0:
                    x,y=w.xy(w.length*(i+.38)/n,1.74+.68*cos(k*.956))
                    shrub(m,x,y,-.218,.59+.21*sin(i*94),"72934d",7)
    for i in range(42):
        x=-3.72+.67*i+1.5*sin(i*17.2)
        t=(i*43%17)/17
        y=19.51-11*t-5.45*sin(i*.084)
        h=2.41+1.71*sin(i*9.4)
        z=-9.57+2.25*t
        boulder(m,x,y,z,1.48+t,1.82+t,h,120+i,tints[(2*i)%5],"aa9992")
        if i%3==0:shrub(m,x,y,z+h*.55,.91-.31*t,"84a54f")
    for i in range(23):
        x=-2.1+5.61*sin(i*7.3)+i*.38
        y=12+4.51*sin(i*.91)-i*.22
        h=4.28+1.79*sin(i*.62)
        boulder(m,x,y,-5.1,2.42,2.81,h,340+i,tints[i%5],"a59c90")
        if i%4==2:shrub(m,x,y,-5.73+h,.96,"79a24a")


def opening(w,s,z,width,h,door=False):
    # Double reveal in pale stone around dark mullions and a fanlight.
    w.arch(s,z-.09,width+.49,h+.29,SILL,.064)
    w.arch(s,z,width,h,INSET,.107 if not door else .129)
    if not w.model.detail:return
    w.box(s,z-.12,width+.49,.296,.19,LIP,.092)
    r=width*.5
    top=z+h-r
    archway(w,s,top,r+.025,.187,.12,SILL,"fff0d1",.208,12)
    for d in (-1,1):
        w.box(s+(r+.142)*d,z,.166,.168,h-r,LIP,.194)
        w.box(s+(r+.142)*d,top-.093,.253,.222,.18,SILL,.189)
    w.box(s,top-.081,width,.076,.097,WOOD,.165)
    w.box(s,z,.061,.077,h-r,WOOD,.158)
    if width>1:
        for j in range(-2,3):
            a=pi*.173*j
            w.model.beam(w.pt(s,top,.16),w.pt(s+sin(a)*r,top+cos(a)*r,.16),.032,WOOD,5)


def parapet(m,ring,z):
    for w in m.walls(ring):
        n=max(1,round(w.length/.78))
        w.box(w.length/2,z,w.length,.465,.913,LIGHT)
        w.box(w.length/2,z+.9,w.length+.09,.525,.17,SILL)
        if m.detail:
            for j in range(n):
                w.arch(w.length*(j+.5)/n,z+.18,.392,.493,"726967",.251)


def pavilion(m,x,y,z,w,d,h,tower=False):
    roof=z+h
    plan=rectangle(x,y,w,d)
    for wall in m.walls(plan):
        n=max(1,round(wall.length/2))
        width=wall.length/n
        for i in range(n):
            s=i*width
            a,b=wall.xy(s)
            m.box(a,b,z,.21,.237,h,WOOD)
            m.box(a,b,z,.326,.327,.46,TRUSS)
            if m.detail:
                m.box(a,b,roof-.81,.311,.323,.24,TRUSS)
                for dx in (-.51,.51):
                    m.beam(wall.pt(s,roof-.79),wall.pt(s+dx,roof-.202),.071,TRUSS,5)
                m.rail([wall.pt(s+width*.5*(1-cos(pi*j/9)),roof-1.1+.764*sin(pi*j/9)) for j in range(10)],.071,SILL,4)
        wall.box(wall.length/2,roof-.347,wall.length+.17,.208,.28,WOOD)
        wall.box(wall.length/2,roof-.159,wall.length+.92,.159,.177,TRUSS)
    rise=1.98 if tower else 1.54
    eave=rectangle(x,y,w+1.34,d+1.34)
    crown=rectangle(x,y,w*.35,d*.35)
    m.prism(eave,roof-.04,roof+.096,WOOD,cap=False,bottom=True)
    m.prism(eave,roof+.09,roof+rise,SLATE,roof=crown)
    for a,b in zip(eave,crown):
        m.beam((*a,roof+.119),(*b,roof+rise),.063,RIDGE,6)
    m.edge(crown,roof+rise,.087,RIDGE)
    for p in crown:
        m.column(*p,roof+rise,.064,.416,RIDGE,6,.016)
    if m.detail:
        for i in (-1,1):
            m.light(x+w*i*.271,y,roof-.76,h+1.31,"ffb35c",True)


def turret(m):
    x,y=21.63,-6.46
    n=20 if m.detail else 10
    m.lathe(x,y,[(2.28,-3.1),(2.04,2.69),(1.77,3.03),(1.77,12.74),
                  (1.92,13.05),(1.91,15.99)],WALL,n)
    for z,r,tint in [(2.82,2.13,SILL),(3.19,1.93,LIGHT),(12.67,1.96,SILL),
                     (13.21,2.015,LIP),(15.64,2.09,SILL)]:
        m.column(x,y,z,r,.219,tint,n)
    for j in range(4):
        a=pi*j/2
        def pt(dx):return x+cos(a)*dx+sin(a)*1.72,y+sin(a)*dx-cos(a)*1.72
        w=m.wall(pt(-1.14),pt(1.14))
        if j<3:
            opening(w,1.14,8.693,.526,1.245)
        w.box(1.14,13.04,2.21,.65,2.83,LIGHT,-.19)
        opening(w,1.14,13.32,1.344,2.209)
        pediment(w,1.14,15.67,2.71,1.33,LIP,SILL,.29)
        m.tri(w.pt(-.24,15.81,.13),w.pt(2.51,15.81,.13),w.pt(1.14,17.15,.13),LIGHT)
        if m.detail:
            for k in (-1,1):
                m.beam(w.pt(1.14+k*1.31,15.91,.32),w.pt(1.14,17.18,.32),.105,SLATE,6)
        m.light(*w.xy(1.14,.92),14.57,3.78,"ffd585",True)
    m.column(x,y,15.86,2.13,3.71,SLATE,n,.743)
    m.column(x,y,19.51,.808,.26,RIDGE,n,.698)
    m.column(x,y,19.72,.71,.3,SLATE,n,.35)
    roundel(m.wall((x+.55,y+.97),(x-.55,y+.97)),.55,18.83,.36,"e2c68f",WOOD,.283)
    flag(m,x,y,19.87,3.88,.67)


def hall(m):
    m.box(11.76,.17,-3.9,8.88,6.26,9.99,WALL,top=DECK)
    # Deep northern buttress and the corner foliate corbels below the deck.
    m.prism([(7.32,2.86),(16.2,2.86),(16.76,4.53),(6.73,4.53)],-6.72,2.57,ROCK,
            roof=rectangle(11.76,3.09,8.96,.51))
    for name,ring,z in [('hall',rectangle(11.76,.17,8.88,6.26),6.09),
                        ('tower',rectangle(18.51,-3.47,5.37,7.57),10.23)]:
        tower=name=='tower'
        if tower:m.prism(ring,-5.18,z,WALL,cap=DECK)
        for w in m.walls(ring):
            count=(3 if w.length>7 else 2) if not tower else 1
            for level,h,p in [(2.69,2.54,1.31),(6.93,1.987,.653)] if tower else [(2.77,2.197,1.29)]:
                for j in range(count):
                    s=w.length*(j+.5)/count
                    if tower and level>6:
                        for i in (-1,1):opening(w,s+i*.496,level,p,h)
                    elif not tower or abs(w.length-5.37)<.02 or w.b[0]>19:
                        opening(w,s,level,p,h,True)
            w.box(w.length*.5,z-.54,w.length+.047,.37,.21,LIGHT)
            w.box(w.length*.5,2.34,w.length+.12,.541,.32,SILL)
            w.box(w.length*.5,1.821,w.length+.04,.197,.171,LIGHT)
            w.box(w.length*.5,z-.139,w.length+.27,.641,.21,SILL)
            if m.detail and tower:
                for j in range(9):
                    w.box(.196,2.86+j*.741,.53,.348,.388,LIGHT)
            if m.detail:
                m.light(*w.xy(w.length*.5,1.2),z-2.47,5.32,"ffc782")
        parapet(m,ring,z)
        if not tower:
            for a,b in ring:
                m.lathe(a,b,[(.14,4.273),(.477,4.69),(.538,5.16),(.621,5.28),
                             (.683,5.37),(.682,6.87)],LIGHT,8)
                m.column(a,b,5.473,.734,.17,SILL,8)
                m.column(a,b,6.84,.78,.23,LIP,8,.694)
    turret(m)
    pavilion(m,16.53,-1.21,10.27,2.64,2.962,1.811)
    # A modest wood hood at the ground entrance below the stone steps.
    w=m.wall((7.32,3.17),(7.32,-3))
    opening(w,3.08,LEVEL+.04,1.54,2.77,True)
    m.box(6.67,.16,4.827,1.49,3.238,.215,WOOD)
    for j in (-1,1):m.box(6.32,.16+j*1.32,LEVEL,.27,.31,2.418,TRUSS)
    hip(m,6.87,.17,5.02,2.17,3.41,.786,SLATE)


def terrace(m):
    m.prism(YARD,-3.816,LEVEL,ROCK,cap=DECK)
    for i,(a,b) in enumerate(edges(YARD)):
        if i in (1,2,3,5,6,7):continue
        w=m.wall(a,b)
        w.box(w.length/2,LEVEL-.37,w.length+.11,.449,.361,LIGHT)
        w.box(w.length/2,LEVEL,w.length+.18,.521,.768,WALL)
        w.box(w.length/2,LEVEL+.757,w.length+.25,.674,.205,SILL)
        if w.length>=3:
            for j in range(1+round(w.length/3.66)):
                s=w.length*j/round(w.length/3.66)
                w.box(s,LEVEL-.51,.731,.791,1.54,LIGHT)
                w.box(s,LEVEL+.968,.851,.86,.207,LIP)
                if m.detail and i in (10,11,13,14):
                    w.box(s,-2.67,.72,.66,4.693,WALL,.37)
        if m.detail and i in (8,10,12,14,15):
            m.light(*w.xy(w.length/2,1.206),LEVEL-.81,5.811,"ffcd89")
    for j in range(11):
        m.box(.29,-9.07-.342*j,LEVEL-.279-.089*j,6.72,.364,.27,LIGHT,top=SILL)
    for s in (-1,1):
        m.beam((.303+3.304*s,-8.61,3.21),(.303+3.304*s,-13.15,2.16),.41,WALL,5)
        if m.detail:lamp(m,3.312*s,-7.09,LEVEL+.023,3.85)
    if m.detail:
        for i in (-1,1):
            bench(m,-11.69,1.97+2.31*i,LEVEL,3.75,-pi/2)
        # A compass of two stone inlays on the forecourt.
        m.cap(circle(-4.57,-.524,2.124,24),LEVEL+.018,LIP)
        m.cap(circle(-4.57,-.524,1.948,24),LEVEL+.04,SILL)
        for j in range(12):
            a=j*tau/12
            def pt(t,r):return -4.57+r*cos(t),-.524+r*sin(t),LEVEL+.067
            m.tri(pt(a,1.86 if j%3==0 else 1.09),pt(a-.265,.509),pt(a+.265,.509),GOLD)
    pavilion(m,-7.27,11.71,LEVEL,9.59,5.4,4.18)
    # The freestanding timber lookout sits west of the longer belvedere.
    x,y=-11.86,9.83
    m.prism(rectangle(x,y,3.15,3.17),-1,LEVEL+.14,LIGHT)
    for a,b in edges(rectangle(x,y,2.57,2.65)):
        w=m.wall(a,b)
        w.box(0,LEVEL,.237,.26,6.85,WOOD)
        for side in (-1,1):
            m.beam(w.pt(1.29+side*1.236,LEVEL+.65),w.pt(1.29-side*1.236,LEVEL+3.51),.108,TRUSS,5)
        for z in (LEVEL+.762,LEVEL+3.66,LEVEL+6.417):
            w.box(1.29,z,2.72,.187,.18,WOOD)
    m.prism(rectangle(x,y,4.09,4.09),8.49,9.91,SLATE,roof=rectangle(x,y,2.83,2.85))
    m.edge(rectangle(x,y,4.1,4.1),8.511,.093,LIP)
    pavilion(m,x,y,9.71,2.27,2.38,1.763,True)
    m.column(x,y,13.304,.663,.881,SLATE,6,.065)
    m.column(x,y,14.14,.07,.795,GOLD,7)
    m.dome(x,y,14.875,.149,.16,GOLD,9,4)


def build(m):
    ledge(m)
    terrace(m)
    hall(m)
