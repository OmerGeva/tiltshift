"""1713 Old State House: stepped brick gables, slate dormers and a three-stage tower.

Heights are metres above the drawn ground at the centre of the site. State
Street climbs about 1.5 m from the balcony end to the Washington Street end.
"""
from math import cos, sin, pi, tau
from art import brass, brick, shingle, rectangle, glass, warm, metal, washed
from details import sash, roundel, hip, doric

PLACE=dict(name="Old State House",group="civic",order=13,
           at=[-71.05747830,42.35871984],angle=3.63,
           view=[2,0,12,19.42,57,-113],replace=[[0,0,23,8]],detail=52)
BRICK=brick("a85c50")
ROW="854d44"
STONE="87625b"
GRANITE="8d8f92"
TRIM="f7e8d6"
CREAM="f0dfc5"
FLAT="e1c8a7"
GOLD=brass("ffc45d")
SILVER=metal("cdd6da")
PATINA="8fb3a0"
COPING="6d5a55"
DOOR="2c4540"
GLASS=glass("4b515d")
LIT=warm("444956")
CAP=shingle("5c7182")
CHEEK=shingle("4f6272")

L,D=34.08,11.46
EAVE,RIDGE,REACH=10.1,15.93,6.1
SLOPE=(RIDGE-EAVE)/REACH
SHOULDER,STEP,APEX=12.6,14.62,15.95
DORMERS=(-11.45,-5.97,0,5.7,11.05)
# Occupied rooms on each wall: south, east, north, west.
LOWER=((2,7),(2,),(1,8),())
UPPER=((4,9),(0,),(3,6,10),(2,))


def ground(x):
    return -.043*x


def opening(w,s,z,width,h,fill):
    """Sash up close. A trim surround and the same pane from far away."""
    if w.model.detail:
        sash(w,s,z,width,h,fill,TRIM,arched=False)
    else:
        w.panel(s,z-.1,width+.36,h+.24,TRIM,.05)
        w.panel(s,z+.08,width,h-.1,fill,.11)


def pillar(m,x,y,z,h,r):
    if m.detail:
        doric(m,x,y,z,h,r,CREAM,TRIM)
    else:
        m.column(x,y,z,r*1.05,h,CREAM,5,cap=False)


def roof_gable(w,s,z,width,rise,back,front,face,roof,ridge_back=None):
    """Small pitched roof running out from a wall, with a closed front."""
    m=w.model
    rb=back if ridge_back is None else ridge_back
    a,b=w.pt(s-width/2,z,front),w.pt(s+width/2,z,front)
    top=w.pt(s,z+rise,front)
    far=w.pt(s,z+rise,rb)
    m.tri(a,b,top,face)
    m.quad(w.pt(s-width/2,z,back),a,top,far,roof)
    m.quad(b,w.pt(s+width/2,z,back),far,top,roof)
    m.quad(w.pt(s-width/2,z,back),w.pt(s+width/2,z,back),b,a,face)


def dormer(w,s):
    m=w.model
    out=lambda y: y-D/2
    def roof_z(y): return RIDGE-SLOPE*y
    front,top,half=4.75,13.4,.83
    foot=roof_z(front)-.05
    back=(RIDGE-top)/SLOPE
    m.quad(w.pt(s-half,foot,out(front)),w.pt(s+half,foot,out(front)),
           w.pt(s+half,top,out(front)),w.pt(s-half,top,out(front)),TRIM)
    m.tri(w.pt(s-half,top,out(back)),w.pt(s-half,foot,out(front)),w.pt(s-half,top,out(front)),CHEEK)
    m.tri(w.pt(s+half,foot,out(front)),w.pt(s+half,top,out(back)),w.pt(s+half,top,out(front)),CHEEK)
    w.panel(s,foot+.33,.98,1.45,GLASS,out(front)+.05)
    if m.detail:
        w.panel(s,foot+1.03,.98,.07,TRIM,out(front)+.09)
        for d in (-.17,.17):w.panel(s+d,foot+.33,.045,1.45,TRIM,out(front)+.08)
        w.box(s,foot+.2,1.24,.16,.1,TRIM,out(front)+.05)
    roof_gable(w,s,top,2.0,.47,out(back+.1),out(front)+.2,TRIM,CAP,out((RIDGE-top-.47)/SLOPE))


