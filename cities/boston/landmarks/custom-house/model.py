"""Boston Custom House. Doric stone temple below a granite tower and four dials.

Survey levels: eaves 16.57, ridges 19.79, shaft cornice 96.55, balcony 122.24,
apex 151.16. Storeys between those levels are spaced from a floor count.
"""
from math import tau, pi, sin, cos
from art import ashlar, rectangle, glass, washed, warm, metal, glow

PLACE = dict(name="Custom House Tower",group="tower",order=5,at=[-71.05356743,42.35904269],
             angle=12.12,view=[0,0,79,17.46,61,-50],replace=[[0,0,20,28]],detail=22)
BODY=ashlar("f2e6d2")
STONE="efe3d0"
LIGHT="f6eee0"
SHADE="cfc4b3"
ROOF="d5cbbb"
RIB="e6ddce"
MARBLE=washed("fbf6ea")
FLOOD=washed("ece0cc")
GLASS=glass("466071")
WINDOW=warm("425768")
GRILLE=metal("56645f")
PATINA=metal("5f9593")
BRONZE=metal("6c6a58")
FACE=glow("f7edcf")
BLUE=glow("3c5fc4")
AMBER=glow("d98a35")

EAVE,RIDGE=16.57,19.79
FLOOR=4.05
APEX=151.16
W,D=20.82,18.04


def room(face,floor,bay):
    """The same occupied rooms at both levels of detail."""
    return WINDOW if (bay*5+floor*7+face*4)%9<2 else GLASS


def ring(m,z,p,h,tint,w=W,d=D):
    m.box(0,0,z,w+2*p,d+2*p,h,tint)


def column(m,x,y,z,h,r):
    """Greek Doric, with a flared echinus and a square abacus but no base."""
    n=10 if m.detail else 5
    m.column(x,y,z,r,h*.94,STONE if not m.detail else LIGHT,n,r*.79,cap=False)
    if m.detail:
        m.column(x,y,z+h*.94,r*.79,h*.03,LIGHT,n,r*1.2,cap=False)
    m.box(x,y,z+h*.97,r*2.5,r*2.5,h*.03,LIGHT)


def gable(m,ends,half,crown,start,stop):
    """Two stone slopes, pediment and raised joints. ends maps (along,across) to XY."""
    fall=(RIDGE-EAVE)/half
    for sign in (-1,1):
        def p(t,s,lift=0):return (*ends(t,sign*s),RIDGE-fall*s+lift)
        def slope(a,b,s,e,lift,tint):
            q=[p(a,s,lift),p(a,e,lift),p(b,e,lift),p(b,s,lift)]
            u,v,w=q[:3]
            up=(v[0]-u[0])*(w[1]-u[1])-(v[1]-u[1])*(w[0]-u[0])
            m.quad(*(q if up>0 else q[::-1]),tint)
        slope(start,stop,0,crown,0,ROOF)
        if crown<half:
            slope(start+(1.1 if stop>start else -1.1),stop,crown,half,0,ROOF)
        step=1 if stop>start else -1
        if m.detail:
            count=int(abs(stop-start)/1.45)
            for i in range(1,count):
                t=start+(stop-start)*i/count
                m.beam(p(t,.1,.02),p(t,(half if abs(t-start)>1.2 else crown)-.1,.02),.13,RIB,4)
        # The raking cornice projects past a recessed, plain tympanum.
        m.beam(p(stop-step*.24,0,.05),p(stop-step*.24,half,.05),.34,LIGHT,4)
        a,b,c=p(stop-step*.75,0),p(stop-step*.75,half),(*ends(stop-step*.75,0),EAVE)
        up=(b[0]-a[0])*(c[2]-a[2])-(b[2]-a[2])*(c[0]-a[0])
        out=(b[1]-a[1])*(c[2]-a[2])-(b[2]-a[2])*(c[1]-a[1]),-up
        far=ends(stop,0)
        facing=out[0]*far[0]+out[1]*far[1]
        m.tri(*((a,b,c) if facing>0 else (a,c,b)),SHADE)
        # Low acroterion blocks mark the corners in the overhead photograph.
        x,y=ends(stop-step*.55,sign*(half-.55))
        m.box(x,y,EAVE,1.1,1.1,.55,LIGHT)


