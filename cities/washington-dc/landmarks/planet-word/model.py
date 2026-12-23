"""Franklin School with arched bays, tower caps and a slate mansard."""
from math import pi
from art import brick, metal, warm, rectangle, shingle, glass, washed
from architecture import bays, mansard, steps
from details import pediment, roundel

PLACE = dict(
    name='Planet Word',
    at=[-77.029306, 38.90213155],
    angle=0,
    group='museum',
    order=36,
    detail=62,
    replace=[[0.19, -0.03, 4, 4]],
    view=[-1.62, 0.0, 13.19, 19.066, 46, 61],
)


red = brick("ae5440")
trim = washed("ecdcb8")
slate = shingle("4e5c6a")
window = warm("3f4f58")


def build(m):
    bays(m,(.54,0,23.62,43.76),1.34,17.83,red,trim,[window,"41404b","365161"],
         bay=3.41,floors=3,arch=True,piers=True,cap=slate)
    mansard(m,.54,0,17.83,24.36,44.51,6.18,slate,trim,window,bay=3.9)
    for y in (-17,17):
        bays(m,(-8.66,y,8.22,10.68),1.4,19.11,red,trim,window,
             floors=3,arch=True,bay=3.26,piers=True,cap=slate)
        mansard(m,-8.66,y,19.11,8.38,10.82,5.69,slate,trim,window)
        m.box(-8.66,y,23.78,5.17,5.32,1.61,trim)
        m.column(-8.66,y,25.39,2.39,1.83,window,8,phase=pi/8)
        m.column(-8.66,y,27.22,2.59,.55,trim,8,phase=pi/8)
        m.dome(-8.66,y,27.77,2.31,2.15,metal("657479"),12,6)
        m.column(-8.66,y,29.92,.17,1.48,trim,6,.04)
    face = m.walls(rectangle(.54,0,23.62,43.76))[3]
    s = face.length/2
    face.box(s,-2,10.89,2.22,21.81,red,.71)
    for j in (-1,0,1):
        p = s+j*3.27
        for z in (1.81,7.2,12.76):
            face.arch(p,z,2.64,4.71,trim,1.89,7)
            face.arch(p,z,2.16,4.38,window,2.02,7)
    for z in (6.61,12.09,18.17):
        face.box(s,z,11.31,2.43,.45,trim,.87)
    pediment(face,s,19.16,11.91,4.43,red,trim,2.14)
    roundel(face,s,20.75,1.06,glass("536773"),trim,2.21,.17)
    steps(face,s,1.81,9.61,3.1,1.83,"d6c4ae",out=1.8,base=-2.42,rails=.5)
    m.light(-15,-3.32,3.13,7,"ffbd82")
    m.light(-15,3.32,3.13,7,"ffbd82")
