"""Park Hyatt Toronto. A 1936 brick tower, a bronze podium and a pilastered 1956 tower.

Local X runs along Bloor Street, Y up Avenue Road. Plan positions follow the
City of Toronto massing outline. Heights below the 63 m top are estimates.
"""
from art import (ashlar, brass, brick, clear_glass, curtain, glass, lit_stone, metal,
                 standing_seam, turf, warm)

PLACE = dict(
    name="Park Hyatt Toronto", at=[-79.39464, 43.66896], angle=16.45,
    group="attraction", view=[0, 31, 23, 18.05, 58, 322], anchor=[5.4, -13.6, 63],
    detail=70,
    replace=[[[-14, -26.2], [20.5, -26.2], [20.5, 92.3], [-15.2, 92.3], [-15.2, 88],
              [-24.4, 88], [-24.4, 58.2], [-25.6, 58.2], [-25.6, 33.5], [-21.4, 33.5],
              [-21.4, 8.6], [-14, 8.6]]],
    lot=dict(surface="plaza",
             ground=[[-14.1, -27.3], [21.6, -27.3], [21.6, 93.4], [-16.3, 93.4],
                     [-16.3, 89.1], [-25.5, 89.1], [-25.5, 59.2], [-26, 59.2],
                     [-26, 33.3], [-21.6, 33.3], [-21.6, 8.45], [-14.1, 8.45]]),
)

BRICK = brick("a37b5a")
SIDE = brick("8f6a4d")
STONE = ashlar("cdbfa5")
TRIM = ashlar("ddd1b9")
GLOWBAND = lit_stone("cdbfa5")
FRAME = "d8cfbd"
PANE = glass("4d5456")
ROOM = warm("e6b877")
BRONZE = metal("4a3d34")
RIB = metal("5d4d41")
DARK = metal("302e2d")
SOFFIT = brass("8d6138")
PRECAST = ashlar("d6cab4")
SPANDREL = metal("666b6e")
GRAVEL = "bcb6aa"
WHITE = "dedfdb"
GREEN = turf("77854a")
PAVE = "9b948a"

F = 3.23           # upper floor height in the south tower
BASE, SHAFT = 15.4, 15.4 + 8*F
BAND = SHAFT + F
TOP = BAND + 3*F   # terrace level below the rooftop bar
N0, NF = 12.6, 2.87
NTOP = N0 + 11*NF


def occupied(face, col, row, share=23):
    """The same rooms are lit in both levels of detail."""
    n = face*7919 + col*104729 + row*1299709
    n = (n ^ (n >> 7))*2654435761 & 0xffffffff
    return (n >> 11) % 100 < share


def pane(face, col, row, share=23):
    return ROOM if occupied(face, col, row, share) else PANE


def sash(m, w, s, z, tint, width=1.18, h=1.8):
    if m.detail:
        w.panel(s, z-.16, width+.3, h+.3, FRAME, .035)
    w.panel(s, z, width, h, tint, .075)
    if m.detail:
        w.panel(s, z+h*.48, width, .09, FRAME, .1)


def pairs(*centres):
    return [c+d for c in centres for d in (-.82, .82)]


SOUTH = pairs(2.15, 6.15) + [15.25+2.3*(i-2.5) for i in range(6)] + pairs(24.35, 28.35)
EAST = pairs(2.9, 7.3) + [16.2+2.5*(i-2.5) for i in range(6)] + pairs(25.1, 29.5)


def windows(m, w, columns, z, rows, face, first=0):
    for r in range(rows):
        for c, s in enumerate(columns):
            sash(m, w, s, z+r*F+.8, pane(face, c, first+r))


def arcade(m, w, face, bays):
    """Seven tall arches over shopfronts, with the wider one in the middle."""
    n = 10 if m.detail else 4
    for i, (s, width) in enumerate(bays):
        if m.detail:
            w.arch(s, 5.55, width+.6, 6.05, TRIM, .04, n)
        w.arch(s, 5.8, width, 5.5, ROOM if (i+face) % 3 == 1 else PANE, .09, n)
        if m.detail:
            for d in (-width/6, width/6):
                w.panel(s+d, 5.8, .1, 5.1, DARK, .13)
            w.panel(s, 8.5, width, .28, DARK, .14)
        w.panel(s, .35, width+1.0, 3.7, DARK, .06)
        for d in (-1, 1):
            w.panel(s+d*(width+.8)/4, .5, (width+.5)/2, 3.3,
                    ROOM if (i*2+d+face) % 5 < 2 else PANE, .1)


