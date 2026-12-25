"""527-529 Howard Street, San Francisco. Four-story brick loft of 1906.

Metres from the centre of the Howard Street front at sidewalk level.
+Y faces the street, +X is the bay with the entry. See source.json.
"""
from art import brick, glass, metal, warm

W, D = 8.1, 25.4                       # laser survey, party wall to party wall
ROOF, PARAPET = 16.4, 16.95
X = W/2

PLACE = dict(name="527 Howard Street", at=[-122.39663058, 37.78791198], angle=44.246,
             group="building", order=95, view=[0, -5, 8.6, 20.2, 46, 144], detail=46,
             replace=[[0, -12.4, 6.4, 20]])

FACE = brick("bda683")
SIDE = brick("98694f")
TRIM = "7d4238"
CORNICE = "6d3732"
SHADE = "4d2927"
NAVY = "2a303a"
PANE = glass("33424f")
GLOW = warm("d7a765")
FELT = "a3a5a1"
PALE = "c0c2bd"
PENT = metal("a4aaaa")
DECK = "a4775a"
RED = "7f4a35"

LEVELS = (5.45, 9.2, 12.85)            # sills of floors 2, 3 and 4
BAYS = (2.0, 4.2, 6.3)
WIN_W, WIN_H = 1.45, 2.1
FLOORS = (4.9, 8.7, 12.3)              # rear balcony decks
STREET_LIT = {(0, 1), (2, 0)}
REAR_LIT = {(1, 0)}


def build(m):
    front = m.wall((X, 0), (-X, 0))    # s runs left to right seen from Howard
    rear = m.wall((-X, -D), (X, -D))
    shell(m, front, rear)
    street(m, front)
    cornice(m, front)
    roof(m)
    back(m, rear)
    if m.detail:
        escape(m, front)


def shell(m, front, rear):
    m.quad((X, -D, -1), (X, 0, -1), (X, 0, PARAPET), (X, -D, PARAPET), SIDE)
    m.quad((-X, 0, -1), (-X, -D, -1), (-X, -D, PARAPET), (-X, 0, PARAPET), SIDE)
    rear.panel(W/2, -1, W, PARAPET+1, SIDE, 0)
    # The party wall runs slightly askew. Close the wedge beside 531 Howard.
    m.prism([(-X, -.25), (-X-.6, -.25), (-X, -18)], -1, 16.1, FACE, FELT)
    if not m.detail:
        front.panel(W/2, -1, W, PARAPET+1, FACE, 0)
        return
    # The front has real openings. Solid courses, then the piers between them.
    z = -1
    for top, holes in [(0, ()), (4.7, ((.7, 2.8), (3.0, 7.45)))] + [
            band for sill in LEVELS for band in
            ((sill, ()), (sill+WIN_H, [(s-WIN_W/2, s+WIN_W/2) for s in BAYS]))] + [(PARAPET, ())]:
        s = 0
        for a, b in [*holes, (W, W)]:
            front.panel((s+a)/2, z, a-s, top-z, FACE, 0)
            if b > a:                  # jambs, head and sill
                p = front.pt
                m.quad(p(a, z), p(a, z, -.2), p(a, top, -.2), p(a, top), FACE)
                m.quad(p(b, z, -.2), p(b, z), p(b, top), p(b, top, -.2), FACE)
                m.quad(p(a, top, -.2), p(b, top, -.2), p(b, top), p(a, top), SHADE)
                m.quad(p(a, z), p(b, z), p(b, z, -.2), p(a, z, -.2), TRIM)
            s = b
        z = top


