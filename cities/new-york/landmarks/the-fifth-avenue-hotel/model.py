"""The Fifth Avenue Hotel: a 1907 palazzo bank with a slim tower behind it.

Local x runs along West 28th toward Fifth, y runs up Fifth.
"""
from art import ashlar, brick, clear_glass, glass, lit_stone, metal, standing_seam, warm, window

OUTLINE = [(-19.45, -11.4), (26, -11.4), (25.9, 5.05), (-.1, 5.05), (-.1, -.3),
           (-4.4, -.3), (-4.4, 18.7), (-19.45, 18.7)]
BANK = [(-4.4, -11.4), (26, -11.4), (25.9, 5.05), (-.1, 5.05), (-.1, -.3), (-4.4, -.3)]
PLACE = dict(name="The Fifth Avenue Hotel", at=[-73.9876084, 40.7450347], angle=-29,
             group="building", view=[3, 0, 30, 18.55, 50, -45], detail=82, replace=[OUTLINE])

STONE = ashlar("dccfba")
TRIM = "e3d8c4"
GLOW = lit_stone("e3d5bb")
BUFF = brick("d0bba6")
TOWER = brick("c6b4a1")
STEEL = metal("a3adb4")
DARK = metal("3a4046")
PANE = glass("46565f")
BLUE = glass("5f8ea6")
ROOF = "b9b4aa"
SEAM = standing_seam("9a958e")
LOW, TOP = 9.0, 27.2          # bank base and roof
FLOOR, SOUTH, NORTH = 2.9, 64.1, 61.2
W, E, S, N = -19.45, -4.4, -7.7, 12.8  # tower shaft


def lamp(a, b, c, share):
    return (a*37 + b*53 + c*19 + a*b*7) % 100 < share


def sash(m, wall, s, z, w, h, on, trim=TRIM, border=.27):
    wall.panel(s, z-border*.6, w+2*border, h+border*1.6, trim, .05)
    wall.panel(s, z, w, h, window("7f7b70") if on else PANE, .1)
    if m.detail:
        wall.panel(s, z, .1, h, TRIM, .14)
        wall.panel(s, z+h*.62, w, .09, TRIM, .14)


def pediment(m, wall, s, z, w, curved):
    """Triangular or segmental hood in shallow relief."""
    wall.box(s, z, w, .7, .2, TRIM)
    if not m.detail:
        return
    path = [(-1, 0), (-.55, .62), (0, .85), (.55, .62), (1, 0)] if curved else [(-1, 0), (0, 1), (1, 0)]
    a = [(s+u*w/2, z+.2+v*.68) for u, v in path]
    for (s0, z0), (s1, z1) in zip(a, a[1:]):
        m.quad(wall.pt(s0, z0, .35), wall.pt(s0, z0, 0), wall.pt(s1, z1, 0), wall.pt(s1, z1, .35), TRIM)
        m.tri(wall.pt(s, z+.2, .34), wall.pt(s1, z1, .34), wall.pt(s0, z0, .34), TRIM)


def upper_bay(m, wall, s, i, side, w=1.45, hood=True):
    """Four window rows above the banking hall."""
    sash(m, wall, s, 9.65, w, 2.95, lamp(i, 1, side, 40), GLOW)
    if hood:
        pediment(m, wall, s, 12.95, w+1.0, i % 2)
    sash(m, wall, s, 14.75, w*.93, 2.15, lamp(i, 2, side, 25), TRIM, .12)
    sash(m, wall, s, 18.75, w, 2.65, lamp(i, 3, side, 40), GLOW)
    if hood:
        wall.box(s, 21.75, w+.85, .55, .2, TRIM)
    sash(m, wall, s, 23.1, w*.8, 1.7, lamp(i, 4, side, 20), TRIM, .12)


def arch_bay(m, wall, s, on):
    wall.arch(s, .75, 3.0, 6.45, TRIM, .05, 10 if m.detail else 6)
    wall.arch(s, .95, 2.5, 6.0, window("7f7b70") if on else PANE, .1, 10 if m.detail else 6)
    if m.detail:
        wall.panel(s, 4.55, 2.5, .24, TRIM, .15)
        for d in (-.45, .45):
            wall.panel(s+d, .95, .12, 5.7, TRIM, .15)
        wall.box(s, 7.0, .6, .5, 1.05, TRIM)


def square_bay(m, wall, s, on):
    sash(m, wall, s, 1.1, 1.45, 3.2, on)
    wall.box(s, 4.75, 2.5, .6, .24, TRIM)
    sash(m, wall, s, 5.55, 1.3, 1.6, on and s % 2 < 1.2, GLOW)


