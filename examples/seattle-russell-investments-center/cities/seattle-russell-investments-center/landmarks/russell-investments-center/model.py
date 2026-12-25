"""JPMorganChase Center, formerly Russell Investments Center and WaMu Center.

Two offset glass slabs clasp a tile and louvre spine. A 16-storey wing with a
roof garden faces First Avenue. The attached museum block to the south is kept
as plain massing. Metres, +Y runs north-northwest along the
avenues, +X faces Second Avenue. Z=0 is the First Avenue sidewalk.
"""
from art import (ashlar, clear_glass, glass, leaf, metal, pavers, rectangle,
                 turf, warm)

PLACE = dict(
    name="JPMorganChase Center", at=[-122.33823217, 47.60771128], angle=31.63,
    group="attraction", view=[0, 0, 86, 16.95, 58, 28], detail=70,
    replace=[[(-35.3, -46), (-33.4, -52), (-28.4, -58), (-23.8, -62), (-18.2, -64),
              (-10, -65), (35.5, -65), (35.5, 34.8), (-35.3, 34.8)]],
    lot=dict(ground=[(-36.3, -46.3), (-34.4, -52.5), (-29.2, -58.8), (-24.3, -63),
                     (-18.5, -65), (-10, -66), (36.5, -66), (36.5, 35.8), (-36.3, 35.8)],
             surface="plaza"))

FLOOR = 11.45 / 3          # three storeys between the measured bands
BAND = 43.1                # underside of the cantilever and first strong band

GLASS = glass("546d83")
WING = glass("557487")
DEEP = glass("2e3f4c")
FRAME = metal("a9b7c0")
MULLION = metal("7f929f")
TILE = ashlar("d8c29c")
FIN = ashlar("d9ccb2")
STONE = ashlar("cfc6b5")
PLINTH = ashlar("a59a8b")
LOUVRE = metal("7d8487")
SHADE = metal("4a5357")
PALE = metal("c3c9ca")
PLANT = metal("90989a")
ROOF = ashlar("b3b5b0")
COPING = metal("b9c1c4")
RIM = clear_glass("a9d6cf")
LIT = (warm("76796f"), warm("6f7b80"), warm("7c776a"))


def ring(w, s, e, n):
    return [(w, s), (e, s), (e, n), (w, n)]


def shell(m, outline, z, deck, top, paint, roof=ROOF, t=.45):
    """Walls rising past a sunken roof deck, one owner for each face."""
    from shapely.geometry import Polygon
    inner = list(Polygon(outline).buffer(-t, join_style=2).exterior.coords)[:-1]
    if Polygon(inner).exterior.is_ccw is False:
        inner = inner[::-1]
    m.prism(outline, z, top, paint, cap=False)
    m.cap(inner, deck, roof)
    m.cap(outline, top, COPING, holes=[inner[::-1]])
    m.sides(inner[::-1], deck, inner[::-1], top, COPING)


def rooms(face, z0, z1, seed, bay=2.9, rate=9):
    """The same occupied rooms at both detail levels."""
    n = max(1, round(face.length/bay))
    step = face.length/n
    k = 0
    z = BAND + FLOOR*round((z0-BAND)/FLOOR)
    while z+FLOOR <= z1+.3:
        f = round((z-BAND)/FLOOR)
        for i in range(n):
            h = (f*7919 + i*104729 + seed*1299709 + f*i*613) % 101
            if z >= z0-.1 and (h < rate or (h < rate*3 and (f*5+seed) % 11 == 0)):
                face.panel((i+.5)*step, z+.75, step-.5, 2.35, LIT[h % 3], .05)
        z += FLOOR
        k += 1


def skin(m, face, z0, z1, seed, fins=False, bay=2.9):
    s = face.length/2
    rooms(face, z0, z1, seed, bay)
    n = max(1, round(face.length/bay))
    step = face.length/n
    f = round((z0-BAND)/FLOOR)
    while BAND+f*FLOOR < z1-.4:
        z = BAND+f*FLOOR
        if z > z0-.1:
            if f % 3 == 0 and not fins:
                face.panel(s, z, face.length, .72, FRAME, .16)
            elif m.detail:
                face.panel(s, z, face.length, .24, MULLION, .09)
        f += 1
    if fins:
        for i in range(n+1):
            t = min(max(i*step, .28), face.length-.28)
            if m.detail:
                face.box(t, z0, .5, .42, z1-z0, FIN, .12)
            else:
                face.panel(t, z0, .55, z1-z0, FIN, .3)
    elif m.detail:
        for i in range(1, 2*n):
            face.panel(i*step/2, z0, .1 if i % 2 else .16, z1-z0, MULLION, .12)


