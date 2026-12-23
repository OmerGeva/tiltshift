"""Gotham Point North, looking across the river toward Hunters Point."""
from random import Random

from art import brick, glass, metal, window

PLACE = dict(name="Gotham Point North Tower", at=[-73.9612, 40.73935],
             angle=26.55, group="tower", detail=84, anchor=[-20, -2, 186],
             view=[-15, 0, 89, 17.34, 55, 115], replace=[[-5, 0, 35, 30]])

BASE = [(-36.7,-19.4), (37.8,-19.4), (9.2,34.6), (-3,31.4),
        (-11.8,29.3), (-23.1,28.4), (-23.2,26.7), (-26.3,26.9),
        (-26.6,24.5), (-29.6,24.5), (-30,19.6), (-34.5,19.8)]
SHAFT = [(-36,-19), (-5,-19), (-5,15), (-34.2,15)]
WING = [(-4,-18), (34,-18), (23,3), (-4,3)]
RUSSET = brick("a66050")
SALMON = brick("bf7960")
SILL = metal("becbd0")
FRAME = metal("38424c")
PANE = glass("507080")
ROOF = metal("84898b")


def room(f, i, side):
    key = Random(side*10000 + f*100 + i).randrange(211)
    if key < 30:
        return window("ffcd90" if key < 19 else "ffebbd")
    return None


def podium(m):
    m.prism(BASE, 0, 14, brick("83473e"), ROOF)
    for k, wall in enumerate(m.walls(BASE)):
        n = int(wall.length / 3.15)
        if not n:
            continue
        step = wall.length/n
        for i in range(n):
            s = (i+.5)*step
            wall.panel(s, .4, step*.8, 5, PANE)
            for j in range(2):
                wall.panel(s, 6.2+j*3.65, step*.64, 2.8, room(j,i,k) or PANE)
            if m.detail and i%3 == 0:
                wall.box(s-step*.45, 0, .55, .42, 13.9, RUSSET)
        if k == 0:
            wall.box(16, 4.65, 10, 3.4, .45, FRAME, 1.45)
            wall.panel(16, 5.5, 10, 2.8, FRAME, .18)
            for i in range(5):
                wall.panel(12+i*2, .1, 1.85, 4.45, glass("294456"), .22)
    m.prism(WING, 14, 41, SALMON, ROOF)
    for k, wall in enumerate(m.walls(WING)):
        n = round(wall.length/3.1)
        step = wall.length/n
        for f in range(8):
            z = 14.3+3.25*f
            wall.panel(wall.length/2, z, wall.length, 2.53, PANE)
            for i in range(n):
                s = (i+.5)*step
                light = room(f,i,k+12)
                if light:
                    wall.panel(s,z+.16,step*.54,2.17,light,.11)
                if (i+2*f)%5 == 1:
                    wall.panel(s-step*.36,z,step*.28,2.53,RUSSET,.15)
                elif m.detail:
                    wall.panel(s-step*.46,z,.12,2.53,FRAME,.16)
        wall.panel(wall.length/2,40.7,wall.length,.3,SILL)
    m.box(8,-7,41,13,6,2.4,ROOF)
    m.box(3,14,14,17,13,6,RUSSET,top=ROOF)


def build(m):
    podium(m)
    # Brick screens return around opposite corners of the glass shaft.
    m.prism(SHAFT, 14, 161, glass("395564"), cap=False)
    for k, wall in enumerate(m.walls(SHAFT)):
        n = (10,11,10,11)[k]
        step = wall.length/n
        for i in range(n):
            s = (i+.5)*step
            masonry = i < 8 if k%2 == 0 else i >= 3
            pier = .98 if masonry else .18
            x = i*step+pier/2
            if m.detail:
                wall.box(x,14,pier,.38,147,RUSSET if masonry else SILL,.11)
                wall.panel(s+.44,14,.085,147,FRAME,.13)
            else:
                wall.panel(x,14,pier,147,RUSSET if masonry else SILL,.21)
            for f in range(46):
                light = room(f,i,k+4)
                if light or m.detail:
                    wall.panel(s+pier/2,14.35+f*3.19,step-pier-.13,2.48,
                               light or (PANE if (i+f)%4 else glass("638394")), .08)
        for f in range(46):
            z = 14+3.19*f
            if m.detail or f%4 == 0:
                wall.panel(wall.length/2,z,wall.length,.24,FRAME,.15)
            if f%4 == 2:
                width = step*8
                wall.panel(width/2 if k%2 == 0 else wall.length-width/2,
                           z-.08,width,.54,RUSSET,.32)
        wall.panel(wall.length/2,160.25,wall.length,.75,SALMON,.34)

    # Slant the roofline across the silver curtain wall.
    def height(p):
        return 185.62 - (p[0]+36)*.175
    top = [(*p,height(p)) for p in SHAFT]
    m.quad(*top, ROOF)
    for k, wall in enumerate(m.walls(SHAFT)):
        a,b = wall.a,wall.b
        m.quad((*a,161),(*b,161),top[(k+1)%4],top[k],glass("53768d"))
        for f in range(7):
            z = 161+f*3.12
            for i in range(10):
                w = wall.length/10
                s = (i+.5)*w
                light = room(f,i,k+9)
                if light and z+3 < height(wall.xy(s)):
                    wall.panel(s,z+.52,w*.81,2.27,light,.055)
        for j in range(8):
            za,zb = min(161+j*3.12,height(a)-.4),min(161+j*3.12,height(b)-.4)
            if j == 7:
                za,zb = height(a)-.4,height(b)-.4
            m.quad(wall.pt(0,za,.1),wall.pt(wall.length,zb,.1),
                   wall.pt(wall.length,zb+.4,.1),wall.pt(0,za+.4,.1),SILL)
        for i in range(20 if m.detail else 10):
            s = i*wall.length/(20 if m.detail else 10)+.06
            wall.panel(s,161,.12,height(wall.xy(s))-161,SILL,.14)
