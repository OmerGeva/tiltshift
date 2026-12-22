"""The three stepped tiers and eight open steel ribs of 111 Huntington.
Boston municipal surface sections and CBT Architect's photographs.
https://www.cbtarchitects.com/project/111-huntington
"""
from math import tau, cos, sin, pi
from art import curtain, curved_glass, metal, lit, washed, glass, ashlar, circle, warm, scale, rectangle
from architecture import fins, ribbon

PLACE=dict(name="111 Huntington Avenue",at=[-71.08152621,42.34645552],angle=4,
           group="tower",order=15,view=[0,0,84.4,17.18,64,-20],detail=57,
           replace=[[0,0,53,53]],frame=485)

GLASS=curtain("27517f")
ARC=curved_glass("26598b")
CROWN=curved_glass("334f71")
EDGE=metal("b5cbd7")
RIM=washed("f0f0f0")
BLUE=metal("7ba0b6")
SHADE="294668"
TINT=glass("51667d")
BASE=ashlar("d9bea4")
PLEAT="3b6085"
ROOF="8292a2"
LIGHT=lit("bfdeff")


def quarter(p,i):
    x,y=p
    return [(x,y),(-y,x),(-x,-y),(y,-x)][i%4]


def shape(half,d,bow,corner,n=8):
    side=[(half*(2*i/n-1),-d+bow*(2*i/n-1)**2) for i in range(n+1)]
    return [quarter(p,i) for i in range(4) for p in side+corner]


def tier(m,ring,z,h,count,paint,side_n):
    walls=m.walls(ring)
    m.cap(ring,h,ROOF)
    for i,w in enumerate(walls):
        j=i%(len(ring)//4)
        body=paint if j<side_n else GLASS
        w.panel(w.length/2,z,w.length,h-z,body,0)
        if j>=side_n:
            w.box(0,z-.09,.265,.39,h-z+1.12,EDGE,.116)
            if m.detail:
                w.panel(.38*w.length,z,.087,h-z,BLUE,.065)
                w.panel(.72*w.length,z,.087,h-z,BLUE,.065)
        else:
            w.box(0,z,.164,.21,h-z+.21,BLUE,.064)
            if m.detail:w.panel(w.length*.5,z,.083,h-z,EDGE,.123)
        if m.detail and z>120:
            for k in (0,w.length/2):
                w.box(k,h+.11,.076,.083,1.08,EDGE,.076)
            w.box(w.length/2,h+1.16,w.length+.02,.104,.108,RIM,.085)
    m.edge(ring,h,.225,EDGE,5)
    if m.detail:
        ribbon(m,ring,ring,z,h,count,PLEAT if z<120 else EDGE,.16,.064)
        for w in walls:
            if z>120:w.panel(w.length*.5,h-.23,w.length,.13,LIGHT,.12)


def crown(m):
    n=36 if m.detail else 16
    m.column(0,0,153.62,16.31,6.47,CROWN,n,cap=ROOF)
    ring=circle(0,0,16.29,n)
    m.edge(ring,159.98,.31,RIM)
    m.edge(ring,159.31,.16,EDGE)
    m.edge(ring,154.23,.14,EDGE)
    m.column(0,0,160.02,3.16,11.62,EDGE,18,2.44)
    m.column(0,0,160.29,3.24,.59,RIM,18)
    m.column(0,0,168.35,2.78,1.64,RIM,18)
    if m.detail:
        fins(m,ring,ring,153.62,160.53,EDGE,.125)
        for a in range(4):
            m.box(*quarter((0,9.86),a),160.08,8.91,3.88,1.36,"a9b1b1",pi*a/2)
    for j in range(8):
        a=tau*j/8
        def p(r,h,offset=0):
            return (r*cos(a)-offset*sin(a),r*sin(a)+offset*cos(a),h)
        # An elliptical arch. The radial struts below leave the sky visible.
        length=13 if m.detail else 7
        for s in (-.46,.46):
            curve=[]
            for k in range(length+1):
                t=k*pi*.5/length
                point=p(16.24*cos(t),159.74+11.92*sin(t),s)
                curve.append(point)
                if m.detail and k%2 and k<length-2:
                    m.beam(p(16.24*(1-(k-1)/(length-2)),160.22),point,.148,EDGE,5)
            m.rail(curve,.358,RIM,6)
            m.beam(p(16.24,153.41,s),curve[0],.209,EDGE,5)
        m.light(*p(15.8,160.99),8.62,"acdfff",True)
        if j%2:
            m.beam(p(3.01,169.61),p(3.32,173.42),.182,EDGE,5)
    m.column(0,0,171.64,.18,5.61,EDGE,7,.08)
    m.light(0,0,177.31,3.02,"ff6240",True)


def build(m):
    outer=shape(12.84,26.77,1.61,[(12.84,-22.29),(15.7,-22.29),(15.7,-19.27),
                                  (19.27,-19.27),(19.27,-15.7),(22.29,-15.7),(22.29,-12.84)])
    mid=shape(12.86,23.94,1.86,[(12.86,-19.06),(15.93,-19.06),(15.93,-16.86),
                                (16.86,-16.86),(16.86,-15.93),(19.06,-15.93),(19.06,-12.86)])
    high=shape(12.42,20.57,4.31,[(16.69,-16.69)])
    podium=scale(outer,1.027)
    m.prism(podium,-1.22,22.83,BASE,cap=ROOF)
    m.edge(podium,22.67,.29,BASE)
    if m.detail:
        for w in m.walls(podium):
            w.panel(w.length/2,.21,w.length*.91,4.66,warm("4d5c67"))
            for z in (5.92,10.17,14.42,18.67):
                w.panel(w.length*.5,z,w.length*.77,3.39,TINT,.057)
                w.panel(w.length*.5,z,.08,3.44,EDGE,.12)
            w.box(.15,4.98,.465,.51,18.76,BASE,.11)
    tier(m,outer,22.81,136.91,28,ARC,8)
    # Individual corner fins terminate half a tier above the wide faces.
    for i in range(4):
        a=outer[i*16+8:i*16+16]+[outer[(i*16+16)%64]]
        b=[quarter((12.84,-17.8),i),quarter((17.8,-12.84),i)]
        rim=a+b[::-1]
        m.prism(rim,136.83,140.83,GLASS,cap=ROOF)
        m.edge(rim,140.87,.174,EDGE)
        for u,v in a:
            m.column(u,v,136.83,.185,5.11,EDGE,6)
    tier(m,mid,136.96,145.47,2,ARC,8)
    tier(m,high,145.54,153.71,2,ARC,8)
    crown(m)
