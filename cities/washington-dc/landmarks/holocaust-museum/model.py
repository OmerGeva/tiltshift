"""Brick towers and the recessed Hall of Witness skylight."""
from math import pi
from art import brick, glass, warm, metal, ashlar, curtain
from architecture import bays, mechanical, facade
from details import hip

PLACE = dict(
    name='United States Holocaust Memorial Museum',
    at=[-77.03275994, 38.88664262],
    angle=0,
    group='museum',
    order=29,
    detail=62,
    replace=[[3.38, 1.12, 4, 4]],
    view=[1.82, 0.15, 12.59, 18.296, 63, -62],
)


brickwork = brick("a3614c")
stone = ashlar("d6c4a8")
trim = "e6d6bc"
glasswall = curtain("677a7e")
steel = metal("586766")
panes = ["364850", "48545c", warm("55514e"), "435359"]


def build(m):
    # Two towers separated by a low glass spine.
    for x,y,w,d,h in [(7.91,17.8,65.62,20.41,23.11),(13,-12.41,62.45,17.7,22.16)]:
        bays(m,(x,y,w,d),3.4,h,brickwork,trim,panes,bay=4.08,width=.32,
             floors=4,piers=True,cap="827972",base=-4.4)
        mechanical(m,x-3.06,y,h,26.61,7.51,1.76,"9c9386",vents=5)
        for t in (-.37,.37):
            m.box(x+w*t,y,h,5.62,8.91,3.52,brickwork,top="a09788")
    plan = [(-23,-4.25),(41,-4.25),(41,8.21),(-23,8.21)]
    facade(m,plan,-3,14.83,glasswall,steel,bay=3.22,floors=4,cap=False)
    hip(m,9,2,14.83,64,12.46,2.91,glass("718a8d"),ridge=64)
    for x in (-10.1,13.7,32.69):
        m.box(x,2.1,17.91,4.5,12.52,2.72,glasswall,top=steel)
        m.box(x,2.1,17.63,4.61,12.52,.28,steel)
    if m.detail:
        for j in range(26):
            x = -22.72+2.52*j
            for y in (-4.26,8.11):
                m.wire((x,y,14.96),(x,2,17.87),.113,steel)
    # Pale limestone Hall of Remembrance, visibly hexagonal in plan.
    m.column(-37.42,-3.62,-3.23,15.16,22.72,stone,6,phase=pi/6)
    m.column(-37.42,-3.62,19.49,15.45,1.02,trim,6,phase=pi/6)
    m.column(-37.42,-3.62,20.51,13.92,3.69,metal("758987"),6,4.13,phase=pi/6)
    m.column(-37.42,-3.62,24.2,4.12,.76,glass("a0b5b4"),6,phase=pi/6)
    m.box(-26,-12.73,-3.1,20.13,17,18.52,stone,top="a19786")
    m.box(-5.1,-23.65,-1.92,21.83,8.7,21.64,stone,top="ab9e8c")
    m.prism([(38,-21.1),(44.8,-21.1),(45,-6.21),(51,3.6),(45,16.05),(45,27.99),(35,27.99)],
            -3.27,21.96,stone,"a79f92")
    # Four copper caps and a projecting limestone frame over the east door.
    for x in (-18.9,-3.3,16.3,34.41):
        m.box(x,23.38,20.6,9,9.4,5.51,brickwork)
        hip(m,x,23.38,26.11,9.21,9.62,3.86,metal("647e78"),ridge=.31)
    for s in (-1,1):
        m.box(47.15,3.7+8.43*s,-2.3,5.83,3.4,20.46,stone)
    m.box(48.31,3.7,18.16,6.21,20.27,2.76,trim)
    m.box(49.65,3.7,1.83,3.1,13.48,16.33,glasswall)
    for j in (-1,0,1):
        m.box(51.49,3.7+j*3.7,1.7,1.1,3.26,5.08,warm("3f4b50"))
    m.box(52.16,3.7,6.78,4.57,13.52,.46,steel)
    m.light(53.48,3.7,5,9.6,"ffdeab")
    for x in (-46.1,41):
        m.light(x,7.4,3.2,9.4,"ffd5a0")
