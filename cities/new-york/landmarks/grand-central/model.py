"""Grand Central Terminal and the Park Avenue viaduct that wraps around it.

Roof levels are metres above local ground, rounded from public lidar returns.
Facade bays, ornament and street frontage are simplified original geometry.
"""
from math import sin, cos, pi, hypot, tau
from art import metal, glass, warm, lit, ceramic, ashlar, standing_seam, edges, along
from details import statue, hip
from bridges import sweep

PLACE=dict(name="Grand Central Terminal",at=[-73.9772353,40.75273022],
           angle=-29.21,order=7,group="station",replace=[[0,0,74,73],[.6,-121,13,47]],
           overpassCut=[[.8,-145,13.3,169], [0,-53.2,112,14],
                        [-53.3,56,12.4,218],[52.5,55,13,216]],
           clear=[[0,-51.2,104,12],[.7,-127,12.1,109],[-53,0,12,94],[53.5,0,11,91]],
           view=[.3,-41,23.35,18.97,55,29.21],frame=623,detail=151)
STONE=ashlar("e3d3b9")
PLAIN="e3d3b9"
BAND="cfbda3"
BONE="f3e5cb"
GRANITE="cdbbaa"
WHITE=ceramic("efe4cd")
GOLD=metal("cfa75c")
GLASS=warm("415668")
WINDOW=glass("496171")
SKY=glass("a9bcb8")
TIN=standing_seam("8dba9e")
CREST="79a88f"
MEMBRANE="d9ccba"
DECK="8b8f8c"
TRIM="494e51"
RAIL="6f8377"
ROAD="848b92"
KERB="dbceb7"
RED="b23a35"

# Terminal walls. The 42nd Street block is narrower than the concourse block.
W,E,S,N=-45.7,45.5,-43.9,43.4
SW,SE,STEP=-42.6,43.2,-23.9
MID=.3


def outline(o):
    # The office base next door touches the north wall, so mouldings stop short.
    n=min(o,.35)
    return [(SW-o,S-o),(SE+o,S-o),(SE+o,STEP-o),(E+o,STEP-o),
            (E+o,N+n),(W-o,N+n),(W-o,STEP-o),(SW-o,STEP-o)]


def belt(m,profile,paint):
    """A moulding around the whole block. Each knot is (projection, height)."""
    for (a,z),(b,h) in zip(profile,profile[1:]):
        for (p,q),(r,s) in zip(edges(outline(a)),edges(outline(b))):
            m.quad((*p,z),(*q,z),(*s,h),(*r,h),paint)


def face(m,points,paint):
    """A roof plane, turned to look up whichever way its corners were listed."""
    (ax,ay,_),(bx,by,_),(cx,cy,_)=points[:3]
    if (bx-ax)*(cy-ay)-(by-ay)*(cx-ax)<0:points=points[::-1]
    for i in range(1,len(points)-1):m.tri(points[0],points[i],points[i+1],paint)


def span(m,x0,x1,y0,y1,z,top,paint,cap=None):
    m.box((x0+x1)/2,(y0+y1)/2,z,x1-x0,y1-y0,top-z,paint,top=cap,bottom=False)


def shell(m):
    span(m,SW,SE,S,-22.5,-1.5,38.2,STONE,DECK)
    span(m,W,-28.4,STEP,N,-1.5,37.7,STONE,DECK)
    span(m,29,E,STEP,N,-1.5,37.7,STONE,DECK)
    span(m,-28.4,29,-22.5,N,-1.5,20.1,PLAIN,DECK)
    span(m,-28.4,29,42.5,N,20.1,38.2,PLAIN)
    span(m,-28.4,29,-10.2,28.6,20.1,33.1,PLAIN)
    if m.detail:
        belt(m,[(0,27.9),(.45,28),(.45,29.2),(.95,29.3),(.95,30.2),(2.7,30.45),(2.7,31.2),(0,31.35)],BAND)
        belt(m,[(0,37.2),(.5,37.4),(.5,38.1),(-.7,38.3)],BONE)
    else:
        belt(m,[(0,28),(.8,28),(.8,30.2),(2.7,30.4),(2.7,31.2),(0,31.3)],BAND)
        belt(m,[(0,37.3),(.5,37.4),(.5,38.1),(-.7,38.3)],BONE)


