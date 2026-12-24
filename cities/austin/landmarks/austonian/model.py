"""The Austonian · Austin, Texas."""
from math import cos, pi, sin, tau
from art import ashlar, curtain, curved_glass, edges, glass, metal, turf, washed, water, window
from architecture import arcade

PLACE = {'name': 'The Austonian',
 'at': [-97.74449253, 30.26479538],
 'angle': -17.91,
 'group': 'building',
 'order': 26,
 'view': [-6, 0, 96, 17.446, 48, 141.91],
 'detail': 67,
 'replace': [[-0.1, 0.19, 3, 3]],
 'anchor': [-8, -1, 208]}

DECK, LIFT, STEP, SHOULDER, ROOF, PEAK = 28.3, 32.4, 138.2, 173.8, 189.5, 208.2
FLOOR = 3.41
CX, CY = -8.3, -.7

# Half-widths of the plate at distances from its middle, read from lidar slices.
LOWER = [(2.4,14.6),(7,14.15),(11.5,13.25),(15.6,12),(19.8,10.4),(21.8,8.4),(23.6,5.6),(24.9,2)]
MIDDLE = [(2.4,13.5),(7,12.75),(12.8,12.3),(15.6,11.9),(19.8,10.2),(21.2,7),(22.8,4.6),(24.2,2)]
UPPER = [(2.4,13.4),(7,12.55),(12,11.6),(15.6,10.6),(19.8,8.6),(21.2,6.8),(22.8,4.6),(24.2,2)]


def plate(half):
    """Counterclockwise from the south tip. Edges 7 and 23 face the avenue and alley."""
    east=[(CX+w,CY-d) for d,w in half[::-1]]+[(CX+w,CY+d) for d,w in half]
    return east+[(2*CX-x,2*CY-y) for x,y in east]


def span(j):
    """Distance of an edge from the middle bay of its long face, 0 to 7, and 8 at a tip."""
    j%=16
    return 8 if j==15 else abs(j-7)


def parapet(m,ring,z,top,paint,inset=.45):
    """An open rim with a real inner face around a flat roof."""
    inner=[]
    n=len(ring)
    for i,(x,y) in enumerate(ring):
        a,b=m.wall(ring[i-1],(x,y)),m.wall((x,y),ring[(i+1)%n])
        u,v=a.sn+b.sn,-a.cs-b.cs
        k=inset*2/(u*u+v*v)
        inner.append((x-u*k,y-v*k))
    m.sides(ring,z,ring,top,paint)
    m.sides(inner[::-1],z,inner[::-1],top,paint)
    for (a,b),(c,d) in zip(edges(ring),edges(inner)):
        m.quad((*a,top),(*b,top),(*d,top),(*c,top),paint)


