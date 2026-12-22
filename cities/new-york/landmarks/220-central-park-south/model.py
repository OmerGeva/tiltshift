"""Two limestone volumes separated by a planted forecourt."""
from art import rectangle, ashlar, masonry, glass, metal, washed, warm
from architecture import outline
from details import archway

PLACE = dict(name="220 Central Park South", at=[-73.98056367,40.76697089], angle=-28.66,
             group="tower", order=45, replace=[[0,0,22,13]], anchor=[-14, -10, 292],
             view=[-12,-9,148,16.71,65,-129], detail=43)
STONE = ashlar("e6d6be")
TRIM = "fff0da"
HIGHLIGHT = washed("ffdaab")
FRAME = metal("978471")
SKY = glass("587487")


def block(m,x,y,w,d,lo,hi,rows,cols,crown=False):
    plan=outline(rectangle(x,y,w,d),min(.84,d*.12))
    m.prism(plan,lo,hi,STONE if not crown else masonry("f2e4cb"),cap="b2aa9d")
    m.edge(plan,hi-.33,.34,HIGHLIGHT if crown else TRIM,4)
    for k,wall in enumerate(m.walls(plan)):
        if wall.length<4:
            continue
        bays=cols if wall.length>w*.8 else max(2,round(wall.length/3.5))
        pitch=wall.length/bays
        for i in range(1,bays):
            wall.panel(i*pitch,lo,.4 if i%3 else .8,hi-lo,TRIM,.07)
        if not m.detail:
            continue
        dy=(hi-lo)/rows
        for j in range(rows):
            z=lo+j*dy
            for i in range(bays):
                u=pitch*(i+.5)
                color=warm("557184") if (i*11+k*15+j*7+j*i)%37<7 else SKY
                wall.panel(u,z+dy*.16,pitch*.62,dy*.66,color,.103)
                wall.panel(u,z+dy*.16,.093,dy*.66,FRAME,.157)
            if rows>5 and j%8==3 and wall.length>15:
                wall.box(wall.length*.5,z+.47,wall.length*.29,1.32,.31,TRIM,.48)
                wall.box(wall.length*.5,z+1.29,wall.length*.29,.16,.13,FRAME,1.09)


def build(m):
    m.box(-13.1,-8.3,-.7,44.6,29.8,5.8,STONE,top=TRIM)
    m.box(14,0,-.1,21.6,21,.3,"c5b6a4")
    m.box(-14.5,-10,5.09,40.2,23,7.4,STONE,top=TRIM)
    block(m,-14.6,-9.1,38.8,23.4,12.49,185,42,11)
    block(m,-14.2,-10.3,38.7,19.6,185,269,20,11)
    block(m,-14.7,-11.1,32.1,18.4,269,283.6,3,9,True)
    block(m,-14.9,-11.8,20.1,16.8,283.6,290.17,1,6,True)
    for s in (-1,1):
        m.box(-14.6+s*16.05,-10.3,268.8,4.48,8.22,8.19,STONE,top=TRIM)
        for i in (-1,1):
            m.box(-14.6+s*14.3,-10.8+i*8.83,269,1.2,1.21,15.6,HIGHLIGHT)
    # The north frontage stays between the two side lot lines.
    m.box(13.9,24.1,-1,21.9,25.7,7,STONE,top=TRIM)
    block(m,13.9,24.1,21.9,25.7,6,32,6,6)
    block(m,13.9,21.5,21.6,20.3,32,61.7,7,6)
    block(m,13.9,20.1,20.9,16.6,61.7,75,3,6)
    block(m,15.5,21.8,14.2,8,75,83.5,2,4)
    if m.detail:
        w=m.wall((24.86,37), (2.94,37))
        w.arch(10.96,0,4.3,5.39,warm("3d4655"))
        archway(w,10.96,3.24,2.15,.44,.42,TRIM,STONE,.28)
        for j in (-1,1):
            m.light(13.9+j*4.1,38.1,5,10,"ffd382")
            m.light(-14.4+j*10,.6,267.3,14,"ffce8a")
            for k in range(4):
                m.tree(13.9+j*8,-8.4+5.5*k,.19,6.7,"elm")
