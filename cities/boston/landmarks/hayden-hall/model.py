"""Hayden Hall at Northeastern. Five white brick floors wrap an east light court.

Local +Y follows the long west front toward Richards Hall. The link between
the two halls and everything beyond it stay in the city survey.
"""
from math import tau
from art import brick, ashlar, glass, warm, metal, lit, circle

E,N=18.15,30.45              # half width and half length of the survey block
COURT=(2.75,-9.6,9.5)        # west, south and north faces of the light court
LOW,ROOF,TOP=8.6,20.45,21.0
STOREYS=[1.35,5.2,9.05,12.9,16.75]
PIER=.24

PLACE=dict(name="Hayden Hall",at=[-71.08845395,42.33928916],angle=28.1,group="civic",
           view=[-2,0,9,18.45,56,38],detail=70,
           buildingCut=[[0,0,2*E+.7,2*N+.3]],replace=[[-19.9,-7.4,3.4,5.6]])

WALL=brick("ded7c7")
SPANDREL="c6c5bc"
FRAME="e0e3e1"
STONE=ashlar("d8c8ab")
COPING="d5d1c5"
MEMBRANE="c6cccb"
PLANT="b7c0c3"
LOUVER="98a5ad"
STEEL=metal("a7b0b2")
DARK="4c555a"
PANES=[glass(c) for c in ("52646f","5d6e77","48606b")]
ROOM=warm("56636a")


def shape(o=0):
    a,b,c=COURT
    return [(-E+o,-N+o),(E-o,-N+o),(E-o,b-o),(a-o,b-o),
            (a-o,c+o),(E-o,c+o),(E-o,N-o),(-E+o,N-o)]


def block(o=0):
    return [(-E+o,-N+o),(E-o,-N+o),(E-o,N-o),(-E+o,N-o)]


def occupied(face,bay,floor):
    return (face*31+bay*17+floor*23+bay*floor*5)%11 in (0,4)


def bays(m,wall,count,face,floors,base,top):
    """Projecting brick piers with paired, stacked sashes between them."""
    pitch=wall.length/count
    opening=pitch*.56
    strip=(opening-.34)/2
    for i in range(count+1):
        s=i*pitch
        wide=pitch-opening
        if i in (0,count):
            wide/=2
            s=wide/2 if i==0 else wall.length-wide/2
        # Front and two returns. The parapet and base close the ends.
        a,b=s-wide/2,s+wide/2
        lo,hi=base(min(i,count-1)),top(min(i,count-1))
        if i: lo,hi=min(lo,base(i-1)),max(hi,top(i-1))
        for u,v,d,e in ((a,a,-PIER,0),(a,b,0,0),(b,b,0,-PIER)):
            m.quad(wall.pt(u,lo,d),wall.pt(v,lo,e),wall.pt(v,hi,e),wall.pt(u,hi,d),WALL)
    for i in range(count):
        s=(i+.5)*pitch
        for f in floors(i):
            z,h=STOREYS[f]+.18,3.12
            if face==0 and i in (4,7) and f==0:
                continue
            louver=face==0 and f==3 and i in (6,7)
            for side in (-1,1):
                x=s+side*(strip+.34)/2
                if louver and (i==6 or side<0):
                    wall.panel(x,z,strip,h,LOUVER,.05-PIER)
                    if m.detail:
                        for j in range(1,7):
                            wall.panel(x,z+j*h/7,strip,.09,"77858e",.085-PIER)
                    continue
                room=occupied(face,i,f) and (side<0 or (i+f)%2==0)
                wall.panel(x,z,strip,h,ROOM if room else PANES[(i*2+f+side)%3],.05-PIER)
                if m.detail:
                    for j in range(1,4):
                        wall.panel(x,z+j*h/4-.045,strip,.09,FRAME,.085-PIER)
            if m.detail:
                wall.panel(s,z-.12,opening,.12,COPING,.1-PIER)


