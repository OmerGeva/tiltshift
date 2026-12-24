"""The Independent · Austin, Texas."""
from art import clear_glass, curtain, glass, lit_stone, metal, rectangle, water
from architecture import arcade, facade

PLACE = {'name': 'The Independent',
 'at': [-97.75094196, 30.26774395],
 'angle': -17.7,
 'group': 'building',
 'order': 7,
 'view': [-3, 0, 95, 17.184, 58, -11.3],
 'detail': 67,
 'replace': [[-2.0, 1.82, 3, 3]],
 'anchor': [-12, -2, 211]}

FLOOR = 3.25
SOUTH, NORTH = -18.2, 13.3
WIDTH = 45
WEST, EAST = -37, -32.8          # west edge of the two tier positions
# Balcony recesses as fractions of the south, east, north and west walls,
# each read from left to right from outside. The plans mirror tier by tier.
STACKS = {
    EAST: [[(.17,.285),(.43,.55),(.86,.975)], [(.50,.63)],
           [(.025,.14),(.47,.59)], [(.27,.39),(.70,.82)]],
    WEST: [[(.03,.145),(.43,.53),(.65,.775)], [(.27,.39),(.70,.82)],
           [(.42,.54),(.86,.975)], [(.50,.63)]],
}
# A pale green glass strip runs the height of each tier.
STRIPS = {EAST: [.70,.40,.30,.12], WEST: [.29,.55,.70,.36]}


def tier(m, x, z, floors, white, panes, shade, mint, silver):
    """Glass block with open balcony slots and a white edge at each slab."""
    plan=rectangle(x+WIDTH/2,(SOUTH+NORTH)/2,WIDTH,NORTH-SOUTH)
    top=z+floors*FLOOR
    deep=1.75
    for i,w in enumerate(m.walls(plan)):
        cuts=[(a*w.length,b*w.length) for a,b in STACKS[x][i]]
        u=0
        for a,b in cuts:
            w.panel((u+a)/2,z,a-u,top-z,panes,0)
            p,q,r,s=w.xy(a),w.xy(a,-deep),w.xy(b,-deep),w.xy(b)
            for (c,d),paint in zip(((p,q),(q,r),(r,s)),(white,"b3b8b5",white)):
                m.quad((*c,z),(*d,z),(*d,top),(*c,top),paint)
            w.panel(a+(b-a)*.62,z,(b-a)*.58,top-z,shade,.06-deep)
            # Far away, pairs of storeys share one rail so the slots stay legible.
            step=1 if m.detail else 2
            for j in range(0,floors,step):
                h=z+j*FLOOR
                w.panel((a+b)/2,h,b-a,1.32*step**.5,white,-.06)
                if m.detail:
                    m.quad((*p,h+.3),(*s,h+.3),(*r,h+.3),(*q,h+.3),"c3c5c0")
            u=b
        w.panel((u+w.length)/2,z,w.length-u,top-z,panes,0)
        w.panel(STRIPS[x][i]*w.length,z,1.15,top-z,mint,.05)
        for j in range(floors):
            if m.detail:
                w.panel(w.length/2,z+j*FLOOR-.02,w.length,.34,white,.10)
        # Strong lines close the bottom and top of every shifted block.
        w.panel(w.length/2,z-.45,w.length,.95,white,.13)
        w.panel(w.length/2,top-.5,w.length,.95,white,.13)
        if m.detail:
            n=round(w.length/2.85)
            for j in range(1,n):
                s=w.length*j/n
                if not any(a-.2<s<b+.2 for a,b in cuts):
                    w.panel(s,z,.10,top-z,silver,.07)
    m.cap(plan,top,"d5d3cb")
    m.quad(*[(*p,z-.45) for p in plan[::-1]],white)      # soffit
    return plan,top


