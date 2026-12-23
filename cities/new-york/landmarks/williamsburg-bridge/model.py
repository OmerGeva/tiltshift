"""The 1903 crossing. Only the centre span hangs from the main cables.
The tracks sit between the inner roadways. Two red paths run above them.
"""
from math import pi,sin,cos
from art import ashlar,metal,lit,washed,lit_stone,rectangle
from bridges import Deck,trestle,girder,suspension,lattice

P=243.84
K=442.2
PLACE=dict(name="Williamsburg Bridge",group="bridge",order=27,angle=68.24,
           at=[-73.97213840,40.71357306],view=[0,12,48,17.52,49,-115],
           anchor=[0,P,106.15],detail=447,frame=616,
           replace=[[0,s*P,39.4,17.35] for s in (-1,1)]+[[0,s*K,50,46] for s in (-1,1)],
           clear=[[0,0,38.26,946]],outlineCut=[[0,53,49,2094]],
           railCut=[[0,47,12,2075]],
           overpassCut=[[0,44,39,2040]],
           # Local survey segment numbers are CSCL PhysicalID * 10 + part.
           replaceWays=[10 * i for i in (
               43633, 43634, 43635, 43636, 43637, 43638, 66145, 66153,
               66154, 66155, 66156, 66158, 66159, 66160, 66161, 66162,
               66163, 66166, 66167, 66168, 66169, 66170, 72552, 72553,
               72554, 72555, 72556, 72565, 72566, 72567, 72568, 72571,
               72572, 72573, 72574, 72575, 78584, 78585, 78586, 78587,
               78588, 78589, 78590, 78591, 78592, 90313, 90314, 129847,
               129848, 130436, 130439, 130455, 130465, 130470, 130523, 130532,
               130535, 130652, 130653, 130812, 130932, 130952, 130970, 131737,
               131740, 131747, 131750, 132135, 132136, 132137, 144956, 144959,
               144962, 144965, 144968, 144969, 144984, 155323, 155324, 155325,
               160695, 160696, 160703, 160756, 160771, 160774, 160776, 163223,
               163224, 163225, 163226, 163230, 175607, 178640, 178641, 178643,
               178644, 178646, 178647, 178650, 178652, 178655, 178656, 178660,
               178661, 179166, 179167, 179172, 179173, 179175, 179176, 179179,
               179180, 179182, 179183, 179185, 179186, 181753, 181754, 181755,
               197960, 200762, 206906, 206908, 206910, 206915, 206918, 206920,
               208019, 208021, 208022, 208023, 208026, 208027, 208030, 208032,
           )])
SEA=metal("719198")
SILVER=metal("a3b3b4")
HIGHLIGHT=washed("bfceca")
BLUE="415c6a"
LINE="b0b4ad"
RAIL="d0d1cc"
GOLD=lit("ffe49b")
RED=metal("c34453")
LACQUER=washed("e85866")
GRANITE=ashlar("a09886")
BLOCK=lit_stone("ccbc9e")
STONE="e6d4b6"
BED="9aa2ab"


def grade(y):
    u=abs(y)
    if u<P:return 43.59-3.89*(u/P)**2
    if u<K:return 39.7-7.66*(u-P)/(K-P)
    if y>0:return 32.04-.02954*(u-K)-.268*max(0,u-1079)
    return 32.04-.02519*(u-K)-.091*max(0,u-951)


