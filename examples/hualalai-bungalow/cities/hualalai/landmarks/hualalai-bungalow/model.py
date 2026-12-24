"""A two-storey bungalow at Four Seasons Resort Hualālai on Hawaiʻi Island."""
from art import ashlar, glass, leaf, metal, rectangle, shingle, warm


PLACE = dict(name="Four Seasons Resort Hualālai · Guest Bungalow",
             at=[-155.992858871, 19.82782192], angle=-22.786, group="attraction",
             view=[0, 0, 3.44, 20.48, 69, -173], detail=78,
             replace=[[-9.63,-6.23,9.63,6.69], [-2.31,-8.12,2.31,-6.21]],
             lot=dict(ground=[-12.76,-10.38,12.89,10.09], surface="lawn"))

WALL = ashlar("d6bc95")
CORAL = ashlar("e8d5b0")
LAVA = ashlar("554d47")
TEAK = "6c4531"
BEAM = "4b352a"
DECK = "b38a64"
IRON = metal("524436")
CEDAR = shingle("916c52")
RIDGE = "684a38"
SHADOW = glass("415153")
PALM = leaf("618046")


def hip(m, x, y, w, d, z, rise, ridge, material=CEDAR):
    eaves = rectangle(x,y,w,d)
    peak = rectangle(x,y,ridge,.17)
    m.prism(eaves,z,z+rise,material,cap=RIDGE,roof=peak)
    m.box(x,y,z-.16,w,d,.16,BEAM,top=False)
    if m.detail:
        for a,b in zip(eaves,peak):
            m.beam((*a,z+.023),(*b,z+rise+.023),.073,RIDGE,4)
        m.box(x,y,z+rise-.02,ridge+.12,.23,.11,RIDGE,bottom=False)


def rails(m, x, y, w, z):
    m.box(x,y,z+.94,w,.12,.11,TEAK)
    m.box(x,y,z+.11,w,.086,.067,IRON,bottom=False)
    n = round(w/.285) if m.detail else 5
    for i in range(n):
        m.box(x+w*((i+.5)/n-.5),y,z,.058,.058,.97,IRON,bottom=False,top=False)


def lanais(m):
    # Sliding screens and the deeper shade of the two covered terraces.
    for k in range(2):
        z=.23+2.63*k
        m.box(0,5.58,z-.21,19.28,2.22,.215,BEAM,top=DECK,bottom=k==1)
        for i in range(4):
            x=(i-1.5)*4.78
            f=m.wall((x+2.39,4.54),(x-2.39,4.54))
            f.panel(2.39,z,4.48,2.29,TEAK,.05)
            for j in (-1,0,1):
                color=warm("8b6c50") if (i,k,j) in ((0,0,0),(0,0,1),(2,1,-1),(2,1,0)) else SHADOW
                f.panel(2.39+j*1.076,z+.061,.974,2.11,color,.126)
                if m.detail:
                    f.panel(2.39+j*1.076,z+1.78,1.02,.062,BEAM,.17)
            if k:
                rails(m,x,6.53,4.61,z)
            if m.detail:
                for t in (-1,1):
                    f.panel(2.39+t*1.92,z+.14,.48,2,BEAM,.155)
                    for j in range(7):
                        f.panel(2.39+t*1.92,z+.24+j*.26,.46,.065,DECK,.191)
                    # Low outdoor seating, tucked inside the rail.
                    m.box(x+t*1.33,5.44,z,.74,.77,.32,TEAK)
                    m.box(x+t*1.33,5.44,z+.31,.71,.77,.14,"e5d5bd",bottom=False)
                    m.box(x+t*1.33,5.13,z+.39,.71,.14,.42,"d3c3a8",bottom=False)
                m.column(x,5.55,z,.31,.41,BEAM,8,cap=DECK)
        for i in range(5):
            x=(i-2)*4.78
            m.box(x,6.59,z-.09,.176,.2,2.57,CORAL,top=False)
            m.box(x,5.59,z-.12,.19,2.21,2.31 if i in (0,2,4) else 1.32,WALL)
    for x in (-7.08,2.38):
        m.light(x,6.06,1.84,3.41,"ffcf98")
    for x in (-9.53,0,9.53):
        m.light(x,6.88,1.71,2.84,"ffbe7e",True)
        if m.detail:
            m.box(x,6.77,1.5,.17,.18,.39,warm("f4c68f"))
            m.box(x,6.77,1.86,.26,.23,.09,BEAM)


def stair(m):
    m.box(0,-6.98,2.74,4.56,2.28,.23,BEAM,top=DECK)
    m.box(0,-6.81,-.35,.3,2.53,3.19,WALL)
    for t in (-1,1):
        x=t*2.14
        m.box(x,-7.96,.04,.28,.28,5.3,CORAL,top=False)
        m.box(x,-6.34,.1,.27,3.33,2.61,LAVA,top=WALL)
        m.box(x,-6.39,2.86,.17,3.34,.95,WALL,top=BEAM)
    rails(m,0,-8.04,4.18,2.97)
    if m.detail:
        # A concealed first flight leads up to the return stair at the entry.
        m.box(0,-6.27,1.41,3.97,.53,.21,TEAK,top=DECK)
        for j in range(7):
            m.box(-1.08,-7.81+j*.24,.15,1.75,.25,.22+j*.174,TEAK,top=DECK,bottom=False)
            m.box(1.08,-6.35-j*.24,1.54,1.75,.25,.22+j*.181,TEAK,top=DECK,bottom=False)
    m.light(0,-8.35,1.84,3.71,"ffbe84",True)


def build(m):
    m.box(0,-.82,-.42,19.23,10.83,.66,LAVA,bottom=False)
    m.box(0,-.82,.2,19.1,10.72,5.13,WALL,top=False,bottom=False)
    for j,f in enumerate(m.walls(rectangle(0,-.82,19.1,10.72))):
        if j==2:
            continue
        f.panel(f.length/2,2.72,f.length,.22,TEAK,.056)
        for k in range(2):
            z=.24+2.63*k
            for i in range(4):
                s=(i+.5)*f.length/4
                if not j and i in (1,2):
                    f.panel(s,z,1.37,2.18,BEAM,.1)
                    f.panel(s,z+.11,1.08,1.95,TEAK,.183)
                else:
                    f.panel(s,z+.66,1.34,1.52,TEAK,.096)
                    f.panel(s,z+.74,1.15,1.32,warm("a57950") if (j*3+i+5*k)%8==1 else SHADOW,.15)
                    if m.detail:
                        f.panel(s,z+.72,.068,1.35,BEAM,.19)
                        f.box(s,z+2.14,1.67,.55,.116,TEAK,.22)
    lanais(m)
    stair(m)
    # Broad, low hip with a short transverse projection over the rear stair.
    hip(m,0,0,21.46,15.13,5.36,2,5.51)
    hip(m,0,-6.53,6.04,5.43,5.29,1.28,1.34)
    hip(m,0,.02,7.9,3.44,6.98,.78,4.26,shingle("80624d"))
    for x in (-7.23,7.23):
        hip(m,x,5.36,6.61,5.48,5.34,1.31,1.01)
    if m.detail:
        for j in range(4):
            for x in (-10.03,10.03):
                m.dome(x,-4.84+2.35*j,.08,1.31,1.12+(j%2)*.28,PALM,7,3)
    for x,y,h in [(-11.48,-6.96,10.58),(11.66,7.68,11.74),(11.82,-7.48,12.49)]:
        m.tree(x,y,0,h,"palm")
