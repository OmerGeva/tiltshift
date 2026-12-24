"""Beacon House, 19 Myrtle Street, at the corner of Joy Street on Beacon Hill.

Built in 1899-1900 as the Beacon Chambers men's hotel. One building with a
corner block around a glazed atrium and a plainer wing to the west. Plan and
rooftop volumes follow Boston's survey, levels follow USGS lidar. Local z=0 is
the map's ground under the block. Myrtle Street is higher and the rear lower.
"""
from art import ashlar, brick, glass, metal, pavers, rectangle, warm

PLACE = dict(name="Beacon House", at=[-71.06536523, 42.35948719], angle=1.57,
             group="building", view=[3, -1, 12, 18.95, 57, -43], detail=62,
             # The first shape drops a survey block standing in the open yard.
             # The cut leaves 29-35 Myrtle Street, which share a survey record.
             replace=[[-14.86, 5.41, 1.2, 1.2]],
             buildingCut=[[(-22.31, -13.4), (24.4, -13.4), (24.4, 12.6), (-22.31, 12.6)]])

W, E, S, N = -11.26, 22.36, -12.08, 11.55       # Corner block
WING, WELL, WELL_S, WING_N = -22.25, -14.9, -4.33, 2.95
BASE, BELT, FLOOR, STOREY = -4, 9.2, 9.35, 2.82
ROOF, WING_ROOF, TOP, YARD = 26.42, 26.72, 27.03, 1.75

BRICK = brick("946050")
QUOIN = brick("7f5042")
NEW_BRICK = brick("ad7a60")
STONE = ashlar("dccdac")
TRIM = "e9dcbf"
JOINT = "b7a88b"
CROWN = metal("66706f")
CROWN_DARK = metal("4b5555")
SAGE = "86a48f"
GREEN = "234039"
IRON = metal("2b3238")
ROOFING = "bdbbb2"
PANE = (glass("40525a"), glass("4b5e64"), glass("394a53"))
LAMP = (warm("c4a77c"), warm("b89a72"))


def pane(floor, bay, side):
    """The same scattered occupied rooms at both levels of detail."""
    n = (floor*37+bay*61+side*89+floor*bay*13) % 101
    return LAMP[n % 2] if n < 21 else PANE[n % 3]


def opening(w, s, z, width, h, paint, out=.04, frame=SAGE, dressed=True, sill=True):
    m = w.model
    w.panel(s, z, width, h, frame, out)
    w.panel(s, z+.09, width-.2, h-.18, paint, out+.03)
    if not m.detail:
        return
    if width > 1.5:
        w.panel(s, z, .2, h, frame, out+.055)
    w.panel(s, z+h*.5, width-.1, .075, frame, out+.05)
    if dressed:
        w.panel(s, z+h, width+.42, .3, TRIM, out+.02)
        w.panel(s, z+h, .28, .41, TRIM, out+.05)
    if sill:
        w.box(s, z-.13, width+.28, .16, .13, TRIM, out+.03)


def hooded(w, s, z, width, h, out):
    """Stone frame and cornice around the main third-floor windows."""
    for x in (-1, 1):
        w.box(s+x*(width/2+.17), z-.3, .3, .16, h+.42, TRIM, out+.05)
    w.box(s, z+h+.06, width+.64, .18, .28, TRIM, out+.05)
    w.box(s, z+h+.34, width+1.0, .46, .16, TRIM, out+.16)


def belt(m, z, h, out, paint):
    """A course along both street fronts, returned once at the corner."""
    m.box((W+E+out)/2, S+(.3-out)/2, z, E-W+out, .3+out, h, paint)
    m.box(E+(out-.3)/2, (S+.3+N)/2, z, .3+out, N-S-.3, h, paint)


