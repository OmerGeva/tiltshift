"""Katzen Arts Center’s limestone drums, long arcade and lifted gallery."""
from math import cos, sin, sqrt, radians
from art import (ashlar, circle, edges, glass, metal, rectangle, silvered,
                 water, window)

# +X follows Massachusetts Avenue southeast to Ward Circle, +Y faces away from it.
PLACE = dict(
    name="Katzen Arts Center",
    at=[-77.08695, 38.93922],
    angle=-43.27,
    group="museum",
    order=92,
    detail=62,
    replace=[[0.45, -1.4, 4, 4]],
    view=[14, -4, 4, 17.75, 57, 22],
)

LIME = ashlar("f2e8d2")      # French limestone on the curved volumes
CAST = "eee2ca"              # precast concrete panels on the straight ones
JOINT = "c9bda5"
COPING = "eee6d5"
SOFFIT = "c9bea8"
GRAVEL = "cfc6b1"
LEDGE = "e9e3da"
GRANITE = "76807d"
IRON = metal("3b4549")
DARK = glass("33474f")
SKY = glass("4f727a")
SOLAR = glass("26344f")
ROOM = window("8c7a58")

FOOT = -5.2                  # below the lowest surveyed ground at the west end
ROOF, LEVEL = 8.0, 3.5
OUTER = (-25.11, -.37, 19.84)
UPPER = (-24.44, .32, 12.48)
MUSEUM = (88.98, 4.15, 12.95)


def arc(shape, start, stop, n, inset=0):
    x, y, r = shape
    return [(x+(r-inset)*cos(radians(start+(stop-start)*i/n)),
             y+(r-inset)*sin(radians(start+(stop-start)*i/n))) for i in range(n+1)]


def ribbon(m, path, z, top, paint):
    for (a, b), (c, d) in zip(path, path[1:]):
        m.quad((a, b, z), (c, d, z), (c, d, top), (a, b, top), paint)


def parapet(m, path, z, top, inner, paint):
    """An upstand with matching inner points, so coping and roof never coincide."""
    ribbon(m, inner[::-1], z, top, paint)
    for a, b, c, d in zip(path, path[1:], inner[1:], inner):
        m.quad((*a, top), (*b, top), (*c, top), (*d, top), COPING)


def shrink(ring, d):
    """Offset a counterclockwise ring inward by a small mitred distance."""
    out = []
    for i, (x, y) in enumerate(ring):
        a, b = ring[i-1], ring[(i+1) % len(ring)]
        u, v = (x-a[0], y-a[1]), (b[0]-x, b[1]-y)
        lu, lv = sqrt(u[0]**2+u[1]**2), sqrt(v[0]**2+v[1]**2)
        n, k = (-u[1]/lu, u[0]/lu), (-v[1]/lv, v[0]/lv)
        s = d/max(.35, 1+n[0]*k[0]+n[1]*k[1])
        out.append((x+(n[0]+k[0])*s, y+(n[1]+k[1])*s))
    return out


def topped(m, ring, z, roof, rise, paint, d=.38):
    """Walls, coping and a gravel roof set down behind the parapet."""
    inner = shrink(ring, d)
    m.sides(ring, z, ring, roof+rise, paint)
    parapet(m, ring+ring[:1], roof, roof+rise, inner+inner[:1], CAST)
    m.cap(inner, roof, GRAVEL)


def glazing(m, wall, s, z, w, h, bays, rail=.27, out=.05, rooms=()):
    """Dark panes in iron. Selected rooms stay lit at both levels of detail."""
    wall.panel(s, z, w, h, DARK, out)
    step = w/bays
    for i in rooms:
        wall.panel(s-w/2+(i+.5)*step, z+h*rail, step*.9, h*(1-rail)*.94, ROOM, out+.05)
    if m.detail:
        for i in range(bays+1):
            wall.panel(s-w/2+i*step, z, .11, h, IRON, out+.1)
        wall.panel(s, z+h*rail, w, .1, IRON, out+.11)


