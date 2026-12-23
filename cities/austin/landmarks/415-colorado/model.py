"""415 Colorado · Austin, Texas."""
from math import cos, pi, sin
from art import (
    ashlar, brass, curtain, glass, lit_stone, metal, mirror, pavers, rectangle, scale, turf,
    washed, water,
)
from architecture import facade, fins, mechanical

PLACE = {'name': '415 Colorado',
 'at': [-97.74424113, 30.26709144],
 'angle': -18.09,
 'group': 'building',
 'order': 91,
 'view': [-0.13, 0.7, 85.32, 17.563, 36, 152.09],
 'detail': 67,
 'replace': [[-0.24, -0.03, 3, 3]],
 'anchor': [3, -4, 193.1]}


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
    white=lit_stone("dce1df")
    light=metal("a6bec7")
    dark=metal("374d60")
    stone=ashlar("bcad93")
    glazing=mirror("5184a0")
    rails=glass("6293a8")
    shade=metal("587083")
    base=[(-23.87,-23.51),(23.98,-23.51),(23.98,23.78),(-18.35,23.78),(-23.87,18.22)]
    facade(m,base,-3.37,6.91,curtain("374e60"),stone,bay=4.77,pier=.42,crown=white,cap=False)
    for k,s in [(2,25.64),(4,18.48)]:
        f=m.walls(base)[k]
        canopy(m,f,s,4.78,19.69,3.16,light,"869d9f",posts=False)
        storefront(m,f,s,-.33,18.47,4.38,7,dark,glass("416a7d"),entry=(2,3))
    facade(m,base,6.91,41.33,metal("576670"),"879399",bay=1.94,pier=.85,
           floors=10,belt=.71,rail=dark,crown=white,cap=False)
    for f in m.walls(base):
        if m.detail:
            count=max(1,round(f.length/4.77))
            for k in range(count):
                f.box(f.length*(k+.5)/count,6.82,.39,.79,34.77,dark,.41)
    offices=scale(base,1.014)
    facade(m,offices,41.33,73.04,glazing,light,bay=2.32,pier=.19,floors=7,belt=.56,
           rail=dark,crown=white,cap=pavers("cfc4ae"))
    for i,w in enumerate(m.walls(offices)):
        if i in (2,4):
            for j in range(5):
                w.box((j+.5)*w.length/5,41.42,.31,.62,31.56,white,.34)
    facade(m,rectangle(2.04,-1.86,25.82,29.18),73.04,78.04,curtain("3c6578"),light,
           bay=4.03,pier=.23,cap=False)
    roof_pool(m,-18.14,-1.23,73.04,6.88,22.81,"dfd6c5")
    terrace(m,.91,21.62,73.04,37.62,3.19,7)
    terrace(m,21.42,-4.48,73.04,3.29,29.61,6)
    for x in (-13.34,15.28):
        for y in (-17.52,15.21):
            m.column(x,y,73.04,.52,5,white,8)
    # Two offset wings and pale head-to-foot metal ribbons.
    high=[(-14.11,-18.44),(8.44,-18.44),(8.44,-14.76),(18.83,-14.76),
          (18.83,17.41),(-4.95,17.41),(-4.95,13.12),(-14.11,13.12)]
    facade(m,high,78.04,169.55,curtain("56819a"),shade,bay=2.71,pier=.19,floors=28,
           belt=.39,rail=light,crown=white,cap=pavers("bdb3a5"))
    for j,f in enumerate(m.walls(high)):
        if j in (0,4):
            f.box(f.length*.34,77.73,.96,1.31,92.47,white,.62)
            balconies(m,f,f.length*.713,78.04,169.28,10.91,28,white,rails,1.89)
        if j in (3,7):
            for p in (.17,.79):
                balconies(m,f,f.length*p,78.04,169.28,8.24,28,white,rails,1.92)
            for s in (-1,1):
                f.box(f.length/2+s*4.63,77.68,.74,1.36,92.47,white,.61)
            f.panel(f.length/2,78.04,8.32,91.38,glass("305774"),.17)
        if j in (2,6):
            balconies(m,f,f.length*.49,78.04,169.31,7.21,28,light,rails,1.71)
    terrace(m,-9.84,-15.85,169.55,6.39,2.08,2)
    penthouse=rectangle(3.97,.25,24.71,25.79)
    facade(m,penthouse,169.55,180.33,glass("477086"),dark,bay=3.06,pier=.21,
           floors=3,belt=.39,crown=washed("d0eff8"),cap="a3adaf")
    for x in (-9.51,17.16):
        m.box(x,.52,169.55,.87,27.31,11.4,white)
    mechanical(m,5.97,.36,180.33,18.94,18.39,8.36,shade)
    # A light metal screen continues up around the roof machinery.
    band=rectangle(5.79,.14,21.72,23.34)
    m.sides(band,180.33,band,193.04,glass("48677e"))
    m.edge(band,192.82,.28,washed("a2d8ef"),4)
    fins(m,band,band,180.33,193.06,light,r=.17,spacing=2.72)
    m.light(*band[0],193.16,5.94,"ff735e",True)