def bank(m):
    m.sides(BANK, 0, BANK, LOW, STONE)
    m.sides(BANK, LOW, BANK, TOP, BUFF)
    m.cap(BANK, TOP, ROOF)
    # The two-storey base carries on in front of the tower.
    m.quad((W, -11.4, 0), (-4.4, -11.4, 0), (-4.4, -11.4, LOW), (W, -11.4, LOW), STONE)
    m.quad((W, S, 0), (W, -11.4, 0), (W, -11.4, LOW), (W, S, LOW), STONE)
    m.quad((W, -11.4, 8.3), (E, -11.4, 8.3), (E, S, 8.3), (W, S, 8.3), "a7a197")
    m.box((W+E)/2, -11.1, 8.3, E-W, .5, .72, TRIM, bottom=False)

    street = m.wall((W, -11.4), (26, -11.4))
    avenue = m.wall((26, -11.4), (25.9, 5.05))
    pitch = 30.4/7
    for wall in (street, avenue):
        mid, n = wall.length/2, wall.length
        wall.box(mid, 0, n+.1, .4, .55, TRIM)
        wall.box(mid, 7.95, n+.2, .5, .22, TRIM)
        wall.box(mid, LOW-.1, n+.3, .7, .3, TRIM)
    for i in range(10):
        s = street.length-pitch*(i+.5)
        if i < 7:
            upper_bay(m, street, s, i, 1)
        if i == 7:                           # hotel door
            street.arch(s, .05, 2.8, 6.6, DARK, .06, 10 if m.detail else 6)
            street.arch(s, 4.35, 2.4, 2.05, warm("d9b77c"), .12, 10 if m.detail else 6)
            street.panel(s, .1, 1.7, 3.2, warm("a98a5a"), .12)
            street.box(s, 3.65, 3.3, 2.4, .5, DARK, out=1.25)
            if m.detail:
                for d in (-.6, 0, .6):
                    street.panel(s+d, 4.35, .08, 1.6, DARK, .17)
                street.panel(s, .1, .1, 3.2, DARK, .17)
        elif i % 2:
            arch_bay(m, street, s, i != 3)
        else:
            square_bay(m, street, s, i in (2, 6, 8))
    # Fifth: three bays, then the narrow 1913 extension with paired windows.
    for i in range(3):
        s = 2.15+3.75*i
        upper_bay(m, avenue, s, i, 2)
        if i == 1:
            avenue.arch(s, .05, 2.7, 6.6, TRIM, .05, 10 if m.detail else 6)
            avenue.arch(s, .2, 2.2, 6.1, warm("a98a5a"), .11, 10 if m.detail else 6)
            avenue.box(s, 3.7, 3.0, 1.7, .3, DARK, out=.9)
            if m.detail:
                for d in (-.5, .5):
                    avenue.panel(s+d, .2, .1, 5.6, DARK, .16)
        else:
            square_bay(m, avenue, s, i == 0)
    for i, s in enumerate((13.15, 14.95)):
        upper_bay(m, avenue, s, i+4, 3, 1.05, False)
    sash(m, avenue, 14.05, 5.55, 1.3, 1.6, True, GLOW)
    avenue.panel(14.05, .1, 1.5, 3.4, DARK, .06)

    # String course, quoins and the deep bracketed cornice.
    m.box(10.8, -11.4, 17.75, 30.5, .5, .32, TRIM)
    avenue.box(8.2, 17.75, 16.4, .5, .32, TRIM)
    if m.detail:
        for k in range(23):
            z, w = 9.45+k*.72, (1.15, .8)[k % 2]
            if 17.2 < z < 18.1:
                continue
            for wall, s in ((street, street.length-w/2), (street, 15.05+w/2),
                            (avenue, w/2), (avenue, 11.35)):
                wall.panel(s, z, w, .6, TRIM, .045)
    for grow in (.55, 1.3):
        z, h = (25.6, .45) if grow < 1 else (26.75, .7)
        L = [(-4.4, -11.4-grow), (26+grow, -11.4-grow), (26+grow, 5.05), (24, 5.05), (24, -9.4), (-4.4, -9.4)]
        m.prism(L, z, z+h, GLOW if grow < 1 else TRIM, cap=SEAM, bottom=True)
    if m.detail:
        for i in range(34):
            m.box(-3.9+i*.915, -12.05, 26.1, .38, 1.2, .65, GLOW, top=False)
        for i in range(18):
            m.box(26.65, -11.0+i*.92, 26.1, 1.2, .38, .65, GLOW, top=False)

    # Long metal-clad roof house, condensers, small terrace, flagpole.
    x0, x1, y0, y1, z = 1.3, 21.7, -8.4, -2.7, TOP
    m.quad((x0, y0, z), (x1, y0, z), (x1, y0, z+2.5), (x0, y0, z+2.5), PANE)
    m.quad((x1, y0, z), (x1, y1, z), (x1, y1, z+3.3), (x1, y0, z+2.5), STEEL)
    m.quad((x1, y1, z), (x0, y1, z), (x0, y1, z+3.3), (x1, y1, z+3.3), STEEL)
    m.quad((x0, y1, z), (x0, y0, z), (x0, y0, z+2.5), (x0, y1, z+3.3), STEEL)
    m.quad((x0, y0, z+2.5), (x1, y0, z+2.5), (x1, y1, z+3.3), (x0, y1, z+3.3), SEAM)
    for x, y, w, d, h in ((13.5, .1, 5.8, 2.5, 2.3), (18.2, .3, 2.7, 2.3, 1.7), (11.6, 2.6, 3, 1.1, 1.6),
                          (-1.1, -2.2, 3, 1.6, 1.8), (3.4, 3.1, 4.6, 2.3, 1.4)):
        m.box(x, y, z, w, d, h, "d5d3cc", bottom=False)
    if m.detail:
        for x, y, zz in [(17.4+.8*i, -.25+1.1*j, 1.7) for i in range(3) for j in range(2)] + \
                        [(10.7+.9*i, 2.6, 1.6) for i in range(3)] + [(-2+.9*i, -2.2, 1.8) for i in range(3)]:
            m.column(x, y, z+zz, .34, .08, DARK, 8)
        for x in (6.5, 14.3):
            m.box(x, (y0+y1)/2, z+3.0, .12, 5.6, .5, STEEL, bottom=False)
        m.beam((23.2, -3.2, z), (23.2, -3.2, z+11), .09, "d9d9d4")
        for i in range(10):                 # potted evergreens along the walls
            x = 24-pitch*(i+.5)-.05
            if i != 7 and x > W+1:
                m.column(x, -12.35, 0, .32, .6, "b39c84", 8, .45)
                m.ellipsoid(x, -12.35, .55, .55, .55, 2.5, "40573c", 7, 5)


