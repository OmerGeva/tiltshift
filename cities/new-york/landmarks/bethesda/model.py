"""Bethesda Terrace, Central Park. Two levels of footpaths meet beneath
Terrace Drive. Coordinates follow the fountain and the two city outlines.
"""
from math import cos, sin, pi, tau, hypot
from art import ashlar, pavers, brass, water, spray, lit, metal, washed, rectangle, edges, circle
from details import lamp, bench, archway, roundel, planter

COURT=[(-23,-33.25),(23,-33.25),(23,-20),(25,-11),(25,11),(23,18),(23,25),
       (10,25),(5,27.8),(1,28.37),(-4,27.5),(-9,25),(-23,25),
       (-23,15),(-25,10),(-25,-8),(-23,-19)]
PLACE=dict(name="Bethesda Terrace",at=[-73.97083462,40.7743121],angle=-16.5,
           order=11,group="park",detail=65,replace=[[0,-54.8,30,24],[.36,-92.1,30,20]],area=COURT,
           clear=[[0,-15,47,80],[0,-74,48,52]],anchor=[0,0,10.1],
           cut=[[0,-57.02,46.52,48.56],[0,-92.12,20.12,22.74]],
           roadCut=[[0,-72.48,64,17.8]],view=[0,-11,3.94,19.29,63,-149])
PALE="ecd1a7"
CARVE=ashlar("c39972")
SAND=ashlar("d8b68b")
INK="755749"
BAND="af7859"
TOP="ebd6be"
TILE=pavers("c78266")
FIELD=pavers("c17a65")
BRONZE=brass("467166")
IRON="3b5c54"
PATINA=metal("6a9c89")
GILT=metal("e2ac55")
DARK="293e42"
SEA=water("4b9d98")
FOAM=spray("dffdfa")
# Lower and upper walks above the origin ground plane, in metres.
LO=.34
HI=6.31
N=52


def angel(m):
    # A tiny silhouette in cast bronze. The leading foot and arm lean
    # toward the water. Separate rows of feathers define the trailing edge.
    n=14 if m.detail else 8
    m.ellipsoid(0,0,5.92,.47,.39,.19,BRONZE,n,5)
    m.ellipsoid(.2,-.094,5.89,.22,.24,.13,PATINA,n,4)
    m.beam((.12,.09,6.07),(.18,-.23,6.58),.134,BRONZE,8,.214)
    m.beam((-.12,.1,6.02),(-.15,.19,6.86),.117,BRONZE,8,.19)
    m.ellipsoid(.21,-.37,6.12,.105,.22,.09,BRONZE,8,4)
    # A draped skirt with scalloped folds.
    old=[]
    for j,(z,rx,ry) in enumerate([(6.22,.456,.32),(6.52,.378,.31),(6.93,.289,.26),
                                  (7.17,.239,.18),(7.51,.391,.246),(7.67,.327,.18),(7.71,.125,.117)]):
        ring=[]
        for k in range(n*2):
            t=tau*k/(n*2)
            d=1-.155*(k%2)
            ring.append((rx*d*cos(t)+.04,ry*sin(t)*d+.22-.06*j,
                         z+(.08*sin(4*t) if j==0 else .018*cos(t))))
        if old:
            for i in range(len(old)):
                m.quad(old[i-1],old[i],ring[i],ring[i-1],BRONZE)
        old=ring
    m.ellipsoid(.02,-.173,7.88,.146,.14,.23,BRONZE,n,5)
    m.ellipsoid(.034,-.25,8.047,.183,.167,.227,BRONZE,n,6)
    m.ellipsoid(.03,-.166,8.156,.208,.174,.154,IRON,n,6)
    m.ellipsoid(.076,-.014,8.093,.121,.161,.121,BRONZE,n,4)
    for s in (-1,1):
        elbow=(s*.617,-.289,7.507-.132*s)
        hand=(s*1.01,-.535,7.395-.16*s)
        m.beam((s*.24,-.091,7.602),elbow,.148,BRONZE,8,.088)
        m.beam(elbow,hand,.092,BRONZE,8,.041)
        m.ellipsoid(*hand,.091,.072,.043,BRONZE,7,3)
        path=[(.14,.124,7.432),(.59,.31,7.841),(1.027,.461,7.973),(1.41,.601,8.041),
              (1.94,.731,8.165),(1.49,.78,7.771),(1.103,.658,7.536),(.715,.428,7.481)]
        for i in range(len(path)):
            x,y,z=path[i-1]
            a,b,c=path[i]
            m.tri((s*x,y,z),(s*a,b,c),(s*.862,.36,7.774),BRONZE)
        for j in range(10):
            k=j/9
            m.beam((s*(.258+.671*k),.273+.146*k,7.55+.38*k),
                   (s*(.47+1.427*k),.446+.359*k,7.389+.681*k**1.7),.098,
                   PATINA if j%4==0 else BRONZE,6,.019)
        m.rail([(s*x,y,z) for x,y,z in path[:5]],.049,BRONZE,6)


