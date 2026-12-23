"""Waterline · Austin, Texas."""
from math import cos, hypot, pi, sin
from art import (
    along, ashlar, brass, curtain, edges, glass, lit_stone, metal, mirror, pavers,
    rectangle, scale, turf, washed, water,
)
from architecture import arcade, facade, mechanical
from skyline import crown

PLACE = {'name': 'Waterline',
 'at': [-97.73952904, 30.26119071],
 'angle': -17.7,
 'group': 'building',
 'order': 22,
 'view': [2, 2, 138, 16.728, 60, 31.7],
 'detail': 67,
 'replace': [[2.95, 25.17, 3, 3]],
 'anchor': [5, 5, 310],
 'clear': [[0, 3, 69, 126]],
 'roadCut': [[-1, -25, 66, 13]]}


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
    bone=lit_stone("e6d9c5")
    stone=ashlar("b99c73")
    honey=brass("c89864")
    bronze=metal("866744")
    mercury=metal("aac0c7")
    medium=mirror("4d839e")
    dark=metal("364e5c")
    rail=glass("77a2af")
    # Waller Creek curves along the west. The lifted hotel exposes the shaded paseo.
    hotel=[(-16,-63),(26,-63),(33,-57),(33,57),(27,64),(-29,64),(-36,52),
           (-36,24),(-33,1),(-28,-27)]
    with m.drape():
        m.cap(scale(hotel,1.07),.13,pavers("c8bdb1"))
    arcade(m,scale(hotel,.73),12.64,stone,glass("375863"),bay=7.6,base=-9)
    for j,(p,q) in enumerate(edges(hotel)):
        length=hypot(q[0]-p[0],q[1]-p[1])
        for k in range(max(1,round(length/12))):
            t=(k+.5)/max(1,round(length/12))
            x,y=along(p,q,t)
            a,b=.87*x,.87*y
            m.beam((a,b,-3.5),(x,y,12.8),1.1,bone,7,.7)
            if m.detail:
                u,v=along(p,q,max(0,t-4.6/length))
                m.beam((a,b,1.17),(u,v,12.8),.72,bone,6,.59)
    m.prism(hotel,12.64,14.16,bone,bottom=True)
    facade(m,hotel,14.16,59.94,curtain("687d83"),stone,bay=3.52,pier=.87,
           floors=13,belt=.68,rail=bone,crown=bone,cap="c5b59b")
    for i in (0,2,4,6,7,8,9):
        w=m.walls(hotel)[i]
        if m.detail:
            n=round(w.length/6.7)
            for k in range(n):
                w.box((k+.5)*w.length/n,14.16,.58,.72,45.78,honey,.37)
    roof_pool(m,4,-49,59.94,28.8,7.7,"e1d6bd")
    terrace(m,-29,27,59.94,4.9,48,7)
    terrace(m,3,59.85,59.94,52,4.1,8)
    # A clear mechanical break and bronze transfer frame support the office volume.
    office=[(-24.6,-32),(21.7,-32),(32,-21),(32,46),(-25.7,46),(-29.4,21),(-28.1,-12)]
    facade(m,scale(office,.83),59.94,68.5,glass("274351"),bronze,bay=5.8,pier=.61)
    m.prism(office,68.5,69.66,honey,bottom=True)
    facade(m,office,69.66,178.17,medium,mercury,bay=3.6,pier=.194,
           floors=25,belt=.42,rail=dark,cap="b2b0a7",crown=bone)
    for j,w in enumerate(m.walls(office)):
        if j==1:
            continue
        for k in range(4):
            u=(k+.5)*w.length/4
            w.box(u,69.66,.58,.54,108.51,mercury,.19)
        if j in (0,3):
            balconies(m,w,w.length*.49,70,177.91,w.length*.53,25,mercury,rail,1.9)
    terrace(m,-22,6,178.17,4.8,53,10)
    terrace(m,5,41.6,178.17,43,3.62,7)
    roof_pool(m,5,-24,178.17,23.2,5.91,"ddc2a3")
    # The apartments rise from a second shaded garden. The taller fin continues to the crown.
    homes=rectangle(6.54,7.26,42.28,52.31)
    facade(m,scale(homes,.8,6.54,7.26),178.17,186.21,glass("354c55"),bone,bay=6.14,pier=.67)
    m.cap(homes,186.21,bone)
    facade(m,homes,186.21,300.63,curtain("6c8d9e"),mercury,bay=3.36,pier=.24,
           floors=32,belt=.42,rail=bone,cap="aaabaa",crown=bone)
    for i,w in enumerate(m.walls(homes)):
        u=w.length*(.68 if i%2 else .31)
        balconies(m,w,u,186.21,300.63,w.length*.49,32,bone,rail)
        w.box(w.length*.51,186.21,.81,1.21,116.31,bone,.69)
        w.box(w.length-1.25,186.21,2.43,1.61,121.6,stone,.79)
    crown=rectangle(6.54,7.26,40.87,50.91)
    facade(m,crown,300.63,310.4,glass("77a3bb"),bone,bay=3.5,pier=.38,crown=washed("edeee1"),cap=False)
    mechanical(m,7,7.6,300.63,24,21.65,7.5,metal("8fa0ac"))
    roof_pool(m,5,-10.44,300.63,24.3,5.37,"ceb292",False)
    for x,y in crown:
        m.light(x,y,310.42,2.8,"ff7e59",True)
    for x,y in [(-22,-27),(-32,36),(32,-17),(32,33)]:
        m.light(x,y,9.62,15.1,"ffd89d")
