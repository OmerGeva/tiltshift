"""Meridian Hill’s thirteen cascading basins and lower pool."""
from art import water, cascade, pavers, ashlar
from details import jet, shrub, lamp, bench

PLACE = dict(
    name='Meridian Hill Park · Cascading Fountain',
    at=[-77.03568047, 38.92021257],
    angle=2.3,
    group='park',
    order=61,
    detail=62,
    clear=[[0.5, 0, 15.3, 87], [1, -62, 43, 20]],
    view=[1.17, -15.24, 4.63, 18.161, 54, 22.7],
)


cast = ashlar("ae9981")
trim = "dcc6a4"
pool = water("61aca7")
spill = cascade("a2dfe0")

# North plaza to south terrace. The basin rims widen down the hill.
levels = [6.34,5.63,4.93,4.22,3.51,2.8,2.13,1.48,.83,.18,-.47,-1.1,-1.74,-2.37]


def build(m):
    y = 33.14
    m.box(0,37.54,3.32,18.3,9.04,4.47,cast,top=pavers("dac6ad"))
    for sign in (-1,1):
        x = 4.37*sign
        m.column(x,37.5,7.79,3.61,.43,trim,20)
        m.column(x,37.5,8.22,3.26,.09,cast,20,cap=pool)
        jet(m,x,37.5,8.31,2.71,width=.17,n=8)
        m.light(x,36,8.9,5.11,"adddee")
    m.box(0,32.85,3.8,6.17,1.06,4.38,cast,top=trim)
    m.box(0,32.28,6.36,4.69,.15,1.76,spill)
    # Thirteen separate levels, each with a lip and return walls.
    for j,z in enumerate(levels[:-1]):
        length = 4.82
        v = y-j*length
        cx = .094*j
        w = 5.09+j*.25
        floor = z-2.68
        m.box(cx,v-length/2,floor,w+1.24,length,2.65,cast,top=trim)
        m.box(cx,v-length/2,z-.03,w,length,.08,cast,top=pool)
        m.box(cx,v-length-.06,levels[j+1],w*.93,.21,z-levels[j+1]+.11,spill,top=pool)
        for side in (-1,1):
            x = cx+side*(w/2+.34)
            m.box(x,v-length/2,z-.16,.68,length+.02,.47,cast,top=trim)
            if m.detail:
                m.box(x,v-length+.19,z-.06,.87,.91,.63,cast,top=trim)
        if j%3==0:
            m.light(cx,v-length,z+1.12,w+.7,"afd9e1")
    # The last ledge drains to a forebay, then into the broad lower pool.
    m.box(1.22,-34.61,-7.32,13.37,10.18,4.89,cast,top=trim)
    m.box(1.22,-34.61,-2.43,12.32,10.17,.12,cast,top=pool)
    m.box(1.22,-39.76,-3.97,9.18,.18,1.69,spill)
    m.box(1.22,-44,-7.61,12.3,8.71,3.56,cast,top=trim)
    m.box(1.22,-44,-4.05,10.43,8.7,.13,cast,top=pool)
    m.box(1.22,-48.44,-5.11,8.83,.23,1.22,spill)
    m.box(1.17,-62.31,-9.63,42.17,20.47,4.48,cast,top=trim)
    m.box(1.17,-62.31,-5.15,40.71,19.21,.09,cast,top=pool)
    m.box(1.22,-50.44,-7.07,8.84,4.01,2.07,cast,top=pool)
    for x in (-11.14,1.17,13.48):
        jet(m,x,-62.31,-5.06,3.01,width=.19)
        m.light(x,-62.31,-4.47,9.17,"bbd6f1")
    with m.drape():
        for side in (-1,1):
            for k in range(14):
                v = -33+k*5
                u = .48+side*(9.93-.024*v)
                m.box(u,v,-.54,.92,5,1.51,cast,top=trim)
                if m.detail:
                    shrub(m,u+2.42*side,v,.1,1.38)
            for j in range(4):
                lamp(m,side*10.91+.78,-44+j*24,.18,3.63)
            if m.detail:
                bench(m,side*12.33,-50,.19)
