"""The Massachusetts State House: Bulfinch front, Brigham annex and marble wings.

Z is measured from the map ground at PLACE (about 26.5 m NAVD88). C is the
north-south centreline shared by the portico, the dome and the annex.
"""
from math import tau, pi, cos, sin
from art import brass, brick, shingle, circle, rectangle, glass, metal, warm, lit, glow
from details import hip, flag, statue, lamp, shrub

C=2.6
PLACE=dict(name="Massachusetts State House",group="civic",order=2,
           at=[-71.06383297,42.35858931],angle=11.4,view=[2,-40,16,17.73,57,13],
           replace=[[2,6,138,156]],clear=[[7,-70,97,62]],detail=100)

RED=brick("c4694f")
BUFF=brick("ecc98a")
TRIM="fff1d6"
WHITE="fff8ea"
MARBLE="f6f0e4"
BASE="c6c0b5"
PAVE="e3ddd0"
LAWN="94c472"
BED="6f9f57"
PANE=glass("4c5b69")
SLATE=shingle("717986")
LEAD="b9b8b0"
MEMBRANE="e6e3db"
COPPER="93b1a4"
SKY=glass("6f9ea4")
GOLD=brass("f7ba42")
RIM=metal("ffe181")
FLAME=glow("ffde9f")
IRON="495963"


def mirror(ring):
    return [(2*C-x,y) for x,y in ring[::-1]]


def grow(ring,d):
    """Offset a counterclockwise ring whose sides follow the two axes."""
    out=[]
    for a,b,c in zip(ring[-1:]+ring[:-1],ring,ring[1:]+ring[:1]):
        x,y=b
        for p,q in ((a,b),(b,c)):
            dx,dy=q[0]-p[0],q[1]-p[1]
            if abs(dx)>abs(dy): y-=d if dx>0 else -d
            else: x+=d if dy>0 else -d
        out.append((x,y))
    return out


def band(m,ring,z,h,out,paint):
    m.prism(grow(ring,out),z,z+h,paint,bottom=m.detail)


def room(i,j,k=0):
    """The same scattered rooms stay occupied at both levels of detail."""
    seed=(i*73856093)^(j*19349663)^((k+3)*83492791)
    return warm("5a5a55") if (seed^(seed>>7)^(seed>>13))%9<2 else PANE


def rows(w,s,wide,levels):
    """Far away, pairs of dark panes in a bay merge and lit rooms stay put."""
    if w.model.detail:
        for z,h,paint,arched,sill in levels:
            opening(w,s,z,wide,h,paint,arched,sill=sill)
        return
    i=0
    while i<len(levels):
        z,h,paint=levels[i][:3]
        if paint==PANE and i+1<len(levels) and levels[i+1][2]==PANE:
            h=levels[i+1][0]+levels[i+1][1]-z
            i+=1
        w.panel(s,z,wide,h,paint,.06)
        i+=1


def opening(w,s,z,wide,h,paint,arched=False,trim=WHITE,sill=True):
    if not w.model.detail:
        w.panel(s,z,wide,h*(.94 if arched else 1),paint,.06)
        return
    if arched:
        w.arch(s,z-.12,wide+.5,h+.37,trim,.05,6)
        w.arch(s,z,wide,h,paint,.1,6)
    else:
        w.panel(s,z-.12,wide+.42,h+.36,trim,.05)
        w.panel(s,z,wide,h,paint,.1)
    w.panel(s,z+h*.5,wide,.11,trim,.13)
    if sill:
        w.panel(s,z,.09,h*(.8 if arched else 1),trim,.13)


def balustrade(m,a,b,z,h=1.0,step=3.2):
    """Solid plinth, posts and coping. The gaps read as turned balusters."""
    w=m.wall(a,b)
    if not m.detail:
        w.panel(w.length/2,z,w.length,h,"eee7d9",0)
        w.panel(w.length/2,z,-w.length,h,"eee7d9",-.3)
        return
    w.box(w.length/2,z+h*.8,w.length,.36,h*.2,WHITE)
    w.box(w.length/2,z,w.length,.3,h*.2,WHITE)
    n=max(1,round(w.length/step))
    for i in range(n+1):
        w.box(min(max(.3,i*w.length/n),w.length-.3),z,.6,.42,h,WHITE)
    w.panel(w.length/2,z+h*.2,w.length,h*.6,"cfc6b5",-.05)


