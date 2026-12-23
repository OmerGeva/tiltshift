"""The two glass atrium roofs at the Institute of Peace."""
from math import sin, pi, sqrt
from art import ashlar, curtain, glass, metal, washed
from architecture import facade, mechanical

PLACE = dict(
    name='United States Institute of Peace Headquarters',
    at=[-77.05086103, 38.89312003],
    angle=4.6,
    group='civic',
    order=97,
    detail=62,
    replace=[[-0.37, -5.9, 4, 4]],
    view=[-0.03, -0.52, 11.19, 18.217, 49, 26.4],
)


concrete = ashlar("e1d9c9")
mullion = metal("b6c0bf")
walls = curtain("506b7b")
atrium = glass("6a97aa")
shell = washed("e5f2f2")
rim = "c8d3d0"


def wing(m,plan,z,h):
    m.prism(plan,-8.31,z,concrete,cap=False)
    facade(m,plan,z,h,walls,concrete,bay=3.82,pier=1.29,floors=5,
           belt=.82,crown=concrete,cap="c4c2b8")
    for w in m.walls(plan):
        c = w.length/2
        w.box(c,h-.66,w.length+.72,.71,.79,concrete,.22)
        if w.length>12:
            w.box(c,z,w.length+.46,.57,.88,concrete,.19)
            if m.detail:
                for j in range(1,5):
                    w.box(c,z+j*(h-z)/5-.21,w.length,.35,.47,concrete,.13)


def hall(u,v):
    # The white shell turns upward as it reaches the curved south glass wall.
    x = -10.01+27.52*u-2.27*v+4.51*sin(pi*v)*(u-.5)
    y = (-37.56-19.91*sin(u*2.04))*(1-v)+2.61*v
    crest = max(0,4*u*(1-u))**.61
    z = 15.48+2.37*v+crest*(10.53-4.99*v+1.21*sin(2*pi*v))
    return x,y,z


def commons(u,v):
    # Smaller, west-facing vault over the gap between two office ranges.
    x = -27.47-4.19*sin(u*pi)+v*(37.42+4.19*sin(u*pi))
    y = 16.87+18.34*u-3.29*v
    z = 17.95+.95*u+sqrt(max(0,4*u*(1-u)))*(6.34-3.57*v)
    return x,y,z


def canopy(m,point):
    n = 12 if m.detail else 8
    for i in range(n):
        u,t = i/n,(i+1)/n
        for j in range(n):
            a,b = j/n,(j+1)/n
            m.quad(point(u,a),point(t,a),point(t,b),point(u,b),shell)
        if m.detail and i%3==0:
            path = [point(k/n,u) for k in range(n+1)]
            m.rail(path,.076,mullion,4)
        for v in (0,1):
            p,q = point(u,v),point(t,v)
            m.quad((*p[:2],-7.26),(*q[:2],-7.26),q,p,atrium)
            m.beam(p,q,.227,rim,5)
            if m.detail:
                m.beam((*p[:2],-7.26),p,.114,mullion,5)
                for z in (2.11,6.23,10.35,14.47):
                    m.beam((*p[:2],z),(*q[:2],z),.087,rim,4)
            if i%4==2 and v==0:
                m.light(*p[:2],8.03,9.38,"c1e3fc")
        for v in (0,1):
            p,q = point(v,u),point(v,t)
            m.quad((*p[:2],-7.26),(*q[:2],-7.26),q,p,atrium)
            m.beam(p,q,.21,rim,5)


def build(m):
    wing(m,[(-23,-38),(-9,-39),(-7,-2),(-20,3)],-4.79,15.82)
    wing(m,[(16,-41),(31,-42),(35,4),(14,5)],-4.71,16.29)
    wing(m,[(-35,-1),(-23,-16),(-8,-3),(15,-4),(16,14),(-29,18),(-30,2)],-.91,18.03)
    wing(m,[(-35,38),(-24,34),(11,31),(13,15),(16,14),(16,30),(22,32),
            (-6,36),(-5,54),(-34,56)],4.52,18.87)
    canopy(m,hall)
    canopy(m,commons)
    for x,y,z,b,d in [(-21,46,18.87,17,6),(-12,7.5,18.03,19,7),
                      (24.29,-18.08,16.29,7,24),(-15.41,-20.63,15.82,6.22,18.71)]:
        mechanical(m,x,y,z,b,d,1.31,"a2a39c",vents=2)
