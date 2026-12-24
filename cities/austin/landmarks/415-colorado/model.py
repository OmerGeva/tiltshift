"""415 Colorado · Austin, Texas."""
from math import cos, pi, sin
from art import (
    curtain, glass, metal, pavers, silvered, turf, warm, washed, water,
)

PLACE = {'name': '415 Colorado',
 'at': [-97.74424113, 30.26709144],
 'angle': -18.09,
 'group': 'building',
 'order': 91,
 'view': [-0.13, 0.7, 88, 17.5, 38, 152.09],
 'detail': 67,
 'replace': [[-0.24, -0.03, 3, 3]],
 'anchor': [3, 8, 193.1]}

WEST, EAST = -23.87, 23.5
SOUTH = -23.51
# Levels in metres above the entrance.
SOFFIT, GARAGE, DECK, HOMES, TALL, HEAD, TOP = 6.4, 41.33, 73.04, 78.04, 150.64, 177.6, 193.1
# The north front reads from the alley to Colorado as glass, pier, three
# balcony bays, pier, a fourth balcony bay, then the glazed street corner.
FRONT = (0, .045, .115, .32, .5, .64, .72, .94, 1)
BAYS = (2, 3, 4, 6)

WHITE = metal("dfe5e8")
SLAB = metal("c3ced4")
DARK = metal("33424f")
SHAFT = curtain("4f7f9f")
CORNER = curtain("5f97b8")
RAIL = glass("8fb4c6")


def bow(t):
    return 1-(2*t-1)**2


def north(inset=0):
    """Bowed Fifth Street front, listed from east to west."""
    a, b = EAST-inset, WEST+inset
    return [(a+(b-a)*t, 20.8+2.8*bow(t)-inset) for t in FRONT]


def lens(inset=0):
    """The tower's plan. Both long fronts swell and both ends are cut square."""
    a, b = WEST+inset, EAST-inset
    south = [(a+(b-a)*k/8, 5.6-2.8*bow(k/8)+inset) for k in range(9)]
    return south+north(inset)


def podium(inset=0):
    return [(WEST+inset, SOUTH+inset*.2), (EAST-inset*.2, SOUTH+inset*.2)]+north(inset)


def levels(z, top, n):
    return [z+(top-z)*j/n for j in range(n)]


HOMES_AT = levels(HOMES, TALL, 22)+levels(TALL, HEAD, 5)


def balconies(m, w, s, width, floors, deep=.62, edge=SLAB):
    """Slab edges and glass rails within the depth of the neighboring piers."""
    for j, z in enumerate(floors):
        if m.detail:
            w.box(s, z-.13, width, deep, .27, edge, deep/2)
            w.panel(s, z+.14, width-.1, .98, RAIL, deep-.04)
        elif not j % 2:
            w.panel(s, z-.2, width, .62, edge, deep)


def mullions(m, w, z, top, count, floors=(), tint=DARK, a=0, b=None):
    """Fine curtain wall lines, drawn only for the near view."""
    if not m.detail:
        return
    b = w.length if b is None else b
    for j in range(1, count):
        w.panel(a+(b-a)*j/count, z, .1, top-z, tint, .06)
    for f in floors:
        w.panel((a+b)/2, f-.16, b-a, .32, tint, .075)


def pier(w, s, z, top, width, deep=.8, tint=WHITE):
    w.box(s, z, width, deep, top-z, tint, deep/2)


def fifth_street(m):
    """White frames and balconies, continuous from the crown to the sidewalk."""
    walls = [m.wall(a, b) for a, b in zip(north(), north()[1:])]
    offices = levels(GARAGE, DECK, 6)
    garage = levels(SOFFIT, GARAGE, 5)
    for i, w in enumerate(walls):
        c = w.length/2
        if i in (1, 5):
            pier(w, c, SOFFIT, HEAD, w.length+.1)
            continue
        if i not in BAYS:
            mullions(m, w, SOFFIT, HEAD, 2, garage[1:]+offices+[DECK]+HOMES_AT)
            continue
        balconies(m, w, c, w.length, HOMES_AT)
        # Broad office panes sit behind a pale two-way grid.
        for z in garage[1:]+offices+[DECK]:
            w.panel(c, z-.45, w.length, .9 if z < DECK else 1.2, SLAB, .3)
        n = 3 if i in (2, 6) else 2
        for j in range(1, n):
            if m.detail or j == n//2:
                w.panel(w.length*j/n, SOFFIT, .34, DECK-SOFFIT, SLAB, .36)
        if m.detail:
            for j in range(1, n):
                w.panel(w.length*j/n, HOMES, .13, HEAD-HOMES, DARK, .08)
        w.box(c, HEAD-2 if i != 6 else HEAD-1, w.length+.1, .8, 2 if i != 6 else 1, WHITE, .4)
        if i in (2, 3):
            pier(w, w.length, SOFFIT, HEAD-2, .85, .74)
    # The four high balconies by the alley project as white trays.
    w = walls[2]
    for z in HOMES_AT[-4:]:
        w.box(w.length*.57, z-.15, w.length*.72, 1.75, 1.15, WHITE, .87)
    # A dark frame turns down the Colorado side of the garage and meets the base.
    w = walls[6]
    pier(w, w.length, 62, HEAD, .85, .74)
    pier(w, w.length-.55, SOFFIT, 62, 1.3, .86, DARK)
    for w in walls[1:7]:
        w.box(w.length/2, SOFFIT-.05, w.length+.12, .95, 2.35, DARK, .47)


