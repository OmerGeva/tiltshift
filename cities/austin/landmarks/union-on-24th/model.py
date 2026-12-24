"""Union on 24th · Austin, Texas. Original geometry in metres."""
from math import ceil
from art import glass, metal, pavers, turf, warm, water, window

PLACE = {'name': 'Union on 24th',
 'at': [-97.7452443, 30.2876242],
 'angle': -4.74,
 'group': 'building',
 'view': [0, 0, 42, 17.75, 58, 212],
 'detail': 60,
 'replace': [[0, 0, 40, 28]],
 'anchor': [0, 8, 91]}

# Podium: the surveyed 80.06 by 55.48 m rectangle.
PX, PY = 40.03, 27.74
SOFFIT, DECK, SKY, ROOF, TOP = 4.9, 18.3, 84.31, 87.3, 89.79
RISE = (SKY-DECK)/23
# Tower planes. Two north legs, a cross bar and two longer stepped south legs.
W, E, S, N = -38.6, 36.8, -24.6, 26.5
B0, B1, STEP = .6, 15.1, -11.2
NW, NE = -17.2, 15.4
SW, SE, IW, IE = -16., 14.2, -20.4, 18.6

BRONZE = metal("49443f")
SHADE = metal("35322f")
SILVER = "c9cac5"
PALE = "d9dad4"
PANE = glass("52748c")
ROOM = window("7d705e")


def occupied(a, b, salt):
    """Irregular rooms, repeated exactly in both detail levels."""
    h = (a*73856093 ^ b*19349663 ^ salt*83492791) & 0xffffffff
    h = ((h ^ h >> 13)*1274126177) & 0xffffffff
    return (h ^ h >> 16) % 100 < 15


def herringbone(m, a, b, bays, salt, valid=lambda s, j: True):
    """Paired windows alternate across and up. Pale frames widen with height."""
    wall = m.wall(a, b)
    bay = wall.length/bays
    ww, wh, sill = min(1.8, bay*.6), 1.68, .68
    ok = lambda c, j: 0 <= c < bays and 0 <= j < 24 and valid((c+.5)*bay, j)
    for j in range(24):
        edge = .05+.35*(j/23)**1.15
        for c in range(bays):
            if not ok(c, j):
                continue
            k = (c-j+salt) % 4
            across = k in (0, 1)
            first = k in (0, 3)
            other = (c+(1 if first else -1), j) if across else (c, j+(1 if first else -1))
            paired = ok(*other)
            if first or not paired:
                c1, j1 = other if paired else (c, j)
                s0, s1 = (c+.5)*bay-ww/2-edge, (c1+.5)*bay+ww/2+edge
                z0, z1 = DECK+j*RISE+sill-edge, DECK+j1*RISE+sill+wh+edge
                # At a distance one blended panel carries both panes and frame.
                tint = PALE if m.detail else "8796a0"
                wall.panel((s0+s1)/2, z0, s1-s0, z1-z0, tint, .05)
            room = occupied(c, j, salt)
            if m.detail or room:
                wall.panel((c+.5)*bay, DECK+j*RISE+sill, ww, wh, ROOM if room else PANE, .1)


def court_wall(m, a, b, places, salt, width=1.55, start=0):
    """Pale ribbed inner elevations with a square window at each room."""
    wall = m.wall(a, b)
    for c, s in enumerate(places):
        if not m.detail:
            wall.panel(s, DECK+start*RISE+.7, width*.62, (23-start)*RISE-1.1, glass("71858f"), .05)
        for j in range(start, 23):
            room = occupied(c, j, salt)
            if m.detail or room:
                wall.panel(s, DECK+j*RISE+.7, width, 1.6, ROOM if room else PANE, .09)
    if m.detail:
        n = max(1, round(wall.length/2.75))
        for i in range(n+1):
            s = .1+(wall.length-.2)*i/n
            if all(abs(s-q) > width/2+.08 for q in places):
                wall.panel(s, DECK+start*RISE, .13, (23-start)*RISE, metal("a9aca8"), .045)


