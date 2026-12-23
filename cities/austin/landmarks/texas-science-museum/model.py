"""Texas Science and Natural History Museum · Austin, Texas."""
from math import cos, sin, sqrt, tau
from art import ashlar, brass, leaf, lit_stone, rectangle, warm
from architecture import mechanical

PLACE = {'name': 'Texas Science and Natural History Museum',
 'at': [-97.73233778, 30.28698811],
 'angle': -5.24,
 'group': 'attraction',
 'order': 74,
 'view': [-2.48, 0.34, 9.14, 19.531, 55, 117.24],
 'detail': 67,
 'replace': [[-2.28, -0.28, 3, 3]],
 'anchor': [-5.51, 1.2, 24.17]}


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


def flowerbed(m,x,y,z,rx,ry,bloom,seed=0,*,mulch="638644",curb="c8ad86"):
    """An oval bed with clusters of color raised above the leaf plane."""
    n=16 if m.detail else 9
    ring=[(x+rx*cos(i*tau/n),y+ry*sin(i*tau/n)) for i in range(n)]
    m.prism(ring,z-.21,z+.19,curb,mulch)
    if m.detail:
        for j in range(min(19,round(rx*ry*2)+2)):
            a=j*2.39996+seed
            r=.85*sqrt((j+1)/(min(19,round(rx*ry*2)+2)))
            u,v=x+r*rx*cos(a),y+r*ry*sin(a)
            w=.24+.16*abs(sin(a*3))
            m.dome(u,v,z+.16,w,.39,leaf(mulch),5,2)
            m.dome(u+w*.13,v,z+.45,w*.8,.22,bloom if j%3 else "ffd889",5,2)


def build(m):
    cream=ashlar("dfcfb0")
    trim=lit_stone("f5e3bf")
    corner="baaa8f"
    frame=brass("9b7742")
    pane=warm("3c524f")
    # Recessed central wall between solid returns of limestone.
    m.box(-4.67,.06,-2.38,15.47,34.74,22.74,cream,top="99978d")
    for side in (-1,1):
        m.box(-13.31,13.03*side,-2.11,2.17,8.84,22.62,cream,top="b6ab97")
        m.box(-13.47,16.76*side,-1.22,2.11,1.38,22.23,trim)
        for a in range(3):
            m.box(-14.44,(9.32+a*.43)*side,2.69,.18,.18,16.33,trim)
        for j in range(3):
            m.box(-14.49,(11.2+j*1.16)*side,4.15,.19,.71,12.16,pane)
            for z in (6.92,10.67,14.42):
                m.box(-14.56,(11.2+j*1.16)*side,z,.19,.78,.48,frame)
        f=m.wall((-4.57+8.24*side,side*17.52),(-4.57-8.24*side,side*17.52))
        for i in range(6):
            u=1.61+2.58*i
            for t in range(4):
                f.panel(u,2.92+t*3.68,1.11,2.67,pane,.12)
            f.box(u-.93,1.98,.32,.69,15.71,trim)
        f.box(8.24,17.74,16.49,.44,.59,trim)
    arch=m.wall((-12.42,8.71),(-12.42,-8.71))
    m.box(-13.38,0,-1.77,2.58,17.73,4.23,cream,top=trim)
    m.box(-13.32,0,17.81,2.65,17.73,3.49,cream,top=trim)
    for j in range(4):
        y=-8.31+5.54*j
        m.box(-13.51,y,2.46,2.42,1.04,15.69,trim)
        m.box(-14.73,y,3.61,.16,.54,14.49,cream)
        if m.detail:
            for dy in (-.32,.32):
                m.box(-14.84,y+dy,3.23,.18,.07,14.43,corner)
    for j in range(3):
        s=8.71+(j-1)*5.54
        arch.panel(s,2.52,4.91,15.33,pane,.13)
        for t in range(7):
            u=s+(t-3)*.693
            arch.box(u,2.52,.087,.23,15.29,frame,.19)
        for i in range(8):
            arch.box(s,3.87+i*1.84,4.74,.18,.084,frame,.24)
        arch.box(s,6.77,4.66,.53,1.18,frame,.39)
        for sign in (-1,1):
            arch.box(s+sign,2.58,1.89,.19,3.92,frame,.27)
            arch.panel(s+sign,2.98,1.46,3.06,pane,.39)
    for z,h,d in [(17.74,.41,.19),(20.49,.22,.36),(20.97,.24,.56)]:
        m.box(-14.68,0,z,d,17.63,h,trim)
    # Rear wing and screened service roof.
    rear=[(2.88,-10.51),(14.21,-9.4),(14.21,5.34),(9.32,5.34),(9.32,9.8),(2.88,9.8)]
    m.prism(rear,-3,15.23,cream,cap="a8a59c")
    fenestration(m,rear,.73,15.23,4,3.43,pane,trim,sides=(0,1,2,3,4),width=.45)
    back=m.wall((3.07,-17.35),(3.07,17.35))
    for j in (1,4,30,33):
        for i in range(4):
            back.panel(j+1,.5+i*4.15,1.26,2.96,pane)
    for f in m.walls(rectangle(-5.65,0,17.97,34.92)):
        f.box(f.length/2,20.35,f.length+.47,.4,.5,trim)
    mechanical(m,-.82,-.17,20.36,4.92,14.78,1.42,"cabda5","ddd3bd")
    # Wide west-facing stairs.
    m.box(-15.66,0,-1.72,3.05,18.27,4.17,cream,top=trim)
    for j in range(16):
        m.box(-17.33-.39*j,0,-1.72,.47,18.4+.14*j,4.06-.189*j,cream,top="e4dac8")
    for i in (-1,1):
        m.box(-19.42,10.15*i,-1.61,5.99,1.34,4.14,cream,top=trim)
        m.box(-22.69,10.15*i,-1.61,1.61,1.65,4.78,trim)
        m.wire((-17.12,i*5.38,3.36),(-23.39,i*5.38,.41),.084,frame)
        for j in range(5):
            m.box(-17.31-1.48*j,i*5.38,2.22-.71*j,.09,.09,1.06,frame)
    for y in (-5.54,0,5.54):
        m.light(-15.42,y,5.64,6.14,"ffcf8e",True)
    if m.detail:
        with m.drape():
            for i in (-1,1):
                flowerbed(m,-16.53,i*14.99,.17,1.51,3.14,"dfa754",i)