def dome(m):
    x,y=C+.1,-48.6
    n=32 if m.detail else 16
    m.column(x,y,28,8.0,3.9,WHITE,n)
    m.column(x,y,31.75,8.3,.4,TRIM,n)
    m.column(x,y,32.12,8.12,.24,FLAME,n)
    m.column(x,y,32.34,7.98,.35,RIM,n)
    m.dome(x,y,32.65,7.86,8.45,GOLD,n,9 if m.detail else 5)
    # A railed gallery carries the lantern, crowned by the gilded pine cone.
    m.lathe(x,y,[(2.95,39.9),(2.95,40.75),(3.12,40.8),(3.12,41.05),(2.2,41.06)],WHITE,20 if m.detail else 12)
    if m.detail:
        for i in range(20):
            a=tau*i/20
            m.column(x+2.95*cos(a),y+2.95*sin(a),41.05,.09,.72,WHITE,4,cap=False)
        m.edge(circle(x,y,2.95,20),41.8,.1,WHITE,4)
    m.column(x,y,41.05,1.6,4.0,WHITE,8,phase=pi/8)
    for i in range(8):
        a=tau*i/8
        if m.detail:
            m.column(x+1.95*cos(a+pi/8),y+1.95*sin(a+pi/8),41.05,.21,3.85,WHITE,6,.17)
        if i%2==0:
            w=m.wall((x+1.5*cos(a)+sin(a)*.6,y+1.5*sin(a)-cos(a)*.6),(x+1.5*cos(a)-sin(a)*.6,y+1.5*sin(a)+cos(a)*.6))
            w.arch(.6,41.75,.78,2.6,lit("ffd79a"),.04,6)
    m.lathe(x,y,[(1.9,44.9),(2.35,45.15),(2.35,45.45),(1.75,45.5)],TRIM,16 if m.detail else 8)
    m.dome(x,y,45.45,1.5,1.25,GOLD,12,3)
    m.lathe(x,y,[(.5,46.6),(.62,47.0),(.3,47.2),(.68,47.9),(.55,48.6),(.15,49.2),(0,49.45)] if m.detail else [(.4,46.6),(.7,47.9),(0,49.45)],GOLD,10 if m.detail else 6)


