"""Tudor Place with its semicircular temple porch."""
from math import cos, sin, pi
from art import rectangle, warm, washed, shingle, brick
from architecture import bays, pillar
from details import hip, sash, shrub

PLACE = dict(
    name='Tudor Place',
    at=[-77.06306608, 38.91146658],
    angle=11.92,
    group='landmark',
    order=55,
    detail=62,
    replace=[[1.68, 1.15, 4, 4]],
    view=[1.29, -0.62, 5.18, 19.704, 44, -30.92],
)


stucco = "e9cc94"
ivory = washed("fff1d7")
slate = shingle("686365")
panes = warm("405050")


def build(m):
    plan = rectangle(2.73,1.03,14.71,12.12)
    m.prism(plan,-2.47,8.33,stucco)
    hip(m,2.73,1.03,8.33,15.36,12.59,3.47,slate)
    for i,w in enumerate(m.walls(plan)):
        c = w.length/2
        w.box(c,7.98,w.length+.54,.46,.42,ivory,.16)
        if i%2:
            continue
        for j in range(-2,3):
            u = c+2.93*j
            sash(w,u,5.19,1.17,1.96,panes,ivory,arched=False)
            if j:
                sash(w,u,1.28,1.42,2.61,panes,ivory,arched=False)
            else:
                w.arch(u,.52,2.06,3.84,ivory,.094)
                w.arch(u,.52,1.58,3.55,"4d5553",.15)
    # The open temple intersects the house along its diameter.
    cx,cy = 2.73,-4.92
    m.column(cx,cy,-1.87,3.81,2.56,"d8c6a3",28)
    m.column(cx,cy,.68,3.55,.27,ivory,28)
    for j in range(6):
        a = pi+.09+j*(pi-.18)/5
        pillar(m,cx+3.13*cos(a),cy+3.13*sin(a),.95,6.79,.246,"f8ecd7",ivory)
    m.column(cx,cy,7.74,3.68,.68,ivory,28)
    m.dome(cx,cy,8.42,3.59,1.29,"dfdac8",28,6)
    m.light(cx,cy-2.7,2.82,4.25,"e7be81")
    for sign in (-1,1):
        x = 2.73+sign*(19.86 if sign<0 else 16.47)
        w = 8.41 if sign<0 else 9.41
        bays(m,(x,1.11,w,11.62),.87,6.14,stucco,ivory,panes,floors=2,bay=3.04)
        hip(m,x,1.11,6.14,w+.41,12.01,2.29,slate)
        inner = x-sign*w/2
        outer = 2.73+sign*7.35
        mid = (inner+outer)*.5
        length = abs(inner-outer)+.26
        bays(m,(mid,1.25,length,9.04),.68,4.57,stucco,ivory,panes,
             floors=1,bay=2.67,arch=True,sides=[0,2])
        hip(m,mid,1.25,4.57,length,9.12,.91,slate)
        for u in (2.73+sign*5.24,x):
            m.box(u,1.89,7.27,.91,1.16,5.07 if u!=x else 2.68,brick("a06a4f"))
        with m.drape():
            for j in range(5):
                shrub(m,x-3.64+j*1.79,-5.7,.06,.87)
