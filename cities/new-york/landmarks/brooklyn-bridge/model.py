"""Brooklyn Bridge. The promenade divides around each Gothic centre pier.
Span from NYC DOT. Tower axis and deck heights from the 2017 coastal survey.
+Y points to Manhattan. Heights are in metres above the river datum.
"""
from math import cos,pi,sin,tau
from art import ashlar,lit_stone,metal,warm,lit,glow,washed,rectangle,edges,along
from bridges import Deck,girder,sweep,suspension,lattice
from details import flag,roundel,archway

SPAN=1595.5*.3048
P=SPAN*.5
K=526.88
PLACE=dict(name="Brooklyn Bridge",at=[-73.99634675,40.70568638],angle=43.68,
           group="bridge",order=3,detail=430,view=[0,-91,38,16.63,66,-82],
           anchor=[0,-P,96],frame=540,
           replace=[[0,y,46,25] for y in (P,-P)]+[[0,-600,38,144],[0,560,37,64]],
           clear=[[0,0,35.9,631],[0,556,30,53],[0,-603,31,136]],
           outlineCut=[[0,0,30.8,1054]],
           overpassCut=[[0,0,27,1053],[-.4,-597,27,141],[.2,606,26,107]],
           # Local survey segment numbers are CSCL PhysicalID * 10 + part.
           replaceWays=[10 * i for i in (
               66947, 66948, 66949, 66950, 66951, 66952, 66953, 66955,
               76855, 76856, 76857, 78598, 78599, 78606, 78608, 78609,
               78610, 78611, 78613, 79311, 79312, 90322, 90323, 90324,
               90325, 96196, 96197, 131817, 131818, 131821, 131822, 133533,
               133536, 133538, 133539, 133540, 133542, 133545, 133607, 133609,
               133611, 133613, 133615, 133616, 133618, 133622, 133624, 133625,
               133626, 133628, 143924, 178609, 178610, 178612, 178613, 178615,
               178616, 179212, 179216, 179218, 195187, 199525, 201065, 205905,
               205906, 205907, 205908,
           )])

GRANITE=lit_stone("c6b2a1")
PIER=lit_stone("b6a193")
CAP=lit_stone("d6c3ae")
TRIM="dac6b4"
SAND=washed("fce4bd")
ROOF="99816e"
SHADOW=ashlar("988173")
BEAM="9f6854"
IRON=metal("ba8568")
BOLT="dba97f"
DARK="6d5145"
LINE="906554"
RUST=metal("a37058")
WIRE=washed("c89973")
DOVE=glow("ffebc9")
BED="727781"
WALK="cb9d75"
EDGE="e2d6c4"
CYCLING="719e92"


def grade(y):
    # Crown in the centre with the tangent running into the anchorages.
    run=abs(y)
    if run<P:return 41.33-4.41*(y/P)**2
    if y<-616:return 24.794+(616+y)*.029
    return 36.92-.0325*(run-P)


def lancet(m,y,x):
    r=5.147
    z,peak=59.69,71.58
    n=16 if m.detail else 8
    # A pair of circular segments meet at the point. Weight the ring
    # toward the springing and leave a distinct keystone.
    def edge(s,t,v=0):
        return x+s*(r*(1-t*t)+v*(1-.51*t)),z+(peak-z)*t+v*t
    for s in (-1,1):
        for j in range(n):
            def point(k,d,u=0):
                a,z0=edge(s,k/n,u)
                return a,y+d,z0
            m.quad(point(j,-3.284),point(j,3.284),point(j+1,3.284),point(j+1,-3.284),SHADOW)
            for face in (-1,1):
                d=face*3.28
                a,b=point(j,d),point(j+1,d)
                m.quad(a,b,(b[0],b[1],78.32),(a[0],a[1],78.32),GRANITE)
                if not m.detail:continue
                for edgeoff,width,depth,stone in [(0,.446,.24,TRIM),(.446,.524,.171,PIER),(.974,.214,.31,SAND)]:
                    def p(k,e):return point(k,d+depth*face,e)
                    m.quad(p(j,edgeoff),p(j+1,edgeoff),p(j+1,edgeoff+width),p(j,edgeoff+width),
                           CAP if j%4==2 else stone)
                    m.quad(p(j,edgeoff),point(j,d,edgeoff),point(j+1,d,edgeoff),p(j+1,edgeoff),stone)
        for d in (-3.3,3.3):
            m.box(x+s*r*.992,y+d,z-.451,.78,.916,.879,TRIM)
    for s in (-1,1):
        m.box(x,y+3.43*s,71.62,.81,.501,1.617,SAND)
        if m.detail:
            w=m.wall((x+1.6*s,y+3.283*s),(x-1.6*s,y+3.283*s))
            roundel(w,1.6,74.95,.747,DARK,TRIM,.127,.163,10)
            m.light(x,y+s*2.21,z+4.11,11.67,"ffd594")


