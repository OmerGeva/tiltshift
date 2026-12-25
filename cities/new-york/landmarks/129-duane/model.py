"""129 Duane Street. Local Y runs through the block from Duane to Thomas."""
from math import cos, sin, pi
from art import brick, glass, leaf, metal, window

PLACE = dict(name="129 Duane Street", at=[-74.0072080, 40.7164289], angle=-30.86,
             group="building", detail=60, anchor=[0, -14, 24],
             view=[0, -7, 20, 18.85, 46, 14], replace=[[0, 0, 3, 6]])

X = 3.77                     # half of the 25 foot party-wall width
S, N = -27.35, 27.3          # Duane and Thomas building lines
D = .3                       # depth of the facade relief
PAINT = "e6bd9f"
TRIM = "f0cfb3"
SHADE = "cda084"
IRON = "d8cbb7"
BRICK = brick("99604c")
PARTY = brick("a67a62")
STONE = "cdbfa9"
STUCCO = "d9ba78"
GREY = "aaa9a2"
ROOF = "b1afa8"
PAVER = "bdbab0"
PLANK = "505a65"
STEEL = metal("bcc2c4")
DARK = glass("33434d")
SKY = glass("5d7581")
LIT = window("6d6758")
SASH = "2f3234"
GREEN = leaf("4c6a3b")


def pane(w, s, z, width, h, on, detail):
    w.panel(s, z, width, h, LIT if on else DARK, .02)
    if detail:
        w.panel(s, z, .07, h, SASH, .07)
        w.panel(s, z+h*.52, width, .08, SASH, .07)


def arcade(m, w, z, sill, spandrel, spring, top, lights):
    """Three tall arches, each holding a square window under a round one."""
    pitch, r = w.length/3, .86
    n = 10 if m.detail else 6
    for i in range(3):
        c = (i+.5)*pitch
        pane(w, c, z+.35, 2*r, sill-z-.35, lights[0] == i, m.detail)
        # The arched pane sits behind the masonry, so a rectangle suffices.
        pane(w, c, spandrel, 2*r, spring+r-spandrel, lights[1] == i, m.detail)
        w.box(c, z, 2*r, .2, .35, TRIM, .1)
        w.box(c, sill, 2*r, .16, spandrel-sill, PAINT, .08)
        arc = [(c-r*cos(pi*j/n), spring+r*sin(pi*j/n)) for j in range(n+1)]
        for (a, h), (b, k) in zip(arc, arc[1:]):
            m.quad(w.pt(a, h, D), w.pt(b, k, D), w.pt(b, top, D), w.pt(a, top, D), PAINT)
            if m.detail:
                m.quad(w.pt(a, h, 0), w.pt(b, k, 0), w.pt(b, k, D), w.pt(a, h, D), SHADE)
                def rim(s, q, f, o):
                    return w.pt(c+(s-c)*f, spring+(q-spring)*f, o)
                m.quad(rim(a, h, 1.06, D+.05), rim(b, k, 1.06, D+.05),
                       rim(b, k, 1.25, D+.05), rim(a, h, 1.25, D+.05), TRIM)
        if m.detail:
            w.box(c, spandrel-.12, 2*r, .28, .12, TRIM, .14)
            w.box(c, sill, 2*r, .28, .12, TRIM, .14)
            for j in range(7):
                w.box(c+(j-3)*.235, sill+.12, .12, .14, spandrel-sill-.24, TRIM, .2)
    for i in range(4):
        left = max(0, i*pitch-(pitch/2-r))
        right = min(w.length, i*pitch+(pitch/2-r))
        s, width = (left+right)/2, right-left
        w.box(s, z, width, D, top-z, PAINT, D/2)
        if m.detail:
            w.box(s, z, width+.02, .12, .42, TRIM, D+.05)
            w.box(s, spring-.42, width+.02, .12, .4, TRIM, D+.05)


