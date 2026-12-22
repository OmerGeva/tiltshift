"""Domino's two construction sites in December 2026. The western face
looks down on the river path. The tower crane is stationary.
"""
from math import sin, cos, pi, tau
from art import rectangle, metal, glass, lit, curved_glass, curtain

PLACE = dict(name="280 Kent Avenue · construction", at=[-73.96702294,40.71527283],
             angle=-18.85, order=27, anchor=[0,21,149],
             view=[-1,16,83,16.66,57,57], detail=85,
             replace=[[0,0,29,34]])
SLAB = "eddfcf"
SUN = "f9f2e6"
BLUE = curtain("597985")
RAIL = curved_glass("a4c0cb")
POST = "bcae9c"
SAFETY = "ed8241"
TRUSS = metal("eaa535")
CY = 20.25


def plate(m,z,k):
    rim = rectangle(0,CY,56.8,24.1)
    openings = []
    if m.detail:
        for s in (-1,1):
            for j in range(6):
                x = (j-2.5)*8.39 + (-1)**k*2.05
                y = CY + 10.94*s
                ring = [(x+2.51*cos(i*tau/12),y+.79*sin(i*tau/12)) for i in range(12)]
                openings.append(ring)
                m.sides(ring,z,ring,z+.26,POST)
    m.sides(rim,z,rim,z+.26,SUN)
    m.cap(rim,z+.26,SLAB,openings)
    if m.detail:
        m.cap(rim,z,POST,openings)
    if k<19:
        for s in (-1,1):
            # Curved guards wrap around the skylights in the balcony.
            line=[]
            if m.detail:
                for h in openings:
                    if (h[0][1]-CY)*s>0:
                        line.extend(h[(i*s)%12] for i in range(6,13))
            line = [(-28.29,CY+11.93*s),*line,(28.29,CY+11.93*s)]
            for a,b in zip(line,line[1:]):
                m.quad((*a,z+.27),(*b,z+.27),(*b,z+1.26),(*a,z+1.26),RAIL)
            m.box(s*28.26,CY,z+.26,.09,23.8,1.01,RAIL)
    elif k>=37:
        m.sides(rim,z+.26,rim,z+1.39,SAFETY)
    elif m.detail:
        for s in (-1,1):
            m.box(0,CY+s*11.88,z+1.11,56.4,.08,.21,SAFETY)


def crane(m):
    x,y=-30,7
    if m.detail:
        for s in (-1,1):
            for t in (-1,1):
                m.box(x+s,y+t,-1,.25,.25,161,TRUSS)
            for i in range(40):
                z=i*4
                a=(-1)**i
                m.wire((x+s,y+a,z),(x+s,y-a,z+4),.099,TRUSS)
                m.wire((x+a,y+s,z),(x-a,y+s,z+4),.099,TRUSS)
        for z in (43,85,119,141):
            m.beam((x,y,z),(-25,12,z),.38,TRUSS)
    else:
        m.box(x,y,-1,1.57,1.57,161,TRUSS)
    m.box(x,y,160,4.6,3,2.6,TRUSS)
    m.box(x+1.26,y-1.74,161,1.64,1.4,2.3,glass("506473"))
    m.box(x-8,y,158.3,5.5,3.15,3.77,"938a80")
    m.box(x-4,y,162.6,15,2.37,1.3,TRUSS)
    root=(x+2,y,164)
    tip=(x+33,y,189)
    m.beam(root,tip,.72,TRUSS,4,.41)
    for s in (-1,1):
        peak=(x-3,y+s*.54,171)
        m.beam((x-7,y+s*.54,163.8),peak,.26,TRUSS)
        m.beam(root,peak,.22,TRUSS)
        m.wire(peak,tip,.085,"5d534a")
    m.wire(tip,(tip[0],y,157),.065,"5d534a")
    m.box(tip[0],y,156,.65,.65,1,TRUSS)
    m.column(*tip,.25,.5,lit("ff7036"),6)


def build(m):
    m.box(0,-.22,-4,57.6,66.3,4.3,"9d9489")
    # Three levels of the common podium plus the ground floor.
    for j in range(1,5):
        z=j*4.32
        m.box(0,-.22,z,57.3,65.8,.34,SLAB,top="c9bfb3")
    for x in range(-24,25,8):
        for y in (-29,-20,-12,-4,4,13,20,28):
            m.box(x,y,.3,.87,.89,16.98,POST,bottom=False)
    if m.detail:
        for y in (-32,31):
            line=[(-28+i*1.42,y+.76*sin(i*pi/4)) for i in range(40)]
            for a,b in zip(line,line[1:]):
                for j in range(3):
                    z=j*4.32+.4
                    m.quad((*a,z),(*b,z),(*b,z+3.93),(*a,z+3.93),curved_glass("4e6b77"))
        for i in range(5):
            m.box(21-i*8,-19,17.62,6.82,2.24,1.6,metal("858689"))
    top=17.62+37*3.53
    m.box(0,CY,17.62,52.35,19.62,19*3.53,BLUE,top=False,bottom=False)
    m.box(1,CY,17.62+19*3.53,18.3,10.1,18*3.53+3,"b5aea1",top=SLAB,bottom=False)
    for s in (-1,1):
        for i in range(-4,5):
            x=i*6.33
            m.box(x,CY+9.44*s,17.62+19*3.53,.64,.62,18*3.53,SLAB,bottom=False)
            if m.detail:
                m.box(x,CY+9.84*s,17.62,.17,.12,19*3.53,metal("bcb9b1"))
    for k in range(1,38):
        plate(m,17.62+k*3.53,k)
    m.box(0,CY,top-4.5,57.23,24.51,4.14,"e88841",top=False,bottom=False)
    for i in range(8):
        m.box(-24+i*7,CY-10,top+.26,.28,.28,1.84,metal("8d7360"))
    for y in (30,-32):
        for x in (-24,0,24):
            m.light(x,y,3,9,"ffd391")
    crane(m)