def front(m):
    """The 1798 brick block, its arcade, the 12-column portico and attic."""
    y0,y1=-57.0,-39.0
    ring=rectangle(C,(y0+y1)/2,51.6,y1-y0)
    m.prism(ring,0,6.9,BASE,cap=False)
    m.prism(ring,6.9,19.5,RED,cap=False)
    band(m,ring,12.5,.3,.1,TRIM)
    band(m,ring,19.5,1.4,.12,WHITE)
    band(m,ring,20.9,.5,.65,WHITE)
    for a,b in ((-23.2,-11.4),(16.6,28.4)):
        balustrade(m,(a,y0),(b,y0),21.4)
    balustrade(m,(-23.2,-40.4),(-23.2,y0),21.4)
    balustrade(m,(28.4,y0),(28.4,-40.4),21.4)
    hip(m,C,-48,21.6,50.4,17,4.7,LEAD,20)
    south,east,_,west=m.walls(ring)
    for k,w in enumerate((south,east,west)):
        spots=[2.8,6.4,9.8,41.8,45.2,48.8] if k==0 else [2+3.5*i for i in range(5)]
        for i,s in enumerate(spots):
            if m.detail:
                w.panel(s,4.6,1.7,1.25,PANE,.05)
            opening(w,s,8.0,1.7,3.35,room(i,0,k))
            if m.detail and k==0 and i in (1,4):
                for u in (-1.45,1.45):
                    w.panel(s+u,13.4,.42,4,WHITE,.08)
            opening(w,s,13.75,1.7,4.05,room(i,1,k),True)
    # Seven open arches below the gallery. Piers stand clear of the rear wall.
    x0,x1,f,back=C-14,C+14,-61.3,-57
    m.box(C,(f+back)/2,0,28,back-f,7,BASE,top=PAVE)
    arches=[(0,1.2),(3.2,1.2),(6.6,1.2),(11,1.2)]
    arches=sorted((s*u,r) for u,r in arches for s in ((1,-1) if u else (1,)))
    w=m.wall((x0,f),(x1,f))
    n=8 if m.detail else 2
    spring,top=10.55,12.9
    left=0
    for u,r in arches:
        s=u+14
        w.panel((left+s-r)/2,7,s-r-left,top-7,RED,0)
        for j in range(n):
            p,q=[(s-r*cos(pi*k/n),spring+r*sin(pi*k/n)) for k in (j,j+1)]
            m.quad(w.pt(p[0],p[1]),w.pt(q[0],q[1]),w.pt(q[0],top),w.pt(p[0],top),RED)
            if m.detail:
                m.quad(w.pt(p[0],p[1]),w.pt(p[0],p[1],-1.1),w.pt(q[0],q[1],-1.1),w.pt(q[0],q[1]),"a9563f")
        for e in ((-1,1) if m.detail else ()):
            a,b=(0,-1.1) if e<0 else (-1.1,0)
            m.quad(w.pt(s+e*r,7,a),w.pt(s+e*r,7,b),w.pt(s+e*r,spring,b),w.pt(s+e*r,spring,a),"a9563f")
        left=s+r
        if m.detail:
            w.box(s,11.72,.34,.16,.62,TRIM)
    w.panel((left+28)/2,7,28-left,top-7,RED,0)
    for a,b in (((x1,f),(x1,back)),((x0,back),(x0,f))):
        m.wall(a,b).panel(abs(f-back)/2,7,back-f,top-7,RED,0)
    hall=m.wall((x0,back),(x1,back))
    for i,(u,r) in enumerate(arches):
        opening(hall,u+14,7.1,1.6,3.9,warm("5b4d40") if i in (0,3,4) else PANE,True)
        if m.detail and i not in (0,6):
            for e in (-1,1):
                w.panel(u+14+e*1.7,10.4,.9,.16,TRIM,.05) if abs(u)<7 else None
    if m.detail:
        for u in (-13.2,-8.85,8.85,13.2):
            m.beam(w.pt(u+14,11.6,0),w.pt(u+14,11.6,.1),.36,WHITE,8)
            w.panel(u+14,11.42,.36,.36,WHITE,.11)
    m.box(C,(f+back)/2-.1,top,28.5,back-f+.4,.5,TRIM)
    # Paired outer columns and four single ones across the middle.
    for u in (1.65,4.95,8.3,9.42,12.62,13.6):
        for x in (C-u,C+u):
            m.column(x,f+.55,13.4,.46,5.75,WHITE,9 if m.detail else 5,.39,cap=False)
            m.column(x,f+.55,19.1,.4,.95,TRIM,8 if m.detail else 4,.68,cap=False,phase=pi/8)
            if m.detail:
                m.box(x,f+.55,13.38,1.08,1.08,.3,WHITE)
    for i,u in enumerate((-10.5,-6.5,-3.2,0,3.2,6.5,10.5)):
        opening(hall,u+14,13.6 if abs(u)>9 else 14.1,1.65,3.6 if abs(u)>9 else 3.2,
                warm("5b564c") if i in (1,3,4) else PANE,trim=TRIM)
        if m.detail and abs(u)>4:
            hall.panel(u+14,18.6,1.65,1,PANE,.06)
    m.box(C,(f+back)/2-.1,20.05,28.1,back-f+.2,1.35,WHITE)
    m.box(C,(f+back)/2-.2,21.4,29.3,back-f+1.2,.5,WHITE)
    balustrade(m,(x0-.1,f-.2),(x1+.1,f-.2),21.9,1.05)
    for a,b in (((x1+.1,f-.2),(x1+.1,back)),((x0-.1,back),(x0-.1,f-.2))):
        balustrade(m,a,b,21.9,1.05)
    if m.detail:
        for i in range(36):
            m.box(C+(i-17.5)*.81,f-.68,21.12,.3,.3,.28,TRIM)
        w=m.wall((x0+.6,f+.2),(x1-.6,f+.2))
        for z in (13.6,14.35):
            w.panel(13.4,z,26.8,.1,IRON,0)
    # Brick attic under a copper gable, with the pediment facing the Common.
    a0,a1,s,n=C-9.6,C+9.6,-57.5,-38.4
    m.prism(rectangle(C,(s+n)/2,19.2,n-s),21.5,26.6,RED,cap=False)
    band(m,rectangle(C,(s+n)/2,19.2,n-s),26.6,1.1,.15,WHITE)
    band(m,rectangle(C,(s+n)/2,19.2,n-s),27.7,.35,.75,WHITE)
    for y,o in ((s,-1),(n,1)):
        p=[(a0,y,28),(a1,y,28),(C,y,31.35)]
        m.tri(*(p if o<0 else (p[1],p[0],p[2])),RED)
    m.quad((a1+.7,s-.6,27.95),(a1+.7,n+.4,27.95),(C,n+.4,31.6),(C,s-.6,31.6),COPPER)
    m.quad((a0-.7,n+.4,27.95),(a0-.7,s-.6,27.95),(C,s-.6,31.6),(C,n+.4,31.6),COPPER)
    m.rail([(a0-.6,s-.3,28.12),(C,s-.3,31.4),(a1+.6,s-.3,28.12)],.3,WHITE,5 if m.detail else 3)
    w=m.wall((a0,s),(a1,s))
    for i in range(5):
        u=9.6+(i-2)*3.45
        w.panel(u,23.9,1.75,1.95,TRIM,.05)
        w.panel(u,24.15,1.2,1.4,PANE,.1)
    for i in range(6 if m.detail else 0):
        w.box(9.6+(i-2.5)*3.6,22.9,.62,.3,3.7,WHITE)


WEST=[(-66,-68.6),(-50.7,-68.6),(-50.7,-40.3),(-23,-40.3),(-23,-25.4),(-50.7,-25.4),(-50.7,-18.8),(-66,-18.8)]


