"""Supreme Court with a broad west stair and four light courts."""
from math import cos, sin, tau
from art import rectangle, warm, washed, metal, ashlar, glass
from architecture import bays, portico
from details import flag, hip

PLACE = dict(
    name='Supreme Court of the United States',
    at=[-77.00441042, 38.89061641],
    angle=0,
    group='civic',
    order=7,
    detail=62,
    replace=[[-0.12, 0.06, 4, 4]],
    clear=[[-57, 0, 45, 40]],
    view=[-6.6, 0.0, 12.8, 17.83, 65, 73],
)


stone = washed("e3ded2")
trim = washed("f7f2e8")
roof = metal("88969b")
panes = ["364755",warm("51606c"),"35414e","384956",warm("424e59")]


bronze = metal("534634")
shadow = washed("bdb8ac")


def entrance(m,w):
    c = w.length/2
    # The deep porch has a solid rear wall behind the paired ranks of columns.
    w.panel(c,6.03,31.29,13.42,stone,.27)
    w.box(c,6.03,7.5,.58,9.8,shadow,.48)
    w.box(c,15.72,8.23,.93,.57,trim,.68)
    w.panel(c,6.06,5.9,8.86,bronze,.81)
    for side in (-1,1):
        w.box(c+side*3.19,6.06,.47,.52,9.35,trim,.77)
        for row in range(4):
            x = c+side*1.45
            z = 6.29+2.16*row
            w.panel(x,z,2.55,1.91,metal("987655"),.86)
            w.panel(x,z+.13,2.28,1.65,metal("65503c"),.92)
        w.box(c+side*.25,8.6,.12,.17,1.29,metal("bc9866"),1)
        for dx in (6.3,10.9):
            w.panel(c+side*dx,7.1,2.74,7.32,shadow,.31)
            w.panel(c+side*dx,7.4,2.26,6.84,"45515a",.35)
            w.panel(c+side*dx,7.4,.13,6.84,bronze,.41)
            for z in (9.6,11.85):
                w.panel(c+side*dx,z,2.26,.13,bronze,.41)
        m.light(*w.xy(c+side*5.6,4.1),10.4,5.3,"ffdaab")

    # Match the tapered shafts in portico. The fine vertical grooves fade
    # with distance while the collars give each capital a strong shadow.
    for i in range(8):
        s = c + (31.25-3.25*.87)*(i/7-.5)
        for depth in (14.75-1.6*.87,14.75*.38):
            x,y = w.xy(s,depth)
            m.column(x,y,6.58,.99,.26,trim,8,.91)
            m.column(x,y,18.18,.83,.24,trim,8,.91)
            for j in range(8):
                a = (j+.5)*tau/8
                m.wire((x+.808*cos(a),y+.808*sin(a),6.85),
                       (x+.687*cos(a),y+.687*sin(a),18.18),.045,"bbb6aa")
    # Layer the raking cornice around a recessed triangular field.
    base = 6.02+13.43*1.147
    w.box(c,19.8,31.58,.44,.22,shadow,14.79)
    w.box(c,base-.17,32.1,.88,.33,trim,14.98)
    for i in range(39):
        w.box(c+(i-19)*.8,base-.48,.42,.38,.33,trim,14.91)
    for width,rise,z,out,tint in ((14.61,4.38,.08,15.11,shadow),(12.9,3.83,.35,15.19,washed("d6cfc1"))):
        m.tri(w.pt(c-width,base+z,out),w.pt(c+width,base+z,out),w.pt(c,base+z+rise,out),tint)
    # Continue the ridge back to the central hall, closing the high end of
    # the portico above the flat roof. Hide the stock upper window strip.
    w.panel(c,19.45,31.3,4.33,stone,.31)
    w.box(c,22.79,31.72,.68,.44,trim,.26)
    half = 31.25/2+.24
    m.tri(w.pt(c-half,base,-16),w.pt(c+half,base,-16),w.pt(c,base+4.8,-16),stone)
    for side in (-1,1):
        eave = c+side*half
        m.quad(w.pt(eave,base,-16),w.pt(eave,base,0),
               w.pt(c,base+4.8,0),w.pt(c,base+4.8,-16),roof)
        m.beam(w.pt(c+side*15.93,base,15.17),w.pt(c,base+4.87,15.17),.27,trim,5)
        for i in (*range(-10,0), *range(1,11)):
            # Clip the seam where the flat roof covers the slope.
            reach = half if i>0 else half*(base+4.8-23.8)/4.8
            a = w.pt(c+side*reach,base+4.8*(1-reach/half)+.03,i*1.45)
            b = w.pt(c,base+4.83,i*1.45)
            m.wire(a,b,.045,"b7c0c1")
        for j in range(1,16):
            w.box(c+side*j*.91,base+4.48-j*.275,.36,.29,.23,trim,15.18)


