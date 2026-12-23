"""Darrell K Royal–Texas Memorial Stadium · Austin, Texas."""
from math import cos, hypot, pi, sin
from art import (
    along, ashlar, brick, ceramic, curtain, display, edges, glass, lit, lit_stone, metal,
    rectangle, seats, turf, window,
)
from details import flag, hip
from architecture import arcade, facade, mechanical

PLACE = {'name': 'Darrell K Royal–Texas Memorial Stadium',
 'at': [-97.73251614, 30.28366048],
 'angle': -4.45,
 'group': 'attraction',
 'order': 9,
 'view': [0, 0, 16, 16.93, 41, 155.45],
 'detail': 194,
 'replace': [[-1.11, 36.79, 3, 3], [-1.91, -104.21, 3, 3]],
 'clear': [[0, 8, 201, 228]],
 'anchor': [0, -104, 39]}


def fascia(m,plan,z,h,tint,out=.10):
    for face in m.walls(plan):
        face.panel(face.length/2,z,face.length,h,tint,out)


def rake(m, near, far, z, h, color, concrete, *, rows=14, aisles=6, base=-3, portals=True, ends=(True, True)):
    """Stepped seating between two concourse edges, with radial aisles."""
    a,b=near
    c,d=far
    tier=seats(color)
    count=rows if m.detail else 1
    def edge(t):
        return along(a,c,t),along(b,d,t)
    for i in range(count):
        s,t=i/count,(i+1)/count
        left,right=edge(s)
        u,v=edge(t)
        low,top=z+s*(h-z),z+t*(h-z)
        if m.detail:
            m.quad((*left,low),(*right,low),(*right,top),(*left,top),tier)
            low=top
        m.quad((*left,low),(*right,low),(*v,top),(*u,top),tier)
    m.quad((*a,base),(*b,base),(*b,z),(*a,z),concrete)
    m.quad((*c,base),(*d,base),(*d,h),(*c,h),concrete)
    # Adjacent sections share the internal divider.
    for show,(p,q) in zip(ends,((a,c),(b,d))):
        if show:
            m.quad((*p,base),(*q,base),(*q,h),(*p,z),concrete)
    if not m.detail or not aisles:
        return
    width=max(hypot(b[0]-a[0],b[1]-a[1]),hypot(d[0]-c[0],d[1]-c[1]))
    for i in range(aisles):
        center=(i+.5)/aisles
        def mark(s,t,w,tint,above):
            def point(k,j):
                p,q=edge(k)
                return (*along(p,q,center+w*j/width),z+k*(h-z)+(h-z)/rows+above)
            m.quad(point(s,-1),point(s,1),point(t,1),point(t,-1),tint)
        mark(0,1,.68,"d5c5ae",.06)
        if portals and i%2==0:
            mark(.57,.7,1.87,"3a3b3a",.12)


def sportlight(m,x,y,z,axis,r=16):
    """A bank of floodlights inset into a canopy or on a stand."""
    m.box(x,y,z,5.39,.63,1.55,"575e64",axis)
    if m.detail:
        for j in range(6):
            u=(j-2.5)*.86
            m.box(x+u*cos(axis),y+u*sin(axis),z+.19,.73,.75,1.17,lit("fff5da"),axis)
    m.light(x,y,z+.64,r,"fff3d6",True)


def football(m,z):
    """A regulation-size gridiron with plain end zones. All distances in metres."""
    white="fff7de"
    for j in range(10):
        m.cap(rectangle(0,(j-4.5)*9.144,48.77,9.144),z,turf("66934e" if j%2 else "5b8947"))
    for side in (-1,1):
        m.cap(rectangle(0,side*50.292,48.77,9.144),z,turf("c35f26"))
        m.cap(rectangle(side*24.56,0,.69,110.41),z+.077,white)
        m.cap(rectangle(0,side*55.01,49.81,.48),z+.078,white)
        m.column(0,side*56.3,z,.24,3,"eab748",6)
        m.wire((0,side*56.3,z+2.8),(0,side*54.86,z+3.16),.162,"f3cc4e")
        m.wire((-2.82,side*54.86,z+3.16),(2.82,side*54.86,z+3.16),.146,"ffe26e")
        for s in (-1,1):
            m.wire((s*2.82,side*54.86,z+3.16),(s*2.82,side*54.86,z+10.85),.146,"ffe26e")
    for j in range(-10,11):
        m.cap(rectangle(0,j*4.572,48.77,.214 if j%5 else .39),z+.062,white)
    if m.detail:
        for j in range(-49,50):
            if j%5:
                for x in (-23.75,-5.56,5.56,23.75):
                    m.cap(rectangle(x,j*.9144,.72,.15),z+.078,white)


