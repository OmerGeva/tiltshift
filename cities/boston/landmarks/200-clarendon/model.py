"""200 Clarendon. The V-shaped reveals run up the short ends of the glass tower."""
from math import cos, sin, tau, pi, atan2
from art import glass, mirror, warm, metal, lit

PLACE = dict(name="200 Clarendon", group="tower", order=4, at=[-71.07520616,42.34921056],
             angle=20.16,view=[8,3,118,16.75,61,178],
             reflect=[[(6.85,43.34),(-28.98,43.34)]],
             # The second mask takes only the 15 m block standing in for the plaza canopy.
             replace=[[0,0,51,60],[27.23,13.75,4,4]],detail=38)
GLASS=mirror("468aba")
BLACK="22364b"
FRAME="407393"
FLOOR="39627e"
DECK="dedfd8"
ROOF=240.71

TOWER=[(10.4,-35.85),(28.14,-35.85),(32.04,-30.42),(34.52,-35.85),(45.97,-35.85),
       (6.85,43.34),(-11,43.34),(-14.74,37.91),(-17.37,43.34),(-28.98,43.34)]
RIVER,ANNEX=4,9  # the two broad faces, northeast and southwest
FANS=[(-12.1,22),(-9.5,16.5),(-6.8,11.1),(-4,5.8),(-1.3,.1),(1.4,-5.3),(4.1,-10.8),(6.8,-16.1)]
MASTS=[(3.4,25.6,257),(8.1,6.7,264.6),(16.2,-14.3,259.8)]


def inset(ring, d):
    """Move every edge of a counterclockwise footprint inward by d metres."""
    out=[]
    n=len(ring)
    for i in range(n):
        (ax,ay),(bx,by),(cx,cy)=ring[i-1],ring[i],ring[(i+1)%n]
        a,b=atan2(by-ay,bx-ax),atan2(cy-by,cx-bx)
        k=d/(1+cos(b-a))
        out.append((bx-k*(sin(a)+sin(b)),by+k*(cos(a)+cos(b))))
    return out


def grid(w, top, step, first=1):
    """Floor lines and every second mullion."""
    for j in range(first,round(top/4)):
        w.panel(w.length/2,j*4,w.length,.194,FLOOR,.082)
    n=round(w.length/step)
    for j in range(1,n):
        w.panel(j*w.length/n,.12,.098,top-.2,FRAME,.08)


def tower(m):
    m.prism(TOWER,0,ROOF,GLASS,cap="a9b6b8")
    m.edge(TOWER,ROOF,.31,metal("99c1d2"))
    for i,w in enumerate(m.walls(TOWER)):
        if i in (1,2,6,7):
            w.panel(w.length*.5,.11,w.length,240.6,BLACK)
            if m.detail:
                for j in range(1,60):
                    w.panel(w.length/2,j*4,w.length,.194,"304c64",.17)
            continue
        if m.detail:
            grid(w,240.7,3.05,8 if i==ANNEX else 1)
        if i==ANNEX:
            # The louvered plant floor opens on this face alone.
            w.panel(w.length*.5,229.14,54.14,3.52,BLACK,.253)
            w.panel(w.length*.5,225.4,54.14,.39,FRAME,.25)
        if i==RIVER:
            w.panel(w.length*.5,.1,w.length,9,glass("2a4753"),.1)
            w.row(9,.28,5.7,2.33,warm("4b7c8b"),(w.length-24)*.5,.22)


def canopy(m):
    # A long, low glass shelter on the plaza, beside the northeast face.
    w=m.wall(TOWER[RIVER],TOWER[RIVER+1])
    w.box(51.8,.05,41.6,4.9,3.4,glass("55747c"),5.45,top=False)
    w.box(51.8,3.45,43.2,6.3,.35,metal("9db2b6"),5.45,top=glass("7f9ca3"))
    if m.detail:
        for i in range(5):
            s=34+i*8.75
            ring=[w.xy(s-1.6,3.85),w.xy(s-1.6,7.05),w.xy(s+1.6,7.05),w.xy(s+1.6,3.85)]
            for a,b in zip(ring,ring[1:]+ring[:1]):
                m.tri((*a,3.86),(*b,3.86),w.pt(s,5,5.45),glass("8fb4bd"))
        for i in range(15):
            w.panel(31.2+i*2.95,.1,.11,3.34,"6d858b",7.95)


