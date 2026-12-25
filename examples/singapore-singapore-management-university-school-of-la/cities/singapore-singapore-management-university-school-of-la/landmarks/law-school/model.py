"""SMU Yong Pung How School of Law, 55 Armenian Street.

Armenian Street is on the negative Y side. Positive X faces Stamford Road.
Three joined parts step back from the street: a cantilevered street block, a
taller cross bar and the atrium block. The glazed library dome sits behind.
"""
from math import cos, pi, sin

from art import glass, leaf, metal, pavers, turf, warm

PLACE = dict(
    name="Yong Pung How School of Law",
    at=[103.848988, 1.295095],
    angle=57.74,
    group="attraction",
    view=[-1, 0, 9, 18.2, 57, 128],
    detail=90,
    replace=[[(-24.6, -57.5), (23.2, -57.5), (23.2, -15.6), (27.5, -15.6), (27.5, -6.8),
              (24, -6.8), (24, 60), (4, 60), (-26, 56), (-27.5, 26.7), (-27.5, -6.8), (-24.6, -15.6)]],
    lot=dict(ground=[(-28.5, -62), (24.5, -62), (24.5, -16.6), (28.5, -16.6), (28.5, -5.8),
                     (25, -5.8), (25, 63), (-28.5, 63)], surface="plaza"),
)

DARK = metal("4b535b")
EDGE = metal("343b42")
SEAM = metal("3c444c")
PALE = "e3e4e1"
WHITE = "f1f1ed"
FIN = metal("d5dadc")
ROOF = metal("8d9ba6")
DECK = "8b8a88"
STONE = pavers("a8a7a3")
GLASS = glass("2f454e")
LIBRARY = glass("4d7484")
CROWN = glass("86a6b2")
LIT = warm("8b9288")
LAWN = turf("67893f")
HEDGE = leaf("4f7a38")


def slab(m, w, s, e, n, z, h, paint, top=None, bottom=True):
    m.box((w+e)/2, (s+n)/2, z, e-w, n-s, h, paint, top=top, bottom=bottom)


def glazing(m, a, b, z, h, bays, lit, out=.06):
    """One dark sheet, with separate rooms lit at both detail levels."""
    wall = m.wall(a, b)
    step = wall.length/bays
    wall.panel(wall.length/2, z, wall.length, h, GLASS, out)
    for i in lit:
        wall.panel((i+.5)*step, z+.18, step-.3, h-.36, LIT, out+.06)
    if m.detail:
        for i in range(bays+1):
            wall.box(min(max(i*step, .07), wall.length-.07), z, .1, .16, h, EDGE, out+.1)
    return wall


def parapet(m, w, s, e, n, z, h, paint, t=.4):
    slab(m, w, s, e, s+t, z, h, paint, bottom=False)
    slab(m, w, n-t, e, n, z, h, paint, bottom=False)
    slab(m, w, s+t, w+t, n-t, z, h, paint, bottom=False)
    slab(m, e-t, s+t, e, n-t, z, h, paint, bottom=False)


