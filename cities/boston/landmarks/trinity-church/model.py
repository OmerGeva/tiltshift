"""Richardson's Trinity Church at Copley Square. West is the porch end."""
from math import tau, pi, sin, cos
from art import ashlar, shingle, standing_seam, rectangle, circle, along, lit, glass, warm, metal, washed, window
from details import hip, doric, archway, pediment

PLACE = dict(name="Trinity Church", group="civic", order=7,
             at=[-71.07545498,42.35002530],angle=19.98,
             view=[-8,-6,22,18.42,57,105],replace=[[0,0,39,37]],detail=82)
SAND=ashlar("eccea9")
GRANITE=ashlar("daae8a")
RUST="99533a"
COCOA="804636"
RED=shingle("b95636")
BORDER="efb57e"
ROOF=standing_seam("6b797d")
PATINA=metal("729892")
LIT=washed("fab269")
SHADE=glass("3f4852")
PANE=warm("524343")


def pattern(w,z,h=.54):
    if not w.model.detail:return
    n=round(w.length/h)
    size=w.length/n
    for i in range(n):
        w.panel((i+.5)*size,z+h*(i%2),size,h,COCOA,.077)


def opening(w,x,z,width,h,color=PANE):
    w.arch(x,z,width+.48,h+.27,RUST,.081)
    w.arch(x,z+.16,width,h-.17,color,.13)
    if w.model.detail:
        w.panel(x,z+.23,.09,h-.25,SAND,.169)
        w.panel(x,z+h*.55,width,.127,RUST,.16)
        w.box(x,z,width+.57,.29,.19,BORDER,.19)


def bell(m):
    x,y=-3.47,-7.64
    walls=rectangle(x,y,16.21,16.07)
    m.prism(walls,16,40.13,GRANITE)
    for z,h,d,c in [(24.21,.53,.26,COCOA),(25.24,.44,.42,RUST),(29.94,.34,.35,COCOA),
                     (30.64,.29,.4,BORDER),(33.45,.33,.39,COCOA),(39.3,1.16,.51,RUST)]:
        m.box(x,y,z,16.28+d,16.19+d,h,c)
    for w in m.walls(walls):
        s=w.length/2
        if m.detail:
            pattern(w,31.13,.42)
            w.row(10,34.16,4.76,1.05,SHADE,1.17,.13)
            for j in (0,1,2,3,4):
                a=s+(j-2)*2.52
                opening(w,a,25.8,1.48,4.15,SHADE)
                opening(w,a,34,1.91,4.66,PANE if j in (1,3) else SHADE)
                for sign in (-1,1):
                    doric(m,*w.xy(a+sign*1.11,.31),34,3.91,.127,BORDER,SAND)
            w.box(s,33.82,6.32,1,7.73,RUST,.51)
            opening2=m.wall(w.xy(s-3.16,1.04),w.xy(s+3.16,1.04))
            for i in range(3):
                opening(opening2,1.35+i*1.81,38.52,1.08,2.78,PANE)
            opening(opening2,3.16,34.71,1.77,3.29,SHADE)
            pediment(w,s,41.61,6.81,5.62,SAND,RUST,1.16)
            for i in range(16):
                def point(j):return w.pt(s+.765*cos(tau*j/16),43.55+.765*sin(tau*j/16),1.24)
                m.tri(w.pt(s,43.55,1.24),point(i),point(i+1),SHADE)
            m.light(*w.xy(s,3.6),35,16,"ffb463")
        else:w.row(5,33.6,5.3,1.44,GLAZE,1.81)
    m.prism(rectangle(x,y,17.54,17.52),40.46,58.12,RED,roof=rectangle(x,y,.82,.82))
    if m.detail:
        for i in range(1,19):
            d=17.54-.929*i
            m.edge(rectangle(x,y,d,d),40.46+.98667*i,.036,"994b36",4)
    for i,(a,b) in enumerate(walls):
        m.column(a,b,23.76,1.46,15.6,SAND,11)
        for z in [25.84,29.53,33.75,37.37,39]:
            m.column(a,b,z,1.54,.34,COCOA,11)
        m.column(a,b,39.26,1.73,4.45,RUST,11,.028)
        m.column(a,b,43.54,.10,.91,COCOA,7)
        m.beam((a,b,40.36),(x,y,58.12),.16,RUST)
        if m.detail:
            for j in range(1,9):
                u,v=along((a,b),(x,y),j/10)
                m.column(u,v,40.36+1.777*j,.14,.83,RUST,5,.071)
    m.column(x,y,58.05,.12,3.68,"605145",7)
    m.box(x,y,60.66,.16,2,.17,metal("eec785"))