def podium(m):
    # The ground level sits back under a continuous dark garage screen.
    m.box(-.3, -1, 0, 72, 45, SOFFIT, "77736b", top=False, bottom=False)
    x0, x1, y0, y1 = -36.3, 35.7, -23.5, 21.5
    north, east = m.wall((x1, y1), (x0, y1)), m.wall((x1, y0), (x1, y1))
    south = m.wall((x0, y0), (x1, y0))
    for wall, n, salt in ((north, 12, 3), (east, 8, 7)):
        gap = wall.length/n
        for i in range(n):
            tint = warm("d9ad79") if (i*5+salt) % 4 == 0 else glass("38505b")
            wall.panel(gap*(i+.5), .3, gap-.35, 4.1, tint, .06)
    # Garage and service entries face West 23rd Street.
    for s, width in ((20, 7), (31, 5.5), (58, 14)):
        south.panel(s, .1, width, 4, glass("2f3b41") if width > 10 else "292a2a", .06)
    for i in range(9):
        x = -37.6+i*9.4
        m.box(x, 26, 0, .85, .85, SOFFIT, "aaa69c", top=False, bottom=False)
        if 0 < i < 8:
            m.box(x, -26, 0, .85, .85, SOFFIT, "aaa69c", top=False, bottom=False)
    for i in range(1, 5):
        m.box(38.3, -26+i*10.4, 0, .85, .85, SOFFIT, "aaa69c", top=False, bottom=False)
    ring = [(-PX, -PY), (PX, -PY), (PX, PY), (-PX, PY)]
    m.cap(ring[::-1], SOFFIT, "68645d")
    levels = [SOFFIT, 8.5, 12.1, 15.7, DECK]
    for i, (a, b) in enumerate(zip(levels, levels[1:])):
        m.sides(ring, a, ring, b, SHADE if i % 2 == 0 else BRONZE)
    m.cap(ring, DECK, pavers("bdb7aa"))
    for x, y, w, d in ((0, PY-.18, 2*PX, .36), (0, -PY+.18, 2*PX, .36),
                       (PX-.18, 0, .36, 2*PY-.72), (-PX+.18, 0, .36, 2*PY-.72)):
        m.box(x, y, DECK, w, d, 1.05, BRONZE, bottom=False)
    if m.detail:
        for wall in m.walls(ring):
            n = round(wall.length/2.86)
            for i in range(1, n):
                wall.panel(wall.length*i/n, SOFFIT, .13, DECK-SOFFIT, metal("696159"), .035)
            for z in levels[1:-1]:
                wall.panel(wall.length/2, z-.06, wall.length, .12, metal("81796e"), .06)
        for i in range(8):
            m.light(-33+i*9.4, 24.6, 4.5, 5, "ffc88f", True)


def tower(m):
    ring = [(W, S), (SW, S), (SW, STEP), (IW, STEP), (IW, B0), (IE, B0),
            (IE, STEP), (SE, STEP), (SE, S), (E, S), (E, N), (NE, N),
            (NE, B1), (NW, B1), (NW, N), (W, N)]
    dark = {0, 8, 9, 10, 14, 15}
    for i, (a, b) in enumerate(zip(ring, ring[1:]+ring[:1])):
        m.quad((*a, DECK), (*b, DECK), (*b, SKY), (*a, SKY), BRONZE if i in dark else SILVER)
    m.cap(ring, SKY, pavers("bcb5a7"))
    # Level 29: enclosed ends and a gallery open to both courtyards.
    upper = [(W, B0), (IW, B0), (IW, 3.8), (IE, 3.8), (IE, B0), (E, B0), (E, N),
             (NE, N), (NE, 12), (NW, 12), (NW, N), (W, N)]
    m.prism(upper, SKY, ROOF-.4, BRONZE, cap=False)
    cover = [(W, B0), (E, B0), (E, N), (NE, N), (NE, B1), (NW, B1), (NW, N), (W, N)]
    m.prism(cover, ROOF-.4, ROOF, BRONZE, cap="c5c5bd")
    m.cap([(IW, B0), (IW, 3.8), (IE, 3.8), (IE, B0)], ROOF-.41, "a9825d")
    m.cap([(NW, 12), (NW, B1), (NE, B1), (NE, 12)], ROOF-.41, "a9825d")

    herringbone(m, (W, S), (SW, S), 8, 1, lambda s, j: j < 23)
    herringbone(m, (SE, S), (E, S), 8, 2, lambda s, j: j < 23)
    herringbone(m, (E, S), (E, N), 17, 4, lambda s, j: j < 23 or s > B0-S+1)
    herringbone(m, (E, N), (NE, N), 7, 5)
    herringbone(m, (NW, N), (W, N), 7, 7)
    herringbone(m, (W, N), (W, S), 17, 8, lambda s, j: j < 23 or s < N-B0-1)

    span = NE-NW
    court_wall(m, (NE, B1), (NW, B1), [span*(i+.5)/12 for i in range(12)], 11, start=1)
    span = IE-IW
    court_wall(m, (IW, B0), (IE, B0), [span*(i+.5)/14 for i in range(14)], 12, start=1)
    court_wall(m, (NE, N), (NE, B1), [N-B1-1.7], 13)
    court_wall(m, (NW, B1), (NW, N), [1.7], 14)
    court_wall(m, (IW, STEP), (IW, B0), [B0-STEP-1.7], 15)
    court_wall(m, (IE, B0), (IE, STEP), [1.7], 16)
    court_wall(m, (SW, S), (SW, STEP), [6.7], 17)
    court_wall(m, (SE, STEP), (SE, S), [6.7], 18)
    court_wall(m, (SW, STEP), (IW, STEP), [2.2], 19, 3.3)
    court_wall(m, (IE, STEP), (SE, STEP), [2.2], 20, 3.3)

    # Shared rooms open onto the sixth-floor terraces.
    for wall, n, salt in ((m.wall((NE, B1), (NW, B1)), 8, 2), (m.wall((IW, B0), (IE, B0)), 9, 5)):
        gap = wall.length/n
        for i in range(n):
            tint = warm("d6a873") if (i*3+salt) % 5 == 0 else glass("354e59")
            wall.panel(gap*(i+.5), DECK+.12, gap-.2, 2.5, tint, .08)
    # Glazed rooms within the high gallery, with isolated warm fixtures.
    for wall, n in ((m.wall((IW, 3.8), (IE, 3.8)), 9), (m.wall((NE, 12), (NW, 12)), 8)):
        gap = wall.length/n
        for i in range(n):
            wall.panel(gap*(i+.5), SKY+.15, gap-.25, 2.3,
                       warm("c89256") if i % 3 == 1 else glass("3f5760"), .06)
    for x in (-13, -6.5, 0, 6.5, 13):
        for y in (B0+.35, B1-.35):
            m.box(x, y, SKY, .4, .4, ROOF-.4-SKY, "85817a", top=False, bottom=False)
        if m.detail:
            m.light(x, B0+1.6, ROOF-.65, 4, "ffbd73", True)
            m.light(x, B1-1.6, ROOF-.65, 4, "ffbd73", True)


