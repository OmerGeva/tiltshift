"""JW Marriott Austin · Austin, Texas."""
from art import (
    ashlar, clear_glass, curtain, glass, metal, mirror, pavers, rectangle, washed, water,
    window,
)
from architecture import facade

PLACE = {'name': 'JW Marriott Austin',
 'at': [-97.74334404, 30.26457173],
 'angle': -17.88,
 'group': 'building',
 'order': 90,
 'view': [9, -4, 50, 17.62, 48, 54],
 'detail': 67,
 'replace': [[3.24, -5.61, 3, 3]],
 'anchor': [39, 1, 124.51]}

CONCRETE = "d5d0c5"
PALE = "e2ddd2"
STONE = ashlar("dccfb4")
COPPER = metal("7a4a3c")
RUST = "6f4136"
TRELLIS = "5a3b37"
DARK = "39424a"
PANE = glass("4a6d86")
ROOM = window("6d8494")
RIBBON = curtain("4c768e")

# Outer faces, from the 2017 returns.
WEST, EAST, SOUTH, NORTH = 31.4, 52.2, -43.4, 39.4
ROOF = 114.1


def occupied(i, j, seed, share=17):
    """The same scattered rooms at both detail levels."""
    return (i*37+j*61+i*j*13+seed*29) % 100 < share


def slab(m, x0, x1, y0, y1, z, top, paint, cap=None, under=False):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, paint, top=cap, bottom=under)


def rooms(m, w, s0, s1, z, top, bays, floors, wide, tall, seed, share=17):
    """Dark glazing behind a frame, with individual lit rooms."""
    w.panel((s0+s1)/2, z, s1-s0, top-z, PANE, .05)
    step, h = (s1-s0)/bays, (top-z)/floors
    for i in range(bays):
        for j in range(floors):
            if occupied(i, j, seed, share):
                w.panel(s0+step*(i+.5), z+h*(j+.5)-tall/2, wide, tall, ROOM, .1)


def street(m):
    """Recessed storefronts, timber screens and the long porte-cochere."""
    lobby = [(-49.6,-39.5),(27,-39.5),(27,-37.4),(51.1,-37.4),(51.1,39.3),
             (42.7,39.3),(42.7,45.5),(3.7,45.5),(3.7,20.9),(-49.6,20.9)]
    m.prism(lobby, -3.4, 9.2, "5a4f4a", CONCRETE)
    for i, w in enumerate(m.walls(lobby)):
        if w.length < 5:
            continue
        n = max(1, round(w.length/5.2))
        step = w.length/n
        for j in range(n):
            s = step*(j+.5)
            for k, (z, h) in enumerate(((.35, 3.6), (4.75, 3.7))):
                lit = occupied(j, k+i, 5, 58 if k == 0 else 34)
                w.panel(s, z, step-.75, h, ROOM if lit else PANE, .08)
            if m.detail:
                w.panel(s, .35, .13, 8.1, DARK, .13)
    # The hotel's Congress frontage meets the pavement at its north end.
    slab(m, -51.2, -49.4, 5.4, 21.4, -3.4, 9.2, CONCRETE)
    # Timber underside of the overhanging podium.
    for x0, x1, y0, y1 in ((-51.2,28.6,-43.3,-39.5), (-51.2,-49.6,-39.5,5.4)):
        m.quad((x0,y1,9.17),(x1,y1,9.17),(x1,y0,9.17),(x0,y0,9.17), washed("94603d"))
    # Limestone piers beside the drive.
    for j in range(6):
        m.box(-30+j*10.6, -42, -.6, 1.5, 1.5, 9.8, STONE, bottom=False)
    slab(m, -36, -29, -42.4, -39.4, -.6, 9.2, STONE)
    # Low steel canopy around the corner bar and north along Congress.
    slab(m, -54.5, -49.6, -40, 11, 3.55, 3.85, DARK, under=True)
    slab(m, -50, -36, -44.2, -40, 3.55, 3.85, DARK, under=True)
    if m.detail:
        for j in range(9):
            m.box(-54.2, -39.7+j*6.2, -.5, .22, .22, 4.05, DARK, bottom=False)
        for j in range(4):
            m.box(-49.7+j*4.4, -43.9, -.5, .22, .22, 4.05, DARK, bottom=False)
        west, south = m.wall((-54.5,11),(-54.5,-40)), m.wall((-50,-44.2),(-36,-44.2))
        for w, n in ((west, 7), (south, 3)):
            for j in range(n):
                w.panel(w.length*(j+.5)/n, 2.65, w.length/n-1.4, .9, "a8683d", .05)
        for j in range(6):
            m.light(-52.4, -38+j*8.4, 3.3, 4.4, "ffbd76", True)
        for j in range(5):
            m.light(-24+j*11, -41.4, 8.7, 6, "ffbd76", True)
    # Pale glass over the arrival drive on Second Street.
    m.quad((-26.4,-48.1,9.32),(23,-48.1,9.32),(23,-43.4,9.32),(-26.4,-43.4,9.32),
           clear_glass("a6dcd1"))
    slab(m, -26.4, 23, -48.2, -47.95, 9.05, 9.4, DARK)
    for j in range(17 if m.detail else 4):
        x = -26.3+49.2*j/(16 if m.detail else 3)
        m.box(x, -45.8, 9.38, .16, 4.8, .26, DARK)


