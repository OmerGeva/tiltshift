"""Domino Park from the bridge approach to Grand Street.
A fixed river walk with a taller, open-sided industrial walk behind it.
"""
from math import pi
from art import (glass, metal, lit, pavers, water, leaf, turf,
                 standing_seam, spray)

SITE = [(-11.48,-184.8),(18.82,-185.51),(18.29,124.5),
        (41.33,194.8),(-10.73,198.15)]
PLACE = dict(name="Domino Park", group="park", order=11, angle=-18.85,
             at=[-73.96800502,40.71475711], anchor=[5,3,6], area=SITE,
             view=[3,0,10,16.67,53,91], detail=96, clear=[SITE])
AQUA = metal("51b5b8")
RIM = metal("8ed8ce")
POST = metal("66504a")
MILL = metal("854b38")
TIMBER = "bc865a"
DECK = pavers("d1c3ae")
IRON = metal("424b4f")
STEEL = metal("829695")
LAWN = turf("8dbb5f")


def gantry(m,x,y):
    # Trestle, cross bracing and corrugated operator house.
    for a in (-1,1):
        for b in (-1,1):
            m.beam((x+3.8*a,y+2.12*b,.44),(x+2.8*a,y+2.1*b,8.72),.39,AQUA,4)
        m.beam((x-3.8,y+a*2,.44),(x+2.8,y+a*2,8.72),.22,AQUA,4)
        m.beam((x+3.8,y+a*2,.44),(x-2.8,y+a*2,8.72),.22,RIM,4)
    m.box(x,y,7.89,10.36,5.62,.89,AQUA)
    m.box(x+.66,y,8.78,7.59,4.95,3.45,standing_seam("60b5b8"),top=RIM)
    for s in (-1,1):
        m.box(x-2.27,y+s*2.53,10.46,1.46,.15,1.35,glass("2b5560"))
    m.box(x-1.87,y,12.22,5.62,4.22,1.9,AQUA,top=RIM)
    # Square box truss in section, leaning above the boardwalk.
    def tip(t,a,b):
        return (x-3.74-9.26*t+.69*a,y+.84*b,13.51+10.24*t+.64*a)
    for a in (-1,1):
        for b in (-1,1):
            m.beam(tip(0,a,b),tip(1,a,b),.132,RIM,4)
        m.beam((x+4.83,y+a*2.53,8.76),(x+3.25,y+a*2.53,14.53),.16,AQUA,4)
        m.beam((x+3.25,y+a*2.53,14.53),tip(.85,1,a),.053,STEEL,4)
        if m.detail:
            m.beam((x+4.83,y+a*2.53,8.76),tip(.32,-1,a),.14,RIM,4)
            for i in range(8):
                j = 1 if i%2==0 else -1
                m.beam(tip(i/8,j,a),tip((i+1)/8,-j,a),.088,AQUA,4)
                m.beam(tip(i/8,a,j),tip((i+1)/8,a,-j),.08,AQUA,4)
    m.light(x-2.8,y,10.44,8.67,"ffd29d")


def walk(m):
    # Keep the historic hut west of River Street clear. The gallery and
    # steel frame stand just west of it.
    for i in range(21):
        y=40.1+6.7*i
        m.box(4.61,y,.29,.46,.44,11.47,POST)
        m.box(4.61,y,10.99,1.21,.58,.59,MILL)
        if i%2==0:
            m.light(4.57,y,7.63,6.56,"ffb063",True)
    m.box(4.61,107.17,8.63,.47,134.36,.78,POST)
    m.box(4.61,107.17,11.5,.42,134.7,.4,POST)
    m.box(2.66,107.2,4.58,3.58,134.4,.71,AQUA,top=DECK)
    for x in (1.02,4.24):
        m.beam((x,40,6.41),(x,174.4,6.41),.082,TIMBER,5)
        for i in range(21):
            if m.detail or i%2==0:
                m.box(x,40.1+6.7*i,5.29,.14,.13,1.14,STEEL)
    for s,y in ((-1,40),(1,174.4)):
        for i in range(10):
            z=4.8-.461*i
            m.box(2.66,y+s*(i+.5)*1.2,.27,3.55,1.2,z,AQUA,top=DECK,bottom=False)
    for y in (151,168.9):
        gantry(m,16.34,y)
    for j in range(4):
        x,y=9.28+4.54*(j%2),85+j//2*6.41
        m.column(x,y,.21,2.13,8.36,MILL,12,cap="6d5146")
        for z in (2.2,5.11,8.33):
            m.column(x,y,z,2.21,.19,POST,12,cap=False)
        m.column(x,y,8.57,.42,.66,AQUA,9)
    if m.detail:
        # Small industrial play structures, no replica art or lettering.
        m.box(10.27,67.4,.39,5.6,4.81,5.12,standing_seam("ae8965"))
        m.box(11.2,76.45,.4,3.66,3.84,4.4,AQUA)
        m.box(11.2,71.61,3.76,2.9,4.32,.49,TIMBER)
        m.rail([(10.36,68.2,4.6),(7.42,70.46,1.12),(7.42,73,.8)],.54,STEEL,8)
        for x in (7,14):
            for i in (0,1):
                m.box(x,86.28+i*4.44,.62,.93,2.82,.38,leaf("89a659"))


