"""Tidal Basin cherry trees along the northwestern shore."""
from math import cos, sin, pi
from art import pavers
from details import bench, lamp

PLACE = dict(
    name='Tidal Basin · Cherry Walk',
    at=[-77.04228672, 38.88639233],
    angle=0,
    group='park',
    order=64,
    detail=62,
    clear=[[0, 13, 172, 27]],
    view=[-2.11, 7.51, 3.79, 17.978, 61, 12],
)


bark = "6f5349"
blooms = ["f8c6d1","ffe7e2","efacbb","ffdada","f5d4df","f4bac5"]
# Mean path centre, starting at the west end of the selected walk.
walk = [(-86,-6.53),(-74,-3.75),(-62,-1.49),(-50,.22),(-38,1.56),(-26,2.27),
        (-14,2.74),(-2,2.96),(10,2.75),(22,2.46),(34,1.99),(46,1.27),
        (58,1.22),(70,1.72),(82,3.77)]


def prunus(m,x,y,k):
    s = [.89,1.04,1.12,.97][k%4]
    side = (1 if k%2 else -1)
    fork = (x+.54*side,y-.23,1.96*s)
    m.beam((x,y,-.16),fork,.39*s,bark,6,.28*s)
    if not m.detail:
        m.ellipsoid(x,y,4.63*s,5.06*s,4.52*s,2.87*s,blooms[k%6],7,4)
        return
    for j in range(5):
        a = (k%3)*.46+j*2*pi/5
        v = s*(2.26+(j%3)*.27)
        dest = (x+v*cos(a),y+v*sin(a),s*(3.71+(j%2)*.85))
        m.beam(fork,dest,.205*s,bark,5,.109*s)
        m.ellipsoid(*dest,2.64*s,2.61*s,2.19*s,blooms[(k+j)%6],7,5)
    m.ellipsoid(x,y,5.97*s,3.31*s,3.25*s,2.09*s,blooms[(k+3)%6],9,5)


def build(m):
    with m.drape():
        for i,((x,y),(u,v)) in enumerate(zip(walk,walk[1:])):
            m.quad((x,y-1.43,.22),(u,v-1.43,.22),(u,v+1.43,.22),(x,y+1.43,.22),
                   pavers("d5c9b6"))
            m.beam((x,y-1.47,.13),(u,v-1.47,.13),.26,"b7aea1",5)
            prunus(m,x+4,y+3.87+.73*(i%3),i)
            if i%3!=1:
                prunus(m,x+9,y+13.71+(i%4),i+1)
            if i%4==1:
                lamp(m,x+10,v+2.43,.23,4.67)
            if m.detail and (i%3==0):
                bench(m,x+9,v+2.39,.17)
