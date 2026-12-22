"""30 Hudson Yards. The projecting east corner, glass floor and bleacher steps.
KPF's as-built deck elevation is 1,131 feet. The roof tip follows the
architectural height of 387.1 m. Site reference is NYC BIN 1088961.
"""
from math import dist
from art import clear_glass, silvered, rectangle, edges, along, glass, curtain, metal, lit, warm, glow
from architecture import ribbon
from skyline import tower, SILVER, CHARCOAL, GLINT

from math import floor, ceil

PLACE=dict(name="Edge at 30 Hudson Yards",at=[-74.00093309,40.75415426],
           angle=-29,order=4,group="tower",detail=56,frame=450,
           reflect=[[(18.06,-17.6),(18.06,21.64)]],reflectRange=[344,387],
           view=[14,-8,343,17.93,69,-34],anchor=[42,-23,348],
           replace=[[35,-60,87,102]],clear=[[32,-6,109,50]])
AIR=curtain("629cba")
EAST=curtain("387ca5")
NORTH=curtain("397198")
SPINE=glass("376483")
STEEL=metal("6597ae")
FROST=metal("edfaff")
STRIP=lit("ffe7b0")
GLOW=glow("92caea")
T=344.73


# Local axes follow 33rd Street and Tenth Avenue. The observation room has
# two different wall lines. The ground floor glazing sits under the upper
# facade, and the upper landing turns through a deep reveal in that facade.
WEST, EAST_WALL, SOUTH, NORTH_WALL = -18.22, 18.06, -17.6, 21.64
HEAD = 356.25
BACK = 16.45
LANDING = T+5.625
OPEN = (-1.56, 10.43)
PANE = clear_glass("91cfeb")
IRON = metal("353f51")
PANEL = metal("b2becc")
DARK = silvered("224561")
LENS = silvered("346e99")
SAND = "afada8"


def railing(m, a, b, u, v, count, width=.026):
    """A self-supporting glass pane run. The top can lean out or climb."""
    m.quad(a,b,v,u,PANE)
    if m.detail:
        m.wire(u,v,width,"bbf4ff")
        for i in range(count+1):
            f=i/count
            m.wire(along(a,b,f),along(u,v,f),.013,"87c4d5")


