"""The Driskill · Austin, Texas."""
from math import cos, pi, sin
from art import brick, glass, metal, rectangle, shingle, window
from architecture import mechanical
from details import hip

PLACE = {'name': 'The Driskill',
 'at': [-97.74165861, 30.26824782],
 'angle': -17.86,
 'group': 'building',
 'order': 5,
 'view': [2, -10, 14, 18.6, 52, -22],
 'detail': 67,
 'replace': [[-0.91, 1.82, 3, 3]],
 'anchor': [-16, 26, 53]}

BRICK = brick("b0866d")
TAN = brick("c19f86")
STONE = "f4ead5"
CREAM = "e9dcc0"
STUCCO = "d8d2c6"
SLATE = shingle("90979d")
ROOF = "c3c5c4"
DARK = glass("38434b")
ROOM = window("3c444a")
SHADE = "4b3a35"
EAVE = 20.2


def room(*key):
    """The same scattered rooms are occupied at both detail levels."""
    a, b, c = key
    return ROOM if (a*37+b*23+c*59+a*b*7) % 11 < 3 else DARK


def opening(w, u, z, wide, h, rise, paint, out, n=6):
    """An upright opening with a round or shallow curved head."""
    if not w.model.detail and wide < 1.6:
        w.panel(u, z, wide, h-rise*.3, paint, out)
        return
    n = n if w.model.detail else 4
    spring = z+h-rise
    w.panel(u, z, wide, h-rise, paint, out)
    pts = [w.pt(u+wide/2*cos(pi*i/n), spring+rise*sin(pi*i/n), out) for i in range(n+1)]
    for i in range(1, n):
        w.model.tri(pts[0], pts[i], pts[i+1], paint)


def hooded(w, u, z, wide, h, rise, paint, thick=.34, out=0., n=6):
    """Rough limestone voussoirs behind a dark sash."""
    foot = .42 if rise < wide*.4 else .1
    if w.model.detail or wide > 1.6:
        opening(w, u, z+h-rise-foot, wide+2*thick, rise+thick+foot, rise+thick, STONE, out+.09, n)
    opening(w, u, z, wide, h, rise, paint, out+.15, n)


def gable(w, u, half, z, apex, depth, ridge, out=0., face=BRICK, trim=.17):
    """A masonry gable whose slate roof runs back to a hipped end."""
    m = w.model
    def p(s, back, h): return w.pt(u+s, h, out-back)
    m.tri(p(-half, 0, z), p(half, 0, z), p(0, 0, apex), face)
    m.quad(p(half, 0, z), p(half, depth, z), p(0, ridge, apex), p(0, 0, apex), SLATE)
    m.quad(p(-half, depth, z), p(-half, 0, z), p(0, 0, apex), p(0, ridge, apex), SLATE)
    m.tri(p(half, depth, z), p(-half, depth, z), p(0, ridge, apex), SLATE)
    if m.detail or half > 3:
        m.rail([p(-half-.1, -.04, z), p(0, -.04, apex+.08), p(half+.1, -.04, z)], trim, STONE, 4)


def balustrade(m, path, z):
    """Turned balusters between a plinth and a broad handrail."""
    for a, b in zip(path, path[1:]):
        w = m.wall(a, b)
        w.box(w.length/2, z+.78, w.length+.2, .24, .17, STONE)
        if not m.detail:
            w.panel(w.length/2, z, w.length, .78, CREAM, .05)
            continue
        w.box(w.length/2, z, w.length, .2, .12, STONE)
        n = max(2, round(w.length/.56))
        for i in range(n):
            m.column(*w.xy((i+.5)*w.length/n), z+.12, .1, .66, STONE, 4, cap=False)


def ledge(w, u, z, wide, deep, out=0.):
    """A bracketed corner balcony."""
    w.box(u, z-.34, wide, deep, .34, STONE, out+deep/2)
    pts = [w.xy(u-wide/2+.12, out), w.xy(u-wide/2+.12, out+deep-.12),
           w.xy(u+wide/2-.12, out+deep-.12), w.xy(u+wide/2-.12, out)]
    balustrade(w.model, pts, z)
    if w.model.detail:
        for s in (-1, 1):
            w.box(u+s*(wide/2-.3), z-1.0, .3, deep*.55, .66, STONE, out+deep*.27)


