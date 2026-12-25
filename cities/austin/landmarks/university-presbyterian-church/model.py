"""University Presbyterian Church · Austin, Texas.

Two gabled wings and a two-storey range make a U around a shaded court.
Local axes follow the walls. Heights count from the paved court, and LIFT sets
that level on the map's smoother terrain. The land falls about two metres to
West 22nd Street, so the walls continue below zero.
"""
from math import cos, pi, sin
from art import brick, clay, glass, lit_stone, metal, pavers, rectangle, warm

FOOTPRINT = [(-19.2, 20.4), (-18.7, 17.6), (-3.2, 17.6), (-1.3, 20), (-1.5, -5), (4.3, -5.2),
             (4.3, -12.9), (-20.8, -12.9), (-20.9, -34.9), (-15.6, -34.9), (-15.5, -31.6),
             (8.9, -31.7), (8.9, -39.3), (14.8, -39.4), (15, -8), (14.7, 35.3), (-19.2, 35.3)]

PLACE = {'name': 'University Presbyterian Church',
 'at': [-97.742546, 30.2855075],
 'angle': -4.45,
 'group': 'attraction',
 'view': [-3, -7, 4, 19.25, 45, 12],
 'detail': 60,
 'replace': [FOOTPRINT],
 'waterCut': [[-7, 40.6, 14, 12.4]],
 'anchor': [-3, -22, 15.6]}

LIFT = .5
BASE = -4
WALL = brick("d6ad7e")
PALE = brick("e4caa2")
STONE = lit_stone("eadcbd")
TILE = clay("a9604d")
RIDGE = "935040"
GUTTER = metal("4f655c")
FRAME = "e8dfca"
IRON = "d8d2c3"
WOOD = "8a5a35"
DARK = glass("3f5260")
STAIN = glass("35505f")
ROOM = warm("5b5347")


