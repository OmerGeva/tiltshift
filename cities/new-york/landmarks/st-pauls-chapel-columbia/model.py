"""St. Paul's Chapel, Columbia University. Brick cross plan, apse and tiled dome.

Local +X runs along the axis from the west porch to the Amsterdam Avenue apse.
The origin is the centre of the crossing, under the dome.
"""
from math import pi, sin, cos, tau
from art import (rectangle, circle, brick, ashlar, shingle, standing_seam, metal,
                 glass, warm, lit)
from details import archway, roundel

# Low walls of the body, counterclockwise. The porch and apse join its two ends.
BODY=[(-15.2,-8),(-9.25,-8),(-9.25,-9.25),(-5.95,-9.25),(-5.95,-12.5),(5.95,-12.5),
      (5.95,-9.25),(9.25,-9.25),(9.25,-8.1),(16.4,-8.1),(16.4,8.1),(9.25,8.1),
      (9.25,9.25),(5.95,9.25),(5.95,12.5),(-5.95,12.5),(-5.95,9.25),(-9.25,9.25),
      (-9.25,8),(-15.2,8)]
APSE=(16.4,0,6.15)

PLACE=dict(name="St. Paul's Chapel",at=[-73.96094148,40.80785531],angle=-29.384,
           group="attraction",order=60,anchor=[0,0,36],view=[-4,0,13,19.1,60,146],detail=90,
           replace=[[(-20.4,-8.9),(-15,-8.9),(-15,-7.8),(-9,-7.8),(-9,-9),(-5.7,-9),
                     (-5.7,-12.2),(5.7,-12.2),(5.7,-9),(9,-9),(9,-7.8),(16.4,-7.8),(16.4,-5.8),
                     (20.6,-4.2),(22.4,0),(20.6,4.2),(16.4,5.8),(16.4,7.8),(9,7.8),(9,9),
                     (5.7,9),(5.7,12.2),(-5.7,12.2),(-5.7,9),(-9,9),(-9,7.8),(-15,7.8),
                     (-15,8.9),(-20.4,8.9)]],
           clear=[[0,0,19,25.4],[-3,0,35.6,18.6],[18,0,10,12.6],[-11.5,-11.3,8,6]])

BRICK=brick("a4675a")
SHADE=brick("825046")
STONE=ashlar("ddd1bb")
TRIM="e8dec9"
TILE=shingle("8c9471")
RIDGE="7c8a5e"
COPPER=metal("6fa392")
SEAM=standing_seam("7d8380")
DARK=glass("2f4152")
STAINED=glass("4d6480")
GLOW=warm("6f6554")
DOOR="4a2c26"
MARBLE="dcc3b2"
FLOOR,LOW,EAVE,PEAK=1.6,11.9,16.7,19.05


def band(m,ring,z,h,out,paint,gap=()):
    """Moulding along each wall. Named edges stay open around a tall window."""
    for i,w in enumerate(m.walls(ring)):
        if i in gap:
            for s in (1.27,w.length-1.27):
                w.box(s,z,2.54+out*2 if out<.2 else 2.7,out*2,h,paint)
        else:
            w.box(w.length/2,z,w.length+out*2,out*2,h,paint)


def balustrade(m,a,b,z=LOW,piers=1):
    w=m.wall(a,b)
    n=w.length
    if not m.detail:
        w.box(n/2,z,n,.46,1.05,STONE)
        w.box(n/2,z+1.05,n,.52,.25,TRIM)
        return
    w.box(n/2,z,n,.5,.4,STONE)
    w.box(n/2,z+1.05,n,.52,.25,TRIM)
    for i in range(piers+1):
        w.box(.4+(n-.8)*i/piers,z+.4,.8,.44,.65,STONE)
    gap=(n-.8)/piers
    k=max(2,round((gap-.8)/.52))
    for i in range(piers):
        for j in range(k):
            s=.8+i*gap+(gap-.8)*(j+.5)/k
            m.column(*w.xy(s),z+.4,.13,.65,TRIM,5,cap=False)


