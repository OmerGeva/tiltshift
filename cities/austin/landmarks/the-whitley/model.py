"""The Whitley · 301 Brazos Street, Austin, Texas."""
from math import cos, pi, sin
from art import (
    ashlar, brick, glass, lit, metal, pavers, rectangle, turf, washed,
    water, window,
)

PLACE = {'name': 'The Whitley',
 'at': [-97.7418679, 30.2650149],
 'angle': -18,
 'group': 'building',
 'view': [-2, -4, 26, 18.25, 57, 30],
 'detail': 62,
 'replace': [[0, 0, 5, 5]],
 'anchor': [-27, 4, 60]}

BASE, DECK, ROOF, CROWN = 5.4, 19., 55., 59.9
FLOORS = 11
STOREY = (ROOF-DECK)/FLOORS
BRICK = brick("6a5b50")
PALE = "d8d4c8"
STONE = ashlar("c8a97d")
SCREEN = metal("92979a")
RAIL = metal("c9cdcb")
PANE = glass("3f5462")
ROOM = window("8a8067")


def occupied(face, floor, bay):
    """A fixed, scattered set of rooms, identical at both scales."""
    n = (face*7919+floor*104729+bay*1299709+17) & 0xffffffff
    n = ((n ^ n >> 13)*1274126177) & 0xffffffff
    return (n ^ n >> 16) % 100 < 19


def punched(w, face, a, b, n):
    """Brick wall with one upright window to a room."""
    step = (b-a)/n
    for f in range(FLOORS):
        z = DECK+f*STOREY+.72
        for k in range(n):
            s = a+step*(k+.5)
            w.panel(s, z, 1.55, 2.02, ROOM if occupied(face, f, k) else PANE, .06)
            if w.model.detail:
                w.panel(s, z-.12, 1.75, .12, PALE, .11)
                w.panel(s, z, .08, 2.02, RAIL, .09)


def glazed(w, face, a, b, out=.05, balcony=0.):
    """Window wall. With a depth, each floor also has a railed balcony."""
    m, c, width = w.model, (a+b)/2, b-a
    w.panel(c, DECK, width, ROOF-DECK, glass("4b6472"), out)
    n = max(1, round(width/2.9))
    for f in range(FLOORS):
        z = DECK+f*STOREY
        for k in range(n):
            if occupied(face+5, f, k):
                w.panel(a+width*(k+.5)/n, z+.3, width/n-.35, 2.5, ROOM, out+.04)
        if balcony and f:
            w.box(c, z-.11, width+.12, balcony, .24, PALE, out+balcony/2)
            w.panel(c, z+.2, width, .92, RAIL, out+balcony)
            if m.detail:
                for s in (a, b):
                    m.quad(w.pt(s, z+.2, out), w.pt(s, z+.2, out+balcony),
                           w.pt(s, z+1.12, out+balcony), w.pt(s, z+1.12, out), RAIL)
                    m.quad(w.pt(s, z+1.12, out), w.pt(s, z+1.12, out+balcony),
                           w.pt(s, z+.2, out+balcony), w.pt(s, z+.2, out), RAIL)
    if m.detail:
        for k in range(n+1):
            w.panel(a+.05+(width-.1)*k/n, DECK, .1, ROOF-DECK, RAIL, out+.06)


def belts(w):
    """Pale slab edges run through brick and glass, below a light top storey."""
    for f in range(1, FLOORS):
        w.panel(w.length/2, DECK+f*STOREY-.13, w.length, .26, PALE, .15)


