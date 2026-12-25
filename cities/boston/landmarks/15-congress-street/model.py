"""15 Congress Street (1899). Brown brick lofts over a rusticated limestone bank floor."""
from art import ashlar, brick, glass, metal, standing_seam, warm, window

PLACE = dict(name="15 Congress Street", group="building", at=[-71.0568317, 42.3583596], angle=0,
             view=[1, 1, 12, 19.95, 33, 224], detail=30,
             replace=[[(-7.9, 5.3), (-6.7, -6.0), (8.4, -4.9), (6.1, 5.8)]])

NE, NW, SW, SE = (6.16, 5.90), (-7.94, 5.42), (-6.72, -6.10), (8.52, -4.98)
# Surveyed north face of 19 Congress Street. The lots share a party wall.
PARTY = [(-6.62, -6.09), (-5.50, -6.39), (8.28, -6.26), (8.42, -4.99)]
ROOF, PARAPET = 25.6, 26.2
BASE, FLOOR = 5.45, 3.92

BRICK = brick("957d68")
STONE = ashlar("cbc1b0")
TRIM = "d0c6b5"
SHADE = "b0a593"
DARK = glass("38444c")
SHOP = glass("43545c")
ROOMS = (warm("4b4a45"), window("46505a"))
FRAME = "2f3230"
IRON = metal("5d7361")

# Bay centres in metres, from each wall's first corner.
BAYS = {"north": (2.0, 5.2, 8.0, 11.95), "west": (1.75, 4.45, 7.15, 9.85),
        "east": (1.55, 4.2, 6.85, 9.5)}


def opening(m, w, s, z, wide, high, side, floor, bay):
    lit = (floor*5 + bay*3 + side*4) % 9 in (0, 4)
    w.panel(s, z, wide, high, ROOMS[(floor+bay) % 2] if lit else DARK, .05)
    if not m.detail:
        w.panel(s, z+high+.05, wide+.75, .36, TRIM, .12)
        return
    for d in (-1, 1):
        w.box(s+d*(wide/2+.13), z, .26, .24, high, TRIM, .04, top=False)
        w.box(s+d*(wide/2+.16), z+high+.02, .2, .44, .3, SHADE, .08)
    w.box(s, z+high, wide+.52, .24, .32, TRIM, .04)
    w.box(s, z+high+.32, wide+.92, .66, .17, TRIM, .1)
    w.box(s, z-.17, wide+.66, .46, .17, TRIM, .07)
    w.panel(s, z+high*.5, wide, .09, FRAME, .085)
    for d in (-1, 1):
        w.panel(s+d*(wide/2-.04), z, .08, high, FRAME, .08)


def upper(m, w, name, side):
    for k in range(5):
        z = BASE + k*FLOOR
        if k:
            w.box(w.length/2, z+.36, w.length+.16, .3, .17, TRIM, .02)
        for i, s in enumerate(BAYS[name]):
            opening(m, w, s, z+.86, 1.22, 2.2, side, k, i)
    if name == "west" and m.detail:
        # Shallow stone strips frame the windows along the lane.
        for s in (.4, 3.1, 5.8, 8.5, 11.2):
            w.box(s, BASE+.1, .34, .16, 18.9, SHADE, .02, top=False)


def shopfront(m, w, name):
    """Quoined corner piers, tall glazing and a continuous entablature."""
    n = w.length
    w.box(n/2, -1.5, n+.36, .5, 2.15, STONE, 0)
    if name == "north":
        bays = [(2.05, 1.65), (7.05, 5.6), (12.0, 1.65)]
    elif name == "west":
        bays = [(2.05, 2.1), (4.75, 1.5), (7.2, 1.5), (9.7, 1.5)]
    else:
        bays = [(2.0, 1.9), (4.75, 1.9), (7.35, 1.9), (9.75, 1.25)]
    for i, (s, wide) in enumerate(bays):
        door = name == "east" and i == 3
        z = .1 if door else .74
        w.panel(s, z, wide, 4.05-z, SHOP, .27 if door else .05)
        if not m.detail:
            continue
        w.box(s, 4.02, wide+.4, .3, .22, TRIM, .06)
        for d in (-1, 1):
            w.box(s+d*(wide/2+.1), .62, .2, .3, 3.42, TRIM, .06, top=False)
        w.panel(s, 3.05, wide, .1, FRAME, .29 if door else .09)
        if wide > 5:
            for d in (-.95, .95):
                m.column(*w.xy(s+d, .16), .65, .25, 3.4, TRIM, 10)
        else:
            w.panel(s, z, .07, 4.0-z, FRAME, .29 if door else .085)
        if door:
            w.box(s, 4.24, wide+1.0, .8, .2, TRIM, .15)
    if m.detail:
        # Alternate courses keep the rustication legible without a texture.
        for j in range(6):
            for s in (.42, n-.42):
                w.box(s, .72+j*.58, .84, .22, .47, STONE, .04)
    w.box(n/2, 4.48, n+.24, .34, .34, TRIM, 0)
    w.box(n/2, 4.82, n+.55, .85, .28, TRIM, 0)
    w.box(n/2, 5.1, n+.3, .55, .3, SHADE, 0)