def gable(m,turn,a,b,half,ends):
    """A pitched arm of the cross. turn=0 follows X and turn=1 follows Y."""
    def p(l,t,z):
        return (-t,l,z) if turn else (l,t,z)
    e,k=EAVE,PEAK-.12
    for s in (-1,1):
        q=[p(a,s*half,LOW),p(b,s*half,LOW),p(b,s*half,e),p(a,s*half,e)]
        m.quad(*(q if s<0 else [q[1],q[0],q[3],q[2]]),BRICK)
        r=[p(a,s*(half+.25),e+.02),p(b,s*(half+.25),e+.02),p(b,0,PEAK),p(a,0,PEAK)]
        m.quad(*(r if s<0 else [r[1],r[0],r[3],r[2]]),TILE)
    for l,s in ((a,-1),(b,1)):
        if s not in ends:
            continue
        f=[p(l,-half,LOW),p(l,half,LOW),p(l,half,e),p(l,0,k),p(l,-half,e)]
        if s<0:
            f=f[::-1]
        for i in (1,2,3):
            m.tri(f[0],f[i],f[i+1],BRICK)
        # Raking stone cornice with short returns at the shoulders.
        for t in (-1,1):
            m.beam(p(l+s*.08,t*(half+.35),e+.02),p(l+s*.08,0,PEAK+.05),.3,TRIM,4)
            x,y,_=p(l+s*.06,t*(half-.7),0)
            w,d=(1.9,.62) if turn else (.62,1.9)
            m.box(x,y,e-.42,w,d,.34,TRIM)
    if m.detail:
        m.beam(p(a,0,PEAK+.03),p(b,0,PEAK+.03),.13,RIDGE,4)


def cross(m,x,y,z,h,paint,side):
    """Plain cross. side is its broad local axis."""
    t=h*.16
    m.box(x,y,z,t,t,h,paint)
    m.box(x,y,z+h*.55,t*.9 if side else h*.68,h*.68 if side else t*.9,t,paint)


def transept(m,w,occupied):
    """Tall round window over a stone doorway, centred on a gable wall."""
    c=w.length/2
    w.arch(c,6.6,5.7,7.45,STONE,.07,20 if m.detail else 10)
    if m.detail:
        archway(w,c,11.2,2.85,.95,.34,STONE,TRIM,.3,18)
    else:
        w.arch(c,11.2,7.6,3.8,STONE,.05,10)
    # Three lower lights and a half-round head.
    for i,s in enumerate((-1.95,0,1.95)):
        width=2.1 if i==1 else 1.16
        fill=GLOW if occupied and i==1 else STAINED
        if i==1:
            w.arch(c,6.95,width,5.75,fill,.14)
        else:
            w.panel(c+s,6.95,width,3.9,fill,.14)
    n=6 if m.detail else 3
    for i in range(n):
        a,b=pi*i/n+.03,pi*(i+1)/n-.03
        q=[w.pt(c+r*cos(t),11.2+r*sin(t),.14) for r,t in ((1.5,a),(2.62,a),(2.62,b),(1.5,b))]
        m.quad(*q,STAINED)
    if m.detail:
        for z in (8.25,9.55):
            for s,width in ((-1.95,1.16),(0,2.1),(1.95,1.16)):
                w.panel(c+s,z,width,.07,TRIM,.17)
        for s in (-1.2,1.2):
            w.box(c+s,6.6,.24,.3,4.6,TRIM,.12)
        w.box(c,11,5.7,.3,.22,TRIM,.13)
    w.box(c,6.3,6.1,.6,.34,TRIM,.12)
    w.box(c,-1,3.1,.5,6.1,STONE,.08)
    w.box(c,4.95,3.5,.8,.3,TRIM,.12)
    w.panel(c,.3,1.75,3.8,DOOR,.35)
    for s in (0,w.length):
        w.box(s+(.75 if s==0 else -.75),LOW+.45,1.5,.24,3.85,BRICK,.02)


