"""The Travis · Austin, Texas."""
from math import cos, hypot, pi, sin
from art import along, ashlar, curtain, edges, glass, lit_stone, metal, pavers, scale, turf, water
from architecture import facade, mechanical

PLACE = {'name': 'The Travis',
 'at': [-97.74026967, 30.26008598],
 'angle': -16.93,
 'group': 'building',
 'order': 62,
 'view': [-1, 0, 81.7, 17.645, 57, -25.07],
 'detail': 67,
 'replace': [[0.52, -1.5, 3, 3]],
 'anchor': [-1, 2, 173.9]}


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
    bone=lit_stone("dad9d1")
    ash=ashlar("aa9f90")
    shell=metal("95acbc")
    trim=metal("516270")
    rail=glass("6695a8")
    dark=glass("375567")
    apartment=curtain("6188a1")
    # The stepped creek edge turns at the northwest end of the podium.
    plinth=[(-24,-40),(-9,-40),(-4,-37),(23,-37),(24,39),(5,39),
            (-14,36),(-21,31),(-24,22)]
    with m.drape():
        m.cap(scale(plinth,1.086),.14,pavers("c1bdb6"))
    m.prism(scale(plinth,.94),-5,2.8,ash)
    facade(m,scale(plinth,.86),2.8,10.61,dark,trim,bay=4,pier=.29,floors=2,belt=.21)
    for p,q in edges(plinth):
        count=max(1,round(hypot(q[0]-p[0],q[1]-p[1])/8))
        for j in range(count):
            x,y=along(p,q,j/count)
            m.box(.952*x,.952*y,-3.42,1.11,1.06,14.09,bone)
    m.prism(plinth,10.61,11.57,bone,bottom=True)
    facade(m,plinth,11.57,31.46,curtain("637a83"),bone,bay=4.12,pier=.22,floors=6,belt=.52,cap="bab3a1",crown=bone)
    for k,w in enumerate(m.walls(plinth)):
        if k in (3,8,2):
            balconies(m,w,w.length*.33,11.57,31.46,w.length*.54,6,bone,rail,1.63)
            w.box(w.length*.62,11.57,.67,1.08,20.37,bone,.49)
    for j in range(14):
        m.box(-21.31-j*.42,-21,-.88,.77,10.45+j*.26,3.81-.23*j,ash,top=bone)
    m.box(-22.8,-21,8.13,9.46,16,.83,trim,top=bone)
    for j in (-1,1):
        m.box(-26.21,-21+j*7.53,-1.9,.81,.74,10.04,ash)
    # Water and garden terrace on the long south setback.
    roof_pool(m,-1,-31.66,31.46,29.1,6.13,"d6c2ab")
    terrace(m,-21,-28.17,31.46,3.61,17,4)
    terrace(m,18.77,-20.51,31.46,5.13,23.12,5)
    terrace(m,-2,36.81,31.46,21.14,2.81,5)
    # The two long faces alternate projected slabs and uninterrupted glass.
    plate=[(-18,-17.16),(3,-17.16),(16,-10.82),(16,24.91),
           (8,32),(-14.52,32),(-19,26.49),(-19,-10.12)]
    facade(m,plate,31.46,164.73,apartment,shell,bay=3.17,pier=.17,floors=41,belt=.35,rail=bone,cap="85979f",crown=bone)
    for k,w in enumerate(m.walls(plate)):
        if k in (0,1,2,4,6):
            a=.53 if k in (0,1,4) else .31
            balconies(m,w,w.length*a,31.46,164.73,w.length*(.87 if k in (1,4) else .56),41,bone,rail,1.92)
        if k in (2,6):
            w.box(w.length*.59,31.46,.88,1.39,135.51,bone,.81)
            balconies(m,w,.866*w.length,31.46,164.73,.225*w.length,41,bone,rail)
        if k in (1,3,5,7):
            w.box(.27,31.46,.71,.79,134.27,bone,.32)
    # A thin metallic roof and a compact, screened service top.
    m.prism(scale(plate,1.034),164.73,165.63,bone,cap="909da1",bottom=True)
    mechanical(m,-.67,7.58,165.63,23.46,27.3,5.41,metal("8399a2"),"c4ced6",vents=4)
    for i in range(3):
        m.box(-8+i*7.3,-8.51,165.63,5.3,6.4,2.15,shell,top="536877")
    for x,y in [(-19,-19),(14,-16),(-22,4),(18,26)]:
        m.light(x,y,3.76,9,"ffe4b5",True)
    for x,y in [(-11,-5),(10,19)]:
        m.light(x,y,171.3,1.93,"ff866e",True)
