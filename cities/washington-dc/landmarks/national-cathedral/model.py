"""Limestone nave, flying buttresses and three Gothic towers."""
from math import pi, cos, sin
from art import rectangle, ashlar, washed, standing_seam, warm
from architecture import bays
from details import hip, roundel

PLACE = dict(
    name='Washington National Cathedral',
    at=[-77.07076039, 38.93057884],
    angle=19.5,
    group='landmark',
    order=10,
    detail=62,
    replace=[[-4.83, 2.43, 4, 4]],
    view=[-4.0, -2.0, 32.0, 17.271, 45, 21.5],
)


stone = ashlar("d8c8aa")
trim = washed("ecdbbc")
roof = standing_seam("67737b")
glass = warm("354455")


def lancet(w,s,z,width,h):
    spring = z+h-width*.81
    w.panel(s,z,width,spring-z,glass,.072)
    peak = w.pt(s,z+h,.072)
    w.model.tri(w.pt(s-width/2,spring,.072),w.pt(s+width/2,spring,.072),peak,glass)
    if w.model.detail:
        w.panel(s,z,.19,h,trim,.103)
        for side in (-1,1):
            w.model.wire(w.pt(s+side*width*.53,spring,.16),w.pt(s,z+h+.31,.16),.17,trim)


def pinnacle(m,x,y,z,h,r):
    m.box(x,y,z,r*1.65,r*1.65,h*.38,trim)
    m.column(x,y,z+h*.38,r*1.28,h*.62,stone,4,.07,phase=pi/4)
    if m.detail:
        m.column(x,y,z+h-.71,.15,1.07,trim,5)


def belfry(m,x,y,base,w,h):
    plan = rectangle(x,y,w,w)
    m.prism(plan,base,h,stone,"858277")
    for wall in m.walls(plan):
        for z in (h-24,h-19,h-3,h-.78):
            wall.box(w/2,z,w+.49,.71,.61,trim,.13)
        for s in (w*.31,w*.69):
            lancet(wall,s,h-17.8,w*.24,13.7)
            if m.detail:
                for j in range(9):
                    wall.panel(s,h-17.4+j*.86,w*.24,.12,"948778",.18)
        if m.detail:
            for j in range(7):
                wall.box((j+.5)*w/7,h-.17,w/15,.59,1.18,trim)
            for s in (.94,w/2,w-.94):
                wall.box(s,base,.91,.84,h-base+.72,"e6d5b8",.1)
                pinnacle(m,*wall.xy(s),h+.61,4.8,.57)
    for px,py in rectangle(x,y,w-1.2,w-1.2):
        m.box(px,py,base,2.79,2.79,h-base+1.1,trim)
        pinnacle(m,px,py,h+1.1,7.8,1.55)


def build(m):
    # Low side aisles wrap the nave and lead into a stepped east end.
    bays(m,(-8,-2.1,113,35.7),1.3,20.5,stone,trim,glass,
         floors=1,bay=6.7,arch=True,base=-7,cap=roof)
    m.box(-7,-2.1,20.5,119,18.41,13.9,stone)
    hip(m,-7,-2.1,34.4,119.3,19.2,8.6,roof,ridge=117.5)
    for side in (-1,1):
        for x in (-51,-44,-37,-30,-23,-16,26,33,40,47):
            y = -2.1+side*17.95
            m.box(x,y,-5.6,1.6,3.44,29.6,stone)
            pinnacle(m,x,y,24,6.04,.93)
            m.beam((x,y,22.03),(x,-2.1+side*9.1,31.39),.68,trim,5)
            if m.detail:
                m.beam((x,y,17.32),(x,-2.1+side*9.1,25.1),.53,trim,5)
        w = m.walls(rectangle(-7,-2.1,119,18.41))[2 if side==1 else 0]
        for j in range(16):
            lancet(w,4.14+j*7.41,21.77,4.62,10.91)
        # Transverse chapels and rose windows at the outer gables.
        y = -2.1+side*29
        m.box(9.1,y,-4,21.1,21.9,36.87,stone)
        hip(m,9.1,y,32.87,21.4,22.3,8.2,roof,ridge=22.3)
        end = m.walls(rectangle(9.1,y,21.1,21.9))[2 if side==1 else 0]
        roundel(end,10.55,24.5,5.71,glass,trim,.2,.33,18)
        for dx in (-8.91,8.91):
            pinnacle(m,9.1+dx,y+side*9,31.72,10,1.47)
    belfry(m,9,-2.1,30,22.8,77.5)
    for sign in (-1,1):
        y = -2.1+sign*18.6
        belfry(m,-65.9,y,1.25,17.8,61.9)
        m.box(-65.9,y,-6.73,18.9,18.9,16.1,stone)
    front = rectangle(-68,-2.1,21.2,21)
    m.prism(front,-5.27,40.3,stone,roof)
    face = m.walls(front)[3]
    roundel(face,10.5,28.42,7.1,warm("463762"),trim,.24,.48,32)
    if m.detail:
        for j in range(12):
            a = pi*j/6
            m.wire(face.pt(10.5,28.42,.54),face.pt(10.5+6.9*cos(a),28.42+6.9*sin(a),.54),.18,trim)
        roundel(face,10.5,28.42,2.41,glass,trim,.51,.17,14)
    for j in range(3):
        lancet(face,4+6.5*j,.66,5.45,13.5)
    for j in (-1,0,1):
        m.light(-81,-2+19*j,3.5,16,"ffe3ad")
    m.column(49,-2.1,-7,16.1,33.7,stone,12)
    m.column(49,-2.1,26.7,16.4,12.5,roof,12,3)
    for i in range(-2,3):
        a = i*pi/5
        x,y = 49+15*cos(a),-2.1+15*sin(a)
        m.column(x,y,-8,6,22,stone,8)
        m.column(x,y,14,6.36,9.2,roof,8,.21)
    for x,y,w,d in [(59,34,6.2,45),(45.5,49,23,6),(31,38,29,7),(17,27,8,21)]:
        m.box(x,y,-8,w,d,17.3,stone)
        hip(m,x,y,9.3,w+.52,d+.52,3.01,roof)
