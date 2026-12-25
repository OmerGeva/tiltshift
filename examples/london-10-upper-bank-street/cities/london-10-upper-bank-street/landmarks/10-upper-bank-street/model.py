"""10 Upper Bank Street, Canary Wharf. Three offset office slabs in one tower."""
from zlib import crc32
from art import clear_glass, glass, metal, rectangle, warm, window

# Plan in metres, long axis along local X. West, south, east, north.
CORE = (-41.8, -11.8, 42.0, 11.9)
NORTH = (-28.8, 11.9, 34.7, 20.55)
SOUTH = (-28.5, -20.8, 39.5, -11.8)
OUTLINE = [(-41.8, -11.8), (-28.5, -11.8), (-28.5, -20.8), (39.5, -20.8), (39.5, -11.8), (42, -11.8),
           (42, 11.9), (34.7, 11.9), (34.7, 20.55), (-28.8, 20.55), (-28.8, 11.9), (-41.8, 11.9)]
APRON = [(-43, -13), (-29.7, -13), (-29.7, -22), (40.7, -22), (40.7, -13), (43.2, -13),
         (43.2, 13.1), (35.9, 13.1), (35.9, 21.75), (-30, 21.75), (-30, 13.1), (-43, 13.1)]

PLACE = dict(name="10 Upper Bank Street", at=[-0.0168587, 51.502868], angle=-10,
             group="attraction", view=[0, 0, 70, 17.35, 58, 46], detail=60,
             replace=[OUTLINE], lot=dict(ground=APRON, surface="plaza"))

LOBBY, STOREY, BAY = 7.6, 4.2, 1.5
BLADES = 2.1                      # coarser than the glazing, to stay calm at a distance
TOP = 151.0
DECK = LOBBY + 32*STOREY          # floor of the open plant deck
SOUTH_ROOF = LOBBY + 29*STOREY
NORTH_ROOF = LOBBY + 25*STOREY

PANE = glass("55727a")
SIDE = glass("58757d")
DEEP = glass("35474f")
BLIND = glass("8ba39f")
STEEL = metal("d3d8d7")
FIN = metal("bcc4c5")
LINE = metal("c6cecd")
SPANDREL = metal("7d8e91")
LOUVRE = metal("a4acad")
SCREEN = metal("dfe1dc")
GRAVEL = "a39582"
MEMBRANE = "8d8f8c"
OFFICE = window("8b9b92")
LAMP = warm("a08f74")


def chance(*key):
    """Same rooms and blinds in every build and at both levels of detail."""
    return crc32("/".join(map(str, key)).encode()) % 1000


def rooms(m, wall, tag, first, floors, out, blinds=False):
    """Mostly dark offices. Occupied rooms run for one to three bays."""
    n = int((wall.length-1.6)/BAY)
    pitch = (wall.length-1.6)/n
    for f in range(first, floors):
        z = LOBBY+f*STOREY
        busy = 38 + (chance(tag, "floor", f) % 5)*17
        i = 0
        while i < n:
            run = 1 + chance(tag, f, i, "run") % 3
            run = min(run, n-i)
            s = .8+(i+run/2)*pitch
            if chance(tag, f, i) < busy:
                wall.panel(s, z+1.0, run*pitch-.26, 2.55, LAMP if chance(f, i) < 180 else OFFICE, out)
            elif blinds and m.detail and chance(tag, f, i, "blind") < 420:
                drop = (.8, 1.35, 2.5)[chance(i, f, "drop") % 3]
                wall.panel(s, z+3.55-drop, run*pitch-.2, drop, BLIND, out)
            i += run


def glazed_end(m, a, b, tag, floors):
    """East or west end. Continuous glass crossed by paired white rails."""
    wall = m.wall(a, b)
    s = wall.length/2
    for f in range(floors+1):
        z = LOBBY+f*STOREY
        wall.panel(s, z-.2, wall.length, .42, LINE, .13)
        if m.detail and f < floors:
            wall.panel(s, z+.78, wall.length, .15, LINE, .13)
    rooms(m, wall, tag, 0, floors, .07, True)
    if m.detail:
        n = round(wall.length/BAY)
        for i in range(1, n):
            wall.panel(wall.length*i/n, LOBBY, .09, floors*STOREY, SPANDREL, .1)