def street(m, f):
    back = -.2 if m.detail else .04
    skin = back+.04
    # Entry with its transom, then the wide shop window over a tiled base.
    f.panel(1.75, 0, 2.1, 3.0, "24272c", back)
    f.panel(1.75, 3.0, 2.1, .5, NAVY, back)
    f.panel(1.75, 3.5, 2.1, 1.2, PANE, back)
    f.panel(5.225, 0, 4.45, .85, NAVY, back)
    w = 4.45/5
    for i in range(5):
        c = 3.0+w*(i+.5)
        f.panel(c, .85, w, 2.65, GLOW if i == 1 else PANE, back)
        f.panel(c, 3.5, w, 1.2, GLOW if i == 3 else PANE, back)
    f.box(W/2+.05, 4.86, 7.3, .16, .34, NAVY, .08)
    if m.detail:
        for i in range(6):
            f.panel(3.0+min(max(w*i, .04), 4.41), .85, .08, 3.85, TRIM, skin)
        for z in (.85, 2.2, 3.44, 4.62):
            f.panel(5.225, z, 4.45, .08, TRIM, skin+.01)
        for s in (.74, 1.75, 2.76):
            f.panel(s, 3.5, .08, 1.2, TRIM, skin)
        f.panel(1.75, .1, .04, 2.8, "50545a", skin)
        f.box(1.75, 3.42, 2.1, .12, .1, TRIM, -.12)
        for s in (.35, 7.78):
            f.box(s, 0, .6, .14, .55, "8e7a60", .07)
        f.box(W/2, 5.22, 7.6, .24, .1, "a88d66", .12)

    for r, sill in enumerate(LEVELS):
        for c, s in enumerate(BAYS):
            f.panel(s, sill, WIN_W, WIN_H, GLOW if (r, c) in STREET_LIT else PANE, back)
            if not m.detail:
                continue
            for x in (-WIN_W/2+.05, WIN_W/2-.05):
                f.panel(s+x, sill, .1, WIN_H, TRIM, skin)
            for z in (0, 1.0, WIN_H-.1):
                f.panel(s, sill+z, WIN_W, .1, TRIM, skin+.01)
            for x in (-.22, .22):      # three lights over two
                f.panel(s+x, sill+1.1, .04, .9, TRIM, skin)
            f.panel(s, sill+.1, .04, .9, TRIM, skin)
            f.box(s, sill-.12, WIN_W+.24, .16, .12, "a88d66", .08)
        if r:                          # dark fretwork band below the window
            f.panel(W/2+.05, sill-.82, 5.85, .42, NAVY, .04)
            if m.detail:
                for i in range(20):
                    f.panel(1.4+i*.29, sill-.74, .13, .26, "56606a", .06)
                f.box(W/2+.05, sill-.38, 6.0, .12, .09, "a88d66", .06)


def cornice(m, f):
    f.box(W/2, 15.2, W, .16, .85, CORNICE, .08)
    f.box(W/2, 16.05, W, .5, .3, SHADE, .25)
    f.box(W/2, 16.35, W, .68, .3, CORNICE, .34)
    f.box(W/2, 16.65, W, .82, .3, "7c423b", .41)
    for s in (.27, W-.27):             # the pair of large end brackets
        f.box(s, 14.85, .36, .34, .6, SHADE, .17)
        f.box(s, 15.45, .4, .56, .6, CORNICE, .28)
    if m.detail:
        f.box(W/2, 15.28, W-1.1, .1, .07, "a5764b", .2)
        for i in range(26):
            f.box(.85+i*.256, 15.5, .13, .1, .14, "a5764b", .21)
        for i in range(9):
            f.box(.95+i*.775, 15.75, .24, .42, .3, CORNICE, .28)


