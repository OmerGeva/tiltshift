"""Supreme Court with a broad west stair and four light courts."""
from art import rectangle, warm, washed, metal, ashlar, glass
from architecture import bays, portico
from details import flag, hip

PLACE = dict(
    name='Supreme Court of the United States',
    at=[-77.00441042, 38.89061641],
    angle=0,
    group='civic',
    order=7,
    detail=62,
    replace=[[-0.12, 0.06, 4, 4]],
    clear=[[-57, 0, 45, 40]],
    view=[-6.6, 0.0, 11.7, 17.744, 47, 63],
)


stone = washed("f3efe5")
trim = "fbfaf4"
roof = metal("b8babc")
panes = ["364755",warm("51606c"),"35414e","384956",warm("424e59")]


def build(m):
    # Four open courts flank the courtroom and the corridors to the two ranges.
    for sign in (-1,1):
        bays(m,(0,sign*40.3,90,13.2),1.1,19.81,stone,trim,panes,floors=3,
             bay=4.25,cornice=.77,cap=roof,piers=True)
        for x,w in ((-38.68,12.64),(0,27.6),(38.68,12.64)):
            bays(m,(x,sign*24.74,w,18.12),1.1,19.75,stone,trim,panes,
                 floors=3,bay=4.22,sides=[1,3],cap=roof)
        for x in (-32,32):
            m.box(x,sign*40,19.81,14.4,6.45,1.43,"dfdccc",top="b8b8b4")
        m.box(0,sign*32,19.83,17.6,16.1,2.54,stone)
        hip(m,0,sign*32,22.37,17.6,16.1,1.37,roof)
    plan = rectangle(0,0,90,31.3)
    bays(m,plan,1,23.8,stone,trim,panes,base=-5,bay=4.1,floors=3,
         piers=True,cornice=.93,cap=roof)
    m.box(0,0,23.8,58,28,1.41,stone)
    hip(m,0,0,25.21,58,28,2.65,roof,ridge=49)
    for side in (3,1):
        w = m.walls(plan)[side]
        portico(w,w.length/2,6.02,31.25,14.75,13.43,8,stone,trim,
                rise=4.8,radius=.87,base=-4.3,run=18.4 if side==3 else 5.2,
                drop=6.18,double=True,roof=roof)
        w.box(15.65,5.97,7.1,.64,9.3,ashlar("d5cec0"),.16)
        w.panel(15.65,6.07,5.73,8.36,warm("5b4837"),.55)
        if m.detail:
            for j in range(5):
                w.panel(15.65,6.5+j*1.55,5.7,.12,"806855",.61)
            for s in (-8,8):
                for dx in (3.2,8.57):
                    m.light(*w.xy(15.65+s,dx),7.71,7,"ffdb9c")
    for y in (-29.4,29.4):
        flag(m,-64,y,.24,16,1.16)
        m.box(-64,y,-3.6,3,3,3.91,"ded8cb")
        m.light(-64,y,.87,6,"ffdebe")
    if m.detail:
        for i in (-1,1):
            for j in range(2):
                m.box(-13+26*j,i*6.2,26.9,10.6,3.8,.94,glass("758d9a"))
            for x in (-34,34):
                m.box(x,i*33.74,19.72,5,2,.65,"e7e3d6")
