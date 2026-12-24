"""Jean Mayer USDA Human Nutrition Research Center on Aging, 711 Washington Street.

A six-sided brown precast tower with banded windows, deep recesses at its
two narrow ends and a white penthouse with an open cooling well. Outline and
heights come from the Boston 3D survey. Floor heights and bays are estimates.
"""
from math import atan2,cos,sin
from zlib import crc32
from art import glass, metal, silvered, warm, window
from details import flag

RING=[(-14.8,-27.7),(4,-31),(14.8,-7.5),(13.3,18.6),(-5.4,22),(-16.4,-1.4)]
SOUTH_WEDGE=[(-24.6,-20),(-15.2,-21.7),(-16.4,-1.4)]
NORTH_WEDGE=[(-16.4,-1.4),(-8.4,15.8),(-17.6,17.6)]
ENTRY=[(-27,-25.1),(-14.8,-27.7),(-15.2,-21.7),(-24.6,-20)]

PLACE=dict(name="Jean Mayer USDA Human Nutrition Research Center",
           at=[-71.0635855,42.3506338],angle=0,group="building",
           view=[0,0,34,18.05,58,-142],detail=52,
           replace=[[(-27.2,-25.3),(4.2,-31.3),(15.1,-7.5),(13.6,18.9),(-5.7,22.3),
                     (-8.6,16.1),(-17.8,17.9),(-16.6,-1.2),(-24.7,-19.6)]])

STONE="7d5b50"
JOINT="65453c"
ROOF="c3c0b9"
WHITE="d2d1cc"
TRIM=metal("b9bbb9")
DARK=glass("2c3945")
SKY=silvered("8199ac")
LOBBY=glass("27323b")
LOUVER="292728"
DUCT=metal("9b9e9e")
GREY="8e9292"

SOFFIT,ROOFLINE,PARAPET=10.6,64.8,67.5
DEEP=1.35
FLOORS=[17+4.2*i for i in range(7)]+[51.3,55.5,59.7]
VENT=(45.9,3.9)
# Survey gaps in the south and north parapets, as distances along each wall.
NOTCH={0:(3.75,15),3:(4.05,15)}


def offset(ring,d):
    out=[]
    for i,p in enumerate(ring):
        a,b=ring[i-1],ring[(i+1)%len(ring)]
        lines=[]
        for (x1,y1),(x2,y2) in ((a,p),(p,b)):
            n=((x2-x1)**2+(y2-y1)**2)**.5
            u,v=(y1-y2)/n,(x2-x1)/n
            lines.append((u,v,u*x1+v*y1+d))
        (a1,b1,c1),(a2,b2,c2)=lines
        k=a1*b2-a2*b1
        out.append(((c1*b2-c2*b1)/k,(a1*c2-a2*c1)/k))
    return out


def occupied(side,row,bay):
    return crc32(f"{side}/{row}/{bay}".encode())%11<2


def lamp(side,row,bay):
    return warm("e6b878") if (side+row+bay)%3 else window("d9c49c")


def shell(m,walls):
    ring=[]
    for i,w in enumerate(walls):
        ring.append(w.a)
        if i in NOTCH:
            a,b=NOTCH[i]
            ring+=[w.xy(a),w.xy(a,-DEEP),w.xy(b,-DEEP),w.xy(b)]
    m.prism(ring,SOFFIT,ROOFLINE,STONE,cap=False,bottom=True)
    m.cap(RING,ROOFLINE,ROOF)
    for i,w in enumerate(walls):
        spans=[(0,w.length)]
        if i in NOTCH:
            a,b=NOTCH[i]
            spans=[(0,a),(b,w.length)]
            m.wall(w.xy(a),w.xy(b)).box((b-a)/2,ROOFLINE,b-a,.35,.3,STONE,-.18)
        for a,b in spans:
            w.box((a+b)/2,ROOFLINE,b-a,.45,PARAPET-ROOFLINE,STONE,-.225)
        if m.detail:
            for a,b in spans:
                w.box((a+b)/2,PARAPET,b-a,.55,.1,"a08478",-.225)
            if i not in NOTCH:
                for j in range(1,4):
                    w.box(w.length*j/4,ROOFLINE,.95,.65,PARAPET-ROOFLINE-.15,STONE,-.75)


