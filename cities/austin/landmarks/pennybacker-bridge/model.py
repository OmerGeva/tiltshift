"""Pennybacker Bridge · Austin, Texas."""
from art import ashlar, lit_stone, metal
from bridges import Deck, girder

PLACE = {'name': 'Pennybacker Bridge',
 'at': [-97.79720446, 30.34947638],
 'angle': -28.98,
 'group': 'bridge',
 'order': 8,
 'view': [0.7, 19, 20, 17.061, 65, 90.98],
 'detail': 195,
 'anchor': [1, 49, 52],
 'clear': [[1, 0, 29, 369]],
 'roadCut': [[4, 3, 37.5, 359]],
 'overpassCut': [[4, 4, 40, 358]],
 'replaceWays': [64103632, 63925493, 647947826, 63925496]}


def build(m):
    earth=ashlar("c9b498")
    cream=lit_stone("e8d7bd")
    rust=metal("944633")
    edge=metal("b55e3c")
    cable=metal("5b4037")
    dark="654333"
    def level(y):
        return 18.85+.0294*y
    deck=Deck(m,level)
    deck.slab(.51,-179.7,179.7,26.29,0,1.22,"aba59a","69757b")
    deck.slab(.73,-179.7,179.7,.85,.99,1,earth)
    for s in (-1,1):
        x=.74+6*s
        deck.highway(x,-179.7,179.7,8.04,2)
        deck.slab(.84+10.18*s,-179.7,179.7,.47,.87,.9,cream)
        deck.slab(.84+11.53*s,-179.7,179.7,2.25,.16,.3,"beb5ab")
        deck.slab(.84+12.83*s,-179.7,179.7,.18,1.25,.19,edge)
        deck.slab(.84+12.44*s,-179.7,179.7,.53,-1.08,1.79,rust)
        if m.detail:
            for y in range(-179,180,4):
                m.box(.84+12.83*s,y,level(y)+.12,.15,.18,1.2,cable)
    # Concrete approach bents land on the banks. No piers in the navigation channel.
    for y in [-179,-134,-88,-43.15,140.3,178]:
        h=level(y)-2.6
        for x in (-7.6,9.2):
            m.box(x,y,-3,2.76,3.81,h+3,earth,bottom=False)
        m.box(.81,y,h-.54,25.64,4.28,1.87,cream)
        if y in (-43.15,140.3):
            for x in (-11.36,13.1):
                m.box(x,y,-3.6,5.21,7.53,10.01,earth,bottom=False)
    # Twin curved steel boxes, with no diagonal work above traffic.
    def arch(t):
        return 50.28+.026*(t-49.2)-.00538*(t-49.2)**2
    def point(x,y):
        return x,y,arch(y)
    for x in (-11.44,13.12):
        n=42 if m.detail else 22
        for j in range(n):
            a,b=-42.24+j*182.88/n,-42.24+(j+1)*182.88/n
            girder(m,point(x,a),point(x,b),1.44,3.21,rust,edge)
            if m.detail:
                m.wire((x,a,arch(a)+1.58),(x,b,arch(b)+1.58),.116,edge)
    for j in range(-4,5):
        y=49.2+j*15.1
        girder(m,point(-11.44,y),point(13.12,y),1.26,2.01,rust,edge)
        m.box(.84,y,level(y)-2.91,26.7,1.31,1.86,rust)
        for x in (-11.44,13.12):
            for dx in (-.33,.33):
                m.wire((x+dx,y,level(y)-1.53),(x+dx,y,arch(y)-1),.11,cable)
                if m.detail:
                    m.column(x+dx,y,level(y)+.27,.175,1.57,edge,5)
            if m.detail and j<4:
                m.wire((x,y,level(y)-2.91),(1.68-x,y+15.1,level(y+15.1)-2.91),.18,dark)
            if j%2==0:
                m.light(x,y,level(y)+1.75,8,"ffad63")
    for y in [-159,-117,-75,-33,9,51,93,135,170]:
        m.light(.73,y,level(y)+1,9.61,"ffd99a",True)
