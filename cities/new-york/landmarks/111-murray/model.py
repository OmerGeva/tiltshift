"""A gently flared glass shaft with an asymmetric split at its peak."""
from math import cos, sin, tau
from art import curtain, edges, glass, metal, warm, washed
from architecture import fins, mechanical, ribbon

PLACE = dict(name="111 Murray Street", at=[-74.01273671, 40.71544715], angle=-27.973,
             group="tower", order=118, detail=84, view=[0, 0, 145.0, 17.12, 52.0, -26],
             anchor=[0, 0, 240.2], replace=[[-0.13, -0.19, 9, 9]])

SITE = [(-13.4, -12.5), (-6.8, -15.7), (13.3, -15.2), (16.1, 0.2), (16.3, 8.2), (14.8, 10.3), (9.5,
        11.2), (7.9, 15.7), (-15.5, 13.9), (-15.9, 0.0)]


def contour(x,y,n):
    def curved(v):
        return (1 if v>=0 else -1)*abs(v)**.71
    return [(x*curved(cos(tau*i/n)),y*curved(sin(tau*i/n))) for i in range(n)]


def build(m):
    n = 32 if m.detail else 16
    steel = metal("b5c9d4")
    glasswall = curtain("6792ac")
    base = contour(13.6,13.9,n)
    m.prism(SITE,-3,7.5,warm("4d636e"),"80929d")
    for z,h,x,y,levels in [(7.5,149,13.6,13.9,38),(149,193,14.3,14.5,11),
                            (193,224.3,16.4,16.1,8)]:
        roof = contour(x,y,n)
        m.prism(base,z,h,glasswall,"939fa3",roof=roof)
        if m.detail:
            fins(m,base,roof,z,h,steel,.077)
        ribbon(m,base,roof,z,h,levels,"91acbb",.25,.1)
        for s in (-1,1):
            m.quad((s*base[0][0]+s*.15,-1.4,z),(s*base[0][0]+s*.15,1.4,z),
                   (s*x+s*.15,1.4,h),(s*x+s*.15,-1.4,h),glass("375366"))
        base = roof
    # A lower lip on one side and a raised fin at the open seam.
    for j,(a,b) in enumerate(edges(base)):
        def peak(point,i):
            t = tau*i/n
            return *point,235.2+4.8*cos(t)-6.6*i/n
        p,q = peak(a,j),peak(b,j+1)
        m.quad((*a,224.3),(*b,224.3),q,p,glass("96bacb"))
        m.beam(p,q,.2,washed("d5eeff"),4)
    m.beam((16.4,0,224.3),(16.4,0,240),.24,steel,4)
    mechanical(m,0,1,224.3,12,15,4.4,"8a929a")
