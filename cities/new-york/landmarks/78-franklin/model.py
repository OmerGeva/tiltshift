"""78 Franklin Street. Middle of three matching marble store and lofts.

X runs east along the frontage, Y runs into the block. Party walls at the
sides stay plain because the neighbors stand against them.
"""
from art import ashlar, brick, glass, metal, warm

PLACE = dict(name="78 Franklin Street", at=[-74.0043872, 40.7180843], angle=-31.13,
             group="building", detail=62, replace=[[0, 0, 3, 6]],
             view=[0, -10, 12, 19.85, 47, 16], anchor=[0, -8, 26])

W, E, S, N = -3.73, 3.71, -14.5, 14.42
FACE = .24  # marble in front of the sash plane
MARBLE = ashlar("e2caa0")
TRIM = "ecd9b2"
SHADE = "b7a585"
CORNICE = "ded8c8"
STORE = "e2ddd0"
STORE_DARK = "bdb8ab"
SASH = metal("34343a")
IRON = metal("2b2c32")
DARK = glass("45545f")
ON = warm("75746e")
BRICK = brick("9c6a55")
ROOF = "b5b2ab"
SEAM = "a5a39d"
DECK = "a8a49c"
COPING = "d9d6cd"

BAYS = (1.64, 3.72, 5.8)
OPEN = 1.26
# Floor line, sill, crown of the opening, next floor line.
FLOORS = ((5.3, 6.15, 9.55, 10.45), (10.45, 11.05, 13.95, 14.85),
          (14.85, 15.4, 17.95, 18.85), (18.85, 19.35, 21.55, 22.75))
LIT = {(0, 2), (1, 0), (3, 1)}


def head(m, w, s, crown, top, n):
    """Marble above a segmental opening, its soffit and the raised molding."""
    rise = .2

    def z(i):
        t = 2*i/n - 1
        return crown - rise*t*t

    def x(i, span=OPEN):
        return s + span*(i/n - .5)
    for i in range(n):
        m.quad(w.pt(x(i), z(i), FACE), w.pt(x(i+1), z(i+1), FACE),
               w.pt(x(i+1), top, FACE), w.pt(x(i), top, FACE), MARBLE)
        m.quad(w.pt(x(i), z(i), 0), w.pt(x(i+1), z(i+1), 0),
               w.pt(x(i+1), z(i+1), FACE), w.pt(x(i), z(i), FACE), SHADE)
        # Two stepped archivolts resting on the pilaster caps.
        for low, high, out, tint in ((.05, .2, .32, TRIM), (.2, .34, .41, TRIM)):
            if not m.detail and low < .1:
                continue
            span = OPEN + .42
            a, b = x(i, span), x(i+1, span)
            m.quad(w.pt(a, z(i)+low, out), w.pt(b, z(i+1)+low, out),
                   w.pt(b, z(i+1)+high, out), w.pt(a, z(i)+high, out), tint)
            m.quad(w.pt(a, z(i)+high, out), w.pt(b, z(i+1)+high, out),
                   w.pt(b, z(i+1)+high, FACE), w.pt(a, z(i)+high, FACE), tint)
            m.quad(w.pt(a, z(i)+low, FACE), w.pt(b, z(i+1)+low, FACE),
                   w.pt(b, z(i+1)+low, out), w.pt(a, z(i)+low, out), SHADE)


def window(m, w, s, sill, crown, on):
    h = crown - sill
    w.panel(s, sill, OPEN, h, SASH, .02)
    # Two-over-two sash. The curved marble head trims the top corners.
    if not m.detail:
        w.panel(s, sill+.1, OPEN-.16, h-.18, ON if on else DARK, .05)
        return
    for side in (-1, 1):
        w.panel(s+side*.29, sill+.1, .5, h*.5-.14, ON if on else DARK, .05)
        w.panel(s+side*.29, sill+h*.5+.04, .5, h*.5-.12, ON if on else DARK, .05)


