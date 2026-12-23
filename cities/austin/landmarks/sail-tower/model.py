"""Sail Tower at Block 185 · Austin, Texas."""
from math import hypot
from art import along, curtain, edges, glass, lit_stone, metal, mirror, scale, turf, washed
from architecture import arcade, facade, ribbon

PLACE = {'name': 'Sail Tower at Block 185',
 'at': [-97.75045313, 30.26557895],
 'angle': -18.31,
 'group': 'building',
 'order': 24,
 'view': [0, 3, 75, 17.368, 55, 87.31],
 'detail': 67,
 'replace': [[3.27, -1.33, 3, 3]],
 'anchor': [20, 25, 175.9]}


def terrace(m,x,y,z,width,depth,count,shade="729754"):
    """Low linear planter on a high setback."""
    m.box(x,y,z,width,depth,.71,"b8b1a3",top=turf(shade),bottom=False)
    for i in range(count):
        q=(i+.5)/count-.5
        px,py=(x+q*width,y) if width>depth else (x,y+q*depth)
        m.tree(px,py,z+.7,3.2+(i*7)%4*.53,"oak")


def build(m):
    steel=metal("b4c7cc")
    pale=lit_stone("d1dfdc")
    dark=metal("2f5162")
    blue=mirror("397194")
    trim=metal("7698a5")
    # North and east remain plumb. West curves inward while the south wall steps back.
    def plate(t,terrace):
        y=-41.2+terrace
        west=-31.61+41.38*t**2.15
        skew=(40.82-y)*.134
        return [(west,y),(30.84,y),(31.62,40.85),(west+skew,40.85),
                (west+.36*skew,28.8+y*.29),(west+.11*skew,12.24+y*.7)]
    base=plate(0,0)
    arcade(m,scale(base,.956),8.16,"b0a28c",glass("305061"),bay=6.8)
    facade(m,base,8.16,40.1,curtain("476278"),trim,bay=2.26,pier=.57,floors=7,
           belt=.57,crown=steel,cap="c9bca6")
    for j in range(9):
        z=40.1+j*14.23
        top=z+14.23
        retreat=[0,0,3.16,8.4,14.5,21.5,28.67,36.4,44.98][j]
        lower=plate(j/9,retreat)
        upper=plate((j+1)/9,retreat)
        m.prism(lower,z,top,blue,cap="bac4c4",roof=upper)
        ribbon(m,lower,upper,z,top,3,steel,.37,far=3)
        for k,((p,q),(a,b)) in enumerate(zip(edges(lower),edges(upper))):
            n=max(2,round(hypot(p[0]-q[0],p[1]-q[1])/3.18)) if m.detail else 1
            for i in range(n):
                m.wire((*along(p,q,i/n),z),(*along(a,b,i/n),top),
                       .186 if i%3==0 else .094,steel if i%3==0 else trim)
        # White slab edges and slender balcony balustrades wrap the sunny face.
        for k in range(3):
            t=(k+1)/3
            left,right=along(lower[0],upper[0],t),along(lower[1],upper[1],t)
            face=m.wall(left,right)
            level=z+14.23*t
            depth=1.31 if k!=2 else 2.54
            face.box(face.length/2,level-.46,face.length,depth,.43,pale,depth/2)
            if m.detail:
                face.panel(face.length/2,level,face.length,1.07,glass("7899a8"),depth)
                face.panel(face.length/2,level+1.04,face.length,.16,dark,depth)
            if k==2 and 1<=j<8:
                terrace(m,(left[0]+right[0])/2,left[1]+1.89,level,face.length-4,1.99,4)
    # The sail meets a thin penthouse cap on the north-east corner.
    top=plate(1,44.98)
    facade(m,top,168.17,175.9,glass("6992a7"),steel,bay=3.8,pier=.28,
           crown=washed("d0f0f9"),cap="829499")
    for u in [12.6,20.11,27.62]:
        m.light(u,5,174.36,7.34,"bfe8ff")
    for i in (-1,1):
        m.light(i*25,-42,6.55,14.18,"ffc884")
