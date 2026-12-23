"""A tall, softly radiused curtain with a wider lower lobby, north of the plaza."""
from math import cos, pi, sin
from art import curtain, glass, metal, warm, washed
from architecture import fins, mechanical

PLACE = dict(name="One Manhattan West", at=[-73.99767672, 40.75273344], angle=-29.082,
             group="tower", order=96, detail=84, view=[0, 0, 164.3, 16.57, 58.0, -123],
             anchor=[0, 0, 304.2], replace=[[0.36, -0.47, 9, 9]])


def plate(w,d,n):
    # Round each corner without rounding the middle of a long wall.
    r = 4.05
    return [(x+r*cos((j+i/n)*pi/2),y+r*sin((j+i/n)*pi/2))
            for j,(x,y) in enumerate([(w-r,d-r),(-w+r,d-r),(-w+r,-d+r),(w-r,-d+r)])
            for i in range(n+1)]


def build(m):
    silver = metal("b2c7cf")
    glasswall = curtain("6492aa")
    n = 5 if m.detail else 2
    lower,upper = plate(26,18.8,n),plate(30.1,22.8,n)
    m.prism(lower,-3,10,warm("486373"),cap=False)
    m.prism(lower,10,17,glass("648796"),cap=False,roof=upper)
    if m.detail:
        fins(m,lower,lower,0,10,silver,.11,spacing=4.6)
        fins(m,lower,upper,10,17,silver,.11,spacing=4.6)
    m.prism(upper,17,304.2,glasswall,cap=False)
    m.cap(upper,299,"84949b")
    for wall in m.walls(upper):
        if m.detail and wall.length>9:
            count = round(wall.length/2.4)
            for i in range(count+1):
                wall.panel(i*wall.length/count,17,.115,287,silver,.08)
            for i in range(1,63):
                wall.panel(wall.length/2,17+i*4.38,wall.length,.31,"6c8796",.14)
        for z in (40.2,142.6,244.7,295.8):
            wall.panel(wall.length/2,z,wall.length,3.9,metal("7396a7"),.18)
    m.edge(upper,303.9,.32,washed("b5d4df"),4)
    mechanical(m,5,0,299,26,19,4.5,"7a838a",vents=4)
    mechanical(m,-17,2,299,8,25,3.6,"869698",vents=1)
