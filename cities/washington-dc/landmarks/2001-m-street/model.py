"""2001 M Street NW, a glass corner office with a recessed two-storey lobby."""
from math import hypot

from art import (
    clear_glass, edges, glass, lit_stone, metal, rectangle, warm, washed, window,
)

PLACE = dict(
    name="2001 M Street",
    at=[-77.0452424, 38.9061506],
    angle=0,
    group="building",
    order=140,
    detail=62,
    replace=[[0, 0, 6, 6]],
    anchor=[0, -4, 39.6],
    view=[1, -4, 15, 17.75, 57, -42],
)

# Survey plan. Counterclockwise from the M Street and 20th Street corner.
NORTH = 1
SOUTH = 5
PLAN = [(17.0, -41.3), (16.5, 46.2), (-10.7, 46.2),
        (-11.2, 20.2), (-18.3, 20.4), (-19.7, -41.3)]
ROOF = 34.24
PARAPET = 34.72
CROWN = 38.57
LOBBY = 6.4
DOORS = (-6.3, 10.2)
# Tall ground floor, six office floors, then two taller floors at the top.
LINES = [4.95, 8.3, 11.65, 15.0, 18.35, 21.7, 25.05, 29.65]

SKIN = glass("87a4b3")
ROOMS = [warm("8ba5b1"), window("87a2b0"), warm("829dab")]
DARK = metal("34424c")
LEDGE = metal("4a5e6b")
MULLION = metal("6a8291")
JOINT = metal("222d35")
COPING = metal("98a4a9")
STEEL = metal("8f9291")
BRONZE = metal("8c7f70")
PAVER = "cfc8b9"
SEDUM = "85846a"
HEDGE = "647c4b"
STONE = lit_stone("c8b69c")


def inset(ring, d):
    """Offset a counterclockwise plan inward, keeping its corners square."""
    out = []
    for i, (x, y) in enumerate(ring):
        px, py = ring[i-1]
        qx, qy = ring[(i+1) % len(ring)]
        a, b = hypot(x-px, y-py), hypot(qx-x, qy-y)
        ux, uy, vx, vy = (x-px)/a, (y-py)/a, (qx-x)/b, (qy-y)/b
        t = d/(1+ux*vx+uy*vy)
        out.append((x-t*(uy+vy), y+t*(ux+vx)))
    return out


def rim(m, ring, low, top, width, paint):
    """A parapet: flat coping and the upstand seen from inside the roof."""
    inner = inset(ring, width)
    m.cap(ring, top, paint, holes=[inner[::-1]])
    m.sides(inner[::-1], low, inner[::-1], top, paint)
    return inner


def green_roof(m, ring, z, border):
    bed = inset(ring, border)
    m.cap(ring, z, PAVER, holes=[bed[::-1]])
    m.cap(bed, z, SEDUM)


def curtain_wall(m, w, bays, joints, opening=None):
    """Slim mullions, storey lines and a few wide shadow joints."""
    step = w.length/bays
    lines = LINES+([2.5] if m.detail else [])
    for z in lines:
        spans = [(0, w.length)]
        if opening and z < LOBBY:
            spans = [(0, opening[0]), (opening[1], w.length)]
        for a, b in spans:
            w.panel((a+b)/2, z-.07, b-a, .2, LEDGE, .15)
    for i in range(1, bays):
        s = i*step
        wide = i in joints
        if not (wide or m.detail):
            continue
        # The entrance portal interrupts the lowest two storeys.
        low = LOBBY+.7 if opening and opening[0]-.5 < s < opening[1]+.5 else -3
        if wide:
            low = max(low, LINES[0])
        w.panel(s, low, .27 if wide else .12, PARAPET-.4-low,
                JOINT if wide else MULLION, .22 if wide else .19)
    if m.detail:
        # The pale spandrel line below the two tall upper ceilings.
        for z in (28.55, 33.55):
            w.panel(w.length/2, z, w.length, .1, MULLION, .16)


