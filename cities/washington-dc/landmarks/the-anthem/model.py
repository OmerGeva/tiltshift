"""The Anthem’s waterfront lobby and residential wings."""
from art import rectangle, brick, glass, curtain, metal, warm, water, lit, pavers
from architecture import facade, marquee, mechanical

PLACE = dict(
    name='The Anthem',
    at=[-77.02596024, 38.88037473],
    angle=44.03,
    group='theater',
    order=82,
    detail=62,
    replace=[[3.83, -7.12, 4, 4]],
    view=[-2.32, 0.02, 19.53, 17.994, 54, 19.97],
)


red = brick("995b45")
dark = metal("444447")
band = "dbbba0"
glazing = curtain("526775")
roof = "a9a7a3"


def build(m):
    # Concert hall under the residential development. The lobby projects west.
    podium = [(-36,-48),(-26,-57),(44,-57),(44,21),(32,57),(-37,30)]
    facade(m,podium,-3.61,23.38,red,dark,bay=7.52,pier=.57,cap=roof)
    for w in m.walls(podium):
        c = w.length/2
        w.box(c,5.73,w.length+.41,.56,.84,band,.22)
        w.row(max(1,round(w.length/4.78)),-.29,5.84,3.86,warm("474749"),out=.32)
        if w.length>27:
            for z in (8.14,14.23,20.31):
                w.row(round(w.length/7.47),z,1.79,4.97,"43464a",out=.15)
    for x,y,w,d,h in [(29.63,-17.94,27.63,76.23,43.4),(-19.76,-3.77,28.15,61.58,38.83),
                      (-6.06,-45.07,41.14,22.14,39.09)]:
        plan = rectangle(x,y,w,d)
        facade(m,plan,23.39,h,glazing,band,bay=3.66,pier=.52,floors=6,rail="ac8369",
               belt=.87,cap=roof,crown=dark)
        for wall in m.walls(plan):
            if wall.length>32 and m.detail:
                for j in range(1,6):
                    wall.box(wall.length/2,23.38+j*(h-23.38)/6,wall.length,1.31,.38,band,.57)
        mechanical(m,x,y,h,w*.49,d*.56,2.71,"89898b",vents=3)
    m.box(5.67,-4.17,23.38,19.19,43.41,.44,pavers("cfb59e"))
    m.box(6.05,-2.55,23.82,11.47,31.24,.28,"d9d2c1",top=water("61b8ce"))
    m.box(-39.84,-27.91,-2.61,10.31,14.68,19.61,glazing,top=dark)
    entrance = m.walls(rectangle(-39.84,-27.91,10.31,14.68))[3]
    for j in range(4):
        entrance.box(1.39+3.96*j,-1.57,.28,.46,18.84,dark,.15)
    marquee(entrance,7.34,5.58,15.54,4.23,2.74,dark,lit("ffd484"),bulbs=16)
    entrance.box(7.34,8.32,15.42,4.29,.37,dark,2.11)
    entrance.panel(7.34,8.69,15.37,1.32,glass("708d9d"),4.24)
    m.light(-47.36,-27.89,2.63,10.57,"ff9959")
