"""Open steel arches, stone towers and the Red Line.
The west piers reflect the eastern foundations at the survey's main span.
The bridge and Charles/MGH share a track cross section at the Boston end.
"""
from math import pi,sin,cos
from art import ashlar,glow,glass,metal,washed,lit,circle,rectangle,edges
from bridges import girder
from transit import red_line, guideway

PLACE=dict(name="Longfellow Bridge",group="bridge",order=14,
           at=[-71.07542147,42.36151041],angle=-5.9,view=[.51,-2,12.8,18.57,69,154],
           frame=729,anchor=[-36,-20,28],detail=247,
           replace=[[0,0,96,57],[277,0,13,48],[-276,0,13,48]],clear=[[0,1,634,35]],
           roadCut=[[-13,0,456,54.4]],overpassCut=[[0,0,643,36.7]],
           railCut=[[-18,.4,606,9]])
# The four tower centers average -35.77 and 38.24 in this local frame.
EAST_PIERS=[38.24,98.00,150.00,195.70,236.50,275.90]
PIERS=[round(2.47-x,2) for x in reversed(EAST_PIERS)]+EAST_PIERS
STONE=ashlar("c7c0b2")
GRAIN=ashlar("e0d8c8")
MOLD="eee3cc"
BASE=ashlar("918d86")
IRON=metal("4e6964")
VERDE="43786d"
BELT="b7a392"
PANEL="808b92"
SAND="d5ccb6"
DECK="747c86"
RAIL="494e54"
EDGE=washed("e6dace")
PANE=glass("2e414a")
BULB=lit("ffde97")


def surface(x):
    u=abs(x)
    if u<84:return 12.682-.00011*u*u
    if u<274:return 11.906-.02964*(u-84)
    return 6.275-(u-274)*(.069 if x<0 else .03)


def block(m,x,y,z,width,depth,h,tint,top=None):
    m.box(x,y,z,width,depth,h,tint,top=top)


def tower(m,x,side):
    south,north=(-21.64,19.93) if x<0 else (-21.42,20.64)
    y=.84+(south if side<0 else north)
    n=16 if m.detail else 10
    h=surface(x)
    m.column(x,y,h-.3,3.97,1.17,STONE,n,3.61)
    m.column(x,y,h+.75,3.27,7.59,GRAIN,n,3.08,phase=pi/n)
    m.column(x,y,20.04,3.33,.45,MOLD,n,3.77)
    m.column(x,y,20.49,3.73,.52,STONE,n)
    m.column(x,y,20.99,3.85,.23,EDGE,n)
    m.column(x,y,21.22,3.12,3.28,STONE,n,2.96,phase=pi/n)
    m.column(x,y,24.43,3.18,.22,MOLD,n)
    m.lathe(x,y,[(3.09,24.61),(2.94,25.28),(2.36,26.1),(.7,27.61),(.34,28.08)],GRAIN,n)
    m.column(x,y,27.97,.41,.35,MOLD,10,.17)
    if m.detail:
        for j in range(8):
            a=pi*j/4
            c,s=cos(a),sin(a)
            def p(r,u=0):return x+r*c-u*s,y+r*s+u*c
            w=m.wall(p(3.1,-1.3),p(3.1,1.3))
            w.arch(1.3,15.97,.56,2.17,PANE,.132,6)
            w.box(1.3,15.78,.82,.29,.22,MOLD,.15)
            w.box(1.3,18.28,.76,.19,.24,MOLD,.132)
            m.box(*p(2.96),21.18,.59,.66,3.71,GRAIN,a)
            cap=m.wall(p(3.04,-1.1),p(3.04,1.1))
            cap.arch(1.1,21.84,.67,1.84,PANE,.31,7)
            cap.box(1.1,21.67,.88,.35,.14,MOLD,.235)
            m.column(*p(3.34),20.95,.216,.46,MOLD,7)
            m.beam((*p(2.86),24.58),(*p(.22),28.07),.088,"a6a49a",5)
            if not j%2:
                m.light(*p(4.42),14.11,11.08,"ffcd80")
                m.light(*p(3.81),21.87,6.73,"ffdca1")
        m.box(x,y-side*3.03,h+.12,1.31,.57,2.31,PANE)
        m.box(x,y-side*3.32,h+2.44,2.06,.66,.25,MOLD)
        # Prow relief. A curved stem, overlapping shields and a curled head.
        y0=.42+side*27.82
        m.prism([(x-3.5,y0-side*2.65),(x,y0+side*.47),(x+3.5,y0-side*2.65)],
                5.26,10.67,STONE)
        for i in range(5):
            u=(i-2)*1.36
            v=y0-side*(.17+abs(u)*.41)
            m.beam((x+u,v-side*.6,8.41),(x+u,v+side*.46,8.41),.71,MOLD,12)
            m.beam((x+u,v,8.41),(x+u,v+side*.57,8.41),.19,BASE,8)
        m.rail([(x,y0-side*.44,6.33),(x,y0+side*.89,8.01),(x,y0+side*1.32,10.91),
                (x,y0+side*.78,11.69),(x,y0,11.81),(x,y0-side*.23,11.36)],.34,GRAIN,7)


