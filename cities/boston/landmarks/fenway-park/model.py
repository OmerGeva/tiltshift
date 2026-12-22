"""Fenway Park. Sight lines follow the asymmetric stands around home plate."""
from math import sin, cos, pi, tau, hypot, atan2
from art import along, circle, rectangle, metal, glass, window, glow, lit, washed, warm
from art import seats, display, clay, turf, brick, standing_seam
from details import flag, shrub
from lettering import sign

OUTER=[(-129.4,23.4),(-83.4,-100),(-16.7,-93.2),(-14.8,-98.3),(98.7,-57.6),
       (114.2,-22.2),(108,-5.2),(100,-8),(114.6,.7),(94,56.1),(63,56.1),
       (30,58.8),(30,62.8),(-48,62.5),(-67,56),(-105.7,56),(-127.6,28.9)]
PLACE=dict(name="Fenway Park",group="sport",at=[-71.097236,42.346593],
           order=1,view=[-9,-20,8,17.39,47,36],detail=116,
           replace=[OUTER],clear=[OUTER])

# The ballpark is level, even where the streets around it climb.
Z=1.76
RED="d8504b"
RED2="aa3a3c"
BLUE="415361"
RAIL="28635e"
IRON="3d8879"
DARK="184e4c"
ROOF=standing_seam("6fc0b6")
PEARL="f9f2d7"
FIELD=turf("65a453")
STRIPE=turf("78b459")
DIRT=clay("d69066")
BORDER=clay("b36b51")
WHITE=washed("fff8e8")
BAY=warm("3b5a64")

INNER=[(-46,54.8),(-46,16.4),(-56.4,2.5),(-59.6,-33.1),(-59.6,-40.2),
       (-57.4,-46.7),(-51.5,-52.1),(-45.1,-53.84),(-23,-52.1),(-7.2,-50.2),
       (26.9,-38.6),(47.6,-37.96),(62.94,-32.24),(69.72,-26.77),(70.8,-23.5),(70.25,-18)]
BACK=[(-56,56),(-69,29),(-88,6),(-91,-29),(-91,-45),(-84,-66),
      (-68,-81),(-49,-88),(-22,-85),(-1,-83),(28,-73),(53,-68),
      (81,-58.2),(96.5,-42),(103.2,-29.4),(99,-7.74)]
TURF=[(-54.1,-38.4),(-52.8,-43.7),(-51.4,-46),(-46.8,-48.7),(-43.8,-49.4),(-9.8,-45.4),
      (23.3,-33.6),(44.8,-31.9),(60.9,-26.3),(64.4,-19.6),(44.2,33),(17.6,48.6),
      (-40.3,48.6),(-40,14.4),(-50.9,.9)]


