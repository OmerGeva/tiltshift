"""A Doric peristyle framing the open east chamber."""
from math import cos, sin, tau
from art import rectangle, washed, ashlar, lit_stone
from architecture import pillar, steps
from details import hip

PLACE = dict(
    name='Lincoln Memorial',
    at=[-77.05017135, 38.88928009],
    angle=0,
    group='monument',
    order=4,
    detail=62,
    replace=[[-0.0, 0.0, 4, 4]],
    clear=[[12, 0, 88, 66]],
    view=[4.0, 0.0, 6.5, 18.55, 70, -90],
)


stone = washed("f2eedf")
shade = ashlar("d7d2c5")
edge = washed("f9f4e9")
recess = lit_stone("c6bfb1")


def lincoln(m):
    # Bring the seated figure forward so it clears the lintel from the map camera.
    marble = washed("fff6e6")
    m.box(5.65,0,2.5,5.4,5.8,.53,edge)
    m.box(5.65,0,3.03,4.7,5.05,1.85,shade)
    m.box(5.65,0,4.88,4.95,5.26,.3,edge)
    m.box(4.62,0,5.18,2.7,3.94,1.83,marble)
    m.box(3.69,0,6.95,.67,4.03,2,marble)
    m.ellipsoid(4.73,0,8.37,.92,1.34,1.58,marble,10,5)
    m.ellipsoid(5.02,0,10.37,.56,.5,.75,marble,10,5)
    for sign in (-1,1):
        y = sign*1.58
        m.box(5.22,y,5.4,2.97,.61,2.38,marble)
        m.beam((4.59,y*.74,9.25),(4.92,y,8.11),.39,marble,7)
        m.beam((4.92,y,8.11),(6.48,y,7.9),.32,marble,7)
        m.beam((4.95,.44*y,7.26),(6.81,.55*y,6.96),.67,marble,8)
        m.beam((6.81,.55*y,6.96),(7.26,.54*y,5.43),.54,marble,7,.37)
        m.box(7.52,.54*y,5.2,1.21,.84,.52,marble)

    if m.detail:
        # Lapels, beard, hair and the contrasting relaxed and closed hands.
        m.ellipsoid(5.39,0,10.03,.29,.36,.36,marble,8,4)
        m.ellipsoid(4.94,0,10.79,.55,.53,.35,marble,9,4)
        m.ellipsoid(5.54,0,10.39,.12,.11,.17,marble,6,3)
        for sign in (-1,1):
            m.beam((5.23,.71*sign,9.45),(5.75,.1*sign,8.27),.15,marble,5)
            m.ellipsoid(6.58,sign*1.58,7.91,.36,.28,.25,marble,8,4)
            for j in range(4):
                y = sign*1.58+(j-1.5)*.12
                m.beam((6.73,y,7.89),(6.89,y,7.55 if sign<0 else 7.75),.072,marble,5)
            m.box(5.21,sign*1.58,7.62,3.21,.79,.16,marble)
            for j in range(5):
                m.column(6.72,sign*1.58+(j-2)*.117,5.21,.073,2.41,marble,5)
        m.box(5.65,0,3.24,4.94,5.32,.17,edge)
        m.box(5.65,0,4.67,4.87,5.22,.21,edge)


def doric(m,x,y):
    if not m.detail:
        pillar(m,x,y,2.5,13.42,1.13,stone,edge)
        return
    # Alternating ridges and valleys form the flutes in the shaft itself.
    def ring(radius):
        points = []
        for i in range(40):
            r = radius-(i%2)*.079
            points.append((x+r*cos(i*tau/40),y+r*sin(i*tau/40)))
        return points
    m.sides(ring(1.13),2.5,ring(.94),14.95,stone)
    m.lathe(x,y,[(.97,14.9),(1.05,15.03),(1.02,15.16),(1.33,15.56)],edge,12)
    m.box(x,y,15.56,2.72,2.72,.36,edge,top=False)


def urn(m,sign):
    x,y = 33.67,sign*13.67
    pink = lit_stone("dabca9")
    m.box(x,y,-5,4.08,4.1,5.44,shade,top=edge)
    m.box(x,y,.44,4.32,4.34,.34,edge)
    m.column(x,y,.78,1.57,.26,pink,16,1.42)
    m.lathe(x,y,[(.92,1.04),(.48,1.42),(.38,2.56),(.93,2.99),
                 (1.47,3.51),(1.42,3.72),(1.62,3.83)],pink,16)
    m.column(x,y,3.83,1.62,.27,pink,16,1.58,cap="9a8477")
    for j in range(3):
        a = j*tau/3
        u,v = cos(a),sin(a)
        m.beam((x+1.25*u,y+1.25*v,1.04),(x+u,y+v,3.34),.16,pink,6,.22)
        m.ellipsoid(x+1.25*u,y+1.25*v,1.19,.29,.29,.19,pink,6,3)