def fountain(m):
    n=76 if m.detail else 32
    m.column(0,0,-.44,14.53,1.16,SAND,n,cap=SEA)
    m.lathe(0,0,[(14.76,-.51),(14.76,.87),(14.86,.91),(14.85,1.02),(14.1,1.02),(14.04,.73)],TOP,n)
    m.lathe(0,0,[(2.31,.71),(2.21,.85),(1.87,.94),(1.79,1.78),(1.51,1.92),
                   (1.63,2.05),(2.29,2.38),(2.75,2.82),(2.87,3.06),
                   (2.91,3.16),(2.87,3.22),(1.02,3.22),(.74,3.45),
                   (.55,4.12),(.622,4.62),(1.27,4.94),(1.62,5.17),
                   (1.64,5.29),(.46,5.29),(.364,5.54),(.398,5.82)],BRONZE,n)
    for z,r in [(.94,1.86),(1.81,1.82),(3.09,2.9),(5.21,1.62)]:
        m.column(0,0,z,r,.119,PATINA,n,cap=False)
    m.cap(circle(0,0,2.81,n),3.245,SEA)
    m.cap(circle(0,0,1.57,n),5.303,SEA)
    angel(m)
    # Water spills off both bowls and through four lion mouths at the foot.
    for count,r,z,stop in [(24,2.849,3.21,.73),(18,1.58,5.29,3.25)]:
        for j in range(count):
            t=tau*(j+.27)/count
            def stream(k):
                a=r+.52*k+.27*k*sin(j*4.73)
                return (cos(t)*a,sin(t)*a,z+(stop-z)*k*k)
            nseg=6 if m.detail else 3
            if j%2 and not m.detail:continue
            m.rail([stream(i/nseg) for i in range(nseg+1)],.037 if j%3 else .061,FOAM,4)
            m.ellipsoid(*stream(1),.14,.16,.047,FOAM,6,3)
        m.edge(circle(0,0,r,40),z,.046,FOAM,5)
    if not m.detail:return
    for j in range(4):
        t=tau*j/4+pi*.25
        m.ellipsoid(.624*cos(t),.624*sin(t),4.06,.268,.245,.515,BRONZE,9,6)
        m.ellipsoid(.713*cos(t),.713*sin(t),4.62,.194,.221,.24,PATINA,8,6)
        m.ellipsoid(1.803*cos(t),1.803*sin(t),1.427,.241,.271,.34,PATINA,10,5)
        m.rail([((1.94+.14*i)*cos(t),(1.94+.14*i)*sin(t),
                 1.366+.055*i-.0119*i*i) for i in range(11)],.057,FOAM,5)
    for j in range(16):
        t=tau*(j+.5)/16
        if j%4==1:m.light(3.59*cos(t),3.59*sin(t),1.89,3.4,"80ddce")
        m.light(13.56*cos(t),13.56*sin(t),1.23,5.37,"ffdcb0")
    for j in range(97):
        t=tau*j/97
        k=7.29+.822*sin(5*t)+2.63*cos(17*t)+.63*sin(73*t)
        if k>6.48 and j%7!=2:
            m.column(k*cos(t),k*sin(t),.724,.146+.098*sin(t*8)**2,.034,"689275",8)
            if j%5==2:m.ellipsoid(k*cos(t),k*sin(t),.827,.11,.121,.087,"ffacb9",8,4)
    m.light(0,-1.91,6.19,4.8,"ffd596")


