"""Starr Building (McGarrah Jessee), with the Buttrey Building and Fifth Street rooms."""
from art import (ashlar, brick, glass, lit, metal, pavers,
                 standing_seam, turf, warm)

PLACE = {'name': 'Starr Building',
 'at': [-97.743958, 30.2678891],
 'angle': -17.7,
 'group': 'building',
 'order': 72,
 'view': [-2, 25, 9, 19.0, 53, 194],
 'detail': 60,
 'replace': [[0, 0, 4, 4]],
 'anchor': [-8, 30, 22.6]}

BASE = -3
ORANGE = brick("b96f49")
RED = brick("a9573f")
BUFF = ashlar("d0b58b")
PALE = "d9d3c6"
SILVER = metal("c3cac8")
DARK = glass("53676d")
ROOM = warm("6f756b")
WHITE = "ece9e0"


def block(m, x0, x1, y0, y1, z, top, paint, cap=None):
    m.prism([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], z, top, paint, cap)


def curb(m, x0, x1, y0, y1, z, h, paint, t=.32, sides="NESW"):
    """Raised roof edge, butted at the corners."""
    x, y, w, d = (x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0
    if "N" in sides: m.box(x, y1-t/2, z, w, t, h, paint, bottom=False)
    if "S" in sides: m.box(x, y0+t/2, z, w, t, h, paint, bottom=False)
    if "W" in sides: m.box(x0+t/2, y, z, t, d-2*t, h, paint, bottom=False)
    if "E" in sides: m.box(x1-t/2, y, z, t, d-2*t, h, paint, bottom=False)


def railing(m, path, z, h=1.05, tint="f1f0e9", rows=4):
    """White pipe guard around the terraces."""
    if not m.detail:
        return
    for a, b in zip(path, path[1:]):
        w = m.wall(a, b)
        for i in range(rows):
            m.beam(w.pt(0, z+h*(i+1)/rows), w.pt(w.length, z+h*(i+1)/rows), .035, tint, 3)
        n = max(1, round(w.length/1.9))
        for i in range(n+1):
            m.beam(w.pt(w.length*i/n, z), w.pt(w.length*i/n, z+h), .045, tint, 3)


def curtain_wall(m):
    """Twenty bays on Sixth: a tall lobby, two office floors, two louvred parking floors."""
    f = m.wall((7.45, 39.6), (-23.45, 39.6))
    n, step, c = 20, f.length/20, f.length/2
    spandrel = metal("7f9094")
    frame = metal("bcc6c3")
    # Bands own the full width. Every occupied room is an individual pane.
    for z, h in ((4.9, 1.1), (8.1, 1), (11.3, 1.2), (14.4, 1.2), (17.9, 1.4)):
        f.panel(c, z, f.length, h, spandrel, .05)
    for z, h in ((6, 2.1), (9.1, 2.2), (12.5, 1.9), (15.6, 2.3)):
        f.panel(c, z, f.length, h, DARK, .05)
    # The banking hall interrupts the floor edge behind six central bays.
    f.panel(c, 8.1, step*6, 1, DARK, .08)
    for j in (8, 9, 10, 11):
        f.panel((j+.5)*step, 6.05, step-.2, 5.2, warm("a08a68"), .11)
    for z, h, rooms in ((6, 2.1, (1, 4, 5, 15, 18)), (9.1, 2.2, (0, 3, 14, 17)),
                        (12.5, 1.9, (19,)), (15.6, 2.3, (0,))):
        for j in rooms:
            f.panel((j+.5)*step, z+.08, step-.2, h-.16, ROOM, .1)
    # Louvres screen all but the outer pairs of bays on the parking floors.
    for z, h, k in ((12.5, 1.9, 5), (15.6, 2.3, 6)):
        f.panel(c, z, step*16, h, "87908d", .1)
        if m.detail:
            for i in range(k):
                f.panel(c, z+(i+.32)*h/k, step*16, h/k*.45, "bdc3bd", .15)
    for j in range(n+1):
        if m.detail:
            f.box(j*step, 4.9, .1, .24, 14.4, frame, .12)
        elif j % 2 == 0:
            f.panel(j*step, 4.9, .12, 14.4, frame, .17)
    if m.detail:
        for z in (6, 8.1, 9.1, 11.3, 12.5, 14.4, 15.6, 17.9):
            f.panel(c, z-.04, f.length, .09, frame, .13)
        for z in (7.35, 10.45):
            f.panel(c, z, f.length, .06, frame, .13)
    # Brick end walls and roof slab make one projecting frame.
    for x in (-23.725, 7.725):
        m.box(x, 40.02, BASE, .55, .84, 23.4, ORANGE)
    f.box(c, 19.3, f.length, .84, 1.1, "d8d6cb", .42)
    # Ground floor, steel piers and the deeper canopy over the escalator lobby.
    f.panel(c, 1.05, f.length, 3.5, glass("4d6166"), .05)
    for j in (2, 5, 15, 17):
        f.panel((j+.5)*step, 1.35, step-.16, 2.55, ROOM, .09)
    for j in (0, 2, 7, 13, 18, 20):
        f.box(min(max(j*step, .3), f.length-.3), .3, .6, .3, 4.3, SILVER, .15)
    if m.detail:
        for j in range(n+1):
            f.panel(j*step, 1.05, .08, 3.5, frame, .12)
        f.panel(c, 3.95, f.length, .1, frame, .12)
    f.box(c, 4.6, f.length+1.1, 2.5, .3, "d9dad2", 1.25)
    f.box(c, 4.42, step*7.2, 3.1, .56, "c9cdc8", 1.55)
    # Red portal framing the stairs, with a lit ceiling behind.
    f.panel(c, 1.05, 6.6, 3.2, "c9382d", .16)
    f.panel(c, 1.35, 5.2, 2.45, warm("d9c5a4"), .2)
    if m.detail:
        for x in (-1.3, 0, 1.3):
            f.panel(c+x, 1.35, .09, 2.45, SILVER, .25)
        m.light(*f.pt(c, 2.4, 1.5), 2.6, "ffd29a")


def colorado(m):
    """Orange brick wall with a loose scatter of new openings, then the ramp house."""
    f = m.wall((-24, 39.6), (-24, -9.5))
    reveal = "7a4630"
    # Position from Sixth, sill, width, height and occupancy.
    for s, z, w, h, on in ((2.7, 5.9, 2.5, 5.2, 0), (7.3, 9.2, 1.5, 2.2, 1),
                           (10.2, 6.1, 3.2, 1.8, 0), (21.8, 6, 1.6, 2.3, 1),
                           (25.6, 9.4, 4.1, 1.7, 0), (30.2, 6.3, 2.8, 2.2, 0),
                           (35.1, 9.1, 1.6, 2.4, 0), (39.6, 6.1, 3.6, 1.6, 1),
                           (44.7, 9.2, 2.2, 2.1, 0)):
        f.panel(s, z-.12, w+.24, h+.24, reveal, .04)
        f.panel(s, z, w, h, ROOM if on else DARK, .08)
        if m.detail and w > 2:
            f.panel(s, z, .08, h, SILVER, .12)
    # The largest opening is a sheltered outdoor room.
    f.panel(16, 8.9, 6.4, 3.1, "5a4a3d", .04)
    f.panel(16, 9.05, 6.1, 2.6, "3d4140", .07)
    f.panel(16.9, 9.1, 1.6, 2.2, warm("a2805b"), .1)
    f.box(16, 8.7, 6.6, .5, .2, SILVER, .2)
    if m.detail:
        railing(m, [f.xy(12.9, .36), f.xy(19.1, .36)], 8.9, rows=3)
    # Small street-level windows, leaving the wall mainly solid.
    for s, w in ((3.2, 4.4), (12.5, 3), (33.5, 3)):
        f.panel(s, 1.3, w, 2.4, DARK, .07)
        if m.detail:
            f.box(s, 3.85, w+.5, .9, .14, SILVER, .45)
    f.panel(f.length/2, 20.2, f.length, .2, PALE, .05)
    # Garage portals lead to the pair of internal ramps.
    r = m.wall((-24.2, -9.5), (-24.2, -28.8))
    r.panel(r.length/2, BASE, r.length, 25.73, PALE, .02)
    for s in (5.1, 13):
        r.panel(s, -.1, 6.1, 3.7, "8b8b83", .05)
        r.panel(s, -.1, 5.4, 3.3, "303638", .09)
        r.panel(s, 2.75, 2.2, .12, lit("ffd39a"), .13)
    r.panel(r.length/2, 22.35, r.length, .65, "eeebe1", .06)
    if m.detail:
        for z in (6.2, 10.4, 14.6, 18.8):
            r.panel(r.length/2, z, r.length, .1, "c2beb3", .04)


def parking(m):
    """Open top deck, marked on both sides of a central aisle."""
    curb(m, -24, 8, -9.5, 39.6, 19.55, .85, ORANGE, sides="WE")
    if not m.detail:
        return
    paint = "e5e2d4"
    for i in range(13):
        y = -5.5+i*3.4
        for x in (-20.9, 4.8):
            m.box(x, y, 19.55, 5.2, .12, .035, paint, bottom=False)
    for y in range(-3, 38, 7):
        for x in (-17.8, 1.7):
            m.column(x, y, 19.55, .15, 1.15, "e2bd45", 6)
    for x, y, tint in ((-20.8, 34.8, "bfcbd0"), (-20.8, 17.9, "687278"), (-20.8, 11, "9d3632"),
                       (-20.8, 4.4, "e8e8e2"), (4.7, 28.1, "dfe2df"), (4.7, 14.5, "e6e4dc"),
                       (4.7, 7.7, "52636a"), (4.7, .9, "3e5d83")):
        m.box(x, y, 19.8, 4.4, 1.75, .65, tint)
        m.box(x-.1, y, 20.45, 2.4, 1.5, .5, "4a565b", top=tint, bottom=False)
    m.box(-18.5, 30, 19.95, 2.3, 5, 2.7, "f0eee7")


def buttrey(m):
    """Red corner mass, limestone window bands and a canted glass canopy."""
    block(m, 8, 25.1, -2, 39.6, BASE, 14.2, "d8cfba", "e6e4dc")
    f = m.wall((25.1, 39.6), (8, 39.6))
    # Red brick occupies the alley end. Paired sashes line the rest.
    f.box(2.95, BASE, 5.9, .5, 18.1, RED, .1)
    f.box(11.5, 4.9, 11.2, .4, 10.05, BUFF, .1)
    if m.detail:
        for z in (5.8, 9.45, 13.3, 14.1):
            f.panel(11.5, z, 11.2, .09, "ab9168", .32)
    for k, z in enumerate((6.5, 10.3)):
        f.panel(11.5, z, 10.8, 2.6, "7b4b3b", .32)
        for j in range(5):
            for side in (-1, 1):
                s = 6.1+(j+.5)*2.16+side*.5
                on = (j, k, side) in ((1, 0, 1), (3, 1, -1), (4, 0, -1))
                f.panel(s, z+.12, .84, 2.36, ROOM if on else DARK, .36)
                if m.detail:
                    f.panel(s, z+1.24, .84, .08, "343d3d", .4)
    f.panel(8.7, .9, 16.6, 3.75, "425852", .37)
    for j in range(8):
        f.panel(1.65+j*2.03, 1.15, 1.8, 3.25, ROOM if j in (2, 5) else glass("607b75"), .41)
    # The canopy starts as a sliver at the alley and swells toward the Starr entrance.
    edge = [(25, 40), (20, 40.65), (15, 41.35), (11, 41.95), (9.4, 41.75),
            (8.5, 41.1), (8.2, 40)]
    m.prism(edge, 5.05, 5.25, "d4dad6", "aebfbd", bottom=True)
    if m.detail:
        m.rail([(*p, 5.15) for p in edge], .1, "f0f0ea", 4)
    # Older arched windows survive on the pale alley wall.
    e = m.wall((25.1, -2), (25.1, 39.6))
    for k, z in enumerate((6.2, 10.1)):
        for j in range(10):
            s = 3+j*3.75
            pane = ROOM if (j, k) in ((2, 0), (5, 1), (8, 0)) else DARK
            if m.detail:
                e.arch(s, z-.08, 1.6, 2.36, "a28461", .04, 5)
                e.arch(s, z, 1.3, 2.15, pane, .08, 5)
            else:
                e.panel(s, z, 1.3, 2.1, pane, .06)
    curb(m, 8.3, 25.1, -2, 39.4, 14.2, .45, WHITE, sides="E")
    # Lift house, ramped deck, lawn and packaged cooling equipment.
    block(m, 8, 12.3, 25, 33.4, 14.2, 20.1, "e5e1d7", WHITE)
    block(m, 16.2, 24.7, 26, 39.1, 14.7, 15.6, WHITE, turf("4f9244"))
    m.quad((12.4, 37.5, 14.75), (16.2, 37.5, 15.58), (16.2, 39.1, 15.58), (12.4, 39.1, 14.75), PALE)
    railing(m, [(16.3, 26.1), (24.6, 26.1), (24.6, 39), (16.3, 39), (16.3, 26.1)], 15.6)
    m.box(12.9, 14, 15.2, 3.4, 5, 4.7, "b2b9b6")
    m.box(15.1, 5.6, 14.6, 5.8, 2.6, 2.5, "e0dac8")
    if m.detail:
        for y in (12.8, 15.2):
            m.column(12.9, y, 19.9, 1.03, .22, "e2e2db", 14, cap="384449")
            m.column(12.9, y, 20.12, .22, .1, "a7b0ae", 6)
        for x, y in ((18.2, 33), (21, 31.4), (22.4, 35.6), (19.6, 36.8)):
            m.box(x, y, 15.62, 1.1, .8, .42, "ebe3ce")
        for i in range(5):
            m.box(9.5+i*3, 21.4, 14.2, .35, .35, .75, "bfc3bd")


def terrace(m):
    """Brick stair tower, metal shade and planted roof terrace beside the alley."""
    block(m, 9, 25.1, -15.3, -2, BASE, 20.24, ORANGE, pavers("b5aa99"))
    curb(m, 9, 25.1, -15.3, -2, 20.24, 1.1, WHITE, .4, "NES")
    block(m, 1, 13, -8.6, -5, 19.5, 28.4, ORANGE, "e8e5dc")
    block(m, 2, 13, -5, -2.2, 19.5, 22.8, PALE, "aeb0aa")
    # Folded steel canopy over a glazed bar.
    seam = standing_seam("93a3a2")
    m.quad((9.4, -14.8, 25.3), (16, -14.8, 24.7), (16, -5, 24.7), (9.4, -5, 25.3), seam)
    m.quad((9.4, -5, 25.1), (16, -5, 24.5), (16, -14.8, 24.5), (9.4, -14.8, 25.1), "8b715b")
    block(m, 9.6, 12.7, -14.6, -8.8, 20.24, 23.3, glass("52666a"), "6f7a79")
    m.box(12.75, -11.7, 21, .08, 2.6, 1.8, warm("9c774f"))
    for y in (-14.4, -5.4):
        m.beam((15.6, y, 20.24), (15.6, y, 24.6), .1, "594d43", 4)
    m.box(20.2, -10.5, 20.24, 5, 5, .06, "e2dfd5", bottom=False)
    m.box(20.4, -4.6, 20.24, 8.2, 3.9, .08, turf("4c8a41"), bottom=False)
    if m.detail:
        for y in (-12.8, -10.2, -7.6):
            m.box(24.1, y, 20.24, .8, 2.2, .75, "8d5a3c", top="527d43")
            for d in (-.6, .1, .7):
                m.ellipsoid(24.1, y+d, 21.25, .32, .3, .46, "6e9451", 5, 3)
        for x, y in ((17.5, -4), (19.4, -5.2), (21.3, -3.9), (23, -5.1)):
            m.box(x, y, 20.34, .7, .7, .45, "e47b3b")
        for x in (17.4, 20.2, 23):
            m.light(x, -14.6, 21.1, 3.2, "ffcc8b")
    # Stair windows on the alley.
    e = m.wall((25.1, -15.3), (25.1, -2))
    for z in (6.2, 10, 13.8):
        for s in (4, 9):
            e.panel(s, z, 1.5, 2, ROOM if (s, z) == (9, 10) else DARK, .06)


def fifth_street(m):
    """Low rooms close the block: a white tent roof and a dark-brick courtyard."""
    cream = brick("b99f7c")
    block(m, 9, 25, -43, -15.3, BASE, 3.85, cream, "b3aba0")
    block(m, 18.9, 25, -38.6, -15.3, 3.85, 6.8, "c9c0ae", "dcdad1")
    block(m, 9, 10, -39.2, -15.3, 3.85, 6.7, cream, WHITE)
    # Broad fabric roof, its ridge running back from Fifth Street.
    cloth = "f3f1e9"
    a, b, c, d = (9.2, -39.4, 6.9), (18.8, -39.4, 6.9), (18.8, -15.5, 6.9), (9.2, -15.5, 6.9)
    p, q = (14, -35.8, 9.9), (14, -15.5, 9.9)
    m.tri(a, b, p, cloth); m.quad(b, c, q, p, cloth); m.quad(d, a, p, q, cloth)
    m.tri(c, d, q, cloth)
    for x in (9.4, 18.6):
        m.beam((x, -39.1, 3.85), (x, -39.1, 6.95), .09, "dfddd3", 4)
    if m.detail:
        for i in range(1, 6):
            y = -35.8+i*3.35
            for x in (9.2, 18.8):
                m.beam((x, y, 6.94), (14, y, 9.94), .055, "d2d1c9", 3)
        for y in (-34.8, -27, -19.3):
            m.box(22, y, 6.8, 5.6, .16, .12, "aaa99f")
        m.box(22.3, -36.6, 6.8, 2.6, 2, 1.1, "aab0ac")
    railing(m, [(9.3, -42.8), (24.8, -42.8), (24.8, -38.8)], 3.85)
    s = m.wall((9, -43), (25, -43))
    for j in range(5):
        s.panel(1.75+j*3.12, -.2, 2.5, 3.1, ROOM if j in (1, 3) else DARK, .06)
        if m.detail:
            s.panel(1.75+j*3.12, 2.15, 2.5, .09, "ddd2b9", .1)
    s.box(8, 3.4, 16.2, .5, .3, "e1d6bf", .1)
    # Street range, taller glazed room and walled court of the restaurant.
    ink = brick("4b4541")
    block(m, -23, 8.6, -42.4, -39.5, BASE, 5.1, ink, "aaa79e")
    block(m, -23, -3.5, -39.5, -35.4, BASE, 7.4, glass("4f6262"), "c8c6bc")
    block(m, -3.5, 8.6, -39.5, -28.8, BASE, 4.4, ink, "8b8b85")
    block(m, -23, -22.6, -35.4, -28.8, BASE, 4.6, ink)
    block(m, -22.6, -3.5, -35.4, -28.8, BASE, .15, "726b62", pavers("89827a"))
    g = m.wall((-23, -39.5), (-3.5, -39.5))
    r = m.wall((-3.5, -35.4), (-22.6, -35.4))
    for i in range(11):
        if m.detail:
            g.panel(i*1.95, 5.1, .1, 2.3, "383c3a", .05)
            r.panel(i*1.91, .15, .1, 7.2, "383c3a", .05)
        if i in (2, 5, 6, 8):
            g.panel((i+.5)*1.95, 5.3, 1.7, 1.7, ROOM, .03)
            r.panel((i+.5)*1.91, .5, 1.6, 2.7, ROOM, .03)
    f = m.wall((-23, -42.4), (8.6, -42.4))
    for s, on in ((3.1, 0), (9.4, 1), (22.6, 0)):
        f.panel(s, .2, 1.3, 3.4, warm("74705d") if on else "68736e", .05)
        if m.detail:
            for z in (1, 1.8, 2.6):
                f.panel(s, z, 1.3, .06, "3f4443", .08)
    f.panel(17.4, -.4, 2, 2.8, "7a5a3e", .06)
    for x, y in ((-.6, -36.4), (3.8, -36.4), (3.4, -32)):
        m.box(x, y, 4.4, 2.6, 2.1, 1.3, "9da4a1")
    if m.detail:
        for x in (-18.6, -12, -6.4):
            m.tree(x, -32, .15, 4.6, "Palo Verde")


def build(m):
    # Five storeys plus an open parking deck, then the taller ramp house behind.
    block(m, -24, 8, -9.5, 39.6, BASE, 19.55, ORANGE, "b9b09f")
    block(m, -24.2, 9, -28.8, -9.5, BASE, 22.73, ORANGE, "bdbcb6")
    curb(m, -24.2, 9, -28.8, -9.5, 22.73, .3, WHITE)
    curtain_wall(m)
    colorado(m)
    parking(m)
    buttrey(m)
    terrace(m)
    fifth_street(m)
