"""Frederick Douglass’s home at Cedar Hill."""
from art import rectangle, standing_seam, warm, washed, brick
from architecture import steps
from details import hip, sash, shrub

PLACE = dict(
    name='Frederick Douglass National Historic Site · Cedar Hill',
    at=[-76.98518985, 38.86335483],
    angle=-11.7,
    group='landmark',
    order=59,
    detail=62,
    replace=[[-0.39, 1.76, 4, 4]],
    view=[0.27, 1.7, 4.33, 20.234, 60, 170.7],
)


tan = "e5cc9e"
white = washed("fff1d9")
roof = standing_seam("994e3a")
shutter = "32443d"
pane = warm("3d484e")


def rooms(m,x,y,w,d,h,rise):
    plan = rectangle(x,y,w,d)
    m.prism(plan,-1.63,h,tan)
    hip(m,x,y,h,w+.46,d+.47,rise,roof,ridge=max(w,d)-1.54)
    for i,wall in enumerate(m.walls(plan)):
        wall.box(wall.length/2,h-.28,wall.length+.37,.42,.36,white,.12)
        count = round(wall.length/2.85)
        if i==2 and w>10:
            count = 5
        for j in range(count):
            u = wall.length*(j+.5)/count
            for k in range(2):
                z = 1.62+k*3.03
                if i==2 and w>10 and j==2 and not k:
                    wall.box(u,1.04,1.74,.21,2.77,white)
                    wall.panel(u,1.06,1.32,2.31,"513e2d",.14)
                else:
                    sash(wall,u,z,1,1.83,pane,white,arched=False)
                    for sign in (-1,1):
                        wall.box(u+sign*.88,z+.06,.44,.14,1.82,shutter,.02)
    return m.walls(plan)[2]


def build(m):
    north = rooms(m,.28,3.36,12.81,12.27,7.21,2.51)
    rooms(m,-2.27,-6.61,7.87,8.76,6.75,1.98)
    m.box(.27,10.97,-1.43,13.15,3.01,2.47,"af8765",top=white)
    m.box(.27,11.11,4.04,13.61,3.47,.24,white)
    hip(m,.27,11.11,4.28,13.63,3.49,.67,roof)
    for s in (.37,2.91,5.23,7.58,9.91,12.44):
        x,y = north.xy(s,2.71)
        m.box(x,y,1.04,.26,.26,3,"f1e5c8")
        if m.detail:
            m.box(x,y,3.73,.47,.47,.31,white)
            for sign in (-1,1):
                m.beam((x,y,3.42),(x+sign*.53,y,4.05),.073,white,5)
    for side in (-1,1):
        cx = .28+side*3.83
        m.box(cx,12.28,1.92,5.25,.16,.126,white)
        if m.detail:
            for j in range(19):
                m.box(cx+(j-9)*.27,12.28,1.04,.062,.08,.88,"eadfcb")
        for y in (2.71,6.04):
            m.box(cx,y,7.39,1.12,.79,2.69,brick("955340"))
            m.box(cx,y,10.08,1.27,.91,.24,"a75d41")
        for x in (3.03,4.49,5.67):
            shrub(m,.23+x*side,13.61,-.03,.75)
    steps(north,6.41,1.04,2.45,2.23,1.4,white,out=3,rails=.18)
    m.light(.28,10.89,2.36,4.18,"ffcd83")