def broad(m,w,side):
    """Four window bays on each of the long faces."""
    bay=w.length/4
    for row,z in enumerate(FLOORS):
        high=row>4
        # On the lower floors the northern half of the east side has taller panes.
        for j in range(4):
            s=bay*(j+.5)
            width=bay-1.15
            if z<24 and side in (4,5):
                # The low wings and the wall shared with them have no windows.
                continue
            fill=SKY if high else DARK
            top=z+2.05
            low=z if high else z+.65
            if side==2 and 0<row<5 and j==3:low=z
            w.panel(s,low,width,top-low,fill,.05)
            if side==2 and 0<row<5 and j==2:
                w.panel(s+width/4,z,width/2,.66,fill,.05)
            if occupied(side,row,j):
                k=(side+row*2+j)%4
                w.panel(s-width/2+width*(k+.5)/4,low+.06,width/4-.12,top-low-.12,lamp(side,row,j),.08)
            if m.detail:
                for k in range(1,4):
                    w.panel(s-width/2+width*k/4,low,.075,top-low,TRIM,.105)
                w.box(s,low-.1,width+.1,.16,.1,TRIM,.06)
    for j in range(4):
        w.panel(bay*(j+.5),VENT[0],bay-1.15,VENT[1],LOUVER,.05)
        if m.detail:
            for k in range(1,6):
                w.panel(bay*(j+.5),VENT[0]+k*VENT[1]/6,bay-1.15,.09,"4a4543",.08)
    if m.detail:
        for j in range(1,4):
            w.panel(bay*j,SOFFIT,.07,PARAPET-SOFFIT,JOINT,.03)
        for z in (14.1,63.2):
            w.panel(w.length/2,z,w.length,.07,JOINT,.03)


def narrow(m,w,side):
    """One wide, deeply recessed opening per floor between solid corners."""
    a,b=NOTCH[side]
    c,width=(a+b)/2,b-a
    holes=sorted([(z-.15,2.3,row) for row,z in enumerate(FLOORS)]+[(*VENT,-1)])
    z=SOFFIT
    for low,h,row in holes:
        w.box(c,z,width,DEEP,low-z,STONE,-DEEP/2)
        z=low+h
        w.panel(c,low,width,h,LOUVER if row<0 else DARK,.04-DEEP)
        if row<0:
            if m.detail:
                for k in range(1,6):
                    w.panel(c,low+k*h/6,width,.09,"4a4543",.08-DEEP)
            continue
        for k in range(6):
            if occupied(side,row,k):
                w.panel(a+width*(k+.5)/6,low+.12,width/6-.16,h-.24,lamp(side,row,k),.07-DEEP)
        if m.detail:
            for k in range(1,6):
                w.panel(a+width*k/6,low,.085,h,TRIM,.1-DEEP)
    w.box(c,z,width,DEEP,ROOFLINE-z,STONE,-DEEP/2)
    if m.detail:
        for s in (a,b):
            w.panel(s+(-.1 if s==a else .1),SOFFIT,.07,ROOFLINE-SOFFIT,JOINT,.03)


def street(m,walls):
    """A tall lobby set behind precast piers on the three street sides."""
    inner=offset(RING,1.7)
    m.prism(inner,-1.2,SOFFIT,LOBBY,cap=False)
    for i,(w,g) in enumerate(zip(walls,m.walls(inner))):
        if i in (4,5):
            w.box(w.length/2,-1.2,w.length,1.6,SOFFIT+1.2,STONE,-.8)
            continue
        if i in NOTCH:
            a,b=NOTCH[i]
            piers=[(0,a),(b,w.length)]
        else:
            q=w.length/4
            piers=[(0,1)]+[(q*j-.65,q*j+.65) for j in (1,2,3)]+[(w.length-1,w.length)]
        for a,b in piers:
            w.box((a+b)/2,-1.2,b-a,1.6,SOFFIT+1.2,STONE,-.8)
        n=8
        for j in (1,4,6):
            if (i+j)%2:
                g.panel(g.length*(j+.5)/n,.5,g.length/n-.3,3,warm("d9ab70"),.05)
        if m.detail:
            for j in range(1,n):
                g.panel(g.length*j/n,-.5,.12,SOFFIT+.5,TRIM,.08)
            for z in (3.7,7.2):
                g.panel(g.length/2,z,g.length,.16,TRIM,.09)


def wings(m):
    for ring in (SOUTH_WEDGE,NORTH_WEDGE):
        m.prism(ring,-1.2,23.1,STONE,cap=ROOF)
    m.prism(ENTRY,-1.2,7.4,STONE,cap="aaa69f")
    a=.19
    for x,y,d in ((-18.6,-15.45,2.85),(-18,-12,2.35)):
        m.box(x,y,23.1,2.45,d,2.6,GREY,a,top="b5b8b6")
    if m.detail:
        for p,q in ((SOUTH_WEDGE[2],SOUTH_WEDGE[0]),(NORTH_WEDGE[1],NORTH_WEDGE[2]),
                    (NORTH_WEDGE[2],NORTH_WEDGE[0])):
            w=m.wall(p,q)
            w.box(w.length/2,23.1,w.length,.3,.18,"a08478",-.15)
        w=m.wall(ENTRY[0],ENTRY[1])
        w.panel(w.length/2,.1,w.length-3,3.8,LOBBY,.05)
        for j in range(1,5):
            w.panel(1.5+(w.length-3)*j/5,.1,.1,3.8,TRIM,.09)
        for x,y in ((-22.4,-23.6),(-19.3,-24)):
            m.box(x,y,7.4,1.5,1.5,.8,GREY,a)


