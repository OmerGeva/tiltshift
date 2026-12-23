"""The Octagon’s circular entry tower and angled brick wings."""
from math import pi
from art import circle, rectangle, brick, shingle, ashlar, warm, washed
from architecture import bays, steps
from details import sash, lamp

PLACE = dict(
    name='The Octagon House',
    at=[-77.04143806, 38.89635374],
    angle=-0.86,
    group='landmark',
    order=71,
    detail=62,
    replace=[[-1.33, -0.13, 4, 4]],
    view=[-0.05, -0.64, 6.69, 19.938, 46, 36.86],
)


red = brick("a45943")
stone = ashlar("c1a887")
trim = washed("f7e7c7")
slate = shingle("68635d")
pane = warm("394447")


def build(m):
    # The site constrains two unequal wings to meet at an acute angle.
    ring = [(-10.27,-1.72),(-6.27,-3.31),(1.12,-8.74),(10.26,-5.12),
            (7.88,2.27),(-2.93,8.71),(-10.27,8.71)]
    m.prism(ring,-2,1.88,stone)
    bays(m,ring,1.88,11.89,red,trim,[pane,"46494b",pane],base=1.88,bay=3.12,
         floors=3,cap=slate,cornice=.34,sides=[2,3,4,5,6],width=.37)
    for x,y,w,d,a in [(-6.55,2.53,7.65,12.44,0),(1.84,-1.79,14.46,8.88,.375)]:
        roof = rectangle(x,y,w,d,a)
        upper = rectangle(x,y,max(.32,w-7),max(.32,d-7),a)
        m.prism(roof,11.87,14.69,slate,roof=upper)
    x,y = -4.27,-3.91
    m.column(x,y,-2,4.22,3.88,stone,24)
    m.column(x,y,1.88,4.22,10.32,red,24)
    m.column(x,y,12.2,4.41,.43,trim,24)
    m.column(x,y,12.63,4.42,2.17,slate,24,1.11)
    for i,w in enumerate(m.walls(circle(x,y,4.22,8,pi/8))):
        c = w.length/2
        if i==4:
            w.arch(c,1.81,2.17,3.28,trim,.41)
            w.arch(c,1.81,1.77,3.09,pane,.52)
            w.panel(c,1.81,1.48,2.49,"71462c",.59)
            steps(w,c,1.81,2.71,3.22,2.33,stone,rails=.23,out=.42)
            for side in (-1,1):
                lamp(m,*w.xy(c+side*1.49,1.02),1.72,2.33)
        else:
            sash(w,c,2.32,1.06,2.11,pane,trim,.42,False)
        for z,h in [(5.78,1.98),(9.02,1.61)]:
            sash(w,c,z,1.03,h,pane,trim,.43,False)
    for x,y in [(-6.61,5.89),(6.71,-3.66),(1.37,2.75)]:
        m.box(x,y,11.66,.98,1.77,4.02,red)
        m.box(x,y,15.68,1.09,1.88,.24,stone)