def steps(m):
    # The Skyline Steps run north along the wall. A narrow walking stair
    # has two risers per seat. Both flights share the pause between tiers.
    x0=18.65
    split=x0+1.55
    lower=-6.57
    def right(y):
        return 29.9-(y-lower)*.584
    def y_at(i):
        return lower+i*.819+(.897 if i>=8 else 0)
    rise=(LANDING-T)/15
    def tread(left,edge,a,b,lo,hi,seat):
        front=lambda y: right(y)-.09 if seat else edge
        # A dark riser set back under the stone nose. Stop the vertical
        # face at the underside of the lip instead of intersecting it.
        x=front(a+.082)
        m.quad((left,a+.082,lo),(x,a+.082,lo),(x,a+.082,hi-.084),(left,a+.082,hi-.084),IRON)
        ring=[(left,a),(front(a),a),(front(b),b),(left,b)]
        m.prism(ring,hi-.084,hi,"948f89","b4b0ac" if seat else "c1c1bd")
        if not m.detail:
            return
        m.quad((left+.066,a+.075,hi-.148),(x-.067,a+.075,hi-.148),
               (x-.067,a+.075,hi-.088),(left+.066,a+.075,hi-.088),
               lit("e88b45") if seat else lit("ffe8bd"))
        # The top flight is open from below.
        m.quad((left,a,hi-.084),(x,a,hi-.084),(x,a+.082,hi-.084),(left,a+.082,hi-.084),CHARCOAL)
        if seat:
            m.quad((x,a+.082,lo),(front(b),b,lo),(front(b),b,hi-.085),(x,a+.082,hi-.085),CHARCOAL)
            for k in range(1,round((x-left)/1.64)):
                xx=left+k*1.64
                if xx<front(b)-.11:m.wire((xx,a,hi+.007),(xx,b,hi+.007),.006,"6d6c6a")
        else:
            m.quad((left,a+.082,lo),(left,b,lo),(left,b,hi-.084),(left,a+.082,hi-.084),PANEL)
            m.quad((edge,a+.082,lo),(edge,b,lo),(edge,b,hi-.084),(edge,a+.082,hi-.084),IRON)
    for i in range(15):
        a=y_at(i)
        b=y_at(i+1)+.094
        z=T+i*rise
        tread(split,None,a,b,z,z+rise,True)
        for j in range(2):
            c=a-.18+j*.4095
            d=c+.505 if j==0 else b-.18
            tread(x0,split,c,d,z+j*rise*.5,z+(j+1)*rise*.5,False)
    end=y_at(15)
    top=9.88
    # At the top the flights turn into the restaurant level through the
    # reveal. The last walking step extends slightly ahead of the seat.
    landing=[(BACK,OPEN[0]+.33),(18.5,OPEN[0]+.33),(18.5,end-.086),
             (split,end-.086),(split,end+.094),(right(end+.094),end+.094),
             (right(top),top),(BACK,top)]
    m.prism(landing,LANDING-.67,LANDING,PANEL,SAND,bottom=True)
    # Sloping folded steel enclosure, with an open space behind the upper
    # portion. The outer balustrade follows the changing tread width.
    runs=[(lower-.28,T),(y_at(8)-.897,T+8*rise),(y_at(8),T+8*rise),
          (end,LANDING),(top,LANDING)]
    for j,((a,za),(b,zb)) in enumerate(zip(runs,runs[1:])):
        x,y=right(a),right(b)
        if j!=3:
            m.quad((x0,a,za-.71),(x,a,za-.71),(y,b,zb-.71),(x0,b,zb-.71),PANEL)
            m.quad((x0,a,za-.71),(x0,b,zb-.71),(x0,b,zb+.026),(x0,a,za+.026),PANEL)
            railing(m,(x0,a,za),(x0,b,zb),(x0,a,za+1.22),(x0,b,zb+1.22),2 if j==1 else 5)
            m.beam((x0+.075,a,za+1.026),(x0+.075,b,zb+1.026),.029,SILVER,5)
        m.quad((x,a,za-.71),(y,b,zb-.71),(y,b,zb+.055),(x,a,za+.055),PANEL)
        railing(m,(x,a,za+.055),(y,b,zb+.055),(x,a,za+1.39),(y,b,zb+1.39),5 if not j%2 else 1)
        if m.detail:
            m.wire((x,a,za+.05),(y,b,zb+.05),.045,"627c88")
    railing(m,(right(top),top,LANDING),(EAST_WALL,top,LANDING),
            (right(top),top,LANDING+1.39),(EAST_WALL,top,LANDING+1.39),2)
    if m.detail:
        for i in (0,4,9,13):
            a=y_at(i)
            m.light((right(a)+split)*.5,a-.47,T+(i+.96)*rise,5.3,"ffba6c")
        m.light(BACK+1.4,7.22,LANDING+2.46,7.9,"ffdd9c")