def block(m, box, z, deck, top, sides, seed, fins, paint=GLASS):
    """sides: which walls to dress. 0 south, 1 east, 2 north, 3 west."""
    outline = ring(*box)
    shell(m, outline, z, deck, top, paint)
    for j, face in enumerate(m.walls(outline)):
        if j in sides:
            # The garden wing hides the lower west face.
            skin(m, face, 71.5 if j == 3 else z, top, seed+j, fins)


def slot(m, box, z, top, side):
    """Recessed louvred joint between the two halves of a slab."""
    outline = ring(*box)
    m.prism(outline, z, top, DEEP, cap=ROOF)
    face = m.walls(outline)[side]
    f = round((z-BAND)/FLOOR)
    while BAND+f*FLOOR < top-1:
        if f % 3 == 0 or m.detail:
            face.panel(face.length/2, BAND+f*FLOOR, face.length,
                       .9 if f % 3 == 0 else .4, LOUVRE if f % 3 == 0 else SHADE, .08)
        f += 1


def tower(m):
    # West slab. Finned half to the north, banded half to the south.
    block(m, (.4, 8, 13.5, 35.1), 0, 169.4, 171.8, (2, 3), 3, True)
    slot(m, (1.7, 4.9, 13.5, 8), 60, 170, 3)
    block(m, (.4, -34.6, 13.5, 4.9), 0, 161.4, 162.3, (0, 3), 11, False)
    m.box(7.25, -10.05, 161.4, 12.3, 29.9, 8.7, DEEP, top=ROOF, bottom=False)
    m.cap(ring(.4, 4.9, 1.7, 8), 70.4, ROOF)
    # East slab. The arrangement turns through 180 degrees and the south end
    # hangs over the older museum next door.
    block(m, (20.5, 6.4, 31.3, 30.6), 0, 161.4, 162.3, (1, 2), 23, True)
    m.box(25.6, 14, 161.4, 10.2, 15, 8.7, DEEP, top=ROOF, bottom=False)
    slot(m, (20.5, 3, 30, 6.4), 30, 170, 1)
    m.prism(ring(20.5, -33.9, 31.3, 3), 0, BAND, DEEP, cap=False)
    outline = ring(20.5, -39.1, 31.3, 3)
    block(m, (20.5, -39.1, 31.3, 3), BAND, 169.4, 171.7, (0, 1), 31, False)
    m.cap(outline[::-1], BAND, SHADE)
    # Upper storeys behind both shoulders.
    for x, y, d, face in ((7.25, -10.05, 29.9, 3), (25.6, 14, 15, 1)):
        w = 12.3 if face == 3 else 10.2
        wall = m.walls(rectangle(x, y, w, d))[face]
        for z in (165.5, 169.4):
            wall.panel(d/2, z, d, .5, FRAME, .07)
        if m.detail:
            for i in range(1, round(d/2.9)):
                wall.panel(i*d/round(d/2.9), 162.3, .14, 7.2, MULLION, .05)


def spine(m):
    # Only the end walls and the screen above the slabs are visible.
    m.prism(ring(12, -32.5, 22.3, 28.6), 0, 176.2, SHADE, cap=ROOF)
    walls = m.walls(ring(12, -32.5, 22.3, 28.6))
    for j, tile, louvre in ((0, 6.35, 3), (2, 5.1, 7.7)):
        end = walls[j]
        end.panel(tile, 0, 3.7, 178.9, TILE, .12)
        if m.detail:
            f = -10
            while BAND+f*FLOOR < 168:
                z = BAND+f*FLOOR
                end.panel(louvre, z, 2, 1.5, LOUVRE, .1)
                end.panel(louvre, z+1.9, 2, .35, LOUVRE, .1)
                f += 1
    # Louvred penthouse with a pale glass rim. The deck sits inside it.
    for x, y, w, d in ((17.15, -32.3, 10.3, .4), (17.15, 28.4, 10.3, .4),
                       (12.2, -1.95, .4, 60.3), (22.1, -1.95, .4, 60.3)):
        m.box(x, y, 176.2, w, d, 2.9, LOUVRE, bottom=False)
        m.box(x, y, 179.1, w, d, 1.9, RIM, bottom=False)
    for j, wall in enumerate(walls):
        if j in (1, 3):
            wall.panel(wall.length/2, 170.2, wall.length, 8.9, LOUVRE, .04)
            for i in range(13):
                t = .3+(wall.length-.6)*i/12
                if m.detail:
                    wall.box(t, 170.2, .3, .3, 10.8, PALE, .16)
                elif i % 2 == 0:
                    wall.panel(t, 170.2, .4, 10.8, PALE, .2)
            if m.detail:
                for i in range(9):
                    wall.panel(wall.length/2, 170.9+i*.92, wall.length, .16, PALE, .08)
    for y, d, h in ((-25, 9, 1.5), (-12, 11, 2.4), (3, 8, 1.7), (16, 12, 2.2)):
        m.box(17, y, 176.2, 5.6, d, h, PLANT, bottom=False)


