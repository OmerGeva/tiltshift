"""The Republic · Austin, Texas."""
from art import (
    clear_glass, curtain, edges, glass, lit_stone, metal, mirror, pavers, rectangle, scale,
    turf, washed,
)
from architecture import arcade, facade, fins, mechanical, ribbon, section

PLACE = {'name': 'The Republic',
 'at': [-97.74772432, 30.26678377],
 'angle': -17.7,
 'group': 'building',
 'order': 82,
 'view': [0, -1.6, 90.1, 17.176, 46, -130.3],
 'detail': 67,
 'replace': [[-0.03, -0.74, 3, 3]],
 'anchor': [-5, -8, 216.4]}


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


def terrace(m,x,y,z,width,depth,count,shade="729754"):
    """Low linear planter on a high setback."""
    m.box(x,y,z,width,depth,.71,"b8b1a3",top=turf(shade),bottom=False)
    for i in range(count):
        q=(i+.5)/count-.5
        px,py=(x+q*width,y) if width>depth else (x,y+q*depth)
        m.tree(px,py,z+.7,3.2+(i*7)%4*.53,"oak")


def build(m):
    light=metal("a8c4d2")
    cool=metal("718998")
    edge=washed("c3e8f4")
    dark=metal("2c455b")
    glasswork=mirror("467e9c")
    ivory=lit_stone("dee1d8")
    bottom=[(-41.73,-32.5),(41.69,-32.5),(41.69,24.61),(30.83,31.48),(-32.13,31.48),(-41.73,25.4)]
    arcade(m,bottom,9.36,ivory,curtain("365668"),bay=7.81,depth=.66,margin=.12)
    f=m.walls(bottom)[3]
    canopy(m,f,31.42,6.71,48.06,5.31,light,"a8b9b9",posts=False)
    base=scale(bottom,1.009)
    facade(m,base,9.36,60.13,glass("344d61"),cool,bay=2.28,pier=.42,floors=16,
           belt=.46,rail=dark,crown=light,cap=pavers("d5c5ac"))
    for k,w in enumerate(m.walls(base)):
        if m.detail:
            for j in range(1,16):
                w.panel(w.length/2,9.49+j*3.173,w.length,.108,light,.21)
        if k==3:
            w.panel(w.length/2,58.91,w.length,1.16,edge,.33)
    terrace(m,1.2,28.42,60.13,52,3.13,12)
    terrace(m,-38.8,-2.41,60.13,3.42,38.64,7)
    terrace(m,38.41,-3.9,60.13,3.58,37.9,7)
    facade(m,rectangle(-2,-6.29,54.21,39.31),60.13,68.7,curtain("53778a"),ivory,bay=4,pier=.24,cap=False)
    for i in range(-3,4):
        m.column(i*9.94,19.72,60.13,.48,8.57,ivory,8)
        m.light(i*9.94,19.72,62.04,8.41,"ffce9c",True)
    # Facets lean independently on the west and north. The planted notch faces east.
    lower=[(-36.71,-27.92),(31.27,-27.92),(35.51,-20.31),(35.51,13.45),
           (27.41,22.42),(-26.37,22.42),(-36.71,14.62)]
    upper=[(-22.34,-27.92),(31.27,-27.92),(35.51,-20.31),(35.51,13.45),
           (27.41,21.7),(-16.47,15.23),(-25.88,9.76)]
    def skin(first,last,bottom,top,n):
        for j,((a,b),(c,d)) in enumerate(zip(edges(first),edges(last))):
            paint=glass("5b91ae") if j in (1,5) else glasswork
            m.quad((*a,bottom),(*b,bottom),(*d,top),(*c,top),paint)
        m.cap(last,top,"a0abaf")
        m.edge(last,top,.24,light,4)
        fins(m,first,last,bottom,top,light,.27)
        ribbon(m,first,last,bottom,top,n,dark,.57,.09)
        if m.detail:
            fins(m,first,last,bottom,top,light,.079,spacing=4.43)
            ribbon(m,first,last,bottom,top,n,cool,.27,.132)

    top=204.71
    spring=68.7
    story=(top-spring)/29
    notch=spring+21*story
    mid=section(lower,upper,21/29)
    skin(lower,mid,spring,notch,21)
    def clipped(plan):
        p=list(plan)
        p[1:5]=[(21.8,-27.92),(23.12,-19.27),(23.12,12.46),(21.38,20.41)]
        return p
    terrace(m,32.32,-2.14,notch,3.67,26.6,5)
    terrace(m,27.71,-22.68,notch,8.21,2.12,2)
    skin(clipped(mid),clipped(section(lower,upper,23/29)),notch,notch+2*story,2)
    skin(section(lower,upper,23/29),upper,notch+2*story,top,6)
    m.box(34.12,-3.75,notch,1.16,33.16,1.18,clear_glass("8aafc1"))
    for y in (-19.47,11.62):
        m.column(33.23,y,notch,.43,2*story,ivory,7)
    # A recessed central service zone behind the long terrace edges.
    balconies(m,m.wall(lower[0],lower[1]),39.97,spring,top,17.41,29,light,glass("385e78"),1.48)
    parapet=section(lower,upper,1.066)
    m.sides(upper,top,parapet,216.4,glass("4e809a"))
    fins(m,upper,parapet,top,216.4,light,.21,spacing=5.72)
    m.edge(parapet,216.14,.31,edge,5)
    m.edge(upper,top,.29,edge,5)
    mechanical(m,6.82,-3.5,top,34.75,21.61,7.46,cool)
    for x,y in parapet[::2]:
        m.light(x,y,216.4,6.11,"ff755f",True)
