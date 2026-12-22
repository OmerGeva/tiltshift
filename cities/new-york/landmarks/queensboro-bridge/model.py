"""Ed Koch Queensboro Bridge. Five cantilever and anchor spans.

The chord profiles at the piers and on Roosevelt Island follow the lidar
section. Frames are set out by station along the bridge. Values are metres
above the local vertical datum, including the Manhattan-side market.
"""
from math import sin,cos,pi
from art import glass, warm, metal, ashlar, lit, washed, lit_stone, rectangle
from details import archway
from bridges import girder,Deck,viaduct,sweep

P=(-91.5,208.7,400.8,761.4)
A,B=-231.,903.75
PLACE=dict(name="Queensboro Bridge",group="bridge",order=26,
           at=[-73.95130314,40.75546917],angle=60.28,offset=-.785,
           view=[0,472,56,16.95,64,149],anchor=[0,400.73,109.1],
           detail=524,frame=611,
           # Local survey segment numbers are CSCL PhysicalID * 10 + part.
           replaceWays=[10 * i for i in (
               19423, 19424, 19426, 19427, 19428, 19429, 19430, 19433,
               19434, 19436, 19437, 19438, 19439, 19440, 19441, 19442,
               19443, 19445, 19446, 19447, 19448, 19449, 19450, 19451,
               19454, 19455, 19457, 19458, 19459, 19460, 19461, 19462,
               19463, 19464, 67093, 67095, 67096, 67097, 67098, 67099,
               67100, 67101, 77738, 77740, 77742, 77743, 77744, 77745,
               77746, 78080, 78083, 78084, 78231, 78233, 78234, 78235,
               78484, 78486, 78624, 78625, 78992, 78993, 78995, 78996,
               78997, 78998, 78999, 79000, 79001, 79003, 79004, 79005,
               79006, 91174, 91175, 91181, 91182, 91184, 91321, 91322,
               91324, 91326, 91327, 91328, 91329, 91330, 95545, 95546,
               95547, 95549, 95553, 95555, 95556, 95557, 95558, 95560,
               95561, 95562, 95563, 126296, 126300, 133366, 141057, 142024,
               142466, 142467, 148518, 178220, 178221, 178223, 178224, 178225,
               178228, 178229, 178230, 178231, 178232, 191673, 191674, 191675,
               191676, 191677, 191678, 191679, 191680, 191681, 191682, 198032,
               198033, 198034, 198035, 198036, 198037, 198038, 198041, 198042,
               198043, 198044, 198045, 198046, 198047, 198048, 198054, 198055,
               198056, 198068, 198070, 198071, 198107, 198270, 198297, 198298,
               198302, 200763, 201136, 203391, 204524, 206307, 206819, 206823,
               207208,
           )] + [2037741, 2037742, 2037772, 2062882, 2062883],
           replace=[[0,y,34,8] for y in P]+[[0,947,32,77]],
           clear=[[0,310,27,1199]],outlineCut=[[0,55,33,2078]],
           overpassCut=[[0,318,30,1231],[0,1068,26,124]])
BUFF=metal("d2ad85")
IVORY=washed("edd1aa")
SAND="edd9be"
CROSS=metal("c59872")
DARK="926f59"
BEAM="856655"
ROCK=ashlar("bba487")
RIM=lit_stone("ddc8a7")
GROUND="989da5"
PAVE="dfd6c9"
LAMP=lit("ffd27d")


def z(y):
    if y<94:return 44.21-.0349*(94-y)
    if y>534:return 44.17-.0341*(y-534)
    return 44.21+.31*sin(pi*(y-94)/440)


def arch(m,y,h,depth=8.13,x=10.31):
    # Two battered granite piers and a genuinely open passage.
    w=m.wall((-18,y-depth*.5),(18,y-depth*.5))
    spring=h-11.72
    archway(w,18,spring,6.67,3.86,depth,ROCK,RIM,n=18)
    for s in (-1,1):
        m.prism(rectangle(s*x,y,8.85,depth+1.69),-3.64,h-2.82,ROCK,
                roof=rectangle(s*x,y,7.59,depth+.12))
        for height in (5.42,spring,h-3.74):
            m.box(x*s,y,height,8.55,depth+.83,.92,RIM)
        m.box(x*s,y,h-3.26,8.24,depth+.26,1.21,SAND)
        if not m.detail:continue
        for t in (-1,1):
            m.light(x*s,y+t*(depth*.5+2),spring+1.22,14.16,"ffad61")
            for a in (-1,1):
                m.box(s*x+a*3.15,y+t*(depth*.5+.17),5.94,.56,.35,spring-5.68,RIM)
    m.box(0,y,h-4.56,27.63,depth+.27,2.81,ROCK)
    m.box(0,y,h-2.3,29.24,depth+1.11,.58,RIM)