def tower(m):
    plan = [(-43.4, -8.3), (-14, -8.3), (-14, -6.5), (15, -6.5), (15, -20.3), (37.6, -20.3),
            (37.6, -9.6), (41.3, -9.6), (41.3, 18.4), (14, 18.4), (14, 17),
            (-15, 17), (-15, 18.4), (-43.4, 18.4)]
    top = ROOF-STOREY
    m.prism(plan, DECK, top, BRICK, cap=False)
    m.prism(plan, top, ROOF, "cbc5b8", "dfdfda")
    w = m.walls(plan)
    # Third Street: glass corner, brick pier, balcony stack, four bedrooms.
    glazed(w[0], 0, 0, 4.7, balcony=1.35)
    glazed(w[0], 1, 7.8, 13.7, balcony=.95)
    punched(w[0], 0, 14.7, 28.9, 4)
    # Continuous galleries behind the pool.
    gallery = w[2]
    glazed(gallery, 2, 0, gallery.length)
    for f in range(1, FLOORS+1):
        z = DECK+f*STOREY
        gallery.box(14.5, z-.26, 29, 1.8, .26, PALE, .9, top="dfdfda" if f == FLOORS else None)
        if f < FLOORS:
            gallery.panel(14.5, z, 29, .96, RAIL, 1.78)
            if m.detail:
                gallery.panel(14.5, z+.96, 29, .09, PALE, 1.8)
    for k in range(1, 5):
        gallery.box(29*k/5, DECK, .3, 1.7, ROOF-DECK-.3, PALE, .85)
    # The east wing returns to the street with another glazed corner.
    punched(w[3], 3, .8, 9.3, 2)
    glazed(w[3], 3, 10.4, 13.7)
    glazed(w[4], 4, .1, 4.4, balcony=.7)
    punched(w[4], 4, 5.4, 22, 5)
    punched(w[5], 5, .7, 10, 3)
    punched(w[7], 6, .9, 11, 3)
    glazed(w[7], 6, 11.4, 16.8, balcony=1.)
    punched(w[7], 7, 17.2, 27.4, 3)
    # Rear alley. Spacing continues the visible street rhythm.
    for i, n in ((8, 3), (12, 3)):
        c = w[i].length/2
        punched(w[i], i, .8, c-3, n)
        glazed(w[i], i, c-2.7, c+2.7, balcony=.95)
        punched(w[i], i+1, c+3, w[i].length-.8, n)
    punched(w[10], 14, .8, 28.2, 8)
    # Brazos Street has glass at each end of its brick field.
    glazed(w[13], 15, .1, 4)
    punched(w[13], 15, 4.5, 21.9, 5)
    glazed(w[13], 16, 22.3, w[13].length)
    for i, wall in enumerate(w):
        if i not in (1, 2, 9, 11):
            belts(wall)
        if i not in (1, 2):
            wall.box(wall.length/2, ROOF, wall.length, .32, 1., PALE, -.16)
    m.box(.5, -8.16, ROOF, 29, .3, 1., PALE)