def field(m):
    m.cap(INNER+[(62.5,2.56),(53.6,27),(48.3,38.7),(26.8,51.9),(26.7,54.8)],Z,BORDER)
    m.cap(TURF,Z+.035,FIELD)
    # Parallel diagonal mowing stripes, clipped to the actual fence.
    if m.detail:
        for j in range(-17,18,2):
            poly=TURF
            for x,signum in [(j*5.6,1),((j+1)*5.6,-1)]:
                buf=[]
                for a,b in zip(poly,poly[1:]+poly[:1]):
                    u=(a[0]-a[1]-x)*signum
                    v=(b[0]-b[1]-x)*signum
                    if u>=0:buf.append(a)
                    if u*v<0:buf.append(along(a,b,u/(u-v)))
                poly=buf
            if len(poly)>=3:m.cap(poly,Z+.068,STRIPE)
    x,y=-43.79,-39.45
    # The skinned infield has a curved outer edge, a cutout at every bag
    # and two long straight first and third base lines.
    # Dimensions in the local baseball diamond frame. The rubber is
    # 60 ft 6 in from home, and the foul corners are 310 ft and 302 ft.
    angle=.0134
    def point(u,v):
        return (x+u*cos(angle)-v*sin(angle),y+u*sin(angle)+v*cos(angle))
    def bag(i,j):return point(27.432*i,27.432*j)
    base=point(12.74,12.74)
    rubber=point(13.04,13.04)
    arc=[(rubber[0]+28.96*cos((i/48*130-19.25)*pi/180),rubber[1]+28.96*sin((i/48*130-19.25)*pi/180)) for i in range(49)]
    m.cap(arc+[point(-1.54,27.31),point(-1.41,-.52),point(27.4,-1.77)],Z+.102,DIRT)
    m.cap([point(*p) for p in [(1.51,1.52),(27.04,1.52),(27.04,27.05),(1.51,27.05)]],Z+.126,FIELD)
    for i,(b,c) in enumerate([(1,0),(1,1),(0,1)]):
        m.cap(circle(*bag(b,c),2.79 if i!=1 else 2.37,24),Z+.147,DIRT)
    m.cap(circle(x,y,4.72,30),Z+.158,DIRT)
    m.column(*base,Z+.102,2.754,.289,DIRT,28,1.41)
    for a,b in [((x,y),(-45.3,54.8)),((x,y),(48,-37.59))]:
        w=m.wall(a,b)
        w.box(w.length/2,Z+.17,w.length,.225,.04,WHITE)
    for a,b in [bag(1,0),bag(1,1),bag(0,1)]:
        m.box(a,b,Z+.17,.545,.545,.126,WHITE,angle)
    if not m.detail:
        return
    m.box(*rubber,Z+.405,.216,.83,.05,WHITE,-pi/4)
    m.cap([point(*a)for a in [(0,0),(.41,0),(.61,.2),(.2,.61),(0,.41)]],Z+.226,WHITE)
    for i in (-1,1):
        m.cap(circle(x+6.32*i+1.33,y-6.32*i+1.33,2.18,18),Z+.12,DIRT)
        m.edge(rectangle(x+i*.74,y-i*.74,1.12,2.13,-pi/4),Z+.23,.063,WHITE,4)
    for a,b in [((-48.9,-26.8),(-47.8,-11.6)),((-31.2,-43.44),(-15.8,-41.79))]:
        w=m.wall(a,b)
        w.box(w.length/2,Z+.12,w.length,.61,.02,DIRT)
    for a,b in [(INNER[2],INNER[3]),(INNER[7],INNER[9])]:
        w=m.wall(a,b)
        w.box(w.length*.5,Z+.1,20.61,3.18,1.08,DARK,.13)
        w.box(w.length*.5,Z+1.16,21.2,3.6,.27,PEARL,.03)
        w.box(w.length*.5,Z+1.52,21.2,.44,.59,IRON,-1.52)
    for x,y,a in [(61.73,13.37,.356),(69.1,-6.69,.356)]:
        m.box(x,y,Z-.1,5.74,20.68,.25,FIELD,a)
        for i in (-1,1):
            m.cap(circle(x+sin(a)*i*7.7,y-cos(a)*i*7.7,1.42,12),Z+.18,DIRT)


def section(m,a,b,c,d,z,t,paint,steps=1,cut=False):
    # a,b are at the front of a seating section. c,d are directly behind them.
    def row(p,q):
        return [(*along(u,v,p),q) for u,v in [(a,c),(b,d)]]
    def strip(u,v,p,q,clr):
        left,right=row(u,p)
        x,y=row(v,q)
        m.quad(right,left,x,y,clr)
    if m.detail and steps>1:
        for i in range(steps):
            p=i/steps
            q=(i+1)/steps
            h=z+(t-z)*p
            strip(p,p,h,h+(t-z)/steps,seats(paint))
            strip(p,q,h+(t-z)/steps,h+(t-z)/steps,seats(paint))
        # Radial concrete aisles and stairwells.
        span=max(hypot(b[0]-a[0],b[1]-a[1]),hypot(c[0]-d[0],c[1]-d[1]))
        n=max(1,round(span/10))
        for k in range(n):
            u=k/n
            v=u+min(.18,1.11/span)
            delta=.065+(t-z)/steps
            m.quad((*along(a,b,u),z+delta),(*along(c,d,u),t+delta),(*along(c,d,v),t+delta),
                   (*along(a,b,v),z+delta),"dfcfb3")
            if cut:
                tl=along(c,d,u+.03);tr=along(c,d,min(1,u+3.68/span))
                al,ar=along(a,b,u+.03),along(a,b,min(1,u+3.68/span))
                m.quad((*along(al,tl,.62),z+.62*(t-z)+delta+.04),
                       (*along(ar,tr,.62),z+.62*(t-z)+delta+.04),
                       (*along(ar,tr,.81),z+.81*(t-z)+delta+.04),
                       (*along(al,tl,.81),z+.81*(t-z)+delta+.04),DARK)
    else:
        strip(0,1,z,t,paint)
    for p,q in [(a,c),(b,d)]:
        m.quad((*p,Z),(*q,Z),(*q,t),(*p,z),RAIL)


