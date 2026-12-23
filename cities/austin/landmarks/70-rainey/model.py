"""70 Rainey · Austin, Texas."""
from math import cos, pi, radians, sin
from art import (
    along, curtain, edges, glass, leaf, metal, mirror, pavers, rectangle, scale, turf,
    washed, water, window,
)
from architecture import arcade, facade

PLACE = {'name': '70 Rainey',
 'at': [-97.73915653, 30.25855336],
 'angle': -17.07,
 'group': 'building',
 'order': 86,
 'view': [0, 1, 53, 17.9, 55, 63.07],
 'detail': 67,
 'replace': [[0.03, 0.05, 3, 3]],
 'anchor': [-3, 1, 128.16]}


def canopy(m,face,s,z,w,d,trim,soffit, *, posts=True):
    """A lit overhang with an edge beam and optional streetfront posts."""
    face.box(s,z,w,d,.31,trim,d/2,top=soffit)
    if posts:
        for side in (-1,1):
            u=s+(w/2-.27)*side
            x,y=face.xy(u,d-.28)
            m.column(x,y,-.54,.135,z+.54,trim,6)
            if m.detail:
                m.column(x,y,-.54,.21,1.56,trim,8)
    if m.detail:
        n=max(1,round(w/3))
        for j in range(n):
            u=s+w*((j+.5)/n-.5)
            x,y=face.xy(u,d*.57)
            m.light(x,y,z-.23,min(6,d*1.9),"ffbd76",True)


def balconies(m,wall,s,z,top,width,n,deck,rail,deep=1.82):
    """A repeated stack of projected residential slab edges and glazed rails."""
    rise=(top-z)/n
    for j in range(n):
        low=z+j*rise
        if m.detail:
            wall.box(s,low,width,deep,.24,deck,deep/2-.02)
            wall.panel(s,low+.24,width-.14,1.08,rail,deep-.12)
            wall.panel(s,low+1.24,width,.13,deck,deep-.045)
        elif not j%2:
            wall.panel(s,low,width,.42,deck,deep-.17)


def roof_pool(m,x,y,z,w,d,deck,chairs=True):
    """Sun terrace around a contrasting tile coping and a recessed pool."""
    m.box(x,y,z,w+2.24,d+2.24,.24,deck,bottom=False)
    m.box(x,y,z+.24,w+.36,d+.36,.26,"eee9d6",top=water("57baca"),bottom=False)
    if not (m.detail and chairs):
        return
    n=max(2,round(max(w,d)/3))
    for i in range(n):
        q=(i+.5)/n-.5
        a,b=(x+q*w,y+d/2+2.58) if w>=d else (x+w/2+2.58,y+q*d)
        angle=.18 if w>=d else pi/2+.14
        m.box(a,b,z+.26,1.13,2.32,.4,"f1ebd6",angle)
        m.box(a-.81*sin(angle),b+.81*cos(angle),z+.65,1.1,.58,.18,"fef6d5",angle)


def terrace(m,x,y,z,width,depth,count,shade="729754"):
    """Low linear planter on a high setback."""
    m.box(x,y,z,width,depth,.71,"b8b1a3",top=turf(shade),bottom=False)
    for i in range(count):
        q=(i+.5)/count-.5
        px,py=(x+q*width,y) if width>depth else (x,y+q*depth)
        m.tree(px,py,z+.7,3.2+(i*7)%4*.53,"oak")


def build(m):
    frame=metal("433f3c")
    steel=metal("566770")
    copper=metal("97563e")
    rim="d4ccbd"
    pane=mirror("487997")
    rail=glass("638a9c")
    plan=rectangle(.13,0,34.82,62.27)
    arcade(m,plan,5.86,copper,window("3c5459"),bay=5.61)
    east=m.walls(plan)[1]
    for s in (11.8,31.1,50.4):
        canopy(m,east,s,4.43,15.86,3.17,frame,"b48660")
    facade(m,plan,5.86,32.74,"585c57",steel,bay=2.43,pier=.39,floors=8,belt=.63,rail=copper,
           crown=rim,cap=pavers("c2b29d"))
    # Vertical screens with staggered pockets of vegetation around the parking levels.
    for w in m.walls(plan):
        count=round(w.length/3.52)
        step=w.length/count
        for j in range(count):
            if m.detail or not j%3:
                x=(j+.5)*step
                w.box(x,5.81,.23,.71,26.98,frame,.29)
                start=6.32+2.81*((j*7)%6)
                h=min(32.21-start,5.71+j%4*3)
                w.panel(x,start,step*.79,h,leaf("758051" if j%2 else "596d41"),.7)
                if m.detail:
                    w.box(x,start-.24,step*.93,.61,.47,copper,.66)
    terrace(m,14.81,-12,32.74,3.51,27.63,6)
    terrace(m,-14.32,-17.01,32.74,3.14,25.84,5)
    terrace(m,11.6,24,32.74,4.72,9.47,3)
    roof_pool(m,-1.48,-23.11,32.74,16.91,5.81,"dfd3be")
    roof_pool(m,10.87,-23.79,32.74,3.47,5.19,"ded2c7",chairs=False)
    a=radians(14)
    start=rectangle(0,4.21,21.17,35.92)
    shape=rectangle(-.29,4.82,21.87,42.43,a)
    facade(m,rectangle(0,4,13.29,21.56),32.74,41.81,curtain("375e6e"),steel,bay=3.9,pier=.24,
           floors=2,belt=.36,cap=False)
    for (p,q),(r,s) in zip(edges(start),edges(shape)):
        for j in range(4):
            x,y=along(p,q,j/4)
            u,v=along(r,s,j/4)
            m.beam((x,y,32.74),(u,v,42.32),.51,rim,7)
        m.light(*along(p,q,.5),36.2,9.81,"ffdeb4")
    # Upper volume turned off the street grid.
    m.prism(scale(shape,1.012,-.29,4.82),41.59,42.26,rim)
    facade(m,shape,42.26,120.21,pane,frame,bay=2.87,pier=.19,floors=22,
           belt=.54,rail=steel,crown=rim,cap="a0a29e")
    for j,w in enumerate(m.walls(shape)):
        if j%2:
            for f in (.133,.511,.867):
                balconies(m,w,w.length*f,42.26,120.12,8.87,22,rim,rail,2.26)
            for f in (.28,.72):
                w.box(w.length*f,42.26,.36,.64,78.53,frame,.24)
        else:
            balconies(m,w,w.length*.54,42.26,120.12,10.12,22,rim,rail,1.79)
    crownplan=rectangle(-.71,6.4,16.46,27.72,a)
    facade(m,crownplan,120.21,127.98,glass("456379"),steel,bay=2.16,pier=.37,
           floors=2,belt=.39,crown=washed("c8dfdf"),cap="7c8a89")
    if m.detail:
        for off in (-7.33,0,7.33):
            x,y=-.71-off*sin(a),6.4+off*cos(a)
            m.column(x,y,127.99,2.69,.23,steel,11)
            m.column(x,y,128.22,.61,.17,"919397",9)
