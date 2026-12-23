"""Federal Triangle’s limestone complex and curved glass entry."""
from math import cos, sin
from art import circle, ashlar, warm, washed, curtain, glass, ceramic, metal
from architecture import bays, facade, arcade, mechanical
from details import hip

PLACE = dict(
    name='Ronald Reagan Building and International Trade Center',
    at=[-77.03067273, 38.89422886],
    angle=0,
    group='civic',
    order=48,
    detail=62,
    replace=[[3.43, -16.14, 4, 4]],
    view=[1.88, 1.05, 16.67, 16.934, 46, -122],
)


lime = ashlar("dad2bf")
cornice = washed("f6ebd6")
tiles = ceramic("b16b50")
panes = ["4a5964",warm("505967"),"495560","485261",warm("45505c")]
blue = curtain("7192a3")


def wing(m,ring,sides=None):
    arcade(m,ring,7.61,lime,panes[1],sides=sides,bay=6.4,base=-4.22,sill=1.32)
    bays(m,ring,7.61,32.83,lime,cornice,panes,floors=6,bay=4.42,width=.51,base=7.61,
         cap="b9b8ac",cornice=.92,sides=sides)
    for i,w in enumerate(m.walls(ring)):
        if sides is not None and i not in sides:
            continue
        w.box(w.length/2,26.12,w.length,.69,.63,cornice,.1)
        if w.length>15 and m.detail:
            for j in range(1,round(w.length/8.83)):
                w.box(w.length*j/round(w.length/8.83),7.61,.77,.62,18.51,lime,.13)


def build(m):
    # Concave 14th Street front. Its wings frame the long glazed central space.
    arc = [(-225+156*cos(.35-j*.0875),-43+156*sin(.35-j*.0875)) for j in range(9)]
    west = [(-75,-114),(-35,-114),(-35,27),(-75,27)]+arc
    wing(m,west,[0,1,2,3,4,5,6,7,8,9,10,11,12])
    wing(m,[(-35,-114),(69,-114),(75,-100),(75,-81),(54,-76),(40,-63),
            (27,-68),(21,-78),(-35,-78)],[0,1,2,3,4,5,6,7])
    wing(m,[(6,31),(61,31),(75,82),(72,98),(62,109),(49,116),(6,116)],[1,2,3,4,5,6])
    wing(m,[(-35,2),(52,-5),(64,36),(6,34),(-35,35)],[0,1,2,3])
    facade(m,[(7,-78),(33,-69),(48,-37),(56,4),(7,4)],-3,29,blue,cornice,
           bay=3.21,pier=.42,floors=7,cap=glass("a1b9c6"))
    m.box(-14.08,-38,-4.23,42.09,80.08,25.61,lime)
    hip(m,-14.08,-38,21.38,42.3,80.28,12.31,glass("84aab7"),ridge=64.44)
    if m.detail:
        for j in range(-7,8):
            y = -38+4.52*j
            m.rail([(-35.22,y,21.46),(-14.08,y,33.76),(7.06,y,21.46)],.18,cornice)
    for x,y,w,d in ((-53,-42,27,138),(-1,-96,103,27),(9,17,82,24),(34,67,47,71)):
        hip(m,x,y,32.84,w,d,4.61,tiles)
        mechanical(m,x,y,35.69,min(w*.6,33),min(d*.52,28),3.63,metal("a6a6a0"),vents=3)
    # A round pavilion and the colonnade facing the plaza.
    m.column(64,4,-3,17.69,24.66,blue,24)
    for x,y in circle(64,4,17.85,24):
        m.column(x,y,-2.3,.81,24.21,cornice,7)
    m.column(64,4,21.66,18.97,1.71,cornice,24)
    m.dome(64,4,23.37,16.07,5.03,glass("7aa4b5"),24,5)
    for y in (-50,-26,-4):
        m.light(56+.21*y,y,5.23,15.31,"ffcd91")
