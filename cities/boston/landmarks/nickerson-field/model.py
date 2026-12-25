"""Nickerson Field. A sunken pitch and track below the old Braves Field pavilion.

Local +X runs along the stand toward Harry Agganis Way, +Y from the stand
across the field. Survey elevations are NAVD88 metres, converted by up().
"""
from math import atan2, cos, hypot, pi, sin
from art import along, circle, display, glass, leaf, lit, metal, rectangle, seats, turf, warm, washed

GREEN=turf("5f9f4e")
LIGHT=turf("6bab56")
APRON=turf("84b365")
TRACK="c4654d"
WHITE="fbf5e8"
PAINT=washed("fff8e8")
CONCRETE="c9c8c1"
SHADE="b8bab6"
STEP="c4c5c0"
BENCH="e9ecea"
CHAIR=seats("d6dcdc")
RED="c93a3c"
DARK="3a464e"
STEEL=metal("a9b4b9")


def up(z):
    # The playing surface was surveyed at 7.8 m. It sits .23 m above the origin.
    return z-7.57


F=up(7.8)


def bend(off):
    """Quarter of the track edge. A flat end joins a tight corner and the straight."""
    t=atan2(24,37)
    n=5
    return ([(11+(60.6+off)*cos(t*i/n),(60.6+off)*sin(t*i/n)) for i in range(n)]+
            [(48+(16.5+off)*cos(t+(pi/2-t)*i/n),24+(16.5+off)*sin(t+(pi/2-t)*i/n)) for i in range(n+1)])


def oval(off):
    q=bend(off)
    top=q+[(-x,y) for x,y in q[::-1]]
    return top+[(-x,-y) for x,y in top[1:-1]]


# The retaining wall encloses the sprint chute in the south-east corner.
RIM=[p for p in oval(6.65) if not (p[0]>47 and p[1]<-29)]
k=max(i for i,p in enumerate(RIM) if p[0]<0)
while RIM[k][1]>-47:
    k-=1
RIM[k+1:k+1]=[(-50.9,-47.15),(33.8,-47.15),(63,-47.15),(64.4,-44.2)]
RIM=[p for p in RIM if not (-50.8<p[0]<-47 and p[1]<-47)]

STAND=[(-50.9,-48.7),(-50.9,-90.3),(29.6,-90.3),(45.3,-70.4),(50.4,-63.8),(46.7,-58.7),(33.8,-48.7)]
WELLS=[(-17.05,-14.65),(7.3,9.7),(30.4,32.9)]
AISLES=[-41,-28.5,-15.85,-3.7,8.5,20.2,31.65]

PLACE=dict(name="Nickerson Field",group="sport",at=[-71.11924486,42.35345703],angle=27.96,
           order=60,view=[2,-20,4,17.6,56,164],detail=90,anchor=[0,0,6],
           replace=[STAND],clear=[RIM,STAND],
           cut=[[p for p in RIM if p[0]!=33.8],STAND,[-8.55,-48,84.7,2]])
# Terrain relative to the origin at each RIM vertex, from the packed USGS grid.
LAND=[-0.09, -0.36, -0.51, -0.64, -0.75, -0.83, -0.87, -0.88, -0.86, -0.82, -0.75, 0.06, 0.1, 0.13, 0.17, 0.33, 0.65, 1.12, 1.53, 1.88, 2.19, 2.43, 2.59, 2.68, 2.68, 2.61, 2.77, 2.87, 2.91, 2.89, 2.82, 2.79, 1.47, 1.98, 1.84, 0.83, 0.51, 0.2]


def lines(m):
    z=F+.12
    def box(x,y,w,d):m.cap(rectangle(x,y,w,d),z,PAINT)
    # Regulation 120 by 75 yard soccer lines.
    X,Y=54.86,34.29
    for s in (-1,1):
        box(0,s*Y,2*X+.16,.16)
        box(s*X,0,.16,2*Y-.16)
    box(0,0,.16,2*Y-.16)
    m.cap(circle(0,0,9.15,32 if m.detail else 16),z+.03,PAINT,[circle(0,0,8.97,32 if m.detail else 16)])
    for s in (-1,1):
        for d,w in ((16.46,40.23),(5.49,18.29)):
            box(s*(X-d),0,.16,w)
            for t in (-1,1):box(s*(X-d/2-.08),t*w/2,d-.32,.16)
        if m.detail:
            m.cap(circle(s*(X-10.97),0,.2,8),z,PAINT)
            for t in (-3.66,3.66):
                m.wire((s*X,t,F),(s*X,t,F+2.44),.06,PAINT)
                m.wire((s*X,t,F+2.44),(s*(X+2),t,F+.2),.035,PAINT)
            m.wire((s*X,-3.66,F+2.44),(s*X,3.66,F+2.44),.06,PAINT)
            for i in range(9):
                t=-3.66+i*.915
                m.wire((s*X,t,F+2.44),(s*(X+2),t,F+.2),.015,PAINT)