def podium(m):
    """Shifted concrete panels between ribbon glazing and the glass pool level."""
    plan = [(-51.2,-43.3),(28.6,-43.3),(28.6,-37),(WEST,-37),(WEST,21.4),(-51.2,21.4)]
    m.prism(plan, 9.2, 27.4, CONCRETE, pavers("cfc5b4"))
    south = m.wall((-51.2,-43.3),(28.6,-43.3))
    west = m.wall((-51.2,21.4),(-51.2,-43.3))
    east = m.wall((28.6,-43.3),(28.6,-37))
    a, b = south.length, west.length
    # Middle ribbon wraps the Congress and Second corner.
    south.panel(29, 11.7, 58, 3.9, RIBBON, .06)
    west.panel(b-21.4, 11.7, 42.8, 3.9, RIBBON, .06)
    # Pool level.
    south.panel(a/2, 22.5, a, 4.7, RIBBON, .06)
    west.panel(b-14.6, 22.5, 29.2, 4.7, RIBBON, .06)
    east.panel(3.15, 22.5, 6.3, 4.7, RIBBON, .06)
    for w, s0, n, step in ((south, 0, 9, a/9), (west, b-29.2, 3, 29.2/3)):
        for j in range(n+1):
            w.box(min(max(s0+j*step, .16), w.length-.16), 22.5, .32, .3, 4.8, "b9c1c4", .15)
        w.box(s0+n*step/2, 27.15, n*step, .4, .5, DARK, .1)
    # Louvres at the corner, copper cladding at the north end.
    louvre = metal("4b3b38")
    south.panel(5.4, 18.7, 10.8, 3, louvre, .3)
    west.panel(b-4, 18.7, 8, 3, louvre, .3)
    west.panel(4.2, -.5, 8.4, 22.1, COPPER, .16)
    west.panel(15, 19.3, 13.2, 2.3, COPPER, .16)
    west.panel(15, 16.7, 13.2, 2.6, louvre, .16)
    west.panel(b-17.5, 21.6, 9, .9, RUST, .2)
    south.panel(a-4.7, 20.9, 9.4, 1.6, RUST, .2)
    # The stair behind clear glass.
    for j in range(3):
        w = m.wall((-49.6,5.3),(-49.6,-1.2))
        w.panel(3.2, .3+j*3, 5.8, 2.6, ROOM, .16)
    if m.detail:
        for w, s0, s1, seed in ((south, 11.3, a-9.8, 1), (west, 22.4, b-8.4, 4)):
            n = round((s1-s0)/5.8)
            step = (s1-s0)/n
            for j in range(n):
                k = (j*5+seed) % 4
                s = s0+step*(j+.5)
                q = (j*j+seed) % 5
                w.box(s, 15.85, step-.1, .24+.08*k, 2.9+.3*(q % 3),
                      ("d8d3c9", CONCRETE, "d2cdc3")[q % 3], .12)
                if q != 2:
                    w.box(s+.8*(q-2)/2, 19.2+.35*(k % 2), step*1.12, .3+.08*q, 2.7,
                          (CONCRETE, "d9d5cb")[k % 2], .12)
        for w, s0, s1 in ((south, 0, 58), (west, b-42.8, b)):
            n = round((s1-s0)/2.4)
            for j in range(1, n):
                w.panel(s0+(s1-s0)*j/n, 11.7, .13, 3.9, DARK, .11)
        for w, s0, s1 in ((south, 0, a), (west, b-29.2, b)):
            n = round((s1-s0)/2.2)
            for j in range(1, n):
                w.panel(s0+(s1-s0)*j/n, 22.5, .1, 4.7, DARK, .1)
            w.panel((s0+s1)/2, 24.8, s1-s0, .1, DARK, .1)
        for j in range(1, 9):
            west.panel(j*.93, -.5, .1, 22.1, "5f3027", .2)
        for j in range(5):
            south.panel(5.4, 18.95+j*.56, 10.8, .15, "2c2625", .34)
            west.panel(b-4, 18.95+j*.56, 8, .15, "2c2625", .34)


