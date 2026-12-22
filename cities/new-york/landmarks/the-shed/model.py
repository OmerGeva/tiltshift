"""The Shed with the shell extended. Quilted bays, six bogies, exposed
rails, glass gallery and loading doors. Dimensions are in metres.
"""
from math import sin,cos,pi
from art import along, edges, rectangle, glass, curtain, washed, glow, metal, lit, warm, ceramic
from architecture import fins, ribbon
from skyline import SILVER, CHARCOAL, GLINT

PLACE=dict(name="The Shed",at=[-74.00263041,40.75327401],angle=-29,
           order=22,detail=90,group="museum",replace=[[-15,0,73,47.8]],
           view=[19,0,19.5,19.46,56,-139],frame=840)
BONE=metal("f5f4ea")
CANVAS=metal("e4e7e3")
SLATE=metal("738598")
DARK=glass("334758")
SEAM="c2d0d1"
LAMP=glow("fff4c6")


def cushion(w,p,q,r,j):
    """Build a small convex cushion inside the three fixed frame rails."""
    m=w.model
    middle=along(along(p,q,.5),r,1/3)
    tint=CANVAS if j%4 else metal("c9dadb")
    abc=[p,q,r]
    def pt(a,t=0):
        s,z=along(a,middle,t)
        return w.pt(s,z,.04+.74*(t**.53))
    n=3 if m.detail else 1
    for i,(a,b) in enumerate(edges(abc)):
        for step in range(n):
            left,right=step/n,(step+1)/n
            if step==n-1:
                m.tri(pt(a,left),pt(b,left),pt(a,1),tint)
            else:
                m.quad(pt(a,left),pt(b,left),pt(b,right),pt(a,right),tint)
        if m.detail:m.beam(pt(a),pt(b),.093,SEAM,4)


def side(w,n):
    m=w.model
    width=w.length/n
    for j in range(n):
        l,r=width*j,width*(j+1)
        # The mullions of the uppermost panels curve into the roof.
        for i in range(3):
            z=8.56+i*8.55
            a,b,c,d=(l,z),(r,z),(r,z+8.55),(l,z+8.55)
            if j%2:a,b,c,d=b,c,d,a
            cushion(w,a,b,c,i+j)
            cushion(w,c,d,a,i+j+1)
        if m.detail:
            p=w.pt(l,9.47,.93)
            m.light(*p,7.45,"ffefa5")
            if j%2:m.light(*w.pt(l,26.91,1.63),12.6,"fff4cb")
    if not m.detail:
        w.box(w.length*.5,34,w.length,1.5,1.8,BONE,-.6)
        return
    for j in range(n):
        for i in range(6):
            def pt(k,f):
                a=pi*k/12
                return w.pt((j+f)*width,34.21+2.74*sin(a),2.1*cos(a)-2.1)
            m.quad(pt(i,0),pt(i,1),pt(i+1,1),pt(i+1,0),CANVAS)
            m.beam(pt(i,0),pt(i+1,0),.067,SILVER,4)
    w.box(w.length*.5,8.24,w.length,.47,.48,CHARCOAL,.16)


def build(m):
    # The fixed gallery and the glazed hall underneath the travelling roof.
    fixed=rectangle(-20.61,0,42.33,38.48)
    m.prism(fixed,-1.45,29.37,curtain("496e7f"),"bdb8a8")
    if m.detail:
        ribbon(m,fixed,fixed,-.4,29.1,4,CHARCOAL,.98,.18)
        fins(m,fixed,fixed,-1,29.1,CHARCOAL,.153,3.11)
        m.box(-20,3.22,29.37,20.42,28.46,2.24,"71909a",top="bdc1bb",bottom=False)
        for j in range(12):
            m.box(-29.67+1.77*j,3.22,31.58,.14,28.6,.13,SILVER,top="f7f5ee")
    inner=rectangle(19.08,0,38.03,38.53)
    m.prism(inner,-.99,22.52,glass("477486"),"626e75")
    if m.detail:
        for w in m.walls(inner):
            n=round(w.length/2.06)
            for i in range(n):
                w.panel(w.length*(i+.5)/n,-.4,w.length/n-.14,8.5,warm("728880") if i%4==1 else DARK,.12)
            for z in (2.41,5.61):w.panel(w.length*.5,z,w.length,.15,SLATE,.18)
    box=rectangle(20.84,0,43.5,44.32)
    # A small separation lets the lower gallery remain visibly recessed.
    m.box(20.85,0,34.23,39.49,40.31,2.74,"eeebdf",top="f7f3e6")
    for i,w in enumerate(m.walls(box)):
        side(w,9 if i%2 else 8)
        for d in [0,1]:
            m.beam(w.pt(d*w.length,8.12),w.pt(d*w.length,34.37),.39,BONE,7)
        if i%2==1:
            for a,b,f in [(0,7.82,0),(w.length-7.82,w.length,w.length)]:
                cushion(w,(a,8.56),(b,8.56),(f,1.4),1)
        else:
            for f in [0,w.length*.5,w.length]:
                lo,hi=max(f-6.74,0),min(f+6.74,w.length)
                cushion(w,(lo,8.56),(hi,8.56),(f,1.37),1)
                m.beam(w.pt(lo,8.54),w.pt(f,1.38),.48,BONE,6)
                m.beam(w.pt(hi,8.54),w.pt(f,1.38),.48,BONE,6)
                if not m.detail:continue
                w.box(f,1.14,4,1.57,.86,SILVER)
                for dx in (-.91,.91):
                    for r,a,b,t in ((.91,-.45,.51,CHARCOAL),(.68,.49,.59,SILVER),(.35,.58,.67,"4a5b63")):
                        m.beam(w.pt(f+dx,.99,a),w.pt(f+dx,.99,b),r,t,14)
                m.light(*w.pt(f,2.3,1.41),8,"ffe78f")
            if m.detail:
                m.beam(w.pt(-40,.129),w.pt(w.length+2,.129),.13,SLATE,5)
    if not m.detail:return
    for i in range(13):
        m.box(1.4+3.2*i,0,36.97,.09,39.8,.07,"ddd8cc",bottom=False)
    for i in range(9):
        m.light(42.32,-19.6+i*4.83,9.72,8.76,"fff6cb")
