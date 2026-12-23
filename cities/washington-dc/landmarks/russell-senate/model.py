"""Russell Senate Office Building around a central courtyard."""
from art import rectangle, ashlar, washed, warm, metal, glass
from architecture import bays, pillar, steps
from details import flag, hip

PLACE = dict(
    name='Russell Senate Office Building',
    at=[-77.00691804, 38.89286102],
    angle=0,
    group='civic',
    order=68,
    detail=62,
    replace=[[4.5, -4.71, 4, 4]],
    view=[-3.45, -2.5, 14.87, 17.382, 53, 32],
)


marble = ashlar("dfdacf")
base = ashlar("b1aba1")
trim = washed("f2ebd9")
copper = metal("869289")
windows = [warm("4b515c"),"3f4750","384651","515759",warm("474b51")]


def wing(m,ring,sides):
    m.prism(ring,-6,8.65,base)
    bays(m,ring,8.65,24.37,marble,trim,windows,floors=3,bay=4.61,
         base=8.65,sides=sides,cornice=.92,cap="a4aaa7")
    for i,w in enumerate(m.walls(ring)):
        if i not in sides or w.length<5:
            continue
        w.box(w.length/2,8.18,w.length+.36,.94,.56,marble,.26)
        w.box(w.length/2,21.21,w.length+.58,.97,.74,trim,.34)
        w.row(round(w.length/4.64),4.12,2.72,2.26,windows[1],out=.16)
    return m.walls(ring)


def build(m):
    front = [(-65.45,-65.34),(66.72,-65.34),(66.72,-43.61),(-10.93,-43.61),
             (-27.28,-19.13),(-61.21,-20.02),(-73.65,-59.47)]
    south = wing(m,front,[0,2,3,5,6])[0]
    wing(m,rectangle(55.61,.41,22.24,88.21),[1,3])
    wing(m,[(-45.71,43),(-19.24,43),(-13.17,42.32),(66.8,43.79),(66.8,68.37),
            (-38.11,68.37)],[0,2,3,4,5])
    diagonal = wing(m,[(-61.21,-20.02),(-27.28,-19.13),(-34.36,-14.27),
                       (-19.24,43),(-45.71,43)],[2,4])[4]
    for j in range(14):
        diagonal.box((j+.5)*diagonal.length/14,8.71,1.51,.73,12.53,trim,.24)
    hip(m,55.61,.41,24.39,20.82,86.57,3.33,copper)
    hip(m,.3,-54.31,24.39,121.07,19.57,3.27,copper)
    hip(m,14.66,56.33,24.39,95.37,21.63,3.27,copper)
    # The southwest rotunda is under a low skylight.
    m.column(-50.72,-50.03,24.38,12.42,2.17,marble,24)
    m.dome(-50.72,-50.03,26.55,11.62,3.62,copper,24,6)
    m.dome(-50.72,-50.03,29.53,4.57,1.37,glass("8dadbd"),18,4)
    u = south.length/2
    south.box(u,-4,131.87,4.35,12.77,base,2.18)
    for j in range(34):
        s = u+(j-16.5)*3.83
        pillar(m,*south.xy(s,2.96),8.77,12.47,.81,marble,trim)
        if j%5!=0:
            south.panel(s,4.19,2.04,2.81,windows[j%5],4.43)
    south.box(u,21.24,132.76,4.69,1.63,marble,2.31)
    south.box(u,22.87,133.04,5.12,.74,trim,2.49)
    for off in (-49.77,0,49.77):
        steps(south,u+off,4.18,12.31,4.53,3.58,marble,out=4.33,rails=.81)
        for k in (-1,0,1):
            south.arch(u+off+k*3.61,4.18,3.03,4.16,windows[0],4.47)
        m.light(*south.xy(u+off,6.7),6.87,9.63,"ffcc84")
    flag(m,-48.84,-66.22,23.6,11.63)