def rooms(w, bays, side, opening=None):
    """Scattered occupied rooms, one to three panes wide, at both scales."""
    step = w.length/bays
    floors = list(zip([-1]+LINES, LINES+[PARAPET-.5]))
    for j, (low, top) in enumerate(floors):
        i = 0
        while i < bays:
            pick = (i*37+j*61+side*29+i*j*7) % 23
            size = 1+pick % 3
            if pick > 5 or i+size > bays or not j:
                i += 1
                continue
            for k in range(i, i+size):
                s = (k+.5)*step
                if opening and j < 2 and opening[0]-1.5 < s < opening[1]+1.5:
                    continue
                w.panel(s, low+.45, step-.2, top-low-1.05,
                        ROOMS[(pick+j) % 3], .08)
            i += size+2


def lobby(m, east):
    """Glass fins, round metal columns and stone set within a steel portal."""
    a, b = (y-PLAN[0][1] for y in DOORS)
    c, width = (a+b)/2, b-a
    depth = 5.2
    ends = [east.xy(a), east.xy(b), east.xy(b, -depth), east.xy(a, -depth)]
    p, q, r, s = ends
    # Interior faces look back toward 20th Street.
    m.quad((*s, .2), (*r, .2), (*r, LOBBY), (*s, LOBBY), STONE)
    m.quad((*p, .2), (*s, .2), (*s, LOBBY), (*p, LOBBY), STEEL)
    m.quad((*r, .2), (*q, .2), (*q, LOBBY), (*r, LOBBY), STEEL)
    m.cap([p, q, r, s], .2, "77736d")
    m.cap([p, s, r, q], LOBBY, washed("eee0c8"))
    # Entrance landing and steps follow the fall of 20th Street.
    east.box(c, -2.5, width, 1.45, 2.7, PAVER, .72)
    for u in (a-.3, b+.3):
        east.box(u, -2.5, .6, 1.5, LOBBY+2.5, STEEL, .72)
    east.box(c, LOBBY, width+1.2, 2.1, .62, STEEL, 1.02)
    for u in (.27, .73):
        m.column(*east.xy(a+width*u, -1.6), .2, .55, LOBBY-.2, BRONZE,
                 16 if m.detail else 8, cap=False)
    if not m.detail:
        return
    for i in range(3):
        east.box(a+4.2, -2.5, 8.4, .4, 2.54-.16*i, PAVER, 1.64+.4*i)
    n = 11
    for i in range(n+1):
        u = a+width*i/n
        x, y = east.xy(u, -.3)
        m.box(x, y, .2, .045, .5, LOBBY-.2, metal("628a91"), east.angle, bottom=False)
    east.panel(c, .2, width, LOBBY-.2, clear_glass("a9d1d8"), -.04)
    # Revolving door between two swing doors.
    x, y = east.xy(c, -.05)
    m.column(x, y, .2, .95, 2.4, glass("58747a"), 14, cap=DARK)
    for d in (-2.1, 2.1):
        east.panel(c+d, .2, 1.6, 2.45, glass("3f555b"), .02)
    east.box(c, 2.65, 6.1, .22, .16, DARK, .1)
    for u in (.2, .5, .8):
        m.light(*east.xy(a+width*u, -2.2), LOBBY-.4, 5.5, "ffcf94", True)


