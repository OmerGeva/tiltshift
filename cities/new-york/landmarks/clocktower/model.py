"""Gair's 1914 factory on Main Street. Separate hip and glazed roof lantern.
The cornice, clock openings and bay rhythm follow LP-2279, fig. 35.
"""
from art import glass, lit, warm, washed, ashlar, metal, rectangle, along, edges
from details import roundel, bench, shrub, planter
from lofts import works, segment

PLACE = dict(name="Clocktower Building",group="building",order=62,
             at=[-73.99022491,40.70355498],angle=-2.26,
             view=[-7,5,38,18.39,60,126],anchor=[-12,1,81.7],
             replace=[[0,0,30,43]],detail=76)
STONE="dfd3bd"
EDGE="fae8c7"
TAN="c9bca6"
BRONZE=metal("477b70")
SLATE=metal("535563")
PANE=glass("4c606e")
LAMP=lit("ffcc73")
TOP=73.82


def clock(m):
    x,y=-12.19,.86
    walls=rectangle(x,y,18.18,17.9)
    m.prism(walls,50.63,TOP,STONE)
    for j,w in enumerate(m.walls(walls)):
        s=w.length*.5
        w.box(s,TOP-.28,w.length+.59,.49,.34,TAN,.18)
        w.box(s,67.9,w.length+.35,.44,.23,EDGE,.12)
        # Four bronze chapter rings within receding circular surrounds.
        level=70.52
        if m.detail:
            roundel(w,s,level,3.39,STONE,TAN,.28,.31,26)
            roundel(w,s,level,2.872,TAN,BRONZE,.36,.27,32)
            w.clock(s,level,2.28,.48,washed("f0e7bc"),"305e57",10,9)
            for k in range(4):
                w.box(w.length*k/3,51.1,.65,.34,16.61,EDGE,.15)
        else:
            roundel(w,s,level,2.88,washed("ffedbf"),BRONZE,.32,.7,12)
        for k in (-1,1):
            p=s+k*6.05
            w.panel(p,68.72,3.93,1.94,warm("646f78"),.077)
            for i in range(3):
                z=53.85+4.36*i
                tint=warm("526372") if (i+j*k)%4==1 else PANE
                if i==2:w.arch(p,z,4.75,4.55,tint,.09)
                else:w.panel(p,z,4.68,2.86,tint,.09)
                w.panel(s,z,1.55,2.81,tint,.075)
                if not m.detail:continue
                for d in (-.83,.83):
                    w.panel(p+d,z,.143,3.61 if i==2 else 2.88,"48494b",.122)
                w.panel(p,z+1.58,4.72,.125,"48494b",.128)
                w.box(p,z-.23,4.94,.35,.21,EDGE,.145)
            if m.detail:
                w.panel(p,69.53,3.97,.107,"4a4646",.125)
                for b in (-.697,.697):
                    w.panel(p+b,68.73,.115,1.97,BRONZE,.12)
        if j in (1,2,3):
            m.light(*w.pt(s,67.5,2.12),9.5,"ffc474")
    eaves=rectangle(x,y,18.7,18.46)
    hip=rectangle(x,y,6.49,6.15)
    m.prism(eaves,TOP,81.13,SLATE,SLATE,hip)
    m.box(x,y,81.1,6.22,5.95,3.42,PANE)
    m.box(x,y,84.47,6.61,6.31,.33,SLATE)
    if not m.detail:return
    for j,((a,b),(u,v)) in enumerate(zip(edges(eaves),edges(hip))):
        def roof(s,t):
            p=along(along(a,b,s),along(u,v,s),t)
            return (*p,TOP+.079+(81.13-TOP)*t)
        m.beam(roof(0,0),roof(0,1),.114,"666574")
        for k in range(1,15):
            m.wire(roof(k/15,.008),roof(k/15,.99),.024,"464754")
        for i in (-3,-2,-1,1,2,3):
            s=.5+i*.128
            t=.56 if i in (-1,1) else .106
            m.quad(roof(s-.039,t),roof(s+.039,t),roof(s+.039,t+.167),roof(s-.039,t+.167),
                   LAMP if (j+i)%4 else PANE)
        wall=m.wall(u,v)
        for i in range(4):
            wall.box(wall.length*i/3,81.1,.205,.28,3.41,SLATE,-.055)


def build(m):
    front=(-21.12,-30.32)
    back=(-21.54,32.03)
    lower=[front,(20.98,-30.04),(20.89,-16.72),(24.2,-16.69),(23.97,17.64),
           (10.94,17.55),(10.91,21.84),(14.14,21.86),(14.07,32.27),back]
    m.prism(lower,-2,10.02,STONE,TAN)
    body=[front,(14.6,-30.08),(14.38,-21.1),(12.19,-21.1),(12.11,-.63),
          (14.8,-.63),(14.72,8.14),(12.08,8.14),(12.01,17.4),(10.91,17.4),
          (10.91,21.84),(14.14,21.86),(14.07,32.27),back]
    m.prism(body,-1.71,52.33,STONE,"a79d94")
    west=m.wall(back,front)
    for w,n in [(west,11),(m.wall(front,body[1]),7),(m.wall(body[-2],back),6)]:
        works(w,n,12,.96,52.13,3,EDGE,True)
        if m.detail:
            w.box(w.length/2,47.91,w.length+.24,.37,.232,EDGE,.171)
            for i in range(n):
                segment(w,(i+.5)*w.length/n,4.05,w.length/n-.88,.39,.42,TAN,.235)
    works(m.wall((12.19,-21.1),(12.11,-.63)),4,10,10.91,52.16,3,EDGE,far=True)
    west.box(31.19,7.91,16.77,.95,.51,TAN,.28)
    west.box(31.19,8.45,17.24,1.29,.25,EDGE,.39)
    west.arch(31.19,.51,4.47,5.47,PANE,.25)
    if m.detail:
        for i in (-8.46,-2.83,2.83,8.46):
            west.box(31.2+i,-.44,.76,.87,8.44,ashlar(STONE),.17)
        for a,b in edges(body):
            wall=m.wall(a,b)
            wall.box(wall.length*.5,52.31,wall.length,.31,.72,EDGE)
    if m.detail:
        # A small terrace on each side of the full-height mechanical core.
        for i in range(2):
            y=18.93-i*38.15
            m.box(-11.34,y,52.31,16.43,15,.117,"c6a783")
            for v in (-6.78,6.78):
                m.box(-11.34,y+v,52.39,16.12,.77,.61,"877363")
                for u in range(10):
                    shrub(m,-18.5+u*1.62,y+v,53.26,.85,"718545",6)
            for j in (-1,1):
                bench(m,-10.94,y+3.67*j,52.46,4.2,0 if j==1 else 3.14)
                planter(m,-15.19,y+3.64*j,52.43,.92)
            for k in range(20):
                m.box(-18.9+k*.8,y,52.424,.024,12.27,.012,"8b7766")
        for i in range(3):
            m.box(4.21,18.72+i*4.28,52.33,4.34,2.72,1.22,TAN)
            for a in (3.23,5.2):
                m.column(a,18.72+i*4.28,53.55,.768,.143,"898579",10)
    m.box(-3.07,-10.19,52.28,6.51,15.27,4.12,"9d9387",top="cfc8b8")
    m.box(11.61,-25.51,52.28,4.74,8.72,2.34,TAN)
    m.box(12.02,26.68,52.28,4.32,9.09,2.39,TAN)
    clock(m)
