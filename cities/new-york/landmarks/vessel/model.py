"""The public square and its gardens. The sculpture at the centre is omitted.

Two structures and the clear circle follow city footprints. The planting beds,
paths and paving bands are an original layout, fitted between the surveyed roads.
"""
from math import cos, sin, pi, tau
import shapely as sh
from shapely import affinity
from art import ashlar, circle, setts, pavers, metal, glow, leaf, glass
from details import lamp, shrub

PLACE = dict(name="Vessel · Public Square", at=[-74.00216076,40.75380701],
             angle=-29, group="attraction", order=48, detail=86,
             view=[-12,31,1.5,17.78,30,16], anchor=[0,0,8.6],
             replace=[[0,0,48,48],[-65.3,4,12,10],[27,49.4,9,21]],
             clear=[[-21,0,108,62],[15,71,40,58]])
STONE = ashlar("cfcac0")
COPING = "e4dfd4"
COBBLE = setts("aaa9a6")
PALE = setts("c3c0b9")
BAND = "85868a"
WALK = pavers("c9c5bc")
COPPER = metal("b0714e")
AMBER = glow("ffb36e")
BRONZE = metal("6f6259")
WELL = glass("39434a")
GREENS = ("7da560","6b9756","8bae62")

# Local outlines of BIN 1090809 (14 ft) and BIN 1090871 (31 ft).
HEADHOUSE = [(-70.1,2.6),(-65.9,0),(-64.7,1.7),(-63.2,3),(-62.5,3.7),(-60.5,4.9),
             (-63.2,8),(-65.7,6.3),(-67.9,4.5)]
WEDGE = [(23.2,59),(25.4,43.4),(28.8,39.7),(30,55.5),(29.1,56.1),(27,57.5),(25,58.5)]
SQUARE = (-21,0,54,30.5)
GARDEN = (13.5,70,20.5,28)


def oval(e, k=1, n=80):
    x,y,a,b=e
    return sh.Polygon([(x+a*k*cos(tau*i/n),y+b*k*sin(tau*i/n)) for i in range(n)])


def sector(e, a, b, inner, outer, n=18):
    """A curved bed between two concentric ellipses."""
    x,y,rx,ry=e
    def at(t,k): return x+rx*k*cos(t),y+ry*k*sin(t)
    ts=[a+(b-a)*i/n for i in range(n+1)]
    return sh.Polygon([at(t,outer) for t in ts]+[at(t,inner) for t in ts[::-1]])


def parts(shape):
    return [p for p in getattr(shape,"geoms",[shape]) if p.geom_type=="Polygon" and p.area>.6]


def ring(path):
    p=list(path.coords)[:-1]
    return p if sh.LinearRing(p).is_ccw else p[::-1]


def surface(m, shape, z, tint):
    for p in parts(shape.simplify(.04)):
        m.cap(ring(p.exterior),z,tint,[ring(h)[::-1] for h in p.interiors])


def bed(m, shape, green, height=.55):
    """Raised planting with a continuous stone seat wall."""
    for p in parts(shape.simplify(.09)):
        inner=p.buffer(-.5,join_style=2)
        outer=ring(p.exterior)
        m.sides(outer,.05,outer,height,STONE)
        surface(m,p.difference(inner),height,COPING)
        surface(m,inner,height-.02,leaf(green))


def spread(shape, gap, edge=1.5):
    """Deterministic staggered positions inside a bed."""
    room=shape.buffer(-edge)
    if room.is_empty: return []
    x0,y0,x1,y1=room.bounds
    out=[]
    for j in range(int((y1-y0)/(gap*.8))+2):
        for i in range(int((x1-x0)/gap)+2):
            x=x0+gap*(i+(j%2)*.5)+.9*sin(i*7+j*3)
            y=y0+gap*.8*j+.8*cos(i*5-j*4)
            if room.contains(sh.Point(x,y)): out.append((x,y))
    return out


def layout():
    site=sh.Polygon(circle(0,0,23.1,64))
    wedge,head=sh.Polygon(WEDGE),sh.Polygon(HEADHOUSE)
    clear=sh.union_all([site.buffer(1.4),wedge.buffer(1.8),head.buffer(2.2)])
    square=[sector(SQUARE,a,b,.77,.97).difference(clear)
            for a,b in ((1.02,1.72),(1.86,2.62),(3.72,4.34),(4.48,5.12))]
    grove=sh.Polygon([(-47+7.6*cos(t),-7+3.7*sin(t)) for t in (tau*i/28 for i in range(28))])
    square.append(affinity.rotate(grove,-14))
    # Two crossing curved walks divide the north garden into leaf-shaped beds.
    walks=[sh.LineString([(x0+dx*sin(pi*i/20),y0+(y1-y0)*i/20) for i in range(21)])
           for x0,dx,y0,y1 in ((5,10,38,101),(23,-11,38,101))]
    walks.append(sh.LineString([(-10,75),(0,71),(12,69.5),(24,71),(37,75)]))
    paths=sh.union_all([w.buffer(1.45) for w in walks])
    garden=oval(GARDEN)
    beds=[p for p in parts(oval(GARDEN,.95).difference(paths).difference(clear)) if p.area>26]
    return site,wedge,head,square,garden,beds