def base_shell(m):
    """Cut the lobby from the lower shell, then carry the offices over it."""
    east = m.wall(PLAN[0], PLAN[1])
    a, b = (y-PLAN[0][1] for y in DOORS)
    notch = [PLAN[0], east.xy(a), east.xy(a, -5.25), east.xy(b, -5.25), east.xy(b)]
    lower = notch+PLAN[1:]
    for i, (u, v) in enumerate(edges(lower)):
        if i not in (1, 2, 3):
            m.quad((*u, -3), (*v, -3), (*v, LOBBY), (*u, LOBBY), SKIN)
    m.prism(PLAN, LOBBY, PARAPET, SKIN, cap=False)
    walls = m.walls(PLAN)
    curtain_wall(m, east, 54, {6, 12, 18, 30, 36, 42, 48}, (a, b))
    curtain_wall(m, walls[SOUTH], 23, {4, 8, 18})
    curtain_wall(m, walls[4], 38, {8, 20, 30})
    curtain_wall(m, walls[3], 5, set())
    curtain_wall(m, walls[2], 16, {8})
    for i, bays in ((0, 54), (5, 23), (4, 38), (2, 16)):
        rooms(walls[i], bays, i, (a, b) if not i else None)
    # The neighbouring apartment block closes most of the north end.
    north = walls[NORTH]
    north.panel(7.9, -3, 15.8, 31.8, metal("7b878c"), .02)
    open_end = m.wall(north.xy(15.8), PLAN[2])
    curtain_wall(m, open_end, 7, set())
    rooms(open_end, 7, NORTH)
    for w in walls:
        w.panel(w.length/2, PARAPET-.4, w.length, .4, COPING, .26)
    lobby(m, east)
    # Vehicle entry at the uphill end of the 20th Street front.
    east.panel(82.3, -1, 6.1, 5.95, metal("4b5355"), .3)
    if m.detail:
        east.panel(82.3, -1, 5.2, 5.3, "2c3336", .36)
        for i in range(5):
            east.panel(82.3, 2.1+i*.45, 5.2, .06, metal("596368"), .43)
    # Two shopfront doors on M Street.
    if m.detail:
        for s in (13.6, 15.2):
            walls[SOUTH].panel(s, -1.2, 1.35, 3.6, glass("293a42"), .28)
        walls[SOUTH].box(14.4, 2.45, 3.4, .5, .18, STEEL, .25)


def cooling_well(m):
    """Three fans in the open enclosure at the penthouse's north end."""
    ring = rectangle(3.6, 32.4, 14.2, 11.2)
    m.sides(ring, ROOF, ring, CROWN-.3, metal("7d898f"))
    inner = rim(m, ring, ROOF+1.4, CROWN-.3, .3, COPING)
    m.cap(inner, ROOF+1.4, "59636a")
    for i in range(3):
        y = 28.9+i*3.4
        m.box(6.6, y, ROOF+1.4, 5.5, 2.8, 1.65, metal("9ba9ae"), bottom=False)
        m.column(6.6, y, ROOF+3.05, 1.12, .22, "39444b", 14 if m.detail else 8)
        if m.detail:
            m.column(6.6, y, ROOF+3.27, .32, .1, "a7b1b4", 8)
            for d in (-1.55, 1.55):
                m.box(6.6+d, y, ROOF+3.05, .16, 2.9, .16, "e0e2df", bottom=False)
    m.box(-.9, 35.2, ROOF+1.4, 3.1, 1.9, 1.3, "dde0dd", bottom=False)
    if m.detail:
        m.box(-.9, 31.4, ROOF+1.4, 2.7, 2.6, .8, "b9b3a7", bottom=False)