def pier(m,x,j):
    main=j in (5,6)
    h=surface(x)
    r=6.92 if main else 3.44
    y0=19.41 if main else 17.5
    block(m,x,.42,-2,r*2,y0*2,h+1.91,STONE)
    block(m,x,.42,-2,r*2+.49,y0*2,4.87,BASE)
    for i in (-1,1):
        y=.42+y0*i
        m.column(x,y,-1.4,r+.74,4.36,BASE,14,r+.37)
        m.column(x,y,2.94,r+.38,h-3.28,STONE,14,r-.27)
        m.column(x,y,h-.65,r,.79,MOLD,14,r+.33)
        if main:tower(m,x,i)
        else:
            m.column(x,y,h+.11,r*.937,1.16,STONE,12)
            m.column(x,y,h+1.21,r,.26,MOLD,12)
            m.column(x,y,h+1.47,.25,1.06,IRON,7)
            m.column(x,y,h+2.49,.31,.67,BULB,8,.41)
            m.column(x,y,h+3.13,.49,.45,IRON,8,.09)
            m.light(x,y,h+2.81,11,"ffca85",True)


def arch(m,x0,x1,j):
    a=x0+(6.26 if j in (5,6) else 3.21)
    b=x1-(6.26 if j in (4,5) else 3.21)
    n=20 if m.detail else 8
    crown=surface((a+b)*.5)-2.54
    def z(t):return 2.38+(crown-2.38)*(1-(2*t-1)**2)
    for side in (-1,1):
        y=.36+14.83*side
        for i in range(n):
            t,u=i/n,(i+1)/n
            x,w=a+(b-a)*t,a+(b-a)*u
            A=(x,y,z(t))
            B=(w,y,z(u))
            girder(m,A,B,.83,1.08,IRON,VERDE)
            if m.detail:
                girder(m,(x,y+side*.4,z(t)+.52),(w,y+side*.4,z(u)+.52),.19,.15,BELT)
                for v in (y-side*6.96,y-side*13.62):
                    girder(m,(x,v,z(t)),(w,v,z(u)),.73,.91,IRON)
                girder(m,A,(x,y,surface(x)-.76),.33,.41,VERDE)
                if i%2==0:
                    girder(m,A,(w,y,surface(w)-.92),.16,.19,IRON)
                    m.box(x,.4,z(t),.26,29,.41,IRON)
                if i in (1,n-2):m.light(x,y+side*1.21,z(t)+.53,9.34,"ffb05f")
            elif i%2==0:girder(m,A,(x,y,surface(x)-.86),.38,.53,VERDE)