def porch(w,s,floor,street,roof):
    """Pedimented doorway on granite pedestals, with a fanlight over dark doors."""
    m=w.model
    top=floor+3.15
    w.panel(s,floor,2.35,3.2,CREAM,.1)
    w.panel(s,floor,1.42,2.06,DOOR,.17)
    w.arch(s,floor+2.1,1.42,.76,LIT,.17,8 if m.detail else 4)
    if m.detail:
        w.panel(s,floor,.05,2.06,"1f3330",.2)
        for t in (.25,.5,.75):
            m.beam(w.pt(s,floor+2.16,.2),w.pt(s+.62*cos(pi*t),floor+2.16+.62*sin(pi*t),.2),.028,TRIM,4)
    for d in (-1.3,1.3):
        w.box(s+d,street-.45,.54,1.1,floor-street+.45,GRANITE,.55)
        pillar(m,*w.xy(s+d,.8),floor,3.15,.2)
        w.box(s+d,floor,.3,.5,3.15,CREAM,.25)
    n=max(1,round((floor-street)/.19))
    for i in range(n):
        reach=1.0+.27*(n-1-i)
        w.box(s,street-.3 if i==0 else street+(floor-street)*i/n,2.06,reach,
              (floor-street)/n+(.3 if i==0 else 0),GRANITE,reach/2)
    w.box(s,top,3.1,1.12,.46,TRIM,.56)
    w.box(s,top+.46,3.4,1.32,.13,FLAT,.66)
    roof_gable(w,s,top+.59,3.5,.92,0,1.36,CREAM,roof)
    if m.detail:
        m.rail([w.pt(s-1.72,top+.63,1.38),w.pt(s,top+1.49,1.38),w.pt(s+1.72,top+.63,1.38)],.065,TRIM,5)


def balustrade(m,x,y,half,z,h,count,urn):
    ring=rectangle(x,y,2*half,2*half)
    for w in m.walls(ring):
        m.box(*w.a,z,.32,.32,h+.05,TRIM,bottom=False)
        urnline=[(.09,z+h+.05),(.19*urn,z+h+.27),(.08,z+h+.4),(.11,z+h+.5),(0,z+h+.72*urn)]
        m.lathe(*w.a,urnline if m.detail else [urnline[0],urnline[1],urnline[4]],TRIM,6 if m.detail else 4)
        w.box(w.length/2,z,w.length-.32,.2,.13,TRIM)
        w.box(w.length/2,z+h-.13,w.length-.32,.22,.13,TRIM)
        if m.detail:
            for i in range(count):
                m.box(*w.xy(.16+(w.length-.32)*(i+.5)/count),z+.13,.11,.11,h-.26,TRIM,w.angle,top=False,bottom=False)


