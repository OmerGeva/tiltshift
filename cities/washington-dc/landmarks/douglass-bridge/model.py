"""The three white arch spans of the Frederick Douglass Memorial Bridge."""
from art import metal, pavement, washed, lit

PLACE = dict(
    name='Frederick Douglass Memorial Bridge',
    at=[-77.00561444, 38.86847106],
    angle=-27.3,
    group='bridge',
    order=99,
    detail=62,
    roadCut=[[0, 0, 441.9, 37.32]],
    overpassCut=[[0, 0, 442.12, 37.68]],
    view=[0.0, 0.0, 19.7, 16.293, 67, 8.3],
)


white = washed("d3dedf")
shadow = "8998a3"
steel = metal("6d7d85")
cable = "c8caca"
pier = "b8b9b4"
road = pavement("818489")
walk = pavement("c8bca8")
stripe = "f2e9d3"

# Chainage of the abutments and piers in the local bridge frame.
stations = [-220.5,-82.31,82.31,220.5]


def grade(x):
    return 15.51-7.82*(x/220.5)**2


def rib(m,x0,x1,y,top,count):
    # A box section with a deeper web near the springings.
    def point(t,dy=0,dz=0):
        x = x0+t*(x1-x0)
        z = 2.11+(top-2.11)*4*t*(1-t)
        return x,y+dy,z+dz*(2.39+2.18*(2*t-1)**2)
    n = 28 if m.detail else 14
    for k in range(n):
        a,b = k/n,(k+1)/n
        for v in (-1.04,1.04):
            m.quad(point(a,v,-1),point(b,v,-1),point(b,v),point(a,v),white)
        for d,tint in ((0,white),(-1,shadow)):
            m.quad(point(a,-1.04,d),point(b,-1.04,d),point(b,1.04,d),point(a,1.04,d),tint)
    sign = 1 if y>0 else -1
    for j in range(count):
        t = .092+.816*j/(count-1)
        x,_,z = point(t,0,-.87)
        g = grade(x)
        m.wire((x,y,g-.51),(x,y,z),.085,cable)
        m.box(x,y-sign*1.41,g-1.21,.86,3.31,1.26,shadow)
        if m.detail:
            m.box(x,y,g,.72,.66,1.02,white)
            m.box(x,y,z-.81,.47,.53,1.18,steel)


def span(m,a,b,h,t):
    def strip(s,r,u,v,paint):
        m.quad((a,s,h+u),(b,s,t+u),(b,r,t+v),(a,r,h+v),paint)
    strip(-18.66,18.66,-2.11,-2.11,shadow)
    strip(-12.61,12.61,0,0,road)
    strip(-.74,.74,.16,.16,pier)
    for sign in (-1,1):
        d = sign*18.66
        strip(d,d,-2.11,.19,white)
        strip(sign*12.61,d,.2,.2,walk)
        strip(sign*12.61,sign*12.61,0,.61,pier)
        strip(.71*sign,.71*sign,0,.16,pier)
        if m.detail:
            for j in (1,2):
                y = sign*(.68+3.89*j)
                m.quad((a,y-.071,h+.065),((b+a)/2,y-.071,(h+t)/2+.065),
                       ((b+a)/2,y+.071,(h+t)/2+.065),(a,y+.071,h+.065),stripe)
            strip(11.99*sign,12.11*sign,.062,.062,stripe)
            y = 18.44*sign
            for z in (.62,1.33):
                m.beam((a,y,h+z),(b,y,t+z),.086,steel,4)
            for x,z in ((a,h),((a+b)/2,(t+h)/2)):
                m.box(x,y,z,.16,.16,1.36,steel)


def lookout(m,x,y):
    sign = 1 if y>0 else -1
    z = grade(x)
    m.box(x,y,-1.61,14.02,5.78,3.46,pier)
    for s in (-1,1):
        m.beam((x+s*1.21,y,1.43),(x+s*13.4,y,z-1.28),2.32,pier,6,1.67)
    m.box(x,sign*19.74,z-1.19,12.11,5.17,1.48,pier,top=walk)
    deck = [(x-12.72,sign*21.61),(x+12.72,sign*21.61),
            (x+12.72,sign*23.48),(x+4.81,sign*25.26),
            (x-4.81,sign*25.26),(x-12.72,sign*23.48)]
    m.prism(deck,z-1.59,z+.32,white,walk,bottom=True)
    m.rail([(*p,z+1.58) for p in deck[1:]+deck[:1]],.118,steel,4)
    if m.detail:
        for d in range(-10,11,2):
            m.box(x+d,sign*(25.26-max(0,abs(d)-4.81)*.223),z+.32,.18,.16,1.26,steel)
    m.light(x,y,5.22,12.28,"a6c9ed")


def build(m):
    for j,(a,b) in enumerate(zip(stations,stations[1:])):
        n = 16 if j==1 else 14
        for k in range(n):
            u,v = a+(b-a)*k/n,a+(b-a)*(k+1)/n
            if m.detail or k%2==0:
                end = v if m.detail else v+(b-a)/n
                span(m,u,end,grade(u),grade(end))
        for y in (-20.39,20.39):
            rib(m,a,b,y,51.21 if j==1 else 44.17,n)
        for k in range(5):
            x = a+(b-a)*(k+.5)/5
            z = grade(x)
            m.column(x,0,z+.12,.137,6.21,steel,6,.082)
            m.box(x,0,z+6.21,.35,2.82,.21,lit("ffe5b5"))
            m.light(x,0,z+6.22,11.91,"ffcf8f",True)
    for x in stations[1:3]:
        for y in (-20.39,20.39):
            lookout(m,x,y)
    for sign in (-1,1):
        x,u = sign*220.5,sign*267.11
        v = 4.66 if sign<0 else 3.82
        span(m,x,u,grade(x),v)
        m.box(x,0,-1.13,6.82,42.54,grade(x)-.89,pier)
        for y in (-18.36,18.36):
            m.quad((x,y,grade(x)-2.09),(u,y,v-2.09),(u,y,1),(x,y,1),pier)