def south_tower(m):
    x0, x1, y0, y1, cx, cy = -9.8, 20.6, -26.3, 6.1, 3.0, -10.5
    ell = [(x0, y0), (x1, y0), (x1, y1), (cx, y1), (cx, cy), (x0, cy)]
    m.prism(ell, 0, BASE, STONE, cap=False)
    m.prism(ell, BASE, SHAFT, BRICK, cap=False)
    m.prism(ell, SHAFT, BAND, STONE, STONE)
    ys = -24.4
    upper = [(x0, ys), (-1.6, ys), (-1.6, y0), (12.5, y0), (12.5, ys), (x1-.2, ys),
             (x1-.2, y1), (cx, y1), (cx, cy), (x0, cy)]
    m.prism(upper, BAND, TOP+.75, BRICK, GRAVEL)

    s, e = m.wall((x0, y0), (x1, y0)), m.wall((x1, y0), (x1, y1))
    # Arch centres and widths come from the City outline.
    arcade(m, s, 0, [(2.9, 2.4), (6.8, 2.4), (10.75, 2.5), (15.4, 3.4),
                     (20, 2.4), (23.8, 2.4), (27.75, 2.5)])
    arcade(m, e, 1, [(3.05, 2.5), (7.4, 2.4), (11.4, 2.4), (16.35, 3.3),
                     (21.35, 2.5), (25.6, 2.4), (29.7, 2.4)])
    for face, (w, columns) in enumerate(((s, SOUTH), (e, EAST))):
        windows(m, w, columns, BASE-F, 1, face)
        windows(m, w, columns, BASE, 8, face, 1)
        windows(m, w, columns, SHAFT, 1, face, 9)
        mid = w.length/2
        w.box(mid, 11.85, w.length+.5, .5, .34, TRIM, .15)
        w.box(mid, BASE-.12, w.length+.24, .3, .3, TRIM, .06)
        w.box(mid, SHAFT-.12, w.length+.24, .3, .3, TRIM, .06)
        w.box(mid, BAND-.3, w.length+1, .9, .55, TRIM, .3)
        # The setback is uplit from the cornice.
        if face == 1:
            m.wall((x1-.2, ys), (x1-.2, y1)).panel(15.25, BAND+.27, 30.4, .42, GLOWBAND, .05)
    for a, b, columns in (((x0, ys), (-1.6, ys), SOUTH[:4]),
                          ((12.5, ys), (x1-.2, ys), [c-22.3 for c in SOUTH[10:]])):
        w = m.wall(a, b)
        windows(m, w, columns, BAND, 3, 0 if a[0] < 0 else 6, 10)
        w.panel(w.length/2, BAND+.27, w.length, .42, GLOWBAND, .04)
        w.box(w.length/2, TOP+.5, w.length, .3, .3, TRIM, .06)
    # Projecting central bay: arched top storey and pierced stone attic.
    w = m.wall((-1.6, y0), (12.5, y0))
    windows(m, w, [c-8.2 for c in SOUTH[4:10]], BAND, 2, 0, 14)
    for i in range(6):
        c = 7.05+2.3*(i-2.5)
        if m.detail:
            w.arch(c, BAND+2*F+.55, 1.55, 2.5, TRIM, .04, 8)
        w.arch(c, BAND+2*F+.75, 1.18, 2.1, pane(0, i, 16), .09, 8 if m.detail else 4)
    m.box(5.45, y0+.35, TOP+.75, 14.1, .7, 1.25, STONE)
    for i in range(6):
        for d in (-.4, .4) if m.detail else (0,):
            w.panel(7.05+2.3*(i-2.5)+d, TOP+1.0, .5 if m.detail else 1.3, .65, DARK, .06)
    ew = m.wall((x1-.2, ys), (x1-.2, y1))
    windows(m, ew, pairs(1.75) + [c-1.9 for c in EAST[2:]], BAND, 3, 1, 10)
    ew.box(15.25, TOP+.5, ew.length, .3, .3, TRIM, .06)
    # Party wall and courtyard elevations are plainer.
    m.wall((x0, cy), (x0, ys)).panel(6.95, 12.7, 13.9, TOP-12.7, SIDE, .03)
    for face, a, b, columns in ((2, (cx, cy), (x0, cy), (2, 5, 8, 11)),
                                (3, (cx, y1), (cx, cy), (8.8, 11.8, 14.8)),
                                (4, (x1-.2, y1), (11.4, y1), (2.1, 5.1, 7.9))):
        w = m.wall(a, b)
        for r in range(12):
            for c, q in enumerate(columns):
                sash(m, w, q, BASE+r*F+.8, pane(face, c, r), 1.3, 1.7)