def podium(m):
    r, cx, cy = 6.2, -37.2, -14.2
    bow = [(cx+r*cos(pi+pi*j/12), cy+r*sin(pi+pi*j/12)) for j in range(7)]
    plan = bow+[(40.8, -20.4), (40.8, 18.4), (-43.4, 18.4)]
    m.prism(plan, -3.4, BASE, STONE, cap=False)
    m.prism(plan, BASE, DECK, BRICK, pavers("b7a48c"))
    w = m.walls(plan)
    south, east, north, west = w[6], w[7], w[8], w[9]

    def shops(face, a, b, n):
        step = (b-a)/n
        for k in range(n):
            s = a+step*(k+.5)
            face.panel(s, .25, step-1.35, 3.9,
                       window("8b7f69") if k % 3 != 1 else PANE, .07)
            if m.detail:
                for t in (-1, 0, 1):
                    face.panel(s+t*(step-1.45)/2, .25, .1, 3.9, "4d4c49", .11)
                face.panel(s, 3.1, step-1.35, .1, "4d4c49", .11)
                face.box(s-step/2, .4, 1.05, .3, 4.35, STONE, .15)
                face.panel(s-step/2, 2.1, .24, 1.05, lit("ffd39a"), .34)
        if m.detail:
            face.box((a+b)/2, 4.42, b-a, 1.25, .16, metal("66625c"), .62)

    def screens(face, a, b, n, stone=False):
        """Garage openings, crossed by the pale floor lines."""
        step = (b-a)/n
        for k in range(n):
            s = a+step*(k+.5)
            face.panel(s, BASE+.8, step-1.75, 11.7, SCREEN, .06)
            if m.detail:
                for t in (-.25, .25):
                    face.panel(s+t*(step-1.75), BASE+.8, .1, 11.7, "62686c", .1)
                for j in range(12):
                    face.panel(s, BASE+1.55+j*.94, step-1.75, .1, "71777a", .085)
                if stone:
                    face.box(s-step/2, BASE, 1.45, .36, 12.9, STONE, .16)
        for j in range(4):
            face.panel((a+b)/2, BASE+.62+j*3.18, b-a, .2, PALE, .13)

    end = south.length
    joint = end-25.6
    shops(south, .3, end-.6, 13)
    south.panel(end-12.8, BASE, 25.6, DECK-BASE, STONE, .035)
    screens(south, .4, joint, 9)
    screens(south, joint+.5, end-3.6, 3, True)
    shops(east, .7, 38.1, 6)
    screens(east, .7, 38.1, 6)
    screens(north, .7, north.length-.7, 13)
    shops(west, .5, west.length-.3, 5)
    screens(west, .5, west.length-.3, 5)
    # The rounded entrance is a lantern above the street corner.
    for i in range(6):
        f = w[i]
        c = f.length/2
        if i in (2, 3):
            f.panel(c, .1, f.length-.16, 4.1, window("a99a7d"), .06)
        elif i in (1, 4):
            f.panel(c, .5, .85, 3.5, window("a99a7d"), .06)
        if 0 < i < 5:
            f.panel(c, BASE+1, f.length-.44, 11.8, window("d5d3c5"), .06)
            for j in range(1, 4):
                f.panel(c, BASE+.9+j*2.95, f.length-.3, .24, "8c8a80", .12)
        f.panel(c, BASE-.3, f.length, .5, PALE, .16)
        f.box(c, DECK+.45, f.length+.12, .7, .55, PALE, .1)
    for i, f in enumerate(w):
        if i < 6:
            f.box(f.length/2, DECK, f.length, .35, .5, BRICK, -.17)
            continue
        f.panel(f.length/2, BASE-.26, f.length, .42, PALE, .16)
        if i in (6, 7):
            length = end if i == 6 else 10.6
            f.box(length/2, DECK, length, .35, 1.05, BRICK, -.17)
            if m.detail:
                f.box(length/2, DECK+1.05, length, .52, .14, PALE, -.12)
    west.box(west.length-3, DECK, 6, .35, 1.05, BRICK, -.17)
    if m.detail:
        for s in range(4, 78, 12):
            m.light(*south.xy(s, 1.1), 3.7, 6, "ffc27a", True)
    m.light(-44, -21, 4.2, 9, "ffcf94")


def garden(m):
    """Sixth-floor court. Planting and furniture are illustrative."""
    z = DECK+.04
    m.box(-7, -14.2, z, 15.6, 4.5, .22, "e4dccb", bottom=False)
    m.box(-7, -14.2, z+.22, 14, 3, .06, water("4fb4bd"), bottom=False)
    m.light(-7, -14.2, z+.7, 8, "72d5de")
    for x, y, a, b in ((-31, -17.2, 8, 2.6), (-22.5, -11.2, 7, 1.8), (9.5, -14.2, 3, 7)):
        m.box(x, y, z, a, b, .6, "a89b89", top=turf("71894e"), bottom=False)
    for x, y, h in ((-33, -17, 3.6), (-29, -17.4, 4), (-24, -11.4, 3.7), (-20.6, -11.1, 3.3),
                    (9.4, -16.4, 4.2), (9.6, -12.3, 3.8)):
        m.tree(x, y, z+.55, h, "oak")
    # Fireplace and the pale shade frame beside the parapet.
    m.box(-20.5, -16.8, z, 3.6, 1.1, 2.4, STONE)
    for y in (-19.8, -17.9):
        m.box(-3, y, 21.75, 26, .24, .3, PALE)
    for k in range(6):
        for y in (-19.8, -17.9):
            m.box(-15.6+k*5.04, y, z, .24, .24, 2.75, PALE)
    if m.detail:
        m.box(-20.5, -16.8+.57, z+.5, 1.5, .06, .8, lit("ffad61"))
        for k in range(33):
            m.box(-15.7+k*.795, -18.85, 22.05, .16, 2.5, .12, PALE)
        for k in range(8):
            m.box(-13+k*1.72, -11.1, z, .68, 1.75, .38, "d98960")
        m.light(-20.5, -15.8, z+1, 4, "ffa65b")