def ground(m):
    m.cap(RIM,F-.02,"cbc5b4")
    m.cap(rectangle(-8.55,-47.95,84.7,1.6),F-.02,"cbc5b4")
    m.cap(oval(5.4),F+.03,TRACK)
    m.cap([(46,-45.9),(61.7,-45.9),(61.7,-40.5),(46,-40.5)],F+.03,TRACK)
    m.cap(oval(0),F+.06,APRON)
    ring=oval(-.35)
    def strip(a,b,tint,z):
        poly=ring
        for x,s in ((a,1),(b,-1)):
            out=[]
            for p,q in zip(poly,poly[1:]+poly[:1]):
                u,v=(p[0]-x)*s,(q[0]-x)*s
                if u>=0:out.append(p)
                if u*v<0:out.append(along(p,q,u/(u-v)))
            poly=out
        m.cap(poly,z,tint)
    strip(-60,60,GREEN,F+.085)
    for i in range(0,12,2):
        strip(-60+i*10,-50+i*10,LIGHT,F+.1)
    lines(m)
    # Five lanes and the common finish.
    for i in range(6) if m.detail else (0,5):
        r=i*1.08
        m.cap(oval(r+.05),F+.06+.003*i+(.03 if i==0 else 0),WHITE,[oval(r-.05)])
    if m.detail:
        for i in range(6):
            m.cap(rectangle(54.8,-40.5-1.08*i,13.8,.09),F+.09,WHITE)
        for x in (46,60.2):
            m.cap(rectangle(x,-43.2,.16,5.3),F+.1,WHITE)
        # Four team benches surveyed along the far touchline.
        for x in (-21.8,-13.1,13.6,23.5):
            m.box(x,37,F+.1,5.2,.45,.42,BENCH)
            m.box(x,37.55,F+.1,5.2,.1,1.9,RED)
            m.box(x,37.1,F+2,5.4,1.2,.1,WHITE)


def retaining(m):
    """The coarse terrain rises toward the south-west. A wall closes the cut."""
    n=len(RIM)
    c=[(x*(1-.42/hypot(x,y)),y*(1-.42/hypot(x,y))) for x,y in RIM]
    for i in range(n):
        j=(i+1)%n
        a,b=RIM[i],RIM[j]
        if a[1]<-47 and b[1]<-47 and a[0]<33:
            continue
        p,q=max(LAND[i]+.3,F+.16),max(LAND[j]+.3,F+.16)
        ivy=a[0]<-55 and b[0]<-55 and min(p,q)>1.2
        m.quad((*b,-2),(*b,q),(*a,p),(*a,-2),CONCRETE)
        m.quad((*c[i],F-.04),(*c[i],p),(*c[j],q),(*c[j],F-.04),leaf("6c9550") if ivy else SHADE)
        m.quad((*a,p),(*b,q),(*c[j],q),(*c[i],p),CONCRETE)
    for x,h in ((-50.9,2.87),(33.8,1.54)):
        m.box(x,-47.9,-2,.4,1.7,h+2.3,CONCRETE)


def limit(y):
    """East edge of the seating at a given depth."""
    if y>-58.7:return 33.8+12.9*(-48.7-y)/10
    if y>-65.2:return 46.7-2.7*(-58.7-y)/6.5
    if y>-70.4:return 43.2
    return 45.3-15.7*(-70.4-y)/19.9


def pieces(lo,hi,holes):
    out=[]
    for a,b in sorted(holes):
        if a>=hi:break
        if a>lo:out.append((lo,a))
        lo=max(lo,b)
    if hi>lo:out.append((lo,hi))
    return out