def street(w, side, columns, ends):
    """Six residential floors between two shallow corner pavilions."""
    m = w.model
    for k, end in enumerate((ends/2, w.length-ends/2)):
        # Only one front owns the corner of the building.
        a, b = end-ends/2, end+ends/2
        if side == 0 and k == 1:
            b += .16
        if side == 1 and k == 0:
            a += .16
        w.box((a+b)/2, BELT, b-a, .32, ROOF-1-BELT, BRICK)
        if m.detail:
            for edge in (a+.36, b-.36):
                for j in range(27):
                    w.panel(edge, BELT+.72+j*.56, .72, .4, QUOIN, .2)
    for floor in range(6):
        z = FLOOR+floor*STOREY+.72
        h = 1.72 if floor < 5 else 1.42
        for bay, (s, width) in enumerate(columns):
            out = .2 if bay in (0, len(columns)-1) else .04
            framed = floor == 0 and (out > .1 or abs(s-w.length/2) < 3)
            opening(w, s, z, width, h, pane(floor, bay, side), out,
                    dressed=not framed and floor < 5, sill=not framed)
            if framed and side == 0:
                hooded(w, s, z, width, h, out)
            elif framed and out > .1:
                hooded(w, s, z, width, h, out)
    if side == 1:
        hooded(w, w.length/2, FLOOR+.72, 4.35, 1.72, .04)


def shop(w, s, width, foot, lit=False):
    """Dark green shopfront. The fascia is left blank."""
    m = w.model
    w.panel(s, foot, width, 5.35-foot, GREEN, .18)
    n = max(2, round(width/1.55))
    step = (width-.24)/n
    for j in range(n):
        x = s-width/2+.12+step*(j+.5)
        door = j == n//2
        paint = LAMP[0] if lit and j == 0 else PANE[j % 3]
        w.panel(x, foot+(.2 if door else .62), step-.17, 4.42-foot-(.2 if door else .62), paint, .215)
        if m.detail:
            w.panel(x, 3.68, step-.1, .1, GREEN, .24)
    w.box(s, 4.56, width+.06, .26, .72, GREEN, .24)
    if m.detail:
        w.box(s, 5.28, width+.2, .42, .11, GREEN, .3)


def rusticated(w, s, width, foot):
    for j in range(13):
        z = 1.35+j*.58
        if z > foot:
            w.panel(s, z, width, .055, JOINT, .165)


def portico(m, w):
    """Four Ionic columns, a round arch, the canopy and a balustrade."""
    c = w.length/2
    foot, order, top = 3.05, 8.02, BELT
    w.box(c, BASE, 11.5, .34, order-BASE, STONE, .2)
    for s in (-5, -2.15, 2.15, 5):
        x, y = w.xy(c+s, .72)
        w.box(c+s, BASE, 1.12, .95, foot-BASE, STONE, .74)
        w.box(c+s, foot, 1.2, 1.03, .16, TRIM, .74)
        n = 12 if m.detail else 7
        m.column(x, y, foot+.16, .4, order-foot-.55, STONE, n, .34, cap=False)
        if m.detail:
            m.column(x, y, foot+.16, .49, .16, TRIM, n)
            for q in (-.36, .36):
                a, b = w.pt(c+s+q, order-.27, .36), w.pt(c+s+q, order-.27, 1.12)
                m.beam(a, b, .19, TRIM, 7)
        w.box(c+s, order-.39, .98, .84, .39, TRIM, .74)
    w.box(c, order, 11.5, 1.12, top-order-.28, STONE, .58)
    w.box(c, top-.28, 12, 1.46, .3, TRIM, .73)
    # Balcony rail over the entrance
    for s in (-5.45, -2.15, 2.15, 5.45):
        w.box(c+s, top, .62, .42, .92, STONE, 1.02)
    w.box(c, top+.02, 11, .3, .14, TRIM, 1.02)
    w.box(c, top+.74, 11, .34, .15, TRIM, 1.02)
    if m.detail:
        for i in range(34):
            s = -5.1+i*10.2/33
            if min(abs(abs(s)-2.15), abs(abs(s)-5.45)) > .34:
                w.box(c+s, top+.16, .13, .13, .58, TRIM, 1.02, top=False)
    # Second-floor arch and small side windows
    w.arch(c, 5.45, 3.2, 2.2, TRIM, .39, 14 if m.detail else 8)
    w.arch(c, 5.55, 2.7, 1.88, GREEN, .42, 14 if m.detail else 8)
    w.arch(c, 5.65, 2.46, 1.7, PANE[0], .45, 14 if m.detail else 8)
    if m.detail:
        for s in (-.62, .62):
            w.panel(c+s, 5.65, .12, 1.45, GREEN, .48)
        w.box(c, 7.3, .5, .38, .72, TRIM, .5)
    for s in (-3.57, 3.57):
        opening(w, c+s, 5.85, 1.02, 1.5, PANE[1], .4, GREEN)
        w.panel(c+s, 3.55, 1.5, .8, GREEN, .4)
        w.panel(c+s, 3.63, 1.32, .64, PANE[2], .43)
        if m.detail:
            w.box(c+s, 4.95, 1.75, .3, .22, TRIM, .45)
    # Entrance under a hung iron canopy
    w.panel(c, 1.2, 2.3, 3.0, TRIM, .39)
    w.panel(c, 1.2, 1.72, 2.72, "4d2d22", .42)
    w.panel(c, 1.75, .74, 1.45, PANE[0], .45)
    w.panel(c, 3.42, 1.55, .38, LAMP[0], .45)
    w.box(c, 4.55, 4, 2.15, .48, IRON, 1.42)
    if m.detail:
        w.box(c, 4.98, 4.12, 2.27, .1, IRON, 1.42)
        for j in range(8):
            w.panel(c-1.68+j*.48, 4.68, .17, .17, "d6bd76", 2.52)
        for s in (-1.75, 1.75):
            m.beam(w.pt(c+s, 5.05, 2.3), w.pt(c+s, 7.35, .42), .045, IRON, 4)
    m.light(*w.xy(c, 1.7), 4.35, 4.6, "ffc988")


