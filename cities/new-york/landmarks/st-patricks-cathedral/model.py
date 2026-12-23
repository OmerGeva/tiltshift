"""Twin octagonal spires, a rose window and a copper ridge on Fifth Avenue."""
from math import cos, pi, sin, tau
from art import ashlar, brass, circle, glass, metal, rectangle, warm, washed

PLACE = dict(name="St. Patrick’s Cathedral", at=[-73.9761292, 40.75850258], angle=-28.475,
             group="landmark", order=91, detail=71, view=[-26, 0, 43, 17.68, 50.0, 75],
             anchor=[-26, 0, 100.6], replace=[[-6.49, 0.01, 9, 9]])

SITE = [(-58.6, 19.3), (-58.6, -18.9), (-15.7, -18.9), (-15.7, -23.0), (14.9, -23.0), (14.9,
        -18.7), (36.1, -18.7), (36.1, -13.0), (41.5, -11.9), (43.4, -9.3), (43.0, -5.7), (55.6,
        -5.7), (58.5, -2.9), (58.6, 1.8), (55.8, 4.9), (43.1, 4.9), (43.7, 8.3), (41.8, 11.1),
        (36.3, 12.1), (36.3, 18.2), (15.5, 18.2), (15.5, 23.0), (-15.4, 23.0), (-15.4, 19.3)]


STONE = ashlar("eee5d1")
IVORY = washed("f6e6b8")
PANE = glass("4c657b")
COPPER = metal("779c99")


def lancet(w,x,z,width,h):
    w.panel(x,z,width,h-width*.84,PANE,.098)
    top = z+h-width*.84
    w.model.tri(w.pt(x-width/2,top,.098),w.pt(x+width/2,top,.098),w.pt(x,z+h,.098),PANE)
    if w.model.detail:
        w.panel(x,z,.145,h,STONE,.15)
        w.model.rail([w.pt(x-width/2,top,.19),w.pt(x,z+h,.19),
                      w.pt(x+width/2,top,.19)],.17,IVORY,4)


def needle(m,x,y,z,h):
    m.column(x,y,z,.84,h*.34,STONE,6,.76,cap=False)
    m.column(x,y,z+h*.34,.76,h*.66,IVORY,6,.04)


def steeple(m,y):
    x = -51.6
    plan = rectangle(x,y,14,13.1)
    m.prism(plan,10,42,STONE,"c1baa6")
    for w in m.walls(plan):
        for j in (-1,1):
            lancet(w,w.length/2+2.15*j,17,3.04,19)
        w.box(.73,10,1.42,1.54,32,STONE,.37)
    for u,v in plan:
        needle(m,u,v,41.8,11.8)
    ring = circle(x,y,6.9,8,pi/8)
    m.prism(ring,42,58,STONE,"c8c3b4")
    for w in m.walls(ring):
        lancet(w,w.length/2,44,2.98,12)
    m.edge(ring,57.6,.63,IVORY,5)
    m.column(x,y,58,6.7,40.6,STONE,8,.28,phase=pi/8)
    for u,v in ring:
        needle(m,u,v,57.7,8.4)
        m.beam((u,v,58),(x,y,98.4),.28,IVORY,4)
    m.column(x,y,98.6,.16,2,brass("deb16c"),6)
    m.beam((x,y-.62,99.9),(x,y+.62,99.9),.13,brass("deb16c"),5)


def build(m):
    m.prism(SITE,-3.4,10,STONE,"b4ab94")
    wings = rectangle(-9,0,90,35.6)
    m.prism(wings,10,21,STONE,COPPER)
    for w in m.walls(wings)[::2]:
        for j in range(14):
            u = (j+.5)*w.length/14
            lancet(w,u,10.2,3.4,9.6)
            w.box(u-2.6,5,1.62,2.6,19,STONE,.22)
            needle(m,*w.xy(u-2.6,.22),24,7)
            m.beam(w.pt(u-2.6,23), w.pt(u-2.6,31,-9),.75,STONE,5)
    for w,d in [(89,16.8),(17.2,45.2)]:
        plan = rectangle(-10 if w>40 else 0,0,w,d)
        m.prism(plan,10,33,STONE,cap=False)
        m.prism(plan,33,43.5,COPPER,roof=rectangle(-10 if w>40 else 0,0,
                w if w>40 else .22,d if d>40 else .22))
    for side in (-1,1):
        steeple(m,side*12.28)
    m.column(33,0,10,12.3,18,STONE,14)
    m.column(33,0,28,12.3,12.2,COPPER,14,1.1)
    m.box(46,0,10,21,10,12,STONE,top=COPPER,bottom=False)
    west = m.wall((-58.72,6),(-58.72,-6))
    west.panel(6,9.9,12,24,STONE,0)
    west.arch(6,1,7.3,14,warm("634b3e"),.11,12)
    # A radial stone pattern with a dark glass backing.
    for i in range(24):
        def at(j,r,out):
            a = tau*j/24
            return west.pt(6+cos(a)*r,25+sin(a)*r,out)
        m.tri(west.pt(6,25,.12),at(i,4.6,.12),at(i+1,4.6,.12),PANE)
        m.beam(at(i,4.6,.25),at(i+1,4.6,.25),.31,IVORY,4)
        if m.detail:
            m.beam(at(i,1,.21),at(i,4.6,.21),.125,IVORY,4)