def porch(m):
    w=m.wall((-34.89,7.42),(-34.89,-22.04))
    s=w.length/2
    m.box(-32.3,-7.32,.11,6.34,29.77,.62,GRANITE)
    for j in range(4):
        w.box(s,.13+.148*j,29.7,1.92-.39*j,.151,GRANITE,.89-.195*j)
    for i,dx in enumerate((-11.66,0,11.66)):
        r=2.85 if i==1 else 1.94
        h=6.39 if i==1 else 5.6
        k=s+dx
        w.arch(k,.7,2*r,8.04,"4b3630",-4.8)
        w.panel(k,.76,2*r-.43,4.51,"7d4f39",-4.71)
        archway(w,k,h,r,.75,4.98,GRANITE,SAND,.25)
        archway(w,k,h,r+.71,.19,.61,COCOA,SAND,.45)
        pediment(w,k,h+r+.76,r*2+2.1,2.83,GRANITE,RUST,.35)
        for side in (-1,1):
            a=k+side*(r+.47)
            w.box(a,.71,1.04,4.98,h-.71,RUST,-2.3)
            if m.detail:
                for off in (-.25,.25):
                    doric(m,*w.xy(a+off,.31),.74,h-.78,.24,SAND,GRANITE)
                w.box(a,h-.52,1.21,.77,.52,SAND,.26)
        if m.detail:
            m.light(*w.xy(k,-1.45),4.92,9,"ffb061")
            m.light(*w.xy(k,.92),h+r,9,"ffab58")
    for sign in (-1,1):
        a=s+sign*6.51
        w.box(a,.71,5.14,4.93,1.41,SAND,-2.36)
        w.box(a,6.49,5.24,5.11,2.17,RUST,-2.34)
        for j in range(4):
            doric(m,*w.xy(a+(j-1.5)*1.25,.063),2.14,4.52,.24,GRANITE,SAND)
    m.box(-31.12,-7.34,9.18,5.57,29.32,.73,ROOF)


GLAZE=glass("533e3a")


