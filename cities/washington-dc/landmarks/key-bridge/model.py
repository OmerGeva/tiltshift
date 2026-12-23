"""Key Bridge’s five long concrete arches and approach spans."""
from art import pavement, metal, lit, ashlar, turf

PLACE = dict(
    name='Francis Scott Key Bridge',
    at=[-77.06980619, 38.90248588],
    angle=-19.92,
    group='bridge',
    order=63,
    detail=62,
    overpassCut=[[-1, -41, 28.3, 431], [-1, 237, 28.3, 66]],
    roadCut=[[-1, -12, 28, 351]],
    view=[-1.0, 26.0, 14.0, 16.533, 68, 48],
)


stone = "c5b9a3"
cap = "e2d7c1"
side = ashlar("b1a994")
steel = metal("505f5f")
paving = pavement("85898c")
# River piers follow the five main spans. The shorter end spans cross the banks.
stations = [-256,-210,-164,-102,-35,33,100,162,224,254]
heights = [21.13,23.64,25.31,25.58,25.78,25.78,25.58,25.31,23.28,22.34]


def arch(m,a,b,h,t,rise):
    n = 16 if m.detail else 8
    def point(x,s,d):
        # Parabolic centre line. The side faces thicken into the springers.
        z = h+s*(t-h)-4.04-rise*(2*s-1)**2
        return (x,a+s*(b-a),z+d*(1.84+1.18*(2*s-1)**2))
    for u in ([-11.74,-4.59,2.61,9.81] if m.detail else [-11.74,9.81]):
        v = u+1.93
        for j in range(n):
            s,r = j/n,(j+1)/n
            m.quad(point(u,s,0),point(u,r,0),point(u,r,1),point(u,s,1),stone)
            m.quad(point(v,r,0),point(v,s,0),point(v,s,1),point(v,r,1),stone)
            m.quad(point(u,s,1),point(v,s,1),point(v,r,1),point(u,r,1),cap)
            m.quad(point(v,s,0),point(u,s,0),point(u,r,0),point(v,r,0),side)
        for j in range(1,10 if m.detail else 6):
            s = j/(10 if m.detail else 6)
            x,y,z = point(u+.965,s,.77)
            m.box(x,y,z,1.81,1.16,h+(t-h)*s-z-1.1,stone)


def deck(m,a,b,h,t):
    def strip(u,v,z,r,paint):
        m.quad((u,a,h+z),(v,a,h+r),(v,b,t+r),(u,b,t+z),paint)
    strip(-13.67,-13.67,-1.79,0,stone)
    strip(13.67,13.67,0,-1.79,stone)
    strip(13.67,-13.67,-1.79,-1.79,side)
    strip(-10.26,10.26,0,0,paving)
    strip(-.096,.096,.038,.038,"eaca70")
    for sign in (-1,1):
        strip(sign*10.26,sign*13.67,.18,.18,cap)
        strip(sign*10.26,sign*10.26,0,.18,side)
        x = 13.5*sign
        for z in [1.34,.46] if m.detail else [1.11]:
            m.beam((x,a,h+z),(x,b,t+z),.117,steel,4)
        n = max(2,round((b-a)/2.83))
        if m.detail:
            for i in range(n):
                s = i/n
                y = a+(b-a)*s
                z = h+(t-h)*s
                m.box(x,y,z,.18,.19,1.36,steel)
                if i%2:
                    for k in (1,2):
                        u = sign*k*3.42
                        d = .68*(t-h)/(b-a)
                        m.quad((u-.07,y-.68,z+.064-d),(u+.07,y-.68,z+.064-d),
                               (u+.07,y+.68,z+.064+d),(u-.07,y+.68,z+.064+d),"e9e6db")


def post(m,y,z):
    for side in (-1,1):
        x = side*12.83
        if not m.detail:
            m.light(x,y,z+4.14,10.13,"ffc985",True)
            continue
        m.column(x,y,z,.126,3.81,steel,6,.081)
        m.column(x,y,z+3.81,.32,.54,lit("ffdc93"),6,.18)
        m.column(x,y,z+4.35,.26,.21,steel,6,.07)
        m.light(x,y,z+4.14,10.13,"ffc985",True)