def porch(m):
    front,back=-20.65,-15.2
    # Two brick end blocks leave an open bay between them.
    for s in (-1,1):
        m.box((front+back)/2,s*7.25,-3,back-front,3.7,12.8,BRICK)
        m.box((front+back)/2,s*7.25,-3,back-front+.24,3.94,4.45,STONE)
        w=m.wall((front,s*7.25+1.85),(front,s*7.25-1.85))
        w.arch(1.85,1.5,1.95,3.9,SHADE,.05,10)
        if m.detail:
            archway(w,1.85,4.43,.98,.22,.1,SHADE,SHADE,.09,10)
            w.panel(1.85,6.2,2.45,2.8,SHADE,.03)
            w.panel(1.85,6.29,2.27,2.62,BRICK,.045)
    m.box((front+back)/2-.1,0,-3,back-front+.2,10.8,3+FLOOR,STONE)
    n=5 if m.detail else 2
    for i in range(n):
        d=(.36 if m.detail else .9)*(n-i)
        m.box(front-.2-d/2,0,-1 if i==0 else FLOOR-.17*(n-i)-.17,d,12.4-.2*i,
              FLOOR-.17*(n-i)+1 if i==0 else .17,TRIM)
    for v in (-5,-1.68,1.68,5):
        x=front+.68
        m.box(x,v,FLOOR,1.36,1.36,.2,TRIM)
        k=14 if m.detail else 8
        m.column(x,v,FLOOR+.2,.64,.28,TRIM,k,.56,cap=False)
        m.column(x,v,FLOOR+.48,.54,7.05,TRIM,k,.45,cap=False)
        m.column(x,v,FLOOR+7.5,.46,.36,TRIM,k,.62)
        m.box(x,v,FLOOR+7.83,1.34,1.24,.33,TRIM)
    # Entablature, ceiling and roof terrace.
    m.box((front+back)/2,0,9.75,back-front,18.2,1.65,STONE,top=False,bottom=False)
    m.box((front+back)/2,0,9.75,back-front-.02,10.8,.05,SHADE,top=False)
    for s in (-1,1):
        w=m.wall((front,s*7.25+1.85),(front,s*7.25-1.85))
        w.panel(1.85,10.2,2.3,.95,SHADE,.04)
        if m.detail:
            for i in range(3):
                a=1.85+(i-1)*.72
                m.quad(w.pt(a,10.4,.07),w.pt(a+.27,10.67,.07),w.pt(a,10.94,.07),w.pt(a-.27,10.67,.07),TRIM)
    m.box((front+back)/2-.1,0,11.35,back-front+.9,19.1,.55,TRIM,top="b9b3a8")
    m.box((front+back)/2,0,9.7,back-front+.16,18.36,.28,TRIM,top=False,bottom=False)
    x=front+.2
    balustrade(m,(x,8.95),(x,5.45),piers=1)
    balustrade(m,(x,5.45),(x,-5.45),piers=3)
    balustrade(m,(x,-5.45),(x,-8.95),piers=1)
    balustrade(m,(x,-8.95),(back,-8.95),piers=2)
    balustrade(m,(back,8.95),(x,8.95),piers=2)
    # Doorway deep in shadow behind the columns.
    w=m.wall((back,5.4),(back,-5.4))
    w.box(5.4,FLOOR,3.1,.4,5.4,STONE,.02)
    w.box(5.4,FLOOR+5.35,3.7,.8,.36,TRIM,.06)
    w.panel(5.4,FLOOR,1.95,4.5,DOOR,.24)
    if m.detail:
        w.panel(5.4,FLOOR+3.65,1.75,.7,GLOW,.26)
        for i in range(4):
            for s in (-.45,.45):
                w.panel(5.4+s,FLOOR+.25+.82*i,.68,.62,"60392f",.26)
    for s in (-1,1):
        m.light(-18,s*3.2,FLOOR+.4,6,"ffc78a")
        # Bronze lamp standards in front of the end blocks.
        x,y=front-.85,s*7.25
        m.box(x,y,-1,1.35,1.5,2.55,STONE)
        m.column(x,y,2.1 if m.detail else 1.55,.16,2.35 if m.detail else 3.1,COPPER,6,.12,cap=False)
        if m.detail:
            m.column(x,y,1.55,.42,.55,COPPER,8,.2)
            m.column(x,y,4.4,.32,.14,COPPER,8)
            for i in range(3):
                a=tau*i/3
                m.ellipsoid(x+.27*cos(a),y+.27*sin(a),4.7,.2,.2,.2,lit("fff0d2"),6,4)
        m.ellipsoid(x,y,4.98,.24,.24,.24,lit("fff0d2"),6,4 if m.detail else 2)
        m.light(x,y,4.9,7,"ffd095")
    # Blank round relief panel set in the west gable. No artwork is reproduced.
    w=m.wall((-16.2,6),(-16.2,-6))
    roundel(w,6,14.95,2.05,MARBLE,TRIM,.12,.32,28 if m.detail else 12)
    for s in (-1,1):
        w.panel(6+s*3.6,LOW,.32,3.7,TRIM,.05)
        a,b=(6+s*2.35,15.95),(6+s*3.76,15.35)
        q=[w.pt(a[0],a[1],.05),w.pt(b[0],b[1],.05),w.pt(b[0],b[1]+.32,.05),w.pt(a[0],a[1]+.36,.05)]
        m.quad(*(q if s>0 else [q[1],q[0],q[3],q[2]]),TRIM)
    cross(m,-16.15,0,PEAK+.1,1.6,TRIM,True)


