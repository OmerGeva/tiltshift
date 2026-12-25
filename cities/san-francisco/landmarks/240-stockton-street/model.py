"""240 Stockton Street, with plain massing for the joined 250-260 Stockton.

Local metres. The west face looks over Stockton Street to Union Square and the
south face runs along Maiden Lane. Measurements and estimates: source.json.
"""
from art import ashlar, glass, metal, rectangle, window

PLACE = dict(
    name="240 Stockton Street", at=[-122.4064972, 37.7882424], angle=9.15,
    group="building", order=99, detail=56,
    view=[0, -3, 21, 18.72, 54, 52],
    # One survey shell covers both lots. The second mask is a stale block in
    # the Stockton Street sidewalk.
    replace=[[0, -1, 10, 12], [-12.86, 9.46, 3, 6]])

W, E, S, N = -10.13, 11.32, -14.01, 4.5
ROOF, SIDE, FRONT = 38.6, 39.7, 41
CORNICE, BELT, STRING = 10.5, 17.75, 35.1
FLOOR = 3.43

cream = ashlar("e7d8bd")
tan = ashlar("c4a37c")
trim = "94795c"
pale = "f0e5cf"
bronze = metal("4b4039")
ornament = "8a7350"
membrane = "d5d3cc"
steel = metal("a4a6a4")
dark = [glass("4d626f"), glass("566b77"), glass("465966")]


def pane(face, bay, floor):
    """Same occupied rooms near and far. About one in six is lit."""
    k = (bay*bay*5 + floor*7 + face*11 + bay*floor*3) % 19
    return window(("55666e", "5d6b70")[k % 2]) if k in (2, 9, 14) else dark[k % 3]


def openings(m, wall, face, bays, margin):
    pitch = (wall.length - 2*margin)/bays
    for i in range(bays):
        s = margin + pitch*(i+.5)
        # Shopfront, then the deep second floor below the bracketed cornice.
        if m.detail:
            wall.panel(s, .35, pitch-.62, 5.05, bronze, .06)
        wall.panel(s, .7, pitch-.95, 3.25, dark[(i+face) % 3], .1)
        wall.panel(s, 4.2, pitch-.95, .95, dark[(i+1) % 3], .1)
        for u in (-.62, .62):
            if m.detail:
                wall.panel(s+u, 6.95, 1.12, 2.5, bronze, .06)
            wall.panel(s+u, 7.08, .92, 2.24, pane(face, 2*i+(u > 0), 1), .1)
        if m.detail:
            wall.box(s, 6.68, 2.66, .3, .2, trim, .13)
        for floor in range(8):
            z = 11.75 + floor*FLOOR
            if floor == 7:
                z += .1
            low = floor < 2
            if m.detail:
                wall.panel(s, z-.12, 2.2, 2.36, pale, .05)
                wall.panel(s, z+.98, 1.94, .1, pale, .13)
                wall.box(s, z-.3, 2.6, .26, .17, trim if floor < 7 else pale, .1)
                if low:
                    wall.box(s, z+2.24, 2.5, .3, .22, trim, .12)
                elif floor < 7:
                    wall.box(s, z+2.24, 2.6, .24, .17, trim, .09)
                    for u in (-1.22, 1.22):
                        for j in range(4):
                            wall.panel(s+u, z+.08+j*.58, .24, .27, trim, .06)
            wall.panel(s, z, 1.94, 2.1, pane(face, i, floor+2), .09)
        # Paired patterned panels in the remodelled attic.
        for u in (-.46, .46):
            wall.panel(s+u, 38.2, .68, 2.05, ornament, .07)
            if m.detail:
                for j in range(4):
                    wall.panel(s+u, 38.36+j*.47, .36, .28, "b59a6c", .11)
        if m.detail:
            wall.box(s, 38.05, .17, .3, FRONT-37.75, cream, .1)
    for i in range(bays+1):
        s = min(max(margin+pitch*i, .62), wall.length-.62)
        wide = 1.24
        if m.detail:
            wall.box(s, FRONT-.62, wide, .12, .34, trim, .05)
            wall.box(s, 8.95, .42, .74, 1.4, trim, .36)
            wall.box(s, 9.6, .5, .98, .75, trim, .48)
            wall.box(s, BELT-1.15, .34, .46, 1.1, trim, .22)
            wall.box(s, 11.2, .55, .2, 5.3, tan, .1)
    if m.detail:
        for z in [.9+.8*j for j in range(10)]+[11.5+.8*j for j in range(7)]:
            for s in (.5, wall.length-.5):
                wall.panel(s, z, .98, .06, "9f7a50", .04)


def band(m, z, h, out, tint):
    """A continuous course on the two street faces, with one shared corner."""
    m.prism([(W-out, S-out), (E, S-out), (E, S), (W, S), (W, N), (W-out, N)],
            z, z+h, tint, bottom=True)