def parapet(m, points, z, height, tint, rail=0):
    for a, b in zip(points, points[1:]):
        wall = m.wall(a, b)
        wall.box(wall.length/2, z, wall.length, .28, height, tint, -.15)
        if rail:
            wall.box(wall.length/2, z+rail, wall.length, .1, .09, SHADE, -.15)
            if m.detail:
                n = ceil(wall.length/2.2)
                for i in range(n+1):
                    wall.box(.12+(wall.length-.24)*i/n, z+height, .08, .08, rail-height, SHADE, -.15)


def rooftop(m):
    # Screened plant on the bar. Two pale rooms stay visible at both scales.
    x0, x1, y0, y1 = W+4.4, E-4.4, 3, 13.3
    outer = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.sides(outer, ROOF, outer, 88.85, SHADE)
    inner = [(x0+.3, y0+.3), (x1-.3, y0+.3), (x1-.3, y1-.3), (x0+.3, y1-.3)]
    m.sides(inner[::-1], ROOF, inner[::-1], 88.85, "77756f")
    m.cap(outer, 88.85, SHADE, holes=[inner[::-1]])
    for x in (-24.2, 22.4):
        m.box(x, 8.3, ROOF, 7.6, 8.6, 2.15, "e6e5dd", bottom=False)
    m.box(-1, 8.4, ROOF, 13, 4.2, 1.75, "a8a69e", bottom=False)
    for x in (-13.5, 11.5):
        m.box(x, 7.4, ROOF+.35, 11.5, .9, .75, metal("a8b0b1"), bottom=False)
    for x in (-31, 29.2):
        if m.detail:
            for i in range(4):
                for j in range(5):
                    m.box(x-2.3+i*1.5, 4.5+j*1.85, ROOF, 1.05, 1.25, 1.2, "7e8383", bottom=False)
        else:
            m.box(x, 8.2, ROOF, 5.8, 8.8, 1.1, "7e8383", bottom=False)
    # Four pale fixtures along the north gallery.
    for x in (-13, -4.7, 3.6, 11.9):
        m.beam((x, 14.4, ROOF), (x, 14.4, TOP-.12), .11, "e7e8e2", 4)
        m.box(x, 15.3, TOP-.2, .22, 2.4, .2, "e7e8e2")
    for a, b in ((W, NW), (NE, E)):
        parapet(m, [(b, N), (a, N)], ROOF, .8, BRONZE)
        parapet(m, [(a, N), (a, B1)], ROOF, .8, BRONZE)
        parapet(m, [(b, B1), (b, N)], ROOF, .8, BRONZE)
        m.box((a+b)/2, 20.7, ROOF, 13, 6, .95, "99978e", bottom=False)
        if m.detail:
            for i in range(6):
                m.box((a+b)/2-5+i*2, 20.7, ROOF+.95, 1.2, 4.7, .35, "646663", bottom=False)
    west = [(W, B0), (W, S), (SW, S), (SW, STEP), (IW, STEP), (IW, B0)]
    east = [(IE, B0), (IE, STEP), (SE, STEP), (SE, S), (E, S), (E, B0)]
    parapet(m, west, SKY, .5, BRONZE, 1.3)
    parapet(m, east, SKY, .5, BRONZE, 1.3)