def apse(m):
    x,y,r=APSE
    # Five window bays. Each has one broad flat and narrow turns at the piers.
    turns=[radians for i in range(5) for radians in
           [(-72+36*i+d)*pi/180 for d in ((-18,-10,10) if i==0 else (-10,10))]]+[pi/2]
    def arc(q):
        return [(x+q*cos(a),y+q*sin(a)) for a in turns]
    def ring(q0,z0,q1,z1,paint):
        a,b=arc(q0),arc(q1)
        for i in range(len(a)-1):
            m.quad((*a[i],z0),(*a[i+1],z0),(*b[i+1],z1),(*b[i],z1),paint)
    ring(r,-3,r,14.6,BRICK)
    def course(z,h,q,paint):
        ring(q,z,q,z+h,paint)
        ring(q,z+h,r-.02,z+h,paint)
        ring(r-.02,z,q,z,paint)
    course(-3,4.25,r+.16,STONE)
    course(9.75,.3,r+.14,TRIM)
    course(11.35,.55,r+.42,TRIM)
    course(11.9,.55,r+.14,STONE)
    ring(r-.02,14.4,r+.55,14.6,SHADE)
    ring(r+.55,14.6,r+.55,14.72,COPPER)
    a=arc(r+.55)
    for p,q in zip(a,a[1:]):
        m.tri((*p,14.72),(*q,14.72),(16.95,0,16.75),SEAM)
    for i in range(5):
        a=(-72+36*i)*pi/180
        def at(b,q=r):
            return (x+q*cos(b),y+q*sin(b))
        w=m.wall(at(a-10*pi/180),at(a+10*pi/180))
        c=w.length/2
        w.arch(c,4.55,2.1,4.95,TRIM,.05,12 if m.detail else 6)
        w.arch(c,4.8,1.6,4.4,GLOW if i in (1,4) else STAINED,.09,10 if m.detail else 6)
        roundel(w,c,2.9,.85,MARBLE,TRIM,.07,.17,16 if m.detail else 8)
        w.panel(c,-1.5,1.15,1.9,DARK,.2)
        if m.detail:
            w.box(c,4.42,2.3,.4,.2,TRIM,.1)
            for z in (5.9,7,8.1):
                w.panel(c,z,1.6,.06,TRIM,.12)
            w.panel(c,4.8,.06,4.3,TRIM,.12)
            w.box(c,.42,1.6,.5,.2,TRIM,.2)
            m.tri(w.pt(c-.9,.62,.42),w.pt(c+.9,.62,.42),w.pt(c,1.08,.42),TRIM)
            w.box(c,-1.7,1.6,.5,.18,TRIM,.2)
    for i in range(6):
        b=(-90+36*i)*pi/180
        if 0<i<5:
            m.box(x+r*cos(b),y+r*sin(b),1.25,.34,.95,8.5,BRICK,b)
    for i in range(1,10 if m.detail else 1):
        b=(-90+18*i)*pi/180
        m.box(x+(r-.03)*cos(b),y+(r-.03)*sin(b),12.45,.3,.5,2,BRICK,b)
    if m.detail:
        # Sunburst brick rounds in the attic, one between each pair of piers.
        for i in range(10):
            b=(-81+18*i)*pi/180
            q=r*.992
            c=(x+q*cos(b),y+q*sin(b))
            w=m.wall((c[0]+.7*sin(b),c[1]-.7*cos(b)),(c[0]-.7*sin(b),c[1]+.7*cos(b)))
            roundel(w,.7,13.4,.36,TRIM,SHADE,.09,.12,10)