def wing(m,side):
    ring=WEST if side<0 else mirror(WEST)
    def X(x): return x if side<0 else 2*C-x
    m.prism(ring,0,7.6,BASE,cap=False)
    m.prism(ring,7.6,20.5,MARBLE,cap=False)
    if m.detail:
        band(m,ring,7.4,.45,.2,WHITE)
        band(m,ring,19.6,.3,.12,WHITE)
    band(m,ring,20.4,.75,.75,WHITE)
    # The low attic steps back behind the parapet and has its own small lights.
    arm=rectangle(X(-58.4),-43.8,11.3,45.4)
    link=rectangle(X(-38),-32.8,31,10.6)
    for r in (arm,link):
        m.prism(r,21,24.7,MARBLE,cap=False)
    hip(m,X(-58.4),-43.8,24.6,12.1,46.2,1.9,LEAD)
    hip(m,X(-38),-32.8,24.6,40,11.4,1.86,LEAD,40)
    for k,w in enumerate(m.walls(ring)):
        balustrade(m,w.xy(.1),w.xy(w.length-.1),21.1,.85,4.6)
        x,y=w.xy(w.length/2)
        end=abs(w.cs)>.9 and w.length<17 and y<-60
        inner=(abs(x-C)<60 and abs(w.sn)>.9) or (w.length>20 and y<-38 and abs(w.cs)>.9)
        n=3 if end else max(2,round(w.length/3.5))
        edge=2.6 if end else .8
        for i in range(n):
            s=edge+(w.length-2*edge)*(i+.5)/n
            rows(w,s,1.65,[(z,h,room(i+k*3,j,side+2),False,False)
                 for j,(z,h) in enumerate(((.7,2.0),(4.5,2.35),(8.9,2.75),(13.0,2.75),(16.9,2.0)))
                 if j or (m.detail and not inner)])
        if end:
            for i in range(4):
                s=edge+(w.length-2*edge)*i/3
                x,y=w.xy(s,.35)
                m.column(x,y,7.85,.5,11.3,WHITE,8 if m.detail else 5,.43)
                w.box(s,19.1,1.25,1.0,.5,WHITE,.35)
    if m.detail:
        for r in (arm,link):
            for w in m.walls(r):
                n=round(w.length/3.5)
                for i in range(n):
                    if w.length>12:
                        w.panel(w.length*(i+.5)/n,22.9,1.5,1.15,PANE)


ANNEX=[(-23.4,-38),(28.2,-38),(28.2,-2.6),(31,-2.6),(31,27),(28.6,27),(28.6,60),(29.9,60),(29.9,78.2),
       (17.5,78.2),(17.5,83.6),(-12.4,83.6),(-12.4,78.2),(-24.5,78.2),(-24.5,43.3),(-23.4,43.3)]


def buff_wall(m,w,k):
    """Marble floor, two arched storeys in buff brick, and paired pilasters."""
    n=max(1,round(w.length/4.1))
    step=w.length/n
    for i in range(n):
        s=(i+.5)*step
        x,y=w.xy(s)
        if x<-21 and -3<y<28 or w.length<3 or (y<-24 and abs(w.sn)>.9):
            continue
        if y>42:
            opening(w,s,-2.2,1.7,2.0,PANE,sill=False)
        rows(w,s,1.8,[(2.6,3.5,room(i,0,k),False,False),(8.7,3.5,room(i,1,k),True,True),
                      (14.3,5.1,room(i,2,k),True,True)])
    if m.detail and w.length>3 and not (w.a[0]<-21 and w.a[1]<0):
        for i in range(n+1):
            s=min(max(.45,i*step),w.length-.45)
            y=w.xy(s)[1]
            if y>-24 and not (w.a[0]<-21 and y<28):
                w.box(s,8.1,.75,.36,12.4,WHITE)


def patch(m,a,b,c,d,paint=SKY,bars=3):
    """Glazing laid just above a sloping roof, with pale bars."""
    up=lambda p,h:(p[0],p[1],p[2]+h)
    m.quad(*[up(p,.16) for p in (a,b,c,d)],paint)
    if m.detail:
        for i in range(bars+1):
            t=i/bars
            p,q=[tuple(u+(v-u)*t for u,v in zip(*e)) for e in ((a,b),(d,c))]
            m.beam(up(p,.24),up(q,.24),.09,"d5e2da",3)


