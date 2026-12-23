"""Waldorf Astoria, with Park Avenue at the negative X end."""
from art import ashlar, brick, glass, lit, metal, rectangle, warm, washed

PLACE = dict(name="Waldorf Astoria New York", at=[-73.9733474, 40.7565109],
             angle=-28.84, group="building", replace=[[0, 0, 122, 60]],
             view=[0, 0, 92, 17.35, 44, 175], detail=90, anchor=[0, 0, 157])

BASE = ashlar("ddd4c4")
WALL = brick("d6cabb")
STONE = washed("eddfc8")
ROOF = "978f86"
BRONZE = metal("896844")
TRIM = lit("ffcd7b")
COPPER = washed("68ae9e")
RIB = washed("acd5b8")
PANE = glass("415465")
ROOM = warm("fac586")


def entry(m, wall):
    mid = wall.length/2
    for i in (-1, 0, 1):
        c = mid+i*4.8
        wall.panel(c, 0, 4, 11, BRONZE, .12)
        wall.panel(c, .1, 3.5, 4.7, ROOM, .22)
        wall.panel(c, 5.6, 3.5, 5, PANE, .23)
        if m.detail:
            for j in (-1, 0, 1):
                wall.panel(c+j, .1, .17, 10.7, BRONZE, .34)
    wall.box(mid, 4.7, 16, 5.3, .72, BRONZE, 2.45)
    wall.box(mid, 4.86, 16.1, 5.5, .16, TRIM, 2.45)
    for s in (-7.6, 7.6):
        wall.box(mid+s, 1.9, .55, .8, 2, TRIM, .4)
        m.light(*wall.xy(mid+s, 2), 3.8, 8, "ffba65")


def tier(m, x, w, d, z, top, rows, avenue=False):
    ring = rectangle(x, 0, w, d)
    m.prism(ring, z, top-.7, WALL, cap=False)
    m.box(x, 0, top-.7, w+.5, d+.5, .7, STONE, top=ROOF)
    for side, wall in enumerate(m.walls(ring)):
        n = round((wall.length-2)/3.35)
        pitch = (wall.length-2)/n
        rise = (top-z-1)/rows
        for i in range(n):
            c = 1+(i+.5)*pitch
            wall.panel(c, z+.45, 1.8, top-z-1.45,
                       "57595a" if avenue and side%2 else "90867c", .11)
            if m.detail:
                for j in range(rows):
                    pane = ROOM if (i*3+j*5+i*j+side) % 11 < 3 else PANE
                    wall.panel(c, z+.7+j*rise, 1.55, rise*.61, pane, .24)
            elif i%3 == 1:
                wall.panel(c, z+rise*.4, 1.45, rise*.5, ROOM, .25)
        if m.detail:
            for c in (1, wall.length-1, 1+(n//2)*pitch):
                wall.box(c, z, .77, .74, top-z+1, STONE, .18)


def crown(m, x):
    def octagon(r):
        a = .43*r
        return [(x+u, v) for u, v in ((-a,-r), (a,-r), (r,-a), (r,a),
                                      (a,r), (-a,r), (-r,a), (-r,-a))]
    base = octagon(8)
    m.prism(base, 155, 169, STONE)
    for wall in m.walls(base):
        c = wall.length/2
        wall.panel(c, 156, 3, 12, "394944", .12)
        wall.panel(c, 156, .38, 12, STONE, .26)
        if m.detail:
            for i in (-2.45, 2.45):
                wall.box(c+i, 155, 1.5, 1.25, 15, STONE, .35)
            for i in range(5):
                wall.panel(c, 157+i*2, 3, .19, BRONZE, .28)
    # Taper in three courses, with ribs stepping up along the hips.
    for i in range(3):
        r, z = 8.2-i*1.27, 169+i*3.7
        lo, hi = octagon(r), octagon(r-1.27)
        m.prism(lo, z, z+3.7, COPPER, roof=hi, cap=False)
        if m.detail:
            m.prism(octagon(r+.12), z, z+.32, RIB, cap=False)
            for a, b in zip(lo, hi):
                m.beam((*a, z), (*b, z+3.88), .29, RIB, 4)
    m.prism(octagon(4.4), 180.1, 186.7, COPPER)
    m.prism(octagon(3.55), 186.7, 189.5, "394944")
    m.prism(octagon(3.7), 189.5, 190, RIB)
    for wall in m.walls(octagon(4.4)):
        c = wall.length/2
        wall.panel(c, 181, 2, 5, "264546", .12)
        wall.panel(c, 181, .4, 5, RIB, .25)
        if m.detail:
            wall.box(c, 186.7, .42, .6, 3.8, RIB, -.82)
            wall.panel(c, 180.3, 3.4, .24, TRIM, .22)


def build(m):
    ring = rectangle(0, 0, 123.2, 61)
    m.prism(ring, -2, 21, BASE, cap=ROOF)
    for wall in m.walls(ring):
        entry(m, wall)
        for i in range(round(wall.length/4)):
            c = (i+.5)*4
            if abs(c-wall.length/2) > 10:
                wall.panel(c, .4, 2.6, 4.6, ROOM if i%3 else PANE, .13)
                wall.panel(c, 6, 2.6, 5.5, PANE, .13)
            wall.panel(c, 13.5, 2, 6.5, PANE, .13)
            if m.detail:
                wall.panel(c, 16.5, 2, .5, BRONZE, .24)
        wall.box(wall.length/2, 12, wall.length, .6, .52, STONE, .18)
    # Hotel wings. Lexington recedes twice, Park carries the Starlight Roof.
    tier(m, -51, 21.2, 61, 21, 65, 12, True)
    tier(m, -49, 17, 52, 65, 77, 3, True)
    tier(m, 51, 21.2, 61, 21, 47, 7, True)
    tier(m, 49.5, 18, 55, 47, 58, 3, True)
    tier(m, 48, 15, 48, 58, 76, 5, True)
    for x in (-49, 48):
        m.box(x, 0, 77 if x < 0 else 76, 10, 31, 3, STONE, top=PANE)
    tier(m, 0, 62, 61, 21, 47, 7)
    tier(m, 0, 60, 49, 47, 65, 5)
    tier(m, 0, 58, 38, 65, 80, 4)
    tier(m, 0, 56, 28, 80, 123, 12)
    tier(m, 0, 53, 24, 123, 142, 5)
    for x in (-16, 16):
        tier(m, x, 20, 21, 142, 155, 3)
        crown(m, x)
