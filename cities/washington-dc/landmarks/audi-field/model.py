"""Buzzard Point soccer ground and partial stand roofs."""
from math import pi, sin, cos
from art import rectangle, circle, turf, metal, glass, curtain, display, lit
from architecture import stand, floodlights, facade

PLACE = dict(
    name='Audi Field',
    at=[-77.01257467, 38.86836102],
    angle=0,
    group='stadium',
    order=42,
    detail=62,
    replace=[[-1.28, -5.5, 4, 4]],
    clear=[[-13, 0, 130, 170]],
    view=[-7.31, -4.77, 12.26, 16.931, 42, 32],
)


cream = "e3e0d4"
white = lit("fdfce7")
charcoal = "303844"
red = "b73541"
steel = metal("728189")


def pitch(m):
    # Field coordinates are local to the center of the soccer pitch.
    x,y,z = -24,4,1.09
    m.box(x,y,-2.43,76,121,3.52,"5c7149",top=turf("679f45"),bottom=False)
    for j in range(8):
        m.cap(rectangle(x,y-49+j*14,69.5,7),z+.05,turf("76b64d"))
    def line(u,v,a,b,r=.111):
        m.wire((x+u,y+v,z+.137),(x+a,y+b,z+.137),r,white)
    def box(w,d,v):
        for s in (-1,1):
            line(s*w,v,s*w,v+d)
        line(-w,v+d,w,v+d)
    box(33.7,105,-52.5)
    line(-33.7,-52.5,33.7,-52.5)
    line(-33.7,0,33.7,0)
    ring = circle(0,0,9.15,36)
    for a,b in zip(ring,ring[1:]+ring[:1]):
        line(*a,*b)
    m.column(x,y,z+.15,.34,.03,white,8)
    for sign in (-1,1):
        v = 52.5*sign
        box(20.16,-sign*16.5,v)
        box(9.16,-sign*5.5,v)
        m.column(x,y+v-sign*11,z+.15,.31,.06,white,8)
        arc = [(9.15*sin(t),sign*(41.5-9.15*cos(t))) for t in (.917*k/7 for k in range(-7,8))]
        for a,b in zip(arc,arc[1:]):
            line(*a,*b)
        m.box(x,y+v,3.68,7.48,.18,.18,white)
        for side in (-1,1):
            m.box(x+3.66*side,y+v,z,.18,.18,2.59,white)
        if m.detail:
            for j in range(15):
                p = x-3.66+j*7.32/14
                m.wire((p,y+v,3.69),(p,y+v+2.21*sign,z+.11),.037,cream)
            for i in range(1,6):
                a,b = y+v+2.21*sign*i/6,3.69-2.48*i/6
                m.wire((x-3.66,a,b),(x+3.66,a,b),.028,cream)


def build(m):
    pitch(m)
    for side in (-1,1):
        x = -24+side*37.8
        line = [(x,-56.4+j*12.11) for j in range(11)]
        end = -82 if side<0 else 44
        rear = [(end,y) for _,y in line]
        height = 16 if side<0 else 14
        stand(m,line,rear,2.19,height,24,charcoal if side<0 else "3e4651",base=-3.1)
        support = end+side*.27
        outer = end+side*3.1
        inner = -24+side*35.9
        if side>0:
            facade(m,rectangle(51,3.62,18.4,113.51),-3.3,20.87,curtain("627984"),
                   cream,floors=4,bay=3.9,belt=.81,cap="adafa9")
            m.box(40,3.72,14.07,5.38,67,6.81,glass("6e919a"))
            m.box(62,7,-2.7,17,63,13.51,"936b5b")
        z = 23 if side<0 else 26.1
        m.quad((inner,-56.7,z),(outer,-56.7,z-2.53),(outer,65.7,z-2.53),(inner,65.7,z),cream)
        m.box(inner,4.5,z-.53,.53,122.4,.81,steel)
        for j in range(11):
            y = -56.7+12.24*j
            m.column(support,y,.72,.46,z+1.31,steel,6)
            m.beam((support,y,z+2.03),(inner,y,z+.24),.23,steel,5)
            if m.detail:
                m.beam((outer,y,z-2.52),(inner,y,z+.24),.23,steel,5)
            if j in (1,4,7,9):
                floodlights(m,inner,y,z+.21,7,1.94,side*-pi/2,rows=1)
    for s in (-1,1):
        front = [(-61.71+j*9.43,4.12+s*60.52) for j in range(9)]
        back = [(x,4.12+s*84) for x,y in front]
        stand(m,front,back,2.17,17.39,24,red if s>0 else charcoal,base=-3.12)
    m.box(-29.9,-95.31,-3.1,104,20.3,18.1,"9d7564",top="b8b5aa")
    m.box(-19,-88,15,28.21,2.12,10.45,"282e38")
    m.box(-19,-86.91,15.41,27.31,.31,9.34,display("702836"))
    m.box(20.63,84.11,-2.7,18.62,21.14,22.43,curtain("476877"))
    m.box(20.63,84.11,19.73,21.14,23.61,1.25,red)
    for j in range(6):
        m.light(-29+12*j,-88,6,9,"ffd9a7")
