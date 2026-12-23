"""Ford’s Theatre on 10th Street."""
from art import rectangle, brick, warm, glass, metal, washed
from architecture import bays, steps
from details import hip, pediment, flag

PLACE = dict(
    name='Ford’s Theatre',
    at=[-77.02565866, 38.8966852],
    angle=0,
    group='theater',
    order=39,
    detail=62,
    replace=[[-0.89, 0.83, 4, 4]],
    view=[-0.16, -1.36, 9.79, 19.3, 48, 76],
)


red = brick("a75139")
trim = washed("f0ddbd")
dark = "263942"
pane = warm("384853")


def build(m):
    main = rectangle(.21,2.18,32.9,26.91)
    m.prism(main,-2.81,14.53,red,False)
    hip(m,.21,2.18,14.53,33.29,27.32,4.76,metal("646f73"),ridge=33.29)
    m.box(11.73,2.13,14.51,10.31,20.2,8.28,red,top="817b71")
    m.box(11.73,2.13,22.79,10.87,20.7,.52,"a7684f",top="817b71")
    west = m.walls(main)[3]
    mid = west.length/2
    # Tall paired windows over contrasting white arches on 10th Street.
    for j in range(-2,3):
        s = mid+j*4.78
        west.arch(s,.51,3.17,4.64,trim,.117)
        west.arch(s,.52,2.57,4.29,pane,.21)
        west.arch(s,6.55,2.53,6.47,"733924",.14)
        west.arch(s,6.68,2.07,6.12,pane if j%2 else dark,.21)
        west.box(s,6.33,2.7,.43,.29,trim,.11)
        west.box(s,4.52,3.61,.51,.28,trim,.13)
        if m.detail:
            for k in (-1,1):
                west.panel(s+k*.36,6.66,.09,5.83,trim,.27)
            for z in (8.38,10.4,11.82):
                west.panel(s,z,2.06,.085,trim,.34)
            west.panel(s,.57,.13,4.17,"d5c5a6",.28)
            m.light(*west.xy(s,1.28),3.09,3.1,"ffd489",True)
    for k in range(6):
        west.box(mid+(k-2.5)*4.78,.1,.61,.36,13.93,red,.16)
    pediment(west,mid,14.43,27.64,4.99,red,"af765b",.45)
    for z in (5.4,13.83):
        west.box(mid,z,27.16,.51,.29,"c9805a",.22)
    steps(west,mid,.59,24.71,1.24,.64,"c8bcaa",count=3,base=-1.71)
    bays(m,(-8.15,-14.68,16.82,7.71),.9,14.21,brick("b5765e"),trim,dark,
         floors=3,arch=True,bay=3.87,sides=[0,3],cap="938573")
    m.box(-7.83,-14.83,14.21,12.3,4.3,.91,metal("b6b1a3"),top=glass("637f86"))
    flag(m,-17,1.87,11.24,8.17,.74)
