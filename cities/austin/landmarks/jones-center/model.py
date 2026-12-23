"""The Contemporary Austin – Jones Center · Austin, Texas."""
from art import brass, clear_glass, curtain, lit, lit_stone, metal, pavers, rectangle, window
from architecture import mechanical

PLACE = {'name': 'The Contemporary Austin – Jones Center',
 'at': [-97.74270878, 30.26958294],
 'angle': -17.28,
 'group': 'attraction',
 'order': 83,
 'view': [-0.7, -36.54, 6.41, 19.88, 38, 32.28],
 'detail': 67,
 'replace': [[0.29, 0.35, 3, 3]],
 'anchor': [11.53, -38.21, 18.61]}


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
    chalk="e6e5dd"
    cool=metal("b3c2c4")
    frame=metal("566770")
    glasswork=curtain("4b7581")
    light=lit_stone("e8f3e8")
    # A continuous series of attached stores is one municipal footprint.
    blocks=[(-.2,-1.82,49.38,14.35,16.45,"b48066"),(-.3,11.21,49.11,11.63,9.16,"c7ac8e"),
            (-.26,23.2,48.97,12.31,9.48,"bda288"),(-9.56,35.99,30.24,13.26,13.48,"b28d6b"),
            (15.04,35.97,18.82,13.31,8.86,"b7583d"),(3.01,-15.53,23.86,12.96,13.84,"beaa8e"),
            (19.78,-18.94,9.48,19.73,8.55,"d3ba91"),(-2,-25.43,33.98,6.92,4.06,"aa8d76")]
    for x,y,w,d,h,c in blocks:
        plan=rectangle(x,y,w,d)
        m.prism(plan,-3.54,h,c,cap="b7b3a7")
        if m.detail:
            fenestration(m,plan,.37,h-.76,max(1,round(h/4)),4.12,window("595654"),"d8ccaf")
            m.edge(plan,h,.22,"ede0c5",4)
            mechanical(m,x,y,h,w*.24,d*.35,1.18,"959389",vents=1)
    # Two pale street walls and a deep glazed return on Congress.
    gallery=rectangle(-.32,-36.21,49.31,14.88)
    m.prism(gallery,-3.51,10.86,chalk,cap=pavers("bc9774"))
    south,east,north,west=m.walls(gallery)
    storefront(m,east,7.42,-1.36,14.67,4.93,7,frame,glasswork,entry=(2,3))
    storefront(m,south,41.22,-1.49,15.86,4.62,8,frame,glasswork,entry=(3,))
    canopy(m,east,7.53,3.47,15.69,2.43,light,cool,posts=False)
    canopy(m,south,40.83,3.47,20.78,1.86,light,cool,posts=False)
    south.box(43.04,5.27,10.87,1.41,4.34,cool,.65)
    south.panel(43.04,5.43,10.41,3.97,glasswork,1.37)
    south.box(43.04,5.06,11.37,1.72,.22,light,.89)
    for j in range(1,5):
        south.panel(37.82+j*2.08,5.46,.104,3.93,frame,1.43)
    for face in (south,east):
        face.box(face.length/2,10.54,face.length,.37,.41,light)
        face.panel(face.length/2,10.95,face.length,1.13,clear_glass("9ebdbb"))
        face.box(face.length/2,12.06,face.length,.09,.09,cool,.026)
    # The random-looking pattern is built as staggered rows of small lit panes.
    if m.detail:
        for face,cols,rows,left,w,low,h in [(south,17,8,.53,31.62,-.52,10.82),
                                             (east,7,5,.36,14.11,4.09,6.21),
                                             (south,3,2,32.39,4.23,4.54,5.72)]:
            for i in range(cols):
                for j in range(rows):
                    s=left+(i+.26+(i*41+j*17)%15/30)*w/cols
                    z=low+(j+.11+(i*63+j*13)%17/27)*h/rows
                    face.panel(s,z,.64,.281,"557e76",.075)
                    face.panel(s,z+.042,.54,.192,lit("6cd6b0") if (i+j)%3 else lit("74b5b6"),.093)
    # Narrow silver canopy held up on two lines of fine posts.
    m.box(-22.05,-34.24,10.86,5.27,9.34,8.96,"b6b6ae",top=cool)
    m.box(.91,-36.33,17.8,46.23,14.16,.63,cool,top="d9dfdc")
    for x in (-18.26,-4.52,9.21,22.95):
        for y in (-42.18,-30.36):
            m.column(x,y,10.86,.135,6.97,"e1e4dd",6)
            if m.detail:
                m.wire((x,y,17.65),(x,-36.33,17.65),.114,frame)
        m.light(x,-41.78,15.18,9.78,"ffdda9",True)
    if m.detail:
        for i in range(33):
            m.box(-21.72+i*1.41,-36.33,18.43,.068,14.13,.066,"c0cbc8")
        for i in range(8):
            m.box(.81,-43+i*1.93,18.44,45.87,.064,.051,"c0cbc8")
        for x in (-15,-7.52,.1,7.79,15.4):
            m.box(x,-39.37,10.86,4.91,.93,.56,"bd8256")
        m.light(23.77,-42.81,3.24,9.63,"e4ffee")
        north.row(8,5.61,2.2,3.26,glasswork)
