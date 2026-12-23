"""The black steel frame and roof terrace of the MLK Library."""
from art import rectangle, metal, glass, brick, warm, pavers, curtain, turf
from architecture import facade, mechanical
from details import bench, shrub

PLACE = dict(
    name='Martin Luther King Jr. Memorial Library',
    at=[-77.02476889, 38.89869816],
    angle=0,
    group='civic',
    order=93,
    detail=62,
    replace=[[0.0, 0.0, 4, 4]],
    view=[0.0, -1.0, 11.3, 17.972, 40, -39],
)


steel = metal("27282b")
charcoal = "333335"
brickwork = brick("725041")
panes = curtain("535e64")
upper = glass("658291")
deck = pavers("c9bdac")
grass = turf("729555")


def build(m):
    # Recessed glass lobby under a rigid 2:1 steel frame.
    lobby = rectangle(0,2.94,102.62,43.66)
    facade(m,lobby,-2.08,5.93,warm("515553"),steel,bay=2.19,pier=.19,cap=charcoal)
    m.box(0,18.16,-2.21,78.69,17.41,8.07,brickwork)
    grid = rectangle(0,0,110.04,55.12)
    for j,w in enumerate(m.walls(grid)):
        n = 12 if j%2==0 else 6
        for i in range(n+1):
            s = i*w.length/n
            if i<n:
                w.box(s,-1.44,.69,.77,23.89,steel,-.32)
            if m.detail and i<n:
                w.box(s,-1.44,.24,.79,7.11,charcoal,-.35)
            if j==0 and i<n and i%2:
                m.light(*w.xy(s,-3.92),4.33,9.57,"ffcc93")
    facade(m,grid,5.93,22.66,panes,steel,bay=1.83,pier=.16,cap=deck)
    for w in m.walls(grid):
        c = w.length/2
        for k in range(4):
            w.box(c,5.36+5.41*k,w.length+.42,.47,1.31,charcoal,.075)
        if m.detail:
            for k in range(1,round(w.length/1.83)):
                w.box(w.length*k/round(w.length/1.83),5.63,.15,.32,17.07,steel,.22)
    for side in (-1,1):
        m.box(15.71*side,-20.41,-1.77,6.17,4.14,6.46,steel,top=charcoal)
        for k in (-1,0,1):
            m.box(15.71*side+k*1.73,-22.49,-.52,1.62,.17,4.59,warm("4c5656"))
    # Fifth-floor volume set back behind an accessible roof garden.
    roof = rectangle(-3.94,6.08,74.87,30.19)
    facade(m,roof,22.66,26.29,upper,steel,bay=2.6,pier=.16,cap="9b9e9e")
    m.box(-3.94,6.08,26.29,76.43,31.38,.46,steel,top="c4c6bd")
    mechanical(m,-27.24,11.41,26.75,22.82,7.16,1.77,"888e90",vents=4)
    for i in range(6):
        x = -39.81+15.18*i
        m.box(x,-17.54,22.66,10.68,5.98,.44,"a5957c",top=grass)
        if m.detail:
            for j in (-1,0,1):
                shrub(m,x+j*3.21,-17.54,23.06,1.21+.31*(j==0))
            bench(m,x,-21.51,22.71)
    if m.detail:
        for wall in m.walls(grid):
            wall.box(wall.length/2,22.68,wall.length,.14,1.03,glass("72898e"),-.31)