def finial(m,x,y,h):
    m.box(x,y,h-.83,3.92,4.26,1.37,DARK)
    m.box(x,y,h+.38,4.28,4.59,.78,IVORY)
    if m.detail:
        for i in (-1,1):
            for j in (-1,1):
                a=(x+i*1.42,y+j*1.55,h+1)
                b=(x+i*.91,y+j*.91,h+4.64)
                girder(m,a,b,.29,.35,CROSS)
                m.wire(a,(x-i*.91,y+j*.91,h+4.42),.104,IVORY)
        m.box(x,y,h+4.47,2.71,2.78,.38,CROSS)
    else:m.column(x,y,h+.84,1.2,4,BUFF,5,.88)
    m.lathe(x,y,[(1.12,h+4.76),(.27,h+5.89),(.35,h+6.06),(.791,h+6.78),
                 (.62,h+7.47),(.16,h+7.92),(.085,h+8.83)],BUFF,7)
    m.light(x,y,h+8.78,4.31,"ff7745",True)


def top(y):
    return z(y)+58.32


def pier(m,y):
    h=z(y)
    arch(m,y,h)
    u=top(y)
    for side in (-1,1):
        x=side*9.64
        m.box(x,y,h-1.91,2.43,3.33,u-h+2.17,BUFF)
        m.box(x,y,h-1.96,3.18,2.17,u-h+2.03,IVORY)
        for i in range(7):
            m.box(x,y,h+6.23+i*8.41,3.74,3.77,.67,DARK)
        finial(m,x,y,u)
        m.light(x+side*2.51,y,h+13.95,23.93,"ffac4b")
        m.light(x+side*2.44,y,u-11.29,24.61,"ffcc90")
    m.box(0,y,u-4.55,19.66,2.43,1.08,CROSS)
    m.box(0,y,u-.72,20.86,2.89,.96,IVORY)
    for j in range(7):
        x=-9.67+j*2.758
        girder(m,(x,y,u-4.51),(x+2.757,y,u-.86),.59,.56,BUFF)
        m.wire((x,y,u-.86),(x+2.76,y,u-4.51),.185,IVORY)
    if m.detail:
        for d in (-1,1):
            m.wire((-9.65,y+d*1.21,u+1.33),(9.65,y+d*1.21,u+1.33),.073,DARK)
            for j in range(15):
                x=j*1.224-8.65
                m.wire((x,y+d*1.21,u+.24),(x,y+d*1.21,u+1.32),.048,BUFF)


def upper(y):
    # Each span has two independently rising arms. Above the island the
    # tie span has a level upper chord, with steep shoulders at both ends.
    if y<P[0]:
        return z(y)+11+(top(P[0])-z(y)-11)*((y-A)/(P[0]-A))**2.12
    if y>P[3]:
        return z(y)+11+(top(P[3])-z(y)-11)*((B-y)/(B-P[3]))**2.12
    if P[1]<=y<=P[2]:
        u=min((P[1],P[2]),key=lambda p:abs(p-y))
        return 79.2+(top(u)-79.2)*max(0,1-abs(y-u)/57.1)**1.63
    a,b=(P[0],P[1]) if y<=P[1] else (P[2],P[3])
    t=(y-a)/(b-a)
    low=z(y)+13.77
    return low+max(0,1-2*t)**2.36*(top(a)-low)+max(0,2*t-1)**2.36*(top(b)-low)


