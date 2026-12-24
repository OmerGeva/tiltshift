"""Red brick office tiers with stone courses and glazed prow corners on Myrtle Avenue."""
from zlib import crc32

from art import ashlar, brick, curtain, glass, metal, warm, window

PLACE = dict(name="115 Myrtle Avenue", at=[-73.9845058, 40.6940166], angle=0,
             group="tower", detail=84, view=[0, 0, 46, 17.75, 57, -66],
             anchor=[0, 2, 99], replace=[[0, 0, 9, 9]])

BRICK = brick("9a5f4e")
DARK = brick("74403a")
STONE = ashlar("b9b3a6")
GRAVEL = "c9bda8"
STEEL = metal("a9b3b8")
PRISM = curtain("6f97ad")
PANES = [glass("4c6373"), glass("576f7f"), glass("445a69")]
ROOMS = [window("8197a0"), warm("80909a")]

# Survey outlines, counterclockwise from the southwest corner of the wing.
WING = [(-45.1, -17.8), (-12.7, -19.4)]
BACK = [(-16.7, 21.1), (-16.8, 15.7), (-43.3, 17.1)]
SITE = [(-45.2, -24), (-4.9, -24.4), (-4.9, -19.5), (48.4, -20.1),
        (53.6, -13.8), (40.7, 20.4), (-16.7, 21.1), (-44.7, 21.4)]
PODIUM = WING + [(-12.6, -17.5), (-4.9, -17.6)] + SITE[2:6] + BACK
MIDDLE = WING + [(-12.3, -11.2), (45.4, -14.1), (46.3, -13.1), (33.4, 20.5)] + BACK
UPPER = WING + [(-12.1, -6.4), (38.8, -9.03), (39.65, -7.9), (29, 20.6)] + BACK
CROWN = [(-19.2, -1.9), (34.3, -4.6), (24.8, 20.6), (-16.7, 21.1), (-16.8, 9.4), (-19.1, 9.4)]
WELL = [(-44.5, -11.4), (-16.1, -12.8), (-15.6, -2.1), (-19.2, -1.9), (-19.1, 9.4), (-43.3, 10.7)]


def occupied(col, floor, side):
    """Tenants light short runs of rooms, on both levels of detail."""
    return crc32(f"{col//2}/{floor}/{side}".encode()) % 100 < 15