def room(m):
    x=EAST_WALL
    a,b=OPEN
    # A cut-out on the east. Four faces leave a real hole in the upper
    # curtain wall. No hidden outer wall runs through the opening.
    def sheet(x1,y1,x2,y2,lo,hi,tint):
        m.quad((x1,y1,lo),(x2,y2,lo),(x2,y2,hi),(x1,y1,hi),tint)
    canopy=T+4.32
    lintel=T+10.12
    sheet(WEST,SOUTH,WEST,NORTH_WALL,T-.35,HEAD,LENS)
    sheet(WEST,NORTH_WALL,x,NORTH_WALL,T-.35,HEAD,LENS)
    sheet(WEST,SOUTH,x,SOUTH,canopy,HEAD,LENS)
    sheet(x,SOUTH,x,a,canopy,HEAD,LENS)
    sheet(x,a,x,b,lintel,HEAD,LENS)
    sheet(x,b,x,NORTH_WALL,canopy,HEAD,LENS)
    sheet(x,a,x,b,canopy,LANDING-.46,LENS)
    # Dark back glass, a row of doors and the narrower silver return.
    sheet(BACK,SOUTH+1.06,BACK,NORTH_WALL,T-.16,canopy,DARK)
    sheet(WEST,SOUTH+1.06,BACK,SOUTH+1.06,T-.16,canopy,DARK)
    sheet(BACK,a,BACK,b,canopy,lintel,glass("3d6983"))
    for y in OPEN:
        sheet(BACK,y,x,y,canopy,lintel,FROST)
    m.box((x+BACK)*.5,(a+b)*.5,lintel-.17,x-BACK,b-a,.17,PANEL)
    # The upper sill forms one piece with the stair landing.
    m.box(BACK+.91,a+.295,LANDING-.46,1.82,.59,.45,PANEL,top=SAND)
    ledge=[(WEST,SOUTH),(x,SOUTH),(x,NORTH_WALL),(BACK,NORTH_WALL),
           (BACK,SOUTH+1.06),(WEST,SOUTH+1.06)]
    m.prism(ledge,canopy-.245,canopy,SILVER,False,bottom=True)
    if not m.detail:return
    for i in range(27):
        y=SOUTH+(NORTH_WALL-SOUTH)*i/26
        m.wire((x+.04,y,canopy if y<a or y>b else lintel),(x+.04,y,HEAD),.044,"a1b3b9")
        m.wire((WEST-.04,y,T-.15),(WEST-.04,y,HEAD),.035,"a1b3b9")
        m.wire((BACK+.04,y,T),(BACK+.04,y,canopy),.044,"758b9b")
        if a<y<b:
            m.wire((BACK+.04,y,LANDING),(BACK+.04,y,lintel),.055,"7398a7")
    for i in range(25):
        u=WEST+(x-WEST)*i/24
        m.wire((u,SOUTH-.04,canopy),(u,SOUTH-.04,HEAD),.044,"b4cad2")
        m.wire((u,NORTH_WALL+.04,T),(u,NORTH_WALL+.04,HEAD),.044,"b4cad2")
        if u<BACK:m.wire((u,SOUTH+1.02,T),(u,SOUTH+1.02,canopy),.044,"5b778a")
    for y in OPEN:
        m.box(x-.055,y,canopy-.15,.405,.49,lintel-canopy+.24,FROST)
        m.box(BACK+.19,y,LANDING,.37,.66,lintel-LANDING,FROST)
    # Bronze door pulls, two pairs of glazed leaves and a dark transom.
    m.box(BACK+.17,6.46,LANDING,.33,4.49,3.25,glass("17394b"))
    for y in (4.24,5.36,6.46,7.56,8.68):
        m.box(BACK+.36,y,LANDING,.123,.079,3.23,SILVER)
    for y in (5.27,5.45,7.47,7.65):
        m.box(BACK+.47,y,LANDING+.31,.047,.048,1.64,metal("d5b68d"))
    m.box(BACK+.39,6.46,LANDING+3.22,.177,4.6,.132,SILVER)
    m.box(BACK+.33,6.46,LANDING+3.42,.067,4.33,.086,glow("ffd89a"))
    for y in (-11.99,2.94,12.72):
        for u in (-1.41,0,1.41):
            m.box(BACK+.16,y+u,T,.17,.085,3.13,SILVER)
        m.box(BACK+.16,y,T+3.11,.17,2.94,.085,SILVER)
    for j in range(40):
        u=WEST+.57+j*.794
        m.wire((u,SOUTH+1.025,T+.19),(u,SOUTH+1.025,canopy-.35),.017,"536c82")
    for i in (-1,1):
        for j in range(10):
            v=-11.99+i*(2.45+j*.352)
            m.wire((BACK+.053,v,T+.19),(BACK+.053,v,canopy-.35),.026,"879ba1")
    for y1,y2 in ((SOUTH,a),(b,NORTH_WALL)):
        m.box(x+.067,(y1+y2)*.5,canopy+.029,.298,y2-y1,.099,SILVER)
    m.box(BACK+.43,(a+b)*.5,lintel-.24,.15,b-a-.93,.076,STRIP)
    m.box(BACK+.56,1,canopy-.32,.17,34.4,.078,glow("ffd298"))
    m.box(-.84,SOUTH+.54,canopy-.32,34.32,.158,.077,glow("ffd298"))
    for y in (-10.95,13.71):
        m.light(BACK+.96,y,T+3.11,9.38,"ffe0a3")

