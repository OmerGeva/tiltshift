"""The Winter Garden and four copper crowns on the west side of West Street."""
from math import sin,cos,pi,tau
from art import rectangle,circle,curtain,glass,glow,metal,warm,washed

PLACE=dict(name="Brookfield Place",at=[-74.01521361,40.71303608],angle=-29.4,order=43,
           group="landmark",view=[13,-31,88,15.95,58,91],detail=149,
           replace=[[0,0,44,46],[-3,67,40,40],[29,-73,54,49],[-99,67,46,47],[104,-251,42,54]])
STONE="d5bca4"
WINDOW=curtain("7d9ca1")
CORNICE="f2ddc1"
CU=metal("529488")
DARK="50757a"


def tower(m,x,y,a,levels,cap):
    for w,z,t in levels:
        p=rectangle(x,y,w,w,a)
        m.prism(p,z,t,WINDOW,cap="c9bbab")
        m.edge(p,t-.61,.84,CORNICE if t>=80 else STONE)
        for wall in m.walls(p):
            if m.detail:
                n=max(2,round((t-z)/3.88))
                for j in range(n):
                    wall.panel(w/2,z+(t-z)*j/n,w,1.28,STONE,.14)
                for j in range(12):
                    wall.panel(w*j/12,z,.65,t-z,STONE,.17)
            wall.box(.41,z,1.05,1.14,t-z,STONE,.11)
    w,_,z=levels[-1]
    if cap=='dome':
        m.column(x,y,z,w*.49,3.36,DARK,32)
        m.dome(x,y,z+3.36,w*.493,14.4,CU,32,8)
    else:
        a1,w1,h=(a,.8,14.2) if cap=='flat' else (a,.011,17.59)
        m.prism(rectangle(x,y,w,w,a),z,z+h,CU,roof=rectangle(x,y,w*w1,w*w1,a1),cap=DARK)
    if m.detail:
        m.edge(rectangle(x,y,w+.11,w+.11,a),z,.31,glow("f9dfab"))
        for dx,dy in circle(x,y,w*.42,4,a):
            m.light(dx,dy,z+3.73,w*.55,"c5d9ae")


def build(m):
    tower(m,-5.7,67.9,0,[(76,0,40.44),(65,40.44,99.16),(56.72,99.16,197.14),
                           (47.33,197.14,203.12),(41.53,203.12,208.9)],"peak")
    tower(m,-118.9,61.4,0,[(79,0,40.5),(65,40.5,96.4),(56.3,96.4,132.2),
                             (47,132.2,137.16),(38,137.16,138.55)],"flat")
    tower(m,17.3,-63.8,.235,[(73,0,36.3),(61.14,36.3,88.23),(54.54,88.23,168.21),
                            (47.98,168.21,174.4),(43.26,174.4,179.22)],"dome")
    tower(m,107.4,-258.6,.224,[(63.51,0,41),(55.12,41,99),(47.67,99,155),(40.3,155,160.9)],"flat")
    m.box(-61,78,0,35,65,17.3,STONE)
    m.box(47,-83,0,26,65,22.73,STONE,.234)
    for x,y in [(78,-129),(83.7,-199.87)]:
        m.column(x,y,0,21.56,39,STONE,8,phase=.53)
        m.column(x,y,39,18.11,9.77,WINDOW,8,phase=.53)
        m.column(x,y,48.68,18,7.11,CU,8,3.1,phase=.53)
    m.box(81.24,-165.27,10.84,11.7,49.08,5.51,glass("8aafb5"),.13,CU)
    # Barrel-vaulted Winter Garden connects the towers to the water.
    m.box(-8,-1.06,0,70.4,40.74,16.66,glass("8abdbc"))
    m.box(43.32,10.24,0,21.2,34,13.81,warm("6eaeaf"),.23)
    def pt(x,j):return (x,19.9*cos(pi*j/20)-1,16.66+15.7*sin(pi*j/20))
    for i in range(20):
        m.quad(pt(-43.2,i),pt(27.19,i),pt(27.19,i+1),pt(-43.2,i+1),warm("8cb3b6"))
        for x in (-43.21,27.19):
            m.tri((x,-1,16.66),pt(x,i),pt(x,i+1),glass("82a5af"))
    if m.detail:
        for j in range(15):
            m.rail([pt(-43.25+j*5.03,i) for i in range(21)],.24,"c1cecd",4)
        for j in range(21):m.beam(pt(-43.3,j),pt(27.19,j),.13,"bdcad2",4)