def podium(m):
    stone=ashlar("ddcfb4")
    trim="e9dfca"
    dark=glass("36434c")
    room=window("66757c")
    teal=curtain("6f9ca3")
    # The corner is cut back at Congress Avenue and Second Street.
    ring=[(-23.8,-27.8),(19.5,-27.8),(19.5,-23.7),(23.8,-23.7),(23.8,27.8),(-23.8,27.8)]
    arcade(m,ring,6.5,stone,curtain("34454f"),bay=5.3,cap=False)
    m.prism(ring,6.5,DECK,stone,"cfc6b4")
    parapet(m,ring,DECK,29.3,trim)
    wide,slim=4.6,1.8
    rows={
        3:[(2.3,4.2,teal),(8.1,wide,dark),(14.2,wide,dark),(18.9,slim,dark),(24.8,6.8,teal),
           (30.7,slim,dark),(35.3,wide,dark),(41.3,wide,dark),(46,slim,dark)],
        0:[(5.9,slim,dark),(10.5,wide,dark),(16.5,wide,dark),(22.6,4.7,teal),
           (28.8,wide,dark),(34.8,wide,dark),(39.3,slim,dark)],
        5:[(6,slim,dark),(11,slim,dark),(16,3.6,dark),(21.3,3.6,dark),(27.8,5.4,dark),
           (34.3,3.6,dark),(39.6,3.6,dark),(44.6,slim,dark),(49.6,slim,dark)],
        4:[(9,slim,dark),(18,slim,dark),(29.6,slim,dark),(38.6,slim,dark)],
        1:[(2.05,2.6,teal)],2:[(2.15,2.7,teal)]}
    for i,w in enumerate(m.walls(ring)):
        for s,width,paint in rows[i]:
            w.panel(s,8.9,width,15.8,paint,.09)
            # A few rooms stay lit, in the same bays at both scales.
            for k in range(5):
                for q in range(max(1,round(width/1.55))):
                    if paint is dark and (7*i+5*k+3*q+round(s))%11==0:
                        w.panel(s-width/2+1.55*q+.8,9.15+3.16*k,1.2,2.1,room,.11)
            if not m.detail:
                continue
            for k in range(1,5):
                w.panel(s,8.9+3.16*k-.2,width,.4,"596870" if paint is dark else "c2d3d3",.13)
            for k in range(1,round(width/1.55)):
                w.panel(s-width/2+1.55*k,8.9,.13,15.8,"75838a",.16)
        if i in (0,3):
            for k in range(5):
                if m.detail:
                    w.panel(49.3 if i==3 else 2.6,9.8+3.16*k,1.15,1.35,dark,.09)
        w.panel(w.length/2,25.9,w.length+.2,.42,trim,.24)
        w.panel(w.length/2,28.5,w.length+.4,.8,trim,.3)
        if m.detail and i in (0,3):
            for s,width,paint in rows[i]:
                if width>4:
                    w.box(s,4.55,width+.5,1.9,.2,metal("7f999c"),.95)


def terrace(m):
    """The tenth-floor garden, with its long, slender pool on the avenue side."""
    x,y,w,d=18,-.05,3,22.9
    m.box(x,y,DECK,w+1.5,d+1.5,.16,"eee6d4",bottom=False)
    m.box(x,y,DECK+.16,w,d,.1,"eee9d6",top=water("57baca"),bottom=False)
    m.box(10.1,-.5,DECK,4,1.7,.4,"eee6d4",top=water("57baca"),bottom=False)
    for a,b,p,q in [(8.5,-25.6,19,2.2),(8,23.6,26,3),(13.1,11.8,3.2,3.2),(13.1,-11.2,3.2,3.2)]:
        m.box(a,b,DECK,p,q,.7,"b8b1a3",top=turf("729754"),bottom=False)
        count=max(1,round(p/4.6))
        for i in range(count):
            m.tree(a+((i+.5)/count-.5)*p,b,DECK+.7,3.1+(i*7)%4*.4,"oak")
    if m.detail:
        for i in range(9):
            b=y+(i-4)*2.45
            m.box(21.8,b,DECK+.1,1.95,.95,.35,"f6efdd",bottom=False)
            m.box(22.55,b,DECK+.45,.5,.95,.4,"fffaf0",bottom=False)