def joy_door(m, w):
    """Arched stone surround at the middle of the Joy Street front."""
    c = w.length/2
    w.box(c, BASE, 3.7, .5, 5.35-BASE, STONE, .2)
    w.box(c, 5.35, 4.3, .85, .28, TRIM, .3)
    w.arch(c, .2, 2.3, 4.3, TRIM, .48, 12 if m.detail else 7)
    w.arch(c, .2, 1.8, 3.98, GREEN, .52, 12 if m.detail else 7)
    w.panel(c, .5, 1.3, 2.25, PANE[2], .55)
    if m.detail:
        w.box(c, 4.2, .5, .34, .95, TRIM, .56)
        for s in (-1.52, 1.52):
            for j in range(8):
                w.panel(c+s, .2+j*.6, .55, .05, JOINT, .47)


def roof(m):
    """Parapets, the atrium roof and the measured rooftop volumes."""
    # Inner parapet faces, so the deck sits below the crown on every side.
    ring = [(W, S), (E, S), (E, N), (W, N)]
    inner = [(W+.35, S+1.25), (E-.35, S+1.25), (E-.35, N-.35), (W+.35, N-.35)]
    m.cap(ring, TOP, "aaa79d", [inner])
    m.sides(inner[::-1], ROOF, inner[::-1], TOP, "a09c91")
    m.cap(inner, ROOF, ROOFING)
    wing = [(WING, S), (W, S), (W, WELL_S), (WELL, WELL_S), (WELL, WING_N), (WING, WING_N)]
    lip = [(WING+.3, S+.3), (W, S+.3), (W, WELL_S-.3), (WELL-.3, WELL_S-.3),
           (WELL-.3, WING_N-.3), (WING+.3, WING_N-.3)]
    m.cap(wing, TOP, "b7a596", [[(x-.01 if x == W else x, y) for x, y in lip]])
    m.sides(lip[::-1], WING_ROOF, lip[::-1], TOP, "a39385")
    m.cap(lip, WING_ROOF, pavers("bb9381"))

    # Low ridged glass over the central light court
    x, y, a, b = 2.28, 0, 6.05, 4.2
    m.prism(rectangle(x, y, 2*a, 2*b), ROOF, 27.35, "cfd1c9", cap=False)
    sky = glass("83a3a7")
    p, q = (x-a, y, 28.43), (x+a, y, 28.43)
    c1, c2, c3, c4 = [(*v, 27.35) for v in rectangle(x, y, 2*a, 2*b)]
    m.quad(c1, c2, q, p, sky)
    m.quad(c3, c4, p, q, sky)
    m.tri(c2, c3, q, sky)
    m.tri(c4, c1, p, sky)
    bar = "e6e9e2"
    m.beam(p, q, .13, bar, 4)
    for j in range(9 if m.detail else 0):
        u = x-a+2*a*j/8
        for v in (-b, b):
            m.beam((u, y+v, 27.38), (u, y, 28.46), .065, bar, 4)
    if m.detail:
        for v in (-b/2, b/2):
            m.beam((x-a, y+v, 27.92), (x+a, y+v, 27.92), .055, bar, 4)

    # Stair with its raised rooflight, elevator house, chimney and wing stair
    m.box(6.86, 9, ROOF, 3.95, 5, 2.9, "aaa79f", top="c7c5bb", bottom=False)
    m.box(6.9, 9.5, 29.32, 1.95, 2.4, .8, metal("c8ccc6"), top=glass("8ea6aa"), bottom=False)
    m.box(11.97, .72, ROOF, 3.65, 5.2, 4.64, "aca89f", top="d2d0c7", bottom=False)
    m.box(-12.1, -3.42, YARD, 1.78, 1.8, 28.05, BRICK, top="8e8478", bottom=False)
    m.box(-20.3, -3.35, WING_ROOF, 2.95, 5.9, 3.3, "8a6a5a", top="555b5e", bottom=False)
    for u, v, w, d, h in ((13.5, -3.95, 1.9, 1.1, 1.35), (13.5, -5.45, 2.1, 1.3, 1.7),
                          (11.2, -2.75, 1.4, .8, .45)):
        m.box(u, v, ROOF, w, d, h, metal("aeb4b2"), bottom=False)
        if m.detail:
            m.column(u, v, ROOF+h, min(w, d)*.33, .1, "59646a", 10)

    # Terracotta path, set midway between the atrium and the parapets
    path = pavers("ab6652")
    m.box(-7.4, 1.05, ROOF, 1.05, 14.3, .06, path, bottom=False)
    m.box(-1, 7.68, ROOF, 11.75, 1.05, .06, path, bottom=False)
    if not m.detail:
        return
    rail = [(-10.6, -6.35, ROOF+.95), (9.2, -6.35, ROOF+.95), (11, -5.9, ROOF+.95)]
    m.rail(rail, .04, IRON, 4)
    for i in range(12):
        m.beam((-10.6+1.8*i, -6.35, ROOF), (-10.6+1.8*i, -6.35, ROOF+.95), .035, IRON, 4)
    for u, v in ((-5.5, .5), (-5.5, -1), (-5.4, -1.8), (-4.5, -8.3), (13.6, 5.7)):
        m.column(u, v, ROOF, .16, .62, "8c928f", 7)
        m.column(u, v, ROOF+.62, .27, .15, "6a7271", 7)
    # Wing roof terrace rail and planters
    corner = [(WELL-.15, WING_N-.15), (WING+.15, WING_N-.15)]
    m.rail([(*v, TOP+.85) for v in corner], .04, IRON, 4)
    for i in range(6):
        m.beam((WELL-.15-1.41*i, WING_N-.15, TOP), (WELL-.15-1.41*i, WING_N-.15, TOP+.85), .03, IRON, 4)
    for u, v in ((-15.8, .6), (-15.8, -2.4), (-13.4, -10.9), (-16.6, -10.9)):
        m.box(u, v, WING_ROOF, .9, .7, .5, "705043", top="617a4c", bottom=False)