def edge(m):
    # Three runs of outward-leaning 9 ft glass. 79 individual panes reduce
    # to three quads. Only their exposed edges need to be drawn separately.
    a,b,c,d,e=(WEST,-23.63),(42.65,-23.63),(EAST_WALL,17.66),(EAST_WALL,SOUTH),(WEST,SOUTH)
    u,v,w,g=(WEST-.78,-24.41),(44.02,-24.41),(EAST_WALL,19.21),(WEST-.78,SOUTH)
    floor=[a,b,c,(BACK,c[1]),(BACK,SOUTH+1.06),(WEST,SOUTH+1.06)]
    pane=[(25.72,-20.19),(33.63,-20.19),(25.72,-14.9)]
    m.cap(floor,T,"c0bdb6",[pane])
    m.cap(pane,T-.029,clear_glass("72c8ed"))
    m.sides(pane,T-.16,pane,T,SILVER)
    for p,q,r,s,n in [(e,a,g,u,4),(a,b,u,v,42),(b,c,v,w,33)]:
        m.quad((*p,T-1.26),(*q,T-1.26),(*q,T),(*p,T),PANEL)
        railing(m,(*p,T),(*q,T),(*r,T+2.74),(*s,T+2.74),n)
        m.beam((*p,T+.039),(*q,T+.039),.105,GLINT,4)
        m.beam((*p,T-1.23),(*q,T-1.23),.054,GLOW,4)
        if m.detail:
            for j in range(1,n):
                x=along(p,q,j/n)
                m.wire((*x,T-.06),(*x,T-1.214),.009,"8b949b")
    # Both ends die into the building.
    for p,q,z in [(e,g,(WEST,SOUTH+1.06)),(c,w,(BACK,c[1]))]:
        m.quad((*p,T-1.26),(*p,T),(*z,T),(*z,T-1.26),PANEL)
        railing(m,(*p,T),(*z,T),(*q,T+2.74),(*z,T+2.74),1)
    under(m,a,b,c,d,e,pane)
    if m.detail:
        m.edge(pane,T+.015,.076,CHARCOAL,4)
        # Four structural lights of glass on a triangular steel grid.
        inner=[(*along(p,q,.5),T-.093) for p,q in edges(pane)]
        m.rail(inner,.063,CHARCOAL,5,True)
        # Scored square slabs. Cut joints where they meet the glass floor.
        from shapely.geometry import LineString, Polygon
        deck=Polygon(floor,[pane])
        for j in range(-12,29):
            u=round(j*1.53,2)
            for q in [((u,-30),(u,24)),((-20,u),(46,u))]:
                cut=deck.intersection(LineString(q))
                for seg in getattr(cut,"geoms",[cut]):
                    if seg.length>.27:
                        p,r=seg.coords
                        m.wire((*p,T+.017),(*r,T+.017),.005,"797d7d")
    room(m)
    steps(m)


def under(m,a,b,c,d,e,pane):
    # The soffit creases from the tower towards the point. The opening is
    # wider beneath the glass, with the low end bearing on the main shaft.
    A,B,C,E=[(*p,T-1.26) for p in (a,b,c,e)]
    R=(*d,T-13.35)
    lip=[(22.72,-21.54,T-5.56),(37.39,-21.54,T-3.91),(22.72,-12.62,T-7.47)]
    for j in range(3):
        k=(j+1)%3
        m.quad(lip[j],lip[k],(*pane[k],T-.16),(*pane[j],T-.16),IRON)
        m.beam(lip[j],lip[k],.082,CHARCOAL,4)
    P,Q,U=lip
    for x,y,z,k,tint in [(A,B,Q,P,"aaaeb1"),(B,C,U,Q,"a0aab1")]:
        m.quad(x,y,z,k,tint)
    for x,y,z,tint in [(A,P,R,"9fa7ae"),(P,U,R,"818c94"),(U,C,R,"909ca7"),(A,E,R,"858d9b")]:
        m.tri(x,y,z,tint)
    if not m.detail:return
    # An equilateral grid projected onto each fold. Use shared grid
    # coordinates to carry the joints across triangle boundaries.
    for tri in [(A,B,Q),(A,Q,P),(B,C,U),(B,U,Q),(A,P,R),(P,U,R),(U,C,R),(A,E,R)]:
        for nx,ny in [(0,1),(.8660254,.5),(.8660254,-.5)]:
            u=[(nx*(p[0]-b[0])+ny*(p[1]-b[1]))/1.78 for p in tri]
            for i in range(floor(min(u))+1,ceil(max(u))):
                pair=[along(p,q,(i-x)/(y-x)) for (x,y),(p,q) in zip(edges(u),edges(tri))
                      if min(x,y)<=i<max(x,y)]
                if len(pair)==2 and dist(*pair)>.08:
                    m.wire(*[(*p[:2],p[2]-.028) for p in pair],.016,"475863")

