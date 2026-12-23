"""Q2 Stadium · Austin, Texas."""
from math import cos, e, hypot, pi, sin
from art import (
    along, circle, display, edges, glass, lit, metal, pavers, rectangle, seats, turf,
    washed, window,
)
from details import bench
from architecture import arcade, facade

PLACE = {'name': 'Q2 Stadium',
 'at': [-97.71946189, 30.38773667],
 'angle': 20.8,
 'group': 'attraction',
 'order': 12,
 'view': [0, 1, 11, 17.046, 38, -50.8],
 'detail': 146,
 'replace': [[2.71, -0.38, 3, 3]],
 'anchor': [0, 80, 35],
 'clear': [[0, 0, 158, 190]]}


def corners(x,y,w,d,k):
    """Bevel the four corners of a rectangular floor plate."""
    a,b=w/2,d/2
    return [(x+u,y+v) for u,v in [(-a+k,-b),(a-k,-b),(a,-b+k),(a,b-k),
                                   (a-k,b),(-a+k,b),(-a,b-k),(-a,-b+k)]]


def rake(m, near, far, z, h, color, concrete, *, rows=14, aisles=6, base=-3, portals=True, ends=(True, True)):
    """Stepped seating between two concourse edges, with radial aisles."""
    a,b=near
    c,d=far
    tier=seats(color)
    count=rows if m.detail else 1
    def edge(t):
        return along(a,c,t),along(b,d,t)
    for i in range(count):
        s,t=i/count,(i+1)/count
        left,right=edge(s)
        u,v=edge(t)
        low,top=z+s*(h-z),z+t*(h-z)
        if m.detail:
            m.quad((*left,low),(*right,low),(*right,top),(*left,top),tier)
            low=top
        m.quad((*left,low),(*right,low),(*v,top),(*u,top),tier)
    m.quad((*a,base),(*b,base),(*b,z),(*a,z),concrete)
    m.quad((*c,base),(*d,base),(*d,h),(*c,h),concrete)
    # Adjacent sections share the internal divider.
    for show,(p,q) in zip(ends,((a,c),(b,d))):
        if show:
            m.quad((*p,base),(*q,base),(*q,h),(*p,z),concrete)
    if not m.detail or not aisles:
        return
    width=max(hypot(b[0]-a[0],b[1]-a[1]),hypot(d[0]-c[0],d[1]-c[1]))
    for i in range(aisles):
        center=(i+.5)/aisles
        def mark(s,t,w,tint,above):
            def point(k,j):
                p,q=edge(k)
                return (*along(p,q,center+w*j/width),z+k*(h-z)+(h-z)/rows+above)
            m.quad(point(s,-1),point(s,1),point(t,1),point(t,-1),tint)
        mark(0,1,.68,"d5c5ae",.06)
        if portals and i%2==0:
            mark(.57,.7,1.87,"3a3b3a",.12)


def sportlight(m,x,y,z,axis,r=16):
    """A bank of floodlights inset into a canopy or on a stand."""
    m.box(x,y,z,5.39,.63,1.55,"575e64",axis)
    if m.detail:
        for j in range(6):
            u=(j-2.5)*.86
            m.box(x+u*cos(axis),y+u*sin(axis),z+.19,.73,.75,1.17,lit("fff5da"),axis)
    m.light(x,y,z+.64,r,"fff3d6",True)


def soccer(m,z):
    """The playing surface, technical areas and recessed goals."""
    white="f2f6e9"
    def box(x,y,w,d):
        m.cap(rectangle(x,y,w,d),z+.069,white)
    for j in range(14):
        m.cap(rectangle(0,(j-6.5)*7.5,68,7.5),z,turf("588e48" if j%2 else "699c52"))
    for side in (-1,1):
        box(side*34,0,.28,105.2)
        box(0,side*52.5,68.1,.28)
        for w,d in [(40.32,16.5),(18.32,5.5)]:
            for s in (-1,1):
                box(s*w/2,side*(52.5-d/2),.23,d)
            box(0,side*(52.5-d),w,.23)
        m.cap(circle(0,side*41.5,.34,8),z+.074,white)
        for x in (-3.66,3.66):
            m.wire((x,52.5*side,z),(x,52.5*side,z+2.44),.108,white)
            m.wire((x,52.5*side,z+2.44),(x,54.1*side,z),.076,white)
        m.wire((-3.66,52.5*side,z+2.44),(3.66,52.5*side,z+2.44),.13,white)
        if m.detail:
            for j in range(13):
                x=(j-6)*.61
                m.wire((x,52.5*side,z+2.44),(x,54.1*side,z),.047,white)
    box(0,0,68,.24)
    m.cap(circle(0,0,9.27,36),z+.086,white,[circle(0,0,8.98,36)])