def tower(m,y):
    # At high water the footprint is a central spine and three projecting
    # buttresses, leaving four deep vertical recesses.
    m.prism(rectangle(0,y,42.86,7.47),-4,34.28,PIER,roof=rectangle(0,y,39.39,6.67))
    for i in (-1,0,1):
        x=i*15.55
        m.prism(rectangle(x,y,6.284,16.71),-4.27,34.12,GRANITE,roof=rectangle(x,y,5.46,15.36))
        m.box(x,y,31.73,5.8,15.91,.64,TRIM)
        m.box(x,y,32.35,6.234,16.26,.91,PIER)
        m.box(x,y,33.17,6.97,17.16,1.26,CAP)
        m.box(x,y,34.39,7.56,17.84,.411,SAND)
        m.box(x,y,34.79,5.25,6.63,43.57,GRANITE)
        m.prism(rectangle(x,y,5.171,15.87),34.78,59.86,GRANITE,roof=rectangle(x,y,4.4,14.63))
        m.prism(rectangle(x,y,4.39,14.62),59.68,77.61,GRANITE,roof=rectangle(x,y,3.821,13.33))
        for z,w,h,d,tint in [(36.11,5.255,.52,15.91,TRIM),(59.07,4.68,.61,15.04,CAP),
                             (59.68,4.89,.36,15.21,TRIM),(77.326,4.44,.47,14.11,CAP),
                             (77.76,4.81,.39,14.47,SAND),(78.12,5.058,2.6,14.72,PIER),
                             (80.62,5.526,.69,15.19,CAP),(81.27,5.89,.54,15.77,SAND),
                             (81.74,5.524,.98,15.117,GRANITE)]:
            m.box(x,y,z,w,d,h,tint)
        if m.detail:
            for side in (-1,1):
                m.box(x,y+side*7.37,78.7,2.91,.21,1.528,SHADOW)
                m.box(x,y+side*7.48,78.84,2.57,.186,1.23,TRIM)
                for cut,w,d in [(34.76,2.12,8.082),(59.99,1.79,7.38)]:
                    for k in (-1,1):
                        m.beam((x+w*k,y+side*d,cut),(x+k*(w-.235),y+side*(d-.6),59 if cut<40 else 77.34),
                               .117,TRIM,5)
                for z in (42,51,61.6,73):
                    m.light(x,y+side*(9.93 if z<61 else 8.31),z,12.1,"ffd19a")
        # The two inner ropes share the saddle on the centre buttress.
        for s in ([0] if i else [-1,1]):
            px=x+s*1.04
            m.box(px,y,82.68,1.96,11.49,.487,ROOF)
            m.box(px,y,83.08,1.61,10.34,.554,IRON)
            m.box(px,y,83.61,1.283,9.91,.481,TRIM)
    m.box(0,y,33.51,39.09,7.14,1.44,GRANITE)
    m.box(0,y,34.95,38.95,7.23,1.226,TRIM)
    for s in (-1,1):
        # The outer face is wider than the projecting corner piers.
        for z,z1,w,w1 in [(34.8,59.96,3.12,2.316),(59.96,78.32,2.316,1.721)]:
            m.prism(rectangle(s*(17.991+w/2),y,w,6.56),z,z1,PIER,
                    roof=rectangle(s*(17.991+w1/2),y,w1,6.56))
        lancet(m,y,s*7.775)
        m.box(s*19.147,y,77.77,2.854,7.24,3.569,PIER)
        m.box(s*18.81,y,81.256,4.131,7.691,1.432,CAP)
        for z in (7.41,21.42,42,52,61,72):
            if m.detail:m.light(s*(23.09 if z<50 else 22.08),y,z,15.32,"ffcb8e")
    for z,w,d,h,c in [(77.61,39.53,7.17,.681,TRIM),(78.25,39.39,7.58,2.606,CAP),
                      (80.79,40.246,8.262,.661,PIER),(81.43,41.095,9.217,.64,SAND),
                      (82.02,40.635,8.671,.711,CAP)]:
        m.box(0,y,z,w,d,h,c,top=ROOF)
    flag(m,0,y,82.65,11.478,1.479)
    for i in (-1,1):
        if m.detail:
            m.column(i*15.55,y,84.04,.129,.897,DARK,8)
            m.dome(i*15.55,y,84.873,.241,.27,lit("ff6950"),9,4)
            m.light(i*15.55,y,85.026,2.25,"ff5128",True)


