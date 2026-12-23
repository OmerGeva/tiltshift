"""Curving precast bays and an elevated garden on Hoyt Street."""
from math import pi,cos,sin
from art import (curtain, glass, masonry, metal, pavers, turf, washed, window,
                 warm, scale, along)
from architecture import outline
from details import planter, shrub

PLACE = dict(name="11 Hoyt", at=[-73.98496118,40.68979835], angle=-27,
             order=34, group="tower", view=[2,0,90,17.33,51,38],
             anchor=[5,-1,189], replace=[[0,0,13,13]], detail=61)
SITE = [(-43.2,-34.1),(41.9,-34.2),(42.4,35.1),(-34.5,34.3),
        (-34.6,28.1),(-42.8,28.2)]
PLAN = outline([(-3.7,-27.7),(13.8,-27.7),(21.15,21.12),(-8.33,21.12)],1.95)
WHITE = "f8f4e8"
CAP = washed("fff2d9")
TINT = curtain("3f617a")
RIB = metal("d4cfc0")


def garden(m):
    m.prism(SITE,-3.8,9.1,masonry("af7760"),pavers("dfd5c1"))
    m.edge(SITE,9.1,.24,CAP,4)
    for w in m.walls(SITE):
        if w.length<12:
            continue
        n = round(w.length/4)
        for j in range(n):
            w.arch((j+.5)*w.length/n,.68,w.length/n*.78,6.93,warm("456075"),.181,7)
    # Narrow looping paths divide the two sides of the private park.
    for x,y,rx,ry in [(-24.6,9.7,13.12,16.9),(-25.4,-16.96,12.85,7.85),
                      (30.66,-14.65,7.5,13.86),(29.66,13.25,6.71,8.99)]:
        ring = [(x+rx*cos(i*pi/10),y+ry*sin(i*pi/10)) for i in range(20)]
        m.prism(ring,9.1,9.56,turf("75ac6c"))
        for i in [1,4,7,10,15,17]:
            u,v = along(ring[i],(x,y),.23)
            m.tree(u,v,9.59,4.4+i%4,"oak")
        if m.detail:
            m.edge(ring,9.57,.214,"f1dfca",4)
            for i in [2,6,9,12,16]:
                shrub(m,*along(ring[i],(x,y),.245),9.56,1.35)
    m.box(-20,-2,9.03,6,12,.6,pavers("e7dcc7"),bottom=False)


def scallop(w, start, width, z, h, side, strength):
    # Fan out the concrete reveal on one side of each projecting bay.
    m = w.model
    u = start+width*.5
    t = .22+strength
    segments = [(-.5,.175),(-.23,t*.86),(.12,t),(.5,t)]
    if side:
        segments = [(-a,b) for a,b in reversed(segments)]
    for j,((a,r),(b,s)) in enumerate(zip(segments,segments[1:])):
        l,u2 = u+a*width,u+b*width
        def pane(lo,hi,tint):
            m.quad(w.pt(l,lo,r),w.pt(u2,lo,s),w.pt(u2,hi,s),w.pt(l,hi,r),tint)
        pane(z,z+.55,WHITE)
        pane(z+.55,z+h,WHITE if j==(2 if side else 0) else TINT)
        for a2,tint in [(z, RIB),(z+h,WHITE)]:
            m.quad(w.pt(l,a2,r),w.pt(u2,a2,s),w.pt(u2,a2,.04),w.pt(l,a2,.04),tint)
    x = start if side else start+width
    m.quad(w.pt(x,z,.03),w.pt(x,z,t),w.pt(x,z+h,t),w.pt(x,z+h,.03),WHITE)


def build(m):
    garden(m)
    z,top = 9.1,183.16
    m.prism(PLAN,z,top,TINT,"c1c7ca")
    dh = (top-z)/53
    for i,w in enumerate(m.walls(PLAN)):
        n = max(1,round(w.length/3.45))
        step = w.length/n
        for j in range(n):
            w.panel(j*step,z,.67,top-z,WHITE,.097)
        for j in range(53):
            if m.detail or j%2==0:
                w.panel(w.length/2,z+j*dh,w.length,.68,WHITE,.068)
        if n<4:
            continue
        # Scallops read in diagonals. Keep their projected position fixed
        # across distance, omitting the individual folds in the small mesh.
        for col in range(n):
            for level in range(0,52):
                phase = (level+col*(3 if i%4 else -3)+i*2)%19
                if phase>=6:
                    continue
                x = col*step+.16
                y = z+level*dh+.018
                if m.detail:
                    scallop(w,x,step-.32,y,dh-.036,col%2,1.095*sin((phase+1)*pi/7))
                elif phase==0:
                    w.panel(x+.39,y,.62,min(top-y,6*dh),WHITE,.31)
        w.box(w.length*.5,top-.13,w.length,.59,.91,CAP,.27)
    roof = scale(PLAN,.79,5,-1)
    m.prism(roof,top,188.98,metal("b1bac0"),"dee1da")
    if m.detail:
        for j in range(3):
            m.box(5,-11+9*j,188.95,7.6,6.8,.34,RIB,bottom=False)
            m.column(5,-11+9*j,189.29,2.44,.41,"748693",16)
        for x,y in [(-31,-29),(-39,25),(37,19),(37,-29)]:
            m.light(x,y,11.2,10.2,"ffd079")
