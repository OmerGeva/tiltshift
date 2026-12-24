"""Franklin Baylies' 1902 warehouse for Hugh Getty. An iron-spot brick palazzo
over a paired-window second storey, a hung awning and a loading platform.
"""
from art import ashlar, brick, glass, lit, metal, rectangle, standing_seam, warm

# The site axes follow the surveyed front. +Y faces North Moore Street.
PLACE = dict(name="38 North Moore Street", at=[-74.0080122, 40.7197001], angle=-7.55,
             group="building", order=172, detail=70,
             view=[0, 13, 11.5, 19.75, 43, 202], anchor=[0, 3, 25],
             replace=[[0, 0, 8, 12]])

WEST, EAST, FRONT, BACK = -7.47, 7.6, 12.2, -13.31
ROOF, PARAPET = 23.3, 24.1
SITE = [(WEST, BACK), (2.32, BACK), (2.32, -15.06), (EAST, -15.06),
        (EAST, FRONT-.3), (WEST, FRONT-.3)]

BRICK = brick("d3c09a")
REAR = brick("a8806a")
STONE = ashlar("d8ccb0")
PAINT = "ddd3b6"
CORNICE = "bbb69c"
IRON = metal("5b6062")
SASH = "4a443c"
PANE = glass("4b5d68")
ROOM = warm("6b7274")
MEMBRANE = "cbc6ba"

# Three equal bays across the surveyed front, with one window centred in each half.
PIER = .85
STEP = (EAST-WEST-PIER)/3
PIERS = [PIER/2+STEP*i for i in range(4)]
BAYS = [PIER/2+STEP*(i+.5) for i in range(3)]
WINDOWS = [b+d*(STEP-PIER)/4 for b in BAYS for d in (-1, 1)]
FLOORS = ((9.8, 2.1), (13.1, 2.1), (16.5, 2.05), (19.95, 1.7))
OCCUPIED = {(0, 1), (0, 4), (1, 2), (2, 0), (2, 5), (3, 3)}


def upper(m, w):
    """Three brick floors and an attic. The glass is set back in real reveals."""
    n = w.length
    levels = [8.95] + [z+h for z, h in FLOORS]
    for lo, hi in zip(levels, [z for z, _ in FLOORS]+[23.6]):
        w.box(n/2, lo, n, .3, hi-lo, BRICK, -.15)
    for f, (z, h) in enumerate(FLOORS):
        w.panel(n/2, z, n-.5, h, PANE, -.25)
        stops = [0]+[s+k*.67 for s in WINDOWS for k in (-1, 1)]+[n]
        for a, b in zip(stops[::2], stops[1::2]):
            w.box((a+b)/2, z, b-a, .3, h, BRICK, -.15)
        for i, s in enumerate(WINDOWS):
            if (f, i) in OCCUPIED:
                w.panel(s, z+.05, 1.24, h-.1, ROOM, -.215)
            if m.detail:
                w.box(s, z+h*.5-.04, 1.34, .1, .08, SASH, -.19)
                w.panel(s, z+h-.09, 1.34, .09, SASH, -.17)
                for k in (-1, 1):
                    w.panel(s+k*.63, z, .08, h-.09, SASH, -.17)
                if not f:
                    w.box(s, z-.14, 1.55, .2, .14, STONE, .06)
        if f:
            tall = .4 if f == 3 else .27
            w.box(n/2, z-tall, n, .16, tall, STONE, .08)
            if m.detail:
                w.box(n/2, z-.1, n, .1, .1, STONE, .21)
    # Shallow brick pilasters divide the attic below the metal cornice.
    if m.detail:
        for s in [.42]+[(a+b)/2 for a, b in zip(WINDOWS, WINDOWS[1:])]+[n-.42]:
            w.box(s, 19.95, .5, .1, 2.0, BRICK, .05)
            w.box(s, 21.95, .62, .15, .16, STONE, .075)
    w.box(n/2, 22.11, n, .18, .24, STONE, .09)


def crown(m, w):
    n = w.length
    w.box(n/2, 22.85, n, .22, .34, CORNICE, .11)
    w.box(n/2, 23.56, n, .86, .3, CORNICE, .43)
    w.box(n/2, 23.86, n, 1.3, .3, CORNICE, .35)
    if m.detail:
        for i in range(26):
            w.box(.34+(n-.68)*i/25, 23.24, .24, .62, .32, CORNICE, .31)


