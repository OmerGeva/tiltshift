"""Polychrome brick galleries radiating from an octagonal rotunda."""
from math import pi
from art import rectangle, circle, warm, brick, shingle, glass, brass, metal
from architecture import bays
from details import hip, roundel

PLACE = dict(
    name='Arts and Industries Building',
    at=[-77.0244819, 38.88818329],
    angle=0,
    group='museum',
    order=25,
    detail=62,
    replace=[[-0.46, -0.25, 4, 4]],
    view=[0.0, 0.0, 12.47, 17.828, 50, 152],
)


red = brick("b76249")
dark = brick("7b392f")
ochre = "d9a060"
roof = shingle("607782")
windows = [warm("504550"),"3e434e",warm("654b42"),"4b4952"]


def pavilion(m,x,y,w,d,h,levels):
    bays(m,(x,y,w,d),.65,h,red,ochre,windows,floors=levels,bay=3.94,
         arch=True,base=-2.4,piers=True,cap=roof)
    for wall in m.walls(rectangle(x,y,w,d)):
        wall.box(wall.length/2,h-1.36,wall.length+.26,.42,.61,dark,.2)
        wall.panel(wall.length/2,h-1.03,wall.length,.19,ochre,.43)
        wall.panel(wall.length/2,1.46,wall.length,.23,dark,.17)
        if m.detail:
            for j in range(round(wall.length/2.25)):
                wall.panel(1.13+j*2.25,h-1.27,.34,.37,ochre,.45)


def build(m):
    # Greek cross with a roof lantern over each arm.
    m.box(0,0,-3.65,91.4,91.4,13.9,red,top="8b8882")
    for sign in (-1,1):
        for x,y,w,d in ((sign*28.63,0,39.1,21.2),(0,sign*28.63,21.2,39.1)):
            m.box(x,y,10.25,w,d,4.09,red)
            hip(m,x,y,14.34,w+.44,d+.44,5.36,roof,ridge=34)
            m.box(x,y,19.56,4.3 if y else 32,32 if y else 4.3,.78,"693931",top=glass("7c9a9d"))
        for other in (-1,1):
            x,y = sign*25.4,other*25.4
            for j in range(3):
                u = x+9.31*(j-1)
                hip(m,u,y,10.27,9.3,28.8,3.26,roof,ridge=25.1)
                m.box(u,y,13.51,2.53,25.33,.57,"c59775",top=glass("97a59c"))
            pavilion(m,sign*43.8,other*43.8,12.94,12.94,15.87,2)
            hip(m,sign*43.8,other*43.8,15.87,13.4,13.4,4.29,roof,ridge=1.59)
    for i,w in enumerate(m.walls(rectangle(0,0,91.4,91.4))):
        for side in (-1,1):
            s = w.length/2+side*23.76
            for j in range(6):
                v = s+(j-2.5)*4.07
                w.arch(v,1.35,2.73,7.63,windows[j%4],.112,6 if m.detail else 3)
                w.box(v+1.89,.25,.43,.42,9.91,ochre,.11)
            w.panel(s,9.43,26.64,.39,ochre,.17)
        x,y = w.xy(w.length/2,.1)
        pavilion(m,x,y,10 if i%2 else 20.76,20.76 if i%2 else 10,16.14,2)
        s = w.length/2
        w.arch(s,.1,8.84,14.73,ochre,5.61)
        w.arch(s,.14,7.81,14.27,warm("3f3c4a"),5.72)
        w.box(s,6.81,8.2,.46,.43,ochre,5.91)
        if m.detail:
            roundel(w,s,10.68,2.71,glass("698892"),ochre,5.96,.23)
        m.light(*w.xy(s,8.81),3.61,12,"ffa960")
        for side in (-1,1):
            u,v = w.xy(s+side*8.6,3.06)
            m.column(u,v,1.7,2.11,16.57,red,8)
            m.column(u,v,18.27,2.33,5.27,roof,8,.17)
            m.column(u,v,23.54,.16,1.12,brass("dca366"),6,.08)
    plan = circle(0,0,15.25,8,pi/8)
    m.prism(plan,10.16,22.4,red)
    for w in m.walls(plan):
        for j in range(3):
            w.arch(w.length*(j+.5)/3,17.66,2.4,3.93,windows[j],.14,6 if m.detail else 3)
        w.box(w.length/2,22.06,w.length+.51,.82,.54,ochre,.07)
    m.column(0,0,22.6,15.76,4.7,metal("567b82"),8,4.47,phase=pi/8)
    m.column(0,0,27.3,4.48,1.54,glass("8cb0ad"),8,3.41)
    m.column(0,0,28.84,3.53,.84,roof,8,.24)