def stadium(m):
    # Main bowl, upper decks, open press windows and the copper canopies.
    for i,(a,b,c,d) in enumerate(zip(INNER,INNER[1:],BACK,BACK[1:])):
        def edge(f):return along(a,c,f),along(b,d,f)
        def plate(u,v,z,t,body,top=None):
            aa,bb=edge(u)
            cc,dd=edge(v)
            m.prism([bb,aa,cc,dd],z,t,body,cap=top,bottom=True)
        def tier(u,v,z,t,color,n,cut):
            section(m,*edge(u),*edge(v),z,t,color,n,cut)
        m.quad((*a,.1),(*b,.1),(*b,Z+1.76),(*a,Z+1.76),IRON)
        tier(0,.39,Z+1.76,6.85,RED,13,False)
        plate(.39,.446,0,6.88,"6d7d77","d8cdbd")
        tier(.446,.94,7.32,13.48,BLUE if 1<=i<=11 else RED,19,True)
        plate(.94,1,0,14.12,DARK,RAIL)
        plate(.635,.70,14.4,15.33,IRON,PEARL)
        plate(.70,1.08,13.61,15.1,RAIL)
        tier(.70,1.01,15.12,19.39,"be4c44" if 3<i<=7 else IRON,9,False)
        if i<12:
            plate(.75,1.096,19.63,20.46,IRON)
            if 3<=i<=6:
                plate(.844,1.096,20.45,27.16,DARK)
                for z in (20.76,23.66):
                    plate(.815,.87,z,z+2.28,BAY)
                    plate(.792,.855,z+2.27,z+2.73,"5ca28c")
                plate(.745,1.132,26.63,27.65,IRON,standing_seam("abc4c7"))
            else:
                section(m,*edge(.766),*edge(.992),20.54,23.71,RED,7)
                plate(.996,1.1,20.47,24.18,IRON)
                plate(.636,1.128,25.03,25.71,IRON,ROOF)
            if m.detail:
                for aa,bb in [edge(.69),edge(.83)]:
                    m.column(*aa,10.17,.21,15.1,IRON,5)
                    m.beam((*aa,19.46),(*bb,19.46),.14,PEARL)
                media=3<=i<=6
                pitch=27.65 if media else 25.71
                first,last=edge(.795 if media else .673)
                left,right=edge(1.085)
                m.beam((*first,pitch+.09),(*last,pitch+.09),.144,"c3d8c9")
                m.beam((*left,pitch+.08),(*right,pitch+.08),.215,IRON)
                length=hypot(first[0]-last[0],first[1]-last[1])
                bays=max(1,round(length/5.8))
                for k in range(bays):
                    u=k/bays
                    p,q=along(first,last,u),along(left,right,u)
                    m.beam((*p,pitch+.09),(*q,pitch+.09),.079,"85afa7" if media else "439989",4)
                    p0,p1=along(*edge(.705),u),along(*edge(.705),(k+1)/bays)
                    m.beam((*p0,14.27),(*p1,14.27),.129,DARK)
                    m.box(*p0,14.22,.31,.32,5.68,IRON)
                    m.beam((*p0,18.09),(*p1,19.75),.11,IRON)
                    m.beam((*p1,18.09),(*p0,19.75),.11,IRON)
                    if media:
                        g0,g1=along(*edge(.805),u),along(*edge(.805),(k+1)/bays)
                        m.beam((*g0,20.54),(*g0,26.67),.107,IRON,5)
                        m.beam((*g0,22.15),(*g1,22.15),.061,IRON,4)
                    if k%2==0:
                        m.light(*along(p0,p1,.5),18.21,7.27,"ffcb87")
                        vent=along(along(first,last,u+.5/bays),along(left,right,u+.5/bays),.65)
                        m.box(*vent,pitch,1.98,1.47,.367,"bdcece",top="8f9fa3")
                        m.column(*vent,pitch+.367,.55,.13,"667b7e",10)
                for offset in (.22,.48,.74):
                    a0,b0=edge(1.071)
                    pos=along(a0,b0,offset)
                    m.light(*pos,pitch-3.19,9.34,"ffe2b1")
            if i==5:
                w=m.wall(*edge(.745)[::-1])
                w.box(w.length/2,24.27,w.length,.75,3.31,RAIL)
                if m.detail:sign(w,'FENWAY PARK',w.length/2,24.87,1.87,WHITE,.51,w.length*.87)
        else:
            plate(.91,1.03,19.43,20.07,IRON)
    # Bleachers, including the small red seat in right field.
    east=[(27.1,51.9),(47.3,40.78),(61.8,33.12),(70.26,9.14),(77.74,-11.07)]
    back=[(33.4,61.9),(74.2,56.2),(97.6,41.71),(105.83,18.3),(112.1,1.18)]
    for i,(a,b,c,d) in enumerate(zip(east,east[1:],back,back[1:])):
        m.quad((*a,0),(*b,0),(*b,4.74),(*a,4.74),IRON)
        h=17.71
        m.quad((*c,0),(*d,0),(*d,h),(*c,h),RAIL)
        section(m,a,b,c,d,4.74,h,"2d6e62" if i else DARK,37,True)
        m.beam((*c,h),(*d,h),.38,IRON,5)
    # Section 42, row 37. A single red chair in the right-field bleachers.
    red=along(back[2],back[3],.654)
    m.box(red[0]-.47,red[1],17.68,.53,.65,.51,lit("ed483f"),.335)
    for a,b in [((70.25,-18),(53.5,27.1)),((53.5,27.1),(48.3,38.7)),((48.3,38.7),(27,52))]:
        w=m.wall(a,b)
        w.box(w.length/2,.1,w.length,.51,4.04,IRON)
        w.box(w.length/2,4.14,w.length,.72,.21,PEARL)


