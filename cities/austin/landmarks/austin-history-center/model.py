"""Austin History Center · Austin, Texas."""
from math import e
from art import ashlar, glass, lit_stone, rectangle, warm
from details import archway, doric, roundel, sash, shrub
from architecture import mechanical

PLACE = {'name': 'Austin History Center',
 'at': [-97.74588352, 30.27172217],
 'angle': -17.8,
 'group': 'attraction',
 'order': 65,
 'view': [0.35, 1.86, 4.61, 19.496, 42, -135.2],
 'detail': 67,
 'replace': [[0.05, 0.15, 3, 3]],
 'anchor': [0.93, 2, 12],
 'clear': [[0.6, 16.6, 19.48, 13.11]]}


def fascia(m,plan,z,h,tint,out=.10):
    for face in m.walls(plan):
        face.panel(face.length/2,z,face.length,h,tint,out)


def build(m):
    cream=ashlar("e1d3b9")
    pale=lit_stone("efe2c8")
    edge="fcf1d3"
    iron="656758"
    pane=warm("3b5566")
    gravel="a4a099"
    # Basement follows the slope below a level limestone belt.
    m.box(.02,.11,-3,58.96,20.41,4.7,cream,top=pale)
    for side in (-1,1):
        for x,w,d,h in [(side*15.16,15.3,19.44,8.35),(side*26.01,6.97,20.72,8.76)]:
            m.box(x,0,1.7,w,d,h-1.7,cream,top=gravel)
            for f in m.walls(rectangle(x,0,w,d)):
                for z,depth,high in [(1.68,.47,.27),(h-.88,.28,.18),(h-.39,.61,.29),(h,.39,.39)]:
                    f.box(f.length/2,z,f.length+depth,depth,high,pale)
            f=m.wall((x+w/2,d/2),(x-w/2,d/2))
            if w>10:
                for j in range(3):
                    s=2.49+5.16*j
                    sash(f,s,2.34,2.56,4.84,pane,edge)
                    f.panel(s,.21,1.89,.86,pane,.73)
                    if m.detail:
                        for u in (-.67,.67):
                            f.panel(s+u,2.53,.062,4.38,iron,.159)
                        for z in (3,4.1,5.29,6.5):
                            f.panel(s,z,2.49,.065,iron,.157)
            else:
                sash(f,w/2,2.26,2.3,4.72,pane,pale)
                if m.detail:
                    for k in (-1,1):
                        f.box(w/2+k*2.42,1.84,.82,.47,6.07,pale)
        e=m.wall((side*29.52,-10.35*side),(side*29.52,10.35*side))
        for i in range(5):
            sash(e,2.13+4.11*i,2.26,1.83,4.65,pane,pale)
    m.box(0,-1.42,1.61,15.59,17.66,8.26,cream,top=gravel)
    m.box(0,9,1.63,15.59,3.13,.33,pale)
    m.box(0,8.97,8.44,15.59,3.22,1.43,cream,top=gravel)
    behind=m.wall((7.78,7.42),(-7.78,7.42))
    face=m.wall((7.78,10.59),(-7.78,10.59))
    for sign in (-1,1):
        m.box(6.73*sign,8.96,1.93,2.25,3.25,6.52,cream)
        sash(face,7.78-6.71*sign,3.63,.95,2.48,pane,edge,arched=False)
    for i in range(4):
        s=2.26+3.68*i
        roundel(face,s,8.68,.45,"bda37c",edge,.14,.1)
        if i in (1,2):
            x=7.78-s
            doric(m,x,10.18,1.93,4.39,.41,pale,edge)
            m.box(x,10.18,6.13,1.04,1.12,.35,edge)
        if i==3:
            break
        u=s+1.84
        archway(face,u,6.38,1.51,.61,1.18,cream,edge,0,12)
        behind.arch(u,1.92,2.92,5.64,pane,.095)
        behind.panel(u,1.94,2.51,3.21,"82614b",.14)
        for sign in (-1,1):
            behind.panel(u+sign*.56,2.34,.94,2.49,glass("51717d"),.19)
        m.light(7.78-u,9.58,5.81,4.87,"ffd793",True)
    for z,h in [(9.07,.18),(9.38,.32),(9.85,.38)]:
        fascia(m,rectangle(0,.17,15.75,20.91),z,h,pale,.13)
    mechanical(m,.59,-4.21,9.87,8.66,7.85,1.28,"bdbab0")
    m.box(.01,-10.19,1.58,46.71,.29,6.8,cream)
    rear=m.wall((-23.37,-10.36),(23.37,-10.36))
    rear.row(13,2.52,4.03,1.79,pane)
    rear.box(23.37,7.94,46.91,.37,.42,pale)
    # Three gently flaring flights and their paired stone rails.
    for j in range(3):
        y=10.61+3.47*j
        rise=1.96-j*.89
        width=11.46+j*.68
        for k in range(5):
            m.box(0,y+.38*k+.23,-1.92,width,.46,rise+1.77-k*.178,cream,top="e4dcd1")
        m.box(0,y+2.65,-1.92,width,1.67,rise+1.056,cream,top=pale)
        for side in (-1,1):
            x=width*.5*side
            m.box(x,y+1.34,-1.83,.49,3.41,rise+2.08,cream)
            for dy,dz in [(0,0),(2,-.8)]:
                m.box(x,y+dy,-1.85,.71,.69,rise+2.67+dz,cream,top=pale)
            m.wire((x,y,rise+.78),(x,y+2,rise+.04),.15,pale)
    if m.detail:
        with m.drape():
            for side in (-1,1):
                for j in range(14):
                    shrub(m,side*(9.19+1.41*j),11.77,.19,.79,"758d4d")
                for j in range(2):
                    m.tree(side*9.31,15.47+4.86*j,.18,4.22,"blossom")
