"""Elisabet Ney Museum · Austin, Texas."""
from math import cos, sin, sqrt, tau
from art import ashlar, glass, leaf, lit_stone, metal, rectangle, standing_seam, warm
from details import hip, sash, shrub

PLACE = {'name': 'Elisabet Ney Museum',
 'at': [-97.72627808, 30.30665579],
 'angle': -30.47,
 'group': 'attraction',
 'order': 59,
 'view': [0.21, 0.08, 5.5, 20.406, 53, 49.47],
 'detail': 67,
 'replace': [[0.64, 1.39, 3, 3]],
 'clear': [[0.3, 0.07, 25.87, 18.58], [-6, -12, 3.22, 3.21]],
 'anchor': [4.24, -4.73, 13.7]}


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


def flowerbed(m,x,y,z,rx,ry,bloom,seed=0,*,mulch="638644",curb="c8ad86"):
    """An oval bed with clusters of color raised above the leaf plane."""
    n=16 if m.detail else 9
    ring=[(x+rx*cos(i*tau/n),y+ry*sin(i*tau/n)) for i in range(n)]
    m.prism(ring,z-.21,z+.19,curb,mulch)
    if m.detail:
        for j in range(min(19,round(rx*ry*2)+2)):
            a=j*2.39996+seed
            r=.85*sqrt((j+1)/(min(19,round(rx*ry*2)+2)))
            u,v=x+r*rx*cos(a),y+r*ry*sin(a)
            w=.24+.16*abs(sin(a*3))
            m.dome(u,v,z+.16,w,.39,leaf(mulch),5,2)
            m.dome(u+w*.13,v,z+.45,w*.8,.22,bloom if j%3 else "ffd889",5,2)


def build(m):
    limestone=ashlar("cebd9a")
    light=lit_stone("ead9b9")
    ledge="f3dfbf"
    seam=standing_seam("878a7c")
    pine="62432f"
    pane=warm("475b60")
    for x,y,w,d,h in [(-7.19,3.26,6.43,4.82,4.86),(-1.55,1.22,7.11,10.26,6.49),
                      (6.08,2.03,8.7,8.23,8.83),(4.31,-4.55,4.43,4.64,11.82)]:
        m.box(x,y,-1.22,w,d,h+1.22,limestone,top=seam)
        for f in m.walls(rectangle(x,y,w,d)):
            f.box(f.length/2,h-.19,f.length+.28,.29,.23,light)
            f.box(f.length/2,h,f.length+.42,.37,.14,ledge)
            f.box(f.length/2,.31,f.length+.08,.15,.39,light)
        if h>8:
            for f in m.walls(rectangle(x,y,w,d)):
                f.box(f.length/2,4.23,f.length+.16,.17,.14,light)
    # Compact portico in front of the tall studio.
    m.box(-.81,-5.44,-.6,4.91,3.21,1.6,light,top="d6c3a1")
    for i in range(5):
        m.box(-.92,-7.21-i*.351,-.32,.14+4.68+i*.122,.41,1.19-.183*i,limestone,top=ledge)
    for x in (-2.91,1.27):
        for y in (-6.61,-4.31):
            m.box(x,y,.95,.58,.56,2.86,light)
            m.box(x,y,3.72,.79,.69,.25,ledge)
    m.box(-.81,-5.43,3.94,5.21,3.59,.36,light,top=ledge)
    hip(m,-.81,-5.43,4.3,5.64,3.86,1.09,metal("687779"))
    gate=m.wall((-5.1,-3.93),(1.99,-3.93))
    gate.box(4.28,1.01,2.01,.21,2.75,pine)
    gate.arch(4.28,2.69,1.81,1.06,pane,.14)
    gate.panel(4.28,1,.087,2.39,light,.19)
    sash(gate,1.42,1.56,1.08,2.52,pane,light,arched=False)
    f=m.wall((-10.43,.83),(-5.14,.83))
    for j in range(2):
        sash(f,1.34+j*2.63,1.39,1.27,2.36,pane,light,arched=False)
    for f in [m.wall((10.46,-2.08),(10.46,6.13)),m.wall((10.41,6.18),(2.04,6.18)),
              m.wall((6.54,-2.11),(10.41,-2.11))]:
        n=3 if f.length>5 else 2
        for i in range(n):
            for z in (1.26,5.15):
                sash(f,f.length*(i+.5)/n,z,1.17,2.43,pane,light,arched=False)
    # The gallery receives north light through a tall bank of panes.
    f=m.wall((1.96,6.39),(-5.06,6.39))
    for j in range(5):
        sash(f,.79+j*1.36,2.25,1.01,3.57,pane,light,arched=False)
    m.box(-1.54,1.68,6.53,4.75,2.61,.34,ledge)
    gable(m,-1.54,1.68,6.87,4.69,2.58,.59,glass("84b2b2"),pine,over=.04)
    # Narrow openings and parapet of the stair tower.
    for k,f in enumerate(m.walls(rectangle(4.31,-4.55,4.43,4.64))):
        f.box(f.length/2,11.94,f.length+.14,.33,.38,limestone)
        for j in range(4):
            f.box((j+.5)*f.length/4,12.32,.61,.36,.39,light)
        for z in (1.57,5.32,8.73):
            if z<8 and k in (2,3):
                continue
            for i in (1.43,2.94):
                sash(f,i,z,.73,2.17,pane,ledge,arched=False)
        if m.detail:
            for j in range(10):
                f.box(.125,1.12+j*.96,.52,.28,.34,light)
    for x,y,z in [(-.87,-6.41,3.61),(5.13,-7,1.22),(9.73,-2.5,1.39),(-6,.19,1.51)]:
        m.light(x,y,z,4.22,"ffcf8b",True)
    with m.drape():
        m.cap(rectangle(-.01,.23,23.45,18.47),.124,"a8b564")
        for x,y in [(-10.1,-3.58),(7.21,8.21),(-6.56,8.59),(11.79,-4.84)]:
            m.tree(x,y,.17,6.51,"elm")
        if m.detail:
            for i in range(5):
                shrub(m,7.53+i*.75,-2.87,.18,.61,"7a8f47")
            for x,y in [(-5.5,-4.87),(-8.39,-.42),(7.86,-6.18)]:
                flowerbed(m,x,y,.19,1.1,.77,"e69358",round(x))