def monster(m):
    # The hand-operated scoreboard and Monster seats on Lansdowne Street.
    m.box(-9.28,57.49,0,73.42,5.32,11.33+Z,IRON)
    m.box(-9.28,54.8,11.13+Z,73.4,.47,.22,glow("f9d567"))
    m.box(-24.88,54.71,Z+.45,34,.38,5.18,RAIL)
    m.box(-9.28,58.3,11.44+Z,73.47,7.4,.28,RAIL)
    section(m,(-45.7,55.3),(27.2,55.3),(-45.7,61.5),(27.2,61.5),13.53,15.12,IRON,4)
    if m.detail:
        w=m.wall((-45.7,54.49),(27.2,54.49))
        # The hand-operated board uses separate white numerals. This is
        # an opening line-up, with no claim about an actual game's score.
        w.box(21.03,Z+.44,34.2,.33,5.27,"34554e",.06)
        for u in (4.11,9.93,24.64,30.63,38.02):
            w.panel(u,Z+.46,.102,5.24,PEARL,.24)
        for z in (.48,1.89,4.85,5.67):
            w.panel(21.04,Z+z,33.95,.094,PEARL,.24)
        sign(w,"FENWAY PARK",17.21,Z+5.02,.51,PEARL,.308,7.73)
        sign(w,"AMERICAN",31.18,Z+5.02,.51,PEARL,.308,5.89)
        for j,text in enumerate(("BOSTON","AWAY")):
            z=Z+2.14+j*.944
            sign(w,text,6.94,z,.58,PEARL,.34,4.43)
            for i in range(12):
                s=10.77+i*1.6
                w.panel(s,z-.099,1.11,.824,"233c38",.25)
                if i==0 or i>=9:sign(w,"0",s,z+.021,.54,PEARL,.292,.46)
                if j==0:sign(w,"123456789RHE"[i],s,Z+4.19,.54,PEARL,.32,.46)
        for i,line in enumerate(("AT BAT","BALL","STRIKE","OUT")):
            sign(w,line,6.91+i*4.53,Z+1.205,.43,PEARL,.35,2.91)
            for j in range(3 if i==1 else 2):
                w.panel(6.4+j*.57+i*4.53,Z+.694,.31,.31,"1a3834",.272)
        for i in range(4):
            x=31.82+i*1.68
            for j in range(3):w.panel(x,Z+2.36+j*.827,.94,.68,"273c38",.286)
        sign(w,"BOSTON",20.18,Z+7.14,1.43,PEARL,.22,10.97)
        sign(w,"310",3.49,Z+7.96,.95,PEARL,.33,2.62)
        for i in range(4):
            x=42.97+i*6.25
            w.panel(x,Z+2.24,5.33,2.12,RAIL)
            for j in range(5):
                w.panel(x-1.87+j*.94,Z+2.92,.637,.64,"a5c6b0",.097)
        for i in range(9):
            w.panel(4.1+i*7.91,Z+6.21,.043,4.51,"235d53")
        for j in range(30):
            w.box(55.58,Z+1.1+j*.32,.77,.22,.071,"d7c297",.24)
        for t in (-.35,.35):w.box(55.58+t,Z+.84,.094,.24,10.11,"c0aa81",.23)
        for i,x in enumerate((-39.36,-25.91,-10.75,3.36,20.53)):
            width=(9.05,10.04,11.52,9.72,12.08)[i]
            for q in (-1,1):
                m.column(x+q*width*.375,61.24,15.16,.11,6.12,PEARL,6)
                m.beam((x+q*width*.375,61.24,19.59),(x+q*width*.375,62.1,15.13),.076,IRON)
            m.box(x,61.16,18.22,width,.44,3.52,DARK)
            banner=m.wall((x-width/2,60.94),(x+width/2,60.94))
            banner.panel(width*.5,18.46,width-.47,3,("48857b","32575e","548484","205d56","386b5a")[i])
            banner.panel(width*.5,18.57,width-.72,.038,PEARL,.07)
            banner.panel(width*.5,21.31,width-.72,.038,PEARL,.07)
            sign(banner,("BOSTON","1912","FENWAY","BOSTON","PARK")[i],width*.5,19.31,1.28,PEARL,.14,width*.62)
        for i in range(47):
            x=-44.7+i*1.54
            m.column(x,54.85,13.38,.045,1.14,RAIL,4)
            m.box(x,56.01,13.88,1.14,.51,.142,"cfb98c")
        m.box(-9.2,54.84,14.4,73.12,.1,.1,RAIL)
        m.box(-9.2,61.64,14.85,73.14,.15,1.21,RAIL)
        for x in (-42,-27,-13,2,14,23):
            m.light(x,53.76,10.21,11.78,"b5d8cb")
    for x,y in [(-45.49,54.51),(48.51,-37.65)]:
        m.column(x,y,Z,.214,24.37,glow("ffcb3b"),8)
        for i in range(5):
            m.box(x+.52,y,10+3.2*i,1.18,.06,.12,"ffdb44")
        m.column(x+.98,y,10,.073,13.86,glow("ffcb3b"),4)