def roof(m):
    m.prism(inset(TOWER,3),ROOF+.02,ROOF+.24,DECK)
    face=atan2(-79.19,39.38)
    for x,y in FANS:
        m.column(x,y,ROOF+.24,2.45,.32,"c3cbc9",16 if m.detail else 8,cap="323d43")
        if m.detail:
            z=ROOF+.62
            for i in range(9):
                a=tau*i/9
                p,q,r=((x+d*cos(a+t),y+d*sin(a+t),z) for d,t in ((.45,0),(2.15,-.11),(2.15,.13)))
                m.tri(p,q,r,"b9c4c5")
            m.column(x,y,ROOF+.56,.5,.14,"69777c",8)
    # The window-washing rig, parked along the middle of the roof.
    m.box(14,-1.6,ROOF+.24,3.6,2.8,3.4,"59696e",-.35)
    m.beam((5.4,4.4,ROOF+2.7),(23.5,-2.4,ROOF+3.7),.42,"4d5c62",4)
    for x,y,top in MASTS:
        m.column(x,y,ROOF+.24,.42,top-ROOF-.24,"9aadb1",6,.13)
        m.column(x,y,top,.34,.52,lit("ff6c61"),6)
        m.light(x,y,top+.3,5.4,"ff5243",True)
    if not m.detail:
        return
    for d in (1.1,2.75):
        m.edge(inset(TOWER,d),ROOF+.3,.09,"7d8c90",4)
    # A dark walkway between the fans and the open part of the roof.
    m.box(2.4,5.4,ROOF+.28,62,1.3,.07,"6b7f78",face)
    m.beam((14,-1.6,ROOF+3.5),(14,-1.6,ROOF+5.5),.28,"4d5c62",5)
    for x,y,w,d,h in ((13.5,-28.7,1.8,2.5,3.4),(10.4,19.1,1.3,2.2,2.7),
                      (19.8,-25.5,1.1,1.5,3.7),(-3.2,32.4,1.2,1.1,3.6)):
        m.box(x,y,ROOF+.24,w,d,h,"b7c0bf")
    for x,y,top in MASTS:
        for k in range(3):
            z=top-3.2-k*3.4
            for a in (.4,.4+tau/3,.4+2*tau/3):
                m.box(x+.72*cos(a),y+.72*sin(a),z,.24,.5,1.9,"e4e7e2",a)


def annex(m):
    ring=[(-29,-35.85),(10.41,-35.85),(-28.97,43.44)]
    m.prism(ring,0,30.6,GLASS,cap=DECK)
    m.edge(ring,30.6,.34,"bdcdd0")
    if m.detail:
        for i in (0,2):
            grid(m.wall(ring[i],ring[(i+1)%3]),30.6,3.05)
    # Seven scoop skylights follow the Trinity Place edge.
    for x,y in ((3.9,-7.6),(0,0),(0,9.7),(.3,19.75),(0,29.45),(.2,39.25),(.25,48.55)):
        high=[(-25.5,-22.05),(-27.2,-22.85),(-25.85,-26),(-24.1,-25.15)]
        low=[(-22.2,-24.3),(-23.6,-21.3)]
        top=[(a+x,b+y,34.5) for a,b in high]+[(a+x,b+y,32.5) for a,b in low]
        for p,q in zip(top,top[1:]+top[:1]):
            m.quad((p[0],p[1],30.62),(q[0],q[1],30.62),q,p,"6f7f84")
        m.quad(*top[:4],"5a6a70")
        m.quad(top[0],top[3],top[4],top[5],glass("36525e"))
    m.prism([(-17.75,5.25),(-10,-10.1),(-5.35,-7.75),(-13.15,7.6)],30.62,33.5,"c4ccca",cap="e6e7e1")
    if m.detail:
        for i in range(6):
            t=(i+.6)/6.2
            m.column(-15.45+7.77*t,6.43-15.36*t,33.5,.92,.2,"aab4b3",10,cap="3a464b")
        a=atan2(-79.19,39.38)
        for i,n in enumerate((10,13,15,15,12)):
            m.box(-3.2-2.15*i,-20.5-1.07*i,30.68,n,1.15,.42,"77817a",a)


def build(m):
    tower(m)
    roof(m)
    annex(m)
    canopy(m)