def facades(m):
    a,b,c=COURT
    m.sides(block(PIER),1.2,block(PIER),LOW,SPANDREL)
    m.sides(shape(PIER),LOW,shape(PIER),ROOF,SPANDREL)
    m.sides(block(),-.6,block(),1.2,WALL)  # below any dip in the ground
    m.cap(block(),1.2,COPING,[block(PIER)[::-1]])
    all_floors=lambda i:range(5)
    ground=lambda i:1.2
    roof=lambda i:20.05
    west=m.wall((-E,N),(-E,-N))
    bays(m,west,12,0,all_floors,ground,roof)
    bays(m,m.wall((-E,-N),(E,-N)),7,1,all_floors,ground,roof)
    # A low two-storey range closes the court on the Curry Center side.
    for wall,n,face in ((m.wall((E,-N),(E,b)),4,2),(m.wall((E,c),(E,N)),4,3)):
        bays(m,wall,n,face,all_floors,ground,roof)
    bays(m,m.wall((E,b),(E,c)),4,4,lambda i:range(2),ground,lambda i:LOW)
    # The survey link meets the two easternmost north bays below 8.2 m.
    bays(m,m.wall((E,N),(-E,N)),7,5,lambda i:range(2,5) if i<2 else range(5),ground,roof)
    for wall,n,face in ((m.wall((E,b),(a,b)),3,6),(m.wall((a,b),(a,c)),4,7),
                        (m.wall((a,c),(E,c)),3,8)):
        bays(m,wall,n,face,lambda i:range(2,5),lambda i:LOW,roof)


def parapets(m):
    outer,inner=shape(),shape(.42)
    m.sides(outer,20.05,outer,TOP,WALL)
    m.cap(outer,TOP,COPING,[inner[::-1]])
    m.sides(inner[::-1],ROOF,inner[::-1],TOP,WALL)
    m.cap(inner,ROOF,MEMBRANE)
    back=shape(PIER)
    for i in range(8):
        p,q=outer[i],outer[(i+1)%8]
        r,s=back[(i+1)%8],back[i]
        m.quad((*s,20.05),(*r,20.05),(*q,20.05),(*p,20.05),COPING)
    a,b,c=COURT
    m.cap([(a-PIER,b-PIER),(E,b-PIER),(E,c+PIER),(a-PIER,c+PIER)],LOW,"747c7e")
    m.box(E-.2,(b+c)/2,LOW,.4,c-b,.45,WALL,top=COPING,bottom=False)


def fans(m,x,y,z):
    m.box(x,y,z,4.7,2.25,2.05,PLANT)
    for i in range(4):
        for j in (-1,1):
            u,v=x-1.71+i*1.14,y+j*.52
            if m.detail:
                m.column(u,v,z+2.05,.45,.16,STEEL,9,cap=DARK)
            else:
                m.cap(circle(u,v,.45,6),z+2.09,DARK)


def roofscape(m):
    # Long classroom-plant penthouse, set back from the west front.
    x,y,w,d=-7.86,.05,10.5,37.7
    m.box(x,y,ROOF,w,d,3.72,PLANT,top=MEMBRANE,bottom=False)
    for u,v,a,b in ((x-w/2+.12,y,.3,d+.1),(x+w/2-.12,y,.3,d+.1),
                    (x,y-d/2+.12,w-.18,.3),(x,y+d/2-.12,w-.18,.3)):
        m.box(u,v,24.1,a,b,.3,COPING)
    # Open equipment yard in the northeast corner.
    for u,v,a,b in ((3.1,20.1,.18,11.2),(15.1,20.1,.18,11.2),(9.1,25.6,12,.18)):
        m.box(u,v,ROOF,a,b,1.55,PLANT,bottom=False)
    m.box(9.1,20.1,ROOF,11.7,10.8,.05,"b5bec0",bottom=False)
    fans(m,10.9,21.8,ROOF+.35)
    fans(m,10.9,18,ROOF+.35)
    m.box(9.75,12.7,ROOF,3.4,2.2,3.95,PLANT,bottom=False)
    m.box(5.3,20.4,ROOF+.05,1.5,7.7,1.3,STEEL,bottom=False)
    # Smaller curbs along the end wings.
    for u,v,a,b,h in ((-11.5,24.4,3,1.3,1),(-6.6,24.9,2.3,1.6,1.2),
                      (-1.4,23.4,1.8,1.8,.9),(-10.2,-22.5,4.8,1.4,1.1),
                      (-4,-22.2,2,1.6,1.3)):
        m.box(u,v,ROOF,a,b,h,STEEL,bottom=False)
    if not m.detail:
        return
    m.beam((-14.6,18.6,20.86),(-14.6,-18.5,20.86),.15,STEEL,5)
    m.beam((-14.1,18.6,20.82),(-14.1,-18.5,20.82),.1,STEEL,5)
    for i in range(10):
        m.box(-14.35,17.5-i*3.9,ROOF,.95,.16,.26,DARK,bottom=False)
    for u,v,r in ((3,-14.9,.4),(6.3,-15.5,.5),(9.4,-13.8,.42),(4.1,-19.4,.34),
                  (8.4,-18.4,.48),(1.4,-24,.4),(12.8,-22.8,.34)):
        m.column(u,v,ROOF,r*.7,.48,STEEL,8,cap=False)
        m.column(u,v,ROOF+.48,r,.27,MEMBRANE,8)
    # Ducts on the lower court roof.
    m.box(14.5,1.8,LOW+.25,.75,8.6,.7,STEEL)
    m.box(13.1,-2.13,LOW+.25,2.05,.75,.7,STEEL)
    m.box(11.6,5.6,LOW,2.1,1.7,1.25,PLANT,bottom=False)
    m.box(7.4,2.6,LOW,1.2,1.2,.8,STEEL,bottom=False)


