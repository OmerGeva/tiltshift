"""Two triangles split by the glass atrium of the East Building."""
from art import along, edges, glass, curtain, metal, ashlar
from architecture import mechanical

PLACE = dict(
    name='National Gallery of Art · East Building',
    at=[-77.01655785, 38.89131624],
    angle=0.9,
    group='museum',
    order=21,
    detail=62,
    replace=[[-7.11, -8.28, 4, 4]],
    view=[-14.25, -0.0, 13.4, 17.906, 51, 60.1],
)


rose = ashlar("e6cdb9")
white = "f5e4cd"
roof = "bdb6ad"
glasswall = curtain("486776")


def prism(m,ring,z,h):
    m.prism(ring,z,h,rose,roof)
    for w in m.walls(ring):
        w.panel(w.length/2,h-.49,w.length,.49,white,.08)
        if w.length<3 or not m.detail:
            continue
        for j in range(1,int(w.length/7.5)+1):
            w.panel(j*7.5,z,.07,h-z,"bba193",.05)
        for level in (7,12.9,18.8,24.7):
            if level<h:
                w.panel(w.length/2,level,w.length,.079,"c0a692",.05)


def build(m):
    # I. M. Pei’s two interlocking triangles. Keep the sharp western corners.
    north = [(-58,-32),(45,5),(-58,41)]
    south = [(-58,-41),(58,-41),(58,0)]
    m.prism(north,-3,18.12,glasswall,cap=glass("80999f"))
    m.prism(south,-3,14.3,"77675c",cap=roof)
    for ring,h in [([(-58,-32),(-12,-15.45),(-58,1.2)],27.9),
                   ([(-58,9.9),(-15,25.76),(-58,41)],29.1),
                   ([(5,-9.43),(45,5),(5,19.01)],28.7)]:
        prism(m,ring,2.8,h)
        center = tuple(sum(c)/3 for c in zip(*ring))
        m.prism([along(v,center,.19) for v in ring],h,h+.59,white,roof)
        m.prism([along(v,center,.42) for v in ring],h+.59,h+1.4,"b2aca4",glass("78989e"))
    prism(m,[(-58,-41),(40.99,-41),(41,-6.12)],-4,23.62)
    prism(m,[(41,-35),(58,-41),(58,0),(41,-6.12)],-4,26.1)
    m.prism([(-32,-32),(30,-11),(21,-3),(-32,-22)],0,13.1,glasswall,roof)
    for x in (0,17,33):
        mechanical(m,x,-31,23.62,9.7,7.4,2.16,"c7b8a7")
    # A faceted space frame over the central atrium.
    a,b,c = (-49,5.4),(-3,-16),(-3,26)
    center = (-19,5,31.9)
    for u,v in edges([a,b,c]):
        n = 7 if m.detail else 1
        for i in range(n):
            p,q = along(u,v,i/n),along(u,v,(i+1)/n)
            m.tri((*p,18.12),(*q,18.12),center,glass("83abb6"))
            if m.detail:
                m.wire((*p,18.26),center,.18,white)
        if m.detail:
            for j in range(1,6):
                p,q = [tuple(x+(y-x)*j/6 for x,y in zip((*vtx,18.31),center)) for vtx in (u,v)]
                m.wire(p,q,.12,white)
    m.box(-54,4.96,-2,9.1,10.45,17.03,glass("5d7c7e"))
    m.box(-60,4.96,6.16,8.2,13.52,.5,"c4a88c")
    m.light(-61,5.12,4,11,"ffd39c")
    for x,y,w in [(-70,1.2,6.6),(-79.4,-4,4.23),(-83.4,3.1,3.17)]:
        base = [(x-w,y-w*.6),(x+w,y-w*.6),(x,y+w*.85)]
        for p,q in edges(base):
            m.tri((*p,.27),(*q,.27),(x,y,w*.82),glass("91bbbd"))
            if m.detail:
                m.wire((*p,.31),(x,y,w*.82),.066,metal("a7b4b1"))
    # Low-level washes mark the stone corners, leaving the glass roof cool.
    for x,y in [(-54.5,-27),(-54.5,35),(33.6,5.13),(-58.5,-41.8)]:
        m.light(x-4.62,y,3.19,11.85,"ffc881")
    for x,y,z in [(-35,4.75,21.24),(-10,5.5,26.43),(-5,11.51,20.92)]:
        m.light(x,y,z,13.77,"a0d4ef")