def rooftop(m):
    """Glazed rooftop bar beneath a broad bronze canopy, then plant and a blank sign box."""
    z = TOP+.75
    bar = [(-7.2, -21.3), (17.1, -21.3), (17.1, 6.1), (3, 6.1), (3, -10.5), (-7.2, -10.5)]
    m.prism(bar, z, 57.75, DARK, cap=False)
    # A few occupied bays, so the bar does not read as one strip of light.
    for k, w in enumerate(m.walls(bar)):
        n = max(3, round(w.length/2.2))
        for i in range(n):
            w.panel(w.length*(i+.5)/n, z+.15, w.length/n-.2, 2.45, pane(11, i, k, 38), .04)
    roof = [(-9.6, -24.2), (20.5, -24.2), (20.5, 6.1), (3, 6.1), (3, -10.5), (-9.6, -10.5)]
    m.prism(roof, 57.75, 58.6, DARK, GRAVEL)
    m.cap(roof[::-1], 57.74, SOFFIT)
    if m.detail:
        for a, b in (((-9.6, -24.25), (-1.8, -24.25)), ((12.7, -24.25), (20.3, -24.25)),
                     ((20.3, -24.25), (20.3, 6))):
            m.quad((*a, z), (*b, z), (*b, z+1), (*a, z+1), clear_glass("8ea5a8"))
    # Blank sign box, 63 m, leaves out the lettering.
    m.box(5.45, -13.65, 58.6, 11.9, 6.3, 4.4, BRONZE, top=WHITE, bottom=False)
    # Screened cooling plant behind it.
    m.box(8.1, -2.2, 58.6, 6.6, 16.6, 2.3, SPANDREL, top="77797a", bottom=False)
    for y in (-8.9, -6.4, -3.9, -.3, 2.2, 4.7):
        m.column(8.1, y-.2, 60.9, 1.12, .42, DARK, 12 if m.detail else 6, cap="8d9191")
    m.box(-6.2, -13.4, 58.6, 2.2, 1.6, 1.2, WHITE, bottom=False)
    # Relocated lift core, clad in bronze panels on the north side.
    core = [(-5.2, 6.12), (11.4, 6.12), (11.4, 13.2), (-5.2, 13.2)]
    m.prism(core, 12, 59.6, BRONZE, WHITE)
    if m.detail:
        for w in m.walls(core)[1:]:
            n = round(w.length/1.4)
            for i in range(1, n):
                w.panel(w.length*i/n, 14.8, .1, 44.6, RIB, .04)


