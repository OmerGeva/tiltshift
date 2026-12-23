"""Pease Park Treehouse · Austin, Texas."""
from math import cos, pi, sin, sqrt, tau
from art import ashlar, metal, setts
from details import shrub, visitor
from bridges import girder

PLACE = {'name': 'Pease Park Treehouse',
 'at': [-97.75275195, 30.28226021],
 'angle': -36,
 'group': 'attraction',
 'order': 45,
 'view': [-2.88, -2.34, 4.92, 20.364, 49, -5],
 'detail': 67,
 'anchor': [0, 0, 10.23],
 'clear': [[0, 0, 21.8, 20], [-12, -9, 11, 19]]}


def build(m):
    rust=metal("985a38")
    iron=metal("604b3b")
    bronze="a87344"
    wood="b98755"
    cream=ashlar("e0cdaa")
    m.column(0,0,-1.73,5.21,2.38,cream,32,cap=setts("d5b68c"))
    m.column(0,0,.65,4.26,.08,"c8a87a",30)
    # Meridians pass over the net ring and stop around the open oculus.
    n=24 if m.detail else 16
    profile=[(.64,4.33),(2.08,5.42),(3.19,5.92),(4.62,6.17),(5.96,6.01),
             (7.13,5.61),(8.22,4.89),(9.15,3.92),(9.81,2.73)]
    def pt(a,j,extra=0):
        z,r=profile[j]
        return ((r+extra)*cos(a),(r+extra)*sin(a),z)
    def gap(a):
        return cos(a+.22)>.952 or cos(a-3.09)>.947
    for i in range(n):
        a,b=tau*i/n,tau*(i+1)/n
        for j in range(len(profile)-1):
            if gap(a) and ((j<2 and cos(a)>0) or (3<=j<5 and cos(a)<0)):
                continue
            girder(m,pt(a,j),pt(a,j+1),.115,.175,rust)
            if m.detail:
                for k in (1,2,3):
                    theta=a+(b-a)*k/4
                    if gap(theta) and (2<=j<5 or j<2):
                        continue
                    m.wire(pt(theta,j,.114),pt(theta+.046*(-1)**j,j+1,.114),.029,bronze)
                if j in (1,5,6):
                    m.wire(pt(a,j,.14),pt(b,j+1,.14),.039,iron)
        for j in (0,2,3,4,6,8):
            if j==4 and gap(a) and cos(a)<0:
                continue
            m.wire(pt(a,j),pt(b,j),.093 if j in (3,8) else .061,iron)
        # Walking ring with a clear view through to the lower level.
        w=5.99
        edge=[(r*cos(theta),r*sin(theta)) for r,theta in
              [(3.85,a),(w,a),(w,b),(3.85,b)]]
        m.prism(edge,4.23,4.62,iron,cap=wood,bottom=True)
        if i%2==0 and not gap(a):
            m.box(3.82*cos(a),3.82*sin(a),.74,1.39,.8,.54,cream,a+pi/2,top="f5deb8")
        if m.detail and i%2==0:
            x,y,z=pt(a,7)
            m.light(x,y,z,3.8,"ffd270",True)
    if m.detail:
        for i in range(-19,20):
            u=i*.19
            d=sqrt(3.87**2-u**2)
            z=4.62-.55*(1-u*u/(3.87**2))
            for sign in (-1,1):
                m.wire((u,0,z),(u,sign*d,4.62),.022,"c4ab7e")
                m.wire((0,u,z),(sign*d,u,4.62),.022,"c4ab7e")
        for i in range(8):
            a=i*tau/8
            m.light(4.81*cos(a),4.81*sin(a),4.19,3.48,"ffcc80")
        visitor(m,4.67,-.5,4.62,4,1.58)
        visitor(m,4.84,.38,4.62,1,.71)
    # Two landings connect the upper door with the hillside.
    from bridges import sweep as walkway
    path=[(-5.5,.19,4.62,2.06),(-8.37,.32,4.62,2.06),(-11.54,-3.84,4.3,2.06),
          (-14.18,-12.31,3.47,2.06),(-17.22,-18.2,2.84,2.06)]
    walkway(m,path,.23,"905f3e","bd926c","514539",False,side=.125)
    for x,y,z,_ in path[1:]:
        m.column(x,y,-.62,.21,z+.41,iron,8)
    for x,y,h in [(-9.91,4.64,5.27),(-6.5,-10.21,5.14),(4.7,10.92,7.2),(8.13,4.5,7.2),
                  (-9.31,-8.26,8.3),(-18.9,-8,10.1),(-13,4.8,11.05),(12.1,-3.38,4.5)]:
        with m.drape():
            m.tree(x,y,.17,h,"oak")
            if m.detail:
                for j in range(3):
                    shrub(m,x+.8*cos(2.1*j),y+1.37*sin(2.1*j),.19,.78+.11*j,"588843")