def suspension_system(m):
    def main(y,sign,outer):
        t=abs(y)/P
        x=13.481+(15.55-13.481)*t*t if outer else 2.083-1.042*t*t
        return x*sign,46.51+35.116*t*t
    def side(y,sign,outer):
        t=(abs(y)-P)/(K-P)
        x=15.55-3.64*t if outer else 1.041+1.536*t
        return x*sign,81.626-87.29*t+33.79*t*t
    for s in (-1,1):
        for outer in ([True,False] if m.detail else [True]):
            x=s*(13.07 if outer else 2.293)
            def below(y):return x,grade(y)+(3.21 if outer else 3.676)
            def cable(y):
                return main(y,s,outer) if abs(y)<=P else side(y,s,outer)
            suspension(m,cable,below,-P,P,144 if m.detail else 66,WIRE,
                       .272 if m.detail else .681,LINE,.045 if m.detail else .112,24 if outer else 0,"ffe7ba")
            for v in (-1,1):
                # The crisscrossing diagonals distinguish this bridge from
                # its neighbours. They converge on the four cable saddles.
                suspension(m,cable,below,P*v,K*v,79 if m.detail else 44,WIRE,
                           .259 if m.detail else .643,LINE,.045 if m.detail else .111,
                           13 if outer else 0,"ffe7ba")
                start_x=s*(15.55 if outer else 1.31)
                for turn in (-1,1):
                    for j in range(0,25,1 if m.detail else 4):
                        y0=v*(P+turn*7.41)
                        y=v*(P+turn*(36.24+j*4.075))
                        h=79.11-j*.162
                        p=(start_x,y0,h)
                        q=(x,y,grade(y)+3.12)
                        m.wire(p,q,.048 if m.detail else .159,DARK)
                        if m.detail:
                            m.wire(along(p,q,.98),q,.154,IRON)


def pathway(m,d,a,b):
    # Walkway and load-bearing central trusses. The plank walk is set
    # three metres higher than the bike lane and carriageways.
    d.slab(0,a,b,4.33,3.354,.411,DARK,WALK)
    if not m.detail:return
    for s in (-1,1):
        x=s*2.153
        d.slab(x,a,b,.312,3.68,.431,IRON)
        d.slab(x,a,b,.167,4.493,.156,IRON)
        d.line(s*1.914,a,b,.091,EDGE,3.415)
        d.line(s*.349,a,b,.087,"986f50",3.423)
        p=d.point
        lattice(m,x,grade,a,b,.198,3.249,round((b-a)/3.089),BEAM,.166)
        m.wire(p(x,a,3.99),p(x,b,3.99),.055,IRON)
        m.wire(p(x,a,4.19),p(x,b,4.19),.047,IRON)
        n=max(1,round((b-a)/2.18))
        for i in range(n):
            y=a+i*(b-a)/n
            m.wire(p(x,y,3.551),p(x,y,4.471),.073,DARK)