def annex(m):
    m.prism(ANNEX,0,7.6,MARBLE,cap=False)
    m.prism(ANNEX,7.6,20.9,BUFF,cap=False)
    if m.detail:
        band(m,ANNEX,7.4,.5,.2,WHITE)
    band(m,ANNEX,20.6,1.1,.2,WHITE)
    band(m,ANNEX,21.7,.45,.85,WHITE)
    m.prism(ANNEX,22.1,23.0,WHITE)
    for k,w in enumerate(m.walls(ANNEX)):
        buff_wall(m,w,k)
    # The half-round Memorial Hall projects towards Mount Vernon Street.
    x,y=-20.5,12.5
    n=28 if m.detail else 12
    for z,h,r,p in ((0,7.6,14.4,MARBLE),(7.4,.5,14.6,WHITE),(7.9,12.8,14.4,BUFF),(20.6,1.1,14.6,WHITE),(21.7,.45,15.2,WHITE),(22.1,.9,14.4,WHITE)):
        m.column(x,y,z,r,h,p,n)
    m.column(x,y,22.9,13,1.6,WHITE,n,cap=False)
    m.lathe(x,y,[(13.1,24.4),(6.6,28.75)],SLATE,n)
    m.cap(circle(x,y,6.6,n),28.75,MEMBRANE)
    m.box(-15.3,12.3,27.4,8.4,9.8,1.4,MEMBRANE)
    hip(m,-22.4,12.1,28.8,6.8,9,2.65,SLATE)
    for i in range(7):
        a=pi+(i-3)*.4
        c,s=cos(a),sin(a)
        w=m.wall((x+14.33*c+2*s,y+14.33*s-2*c),(x+14.33*c-2*s,y+14.33*s+2*c))
        opening(w,2,2.6,1.7,3.4,room(i,0,4),sill=False)
        opening(w,2,8.8,1.9,8.6,room(i,2,4),True)
        if m.detail:
            for t in (a-.2,a+.2)[:2 if i==6 else 1]:
                m.box(x+14.5*cos(t),y+14.5*sin(t),8,.5,1.1,12.6,WHITE,t)
    # Four slate slopes rise to one level ridge around the roof terrace.
    L,R,e,hi,lo=-11.3,16.3,24.5,28.7,27.1
    w0,e0=-20.4,26.8
    m.prism([(w0,-38),(e0,-38),(e0,75.2),(16.4,75.2),(16.4,82.9),(-11.2,82.9),(-11.2,75.2),(w0,75.2)],22.9,e,LEAD,cap=False)
    m.quad((w0,75.2,e),(w0,-38,e),(L,-38,hi),(L,66,hi),SLATE)
    m.quad((e0,-38,e),(e0,75.2,e),(R,66,hi),(R,-38,hi),SLATE)
    m.quad((-11.2,75.2,e),(w0,75.2,e),(L,66,hi),(C,66,hi),SLATE)
    m.quad((e0,75.2,e),(16.4,75.2,e),(C,66,hi),(R,66,hi),SLATE)
    m.quad((-11.2,82.9,e),(-11.2,75.2,e),(C,66,hi),(C,82.9,hi),SLATE)
    m.quad((16.4,75.2,e),(16.4,82.9,e),(C,82.9,hi),(C,66,hi),SLATE)
    m.tri((16.4,82.9,e),(-11.2,82.9,e),(C,82.9,hi),BUFF)
    if m.detail:
        m.rail([(16.6,83,e),(C,83,hi),(-11.4,83,e)],.22,WHITE,4)
    # A shallow cross gable over the Ashburton Park pavilion.
    m.prism([(e0,-1.6),(30.6,-1.6),(30.6,26),(e0,26)],22.9,e,LEAD,cap=False)
    m.tri((30.6,-1.6,e),(30.6,26,e),(R,12.2,hi),SLATE)
    m.tri((e0,-1.6,e),(30.6,-1.6,e),(R,12.2,hi),SLATE)
    m.tri((30.6,26,e),(e0,26,e),(R,12.2,hi),SLATE)
    # Pale terrace, barrel vault and the lift and fan houses beside it.
    t=[(-6.6,20.8,lo),(11.8,20.8,lo),(11.8,54.6,lo),(-6.6,54.6,lo)]
    o=[(L,9.6,hi),(R,9.6,hi),(R,66,hi),(L,66,hi)]
    m.quad(*t,MEMBRANE)
    for i in range(4):
        m.quad(o[i],o[(i+1)%4],t[(i+1)%4],t[i],MEMBRANE)
    k=8 if m.detail else 5
    arc=[(2.45-4.1*cos(pi*i/k),28.0+3.1*sin(pi*i/k)) for i in range(k+1)]
    for q in (-1.65,6.55):
        w=m.wall((q,54.4),(q,21)) if q<0 else m.wall((q,21),(q,54.4))
        w.panel(16.7,lo,33.4,.95,"a9b5ac",0)
    for (a,za),(b,zb) in zip(arc,arc[1:]):
        m.quad((a,54.4,za),(a,21,za),(b,21,zb),(b,54.4,zb),SKY)
    for y,o in ((21,1),(54.4,-1)):
        p=[(a,y,z) for a,z in arc]+[(-1.65,y,lo),(6.55,y,lo)]
        ends=[(p[-2],p[-1],p[k])]+[(p[-2],p[i+1],p[i]) for i in range(k)]
        for tri in ends:
            m.tri(*(tri if o>0 else tri[::-1]),glass("56716f"))
    if m.detail:
        for j in range(9):
            m.rail([(a,21+j*33.4/8,z+.05) for a,z in arc],.11,"dce6dd",3)
        for i in (2,4,6):
            m.beam((arc[i][0],21,arc[i][1]+.05),(arc[i][0],54.4,arc[i][1]+.05),.11,"dce6dd",3)
    for x,y,w,d,z,p in ((10.2,52.3,4.2,4.4,31.4,LEAD),(9.6,39.5,4.4,7.6,31.3,LEAD),(-4.5,40,3.4,6.2,31.1,LEAD),
                        (-8.4,26.2,5.6,10.7,31.6,LEAD),(-3.9,28.3,3.3,6.2,32,LEAD),(8.8,28.4,2.8,6.2,34,COPPER)):
        m.box(x,y,lo-.4,w,d,z-lo+.4,"8d7770",top=p,bottom=False)
    # Two light courts are open behind the dome, not a continuous roof.
    a,b,c,d,f=-6.5,11.4,-30.9,-1.6,21.7
    m.quad((L,9.6,hi),(a,d,26.5),(b,d,26.5),(R,9.6,hi),SLATE)
    m.quad((L,-34,hi),(a,c,26.6),(a,d,26.5),(L,9.6,hi),SLATE)
    m.quad((R,9.6,hi),(b,d,26.5),(b,c,26.6),(R,-34,hi),SLATE)
    m.quad((a,c,26.6),(L,-34,hi),(R,-34,hi),(b,c,26.6),SLATE)
    m.quad((L,-38,26.8),(R,-38,26.8),(R,-34,hi),(L,-34,hi),SLATE)
    m.cap([(a,c),(b,c),(b,d),(a,d)],23.3,LEAD)
    court=[(a,d),(b,d),(b,c),(a,c)]
    for p,q in zip(court,court[1:]+court[:1]):
        w=m.wall(p,q)
        w.panel(w.length/2,23.3,w.length,3.4,"d9d0bc",0)
        for i in range(round(w.length/3.6) if m.detail else 0):
            w.panel((i+.5)*w.length/round(w.length/3.6),24.1,1.4,1.5,PANE)
    hip(m,2.5,-10.8,23.35,15.2,15.6,1.9,SLATE)
    hip(m,2.5,-10.8,24.3,7.2,7.2,2.7,SKY)
    m.box(6.3,-25.5,23.3,6.6,7.4,3.5,"cfc9bd",top=LEAD,bottom=False)
    m.box(-.9,-25,23.3,3.3,5.6,3.8,"ded8cc",top=MEMBRANE,bottom=False)
    for y in (-27.2,-23.8) if m.detail else ():
        m.column(6.3,y,26.8,1.35,.35,"777d80",12)
    m.box(C,-36.4,23,10.3,4.6,5.2,"bdb6a9",top=LEAD,bottom=False)
    # Skylights set into the slopes, placed from the roof survey.
    W=lambda x:e+(x-w0)*(hi-e)/(L-w0)
    E=lambda x:e+(e0-x)*(hi-e)/(e0-R)
    for x0,x1,y0,y1 in ((-19.8,-15,68.8,74),(-19.8,-16.6,62,65),(-19.8,-16.6,56.5,59.3),(-16.4,-14,31,36.2)):
        if y1>70: y1=70.5
        patch(m,(x0,y1,W(x0)),(x0,y0,W(x0)),(x1,y0,W(x1)),(x1,y1,W(x1)))
    for x0,x1,y0,y1 in ((19.2,25.6,59.8,68.2),(19.2,25,53.5,57.4),(20,24.4,46,48.8),(18.7,22.4,32.2,38.3),(19.2,22.6,18.6,22.8),(18.6,21.6,-12.2,-9)):
        patch(m,(x0,y1,E(x0)),(x0,y0,E(x0)),(x1,y0,E(x1)),(x1,y1,E(x1)))
    P=lambda x:hi-(x-R)*(hi-e)/(30.6-R)
    patch(m,(22.4,12.2,P(22.4)),(22.4,6.4,P(22.4)),(28.4,6.4,P(28.4)),(28.4,12.2,P(28.4)),bars=5)
    N=lambda x:hi-abs(x-C)*(hi-e)/13.8
    for u in (-5.6,5.6):
        q=[(C+u,72,N(C+u)),(C,72,hi),(C,76.4,hi),(C+u,76.4,N(C+u))]
        patch(m,*(q if u<0 else q[::-1]))
    patch(m,(0,6.6,27.9),(5.3,6.6,27.9),(5.3,9.5,28.7),(0,9.5,28.7))


