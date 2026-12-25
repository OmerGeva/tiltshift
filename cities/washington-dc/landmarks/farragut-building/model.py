"""Farragut Building, a precast office block at 17th and I Streets NW."""
from art import ashlar, glass, lit, metal, rectangle, warm, window

PLACE = dict(
    name="Farragut Building",
    at=[-77.0398763, 38.9017328],
    angle=0,
    group="building",
    order=90,
    detail=68,
    # The survey joins this block to the Barr Building at 910. Cut away only
    # the 900 lot, in two convex pieces around the rear court.
    buildingCut=[
        [(-21.96, -29.7), (20.9, -29.7), (20.9, -5.8), (-21.79, -5.8)],
        [(-3.6, -5.9), (20.9, -5.9), (20.9, 7.08), (-3.6, 7.08)],
    ],
    view=[1, -11, 17, 18.15, 58, -42],
)

W, E, S, N = -21.9, 20.5, -29.34, 7.08   # surveyed lot-filling outline
CX, CY = -3.46, -5.91                    # inner corner of the rear court
BAY = (E-W)/14                           # the same module gives 12 bays on 17th
BASE, FLOOR = 4.9, 3.1
SHOULDER = BASE+9*FLOOR
CROWN = SHOULDER+6.6

panel = "d8d1c7"
upper = "e3ddd3"
rib = "f3eee4"
mauve = "b8afad"
granite = ashlar("bbb2a9")
russet = "80584d"
bronze = metal("54443f")
gravel = "c8b797"
coping = "eee9df"
pane = [glass("4d676d"), glass("5a747a"), glass("435b63")]
room = [warm("647b80"), window("6f878b"), warm("6d7c79")]


def light(seed, i, j):
    """The same scattered occupied rooms at both levels of detail."""
    n = (seed*131+i*73+j*97+i*j*29+j*j*13+i*i*7) % 101
    return room[n % 3] if n < 15 else pane[(i*2+j*5+seed) % 3]


def openings(m, w, count, z, rows, height, seed, ribs=True, crown=False):
    """Square windows centred in the cells of a raised precast grid."""
    step = w.length/count
    if crown:
        w.panel(w.length/2, z+(rows-1)*height, w.length, height, mauve, .05)
    for j in range(rows):
        for i in range(count):
            s, b = (i+.5)*step, z+j*height+.72
            if m.detail:
                w.box(s, b-.13, 1.78, .16, 1.92, rib, .06)
            w.panel(s, b, 1.52, 1.66, light(seed, i, j), .155 if m.detail else .1)
    if not ribs:
        return
    for i in range(count+1):
        s = min(w.length-.11, max(.11, i*step))
        if m.detail:
            w.box(s, z, .22, .34, rows*height, rib, .06)
        else:
            w.panel(s, z, .22, rows*height, rib, .12)
    for j in range(rows+1):
        if m.detail:
            w.box(w.length/2, z+j*height-.1, w.length, .3, .2, rib, .07)
        else:
            w.panel(w.length/2, z+j*height-.1, w.length, .2, rib, .13)


def shops(m, w, count, entrance=None):
    """Two window bays above each broad opening between granite piers."""
    step = w.length/count
    for i in range(count):
        s = (i+.5)*step
        w.panel(s, .1, step*.69, 3.75, russet, .06)
        if i == entrance:
            w.panel(s, .1, step*.52, 3.05, bronze, .1)
            w.panel(s, .25, 1.9, 2.55, warm("a99a7b"), .14)
            continue
        w.panel(s, .65, step*.51, 2.75, bronze, .1)
        for k in (-1, 1):
            shown = warm("77756a") if (i*3+count+k) % 4 == 0 else glass("40555d")
            w.panel(s+k*step*.126, .76, step*.228, 2.53, shown, .14)
        if m.detail:
            w.panel(s, 2.62, step*.5, .1, bronze, .17)
    if m.detail:
        for i in range(count+1):
            s = min(w.length-.45, max(.45, i*step))
            w.box(s, 0, .9 if i in (0, count) else step*.3, .24, .55, russet, .05)
    w.box(w.length/2, BASE-.62, w.length, .24, .3, rib, .06)


def rim(m, ring, z, height, width=.32):
    """Continuous low parapet with an exposed inner face."""
    for w in m.walls(ring):
        w.box(w.length/2, z, w.length, width, height, coping, -width/2+.03)


def table(m, x, y):
    m.box(x, y, SHOULDER+.72, .85, 1.5, .08, "a98b68")
    m.box(x, y, SHOULDER+.12, .2, .5, .6, "665b50")
    for a in (-.75, .75):
        m.box(x+a, y, SHOULDER+.12, .4, 1.1, .5, "e8e4d9")