def openings(w,s,face,bay):
    """Two storeys of sash windows between a pair of columns."""
    for floor,z,h in ((0,4.75,2.9),(1,9.55,2.8)):
        w.panel(s,z,1.42,h,room(face,floor,bay),.05)
        if w.model.detail:
            w.panel(s,z+h*.5,1.42,.1,SHADE,.08)
            w.panel(s,z,.09,h,SHADE,.08)
            w.box(s,z-.2,1.75,.26,.2,LIGHT,.05)


def temple(m):
    m.prism(rectangle(0,0,22.4,42.1),0,14,STONE,cap=False)
    m.box(0,0,0,23.9,43.6,3.3,BODY)
    m.box(0,0,0,30.4,21.9,3.3,BODY)
    # One entablature runs around both arms of the cross.
    for w,d in ((23.7,43.4),(30.1,21.7)):
        m.box(0,0,13.92,w,d,2.1,STONE)
    for w,d in ((24.4,44.1),(30.7,22.3)):
        m.box(0,0,16.02,w,d,.55,LIGHT)
    for s in (-1,1):
        gable(m,lambda t,a:(a,t),12.2,11.15,s*10.05,s*22.05)
        gable(m,lambda t,a:(t,a),11.15,11.15,s*11.1,s*15.35)
        for j in range(6):
            column(m,(j-2.5)*4.32,s*20.95,3.3,10.62,.84)
            column(m,s*14.0,(j-2.5)*3.92,3.3,10.62,.84)
        for x in (-10.8,10.8):
            for y in (16.75,12.55):
                column(m,x,s*y,3.3,10.62,.84)
    for i,w in enumerate(m.walls(rectangle(0,0,22.4,42.1))):
        mid=w.length*.5
        if i%2==0:
            for j in range(5):openings(w,mid+(j-2)*4.32,i,j)
        else:
            for j,s in enumerate((-18.85,-14.65,14.65,18.85)):openings(w,mid+s,i,j)
            for j in range(5):
                if j!=2:openings(w,mid+(j-2)*3.92,i,j+4)
            w.panel(mid,3.3,2.3,5.2,GRILLE,.05)
            if m.detail:
                w.box(mid,8.5,3.1,.4,.45,LIGHT,.1)
                w.panel(mid,9.8,1.42,2.55,GLASS,.05)
            # The west side has a parking court close to the portico.
            count=11 if m.detail else 4
            run=4 if i==1 else 1.5
            for j in range(count):
                length=run*(1-j/count)
                w.box(mid,0,14,length,3.3*(j+1)/count,SHADE,4+length*.5)
        if not m.detail:continue
        # Basement lights and a Doric frieze over every column and bay.
        n=5 if i%2==0 else 0
        for j in range(n):w.panel(mid+(j-2)*4.32,.75,1.5,1.7,GLASS,.8)
        if i%2==0:
            for j in range(11):w.box(mid+(j-5)*2.16,14.82,.78,.16,1.1,LIGHT,.7)
        else:
            for j in range(11):w.box(mid+(j-5)*1.96,14.82,.78,.16,1.1,LIGHT,3.9)
            for s in (-1,1):
                for j in range(4):w.box(mid+s*(12.65+j*2.7),14.82,.78,.16,1.1,LIGHT,.7)
        if i%2:
            for j in range(5):m.light(*w.xy(mid+(j-2)*3.92,2.2),4.3,7.5,"ffb964")


