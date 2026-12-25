"""250 Park Avenue, the former Postum Building of 1924.

Local east faces Park Avenue, south East 46th Street and west Vanderbilt Avenue.
Two brick wings frame a light court above a limestone podium.
"""
from art import ashlar, brick, glass, masonry, metal, rectangle, warm, window

PLACE = dict(name="250 Park Avenue", at=[-73.975995, 40.7551721], angle=-29,
             group="building", order=85, detail=92, view=[4, 0, 41, 17.98, 49, -35],
             anchor=[-7.9, 0, 88], replace=[[0, 0, 7, 7]])

BRICK = brick("b99a74")
SPANDREL = brick("94714f")
PIER = "c0a27c"
LIME = ashlar("d2c9b8")
TRIM = "e0d8c7"
LOGGIA = "bda585"
RELIEF = "aaa08e"
CORNICE = "5d6058"
BLACK = "2c2f31"
BRONZE = metal("b08a4c")
SASH = "cfcbbf"
PANE = glass("4a5a62")
FAR = glass("5a5a55")
LAMP = window("5c6a6c")
SHOP = glass("50656a")
SHOPLIT = warm("77796c")
ROOF = "a49c8c"
STEEL = metal("a9b0ae")
FAN = "4c5557"

BASE = rectangle(0, 0, 38.1, 61.2)
WINGS = [(-18.8, -30.35), (18.8, -30.35), (18.8, -10.55), (11.1, -10.55),
         (11.1, 9.95), (18.8, 9.95), (18.8, 30.35), (-18.8, 30.35)]
UPPER = [(-18.8, -24.3), (11.1, -24.3), (11.1, 23.65), (-18.8, 23.65)]
PODIUM, SETBACK, MAIN = 13.9, 61.6, 76.0


def occupied(i, j, seed):
    key = (i*7919 + j*104729 + seed*1299709 + i*j*613) & 0xffffffff
    key = (key ^ key >> 9)*2654435761 & 0xffffffff
    return (key >> 16) % 100 < 19


def cornice(m, w, z, out=.75, height=.7):
    """A dark projecting eave over a row of pale modillions."""
    c = w.length/2
    w.box(c, z-height, w.length+out*2, out, height, CORNICE, out/2)
    w.panel(c, z-height-.62, w.length, .62, TRIM, .1)
    if m.detail:
        n = round(w.length/1.13)
        for i in range(n):
            w.panel((i+.5)*w.length/n, z-height-.5, .42, .5, CORNICE, .17)


def parapet(m, a, b, z, height=.95):
    w = m.wall(a, b)
    w.box(w.length/2, z, w.length, .36, height, BRICK, -.18, TRIM)


def offices(m, w, lo, hi, floors, n, groups, loggia, seed):
    """Punched sash windows. Grouped columns share a darker recessed field."""
    step = (hi-lo)/floors
    pitch = (w.length-.7)/n
    at = lambda i: .35+(i+.5)*pitch
    a, b = loggia
    for first, last in groups:
        s, width = (at(first)+at(last))/2, (last-first+1)*pitch-.55
        w.panel(s, lo+.15, width, (b*step if loggia else hi-lo)-.15, SPANDREL, .045)
        for z in (lo+a*step-.2, lo+b*step-.05):
            w.box(s, z, width+.5, .42, .42, LOGGIA, .2)
        if not m.detail:
            continue
        for i in range(first, last):
            s = at(i)+pitch/2
            w.panel(s, lo+.15, .92, a*step-.35, PIER, .09)
            w.box(s, lo+a*step+.22, .56, .4, (b-a)*step-.27, LOGGIA, .2)
        for s in (at(first)-pitch/2+.27, at(last)+pitch/2-.27):
            w.panel(s, lo+.15, .3, b*step-.3, PIER, .11)
    grouped = {i for f, l in groups for i in range(f, l+1)}
    for i in range(n):
        s = at(i)
        if not m.detail:
            w.panel(s, lo+.75, 1.5, hi-lo-1.6, FAR, .1)
        for j in range(floors):
            light = occupied(i, j, seed)
            z = lo+j*step+.85
            if m.detail or light:
                w.panel(s, z, 1.62, 2.12, LAMP if light else PANE, .13)
            if m.detail:
                w.panel(s, z+1.02, 1.62, .11, SASH, .16)
                if i not in grouped:
                    w.panel(s, z-.19, 1.95, .19, TRIM, .16)


