"""The Chrysler Building. Measured shoulders from CityGML 1036156.
Repeated arched vaults and a sweep of bright-edged triangular windows.
"""
from math import sin, cos, pi, sqrt
from art import metal, glass, warm, window, washed, lit, masonry, scale, rectangle, along
from details import roundel

PLACE = dict(name="Chrysler Building", at=[-73.9753663,40.7516436], angle=-29,
             group="tower", order=9, replace=[[0,0,36,39]],
             view=[2.9,-1.9,204,16.78,66,134], detail=48, frame=375)
X,Y=2.9,-1.91
PEARL="f7efdc"
LIME="e5dac4"
SHADE="b2a591"
STEEL=metal("a1b4c7")
SILVER=metal("e0edf4")
NICKEL=metal("92a0af")
SASH="61595b"
TINT=glass("486077")
DARK=glass("2b445f")
BULB=lit("fff5d6")


def pane(i,f,seed):
    k=(i*13+f*23+seed*19+i*f*11)%32
    return warm("627486") if k<5 else window("495f71") if k<8 else TINT if k<21 else DARK


def mass(m,shape,z,top,floors):
    m.prism(shape,z,top,LIME if m.detail else masonry(LIME),cap=SHADE)
    m.prism(scale(shape,1.009,X,Y),top-.96,top+.16,PEARL,cap=SHADE)
    if not m.detail:return
    for j,w in enumerate(m.walls(shape)):
        n=max(2,round((w.length-.8)/2.73))
        span=(w.length-1.1)/n
        height=(top-z-.93)/floors
        for i in range(n):
            s=.55+(i+.5)*span
            if i%2 and span>2.3:
                w.panel(s-span*.5,z+.1,.47,top-z-.36,PEARL,.08)
            for f in range(floors):
                w.panel(s,z+.73+f*height,span*.57,height*.58,pane(i,f,j),.087)
        for s in (.34,w.length-.34):
            w.box(s,z,.72,.48,top-z+.22,PEARL,.12)