def storey(m, w, side, floor, z, h, bay, left=.5, right=.5, sill=1.2, head=.85, bars=False):
    """One row of punched windows between the stone courses."""
    length = w.length-left-right
    n = max(1, round(length/bay))
    step = length/n
    wide = step*.62
    for i in range(n):
        s = left+step*(i+.5)
        if occupied(i, floor, side):
            pane = ROOMS[(i//2+floor) % 2]
        else:
            pane = PANES[(i*5+floor*3+side) % 3]
        w.panel(s, z+sill, wide, h-sill-head, pane, .05)
        if m.detail:
            w.panel(s, z+.44, wide, sill-.44, DARK, .05)
            w.panel(s, z+h-head, wide+.24, .2, STONE, .1)
            if bars:
                for k in range(3):
                    w.panel(s, z+.56+k*.31, wide, .13, STONE, .11)
    w.panel(w.length/2, z, w.length, .42, STONE, .09)


def prow(m, w, s, width, z, top, floors):
    """Continuous corner glazing, crossed by slim metal rails."""
    w.panel(s, z, width, top-z, PRISM, .16)
    h = (top-z)/floors
    for j in range(floors):
        w.panel(s, z+j*h, width, .3, STEEL, .2)
        if m.detail:
            w.panel(s, z+j*h+1.1, width, .1, STEEL, .2)
    if m.detail and width > 2:
        n = max(2, round(width/1.7))
        for i in range(n+1):
            w.panel(s-width/2+.05+(width-.1)*i/n, z, .1, top-z, STEEL, .22)


def coping(m, ring, top, height, skip=()):
    for i, w in enumerate(m.walls(ring)):
        if i not in skip:
            w.panel(w.length/2, top-height, w.length, height, STONE, .24)


def parapet(m, ring, z, sides):
    """Low rail set inside the exposed roof edge."""
    for i, w in enumerate(m.walls(ring)):
        if i in sides:
            w.box(w.length/2, z, w.length-.5, .3, .75, STONE, -.3)


def shaft(m, ring, z, top, floors, sides):
    """Sides map wall index to the glazed width at its start and end."""
    m.prism(ring, z, top, BRICK, GRAVEL)
    h = (top-z)/floors
    for i, w in enumerate(m.walls(ring)):
        if i not in sides:
            continue
        a, b = sides[i]
        if a and a >= w.length:
            prow(m, w, w.length/2, w.length, z, top, floors)
            continue
        if a:
            prow(m, w, a/2, a, z, top, floors)
        if b:
            prow(m, w, w.length-b/2, b, z, top, floors)
        for j in range(floors):
            if i == 5 and z+j*h < 34.7:
                continue  # The neighbour covers this party wall.
            storey(m, w, i, j+round(z/4), z+j*h, h, 3.05, a or .5, b or .5)


def street(m):
    """Stone piers and tall shopfronts, with a deeper lobby bay on the plaza."""
    for i, w in enumerate(m.walls(SITE)):
        if i == 5:
            continue
        n = max(1, round(w.length/5.1))
        step = w.length/n
        for j in range(n):
            s = step*(j+.5)
            lobby = (i == 7 and 3 <= j <= 5) or (i == 0 and j in (3, 4)) or (i == 2 and j in (1, 6))
            w.panel(s, .3, step*.74, 5.2, warm("7f8d8d") if lobby else glass("4a6a70"), .06)
            if m.detail:
                w.panel(s, 4, step*.74, .2, STEEL, .12)
                for k in (-1, 0, 1):
                    w.panel(s+k*step*.245, .3, .1, 5.2, STEEL, .12)
                w.box(step*j+.01, -3, step*.2, .3, 9.2, STONE, .12)
            if lobby and i == 7 and j == 4:
                w.box(s, 4.3, step*2.6, 2.6, .35, STEEL, 1.3)
                m.light(*w.xy(s, 2), 4, 7, "ffcf96")
        w.panel(w.length/2, 5.95, w.length, 1.05, STONE, .2)


def plant(m):
    """An open brick-screened well with four cooling units."""
    inner = [(-44.1, -11.0), (-16.5, -12.35), (-16.0, -2.5), (-19.6, -2.3), (-19.5, 9.0), (-42.95, 10.25)]
    m.sides(WELL, 86.9, WELL, 97, BRICK)
    m.sides(inner[::-1], 87, inner[::-1], 97, DARK)
    m.cap(WELL, 97, STONE, [inner[::-1]])
    m.cap(inner, 87.02, "77736c")
    m.box(-31, -.4, 88, 19, 5.6, 5.2, metal("87929a"), -.05)
    for i in range(4):
        x, y = -38+4.7*i, -.05-.235*i
        m.column(x, y, 93.2, 1.95, .8, metal("b8c0c2"), 14 if m.detail else 8, cap="3f484d")
        if m.detail:
            for a in (0, 1.05, 2.1):
                m.box(x, y, 94.03, 3.5, .3, .08, metal("9ca6aa"), a, bottom=False)
            m.column(x, y, 94.03, .4, .25, STEEL, 8)
            m.beam((x+2.35, y-3.6, 93.5), (x+2.35, y+3.6, 93.5), .16, "d5d8d6", 5)
    for i, w in enumerate(m.walls(WELL)):
        if i in (0, 5, 4):
            bands(m, w)


def bands(m, w):
    """Louvred plant storeys above the offices."""
    w.panel(w.length/2, 95.8, w.length, 1.2, STONE, .2)
    w.panel(w.length/2, 91.4, w.length, .42, STONE, .1)
    if m.detail:
        n = max(1, round(w.length/3.05))
        for i in range(n):
            for z in (88, 92.5):
                w.panel(w.length*(i+.5)/n, z, w.length/n*.62, 2.1, DARK, .06)


def build(m):
    m.prism(SITE, -3, 19.9, BRICK, GRAVEL)
    street(m)
    m.prism(PODIUM, 19.9, 28.2, BRICK, GRAVEL)
    for i, w in enumerate(m.walls(SITE)):
        if i == 3:
            prow(m, w, w.length/2, w.length, 7, 28.2, 4)
        elif i != 5:
            for j in range(4 if i in (2, 4) else 2):
                storey(m, w, i, j+1, 7+5.3*j, 5.3, 3.6, sill=1.75, head=1, bars=True)
            if i not in (2, 4):
                w.panel(w.length/2, 17.6, w.length, .42, STONE, .09)
    coping(m, SITE, 19.9, 1.15, (2, 3, 4, 5))
    parapet(m, SITE, 19.9, (0, 7))
    for i, w in enumerate(m.walls(PODIUM)):
        if i in (0, 10):
            for s in (2.1, w.length-2.1):
                prow(m, w, s, 4.2, 19.9, 28.2, 2)
            storey(m, w, i, 4, 19.9, 3, 3.05, 4.2, 4.2, sill=.5, head=.5)
            storey(m, w, i, 5, 22.9, 5.3, 3.05, 4.2, 4.2, sill=1.75, head=1)
        elif i in (2, 9):
            storey(m, w, i, 5, 22.9, 5.3, 3.05, sill=1.75, head=1)
    coping(m, PODIUM, 28.2, .95, (0, 1, 3, 7, 8, 9, 10))
    parapet(m, PODIUM, 28.2, (4, 5, 6))

    # Fourteen office floors. The eastern prow steps back after the eighth.
    shaft(m, MIDDLE, 28.2, 61.5, 8, {0: (4.2, 4.2), 1: (3.2, 0), 2: (0, 3.7), 3: (9, 0),
                                     4: (3.7, 0), 5: (0, 0), 7: (0, 0), 8: (4.2, 4.2)})
    coping(m, MIDDLE, 61.5, .8, (0, 1, 5, 6, 7, 8))
    parapet(m, MIDDLE, 61.5, (2, 3, 4))
    shaft(m, UPPER, 61.5, 86.9, 6, {0: (4.2, 4.2), 1: (3.2, 0), 2: (0, 3.7), 3: (9, 0),
                                    4: (3.7, 0), 5: (0, 0), 7: (0, 0), 8: (4.2, 4.2)})
    coping(m, UPPER, 86.9, .8)
    parapet(m, UPPER, 86.9, (0, 1, 2, 3, 4))

    m.prism(CROWN, 86.9, 96.9, BRICK, GRAVEL)
    for i, w in enumerate(m.walls(CROWN)):
        if i < 4:
            bands(m, w)
    parapet(m, CROWN, 96.9, (0, 1, 2))
    plant(m)
    # Pipe run, equipment sleepers and a small service cabinet on the high roof.
    m.box(4, .2, 97, 30, .45, .4, metal("aebfc4"), -.05, bottom=False)
    m.box(20.5, 4.5, 97, 1.5, 4.2, 1.7, metal("59636a"), bottom=False)
    if m.detail:
        for i in range(9):
            m.box(-10+3.3*i, 6.2-.16*i, 97, .16, 9, .45, "8c8b84", -.05, bottom=False)
        for x, y in ((-10, 16), (-7.5, 15.8), (-4.8, 15.4), (-2, 12.8)):
            m.column(x, y, 96.95, .3, .9, "5f625f", 7)
