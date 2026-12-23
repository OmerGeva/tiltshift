"""Franciscan Monastery, Memorial Church and long Rosary Portico."""
from art import rectangle, circle, ashlar, warm, washed, ceramic, brass, metal
from architecture import bays, steps
from details import hip, archway, roundel, shrub

PLACE = dict(
    name='Franciscan Monastery of the Holy Land in America',
    at=[-76.98490321, 38.9374084],
    angle=4.57,
    group='landmark',
    order=78,
    detail=62,
    replace=[[4.32, 6.58, 4, 4], [-49.98, 8.75, 4, 4]],
    view=[-18.0, 8.0, 9.0, 17.658, 47, 47.43],
)


buff = ashlar("dabe94")
trim = washed("f4e0b4")
tile = ceramic("b25f43")
pane = warm("44505a")
brasswork = brass("cc933d")
bronze = metal("5c8476")


def cloister(m,a,b):
    with m.drape():
        wall = m.wall(a,b)
        if not m.detail:
            wall.box(wall.length/2,-.7,wall.length,3.25,1.18,buff)
            wall.box(wall.length/2,4.43,wall.length,3.61,.68,buff,top=tile)
            for j in range(7):
                wall.box(wall.length*j/6,.48,.81,3.17,3.95,buff)
            return
        n = round(wall.length/4.76)
        size = wall.length/n
        for j in range(n):
            c = size*(j+.5)
            wall.box(c-size/2,.06,.78,3.16,4.48,buff)
            wall.box(c,-.74,size,3.24,1.17,buff,top="caba9e")
            wall.box(c,4.43,size,3.61,.68,buff,top=tile)
            if m.detail:
                archway(wall,c,2.76,size*.39,.36,3.08,buff,trim,1.54,7)
            if j%4==2:
                m.light(*wall.xy(c),3.35,6.72,"f7bd7a")
        wall.box(wall.length,.06,.77,3.15,4.48,buff)


def build(m):
    # The Rosary Portico surrounds the west churchyard on three sides.
    for a,b in [((-83.63,-32.01),(-83.63,59.43)),((-83.63,59.43),(-6.49,59.43)),
                ((-6.49,59.43),(-6.49,43)),((-83.63,-32.01),(-3.57,-32.01))]:
        cloister(m,a,b)
    # Monastery around an open cloister court.
    for x,y,w,d in [(20.86,36.72,59.67,14.38),(20.72,-10.46,60.63,14.89),
                    (-2.21,13.21,14.51,33.41),(44.52,13.38,13.12,33.27),
                    (12.63,-27.16,33.24,10.77),(24.04,-37.21,12.06,13.51)]:
        bays(m,(x,y,w,d),.52,11.44,buff,trim,[pane,"3f4c4d","525452"],bay=4.36,
             floors=2,arch=m.detail,cap=tile,base=-6.22)
        hip(m,x,y,11.44,w+.48,d+.56,3.79,tile)
    for x,y,w,d in [(-28.17,12.46,33.57,32.23),(-28.61,12.46,47.72,13.38),
                    (-28.43,12.13,13.46,40.72)]:
        m.box(x,y,-6.58,w,d,19.44,buff,top=tile)
        hip(m,x,y,12.86,w+.61,d+.71,4.11,tile)
    west = m.walls(rectangle(-28.61,12.46,47.72,13.38))[3]
    for j in (-1,0,1):
        s = 6.69+3.76*j
        west.arch(s,.67,3.19,7.34,pane,.12,7)
    steps(west,6.69,.64,13.87,5.63,2.51,buff,base=-5.21,rails=.62)
    roundel(west,6.69,10.11,1.89,pane,trim,.21,.24)
    m.light(*west.xy(6.69,2.13),4.12,8.74,"efb978")
    for x,y in [(-28.31,12.41)]+rectangle(-28.31,12.41,26.71,25.66):
        big = abs(x+28.31)<1
        r = 10.81 if big else 3.79
        z = 19.53 if big else 16.38
        m.column(x,y,11.91,r,z-11.91,buff,16)
        stride = (1 if big else 2) if m.detail else 4
        for w in m.walls(circle(x,y,r,16))[::stride]:
            w.arch(w.length/2,z-4.04,r*.23,3.49,pane,.08,6)
        m.column(x,y,z,r*1.08,.67,trim,16)
        m.dome(x,y,z+.67,r*1.04,r*.56,bronze,20 if m.detail else 12,6 if m.detail else 4)
        if not big and not m.detail:
            continue
        m.column(x,y,z+.67+r*.56,r*.12,r*.16,brasswork,8)
        m.dome(x,y,z+.67+r*.72,r*.16,r*.21,brasswork,8,4)
    if not m.detail:
        return
    with m.drape():
        for x,y in circle(21.64,13.36,12.42,12):
            shrub(m,x,y,.03,1.54)
