"""BPL's Central Library. McKim's palazzo faces Dartmouth, Johnson's wing Exeter."""
from math import sin, cos, pi, tau
from art import ashlar, brick, shingle, rectangle, glass, warm, water, metal, lit, edges
from details import statue, archway, roundel, hip

PLACE = dict(name="Boston Public Library",group="civic",order=10,
             angle=20.08,at=[-71.07832683,42.34930792],
             view=[43,0,14,18.23,56,-133],frame=625,replace=[[0,0,100,62]],detail=94)
GRANITE=ashlar("dfd0bf")
BAND="ead9c5"
CAP="f4e6d3"
SHADE="b9a48f"
CORNICE="cdb9a2"
COPPER=metal("6fa08c")
VERDE="a9bba0"
IRON="35393b"
BRONZE=metal("4b5d57")
TILE=shingle("85564c")
DECK="69736f"
BUFF=brick("d8b184")
RED=brick("a5614c")
MARBLE="f1e8dc"
INK=glass("33404c")
LIGHT=warm("4a5560")
# Johnson wing
STONE=ashlar("cdb9a8")
PLAIN="cdb9a8"
RECESS="b29f90"
SLATE=shingle("59636b")
WHITE="dfe0db"
STEEL="a9b1b3"

EAVE=21.7       # survey eaves, both wings
RIDGE=28.7      # McKim ridge and flat deck
SPRING=14.7     # springline of the great arcade


def ring(x0,x1,y0,y1):
    return [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]


def block(m,x0,x1,y0,y1,z,top,paint,cap=None,bottom=False):
    m.box((x0+x1)/2,(y0+y1)/2,z,x1-x0,y1-y0,top-z,paint,top=cap,bottom=bottom)


def arcade(w,bays,r,base,spring,top,paint,reveal,start=0,end=None,out=0,depth=.9,n=10,piers=True):
    """A wall plane pierced by real round-headed openings, with their reveals."""
    m=w.model
    end=w.length if end is None else end
    foot=base if piers else spring
    stops=[start]+[a+d*r for a in bays for d in (-1,1)]+[end]
    for a,b in zip(stops[::2],stops[1::2]):
        m.quad(w.pt(a,foot,out),w.pt(b,foot,out),w.pt(b,top,out),w.pt(a,top,out),paint)
    for a in bays:
        arc=[(a+r*cos(pi*j/n),spring+r*sin(pi*j/n)) for j in range(n+1)]
        for (s,z),(t,y) in zip(arc,arc[1:]):
            m.quad(w.pt(t,y,out),w.pt(s,z,out),w.pt(s,top,out),w.pt(t,top,out),paint)
        path=[(a+r,base)]+arc+[(a-r,base)] if piers else arc
        for (s,z),(t,y) in zip(path,path[1:]):
            if not (piers or m.detail):break
            m.quad(w.pt(s,z,out),w.pt(s,z,out-depth),w.pt(t,y,out-depth),w.pt(t,y,out),reveal)


def archivolt(w,a,z,r,width,out,paint,n=10):
    def p(j,k):return w.pt(a+k*cos(pi*j/n),z+k*sin(pi*j/n),out)
    for j in range(n):
        w.model.quad(p(j,r),p(j,r+width),p(j+1,r+width),p(j+1,r),paint)


def slopes(m,low,z,high,top,paint):
    m.sides(low,z,high,top,paint)


def skylight(m,x,y,w,d,z,rise,frame=VERDE):
    m.box(x,y,z,w,d,.35,frame,bottom=False)
    hip(m,x,y,z+.35,w*.93,d*.93,rise,glass("6f8f92"))
    if m.detail:
        r=abs(w-d)*.465
        p=(x-r,y) if w>=d else (x,y-r)
        q=(x+r,y) if w>=d else (x,y+r)
        for a,b in rectangle(x,y,w*.93,d*.93):
            e=min((p,q),key=lambda t:(t[0]-a)**2+(t[1]-b)**2)
            m.beam((a,b,z+.38),(*e,z+.4+rise),.09,frame,3)


