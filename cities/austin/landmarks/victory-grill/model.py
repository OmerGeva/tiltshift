"""Historic Victory Grill · Austin, Texas."""
from art import lit_stone, metal, standing_seam, warm, washed
from architecture import mechanical
from lofts import canvas

PLACE = {'name': 'Historic Victory Grill',
 'at': [-97.7285986, 30.26918087],
 'angle': -23.03,
 'group': 'attraction',
 'order': 38,
 'view': [-0.61, -1.7, 2.69, 20.042, 54, 52.03],
 'detail': 67,
 'replace': [[-1.11, -0.68, 3, 3]],
 'anchor': [-1.2, -10.1, 6.42],
 'clear': [[-2.04, -15, 14.4, 4]]}


def awning(m, face, s, z, w, depth, fall, canvas, stripe=None, count=12):
    """Sloped fabric roof with a short valance."""
    n=count if stripe and m.detail else 1
    for j in range(n):
        a,b=s+w*(j/n-.5),s+w*((j+1)/n-.5)
        paint=canvas if j%2==0 else stripe
        u,v=face.pt(a,z-fall,depth),face.pt(b,z-fall,depth)
        m.quad(u,v,face.pt(b,z),face.pt(a,z),paint)
        m.quad(face.pt(a,z-fall-.28,depth),face.pt(b,z-fall-.28,depth),v,u,paint)
    for x in (s-w*.5,s+w*.5):
        m.tri(face.pt(x,z),face.pt(x,z-fall,depth),face.pt(x,z-fall),canvas)


def build(m):
    bone=lit_stone("f0ddb3")
    maroon=metal("9d2526")
    red="b62528"
    shade=warm("443330")
    plan=[(-8.88,-14.91),(5.31,-14.91),(5.31,14.89),(-5.68,14.89)]
    m.prism(plan,-2.23,3.94,bone,"a7a196")
    m.box(6.87,-.82,-1.75,3.62,5.37,4.65,bone,top="826e5d")
    m.box(-1.47,-11.23,3.93,13.57,6.61,1.27,red,top="954c3c")
    w=m.wall(plan[0],plan[1])
    w.box(7.09,3.17,14.16,.33,1.16,red,.1)
    w.box(7.09,.38,14.16,.19,.69,maroon,.09)
    for j in range(6):
        u=1.49+j*2.24
        sill=.81 if j in (1,4) else 1.39
        w.box(u,sill,1.67,.176,3.28-sill,red,.169)
        w.panel(u,sill+.16,1.39,3-sill,shade,.29)
        if m.detail:
            w.panel(u,2.51,1.41,.082,bone,.32)
            w.panel(u,sill,.072,3.09-sill,bone,.32)
    # Red roof apron and deep fascia return around both corners.
    awning(m,w,7.09,5.16,14.82,1.11,.94,standing_seam("8a2b2b"))
    for face in m.walls(plan):
        if face.length<20:
            continue
        u=3.42 if face.a[1]<0 else face.length-3.42
        face.box(u,3.19,6.91,.25,1.83,red,.095)
        awning(m,face,u,5.13,7.27,1.05,.91,standing_seam("8d2325"))
        face.panel(face.length/2,1.52,1.31,1.37,shade,.15)
    m.box(-1.79,-14.96,4.39,5.62,.48,1.08,washed("f0dcab"))
    for i in (-1,1):
        m.box(-1.79+i*2.68,-15.22,4.36,.11,.1,1.18,maroon)
        m.light(-1.79+i*2.3,-15.83,4.11,4.71,"ffc158",True)
    if m.detail:
        for x in (-6.1,-4.1,1.54):
            m.column(x,-16.28,.53,.11,.96,maroon,7)
        rear=m.wall(plan[2],plan[3])
        rear.panel(3,-.41,1.58,2.46,red)
        mechanical(m,-.94,5.11,3.94,4.09,3,.82,"8b8a80")
        m.box(-4.14,-4.2,3.94,2.32,3.17,.63,"777975")
        for j in range(4):
            m.column(4.36,10.33+j*.75,3.94,.14,.56,maroon,7)
    m.light(-1.87,-16.34,2.89,6.3,"ffb761")