def podium(m):
    # Glass link beside the south tower, and the low court behind it.
    m.box(-11.95, -8.9, 0, 4.3, 34.6, 12, DARK, top=GRAVEL, bottom=False)
    link = m.wall((-14.1, -26.2), (-9.8, -26.2))
    link.panel(2.15, .3, 3.5, 11.1, curtain("6e6d64"), .06)
    if m.detail:
        for s in (.4, 1.57, 2.73, 3.9):
            link.box(s, .3, .12, .3, 11.1, BRONZE, .15)
    m.quad((-9.8, -10.5, 12), (3, -10.5, 12), (3, 6.1, 12), (-9.8, 6.1, 12), GRAVEL)

    # Recessed lobby, granite piers and the open car court under the ballroom.
    m.prism([(-14.1, 6.1), (13.2, 6.1), (13.2, 55), (-14.1, 55)], 0, 5.6, DARK, cap=False)
    lobby = m.wall((13.2, 7), (13.2, 55))
    for i in range(12):
        lobby.panel(2+4*i, .2, 3.6, 4.5, ROOM if i in (2, 5, 6, 9) else PANE, .06)
    for y in (12, 22, 32.85, 42.75, 52):
        m.box(15.8, y, 0, 2, 1.95, 5.6, DARK, top=False, bottom=False)
    m.quad((13.2, 6.3, .06), (20.5, 6.3, .06), (20.5, 55, .06), (13.2, 55, .06), PAVE)
    m.box(3.2, 31.05, 5.6, 33.6, 48.3, 6.7, BRONZE, top=GRAVEL)
    m.box(18.4, 31, 5.35, 4.2, 47.9, .25, SOFFIT, top=False)
    for y in range(12, 54, 8):
        m.light(17.8, y, 4.9, 5.5, "ffcf94")
    # Bronze fins veil the pre-function gallery along Avenue Road.
    a = m.wall((20, 6.95), (20, 60.9))
    a.panel(a.length/2, 6.2, a.length-.4, 5.8, PANE, .04)
    for i in range(13):
        if i % 4 in (1, 2):
            a.panel(2.2+4.13*i, 6.5, 2.7, 5.1, ROOM, .08)
    n = 54 if m.detail else 18
    for i in range(n):
        s = .3+(a.length-.6)*i/(n-1)
        if m.detail:
            a.box(s, 5.75, .16, .56, 6.65, BRONZE, .32)
        else:
            a.panel(s, 5.75, .55, 6.65, BRONZE, .3)
    for z in (5.6, 12.2):
        a.box(a.length/2, z, a.length, .62, .4, BRONZE, .31)

    # Planted roofs with service paths and pale parapets.
    west = [(-21.5, 9.6), (-12.4, 9.6), (-12.4, 52.7), (-21.5, 52.7)]
    m.prism(west, 0, 13.7, BRONZE, WHITE)
    m.box(-16.9, 31.15, 13.7, 7.8, 41.7, .1, GREEN, bottom=False)
    m.box(1.9, 31.1, 12.3, 28.6, 24, .55, WHITE, bottom=False)
    m.box(1.9, 31.1, 12.85, 27.4, 22.8, .1, GREEN, bottom=False)
    for i in range(5):
        x = -7.2+4.6*i
        m.quad((x-.3, 19.7, 13.0), (x+.3, 19.7, 13.0), (x+.3, 42.5, 13.0), (x-.3, 42.5, 13.0), PAVE)
    m.box(-8.4, 47.9, 12.3, 8, 9.6, 2.3, BRONZE, top=WHITE, bottom=False)
    m.box(5.4, 47.9, 12.3, 19.6, 9.6, 1.9, BRONZE, top=WHITE, bottom=False)
    m.box(-1.1, 15.45, 12.3, 22.6, 7.3, 2.3, BRONZE, top=WHITE, bottom=False)
    m.box(13.7, 14, 12.3, 5.6, 9, .35, WHITE, top=GREEN, bottom=False)
    for i in range(8):
        y = 23.4+3.35*i
        if m.detail:
            m.box(18.6, y, 12.3, 2.7, 2.4, .5, DARK, top=PANE, bottom=False)
        else:
            m.quad((17.25, y-1.2, 12.8), (19.95, y-1.2, 12.8), (19.95, y+1.2, 12.8), (17.25, y+1.2, 12.8), PANE)
    # Low service wing on the lane.
    m.box(-23.6, 38.2, 0, 4.2, 9.6, 9, PRECAST, top=WHITE, bottom=False)
    m.box(-23.6, 45.5, 0, 4.2, 5, 7.6, PRECAST, top=GRAVEL, bottom=False)
    m.box(-23.6, 53.1, 0, 4.2, 10.2, 9, PRECAST, top=WHITE, bottom=False)