def seated(m,x,y,z):
    """Robed bronze figure in a chair between two marble blocks, facing east."""
    m.box(x,y,z,3.3,3.9,.45,BAND,bottom=False)
    for d in (-1,1):
        m.box(x-.1,y+d*1.3,z+.45,2.9,1.15,1.5,MARBLE,bottom=False)
    m.box(x-.35,y,z+.45,1.9,1.35,1.2,BRONZE,bottom=False)
    if m.detail:
        m.box(x-1.1,y,z+1.6,.3,1.3,1.15,BRONZE)
        m.column(x+.62,y,z+.45,.58,1.55,BRONZE,7,.42)
        m.beam((x-.55,y,z+1.85),(x+.62,y,z+1.95),.44,BRONZE,6)
        m.lathe(x-.55,y,[(.55,z+1.6),(.42,z+2.3),(.5,z+2.85),(.2,z+3.1),(.29,z+3.3),(.22,z+3.62),(0,z+3.7)],BRONZE,7)
        for d in (-1,1):
            m.beam((x-.5,y+d*.45,z+2.8),(x+.3,y+d*.62,z+2.1),.14,BRONZE,4)


def lantern(m,w,s,z):
    """Wrought-iron bracket with a cluster of lanterns beside the doors."""
    m.beam(w.pt(s,z-1.3,.1),w.pt(s,z-.1,1.5),.08,IRON,4)
    m.beam(w.pt(s,z+.8,.1),w.pt(s,z+.9,1.4),.08,IRON,4)
    for d,o in [(-.55,1.3),(0,1.75),(.55,1.3)]:
        x,y=w.xy(s+d,o)
        m.column(x,y,z-.1,.13,.5,lit("ffd592"),5,.2)
        m.column(x,y,z+.4,.24,.32,IRON,5,.03)
    m.light(*w.xy(s,1.7),z,5.2,"ffb060")


def pennant(m,w,a):
    """Flagstaff angled out from the sill of a Bates Hall window."""
    m.beam(w.pt(a,10.7,.1),w.pt(a,14.3,4.4),.07,CAP,4)
    def p(u,v):
        # Hoisted along the staff and hanging in soft folds.
        return w.pt(a+.32*sin(4.2*u)*(v+.25),14.1-1.62*u-2.9*v*(1-.12*u),4.2-1.95*u)
    for j in range(7):
        for k in range(3):
            c="3d4f77" if k==0 and j<4 else ("cf4f4b" if not j%2 else CAP)
            m.quad(p(j/7,k/3),p((j+1)/7,k/3),p((j+1)/7,(k+1)/3),p(j/7,(k+1)/3),c)


def great_window(w,a,side,j):
    m=w.model
    n=10 if m.detail else 5
    on=(j*5+side*4)%9 in (0,2,5)
    w.arch(a,10.85,2.76,5.24,LIGHT if on else INK,-.82,n)
    # Inscribed granite panels fill the bay below each window.
    if m.detail:
        w.box(a,8.5,3.44,.5,2.3,BAND,-.65)
        for x in (-1.1,0,1.1):
            w.panel(a+x,9.72,.98,.92,CAP,-.375)
        for x in (-.95,.95):
            w.panel(a+x,8.68,1.28,.86,CAP,-.375)
        w.panel(a,8.68,.4,.86,INK,-.37)
        for x in (-.46,.46):
            w.panel(a+x,10.85,.085,5.0,IRON,-.77)
        for z in (12.1,13.4,14.7):
            w.panel(a,z,2.72,.085,IRON,-.76)
        archivolt(w,a,SPRING,1.72,.3,.07,CAP)
    else:
        w.panel(a,8.5,3.44,2.3,BAND,-.4)


def small_window(w,a,j,side):
    on=(j*3+side*2)%7 in (0,3)
    w.panel(a,3.0,1.5,2.6,LIGHT if on else INK,.1)
    if w.model.detail:
        w.panel(a,2.75,2.15,3.15,CAP,.06)
        w.panel(a,3.0,.08,2.6,IRON,.13)
        w.box(a,2.6,2.4,.5,.2,BAND)


