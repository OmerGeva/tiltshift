"""One57. Staggered waterfalls of blue glass with rolled shoulders."""
from math import cos, sin, pi
from art import rectangle, glass, curtain, metal, window, warm, washed, glow, curved_glass

PLACE=dict(name="One57", group="building",order=43,
           at=[-73.97901648,40.76551499],angle=-29.12,
           replace=[[.4,0,32,40]],view=[-4,-4,182,16.64,65,-18],
           anchor=[-5,0,315],detail=32)
BLUES=[glass(i) for i in ("669bc3","396d95","548db9","5a98c7","366592","235588","86aec8")]
NAVY=curtain("2d5c82")
SILVER=metal("a6c6d6")
ICE=metal("d8e4f2")
COBALT=curtain("336493")
DEEP=curtain("255785")


def spill(m,x,e,y,n,z,h,r,phase=0):
    # Sweep the south wall into the roof around a horizontal axis.
    # The four setback profiles are independent of the glass mosaic.
    count=10 if m.detail else 4
    def arc(i):
        t=pi*.5*i/count
        return y+r-r*cos(t),h-r+r*sin(t)
    def side(u):
        return [(u,v,w) for v,w in [(y,z),(n,z),(n,h)]+[arc(k) for k in range(count,-1,-1)]]
    for u,sign in [(x,-1),(e,1)]:
        v=side(u)
        for j in range(2,len(v)-1):
            a,b=v[j],v[j+1]
            m.tri((u,n,z),a,b,DEEP)
            if j>1:m.beam(a,b,.245,SILVER,5)
        m.tri(v[1],v[-1],v[0],DEEP)
        m.beam((u,y,z),(u,y,h-r),.18,ICE,4)
        if m.detail:
            for i in range(round((n-y)/1.85)):
                a=y+.88+i*1.85
                if a>n-.36:continue
                stop=h-r+(r*r-(y+r-a)**2)**.5 if a<y+r else h
                m.box(u+sign*.035,a,z,.15,.82,stop-.11-z,
                      curtain(("33658a","5186ad","285c8c","366b8f","407798")[(i+phase)%5]))
    m.quad((x,y+r,h),(e,y+r,h),(e,n,h),(x,n,h),SILVER)
    for k in range(count):
        m.quad((x,*arc(k)),(e,*arc(k)),(e,*arc(k+1)),(x,*arc(k+1)),glass("84b0c9"))
    for j,w in enumerate((m.wall((x,y),(e,y)),m.wall((e,n),(x,n)))):
        top=h-r if not j else h
        w.panel(w.length*.5,z,w.length,top-z,COBALT,0)
        if not m.detail:continue
        nx=round((e-x)/1.94)
        step=(e-x)/nx
        ny=round((top-z)/4.08)
        dy=(top-z)/ny
        for k in range(nx):
            u=(k+.5)*step
            for l in range(ny):
                key=(k*21+l*331+phase*7+j*8+l*k*53+l**2*14)%113
                paint=window("50779d") if key<10 else warm("486f90") if key<20 else BLUES[key%7]
                w.panel(u,z+dy*l+.09,step-.066,dy-.12,paint,.081)
            w.box(k*step,z,.062,.19,top-z,SILVER,.114)
            if j==0:
                for a in range(count):
                    m.beam((x+k*step,*arc(a)),(x+k*step,*arc(a+1)),.092,SILVER,4)
            if h>200 and k%3==0:w.box(u,top-.45,step-.1,.3,.41,washed("b5efff"))


def build(m):
    # Ground plan and stepped roof bands in the municipal frame.
    m.box(-10.76,20.64,-1,23.25,30.8,26.9,NAVY,top=SILVER)
    m.box(7.3,-14.3,-1,48.52,21.16,26.9,DEEP,top=SILVER)
    m.box(6.1,.6,-1,10.7,9.6,26.9,NAVY)
    spill(m,-16.8,1.25,-5.6,16.15,0,301.63,9.3)
    spill(m,-16.84,10.96,-13.44,-5.64,25.85,300.6,7.1,2)
    spill(m,11.03,26.64,-19.7,-5.8,25.86,225.3,9.1,3)
    spill(m,26.7,31.56,-24.8,-6.11,25.82,121.17,6.3,4)
    spill(m,-16.88,10.94,-24.82,-13.51,25.89,152.42,8.8,5)
    spill(m,11.05,26.63,-24.81,-19.78,25.87,88.61,4.6,6)
    m.box(-7.73,7.51,301.61,13.27,12.64,8.84,NAVY,top=SILVER)
    # Keep the glass entrance and its rippled pewter canopy legible at street level.
    if m.detail:
        w=m.wall((-16.95,-24.96),(31.61,-24.96))
        for i in range(24):
            w.panel(1.01+2.02*i,1.4,1.86,7.15,warm("547aa3"))
        for i in range(60):
            def canopy(j,back=0):
                return w.pt(9+j*.46,8.73+.63*sin(.56*j),5.22-back)
            m.quad(canopy(i),canopy(i+1),canopy(i+1,5.31),canopy(i,5.31),SILVER)
            m.beam(canopy(i),canopy(i+1),.21,ICE,5)
        for j in range(4):
            m.light(*w.xy(12+7.04*j,2.27),8.11,11,"ffce9a")
        m.box(-7.73,7.51,310.35,12.93,12.27,.12,"53758d")
        for j in range(3):
            m.light(-14+6.2*j,13.5,310.62,4.6,"ff6352",True)
