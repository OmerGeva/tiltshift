"""A pearl grid above the diagonal approach to the Williamsburg Bridge."""
from art import rectangle, metal, glass, ceramic, curtain, water, pavers, warm, washed

PLACE = dict(name="One Domino Square", at=[-73.96796855,40.71308245], angle=-18.85,
             group="building", order=17, anchor=[14.8,-13,168],
             view=[-2,0,81,17.24,56,102], detail=86,
             replace=[[0,0,27,26]])
PEARL = ("eee6d6","f7f1e5","ebeff2","e6e0dc","d7e5eb")
FRAME = metal("c8c1b5")
MICA = ceramic("ddd7c9")
TILE = "f6f5ef"
MARINE = glass("386777")
DARK = metal("49565b")


def tower(m, x, y, width, depth, height, n):
    # A regular stone lattice wraps one continuous dark window reveal.
    plinth = 23.2
    ledge = height-12.2
    panel = (ledge-plinth)/n
    ring = rectangle(x,y,width,depth)
    m.prism(ring,plinth,ledge,glass("658392"),"dbd3c3")
    for side,w in enumerate(m.walls(ring)):
        count = round(w.length/1.84)
        pitch = w.length/count
        for i in range(count+1):
            tint = PEARL[(5*side+i*37+i//3)%len(PEARL)]
            if m.detail:
                w.box(i*pitch,plinth,.59,.57,ledge-plinth,tint,.175)
            else:
                w.panel(i*pitch,plinth,.55,ledge-plinth,tint,.21)
        # Convey porcelain seams and warm individual rooms without glazing
        # geometry on every floor of the distant model.
        for j in range(n+1):
            z = min(plinth+panel*j,ledge-.44)
            w.panel(w.length/2,z,w.length,.47,TILE,.31)
            if j < n:
                for i in range(count):
                    if (i*73+j*41+j*i*13+side*47)%23<4:
                        w.panel((i+.5)*pitch,z+.47,pitch-.51,panel-.5,warm("587989"),.077)
        w.box(w.length/2,ledge-.32,w.length+.63,.6,.44,TILE,.23)
    # A single penthouse storey sits below the open equipment screen.
    m.box(x,y,ledge,width-2.04,depth-2.34,3.62,MARINE,top=TILE,bottom=False)
    m.box(x,y,ledge+3.62,width-2.7,depth-3.1,1.31,DARK,bottom=False)
    m.box(x,y,ledge+4.93,width-3.87,depth-5.73,7.27,MICA,top="c9c8bd",bottom=False)
    if m.detail:
        for w in m.walls(rectangle(x,y,width-2.04,depth-2.34)):
            for i in range(round(w.length/1.8)):
                w.box(i*1.8,ledge,.21,.16,3.64,TILE,.07)
        for w in m.walls(rectangle(x,y,width-3.87,depth-5.73)):
            for i in range(5):
                w.panel(.5*w.length,height-2.43+i*.28,.7*w.length,.127,DARK)
        for sy in (-1,1):
            m.column(x,y+sy*3.8,height,.152,.3,washed("ea6552"),7)


def build(m):
    outline = [(-30.1,6.7),(6,-26.42),(25.35,-26.42),(25.35,28),(-30.1,28)]
    m.prism(outline,-3,20.36,glass("648392"),pavers("d3cbbb"))
    for wall in m.walls(outline):
        count = round(wall.length/3.69)
        step = wall.length/count
        for i in range(count):
            wall.box((i+.5)*step,0,.7,.55,20.49,FRAME,.25)
        for z in (4.58,7.6,10.6,13.6,16.6,19.63):
            wall.box(wall.length/2,z,wall.length,.58,.86,"cecdc8",.085)
    m.box(14.72,-13.19,20.35,20.15,25.83,2.85,MARINE,bottom=False)
    m.box(-15.34,17.94,20.35,28.04,19.98,2.85,MARINE,bottom=False)
    tower(m,14.72,-13.19,19.05,24.92,167.64,46)
    tower(m,-15.34,17.94,27.18,19.27,137.16,30)
    m.box(11.29,14.95,20.36,26,24.05,2.3,"abab9e",top=pavers("e4d7c2"))
    m.box(-6.2,-3,20.37,6.3,13.9,.21,"e6e2d9",top=water("49bec8"),angle=-.736)
    if m.detail:
        for i in range(6):
            m.tree(3.6+i*3,24.88,22.65,3.7+i%2,"oak")
            m.tree(21.75,5.83+i*3.6,22.65,4.5-i%3*.5,"maple")
            m.box(-13+i*1.6,2.4+i*.1,20.42,1.02,2.15,.36,"fff7e0")
        for a,b in ((-31,8),(-31,24),(-14,30),(16,29),(26,-14)):
            m.light(a,b,4.4,11,"ffba6e")
