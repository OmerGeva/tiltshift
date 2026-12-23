"""Natiivo Austin · Austin, Texas."""
from math import cos, pi, sin
from art import curtain, glass, lit_stone, metal, pavers, rectangle, scale, turf, water
from architecture import arcade, facade

PLACE = {'name': 'Natiivo Austin',
 'at': [-97.73887492, 30.25640282],
 'angle': -16.74,
 'group': 'building',
 'order': 96,
 'view': [0.66, 1.15, 45.83, 18.273, 43, 156.74],
 'detail': 67,
 'replace': [[-0.0, -0.0, 3, 3]],
 'anchor': [-4, 5, 103.8]}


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
    dark=metal("3b444e")
    rim=lit_stone("ece8dc")
    timber="aa805c"
    screen=metal("939998")
    rail=glass("7098ac")
    light=metal("b5c8d1")
    base=rectangle(-.08,.1,37.27,39.71)
    arcade(m,base,5.22,dark,curtain("486375"),bay=6.43)
    f=m.walls(base)[1]
    canopy(m,f,22.26,3.92,19.13,2.8,light,timber,posts=False)
    facade(m,base,5.22,28.85,"585f61",screen,bay=1.37,pier=.68,floors=8,belt=.51,
           rail=dark,crown=rim,cap=pavers("c0b297"))
    for i in (1,2,3):
        w=m.walls(base)[i]
        for k in range(6):
            w.box(w.length*(k+.5)/6,5.27,.41,.46,23.89,dark,.21)
    for y in (-16.66,17.36):
        terrace(m,-1.19,y,28.85,27.39,2.84,6)
    facade(m,rectangle(0,.66,17.96,15.96),28.85,33.49,glass("415765"),light,bay=3.7,pier=.19,cap=False)
    for x in (-13.1,13.1):
        for y in (-9.62,1.16,11.97):
            m.column(x,y,28.85,.37,4.64,rim,7)
            m.light(x,y,31.57,7.34,"f6e2bf")
    # White projecting slabs terminate against a darker, gridded bay.
    rooms=rectangle(-3.41,.71,21.47,23.97)
    m.prism(scale(rooms,1.05,-3.41,.71),33.34,33.83,rim)
    facade(m,rooms,33.83,98.34,curtain("587991"),light,bay=2.73,pier=.17,floors=22,
           belt=.51,rail=rim,crown=rim,cap=pavers("c7b699"))
    for j,w in enumerate(m.walls(rooms)):
        if j==1:
            continue
        balconies(m,w,w.length*.5,33.83,98.34,w.length-.39,22,rim,rail,2.21)
        if m.detail:
            for k in range(3):
                w.box(w.length*(k+.5)/3,33.82,.15,2.18,64.52,"d8d6ca",1.03)
    east=rectangle(10.82,-.48,7.07,27.35)
    facade(m,east,33.49,102.36,curtain("476279"),dark,bay=3.39,pier=.74,floors=23,
           belt=.85,crown=dark,cap="7c878e")
    for w in m.walls(east):
        w.box(.32,33.56,.64,.32,68.81,dark,.19)
    # Pool, lounge and the open frame running above the roof terrace.
    roof_pool(m,-6.22,-3.47,98.34,10.76,5.57,"e0ccb2")
    terrace(m,-6.74,-9.33,98.34,11.11,1.58,3)
    m.light(-6.22,-3.47,100.31,8.26,"7edcee")
    for k in range(4):
        x=-12.71+5.81*k
        for y in (4.21,11.57):
            m.box(x,y,98.34,.31,.31,4.52,dark)
        m.box(x,7.91,102.72,.33,7.71,.58,dark)
    for y in (4.21,11.57):
        m.box(-4, y,102.72,17.91,.41,.87,dark)
    if m.detail:
        for i in range(23):
            m.box(-12.23+i*.75,7.98,102.78,.34,7.39,.24,timber)
        for i in range(6):
            m.box(-11.43+i*2.84,8.69,98.37,1.82,2.52,.61,"ece7dd")
    m.box(10.71,-4.98,102.36,6.1,13.41,1.32,dark,top="98a0a1")
