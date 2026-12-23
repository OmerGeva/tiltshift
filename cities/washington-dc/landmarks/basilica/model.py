"""The Basilica’s tiled domes, arches and Knights Tower."""
from math import pi, cos, sin
from art import rectangle, circle, washed, ashlar, ceramic, warm, brass
from architecture import bays, steps, pillar
from details import hip, roundel

PLACE = dict(
    name='Basilica of the National Shrine of the Immaculate Conception',
    at=[-77.00070417, 38.93335854],
    angle=7,
    group='landmark',
    order=44,
    detail=62,
    replace=[[5.63, -1.91, 4, 4]],
    view=[3.0, 0.0, 33.0, 17.359, 50, -40],
)


stone = ashlar("d9c5a3")
trim = washed("f2e1bf")
blue = ceramic("356682")
gold = brass("d9a13c")
terra = ceramic("b06846")
pane = warm("364452")


def cross(m,x,y,z,h):
    m.box(x,y,z,.13*h,.13*h,h,gold)
    m.box(x,y,z+h*.61,.67*h,.14*h,.12*h,gold)


def cupola(m,x,y,z,rise,r):
    n = 16 if m.detail else 7
    m.column(x,y,z,r,rise*.39,stone,n)
    m.column(x,y,z+rise*.39,r*1.05,rise*.06,trim,n)
    m.dome(x,y,z+rise*.45,r*1.04,rise*.55,blue,n,5 if m.detail else 3)
    if m.detail:
        for w in m.walls(circle(x,y,r,n))[::2]:
            w.arch(w.length/2,z+rise*.06,r*.23,rise*.3,pane,.086,5)
        cross(m,x,y,z+rise,1.43)


def knights(m):
    x,y = -21.58,-56.69
    m.box(x,y,-8,10.7,10.71,24.3,stone)
    plan = rectangle(x,y,9.02,9.02)
    m.prism(plan,16.3,67.77,stone,trim)
    for w in m.walls(plan):
        for z in (22.11,38.11,53.37,66.91):
            w.box(4.51,z,9.82,.92,.61,trim,.19)
        for j in range(3):
            w.arch(2.12+j*2.41,55.15,1.71,10.43,pane,.17,6)
            if m.detail:
                w.arch(2.12+j*2.41,40,1.25,9.11,"89765f",.094,6)
                w.arch(2.12+j*2.41,25,1.25,9.11,"927b5d",.094,6)
    for u,v in plan:
        m.box(u,v,16.3,1.11,1.11,52.06,trim)
        m.column(u,v,68.36,.76,3.36,blue,5,.08)
    for z,r,h in ((67.77,5.27,5.37),(73.14,4.31,3.74)):
        m.column(x,y,z,r,h,trim,8,phase=pi/8)
        for w in m.walls(circle(x,y,r,8,pi/8)):
            w.arch(w.length/2,z+.41,r*.41,h-.81,pane,.08,6)
    m.column(x,y,76.88,4.55,15.42,blue,8,.44,phase=pi/8)
    m.column(x,y,92.3,.51,3.49,gold,6,.16)
    cross(m,x,y,95.79,4.51)


def build(m):
    # Broad nave and short transepts, with a ring of smaller chapels at the apse.
    bays(m,(6,-11,49.12,99.18),2.11,21.76,stone,trim,pane,bay=5.38,arch=m.detail,
         floors=2,cap=terra,base=-7.14)
    bays(m,(6,-12,28,96.1),21.69,32.06,stone,trim,pane,bay=5.12,
         floors=1,arch=m.detail,base=21.5,cap=terra)
    hip(m,6,-12,32.06,28.16,96.21,7.4,terra,ridge=94.27)
    m.box(6,2,-6.67,71.94,17.13,33.1,stone,top=terra)
    for sign in (-1,1):
        for y in (-41,-23,-7,11,28):
            m.column(6+sign*21.62,y,-6,7.31,25.64,stone,10)
            cupola(m,6+sign*21.62,y,19.64,8.39,7.58)
        m.column(6+sign*36.19,27,-6,8.8,17.12,stone,8)
        m.dome(6+sign*36.19,27,11.12,8.79,5.4,terra,12 if m.detail else 7,5 if m.detail else 3)
    for k in range(5):
        a = .43+(.57*k)
        x,y = 6+16*cos(a),34+23*sin(a)
        m.column(x,y,-6,9.41,26.84,stone,12)
        m.dome(x,y,20.84,9.52,6.31,terra,12 if m.detail else 8,4 if m.detail else 3)
    cupola(m,6,36.72,27.64,15.3,14.62)
    front = m.walls(rectangle(6,-14.4,32,110))[0]
    front.box(16,-6,32,10.36,38.42,stone,-5.1)
    for j in (-1,0,1):
        t = 16+9.47*j
        front.arch(t,4.18,8.51,17.65,trim,.21,8)
        front.arch(t,4.19,7.21,16.89,"8d775b",.29,8)
        front.arch(t,4.2,6.23,16.41,pane,.41,9)
        if m.detail:
            for u in (-3.61,3.61):
                pillar(m,*front.xy(t+u,.52),4.21,12.27,.41,trim,stone)
        m.light(*front.xy(t,2.96),5.61,8.86,"ffc171")
    roundel(front,16,26.31,3.91,blue,trim,.26,.36)
    steps(front,16,4.18,33.9,15.6,5.84,"deccaa",count=22,base=-8,rails=1.2)
    # Polychrome tile courses on the great dome. No figurative decoration.
    m.column(6,2,23.72,20.9,19.21,stone,36)
    for w in m.walls(circle(6,2,20.9,36))[::1 if m.detail else 2]:
        w.arch(w.length/2,34.22,2.31,7.81,pane,.14,6)
    m.column(6,2,42.93,21.6,1.81,trim,36)
    n = 32 if m.detail else 16
    for k in range(10):
        a,b = k*pi/20,(k+1)*pi/20
        lo = circle(6,2,21.26*cos(a),n)
        hi = circle(6,2,21.26*cos(b),n)
        for j in range(n):
            z,t = 44.74+21.11*sin(a),44.74+21.11*sin(b)
            tint = gold if k in (1,8) or (j+k//2)%8==0 else blue
            m.quad((*lo[j-1],z),(*lo[j],z),(*hi[j],t),(*hi[j-1],t),tint)
    m.column(6,2,65.67,1.61,1.62,gold,10,.56)
    cross(m,6,2,67.29,4.91)
    knights(m)
