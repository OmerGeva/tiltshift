"""The colonnades and rotunda of Quincy Market. The two parallel ranges
have their own model so the central hall is quick to stream in isolation.
"""
from art import ashlar, brass, standing_seam, circle, rectangle, metal, washed, glass, warm, window, lit
from math import sin,cos,tau,pi
from details import doric, roundel, pediment, hip, lamp, planter, bench
from lettering import sign

PLACE=dict(name="Quincy Market",group="civic",order=9,angle=7.74,
           at=[-71.05479357,42.36020874],view=[-22,0,7,18.12,48,104],
           replace=[[-.7,.5,161,40]],clear=[[-1,0,162,43]],detail=123)
GRANITE=ashlar("d2c8b6")
LIMESTONE="f1e3cc"
CORNICE="bbac95"
SHADE="aa9a86"
IRON="3c5059"
SLATE=standing_seam("82909a")
COPPER=metal("7ba597")
GOLD=brass("f2c15b")
WINDOW=warm("4a5867")
GLASS=glass("48616d")


def portico(w):
    m=w.model
    a=w.length/2
    w.box(a,.16,w.length+.32,5.44,.26,CORNICE,2.58)
    w.box(a,.41,w.length+.08,5.11,.21,GRANITE,2.47)
    for j in (-1,0,1):
        s=a+j*5.09
        w.arch(s,.56,2.42,5.49,CORNICE,.061)
        w.arch(s,.63,2.17,5.26,WINDOW,.096)
        w.panel(s,7,2.38,2.13,WINDOW,.09)
        if m.detail:
            w.panel(s,.63,.086,4.26,IRON,.16)
            w.panel(s,4.41,2.17,.127,IRON,.16)
            m.light(*w.xy(s,2.43),5.51,9.8,"ffbc71")
    for j in range(4):
        doric(m,*w.xy(a+(j-1.5)*5.09,4.1),.62,9.04,.93,GRANITE,LIMESTONE)
    for z,depth,h,c in [(9.61,5.03,.47,LIMESTONE),(10,5.14,1.67,GRANITE),(11.66,5.59,.34,LIMESTONE)]:
        w.box(a,z,18.25,depth,h,c,depth*.5)
    pediment(w,a,11.86,18.92,3.25,GRANITE,LIMESTONE,5.24)
    roundel(w,a,13.17,.93,GLASS,LIMESTONE,5.35,.17)
    if m.detail:
        sign(w,"QUINCY MARKET",a,10.53,1.05,GOLD,5.27,13.11,.071)
        # Vertical banner between the Doric columns.
        def point(s,t):return w.pt(a+(s-.5)*2.61,9.39-t*4.98-.13*cos(4*s),3.78+.17*sin(8*s))
        for i in range(13):
            u=i/13
            v=(i+1)/13
            for j in range(2):
                t=(0,.41,1)[j]
                k=(0,.41,1)[j+1]
                color="415c84" if j==0 and i<7 else ("da5652" if not i%2 else "fff3d8")
                m.quad(point(u,t),point(v,t),point(v,k),point(u,k),color)


