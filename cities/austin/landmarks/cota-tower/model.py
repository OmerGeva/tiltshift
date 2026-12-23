"""Circuit of the Americas Observation Tower · Austin, Texas."""
from math import cos, hypot, pi, sin
from art import along, clear_glass, glass, lit_stone, metal, pavers, seats
from bridges import girder

PLACE = {'name': 'Circuit of the Americas Observation Tower',
 'at': [-97.63792029, 30.13428483],
 'angle': 34.3,
 'group': 'attraction',
 'order': 13,
 'view': [0, 30, 32, 18.002, 60, -104.3],
 'detail': 67,
 'replace': [[0.22, 29.79, 3, 3]],
 'anchor': [0, -6.5, 77],
 'clear': [[0, -6, 11, 22], [0, 27, 30, 36], [0, 48, 55, 18]]}


def rake(m, near, far, z, h, color, concrete, *, rows=14, aisles=6, base=-3, portals=True):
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
    for p,q in ((a,c),(b,d)):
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


def build(m):
    red=lit_stone("e63326")
    dark=metal("394650")
    steel=metal("ecebe4")
    trim=lit_stone("faf7ed")
    rail=metal("a9b5bc")
    m.column(0,-4.73,-2.8,5.14,3.18,"c8bdaa",16)
    m.box(0,-4.73,.38,2.92,2.49,69.66,glass("7097a1"),top=rail)
    for x in (-1.54,1.54):
        for y in (-6.04,-3.42):
            m.box(x,y,.36,.33,.35,69.71,steel)
    # Two open helical ribbons around the core, tied to the exterior diagrid.
    def p(a,r,z):
        return r*cos(a),-4.73+sin(a)*r,z
    n=156 if m.detail else 66
    for s in (0,pi):
        for i in range(n):
            a,b=[s+j*22*pi/n for j in (i,i+1)]
            z,t=[.43+j*69.61/n for j in (i,i+1)]
            m.quad(p(a,1.87,z),p(a,3.11,z),p(b,3.11,t),p(b,1.87,t),steel)
            m.quad(p(a,3.1,z-.33),p(b,3.1,t-.33),p(b,3.1,t),p(a,3.1,z),trim)
            if m.detail:
                m.wire(p(a,3.09,z+1),p(b,3.09,t+1),.06,rail)
    for i in range(12):
        a=i*pi/6
        m.wire(p(a,3.31,.39),p(a,3.31,69.72),.123,trim)
        for j in range(11 if m.detail else 6):
            h=69.1/(11 if m.detail else 6)
            z=.45+j*h
            for s in (-1,1):
                m.wire(p(a,3.38,z),p(a+s*pi/3,3.38,z+h),.125 if m.detail else .177,trim)
    # The viewing platform is cantilevered well beyond the stair cylinder.
    plan=[(-4.74,-15.6),(4.74,-15.6),(5.15,-2.21),(3.71,-.89),(-3.71,-.89),(-5.15,-2.21)]
    m.prism(plan,69.09,70.11,steel,"bcccd1",bottom=True)
    m.box(0,-12.06,70.12,7.16,5.27,.07,clear_glass("7fc8d5"))
    for w in m.walls(plan):
        w.panel(w.length/2,70.1,w.length,1.23,glass("70a0a7"))
        w.box(w.length/2,71.32,w.length,.13,.12,steel)
    for s in (-1,1):
        x=4.46*s
        girder(m,(x,-2.11,65.59),(x,-14.75,69.46),.47,.52,steel)
        girder(m,(x,-4.38,69.5),(x,-6.39,76.25),.28,.35,steel)
        girder(m,(x,-13.48,69.5),(x,-13.48,76.15),.21,.21,steel)
        for j in range(8):
            z=4.51+j*8.55
            y=4.26-.067*z
            m.wire((s*2.47,-3.26,z),(s*4.89,y,z+3.3),.137,trim)
            m.wire((s*2.47,-3.26,z+6.64),(s*4.89,y,z+3.3),.137,trim)
    # A horizontal fan above the stage blends into a climbing veil, then
    # turns through a quarter-circle to form the shade over the lookout.
    count=23 if m.detail else 13
    for j in range(count):
        k=2*j/(count-1)-1
        run=[(27.91*k,66.21-15*k*k,18.96-.47*k*k),(17.01*k,30,17.83),
             (7.15*k,12.48,17.33),(6.44*k,9,17.76),(6.1*k,6.1,19.05),
             (5.95*k,4.12,21.44),(5.66*k,2.91,25.56),(5.07*k,.74,48.7)]
        for i in range(7):
            a=i*pi/12
            run.append((4.91*k,-6.51+6.06*cos(a),70.34+6.06*sin(a)))
        run.extend([(4.95*k,-13.59,76.36),(4.7*k,-19.51,76.22)])
        for a,b in zip(run,run[1:]):
            m.wire(a,b,.165 if m.detail else .273,red)
        if j in (0,count-1):
            for a,b in zip(run,run[1:]):
                girder(m,a,b,.38,.39,red)
    # Tapered backstage block and dark proscenium under the flaring canopy.
    m.prism([(-26,16),(26,16),(23,39),(26,46),(16,42),(-16,42),(-25,46),(-23,39)],
            -2.3,6.52,metal("72808a"),"9ca1a0")
    m.box(0,44,5.15,33,5.4,10.64,dark)
    m.box(0,50.47,-2.8,40,17.5,5.99,"454852",top="63676f")
    for s in (-1,1):
        m.box(18*s,47,3.1,3.2,9.55,13.42,dark)
        m.box(18*s,52.06,8.45,3.06,.57,6.65,metal("192632"))
        girder(m,(s*18,48,14.92),(s*23,57,18.33),.61,.5,steel)
    m.box(0,50.4,15.8,39,13.7,.93,dark)
    if m.detail:
        for y in range(13,59,6):
            w=min(25,y*.536)
            m.box(0,y,16.39+.024*y,2*w,.41,.42,rail)
        for x in range(-14,15,4):
            m.column(x,46.88,4.15,.127,11.68,rail,6)
            m.light(x,50,15.26,8.8,"ffa666",True)
        for x in range(-4,5,2):
            m.box(x,-9.71,75.93,.17,16,.23,rail)
    for z in (6,21,36,51,66):
        m.light(0,-2,z,10.7,"ffe3ba")
        m.light(0,3,z,6.8,"ff4331")
    # Separate banks climb gently away from a flat standing pit.
    m.box(0,65.2,-2,50,12.42,1.7,"a0998d",top=pavers("b1aba5"))
    for j in range(6):
        p,q=(j-3)/3,(j-2)/3
        near=((p*27.8+.76,72-6*p*p),(q*27.8-.76,72-6*q*q))
        far=((p*44.8+1.1,116-9*p*p),(q*44.8-1.1,116-9*q*q))
        rake(m,near,far,1.91,5.95,"505963","b2b1aa",rows=28,aisles=1,portals=False)
    m.box(0,99,4.83,5.8,5.1,2.72,dark,top="868989")
    m.light(0,-12,73.84,8.3,"ffcf96")
    m.light(0,-19.48,76.31,4.2,"ff482b",True)
