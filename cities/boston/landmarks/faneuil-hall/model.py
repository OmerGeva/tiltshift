"""Faneuil Hall. Seven-bay gables, east cupola and the gilded grasshopper."""
from math import sin,cos,tau,pi
from art import brass, brick, shingle, rectangle,circle,metal,window,glass,lit,washed,warm
from details import hip,sash,roundel,statue,lamp,planter,doric,bench,pediment

PLACE=dict(name="Faneuil Hall",group="civic",order=6,at=[-71.05624539,42.3600292],
           angle=8.33,replace=[[0,0,25,22]],view=[0,0,13,19.02,56,104],detail=61)
BRICK=brick("a95344")
CORNER="974b41"
PIER=brick("b76350")
STONE="fbebd2"
TRIM="e1ccb2"
ROOF=shingle("596673")
GOLD=brass("ffcd66")
GLASS=glass("425064")
WINDOW=warm("455569")
DARK="543936"


def grasshopper(m,x,y,z):
    m.column(x,y,z,.051,2.61,GOLD,5)
    m.dome(x,y,z+.55,.23,.24,GOLD,7,3)
    m.beam((x,y-.99,z+1.94),(x,y+.66,z+1.81),.074,GOLD,7,.284)
    m.lathe(x,y+.65,[(.14,z+1.7),(.285,z+1.87),(.237,z+2.15),(.03,z+2.23)],GOLD,7)
    for side in [-1,1]:
        m.rail([(x+side*.16,y+.3,z+1.81),(x+side*.21,y-.27,z+2.34),(x+side*.25,y-.62,z+1.61)],.059,GOLD)
        m.beam((x+side*.13,y+.69,z+2.12),(x+side*.32,y+.92,z+2.59),.025,GOLD)


def cupola(m):
    x,y=12.87,-.12
    walls=rectangle(x,y,6.07,6.08)
    m.prism(walls,20.61,25.86,STONE)
    for w in m.walls(walls):
        if m.detail:
            sash(w,w.length/2,23.07,1.03,1.73,GLASS,TRIM,arched=False)
            for s in (-1,1):w.box(w.length/2+s*2.78,21.71,.38,.28,3.9,TRIM,.071)
    m.box(x,y,25.56,6.69,6.69,.57,TRIM,top=ROOF)
    m.column(x,y,26,3.03,.59,STONE,8,phase=pi/8)
    walls=circle(x,y,2.73,8,pi/8)
    m.prism(walls,26.56,31.3,STONE)
    for w in m.walls(walls):
        a=w.length/2
        w.arch(a,26.78,1.52,3.94,WINDOW,.064)
        if m.detail:
            doric(m,*w.a,26.65,4.21,.173,STONE,TRIM)
            for j in range(9):
                w.panel(a,26.93+j*.31,1.46,.086,DARK,.153)
    m.column(x,y,30.87,3.23,.48,STONE,8,phase=pi/8)
    m.dome(x,y,31.29,3.06,2.77,metal('efd390'),12,5)
    m.column(x,y,33.98,.68,.33,GOLD,10,.27)
    if m.detail:
        grasshopper(m,x,y,34.23)
        for p,q in circle(x,y,4.27,4,pi/4):m.light(p,q,28.14,7.82,"f6ad61")


def build(m):
    walls=rectangle(0,0,32.02,25.23)
    m.prism(walls,0,17.39,BRICK)
    hip(m,0,0,17.36,32.28,25.78,5.31,ROOF,32.28)
    for i,w in enumerate(m.walls(walls)):
        a=w.length*.5
        for z,d,h,c in [(0,.66,.68,"a39a88"),(5.13,.66,.46,STONE),(10.8,.88,.43,TRIM),
                        (16.97,.93,.49,STONE),(17.38,1,.21,TRIM)]:
            w.box(a,z,w.length+d,d,h,c)
        n=7 if i%2 else 9
        if i%2:
            pediment(w,a,17.51,w.length+.4,5.28,BRICK,TRIM,.22)
            w.arch(a,17.52,8.18,4.31,STONE,.29)
            w.arch(a,17.52,7.61,3.94,BRICK,.315)
            w.arch(a,17.53,3.39,1.78,STONE,.36)
            w.arch(a,17.53,2.86,1.51,WINDOW,.4)
            if m.detail:
                for side in [-1,1]:
                    roundel(w,a+side*5.71,19.08,.82,GLASS,TRIM,.37,.185)
                    m.beam(w.pt(a,17.56,.45),w.pt(a+side*.86,18.7,.45),.053,STONE)
                w.panel(a,17.57,.123,1.46,STONE,.49)
        for j in range(n):
            k=(w.length-1.16)/n
            s=(j+.5)*k+.58
            if 1<j<n-2 or (i%2==0 and j%2):
                w.arch(s,.23,2.34,4.36,TRIM,.079)
                w.arch(s,.27,2.04,4.12,WINDOW,.14)
                w.panel(s,.23,2.06,2.85,DARK,.2)
                if m.detail:
                    w.panel(s,.28,.14,2.81,PIER,.26)
                    w.panel(s,3.12,2.13,.17,STONE,.26)
            else:
                sash(w,s,.91,1.61,3.54,WINDOW,TRIM)
            sash(w,s,6.56,1.37,3.5,WINDOW if j%4 else GLASS,STONE)
            if i%2:
                sash(w,s,11.99,1.22,3.49,WINDOW if j%3 else GLASS,STONE)
            else:
                sash(w,s,11.71,1.57,2.58,WINDOW if j%3 else GLASS,STONE,arched=False)
                w.arch(s,15.21,1.91,1.02,STONE,.09)
                w.arch(s,15.32,1.54,.82,WINDOW,.13)
            if not m.detail:continue
            for z,h in [(5.59,5.24),(11.26,5.71)]:
                u=s+k/2
                w.box(u,z,.66,.46,h,PIER,.04)
                w.box(u,z+.02,.87,.54,.26,TRIM,.15)
                w.box(u,z+h-.23,.93,.49,.24,TRIM,.14)
            if j%2==0:
                m.light(*w.xy(s,2.14),6.34,10.6,"de9f61")
            if j in (1,7) and not i%2:
                x,y=w.xy(s,-4.67)
                m.box(x,y,18.91,1.36,1.55,3.36,CORNER)
                m.box(x,y,22.26,1.49,1.66,.27,BRICK,top=ROOF)
            elif not i%2 and not j%2:
                w.box(s,19.71,1.81,4.95,1.82,STONE,-8.74,top=ROOF)
                roundel(w,s,20.77,.76,WINDOW,STONE,-6.21,.12,12)
                w.panel(s,20,.069,1.46,TRIM,-6.14)
                w.panel(s,20.69,1.48,.079,TRIM,-6.14)
    cupola(m)
    with m.drape():
        m.box(0,0,.104,36.21,29.39,.13,"b99982")
        if m.detail:
            for x in (-20.44,20.45):
                for y in (-10.1,10.1):
                    lamp(m,x,y,.24,4.82)
                    planter(m,x,y*.61,.24,.86,"bba992",bloom="e68c69")
            statue(m,-28.63,.16,.23,1.47,metal("455451"),"c2b5a4")
            for y in [-8.56,8.56]:bench(m,-28.02,y,.23,3.01,-pi*.5)
