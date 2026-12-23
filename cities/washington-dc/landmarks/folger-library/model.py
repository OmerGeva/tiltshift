"""The Folger’s pale marble street front and tall windows."""
from art import rectangle, ashlar, warm, washed, glass, metal, standing_seam
from architecture import bays, steps, mechanical
from details import hip

PLACE = dict(
    name='Folger Shakespeare Library',
    at=[-77.00277823, 38.88939375],
    angle=0,
    group='landmark',
    order=60,
    detail=62,
    replace=[[0.07, 0.1, 4, 4]],
    view=[0.0, 4.32, 7.12, 18.793, 46, -156],
)


marble = ashlar("ece5d4")
trim = washed("fff4de")
bronze = metal("665941")
panes = warm("495461")


def build(m):
    plan = rectangle(0,0,68.57,33.47)
    bays(m,plan,2.42,13.71,marble,trim,panes,base=-2.36,floors=2,
         sides=[0,1,3],bay=4.32,width=.42,cap="b8b7a9")
    north = m.walls(plan)[2]
    c = north.length/2
    north.box(c,12.93,68.89,.42,.86,trim,.12)
    north.box(c,-2.42,69,5.37,3.87,marble,2.68,top="dcd6c7")
    for j in range(-4,5):
        s = c+5.27*j
        # Each blank inset is deliberately plain, below the two-storey grilles.
        north.panel(s,1.87,4.57,2.33,"b4a997",.06)
        north.panel(s,1.96,4.29,2.16,"e2dac5",.12)
        north.panel(s,4.36,4.47,7.62,bronze,.08)
        north.panel(s,4.58,4.06,7.19,panes,.14)
        north.box(s,4.12,4.53,.52,.21,trim,.11)
        if m.detail:
            for k in range(-3,4):
                north.panel(s+.51*k,4.58,.093,7.18,bronze,.21)
            for k in range(1,6):
                north.panel(s,4.58+k*1.19,4.06,.1,bronze,.23)
    for j in range(10):
        s = c+5.27*(j-4.5)
        north.box(s,1.45,.72,.58,11.53,marble,.26)
        if m.detail:
            for k in (-1,0,1):
                north.panel(s+.19*k,1.69,.073,11.04,"d9d2be",.56)
    for side in (-1,1):
        s = c+28.63*side
        north.box(s,1.45,4.73,.67,6.51,trim,.29)
        north.panel(s,1.46,3.27,5.84,bronze,.66)
        north.panel(s,1.46,2.73,4.08,panes,.72)
        north.box(s,1.46,.21,.23,4.14,bronze,.76)
        steps(north,s,1.45,6.47,3.57,1.6,"d0cab9",out=5.37,rails=.38)
        m.light(*north.xy(s,2.52),3.12,6.31,"ffc77c")
    m.box(-4.15,5.19,13.71,40.03,14.23,1.16,marble)
    hip(m,-4.15,5.19,14.87,40.41,14.51,2.09,standing_seam("729089"))
    for j in range(5):
        m.box(-21.13+j*8.37,-8.36,13.72,6.4,5.16,.57,metal("978f80"),top=glass("8da7ae"))
    mechanical(m,23.83,-3.41,13.71,11.87,18.53,2.67,"abb1a8")
