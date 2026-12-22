"""The summer spray pool in Boston Common. Coping follows the footpath.
The water is level even where the footpath climbs toward Beacon Street.
"""
from art import convex_parts, water, glass, metal, ceramic, rectangle, circle, edges, ashlar, warm, standing_seam
from details import jet, bench, lamp, planter
from lettering import sign
from math import pi, tau, cos, sin

RING = [
    (-23.31,-1.61), (-15.97,-3.56), (25.48,-28.88), (33.12,-31.71), (39.2,-32.01),
    (45.93,-29.59), (50.58,-25.5), (53.11,-19.32), (53.33,-14.13), (52.03,-9.53),
    (48.91,-3.58), (43.66,2.98), (36.53,8.6), (26.74,14.37), (11.1,19.6),
    (-9.83,20.95), (-39.71,17.05), (-64.54,11.23), (-68.25,8.36), (-70.12,4.05),
    (-69.9,0.18), (-68.08,-3.16), (-64.55,-5.93), (-59.41,-7.88), (-52.86,-8.16),
    (-44.76,-6.97),
]
PLACE=dict(area=RING,name="Frog Pond",group="park",at=[-71.06574023,42.35609384],angle=18.23,
           order=13,replace=[[-13.34,-12.8,7.3,6.45],[-3,-24,20,9]],
           clear=[[-3,-24,20,9]],cut=convex_parts(RING),view=[-4,-6,2.8,18.43,57,148],
           detail=102,frame=643)
TRIM="fff1d1"
SLATE=standing_seam("568979")
GREEN="375c50"
STONE=ashlar("e2d9bd")
PAVING="debea5"
BROWN="ac9073"
WATER=water("63c8d7")
Z=.49


def house(m):
    # The bathhouse stands on a diagonal at the south side of the pool.
    a=-.5688
    c,s=cos(a),sin(a)
    def xy(u,v):return -3+u*c-v*s,-24+u*s+v*c
    def pt(u,v,z):return *xy(u,v),z
    for u,d,w,top in [(-7.9,6.67,6.28,5.89),(7.78,6.67,6.27,5.89),(0,9.52,9.61,7.84)]:
        h=4.58 if u==0 else 3.91
        shape=rectangle(*xy(u,0),w,d,a)
        m.prism(shape,-.5,h,STONE)
        m.box(*xy(u,0),h-.29,w+.87,d+.84,.31,TRIM,a)
        cap=rectangle(*xy(u,0),w+.98,d+.95,a)
        m.prism(cap,h,top,SLATE,roof=rectangle(*xy(u,0),.36,.35,a))
        for p in cap:m.beam((*p,h),pt(u,0,top),.083,GREEN,5)
        for i,wall in enumerate(m.walls(shape)):
            n=4 if u==0 else 3
            wall.row(n,.93,2.36,(w-1.32)/n,warm("4e7377"))
            for j in range(n+1):wall.box(wall.length*j/n,0,.33,.53,h,TRIM,.16)
            if m.detail:
                wall.box(wall.length/2,3.49,wall.length+.36,.51,.163,GREEN,.16)
                m.light(*wall.xy(.5*wall.length,1.1),3.52,6.17,"ffc46c")
        if not u:
            wall=m.walls(shape)[2]
            wall.box(4.81,3.23,8,.33,.98,GREEN,.59)
            sign(wall,"FROG POND",4.81,3.38,.59,TRIM,.81,6.6)
    m.box(*xy(-15.05,3.81),-.64,5.32,5.36,3.02,GREEN,a)
    m.prism(rectangle(*xy(-15.05,3.81),5.85,5.86,a),2.34,3.65,SLATE,
            roof=rectangle(*xy(-15.05,3.81),.34,.36,a))
    for j in (-1,1):
        m.box(*xy(-15.05,3.81+j*2.66),1.31,4.73,.12,.83,warm("486564"),a)


def sprinkler(m):
    x,y=19.99,3.11
    m.column(x,y,Z,.75,.25,"97aaa5",12)
    for i in range(11 if m.detail else 6):
        jet(m,x,y,Z,5.67 if not i else 2.17+.77*sin(i*1.31),.13 if not i else 2.95,
            tau*i/10,.136,n=9)
    m.light(x,y,Z+1.81,8.73,"a4e7ff")
    if m.detail:
        for i in range(3):m.edge(circle(x,y,2.19+.427*i,36),Z+.015,.027,"c1eeef",4)


def build(m):
    # A wall on each side of the waterline joins the flat basin to the
    # terrain without placing a sloping mirror across the site.
    m.prism(RING,-2.05,Z,BROWN,cap=WATER)
    m.sides(RING,Z-.017,RING,Z+.39,"cab39c")
    m.edge(RING,Z+.35,.31,"f5dfc5",7)
    with m.drape():
        m.sides(RING,-1.41,RING,.374,"c3a993")
        m.edge(RING,.39,.33,"ead7bc",7)
        if m.detail:
            for j in range(8):
                x=-6.4+5.17*j
                planter(m,x,-17.33-j*2.71,.21,.48,"916d54","538541","ffc367")
    house(m)
    sprinkler(m)
