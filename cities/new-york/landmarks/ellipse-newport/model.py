"""Ellipse at Newport. An oval tower with a recessed stack at each end."""
from math import sin, cos, tau
from art import curved_glass, glass, metal, warm, washed, pavers, water

PLACE = dict(name="Ellipse at Newport", at=[-74.0301017,40.73089463], angle=-13.30,
             group="tower", order=16, anchor=[0,0,141],
             view=[-4,0,66,17.33,59,-48], detail=93,
             replace=[[-18,-9,100,51]],clear=[[-20,-9,91,50]])

PEARL = "ebebe3"
METAL = metal("b3c4ca")
SEA = curved_glass("417898")
CURRENT = curved_glass("345c7c")
RAIL = glass("58748b")
DARK = glass("2a465a")
LIGHT = warm("5786a1")
GRATE = metal("6790a5")


def oval(t, r=1):
    # The long axis shears slightly toward the northeast.
    x,y = 27.14*cos(t)*r,13.71*sin(t)*r
    return x,y+.078*x


def tower(m):
    n = 56 if m.detail else 32
    theta = [i*tau/n for i in range(n)]
    ring = [oval(t) for t in theta]
    inside = [oval(t,.925) for t in theta]
    m.prism(inside,-.94,131.17,DARK,cap=False)
    m.cap(ring,131.17,pavers("d8d8d4"))
    for i,w in enumerate(m.walls(ring)):
        a,b = theta[i],theta[(i+1)%n]
        t = (i+.5)*tau/n
        pitch = 3.14
        if m.detail:
            w.box(0,-.4,.115,.19,5.88,METAL)
            w.panel(w.length/2,.13,w.length,5.33,LIGHT if i%7 in (1,2) else DARK)
        for j in range(40):
            z = 5.54+j*pitch
            # The edge of each stack of recessed loggias drifts along the plan.
            recess = abs(sin(t+.102*sin(j*.187)))<.32
            wave = abs(cos(t)-.36*sin(j*.121+sin(t)))
            skin = CURRENT if wave<.32 else SEA
            if (int(t*7)*51+j*41+j*int(t*5)*13)%79<15:
                skin = LIGHT
            if recess:
                # The sill bridges the inset, leaving actual shadow behind the rail.
                m.quad((*inside[i],z),(*ring[i],z),(*ring[(i+1)%n],z),
                       (*inside[(i+1)%n],z),PEARL)
                w.panel(w.length/2,z+.26,w.length,.91,RAIL,.032)
                if m.detail:
                    w.panel(w.length/2,z+1.14,w.length,.12,METAL,.067)
                    w.panel(.075,z+.26,.126,.9,METAL,.083)
                    # Jamb panels close both ends of the stepped recess.
                    for s,other in ((a,t-tau/n),(b,t+tau/n)):
                        if abs(sin(other+.102*sin(j*.187)))>=.32:
                            m.quad((*oval(s),z),(*oval(s,.925),z),
                                   (*oval(s,.925),z+pitch),(*oval(s),z+pitch),DARK)
            else:
                w.panel(w.length/2,z+.23,w.length,pitch-.23,skin,0)
                if m.detail:
                    w.panel(.042,z+.3,.078,pitch-.31,METAL,.085)
                    if w.length>2.5:
                        w.panel(w.length/2,z+.3,.059,pitch-.31,METAL,.082)
            w.panel(w.length/2,z,w.length,.29,PEARL,.054)
        w.panel(w.length/2,130.78,w.length,.39,PEARL,.063)
    m.sides(ring,131.17,ring,131.43,PEARL)
    hood = [oval(t,.63) for t in theta]
    m.prism(hood,131.17,133.67,METAL,"bfc7ca")
    m.box(3,0,133.67,11.71,7.67,.68,GRATE,top="b8c4c3",bottom=False)
    if m.detail:
        for i in range(4):
            m.column(-11.2+i*1.98,1.54,133.67,.82,.47,"a2afb6",10,cap="505a61")
    for x in (-13,13):
        m.column(x,.078*x,133.67,.16,.41,washed("ff7751"),6)


def terrace(m):
    # The irregular apron wraps the southwest quadrant of the glass tower.
    ring = [(-63.1,-32.9),(-2.6,-26.5),(3.13,-24.47),(1.82,-13.6),
            (-9.13,-13.68),(-19.4,-10),(-24.48,-6.62),(-26.91,-.46),
            (-26.63,4.36),(-29.36,4.35),(-29.4,10.02),(-68.1,5.23)]
    m.prism(ring,-1.12,19.71,GRATE,cap=pavers("c5c5b7"))
    m.edge(ring,19.73,.139,METAL,4)
    for w in m.walls(ring):
        w.panel(w.length/2,.69,w.length,3.57,DARK,.064)
        n = max(1,round(w.length/3.44))
        for i in range(n):
            w.panel(w.length*i/n,0,.14,19.72,METAL,.136)
        for j in range(5):
            w.panel(w.length/2,4.5+3.06*j,w.length,.12,METAL,.093)
    # Two pools beside the pergola on the western edge.
    for x,y,width,depth in ((-44.4,-5.38,20.52,6.63),(-43.7,-16.58,6.35,4.64)):
        m.box(x,y,19.71,width+.76,depth+.76,.26,PEARL,angle=.11,top=PEARL,bottom=False)
        m.box(x,y,19.97,width,depth,.07,PEARL,angle=.11,top=water("47bbce"),bottom=False)
    for k in range(6):
        x,y = -63.02+k*.59,2.27-k*5.28
        m.box(x,y,19.71,.179,.19,3.15,"846f56",angle=.11)
        m.box(x+4.7,y+.51,19.71,.179,.19,3.15,"846f56",angle=.11)
    m.box(-59.23,-10.59,22.86,6.08,28.31,.24,"9a7448",angle=.11,top="b7956d")
    if m.detail:
        for k in range(8):
            m.box(-53+k*2.64,-11.91+k*.273,19.78,1.21,2.03,.28,"f3f2ec",angle=.11)
            m.tree(-56.63+k*3.66,3.28+k*.43,19.71,3.63+k%3*.31,"oak")
        for k in range(5):
            m.tree(-21+k*4.37,-21.68+k*.37,19.71,4.28,"oak")
            m.box(-35+5.16*k,-24.75+k*.57,19.71,2.89,2.13,.57,"d4cdc2",angle=.11)
    for x,y in ((-28,12),(-8,16),(21,11),(24,-8),(10,-15)):
        m.light(x,y,3.89,8.36,"ffce9d")


def build(m):
    tower(m)
    terrace(m)
