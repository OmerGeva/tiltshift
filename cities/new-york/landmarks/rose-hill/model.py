"""Rose Hill, with chevron piers above a terraced base and an open crown."""
from math import atan2, hypot
from art import glass, lit, metal, rectangle, window

PLACE = dict(name="Rose Hill", at=[-73.9847202, 40.7441612], angle=-28.75,
             group="tower", view=[0, 1, 103, 17.24, 55, -120], detail=78,
             anchor=[0, 0, 194], replace=[[-1, 0, 10, 10]])

BRONZE = metal("806c5d")
SHADE = metal("695950")
SHINE = metal("8f7b6b")
EDGE = metal("a58d78")
DARK = metal("40383a")
SPANDREL = metal("574a45")
PANE = glass("527083")
ROOM = window("667d89")
GRILLE = metal("bd8450")
GOLD = lit("ffbf73")
DECK = "9b948c"
PLANT = "b9b8b3"

FRONT, BACK = 12.4, -9.3


def pier(m, wall, s, z, height, width, ribs=True, out=0):
    if not m.detail and height > 15:
        wall.panel(s, z, width, height, BRONZE, .36)
        return
    wall.box(s, z, width, .48, height, BRONZE, .17+out)
    if not m.detail:
        return
    # A pair of folds catches light on opposite sides of the ridge.
    for sign, tint in [(-1, SHADE), (1, SHINE)]:
        a, b = sorted([s, s + sign * width * .43])
        da, db = (.44+out, .65+out) if sign < 0 else (.65+out, .44+out)
        m.quad(wall.pt(a, z, da), wall.pt(b, z, db),
               wall.pt(b, z+height, db), wall.pt(a, z+height, da), tint)
        if ribs:
            for j in range(int(height / 1.55)):
                h = z + j * 1.55
                u, v = (h, h+.32) if sign < 0 else (h+.32, h)
                m.quad(wall.pt(a, u, da+.055), wall.pt(b, v, db+.055),
                       wall.pt(b, v+.085, db+.055), wall.pt(a, u+.085, da+.055), DARK)


def capped(m, wall, s, z, top, width, out=0):
    """A free-standing pier end, framed and capped above its terrace."""
    pier(m, wall, s, z, top-z, width, out=out)
    wall.box(s, top, width+.16, .8, .22, SHINE, .24+out)