def tower(m):
    x,y=.08,.12
    m.box(x,y,13.3,4.6,4.6,4.8,CREAM,top=False,bottom=False)
    for z,h,width,c in [(18.1,.3,4.95,TRIM),(18.4,.42,5.42,FLAT),(18.82,.08,5.55,CAP),
                        (23.2,.28,4.0,TRIM),(23.48,.32,4.42,FLAT),(23.8,.07,4.52,CAP),
                        (26.65,.2,2.3,TRIM),(26.85,.28,2.66,FLAT)]:
        m.box(x,y,z,width,width,h,c)
    if m.detail:
        for w in m.walls(rectangle(x,y,4.6,4.6)):
            for e in (.19,w.length-.19):w.panel(e,13.3,.38,4.8,TRIM,.05)
            for i in range(11):w.box(.3+i*(w.length-.6)/10,18.24,.18,.2,.16,FLAT,.24)
    m.box(x,y,18.9,3.74,3.74,4.3,CREAM,top=False,bottom=False)
    m.box(x,y,23.87,2.02,2.02,2.78,CREAM,top=False,bottom=False)
    for j,w in enumerate(m.walls(rectangle(x,y,3.74,3.74))):
        s=w.length/2
        n=12 if m.detail else 6
        w.arch(s,19.35,2.5,3.5,TRIM,.05,n)
        w.arch(s,19.5,2.12,3.16,LIT,.1,n)
        for e in (.2,w.length-.2):w.panel(e,18.9,.4,4.3,TRIM,.07)
        if m.detail:
            # Two pointed lights share the round-headed opening.
            w.panel(s,19.5,.13,2.1,TRIM,.15)
            for d in (-1,1):
                m.rail([w.pt(s+d*u,z,.15) for u,z in ((0,21.6),(.14,22.05),(.4,22.45))],.045,TRIM,4)
                w.panel(s+d*.54,19.5,.05,2.55,TRIM,.14)
            for z in (20.2,20.9,21.6):w.panel(s,z,2.1,.05,TRIM,.14)
            w.box(s,22.72,.3,.16,.36,FLAT,.08)
            for i in range(9):w.box(.35+i*(w.length-.7)/8,23.3,.2,.2,.17,FLAT,.17)
        m.light(*w.xy(s,1.69),21.4,5.6,"ca8944")
    for w in m.walls(rectangle(x,y,2.02,2.02)):
        n=8 if m.detail else 5
        w.arch(1.01,24.55,1.08,1.95,TRIM,.04,n)
        w.arch(1.01,24.65,.84,1.72,GLASS,.08,n)
        for e in (.13,1.89):w.panel(e,23.87,.26,2.78,TRIM,.06)
        if m.detail:
            w.panel(1.01,24.65,.05,1.7,TRIM,.12)
            for z in (25.15,25.65):w.panel(1.01,z,.84,.05,TRIM,.12)
    balustrade(m,x,y,2.42,18.9,.98,13,1)
    balustrade(m,x,y,1.9,23.87,.92,10,.85)
    # Square gilded bell roof, turned finial and swallow-tailed vane.
    steps=[(1.33,27.13),(1.16,27.25),(1.05,27.52),(.82,27.84),(.45,28.1),(.2,28.35),(.13,28.78)]
    if not m.detail:steps=[steps[i] for i in (0,2,4,6)]
    for (a,z),(b,top) in zip(steps,steps[1:]):
        m.prism(rectangle(x,y,2*a,2*a),z,top,GOLD,cap=False,roof=rectangle(x,y,2*b,2*b))
    n=8 if m.detail else 5
    m.lathe(x,y,[(.13,28.78),(.3,28.95),(.27,29.07),(.07,29.15),(.21,29.36),(.21,29.48),(.05,29.72),(.04,30.95),(0,30.96)],GOLD,n)
    m.dome(x,y,30.9,.11,.13,GOLD,6,2)
    m.beam((x-.62,y,30.35),(x+.2,y,30.35),.04,GOLD,4)
    m.quad((x+.12,y,30.16),(x+.5,y,30.16),(x+.5,y,30.58),(x+.12,y,30.58),GOLD)
    for d in (0,.25):
        m.tri((x+.5,y,30.16+d),(x+1.2,y+.06,30.25+d),(x+.5,y,30.33+d),GOLD)
    if m.detail:m.beam((x,y-.42,30.0),(x,y+.42,30.0),.03,GOLD,4)


def gable_end(w,chimney):
    """Stepped brick wall. Its front continues the face of the main shell."""
    m=w.model
    s=w.length/2
    depth=.75
    line=[(0,9.9),(w.length,9.9),(w.length,SHOULDER),(s+4,SHOULDER),(s+4,STEP),
          (s,APEX),(s-4,STEP),(s-4,SHOULDER),(0,SHOULDER)]
    for out,flip in ((0,False),(-depth,True)):
        def put(*path):
            pts=[w.pt(line[i][0],line[i][1],out) for i in path]
            if flip:pts=pts[::-1]
            for j in range(1,len(pts)-1):m.tri(pts[0],pts[j],pts[j+1],BRICK)
        put(0,1,2,8)
        put(7,3,4,6)
        put(6,4,5)
    for i in range(1,8):
        a,b=line[i],line[i+1]
        m.quad(w.pt(*a,0),w.pt(*a,-depth),w.pt(*b,-depth),w.pt(*b,0),BRICK)
    for d in (-1,1):
        w.box(s+d*(w.length/2-.84),SHOULDER,1.8,depth+.16,.1,COPING,-depth/2)
        m.beam(w.pt(s+d*4.12,STEP+.03,-depth/2),w.pt(s,APEX+.06,-depth/2),.075,COPING,4)
        def rake(e,o):return w.pt(s+d*e[0],e[1],o)
        lo,hi=(4.14,STEP+.03),(0,APEX+.07)
        q=[rake(lo,.09),rake(hi,.09),rake(hi,-depth-.06),rake(lo,-depth-.06)]
        m.quad(*(q if d<0 else q[::-1]),COPING)
        q=[rake((4.14,STEP-.09),.09),rake((0,APEX-.05),.09),rake(hi,.09),rake(lo,.09)]
        m.quad(*(q if d<0 else q[::-1]),COPING)
    w.box(s,15.2,2.75,.72,chimney-15.32,BRICK,-.46)
    w.box(s,chimney-.12,2.95,.9,.12,COPING,-.46)