def waterfront(m):
    m.prism(SITE,-1,.21,"979588",DECK)
    # The promenade cantilevers over the bulkhead. Long flat faces get
    # subdivided by the terrain sampler. Split the rails at the piles too.
    m.box(-8.3,6.65,-.61,7.57,382.6,.95,STEEL,top=pavers("d5cfc4"),bottom=False)
    for i in range(39):
        y=-183.35+9.95*i
        if m.detail:
            m.column(-11.67,y,-4.37,.46,3.82,POST,8)
        if i<38:
            m.beam((-11.85,y,1.44),(-11.85,y+9.95,1.44),.103,STEEL,4)
        m.column(-11.85,y,.32,.096,1.12,IRON,6)
        if i%2==0:
            m.column(-4.85,y,.31,.09,3.92,IRON,6)
            m.column(-4.85,y,4.17,.36,.17,lit("ffdda0"),9,cap=STEEL)
            m.light(-4.85,y,4.12,7,"ffc981",True)
        if m.detail and i%3 and abs(y+16)>15:
            m.box(-4.23,y,.3,1,4.15,.44,TIMBER)
    # Fountain, broad steps and the tree courts opposite the old factory.
    m.box(.18,-14.93,.23,6.36,20.89,.19,STEEL,top=water("87b9bd"))
    for j in range(5):
        m.box(7.09+1.84*j,-15,.24,1.83,29,.28+.263*j,"beb3a1",top="ece1cf")
    if m.detail:
        for i in range(7):
            for j in range(2):
                m.column(-1.53+3.13*j,-23.4+2.8*i,.42,.16,.77+(i*13+j*.3)%1.6,
                         spray("bbe9f4"),6,.09)
        for i in (-21,-15,-9):
            m.light(-1.34,i,1.03,4.73,"b7e7ff")
    # The elevated walk links the freshwater court with the northern lawn.
    for y,d in ((-42,19),(11.53,19),(-87,22),(-118,35),(48,10),(111,31)):
        m.box(6.09,y,.23,20.4,d,.14,"7e9a52",top=LAWN,bottom=False)
        for s in (-1,1):
            for i in range(3):
                h=5.7+(abs(int(y))+i*19+s*31)%7*.58
                m.tree(6.14+7.84*s,y+(i-1)*d*.333,.33,h,"elm" if i else "oak")
        if -50<y<40:
            for j in range(3):
                m.tree(5.76+.63*(j%2),y+6*(j-1),.28,6.45+.93*j,"honeylocust")
    for j in range(2):
        m.box(11.68+j*6.47,132+j*46,.23,13,8.72,.36,MILL,top=LAWN)
        for i in (-1,0,1):
            m.tree(11.68+j*6.47+i*4.7,131+j*46,.59,5.8+1.2*i,"oak")
    m.box(6.04,-156.54,.24,18.3,32,.18,TIMBER,top=pavers("d9bc93"))
    for s in (-1,1):
        m.column(6.04+s*5.18,-156.54,.42,.11,2.79,AQUA,8)
        m.box(6.04,-156.54+s*8,.43,8.1,.17,.04,"fffcf5")
        m.box(6.04+s*4,-156.54,.43,.17,16,.04,"fffcf5")
    m.box(6.04,-156.54,2.64,10.3,.11,.16,"fcf6e8")
    for i in range(4):
        m.box(6.12,-156.54,1.83+i*.18,10.2,.074,.041,IRON)
    for i in (-1,1):
        m.box(6.64+i*2.64,-180.09,.25,4.24,6.59,.17,TIMBER,top=LAWN)
    for y in (-92,-120,-60):
        m.tree(8.44,y,.37,6.31,"honeylocust")


def build(m):
    with m.drape():
        waterfront(m)
        walk(m)
