"""Peirce Mill and its stream-side waterwheel."""
from math import tau, sin, cos
from art import rectangle, masonry, brick, shingle, warm, metal, water
from details import sash, hip

PLACE = dict(
    name='Peirce Mill',
    at=[-77.05189478, 38.94024882],
    angle=42.21,
    group='landmark',
    order=94,
    detail=62,
    replace=[[0.95, -0.1, 4, 4]],
    view=[2.76, 0.0, 4.71, 20.073, 51, -101.21],
)


stone = masonry("a0907e")
white = "f3ede2"
roof = shingle("5d6164")
panes = warm("474a47")
oak = "755037"
rail = "523926"


def wheel(m):
    x,z = 10.12,1.61
    def rim(y,a,r):
        return x+r*cos(a),y,z+r*sin(a)
    # Two wooden rims are braced on a common horizontal axle.
    m.beam((7.94,.0,z),(12.26,.0,z),.27,metal("453832"),10)
    n = 32 if m.detail else 16
    for y in (-.91,.91):
        for k in range(8):
            m.beam((x,y,z),rim(y,tau*k/8,2.33),.13,oak,5)
        m.rail([rim(y,tau*k/n,2.39) for k in range(n)],.146,rail,6,loop=True)
        if m.detail:
            m.rail([rim(y,tau*k/n,2.08) for k in range(n)],.091,oak,5,loop=True)
    for k in range(n):
        a = tau*k/n
        m.quad(rim(-1,a,2.58),rim(1,a,2.58),rim(1,a+.11,2.03),rim(-1,a+.11,2.03),oak)
    m.box(12.21,0,-1.66,.72,1.37,3.49,stone,top="cbbeae")
    for h in (-1,1):
        m.box(12.14,6.71*h,-2.36,.56,12.17,2.62,stone)
        if m.detail:
            for i in range(5):
                m.box(12.14,h*(1.41+2.57*i),.26,.14,.14,1.01,rail)
            for v in (.63,1.21):
                m.box(12.14,6.71*h,v,.12,11.61,.11,oak)
    m.box(x,6.48,.12,1.77,8.21,1.04,oak,top=water("53777a"))


def build(m):
    house = rectangle(1.18,0,15.36,13.58)
    m.prism(house,-2.34,8.98,stone,cap=False)
    south,east,north,west = m.walls(house)
    for j,w in enumerate((south,east,north,west)):
        for k in (-1,0,1):
            u = w.length/2+k*4.46
            if j%2==1 and k==0:
                continue
            for z in (3.21,6.18):
                sash(w,u,z,1.27,1.92,panes,white,arched=False)
            if j%2==0:
                if k==0:
                    w.panel(u,-.64,2.16,3.38,white)
                    w.panel(u,-.54,1.82,3.14,oak,.11)
                    m.light(*w.xy(u,1.43),2.83,4.81,"f9ca8a")
                else:
                    sash(w,u,.41,1.23,1.72,panes,white,arched=False)
        w.box(w.length/2,8.83,w.length+.35,.37,.27,white,.13)
    for w in (east,west):
        m.tri(w.pt(0,8.96,.12),w.pt(w.length,8.96,.12),w.pt(6.79,13.05,.12),white)
        sash(w,6.79,9.33,1.14,1.89,panes,white,.19,arched=False)
    for side in (-1,1):
        y = side*7.27
        m.quad((-6.97,y,8.72),(9.33,y,8.72),(9.33,0,13.16),(-6.97,0,13.16),roof)
    m.box(-4.98,.51,11.74,1.19,1.06,2.43,brick("9e5743"))
    m.box(-4.98,.51,14.17,1.36,1.23,.21,"d3ba98")
    m.box(-7.63,-2.99,-1.83,2.39,2.86,4.74,stone)
    hip(m,-7.63,-2.99,2.91,2.89,3.32,1.26,roof,ridge=3.32)
    wheel(m)