# Forecourt levels: local x, front edge y, then heights at the seven grade lines.
GRADES=(-57,-66,-74,-78.5,-81.5,-88)
WALK=((-41,-91,(3.5,3.4,2.7,1.8,1.3,.55,.4)),(-32,-91,(3.6,3.4,2.7,1.8,1.3,.55,.4)))
YARD=((-32,-101,(3.6,3.4,2.7,1.9,1.4,.7,.3)),
      (-22,-101,(3.9,3.7,3.3,3.0,1.9,1.4,.3)),(-14,-97.6,(4.0,3.9,3.5,3.2,1.9,1.5,.3)),(-7,-95.6,(4.0,3.9,3.6,3.3,1.9,1.5,.35)),
      (-2.2,-95,(4.0,3.9,3.5,3.2,1.9,1.5,.4)),(7.6,-95,(3.9,3.8,3.4,3.1,1.8,1.5,.4)),(13,-95.6,(3.8,3.7,3.4,3.0,1.8,1.5,.35)),
      (20,-97.6,(3.7,3.6,3.3,2.9,1.8,1.5,.3)),(28,-97.6,(3.5,3.2,2.8,2.2,1.6,1.3,.3)),(33,-94,(3.0,2.4,1.7,1.0,.6,.4,.25)))


def level(x,y):
    """Interpolate the lawn so planting and poles stand on its surface."""
    def along(c):
        ys=GRADES+(c[1],)
        for i in range(6):
            if y>=ys[i+1] or i==5:
                t=max(0,min(1,(ys[i]-y)/(ys[i]-ys[i+1])))
                return c[2][i]+(c[2][i+1]-c[2][i])*t
    for a,b in zip(YARD,YARD[1:]):
        if x<=b[0]:
            break
    t=max(0,min(1,(x-a[0])/(b[0]-a[0])))
    return along(a)*(1-t)+along(b)*t


