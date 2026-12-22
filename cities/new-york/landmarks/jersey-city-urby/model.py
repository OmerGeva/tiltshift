"""Urby at Harborside. Alternating cantilevers on a shared central core."""
from art import rectangle, metal, curtain, silvered, warm, glass, pavers, turf, water

PLACE = dict(name="Jersey City Urby", at=[-74.0347569,40.72044055],
             angle=-7.8, anchor=[-1,-6,218], group="tower", order=16,
             view=[0,-6,109,16.84,57,-59],detail=84,
             replace=[[0,-8,41,51],[35,-15,46,44]], clear=[[2,-8,36,43],[37,-15,43,44]])
OPAQUE=metal("313f4a")
SPINE=glass("2a3b47")
NIGHT=curtain("345366")
SEA=curtain("52738a")
RAIL=metal("a7b3af")
END=metal("c6cacc")
STONE="d2d1c6"


def floors(m, x,y, bottom, count, tint, index):
    step=3.016
    h=step*count
    w,d=29.41,36.84
    m.box(x,y,bottom,w,d,h,tint,top=OPAQUE)
    for i,wall in enumerate(m.walls(rectangle(x,y,w,d))):
        n=round(wall.length/1.48)
        for j in range(n+1):
            u=j*wall.length/n
            if m.detail or j%2==0:
                wall.panel(u,bottom,.15 if m.detail else .14,h,RAIL if j%9 else OPAQUE,.072)
        for j in range(count):
            z=bottom+j*step
            wall.panel(wall.length/2,z,wall.length,.56,RAIL if tint==SEA else OPAQUE,.12)
            if m.detail:
                for k in range(3):
                    u=(.5+(i*27+j*13+k*31+index)%n)*wall.length/n
                    wall.panel(u,z+.61,wall.length/n*.78,step*.64,warm("537178"),.137)
        wall.box(wall.length/2,bottom-.14,wall.length+.19,.46,.35,END if index%2 else OPAQUE,.11)
        if m.detail:
            wall.box(wall.length/2,bottom+h-.18,wall.length+.28,.53,.295,END,.16)


def build(m):
    # Lower wing and garden facing the river.
    m.box(29.32,-14.6,-3,53.57,35.83,27.42,glass("536979"),top=pavers("d7ccbf"))
    for w in m.walls(rectangle(29.32,-14.6,53.57,35.83)):
        for i in range(7):
            w.panel(w.length/2,3.23+i*3.3,w.length,.65,END,.12)
        n=round(w.length/4.14)
        for i in range(n+1):
            w.box(i*w.length/n,.01,.37,.51,24.37,STONE,.11)
    m.box(33.22,-15.41,24.42,21.8,7.08,.22,"b9d1c0",top=water("49c0ca"))
    for j in (-1,1):
        m.box(35.96,-15.4+j*13.67,24.41,37.4,4.2,.57,"999081",top=turf("749a57"))
        for i in range(7):
            m.tree(19+i*5.47,-15.4+j*13.67,24.98,4.18+(i*3)%4*.5,"honeylocust")
            if m.detail:
                m.box(24.2+i*3.16,-15.41+6.82*j,24.48,1.08,2.54,.37,"fff3d7")
    m.box(50.74,-15.3,24.42,7.3,19.94,3.44,OPAQUE,top="4a585f")
    m.box(-.93,-6.73,-3,27.21,32.87,10.48,glass("395062"),bottom=False)
    # Preserve the dark soffits and slightly offset slivers of terrace
    # between blocks even in the smaller model.
    z=7.48
    for i,(x,y,n) in enumerate(((-1.69,-7.13,10),(.97,-4.29,10),(-2.27,-7.58,10),
                               (.88,-6.79,7),(-1.37,-4.14,6),(.93,-7.52,9),
                               (-2.03,-7.42,8),(-1.36,-6.46,6))):
        floors(m,x,y,z,n,SEA if i in (1,4,6) else NIGHT,i)
        z+=n*3.016
    m.box(-1.36,-6.46,z,28.55,35.91,8.47,metal("94a8b3"),top="646a6c")
    for w in m.walls(rectangle(-1.36,-6.46,28.55,35.91)):
        for i in range(round(w.length/2.32)):
            w.box(.63+i*2.32,z,.43,.57,8.49,END,.16)
    m.box(-1.33,-6.17,z+8.47,13.78,19.31,1.63,OPAQUE,top="9b9c94")
    if m.detail:
        for i in range(6):
            m.column(-5.21+(i%2)*7.62,-12.06+(i//2)*5.74,z+10.1,2.18,.34,RAIL,12,cap=OPAQUE)
        for i in (-1,1):
            m.light(-14.5,-6.47+i*12,5.91,9.77,"ffc97c")
            m.light(28,-15+i*7,26.51,10,"ffd291")
