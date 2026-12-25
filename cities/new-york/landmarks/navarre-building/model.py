"""Navarre Building, Seventh Avenue and West 38th Street.

Local east faces Seventh Avenue and local north faces 38th Street. The south
and west sides are party walls until the tower clears its lower neighbor.
"""
from art import ashlar, brass, brick, glass, metal, window

PLACE = dict(name="Navarre Building", at=[-73.98928664, 40.75344775],
             angle=-29, group="building", view=[0, 0, 78, 17.5, 55, -80],
             detail=110, replace=[[0, 0, 27, 29]])

# Survey outlines, on the same grid as the generated neighbors.
WEST = [(-17.2, -12.2), (-10.9, -12.2), (-10.9, -19.3)]
BASE = [(18.2, -19.3), (18.2, 17.8), (-17.2, 17.8)] + WEST
EAST = [(15.4, -19.3), (15.4, -14.1), (17.3, -14.1), (17.3, 4.3), (15.4, 4.3)]
TERRACE = EAST + [(15.4, 14.9), (-17.2, 14.9)] + WEST
SHAFT = EAST + [(15.4, 9.5), (8.7, 9.5), (8.7, 11.2), (-10.8, 11.2),
                (-10.8, 9.5), (-17.2, 9.5)] + WEST
SHOULDER = [(8.7, -19.3), (8.7, -16.4), (11, -14.1), (17.3, -14.1),
            (17.3, 4.3), (11, 4.3), (8.7, 6.6), (8.7, 11.2), (-10.8, 11.2),
            (-10.8, 7), (-13.5, 4.3), (-17.2, 4.3)] + WEST
NECK = [(15.4 if x == 17.3 else x, 9.5 if y == 11.2 else y) for x, y in SHOULDER]
CROWN = [(-8, -16.6), (6, -16.6), (6, -14), (8.6, -11), (12.3, -11),
         (12.3, 1.4), (8.6, 1.4), (6, 4), (6, 6.4), (-8, 6.4), (-8, 4),
         (-10.7, 1.4), (-14.4, 1.4), (-14.4, -11), (-10.7, -11), (-8, -14)]

BUFF = brick("d8bf9c")
RIB = ashlar("e6d2b2")
SPANDREL = brick("bfa27f")
TRIM = ashlar("eadabd")
GRANITE = ashlar("a87f69")
PIER = ashlar("b88e76")
LEDGE = "715a4a"
BRONZE = metal("4c3b35")
RUST = metal("744a3b")
GOLD = brass("b8924f")
ROOF = "77716a"
PANE = glass("394654")
LIGHT = window("64707a")

# Window groups by facade: centre on the street axis, number of windows.
BAYS = {
    "east": [(-16.7, 2), (-11.8, 2), (-4.9, 4), (2, 2), (6.8, 2), (11.9, 2), (16.2, 1)],
    "north": [(16.7, 1), (12, 3), (5.5, 3), (-1, 3), (-7.5, 3), (-14, 3)],
    "tower": [(12.05, 2), (5.5, 3), (-1, 3), (-7.5, 3), (-14, 2)],
    "west": [(-15.7, 2), (-9.7, 2), (-4.6, 4), (.9, 2), (6.9, 2)],
}
PITCH = 2.08
FOOT = 22.6     # top of the five-story granite base
LIP = .9        # parapet above each terrace


def storeys(z, top, count):
    return [z+(top-z)*i/count for i in range(count)]


FLOORS = (storeys(FOOT, 61.5, 11) + storeys(61.5, 137.8, 21) +
          storeys(137.8, 144.8, 2) + storeys(144.8, 154.9, 3))


def occupied(side, column, floor):
    return (floor*31 + side*19 + column*43 + floor*column*7) % 29 < 4


def upper(m, wall, side, name, z, deck, top):
    """Paired and grouped sash windows, tied into tall narrow ribs."""
    horizontal = abs(wall.cs) > .5
    start = wall.a[0 if horizontal else 1]
    sign = wall.cs if horizontal else wall.sn
    column = 0
    for centre, count in BAYS[name]:
        spots = []
        for i in range(count):
            s = (centre+(i-(count-1)/2)*PITCH-start)*sign
            column += 1
            if .85 <= s <= wall.length-.85:
                spots.append((s, column))
        if not spots:
            continue
        if not m.detail:
            distant(wall, side, spots, z, top)
            continue
        for s, k in spots:
            wall.panel(s, z, 1.24, deck-z, SPANDREL, .045)
            for floor, level in enumerate(FLOORS):
                sill = level+.85
                if sill < z or sill+2.05 > top-.4:
                    continue
                wall.panel(s, sill, 1.24, 2.05,
                           LIGHT if occupied(side, k, floor) else PANE, .10)
                wall.panel(s, sill+1.02, 1.24, .1, BRONZE, .14)
        low, high = min(s for s, _ in spots), max(s for s, _ in spots)
        for i in range(len(spots)+1):
            s = low-PITCH/2+i*PITCH
            s += .2 if i == 0 else -.2 if i == len(spots) else 0
            if .15 < s < wall.length-.15:
                m.box(*wall.xy(s, .1), z, .3, .2, deck-z, RIB,
                      wall.angle, bottom=False)
        if z == FOOT:
            wall.box((low+high)/2, FOOT+.1, high-low+2, .8, .6, LEDGE, .3)