def crown(m):
    """Thin floating roof around the open plant court."""
    outer = [(-38.6, -9.8), (-14.9, -9.8), (-14.9, 18.4), (-38.6, 18.4)]
    inner = [(-36, -6.7), (-17.6, -6.7), (-17.6, 16.6), (-36, 16.6)]
    low = CROWN-.6
    m.sides(outer, low, outer, CROWN, PALE)
    for i in range(4):
        a, b, c, d = outer[i], outer[(i+1) % 4], inner[(i+1) % 4], inner[i]
        m.quad((*a, CROWN), (*b, CROWN), (*c, CROWN), (*d, CROWN), "e6e5df")
        m.quad((*d, low), (*c, low), (*b, low), (*a, low), washed("f0dfc3"))
        m.quad((*c, low), (*d, low), (*d, CROWN), (*c, CROWN), PALE)
        wall = m.wall(d, c)
        wall.box(wall.length/2, ROOF, wall.length, .3, low-ROOF, "c3beb2", -.15)
        if m.detail:
            n = round(wall.length/3.8)
            for k in range(n):
                wall.panel(wall.length*(k+.5)/n, ROOF+1.3, 2.5, 1.7, metal("858b8d"), .05)
    for x in (-32, -26.7, -21.4):
        m.light(x, -9, low-.35, 5, "ffd49d")
    plant = metal("a5abab")
    for x, y, a, b, h in ((-24.5, 7.4, 8, 3.4, 4), (-24.5, 1, 9, 4, 3.2),
                          (-32.6, 3.5, 4.4, 11, 2), (-25, -4, 8, 2, 2.4)):
        m.box(x, y, ROOF, a, b, h, plant, top="b9bdba", bottom=False)
        if m.detail:
            for k in range(round(max(a, b)/2.4)):
                q = (k+.5)*2.4-max(a, b)/2
                m.column(x+(q if a > b else 0), y+(0 if a > b else q), ROOF+h,
                         .72, .14, "515a5e", 10)


def roof(m):
    """Lift overruns and regular rows of condensers on the white roof."""
    m.box(14, 1.7, ROOF, 8, 3.8, 3.9, "cbc7bd", top="dfdfda", bottom=False)
    m.box(24, 1.6, ROOF, 4.2, 8.6, 4, "cbc7bd", top="dfdfda", bottom=False)
    unit = metal("9ba2a3")
    spots = [(x, y) for y in (11.2, 5.6) for x in (-9, -4.6, -.2, 4.2, 30.8, 35.2)]
    spots += [(x, 11.2) for x in (8.6, 13, 17.4, 21.8, 26.2)]
    spots += [(x, -3.4) for x in (-9, -4.6, -.2, 4.2, 30.8, 35.2)]
    spots += [(x, y) for y in (-9.5, -15.2) for x in (20, 24.6, 29.2, 33.8)]
    for x, y in spots:
        if m.detail:
            for s in (-1, 0, 1):
                m.box(x, y+s*1.12, ROOF, .95, .9, 1.05, unit, top="636b6e", bottom=False)
        else:
            m.box(x, y, ROOF, .95, 3.14, 1.05, unit, top="7c8385", bottom=False)


def build(m):
    podium(m)
    tower(m)
    garden(m)
    crown(m)
    roof(m)
