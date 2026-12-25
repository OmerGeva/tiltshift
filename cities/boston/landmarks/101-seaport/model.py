"""101 Seaport Boulevard. A pale glass slab on the harbor side, a darker banded
block behind it, and a four-storey podium with a glazed atrium and roof garden.

Local +X runs east-southeast along Seaport Boulevard, +Y faces the harbor.
Outlines and roof levels follow the Boston 3D survey. Storey heights, bay
counts, base recesses and planting are estimates. See source.json.
"""
from zlib import crc32
from art import (glass, clear_glass, metal, ashlar, warm, lit, leaf)

PLACE = dict(name="101 Seaport", at=[-71.0454406, 42.3511745], angle=-29.1,
             group="tower", view=[0, 6, 32, 17.95, 63, 172], detail=60,
             replace=[[0, 0, 40, 50]])

# Survey roof levels
TERRACE, LEDGE, ROOF, PENTHOUSE = 21.8, 71.8, 77.1, 78.5
# Estimated storeys
SOFFIT, SIXTH = 10.4, 26.0
STOREY = (LEDGE-SIXTH)/12

PALE = glass("659dc4")
BLIND = glass("91bcd6")
DEEP = glass("507a98")
BAND = "3c5063"
SILL = glass("4c80a6")
BOX = glass("5b93ad")
WING = glass("4a6d80")
SHOP = glass("40525c")
CLEAR = clear_glass("a4cfd3")
FRAME = metal("a9bdc8")
DARK = metal("495a68")
WHITE = "e3e5e2"
STONE = ashlar("c3c3bc")
MEMBRANE = "c1c8c9"
GREY = "98a2a7"
ROOM = warm("5b8fb2")
DIM_ROOM = warm("48626f")
PLANT = (leaf("75864a"), leaf("8d8650"), leaf("647b45"))


def north(x):
    """The boulevard frontage is a little out of square with the tower."""
    return 35.27-(x+27.06)*.0305


def occupied(seed, floor, bay):
    """Offices light up in short runs. The same rooms stay on at both levels."""
    group = (bay+floor*5+seed)//3
    n = crc32(f"{seed}/{floor}/{group}".encode())
    return n % 100 < 17 and (n >> 9)+bay & 3 != 0


def curtain_wall(m, a, b, z, floors, storey, bays, paint, seed, banded, top=None):
    """One glass plane. Close up it gains mullions, sills and drawn blinds."""
    w = m.wall(a, b)
    top = z+floors*storey if top is None else top
    w.panel(w.length/2, z, w.length, top-z, paint, 0)
    step = w.length/bays
    low, tall = (.86, storey-1.02) if banded else (.8, storey-.9)
    for f in range(floors):
        level = z+f*storey
        if banded:
            w.panel(w.length/2, level, w.length, .74, BAND, .03)
        else:
            w.panel(w.length/2, level, w.length, .68 if m.detail else .5, SILL, .03)
        for i in range(bays):
            s = (i+.5)*step
            if occupied(seed, f, i):
                w.panel(s, level+low, step-.16, tall, DIM_ROOM if banded else ROOM, .05)
            elif m.detail and not banded and (i*37+f*53+i*f*11+seed) % 9 < 2:
                w.panel(s, level+low+tall*.32, step-.12, tall*.68, BLIND, .04)
    if m.detail:
        for i in range(bays+1):
            w.panel(min(max(i*step, .05), w.length-.05), z, .085, top-z,
                    DARK if banded else FRAME, .075)
        for f in range(floors):
            w.panel(w.length/2, z+f*storey, w.length, .07, DARK if banded else FRAME, .065)
    w.box(w.length/2, top-.16, w.length+.1, .2, .24, FRAME, .02)
    return w