def dome(m):
    turn=pi/16
    k=1/cos(turn)                         # Circumradius from face distance.
    def poly(r):
        return circle(0,0,r*k,16,turn)
    def skin(r0,z0,r1,z1,paint):
        m.sides(poly(r0),z0,poly(r1),z1,paint)
    skin(9.1,16,9.1,20.4,BRICK)
    skin(9.1,20.4,9.38,20.5,TRIM)
    skin(9.38,20.5,9.38,20.82,TRIM)
    skin(9.38,20.82,8.72,21.15,TRIM)
    skin(8.72,21.1,8.72,25.1,BRICK)
    # Broad tile skirt, dark underneath, then the short upper drum.
    skin(8.7,24.85,10.15,25.12,"5b4b40")
    skin(10.15,25.12,10.15,25.28,COPPER)
    skin(10.15,25.28,8,25.95,TILE)
    skin(8,25.9,8,27.2,BRICK)
    skin(8,27.05,8.34,27.2,TRIM)
    skin(8.34,27.2,8.34,27.35,COPPER)
    shell=[(8.34,27.35),(7.3,27.82),(6.3,28.52),(5.3,29.25),(4.3,29.93),(3.3,30.48),
           (2.3,30.86),(1.2,31.08)]
    if not m.detail:
        shell=shell[::2]+shell[-1:]
    for (r0,z0),(r1,z1) in zip(shell,shell[1:]):
        skin(r0,z0,r1,z1,TILE)
    if m.detail:
        for i in range(16):
            a=turn+tau*i/16
            path=[(r*k*cos(a),r*k*sin(a),z+.03) for r,z in shell]
            m.rail(path,.075,RIDGE,4)
            m.beam((10.15*k*cos(a),10.15*k*sin(a),25.3),(8*k*cos(a),8*k*sin(a),25.97),.08,RIDGE,4)
    lights={1,4,8,11,14}
    for i,w in enumerate(m.walls(poly(8.72))):
        c=w.length/2
        paint=GLOW if i in lights else STAINED
        if m.detail:
            w.arch(c,21.15,2.35,3.5,SHADE,.04,12)
            archway(w,c,23.47,1.17,.2,.12,BRICK,SHADE,.14,10)
            w.arch(c,21.45,1.4,2.75,TRIM,.06,10)
        w.arch(c,21.55,1.2,2.55,paint,.09,8 if m.detail else 4)
        if m.detail:
            for s in (-1.36,1.36):
                w.box(c+s,23.3,.34,.42,.24,TRIM,.05)
            for z in (22.3,23.1):
                w.panel(c,z,1.2,.05,TRIM,.11)
        # Pier on the corner between two bays.
        a=turn+tau*i/16
        r=8.72*k
        m.box(r*cos(a),r*sin(a),21.05,.5,.78,3.75,BRICK,a)
        if m.detail:
            m.box(r*cos(a),r*sin(a),24.5,.68,.98,.3,TRIM,a)
            m.box(r*cos(a),r*sin(a),21,.72,1,.3,TRIM,a)
    if m.detail:
        for i,w in enumerate(m.walls(poly(9.1))):
            if i%4==3:                    # The four gable ridges meet these faces.
                continue
            c=w.length/2
            w.panel(c,18.55,1.9,.82,TRIM,.05)
            roundel(w,c,18.96,.33,DARK if i%2 else MARBLE,TRIM,.08,.07,10)
        for w in m.walls(poly(8)):
            w.panel(w.length/2,26.4,1.35,.4,TRIM,.04)
    # Lantern of slim stone columns under a small copper cap.
    n=12 if m.detail else 8
    m.column(0,0,31,1.42,.32,TRIM,n,1.28)
    m.column(0,0,31.3,.7,1.95,GLOW,8,cap=False)
    for i in range(8):
        a=tau*(i+.5)/8
        m.column(.94*cos(a),.94*sin(a),31.3,.17,1.95,TRIM,5,cap=False)
    m.column(0,0,33.2,1.12,.2,TRIM,n,1.32)
    m.column(0,0,33.4,1.32,.14,TRIM,n)
    m.lathe(0,0,[(1.2,33.54),(.85,33.95),(.3,34.2),(.12,34.4)],COPPER,n)
    cross(m,0,0,34.3,.95,COPPER,True)
    m.light(0,0,32.2,5,"ffd29a")


