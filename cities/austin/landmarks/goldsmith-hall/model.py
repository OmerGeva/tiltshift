"""Goldsmith Hall · University of Texas School of Architecture, Austin.

Local axes follow the campus grid. Zero is the surveyed courtyard floor.
"""
from art import ashlar, clay, glass, leaf, lit_stone, metal, pavers, rectangle, warm
from details import archway, bench, shrub

PLACE = {'name': 'Goldsmith Hall',
 'at': [-97.7411677, 30.2854308],
 'angle': -5.0,
 'group': 'attraction',
 'order': 80,
 'view': [2, 1, 7, 18.95, 50, 150],
 'detail': 67,
 'replace': [[0, 0, 5, 5]],
 'clear': [[6.3, 7, 25.6, 20.4]],
 'anchor': [-12.3, 23.7, 22.4]}

STONE = ashlar("ecdcb8")
PALE = lit_stone("f2e7cd")
TRIM = "f3ead4"
GRANITE = "b58273"
EAVE = "5c4438"
TILE = clay("c4683f")
RIDGE = "d98253"
DECK = metal("747d82")
GREEN = metal("7d9a8d")
DARK = glass("384f59")
LIT = warm("4a5e62")
BASE = -3.6


def occupied(f, s, z):
    """A fixed scatter of rooms in use, identical at both detail levels."""
    x, y = f.xy(s)
    return (round(x*7.3)*31+round(y*5.9)*17+round(z*3)*53) % 11 < 3


def window(m, f, s, z, w, h, frame=TRIM, cols=2, rows=2, sill=True, out=.05):
    if m.detail:
        f.panel(s, z-.12, w+.26, h+.24, frame, out)
    f.panel(s, z, w, h, LIT if occupied(f, s, z) else DARK, out+.05)
    if m.detail:
        for i in range(1, cols):
            f.panel(s-w/2+w*i/cols, z, .065, h, frame, out+.09)
        for i in range(1, rows):
            f.panel(s, z+h*i/rows-.03, w, .06, frame, out+.095)
        if sill:
            f.box(s, z-.26, w+.44, .3, .16, PALE, .06)


def group(m, f, s, z, w, h, n, gap=.34, **kw):
    for i in range(n):
        window(m, f, s+(i-(n-1)/2)*(w+gap), z, w, h, **kw)


def studio(m, f, count, start=0, end=None, z=9.15, h=2.62, share=.66):
    """Broad top-floor studio lights between shallow pilasters."""
    end = f.length if end is None else end
    step = (end-start)/count
    for i in range(count):
        window(m, f, start+(i+.5)*step, z, step*share, h, GREEN, 4, 3, False)
    if m.detail:
        for i in range(count+1):
            s = min(max(start+i*step, .4), f.length-.4)
            f.box(s, z-.2, step*(1-share)*.5, .2, h+.45, PALE, .06)


def belts(m, f, levels):
    for z, h, d in levels:
        f.box(f.length/2, z, f.length+d*.6, d, h, PALE, .05)


BELTS = [(4.25, .2, .26), (8.62, .27, .4), (12.02, .34, .42)]


def up(m, points, paint):
    """A flat roof plane, wound to face the sky."""
    a, b, c = points[:3]
    if (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]) < 0:
        points = points[::-1]
    for i in range(1, len(points)-1):
        m.tri(points[0], points[i], points[i+1], paint)


def roof(m, x0, y0, x1, y1, z, peak, p, q, slab=True):
    """Tiled hip over a dark projecting eave. P and Q end the ridge."""
    if slab:
        m.box((x0+x1)/2, (y0+y1)/2, z-.24, x1-x0, y1-y0, .24, EAVE, top=False)
    a, b, c, d = (x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)
    p, q = (*p, peak), (*q, peak)
    if p[1] == q[1]:       # ridge west to east
        faces = [(a, b, q, p), (b, c, q), (c, d, p, q), (d, a, p)]
    else:                  # ridge south to north
        faces = [(a, b, p), (b, c, q, p), (c, d, q), (d, a, p, q)]
    for face in faces:
        up(m, list(face), TILE)
    if m.detail and p != q:
        m.wire(p, q, .14, RIDGE)