def build(m):
    # Greek cross and rounded apse, behind the arcades facing Copley Square.
    m.box(-7.62,-7.58,0,44.34,17.82,19.63,GRANITE)
    hip(m,-7.62,-7.58,19.56,44.74,18.26,7.83,ROOF,44.66)
    m.column(12.22,-7.4,0,9.26,19.31,SAND,22)
    m.column(12.22,-7.4,19.28,9.66,7.92,ROOF,22,.39)
    for z in (2,3.43,7.65,8.89,17.94,19.11):
        m.column(12.22,-7.4,z,9.39,.41,RUST,22)
    if m.detail:
        for w in m.walls(circle(12.22,-7.4,9.25,22)):
            if w.a[0]>13:opening(w,w.length/2,9.7,1.53,7.34,SHADE)
    m.box(-3.4,-7.88,0,17.92,37.31,19.16,SAND)
    hip(m,-3.4,-7.88,19.15,18.52,37.44,8.46,ROOF,37.44)
    for i,w in enumerate(m.walls(rectangle(-3.4,-7.88,17.92,37.31))):
        if i%2:
            # The transept returns use the same banded Longmeadow sandstone.
            for side in [-1,1]:
                p=w.length*.5+side*13.94
                for j,z in enumerate([2.12,7.12,9.65,17.84,18.68]):
                    w.box(p,z,9.53,.34,.27,RUST if j!=2 else GRANITE,.08)
                for d in (-1,1):
                    opening(w,p+d*1.67,3.22,1.49,3.31,SHADE)
                    opening(w,p+d*1.67,10.81,1.97,5.86,PANE)
            continue
        s=w.length/2
        pediment(w,s,19.08,18.09,8.52,GRANITE,COCOA,.13)
        for z in (3.49,8.21,9.51,11.92,18.53):
            w.box(s,z,w.length+.18,.43,.32,RUST,.05)
        for j in range(3):
            opening(w,s+(j-1)*3.66,10.17,2.34,8.44,PANE)
            opening(w,s+(j-1)*3.66,3.52,1.89,3.47,SHADE)
        if m.detail:
            pattern(w,7.16,.47)
            for k in (-1,0,1):
                opening(m.wall(w.xy(0,.2),w.xy(w.length,.2)),s+2.36*k,20,1.23,3.45-abs(k)*1.19,SHADE)
            w.box(s,19.59,9.2,.43,.3,BORDER,.4)
            for side in (-1,1):
                m.column(*w.xy(s+side*8.48,-.09),.13,.77,19.86,GRANITE,8)
                m.column(*w.xy(s+side*8.48,-.09),19.83,.87,4.55,RUST,8,0)
    m.box(-26.03,-7.42,.1,7.83,29.56,20.36,SAND)
    for i,u in enumerate(m.walls(rectangle(-26.03,-7.42,7.83,29.56))):
        if i==3:continue
        for end in (-1,1) if i==1 else (0,):
            a=u.length/2+end*11.86
            width=5.7 if end else 7.8
            for z,trim in ((2.26,RUST),(7.29,COCOA),(10.53,RUST),(11.04,BORDER),(18.8,RUST)):
                u.box(a,z,width+.1,.4,.24,trim,.036)
            for d in (-1,1):
                opening(u,a+d*1.26,11.59,1.61,6.45,PANE)
                opening(u,a+d*1.26,3.28,1.47,3.42,SHADE)
            if m.detail:
                for j in range(10):
                    u.panel(a+width*(j-4.5)/10,19.24+.59*(j%2),width/10,.59,COCOA,.08)
    for i,u in enumerate(m.walls(rectangle(-7.62,-7.58,44.34,17.82))):
        if i%2:continue
        t=12.53 if i==0 else 31.81
        for z in (2.2,8.26,9.37,18.73):
            u.box(t,z,10.13,.38,.37,RUST,.08)
        for j in [-1,0,1]:
            opening(u,t+j*2.94,3.45,1.38,4.19,SHADE)
            opening(u,t+j*2.94,10.41,1.86,7.42,PANE)
    m.box(-26.03,-7.42,20.41,8.45,30.01,.65,RUST)
    w=m.wall((-29.95,7.36),(-29.95,-22.2))
    for j in range(5):
        a=w.length/2+(j-2)*2.81
        opening(w,a,10.3,2.24,8.32,PANE)
        if m.detail:
            for side in (-1,1):
                doric(m,*w.xy(a+side*1.31,.54),10.18,6.94,.23,GRANITE,SAND)
    pattern(w,19.17,.44)
    for y in [-18.85,3.7]:
        m.box(-26.08,y,20.98,7.1,6.58,5.57,RUST)
        for u in m.walls(rectangle(-26.08,y,7.1,6.58)):
            for s in (-1,1):
                opening(u,u.length*.5+s*1.24,21.74,1.47,3.73,SHADE)
        for a,b in rectangle(-26.08,y,6.28,5.81):
            m.column(a,b,20.97,.74,5.43,GRANITE,7)
            m.column(a,b,26.33,.84,2.18,RUST,7,0)
        m.column(-26.08,y,26.19,4.72,9.21,COCOA,8,.1,phase=pi/8)
        if m.detail:
            for p in circle(-26.08,y,4.76,8,pi/8):
                m.beam((*p,26.19),(-26.08,y,35.67),.093,RUST,5)
            m.column(-26.08,y,26.44,4.56,.23,BORDER,8,phase=pi/8)
        m.column(-26.08,y,35.34,.16,1.59,RUST,6)
    for d in (-1,1):
        for s in (9.4,12.35):
            opening(w,w.length/2+d*s,12.04,1.84,6.57,SHADE)
    porch(m)
    bell(m)
    # Parish house and cloister occupy the northeast corner.
    for a,b,c,d,z in [(25.54,17.6,12.31,29.43,17.63),(14.02,24.17,13.16,16.37,17.67)]:
        m.box(a,b,0,c,d,z,SAND)
        hip(m,a,b,z,c+.44,d+.43,6.11,ROOF)
        for w in m.walls(rectangle(a,b,c,d)):
            for floor in range(3):
                w.row(round(w.length/3.1),3+floor*4.76,2.62,1.37,GLAZE,.8)
            w.box(w.length/2,16.78,w.length+.13,.57,.55,COCOA)
    m.box(10.1,7.12,0,5.5,17.26,7.56,GRANITE)
    hip(m,10.1,7.12,7.54,5.86,17.46,2.71,PATINA)
    if m.detail:
        for x in (-30,-19,-8,3):
            m.light(x,-24.52,5.52,13.5,"ffb76b")