def rotunda(m):
    x,y=-.42,.09
    m.box(x,y,0,23.88,18.14,15.42,GRANITE)
    for i,w in enumerate(m.walls(rectangle(x,y,23.88,18.14))):
        if i%2:continue
        for j in range(5):
            a=w.length/2+(j-2)*3.97
            w.arch(a,4.64,2.51,8.31,WINDOW)
            if m.detail:
                w.panel(a,4.17,.17,8.16,IRON,.11)
                w.box(a,10.44,2.79,.33,.24,CORNICE,.17)
                if j%2:m.light(*w.xy(a,2.44),10.82,10.5,"f4bb78")
    m.box(x,y,14.45,24.25,18.49,.47,CORNICE)
    m.box(x,y,15.16,24.72,18.92,.65,LIMESTONE,top=SLATE)
    m.column(x,y,15.77,9.21,1.32,IRON,32)
    m.column(x,y,16.51,9.48,.46,COPPER,32)
    m.dome(x,y,16.9,9.28,5.76,COPPER,32,8)
    if m.detail:
        for i in range(16):
            a=tau*i/16
            def rib(j):
                b=j*pi/16
                return x+cos(a)*9.34*cos(b),y+sin(a)*9.34*cos(b),16.94+5.76*sin(b)
            m.rail([rib(j) for j in range(8)],.084,"587872",4)
    m.column(x,y,22.45,2.19,1.51,GLASS,12)
    for a,b in circle(x,y,2.19,12):
        m.column(a,b,22.44,.146,1.49,LIMESTONE,6)
    m.column(x,y,23.91,2.45,.47,GRANITE,12,1.49)
    m.dome(x,y,24.35,1.56,.65,GOLD,12,4)


def arcade(m,w):
    """Sloping glass lean-to with transverse cast iron ribs."""
    n=36
    space=127.5/n
    middle=w.length/2
    for j in range(n):
        a=middle+(j-n/2)*space
        c=GLASS if j%3 else WINDOW
        w.panel(a+space/2,.34,space,3.31,c,8.53)
        m.quad(w.pt(a,6.73,.2),w.pt(a+space,6.73,.2),w.pt(a+space,3.67,8.59),w.pt(a,3.67,8.59),glass("79a4b2"))
        if m.detail:
            w.box(a,.32,.153,.18,3.39,IRON,8.62)
            m.beam(w.pt(a,6.81,.21),w.pt(a,3.72,8.62),.116,IRON,5)
            if j%4==0:m.light(*w.xy(a,9.54),3.19,7.39,"ffb963",True)
    for side in (-1,1):
        a=middle+side*63.76
        m.quad(w.pt(a,.33,.22),w.pt(a,.33,8.59),w.pt(a,3.67,8.59),w.pt(a,6.73,.22),GLASS)
    w.box(middle,3.51,127.68,.44,.32,IRON,8.52)


def build(m):
    walls=rectangle(-.66,.12,153.85,17.8)
    m.prism(walls,0,11.98,GRANITE)
    for i,w in enumerate(m.walls(walls)):
        if i%2:portico(w)
        else:
            for j in range(38):
                a=(j+.5)*w.length/38
                w.arch(a,.27,2.32,5.52,WINDOW,.084)
                w.panel(a,7.81,2.08,2.31,GLASS,.093)
                if m.detail:
                    w.box(a-1.76,.23,.54,.89,10.34,LIMESTONE,.08)
                    w.box(a,7.62,2.43,.4,.22,CORNICE,.18)
            w.box(w.length/2,10.55,w.length+.14,.94,.38,CORNICE)
            w.box(w.length/2,11.6,w.length+.85,1.33,.43,LIMESTONE)
            arcade(m,w)
    hip(m,-.66,.12,11.97,164.91,18.91,3.17,SLATE,164.91)
    m.box(-.66,.12,15.1,164.9,.66,.26,"acb4b2")
    if m.detail:
        for x in [-75,-62,-41,-22,22,41,62,74]:
            m.box(x,.12,14.84,1.4,1.28,2.17,GRANITE,top=CORNICE)
            m.box(x,.12,16.87,1.67,1.55,.21,LIMESTONE)
            for side in [-1,1]:m.beam((x,0,15.18),(x,side*9.14,12.05),.068,"a6afaf",5)
    rotunda(m)
    with m.drape():
        m.box(-.7,.13,.084,175.4,41.91,.151,"d4b3a0")
        if m.detail:
            for x in [-85.1,-69.6,68.46,84.35]:
                for y in [-10.55,11]:
                    lamp(m,x,y,.26,4.42)
                    planter(m,x,y*.67,.26,.83,"ba9372",bloom="fb8a65")