def roofs(m):
    # 42nd Street range. One slope wraps two mitred corners up to a tall crest.
    a,b,z=SW+10,SE-10,43.3
    face(m,[(SW,S,38.2),(SE,S,38.2),(b,S+10,z),(a,S+10,z)],TIN)
    span(m,a,b,S+9.9,S+10.9,38,45.5,CREST)
    for eave,x,inner in ((SW,a,-28.4),(SE,b,29)):
        face(m,[(eave,S,38.2),(x,S+10,z),(x,-12.7,z),(eave,-12.7,38.2)],TIN)
        lo,hi=sorted((x,x+(1 if inner>x else -1)))
        span(m,lo,hi,S+9.9,-12.2,38,45.5,CREST)
        lo,hi=sorted((x,inner))
        span(m,lo,hi,S+10.9,-12.7,37,43.3,PLAIN,TIN)
    # Hipped ranges over the concourse ends, with a return along the north wall.
    for eave,side in ((W,1),(E,-1)):
        def p(d,y,h):return eave+side*d,y,h
        inner=17.3 if side==1 else 16.5
        face(m,[p(0,STEP,37.8),p(0,N,37.8),p(11.2,32.2,43.4),p(11.2,-12.7,43.4)],TIN)
        face(m,[p(0,STEP,37.8),p(inner,STEP,37.8),p(inner,-12.7,43.4),p(11.2,-12.7,43.4)],TIN)
        face(m,[p(0,N,37.8),p(inner,N,37.8),p(inner,32.2,43.4),p(11.2,32.2,43.4)],TIN)
        face(m,[p(12.2,-12.7,43.9),p(12.2,31.2,43.9),p(inner,31.2,41.2),p(inner,-12.7,41.2)],TIN)
        x=sorted((eave+side*11.2,eave+side*12.2))
        span(m,*x,-12.7,32.2,43,45.5,CREST)
        x=sorted((eave+side*12.2,eave+side*inner))
        span(m,*x,31.2,32.2,37.7,45.5,CREST)
        wall=[p(inner,-12.7,33),p(inner,31.2,33),p(inner,31.2,41.2),p(inner,-12.7,41.2)]
        m.quad(*(wall if side==1 else wall[::-1]),CREST)
        end=[p(inner,32.2,37.7),p(inner,N,37.7),p(inner,32.2,43.4)]
        m.tri(*(end if side==1 else end[::-1]),CREST)
        if m.detail:
            for y in range(-9,31,5):m.box(eave+side*11.7,y,45.5,1.3,.5,.45,TIN,bottom=False)
    # Straight gable above the vaulted hall. Two pale membrane steps sit on it.
    c,x0,x1=9.1,-19.2,20.2
    for s in (-1,1):
        def q(x,d,h):return x,c+s*d,h
        face(m,[q(-28.4,18.9,33.1),q(29,18.9,33.1),q(29,0,39.9),q(-28.4,0,39.9)],TIN)
        face(m,[q(x0,12.3,35.85),q(x1,12.3,35.85),q(x1,6.2,38),q(x0,6.2,38)],MEMBRANE)
        face(m,[q(x0,6.6,39.55),q(x1,6.6,39.55),q(x1,0,42),q(x0,0,42)],MEMBRANE)
    span(m,x0,x1,c-12.3,c+12.3,34.5,35.85,MEMBRANE,False)
    span(m,x0,x1,c-6.3,c+6.3,36.5,39.55,TRIM,False)
    for x,k in ((x0,-1),(x1,1)):
        v=[(x,c-6.6,39.5),(x,c+6.6,39.5),(x,c,42)]
        m.tri(*(v if k==1 else v[::-1]),MEMBRANE)
        for s in (-1,1):
            v=[(x,c+s*12.3,35.85),(x,c+s*12.3,35.3),(x,c+s*6.2,37),(x,c+s*6.2,38)]
            m.quad(*(v if s*k==-1 else v[::-1]),MEMBRANE)
    # Sunken light courts, the link between them and the plant deck.
    span(m,-1,4.6,-22.5,-10.2,20.1,36.3,PLAIN,DECK)
    for x in (-24.5,-11.8,12.4,24.6):hip(m,x,-17,20.1,6.4,7.4,1.7,SKY)
    for x in (-12,.4,12.6):hip(m,x,35,20.1,6.4,7,1.6,SKY)
    for x in (-18,-6,6.2,18.4):
        span(m,x-2.6,x+2.6,-30,-23.6,39,45.4,"a9afa8","c3c7bd")
        if m.detail:
            m.column(x,-26.8,45.4,2.2,.6,TRIM,12,cap="5f6667")
            m.box(x,-26.8,46.02,4.1,.3,.1,"b9beb6",.6)
            m.box(x,-26.8,46.02,.3,4.1,.1,"b9beb6",.6)
    span(m,-14,-10,-26,-22.8,38.2,41,"979d98","b8bdb4")
    if m.detail:
        span(m,8.7,15.6,-25.3,-23.2,38.2,40.3,"979d98","b8bdb4")
        m.beam((-20,-31.2,39.2),(21,-31.2,39.2),.35,"b9beb6",5)
        court=m.wall((-28.4,-10.2),(29,-10.2))
        court.row(9,24,5,2.6,WINDOW,3)