def build(m):
    outline = [(W, S), (E, S), (E, N), (CX, N), (CX, CY), (W+.1, CY)]
    m.prism(outline, -2.2, BASE, granite, cap=False)
    m.prism(outline, BASE, SHOULDER, panel, gravel)
    south, east, party, court, rear, west = m.walls(outline)
    shops(m, south, 7)
    shops(m, east, 6, 3)
    openings(m, south, 14, BASE, 9, FLOOR, 1, crown=True)
    openings(m, east, 12, BASE, 9, FLOOR, 4, crown=True)
    openings(m, court, 4, BASE, 9, FLOOR, 7, ribs=False)
    openings(m, rear, 6, BASE, 9, FLOOR, 9, ribs=False)
    rim(m, outline, SHOULDER, .95)

    # Two storeys step back one bay from each street and two from the west.
    a, b, c = W+2*BAY, E-BAY, S+BAY
    d, e = CX+BAY, CY-BAY
    top = [(a, c), (b, c), (b, N), (d, N), (d, e), (a, e)]
    m.prism(top, SHOULDER, CROWN, upper, gravel)
    walls = m.walls(top)
    for k, count in ((0, 11), (1, 11), (3, 5), (4, 5), (5, 6)):
        openings(m, walls[k], count, SHOULDER+.2, 2, 3.1, 11+k, ribs=k < 2)
    rim(m, top, CROWN, .5)

    # Stepped lift and plant rooms around an open cooling enclosure.
    m.box(2.2, -15.4, CROWN, 13.6, 11.6, 4.1, upper, top=gravel, bottom=False)
    m.box(5.8, -4.6, CROWN, 6.4, 10, 3.3, upper, top=gravel, bottom=False)
    rim(m, rectangle(2.2, -15.4, 13.6, 11.6), CROWN+4.1, .28, .24)
    rim(m, rectangle(5.8, -4.6, 6.4, 10), CROWN+3.3, .28, .24)
    m.box(1.85, -2.6, CROWN, 1.4, 1.3, 4.4, upper, top="6d6b66", bottom=False)
    for x, y, w, h in ((-10.4, -12.7, .18, 6.2), (-7.5, -15.8, 5.8, .18)):
        m.box(x, y, CROWN, w, h, 2.5, metal("b9b9b4"), bottom=False)
    for y in (-14.2, -11.2):
        m.box(-7.35, y, CROWN+.3, 4.4, 2.3, 1.9, metal("8f9999"), top="b7bcba")
        if m.detail:
            for k in range(5):
                m.box(-9.1+k*.88, y, CROWN+2.2, .34, 2.1, .09, "69767a", bottom=False)
            m.beam((-9.3, y+1.3, CROWN+2.45), (-4.7, y+1.3, CROWN+2.45), .13, "eeeae0", 6)
    m.box(-9.6, -21.6, CROWN, 1.3, 1.3, .8, "e5e1d8", top="8d8e89", bottom=False)

    # Timber terrace over 17th Street, divided from the plain north roof.
    mid = S+8*BAY
    m.box(E-BAY/2-.12, (S+mid)/2, SHOULDER+.02, BAY-.6, mid-S-.8, .1,
          "8e7864", bottom=False)
    m.box(E-BAY/2-.12, mid, SHOULDER, BAY-.6, .24, .95, coping, bottom=False)
    if m.detail:
        for y in (-25, -19.6, -14.2):
            table(m, E-1.7, y)
        for k in range(8):
            y = S+1.4+k*2.85
            m.box(E-.68, y, SHOULDER+.12, .55, 1.3, .5, "75675b", bottom=False)
            m.ellipsoid(E-.68, y, SHOULDER+.98, .42, .8, .55, "668453", 7, 4)
        for x, y in ((-18.5, -10), (13.6, 1.2), (-13.5, -24)):
            m.box(x, y, (SHOULDER if x < a else CROWN), .75, .75, .45, "e5e1d8", bottom=False)

    # Metal entrance canopy with glazed slots. The street number is omitted.
    y = S+7*BAY
    m.box(E+1.75, y, 3.35, 3.5, 4.5, .55, metal("a5a5a3"))
    for k in (-1, 0, 1):
        m.box(E+1.95, y+k*1.35, 3.91, 2.5, .95, .03, glass("9aabae"), bottom=False)
        if m.detail:
            x = E+1.95
            m.quad((x-1.2, y+k*1.35+.1, 3.33), (x+1.2, y+k*1.35+.1, 3.33),
                   (x+1.2, y+k*1.35-.1, 3.33), (x-1.2, y+k*1.35-.1, 3.33), lit("ffe0ae"))
    m.light(E+2, y, 3.1, 5, "ffd49b")
