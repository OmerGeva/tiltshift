"""Massey Hall and its south addition, Shuter and Victoria Streets, Toronto.

Local axes follow the hall: -Y is the Shuter Street front, -X is Victoria.
"""
from art import (ashlar, brick, clear_glass, glass, leaf, lit, metal,
                 standing_seam, warm)

PLACE = dict(name="Massey Hall", at=[-79.37894511, 43.65390396],
             group="attraction", angle=196.95, view=[-1, -2, 17, 18.45, 51, 198],
             detail=60, replace=[[(-18.1, -30.5), (18.1, -30.5), (18.1, 30.4), (-18.1, 30.4)]],
             lot=dict(ground=[-18.5, -31, 18.5, 30.7], surface="plaza"))

BRICK = brick("8a4d3d")
PIER = brick("7b4236")
INFILL = brick("a0634d")
STONE = ashlar("cbb894")
BASE = ashlar("9b8069")
SHADE = ashlar("a8977b")
TYMPANUM = ashlar("d8caac")
ROOF = metal("4b4d51")
FLASHING = metal("a5a8a8")
PANE = glass("39434e")
FRAME = metal("33302f")
DOOR = metal("a3262b")
CLAD = standing_seam("30343a")
PANEL = metal("292d33")
FIN = metal("41464e")
BLUE = glass("54697a")
WOOD = metal("8f5638")
SLAB = metal("50565c")
DECK = metal("b4b7b5")
GREEN = leaf("65804b")
CLEAR = clear_glass("a9c4cf")
GLOW = lit("ffd59b")
NEON = lit("e2494a")

EAVE, SHOULDER, RIDGE = 15.6, 21.39, 26.1
FRONT, PAVILION, HALL_BACK, REAR = -29.73, -30.39, 10.2, 30.4
HALF, INNER = 18.0, 8.04


def slab(m, points, near, far, tint):
    """Extrude an X/Z outline from the front plane toward the back."""
    corners = [(x, near, z) for x, z in points]
    for i in range(1, len(points)-1):
        m.tri(corners[0], corners[i], corners[i+1], tint)
    for (x, z), (u, w) in zip(points, points[1:]+points[:1]):
        m.quad((x, near, z), (x, far, z), (u, far, w), (u, near, w), tint)


def room(seed, share=3):
    """Occupied rooms. The same rooms are lit at both detail levels."""
    return (seed*seed*3 + seed*5) % 11 < share


def sash(m, face, s, z, w, h, seed, arched=False, out=.05, share=4):
    tint = warm("a98d62") if room(seed, share) else PANE
    if arched:
        if m.detail:
            face.arch(s, z, w+.62, h+.31, STONE, out, 8)
        face.arch(s, z, w, h, tint, out+.05, 8 if m.detail else 4)
    else:
        if m.detail:
            face.panel(s, z-.2, w+.55, h+.62, STONE, out)
        face.panel(s, z, w, h, tint, out+.05)
    if m.detail:
        face.panel(s, z, .09, h-.05, FRAME, out+.09)
        face.panel(s, z+h*.6, w, .09, FRAME, out+.09)
        face.box(s, z-.22, w+.66, .3, .2, STONE, out+.05)


def pier(m, face, s, z, top, w=.95):
    face.box(s, z, w, .5, top-z, PIER, .02)
    if m.detail:
        face.box(s, z, w+.18, .62, .3, STONE, .04)
        face.box(s, top-.55, w+.3, .68, .5, STONE, .05)


def cornice(m, face, z, h, s0=0, s1=None):
    s1 = face.length if s1 is None else s1
    mid, w = (s0+s1)/2, s1-s0
    face.box(mid, z, w, .5, h*.5, STONE, .1)
    face.box(mid, z+h*.5, w+.35, 1.1, h*.5, STONE, .1)
    if m.detail:
        n = round(w/.72)
        for i in range(n):
            face.panel(s0+(i+.5)*w/n, z+h*.27, .3, h*.21, SHADE, .38)


