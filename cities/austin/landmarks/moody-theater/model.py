"""ACL Live at the Moody Theater and W Austin · Austin, Texas."""
from art import ashlar, brass, curtain, glass, lit_stone, metal, mirror, rectangle, window
from architecture import arcade, facade, mechanical

PLACE = {'name': 'ACL Live at the Moody Theater and W Austin',
 'at': [-97.74692327, 30.26561175],
 'angle': -17.73,
 'group': 'building',
 'order': 28,
 'view': [-7, 1, 60, 17.551, 54, -16.27],
 'detail': 67,
 'replace': [[-1.84, 1.68, 3, 3]],
 'anchor': [-12, 28, 145]}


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


def balconies(m,wall,s,z,top,width,n,deck,rail,deep=1.82):
    """A repeated stack of projected residential slab edges and glazed rails."""
    rise=(top-z)/n
    for j in range(n):
        low=z+j*rise
        if m.detail:
            wall.box(s,low,width,deep,.24,deck,deep/2-.02)
            wall.panel(s,low+.24,width-.14,1.08,rail,deep-.12)
            wall.panel(s,low+1.24,width,.13,deck,deep-.045)
        elif not j%2:
            wall.panel(s,low,width,.42,deck,deep-.17)


def build(m):
    buff=ashlar("bcb4a3")
    white=lit_stone("ebebe1")
    charcoal=metal("36424b")
    blue=mirror("54778c")
    rail=glass("466677")
    gold=brass("b7956a")
    # ACL Live, its projecting marquee and terrace stairs.
    theater=rectangle(-13.37,-13.16,57.6,53.15)
    arcade(m,theater,7.19,"585450",glass("443c3a"),bay=5.6,sides=[0,1,3])
    facade(m,theater,7.19,25.85,metal("636664"),"928575",bay=3.47,pier=1.28,
           floors=3,belt=.89,crown=white,cap="aba9a1")
    wall=m.walls(theater)[0]
    for j in range(8):
        wall.panel(4+j*7.08,9,4.14,12.33,window("554b4b"),.22)
    for z in (7.28,20.17,23.57):
        wall.box(28.8,z,57.4,1.4,.64,white,.65)
    canopy(m,wall,38,6.83,33,4.74,gold,metal("676d67"))
    for j in range(16):
        m.box(23.6,-37.11+j*.83,-1.41,14.4,.84,1.83+.421*j,buff,top="bdb7ae",bottom=False)
    office=rectangle(28.86,10.77,26.1,59.38)
    facade(m,office,-3,19.61,curtain("526977"),buff,bay=4.77,pier=.77,floors=5,belt=1.31,crown=white)
    mechanical(m,29.4,12.9,19.61,16.38,28.6,4.61,charcoal,vents=3)
    # A north-facing slab. Alternating shadow slots create the deep exterior rooms.
    slab=rectangle(-12.38,27.67,58.69,25.41)
    arcade(m,slab,7.15,buff,glass("334956"),bay=7.5,sides=[2,3])
    facade(m,slab,7.15,142.21,blue,metal("9cacb3"),bay=3.16,pier=.175,
           floors=35,belt=.42,rail=charcoal,crown=white,cap="b6b4ac")
    for j,w in enumerate(m.walls(slab)):
        if j%2:
            w.box(7.21,7.15,13.23,.67,134.96,"deded6",.26)
            w.box(19.81,7.15,3.64,.64,134.96,white,.32)
            if m.detail:
                for k in range(33):
                    w.panel(8.21,10.1+k*3.83,5.18,1.92,glass("485868"),.681)
        else:
            for u,wd in [(5.1,7.3),(21.41,8.19),(37.51,6.51),(53.77,7.32)]:
                w.panel(u,26.1,wd,115.94,glass("25394a"),.24)
                balconies(m,w,u,26.12,142,wd,30,white,rail,1.24)
                for s in (-1,1):
                    w.box(u+s*wd/2,25.91,.67,1.74,116.29,white,.74)
    mechanical(m,4.66,28.87,142.21,21.31,16.72,3.07,metal("9b9e97"),vents=3)
    for x in [-38,-24,-10,4]:
        m.light(x,-40.27,7.32,12.61,"ffae62")
        m.light(x,40.8,8.1,10.91,"cfebed")