def shops(m, w, n, seed, entrance=None):
    pitch = w.length/n
    for i in range(n):
        s, width = (i+.5)*pitch, pitch*.64
        entry = i == entrance
        light = entry or (i*5+seed) % 4 == 0
        if entry:
            w.panel(s, .1, width+.7, 9, BRONZE, .09)
        w.panel(s, .2, width, 4, SHOPLIT if light else SHOP, .13)
        w.panel(s, 5.4, width, 3.35, SHOPLIT if (i*3+seed) % 5 == 1 else SHOP, .13)
        w.panel(s, 4.2, width, 1.2, BRONZE if entry else BLACK, .15)
        if m.detail:
            for k in range(5 if entry else 4):
                x = s+(k/(4 if entry else 3)-.5)*(width-.12)
                w.panel(x, .2, .12, 8.55, BRONZE if entry else BLACK, .19)
            w.panel(s, .1, width, .42, BLACK, .2)
            w.panel(s, 3.05, width, .1, STEEL, .2)
            # Sconces between the shopfronts.
            if i:
                w.box(i*pitch, 4.1, .5, .32, 1.25, warm("eadfc4"), .2)
    c = w.length/2
    w.box(c, 9.35, w.length+.5, .25, .34, TRIM, .12)
    # Two attic windows over each shopfront, with carved squares between them.
    count = 2*n
    gap = w.length/count
    for i in range(count):
        s = (i+.5)*gap
        w.panel(s, 10.05, 1.75, 2.1, LAMP if occupied(i, 2, seed) else PANE, .1)
        if m.detail:
            w.panel(s, 11.05, 1.75, .1, SASH, .14)
            if i:
                x = i*gap
                w.panel(x, 10.2, 1.4, 1.8, RELIEF, .1)
                m.quad(w.pt(x, 10.4, .15), w.pt(x+.5, 11.1, .15),
                       w.pt(x, 11.8, .15), w.pt(x-.5, 11.1, .15), TRIM)


def fan(m, x, y, z, r):
    m.column(x, y, z, r, .3, FAN, 14 if m.detail else 8)
    if m.detail:
        m.column(x, y, z+.3, r*.26, .1, STEEL, 8)
        for dx, dy in ((r, 0), (0, r)):
            m.beam((x-dx, y-dy, z+.38), (x+dx, y+dy, z+.38), .07, STEEL, 4)


