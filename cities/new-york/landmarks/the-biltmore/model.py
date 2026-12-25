"""The Biltmore, looking up Eighth Avenue from West 47th."""
from random import Random
from art import brick, glass, metal, window

PLACE = dict(name="The Biltmore", at=[-73.98698534, 40.76052618], angle=-29,
             group="building", view=[2, -2, 86, 17.65, 60, 82],
             detail=85, replace=[[0, 0, 24, 36]])

BRICK = brick("b29b8a")
BAND = brick("bba695")
STONE = metal("c2b8ac")
FRAME = metal("8b959b")
GRILLE = metal("4b4643")
DARK = glass("4b5e6b")
BLUE = glass("688799")
SILVER = glass("8297a4")
LIGHT = window("92a3ad")
ROOF = "aaa196"
TANK = "71655b"

BASE, WING, TOP, PROW = 14.6, 111.8, 153.7, 58.3
# 35 floors below the south setback and 14 taller ones above it.
LOW = [(BASE+i*(WING-BASE)/35, (WING-BASE)/35) for i in range(35)]
HIGH = [(WING+i*(TOP-WING)/14, (TOP-WING)/14) for i in range(14)]
SOFFIT = 16
CORNER = [*LOW[:SOFFIT-1], (LOW[SOFFIT-1][0], PROW-LOW[SOFFIT-1][0])]


def occupied(name, bay, z, share=.17):
    return Random(f"{name}/{bay}/{z:.1f}").random() < share


def facade(m, name, a, b, floors, bays, grilles=False):
    """Continuous dark bays pass behind one brick band per floor. The same
    openings and occupied rooms remain in the distant model."""
    w = m.wall(a, b)
    low, top = floors[0][0], floors[-1][0]+floors[-1][1]
    for k, (s, width, *glazed) in enumerate(bays):
        out = .2 if glazed else .05
        w.panel(s, low, width, top-low, BLUE if glazed else DARK, out)
        if m.detail and width > 1.2:
            w.panel(s, low, .11, top-low, FRAME, out+.07)
        for z, h in floors:
            if occupied(name, k, z):
                w.panel(s, z+.76, width-.1, h-1.04, LIGHT, out+.04)
            if m.detail:
                if glazed:
                    w.panel(s, z-.02, width, .5, FRAME, .28)
                elif grilles:
                    w.panel(s-.1, z+.3, .85, .34, GRILLE, .2)
    for z, h in floors:
        w.panel(w.length/2, z-.27 if z > low else z, w.length+.3,
                1.02 if z > low else .75, BAND, .15)
    w.panel(w.length/2, top-.27, w.length+.3, .27, BAND, .15)


def even(length, n, width=2.05):
    return [((i+.5)*length/n, width) for i in range(n)]


def parapet(m, ring, z, h, tint, depth=.35, closed=True):
    walls = m.walls(ring)
    for w in walls if closed else walls[:-1]:
        w.box(w.length/2, z, w.length, depth, h, tint, -depth/2)


def podium(m):
    ring = [(-14.4,-21.8), (15.5,-21.8), (15.5,20.4), (-14.4,20.4)]
    m.prism(ring, 0, BASE, BRICK, cap=ROOF)
    parapet(m, ring, BASE, .8, STONE)
    for side, w in enumerate(m.walls(ring)):
        n = (8,11,8,11)[side]
        pitch = w.length/n
        for i in range(n):
            s = (i+.5)*pitch
            w.panel(s, .3, pitch-.39, 4.6, LIGHT if i%4 == side else DARK, .09)
            for z in (6.1, 9.8):
                w.panel(s, z, pitch-.62, 2.65, BLUE, .09)
            if m.detail:
                w.box(s, .3, .12, .2, 4.6, FRAME, .13)
                w.box(s-pitch/2+.16, 5.5, .27, .32, 7.6, STONE, .1)
        for z in (5, 13.6):
            w.box(w.length/2, z, w.length, .52, .45, STONE)
    # Residential entrance canopy on 47th Street, at its surveyed position.
    m.box(3.6,-23.5,4.8,5,3.4,.42,FRAME)
    m.box(3.6,-25.23,4.93,5,.13,.12,window("e4bc81"))
    for x in (1.4,5.8):
        m.column(x,-24.8,0,.13,4.8,STONE,8)
    # Planted terrace wrapping the foot of the tower.
    m.box(-10.7,-16.4,BASE,5.4,7.2,.16,"6f8f58",bottom=False)
    if m.detail:
        for x in range(5):
            m.box(1.2+x*2.1,-18.7,BASE,1.3,.8,.55,FRAME,bottom=False)
    for x,y,h in ((-12.4,19,4.4),(-8.2,19.2,4.4),(-12.3,12.3,3.7),
                  (-12.2,5.8,5),(-8.2,6.3,5.4)):
        m.tree(x,y,BASE,h)


def prow(m):
    """The glass bay swings out from the west wall as a sharp corner."""
    ring = [(-5,-2.4), (-6.5,-11.65), (-1.2,-12.67), (-1.2,-2.4)]
    for a, b in zip(ring[:2], ring[1:3]):
        m.wall(a, b).panel(m.wall(a, b).length/2, PROW, m.wall(a, b).length, TOP+1-PROW, SILVER, 0)
    m.cap(ring, TOP, ROOF)
    parapet(m, ring[:3], TOP, 1, FRAME, .3, False)
    m.cap(ring[::-1], PROW, FRAME)
    for name, a, b, n in (("prow-west",ring[0],ring[1],6), ("prow-south",ring[1],ring[2],4)):
        w = m.wall(a, b)
        pitch = w.length/n
        for z, h in LOW[SOFFIT:]+HIGH:
            for i in range(n):
                if occupied(name, i, z, .15):
                    w.panel((i+.5)*pitch, z+.5, pitch-.12, h-.72, LIGHT, .05)
            w.panel(w.length/2, z-.22, w.length+.1, .3, FRAME, .1)
            if m.detail:
                w.panel(w.length/2, z+.42, w.length+.1, .09, FRAME, .1)
        w.panel(w.length/2, TOP+.3, w.length+.1, .7, FRAME, .1)
        for i in range(n+1) if m.detail else (0,n):
            w.panel(min(max(i*pitch,.06),w.length-.06), PROW, .12, TOP+1-PROW, FRAME, .13)