def body(m, x0, y0, x1, y1, top, z=BASE, paint=STONE, cap=False):
    m.prism([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], z, top, paint, cap=cap)


def railing(m, a, b, z, posts, h=1.02):
    """Stone balustrade with a solid handrail."""
    f = m.wall(a, b)
    s = f.length/2
    f.box(s, z, f.length, .34, .16, PALE)
    f.box(s, z+h-.17, f.length, .38, .17, PALE)
    if m.detail:
        for i in range(posts):
            f.box((i+.5)*f.length/posts, z+.16, .15, .15, h-.33, TRIM)


def lantern(m, x, y, z, s=1):
    m.box(x, y, z, .46*s, .46*s, .18*s, "3f4643")
    m.column(x, y, z+.18*s, .2*s, .56*s, warm("e9d9ab"), 6, .29*s)
    m.column(x, y, z+.74*s, .36*s, .3*s, "3f4643", 6, .05)


def west_range(m):
    """The 1933 studio range parallel to Guadalupe Street."""
    body(m, -23.2, -11.9, -7.2, 26.8, 12.7)
    roof(m, -24, -12.9, -6.5, 27.6, 12.9, 17.28, (-15.25, -4.2), (-15.25, 18.8))
    # Street front.
    f = m.wall((-23.2, 26.8), (-23.2, -11.9))
    studio(m, f, 9)
    belts(m, f, BELTS)
    step = f.length/9
    for i in range(9):
        s = (i+.5)*step
        group(m, f, s, 5.2, .98, 2.3, 2, rows=4)
        group(m, f, s, 1.15, .74, 1.75, 3 if i % 3 == 1 else 2)
    f = m.wall((-18.4, 26.8), (-23.2, 26.8))
    window(m, f, 2.5, 9.15, 2.2, 2.62, GREEN, 4, 3, False)
    window(m, f, 2.5, 5.2, 1.1, 2.3, rows=4)
    window(m, f, 2.5, 1.7, 1, 1.75)
    belts(m, f, BELTS)
    # Court front. Five arches with the door on the pool axis.
    f = m.wall((-7.2, -3.9), (-7.2, 18))
    mid = 11.6
    studio(m, f, 6, .5, f.length-.5)
    belts(m, f, BELTS[1:])
    group(m, f, mid, 5.15, 1.02, 2.35, 3, rows=4)
    for side in (-1, 1):
        group(m, f, mid+side*7.7, 5.15, 1.02, 2.35, 2, rows=4)
    for i in range(-2, 3):
        s = mid+i*4.05
        z, h = (.12, 3.4) if i == 0 else (.85, 2.67)
        if m.detail:
            archway(f, s, z+h-1.3, 1.36, .42, .12, PALE, TRIM, .17, 12)
        f.arch(s, z, 2.6, h, LIT if i in (0, 1) else DARK, .1, 12 if m.detail else 6)
        if m.detail:
            for j in (-1, 0, 1):
                f.panel(s+j*.64, z, .07, h-(.12 if not j else .36), GREEN, .14)
            for j in range(1, 3):
                f.panel(s, z+j*.78, 2.6, .07, GREEN, .145)
    for side in (-1, 1):
        x, y, z = f.pt(mid+side*2.02, 2.7, .3)
        lantern(m, x, y, z, .8)
        m.light(x+.5, y, 2.8, 4.6, "ffd79a")
    # Rooftop studio light above the court.
    y0, y1, front, back = 1, 13, -8.75, -14.1
    m.quad((front, y0, 16.45), (front, y1, 16.45), (back, y1, 17.14), (back, y0, 17.14), DECK)
    m.quad((front, y0, 13.3), (front, y1, 13.3), (front, y1, 16.45), (front, y0, 16.45), "6b4537")
    for y, s in ((y0, 1), (y1, -1)):
        low, high = (back, y, 16.6), (front, y, 13.9)
        points = [low, high, (front, y, 16.45), (back, y, 17.14)]
        m.quad(*(points if s > 0 else points[::-1]), "6b4537")
    f = m.wall((front, y0), (front, y1))
    for i in range(6):
        window(m, f, i*2+1, 14.45, 1.7, 1.65, "d9d5c4", 5, 4, False)
    m.box(-19.4, 9.6, 14.7, 1.7, .9, 1.25, "d8d0bf")


