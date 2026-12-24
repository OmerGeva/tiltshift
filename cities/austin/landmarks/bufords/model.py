"""Buford's, 700 West Sixth Street · Austin, Texas.

Local axes follow the street grid. +Y runs up Rio Grande Street and -Y faces
West Sixth. Zero is 144.4 m NAVD88, near the entrance on the corner.
"""
from math import cos, sin, tau
from art import ashlar, glass, lit, metal, standing_seam, warm, washed, window
from details import planter

PLACE = {'name': "Buford's",
 'at': [-97.7496743, 30.2702999],
 'angle': -17.5,
 'group': 'building',
 'order': 40,
 'view': [1.5, -5, 5, 19.35, 56, -52],
 'detail': 67,
 'replace': [[0, 0, 9, 9]],
 'anchor': [1, 0, 16.4]}

STONE = ashlar("c3b190")
STEEL = metal("38393c")
BROWN = metal("4d3833")
TIMBER = "7f6049"
DECK = "8b7460"
PALE = standing_seam("d3d9dd")
SEAM = standing_seam("a9b4ba")
SLATE = standing_seam("8a9ba8")
DARK = glass("2c353b")
ROOM = window("5b4938")
UPPER = 4.75


def slab(m, ring, heights, thick, top, side):
    """Sloping roof sheet with a visible soffit."""
    n = len(ring)
    hi = [(*p, z) for p, z in zip(ring, heights)]
    lo = [(x, y, z-thick) for x, y, z in hi]
    for k in range(1, n-1):
        m.tri(hi[0], hi[k], hi[k+1], top)
        m.tri(lo[0], lo[k+1], lo[k], side)
    for k in range(n):
        j = (k+1) % n
        m.quad(lo[k], lo[j], hi[j], hi[k], side)


def rail(m, a, b, z, *, lights=True):
    """Slim horizontal railing with small strung bulbs."""
    w = m.wall(a, b)
    L = w.length
    w.box(L/2, z+1.02, L, .1, .1, STEEL)
    n = max(1, round(L/(1.7 if m.detail else 5)))
    for i in range(n+1):
        w.box(L*i/n, z, .09, .09, 1.05, STEEL)
    if m.detail:
        for j in range(3):
            w.box(L/2, z+.2+j*.26, L, .045, .045, STEEL, top=False)
    if lights:
        k = max(1, round(L/1.15))
        for i in range(k):
            if m.detail or i % 3 == 1:
                w.box(L*(i+.5)/k, z+(.72 if i % 2 else .82), .11, .08, .13, lit("ffd48b"), .1)


def post(m, x, y, z, top, r=.13, paint=STEEL):
    m.box(x, y, z, 2*r, 2*r, top-z, paint, top=False, bottom=False)


def opening(w, s, z, width, h, pane, trim=BROWN, bars=1):
    """Framed pane. The lit panes stay the same in the overview."""
    w.box(s, z-.1, width+.24, .12, h+.2, trim, .03)
    w.panel(s, z, width, h, pane, .12)
    if w.model.detail:
        for i in range(bars):
            w.box(s-width/2+width*(i+1)/(bars+1), z, .08, .06, h, trim, .14, top=False)


def heart(n):
    """Original heart curve, one metre high with its tip at the bottom."""
    pts = []
    for i in range(n):
        t = tau*i/n
        x = 16*sin(t)**3
        y = 13*cos(t)-5*cos(2*t)-2*cos(3*t)-cos(4*t)
        pts.append((-x/29, (y+17)/29))
    return pts


def sign(m, face, s, z, h):
    """Blank red heart with marquee bulbs. The real lettering is omitted."""
    pts = heart(32)
    red, edge = washed("d4211e"), metal("7e1c1a")
    f = [face.pt(s+x*h, z+y*h, .42) for x, y in pts]
    b = [face.pt(s+x*h, z+y*h, .06) for x, y in pts]
    mid, back = face.pt(s, z+.55*h, .42), face.pt(s, z+.55*h, .06)
    for i in range(32):
        j = (i+1) % 32
        m.tri(mid, f[i], f[j], red)
        m.tri(back, b[j], b[i], edge)
        m.quad(b[i], b[j], f[j], f[i], edge)
    for i in range(0, 32, 2):
        x, y = pts[i]
        face.box(s+x*h*.88, z+(.55+(y-.55)*.88)*h-.08, .17, .12, .17, lit("ffe0a4"), .48)


