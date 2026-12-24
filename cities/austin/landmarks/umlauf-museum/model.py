"""UMLAUF Sculpture Garden and Museum · Austin, Texas."""
from math import cos, pi, sin, tau
from art import ashlar, circle, edges, glass, metal, scale, setts, standing_seam, warm, water
from details import boulder, lamp, sedge, shrub
from bridges import girder

PLACE = {'name': 'UMLAUF Sculpture Garden and Museum',
 'at': [-97.76614519, 30.26327646],
 'angle': 44,
 'group': 'attraction',
 'order': 40,
 'view': [6.5, 1.5, 2.2, 19.85, 54, -112],
 'detail': 67,
 'replace': [[0.53, 0.26, 3, 3], [8.41, 22.46, 3, 3]],
 'anchor': [1, 1, 9.2],
 'clear': [[-1.1, 1.8, 23.1, 39.82], [11.81, 17.11, 13, 13], [20.14, 4.2, 15.6, 19.42],
           [1.8, -21.7, 8, 8.6], [28.6, 9, 13, 17]]}

STONE = ashlar("e6dcc5")
FRAME = "858983"
SASH = "a9b3ac"
SIDING = "8b7767"
ROOF = standing_seam("b4bfc0")
RIM = metal("87938f")
FLAT = "b9bbb4"
BRICK = setts("8f6d5c")
DARK = glass("40565a")
WARM = warm("505f58")

# Gallery frame: eight equal bays, the open porch takes the southern four.
SOUTH, NORTH, BAYS = -17.5, 17.1, 8
BAY = (NORTH-SOUTH)/BAYS
MID = SOUTH+4*BAY
WEST, EAST, RIDGE = -3.1, 5.9, 1.05
EAVE, PEAK = 3.98, 7.65


def floor(m, corners):
    """Brick laid to the gentle cross-fall, so lawn never shows through it."""
    low = [(x,y,-2.4) for x,y,_ in corners]
    for i in range(4):
        j = (i+1)%4
        m.quad(low[i],low[j],corners[j],corners[i],STONE)
    m.quad(*corners,BRICK)


def roof(m):
    """Galvanized gable with a real edge and a pale board ceiling."""
    y0, y1 = SOUTH-.42, NORTH+.3
    for s in (-1, 1):
        x = RIDGE+s*5.18
        a, b = (y0, y1) if s > 0 else (y1, y0)
        m.quad((x,a,EAVE),(x,b,EAVE),(RIDGE,b,PEAK),(RIDGE,a,PEAK),ROOF)
        m.quad((x,b,EAVE-.2),(x,a,EAVE-.2),(RIDGE,a,PEAK-.2),(RIDGE,b,PEAK-.2),"d9d2c1")
        m.quad((x,a,EAVE-.2),(x,b,EAVE-.2),(x,b,EAVE),(x,a,EAVE),RIM)
        for y, k in ((y0, 1), (y1, -1)):
            p = [(x,y,EAVE-.2),(RIDGE,y,PEAK-.2),(RIDGE,y,PEAK),(x,y,EAVE)]
            m.quad(*(p if s*k < 0 else p[::-1]), RIM)
    if m.detail:
        m.box(RIDGE,(y0+y1)/2,PEAK-.03,.34,y1-y0,.09,RIM)


def glazed_bay(m, wall, s, width, seed, lit=()):
    """Three uneven lights, a low rail, the timber beam and a clerestory."""
    parts = (.2, .4, .4) if seed % 2 else (.4, .4, .2)
    u = s-width/2
    for i, part in enumerate(parts):
        w = width*part
        pane = WARM if i in lit else DARK
        wall.panel(u+w/2, .22, w-.09, 2.42, pane, .02)
        wall.panel(u+w/2, 3.08, w-.09, .56, DARK, .02)
        if m.detail and i:
            wall.box(u, .2, .09, .09, 3.5, SASH, .05)
        u += w
    if m.detail:
        wall.box(s, .84, width, .1, .09, SASH, .06)
        wall.box(s, .14, width, .1, .1, SASH, .06)


