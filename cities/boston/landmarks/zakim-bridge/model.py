"""Zakim Bridge. Two fans over the river, a single plane over each approach.
Pylon and deck elevations were checked against Bos3D's BOS-2E9SM-83L3W-UVT08.
"""
from art import rectangle,lit,metal,floodlit,glow
from bridges import Deck,stay

PLACE=dict(name="Zakim Bridge",group="bridge",order=6,at=[-71.06316380,42.36876561],
           angle=41.205,view=[0,2,31,16.92,62,12],detail=125,
           replace=[[-7,113,20,21],[-7,-109,20,21]],clear=[[-2,0,62,420]],
           overpassCut=[[-2,-9,64.3,392]])
CONCRETE="f1eee4"
SHAFT=floodlit("82bcff")
SILVER=metal("b3c9da")
CABLE=floodlit("90d1ff")
STEEL="44596c"
SKIN="a7b6bc"
DECK="697684"
EDGE=glow("94ccff")


def surface(y):
    # Measured grade along the I-93 lane groups. The tunnel entrance south
    # of the river sits much lower than the Charlestown interchange.
    if y<-164:return 7.68+(y+164)*.114
    if y<=69:return 15.40+y*.0471
    if y<=132:return 18.65+(y-69)*.022
    return 20.036+(y-132)*.012


def obelisk(m,d,sign):
    y=2+sign*111.41
    x=-7.21
    ground=surface(y)
    for side in (-1,1):
        foot=x+side*22.78
        bottom=rectangle(foot,y,5.77,6.21)
        knee=rectangle(foot,y,4.77,5.47)
        neck=rectangle(x+.95*side,y,3.34,4.21)
        m.prism(bottom,.12,ground+.33,SKIN,roof=knee)
        m.sides(knee,ground+.33,neck,55,SHAFT)
        for dy in (-1,1):
            m.beam((foot,y+dy*2.78,ground),(x+.95*side,y+dy*2.16,54.91),.116,"6f8299",5)
            m.light(foot,y+dy*3.65,ground+2.15,18,"469eff")
        m.light(foot-side*8.8,y,ground+17,16,"4a9dff")
    m.box(x,y,ground-3.2,48,4.9,3.27,SKIN)
    m.prism(rectangle(x,y,4.9,4.39),53.86,84.44,CONCRETE,roof=rectangle(x,y,2.94,3.63))
    m.prism(rectangle(x,y,2.98,3.67),84.41,86.87,SILVER,roof=rectangle(x,y,.043,.043))
    m.column(x,y,86.8,.19,.48,lit("ff6348"),5)
    m.light(x,y,86.88,8,"ff524e",True)
    for side in (-1,1):
        m.light(x+side*3,y,59,18,"4795ff")
        m.light(x+side*1.73,y,79,12,"7eb8ff")
        m.beam((x+side*2.53,y,54.34),(x+side*1.48,y,84.4),.102,"8799a5",4)
    n=15 if m.detail else 9
    for j in range(n):
        t=j/(n-1)
        h=50.41+t*20.38
        for side in (-1,1):
            a=(x+side*(1.51+2.63*max(0,1-t*4)),y-1.57*sign,h)
            b=d.point(x+side*20.28,y-sign*(21.12+87.55*t),.44)
            stay(m,a,b,.178 if m.detail else .27,CABLE,STEEL)
            if m.detail and j%2==0:m.light(*b,5.7,"97c8ff")
        a=(x,y+sign*1.7,h)
        b=d.point(x,y+sign*(21+64*t),1.48+max(0,t-.79)*10)
        stay(m,a,b,.237 if m.detail else .31,SHAFT,STEEL)
    m.box(x,y+sign*81,surface(y+sign*81),1.42,15.33,3.81,SKIN)


def build(m):
    d=Deck(m,surface)
    steps=[-206,-190,-164,-144,-111.54,-72,-32,2,36,69,115.54,132,161,188,193]
    for a,b in zip(steps,steps[1:]):
        d.slab(.05,a,b,55.6,0,1.56,SKIN,DECK)
        d.slab(-7.1,a,b,40.82,-1.56,1.54,STEEL)
        for x in (-27.56,-7.2,12.84,27.53):
            d.slab(x,a,b,.62,1.12,1.25,CONCRETE)
        for x in (-27.93,28.04):
            d.slab(x,a,b,.16,.84,.21,EDGE)
        if m.detail:
            d.highway(-17.21,a,b,16.97,4)
            d.highway(2.81,a,b,16.92,4)
            d.highway(20.1,a,b,9.28,2)
    for sign in (-1,1):
        obelisk(m,d,sign)
        for y in (162,):
            for x in (-23,6,21):
                m.box(x,sign*y,0,3.76,4.42,surface(sign*y)-1,SKIN)
    if m.detail:
        for j in range(-5,5):
            for x,side in ((-27.36,1),(27.43,-1)):
                d.arch_light(x,j*39+2,7.55,2.14,side)
        for j in range(-13,14):
            m.box(.07,j*8,surface(j*8)-2.03,54.87,.65,1.03,STEEL)
        for sign in (-1,1):
            y=sign*72+2
            m.column(-7.26,y,surface(y),.27,7.8,STEEL,7)
            m.box(-7.28+sign*7,y,surface(y)+7.34,15.98,.42,.43,STEEL)
            m.box(-7.28+sign*8,y,surface(y)+6.18,9.4,.2,3.28,"397e71")
            for s in (-1,1):
                m.box(-7.28+sign*(8+s*2.25),y-sign*.15,surface(y)+7.83,3.55,.13,.23,"ebefe4")
