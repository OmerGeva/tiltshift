"""Fuller Building. Local south faces East 57th Street."""
from math import cos, sin, pi
from art import ashlar, glass, metal, window

PLACE = dict(name="Fuller Building", at=[-73.97183063, 40.76235364], angle=-29.18,
             group="tower", detail=84, replace=[[0, 0, 6, 6]],
             anchor=[-3.8, 1.7, 151], view=[-3, 0, 87, 17.85, 42, 47])

STONE = ashlar("eadcc5")
LIGHT = "fff1d8"
INK = "302f36"
CAP = "988f84"
BRASS = metal("b59868")
PANE = glass("4b6271")
SITE = [(-23.2,-12.5),(22.7,-12.5),(22.7,13.3),(7.2,13.3),(7.2,9.7),(-23.2,9.7)]


def room(side, floor, bay):
    key = (floor*37 + side*71 + bay*19 + bay*floor*3) % 101
    return window("a59878") if key < 19 else PANE


def galleries(m):
    m.prism(SITE, 0, 28, INK, cap=False)
    walls = m.walls(SITE)
    for side, w, count, door in [(0,walls[0],8,3),(3,walls[-1],4,2)]:
        pitch = w.length/count
        for i in range(count):
            s = (i+.5)*pitch
            for f, z in enumerate([.45,5.9,10.4,14.9,19.4,24]):
                if i == door and f < 3:
                    continue
                h = 4.7 if f == 0 else 3.25
                w.panel(s,z,pitch-1,h,room(side,f,i),.08)
                if m.detail:
                    for dx in (-1.12,0,1.12):
                        w.panel(s+dx,z,.09,h,BRASS,.16)
                    w.panel(s,z+h-.7,pitch-1,.1,BRASS,.17)
                    w.panel(s,z-.25,pitch-1,.15,BRASS,.13)
            if i == door:
                w.panel(s,.1,4.45,13.95,BRASS,.1)
                w.panel(s,.2,4.05,11.2,PANE,.19)
                w.panel(s,11.6,4,2.25,STONE,.19)
                for dx in (-2.25,2.25):
                    w.box(s+dx,0,.36,.48,14.3,LIGHT,.12)
                for dx in (-1,0,1):
                    w.panel(s+dx,.2,.14,11.2,BRASS,.27)
                w.box(s,3.75,4.5,1.25,.3,BRASS,.5)
            if m.detail:
                w.box(s+pitch/2-.18,0,.33,.3,28,"474449",.08)
        w.panel(w.length/2,23.25,w.length,.29,LIGHT,.2)
    for w in walls[1:-1]:
        w.panel(w.length/2,.05,w.length,27.9,"958375",.05)


def block(m, ring, low, high, floors, first):
    m.prism(ring,low,high,STONE,cap=CAP)
    step = (high-low)/floors
    for side,w in enumerate(m.walls(ring)):
        length = w.length
        if length < 6:
            continue
        w.panel(length/2,high-.32,length,.32,INK,.1)
        street = w.b[0] > w.a[0] or (w.b[1] < w.a[1] and w.a[0] < 0)
        if not street and low < 63:
            w.panel(length/2,low,length,high-low-.4,"b39a7f",.05)
        n = max(1,round(length/(2.15 if street else 3.1)))
        pitch = length/n
        for f in range(floors):
            z = low+step*f+.64
            for i in range(n):
                if not street and low < 63 and i%5 in (1,2,3):
                    continue
                w.panel((i+.5)*pitch,z,1.42,step*.59,room(side,first+f,i),.13)
            if m.detail and street:
                w.panel(length/2,z-.13,length,.14,"86786c",.17)
                w.panel(length/2,z+step*.59,length,.17,LIGHT,.17)
        if m.detail and street:
            for i in range(0,n+1,3):
                w.box(i*pitch,low,.36,.38,high-low,LIGHT,.07)


