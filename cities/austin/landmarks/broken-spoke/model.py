"""Broken Spoke · Austin, Texas."""
from math import cos, sin, tau
from art import lit, lit_stone, metal, standing_seam, warm, washed
from details import bench
from lofts import canvas

PLACE = {'name': 'Broken Spoke',
 'at': [-97.78522301, 30.24086912],
 'angle': 35.59,
 'group': 'attraction',
 'order': 34,
 'view': [0, 6.7, 3.2, 19.185, 57, 170.41],
 'detail': 67,
 'replace': [[1.71, 0.49, 3, 3]],
 'anchor': [4, 17, 7.6],
 'clear': [[0, 19, 32, 9]]}


def awning(m, face, s, z, w, depth, fall, canvas, stripe=None, count=12):
    """Sloped fabric roof with a short valance."""
    n=count if stripe and m.detail else 1
    for j in range(n):
        a,b=s+w*(j/n-.5),s+w*((j+1)/n-.5)
        paint=canvas if j%2==0 else stripe
        u,v=face.pt(a,z-fall,depth),face.pt(b,z-fall,depth)
        m.quad(u,v,face.pt(b,z),face.pt(a,z),paint)
        m.quad(face.pt(a,z-fall-.28,depth),face.pt(b,z-fall-.28,depth),v,u,paint)
    for x in (s-w*.5,s+w*.5):
        m.tri(face.pt(x,z),face.pt(x,z-fall,depth),face.pt(x,z-fall),canvas)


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


def build(m):
    red="ae3528"
    dark="712b24"
    yellow=lit_stone("ebc171")
    wood="764d36"
    metalroof=standing_seam("98978a")
    black=metal("423633")
    m.box(3.33,-1.05,-2.35,24.85,35.44,5.48,red,top=False)
    gable(m,3.33,-1.05,3.13,24.91,35.46,2.58,metalroof,red,across=False)
    for x,y,w,d,h in [(-12.21,6.47,13.84,7.39,2.99),(-7.26,13.26,9.26,6.61,3.04),
                      (12.81,14.12,12.19,6.04,3.48)]:
        m.box(x,y,-1.04,w,d,h+1.04,red,top=metalroof)
        m.box(x,y,h,w+.26,d+.29,.19,dark,top=metalroof)
    face=m.wall((14.82,17.24),(-10.94,17.24))
    # Broad, shallow wooden porch.
    face.box(12.8,-.69,25.5,3.14,1.08,wood,1.12,top="b49672")
    face.box(12.82,.26,25.53,1.26,2.97,red,-.46)
    for i in range(8):
        u=1.92+i*3.13
        if i in (3,4):
            face.panel(u,.4,2.4,2.31,black,.24)
            face.panel(u,1.31,1.62,.86,warm("775439"),.27)
        else:
            face.panel(u,1.18,1.88,1.23,warm("5e3c2b"),.24)
        face.box(i*3.14+.28,.28,.19,.19,2.71,dark,2.39)
    awning(m,face,12.92,3.49,26.22,2.87,.66,standing_seam("b4402e"))
    face.box(12.93,2.57,26.35,.17,.27,red,2.76)
    face.box(11.62,3.48,11.46,.22,.91,washed("9a251c"),.29)
    for z in (3.53,4.35):
        face.panel(11.62,z,11.34,.066,lit("ffae43"),.42)
    # A spoked wheel in each end of the ridge.
    for wall,u in [(face,11.61),(m.wall((-9.11,-18.85),(15.75,-18.85)),12.44)]:
        for j in range(12):
            def pt(i,r):
                return wall.pt(u+r*cos(tau*i/12),4.81+r*sin(tau*i/12),.14)
            m.wire(pt(j,.065),pt(j,.78),.057,yellow)
            m.wire(pt(j,.78),pt(j+1,.78),.094,yellow)
    if m.detail:
        for s in (-1,1):
            x=3.33+s*12.46
            for j in range(42):
                m.box(x,-18.42+j*.81,.02,.083,.073,3.05,dark)
            for j in range(6):
                m.box(3.33+s*12.53,-16.39+j*3.29,1.03,.11,1.01,1.28,warm("61422b"))
        for x in (-7.36,1.1,11.39):
            for z in (.15,.29):
                m.box(x,20.84-z*2.5,z,3,.42,.16,wood)
            bench(m,x+1.5,21.45,.34,2.05)
        for j in range(6):
            m.column(-5.6,-15.12+j*5,.1,.23,4.43,black,8)
        for j in range(25):
            face.box(.77+j*1.02,2.68,.13,.21,.08,lit("ffd676"),2.91)
    service=m.wall((-9.11,-18.85),(15.75,-18.85))
    service.panel(12.46,.16,4.54,2.57,dark)
    service.box(12.46,2.76,4.91,.66,.13,metalroof,.33)
    for s in (-1,1):
        service.panel(12.46+s*1.1,.28,2.03,2.29,red,.103)
        service.box(12.46+s*5.19,1.37,1.61,.22,.96,black,.1)
        if m.detail:
            for i in range(5):
                service.panel(12.46+s*5.19,1.43+i*.18,1.55,.074,"999082",.26)
    with m.drape():
        m.cap([(-17,20.19),(20,19.1),(19.7,39),(-16.82,38.1)],.134,"cdaf88")
        m.tree(17,24,.22,8.72,"oak")
        if m.detail:
            from streetscape import car
            car(m,-12,24,.21,.21,"608b94",True)
            car(m,12.5,25,.21,-.27,"c0894a")
            car(m,9.38,25.15,.21,-.13,"e3d9c1")
    for j in range(6):
        m.light(*face.pt(2.6+j*4.14,2.62,2.16),4.51,"ffc26f",True)
