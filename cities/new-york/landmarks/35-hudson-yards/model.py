"""35 Hudson Yards. Limestone piers curl past four recessed window walls.
The pool and terrace sit on the south shoulder, off the main shaft.
"""
from math import cos,sin,pi
from art import glass, metal, glow, window, warm, washed, along, edges, rectangle, lit, curtain, curved_glass
from architecture import fins, ribbon
from skyline import SILVER, GLINT, CHARCOAL
from details import planter

PLACE=dict(name="35 Hudson Yards",at=[-74.0022676,40.75464485],angle=-29,
           group="tower",order=54,detail=54,frame=381,replace=[[0,0,51,55]],clear=[[0,0,41,52]],
           view=[2,0,174,16.50,63,65])
LIME="ede4cf"
PIER=washed("f8e8c8")
BRASS=metal("bc9566")
COVE=glass("275675")
BLUE=curved_glass("467c9c")
SHELL=curtain("5886a0")
SHADOW=glass("203e55")


def petals(detail):
    # Pinwheel plan, repeated at quarter turns. Long convex bays face the
    # surrounding parks. Returns at the end of each bay stay in shade.
    n=9 if detail else 4
    a,b,c=(12.37,-1.04),(13.07,-.76),(17.12,1.35)
    d,e,f,g=(16.99,4.6),(14.12,11.89),(11.37,14.13),(1.04,12.37)
    def arc(u,v,w,x,t):
        return along(along(along(u,v,t),along(v,w,t),t),along(along(v,w,t),along(w,x,t),t),t)
    line=[a,b,c]+[arc(c,d,e,f,(i+1)/n) for i in range(n)]+[along(f,g,.92)]
    out=[]
    for i in range(4):
        out.append(line)
        line=[(-y,x) for x,y in line]
    return out


def build(m):
    low=[(-24.2,-29),(22.9,-29),(28.26,28.38),(-23.85,28.92)]
    upper=[(-21.6,-27.2),(19.1,-27.2),(24.65,28.4),(-21.61,28.4)]
    m.prism(low,-3,11.32,glass("346075"))
    m.prism(low,11.32,46.32,SHELL,"d8cfc0")
    m.prism(upper,46.25,84.38,SHELL,"aaa9a1")
    m.edge(low,46.27,.37,BRASS)
    m.edge(upper,84.36,.41,SILVER)
    for z,base in ((19.75,low),(41.51,low),(79.64,upper)):
        belt(m,base,z,4.01)
    lobes=petals(m.detail)
    for i,part in enumerate(lobes):
        line=part+lobes[(i+1)%4][:1]
        roof=(301.18,258.33,306.7,304.81)[i]
        points=[(x+2.2,y+2.48) for x,y in line]
        closed=points+[(2.2,2.48)]
        m.sides(closed,84.37,closed,roof,BLUE)
        m.cap(closed,roof,"9cafb3")
        m.edge(closed,roof,.28,GLINT)
        for j,(a,b) in enumerate(zip(points,points[1:])):
            w=m.wall(a,b)
            if j==1 or j==len(points)-3:
                w.box(0,84.29,1.02,.87,roof-84.26,PIER,.32)
                if j==1:
                    w.box(w.length*.5,roof-27.12,w.length,.75,27.16,SHADOW,.13)
            if m.detail:
                n=max(1,round(w.length/2.08))
                for s in range(n):
                    w.box(w.length*s/n,84.4,.172,.321,roof-84.3,LIME,.19)
                for z,h in [(145,6.08),(250.29,3.84),(roof-6.48,6.16)]:
                    if z+h<=roof:w.panel(w.length*.5,z,w.length,h,COVE,.08)
                w.box(w.length*.5,roof-2.87,w.length,.46,.65,PIER,.21)
        if m.detail:
            cx=sum(x for x,y in points)/len(points)
            cy=sum(y for x,y in points)/len(points)
            m.box(cx*.86,cy*.86,roof,6.84,6.29,1.66,"698193",top="c5c7c6",bottom=False)
            m.column(cx*.86,cy*.86,roof+1.64,2.42,.28,"7b8b93",10)
            m.light(cx,cy,roof+3,11,"ffba58")
    m.box(2.2,2.48,84.32,10.04,10.04,213.85,SHELL)
    m.column(2.71,5.24,298.32,.32,13.51,SILVER,7,.14)
    m.column(2.71,5.24,311.76,.231,.46,lit("ff6f44"),6)
    m.light(2.71,5.24,312.21,11,"ff7441",True)
    if not m.detail:return
    for base,z,h in [(low,-2.7,49.1),(upper,46.39,38.07)]:
        for wall in m.walls(base):
            n=round(wall.length/2.8)
            for j in range(n):wall.box(wall.length*j/n,z,.29,.67,h,LIME,.19)
            if z<0:
                wall.panel(wall.length*.5,z,wall.length,13.17,warm("587684"),.102)
    # Roof deck with a row of lounges and a raised blue lap pool.
    for w,d,z,paint in [(22.4,6.2,84.39,"eae5d8"),(21.6,5.42,85.01,glass("59c8cf"))]:
        m.box(-4,-21.42,z,w,d,.64 if z<85 else .053,paint,bottom=False)
    for i in range(9):
        m.box(-15+2.42*i,-25.38,84.38,1.04,1.94,.42,"faf1d3",bottom=False)
    for x in (-18,12,14.41):
        planter(m,x,-23.35,84.39,.99)
        m.light(x,-22.88,86,11,"ffbb5b")
    for s in [-14,-5,4,13]:m.light(s,-30.2,6.74,17,"ffba66")


def belt(m,ring,z,h):
    for w in m.walls(ring):
        w.panel(w.length/2,z,w.length,h,SHADOW,.08)
        w.panel(w.length/2,z-.31,w.length,.35,BRASS,.14)