def crown(m, z, top, white, steel):
    """Open mesh screen, outrigger frame and concrete damper tank.

    The screen is set in from the west and north edges of the last tier.
    """
    x0,x1,y0,y1=-30.2,7.4,SOUTH+.6,7.4
    screen=rectangle((x0+x1)/2,(y0+y1)/2,x1-x0,y1-y0)
    mesh=clear_glass("9ba5a8")
    rim=top-1.9
    m.cap(screen,z+.06,"85837d")
    for w in m.walls(screen):
        w.panel(w.length/2,z,w.length,rim-z,mesh,0)
        w.panel(w.length/2,z,w.length,rim-z,mesh,-.3)
        rods=24 if m.detail else 8
        for j in range(1,rods):
            h=z+(rim-z)*j/rods
            m.wire(w.pt(0,h),w.pt(w.length,h),.085 if m.detail else .2,"a3adb0")
        for h in ((z+.1,z+(rim-z)*.36,z+(rim-z)*.7,rim-.2) if m.detail else (rim-.3,)):
            w.box(w.length/2,h,w.length,.24,.26,steel)
        n=max(1,round(w.length/6.2))
        for j in range(n):
            m.box(*w.xy(w.length*j/n),z,.56,.56,(top if j==0 else top-.5)-z,white if j==0 else steel,w.angle)
        if m.detail:
            k=round(w.length/1.55)
            for j in range(1,k):
                m.box(*w.xy(w.length*j/k),z,.13,.13,top-.9-z,steel,w.angle,bottom=False)
    # Tank on the core, tied to the perimeter by a three-by-three frame.
    cx,cy,a,b=-11.4,-5.0,6.3,5.6
    m.box(cx,cy,z,2*a,2*b,rim-z-.5,"b9b7af",top="e2e0d8",bottom=False)
    h=rim-.65
    for s in (-1,1):
        px,py=cx+s*a,cy+s*b
        for tip,root in (((px,y0),(px,cy-b)),((px,y1),(px,cy+b)),
                         ((x0,py),(cx-a,py)),((x1,py),(cx+a,py))):
            m.beam((*tip,h),(*root,h),.36,white,4)
            if m.detail:
                m.beam((*tip,z+.4),(*root,h-.3),.27,steel,4)
    if m.detail:
        for u,v,w,d in ((-23.5,-1,6,3.2),(1.5,-7,3,8),(-10,-14.6,10,2.6)):
            m.box(u,v,z,w,d,2.5,"8d979a",top="aab1b2",bottom=False)
    for x,y in screen:
        m.light(x,y,top-.04,1.81,"ff6550",True)
    for x,y in ((-22,-12),(0,-12),(-22,3),(0,3)):
        m.light(x,y,z+4,9,"9db9ff")


def solar(m, x, y, z, w, d):
    """Raised photovoltaic canopy over the roof parking."""
    m.box(x,y,z,w,d,.35,"d7d9d6",top=glass("2d3f55"))
    if m.detail:
        for along_x,span,cross in ((True,w,d),(False,d,w)):
            n=round(span/2.1)
            for j in range(1,n):
                s=span*(j/n-.5)
                p=(x+s,y,.13,cross) if along_x else (x,y+s,cross,.13)
                m.quad(*[(*q,z+.41) for q in rectangle(*p)],"a9b4ba")