def body(m):
    m.prism(BODY,-3,LOW,BRICK,cap="aaa69a")
    south,north=4,14
    band(m,BODY,-3,4.25,.13,STONE)
    band(m,BODY,9.75,.3,.13,TRIM,(south,north))
    if m.detail:
        band(m,BODY,10.05,1.3,.025,SHADE,(south,north))
    band(m,BODY,11.35,.55,.38,TRIM,(south,north))
    gable(m,0,-16.2,16.95,6,(-1,1))
    gable(m,1,-12.5,12.5,5.95,(-1,1))
    # Corner bays carry the crossing. Their small tiled roofs meet the drum.
    for sx in (-1,1):
        for sy in (-1,1):
            x,y=sx*7.55,sy*7.55
            m.box(x,y,LOW,3.4,3.4,EAVE-LOW,BRICK,top=False,bottom=False)
            m.box(x,y,LOW,3.62,3.62,.5,STONE,bottom=False)
            m.box(x,y,EAVE-.35,3.8,3.8,.36,TRIM)
            m.prism(rectangle(x,y,3.9,3.9),EAVE,EAVE+.85,TILE,
                    roof=rectangle(sx*6.5,sy*6.5,1.8,1.8))
    for s in (-1,1):
        # Low side roofs beside the nave and chancel, edged in stone.
        for a,b,v in ((-15,-9.5,7.78),(9.5,16.2,7.88)):
            p,q=(a,s*v),(b,s*v)
            balustrade(m,*((p,q) if s<0 else (q,p)),piers=2)
        balustrade(m,*(((16.2,-7.88),(16.2,-6.1)) if s<0 else ((16.2,6.1),(16.2,7.88))),piers=1)
    walls=m.walls(BODY)
    transept(m,walls[south],True)
    transept(m,walls[north],False)
    if m.detail:
        for i in (south,north):
            w=walls[i]
            for s in (1.25,w.length-1.25):
                roundel(w,s,10.7,.34,TRIM,SHADE,.06,.09,10)
        for i in (0,2,6,8,10,12,16,18):
            w=walls[i]
            n=max(1,round(w.length/1.5))
            for j in range(n):
                s=w.length*(j+.5)/n
                m.quad(w.pt(s,10.42,.06),w.pt(s+.28,10.7,.06),w.pt(s,10.98,.06),w.pt(s-.28,10.7,.06),TRIM)
        for i in (8,10):
            w=walls[i]
            w.arch(w.length/2,2.4,.7,1.8,TRIM,.05,8)
            w.arch(w.length/2,2.5,.5,1.6,DARK,.08,8)


def build(m):
    body(m)
    porch(m)
    apse(m)
    dome(m)