def shaft(m):
    m.prism(rectangle(0,0,22.75,20.16),16.2,20.4,BODY)
    m.prism(rectangle(0,0,22.4,19.6),20.4,21.3,LIGHT,roof=rectangle(0,0,21.5,18.72))
    m.prism(rectangle(0,0,21.3,18.52),21.3,28.7,BODY,cap=False)
    ring(m,28.7,.5,.95,LIGHT)
    m.prism(rectangle(0,0,W,D),29.65,80.2,BODY)
    ring(m,78.35,.32,.7,STONE)
    ring(m,79.05,.6,.55,LIGHT)
    for i,w in enumerate(m.walls(rectangle(0,0,21.3,18.52))):
        for j in (-1,0,1):
            s=w.length*.5+j*3.5
            w.panel(s,22.2,2.1,5,GRILLE,.05)
            if m.detail:
                for k in range(1,4):
                    w.panel(s,22.2+k*1.25-.06,2.1,.12,SHADE,.09)
                for k in (-1,1):
                    w.panel(s+k*.35,22.2,.12,5,SHADE,.09)
                w.box(s,27.35,2.7,.24,.3,LIGHT,.04)
        if m.detail:
            for k in (-1,1):
                a=w.length*.5+k*(w.length*.5-2.35)
                w.panel(a,22.3,2.7,4.8,LIGHT,.05)
                w.panel(a,22.5,2.3,4.4,BODY,.08)
    for i,w in enumerate(m.walls(rectangle(0,0,W,D))):
        s=w.length*.5
        for floor in range(12):
            z=30.55+floor*FLOOR
            for j in range(3):
                x=s+(j-1)*3.5
                if m.detail:
                    for k in (-1,1):w.panel(x+k*.58,z,.98,2.35,room(i,floor,j),.04)
                    w.panel(x,z+1.2,2.14,.09,SHADE,.07)
                    w.box(x,z-.18,2.45,.24,.18,LIGHT,.05)
                else:
                    w.panel(x,z,2.1,2.35,room(i,floor,j),.06)
            # Slot windows light the stairs in otherwise blank corner piers.
            if m.detail and floor%3==1:
                for k in (-1,1):w.panel(s+k*(s-2.2),z+.5,.42,1.35,GLASS,.04)
        for k in (-1,1):
            if m.detail:m.light(*w.xy(s+k*(s-2.2),2.3),24,13,"ffc073")


def piers(m,w,d,opening,z,h,tint):
    """Solid corners leave a real recess in the middle of all four sides."""
    a,b=(w-opening)/2,(d-opening)/2
    for x in (-1,1):
        for y in (-1,1):
            m.box(x*(w-a)/2,y*(d-b)/2,z,a,b,h,tint,bottom=False)


def loggia(m):
    z,h=80.2,12.2
    piers(m,W,D,10.8,z,h,BODY)
    core=rectangle(0,0,W-2.6,D-2.6)
    m.prism(core,z,z+h,SHADE,cap=False)
    for i,w in enumerate(m.walls(core)):
        s=w.length*.5
        for j in range(3):
            x=s+(j-1)*3.6
            for floor in range(3):
                w.panel(x,z+.35+floor*3.95,2.65,3.3,room(i,floor+12,j),.05)
                if m.detail:
                    w.panel(x,z+.35+floor*3.95,.12,3.3,SHADE,.09)
                    w.panel(x,z+2.3+floor*3.95,2.65,.1,SHADE,.09)
        for k in (-1,1):
            x,y=w.xy(s+k*1.8,.68)
            m.column(x,y,z,.62,h-.75,LIGHT,10 if m.detail else 5,.54,cap=False)
            w.box(s+k*1.8,z+h-.75,1.5,1.15,.75,LIGHT,.68)
            if m.detail:
                m.column(x,y,z,.78,.5,LIGHT,10,.64)
                for e in (-1,1):
                    w.box(s+k*1.8+e*.74,z+h-1.02,.36,1.2,.6,LIGHT,.68)
                m.light(*w.xy(s+k*5.4,2.4),z+.6,12,"ffd490")
    ring(m,92.4,.12,1.55,STONE)
    ring(m,93.95,.35,1.05,BODY)
    ring(m,95.0,1.35,.55,LIGHT)
    ring(m,95.55,1.6,1.0,FLOOD)
    if m.detail:
        for w in m.walls(rectangle(0,0,W+.7,D+.7)):
            for j in range(16):w.box((j+.5)*w.length/16,94.35,.55,.8,.65,LIGHT,.4)