def tower(m):
    ring = [(W, S), (E, S), (E, N), (W, N)]
    south, east, north, west = m.walls(ring)
    m.sides(ring, 0, ring, NORTH, TOWER)
    band = [(W, S), (E, S), (E, 7.6), (W, 7.6)]
    m.sides(band, NORTH, band, SOUTH, TOWER)
    m.cap([(W, 7.6), (E, 7.6), (E, N), (W, N)], NORTH, ROOF)
    m.cap([(W, S), (E, S), (E, -1.2), (W, -1.2)], SOUTH, ROOF)
    # Low rear wing filling the lot behind the shaft.
    yard = [(W, N), (E, N), (E, 18.7), (W, 18.7)]
    m.prism(yard, 0, 5, brick("a08f7e"), cap="a7a197")

    def stack(wall, s, w, z0, floors, tag, tint=PANE, share=24):
        """One dark strip, with single occupied rooms picked out."""
        wall.panel(s, z0, w, floors*FLOOR, DARK, .05)
        if not m.detail:
            wall.panel(s, z0+.4, w-.12, floors*FLOOR-.5, tint, .09)
        for k in range(floors):
            on = lamp(k, tag, tag+k % 3, share)
            if m.detail or on:
                wall.panel(s, z0+k*FLOOR+.5, w-.16, FLOOR-.72,
                           window("7a7c78") if on else tint, .13)

    fins = [2.0+3.62*i for i in range(3)]
    for i, s in enumerate(fins):
        stack(south, s, 1.65, LOW+.1, 19, 3+i)
    for s, w, count, tag in ((5.9, 1.5, 19, 7), (16.0, 1.5, 18, 8)):
        stack(east, s, w, LOW, count, tag)
        east.box(s, LOW, .2, .45, count*FLOOR, STEEL, out=.15)
    for wall, s, tag in ((north, 5.0, 11), (north, 10.0, 12), (west, 5.5, 13), (west, 14.8, 14)):
        stack(wall, s, 1.6, LOW, 18, tag, share=20)
    # Wrapped bay windows on the two Fifth Avenue corners.
    for (a, sa), (b, sb), count, tag in (((south, 13.85), (east, 1.05), 19, 9),
                                         ((east, 19.55), (north, 1.0), 18, 10)):
        wa, wb = (2.3, 2.0) if tag == 9 else (1.8, 2.0)
        stack(a, sa, wa, LOW, count, tag, share=30)
        stack(b, sb, wb, LOW, count, tag, share=30)
        if m.detail:
            y = S if tag == 9 else N
            for k in range(count):
                m.box(E-.85, y+(.85 if tag == 9 else -.85), LOW+k*FLOOR+.05, 2.4, 2.4, .34, DARK)
    # Paired blue glazing rising into the metal crown.
    for j, s in enumerate((10.25, 12.05)):
        stack(east, s, 1.7, LOW, 20, 15+j, BLUE, 12)
    east.box(11.15, LOW, .28, .6, 58.2, STEEL, out=.2)

    # Knife-edged fins divide the window pairs on 28th and climb past the roof.
    for i, x in enumerate([W+s for s in fins]+[W+12.86]):
        m.box(x, S-.25, LOW-.6, .34, .6, SOUTH+.6-LOW, STEEL, top=False)
        a, b, y0, y1 = x-.17, x+.17, S-.55, (-1.2 if i == 3 else -4.0)
        zz = 66.2 if i == 3 else 67.6
        m.quad((b, y0, SOUTH), (b, y1, SOUTH), (b, y1, zz), (b, y0, 70.4), STEEL)
        m.quad((a, y1, SOUTH), (a, y0, SOUTH), (a, y0, 70.4), (a, y1, zz), STEEL)
        m.quad((a, y0, SOUTH), (b, y0, SOUTH), (b, y0, 70.4), (a, y0, 70.4), STEEL)
        m.quad((a, y0, 70.4), (b, y0, 70.4), (b, y1, zz), (a, y1, zz), STEEL)
        m.quad((b, y1, SOUTH), (a, y1, SOUTH), (a, y1, zz), (b, y1, zz), STEEL)
    # Open-topped plant enclosure and its lower northern shoulder.
    outer = [(W, -1.2), (E+.04, -1.2), (E+.04, 7.6), (W, 7.6)]
    inner = [(W+.5, -.7), (E-.46, -.7), (E-.46, 7.1), (W+.5, 7.1)]
    m.sides(outer, SOUTH, outer, 69.6, STEEL)
    m.sides(inner[::-1], 66.4, inner[::-1], 69.6, STEEL)
    m.cap(outer, 69.6, STEEL, holes=[inner])
    m.cap(inner, 66.4, ROOF)
    m.box(-12.6, 3.2, 66.4, 4.6, 5.6, 2.6, "c6c6c1", bottom=False)
    m.box(-7.6, 3, 66.4, 1.7, 5.4, 2.2, "e0dfda", bottom=False)
    m.box(-17.2, 2.2, 66.4, 2, 3, 1.9, "d5d3cc", bottom=False)
    for i in range(4):                      # row of roof coolers
        m.box(-14.9+2.15*i, -3.0, SOUTH, 1.95, 1.9, 2.0, "cfd0cd", bottom=False)
        if m.detail:
            for u in (-.45, .45):
                for v in (-.45, .45):
                    m.column(-14.9+2.15*i+u, -3.0+v, SOUTH+2, .36, .08, DARK, 8)
    m.box(-11, 9.7, NORTH, 5, 1.6, 2.2, "4f9c86", bottom=False)
    m.box(-16.3, 9.9, NORTH, 2, 2, 1.8, "d5d3cc", bottom=False)
    m.box(-6.4, 10.2, NORTH, .34, 5.2, 3.6, STEEL, bottom=False)
    if m.detail:
        m.box(W+.12, S+2, SOUTH, .24, 4, 1.1, STEEL, bottom=False)
        m.box(-12, N-.12, NORTH, 11, .24, 1.1, STEEL, bottom=False)
        rail = clear_glass("a6cdd7")
        m.quad((E-.1, S+.1, SOUTH), (E-.1, -1.3, SOUTH), (E-.1, -1.3, SOUTH+1.1), (E-.1, S+.1, SOUTH+1.1), rail)
        m.quad((E-2, S+.1, SOUTH), (E-.1, S+.1, SOUTH), (E-.1, S+.1, SOUTH+1.1), (E-2, S+.1, SOUTH+1.1), rail)
        m.quad((E-.1, 7.7, NORTH), (E-.1, N-.1, NORTH), (E-.1, N-.1, NORTH+1.1), (E-.1, 7.7, NORTH+1.1), rail)
        # Panel joints: metal lines every second floor, dark reveals between.
        for k in range(1, 10):
            z = LOW+2*k*FLOOR
            for lo, hi in ((2.15, 5.1), (6.7, 9.3), (13.0, 15.2), (16.8, 18.6)):
                east.panel((lo+hi)/2, z, hi-lo, .13, DARK, .04)
            for lo, hi in ((2.85, 4.77), (6.47, 8.39), (10.09, 12.65)):
                south.panel((lo+hi)/2, z, hi-lo, .13, DARK, .04)
            west.panel(10.15, z, 7.7, .13, DARK, .04)
        for wall, spots in ((east, (3.6, 8.0, 14.1, 17.7)), (south, (3.8, 7.42, 11.3)), (west, (2.6, 10.15, 17.7))):
            for s in spots:
                wall.panel(s, LOW, .16, NORTH-LOW, DARK, .045)


def build(m):
    bank(m)
    tower(m)
