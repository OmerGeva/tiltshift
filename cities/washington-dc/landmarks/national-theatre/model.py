"""The National Theatre and its projecting marquee."""
from art import rectangle, brick, metal, ashlar, lit, warm, glass
from architecture import bays, marquee, mechanical
from details import sash

PLACE = dict(
    name='National Theatre',
    at=[-77.03042672, 38.89644696],
    angle=-3.19,
    group='theater',
    order=87,
    detail=62,
    replace=[[-0.94, 2.92, 4, 4]],
    view=[-0.18, 0.03, 13.1, 18.754, 54, -15.81],
)


limestone = ashlar("e7d7bb")
trim = "f3e8ce"
house = brick("95614d")
leaf = metal("574d42")
slate = "969895"
windows = warm("52575a")


def build(m):
    # The auditorium steps out to a taller brick stage house at the alley.
    m.prism([(-19.61,-7.91),(15.87,-7.91),(16.56,9.51),(-19.61,9.51)],
            -3.31,21.6,house,slate)
    stage = [(-19.73,8.37),(19.36,8.37),(19.21,27.56),(-19.73,26.92)]
    m.prism(stage,-3.31,28.02,house,slate)
    m.box(-2.41,17.41,28.02,27.8,15.61,3.16,house,top="736c68")
    for w in m.walls(stage):
        w.box(w.length/2,27.53,w.length+.38,.48,.63,"b99073",.13)
        if m.detail:
            w.row(round(w.length/4.22),24.39,1.32,1.46,"493f3d",.33)
    mechanical(m,1.66,1.24,21.61,13.53,6.21,2.77,"867f7b",vents=3)
    for x in (-13.13,12.63):
        m.box(x,1.04,21.61,2.46,11.73,.62,leaf,top=glass("8699a4"))
    face = rectangle(-2.94,-14.65,33.53,12.84)
    bays(m,face,3.14,20.43,limestone,trim,windows,bay=3.32,floors=4,
         sides=[1,2,3],cap=slate)
    front = m.walls(face)[0]
    c = 15.31
    for k in range(9):
        u = 1.92+3.68*k
        for z in (4.19,8.22,12.31,16.23):
            sash(front,u,z,1.78,2.64,windows,trim,arched=False)
        front.panel(u,-1.17,2.36,3.81,windows,.13)
        if m.detail:
            front.box(u-1.59,-1.76,.58,.76,4.93,limestone,.2)
    for z,d,h in [(2.88,.79,.38),(14.98,.41,.42),(19.52,1.02,.61),(20.27,1.71,.43)]:
        front.box(16.77,z,33.94,d,h,trim,.27*d)
    if m.detail:
        for j in range(33):
            front.box(.74+j,19.19,.42,.76,.49,limestone,.41)
    marquee(front,c,3.03,9.08,6.71,1.45,leaf,lit("ffcca0"),bulbs=17)
    front.panel(c,3.33,8.46,.89,"e3cba6",6.75)
    for u in (c-3.67,c+3.67):
        m.beam(front.pt(u,4.51,6.22),front.pt(u,7.97,.27),.064,leaf)
        m.light(*front.xy(u,4.88),6.23,9.11,"f5c28c")
