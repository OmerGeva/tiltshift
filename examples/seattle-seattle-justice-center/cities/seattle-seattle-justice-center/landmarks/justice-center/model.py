"""Seattle Justice Center. Stone police block, glass courts and a floating roof canopy.

Local frame: Fifth Avenue on -Y, James Street on +X, Cherry Street on -X.
Zero is the middle of the Fifth Avenue frontage (46.4 m NAVD88).
"""
from math import cos, sin, tau
from art import ashlar, glass, metal, pavers, turf, warm, washed, water

PLACE = dict(name="Seattle Justice Center", at=[-122.3292, 47.60415], angle=-57.89,
             group="attraction", view=[-2, 2, 25, 18.35, 60, 32], detail=60,
             replace=[[(-39.6, -13.3), (-16.2, -13.3), (-16.2, -5.1), (27.6, -5.1), (33.3, -2.6),
                       (33.3, 20.9), (28.5, 20.9), (28.5, 26.2), (-29.5, 26.2), (-29.5, 21), (-39.6, 21)]],
             lot=dict(ground=[-40.6, -14, 34.3, 26.5], surface="plaza"))

STONE = ashlar("dfcfba")
TRIM = ashlar("e9dccb")
SHADE = ashlar("a8998a")
PANE = glass("4f6b74")
SKIN = glass("7299a0")
SPANDREL = glass("9dbabb")
LOBBY = glass("33444c")
STEEL = metal("7f8a90")
DARK = metal("454d53")
SOFFIT = metal("5b6368")
ROOF = "c9c6be"
WHITE = metal("c3c7c6")
CANOPY = metal("a9b0b2")
ROOM = warm("75827f")

BASE = 10.2                      # underside of the glass box
FLOOR = 4.267                    # 14 feet
LEVELS = [BASE + i*FLOOR for i in range(12)]
COURTS = 49.7
POLICE = 59.15
FRONT = -5.1


def block(m, x0, y0, x1, y1, z, top, tint, cap=None, bottom=False):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, tint, top=cap, bottom=bottom)


def ribbon(m, wall, s0, s1, z, h, bays, seed, share=4):
    """Dark strip window with occasional occupied rooms, the same at both distances."""
    wall.panel((s0+s1)/2, z, s1-s0, h, PANE, .05)
    step = (s1-s0)/bays
    for i in range(bays):
        if (seed*seed*13 + i*i*7 + seed*i*11 + i*3) % 23 < share:
            wall.panel(s0+step*(i+.5), z+.12, step*.86, h-.24, ROOM, .09)
        if m.detail and i:
            wall.panel(s0+step*i, z, .11, h, DARK, .12)
    if m.detail:
        wall.panel((s0+s1)/2, z-.16, s1-s0+.1, .16, TRIM, .11)