def truss(m,a,b,n):
    d=Deck(m,z)
    p=d.point
    # Cantilever compression chords, pin-jointed panels and a lattice on
    # both faces of the bridge. Keep the negative spaces at low detail.
    for j in range(n):
        v=a+(b-a)*j/n
        q=a+(b-a)*(j+1)/n
        t,u=upper(v),upper(q)
        d.slab(0,v,q,27.14,0,1.79,BEAM,GROUND)
        d.slab(0,v,q,18.36,6.41,1.33,CROSS,GROUND)
        if m.detail:
            d.highway(0,v,q,15.81,5,.046)
            d.highway(0,v,q,16.73,4,6.47)
            d.line(0,v,q,.32,SAND,6.54)
        m.box(0,v,z(v)-2.12,27.6,.63,.61,BEAM)
        for s in (-1,1):
            x=9.67*s
            d.slab(11.67*s,v,q,3.92,.212,.26,SAND,"8db6a9" if s==1 else PAVE)
            d.slab(13.39*s,v,q,.24,.93,1.24,BUFF)
            m.wire(p(13.4*s,v,1.57),p(13.4*s,q,1.57),.095,IVORY)
            topa,topb=(x,v,t),(x,q,u)
            girder(m,topa,topb,1.44,1.39,BUFF,IVORY)
            girder(m,p(x,v,5.33),p(x,q,5.33),1.01,1.04,CROSS,IVORY)
            girder(m,p(x,v,.12),topa,.866,1.08,BUFF,SAND)
            if t>u:
                lo,hi=p(x,q,5.37),topa
            else:
                lo,hi=p(x,v,5.37),topb
            girder(m,lo,hi,.91,1.08,CROSS,BUFF)
            if m.detail:
                m.wire((x+s*.79,v,t+.48),(x+s*.79,q,u+.48),.123,SAND)
                m.wire(p(x,v,-.14),p(x,q,-.14),.394,BUFF)
                m.wire(p(x,q,.16),p(x,v,5.84),.163,CROSS)
                m.wire(p(x,v,.16),p(x,q,5.84),.163,BUFF)
                m.wire((x,v+.51,t-.24),(x,q-.51,u-.24),.09,IVORY)
                for k in range(5):
                    y=v+(q-v)*k/5
                    m.wire(p(13.41*s,y,.86),p(13.41*s,y,1.58),.04,CROSS)
                    y2=y+(q-v)/5
                    m.wire((x-.6,y,t+(u-t)*k/5+.79),(x+.6,y2,t+(u-t)*(k+1)/5+.79),.064,IVORY)
                if j%2==0:
                    m.light(x+s*1.76,v,z(v)+5.37,14.62,"ffac4d",True)
            if j%2==0:
                m.light(x,v,t+1.33,6.69,"ffe6ae",True)
            if t-z(v)>17.5:
                # A high diagonal is braced at its midpoint.
                m.wire((x,v,(z(v)+5.37+t)*.5),(x,q,(z(q)+5.37+u)*.5),.236,BUFF)
        m.box(0,v,t-1.14,20.06,.94,1.13,CROSS)
        if m.detail:
            m.wire((-9.17,v,t-.77),(9.17,q,u-.77),.191,BUFF)
            m.wire((9.17,v,t-.77),(-9.17,q,u-.77),.191,BUFF)
            for s in (-1,1):
                girder(m,p(8.99*s,v,6.81),p(8.99*s,q,6.81),.38,.87,IVORY)
                girder(m,p(8.95*s,v,10.92),(s*5.6,v,t-1.91),.58,.44,BUFF)


def ends(m):
    # The anchorages sit outside the two river arms.
    for y in (A,B):
        h=z(y)
        arch(m,y,h,12.1)
        for s in (-1,1):
            x=s*13.89
            m.box(x,y,h-4.42,5.09,11.83,13.18,ROCK)
            m.box(x,y,h+8.48,5.96,12.31,.97,RIM)
            m.box(x,y,h+9.41,4.96,9.31,4.92,RIM)
            m.box(x,y,h+14.28,5.54,9.8,.49,SAND)
            m.prism(rectangle(x,y,5.37,9.52),h+14.69,h+16.33,BEAM,BEAM,
                    rectangle(x,y,2.82,7.13))
            if m.detail:
                w=m.wall((x+2.48*s,y-4.65*s),(x+2.48*s,y+4.65*s))
                for k in range(3):
                    w.arch(1.55+3.1*k,h+10.17,2.21,3.07,warm("645850"),.069)
    # Arcade of the former produce market, under the Manhattan approach.
    m.box(0,948.61,8.2,36.65,83.2,17.32,ROCK,top=SAND)
    for s in (-1,1):
        wall=m.wall((18.34*s,948.61-41.6*s),(18.34*s,948.61+41.6*s))
        wall.box(41.6,24.81,83.22,.41,.55,SAND,.12)
        for j in range(11):
            u=(j+.5)*83.2/11
            wall.arch(u,14.11,6.44,9.1,warm("58595b") if j%3 else glass("57504f"),.14,8)
            if m.detail:
                archway(wall,u,19.97,3.27,.37,.343,RIM,SAND,.45,12)
                wall.panel(u,19.62,6.39,.12,BEAM,.24)
                for offset in (-1.51,0,1.51):
                    wall.panel(u+offset,14.38,.151,7.87,BEAM,.27)
                m.light(*wall.pt(u,18.48,1.2),6.41,"ffc281")
                wall.box(u-3.73,15.61,.48,.55,8.89,RIM,.12)
        m.box(s*17.38,948.37,25.43,.55,83.2,.57,CROSS)