def finned_side(m, a, b, tag, first, floors, top):
    """Long elevation. Closely set metal blades rise past the roof."""
    wall = m.wall(a, b)
    s = wall.length/2
    base = LOBBY+first*STOREY if first else 0
    if m.detail:
        # Faint floor edges. Strong ones beat against the blades at a slant.
        for f in range(first, floors+1):
            wall.panel(s, LOBBY+f*STOREY-.45, wall.length, .6, SIDE, .05)
    rooms(m, wall, tag, first, floors, .08)
    n = round(wall.length/(BLADES if m.detail else 2*BLADES))
    for i in range(n+1):
        x, y = wall.xy(wall.length*i/n, .15)
        m.box(x, y, base, .36 if m.detail else .5, .38, top-base, FIN, wall.angle, bottom=False)


def pier(m, x, y, top):
    """Broad corner blade, standing proud of the glass end."""
    m.box(x, y, 0, 2.5, .95, top, STEEL, bottom=False)
    if m.detail:
        for f in range(0, int((top-LOBBY)/STOREY), 2):
            m.box(x, y, LOBBY+f*STOREY, 2.53, .98, .07, SPANDREL, top=False, bottom=False)


def body(m, rect, top, cap):
    w, s, e, n = rect
    m.box((w+e)/2, (s+n)/2, 0, e-w-.7, n-s, top, PANE, top=cap, bottom=False)


def lobby(m, a, b, doors):
    """Tall ground storey, with separate lit bays between the columns."""
    wall = m.wall(a, b)
    wall.panel(wall.length/2, .1, wall.length-1.2, LOBBY-.6, DEEP, .05)
    n = max(2, round(wall.length/3.6))
    for i in range(n):
        s = wall.length*(i+.5)/n
        if i % 3 == 1:
            wall.panel(s, .55, 2.2, 4.8, LAMP, .1)
        if m.detail:
            wall.panel(s-wall.length/n/2, .1, .3, LOBBY-.4, STEEL, .14)
    if doors:
        s = wall.length/2
        wall.box(s, 4.0, 7.6, 2.3, .28, STEEL, 1.15)
        if m.detail:
            for t in (-2.4, 0, 2.4):
                wall.panel(s+t, .1, 1.9, 2.7, PANE, .17)
                wall.panel(s+t, .1, .1, 2.7, STEEL, .2)
        m.light(*wall.xy(s, 2.2), 3.4, 9, "ffdcae")


def crown(m, side):
    """Open, trussed glass frame at one end of the plant deck."""
    x, inner = side*41.4, side*37.4
    s, n = -10.15, 10.25
    low, high = 146.2, 149.5
    a, b = ((x, s), (x, n)) if side > 0 else ((x, n), (x, s))
    wall = m.wall(a, b)
    mid = wall.length/2
    # Glass on both sides of the frame, so it reads from the roof as well.
    wall.panel(mid, DECK, wall.length, high-DECK, clear_glass("8fb3b8"), 0)
    m.wall(b, a).panel(mid, DECK, wall.length, high-DECK, clear_glass("8fb3b8"), .02)
    for z in (DECK, low, high-.2):
        m.box(x, (s+n)/2, z, .3, n-s, .26, STEEL)
    m.box(inner, (s+n)/2, high-.2, .3, n-s, .26, STEEL)
    count = 14 if m.detail else 7
    for i in range(count+1):
        y = s+(n-s)*i/count
        if m.detail:
            m.box(x, y, DECK, .13, .13, high-DECK, LINE, top=False, bottom=False)
        if i % 2 == 0 or not m.detail:
            m.box((x+inner)/2, y, high-.16, abs(x-inner), .2, .18, STEEL)
            m.box(inner, y, DECK, .22, .22, high-DECK-.2, STEEL, top=False, bottom=False)
        if m.detail and i < count:
            z0, z1 = (low+.2, high-.2) if i % 2 == 0 else (high-.2, low+.2)
            m.beam((x-side*.1, y, z0), (x-side*.1, y+(n-s)/count, z1), .07, LINE, 4)


