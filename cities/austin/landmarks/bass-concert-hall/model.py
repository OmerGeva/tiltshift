"""Bass Concert Hall · Austin, Texas."""
from art import brass, brick, curtain, glass, lit_stone, metal, rectangle, turf
from details import bench, cafe
from architecture import mechanical

PLACE = {'name': 'Bass Concert Hall',
 'at': [-97.73107028, 30.28662871],
 'angle': -4.94,
 'group': 'attraction',
 'order': 78,
 'view': [-10.9, -65.7, 14.48, 18.83, 55, -21.06],
 'detail': 67,
 'replace': [[-8.87, -0.79, 3, 3]],
 'anchor': [-11.41, -48.32, 36.14]}


def fenestration(m, plan, z, top, floors, pitch, pane, trim, *, arch=False, sides=None,
                 width=.55, height=.61, lintel=False, cornice=True):
    """Regular punched openings, keeping sills and recessed lights at street scale."""
    rise=(top-z)/floors
    for index,wall in enumerate(m.walls(plan)):
        if sides is not None and index not in sides:
            continue
        n=max(1,round(wall.length/pitch))
        step=wall.length/n
        w=min(width*step,1.73*height*rise if arch else step-.1)
        for i in range(floors):
            level=z+(i+.45*(1-height))*rise
            for j in range(n):
                u=(j+.5)*step
                if m.detail and (arch is True or (arch and i in arch)):
                    wall.arch(u,level,w,rise*height,pane,.078,6)
                else:
                    wall.panel(u,level,w,rise*height,pane,.078)
                if m.detail and lintel:
                    wall.panel(u,level-.12,w+.36,.16,trim,.14)
                    wall.panel(u,level+.044,.092,height*rise-.16,trim,.17)
        if cornice:
            wall.box(wall.length/2,top-.45,wall.length+.62,.53,.45,trim,.16)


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


def terrace(m,x,y,z,width,depth,count,shade="729754"):
    """Low linear planter on a high setback."""
    m.box(x,y,z,width,depth,.71,"b8b1a3",top=turf(shade),bottom=False)
    for i in range(count):
        q=(i+.5)/count-.5
        px,py=(x+q*width,y) if width>depth else (x,y+q*depth)
        m.tree(px,py,z+.7,3.2+(i*7)%4*.53,"oak")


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


def pickets(m,wall,z,h,color,spacing=1.98,*,base=True,end=True):
    """Return rail, top rail and slim metal uprights."""
    wall.box(wall.length/2,z+h-.09,wall.length,.09,.105,color)
    if base:
        wall.box(wall.length/2,z+.18,wall.length,.064,.074,color)
    n=round(wall.length/spacing) if m.detail else 2
    # End shared runs with a single post at the junction.
    for j in range(max(n,1)+int(end)):
        wall.box(j*wall.length/max(n,1),z,.084,.084,h,color)