def scoreboard(m,a,b,z,h,main=False):
    w=m.wall(a,b)
    for f in [.04,.5,.96]:
        p=w.xy(w.length*f,-.72)
        m.column(*p,0,.53,z+h+.44,IRON,6)
    w.box(w.length*.5,z,w.length,1.12,h,IRON)
    w.panel(w.length*.5,z+.67,w.length-1.74,h-1.45,"183b46",.62)
    if not m.detail:return
    if main:
        back=m.wall(b,a)
        back.box(w.length/2,z,w.length*.78,.57,h,DARK,.72)
        sign(back,"FENWAY PARK",w.length*.5,z+h*.772,h*.109,WHITE,1.22,w.length*.48)
        for j,text in enumerate(("BOSTON","RED SOX")):
            sign(back,text,w.length*.5,z+h*(.452-.229*j),h*.151,washed("f85959"),1.22,w.length*.52,.119)
        for i in (.12,.88):
            back.box(w.length*i,z-1,.79,1.26,h+1.93,IRON,1.12)
        w.panel(w.length*.5,z+.87,w.length-2.11,h-1.92,display("21485b"),.73)
        w.panel(w.length*.5,z+h*.23,w.length-3.05,.128,glow("55ced0"),.77)
        sign(w,"BOSTON",w.length/2,z+h*.503,h*.213,display("f6d295"),.85,w.length*.72)
        sign(w,"RED SOX",w.length/2,z+h*.292,h*.141,display("ff7b66"),.85,w.length*.52)
        for i in range(8):
            w.panel(w.length*(.151+.1*i),z+1.575,1.35,.28,display("95c9e6"),.79)
        for i in range(12):w.box(w.length*(i+.52)/12,z+h,.15,.15,1.08,IRON,-.22)
        w.box(w.length*.5,z+h+.93,w.length,.126,.15,IRON,-.22)
    else:
        for i in range(12):
            s=w.length*(i+.88)/12.76
            sign(w,"123456789RHE"[i],s,z+h*.657,h*.092,display("a6d8fc"),.76,w.length*.031)
            for j in range(2):
                w.panel(s,z+h*(.217+.211*j),w.length*.063,h*.164,display("274d54"),.73)
                if i>=9 or i==0:sign(w,"0",s,z+h*(.241+.211*j),h*.104,display("ffe4a3"),.846,.61)
        w.panel(.5*w.length,z+h*.605,w.length*.882,.071,PEARL,.811)
    for j in range(6):
        w.box(w.length*(j+.5)/6,z+h+.41,.82,.45,.57,washed("ffe5a3"))


