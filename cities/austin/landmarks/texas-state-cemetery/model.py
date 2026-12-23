"""Texas State Cemetery · Austin, Texas."""
from math import cos, pi, sin, sqrt, tau
from art import ashlar, leaf, metal, pavers, rectangle, warm
from details import archway, bench, sash

PLACE = {'name': 'Texas State Cemetery',
 'at': [-97.72650368, 30.26703822],
 'angle': -22.1,
 'group': 'attraction',
 'order': 55,
 'view': [13.27, 0.9, 2.6, 18.904, 46, 85.1],
 'detail': 67,
 'replace': [[-6.44, 4.1, 3, 3]],
 'anchor': [-8, 19.1, 8.2],
 'clear': [[-7, -2, 16, 82], [8, 28, 17, 15], [22, -12, 35, 37]]}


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
    cream=ashlar("ddcba7")
    sand="bda279"
    white="f8edcc"
    red=ashlar("a66150")
    pane=warm("494d44")
    green=metal("285950")
    # Barracks and return. A passage opens into the grounds at the north end.
    for y1,y2 in [(-39.12,13.08),(20.84,38.22)]:
        h=y2-y1
        y=(y1+y2)/2
        plan=rectangle(-8.71,y,7.06,h)
        m.prism(plan,-2.16,4.36,cream,cap="bca78b")
        for side in (-1,1):
            f=m.wall((-8.71+side*3.54,y-side*h/2),(-8.71+side*3.54,y+side*h/2))
            n=round(f.length/4.52)
            for j in range(n):
                s=(j+.5)*h/n
                if j%4==2:
                    f.arch(s,1.17,1.96,2.37,pane)
                    if m.detail:
                        archway(f,s,2.53,1.04,.24,.23,sand,white,.24,8)
                else:
                    sash(f,s,2.16,.81,.98,pane,sand,arched=False)
            f.box(h/2,4.34,h,.52,.23,white,.12)
            if m.detail:
                for j in range(n+1):
                    f.box(j*h/n,.08,.34,.58,4.51,sand,.18,top=white)
    m.box(-.72,33.7,-2.38,9.89,3.72,6.46,cream)
    m.box(5.84,32.78,-1.67,9.69,9.56,6.07,cream,pi/4)
    m.box(5.84,32.78,4.31,10.04,9.92,.36,white,pi/4,top="c39c7e")
    for w in m.walls(rectangle(5.84,32.78,9.69,9.56,pi/4)):
        w.arch(w.length/2,1.06,2.08,2.83,pane)
        for s in (1.68,w.length-1.68):
            w.panel(s,2.21,.71,1.28,pane)
    # Unlettered curved iron gateway over the Navasota walk.
    f=m.wall((-11.17,20.62),(-11.17,13.23))
    for v in (13.4,20.45):
        m.box(-11.31,v,-1,1.94,1.52,5.32,cream)
        m.box(-11.31,v,4.32,2.19,1.77,.35,white)
        m.column(-11.31,v,4.66,.57,.44,cream,8,.26)
    for h in (3.61,4.54):
        for j in range(18):
            def top(q):
                return f.pt(3.71+3.41*cos(q*pi/18),h+1.78*sin(q*pi/18))
            m.wire(top(j),top(j+1),.123,green)
            if m.detail and h>4:
                x,y,z=top(j)
                m.wire((x,y,z),(x,y,z-.93),.051,green)
    for x,y in [(-13.5,12),(-13.5,22),(4.39,26),(-4,-5),(-5,-24)]:
        m.light(x,y,3.33,6.76,"ffce87",True)
    with m.drape():
        m.cap([(-4.81,-44.4),(37,-47),(45,-21),(39,30),(16,43),(-3.88,37)],.145,"99b66c")
        for pts in [[(-14.4,16.88),(3.6,17.14),(16,11.36),(37.4,2.57)],
                    [(2.91,17.1),(-1.47,-10.8),(12,-22.51),(21.6,-38.83)],
                    [(10.31,13.81),(19.82,25.6),(20.7,36.42)]]:
            for a,b in zip(pts,pts[1:]):
                w=m.wall(a,b)
                w.box(w.length*.5,.16,w.length+1.02,2.66,.084,pavers("d8c297"))
        for x,y in [(39,16),(33,19),(17,7),(27,36),(1,26),(4,6),(4,-14),(-3,-27),
                    (39,-24),(34,-42),(9,-30),(-3,1),(34,32)]:
            m.tree(x,y,.21,6+x%5,"oak" if y%3 else "elm")
        for i in range(7 if m.detail else 4):
            for j in range(10 if m.detail else 6):
                x=8.1+i*(4.3 if m.detail else 7.2)
                y=-1.3-j*(3.31 if m.detail else 5.5)
                if x<19 and y< -17:
                    continue
                t=(i*7+j*17)%5
                m.box(x,y,.17,1.36,.72,.27,sand,top=white)
                m.box(x,y,.42,1.06,.31,.71+.13*t,white if t else "b2aaa0")
                if m.detail:
                    m.box(x,y,.91+.13*t,.81,.37,.32,white)
        for j in range(3):
            m.box(11,-32.4-j*3.91,.22,12.31,.53,1.67,red,top="e4c0ae")
        if m.detail:
            for i in range(4):
                flowerbed(m,-2.16,8.4-i*8,.2,1.27,2.31,["bd5045","e5b349"][i%2],i)
            for x,y in [(3,15),(13,15),(21,9),(7,25)]:
                bench(m,x,y,.23,2.36,-.53)
