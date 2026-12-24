"""A slim glass tower with staggered white bars between two pale lot-line walls."""
from zlib import crc32

from art import glass, metal, rectangle, warm

PLACE = dict(name="111 Willoughby Street", at=[-73.98465961, 40.69231327], angle=-2.461,
             group="tower", order=147, detail=84, view=[0, 0, 68.8, 17.71, 52.0, -150],
             anchor=[0, 0, 133.4], replace=[[0.0, 0.0, 9, 9]], clear=[[0, 14.1, 24, 9.4]])

WHITE, PALE = metal("eeebe4"), "e5e2da"
CHARCOAL, BRONZE = metal("363f45"), metal("70402f")
PANE, SMOKE = glass("66898f"), glass("33434b")
ROOM = warm("72959a")

DECK, BASE, ROOF, CLUB, TOP = 18.9, 23.6, 126.4, 129.5, 133.2
FLOORS = 34
STOREY = (ROOF-BASE)/FLOORS
FRONT = -7.2                              # Tower face behind the podium terrace
BARS = [(0, 1), (0, .76), (.265, 1)]      # Full, held left, held right
POSTS = [(.125, .255, .475, .585, .745, .905), (.095, .265, .41, .53, .75, .91)]
VENTS = [(.215, .665, .865), (.06, .375, .82)]


def occupied(floor, bay, side):
    """A fixed scatter of rooms, the same in both detail levels."""
    return crc32(f"{floor}/{bay}/{side}".encode()) % 100 < 18


