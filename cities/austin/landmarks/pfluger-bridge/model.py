"""James D. Pfluger Pedestrian Bridge · Austin, Texas."""
from math import atan2, cos, hypot, pi, sin
from art import along, ashlar, metal
from details import bench, lamp, shrub
from bridges import girder

PLACE = {'name': 'James D. Pfluger Pedestrian Bridge',
 'at': [-97.75579101, 30.26560667],
 'angle': -34.11,
 'group': 'bridge',
 'order': 48,
 'view': [0, 0, 8, 17.514, 58, -30.89],
 'detail': 115,
 'anchor': [2, 2, 13],
 'clear': [[3, -6, 13, 128],
           [-11, -103, 12, 42],
           [12, -104, 10, 42],
           [-15, 95, 8, 56],
           [4, 68, 31, 41]]}


def build(m):
    from bridges import sweep as walkway
    rust=metal("904929")
    rail=metal("653d31")
    stone=ashlar("c2b8a9")
    paving="dfceb3"
    def route(path,heavy=True):
        walkway(m,path,1.26 if heavy else .68,rust,paving,False,False,.23)
        for side in (-1,1):
            last=None
            for j,(x,y,z,w) in enumerate(path):
                a,b=path[max(j-1,0)],path[min(j+1,len(path)-1)]
                t=atan2(b[1]-a[1],b[0]-a[0])
                tip=(x-side*(w/2-.13)*sin(t),y+side*(w/2-.13)*cos(t),z+1.24)
                if last:
                    girder(m,last,tip,.123,.163,rail)
                    if m.detail:
                        m.wire((*last[:2],last[2]-.52),(*tip[:2],tip[2]-.52),.051,rail)
                        n=max(1,round(hypot(tip[0]-last[0],tip[1]-last[1])/2.34))
                        for i in range(n):
                            px,py,pz=along(last,tip,i/n)
                            m.box(px,py,pz-1.22,.12,.12,1.2,rail)
                last=tip
    def pier(x,y,z,r=1.41):
        m.column(x,y,-2.8,r,z+.8,stone,9,.84*r)
        m.column(x,y,z-2.1,r*.85,1.44,stone,9,r*1.72)
    # Two diverging approaches and a wide promenade over the lake.
    path=[(-20,-128,5.64,6.3),(-12,-110,6.7,6.4),(-6.3,-94,7.71,6.3),(-2.2,-76,8.66,6.2),
          (2.9,-61,8.87,10.7),(3.1,-43,9,11.8),(4,-20,9.13,12.84),
          (4.5,1,9.31,11.22),(4.5,16,9.44,10.67),(4.28,27,9.53,12.41),
          (.9,39,9.63,8.73),(-4.57,55,9.87,6.4),(-9.68,70,10.11,6.37),
          (-13.71,85,10.23,6.05),(-17,103,9.63,5.8),(-20,129,7.91,5.85),(-21.6,149,5.45,5.8)]
    route(path)
    route([(19.46,-120,5.38,7.1),(13.59,-102,6.67,6.7),(9.5,-86,7.7,6.9),
           (6.85,-74,8.5,6.6),(5.71,-61.6,8.84,5.5)])
    for x,y,z in [(-11,-108,6.96),(13,-102,6.7),(1.8,-72,8.64),(3.3,-42,9),
                  (4.6,-10,9.21),(4.5,21,9.48),(-3.8,52,9.86),(-11.3,76,10.21),
                  (-18,112,9.1),(-20,132,7.62)]:
        pier(x,y,z)
        if m.detail:
            m.box(x,y,z-1.93,8 if -60<y<38 else 5.1,1.36,.9,stone)
    # Enter tangentially and descend just short of two revolutions.
    n=54 if m.detail else 24
    loop=[]
    for i in range(n+1):
        t=i/n
        a=-.83+t*3.68*pi
        loop.append((4.1+12.12*cos(a),77.65+12.12*sin(a),9.95-7.36*t,4.46))
    route([(7.35,27.1,9.52,6.64),(11.61,43,9.73,6.6),(16.78,62,10.02,6.44),
           (14.1,65.7,9.99,5.27)]+loop,False)
    for j in range(6):
        x,y,z,_=loop[round(j*n/11)]
        pier(x,y,z,.72)
    pier(12.6,47,9.74,.98)
    pier(16,62,10,.96)
    with m.drape():
        for j in range(8):
            m.tree(4+5*cos(j*2.4),77+5*sin(j*2.4),.08,4+j%4,"oak")
    for y in range(-56,28,14):
        z=9.3+.007*y
        if m.detail:
            for side in (-1,1):
                x=3.86+4.47*side
                m.box(x,y,z,1.03,3.87,.55,stone,top="708241")
                shrub(m,x,y,z+.5,.64)
                bench(m,x-.12*side,y+3.58,z+.07,2.26,pi/2)
                if side>0:
                    lamp(m,x,y+6,z,3.59,"623f29")
        m.light(2,y+1,z+3,8.7,"ffcb87")
    for x,y,z in ((-10,-102,7.06),(13,-99,7.6),(-6,61,10),(-17,106,9.6),(15,70,10)):
        m.light(x,y,z+1.4,10,"ffe7a8",True)