def promenade(m):
    d=Deck(m,grade)
    for side in (-1,1):
        y=P*side
        for i in (-1,1):
            m.box(0,y+i*11.316,grade(y+i*11.316)+2.638,8.632,6.641,.629,IRON,top=WALK)
        for x in (-1,1):
            path=[(x*u,y+v,grade(y+v)+3.327,3.44) for u,v in ((0,-19.52),(4.6,-9.13),
                  (4.61,9.13),(0,19.52))]
            sweep(m,path,.422,DARK,WALK,IRON,False,.19)
    y=[-692,-570,-526,-P-19.47,-P+19.47,-157,-81,0,81,157,P-19.47,P+19.47,K,599,670]
    for a,b in zip(y,y[1:]):
        if not (a<-P<b or a<P<b):
            pathway(m,d,a,b)
    for i in range(-17,18):
        y=i*29.568+2.477
        if abs(abs(y)-P)<19.57:continue
        z=grade(y)
        x=2.067*(-1 if i%2 else 1)
        if m.detail:
            m.column(x,y,z+3.334,.105,4.213,DARK,7,.079)
            m.column(x,y,z+3.357,.211,1.147,RUST,8,.127)
            for side in (-1,1):
                m.wire((x,y,z+6.71),(x+.892*side,y,z+7.263),.054,IRON)
                m.wire((x,y,z+7.263),(x+.936*side,y,z+7.263),.077,DARK)
                m.ellipsoid(x+side*.904,y,z+7.549,.177,.177,.344,lit("fff2d9"),7,5)
                m.column(x+side*.904,y,z+7.797,.202,.24,DARK,6,.035)
        m.light(x,y,z+7.57,8.54,"ffd299",True)


def roadway(m):
    d=Deck(m,grade)
    n=50 if m.detail else 20
    stations=[-K+(2*K*i)/n for i in range(n+1)]
    for a,b in zip(stations,stations[1:]):
        d.slab(0,a,b,26.42,0,1.31,DARK,BED)
        for s in (-1,1):
            d.slab(s*13.067,a,b,.516,.586,1.634,IRON)
            d.slab(s*13.071,a,b,.383,3.365,.409,IRON)
            if m.detail:
                d.slab(s*13.157,a,b,.381,1.072,.251,BOLT)
                d.slab(s*2.125,a,b,.421,.639,.753,IRON)
                d.slab(s*12.872,a,b,1.074,-.959,.967,BEAM)
                d.line(s*13.12,a,b,.447,BOLT,3.43)
        if not m.detail:continue
        d.highway(-7.58,a,b,9.78,3,.061)
        d.highway(8.786,a,b,6.97,2,.061)
        d.line(3.759,a,b,2.532,CYCLING,.055)
        d.slab(5.034,a,b,.184,.599,.638,EDGE)
        for j in range(3):
            y=a+(b-a)*(j+.27)/3
            d.line(3.759,y,y+2.16,.109,EDGE,.122)
            # Deck beams and the cast iron webs immediately below.
            p=d.point
            m.box(0,y,grade(y)-1.997,27.604,.593,.821,BEAM)
            for s in (-1,1):
                m.box(13.114*s,y,grade(y)-1.68,.452,.329,4.95,BEAM)
                m.box(13.114*s,y,grade(y)+3.108,.607,.912,.374,RUST)
        k=max(2,round((b-a)/3.373))
        for s in (-1,1):
            lattice(m,s*13.093,grade,a,b,.474,3.179,k,BEAM,.136,True)
            lattice(m,s*13.308,grade,a,b,-1.748,-.218,k*2,IRON,.091)
        for j in range(2):
            y=a+(b-a)*(.097+j*.5)
            if abs(abs(y)-P)<14:continue
            for side in (-1,1):
                m.light(side*12.31,y,grade(y)+3.003,7.91,"ffc878")
    promenade(m)


