"""The Public Garden. Foot bridge, willows, swan boats and their landing.
The X axis follows the promenade from the Washington statue to Charles Street.
"""
from math import sin, cos, pi, sqrt, tau
from art import rectangle, circle, metal, brass, ceramic, warm, glass, washed, lit, ashlar, shingle
from details import bench, lamp, planter, willow, jet, shrub
from bridges import sweep
from lettering import sign

PARK = [
    (-132.57,-187.59), (112.18,-206.31), (114.98,-205.89), (118.41,-202.76), (120.01,-198.01),
    (102.42,175.92), (101.27,181.31), (97.58,185.28), (93.34,186.84), (-127.81,198.12),
    (-131.49,197.29), (-133.82,194.88), (-134.85,190.77),
]
PLACE=dict(area=PARK,name="Boston Public Garden",at=[-71.06991354,42.35411679],angle=19.71757,
           group="park",order=3,replace=[[17.24,-18.3,10,9]],roadCut=[[0,0,40,6.92]],
           clear=[[0,0,40,8.12],[17.24,-18.3,11.4,9.3],
                  [-24.6,-17.1,9,11],[18,12.5,9,12],[-22,30,11,12]],
           detail=77,view=[.71,-7.7,2.7,19.03,58,-45],frame=533)
IRON="385856"
PALE="e4e3d7"
STONE=ashlar("d2c5af")
LIME="f1e6ce"
PAVING="cab9a5"
RAIL=metal("dae4de")
TEAL="367875"
MINT="55b893"
RUBY="d64d36"
SEAT="e89147"
COAL="304c50"
GOLD=brass("ebc774")
FEATHER=ceramic("fffdf5")
WHITE="f6f6f1"
WARM=lit("fff5c6")


def bridge(m):
    def rise(x):return .47+3.15*(1-(x/20.67)**2)
    xs=[-20.63,-18.21,-15,-11.7,-8.02,-4,0,3.79,7.26,10.9,14.61,17.97,20.62]
    sweep(m,[(x,0,rise(x),4.61) for x in xs],.429,"acb4ad",PAVING,False,False,.27)
    for side in (-1,1):
        # Heavy cut-stone supports. Each suspension chain is pulled into
        # the paired granite pylons.
        for u in (-8.02,7.26):
            y=side*2.58
            top=rise(u)
            m.box(u,y,-.61,2.3,2.21,top+.55,STONE)
            m.box(u,y,.47,2.42,2.39,.38,"b6ad99")
            m.box(u,y,top-.38,2.45,2.41,.51,LIME)
            m.prism(rectangle(u,y,1.63,1.54),top,top+3.41,STONE,roof=rectangle(u,y,1.27,1.2))
            for j in (-1,1):
                m.box(u+.64*j,y+.59*side,top+.09,.22,.21,3.54,LIME)
            m.box(u,y,top+3.38,1.68,1.61,.33,LIME)
            m.box(u,y,top+3.71,1.34,1.24,.26,PALE)
            m.lathe(u,y,[(.31,top+3.96),(.28,top+4.26),(.11,top+4.62),(.083,top+6.54),(.27,top+6.73)],RAIL,8)
            m.ellipsoid(u,y,top+6.96,.32,.32,.379,WARM,9,5)
            if m.detail:
                m.light(u,y+side*.4,top+6.82,11.6,"ffd8a3",True)
                m.light(u,y+side*1.22,top+.96,6.4,"ffc585")
        for x in (-14.38,14.31):
            y=side*2.54
            m.box(x,y,-.4,1.27,2.69,3.16,STONE)
            m.box(x,side*2.3,rise(x),1,1.04,1.3,PALE)
            lamp(m,x,side*2.3,rise(x)+1.22,2.33,"f4e8d0")
        y=side*2.18
        points=[(u,y,rise(u)+.17) for u in xs]
        m.rail(points,.118,RAIL,5)
        m.rail([(u,v,w+1.06) for u,v,w in points],.09,RAIL,5)
        if m.detail:
            for j in range(40):
                a=-20.2+j*1.01
                for start in (0,1.06):
                    m.beam((a,y,rise(a)+.17+start),(a+1.01,y,rise(a+1.01)+1.23-start),.036,RAIL,4)
        for start,end in ((-19.8,-8.02),(-8.02,7.26),(7.26,19.8)):
            def p(t):
                u=start+(end-start)*t
                if start<-19:d=1.36+2.2*t
                elif end>19:d=3.56-2.2*t
                else:d=3.56-2.05*4*t*(1-t)
                return u,side*2.43,rise(u)+d
            m.rail([p(j/14) for j in range(15)],.113,PALE,6)
            if m.detail:
                for j in range(1,14):
                    xx,_,z=p(j/14)
                    m.beam((xx,side*2.43,z),(xx,y,rise(xx)+.13),.046,RAIL,4)
        for x in (-19,19):
            m.box(x,0,-.51,3.11,4.48,1.03,"bfaf97")