def mckim(m):
    x0,x1,y0,y1=6.3,76.05,-34.4,34.4
    outer=ring(x0,x1,y0,y1)
    n=10 if m.detail else 4
    # Three sides of the granite plinth, three low steps above the sidewalk.
    for k,(e,s) in enumerate([(5.9,1.6),(5.4,1.15),(4.9,.7)]):
        block(m,8,x1+e,y0-s,y1+s,0,.17*(k+1),BAND if k%2 else CAP)
    core=ring(x0+.9,x1-.9,y0+.9,y1-.9)
    m.sides(core,8.4,core,17.5,SHADE)
    for i,w in enumerate(m.walls(outer)):
        L=w.length
        mid=L/2
        if i==3:
            # The old rear wall was only ever plain brick.
            w.panel(mid,0,L,EAVE,RED,0)
            continue
        w.panel(mid,0,L,8.45,GRANITE,0)
        w.panel(mid,17.4,L,EAVE-17.4,GRANITE,0)
        # 13 bays on Dartmouth and 11 on Boylston. The stacks fill the west half
        # of the Blagden side, with neither arcade nor cornice.
        bays=([mid+(j-6)*4.78 for j in range(13)] if i==1 else
              [mid+(j-5)*5.5 for j in range(6 if i==0 else 0,11)])
        arcade(w,bays,1.72,8.45,SPRING,17.4,GRANITE,BAND,n=n)
        left=33 if i==0 else 0
        c,run=(left+L)/2,L-left
        doors=(i==1 and (5,6,7)) or (i==2 and (4,5,6)) or ()
        w.box(mid,0,L+.5,.5,1.45,SHADE)
        w.box(mid,1.45,L+.32,.32,.3,BAND)
        w.box(mid,7.7,L+.36,.36,.75,BAND)
        w.box(c,17.45,run+.24,.24,.24,CAP)
        w.panel(c,18.05,run-1.6,1.35,CAP,.03)
        w.box(c,19.75,run+.5,.5,.35,BAND)
        w.box(c,20.75,run+1.3,1.3,.45,CORNICE)
        w.box(c,21.2,run+1.6,1.6,.35,CAP)
        w.box(c,21.55,run+1.66,1.66,.34,COPPER)
        if i==0:w.box(left/2,21.4,left,.4,.3,BAND)
        for j,a in enumerate(bays):
            great_window(w,a,i,j)
            if j in doors:
                door=1.03 if i==1 else .52
                w.arch(a,door,3.0,5.75,INK,.1,n)
                w.panel(a,door,2.5,3.3,"4a3c35",.14)
                if m.detail:
                    archway(w,a,door+4.25,1.5,.42,.4,BAND,CAP,.42,10)
                    for d in (-1,1):
                        w.box(a+d*1.71,door,.42,.8,4.25,BAND)
                    w.panel(a,door,.12,3.3,IRON,.17)
                    w.box(a,door+5.65,.55,.95,.8,CAP)
                    m.light(*w.xy(a,.9),4.2,4.6,"ffb566")
            else:
                small_window(w,a,j,i)
            if m.detail and i:
                # Lamps on the string course wash the inscribed panels.
                m.light(*w.xy(a,.1),9.1,2.5,"ffd6a0")
        if i==0:
            for j in range(4):
                for z in (3.2,10.4,14.3):
                    w.panel(5+j*7.6,z,.8,1.9,INK,.05)
        if not m.detail:continue
        piers=[(a+b)/2 for a,b in zip(bays,bays[1:])]
        for a in piers:
            w.box(a,8.45,(bays[1]-bays[0])-3.44+.1,.24,.4,CAP)
            w.box(a,SPRING-.4,(bays[1]-bays[0])-3.44+.18,.36,.4,CAP)
            roundel(w,a,16.55,.52,SHADE,CAP,.05,.13,8)
        for a,b in ((left,bays[0]-1.72),(bays[-1]+1.72,L)):
            w.box((a+b)/2,SPRING-.4,b-a+.1,.3,.4,CAP)
        k=round(run/1.35)
        for j in range(k):
            s=left+(j+.5)*run/k
            m.box(*w.xy(s,.42),20.15,.62,.55,.6,CAP,w.angle,top=False)
            w.box(s,21.86,.5,.16,.55,COPPER,.72)
    entrance(m,m.wall(outer[1],outer[2]))
    # Outer slopes rise to a flat deck, the court slopes fall back to its eaves.
    top=ring(15.5,65.5,-23.8,24)
    lip=ring(16.9,52,-22.7,22.65)
    gutter=ring(19.4,49,-20.1,19.6)
    low=ring(x0-.6,x1+.65,y0-.7,y1+.7)
    slopes(m,low,EAVE+.12,top,RIDGE,TILE)
    m.cap(top,RIDGE,DECK,[lip[::-1]])
    slopes(m,lip[::-1],RIDGE,gutter[::-1],24.4,TILE)
    for (a,b),(c,d) in edges(top):
        m.beam((a,b,RIDGE+.03),(c,d,RIDGE+.03),.27,VERDE,4)
    if m.detail:
        for (a,b),(c,d) in zip(low,top):
            m.beam((a,b,EAVE+.15),(c,d,RIDGE+.03),.17,VERDE,4)
        for (a,b),(c,d) in edges(lip):
            m.beam((a,b,RIDGE),(c,d,RIDGE),.16,VERDE,4)
    for a,b in top:
        m.column(a,b,RIDGE,.5,1.1,IRON,6,.22)
        m.column(a,b,RIDGE+1.1,.17,3.5,IRON,5,.03)
        if m.detail:m.ellipsoid(a,b,RIDGE+1.55,.42,.42,.33,IRON,6,4)
    for x,y,w,d,h in [(54.7,21.1,4.1,4.4,.85),(54.6,-20.9,3.8,4.6,.85),(57.6,5.5,2.6,3.9,.8),
                      (57.5,.5,2.6,5.3,.8),(57.5,-5.4,2.5,3.8,.8)]:
        skylight(m,x,y,w,d,RIDGE,h)
    m.box(54.65,15,RIDGE,4.1,3.7,.5,VERDE)
    m.box(57.4,-10.9,RIDGE,2.1,2,1.4,STEEL)
    if m.detail:
        for x,y,w,d,h in [(62.5,0,1.7,1.9,1),(57.7,-17.5,1.4,1.7,.8),(60.1,-17,.9,1.8,.7),
                          (54.2,-15.6,1,1.8,.7),(51.8,-13.2,1.3,1,1.1)]:
            m.box(x,y,RIDGE,w,d,h,WHITE,bottom=False)


