"""The russet gables and clock tower of Chapel Hall."""
from art import rectangle, ashlar, shingle, warm, glass, metal
from architecture import bays, steps
from details import hip, roundel, sash

PLACE = dict(
    name='Gallaudet University · Chapel Hall',
    at=[-76.99489447, 38.90575684],
    angle=-28.86,
    group='landmark',
    order=96,
    detail=62,
    replace=[[0.37, 0.33, 4, 4]],
    view=[-0.83, -1.98, 11.86, 19.155, 55, 56.86],
)


brown = ashlar("9f5e45")
band = "d3a47b"
dark = "743f32"
slate = shingle("475157")
edge = metal("544a3f")
glasswork = warm("485267")


def gabled(m,x,y,z,w,d,rise):
    # Triangular ends of the cross gable.
    for sign in (-1,1):
        v = y+sign*d/2
        m.tri((x-w/2,v,z),(x+w/2,v,z),(x,v,z+rise),brown)
        u = x+sign*(w/2+.46)
        m.quad((u,y-d/2-.45,z-.32),(u,y+d/2+.45,z-.32),
               (x,y+d/2+.45,z+rise+.19),(x,y-d/2-.45,z+rise+.19),slate)
    m.beam((x,y-d/2-.56,z+rise+.21),(x,y+d/2+.56,z+rise+.21),.13,edge)


def bell(m,x,y):
    shaft = rectangle(x,y,5.67,5.67)
    m.prism(shaft,-2.46,18.66,brown)
    for z in (5.81,10.78,14.82,18.27):
        m.box(x,y,z,6.07,6.07,.33,band)
    for w in m.walls(shaft):
        for k in (-1,1):
            sash(w,2.835+k*.87,15.42,.94,2.43,"442f27",band)
        if m.detail:
            w.clock(2.835,12.94,1.48,.11,ink="3c3332")
        else:
            roundel(w,2.835,12.94,1.48,"e7d6ae",dark,n=12)
        w.arch(2.835,6.84,1.27,3.06,glasswork,.13)
    m.prism(rectangle(x,y,6.48,6.48),18.66,20.21,slate,roof=rectangle(x,y,4.31,4.31))
    m.prism(rectangle(x,y,4.46,4.46),20.21,26.87,slate,roof=rectangle(x,y,.34,.34))
    m.column(x,y,26.87,.096,1.36,edge,6,.04)


def build(m):
    for x,y,width,depth in [(-20.36,1.54,15.61,13.24),(17.23,.42,22.77,14.94)]:
        bays(m,(x,y,width,depth),.34,8.71,brown,band,[glasswork,glass("474b52")],
             floors=2,bay=3.17,width=.54,arch=True,cap=slate)
        hip(m,x,y,8.71,width+.84,depth+.84,5.18,slate)
        m.box(x,y+2.11,11.07,1.08,.94,3.16,brown,top=band)
    # End bay of the western dining range.
    m.column(-27.74,1.06,-2.11,2.84,9.89,brown,8,phase=.39)
    m.column(-27.74,1.06,7.78,3.19,3.44,slate,8,.54,phase=.39)
    hall = rectangle(-3.48,0,18.54,22.26)
    m.prism(hall,-2.39,11.67,brown)
    gabled(m,-3.48,0,11.67,18.54,22.26,6.23)
    for k,w in enumerate(m.walls(hall)):
        if k%2:
            for j in range(6):
                sash(w,(j+.5)*w.length/6,5.44,1.74,5.28,glasswork,band)
            continue
        c = w.length/2
        for j in range(-2,3):
            u = c+2.89*j
            sash(w,u,5.48,1.86,5.42-abs(j)*.48,glasswork,band)
            if j:
                w.box(u+1.34,0,.48,.74,11.44,brown,.34)
        roundel(w,c,13.44,1.71,glass("526477"),band,.22,.24,24)
        if m.detail:
            for j in range(3):
                w.panel(c+(j-1)*.51,12.31,.11,2.26,dark,.29)
        w.box(c,4.83,18.96,.74,.38,band,.34)
    front = m.walls(hall)[0]
    for j in range(3):
        sash(front,6.11+j*3.15,1.14,2.58,3.48,glasswork,band)
    steps(front,9.26,1.09,10.18,4.68,1.43,"ae9277",rails=.43)
    m.light(*front.xy(9.26,2.77),3.34,8.53,"ffbb75")
    bell(m,-13.81,-7.11)