def base(m):
    """Shops and lobby, set back below the oversailing glass box."""
    ring = [(-25.5, -33.7), (26.0, -34.3), (26.0, -2), (27.2, -2), (27.2, 32.0),
            (6.9, 32.6), (6.9, 25), (-15.7, 25), (-15.7, 32.4), (-24.2, 32.6),
            (-24.2, 19), (-25.5, 19)]
    m.prism(ring, -1.5, SOFFIT, STONE, cap=False)
    walls = m.walls(ring)
    # south, east (two runs), north shops, lobby return, lobby front, lobby side, west
    for i, bays in ((0, 9), (1, 5), (3, 6), (4, 4), (11, 9)):
        w = walls[i]
        step = w.length/bays
        for j in range(bays):
            s = (j+.5)*step
            service = i == 0 and j in (3, 4)
            on = not service and (j*5+i) % 7 in (0, 3)
            w.panel(s, .15, step-1.0, 4.4, "7d868a" if service else DIM_ROOM if on else SHOP, .05)
            w.panel(s, 6.3, step-1.3, 2.9, DIM_ROOM if (j*3+i) % 8 == 1 else SHOP, .05)
            if m.detail:
                if not service:
                    w.panel(s, 3.35, step-1.0, .1, DARK, .08)
                    w.panel(s, .15, .09, 4.4, DARK, .08)
                for t in (-.17, .17):
                    w.panel(s+t*step, 6.3, .08, 2.9, DARK, .08)
        if m.detail:
            w.box(w.length/2, 5.15, w.length, .3, .32, WHITE, .1)
    # Double-height glass at the Boston Wharf Road corner.
    for i in (8, 9):
        w = walls[i]
        w.panel(w.length/2, .1, w.length-.1, SOFFIT-.2, SHOP, .05)
        n = round(w.length/1.6)
        for j in range(n):
            if (j*3+i) % 4 == 0:
                w.panel((j+.5)*w.length/n, 5.4, w.length/n-.2, 3.6, DIM_ROOM, .07)
        if m.detail:
            for j in range(n+1):
                w.panel(min(max(j*w.length/n, .06), w.length-.06), .1, .1, SOFFIT-.2, FRAME, .1)
            w.panel(w.length/2, 5.0, w.length, .14, FRAME, .11)
    # White piers carry the overhang along the side street.
    for j in range(8):
        y = -32.6+j*8.9
        m.box(-26.55, y, -1.5, .62, .62, SOFFIT+1.5, WHITE, top=False, bottom=False)
    m.box(-17.0, north(-17)-.8, -1.5, .62, .62, SOFFIT+1.5, WHITE, top=False, bottom=False)
    if m.detail:
        for x, y in ((-26.2, 27), (-26.2, 9), (-26.2, -9), (17, 33.4), (-21, 34)):
            m.light(x, y, 7, 6.5, "ffd29a")


def podium(m):
    ring = [(-27.3, -34.54), (26.56, -35.23), (26.51, -1.75), (28.09, -1.79),
            (27.99, 32.9), (6.9, 33.55), (6.9, 25), (-15.7, 25),
            (-15.7, north(-15.7)), (-27.06, 35.27)]
    paints = [WING, WING, WING, WING, WING, None, None, None, BOX, BOX]
    bays = [34, 21, 1, 22, 14, 0, 0, 0, 8, 46]
    m.cap(ring, TERRACE, "cfcfc9")
    # The underside of the box, seen from the street.
    m.quad((-27.06, 35.27, SOFFIT), (-15.7, north(-15.7), SOFFIT),
           (-15.7, 32.4, SOFFIT), (-27.06, 32.4, SOFFIT), WHITE)
    m.quad((-27.06, 32.4, SOFFIT), (-24.2, 32.4, SOFFIT),
           (-24.2, -34.5, SOFFIT), (-27.3, -34.5, SOFFIT), WHITE)
    m.quad((6.9, 33.55, SOFFIT), (27.99, 32.9, SOFFIT),
           (27.2, 31.9, SOFFIT), (6.9, 32.5, SOFFIT), WHITE)
    m.quad((-27.3, -34.54, SOFFIT), (-25.5, -33.7, SOFFIT),
           (26.0, -34.3, SOFFIT), (26.56, -35.23, SOFFIT), WHITE)
    m.quad((26.0, -34.3, SOFFIT), (26.0, -2, SOFFIT),
           (26.51, -1.75, SOFFIT), (26.56, -35.23, SOFFIT), WHITE)
    m.quad((27.2, -2, SOFFIT), (27.2, 32, SOFFIT),
           (27.99, 32.9, SOFFIT), (28.09, -1.79, SOFFIT), WHITE)
    for i, w in enumerate(m.walls(ring)):
        if paints[i] is None:
            continue
        if bays[i] == 1:
            w.panel(w.length/2, SOFFIT, w.length, TERRACE-SOFFIT, paints[i], 0)
        else:
            curtain_wall(m, w.a, w.b, SOFFIT, 3, (TERRACE-SOFFIT)/3, bays[i],
                         paints[i], 3+i, i not in (8, 9), TERRACE)
        # Glass balustrade continuing the wall above the roof garden.
        w.box(w.length/2, TERRACE, w.length, .1, 1.12, paints[i], -.07)
        w.box(w.length/2, TERRACE+1.12, w.length+.06, .17, .09, FRAME, -.07)


