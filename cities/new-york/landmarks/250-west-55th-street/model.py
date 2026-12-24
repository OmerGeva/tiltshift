"""A silver-finned office slab above the garden on Eighth Avenue."""
from art import curtain, glass, leaf, metal, rectangle, warm, washed

PLACE = dict(name="250 West 55th Street", at=[-73.9835313, 40.76488856],
             angle=-29, group="tower", detail=85, view=[8,-4,92,17.25,59,148],
             anchor=[10,0,185], replace=[[2,1.7,9,9]])

BASE = [(-31,-30.6),(29.5,-30.6),(29.5,8.15),(41.1,8.15),(41.1,30.3),(-31,29.7)]
SHAFT = rectangle(9.9,-.15,39.2,43.1)
ALLOY = metal("b7c7cd")
FRAME = metal("425765")


def garden(m):
    for x,y,w,d in [(-26,0,4,51),(6,26,60,2.4),(6,-26,40,2)]:
        m.box(x,y,16.7,w,d,.48,"89918a",bottom=False)
        m.box(x,y,17.18,w-.45,d-.45,.42,leaf("618447"),bottom=False)
    for i in range(18):
        x,y = (-26,4.8*i-22) if i < 10 else (-16+6*(i-10),26)
        h = 2.1 + i*7%5*.21
        m.column(x,y,17.6,.14,2,"655644",5,cap=False)
        if m.detail:
            m.ellipsoid(x,y,19+h*.6,1.6,1.45,h,leaf(("688b43","7f9b50","507748")[i%3]),7,4)
        else:
            m.column(x,y,18.8,1.5,h*1.4,leaf("688b43"),5,upper=.55)


def podium(m):
    m.prism(BASE,-.4,16.7,glass("476272"),"b2b7b4")
    # Low service wing fills the lower part of the eastern step.
    m.box(35.3,4.075,-.4,11.6,8.15,7.9,metal("78858a"),top="9aa4a4")
    for side,wall in enumerate(m.walls(BASE)):
        L = wall.length
        wall.panel(L/2,6.5,L,9.6,glass("536b7a"),.08)
        wall.box(L/2,16.1,L,.34,.65,ALLOY)
        wall.box(L/2,6.15,L,.65,.35,FRAME,.2)
        n = round(L/2.2)
        for j in range(n):
            s = L*(j+.5)/n
            if (j+side*3)%7 in (1,2) and side != 2:
                wall.panel(s,.4,L/n-.2,5.4,warm("627d88"),.09)
            if m.detail:
                wall.box(j*L/n,0,.13,.32,16.1,ALLOY,.15)
        if m.detail:
            wall.panel(L/2,2.9,L,.16,FRAME,.16)
            wall.panel(L/2,12.2,L,.1,FRAME,.16)
    lobby = m.walls(BASE)[4]
    s = 31
    lobby.panel(s,.15,12,12.9,warm("97b8bf"),.24)
    for dx in (-6.4,6.4):
        lobby.box(s+dx,0,1.15,1.2,13.6,washed("ece9dd"),.6)
    lobby.box(s,13,14,1.2,.6,washed("ece9dd"),.6)
    for dx in range(-5,6,2):
        lobby.box(s+dx,.1,.13,.22,12.9,FRAME,.44)
    lobby.box(s,4.4,11.7,3.6,.22,ALLOY,1.8)
    lobby.box(s,4.28,11.5,.15,.12,warm("ffebc0"),3.48)
    garden(m)


def build(m):
    podium(m)
    m.prism(SHAFT,16.7,170.6,curtain("759ab6"),"879698")
    # A stepped plant room sits behind the continuous perimeter screen.
    plant = [(-9.4,-21.4),(29.2,-21.4),(29.2,4.4),(21.1,4.4),(18.5,7.3),(-9.4,7.3)]
    m.prism(plant,170.6,181.1,metal("647887"),"99a7a9")
    m.box(7.15,-9,181.1,8,7.7,3.1,metal("809099"),top="bdc7c7",bottom=False)
    for wall in m.walls(SHAFT):
        L = wall.length
        wall.box(L/2,170.6,L,.24,13.4,glass("82a4bb"),-.12)
        wall.box(L/2,184,L+.1,.32,.2,ALLOY,-.08)
        for i in range(1,39):
            z = 16.7+i*4.275
            wall.panel(L/2,z-.3,L,.3,FRAME,.055)
            if m.detail:
                wall.panel(L/2,z,L,.09,ALLOY,.06)
        bays = round(L/1.45)
        for j in range(bays):
            s = j*L/bays
            if m.detail:
                wall.box(s,16.7,.12,.27,167.55,metal("859cae"),.13)
                wall.panel(s+.11,16.7,.1,167.3,metal("536e83"),.08)
            else:
                wall.panel(s,16.7,.13,167.5,metal("859cae"),.09)
    if m.detail:
        for x in (-4,1,19,24):
            m.box(x,-8,181.1,3.4,10,1.3,FRAME,top=ALLOY,bottom=False)
            for y in (-11,-8,-5):
                m.column(x,y,182.4,1.2,.18,metal("485c64"),10)
