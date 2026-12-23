"""Ann W. Richards Congress Avenue Bridge · Austin, Texas."""
from art import ashlar, lit_stone, metal, rectangle
from bridges import Deck, girder

PLACE = {'name': 'Ann W. Richards Congress Avenue Bridge',
 'at': [-97.74529364, 30.26139945],
 'angle': -17.89,
 'group': 'bridge',
 'order': 3,
 'view': [0, 6, 9, 17.139, 67, -49.11],
 'detail': 151,
 'anchor': [0, 22, 15],
 'roadCut': [[0, 3, 26, 290]],
 'overpassCut': [[0, 5, 28, 288]],
 'clear': [[0, 2, 26, 313]],
 'replaceWays': [63943486, 654557542, 63943483]}


def build(m):
    stone = ashlar("cfbda7")
    band = lit_stone("ebd7b9")
    edge = metal("737c80")
    concrete = "c9bfb2"
    way = "727b84"
    # The superstructure was widened over the older open spandrels.
    def level(y):
        return 13.31-max(0,-145-y)*.115-max(0,y-145)*.06
    deck = Deck(m,level)
    for a,b in [(-178,-145),(-145,145),(145,176)]:
        deck.slab(.82,a,b,24.91,0,1.23,concrete,way)
        deck.line(.02,a,b,.22,"ecd382",.062)
        for s in (-1,1):
            deck.line(8.87*s,a,b,.16,"eee9d9",.065)
            deck.slab(s*10.36+.82,a,b,4.12,.22,.28,"c5bcb1","dad2c4")
            deck.slab(s*12.11+.82,a,b,.46,.65,.45,band)
            if m.detail:
                deck.slab(s*12.11+.82,a,b,.22,1.39,.18,edge)
                n=round((b-a)/2.57)
                for j in range(n):
                    y=a+j*(b-a)/n
                    m.box(s*12.11+.82,y,level(y)+.59,.19,.19,.67,edge)
                for j in range(round((b-a)/8)):
                    y=a+j*8
                    deck.line(4.23*s,y,y+2.94,.18,"edeade",.058)
        if m.detail and a==-145:
            for j in range(16):
                m.box(.82+(j-7.5)*1.49,0,11.48,1.41,290,.61,"b5aa9b",top=False)
        elif a!=-145:
            deck.slab(.82,a,b,24.08,-1.24,6.07,stone)
    # Alternating batter and cap courses leave each arch clear of the water.
    span=36.25
    for i in range(9):
        y=-145+i*span
        m.prism(rectangle(.82,y,16.4,4.9),-2.8,4.25,stone,roof=rectangle(.82,y,15.2,3.83))
        m.box(.82,y,4.25,15.5,3.9,.47,band,bottom=False)
        for x in (-4.83,6.47):
            m.box(x,y,4.72,3.2,2.8,5.18,stone,bottom=False,top=False)
        m.box(.82,y,9.9,22.08,2.98,1.6,concrete)
        if m.detail:
            for x in (-6.73,8.37):
                m.column(x,y,-1.9,2.1,6.15,stone,8,1.64)
        if i==8:
            continue
        n=14 if m.detail else 7
        def rise(t):
            return 3.22+7.65*4*t*(1-t)
        for x in (-4.83,6.47):
            def point(j):
                return x,y+span*j/n,rise(j/n)
            for j in range(n):
                girder(m,point(j),point(j+1),1.59,1.24,stone,band)
            for j in (1,2,3,7,8,9) if m.detail else (2,8):
                z=rise(j/10)+.31
                m.box(x,y+span*j/10,z,1.32,.81,11.26-z,stone)
    for y in range(-126,127,36):
        for s in (-1,1):
            x=.82+s*11.64
            if m.detail:
                deck.arch_light(x,y,7.3,1.55,-s)
            else:
                m.light(x,y,21.5,11,"ffcc88",True)
            m.light(.82+s*6.7,y,9.4,8,"f1b978")