def penthouse(m):
    ox,oy=-.85,-4.48
    turn=-atan2(6.95,36.55)
    cs,sn=cos(turn),sin(turn)
    def at(u,v):return ox+u*cs-v*sn,oy+u*sn+v*cs
    def block(u,v,z,w,d,h,paint,top=None):
        m.box(*at(u,v),z,w,d,h,paint,turn,top=top)
    hull=[(-10.7,-21.5),(2,-24),(8.9,12.6),(-3.6,15)]
    well=[(-9.6,-21.1),(1.3,-23.2),(3.5,-11.6),(-7.4,-9.5)]
    m.sides(hull,ROOFLINE,hull,72.5,WHITE)
    m.cap(hull,72.5,ROOF,holes=[well[::-1]])
    m.sides(well[::-1],68.7,well[::-1],72.5,GREY)
    m.cap(well,68.7,"4d5252")
    # Four cooling-tower fans rise from the open southern well.
    u0,v0=0,-11.98
    block(u0,v0,68.7,7.7,7.7,5.35,"c4c8c6","aab0af")
    n=16 if m.detail else 8
    for u in (-1.9,1.9):
        for v in (-1.9,1.9):
            x,y=at(u0+u,v0+v)
            m.column(x,y,74.05,1.65,.35,"d7d9d6",n,cap="383e40")
            if m.detail:
                for k in range(3):
                    m.box(x,y,74.4,2.9,.24,.03,"b9bebc",turn+k*1.0472,bottom=False)
    # Exhaust stacks and the looping roof ducts, placed by eye.
    for u,v in ((.2,4.1),(1.3,4.1),(.2,5.2),(1.3,5.2)):
        x,y=at(u,v)
        m.column(x,y,72.5,.42,1.8,DUCT,10 if m.detail else 6,cap="303536")
    def duct(a,b,r=.45):
        n=((b[0]-a[0])**2+(b[1]-a[1])**2)**.5
        t=atan2(b[1]-a[1],b[0]-a[0])
        block_x,block_y=at((a[0]+b[0])/2,(a[1]+b[1])/2)
        m.box(block_x,block_y,72.65,n+r*1.4,r*2,.9,DUCT,turn+t)
    route=[(.4,7),(-2.4,4.2),(-3.1,.6),(-2.2,-3.4),(2.8,-4.4),(3,-1.6),(1.9,1),(1.2,4)]
    for a,b in zip(route,route[1:]):duct(a,b)
    duct((-2.8,-.6),(1.9,1),.35)
    duct((.4,7),(-3.2,12.2),.32)
    if m.detail:
        block(-3.8,14.2,72.5,2.2,1.8,1,GREY)
        block(-.7,-.9,72.5,1.7,2,.7,WHITE)
        for u,v in ((3.8,9),(4.2,14),(.8,15.4)):block(u,v,72.5,.8,.8,.5,GREY)
    # Lean-to equipment roofs beside the penthouse.
    def lean(ring,low,high):
        # The first two corners are the outer, lower edge.
        lift=[low,low,high,high]
        top=[(*p,z) for p,z in zip(ring,lift)]
        for i in range(4):
            j=(i+1)%4
            m.quad((*ring[i],ROOFLINE),(*ring[j],ROOFLINE),top[j],top[i],GREY)
        m.quad(*top,"9da5a6")
    lean([(8.1,-12.5),(10.3,-.8),(6.5,-.1),(4.2,-11.7)],67.6,69.7)
    lean([(-9.2,3.1),(-11.4,-8.5),(-8.3,-9.2),(-6.1,2.4)],67.2,68.6)
    a=turn
    m.box(-6.5,7.15,ROOFLINE,2.7,7.1,5.4,WHITE,a,top="c0c3bf")
    m.box(9.85,6.1,ROOFLINE,2.3,5.6,.6,GREY,a)
    m.box(-11.35,-2.8,ROOFLINE,1.7,7.3,.5,GREY,a)
    if m.detail:
        for j in range(5):
            x,y=at(-7.1,8.9+1.35*j)
            m.column(x,y,70.2,.48,.16,"d9dbd7",10,cap="42494a")
        for j in range(4):
            for q in (-.55,.55):
                x=9.85+q*cs-(j-1.5)*1.3*sn
                y=6.1+q*sn+(j-1.5)*1.3*cs
                m.column(x,y,65.4,.44,.16,"d9dbd7",8,cap="6b5146")


def build(m):
    walls=m.walls(RING)
    street(m,walls)
    shell(m,walls)
    for i,w in enumerate(walls):
        (narrow if i in NOTCH else broad)(m,w,i)
    wings(m)
    penthouse(m)
    flag(m,17.8,8.2,0,11,.8)