def framed(m, wall, s, z, w, h, bays, reach=.55, rooms=()):
    """A window in a projecting stone surround."""
    t = .42
    for u in (s-w/2-t/2, s+w/2+t/2):
        wall.box(u, z-t, t, reach, h+2*t, COPING)
    for v in (z-t, z+h):
        wall.box(s, v, w, reach, t, COPING)
    glazing(m, wall, s, z, w, h, bays, rooms=rooms)


def panels(m, wall, z, top, course=1.35, bay=4.7, start=0, stop=None):
    """Thin shadow joints of the precast cladding, close up only."""
    if not m.detail:
        return
    stop = wall.length if stop is None else stop
    for i in range(1, int((top-z)/course)+1):
        if z+i*course < top-.2:
            wall.panel((start+stop)/2, z+i*course, stop-start, .05, JOINT, .025)
    n = max(1, round((stop-start)/bay))
    for i in range(1, n):
        wall.panel(start+(stop-start)*i/n, z, .05, top-z, JOINT, .025)


def array(m, x, y, w, d, z, rows):
    """Solar rows run with the long axis."""
    step = d/rows
    for i in range(rows if m.detail else 1):
        depth = step*.86 if m.detail else d
        v = y-d/2+(i+.5)*step if m.detail else y
        m.quad((x-w/2, v-depth/2, z+.24), (x+w/2, v-depth/2, z+.24),
               (x+w/2, v+depth/2, z+.52), (x-w/2, v+depth/2, z+.52), SOLAR)


