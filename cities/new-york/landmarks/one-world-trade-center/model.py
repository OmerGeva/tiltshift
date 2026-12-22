"""SOM's eight triangular glass facets on a square plinth, and the antenna ring."""
from math import pi, tau, cos, sin
from art import rectangle, circle, along, edges, lit, glass, glow, metal, curtain, washed, warm

PLACE=dict(name="One World Trade Center",at=[-74.01317365,40.71300901],group="tower",order=2,
           angle=-29.4,view=[14,-18,253,15.63,62,9],replace=[[0,0,56,56]],detail=26)

SILVER="d3ebee"
DARK="5f7581"
CROWN=metal("d1e1e8")
BLUE=washed("75d9ff")
GLINT=glow("eaf9ff")


def spire(m):
    n=36 if m.detail else 16
    m.column(0,0,417.01,15.65,6.07,DARK,n,12.76)
    for z in (420.8,424.4,427.6):
        m.column(0,0,z,18.56,1.1,"526776",n)
        m.edge(circle(0,0,18.52,n),z+.84,.38,GLINT,5)
    m.column(0,0,428,9.2,3,metal("637683"),n,5.81)
    if m.detail:
        for i,(x,y) in enumerate(circle(0,0,16.65,24)):
            m.column(x,y,417.05,.41,10.59,SILVER,6)
            if not i%3:
                m.beam((x,y,427.95),(x*.17,y*.17,454.11),.153,CROWN,5)
            if not i%4:
                m.column(x,y,428.53,.35,1.32,lit("ff5842"),6)
    m.lathe(0,0,[(3.11,428),(2.28,451.14),(1.6,458),(1.31,490.04),
                 (.98,521.34),(.81,530.4),(.05,541.32)],CROWN,10)
    for i,(z,r) in enumerate([(453,4.6),(468,3.75),(482,3.12),(496,2.82),(511,2.04),(526,1.56)]):
        m.column(0,0,z,r,1.54,DARK,12)
        m.column(0,0,z+1.52,r+.16,.65,GLINT,12)
        if m.detail:
            for x,y in circle(0,0,r*.61,6):
                m.beam((x*1.41,y*1.41,z+1.98),(x*.72,y*.72,z+15.38),.13,BLUE if i<4 else GLINT,4)
        m.light(0,0,z+5,13.3,"6eaeff")
    m.column(0,0,531.03,.84,8.44,lit("bbf0ff"),8,.55)
    m.column(0,0,539.47,.71,1.85,lit("ff6a52"),8,.15)
    m.light(0,0,541.21,17,"fdad85",True)


def build(m):
    # The top is a square rotated 45 degrees. Its corners sit above the
    # midpoints of the base. The transition is eight flat triangles.
    base=rectangle(0,0,62.14,62.14)
    roof=circle(0,0,32.33,4,-pi/2)
    m.prism(base,0,55.91,glass("80a5b0"))
    m.prism(rectangle(0,0,62.67,62.67),55.83,56.76,CROWN)
    for i,((a,b),(p,q)) in enumerate(zip(edges(base),edges(roof))):
        for lo,hi,paint in [(56.75,344.3,0),(344.3,373.14,1),(373.14,397,0),
                           (397,405,2),(405,415.7,1),(415.7,417.02,3)]:
            # One triangle contracts, the other opens up toward the sky.
            for left,right,end,finish,flipped in [(a,b,p,p,False),(b,b,p,q,True)]:
                def side(c,d,z):
                    return (*along(c,d,(z-56.75)/(417.02-56.75)),z)
                tint=[curtain("5392b1" if flipped else "39789d"),
                      glass("7596ae" if flipped else "6289a0"),
                      warm("6096b0"),GLINT][paint]
                m.quad(side(left,end,lo),side(right,finish,lo),side(right,finish,hi),side(left,end,hi),tint)
                if m.detail and paint:
                    for z in range(int(lo)+2,int(hi),4):
                        m.beam(side(left,end,z),side(right,finish,z),.19,SILVER,4)
        for xy in (a,b):
            m.beam((*xy,56.72),(*p,417.04),.58,metal("c8dde2"),6)
    m.cap(roof,417.04,"a5afb3")
    m.edge(roof,417.42,.51,GLINT)
    spire(m)
    if not m.detail:
        return
    for w in m.walls(base):
        # Ribbed glass podium and the four recessed entrances.
        for i in range(40):
            x=(i+.5)*w.length/40
            edge=min(i,39-i)
            y=max(.4,21-edge*1.27)
            w.box(x,y,.27,.57,55.6-y,metal("a8d3db"),.29)
        for j in range(7):
            w.panel(31.07,6.49+j*6.98,61.93,.19,"d8ebee",.23)
        w.box(31.07,.23,17.6,.85,18.9,glass("476773"),.47)
        w.box(31.07,6.52,20.14,6.62,.63,"b5cad2",3.27)
        w.box(31.07,6.28,20.14,6.65,.3,lit("fff2bc"),3.27)
        for i in range(10):
            w.panel(23.34+1.71*i,.28,1.53,5.98,warm("587689"),1.08)
        for i in (-1,1):
            m.light(*w.xy(31.07+i*6.1,3.49),5.27,13.49,"ffe2b5")
            m.light(*w.xy(31.07+i*22.31,2),24.19,34.06,"69d6ff")
