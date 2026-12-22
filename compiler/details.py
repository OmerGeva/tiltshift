"""Reusable architectural details. Distances are in metres like art.Model."""
from math import sin, cos, tau, pi, hypot
from art import circle, rectangle, edges, glass, lit, metal, glow, washed, window, spray


def hip(m,x,y,z,w,d,h,paint,ridge=None):
    """Hipped or gabled roof. The ridge follows the longer side."""
    size = abs(w-d) if ridge is None else ridge
    a,b,c,d1=[(*p,z) for p in rectangle(x,y,w,d)]
    if w>=d:
        p,q=(x-size/2,y,z+h),(x+size/2,y,z+h)
    else:
        a,b,c,d1=b,c,d1,a
        p,q=(x,y-size/2,z+h),(x,y+size/2,z+h)
    m.quad(a,b,q,p,paint)
    m.tri(b,c,q,paint)
    m.quad(c,d1,p,q,paint)
    m.tri(d1,a,p,paint)


def flag(m,x,y,z,h,scale=1,us=True):
    m.column(x,y,z,.10*scale,h,"faf0de",7,.062*scale)
    m.dome(x,y,z+h,.17*scale,.17*scale,metal("ffd27c"),7,3)
    if not m.detail:
        return
    def at(u,v):
        return (x+u*scale,y+.42*scale*sin(u*2),z+h-(.22+.10*u+.12*sin(2*u)+v)*scale)
    for i in range(12):
        u=i/3
        for j in range(13 if us else 1):
            dv=2/13 if us else 2
            v=j*dv
            color="fff9ea"
            if us:
                if i<5 and j<7:color="395480"
                elif not j%2:color="d14f48"
            m.quad(at(u,v),at(u+1/3,v),at(u+1/3,v+dv),at(u,v+dv),color)
    if not us:
        m.quad(at(1.71,.65),at(2.37,.64),at(2.23,1.33),at(1.78,1.33),"415978")


def shrub(m,x,y,z,r,tint="548851",n=9):
    m.lathe(x,y,[(.64*r,z),(r,z+.47*r),(.84*r,z+1.24*r),(.32*r,z+1.52*r),(0,z+1.55*r)],tint,n)


def lamp(m,x,y,z=.15,h=3.9,tint="384a4c"):
    m.lathe(x,y,[(.234,z),(.234,z+.24),(.141,z+.37),(.077,z+.7),(.06,z+h-.47),
                  (.22,z+h-.39)],tint,7)
    m.column(x,y,z+h-.39,.22,.33,lit("fff6bb"),8,.26)
    m.column(x,y,z+h-.06,.35,.25,tint,8,.04)
    m.light(x,y,z+h-.18,h*2.05,"ffba63",True)


def bench(m,x,y,z=.16,w=2.2,a=0):
    def pt(u,v):return (x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a))
    for i in (-1,1):
        m.box(*pt(i*w*.38,0),z,.093,.56,.54,"3e5251",a)
    for i in (-1,0,1):
        m.box(*pt(0,.19*i),z+.48,w,.154,.1,"bc7353",a)
    m.box(*pt(0,.235),z+.58,w,.115,.46,"c78356",a)


def statue(m,x,y,z,s=1,paint="385950",stone="e1d4bd"):
    """Simplified cast-bronze standing figure on a stepped plinth."""
    for h,w,d in [(0,2.24,.23),(.23,1.94,.40),(.63,1.51,1.78),(2.41,1.8,.29)]:
        m.box(x,y,z+h*s,w*s,w*s,d*s,stone)
    for dx in (-.21,.21):
        m.column(x+s*dx,y,z+2.7*s,s*.18,1.3*s,paint,6,.23*s)
    m.lathe(x,y,[(r*s,z+h*s) for r,h in [(.59,3.1),(.42,4.24),(.52,4.76),(.18,4.96),(.26,5.12),(.22,5.47),(0,5.55)]],paint,8)
    m.beam((x+.41*s,y,z+4.7*s),(x+.56*s,y-.23*s,z+3.89*s),.16*s,paint)
    m.beam((x-.39*s,y,z+4.7*s),(x-.55*s,y-.28*s,z+4.01*s),.16*s,paint)


