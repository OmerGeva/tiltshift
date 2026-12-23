"""Jefferson Building with a copper reading-room dome."""
from math import pi, tau, sin, cos
from art import rectangle, circle, metal, washed, ashlar, warm, glass, brass, standing_seam
from architecture import bays, portico, pillar
from details import hip

PLACE = dict(
    name='Library of Congress · Thomas Jefferson Building',
    at=[-77.00464223, 38.88868537],
    angle=0,
    group='civic',
    order=8,
    detail=62,
    replace=[[-1.73, -0.02, 4, 4]],
    view=[-6.3, 0.0, 25.09, 17.522, 49, 66],
)


stone = washed("e7d6b9")
trim = "faf0d7"
bronze = standing_seam("649189")
panes = [warm("5b6059"),"425260",warm("495a62"),"43535f","385662"]


def reading_room(m):
    # The octagonal drum rises free of the four wings.
    plan = circle(-.9,0,22.26,8,pi/8)
    bays(m,plan,22.2,33.4,stone,trim,panes,floors=1,arch=True,piers=True,
         base=2.2,bay=5.04,cap=bronze,cornice=.98,width=.68)
    for w in m.walls(plan):
        for s in (1.52,w.length-1.52):
            pillar(m,*w.xy(s,.59),22.23,10.15,.61,stone,trim)
    m.column(-.9,0,33.4,19.7,1.98,stone,32)
    m.column(-.9,0,35.38,20.07,.6,trim,32)
    profile = [(19.5,35.98),(18.7,40.3),(16.3,44.31),(12.1,47.44),(7,49.42),(3.4,49.95)]
    m.lathe(-.9,0,profile,metal("65a39c"),32 if m.detail else 16)
    if m.detail:
        for k in range(16):
            a = tau*k/16
            path = [(-.9+(r+.08)*cos(a),(r+.08)*sin(a),z+.09) for r,z in profile]
            for p,q in zip(path,path[1:]):
                m.wire(p,q,.21,"87bbb2")
    m.column(-.9,0,49.95,3.75,.85,trim,16)
    m.column(-.9,0,50.8,2.69,3.37,warm("435758"),12)
    for x,y in circle(-.9,0,2.93,10):
        m.column(x,y,50.78,.17,3.51,trim,6)
    m.dome(-.9,0,54.17,3.18,1.81,bronze,12,5)
    m.column(-.9,0,55.88,.61,2.22,brass("ecb65e"),8,.46)
    m.ellipsoid(-.9,0,58.7,.68,.71,1.03,brass("ffd782"),8,4)


def build(m):
    for x,y,w,d in [(-48.2,0,13.8,111),(35.3,0,14.2,111),(-.24,0,19.2,111),
                    (-6.4,-61.65,86,14.4),(-6.4,61.65,86,14.4),(-5,0,85,20)]:
        bays(m,(x,y,w,d),3.2,20.16,stone,trim,panes,floors=3,bay=4.39,
             arch=True,base=-3.6,cap=bronze,cornice=.77)
        hip(m,x,y,20.16,w+.15,d+.15,3.51,bronze)
    for x in (-48.31,35.29):
        for y in (-62.01,62.01):
            bays(m,(x,y,19.33,19.52),3.03,22.95,stone,trim,panes,floors=3,bay=4.51,
                 arch=True,piers=True,cap=bronze,cornice=.92)
            hip(m,x,y,22.95,19.61,19.81,4.44,bronze,ridge=5)
            m.box(x,y,27.32,5.7,5.7,.71,trim,top=bronze)
    for s in (-1,1):
        m.box(19.13,35*s,1.7,17.72,38,12.6,ashlar("cbb799"),top=glass("89a6aa"))
        if m.detail:
            for j in range(9):
                m.box(19.13,35*s+j*4.25-17,14.3,17.62,.25,.14,trim)
    m.box(52.1,0,-2.5,28.4,22,18.5,stone,top=bronze)
    bays(m,(41.13,0,19.82,44),2.62,23.47,stone,trim,panes,bay=4.5,arch=True,floors=3,cap=bronze)
    plan = rectangle(-43.77,0,24.4,43)
    bays(m,plan,3.15,24.09,stone,trim,panes,arch=True,floors=3,cap=bronze,cornice=.92)
    west = m.walls(plan)[3]
    portico(west,21.5,7.75,39,10.94,13.54,10,stone,trim,run=12,drop=6.2,roof=bronze)
    for j in range(3):
        west.arch(21.5+(j-1)*8,7.82,6.65,11.8,warm("364858"),.27,9)
    for y in (-20,20):
        m.light(-68,y,6.2,12,"ffc479")
    reading_room(m)