def boat(m,x,y,z,a):
    """Two green pontoons, six slatted benches and a wheel in the stern."""
    c,s=cos(a),sin(a)
    def p(u,v,h=0):return x+c*u-s*v,y+s*u+c*v,z+h
    def pt(u,v):return p(u,v)[:2]
    def box(u,v,h,w,d,b,col):
        m.box(*p(u,v,h),w,d,b,col,a)
    box(0,0,.375,2.67,6.82,.14,TEAL)
    for u in (-1.17,1.17):
        hull=[pt(u+k,t) for k,t in ((-.37,-3.34),(0,-4.56),(.37,-3.34),(.37,3.28),
                                      (.15,4.04),(0,4.44),(-.15,4.04),(-.37,3.28))]
        m.prism(hull,-.31,z+.477,MINT,cap="76935a")
        m.edge(hull,z+.48,.081,RUBY,5)
    for j in range(6):
        v=-1.65+j*.877
        box(0,v,.664,2.56,.39,.13,SEAT)
        box(0,v-.2,.91,2.52,.093,.41,"db7035")
        if m.detail:
            for i in (-1,1):
                box(i*1.17,v-.21,.432,.058,.073,.95,RUBY)
            box(0,v-.2,1.32,2.58,.09,.062,RUBY)
            box(0,v-.2,1.08,2.53,.11,.044,"c55729")
    m.beam(p(-1.19,3.51,.48),p(1.19,3.51,.48),.072,GOLD,6)
    m.beam(p(-1.17,-3.38,.53),p(1.17,-3.38,.53),.072,GOLD,6)
    m.ellipsoid(*p(0,-3.04,1.06),1.14,1.07,.72,FEATHER,12,7,a)
    for side in (-1,1):
        m.ellipsoid(*p(side*.92,-2.98,1.34),.32,.93,.608,FEATHER,9,5,a)
        if m.detail:
            for i in range(4):
                m.beam(p(.95*side,-3.35,1+i*.119),p(.92*side,-2.16+i*.16,1.55+i*.18),.182,FEATHER,8,.037)
    # The swan looks back, opposite to travel.
    path=[(-3.44,1.19,.41),(-3.87,1.58,.26),(-3.74,1.94,.197),(-3.53,2.22,.152),
          (-3.49,2.58,.137),(-3.62,2.77,.149),(-3.88,2.82,.173),(-4.09,2.73,.18)]
    for (v,h,r),(vv,hh,rr) in zip(path,path[1:]):
        m.beam(p(0,v,h),p(0,vv,hh),r,FEATHER,9,rr)
        m.ellipsoid(*p(0,vv,hh),rr,rr,rr,FEATHER,8,5)
    m.ellipsoid(*p(0,-4.07,2.69),.193,.26,.2,FEATHER,10,6,a)
    m.beam(p(0,-4.22,2.66),p(0,-4.35,2.59),.139,"293e48",7,.08)
    m.beam(p(0,-4.33,2.61),p(0,-4.56,2.43),.103,"f08f31",7,.041)
    for u in (-.177,.177):m.ellipsoid(*p(u,-4.15,2.72),.038,.037,.049,"2a3744",6,4)


def landing(m):
    wall=m.wall((9.02,-7.95),(18.93,-36.86))
    a=wall.angle
    s=12.46
    wall.box(wall.length/2,-.54,wall.length,1.66,1.13,"ad7555",-.72,top="d5bb91")
    wall.box(s,-.56,7.64,8.35,1.2,"63756b",-4.07,top="caad7f")
    for x in range(11):
        m.column(*wall.pt(x*3.03,-.22,.03),.153,1.13,COAL,7)
    wall.box(s,.64,6.55,6.62,2.68,"556853",-4.27)
    wall.box(s,3.21,7.88,7.68,.24,WHITE,-4.27)
    x,y=wall.xy(s,-4.27)
    m.prism(rectangle(x,y,7.97,7.72,a),3.44,4.63,shingle("566361"),roof=rectangle(x,y,3.43,3.55,a))
    m.box(x,y,4.61,3.59,3.66,.24,COAL,a)
    for w in m.walls(rectangle(x,y,6.64,6.65,a)):
        for j in range(3):
            u=1.15+2.16*j
            w.panel(u,1.57,1.76,1.32,WHITE)
            w.panel(u,1.68,1.58,1.09,warm("4f6c70"),.06)
            w.box(u,2.96,2.02,.66,.18,TEAL,.24)
        w.box(.16,.69,.22,.22,2.54,WHITE)
        m.light(*w.xy(3.3,.6),2.59,6.92,"ffbc72")
    wall.box(s,3.09,5.83,.29,.86,WHITE,-.16)
    sign(wall,"SWAN BOATS",s,3.25,.51,TEAL,.012,4.1)
    if m.detail:
        for j in range(4):
            u,v=wall.xy(1.41+9.27*j,-1.14)
            lamp(m,u,v,.61,3.06,COAL)
    # Glints of the green sides double on the water in the mirror pass.
    for i in range(3):
        xx,yy=wall.xy(9.04+3.54*i,4.59)
        boat(m,xx,yy,.12,a+pi)


def build(m):
    bridge(m)
    if not m.detail:
        m.box(17.24,-18.3,-.45,7.72,6.49,4.21,TEAL,.31,top="638876")
        for x,y,h in [(-24.59,-17.05,12),(18.3,12.84,11.07),(-21.77,31,13.11)]:
            m.tree(x,y,.13,h,"elm")
        return
    landing(m)
    boat(m,-4.2,-18,.19,.38)
    boat(m,2.4,24,.18,-.27)
    willow(m,-24.59,-17.05,.28,12.4,2.3)
    willow(m,18.3,12.84,.19,11.07,4.9)
    willow(m,-21.77,31,.28,13.11,.4)
    for x,y,a in [(-23.9,4.4,0),(-20,6.31,.53),(24.2,-4,.4),(26.11,4.01,.05)]:
        planter(m,x,y,.34,.57,"89705b","67a354","ef8162")