def parapet(m,a,b,z,h=.96):
    w=m.wall(a,b)
    length=w.length
    w.box(length*.5,z,length,.51,.21,SAND)
    w.box(length*.5,z+h-.21,length,.56,.21,PALE)
    n=max(1,round(length/2.41))
    if not m.detail:
        w.box(length*.5,z+.2,length,.32,h-.39,CARVE)
    for j in range(n+1):
        s=length*j/n
        w.box(s,z,.42,.53,h,CARVE)
        if j<n and m.detail:
            for k in range(1,6):
                u=s+length*k/(n*6)
                m.column(*w.xy(u),z+.19,.095,h*.36,CARVE,6,.07)
                m.column(*w.xy(u),z+h*.53,.068,h*.276,PALE,6,.131)


def finial(m,x,y,z,h=1.43):
    m.box(x,y,z,.86,.88,h,SAND)
    m.box(x,y,z+h-.19,1,1,.2,PALE)
    m.lathe(x,y,[(.32,z+h),(.43,z+h+.193),(.26,z+h+.36),(.42,z+h+.43),
                  (.46,z+h+.62),(.24,z+h+.77),(.08,z+h+.95)],CARVE,9)
    m.dome(x,y,z+h+.95,.084,.076,PALE,8,4)


def tiles(m):
    # Glazed encaustic panels below the drive. Keeping them separate from
    # the floor makes the three central arches genuinely see-through.
    z=HI-.45
    for i in range(7):
        x=(i-3)*3.2
        for j in range(9):
            y=-53.11-j*3.257
            h=z-.022
            m.cap(rectangle(x,y,2.97,3.02),h,"985738")
            m.cap(rectangle(x,y,2.68,2.76),h-.024,GILT)
            m.cap(rectangle(x,y,1.77,1.77,pi/4),h-.052,"407177")
            m.cap(circle(x,y,.78,8),h-.067,PALE)
            m.cap(circle(x,y,.534,8,pi/8),h-.08,"bd6039")
            m.cap(circle(x,y,.275,8),h-.093,GILT)
        m.box(x+1.5,-66.44,z-.25,.17,29.91,.24,PALE)
    for i in range(10):
        m.box(0,-51.51-i*3.256,z-.26,22.39,.22,.25,GILT)
    for i in range(3):
        for j in range(4):
            x=(i-1)*6.4
            y=-54.6-7.42*j
            m.column(x,y,z-.914,.046,.903,GILT,6)
            m.ellipsoid(x,y,z-.92,.219,.219,.28,lit("fff0b5"),9,5)
            m.light(x,y,z-1.09,6.51,"ffbc60",True)


