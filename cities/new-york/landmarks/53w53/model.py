"""A charcoal exoskeleton branches across a faceted, tapering silhouette."""
from art import curtain, metal, warm
from architecture import arcade, facade, fins, ribbon, section

PLACE = dict(name="53 West 53rd Street", at=[-73.97815555, 40.76180759], angle=-28.950,
             group="tower", order=82, detail=73, view=[0, 2, 172.8, 16.63, 55.0, -45],
             anchor=[0, 2, 320], replace=[[-1.44, 1.44, 9, 9]])

SITE = [(-13.4, 30.6), (-13.4, -0.0), (-19.5, -0.0), (-19.5, -30.6), (7.1, -30.6), (7.1, 0.0),
        (19.5, 0.0), (19.5, 7.3), (11.7, 7.3), (11.7, 12.2), (19.5, 12.2), (19.5, 30.6)]


def build(m):
    iron = metal("354151")
    arcade(m, SITE, 8, iron, warm("5d6977"), bay=3)
    facade(m, SITE, 8, 43, curtain("405269"), iron, bay=3, floors=8)
    sections = [(43, [(-15,-26),(6.8,-26),(18,26),(-12.5,26)]),
                (136,[(-14,-24),(7,-24),(17,24),(-12,24)]),
                (222,[(-11,-20),(7,-20),(13,20),(-11,20)]),
                (272,[(-6,-6),(8,-6),(11,18),(-9,18)]),
                (310,[(-2,5),(6,5),(8,15),(-6,15)]),
                (320,[(.9,12),(3,12),(3,14),(.9,14)])]
    for k,((z,lo),(h,hi)) in enumerate(zip(sections,sections[1:])):
        m.sides(lo,z,hi,h,curtain("344761"))
        fins(m,lo,hi,z,h,iron,.55,3.7)
        ribbon(m,lo,hi,z,h,max(2,round((h-z)/4.2)),"647684",.36,.12)
        n = (3,3,2,1,1)[k]
        for j in range(n):
            a,b = section(lo,hi,j/n),section(lo,hi,(j+1)/n)
            za,zb = z+j*(h-z)/n,z+(j+1)*(h-z)/n
            for side,(u,v) in enumerate(zip(m.walls(a),m.walls(b))):
                count = 2 if side%2 and k<3 else 1
                for t in range(count):
                    l,r = t/count,(t+1)/count
                    mid = (l+r)*.5
                    for s in [l,r]:
                        p = u.pt(u.length*(mid if j%2 else s), za,.25)
                        q = v.pt(v.length*(s if j%2 else mid), zb,.25)
                        m.beam(p,q,.63 if k<3 else .44,iron,5)
    m.cap(hi,320,metal("87969e"))
    m.light(2,13,320.3,3,"ff8b71",True)
