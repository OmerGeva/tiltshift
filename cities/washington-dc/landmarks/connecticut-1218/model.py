"""1216-1222 Connecticut Avenue. A brick palazzo on a wedge lot, with its white annex."""
from math import hypot

from art import brick, glass, warm, metal, clay, along

# The District roof polygon, in metres from the anchor.
SITE = [(-14.11,-7.93),(19.14,-8.03),(19.95,-6.8),(13.51,7.54),(12.79,7.22),(9.77,14.19),
        (-20.94,.27),(-22.15,-.28),(-20.94,-2.96),(-24.41,-4.62),(-22.98,-6.8),
        (-19.25,-6.74),(-14.52,-7.01)]

PLACE = dict(
    name='1218–1220 Connecticut Avenue',
    at=[-77.0420951, 38.9065948],
    angle=0,
    group='building',
    detail=62,
    replace=[SITE],
    view=[4, -1, 5, 19.6, 54, -68],
)

# Walls stand behind the eaves. The annex shares the long diagonal party wall.
SW, SE, NE, NW = (-14.3,-7.1), (19.15,-7.1), (12.74,7.19), (-14.3,-5.07)
BASE = -.9
EAVE, RIDGE, DECK = 10.35, 12.1, 11.2
buff = brick("8f7858")
stone = "ddd0b4"
granite = "a08e76"
black = metal("25272a")
soffit = "41302a"
tile = clay("9c4e38")
white = "dcd8ce"
roofing = "d2d0ca"
pane = glass("33414a")
room = warm("b98a55")


def upper(w, stops, lit):
    """Tabernacle windows at the ends, fanlit arches between, attic lights above."""
    last = len(stops)-1
    for i, s in enumerate(stops):
        fill = room if i in lit else pane
        if i in (0, last):
            w.panel(s, 5.42, 1.62, 2.45, stone, .06)
            w.panel(s, 5.62, 1.0, 1.95, fill, .11)
            if w.model.detail:
                w.box(s, 7.87, 1.95, .5, .2, stone, .08)
                w.box(s, 8.07, 1.3, .36, .13, stone, .08)
                w.panel(s, 6.56, 1.0, .08, stone, .15)
                w.panel(s, 5.62, .07, 1.95, stone, .15)
                w.panel(s, 8.52, .5, .5, stone, .08)
                w.panel(s, 8.38, .28, .16, stone, .08)
        else:
            w.arch(s, 5.42, 1.86, 3.36, stone, .06, 10 if w.model.detail else 5)
            w.arch(s, 5.42, 1.6, 3.23, fill, .11, 10 if w.model.detail else 5)
            if w.model.detail:
                w.panel(s, 7.68, 1.6, .17, stone, .15)
                w.panel(s, 5.42, .16, 2.26, stone, .15)
                for x, h in ((-.36,.55),(0,.72),(.36,.55)):
                    w.panel(s+x, 7.85, .06, h, stone, .15)
        # Small dark attic light in the pale frieze.
        w.panel(s, 9.62, .82, .42, pane, .14)
    if w.model.detail:
        for a, b in zip(stops, stops[1:]):
            s = (a+b)/2
            # Fluted panels flank a round boss.
            for x in (-.62,-.48,.48,.62):
                w.panel(s+x, 9.6, .06, .46, "b9ad94", .14)
            w.panel(s, 9.68, .3, .3, "c6baa1", .14)
        for a, b in zip(stops[1:-1], stops[2:-1]):
            w.box((a+b)/2, 7.66, b-a-1.86, .22, .2, stone, .06)


def bands(m, ring):
    """Stone courses on the two street fronts."""
    for w in m.walls(ring)[:2]:
        c = w.length/2
        w.box(c, 4.62, w.length+.24, .26, .52, stone, .02)
        w.box(c, 5.14, w.length+.5, .5, .2, stone, .02)
        w.box(c, 9.22, w.length+.2, .2, .22, stone, .02)
        w.panel(c, 9.44, w.length, .8, stone, .08)
        w.box(c, BASE, w.length+.16, .22, 1.5, granite, .01)


def shop(w, s, width, fill, sign=True):
    """Black-framed street window with a blank fascia."""
    w.panel(s, .62, width, 3.5, black, .1)
    w.panel(s, .76, width-.24, 2.18 if sign else 3.1, fill, .15)
    if w.model.detail:
        n = max(2, round(width/1.15))
        for i in range(1, n):
            w.panel(s-width/2+width*i/n, .76, .08, 2.18 if sign else 3.1, black, .19)
        if not sign:
            w.panel(s, 2.9, width, .1, black, .19)


def doorway(w, s, fill):
    """Round stone arch around a deep timber door."""
    n = 12 if w.model.detail else 5
    w.arch(s, .1, 2.72, 4.22, stone, .13, n)
    w.panel(s, .1, 2.74, 2.55, buff, .16)
    w.arch(s, .1, 1.98, 3.82, "7b5432", .2, n)
    w.arch(s, .1, 1.76, 3.7, fill, .24, n)
    if w.model.detail:
        w.panel(s, 2.62, 1.9, .16, "7b5432", .28)
        w.panel(s, .1, .08, 2.5, black, .28)
        for x in (-1.2, 1.2):
            w.box(s+x, 2.65, .5, .5, .2, stone, .06)