def lights(m,x,y,z,h,direction):
    a=direction*pi/180
    w=m.wall((x-7.48*cos(a),y-7.48*sin(a)),(x+7.48*cos(a),y+7.48*sin(a)))
    steel="c0d4cd"
    m.light(x,y,z+h+2,13,"fff8ce",True)
    m.light(*w.xy(7.48,16),z+h-23,43,"e3d7ae")
    for j in (-1,1):
        m.beam(w.pt(7.48+2*j,z),w.pt(7.48+1.58*j,z+h),.21,steel,5)
        m.beam(w.pt(7.48+1.58*j,z+h-5),w.pt(7.48+7*j,z+h),.16,steel,5)
    w.box(7.48,z+h,15.41,.76,4.38,"8ca7a3")
    if not m.detail:
        w.panel(7.48,z+h+.28,14.84,3.67,lit("ffefd4"),.5)
        return
    for k in range(6):
        bottom=z+h*k/6
        f=1.55+.39*(1-k/6)
        for j in (-1,1):
            m.beam(w.pt(7.48+j*f,bottom),w.pt(7.48-j*f,bottom+h/6),.105,steel,4)
        m.beam(w.pt(7.48-f,bottom),w.pt(7.48+f,bottom),.13,steel,4)
    for i in range(13):
        for j in range(4):
            u=7.48+1.14*(i-6)
            w.panel(u,z+h+.18+j*1.06,.94,.86,lit("fff7dc"),.47)
    for i in range(4):
        w.box(7.48,z+h+.14+i*1.06,15.51,.91,.11,PEARL,.34)
    for u in (.4,4.11,7.48,10.85,14.54):
        w.box(u,z+h-.74,.29,.69,5.39,"aac0c2",-.43)
    for k in range(3):
        w.box(7.48,z+h+.38+k*1.57,15.35,.33,.175,steel,-.55)
    w.box(7.48,z+h-.28,16.31,2.71,.28,steel,-.91)
    w.box(7.48,z+h+.73,16.31,.094,.126,steel,-2.22)
    for j in range(13):
        w.box(1.09,z+h*j/13,.69,.26,.118,steel,-.03)