def ends(m):
    """A pair of head-to-foot metal ribbons marks each narrow end."""
    west = m.wall((WEST, 20.8), (WEST, SOUTH))
    for s in (6.3, 8.7):
        pier(west, s, SOFFIT, TOP-.15, .75, .72)
    west.panel(7.5, SOFFIT, 1.65, HEAD-SOFFIT, glass("274a63"), .1)
    mullions(m, west, HOMES, HEAD, 4, HOMES_AT, a=0, b=5.9)
    mullions(m, west, DECK, HEAD, 4, HOMES_AT, a=9.1, b=15.2)
    garage, offices = levels(SOFFIT, GARAGE, 9), levels(GARAGE, DECK, 6)
    mullions(m, west, SOFFIT, DECK, 4, garage[1:]+offices, a=0, b=5.9)
    mullions(m, west, SOFFIT, DECK, 19, garage[1:]+offices, a=9.1, b=west.length)
    # Office terraces step out below the pool at the south corner.
    for z in offices[2:]:
        west.box(west.length-5.4, z-.2, 10.8, 1.5, .5, WHITE, .75)
        if m.detail:
            west.panel(west.length-5.4, z+.3, 10.7, 1.02, RAIL, 1.44)

    east = m.wall((EAST, SOUTH), (EAST, 20.8))
    a = 5.6-SOUTH
    pier(east, a+2.0, DECK, HEAD, .85)
    pier(east, a+13.1, SOFFIT, HEAD, .85)
    for s in (6.6, 8.6):
        pier(east, a+s, SOFFIT, TOP-.15, .7)
    east.panel(a+7.6, SOFFIT, 1.3, HEAD-SOFFIT, glass("274a63"), .1)
    for s, width in ((a+4.35, 3.8), (a+10.8, 3.7)):
        balconies(m, east, s, width, HOMES_AT)
        east.box(s, HEAD-1.2, width+.1, .8, 1.2, WHITE, .4)
    mullions(m, east, SOFFIT, DECK, 21, garage[1:]+offices)
    # The parts of the bowed south front left clear beside the lower wing.
    back = m.walls(lens())
    for i, count in ((0, 4), (1, 4), (7, 4)):
        mullions(m, back[i], DECK, HEAD, count, HOMES_AT)
    pier(back[0], .5, DECK, HEAD, 1, .5)
    pier(back[7], back[7].length-.5, DECK, HEAD, 1, .5)
    south = m.wall((WEST, SOUTH), (EAST, SOUTH))
    mullions(m, south, SOFFIT, DECK, 21, garage[1:]+offices)


def street(m):
    """Set the shopfront back under the building, between dark columns."""
    ground = podium(1.5)
    m.prism(ground, -3.37, SOFFIT, metal("52616b"), cap=False)
    m.cap(podium()[::-1], SOFFIT, "aeb5b5")
    walls = m.walls(ground)
    for i, w in enumerate(walls):
        # North arc and Colorado are public. The alley and party wall are plain.
        if i < 2:
            continue
        if i < len(walls)-1:
            n = max(1, round(w.length/3.6))
            length = w.length
        else:
            n, length = 10, w.length
        for j in range(n):
            s = length*(j+.5)/n
            shop = warm("e8b978") if (3*i+2*j) % 4 == 1 else glass("416a7d")
            w.panel(s, .25, length/n-.24, 4.7, shop, .06)
            if m.detail:
                w.panel(s, 3.6, length/n-.2, .12, DARK, .12)
                w.panel(s, .25, .09, 3.35, DARK, .12)
        w.box(length/2, 4.95, length, .3, .3, SLAB, .15)
        if m.detail:
            for k in range(max(1, round(length/14))):
                u = length*(k+.5)/max(1, round(length/14))
                m.light(*w.xy(u, .9), SOFFIT-.5, 5, "ffc588")
    for x, y in north(.7)[1::2]+[(WEST+.7, y) for y in (17, 9, 1, -7)]:
        m.column(x, y, -3.37, .42, SOFFIT+3.37, WHITE, 8 if m.detail else 5, cap=False)