def corner_tower(m):
    plan = [(W, S), (E, S), (E, N), (W, N)]
    m.sides(plan, -3, plan, BELT, tan)
    m.sides(plan, BELT, plan, SIDE, cream)
    # Two light wells seen in the survey and from overhead.
    wells = [rectangle(2.85, -3.35, 3.95, 1.9), rectangle(7.2, -3.35, 2.4, 1.9)]
    t = .35
    inner = [(W+t, S+t), (E-t, S+t), (E-t, N-t), (W+t, N-t)]
    m.cap(plan, SIDE, pale, [inner])
    m.sides(inner[::-1], ROOF, inner[::-1], SIDE, cream)
    m.cap(inner, ROOF, membrane, wells)
    for well in wells:
        m.sides(well[::-1], 14, well[::-1], ROOF, "bdb7aa")
        m.cap(well, 14, "77766f")
    # The higher street parapets sit just inside the wall face.
    m.box(W+.225, (S+N)/2, SIDE, .45, N-S, FRONT-SIDE, cream, bottom=False)
    m.box((W+E)/2+.225, S+.225, SIDE, E-W-.45, .45, FRONT-SIDE-.45, cream, bottom=False)
    band(m, CORNICE, .5, 1.05, trim)
    band(m, CORNICE-.42, .42, .62, trim)
    band(m, BELT, .34, .45, trim)
    band(m, STRING, .42, .5, trim)
    openings(m, m.wall((W, N), (W, S)), 0, 5, .85)
    openings(m, m.wall((W, S), (E, S)), 1, 6, .6)
    # Penthouses and plant, all read from the laser survey.
    roof = metal("cbc9c2")
    m.box(-3.3, 2.05, ROOF, 8.5, 4.1, 3.8, cream, top=roof, bottom=False)
    m.box(2.55, -.95, ROOF, 4.4, 2.6, 2.1, "cbc4b7", top=roof, bottom=False)
    m.box(5.9, -7.1, ROOF, 2.2, 2.7, 2.2, steel, bottom=False)
    m.box(-3.2, -4.3, ROOF, 2.4, 1.7, 1.7, steel, bottom=False)
    if m.detail:
        for x, y in ((-3.4, -8.2), (-.6, -8.9), (2.1, -8.2), (3, -11.4), (8.8, -9.9)):
            m.box(x, y, ROOF, 1.25, 1, .85, steel, bottom=False)
        m.beam((-2, -4.4, ROOF+.5), (4.8, -7, ROOF+.5), .17, steel)
        m.box(5.9, -7.1, ROOF+2.2, 1.35, 1.35, .22, "6c7070", bottom=False)


def billboard(m, y0, y1, z0, z1, deck):
    """A blank roof sign on an open frame. No advertisement or lettering."""
    y, d = (y0+y1)/2, y1-y0
    m.box(-8.15, y, z0, .34, d, z1-z0, "cfcbc1", top=steel)
    n = max(3, round(d/3.1))
    for i in range(n):
        v = y0+d*(i+.5)/n
        m.box(-7.8, v, deck, .22, .22, z1-deck-.4, steel, bottom=False)
        if m.detail:
            m.beam((-7.75, v, z1-1.1), (-4.9, v, deck), .1, steel, 4)
            m.beam((-7.75, v, z0+1.6), (-6.2, v, deck), .08, steel, 4)
            m.beam((-8.3, v, z0-.15), (-9.75, v, z0+.12), .05, bronze, 4)
            m.box(-9.75, v, z0+.05, .3, .7, .16, bronze)
    if m.detail:
        m.box(-8.75, y, z0-.4, .9, d, .1, steel)


def fire_escape(m):
    """The survey picks up a shallow projection at the rear Maiden Lane bay."""
    x, w = 8.75, 3.1
    for floor in range(8):
        z = 11.35+floor*FLOOR
        m.box(x, S-.62, z, w, .95, .09, metal("bdb09b"))
        if m.detail:
            a, b = x-w/2, x+w/2
            for h in (.48, .95):
                m.rail([(a, S-.16, z+h), (a, S-1.07, z+h), (b, S-1.07, z+h), (b, S-.16, z+h)],
                       .03, metal("bdb09b"), 3)
            for i in range(5):
                m.beam((a+w*i/4, S-1.07, z), (a+w*i/4, S-1.07, z+.95), .025, metal("bdb09b"), 3)
            if floor < 7:
                p, q = (a+.4, b-.4) if floor % 2 else (b-.4, a+.4)
                m.beam((p, S-.8, z+.1), (q, S-.8, z+FLOOR), .06, metal("bdb09b"), 4)


def neighbor(m):
    """250-260 Stockton: surveyed envelope, deliberately plain facade."""
    w, e, s, n, roof, top = -10.38, 8.93, N, 14.33, 23.8, 25.2
    plan = [(w, s), (e, s), (e, n), (w, n)]
    stone = ashlar("d2c8b8")
    m.sides(plan, -3, plan, roof, stone)
    m.cap(plan, roof, membrane)
    m.box(w+.2, (s+n)/2, roof, .4, n-s, top-roof, stone, bottom=False)
    m.box((w+e)/2+.2, n-.15, roof, e-w-.4, .3, .8, stone, bottom=False)
    wall = m.wall((w, n), (w, s))
    wall.box(wall.length/2, top-.5, wall.length, .5, .4, "e2d9ca", .25)
    wall.box(wall.length/2, 5.15, wall.length, .4, .35, "a79f93", .2)
    for i in range(3):
        c = wall.length*(i+.5)/3
        wall.panel(c, .9, 2.7, 3.6, dark[i], .08)
        for floor in range(5):
            z = 6.3+floor*3.62
            if m.detail:
                wall.panel(c, z-.12, 2.5, 2.34, "eee6d8", .05)
                wall.panel(c, z, .1, 2.1, "eee6d8", .13)
            wall.panel(c, z, 2.26, 2.1, pane(2, i, floor), .09)
    m.box(5.9, 11.5, roof, 5.2, 5.1, 4, stone, top=membrane, bottom=False)
    for y in (6.5, 9.2, 11.9):
        m.box(-4.4, y, roof, 4.7, 1, 2.2, steel, bottom=False)


def build(m):
    corner_tower(m)
    billboard(m, -13.6, 2.9, 43.1, 51.3, ROOF)
    fire_escape(m)
    neighbor(m)
    billboard(m, 4.9, 14, 27.4, 35.4, 23.8)