def street_block(m):
    # White plinth beside Stamford Road and glazed lobby behind the canopy.
    slab(m, -6, -49, 22.7, -15.6, 0, 7.6, PALE, top=False, bottom=False)
    glazing(m, (-6, -49), (22.7, -49), .3, 5.5, 9, (1, 2, 5))
    glazing(m, (-6, -15.6), (-6, -49), .3, 5.5, 9, (3, 6))
    # The recessed second floor reads as a dark slot under the big box.
    slab(m, -6, -51.5, 22.4, -15.6, 7.6, 2.9, EDGE, top=False)
    glazing(m, (-6, -51.5), (22.4, -51.5), 7.7, 2.7, 9, (0, 1, 3, 4, 7))
    glazing(m, (22.4, -51.5), (22.4, -15.6), 7.7, 2.7, 12, (2, 3, 8))
    glazing(m, (-6, -15.6), (-6, -51.5), 7.7, 2.7, 12, (4, 9))
    # Cantilevered metal box, open at the street like a picture frame.
    slab(m, -6.9, -54, 23.2, -15.6, 10.5, 6.7, DARK, top=False)
    slab(m, -6.9, -57.4, 23.2, -54, 10.5, .7, DARK)
    slab(m, -6.9, -57.4, 23.2, -54, 16.3, .9, DARK, top=False)
    for x in (-6.9, 22.5):
        slab(m, x, -57.4, x+.7, -54, 11.2, 5.1, DARK, top=False, bottom=False)
    glazing(m, (-6.2, -54), (22.5, -54), 11.2, 5.1, 9, (2, 6, 7))
    # Long ribbon windows on the Stamford Road side.
    for y, z, length, lit in ((-33, 14.5, 17, (1, 4)), (-37, 12, 15, (3,)), (-21, 12, 8, (1,))):
        glazing(m, (23.2, y-length/2), (23.2, y+length/2), z, .95, 6 if length > 10 else 3, lit, .05)
    glazing(m, (-6.9, -20), (-6.9, -46), 12.3, 1.8, 8, (2, 5), .05)
    # Roof lawn inside a clear edge, with a paved walk to the cross bar.
    m.cap([(-6.9, -57.4), (23.2, -57.4), (23.2, -15.6), (-6.9, -15.6)], 17.2, DECK)
    slab(m, -4.3, -54.7, 18.8, -20.5, 17.21, .16, LAWN, bottom=False)
    parapet(m, -6.9, -57.4, 23.2, -15.6, 17.2, .55, EDGE, .3)
    if m.detail:
        for z in (12.75, 15):
            for a, b in (((23.2, -57.4), (23.2, -15.6)), ((-6.9, -15.6), (-6.9, -57.4))):
                w = m.wall(a, b)
                w.panel(w.length/2, z if z > 14 else 11.6, w.length, .06, SEAM, .025)
        for y in range(-54, -17, 6):
            m.beam((22.95, y, 17.7), (22.95, y, 18.5), .035, FIN, 4)
        m.beam((22.95, -57.1, 18.5), (22.95, -15.7, 18.5), .04, FIN, 4)
        m.beam((-6.6, -57.1, 18.5), (22.95, -57.1, 18.5), .04, FIN, 4)
        for x, y in ((-1, -48), (5, -31), (13, -45)):
            m.box(x, y, 17.37, 2.6, 1, .5, WHITE)


def forecourt(m):
    m.box(-2, -36.5, .03, 52, 50, .08, STONE, bottom=False)
    # Thin canopy on slim columns, continuing over the open public linkway.
    slab(m, -24.6, -57, 22.7, -49.2, 6.1, .45, PALE)
    slab(m, -24.6, -49.2, -6.2, -40, 6.1, .45, PALE)
    for i in range(10):
        m.box(-23.8+i*5.05, -56.4, .1, .24, .24, 6, EDGE, top=False, bottom=False)
    for x in (-23.8, -15.5):
        m.box(x, -41, .1, .24, .24, 6, EDGE, top=False, bottom=False)
    # Low ramp and steps up to the linkway.
    for i in range(4):
        slab(m, -22, -46+i*1.1, -8, -16 if i == 3 else -44.9+i*1.1, .11, .22+i*.22, "bcbab4", bottom=False)
    for x in (-12, 0, 11):
        m.box(x, -59.6, .1, 7.5, 1.8, .45, "7f7d78", top=False, bottom=False)
        m.box(x, -59.6, .5, 7, 1.4, .3, HEDGE, bottom=False)
        m.tree(x, -59.6, .4, 13.5 if x else 12.5, "oak")
    m.light(6, -52.5, 2.6, 6, "ffce94")
    m.light(-15, -50, 2.6, 5, "ffce94")


