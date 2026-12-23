"""Illustrated sports grounds set out from the city's field and seating points."""
from math import sin, cos, pi, tau
from art import circle, edges, rectangle, along

PLACE=dict(name="Boston Common ballfields",group="detail",at=[-71.06570944,42.35511114],
           angle=18.23,order=98,view=[-138,-99,1.4,17.95,46,-66],detail=122,frame=624,
           clear=[[-150.3,-176,25,5],[-186.3,-149.5,6,19]])

# The two home plates are offset from the athletic field markers towards
# the pair of dugouts flanking each one. Draw a fresh outfield arc.
PLATES=[(-127.55,-30.7,pi+.073),(-174.25,-163.6,.096)]


def outfield(x,y,a,r):
    c,s=cos(a),sin(a)
    def pt(u,v):
        return (x+u*c-v*s,y+u*s+v*c)
    return [pt(-8,4),pt(-8,-2),pt(-2,-8),pt(4,-8),pt(r,-8)]+[
        pt(r*cos(i*pi/36),r*sin(i*pi/36)) for i in range(19)]+[pt(-8,r)]


FIELDS=[outfield(*home,r) for home,r in zip(PLATES,[59,65])]
CLAY="e4aa71"
SAND="e9c492"
GRASS="9dcc64"
WHITE="fff9df"
NET="315760"


def fence(m,points,h,col,top):
    for a,b in zip(points,points[1:]):
        n=max(1,round(((a[0]-b[0])**2+(a[1]-b[1])**2)**.5/3.21))
        m.beam((*a,h),(*b,h),.087,top,4)
        if m.detail:
            m.beam((*a,.68),(*b,.68),.05,col,4)
            for i in range(n):
                x,y=along(a,b,i/n)
                m.column(x,y,.23,.061,h-.2,col,4)


def diamond(m,x,y,angle,grass):
    c,s=cos(angle),sin(angle)
    def p(a,b):return x+c*a-s*b,y+s*a+c*b
    centre=p(8.77,8.77)
    if grass:
        ring=[p(-3.4,-2.85),p(18.94,-3.27)]+[p(10.37+15.38*cos(j*pi/20),10.37+15.38*sin(j*pi/20)) for j in range(11)]+[p(-3.26,18.53)]
        m.cap(ring,.203,CLAY)
        m.cap(rectangle(*centre,14.47,14.47,angle),.232,"87bb52")
        m.cap(circle(*centre,1.94,12),.259,CLAY)
    else:m.cap(circle(*p(9.9,9.9),19.17,24),.204,SAND)
    if m.detail:
        for u,v in ((0,0),(0,17.54),(17.54,0),(17.54,17.54)):
            m.cap(rectangle(*p(u,v),.92,.92,angle),.263,WHITE)
        m.cap(rectangle(*centre,.73,.26,angle),.274,WHITE)
        for i in (0,1):
            path=[p(-3,-.127),p(55,-.127),p(55,.127),p(-3,.127)]
            if i:path=[p(-.127,-3),p(-.127,55),p(.127,55),p(.127,-3)]
            m.cap(path,.266,WHITE)
        fence(m,[p(-6,11.87),p(-6,-1.66),p(-2.12,-6),p(11.35,-6)],4.17,NET,NET)


def courts(m):
    a=-.1273
    y=-131.625
    x=-75.61
    m.cap(rectangle(x,y,34.08,37.52,a),.208,"ca896e")
    corners=rectangle(x,y,34.21,37.73,a)
    fence(m,corners+corners[:1],3.12,NET,NET)
    for x,y in [(-83.15,-130.66),(-68.07,-132.59)]:
        def p(u,v):return x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a)
        m.cap(rectangle(x,y,12.43,25.56,a),.24,"459098")
        m.cap(rectangle(x,y,11.16,23.92,a),.253,"5489aa")
        for u,d in ((0,12.8),(4.13,23.77),(-4.13,23.77),(5.49,23.77),(-5.49,23.77)):
            m.cap(rectangle(*p(u,0),.128,d,a),.28,WHITE)
        for v,w in ((11.9,11.08),(-11.9,11.08),(6.4,8.29),(-6.4,8.29)):
            m.cap(rectangle(*p(0,v),w,.13,a),.283,WHITE)
        m.box(x,y,.28,12.07,.066,.86,NET,a)
        m.box(x,y,1.12,12.07,.088,.082,WHITE,a)


def stands(m,x,y,a):
    # Three six-bench aluminum sections mounted on A frames.
    m.cap(rectangle(x,y,28.3,3.12,a),.21,"baad9e")
    def p(u,v):return x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a)
    for u in (-9.34,0,9.34):
        for j in range(5):
            m.box(*p(u,.56*(j-2)),.66+j*.31,8.82,.32,.095,"e5e3da",a)
            if m.detail:
                m.box(*p(u,.56*(j-2)-.26),.25+j*.31,8.82,.32,.092,"aab9c0",a)
        for du in (-4,0,4):
            q=u+du
            m.beam((*p(q,-1.46),.28),(*p(q,1.46),1.98),.086,NET,4)
            m.column(*p(q,1.32),.18,.056,2.41,NET,4)
        m.box(*p(u,1.32),2.5,8.93,.08,.12,NET,a)


def build(m):
    with m.drape():
        for field in FIELDS:m.cap(field,.128,GRASS)
        diamond(m,*PLATES[0],True)
        diamond(m,*PLATES[1],False)
        stands(m,-150.33,-175.95,pi+.116)
        stands(m,-186.28,-149.54,pi/2+.062)
        courts(m)
        fence(m,FIELDS[0][5:-1],1.51,NET,"eacf60")
