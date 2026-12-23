"""American History’s marble bays and deep entrance reveal."""
from art import rectangle, ashlar, warm, curtain, metal, glass, washed
from architecture import mechanical, steps

PLACE = dict(
    name='National Museum of American History',
    at=[-77.03005645, 38.89123229],
    angle=1.07,
    group='museum',
    order=19,
    detail=62,
    replace=[[1.57, -0.0, 4, 4]],
    view=[-0.4, 0.0, 11.19, 17.876, 54, -30.07],
)


lime = ashlar("ede5d6")
rim = "fffbf0"
stone = washed("e7ddc6")


def build(m):
    m.box(1.67,0,-5.73,145.89,62.74,10.33,"bbae96")
    m.box(1.67,0,4.6,146.11,63.72,15.31,lime,top="abada3")
    for w in m.walls(rectangle(1.67,0,146.11,63.72)):
        n = 35 if w.length>70 else 15
        bay = w.length/n
        for j in range(n):
            s = (j+.5)*bay
            if n==35 and abs(j-17)<=2:
                w.panel(s,4.61,bay-.12,14.04,curtain("516674"),.09)
            else:
                w.panel(s,5.14,bay-.47,13.98,"c6bcab",.074)
                w.panel(s,5.17,bay-.88,13.88,lime,.138)
                if m.detail:
                    for z in (7.4,12.1,16.8):
                        w.panel(s,z,bay-.87,.087,"c8beaa",.167)
            w.box(s-bay/2,4.16,.58,1.13,15.76,stone,.44)
            w.panel(s,.07,bay-.74,3.64,warm("46545f") if j%3 else "5b676a",.076)
        w.box(w.length/2,19.56,w.length+1.38,1.43,1.02,rim,.6)
        w.box(w.length/2,4.09,w.length+.34,1.18,.51,"e2d6c4",.33)
    m.box(1.67,0,19.91,144.1,61.8,.34,"c3bfb5",top="bdbaae")
    for y in (-1,1):
        wall = m.walls(rectangle(1.67,0,146.11,63.72))[2 if y>0 else 0]
        wall.box(73,4.65,24.51,6.81,.62,stone,3.11)
        wall.box(73,-3.53,27.3,5.37,7.61,lime,2.62)
        steps(wall,73,4.08,30.2,10.62,5.46,"dbd4c5",out=5.3,base=-6.1,rails=.86)
        for j in range(5):
            s = 73+(j-2)*4.1
            wall.panel(s,4.74,3.4,4.33,glass("486677"),.31)
            m.light(*wall.xy(s,2.61),5.69,6,"ffd799")
    m.box(-72,0,-4.1,9.7,10.36,23.78,stone)
    for x in (-47.11,49.8):
        mechanical(m,x,0,20.25,29,34.3,4.4,"b4aea3",vents=3)
    m.box(0,0,20.25,47,19,5.6,lime,top=metal("afafab"))
    for x in (-14,0,14):
        m.box(x,0,25.85,11.11,14.2,.79,"b0ada7",top=glass("7c979b"))