def oculus(w,s,z):
    roundel(w,s,z,.66,ROW,ROW,.03,.1,14 if w.model.detail else 8)
    roundel(w,s,z,.47,GLASS,TRIM,.08,.1,14 if w.model.detail else 8)
    if w.model.detail:
        for j in range(4):
            c,d=.36*cos(pi*j/4),.36*sin(pi*j/4)
            w.model.beam(w.pt(s-c,z-d,.1),w.pt(s+c,z+d,.1),.022,TRIM,4)


def volute(w,s,z,sign,r,paint,thick,out):
    """A flat C-scroll that curls in toward its own centre."""
    n=11 if w.model.detail else 6
    path=[]
    for j in range(n+1):
        a=pi*.5+sign*tau*1.25*j/n
        k=r*(1-.72*j/n)
        path.append(w.pt(s+k*cos(a),z+k*sin(a),out))
    w.model.rail(path,thick,paint,5 if w.model.detail else 3)


def crest(w):
    """Lion on the south shoulder and unicorn on the north, both facing the clock."""
    m=w.model
    s=w.length/2
    n=8 if m.detail else 4
    o=-.32
    for d in (-1,1):
        body=GOLD if d<0 else SILVER
        def p(u,v,e=0):return w.pt(s+d*(4.98-u),SHOULDER+.1+v,o+e)
        def limb(*path,r=.1,paint=None):m.rail([p(*q) for q in path],r,paint or body,6 if m.detail else 3)
        # Carved white base sweeps up against the gable step.
        limb((-.72,.12),(-.2,.13),(.4,.22),(.72,.6),(.78,1.25),(.62,1.5),r=.13,paint=TRIM)
        volute(w,s+d*(4.98-.52),SHOULDER+.48,d,.3,TRIM,.08,o)
        m.beam(p(-.27,.82),p(.0,1.42),.27,body,n,.33)
        m.beam(p(-.45,.62),p(-.27,.86),.17,body,n,.27)
        for e,foot in ((-.15,-.52),(.15,.08)):
            limb((-.3,.75,e),(foot-.02+.1,.5,e),(foot,.2,e),r=.11)
        for e,v in ((-.17,1.12),(.17,1.36)):
            limb((.02,1.38,e),(.36,v+.08,e),(.66,v,e),r=.092)
        limb((-.42,.62),(-.74,.75),(-.66,1.15),(-.8,1.42),r=.05)
        if d<0:
            k=(9,6) if m.detail else (5,3)
            m.ellipsoid(*p(-.03,1.66),.31,.33,.42,body,*k)
            m.ellipsoid(*p(.12,1.86,.05),.2,.23,.22,body,*k)
            m.beam(p(.24,1.8,.07),p(.4,1.76,.09),.11,body,n,.08)
            m.column(*w.xy(s+d*4.94,o),SHOULDER+2.13,.13,.2,"b5423f",n,.18)
            if m.detail:
                for j in range(5):
                    c,e=.18*cos(tau*j/5),.18*sin(tau*j/5)
                    m.beam(p(.04+c,2.03,e),p(.04+c*1.15,2.3,e*1.15),.045,GOLD,4)
        else:
            m.beam(p(-.05,1.4),p(-.16,1.92),.27,body,n,.17)
            m.beam(p(-.2,1.98),p(.24,1.8),.18,body,n,.1)
            m.beam(p(-.02,2.03),p(.4,2.5),.055,GOLD,5,.01)
            m.beam(p(-.24,2.05),p(-.28,2.32),.06,body,4,.01)
            if m.detail:limb((-.22,1.38,.24),(.12,1.62,.24),r=.045,paint=GOLD)


def segment(w,s,z,width,rise,out,back):
    """Curved head over the balcony door."""
    m=w.model
    n=8 if m.detail else 4
    pts=[(s+width*(j/n-.5),z+rise*(1-(2*j/n-1)**2)) for j in range(n+1)]
    for a,b in zip(pts,pts[1:]):
        m.quad(w.pt(a[0],z,out),w.pt(b[0],z,out),w.pt(*b,out),w.pt(*a,out),CREAM)
        m.quad(w.pt(*a,out),w.pt(*b,out),w.pt(*b,back),w.pt(*a,back),TRIM)
    if m.detail:m.rail([w.pt(*p,out) for p in pts],.055,TRIM,4)