def entrance(m,w):
    mid=w.length/2
    # Three more steps push forward of the plinth, with the bronzes on top.
    for k,out in enumerate((8.6,8.1,7.6)):
        w.box(mid,0,27.4-k,out,.68+.17*k,CAP if k%2 else BAND,out/2)
    for d in (-1,1):
        x,y=w.xy(mid+d*10.3,5.1)
        seated(m,x,y,1.02)
    if m.detail:
        for d in (-1.5,-.5,.5,1.5):
            lantern(m,w,mid+d*4.78,4.75)
        for j in (-4,-1,0,1,4):
            pennant(m,w,mid+j*4.78)


def cloister(m):
    x0,x1,y0,y1=19.4,49,-20.1,19.6
    n=9 if m.detail else 4
    block(m,x0,x1,y0,y1,.05,.3,"b98a74")
    block(m,22.5,x1,-16.7,16.6,.3,.36,"b9bab3")
    court=ring(x0+.35,x1-.35,y0+.35,y1-.35)[::-1]
    for i,w in enumerate(m.walls(court)):
        L,mid=w.length,w.length/2
        w.panel(mid,.1,L,8.1,GRANITE,0)
        w.panel(mid,8.2,L,16.2,BUFF,0)
        w.box(mid,15.0,L,.2,.3,BAND,.05)
        w.box(mid,23.3,L,.7,.35,CAP)
        w.box(mid,23.65,L,.9,.75,COPPER)
        count=7 if i%2==0 else 9
        pitch=4.12 if i%2==0 else 4.25
        for j in range(count):
            if i==1 and 1<j<7:continue
            a=mid+(j-(count-1)/2)*pitch
            on=(j*4+i*3)%7 in (1,3)
            w.arch(a,16.5,2.0,4.1,LIGHT if on else INK,.1,n)
            if m.detail:
                w.panel(a,12.8,.95,1.2,LIGHT if (j+i)%5==0 else INK,.06)
                w.panel(a,10,.95,1.5,INK,.06)
                archivolt(w,a,19.6,1.05,.4,.12,BAND,8)
                for x in (-.32,.32):w.panel(a+x,16.5,.09,3.9,CAP,.14)
                for z in (17.5,18.55,19.6):w.panel(a,z,1.95,.09,CAP,.15)
                w.box(a,16.3,2.3,.4,.2,CAP)
                w.panel(a,2.1,1.1,2.2,INK,.06)
        if m.detail:
            for j in range(round(L/1.1)):
                m.box(*w.xy((j+.5)*L/round(L/1.1),.35),22.95,.35,.5,.35,CAP,w.angle,top=False)
    # A marble loggia on three sides. The stair hall closes the fourth.
    block(m,x0+.35,22.3,-16.9,16.75,7.9,8.8,MARBLE,"b4b2a8",True)
    block(m,x0+.35,x1-.35,16.75,y1-.35,7.9,8.8,MARBLE,"b4b2a8",True)
    block(m,x0+.35,x1-.35,y0+.35,-16.9,7.9,8.8,MARBLE,"b4b2a8",True)
    walk=ring(22.3,48.65,-16.9,16.75)[::-1]
    for i,w in enumerate(m.walls(walk)):
        if i==1:continue
        count=8 if i==3 else 6
        pitch=(w.length-.9)/count
        bays=[.45+(j+.5)*pitch for j in range(count)]
        arcade(w,bays,pitch/2-.36,4.7,4.9,7.9,MARBLE,CAP,depth=.7,n=n,piers=False)
        for j in range(count+1):
            x,y=w.xy(.45+j*pitch,-.35)
            if m.detail:
                m.column(x,y,.36,.4,.25,MARBLE,8,cap=False)
                m.column(x,y,.61,.33,3.95,MARBLE,8,.28,cap=False)
                m.box(x,y,4.55,.84,.84,.35,CAP)
            else:
                m.column(x,y,.36,.33,4.54,MARBLE,4,cap=False)
        if m.detail:
            for a in bays[1::2]:
                m.light(*w.xy(a,-1.5),4.6,5,"ffcc8f")
    # Fountain court, with clipped hedges and MacMonnies' 1894 dancer simplified.
    x,y=31.2,0
    m.box(x,y,.36,9.2,9.2,.42,MARBLE,bottom=False)
    m.box(x,y,.78,8.1,8.1,.04,water("6fb9bd"),bottom=False)
    for a,b,w,d in [(x,6.7,11.4,1.1),(x,-6.7,11.4,1.1),(24.9,0,1.1,8.6)]:
        m.box(a,b,.36,w,d,.8,"4f7f48",bottom=False)
    for d in (-1,1):
        m.box(33.5,d*11.6,.36,18,5.6,.1,"86ad68",bottom=False)
    if m.detail:
        statue(m,x,y,.8,.6,BRONZE,"4f6560")
    # The grand stair hall projects into the court under its own hip roof.
    hall=[(48.8,9),(41.4,9),(41.4,-9.1),(48.8,-9.1)]
    for i,w in enumerate([m.wall(a,b) for a,b in zip(hall,hall[1:])]):
        L,mid=w.length,w.length/2
        w.panel(mid,.1,L,8.1,GRANITE,0)
        w.panel(mid,8.2,L,16.2,BUFF,0)
        w.box(mid,15.0,L,.2,.3,BAND,.05)
        w.box(mid,23.3,L+.7,.7,.35,CAP)
        w.box(mid,23.65,L+.9,.9,.75,COPPER)
        for j,a in enumerate((mid-4.3,mid,mid+4.3) if i==1 else (mid,)):
            w.arch(a,14.6 if i==1 else 16.5,2.3,6 if i==1 else 4.1,LIGHT if i==1 and j!=2 else INK,.1,n)
            w.panel(a,.4,1.6,3.2,INK,.06)
            if m.detail:
                archivolt(w,a,19.45,1.2,.4,.12,BAND,8)
                w.panel(a,14.6 if i==1 else 16.5,.09,5,CAP,.14)
        if i==1:
            # The survey puts this small balcony's floor at 5.8 m.
            w.box(mid,5.35,10,1.9,.45,MARBLE)
    r=[(41.0,-9.5),(52,-9.5),(52,9.4),(41.0,9.4)]
    a,b,c,d=[(*p,24.4) for p in r]
    peak,back=(50.2,0,RIDGE-.05),(52,0,RIDGE-.05)
    m.tri(d,a,peak,TILE)
    m.quad(a,b,back,peak,TILE)
    m.quad(c,d,peak,back,TILE)


