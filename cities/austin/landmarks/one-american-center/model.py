"""One American Center · Austin, Texas."""
from art import ashlar, curtain, glass, lit_stone, metal, rectangle, window
from architecture import arcade, facade, fins, mechanical, ribbon

PLACE = {'name': 'One American Center',
 'at': [-97.74321399, 30.26860927],
 'angle': -17.32,
 'group': 'building',
 'order': 92,
 'view': [-0.31, 1.12, 50.67, 17.87, 44, -24.68],
 'detail': 67,
 'replace': [[-0.31, -0.47, 3, 3]],
 'anchor': [-1, 22, 127.18]}


def corners(x,y,w,d,k):
    """Bevel the four corners of a rectangular floor plate."""
    a,b=w/2,d/2
    return [(x+u,y+v) for u,v in [(-a+k,-b),(a-k,-b),(a,-b+k),(a,b-k),
                                   (a-k,b),(-a+k,b),(-a,b-k),(-a,-b+k)]]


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


def build(m):
    rock=ashlar("d1b191")
    sand=lit_stone("e6cbae")
    brown="885a47"
    granite=ashlar("9b6250")
    trim=metal("826c5b")
    pane=curtain("534d50")
    warmglass=window("624d43")
    # Brown and red stone at the base. A lower glazed atrium faces Congress.
    base=corners(-.04,-.48,73.72,66.38,2.63)
    arcade(m,base,7.91,granite,warmglass,base=-3.21,bay=6.74,margin=.24)
    facade(m,base,7.91,16.97,glass("695f5b"),rock,bay=5.97,pier=1.4,floors=2,
           belt=1.29,rail=brown,crown=sand,cap="b79980")
    canopy(m,m.walls(base)[2],30.46,5.97,24.23,3.77,trim,"968978",posts=False)
    east=[(17.27,-31.25),(35.54,-31.25),(35.54,31.04),(17.27,31.04)]
    higher=[(17.27,-29.62),(21.17,-29.62),(21.17,30.43),(17.27,30.43)]
    m.prism(east,16.97,21.16,rock,"b18870")
    m.prism(east,21.16,29.67,glass("73828a"),"ad9382",higher)
    fins(m,east,higher,21.16,29.67,trim,.17,spacing=3.51)
    ribbon(m,east,higher,21.16,29.67,4,sand,.22)
    m.box(35.68,-1.13,16.97,.87,19.29,5.25,glass("665f5e"))
    for x,y,w,d,z,h in [(-9.02,-.17,53.12,67.63,16.97,39.98),
                        (-10.23,-3.72,42.19,60.45,39.98,43.58),
                        (-9.19,-4.37,37.61,44.83,43.58,51.24)]:
        plan=rectangle(x,y,w,d)
        facade(m,plan,z,h,pane,rock,bay=4.81,pier=1.16,floors=round((h-z)/3.83),
               belt=1.38,rail="c09b7f",crown=sand,cap="ba9d84")
        m.edge(plan,h-.94,.21,brown,4)
    # A succession of physically inset south faces, ending at a recessed plant screen.
    floors=[(-27.01,39.98,82.68,11),(-20.55,82.68,90.41,2),(-13.61,90.41,97.97,2),
            (-1.26,97.97,105.97,2),(11.83,105.97,113.81,2),(15.34,113.81,117.93,1)]
    for j,(south,z,top,n) in enumerate(floors):
        dx=.69 if j<3 else 1.24
        plan=corners(-.94,(south+33.19)/2,36.03-dx*j*.51,33.19-south,1.19)
        facade(m,plan,z,top,pane,rock,bay=4.16,pier=.86,floors=n,belt=1.41,
               rail="c7a785",crown=sand,cap="b99c81")
        for k,w in enumerate(m.walls(plan)):
            if k%2:
                w.panel(w.length/2,z,w.length,top-z,granite,.22)
                continue
            for s in (.41,w.length-.41):
                w.box(s,z,.83,.55,top-z,sand,.24)
            w.panel(w.length/2,top-.98,w.length,.32,brown,.23)
            if m.detail:
                for k in range(n):
                    low=z+k*(top-z)/n
                    w.panel(w.length/2,low+.38,w.length,.25,brown,.21)
        m.edge(plan,top,.19,sand,4)
    roof=rectangle(-.83,23.3,23.12,10.61)
    m.prism(roof,117.93,122.31,granite,"c2a289")
    m.edge(roof,122.33,.28,sand,4)
    mechanical(m,-1.37,24.22,122.31,12.1,6.46,3.71,brown,"cbb497")
    for x in (-11.2,10.6):
        m.light(x,18.38,122.58,8.1,"ffad7c",True)
    for y in (-19,0,19):
        m.light(30,y,23.13,12.36,"ffdda7")