def police(m):
    # The southeast ground corner is open, under the overhanging floors.
    m.prism([(-39.6, -13.3), (-23.6, -13.3), (-23.6, -6), (-16.2, -6), (-16.2, 21), (-39.6, 21)],
            0, 8.6, STONE, cap=False)
    outline = [(-39.6, -13.3), (-16.2, -13.3), (-16.2, 21), (-39.6, 21)]
    m.prism(outline, 8.6, 59.7, STONE, cap=False)
    m.quad((-23.6, -6, 8.6), (-16.2, -6, 8.6), (-16.2, -13.3, 8.6), (-23.6, -13.3, 8.6), SOFFIT)
    inner = [(-39.1, -12.8), (-16.7, -12.8), (-16.7, 20.5), (-39.1, 20.5)]
    well = [(-38.4, 7.5), (-28.5, 7.5), (-28.5, 20.1), (-38.4, 20.1)]
    m.cap(outline, 59.7, TRIM, [inner[::-1]])
    m.cap(inner, POLICE, ROOF, [well[::-1]])
    for ring, low, high in ((inner, POLICE, 59.7), (well, 56.2, POLICE)):
        m.sides(ring[::-1], low, ring[::-1], high, SHADE)
    m.cap(well, 56.2, DARK)
    # Cooling plant in the sunken roof well, and the raised hatch beside it.
    block(m, -37.6, 10.4, -29.4, 14.6, 56.2, 60.5, WHITE)
    block(m, -34.3, 15.6, -31.6, 18.4, 56.2, 60.75, STEEL)
    block(m, -39, -.1, -29.9, 4.4, POLICE, 60.15, WHITE)
    if m.detail:
        for i in range(3):
            m.column(-36.2+i*2.7, 12.5, 60.5, .95, .14, DARK, 12)
        for x, y in ((-24, -7), (-21, 3), (-24, 13)):
            block(m, x-.7, y-.7, x+.7, y+.7, POLICE, POLICE+.32, STEEL)

    west, south, _, north = m.walls(outline)
    for f, z in enumerate(LEVELS[:11]):
        sill = z+1.05
        tall = f == 9
        if f < 9:
            ribbon(m, west, 10.7, 23.25, sill, 2.25, 7, f+2)
            ribbon(m, south, .15, 6.1, sill, 2.25, 3, f+5)
        elif tall:
            ribbon(m, west, 10.7, 23.25, sill, 6.35, 7, 13)
            ribbon(m, south, .15, 6.1, sill, 6.35, 3, 4)
            if m.detail:
                west.panel(17, sill+3.1, 12.5, .22, DARK, .14)
        for j, s in enumerate((2.6, 7.1)):
            west.panel(s, sill, 1.75, 2.25, ROOM if (f*5+j*7) % 11 == 2 else PANE, .06)
            if m.detail:
                west.panel(s, sill-.16, 1.95, .16, TRIM, .11)
        for j in range(4):
            s = 4.4+j*8.5
            north.panel(s, sill, 4.7, 2.0, PANE, .06)
            if (f*f*7 + j*j*5 + f*j*3 + j) % 11 in (3, 8):
                north.panel(s+1.15, sill+.1, 2.1, 1.8, ROOM, .1)
            if m.detail:
                north.panel(s, sill, .11, 2.0, DARK, .12)
                north.panel(s, sill-.16, 4.9, .16, TRIM, .11)
        if f > 8:
            for j in range(3):
                south.panel(11+j*8, sill, 4.7, 2.0, PANE, .06)
    # Doors behind the open corner, and slim canopies along both sidewalks.
    m.wall((-23.6, -6), (-16.2, -6)).panel(3.7, .1, 6.8, 6.9, LOBBY, .06)
    m.wall((-23.6, -6), (-16.2, -6)).panel(3.7, .1, 2.4, 2.8, ROOM, .1)
    block(m, -40.6, -15.3, -22.6, -13.3, 5.1, 5.35, STEEL, bottom=True)
    if m.detail:
        for s in (3.4, 9.4):
            west.panel(s, .5, 4.2, 4.1, LOBBY, .06)
            west.panel(s, .5, .12, 4.1, DARK, .1)
    m.light(-20, -9.5, 5.6, 7, "ffd49a")