def jersey(m):
    w=m.wall(OUTER[0],OUTER[1])
    # The small green steel marquees break up the long brick frontage.
    for i in range(26):
        u=2.61+i*4.92
        for offset in (-1.53,1.53):
            w.box(u+offset,6.47,.22,.31,2.63,"96553e",.15)
        w.box(u,6.44,3.37,.36,.21,PEARL,.17)
        w.box(u,6.73,.106,.26,2.19,"ceb39a",.13)
        w.box(u,7.82,2.91,.21,.093,"beae92",.15)
        w.box(u,9.12,3.34,.37,.16,"874c41",.18)
        w.box(u,1,3.33,.31,2.16,DARK,.12)
        for j in (-1,0,1):w.box(u+j*.88,1,.079,.31,2.61,"528b78",.24)
    for u,g in ((24.6,"A"),(113.34,"D")):
        w.box(u,4.47,17.82,3.41,.32,DARK,1.67)
        w.box(u,4.65,17.84,.69,1.02,IRON,3.28)
        for j in (-1,1):
            w.box(u+7.26*j,0,.21,.23,4.51,IRON,3.1)
            m.beam(w.pt(u+7.26*j,4.88,2.81),w.pt(u+7.26*j,6.05,.23),.079,IRON)
            m.light(*w.xy(u+6.96*j,2.38),4.28,6.37,"ffbc6d")
        sign(w,"GATE "+g,u,4.77,.74,PEARL,3.71,5.82)
    w.box(69.72,9.54,25.02,.43,2.54,DARK,.39)
    w.box(69.72,11.95,25.58,.62,.21,IRON,.43)
    sign(w,"FENWAY PARK",69.72,9.98,1.67,washed("ffe0c3"),.7,19.11)
    # Planter beds, dining terrace and the service stair at the left field end.
    for i in range(9):
        n=27.88-1.71*i
        x,y=-108.71+i*1.62,-14.73+i*.86
        m.box(x,y,10.94,1.36,n,.31,"76614e",-.21)
        m.box(x,y,11.25,1.19,n-.24,.41,("72984a","87ae57","5e8847")[i%3],-.21)
        for j in range(round(n/1.11)):
            d=.81+j*1.11-n*.5
            shrub(m,x+d*.208,y+d*.978,11.51,.479,("70994b","94ae55","64954d")[(j+i)%3],5)
    m.box(-112.41,20.17,10.91,17.91,17.4,.44,"6f9049",.64)
    m.box(-111.5,26.26,11.17,15.3,7.65,4.3,IRON,.64,ROOF)
    for x,y in ((-119.02,17.72),(-116.71,14.56),(-113.65,11.75),(-110.01,14.01),
                (-112.64,17.47),(-115.23,20.39),(-106.51,17.8),(-109.24,20.58)):
        m.column(x,y,11.22,.77,.78,"c6ad84",10)
        m.column(x,y,12,.071,1.53,"bca577",5)
        m.column(x,y,13.48,1.41,.63,"dc3f37",8,.11)
    # Garden terrace follows the rear of the seating bowl.
    rear=[(-70.8,34.1),(-89.46,6.9),(-92.2,-29),(-92.2,-43.86)]
    for a,b in zip(rear,rear[1:]):
        wall=m.wall(a,b)
        width=wall.length
        n=round(width/3.58)
        for z in (14.08,18.52):
            wall.box(width/2,z,width,3.77,.64,IRON,.72)
            wall.box(width/2,z+.81,width,.16,.72,DARK,2.48)
            wall.box(width/2,z+1.52,width,.115,.093,PEARL,2.48)
        for j in range(n):
            u=(j+.5)*width/n
            wall.box(u,10.7,.31,.33,9.28,IRON,1.86)
            wall.box(u,15.21,2.88,.24,2.24,BAY,.5)
            m.beam(wall.pt(u,12.45,1.86),wall.pt(u,14.11,2.61),.15,IRON,4)
            if not j%3:m.light(*wall.xy(u,1.88),17.55,6.86,"ffbc77")