def screen(m,y,direction,span=7):
    # The arcades are cut through the walls, laid up above the voussoirs.
    w=m.wall((11.2*direction,y),(-11.2*direction,y))
    dx=22.4/span
    r=dx*.421
    z=LO+2.77
    for j in range(span+1):
        x,y0=w.xy(j*dx,-.45)
        m.box(x,y0,LO-.06,.51,.93,HI-LO-.27,CARVE)
        if m.detail:
            m.box(x,y0,LO+.62,.66,.999,.14,PALE)
            for sx in (-.258,.258):
                for dy in (-.478,.478):
                    m.column(x+sx,y0+dy,LO+.64,.083,2.05,SAND,8)
        m.box(x,y0,LO,.69,1.12,.54,SAND)
        m.box(x,y0,z-.33,.78,1.18,.34,PALE)
        if m.detail:
            m.box(x,y0+.58*direction,LO,.24,.37,2.71,SAND)
        if j==span:break
        a=(j+.5)*dx
        archway(w,a,z,r,.286,.92,CARVE,PALE,.05,14 if m.detail else 7)
        for i in range(12):
            def pt(k,h):
                t=pi*k/12
                return w.pt(a+r*cos(t),z+r*sin(t) if h==0 else HI-.38,-.164)
            m.quad(pt(i,0),pt(i+1,0),pt(i+1,1),pt(i,1),SAND)
        if m.detail:
            w.box(a,z+r-.024,.31,.37,.42,PALE,.096)
            if j>0:roundel(w,a-.5*dx,z+1.238,.228,IRON,PALE,.31,.074,12)
    for h,depth,tint in [(-.94,.41,CARVE),(-.63,.93,PALE),(-.37,.64,SAND)]:
        w.box(11.2,HI+h,22.96,depth,.31,tint,.048)