def balcony(w):
    m=w.model
    s=w.length/2
    w.box(s,5.5,3.95,1.72,.3,TRIM,.86)
    for d in (-1,1):
        w.box(s+d*1.35,4.98,.3,1.0,.52,TRIM,.5)
        w.box(s+d*1.35,4.7,.26,.5,.28,TRIM,.25)
    w.panel(s,5.8,2.3,3.2,TRIM,.08)
    w.panel(s,5.86,1.3,3.02,GLASS,.14)
    if m.detail:
        for d in (-.33,0,.33):w.panel(s+d,5.86,.05,3.02,TRIM,.18)
        for z in (6.6,7.3,8.0):w.panel(s,z,1.3,.05,TRIM,.18)
    for d in (-1,1):pillar(m,*w.xy(s+d*.98,.24),5.8,3.2,.155)
    w.box(s,9.0,2.6,.5,.36,TRIM,.25)
    segment(w,s,9.36,2.8,.5,.56,0)
    # Turned rail on three sides with small corner urns.
    front=1.6
    for a,b in (((s-1.85,.05),(s-1.85,front)),((s-1.85,front),(s+1.85,front)),((s+1.85,front),(s+1.85,.05))):
        for z in (5.86,6.53):m.beam(w.pt(a[0],z,a[1]),w.pt(b[0],z,b[1]),.07,TRIM,4)
        if m.detail:
            n=14 if a[1]==b[1] else 5
            for i in range(n):
                t=(i+.5)/n
                w.box(a[0]+(b[0]-a[0])*t,5.86,.1,.1,.67,TRIM,a[1]+(b[1]-a[1])*t)
    for d in (-1,1):
        w.box(s+d*1.85,5.8,.24,.24,.85,TRIM,front)
        m.lathe(*w.xy(s+d*1.85,front),[(.06,6.65),(.13,6.8),(.05,6.93),(0,7.08)],TRIM,6)


def banner(w):
    """The flag hangs from a pole set below the attic window."""
    m=w.model
    s=w.length/2
    a,b=(0,10.42,.1),(-.35,11.05,2.25)
    def at(t,drop):
        q=[u+(v-u)*t for u,v in zip(a,b)]
        return w.pt(s+q[0]+.09*sin(5*t+2.2*drop),q[1]-drop,q[2])
    m.beam(w.pt(s+a[0],a[1],a[2]),w.pt(s+b[0],b[1],b[2]),.045,"f3e6cf",5)
    n=13
    for i in range(n):
        lo,hi=.96-.55*i/n,.96-.55*(i+1)/n
        color="d14f48" if i%2==0 else "fff9ea"
        for d0,d1 in ((.05,.9),(.9,2.1)):
            m.quad(at(lo,d1),at(hi,d1),at(hi,d0),at(lo,d0),"395480" if i<7 and d0<.5 else color)


def east(w):
    m=w.model
    s=w.length/2
    balcony(w)
    crest(w)
    w.clock(s,14.42,.98,.15,washed("2d4659"),"edb85d")
    # White foliage follows the rakes and gathers below the dial.
    for d in (-1,1):
        m.rail([w.pt(s+d*3.65,14.52,.1),w.pt(s+d*2.75,14.68,.1),w.pt(s+d*2.1,15.0,.1),w.pt(s+d*1.2,15.2,.1)],.09,TRIM,4)
        m.rail([w.pt(s+d*1.22*cos(t),14.42+1.22*sin(t),.1) for t in (-.42,-.8,-1.2)],.1,TRIM,4)
        if m.detail:
            for u,z,r in ((3.2,14.75,.14),(2.45,15.02,.17),(1.65,15.25,.15)):
                volute(w,s+d*u,z-.1,d,r,TRIM,.05,.1)
    if m.detail:banner(w)
    m.light(*w.xy(s,3.44),7.9,8.2,"e3a558")
    m.light(*w.xy(s,1.88),13.8,6.4,"f5b963")