def summit_roof(m,shape):
    # Two diagonally opposite high points. Between them is an open mechanical
    # roof. The broad white frames are hollow all the way to the plant deck.
    sw,se,ne,nw=points=[(*p,h) for p,h in zip(shape,[HEAD,387.1,HEAD,371.9])]
    m.cap(shape,HEAD,"384859")
    for (p,q) in edges(points):
        wall=m.wall(p[:2],q[:2])
        if p[2]==HEAD:m.tri(p,(*q[:2],HEAD),q,LENS)
        elif q[2]==HEAD:m.tri((*p[:2],HEAD),q,p,LENS)
        else:m.quad((*p[:2],HEAD),(*q[:2],HEAD),q,p,LENS)
        # Narrow open ventilation strips clipped to the rake of each edge.
        a,b=p[2],q[2]
        for i in range(9):
            bottom=HEAD+3.75*i
            top=bottom+.976
            if bottom>=max(a,b):break
            top=min(top,max(a,b))
            def lo(h):return 0 if h<=a else wall.length*(h-a)/(b-a)
            def hi(h):return wall.length if h<=b else wall.length*(h-a)/(b-a)
            m.quad(wall.pt(lo(bottom),bottom,.048),wall.pt(hi(bottom),bottom,.048),
                   wall.pt(hi(top),top,.048),wall.pt(lo(top),top,.048),glass("112b45"))
            if m.detail:
                m.wire(wall.pt(lo(top),top,.074),wall.pt(hi(top),top,.074),.037,"90aabb")
                for k in range(ceil(lo(top)/1.53),floor(hi(top)/1.53)):
                    s=(k+.25)*1.53
                    if s+.46<hi(top):
                        m.wire(wall.pt(s,bottom,.077),wall.pt(s+.46,top,.077),.028,"5d6770")
        m.beam(p,q,.245,SILVER,4)
        if p[2]>HEAD:m.beam((*p[:2],HEAD),p,.132,SILVER,4)
        if not m.detail:continue
        n=round(wall.length/1.51)
        for i in range(1,n):
            x=wall.length*i/n
            z=a+(b-a)*i/n
            m.wire(wall.pt(x,HEAD,.087),wall.pt(x,z,.087),.049,"86a2b9")
    # Subdivide a sloping triangular face in its own barycentric coordinates.
    for a,b,c in [(sw,se,nw),(ne,nw,se)]:
        inner=[]
        for p,q,r in [(a,b,c),(b,c,a),(c,a,b)]:
            inner.append(along(p,along(q,r,.5),.146))
        for (p,q),(r,s) in zip(edges([a,b,c]),edges(inner)):
            m.quad(p,q,s,r,PANEL)
            m.beam(r,s,.188,SILVER,4)
        if not m.detail:continue
        for p,q,r in [(0,1,2),(1,2,0),(2,0,1)]:
            for i in range(1,6):
                u=along(inner[p],inner[q],i/6)
                v=along(inner[p],inner[r],i/6)
                m.beam(u,v,.155 if p else .215,SILVER,4)
        for i in range(1,6):
            p=along(inner[1],inner[2],i/6)
            m.beam((*p[:2],HEAD),p,.22,STEEL,4)
    if m.detail:
        # Structural spine and the maintenance gantry on the long axis.
        def ridge(t,side,z=0):
            x,y,h=along(nw,se,t)
            return (x+side*.735,y+side*.678,h+z)
        for off in (-1.045,1.045):
            m.beam(ridge(.026,off),ridge(.964,off),.218,PANEL,4)
            for i in range(9):
                t=.026+.938*i/9
                m.beam(ridge(t,off),ridge(t+.938/9,off,-3.35),.165,CHARCOAL,4)
                m.beam(ridge(t,off,-3.35),ridge(t+.938/9,off,-3.35),.153,CHARCOAL,4)
        for i in range(43):
            t=.057+.887*i/43
            m.wire(ridge(t,-1.045),ridge(t,1.045),.076,"94a2ab")
        for y in (-11.25,-3.66,4.54,12.27):
            for x in (-10.23,10.23):
                m.box(x,y,HEAD,5.52,5.95,2.64,"627786",top="929eac",bottom=False)
                m.column(x,y,HEAD+2.636,2.28,.274,IRON,10)
                m.column(x,y,HEAD+2.91,.593,.18,PANEL,8)
        climb(m)
    for p in [nw,se]:
        m.column(*p[:2],p[2]-.24,.17,.58,lit("ff6654"),6)
        m.light(*p,9.34,"ff4334",True)


