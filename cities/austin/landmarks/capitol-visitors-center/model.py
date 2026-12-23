"""Capitol Visitors Center – General Land Office · Austin, Texas."""
from math import cos, pi, sin
from art import ashlar, lit_stone, rectangle, shingle, warm
from details import roundel, sash, shrub

PLACE = {'name': 'Capitol Visitors Center – General Land Office',
 'at': [-97.7392939, 30.27265992],
 'angle': -16.64,
 'group': 'attraction',
 'order': 66,
 'view': [0, 0.05, 8.99, 19.729, 54, 58.64],
 'detail': 67,
 'replace': [[-0.0, 0.0, 3, 3]],
 'anchor': [0, 0, 20.73]}


def gable(m,x,y,z,w,d,rise,roof,wall,*,over=.32,across=True):
    """Pair of pitches and end walls on a rectangular plan."""
    def p(u,v,h):
        return (x+u,y+v,z+h) if across else (x-v,y+u,z+h)
    a,b=(w/2,d/2) if across else (d/2,w/2)
    for s in (-1,1):
        m.tri(p(a*s,-b,0),p(a*s,b,0),p(a*s,0,rise),wall)
        k=a+over
        d0=(b+over)*s
        m.quad(p(-k,0,rise),p(k,0,rise),p(k,d0,-over*rise/b),p(-k,d0,-over*rise/b),roof)


def build(m):
    white=ashlar("dfd5bc")
    trim=lit_stone("f5ecd7")
    cap="fff3dc"
    slate=shingle("66747f")
    pane=warm("425766")
    m.box(0,0,-2.4,19.14,30.24,16.49,white)
    gable(m,0,0,14.09,19.14,20.41,4.6,slate,white,across=False)
    for sign in (-1,1):
        gable(m,0,sign*9.85,14.09,19.14,10.54,4.58,slate,white,over=.13)
    for k,f in enumerate(m.walls(rectangle(0,0,19.14,30.24))):
        n=9 if k%2 else 5
        span=f.length/n
        for z,h,d in [(1.19,.41,.34),(7.44,.46,.4),(13.14,.22,.38),(13.73,.47,.58)]:
            f.box(f.length/2,z,f.length+d,d,h,trim)
        for i in range(n):
            u=(i+.5)*span
            if k in (1,3) and i==4:
                f.arch(u,1.23,3.17,5.79,trim,.13)
                f.arch(u,1.22,2.71,5.31,pane,.22)
                f.panel(u,1.27,2.38,3.64,"856249",.26)
                f.box(u,1.27,.13,.11,3.86,cap,.34)
                roundel(f,u,5.73,.68,pane,cap,.27,.1)
            else:
                sash(f,u,2.23,1.56,4.05,pane,trim)
            sash(f,u,8.17,1.64,4.14,pane,trim)
            if m.detail:
                for z in (5.49,11.52):
                    if z<6 and k%2 and i==4:
                        continue
                    for j in range(8):
                        p=pi*j/8
                        q=pi*(j+1)/8
                        m.wire(f.pt(u+1.09*cos(p),z+1.09*sin(p),.21),f.pt(u+1.09*cos(q),z+1.09*sin(q),.21),.089,trim)
            if i%3==0:
                f.box(i*span+.12,1.51,.51,.36,11.99,trim,.067)
        if k%2:
            for t in (-1,1):
                s=f.length/2+9.85*t
                # Four raised, stepped parapets over the transverse roof pitches.
                for j in range(-4,5):
                    top=19.26-.71*abs(j)
                    f.box(s+1.14*j,14.09,1.14,.48,top-14.09,white,.06)
                    f.box(s+1.14*j,top,1.15,.67,.24,trim,.07)
                for j in (-1,0,1):
                    sash(f,s+j*1.75,15.04,.87,2.38-.48*abs(j),pane,trim,.38)
                for j in (-1,1):
                    f.box(s+4.94*j,.47,.74,.64,16.19,white,.17)
                    f.box(s+4.94*j,16.66,.96,.83,.51,cap,.16)
        else:
            for t in (-1,1):
                f.box(f.length/2+7.56*t,13.91,.65,.6,1.18,trim)
    for side in (-1,1):
        m.box(10.33*side,0,-1.73,1.56,5.41,3.01,white,top=trim)
        for j in range(11 if side<0 else 7):
            m.box(side*(11.19+.37*j),0,-1.74,.46,5.42+.14*j,2.93-j*.183,white,top=trim)
        for y in (-10,0,10):
            m.light(side*10.83,y,3.25,6.91,"ffd190")
        if m.detail:
            with m.drape():
                for sign in (-1,1):
                    for i in range(7):
                        shrub(m,10.95*side,sign*(4.76+i*1.53),.18,.78,"799855")
