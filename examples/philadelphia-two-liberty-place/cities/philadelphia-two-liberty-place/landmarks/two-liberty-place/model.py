"""Two Liberty Place, 50 South 16th Street, Philadelphia."""
from art import ashlar, edges, glass, metal, rectangle, warm, window

# Metres from the crown's axis, with Chestnut Street on the south side.
# Outline, terraces and roof planes were fitted to the federal laser survey.
ARM, BAY = 20.1, 10.9          # Gabled bays, half depth and half width
FLANK, CORE = 19.4, 15.5
SOUTH, NORTH = -24.5, 41.5
BASE, WING, STEP, TERRACE = 15.4, 116.0, 146.4, 176.8
FLOOR = (STEP-BASE)/34
APEX, SLOPE = 241.2, .93       # Crown: APEX - SLOPE * (|x| + |y|)
RIDGE, EAVE, FALL = 213.8, 202.2, 1.1
TOP = 247.5                    # Last laser returns at 246.6, below the published 258.5


def mirrored(half):
    """Complete a counterclockwise outline from its eastern half."""
    return half + [(-x, y) for x, y in half[::-1]]


LOWER = mirrored([(BAY, SOUTH), (BAY, -23.7), (FLANK, -23.7), (FLANK, -BAY), (ARM, -BAY),
                  (ARM, BAY), (FLANK, BAY), (FLANK, 25), (18.4, 25), (18.4, 40.5),
                  (BAY, 40.5), (BAY, NORTH)])
MIDDLE = mirrored([(BAY, SOUTH), (BAY, -23.7), (FLANK, -23.7), (FLANK, -BAY), (ARM, -BAY),
                   (ARM, BAY), (FLANK, BAY), (FLANK, 25), (18.4, 25), (18.4, 31.5),
                   (15.4, 31.5), (15.4, 40.5), (BAY, 40.5), (BAY, NORTH)])
UPPER = mirrored([(BAY, SOUTH), (BAY, -23.7), (15.6, -23.7), (15.6, -15.3), (FLANK, -15.3),
                  (FLANK, -BAY), (ARM, -BAY), (ARM, BAY), (FLANK, BAY), (FLANK, 15.3),
                  (15.6, 15.3), (15.6, 23.9), (BAY, 23.9), (BAY, 24.7)])
# The street storeys fill out to 16th Street, leaving a ledge above.
LEDGE = 15.9
PLINTH = [(-BAY, SOUTH), (20, SOUTH), (20, -BAY), (20.5, -BAY), (20.5, BAY), (20, BAY),
          (20, NORTH), (-BAY, NORTH), (-BAY, 40.5), (-18.4, 40.5), (-18.4, 25), (-FLANK, 25),
          (-FLANK, BAY), (-ARM, BAY), (-ARM, -BAY), (-FLANK, -BAY), (-FLANK, -23.7), (-BAY, -23.7)]
# The Chestnut Street glasshouse, measured in the same survey.
PAVILION = [(-18.6, -33.3), (3, -33.3), (6, -34), (10.6, -28.4), (10.6, -23.7), (-18.6, -23.7)]

PLACE = dict(name="Two Liberty Place", at=[-75.16744715, 39.95168909],
             group="building", angle=-9.25, view=[0, 4, 118, 16.8, 62, -39],
             detail=44, anchor=[0, 0, 251], replace=[PLINTH, PAVILION],
             lot=dict(ground=[(-20.6, -34.8), (6.5, -34.8), (21, -26), (21.5, -11.5), (21.5, 11.5),
                              (21, 42.5), (-19.4, 42.5), (-21.3, 11.5), (-21.3, -11.5)],
                      surface="plaza"))

