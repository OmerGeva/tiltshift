"""Union Market’s canopies and rooftop lawn."""
from art import rectangle, warm, brick, metal, glass, turf, pavers, lit
from architecture import facade, mechanical
from details import cafe, bench

PLACE = dict(
    name='Union Market',
    at=[-76.99738519, 38.90860528],
    angle=-27.36,
    group='market',
    order=84,
    detail=62,
    replace=[[0.56, -1.21, 4, 4]],
    view=[0.24, -1.46, 6.25, 18.717, 51, 49.36],
)


white = brick("ede9da")
charcoal = metal("3d4442")
glassfront = warm("4c565e")
steel = "c3c5b8"


def build(m):
    shell = rectangle(.24,-.27,84.54,30.06)
    m.prism(shell,-3.16,9.42,white,pavers("aea99f"))
    for i,w in enumerate(m.walls(shell)):
        c = w.length/2
        n = 13 if not i%2 else 5
        width = w.length/n
        w.box(c,8.78,w.length+.27,.61,.72,"eeeade",.13)
        for j in range(n):
            u = (j+.5)*width
            w.panel(u,.31,width-.74,5.63,glassfront,.11)
            w.panel(u,6.24,width-.74,1.08,glass("64818c"),.09)
            if m.detail:
                for z in (1.57,3.04,4.53,5.97):
                    w.panel(u,z,width-.74,.097,charcoal,.15)
                for sign in (-1,1):
                    w.panel(u+sign*width/6,.31,.11,5.63,charcoal,.17)
            w.box(u,5.62,width-.44,3.04,.29,charcoal,1.51)
            if not i%2 and j%2:
                w.box(u,5.49,width-.46,.19,.16,lit("ffdea0"),2.87)
                m.light(*w.xy(u,2.11),3.61,7.42,"efbc82")
    # Rooftop lawn between the pavilion and service cores.
    m.box(-4.08,-.71,9.42,46.56,19.56,.23,"b5a382",top=turf("7ca96b"))
    facade(m,rectangle(30.03,.11,14.63,23.32),9.42,14.44,glassfront,white,
           bay=2.91,pier=.21,cap=steel)
    mechanical(m,-35.33,2.12,9.42,9.21,18.1,3.47,"a1a5a4",vents=2)
    for w in m.walls(shell):
        w.box(w.length/2,9.43,w.length,.14,1.07,charcoal)
    if m.detail:
        for j in range(8):
            x = -23.14+j*5.31
            m.box(x,6.84,9.66,.22,1.14,.76,steel)
            m.box(x,6.84,10.42,2.21,1.13,.12,"ba8354")
            for sign in (-1,1):
                bench(m,x,6.84+.94*sign,9.64,2.18)
        for j in range(11):
            x = -38.76+7.41*j
            cafe(m,x,-19.18,.08,["f2e8d5","db6040","eda935"][j%3])
    # Empty frames above the public canopy, without brand lettering.
    for j in range(6):
        m.box(-35.74+j*3.74,-14.51,9.42,.14,.19,5.47,charcoal)
    for h in (11.12,14.58):
        m.box(-26.41,-14.51,h,18.93,.18,.18,charcoal)