def west(w):
    m=w.model
    s=w.length/2
    # A plain oval stands in for the carved state arms.
    n=16 if m.detail else 8
    def oval(a,b,out,paint):
        for j in range(n):
            t,u=tau*j/n,tau*(j+1)/n
            m.tri(w.pt(s,14.35,out),w.pt(s+a*cos(t),14.35+b*sin(t),out),w.pt(s+a*cos(u),14.35+b*sin(u),out),paint)
    oval(.82,1.06,.06,"37474a")
    oval(.5,.72,.11,"7c9096")
    for d in (-1,1):
        for v in (.62,.1,-.42):
            m.tri(w.pt(s+d*.6,14.35+v-.24,.08),w.pt(s+d*1.28,14.45+v,.08),w.pt(s+d*.6,14.35+v+.24,.08),"37474a")
        volute(w,s+d*4.62,SHOULDER+.55,d,.46,GOLD,.11,-.32)
        stem=((4.62,1.01),(4.42,1.04),(4.24,1.25),(4.2,1.55),(4.27,1.8),(4.45,1.86),(4.5,1.7))
        for (u,z),(v,t) in zip(stem,stem[1:]):
            m.beam(w.pt(s+d*u,SHOULDER+z,-.32),w.pt(s+d*v,SHOULDER+t,-.32),.12,GOLD,5 if m.detail else 3)
    # Gilded eagle on the chimney, looking down Washington Street.
    top=17.03
    q=lambda u,v,e=0:w.pt(s+u,top+v,e-.46)
    m.ellipsoid(*q(0,.24),.24,.24,.24,GOLD,8 if m.detail else 5,4 if m.detail else 3)
    m.beam(q(0,.42),q(0,.98,.12),.17,GOLD,6,.2)
    m.beam(q(0,.98,.12),q(0,1.2,.3),.15,GOLD,6,.07)
    for d in (-1,1):
        root,knee,tip=(d*.12,.95),(d*.85,1.42),(d*1.5,.72)
        low=(d*.95,.62)
        m.tri(q(*root),q(*knee,-.12),q(*low,-.1),GOLD)
        m.tri(q(*knee,-.12),q(*tip,-.05),q(*low,-.1),GOLD)
        m.tri(q(*root),q(*low,-.1),q(d*.12,.5),GOLD)


def build(m):
    walls=rectangle(0,0,L,D)
    m.prism(walls,-2.1,9.9,BRICK,cap=False)
    hip(m,0,0,EAVE,L-1.44,2*REACH,RIDGE-EAVE,CAP,L-1.44)
    for i,w in enumerate(m.walls(walls)):
        s=w.length/2
        side=i%2==0
        w.box(s,-2.0,w.length+.2,.2,2.95,STONE)
        w.box(s,.95,w.length+.32,.32,.17,ROW)
        w.box(s,5.36,w.length+.24,.24,.2,ROW)
        if side:
            # The timber eaves cornice stops at the brick ends.
            w.box(s,9.62,L-.1,.44,.26,TRIM,.12)
            w.box(s,9.88,L-.1,.72,.22,CREAM,.02)
            m.quad(w.pt(.72,9.9,.37),w.pt(L-.72,9.9,.37),w.pt(L-.72,EAVE+.005,.375),w.pt(.72,EAVE+.005,.375),TRIM)
            if m.detail:
                for j in range(46):w.box(.55+j*(L-1.1)/45,9.72,.2,.16,.16,CREAM,.41-.04)
            for x in DORMERS:dormer(w,s+(x if i==0 else -x))
        else:
            w.box(s,9.84,w.length+.2,.2,.2,ROW)
            gable_end(w,16.7 if i==1 else 17.03)
        n=11 if side else 3
        step=(w.length-.52)/n
        for j in range(n):
            a=.26+(j+.5)*step
            x=(a-s if i==0 else s-a) if side else (17 if i==1 else -17)
            if not (i==1 and j==1):
                opening(w,a,6.3,1.35,2.86,LIT if j in UPPER[i] else GLASS)
            if j==n//2 and i!=1:
                porch(w,a,1.02,.72 if i==3 else 0,PATINA if i==2 else CAP)
            else:
                opening(w,a,2.2,1.32,2.45,LIT if j in LOWER[i] else GLASS)
            z=ground(x)+.22
            h=min(.62,.8-z)
            if i!=3 and h>.3 and not (side and j==n//2):
                w.panel(a,z-.09,1.36,h+.18,TRIM,.13)
                w.panel(a,z,1.14,h,GLASS,.17)
                if m.detail:w.panel(a,z,.06,h,TRIM,.2)
        if side:
            if i==2 and m.detail:
                for x in (4.576,-4.576):w.box(s-x,ground(x),.13,.13,9.65-ground(x),"596468",.12)
            continue
        opening(w,s,10.55,1.26,2.42,GLASS)
        for d in (-1,1):oculus(w,s+d*3.42,11.2)
        (east if i==1 else west)(w)
    tower(m)
