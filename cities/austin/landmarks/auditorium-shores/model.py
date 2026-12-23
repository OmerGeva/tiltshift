"""Auditorium Shores · Austin, Texas."""
from math import cos, pi, sin
from art import ashlar, metal, pavers, setts, standing_seam
from details import bench, boulder, lamp, sedge, shrub, visitor
from bridges import girder

PLACE = {'name': 'Auditorium Shores',
 'at': [-97.75327614, 30.26374442],
 'angle': -24,
 'group': 'attraction',
 'order': 47,
 'view': [1, 16.1, 1.57, 18.481, 52, -167],
 'detail': 67,
 'replace': [[-0.03, 0.0, 3, 3]],
 'anchor': [0, 0.3, 7.93],
 'clear': [[0, 0.1, 12, 13], [41, 46, 11, 12], [-63, 39, 10, 21]]}


def dog(m,x,y,z,tint,a=0,s=1):
    def p(u,v,h):
        return x+s*(u*cos(a)-v*sin(a)),y+s*(u*sin(a)+v*cos(a)),z+s*h
    m.ellipsoid(*p(0,0,.68),.52*s,.22*s,.247*s,tint,8,4,a)
    m.ellipsoid(*p(.47,0,1.04),.24*s,.21*s,.23*s,tint,8,4,a)
    m.beam(p(.24,0,.67),p(.46,0,1.04),.21*s,tint,6,.145*s)
    m.beam(p(.37,0,.9),p(.41,0,.965),.19*s,"df5640",6)
    m.beam(p(.56,0,1.06),p(.82,0,1.03),.116*s,"3c3027",5,.071*s)
    m.beam(p(-.42,0,.7),p(-.79,.12,1.07),.063*s,tint,5)
    for sign in (-1,1):
        m.beam(p(.43,sign*.17,1.12),p(.42,sign*.21,.91),.09*s,tint,5,.043*s)
        for side in (-1,1):
            m.beam(p(.3*sign,.15*side,.65),p(.32*sign+.105*side,.15*side,.07),.109*s,tint,5,.062*s)


def build(m):
    post="81583c"
    pale=ashlar("d9c59e")
    edge=metal("5b6c68")
    with m.drape():
        # Reconnect the short survey spurs to the cartographic waterline.
        for j,(x,y) in enumerate([(-62,26),(42,39)]):
            width=7.13+j*1.17
            m.box(x,(51.8+y)/2,.12,width,51.8-y,.15,pavers("d3b389"))
            for i in range(8):
                v=44.7+i*1.04
                m.box(x,v,-.26,width+.41+i*.21,1.05,.75-.035*i,
                      pale,top="f3d6ac" if i%2 else "e4caa4")
            for side in (-1,1):
                for k in range(7):
                    u=x+side*(5.36+.4*cos(k*1.61))
                    v=44.7+k*1.21
                    boulder(m,u,v,.24,1.15,1.57,1.04,k*j+11,"b29778","dcbe8b")
        previous=None
        for a,b in [((-69,16),(-48,19)),((-48,19),(-9,29)),((-9,29),(29,38)),
                    ((29,38),(36,41)),((49,42),(68,44)),((-52,-4),(-30,4))]:
            w=m.wall(a,b)
            for z in (.66,1.18):
                w.box(w.length/2,z,w.length,.111,.139,post)
            n=round(w.length/2.55)
            for i in range(1 if a==previous else 0,n+1):
                m.box(*w.xy(i*w.length/n),.06,.184,.171,1.4,"9c714d")
            previous=b
        for i in range(32):
            x=i*4.45-68
            if abs(x-42)<8 or abs(x+62)<8:
                continue
            y=46.61+2.42*sin(i*2.73)
            if i%3==0:
                m.tree(x,y,.08,6.81+i%4,"willow" if i%2 else "oak")
            if m.detail and i%2:
                sedge(m,x,y,.27,1.07+i%2*.54,i)
                sedge(m,x+1.82,y-.58,.21,1.44,i+3)
                shrub(m,x-1.24,y-1.23,.25,1.11,"719a48")
        for i,(x,y) in enumerate([(-50,-24),(-38,-21),(-22,-22),(21,-23),(36,-15),(49,-12),
                                   (-35,20),(-16,26),(10,35),(57,42),(-40,7),(53,5),(15,14)]):
            m.tree(x,y,.18,7.14+i%6,"oak" if i%3 else "elm")
            if m.detail:
                bench(m,x+2.98,y-2.19,.23,3.34,.34)
                if not i%3:
                    lamp(m,x+5.27,y-1.21,.25,4.39,"4f616a")
    # Octagonal picnic shelter at the centre of the grass.
    m.column(0,0,-1.27,5.29,1.81,pale,16,cap=setts("e4cb9f"))
    m.column(0,0,3.53,4.61,.17,"786346",8,phase=.018)
    m.column(0,0,3.69,4.61,.97,standing_seam("719795"),8,.17,phase=.018)
    for j in range(8):
        a=j*pi/4+.018
        x,y=3.97*cos(a),3.97*sin(a)
        m.box(x,y,.49,.26,.26,3.12,post,a)
        m.box(x,y,.51,.42,.42,.65,pale,a)
        if m.detail:
            m.wire((4.65*cos(a),4.65*sin(a),3.72),(0,0,4.69),.05,edge)
            girder(m,(x,y,2.63),(x*.75,y*.75,3.54),.19,.17,post)
    m.light(0,0,3.39,6.31,"ffd697",True)
    for x in (-1.77,1.77):
        m.box(x,0,1.36,.93,2.91,.131,"b17a48")
        for side in (-1,1):
            m.box(x,side*.85,.54,.52,.26,.82,post)
            m.box(x+.79*side,0,.55,.32,2.38,.46,"956343")
    if m.detail:
        with m.drape():
            for j,(x,y) in enumerate([(-13,1),(-16,-1),(-27,-7),(-19,-17),(23,1),
                                       (25,5),(35,9),(40,38),(42,39),(8,-9)]):
                dog(m,x,y,.16,["905731","f3d8a7","43372f","bd7834"][j%4],j*2.23,1.16+j%3*.1)
                if j%2==0:
                    visitor(m,x+2.77,y-1.69,.15,j,j*2.14)
            for x,y in [(-11,-2),(-23,-9),(37,10)]:
                m.ellipsoid(x,y,.39,.23,.23,.23,"f18c32",8,4)
