"""86-92 Bedford Street. A tawny brick infill, an arcaded Kingston Street
corner and the cleared lot beside them. Local axes run east and north."""
from math import cos, pi
from art import along, brick, edges, glass, metal, warm

CORNER = [(-.15, -8.19), (14.01, -8.75), (18.89, -2.35), (7.29, 6.57), (3.57, 2.01), (5.93, .29)]
INFILL = [(-6.51, -6.55), (-.15, -8.19), (5.93, .29), (2.21, 3.05), (3.09, 4.33), (1.61, 5.45)]
LOT = [(-17.7, -1.4), (-10.5, -5.05), (-6.72, -6.4), (1.3, 5.4), (-3.4, 7.8), (-3.45, 9.1),
       (-2.95, 10.45), (-1.75, 11.95), (-5.45, 14.6)]
PLACE = dict(name="86–92 Bedford Street", group="building", at=[-71.0595991, 42.3534572], angle=0,
             view=[4, -2, 8.5, 19.75, 43, -14], anchor=[4, -2, 23], detail=26,
             replace=[[(-17.8, -1.4), (-6.5, -6.6), (13.9, -8.6), (18.7, -2.4), (7.3, 6.4),
                       (3.1, 4.3), (-5.4, 14.7)]])

RED, TAWNY, PARTY = brick("ad6a54"), brick("c08a66"), brick("9c6b58")
STONE, SAND, COPING = "d6c8b0", "a5614c", "d9d6cc"
IRON, FRAME, ROOF = "343c3e", "46494a", "666d70"
PANE, SHOP = glass("50646e"), glass("3f5157")
GLOW, SHOPGLOW = warm("5a666a"), warm("66645c")


def opening(m, w, s, z, width, h, rise, lit, trim, sash=1):
    """A window with an arched head. The spandrels stay part of the wall."""
    n = 6 if m.detail else 3

    def head(half, top, out, tint):
        flat = top - rise
        w.panel(s, z, 2*half, flat-z, tint, out)
        if rise:
            pts = [w.pt(s+half*cos(pi*i/n), flat+rise*(1-cos(pi*i/n)**2)**.5, out) for i in range(n+1)]
            for a, b in zip(pts, pts[1:]):
                m.tri(w.pt(s, flat, out), a, b, tint)
    if m.detail:
        head(width/2+.16, z+h+.17, .035, trim)
        w.box(s, z-.2, width+.4, .24, .2, trim, .07)
    head(width/2, z+h, .075, GLOW if lit else PANE)
    if m.detail:
        w.panel(s, z+(h-rise)*.52, width, .09, FRAME, .11)
        for i in range(1, sash):
            w.panel(s-width/2+width*i/sash, z, .1, h-rise*.3, FRAME, .11)


def shop(m, w, bays, z, h, lit):
    for i, (s, width) in enumerate(bays):
        w.panel(s, z, width, h, SHOPGLOW if i in lit else SHOP, .16)
        if m.detail:
            w.panel(s, z+h*.72, width, .1, IRON, .2)
            if width > 1.5:
                w.panel(s, z, .09, h, IRON, .2)


def corner(m):
    m.prism(CORNER, -.5, 19.7, RED, ROOF)
    bedford, kingston, north, court, back, party = m.walls(CORNER)
    # Tall and narrow in a 3-1-3 rhythm on Bedford, broad on Kingston.
    left = [1.15, 2.62, 4.09, 7.08, 10.07, 11.54, 13.01]
    faces = [(bedford, [(s, 1.0) for s in left], 1), (kingston, [(1.0, 1.05), (3.55, 2.05), (6.3, 2.05)], 2)]
    for f, (w, bays, sash) in enumerate(faces):
        mid = w.length/2
        w.box(mid, 0, w.length, .24, 3.62, IRON, .03)
        w.box(mid, 3.62, w.length+.2, .62, .55, IRON, .16)
        w.box(mid, 7.96, w.length+.16, .4, .34, STONE, .1)
        w.box(mid, 15.45, w.length+.12, .3, .26, STONE, .07)
        w.box(mid, 19.05, w.length+.3, .62, .42, STONE, .2)
        w.box(mid, 19.47, w.length+.1, .4, .73, RED, -.1, STONE)
        shops = [(1.35, 1.9), (3.8, 2.1), (7.08, 1.15), (10.1, 2.1), (12.7, 1.8)] if f == 0 else \
                [(1.1, 1.2), (3.55, 2.2), (6.3, 2.2)]
        shop(m, w, shops, .55, 2.85, (1, 3) if f == 0 else (1,))
        # The second floor has square-headed display windows.
        wide = [(2.62, 3.95), (7.08, 1.3), (11.54, 3.95)] if f == 0 else [(1.0, 1.1), (4.92, 4.9)]
        for i, (s, width) in enumerate(wide):
            n = max(1, round(width/1.3))
            opening(m, w, s, 4.72, width, 2.75, 0, False, STONE, n)
            if (f, i) in ((0, 0), (1, 1)):
                w.panel(s-width/2+width*(i+.5)/n, 4.72, width/n-.12, 2.75, GLOW, .09)
        for floor, (z, h) in enumerate([(8.85, 2.55), (12.3, 2.5), (16.0, 2.3)]):
            for i, (s, width) in enumerate(bays):
                rise = width/2 if sash == 1 or i == 0 else .34
                lit = (f, floor, i) in ((0, 0, 1), (0, 1, 5), (0, 2, 2), (0, 2, 3), (1, 1, 2), (1, 2, 0))
                opening(m, w, s, z, width, h, rise, lit, STONE, 1 if i == 0 else sash)
        if m.detail:
            n = round(w.length/.62)
            for i in range(n):
                w.box((i+.5)*w.length/n, 18.72, .24, .3, .33, RED, .13)
            for s in (.22, w.length-.22):
                w.box(s, 4.17, .4, .16, 14.5, RED, .06)
    for w in (north, back):
        w.box(w.length/2, 19.7, w.length, .3, .5, PARTY, -.15, COPING)
    for w, places in ((court, (1.6, 4.1)), (back, (1.45,))):
        for floor in range(5):
            for i, s in enumerate(places):
                w.panel(s, 1.5+floor*3.65, 1.0, 1.75, GLOW if (floor*2+i) % 7 == 3 else PANE, .05)


