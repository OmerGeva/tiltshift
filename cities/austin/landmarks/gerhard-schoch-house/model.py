"""Gerhard-Schoch House, 2212 Nueces Street · Austin, Texas.

Local +X faces Nueces Street and +Y faces West 23rd Street.
"""
from art import brick, glass, leaf, metal, rectangle, shingle, warm
from details import sash, shrub

PLACE = {'name': 'Gerhard-Schoch House',
 'at': [-97.7440327, 30.2864474],
 'angle': -4,
 'group': 'attraction',
 'view': [2.5, 0.5, 4.4, 20.1, 50, -130],
 'detail': 60,
 'replace': [[0, 0, 3, 3]],
 'anchor': [1.8, 0, 12]}

BUFF = brick("d3b680")
PIER = brick("c6a873")
TRIM = "efe5d0"
CREAM = "efe4cb"
SLATE = shingle("85837f")
FLAT = "a5a199"
SHUTTER = "35403d"
IRON = metal("343c3d")
DARK = glass("3c4d55")
LAMP = warm("4c5554")
EAVE, RIDGE, DECK = 7.78, 10.6, 11.2


def opening(f, s, z, w=.98, h=2.15, on=False, shutters=True):
    """Tall sash between dark shutters."""
    sash(f, s, z, w, h, LAMP if on else DARK, CREAM, arched=False)
    if shutters:
        for side in (-1, 1):
            f.panel(s+side*(w/2+.36), z, .4, h+.1, SHUTTER, .1)


def gable(m, outer, wall, valley, top, y0, y1, face):
    """Gabled wing that dies into the main hip along its own valleys."""
    y = (y0+y1)/2
    a, b, c = (outer, y0, EAVE), (outer, y1, EAVE), (outer, y, RIDGE)
    p, q, r = (valley, y0, EAVE), (valley, y1, EAVE), (top, y, RIDGE)
    east = outer > valley
    if east:
        m.quad(p, a, c, r, SLATE)
        m.quad(b, q, r, c, SLATE)
        m.tri((wall, y0, EAVE), (wall, y1, EAVE), (wall, y, RIDGE), face)
    else:
        m.quad(a, p, r, c, SLATE)
        m.quad(q, b, c, r, SLATE)
        m.tri((wall, y1, EAVE), (wall, y0, EAVE), (wall, y, RIDGE), face)
    # Pale raking boards close the roof edge.
    for u, v in ((a, c), (c, b)):
        m.beam((u[0], u[1], u[2]-.1), (v[0], v[1], v[2]-.1), .13, TRIM, 4)
    x = (outer+valley)/2
    m.box(x, y, EAVE-.24, abs(outer-valley), y1-y0, .23, TRIM, top=False)


def chimney(m, x, y, z, top, w=.75, d=.75):
    m.box(x, y, z, w, d, top-z-.24, PIER, top=False, bottom=False)
    m.box(x, y, top-.34, w+.2, d+.2, .34, BUFF, top="4c4742")


def rails(m, a, b, z, color=CREAM, h=.95):
    """Timber balustrade with crossed braces."""
    w = m.wall(a, b)
    w.box(w.length/2, z+h-.09, w.length, .09, .09, color)
    w.box(w.length/2, z+.12, w.length, .07, .07, color)
    if m.detail:
        n = max(1, round(w.length/1.05))
        for i in range(n):
            s, t = i*w.length/n, (i+1)*w.length/n
            m.wire(w.pt(s, z+.15), w.pt(t, z+h-.1), .035, color)
            m.wire(w.pt(t, z+.15), w.pt(s, z+h-.1), .035, color)


