"""Lincoln Theatre’s brick U Street frontage."""
from art import rectangle, brick, metal, glass, lit, warm
from architecture import marquee, mechanical
from details import sash

PLACE = dict(
    name='Lincoln Theatre',
    at=[-77.02898646, 38.91738881],
    angle=0,
    group='theater',
    order=90,
    detail=62,
    replace=[[-0.01, 1.07, 4, 4]],
    view=[0.0, -0.28, 9.91, 18.757, 55, -18],
)


red = brick("965740")
buff = "dec6a1"
pale = "efe3c8"
roof = "8d857e"
enameled = metal("842e23")
doors = warm("494346")


def build(m):
    main = rectangle(0,1.81,22.42,61.61)
    m.prism(main,-2.31,14.15,red,roof)
    m.box(0,24.58,14.15,21.76,15.39,7.72,red,top=roof)
    m.box(0,24.58,21.87,22.16,15.84,.46,"b19a83")
    m.box(0,25.2,22.33,12.91,6.36,1.26,metal("706c6a"))
    mechanical(m,5.28,-12.14,14.15,6.06,11.07,2.46,"837e7a",vents=3)
    m.box(-5.64,1.62,14.16,3.74,15.93,.55,"595d60",top=glass("93a1a5"))
    front,east,back,west = m.walls(main)
    back.panel(13.07,.79,5.44,5.48,"655e58")
    for w in (west,east):
        w.box(w.length/2,13.77,w.length,.45,.57,buff,.18)
        for j in range(11):
            u = (j+.5)*w.length/11
            w.box(u,-2.23,.72,.55,16.01,red,.21)
            if m.detail:
                w.panel(u+1.56,10.71,1.56,1.42,"654237",.11)
    w = front
    c = w.length/2
    w.box(c,-1.96,22.43,.45,6.01,buff,.07)
    for j in range(7):
        u = c+2.98*(j-3)
        w.panel(u,-.64,2.41,4.57,doors,.38)
        w.box(u-1.48,-1.63,.46,.87,5.75,pale,.32)
        for z in (4.97,8.95):
            sash(w,u,z,1.59,2.52,glass("50595e"),buff,arched=False)
    for u in (c-10.53,c-5.91,c+5.91,c+10.53):
        w.box(u,4.02,.93,.67,10.86,red,.14)
        w.box(u,14.88,1.17,.83,.32,pale,.21)
    for z,h in ((3.91,.38),(11.83,.33),(13.46,.41),(14.34,.41)):
        w.box(c,z,22.84,.98,h,buff,.31)
    for j in range(3):
        w.panel(c+(j-1)*5.75,12.44,4.11,.62,"be9468",.13)
    marquee(w,c,3.07,10.31,3.85,2.23,enameled,lit("ffbd66"),out=.28,bulbs=19)
    w.panel(c,3.53,9.96,1.12,"f2e1c6",4.19)
    for sign in (-1,1):
        m.beam(w.pt(c+sign*4.66,5.31,3.87),w.pt(c+sign*5.86,8.32,.36),.067,enameled)
        m.light(*w.xy(c+sign*6.3,2.95),2.67,7.84,"ffcf87")