def arcade(m):
    m.box(0,-66.8,LO-.63,22.94,30.54,.63,TILE)
    if m.detail:
        for x in (-10.1,-9.83,-4.71,-4.37,4.37,4.71,9.83,10.1):
            m.box(x,-66.79,LO,.131,30.11,.019,PALE)
        for y in (-53.94,-62.74,-70.84,-79.31):
            m.box(0,y,LO,20.21,.113,.021,PALE)
            m.cap(circle(0,y,1.48,8),LO+.032,TOP)
            m.cap(circle(0,y,1.17,8),LO+.048,BAND)
            m.cap(circle(0,y,.55,8),LO+.073,PALE)
    m.box(0,-66.62,HI-.45,23.71,30.07,.43,"ac6846",top=TILE)
    for s in (-1,1):
        m.box(s*11.5,-66.92,-2.41,.72,30.7,HI+2.24,CARVE)
        m.box(s*17.61,-62.16,-1,12.44,10.7,HI+1,SAND,top=TILE)
        m.box(s*15.39,-92.29,-1,9.74,22.04,HI+1,CARVE,top=TILE)
        m.box(s*22.26,-85.17,-1.59,5.08,8.62,HI+1.33,SAND,top=TILE)
        parapet(m,(s*11.69,-52.03),(s*11.69,-57.52),HI)
        parapet(m,(s*19.94,-82.37),(s*19.94,-103.19),HI)
        parapet(m,(s*10.63,-82.37),(s*10.63,-103.19),HI)
        for y in (-57.83,-65.39):
            finial(m,s*23.08,y,HI)
            if m.detail:lamp(m,s*21.57,y,HI)
        if m.detail:
            for i in range(6):
                y=-54.22-i*4.726
                m.box(s*11.05,y,LO,.74,.76,HI-LO-.43,SAND)
                m.box(s*11.05,y,LO,.98,.91,.41,PALE)
                m.box(s*11.05,y,HI-1.04,.92,.94,.49,PALE)
            for i in range(5):
                m.box(s*17.76,-58.87-i*1.2,HI,10.62,.147,.024,TOP)
        m.box(s*12.11,-54.82,-.14,.96,6.07,HI+.14,SAND)
        finial(m,s*11.27,-51.78,HI)
    parapet(m,(-11.19,-51.81),(11.19,-51.81),HI)
    for x in (-7.29,0,7.29):
        finial(m,x,-51.82,HI,1.09)
    if m.detail:
        tiles(m)
        for i in range(-2,3):
            m.cap(circle(i*3.32,-61.96,1.42,8),HI+.01,TOP)
            m.cap(circle(i*3.32,-61.96,1.14,8),HI+.033,BAND)
            m.cap(circle(i*3.32,-61.96,.66,8),HI+.04,PALE)
        for i in range(-2,3):m.light(4.86*i,-49.71,4.25,8.33,"ffcf92")
    for y,d in [(-51.64,1),(-81.38,-1)]:screen(m,y,d)
    # Wide central stair down from the Mall. The passage continues below
    # the roadway, leaving the pedestrian route and the street independent.
    for s in (-1,1):
        m.box(s*10.29,-92.13,-.6,.77,22.22,HI+.6,PALE)
    m.box(0,-83.35,LO-.48,20.21,4.17,.454,TILE)
    for i in range(36):
        z=LO+(i+1)*(HI-LO)/36
        y=-85.13-i*.5-(i//12)*.25
        m.box(0,y,z-.25,20.16,.51 if i%12 else 1.03,.25,SAND,top=TOP)
        if m.detail:
            for s in (-1,1):
                m.box(4.98*s,y,z,.35,.64,.42,PALE)
    m.box(0,-104.01,5.11,20.24,2.09,HI-5.11,TILE)
    for x in (-5,5):
        m.beam((x,-84.95,LO+.68),(x,-103.55,HI+.56),.21,PALE,6)


def flight(m,s):
    # Twin flights split around a broad landing with a carved stair cheek.
    centre=17.9*s
    m.box(centre,-35.78,-1.62,11.86,5.14,1.62+LO,TILE)
    for section,y in enumerate((-38.31,-48.97)):
        for i in range(17):
            z=LO+(i+1+17*section)*(HI-LO)/34
            m.box(centre,y-(i+.5)*.479,z-.205,10.19,.479,.205,PALE,top=TOP)
            m.box(centre,y-i*.479,z-.096,10.19,.086,.094,TOP)
        landing=y-17*.479
        m.box(centre,landing-1.26,z-.41,10.18,2.513,.409,SAND,top=TOP)
    for x in (12.61*s,23.31*s):
        path=[(-38.21,LO),(-46.45,(LO+HI)*.5),(-48.95,(LO+HI)*.5),(-57.16,HI)]
        for (y,z),(v,h) in zip(path,path[1:]):
            for side in (-.46,.46):
                m.quad((x+side,y,-1.01),(x+side,v,-1.01),(x+side,v,h+1.16),
                       (x+side,y,z+1.16),SAND)
            m.beam((x,y,z+1.1),(x,v,h+1.1),.67,PALE,4)
            m.beam((x,y,z+.58),(x,v,h+.58),.55,CARVE,6)
            if m.detail:
                for i in range(7):
                    f=(i+.5)/7
                    for j in (-1,1):
                        m.ellipsoid(x+j*.46,y+(v-y)*f,z+(h-z)*f+.54,.124,.19,.224,PALE,7,4)
        for y,z in [path[0],(-47.71,(LO+HI)*.5),path[-1]]:
            finial(m,x,y,z)
    for x in [11.71*s,24.01*s]:
        m.box(x,-47.62,-.92,.61,19.79,2.42,SAND)
    if m.detail:
        lamp(m,centre+4.51*s,-36.4,LO+.03)
        m.light(centre,-47.33,6.97,12,"ffe0a7")


def drive(m):
    path=[(-40,-72.5,5.67),(-32,-72.47,6.02),(-24,-72.43,HI),
          (24,-72.43,HI),(32,-72.7,6.033),(40,-73.28,5.74)]
    m.box(0,-72.43,HI-.3,48,18.03,.3,TOP)
    for s in (-1,1):
        m.box(17.51*s,-72.39,-1.04,12.39,14.91,HI+.91,SAND)
    def road(a,b,w,d,h,tint):
        def pt(t,s):return t[0],t[1]+s,t[2]+h
        m.quad(pt(a,w),pt(b,w),pt(b,d),pt(a,d),tint)
    for a,b in zip(path,path[1:]):
        road(a,b,-6.66,6.69,.03,"90969b")
        for s in (-1,1):
            road(a,b,s*6.66,s*9.06,.069,TOP)
            road(a,b,s*5.21,s*6.52,.061,"739f89")
            road(a,b,s*5.06,s*5.24,.068,"f5ecdc")
            if abs(a[0])>25 or abs(b[0])>25:
                m.quad((a[0],a[1]+s*9.06,a[2]+.07),(b[0],b[1]+s*9.06,b[2]+.07),
                       (b[0],b[1]+s*9.06,-1.7),(a[0],a[1]+s*9.06,-1.7),CARVE)
        if m.detail:
            count=round((b[0]-a[0])/3.6)
            def at(k):return tuple(u+(v-u)*k/count for u,v in zip(a,b))
            for j in range(count):road(at(j),at(j+.46),-.112,.112,.055,"f4dd9e")
    if m.detail:
        for j in (-1,1):
            for i in range(11):
                m.box(j*17.5,-78.35+i*1.14,HI+.049,4.14,.629,.02,"fffae8")


def plaza(m):
    with m.drape():
        m.prism(COURT,-.99,.293,TILE,cap=FIELD)
        m.column(0,0,.294,22.69,.034,PALE,64)
        m.column(0,0,.329,22.27,.027,TILE,64)
        if m.detail:
            for j in range(8):
                a=tau*j/8
                m.box(18.16*cos(a),18.16*sin(a),.354,8.11,.21,.022,TOP,a)
            for x in [-22,-21.42,-11.06,-10.42,10.42,11.06,21.42,22]:
                m.box(x,-26.04,.313,.168,13.49,.027,TOP)
            for x in (-11,11):
                m.box(x,-26.64,.326,22.01,.18,.03,TOP)
            for x in (-9,9):
                m.column(x,-30.69,.32,2.17,.046,TOP,12)
                m.column(x,-30.69,.369,1.9,.043,BAND,12)
                m.column(x,-30.69,.414,1.34,.031,TOP,12)
                m.column(x,-30.69,.45,.79,.035,FIELD,12)
                lamp(m,x,-23.14,.329,4.51)
            for s in (-1,1):
                parapet(m,(s*23.01,24.64),(s*10.28,24.64),.29)
                parapet(m,(s*23.01,24.64),(s*23.11,11.32),.29)
                for x in (s*22.82,s*10.22):
                    finial(m,x,24.48,.327,1.16)
                lamp(m,s*20.11,22.84,.29)
                lamp(m,s*23.02,-9.37,.29)
                bench(m,s*21.12,16.72,.31,3.12,-s*pi/2)
                bench(m,s*17.83,22.91,.31,3.87,0)
                planter(m,s*22.72,-24.71,.32,.87)
                planter(m,s*22.69,10.78,.36,.74)
                m.column(s*17.5,-30.62,.29,.093,10.42,PALE,7)
                m.rail([(s*17.45,-30.62,9.57),(s*15.32,-30.62,9.57)],.052,GILT,5)
                for j in range(6):
                    def pt(i,h):
                        return s*(17.31-1.83*i/6),-30.5+.17*sin(i*1.3+h),9.5-4.67*h
                    m.quad(pt(j,0),pt(j+1,0),pt(j+1,1),pt(j,1),"8cbf64")
    # Lower square. The survey sees the road on top of the arcade, so
    # a local terrain cut lets the walk pass below it.
    m.box(0,-42.64,LO-.74,24.72,18.34,.74,TILE)
    m.box(0,-35.31,-.312,46.72,6.27,.63,TILE)
    if m.detail:
        for x in (-11.02,-10.57,10.57,11.02):
            m.box(x,-42.37,LO,.152,18.36,.022,PALE)
        for j in range(3):
            m.box(0,-36.84-j*5.21,LO,21.2,.147,.02,PALE)


def build(m):
    plaza(m)
    fountain(m)
    for s in (-1,1):flight(m,s)
    drive(m)
    arcade(m)
