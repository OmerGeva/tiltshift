"""UMLAUF Sculpture Garden and Museum · Austin, Texas."""
from math import cos, pi, sin, tau
from art import ashlar, metal, scale, setts, standing_seam, warm, water
from details import bench, boulder, lamp, sedge, shrub
from bridges import girder

PLACE = {'name': 'UMLAUF Sculpture Garden and Museum',
 'at': [-97.76614519, 30.26327646],
 'angle': 44,
 'group': 'attraction',
 'order': 40,
 'view': [8.1, 2, 3.87, 19.847, 47, -110],
 'detail': 67,
 'replace': [[0.53, 0.26, 3, 3], [8.41, 22.46, 3, 3]],
 'anchor': [1, 1, 10.03],
 'clear': [[0.1, 1.8, 20.72, 39.82], [11.81, 17.11, 13, 13], [20.14, 4.2, 15.6, 19.42]]}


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


def gable(m,x,y,z,w,d,rise,roof,wall,*,over=.32,across=True):
    """Pair of pitches and end walls on a rectangular plan."""
    def p(u,v,h):
        return (x+u,y+v,z+h) if across else (x-v,y+u,z+h)
    a,b=(w/2,d/2) if across else (d/2,w/2)
    for s in (-1,1):
        m.tri(p(a*s,-b,0),p(a*s,b,0),p(a*s,0,rise),wall)
        k=a+over
        d0=(b+over)*s
        m.quad(p(-k,0,rise),p(k,0,rise),p(k,d0,-over*rise/b),p(-k,d0,-over*rise/b),roof)


def pond(m,x,y,z,rx,ry,seed=0,*,bank="aba180",color="439998",rise=.27):
    """Irregular shore with a low stone coping, lilies and marsh plants."""
    n=26 if m.detail else 14
    ring=[]
    for j in range(n):
        a=j*tau/n
        r=1+.17*sin(3*a+seed)+.08*cos(5*a-seed)
        ring.append((x+rx*r*cos(a),y+ry*r*sin(a)))
    m.prism(scale(ring,1.072,x,y),z-2.73,z+rise,bank)
    m.cap(ring,z+rise+.053,water(color))
    if m.detail:
        for j in range(0,n,2):
            u,v=ring[j]
            if j%3:
                boulder(m,u,v,z+rise,.78,.54,.42,j+seed,"a39b87","c9b992")
            else:
                sedge(m,u,v,z+rise,.96,j)
            for dx,dy in [(0,0),(.32,.23)]:
                m.column(x*.27+u*.73+dx,y*.27+v*.73+dy,z+rise+.061,.21,.056,"799148",6)


def build(m):
    rock=ashlar("d8c9ac")
    beam="9a653f"
    rim=metal("788589")
    tin=standing_seam("afbcbb")
    windowpane=warm("536966")
    paving=setts("ba835c")
    m.box(-6.46,-5.96,-2.76,5.22,29.94,6.59,rock,top="a6967c")
    m.box(-6.47,-5.97,3.77,5.66,30.41,.26,rim,top=tin)
    m.box(-1.01,.27,-2.79,5.37,33.76,7.15,rock,top=False)
    m.box(2.44,-5.91,-2.6,7.21,20.74,7.26,windowpane,top=False)
    # The steep gable shelters a gallery and an open loggia.
    gable(m,1.16,-.14,4.68,9.93,34.29,3.27,tin,rock,across=False,over=.76)
    m.box(1.26,0,-2.62,10.31,34.66,3.25,rock,top=paving)
    m.box(8.88,-11.1,-2.27,5.78,11.23,2.87,rock,top=paving)
    m.box(8.4,3.74,-2.11,5.42,17.65,2.62,rock,top=paving)
    for y in [-16.92+i*3.36 for i in range(11)]:
        m.box(6.13,y,.51,.32,.31,4.15,beam)
        m.box(-3.72,y,.37,.3,.31,4.29,beam)
        m.box(1.2,y,4.42,10.56,.26,.27,beam)
        if m.detail:
            for x in (-3.72,6.13):
                girder(m,(x,y,4.35),(1.16,y,7.62),.23,.22,beam)
                girder(m,(x,y,3.1),(x+(1.17 if x<0 else -1.17),y,4.43),.19,.16,beam)
    m.box(1.16,-.14,7.91,.33,35.86,.097,rim)
    for z in (1.42,3.86):
        m.box(6.17,-6.41,z,.17,20.51,.127,beam)
    gate=m.wall((-9.09,9),(-9.09,-20.89))
    gate.row(7,2.58,.76,1.8,windowpane)
    gate.box(11.4,.37,3.16,.19,2.66,beam,.14)
    gate.panel(11.4,.52,2.84,2.32,windowpane,.26)
    canopy(m,gate,11.4,3.13,5.33,2.87,rim,tin)
    # Faceted garden pavilion on the outer corner of the gallery.
    m.column(12.38,15.82,-2.2,4.41,6.81,rock,9,cap=rim)
    m.column(12.38,15.82,4.61,4.66,1.46,tin,9,.61)
    m.box(8.44,17.36,-.75,5.11,4.03,4.99,rock)
    m.box(8.36,22.51,-1.76,3.72,3.06,4.84,rock,top=tin)
    for j in range(4):
        m.box(11.32+.47*j,-9.74,-1.01,.54,4.16,1.53-.147*j,rock,top=paving)
    pond(m,21.6,6.98,-.43,5.13,7.46,5,bank="a89b7d",color="488776")
    with m.drape():
        for i,(x,y) in enumerate([(17,-16),(24,-11),(29,-5),(29,10),(18,16),(20,22),
                                  (-12,-14),(-11,9),(0,-21),(30,20)]):
            m.tree(x,y,.14,5.23+(i*31%5),"redbud" if i%3==1 else "oak")
        for x,y,w in [(14,4.7,1.62),(18,-6.3,1.13),(29,4,1.83),(13,-14,1.41),(4,-21,1.44)]:
            m.box(x,y,-.22,w,w,.97,rock,top="b7ada0")
        for j in range(6):
            shrub(m,13.74,2.6*j-4,.14,.78+.19*(j%3),"63814b",7)
    if m.detail:
        for y in (-15.2,-9.21,2.14,7.43):
            bench(m,9,y,.63,2.91,pi/2)
        for y in (-13,-6,1,8,15):
            m.light(4.71,y,4.38,5.65,"ffcb84",True)
        for x,y in [(13,-11),(15,-7),(12,3.12),(12.76,10)]:
            with m.drape():
                lamp(m,x,y,.16,2.81)
    m.light(10,15,4.42,5.27,"ffe4b6")