def duane(m):
    w = m.wall((-X, S+D), (X, S+D))
    pitch = w.length/3
    # Cast-iron storefront, two shop bays and the lobby door.
    for i in range(3):
        c = (i+.5)*pitch
        w.panel(c, .15, pitch-.3, 4.15, LIT if i == 1 else DARK, .02)
        if m.detail:
            w.box(c, .15, pitch-.4, .14, .55 if i < 2 else .1, SASH, .08)
            w.panel(c, 3.2, pitch-.4, .1, SASH, .08)
            for t in (-.42, .42):
                w.panel(c+t, .5, .07, 3.8, SASH, .08)
    for s in (.2, w.length-.2):
        w.box(s, 0, .4, D+.05, 4.3, IRON, D/2)
    for i in (1, 2):
        x, y = w.xy(i*pitch, .17)
        m.column(x, y, 0, .19, 4.3, IRON, 10 if m.detail else 6, .16, cap=False)
        if m.detail:
            w.box(i*pitch, 0, .48, .42, .45, IRON, .17)
            w.box(i*pitch, 4.02, .46, .42, .28, IRON, .17)
    w.box(w.length/2, 4.3, w.length, .42, .72, IRON, .21)
    w.box(w.length/2, 5.02, w.length, .72, .26, TRIM, .36)
    # Two double-height tiers above. The fourth-floor sill divides them.
    arcade(m, w, 5.28, 8.75, 9.6, 11.8, 13.2, (1, 0))
    w.box(w.length/2, 13.2, w.length, .52, .42, TRIM, .26)
    arcade(m, w, 13.62, 16.75, 17.5, 19.45, 21.15, (2, 1))
    # Bracketed stone cornice.
    w.box(w.length/2, 21.15, w.length, .4, 1.45, PAINT, .2)
    w.box(w.length/2, 22.6, w.length, 1.02, .3, TRIM, .51)
    w.box(w.length/2, 22.9, w.length, 1.22, .5, PAINT, .61, top=TRIM)
    if m.detail:
        w.box(w.length/2, 21.3, w.length, .5, .14, TRIM, .25)
        for i in range(8):
            w.box(.22+i*(w.length-.44)/7, 21.7, .24, .56, .9, TRIM, .66)
        for i in range(29):
            w.box(.14+i*(w.length-.28)/28, 22.36, .13, .14, .2, TRIM, .47)
    # Raised diamond-plate vault cover in front of the shop.
    m.box(0, S-.5, 0, 2*X, 1, .15, metal("73777a"))


def thomas(m):
    w = m.wall((X, N-D), (-X, N-D))
    pitch, half = w.length/3, .68
    rows = ((5.95, 2.85), (10.2, 2.7), (14.3, 2.55), (18.3, 2.45))
    lamps = {(0, 2), (2, 0), (3, 1)}
    for i in range(3):
        c = (i+.5)*pitch
        w.panel(c, .15, pitch-.3, 4.2, SKY if i == 2 else DARK, .02)
        if m.detail:
            w.box(c, .15, pitch-.4, .14, .7, "4c5355", .08)
            w.panel(c, 3.15, pitch-.4, .1, SASH, .08)
        for j, (z, h) in enumerate(rows):
            pane(w, c, z, 2*half, h, (j, i) in lamps, m.detail)
            if m.detail:
                w.panel(c, z+h, 2*half+.36, .34, STONE, D+.025)
                w.box(c, z-.16, 2*half+.24, .16, .16, STONE, D+.04)
    for i in range(4):
        w.box(min(max(i*pitch, .18), w.length-.18), 0, .36, D, 4.35, "8c8e89", D/2)
        left = max(0, (i-.5)*pitch+half)
        right = min(w.length, (i+.5)*pitch-half)
        w.box((left+right)/2, 4.95, right-left, D, 17.55, BRICK, D/2)
    w.box(w.length/2, 4.35, w.length, D+.1, .6, "9d9f99", D/2+.05)
    # Brick bands between the piers, butted to the window heads and sills.
    levels = [4.95] + [q for z, h in rows for q in (z, z+h)] + [22.5]
    for z, top in zip(levels[::2], levels[1::2]):
        for i in range(3):
            w.box((i+.5)*pitch, z, 2*half, D, top-z, BRICK, D/2)
    w.box(w.length/2, 22.5, w.length, .62, .38, STONE, .31)
    w.box(w.length/2, 22.88, w.length, D, 1.52, BRICK, D/2)
    w.box(w.length/2, 24.4, w.length, D+.12, .15, STONE, D/2)
    m.box(0, N+.4, 0, 2*X, .8, .15, metal("73777a"))