def eagle(m,x,y,z):
    """A simplified perched granite eagle, facing out along the diagonal."""
    a=1 if x>0 else -1
    b=1 if y>0 else -1
    q=.7071
    def p(f,s,h):return (x+q*(f*a-s*b),y+q*(f*b+s*a),z+h)
    n=7 if m.detail else 4
    m.box(x,y,z,2.1,2.1,.5,LIGHT)
    m.beam(p(-.35,0,.4),p(.2,0,2.7),.75,LIGHT,n,.62)
    m.beam(p(.2,0,2.7),p(.4,0,3.3),.62,LIGHT,n,.36)
    if m.detail:
        m.ellipsoid(*p(.45,0,3.45),.42,.42,.4,LIGHT,7,4)
        m.beam(p(.7,0,3.45),p(1.2,0,3.2),.2,LIGHT,5,.02)
    for s in (-1,1):
        m.beam(p(-.2,s*.7,.5),p(-.4,s*.95,2.6),.3,STONE,5,.62)
        m.beam(p(-.4,s*.95,2.6),p(-.65,s*.9,4.1),.62,STONE,5,.04)


def terrace(m):
    """Parapet, eagles and the three-bay storey behind them."""
    w,d,z,h=W-.5,D-.5,96.55,3.86
    m.box(0,0,z,w,d,1.2,BODY)
    t=.7
    for s in (-1,1):
        m.box(0,s*(d-t)/2,z+1.2,w,t,h-1.2,STONE)
        m.box(s*(w-t)/2,0,z+1.2,t,d-2*t,h-1.2,STONE)
        for r in (-1,1):eagle(m,s*(w/2-1.05),r*(d/2-1.05),z+h)
    if m.detail:
        for wall in m.walls(rectangle(0,0,w,d)):
            for j in range(7):
                x,y=wall.length*.5+(j-3)*1.62,z+2.55
                for k in range(8):
                    m.tri(wall.pt(x,y,.05),wall.pt(x+.5*cos(tau*k/8),y+.5*sin(tau*k/8),.05),
                          wall.pt(x+.5*cos(tau*(k+1)/8),y+.5*sin(tau*(k+1)/8),.05),LIGHT)
    a,b=17.5,16.5
    m.prism(rectangle(0,0,a,b),z+1.2,105.4,BODY,cap=False)
    m.box(0,0,105.4,a+.5,b+.35,.75,LIGHT)
    m.prism(rectangle(0,0,a-.2,b-.05),106.15,108.4,BODY,roof=rectangle(0,0,15.9,15.9))
    for i,w in enumerate(m.walls(rectangle(0,0,a,b))):
        s=w.length*.5
        for j in (-1,0,1):
            w.panel(s+j*4.1,101.0,1.35,3.0,room(i,15,j+1),.22 if j==0 else .05)
        w.box(s,100.2,3.1,.34,5.2,LIGHT)
        w.box(s,105.4,4.3,1.1,.8,LIGHT,.2)
        if m.detail:
            # Palmette crest over the middle opening.
            for j in range(5):
                u=(j-2)*.75
                a,b=w.pt(s+u*.6,106.15,.6),w.pt(s+u*1.05,107.1-abs(j-2)*.17,.6)
                m.beam(a,b,.1,LIGHT,5,.33)
                m.beam(b,w.pt(s+u*1.25,107.75-abs(j-2)*.27,.6),.33,LIGHT,5,.02)


def dial(m,w,s,z,r):
    n=32 if m.detail else 16
    def at(a,k,d):return w.pt(s+k*r*sin(a),z+k*r*cos(a),d)
    def disk(k,d,tint):
        for j in range(n):
            m.tri(at(0,0,d),at(tau*(j+1)/n,k,d),at(tau*j/n,k,d),tint)
    disk(1,.18,BLUE)
    disk(.88,.23,FACE)
    if m.detail:
        for j in range(12):
            a=tau*j/12
            m.beam(at(a,.62,.28),at(a,.82,.28),.13,AMBER,4)
            m.tri(at(a,.4,.27),at(a+tau/24,.16,.27),at(a-tau/24,.16,.27),BRONZE)
        disk(.17,.27,BRONZE)
    for a,k,q in ((tau*(10+9/60)/12,.5,.17),(tau*9/60,.8,.13)):
        m.beam(at(a,-.12,.4),at(a,k,.4),q,BRONZE,4)