def infill(m):
    m.prism(INFILL, -.5, 18.5, TAWNY, ROOF)
    front, party, a, b, c, west = m.walls(INFILL)
    mid = front.length/2
    front.box(mid, 0, front.length, .16, 3.95, IRON, .02)
    # Broad display bay beside the doorway, between rounded brick piers.
    shop(m, front, [(2.25, 2.75), (5.05, 1.7)], .75, 2.55, (0,))
    for s in (.36, 3.93, front.length-.36):
        front.box(s, 0, .56, .5, 3.25, TAWNY, .1)
        front.box(s, 3.25, .68, .62, .42, SAND, .12)
    front.box(mid, 3.62, front.length-.1, .55, .72, IRON, .26)
    front.box(mid, 4.34, front.length, .36, .3, SAND, .08)
    for floor in range(4):
        z = 5.2+floor*3.3
        for bay, (s, width) in enumerate([(2.02, 2.55), (4.95, 2.1)]):
            lit = (floor*3+bay*2) % 7 == 3
            front.panel(s, z, width, 2.1, GLOW if lit else PANE, .06)
            if m.detail:
                front.box(s, z-.24, width+.3, .3, .24, SAND, .08)
                front.box(s, z+2.1, width+.3, .24, .34, SAND, .06)
                for i in (1, 2):
                    front.panel(s-width/2+width*i/3, z, .13, 2.1, COPING, .1)
                front.panel(s, z+1.12, width, .09, COPING, .1)
    if m.detail:
        for s in (.3, 3.55, front.length-.3):
            front.box(s, 4.64, .46, .2, 12.9, TAWNY, .06)
    front.box(mid, 17.6, front.length+.05, .5, .38, SAND, .14)
    front.box(mid, 17.98, front.length, .36, .95, TAWNY, -.08, COPING)
    # The bare side wall stands above the roof beside the cleared lot.
    west.box(west.length/2-.12, 18.5, west.length-.24, .48, 2.2, PARTY, -.24, COPING)
    west.panel(west.length/2, .1, west.length-.02, 18.3, PARTY, .025)
    if m.detail:
        for s in (3.4, 8.6):
            west.panel(s, .1, .6, 18.3, brick("8b5e4e"), .05)
        for floor in range(4):
            west.panel(west.length/2, 4.4+floor*3.4, west.length-.4, .13, "b99a83", .075)
    for floor in range(5):
        c.panel(c.length/2, 1.4+floor*3.4, .85, 1.7, GLOW if floor == 2 else PANE, .05)


def roofs(m):
    # Two measured bulkheads, then smaller fittings seen from overhead.
    high = [(3.33, -7.83), (4.61, -6.07), (2.49, -4.51), (1.21, -6.31)]
    m.prism(high, 18.5, 22.0, metal("8d9594"), "a5aaa7")
    m.prism([(4.61, -6.07), (7.21, -2.47), (5.97, -1.55), (3.37, -5.15)], 18.5, 20.6, "a7aaa5", "b9bab4")
    turn = -.655
    m.box(11.3, .5, 19.7, 3.45, 3.3, 1.15, "a9a49a", turn, COPING, False)
    if m.detail:
        m.box(12.55, 2.45, 19.7, 1.7, 1.55, 2.25, "bdb9af", turn, COPING, False)
        m.box(2.2, 1.5, 18.5, 3.0, .85, .42, COPING, turn, glass("6f858c"), False)
        m.column(-1.2, -3.7, 18.5, .34, .85, metal("c5c9c6"), 8)
        for x, y in ((14.6, -.9), (15.9, -1.3), (9.7, 2.8)):
            m.column(x, y, 19.7, .3, .75, metal("c5c9c6"), 8)
        for ring, z in ((CORNER, 19.72), (INFILL, 18.52)):
            a, b = ring[1] if ring is CORNER else ring[0], ring[-2]
            m.beam((*along(a, b, .12), z), (*along(a, b, .88), z), .035, "7b8284", 4)


def lot(m):
    with m.drape():
        m.cap(LOT, .24, "8f897d")
        if m.detail:
            for x, y, w, d in ((-4.9, 5.3, 8.6, 2.2), (-6.7, 2.5, 8.8, 1.9), (-8.9, -.4, 9, .4)):
                m.box(x, y, .24, w, d, .14, "bdb29d", -.53, bottom=False)
            for a, b in list(edges(LOT))[:2]:
                w = m.wall(a, b)
                w.box(w.length/2, .05, w.length-.1, .1, 2.0, "78877d", -.1)


def build(m):
    corner(m)
    infill(m)
    roofs(m)
    lot(m)