def rooftop(m):
    # Cooling plant in the well between the spine and the Second Avenue edge.
    for i in range(7):
        y = -29+i*5.1
        m.box(26, y, 169.4, 4.6, 3.7, 1.9, PLANT, bottom=False)
        if m.detail:
            for dx in (-1.1, 1.1):
                m.column(26+dx, y, 171.3, .85, .3, SHADE, 10)
    m.box(7.4, 17, 169.4, 3.2, 14, 1.5, PLANT, bottom=False)
    m.box(7.5, -9, 170.1, 2.2, 22, .7, COPING, bottom=False)
    if m.detail:
        for x, y in ((3, 30), (28.5, -35)):
            m.wire((x, y, 169.4), (x, y, 173.4), .07, PALE)


WEST = [(-35.3, -31.6), (-24, -31.6), (-24, -34), (-2.2, -34), (-2.2, -31.6),
        (.4, -31.6), (.4, 30.8), (-11.5, 30.8), (-11.5, 35.1), (-30.8, 35.1),
        (-30.8, 10.2), (-35.3, 10.2)]


def wing(m):
    shell(m, WEST, 0, 70.4, 71.5, WING, roof=pavers("c9c5b8"), t=.6)
    m.box(-33.05, 22.6, 0, 4.5, 24.8, 9.5, WING, top=ROOF, bottom=False)
    m.box(.5, 32.8, 0, 24, 4, 10.5, WING, top=ROOF, bottom=False)
    storey = 70.4/16
    for j, face in enumerate(m.walls(WEST)):
        if j in (4, 5) or face.length < 2.7:
            continue
        s, n = face.length/2, max(1, round(face.length/2.6))
        step = face.length/n
        for f in range(16):
            z = f*storey
            if f and (m.detail or f in (4, 10)):
                face.panel(s, z, face.length, .75 if f in (4, 10) else .26,
                           FRAME if f in (4, 10) else MULLION, .09)
            for i in range(n):
                h = (f*7907+i*15485863+j*32452843+f*i*331) % 97
                if f > 0 and h < 8:
                    face.panel((i+.5)*step, z+.8, step-.55, 2.7, LIT[h % 3], .05)
        # Folded steel fins shift from one group of floors to the next.
        for g, (lo, hi) in enumerate(((0, 4), (4, 7), (7, 10), (10, 16))):
            for i in range(n):
                keep = (i*5+g*3+j) % (3 if g < 3 else 4)
                if keep == 0 or (m.detail and g < 3 and keep == 1):
                    t = (i+.12 if g % 2 else i+.5)*step
                    top = hi*storey+(.9 if hi == 16 else 0)
                    if m.detail:
                        face.box(t, lo*storey, .42, .5, top-lo*storey, PALE, .2)
                    else:
                        face.panel(t, lo*storey, .5, top-lo*storey, PALE, .4)
    for x, y, r in ((-35.3, -10.7, 7), (-30.8, 24, 5)):
        m.light(x-1, y, 4, r+5, "ffd9a0")


def garden(m):
    z = 70.55
    beds = [
        ([(-28, 13), (-16, 13), (-12.5, 17), (-14, 27), (-20, 32), (-28, 32)], "76834f"),
        ([(-32.5, -28), (-9, -28), (-5, -23), (-6, -8), (-12, 3), (-20, 7.5), (-32.5, 7.5)], "6b7c49"),
    ]
    for outline, tint in beds:
        m.prism(outline, 70.4, z+.15, turf(tint))
    drifts = [
        ([(-31, -26), (-15, -26.5), (-11, -22), (-20, -19), (-31, -20)], "b1a064"),
        ([(-31, -8), (-24, -11), (-18, -3), (-22, 3), (-31, 2)], "8f9a58"),
        ([(-14, -18), (-8, -20), (-8, -9), (-13, -4)], "a18a59"),
        ([(-27, 14), (-18, 14), (-16, 18), (-24, 21)], "a4955c"),
        ([(-26, 25), (-17, 23), (-16, 27), (-20, 31), (-26, 30)], "8b9756"),
    ]
    for outline, tint in drifts:
        m.cap(outline, z+.32, turf(tint))
    if m.detail:
        path = [(-32.4, -14.6), (-24, -15.6), (-16, -12), (-13, -4), (-16.5, 6.8)]
        for a, b in zip(path, path[1:]):
            dx, dy = b[0]-a[0], b[1]-a[1]
            k = .75/(dx*dx+dy*dy)**.5
            m.quad((a[0]+dy*k, a[1]-dx*k, z+.45), (b[0]+dy*k, b[1]-dx*k, z+.45),
                   (b[0]-dy*k, b[1]+dx*k, z+.45), (a[0]-dy*k, a[1]+dx*k, z+.45), pavers("d6d0c0"))
    for x, y, h in ((-22, -4, 4.2), (-22, 8.6, 3), (-22, 16, 4.4),
                    (-18, -10, 3.8), (-14, -14, 3.4), (-14, -5, 4)):
        m.tree(x, y, z, h)