def cafe(m,x,y,z=.26,umbrella="529ccc",angle=0,chair="526361"):
    m.column(x,y,z,.067,.83,chair,6)
    m.column(x,y,z+.76,.58,.087,"e1d0b2",10)
    if umbrella:
        m.column(x,y,z+.83,.041,1.77,"c6c0a2",6)
        m.column(x,y,z+2.09,1.56,.48,umbrella,9,.29)
        m.column(x,y,z+2.53,.34,.16,"cde2df",9,0)
    for j in range(3):
        a=j*tau/3+angle
        u,v=x+.91*cos(a),y+.91*sin(a)
        m.box(u,v,z+.44,.44,.48,.084,chair,a)
        m.box(u+.22*cos(a),v+.22*sin(a),z+.47,.06,.48,.42,chair,a)
        for s in (-1,1):
            m.column(u+.14*s*cos(a),v+.14*s*sin(a),z,.041,.48,chair,4)


def planter(m,x,y,z=.26,r=.68,color="635d59",green="649945",bloom=None):
    m.column(x,y,z,r*.69,r*1.18,color,9,r,cap="625442")
    m.column(x,y,z+1.06*r,r*1.04,.145*r,color,9)
    shrub(m,x,y,z+r*1.12,r*.88,green,8)
    if bloom:
        for i in range(5):
            m.dome(x+.59*r*cos(i*1.256),y+.59*r*sin(i*1.256),z+r*2.1,r*.24,.24*r,bloom,5,2)


def jet(m,x,y,z,rise,span=0,angle=0,width=.10,tint=spray("bcf2ff"),n=9):
    """A ballistic water jet. The full arc starts and ends at z."""
    end=1 if span else .49
    def point(i):
        f=end*i/n
        return (x+cos(angle)*span*f,y+sin(angle)*span*f,z+4*rise*f*(1-f))
    for i in range(n):
        m.beam(point(i),point(i+1),width*(1-.68*i/n),tint,4,width*(1-.68*(i+1)/n))


def aerial(m,x,y,z,h,r=1.4):
    """Steel lattice carrying a thinner broadcast mast, beacon and braces."""
    red=lit("ff4c45")
    steel="9caeba"
    for i in range(3):
        a=tau*i/3
        def pt(j,k=0):
            width=r*(1-j*.041)
            return x+width*cos(a+k*tau/3),y+width*sin(a+k*tau/3),z+j*.062*h
        m.beam(pt(0),pt(11),r*.13,steel if i%2 else "a86963",5,r*.085)
        if m.detail:
            for j in range(11):
                m.beam(pt(j),pt(j,1),.075,steel,4)
                m.beam(pt(j,j%2),pt(j+1,1-j%2),.081,steel,4)
                if j%5==0:
                    m.column(*pt(j),.17,h*.073,"c95b58",5)
    for count in range(5):
        m.column(x,y,z+h*(.66+count*.068),.39-count*.047,h*.069,
                 "fff4e4" if count%2 else "d66157",7)
    for t in (.36,.68,1):
        m.column(x,y,z+h*t,.405,.57,red,8)
        m.light(x,y,z+h*t+.28,6,"ff4242",True)


def pediment(w,s,z,width,rise,stone,trim,out=.4):
    """A triangular gable over a classical portico, following the wall angle."""
    a=w.pt(s-width*.5,z,out)
    b=w.pt(s+width*.5,z,out)
    c=w.pt(s,z+rise,out)
    w.model.tri(a,b,c,stone)
    w.model.rail([a,c,b],width*.015,trim,6)
    w.box(s,z-.3,width,.53,.43,trim,out)


def doric(m,x,y,z,h,r,paint,trim):
    """Column with simple projecting base and echinus."""
    n=10 if m.detail else 6
    m.column(x,y,z,r,h,paint,n,r*.78)
    m.column(x,y,z,r*1.21,h*.043,trim,n)
    m.column(x,y,z+h*.939,r*.79,h*.045,trim,n,r*1.22)
    m.column(x,y,z+h*.982,r*1.22,h*.018,trim,n)