def unit(m, x, y, z, w, d, h):
    m.box(x, y, z, w, d, h, metal("aeb5b5"), top="c2c7c5")
    if m.detail:
        m.column(x, y, z+h, min(w, d)*.32, .1, "555d60", 10)


def build(m):
    # West wing: a plain volume with a service roof.
    m.prism([(-13.35, -12.1), (-11.8, -12.1), (-11.8, -15.3), (-6.6, -15.3), (-6.6, 1.4),
             (-13.35, 1.4)], -2.4, 8.2, STONE, cap="bcc1bf")
    m.box(-9.1, 10.1, -1.6, 8.5, 17.4, 10.2, STONE, top="ccd0cc")
    for x, y, w, d in [(-13.2, 10.1, .3, 17.4), (-9.1, 18.65, 8.5, .3)]:
        m.box(x, y, 8.6, w, d, .35, "b0aca0")
    for x, y, w, d, h in [(-11.9, -8.7, 1.3, 1.5, 1.0), (-10, -8.6, 1.1, 1.2, .9),
                          (-11.9, -6.1, 1.2, 1.3, 1.1), (-9.9, -5.8, 1.3, 1.6, 1.1),
                          (-11.7, -3.2, 1.5, 1.2, .9), (-9.8, -2.7, 1.2, 1.2, .9),
                          (-10.6, .1, 1.4, 1.1, 1.0)]:
        unit(m, x, y, 8.2, w, d, h)
    unit(m, -10.4, 5.2, 8.6, 1.2, 1.5, .7)
    unit(m, -10.5, 13.8, 8.6, 1.3, 1.1, .6)
    if m.detail:
        m.box(-8.65, -5.6, 8.2, .32, 9.4, .3, metal("c5cac8"))
        m.box(-10.5, 9.5, 8.6, .3, 6.5, .25, metal("c5cac8"))

    # Stone hall. Its upper south wall sits behind a covered balcony.
    m.box(.7, -8.1, -1.9, 14.6, 10.2, 10.15, STONE, top=False)
    m.box(.7, -14.75, -1.9, 14.6, 3.5, 2.95, STONE, top=DECK)
    m.box(.7, -14.9, UPPER-.3, 14.6, 3.6, .3, BROWN, top=DECK)
    for x0, x1, y0, z0, y1, z1 in [(-6.6, 8.5, -16.7, 8.3, -10, 8.65),
                                 (-6.6, 8.5, -10, 8.65, -7, 9.6),
                                 (-6.6, 8.5, -7, 9.6, -3, 8.7)]:
        slab(m, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], [z0, z0, z1, z1], .22, SEAM, BROWN)
    for x, turn in ((-6.6, 1), (8, -1)):
        ring = [(x, -3, 8.2), (x, -13.2, 8.2), (x, -10, 8.36), (x, -7, 9.3), (x, -3, 8.4)]
        for k in range(1, 4):
            a, b, c = ring[0], ring[k], ring[k+1]
            m.tri(*((a, b, c) if turn > 0 else (a, c, b)), STONE)
    front = m.wall((-6.6, -13.2), (8, -13.2))
    for i in range(5):
        opening(front, 1.6+i*2.85, UPPER+.1, 2.05, 2.75, ROOM if i in (1, 4) else DARK, bars=1)
    street = m.wall((-6.6, -16.5), (8, -16.5))
    for i in range(6):
        x = -6.4+i*2.84
        post(m, x, -16.35, 1, 8.15, .12, BROWN)
    lower = m.wall((-6.6, -13.2), (8, -13.2))
    for i in range(4):
        opening(lower, 2+i*3.5, 1.15, 2.2, 2.6, ROOM if i in (0, 2) else DARK, bars=2)
    rail(m, (-6.6, -16.6), (7.4, -16.6), UPPER)
    east = m.wall((8, -13.2), (8, -3))
    for i in range(3):
        opening(east, 1.8+i*3.25, UPPER+.1, 2.3, 2.7, ROOM if i == 1 else DARK, bars=2)
        opening(east, 1.8+i*3.25, 1.2, 2.1, 2.5, ROOM if i == 2 else DARK, bars=1)

    # Rear hall below the upper deck, with a dark service bar at the alley.
    m.box(1.5, 7.8, -1.5, 13, 21.4, UPPER+1.2, STONE, top=False)
    m.prism([(-4.85, -3), (14, -3), (14, 18.3), (-4.85, 18.3)], UPPER-.3, UPPER, BROWN,
            cap=DECK, bottom=True)
    m.box(1.8, 16.3, UPPER, 13, 3.4, 2.75, BROWN, top="77716a")
    alley = m.wall((14, 18), (-4.85, 18))
    for i in range(4):
        alley.panel(7.3+i*3.1, UPPER+.95, 1.7, 1.25, ROOM if i == 2 else DARK, .1)
    alley.panel(8.4, .8, 2.2, 2.4, BROWN, .55)
    ground = m.wall((8, -3), (8, 18.3))
    for i in range(5):
        opening(ground, 2.6+i*4.1, 1.35, 2.65, 2.5, ROOM if i in (1, 3) else DARK, bars=2)
    rail(m, (14, -3), (14, 8.7), UPPER)
    # An island bar and tables read through the open sides.
    m.box(1.8, 5.2, UPPER, 6.4, 2.6, 1.1, BROWN, top=TIMBER)
    m.box(1.8, 5.2, UPPER+2.45, 6.7, 2.9, .3, BROWN)
    for x in (-1.2, 4.8):
        m.box(x, 5.2, UPPER+1.1, .2, 2.1, 1.35, warm("755233"))
    if m.detail:
        for x, y in [(11.7, -1), (11.7, 2.2), (11.7, 5.4), (7.2, .2), (3.2, .2), (-1.3, .2),
                     (7.8, 10), (3.5, 10.4), (-.8, 10)]:
            m.box(x, y, UPPER+.72, 1.35, .85, .08, TIMBER)
            m.box(x, y, UPPER, .12, .12, .72, STEEL, top=False)
            for s in (-1, 1):
                m.box(x+s*.4, y+.72, UPPER+.44, .34, .3, .07, "597d72")
                m.box(x+s*.4, y-.72, UPPER+.44, .34, .3, .07, "597d72")

    # Large pale roof added above the open deck. The west bay folds down.
    top, fold, low = 11.55, 11.95, 11.25
    slab(m, [(-7.8, -7), (-4.8, -7), (-4.8, 18.6), (-7.8, 18.6)], [top, fold, fold, top],
         .28, PALE, STEEL)
    slab(m, [(-4.8, -7), (7.9, -7), (7.9, 18.6), (-4.8, 18.6)], [fold, low+.22, low+.22, fold],
         .28, PALE, STEEL)
    slab(m, [(7.9, -3.9), (14.2, -3.9), (14.2, 8.75), (7.9, 8.75)],
         [low+.22, low, low, low+.22], .28, PALE, STEEL)
    slab(m, [(7.9, 8.75), (11.35, 8.75), (11.35, 18.1), (7.9, 18.1)],
         [low+.22, low+.1, low+.1, low+.22], .28, PALE, STEEL)
    for y in (-3.4, 1.8, 7, 12.2, 17.5):
        if y < 9:
            post(m, 13.75, y, UPPER, low-.2)
        post(m, 7.7, y, UPPER, low, .11)
        post(m, -4.95, y, 8.5, 11.7, .11)
        if m.detail:
            m.beam((-7.5, y, 11.18), (-4.8, y, 11.55), .1, STEEL, 4)
            m.beam((-4.8, y, 11.55), (13.9 if y < 9 else 11.2, y, low-(.36 if y < 9 else .26)), .1, STEEL, 4)
            if y < 9:
                m.beam((13.75, y, 9.7), (12.5, y, 10.95), .07, STEEL, 4)
    for x in (-7.2, -2, 3, 7.7):
        post(m, x, -6.7, 9.2, 11.35 if x < -5 else 11.75-(x+4.8)*.038, .1)
    for i, (x, y) in enumerate([(-6.2, 1), (-6, 8), (-6.2, 14), (-1.5, -4), (-1.2, 3.5),
                                (-.5, 10.5), (3.2, -1.5), (3.8, 7), (8.6, 3), (9.3, 9.5),
                                (12, -.5)]):
        z = 11.55 if x < -5 else 11.9-(x+4.8)*.036
        m.box(x, y, z-.12, .15, .15, .82, metal("878e90"))
    # Taller stair roof at the alley corner.
    m.box(12.65, 13.4, -.5, 2.7, 9.2, 12.4, BROWN, top=False)
    slab(m, [(10.6, 8.6), (14.25, 8.6), (14.25, 18.4), (10.6, 18.4)], [12.45, 12.45, 15.6, 15.6],
         .24, SLATE, STEEL)
    for x in (11.3, 14):
        a, b, c = (x, 8.8, 11.9), (x, 18, 11.9), (x, 18, 15.25)
        d = (x, 8.8, 12.28)
        if x > 12:
            m.quad(a, b, c, d, BROWN)
        else:
            m.quad(b, a, d, c, BROWN)
    m.quad((14, 18, 11.9), (11.3, 18, 11.9), (11.3, 18, 15.25), (14, 18, 15.25), BROWN)
    stair = m.wall((14, 8.8), (14, 18))
    for i, z in enumerate((2.1, 5.7, 9.2)):
        stair.panel(2.2+i*2.3, z, 1.5, 2, ROOM if i == 1 else DARK, .06)

    # Side deck and raised patio along Rio Grande.
    m.prism([(8, -13.2), (11.6, -13.2), (14, -11), (14, 8.8), (8, 8.8)], -1.6, 1, BROWN, cap=DECK)
    m.prism([(8, -13), (11.6, -13), (13.6, -11.2), (13.6, -3), (8, -3)], UPPER-.3, UPPER,
            BROWN, cap=DECK, bottom=True)
    rail(m, (13.6, -11), (13.6, -3), UPPER)
    side = m.wall((14, -11), (14, 8.8))
    for i in range(7):
        s = .4+i*3.15
        x, y = side.xy(s)
        post(m, x-.1, y, 1, UPPER-.25, .13, BROWN)
        if i in (1, 2, 3):
            side.box(s+1.55, 2.15, 1.5, .55, 1.65, "4b4946", .05, top="77736d")
    rail(m, (14, -11), (14, 8.8), 1)
    # Bare pergola beams over the east deck.
    for y in (-11.8, -9.9, -8, -6.1, -4.2):
        m.box(10.9, y, 8, 5.7, .16, .22, BROWN)
    for x in (8.6, 13.4):
        m.box(x, -8, 7.8, .18, 7.9, .2, BROWN)
    for y in (-11.7, -8, -4.4):
        post(m, 13.4, y, UPPER, 7.8, .1, BROWN)

    # South patio, planters and seamed awning.
    m.box(1.4, -18.35, -1.9, 13.6, 3.7, 2.9, BROWN, top=DECK)
    m.box(.7, -20.55, -1.9, 12.2, .75, 2.55, BROWN, top="54633f")
    slab(m, [(-1.3, -20.05), (7.3, -20.05), (7.3, -16.55), (-1.3, -16.55)],
         [3.55, 3.55, 4.3, 4.3], .16, SEAM, BROWN)
    for x in (-1.1, 1.7, 4.5, 7.1):
        post(m, x, -19.85, 1, 3.45, .1, BROWN)
    rail(m, (-5.4, -20.1), (7.2, -20.1), 1, lights=False)
    face = m.wall((-1.3, -20.05), (7.3, -20.05))
    for i in range(12):
        if m.detail or i % 3 == 1:
            face.box(.4+i*.71, 3.2+(i % 3)*.07, .1, .07, .13, lit("ffd48b"), .08)
    # Small pale entrance canopy at the west end.
    slab(m, [(-12.3, -21.9), (-6.3, -21.9), (-6.3, -15.3), (-12.3, -15.3)],
         [3.6, 3.6, 4.6, 4.6], .2, PALE, STEEL)
    for x in (-12, -6.6):
        post(m, x, -21.6, -1.4, 3.45, .12)
    entry = m.wall((-11.8, -15.3), (-6.6, -15.3))
    opening(entry, 1.4, -.55, 1.8, 2.9, ROOM, bars=1)
    opening(entry, 3.8, -.05, 1.7, 2.3, DARK, bars=1)
    opening(entry, 2.6, 5.1, 3.2, 1.7, DARK, bars=3)

    # Corner entrance turned forty-five degrees, below a timber-lined gable.
    a = -.74
    def at(u, v):
        return 12+u*cos(a)-v*sin(a), -16.9+u*sin(a)+v*cos(a)
    m.box(*at(-.6, 0), -1.2, 6.2, 5.6, 2.2, BROWN, a, top=DECK)
    m.box(*at(0, 0), UPPER-.35, 7.4, 5.6, .35, BROWN, a, top=DECK)
    eave, r = 7.6, 9
    for sgn in (-1, 1):
        ring = [at(-3.9, .04), at(4.15, .04), at(4.15, 3.15), at(-3.9, 3.15)]
        z = [r, r, eave, eave]
        if sgn < 0:
            ring = [at(-3.9, -3.15), at(4.15, -3.15), at(4.15, -.04), at(-3.9, -.04)]
            z = [eave, eave, r, r]
        slab(m, ring, z, .2, PALE, TIMBER)
    m.box(*at(.125, 0), r-.08, 8.05, .26, .13, metal("b9c1c5"), a)
    for u in (-3.3, 3.35):
        for v in (-2.6, 2.6):
            m.box(*at(u, v), -1.2, .85, .7, UPPER+.85, BROWN, a, top=False)
            m.box(*at(u, v), UPPER, .24, .24, 3, BROWN, a, top=False)
    rail(m, at(-3.4, -2.75), at(3.65, -2.75), UPPER)
    rail(m, at(3.65, -2.75), at(3.65, 2.75), UPPER, lights=False)
    rail(m, at(3.65, 2.75), at(-1.2, 2.75), UPPER)
    for u in (-2, .2, 2.4):
        m.column(*at(u, 0), 7.75, .22, .42, lit("fff0ca"), 8)
        m.light(*at(u, 0), 7.7, 4.5, "ffc67e")
    for i in range(5):
        h = 1-(i+1)*.21
        m.box(*at(2.72+i*.33, 0), -1.1, .34, 3.7, h+1.1, BROWN, a, top=TIMBER)
    if m.detail:
        for v in (-1.9, 1.9):
            m.beam((*at(2.5, v), 1.95), (*at(4.3, v), .95), .05, STEEL, 4)
            m.beam((*at(4.3, v), -.1), (*at(4.3, v), .95), .05, STEEL, 4)
        for x in (-4.4, -2.6, -.8, 1, 2.8, 4.6, 6.2):
            planter(m, x, -20.55, .62, .33, green="5d7746")
    corner = m.wall(at(3.85, -2.8), at(3.85, 2.8))
    sign(m, corner, 2.8, 2.35, 4.15)
    m.light(*at(4.8, 0), 4.3, 7, "ff6a48")
    for x, y in [(-3.8, -18.4), (1.2, -18.4), (5.8, -18.4), (11, -8), (11, -1), (11, 5)]:
        m.light(x, y, 3.1, 4.6, "ffb868")
    for x, y in [(1.8, 5.2), (11, 3), (0, 12), (10.8, -8)]:
        m.light(x, y, 7.4, 5.5, "ffb868")