def cross_bar(m):
    # Tallest part. It passes beyond the lower blocks toward Stamford Road.
    slab(m, -24.6, -15.6, 23.2, -6.8, 0, 13.5, PALE, top=False, bottom=False)
    slab(m, -24.6, -15.6, 27.5, -6.8, 13.5, 10.5, DARK, top=False)
    m.box(1.45, -11.2, 24, 52.1, 8.8, .5, WHITE)
    front = m.wall((-24.6, -15.6), (27.5, -15.6))
    rear = m.wall((27.5, -6.8), (-24.6, -6.8))
    # The left bays stay visible down to the linkway roof.
    front.panel(8.8, 1.2, 17.2, 4.7, GLASS, .05)
    front.panel(8.8, 7.2, 17.2, 10.2, GLASS, .05)
    for s, z in ((3.2, 8), (9.6, 11.3), (14.2, 14.3), (6.4, 2), (12.8, 2)):
        front.panel(s, z, 2.8, 2.4, LIT, .12)
    front.panel(22, 18.1, 41, 5.2, GLASS, .05)
    for s in (5, 14.6, 24.2, 27.4, 37):
        front.panel(s, 18.6, 2.8, 3.8, LIT, .12)
    # A pale open frame interrupts the fins above the roof lawn.
    front.box(33.5, 18, 8.6, .8, .6, WHITE, .3)
    front.box(33.5, 22.8, 8.6, .8, .8, WHITE, .3)
    for s in (29.5, 37.5):
        front.box(s, 18.6, .6, .8, 4.2, WHITE, .3, top=False)
    for i in range(52 if m.detail else 18):
        s = .6+i*(51/51 if m.detail else 3)
        if 28.8 < s < 38.2:
            continue
        low = 7 if s < 17.7 else 17.8
        front.box(s, low, .16 if m.detail else .26, .5, 24-low, FIN, .42, top=False)
    rear.panel(27, 19.4, 47, 3.4, GLASS, .05)
    for s in (8, 17, 20, 35, 44):
        rear.panel(s, 19.8, 2.7, 2.6, LIT, .11)
    end = m.wall((27.5, -15.6), (27.5, -6.8))
    end.panel(4.4, 18.4, 5.6, 4, GLASS, .05)
    end.panel(3, 18.8, 2.2, 3.2, LIT, .11)
    if m.detail:
        for i in range(24):
            rear.box(3.8+i*2, 19.2, .12, .3, 3.8, FIN, .25)
        for x, w in ((-13, 7), (2, 5), (17, 8)):
            m.box(x, -11.2, 24.5, w, 3.2, .5, ROOF, bottom=False)


