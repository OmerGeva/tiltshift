"""A Doric peristyle framing the open east chamber."""
from art import rectangle, washed, ashlar, alabaster
from architecture import pillar, steps
from details import hip

PLACE = dict(
    name='Lincoln Memorial',
    at=[-77.05017135, 38.88928009],
    angle=0,
    group='monument',
    order=4,
    detail=62,
    replace=[[-0.0, 0.0, 4, 4]],
    clear=[[12, 0, 88, 66]],
    view=[3.0, 0.0, 9.0, 18.617, 72, -78],
)


stone = washed("f2eedf")
shade = ashlar("d7d2c5")
edge = "eeeae2"


def lincoln(m):
    # Original miniature silhouette of the seated 1922 figure.
    marble = alabaster("fff7e9")
    m.box(-5.2,0,2.5,5.4,5.8,.53,edge)
    m.box(-5.2,0,3.03,4.7,5.05,2.45,shade)
    m.box(-5.2,0,5.48,4.95,5.26,.3,edge)
    m.box(-6.23,0,5.78,2.7,3.94,1.83,marble)
    m.box(-7.16,0,7.55,.67,4.03,2,marble)
    m.ellipsoid(-6.12,0,8.97,.92,1.34,1.58,marble,10,5)
    m.ellipsoid(-5.83,0,10.97,.56,.5,.75,marble,10,5)
    for sign in (-1,1):
        y = sign*1.58
        m.box(-5.63,y,6,2.97,.61,2.38,marble)
        m.beam((-6.26,y*.74,9.85),(-5.93,y,8.71),.39,marble,7)
        m.beam((-5.93,y,8.71),(-4.37,y,8.5),.32,marble,7)
        m.beam((-5.9,.44*y,7.86),(-4.04,.55*y,7.56),.67,marble,8)
        m.beam((-4.04,.55*y,7.56),(-3.59,.54*y,6.03),.54,marble,7,.37)
        m.box(-3.33,.54*y,5.8,1.21,.84,.52,marble)


def build(m):
    m.box(0,0,-4.8,41.9,63.7,5.1,shade,bottom=False)
    n = 7 if m.detail else 3
    for j in range(n):
        t = j/n
        m.box(0,0,.3+2.2*t,41.8-4*t,63.4-4*t,2.2/n,edge,bottom=False)
    stair = m.walls(rectangle(0,0,38.3,59))[1]
    steps(stair,29.5,2.5,22,16.6,7.2,"ded8cc",count=29,base=-6.7,rails=2.1)
    m.box(38.25,0,-8.2,5.1,31,3.56,shade,top=edge)
    steps(stair,29.5,-4.64,29,15.2,5.24,"ddd7ca",count=24,base=-11.5,out=21.65,rails=1.2)
    # 12 on each long side, plus six intermediate columns at each end.
    for side,w in enumerate(m.walls(rectangle(0,0,33.2,54.8))):
        n = (7,11)[side%2]
        for j in range(n):
            pillar(m,*w.xy(j*w.length/n),2.5,13.42,1.15,stone,edge,n=12)
    m.box(-11.6,0,2.5,2.2,43.6,13.42,"8e857c")
    for s in (-1,1):
        m.box(.1,s*16.1,2.5,23.4,11.4,13.42,"b3ab9e")
        for j in range(4):
            pillar(m,-7.3+j*5,s*9.36,2.5,13.42,.69,edge,edge)
    lincoln(m)
    m.box(0,0,15.92,37.3,58.8,3.9,stone)
    m.box(0,0,19.82,38,59.5,.81,edge)
    m.box(0,0,20.63,32.9,54.8,2.92,stone)
    m.box(0,0,23.55,33.5,55.48,.6,edge)
    hip(m,0,0,24.15,33.4,55.38,1.64,"c4c5be")
    if m.detail:
        for w in m.walls(rectangle(0,0,37.3,58.8)):
            for j in range(round(w.length/4.9)):
                s = w.length*(j+.5)/round(w.length/4.9)
                w.box(s,16.9,.89,.22,1.98,"d3d0c6",.12)
                w.box(s,18.88,1.24,.27,.22,edge,.14)
            w.box(w.length/2,19.41,w.length,.42,.29,edge,.1)
        for s in (-1,1):
            m.box(34,s*13.5,-5.5,3.8,3.5,3.6,edge)
            m.column(34,s*13.5,-1.9,1.05,1.32,stone,12,1.6)
    m.light(-2.3,0,8.9,9,"ffdda3")
    for y in (-21,0,21):
        m.light(20,y,3,9,"ffeabd")