def lounge(m, x, y, z, tint="f1eee3"):
    m.box(x, y, z+.12, 1.8, .7, .25, tint, bottom=False)
    m.box(x-.7, y, z+.37, .4, .7, .35, tint, bottom=False)


def planter(m, x, y, z, w, d, trees=1):
    m.box(x, y, z, w, d, .6, "d9d7c8", top=turf("668847"), bottom=False)
    if m.detail:
        for i in range(trees):
            q = (i+.5)/trees-.5
            m.tree(x+(q*w if w > d else 0), y+(q*d if d >= w else 0), z+.6, 2.3+i % 2*.4, "oak")


def terraces(m):
    # West: timber sky garden. East: L-shaped pool and pale paving.
    z = SKY+.04
    m.cap([(W+.35, S+.35), (SW-.35, S+.35), (SW-.35, STEP-.35), (IW-.35, STEP-.35),
           (IW-.35, B0-.15), (W+.35, B0-.15)], z, "8b7058")
    for x, y, w, d, trees in ((-35.3, -3, 4.2, 1.6, 1), (-35.3, -7.4, 4.2, 1.6, 1),
                              (-35.3, -12, 4.2, 1.6, 1), (-29.2, -2.8, 1.8, 5.2, 2),
                              (-28.3, -11.3, 5.4, 2.4, 2), (-23.2, -5.8, 2, 5, 1),
                              (-20.8, -14, 5.2, 2, 2)):
        planter(m, x, y, z, w, d, trees)
    pool = [(21.2, -21.7), (32.8, -21.7), (32.8, -5.6), (25.3, -5.6), (25.3, -15.6), (21.2, -15.6)]
    m.cap([(SE+.35, S+.35), (E-.35, S+.35), (E-.35, B0-.15), (IE+.35, B0-.15),
           (IE+.35, STEP-.35), (SE+.35, STEP-.35)], z, pavers("d9c0a5"))
    coping = [(20.8, -22.1), (33.2, -22.1), (33.2, -5.2), (24.9, -5.2), (24.9, -15.2), (20.8, -15.2)]
    m.prism(coping, z, z+.15, "ece6d6")
    m.cap(pool, z+.2, water("49a9c5"))
    for x, y in ((16.2, -22.8), (35.4, -22.8), (35.4, -3)):
        m.beam((x, y, SKY), (x, y, SKY+4.2), .09, "c9cbc6", 4)
        m.light(x, y, SKY+4.2, 6, "ffd7a4", True)
    # Sixth-floor lawns occupy both recesses.
    g = DECK+.05
    lawn = [(-5.3, -22.5), (4, -22.5), (4.8, -21), (3.6, -6.6), (2.6, -5.6), (-4, -5.6), (-5, -6.6), (-6.1, -21)]
    m.cap(lawn, g, turf("4d7a3c"))
    m.box(-10.7, -14, DECK, 5.4, 15, .12, "a17558", bottom=False)
    m.box(9.1, -14, DECK, 5.4, 15, .12, "a17558", bottom=False)
    m.box(-9, 21.4, DECK, 11.5, 8, .12, turf("527d40"), bottom=False)
    m.box(4, 21.4, DECK, 8.5, 4.2, .12, "b57047", bottom=False)
    for x, y, w, d in ((-15, 25.3, 2.6, 2), (12.7, 24.6, 2.6, 2.6), (-13.8, -24, 3, 2), (11.4, -24, 3, 2)):
        planter(m, x, y, DECK, w, d)
    if m.detail:
        for i in range(6):
            lounge(m, 21.2, -1.7-i*1.6, z)
        for i in range(5):
            m.box(-35.5+i*4, -21.3, z, 2, 1.2, .48, "d5a175" if i % 2 else "ece7d8", bottom=False)
        for i in range(4):
            lounge(m, 1.2+i*2.1, 22+(i % 2)*1.3, DECK+.12, "d9824f")
            m.box(-10.7+(i % 2)*19.8, -9-i*3, DECK+.12, 2.2, 1.2, .6, "d2a56e", bottom=False)
        for x in (-13, -5, 3, 11):
            m.light(x, 17.2, DECK+2.7, 5, "ffc88a", True)
            m.light(x, -2.2, DECK+2.7, 5, "ffc88a", True)


def build(m):
    podium(m)
    tower(m)
    rooftop(m)
    terraces(m)