def studios(m):
    """West wing, joined to the broad lower drum."""
    n = 26 if m.detail else 13
    bow = arc(OUTER, -90, -23.9, n)
    crown = arc(UPPER, 58.3, 124.5, 10 if m.detail else 5)
    back = ([(-7, -8.4), (-7, 12.9), (-16.8, 12.9)] + crown +
            [(-32.4, 12.6), (-44.3, 12.7), (-44.4, 9.8), (-93.9, 9.6),
             (-93.9, -1.4), (-90.8, -1.4), (-90.8, -7.2), (-93.9, -7.2),
             (-93.9, -18.3), (-90.8, -18.3), (-90.8, -20.18)])
    ribbon(m, back, FOOT, ROOF+.5, CAST)
    # The avenue wall is straight. The roof edge behind it swings in an S,
    # leaving a pale crescent ledge between the two.
    swing = [(-90.8, -20.18)] + [
        (-90.8+52*t, -20.18+3.1*sin(radians(180*t))**2 + .02)
        for t in [i/(12 if m.detail else 6) for i in range(1, 12 if m.detail else 6)]
    ] + [(-38.8, -20.18)]
    avenue = m.wall((-90.8, -20.18), (OUTER[0], -20.21))
    ribbon(m, [avenue.a, (-38.8, -20.19)], FOOT, 6.2, CAST)
    ribbon(m, [(-38.8, -20.19), avenue.b], FOOT, ROOF+.5, LIME)
    m.cap([(-90.8, -20.18), (-38.8, -20.19)]+swing[-2:0:-1], 6.2, LEDGE)
    ribbon(m, swing, 6.2, ROOF+.5, LIME)

    # Upper limestone oversails a recessed glass entrance.
    ribbon(m, bow, LEVEL, ROOF+.5, LIME)
    low = []
    for i in range(n+1):
        a = -90+66.1*i/n
        low += arc(OUTER, a, a, 1, 2.15*min(1, i/n*2.4))[:1]
    ribbon(m, low, FOOT, LEVEL, LIME)
    for a, b, c, d in zip(low, low[1:], bow[1:], bow):
        m.quad((*a, LEVEL), (*b, LEVEL), (*c, LEVEL), (*d, LEVEL), SOFFIT)
    m.quad((*bow[-1], LEVEL), (*low[-1], LEVEL), (*low[-1], ROOF), (*bow[-1], ROOF), LIME)

    edge = swing + bow + back[1:-1]
    inner = shrink(edge, .36)
    parapet(m, edge+edge[:1], ROOF, ROOF+.5, inner+inner[:1], CAST)
    m.cap(inner, ROOF, GRAVEL)

    # Glass doors with the lobby window directly above them.
    x, y, r = OUTER
    for angle, z, w, h, k, d, rooms in ((-40, -2.55, 11, 5.3, 8, 17.72, (2, 5)),
                                        (-41, 4.55, 9.2, 2.75, 5, 19.86, (3,)),
                                        (-72, -1.6, 3.6, 2.1, 3, 18.5, ())):
        a = radians(angle)
        u, v = x+d*cos(a), y+d*sin(a)
        face = m.wall((u+sin(a)*w/2, v-cos(a)*w/2), (u-sin(a)*w/2, v+cos(a)*w/2))
        if z > 0:
            framed(m, face, w/2, z, w, h, k, .9, rooms)
        else:
            face.box(w/2, z-.1, w+.3, .5, h+.25, IRON, -.24)
            glazing(m, face, w/2, z, w, h, k, .72, .08, rooms)

    # Punched studio windows, taller on the upper floor.
    for i in range(12):
        s = 4.2+i*4.15
        for z, h, seed in ((-2.5, 1.7, 5), (1.7, 2.7, 7)):
            avenue.panel(s, z, 1.75, h, ROOM if (i*5+seed) % 8 == 0 else DARK, .05)
            if m.detail:
                avenue.box(s, z-.16, 2.0, .24, .16, COPING, .08)
                avenue.panel(s, z, .09, h, IRON, .09)
    panels(m, avenue, -3.8, 6.2, 1.5, 4.15, 2.1, 51.9)
    rear = m.wall((-44.4, 9.8), (-93.9, 9.6))
    for i in range(11):
        rear.panel(3.2+i*4.3, 3.1, 1.75, 2.6, ROOM if i in (3, 8) else DARK, .05)
    panels(m, rear, -1, ROOF+.3, 1.5, 4.95)
    end = m.wall((-93.9, 9.6), (-93.9, -1.4))
    glazing(m, m.wall((-90.8, -1.4), (-90.8, -7.2)), 2.9, -1.2, 4.6, 8.2, 3)
    panels(m, end, -2.5, ROOF+.3, 1.5, 3.7)

    # Seven square skylights light the central studio hall.
    for i in range(7):
        s = -78.5+i*6.3
        m.box(s, -3.9, ROOF, 3.7, 5.6, .55, COPING, top=SKY, bottom=False)
        if m.detail:
            for u in (-1.85, 0, 1.85):
                m.box(s+u, -3.9, ROOF+.55, .1, 5.5, .07, IRON, bottom=False)
    for a in ((-76, 4.6, 27, 5.8, 5), (-55, 4.0, 14, 7.0, 6),
              (-79, -11.8, 17, 4.6, 4), (-60, -12.0, 20, 6.2, 5), (-45.5, -12.6, 8, 4.2, 4)):
        array(m, *a[:4], ROOF, a[4])
    if m.detail:
        for u, v in ((-84, -14.8), (-81, -15.8), (-88, 6), (-70, .6)):
            m.column(u, v, ROOF, .3, 1.1, metal("d2d3cd"), 8)


def rotunda(m):
    """Upper drum with a round skylight and an open plant well."""
    n = 56 if m.detail else 28
    x, y, r = UPPER
    top, deck = 13.3, 12.55
    ring, inner = circle(x, y, r, n), circle(x, y, r-.4, n)
    m.sides(ring, ROOF, ring, top, LIME)
    parapet(m, ring+ring[:1], deck, top, inner+inner[:1], CAST)
    m.cap(inner, deck, GRAVEL)
    k = 28 if m.detail else 14
    curb, eye = circle(x, y, 3.45, k), circle(x, y, 2.75, k)
    m.sides(curb, deck, curb, deck+.75, COPING)
    m.cap(curb, deck+.75, COPING, [eye])
    m.cap(eye, deck+.45, SKY)
    m.sides(eye[::-1], deck+.45, eye[::-1], deck+.75, COPING)
    # Cooling plant on the avenue side.
    plant = (x-3.2, y-7.2)
    m.box(*plant, deck, 5.4, 5.6, .1, "5c5e5a", bottom=False)
    m.box(*plant, deck+.1, 3.9, 4.2, .5, metal("939a9a"), bottom=False)
    if m.detail:
        for s in (-1, 1):
            m.column(plant[0]+s*.92, plant[1], deck+.6, .78, .22, IRON, 14, cap=metal("666e70"))
        for i in range(3):
            m.box(x, y-1.4+1.4*i, deck+.46, 5.0 if i == 1 else 4.4, .1, .07, IRON, bottom=False)
        m.beam((x, y-2.7, deck+.55), (x, y+2.7, deck+.55), .09, IRON, 4)
        m.box(x+7.2, y+2.4, deck, 1.3, 1.1, .8, metal("c9cbc6"), bottom=False)


