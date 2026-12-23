"""Antone’s Nightclub · Austin, Texas."""
from art import ashlar, brass, brick, lit, metal, rectangle, warm, window
from details import sash
from architecture import arcade, mechanical

PLACE = {'name': 'Antone’s Nightclub',
 'at': [-97.74031782, 30.26604771],
 'angle': -17.87,
 'group': 'attraction',
 'order': 36,
 'view': [-6.42, 15.79, 4.91, 20.84, 63, -127.13],
 'detail': 67,
 'replace': [[0.22, 0.01, 3, 3]],
 'frame': 721,
 'anchor': [-6.31, 19, 10.16],
 'clear': [[-6.51, 20.9, 15, 5]]}


def canopy(m,face,s,z,w,d,trim,soffit, *, posts=True):
    """A lit overhang with an edge beam and optional streetfront posts."""
    face.box(s,z,w,d,.31,trim,d/2,top=soffit)
    if posts:
        for side in (-1,1):
            u=s+(w/2-.27)*side
            x,y=face.xy(u,d-.28)
            m.column(x,y,-.54,.135,z+.54,trim,6)
            if m.detail:
                m.column(x,y,-.54,.21,1.56,trim,8)
    if m.detail:
        n=max(1,round(w/3))
        for j in range(n):
            u=s+w*((j+.5)/n-.5)
            x,y=face.xy(u,d*.57)
            m.light(x,y,z-.23,min(6,d*1.9),"ffbd76",True)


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
    brickwork=brick("9a573b")
    cream=ashlar("dfceb2")
    ink=metal("262833")
    cobalt=lit("56abff")
    # Lower roofs on either side of the former showroom.
    for a,b,h,col in [(-42.17,-26.71,5.94,"b4a38e"),(-26.71,-13.97,5.04,brick("a15d4a")),
                      (.73,12.31,5.13,"e5c79d"),(12.31,24.96,4.95,brick("7c4e3a")),
                      (24.96,42.17,5.76,"a3866f")]:
        w=b-a
        x=(a+b)/2
        plan=rectangle(x,.02,w,39.08)
        arcade(m,plan,h,col,window("474546"),sides=[2]+([1] if b>40 else [3] if a< -40 else []),
               base=-3.32,sill=.14,bay=3.62)
        facade_back=m.wall((a,-19.55),(b,-19.55))
        facade_back.panel(w/2,-.18,2.5,3.14,ink)
        if m.detail:
            mechanical(m,x,6.42,h,4.74,3.11,.94,"9d9b94")
            mechanical(m,x-2.53,-6.41,h,3.15,2,.76,"948d86",vents=1)
    m.box(-6.62,.02,-2.16,14.7,39.41,10.39,brickwork,top="928e88")
    w=m.wall((.73,19.73),(-13.97,19.73))
    for wall in [w,m.wall((-13.97,-19.69),(.73,-19.69))]:
        for z in (4.27,7.98,8.56):
            wall.box(7.35,z,14.82,.32,.23,cream,.09)
        for j in range(5):
            u=1.83+2.76*j
            sash(wall,u,5.12,1.63,2.15,window("393844"),ink,arched=False)
        wall.box(7.35,8.16,14.66,.57,.42,brickwork,-.13)
        for u in (.32,14.38):
            wall.box(u,.02,.67,.56,8.57,brickwork,.12)
    storefront(m,w,7.36,.19,12.6,3.68,5,ink,warm("433330"),entry=[1,2])
    canopy(m,w,7.36,3.58,13.78,2.47,ink,metal("374052"),posts=False)
    for s in (-1,1):
        m.wire(w.pt(7.35+5.22*s,5.04),w.pt(7.35+5.22*s,3.88,2.32),.079,ink)
    for x in (-13.94,.74):
        for j in range(7):
            y=15.2-j*4.3
            m.box(x,y,5.94,.13,1.8,1.21,window("473b32"))
            m.box(x,y,5.82,.24,2.07,.15,cream)
    # A stepped blue light frame stands proud of the brick.
    w.box(7.42,4.12,9.82,.34,1.48,metal("243959"),2.11)
    for z in (4.23,5.44):
        w.box(7.42,z,9.62,.105,.094,cobalt,2.34)
    for s in (-1,1):
        w.box(7.42+4.77*s,4.26,.111,.105,1.25,cobalt,2.34)
        for j in range(3):
            w.box(7.42+5.42*s,4.42+j*.31,1.01-j*.14,.102,.071,cobalt,2.32)
        m.light(*w.pt(7.42+s*3.21,4.79,2.76),4.8,"548eff")
    for x in (-11,-7,-3):
        m.light(x,21.52,3.21,4.52,"ffcb86",True)
    if m.detail:
        for y in (5.76,-7.2):
            mechanical(m,-6.66,y,8.23,3.86,5.11,1.18,"848680",vents=2)
        rear=m.wall((-13.97,-19.69),(.73,-19.69))
        rear.panel(5.58,0,4.43,3.3,ink)
        rear.row(4,3.62,.43,1.52,window("4c433c"))
        for x in (-12.89,-.11):
            m.column(x,-19.91,-1.17,.103,9.43,ink,6)