def friezes(m):
    for i,w in enumerate(m.walls(rectangle(0,0,37.3,58.8))):
        c = w.length/2
        for z,h,out,tint in ((16.47,.23,.18,edge),(16.74,.16,.1,recess),
                             (19.15,.26,.21,edge),(19.58,.18,.32,edge)):
            w.box(c,z,w.length+2*out,out*2,h,tint)
        # Wreath reliefs between the state panels. Omit lettering at this scale.
        count = 11 if i%2 else 7
        for j in range(count):
            s = (j+.5)*w.length/count
            for r,depth,tint in ((.69,.08,recess),(.56,.13,edge),(.34,.18,stone)):
                for k in range(10):
                    def at(a):
                        return w.pt(s+r*cos(a),18+r*sin(a),depth)
                    m.tri(w.pt(s,18,depth),at(k*tau/10),at((k+1)*tau/10),tint)
            for side in (-1,1):
                m.wire(w.pt(s,17.48,.22),w.pt(s+side*.33,17.12,.22),.094,edge)
    for i,w in enumerate(m.walls(rectangle(0,0,32.9,54.8))):
        count = 15 if i%2 else 9
        for j in range(count):
            a,b = w.length*j/count,w.length*(j+1)/count
            w.panel(a,20.68,.08,2.77,recess,.04)
            for direction in (-1,1):
                m.tri(w.pt(a,22.56,.2),w.pt(a+direction*.86,23.12,.2),w.pt(a,23.03,.2),edge)
            points = [w.pt(a+(b-a)*k/4,22.9-.51*sin(tau*k/8),.13) for k in range(5)]
            for left,right in zip(points,points[1:]):
                m.wire(left,right,.107,recess)
        w.box(w.length/2,23.26,w.length,.33,.17,edge)


def build(m):
    m.box(0,0,-4.8,41.9,63.7,5.1,shade,bottom=False)
    n = 7 if m.detail else 3
    for j in range(n):
        t = j/n
        m.box(0,0,.3+2.2*t,41.8-4*t,63.4-4*t,2.2/n,"e7e2d7",bottom=False)
    stair = m.walls(rectangle(0,0,38.3,59))[1]
    steps(stair,29.5,2.5,22,16.6,4.45,"ded8cc",count=29,base=-6.7,rails=2.1)
    m.box(38.275,0,-8.2,5.05,31,6.25,shade,top="dcd7ca")
    steps(stair,29.5,-1.95,29,15.2,3.62,"ddd7ca",count=24,base=-11.5,out=21.65,rails=1.2)
    # The toe of the lower flight meets the sloping path.
    m.box(57.4,0,-7,2.84,30.2,1.52,shade,top="ddd7ca",bottom=False)
    # 12 on each long side, plus six intermediate columns at each end.
    for side,w in enumerate(m.walls(rectangle(0,0,33.2,54.8))):
        n = (7,11)[side%2]
        for j in range(n):
            doric(m,*w.xy(j*w.length/n))
    m.box(-11.6,0,2.5,2.2,43.6,13.42,"8e857c")
    for s in (-1,1):
        m.box(.1,s*16.1,2.5,23.4,11.4,13.42,"b3ab9e")
        for j in range(4):
            pillar(m,-7.3+j*5,s*9.36,2.5,13.42,.69,edge,edge)
        doric(m,11.48,s*7.45)
        if m.detail:
            for x,d in ((-12.7,-5.68),(11.8,5.68)):
                w = m.wall((x,s*16.1-d),(x,s*16.1+d))
                w.panel(5.68,2.51,11.36,13.4,lit_stone("cfc5b6"),.05)
                w.box(5.68,2.51,11.39,.45,.94,shade)
                w.box(5.68,14.97,11.39,.46,.42,edge)
    if m.detail:
        # Recessed marble tablet on the back wall, without inscription.
        back = m.wall((-10.5,-10.4),(-10.5,10.4))
        back.panel(10.4,3.1,15.8,12.1,lit_stone("a69c8f"),.12)
        back.box(10.4,14.6,16.3,.57,.51,edge,.18)
        for u in (2.61,18.19):
            back.box(u,3.1,.42,.43,11.5,shade,.18)
    lincoln(m)
    m.box(0,0,15.92,37.3,58.8,3.9,stone)
    m.box(0,0,19.82,38,59.5,.81,edge)
    m.box(0,0,20.63,32.9,54.8,2.92,stone)
    m.box(0,0,23.55,33.5,55.48,.6,edge)
    hip(m,0,0,24.15,33.4,55.38,1.64,"afa99d")
    if m.detail:
        friezes(m)
        for sign in (-1,1):
            urn(m,sign)
            for j in range(-15,16):
                y = 1.76*j
                run = min(16.7,27.69-abs(y))
                m.wire((sign*16.7,y,24.26),(sign*(16.7-run),y,24.26+1.64*run/16.7),.067,"dad3c5")
            for j in range(-8,9):
                x = 1.84*j
                run = 16.7-abs(x)
                m.wire((x,sign*27.69,24.26),(x,sign*(27.69-run),24.26+1.64*run/16.7),.067,"dad3c5")
            m.wire((40.8,sign*6.8,-.95),(56,sign*6.8,-4.57),.061,"725e4b")
            for j in range(7):
                m.column(40.8+15.2*j/6,sign*6.8,-2.1-3.62*j/6,.074,1.15,"725e4b",5)
            m.wire((19.22,sign*6.8,3.46),(35.73,sign*6.8,-.97),.061,"725e4b")
            for j in range(7):
                m.column(19.22+16.51*j/6,sign*6.8,2.33-4.43*j/6,.074,1.13,"725e4b",5)
    m.light(8.55,0,9,5.8,"ffe4ba")
    for y in (-23,-12,0,12,23):
        m.light(18,y,3.28,5.6,"ffeacf")