def atrium(m):
    """Four storeys of clear glass below a shallow glazed shed roof."""
    x0, x1, back = -15.7, 6.9, 25
    fx0, fx1 = north(x0)-.8, north(x1)-.8
    low, high = 22.9, 24.7
    m.quad((x0, back, .3), (x1, back, .3), (x1, fx1, .3), (x0, fx0, .3), "bfc0b9")
    # Inner walls around the void.
    inner = m.wall((x1, back), (x0, back))
    inner.panel(inner.length/2, 0, inner.length, low, "a9b9bb", .02)
    m.wall((x1, fx1), (x1, back)).panel((fx1-back)/2, 0, fx1-back, low, "b9c4c3", .02)
    m.wall((x0, back), (x0, fx0)).panel((fx0-back)/2, 0, fx0-back, low, "b9c4c3", .02)
    for f, z in enumerate((.35, 5.6, 10.6, 14.4, 18.2)):
        inner.panel(inner.length/2, z-.3, inner.length, .4, WHITE, .06)
        for j in range(9):
            s = (j+.5)*inner.length/9
            on = (j*5+f*3) % 7 in (0, 3)
            inner.panel(s, z+.35, 2.1, 2.7, DIM_ROOM if on else SHOP, .06)
    # Front, roof and the low back edge above the terrace.
    m.quad((x1, fx1, 0), (x0, fx0, 0), (x0, fx0, high), (x1, fx1, high), CLEAR)
    m.quad((x0, back, low), (x1, back, low), (x1, fx1, high), (x0, fx0, high), CLEAR)
    for x, f in ((x0, fx0), (x1, fx1)):
        p, q, r, s = (x, back, TERRACE), (x, f, TERRACE), (x, f, high), (x, back, low)
        m.quad(*((p, q, r, s) if x == x1 else (q, p, s, r)), BOX)
    m.quad((x0, back, TERRACE), (x1, back, TERRACE), (x1, back, low), (x0, back, low), BOX)
    for a, b in (((x0, back, low), (x1, back, low)), ((x0, fx0, high), (x1, fx1, high)),
                 ((x0, back, low), (x0, fx0, high)), ((x1, back, low), (x1, fx1, high))):
        m.beam(a, b, .15, FRAME, 4)
    front = m.wall((x1, fx1), (x0, fx0))
    n = 12
    for j in range(n+1):
        if not m.detail and j % 3:
            continue
        t = j/n
        x, y = x0+(x1-x0)*t, fx0+(fx1-fx0)*t
        m.beam((x, back, low+.05), (x, y, high+.05), .075, FRAME, 4)
        front.panel(min(max(front.length*t, .07), front.length-.07), 0, .13, high, FRAME, .05)
        if m.detail and j % 2 == 0 and 0 < j < n:
            m.beam((x, back+.1, 21.4), (x, y-.2, 21.6), .1, WHITE, 4)
            m.beam((x, back+.1, 22.8), (x, (back+y)/2, 21.5), .08, WHITE, 4)
            m.beam((x, (back+y)/2, 21.5), (x, y-.2, 24.5), .08, WHITE, 4)
    if m.detail:
        for j in range(1, 13):
            front.panel(front.length/2, j*high/13, front.length, .07, FRAME, .06)
    # The flat white entrance canopy over the boulevard pavement.
    m.box(2.0, north(2)+1.3, 5.3, 11.5, 4.3, .4, WHITE, -.0305)
    for x in (-1.6, 2.0, 5.6):
        m.box(x, north(x)+1.4, 5.26, 1.5, .18, .05, lit("ffe6bd"), -.0305)
        if m.detail:
            m.light(x, north(x)+1.4, 2.4, 3.2, "ffd6a0")
    m.light(-4.4, 30, 8, 9, "ffdcae")