def window_wall(m, w, side):
    """A broad face. Bars mark every second floor and vary in length."""
    width = w.length
    bay = width/8
    for j in range(FLOORS):
        for k in range(8):
            if occupied(j, k, side):
                w.panel((k+.5)*bay, BASE+j*STOREY+.42, bay*.8, STOREY-.72, ROOM, .04)
    if m.detail:
        for k in range(1, 16):
            w.panel(k*width/16, BASE, .1, ROOF-BASE, CHARCOAL, .06)
        for g in range(FLOORS//2):
            z = BASE+2*g*STOREY
            for t in VENTS[g % 2]:
                w.panel(t*width, z, .82, 2*STOREY, CHARCOAL, .085)
            for t in POSTS[g % 2]:
                w.panel(t*width, z, .34, 2*STOREY, WHITE, .11)
        for j in range(1, FLOORS):
            w.panel(width/2, BASE+j*STOREY-.17, width, .34, CHARCOAL, .15)
    for g in range(FLOORS//2):
        a, b = BARS[g % 3]
        z, s, size = BASE+2*g*STOREY-.34, (a+b)*width/2, (b-a)*width
        if m.detail:
            w.box(s, z, size, .3, .68, WHITE, .15)
        else:
            w.panel(s, z, size, .68, WHITE, .2)


def lot_line(m, w, first, last, start, end):
    """Pale party wall with glazed corners. Bars turn the corner if they reach it."""
    w.panel((first+w.length-last)/2, BASE-.34, w.length-first-last, CLUB-BASE+.34, PALE, .1)
    for s, size, reach in ((first/2, first, start), (w.length-last/2, last, end)):
        for g in range(FLOORS//2):
            if g % 3 in reach:
                w.panel(s, BASE+2*g*STOREY-.34, size, .68, WHITE, .2)
        if m.detail:
            for j in range(1, FLOORS):
                w.panel(s, BASE+j*STOREY-.17, size, .34, CHARCOAL, .1)
            w.panel(s, BASE, .1, ROOF-BASE, CHARCOAL, .06)


def podium(m):
    m.prism(rectangle(0, .15, 24.2, 18.1), -3.4, DECK, PALE, "b9b9b4")
    w = m.wall((-12.1, -8.9), (12.1, -8.9))
    c = 12.1
    # Bronze portal around four office floors, with nine paired windows across.
    for s in (.65, 23.55):
        w.box(s, 5.1, 1.3, .3, 14.9, BRONZE, .15)
    w.box(c, 17.9, 21.6, .3, 2.1, BRONZE, .15)
    w.box(c, 5.1, 21.6, .3, .85, BRONZE, .15)
    w.panel(c, 5.95, 21.6, 11.95, SMOKE, .03)
    lift = 11.95/4
    for j in range(4):
        for k in range(9):
            if (j*5+k*7+j*k) % 11 < 2:
                w.panel(1.3+(k+.5)*2.4, 5.95+j*lift+.2, 1.9, lift-.4, warm("4e5f63"), .06)
        if m.detail and j:
            w.panel(c, 5.95+j*lift-.2, 21.6, .4, CHARCOAL, .17)
    for k in range(10):
        w.panel(min(max(1.3+k*2.4, 1.49), 22.71), 5.95, .38, 11.95, WHITE, .14)
    if m.detail:
        for k in range(9):
            w.panel(1.3+(k+.5)*2.4, 5.95, .1, 11.95, CHARCOAL, .09)
    # Storefront, lobby and the folded entrance canopy.
    w.panel(c, -3.4, 24.2, 8.5, CHARCOAL, .06)
    for k in range(8):
        w.panel(1.9+k*2.914, .3, 2.55, 3.55, warm("75858a") if k in (2, 3, 4) else SMOKE, .1)
    m.prism([(-5.4, -8.9), (1.3, -11.0), (3.4, -10.4), (3.4, -8.9)], 4.15, 4.6,
            CHARCOAL, bottom=True)
    # The terrace parapet returns to the tower.
    m.box(0, -9.05, DECK, 24.2, .3, 1.1, BRONZE, bottom=False)
    for x in (-11.95, 11.95):
        m.box(x, -8.05, DECK, .3, 1.7, 1.1, PALE, bottom=False)
    # Low community wing behind the tower.
    m.prism(rectangle(0, 14, 24.2, 9.6), -3.4, 5.4, PALE, "a9acab")
    if m.detail:
        for x in (-11.95, 11.95):
            m.box(x, 14, 5.4, .3, 9.6, .8, PALE, bottom=False)
        m.box(0, 18.65, 5.4, 23.6, .3, .8, PALE, bottom=False)


def crown(m):
    # An open south deck, then the taller top floor with a glass north corner.
    m.box(0, FRONT+.15, ROOF, 24, .3, 1.05, WHITE, bottom=False)
    for x in (-11.85, 11.85):
        m.box(x, -5, ROOF, .3, 4.1, 1.05, WHITE, bottom=False)
    top = rectangle(0, 3.1, 24, 12.2)
    m.prism(top, ROOF, CLUB, PALE, "b7bab8")
    south, east, north, west = m.walls(top)
    north.panel(12, ROOF+.1, 24, CLUB-ROOF-.5, PANE, .05)
    east.panel(10.8, ROOF+.1, 2.8, CLUB-ROOF-.5, PANE, .17)
    west.panel(1.4, ROOF+.1, 2.8, CLUB-ROOF-.5, PANE, .17)
    for k in (1, 2, 5):
        north.panel(24*(k+.5)/8, ROOF+.4, 2.4, 2, ROOM, .08)
    for w, s, size in ((north, 12, 24), (east, 6.1, 12.2), (west, 6.1, 12.2)):
        w.box(s, CLUB-.4, size, .34, .85, WHITE, .1)
    if m.detail:
        for k in range(1, 16):
            north.panel(k*1.5, ROOF, .1, CLUB-ROOF-.4, CHARCOAL, .1)
    m.box(-4.4, 2, CLUB, 9.8, 7.4, TOP-CLUB, PALE, top="c6c8c5", bottom=False)
    m.box(4.9, 2.6, CLUB, 6.6, 5.4, 1.9, PALE, top="b7bab8", bottom=False)
    if m.detail:
        south.box(17.6, ROOF, 5.6, .9, 1.5, CHARCOAL, .5)
        for x in (3.4, 6.4):
            m.column(x, 2.6, CLUB+1.9, 1.05, .3, "53636e", 10)
    m.beam((9.9, -1.6, CLUB), (9.9, -1.6, TOP+1.2), .09, CHARCOAL, 4)


def build(m):
    podium(m)
    # The amenity floor sits back below the first white bar.
    m.prism(rectangle(0, 1.25, 23.4, 15.8), DECK, BASE, SMOKE, cap=False)
    m.prism(rectangle(0, 1, 24, 16.4), BASE-.34, ROOF, PANE, "b0b3b2", bottom=True)
    south, east, north, west = m.walls(rectangle(0, 1, 24, 16.4))
    window_wall(m, south, 0)
    window_wall(m, north, 1)
    lot_line(m, east, 2.2, 2.8, (0, 2), (0, 1))
    lot_line(m, west, 2.8, 2.2, (0, 2), (0, 1))
    for x in (-11.95, 11.95):
        m.box(x, 1, DECK, .3, 11.4, BASE-DECK, PALE, top=False, bottom=False)
    for w in (south, north):
        for k in range(8):
            paint = ROOM if k in (2, 5) else PANE
            w.panel(.3+(k+.5)*2.925, DECK+.35, 2.6, 3.55, paint, -.24)
            if m.detail:
                w.panel(.3+(k+.5)*2.925, DECK+.35, .1, 3.55, CHARCOAL, -.2)
    crown(m)