def roof(m):
    t = .3
    m.quad((-X+t, -21.6, ROOF), (X-t, -21.6, ROOF), (X-t, 0, ROOF), (-X+t, 0, ROOF), FELT)
    # Sunken terrace behind the clerestory
    m.quad((-X+t, -D+t, 15.7), (X-t, -D+t, 15.7), (X-t, -21.6, 15.7), (-X+t, -21.6, 15.7), "b7b8b2")
    m.quad((-X+t, -21.58, 15.7), (-3.35, -21.58, 15.7), (-3.35, -21.58, ROOF), (-X+t, -21.58, ROOF), PALE)
    for x, s in ((-X+t/2, 1), (X-t/2, -1)):
        m.quad(*[(x+dx, y, PARAPET) for dx, y in
                 ((-t/2, -D), (t/2, -D), (t/2, 0), (-t/2, 0))], PALE)
        a, b = ((-D, 0) if s < 0 else (0, -D))
        m.quad((x+s*t/2, b, 15.7), (x+s*t/2, a, 15.7),
               (x+s*t/2, a, PARAPET), (x+s*t/2, b, PARAPET), PALE)
    a, b, c = X-t, -D, -D+t
    m.quad((-a, b, PARAPET), (a, b, PARAPET), (a, c, PARAPET), (-a, c, PARAPET), PALE)
    m.quad((a, c, 15.7), (-a, c, 15.7), (-a, c, PARAPET), (a, c, PARAPET), PALE)

    # L-shaped clerestory. Its parapet rises .9 m above the inner roof.
    plan = [(-3.4, -21.6), (3.7, -21.6), (3.7, -9.1), (-1.2, -9.1), (-1.2, -13.9), (-3.4, -13.9)]
    inner = [(-3.2, -21.4), (3.5, -21.4), (3.5, -9.3), (-1.0, -9.3), (-1.0, -14.1), (-3.2, -14.1)]
    m.sides(plan, 15.7, plan, 20.3, PENT)
    m.cap(plan, 20.3, metal("c5c9c6"), [inner[::-1]])
    m.sides(inner[::-1], 19.5, inner[::-1], 20.3, PENT)
    m.cap(inner, 19.5, "90958f")
    north = m.wall((3.7, -9.1), (-1.2, -9.1))
    south = m.wall((-3.4, -21.6), (3.7, -21.6))
    for i in range(4):
        north.panel(.72+i*1.15, 17.2, 1.0, 1.9, GLOW if i == 2 else PANE, .04)
    for i in range(5):
        south.panel(.85+i*1.35, 15.95, 1.2, 2.5, GLOW if i == 3 else PANE, .04)
    m.box(-1.5, -16.6, 19.5, 2.1, 2.0, .8, metal("c9cdca"), bottom=False)
    # Raised glazed curb near the front on the entry side
    m.box(2.35, -5.5, ROOF, 2.9, 2.7, 1.45, metal("adb3b2"), top=glass("788d98"), bottom=False)
    # Timber roof deck and the walkway back to the clerestory door
    m.box(-1.45, -5.4, ROOF, 3.9, 6.6, .53, DECK, bottom=False)
    m.box(-2.4, -11.3, ROOF, 2.0, 5.2, .53, DECK, bottom=False)
    if not m.detail:
        return
    z = ROOF+.53
    path = [(-1.1, -8.7), (.5, -8.7), (.5, -2.1), (-3.4, -2.1), (-3.4, -13.8)]
    m.rail([(x, y, z+1) for x, y in path], .055, RED, 4)
    for a, b in zip(path, path[1:]):
        n = max(1, round(abs(b[0]-a[0]+b[1]-a[1])/1.9))
        for i in range(n):
            x, y = (p+(q-p)*i/n for p, q in zip(a, b))
            m.box(x, y, z, .1, .1, 1, RED, top=False, bottom=False)
        m.wire((*a, z+.35), (*b, z+.35), .014, "58534c")
        m.wire((*a, z+.68), (*b, z+.68), .014, "58534c")
    m.box(-1.9, -4.0, z+.68, 1.5, .8, .06, "3f4344")
    m.box(-1.9, -4.0, z, .5, .3, .68, "3f4344", top=False, bottom=False)
    for x in (-2.95, -.85):
        m.box(x, -4.0, z, .5, .55, .45, "55585a", bottom=False)
    m.column(-1.4, -4.9, z, .05, 2.6, "5b4438", 6, cap=False)
    m.column(-1.4, -4.9, z+2.2, 1.25, .5, "ddd9cf", 8, 0)
    for i in range(1, 9):              # standing seams on the clerestory roof
        m.box(-.6+i*.46, -15.3, 19.5, .05, 11.2, .07, "a4a9a3", bottom=False)
    for i in range(1, 5):
        m.box(.9+i*.58, -5.5, ROOF+1.45, .05, 2.7, .05, PALE, bottom=False)
    for x, y in ((2.6, -2.6), (1.4, -2.3)):
        m.column(x, y, ROOF, .13, .75, metal("bfc4c3"), 8)
    for s in (1.45, 2.8, 4.1, 5.45):
        south.panel(s, 15.95, .07, 2.5, "dfe0d9", .06)