def roofs(m):
    for k in (-1, 1):
        def face(*points):
            points = [(k*x, y, z) for x, y, z in points]
            points = points if k < 0 else points[::-1]
            for i in range(1, len(points)-1):
                m.tri(points[0], points[i], points[i+1], ROOF)
        # Share the shoulder vertex between planes so no light leaks at the joint.
        face((HALF, HALL_BACK, EAVE), (HALF, -19.8, EAVE), (INNER, -19.8, SHOULDER), (INNER, HALL_BACK, SHOULDER))
        face((INNER, HALL_BACK, SHOULDER), (INNER, -19.8, SHOULDER), (0, -19.8, RIDGE), (0, HALL_BACK, RIDGE))
        face((INNER, -19.8, SHOULDER), (INNER, PAVILION, SHOULDER), (0, PAVILION, RIDGE), (0, -19.8, RIDGE))
        face((HALF, -19.8, EAVE), (HALF, FRONT, EAVE), (INNER, -19.8, SHOULDER))
        face((HALF, FRONT, EAVE), (INNER, FRONT, EAVE), (INNER, -19.8, SHOULDER))
        # Pale metal copings run back along each side of the raised front.
        m.box(k*INNER, -25.2, SHOULDER-.1, .34, 9.6, .3, FLASHING, bottom=False)
    m.box(0, -18.6, RIDGE-.55, 1.7, 1.7, .85, FLASHING, bottom=False)


def front(m):
    face = m.wall((-HALF, FRONT), (HALF, FRONT))
    for k in (-1, 1):
        inside, outside = HALF+k*INNER, HALF+k*HALF
        lo, hi = min(inside, outside), max(inside, outside)
        middle = (lo+hi)/2
        face.box(middle, 0, hi-lo, .5, 1.55, BASE, .03)
        face.box(middle, 6.3, hi-lo, .55, .36, STONE, .04)
        for i, x in enumerate((9.05, 12.25, 15.45)):
            s, seed = HALF+k*x, i+(4 if k > 0 else 1)
            sash(m, face, s, 7.95 if i == 0 else 8.5, 1.05, 2.6 if i == 0 else 2.05, seed)
            sash(m, face, s, 11.75, 1.12, 2.15, seed+5, True)
        for x in (10.65, 13.85, 17.45):
            pier(m, face, HALF+k*x, 6.66, 14.35)
        sash(m, face, HALF+k*12.3, 4.55, 1.05, 1.1, 5+k, share=5)
        face.panel(HALF+k*12.3, .05, 1.65, 2.25, DOOR, .3)
        # Ticket windows, with blank panels above the counters.
        face.box(HALF+k*15.6, 0, 3.1, .6, 3.9, SHADE, .06)
        face.box(HALF+k*15.6, 3.9, 3.7, .95, .42, STONE, .12)
        face.panel(HALF+k*15.6, 1.05, 2.2, 1.6, warm("9f8d72") if k < 0 else PANE, .39)
        face.panel(HALF+k*15.6, 2.8, 2.3, .75, FRAME, .39)
        cornice(m, face, 14.35, 1.25, lo+(.12 if k > 0 else 0), hi-(0 if k > 0 else .12))

    # Raised temple front, with a plain base projecting below it.
    face = m.wall((-INNER, PAVILION), (INNER, PAVILION))
    mid = INNER
    face.box(mid, 0, 2*INNER+.2, .9, 9.0, BRICK, .1)
    face.box(mid, 0, 2*INNER+.35, 1.1, 1.55, BASE, .1)
    face.box(mid, 8.25, 2*INNER+.35, 1.1, 1.0, STONE, .12)
    face.box(mid, 9.25, 2*INNER+.65, 1.45, .28, STONE, .14)
    for i, x in enumerate((-5.1, 0, 5.1)):
        s = mid+x
        if m.detail:
            face.panel(s, 9.6, 3.0, 3.3, STONE, .05)
            face.panel(s, 12.9, 2.1, .65, STONE, .05)
        face.panel(s, 9.6, 1.8, 3.35, INFILL, .1)
        face.box(s, 13.85, 4.1, .4, .25, STONE, .03)
        sash(m, face, s, 14.3, 1.65, 3.85, i+2, True, share=5)
        if m.detail:
            for z in (15.4, 17.05):
                face.panel(s, z, 1.65, .1, FRAME, .16)
    for x in (-7.52, -2.55, 2.55, 7.52):
        pier(m, face, mid+x, 9.53, 19.35, 1.04)
        if m.detail:
            for u in (-.27, .27):
                face.panel(mid+x+u, 14.3, .13, 4.3, BRICK, .3)
                face.box(mid+x+u*1.7, 18.88, .32, .82, .34, STONE, .08)
    face.box(mid, 19.35, 2*INNER+.3, .8, .75, STONE, .1)
    face.box(mid, 20.1, 2*INNER+.2, .7, .5, SHADE, .1)
    face.box(mid, 20.6, 2*INNER+1.3, 1.6, .7, STONE, .1)
    if m.detail:
        for i in range(25):
            face.box((i+.5)*2*INNER/25, 20.18, .3, .45, .34, STONE, .55)

    # Open pediment: recessed plain field and two raking cornices.
    y = PAVILION
    m.tri((-7.4, y-.04, 21.3), (7.4, y-.04, 21.3), (0, y-.04, 25.55), TYMPANUM)
    for k in (-1, 1):
        band = [(k*8.7, 21.3), (k*7.0, 21.3), (0, 25.35), (0, 26.35)]
        slab(m, band if k < 0 else band[::-1], y-.8, y+.35, STONE)
        if m.detail:
            for i in range(10):
                t = (i+.7)/10.6
                x, z = k*7.0*(1-t), 21.3+4.05*t
                m.box(x, y-.42, z-.26, .3, .5, .3, SHADE)

    # Three red doorways inside a shallow stone portal.
    y = PAVILION-.55
    entry = m.wall((-6, y), (6, y))
    entry.box(6, 0, 10.7, .3, 5.55, SHADE, .05)
    entry.box(6, 5.55, 11.5, .9, .5, STONE, .15)
    for x in (-2.95, 0, 2.95):
        entry.panel(6+x, .1, 2.0, 2.65, DOOR, .24)
        entry.panel(6+x, 2.95, 2.0, 1.4, warm("a88756"), .24)
        if m.detail:
            entry.panel(6+x, .1, .07, 2.65, FRAME, .28)
            for u in (-.5, .5):
                entry.panel(6+x+u, 1.55, .5, .72, warm("8d7756"), .28)
                a, b = entry.pt(6+x+u-.5, 2.95, .28), entry.pt(6+x+u+.5, 4.35, .28)
                c, d = entry.pt(6+x+u+.5, 2.95, .28), entry.pt(6+x+u-.5, 4.35, .28)
                m.wire(a, b, .035, FRAME)
                m.wire(c, d, .035, FRAME)
    for x in (-4.45, -1.475, 1.475, 4.45):
        entry.box(6+x, 0, .62, .5, 4.75, STONE, .16)

    # The hanging marquee keeps its shape, with both faces left blank.
    m.box(0, y-1.75, 5.75, .32, 2.35, 2.55, metal("2c2527"))
    for z in (5.66, 8.3):
        m.box(0, y-1.75, z, .42, 2.45, .1, NEON)
    for u in (-2.93, -.57):
        m.box(0, y+u, 5.76, .42, .1, 2.54, NEON)
    m.wire((0, y-2.7, 8.4), (0, y+.2, 10.7), .04, FRAME)
    m.light(0, y-1.7, 5.4, 6.5, "ff7a69")
    for x in (-13, 13):
        m.light(x, FRONT-1.1, 6.6, 6.5, "ffc787")
    for x in (-5, 5):
        m.light(x, PAVILION-1.4, 10.2, 7.5, "ffc787")