def pillar(m,x,y,z,top,r):
    if not m.detail:
        m.column(x,y,z,r,top-z,BONE,5,r*.86,cap=False)
        return
    m.column(x,y,z,r*1.2,.6,BAND,8,r*1.05,cap=False)
    m.column(x,y,z+.6,r,top-z-2,BONE,10,r*.85,cap=False)
    m.column(x,y,top-1.4,r*.86,1.4,BAND,8,r*1.3,cap=False)


def great_window(w,s,z,width,h,fill):
    """Arched opening with a stone surround, keystone and metal screen."""
    m=w.model
    r=width/2
    base=z+h-r
    n=12 if m.detail else 8
    w.arch(s,z,width,h,fill,.08,n)
    def pt(j,q,out):return w.pt(s+q*cos(pi*j/n),base+q*sin(pi*j/n),out)
    for j in range(n):
        m.quad(pt(j,r,.5),pt(j,r+.95,.5),pt(j+1,r+.95,.5),pt(j+1,r,.5),BONE)
        if m.detail:m.quad(pt(j,r,.08),pt(j,r,.5),pt(j+1,r,.5),pt(j+1,r,.08),BAND)
    for k in (-1,1):w.box(s+k*(r+.48),z,.95,.5,base-z,BONE,.25)
    if not m.detail:return
    w.box(s,base+r-.35,1.3,.9,1.7,BAND,.55)
    for j in range(-4,5):
        x=j*width/10
        w.panel(s+x,z,.13,base-z+(r*r-x*x)**.5,TRIM,.16)
    for j in range(1,7):
        y=z+j*h/7
        a=width if y<=base else 2*(r*r-(y-base)**2)**.5
        w.panel(s,y,a,.34 if j%2 else .16,TRIM,.17)


def bay(w,s):
    """Narrow window with a wreathed oculus above."""
    m=w.model
    w.panel(s,13.5,2.9,6.6,WINDOW,.08)
    n=12 if m.detail else 6
    def ring(r,out,j):return w.pt(s+r*cos(tau*j/n),23.7+1.15*r*sin(tau*j/n),out)
    for j in range(n):
        m.tri(w.pt(s,23.7,.12),ring(1.2,.12,j),ring(1.2,.12,j+1),WINDOW)
        m.quad(ring(1.2,.4,j),ring(2,.2,j),ring(2,.2,j+1),ring(1.2,.4,j+1),BAND)
    if not m.detail:return
    w.box(s,20.1,3.7,.6,.5,BONE,.3)
    for k in (-1,1):w.panel(s+k*.5,13.5,.12,6.6,TRIM,.14)
    for z in (15.2,17,18.8):w.panel(s,z,2.9,.14,TRIM,.15)