def fork(m,sign,x,y,z):
    # Split a six-lane deck into two three-lane approaches. The curb at
    # the far bank follows the slope down to each successive street bed.
    def at(t,u,dz=0):
        return (sign*u*(1-t)+(x+sign*(u-6.84))*t, -256+(y+256)*t,
                21.13+(z-21.13)*t+dz)
    def strip(u,v,d,h,paint):
        m.quad(at(0,u,d),at(1,u,d),at(1,v,h),at(0,v,h),paint)
    strip(0,10.26,0,0,paving)
    strip(10.26,13.67,.18,.18,cap)
    strip(10.26,10.26,0,.18,side)
    strip(13.67,13.67,.18,-9.01,stone)
    strip(0,0,0,-9.01,side)
    strip(0,.14,.045,.045,"edcb69")
    if m.detail:
        m.beam(at(0,13.48,1.33),at(1,13.48,1.33),.113,steel,4)
        for j in range(16):
            m.beam(at(j/16,13.48,.16),at(j/16,13.48,1.33),.094,steel,4)
            if j%2:
                for u in (3.42,6.84):
                    a,b = j/16,(j+.55)/16
                    m.quad(at(a,u,.05),at(b,u,.05),at(b,u+.14,.05),at(a,u+.14,.05),"eee8dd")


def build(m):
    for j,(v,z) in enumerate(zip(stations,heights)):
        if j:
            a,h = stations[j-1],heights[j-1]
            arch(m,a,v,h,z,15.91 if 3<=j<=7 else 5.13)
            deck(m,a,v,h,z)
            post(m,(a+v)/2,(h+z)/2)
        m.box(0,v,-2,25.31,4.82,z+.58,stone)
        for side in (-1,1):
            m.box(side*12.36,v,-2,1.54,5.17,z+2.49,stone,top=cap)
            m.box(side*12.44,v,z-3.19,1.92,5.86,.56,cap)
            if m.detail and 2<=j<=7:
                m.column(side*11.47,v,-2.24,2.63,6.44,"ada18d",10,2.25)
        post(m,v,z+.49)
    fork(m,-1,-24.71,-305.31,18.59)
    fork(m,1,17.11,-295.63,18.49)
    deck(m,254,291,22.34,21.32)
    for x in (-13.27,13.27):
        m.quad((x,254,4),(x,291,4),(x,291,19.53),(x,254,20.55),stone)
    # Illustrative groves on the south bank. The bridge bounds end at the ramp.
    edge = [(-226,-244),(-179,-233),(-111,-206),(-15,-158),(16,-170),
            (100,-184),(119,-179),(159,-187),(228,-217)]
    parkway = [(-234,-306),(-111,-243.4),(-36,-221),(-1,-219),
               (87,-227.1),(151.6,-246.3),(208.4,-281.2),(251.6,-335)]
    def border(x):
        for (u,v),(a,b) in zip(parkway,parkway[1:]):
            if u<=x<=a:
                return v+(b-v)*(x-u)/(a-u)+9
    with m.drape():
        for (x,y),(u,v) in zip(edge,edge[1:]):
            for a,b in zip(parkway,parkway[1:]):
                left,right = max(a[0],x),min(b[0],u)
                if left>=right:
                    continue
                low,high = [(xx,y+(v-y)*(xx-x)/(u-x)-3.17) for xx in (left,right)]
                m.quad((*low,.092),(*high,.092),(right,border(right),.092),
                       (left,border(left),.092),turf("8da866"))
            count = round((u-x)/9)
            for i in range(count):
                f = (i+.27)/count
                cx,cy = x+(u-x)*f,y+(v-y)*f
                if abs(cx)<20:
                    continue
                for k in range(6):
                    if (int(cx)+3*k)%9==0:
                        continue
                    t = (k*17+i*13+count*3)%23
                    bx,by = cx+(t-11)*.33,cy-(8.17+6.3*k+.31*t)
                    if by>border(bx):
                        m.tree(bx,by,.06,10.64+t*.41,"Quercus")