def pool_deck(m):
    """Level 19. The water lies beside the lower south wing."""
    for a, b in (((WEST, 5.6), (WEST, SOUTH)), ((WEST, SOUTH), (EAST, SOUTH)),
                 ((EAST, SOUTH), (EAST, 5.6))):
        w = m.wall(a, b)
        w.box(w.length/2, DECK-.7, w.length+.2, .5, .95, WHITE, -.05)
        w.panel(w.length/2, DECK+.25, w.length, 1.15, RAIL, -.05)
        m.wall(b, a).panel(w.length/2, DECK+.25, w.length, 1.15, RAIL, .06)
    m.box(-17.9, -6.9, DECK, 9.2, 11.2, .36, "ece8da", bottom=False)
    m.box(-17.9, -6.9, DECK+.36, 7.6, 9.7, .1, water("3fa9bd"), bottom=False)
    # Dog run by the alley.
    m.box(19.8, -13.5, DECK, 5.4, 13, .22, turf("55783f"), bottom=False)
    m.box(-1, -21.7, DECK, 30, 1.5, .8, "b9b6ac", top=turf("66884c"), bottom=False)
    if m.detail:
        for i in range(6):
            x = -21+i*2.4
            m.box(x, -15.9, DECK, .8, 2, .42, "f3efe3", .08)
            m.box(x, -16.7, DECK+.42, .8, .5, .3, "f3efe3", .08)
        for i in range(8):
            m.tree(-14.5+i*3.9, -21.7, DECK+.8, 2.2+(i*5) % 3*.35, "oak")
        for x, y in ((-12.7, -14.4), (17.3, -20), (-22.4, -20)):
            m.light(x, y, DECK+1.2, 4, "ffc588")


def wing(m):
    """Lower south wing, with an open sky terrace and two thin white roofs."""
    def plan(k=0, back=6):
        return [(-11.5-k, -10.6-k), (-4.6, -12.4-k), (2.25, -13-k), (9.1, -12.4-k),
                (16+k, -10.6-k), (16+k, back), (-11.5-k, back)]
    roof = HOMES_AT[-3]
    floors = [z for z in HOMES_AT if z < roof-.1]
    ring = plan()
    m.prism(ring, DECK, roof, SHAFT, pavers("c9c2b4"))
    walls = m.walls(ring)
    for i, w in enumerate(walls[:4]):
        c = w.length/2
        balconies(m, w, c, w.length, floors)
        mullions(m, w, HOMES, roof, 3)
        pier(w, 0 if i else .5, DECK, roof, 1 if i in (0, 2) else .6)
        if i == 3:
            pier(w, w.length-.5, DECK, roof, 1)
    east, west = walls[4], walls[6]
    for w, corner in ((east, .45), (west, west.length-.45)):
        pier(w, corner, DECK, roof, .9)
    # Glass bay at the corner, then recessed balconies next to the tower.
    pier(east, 7.6, DECK, roof, .7)
    mullions(m, east, DECK, roof, 4, floors, a=.9, b=7.2)
    balconies(m, east, 11.2, 6.2, floors)
    near = west.length-7.6
    pier(west, near, DECK, roof, .7)
    mullions(m, west, DECK, roof, 4, floors, a=near+.4, b=west.length-.9)
    balconies(m, west, near-3.6, 6.2, floors)
    for w in walls[:5]+[west]:
        w.box(w.length/2, roof-.9, w.length+.7, .95, 1.5, WHITE, .3)
        w.panel(w.length/2, roof+.6, w.length, .75, RAIL, .2)

    # Sky bar behind the open columns.
    m.prism([(-7.5, -5.5), (12, -5.5), (12, 6), (-7.5, 6)], roof, roof+5, CORNER, cap=False)
    for x, y in ((-10.7, -9.9), (-4.6, -11.4), (2.25, -12), (9.1, -11.4), (15.2, -9.9),
                 (15.2, -3.5), (-10.7, -3.5)):
        m.column(x, y, roof, .38, 5, metal("c39a4e"), 8 if m.detail else 5, cap=False)
    for x in (-9, 2.25, 13.5):
        m.light(x, -8.3, roof+4.4, 5, "ffc588")
    lid = plan(.55)
    m.prism(lid, roof+5, roof+6, WHITE, "e9ebe8", bottom=True)
    upper = [(-8, -7), (2.25, -8.3), (12.5, -7), (12.5, 6), (-8, 6)]
    m.prism(upper, roof+6, roof+10.2, CORNER, cap=False)
    for w in m.walls(upper)[:3]:
        mullions(m, w, roof+6, roof+10.2, 6)
    canopy = [(-9.2, -8.2), (2.25, -9.6), (14.4, -8.2), (14.4, 6), (-9.2, 6)]
    m.prism(canopy, roof+10.2, roof+10.85, WHITE, "eceeeb", bottom=True)
    if m.detail:
        for x, y, w, d in ((-4, -2.5, 2.6, 1.8), (7.5, -3, 3.4, 1.6)):
            m.box(x, y, roof+10.85, w, d, .9, SLAB, bottom=False)


