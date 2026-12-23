"""Pink granite with a round entrance arch and a pierced broken pediment."""
from math import cos, radians, sin
from art import ashlar, convex_parts, edges, glass, masonry, metal, rectangle, warm, washed
from architecture import facade

PLACE = dict(name="550 Madison Avenue", at=[-73.97350356, 40.7614877], angle=-29.252,
             group="tower", order=100, detail=84, view=[14, 0, 106.5, 17.13, 52.0, -38],
             anchor=[14, 0, 197.2], replace=[[0.83, -0.65, 9, 9]])


STONE = ashlar("d8a88d")
TRIM = washed("edc1a1")


def pediment(m):
    # The opening runs across the full depth, so the skyline shows through.
    n = 28 if m.detail else 14
    angles = [radians(69-318*i/n) for i in range(n+1)]
    curve = [(5.15*cos(a),192.39+5.15*sin(a)) for a in angles]
    end = [(-30.15,181),(30.15,181),(30.15,185.2),*curve,(-30.15,185.2)]
    for a,b in list(edges(end))[1:]:
        roof = metal("789797") if abs(a[0])+abs(b[0])>25 else ashlar("966f5f")
        m.quad((-.9,*a),(-.9,*b),(29,*b),(29,*a),roof)
    for cell in convex_parts(end):
        for a,b in zip(cell[1:],cell[2:]):
            m.tri((29,*cell[0]),(29,*a),(29,*b),STONE)
            m.tri((-.9,*cell[0]),(-.9,*b),(-.9,*a),STONE)
    for x in (-.95,29.05):
        m.rail([(x,*p) for p in end[2:]],.23,TRIM,5)


def build(m):
    slab = rectangle(14.05,0,29.9,60.3)
    m.prism(slab,-3,35.8,STONE)
    front = m.walls(slab)[1]
    front.arch(30.15,0,15.24,35.36,ashlar("956758"),.07,18)
    front.arch(30.15,.2,12.1,28.6,warm("493d3e"),.15,18)
    for side in (-1,1):
        for j in range(3):
            front.panel(30.15+side*(11.47+7.2*j),.12,5.87,18.3,glass("684e48"),.13)
        m.box(7.5,side*30.16,0,5,.4,18.4,glass("5a4945"))
    facade(m,slab,35.8,181,masonry("cc957e"),STONE,bay=2.84,pier=.52,
           floors=31,belt=.39,cap=False)
    for i,w in enumerate(m.walls(slab)):
        for s in (1.18,w.length-1.18,w.length*.32,w.length*.68):
            w.box(s,35.8,2.1,.34,145.2,STONE,.21)
        w.panel(w.length/2,166.1,w.length,14.9,STONE,.48)
        groups = 4 if i%2 else 2
        for j in range(groups):
            x = w.length*(j+.5)/groups
            w.panel(x,168,11.6,11,glass("604c46"),.56)
            if m.detail:
                for u in (-2.9,0,2.9):
                    w.panel(x+u,168,.45,11,STONE,.62)
    pediment(m)
    annex = rectangle(-19.25,0,11.5,59)
    facade(m,annex,-3,19.5,masonry("c09c85"),STONE,bay=3.1)
    m.prism(rectangle(-13,0,24,58),19.5,27.4,
            glass("829497"),glass("9bb4b0"),roof=rectangle(-13.8,0,16,58))
    if m.detail:
        for y in range(-28,29,4):
            m.rail([(-25,y,19.5),(-21.8,y,27.48),(-5.8,y,27.48),(-1,y,19.5)],
                   .14,"d4d3cb",4)