def crown(m, w):
    n = w.length
    w.box(n/2, 24.32, n+.16, .34, .42, TRIM, 0)
    w.box(n/2, 25.04, n+.7, 1.0, .26, TRIM, .02)
    w.box(n/2, 25.3, n+1.1, 1.5, .28, SHADE, .02)
    if m.detail:
        count = round(n/.72)
        for i in range(count):
            w.box((i+.5)*n/count, 24.74, .24, .8, .3, TRIM, .04)


def escape(m, w):
    """Iron landings serve the two southern lane bays."""
    s, wide = 7.15, 4.9
    for k in range(5):
        z = BASE + k*FLOOR + .45
        w.box(s, z, wide, .95, .09, IRON, .62)
        if not m.detail:
            continue
        a, b = s-wide/2, s+wide/2
        for h in (.5, 1.0):
            m.rail([w.pt(a, z+h, .16), w.pt(a, z+h, 1.08), w.pt(b, z+h, 1.08),
                    w.pt(b, z+h, .16)], .03, IRON, 4)
        for i in range(8):
            u = a + wide*i/7
            m.beam(w.pt(u, z+.05, 1.08), w.pt(u, z+1.0, 1.08), .022, IRON, 3)
        if k < 4:
            left, right = (a+.7, b-.9) if k % 2 else (b-.7, a+.9)
            for out in (.48, .92):
                m.beam(w.pt(left, z+.08, out), w.pt(right, z+FLOOR, out), .05, IRON, 4)
            for i in range(1, 12):
                t = i/12
                w.box(left+(right-left)*t, z+FLOOR*t, .22, .44, .04, IRON, .7)


def rooftop(m):
    # Placement is judged by eye from the overhead reference.
    m.box(.7, -2.5, ROOF, 3.0, 1.55, .32, standing_seam("74867c"), .06)
    for i in range(4):
        m.box(-5.65+.16*i, 2.1-1.25*i, ROOF, .8, .78, .85, metal("c3c5bd"), -.12)
        if m.detail:
            m.column(-5.65+.16*i, 2.1-1.25*i, ROOF+.86, .27, .07, FRAME, 8)
    if m.detail:
        for x, y in ((-4.7, 3.4), (-2.9, 3.5), (1.4, 3.7)):
            m.column(x, y, ROOF, .17, .75, metal("a9aaa3"), 7)
        m.box(2.6, 1.4, ROOF, .9, .9, .35, "85857e", .06)


def build(m):
    ring = [NE, NW, SW, SE]
    m.prism(ring, -1.5, ROOF, BRICK, cap="74746e")
    m.prism(PARTY, -1.5, ROOF, BRICK, cap="74746e")
    walls = {"north": m.wall(NE, NW), "west": m.wall(NW, SW), "east": m.wall(SE, NE)}
    for side, (name, w) in enumerate(walls.items()):
        n = w.length
        w.box(n/2, .5, n+.02, .1, 4.1, STONE, -.02, top=False)
        shopfront(m, w, name)
        upper(m, w, name, side)
        crown(m, w)
        # The survey records a raised rim on the three street sides only.
        w.box(n/2, ROOF-.03, n-.04, .5, PARAPET-ROOF+.03, SHADE, -.27)
    escape(m, walls["west"])
    rooftop(m)
    if m.detail:
        m.light(*walls["north"].xy(7.05, 1.2), 2.6, 6, "ffbd78")
        m.light(*walls["east"].xy(9.75, 1.1), 2.8, 4.5, "ffbd78")