def shoulders(m):
    block(m,SITE,28,32.1,1,7)
    def tier(x,y,r,t,low,high,n,f):
        block(m,[(x,y),(r,y),(r,t),(x,t)],low,high,n,f)
    tier(-23.2,-12.5,22.7,9.7,32.1,38.5,2,8)

    def setback(x,y,east,low,high,n,f):
        block(m,[(x,y),(9.4,y),(9.4,east),(22.7,east),(22.7,9.7),(x,9.7)],
              low,high,n,f)

    setback(-23.2,-12.5,-11,38.5,44.6,2,10)
    setback(-22.3,-12,-11,44.6,55.3,3,12)
    setback(-22.3,-12,-8.4,55.3,59.8,1,15)
    setback(-22.3,-10.8,-7.1,59.8,66.6,2,16)
    block(m,[(-14.2,-9.8),(7.7,-9.8),(7.7,-5.9),(12.9,-5.9),
             (12.9,9.7),(-20.9,9.7),(-20.9,-5.8),(-14.2,-5.8)],66.6,74.2,2,18)
    block(m,[(-14.2,-6.9),(7.7,-6.9),(7.7,9.7),(-15.8,9.7),
             (-15.8,-5.8),(-14.2,-5.8)],74.2,80.5,2,20)
    m.box(-17.9,1.65,74.2,3.8,4.7,6,STONE,top=CAP,bottom=False)


def medallion(m,w):
    s = w.length/2
    def point(i,r):
        a = i*pi/12
        return w.pt(s+r*cos(a),139.25+r*sin(a),.46)
    for i in range(24):
        m.tri(point(i,0),point(i,1.09),point(i+1,1.09),PANE)
        m.quad(point(i,1.09),point(i,1.31),point(i+1,1.31),point(i+1,1.09),INK)
        if i%2 == 0:
            m.tri(point(i,1.31),point(i+1,1.94),point(i+2,1.31),INK)


def shaft(m):
    ring = [(-12.7,-6.9),(3.9,-6.9),(3.9,9.7),(-12.7,9.7)]
    m.prism(ring,80.5,134.6,STONE,cap=CAP)
    step = 54.1/16
    for side,w in enumerate(m.walls(ring)):
        for s in (5.5,11.1):
            w.box(s,80.5,.83,.76,54.4,LIGHT,.22)
        for i,s in enumerate((1.6,3.9,7.1,9.5,12.7,15)):
            if i in (2,3) and side == 2:
                continue
            if i in (2,3):
                w.panel(s,80.5,1.77,54,"96897c",.06)
            for f in range(16):
                z = 80.5+step*f
                w.panel(s,z+.55,1.56,2.1,room(side,22+f,i),.14)
                if m.detail:
                    w.panel(s,z+2.15,1.56,.1,BRASS,.22)
                    w.panel(s,z+.41,1.75,.14,LIGHT,.2)
                if m.detail and f >= 14 and i in (2,3):
                    for dx in (-.56,0,.56):
                        w.panel(s+dx,z-.42,.24,.78,INK,.18)
        w.panel(8.3,134.23,16.6,.37,INK,.17)
        w.box(8.3,134.35,5.4,1.35,.83,"a18d77",.53)
    crown = [(-11.5,-5.9),(3.9,-5.9),(3.9,9.7),(-11.5,9.7)]
    m.prism(crown,134.6,141.1,STONE,cap=CAP)
    for w in m.walls(crown):
        s = w.length/2
        for f in range(2):
            for dx in (-6,-3.9,-1.2,1.2,3.9,6):
                if not f or abs(dx)>2:
                    w.panel(s+dx,135.2+3.2*f,1.52,1.98,PANE,.12)
        w.panel(s,140.7,w.length,.4,INK,.18)
        medallion(m,w)


def build(m):
    galleries(m)
    shoulders(m)
    shaft(m)
    for z,end,width in [(141.1,144.3,12.6),(144.3,148,9.3),(148,151,6.4)]:
        a = width/2
        ring = [(-3.8+x,1.7+y) for x,y in [(-a,-a),(a,-a),(a,a),(-a,a)]]
        m.prism(ring,z,end,INK,cap=CAP)
        for w in m.walls(ring):
            n = round(width/1.65)
            w.panel(a,end-.32,width,.27,BRASS,.1)
            for i in range(n):
                x = width*i/n
                m.tri(w.pt(x,z+.6,.12),w.pt(x+width/n,z+.6,.12),
                      w.pt(x+width/n/2,z+1.68,.12),LIGHT)
