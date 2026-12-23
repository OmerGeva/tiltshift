"""The West Building’s long galleries and Pantheon-like rotunda."""
from art import rectangle, circle, washed, ashlar, glass, metal, warm
from architecture import portico
from details import hip

PLACE = dict(
    name='National Gallery of Art · West Building',
    at=[-77.01990764, 38.89131508],
    angle=0.86,
    group='museum',
    order=20,
    detail=62,
    replace=[[-0.02, -0.22, 4, 4]],
    view=[0.0, 0.0, 16.91, 17.333, 50, -18.86],
)


marble = ashlar("e6d6c6")
litwall = washed("efdccd")
trim = "faedde"
roof = metal("91a3a3")
pane = ["405255",warm("42555f"),"415157"]


def build(m):
    # Two rectangular courts in the arms of the elongated H.
    for sign in (-1,1):
        x = sign*77.49
        for dx in (-16.25,16.25):
            m.box(x+dx,0,-4.1,11.53,93.53,22.88,marble,top="bdb6af")
        for y in (-36.43,36.43):
            m.box(x,y,-5,43.49,21,23.93,marble,top="c8c2b5")
            m.box(x,y,18.93,42.79,20.4,.92,trim,top="bcb4a9")
            hip(m,x,y,19.85,36.43,16.47,2.51,roof)
        m.box(x,0,-3,22.14,52.42,15.1,"e3d7c7",top=glass("839e9f"))
        for j in range(6):
            m.box(x,-20.5+8.2*j,12.1,21.54,.32,1.67,trim)
        for center,w in [(sign*35.31,41.27),(sign*109.5,21.42)]:
            m.box(center,0,-4,w,52.11,22.85,marble,top="c5b8ac")
            m.box(center,0,18.85,w+.63,53.06,.89,trim,top="bdb6ae")
            for y in (-12.52,12.52):
                m.box(center,y,19.74,w-5,17.92,.81,"beb7b1",top=glass("89a2a5"))
                if m.detail:
                    for j in range(7):
                        m.box(center,y+(j-3)*2.64,20.55,w-5,.17,.16,trim)
        for b,y,w,d in ((x,0,44.2,93.9),(sign*35.3,0,41.2,52.12),(sign*109.6,0,21.33,52.2)):
            for i,v in enumerate(m.walls(rectangle(b,y,w,d))):
                if i in (1,3) and w<30 and (i==1)==(sign<0):
                    continue
                v.box(v.length/2,17.36,v.length+.24,.54,.6,trim,.19)
                v.box(v.length/2,3.67,v.length+.14,.42,.44,"cfbca8",.16)
                if m.detail:
                    for j in range(round(v.length/5.3)):
                        s = (j+.5)*v.length/round(v.length/5.3)
                        v.panel(s,1.04,2.3,1.66,pane[j%3],.32)
    m.box(0,0,-4,38,53,26.62,marble,top="c8bcb0")
    for side in (0,2):
        w = m.walls(rectangle(0,0,38,53))[side]
        portico(w,19,5.4,35,12.71,13.79,8,litwall,trim,rise=4.8,roof=roof,
                run=13.2,drop=5.39 if side==0 else 6.4,double=True,base=-4.21)
        w.arch(19,5.56,7.23,12.5,warm("554334"),.12,8)
        m.light(*w.xy(19,8),8,13,"ffe3b9")
    m.column(0,0,22.62,20.24,4.7,litwall,40)
    m.column(0,0,27.32,20.92,.75,trim,40)
    m.dome(0,0,28.07,20.31,11.9,metal("739c92"),40 if m.detail else 20,8 if m.detail else 4)
    m.column(0,0,39.69,4,.57,"bdc5b8",20,cap=glass("90a6a3"))
    if m.detail:
        for x,y in circle(0,0,20.18,36):
            m.column(x,y,22.61,.47,4.73,"d9c7b6",6)
