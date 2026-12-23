"""St. John’s Church and its tiered bell tower."""
from math import pi
from art import rectangle, circle, brick, warm, washed, standing_seam, brass
from details import hip, sash
from architecture import portico, bays

PLACE = dict(
    name='St. John’s Church, Lafayette Square',
    at=[-77.0360756, 38.900442],
    angle=0,
    group='landmark',
    order=66,
    detail=62,
    replace=[[11.18, 1.13, 4, 4]],
    view=[8.95, 1.17, 11.07, 19.005, 59, 39],
)


yellow = "eac581"
white = washed("f6ecd6")
tile = standing_seam("575d60")
glass = warm("485265")
gold = brass("dba745")


def cross(m,x,y,z,h):
    m.column(x,y,z,.104,h,gold,6)
    m.box(x,y,z+h*.63,.12,h*.68,.13,gold)


def build(m):
    # The nave and transverse arms sit just west of the parish house.
    for x,y,w,d,h in [(-2.18,-.76,22.62,11.62,9.21),(4.19,-.57,17.72,18.26,9.56)]:
        ring = rectangle(x,y,w,d)
        m.prism(ring,-2.48,h,yellow)
        hip(m,x,y,h,w+.44,d+.44,3.21,tile,ridge=max(w,d)-.28)
        for wall in m.walls(ring):
            wall.box(wall.length/2,h-.32,wall.length+.53,.47,.46,white,.18)
            count = max(3,round(wall.length/3.91))
            for k in range(count):
                sash(wall,wall.length*(k+.5)/count,1.84,1.82,5.36,glass,white)
    m.column(3.61,-.76,11.38,5.17,1.42,white,20)
    m.dome(3.61,-.76,12.8,5.28,2.62,tile,24,7)
    m.column(3.61,-.76,15.42,1.11,1.14,white,8)
    m.dome(3.61,-.76,16.56,1.24,.72,tile,12,5)
    cross(m,3.61,-.76,17.28,1.67)
    front = m.walls(rectangle(-2.18,-.76,22.62,11.62))[3]
    portico(front,5.81,1.39,12.66,5.42,7.32,6,"eee4d1",white,rise=2.97,run=2.97,
            drop=1.57,radius=.41,roof=tile)
    front.arch(5.81,1.41,3.01,4.98,"4b433d",.45)
    m.light(*front.xy(5.81,3.03),3.75,5.64,"f5bd73")
    x,y = -11.39,-.76
    m.box(x,y,8.57,5.66,5.63,5.31,yellow)
    for z,r,h in [(13.88,3.59,3.65),(17.53,2.87,2.57)]:
        m.column(x,y,z,r,h,"f6eddb",8,phase=pi/8)
        for wall in m.walls(circle(x,y,r,8,pi/8)):
            wall.arch(wall.length/2,z+.22,wall.length*.61,h-.62,glass,.069,6)
        m.column(x,y,z+h-.25,r*1.09,.25,white,8,phase=pi/8)
    m.column(x,y,20.1,2.92,3.84,tile,8,.32,phase=pi/8)
    cross(m,x,y,23.94,2.41)
    bays(m,(29.77,2.69,19.43,18.94),1.03,11.28,brick("a46148"),white,
         [glass,"455051","435156"],floors=3,bay=3.22,cap="988e7d")
    hip(m,29.77,2.69,11.28,19.68,19.31,3.17,tile)
    m.box(16.52,7.18,-2.56,7.29,8.73,11.79,yellow,top=tile)
