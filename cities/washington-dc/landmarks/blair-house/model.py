"""Blair and Lee Houses on Pennsylvania Avenue."""
from art import rectangle, warm, washed, brick, ashlar, shingle
from architecture import steps
from details import hip, sash, flag

PLACE = dict(
    name='Blair House',
    at=[-77.0387295, 38.8990304],
    angle=0,
    group='landmark',
    order=65,
    detail=62,
    replace=[[9.27, -1.79, 4, 4]],
    buildingCut=[[-6.24, 0.12, 16.86, 15.91]],
    view=[1.09, -1.4, 6.38, 19.992, 50, -16],
)


stone = ashlar("c7b19a")
ivory = washed("faedd7")
red = brick("955c4b")
slate = shingle("575c61")
pane = warm("4e5253")


def house(m,x,y,w,d,h,wall,n):
    plan = rectangle(x,y,w,d)
    m.prism(plan,-2.7,h,wall,slate)
    hip(m,x,y,h,w+.34,d+.39,2.49,slate,ridge=8.21)
    for i,face in enumerate(m.walls(plan)):
        face.box(face.length/2,h-.31,face.length+.37,.41,.42,ivory,.18)
        if i%2:
            if m.detail:
                face.row(3,5.44,1.82,1.16,pane)
            continue
        for j in range(n):
            s = w*(j+.5)/n
            for k in range(3):
                z = 1.91+k*3.32
                if i==0 and j==n//2 and k==0:
                    face.arch(s,1.29,2.28,3.27,ivory,.16)
                    face.arch(s,1.29,1.89,3.02,pane,.22)
                    face.panel(s,1.29,1.28,2.44,"363c39",.27)
                    steps(face,s,1.29,2.63,2.64,1.53,"ad9f8d",rails=.22)
                    m.light(*face.xy(s,1.74),3.09,4.49,"f5c287")
                else:
                    sash(face,s,z,1.16,2.16-k*.23,pane,ivory,arched=False)
                    if m.detail:
                        for side in (-1,1):
                            face.panel(s+side*.91,z+.08,.41,2-k*.23,"344a44",.15)
        if m.detail and wall==stone:
            for s in (.31,w-.31):
                for j in range(18):
                    face.box(s,.35+j*.61,.5 if j%2 else .83,.19,.56,"d9c5ae",.04)
    for u in (-1,1):
        m.box(x+u*(w/2-1.13),y,h-.21,1.19,2.21,3.68,red)


def build(m):
    house(m,-6.03,.09,16.24,14.32,11.23,red,5)
    house(m,9.19,-.83,14.27,13.93,11.71,stone,5)
    flag(m,9.19,-8.38,.14,11.18,.67)