def arcade(m):
    """Narrow teaching wing with a terrace over the glazed piazza front."""
    upper = [(-7, -1.4), (57.5, -1.4), (57.5, 13), (-7, 13)]
    topped(m, upper, FOOT+2, 8.35, .45, CAST)
    terrace = [(-7, -8.4), (55, -5.8), (55, -1.4), (-7, -1.4)]
    front = m.wall(terrace[0], terrace[1])
    ribbon(m, terrace[:2], FOOT+1, 5.85, CAST)
    back = [front.xy(0, -.38), front.xy(front.length, -.38)]
    parapet(m, terrace[:2], 4.75, 5.85, back, CAST)
    m.cap([*back, (55, -1.4), (-7, -1.4)], 4.75, "d8cfbd")
    # A nearly continuous ribbon of dark glass. A few bays are occupied.
    glazing(m, front, 34.2, -2.2, 53.5, 4.3, 26, .74, .06, (3, 4, 11, 17, 18, 23))
    front.box(34.2, 2.1, 53.9, .32, .2, COPING, .1)
    panels(m, front, 2.35, 5.8, 1.15, 5.3)
    wall = m.wall(upper[0], upper[1])
    panels(m, wall, 4.75, 8.7, 1.3, 5.3)
    rear = m.wall(upper[2], upper[3])
    for i in range(12):
        rear.panel(4+i*4.95, 4.2, 2.1, 2.1, ROOM if i in (2, 7) else DARK, .05)
    panels(m, rear, 1, 8.7, 1.3, 4.95)
    array(m, 13, 5.6, 34, 5.6, 8.35, 5)
    array(m, 40, 5.0, 17, 6.4, 8.35, 6)
    for i in range(9):
        m.box(6+i*3.25, .75, 8.35, 1.05, 1.05, .45, COPING, bottom=False, top=silvered("dcebea"))
    if m.detail:
        for x in (15, 20, 23, 27, 31):
            m.column(x, -3.6, 4.75, .08, 2.2, IRON, 5)
            m.column(x, -3.6, 6.7, 1.45, .55, "6d6a62", 8, .08)