def sides(m):
    """Long brick flanks. s runs from the Shuter corner toward the addition."""
    for k in (-1, 1):
        face = (m.wall((-HALF, HALL_BACK), (-HALF, FRONT)) if k < 0
                else m.wall((HALF, FRONT), (HALF, HALL_BACK)))
        n = face.length
        def at(d): return n-d if k < 0 else d
        face.box(n/2, 0, n, .5, 1.55, BASE, .03)
        face.box(at(4.5), 6.3, 9, .55, .36, STONE, .04)
        cornice(m, face, 14.35, 1.25)
        for d in (.5, 8.45):
            pier(m, face, at(d), 6.66, 14.35)
        for u in (-.72, .72):
            sash(m, face, at(3.7+u), 11.75, .9, 2.1, 3+k, True)
        sash(m, face, at(3.7), 8.4, 1.05, 2.0, 7+k)
        sash(m, face, at(3.7), 4.6, 1.05, 1.15, 9+k)
        face.box(at(5.8), 0, 2.4, .6, 3.0, STONE, .1)
        face.panel(at(5.8), .1, 1.35, 2.3, FRAME, .43)
        for i, d in enumerate((12.4, 17.1, 21.8, 26.5, 31.2, 35.9)):
            for u in (-.8, .8):
                seed = i*3+(k > 0)*2+(u > 0)
                sash(m, face, at(d+u), 2.55, 1.0, 2.7, seed+2, share=3)
                sash(m, face, at(d+u), 7.75, 1.0, 2.35, seed+4, share=3)
                if m.detail:
                    sash(m, face, at(d+u), 11.75, 1.0, 2.0, seed+7, True, share=3)
            if m.detail:
                face.box(at(d+2.35), 1.55, .7, .4, 12.8, PIER, .02)