def wing(m,sign):
    y = sign*40.3
    for w in m.walls(rectangle(0,y,90,13.2)):
        c = w.length/2
        w.box(c,19.81,w.length,.62,.88,stone)
        w.box(c,20.69,w.length+.31,.88,.23,trim)
        w.box(c,5.83,w.length,.69,.36,trim)
        w.panel(c,18.57,w.length,.27,shadow,.35)
        count = round((w.length-.5)/4.25)
        for j in range(count):
            x = .21+(w.length-.42)*(j+.5)/count
            for z in (2.16,8.4,14.63):
                w.panel(x,z,.11,3.74,"928c81",.19)
                w.panel(x,z+2.38,1.9,.12,"928c81",.19)
            w.box(x,12.23,2.56,.62,.25,trim,.22)
    for x in (-32,32):
        m.box(x,sign*40,21.24,14.68,6.56,.2,trim,top=roof)
        for j in range(-5,6):
            m.box(x+j*1.23,sign*40,21.44,.11,5.92,.11,"bdc2c0")


def forecourt(m,sign):
    # Bronze flagpole sockets and stepped marble cheek walls.
    y = sign*29.4
    m.box(-64,y,.31,3.28,3.28,.3,stone)
    m.column(-64,y,.61,1.31,.33,bronze,12,1.14)
    m.column(-64,y,.94,.97,1.73,bronze,12,.53)
    m.column(-64,y,2.67,.66,.23,metal("85704e"),12)
    y = sign*17.55
    for x,z,w,d,h in ((-67.5,-2,15.5,3.94,5.1),(-67.5,3.1,15.83,4.21,.42),
                      (-62.6,3.52,5.32,3.9,2.86),(-62.6,6.38,5.66,4.22,.34)):
        m.box(x,y,z,w,d,h,"dad5c9",top="f0ece3")
    m.wire((-59.75,sign*10.6,7.08),(-78.15,sign*10.6,.9),.077,bronze)
    for j in range(7):
        t = j/6
        m.column(-59.75-18.4*t,sign*10.6,5.87-6.18*t,.084,1.21,bronze,5)


def build(m):
    # Four open courts flank the courtroom and the corridors to the two ranges.
    for sign in (-1,1):
        bays(m,(0,sign*40.3,90,13.2),1.1,19.81,stone,trim,panes,floors=3,
             bay=4.25,cornice=.77,cap=roof,piers=True)
        if m.detail:
            wing(m,sign)
            forecourt(m,sign)
        for x,w in ((-38.68,12.64),(0,27.6),(38.68,12.64)):
            bays(m,(x,sign*24.74,w,18.12),1.1,19.75,stone,trim,panes,
                 floors=3,bay=4.22,sides=[1,3],cap=roof)
        for x in (-32,32):
            m.box(x,sign*40,19.81,14.4,6.45,1.43,"dfdccc",top="b8b8b4")
        m.box(0,sign*32,19.83,17.6,16.1,2.54,stone)
        hip(m,0,sign*32,22.37,17.6,16.1,1.37,roof)
    plan = rectangle(0,0,90,31.3)
    bays(m,plan,1,23.8,stone,trim,panes,base=-5,bay=4.1,floors=3,
         piers=True,cornice=.93,cap=roof)
    m.box(0,0,23.8,58,28,1.41,stone)
    hip(m,0,0,25.21,58,28,2.65,roof,ridge=49)
    for side in (3,1):
        w = m.walls(plan)[side]
        portico(w,w.length/2,6.02,31.25,14.75,13.43,8,stone,"ede8de",
                rise=4.8,radius=.87,base=-4.3,run=18.4 if side==3 else 5.2,
                drop=6.18,double=True,roof=roof)
        if m.detail:
            entrance(m,w)
        else:
            w.panel(15.65,6.07,5.73,8.36,bronze,.55)
    for y in (-29.4,29.4):
        flag(m,-64,y,.24,16,1.16)
        m.box(-64,y,-3.6,3,3,3.91,"ded8cb")
        m.light(-64,y,2.93,4,"ffdebe")
    if m.detail:
        for w in m.walls(plan):
            if w.length > 80:
                w.box(45,23.8,90,.62,.75,stone)
                w.box(45,24.55,90,.87,.27,trim)
        for i in (-1,1):
            for j in range(-14,15):
                x = j*1.72
                m.wire((x,i*14,25.24),(x,0,27.89),.046,"aeb9bc")
            for j in range(2):
                x,y = -13+26*j,i*6.2
                m.box(x,y,26.24,10.85,4.08,1.19,shadow)
                m.box(x,y,27.43,10.6,3.8,.41,glass("658291"))
                for k in range(-4,5):
                    m.box(x+k*1.28,y,27.84,.14,3.89,.13,trim)
                m.box(x,y,27.84,10.73,.14,.13,trim)
            for x in (-34,34):
                m.box(x,i*33.74,19.72,5,2,.65,"e7e3d6")