def marble_floors(m, w):
    n = 8 if m.detail else 4
    length = w.length
    for f, (z, sill, crown, top) in enumerate(FLOORS):
        w.box(length/2, z, length, FACE, sill-z, MARBLE, FACE/2)
        edges = [0] + [e for s in BAYS for e in (s-OPEN/2, s+OPEN/2)] + [length]
        for a, b in zip(edges[::2], edges[1::2]):
            w.box((a+b)/2, sill, b-a, FACE, top-sill, MARBLE, FACE/2)
        for j, s in enumerate(BAYS):
            window(m, w, s, sill, crown, (f, j) in LIT)
            head(m, w, s, crown, top, n)
            if not m.detail:
                continue
            spring = crown - .2
            for side in (-1, 1):
                p = s + side*(OPEN/2+.12)
                w.box(p, sill, .2, .1, spring-sill-.16, TRIM, FACE+.05)
                w.box(p, spring-.16, .28, .19, .19, TRIM, FACE+.095)
            w.box(s, sill-.11, OPEN+.5, .17, .11, TRIM, FACE+.085)
            if f == 0:
                # Paneled balustrade below each second-floor window.
                w.panel(s, z+.2, OPEN-.06, .43, SHADE, FACE+.02)
                w.panel(s, z+.26, OPEN-.2, .31, TRIM, FACE+.04)
        # End piers with a sunk panel, then a sill course across the front.
        for side, s in ((-1, .3), (1, length-.3)):
            w.box(s, z, .52, .13, top-z-.02, TRIM, FACE+.065)
            if m.detail:
                w.panel(s, sill+.12, .26, crown-sill-.1, SHADE, FACE+.145)
                w.panel(s, z+.2, .28, .3, SHADE, FACE+.145)
                w.box(s, top-.58, .6, .22, .13, TRIM, FACE+.11)
        if f < 3:
            w.box(length/2, top-.19, length, .3, .19, TRIM, FACE+.15)
            if m.detail:
                w.box(length/2, top-.3, length, .16, .11, SHADE, FACE+.08)


def cornice(m, w):
    length = w.length
    w.box(length/2, 22.75, length, FACE+.1, 1.0, CORNICE, (FACE+.1)/2)
    w.box(length/2, 23.75, length-.04, .98, .24, CORNICE, .49)
    w.box(length/2, 23.99, length, 1.1, .28, TRIM, .55, top=COPING)
    if not m.detail:
        return
    w.box(length/2, 22.75, length, .12, .13, TRIM, FACE+.16)
    for i in range(8):
        s = .5 + (length-1)*i/7
        w.box(s, 23.36, .2, .54, .39, CORNICE, FACE+.37)
        w.box(s, 23.0, .16, .26, .36, CORNICE, FACE+.23)
        if i < 7:
            w.panel(s+(length-1)/14, 23.08, .55, .46, SHADE, FACE+.12)


