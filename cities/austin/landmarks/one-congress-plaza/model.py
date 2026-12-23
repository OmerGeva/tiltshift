"""One Congress Plaza · Austin, Texas."""
from math import pi
from art import ashlar, curtain, glass, lit, metal, pavers, rectangle, water
from architecture import arcade, facade, mechanical

PLACE = {'name': 'One Congress Plaza',
 'at': [-97.74351329, 30.26358832],
 'angle': -18.19,
 'group': 'building',
 'order': 93,
 'view': [-5.2, -3.08, 49.72, 17.954, 42, 53.19],
 'detail': 67,
 'replace': [[-1.05, -2.63, 3, 3]],
 'anchor': [-3.22, -6.1, 123.71],
 'clear': [[-4, -6, 54, 32], [-23, 14, 29, 24], [18, -25, 22, 31]]}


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


def build(m):
    stone=ashlar("b17764")
    rose="c08b78"
    trim=metal("80534b")
    panel=curtain("394f60")
    edge=lit("459eff")
    # Narrow the chamfered slab at each end while keeping both long walls in plane.
    def floorplate(n):
        if n==5:
            return rectangle(-3.34,-6.13,21.12,21.33)
        x=-35.81+4.26*n
        y=-38.09+4.26*n
        r=29.04-4.28*n
        t=26.09-4.23*n
        return [(x,-29.42-x),(-29.42-y,y),(r,y),(r,10.64-r),(10.64-t,t),(x,t)]
    base=floorplate(0)
    arcade(m,base,8.84,stone,glass("354d5a"),bay=5.18,margin=.16,base=-5.28,sill=-1.17)
    over=m.walls(base)[0]
    canopy(m,over,over.length*.52,5.73,18.26,5.56,trim,"d5b494",posts=False)
    for j in range(6):
        a=floorplate(j)
        z=8.84 if j==0 else 60.77+(j-1)*11.94
        top=60.77+j*11.94
        n=13 if j==0 else 3
        facade(m,a,z,top,panel,stone,bay=4.13,pier=.49,floors=n,belt=1.24,
               rail="ab7560",crown=rose,cap="a58275")
        for k,w in enumerate(m.walls(a)):
            if j<5 and k in (0,3):
                # The glass uninterrupted by a step reads as a diagonal ribbon.
                w.panel(w.length/2,top-.84,w.length,.39,trim,.16)
            else:
                w.box(w.length/2,top-.86,w.length+.46,.43,.66,stone,.26)
                w.box(w.length/2,top-.46,w.length+.48,.61,.34,edge,.4)
                if m.detail:
                    m.light(*w.xy(w.length/2,.54),top-.27,8.74,"4075ff")
            for s in (.39,w.length-.39):
                w.box(s,z,.81,.41,top-z,stone,.19)
            if m.detail:
                for i in range(n):
                    w.panel(w.length/2,z+.52+i*(top-z)/n,w.length,.21,trim,.18)
                bays=round(w.length/4.13)
                for b in range(bays):
                    w.panel((b+.5)*w.length/bays,z,.12,top-z,trim,.186)
        for p in (a[2],a[-1]):
            m.light(*p,top-.3,6.63,"398dff",True)
    mechanical(m,-3.22,-5.44,120.47,12.72,10.74,2.95,trim,"b39785")
    # Plaza breaks toward Congress on the southwest side of the diagonal.
    high=[(-9.46,19.71),(8.02,2.23),(8.02,19.71)]
    m.prism(high,-4.65,6.46,glass("456770"),pavers("c3b096"))
    m.edge(high,6.55,.21,rose,4)
    with m.drape():
        plaza=[(-53.2,-40.1),(3.71,-40.1),(-37.18,1.23),(-53.2,1.23)]
        m.cap(plaza,.19,pavers("d1bda3"))
        for i in range(4):
            x=-42.01+6.16*i
            y=-10.73-6.16*i
            m.box(x,y,.2,7.64,3.47,.53,stone,-pi/4,top=water("567f88"))
            m.box(x-3.28,y-3.28,.22,5.83,.62,.46,"a26d50",-pi/4)
            m.light(x,y,1.2,6.91,"fff1bb")
