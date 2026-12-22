"""99 Hudson. Twin limestone wings, a stepped glazed prow and a gold lantern."""
from art import (metal, glass, glow, warm, curtain, silvered, water,
                 pavers, leaf, circle, ashlar, lit)

PLACE = dict(name="99 Hudson", at=[-74.03480261,40.71532341], angle=-10.6,
             group="tower", order=10, anchor=[4,1,271],
             view=[-3,0,139,16.43,57,126], detail=112,
             replace=[[-27,.2,113,66],[2,36.6,20,11],[15.4,42.5,9.2,6.3]],
             clear=[[-26,1,114,66]])
STONE="e2d6bf"
PALE="fff0d9"
SLAB="d3c1a1"
STILE=metal("9babad")
ROOF="a5adb0"
DEEP=glass("365770")
PEAK=silvered("487b9c")
TRIM=metal("adc6c9")
LANTERN=glow("ffa14e")
GRANITE=ashlar("dfd5c8")

# In plan the two wings open toward the pool to the west.
WINGS=[(-21.25,-17.71),(-12.87,-25.93),(1.15,-25.33),
       (18.28,-8.13),(18.13,11.56),(1.07,28.12),
       (-13.79,27.36),(-21.56,19.67),(-9.89,7.33),
       (-6.39,7.23),(-6.09,-5.74),(-9.42,-5.94)]
TOP=[(-9.36,-14.43),(.11,-22.19),(16.98,-6.26),
     (16.63,10.26),(-1.71,24.32),(-9.38,16.12)]
TIP=[(-6.4,-11.57),(2.56,-19.4),(15.84,-6.1),(15.87,9.28),
     (1.18,21.09),(-6.4,14.23)]


def upright(m,ring,bottom,top,paint,stone=True):
    m.prism(ring,bottom,top,paint,ROOF)
    for i,w in enumerate(m.walls(ring)):
        bays=max(1,round(w.length/3.61))
        step=w.length/bays
        for j in range(bays+1):
            u=step*j
            depth = .69 if j in (0,bays) else .46
            if stone and i!=3:
                dx = depth*(1.86 if i in (2,4,9) else 1.55)
                if m.detail:
                    w.box(u,bottom,dx,.65,top-bottom,PALE if j%2 else STONE,.18)
                else:
                    w.panel(u,bottom,dx,top-bottom,STONE,.28)
            else:
                w.panel(u,bottom,.17,top-bottom,TRIM,.085)
        w.panel(w.length*.5,top-.55,w.length,.55,TRIM,.29)
        if m.detail and stone:
            # Thin floor rails are confined to the glass in each bay.
            for z in (64.26,88.63,121.14,166.57,206.26):
                w.panel(w.length*.5,z,w.length,.26,STILE,.157)
            for j in range(16):
                if (j*11+i*7)%23>4:
                    continue
                u=(.5+(i*19+j*11)%bays)*step
                w.panel(u,29.17+10.03*j,step*.58,2.27,warm("7892a3"),.094)


def garden(m):
    # Podium follows the lower returns. A clipped southwest corner and a
    # narrow passage keep it back from the adjoining streets.
    podium=[(-82.12,-11.7),(-72.12,-11.7),(-65.3,-28.71),
            (2.32,-28.18),(22.13,-10.89),(22.18,14.81),(1.74,32.26),
            (-82.71,30.31)]
    m.prism(podium,-3,25.83,GRANITE,pavers("e2d7c3"))
    for i,w in enumerate(m.walls(podium)):
        n=max(1,round(w.length/4.43))
        step=w.length/n
        w.row(n,.41,5.42,step*.81,lambda j: warm("58818a") if j%4==0 else DEEP)
        for j in range(n):
            w.panel((j+.5)*step,6.31,step*.75,17.91,glass("788889"),.082)
            if m.detail:
                w.box(j*step,0,.48,.65,25.84,STONE,.23)
                w.box(j*step,4.26,.31,.25,1.46,glow("ffdb89"),.65)
        for h in range(6,25,3):
            w.panel(w.length*.5,h,w.length,.68,PALE,.19)
    # Soft ends on the outdoor pool and three rows of tree planters.
    rim = (circle(-31.5,1.6,4.25,24,-1.571)[:13]+
           circle(-52.5,1.6,4.25,24,1.571)[:13])
    m.prism(rim,25.83,26.11,"f0ebda",water("4bc0c6"))
    for s in (-1,1):
        for i in range(6):
            x=-28.84-8.52*i
            y=21.02*s+1.16
            m.box(x,y,25.83,6.63,4.67,.79,SLAB,top=leaf("819f54"))
            m.tree(x,y,26.62,5.28+.93*(i%3),"elm" if i%2 else "oak")
            if m.detail:
                m.box(-31.27-i*3.73,1.61+s*7.64,25.84,1.33,2.58,.41,"faf0d5")
    m.box(-73.38,8.2,25.83,14.5,34.6,3.15,"aeaa94",top=leaf("7b9853"))
    if m.detail:
        m.box(-74.01,7.25,28.98,8.11,13.4,2.47,"a7abac",top=ROOF)
        for i in range(4):
            m.light(-22.72-13*i,15.41,28.78,8.96,"ffc599")
            m.light(-22.72-13*i,-12,28.78,8.96,"ffc599")
        for i in range(5):
            m.light(-19+9.4*i,30.14-4.42*max(i-2,0),5,11,"ffd598")
            m.light(-19+9.4*i,-28.92+4.42*max(i-2,0),5,11,"ffc977")


def build(m):
    garden(m)
    upright(m,WINGS,25.83,211.44,curtain("5089ab"))
    upright(m,WINGS,211.44,241.96,curtain("457ca4"),False)
    # The wings taper away. Limestone lines continue across the glazed
    # upper floors at the outside corners and around the two recesses.
    for i,w in enumerate(m.walls(WINGS)):
        if i in (2,4,9):
            continue
        for u in (.29,w.length-.29):
            w.box(u,211.44,.64,.73,30.53,STONE,.25)
        if i in (0,1,5,6):
            w.panel(w.length*.5,211.42,w.length,3.14,TRIM,.14)
    upright(m,TOP,241.96,259.52,PEAK,False)
    upright(m,TIP,259.52,270.84,glass("547b8e"),False)
    for i,w in enumerate(m.walls(TIP)):
        count=max(2,round(w.length/3.15))
        step=w.length/count
        for j in range(count):
            if i!=5 or j%2:
                w.panel(step*(j+.5),260.01,step*.62,10.13,LANTERN,.22)
        if m.detail:
            for j in range(1,4*count):
                w.panel(j*step*.25,259.67,.162,11.07,TRIM,.31)
    m.box(2.47,.89,270.84,11.31,14.59,.56,"87939b",top="697887")
    for i in (-1,1):
        m.column(2.41,1.05+i*3.46,271.4,2.16,.43,STILE,14,cap="43575f")
        m.light(8.11,1+i*13,264,14,"ffae6a")
