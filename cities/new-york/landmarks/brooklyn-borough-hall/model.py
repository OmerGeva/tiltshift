"""Brooklyn Borough Hall. Marble colonnade, three-sided steps and cupola."""
from math import pi, sin, cos, tau
from art import rectangle, ashlar, washed, standing_seam, brass, metal, warm, glass, circle, pavement, pavers
from details import hip, pediment, roundel, sash

PLACE=dict(name="Brooklyn Borough Hall", group="civic", at=[-73.99029763,40.69276655],
           angle=-4.02,order=21,anchor=[-.35,-1.45,36.8],view=[0,5,15.7,18.79,51,-165],
           frame=653,detail=98,replace=[[0,0,48.9,36.38]],
           clear=[[0,-1.8,46,29],[0,18.21,24.7,12.18]])

STONE=ashlar("ebdfcd")
SHADOW="c4b9ad"
IVORY="fff4de"
CAP=washed("ffeece")
COPPER=metal("5a8d87")
ROOF=standing_seam("759691")
DARK=glass("37516a")
GOLD=brass("edbb5e")
WARM=warm("52616c")


def ionic(m,x,y):
    m.box(x,y,4.37,1.77,1.72,.27,IVORY)
    m.column(x,y,4.63,.827,.31,STONE,12,.747)
    m.column(x,y,4.9,.676,12.51,IVORY,16,.568)
    m.column(x,y,17.33,.611,.41,STONE,12,.88)
    m.box(x,y,17.69,1.73,1.53,.27,SHADOW)
    m.box(x,y,17.93,1.85,1.73,.27,IVORY)
    if m.detail:
        for i in (-1,1):
            w=m.wall((x+i,y+.75*i),(x-i,y+.75*i))
            for j in (-1,1):
                roundel(w,1+j*.66,17.64,.29,SHADOW,IVORY,.05,.082,12)
        for j in range(11):
            a=j*tau/11
            m.beam((x+.668*cos(a),y+.668*sin(a),4.96),
                   (x+.56*cos(a),y+.56*sin(a),17.28),.044,STONE,4)


def steps(m):
    n=24 if m.detail else 9
    for j in range(n):
        f=(j+1)/n
        back,front=13.68,26.35-7.6*f
        m.box(.12,(front+back)/2,4.4*j/n-.29 if j else -1,
              25.83-7.35*f,front-back,4.4/n+(.29 if j else 1),SHADOW,top=STONE)
    for i in range(6):
        x=(i-2.5)*3.25+.12
        ionic(m,x,17.14)
        m.light(x,18.51,4.81,7.12,"ffcb90")
    m.box(.12,15.82,18.18,18.84,5.52,2.29,STONE,top=IVORY)
    m.box(.12,15.77,20.39,19.61,5.96,.47,CAP)
    hip(m,.12,15.77,20.83,19.52,5.95,3.09,ROOF,0)
    w=m.wall((9.86,18.56),(-9.62,18.56))
    pediment(w,9.74,20.84,19.44,3.1,STONE,IVORY,.17)
    if m.detail:
        for i in range(28):
            w.box(.42+.69*i,19.94,.33,.38,.4,IVORY,.177)


def cupola(m):
    x,y=-.37,-1.51
    m.box(x,y,20.91,8.59,8.25,4.99,STONE,top=SHADOW)
    m.box(x,y,25.71,8.87,8.56,.39,CAP)
    m.column(x,y,25.94,3.65,5.97,CAP,8,phase=pi/8)
    walls=m.walls(circle(x,y,3.68,8,pi/8))
    for i,w in enumerate(walls):
        w.arch(w.length/2,26.43,1.4,4.55,DARK,.084)
        u,v=w.xy(.13,.29)
        m.column(u,v,26.09,.227,5.29,IVORY,7)
        m.column(u,v,31.2,.36,.34,IVORY,8)
        if i%2:m.light(*w.xy(w.length/2,1.31),26.84,6.71,"ffce87")
    m.column(x,y,31.49,4.08,.63,IVORY,8,phase=pi/8)
    m.column(x,y,32.08,3.66,2.36,STONE,8,phase=pi/8)
    for i,w in enumerate(walls):
        if i%2==1:
            w.clock(w.length/2,33.25,1.03,.26,washed("ffecbd"),"364e53")
    m.column(x,y,34.39,3.91,.38,CAP,16,3.63)
    m.dome(x,y,34.76,3.59,4.11,COPPER,20,6)
    if m.detail:
        for j in range(8):
            a=j*tau/8
            m.rail([(x+3.62*cos(a)*cos(k*pi/12),y+3.62*sin(a)*cos(k*pi/12),
                    34.81+4.13*sin(k*pi/12)) for k in range(7)],.082,IVORY,5)
    m.column(x,y,38.74,.84,.8,IVORY,10,.67)
    # An abstract gold terminal keeps the skyline legible at city scale.
    m.lathe(x,y,[(.46,39.54),(.17,40.4),(.52,40.94),(.15,41.4),(0,42.49)],GOLD,8)


def build(m):
    ring=rectangle(.13,-2.06,48.88,31.28)
    m.prism(ring,-1,4.46,SHADOW)
    m.prism(ring,4.4,19.47,STONE,cap=ROOF)
    m.box(.13,-2.06,19.46,49.9,32.28,.7,IVORY,top=ROOF)
    hip(m,.13,-2.06,20.12,49.61,32.06,1.18,ROOF,25)
    for i,w in enumerate(m.walls(ring)):
        n=12 if i%2==0 else 8
        for z,h,d in ((4.14,.42,.44),(10.07,.32,.31),(17.97,.58,.44),(19.21,.41,.62)):
            w.box(w.length/2,z,w.length+d,d,h,IVORY,.12)
        for j in range(n):
            s=w.length*(j+.5)/n
            door=i==2 and 4<=j<=7
            if door:
                w.box(s,4.41,2.4,.41,4.03,SHADOW,.15)
                w.panel(s,4.43,2.01,3.71,WARM,.411)
            elif m.detail:
                w.panel(s,1.31,1.68,2.32,DARK,.117)
                sash(w,s,5.1,1.61,3.7,DARK,IVORY,.081,False)
            sash(w,s,10.88,1.74,4.21,WARM if j%3 else DARK,IVORY,.073,False)
            w.panel(s,16.07,1.54,1.18,DARK,.085)
            if m.detail and i%2:
                w.box(s-1.91,4.48,.44,.33,13.86,IVORY,.114)
    # Stone apron joins the transverse pedestrian path in Columbus Park.
    with m.drape():
        m.cap([(-27.3,11.5),(26.7,11.5),(29.7,30.45),(-27.5,30.45)],.141,pavement("d8cbbb"))
        m.cap(rectangle(.13,27.83,26.36,3.78),.184,pavers("cbbba8"))
    steps(m)
    cupola(m)