def forecourt(m):
    for k,(a,b) in enumerate((WALK,*zip(YARD,YARD[1:]))):
        for i in range(6):
            pts=[]
            for c,j in ((a,i+1),(b,i+1),(b,i),(a,i)):
                y=(GRADES+(c[1],))[j]
                pts.append((c[0],y,c[2][j]))
            if a[0]==-2.2 and i>0:
                continue
            m.quad(*pts,PAVE if k==0 else LAWN)
        # Granite retaining wall and fence step around the brick plaza.
        p,q=(a[0],a[1]),(b[0],b[1])
        if a[0]==-2.2:
            continue
        m.quad((*p,0),(*q,0),(*q,b[2][6]),(*p,a[2][6]),BASE)
        w=m.wall(p,q)
        if k>0:
            m.quad(w.pt(0,0,.02),w.pt(w.length,0,.02),w.pt(w.length,.95,.02),w.pt(0,.95,.02),BASE)
            m.quad(w.pt(0,.95,.02),w.pt(w.length,.95,.02),w.pt(w.length,.95,-.5),w.pt(0,.95,-.5),TRIM)
            m.quad(w.pt(w.length,.2,-.5),w.pt(0,.2,-.5),w.pt(0,.95,-.5),w.pt(w.length,.95,-.5),BASE)
            if m.detail:
                m.beam(w.pt(0,1.95,-.2),w.pt(w.length,1.95,-.2),.05,IRON,3)
                for i in range(round(w.length/1.9)):
                    m.beam(w.pt(i*1.9,.95,-.2),w.pt(i*1.9,2.1,-.2),.035,IRON,3)
    for c,o in ((WALK[0],1),(YARD[0],1),(YARD[-1],-1)):
        for i in range(6):
            ys=GRADES+(c[1],)
            p,q=(c[0],ys[i]),(c[0],ys[i+1])
            v=[(*p,0),(*q,0),(*q,c[2][i+1]),(*p,c[2][i])]
            m.quad(*(v if o>0 else (v[1],v[0],v[3],v[2])),BASE)
    # West court is level with the front hall; the east walk falls to the street.
    m.box(-41.35,-53.1,0,18.7,25.8,3.62,BASE,top=PAVE,bottom=False)
    m.box(-27.5,-48.6,0,9,16.8,3.62,BASE,top=PAVE,bottom=False)
    m.box(-47.2,-53.5,3.5,5.6,21,.45,BASE,top=BED,bottom=False)
    m.box(-26.6,-50.7,3.5,4.6,12.6,.45,BASE,top=BED,bottom=False)
    rows=((-40.2,3.4),(-46,3.3),(-55,1.9),(-64,1.35),(-69.5,.3))
    for (ya,za),(yb,zb) in zip(rows,rows[1:]):
        for a,b,p in ((28.4,37.6,LAWN),(37.6,47.8,PAVE),(47.8,55.9,LAWN)):
            if a>28.5 or ya>-57:
                m.quad((a,yb,zb),(b,yb,zb),(b,ya,za),(a,ya,za),p)
        m.quad((37.6,ya,0),(37.6,yb,0),(37.6,yb,zb),(37.6,ya,za),BASE)
    m.quad((37.6,-69.5,0),(55.9,-69.5,0),(55.9,-69.5,.3),(37.6,-69.5,.3),BASE)
    m.quad((28.4,-64,0),(37.6,-64,0),(37.6,-64,1.35),(28.4,-64,1.35),BASE)
    # Three flights between broad landings, up to the arcade floor.
    x,half=C+.1,4.8
    line=[(-95.6,-.4)]
    for a,b,z0,z1,n in ((-95.6,-90.4,-.4,1.55,10),(-82.2,-78.6,1.55,3.3,9),(-72.4,-63.4,3.3,7,18)):
        k=n if m.detail else 1
        for i in range(k):
            y,q=a+(b-a)*i/k,a+(b-a)*(i+1)/k
            z=z0+(z1-z0)*(i+1)/k
            zz=z0+(z1-z0)*i/k
            m.quad((x-half,y,zz),(x+half,y,zz),(x+half,y,z),(x-half,y,z),BASE)
            m.quad((x-half,y,z),(x+half,y,z),(x+half,q,z),(x-half,q,z),PAVE)
        line+=[(a,z0),(b,z1)]
    line.append((-61.3,7))
    for (a,za),(b,zb) in zip(line[1:],line[2:]):
        if a!=b and za==zb:
            m.quad((x-half,a,za),(x+half,a,za),(x+half,b,zb),(x-half,b,zb),PAVE)
        for s in (-1,1):
            u,v=x+s*half,x+s*(half+.5)
            for p,o in ((u,-s),(v,s)):
                c=[(p,a,-.5),(p,b,-.5),(p,b,zb+.6),(p,a,za+.6)]
                m.quad(*(c if o>0 else (c[1],c[0],c[3],c[2])),BASE)
            c=[(min(u,v),a,za+.6),(max(u,v),a,za+.6),(max(u,v),b,zb+.6),(min(u,v),b,zb+.6)]
            m.quad(*c,TRIM)
            if m.detail and zb>za:
                for g in (half*.33,):
                    m.beam((x+s*g,a,za+.95),(x+s*g,b,zb+.95),.06,IRON,4)
                    for j in range(4):
                        t=j/3
                        m.beam((x+s*g,a+(b-a)*t,za+(zb-za)*t),(x+s*g,a+(b-a)*t,za+(zb-za)*t+.95),.045,IRON,3)
    for s in (-1,1):
        for g,w,h in ((5.6,1.9,3.5),(2.3,1.1,2.2)):
            m.box(x+s*g,-95.9,-.9,w,1.5,h+.9,BASE,bottom=False)
            m.box(x+s*g,-95.9,h,w+.35,1.85,.4,TRIM)
        X=x+s*11.3
        statue(m,X,-74.8,level(X,-74.8)-.1,.97) if m.detail else m.box(X,-74.8,3.3,1.6,1.6,5,"8b8f80")
        X=C+s*20
        flag(m,X,-86,level(X,-86)-.05,17.3,.94,s<0)
        # Clipped planting follows the two banks.
        for y,a,b in ((-83.4,6.4,20),(-90.6,8,17)):
            p,q=sorted((x+s*a,x+s*b))
            z=min(level(p,y-1.1),level(q,y-1.1))
            m.box((p+q)/2,y,z-.3,q-p,2.2,.95,BED,bottom=False)
        if m.detail:
            lamp(m,x+s*4.4,-71.6,3.4,3.7)
            lamp(m,x+s*7.6,-97.4,-.9,3.9)
    for i,(X,Y,h) in enumerate(((-29,-68,12),(-26,-75,10.5),(-31,-90,12.5),(-24.5,-94,11),(-18,-92,6),(-47,-48,7),(-47,-55,7.5),(-47,-61,7),
                    (-27,-61,8.5),(-27,-47,6.5),(31.5,-60,9),(31,-49,7),(52,-47,6.5),(52,-55,7.5),(52,-63,8),(30,-78,10),(31,-90,9))):
        if X>33: z=3.3+(Y+46)*.115
        elif X<-41 or Y>-62 and X<0: z=3.8
        elif Y>-64: z=2.2
        else: z=level(X,Y)
        m.tree(X,Y,z,h,"Pinus" if i==4 else "Quercus")


