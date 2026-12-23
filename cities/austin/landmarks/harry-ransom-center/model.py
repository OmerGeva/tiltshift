"""Harry Ransom Center · Austin, Texas."""
from art import ashlar, brass, curtain, glass, lit_stone, metal, rectangle, scale
from details import bench, planter
from architecture import facade, mechanical

PLACE = {'name': 'Harry Ransom Center',
 'at': [-97.74119823, 30.28434917],
 'angle': -4.78,
 'group': 'attraction',
 'order': 73,
 'view': [0.42, -2, 13.79, 18.631, 46, -44.22],
 'detail': 67,
 'replace': [[0.01, -0.01, 3, 3]],
 'anchor': [-0.51, -8.33, 36.22]}


def storefront(m, wall, s, z, w, h, count, trim, pane, *, entry=(), out=.075):
    """Transomed front with recessed double doors in selected bays."""
    bay=w/count
    for i in range(count):
        x=s-w/2+bay*(i+.5)
        sill=.08 if i in entry else .39
        wall.panel(x,z+sill,bay-.16,h-sill,pane,out)
        if i in entry or m.detail:
            wall.panel(x,z+sill,.099,h-sill,trim,out+.067)
            wall.panel(x,z+h*.77,bay-.093,.113,trim,out+.074)
        if i in entry and m.detail:
            for sign in (-1,1):
                wall.box(x+sign*.129,z+.95,.05,.09,.52,brass("cfb974"),out+.158)
    for j in range(count+1):
        wall.box(s-w/2+j*bay,z,.161,.19,h+.12,trim,out+.089)
    wall.box(s,z+h,w+.19,.32,.13,trim,out+.057)


def build(m):
    block=ashlar("d3c6ac")
    slab=lit_stone("ecdfc9")
    stone="bbae97"
    mull=metal("78868e")
    bright=metal("bcc8c7")
    ink="4d5957"
    view=curtain("537788")
    # South glazing turns the corners beneath the opaque storage envelope.
    podium=rectangle(0,-.2,59.12,64.48)
    m.prism(podium,-2.37,.58,block,cap=slab)
    m.box(0,4.29,.58,54.77,53.7,7.52,block)
    for sign in (-1,1):
        x=sign*17.32
        case=rectangle(x,-25.11,24.11,14.86)
        facade(m,case,.58,8.28,view,bright,bay=2.22,pier=.161,belt=.21,floors=2,crown=mull)
        for f in m.walls(case):
            f.box(f.length/2,1.41,f.length,.14,.27,mull)
            f.box(f.length/2,6.26,f.length,.14,.22,mull)
        for j in range(3):
            px=sign*(8.58+7.79*j)
            m.box(px,-32.72,.58,.64,.62,7.55,slab)
    m.box(0,-27.51,.58,10.58,8.59,7.61,view)
    f=m.wall((-5.28,-31.82),(5.28,-31.82))
    storefront(m,f,5.28,.63,10.32,6.47,6,bright,glass("527587"),entry=(2,3))
    for sign in (-1,1):
        m.box(sign*5.21,-32.63,.58,.48,3.04,5.66,bright)
    m.box(0,-32.68,6.24,10.93,3.42,.48,bright)
    m.box(0,-33.66,5.57,10.96,1.39,.68,mull)
    m.box(0,-33.39,-1.46,16.28,3.62,2.04,stone,top=slab)
    for j in range(5):
        m.box(0,-35.28-j*.456,-1.76,15.69+.52*j,.58,2.23-.17*j,block,top="dfded4")
    for k in (-1,1):
        m.box(k*28.38,6.91,-1.54,2.48,49.47,9.81,block)
        f=m.wall((k*29.64,-17.81*k),(k*29.64,17.81*k))
        f.row(8,1.19,4.72,2.44,view)
    m.box(0,30.91,-2.49,55.32,2.62,10.83,block)
    m.wall((27.65,32.24),(-27.65,32.24)).row(13,1.17,4.6,2.24,view)
    # Narrow shadow joint and pale overhanging cap. Resist filling the stacks with windows.
    body=rectangle(0,0,59.26,65.12)
    m.prism(body,8.1,9.43,metal("6e808e"),bottom=True)
    m.prism(body,9.43,28.7,block)
    m.prism(scale(body,.96),28.7,30.33,view)
    m.prism(body,30.33,31.16,slab,cap="aaa59b",bottom=True)
    for k,f in enumerate(m.walls(body)):
        n=12 if k%2 else 11
        pitch=f.length/n
        f.box(f.length/2,9.36,f.length+.64,.59,.49,slab)
        f.box(f.length/2,28.23,f.length+.48,.43,.47,slab)
        f.box(f.length/2,31.12,f.length,.33,.79,stone)
        f.box(f.length/2,31.91,f.length+.31,.41,.16,slab)
        for j in range(n+1):
            s=pitch*j
            f.box(s,28.61,.29,1.78,1.94,slab,-.81)
            if m.detail:
                f.panel(s,9.84,.118,18.41,stone,.047)
        if m.detail:
            for j in range(5):
                f.panel(f.length/2,11.73+j*3.52,f.length,.064,stone,.058)
        if k in (1,3):
            for u in (7.03,f.length-7.03):
                f.panel(u,11.73,.97,14.13,ink,.11)
                for i in range(4):
                    f.box(u,11.73+i*3.52,1.08,.39,.43,slab)
    for x,y,w,d,h in [(1.31,29.08,51.29,4.66,2.31),(26.82,1.36,4.15,50.16,1.87),
                      (-14.65,16.54,16.03,7.41,2.66),(-10.42,-10.16,7.4,8.76,3.12),
                      (5.91,-7.74,7.48,7.23,3.47)]:
        mechanical(m,x,y,31.16,w,d,h,"acaa9d","d8d5cf",vents=2)
    for u in (-24,-12,0,12,24):
        m.light(u,-33.9,3.96,7.03,"ffe0a7")
    if m.detail:
        with m.drape():
            for sign in (-1,1):
                for i in range(3):
                    a=sign*(13.05+i*5.34)
                    bench(m,a,-37.67,.16,2.84)
                    planter(m,a,-34.38,.19,.98,"d4c6b4","688849")