def gallery(m):
    length = NORTH-SOUTH
    m.box((WEST+EAST)/2,(MID+NORTH)/2,-2.4,EAST-WEST+.5,NORTH-MID+.3,2.54,STONE,top=BRICK)
    y0, y1 = SOUTH-.15, MID-.15
    floor(m,[(-3.7,y0,.64),(EAST+.25,y0,.24),(EAST+.25,y1,.14),(-3.7,y1,.2)])
    roof(m)
    garden = m.wall((EAST-.12,SOUTH),(EAST-.12,NORTH))
    for i in range(BAYS+1):
        y = SOUTH+i*BAY
        m.box(EAST,y,.14,.36,.36,3.6,FRAME)
        if i < 5:
            m.box(WEST,y,.14,.32,.32,3.6,FRAME)
            m.box((WEST+EAST)/2,y,3.36,EAST-WEST-.36,.24,.34,FRAME)
    m.box(EAST,(SOUTH+NORTH)/2,3.66,.26,length,.24,FRAME)
    for i in range(BAYS):
        m.box(EAST,SOUTH+(i+.5)*BAY,2.7,.24,BAY-.36,.32,FRAME)
    # The same few panes are occupied at either level of detail.
    for i, lights in enumerate(((1, 2), (), (0, 1), (2,))):
        glazed_bay(m,garden,(4.5+i)*BAY,BAY-.36,i,lights)
    # Glass partition between porch and gallery.
    end = m.wall((WEST,MID),(EAST,MID))
    for i in range(3):
        glazed_bay(m,end,1.5+3*i,2.94,i,(1,) if i == 1 else ())
    end.box(4.5,2.7,9,.2,.32,FRAME)
    # The porch gable stays open; a post and rafters stand against the sky.
    for x in (RIDGE-4.7, RIDGE+4.7):
        girder(m,(x,SOUTH,EAVE-.1),(RIDGE,SOUTH,PEAK-.42),.2,.26,FRAME)
    m.box(RIDGE,SOUTH,3.7,.24,.24,PEAK-4.1,FRAME)
    # Timber-clad north end with its high strip windows beside the stone bar.
    m.quad((EAST,NORTH,.14),(WEST,NORTH,.14),(WEST,NORTH,3.7),(EAST,NORTH,3.7),SIDING)
    m.tri((EAST+.1,NORTH,3.7),(WEST-.7,NORTH,3.7),(RIDGE,NORTH,PEAK-.24),SIDING)
    side = m.wall((WEST,NORTH),(WEST,9.4))
    side.panel(side.length/2,.14,side.length,3.7,SIDING,0)
    for i in range(3):
        side.panel(1.25+2.55*i,2.92,2.2,.62,DARK,.05)
        side.box(2.55*i+.12,.14,.24,.22,3.6,FRAME,.06)
    side.box(side.length/2,2.66,side.length,.2,.2,FRAME,.06)
    if m.detail:
        side.panel(.95,.2,1.02,2.3,DARK,.06)
        for j in range(6):
            side.box(4.9,.48+j*.36,5.3,.05,.035,"766456",.03)


def stone_bar(m):
    """Flush limestone screen, parapet and the deep square-cut passage."""
    x0, x1, y0, y1 = -8.95, -3.7, -19.3, 9.4
    a, b = -6.84, -3.7
    x, w = (x0+x1)/2, x1-x0
    for u, v in ((y0,a),(b,y1)):
        m.box(x,(u+v)/2,-2.4,w,v-u,5.86,STONE,top=False,bottom=False)
    m.box(x,(a+b)/2,2.62,w,b-a,.84,STONE,top=False)
    floor(m,[(x0,a,.54),(x1,a,.38),(x1,b,.28),(x0,b,.46)])
    m.quad((x0,y0,3.46),(x1,y0,3.46),(x1,y1,3.46),(x0,y1,3.46),FLAT)
    for px in (x0+.18,x1-.18):
        m.box(px,(y0+y1)/2,3.46,.36,y1-y0,.27,STONE,bottom=False)
    m.box(x,y1-.18,3.46,w-.72,.36,.27,STONE,bottom=False)
    m.box(x,y0-1.05,-2.4,w,2.1,6.38,STONE,top=FLAT,bottom=False)
    front = m.wall((x0,y1),(x0,y0-2.1))
    if m.detail:
        front.panel(29.6,.85,1.05,2.1,"6f665b",.04)
        for y in (-12.2,3.1):
            m.box(-5.35,y,3.46,.72,.72,.4,"d6d8d1")
        m.light(x,(a+b)/2,1.9,1.5,"ffc98a",True)
    # Slender multi-stem trees and low planting against the stone.
    with m.drape():
        for i,y in enumerate((-16.4,-11.4,.9,6.2)):
            m.tree(-10.3,y,.05,2.8+.2*(i*5%3),"redbud")


