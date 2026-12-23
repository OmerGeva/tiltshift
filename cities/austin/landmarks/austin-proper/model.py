"""Austin Proper Hotel and Residences · Austin, Texas."""
from math import cos, pi, sin
from art import (
    ashlar, brass, curtain, glass, lit_stone, metal, pavers, rectangle, turf, water, window,
)
from architecture import facade

PLACE = {'name': 'Austin Proper Hotel and Residences',
 'at': [-97.75009104, 30.26627761],
 'angle': -18.05,
 'group': 'building',
 'order': 88,
 'view': [2.13, 0, 53.67, 18.032, 41, 78.05],
 'detail': 67,
 'replace': [[0.0, -0.0, 3, 3]],
 'anchor': [9, 2, 121.28]}


def corners(x,y,w,d,k):
    """Bevel the four corners of a rectangular floor plate."""
    a,b=w/2,d/2
    return [(x+u,y+v) for u,v in [(-a+k,-b),(a-k,-b),(a,-b+k),(a,b-k),
                                   (a-k,b),(-a+k,b),(-a,b-k),(-a,-b+k)]]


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


def storefront(m, wall, s, z, w, h, count, trim, pane, *, entry=(), out=.075):
    """Transomed front with recessed double doors in selected bays."""
    bay=w/count
    for i in range(count):
        x=s-w/2+bay*(i+.5)
        sill=.08 if i in entry else .39
        wall.panel(x,z+sill,bay-.16,h-sill,pane,out)
        if i in entry or m.detail:
            wall.panel(x,z+sill,.099,h-sill,trim,out+.067)
            wall.panel(x,z+h*.77,bay-.093,.113,trim,out+.074)
        if i in entry and m.detail:
            for sign in (-1,1):
                wall.box(x+sign*.129,z+.95,.05,.09,.52,brass("cfb974"),out+.158)
    for j in range(count+1):
        wall.box(s-w/2+j*bay,z,.161,.19,h+.12,trim,out+.089)
    wall.box(s,z+h,w+.19,.32,.13,trim,out+.057)


def build(m):
    metalwork=metal("4e4c4d")
    light=lit_stone("dfd8c6")
    warmtone="d3bc9e"
    bronze=metal("a58a71")
    stone=ashlar("cdbba5")
    glazing=curtain("567481")
    shade=glass("41596a")
    street=corners(0,0,52.18,39.67,1.46)
    facade(m,street,-3.63,9.17,window("514f48"),metalwork,bay=3.37,pier=.52,
           floors=2,belt=.74,rail=bronze,crown=metalwork,cap="ae9a81")
    for k,f in enumerate(m.walls(street)):
        if f.length<8:
            continue
        if k in (0,2):
            canopy(m,f,f.length/2,4.48,f.length-1,2.47,metalwork,warmtone,posts=False)
            storefront(m,f,f.length/2,.28,f.length-.84,4,round(f.length/3.52),metalwork,
                       glass("4c5354"),entry=(4,5))
        for j in range(6):
            f.box((j+.5)*f.length/6,1,.34,.68,8.21,metalwork,.27)
    # Lower hotel block with broad horizontal ribbons and a sun deck facing the creek.
    sections=[(-25.53,24.98,-18.78,19.29,9.17,17.92,2),
              (-13.08,24.98,-17.93,18.49,17.92,44.16,7),
              (-3.01,24.98,-16.62,17.74,44.16,84.27,12),
              (1.93,24.98,-14.77,16.13,84.27,115.87,10)]
    for k,(a,b,c,d,z,top,n) in enumerate(sections):
        x,y=(a+b)/2,(c+d)/2
        plan=rectangle(x,y,b-a,d-c)
        facade(m,plan,z,top,glazing,bronze,bay=2.74,pier=.14,floors=n,
               belt=1.01,rail=warmtone,crown=light,cap=pavers("c7b599"))
        for j,f in enumerate(m.walls(plan)):
            for t in (-1,1):
                f.panel(f.length/2+t*(f.length/2-.77),z,1.53,top-z,light,.22)
            if k>1:
                if j in (0,2):
                    balconies(m,f,f.length*(.28 if j==0 else .72),z,top,f.length*.41,n,light,shade,1.61)
                if j==3:
                    balconies(m,f,f.length*.46,z,top,f.length*.69,n,light,shade,1.65)
            if m.detail:
                for i in range(n):
                    level=z+(top-z)*i/n
                    f.box(f.length/2,level,f.length+.33,.53,.39,light,.12)
                    if j==1:
                        f.panel(f.length*.64,level,.77,(top-z)/n,stone,.32)
    roof_pool(m,-20.84,-1.34,17.92,5.49,19.24,"dccbb0")
    roof_pool(m,-9.22,1.15,44.16,4.66,17.23,"ddcfba")
    terrace(m, -.69,-.06,84.27,3.06,21.47,4)
    for z,x in [(17.92,-19.54),(44.16,-8.41)]:
        terrace(m,x,15.33,z,6.91,1.54,2)
        terrace(m,x,-14.17,z,7.12,2.13,2)
        if m.detail:
            for j in (-1,0,1):
                m.column(x+3.76,6.03*j,z,.088,2.46,bronze,6)
                m.column(x+3.76,6.03*j,z+2.46,1.46,.57,light,8,upper=.11)
        m.light(x,-2,z+1.37,8.11,"76d5e1")
    facade(m,rectangle(13.69,1.31,18.92,21.43),115.87,121.17,metalwork,warmtone,
           bay=2.28,pier=.42,floors=2,belt=.51,crown=light,cap="a6a29b")
    if m.detail:
        for i in range(4):
            x,y=9.2+i%2*8.36,-3.66+i//2*9.68
            m.column(x,y,121.18,2.58,.18,"556267",14)
            m.column(x,y,121.36,.78,.31,bronze,10)
