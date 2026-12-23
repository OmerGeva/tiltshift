"""The Renwick’s paired mansards and central stone pediment."""
from art import rectangle, warm, shingle, brick, glass, metal
from architecture import bays, mansard, steps
from details import roundel, pediment, flag

PLACE = dict(
    name='Renwick Gallery',
    at=[-77.03908082, 38.89912983],
    angle=-0.81,
    group='museum',
    order=32,
    detail=62,
    replace=[[-0.36, -0.04, 4, 4]],
    clear=[[0, -18, 27, 6]],
    view=[0.0, -1.56, 10.05, 19.102, 57, 29.81],
)


red = brick("b85641")
stone = "f4e1c8"
roof = shingle("536370")
glasswork = warm("32414b")


def build(m):
    plan = rectangle(0,.12,31.84,37.5)
    bays(m,plan,1.04,15.35,red,stone,[glasswork,"3d444b","584749"],
         floors=2,arch=True,bay=4.49,piers=True,cornice=.81)
    mansard(m,0,.12,15.35,32.6,38.32,6.4,roof,stone,glasswork,bay=4.81)
    m.box(0,3.3,21.59,10.48,15.48,.81,metal("959795"),top=glass("82a4aa"))
    for x in (-12.28,12.28):
        for y in (-14,14):
            m.box(x,y,-2.33,7.56,10.15,18.45,red)
            for w in m.walls(rectangle(x,y,7.56,10.15)):
                for s in (-1,1):
                    w.box(w.length/2+s*(w.length/2-.37),.47,.72,.37,15.52,stone,.13)
                for z in (1.42,8.91):
                    w.arch(w.length/2,z,3.42,5.87,stone,.08)
                    w.arch(w.length/2,z,2.84,5.51,glasswork,.158)
                    if m.detail:
                        w.panel(w.length/2,z,.13,5.42,stone,.21)
            mansard(m,x,y,16.12,8.2,10.6,7.82,roof,stone,glasswork,bay=5.51)
    south = m.walls(plan)[0]
    s = south.length/2
    south.box(s,-1.4,10.45,2.81,17.52,red,.49)
    for j in range(-1,2):
        p = s+j*3.27
        for z,h in ((1.19,5.33),(8.38,5.9)):
            south.arch(p,z,2.93,h,stone,1.96,8)
            south.arch(p,z,2.31,h-.37,glasswork,2.08,8)
        steps(south,p,1.19,3.23,2.07,1.18,stone,count=6,out=1.94)
        m.light(*south.xy(p,3.3),2.95,4.2,"ffcf8d")
    pediment(south,s,15.8,11.5,3.43,stone,stone,2.16)
    roundel(south,s,16.64,.68,"914c38",roof,2.37,.09)
    if m.detail:
        for w in m.walls(plan):
            w.box(w.length/2,7.31,w.length+.51,.71,.58,stone,.17)
            for j in range(round(w.length/1.16)):
                w.box(.51+j*1.16,13.96,.43,.64,.79,stone,.23)
    flag(m,-8,-17.92,13.94,8.18,.72)