BLUE = glass("4b7fae")
CROWN = glass("5b91bb")
GRID = glass("55748e")
GRID_FAR = glass("6c879c")
SLOPED = glass("3f6382")
STONE = ashlar("aaa9aa")
JOINT = ashlar("6a7079")
BAR = metal("a9b7c2")
DARK = ashlar("55585f")
COURSE = metal("6f8da0")
PORTAL = ashlar("e2dfd7")
PANE = glass("344654")
WHITE = metal("d7dde0")
ROOF = "8f9294"
PLANT = metal("737a7f")
LAMPS = [window("6388a6"), warm("5c84a8"), warm("70899b")]
DOOR = window("8b8a84")


def crown(x, y):
    return APEX - SLOPE*(abs(x)+abs(y))


def occupied(face, floor, bay):
    """A few neighbouring rooms per storey, the same at both scales."""
    cluster = (face*37 + floor*53 + (bay//3)*29 + floor*floor*7) % 17
    room = (face*11 + floor*5 + bay*7) % 5
    return cluster < 3 and room < 3


def rooms(m, wall, face, floor, z, height, width, start=0., out=.16):
    count = max(1, round(width/1.65))
    pitch = width/count
    for i in range(count):
        if occupied(face, floor, i):
            wall.panel(start+pitch*(i+.5), z, pitch-.3, height, LAMPS[(face+floor+i) % 3], out)


def banded(m, wall, face, bottom, top):
    """Ribbon windows between paired courses of stone, one storey each."""
    count = round((top-bottom)/FLOOR)
    height = (top-bottom)/count
    for f in range(count):
        z = bottom+f*height
        wall.panel(wall.length/2, z+height-1.62, wall.length, 1.62, STONE, .1)
        if m.detail:
            wall.panel(wall.length/2, z+height-1.0, wall.length, .3, JOINT, .17)
        rooms(m, wall, face, round(z/FLOOR), z+.2, 1.8, wall.length)


def gridded(m, wall, face, bottom, top, gable=False):
    """The broad centre bay. Stone quoins, five-storey panels and a fine grid."""
    c, w = wall.length/2, wall.length
    clear = w-2.9
    for s in (.72, w-.72):
        wall.panel(s, bottom, 1.44, top-bottom, STONE, .14)
        if m.detail:
            n = round((top-bottom)/FLOOR)
            for f in range(n):
                wall.panel(s, bottom+(f+.24)*(top-bottom)/n, .85, 1.35, PANE, .2)
    z = TERRACE-5*FLOOR*8
    while z < top+1:
        if z > bottom+2:
            wall.panel(c, z-1.55, clear, 1.55, STONE, .2)
        z += 5*FLOOR
    if m.detail:
        for i in range(1, 12):
            s = 1.45+clear*i/12
            high = top + (min(s, w-s)-1)*(RIDGE-EAVE)/BAY - 1.7 if gable else top
            wall.panel(s, bottom, .2 if i % 2 else .3, high-bottom, BAR, .13)
        f = int(bottom/FLOOR)+1
        while TERRACE-(45-f)*FLOOR < top-.5:
            z = TERRACE-(45-f)*FLOOR
            if z > bottom+.5 and (45-f) % 5:
                wall.panel(c, z-.32, clear, .32, BAR, .1)
            f += 1
    for f in range(60):
        z = TERRACE-(46-f)*FLOOR+.25
        if z > bottom and z+3 < top and (46-f) % 5 != 1:
            rooms(m, wall, face+20, f, z, 2.7, clear, 1.45, .17)


def shell(m, ring, bottom, top, offset):
    """Outer walls. Short returns are solid stone, broad bays carry the grid."""
    for i, wall in enumerate(m.walls(ring)):
        wide = wall.length > 2*BAY-.1
        short = wall.length < 2
        tint = STONE if short else (GRID if m.detail else GRID_FAR) if wide else BLUE
        m.quad(wall.pt(0, bottom), wall.pt(wall.length, bottom),
               wall.pt(wall.length, top), wall.pt(0, top), tint)
        if not wide and not short:
            banded(m, wall, i+offset, bottom, top)


def gable(m, turn, base):
    """One gabled arm. The roof falls outward parallel to the crown above."""
    def p(across, out, z):
        for _ in range(turn):
            across, out = -out, across
        return across, out, z

    # `out` is negative here, so an unturned arm faces Chestnut Street.
    inner = FALL*(ARM-CORE)
    a, b = p(-BAY, -ARM, 0)[:2], p(BAY, -ARM, 0)[:2]
    wall = m.wall(a, b)
    face = GRID if m.detail else GRID_FAR
    m.quad(p(-BAY, -ARM, base), p(BAY, -ARM, base), p(BAY, -ARM, EAVE), p(-BAY, -ARM, EAVE), face)
    m.tri(p(-BAY, -ARM, EAVE), p(BAY, -ARM, EAVE), p(0, -ARM, RIDGE), face)
    gridded(m, wall, turn, base, EAVE, True)
    for side in (-1, 1):
        rim = [p(side*BAY, -ARM-.2, EAVE-1.9), p(0, -ARM-.2, RIDGE-2), p(0, -ARM-.2, RIDGE+.1),
               p(side*BAY, -ARM-.2, EAVE+.1)]
        m.quad(*(rim if side < 0 else rim[::-1]), STONE)
        roof = [p(side*BAY, -ARM, EAVE), p(0, -ARM, RIDGE), p(0, -CORE, RIDGE+inner),
                p(side*BAY, -CORE, EAVE+inner)]
        m.quad(*(roof if side > 0 else roof[::-1]), SLOPED)
        cheek = [p(side*BAY, -ARM, TERRACE), p(side*BAY, -CORE, TERRACE),
                 p(side*BAY, -CORE, EAVE+inner), p(side*BAY, -ARM, EAVE)]
        m.quad(*(cheek if side > 0 else cheek[::-1]), CROWN)
        m.beam(p(side*BAY, -ARM, EAVE+.1), p(0, -ARM, RIDGE+.1), .24, WHITE, 4)
        if m.detail:
            for t in (.25, .5, .75):
                m.wire(p(side*BAY*(1-t), -ARM, EAVE+(RIDGE-EAVE)*t+.1),
                       p(side*BAY*(1-t), -CORE, EAVE+(RIDGE-EAVE)*t+inner+.1), .07, BAR)
            for t in (.33, .67):
                out = -ARM+(ARM-CORE)*t
                m.wire(p(side*BAY, out, EAVE+inner*t+.1), p(0, out, RIDGE+inner*t+.1), .07, BAR)


def top(m):
    """Square glass lantern under four planar diamonds and a white finial."""
    square = rectangle(0, 0, 2*CORE, 2*CORE)
    low, middle, apex = crown(CORE, CORE), crown(CORE, 0), (0, 0, APEX)
    mids = [(0, -CORE), (CORE, 0), (0, CORE), (-CORE, 0)]
    for i, ((a, b), mid) in enumerate(zip(edges(square), mids)):
        m.quad((*a, TERRACE), (*b, TERRACE), (*b, low), (*a, low), CROWN)
        m.tri((*a, low), (*b, low), (*mid, middle), CROWN)
        after = mids[(i+1) % 4]
        m.quad((*mid, middle), (*b, low), (*after, middle), apex, SLOPED)
        for q in (a, b):
            m.beam((*q, low), (*mid, middle), .3, WHITE, 4)
        m.beam((*mid, middle), apex, .2, WHITE, 4)
        wall = m.wall(a, b)
        # The glass between the arms, with a light course at each storey.
        for f in range(1, 9):
            z = TERRACE+f*FLOOR
            for s in (2.3, wall.length-2.3):
                if m.detail:
                    wall.panel(s, z-.45, 4.6, .45, BAR, .1)
                if occupied(i+31, f, int(s)):
                    wall.panel(s, z-2.9, 1.5, 2.2, LAMPS[f % 3], .13)
        if m.detail:
            for f in range(10, 13):
                z = TERRACE+f*FLOOR
                half = CORE if z < low else (middle-z)/SLOPE
                if half > 1:
                    wall.panel(CORE, z-.4, 2*half, .4, BAR, .1)
            # Chevron glazing bars meet on the crease below the finial.
            m.wire((*b, low+.12), (0, 0, APEX+.1), .1, BAR)
            for k in range(1, 8):
                t = k/8
                crease = (b[0]*t, b[1]*t, crown(b[0]*t, b[1]*t)+.1)
                for q in (mid, after):
                    m.wire((q[0]*t, q[1]*t, crown(q[0]*t, q[1]*t)+.1), crease, .08, BAR)
    # A short finial. Its last survey returns are near 246.6 m.
    for r, z, s, high in ((2.35, 236.8, 1.2, 240.6), (1.2, 240.6, .6, 244.2)):
        m.prism(rectangle(0, 0, 2*r, 2*r), z, high, WHITE, cap=False, roof=rectangle(0, 0, 2*s, 2*s))
    m.box(0, 0, 244.2, 1.4, 1.4, .2, WHITE)
    for x, y in rectangle(0, 0, 1.1, 1.1):
        m.beam((x, y, 244.4), (x*.12, y*.12, TOP), .16, WHITE, 4, .1)
    if m.detail:
        for x, y in rectangle(0, 0, 4.9, 4.9):
            m.box(x, y, 236.4, .55, .55, .9, BAR)


def terraces(m):
    m.cap(MIDDLE, STEP, ROOF)
    m.cap(UPPER, TERRACE, ROOF)
    for s in (-1, 1):
        m.quad(*[(s*x, y, WING) for x, y in
                 [(15.4, 31.5), (18.4, 31.5), (18.4, 40.5), (15.4, 40.5)][::s]], ROOF)
    # Twelve cooling fans stand in two rows on the north wing.
    m.box(0, 37.7, STEP, 27.5, 3.1, 1.5, PLANT, bottom=False)
    m.box(6.9, 33.9, STEP, 13.7, 3, 1.5, PLANT, bottom=False)
    m.box(-6.9, 34.2, STEP, 13.2, 3.3, .3, "4c5359", bottom=False)
    if m.detail:
        fans = [(-12+3.43*i, 37.7) for i in range(8)]+[(1.72+3.43*i, 33.9) for i in range(4)]
        for x, y in fans:
            m.column(x, y, STEP+1.5, 1.35, .35, WHITE, 8, cap="4c5359")
        for y in (29.4, 30.2):
            m.box(0, y, STEP+.4, 25, .32, .32, WHITE, bottom=False)
        # Planting around the private south terrace.
        for x, y, w, d in ((0, -23.1, 26, .8), (-14.6, -19.5, .8, 6), (14.6, -19.5, .8, 6)):
            m.box(x, y, TERRACE, w, d, .75, "667954", bottom=False)


def base(m):
    """Dark granite street storeys, tall pale portals and square windows."""
    m.cap(PLINTH, LEDGE, ROOF)
    for i, wall in enumerate(m.walls(PLINTH)):
        m.quad(wall.pt(0, 0), wall.pt(wall.length, 0), wall.pt(wall.length, LEDGE), wall.pt(0, LEDGE), DARK)
        east, south = wall.a[0] > 0 and abs(wall.cs) < .1, wall.cs > .9 and wall.a[1] < 0
        if not (east or south) or wall.length < 2:
            continue
        c, w = wall.length/2, wall.length
        for z in (4.7, 9.1, 14.7) if m.detail else (9.1, 14.7):
            wall.panel(c, z, w, .38, COURSE, .1)
        n = max(1, round(w/5.4))
        for j in range(n):
            s = w*(j+.5)/n
            tall = (i+j) % 2 == 0
            if wall.a == (20, BAY) and j == 3:
                # Garage mouth near the north end of the 16th Street front.
                wall.panel(s, 0, 4.9, 4.3, "30343a", .16)
            elif tall:
                wall.panel(s, 0, 3.8, 9, PORTAL, .16)
                wall.panel(s, .1, 2.7, 8.1, PANE, .22)
                wall.panel(s, .3, 2.4, 2.9, DOOR, .28)
                if m.detail:
                    for z in (3.3, 5.8):
                        wall.panel(s, z, 2.7, .22, PORTAL, .3)
            else:
                wall.panel(s, .3, 3.5, 4.1, PANE, .16)
                wall.panel(s, 5.4, 3.5, 3.4, PANE, .16)
            if m.detail:
                wall.panel(s, 10.6, 2.8, 2.8, COURSE, .16)
            wall.panel(s, 10.9, 2.2, 2.2, PANE, .22)
    # Glass canopy at the 16th Street door.
    m.box(22.1, 2, 7.8, 3.4, 5.4, .22, metal("9fb8c0"))
    m.light(22, 2, 4, 8, "ffd19a")


def glasshouse(m):
    """The entrance pavilion on Chestnut Street, ending in a faceted prow."""
    pane, frame = glass("7196a3"), metal("a9bcc0")
    a, b, c, d = (-18.6, -23.7, 15.1), (-18.6, -33.3, 10.7), (3, -33.3, 10.7), (0, -24.4, 15.1)
    peak, tip, side, back = (3, -24.5, 18), (6, -34, 6.3), (10.6, -28.4, 6.3), (10.6, -24, 10.6)
    m.quad(a, b, c, d, pane)
    for face in ((d, c, peak), (c, tip, peak), (tip, side, peak), (side, back, peak)):
        m.tri(*face, SLOPED)
    foot = [b, c, tip, side, back]
    for p, q in zip([a]+foot, foot):
        m.quad((p[0], p[1], 0), (q[0], q[1], 0), q, p, PANE)
        if m.detail:
            m.beam((p[0], p[1], p[2]), q, .16, frame, 4)
            m.beam((q[0], q[1], 0), q, .16, frame, 4)
    for p in (c, tip, side):
        m.beam(p, peak, .17, frame, 4)
    front = m.wall(b[:2], c[:2])
    for i in range(7):
        s = front.length*(i+.5)/7
        if i % 3 != 1:
            front.panel(s, .3, 2.3, 3.2, DOOR, .08)
        if m.detail:
            x = b[0]+front.length*i/7
            m.wire((x, b[1], b[2]+.1), (min(x, -.2), a[1], a[2]+.1), .08, frame)
            front.panel(front.length*i/7+.1, 0, .2, 10.6, frame, .1)
    if m.detail:
        for t in (.33, .67):
            m.wire((a[0], a[1]+(b[1]-a[1])*t, a[2]+(b[2]-a[2])*t+.1),
                   (d[0]+(c[0]-d[0])*t, d[1]+(c[1]-d[1])*t, d[2]+(c[2]-d[2])*t+.1), .08, frame)
        front.panel(front.length/2, 4.3, front.length, .3, frame, .12)
    m.light(-7, -34.2, 3.5, 8, "ffd19a")


def build(m):
    base(m)
    shell(m, LOWER, BASE, WING, 0)
    shell(m, MIDDLE, WING, STEP, 0)
    shell(m, UPPER, STEP, TERRACE, 0)
    gridded(m, m.wall((-BAY, SOUTH), (BAY, SOUTH)), 5, BASE, TERRACE)
    gridded(m, m.wall((BAY, NORTH), (-BAY, NORTH)), 6, BASE, STEP)
    gridded(m, m.wall((BAY, 24.7), (-BAY, 24.7)), 7, STEP, TERRACE)
    for wall, face in ((m.wall((ARM, -BAY), (ARM, BAY)), 1), (m.wall((-ARM, BAY), (-ARM, -BAY)), 3)):
        gridded(m, wall, face, BASE, TERRACE)
    for turn in range(4):
        gable(m, turn, TERRACE)
    top(m)
    terraces(m)
    glasshouse(m)