def anchorage(m,side):
    y=K*side
    # Four vertical ribs surrounding the cable entrance.
    m.box(-.41,y+side*15.783,-2.6,30.71,32.19,grade(y)+.42,GRANITE)
    for i in (-1,1):
        for x in (i*11.93,i*2.552):
            m.box(x,y+side*5,grade(y)-1.01,.981,10.25,3.626,PIER)
            m.box(x,y+side*5,grade(y)+2.57,1.38,10.53,.354,TRIM)
        for j in (-1,1):
            m.box(i*15.664-.41,y+side*12.39+j*10.418,.2,1.72,4.579,grade(y)-.88,PIER)
            m.box(i*15.664-.41,y+side*12.39+j*10.418,grade(y)-1.79,2.04,5.049,.973,CAP)
        if m.detail:
            w=m.wall((-15.81 if i<0 else 14.93,y+side*15-12*i),(-15.81 if i<0 else 14.93,y+side*15+12*i))
            for j in range(3):
                s=j*6.658+5.441
                w.arch(s,4.5,4.29,11.262,SHADOW,.08)
                w.arch(s,4.79,3.26,10.383,warm("5f5551"),.12)
                w.box(s,10.21,3.46,.27,.36,CAP,.21)
            m.light(i*17.89,y+side*9,20,13.419,"ffc687")


def approach(m):
    south=[(-.8,-683,grade(-683),28),(-.4,-617,grade(-617),27),(0,-K,grade(-K),26.42)]
    north=[(0,K,grade(K),26.42),(.3,563,grade(563),27.1),(.5,666,grade(666),27.4)]
    for s,path in [(-1,south),(1,north)]:
        anchorage(m,s)
        sweep(m,path,1.68,TRIM,BED,IRON,False)
        d=Deck(m,grade)
        for a,b in zip(path,path[1:]):
            if m.detail:
                d.highway(-7.584,a[1],b[1],9.815,3,.082)
                d.highway(8.85,a[1],b[1],6.87,2,.082)
            d.line(3.82,a[1],b[1],2.475,CYCLING,.082)
        # Approaches turn to masonry on either side of the bridge. Keep
        # passages open below the ramp for the intersecting streets.
        if s==1:
            m.box(-.91,571.34,.167,27.92,27.81,23.933,GRANITE)
            m.box(-.91,572.09,23.84,28.91,27.67,.51,CAP)
            for y in (593,648,677):
                for x in (-9,1.1,11.11):
                    m.box(x,y,.625,2.349,3.17,grade(y)-2.21,GRANITE)
                m.box(.49,y,grade(y)-2.8,27.01,4.23,1.26,CAP)
        else:
            for pts in [[(-16.18,-555),(14.91,-555),(14.86,-618),(-15.87,-586)],
                        [(-16.83,-613),(14.6,-646),(14.26,-658),(-16.12,-689)]]:
                m.prism(pts,1.38,grade(sum(p[1] for p in pts)/4)-1.761,GRANITE)
            for j in range(5):
                x=-14.7+j*6.79
                for a in (-587-x,-612-x):
                    m.box(x,a-13.74,8.46,1.87,2.645,grade(a)-9.711,PIER,pi/4)
    sweep(m,[(-7.52,665.89,22.746,12.47),(-7.97,776,19.12,12.588),
             (-8.74,886.132,15.729,10.968)],1.749,TRIM,BED,IRON,False)
    sweep(m,[(1.88,663.86,22.786,6.791),(1.93,826.51,17.591,5.74),
              (1.761,912,14.545,5.19),(1.74,955.87,9.711,5.78)],1.26,TRIM,CYCLING,BOLT,False)
    sweep(m,[(0,667,grade(667)+3.351,4.273),(0,793,21.644,4.484),(.36,902.28,15.92,4.371),
              (.47,955.88,9.744,3.286)],1.12,ROOF,WALK,IRON,False)
    for y in [711,748,791,829,865]:
        for x in (-11,-4.61,.34):
            m.box(x,y,1.2,1.91,2.71,grade(y)-2.407,PIER)
        m.box(-4.71,y,grade(y)-2.797,19.546,3.1,1.111,TRIM)


def build(m):
    roadway(m)
    approach(m)
    for y in (P,-P):tower(m,y)
    suspension_system(m)