def courts(m):
    top = 50.6
    # Service floors behind, cut around the open shaft against the garage.
    block(m, -29.5, 21, -16.2, 26.2, 0, 49.15, STONE, WHITE)
    block(m, -11.6, 20.9, 28.5, 26.2, 0, 49.15, STONE, WHITE)
    m.prism([(-16.2, .6), (28.6, .6), (28.6, 3.6), (33.3, 3.6), (33.3, 20.9), (-16.2, 20.9)],
            0, BASE, STONE, cap=False)
    main = [(-12.2, FRONT), (27.6, FRONT), (27.6, -2.6), (33.1, -2.6), (33.1, 3.6), (33.3, 3.6),
            (33.3, 20.9), (-16.2, 20.9), (-16.2, -2.4), (-12.2, -2.4)]
    paints = [SKIN, SKIN, SKIN, SKIN, STONE, STONE, STONE, STONE, SKIN, SKIN]
    heights = [top, top, 51, 51, 51, 51, 51, 51, COURTS+.5, COURTS+.5]
    for a, b, tint, h in zip(main, main[1:]+main[:1], paints, heights):
        m.quad((*a, BASE), (*b, BASE), (*b, h), (*a, h), tint)
        if h > COURTS:
            m.quad((*b, COURTS), (*a, COURTS), (*a, h), (*b, h), SHADE if tint is STONE else SKIN)
    m.cap(main, COURTS, ROOF)
    m.cap(main[::-1], BASE, SOFFIT)
    block(m, -12.4, -7, 27.8, FRONT, 9.7, 10.25, STEEL, bottom=True)
    block(m, 27.8, -2.85, 33.35, -2.6, 9.7, 10.25, STEEL, bottom=True)

    face = m.wall((-12.2, FRONT), (27.6, FRONT))
    bays = 24
    step = face.length/bays
    for f, z in enumerate(LEVELS[:9]):
        # The outer skin has a pale interstitial strip and a dark rail at each floor.
        face.panel(face.length/2, z+3.45, face.length, .72, SPANDREL, .05)
        face.panel(face.length/2, z+4.12, face.length, .17, DARK, .1)
        for i in range(bays):
            if (f*11 + i*7 + f*i*3) % 23 < 4:
                face.panel(step*(i+.5), z+.35, step*.83, 2.75, ROOM, .06)
        if m.detail:
            face.panel(face.length/2, z+2.45, face.length, .1, STEEL, .09)
            face.panel(face.length/2, z+.1, face.length, .1, STEEL, .09)
    if m.detail:
        for i in range(bays+1):
            major = i % 4 == 0
            s = min(max(i*step, .08), face.length-.08)
            face.panel(s, BASE, .15 if major else .075, top-BASE, DARK if major else STEEL, .13)
        face.panel(face.length/2, top-.14, face.length, .14, STEEL, .14)

    # Corner bay toward James Street, and the recessed link beside the police block.
    for n, (a, b, count) in enumerate((((27.6, -2.6), (33.1, -2.6), 4), ((33.1, -2.6), (33.1, 3.6), 5),
                                       ((-16.2, -2.4), (-12.2, -2.4), 3))):
        w = m.wall(a, b)
        high = 51 if n < 2 else COURTS+.5
        for f, z in enumerate(LEVELS[:9]):
            w.panel(w.length/2, z+3.6, w.length, .5, SPANDREL, .05)
            for i in range(count):
                if (f*5 + i*4 + n*3) % 13 == 2:
                    w.panel(w.length*(i+.5)/count, z+.4, w.length/count*.8, 2.7, ROOM, .06)
            if m.detail:
                w.panel(w.length/2, z+4.12, w.length, .13, DARK, .1)
                w.panel(w.length/2, z+2.0, w.length, .09, STEEL, .09)
        if m.detail:
            for i in range(count+1):
                w.panel(min(max(w.length*i/count, .07), w.length-.07), BASE, .13, high-BASE, DARK, .12)

    side = m.wall((33.3, 3.6), (33.3, 20.9))
    for f, z in enumerate(LEVELS[:9]):
        ribbon(m, side, 2.6, 15.3, z+1.15, 1.75, 8, f+1)
    side.panel(11.1, 3.9, 9.4, 5.4, LOBBY, .06)
    if m.detail:
        for i in range(1, 6):
            side.panel(6.4+i*1.567, 3.9, .12, 5.4, DARK, .1)


def lobby(m):
    front = m.wall((-16.2, .6), (28.6, .6))
    front.panel(front.length/2, .1, front.length-.2, BASE-.2, LOBBY, .05)
    end = m.wall((28.6, .6), (28.6, 3.6))
    end.panel(1.5, .1, 2.8, BASE-.2, LOBBY, .05)
    for i in (2, 5, 6, 10, 13, 17, 18, 21):
        front.panel(1.0+i*1.95, .5, 1.6, 3.2, ROOM, .1)
    if m.detail:
        for i in range(24):
            front.panel(.1+i*1.94, .1, .1, BASE-.2, STEEL, .12)
        for z in (3.9, 7.1):
            front.panel(front.length/2, z, front.length, .13, STEEL, .13)
    for i in range(8):
        m.column(-9.6+i*5.1, -2.7, .1, .48, BASE-.1, STEEL, 12 if m.detail else 6, cap=False)
    m.column(31.9, -1.4, .1, .48, BASE-.1, STEEL, 12 if m.detail else 6, cap=False)
    # Flat entrance canopy. Its edge stays blank.
    block(m, 6.4, -9.7, 15, .6, 2.95, 3.25, STEEL, bottom=True)
    for x in (-6, 4, 14, 24):
        m.light(x, -2.6, 6.5, 7.5, "ffd6a0")