def shaft(m):
    blue=curved_glass("497b98")
    pale="d3dadb"
    pier="c6cfd1"
    recess=glass("34495a")
    low,mid,high=[plate(p) for p in (LOWER,MIDDLE,UPPER)]
    # The apartments stand clear of the garden on a recessed glazed floor.
    core=[(CX+(x-CX)*.9,CY+(y-CY)*.94) for x,y in low]
    m.prism(core,DECK,LIFT,curtain("40586a"),cap=False)
    if m.detail:
        for x,y in low[::2]:
            m.column(CX+(x-CX)*.965,CY+(y-CY)*.975,DECK,.5,LIFT-DECK,pier,8,cap=False)
    m.prism(low,LIFT,STEP,blue,pier)
    m.prism(mid,STEP,SHOULDER,blue,pier)
    m.prism(high,SHOULDER,ROOF,blue,"d8d6cc")
    parapet(m,high,ROOF,190.3,pale)
    every=1 if m.detail else 3
    for ring,z,top,start,count in ((low,LIFT,STEP,0,31),(mid,STEP,SHOULDER,0,10),
                                   (high,SHOULDER,ROOF,0,5)):
        height=(top-z)/count
        for j,(a,b) in enumerate(edges(ring)):
            w=m.wall(a,b)
            c,s=w.length/2,span(j)
            # Balconies climb the middle of both long faces and the four corners.
            if s==0 or (s==5 and ring is low):
                w.panel(c,z,w.length,top-z,recess,.05)
                for q in (.42,w.length-.42):
                    w.box(q,z,.84,.55,top-z,pier,.27)
                for k in range(0,count,every):
                    h=z+k*height
                    if m.detail:
                        w.box(c,h,w.length-1.5,.95,.3,pale,.47)
                        w.panel(c,h+.3,w.length-1.7,.95,glass("8fb0bd"),.86)
                    else:
                        w.panel(c,h,w.length-1.6,.9,pale,.4)
                continue
            # A pale grid of square windows replaces the curtain wall above the step.
            grid=ring is not low and (s<=2 if ring is mid else s<=4)
            if grid:
                for k in range(count):
                    w.panel(c,z+k*height,w.length,1.2,pale,.12)
                n=max(1,round(w.length/2.1))
                for k in range(n+1):
                    if m.detail or k in (0,n):
                        w.panel(min(max(k*w.length/n,.3),w.length-.3),z,.6,top-z,pale,.13)
            else:
                for k in range(0,count,every):
                    w.panel(c,z+k*height,w.length,.36,pale,.1)
                if m.detail and w.length>3:
                    for k in range(1,round(w.length/2.2)):
                        w.panel(k*w.length/round(w.length/2.2),z,.11,top-z,"8ba2ad",.07)
        rim=.75 if ring is low else .5
        for a,b in edges(ring):
            w=m.wall(a,b)
            w.panel(w.length/2,top-rim,w.length,rim,pale,.16)


def crown(m):
    """An oval glass drum sliced by a shallow vault. Its ends rise above its sides."""
    n=32
    ring=[(CX+12*cos(tau*(j+.5)/n),CY-.1+15.9*sin(tau*(j+.5)/n)) for j in range(n)]
    def rise(x):
        return PEAK-.72*max(0,abs(x-CX)-4.5)
    skin=washed("b0cdd8")
    silver=metal("d3dee1")
    # Low plant rooms fill the narrow gaps at the two ends of the drum.
    for y in (-16.4,14.8):
        m.box(-8.2,y,ROOF,8.8,2.2,7.9,"d5d8d5",bottom=False)
    for j,(a,b) in enumerate(edges(ring)):
        p,q=rise(a[0]),rise(b[0])
        m.quad((*a,ROOF),(*b,ROOF),(*b,q),(*a,p),skin)
        m.quad((*b,q-.6),(*a,p-.6),(*a,p),(*b,q),silver)
        m.beam((*a,p-.16),(*b,q-.16),.16 if m.detail else .2,silver,4)
        w=m.wall(a,b)
        if m.detail:
            w.panel(.07,ROOF,.14,min(p,q)-ROOF,silver,.06)
            for z in (192.9,196.3,199.7):
                w.panel(w.length/2,z,w.length,.2,silver,.08)
    # Strips between matching points on the north and south arcs follow the vault.
    for j in range(n//2-1):
        a,b=ring[j],ring[j+1]
        c,d=ring[n-2-j],ring[n-1-j]
        z,t=rise(a[0])-.6,rise(b[0])-.6
        west=(a[0]+b[0])/2<CX-.1
        m.quad((*a,z),(*b,t),(*c,t),(*d,z),"9db8c6" if west else "dcdfdb")
    # Parallel glazing bars run from the ridge down to the western rim.
    if m.detail:
        for k in range(-6,7):
            y=CY-.1+2.2*k
            reach=11.8*(1-((y-CY+.1)/15.9)**2)**.5
            stops=[1.2]+([4.5] if reach>4.5 else [])+[reach]
            for u,v in zip(stops,stops[1:]):
                z,t=rise(CX-u)-.52,rise(CX-v)-.52
                m.quad((CX-u,y+.09,z),(CX-v,y+.09,t),(CX-v,y-.09,t),(CX-u,y-.09,z),"dbe5e8")
    for x,y in ring[::8]:
        m.light(x,y,200,10.8,"c4ecff")


def build(m):
    podium(m)
    terrace(m)
    shaft(m)
    crown(m)
