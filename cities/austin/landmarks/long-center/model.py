"""The Long Center for the Performing Arts · Austin, Texas."""
from math import cos, pi, sin
from art import ashlar, curtain, glass, lit_stone, metal, pavers, rectangle, warm
from details import bench, planter
from architecture import facade, mechanical

PLACE = {'name': 'The Long Center for the Performing Arts',
 'at': [-97.75110524, 30.26026743],
 'angle': 42.14,
 'group': 'attraction',
 'order': 14,
 'view': [1, 0, 12, 18.249, 57, -110.14],
 'detail': 67,
 'replace': [[-6.39, -1.05, 3, 3]],
 'anchor': [-6, 0, 29],
 'clear': [[9, 0, 96, 66], [-8, 0, 77, 81], [0, 0, 86, 76]]}


def build(m):
    trim=lit_stone("e9e5d9")
    chalk=ashlar("d4cbb5")
    rim=metal("adb9b8")
    copper=metal("5c9891")
    panes=curtain("467b86")
    def arc(r,a,b,steps):
        return [(12.1+r*cos(a+(b-a)*k/steps),r*sin(a+(b-a)*k/steps)) for k in range(steps+1)]
    # The open part of the original auditorium footprint is the city terrace.
    plan=arc(45.7,-1.87,1.87,48 if m.detail else 26)
    m.prism(plan,-4,1.51,chalk,pavers("ddc9a8"))
    for i in range(7):
        r=46+.69*i
        loop=arc(r,-.58,.58,16)+arc(r-.71,.58,-.58,16)
        m.prism(loop,-2,1.47-i*.18,chalk,"e6d8bc")
    m.box(-22,0,-4.2,58,46,14.9,chalk,top="a8b1ab")
    m.box(-10,0,-3,54,60,14.3,copper,top="b4beb5")
    for s in (-1,1):
        m.box(-2,s*33,-2,40,13,12.62,chalk,top="b3bfaf")
        facade(m,rectangle(7,s*23,27,14),10.5,17.46,copper,rim,bay=2.15,
               floors=3,pier=.12,belt=.1,crown=trim,cap="acb7af")
        facade(m,rectangle(18.7,s*23,6,14),.92,10.55,glass("5b8d86"),trim,bay=2.7,floors=2)
    # Three levels of glass between the concert hall and the terrace.
    facade(m,rectangle(18.7,0,6.8,33),.88,17.5,panes,rim,bay=2.1,floors=3,pier=.16,
           rail=trim,crown=trim,cap="c6c9bd")
    m.box(24.4,0,5.14,5.5,29.4,.44,trim)
    for j in range(-3,4):
        m.column(26,j*4.6,.9,.25,4.25,trim,8)
        if m.detail:
            m.box(22.32,j*4.6,1,.19,4,3.54,warm("4b7372"))
            m.box(22.46,j*4.6,1,.12,.14,3.6,trim)
    m.box(-3,0,10.7,43.4,35,13.04,copper,top="acb8b2")
    m.box(-34.1,0,10.64,23,31,18.55,metal("69938b"),top="9aa8a8")
    m.box(-36,0,29.19,16,24,.52,rim,top="748d8a")
    if m.detail:
        # Offset panel tones suggest metal reused from the old roof.
        for x,y,z,w,d,h in [(-3,0,17.55,43.4,35,6.19),(-34.1,0,11,23,31,18.1)]:
            for wall in m.walls(rectangle(x,y,w,d)):
                n=round(wall.length/1.9)
                for j in range(n):
                    for k in range(round(h/1.55)):
                        if (j*31+k*13+j*k)%7 in (0,1,3):
                            wall.panel(wall.length*(j+.5)/n,z+1.54*k,wall.length/n-.06,
                                       1.49,metal(("83ab9b","aec3a9","427c79")[(2*j+3*k+j*k)%3]))
        mechanical(m,3,12,23.75,9,7,1.94,"919fa0")
        for y in (-33,33):
            for j in range(7):
                m.box(-21+6.3*j,y,10.63,1.1,9,.43,rim)
        for y in (-16,16):
            for x in (29,36,43):
                bench(m,x,y,1.56,a=pi/2)
                planter(m,x,y-2.2,1.56,1.13)
    # The filled-in western arc merges with the lower wings.
    n=48 if m.detail else 24
    outer=arc(45.83,-2.28,2.28,n)
    inner=arc(43.67,-2.28,2.28,n)
    for i in range(n):
        m.prism([inner[i],outer[i],outer[i+1],inner[i+1]],9.74,10.89,trim,"f5f2e1",bottom=True)
    for j,(x,y) in enumerate(arc(44.75,-2.28,2.28,24)):
        m.column(x,y,-2,.56,11.78,trim,10 if m.detail else 6)
        if m.detail:
            m.column(x,y,9.1,.57,.69,trim,10,1.07)
            m.column(x,y,1.52,.72,.49,chalk,10)
        if x>19:
            m.light(x,y,2.6,5.1,"ffe0ac")
            m.light(x,y,9.54,4.6,"ffe5b4")
    for y in (-12,-4,4,12):
        m.light(24,y,4.93,6.9,"ffc17e",True)