def museum(m):
    """Three-storey gallery block folded into a drum facing Ward Circle."""
    n = 60 if m.detail else 30
    x, y, r = MUSEUM
    deck, top = 13.9, 14.9
    ring, inner = circle(x, y, r, n), circle(x, y, r-.42, n)
    under = circle(x, y, r-.65, n)
    m.sides(under, FOOT+1, under, 4.2, LIME)
    for a, b, c, d in zip(under, under[1:]+under[:1], ring[1:]+ring[:1], ring):
        m.quad((*a, 4.2), (*b, 4.2), (*c, 4.2), (*d, 4.2), SOFFIT)
    m.sides(ring, 4.2, ring, top, LIME)
    parapet(m, ring+ring[:1], deck, top, inner+inner[:1], CAST)
    m.cap(inner, deck, GRAVEL)

    nose = arc((88, 5.8, 7.2), -90, 90, 18 if m.detail else 9)
    block = [(57.5, -1.4)] + nose + [(57.5, 13)]
    topped(m, block, FOOT+2, 16.0, .4, CAST)
    side, west = m.wall(block[0], nose[0]), m.wall(block[-1], block[0])
    panels(m, side, 5, 16.2, 1.35, 5, 0, 20)
    panels(m, west, 8.9, 16.2, 1.35, 4.8)
    panels(m, m.wall(nose[-1], block[-1]), 4.8, 16.2, 1.35, 5, 12)
    west.panel(9.4, 11.9, 2.4, 2.6, "cbbfa8", .05)
    array(m, 65.8, 9.3, 9.5, 4.6, 16.0, 4)
    array(m, 74.5, 2.7, 25, 4.8, 16.0, 4)
    array(m, 85, 6.9, 8, 3.2, 16.0, 3)
    m.box(74.8, 9.2, 16.0, 3.4, 3.0, .12, "4b4e4c", bottom=False)
    # Low ramp structure along the north side.
    topped(m, [(63.7, 13.01), (84.6, 13.01), (85.8, 16.8), (86.4, 18.1),
               (70.8, 15.7), (63.7, 14.3)], FOOT+2, 3.4, .4, CAST, .3)

    # Crescent skylight, leaning from the straight block to a curved sill.
    k = 14 if m.detail else 7
    sill = []
    for i in range(k+1):
        u = 79.4+13.2*i/k
        head = -1.45 if u <= 88 else 5.8-sqrt(7.25**2-(u-88)**2)
        sill.append(((u, y-sqrt(11.6**2-(u-x)**2)), (u, head)))
    for i, ((a, b), (c, d)) in enumerate(zip(sill, sill[1:])):
        m.quad((*a, 14.05), (*c, 14.05), (*d, 15.5), (*b, 15.5), SKY)
        if m.detail:
            m.beam((*a, 14.1), (*b, 15.55), .06, IRON, 4)
    m.tri((*sill[-1][0], 13.9), (*sill[-1][1], 13.9), (*sill[-1][1], 15.5), CAST)

    # Tall sculpture-garden window in a flat stone surround.
    bay = m.wall((x+r-.15, y-3.7), (x+r-.15, y+3.7))
    bay.box(3.7, -2.4, 7.4, 2.0, 12.2, LIME, -.9)
    glazing(m, bay, 3.7, -.5, 5.7, 9.2, 3, .36, .16, (1,))
    # A few small rear gallery windows.
    for angle in (52, 68):
        a = radians(angle)
        w = m.wall((x+(r+.02)*cos(a)+1.2*sin(a), y+(r+.02)*sin(a)-1.2*cos(a)),
                   (x+(r+.02)*cos(a)-1.2*sin(a), y+(r+.02)*sin(a)+1.2*cos(a)))
        w.panel(1.2, 6.6, 1.8, 2.6, DARK, .06)