def base(m):
    def hplan(x,a,b,c,y1,y2):
        return [(x,y1),(a,y1),(b,-14.37),(c,-14.37),(c,10.54),
                (b+(.1 if b<26 else -.7),10.54),(a+4.5 if x<-24 else b,y2),
                (x,y2),(x,10.54),(-10.7,10.54),(-10.7,-14.37),(x,-14.37)]
    plinth=[(-27.74,-32.21),(22.8,-32.25),(25.3,-14.37),(34.1,20.2),(34.1,28.47),(-27.74,28.47)]
    main=hplan(-27.74,22.8,25.3,20.17,-32.2,28.47)
    main[5:7]=[(31.5,10.54),(34.1,20.2),(34.1,28.47)]
    upper=hplan(-21.88,23.71,25.3,20.17,-26.23,22.6)
    upper[5:7]=[(28.3,10.54),(28.3,22.6)]
    step=hplan(-19.44,24.0,25.3,18.04,-23.48,19.87)
    mass(m,plinth,-1,27,7)
    mass(m,main,27,67,11)
    mass(m,upper,67,90,6)
    mass(m,step,90,101,3)
    mass(m,rectangle(X,Y,26.7,37.8),101,113,3)
    w=m.walls(plinth)[5]
    s=w.length*.5
    w.box(s,.1,13.3,1.18,17,"c7b697",.42)
    w.panel(s,.05,10.4,16.5,warm("405365"),1.08)
    if not m.detail:return
    for j in range(9):
        w.panel(s+(j-4)*1.14,.12,.23,16.5,NICKEL,1.16)
    for j in range(3):
        w.box(s,15+j,13.47-j*3.3,1,2.17,PEARL,1.27)
    for w in m.walls(step):
        w.panel(.5*w.length,95.67,w.length,2.94,"958779",.11)
        for i in range(int(w.length//5)):
            roundel(w,(i+.5)*w.length/(w.length//5),97.22,.93,PEARL,"c8bdaa",.15,.13,10)
    for x in (-19.4,25.27):
        for y in (-23.43,19.81):
            m.column(x,y,96,.52,6,NICKEL,10,1.65)
            m.column(x,y,101.93,1.69,.57,SILVER)
            for j in range(3):
                m.box(x-.047,y,101.7+j*.48,6+j*1.45,1.12,.49,STEEL)


def shaft(m):
    body=rectangle(X,Y,27.1,32.5)
    m.prism(body,113,204,PEARL if m.detail else masonry(PEARL),cap=SHADE)
    m.box(X,Y,204,26.6,31,9.5,LIME)
    for w in m.walls(body):
        s=.5*w.length
        w.box(s,113,12.33,1.14,101,LIME,.17)
        for side in (-1,1):
            for u in (1.17,4.32):
                a=s+side*u
                w.panel(a,113,2.26,101,"796f68",.78)
                w.box(a,113,.33,.63,101.6,PEARL,1)
                if not m.detail: continue
                for i in (-1,1):
                    for f in range(27):
                        w.panel(a+i*.588,113.7+f*3.72,.88,2.05,pane(i+5,f,int(a)),.84)
            for u in (.05,2.7,5.87):
                w.box(s+side*u,113,.53,.72,101.28,PEARL,.88)
            if not m.detail:continue
            width=s-6.18
            n=4 if width>8 else 3
            for f in range(27):
                z=113.69+f*3.72
                d=1 if f<24 else .76
                w.panel(s+side*(6.18+width/2),z-.13,width*d,2.39,"706566",.04)
                for i in range(n):
                    w.panel(s+side*(6.2+width*(i+.5)/n),z,1.62,2.08,pane(i,f,int(s)),.14)
                w.box(s+side*(6.23+width/2),z+2.29,width-.08,.33,.89,PEARL,.11)
            w.panel(s+side*(6.18+width/2),204,width,1.57,PEARL,.22)
            w.box(s+side*(s-.4),204,.78,.87,9.9,PEARL,.21)


def eagle(m,w,s):
    """A hooked bill, a brow ridge and three bands stepping into the breast."""
    def p(u,z,d):return w.pt(s+u,z+214,d)
    m.beam(p(0,-5.7,-.93),p(0,-1.1,2.39),.62,STEEL,6,1.23)
    m.beam(p(0,-1.11,-.5),p(0,-.62,3.3),1.37,SILVER,8,.81)
    if m.detail:
        for i in range(3):
            m.beam(p(0,-1+i*.1,.87*i+.1),p(0,-.97+i*.1,.87*i+.54),
                   1.56-i*.23,NICKEL,8,1.54-i*.23)
        for a in (-1,1):
            m.beam(p(.59*a,.16,2.71),p(.54*a,-.26,3.64),.16,SILVER,5,.1)
            m.beam(p(.56*a,-.37,3),p(.72*a,-.37,3),.17,DARK,6)
    m.beam(p(0,-.57,3),p(0,-.55,4.29),.718,STEEL,7,.48)
    m.beam(p(0,-.51,4.18),p(0,-1.36,4.28),.48,SILVER,7,.11)


def vault(m,r,rise,top,paint,steps,base):
    """Barrel over each elevation, bounded by the diagonals of a square."""
    for w in m.walls(rectangle(X,Y,r*2,r*2)):
        for j in range(steps):
            def pair(a):
                u=r*sin(a)
                z=top-rise*(1-cos(a))
                return w.pt(r+u,z),w.pt(r+u,z,abs(u)-r)
            a,b=pair(pi*(j/steps-.5))
            c,d=pair(pi*((j+1)/steps-.5))
            m.quad(a,c,d,b,paint)
            m.quad((*a[:2],base),(*c[:2],base),c,a,paint)


def crown(m):
    ring=rectangle(X,Y,20.6,20.6)
    m.prism(ring,213.51,240,"a9a6a6" if m.detail else masonry(LIME))
    for w in m.walls(rectangle(X,Y,27.3,27.3)):
        s=w.length/2
        w.box(s,213.5,12.27,2.18,21.9,LIME,.01)
        w.arch(s,212.46,13.66,31.96,PEARL,1.17,24)
        for x in (0,-4.2,4.2):
            a=s+x
            z=239.9 if not x else 235.56
            if x==0:
                w.arch(a,212,3.63,z-212,"716763",1.23)
                w.panel(a,211,.38,28.94,PEARL,1.34)
            w.panel(a,z+1.08,1.37,1.5,TINT,1.3)
            for f in range(7 if x==0 else 6):
                for u in ((-.97,.97) if x==0 else (0,)):
                    w.panel(a+u,213.93+f*3.51,1.49,2.1,pane(int(a),f,9),1.28)
        for side in (-1,1):
            w.box(s+side*8.39,214,3.45,4.72,21.52,LIME,-1.93)
            if m.detail:
                w.box(s+side*7.31,214,.49,3.92,23.19,PEARL,-1.26)
                w.box(s+side*10.23,214,.56,2.1,19.4,PEARL,-.69)
                w.box(s+side*11.85,214,2.9,1.4,18.5,"ada697",-.77)
                for f in range(6):
                    w.panel(s+side*8.59,214.1+f*3.51,1.25,2.17,pane(2,f,4),.51)
                    if f<5: w.panel(s+side*11.81,214.1+f*3.51,1.37,2.17,pane(1,f,7),.23)
                m.light(*w.xy(s+side*9.87,2.5),214.15,15.2,"ffe4b7")
    # The airier top two arches take a taller parabola.
    tiers=[(13.5,14,250.55,11),(12.02,13.3,256.81,9),(10.49,12.15,263.29,9),
           (9.13,11.36,269.52,7),(7.04,10.66,276.63,5),(4.39,9.63,284.2,3),
           (2.77,10.54,292.17,3)]
    for j,(r,h,z,n) in enumerate(tiers):
        vault(m,r,h,z,STEEL if j%2==0 else NICKEL,26 if m.detail else 10,z-h-2.)
        for w in m.walls(rectangle(X,Y,r*2,r*2)):
            def p(a,t,d=.09):
                return w.pt(r+r*sin(a)*t,z-h+h*cos(a)*t,d)
            step=(2.31 if j<5 else 1.89)/n
            R,H,Z=tiers[j-1][:3] if j else (7.32,7.11,244.42)
            def lower(a):
                # Meet the crown arc beneath the window without cutting a
                # triangle off where the two tiers have different centres.
                lo,hi=.07,.77
                for _ in range(10):
                    t=(lo+hi)/2
                    target=Z-H+H*sqrt(max(0,1-(r*t*sin(a)/R)**2))
                    if z-h+h*t*cos(a)<target:lo=t
                    else:hi=t
                return hi+.012
            for i in range(n):
                a=step*(i-(n-1)/2)
                t0=lower(a)
                l=a-step*.46
                b=a+step*.46
                big=[p(l,lower(l),.107),p(b,lower(b),.107),p(a,.937,.107)]
                m.tri(*big,BULB)
                q=[along(v,p(a,t0+.097,.44),.30 if m.detail else .39) for v in big]
                m.tri(*q,DARK)
                if m.detail:
                    for x in (-.37,.37):
                        # Stainless ribs catch highlights as the camera turns.
                        m.tri(p(a+step*x,t0+.099),p(a+step*x,.963),p(a+step*(x+.142),.963),SILVER)
                    for f in (.31,.56):
                        def line(i,step):return along(along(q[i],q[2],step),p(a,.5,2),.025)
                        m.quad(line(0,f),line(1,f),line(1,f+.047),line(0,f+.047),SILVER)
            if m.detail:
                m.rail([p(pi*(i/26-.5),1,.05) for i in range(27)],.132,SILVER,5)
                if j in (0,3,5):m.light(*w.xy(r,1.71),z-4,8,"fff4df")
    m.lathe(X,Y,[(1.38,287),(1.12,293),(.88,295.39),(.9,296.25),
                 (.55,302.72),(.37,312.83),(.128,318.89)],SILVER,12)
    m.column(X,Y,318.64,.23,.3,lit("ffc186"),6)
    m.light(X,Y,318.96,3.76,"ffd398",True)


def build(m):
    base(m)
    shaft(m)
    for w in m.walls(rectangle(X,Y,27.1,32.5)):
        for s in (1.18,w.length-1.18):
            eagle(m,w,s)
    crown(m)