def garden(m):
    """Stepped planting trays between pale paving, simplified from the site."""
    # x, y, width, depth
    beds = [(-23.6, 26.5, 2.8, 9.5), (-22.6, 18.3, 3.4, 6.5), (-18.4, 28.2, 2.8, 8.4),
            (-17.4, 21.6, 4.4, 4.0), (-11.6, 20.6, 6.4, 5.2), (-4.6, 19.8, 6.6, 6.2),
            (1.8, 21.2, 5.4, 4.2), (9.6, 24.2, 3.4, 9.6), (13.8, 27.3, 4.4, 5.4),
            (11.2, 15.2, 5.2, 3.8), (16.8, 17.0, 5.4, 6.0), (21.8, 19.6, 4.2, 7.4)]
    for i, (x, y, w, d) in enumerate(beds):
        m.box(x, y, TERRACE+.01, w, d, .46, PLANT[i % 3], bottom=False)
        if m.detail:
            m.box(x+w*.17, y-d*.14, TERRACE+.47, w*.5, d*.44, .34, PLANT[(i+1) % 3], bottom=False)
    if m.detail:
        for x, y in ((-20.4, 14), (-9, 14.6), (3.5, 15.6), (18.5, 28), (22.6, 28.4), (24.6, 13.2)):
            m.box(x, y, TERRACE+.3, 2.3, .55, .14, "a58d70")
            m.box(x, y, TERRACE, 1.7, .3, .3, GREY, top=False, bottom=False)
        for x in (-20.4, -7, 7.2, 19.2):
            m.light(x, 16.6, TERRACE+.7, 3.2, "ffcf94")


def tower(m):
    # The fifth floor steps back behind white columns at garden level.
    foot = [(-24.9, -31.0), (25.6, -31.0), (25.6, -2.6), (26.9, -2.6), (26.9, 8.2),
            (-26.0, 8.2), (-26.0, -1.6), (-24.9, -1.6)]
    m.prism(foot, TERRACE, SIXTH, SHOP, cap=False)
    for i, w in enumerate(m.walls(foot)):
        n = max(1, round(w.length/1.55))
        for j in range(n):
            if occupied(41+i, 0, j):
                w.panel((j+.5)*w.length/n, TERRACE+.6, w.length/n-.15, 3.0, DIM_ROOM, .05)
            if m.detail:
                w.panel(j*w.length/n+.05, TERRACE, .08, SIXTH-TERRACE, FRAME, .07)
    for i in range(7):
        m.box(-26.4+i*8.8, 8.8, TERRACE, .6, .6, SIXTH-TERRACE, WHITE, top=False, bottom=False)

    ring = [(-25.85, -31.45), (26.5, -32.2), (26.5, -1.8), (27.97, -1.8),
            (27.97, 9.4), (-27.07, 9.4), (-27.07, -1.0), (-25.85, -1.0)]
    m.cap(ring[::-1], SIXTH, WHITE)
    m.cap(ring, LEDGE, GREY)
    # bays, dark banding, facade seed
    plan = [(34, True, 5), (20, True, 11), (1, True, 0), (7, False, 23),
            (36, False, 2), (7, False, 31), (1, True, 0), (20, True, 17)]
    for i, w in enumerate(m.walls(ring)):
        bays, banded, seed = plan[i]
        paint = DEEP if banded else PALE
        if bays == 1:
            w.panel(w.length/2, SIXTH, w.length, ROOF-SIXTH, BAND, 0)
            continue
        top = LEDGE+.95 if i == 0 else ROOF+.2
        curtain_wall(m, w.a, w.b, SIXTH, 12, STOREY, bays, paint, seed, banded, top)
        if i:
            # Mechanical screen, matching the glazing below it.
            w.panel(w.length/2, LEDGE, w.length, .74, BAND if banded else SILL, .03)
    # The end returns of the lower southern ledge.
    for x, sign in ((-25.85, 1), (26.5, -1)):
        m.box(x+sign*.13, -30.9, LEDGE, .2, 1.1, .95, DEEP, bottom=False)