def atrium_block(m):
    slab(m, -27.5, -6.8, 24, 26.7, 0, 9.2, PALE, top=False, bottom=False)
    slab(m, -27.5, -6.8, 24, 26.7, 9.2, 8.3, DARK, top=False, bottom=False)
    m.cap([(-27.5, -6.8), (24, -6.8), (24, 26.7), (-27.5, 26.7)], 17.5, DECK)
    east = ((24, -6.8), (24, 26.7))
    west = ((-27.5, 26.7), (-27.5, -6.8))
    glazing(m, *east, 6, 2, 11, (2, 7, 8), .05)
    glazing(m, *east, 11.5, 1.5, 11, (1, 5), .05)
    for z, lit in ((2, (3, 4, 9)), (6, (1, 7)), (10.4, (2, 5, 6)), (14, (8,))):
        glazing(m, *west, z, 2.2, 11, lit, .05)
    rear = m.wall((24, 26.7), (-27.5, 26.7))
    rear.panel(43, 1, 14, 15, GLASS, .05)
    for s, z in ((38, 2), (45, 6), (48, 10.4), (41, 13)):
        rear.panel(s, z, 2.8, 2.4, LIT, .11)
    # Roof order from Stamford Road: terrace, metal roof, louvres, plant well.
    slab(m, 22.6, -6.8, 24, 26.7, 17.5, 1.1, WHITE, bottom=False)
    slab(m, 16, -3.5, 20.8, 24, 17.51, .14, LAWN, bottom=False)
    slab(m, -5, -6.8, 11, 19.7, 17.5, 2.1, ROOF, bottom=False)
    slab(m, -13.6, -6.8, -5, 19.7, 17.5, 1.7, EDGE, bottom=False)
    slab(m, -19, 19.7, 11, 26.7, 17.5, 2.5, WHITE, bottom=False)
    parapet(m, -27.5, -6.8, -13.6, 19.7, 17.5, 1.8, DARK, .35)
    slab(m, -27.5, 19.7, -19, 26.7, 17.5, 1.8, DARK, bottom=False)
    for y in (-1.5, 6.4, 14.3):
        for x in (-23.3, -17.7):
            m.column(x, y, 17.5, 2, .9, EDGE, 14 if m.detail else 8, cap=metal("737d84"))
            if m.detail:
                for k in range(3):
                    a = k*pi/3+x
                    m.box(x, y, 18.45, 3.4, .28, .06, FIN, a, bottom=False)
    n = 24 if m.detail else 8
    for i in range(n):
        m.box(-9.3, -6.1+(i+.5)*25.2/n, 19.25, 8.2, .45 if m.detail else 1.4, .2, FIN, bottom=False)
    if m.detail:
        for i in range(1, 16):
            m.box(-5+i, 6.45, 19.6, .06, 26.4, .06, metal("7b8993"), bottom=False)
        for i in range(12):
            m.column(17.2+2.4*(i % 2), -1.5+i*2.1, 17.65, .62, .72, metal("536b7b"), 8)
        # Horizontal sunshades overlooking the library.
        for i in range(4):
            slab(m, -24, 26.75, 11, 27.35, 15.2+i*.75, .13, FIN)


