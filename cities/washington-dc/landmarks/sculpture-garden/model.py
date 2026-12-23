"""The National Gallery Sculpture Garden basin and Pavilion Café."""
from math import cos, sin, pi, tau
from art import rectangle, water, metal, ashlar, pavers, glass, warm
from architecture import facade
from details import cafe, jet, lamp, bench, planter

PLACE = dict(
    name='National Gallery of Art · Fountain and Ice Rink',
    at=[-77.02294378, 38.89130164],
    angle=0,
    group='park',
    order=100,
    detail=62,
    replace=[[-50.24, -0.23, 4, 4]],
    clear=[[0, 0, 44.01, 44.01], [-39, 0, 11, 36]],
    view=[-16.26, 0.0, 2.51, 18.694, 52, -44],
)


stone = ashlar("d9d1c5")
edge = "e5ddd5"
pool = water("4d9b9c")
paving = pavers("c4b49a")
frame = metal("43514f")


def build(m):
    # Shallow granite seat wall and a dark slot between the lip and pool.
    n = 72 if m.detail else 32
    m.column(0,0,-.91,23.11,1.39,stone,n)
    m.column(0,0,.48,22.94,.21,edge,n)
    m.column(0,0,.69,22.06,.035,"665d59",n)
    m.column(0,0,.725,21.84,.029,stone,n,cap=pool)
    for i in range(8):
        a = tau*(i+.5)/8
        u,v = cos(a),sin(a)
        x,y = u*19.67,v*19.67
        m.column(x,y,.74,.28,.16,frame,8)
        jet(m,x,y,.83,4.83,19.66,a+pi,.149,n=14 if m.detail else 6)
        m.light(x*.94,y*.94,1.04,8.18,"b4eded")
        if m.detail:
            with m.drape():
                bench(m,25.28*u,25.28*v,.16,2.84,a-pi/2)
                lamp(m,25.59*u-2.37*v,25.59*v+2.37*u)
    if m.detail:
        for r,z in ((1.13,.79),(2.03,.77)):
            for i in range(24):
                a,b = tau*i/24,tau*(i+1)/24
                m.quad((r*cos(a),r*sin(a),z),(r*cos(b),r*sin(b),z),
                       ((r+.14)*cos(b),(r+.14)*sin(b),z),((r+.14)*cos(a),(r+.14)*sin(a),z),"afdedc")
    # Pavilion and covered seating to the west.
    m.box(-40.28,0,-1.04,12.41,37.54,1.58,stone,top=paving)
    pavilion = rectangle(-50.25,-.23,12.46,38.17)
    m.prism(pavilion,-1.21,.54,stone)
    facade(m,pavilion,.54,5.07,warm("516463"),frame,bay=2.17,pier=.19,
           cap="7a8784",crown=frame)
    m.box(-49.46,-.23,5.07,15.91,39.66,.41,frame,top="859693")
    m.box(-50.25,-.23,5.48,5.19,28.38,.49,frame,top=glass("a5bbc2"))
    for k in range(6):
        y = -15.91+k*6.21
        m.column(-41.98,y,.54,.131,4.54,frame,7)
        if m.detail:
            cafe(m,-38.44,y,.54,"f3e1bb" if k%2 else "537d68")
            planter(m,-34.72,y-1.28,.54,.59,bloom="d87778")
        if k%2:
            m.light(-41.21,y,3.71,7.11,"fdc083")