def distant(wall, side, spots, z, top):
    """Pair neighboring dark panes at equal glass area. Lit rooms stay single."""
    for floor, level in enumerate(FLOORS):
        sill = level+.85
        if sill < z or sill+2.05 > top-.4:
            continue
        i = 0
        while i < len(spots):
            s, k = spots[i]
            if occupied(side, k, floor):
                wall.panel(s, sill, 1.24, 2.05, LIGHT, .1)
            elif i+1 < len(spots) and not occupied(side, spots[i+1][1], floor):
                wall.panel((s+spots[i+1][0])/2, sill, 2.48, 2.05, PANE, .1)
                i += 1
            else:
                wall.panel(s, sill, 1.24, 2.05, PANE, .1)
            i += 1


def corner(m, wall, side, z, deck, top):
    """A single window line between pleats on each cut corner."""
    s = wall.length/2
    for floor, level in enumerate(FLOORS):
        sill = level+.85
        if sill >= z and sill+2.05 <= top-.4:
            wall.panel(s, sill, 1.05, 2.05,
                       LIGHT if occupied(side, 1, floor) else PANE, .1)
    if m.detail:
        for offset in (-1.15, -.8, .8, 1.15):
            wall.box(s+offset, z, .2, .22, deck-z, RIB, .1)


def exposed(ring, above):
    """Edges of a terrace that are not continued by the next tier."""
    for i, a in enumerate(ring):
        b = ring[(i+1) % len(ring)]
        length = ((b[0]-a[0])**2+(b[1]-a[1])**2)**.5
        ux, uy = (b[0]-a[0])/length, (b[1]-a[1])/length
        spans = [(0, length)]
        for j, c in enumerate(above):
            d = above[(j+1) % len(above)]
            if any(abs((p[0]-a[0])*uy-(p[1]-a[1])*ux) > .03 for p in (c, d)):
                continue
            lo, hi = sorted((p[0]-a[0])*ux+(p[1]-a[1])*uy for p in (c, d))
            spans = [part for u, v in spans
                     for part in ((u, min(v, lo)), (max(u, hi), v)) if part[1]-part[0] > .05]
        for u, v in spans:
            yield (a[0]+ux*u, a[1]+uy*u), (a[0]+ux*v, a[1]+uy*v)


def parapet(m, ring, above, deck, top, thick=.45, caps=True):
    for a, b in exposed(ring, above):
        wall = m.wall(a, b)
        m.box(*wall.xy(wall.length/2, -thick/2), deck, wall.length, thick,
              top-deck, BUFF, wall.angle, top=TRIM, bottom=False)
        if m.detail and wall.length > 1:
            wall.panel(wall.length/2, top-.34, wall.length, .34, TRIM, .04)
        if m.detail and caps and wall.length > 5:
            count = round(wall.length/6.4)
            for i in range(count+1):
                s = .4+(wall.length-.8)*i/count
                wall.box(s, top-.7, .6, .5, .95, TRIM, -.12)


def street(m, wall, north):
    """Granite piers, tripartite windows and the documented ground-floor uses."""
    centres = ([(16.6, 1.5)] + [(x, 4.7) for x in (12, 5.5, -1, -7.5, -14)] if north else
               [(-16.7, 3.2), (-11.8, 3.5), (-7.15, 3.2), (-2.7, 3.2),
                (2, 3.5), (6.8, 3.5), (11.9, 3.7), (16.1, 1.8)])
    for i, (centre, width) in enumerate(centres):
        s = 18.2-centre if north else centre+19.3
        wall.panel(s, 6, width, 12.4, RUST, .05)
        for j, (sill, height) in enumerate(((6.4, 4.5), (11.9, 2.7), (15.6, 2.7), (19.3, 2.6))):
            lit = (i*7+j*5+(3 if north else 0)) % 11 < 2
            wall.panel(s, sill, width-.2, height, LIGHT if lit else PANE, .1)
            if m.detail:
                if width > 2:
                    for offset in (-.27, .27):
                        wall.panel(s+offset*width, sill, .13, height, BRONZE, .15)
                if j == 0:
                    wall.panel(s, sill+3.1, width-.2, .13, BRONZE, .16)
        if m.detail:
            wall.panel(s, 18.45, width*.5, .55, PIER, .09)
        # Ground floor. Shops on the avenue, mostly blank granite on 38th.
        if north:
            if i in (1, 2):
                wall.panel(s, .9, 5, 2.9, metal("b9bbb9"), .05)
                wall.panel(s, 1.1, 4.7, 2.5, LIGHT if i == 1 else PANE, .1)
            elif i > 3:
                wall.panel(s, .1, 4.3, 4.4, BRONZE, .05)
                if i == 4:
                    wall.panel(s, .5, 3.9, 3.2, PANE, .1)
        elif i in (1, 3):
            tall = 5.7 if i == 3 else 4.9
            wall.panel(s, .1, width, tall, GOLD, .06)
            wall.panel(s, .2, width-1, 3, LIGHT, .12)
            if m.detail:
                wall.panel(s, .2, .14, 3, GOLD, .17)
                wall.box(s, 3.35, width, .5, .3, GOLD, .2)
                for offset in (-.3, 0, .3):
                    wall.panel(s+offset*width, 3.9, width*.2, tall-4.2, BRONZE, .11)
        else:
            wall.panel(s, .1, width+.3, 5.7, BRONZE, .05)
            wall.panel(s, .45, width, 3.7, LIGHT if i in (2, 6) else PANE, .1)
    if m.detail:
        marks = sorted((18.2-c if north else c+19.3, w) for c, w in centres)
        edges = [(0, marks[0][0]-marks[0][1]/2)] + [
            (s+w/2, t-v/2) for (s, w), (t, v) in zip(marks, marks[1:])] + [
            (marks[-1][0]+marks[-1][1]/2, wall.length)]
        for lo, hi in edges:
            width = min(1.3, hi-lo-.12)
            if width > .25:
                s = (lo+hi)/2
                wall.box(s, 0, width, .3, 20.6, PIER, .1)
                wall.box(s, 20.6, width*.62, .24, 1.5, PIER, .08)
                wall.box(s, 22.1, width*.3, .18, 1, PIER, .06)