def entrances(m):
    west=m.wall((-E,N),(-E,-N))
    pitch=west.length/12
    # Stone doorway above a raised terrace, reached by steps from the south.
    s=7.5*pitch
    west.box(s,1.2,2.84,.66,3.75,STONE,-.07)
    west.box(s,4.86,3.2,.8,.24,STONE,.12)
    west.panel(s,1.21,1.62,2.86,DARK,.28)
    west.panel(s,1.3,.68 if m.detail else 1.4,2.35,warm("675d4d"),.31)
    west.box(s-.45,-.4,4.1,2.55,1.6,STONE,1.28)
    west.box(s-.45,1.2,4.1,.28,.75,STONE,2.41)
    west.box(s-2.36,1.2,.28,2.26,.75,STONE,1.14)
    for i in range(6):
        west.box(s+1.78+.36*i,-.4,.36,2.3,1.42-.17*i,STONE,1.28)
    m.light(*west.xy(s,1.9),4.2,7,"ffc987")
    # Level doorway under a plain black awning, three bays to the north.
    s=4.5*pitch
    west.box(s,0,2.86,.42,4.42,WALL,-.03)
    west.panel(s,.05,2.2,2.62,DARK,.2)
    west.panel(s-.5,.16,.84,2.24,ROOM,.235)
    p=[west.pt(s-1.95,2.86,1.55),west.pt(s+1.95,2.86,1.55),
       west.pt(s+1.95,3.75,.2),west.pt(s-1.95,3.75,.2)]
    m.quad(*p,"30343a")
    low=[west.pt(s-1.95,2.6,1.55),west.pt(s+1.95,2.6,1.55)]
    m.quad(low[0],low[1],p[1],p[0],"30343a")
    m.quad(p[0],p[3],p[2],p[1],"3a3e42")
    for q,l,x in ((p[0],p[3],-1.95),(p[2],p[1],1.95)):
        foot=west.pt(s+x,2.6,.2)
        front=west.pt(s+x,2.6,1.55)
        if x<0: m.quad(foot,front,q,l,"30343a")
        else: m.quad(front,foot,q,l,"30343a")
    m.light(*west.xy(s,1.3),2.5,5.4,"ffcf94")
    if m.detail:
        west.panel(7.5*pitch,1.3,.06,2.6,FRAME,.33)
        for x in (-2.15,2.15):
            q=west.xy(7.5*pitch+x,.62)
            m.beam(west.pt(7.5*pitch+x,4.35,0),(*q,4.35),.05,DARK,5)
            m.column(*q,4.38,.13,.5,lit("ffe0a4"),6,.21)
            m.column(*q,4.88,.27,.2,DARK,6,.05)


def build(m):
    facades(m)
    parapets(m)
    roofscape(m)
    entrances(m)