def north_wing(m):
    """West Mall range between the entrance tower and Battle Hall."""
    body(m, -8, 18, 27.5, 26.5, 12.6)
    roof(m, -8, 17.2, 28.3, 27.3, 12.75, 15.08, (-8, 22.25), (23.5, 22.25))
    f = m.wall((27.5, 26.5), (-6.2, 26.5))
    studio(m, f, 8)
    belts(m, f, BELTS)
    for i in range(8):
        s = (i+.5)*f.length/8
        group(m, f, s, 5.2, 1, 2.3, 1 if i in (3, 7) else 2, rows=4)
        group(m, f, s, 2.05, .7, 1.6, 2+i % 2)
    f = m.wall((-7.2, 18), (20.4, 18))
    studio(m, f, 7)
    belts(m, f, BELTS[1:])
    for i in range(7):
        s = (i+.5)*f.length/7
        group(m, f, s, 5.15, 1, 2.3, 2, rows=4)
        group(m, f, s, 1.1, .82, 1.85, 2)
    f = m.wall((27.5, 18), (27.5, 26.5))
    studio(m, f, 2)
    belts(m, f, BELTS)
    for i in (0, 1):
        group(m, f, (i+.5)*4.25, 5.2, 1, 2.3, 2, rows=4)
        group(m, f, (i+.5)*4.25, 1.75, .8, 1.75, 2)
    for x in (.5, 18.5):
        up(m, [(x, 18.8, 13.62), (x+1.1, 18.8, 13.62), (x+1.1, 20.2, 14.26), (x, 20.2, 14.26)], glass("9fb4b8"))


