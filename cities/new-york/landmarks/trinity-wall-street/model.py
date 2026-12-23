"""A brownstone nave ending in a clock tower and a pierced Gothic spire."""
from math import pi
from art import ashlar, circle, masonry, rectangle, standing_seam, warm, washed
from architecture import facade, fins, section

PLACE = dict(name="Trinity Church", at=[-74.01220125, 40.70800654], angle=-31.754,
             group="landmark", order=112, detail=84, view=[26.0, 3.0, 41.0, 18.72, 30.0, -115],
             anchor=[28, 3, 85.7], replace=[[-2.94, 1.73, 9, 9]])

SITE = [(-31.4, 18.1), (-31.4, 20.9), (-33.9, 20.9), (-33.9, 15.1), (-29.4, 15.1), (-29.4, 9.5),
        (-26.2, 9.5), (-26.2, -12.5), (-28.3, -12.5), (-28.3, -22.0), (-5.4, -22.0), (-5.4, -12.5),
        (-8.6, -12.5), (-8.6, -8.4), (18.6, -8.4), (18.6, -12.7), (23.4, -12.7), (24.1, -3.0),
        (33.9, -3.0), (33.9, 9.0), (24.0, 9.0), (24.0, 20.1), (18.8, 20.1), (18.8, 15.4), (-9.0,
        15.4), (-9.0, 22.0), (-26.8, 22.0), (-26.8, 18.1)]


BROWN = ashlar("a37d63")
LIME = ashlar("c29b78")
SLATE = standing_seam("536468")
GOLD = washed("efbf85")


def lancet(w,x,z,width,h):
    top = z+h-.68*width
    pane = warm("55484a")
    w.panel(x,z,width,top-z,pane,.082)
    w.model.tri(w.pt(x-width/2,top,.082),w.pt(x+width/2,top,.082),w.pt(x,z+h,.082),pane)
    if w.model.detail:
        w.panel(x,z,.12,h,LIME,.18)
        w.model.rail([w.pt(x-width/2,z,.2),w.pt(x-width/2,top,.2),w.pt(x,z+h,.2),
                      w.pt(x+width/2,top,.2),w.pt(x+width/2,z,.2)],.12,LIME,4)


def build(m):
    m.prism(SITE,-3,7.5,BROWN,SLATE)
    facade(m,rectangle(-16.7,-15.25,19.5,13.1),7.5,13.4,
           masonry("b0886b"),LIME,bay=3.1,cap=SLATE)
    for y in (-5.8,11.8):
        m.prism(rectangle(3,y,41,6),7.5,14,BROWN)
        m.prism(rectangle(3,y,41,6),14,18,SLATE,
                roof=rectangle(3,y+(-2.74 if y>3 else 2.74),41,.48))
        w = m.wall((-17.5,-8.8),(23.5,-8.8)) if y<3 else m.wall((23.5,14.8),(-17.5,14.8))
        for j in range(8):
            u = (j+.5)*41/8
            lancet(w,u,2,2.7,10.3)
            w.box(u-2.28,0,.8,1.28,15,LIME,.34)
    nave = rectangle(2.6,3,45.2,12.9)
    m.prism(nave,7.5,21,BROWN)
    for j in (0,2):
        w = m.walls(nave)[j]
        for i in range(9):
            lancet(w,2.5+5*i,17.2,2.4,3.5)
    m.prism(nave,21,29.2,SLATE,roof=rectangle(2.6,3,45.2,.32))
    tower = rectangle(28.2,3,11.4,11.4)
    m.prism(tower,7.5,45,BROWN)
    for w in m.walls(tower):
        lancet(w,5.7,.25,4.8,8.7)
        lancet(w,5.7,10.5,5.6,15.8)
        for u in (3.89,7.51):
            lancet(w,u,34,2.63,8.84)
        if m.detail:
            w.clock(5.7,29.7,1.85,.21,face=GOLD,ink="433930")
        else:
            w.panel(5.7,28.3,2.8,2.8,GOLD,.21)
    for z in (9.6,33.3,44.8):
        m.edge(tower,z,.32,LIME,4)
    for x,y in tower:
        m.column(x,y,0,.82,44.7,LIME,6,.67)
        m.column(x,y,44.7,1.02,8.95,LIME,6,.08)
    lo,hi = circle(28.2,3,5.38,8,pi/8),circle(28.2,3,.4,8,pi/8)
    m.prism(lo,45,82.7,SLATE,roof=hi)
    fins(m,lo,hi,45,82.7,LIME,.22)
    if m.detail:
        for i in range(1,11):
            m.edge(section(lo,hi,i/12),45+i*37.7/12,.14,LIME,4)
    m.column(28.2,3,82.7,.14,3,GOLD,5)
    m.beam((28.2,2.16,84.69),(28.2,3.84,84.69),.12,GOLD,5)
