"""Two straight tracks above the East River in a frame centered at pylon two."""
from art import glass, lit, metal, washed
from bridges import trestle, girder
from ropeway import elevation

# Coastal survey heights in metres. The ground sample is subtracted
# at the reference tower so the wires and mobile anchors share a datum.
A=(0,-441.20,18.15)
B=(0,-360.98,59.40)
C=(0,0,90.53)
D=(0,318.83,69.27)
E=(0,493.87,37.51)
LINE=[A,B,C,D,E]
SAG=[1.25,6.2,7.5,2.1]
PLACE=dict(name="Tram stations and pylons",order=85,group="detail",angle=63.1005,
           at=[-73.95890280,40.75916003],offset=-5.823,
           view=[0,-76,48,16.67,51,139],detail=622,frame=546,
           anchor=[0,0,84.71],replace=[[0,-455,25,27],[0,504,20,19]],
           clear=[[0,-451,26,36],[0,503,22,23]])
CRIMSON=metal("de3543")
BEAM=metal("78818b")
EDGE=metal("b1bbc5")
DARK="363e49"
GLASS=glass("344f62")
WALL="9eacb6"


def location(side,station):
    for a,b,sag in zip(LINE,LINE[1:],SAG):
        if station<=b[1]+.001:
            return side*4.875,station,elevation(a[1:],b[1:],sag,station)
    raise ValueError("Station beyond tramway")


def tower(m,pt,base):
    x,y,z=pt
    trestle(m,x,y,base,z-base-6.07,(8.2,9.51),(3.24,4.69),
            round((z-base)/7.03),.562,BEAM,EDGE,DARK)
    for u in (-3.84,3.84):
        for v in (-4.46,4.46):
            m.box(x+u,y+v,base-2.24,2.19,2.46,3.26,"b2a396")
    m.box(x,y,z-6.34,16.32,5.24,.79,DARK)
    for s in (-1,1):
        p=x+s*4.875
        m.box(p,y,z-5.86,1.22,3.57,4.71,BEAM)
        m.box(p,y,z-.92,5.21,2.42,.74,DARK)
        m.box(p,y,z-.4,4.89,2.6,.27,EDGE)
        m.light(p+1.86*s,y,z+.74,4.62,"ff8972",True)
        for j in (-1,1):
            girder(m,(x+1.9*s,y+1.95*j,z-10.08),(p+1.9*s,y+1.95*j,z-6.12),.47,.41,BEAM)
            if not m.detail:continue
            m.wire((x-8.01,y+2.46*j,z-4.67),(x+8.01,y+2.46*j,z-4.67),.062,DARK)
            for k in range(13):
                xx=x+s*(.09+.643*k)
                m.wire((xx,y+2.46*j,z-5.72),(xx,y+2.46*j,z-4.64),.059,EDGE)
            for y0,y1 in ((y-9.44,y),(y,y+9.44)):
                u,v=location(s,y0),location(s,y1)
                def p1(q):
                    return q[0]+1.42*j,q[1],q[2]-.26
                girder(m,p1(u),p1(v),.35,.432,DARK)
        if m.detail:
            m.box(p,y,z+.31,1.66,2,.84,EDGE)
            m.light(p,y,z-6.65,13.21,"ffb562")


def ropes(m):
    for side in (-1,1):
        for a,b in zip(LINE,LINE[1:]):
            n=round((b[1]-a[1])/(7 if m.detail else 15))
            for i in range(n):
                def q(j,u,h):
                    station=a[1]+(b[1]-a[1])*j/n
                    x,y,z=location(side,station)
                    return x+u,y,z+h
                for u in (-1.423,1.423):
                    m.wire(q(i,u,0),q(i+1,u,0),.083,DARK)
                if m.detail:m.wire(q(i,0,.41),q(i+1,0,.41),.047,BEAM)


def station(m,end,h,floor,length,width):
    x,y,z=end
    s=1 if end==A else -1
    back=y-length*s
    m.box(x,(y+back)/2,h-1.79,width,length,floor-h+1.81,WALL)
    for k in (-1,1):
        m.box(x+width*.47*k,(y+back)/2,floor,.81,length,z-floor+1.6,WALL)
        m.box(x+(width*.47-.47)*k,(y+back)/2,z-2.74,.19,length,.93,EDGE)
        if m.detail:
            f=m.wall((x+width*.494*k,(y+back)/2-k*length/2),(x+width*.494*k,(y+back)/2+k*length/2))
            for j in range(6):
                f.panel(length*(j+.5)/6,floor+.77,length/6-.57,5.58,GLASS)
            m.light(x+k*5,y-s*3,z-3.78,13.36,"fff1bb")
            for i in (-1,1):
                m.box(x+k*4.875+i*1.42,y-s*7,z-.47,.32,16.61,.61,CRIMSON)
    m.box(x,back,floor,width,.417,z-floor+1.88,BEAM)
    m.box(x,(y+back)/2,z+1.05,width+.601,length+.66,1.33,WALL,top="d3d1c7")
    m.box(x,y-s*.57,z+.74,width+.89,1.88,2.21,BEAM)
    if end==E:
        m.box(x-10.77,y+11.17,h-1.81,7.39,6.43,11.36,WALL)
        m.box(x-10.76,y+11.15,h+9.55,7.81,6.93,.45,EDGE)


def build(m):
    station(m,A,5.1,6.55,27.6,24.7)
    station(m,E,18.9,27.1,19.7,21.0)
    tower(m,B,3.58)
    tower(m,C,5.82)
    tower(m,D,17.04)
    ropes(m)