def johnson(m):
    X0,X1,Y=-70.4,.1,35.2
    n=12 if m.detail else 6
    core=ring(X0+1.8,X1-.05,-Y+1.8,Y-1.8)
    m.sides(core,0,core,EAVE,RECESS)
    outer=ring(X0,X1,-Y,Y)
    # Corner piers and two more on each street front mark three broad bays.
    for x in (X0+2.55,X1-2.55):
        for y in (-Y+2.55,Y-2.55):
            m.box(x,y,0,5.1,5.1,EAVE,STONE,top=False,bottom=False)
    for i,w in enumerate(m.walls(outer)):
        mid=w.length/2
        if i==1:
            w.panel(mid,0,w.length-10.2,EAVE,STONE,0)
            continue
        for d in (-.5,.5):
            w.box(mid+d*21.6,0,4.6,1.8,EAVE,STONE,-.9)
        for j in range(3):
            a=mid+(j-1)*21.6
            W=17.05
            # Tall street glazing after the 2010s renovation.
            for k in range(9):
                on=(k*4+j*5+i*3)%9 in (0,1,4,6)
                w.panel(a+(k-4)*W/9,.25,W/9-.12,5.2,LIGHT if on else INK,-1.2)
            w.panel(a,0,W,.4,RECESS,-1.0)
            w.box(a,5.45,W,1.7,1.75,PLAIN,-.97)
            # The lunette wall leans outward as it rises to the clerestory slot.
            def lean(z):return -1.55+1.35*(z-7.2)/6.2
            def q(s,z,o=0):return w.pt(a+s,z,lean(z)+o)
            m.quad(q(-W/2,7.2),q(W/2,7.2),q(W/2,13.4),q(-W/2,13.4),PLAIN)
            m.quad(w.pt(a-W/2,13.4,-.2),w.pt(a+W/2,13.4,-.2),w.pt(a+W/2,13.4,-1.75),w.pt(a-W/2,13.4,-1.75),BAND)
            for k in range(n):
                p=[(5.3*cos(pi*t/n),7.35+4.1*sin(pi*t/n)) for t in (k,k+1)]
                m.tri(q(0,7.35,.06),q(*p[0],.06),q(*p[1],.06),INK)
            if m.detail:
                for k in range(-5,6):
                    s=k*.88
                    h=4.1*(1-(s/5.3)**2)**.5
                    m.quad(q(s-.05,7.35,.1),q(s+.05,7.35,.1),q(s+.05,7.35+h,.1),q(s-.05,7.35+h,.1),IRON)
                archline=[(5.3*cos(pi*t/12),7.35+4.1*sin(pi*t/12)) for t in range(13)]
                for (s,z),(t,y) in zip(archline,archline[1:]):
                    m.quad(q(s,z,.07),q(s*1.045,z+.045*(z-7.35),.07),q(t*1.045,y+.045*(y-7.35),.07),q(t,y,.07),RECESS)
            for k in range(6):
                w.panel(a+(k-2.5)*W/6,13.45,W/6-.12,1.3,LIGHT if (k*5+j*2+i)%7 in (0,3) else INK,-1.6)
            w.box(a,14.75,W,2.65,EAVE-14.75,STONE,-.425)
            if j==1 and i==2:
                w.box(a,.3,6.2,.6,3.6,IRON,-.95)
                w.panel(a,.35,5.7,3.2,LIGHT,-.6)
            if m.detail and i==2:
                for d in (-5,0,5):
                    m.light(*w.xy(a+d,.1),2.4,4.6,"ffc68f")
    # A coping, four slate slopes and a white deck around the atrium skylight.
    foot=ring(-69.6,-.9,-34.35,34.3)
    deck=ring(-59.8,-10.4,-25.1,25.05)
    m.cap(outer,EAVE,BAND,[foot[::-1]])
    slopes(m,foot,EAVE,deck,27.7,SLATE)
    m.cap(deck,27.7,WHITE)
    for i in range(3):
        for j in range(3):
            skylight(m,-40.8+i*5.5,5.6-j*5.45,5.2,5.3,28.2,1.8,STEEL)
    m.box(-35.3,.15,27.7,17.4,17.4,.5,"c4c7c2",bottom=False)
    for x,y,w,d,h in [(-38.6,-15.8,3.2,5.8,1.3),(-31.85,-15.8,2.9,5.7,1.3),(-16.8,18.5,3.8,2.5,2.3),
                      (-20.2,-6.9,4.2,1.7,.9),(-13.2,-6.9,3.1,1.9,.9)]:
        m.box(x,y,27.7,w,d,h,STEEL,bottom=False)
    # Louvred plant and silver ducts seen in the 2023 aerial, sizes estimated.
    m.box(-19.5,5.2,27.7,6,7.2,2.1,STEEL,top="8b9496",bottom=False)
    if m.detail:
        for x,y,w,d,h in [(-16.7,15.4,3.4,1.2,1.5),(-24.9,16.4,2.5,1.6,.9),(-24.4,9.8,.9,1,.8),
                          (-27.3,11,1.1,1.4,.8),(-21.2,-11.6,1.5,1.4,.8),(-35,15.4,1.7,1.8,.6),
                          (-24.4,-23.8,1.5,1.1,.7)]:
            m.box(x,y,27.7,w,d,h,"cfd2cc",bottom=False)
        for x in (-20.8,-18.4):
            m.beam((x,8.7,28.9),(x,14.6,28.9),.6,metal("c6cdd0"),6)
        for k in range(6):
            m.box(-19.5,2.3+k*1.15,29.8,5.4,.45,.14,WHITE,bottom=False)


def connector(m):
    # The low link stands back from both streets, with the cooling plant in a well.
    block(m,.1,6.35,-30.4,30.1,0,EAVE,PLAIN,WHITE)
    for y,d in ((30.1,1),(-30.4,-1)):
        w=m.wall((6.3,y),(.1,y)) if d>0 else m.wall((.1,y),(6.3,y))
        w.panel(3.1,.3,4.6,18.5,INK,.06)
        if m.detail:
            for z in (5,9.6,14.2):w.panel(3.1,z,4.6,.35,PLAIN,.1)
    block(m,-6.6,.1,-19.2,20.5,21.8,25.25,PLAIN,WHITE)
    block(m,.1,6.6,8.9,20.5,EAVE,25.25,PLAIN,WHITE)
    block(m,1.5,4.45,-16.9,5.45,EAVE,26.6,STEEL)
    for k in range(6):
        y=-15-k*-3.7
        m.column(2.98,y,26.6,1.28,.25,"e6e8e4",10 if m.detail else 6,cap="596266")


def build(m):
    mckim(m)
    cloister(m)
    connector(m)
    johnson(m)