def build(m):
    m.prism(OUTER,0,Z-.06,"9a523f",cap="9c6951")
    field(m)
    # Brick perimeter, Yawkey Way, Jersey Street and the rooftop farm.
    skirt=[OUTER[0],(-84.3,-97),(-49.4,-93.7),(-48.5,-83),(-65.4,-76),
           (-85.1,-48),(-90.4,-30),(-86.7,13.6),(-54.8,54.9),(-65.7,56.16),*OUTER[-2:]]
    m.prism(skirt,0,10.94,brick("b36046"),cap="7e918a")
    m.edge(skirt,10.87,.45,PEARL)
    press=[(-99,-46),(-80.6,-96),(-50,-92),(-49,-87.2),(-67.9,-80.9),(-83.71,-65.4),(-90.46,-44.9)]
    m.prism(press,0,20.46,"22675b",cap="657675")
    for z in (14.33,18.76,20.29):m.edge(press,z,.29,IRON)
    m.prism([(-49,-93),(-14.8,-98.3),(98.74,-57.59),(114.17,-22.21),(107.84,-5.24),
             (96,-9),(87,-50),(37,-62),(-11,-81),(-49,-84)],0,10.55,brick("ac5940"),cap="657a78")
    m.prism([(61.03,24.43),(77.68,-16.11),(100,1.15),(88,28)],0,3.47,DARK)
    if m.detail:
        for wall in m.walls(skirt):
            n=max(1,round(wall.length/4.89))
            if wall.length<4:continue
            for i in range(n):
                u=wall.length*(i+.5)/n
                wall.arch(u,.63,3.26,4.97,glass("5a3332"),.08,6)
                wall.panel(u,6.67,2.61,2.12,BAY)
                wall.panel(u,8.76,3.12,.18,PEARL,.14)
            wall.box(wall.length*.5,5.88,wall.length,.36,.28,PEARL)
        jersey(m)
    if m.detail:
        for w in m.walls(OUTER[:5])[:-1]:
            if w.length<34:continue
            w.box(w.length/2,9.96,w.length,.34,.64,PEARL)
            w.row(max(2,int(w.length/4.13)),6.65,2.45,2.33,BAY)
            for i in range(int(w.length/6)):
                w.arch(i*6+3,.45,4.39,5,"643c3a")
                w.box(i*6+3,5.63,5.1,.34,.34,IRON)
                m.light(*w.xy(i*6+3,.71),4.6,7.7,"cd7d35")
        for w in m.walls(press):
            if w.length<10:continue
            w.row(int(w.length/3.36),15.1,2.47,2.64,BAY)
        facade=m.wall((-14.8,-98.3),(98.74,-57.59))
        for j in range(18):
            u=4.41+j*6.46
            facade.box(u,10.79,4.73,.29,.39,"e3d3c2",-.11)
            facade.box(u,11.24,4.91,3.66,.72,"989f9c",-3.17)
            for s in (-1,1):
                m.column(*facade.xy(u+s,-3.17),11.9,.71,.21,"657475",8)
        for i in range(7):
            u=27.48+i*10.41
            facade.box(u,10.54,.21,.21,5.64,IRON,-.41)
            facade.box(u+1.09,14.41,2.26,.063,1.63,(RED,DARK)[i%2],-.41)
    stadium(m)
    monster(m)
    scoreboard(m,(76.2,53.8),(96.3,41.74),18.63,13.35,True)
    scoreboard(m,(37.45,58.1),(68.33,55.61),17.3,8.47)
    scoreboard(m,(97.46,39.14),(104.17,19.69),18.12,7.17)
    flag(m,27.3,56.3,12.76,23,1.46)
    m.light(87,49.94,23.5,16,"6baca1")
    for x,y in [(-56,-21),(-32,-56),(-62,-56),(38,-37),(-51,22),(53,56)]:
        m.light(x,y,13,33,"e5cebc")
    for args in [(-54.3,53.74,16.54,19.9,47),(-87.24,11.35,25.72,12.65,73),
                 (-87.63,-36.65,25.73,11.63,114),(-38.37,-85.66,25.73,12.74,246),
                 (23.87,-76,25.45,12.56,210),(97.65,-40.83,18.75,18.1,219),
                 (111.2,1.85,17.72,18.05,-76),(16.61,61.25,15.11,20.5,-18)]:
        lights(m,*args)
