"""ATX Tower · Austin, Texas."""
from math import cos, pi, sin
from art import curtain, glass, lit_stone, metal, mirror, pavers, rectangle, scale, turf, water
from architecture import facade, mechanical

PLACE = {'name': 'ATX Tower',
 'at': [-97.74602588, 30.26869611],
 'angle': -18.43,
 'group': 'building',
 'order': 89,
 'view': [-1.23, -2.17, 89, 17.389, 41, -100.57],
 'detail': 67,
 'replace': [[2.16, -3.1, 3, 3]],
 'anchor': [2, -4, 205.7]}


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
    glasswork=mirror("4685aa")
    cool=metal("6c8a9b")
    perforated=metal("8f9595")
    cream=lit_stone("e5e0d6")
    claywork="c47951"
    steel=metal("3a4c5c")
    rail=glass("739aab")
    base=[(-23.74,-21.23),(30.83,-21.23),(30.83,15.74),(-23.74,16.42)]
    facade(m,base,-3.54,8.67,curtain("35536b"),cool,bay=3.34,pier=.23,floors=2,belt=.37,cap=False)
    w=m.walls(base)[2]
    for s in (15.6,38.2):
        canopy(m,w,s,5.14,16.44,2.09,steel,"d59b70",posts=False)
        for side in (-1,1):
            for k in range(6 if m.detail else 2):
                w.box(s+side*(4.83+k*.66),.28,.33,.97,8.31,claywork,.49)
    facade(m,base,8.67,40.49,glass("46596a"),perforated,bay=1.84,pier=1.13,floors=10,
           belt=.28,rail=cool,crown=cream,cap="adada9")
    for k,f in enumerate(m.walls(base)):
        if k in (2,3):
            n=round(f.length/6.03)
            for j in range(n):
                f.box(f.length*(j+.5)/n,8.74,.51,.82,31.81,steel,.41)
                if m.detail:
                    for p in range(11):
                        f.panel(f.length*(j+.5)/n,9.91+p*2.79,f.length/n-.71,.13,steel,.18)
    mid=rectangle(3.12,-2.37,53.36,36.16)
    facade(m,mid,40.49,72.78,glasswork,cool,bay=2.1,pier=.16,floors=7,belt=.48,
           rail=steel,crown=cream,cap=pavers("d8c8ae"))
    balconies(m,m.walls(mid)[2],24.35,40.61,72.77,31.42,7,cream,rail,1.45)
    roof_pool(m,-17.31,-3.82,72.78,5.88,18.21,"ded7cb")
    terrace(m,-8.66,12.43,72.78,23.91,3.07,5)
    terrace(m,26.51,-2.02,72.78,3.51,25.84,4)
    facade(m,rectangle(6.43,-4.23,17.41,19.53),72.78,81.78,curtain("3c5e70"),steel,bay=4,pier=.31,cap=False)
    # The transfer leans into the lower, wider office grid.
    for x0,x1 in [(-20.36,-9.36),(27.14,21.81)]:
        for k in (-1,0,1):
            m.beam((x0,12.77*k-2,72.78),(x1,k*10.62-3,82.23),.78,cream,8)
            m.light(x0,k*12.77-2,75.14,9.93,"ffcf95")
    for x in (-8.21,5.26,20.34):
        m.beam((x,13.66,72.78),(x,9.23,82.22),.62,cream,7)
    # Recessed west balcony tiers and a slender top terrace.
    for j,(a,b,c,d,z,t,n) in enumerate([(-11.92,24.79,-16.94,10.51,81.78,135.39,17),
                                         (-9.38,24.79,-16.94,10.51,135.39,189.12,17),
                                         (-5.62,24.79,-16.94,8.31,193.92,201.83,2)]):
        shape=[(a+3.92,c),(b,c),(b,d),(a+3.04,d),(a,d-3.94),(a,c+4.63)]
        m.prism(scale(shape,1.018,(a+b)/2,(c+d)/2),z-.53,z,cream)
        facade(m,shape,z,t,curtain("588299"),cool,bay=2.36,pier=.19,floors=n,
               belt=.36,rail=steel,crown=cream,cap="adb6b9")
        for k,f in enumerate(m.walls(shape)):
            if k in (0,2):
                for r in (.21,.801):
                    balconies(m,f,f.length*r,z,t,.32*f.length,n,cream,rail,1.51)
                f.box(f.length/2,z,.67,.85,t-z,steel,.42)
            if k==4:
                balconies(m,f,.49*f.length,z,t,.92*f.length,n,cream,rail,1.93)
    facade(m,rectangle(10.36,-4.27,26.28,19.67),189.12,193.92,glass("344f62"),cool,bay=3.63,pier=.29,cap=False)
    terrace(m,-6.57,-3.62,189.12,2.83,12.18,3)
    for x in (-5.36,23.23):
        for y in (-15.1,7.24):
            m.column(x,y,189.12,.32,4.8,cream,8)
    m.light(-3.64,-4.77,190.96,13.21,"ffcd94",True)
    mechanical(m,11.21,-3.51,201.83,21.41,14.68,3.47,steel)
