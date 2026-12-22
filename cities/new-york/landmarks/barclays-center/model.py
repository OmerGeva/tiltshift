"""Barclays Center. Three weathering-steel ribbons and an open entry canopy."""
from math import tau, sin, cos, copysign
from art import (glass, warm, glow, metal, curved_glass, standing_seam,
                 edges, along, pavement, lit)

PLACE=dict(name="Barclays Center",at=[-73.97524423,40.68261403],angle=-15.07,
           group="arena",order=17,view=[-31,10,17,17.38,58,112],frame=736,
           anchor=[6,0,48],detail=119,
           replace=[[0,0,78,85]],clear=[[-4,-2,158,130],[-95,30,52,67]])

IRON="584440"
SILL=metal("603b33")
PLATE=metal("98523b")
SHADES=["894731","9c5c46","a35d40","97543b","8c4d3a"]
BLUE=curved_glass("375668")
DARK=glass("293d44")
WARM=warm("6e675c")
CAP=standing_seam("61716a")
LIGHT=glow("72d5ed")


def sweep(t,r=1):
    # A squared oval over the arena bowl. Flatten the Flatbush corner.
    def f(v):return copysign(abs(v)**.62,v)
    x,y=5.2+68.32*r*f(cos(t)), -.59+61.56*r*f(sin(t))
    clip=max(0,-98.1*r-x-y)*.5
    return x+clip,y+clip


def join(m,lower,upper,tint):
    n=len(lower)
    for i in range(n):
        j=(i+1)%n
        m.quad(lower[i],lower[j],upper[j],upper[i],tint)


def roof(m,angles):
    # Subdivide the measured double curvature rather than scaling a flat cap.
    def crest(t,r):
        x,y=sweep(t,r)
        u=(x-6.6)/68.3
        v=(y+.5)/61.56
        return x,y,43.72-13.91*u*u-6.17*v*v-1.26*u*u*v*v
    n=10 if m.detail else 5
    head=(5.2,-.59,43.72)
    first=[crest(a,1/n) for a in angles]
    for a,b in edges(first):m.tri(head,a,b,"818451")
    for k in range(1,n):
        following=[crest(a,(k+1)/n) for a in angles]
        join(m,following,first,"808350" if k%2 else "818451")
        first=following
    skirt=[(*sweep(t),26.43) for t in angles]
    join(m,skirt,first,IRON)
    m.rail(first,.38,SILL,5,True)
    if m.detail:
        m.rail([crest(t,.957) for t in angles],.25,"ac9d81",4,True)
        # Follow the curvature with narrow maintenance paths.
        for x in range(-42,58,9):
            u=(x-6.6)/68.3
            h=61.56*(.948**(2/.62)-abs((x-5.2)/68.32)**(2/.62))**(.62/2)
            track=[]
            for j in range(-7,8):
                y=h*j/7-.59
                v=(y+.5)/61.56
                track.append((x,y,43.96-13.91*u*u-6.17*v*v-1.26*u*u*v*v))
            m.rail(track,.103,"636544",4)
        for x,y in ((-50,-13),(-51,-5),(-50,3),(-49,11),(61,-14),(60,17),(49,37)):
            z=43.72-13.91*((x-6.6)/68.3)**2-6.17*((y+.5)/61.56)**2
            m.box(x,y,z-1.77,3.6,6.38,2.65,IRON,top=CAP)
            for dy in (-1.51,1.51):
                m.box(x,y+dy,z+.88,3.12,2.61,.13,"b9c8bf",top="979f99")


def panels(m,angles,lo,hi,flare):
    # Stagger the seams between horizontal courses.
    def point(t,v,d=0):
        return (*sweep(t,1.012+flare*v+d),lo(t)*(1-v)+hi(t)*v)
    n=len(angles)
    bottom=[point(t,0) for t in angles]
    top=[point(t,1) for t in angles]
    join(m,[(*sweep(t,.95),lo(t)) for t in angles],bottom,IRON)
    join(m,bottom,top,IRON if m.detail else PLATE)
    join(m,top,[(*sweep(t,.964),hi(t)) for t in angles],SILL)
    m.rail(top,.148,PLATE,4,True)
    if m.detail:
        for row in range(4):
            a,b=(row+.055)/4,(row+.951)/4
            for i in range(n):
                t=tau*i/n
                u=tau*(i+1)/n
                color=SHADES[(13*i+7*row+(i*row)%3)%5]
                al,bl=point(t,a,.002),point(u,a,.002)
                ah,bh=point(t,b,.002),point(u,b,.002)
                m.quad(al,along(al,bl,.988),along(ah,bh,.988),ah,color)