def deck(m,y,depth,count,z,rise,lower):
    west=-50.5
    wells=[] if lower else WELLS
    if not m.detail:
        # Same rake and stair wells, drawn as sloping sheets.
        for r0,r1 in ((0,8),(8,count)) if not lower else ((0,count//2),(count//2,count)):
            y0,y1=y-r0*depth,y-r1*depth
            h0,h1=z+r0*rise+.2,z+r1*rise+.2
            holes=wells if r0==0 else []
            e0,e1=limit(y0-.01)-.35,limit(y1+.01)-.35
            parts=pieces(west,min(e0,e1),holes)
            for a,b in parts:
                last=(a,b)==parts[-1]
                m.quad((a,y0,h0),(a,y1,h1),(e1 if last else b,y1,h1),(e0 if last else b,y0,h0),"d3d7d5")
            for x in AISLES:
                if any(a<x<b for a,b in holes) or x>min(e0,e1):continue
                m.quad((x-.6,y0,h0+.06),(x-.6,y1,h1+.06),(x+.6,y1,h1+.06),(x+.6,y0,h0+.06),SHADE)
            if lower:
                m.quad((-27.9,y0,h0+.08),(-27.9,y1,h1+.08),(19.6,y1,h1+.08),(19.6,y0,h0+.08),"bcc5c7")
        return
    for i in range(count):
        front,back=y-i*depth,y-(i+1)*depth
        h=z+i*rise
        east=limit((front+back)/2)-.35
        holes=wells if i<8 else []
        for a,b in pieces(west,east,holes):
            m.quad((b,front,h-rise),(b,front,h),(a,front,h),(a,front,h-rise),STEP)
            m.quad((a,front,h),(b,front,h),(b,back,h),(a,back,h),SHADE)
        gaps=holes+[(x-.6,x+.6) for x in AISLES]
        for a,b in pieces(west+.4,east-.3,gaps):
            if b-a<.8:continue
            mid=(a+b)/2
            chairs=lower and -28<mid<20
            red=not lower and 7<=i<=11 and -15.5<mid<-4
            f,k=front-.34,back+.16
            if chairs:
                m.quad((b,k,h+.1),(a,k,h+.1),(a,k,h+.62),(b,k,h+.62),CHAIR)
                m.quad((b,f,h+.42),(a,f,h+.42),(a,k,h+.42),(b,k,h+.42),CHAIR)
            else:
                tint=RED if red else BENCH
                m.quad((a,k,h+.43),(a,f,h+.43),(b,f,h+.43),(b,k,h+.43),tint)
                m.quad((a,f,h+.31),(b,f,h+.31),(b,f,h+.43),(a,f,h+.43),tint)


def rakewall(m,x,side):
    """The western side wall steps up with both seating decks."""
    path=[(-48.7,9.2),(-65.2,13.6),(-68.3,13.7),(-90.3,21.5)]
    for (a,p),(b,q) in zip(path,path[1:]):
        p,q=up(p),up(q)
        m.quad((x,a,p),(x,b,q),(x,b,-3),(x,a,-3),CONCRETE)
        m.quad((x+side,a,-3),(x+side,b,-3),(x+side,b,q),(x+side,a,p),CONCRETE)
        m.quad((x,b,q),(x,a,p),(x+side,a,p),(x+side,b,q),WHITE)


def stand(m):
    m.box(-8.55,-48.78,F-.05,84.7,.24,1.38,RED,top=WHITE)
    deck(m,-48.9,.815,20,up(8.35),.222,True)
    deck(m,-68.3,.8,27,up(13.02),.279,False)
    walk=up(12.72)
    m.quad((-50.5,-68.3,walk),(43.2,-68.3,walk),(44,-65.2,walk),(-50.5,-65.2,walk),"d3d0c5")
    # Stair wells break through the first eight rows.
    for a,b in WELLS:
        back=-74.7
        m.quad((a,back,walk),(b,back,walk),(b,-68.3,walk),(a,-68.3,walk),"7a8285")
        m.quad((a,-68.3,walk),(a,-68.3,up(13.1)),(a,back,up(15.5)),(a,back,walk),CONCRETE)
        m.quad((b,-68.3,walk),(b,back,walk),(b,back,up(15.5)),(b,-68.3,up(13.1)),CONCRETE)
        m.quad((a,back,walk),(a,back,up(15.5)),(b,back,up(15.5)),(b,back,walk),DARK)
        if m.detail:
            for x in (a,b):
                for h in (.55,1.05):
                    m.wire((x,-68.3,up(13.1)+h),(x,back,up(15.5)+h),.045,RED)
            for h in (.55,1.05):
                m.wire((a,back,up(15.5)+h),(b,back,up(15.5)+h),.045,RED)
    if not m.detail:
        # The five-row red block stays recognizable from a distance.
        z=up(13.02)+7*.279+.31
        m.quad((-15.2,-73.9,z),(-15.2,-77.9,z+1.4),(-4.3,-77.9,z+1.4),(-4.3,-73.9,z),RED)
    rakewall(m,-50.9,.4)
    # Eastern landing, diagonal returns and the wall facing the street.
    m.cap([(46.7,-58.7),(44,-65.2),(41.6,-70.4),(45.3,-70.4),(50.4,-63.8)],up(13),"d3d0c5")
    path=[((29.6,-90.3),21.5),((45.3,-70.4),14.6),((50.4,-63.8),13.96),((46.7,-58.7),12.6),((33.8,-48.7),9.2)]
    for (a,p),(b,q) in zip(path,path[1:]):
        w=m.wall(a,b)
        c,d=w.xy(0,-.35),w.xy(w.length,-.35)
        p,q=up(p),up(q)
        m.quad((*a,-3),(*b,-3),(*b,q),(*a,p),CONCRETE)
        m.quad((*d,-3),(*c,-3),(*c,p),(*d,q),CONCRETE)
        m.quad((*a,p),(*b,q),(*d,q),(*c,p),WHITE)
    rear=m.wall((-50.9,-90.3),(29.6,-90.3))
    top=up(21.5)
    rear.box(rear.length/2,-3,rear.length,.4,top+3,CONCRETE,out=-.2,top=WHITE)
    bays=16
    pitch=rear.length/bays
    for i in range(bays+1):
        s=min(max(i*pitch,.3),rear.length-.3)
        rear.box(s,-1,.55,.4,top+1.45,WHITE if m.detail else CONCRETE,out=.12)
        if i==bays:break
        # Terrain falls from 4.3 m to 3.2 m along this frontage.
        floor=4.3-1.13*(i+.5)/bays
        mid=(i+.5)*pitch
        if i%3==1:
            rear.panel(mid,floor-.3,3.5,3.4,DARK,.04)
            if m.detail:
                for j in range(7):
                    rear.box(mid-1.5+j*.5,floor-.3,.07,.06,3.1,RED,out=.09)
        else:
            rear.panel(mid,floor+1.5,2.6,1.3,warm("d4a15f") if i in (3,11) else glass("536b78"),.04)
        if m.detail:
            rear.panel(mid,floor+4.3,pitch-.8,.12,SHADE,.04)
    # Street doors on the diagonal end wall.
    side=m.wall((29.6,-90.3),(45.3,-70.4))
    for s in (6,12.2,18.4):
        side.panel(s,2.4,3.6,3.2,DARK,.05)
        if m.detail:
            for j in range(7):
                side.box(s-1.5+j*.5,2.4,.07,.06,3,RED,out=.1)
            side.box(s,5.65,4,.5,.22,RED,out=.2)
    if m.detail:
        # Red guard rail at the cross-aisle and pale rails in the aisles.
        for h in (.5,1):
            m.wire((-50.4,-65.3,walk+h),(43.8,-65.3,walk+h),.04,RED)
            m.wire((-50.8,-48.85,up(9.15)+h*.6),(33.7,-48.85,up(9.15)+h*.6),.03,RED)
        for i in range(24):
            x=-50.4+i*4.09
            m.wire((x,-65.3,walk),(x,-65.3,walk+1),.04,RED)
        for x in AISLES[:-1]:
            for y,z in ((-70.8 if x not in (-15.85,8.5) else -76,0),(-82,0)):
                h=up(13.02)+(-68.3-y)/.8*.279
                m.wire((x,y,h+.9),(x,y-3.2,h+2.02),.035,WHITE)
                m.wire((x,y,h),(x,y,h+.9),.035,WHITE)
                m.wire((x,y-3.2,h+1.1),(x,y-3.2,h+2.02),.035,WHITE)


def pressbox(m):
    x,y=-6.2,-91.95
    z=up(21.3)
    m.box(x,y,z-.4,24.6,3.7,1.35,"9ca3a4")
    m.box(x,y,z+.95,24.6,3.7,3.05,RED)
    m.box(x,y+.1,z+4,25.5,4.6,.28,"59626a")
    front=m.wall((6.1,-90.1),(-18.5,-90.1))
    for i in range(12):
        s=1.15+i*2.03
        paint=warm("e8b56f") if i in (2,3,8) else glass("5c7f90")
        front.panel(s,z+1.12,1.78,1.55,paint,.05)
    back=m.wall((-18.5,-93.8),(6.1,-93.8))
    for i in range(6):
        back.panel(2.4+i*3.95,z+1.3,1.5,1.1,warm("e8b56f") if i==4 else glass("5c7f90"),.05)
    for i in range(6):
        m.box(-17.9+i*4.7,-93.4,-1,.32,.32,z+.6,STEEL,top=False,bottom=False)
    if m.detail:
        front.box(12.3,z+2.78,24.6,.12,.1,WHITE,out=.08)
        front.box(12.3,z+.92,24.6,.16,.12,WHITE,out=.08)
        for i in range(5):
            a,b=-17.9+i*4.7,-13.2+i*4.7
            m.beam((a,-93.4,z-4),(b,-93.4,z-.5),.07,STEEL,4)
        m.box(-12,y,z+4.28,1.6,1.3,.9,"b9c0c1")
        # Open red stair beside the west end.
        for i in range(6):
            m.box(-18.9-i*.32,-91.3,z+.65-i*.24,.34,1.1,.08,RED)
        m.wire((-18.7,-90.8,z+1.9),(-20.6,-90.8,z+.55),.035,RED)


def mast(m,x,y,base,top,rows,face):
    h=up(top)
    m.column(x,y,base,.36,h-base-.5,STEEL,8 if m.detail else 5,upper=.17)
    for j in range(rows):
        z=h-1-j*.86
        m.box(x,y+face*.15,z-.1,6.1,.14,.14,STEEL)
        if m.detail:
            for i in range(8):
                u=x-2.75+i*.786
                m.box(u,y+face*.34,z+.06,.6,.32,.56,"7e8a90")
                m.quad(*([(u-.25,y+face*.52,z+.1),(u+.25,y+face*.52,z+.1),(u+.25,y+face*.52,z+.58),(u-.25,y+face*.52,z+.58)]
                         [::1 if face<0 else -1]),lit("fff3d2"))
        else:
            m.box(x,y+face*.3,z+.06,5.9,.3,.5,lit("fff3d2"))
    m.light(x,y+face*.7,h-1,13,"fff0cc")
    if m.detail:
        m.box(x,y+face*.45,base+(h-base)*.5,.9,.6,.8,DARK)
        m.box(x,y,h-.55,.5,.5,.12,STEEL)


def furniture(m):
    mast(m,29.4,51.2,-2,35.7,2,-1)
    mast(m,-33.3,51.4,-1.5,35.8,2,-1)
    mast(m,-34,-94,-1,41,3,1)
    mast(m,22.5,-91.2,-1,39.9,2,1)
    # Scoreboard beyond the north-east bend, with a blank display.
    for y in (-2.6,2.2,7):
        m.box(89.9,y,-3,.35,.35,up(22.6)+3,STEEL)
    m.box(89.5,2.2,up(16.9),.55,13.2,5.9,DARK)
    m.quad((89.19,8.1,up(17.6)),(89.19,-3.7,up(17.6)),(89.19,-3.7,up(21.9)),(89.19,8.1,up(21.9)),display("4a5a72"))
    m.box(89.4,2.2,up(22.35),.75,13.4,.45,RED)
    m.box(89.4,2.2,up(16.7),.75,13.4,.3,RED)
    # Red equipment shed with a grey gable, positioned by eye.
    x,y,w,d,h=3.3,56,9,4.6,2.5
    m.box(x,y,-1.5,w,d,h+1.5,RED,top=False)
    a,b,c,e=x-w/2-.25,x+w/2+.25,y-d/2-.25,y+d/2+.25
    m.quad((a,c,h),(b,c,h),(b,y,h+1.6),(a,y,h+1.6),"8b9499")
    m.quad((b,e,h),(a,e,h),(a,y,h+1.6),(b,y,h+1.6),"8b9499")
    for q,s in ((x-w/2,-1),(x+w/2,1)):
        tri=[(q,y-d/2,h),(q,y+d/2,h),(q,y,h+1.5)]
        m.tri(*(tri if s>0 else tri[::-1]),RED)
    if m.detail:
        wall=m.wall((x-w/2,y-d/2),(x+w/2,y-d/2))
        for s in (2.2,6.4):wall.panel(s,.1+.05,2,2,WHITE,.05)
    # Even pools stand in for the floodlit surface at night.
    for u in (-40,0,40):
        for v in (-19,19):
            m.light(u,v,F+7,27,"565a4c")


def build(m):
    ground(m)
    retaining(m)
    stand(m)
    pressbox(m)
    furniture(m)