def plant(m):
    """Representative roof plant, all below the surrounding screens."""
    body_w = CORE[2]-CORE[0]
    for y, tint, face in ((-11.45, SCREEN, -1), (11.55, LOUVRE, 1)):
        m.box(.1, y, DECK, body_w-1.4, .3, TOP-1-DECK, tint, bottom=False)
    # Pale enclosure and a run of cooling units, seen in the aerial view.
    m.box(1, 5.2, DECK, 58, 6.2, 3.7, MEMBRANE, top="a8a79f", bottom=False)
    m.box(-28, -4.2, DECK, 9, 8, 4.6, SCREEN, top="c9cac5", bottom=False)
    for i in range(7):
        x = -17.5+i*6.6
        m.box(x, -3.6, DECK, 5.5, 6.2, 3.1, LOUVRE, top="bcc2c1", bottom=False)
        if m.detail:
            for y in (-5.2, -2):
                m.column(x, y, DECK+3.1, 1.15, .3, DEEP, 10)
    m.box(31.6, 0, DECK, 4.4, 9, 5.2, SCREEN, top="c9cac5", bottom=False)
    if m.detail:
        for i in range(9):
            m.box(-24+i*6.2, 5.2, DECK+3.7, 3.2, 3.6, .55, LOUVRE, bottom=False)
        for y in (-9.4, 9.6):
            m.box(.5, y, DECK+.05, 70, .28, .22, STEEL, bottom=False)


def low_roof(m, rect, z, top, outer):
    """Gravel roof and thin parapet of one of the lower slabs."""
    w, s, e, n = rect
    y = s+.35 if outer < 0 else n-.35
    m.box((w+e)/2, y, z, e-w-1.2, .3, top-1-z, LINE, bottom=False)
    for x in (w+.45, e-.45):
        m.box(x, (s+n)/2, z, .3, n-s-1.4, top-1.2-z, clear_glass("8fb3b8"), bottom=False)
        m.box(x, (s+n)/2, top-1.2, .34, n-s-1.4, .22, STEEL)
    m.box(4, (s+n)/2, z, 11, n-s-3.2, .5, LOUVRE, bottom=False)
    if m.detail:
        for x in (-18, 22):
            m.box(x, (s+n)/2, z, 7, 2.6, .8, MEMBRANE, bottom=False)


def build(m):
    south_top, north_top = SOUTH_ROOF+4.2, NORTH_ROOF+4.2
    body(m, CORE, DECK, MEMBRANE)
    body(m, SOUTH, SOUTH_ROOF, GRAVEL)
    body(m, NORTH, NORTH_ROOF, GRAVEL)

    # Ends, counterclockwise so each wall faces out.
    for rect, floors, tag in ((CORE, 32, "core"), (SOUTH, 29, "south"), (NORTH, 25, "north")):
        w, s, e, n = rect
        inset = .5
        s1 = s+(inset if tag != "north" else .1)
        n1 = n-(inset if tag != "south" else .1)
        for a, b, name in (((e-.35, s1), (e-.35, n1), "e"), ((w+.35, n1), (w+.35, s1), "w")):
            glazed_end(m, a, b, tag+name, floors)
            lobby(m, a, b, tag == "core")

    # Lower slabs cover most of the core's long sides. Start its blades above them.
    w, s, e, n = CORE
    finned_side(m, (SOUTH[0]+.6, SOUTH[1]), (SOUTH[2]-.6, SOUTH[1]), "ss", 0, 29, south_top)
    finned_side(m, (NORTH[2]-.6, NORTH[3]), (NORTH[0]+.6, NORTH[3]), "nn", 0, 25, north_top)
    finned_side(m, (SOUTH[0], s), (SOUTH[2], s), "cs", 29, 32, TOP)
    finned_side(m, (NORTH[2], n), (NORTH[0], n), "cn", 25, 32, TOP)
    finned_side(m, (w+1.2, s), (SOUTH[0]-.4, s), "csw", 0, 32, TOP)
    finned_side(m, (NORTH[0]-.4, n), (w+1.2, n), "cnw", 0, 32, TOP)
    finned_side(m, (e-1.2, n), (NORTH[2]+.4, n), "cne", 0, 32, TOP)

    # Metal louvres beside the low neighbouring wing.
    wall = m.wall((SOUTH[0], SOUTH[1]), (SOUTH[2], SOUTH[1]))
    wall.panel(wall.length-8, LOBBY+6*STOREY+.5, 14, 2*STOREY-1.05, LOUVRE, .1)

    for x in (w+.75, e-.75):
        pier(m, x, s+.1, TOP)
        pier(m, x, n-.1, TOP)
    for rect, y, top in ((SOUTH, SOUTH[1]+.1, south_top), (NORTH, NORTH[3]-.1, north_top)):
        for x in (rect[0]+.75, rect[2]-.75):
            pier(m, x, y, top)

    low_roof(m, SOUTH, SOUTH_ROOF, south_top, -1)
    low_roof(m, NORTH, NORTH_ROOF, north_top, 1)
    plant(m)
    for side in (-1, 1):
        crown(m, side)