def storefront(m, w):
    """Three cast-iron columns before a recessed timber and glass infill."""
    length = w.length
    back = m.wall((W, S+.62), (E, S+.62))
    back.panel(length/2, 0, length, 4.5, STORE_DARK, 0)
    m.quad(w.pt(0, 4.45, -.62), w.pt(length, 4.45, -.62),
           w.pt(length, 4.45, FACE), w.pt(0, 4.45, FACE), STORE_DARK)
    w.box(length/2, 4.45, length, FACE+.62, .62, STORE, (FACE-.62)/2)
    w.box(length/2, 5.07, length, .56, .23, STORE, FACE+.15, top=TRIM)
    m.box((W+E)/2, S+.2, 0, length, .84, .14, "8d8b87", bottom=False)
    for s in (.27, length-.27):
        w.box(s, .14, .5, FACE+.62, 4.31, STORE, (FACE-.62)/2)
        if m.detail:
            w.panel(s, .7, .26, 3.1, STORE_DARK, FACE+.02)
            w.box(s, 4.05, .56, .14, .18, STORE, FACE+.05)
    pitch = (length-1.04)/4
    for i in range(1, 4):
        x, y = w.xy(.52+pitch*i, .02)
        m.column(x, y, .5 if m.detail else .14, .17, 3.4 if m.detail else 4.31,
                 STORE, 12 if m.detail else 6, .145, cap=False)
        if m.detail:
            m.box(x, y, .14, .46, .46, .28, STORE, w.angle, bottom=False)
            m.column(x, y, .42, .2, .08, STORE, 12)
            m.column(x, y, 3.9, .15, .4, STORE, 8, .27, cap=False)
            m.column(x, y, 3.87, .19, .07, TRIM, 12)
            m.box(x, y, 4.3, .54, .5, .15, STORE, w.angle, top=False)
    for i in range(4):
        s = .52+pitch*(i+.5)
        door = i in (0, 2)
        lit = i in (1, 2)
        back.panel(s, .14, pitch-.3, 4.1, SASH, .03)
        back.panel(s, 3.3, pitch-.44, .82, DARK, .06)
        if door:
            for side in (-1, 1):
                p = s+side*(pitch-.42)/4
                back.panel(p, .85, (pitch-.6)/2, 2.25, ON if lit else DARK, .06)
        else:
            back.panel(s, .95, pitch-.44, 2.2, ON if lit else DARK, .06)
            back.panel(s, .2, pitch-.4, .62, STORE, .06)


def fire_escape(m, w):
    """Balconies on the two west bays, steep stairs and a drop ladder."""
    lo, hi, depth = .72, 4.62, .98
    near = FACE+.2
    far = near+depth
    levels = [f[1]-.2 for f in FLOORS]
    if not m.detail:
        for z in levels:
            w.box((lo+hi)/2, z, hi-lo, depth, .08, IRON, near+depth/2)
        return
    for z in levels:
        for i in range(7):
            w.box((lo+hi)/2, z, hi-lo, .075, .05, IRON, near+.06+i*(depth-.12)/6)
        for s in (lo, (lo+hi)/2, hi):
            m.beam(w.pt(s, z-.62, FACE), w.pt(s, z-.02, far-.1), .025, IRON, 4)
            m.beam(w.pt(s, z, far), w.pt(s, z+.92, far), .024, IRON, 4)
        for h in (.12, .5, .92):
            pts = [w.pt(lo, z+h, near), w.pt(lo, z+h, far),
                   w.pt(hi, z+h, far), w.pt(hi, z+h, near)]
            for a, b in zip(pts, pts[1:]):
                m.wire(a, b, .02, IRON)
        for i in range(27):
            s = lo+(hi-lo)*i/26
            m.wire(w.pt(s, z+.12, far), w.pt(s, z+.5, far), .009, IRON)
        # Crossed panels in the upper half of the railing.
        for i in range(4):
            a, b = lo+(hi-lo)*i/4, lo+(hi-lo)*(i+1)/4
            m.wire(w.pt(a, z+.5, far), w.pt(b, z+.92, far), .012, IRON)
            m.wire(w.pt(a, z+.92, far), w.pt(b, z+.5, far), .012, IRON)
    for z, top in zip(levels, levels[1:]):
        a, b = 2.1, 3.65
        for d in (near+.32, near+.84):
            m.beam(w.pt(a, z+.05, d), w.pt(b, top+.03, d), .035, IRON, 4)
            m.wire(w.pt(a, z+.85, d), w.pt(b, top+.8, d), .016, IRON)
        for i in range(1, 14):
            t = i/14
            w.box(a+(b-a)*t, z+(top-z)*t, .17, .5, .025, IRON, near+.58)
    for s in (3.8, 4.15):
        m.wire(w.pt(s, 3.3, far+.05), w.pt(s, 7.1, far+.05), .022, IRON)
    for i in range(12):
        m.wire(w.pt(3.8, 3.45+i*.3, far+.05), w.pt(4.15, 3.45+i*.3, far+.05), .014, IRON)


