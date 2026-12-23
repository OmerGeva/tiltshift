"""Jefferson’s shallow dome and north-facing Ionic porch."""
from math import pi, sin, cos, tau
from art import washed, ashlar, rectangle, circle, metal
from architecture import pillar, portico, steps

PLACE = dict(
    name='Thomas Jefferson Memorial',
    at=[-77.03655023, 38.88138212],
    angle=0,
    group='monument',
    order=5,
    detail=62,
    replace=[[0.01, 3.28, 4, 4]],
    clear=[[0, 2, 62, 68]],
    view=[0.0, 9.35, 12.81, 18.301, 46, 155],
)


stone = washed("f4ecdd")
cap = "f7f1e6"
joint = ashlar("d1ccbd")


def build(m):
    n = 64 if m.detail else 32
    m.column(0,0,-4,28.2,4.1,joint,n)
    jmax = 9 if m.detail else 3
    for j in range(jmax):
        m.column(0,0,.1+2.6*j/jmax,28.1-4.8*j/jmax,2.6/jmax,cap,n)
    # Outer columns around the full arc, with an open bay at the north.
    for j in range(26):
        a = pi*.75+j*1.5*pi/25
        pillar(m,21.78*cos(a),21.78*sin(a),2.7,13.27,.82,stone,cap,n=10)
    for j in range(4):
        a = pi*.25+pi*.5*j
        path = [a+(k/7-.5)*.88 for k in range(8)]
        ring = [(15.25*cos(t),15.25*sin(t)) for t in path]
        ring += [(13.81*cos(t),13.81*sin(t)) for t in path[::-1]]
        m.prism(ring,2.7,15.97,joint)
        for k in (-1,1):
            t = a+k*.53
            pillar(m,14.52*cos(t),14.52*sin(t),2.7,13.27,.84,stone,cap)
    m.column(0,0,15.97,23.38,2.37,stone,n)
    m.column(0,0,18.34,23.86,.68,cap,n,cap="cbcaca")
    m.column(0,0,19.02,18.71,2.09,stone,n)
    m.column(0,0,21.11,19.24,.53,cap,n)
    m.dome(0,0,21.64,18.68,8.87,metal("a9b4af"),n,10 if m.detail else 5)
    north = m.walls(rectangle(0,0,31,31))[2]
    portico(north,15.5,2.7,30.3,14.1,13.27,8,stone,cap,base=-4,radius=.83,
            rise=4.27,run=9.24,drop=4.95,roof="cacbc8")
    m.box(0,40,-4.7,44,4,2.48,joint,top=cap)
    steps(north,15.5,-2.22,50,4.9,2.65,cap,count=13,out=26.5,base=-6.6,rails=1.3)
    if m.detail:
        for z,r in ((16.4,23.44),(17.93,23.48),(20.55,18.72)):
            m.edge(circle(0,0,r,64),z,.14,cap,4)
        for j in range(32):
            t = j*tau/32
            arc = [(18.71*cos(a)*cos(t),18.71*cos(a)*sin(t),21.67+8.87*sin(a))
                   for a in (k*pi/20 for k in range(11))]
            for u,v in zip(arc,arc[1:]):
                m.wire(u,v,.042,"d3d8d1")
    for x,y in circle(0,0,17,8):
        m.light(x,y,4,11,"ffdfa9")
