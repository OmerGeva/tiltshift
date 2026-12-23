"""The Modern Austin Residences · Austin, Texas."""
from math import cos, pi, sin
from art import (
    brass, curtain, glass, lit, lit_stone, metal, pavers, rectangle, scale, turf, washed,
    water, window,
)
from architecture import arcade, facade

PLACE = {'name': 'The Modern Austin Residences',
 'at': [-97.73848597, 30.26044584],
 'angle': -17.2,
 'group': 'building',
 'order': 99,
 'view': [0, 0, 86.28, 17.394, 52, 0.2],
 'detail': 67,
 'replace': [[1.49, -3.26, 3, 3]],
 'anchor': [-2, -2, 199.4],
 'clear': [[0.31, 0.2, 37.9, 38.16]]}


def fascia(m,plan,z,h,tint,out=.10):
    for face in m.walls(plan):
        face.panel(face.length/2,z,face.length,h,tint,out)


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
    concrete=lit_stone("decfba")
    pale=metal("b8c8cb")
    shade=metal("393e47")
    trim="907963"
    fascia=metal("5f6668")
    pane=curtain("527b8d")
    rail=glass("7599a6")
    base=rectangle(0,0,37.48,38.21)
    arcade(m,base,8.26,concrete,glass("354853"),base=-2.1,bay=6.16,arch=True,margin=.154)
    # A tall concrete doorway addresses Davis, with a deeper glass opening behind.
    f=m.walls(base)[0]
    f.box(19.06,-.22,12.76,.84,13.13,concrete,.46)
    f.arch(19.06,.04,10.58,11.71,shade,.91,19)
    f.arch(19.06,.08,9.74,11.16,pane,1.01,18)
    storefront(m,f,19.06,.11,9.41,4.36,5,shade,window("4b4e4f"),entry=(2,),out=1.12)
    m.light(*f.xy(19.06,1.37),5.73,11,"ffd48f",True)
    facade(m,base,8.26,50.54,shade,fascia,bay=2.84,pier=.21,floors=14,belt=1.14,
           rail="92908a",crown=concrete,cap=pavers("d8c5a7"))
    for w in m.walls(base):
        if m.detail:
            for i in range(13):
                w.panel(w.length/2,10.59+3.012*i,w.length,.21,concrete,.15)
            w.row(11,8.61,41.83,.24,shade,out=.19)
        for u in (1.24,w.length-1.24):
            w.box(u,8.23,.64,.48,42.51,concrete,.23)
    roof_pool(m,.89,-14.98,50.54,25.01,4.19,"e4dac3",chairs=False)
    terrace(m,-16.19,-.71,50.54,3.01,29.44,6)
    terrace(m,16.41,1.21,50.54,2.41,30.94,5)
    m.light(.89,-14.8,52.89,14.15,"80e5f3")
    # The first two-level lounge opens toward the planted deck.
    facade(m,rectangle(.21,4.56,20.68,23.28),50.54,58.41,glass("3d5a67"),pale,bay=3.62,pier=.22,cap=False)
    for x in (-13.11,13.29):
        for y in (-9.4,3.13,15.75):
            m.column(x,y,50.54,.45,7.92,concrete,7)
    # Black verticals divide the recessed bays and the bright balcony edges.
    plan=[(-14.41,-10.42),(-2.81,-10.42),(-2.81,-12.31),(14.32,-12.31),
          (14.32,16.31),(3.37,16.31),(3.37,17.59),(-14.41,17.59)]
    for z,h,n in [(58.41,118.76,17),(123.34,191.12,19)]:
        m.prism(scale(plan,1.043),z-.43,z,concrete)
        facade(m,plan,z,h,pane,shade,bay=2.32,pier=.15,floors=n,belt=.46,
               rail=fascia,crown=pale,cap=pavers("b9ab99"))
        for j,w in enumerate(m.walls(plan)):
            if j in (3,7):
                for r in (.18,.84):
                    balconies(m,w,r*w.length,z,h,8.21,n,pale,rail,1.98)
                w.panel(w.length/2,z,6.38,h-z,glass("355267"),.24)
                for a in (-5.01,-3.48,3.48,5.01):
                    w.box(w.length/2+a,z,.44,.84,h-z,shade,.39)
            if j in (0,2,4,6):
                span=w.length*.81
                balconies(m,w,w.length/2,z,h,span,n,concrete,rail,1.79)
                w.box(.37,z,.66,1.31,h-z,concrete,.63)
                w.box(w.length-.48,z,.29,1.53,h-z,shade,.68)
    facade(m,rectangle(0,4.68,23.41,22.79),118.76,123.34,curtain("3f5963"),pale,bay=4,pier=.26,cap=False)
    terrace(m,3.86,-9.91,118.76,12.74,2.42,3)
    for x in (-13.72,13.66):
        for y in (-9.86,15.82):
            m.box(x,y,118.76,.57,.57,4.58,concrete)
            m.light(x,y,120.17,8.61,"ffdbaf")
    head=rectangle(.2,3.31,24.18,23.41)
    facade(m,head,191.12,198.42,glass("496176"),fascia,bay=2.06,pier=.33,floors=2,
           belt=.41,crown=washed("c7e1ed"),cap="899797")
    for side in (-1,1):
        m.box(side*8.63,4.16,198.42,2.41,14.24,1.72,shade,top=pale)
        m.column(side*8.64,10.69,200.14,.16,.43,lit("f87a64"),7)
        m.light(side*8.64,10.69,200.54,6.41,"fa7458",True)
