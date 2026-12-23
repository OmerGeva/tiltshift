"""The Zoo’s Elephant Community Center and yard."""
from art import rectangle, brick, warm, standing_seam, glass, water, clay, metal
from architecture import bays, arcade
from details import hip

PLACE = dict(
    name='Smithsonian’s National Zoo · Elephant Community Center',
    at=[-77.05130237, 38.93112857],
    angle=-16.27,
    group='park',
    order=50,
    detail=62,
    replace=[[-3.34, 0.88, 4, 4]],
    clear=[[4, -25, 50, 21]],
    view=[1.64, -8.66, 4.58, 18.454, 52, 34.27],
)


brickwork = brick("a3765a")
concrete = "d8c6a6"
roof = standing_seam("8b9284")
window = warm("415158")


def elephant(m,x,y,size,facing=1):
    skin,edge = "807a79","95847e"
    u = facing*size
    m.ellipsoid(x,y,1.88*size,1.83*size,.89*size,1.22*size,skin,10,6)
    X = x+u*1.66
    m.ellipsoid(X,y,2.25*size,.8*size,.78*size,.9*size,skin,9,6)
    for sign in (-1,1):
        v = y+sign*.55*size
        for a in (-1.17,1.11):
            m.column(x+u*a,v,.05,.31*size,1.8*size,skin,7,.41*size)
        m.ellipsoid(x+u*1.44,y+sign*.71*size,2.16*size,.61*size,.24*size,.73*size,edge,7,5)
        m.ellipsoid(x+u*2.12,v,2.31*size,.084*size,.081*size,.09*size,"2e292a",6,4)
    chain = [(2.09,2.39,.32),(2.35,1.84,.28),(2.44,1.1,.21),(2.66,.54,.15),(3.05,.61,.12)]
    for (a,z,r),(b,t,s) in zip(chain,chain[1:]):
        m.beam((x+u*a,y,z*size),(x+u*b,y,t*size),r*size,skin,7,s*size)
    m.beam((x-u*1.65,y,2.07*size),(x-u*1.91,y,.71*size),.063*size,skin,5)


def build(m):
    arcade(m,rectangle(-3.6,.57,80.16,30.92),7.18,brickwork,window,bay=7.62,
           depth=.75,margin=.38,base=-3,sill=1.06,cap=roof)
    # Clerestory carried on steel above the original brick elephant hall.
    bays(m,(-5.28,1.12,68.2,13.01),7.18,9.87,brickwork,concrete,window,
         base=7.18,floors=1,bay=2.47,width=.76,cap=roof)
    hip(m,-5.28,1.12,9.87,68.62,13.31,1.03,roof)
    for x,y,w,d,h in [(-34.5,.22,17.2,46.86,8.15),(36,1.17,22.74,22.94,7.96)]:
        bays(m,(x,y,w,d),1.44,h,brickwork,concrete,window,bay=4.32,cap=roof)
        hip(m,x,y,h,w+.24,d+.21,2.25,roof)
    for k in range(-3,4):
        m.box(-2+k*7.52,10.63,7.18,4.18,2.04,.54,concrete,top=glass("95b8bd"))
    # Illustrative habitat. Fence rails track the hillside.
    with m.drape():
        plan = [(-25,-14),(-24,-28),(-14,-38),(4,-41),(25,-36),(33,-27),(34,-14)]
        m.cap(plan,.15,clay("ceaf7d"))
        for h in (.83,1.88,2.96):
            m.rail([(*p,h) for p in plan],.105,metal("5c5752"))
        for x,y in plan:
            m.column(x,y,-.1,.28,3.31,"6c6153",7)
        pond = [(-21,-25),(-18,-32),(-12,-35),(-8,-30),(-10,-24),(-15,-22)]
        m.prism(pond,.13,.38,"a59684",water("59aea9"))
        for x,y in rectangle(20,-26,13.52,10.13):
            m.column(x,y,.1,.25,5.72,"76614a",7)
        hip(m,20,-26,5.82,14.41,11.33,2.16,"dfc384")
        m.light(20,-26,4.72,11.42,"ffc16f")
        if m.detail:
            elephant(m,1,-29,1.13,-1)
            elephant(m,6,-32,.72,-1)
            elephant(m,-4,-22,1.04)