def garden_wing(m):
    # Low wing between the library and Stamford Road, with a roof garden.
    ring = [(7.5, 26.7), (24, 26.7), (24, 48.6), (9.5, 48.6), (9.5, 41)]
    m.prism(ring, 0, 13.4, DARK, cap=DECK)
    glazing(m, (24, 27.2), (24, 48.2), 8.8, 2.6, 7, (1, 4), .05)
    glazing(m, (24, 48.6), (9.5, 48.6), 8.2, 4, 5, (1, 3), .05)
    glazing(m, (24, 48.6), (9.5, 48.6), .4, 5.9, 5, (2,), .05)
    parapet(m, 17.7, 27, 24, 48.4, 13.4, 1.5, SEAM, .3)
    slab(m, 16.2, 27.4, 17.5, 47.6, 13.4, 1, HEDGE, bottom=False)
    slab(m, 10, 41.5, 12.7, 47.8, 13.41, .14, LAWN, bottom=False)
    slab(m, 18.6, 38.5, 23, 47, 13.4, 1.1, metal("727b81"), bottom=False)
    slab(m, 18.6, 28.2, 23, 34.5, 13.4, 1.4, metal("8b9498"), bottom=False)
    for x, y in ((11.6, 43.6), (13.6, 36.5), (12.1, 31)):
        m.column(x, y, 15.6, 1.45, .55, "f0d7cb", 8, upper=.08)
        if m.detail:
            m.column(x, y, 13.4, .05, 2.3, FIN, 5, cap=False)
    if m.detail:
        for i in range(8):
            m.column(19.8+2*(i % 2), 39.8+i//2*2, 14.5, .75, .35, EDGE, 10)
    # Pointed entrance canopy facing Stamford Green.
    tip = [(23.4, 48.8), (22.8, 59.6), (21.2, 61), (19.2, 60.5), (6, 50.6), (9.4, 48.8)]
    m.prism(tip, 6.9, 7.4, ROOF, bottom=True)
    for x, y in ((21.2, 58.8), (22.3, 52.5), (14.4, 54.6), (9, 51)):
        m.column(x, y, .08, .16, 6.85, EDGE, 6, cap=False)
    for x, y in ((21, 58), (9, 50.6)):
        m.wire((16, 48.7, 12.6), (x, y, 7.4), .05, FIN)
    m.light(16, 52, 2.6, 4.5, "ffce94")


# A short ridge replaces the pole, so the ribs fan from a line, not a point.
CENTRE, RADII, RIDGE, MID = (-9, 42.8), (16.6, 14.4, 12), 6.2, 8.2


def shell(t, p, out=0):
    x = cos(t)*(RIDGE+(RADII[0]+out-RIDGE)*sin(p))
    y = sin(t)*(RADII[1]+out)*sin(p)
    turn = -.1
    return (CENTRE[0]+x*cos(turn)-y*sin(turn), CENTRE[1]+x*sin(turn)+y*cos(turn),
            MID+(RADII[2]+out)*cos(p))


def library(m):
    n, rows = (40, 10) if m.detail else (20, 6)
    low = 2.24
    lit = {(3, 5), (4, 5), (9, 6), (15, 5), (16, 6), (22, 5), (27, 6), (28, 6), (34, 5), (38, 6),
           (6, 7), (7, 7), (12, 7), (13, 5), (19, 7), (25, 7), (30, 7), (36, 7)}
    for i in range(n):
        a, b = 2*pi*i/n, 2*pi*(i+1)/n
        for j in range(rows):
            p, q = low*j/rows, low*(j+1)/rows
            corners = shell(a, q), shell(b, q), shell(b, p), shell(a, p)
            paint = CROWN if (j+.5)/rows < .4 else LIBRARY
            if j:
                m.quad(*corners, paint)
            else:
                m.tri(corners[0], corners[1], corners[2], paint)
                m.tri(corners[0], corners[2], corners[3], paint)
    # The same reading bays glow in both versions.
    for i, j in lit:
        a, b = 2*pi*(i+.12)/40, 2*pi*(i+.88)/40
        p, q = low*(j+.14)/10, low*(j+.86)/10
        m.quad(shell(a, q, .16), shell(b, q, .16), shell(b, p, .16), shell(a, p, .16), LIT)
    steps = 10 if m.detail else 5
    for i in range(n):
        t = 2*pi*i/n
        path = [shell(t, low*j/steps, .1) for j in range(steps+1)]
        m.rail(path, .1 if m.detail else .15, WHITE, 3)
    m.beam(shell(0, 0, .1), shell(pi, 0, .1), .15, WHITE, 4)
    if m.detail:
        for j in (4, 6, 8):
            ring = [shell(2*pi*i/40, low*j/10, .06) for i in range(40)]
            m.rail(ring, .055, FIN, 3, True)
    foot = [shell(2*pi*i/24, low)[:2] for i in range(24)]
    m.prism(foot, 0, .85, EDGE, cap=False)


def rear_court(m):
    m.box(-1.75, 44.7, .02, 51.5, 35.6, .07, STONE, bottom=False)
    # Shallow terraces recall the stepped descent from Stamford Green.
    for i in range(5):
        slab(m, -5, 57.6+i*.9, 5, 58.5+i*.9, .09, .15+i*.15, "c6c4be", bottom=False)
    for x, y, w, d in ((8.2, 59, 3.4, 3.4), (-26, 33, 2.8, 9), (-22, 60, 6, 3)):
        m.box(x, y, .09, w, d, .5, "7a7976", bottom=False)
        m.box(x, y, .59, w-.5, d-.5, .5, HEDGE, bottom=False)
    m.tree(-22, 60, .5, 11, "oak")
    m.tree(-26, 34, .5, 6, "oak")
    m.light(-9, 60, 2.6, 5, "ffd6a0")


def build(m):
    forecourt(m)
    street_block(m)
    cross_bar(m)
    atrium_block(m)
    garden_wing(m)
    library(m)
    rear_court(m)