def wing_bay(w, u, wide, key):
    """Arcade, one broad sash, a pair, then a row of four small arches."""
    hooded(w, u, -.2, min(3.1, wide-1.35), 4.95, min(3.1, wide-1.35)/2,
           ROOM if key % 3 == 0 else DARK, .46, n=8)
    hooded(w, u, 6.75, 1.55, 2.95, .4, room(key, 1, 0), .4)
    for s in (-1, 1):
        hooded(w, u+s*.68, 11.1, .94, 2.75, .47, room(key, 2, s+1), .3)
    for i in range(4):
        hooded(w, u+(i-1.5)*.86, 16.0, .56, 2.05, .28, room(key, 3, i//2), .16, n=4)


def gable_bay(w, u, wide, key, depth):
    """The narrow dated bays carry stone piers up to a small crested gable."""
    hooded(w, u, -.2, min(3.1, wide-1.35), 4.95, min(3.1, wide-1.35)/2, DARK, .46, n=8)
    w.box(u, 6.1, 4.3, .5, 14.2, BRICK, .2)
    for z, floor in ((6.75, 1), (11.1, 2)):
        w.panel(u, z-.15, 2.6, 3.0, STONE, .49)
        for i in (-1, 0, 1):
            w.panel(u+i*.8, z, .58, 2.55, room(key, floor, 0), .53)
    w.panel(u, 9.75, 2.6, 1.25, STONE, .49)
    hooded(w, u, 15.3, 2.35, 3.55, 1.17, room(key, 3, 1), .38, .43, 8)
    if w.model.detail:
        for s in (-1, 1):
            w.box(u+s*1.92, 10.9, .4, .3, 7.3, STONE, .55)
        w.panel(u, 15.3, .12, 3.3, STONE, .6)
        w.panel(u, 17.25, 2.3, .12, STONE, .6)
        w.box(u, 20.45, .72, .16, .85, STONE, .5)
    gable(w, u, 2.3, 20.0, 22.3, depth, depth-2.3, .45)


def corner(m, w):
    """Cut corners are stacked entrances with three stone balconies."""
    u = w.length/2
    w.box(u, -3, 4.7, .7, 23.4, BRICK, .1)
    hooded(w, u, -.2, 2.5, 4.9, 1.25, ROOM, .5, .45, 8)
    for i, (z, h) in enumerate(((6.2, 3.3), (10.75, 3.05), (15.35, 2.75))):
        hooded(w, u, z, 1.75, h, .5 if i == 0 else .87, room(i, 2, 1), .45+.17*(i == 2), .45)
        ledge(w, u, z, 3.7, 1.35, .45)
    gable(w, u, 2.45, 20.4, 22.75, 7.6, 5.6, .46)
    if m.detail:
        for s in (-1, 1):
            m.column(*w.xy(u+s*2.25, .5), 15.6, .2, 5.2, STONE, 6)
        w.panel(u, 20.3, 4.7, .22, STONE, .5)
        ring = [w.pt(u+.42*cos(pi*i/4), 21.35+.42*sin(pi*i/4), .5) for i in range(8)]
        for i in range(1, 7):
            m.tri(ring[0], ring[i], ring[i+1], STONE)


def finial(m, x, y, z):
    """The shaft and an abstracted portrait finial, without likeness."""
    m.column(x, y, z-3.1, .27, 3.5, STONE, 6)
    m.column(x, y, z+.4, .5, .3, STONE, 6)
    m.lathe(x, y, [(.42, z+.7), (.5, z+1.05), (.2, z+1.3), (.34, z+1.6), (0, z+1.95)], STONE, 6)


def pavilion(m, w, u, depth, porch=0.):
    """A great gable above the recessed loggia and two porch decks."""
    w.box(u, -3, 11.1, .9, 24.4, BRICK, .1)
    out = .56
    if porch:
        w.panel(u, -.7, 9.0, 5.6, DARK, out)
        hooded(w, u, -.4, 3.5, 4.8, 1.75, ROOM, .4, out, 8)
        w.panel(u, 6.2, 9.0, 3.6, SHADE, out)
        for i in (-1, 0, 1):
            w.panel(u+i*2.7, 6.3, 1.65, 3.05, ROOM if i == 0 else DARK, out+.04)
    else:
        for i in (-1, 0, 1):
            hooded(w, u+i*3.3, -.2, 2.3, 4.7, 1.15, DARK, .4, out)
            hooded(w, u+i*3.3, 6.75, 1.55, 2.95, .4, room(i+2, 5, 1), .4, out)
    # Stone frame and the glazed third-floor parlour.
    w.panel(u, 10.55, 10.2, 4.35, STONE, out)
    for i in (-1, 0, 1):
        w.panel(u+i*2.92, 10.75, 2.6, 3.35, ROOM if i == 1 else DARK, out+.05)
    for s in (-1, 1):
        w.box(u+s*4.95, 10.5, .85, .4, 7.4, STONE, out+.12)
        hooded(w, u+s*3.35, 15.4, 1.7, 3.05, .85, DARK, .34, out)
    hooded(w, u, 15.4, 3.7, 4.05, 1.85, SHADE, .52, out, 10)
    opening(w, u, 15.4, 1.8, 2.7, .9, ROOM, out+.2)
    w.box(u, 14.75, 9.6, 1.0, .4, STONE, out+.4)
    balustrade(m, [w.xy(u-4.5, out+.75), w.xy(u+4.5, out+.75)], 15.15)
    w.box(u, 20.2, 11.3, .3, .95, STONE, out+.03)
    gable(w, u, 5.6, 21.2, 26.8, depth, depth-5.0, out, trim=.24)
    # Limestone band across the brick gable.
    m.quad(w.pt(u-3.55, 22.85, out+.06), w.pt(u+3.55, 22.85, out+.06),
           w.pt(u+1.95, 24.45, out+.06), w.pt(u-1.95, 24.45, out+.06), STONE)
    finial(m, *w.xy(u, out+.2), 26.6)
    if not porch:
        return
    for z, base in ((5.55, -2.6), (10.0, 6.15)):
        w.box(u, z, 11.3, porch, .6, STONE, out+porch/2-.1, top="b7aa98")
        half = 5.35
        edge = porch-.45
        balustrade(m, [w.xy(u-half, out), w.xy(u-half, out+edge),
                       w.xy(u+half, out+edge), w.xy(u+half, out)], z+.6)
        for s in (-half, -2.75, 2.75, half):
            m.column(*w.xy(u+s, out+edge), base, .31, z-base, STONE, 8 if m.detail else 5, .27, cap=False)
            if m.detail:
                w.box(u+s, z-.32, .95, .95, .32, STONE, out+edge)
                m.column(*w.xy(u+s, out+edge), max(base, -.9), .42, .75, "7c4748", 8, .34)
        if m.detail:
            for s in (-2.75, 2.75):
                m.column(*w.xy(u+s, out+1.4), base, .27, z-base, STONE, 6, cap=False)
    for s in (-2.6, 2.6):
        m.light(*w.xy(u+s, out+2.4), 5.0, 6.2, "ffbd76", True)
        if m.detail:
            m.light(*w.xy(u+s, out+2.4), 9.5, 4.2, "ffbd76", True)


def parapet(m, ring, z, h, paint, thick=.36):
    for w in m.walls(ring):
        w.box(w.length/2, z, w.length, thick, h, paint, -thick/2)


def hotel(m):
    plan = [(-19.6,-40.5), (20,-40.5), (23.6,-36.4), (23.6,9), (19.6,12), (10.2,12),
            (10.2,-2), (-8.5,-2), (-8.5,10.6), (-24.5,10.6), (-24.5,-36.6)]
    m.prism(plan, -3.4, EAVE, BRICK, ROOF)
    walls = m.walls(plan)
    south, southeast, east, northeast, west, southwest = (walls[i] for i in (0,1,2,3,9,10))
    for w in (south, southeast, east, northeast, west, southwest):
        bands = [(5.5, .5), (10.3, .24), (14.75, .26)]
        if m.detail:
            bands += [(6.4, .16), (8.95, .16), (9.65, .16), (12.75, .16), (15.55, .16)]
        for z, h in bands:
            w.panel(w.length/2, z, w.length, h, STONE, .06)
        w.box(w.length/2, 19.15, w.length+.2, .5, 1.3, STONE, .1)
        if m.detail:
            w.box(w.length/2, 20.3, w.length+.3, .72, .18, STONE, .16)
    # South street, both wings have three arches around a gabled middle bay.
    for k, x in enumerate((-17.25, -7.7, 8.2, 17.4)):
        wing_bay(south, x+19.6, 4.5, k+1)
    for k, x in enumerate((-12.45, 12.8)):
        gable_bay(south, x+19.6, 4.6, k+7, 8)
    # Brazos has the longer southern wing.
    for k, y in enumerate((-34.1, -25.4, -20.9, -4.5, 6.1)):
        wing_bay(east, y+36.4, 4.4, k+11)
    for k, y in enumerate((-29.8, .9)):
        gable_bay(east, y+36.4, 4.5, k+17, 9)
    for k, y in enumerate((-34.4, -25.8, -21.3, .7, 5.2)):
        wing_bay(west, 10.6-y, 4.4, k+21)
    for k, y in enumerate((-30.1, -3.7)):
        gable_bay(west, 10.6-y, 4.4, k+27, 9)
    for w in (southeast, northeast, southwest):
        corner(m, w)
    pavilion(m, south, 19.9, 12.2, 5.0)
    pavilion(m, east, 36.4-12.7, 13.2, 4.0)
    pavilion(m, west, 10.6+13.1, 15)
    # The light court keeps a low glazed lobby roof between the rear wings.
    m.prism([(-8.5,-2), (10.2,-2), (10.2,12), (-8.5,12)], -3, 13, BRICK, "a5a7a6")
    m.box(-.1, 3.8, 13, 12.2, 6.5, 1.1, "b5b7b5", top="c6c8c6", bottom=False)
    for i in (5, 6, 7):
        w = walls[i]
        n = round(w.length/3.6)
        for j in range(n):
            opening(w, (j+.5)*w.length/n, 15.1, 1.05, 2.5, .5, room(i, 6, j), .06, 4)
    m.box(-17, 7.4, EAVE, 6.2, 6, 4.4, TAN, top=ROOF, bottom=False)
    # Rooftop plant follows the raised returns between the slate roofs.
    m.box(6.6, -17.3, EAVE, 3.8, 5, 3.9, TAN, top=ROOF, bottom=False)
    mechanical(m, 1, -11.6, EAVE, 4.4, 7.4, 3.6, metal("a9afb1"))
    # Alley service enclosure and its taller northern return.
    m.box(-25.2, -23.5, -2.5, 1.5, 28.4, 6.4, BRICK, top="8d8780", bottom=False)
    m.box(-25.2, 1.2, -2.5, 1.5, 18.8, 12.7, BRICK, top="aaa8a2", bottom=False)


def tower_rows(w, bays, side):
    """Ten hotel floors. A bay is centre, width and optional stone panel."""
    m = w.model
    for j in range(10):
        z = 10.95+3.4*j
        for i, (u, wide, panel, out) in enumerate(bays):
            w.panel(u, z, wide, 1.95, room(side+i, j, i//2+side), out+.06)
            if panel and j and m.detail:
                w.panel(u, z-1.18, wide, .84, STONE, out+.05)
                w.panel(u, z-.99, wide-.4, .46, TAN, out+.075)
                w.panel(u, z-.8, wide-.72, .1, STONE, out+.095)


def annex(m):
    ring = rectangle(-17.65, 26.6, 16.1, 32)
    m.prism(ring, -3, 44.8, TAN, "d3d2cc")
    parapet(m, ring, 44.8, 1, TAN)
    south, east, north, west = m.walls(ring)
    # Two projecting brick piers flank the narrow middle bay above 7th Street.
    for u in (2.75, 13.35):
        north.box(u, 9.9, 5.4, .8, 35.9, TAN, .05)
    tower_rows(north, [(2.75, 1.75, True, .45), (8.05, 1.25, True, 0), (13.35, 1.75, True, .45)], 1)
    for w, first, side in ((east, 29.2, 2), (west, 2.8, 5)):
        step = -1 if w is east else 1
        bays = [(first, 1.6, True, 0)]
        for i in range(5):
            centre = first+step*(4.1+i*4.05)
            bays += [(centre-.75, .95, False, 0), (centre+.75, .95, False, 0)]
        bays.append((first+step*24.2, 1.0, False, 0))
        tower_rows(w, bays, side)
        if m.detail:
            for j in range(10):
                for i in range(5):
                    w.panel(first+step*(4.1+i*4.05), 10.78+3.4*j, 2.7, .15, CREAM, .07)
    # Pierced cast-stone collars stop at the two street corners.
    for w, spans in ((north, ((2.75, 5.5, .47), (13.35, 5.5, .47))),
                     (east, ((29.35, 5.3, .02),)), (west, ((2.65, 5.3, .02),))):
        for u, wide, out in spans:
            for s in (-1, 1):
                x = u+s*(wide/2-.82)
                w.panel(x, 37.55, 1.6, 2.8, STONE, out+.05)
                if m.detail:
                    for i in range(3):
                        for j in range(4):
                            w.panel(x+(i-1)*.48, 37.8+j*.64, .25, .33, SHADE, out+.08)
            w.box(u, 37.1, wide, .35, .35, STONE, out+.1)
            w.box(u, 40.35, wide, .65, .5, STONE, out+.2)
            if m.detail:
                w.panel(u, 43.3, 1.2, .95, STONE, out+.05)
                w.panel(u, 43.5, .75, .55, TAN, out+.08)
    # Pavilion penthouse, stepped lift rooms and roof plant.
    m.box(-17.8, 37, 44.8, 10, 8.7, 3.4, CREAM, bottom=False)
    for w in m.walls(rectangle(-17.8, 37, 10, 8.7)):
        for i in (-1, 0, 1):
            w.panel(i*2.7+w.length/2, 46.1, 1.5, 1.2, DARK, .05)
    hip(m, -17.8, 37, 48.2, 10.9, 9.6, 3.7, SLATE)
    m.box(-17.6, 30.8, 44.8, 5, 3.7, 2.9, TAN, top=ROOF, bottom=False)
    m.box(-19.2, 14.5, 44.8, 10.4, 7.6, 4.5, TAN, top=ROOF, bottom=False)
    m.box(-12, 14.5, 44.8, 4, 7.6, 1.7, TAN, top=ROOF, bottom=False)
    mechanical(m, -12, 14.5, 46.5, 3.2, 6, 1.3, metal("a9afb1"))
    # Low grill and the cast-stone street arcade, one base across five bays.
    m.box(-5.8, 27.3, -3, 7.6, 30.6, 12.7, TAN, top="b9b5ad", bottom=False)
    base = m.wall((-2, 42.6), (-25.75, 42.6))
    base.box(base.length/2, -3, base.length, .8, 12.7, CREAM, .2)
    base.box(base.length/2, 9.45, base.length+.4, 1.15, .45, STONE, .3)
    base.box(3.8, 9.9, 7.6, .4, 1.1, TAN, .2)
    base.panel(1.75, 1, 2.1, 7.1, SHADE, .63)
    base.panel(5.2, 1, 3.6, 7.1, SHADE, .63)
    base.panel(5.2, 1.2, 3.5, 2.7, ROOM, .66)
    base.panel(1.75, 1.2, 1.5, 2.6, DARK, .66)
    base.box(1.75, 4.45, 3.1, 2.4, .85, "302d2d", 1.7)
    for i in range(3):
        u = 10.35+i*5.3
        hooded(base, u, 1, 4.1, 7.95, 2.05, DARK, .42, .56, 10)
        base.panel(u, 1.4, 4, 2.7, ROOM if i == 1 else DARK, .74)
        base.panel(u, 5.0, 4.05, 1.05, "78504a", .75)
        if m.detail:
            for s in (-1, 1):
                base.panel(u+s*.68, 1, .11, 7.3, SHADE, .77)
    for i in range(4):
        u = 7.7+i*5.3
        base.box(min(u, 23.2), 0, .85, .45, 6.2, CREAM, .72)
        base.box(min(u, 23.2), 6.1, 1.2, .7, .55, STONE, .78)
    for i in (0, 2):
        m.light(*base.xy(10.35+i*5.3, 1.5), 4.6, 5, "ffbd76", True)
    for x, y, d in ((-6, 21, 5), (-5.6, 31, 7)):
        mechanical(m, x, y, 9.7, 3, d, 1.5, metal("a9afb1"))


def neighbours(m):
    """610 and 616 Brazos share the consolidated outline but not the hotel."""
    m.box(9.95, 19.1, -3, 23.9, 11, 24.1, STUCCO, top="dedfdc", bottom=False)
    front = rectangle(22.65, 19.1, 1.5, 11)
    m.sides(front, -3, front, 17.9, STUCCO)
    m.quad((23.4,13.6,17.9), (23.4,24.6,17.9), (21.95,24.6,21), (21.95,13.6,21), glass("8fa0a8"))
    m.tri((21.95,13.6,17.9), (23.4,13.6,17.9), (21.95,13.6,21), STUCCO)
    m.tri((23.4,24.6,17.9), (21.95,24.6,17.9), (21.95,24.6,21), STUCCO)
    w = m.wall((23.4,13.6), (23.4,24.6))
    for j in range(4):
        for i in range(4):
            w.panel(1.6+i*2.6, 1.9+j*4, 1.7, 2.3, room(i+3, j, 4), .05)
    for x in (4.7, 8, 11):
        m.box(x, 22.2, 21.1, 2.3, 3.2, 1.9, metal("a9afb1"), bottom=False)
    ring = rectangle(10.75, 34.2, 25.3, 16.8)
    m.prism(ring, -3, 9.2, STUCCO, "d9dad6")
    parapet(m, ring, 9.2, .5, STUCCO)
    for w in m.walls(ring)[1:3]:
        n = round(w.length/4.2)
        for i in range(n):
            u = (i+.5)*w.length/n
            w.panel(u, 1.4, w.length/n-.55, 3.6, ROOM if i % 3 == 1 else DARK, .05)
            w.panel(u, 6, w.length/n-.55, 2.1, DARK, .05)


def build(m):
    hotel(m)
    annex(m)
    neighbours(m)
