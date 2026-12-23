"""Romanesque Old Post Office with its four-faced clock tower."""
from art import rectangle, ashlar, washed, shingle, warm, glass, metal, lit
from details import hip, roundel, flag
from architecture import bays, arcade, steps

PLACE = dict(
    name='Old Post Office and Clock Tower',
    at=[-77.02753698, 38.89412479],
    angle=0,
    group='landmark',
    order=47,
    detail=62,
    replace=[[-3.51, 0.99, 4, 4]],
    view=[-4.27, 2.04, 38.97, 17.751, 53, 151],
)


granite = ashlar("c7bfb3")
band = washed("e3d8c6")
roof = shingle("63707c")
panes = [warm("464650"),"454453","37404a",warm("4d4e59")]


def tower(m):
    x,y = -4.33,40.42
    plan = rectangle(x,y,14.98,15.41)
    m.prism(plan,-2.48,74.05,granite)
    for w in m.walls(plan):
        c = w.length/2
        for z in (13.8,37.12,48.17,57.46,68.4,73.64):
            w.box(c,z,w.length+.76,.97,.64,band,.27)
        for j in (-1,0,1):
            s = c+3.52*j
            w.arch(s,49.84,2.51,6.33,panes[0],.17,8)
            w.arch(s,69.34,2.65,3.76,"393a40",.12,7)
            if m.detail:
                w.arch(s,16.56,2.47,17.44,"6a6460",.14)
                for z in (17.31,22.6,27.86,39.73):
                    w.arch(s,z,1.98,4.26,panes[0],.19,6)
        if m.detail:
            w.clock(c,63.37,3.93,.43,face=lit("ffe3a1"),hour=10,minute=8)
        else:
            roundel(w,c,63.37,3.84,lit("ffe9ba"),"574339",.29,.38,10)
    for u,v in plan:
        m.column(u,v,13.85,.92,60.4,band,8)
        m.column(u,v,74.25,1.14,4.2,roof,8,.09)
    m.box(x,y,74.05,16.36,16.36,.92,band)
    hip(m,x,y,74.97,16.51,16.51,15.3,roof,ridge=.38)
    m.column(x,y,90.27,.29,2.52,metal("bc8c44"),6,.11)
    front = m.walls(plan)[2]
    for j,col in enumerate((band,"978875",panes[0])):
        front.arch(7.49,1.11,12.42-j*1.2,12.24-j*.66,col,.19+j*.11)
    steps(front,7.49,1.14,13.41,3.87,1.29,granite)
    m.light(x,50.1,4.12,11,"ffbb70")


def build(m):
    arcade(m,rectangle(-4.31,-.2,62.59,93.41),10.49,granite,panes[0],bay=6.12,arch=True)
    bays(m,(-4.31,-.22,62.61,93.65),10.49,38.1,granite,band,panes,
         floors=6,bay=3.74,arch=True,base=10.49,cap=roof,cornice=1.21)
    # Stone corner pavilions, side ranges and skylight over the atrium.
    for sign in (-1,1):
        x = -4.31+23.5*sign
        hip(m,x,0,38.09,15.6,91.62,11.31,roof)
        hip(m,-4.31,sign*38.32,38.12,61.71,16.19,11.03,roof)
        for v in (-39.1,39.01):
            m.box(x,v,36.06,16.63,16.83,4.11,granite)
            hip(m,x,v,40.17,17.01,17.03,12.19,roof,ridge=4.32)
            for a,b in rectangle(x,v,15.37,15.59):
                m.column(a,b,35.51,.91,6.35,band,7)
                m.column(a,b,41.86,1.04,3.98,roof,7,.07)
    hip(m,-4.31,-1.2,38.15,32.43,60.41,6.25,glass("97b5c5"))
    if m.detail:
        for j in range(-4,5):
            m.rail([(-20.51,j*3.01,38.22),(-4.31,j*3.01,44.5),(11.88,j*3.01,38.22)],.16,band)
    flag(m,20.13,39.01,52.36,6.64,.91)
    tower(m)