def roof(m):
    # The top storey has a notch to the south and a cooling yard to the east.
    ring = [(-25.7, -30.4), (-4.3, -30.4), (-4.3, -20.4), (4.5, -20.4), (4.5, -30.4),
            (26.35, -30.4), (26.35, -3.46), (1.4, -3.46), (1.4, 9.25), (-26.92, 9.25),
            (-26.92, -.85), (-25.7, -.85)]
    m.prism(ring, LEDGE, ROOF, DARK, cap=MEMBRANE)
    if m.detail:
        for i in (0, 4):
            w = m.walls(ring)[i]
            for j in range(1, 14):
                w.panel(j*w.length/14, LEDGE, .08, ROOF-LEDGE, FRAME, .05)
    # Inner faces and coping of the screen around the cooling yard.
    m.box(14.6, 9.12, LEDGE, 26.4, .22, ROOF-LEDGE+.1, GREY, bottom=False)
    m.box(27.7, 3.7, LEDGE, .22, 10.8, ROOF-LEDGE+.1, GREY, bottom=False)
    m.box(27.1, -1.66, LEDGE, 1.3, .22, ROOF-LEDGE+.1, GREY, bottom=False)
    m.box(26.38, -2.6, LEDGE, .2, 1.7, ROOF-LEDGE+.1, GREY, bottom=False)
    # Three-cell cooling tower on a steel frame.
    m.box(15.7, 1.75, LEDGE+.9, 12.9, 6.4, 3.6, "b9c1c3")
    for j in range(3):
        x = 11.5+j*4.2
        m.column(x, 1.75, LEDGE+4.5, 1.75, .7, "d1d5d4", 16 if m.detail else 8, cap="59656c")
        if m.detail:
            m.column(x, 1.75, LEDGE+5.2, .42, .1, WHITE, 8)
            for a in range(3):
                m.box(x, 1.75, LEDGE+5.215, 3.0, .24, .03, "a8b2b6", a*1.0472, bottom=False)
    if m.detail:
        for x in (9.6, 15.7, 21.8):
            for y in (-1, 4.5):
                m.box(x, y, LEDGE, .3, .3, .9, DARK, top=False, bottom=False)
        m.box(5.2, 3.6, LEDGE, 3.4, 5.2, 1.7, "b3bbbd", bottom=False)
        m.box(25, 2.2, LEDGE, 2.0, 5.0, 2.2, "a7b0b4", bottom=False)
    # Lift overrun and air handling.
    m.prism([(-12.5, -18.34), (3.23, -18.34), (3.23, -5), (.35, -5), (.35, -3.55),
             (-3.59, -3.55), (-3.59, -5), (-12.5, -5)], ROOF, PENTHOUSE, "b9c1c3", cap=MEMBRANE)
    m.box(-1.84, -24.9, LEDGE, 3.2, 7.4, ROOF-LEDGE, "a7b0b4", bottom=False)
    if m.detail:
        for x, y, w, d, h in ((-16.6, -8.4, 4.6, 1.3, .9), (-16.2, -12.2, 4.6, 1.3, .9),
                              (-18.2, -10.3, 1.2, 2.6, .7), (6.6, -10.5, 1.5, 7.4, 1.0),
                              (9.6, -7.4, 4.8, 1.5, 1.0), (14.6, -6.8, 4.6, 1.5, .8)):
            m.box(x, y, ROOF, w, d, h, "c5cbcb", bottom=False)
        for i in range(5):
            m.box(-1.84, -27.7+i*1.4, ROOF, 2.9, .5, .16, DARK, bottom=False)
        # Davit sockets for window cleaning.
        for x in range(-22, 25, 9):
            m.box(x, -28.9, ROOF, .35, .35, .3, GREY, bottom=False)
        for y in range(-25, -5, 6):
            m.box(-24.4, y, ROOF, .35, .35, .3, GREY, bottom=False)
            m.box(25, y, ROOF, .35, .35, .3, GREY, bottom=False)


def build(m):
    base(m)
    podium(m)
    atrium(m)
    garden(m)
    tower(m)
    roof(m)