def back(m, f):
    """Full-width glazing and stacked balconies face the Tehama Street yard."""
    for r, z in enumerate(FLOORS):
        for c, s in enumerate((2.4, 5.7)):
            f.panel(s, z+.1, 2.8, 2.45, GLOW if (r, c) in REAR_LIT else PANE, .04)
            if m.detail:
                for x in (-1.4, 0, 1.4):
                    f.panel(s+x, z+.1, .09, 2.45, "d5d2c7", .07)
                f.panel(s, z+2.5, 2.88, .09, "d5d2c7", .08)
        depth = 1.5
        f.box(W/2, z-.18, 7.1, depth, .18, "77604e", depth/2)
        if m.detail:
            y = -D-depth+.06
            m.rail([(-3.5, -D, z+1.05), (-3.5, y, z+1.05), (3.5, y, z+1.05), (3.5, -D, z+1.05)],
                   .035, "3c4042", 4)
            for x in (-3.5, 0, 3.5):
                m.beam((x, y, z), (x, y, z+1.05), .035, "3c4042", 4)
            for i in range(1, 28):
                x = -3.5+i*.25
                m.wire((x, y, z), (x, y, z+1.05), .012, "3c4042")
    f.panel(5.7, 2.6, 1.1, 2.05, "45494b", .04)
    f.panel(2.4, 2.9, 2.4, 1.5, PANE, .04)
    if m.detail:
        for x in (-3.4, 3.4):
            m.beam((x, -D-1.4, 1.8), (x, -D-1.4, FLOORS[-1]), .07, "4a4d4e", 4)


def escape(m, f):
    """Fire escape on the right bay, with shallow guards on the other two."""
    iron = metal("75423b")
    tint = "75423b"

    def guard(s0, s1, z, out, step):
        corners = [(s0, .02), (s0, out), (s1, out), (s1, .02)]
        for h, r in ((.95, .03), (.08, .025)):
            m.rail([f.pt(s, z+h, o) for s, o in corners], r, iron, 4)
        n = round((s1-s0)/step)
        for i in range(n+1):
            s = s0+(s1-s0)*i/n
            m.wire(f.pt(s, z+.08, out), f.pt(s, z+.95, out), .013, tint)

    for r, sill in enumerate(LEVELS):
        z = sill-.12
        f.box(6.58, z-.07, 2.7, .95, .07, iron, .5)
        guard(5.23, 7.93, z, .97, .18)
        for s in (5.4, 7.76):
            m.beam(f.pt(s, z-.75, .03), f.pt(s, z-.07, .85), .035, iron, 4)
        if r:
            for s in BAYS[:2]:
                guard(s-.95, s+.95, z, .3, .19)
            low = LEVELS[r-1]-.12
            for o in (.42, .86):
                m.beam(f.pt(5.75, z, o), f.pt(7.5, low, o), .05, iron, 4)
                m.beam(f.pt(5.75, z+.8, o), f.pt(7.5, low+.8, o), .022, iron, 4)
            for i in range(1, 13):
                k = i/13
                f.box(5.75+1.75*k, z+(low-z)*k, .2, .44, .03, iron, .64)
    # Ladder from the top landing over the cornice
    for s in (5.55, 5.95):
        m.beam(f.pt(s, LEVELS[2], .9), f.pt(s, 17.95, .9), .025, iron, 4)
        m.beam(f.pt(s, 17.95, .9), f.pt(s, 17.0, -.1), .025, iron, 4)
    for i in range(15):
        z = LEVELS[2]+.3+i*.33
        m.wire(f.pt(5.55, z, .9), f.pt(5.95, z, .9), .014, tint)
    m.beam(f.pt(7.98, .6, .08), f.pt(7.98, 15.1, .08), .05, "ae8443", 5)