def roofscape(m):
    # Planted roof with a service path around it.
    m.cap([(-15.4, 4), (17.6, 4), (17.6, 20), (-15.4, 20)], COURTS+.08, turf("8d8a58"))
    m.cap([(22, 4), (32.4, 4), (32.4, 20), (22, 20)], COURTS+.08, turf("7d8351"))
    if m.detail:
        for x, y, rx, ry, c in ((-10, 9, 3.4, 2.8, "66793f"), (-6, 16, 3.8, 2.4, "a18a5c"),
                                (11, 7.5, 3.2, 2, "66793f"), (12, 16, 4, 2.6, "a18a5c"),
                                (27, 14, 3, 4, "a18a5c")):
            m.cap([(x+rx*cos(i*tau/9), y+ry*sin(i*tau/9)) for i in range(9)], COURTS+.16, turf(c))
    n = 28 if m.detail else 14
    drum = [(2.5+3.95*cos(i*tau/n), 14.15+6.15*sin(i*tau/n)) for i in range(n)]
    m.prism(drum, COURTS, 53.65, "cfcdc6")
    block(m, 18.4, 2.8, 21.1, 11.7, COURTS, 52.75, WHITE)
    block(m, 18.4, 13, 21.1, 15.6, COURTS, 52.75, WHITE)

    # Glazed terrace room under the canopy.
    block(m, -11, .4, 26.6, 1.6, COURTS, 52.75, PANE)
    room = m.wall((-11, .4), (26.6, .4))
    for i in (1, 4, 5, 9, 12):
        room.panel(1.45+i*2.68, COURTS+.35, 2.2, 2.1, ROOM, .06)

    # The canopy rises slightly toward Fifth Avenue.
    lo, hi = 52.55, 52.82
    a, b, c, d = (-12.2, -8.6), (27.6, -8.6), (27.6, 1.95), (-12.2, 1.95)
    m.quad((*a, 53.2), (*b, 53.2), (*c, 52.9), (*d, 52.9), CANOPY)
    m.quad((*d, lo), (*c, lo), (*b, hi), (*a, hi), SOFFIT)
    for p, q, u, v in ((a, b, hi, hi), (b, c, hi, lo), (c, d, lo, lo), (d, a, lo, hi)):
        t = {a: 53.2, b: 53.2, c: 52.9, d: 52.9}
        m.quad((*p, u), (*q, v), (*q, t[q]), (*p, t[p]), STEEL)
    # A slim blade hangs just ahead of the leading edge.
    block(m, -12.2, -9.2, 27.6, -8.9, 52.95, 53.2, CANOPY, bottom=True)
    for i in range(9):
        x = -11.4+i*4.775
        if m.detail:
            m.beam((x, -8.6, 53.05), (x, -8.95, 53.05), .06, STEEL, 4)
            m.beam((x, -4.4, COURTS), (x, -4.4, 52.75), .13, STEEL, 6)
            m.beam((x, -4.4, 51.2), (x, -8.4, 52.8), .09, STEEL, 5)


def plaza(m):
    block(m, -16, -13.1, 33.1, .5, 0, .1, pavers("6d7377"))
    # Colored glass panel and the source pool at the north end of the court.
    block(m, -16.1, -3.6, -12.3, -3.35, .1, 9.2, washed("c2b23a"))
    if m.detail:
        panel = m.wall((-16.1, -3.6), (-12.3, -3.6))
        for i in range(1, 6):
            panel.panel(1.9, .1+i*1.52, 3.8, .09, WHITE, .05)
    block(m, -15.6, -11.3, -5.4, -5.2, .1, .22, water("4d7078"))
    # Pale retaining walls, dark benches and hedges, with the entrance steps between.
    for x0, x1 in ((-15.8, 3.4), (16.6, 33)):
        block(m, x0, -13.1, x1, -12.55, .1, .95, TRIM)
        block(m, x0+.5, -12.4, x1-.4, -11.5, .1, 1.5, turf("40582f"))
    if m.detail:
        for i in range(3):
            block(m, 3.6, -13.05+i*.42, 16.4, -12.65+i*.42, .1, .14+i*.012, TRIM)
        for x in (20.5, 26.5):
            block(m, x-1.9, -9.4, x+1.9, -8.8, .1, .58, DARK)
    for x, y, h in ((-3.2, -9.6, 6.2), (1.8, -10.2, 5.7), (21, -10.6, 6.4), (29.6, -9.4, 6.0)):
        m.tree(x, y, .1, h, "maple")
    # One bare flagstaff with a plain cloth.
    m.column(17.8, -11.8, .1, .09, 12.4, WHITE, 6, .055)
    m.quad((17.9, -11.8, 10.7), (19.7, -11.65, 10.55), (19.7, -11.65, 11.75), (17.9, -11.8, 11.9), "a9544e")
    m.quad((19.7, -11.65, 10.55), (17.9, -11.8, 10.7), (17.9, -11.8, 11.9), (19.7, -11.65, 11.75), "a9544e")


def build(m):
    police(m)
    courts(m)
    lobby(m)
    roofscape(m)
    plaza(m)
