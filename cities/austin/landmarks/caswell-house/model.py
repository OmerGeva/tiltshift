"""Caswell House · Austin, Texas."""
from math import cos, pi, sin, sqrt, tau
from art import (
    ashlar, brass, circle, leaf, lit_stone, metal, rectangle, shingle, standing_seam, warm,
)
from details import hip, roundel, sash
from skyline import tower

PLACE = {'name': 'Caswell House',
 'at': [-97.74771269, 30.27897955],
 'angle': -16.51,
 'group': 'attraction',
 'order': 68,
 'view': [0, -0.22, 6.03, 20.28, 51, -53.49],
 'detail': 67,
 'replace': [[0.27, -0.31, 3, 3]],
 'anchor': [6.75, 4.54, 17.58],
 'clear': [[14.63, 7.62, 2.29, 2.61]]}


def fascia(m,plan,z,h,tint,out=.10):
    for face in m.walls(plan):
        face.panel(face.length/2,z,face.length,h,tint,out)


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


def pickets(m,wall,z,h,color,spacing=1.98,*,base=True):
    """Return rail, top rail and slim metal uprights."""
    wall.box(wall.length/2,z+h-.09,wall.length,.09,.105,color)
    if base:
        wall.box(wall.length/2,z+.18,wall.length,.064,.074,color)
    n=round(wall.length/spacing) if m.detail else 2
    for j in range(max(n,1)+1):
        wall.box(j*wall.length/max(n,1),z,.084,.084,h,color)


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
    wall=ashlar("cdb99c")
    dress=lit_stone("efdfc0")
    trim="f6e6cb"
    slate=shingle("687276")
    seam=standing_seam("526265")
    pane=warm("435b61")
    porch="e7dac1"
    iron=metal("465249")
    plan=rectangle(.19,-.43,13.81,12.17)
    m.prism(plan,-1.9,8.75,wall)
    for z in (.91,4.62,8.37):
        fascia(m,plan,z,.27,dress)
    hip(m,.19,-.43,8.75,14.71,13.15,5.58,slate,3.32)
    # The crossing side gables are narrower than the central hip.
    for x,y,w,d,side in [(-2.86,4.35,5.79,7.62,1),(-1.79,-4.81,6.19,7.45,-1)]:
        m.box(x,y,-1.6,w,d,10.26,wall)
        gable(m,x,y,8.66,w,d,3.37,slate,wall,across=False)
        f=m.wall((x+side*w/2,y+side*d/2),(x-side*w/2,y+side*d/2))
        for u in (w*.31,w*.69):
            for z in (1.47,5.26):
                sash(f,u,z,1.21,2.61,pane,trim,arched=False)
        f.box(w/2,8.36,w+.38,.37,.29,dress)
        sash(f,w/2,8.89,.79,1.71,pane,trim)
        for i in (-1,1):
            m.wire(f.pt(w/2,12.18,.21),f.pt(w/2+i*(w/2+.31),8.4,.21),.103,dress)
    m.box(-7.45,-.52,-1.7,6.01,9.75,9.96,wall)
    gable(m,-7.45,-.52,8.26,6.01,9.75,3.41,slate,wall)
    f=m.wall((-10.47,4.35),(-10.47,-5.4))
    for j in range(3):
        for z in (1.15,4.97):
            sash(f,1.68+j*3.22,z,1.31,2.63,pane,trim)
    roundel(f,4.875,9.57,.62,pane,dress)
    for x,y in [(-4.83,-2.57),(.55,-1.58)]:
        m.box(x,y,7.61,1.34,1.21,6.62,wall)
        m.box(x,y,13.84,1.51,1.42,.49,dress,top="78716d")
    # Corner stair tower on the avenue.
    x,y,r=6.84,4.44,2.67
    tower=circle(x,y,r,16,pi/16)
    m.prism(tower,-.93,9.13,wall)
    for z,h in [(.87,.31),(4.49,.39),(8.63,.24),(9.11,.31)]:
        m.column(x,y,z,r+.14,h,dress,16,phase=pi/16)
    m.column(x,y,9.42,3.02,1.12,seam,20,2.46)
    m.column(x,y,10.54,2.46,5.49,seam,20,.15)
    m.column(x,y,16.03,.095,.89,brass("b4874f"),8)
    for i,f in enumerate(m.walls(tower)):
        if i in (0,2,4,6,14):
            sash(f,f.length/2,5.21,.8,2.67,pane,trim)
            if i==0:
                f.arch(f.length/2,.82,1.01,2.88,"6f4433",.09)
            else:
                sash(f,f.length/2,1.48,.78,2.43,pane,trim)
    p=m.wall((1.38,-6.53),(6.91,-6.53))
    for u in (1.46,3.99):
        for z in (1.58,5.22):
            sash(p,u,z,1.24,2.42,pane,trim,arched=False)
    # A clipped corner carries both levels of the gallery.
    garden=[(1.43,-8.52),(6.82,-8.52),(10.49,-4.96),(10.49,2.12),
            (7.02,2.12),(7.02,-6.47),(1.43,-6.47)]
    m.prism(garden,-.97,1.03,wall,cap=porch)
    for z in (4.65,8.26):
        m.prism(garden,z,z+.28,dress,cap=slate,bottom=True)
    for k,f in enumerate(m.walls(garden)[:3]):
        n=(2,2,3)[k]
        for j in range(n+1):
            s=f.length*j/n
            if j==n and k<2:
                continue
            for z in (1.04,4.93):
                f.box(s,z,.29,.29,3.66,dress,-.14)
                f.box(s,z+3.19,.51,.46,.22,trim,-.14)
        pickets(m,f,4.92,1.07,iron,.31)
    f=m.wall((7.12,-6.23),(7.12,1.87))
    f.arch(5.18,1.12,1.85,3.12,"804b39")
    for s,z in [(1.91,1.58),(1.91,5.24),(5.19,5.24)]:
        sash(f,s,z,1.39,2.67,pane,trim,arched=False)
    for i in range(6):
        m.box(10.73+i*.37,-1.13,-.91,.51,3.37+.17*i,1.93-.19*i,wall,top=trim)
    m.light(10.18,-1.7,3.49,4.21,"ffcc89",True)
    m.light(8.81,6.44,2.5,4.13,"ffd597")
    with m.drape():
        if m.detail:
            for u,v,rx,ry in [(4.37,-9.68,2.89,.77),(4.03,8.13,3.08,1.19),(-3,9.34,3.17,.79)]:
                flowerbed(m,u,v,.18,rx,ry,"bb6257",int(u*3))
