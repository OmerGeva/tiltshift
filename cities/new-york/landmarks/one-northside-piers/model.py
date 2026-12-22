"""One Northside Piers. Corner balconies, pale slab edges and a split crown."""
from art import glass, metal, rectangle, warm, pavers, washed

PLACE = dict(name="One Northside Piers", at=[-73.9639068,40.71923314], angle=-39,
             group="building", order=19, anchor=[1,0,106],
             view=[1,0,53,17.69,62,-108], detail=95, replace=[[0,0,16,21]])

SKY = glass("628298")
BLUE = glass("47718a")
ROOM = warm("69859d")
SPANDREL = metal("99a9ae")
WHITE = "ebe7dc"
TUBE = metal("a5b4b4")
SHADOW = metal("566069")
GUARD = glass("7892a1")


def stack(w, s, width, z, detail):
    # The balcony slabs project past both the jambs and the window wall.
    if detail:
        w.box(s,z,width,1.67,.205,WHITE,.78,top="cbc1ac")
        w.panel(s,z+.2,width,.89,GUARD,1.57)
        w.box(s,z+1.09,width,.115,.126,TUBE,1.59)
        for side in (-1,1):
            w.box(s+side*(width/2-.063),z+.2,.108,1.58,1,TUBE,.79)
    else:
        w.panel(s,z,width,.28,WHITE,1.56)
        w.panel(s,z+.28,width,.84,GUARD,1.56)


def build(m):
    # South-facing low houses, each with a different BIN, remain in the survey.
    ring = [(-8.72,-14.24),(11.16,-14.24),(11.16,14.41),
            (-10.51,15.59),(-10.78,1.8)]
    m.prism(ring,-1.1,89.06,SKY,cap=pavers("c4c2b5"))
    m.box(-7.11,-18.08,-.94,2.83,7.69,90,BLUE,top="aaa49a")
    m.box(-5.58,-18.18,-.35,.29,7.68,89.79,WHITE)
    for k,w in enumerate(m.walls(ring)):
        cols = round(w.length/1.64)
        pitch = w.length/cols
        for j in range(cols):
            if m.detail:
                w.panel(j*pitch,4.6,.092,84.59,"c2c8c5",.119)
                w.box((j+.5)*pitch,-.37,.25,.27,5.29,SPANDREL,.104)
            elif j%3==0:
                w.panel(j*pitch,4.6,.118,84.59,"c2c8c5",.146)
        for j in range(28):
            z = 4.62+j*3
            w.panel(w.length/2,z,w.length,.328,SPANDREL,.091)
            if m.detail:
                w.panel(w.length/2,z+.24,w.length,.202,WHITE,.133)
                w.panel(w.length/2,z+.42,w.length,.116,SHADOW,.078)
            for i in range(cols):
                if (i*17+j*31+k*13+7*i*j)%47 < 10:
                    w.panel((i+.5)*pitch,z+.58,pitch-.12,2.29,ROOM,.055)
            if 1<=j<=26:
                if k==2:
                    stack(w,5.84,4.8,z,m.detail)
                if k==3:
                    stack(w,2.65,4.61,z,m.detail)
                if k==1 and j>=8:
                    stack(w,2.76,3.46,z,m.detail)
        w.box(w.length/2,88.62,w.length+.22,.55,.57,WHITE,.16)
    # Long white return above the tall north balcony stack.
    m.box(2.69,14.94,1.32,.62,2.83,95.61,WHITE,angle=-.055)
    m.box(2.11,14.9,89.06,3.92,2.12,4.49,BLUE,angle=-.055,bottom=False)
    upper = [(-3.1,-14.24),(3.19,-14.24),(3.19,1.9),
             (11.16,1.9),(11.16,10.13),(-4.12,10.13)]
    m.prism(upper,89.06,93.9,BLUE,"cacac3")
    for w in m.walls(upper):
        w.box(w.length/2,93.39,w.length,.44,.52,WHITE)
        if m.detail:
            for i in range(round(w.length/1.36)):
                w.panel(1.36*i,89.1,.119,4.32,SPANDREL,.127)
    m.box(7.18,-6.29,89.06,7.96,16.38,.94,WHITE,bottom=False)
    m.box(1.55,-.48,90,8.27,9.71,8.9,SPANDREL,top="d9d7cf",bottom=False)
    m.box(3.46,10.12,93.9,15.61,1.19,2.93,WHITE,bottom=False)
    m.box(-3.59,-2.48,93.87,1.15,24.35,2.96,WHITE,angle=-.04,bottom=False)
    for k,w in enumerate(m.walls(rectangle(1.55,-.48,8.27,9.71))):
        for j in range(4):
            w.panel(w.length/2,96.14+j*.45,w.length*.75,.28,SHADOW,.146)
    m.column(1.55,-.48,98.9,.17,1.38,TUBE,7,cap=washed("ff8065"))
    if m.detail:
        w = m.wall((-10.72,1.7),(-8.76,-14.2))
        w.box(w.length/2,4.38,9.39,2.49,.39,SPANDREL,1)
        for i in range(4):
            w.panel(5.21+1.62*i,.5,1.49,3.71,ROOM,.22)
    for x,y in ((-12,-5),(-11,14),(-11,-15)):
        m.light(x,y,4.18,8.51,"ffd095")
