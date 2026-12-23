"""Sixth and Guadalupe · Austin, Texas."""
from math import cos, pi, sin
from art import curtain, glass, lit_stone, metal, mirror, rectangle, scale, turf, washed, water
from architecture import arcade, facade, mechanical

PLACE = {'name': 'Sixth and Guadalupe',
 'at': [-97.74664225, 30.26965481],
 'angle': -17.9,
 'group': 'building',
 'order': 23,
 'view': [-2, 0, 120, 16.903, 59, -4.1],
 'detail': 67,
 'replace': [[-2.75, -2.77, 3, 3]],
 'anchor': [5, 0, 266.7]}


def balconies(m,wall,s,z,top,width,n,deck,rail,deep=1.82):
    """A repeated stack of projected residential slab edges and glazed rails."""
    rise=(top-z)/n
    for j in range(n):
        low=z+j*rise
        if m.detail:
            wall.box(s,low,width,deep,.24,deck,deep/2-.02)
            wall.panel(s,low+.24,width-.14,1.08,rail,deep-.12)
            wall.panel(s,low+1.24,width,.13,deck,deep-.045)
        elif not j%2:
            wall.panel(s,low,width,.42,deck,deep-.17)


def roof_pool(m,x,y,z,w,d,deck,chairs=True):
    """Sun terrace around a contrasting tile coping and a recessed pool."""
    m.box(x,y,z,w+2.24,d+2.24,.24,deck,bottom=False)
    m.box(x,y,z+.24,w+.36,d+.36,.26,"eee9d6",top=water("57baca"),bottom=False)
    if not (m.detail and chairs):
        return
    n=max(2,round(max(w,d)/3))
    for i in range(n):
        q=(i+.5)/n-.5
        a,b=(x+q*w,y+d/2+2.58) if w>=d else (x+w/2+2.58,y+q*d)
        angle=.18 if w>=d else pi/2+.14
        m.box(a,b,z+.26,1.13,2.32,.4,"f1ebd6",angle)
        m.box(a-.81*sin(angle),b+.81*cos(angle),z+.65,1.1,.58,.18,"fef6d5",angle)


def terrace(m,x,y,z,width,depth,count,shade="729754"):
    """Low linear planter on a high setback."""
    m.box(x,y,z,width,depth,.71,"b8b1a3",top=turf(shade),bottom=False)
    for i in range(count):
        q=(i+.5)/count-.5
        px,py=(x+q*width,y) if width>depth else (x,y+q*depth)
        m.tree(px,py,z+.7,3.2+(i*7)%4*.53,"oak")


def build(m):
    frame=metal("b4c6cf")
    chalk=lit_stone("dfded6")
    bronze=metal("a39681")
    silver=metal("87989e")
    glasswall=mirror("46779b")
    rail=glass("608a9b")
    dark=metal("3b4c5e")
    podium=[(-42.3,-41.34),(40.69,-41.34),(41.5,22.2),(11.2,22.2),(11.2,40.74),(-42.3,40.74)]
    arcade(m,podium,7.9,"b4b2a5",glass("375570"),bay=7)
    facade(m,podium,7.9,56.1,metal("8d9190"),"c6c3b9",bay=2.61,pier=1.53,
           floors=13,belt=.51,rail=bronze,crown=chalk,cap="bbb4aa")
    for wall in m.walls(podium):
        if m.detail:
            for i in range(round(wall.length/9)):
                u=(i+.4)*9
                wall.box(u,8.1,.41,1.04,47.94,silver,.49)
    office=[(-38.4,-40.5),(28.5,-40.5),(28.5,14.33),(11.31,14.33),
            (11.31,24.44),(-38.4,24.44)]
    facade(m,office,56.1,144.36,glasswall,frame,bay=3.14,pier=.18,floors=19,
           belt=.49,rail=dark,crown=chalk,cap="d1c1ac")
    terrace(m,-16,36.56,56.1,44,3.68,8)
    terrace(m,37,-6,56.1,3.8,48,9)
    w=m.walls(office)[1]
    balconies(m,w,27.4,56.4,144.09,44.37,19,chalk,rail,2.92)
    # The tall blue spine crosses both transitions along Sixth.
    spine=rectangle(-13.8,-39.4,18.52,5.66)
    facade(m,spine,-3.2,263.71,mirror("355e80"),frame,bay=3,pier=.25,floors=65,
           belt=.29,rail=metal("516a78"),crown=chalk)
    terrace(m,-32.72,-4.4,144.36,4.25,55,9)
    terrace(m,21.8,-5.65,144.36,4.1,37,6)
    roof_pool(m,-12.25,14.68,144.36,31.8,6.16,"eddec4")
    high=rectangle(-4,-14.88,39.99,49.27)
    facade(m,high,144.36,257.51,curtain("7896a6"),frame,bay=2.83,pier=.23,
           floors=33,belt=.37,rail=chalk,crown=frame,cap="b8b6ab")
    for j,wall in enumerate(m.walls(high)):
        if j:
            for side in (-1,1):
                u=wall.length*(.5+side*.355)
                balconies(m,wall,u,144.36,257.51,wall.length*.25,33,frame,rail)
            wall.box(wall.length*.49,144.36,1,1.69,113.15,chalk,.88)
        else:
            balconies(m,wall,31.2,144.36,257.51,15,33,chalk,rail)
    facade(m,scale(high,.97,-4,-14.88),257.51,266.7,glass("658ba0"),silver,
           bay=2.66,pier=.44,cap=False,crown=washed("e9f0f0"))
    mechanical(m,-2,-11,257.51,28.34,27.5,7.78,dark,vents=3)
    for x in (-23,15):
        m.light(x,-38,266.8,3,"ff7b5a",True)
    for x in range(-35,38,18):
        m.light(x,-42.91,5.35,15,"ffcd85")