def clock(m):
    body=rectangle(0,0,15.9,15.9)
    m.prism(body,108.4,120.6,BODY,cap=False)
    m.box(0,0,120.6,16.5,16.5,.45,STONE)
    m.box(0,0,121.05,18.1,18.1,1.19,FLOOD)
    for i,w in enumerate(m.walls(body)):
        s=w.length*.5
        w.box(s,108.6,9.3,.24,11.6,LIGHT)
        w.panel(s,108.9,8.5,11,MARBLE,.15)
        dial(m,w,s,115.75,3.35)
        for j in range(5):
            w.panel(s+(j-2)*1.55,109.15,.95,1.75,room(i,16,j),.19)
            if m.detail:w.panel(s+(j-2)*1.55,111.1,.95,.65,GLASS,.19)
        if m.detail:
            w.box(s,111.95,8.4,.3,.25,LIGHT,.18)
            for k in (-1,1):
                for z in (109.6,113.3,117):w.panel(s+k*6.3,z,.5,1.35,GLASS,.05)
            for j in range(13):
                w.box(s+(j-6)*1.22,119.75,.42,.95,1.3,LIGHT,.45)
        m.light(*w.xy(s,1.6),115.75,6.5,"ffe9bd")


def peak(m):
    # Green bronze cresting guards the observation walk.
    for w in m.walls(rectangle(0,0,17.7,17.7)):
        w.box(w.length*.5,122.24,w.length,.12,.82,PATINA,-.06)
        if m.detail:
            for j in range(20):
                w.box((j+.5)*w.length/20,123,.52,.14,.36,PATINA,-.06)
    z=122.24
    piers(m,14.6,14.6,7,z,3.3,BODY)
    core=rectangle(0,0,12.4,12.4)
    m.prism(core,z,z+3.3,GLASS,cap=False)
    m.box(0,0,z+3.3,14.7,14.7,.85,STONE)
    m.box(0,0,z+4.15,15.7,15.7,.69,FLOOD)
    m.box(0,0,127.08,14.6,14.6,1.3,BODY)
    for w in m.walls(rectangle(0,0,14.6,14.6)):
        s=w.length*.5
        for k in (-1,1):
            m.column(*w.xy(s+k*1.18,-.5),z,.4,3.3,LIGHT,8 if m.detail else 4,.34,cap=False)
        if m.detail:
            for j in range(7):w.box(s+(j-3)*1.5,127.4,.72,.12,.68,LIGHT,.04)
    for x in (-1,1):
        for y in (-1,1):
            m.column(x*6.75,y*6.75,127.08,.8,2.5,LIGHT,6 if m.detail else 4,.42,phase=pi/4)

    def half(h):return 6.87*(APEX-h)/24.08
    def square(h,extra=0):return rectangle(0,0,2*half(h)+extra,2*half(h)+extra)
    m.prism(square(128.38),128.38,145.6,FLOOD,roof=square(145.6))
    m.box(0,0,145.5,3.7,3.7,.42,LIGHT)
    m.prism(square(145.92,-.1),145.92,150.1,BRONZE,roof=square(150.1,.35))
    m.box(0,0,150.1,1.05,1.05,.5,BRONZE)
    m.box(0,0,150.6,.6,.6,APEX-150.6,BRONZE)
    base=half(128.38)
    for w in m.walls(square(128.38)):
        s=w.length*.5
        for row,h in enumerate((130.6,135.0,139.4)):
            for j in range(3-row):
                x=s+(j-(2-row)*.5)*2.45
                out=half(h)-base
                if m.detail:
                    w.box(x,h,1.15,1.1,2.1,LIGHT,out-.32)
                    w.box(x,h+2.1,1.4,1.05,.3,LIGHT,out-.4)
                    w.box(x,h+2.4,.8,.8,.5,LIGHT,out-.55)
                w.panel(x,h+.35,.6,1.35,GLASS,out+(.27 if m.detail else .05))
        if m.detail:m.light(*w.xy(s,.9),129.2,13,"ffce73")


def build(m):
    temple(m)
    shaft(m)
    loggia(m)
    terrace(m)
    clock(m)
    peak(m)
