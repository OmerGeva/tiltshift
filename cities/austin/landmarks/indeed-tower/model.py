"""Indeed Tower · Austin, Texas."""
from art import along, brass, clear_glass, curtain, edges, glass, metal, mirror, washed
from architecture import facade, fins, mechanical, ribbon
from skyline import tower

PLACE = {'name': 'Indeed Tower',
 'at': [-97.74434972, 30.26902089],
 'angle': -15.69,
 'group': 'building',
 'order': 84,
 'view': [4, 1, 70.36, 17.444, 42, -29.31],
 'detail': 67,
 'replace': [[5.57, 3.35, 3, 3]],
 'anchor': [26, -35.8, 165.2]}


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
    ice=metal("abc9d3")
    silver=metal("97acb7")
    dark=metal("476075")
    bright=washed("c9efff")
    blue=mirror("3e7299")
    plate=[(-10.11,-42.06),(27.82,-43.03),(28.71,40.71),(16.82,42.36),
           (-23.1,42.36),(-28.24,35.42),(-18.06,8.56),(-9.82,7.11)]
    facade(m,plate,-3.98,10.34,curtain("527f91"),ice,bay=2.81,pier=.17,crown=ice,cap=False)
    street,side=m.walls(plate)[:2]
    for wall,s,w in [(street,18.41,30.29),(side,19.36,13.45)]:
        canopy(m,wall,s,4.24,w,3.11,ice,clear_glass("7a9fae"),posts=False)
        storefront(m,wall,s,-1.47,w,5.25,10,dark,glass("345c70"),entry=(4,5))
        m.light(*wall.xy(s,1.74),2.28,10.12,"fbe4c5")
    # The taller western volume holds back from the adjacent historic hall.
    facade(m,plate,10.34,50.51,glass("516d83"),silver,bay=2.34,pier=.51,
           floors=12,belt=.35,rail=dark,crown=ice,cap="abb6ba")
    for i,w in enumerate(m.walls(plate)):
        if i in (0,1,3,5):
            count=round(w.length/3.15)
            step=w.length/count
            for j in range(count):
                if m.detail or not j%4:
                    w.box((j+.5)*step,10.64,.33,.74,39.41,ice,.41)
    # The inclined pane meets a straight line of fins along the SE corner.
    first=[(-10.11,-42.06),(22.87,-42.86),(27.79,-42.94),(28.61,40.12),
           (-21.75,41.62),(-27.59,34.27),(-17.31,8.46),(-10.1,6.71)]
    last=[(-10.11,-29.21),(22.87,-32.81),(27.79,-42.94),(28.61,40.12),
          (-21.75,41.62),(-27.59,34.27),(-17.31,8.46),(-10.1,6.71)]
    roof=144.21
    tower(m,first,last,50.51,roof,blue,"8c9fac",ice,21,dark,.31)
    if m.detail:
        fins(m,first,last,50.51,roof,silver,r=.101,spacing=3.53)
        ribbon(m,first,last,50.51,roof,21,ice,.113,over=.14)
    for j in range(4):
        a=along(first[1],first[2],.25*j)
        b=along(last[1],last[2],.25*j)
        m.beam((*a,50.51),(*b,143.98),.266,ice,4)
    # The parapet rises in two planes. The long edges enclose an open plant roof.
    screen=glass("416b8c")
    heights=[156.1,164.33,165.2,150.21,155.84,157.31,158.51,157.93]
    for (p,q),(a,b) in zip(edges(last),edges(heights)):
        w=m.wall(p,q)
        m.quad((*p,roof),(*q,roof),(*q,b),(*p,a),screen)
        m.beam((*p,a),(*q,b),.32,bright,5)
        m.beam((*p,roof),(*p,a),.27,ice,4)
        count=round(w.length/3.04) if m.detail else 0
        for k in range(count):
            s=w.length*k/count
            h=a+(b-a)*k/count
            m.wire(w.pt(s,roof,.079),w.pt(s,h,.079),.12,ice)
            if k%2==0:
                m.wire(w.pt(s,h-.5,-.21),w.pt(s+w.length/count,roof,-.38),.142,silver)
    m.edge(last,roof,.31,bright,5)
    mechanical(m,8.13,-12.1,roof,23.42,19.82,6.44,dark)
    mechanical(m,3.68,20.24,roof,32.21,14.49,4.63,silver)
    m.light(27.79,-42.94,165.21,7.1,"ff7855",True)
    m.light(-21.75,41.62,155.81,6.14,"ff795c",True)