def climb(m):
    # The two outdoor sections of City Climb run up the south edge. Leave
    # the outer side clear. The anchor rail runs up the high, inner side.
    y=SOUTH-.92
    z0=HEAD+.26
    z1=362.69
    z2=385.59
    for x0,x1,a,b,n in [(-17.97,-11.32,z0,z1,32),(-9.87,14.31,z1,z2,161)]:
        rise=(b-a)/n
        depth=(x1-x0)/n
        for i in range(n):
            x=x0+i*depth
            z=a+i*rise
            m.quad((x,y-.51,z),(x,y+.51,z),(x,y+.51,z+rise),(x,y-.51,z+rise),CHARCOAL)
            m.quad((x,y-.51,z+rise),(x,y+.51,z+rise),(x+depth,y+.51,z+rise),(x+depth,y-.51,z+rise),SILVER)
        for dy in (-.55,.55):
            m.beam((x0,y+dy,a),(x1,y+dy,b),.154,STEEL,4)
        m.beam((x0,y+.61,a+1.02),(x1,y+.61,b+1.02),.073,SILVER,4)
        for i in range(0,n,8):
            m.beam((x0+i*depth,y+.6,a+rise*i),(x0+i*depth,y+.6,a+rise*i+1.02),.055,CHARCOAL,4)
    for x,z,w in [(-10.57,z1,1.61),(15.56,z2,2.61)]:
        m.box(x,y-.64,z-.278,w,2.83,.27,CHARCOAL,top=PANEL)
        for u in (x-w*.48,x+w*.48):
            m.beam((u,y+.94,z-1.64),(u,y-1.64,z-.255),.122,SILVER,4)
            m.beam((u,y+.48,z),(u,y+.48,z+1.3),.075,STEEL,5)
        m.beam((x-w*.5,y+.48,z+1.3),(x+w*.5,y+.48,z+1.3),.077,SILVER,5)


def build(m):
    base=rectangle(36.68,-5.22,104.42,54.3)
    tower(m,base,base,-3,62.23,NORTH,"9ba6ad",SILVER,14,STEEL)
    # The low eastern blade over Tenth and the taller glass wedge that
    # narrows up to the setbacks beneath the observation level.
    shoulder=rectangle(48.9,-3.1,71.24,47.4)
    terrace=rectangle(45.12,-1.05,62.65,43.3)
    tower(m,shoulder,terrace,61,103.4,AIR,"899dab",STEEL,9)
    m.prism([(48,21.77),(85.22,-13.5),(88.47,-8.92),(88.47,21.77)],
            26.8,111.42,glass("62849b"),"d9dedb",bottom=True)
    skin=rectangle(7.83,.04,51.84,43.04)
    shaft=[(WEST,SOUTH),(EAST_WALL,SOUTH),(EAST_WALL,NORTH_WALL),(WEST,NORTH_WALL)]
    tower(m,skin,shaft,15.1,T-.38,EAST,"878887",SILVER,73,CHARCOAL)
    slope=[(-15.9,-33.47),(41.45,-33.47),(41.45,15.86),(-15.9,15.86)]
    summit=[(-15.9,-19.7),(29.91,-19.7),(29.91,15.86),(-15.9,15.86)]
    tower(m,slope,summit,15,298.6,AIR,"b3c9d3",SILVER,0)
    if m.detail:
        ribbon(m,slope,summit,15,298.6,64,metal("80aab9"),.221,.119)
        for i in range(7):
            x=-12.7+4.85*i
            m.box(x,-18.85,298.58,2.93,1.48,1.6,"97a4ae",top="dce2df")
    summit_roof(m,shaft)
    edge(m)
    if not m.detail:return
    for u in (3,10):
        m.light(-16,u,16,24,"ffd699")
    # Lobby curtain wall, mullions, flared posts and a bronze entry.
    w=m.wall((-15.89,21.21),(-15.89,-31))
    w.panel(25.9,-2,51.8,16.9,warm("427a8a"),.33)
    for i in range(22):
        w.box(1.17+i*2.34,-2,.14,.31,17.5,SILVER,.59)
    for i in range(6):
        q=6+8*i
        m.beam(w.pt(q,-1,1.25),w.pt(q+1.46,16.1,2.4),.62,SILVER,6,1.55)
    w.box(16.9,7.3,24.1,6.88,.83,metal("bc9967"),2.88)
    w.box(16.9,7.16,24.3,6.97,.18,STRIP,2.88)
