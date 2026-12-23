"""Mount Bonnell at Covert Park · Austin, Texas."""
from math import cos, sin
from art import ashlar, pavers
from details import bench, boulder, shrub, visitor
from architecture import outline
from bridges import girder

PLACE = {'name': 'Mount Bonnell at Covert Park',
 'at': [-97.7735403, 30.32106968],
 'angle': 0,
 'group': 'attraction',
 'order': 42,
 'view': [16, 0, 0, 19.027, 52, 32],
 'detail': 67,
 'anchor': [-3, 1, 7.4],
 'clear': [[-5, 0, 28, 31], [34, 0, 58, 10.6], [-16, 0, 14, 25]]}


def build(m):
    white=ashlar("e5d7bb")
    stone=ashlar("c6ae87")
    cap="eddab4"
    iron="354748"
    timber="965530"
    # The bluff is sharper than the 32 m terrain sample. Layered shelves return
    # to grade on three sides and form a short exposed face on the west.
    for j in range(5):
        y=-15+j*7
        a=-18.1+1.22*sin(j*3.8)
        outline=[(a-2,y+2),(a,y),(2,y+1),(2,y+8),(a+1,y+9),(a-1,y+6)]
        z=.49+.34*sin(j*.87)
        m.prism(outline,-16.8,z,"bca785",cap="b9ac7b")
        for k in range(3 if m.detail else 1):
            boulder(m,a-1+k*.76,y+4.52,-12.83+3.97*k,3.95,4.56,4.73,j*4+k,"aa8d70","d3bd94")
        if m.detail:
            for i in range(4):
                boulder(m,a+1.14+.81*cos(i),y+.9+1.91*i,z-.43,1.72,1.47,1.26,i+11*j,
                        "bba686","e5c698")
    m.prism([(-14,-10),(-7,-13),(3,-10),(7,-5),(7,6),(2,10),(-14,10)],-.87,3.98,
            stone,cap=pavers("e3cba1"))
    m.column(-.8,0,3.99,3.47,.17,cap,28,cap="88a756")
    m.box(-12.03,0,3.98,.74,18.75,.62,stone,top=white)
    for y in (-8.74,-4.37,0,4.37,8.74):
        for x in (-11.83,-8.79):
            m.box(x,y,3.97,.68,.72,2.86,white)
            m.box(x,y,6.8,.84,.87,.24,cap)
        m.box(-10.31,y,7.03,4.87,.32,.29,timber)
    for j in range(7):
        m.box(-12.4+j*.71,0,7.3,.19,19.55,.22,timber)
    if m.detail:
        for j in range(39):
            m.box(-10.31,-9.53+j*.5,7.51,4.91,.09,.11,"b88650")
        for x,y,i in [(-10,1.3,1),(-10.5,2.14,4),(-6,-3.3,2),(2.87,-2.25,3)]:
            visitor(m,x,y,3.98,i,1.7)
    for y in (-8,-4,4,8):
        m.light(-10,y,6.72,4.2,"ffd39a")
    # Stairs steepen as they approach the road. Model each limestone tread.
    def level(i):
        return 3.98-.133*min(i,40)-.199*max(0,i-40)
    stride=1 if m.detail else 4
    for i in range(0,100,stride):
        x=7+(i+stride*.5)*.558
        z=level(i+stride)
        m.box(x,0,z-2.9,.558*stride,3.76,2.9,stone,top=white if i%4 else cap)
        if m.detail and i%5==0:
            m.box(x,0,z,.085,.085,1.06,iron)
        if not i%20:
            m.light(x,-1.66,z+.47,3.22,"ffcf8c")
    for i in range(0,100,10):
        x=7+i*.558
        m.wire((x,0,level(i)+.94),(x+5.58,0,level(i+10)+.94),.056,iron)
        for s in (-1,1):
            m.box(x+.36,s*2.18,level(i)-2.4,.88,.78,2.94,white,top=cap)
            girder(m,(x,s*2.18,level(i)+.19),(x+5.58,s*2.18,level(i+10)+.19),.62,.88,stone)
    for y in (-1,1):
        for j in range(12):
            x=6.12+4.68*j
            z=level(8.45*j)
            m.tree(x,y*(5.6+1.87*sin(j*7.3)),z-1.65,4.1+j%4,"oak" if j%4 else "pine")
    for x,y in [(-7,-12),(2,-10),(-5,11),(-14,11),(-16,-12)]:
        m.tree(x,y,.23,7.83,"oak")
    if m.detail:
        for j in range(12):
            shrub(m,-15.3+1.21*sin(j*2.5),j*2-11,.67,1.05+j%2*.34,"718740")
        for x,y in [(-6,7),(3,6),(-5,-7)]:
            bench(m,x,y,3.98,2.36)