def cartouche(w,s):
    """Arched attic block with a plain shield, repeated at every corner."""
    m=w.model
    n=8 if m.detail else 4
    w.box(s,31.3,7,1.5,6.9,PLAIN,.15)
    def pt(j,out):
        a=pi*j/n
        return w.pt(s+3.7*cos(a),38.15+2.2*sin(a),out)
    for j in range(n):
        m.tri(w.pt(s,38.15,.9),pt(j,.9),pt(j+1,.9),PLAIN)
        m.tri(w.pt(s,38.15,-1.6),pt(j+1,-1.6),pt(j,-1.6),PLAIN)
        m.quad(pt(j,.9),pt(j,-1.6),pt(j+1,-1.6),pt(j+1,.9),BONE)
    if m.detail:
        def oval(j,k,out):return w.pt(s+1.55*k*cos(tau*j/12),35.4+2.2*k*sin(tau*j/12),out)
        for j in range(12):
            m.tri(w.pt(s,35.4,1.3),oval(j,.7,1.25),oval(j+1,.7,1.25),BONE)
            m.quad(oval(j,.7,1.25),oval(j,1.15,.95),oval(j+1,1.15,.95),oval(j+1,.7,1.25),BAND)


def sculpture(w,s):
    """Clock with three simplified figures above the entrance."""
    m=w.model
    z=38.2
    def p(u,v,d=.9):return w.pt(s+u,z+v,d)
    # Raised tablet, left blank, below a curved broken pediment.
    w.box(s,31.3,18.4,1.8,6.9,PLAIN,.2)
    w.panel(s,32.5,12.4,3.9,BONE,1.22)
    n=12 if m.detail else 8
    def arc(j,k,out):
        a=pi*j/n
        return p(9.2*k*cos(a),4.9*k*sin(a),out)
    for j in range(n):
        m.tri(p(0,0,1),arc(j,.9,1),arc(j+1,.9,1),PLAIN)
        m.quad(arc(j,.9,1.45),arc(j,1,1.45),arc(j+1,1,1.45),arc(j+1,.9,1.45),BONE)
        m.quad(arc(j,1,1.45),arc(j,1,-1),arc(j+1,1,-1),arc(j+1,1,1.45),BONE)
        m.tri(p(0,0,-1),arc(j+1,1,-1),arc(j,1,-1),PLAIN)
    k=24 if m.detail else 10
    def dial(j,r,out):return p(r*sin(tau*j/k),2.8+r*cos(tau*j/k),out)
    for j in range(k):
        m.tri(p(0,2.8,1.8),dial(j+1,1.95,1.8),dial(j,1.95,1.8),lit("d2f3fa"))
        m.quad(dial(j+1,1.95,1.95),dial(j+1,2.45,1.75),dial(j,2.45,1.75),dial(j,1.95,1.95),GOLD)
        m.quad(dial(j+1,2.45,1.75),dial(j+1,2.45,.9),dial(j,2.45,.9),dial(j,2.45,1.75),BONE)
    def hand(a,r0,r1,t):
        u,v=sin(a),cos(a)
        m.quad(p(r0*u-t*v,2.8+r0*v+t*u,1.86),p(r0*u+t*v,2.8+r0*v-t*u,1.86),
               p(r1*u+t*v,2.8+r1*v-t*u,1.86),p(r1*u-t*v,2.8+r1*v+t*u,1.86),"2f4a63")
    hand(tau*(10+9/60)/12,-.2,1,.13)
    hand(tau*9/60,-.3,1.5,.09)
    if m.detail:
        for j in range(12):hand(tau*j/12,1.5,1.85,.08)
    # Standing figure with open cloak, one arm lifted.
    q=7 if m.detail else 5
    m.beam(p(-.45,4.9),p(-.3,7.2),.4,WHITE,q,.5)
    m.beam(p(.75,5),p(.3,7.2),.4,WHITE,q,.5)
    m.beam(p(0,7),p(0,9.3),.72,WHITE,q,.95)
    m.beam(p(0,9.3),p(0,9.9),.95,WHITE,q,.3)
    m.ellipsoid(*p(.05,10.5),.5,.5,.62,WHITE,q,4)
    m.beam(p(-.8,9.2),p(-2.6,10.2),.3,WHITE,5,.2)
    m.beam(p(.8,9.2),p(1.9,8.3),.32,WHITE,5,.24)
    m.beam(p(1.9,8.3),p(2.7,9.4),.24,WHITE,5,.16)
    for k in (-1,1):
        a,b,c,d=p(k*.5,9.3,.3),p(k*3.7,8.3,-.2),p(k*2.9,6.9,-.2),p(k*.5,6.4,.3)
        m.quad(a,b,c,d,WHITE)
        m.quad(d,c,b,a,WHITE)
        # Reclining companions lean in toward the dial.
        m.beam(p(k*3.5,4.3),p(k*3.1,6.6),.85,WHITE,q,.7)
        m.ellipsoid(*p(k*2.95,7.3),.5,.5,.6,WHITE,q,4)
        m.beam(p(k*3.6,4.6),p(k*5.7,4.8),.62,WHITE,q,.46)
        m.beam(p(k*5.7,4.8),p(k*7.2,2.9),.46,WHITE,q,.3)
        m.beam(p(k*3.7,6.2),p(k*5.2,5.9),.32,WHITE,5,.24)
        if m.detail:
            m.beam(p(k*4,4,1.3),p(k*7.6,2.5,1.3),.5,WHITE,6,.35)
            m.ellipsoid(*p(k*8,1.7,1),1.1,.8,.8,WHITE,7,4)
            m.light(*p(k*3,3.1,3.8),7.4,"ffc875")


