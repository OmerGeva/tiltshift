"""Fifth and West · Austin, Texas."""
from math import cos, pi, sin
from art import brick, curtain, glass, lit_stone, metal, mirror, pavers, turf, washed, water, window
from architecture import arcade, facade, mechanical, ribbon

PLACE = {'name': 'Fifth and West',
 'at': [-97.75031328, 30.26944379],
 'angle': -17.89,
 'group': 'building',
 'order': 95,
 'view': [-20.81, 0.49, 57.61, 17.754, 54, -19.11],
 'detail': 67,
 'replace': [[-8.72, 2.36, 3, 3]],
 'anchor': [-26, 5, 139.92]}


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


def build(m):
    cream=lit_stone("e4dbc7")
    sand=brick("b89771")
    bronze=metal("715b49")
    shadow=metal("474949")
    rail=glass("436e82")
    blue=mirror("517e99")
    # Keep the east end of the shared property low.
    stores=[(-1.41,-19.32),(9.62,-19.32),(12.44,6.49),(42.35,6.49),(42.35,19.71),(-1.41,19.71)]
    arcade(m,stores,6.97,sand,window("524b40"),bay=5.15,sill=.46,cap="b5a99c")
    if m.detail:
        mechanical(m,21.56,13.59,6.97,8.61,4.43,1.31,"938c81")
        mechanical(m,5.17,-2.13,6.97,6.13,4.11,1.22,"917d69")
    podium=corners(-22.16,.21,40.77,39.33,1.65)
    arcade(m,podium,5.71,sand,curtain("475c67"),bay=5.81,sill=-.61,margin=.16,depth=.39)
    for j,s in [(0,11.71),(6,26.37)]:
        f=m.walls(podium)[j]
        canopy(m,f,s,3.81,17.86,2.44,bronze,"b69e83",posts=False)
    facade(m,podium,5.71,18.37,shadow,sand,bay=5.37,pier=.77,floors=4,belt=.71,
           rail=bronze,crown=cream,cap=pavers("d3bf9f"))
    if m.detail:
        ribbon(m,podium,podium,5.82,18.29,22,"948476",.11,.24)
    # Pool is tucked into the southeast corner left by the diagonal.
    roof_pool(m,-12.61,-13.79,18.37,15.72,5.04,"ead7bd")
    terrace(m,-4.12,-3.96,18.37,2.69,12.39,3)
    terrace(m,-27.81,-15.48,18.37,7.2,2.73,2)
    m.light(-12.46,-13.82,20.14,10.49,"67e3f1")
    body=[(-40.32,-17.23),(-34.11,-17.23),(-4.39,11.96),(-4.39,17.69),(-40.32,17.69)]
    m.prism(body,18.37,133.76,blue,"8e989c")
    for j,w in enumerate(m.walls(body)):
        n=max(2,round(w.length/2.79))
        width=w.length/n
        if m.detail:
            for i in range(1,n):
                w.panel(width*i,18.46,.19,115.24,"9ebbc9",.095)
            for i in range(34):
                w.panel(w.length/2,18.39+3.389*i,w.length,.35,"7994a1",.06)
        w.box(w.length/2,133.04,w.length+.35,.62,.75,cream,.22)
        if j in (0,2):
            w.panel(w.length/2,18.37,w.length,114.62,curtain("395e73"),.15)
            balconies(m,w,w.length*.5,18.37,133.04,w.length-.27,34,cream,rail,1.67)
        elif j==1:
            for q in (.15,.85):
                w.box(w.length*q,18.37,.42,.46,115.24,cream,.27)
            for q in (.046,.954):
                balconies(m,w,w.length*q,18.37,133.04,3.66,34,cream,rail,1.12)
        else:
            w.box(.38,18.37,.81,.49,115.24,cream,.28)
            for q in (.22,.79):
                balconies(m,w,w.length*q,18.37,133.04,9.16,34,cream,rail,1.58)
            w.panel(w.length/2,18.37,6.23,114.75,glass("375366"),.17)
            w.box(w.length/2,18.37,1.72,.65,115.91,cream,.44)
    head=[(-37.82,-10.18),(-12.56,14.73),(-37.82,14.73)]
    facade(m,head,133.76,139.87,glass("445e6c"),"b6c4ca",bay=2.31,pier=.21,
           floors=2,belt=.39,crown=washed("d4e4e2"),cap="aeb7b6")
    if m.detail:
        for x in (-33.14,-25.83):
            m.column(x,10.25,139.87,2.15,.17,shadow,12)
    m.light(-37.82,-10.18,139.91,6.32,"ff835e",True)
