"""The National Academy of Sciences on Constitution Avenue."""
from art import rectangle, ashlar, warm, glass, metal, washed, standing_seam
from architecture import steps, mechanical
from details import hip, sash

PLACE = dict(
    name='National Academy of Sciences Building',
    at=[-77.04776787, 38.8930896],
    angle=0,
    group='landmark',
    order=98,
    detail=62,
    replace=[[-0.81, -2.18, 4, 4]],
    view=[0.0, -3.94, 9.1, 18.483, 53, -27],
)


marble = ashlar("eaddbd")
gold = "e7c995"
coping = washed("e8d5ab")
bronze = metal("5b503d")
copper = standing_seam("709181")
panes = warm("465b58")


def addition(m,plan,z,h,sides):
    m.prism(plan,-3.01,h,marble,"b9b5a9")
    for i,w in enumerate(m.walls(plan)):
        if i not in sides:
            continue
        c = w.length/2
        n = max(1,round(w.length/4.81))
        for j in range(n):
            s = (j+.5)*w.length/n
            w.panel(s,z,2.61,h-z-1.71,bronze,.072)
            for k in range(3):
                w.panel(s,z+.23+k*(h-z-1.71)/3,2.11,(h-z-1.71)/3-.39,
                        panes if k==1 else glass("424d51"),.116)
            if m.detail:
                w.panel(s,z,.1,h-z-1.71,bronze,.17)
        w.box(c,h-.63,w.length+.58,.69,.67,gold,.19)


def build(m):
    addition(m,rectangle(0,18.45,48.53,27.69),1.63,15.52,[0,1,2,3])
    addition(m,rectangle(-31.56,-1.84,14.97,49.12),1.22,14.34,[0,2,3])
    addition(m,rectangle(33.79,-1.84,10.04,49.12),1.22,14.34,[0,1,2,3])
    mechanical(m,0,24.07,15.52,27.86,9.76,2.11,"969990",vents=4)
    for x in (-31.54,33.78):
        m.box(x,3.21,14.35,5.24,21.17,1.58,copper)
    # Pale battered end walls frame the original south block.
    m.box(0,-16.47,-2.81,78.04,33.02,5.56,"b6a78d")
    plan = rectangle(0,-16.47,78.04,33.02)
    upper = rectangle(0,-16.47,77.45,32.42)
    m.prism(plan,2.75,15.02,marble,"adae98",roof=upper)
    for w in m.walls(plan):
        c = w.length/2
        w.box(c,2.51,w.length+.47,.84,.44,"e3cc9f",.14)
        w.box(c,13.86,w.length+.15,.75,.66,coping,.07)
        w.box(c,14.93,w.length+.48,.92,.36,bronze,.11)
    hip(m,0,-16.47,15.1,78.27,33.34,3.44,copper)
    # Shallow polygonal lantern above the vaulted Great Hall.
    m.column(0,-11.27,15.09,13.48,3.72,marble,12)
    m.column(0,-11.27,18.81,13.97,.33,bronze,12)
    m.dome(0,-11.27,19.14,13.84,2.52,copper,24,5)
    front = m.walls(plan)[0]
    c = front.length/2
    for i in range(-5,6):
        u = c+6.12*i
        if not i:
            continue
        front.panel(u,3.41,3.24,9.09,bronze,.094)
        sash(front,u,5.49,2.57,6.58,panes,bronze,.15,arched=False)
        if m.detail:
            for v in (-.84,-.41,.41,.84):
                front.panel(u+v,5.43,.083,6.69,bronze,.26)
            for j in range(4):
                front.box(u-.99+.66*j,15.29,.25,.27,.37,bronze)
    front.box(c,-1.58,7.97,1.63,15.37,marble,.64)
    front.box(c,12.92,8.74,2.27,.89,gold,.95)
    front.panel(c,2.72,5.13,9.99,bronze,1.54)
    front.panel(c,8.67,4.52,3.44,panes,1.59)
    for k in (-1,1):
        front.panel(c+k*1.15,2.73,2.21,5.76,metal("806b48"),1.64)
        m.light(*front.xy(c+3.86*k,3.17),5.21,7.16,"ffc786")
    steps(front,c,2.75,13.62,6.24,3.51,marble,count=16,out=1.49,rails=.87)