def north_tower(m):
    x0, x1, y0, y1 = -24.0, 20.1, 60.9, 87.3
    # Three-storey base, extending to the north and south of the slab.
    m.box(-1.8, 57.9, 0, 44.6, 6, N0, PRECAST, top=GRAVEL, bottom=False)
    m.box(2.6, 89.8, 0, 35.8, 5.2, 9.2, PRECAST, top=GRAVEL, bottom=False)
    for i in range(10):
        x = -22.9+4.4*i
        m.quad((x-.55, 55.4, N0+.08), (x+.55, 55.4, N0+.08), (x+.55, 59.8, N0+.08), (x-.55, 59.8, N0+.08), WHITE)
    m.box((x0+x1)/2, (y0+y1)/2, 0, x1-x0, y1-y0, NTOP, SPANDREL, top=GRAVEL, bottom=False)
    base = m.wall((x1+.42, 55), (x1+.42, 92.4))
    base.panel(18.7, 0, 37.2, 5.2, PRECAST, -.1)
    # Base wall on Avenue Road with display windows.
    m.box(20.2, 76.6, 0, .8, 31.4, 5.4, PRECAST, bottom=False)
    for i in range(6):
        w = m.wall((20.6, 61.2), (20.6, 92.2))
        w.panel(2.9+5.05*i, .5, 3.7, 3.8, ROOM if i in (1, 4) else PANE, .06)
    nw = m.wall((20.5, 92.4), (-15.3, 92.4))
    for i in range(8):
        for z in (.7, 5.3):
            nw.panel(2.7+4.4*i, z, 3.2, 2.9, pane(8, i, int(z), 25), .06)

    # Ten deep bays on each long side. Pilaster lines follow the City outline.
    for face, a, b in ((5, (x0, y0), (x1, y0)), (7, (x1, y1), (x0, y1))):
        w = m.wall(a, b)
        for i in range(11):
            s = min(max(.25+4.4*i, .35), w.length-.35)
            # The low north extension stops short of the west corner.
            low = N0 if face == 5 else 9.2 if s < 35 else 0
            w.box(s, low, 1.2, 1.05, NTOP+1.1-low, PRECAST, .53)
        for r in range(11):
            z = N0+r*NF
            for i in range(10):
                s = 2.45+4.4*i
                if r == 10:
                    # Louvred plant floor behind the pilaster tops.
                    if m.detail:
                        w.panel(s, z+.5, 3.2, 2.0, DARK, .04)
                    elif i == 0:
                        w.panel(w.length/2, z+.5, w.length-1, 2.0, DARK, .04)
                    continue
                tint = pane(face, i, r, 24)
                w.panel(s, z+.95, 1.95 if m.detail else 3.1, 1.72, tint, .05)
                if m.detail:
                    for d in (-1.32, 1.32):
                        w.panel(s+d, z+.95, .55, 1.72, tint, .05)
        w.box(w.length/2, NTOP-.35, w.length, .5, .55, PRECAST, .2)
    m.wall((-15.3, y1), (x0, y1)).panel(4.35, 0, 8.7, 9.2, PRECAST, .04)
    # Broader piers on the ends.
    for face, a, b in ((6, (x1, y0-1.1), (x1, y1+1)), (9, (x0, y1+1), (x0, y0-1.1))):
        w = m.wall(a, b)
        low = 5.4 if face == 6 else 0
        for s, width in ((1.65, 3.3), (8.55, 2.6), (19.5, 2.6), (26.7, 3.6)):
            w.box(s, low, width, .5, NTOP+1.1-low, PRECAST, .25)
        for r in range(-2, 11):
            z = N0+r*NF
            for i, (s, width) in enumerate(((5.25, 3.5), (12, 3.6), (16.1, 3.6), (22.85, 3.6))):
                tint = DARK if r == 10 else pane(face, i, r+2, 24)
                w.panel(s, z+.95, width, 1.72, tint, .05)
    # Pale roof over the full-length plant storey.
    m.box(-1.95, 73.95, NTOP, 44.6, 21.3, 2.8, PRECAST, top=standing_seam("e2e3df"), bottom=False)
    m.box(-19.2, 80.1, NTOP+2.8, 4.4, 4.2, .12, DARK, bottom=False)
    m.box(-19, 80.1, NTOP+2.92, 2.4, 3, .9, "b9bdbd", bottom=False)
    if m.detail:
        for x in (-12, -10.6, 14.8, 16):
            m.column(x, 86, NTOP, .3, 1.5, SPANDREL, 8)


def build(m):
    south_tower(m)
    rooftop(m)
    podium(m)
    north_tower(m)