def crown(m):
    """Curved glass screen around the cooling plant and window-washing track."""
    outer, inner = lens(), lens(.75)
    screen = silvered("b4cedb")
    m.sides(outer, HEAD, outer, TOP, screen)
    for (a, b) in zip(inner, inner[1:]+inner[:1]):
        m.wall(b, a).panel(m.wall(a, b).length/2, 182, m.wall(a, b).length, TOP-182, "9fb2bc", 0)
    m.cap(outer, TOP, WHITE, holes=[inner[::-1]])
    for i, w in enumerate(m.walls(outer)):
        c = w.length/2
        w.panel(c, TOP-1.25, w.length, 1.25, WHITE, .16)
        w.panel(c, HEAD-.1, w.length, .55, WHITE, .14)
        if m.detail:
            n = max(1, round(w.length/1.45))
            for j in range(n):
                w.panel(w.length*j/n, HEAD, .13, TOP-HEAD-1, SLAB, .1)
            for z in (HEAD+4.8, HEAD+9.6):
                w.panel(c, z, w.length, .13, DARK, .08)
    m.edge(outer, TOP-.2, .17, washed("b9dcec"), 4)

    # The plant sits in a deeper well at the Colorado end.
    split = -12.2
    m.cap(inner, 182, "8d979b")
    pad = [p for p in inner if p[0] > split]
    south = [p for p in pad if p[1] < 10]
    upper = [p for p in pad if p[1] > 10]
    t = (split-WEST)/(EAST-WEST)
    deck = [(split, 6.35-2.8*bow(t))]+south+upper+[(split, 20.05+2.8*bow(t))]
    m.prism(deck, 182, 187.4, "c9cfd0", "eceeea")
    for y in (8.9, 16.7):
        m.box(-17.6, y, 182, 6.7, 6.2, 5.6, metal("93a3ab"), bottom=False)
        m.column(-17.6, y, 187.6, 2.35, .85, SLAB, 14 if m.detail else 8, cap="3f4b53")
        if m.detail:
            m.column(-17.6, y, 188.46, .55, .16, SLAB, 8)
            for k in range(6):
                a = pi*k/3
                m.quad((-17.6, y, 188.5), (-17.6+2.2*cos(a), y+2.2*sin(a), 188.5),
                       (-17.6+2.2*cos(a+.3), y+2.2*sin(a+.3), 188.5), (-17.6, y, 188.5), SLAB)
    m.box(3.2, 12.4, 187.4, 9.4, 3.6, 1.7, metal("aab5b9"), bottom=False)
    if m.detail:
        track = [(8.5+4.2*cos(-pi/2+pi*k/8), 12.8+4.2*sin(-pi/2+pi*k/8)) for k in range(9)]
        track = [(-9.5, 8.6)]+track+[(-9.5, 17)]
        for y in (0, .9):
            m.rail([(a, b+y*(.5 if b < 12.8 else -.5), 187.65) for a, b in track], .12, DARK, 4)
        for x, y, w, d in ((16.4, 9.6, 2.6, 1.4), (17.2, 15.6, 1.6, 2.6), (-7, 12.6, 2.2, 2.2)):
            m.box(x, y, 187.4, w, d, 1.2, SLAB, bottom=False)
    # The parked maintenance arm stays below the glass parapet.
    m.box(-3.6, 17, 187.4, 2.5, 2.1, 2.9, WHITE, .3)
    m.beam((-1.5, 16, 191.1), (-10.8, 19.7, 192.2), .42, WHITE, 5)
    m.light(EAST-.5, 13, TOP-.2, 4.5, "ff735e", True)


def build(m):
    street(m)
    body = podium()
    m.prism(body, SOFFIT, DECK, SHAFT, pavers("cbc5b8"))
    m.sides(lens(), DECK, lens(), HEAD, SHAFT)
    fifth_street(m)
    ends(m)
    pool_deck(m)
    wing(m)
    crown(m)