def grounds(m):
    """Low lawns that follow the street slope, west, east and in Ashburton Park."""
    with m.drape():
        for ring in ([(-74,-87),(-74,-117),(-71,-119),(-41.5,-112.5),(-41.5,-87)],
                     [(-73,-72),(-73,-84.5),(-51,-84.5),(-51,-72)],
                     [(50,-72),(50,-85),(60,-81.5),(71,-77),(71,-72)]):
            m.cap(ring,.09,LAWN)
        n=28 if m.detail else 8
        m.cap([(39.5,48.5),(66,48.5),(71,45),(71,38),(82,38),(86,74.5),(66,78.5),(39.5,78.5)],.09,LAWN,[circle(56.2,63.4,9.6,n)[::-1]])
        m.cap(circle(56.2,63.4,9.6,n),.09,"d3a08a")
        m.cap([(43.5,-1),(68,-1),(72,8),(72,20),(43.5,20)],.09,LAWN,[circle(55.7,7.4,8.2,n)[::-1]])
        k=5 if m.detail else 2
        for i in range(4):
            c,s=cos(i*pi/2),sin(i*pi/2)
            arc=[(9.9*cos(.2+j*1.17/k),9.9*sin(.2+j*1.17/k)) for j in range(k+1)]
            q=[(11.2 if i%2==0 else 13.6,1.9)]+[(11.2,13.6) if i%2==0 else (13.6,11.2)]+[(1.9,13.6 if i%2==0 else 11.2)]+arc[::-1]
            m.cap([(56.1+u*c-v*s,35.2+u*s+v*c) for u,v in q],.09,LAWN)


def eagle(m):
    # The Beacon Hill monument in Ashburton Park.
    for w,z,h,p in ((3.17,0,2.9,BASE),(2.61,2.89,.49,TRIM)):
        m.box(56.1,35.2,z,w,w,h,p)
    m.column(56.1,35.2,3.38,.95,9.4,TRIM,12,.78)
    m.box(56.1,35.2,12.78,2.0,2.0,.55,BASE)
    m.column(56.1,35.2,13.33,.365,1.9,metal("d8ad4e"),7,.1)


def build(m):
    wing(m,-1)
    wing(m,1)
    annex(m)
    front(m)
    dome(m)
    forecourt(m)
    grounds(m)
    for x in (-60,-41,45,65):
        m.light(x,-74 if abs(x)>50 else -52,10,24,"debb8e")
    for x in (-10,C,15):
        m.light(x,-66,11,17.9,"ffad69")
    if m.detail:
        eagle(m)
        with m.drape():
            for i in range(5):
                lamp(m,54.6,9+15*i)
