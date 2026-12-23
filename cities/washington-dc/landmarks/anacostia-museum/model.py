"""Anacostia Community Museum’s brick and glass volumes."""
from art import rectangle, circle, warm, brick, glass, metal, ceramic
from architecture import facade, steps, mechanical

PLACE = dict(
    name='Anacostia Community Museum',
    at=[-76.97685107, 38.85656147],
    angle=26.03,
    group='museum',
    order=80,
    detail=62,
    replace=[[2.0, 0.92, 4, 4]],
    view=[0.29, 1.48, 4.51, 19.119, 57, 141.97],
)


masonry = brick("a85136")
stripe = "d27b4c"
cobalt = ceramic("286489")
pane = warm("477388")
cast = "d6c099"
roof = metal("928978")


def build(m):
    main = rectangle(2.69,2.21,31.79,49.87)
    m.prism(main,-3.04,8.11,masonry,roof)
    for i,w in enumerate(m.walls(main)):
        c = w.length/2
        w.box(c,7.71,w.length+.39,.62,.51,stripe,.07)
        for z in (2.23,3.64,6.11):
            w.panel(c,z,w.length,.26,stripe,.072)
        if i%2:
            for j in range(4):
                u = 6.84+j*11.94
                w.box(u,1.52,6.17,.47,4.45,cobalt,.16)
                for k in range(3):
                    w.panel(u+(k-1)*1.89,1.7,1.76,4.11,pane,.43)
        if m.detail:
            for j in range(round(w.length/2.32)):
                s = (j+.5)*w.length/round(w.length/2.32)
                for k in range(4):
                    w.panel(s+.44*(k%2),6.41+.27*k,.74,.23,"e59d72",.12)
    m.box(-14.77,5.54,-3.11,7.31,9.27,10.62,masonry,top=roof)
    m.prism([(-10.71,-29.96),(-3.03,-26.98),(9.08,-29.82),(12.11,-22.23),
             (-10.37,-22.28)],-3.32,7.71,masonry,roof)
    # North entry framed by concrete cylinders with glass block and tile bands.
    facade(m,rectangle(3.95,27.44,11.47,3.22),-2.42,8.34,pane,cobalt,
           bay=1.26,floors=3,pier=.14,belt=.18,cap=cobalt)
    for x in (-1.02,9.07):
        m.column(x,26.38,-2.07,3.22,11.29,cast,18,2.91)
        for z in (1.46,4.37,7.27):
            m.column(x,26.38,z,3.23,.36,cobalt,18)
            if m.detail:
                for w in m.walls(circle(x,26.38,3.17,18))[::2]:
                    w.panel(w.length/2,z+.51,.61,1.67,glass("6297a3"),.06)
        m.column(x,26.38,9.22,3.13,.47,cobalt,18,cap="aaa498")
    entry = m.walls(rectangle(3.95,27.44,11.47,3.22))[2]
    entry.box(5.73,4.56,7.41,2.36,.46,cobalt,1.17)
    steps(entry,5.73,.71,6.18,3.87,1.47,cast,base=-3)
    m.light(3.95,30.18,2.87,6.57,"ffd994")
    for x in (-4.71,10.15):
        mechanical(m,x,-8.82,8.11,6.32,11.53,2.24,"9e8063",vents=2)
        for k in range(3):
            m.box(x,5.34+k*5,8.11,7.71,2.6,.72,roof,top=glass("96adb1"))
    m.box(2.72,-5,8.11,5.74,32.28,1.44,roof,top="a09278")
    m.box(2.72,-4,9.55,2.11,26.73,.71,cast,top="c7bba9")
