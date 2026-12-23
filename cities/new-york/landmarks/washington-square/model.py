"""The alignment of the fountain and arch follows Fifth Avenue at its foot."""
from math import cos,sin,tau,pi
from art import ashlar, rectangle,circle,edges,along,glass,water,washed,lit,glow
from details import lamp,bench,jet,statue,planter

PARK = [(129.64,-69.15),(129.42,67.64),(-158.97,67.62),(-158.74,-69.45)]
PLACE=dict(area=PARK,name="Washington Square Park",order=4,group="park",angle=-32.93,
           at=[-73.99745004,40.73082549],view=[0,24,6,18.42,58,17],
           replace=[[0,54.64,20,8]],clear=[[0,54.5,20,12],[0,0,31,31]],detail=111)
STONE=ashlar("f0dfc6")
WARM=ashlar("ffedd6")
TRIM="fff6de"
CUT="c8b297"
PAVE="d8c7b6"
METAL="475359"
POOL="647079"
Y=54.64


def arch(m):
    w=9.52
    r=4.83
    h=9.47
    # Marble piers, base courses and a real opening through the vault.
    for s in (-1,1):
        x=s*(w+r)/2
        m.box(x,Y,0,w-r,7.05,h,STONE)
        for z,d,t,p in [(0,.61,.6,CUT),(.57,.4,.37,TRIM),(.94,.18,.75,STONE),(1.68,.15,.12,TRIM),
                        (8.81,.26,.29,WARM),(9.09,.5,.45,TRIM)]:
            m.box(x,Y,z,w-r+d,7+d,t,p)
        m.box(x,Y,h,w-r,7,5.94,WARM)
        m.box(x,Y+3.92,.16,3.49,1.16,3.15,STONE)
        m.box(x,Y+4,3.22,3.77,1.39,.36,TRIM)
        if m.detail:
            statue(m,x,Y+4.29,1.54,.76,WARM,STONE)
            m.box(x,Y+3.67,3.76,3.49,.38,4.73,WARM)
    n=28 if m.detail else 12
    def pt(t,v,dr=0):
        return ((r+dr)*cos(t*pi/n),Y+v,h+(r+dr)*sin(t*pi/n))
    for i in range(n):
        a,b,c,d=pt(i,-3.5),pt(i+1,-3.5),pt(i+1,3.5),pt(i,3.5)
        m.quad(a,b,c,d,STONE if i%2 else WARM)
        for p,q in ((a,b),(d,c)):
            m.quad(p,q,(*q[:2],15.43),(*p[:2],15.43),STONE)
        if m.detail:
            for j in range(6):
                v=-3.37+j*1.12
                m.quad(pt(i+.11,v,-.025),pt(i+.89,v,-.025),pt(i+.89,v+.93,-.025),
                       pt(i+.11,v+.93,-.025),CUT)
                m.quad(pt(i+.23,v+.14,-.048),pt(i+.77,v+.14,-.048),pt(i+.77,v+.78,-.048),
                       pt(i+.23,v+.78,-.048),WARM)
    for z,ww,d,t,p in [(15.27,19.38,7.3,.31,TRIM),(15.58,19,7,1.81,STONE),(17.32,19.52,7.53,.34,TRIM),
                       (17.65,20.45,8.2,.37,WARM),(18,20.81,8.71,.35,washed("ffefd2")),
                       (18.34,19.65,7.83,.35,CUT),(18.65,18.81,6.95,2.76,WARM),
                       (21.3,19.1,7.23,.29,TRIM),(21.54,19.46,7.58,.27,WARM)]:
        m.box(0,Y,z,ww,d,t,p)
    m.box(0,Y,21.76,18,6.91,.19,"c6bcaf")
    if not m.detail:
        return
    for s in (-1,1):
        for radius,tint,out,thick in [(0,TRIM,.15,.15),(.26,CUT,.06,.134),(.41,TRIM,.14,.11),(.62,WARM,.18,.13)]:
            m.rail([pt(i,s*(3.53+out),radius) for i in range(n+1)],thick,tint,5)
        for x in [-7.29,7.29]:
            m.box(x,Y+3.52*s,9.63,3.33,.16,5.5,CUT)
            m.box(x,Y+3.6*s,9.88,3.02,.18,5.07,WARM)
            for rr in (1.07,.78):
                m.rail([(x+rr*cos(i*tau/20),Y+3.76*s,12.43+rr*sin(i*tau/20)) for i in range(20)],.12,TRIM,5,True)
            for a in [.3,2,3.44,5.04]:
                m.beam((x+.8*cos(a),Y+s*3.78,12.41+1.2*sin(a)),
                      (x+1.28*cos(a),Y+s*3.74,12.41+2.11*sin(a)),.12,TRIM,6,.26)
            m.light(x,Y+s*4.57,4.21,8.88,"ffe3a5")
            m.light(x,Y+s*4.26,11.37,6.61,"d4e8ea")
        m.box(0,Y+3.61*s,18.81,11.33,.47,2.49,STONE)
        m.box(0,Y+3.82*s,19.16,10.85,.14,1.78,WARM)
        for i in range(-17,18):
            m.box(i*.54,Y+3.84*s,17.12,.25,.52,.35,TRIM)
        m.box(0,Y+s*3.75,14.01,1.13,.96,2.36,WARM)
        m.box(0,Y+4.23*s,15.06,1.31,.18,.28,TRIM)
        for i in range(-4,5):
            if i==0:continue
            m.rail([(i*2.1+.47*cos(j*tau/14),Y+3.6*s,16.48+.52*sin(j*tau/14)) for j in range(14)],.098,TRIM,4,True)
        for x in [-5,0,5]:m.light(x,Y+s*4.71,18.78,6.21,"ffbc65")
    m.light(0,Y,11.74,10.8,"ffdf88")
    for x in range(-13,14,2):
        if abs(x)<5:continue
        m.column(x,Y-5.46,.21,.17,.92,METAL,8)
        m.column(x,Y-5.46,1.04,.18,.12,lit("ffe3a7"),8)