def front(m):
    w=m.wall((SW,S),(SE,S))
    c=w.length/2
    for x in (-26,0,26):great_window(w,c+x,9.7,9.1,17.1,GLASS)
    # Paired columns stand on tall pedestals, two pairs around each narrow bay.
    for k in (-1,1):
        w.box(c+k*13,9,15.4,2.9,4.2,PLAIN,1.2)
        w.box(c+k*34,9,5.4,2.9,4.2,PLAIN,1.2)
        for x in (6.45,9.75,16.25,19.55,32.5):pillar(m,*w.xy(c+k*x,1.35),13.2,28.05,.98)
        w.box(c+k*35.6,13.2,1.7,.9,14.8,BONE,.4)
        w.box(c+k*39.8,9,6.3,1.4,4.2,PLAIN,.3)
        bay(w,c+k*13)
        cartouche(w,c+k*37.8)
        if m.detail:
            for x,wide in ((13,15.8),(34,5.8)):
                w.box(c+k*x,9,wide,3.3,.8,BAND,1.2)
                w.box(c+k*x,12.75,wide,3.2,.45,BAND,1.2)
            w.panel(c+k*22.6,32.6,17.6,3.6,BAND,.06)
            w.panel(c+k*22.6,32.85,17.1,3.1,PLAIN,.1)
            for i in range(4):m.light(*w.xy(c+k*(7.7+i*7.46),4.6),12.9,16.3,"ffd596")
    sculpture(w,c)
    if m.detail:
        for j in range(47):
            s=.6+j*(w.length-1.2)/46
            m.box(*w.xy(s,1.35),29.55,.75,.85,.75,BONE,top=False)
        statue(m,*w.xy(c,3.6),9.7,.98,"49605c","b8a08e")
    # Doors and shop light below the island.
    w.panel(c,-.2,22,7,warm("4c5e61"),.3)
    if m.detail:
        for i in range(-5,6):w.panel(c+2*i,-.2,.25,7,TRIM,.38)
        m.light(*w.xy(c,4),6,10,"ffd193")


def flanks(m):
    """Concourse windows between solid corner pavilions, on both streets."""
    for side in (-1,1):
        w=m.wall((W,N),(W,STEP)) if side==-1 else m.wall((E,STEP),(E,N))
        def at(y):return N-y if side==-1 else y-STEP
        for k in (-1,0,1):great_window(w,at(9.2+13*k),10,7.8,16.6,GLASS if k==side else WINDOW)
        for k in (-1,1):
            for x in (5.45,7.55,18.4):pillar(m,*w.xy(at(9.2+k*x),.85),12.2,28.05,.82)
            w.box(at(9.2+k*6.5),9,4.4,2,3.2,PLAIN,.8)
            w.box(at(9.2+k*18.4),9,2.4,2,3.2,PLAIN,.8)
        for y in (-16.8,35.5):cartouche(w,at(y))
        for y,wide in ((-17,13.4),(35.8,15)):w.box(at(y),9,wide,1.2,3.2,PLAIN,.3)
        w=m.wall((SW,STEP),(SW,S)) if side==-1 else m.wall((SE,S),(SE,STEP))
        def near(y):return STEP-y if side==-1 else y-S
        bay(w,near(-29))
        for y in (-32.2,-25.8):
            pillar(m,*w.xy(near(y),.85),13.2,28.05,.82)
            w.box(near(y),9,2.4,2,4.2,PLAIN,.8)