def build(m):
    concrete=lit_stone("d8dad6")
    white=lit_stone("e4e5e0")
    silver=metal("a5b0b2")
    steel=metal("8a9699")
    panes=curtain("688a97")
    shade=glass("5b7480")
    mint=glass("a9c9bd")

    # Garage outline follows the 2023 survey. The low southeast wing is separate.
    base=[(-42,-23.8),(32.6,-23.8),(32.6,27.7),(25.7,27.7),(25.7,33.1),
          (-32.2,33.1),(-32.2,27.6),(-40,27.6),(-40,21.3),(-42,21.3)]
    roof=26.49
    arcade(m,base,5.72,"b1aba1",glass("4e626b"),bay=6.95,cap=False)
    facade(m,base,5.72,roof,metal("748085"),silver,bay=2.05,pier=.44,floors=7,
           belt=.79,rail="9fa6a5",cap=False,crown=concrete)
    for w in m.walls(base):
        if m.detail and w.length>11:
            for j in range(round(w.length/4.13)):
                w.panel(1.41+j*4.13,5.92,.82,20.12,metal("b7bfbd") if j%3 else "d6d7cd",.23)
    # Parking is open to the sky between the edge canopies.
    court=[(11.5,-16.8),(25.8,-16.8),(25.8,25.6),(11.5,25.6)]
    m.cap(base,roof,"cfcdc5",holes=[court[::-1]])
    m.sides(court[::-1],23.3,court[::-1],roof,"6d7475")
    m.cap(court,23.3,"a3a29c")
    seam="aab2b8"
    m.box(-2.2,29.4,roof+.1,54.6,6.2,.35,seam)
    m.box(19.2,4.5,25.7,8.6,27,.4,seam)
    if m.detail:
        m.box(19.2,4.5,26.1,.3,27,.1,"8c979d",bottom=False)
        for y in (-7,1,9,16):
            m.column(19.2,y,23.3,.2,2.4,silver,6,cap=False)
        for i,y in enumerate((-13.5,-10.4,-3,3.4,12,21)):
            m.box(13.4,y,23.35,4.3,1.8,1.35,("d9dbd8","56616a","8e3f3a")[i%3],bottom=False)
    solar(m,29.2,1.5,roof+.1,5.9,45)
    solar(m,17.8,-20.3,roof+.1,15.8,6)
    for y in (-11,4,19):
        m.light(24.6,y,24.3,5,"ffc98c")

    # Low pavilion beside the creek trail.
    pavilion=[(20.7,-32.2),(41.7,-32.2),(41.7,-10.4),(32.7,-10.4),(32.7,-23.9),(20.7,-23.9)]
    arcade(m,pavilion,5.4,"d5d2c8",curtain("4e626b"),bay=5.1,cap="e3e1da",sides=[0,1,2,5])

    # Level nine: recessed amenity rooms, south pool deck and tower columns.
    facade(m,rectangle(-14.2,3.8,43,37),roof,31.7,curtain("41616d"),concrete,bay=5.33,
           pier=.5,crown=white,cap="dddbd3")
    m.prism(rectangle(-14.2,-2.4,40,27.5),31.7,32.45,"8f9896",cap=False)
    deck=[(-31.4,-23.7),(-28.1,-26.8),(-20,-27.5),(-16.8,-25.3),(-10.3,-28.8),
          (-6.3,-26.3),(-4.7,-23.7)]
    m.prism(deck,roof-1.1,roof+.06,white,cap="d8d2c4")
    m.quad(*[(*p,roof-1.1) for p in (deck[0],deck[3],deck[2],deck[1])],white)
    m.quad(*[(*p,roof-1.1) for p in (deck[0],deck[6],deck[4],deck[3])],white)
    m.tri(*[(*p,roof-1.1) for p in (deck[6],deck[5],deck[4])],white)
    m.cap([(-27,-22.6),(-16.6,-23.8),(-11.2,-27.6),(-7,-25.4),(-7.6,-22.3),
           (-14.2,-20.2),(-27,-19.9)],roof+.17,water("49afbd"))
    if m.detail:
        for a,b in zip(deck,deck[1:]):
            w=m.wall(a,b)
            w.box(w.length/2,roof+.06,w.length,.06,1.1,clear_glass("9cc4c4"),-.1)
        for j in range(5):
            m.box(-38.6+j*1.9,-21.6,roof+.02,.8,2,.42,"fcf7e6",.2,bottom=False)
    for x in (-31,-21,-11,-1,9):
        m.column(x,SOUTH+1.5,roof,.55,5.95,concrete,8 if m.detail else 5,cap=False)

    # 14 + 10 storeys, the sky deck, then 17 + 7. South and north faces align.
    paints=(white,panes,shade,mint,silver)
    _,z=tier(m,EAST,32.86,14,*paints)
    _,sky=tier(m,WEST,z,10,*paints)
    high=sky+5.9
    lounge=glass("4a7080")
    # Level 34 is recessed on the south and projects nine metres on the east.
    facade(m,rectangle(-12.4,-.3,39,24.4),sky,high-.4,curtain("3f6171"),silver,bay=3.9,pier=.2,cap=False)
    x0,x1,y0,y1=7,WEST+WIDTH+9.14,-11.6,13.1
    wing=rectangle((x0+x1)/2,(y0+y1)/2,x1-x0,y1-y0)
    m.prism(wing,sky-.55,high-.75,lounge,cap="d9d8d0")
    m.quad(*[(*p,sky-.55) for p in wing[::-1]],white)
    for w in m.walls(wing)[:3]:
        w.panel(w.length/2,sky-.55,w.length,.8,white,.1)
        w.panel(w.length/2,high-1.4,w.length,.65,white,.1)
        if m.detail:
            n=round(w.length/2)
            for j in range(n+1):
                w.panel(w.length*j/n,sky,.12,high-sky-1,silver,.07)
    for x in (-31,-20.5,-10,.5):
        m.column(x,SOUTH+1.3,sky,.6,high-sky-.45,concrete,8 if m.detail else 5,cap=False)
    _,z=tier(m,EAST,high,17,*paints)
    _,z=tier(m,WEST,z,7,*paints)
    crown(m,z,210.91,white,steel)
