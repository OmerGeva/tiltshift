"""Texas Governor’s Mansion · Austin, Texas."""
from art import lit_stone, metal, pavers, rectangle, standing_seam, turf, warm, window
from details import hip, sash, shrub

PLACE = {'name': 'Texas Governor’s Mansion',
 'at': [-97.7431987, 30.2727991],
 'angle': -18.58,
 'group': 'building',
 'order': 17,
 'view': [5, 0, 5.4, 19.32, 58, -54.42],
 'detail': 67,
 'replace': [[4.37, 0.61, 3, 3]],
 'anchor': [10, 0, 13.5],
 'clear': [[10, 0, 32, 19]]}


def corners(x,y,w,d,k):
    """Bevel the four corners of a rectangular floor plate."""
    a,b=w/2,d/2
    return [(x+u,y+v) for u,v in [(-a+k,-b),(a-k,-b),(a,-b+k),(a,b-k),
                                   (a-k,b),(-a+k,b),(-a,b-k),(-a,-b+k)]]


def build(m):
    painted=lit_stone("f4ead9")
    trim="fff4de"
    warm="ddd3bf"
    sash=window("374c51")
    shutter=metal("2a463c")
    roof=standing_seam("7f827b")
    with m.drape():
        m.cap(corners(6,0,65,36.9,6.1),.093,turf("8fb872"))
        m.cap(rectangle(30.9,0,17.16,3.71),.178,pavers("d7d2bc"))
        for s in (-1,1):
            m.cap(rectangle(8,s*11.53,46.2,1.97),.17,pavers("d6cbb8"))
            m.cap(rectangle(27.8,s*6.03,1.89,12.07),.18,pavers("d6cbb8"))
            for i in range(7):
                if m.detail:
                    shrub(m,23.17,s*(3.67+i*.93),.14,.84,"4c7144",6)
            m.tree(32,s*12.68,.15,7.81,"oak")
    # East portico and a lower west wing with an enclosed passage.
    for x,y,w,d,h,r in [(7.92,0,22.14,18.62,10.69,1.72),(-10.62,3.41,14.91,11.57,9.17,1.81),
                        (-20.94,2.44,5.8,5.7,4.18,1.3)]:
        m.box(x,y,-2.8,w,d,h+2.8,painted,bottom=False,top=False)
        m.box(x,y,h-.61,w+.84,d+.84,.61,trim,bottom=False,top=False)
        hip(m,x,y,h,w+1.21,d+1.21,r,roof)
        for j,wall in enumerate(m.walls(rectangle(x,y,w,d))):
            n=5 if j%2 and x>0 else max(2,round(wall.length/4.19))
            if j%2 and ((x<0 and j==1) or (x>0 and j==3)):
                continue
            levels=[1.42,5.86] if h>6 else [.65]
            for z in levels:
                for k in range(n):
                    u=(k+.5)*wall.length/n
                    high=3.07 if x>0 else 2.28
                    if j==1 and k==2 and x>0:
                        wall.arch(u,z-.36,2.06,3.78,shutter,.14)
                        wall.panel(u,z-.36,1.5,2.89,sash,.21)
                        for dx in (-1.14,1.14):
                            wall.box(u+dx,z-.36,.24,.32,3.1,trim,.19)
                        continue
                    wall.panel(u,z,1.29,high,sash,.085)
                    for dx in (-.97,.97):
                        wall.panel(u+dx,z,.52,high,shutter,.093)
                    if m.detail:
                        wall.panel(u,z,.081,high,trim,.13)
                        for i in range(1,4):
                            wall.panel(u,z+high*i/4,1.28,.087,trim,.14)
                        wall.box(u,z-.11,1.54,.26,.16,trim,.1)
    for x in (-1.68,15.24):
        for y in (-5.83,5.83):
            m.box(x,y,10.36,1.34,1.87,3.45,painted,bottom=False)
            m.box(x,y,13.81,1.65,2.22,.39,warm,bottom=False,top="746e63")
    m.box(21.64,0,-2.5,5.48,19.2,3.47,warm,bottom=False)
    m.box(21.64,0,.97,5.69,19.55,.28,trim,bottom=False)
    m.box(21.64,0,9.98,5.72,19.64,.82,painted,top=roof)
    for j in range(6):
        y=3.54*(j-2.5)
        m.column(23.49,y,1.25,.39,8.73,painted,10,.33)
        m.column(23.49,y,1.25,.54,.33,trim,10)
        m.box(23.49,y,9.61,1.11,1.21,.37,trim,bottom=False)
        if m.detail:
            for d in (-.36,.36):
                m.beam((23.09,y+d,9.49),(23.88,y+d,9.49),.246,trim,9)
    m.box(20.89,0,5.08,3.81,17.75,.32,trim,top=warm)
    for z,x in [(5.4,22.62),(1.25,23.48)]:
        for i in range(5):
            if i==2 and z<2:
                continue
            y=(i-2)*3.54
            m.box(x,y,z+.9,.19,3.54,.14,trim)
            if m.detail:
                for j in range(10):
                    m.box(x,y+(j-4.5)*.34,z,.081,.081,.92,trim,top=False,bottom=False)
    for i in range(6):
        m.box(26.22-i*.37,0,-1.2,.41,4.46,1.49+i*.189,warm,bottom=False)
    for y in (-7.1,0,7.1):
        m.light(20.68,y,4.62,5.37,"ffd893",True)