def frames(path):
    """Mitred side directions for a bend, matching the road deck."""
    vec=[]
    for a,b in zip(path,path[1:]):
        dx,dy=b[0]-a[0],b[1]-a[1]
        t=hypot(dx,dy)
        vec.append((-dy/t,dx/t))
    out=[]
    for (x,y,z,w),u,v in zip(path,vec[:1]+vec,vec+vec[-1:]):
        s=max(.65,1+u[0]*v[0]+u[1]*v[1])
        out.append((x,y,z,w/2,(u[0]+v[0])/s,(u[1]+v[1])/s))
    return out


def edge(f,side,inset=0):
    x,y,z,h,u,v=f
    d=side*(h-inset)
    return x+u*d,y+v*d,z


def parapet(m,fs,side,paint,cap,h=1.08,slots=False):
    """A solid balustrade on one edge. Slots suggest the open balusters."""
    for a,b in zip(fs,fs[1:]):
        o0,o1,i0,i1=edge(a,side,.02),edge(b,side,.02),edge(a,side,.38),edge(b,side,.38)
        def up(p,t):return p[0],p[1],p[2]+t
        faces=[(o0,o1),(i1,i0)] if side<0 else [(o1,o0),(i0,i1)]
        for p,q in faces:m.quad(up(p,.15),up(q,.15),up(q,h),up(p,h),paint)
        top=[up(o0,h),up(o1,h),up(i1,h),up(i0,h)]
        m.quad(*(top if side<0 else top[::-1]),cap)
        if not (m.detail and slots):continue
        p,q=faces[0]
        n=round(hypot(q[0]-p[0],q[1]-p[1])/3.2)
        for k in range(n):
            w=m.wall(p[:2],q[:2])
            w.panel(w.length*(k+.5)/n,p[2]+.38,w.length/n-.8,.45,slots,.03)


def post_lamp(m,x,y,z):
    m.beam((x,y,z),(x,y,z+3.8),.13,"41564f",5,.07)
    m.column(x,y,z+3.75,.2,.5,lit("fff6bb"),6,.3,cap="41564f")
    m.light(x,y,z+4,9,"ffba63",True)