def archway(w,s,z,r,thick,depth,tint,trim,out=0,n=14):
    """Open voussoir arch. Z is the springline and s the centre of the opening."""
    def pt(j,d,h):
        a=pi*j/n
        return w.pt(s+d*cos(a),z+d*sin(a),out+h)
    for i in range(n):
        stone=trim if i==n//2 or i==n//2-1 else tint
        for level in (0,-depth):
            w.model.quad(pt(i,r,level),pt(i+1,r,level),pt(i+1,r+thick,level),pt(i,r+thick,level),stone)
        w.model.quad(pt(i,r,0),pt(i,r,-depth),pt(i+1,r,-depth),pt(i+1,r,0),trim)
        w.model.quad(pt(i,r+thick,0),pt(i,r+thick,-depth),pt(i+1,r+thick,-depth),pt(i+1,r+thick,0),stone)


def roundel(w,s,z,r,fill,trim,out=.1,rim=.12,n=16):
    """A medallion in the wall plane, with a contrasting rim."""
    def point(j,rad,d):
        return w.pt(s+rad*cos(tau*j/n),z+rad*sin(tau*j/n),d)
    for j in range(n):
        a=point(j,r-rim,out)
        b=point(j+1,r-rim,out)
        w.model.tri(w.pt(s,z,out),a,b,fill)
        w.model.quad(a,b,point(j+1,r,out+.023),point(j,r,out+.023),trim)


def sash(w,s,z,width,h,fill,trim,out=.074,arched=True):
    """A wooden sash with lintel, keystone and a projecting sill."""
    margin=min(.155,width*.14)
    arch=w.arch if arched else w.panel
    if not w.model.detail:
        w.panel(s,z,width,h,fill,out)
        return
    arch(s,z,width+2*margin,h+margin,trim,out)
    arch(s,z+margin,width,h-margin,fill,out+.04)
    w.box(s,z-.021,width+margin*3,.24,margin,trim,out+.011)
    if arched:
        w.box(s,z+h-.12,width*.26,.24,.34,trim,out+.068)
    w.panel(s,z+margin,width*.056,h-margin*1.4,trim,out+.073)
    count=3 if h>3.6 else 2
    for i in range(1,count+1):
        w.panel(s,z+h*i/(count+1),width,.066,trim,out+.079)


def willow(m,x,y,z,h,seed=0):
    """An off-centre trunk with sprays of trailing oblong foliage.
    A few fine branches break the silhouette around the outside.
    """
    import random
    from art import leaf
    rng=random.Random(seed)
    rand=rng.uniform
    wood="795f43"
    tiers=8 if m.detail else 5
    def p(a,r,t):
        return x+h*r*cos(a),y+h*r*sin(a),z+t*h
    m.beam((x,y,z-.49),p(seed,.069,.37),.048*h,wood,7,.027*h)
    m.ellipsoid(*p(seed,.052,.695),h*.293,h*.256,h*.295,leaf("91bf51"),9,5)
    tones=["9ac458","88bd59","a5c35b","79ad56","adca57","7aad5c"]
    for j in range(tiers):
        a=tau*j/tiers+seed+rand(-.13,.13)
        b=p(a,.197,rand(.43,.49))
        off=rand(.153,.311)
        top=rand(.55,.77)
        tip=p(a,off,top)
        m.beam(p(seed,.05,rand(.21,.33)),b,h*.024,wood,6,h*.014)
        m.beam(b,tip,h*.014,wood,5,h*.008)
        tone=leaf(rng.choice(tones))
        m.ellipsoid(*tip,h*.199,h*.16,h*rand(.178,.237),tone,9,5,a)
        # Each twig arches away from the branch and tapers as it drops.
        for k in range(5 if m.detail else 1):
            phi=a+(k-2)*rand(.126,.252)
            bottom=rand(.059,.367)
            r=off+rand(.098,.207)
            radius=rand(.039,.079)
            color=leaf(rng.choice(tones))
            rings=[]
            curl=rand(-.16,.16)
            for size,t,extent in ((.06,0,.31),(.57,.22,.61),(.81,.51,.76),
                                  (1,.79,.61),(1.39,1,.16),(.53,1.16,-.23)):
                centre=p(phi+curl*t,r+extent*.078,bottom+(top-bottom)*t)
                ring=[(centre[0]+h*size*radius*(.76*cos(phi)*cos(b)-sin(phi)*sin(b)),
                       centre[1]+h*size*radius*(.76*sin(phi)*cos(b)+cos(phi)*sin(b)))
                      for b in (tau*v/6 for v in range(6))]
                if rings:m.sides(rings,last,ring,centre[2],color)
                last=centre[2]
                rings=ring
            if not m.detail:continue
            for s in [-1,1]:
                v=phi+s*rand(.042,.135)
                q=rand(.067,.115)
                short=p(v,r+q,bottom+rand(-.054,.127))
                mid=p(v,r+q+.013,top*.53+bottom*.47)
                m.beam(short,mid,.004*h,color,4,.014*h)
                m.beam(mid,p(v+curl,r,top),.014*h,color,4,.024*h)