def build(m):
    block = [(W, S), (E, S), (E, N), (W, N)]
    wing = [(WING, S), (W, S), (W, WELL_S), (WELL, WELL_S), (WELL, WING_N), (WING, WING_N)]
    m.prism(block, BASE, TOP, BRICK, cap=False)
    m.prism(wing, BASE, TOP, NEW_BRICK, cap=False)
    # Raised yard and side deck in the space the survey had filled
    m.box((-20.3+W)/2, (WING_N+N)/2, BASE, W+20.3, N-WING_N, YARD-BASE, "98806f",
          top=pavers("a8a097"), bottom=False)
    m.box((WELL+W)/2, (WELL_S+WING_N)/2, BASE, W-WELL, WING_N-WELL_S, YARD-BASE, "98806f",
          top=pavers("a8a097"), bottom=False)

    south, east = m.wall((W, S), (E, S)), m.wall((E, S), (E, N))
    north, west = m.wall((E, N), (W, N)), m.wall((W, N), (W, WELL_S))
    annex = m.wall((WING, S), (W, S))

    # Pale stone below the third floor
    belt(m, BASE, BELT-.3-BASE, .13, STONE)
    belt(m, BELT-.3, .3, .42, TRIM)
    belt(m, 5.48, .16, .2, TRIM)
    # Slim course under the top floor, then the deep metal crown
    belt(m, FLOOR+5*STOREY+.1, .2, .38, CROWN)
    belt(m, TOP-1.05, .42, .24, CROWN)
    belt(m, TOP-.63, .28, .42, CROWN_DARK)
    belt(m, TOP-.35, .37, .85, CROWN)

    columns = [(2.1, 1.9)]
    for group in (-1, 0, 1):
        mid = south.length/2+group*8.4
        columns += [(mid-2.75, .98), (mid, 1.9), (mid+2.75, .98)]
    columns.append((south.length-2.1, 1.9))
    street(south, 0, columns, 4.2)
    c = east.length/2
    joy = [(2.05, 1.9)]+[(c+s, .98) for s in (-6.15, -3.9, -1.5, 0, 1.5, 3.9, 6.15)]+[(east.length-2.05, 1.9)]
    street(east, 1, joy, 4.1)

    # Second-floor windows and the shops beneath them
    for side, w, cols in ((0, south, columns), (1, east, joy)):
        for bay, (s, width) in enumerate(cols):
            if side == 0 and abs(s-w.length/2) < 5.6:
                continue
            opening(w, s, 6.1, width, 1.98, pane(7, bay, side), .16, GREEN, False)
    mid = south.length/2
    shop(south, 2.1, 3.0, 1.35)
    shop(south, south.length-2.1, 3.0, 1.05, True)
    shop(south, mid-8.5, 5.05, 1.3, True)
    shop(south, mid+8.5, 5.05, 1.1)
    shop(east, 2.05, 2.9, .85)
    shop(east, c-5.05, 4.7, .4, True)
    shop(east, c+5.05, 4.7, -.35)
    shop(east, east.length-2.05, 2.9, -.75)
    if m.detail:
        for w, ends in ((south, 4.2), (east, 4.1)):
            for s in (.3, ends-.25, w.length-ends+.25, w.length-.3):
                rusticated(w, s, .56, 0)
        # Brackets under the crown
        for w in (south, east):
            count = round(w.length/.82)
            for i in range(count):
                w.box((i+.5)*w.length/count, TOP-.6, .26, .5, .24, CROWN, .55, top=False)
    portico(m, south)
    joy_door(m, east)

    # Plainer wing with a stone street floor and matching green windows
    annex.box(annex.length/2, BASE, annex.length, .2, BELT-3.45-BASE, STONE)
    annex.box(annex.length/2, BELT-3.45, annex.length, .4, .22, TRIM, .02)
    annex.box(annex.length/2, TOP-.55, annex.length, .5, .57, CROWN, .05)
    for bay in range(4):
        s = 1.55+bay*2.62
        for floor in range(-1, 6):
            opening(annex, s, FLOOR+floor*STOREY+.72, 1.35, 1.65, pane(floor+1, bay, 2))
        opening(annex, s, 2.95, 1.35, 1.9, pane(8, bay, 2), .13, GREEN, False)

    # The rear and yard walls are simplified, with estimated window spacing
    quiet = [(north, 3, 12, 0, 1.15), (west, 4, 4, 0, 1.15),
             (m.wall((WELL, WING_N), (WING, WING_N)), 5, 3, 0, 1.15)]
    for w, side, count, low, width in quiet:
        usable = 10.4 if side == 4 else w.length
        for floor in range(-2, 6):
            z = FLOOR+floor*STOREY+.72
            for bay in range(count):
                s = usable*(bay+.5)/count
                w.panel(s, z, width, 1.62, SAGE, .035)
                w.panel(s, z+.08, width-.17, 1.46, pane(floor+2, bay, side), .06)
                if m.detail:
                    w.panel(s, z+.78, width, .07, SAGE, .08)
                    w.panel(s, z-.12, width+.2, .12, TRIM, .05)
                    w.panel(s, z+1.62, width+.2, .2, QUOIN if side < 5 else TRIM, .05)
    roof(m)