def gallery(m):
    """Two-storey timber gallery in the southeast corner."""
    x, y, w, d = 7.28, -3, 1.86, 7
    m.box(x, y, -.3, w, d, 1.08, PIER, top="a58b6b", bottom=False)
    m.box(x, y, 4.08, w, d, .27, TRIM, top="a58b6b")
    m.box(x+.03, y, 7.28, w+.16, d+.12, .42, TRIM, top=FLAT)
    posts = [(8.1, -6.4), (8.1, -4.12), (8.1, -1.84), (8.1, .4)]
    for a, b in posts+[(6.52, -6.4)]:
        m.box(a, b, .78, .17, .17, 3.3, CREAM, top=False, bottom=False)
        m.box(a, b, 4.35, .17, .17, 2.93, CREAM, top=False, bottom=False)
    runs = [((6.52, -6.4), posts[0])]+list(zip(posts, posts[1:]))
    for i, (a, b) in enumerate(runs):
        rails(m, a, b, 4.35)
        if i < 3:
            rails(m, a, b, .78)
        # A shallow lattice frieze under each header.
        f = m.wall(a, b)
        for z in (3.62, 6.76):
            f.box(f.length/2, z, f.length, .06, .06, CREAM)
            if m.detail:
                n = max(3, round(f.length/.42))
                for j in range(n):
                    s, t = j*f.length/n, (j+1)*f.length/n
                    m.wire(f.pt(s, z), f.pt(t, z+.5), .022, CREAM)
                    m.wire(f.pt(t, z), f.pt(s, z+.5), .022, CREAM)
    # Front steps meet the path from Nueces Street.
    for i in range(4):
        m.box(8.36+i*.3, -.72, -.3, .32, 1.7, .92-i*.17, "c9bda5", bottom=False)


def garden(m):
    """Brick piers and dark iron panels behind both public sidewalks."""
    def run(a, b, n):
        f = m.wall(a, b)
        for i in range(n+1):
            s = f.length*i/n
            f.box(s, -.3, .46, .46, 1.94, PIER, top="d8c59d")
        for i in range(n):
            s, w = f.length*(i+.5)/n, f.length/n-.46
            f.box(s, -.3, w, .24, .62, PIER)
            for z in (.62, 1.36):
                f.box(s, z, w, .04, .045, IRON)
            if m.detail:
                k = round(w/.26)
                for j in range(k):
                    u = s-w/2+w*(j+.5)/k
                    m.wire(f.pt(u, .32), f.pt(u, 1.5), .014, IRON)
    run((13.4, -12.9), (13.4, -1.3), 5)
    run((13.4, .8), (13.4, 8.8), 3)
    run((13.4, 8.8), (-8.2, 9.2), 8)
    with m.drape():
        for lawn in ([(8.4, .7), (13.1, .7), (13.1, 8.5), (-8, 8.9), (-8, 6.2), (8.4, 6.4)],
                     [(-5, -9.6), (8.5, -9.6), (10.9, -6.1), (10.6, -1.2), (8.4, -1.2), (8.4, -6.7), (-5, -6.7)],
                     [(10.3, -10.4), (10.6, -12.6), (13.1, -12.6), (13.1, -1.1), (12.1, -1.1), (12.4, -6.7)]):
            m.cap(lawn, .07, leaf("8dab62"))
    if m.detail:
        for x, y, r in [(9.6, -2.6, .62), (9.8, -4.1, .7), (9.6, -5.6, .66),
                        (10.2, 2.1, .5), (10.3, 5.1, .52), (3.2, 7.4, .46), (-1.4, 7.4, .5)]:
            shrub(m, x, y, .05, r, "55803f")