def trellis(m):
    """Steel pergola past the pool edge, turned down to the pavement at the east."""
    for y in ((-47.2, -45.3, -43.7) if m.detail else (-47.2, -43.7)):
        slab(m, -51.2, 29.2, y-.17, y+.17, 28, 28.5, TRELLIS, under=True)
    n = 24 if m.detail else 6
    for j in range(n+1):
        m.box(-51+80*j/n, -45.45, 28.1, .24, 3.5, .3, TRELLIS)
    for x, y in ((26.9,-47.2),(29,-47.2),(29,-44.6)):
        m.box(x, y, -.6, .42, .42, 28.7, TRELLIS, bottom=False)
    for j in range(4):
        z = 5.4+j*6
        slab(m, 26.7, 29.2, -47.4, -44.4, z, z+.4, TRELLIS, under=True)
        if m.detail:
            slab(m, 27, 28.9, -47.1, -45, z+.4, z+1.1, "5c7850")


def pool_deck(m):
    """South-side pool, raised terrace, copper shade frames and conference roof."""
    x0, x1, y0, y1, z = -39.4, WEST, -43, -30.6, 28.6
    deck = [(x0,y0),(28.4,y0),(28.4,-37),(x1,-37),(x1,y1),(x0,y1)]
    pool = [(-15.6,-38),(-11.5,-38),(-11.5,-39.4),(6.2,-39.4),(6.2,-34),(-15.6,-34)]
    m.sides(deck, 27.4, deck, z, "c4baa9")
    m.cap(deck, z, pavers("d3c5b1"), holes=(pool[::-1],))
    m.sides(pool[::-1], 28.2, pool[::-1], z, "a8dbe0")
    m.cap(pool, 28.25, water("4fb9d2"))
    m.quad((-.4,-39.2,28.34),(6,-39.2,28.34),(6,-36.2,28.34),(-.4,-36.2,28.34), water("a4e0e2"))
    m.light(-5, -36.7, 29, 13, "7cdeec")
    slab(m, -24, 27.6, -42.9, -41.7, z, 29.3, "9a8f80", "5c7850")
    slab(m, 8.2, 28, -40, -38.2, z, 29.1, "9a8f80", "5c7850")
    slab(m, -50.9, -50, -40, 15, 27.4, 28.2, "a89d8c", "5c7850")
    for x, y, h in ((10,-38.9,4.4),(15.5,-39.2,3.8),(21,-38.8,4.2),(-37,-38.6,4.3),
                    (-31.5,-39,3.9),(-26.5,-38.4,4.5)):
        m.tree(x, y, z, h, "oak")
    slab(m, -51, 3.4, 17.6, 21.3, 27.4, 29.3, CONCRETE, "d9d6ce")
    # Conference level.
    hall = rectangle((-35.6+WEST)/2, -6.6, WEST+35.6, 48)
    m.prism(hall, 27.4, 33, "d9cfbd", "e6e6e2")
    walls = m.walls(hall)
    for w, first, n in ((walls[0], 1, 9), (walls[3], 2, 7)):
        step = w.length/n
        for j in range(n):
            lit = occupied(j, first, 3, 45)
            w.panel(step*(j+.5), 28.65, step-1.9, 2.9, ROOM if lit else PANE, .07)
    # White membrane breaks into grey toward the tower.
    slab(m, 4, WEST-.1, -30.2, 17, 33, 33.12, "bfc3c5")
    if m.detail:
        for i in range(10):
            for j in range(12):
                x, y = -33.2+i*6.1, -28.4+j*3.9
                k = (i*7+j*11+i*j*3) % 13
                if k < (2 if i < 4 else 5 if i < 7 else 2):
                    high = x > 2.5
                    slab(m, x, x+2.4+(k % 2)*1.6, y, y+2.2, 33.12 if high else 33,
                         33.24 if high else 33.12, "e6e6e2" if high else "b3b8bb")
    # Open copper frames shade the terrace and poolside doors.
    slab(m, -39.5, -38.3, -33.9, 17.4, 32.2, 32.95, COPPER, under=True)
    slab(m, -38.3, WEST, -34.2, -33, 32.2, 32.95, COPPER, under=True)
    for j in range(8):
        y = -29.2+j*6.5
        slab(m, -38.3, -35.6, y, y+2.6, 32.3, 32.9, COPPER, under=True)
    for j in range(9):
        x = -33.4+j*7.4
        slab(m, x, x+2.9, -33, -30.6, 32.3, 32.9, COPPER, under=True)
    for x, y in ([(-38.9,-33.6+j*10) for j in range(6)] + [(-24+j*11,-33.6) for j in range(5)]):
        if m.detail:
            m.box(x, y, 27.4, .5, .5, 4.85, RUST, bottom=False)
    # Service volumes between the hall and the north wing.
    slab(m, 3.7, 13.6, 17.4, 25.2, 27.4, 38, PALE, "d7d7d2")
    slab(m, 13.6, WEST, 17.4, 25.2, 27.4, 34.7, PALE, "cfd0cc")
    if m.detail:
        for j in range(14):
            x = -16+j*1.75
            m.box(x, -32.2, z, .8, 1.9, .38, "f3efe4")
            m.box(x, -31.5, z+.38, .8, .5, .35, "fbf8ee")
        for j in range(7):
            y = -34+j*6.6
            m.box(-45.4, y, 27.4, 2.2, 1.1, .6, "66564c")
            m.column(-45.4, y+2.4, 27.4, .1, 2.7, DARK, 5)
            m.column(-45.4, y+2.4, 29.7, 1.5, .55, "6b5c55", 8, .1)
            m.light(-41, y, 30.4, 3.4, "ffbd76")
        for j in range(5):
            m.light(-18+j*11, -31.8, 31.8, 4.6, "ffbd76")