def tower(m,y):
    for s in (-1,1):
        x=s*11.26
        m.box(x,y,-3.11,16.51,14.39,10.33,GRANITE)
        m.box(x,y,6.76,16.91,14.87,.87,BLOCK)
        m.prism(rectangle(x,y,16.28,13.76),7.62,8.7,GRANITE,STONE,
                rectangle(x,y,15.51,12.77))
        trestle(m,x,y,8.66,29.68,(13.69,11.32),(14.33,10.19),4,1.44,SEA,SILVER,BLUE)
        # The legs pull together just below the saddle.
        trestle(m,x,y,38.3,62.77,(14.33,10.18),(6.69,7.28),8,1.28,SEA,SILVER,BLUE)
        m.box(x,y,99.49,9.83,10.06,2.83,BLUE)
        m.box(x,y,102.24,10.77,10.53,.79,SILVER)
        for j in (-1,1):
            q=x+j*3.355
            m.box(q,y,103.02,2.49,5.83,.85,SEA)
            m.box(q,y,103.81,1.33,2.97,.62,HIGHLIGHT)
            if m.detail:
                m.light(q,y,104.51,5.3,"ffefc1",True)
                for a in (-1,1):
                    m.box(q,y+a*4.01,97.9,1.74,2.37,4.37,HIGHLIGHT)
        m.box(x,y,38.21,11.5,11.06,.49,BLUE)
        for side in (-1,1):
            m.light(x+s*4.21,y+side*6.51,10.87,21.8,"ffb569")
            m.light(x,y+side*6.43,89.48,25.48,"bde0ff")
    for side in (-1,1):
        v=y+4.79*side
        for j in range(13):
            def node(k):
                return 4.12*cos(pi*k/13),v,21.28+13.59*sin(pi*k/13)
            girder(m,node(j),node(j+1),1.14,.99,SEA)
            if m.detail and j%2:
                m.wire(node(j),(node(j)[0],v,37.74),.207,SILVER)
        m.box(0,v,36.22,25.71,1.43,2.02,SEA)
        m.box(0,y+side*3.86,97.28,29.41,1.61,3.43,SEA)
        for k in range(3):
            z=51.08+15.59*k
            def end(s,i):
                return (s*(4.91+(k+i)*.85),y+side*(4.92-(k+i)*.339),z+i*15.59)
            for s in (-1,1):
                girder(m,end(s,0),end(-s,1),.91,1.06,SEA,HIGHLIGHT)
                if m.detail:
                    u,v1,w=end(s,0)
                    m.wire((u,v1+side*.53,w),(-u,v1+side*.29,w+15.59),.104,SILVER)
    m.box(0,y,100.27,22.31,8.72,1.92,BLUE)
    m.box(0,y,102.15,26.94,9.68,.31,SILVER)
    for side in (-1,1):
        m.box(13.4*side,y,104.43,.25,.26,1.07,SEA)
        m.light(13.4*side,y,105.7,5.72,"ff573e",True)


def suspension_span(m):
    for s in (-1,1):
        for lane in (-1,1):
            def cable(y):
                t=abs(y)/P
                return s*(10.25+t*1.01+lane*(.61+2.75*t)),51.8+50.99*t*t
            suspension(m,cable,lambda y:(s*10.23,grade(y)+10.71),-P,P,80,
                       HIGHLIGHT,.279,LINE,.038,15 if lane==1 else 0,"ffe2ab",pair=True)
            for shore in (-1,1):
                u,z=cable(shore*P)
                m.wire((u,shore*P,z),(s*(12.45+lane*5.18),shore*(K+5.21),30.56),.311,HIGHLIGHT)
    for s in (-1,1):
        y=(K+P)/2
        for x in (-10.24,10.24):
            h=grade(s*y)
            m.box(x,s*y,-1,11.86,15.08,5.32,GRANITE)
            trestle(m,x,s*y,4.23,h-5.48,(8.1,11.4),(6.19,7.31),4,1.31,SEA,SILVER,BLUE,True)
        y=s*K
        m.box(0,y,0,44.18,39.1,29.13,GRANITE)
        m.box(0,y,28.98,44.49,39.42,1.12,BLOCK)
        for x in (-21.22,21.22):
            m.box(x,y,3.26,2.95,41.77,27.99,BLOCK)
            m.box(x,y+s*13.66,21,4.72,12.47,14.27,GRANITE)
            m.box(x,y+s*13.66,35.16,5.47,13.24,.67,STONE)


def pathways(m):
    # Red cantilever paths peel outwards on the Brooklyn end, then
    # converge on Delancey Street above the subway portal.
    for s in (-1,1):
        points=[(s*6.89,y,grade(y)+5.92) for y in (-450,-338,-244,-184,-122,
                -61,0,61,122,184,244,338,437)]
        if s < 0:
            points=[(-21.7,-780,12.6),(-20.9,-638,24.1),(-20.3,-535,35.9),
                    (-18.6,-469,37.9),(-13.3,-462,38.1)]+points
        else:
            points=[(23.9,-994,14.1),(23.8,-926,17.1),(23.6,-783,24.5),
                    (23.3,-640,31.8),(22.6,-533,36.7),(21.2,-470,37.8),
                    (15.2,-463,38.1)]+points
        points+=[(1.2+s*6.2,479,36.9),(1+s*6.4,553,34.65),(.1+s*1.86,575.5,34.1)]
        if s==1:
            points.extend([(0,630,31.6),(.5,745,28.5),(.3,859,25.1),(-.7,936,22.6),
                           (-.4,1007,19.1),(-.5,1088,14.7),(.7,1185,10.2),(2.2,1240,8.1)])
        for a,b in zip(points,points[1:]):
            girder(m,a,b,3.72,.29,"b5aea4",RED)
            if m.detail and s==1:
                def mark(p,q):return p[0]+q,p[1],p[2]+.18
                m.quad(mark(a,-.06),mark(a,.06),mark(b,.06),mark(b,-.06),"ffde95")
            for side in (-1,1):
                def v(p,h):return (p[0]+side*1.76,p[1],p[2]+h)
                m.wire(v(a,1.63),v(b,1.63),.079,LACQUER)
                if not m.detail:continue
                m.wire(v(a,.37),v(b,.37),.144,RED)
                m.wire(v(a,.84),v(b,.84),.063,LACQUER)
                n=max(1,round((b[1]-a[1])/3.7))
                for j in range(n):
                    x,y,z=(u+(t-u)*j/n for u,t in zip(v(a,0),v(b,0)))
                    m.wire((x,y,z),(x,y,z+1.68),.074,RED)
                    if abs(y)<420:
                        m.wire((x,y,z+1.64),(x,y,z+2.66),.042,RED)
                        m.wire((x,y,z+2.66),(x-side*.5,y,z+3.19),.046,RED)
                        for k in (1,2):
                            t=(j+k/3)/n
                            xx,yy,zz=(u+(r-u)*t for u,r in zip(v(a,.18),v(b,.18)))
                            m.wire((xx,yy,zz),(xx,yy,zz+1.39),.04,RED)
                if min(a[1],b[1])>=-338 and b[1]<=437:
                    m.wire(v(a,2.66),v(b,2.66),.044,RED)
            if abs(a[1])>478 and abs(a[0])>14:
                m.column(a[0],a[1],0,.83,a[2]-.139,SEA,7)
    y=4
    m.box(0,y,grade(y)+5.858,11.17,2.54,.31,"b5aea4")
    if m.detail:
        for s in (-1,1):
            m.box(0,y+s*1.2,grade(y)+6,10.74,.12,1.3,RED)


