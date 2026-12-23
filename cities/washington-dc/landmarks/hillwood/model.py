"""Hillwood’s Georgian Revival mansion."""
from art import rectangle, warm, washed, brick, shingle
from architecture import bays, portico
from details import hip, shrub, sash, lamp

PLACE = dict(
    name='Hillwood Estate, Museum and Gardens',
    at=[-77.05259637, 38.94364547],
    angle=11.93,
    group='museum',
    order=57,
    detail=62,
    replace=[[-0.34, 0.74, 4, 4]],
    view=[0.09, 0.0, 6.49, 19.313, 49, 144.07],
)


red = brick("aa604c")
white = washed("f2ecdc")
slate = shingle("5d636a")
pane = warm("36464a")


def build(m):
    main = rectangle(-3,0,42.12,20.81)
    bays(m,main,1.37,9.18,red,white,[pane,"364650","37424b"],bay=3.18,width=.37,
         floors=2,cap=slate)
    hip(m,-3,0,9.18,42.59,21.17,5.34,slate,ridge=30.18)
    for i,wall in enumerate(m.walls(main)):
        if i%2:
            continue
        c = wall.length/2
        portico(wall,c,1.38,10.26,4.16,6.63,4,white,white,run=3.07,drop=1.8,
                rise=2.01,base=-2.43,radius=.34)
        wall.arch(c,1.38,2.31,3.43,"413c31",.37)
        m.light(*wall.xy(c,2.56),3.19,7.41,"ffcb81")
        if not m.detail:
            continue
        for j in (-4,-3,-2,-1,1,2,3,4):
            u = c+3.71*j
            wall.box(u,9.51,1.79,3.78,2.34,white,-2.19)
            sash(wall,u,9.76,1.27,1.71,pane,white,-.22,False)
            a,b = wall.pt(u-1.11,11.85,-.17),wall.pt(u+1.11,11.85,-.17)
            p = wall.pt(u,12.76,-.17)
            m.tri(a,b,p,white)
            for sign,v in [(-1,a),(1,b)]:
                m.quad(v,wall.pt(u+sign*1.11,11.85,-5.6),wall.pt(u,12.76,-7.16),p,slate)
    for x,y,d in [(-24,7.5,8.11),(14.54,9.94,9.52),(24.17,4.72,11.71)]:
        bays(m,(x,y,10.64,d),.71,6.46,red,white,pane,bay=3.21,floors=2)
        hip(m,x,y,6.46,11.17,d+.49,2.77,slate)
    for x in [-19.74,-12.17,6.14,14.06]:
        m.box(x,.19,11.12,1.38,2.41,4.01,red)
        m.box(x,.19,15.13,1.58,2.58,.32,white)
    for x in (-13.5,7.5):
        m.box(x,-11,.19,8.24,1.61,.44,"bfa893")
        for j in range(6):
            shrub(m,x-3.4+1.36*j,-11.02,.63,.73)
        lamp(m,x,-12.26,.16,2.91)