def passerelle(m, k):
    """Two glazed galleries hung outside the brick wall."""
    x0, x1 = k*18.35, k*20.95
    xm, w = (x0+x1)/2, 2.6
    y0, y1 = -20.6, 20.5
    ym, d = (y0+y1)/2, y1-y0
    m.box(xm, ym, 6.6, w, d, .38, SLAB)
    m.box(xm, ym, 10.75, w, d, .5, SLAB)
    m.box(xm, ym, 14.55, w, d, .4, SLAB, top=DECK)
    outer = m.wall((x1, y1), (x1, y0)) if k < 0 else m.wall((x1, y0), (x1, y1))
    outer.panel(d/2, 6.98, d, 8.52, CLEAR, .02)
    for y, a, b in ((y0, x0, x1), (y1, x1, x0)):
        end = m.wall((min(a, b), y), (max(a, b), y)) if y == y0 else m.wall((max(a, b), y), (min(a, b), y))
        end.panel(w/2, 6.98, w, 8.52, CLEAR, .02)
    # Slender continuous coves at both gallery ceilings, visible from the street.
    for z in (10.55, 14.35):
        outer.panel(d/2, z-.1, d-.6, .2, GLOW, .07)
    n = 27 if m.detail else 9
    for i in range(n+1):
        outer.box(i*d/n, 6.6, .09, .16, 8.9, FRAME, .04)
    for z in (6.6, 10.85, 15.38):
        outer.box(d/2, z, d, .16, .14, FRAME, .06)
    if m.detail:
        for z in (8.1, 12.3):
            outer.box(d/2, z, d, .1, .06, FRAME, .05)
        for i in range(9):
            m.box(k*19.9, y0+2.5+i*4.5, 14.95, .5, .5, .3, SLAB, bottom=False)
    for y in (-13, 0, 13):
        m.light(k*20.2, y, 6.2, 7, "ffd09a")
    if k < 0:
        # Maintenance davits visible above the Victoria Street galleries.
        for y in (-3.5, 2.6):
            m.beam((-19.2, y, 14.95), (-19.2, y, 17.6), .11, FLASHING, 5)
            m.beam((-19.2, y, 17.6), (-20.9, y-.9, 19.5), .09, FLASHING, 5)


