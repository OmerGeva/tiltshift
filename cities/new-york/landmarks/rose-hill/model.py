"""Rose Hill, with folded bronze piers and a lantern above the terraces."""
from art import glass, lit, metal, rectangle, window

PLACE = dict(name="Rose Hill", at=[-73.9847202, 40.7441612], angle=-28.75,
             group="tower", view=[0, 1, 103, 17.24, 55, -120], detail=78,
             anchor=[0, 0, 194], replace=[[-1, 0, 10, 10]])

BRONZE = metal("896756")
EDGE = metal("c49972")
DARK = metal("493b39")
PANE = glass("527083")
GOLD = lit("ffbf73")


def pier(m, wall, s, z, height, width):
    if not m.detail and height > 15:
        wall.panel(s, z, width, height, BRONZE, .22)
        return
    wall.box(s, z, width, .48, height, BRONZE, .17)
    if not m.detail:
        return
    # A pair of folds catches light on opposite sides of the ridge.
    for sign, tint in [(-1, metal("785949")), (1, metal("a78165"))]:
        a, b = sorted([s, s + sign * width * .43])
        da, db = (.44, .65) if sign < 0 else (.65, .44)
        m.quad(wall.pt(a, z, da), wall.pt(b, z, db),
               wall.pt(b, z+height, db), wall.pt(a, z+height, da), tint)
        if height < 35 or wall.sn == 0:
            for j in range(int(height / 1.55)):
                h = z + j * 1.55
                u, v = (h, h+.32) if sign < 0 else (h+.32, h)
                m.quad(wall.pt(a, u, da+.055), wall.pt(b, v, db+.055),
                       wall.pt(b, v+.085, db+.055), wall.pt(a, u+.085, da+.055), DARK)


def build(m):
    base = [(-15,-14.8),(11.9,-14.8),(11.9,-9.2),(10,-9.2),(10,-5.9),
            (14.5,-5.9),(14.5,15),(-14.9,15),(-14.9,8.6),(-16.7,8.6),
            (-16.7,-5.9),(-15,-5.9)]
    m.prism(base, 0, 8, DARK, cap=BRONZE)
    lobby = m.wall((14,15), (-14,15))
    for i in range(7):
        s = 2+4*i
        lobby.panel(s, .25, 3.1, 6.9, window("926d51") if i in (1,3,5) else PANE)
        if m.detail:
            lobby.panel(s, .25, .13, 6.9, EDGE, .13)
            lobby.panel(s, 3.9, 3.2, .2, DARK, .15)
    for i in range(8):
        pier(m, lobby, i*4, 0, 9.4, 1.3)
    lobby.box(14, 3.7, 10.8, 2.3, .38, BRONZE, 1)
    lobby.panel(14, 3.76, 10.6, .1, GOLD, 2.19)

    # Floors above the double-height entry. The outer bays give way to
    # open decks at the shoulder and a five-bay penthouse.
    for z, floors, width, depth, cy, bays in [
            (8, 34, 28, 24, 2.7, 7), (144, 4, 22, 22, 2, 5),
            (160, 5, 20, 19, 1, 5)]:
        ring = rectangle(0, cy, width, depth)
        m.prism(ring, z, z+4*floors, DARK, cap=BRONZE)
        for side, wall in enumerate(m.walls(ring)):
            n = bays if side%2 == 0 else 6 if z == 8 else 5
            pitch = wall.length/n
            for i in range(n+1):
                pier(m, wall, i*pitch, z, 4*floors+.65, .98 if side%2 == 0 else .76)
            for i in range(n):
                s = (i+.5)*pitch
                if side == 0 and abs(s-width/2) < 5:
                    wall.panel(s, z+.1, pitch-.9, 4*floors-.2, BRONZE)
                    if m.detail:
                        for t in (-.85, 0, .85):
                            wall.panel(s+t, z+.1, .22, 4*floors-.2, DARK, .12)
                    continue
                for j in range(floors):
                    f = z//4+j
                    occupied = (f*17 + i*31 + side*11 + f*i*3 + f*f) % 41 < 9
                    tint = window("b39570") if occupied else PANE
                    wall.panel(s, z+j*4+.35, pitch-.77, 3.06, tint, .075)
                if m.detail:
                    wall.panel(s, z, .115, 4*floors, DARK, .165)
                    for j in range(floors):
                        wall.panel(s, z+j*4+2.8, pitch-.76, .095, DARK, .17)
            if z > 8 and side%2:
                for j in range(floors):
                    h = z+j*4+.09
                    wall.box(wall.length/2, h, depth-.3, 2.5, .28, BRONZE, 1.18)
                    wall.panel(wall.length/2, h+.28, depth-.3, .93, glass("45545c"), 2.38)
                    if m.detail:
                        wall.box(wall.length/2, h+1.2, depth-.3, .14, .11, EDGE, 2.38)
                        wall.row(12, h+.3, .93, .12, DARK, out=2.46)

    for z, w, d, top, n in [(180,19,17,187,5), (187,16,14,191.6,5)]:
        ring = rectangle(0, 1, w, d)
        m.prism(ring, z, top, DARK, cap=BRONZE)
        for side, wall in enumerate(m.walls(ring)):
            count = n if side%2 == 0 else 4
            step = wall.length/count
            for i in range(count):
                s = step*(i+.5)
                wall.panel(s, z+.4, step-1, top-z-.8, metal("684a39"))
                for t in (-.53,.53):
                    wall.panel(s+t, z+.65, .23, top-z-1.3, GOLD, .13)
            for i in range(count+1):
                h = top-z + (2.25 if z == 187 else 1.2)
                pier(m, wall, i*step, z, h-.38, 1.06)
                wall.box(i*step, z+h-.38, .84, .62, .38, EDGE, .25)