def tower(m):
    east = [(15.6,-12.5), (15.6,12.7), (14.05,12.7), (14.05,15.8), (14.6,15.8), (14.6,20.3)]
    west = [(-3.7,20.3), (-3.7,12.87), (-5,12.87), (-5,-12.5)]
    low = [(-3.7,-16.5), (14.1,-16.5), (14.1,-12.5), *east, *west, (-3.7,-12.5)]
    # Above its soffit the prow takes the place of the brick corner.
    bay = [(-3.7,20.3), (-3.7,12.87), (-5,12.87), (-5,-2.4), (-1.2,-2.4)]
    high = [(-1.2,-12.5), *east, *bay]
    m.prism(low, BASE, PROW, BRICK, cap=ROOF)
    m.prism([*low[:3], *east, *bay, (-1.2,-12), (-3.7,-12)], PROW, WING, BRICK, cap=False)
    m.prism(high, WING, TOP, BRICK, cap=ROOF)
    shoulder = [(-3.7,-16.5), (14.1,-16.5), (14.1,-12.4), (-3.7,-12)]
    m.cap(shoulder, WING, ROOF)
    for w in m.walls(shoulder)[:2]+[m.wall((-3.7,-12.2),(-3.7,-16.5))]:
        w.box(w.length/2, WING, w.length, .35, 1, STONE, -.02)
    parapet(m, high[:-1], TOP, 1, STONE, closed=False)

    # South front. Windows wrap both corners around a narrow glazed stack.
    facade(m, "south", low[0], low[1], LOW,
           [(.9,1.8), (4.9,1.65), (8.1,1), (10.4,1.95,True), (12.6,1), (17.2,1.2)])
    facade(m, "south-high", (-1.2,-12.5), east[0], HIGH,
           [(2.8,1), (6.4,1.95,True), (10,1), (16.2,1.2)])
    facade(m, "southeast", low[1], low[2], LOW, [(1,2)])
    facade(m, "southeast-return", low[2], east[0], LOW, [])
    # Stepped corner beneath and beside the glass prow.
    facade(m, "notch", west[3], low[-1], CORNER, [(.5,1)])
    facade(m, "wing-west", low[-1], low[0], LOW, [(2.65,2.7)], True)
    facade(m, "west-corner", (-5,-2.4), west[3], CORNER,
           [(1.8,2.05), (5.2,2.05), (8.75,2.7)], True)
    for name, floors in (("low",LOW), ("high",HIGH)):
        facade(m, "west-"+name, west[2], (-5,-2.4), floors, even(15.27,4), True)
        facade(m, "northwest-"+name, west[0], west[1], floors, [(1.2,2.4), (5.2,2.05)], True)
        facade(m, "step-"+name, west[1], west[2], floors, [])
        facade(m, "north-"+name, east[5], west[0], floors,
               [(.65,1.3), (4.3,1.65), (7.6,1), (10.5,1.65), (13.7,1.65), (17.4,1.8)])
        facade(m, "east-"+name, east[0], east[1], floors,
               [(.8,1.6), *[(3.9+i*3.6,2.05) for i in range(6)]], True)
        facade(m, "northeast-"+name, east[4], east[5], floors, [(3.4,2.2)], True)
        facade(m, "recess-"+name, east[1], east[2], floors, [])
        facade(m, "recess-east-"+name, east[2], east[3], floors, [])


def roof(m):
    plant = [(1.7,-7.8), (8.7,-7.8), (8.7,11.5), (1.7,11.5)]
    m.prism(plant, TOP, 160, brick("c6b5a3"), cap=ROOF)
    parapet(m, plant, 160, 1.3, STONE, .3)
    m.box(6.1,.7,160,2.2,2.9,1.7,FRAME,bottom=False)
    m.box(4.9,-4.3,160,2.4,2.4,1.5,FRAME,bottom=False)
    m.box(.95,-5.3,TOP,1.4,2.6,7.7,STONE,bottom=False)
    m.box(5.2,15,155.2,3.6,2.9,4.4,FRAME)
    m.column(3.4,-6,160,.35,4.8,FRAME,8)
    # Two timber water tanks stand east of the plant room.
    for y in (.1,-5.9):
        m.column(12.1,y,154.6,2.35,4.4,TANK,16,cap=False)
        m.column(12.1,y,159,2.5,1.3,"a39080",16,upper=0)
        if m.detail:
            for z in (155.3,156.5,157.8):
                m.column(12.1,y,z,2.4,.1,GRILLE,16,cap=False)
            m.box(12.1,y,TOP,3.4,3.4,.9,GRILLE,bottom=False)
    if m.detail:
        for x in (3.7,6.7):
            for y in (13.8,16.2):
                m.box(x,y,TOP,.2,.2,1.5,GRILLE)
        for i in range(5):
            m.box(5.2,15,155.7+i*.75,3.72,3.02,.14,GRILLE,bottom=False)


def build(m):
    podium(m)
    tower(m)
    prow(m)
    roof(m)