def north_wing(m):
    """Lower guest wing in pale stone, returning behind the tower to Third Street."""
    plan = [(3.7,25.2),(WEST,25.2),(WEST,NORTH),(42.8,NORTH),(42.8,45.7),(3.7,45.7)]
    m.prism(plan, 9.2, 78.1, PALE, "c8cac7")
    slab(m, 24.6, 42.8, 39.2, 45.7, 78.1, 79.9, PALE, "d2d3cf")
    slab(m, 24.6, WEST, 25.2, 39.2, 78.1, 79.9, PALE, "d2d3cf")
    slab(m, 3.7, 4.2, 25.2, 45.7, 78.1, 79.2, PALE)
    slab(m, 4.2, 24.6, 25.2, 25.7, 78.1, 79.2, PALE)
    slab(m, 4.2, 24.6, 45.2, 45.7, 78.1, 79.2, PALE)
    walls = m.walls(plan)
    for w, s0, s1, bays, z, seed in ((walls[4], 1.2, 37.9, 10, 11, 2),
                                    (walls[0], 1.2, 26.5, 7, 38.4, 6),
                                    (walls[5], 8.2, 12.4, 1, 11, 8)):
        floors = round((76.8-z)/3.3)
        step = (s1-s0)/bays
        h = (76.8-z)/floors
        for i in range(bays):
            s = s0+step*(i+.5)
            w.panel(s, z, min(2.3, step*.62), 76.8-z, PANE, .05)
            for j in range(floors):
                if occupied(i, j, seed):
                    w.panel(s, z+j*h+.55, min(2.3, step*.62), h-.8, ROOM, .1)
        if m.detail:
            for j in range(floors):
                w.panel((s0+s1)/2, z+j*h, s1-s0, .5, PALE, .15)
    # Corner volume overhanging the sidewalk at Third and Brazos.
    slab(m, 42.8, 52, NORTH, 45.6, 9.2, 35, STONE, "d9d8d1", under=True)