def frontage(m,fs,side):
    """Granite ground floor below the ramp, closed from corner to corner."""
    outer=[edge(f,-side,.45) for f in fs]
    top=8.6
    for a,b in zip(outer,outer[1:]):
        w=m.wall(a[:2],b[:2]) if side==1 else m.wall(b[:2],a[:2])
        w.panel(w.length/2,-1.5,w.length,top+1.5,GRANITE,0)
        w.panel(w.length/2,7.45,w.length,.5,BAND,.1)
    for p,back in ((outer[0],-43),(outer[-1],None)):
        q=(p[0],back) if back else (side*43,p[1])
        first=(p is outer[0])==(side==1)
        w=m.wall(q,p[:2]) if first else m.wall(p[:2],q)
        w.panel(w.length/2,-1.5,w.length,top+1.5,GRANITE,0)
    # Three broad shopfronts on 42nd Street.
    y=min(p[1] for p in outer)
    a,b=(12.8,44.6) if side==1 else (-43.8,-12)
    w=m.wall((a,y),(b,y))
    for j in range(3):
        s=w.length*(j+.5)/3
        w.panel(s,-.2,8.4,5.2,warm("48585c") if j!=1 else WINDOW,.3)
        w.panel(s,5.75,8.9,1.45,RAIL,.3)
        low=[w.pt(s-4.4,4.35,1.75),w.pt(s+4.4,4.35,1.75)]
        high=[w.pt(s+4.4,5.65,.32),w.pt(s-4.4,5.65,.32)]
        m.quad(*low,*high,RED)
        w.panel(s,4,8.8,.36,RED,1.75)
        if m.detail:
            m.quad(*[(*p[:2],p[2]-.03) for p in (high+low)[::-1]],"8d2f2d")
            for k in range(5):w.panel(s-4.2+2.1*k,-.2,.18,5.2,TRIM,.36)
            for k in range(1,4):w.panel(s-4.45+2.225*k,5.75,.14,1.45,TRIM,.34)
            m.light(*w.xy(s,2.4),3.4,6.5,"ffd193")
    # A short return meets the bridge abutment.
    x,y=outer[0][:2]
    a,b=((5.8,y),(x,y)) if side==1 else ((x,y),(-4.8,y))
    w=m.wall(a,b)
    w.panel(w.length/2,-1.5,w.length,top+1.5,GRANITE,0)
    # Main doors tucked into the curve on each side of the viaduct.
    a,b=outer[1][:2],outer[2][:2]
    w=m.wall(a,b) if side==1 else m.wall(b,a)
    w.panel(w.length/2,-.2,w.length*.82,5.4,warm("4f5a56"),.12)
    if m.detail:
        for k in (-1,0,1):w.panel(w.length/2+k*w.length*.26,-.2,.2,5.4,TRIM,.16)
    # Vanderbilt Avenue shop windows, unevenly occupied after dark.
    if side==-1:
        for (a,b),count in zip(zip(outer[8:],outer[9:]),(2,4,4)):
            w=m.wall(b[:2],a[:2])
            for k in range(count):
                s=w.length*(k+.5)/count
                w.panel(s,.2,5.2,4.6,warm("48585c") if (k+count)%3==0 else WINDOW,.1)
                if not m.detail:continue
                w.panel(s,5.1,5.8,1.3,RAIL,.1)
                for x in (-.9,.9):w.panel(s+x,.2,.16,4.6,TRIM,.14)
    # Corner entrance with a shallow lit canopy.
    a,b=fs[5],fs[7]
    p,q=edge(a,-side,.45),edge(b,-side,.45)
    w=m.wall(p[:2],q[:2]) if side==1 else m.wall(q[:2],p[:2])
    c=w.length/2
    w.box(c,4.9,w.length*.9,2.6,.7,"7d7a5e",2.2)
    w.panel(c,5.05,w.length*.88,.22,lit("ffd890"),3.52)
    if m.detail:
        w.panel(c,-.2,w.length*.7,4.8,warm("4f5a56"),1.35)
        for k in range(6):w.panel(c+(k-2.5)*w.length*.14,-.2,.2,4.8,TRIM,1.42)


def eagle(m,x,y,z):
    m.column(x,y,z,.65,1.5,GRANITE,6)
    m.ellipsoid(x,y,z+2.1,.75,.75,.75,GRANITE,8,5)
    iron="4d5450"
    m.beam((x,y,z+2.7),(x-.2,y-.5,z+4),.55,iron,6,.3)
    m.ellipsoid(x-.2,y-.75,z+4.2,.28,.42,.28,iron,6,4)
    for k in (-1,1):
        v=[(x+k*.2,y-.1,z+3.9),(x+k*1.9,y+.7,z+5.3),(x+k*2.3,y+1.3,z+4.4),(x+k*.3,y+.5,z+2.9)]
        m.quad(*v,iron)
        m.quad(*v[::-1],iron)