def crown(m, deck, top):
    """Tall top-floor lights between pleated piers that break the parapet."""
    for side, wall in enumerate(m.walls(CROWN)):
        s = wall.length/2
        if wall.length > 10:
            for i in range(4):
                x = s+(i-1.5)*2.45
                lit = (side+i) % 7 == 2
                wall.panel(x, 155.9, 1.05, 5.5, LIGHT if lit else PANE, .1)
                if m.detail:
                    wall.panel(x, 158.4, 1.05, .35, BRONZE, .15)
                    # A stepped frieze stands in for the cast ornament.
                    for w, z, h in ((1.4, 161.8, .4), (.95, 162.4, .7), (.45, 163.3, .8)):
                        wall.panel(x, z, w, h, SPANDREL, .08)
            for i in range(5):
                x = s+(i-2)*2.45
                wall.box(x, 154, .62, .5, 12.3 if i in (0, 4) else 11.4, RIB, .2)
                if m.detail:
                    wall.box(x, 154, .24, .3, 12.7 if i in (0, 4) else 11.7, TRIM, .5)
        elif 3.4 < wall.length < 4.5 and abs(wall.cs) > .1 and abs(wall.sn) > .1:
            wall.panel(s, 155.9, .85, 5.5, PANE, .1)
            if m.detail:
                for offset in (-1.05, -.7, .7, 1.05):
                    wall.box(s+offset, 154, .2, .24, 9.6, RIB, .1)
    parapet(m, CROWN, [], deck, top, .55, False)


def cooling(m, deck):
    """Ribbed cooling-tower house rising above the crown, with one round fan."""
    x, y, size, top = -1, -5, 6.6, 169
    m.box(x, y, deck, size, size, top-deck, metal("a89a84"), top="5d5750", bottom=False)
    m.column(x, y, top, 2.65, .75, metal("6d5648"), 16, cap="2f3133")
    if m.detail:
        for wall in m.walls([(x-size/2, y-size/2), (x+size/2, y-size/2),
                             (x+size/2, y+size/2), (x-size/2, y+size/2)]):
            for i in range(9):
                wall.panel(.45+i*(size-.9)/8, deck+.2, .24, top-deck-.5, metal("7b6d5c"), .05)
        for i in range(4):
            m.box(x, y, top+.78, 5, .12, .08, metal("a7a19a"), i*.7854, bottom=False)


def build(m):
    tiers = [(BASE, 61.5), (TERRACE, 70.5), (SHAFT, 137.8),
             (SHOULDER, 144.8), (NECK, 154.9)]
    m.prism(BASE, 0, FOOT, GRANITE, cap=False)
    street(m, m.walls(BASE)[0], False)
    street(m, m.walls(BASE)[1], True)
    z = FOOT
    for i, (ring, top) in enumerate(tiers):
        deck = top-LIP
        above = tiers[i+1][0] if i < 4 else CROWN
        m.prism(ring, z, deck, BUFF, cap=ROOF)
        parapet(m, ring, above, deck, top)
        for side, wall in enumerate(m.walls(ring)):
            if wall.length < 2.4:
                continue
            east, north = wall.sn, -wall.cs
            party = east < -.5 or north < -.5
            if party and top < 71:
                continue
            if min(abs(east), abs(north)) > .1:
                corner(m, wall, side, z, deck, top)
                continue
            name = ("east" if east > .5 else "west" if east < -.5 else
                    "north" if north > .5 and i < 2 else "tower")
            code = {"east": 1, "north": 2, "west": 3, "tower": 5}[name]
            upper(m, wall, code, name, z, deck, top)
        z = deck
    m.prism(CROWN, z, 163.2, BUFF, cap="4d4a47")
    crown(m, 163.2, 165.7)
    cooling(m, 163.2)