def tower(m):
    """Glass slab with a copper window grid toward Congress Avenue."""
    plan = [(WEST,SOUTH),(EAST,SOUTH),(EAST,NORTH),(WEST,NORTH)]
    facade(m, plan, 9.2, ROOF, mirror("2f5b78"), metal("557d94"), bay=3.45, pier=.13,
           floors=31, belt=.3, rail="456d85", cap="dfe0dd")
    south, east, north, west = m.walls(plan)
    south.panel(6.6, 9.2, 1.1, ROOF-9.2, "27424f", .2)
    # Four sloping concrete trusses under the projecting south end.
    for j in range(4):
        x = 34+j*5.2
        for s in (-1, 1):
            m.beam((x,-38,-.6), (x+s*1.9,-42.7,9.3), .42, CONCRETE, 5)
    m.quad((WEST,-37.4,9.15),(EAST,-37.4,9.15),(EAST,SOUTH,9.15),(WEST,SOUTH,9.15),
           washed("94603d"))
    # Pale base and copper blades along Brazos.
    east.box(62, 9, 41, .5, 4.6, PALE, .15)
    for j in range(4):
        m.box(51.7, -13+j*6.3, -.6, 1, 2.2, 9.6, RUST, bottom=False)
    if m.detail:
        # Fine pale fins, staggered in short runs across the Brazos face.
        h = (ROOF-9.2)/31
        for i in range(23):
            s = 3.4+i*3.45
            for j in range(3):
                k = (i*5+j*7) % 9
                low = 6+j*8+k % 5
                w = east.length
                if s < w-1 and low < 29:
                    east.panel(s, 9.2+h*low, .22, h*min(31-low, 3+k % 4), "d5e0e4", .22)
    # Copper grid. West wall runs from north to south.
    s0, s1, bays, floors = 21.5, 74.4, 16, 24
    z = 33
    rooms(m, west, s0, s1, z, ROOF, bays, floors, 2.05, 2.35, 1, 19)
    step, h = (s1-s0)/bays, (ROOF-z)/floors
    for i in range(bays+1):
        s = s0+step*i
        if m.detail:
            west.box(s, z, 1.14, .4, ROOF-z, COPPER, .2)
        else:
            west.panel(s, z, 1.14, ROOF-z, COPPER, .4)
    for j in range(floors+1):
        west.panel((s0+s1)/2, z+h*j-(.45 if j else 0), s1-s0, .9 if 0 < j < floors else .45,
                   COPPER, .27)
    west.panel((s0+s1)/2, 27.5, s1-s0, 5.5, PANE, .1)
    # Copper pylon at the north end.
    slab(m, 29.2, 34, 25.2, 35.6, 34, 124.6, COPPER, RUST)
    if m.detail:
        w = m.wall((29.2,35.6),(29.2,25.2))
        for j in range(1, 7):
            w.panel(w.length*j/7, 34, .13, 90.2, "633127", .05)


def crown(m):
    """Set-back plant rooms, with an open steel frame on the south and east."""
    dark = glass("33424f")
    slab(m, 31.8, 46.3, -20.8, 17.9, ROOF, 124.1, dark, "e8e9e6")
    slab(m, 31.8, 47.2, 17.9, 35.8, ROOF, 123.4, dark, "e8e9e6")
    if m.detail:
        for j in range(1, 5):
            y = -20.8+38.7*j/5
            slab(m, 31.9, 46.2, y-.14, y+.14, 124.1, 124.3, "8b959b")
        m.box(38.4, 28, 123.4, .9, 4.6, .8, "aab1b4")
        for w in m.walls([(31.8,-20.8),(47.2,-20.8),(47.2,35.8),(31.8,35.8)])[1:2]:
            for j in range(1, 14):
                w.panel(w.length*j/14, ROOF, .13, 9.2, "51616d", .06)
    # Frame edge, with copper only on its outer fascia.
    white = "e3e4e0"
    slab(m, 51.5, 52.4, -34.9, 17.9, 123.4, 124.4, RUST, white, under=True)
    slab(m, 31.4, 51.5, -34.9, -34, 123.4, 124.4, RUST, white, under=True)
    slab(m, 46.3, 51.5, 17, 17.9, 123.4, 124.4, RUST, white, under=True)
    for j in range(1, 12):
        y = -34.5+j*4.33
        slab(m, 46.3 if y > -21 else 32.2, 51.5, y-.5, y+.5, 123.55, 124.2, white, under=True)
    for x in (38.8, 45.8):
        slab(m, x-.4, x+.4, -34, -20.8, 123.5, 124.15, white, under=True)
    for y in (-34.4, -21.3):
        m.box(51.9, y, ROOF, .4, .4, 9.4, DARK, bottom=False)
    # The copper grid continues above the roof. Sky shows through its south end.
    bays, step = 16, 52.9/16
    for i in range(bays+1):
        if m.detail or i > 10:
            m.box(31.4, 17.9-step*i, ROOF, .6, 1.1, 10.3, COPPER, bottom=False)
        else:
            m.wall((31.4,18),(31.4,-35)).panel(.1+step*i, ROOF, 1.1, 10.3, COPPER, .32)
    for z, h in ((ROOF, .6), (117.5, .7), (120.9, .7), (123.6, .8)):
        slab(m, 31.15, 31.65, -35, 18, z, z+h, COPPER, under=True)
    # Low parapet around the uncovered roof edges.
    slab(m, WEST, EAST, SOUTH, SOUTH+.4, ROOF, 114.9, white)
    slab(m, EAST-.4, EAST, SOUTH, NORTH, ROOF, 114.9, white)
    slab(m, WEST, EAST, NORTH-.4, NORTH, ROOF, 114.9, white)


def build(m):
    street(m)
    podium(m)
    trellis(m)
    pool_deck(m)
    north_wing(m)
    tower(m)
    crown(m)