def shell(m,angles):
    base=[sweep(a,.958) for a in angles]
    m.prism(base,-1,27.53,BLUE,cap=IRON)
    for i,w in enumerate(m.walls(base)):
        n=max(1,round(w.length/2.51))
        if m.detail:
            for j in range(n):
                x=w.length*j/n
                w.panel(x,.22,.106,26.33,"849396",.09)
                if (j+3*i)%4:
                    w.panel(x+.5*w.length/n,.68,.85*w.length/n,4.11,WARM,.069)
            for z in (4.84,8.03,12.31,14.64,18.81):
                w.panel(w.length/2,z,w.length,.102,IRON,.065)
        if i%5==2:
            m.light(*w.xy(w.length*.5,4.78),5.82,9.11,"ffab76")
    def entrance(t):return max(0,-cos(t))**3
    panels(m,angles,lambda t:2.14+7.68*entrance(t)+1.81*cos(t*3+.37),
           lambda t:6.56+6.48*entrance(t)+1.19*cos(t*3+.37),.007)
    panels(m,angles,lambda t:13.07+1.22*sin(2*t-.8)+1.76*entrance(t),
           lambda t:17.65+.83*sin(2*t-.6)+1.46*entrance(t),.026)
    panels(m,angles,lambda t:20.24+1.49*sin(2*t-.5),
           lambda t:27.16+2.69*sin(t)**2,.003)


def oculus(m):
    # The opening stays clear through the soffit, fascia and light ribbon.
    outline=[(-118,25),(-113,16),(-94,-2.8),(-74,-22.11),
             (-50.3,-42),(-42.3,33),(-43.87,58.48),(-74.3,64.4),
             (-86.4,64.21),(-96.4,61.11),(-103.23,54.74),
             (-115.8,35.4),(-117.7,31.4)]
    n=48 if m.detail else 24
    def cut(dx):
        a=-.41
        result=[]
        for i in range(n):
            t=i*tau/n
            x=(9.144+dx)*cos(t)
            y=(16.764+dx)*sin(t)
            result.append((-90.96+x*cos(a)-y*sin(a),29.47+y*cos(a)+x*sin(a)))
        return result
    inner=cut(0)
    m.cap(outline,18.62,"8d5042",holes=[inner])
    m.cap(outline[::-1],10.02,IRON,holes=[inner])
    m.sides(outline,10.02,outline,10.48,DARK)
    m.sides(outline,10.48,outline,18.62,PLATE)
    m.sides(inner[::-1],10.02,inner[::-1],18.62,SILL)
    m.edge(inner,18.66,.232,"c68663")
    m.edge(outline,10.14,.228,SILL)
    m.edge(outline,18.49,.15,SILL)
    display=cut(-.16)
    for i,(a,b) in enumerate(edges(display)):
        w=m.wall(b,a)
        w.panel(w.length/2,10.51,w.length,6.92,LIGHT if (i*12//n)%3 else glow("4d85bc"),.032)
        if m.detail:
            w.panel(w.length/2,11.3,w.length,.18,lit("d7ffff"),.087)
            w.panel(w.length/2,16.84,w.length,.28,lit("85f5ff"),.087)
        if i%(n//6)==0:m.light(*w.xy(w.length/2,1.34),10.71,11.33,"63cbff")
    # Preserve the warm mullions and a continuous blue perimeter at night.
    for w in m.walls(outline):
        for i in range(4):
            w.panel(w.length/2,10.67+1.94*i,w.length,.149,SILL,.086)
        if m.detail:
            count=max(1,round(w.length/3.01))
            for j in range(count):
                w.panel(w.length*j/count,10.57,.076,7.81,SILL,.103)
                if j%2:
                    w.panel(w.length*(j+.5)/count,10.17,.96*w.length/count,.29,
                            glow("76c7ef"),.12)
    for i in range(9):
        y=3+5.61*i
        m.column(-72.51+.17*y,y,-.61,.29,10.85,IRON,7)
        m.light(-74.5+.17*y,y,8.33,8.29,"ffca94")
    # Street-level ticket hall behind the plaza.
    m.box(-61,22,-.71,13.11,45.21,11.13,BLUE)
    w=m.wall((-67.63,44.37),(-67.63,-.44))
    for j in range(12):
        w.box((j+.5)*w.length/12,.42,3.1,.2,3.9,WARM,.12)
        w.box(j*w.length/12,.28,.18,.28,8.8,"9b9a99",.25)


def build(m):
    angles=[tau*i/(80 if m.detail else 40) for i in range(80 if m.detail else 40)]
    with m.drape():
        m.cap([(-134,43.8),(-119,27),(-77,-18.25),(-52,-40),
               (-40,63.6),(-109,63.1),(-146,66.1),(-146.6,60.7)],.18,pavement("d5ad97"))
    if m.detail:
        for i in range(4):
            m.light(-129.8+5.3*i,48.2+3.01*i,1.1,4.7,"ffca99",True)
    m.box(46.6,-46.6,-1.7,44.48,34.64,16.38,IRON,top=CAP)
    m.box(78.95,-8.93,-.98,24.56,21.61,11.93,SILL,top=CAP)
    shell(m,angles)
    roof(m,angles)
    oculus(m)