def approaches(m):
    def ramp(samples,w,n=2,posts=(),lamps=()):
        viaduct(m,samples,w,n,posts,lamps,asphalt=GROUND,beam=BEAM,edge=BUFF,concrete=RIM)
    # Manhattan connections. Two roads diverge from the upper deck, and
    # the centre of the lower level settles on the surface west of 1st Ave.
    for s in (-1,1):
        ramp([(s*4.51,B,z(B)+6.4),(s*5.25,930,37.36),(s*10.46,971,35.81),
              (s*13.47,996,34.74),(14.14*s,1027.84,28.71 if s>0 else 32.02)],8.92)
    stations=[(0,B,z(B)),(0,941,30.28),(0,984,28.76),(.37,1028,27.23),
              (.51,1064,24.18),(.67,1098,21.41),(.7,1137,17.96)]
    ramp(stations,18.59,5,[3,4,5])
    for s in (-1,1):
        sweep(m,[(s*11.7 if y<1030 else s*11.9,y,h+.07,4.56) for x,y,h in stations],
              .84,CROSS,PAVE if s<0 else "8ebbae",BUFF,False)
    # Queens. Keep both curving upper routes clear of the lower roadway.
    east=[(0,A,z(A)),(0,-305,32.41),(0,-402,28.76),(0,-489,25.86),
          (0,-577,22.65),(0,-621,21.13),(0,-682,18.61),(.1,-749,16.4),
          (.35,-810,14.48),(.96,-865,12.27),(1,-914,9.66),(1,-996,6.68)]
    ramp(east,18.71,5,range(1,10))
    for s in (-1,1):
        sweep(m,[(x+s*11.45,y,h+.09,4.08) for x,y,h in east],.77,CROSS,
                PAVE if s<0 else "92c2ad",BUFF,False)
        for x,y,h in east[1:-2]:
            m.box(x,y,h-1.93,25.36,2.78,.67,BEAM)
            m.box(x+8.9*s,y,0,1.04,1.59,h-1.81,CROSS)
    # Queens Plaza. Follow the measured exit bend and the two incoming
    # paths. The lower roadway continues below their split.
    ramp([(-4.5,A,z(A)+6.4),(-4.6,-315,38.6),(-4.7,-437,34.1),
          (-5.3,-562.4,29.9),(-11.4,-626.3,27.7),(-17.2,-678.4,26),
          (-17.3,-703.9,25),(-15.9,-814.3,20.2),(-16.5,-819,20),
          (-18,-825.4,19.7),(-19.9,-829.3,19.4),(-23.8,-834.5,19),
          (-27.1,-837.3,18.8),(-33.9,-841.3,18.4),(-40.1,-842.2,18.1)],8.9,2,[5,7,12])
    ramp([(4.5,A,z(A)+6.4),(4.5,-315,38.6),(4.4,-437,34.1),(4.3,-608.9,28.8)],8.9)
    ramp([(4.3,-608.9,28.8),(5.4,-640.4,27.8),(5,-705.6,25.5),
          (5.9,-816.3,21.6),(5.1,-836,20.9),(0,-849.9,20.5)],6.7,1)
    ramp([(4.3,-608.9,28.8),(-1.3,-631.5,28.7),(-4.5,-704.4,28.6),
          (-5.3,-815.7,27.7),(-5.9,-836,27.1),(-11.9,-851.7,26.5)],5.9,1)


def build(m):
    knots=(A,*P,B)
    for a,b,n in zip(knots,knots[1:],(8,16,12,20,8)):
        truss(m,a,b,n)
    for y in P:
        pier(m,y)
    ends(m)
    approaches(m)
