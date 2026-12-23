"""Mayfield Park and Preserve · Austin, Texas."""
from math import atan2, cos, sin, sqrt, tau
from art import ashlar, leaf, lit_stone, pavers, scale, standing_seam, warm, water
from details import bench, hip, sash

PLACE = {'name': 'Mayfield Park and Preserve',
 'at': [-97.77110383, 30.31295366],
 'angle': 35.1,
 'group': 'attraction',
 'order': 44,
 'view': [7.4, -16.5, 2, 18.963, 42, -55.1],
 'detail': 67,
 'replace': [[1.61, 1.7, 3, 3]],
 'anchor': [5, -6, 6.63],
 'clear': [[0, -6, 32, 39], [21, -32, 34, 33], [-8.3, -26, 23, 17]]}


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
    paint=lit_stone("fff4db")
    green="426858"
    tin=standing_seam("748b86")
    rock=ashlar("c5ac89")
    pane=warm("426363")
    gravel=pavers("ddc698")
    with m.drape():
        m.cap([(-18,13),(-17,-25),(-7,-37),(9,-50),(33,-50),(41,-13),(35,1),(14,12)],
              .135,"94b85e")
        for x,y,h in [(-12,6,12),(-10,-10,8),(13,5,11),(16,-5,10),(21,-14,11),
                      (24,-19,9),(36,-25,11),(36,-34,9),(9,-42,10),(-3,-31,7.3)]:
            m.tree(x,y,.17,h,"palm")
        for j in range(6):
            m.tree(-15,-23+5.7*j,.18,5.63+j%3,"oak")
    # Low spreading main roof and cross wing, square inset porch.
    m.box(-.1,4.73,-1.8,20.86,11.23,5.12,paint,top=False)
    m.box(5.9,-5.52,-1.8,9.35,9.69,5.15,paint,top=False)
    hip(m,-.1,4.82,3.31,21.83,12.28,1.72,tin,14.68)
    gable(m,5.83,-4.41,3.36,9.69,12.61,1.86,tin,paint,over=.4,across=False)
    m.box(-2.29,-4.21,-1.11,7.23,7,1.72,rock,top="b3916a")
    m.box(-2.37,-4.11,3.19,7.67,7.69,.21,green,top=tin)
    for j in range(4):
        x=-5.72+j*2.27
        m.box(x,-7.49,.61,.21,.21,2.59,paint)
        m.box(x,-7.49,.61,.39,.39,.83,green)
    for j in range(4):
        m.box(-2.31,-7.84-j*.41,-1.21,3.23,.51,1.66-j*.16,paint,top=rock)
    m.box(-5.46,6.12,3.6,1,.91,2.21,rock,top="837664")
    for w,n in [(m.wall((-10.56,-.91),(1.15,-.91)),5),(m.wall((10.6,-10.29),(10.6,10.2)),8),
                (m.wall((1.21,-10.4),(10.59,-10.4)),4),(m.wall((10.34,10.36),(-10.5,10.36)),8),
                (m.wall((-10.56,10.29),(-10.56,-.89)),4)]:
        for j in range(n):
            s=w.length*(j+.5)/n
            sash(w,s,1.15,1.23,1.47,pane,green,arched=False)
            if m.detail:
                w.box(s,1.03,1.54,.25,.14,paint,.08)
    m.light(-1.56,-6.7,2.84,5.17,"ffd595",True)
    for x,y in [(-12,-5),(13,-7),(5,-13)]:
        m.light(x,y,1.51,4.77,"ffce83")
    # A limestone path leads through the rose beds into the water garden.
    garden=[(-5.93,-9),(2.7,-9.21),(12,-16),(24,-20),(36,-21),(36,-36),(30,-45),
            (17,-45),(10,-46),(7,-29),(-5.93,-20)]
    m.prism(garden[::-1],-1.47,.15,rock,cap=gravel)
    for a,b in [((-16,-13),(-16,-31)),((-16,-31),(4,-31)),((5,-48),(31,-48)),
                ((31,-48),(39,-37)),((39,-37),(39,-18)),((39,-18),(17,-15))]:
        w=m.wall(a,b)
        with m.drape():
            w.box(w.length/2,0,w.length,.54,1.29,rock,top="dfcb9c")
            for i in range(0,round(w.length),6):
                w.box(i,0,.83,.83,1.5,rock,top="ead4ab")
    # Each petal tips toward the middle, with a short connecting channel.
    cx,cy=21.92,-33.58
    for i,(x,y,r) in enumerate([(15.91,-28,4.14),(29.21,-27.57,4.73),
                                 (27.62,-38.79,3.94),(14.68,-39.63,4.91),(cx,cy,3.38),
                                 (2.69,-18.41,3.49)]):
        n=30 if m.detail else 14
        beta=atan2(cy-y,cx-x)
        if i<4:
            m.box((cx+x)*.5,(cy+y)*.5,.174,8.27,.86,.056,water("419694"),beta)
        ring=[]
        for j in range(n):
            a=tau*j/n
            if i==5:
                u=5.79*cos(a)
                v=2.13*sin(a)*(1+.32*cos(2*a))
                ring.append((x+u*.61+v*.792,y-u*.792+v*.61))
            else:
                amount=1 if i==4 else 1+.12*cos(3*(a-beta))
                ring.append((x+r*amount*cos(a),y+r*amount*sin(a)))
        m.prism(ring,.15,.35,rock,cap="f0deb1")
        m.cap(scale(ring,.91,x,y),.396,water("4a9a90"))
        if m.detail:
            for j in range(8):
                a=2.38*j
                u=x+r*.54*cos(a)
                v=y+r*.51*sin(a)
                if i==5:
                    u=x+.98*cos(a)
                    v=y+.98*sin(a)
                for k in range(3):
                    m.column(u+.34*cos(2.1*k),v+.32*sin(2.1*k),.4,.281,.04,"739849",7)
                m.column(u,v,.43,.17,.11,"ffd1b9",7,.23)
            m.light(x,y,1.43,4.02,"e3c89c")
    with m.drape():
        for j in range(6):
            x=-12+5*(j%2)
            y=-15-j//2*5.98
            flowerbed(m,x,y,.24,1.83,2.41,["ef7958","e8b7de","f8af34"][j%3],j)
    if m.detail:
        # Small, blue-necked peafowl beside the pools.
        for x,y,a in [(9,-22,.94),(24,-44,3.13),(-1,-11,1.17)]:
            m.ellipsoid(x,y,.77,.49,.27,.32,"176f7d",9,5,a)
            m.ellipsoid(x-.68*cos(a),y-.68*sin(a),.58,.78,.33,.12,"387943",9,5,a)
            m.beam((x,y,.74),(x+.36*cos(a),y+.36*sin(a),1.24),.155,"176597",7,.088)
            m.ellipsoid(x+.4*cos(a),y+.4*sin(a),1.29,.16,.12,.12,"1669ac",8,4,a)
            for s in (-.08,.08):
                m.wire((x+s,y,.21),(x+s,y,.64),.032,"887041")
        for x,y in [(1,-25),(10,-16),(32,-39),(34,-32)]:
            bench(m,x,y,.19,2.36,-.42)