def build(m):
    stone=ashlar("ccafa0")
    cream=lit_stone("e6d0b0")
    concrete="c2b4a5"
    rust=brick("b66c43")
    steel=metal("778185")
    screen=display("c56f38")
    tile=ceramic("b34e32")
    suite=curtain("506775")
    m.box(0,1,-5,92,139,8.24,"b5ae9e",top=turf("52824a"),bottom=False)
    football(m,3.33)
    # Lower bowl. Wider corners to the north wrap into the end-zone galleries.
    a=[(-33,-57),(-27,-62),(27,-62),(33,-57),(33,52),(26,61),(-26,61),(-33,52)]
    b=[(-74,-76),(-44,-96),(44,-96),(74,-76),(74,70),(52,109),(-52,109),(-74,70)]
    for i,(near,far) in enumerate(zip(edges(a),edges(b))):
        rake(m,near,far,4.03,21.54,"d08b5f" if i%2 else "d59b71",concrete,
             rows=25,aisles=[3,7,3,12,4,9,4,12][i],ends=(False, False))
    # Distinct upper sideline stands. The west side carries a press box and roof.
    for s in (-1,1):
        x=s*88.6
        top=48.1 if s<0 else 41.72
        rake(m,[(s*57,-70),(s*57,72)],[(s*100,-78),(s*100,79)],26.12,top,
             "dab69c" if s<0 else "ddad8b",concrete,rows=30,aisles=13,base=21.56)
        m.box(s*86.5,0,-5,26,158,26.56,stone,bottom=False,top=concrete)
        m.box(s*66,0,21.55,17.98,143.8,4.51,suite,top="b5aa97")
        fascia(m,rectangle(s*66,0,17.98,143.8),25.21,.78,cream)
        m.box(s*107.42,0,-6,14.82,155,top+5.5,stone,bottom=False,top="b0afa9")
        w=m.wall((s*114.89,-77.5*s),(s*114.89,77.5*s))
        for j in range(15):
            u=5.17+j*10.33
            w.box(u,2,1.24,3.1,top-1.51,cream,1.5)
            if m.detail and j<14:
                for z in (11,18,25,32):
                    w.panel(u+5.17,z,7.61,3.48,window("514941"),.28)
        for y in (-58,-19,19,58):
            m.box(s*115,y,-4,10.45,9.65,top+5.97,rust,bottom=False,top=cream)
            hip(m,s*115,y,top+1.97,11,10.21,2.34,tile)
        for y in (-54,-18,18,54):
            z0=68.61 if s<0 else 65.5
            for dy in (-4,4):
                m.column(s*105,y+dy,top-.53,.53,z0-top+.53,steel,6)
            for j in (-1,0,1):
                sportlight(m,s*105,y+j*5.28,z0,pi/2,19)
            m.light(s*59,y,34,41,"fff1cc")
    facade(m,rectangle(-99,0,19,121),48.25,63.5,suite,cream,bay=6.2,pier=.53,floors=3,belt=.77,crown=cream)
    m.box(-100,0,63.5,23.6,124,.94,cream,top="beb9ad")
    mechanical(m,-100,1,64.44,13.14,27.4,4.92,steel)
    # Curved north grandstand, with the east and west ends turned inward.
    for i,(near,far) in enumerate([([(68,66),(49,98)],[(104,83),(69,132)]),
                                     ([(49,98),(-49,98)],[(69,132),(-69,132)]),
                                     ([(-49,98),(-68,66)],[(-69,132),(-104,83)])]):
        rake(m,near,far,25.23,43.33,"d2aa90",concrete,rows=19,aisles=10 if i==1 else 4,base=18.7,ends=(i==0,i==2))
    arcade(m,rectangle(0,137.24,151.43,16.8),13.5,stone,window("494644"),bay=8.6,arch=True,sides=[2])
    facade(m,rectangle(0,137.24,151.43,16.8),13.5,37.1,glass("58575a"),cream,bay=7.4,pier=2.6,
           floors=4,belt=2.6,rail=stone,cap="b3a897",crown=cream)
    for s in (-1,1):
        m.box(s*80.5,100,-5,25,24,36.4,rust,-s*.58,bottom=False,top=cream)
    # The low south end is capped by suites and a broad display.
    block=[(-62,-112),(-41,-118),(-41,-149),(36,-149),(36,-117),(58,-110),(45,-94),(-46,-94)]
    arcade(m,block,9.4,cream,window("514c41"),bay=8)
    facade(m,block,9.4,20.31,suite,stone,bay=6.1,pier=1.7,floors=3,belt=.93,cap="b8b8b3")
    m.box(0,-99,20.31,55.14,7.48,19.82,steel,top=cream)
    m.wall((27.57,-95.24),(-27.57,-95.24)).panel(27.57,22.11,52.58,16.43,screen,.22)
    if m.detail:
        for x in (-31,31):
            flag(m,x,-99,20.31,14,1.31)
