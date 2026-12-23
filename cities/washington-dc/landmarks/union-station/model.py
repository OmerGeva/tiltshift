"""Union Station’s triple arch and vaulted train halls."""
from math import pi, sin, cos
from art import rectangle, warm, metal, glass, ashlar, washed, standing_seam
from architecture import bays, pillar
from details import archway, hip, flag

PLACE = dict(
    name='Washington Union Station',
    at=[-77.00616006, 38.8976001],
    angle=-15.46,
    group='station',
    order=9,
    detail=62,
    replace=[[-0.94, 2.38, 4, 4]],
    clear=[[0, -58, 64, 12]],
    view=[0.0, -0.94, 14.52, 17.352, 46, -6.54],
)


stone = washed("efdfc3")
trim = "fff2d5"
slate = standing_seam("737f85")
iron = metal("5d6564")
panes = [warm("475961"), "425866", "58646b", warm("61696c")]


def vault(m,y,z,w,d,h,paint):
    n = 16 if m.detail else 8
    path = [(y-d*.5*cos(pi*i/n), z+h*sin(pi*i/n)) for i in range(n+1)]
    for (a,b),(c,e) in zip(path,path[1:]):
        m.quad((-w/2,a,b),(w/2,a,b),(w/2,c,e),(-w/2,c,e),paint)
        for x in (-w/2,w/2):
            m.tri((x,y,z),(x,a,b),(x,c,e),stone)
        if m.detail:
            for x in range(-int(w/2)+4,int(w/2),8):
                m.wire((x,a,b+.1),(x,c,e+.1),.095,iron)


def build(m):
    # Main hall, side ranges and the long concourse roof behind them.
    bays(m,(0,31.67,190.8,58.55),2.45,12.42,ashlar("d1c6b3"),trim,panes,
         bay=4.17,base=-6,floors=2,cap="a9a8a1")
    for y in (14.5,32,49.5):
        m.box(0,y,12.42,152,13.7,1.2,iron)
        vault(m,y,13.62,152,13.7,3.61,glass("809499"))
    for x in (-65.61,65.61):
        bays(m,(x,-27,59.7,60.1),3.14,16.27,stone,trim,panes,bay=4.21,
             arch=True,floors=2,base=-3,piers=True,cap=slate)
        hip(m,x,-24,16.27,51,49,2.3,slate,ridge=27)
        m.box(x,-23.5,18.55,29.1,8,.96,glass("7a959d"))
        w = m.walls(rectangle(x,-54.2,59.2,6.43))[0]
        for j in range(10):
            s = (j+.5)*5.92
            w.arch(s,3.06,4.18,9.63,panes[j%4],.09,9)
            if m.detail:
                w.panel(s,3.06,.18,9.62,trim,.13)
                w.panel(s,9.41,4.14,.18,trim,.15)
        flag(m,x,-60.72,2.73,16.09,1.07)
    bays(m,(0,-25.8,74.1,58.1),3.34,23.73,stone,trim,panes,
         sides=[1,2,3],arch=True,floors=2,base=-3.3)
    vault(m,-21.6,23.73,73.6,46,10.83,slate)
    m.box(0,-53.7,-1.1,58.33,14.2,28.9,stone)
    m.box(0,-53.7,27.8,59.5,15.1,1.01,trim)
    m.box(0,-53.7,28.81,57.3,13.6,2.3,stone,top="b7ac97")
    face = m.walls(rectangle(0,-53.7,58.33,14.2))[0]
    for i in range(3):
        s = face.length/2+(i-1)*18
        face.arch(s,3,12.8,21.36,warm("385267"),.16,16)
        face.box(s,2.6,12.81,2,5.97,"a39a85",.32)
        for j in (-1,0,1):
            face.panel(s+j*3.8,2.67,3.35,5.62,"273e4c",1.38)
            face.box(s+j*3.8,8.65,3.81,1.6,.48,trim,1.52)
        if m.detail:
            archway(face,s,17.96,6.43,.57,.58,stone,trim,.48,16)
            for j in range(-5,6):
                dx = j*1.13
                face.panel(s+dx,8.7,.16,9.14+(6.38**2-dx**2)**.5,iron,.32)
            for z in (12.3,15.3,18.1,21.1):
                face.panel(s,z,12.55 if z<=18.1 else 10.7,.16,iron,.36)
        m.light(*face.xy(s,4),4,12,"ffc884")
    for j in range(4):
        s = face.length/2+(j-1.5)*18
        pair = (0,) if j in (0,3) else (-1.21,1.21)
        for dx in pair:
            pillar(m,*face.xy(s+dx,.52),3.02,21.86,.89,stone,trim)
            face.box(s+dx,24.88,2.4,2.14,1.61,trim,.73)
    face.box(face.length/2,26.47,59.62,2.1,.61,trim,.61)
    if m.detail:
        for j in range(18):
            face.box(1.6+3.25*j,27.17,.52,.89,.66,"d8c5a5",.28)
