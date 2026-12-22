"""Arch and colonnade at the Canal Street entrance to the bridge.
The outer sweep is traced from the surveyed footprint of BIN 1087221.
"""
from math import cos,sin,pi,tau,hypot
from art import ashlar,washed,rectangle,lit_stone,metal
from details import archway,roundel,lamp,bench

PLACE=dict(name="Manhattan Bridge Arch",at=[-73.99515723,40.71537123],angle=23.00,
           replace=[[0,4,55.6,42]],clear=[[0,-8,24,9]],order=58,detail=77,
           view=[.21,-1.85,7.11,19.01,67,143],anchor=[0,-8.6,22.35])
G=lit_stone("e2d8c7")
L=washed("f6eddb")
B=ashlar("bdb4aa")
BASE=ashlar("d2c6b3")
SHADOW="b3a298"
BRONZE=metal("77604a")
R=5.49
Z=6.966
X=.26
Y=-8.53


def pillar(m,x,y):
    m.box(x,y,.129,1.785,1.826,1.73,BASE)
    m.box(x,y,1.848,1.978,1.956,.297,L)
    m.column(x,y,2.117,.842,.36,BASE,12,.673)
    m.column(x,y,2.449,.673,7.587,G,12,.555)
    m.lathe(x,y,[(.559,9.887),(.721,10.207),(.664,10.451),(.826,10.51)],L,12)
    m.box(x,y,10.482,1.604,1.581,.389,G)


def arm(m,side):
    path=[(13.496,-5.742),(16.211,-3.146),(18.936,.705),(21.226,4.543),
          (22.922,8.523),(24.166,12.576),(24.762,16.716),(25.224,21.17),(25.515,24.71)]
    pts=[(X+side*x,y) for x,y in path]
    for j,(a,b) in enumerate(zip(pts,pts[1:])):
        w=m.wall(a,b) if side==1 else m.wall(b,a)
        d=w.length
        w.box(d*.5,.11,d+.47,4.17,.389,BASE)
        w.box(d*.5,10.747,d+.611,3.948,.924,G)
        w.box(d*.5,11.676,d+.71,4.418,.291,L)
        w.box(d*.5,11.947,d+.658,3.955,1.11,BASE)
        w.box(d*.5,13.044,d+.776,4.403,.42,L)
        w.box(d*.5,13.401,d+.551,3.921,.603,B)
        if j in (0,len(pts)-2):
            w.box(d*.5,.285,d+.478,3.718,10.461,G)
        else:
            pillar(m,*w.xy(d*.5,-.987))
            w.box(d*.5,.37,d+.432,.819,7.816,BASE,1.182)
            if m.detail:
                w.box(d*.5,.752,2.083,1.051,6.027,B,1.021)
                w.box(d*.5,1.17,1.766,1.281,5.175,G,1.019)
        if m.detail:
            for i in range(6):
                w.box((i+.47)*d/6,12.692,.263,4.374,.335,L)
            for t in (-1,1):
                roundel(w,d*.5,11.198,.261,B,L,t*2.026,.085,10)
    for p in pts[-2:]:
        m.box(*p,1.513,3.536,1.375,8.611,G)
    for s in (-1,1):
        pillar(m,X+side*(25.35+s*1.064),25.48)
    m.box(X+side*25.222,24.23,10.712,4.337,4.452,2.616,G)
    if m.detail:
        for j in (2,5,7):
            x,y=pts[j]
            m.light(x-3*side,y+1.76,4.439,9.741,"ffc462")
        lamp(m,X+side*21.816,21.406,.37,5.376)
        bench(m,X+side*20.56,14.916,.376,3.51,-side*pi*.41)


def build(m):
    for s in (-1,1):
        arm(m,s)
        x=X+s*8.626
        m.box(x,Y,-.742,6.277,8.337,16.759,G)
        m.box(x,Y,-.25,6.31,8.629,1.321,B)
        for k in (-1,1):
            y=Y+k*4.55
            m.box(x,y,.456,3.876,1.176,15.927,BASE)
            m.box(x,y,1.473,4.492,1.436,.661,L)
            m.box(x,y+k*.612,2.456,2.989,.298,12.728,G)
            if m.detail:
                # Heraldic relief suggested in silhouette on each pilaster.
                for q in (-1,1):
                    m.box(x+q*1.711,y+k*.748,2.222,.255,.374,12.872,L)
                    for j in range(9):
                        h=6.416+j*.66
                        m.ellipsoid(x+q*(.89-.39*sin(j*.67)),y+k*.887,h,.325,.266,.486,G,7,4)
                    m.beam((x,y+k*.96,12.64),(x+q*1.234,y+k*1.077,14.707),.335,G,6,.105)
                m.column(x,y+k*.882,4.97,.581,5.261,G,9,.348)
                m.ellipsoid(x,y+k*.871,10.173,.706,.465,1.516,G,9,5)
                m.ellipsoid(x,y+k*.84,11.856,.462,.477,.619,G,8,5)
                m.light(x,y+k*1.967,9.73,11.637,"ffc676")
                m.light(x,y+k*1.423,2.939,6.834,"ffc57c")
        for h,w,d,k,col in [(15.346,24.21,9.146,.451,BASE),(15.771,24.664,9.987,.538,L),
                            (16.291,23.886,8.93,1.971,G),(18.198,25.143,10.476,.801,L),
                            (18.974,23.741,9.039,2.123,BASE),(21.07,24.05,9.673,.613,G)]:
            if s==1:m.box(X,Y,h,w,d,k,col,top=B)
        w=m.wall((X+11.75*s,Y+s*4.257),(X-11.75*s,Y+s*4.257))
        archway(w,11.75,Z,R,.944,4.392,G,L,.576,32)
        for i in range(36):
            def point(k,high):
                a=pi*k/36
                return w.pt(11.75+R*cos(a),15.551 if high else Z+R*sin(a),-.14)
            m.quad(point(i,0),point(i+1,0),point(i+1,1),point(i,1),G)
        if m.detail:
            for i in range(32):
                w.box((i+.5)*23.5/32,17.718,.332,1.363,.451,G,.569)
            w.box(11.75,12.007,1.249,1.47,1.937,L,.258)
            w.box(11.75,19.386,9.235,.518,1.421,B,.365)
            w.box(11.75,19.47,9.016,.487,1.217,G,.46)
            w.box(11.75,20.65,9.465,.574,.235,L,.382)
            for j in (-1,1):
                roundel(w,11.75+j*4.06,13.087,.926,BASE,L,.161,.133)
            m.light(X,Y+4.753*s,12.383,8.69,"ffdb91")
    # Inner soffit and the repeating coffers visible through the arch.
    if m.detail:
        for i in range(25):
            a=pi*(i+.5)/25
            for j in range(5):
                x,z=X+(R-.097)*cos(a),Z+(R-.097)*sin(a)
                m.beam((x,Y-4.06+j*1.611,z),(x,Y-2.486+j*1.611,z),.148,BASE,5)
        for v in (-2,2):m.light(X,Y+v,Z+2.238,8.731,"ffd792")