def second(m, w):
    """Stone pilasters frame three pairs of large windows."""
    n = w.length
    w.box(n/2, 4.3, n, .3, .8, STONE, -.15)
    w.panel(n/2, 5.1, n-.4, 2.85, PANE, -.25)
    w.box(n/2, 7.95, n, .3, 1.0, STONE, -.15)
    for s in PIERS:
        w.box(s, 5.1, .85, .42, 2.85, STONE, -.09)
        if m.detail:
            w.box(s, 5.1, .97, .16, .22, STONE, .16)
            w.box(s, 7.42, .93, .12, .16, STONE, .18)
            w.box(s, 7.7, 1.03, .22, .25, STONE, .22)
            for k in (-1, 1):
                w.box(s+k*.37, 7.48, .25, .2, .24, STONE, .22)
    for i, s in enumerate(BAYS):
        w.box(s, 5.1, .3, .24, 2.85, PAINT, -.13)
        for k in (-1, 1):
            if (i, k) in ((0, -1), (2, 1)):
                w.panel(s+k*1.02, 5.2, 1.56, 2.65, ROOM, -.215)
            if m.detail:
                w.box(s+k*1.03, 6.55, 1.76, .1, .1, PAINT, -.19)
                w.panel(s+k*1.03, 7.8, 1.76, .15, PAINT, -.17)
                w.panel(s+k*1.03, 5.1, 1.76, .14, PAINT, -.17)
                w.panel(s+k*1.86, 5.24, .1, 2.56, PAINT, -.17)
    w.box(n/2, 8.13, n, .3, .3, STONE, .15)
    w.box(n/2, 8.43, n, .5, .25, STONE, .25)
    w.box(n/2, 8.68, n, .74, .24, STONE, .37)


def street(m, w):
    """Painted doors and transoms behind the old loading platform."""
    n = w.length
    w.box(n/2, 0, n, .3, .82, "8f8b82", -.15)
    w.panel(n/2, .82, n-.4, 3.48, PANE, -.25)
    for s in PIERS:
        w.box(s, .82, .85, .4, 3.48, STONE, -.1)
        if m.detail:
            w.box(s, .82, .95, .1, .32, STONE, .15)
    for i, s in enumerate(BAYS):
        w.box(s, .82, .26, .3, 3.48, PAINT, -.1)
        w.panel(s, 3.18, 3.85, .16, PAINT, -.19)
        for k in (-1, 1):
            c = s+k*1.02
            solid = (i, k) in ((0, -1), (2, 1))
            if solid:
                w.panel(c, .82, 1.66, 2.36, PAINT, -.2)
            elif (i, k) in ((1, 1), (0, 1)):
                w.panel(c, 1.1, 1.56, 2.02, ROOM, -.215)
            if not m.detail:
                continue
            w.panel(c, 3.34, .07, .96, PAINT, -.185)
            w.panel(c, .82, .1, 2.36, "b9ae91" if solid else PAINT, -.165)
            if solid:
                for j in (-1, 1):
                    for z, h in ((1.02, .8), (2.02, .95)):
                        w.panel(c+j*.4, z, .5, h, "c8bea1", -.17)
            else:
                w.panel(c, .82, 1.7, .3, PAINT, -.175)
                for j in (-1, 1):
                    w.panel(c+j*.8, 1.12, .1, 2.06, PAINT, -.165)


def platform(m, w):
    n = w.length
    steel = "666967"
    w.box(n/2, 0, n-.3, 2.0, .78, "77736b", 1.0)
    w.box(n/2, .7, n-.2, 2.08, .12, steel, 1.04)
    for i in range(3):
        w.box(7.5, 0, 2.0, .32, .62-.2*i, "99958c", 2.24+.32*i)
    # Awning: a thin metal sheet on angle brackets, carried by four rods.
    w.box(n/2, 4.4, n, AWNING, .13, standing_seam("747979"), AWNING/2)
    w.box(n/2, 4.29, n, .1, .34, IRON, AWNING+.05)
    for x in (3.8, 11.27):
        w.box(x, 4.24, 1.1, .16, .08, lit("ffd9a0"), 1.6)
        m.light(*w.pt(x, 1.5, 2.3), 2.7, "ffc985")
    if not m.detail:
        return
    for x in (6.45, 8.55):
        for d in (1.9, 2.95):
            z = .82 if d < 2.4 else 0
            w.box(x, z, .05, .05, .95 if z else .9, IRON, d)
        m.beam(w.pt(x, 1.77, 1.9), w.pt(x, .9, 2.95), .03, IRON, 4)
    for s in PIERS:
        m.beam(w.pt(s, 3.35, .06), w.pt(s, 4.36, 1.7), .045, IRON, 4)
        w.box(s, 4.3, .09, AWNING-.1, .1, IRON, AWNING/2)
    for s in (.55, 5.02, 10.05, 14.52):
        z = 11.75
        m.beam(w.pt(s, z, .1), w.pt(s, 4.6, AWNING-.45), .028, IRON, 4)
        star(w, s, z)


def star(w, s, z, r=.27):
    from math import cos, pi, sin
    pts = [w.pt(s+(r if i % 2 == 0 else r*.42)*sin(pi*i/5),
                z+(r if i % 2 == 0 else r*.42)*cos(pi*i/5), .07) for i in range(10)]
    for i in range(10):
        w.model.tri(w.pt(s, z, .13), pts[(i+1) % 10], pts[i], IRON)