def pane(key, dark=DARK):
    """A few occupied rooms, the same ones at both levels of detail."""
    return ROOM if (key*7+key//3) % 6 == 1 else dark


def slope(m, along, a, b, ridge, edge, top, low, *, over=.5):
    """One pitch, with its gutter. `along` names the direction of the ridge."""
    sign = 1 if edge > ridge else -1
    out = edge+sign*over
    drop = low-(top-low)/abs(edge-ridge)*over

    def p(u, v, z):
        return (u, v, z) if along == "x" else (v, u, z)
    ring = [p(a, ridge, top), p(b, ridge, top), p(b, out, drop), p(a, out, drop)]
    if (sign > 0) == (along == "x"):
        ring.reverse()
    m.quad(*ring, TILE)
    c, w = (a+b)/2, b-a
    if along == "x":
        m.box(c, out-sign*.07, drop-.24, w, .16, .22, GUTTER)
    else:
        m.box(out-sign*.07, c, drop-.24, .16, w, .22, GUTTER)


def coping(w, half, low, top, *, lift=.42, thick=.5, paint=STONE):
    """A raised masonry verge on a gable end."""
    m = w.model
    for a, b in ((half-half, half), (half, half*2)):
        za, zb = (low, top) if a == 0 else (top, low)
        f = [w.pt(a, za-.1, .12), w.pt(b, zb-.1, .12), w.pt(b, zb+lift, .12), w.pt(a, za+lift, .12)]
        r = [w.pt(a, za-.1, .12-thick), w.pt(b, zb-.1, .12-thick),
             w.pt(b, zb+lift, .12-thick), w.pt(a, za+lift, .12-thick)]
        m.quad(*f, paint)
        m.quad(f[3], f[2], r[2], r[3], paint)
        m.quad(r[1], r[0], r[3], r[2], paint)
    for a, z in ((0, low), (2*half, low)):
        w.box(a+(.3 if a == 0 else -.3), z-.55, .75, .7, 1.05, paint, -.12)


def gable(w, low, top, paint=WALL):
    c = w.length/2
    w.model.tri(w.pt(0, low), w.pt(w.length, low), w.pt(c, top), paint)


def arched(w, s, z, width, h, fill, *, rim=.24, trim=PALE, bars=0, sill=True):
    m = w.model
    n = 10 if m.detail else 5
    if m.detail:
        w.arch(s, z, width+2*rim, h+rim, trim, .05, n)
    w.arch(s, z, width, h, fill, .09, n)
    if m.detail:
        if sill:
            w.box(s, z-.16, width+.5, .3, .16, STONE, .08)
        for j in range(bars):
            w.panel(s, z+(h-width*.5)*(j+1)/(bars+1), width, .055, FRAME, .12)


def pair(w, s, z, fill, *, width=.98, h=2.15):
    """Two arched casements below one shallow masonry arch."""
    m = w.model
    if m.detail:
        w.arch(s, z, 2.75, 3.0, PALE, .04, 12)
        w.box(s, z-.17, 2.7, .3, .17, STONE, .08)
        w.panel(s, z+h-.28, .3, .8, STONE, .075)
    for d in (-.62, .62):
        w.arch(s+d, z, width, h, FRAME, .07, 8 if m.detail else 4)
        w.arch(s+d, z+.07, width-.16, h-.15, fill, .1, 8 if m.detail else 4)
        if m.detail:
            w.panel(s+d, z+.07, .06, h-.2, FRAME, .125)
            w.panel(s+d, z+h*.52, width-.1, .055, FRAME, .125)


def casement(w, s, z, width, h, fill, lights=2):
    m = w.model
    w.panel(s, z, width, h, FRAME, .06)
    if not m.detail:
        w.panel(s, z+.08, width-.16, h-.16, fill, .1)
        return
    each = (width-.1)/lights
    for i in range(lights):
        w.panel(s-width/2+.05+each*(i+.5), z+.09, each-.1, h-.18, fill, .1)
    w.panel(s, z+h*.5, width-.1, .05, FRAME, .125)
    w.box(s, z-.13, width+.3, .24, .13, STONE, .07)


def portal(w, s, z, width, h, door, *, ring=.32, transom=None):
    """A round doorway with a stone surround and an outer brick arch."""
    m = w.model
    n = 12 if m.detail else 6
    if m.detail:
        w.arch(s, z, width+2*ring+.9, h+ring+.45, PALE, .05, n)
    w.arch(s, z, width+2*ring, h+ring, STONE, .09, n)
    w.arch(s, z, width, h, door, .13, n)
    if transom:
        # The door leaves stop at the spring of the arch, glazing fills the rest.
        w.panel(s, z, width, h-width/2, transom, .16)
    if m.detail:
        w.panel(s, z, .07, h-.1, STONE if transom else "5e3a24", .19)
        w.panel(s, z+h-width/2, width, .08, STONE if transom else "5e3a24", .19)


def arcade(m, w, count, z, spring, r, top, depth=.55):
    """Open round arches on square brick piers."""
    step = w.length/count
    n = 10 if m.detail else 5
    for i in range(count+1):
        width = step-2*r if 0 < i < count else step/2-r
        s = i*step+(width/2 if i == 0 else -width/2 if i == count else 0)
        w.box(s, BASE, width, depth, spring-BASE, WALL, -depth/2)
        if m.detail:
            w.box(s, spring-.14, width+.1, depth+.1, .16, PALE, -depth/2)
    for i in range(count):
        c = (i+.5)*step
        pts = [(c-step/2, spring)]+[(c-r*cos(pi*j/n), spring+r*sin(pi*j/n)) for j in range(n+1)]+[(c+step/2, spring)]
        for (a, za), (b, zb) in zip(pts, pts[1:]):
            if b-a > 1e-6:
                for o, flip in ((0, False), (-depth, True)):
                    q = [w.pt(a, za, o), w.pt(b, zb, o), w.pt(b, top, o), w.pt(a, top, o)]
                    m.quad(*(q[::-1] if flip else q), WALL)
            m.quad(w.pt(a, za, -depth), w.pt(b, zb, -depth), w.pt(b, zb), w.pt(a, za), PALE)
        if m.detail:
            for j in range(n):
                p = [w.pt(c-rr*cos(pi*k/n), spring+rr*sin(pi*k/n), .04)
                     for rr, k in ((r, j), (r, j+1), (r+.3, j+1), (r+.3, j))]
                m.quad(*p, PALE)


def brackets(w, z, pitch=1.5):
    """Curved timber outriggers, simplified to short blocks."""
    if w.model.detail:
        n = round(w.length/pitch)
        for i in range(n):
            w.box((i+.5)*w.length/n, z-.66, .13, .42, .25, WOOD, .2)


def corbels(w, low, top, count=9):
    """Small stepped arches below a gable verge."""
    c = w.length/2
    for i in range(count*2):
        s = (i+.5)*w.length/(2*count)
        z = low+(top-low)*(1-abs(s-c)/c)
        w.panel(s, z-1.05, w.length/(4*count), .52, PALE, .06)


def sanctuary(m):
    x0, x1, y0, y1, ridge, low, top = -21, 15, -31.7, -12.7, -22.2, 9, 14.95
    m.prism(rectangle((x0+x1)/2, ridge, x1-x0, y1-y0), BASE, low, WALL, cap=False)
    for edge in (y0, y1):
        slope(m, "x", x0+.1, x1-.1, ridge, edge, top, low)
    m.box((x0+x1)/2, ridge, top-.07, x1-x0-.8, .32, .17, RIDGE)
    south = m.wall((x0, y0), (x1, y0))
    north = m.wall((x1, y1), (x0, y1))
    west = m.wall((x0, y1), (x0, y0))
    east = m.wall((x1, y0), (x1, y1))
    for w in (west, east):
        gable(w, low, top)
        coping(w, w.length/2, low, top, paint=PALE)
    # Five tall lights between the two porches on 22nd Street. The one by the
    # entrance drops furthest. Glass is abstract and carries no artwork.
    for i, s in enumerate((7.7, 12.45, 17.2, 21.95, 26.7)):
        z = .55 if i == 0 else 1.5
        arched(south, s, z, 1.25, 7.0-z, pane(i+4, STAIN), bars=7 if i == 0 else 6)
    for i, s in enumerate((13.2, 17.4, 21.6, 25.8)):
        arched(north, s, 2.2, 1.2, 4.9, pane(i+12, STAIN), bars=5)
    if m.detail:
        for s in (6.05, 14.85, 24.4, 29.6):
            south.box(s, BASE, .16, .18, low-BASE-.35, GUTTER, .09)
        for s in (9.5, 13, 16.5, 20, 23.5):
            south.panel(s, -1.35, 1.35, .72, DARK, .06)
        corbels(west, low, top)
        south.panel(18, -.42, 36, .16, STONE, .05)
    # Street gable: recessed twin columns of narrow lights.
    for c in (6.2, 12.8):
        for j, z in enumerate((1.4, 4.1, 6.8)):
            for d in (-.55, .55):
                arched(west, c+d, z, .74, 1.75, pane(int(c)+j, STAIN), rim=.14, sill=False)
    for s in (5, 14):
        casement(east, s, 5.8, 1.5, 1.6, pane(int(s)), 2)


def porches(m):
    # Main entrance, set forward on 22nd Street at the San Antonio corner.
    for y0, y1, front in ((-35.5, -31.7, True), (-12.7, -9.5, False)):
        a, b, low, top = -21.1, -15.3, 3.05, 4.9
        c = (a+b)/2
        m.prism(rectangle(c, (y0+y1)/2, b-a, y1-y0), BASE, low, WALL, cap=False)
        w = m.wall((a, y0), (b, y0)) if front else m.wall((b, y1), (a, y1))
        gable(w, low, top)
        for edge in (a, b):
            slope(m, "y", y0-(.32 if front else 0), y1+(0 if front else .32), c, edge, top+.1, low+.1, over=.35)
        for s in (-1, 1):
            m.beam(w.pt(w.length/2, top+.02, .3), w.pt(w.length/2+s*3.2, low-.12, .3), .12, RIDGE, 4)
        portal(w, w.length/2, 0 if front else .1, 2.05, 2.85,
               pane(7, STAIN) if front else glass("35424a"),
               transom=None if front else WOOD)
        side = m.wall((a, y1), (a, y0))
        arched(side, side.length/2, .5, .8, 1.75, DARK, rim=.18)
        if front:
            if m.detail:
                for s in (-1, 1):
                    w.box(2.9+s*2.15, 1.5, .24, .22, .55, "e9e0c9", .16)
                w.panel(1.02, .55, 1.1, .85, "3c4a4c", .1)
            n = 6 if m.detail else 3
            for j in range(n):
                w.box(2.9, BASE, 3.7, 2.2/n, -.01-1.5*j/n-BASE, "b9b1a0", 2.2*(j+.5)/n)
            for s in (-1, 1):
                w.box(2.9+s*2.15, BASE, .6, 2.1, .35-BASE, WALL, 1.05, top=STONE)
            m.light(*w.pt(2.9, 1.8, 1.0), 4.2, "ffcf8e")
    # Service court at the alley end. A thin gabled screen hides the plant.
    west, east, front, back = 8.9, 14.8, -40.3, -31.7
    c = (west+east)/2
    m.box(c, -36, BASE, east-west-.7, 7.5, 1.4-BASE, "8d8a83")
    for y0, y1 in ((front, front+1.9), (-34.1, back)):
        m.prism(rectangle(c, (y0+y1)/2, east-west, y1-y0), BASE, 4.1, WALL, cap=False)
        for x in (west, east):
            slope(m, "y", y0-.3, y1+(.12 if y0 == front else 0), c, x, 6.0, 4.2, over=.32)
        for w in (m.wall((west, y0), (east, y0)), m.wall((east, y1), (west, y1))):
            gable(w, 4.1, 5.9)
    f = m.wall((west, front), (east, front))
    for s in (-1, 1):
        m.beam(f.pt(2.95, 5.92, .28), f.pt(2.95+s*3.25, 3.95, .28), .13, "5b4035", 4)
    portal(f, 1.85, -1.65, 1.65, 2.7, "805a55", ring=.27)
    # Pierced brickwork, drawn as a square-celled cross. A backing in the
    # average tone keeps it steady when the cells shrink below a pixel.
    f.panel(2.95, 1.59, .59, 2.55, "7d5f47", .035)
    for s in (-1, 1):
        f.panel(2.95+s*.895, 2.59, 1.2, .55, "7d5f47", .035)
    if m.detail:
        for i in range(-7, 8):
            for j in range(-6, 7):
                if abs(i) <= 1 or -1 <= j <= 1:
                    f.panel(2.95+i*.2, 2.8+j*.2, .12, .12, "5b4435", .06)
    for x, y in ((west, 1), (east, -1)):
        lo, hi = front+1.9, -34.1
        m.box(x+y*.16, (lo+hi)/2, BASE, .32, hi-lo, (3.6 if y > 0 else 2.6)-BASE, WALL, top=STONE)
    s = m.wall((west, -34.1), (west, front+1.9))
    for k in range(3):
        u = s.length*(k+.5)/3
        s.panel(u, 1.1, .98, 2.05, "7d5f47", .04)
        if m.detail:
            for i in range(5):
                for j in range(10):
                    s.panel(u+(i-2)*.185, 1.17+j*.195, .118, .125, "49382f", .06)


def range_and_link(m):
    # Main two-storey range. Its pitch dies into the north wing in two valleys.
    x0, x1, y0, y1, c, low, top = -1.5, 15.1, -5.2, 20.1, 7, 7.95, 12.45
    m.prism(rectangle((x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0), BASE, low, WALL, cap=False)
    for edge in (x0, x1):
        slope(m, "y", y0+.1, y1, c, edge, top, low)
    # Triangles above the north eaves, meeting at the two ridges.
    for edge in (x0, x1):
        far = edge+(.5 if edge > c else -.5)
        zf = low-(top-low)/abs(edge-c)*.5
        t = [(c, 27.9, top), (c, 20.1, top), (far, 20.1, zf)]
        m.tri(*(t[::-1] if edge > c else t), TILE)
    m.box(c, 11.4, top-.07, .32, 32.8, .17, RIDGE)
    south = m.wall((x0, y0), (x1, y0))
    gable(south, low, top)
    coping(south, south.length/2, low, top, paint=PALE)
    m.box(11.1, 13.3, 8.5, 1.05, 1.05, 4.5, WALL, top="5d4e44")
    m.box(11.1, 13.3, 12.8, 1.25, 1.25, .3, STONE, top="5d4e44")
    court = m.wall((x0, y1), (x0, y0))
    brackets(court, low)
    for i, s in enumerate((5.1, 8.8, 12.5, 16.2)):
        if i:
            pair(court, s, 1.35, pane(i+1))
        casement(court, s, 5.55, 1.75, 1.45, pane(i+8))
    portal(court, 19.7, .75, 2.0, 3.5, WOOD)
    casement(court, 19.7, 5.55, 2.6, 1.45, ROOM, 3)
    casement(court, 23.3, 3.05, 1.6, 2.75, pane(6), 2)
    casement(court, 23.3, .5, 1.6, .95, DARK, 2)
    for j in range(5 if m.detail else 2):
        n = 5 if m.detail else 2
        court.box(19.7, BASE, 3.1, 1.7/n, .72-.7*j/n-BASE, "b4aa9a", 1.7*(j+.5)/n)
    for s in (-1, 1):
        court.box(19.7+s*1.75, BASE, .4, 1.6, 1-BASE, WALL, .8, top=STONE)
    m.light(*court.pt(19.7, 3.4, 1.1), 4.5, "ffcf8e")
    if m.detail:
        for s in (10.65, 17.9, 24.85):
            court.box(s, 0, .15, .17, low-.35, GUTTER, .09)
    east = m.wall((x1, y0), (x1, y1))
    for i in range(6):
        for j, z in enumerate((1.6, 5.4)):
            casement(east, 2.4+i*4.1, z, 1.7, 1.6, pane(3*i+j+2))
    # Lower link to the 1950s sanctuary, set back behind the court.
    a, b, lo, hi, mid = 4.2, 14.4, -12.7, -5.2, 9.0
    m.prism(rectangle((a+b)/2, (lo+hi)/2, b-a, hi-lo), BASE, 7.6, PALE, cap=False)
    for edge in (a, b):
        slope(m, "y", -15.35 if edge == a else -15.3, hi, mid, edge, 10.55, 7.6, over=.35)
    w = m.wall((a, hi), (a, lo))
    for i, s in enumerate((2.1, 5.5)):
        pair(w, s, 1.35, pane(i+16))
        casement(w, s, 5.25, 2, 1.4, pane(i+19), 3)


def fellowship(m):
    # The 1926 north wing, with a tiled walk in front of its hall.
    x0, x1, y0, y1, ridge, low, top = -19.4, 14.8, 20.1, 35.5, 27.9, 7.95, 12.47
    m.prism(rectangle((x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0), BASE, low, WALL, cap=False)
    slope(m, "x", x0+.1, x1-.1, ridge, y1, top, low)
    slope(m, "x", x0+.1, -2.0, ridge, y0, top, low)
    # The remaining court pitch runs under the main range as a hidden plane.
    m.quad((-2, y0-.1, low-.05), (x1-.1, y0-.1, low-.05), (x1-.1, ridge, top), (-2, ridge, top), TILE)
    m.box((x0+x1)/2, ridge, top-.07, x1-x0-.8, .32, .17, RIDGE)
    west = m.wall((x0, y1), (x0, y0))
    east = m.wall((x1, y0), (x1, y1))
    for w in (west, east):
        gable(w, low, top)
        coping(w, w.length/2, low, top)
    # A broad blind arch and two small lights on San Antonio Street.
    c = west.length/2
    west.arch(c, .4, 5, 8.0, STONE, .05, 14 if m.detail else 7)
    west.arch(c, .4, 4.5, 7.75, PALE, .09, 14 if m.detail else 7)
    for s in (c-5, c+5):
        arched(west, s, 1.6, .85, 1.8, pane(int(s)+3), rim=.18)
    if m.detail:
        corbels(west, low, top, 8)
    casement(east, c, 5.4, 1.8, 1.6, pane(5))
    north = m.wall((x1, y1), (x0, y1))
    brackets(north, low)
    for i in range(9):
        s = 2.5+i*3.65
        casement(north, s, 5.5, 1.55, 1.35, pane(i+23))
    for i, s in enumerate((13.4, 18.5, 23.6, 28.7)):
        # Broad arched windows with three lights and mullions.
        arched(north, s, .95, 2.4, 3.2, pane(i+30), rim=.3)
        if m.detail:
            for d in (-.4, .4):
                north.panel(s+d, .95, .1, 2.9, WOOD, .13)
            north.panel(s, 2.75, 2.4, .12, WOOD, .13)
    for s in (2.5, 5.6):
        casement(north, s, 1.4, 1.3, 1.6, DARK)
    north.panel(9.2, .2, 1.8, 2.7, "3a3631", .08)
    if m.detail:
        for s in (11, 16, 21, 26.1):
            north.box(s, 2.5, .3, .24, .75, "3e3a33", .14)
    hall = m.wall((x0, y0), (-1.5, y0))
    for i in range(4):
        casement(hall, 2.8+i*4.3, 5.55, 1.75, 1.35, pane(i+40))
    for i, s in enumerate((7.5, 13.4, 16.4)):
        hall.panel(s, .72, 1.75, 2.55, "4c3426", .06)
        hall.panel(s, 1.5, 1.2, 1.6, ROOM if i == 1 else DARK, .1)
    # Six open arches carry a shallow tiled lean-to.
    a, b, front = -19.1, -2.6, 17.4
    walk = m.wall((a, front), (b, front))
    m.box((a+b)/2, (front+y0)/2, BASE, b-a-.2, y0-front-.1, .7-BASE, "8f5140")
    arcade(m, walk, 6, .7, 2.72, 1.08, 4.32)
    side = m.wall((a, y0), (a, front))
    arcade(m, side, 1, .7, 2.72, .95, 4.32)
    m.quad((a-.3, front-.6, 4.3), (b+1.0, front-.6, 4.3), (b+1.0, y0, 5.12), (a-.3, y0, 5.12), TILE)
    m.box((a+b)/2+.35, front-.6, 4.08, b-a+1.3, .16, .24, GUTTER)
    for x in (a-.3,):
        m.tri((x, y0, 4.2), (x, front-.6, 4.2), (x, y0, 5.12), WALL)
    m.box(a+.1, front+.3, 4.1, .75, 1.0, 1.05, WALL, top=STONE)
    n = 4 if m.detail else 2
    for j in range(n):
        walk.box(11.1, BASE, 5.1, 1.5/n, .68-.65*j/n-BASE, "8f5140", 1.5*(j+.5)/n)
    for s in (7.1, 15.1):
        walk.box(s, BASE, 2.6, 1.4, 1.25-BASE, WALL, .85, top=STONE)
    for s in (4, 9.6, 15):
        m.light(*walk.pt(s, 3.3, -1.4), 3.8, "ffc980")


def courts(m):
    """Brick paving, and the curved edge of the sunken court to the north.

    The real floor lies about three metres down. The map surface is solid, so
    a dark floor inside a low wall and railing stands in for it.
    """
    rim = [(-12.9, 35.6), (-13.1, 42.4), (-11.8, 44.2), (-9.6, 45.5), (-6.8, 46.1),
           (-4, 45.5), (-2.1, 44.4), (-1.2, 42.6), (-1.8, 40), (-1.3, 37.8), (-.4, 35.6)]
    with m.drape():
        m.cap([(-18.6, -9.3), (-15.1, -9.3), (-15.1, -12.6), (4.1, -12.6), (4.1, -5.3), (-1.8, -5), (-1.8, 16.6), (-18.6, 16.6)],
              .11, pavers("a5705c"))
        m.cap(rim[::-1], .1, pavers("7c5a4d"))
        for a, b in zip(rim[1:], rim):
            w = m.wall(a, b)
            c = w.length/2
            w.box(c, -.4, w.length+.12, .34, .85, WALL, top=STONE)
            if m.detail:
                w.box(c, 1.38, w.length+.05, .08, .07, IRON)
                n = max(2, round(w.length/.75))
                for i in range(n):
                    w.box((i+.5)*w.length/n, .45, .055, .055, .95, IRON)


def build(m):
    sanctuary(m)
    porches(m)
    range_and_link(m)
    fellowship(m)
    m.faces = [(*[(x, y, z+LIFT) for x, y, z in face[:3]], face[3]) for face in m.faces]
    m.lights = [(x, y, z+LIFT, *rest) for x, y, z, *rest in m.lights]
    courts(m)