def skylight(m, x, y, z, w, d, h=.35, frame="777d7f"):
    m.box(x, y, z, w, d, h, frame, top=SKY)
    if m.detail:
        for i in range(1, max(2, round(max(w, d)/.9))):
            t = i/max(2, round(max(w, d)/.9))-.5
            if w > d:
                m.box(x+t*w, y, z+h, .07, d, .05, frame)
            else:
                m.box(x, y+t*d, z+h, w, .07, .05, frame)


def hedge(m, x, y0, y1):
    """Evergreens in a continuous dark planter beside a terrace wall."""
    m.box(x, (y0+y1)/2, 23.3, .62, y1-y0, .55, PLANK)
    n = round((y1-y0)/.92)
    if m.detail:
        for i in range(n):
            m.column(x, y0+(i+.5)*(y1-y0)/n, 23.85, .36, 1.45+.18*(i*5 % 3), GREEN, 6, .06)
    else:
        m.box(x, (y0+y1)/2, 23.85, .42, y1-y0-.3, 1.35, GREEN)


def roof(m):
    # Low southern roof, its transverse breaks and glazing, seen from above.
    for side in (-1, 1):
        m.box(side*(X-.13), -16, 23.1, .26, 22.2, .36, GREY)
    skylight(m, 1.75, -23.5, 23.1, 1.7, 2.3)
    skylight(m, -1, -8, 23.1, 1.4, 2.2)
    skylight(m, -2.75, -18.2, 23.1, 1.2, 1.1)
    skylight(m, -1.15, -18.2, 23.1, 1.2, 1.1)
    ring = [(-1.7, -17.55), (2.15, -17.55), (2.15, -15), (-1.7, -15)]
    m.prism(ring, 23.1, 23.5, GREY, cap=False)
    ridge = (.2, -16.3, 24.75)
    for a, b in zip(ring, ring[1:]+ring[:1]):
        m.tri((*a, 23.5), (*b, 23.5), ridge, "bcbbb4")
    if m.detail:
        for y in (-24.85, -22.05, -19, -14.8):
            m.box(0, y, 23.1, 2*X-.6, .16, .16, "777b7c")
        for x, y in ((-1.4, -12.4), (-.7, -11.2), (-1.9, -10.6), (1.5, -12.8), (2.4, -9.5)):
            m.column(x, y, 23.1, .13, .85, STEEL, 7)
        for i in range(3):
            m.box(2.95, -21.2+i*1.15, 23.1, .8, .8, .75, "c4c8c5", top="868d8f")
    # Stair and lift bulkhead, then the lower wall that closes the terrace.
    m.prism([(-2.17, -4.72), (X, -4.72), (X, -1.51), (-2.17, -1.51)], 23.1, 28.4, GREY, cap="c5c4bb")
    m.prism([(-X, -4.72), (-2.17, -4.72), (-2.17, -1.51), (X, -1.51), (X, 0), (-X, 0)],
            23.1, 25.7, STUCCO, cap="8d8880")
    screen = m.wall((X, 0), (-X, 0))
    screen.panel(3.75, 23.95, 4.6, 1.55, SASH, .04)
    screen.panel(3.75, 24.05, 4.4, 1.35, "d9dad5", .08)
    if m.detail:
        w = m.wall((-2.17, -4.72), (X, -4.72))
        w.panel(1.2, 23.15, 1, 2.1, "596064")
        m.box(.8, -3.1, 28.4, 5.1, .1, .02, "a5a59d")
    # Garden terrace, bounded by stucco party walls.
    for side in (-1, 1):
        m.box(side*(X-.1), 9.95, 23.3, .2, 19.9, 1.1, STUCCO)
    hedge(m, -3.2, 1.1, 14.8)
    hedge(m, 3.2, 1.1, 14.8)
    m.box(-.3, 11.9, 23.3, 4.3, 4.6, .5, PLANK)
    m.box(-1.15, 11.1, 23.8, 2.1, 1.9, .16, "447a92", top=glass("6aa6ba"))
    m.box(-.6, 7.3, 23.3, 3.4, 3.2, .55, PLANK, top="60714a")
    skylight(m, -.8, 6.3, 23.85, 1.15, 1.15, .3, "d5d3ca")
    if m.detail:
        for y in (2.2, 3.5, 4.8, 15.6, 16.9, 18.2):
            m.box(0, y, 23.3, 5.6, .045, .012, "8d8c86")
        for x, y in ((-1.7, 7.3), (-.5, 8.1), (.5, 7.2), (.4, 8.3), (-1.6, 8.4)):
            m.column(x, y, 23.85, .42, .4, GREEN, 7, .22)
        m.box(.6, 17.2, 23.98, 1.7, 1, .08, "a56c49")
        for x in (.05, 1.15):
            m.box(x, 17.2, 23.3, .08, .7, .68, "8c5a3c")
        m.column(.6, 17.2, 24.06, .04, 1.65, "8c5a3c", 5)
        m.column(.6, 17.2, 25.65, 1.2, .42, "cf8670", 8, .05)
        m.box(-.2, 1.25, 23.3, 2.1, .8, .45, "a3423b")
    # Glazed penthouse behind the Thomas Street parapet.
    m.box(0, 22.2, 23.3, 2*X, 4.5, 3.9, STUCCO, top=ROOF)
    w = m.wall((-X, 19.95), (X, 19.95))
    w.panel(3.55, 23.4, 4.5, 2.05, DARK, .04)
    w.panel(2.4, 25.6, 2.2, 1.1, SKY, .04)
    w.panel(4.7, 25.6, 2.2, 1.1, LIT, .04)
    if m.detail:
        for i in range(5):
            w.panel(1.3+i*1.125, 23.4, .09, 2.05, "e4e3dc", .09)
        w.panel(3.55, 25.45, 4.65, .15, "e4e3dc", .09)
        w.panel(3.55, 26.7, 4.65, .1, "e4e3dc", .09)
        w.panel(3.55, 25.6, .1, 1.1, "e4e3dc", .09)
        w.panel(.55, 25.2, .9, 1.9, PARTY, .05)
        w = m.wall((X, 24.45), (-X, 24.45))
        for s in (2, 5.5):
            w.panel(s, 24.4, 1.5, 1.9, SKY)
    for x in (-1.7, 1.1):
        m.box(x, 22.1, 27.2, 1.3, 1.4, .18, "c6c4bb")
    # Stainless flues shown in the southeast corner of the penthouse.
    m.box(3.1, 19.45, 23.3, 1.2, .9, 2.9, PLANK)
    for i in range(3):
        m.column(2.72+i*.38, 19.45, 26.2, .15, 1.8, STEEL, 8 if m.detail else 5)
    for side in (-1, 1):
        m.box(side*(X-.13), 25.7, 24, .26, 2.45, .5, BRICK)


def build(m):
    south, middle, north = S+D, -4.72, N-D
    # The painted front turns the exposed corner beside the set-back neighbor.
    turn = -26.2
    m.prism([(-X, south), (X, south), (X, turn), (-X, turn)], 0, 23.1, PAINT, cap=ROOF)
    m.prism([(-X, turn), (X, turn), (X, middle), (-X, middle)], 0, 23.1, PARTY, cap=ROOF)
    m.prism([(-X, middle), (X, middle), (X, 24.45), (-X, 24.45)], 0, 23.3, PARTY, cap=PAVER)
    m.prism([(-X, 24.45), (X, 24.45), (X, north), (-X, north)], 0, 24, PARTY, cap=GREY)
    duane(m)
    thomas(m)
    roof(m)