AWNING = 3.05


def rear(m):
    for w, spots in ((m.wall((WEST, BACK), (2.32, BACK)), (1.6, 4.9, 8.2)),
                     (m.wall((2.32, -15.06), (EAST, -15.06)), (1.5, 3.8))):
        for f, z in enumerate((1.5, 5.4, 9.8, 13.1, 16.5, 19.9)):
            for i, s in enumerate(spots):
                on = (f*3+i*2+len(spots)) % 7 == 0
                w.panel(s, z, 1.3, 2, ROOM if on else PANE, .04)
                if m.detail:
                    w.panel(s, z+.96, 1.3, .08, SASH, .07)
                    w.box(s, z-.15, 1.5, .16, .15, STONE, .08)
                    w.box(s, z+2, 1.5, .12, .22, STONE, .06)


def skylight(m, x, y, width, depth):
    m.box(x, y, ROOF, width, depth, .38, "b9b7ad", bottom=False)
    base = rectangle(x, y, width-.16, depth-.16)
    ridge = rectangle(x, y, width-.9, .1)
    m.prism(base, ROOF+.38, ROOF+.95, glass("60757b"), "c9cac2", ridge)
    if m.detail:
        for i in range(1, 5):
            t = i/5-.5
            for k in (-1, 1):
                m.beam((x+t*(width-.9), y+k*.05, ROOF+.98),
                       (x+t*(width-.16), y+k*(depth/2-.08), ROOF+.41), .03, "c9cac2", 4)


def roof(m):
    inner = [(WEST+.3, BACK+.3), (2.62, BACK+.3), (2.62, -14.76), (EAST-.3, -14.76),
             (EAST-.3, FRONT-.6), (WEST+.3, FRONT-.6)]
    m.cap(inner, ROOF, MEMBRANE)
    m.sides(SITE, ROOF, SITE, PARAPET, REAR)
    m.sides(inner[::-1], ROOF, inner[::-1], PARAPET, "cbc3b1")
    m.cap(SITE, PARAPET, "a9a496", holes=[inner[::-1]])
    # Measured stair and lift bulkhead behind the west end of the cornice.
    m.box(-5.45, 9.5, ROOF, 3.42, 3.75, 4.2, "b5a790", bottom=False)
    m.box(-5.45, 9.5, ROOF+4.2, 3.72, 4.05, .2, standing_seam("8b8d8a"))
    # Lower features seen from above. Their layout divides the surveyed outline:
    # skylights at the third points and side enclosures about the middle.
    x = (WEST+EAST)/2
    mid, third = (FRONT+BACK)/2, (FRONT-BACK)/3
    m.box(EAST-1.7, FRONT-2.4, ROOF, 2.5, 3, 2.3, "c3b699", bottom=False)
    for y in (BACK+third, BACK+2*third):
        skylight(m, x, y, 2.6, 1.8)
    m.box(WEST+1.3, mid-3, ROOF, 1.6, 4, 1.25, "c3b699", bottom=False)
    m.box(EAST-1.3, mid, ROOF, 1.6, 4, 1.25, "c3b699", bottom=False)
    if not m.detail:
        return
    m.box(WEST+1.3, mid-.2, ROOF, 1.5, 1.5, .06, "4a4a48", bottom=False)
    m.box(EAST-1.3, mid+2.8, ROOF, 1.5, 1.5, .06, "4a4a48", bottom=False)
    m.box(EAST-1.7, FRONT-2.4, ROOF+2.3, 2.65, 3.15, .12, "d2c8ae")
    m.box(-2.8, 9, ROOF, 1.6, 1.4, .5, "8a7257", bottom=False)
    e = m.wall((-3.74, 7.7), (-3.74, 11.3))
    e.panel(.9, ROOF+.12, .95, 2.05, "5f625f", .04)
    m.light(-3.5, 8.6, ROOF+2.5, 2.6, "ffca8c", True)
    m.box(x, mid-1.5, ROOF, EAST-WEST-4.4, .22, .13, "cfc6b1", bottom=False)
    m.column(x, BACK+2*third+2, ROOF, .13, .9, "8f918c", 8)
    m.column(3, mid-3, ROOF, .13, .7, "8f918c", 8)
    m.box(WEST+1.5, BACK+1.5, ROOF, 1.0, .9, .9, metal("a8aba6"), bottom=False)


def build(m):
    m.prism(SITE, 0, ROOF, REAR, cap=False)
    front = m.wall((EAST, FRONT), (WEST, FRONT))
    street(m, front)
    second(m, front)
    upper(m, front)
    crown(m, front)
    platform(m, front)
    rear(m)
    roof(m)
