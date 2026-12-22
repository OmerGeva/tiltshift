"""Reflecting Absence and the museum pavilion. The grove comes from tree data."""
from art import rectangle, cascade, glass, water, glow, washed, warm, edges, along, metal

# A local frame centred between the two pools, in the campus grid.
POOLS=[(-33.41,51.12),(33.41,-51.12)]
CUTS=[[x,y,54.12,54.12] for x,y in POOLS]
PLACE=dict(area=[(-79,99),(-79,-103),(68,-103),(68,99)],name="9/11 Memorial",group="park",order=10,
           at=[-74.01313009, 40.71157645],angle=-29.4,
           view=[0,0,2,17.38,27,30],cut=CUTS,clear=CUTS,
           replace=[[36.94,9.76,44,25]],detail=63)
BRONZE=metal("594b42")
STONE="646e70"
EDGE="b1babc"
WATER=water("428b98")
DROP=cascade("78b3bf")


def pool(m,x,y):
    def square(size):return rectangle(x,y,size,size)
    # Ground is clipped out of the tile by PLACE.cut. The rim follows the
    # local slope and the main glistening surfaces remain level.
    outer=square(54.54)
    inner=square(52.76)
    basin=square(51.96)
    with m.drape():
        m.cap(square(56.24),.33,"bdb9ad",[outer])
        m.sides(outer,-.25,outer,1.18,STONE)
        m.sides(outer,1.18,inner,.96,BRONZE)
        m.sides(inner,.96,inner,-.36,"444445")
        m.sides(inner,-.36,basin,-.36,DROP)
        m.sides(basin,-.36,basin,-9.53,DROP)
        for a,b in edges(outer):
            w=m.wall(a,b)
            w.box(27.27,1.13,54.64,.12,.09,glow("e0ab6b"),.08)
            if m.detail:
                for i in range(19):
                    w.box(i*54.54/19,1.19,.042,.29,.04,"aea08b")
    m.sides(basin,-12,basin,-7.62,DROP)
    m.cap(basin,-8.47,WATER,[square(13.35)])
    m.cap(basin,-8.4,washed("bee5e6"),[square(50.78)])
    m.cap(square(14.11),-8.31,"60a9ae",[square(12.66)])
    m.sides(square(12.66),-8.31,square(12.32),-14.41,"254653")
    m.cap(square(12.42),-14.43,"193441")
    if m.detail:
        for a,b in edges(basin):
            for j in range(8):
                u,v=along(a,b,(j+.5)/8)
                m.light(u,v,-7.32,8.8,"a2dbf4")


def pavilion(m):
    footprint=[(3.7,-3.3),(28.4,-3.7),(64.2,-1.6),(56.2,33.6),(24.9,16.9),(6,11.5)]
    roof=[(5.8,-3.36,11.08),(28.4,-3.7,15.76),(64.2,-1.6,20.06),
          (56.2,33.6,23.61),(25.7,16.9,16.36),(6,11.5,10.1)]
    m.prism(footprint,0,7.59,warm("8ba8ac"))
    for i,(a,b) in enumerate(edges(footprint)):
        c,d=roof[i],roof[(i+1)%len(roof)]
        za=5.6 if i in (0,1,5) else 8.1
        zb=6.41 if i in (0,4,5) else 10.2
        m.quad((*a,za),(*b,zb),d,c,metal("b9c4c6") if i!=3 else glass("83a4af"))
        m.beam(c,d,.24,"e2e3dd")
        if m.detail:
            w=m.wall(a,b)
            n=round(w.length/2.34)
            w.row(n,.36,4.62,.16,"d1dada",0,.28)
            for j in range(n):
                x=along((*a,za),(*b,zb),j/n)
                y=along(c,d,j/n)
                m.beam(x,y,.065,"849698",4)
    for j in range(1,len(roof)-1):m.tri(roof[0],roof[j],roof[j+1],"d1d4cf")
    if m.detail:
        m.light(32,-5.67,6.82,21,"f6da99")


def build(m):
    for x,y in POOLS:pool(m,x,y)
    pavilion(m)