def build(m):
    dark=metal("303c41")
    truss=metal("818e92")
    steel=metal("616f73")
    seatslab="9b9c92"
    pale="bac3c4"
    green=washed("4caa4d")
    # The public forecourts turn the corner from the two entrance stairways.
    with m.drape():
        forecourt=corners(0,0,215,248,29)
        m.cap(forecourt,.108,pavers("d8caba"))
        for s in (-1,1):
            for k in range(9):
                y=22*(k-4)
                x=s*(96.5-(k%2)*1.55)
                m.cap(corners(x,y,10.6,15.6,1.6),.2,turf("85a45e"))
                for j in (-1,1):
                    m.tree(x,y+j*4.5,.21,6.8+(k%3)*1.47,"oak")
                if m.detail:
                    bench(m,x-s*6.4,y,.16,3.67,pi/2)
            for j in range(7):
                if j==3:
                    continue
                x=20*(j-3)
                m.cap(corners(x,s*112.6,13.64,11.5,2.54),.21,turf("91ae6c"))
                m.tree(x,s*112.6,.22,7.8,"oak")
                m.light(x-7,s*105,4.6,11,"ffcd8c",True)
            m.cap(rectangle(s*80,0,7.6,150),.18,pavers("9a998c"))
            for j in range(10):
                m.box(0,s*(104-j*.64),-.38,34.1,.67,.66+j*.19,"bdb9af",bottom=False)
    m.box(0,0,-3.2,86.9,121.78,4.9,seatslab,top=turf("4f8546"),bottom=False)
    soccer(m,1.78)
    # Four straight stands and four short returns, leaving the corners open to breezes.
    inner=corners(0,0,79.3,116.4,4.13)
    outer=corners(0,0,130.39,162,13.8)
    for j,(a,b) in enumerate(zip(edges(inner),edges(outer))):
        c="278145" if j%2==0 else "245e45"
        rake(m,a,b,2.81,14.44,c,seatslab,rows=20,aisles=8 if j%2==0 else 2,ends=(False, False))
    # West club and east concourse.
    for s in (-1,1):
        club=rectangle(s*68,0,17,122)
        arcade(m,club,7.37,"8f928b",window("354344"),bay=7.63)
        facade(m,club,7.37,15.64,glass("315a59"),steel,bay=4.16,floors=2,belt=.68,crown=pale)
        rake(m,[(s*59,-59),(s*59,59)],[(s*75,-62),(s*75,62)],16.2,24.58,
             "2a7443",seatslab,rows=12,aisles=9,base=13.64)
        m.box(s*76,0,0,4,119,19.52,dark,bottom=False,top=steel)
        m.box(0,s*87,-3,99,12,19.37,steel,top="838984",bottom=False)
        rake(m,[(-49,s*75),(49,s*75)],[(-53,s*89),(53,s*89)],15.83,21.6,
             "356a46",seatslab,rows=11,aisles=8,base=14.42)
        for j in range(-2,3):
            m.box(21*j,s*94,2.81,12,6.4,11.38,glass("435558"),bottom=False)
        for u in (-1,1):
            m.box(72*s,69*u,0,9.85,10.16,18.81,dark,bottom=False,top="acb5b7")
            for z in (5,9,13,17):
                m.box(72*s,69*u,z,12.8,13.41,.46,pale)
    # Four roof ribbons with a slim translucent inner edge and exposed triangulation.
    outer=rectangle(0,0,166.34,176.64)
    inner=rectangle(0,0,85.09,116.6)
    for j,((a,b),(c,d)) in enumerate(zip(edges(inner),edges(outer))):
        z=29.12 if j%2 else 26.3
        h=33.68 if j%2 else 30.85
        e,f=along(a,c,.127),along(b,d,.127)
        m.quad((*a,z),(*b,z),(*f,z+.58),(*e,z+.58),glass("99b3ad"))
        m.quad((*e,z+.58),(*f,z+.58),(*d,h),(*c,h),dark)
        m.quad((*c,h),(*d,h),(*d,h-2.72),(*c,h-2.72),steel)
        m.quad((*a,z),(*b,z),(*b,z-1.14),(*a,z-1.14),green)
        n=14 if j%2 else 12
        for i in range(n+1):
            p=along(a,b,i/n)
            q=along(c,d,i/n)
            if m.detail or i%2==0:
                m.wire((*p,z+.12),(*q,h+.13),.148,truss)
                m.wire((*p,z-.88),(*q,h-2.65),.13,dark)
            if i%2:
                m.column(*q,-2,.46,h-.31,dark,6)
                m.wire((*q,h-12.5),(*along(q,p,.33),h-2.21),.38,truss)
                if m.detail:
                    for k in range(6):
                        u,v=k/6,(k+1)/6
                        m.wire((*along(p,q,u),z-.94+(h-z-1.84)*u),
                               (*along(p,q,v),z+(h-z)*v),.144,truss)
                sportlight(m,*p,z-1.93,pi/2 if j%2 else 0,19.6)
    m.box(1,82,17.5,32.41,1.76,10.78,dark)
    m.wall((-15.2,81.1),(17.2,81.1)).panel(16.2,18.17,31,9.36,display("43a551"),.1)