def gallery(m):
    """Lens-shaped gallery lifted over a deep portico and one stout column."""
    n = 18 if m.detail else 9
    low, high = 5.4, 12.1
    outer = [(51.5+39.3*i/n, 95.47-sqrt(112.66**2-(51.5+39.3*i/n-56.8)**2)) for i in range(n+1)]
    ring = outer + [(90.3, -8.8), (82, -6.5), (70, -7.4), (60, -8.7), (50.9, -10.6)]
    topped(m, ring, low, high, .45, LIME)
    m.cap(ring[::-1], low, SOFFIT)
    m.column(55.3, -13.5, FOOT+1, 2.55, low-FOOT-1, LIME, 28 if m.detail else 14, cap=False)
    framed(m, m.wall(ring[-1], ring[0]), 3.25, 7.0, 5.2, 4.5, 5, .5, (3,))
    framed(m, m.wall(outer[-1], ring[n+1]), 1.62, 6.7, 2.0, 4.6, 2, .4)

    # Recessed portico wall, dark doors, steps and flared stone fins.
    back = [(55, -9.4), (62, -11.2), (74, -11.0), (84, -9.6), (89, -8.9), (89, -6), (55, -5.8)]
    m.sides(back, FOOT+1, back, low, LIME)
    door = m.wall((62, -11.2), (74, -11.0))
    glazing(m, door, 6, .36, 9.6, 3.4, 8, .7, .06, (1, 5))
    m.prism([(60, -16.6), (73, -15.5), (87, -12.8), (87, -9), (60, -9)], FOOT+1, .35, "cfc5b1")
    if m.detail:
        for i in range(3):
            m.box(63.5, -16.9-.42*i, FOOT+1, 8, .5, .35-FOOT-1-.2*(i+1), "d6cdba", bottom=False)
    for u, v in ((64, -14.9), (70, -14.35), (76, -13.35), (82, -12.0)):
        for a, b, w in ((.35, 3.6, 1.3), (3.6, low, 2.9)):
            t = 1.3 if a < 1 else w
            m.prism(rectangle(u, v, .42, 1.3), a, b, LIME, False, rectangle(u, v, .42, t))

    # Terrace base and the glazed hall between gallery and block.
    m.prism([(55, -9.4), (81, -7), (81, -1.4), (55, -1.4)], FOOT+1, 4.9, CAST, "d8cfbd")
    face = m.wall((63, -8.4), (63, -1.4))
    m.quad((63, -8.4, 4.9), (63, -8.4, 11.3), (63, -1.4, 12.3), (63, -1.4, 4.9), DARK)
    m.quad((63, -8.4, 11.3), (80, -7, 11.3), (80, -1.45, 12.3), (63, -1.45, 12.3), SKY)
    # The hall faces northwest, so its wall runs from back to front.
    face = m.wall((63, -1.4), (63, -8.4))
    face.panel(4.2, 8.2, 1.25, 1.7, ROOM, .06)
    face.panel(1.4, 5.1, 1.25, 1.5, ROOM, .06)
    if m.detail:
        for i in range(6):
            s = 7*i/5
            face.panel(s, 4.9, .1, 7.35-.98*s/7, IRON, .1)
            m.beam((63, -1.45-s*.99, 12.33-s/7), (80, -1.45-s*.79, 12.33-s/7), .05, IRON, 4)
        for z in (6.7, 8.2, 9.8):
            face.panel(3.5, z, 7, .1, IRON, .11)


def garden(m):
    """Retaining wall around the sculpture terrace, left without artworks."""
    path = GARDEN
    for a, b in zip(path, path[1:]):
        w = m.wall(a, b)
        w.box(w.length/2, -2.4, w.length+.4, .4, 3.35, CAST)


def fountain(m):
    """Stepped granite basins at the head of the avenue stairs."""
    for y, d, z in ((-18.9, 2.6, -.75), (-21.7, 2.5, -1.2), (-24.4, 2.4, -1.65)):
        m.box(12.6, y, -4.2, 5.6, d, z+4.2, GRANITE, bottom=False)
        m.box(12.6, y+.1, z, 4.7, d-.55, .05, water("5d9a9c"), bottom=False)
        if m.detail:
            m.quad((10.6, y-d/2-.05, z-.45), (14.6, y-d/2-.05, z-.45),
                   (14.6, y-d/2-.05, z+.04), (10.6, y-d/2-.05, z+.04), "dbe9e8")
    for x, y, w, d, z in ((9.6, -18.6, 1.3, 1.6, .2), (15.7, -19.4, 1.5, 1.1, .15),
                          (9.4, -21.0, 1.3, 1.3, -.4), (15.6, -21.8, 1.4, 1.8, -.45),
                          (9.3, -23.3, 1.4, 1.0, -.95), (15.9, -24.1, 1.5, 1.4, -.9)):
        m.box(x, y, -4.2, w, d, z+4.2, GRANITE, top="8b9592", bottom=False)


GARDEN = [(97.8, -12.7), (109.0, -12.7), (108.7, 25.0), (87, 21.2)]


def build(m):
    studios(m)
    rotunda(m)
    arcade(m)
    museum(m)
    gallery(m)
    garden(m)
    fountain(m)
    # Warm pools under the entrance canopy and the gallery portico.
    m.light(-9.5, -13.5, 1.5, 9, "ffcf96")
    m.light(66, -13.5, 3.2, 9, "ffcf96")
    m.light(80, -12, 3.2, 7, "ffcf96")
