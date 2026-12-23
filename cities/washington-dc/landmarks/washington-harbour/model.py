"""The two Washington Harbour blocks and riverside plaza."""
from math import cos, sin, pi
from art import circle, brick, ashlar, warm, curtain, metal, water
from architecture import facade, steps
from details import hip, cafe

PLACE = dict(
    name='Washington Harbour',
    at=[-77.06009669, 38.9017103],
    angle=1,
    group='landmark',
    order=85,
    detail=62,
    replace=[[-45.02, 23.74, 4, 4], [43.28, 6.68, 4, 4]],
    view=[-1.5, 1.51, 12.57, 17.535, 55, 17],
)


tan = brick("c1956f")
stone = ashlar("e6d5b4")
windows = curtain("485865")
copper = metal("5e807b")
doors = warm("4e4c45")

west = [(-82,-10),(-36,-24),(-29,-23),(-27,-12),(-19,-6),(-7,-2),(-7,18),
        (-15,25),(-14,31),(-7,35),(-7,66),(-83,67),(-83,60),(-35,45),
        (-35,36),(-82,53)]
east = [(45,-59),(40,-50),(79,-37),(80,-4),(43,9),(42,28),(79,15),(79,50),
        (8,65),(8,36),(12,35),(17,28),(8,19),(8,-2),(23,-8),(31,-21),
        (20,-44),(23,-52),(22,-58),(30,-64)]


def bank(m,ring,top):
    m.prism(ring,-5.86,4.64,tan)
    facade(m,ring,4.64,top,windows,tan,bay=4.44,pier=.91,floors=4,
           belt=1.16,rail=tan,crown=stone,cap="a5927b")
    for i,w in enumerate(m.walls(ring)):
        c = w.length/2
        n = max(1,round(w.length/4.62))
        w.row(n,-.38,3.91,.76*w.length/n,doors,out=.14)
        w.box(c,3.67,w.length+.43,1.83,.56,stone,.61)
        w.box(c,top-.36,w.length+.48,.77,.46,stone,.19)
        if m.detail and i%3:
            for j in range(1,4):
                z = 4.39+j*(top-4.64)/4
                w.box(c,z,w.length,1.15,.27,stone,.48)
                w.panel(c,z+.26,w.length,.79,"817465",1.12)
        if i%4==0:
            m.light(*w.xy(c,2.81),2.33,10.73,"edb871")


def tower(m,x,y,r,h):
    m.column(x,y,-4.77,r,h+4.77,windows,16)
    for k in range(5 if m.detail else 1):
        m.column(x,y,h-1.13-3.83*k,r+.33,1.11,stone,16)
    for u,v in (circle(x,y,r,12) if m.detail else ()):
        m.column(u,v,-3.71,.29,h+3.86,tan,5)
    m.column(x,y,h,r+.69,.53,stone,16)
    m.column(x,y,h+.53,r+.82,4.73,copper,16,1.42)
    m.column(x,y,h+5.26,.31,3.24,stone,7,.07)


def build(m):
    bank(m,west,19.46)
    bank(m,east,18.92)
    for x,y,w,d,z in [(-45,56,59,10,19.46),(-19,23,13,62,19.46),
                      (-54,11,45,23,19.46),(23,36,15,47,18.92),(51,42,43,14,18.92),
                      (32,-19,13,62,18.92),(58,-21,34,14,18.92)]:
        m.box(x,y,z,w,d,2.21,tan,top=copper)
        hip(m,x,y,z+2.21,w+.28,d+.28,3.56,copper)
    for x,y,r,h in [(-30,-21.48,6.12,20.87),(30.56,-54.38,8.28,21.44),
                    (-13.77,2.74,6.57,17.63),(13.94,2.1,6.07,17.63)]:
        tower(m,x,y,r,h)
    with m.drape():
        for y,w,d in [(-22.07,38.11,19.74),(28.07,11.61,7.12)]:
            edge = [(w*.5*cos(k*pi/18),y+d*.5*sin(k*pi/18)) for k in range(36)]
            m.prism(edge,-.44,.53,stone,water("70a1a8"))
            if m.detail:
                m.rail([(*p,.6) for p in edge],.26,stone,6,loop=True)
        if m.detail:
            for j in range(6):
                cafe(m,-11.17+4.46*j,-35.42,.16,["c9704d","e5c685"][j%2])
    wall = m.wall((-3.41,10.16),(3.41,10.16))
    steps(wall,3.41,1.11,6.83,7.35,1.15,"d9c6ad",count=13,base=-3.22)