def octagon(m):
    """Glazed garden room, low eyebrow roof, clerestory and pointed metal cap."""
    x, y, turn = 12.2, 15.45, pi/8
    m.column(x,y,-2.4,4.32,2.95,STONE,8,phase=turn)
    m.column(x,y,.55,4.12,2.4,DARK,8,cap=False,phase=turn)
    m.prism(circle(x,y,4.78,8,turn),2.92,3.14,RIM,FLAT,bottom=True)
    m.column(x,y,3.14,4.02,.96,DARK,8,cap=False,phase=turn)
    outer = circle(x,y,4.62,8,turn)
    m.prism(outer,4.0,4.12,RIM,cap=False,bottom=True)
    for i,(p,q) in enumerate(edges(outer)):
        m.tri((*p,4.12),(*q,4.12),(x,y,6.5),ROOF)
        if m.detail:
            m.beam((*p,4.14),(x,y,6.52),.055,RIM,4)
    for i,(p,q) in enumerate(edges(circle(x,y,4.14,8,turn))):
        m.box(*p,.55,.24,.24,3.48,FRAME)
        face = m.wall(p,q)
        if i in (0,5):
            face.panel(face.length*.5,.66,face.length*.3,2.1,WARM,.03)
        if m.detail:
            for k in (1,2):
                face.box(face.length*k/3,.55,.08,.09,3.48,SASH,.02)
            face.box(face.length/2,2.2,face.length,.09,.08,SASH,.02)
    m.box(7.2,18.2,-2.4,3.0,4.2,5.3,DARK,top=False)
    m.box(7.2,18.2,2.82,3.3,4.45,.2,RIM,top=FLAT)
    if m.detail:
        for u in (5.8,6.7,7.6):
            m.box(u,16.06,.1,.1,.1,2.72,SASH)
    m.box(8.42,22.46,-1.8,3.7,3.05,4.9,SIDING,top=FLAT)


def patio(m):
    """Brick court beyond the open porch, sheltered by a low rock wall."""
    with m.drape():
        m.box(1.82,-21.62,-.6,7.2,8.04,.68,STONE,top=BRICK)
        m.box(1.82,-25.5,.05,7.2,.45,.82,STONE)
        m.box(5.2,-23.3,.05,.45,3.95,.82,STONE)


def pond(m,x,y,z,rx,ry,seed=0,*,bank="9f977e",color="4d8279"):
    """Irregular shore with a low stone coping, lilies and marsh plants."""
    n=26 if m.detail else 14
    ring=[]
    for j in range(n):
        a=j*tau/n
        r=1+.17*sin(3*a+seed)+.08*cos(5*a-seed)
        ring.append((x+rx*r*cos(a),y+ry*r*sin(a)))
    m.prism(scale(ring,1.072,x,y),z-2.73,z,bank)
    m.cap(ring,z+.053,water(color))
    if m.detail:
        for j in range(n):
            u,v=ring[j]
            if j%4 == 0:
                boulder(m,u,v,z,.78,.54,.42,j+seed,"a39b87","c9b992")
            else:
                sedge(m,u,v,z,.7+.12*(j%3),j)
        for j in range(1,n,4):
            u,v=ring[j]
            for dx,dy in ((0,0),(.42,.33),(-.2,.5)):
                m.column(x*.3+u*.7+dx,y*.3+v*.7+dy,z+.061,.21,.05,"799148",6)


def build(m):
    stone_bar(m)
    gallery(m)
    octagon(m)
    patio(m)
    pond(m,28.6,9,-.7,4.7,7.2,5)
    with m.drape():
        for x,y,h,kind in ((11.6,-19.5,8,"oak"),(20.5,-14.5,7,"oak"),(24.5,20.5,8,"oak"),
                           (13.6,25.6,8.2,"oak"),(4.2,25.2,8,"oak"),(-3.4,22.6,7.5,"elm"),
                           (37,5,7,"oak"),(-6.8,-25.6,6.5,"oak"),(8.6,-26,5,"redbud")):
            m.tree(x,y,.1,h,kind)
        # Clipped hedge below the gallery glass, with a gap at each post.
        for i in range(4):
            m.box(6.95,MID+(i+.5)*BAY,-.1,.7,BAY-.7,.55,"5f7f49")
        # Empty stone pedestals; no artwork is reproduced.
        for x,y in ((9.2,-9.6),(15,3.6),(16.2,-9.4)):
            m.box(x,y,-.2,.85,.85,1.15,STONE)
        for x,y,r in ((18.5,10.8,.9),(20.2,4.2,.8),(21.3,1.5,.95),(18.2,14.3,.8)):
            shrub(m,x,y,.05,r,"63814b",7)
    if m.detail:
        # Pools stay beneath the ceiling, so none washes through the roof.
        for i in range(4):
            m.light(1.4,SOUTH+(i+.5)*BAY,2.3,2.2,"ffcb84",True)
        for x,y in ((10.3,-8),(13.6,.8),(13.6,8.8)):
            with m.drape():
                lamp(m,x,y,.05,2.7)