def roadway(m):
    d=Deck(m,grade)
    p=d.point
    def segments(a,b,count):
        return [a+(b-a)*i/count for i in range(count)]
    # Exact panel knots in the main span and shared nodes along the ramps.
    nodes=[-995,-975,-951]+segments(-921,-K,8)+segments(-K,-P,4)
    nodes+=segments(-P,P,16)+segments(P,K,4)+segments(K,1079,12)+[1079,1101]
    for i,(a,b) in enumerate(zip(nodes,nodes[1:])):
        d.slab(0,a,b,37.61,0,1.64,SEA,BED)
        d.line(0,a,b,7.62,BLUE)
        for s in (-1,1):
            x=10.24*s
            for lane in (4.03,10.24,18.47):
                d.slab(s*lane,a,b,.36,.94,1.04,SILVER,RAIL)
            if m.detail:
                d.highway(s*7.13,a,b,5.5,2)
                d.highway(s*14.36,a,b,7.54,2)
                for t in (-1,1):
                    d.line(1.74*s+t*.72,a,b,.161,RAIL,.16)
                if i%2==0 and b<1030 and a>-921:
                    d.arch_light(s*18.54,a,5.7,1.57,-s)
            if a>=-K-.1 and b<=K+.1:
                m.wire(p(x,a,-.28),p(x,b,-.28),.46,BLUE)
                girder(m,p(x,a,10.89),p(x,b,10.89),.794,.681,SEA)
                girder(m,p(x,a,.661),p(x,b,.661),.74,.544,SEA)
                n=round((b-a)/12.2)
                lattice(m,x,grade,a,b,.67,10.83,n,SILVER,.261,True)
                if m.detail:
                    for j in range(n):
                        y=a+(b-a)*j/n
                        m.box(x,y,grade(y)+.69,.451,.653,10.21,SILVER)
                elif i%2==0:
                    m.box(x,a,grade(a),.49,.57,10.94,SEA)
        if a>=-K-.1 and b<=K+.1:
            m.box(0,a,grade(a)+10.47,20.59,.52,.46,SEA)
            if m.detail:
                for j in range(5):
                    y=a+j*(b-a)/5
                    m.box(0,y,grade(y)-2.13,37.64,.49,.67,BLUE)
                m.box(0,a,grade(a)+5.43,20.49,.47,.39,SEA)
                if i%2==0:
                    for s in (-1,1):
                        m.light(*p(7.6*s,a,8.62),9.68,"ffad86",True)
        elif 492<abs(a)<1050:
            h=grade(a)-1.17
            m.box(0,a,h-2.52,37.61,3.67,2.11,BLUE)
            for x in (-13.86,-4.19,4.19,13.86):
                m.box(x,a,0,1.82,2.37,h-1.89,SEA)
                if m.detail:m.box(x,a,h-4.1,2.99,3.71,2.86,SILVER)
    pathways(m)
    # Covered sections where the central tracks leave the open viaduct.
    for y in (-920,1040):
        for x in (-3.79,3.79):
            d.slab(x,y-19,y+19,.32,4.88,4.9,BLUE)
        d.slab(0,y-19,y+19,7.91,4.96,.53,SEA,SILVER)
        for edge in (y-15,y+15):
            m.box(0,edge,grade(edge),7.53,.32,4.53,"17232c")


def build(m):
    roadway(m)
    suspension_span(m)
    for s in (-1,1):tower(m,s*P)