def build(m):
    # Brick veneer body, two full storeys under every roof but the rear one.
    body = [(-5.05, -6.35), (6.35, -6.35), (6.35, .75), (8.25, .75),
            (8.25, 6.3), (-6.3, 6.3), (-6.3, -.95), (-5.05, -.95)]
    m.prism(body, -.5, 7.56, BUFF, cap=False)
    south, front, _, east, north, west, _, back = m.walls(body)
    for f in (south, east, north):
        f.box(f.length/2, -.4, f.length+.1, .16, 1.05, PIER, .02)

    # Main hip with a flat top, then the two gabled wings.
    eaves = [(-2.65, -6.75), (6.6, -6.75), (6.6, 6.6), (-2.65, 6.6)]
    deck = [(.75, -3.2), (2.9, -3.2), (2.9, 3.15), (.75, 3.15)]
    m.prism(eaves, EAVE-.24, EAVE, TRIM, cap=False, bottom=True)
    m.prism(eaves, EAVE, DECK, SLATE, cap=FLAT, roof=deck)
    gable(m, 8.55, 8.25, 6.6, 3.55, .55, 6.6, BUFF)
    gable(m, -5.4, -5.05, -2.65, .15, -6.75, -.6, BUFF)
    # Flat northwest section with a low edge.
    m.box(-4.6, 3, 7.5, 3.9, 7.2, .35, TRIM, top=FLAT)
    # Single-storey rear rooms carry a timber roof terrace.
    rear = [(-8.3, -5.4), (-5.05, -5.4), (-5.05, -.95), (-6.3, -.95), (-6.3, 5.8), (-8.3, 5.8)]
    m.prism(rear, -.5, 3.86, BUFF, cap=False)
    lip = [(-8.5, -5.6), (-5.05, -5.6), (-5.05, -.95), (-6.3, -.95), (-6.3, 6), (-8.5, 6)]
    m.prism(lip, 3.8, 4.05, TRIM, cap="b99a74", bottom=True)
    for a, b in [((-6.3, 5.9), (-8.4, 5.9)), ((-8.4, 5.9), (-8.4, -5.5)), ((-8.4, -5.5), (-5.1, -5.5))]:
        rails(m, a, b, 4.05, h=1)

    # Chimneys at the positions of the high lidar returns.
    chimney(m, 5.6, 5.7, 8, 11.24, .8, .95)
    chimney(m, 1.05, 5.95, 7.8, 10.05, .7, .7)
    chimney(m, -2.6, -6.3, 7.7, 11.1, .95, .75)
    chimney(m, -6, 5, 7.7, 9.4, .55, .55)
    m.box(1.8, .3, DECK, .5, .5, .2, metal("77787a"), bottom=False)

    # Occupied rooms use the same bays at both levels of detail.
    for j in range(5):
        s = north.length*(j+.5)/5
        opening(north, s, 1.35, on=j == 1)
        opening(north, s, 5.02, on=j in (0, 3))
    for j in range(4):
        s = south.length*(j+.5)/4
        opening(south, s, 1.35, on=j == 2)
        opening(south, s, 5.02, on=j == 1)
    for j in range(2):
        opening(east, east.length*(j+.5)/2, 5.02, on=j == 1)
    for j in range(2):
        opening(west, west.length*(j+.5)/2, 5.02, on=j == 0, shutters=False)
        opening(back, back.length*(j+.5)/2, 5.02, on=j == 1, shutters=False)
    for w, x in ((east, "6d6a60"), (back, "6d6a60")):
        w.panel(w.length/2, 8.45, .62, .82, CREAM, .05)
        w.panel(w.length/2, 8.53, .42, .66, x, .08)
    # Doors open from the hall on both gallery floors.
    for z, lights in ((.86, (0,)), (4.43, ())):
        for j, s in enumerate((1.25, 3.35)):
            opening(front, s, z+.3, .95, 2.05, j in lights)
        front.panel(5.85, z, 1.45, 2.75, CREAM, .05)
        front.panel(5.85, z, 1.02, 2.12, "5c3e2c", .09)
        front.panel(5.85, z+2.22, 1.02, .38, LAMP, .09)
    f = m.wall((-8.3, 5.8), (-8.3, -5.4))
    for j in range(4):
        opening(f, f.length*(j+.5)/4, 1.35, .95, 1.55, j == 2, False)

    # Classical box bay on the Nueces Street gable.
    m.box(8.7, 3.53, -.4, .92, 3.3, 1.52, PIER, bottom=False)
    m.box(8.68, 3.53, 1.12, .84, 3.16, 2.5, CREAM, top=False, bottom=False)
    m.box(8.74, 3.53, 3.58, 1.16, 3.62, .42, TRIM, top=FLAT)
    bay = m.wall((9.1, 1.95), (9.1, 5.11))
    for j in range(3):
        bay.panel(bay.length*(j+.5)/3, 1.35, .74, 2.05, LAMP if j == 1 else DARK, .05)
    for y in (2.02, 3.0, 4.06, 5.04):
        m.box(9.14, y, 1.12, .16, .18, 2.46, TRIM, top=False, bottom=False)
    gallery(m)
    garden(m)
    m.light(7.4, -.8, 3.4, 4.5, "ffc98c", True)