def addition(m):
    """Seven storeys clad in folded dark metal, open to a lane at grade."""
    m.box(-6.6, 13.8, 0, 22.8, 7.2, 6.6, WOOD, top=False, bottom=False)
    m.box(11.4, 15.55, 0, 13.2, 10.7, 6.6, PANEL, top=False, bottom=False)
    for x in (-16.6, -7.2, 2.4, 11.8, 16.6):
        m.box(x, 29.8, 0, .9, .9, 5.2, SHADE, top=False, bottom=False)
    m.box(.05, 24.65, 5.2, 33.9, 11.3, 10.7, PANEL, top=False)
    m.box(-.15, 14.6, 6.6, 36.3, 8.8, 9.3, PANEL, top=False)
    m.box(0, 20.3, 15.9, 36, 20.2, 20.5, CLAD, top=PANEL)
    top = [(-18, 10.2), (18, 10.2), (18, 19.7), (12, 19.7), (12, 30.4), (-18, 30.4)]
    m.prism(top, 36.4, 48.1, CLAD, cap=False)
    # Planted roof recessed behind a thin parapet.
    inner = [(-17.6, 10.6), (17.6, 10.6), (17.6, 19.3), (11.6, 19.3), (11.6, 30), (-17.6, 30)]
    m.cap(top, 48.1, PANEL, holes=[inner[::-1]])
    m.sides(inner[::-1], 47.3, inner[::-1], 48.1, DECK)
    m.cap(inner, 47.3, DECK)
    m.box(4.0, 14.2, 47.3, 25.4, 5.5, .12, GREEN, bottom=False)
    m.box(-13.2, 13.0, 47.3, 7.0, 3.4, .12, GREEN, bottom=False)
    m.box(1.6, 25.9, 47.3, 17.6, 5.0, .12, GREEN, bottom=False)
    m.box(-2, 20.3, 47.3, 26, .4, .75, PANEL, bottom=False)
    m.box(-6.1, 13.7, 47.42, 4.7, 3.7, .65, FLASHING, bottom=False)
    m.box(-9.3, 12.9, 47.42, 1.8, 3.0, .5, PANE, bottom=False)
    m.box(-13.6, 21.6, 47.3, 4.3, 1.9, .78, FLASHING, bottom=False)
    m.box(-16.3, 21.4, 47.3, 1.5, 4.2, .6, PANE, bottom=False)

    # Suspended block over the back of the hall roof.
    m.box(9.4, 7.7, 28.6, 15.2, 5.0, 9.7, PANEL, top=DECK)
    box = m.wall((1.8, 5.2), (17, 5.2))
    for i in range(5):
        box.panel(1.75+i*2.92, 29.5, 2.65, 7.6, warm("7f8176") if i in (0, 3) else BLUE, .05)
    side = m.wall((1.8, 10.2), (1.8, 5.2))
    side.panel(2.5, 29.5, 4.1, 7.6, warm("7f8176"), .05)

    north = m.wall((-18, 10.2), (18, 10.2))
    east = m.wall((-18, 30.4), (-18, 10.2))
    south = m.wall((18, 30.4), (-18, 30.4))
    west = m.wall((18, 10.2), (18, 30.4))
    north.panel(12, 24.2, 1.1, 10.5, warm("8a8b80"), .07)
    east.panel(18, 16.6, .85, 24.4, warm("8a8b80"), .07)
    # Glazed music rooms at the south end of the Victoria frontage.
    east.panel(4.5, 16.4, 8.3, 26.6, PANEL, .05)
    for r in range(6):
        for i in range(4):
            on = r == 3 or (r, i) in ((0, 2), (1, 0), (4, 3))
            east.panel(1.45+i*2.03, 16.7+r*4.35, 1.86, 3.95, warm("76817f") if on else BLUE, .1)
    east.panel(10.6, 16.4, 3.4, 31.4, PANEL, .06)
    low = m.wall((-16.9, 30.3), (-16.9, 19.1))
    for i in range(5):
        low.panel(1.2+i*2.15, 7.1, 1.95, 7.9, warm("7b7567") if i == 1 else PANE, .06)
    for i in range(6):
        west.panel(11.3+i*1.45, 17.6, 1.3, 7.4, warm("7f8176") if i in (1, 4) else BLUE, .07)
    for z in (20, 26, 32, 38):
        south.panel(27+(z % 4), z, 1.7, 2.7, warm("7f8176") if z == 26 else PANE, .06)
    if m.detail:
        def pleat(wall, first, last, step, z=16, h=32, skip=()):
            s = first
            while s <= last:
                if not any(a < s < b for a, b in skip):
                    wall.box(s, z, .2, .3, h, FIN, .1)
                s += step
        pleat(north, .5, 35.6, .9, 26.2, 21.9, [(11.2, 12.8)])
        pleat(east, 12.6, 20, .62, skip=[(17.4, 18.6)])
        pleat(west, .5, 9.4, .9)
        pleat(south, 6.6, 35.5, 1.3, 16, 32, [(25.8, 31)])
        for z in range(21, 48, 4):
            east.panel(10.6, z, 3.4, .07, FIN, .1)
        # Lobby slit, blank notice panel and a yellowish service door in the lane.
        lobby = m.wall((-18, 17.4), (-18, 10.2))
        lobby.panel(3.6, .5, .5, 5.2, warm("a98b62"), .06)
        lobby.panel(5.8, 2.7, 1.9, 2.0, FRAME, .12)
        for i in range(14):
            if i not in (6, 7):
                lobby.panel(.3+i*.51, .1, .08, 6.3, metal("6f402b"), .05)
        # Street stairs along the old brick wall.
        for y, run in ((-14.3, 1), (-3.2, -1)):
            m.box(-18.95, y, 0, 1.3, 2.4, 1.5, SHADE, bottom=False)
            for i in range(7):
                m.box(-18.95, y+run*(1.35+i*.31), 0, 1.3, .31, 1.3-i*.18, SHADE, bottom=False)
            m.rail([(-19.55, y-1.2, 2.5), (-19.55, y+run*1.2, 2.5), (-19.55, y+run*3.4, 1.2)], .035, FLASHING, 4)
    for y in (21.5, 27):
        m.light(-15.5, y, 4.6, 6.5, "ffd6a4")


def build(m):
    m.box(0, -.15, 0, 37, 61.7, .03, ashlar("a09a92"), bottom=False)
    m.prism([(-HALF, FRONT), (HALF, FRONT), (HALF, HALL_BACK), (-HALF, HALL_BACK)], 0, EAVE, BRICK, cap=False)
    m.prism([(-INNER, PAVILION), (INNER, PAVILION), (INNER, -19.8), (-INNER, -19.8)], 0, SHOULDER, BRICK, cap=False)
    front(m)
    sides(m)
    roofs(m)
    passerelle(m, -1)
    passerelle(m, 1)
    addition(m)
