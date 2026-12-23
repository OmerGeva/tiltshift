"""Moonlight Tower at West 15th and San Antonio · Austin, Texas."""
from math import pi
from art import along, ashlar, circle, edges, lit, metal
from details import lamp

PLACE = {'name': 'Moonlight Tower at West 15th and San Antonio',
 'at': [-97.74420622, 30.27812752],
 'angle': -17.3,
 'group': 'attraction',
 'order': 100,
 'view': [0, 0.21, 23.81, 19.745, 56, -134.7],
 'detail': 113,
 'anchor': [0, 0, 45.34],
 'clear': [[0, 0, 3.62, 4.24]]}


def build(m):
    iron=metal("43515a")
    grey=metal("70828a")
    bright=metal("b5c3c4")
    edge="273c45"
    stone=ashlar("c6baa3")
    lamp=lit("f9fbe2")
    # A single pedestal opens out into three rails, with the service lift at the centre.
    m.column(0,0,-.44,.88,.72,stone,12,upper=.76)
    m.column(0,0,.28,.58,.34,iron,12,upper=.48)
    m.column(0,0,.62,.314,2.69,grey,10,upper=.22)
    for z,r,h in [(.7,.37,.17),(2.79,.31,.16),(3.09,.41,.24)]:
        m.column(0,0,z,r,h,iron,9)
    phase=pi/6
    lower=4.141
    rise=2.52095
    def corner(j):
        return circle(0,0,1.052-.017*j,3,phase)
    for p in corner(0):
        m.beam((0,0,3.16),(*p,lower),.107,grey,5)
    m.column(0,0,lower-.14,1.11,.16,iron,3,phase=phase)
    for i in range(14):
        z=lower+i*rise
        bot,upper=corner(i),corner(i+1)
        for j,((a,b),(p,q)) in enumerate(zip(edges(bot),edges(upper))):
            m.beam((*a,z),(*p,z+rise),.073 if i<10 else .064,grey,5 if m.detail else 3)
            m.wire((*p,z+rise),(*q,z+rise),.065,iron)
            m.wire((*a,z),(*q,z+rise),.036,edge)
            m.wire((*b,z),(*p,z+rise),.036,grey)
            if m.detail:
                m.column(*p,z+rise-.084,.13,.168,iron,6)
                if j==0:
                    m.wire((*along(a,b,.15),z+.12),(*along(p,q,.15),z+rise-.12),.022,bright)
    upper=lower+14*rise
    for p in corner(14):
        m.beam((*p,upper),(*p,42.47),.074,grey,5)
        m.wire((*p,upper),(0,0,42.37),.061,iron)
    for side in (-1,1):
        m.wire((.24*side,0,lower),(.24*side,0,42.64),.037,grey)
    if m.detail:
        m.box(0,0,5.43,.62,.81,.13,edge)
        m.box(0,-.29,5.58,.46,.24,.54,grey)
        m.column(0,0,6.14,.35,.17,iron,8)
        for j in range(4):
            a,b=corner(0)[:2]
            m.wire((*along(a,b,.26),4.41+.41*j),(*along(a,b,.66),4.41+.41*j),.036,bright)
    # A lower inspection landing and the guard ring beneath the six light housings.
    for z,r in [(20.11,1.11),(42.39,1.54)]:
        pts=circle(0,0,r,12,phase)
        m.prism(pts,z-.14,z,iron,cap=grey)
        for j,(a,b) in enumerate(edges(pts)):
            m.wire((*a,z+.99),(*b,z+.99),.047,grey)
            if m.detail:
                m.wire((*a,z+.53),(*b,z+.53),.03,iron)
            if not j%2:
                m.beam((*a,z),(*a,z+.99),.042,iron,4)
                m.wire((.51*a[0],.51*a[1],z-.8),(*a,z-.12),.05,iron)
    m.column(0,0,42.39,.14,2.54,grey,8)
    top=circle(0,0,1.59,6,pi/12)
    for a,b in edges(top):
        x,y=a
        m.beam((0,0,44.62),(x,y,44.62),.066,grey,4)
        m.wire((0,0,43.57),(x,y,44.6),.048,iron)
        m.wire((x,y,44.62),(*b,44.62),.044,iron)
        m.column(x,y,44.39,.18,.29,iron,7)
        m.column(x,y,44.74,.41,.26,grey,10,upper=.124)
        m.column(x,y,44.64,.42,.13,bright,10)
        if m.detail:
            m.ellipsoid(x,y,44.32,.31,.31,.4,lamp,9,5)
        else:
            m.column(x,y,43.99,.18,.66,lamp,6,upper=.35)
        m.light(x,y,44.26,4.34,"fbffef",True)
    m.light(0,0,42.1,12.19,"d5ebff")
    m.light(0,0,8.1,21.57,"cce1fa")
    # Lightly sagging guys run down to curbside anchors.
    for dx,dy,top in [(-26.32,1.13,3.91),(.42,-26.84,4.31),(.17,38.04,5.56),(21.74,.82,5.42)]:
        m.column(dx,dy,-.89,.157,top+.89,grey,7,upper=.119)
        m.column(dx,dy,top-.25,.218,.31,iron,7)
        for j in (5,9,14):
            if not m.detail and j==9:
                continue
            a=max(corner(j),key=lambda p:p[0]*dx+p[1]*dy)
            start=(*a,lower+j*rise)
            finish=(dx,dy,top)
            n=5 if m.detail else 2
            def knot(k):
                t=k/n
                x,y,z=along(start,finish,t)
                return (x,y,z-.72*t*(1-t))
            for k in range(n):
                m.wire(knot(k),knot(k+1),.027,iron)
