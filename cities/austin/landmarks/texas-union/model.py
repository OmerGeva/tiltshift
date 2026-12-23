"""Texas Union · Austin, Texas."""
from art import ashlar, brick, clay, lit_stone, metal, rectangle, warm
from details import archway, bench, hip, sash, shrub
from architecture import mechanical
from skyline import tower

PLACE = {'name': 'Texas Union',
 'at': [-97.74116759, 30.28664761],
 'angle': -4.84,
 'group': 'attraction',
 'order': 79,
 'view': [1.42, -37.56, 6.73, 18.94, 54, 43.84],
 'detail': 67,
 'replace': [[1.51, -8.03, 3, 3]],
 'anchor': [-0.93, -59.43, 22.96]}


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


def pickets(m,wall,z,h,color,spacing=1.98,*,base=True):
    """Return rail, top rail and slim metal uprights."""
    wall.box(wall.length/2,z+h-.09,wall.length,.09,.105,color)
    if base:
        wall.box(wall.length/2,z+.18,wall.length,.064,.074,color)
    n=round(wall.length/spacing) if m.detail else 2
    for j in range(max(n,1)+1):
        wall.box(j*wall.length/max(n,1),z,.084,.084,h,color)


def build(m):
    buff=brick("c19976")
    cream=ashlar("dfc39d")
    light=lit_stone("f6dfbf")
    clayroof=clay("b85a3c")
    timber="764936"
    iron=metal("474745")
    pane=warm("435968")
    # Long hip parallel to Guadalupe, with a lower service wing at the north.
    for x,y,w,d,h,r in [(.06,-30.93,32.63,42.51,11.44,4.81),(.58,20.25,34.21,45.14,12.78,3.02),
                        (22.32,-59.44,34.69,16.67,12.13,3.23)]:
        plan=rectangle(x,y,w,d)
        m.prism(plan,-3.62,h,buff)
        m.box(x,y,h,w+1.39,d+1.44,.35,timber)
        hip(m,x,y,h+.35,w+1.68,d+1.78,r,clayroof)
        for k,f in enumerate(m.walls(plan)):
            n=max(3,round(f.length/4.32))
            step=f.length/n
            for j in range(n):
                s=(j+.5)*step
                if m.detail:
                    sash(f,s,.69,2.11,3.17,pane,light,arched=False)
                    sash(f,s,4.91,2.37,h-5.91,pane,light)
                    f.box(s,h-.37,.29,1.58,.32,timber,.32)
                else:
                    f.panel(s,.86,2,3.1,pane)
                    f.panel(s,5.12,2.25,h-6.17,pane)
            for z in (.39,4.18,h-.48):
                f.box(f.length/2,z,f.length+.36,.42,.37,cream)
    # The central stair and north additions read as lower levels and flat roofs.
    for x,y,w,d,h in [(-.16,-5.07,31.42,15.69,12.29),(-20.22,1.36,14.26,24.88,5.93),
                      (.07,56.89,16.73,34,8.11),(-10.87,-59.84,10.34,15.55,8.5)]:
        m.box(x,y,-3,w,d,h+3,cream,top="ac9988")
        if m.detail:
            fenestration(m,rectangle(x,y,w,d),.56,h,2,3.27,pane,light,width=.44)
    mechanical(m,-4.76,22.31,15.61,8.24,11.42,2.62,"b19d87")
    # Arcade on West Mall with a narrow upper gallery.
    f=m.wall((5.14,-67.81),(39.49,-67.81))
    for i in range(7):
        s=(i+.5)*4.91
        f.arch(s,.63,3.56,6.35,pane,.34)
        archway(f,s,5.21,1.78,.38,.46,cream,light,.86,9)
        f.box(s,6.72,3.73,1.41,.32,light,.79)
        pickets(m,m.wall(f.xy(s-1.63,1.32),f.xy(s+1.63,1.32)),7.04,.89,iron,.39)
        if i%2:
            m.light(*f.pt(s,3.07,1.47),4.66,"ffda9d")
    # Entrance tower on the cross axis.
    x,y=-1.67,-60.85
    tower=rectangle(x,y,14.66,19.54)
    m.prism(tower,-3.6,16.98,cream)
    for k,f in enumerate(m.walls(tower)):
        u=f.length/2
        for z in (.34,8.62,15.68,16.53):
            f.box(u,z,f.length+.63,.63,.32,light)
        for j in range(3):
            s=u+3.46*(j-1)
            sash(f,s,10.11,1.88,3.61,pane,light,arched=False)
            if m.detail:
                f.box(s,9.81,2.39,.49,.29,timber,.21)
        if k==0:
            f.box(u,.44,8.19,.89,8.34,buff,.39)
            f.arch(u,.54,6.63,7.48,light,.93)
            f.arch(u,.54,5.35,6.78,pane,1)
            for j in (-1,1):
                f.box(u+3.02*j,.5,.61,1.11,4.77,cream,.71)
                f.panel(u+1.05*j,.57,1.94,3.66,timber,1.06)
                f.panel(u+1.05*j,1.24,1.46,2.57,pane,1.09)
                m.light(*f.pt(u+3.92*j,3.33,1.48),4.93,"ffd491",True)
            archway(f,u,4.61,2.65,.61,.41,light,cream,1.29,16)
        if m.detail:
            for j in range(10):
                f.box((j+.5)*f.length/10,16.09,.28,2.16,.47,timber,.52)
    m.box(x,y,16.98,17.21,22.18,.46,timber)
    hip(m,x,y,17.44,17.48,22.46,2.66,clayroof,6.72)
    for j in range(9):
        m.box(x,-71.73-j*.41,-2.13,10.14+j*.29,.49,2.75-.16*j,cream,top="e4d3b7")
    with m.drape():
        for u in (11,20,29,37):
            bench(m,u,-71.53,.17,2.64)
        if m.detail:
            for i in range(8):
                shrub(m,-17.46,-48.26+i*4.74,.32,1.08,"728854")