def deck(m):
    def band(a,b,y,width,z,h,tint):
        lo,hi=y-width/2,y+width/2
        u,v=surface(a)+z,surface(b)+z
        m.quad((a,lo,u),(b,lo,v),(b,hi,v),(a,hi,u),tint)
        if h>.09:
            m.quad((a,lo,u-h),(a,hi,u-h),(b,hi,v-h),(b,lo,v-h),tint)
            for edge in (lo,hi):
                m.quad((a,edge,u),(b,edge,v),(b,edge,v-h),(a,edge,u-h),tint)
    points=[-319,-294,-274,*range(-260,261,20),274,294,320]
    for a,b in zip(points,points[1:]):
        band(a,b,.37,32,-.12,1.41,IRON)
        band(a,b,.37,31.84,0,.26,DECK)
        if a<180:band(a,b,.4,8,.03,.25,RAIL)
        for s in (-1,1):
            y=.4+s*14.27
            band(a,b,y,3.45,.214,.36,SAND)
            band(a,b,.4+s*11.28,2.34,.039,.081,"639688")
            band(a,b,.4+s*10.04,.171,.062,.071,"eee9cf")
            band(a,b,.4+s*4.46,.164,.065,.078,"fbd076")
            band(a,b,.4+s*15.94,.32,1.54,1.44,VERDE)
            band(a,b,.4+s*15.94,.36,1.57,.09,"afa88f")
            if a<180:
                band(a,b,.4+s*4.06,.37,.69,.72,"aaa9a2")
                band(a,b,.4+s*4.06,.19,1.23,.59,IRON)
                for i in (-1,1):band(a,b,.4+s*2.04+i*.723,.121,.173,.148,"bfbebd")
            if m.detail:
                for k in range(5):
                    x=a+(b-a)*k/5
                    z=surface(x)
                    m.box(x,.4+s*15.96,z+.21,.28,.48,1.46,IRON)
                    if a<180:m.box(x,.4+s*4.08,z+.66,.17,.3,.63,IRON)
                for i in range(3):
                    x=a+(i+.21)*(b-a)/3
                    band(x,x+2.28,.4+s*7.28,.144,.047,.06,"faf4e1")
        if m.detail and a<180:
            for k in range(12):
                x=a+(k+.5)*(b-a)/12
                m.box(x,.4,surface(x)+.024,.286,7.3,.059,"716355")
    if m.detail:
        for x in range(-300,301,25):
            for s in (-1,1):
                y=.4+s*12.94
                z=surface(x)
                m.column(x,y,z+.16,.124,6.43,IRON,7,.081)
                m.column(x,y,z+.2,.268,.95,VERDE,7,.18)
                m.column(x,y,z+6.55,.21,.38,IRON,7,.35)
                m.column(x,y,z+6.89,.31,.73,BULB,8,.368)
                m.column(x,y,z+7.57,.47,.49,IRON,8,.048)
                m.light(x,y,z+7.12,14.81,"ffbb67",True)


def east_approach():
    return [(180,.40,surface(180)+.03),(209,.52,9.01),(232,.55,9.06),
            (253,.49,9.11),(273,.45,9.14),(285,.42,9.17)]


def build(m):
    deck(m)
    for j,(a,b) in enumerate(zip(PIERS,PIERS[1:])):arch(m,a,b,j)
    for j,x in enumerate(PIERS):pier(m,x,j)
    for x in (-275.91,277.2):
        for s in (-1,1):
            y=.57+s*20.31
            h=surface(x)
            m.column(x,y,-1.4,2.78,h+4.44,STONE,10,2.58)
            m.column(x,y,h+2.88,2.85,.31,MOLD,12)
            m.column(x,y,h+3.19,2.72,1.41,"998376",12,.62)
            m.column(x,y,h+4.57,.22,.64,IRON,8)
            m.box(x,y-s*2.51,h+.05,1.28,.41,2.23,PANE)
    # The west approach is a simple tangent rising out of the portal.
    guideway(m,[(-526,.4,2.51),(-476,.4,2.69),(-421,.4,3.11),(-371,.4,3.87),
                (-319,.4,surface(-319)+.03)],metalwork=VERDE)
    m.box(-526,.4,2.48,10.23,9.04,1.86,BASE)
    m.box(-526,.4,4.34,10.49,9.26,.23,MOLD)
    guideway(m,east_approach(),supports=(2,4),metalwork=VERDE)
    red_line(m,9.68,-1.64,surface)