def boulder(m,x,y,z,rx,ry,h,seed=0,tint="807c77",facet="998f85"):
    """A low broken ledge with an inclined cap and an irregular base."""
    import random
    rand=random.Random(seed).uniform
    n=9 if m.detail else 6
    a=rand(-2.73,2.73)
    phase=rand(.22,.47)
    rings=[[],[],[]]
    for i in range(n):
        angle=a+tau*(i+rand(-.16,.16))/n
        width=rand(.82,1.21)
        u=cos(angle)*width
        v=sin(angle)*width
        for j,(r,t) in enumerate([(1.06,-.52),(1,.31+rand(-.13,.17)),(rand(.54,.85),.79+u*.163+v*.07)]):
            rings[j].append((x+rx*(u*r-j*.049),y+ry*(v*r+.08*j),z+t*h))
    for j,(lo,hi) in enumerate(zip(rings,rings[1:])):
        for i in range(n):
            m.quad(lo[i-1],lo[i],hi[i],hi[i-1],tint if j==0 or i%3 else facet)
    for i in range(n):
        m.tri(rings[2][i-1],rings[2][i],(x+phase*rx,y,z+.943*h),facet)


def sedge(m,x,y,z,h,seed=0):
    """A fan of curving, tapered blades. One dark core and lighter tips."""
    n=13 if m.detail else 5
    for i in range(n):
        t=seed+i*2.39996
        dx,dy=cos(t)*h,sin(t)*h
        lean=.23+.376*(.5+.5*sin(t*2.612))
        rise=(.531+.279*sin(i*71+seed)+.4*(.67-lean))
        width=.105 if m.detail else .162
        tint=("6a914f","51815a","8eab51","a7bd59","678b44")[i%5]
        def p(u,w):
            return (x+dx*lean*u-dy*w,y+dy*lean*u+dx*w,z+h*rise*(1-(1-u)**1.72))
        if m.detail:
            m.quad(p(0,width),p(0,-width),p(.44,-.056),p(.44,.056),tint)
            m.tri(p(.44,-.056),p(.44,.056),p(1,0),tint)
        else:
            m.tri(p(0,width),p(0,-width),p(1,0),tint)


def visitor(m,x,y,z,variant=0,yaw=0):
    """A small two-tone silhouette for scale on viewing platforms."""
    def p(u,v,h):
        s=(.94,1,.97,1.04,.91,1.058)[variant%6]
        return (x+s*(u*cos(yaw)-v*sin(yaw)),y+s*(u*sin(yaw)+v*cos(yaw)),z+s*h)
    jacket=("314258","e96b51","25929f","f8bc55","f6e3c7","a8b5d3","2b4662","ed9453")[variant%8]
    hair=("422d26","241f24","684632","332b2c","b88859")[variant%5]
    for k in (-1,1):
        m.beam(p(.114*k,.065*k,.01),p(.094*k,0,.84),.088,"374358",5,.119)
        raised=.64 if k==1 and variant%5==2 else 0
        m.beam(p(.205*k,0,1.32),p(.297*k,.068+raised*.31,.823+raised),.098,jacket,5,.072)
    m.beam(p(0,0,.738),p(0,0,1.36),.234,jacket,7,.251)
    m.beam(p(0,0,1.36),p(0,0,1.438),.251,jacket,7,.113)
    m.beam(p(0,.014,1.41),p(0,.014,1.619),.128,("e3a578","915f44","fed6b4")[variant%3],6,.16)
    m.beam(p(0,.014,1.584),p(0,-.017,1.726),.174,hair,7,.107)
    m.beam(p(0,-.017,1.726),p(0,-.017,1.75),.108,hair,7,0)
