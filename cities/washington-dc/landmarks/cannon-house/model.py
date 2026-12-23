"""The Cannon House Office Building and its Independence Avenue colonnade."""
from art import rectangle, ashlar, glass, washed, warm, metal
from architecture import bays, pillar, steps, mechanical
from details import hip, flag

PLACE = dict(
    name='Cannon House Office Building',
    at=[-77.00694866, 38.88677643],
    angle=0,
    group='civic',
    order=95,
    detail=62,
    replace=[[5.59, 6.15, 4, 4]],
    view=[0.01, 4.93, 15.55, 17.328, 53, 146],
)


marble = ashlar("e9e2d3")
granite = ashlar("c0b4a0")
belt = "e8deca"
cap = washed("f4efd9")
panes = [glass("495560"),warm("525b5e"),"575755","44525d"]
copper = metal("7a908a")


def range_wall(m,plan,outer,court):
    m.prism(plan,-3.81,8.47,granite)
    bays(m,plan,8.47,25.64,marble,belt,panes,base=8.47,sides=outer,
         floors=3,bay=4.15,cap="b4b5ac",cornice=.86)
    faces = m.walls(plan)
    for i in outer+court:
        wall = faces[i]
        s = wall.length/2
        count = max(1,round(wall.length/4.27))
        wall.box(s,8.07,wall.length+.57,.75,.47,belt,.26)
        wall.box(s,21.18,wall.length+.68,.86,.59,belt,.33)
        if i in court:
            wall.panel(s,2.47,wall.length,22.71,"d0c7b2",.068)
            for j in range(5):
                wall.row(count,3.16+4.36*j,2.6,1.94,panes[j%4],out=.11)
        else:
            for z in (1.06,4.91):
                wall.row(count,z,2.27,1.84,panes[2],out=.14)
    return faces


def build(m):
    # The western range follows New Jersey Avenue. The interior stays open.
    south = [(-36.14,-68.41),(70.14,-69.53),(70.14,-41.56),(46.06,-41.56),
             (43.11,-46.46),(-11.35,-46.46),(-15.61,-42.81),(-42.92,-42.81)]
    north = [(-66.71,42.61),(-10.94,42.61),(42.83,42.61),(46.06,39.31),
             (70.14,39.31),(71.44,63.32),(69.44,69.42),(-63.56,69.42),(-71.43,59.12)]
    range_wall(m,south,[0,1,7],[3,4,5])
    range_wall(m,rectangle(58.1,-1.125,24.08,80.87),[1],[3])
    west = range_wall(m,[(-42.92,-42.81),(-15.61,-42.81),(-31.31,13.53),(-10.94,42.61),
                         (-66.71,42.61)],[4],[1,2])[4]
    for i in range(20):
        west.box((i+.5)*west.length/20,9.03,1.38,.84,12.13,marble,.38)
    w = range_wall(m,north,[4,5,6,7,8],[1,2])[6]
    for x,y,b,d in [(2.56,55.22,122.77,20.52),(58.17,-3.19,20.12,99.1),
                    (17.73,-56.97,95.14,17.61)]:
        hip(m,x,y,25.64,b,d,3.28,copper)
    for x,y in ((-30.61,-24.17),(-43.42,17.61)):
        mechanical(m,x,y,25.64,14.61,19.31,2.44,"8e948d",vents=4)
    m.column(-44.11,47.18,25.62,12.42,2.17,marble,24)
    m.dome(-44.11,47.18,27.79,11.82,3.43,copper,24,6)
    m.dome(-44.11,47.18,30.7,4.53,1.17,glass("8aa5b0"),18,4)
    c = w.length/2
    w.box(c,-2.67,132.91,4.52,14.71,granite,2.26)
    w.box(c,11.61,133.7,4.99,.67,marble,2.47)
    w.box(c,23.11,133.69,4.99,1.84,marble,2.46)
    w.box(c,24.95,134.18,5.76,.74,cap,2.83)
    for j in range(34):
        s = c+(j-16.5)*3.86
        pillar(m,*w.xy(s,3.24),12.28,10.84,.79,marble,belt)
        w.panel(s,6.35,1.91,3.33,panes[j%4],4.56)
        w.panel(s,10.12,1.46,.75,"877c6e",4.59)
    for dx in (-53.61,0,53.61):
        for k in (-1,0,1):
            w.arch(c+dx+k*3.42,6.24,2.88,4.41,panes[1],4.67)
        steps(w,c+dx,6.24,11.42,6.33,3.94,marble,out=4.41,rails=.76,count=14)
        m.light(*w.xy(c+dx,7.56),8.16,13.52,"ffdb9a")
    flag(m,-60.57,65.56,25.72,11.14)
