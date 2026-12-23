"""Phillips House and the gallery additions."""
from art import rectangle, brick, warm, ashlar, washed, glass, metal
from architecture import bays, steps, mechanical
from details import shrub

PLACE = dict(
    name='The Phillips Collection',
    at=[-77.04701478, 38.91145462],
    angle=0,
    group='museum',
    order=37,
    detail=62,
    replace=[[1.94, -5.63, 4, 4]],
    view=[1.72, -0.41, 8.13, 19.083, 50, -65],
)


sand = washed("e1be99")
brickwork = brick("974c39")
pane = [warm("475464"),"3e4650","354451","48535b"]


def build(m):
    # Historic corner house and the lower, recessed gallery link.
    house = rectangle(14.49,6.72,11.92,26.62)
    bays(m,house,1.21,14.37,brickwork,sand,pane,floors=3,bay=3.7,
         piers=False,cornice=.67,arch=True,cap="87877f")
    m.box(14.49,6.72,14.37,10.7,24.12,.64,"a37053",top="a19b90")
    for x,y in ((10.8,1.81),(17.4,15.77)):
        m.box(x,y,15.01,1.78,1.35,2.54,brickwork,top=sand)
    m.column(9.1,17.37,-1.51,4.43,15.45,brickwork,8)
    m.column(9.1,17.37,13.94,4.71,.64,sand,8)
    m.column(9.1,17.37,14.58,4.63,2.11,metal("657470"),8,2.87)
    east = m.walls(house)[1]
    east.box(13.31,.14,5.41,1.21,7.22,"b76b4f",.29)
    east.arch(13.31,1.32,3.48,4.93,sand,1)
    east.arch(13.31,1.32,2.86,4.63,warm("4c3e36"),1.08)
    steps(east,13.31,1.28,5.27,2.63,1.38,"d3baa1",out=1.06,base=-2.3,rails=.42)
    m.light(*east.xy(13.31,2.4),3.14,5.38,"ffcf88")
    plan = [(-20.39,-22.6),(20.44,-22.6),(20.44,-6.46),(4.79,-6.46),
            (4.79,.77),(-1.62,.77),(-1.62,-7.46),(-13.06,-7.46),(-13.06,4.61),(-20.39,4.61)]
    bays(m,plan,.64,16.91,ashlar("ca916d"),"dfb895",pane,bay=4.48,floors=4,
         sides=[0,1,2,3,4,6,8,9],width=.33,cap="b0aaa1")
    mechanical(m,-6,-15.2,16.91,18.71,7,2.07,"a49d91",vents=3)
    m.box(12,-16,16.91,9.2,8.47,.89,sand,top=glass("83a6b2"))
    m.box(5,-2,-2,8.81,8.95,15.5,glass("618088"))
    for x in (-10.1,-4.71):
        m.tree(x,-3,.27,7.68,"Magnolia")
        if m.detail:
            shrub(m,x,-6.1,.1,1.29)