def podium(m):
    m.box(33.4, -6.25, 0, 4.2, 55.5, 35.5, GLASS, top=ROOF, bottom=False)
    m.box(24, 28.2, 0, 23, 13.2, 18, GLASS, top=ROOF, bottom=False)
    front = m.wall((35.5, -34), (35.5, 21.5))
    front.box(3.1, 0, 6.2, .5, 35.5, TILE, .1)
    front.panel(30.8, 33.6, 49.4, 1.9, FRAME, .1)
    for i in range(7):
        t = 8.6+i*7.4
        for dt in (-.75, .75):
            if m.detail:
                front.box(t+dt, 0, .7, .9, 32.8, FIN, .3)
            else:
                front.panel(t+dt, 0, .8, 32.8, FIN, .5)
        if i < 6:
            bay = t+3.7
            for f in range(1, 8):
                z = f*4.4
                if m.detail:
                    front.panel(bay, z, 5, .28, MULLION, .09)
                if (f*5+i*7+f*i) % 11 < 2:
                    front.panel(bay+(-1.2 if f % 2 else 1.2), z+.7, 2.2, 3.1, LIT[i % 3], .05)
            front.box(bay, 5, 5.2, 2.3, .16, RIM, 1.4)
            front.panel(bay, .1, 4.8, 4.2, LIT[1] if i in (2, 3) else DEEP, .06)
    m.light(37.5, 1, 4, 11, "ffd9a0")
    corner = ring(12.5, 21.6, 35.5, 34.8)
    for j, face in enumerate(m.walls(corner)):
        if j in (1, 2):
            n = round(face.length/3.3)
            for i in range(n+1):
                t = min(max(i*face.length/n, .35), face.length-.35)
                face.panel(t, 0, .65, 18, FIN, .2)
            for z in (5, 11.4, 17.2):
                face.panel(face.length/2, z, face.length, .7, FRAME, .1)
            for i in range(n):
                if (i*3+j) % 4 == 0:
                    face.panel((i+.5)*face.length/n, 6.6, 2.2, 3.3, LIT[i % 3], .05)


MUSEUM = [(-35.3, -46), (-33.4, -52), (-28.4, -58), (-23.8, -62), (-18.2, -64),
          (-10, -65), (35.5, -65), (35.5, -34.2), (-35.3, -34.2)]


def museum(m):
    # Shares the block and its lower floors. Massing only, with no ornament,
    # lettering or sculpture.
    shell(m, MUSEUM, 0, 26, 26.7, STONE)
    m.box(12.1, -46, 26, 46, 22.8, 4.7, STONE, top=ROOF, bottom=False)
    m.box(-18, -42.4, 26, 14, 15.6, 1.7, STONE, top=ROOF, bottom=False)
    m.box(12, -50.5, 30.7, 14, 10.5, 1.8, PLANT, bottom=False)
    for j, face in enumerate(m.walls(MUSEUM)):
        if j == 7:
            continue
        s, n = face.length/2, max(1, round(face.length/3.6))
        face.panel(s, 0, face.length, 5.6, PLINTH, .08)
        face.panel(s, 21.6, face.length, .45, PLINTH, .08)
        step = face.length/n
        for i in range(n):
            if j in (5, 6):
                lit = i in (3, 4, 8)
                face.panel((i+.5)*step, .5, step-1.1, 4.2, LIT[i % 3] if lit else DEEP, .14)
            if m.detail:
                face.panel((i+.5)*step, 6.4, .3, 14.6, PLINTH, .06)


def build(m):
    tower(m)
    spine(m)
    rooftop(m)
    wing(m)
    garden(m)
    podium(m)
    museum(m)