def tiled_roof(m):
    # Outer eave and inner crest share a point order. The crest ends in a hip.
    eave = [(-14.5,-5.17),(-14.3,-8.0),(19.14,-8.03),(19.95,-6.8),(13.51,7.54)]
    crest = [(-12.6,-4.3),(-12.6,-4.3),(14.7,-4.3),(14.77,-4.24),(10.14,6.01)]
    for i in range(4):
        a, b, c, d = eave[i], eave[i+1], crest[i+1], crest[i]
        m.quad((*a,EAVE-.17), (*b,EAVE-.17), (*b,EAVE), (*a,EAVE), soffit)
        if i:
            m.quad((*a,EAVE), (*b,EAVE), (*c,RIDGE), (*d,RIDGE), tile)
        else:
            m.tri((*a,EAVE), (*b,EAVE), (*c,RIDGE), tile)
        if i:
            # Inside face of the tiled slope, down to the white deck.
            m.quad((*c,DECK), (*d,DECK), (*d,RIDGE), (*c,RIDGE), white)
    # Dark underside outside the wall line.
    m.cap([eave[0],eave[4],eave[3],eave[2],eave[1]], EAVE-.17, soffit)
    deck = [crest[1],crest[2],crest[3],crest[4]]
    m.cap(deck, DECK, roofing)
    # Back wall below the crest, then the tile-coped fire wall at the north end.
    m.quad((*crest[4],EAVE-.2), (*crest[0],EAVE-.2), (*crest[0],DECK+.25), (*crest[4],DECK+.25), buff)
    a, b = eave[4], crest[4]
    u, v = -.9108*.32, -.4129*.32     # along the party wall
    p, q = .4129*.17, -.9108*.17      # half thickness, facing south
    for sign in (1, -1):
        A, B = (a[0]+sign*p, a[1]+sign*q), (b[0]+u+sign*p, b[1]+v+sign*q)
        f = [(*A,EAVE-.2), (*B,EAVE-.2), (*B,RIDGE+.3), (*A,EAVE+.42)]
        m.quad(*(f if sign < 0 else f[::-1]), "8d4433")
    L, R = (a[0]-p,a[1]-q), (a[0]+p,a[1]+q)
    P, Q = (b[0]+u-p,b[1]+v-q), (b[0]+u+p,b[1]+v+q)
    m.quad((*R,EAVE+.42), (*L,EAVE+.42), (*P,RIDGE+.3), (*Q,RIDGE+.3), "a04e39")
    m.quad((*R,EAVE-.2), (*L,EAVE-.2), (*L,EAVE+.42), (*R,EAVE+.42), "a04e39")
    m.quad((*P,DECK), (*Q,DECK), (*Q,RIDGE+.3), (*P,RIDGE+.3), "8d4433")
    if m.detail:
        # Low barrel ribs follow each street slope and stop at the hips.
        for i in (1, 3):
            p, q, r, t = eave[i], eave[i+1], crest[i+1], crest[i]
            length = hypot(q[0]-p[0], q[1]-p[1])
            u, v = (q[0]-p[0])/length, (q[1]-p[1])/length
            first, final = ((c[0]-p[0])*u+(c[1]-p[1])*v for c in (t, r))
            depth = (t[1]-p[1])*u-(t[0]-p[0])*v
            for j in range(1, int(length/.8)):
                x = j*.8
                k = min(1, x/max(first,.01), (length-x)/max(length-final,.01))
                if k > .12:
                    foot = (p[0]+u*x, p[1]+v*x)
                    m.beam((*foot,EAVE), (foot[0]-v*depth*k,foot[1]+u*depth*k,EAVE+(RIDGE-EAVE)*k),
                           .075, "a95841", 3)
        # Hip and ridge caps.
        for a, b in ((eave[1],crest[1]), ((19.6,-7.4),crest[2])):
            m.beam((*a,EAVE+.03), (*b,RIDGE+.03), .13, "b45d42")
        m.rail([(*p,RIDGE+.02) for p in crest[1:]], .11, "b45d42", 4)
    # Roof hatch and small vents.
    for x, y, w, d, h in ((4.6,1.0,1.9,1.4,.5),(-.4,-.8,1.5,1.0,.42),(7.2,-1.5,.8,.8,.6)):
        m.box(x, y, DECK, w, d, h, "b7b5ae", -1.99 if w > 1 else 0, bottom=False)