def roof(m):
    # Survey penthouse levels, moved into the footprint frame.
    m.prism([(-12.4, -20.7), (7.7, -20.7), (7.7, -10.55), (3.4, -10.55), (3.4, 10.95),
             (-12.2, 10.95), (-12.2, 9.55), (-12.9, 9.55), (-12.9, -18.95), (-12.4, -18.95)],
            MAIN, 82, BRICK, "c9c1ae")
    m.prism([(-16.8, 2.15), (-12.9, 2.15), (-12.9, 9.55), (-12.2, 9.55), (-12.2, 10.95),
             (5.3, 10.95), (5.3, 16.85), (-13.6, 16.85), (-13.6, 10.65), (-16.8, 10.65)],
            MAIN, 78.9, metal("8d9390"), "999a92")
    m.box(-7.4, 20.75, MAIN, 3.5, 3.4, 4.3, BRICK, top=ROOF, bottom=False)
    m.prism([(-12, -8.05), (-6.1, -8.05), (-6.1, -3.05), (-3.9, -3.05), (-3.9, 2.75),
             (-6.2, 2.75), (-6.2, 7.85), (-12, 7.85)], 82, 86.3, BRICK, "c4bcaa")
    # The city's cooling tower outlines set the two fan banks.
    m.box(.85, -7.15, MAIN, 6.5, 11.2, 7.5, STEEL, top="b9bebb", bottom=False)
    for y in (-10.75, -7.15, -3.55):
        fan(m, .85, y, 83.5, 1.55)
    m.box(-1.6, 5.25, 82, 4.4, 4.4, 2.1, STEEL, top="b9bebb", bottom=False)
    for x in (-2.7, -.5):
        fan(m, x, 5.25, 84.1, .95)
    for x, y in [(5.2, -22.5), (-.6, -22.7), (-15.2, -21.1), (-15.7, -15.6), (6.95, 5.55),
                 (-16.7, -5.35), (7.6, 11.25), (-14.9, 11.85), (-10.85, 18.9)]:
        z = 78.9 if (x, y) == (-14.9, 11.85) else MAIN
        m.box(x, y, z, 1.8, 2.2, 1.7, "8fa39a", bottom=False)
        if m.detail:
            fan(m, x, y, z+1.7, .68)
    if m.detail:
        for x in (-10, -6, -2, 2):
            m.box(x, 14, 78.9, 2.2, 3.6, .9, STEEL, bottom=False)
        m.beam((-12, 11.8, 79.5), (4.4, 11.8, 79.5), .32, STEEL, 6)
        m.box(-9, -5.5, 86.3, 1.7, 2.2, .5, STEEL, bottom=False)
        m.box(-3.5, -16, 82, 2.4, 2.4, 1, "8b8b82", bottom=False)


def build(m):
    m.prism(BASE, -3, PODIUM, LIME, "77766f")
    south, east, north, west = m.walls(BASE)
    for w, n, seed, entrance in ((south, 5, 1, None), (east, 9, 2, 4),
                                 (north, 5, 3, None), (west, 9, 4, None)):
        shops(m, w, n, seed, entrance)
        cornice(m, w, PODIUM+.35)
    # Cartouche over the Park Avenue doors.
    m.box(18.9, 0, PODIUM+.35, .7, 2.5, .6, RELIEF, bottom=False)
    m.ellipsoid(18.9, 0, PODIUM+2.1, .4, .95, 1.4, RELIEF, 10 if m.detail else 6, 6 if m.detail else 4)

    m.prism(WINGS, PODIUM, SETBACK, BRICK, ROOF)
    layout = [(10, [(1, 8)]), (6, [(1, 4)]), (2, []), (6, [(1, 4)]),
              (2, []), (6, [(1, 4)]), (10, [(1, 8)]), (18, [(1, 16)])]
    for k, (w, (n, groups)) in enumerate(zip(m.walls(WINGS), layout)):
        offices(m, w, PODIUM+.4, SETBACK-1.2, 13, n, groups, (10, 12), k+11)
        cornice(m, w, SETBACK+.1)

    m.prism(UPPER, SETBACK, MAIN, BRICK, ROOF)
    long = [(1, 3), (5, 8), (10, 12)]
    for k, (w, (n, groups)) in enumerate(zip(m.walls(UPPER),
                                              [(9, [(1, 7)]), (14, long), (9, [(1, 7)]), (14, long)])):
        offices(m, w, SETBACK+.1, MAIN-1.1, 4, n, groups, (1, 3), k+31)
        cornice(m, w, MAIN+.1)
    for a, b in zip(UPPER, UPPER[1:]+UPPER[:1]):
        parapet(m, a, b, MAIN)
    terrace = [(-18.8, -24.3)]+WINGS[:4]
    for ring in (terrace, WINGS[4:]+[(-18.8, 23.65)]):
        for a, b in zip(ring, ring[1:]):
            parapet(m, a, b, SETBACK)
    if m.detail:
        # Dining terraces at the two Park Avenue corners.
        for x, y in [(15.2, 20), (15.2, 24.5), (12.5, 27), (16.4, 27.4), (10, -27.4), (14.3, -27.4)]:
            m.box(x, y, SETBACK, 1.5, 1.5, .72, "7b4f36", bottom=False)
    roof(m)