def build(m):
    sand=brick("b99576")
    tawny=brick("a9795e")
    light=lit_stone("e6ceb2")
    bright="eee9d9"
    steel=metal("8a9799")
    dark=metal("425863")
    view=curtain("517686")
    # Low and high connected campus volumes share this municipal outline.
    for x,y,w,d,h in [(-61.72,-91.16,30.89,56.67,15.29),(-38.76,-87.67,16.28,11.75,12.57),
                      (10.09,5.13,91.49,30.45,14.39),(-10.08,-22.15,52.79,31.48,14.13),
                      (-41.41,-.51,11.31,18.88,6.38),(-32.45,74.52,62.38,38.38,11.28),
                      (-24.29,98.03,26.3,13.19,11.93),(18.62,85.98,20.28,77.73,26.48),
                      (51.89,57.34,47.29,19.98,26.27)]:
        m.box(x,y,-4.21,w,d,h+4.21,sand,top="b1a99d")
        if m.detail:
            fenestration(m,rectangle(x,y,w,d),.61,h,round(h/4.91),4.31,view,light,width=.47,height=.56)
    mechanical(m,12.25,67.36,26.48,9.61,11.14,3.91,"a8a197")
    m.box(4.03,71.47,6.52,11.6,10.29,4.96,light)
    m.box(12.81,34.13,6.71,10.56,31.48,4.14,steel,top="a8b5bc")
    for sign in (-1,1):
        f=m.wall((12.81+sign*5.29,34.13-sign*15.62),(12.81+sign*5.29,34.13+sign*15.62))
        f.row(9,7.21,2.88,2.88,view)
    # Fly tower and gradually lower backstage roofs.
    m.box(-10.39,-62.76,-2.61,48.96,61.22,26.54,sand,top="afa599")
    m.box(-10.63,-58.84,23.93,39.31,44.37,6.06,tawny,top="b9aea2")
    m.box(-12.07,-27.49,14.13,32.53,21.36,19.91,sand,top="ae9e89")
    m.box(-10.29,-87.07,23.93,44.81,16.7,4.14,sand,top="b3b0a5")
    for x,y,w,d,h in [(-12.07,-27.49,32.53,21.36,34.04),(-10.63,-58.84,39.31,44.37,29.99)]:
        for f in m.walls(rectangle(x,y,w,d)):
            f.box(f.length/2,h-.68,f.length+.39,.43,.73,light)
            if m.detail:
                for i in range(6):
                    f.box((i+.5)*f.length/6,h-5.62,.41,.3,5,sand)
    for j in (-1,1):
        f=m.wall((-10.39+24.48*j,-62.76-j*30.61),(-10.39+24.48*j,-62.76+j*30.61))
        for i in range(9):
            u=3.44+6.77*i
            f.box(u,1.33,1.14,1.13,22.61,tawny,.31)
            if (j>0 and i<4) or (j<0 and i>4):
                f.panel(u+2.86,1.67,3.92,15.18,view)
                for z in (5.17,9.01,13.42):
                    f.box(u+2.86,z,4.14,.45,.47,light,.15)
        f.box(30.61,22.54,61.42,.71,.91,light)
    # Low hatch covers and seams on the large theatre roofs.
    if m.detail:
        for i in range(5):
            m.box(-10.63,-72.46+7.17*i,30,38.87,.113,.081,"92897a",bottom=False)
        for i in range(2):
            mechanical(m,-20.11+i*15.46,-22.91,34.04,8.19,3.78,.83,"ac9c86",vents=1)
            m.box(-20.46+18.43*i,-72.61,30,3.7,3.02,.28,steel,top="ced1c5")
        for y in (-119.19,-93.58):
            mechanical(m,-61.99,y,15.29,8.63,4.01,.97,"b4ada4",vents=2)
    # Layered south lobby, entrance canopy and terrace.
    m.box(-10.24,-93.88,-3.2,47.08,4.91,26.93,sand)
    lobby=rectangle(-10.51,-99.32,31.52,7.34)
    m.prism(lobby,-2.68,20.69,view,cap="c7b8a9")
    for k,f in enumerate(m.walls(lobby)):
        if k==2:
            continue
        count=14 if k==0 else 3
        pitch=f.length/count
        for j in range(count):
            s=(j+.5)*pitch
            f.box(s-pitch*.5,1.39,.123,.49,19.45,bright,.15)
            for z in (5.44,10.11,14.88,19.77):
                if m.detail:
                    f.box(s,z,pitch,.41,.34,bright,.22)
                    if (j+int(z*.21))%4==0:
                        f.panel(s,z-3.87,pitch-.3,3.21,glass("abc6cb"),.15)
        f.box(f.length/2,20.39,f.length+.32,.67,.48,bright)
        pickets(m,f,20.88,1.16,dark,1.63,end=k==1)
    f=m.wall((-26.29,-103.07),(5.26,-103.07))
    storefront(m,f,15.76,1.06,24.12,4.43,12,dark,glass("405e70"),entry=(1,2,5,6,9,10))
    canopy(m,f,15.77,5.22,33.66,4.71,steel,bright)
    for j in range(8):
        m.box(-10.47,-103.41-j*.53,-1.5,31.87+j*.69,.65,2.71-.16*j,light,top="e3d9cc")
    for j in range(5):
        m.light(-24.59+7.12*j,-104.37,3.94,3.61,"ffdfa8")
    if m.detail:
        for i in (-1,1):
            terrace(m,-10.51+i*12.74,-99.7,20.69,2.74,4.87,2)
            for j in range(2):
                cafe(m,-10.51+i*(3.97+j*4.08),-99.87,20.69,"d6dbd4")
        with m.drape():
            for i in range(5):
                bench(m,-26.29+i*7.93,-113.69,.18,3.31)