def rear(m, w):
    for f, (z, sill, crown, _) in enumerate(((0, 1.2, 3.9, 0),) + FLOORS):
        for j in range(3):
            s = w.length*(j+.5)/3
            on = (f, j) in ((1, 1), (3, 0), (4, 2))
            w.panel(s, sill+.2, 1.25, crown-sill-.4, SASH, .02)
            w.panel(s, sill+.28, 1.1, crown-sill-.56, ON if on else DARK, .05)
            if m.detail:
                w.panel(s, (sill+crown)/2-.03, 1.2, .07, SASH, .07)
                w.box(s, sill+.06, 1.5, .14, .14, SHADE, .07)
                w.box(s, crown-.2, 1.5, .1, .22, SHADE, .05)
    w.box(w.length/2, 23.3, w.length, .3, .42, BRICK, -.1, top=COPING)


def roof(m):
    # Surveyed levels fall gently from the cornice to the rear wall.
    front, back = 23.95, 23.45
    m.quad((W, S, front), (E, S, front), (E, N, back), (W, N, back), ROOF)

    def at(y):
        return front + (back-front)*(y-S)/(N-S)
    # East party parapet, thicker along the last few metres.
    m.box(E-.2, (S+1.2+9.5)/2, 23.4, .4, 9.5-S-1.2, 2.1, BRICK, top=COPING, bottom=False)
    m.box(E-.6, (9.5+N)/2, 23.4, 1.2, N-9.5, 2.25, BRICK, top=COPING, bottom=False)
    # Front stair bulkhead and the screen behind the deck.
    m.box(2.3, -10.8, 23.7, 1.85, 2.1, 2.05, "8e8a84", top="77746f", bottom=False)
    m.box(1.75, -7.2, 23.6, 3.0, .22, 2.05, COPING, bottom=False)
    m.box(-1.15, -6.9, 23.6, .95, .8, 1.75, metal("8b8a88"), bottom=False)
    deck = [(W+.35, -12.9), (1.2, -12.9), (1.2, -7.5), (W+.35, -7.5)]
    m.prism(deck, 23.7, 24.08, DECK)
    if not m.detail:
        return
    for i in range(1, 7):
        y = -12.9+i*.77
        m.box((W+1.55)/2, y, 24.08, 1.2-W-.35, .08, .02, "5e5b57", bottom=False)
    for i in range(17):
        y = -5.6+i*1.18
        x = E-1.25 if y > 9.4 else E-.42
        m.box((W+x)/2, y, at(y)-.02, x-W-.06, .07, .055, SEAM, bottom=False)
    m.box(.35, -4.5, 23.65, 1.35, 1.05, .42, SEAM, top="c4c1b9", bottom=False)
    m.box(2.3, -9.72, 23.95, .8, .06, 1.6, "4e4d4d", bottom=False)
    for x, y, h in ((-3.1, -3.4, .8), (-2.9, 1.2, .55), (-3.2, 4.8, .7), (1.9, 8.2, .5)):
        m.column(x, y, 23.4, .09, h+.2, metal("797a7c"), 6)


def build(m):
    ring = [(W, S), (E, S), (E, N), (W, N)]
    south, east, north, west = m.walls(ring)
    # Sash plane over the shop, which is open to its recessed front below.
    south.panel(south.length/2, 5.07, south.length, 23.95-5.07, SHADE, 0)
    # Marble returns cover the corners that stand proud of the neighbors.
    turn = S+1.2
    for x, a, b in ((E, S, turn), (W, turn, S)):
        m.quad((x, a, 0), (x, b, 0), (x, b, 23.93), (x, a, 23.93), MARBLE)
    m.quad((E, turn, 0), (E, N, 0), (E, N, 23.45), (E, turn, 23.93), BRICK)
    m.quad((E, N, 0), (W, N, 0), (W, N, 23.45), (E, N, 23.45), BRICK)
    m.quad((W, N, 0), (W, turn, 0), (W, turn, 23.93), (W, N, 23.45), BRICK)
    storefront(m, south)
    marble_floors(m, south)
    cornice(m, south)
    fire_escape(m, south)
    rear(m, north)
    roof(m)