def tower(m):
    """West Mall gateway, one storey above the ranges, with an open top."""
    x0, x1, y0, y1 = -18.4, -6.2, 17.8, 29.9
    body(m, x0, y0, x1, y1, 17.5)
    roof(m, -19.05, 17.1, -5.55, 30.6, 17.72, 20.8, (-12.3, 23.85), (-12.3, 23.85))
    m.box(-8.5, 23, 18.5, 1.75, 1.9, 3.4, STONE, top="8d5a45")
    m.box(-8.5, 23, 21.55, 2, 2.15, .2, PALE)
    for k, f in enumerate(m.walls(rectangle((x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0))):
        if k == 0:
            continue
        for z, h, d in [(12.7, .3, .42), (16.75, .4, .5)]:
            f.box(f.length/2, z, f.length+.3, d, h, PALE, .05)
        s = f.length/2
        if k == 1:            # only the head of the opening clears the ridge
            for j in (-1, 1):
                f.panel(s+j*4.1, 14.65, 1.5, 1.8, DARK, .08)
            continue
        for j in ((-1,) if k == 3 else (-1, 0, 1)):  # the west roof hides the rest
            f.panel(s+j*3.1, 13.55, 1.9, 2.75, DARK, .08)
            if m.detail:
                f.box(s+j*3.1, 13.3, 2.4, .42, .22, PALE, .1)
                f.box(s+j*3.1, 13.52, 1.9, .16, .85, TRIM, .12)
    # Entrance front. The frieze stays blank.
    f = m.wall((x1, y1), (x0, y1))
    s = f.length/2
    f.box(s, BASE, 6.7, .4, 5.15-BASE, PALE, .1)
    f.box(s, 5.1, 7.1, .7, .26, TRIM, .16)
    f.box(s, .3, 3.7, .24, 3.75, TRIM, .36)
    f.panel(s, .5, 2.75, 3.2, DARK, .53)
    if m.detail:
        f.panel(s, .6, 1.7, 2.3, GREEN, .57)
        for j in (-1, 1):
            f.panel(s+j*.41, 1.1, .6, 1.65, LIT, .61)
        for j in range(9):
            f.panel(s+(j-4)*.3, 3.02, .05, .62, GREEN, .6)
        # Aedicule around the middle window.
        for j in (-1, 1):
            f.box(s+j*1.12, 8.95, .3, .4, 3, TRIM, .14)
        f.box(s, 11.92, 3, .56, .28, TRIM, .16)
        m.tri(f.pt(s-1.5, 12.2, .43), f.pt(s+1.5, 12.2, .43), f.pt(s, 12.85, .43), TRIM)
        f.box(s, 8.62, 3, .6, .3, TRIM, .16)
    for j in (-1, 0, 1):
        window(m, f, s+j*2.55, 5.7, 1.5 if not j else 1.2, 2.45, TRIM, 3 if not j else 2, 4)
        window(m, f, s+j*3.05, 9.15, 1.5 if not j else 1.15, 2.6, TRIM, 3 if not j else 2, 4, bool(j))
    for j in (-1, 1):
        x, y, z = f.pt(s+j*2.55, 2.55, .62)
        lantern(m, x, y, z, 1.25)
        m.light(x, y+.6, 3, 5.2, "ffd08a", True)
    with m.drape():
        m.box(-12.3, 32.2, -.3, 6.4, 4.8, .42, pavers("d8cbb0"), bottom=False)


def south_block(m):
    """South court range and the 1988 addition behind it."""
    body(m, -11, -22.3, 27.6, -3.9, 8.5, cap="b9b09c")
    body(m, -11, -20.1, 27.6, -3.9, 12.6, z=8.5)
    m.box(27.99-19.4, -3.5, 12.51, 39.6, .8, .24, EAVE, top=False)
    m.box(27.99, -8.55, 12.51, .8, 10.9, .24, EAVE, top=False)
    w, n, e, crest = -13, -3.1, 28.4, -7.6
    low, high, flat = 12.75, 15.05, 13.8
    up(m, [(e, n, low), (w, n, low), (w, crest, high), (23.8, crest, high)], TILE)
    up(m, [(w, crest, high), (w, -10.05, flat), (26.3, -10.05, flat), (23.8, crest, high)], TILE)
    corner, valley = (e, n, low), (26.3, -10.05, flat)
    up(m, [corner, (23.8, crest, high), valley], TILE)
    up(m, [(e, -15.6, low), corner, valley], TILE)
    up(m, [(e, -15.6, low), valley, (26.3, -15.6, flat)], TILE)
    up(m, [(-12, -15.8, flat), (26.3, -15.8, flat), (26.3, -10.05, flat), (-12, -10.05, flat)], DECK)
    up(m, [(-12, -15.8, flat), (23.2, -15.8, flat), (23.2, -17.1, 14.55), (-12, -17.1, 14.55)], TILE)
    up(m, [(-12, -17.1, 14.55), (23.2, -17.1, 14.55), (23.2, -21.65, 12.2), (-12, -21.65, 12.2)], TILE)
    if m.detail:
        m.wire((w, crest, high), (23.8, crest, high), .14, RIDGE)
        m.wire((-11, -17.1, 14.55), (20, -17.1, 14.55), .14, RIDGE)
        for x in (-3, 13.5):
            m.box(x, -7, 14.3, 1, 1.1, 1.3, "d3c8b5")
    # Long monitor and skylights sunk between the two tiled slopes.
    m.box(7.6, -12.2, flat, 12.5, 1.7, .58, "c9cfcd")
    for x in (-2.8, 4.4, 12.2):
        m.box(x, -14.5, flat, 1.4, 1.3, .32, glass("a9bfc2"))
    # Court elevation.
    f = m.wall((20.4, -3.9), (-7.2, -3.9))
    studio(m, f, 7)
    belts(m, f, BELTS)
    for i in range(7):
        s = (i+.5)*f.length/7
        group(m, f, s, 5.15, 1, 2.3, 2, rows=4)
        window(m, f, s, .8, 2.15, 2.75, GREEN, 4, 3)
    f = m.wall((27.6, -13), (27.6, -3.9))
    studio(m, f, 2)
    belts(m, f, BELTS)
    for i in (0, 1):
        group(m, f, (i+.5)*4.55, 5.2, 1, 2.3, 2, rows=4)
        group(m, f, (i+.5)*4.55, 1.1, .8, 1.9, 2)
    # South front: granite, a run of tall lights, and an open upper gallery.
    f = m.wall((-9.7, -22.3), (19.3, -22.3))
    mid = f.length/2
    f.box(mid, BASE, f.length, .5, .15-BASE, GRANITE, .1)
    f.box(mid, 3.95, f.length, .42, .34, PALE, .08)
    f.box(mid, 8.28, f.length, .5, .3, PALE, .08)
    for i in range(8):
        window(m, f, 2.6+i*3.4, .42, 1.95, 3.25, GREEN, 2, 4, False)
    for i in range(6):
        group(m, f, 3.1+i*4.55, 5.25, .92, 2.05, 2, .18, frame=GREEN, rows=3, sill=False)
    f.box(mid, 11.55, f.length, .9, .82, PALE, -.35)
    for i in range(9):
        f.box(.7+i*(f.length-1.4)/8, 8.5, .82, .8, 3.05, STONE, -.36)
    f = m.wall((-9.7, -20.1), (19.3, -20.1))
    for i in range(8):
        window(m, f, .7+(i+.5)*(f.length-1.4)/8, 8.9, 2.4, 2.4, GREEN, 3, 3, False)


def southeast_pavilion(m):
    x0, x1, y0, y1 = 19.3, 27.9, -22.65, -14
    body(m, x0, y0, x1, y1, 12.4)
    roof(m, 18.5, -23.45, 28.7, -13.3, 12.5, 14.98, (23.6, -18.4), (23.6, -18.4))
    f = m.wall((x0, y0), (x1, y0))
    s = f.length/2
    g = m.wall((x1, y0), (x1, y1))
    for w in (f, g):
        w.box(w.length/2, BASE, w.length+.3, .3, .2-BASE, GRANITE, .08)
        w.box(w.length/2, 8.62, w.length+.3, .42, .28, PALE, .05)
        w.box(w.length/2, 11.72, w.length+.1, .16, .12, "3f4a49", .03)
    for j in (-1, 1):
        window(m, f, s+j*1.75, 1.25, .95, 1.45, GREEN, 2, 2)
        window(m, f, s+j*2.1, 9.3, .95, 2.2, GREEN, 2, 3, False)
    window(m, f, s, 5.1, 1.65, 2.5, GREEN, 3, 3)
    window(m, f, s, 9.3, 1.75, 1.9, GREEN, 3, 3, False)
    f.box(s, 11.24, 2.2, .42, .18, "3f4a49", .16)
    balcony(m, m.wall((x1, -21.2), (x1, -14.6)), 2.15, door=False)
    for j in (-1, 1):
        window(m, g, 4.75+j*1.5, 9.35, 1.8, 2.15, GREEN, 3, 3, False)


def balcony(m, f, depth, door):
    """Projecting stone bay with a tall light below a lantern-lit balcony."""
    s = f.length/2
    f.box(s, BASE, f.length, depth, 8.35-BASE, STONE, depth/2, top="cfc3a9")
    front = m.wall(f.xy(0, depth), f.xy(f.length, depth))
    front.box(s, BASE, f.length+.24, .3, .2-BASE, GRANITE, .06)
    front.box(s, 4.02, f.length+.3, .4, .32, PALE, .06)
    if door:
        front.panel(s, .25, 2.2, 3.1, DARK, .26)
        front.box(s, 3.35, 3, .4, .3, PALE, .2)
        for j in (-1, 1):
            x, y, z = front.pt(s+j*1.75, 2.3, .3)
            lantern(m, x, y, z, .85)
        m.light(*front.pt(s, 2.7, 1.2), 4.6, "ffd08a")
    window(m, front, s, 4.9, 2.5, 2.65, GREEN, 5, 5, False)
    railing(m, front.xy(s-1.3, -.2), front.xy(s+1.3, -.2), 8.35, 9)
    for j in (-1, 1):
        x, y = front.xy(s+j*1.72, -.15)
        m.box(x, y, 7.75, .85, .85, 1.8, PALE, f.angle)
        lantern(m, x, y, 9.55, 1.1)
        t = s+j*(s/2+1.05)
        front.box(t, 8.35, s-2.1, .35, .42, PALE, -.2)


def southwest_wing(m):
    x0, x1, y0 = -21.6, -10.5, -32.75
    body(m, x0, y0, x1, -10, 13)
    # Its north end dies into the taller roof of the west range.
    roof(m, -22.45, -33.55, -9.75, -6.2, 13.15, 16.15, (-16.1, -27.2), (-16.1, -6.4))
    west = m.wall((x0, -12.95), (x0, y0))
    south = m.wall((x0, y0), (x1, y0))
    east = m.wall((x1, y0), (x1, -22.3))
    for f in (west, south, east):
        f.box(f.length/2, BASE, f.length+.2, .3, .2-BASE, GRANITE, .06)
        belts(m, f, [(3.95, .3, .36), (8.62, .28, .42), (12.2, .3, .36)])
    for i in range(4):
        s = (i+.5)*west.length/4
        window(m, west, s, 9.3, 2.7, 2.5, GREEN, 4, 3, False)
    for i in range(2):
        s = (i+.5)*south.length/2
        window(m, south, s, 9.3, 2.5, 2.5, GREEN, 4, 3, False)
        group(m, south, s, 5.2, .95, 2.1, 2, .2, frame=GREEN, rows=3)
        window(m, south, s, 1.1, 1, 1.6, GREEN)
        window(m, east, 3+i*4.6, 9.3, 2.4, 2.5, GREEN, 4, 3, False)
    window(m, east, 1.9, 5.2, 1.3, 2.1, GREEN, 2, 3)
    # Shallow terrace bay toward Guadalupe, and the south entrance bay.
    m.box(-23.1, -23.4, BASE, 3.1, 12.1, 8.5-BASE, STONE, top="cfc3a9")
    f = m.wall((-24.65, -17.35), (-24.65, -29.45))
    f.box(f.length/2, BASE, f.length+.2, .3, .2-BASE, GRANITE, .06)
    f.box(f.length/2, 3.95, f.length+.2, .36, .3, PALE, .06)
    for i in range(3):
        group(m, f, 2.2+i*3.85, 5.2, .95, 2.1, 2, .2, frame=GREEN, rows=3)
        window(m, f, 2.2+i*3.85, .8, 2, 2.6, GREEN, 3, 3)
    railing(m, (-24.4, -17.5), (-24.4, -29.3), 8.5, 26, .85)
    balcony(m, m.wall((x1, -28.6), (x1, -22.9)), 2.1, door=True)
    for i in range(6):
        m.box(-7.9+i*.36, -25.75, BASE, .4, 3.5, 3.65-.33*i, GRANITE)


def porch(m):
    """Open east side of the court with a roof terrace between two pylons."""
    x0, x1 = 20.3, 27.35
    mx, w = (x0+x1)/2, x1-x0
    for y0, y1 in ((-4.2, 0), (14.4, 18.3)):
        my, d = (y0+y1)/2, y1-y0
        m.box(mx, my, BASE, w, d, 8.55-BASE, STONE, top="c9bda4")
        for z, h, o in [(4.05, .3, .22), (8.3, .4, .42)]:
            m.box(mx, my, z, w+o, d+o if z > 8 else d+.1, h, PALE)
        for x in (x0+.35, x1-.35):
            m.box(x, my, 8.7, .7, d-.3, .72, PALE)
        for f in (m.wall((x1, y0), (x1, y1)), m.wall((x0, y1), (x0, y0))):
            window(m, f, d/2, 5.2, 1.2, 2.2, TRIM, 2, 4)
    with m.drape():
        m.box(mx+2.4, 7.2, -.3, w+6, 14.4, .52, pavers("d5c8ad"), bottom=False)
    m.box(mx, 7.2, 3.35, w, 14.4, .85, STONE, top="cdc8bc")
    for x, s in ((x0, -1), (x1, 1)):
        m.box(x+s*.02, 7.2, 4.05, .5, 14.4, .3, PALE)
        for i in range(4):
            y = .45+i*4.5
            m.box(x-s*.42, y, .12, .8, .85, 3.25, STONE)
            m.box(x-s*.42, y, 3.02, 1, 1.05, .24, PALE)
            m.box(x-s*.3, y, 4.35, .55, .8, 1.12, PALE)
        for i in range(3):
            y = .45+i*4.5
            railing(m, (x-s*.3, y+.4), (x-s*.3, y+4.1), 4.35, 8)
    for y in (2.7, 11.7):
        m.light(mx, y, 2.6, 6, "ffd597")


def court(m):
    """Four palms, corner magnolias and a tiled pool on crossing paths."""
    px, py = 6.3, 7.7
    with m.drape():
        # One lawn covers the survey's walks, with flagstones laid above it.
        m.box(6.6, 7.1, -.2, 27, 21.6, .48, "6f9a50", bottom=False)
        m.box(px, py, -.1, 26.4, 2.7, .45, pavers("c9bda4"), bottom=False)
        m.box(px, 1.6, -.1, 3.2, 9.4, .45, pavers("c9bda4"), bottom=False)
        m.box(px, 13.3, -.1, 3.2, 8.4, .45, pavers("c9bda4"), bottom=False)
        m.box(px, py, -.1, 7.4, 5.8, .49, pavers("c9bda4"), bottom=False)
        m.box(px, py, 0, 5.4, 3.8, .62, PALE, top="e6dbc1", bottom=False)
        m.box(px, py, .5, 4.2, 2.6, .17, "9aa77a", bottom=False)
        for x, y in ((1.6, 9.9), (1.6, 5.5), (11, 9.9), (11, 5.5)):
            m.box(x, y, .1, 1.6, .7, .7, PALE, bottom=False)
        for x, y, h in ((2.9, 12.3, 12), (10.4, 11.9, 12), (3.2, 2.8, 12), (10, 2.9, 13.6)):
            m.tree(x, y, 0, h, "Washingtonia palm")
        for x, y in ((-4, 14.6), (-4, .2), (16.6, 14.4), (16.7, .4)):
            m.tree(x, y, 0, 8.2, "Magnolia")
        if m.detail:
            for x in (0, 12.6):
                bench(m, x, 16.6, .28, 2.2)
                bench(m, x, -2.4, .28, 2.2)
            for i in range(7):
                shrub(m, -4+i*3.3, -3.1, .2, .55, leaf("5f7d45"), 6)
        # Clipped hedges behind low walls along the West Mall front.
        for x, w in ((2.3, 13), (18.6, 15), (-21.3, 4.2)):
            m.box(x, 28.5 if x > 0 else 28.4, -.4, w, 1.2, 1.35, leaf("58773f"), bottom=False)
            m.box(x, 29.4 if x > 0 else 29.3, -.4, w+.3, .35, 1, PALE, bottom=False)


def build(m):
    west_range(m)
    north_wing(m)
    tower(m)
    south_block(m)
    southeast_pavilion(m)
    southwest_wing(m)
    porch(m)
    court(m)
