"""National Archives rotunda and double-sided temple front."""
from art import rectangle, ashlar, metal, washed, warm, glass
from architecture import bays, pillar, portico
from details import hip, flag

PLACE = dict(
    name='National Archives Building',
    at=[-77.02294217, 38.89282179],
    angle=0,
    group='civic',
    order=27,
    detail=62,
    replace=[[-0.01, 1.29, 4, 4]],
    view=[0.0, 0.81, 20.87, 17.895, 53, -35],
)


stone = washed("e9decb")
trim = "fff1d8"
glazing = ["4c5151",warm("4f5655"),"333e46"]
roof = metal("a9aaa2")


def build(m):
    # Deep repository mass behind a tall colonnade on the raised base.
    bays(m,(0,2.2,109.3,44),-1.2,8.79,ashlar("cfc1ab"),trim,glazing,
         floors=2,bay=5,arch=True,base=-5.8,cap=trim)
    m.box(0,2.17,-5,101,64.11,13.82,"cbbda7",top="c0b9ab")
    m.box(0,2.15,8.83,96,51.63,18.49,ashlar("dfceb6"))
    m.box(0,2.15,27.32,108.31,64.12,3.97,stone)
    m.box(0,2.15,31.29,109.9,65.76,1.07,trim,top="c3b7a5")
    for i,w in enumerate(m.walls(rectangle(0,2.15,103.22,60.38))):
        n = 18 if i%2==0 else 10
        for j in range(n):
            if i%2==0 and abs(j-n/2)<3.5:
                continue
            s = j*w.length/n
            pillar(m,*w.xy(s),8.82,18.5,.96,stone,trim)
        w.box(w.length/2,28.79,w.length+.34,1.78,.41,trim,.51)
    for side in (0,2):
        w = m.walls(rectangle(0,2.15,96,51.63))[side]
        portico(w,48,8.84,36.2,16.1 if not side else 13.43,18.51,8,stone,trim,
                radius=1.01,base=-5.1,rise=6.28,run=19,drop=10.86,double=True,roof=roof)
        for j in (-1,0,1):
            w.panel(48+6*j,8.91,4.64,12.66,warm("584a3a"),.16)
        for t in (-12,12):
            m.light(*w.xy(48+t,14),9.7,14,"ffdc9b")
    m.box(0,2,32.36,81.16,42,8.77,ashlar("e9dcc6"))
    m.box(0,2,41.13,82,43,.87,trim,top="afa99d")
    hip(m,0,2,42,81,42,3.22,roof,ridge=68)
    m.box(0,2,45.22,64,12,.87,"aca99f",top=glass("82989c"))
    if m.detail:
        for x in range(-30,31,3):
            m.box(x,2,46.1,.15,12,.22,trim)
        for w in m.walls(rectangle(0,2,81.16,42)):
            for j in range(int(w.length/4)):
                w.panel(2.31+4*j,34.24,1.57,4.71,"927e6e")
                w.panel(2.31+4*j,34.49,1.23,4.21,"dccbb2",.11)
    for x in (-40,40):
        flag(m,x,-18,32.36,17.16,1.03)
