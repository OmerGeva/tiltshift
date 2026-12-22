"""PATH hall at the World Trade Center. A skylight between two fans of steel ribs."""
from math import pi, cos, sin, sqrt
from art import glass, glow, lit, washed, metal, warm, along

PLACE=dict(name="The Oculus",group="transit",order=9,at=[-74.01140421,40.71153204],
           angle=-38.18,view=[0,0,17,17.94,53,103],replace=[[0,0,76,25]],
           clear=[[0,0,102,27]],detail=87)
WHITE="fffef9"
EDGE=washed("edf8fa")
STONE="dfe6eb"
JOINT="829eae"
SKY=warm("79adbf")


def profile(u,s):
    # The flared roof more than doubles the width of the oval at street level.
    a=abs(u)
    h=1-a*a
    k=sqrt(max(0,h))
    x=53.5*u
    w=7.6+9.21*h
    z=11.81+14.7*k
    return [(x,s*w,0),(x,s*(w+.32),6.43),(x,s*(w+.24),8.3),
            (x,s*(w*.96),8.98+2.7*h),(x,s*(w*.62),9.57+8.36*k),
            (x,s*(2.05+.55*h),z),(x,s*.14,z+.38)]


def build(m):
    n=56 if m.detail else 28
    for s in [-1,1]:
        last=None
        for i in range(n+1):
            u=i*2/n-1
            points=profile(u,s)
            if last:
                for j in range(len(points)-1):
                    m.quad(last[j],points[j],points[j+1],last[j+1],
                           (SKY,WHITE,WHITE,"bdd4dd","bbd2dc",SKY)[j])
            last=points
            x=53.5*u
            fx,fy,fz=points[-2]
            t=1-u*u
            # Broad roots, slim tips, and a narrow gap between adjacent blades.
            tip=(x*1.114,s*(21.12+(1.1+s*.52)*9.18*t+5.6*u*s),fz+14.42+(6.59+s*.45)*t+u*s*4.54)
            start=points[2]
            root=(x,s*2.45,fz-.11)
            main=along(root,tip,.28)
            rim=(x*1.025,s*abs(start[1]),fz-3.18)
            path=[start,points[3],points[4],root,main,tip,rim]
            widths=[.63,.77,.74,.72 if m.detail else 1.04,.67,.113,.48]
            def side(q):
                return [(a+w*q,b,c) for (a,b,c),w in zip(path,widths)]
            left,right=side(-1),side(1)
            for j in range(len(path)):
                k=(j+1)%len(path)
                m.quad(left[j],left[k],right[k],right[j],EDGE if j==3 else WHITE)
            # The long blade's lower edge meets the spring line at a shallow angle.
            for panel in (left,right):
                for a,b,c in [(0,1,6),(1,2,6),(2,3,6),(3,4,6),(4,5,6)]:
                    m.tri(panel[a],panel[b],panel[c],STONE)
            if m.detail:
                m.beam((x,start[1]+s*.76,0),(x,start[1],start[2]),.51,WHITE,5,.77)
                m.beam(points[-1],(x,s*2.5,fz),.12,WHITE,4)
                if not i%4:
                    m.light(x,start[1]+s*2,1.89,14.6,"ffdbad")
        m.rail([profile(2*i/n-1,s)[-2] for i in range(n+1)],.29,EDGE)
        m.rail([profile(2*i/n-1,s)[-1] for i in range(n+1)],.16,WHITE)
    for s in (-1,1):
        m.box(53.49*s,0,0,.26,14.93,6.6,warm("678796"))
        m.box(54.28*s,0,5.67,2.82,15,.97,WHITE)
        m.tri((s*53.56,7.83,6.4),(s*53.56,-7.83,6.4),(s*53.56,0,13.3),STONE)
        if m.detail:
            for i in range(8):m.column(s*53.88,i*1.89-6.615,0,.108,5.63,JOINT,5)
            m.light(54*s,0,5.35,9.18,"ffdea1")