def build(m):
    site,wedge,head,square,garden,beds=layout()
    planted=sh.union_all(square+beds)
    solid=sh.union_all([planted,wedge,head])
    floor=oval(SQUARE)
    with m.drape():
        # Each paving colour owns its area, so no coplanar sheets can shimmer.
        rim=floor.difference(oval(SQUARE,.985))
        bands=sh.union_all([oval(SQUARE,k).difference(oval(SQUARE,k-.014))
                            for k in (.74,.5)]+[site.difference(site.buffer(-.65))])
        bands=bands.difference(site.buffer(-.65)).union(rim).difference(solid)
        rest=floor.difference(bands).difference(solid)
        dais=sh.Polygon(circle(0,0,7.6,40))
        surface(m,bands,.15,BAND)
        surface(m,rest.intersection(oval(SQUARE,.5)).difference(site),.15,PALE)
        surface(m,rest.difference(oval(SQUARE,.5)).difference(site),.15,COBBLE)
        surface(m,rest.intersection(site).difference(dais),.15,WALK)
        surface(m,garden.difference(solid).difference(floor),.15,WALK)
        for i,p in enumerate(square+beds):
            bed(m,p,GREENS[i%3])
        # Canopy is part of the silhouette, so both detail levels carry it.
        for i,p in enumerate(square+beds):
            for j,(x,y) in enumerate(spread(p,4.9,1.05) if i<len(square) else spread(p,6)):
                m.tree(x,y,.5,6.9+(i*3+j*5)%4*.55,"honeylocust" if (i+j)%3 else "")
            if m.detail:
                for j,(x,y) in enumerate(spread(p,3.2,.95)):
                    if j%2:
                        shrub(m,x,y,.5,.55+.1*(j%3),("8d9c4e","a5714f","5d8a50")[j%3],6)
        for x,y in ((-60,-13),(-68,-4),(-32,-18.5),(-30,19),(26,13),(27,-9),
                    (-24,0),(-41,3),(12.4,54),(14,69.8),(14,81)):
            if m.detail: lamp(m,x,y,.15,4.1)
            else: m.light(x,y,4,8.4,"ffba63",True)
    # Quiet place marker. It does not stand for the omitted artwork.
    m.column(0,0,-.54,7.7,.92,STONE,40,cap="b9b4ab")
    for z,a,b,tint in ((.42,5.75,6.2,COPPER),(.42,3.95,4.2,AMBER)):
        p,q=circle(0,0,a,48),circle(0,0,b,48)
        for i in range(48):
            m.quad((*p[i-1],z),(*q[i-1],z),(*q[i],z),(*p[i],z),tint)
    m.column(0,0,.38,2.7,.4,STONE,32,cap=COPING)
    m.column(0,0,.78,1.7,.12,COPPER,32)
    # The two small surveyed structures. Blank stone, a coping and a recessed roof.
    for shape,top,inset in ((head,4.27,.55),(wedge,9.45,.6)):
        outer=ring(shape.exterior)
        well=shape.buffer(-inset,join_style=2)
        m.sides(outer,-1,outer,top,STONE)
        surface(m,shape.difference(well),top,COPING)
        lip=ring(well.exterior)
        m.sides(lip[::-1],top-.9,lip[::-1],top,STONE)
        surface(m,well,top-.9,WELL)
        if not m.detail: continue
        # Slim bronze joints stop short of the coping and the ground.
        for a,b in zip(outer,outer[1:]+outer[:1]):
            w=m.wall(a,b)
            if w.length<2.4: continue
            n=max(1,round(w.length/1.6))
            for i in range(n):
                w.panel(w.length*(i+.5)/n,.7,.13,top-1.5,BRONZE)
        # Louvres across the open roof well.
        x0,y0,x1,y1=well.bounds
        for i in range(1,int((y1-y0)/1.1)+1):
            cut=well.intersection(sh.box(x0,y0+i*1.1-.12,x1,y0+i*1.1+.12))
            surface(m,cut,top-.6,BRONZE)