def fountain(m):
    with m.drape():
        # Black granite seats and the central circular plaza.
        m.cap(circle(0,0,18.73,64),.242,PAVE)
        for r in (13.81,16.93,18.58):
            m.cap(circle(0,0,r,64),.273,"ac9e93",[circle(0,0,r-.15,64)])
        m.cap([(-7.75,15.3),(7.75,15.3),(10,44.5),(14.44,49.5),(14.44,63.47),
               (9.61,71.74),(-9.61,71.74),(-14.44,63.47),(-14.44,49.5),(-10,44.5)],.237,PAVE)
        if m.detail:
            m.cap([(-2.1,18.71),(2.1,18.71),(2.1,69.82),(-2.1,69.82)],.261,"e4d9c6")
            for i in range(4):
                a=tau*(i+.5)/4
                def pts(r):
                    return [(r*cos(a+t*.037),r*sin(a+t*.037)) for t in range(-17,18)]
                band=pts(18.26)+pts(19.39)[::-1]
                m.prism(band,.22,.68,"a49a8f",cap="d6cec1")
                m.prism(pts(19.39)+pts(20.45)[::-1],.21,1.12,"afa397",cap="d6cec1")
                for k in (-1,1):lamp(m,21.21*cos(a+k*.56),21.21*sin(a+k*.56),.15,4.12)
            # Suggest short arcs of seats near the plaza.
            for s in (-1,1):
                for i in range(4):bench(m,s*(8.64+i*.98),26.91+5.28*i,.28,2.71,-s*1.76)
                lamp(m,s*10.31,34.83,.26,4.29)
                lamp(m,s*13.47,59.78,.26,4.29)
    n=64 if m.detail else 28
    m.column(0,0,0,12.71,.5,POOL,n)
    m.column(0,0,.5,12.37,.23,"8c8986",n)
    m.column(0,0,.73,12.06,.22,POOL,n,cap=water("69cce4"))
    m.edge(circle(0,0,11.87,n),.98,.24,POOL,7)
    m.column(0,0,.92,1.27,.31,"597b86",20)
    jet(m,0,0,1.21,8.14,width=.22)
    if m.detail:
        for i,(x,y) in enumerate(circle(0,0,.72,12)):
            a=tau*i/12
            jet(m,x,y,1.15,5.2+.57*(i%3),1.15,a,.126,n=7)
            jet(m,x,y,1.18,1.14,5.28,a,.082,n=6)
            m.column(8.77*x,8.77*y,.97,.29,.29,"d8ece6",9)
        for x,y in circle(0,0,11.95,8,pi/8):
            m.column(x,y,.96,.59,.42,POOL,12,.51,cap="aaaca2")
        m.light(0,0,2.54,10.75,"a7e6ff",True)


def build(m):
    fountain(m)
    arch(m)
    if m.detail:
        with m.drape():
            statue(m,57.85,6.76,.16,1.13)
            statue(m,-76.84,11.04,.2,.92)