def facade(m, wall, z, floors, bays, side, width=.98, ribs=False, skip=None, core=False):
    """Continuous glass bays, crossed by spandrels and a ribbed band each fourth floor."""
    pitch = wall.length/bays
    top = z+4*floors
    for i in range(bays):
        s = (i+.5)*pitch
        low = z + 4*(skip(i) if skip else 0)
        if core and abs(s-wall.length/2) < 5:
            wall.panel(s, z, pitch, top-z, BRONZE, .3)
            if m.detail:
                for t in (-.85, 0, .85):
                    wall.panel(s+t, z, .22, top-z, DARK, .38)
            continue
        wall.panel(s, low, pitch-.6, top-low, PANE, .06)
        if m.detail:
            wall.panel(s, low, .115, top-low, DARK, .24)
        for j in range((low-z)//4, floors):
            f = z//4+j
            if (f*17 + i*31 + side*11 + f*i*3 + f*f) % 41 < 9:
                wall.panel(s, z+j*4+.4, pitch-.77, 3.0, ROOM, .12)
    for j in range(floors):
        h = z+4*j
        if skip and j < 2:
            continue
        band = (h//4) % 4 == 0
        wall.panel(wall.length/2, h-.45, wall.length, 1.1 if band else .8,
                   SHADE if band else SPANDREL, .3 if band else .18)
    for i in range(bays+1):
        pier(m, wall, i*pitch, z, top-z, width, ribs)


def railing(m, wall, z):
    """Bronze guard with the slanted bars that echo the pier chevrons."""
    n = max(1, round(wall.length/1.5))
    if not m.detail:
        wall.panel(wall.length/2, z+.1, wall.length, .85, SHADE, .04)
        return
    wall.box(wall.length/2, z+1.0, wall.length, .12, .1, EDGE)
    step = wall.length/n
    for i in range(n):
        rise = .4 if i%2 else -.4
        for h in (.35, .65):
            a, b = i*step, (i+1)*step
            m.quad(wall.pt(a, z+h-rise/2, .04), wall.pt(b, z+h+rise/2, .04),
                   wall.pt(b, z+h+rise/2+.1, .04), wall.pt(a, z+h-rise/2+.1, .04), EDGE)


def base(m):
    # The survey bulge west of x=-15 is an overhang, not part of the ground floor.
    lot = [(-15,-14.8),(11.9,-14.8),(11.9,-9.2),(10,-9.2),(10,-5.9),
           (14.5,-5.9),(14.5,15),(-14.9,15)]
    m.prism(lot, 0, 8, DARK, cap=DECK)
    m.prism([(-14.9,FRONT),(14.5,FRONT),(14.5,15),(-14.9,15)], 8, 12, DARK, cap=DECK)
    street = m.wall((14,15), (-14,15))
    for i in range(7):
        s = 2+4*i
        street.panel(s, .25, 2.7, 6.1, ROOM if i in (1,3,5) else PANE)
        street.panel(s, 6.5, 2.7, .9, SHADE, .12)
        # Tall ornamental screens over the entrance floor.
        street.panel(s, 7.6, 2.5, 3.2, DARK, .08)
        street.panel(s, 11.0, 2.7, .95, BRONZE, .2)
        if m.detail:
            street.panel(s, .25, .13, 6.1, EDGE, .13)
            street.panel(s, 3.9, 2.7, .2, DARK, .15)
            for k in range(4):
                for j in range(2):
                    a, b = s-1.25+k*.625, s-1.25+(k+1)*.625
                    u, v = 7.6+j*1.6, 9.2+j*1.6
                    if k%2:
                        u, v = v, u
                    street.model.quad(street.pt(a,u,.16), street.pt(a+.11,u,.16),
                                      street.pt(b,v,.16), street.pt(b-.11,v,.16), GRILLE) \
                        if u < v else \
                        street.model.quad(street.pt(b-.11,v,.16), street.pt(b,v,.16),
                                          street.pt(a+.11,u,.16), street.pt(a,u,.16), GRILLE)
            for h in (7.6, 9.15, 10.7):
                street.panel(s, h, 2.5, .1, GRILLE, .19)
        railing(m, m.wall(street.xy(s-1.3), street.xy(s+1.3)), 12)
    for i in range(8):
        capped(m, street, i*4, 0, 12.9, 1.4, .1)
    street.box(14, 3.7, 10.8, 2.3, .38, BRONZE, 1)
    street.panel(14, 3.76, 10.6, .1, GOLD, 2.19)

    # One more storey steps up at both ends, leaving a terrace in the middle.
    for x in (-10, 10):
        ring = rectangle(x, 13.1, 8, 1.4)
        m.prism(ring, 12, 16, BRONZE, cap=DECK)
        wing = m.wall((x+4,13.8), (x-4,13.8))
        for i in range(2):
            s = 2+4*i
            lit_room = (x > 0) == (i == 0)
            wing.panel(s, 12.3, 2.5, 2.7, ROOM if lit_room else PANE, .06)
            if m.detail:
                wing.panel(s, 12.3, .1, 2.7, DARK, .12)
            railing(m, m.wall(wing.xy(s-1.4), wing.xy(s+1.4)), 16)
        for i in range(3):
            capped(m, wing, i*4, 12, 16.9, 1.2)


def balcony(m, sign, z, reach):
    """A side balcony with clipped corners, set between the front and rear piers."""
    a, b, x, c = -7.3, 11.4, 10, 1.3
    ring = [(x,a),(x+reach-c,a),(x+reach,a+c),(x+reach,b-c),(x+reach-c,b),(x,b)]
    if sign < 0:
        ring = [(-u, v) for u, v in ring[::-1]]
    m.prism(ring, z-.35, z+.05, BRONZE, cap=DECK, bottom=True)
    for wall in m.walls(ring):
        if abs(abs(wall.a[0])-x) > .1 or abs(abs(wall.b[0])-x) > .1:
            railing(m, wall, z)


def crown(m):
    # Two lit tiers. The upper one is an open frame around sunken wells.
    back = -8.3
    for z, top, w, y0, y1, rise in [(176,185,20,back,FRONT,1.4),
                                    (185,191.2,18.4,back+.8,FRONT-.8,2.65)]:
        ring = [(-w/2,y0),(w/2,y0),(w/2,y1),(-w/2,y1)]
        m.prism(ring, z, top, DARK, cap=DARK if z == 176 else False)
        for side, wall in enumerate(m.walls(ring)):
            step = wall.length/5
            for i in range(5):
                s = step*(i+.5)
                wall.panel(s, z+.4, step-1, top-z-.8, SHADE, .08)
                for t in (-.53, .53):
                    wall.panel(s+t, z+.65, .23, top-z-1.3, GOLD, .18)
            for i in range(6):
                h = top-z+rise
                pier(m, wall, i*step, z, h-.38, 1.06)
                wall.box(i*step, z+h-.38, .84, .62, .38, EDGE, .25)
    inner = [(-8.5,back+1.5),(8.5,back+1.5),(8.5,FRONT-1.5),(-8.5,FRONT-1.5)]
    m.sides(inner[::-1], 185, inner[::-1], 191.2, SHADE)
    m.cap(ring, 191.2, BRONZE, holes=[inner])

    y0, y1 = inner[0][1], inner[2][1]
    mid, deep = (y0+y1)/2, y1-y0
    for sign in (-1, 1):
        m.box(sign*5.1, mid, 190.3, .5, deep, .8, BRONZE)
        for t in (1/3, 2/3):
            m.box(sign*6.925, y0+deep*t, 190.35, 3.15, .45, .7, BRONZE)
    # Plant deck toward the rear, with the facade maintenance arm across the void.
    m.prism([(-4.8,y0),(4.8,y0),(4.8,2.2),(-4.8,2.2)], 185, 189.4, SHADE, cap=PLANT)
    m.box(-2.6, -2.4, 189.4, 2.6, 4.6, 1.1, "cfcec8")
    m.box(1.7, -2.6, 189.4, 1.3, 6.4, 1.4, "8f9496")
    a, b = (-4.0, 3.2), (6.4, 7.4)
    if m.detail:
        m.box(3.7, -3.4, 189.4, 1.2, 3.2, .9, "cfcec8")
        m.box(3.7, .4, 189.4, 1.3, 1.5, 1.2, "8f9496")
        m.column(-2.6, -3.5, 190.5, .75, .2, "777b7d", 10)
        m.column(-2.6, -1.4, 190.5, .75, .2, "777b7d", 10)
    m.column(*a, 185, .55, 6.5, "8f9496", 8)
    m.box((a[0]+b[0])/2, (a[1]+b[1])/2, 191.4, hypot(b[0]-a[0], b[1]-a[1]), .8, .7,
          PLANT, atan2(b[1]-a[1], b[0]-a[0]))


def build(m):
    base(m)

    # Below the overhang, then the wider shaft up to the shoulder.
    low = [(-14,BACK),(14,BACK),(14,FRONT),(-14,FRONT)]
    wide = [(-14,BACK),(14,BACK),(14,FRONT),(-14,FRONT),
            (-14,8.6),(-16.7,8.6),(-16.7,-5.9),(-14,-5.9)]
    m.prism(low, 8, 52, DARK, cap=False)
    m.prism(wide, 52, 156, DARK, cap=DECK, bottom=True)
    recess = lambda i: 1 if 2 <= i <= 4 else 2
    for side, wall in enumerate(m.walls(low)):
        facade(m, wall, 8, 11, 7 if side%2 == 0 else 5, side,
               .98 if side%2 == 0 else .76, ribs=side == 2,
               skip=recess if side == 2 else None, core=side == 0)
    for side, wall in enumerate(m.walls(wide)):
        if wall.length < 3:
            wall.panel(wall.length/2, 52, wall.length, 104, BRONZE, .05)
            continue
        facade(m, wall, 52, 26, {0:7, 1:5, 2:7, 5:4}.get(side, 1), 3 if side > 2 else side,
               .98 if side in (0, 2) else .76, ribs=side == 2, core=side == 0)

    # The five middle bays carry on to the crown. Both flanks open into balconies.
    upper = [(-10,-8.3),(10,-8.3),(10,FRONT),(-10,FRONT)]
    m.prism(upper, 156, 176, DARK, cap=BRONZE)
    for side, wall in enumerate(m.walls(upper)):
        facade(m, wall, 156, 5, 5, side, .98 if side%2 == 0 else .76,
               ribs=side == 2, core=side == 0)
    for sign in (-1, 1):
        for z, reach in [(160,3.5),(164,3.5),(168,3.0),(172,2.5)]:
            balcony(m, sign, z, reach)
    crown(m)
    for path in ([(10,BACK),(14,BACK),(14,FRONT),(10,FRONT)],
                 [(-10,FRONT),(-14,FRONT),(-14,8.6),(-16.7,8.6),(-16.7,-5.9),
                  (-14,-5.9),(-14,BACK),(-10,BACK)]):
        for a, b in zip(path, path[1:]):
            railing(m, m.wall(a, b), 156)