def viaduct(m):
    points=[(.57,-229.71,4.82,10.3),(.84,-194,7.72,10.3),(1.07,-161.01,9.9,10.6),(.05,-76.69,10,10.6),(.55,-64.5,9.69,11)]
    sweep(m,points,1.15,RAIL,ROAD,None,True,.38,True)
    trunk=frames(points)
    for side in (-1,1):parapet(m,trunk,side,RAIL,"8fa093",1.15,"52655b")
    for side in (-1,1):
        path=[(.5+side*x,y,9.71,w) for x,y,w in [(2.83,-66,5.72),(3.11,-61,6),
                 (4.32,-57.89,7.5),(6.71,-55.6,9.06),(10.26,-54.19,9.82),
                 (13.12,-53.89,10.38),(40.13,-53.63,10.42),(45.63,-52.43,9.74),
                 (49.49,-49.77,9.43),(52.39,-45.56,9.07),(53.49,-40,9.07),
                 (53.56,-21,9.16),(53.06,14.3,9.07),(52.72,46,9.36),
                 (52.39,77,9.82),(52.26,114,9.64),(51.9,146,8.66)]]
        path.extend([(.5+side*x,y,z,9.38) for x,y,z in
                     ([(43.2,163,6.42),(38,178,3.09)] if side==1 else [(52.4,178,4.03)])])
        sweep(m,path,1.42,KERB,ROAD,None,side==1,.62)
        fs=frames(path)
        parapet(m,fs[:14],-side,GRANITE,BONE,1.1,"8f8177")
        parapet(m,fs[13:],-side,KERB,BONE,1.1)
        parapet(m,fs[1:],side,KERB,BONE,.95)
        # The west ramp rides on the ground floor. The east one spans a lane.
        closed=fs[2:14] if side==-1 else fs[2:11]
        frontage(m,closed,side)
        for y in range(-35 if side==1 else 55,151,15):
            m.box(.5+side*52.71,y,-2,5.6,1.32,10.52,STONE,top=False,bottom=False)
        if m.detail:
            for y in (-29,5,49,92,133):post_lamp(m,.5+side*56.9,y,9.8)
            for x in (16,35):post_lamp(m,.5+side*x,-58.3,9.8)
            for y in (-171,-129,-91):post_lamp(m,.5+side*5.3,y,9.9)
    # The triangular island under the statue connects the two ramps.
    m.prism([(-.08,-66.34),(1.07,-66.34),(5.83,-58.87),(14.8,-51.28),
             (45.18,-50.68),(45.1,-42.6),(-44,-42.6),(-44,-50.68),
             (-13.81,-51.28),(-4.85,-58.87)],8.24,9.68,KERB,cap="d3c8b8",bottom=True)
    m.box(.26,-47.31,5.41,7.22,4.13,3.18,STONE)
    # Steel arches over 42nd Street, with plate webs up to the roadway.
    n=18 if m.detail else 10
    for x,out in ((-4.61,-1),(5.61,1)):
        def arch(j,r,d=0):
            a=pi*j/n
            return x+d,-76.6+r*cos(a),-9.53+r*sin(a)
        for j in range(n):
            if arch(j,19)[2]<-1.5 and arch(j+1,19)[2]<-1.5:continue
            for d in (-.45,.45):
                a,b=arch(j,17.85,d),arch(j+1,17.85,d)
                c,e=arch(j+1,19.03,d),arch(j,19.03,d)
                v=[a,e,c,b] if d>0 else [b,c,e,a]
                m.quad(*v,"5f7469")
            m.quad(arch(j,17.85,-.45),arch(j,17.85,.45),arch(j+1,17.85,.45),arch(j+1,17.85,-.45),"5f7469")
            m.quad(arch(j+1,19.03,-.45),arch(j+1,19.03,.45),arch(j,19.03,.45),arch(j,19.03,-.45),"5f7469")
            a,b=arch(j,18.6),arch(j+1,18.6)
            if min(a[2],b[2])<8.8:
                u,v=(a[0],a[1],8.95),(b[0],b[1],8.95)
                m.quad(a,u,v,b,RAIL)
                m.quad(b,v,u,a,RAIL)
    m.box(.61,-121.71,-.26,10.12,56.2,8.6,STONE)
    for y in (-61,-93,-114,-143,-163,-184,-206):
        m.box(.61,y,-1.4,9.14,2.46,8.19 if y<-169 else 10.08,BAND,bottom=False)
    if m.detail:
        eagle(m,-52.9,-49.6,9.9)
        m.box(.5,-93.11,2.43,9.71,1.63,4.64,warm("456163"))
        m.box(.5,-92.83,6.48,9.8,2.01,.78,RED)
        m.light(.64,-91.34,5.28,10,"ffc881")
        for y in range(-89,-63,3):m.box(.53,y,8.18,10.31,.31,.56,"647470")


def build(m):
    shell(m)
    roofs(m)
    front(m)
    flanks(m)
    viaduct(m)
