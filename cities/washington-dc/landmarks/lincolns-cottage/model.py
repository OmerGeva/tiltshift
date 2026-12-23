"""President Lincoln’s Cottage with steep gables and a veranda."""
from art import rectangle, warm, washed, shingle, brick
from details import hip, sash
from architecture import steps

PLACE = dict(
    name='President Lincoln’s Cottage',
    at=[-77.01175751, 38.9417122],
    angle=1.54,
    group='landmark',
    order=58,
    detail=62,
    replace=[[-0.63, -0.15, 4, 4]],
    view=[-0.3, -0.88, 4.93, 20.022, 44, 17.46],
)


plaster = "eedbbd"
wood = "815234"
green = "354f47"
roof = shingle("645750")
trim = washed("fff1d6")
pane = warm("415351")


def gable(m,x,y,w,d,base,rise):
    m.box(x,y,-2,w,d,base+2,plaster)
    plan = rectangle(x,y,w,d)
    hip(m,x,y,base,w+.24,d+.44,rise,roof,ridge=d+.44)
    for i,wall in enumerate(m.walls(plan)):
        if i%2:
            continue
        c = w/2
        a,b = wall.pt(-.12,base,.23),wall.pt(w+.12,base,.23)
        p = wall.pt(c,base+rise,.23)
        m.tri(a,b,p,plaster)
        m.rail([a,p,b],.16,wood)
        wall.arch(c,base+.31,1.06,1.64,pane,.32)
        if m.detail:
            wall.box(c,base+rise-1.17,.17,.31,1.52,wood,.31)
            for k in (-1,1):
                wall.box(c+k*w*.26,base-.43,.17,.42,.74,wood,.17)


def build(m):
    m.box(-3.23,.51,-2,19.82,10.91,9.12,plaster)
    hip(m,-3.23,.51,7.12,20.19,11.23,3.94,roof,ridge=17.42)
    gable(m,-8.73,1.35,7.91,14.1,7.07,4.21)
    gable(m,.31,1.04,5.31,13.71,7.15,3.91)
    for x,y,w,d in [(11.5,1.74,12.43,9.52),(-15.08,-.53,6.47,6.69)]:
        m.box(x,y,-1.95,w,d,8.51,plaster)
        hip(m,x,y,6.56,w+.34,d+.38,3.26,roof)
    for x,y,w,d in [(-8.73,1.35,7.91,14.1),(.31,1.04,5.31,13.71),
                    (11.5,1.74,12.43,9.52),(-15.08,-.53,6.47,6.69)]:
        for i,wall in enumerate(m.walls(rectangle(x,y,w,d))):
            if i%2:
                continue
            for j in range(round(w/3.1)):
                s = (j+.5)*w/round(w/3.1)
                for z in (1.31,4.49):
                    sash(wall,s,z,1.13,1.83,pane,trim,arched=False)
                    if m.detail:
                        for sign in (-1,1):
                            wall.box(s+.89*sign,z+.1,.38,.13,1.76,green,.04)
    # Long south veranda, chamfered posts and brackets.
    m.box(-3,-7.11,-1,20.22,3.32,2.04,"b79a78")
    m.box(-3,-7.08,3.96,20.72,3.64,.29,wood,top=roof)
    for j in range(8):
        x = -12.58+j*2.74
        m.column(x,-8.46,1.04,.16,2.92,wood,8)
        if m.detail:
            for sign in (-1,1):
                m.beam((x,-8.46,3.17),(x+.67*sign,-8.46,3.96),.097,wood,5)
    steps(m.walls(rectangle(-3,-7.11,20.22,3.32))[0],10.11,1.04,3.48,1.85,1.43,trim,rails=.21)
    for x in (-9.11,1.87,12.23):
        z = 11.39 if x<10 else 10.21
        m.box(x,1.04,7,.94,1.22,z-7,plaster)
        m.box(x,1.04,z,1.1,1.36,.35,brick("a15a3f"))
    m.light(-3,-8,2.58,4.26,"ffbe73")