def penthouse(m):
    """Set-back rooftop floor with its own planted roof and access hatches."""
    ring = [(10.7, -14.6), (10.7, 26.8), (-3.5, 26.8), (-3.5, 16.2),
            (-11.6, 16.2), (-11.6, -14.6)]
    m.sides(ring, ROOF, ring, CROWN, metal("8d999d"))
    inner = rim(m, ring, CROWN-.32, CROWN, .3, COPING)
    green_roof(m, inner, CROWN-.32, 1.05)
    walls = m.walls(ring)
    # The rooms open south to the terrace.
    south = walls[5]
    south.panel(south.length/2, ROOF+.15, south.length-.5, 3.3, SKIN, .07)
    for i in (1, 2, 5, 8):
        south.panel(.25+(south.length-.5)*(i+.5)/11, ROOF+.3, 1.75, 2.8, ROOMS[i % 3], .14)
    walls[0].panel(12.5, ROOF+.5, 24, 2.7, SKIN, .07)
    for i in (2, 3, 7, 11):
        walls[0].panel(.5+24*(i+.5)/15, ROOF+.65, 1.35, 2.3, ROOMS[i % 3], .14)
    if m.detail:
        for i in range(12):
            south.panel(.25+(south.length-.5)*i/11, ROOF+.15, .09, 3.3, DARK, .22)
        for i in range(16):
            walls[0].panel(.5+24*i/15, ROOF+.5, .09, 2.7, DARK, .22)
        for i in range(1, 7):
            for k, w in enumerate(walls[2:5]):
                w.panel(w.length/2, ROOF+i*.6, w.length, .06, "77848a", .08)
    z = CROWN-.3
    # A long overrun, one skylight and small paired hatches.
    m.box(-3.6, 3.0, z, 4.0, 10.2, .8, "aeb0aa", top=PAVER, bottom=False)
    if m.detail:
        m.box(-3.6, 3.0, z+.8, 2.3, 8.4, .06, "d8c18e", bottom=False)
    m.box(-.5, 12.6, z, 3.2, 1.5, .5, COPING, top=glass("a8c2c9"), bottom=False)
    for x, y in ((-8.2, 11.7), (-10.1, 9.5), (-9.7, -7.2), (-9.7, -9.1)):
        m.box(x, y, z, 1.6, 1.4, .7, COPING, top="a9bbc1", bottom=False)


def terrace(m):
    """Timber deck, pergola and seating behind a low hedge."""
    z = ROOF+.02
    m.box(-1, -19.7, z, 24.6, 10.0, .22, "8d8172", bottom=False)
    m.box(-1, -25.7, z, 26.8, 1.8, 1.15, HEDGE, bottom=False)
    for x, d in ((-14.3, 11.4), (12.3, 11.4)):
        m.box(x, -19.1, z, 1.0, d, .8, HEDGE, bottom=False)
    z += .22
    # Open pergola along the penthouse, over the west half of the deck.
    x0, x1, y0, y1 = -11.4, .9, -18.9, -14.8
    for y in (y0, y1):
        m.beam((x0, y, z+2.8), (x1, y, z+2.8), .12, COPING, 4)
    for i in range(5):
        x = x0+(x1-x0)*i/4
        m.beam((x, y0, z+2.8), (x, y1, z+2.8), .1, COPING, 4)
        m.beam((x, y0, z), (x, y0, z+2.8), .09, COPING, 4)
    if not m.detail:
        return
    for i in range(15):
        y = y0+(y1-y0)*(i+.5)/15
        m.box((x0+x1)/2, y, z+2.86, x1-x0, .09, .09, "a7a092", bottom=False)
    tables = [(-9, -22.3), (-4.5, -22.5), (-.8, -22.2), (3, -22.4), (7.8, -22.2),
              (2.8, -17.4), (8, -17.3)]
    for i, (x, y) in enumerate(tables):
        m.box(x, y, z, 1.5, 1.5, .72, "b99c80", bottom=False)
        for d in (-1.35, 1.35):
            if i % 2:
                m.box(x+d, y, z, .6, 1.2, .5, "eee9dd", bottom=False)
            else:
                m.box(x, y+d, z, 1.2, .6, .5, "eee9dd", bottom=False)
    for x in (-7.5, 0, 7.5):
        m.light(x, -20.3, z+2.3, 3.2, "ffc98a", False)


def build(m):
    base_shell(m)
    deck = rim(m, PLAN, ROOF, PARAPET, .42, COPING)
    green_roof(m, deck, ROOF, 1.25)
    penthouse(m)
    cooling_well(m)
    terrace(m)