def annex(m):
    front = [NE, (9.77,14.19), (-20.94,.27), (-22.15,-.28), (-20.94,-2.96), (-24.41,-4.62),
             (-22.98,-6.8), (-19.25,-6.74), SW, NW]
    top, deck = 9.12, 8.9
    m.prism(front, BASE, deck, white, "bdbab1")
    walls = m.walls(front)
    w = walls[0]
    c = w.length/2
    # Broad office window over a storefront, below a full-width balustrade.
    w.panel(c, 5.42, 6.05, 2.35, stone, .05)
    for i in range(4):
        w.panel(c+(i-1.5)*1.46, 5.6, 1.36, 2.0, room if i == 1 else pane, .1)
    w.box(c, 5.2, 6.3, .3, .2, white, .06)
    w.box(c, 8.38, w.length, .24, .3, stone, .06)
    w.box(c, 8.68, w.length, .72, .24, white, .06)
    w.box(c, 8.92, w.length, .36, .2, white, .06)
    w.box(c, 9.86, w.length, .4, .18, white, .06)
    for s in (.38, w.length-.38):
        w.box(s, top, .74, .34, .74, white, .06)
    if m.detail:
        for i in range(15):
            w.box(1.1+(w.length-2.2)*i/14, top, .2, .2, .74, white, .06)
        for i in range(17):
            w.box(.4+(w.length-.8)*i/16, 8.52, .18, .42, .16, white, .06)
    else:
        for i in range(5):
            w.box(1.35+(w.length-2.7)*i/4, top, .5, .16, .74, white, .06)
    w.panel(c, 0, 6.2, 4.3, black, .06)
    w.panel(c+1.05, .55, 3.7, 2.5, room, .11)
    w.panel(c-2.0, .06, 1.75, 3.0, pane, .11)
    if m.detail:
        for x in (-.2, 1.05, 2.3):
            w.panel(c+x, .55, .08, 2.5, black, .15)
        w.panel(c-2.0, .06, .07, 3.0, black, .15)
    # Low parapets on the alley and service sides.
    for w in walls[1:8]:
        w.box(w.length/2, deck, w.length, .26, .45, white, -.13)
    # Plain Jefferson Place service bay.
    w = walls[7]
    w.panel(w.length*.45, 0, 1.3, 2.3, "646663", .05)
    # The long narrow roof is crowded with ventilation plant.
    a = -2.7156                       # box axes follow the party wall
    def at(t, out):
        x, y = along((10.9,10.5), (-19.2,-3.15), t)
        return x-.4129*out, y+.9108*out
    for t, out, w, d, h in ((.09,.4,2.5,2.4,1.45),(.24,.9,1.7,1.9,1.1),(.42,-.2,2.2,2.2,1.5),
                            (.61,.3,3.0,2.3,1.6),(.83,.5,2.4,2.2,1.4),(.95,-.7,1.6,1.6,1.1)):
        x, y = at(t, out)
        m.box(x, y, deck, w, d, h, metal("a8aaa6"), a, bottom=False)
        if m.detail:
            m.column(x, y, deck+h, min(w,d)*.34, .1, "4c5152", 10)
    for t, u, out in ((.12,.24,-.7),(.44,.61,-.9),(.64,.82,-.6)):
        x, y = at((t+u)/2, out)
        m.box(x, y, deck+.35, (u-t)*33, .6, .55, metal("bfc1bd"), a)


def build(m):
    ring = [SW, SE, NE, NW]
    m.prism(ring, BASE, EAVE-.17, buff, cap=False)
    south, east = m.walls(ring)[:2]
    bands(m, ring)
    upper(east, [2.25,5.2,8.0,10.8,13.85], {2,4})
    upper(south, [2.1+2.925*i for i in range(11)], {1,4,5,9})

    # Connecticut Avenue: corner window, projecting shopfront and stone doorway.
    shop(east, 1.95, 2.35, pane)
    for s, w in ((5.35,4.0), (11.05,2.9)):
        east.box(s, BASE, w, .95, 1.5, granite, .45)
        east.box(s, .6, w, .9, 2.95, black, .45, top=False)
        east.panel(s, .72, w-.24, 1.95, room if s < 6 else pane, .94)
        east.panel(s, 2.78, w-.24, .62, pane, .94)
        if m.detail:
            for i in range(1, 5 if w > 3 else 4):
                east.panel(s-w/2+w*i/(5 if w > 3 else 4), 2.78, .07, .62, black, .98)
    east.panel(8.48, 0, 2.26, 3.5, glass("20272b"), .1)
    east.box(7.93, 3.52, 9.2, 1.02, .66, black, .48)
    doorway(east, 14.05, pane)

    # Jefferson Place: wide shop windows, with a second arched door to the west.
    n = south.length
    shop(south, n-2.0, 2.5, pane)
    for i, x in enumerate((6.9,13.0,18.8,24.2)):
        shop(south, n-x, 4.5 if i < 2 else 3.6, room if i in (0,2) else pane, sign=False)
    doorway(south, 3.7, pane)

    if m.detail:
        # Shaped rafter ends beneath the deep eaves.
        for w in (south, east):
            count = round(w.length/.98)
            for i in range(count):
                w.box(.3+(w.length-.6)*i/(count-1), EAVE-.4, .16, .78, .22, soffit, .42)
        east.box(15.45, 0, .13, .13, EAVE-.3, "3e3a36", .1)
    tiled_roof(m)
    annex(m)
    m.light(*east.xy(14.05,1.4), 2.8, 4, "ffcf94")
    m.light(*east.xy(5.4,1.9), 2.4, 4.5, "ffcf94")
