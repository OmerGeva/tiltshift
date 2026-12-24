"""Amon G. Carter Stadium · Texas Christian University, Fort Worth.

Local +Y runs north-west along the field. Every stand is described by survey
stations: a pivot, a direction and the radii at which its front and back rows
were measured. Heights are metres above the field-side datum, 185.1 m.
"""
from math import cos, hypot, pi, radians, sin

from art import along, ashlar, brick, display, edges, glass, lit, metal, rectangle, seats, turf, window

PLACE = dict(name='Amon G. Carter Stadium', at=[-97.36808662, 32.7096348], angle=37.41,
             group='attraction', view=[2, 4, 16, 17.15, 50, -66], detail=110,
             anchor=[0, 0, 44], replace=[])

BRICK, STONE = brick('c9a566'), ashlar('e6dcc8')
CREAM, CONCRETE, SHADE = 'e9e1d0', 'cfc8ba', '5d5952'
SILVER, PURPLE, STEEL = 'b7b9c0', '71609a', '34343a'
# The displayed ground is a 32 m grid that fills the sunken field, so the pitch and
# retained rows sit above it. Everything from the second tier up is as surveyed.
PITCH, LIP, RIM = 3.35, 4.0, 6.1
PANE, WARM = glass('4d6473'), window('75634a')


def spot(station, r):
    x, y, a = station[:3]
    return x+r*cos(radians(a)), y+r*sin(radians(a))


def ring(stations, k):
    return [spot(s, s[k]) for s in stations]


def mirror(stations):
    return [(-x, y, 180-a, *r) for x, y, a, *r in stations[::-1]]


# Front and back row of the retained lower bowl, a closed ring.
SIDE = [(0, -52, 0, 30, 46.5), (0, -39, 0, 32, 48.5), (0, -26, 0, 33.5, 50), (0, 0, 0, 34, 50.5),
        (0, 26, 0, 33.5, 50), (0, 39, 0, 32, 48.5), (0, 52, 0, 30, 46.5)]
TURN = [(0, 6, 21.5), (15, 5, 21), (30, 5, 21), (45, 4.5, 20.5), (60, 4.3, 19.5), (75, 4.2, 19), (90, 4.2, 18.4)]
EAST = [(22, -62, -a, p, q) for a, p, q in TURN[::-1]] + SIDE + [(22, 62, a, p, q) for a, p, q in TURN]
BOWL = EAST + [(0, 62, 90, 6, 20.3)] + mirror(EAST) + [(0, -62, 270, 6, 20)]

# East grandstand: the 26 m back row and the hidden rows below the club level.
EAST2 = [(0, -61, 7, 46.6, 80), (0, -52, 0, 47, 79.5), (0, -39, 0, 49.5, 82), (0, -26, 0, 51, 83.5),
         (0, 0, 0, 51.5, 84), (0, 26, 0, 51, 83.5), (0, 39, 0, 49.5, 82), (0, 52, 0, 47, 79.5),
         (22, 62, 0, 24, 56), (22, 62, 15, 22, 55), (22, 62, 30, 22, 54.5), (22, 62, 45, 21.5, 54.5), (22, 62, 62, 20, 53)]
NORTH2 = [(22, 62, 74, 20.5, 36, 49.5), (22, 62, 90, 18, 37, 50), (11, 62, 90, 20, 38.5, 50), (0, 62, 90, 21, 40, 50),
          (-11, 62, 90, 20, 38.5, 50), (-22, 62, 90, 18, 37, 50), (-22, 62, 106, 20.5, 36, 49.5)]
# West: club tier front and back, then upper-deck front, cross-aisle and back.
WEST2 = [(-22, 62, 117.5, 20, 36, 37.5, 45, 58), (-22, 62, 135, 20, 36, 37.5, 45, 62), (-22, 62, 150, 22, 37, 38, 46, 70),
         (-22, 62, 165, 22, 38.5, 40, 48, 71.5), (-22, 62, 180, 24, 39.5, 41, 49.5, 73.5), (0, 52, 180, 48, 63, 64, 73, 97),
         (0, 39, 180, 50, 64.5, 66, 74, 99), (0, 26, 180, 50.5, 66.5, 67.5, 76, 100.5), (0, 0, 180, 52, 68.6, 69.8, 78, 101.7),
         (0, -26, 180, 51, 66.5, 67.5, 76, 100.5), (0, -39, 180, 49.5, 64.5, 65.7, 74, 98.6), (0, -52, 180, 48, 62.5, 63.7, 72, 97),
         (0, -60, 187, 46, 61, 62.2, 70.5, 95.8)]


def rake(m, front, back, z, h, rows, colors, aisles=True, up=.05):
    """Stepped rows between two matching curves, a quad strip per section."""
    near = m.detail
    n = rows if near else 1
    for i, (a, b, c, d) in enumerate(zip(front, front[1:], back, back[1:])):
        tone = seats(colors(i) if callable(colors) else colors)
        for j in range(n):
            s, t = j/n, (j+1)/n
            low, top = z+s*(h-z), z+t*(h-z)
            # Rows run anticlockwise, so the riser faces the field.
            p, q, u, v = along(a, c, s), along(b, d, s), along(a, c, t), along(b, d, t)
            if near:
                m.quad((*q, low), (*p, low), (*p, top), (*q, top), tone)
                low = top
            m.quad((*q, low), (*p, low), (*u, top), (*v, top), tone)
    if near and aisles:
        lift = (h-z)/n+up
        for k, (a, c) in enumerate(zip(front, back)):
            if k in (0, len(front)-1):
                continue
            w = m.wall(a, c)
            m.quad(w.pt(0, z+lift, .55), w.pt(w.length, h+lift, .55),
                   w.pt(w.length, h+lift, -.55), w.pt(0, z+lift, -.55), 'dcd6c9')


def strip(m, line, z, h, tint, back=False):
    """A vertical face along an open curve. The default side faces the field."""
    for a, b in zip(line, line[1:]):
        if back:
            m.quad((*a, z), (*b, z), (*b, h), (*a, h), tint)
        else:
            m.quad((*b, z), (*a, z), (*a, h), (*b, h), tint)


def deck(m, inner, outer, z, h, tint):
    """Sloping or flat upper surface between two curves."""
    for a, b, c, d in zip(inner, inner[1:], outer, outer[1:]):
        m.quad((*b, z), (*a, z), (*c, h), (*d, h), tint)


def soffit(m, inner, outer, z, h, tint):
    for a, b, c, d in zip(inner, inner[1:], outer, outer[1:]):
        m.quad((*a, z), (*b, z), (*d, h), (*c, h), tint)


def flank(m, path, base, tint, flip=False):
    """End wall below a stepped stand. path lists (xy, z) from front to back."""
    for (p, z), (q, h) in zip(path, path[1:]):
        f = [(*p, base), (*q, base), (*q, h), (*p, z)]
        m.quad(*(f[::-1] if flip else f), tint)


def occupied(i, j, k=0):
    return (i*7+j*5+k*3+i*j) % 9 in (0, 4)


def arch(m, w, s, z, width, h, tint, trim=.45):
    if m.detail:
        w.arch(s, z, width+2*trim, h+trim, CREAM, .10, 8)
    w.arch(s, z, width, h, tint, .17, 8 if m.detail else 4)


def pane(w, s, z, width, h, tint, cols=2, out=.12):
    w.panel(s, z, width, h, tint, out)
    if w.model.detail:
        for i in range(1, cols):
            w.panel(s+width*(i/cols-.5), z, .16, h, CREAM, out+.05)


def rack(m, x, y, z, length, top, a):
    """Goal-post light frame. a is the direction of the bank along the stand."""
    ux, uy = cos(a), sin(a)
    for s in (-1, 1):
        m.beam((x+ux*s*length*.42, y+uy*s*length*.42, z), (x+ux*s*length*.46, y+uy*s*length*.46, top-.8), .42, STEEL, 4)
    m.box(x, y, top-1.5, length, 1.2, 1.5, STEEL, a)
    n = 5
    for i in range(n if m.detail else 1):
        s = (i-(n-1)/2)*length/n if m.detail else 0
        w = length/n*.7 if m.detail else length*.86
        m.box(x+ux*s, y+uy*s, top-1.2, w, 1.36, .85, lit('fff4dc'), a, top=False, bottom=False)
    m.light(x, y, top-1, 15, 'fff1d4')


def field(m):
    inner = [spot(s, s[3]) for s in BOWL]
    z = PITCH
    m.cap(inner, z, turf('5f8d49'))
    for j in range(0, 10, 2):
        m.cap(rectangle(0, (j-4.5)*9.144, 48.77, 9.144), z+.05, turf('68964f'))
    white = 'f3f2e6'
    for s in (-1, 1):
        m.cap(rectangle(s*24.7, 0, .7, 110.6), z+.12, white)
        m.cap(rectangle(0, s*55.2, 50.1, .7), z+.12, white)
        # Goal posts: 18.5 ft 6 in apart, crossbar 10 ft up.
        gold = 'f0c23c'
        m.beam((0, s*56.9, z), (0, s*56.9, z+3.05), .16, gold, 5)
        m.beam((0, s*56.9, z+3), (0, s*54.86, z+3.05), .13, gold, 4)
        m.beam((-2.82, s*54.86, z+3.05), (2.82, s*54.86, z+3.05), .11, gold, 4)
        for x in (-2.82, 2.82):
            m.beam((x, s*54.86, z+3.05), (x, s*54.86, z+12.2), .09, gold, 4)
    for j in range(-10, 11):
        if m.detail or j % 2 == 0:
            m.cap(rectangle(0, j*4.572, 48.77, .5 if abs(j) == 10 else .26), z+.12, white)
    if m.detail:
        for j in range(-48, 49, 4):
            for x in (-6.1, 6.1):
                m.cap(rectangle(x, j*.9144, .7, .16), z+.12, white)


def lower(m):
    front, back = ring(BOWL, 3), ring(BOWL, 4)
    front, back = front+front[:1], back+back[:1]
    strip(m, front, 1, LIP, '54497a')
    rake(m, front, back, LIP, RIM, 5, lambda i: PURPLE if 30 <= i <= 33 else SILVER)
    strip(m, back, 2.5, RIM+.9, CONCRETE, True)
    strip(m, back, RIM, RIM+.9, CONCRETE)
    # Team tunnel below the south rows.
    m.box(0, -70.2, 2, 4.8, 4.6, 3.3, SHADE, bottom=False, top=CONCRETE)


def north(m):
    front, back, rim = ring(NORTH2, 3), ring(NORTH2, 4), ring(NORTH2, 5)
    strip(m, front, 5, 9.1, CREAM)
    rake(m, front, back, 9.1, 18, 7, SILVER)
    deck(m, back, rim, 18.02, 18.02, CONCRETE)
    soffit(m, front, back, 7.8, 16.4, SHADE)
    strip(m, rim, 16.2, 19.1, STONE, True)
    strip(m, rim, 18.02, 19.1, CREAM)
    mid = [along(a, b, .55) for a, b in zip(back, rim)]
    strip(m, mid, 3, 16.4, SHADE, True)
    for s, flip in ((0, False), (-1, True)):
        flank(m, [(front[s], 9.1), (back[s], 18), (rim[s], 18.02)], 4, STONE, flip)
    for a, b in zip(rim, rim[1:]):
        w = m.wall(a, b)
        for t in (.03, .5):
            w.box(w.length*t, 3, 1.5, 1.5, 13.2, BRICK, -.8, top=False)
    # Two low stair and concession blocks outside the rim.
    for x in (-29, 29):
        m.box(x, 117, 2, 11.8, 11, 7.1, BRICK, top=CREAM, bottom=False)
    # The 2019 board, 108 by 48 ft, on a three-arch brick podium.
    m.box(0, 114.3, 2, 26.6, 5.2, 20.6, BRICK, bottom=False, top=CREAM)
    w = m.wall((13.3, 116.9), (-13.3, 116.9))
    w.panel(13.3, 5, 15.2, 16.4, STONE, .2)
    for s in (-4.6, 0, 4.6):
        w.arch(13.3+s, 5, 3.1, 14, SHADE, .34, 8 if m.detail else 4)
    w.box(13.3, 21.4, 16.2, 1, 1.2, CREAM, .3)
    m.box(0, 114.1, 22.6, 20, 3.4, 1.2, STEEL, top=False)
    m.box(0, 113.8, 23.3, 34.1, 3.7, 14.0, '30313c')
    m.box(0, 113.8, 37.3, 25, 3.7, .8, '30313c', bottom=False)
    f = m.wall((-17.05, 111.95), (17.05, 111.95))
    f.panel(17.05, 23.7, 32.9, 13.2, display('6656a0'), .12)


ROOF_IN = [(82, -65.6), (68.5, -57), (69.4, -42), (71.6, -28), (72.8, -16), (73.6, 0), (72.9, 14), (70.7, 30),
           (68.6, 43), (67, 55), (66.6, 63), (82, 68.5)]
ROOF_OUT = [(105.3, 66), (105, 53), (103, 39), (101.7, 26), (100.9, 13), (100.8, -13), (101.7, -26), (103.5, -39),
            (104.9, -52), (105.3, -65)]


def east(m):
    front, back = ring(EAST2, 3), ring(EAST2, 4)
    strip(m, front, 7.6, 9.9, CREAM)
    rake(m, front, back, 9.9, 26, 11, lambda i: PURPLE if 2 <= i <= 5 else SILVER)
    soffit(m, front, back, 8, 24.4, SHADE)
    strip(m, back, 24.3, 27.1, CREAM, True)
    strip(m, back[8:], 26, 27.1, CREAM)
    # Solid stringers close both ends of the rake.
    for s, flip in ((0, False), (-1, True)):
        a, b = front[s], back[s]
        f = [(*a, 7.4), (*b, 23.5), (*b, 27), (*a, 10.7)]
        m.quad(*(f[::-1] if flip else f), CREAM)
        flank(m, [(along(a, b, .3), 13.2), (b, 24.2)], 4, SHADE, flip)
    # The exposed north-east quarter retains its brick arcade and dark raking struts.
    base = [spot(s, s[4]+2) for s in EAST2[8:]]
    strip(m, base, 3, 13.8, BRICK, True)
    strip(m, base, 13.8, 15, CREAM, True)
    deck(m, back[8:], base, 15, 15, CONCRETE)
    for a, b in list(zip(base, base[1:]))[1:-1]:
        w = m.wall(a, b)
        for t in (.3, .7):
            arch(m, w, w.length*t, 6, 3.4, 5.6, SHADE)
    for s in EAST2[9:]:
        m.beam((*spot(s, s[4]-1), 15), (*spot(s, s[4]-.2), 24.8), .42, STEEL, 4)
    # Added in 2019: loge rake, suite floor and club roof above the older seats.
    v = [-63, -52, -39, -26, 0, 26, 39, 52, 64]
    lip = [77, 72.6, 74.6, 76.2, 77.4, 76.2, 74.4, 71.8, 71]
    mid = [83, 80.4, 81, 82, 83, 82, 80.8, 78.8, 78]
    a, b = list(zip(lip, v)), list(zip(mid, v))
    wall = [(x+3.4, y) for x, y in b]
    strip(m, a, 25.6, 28.3, CREAM)
    rake(m, a, b, 27.4, 30.9, 4, '8d84a6')
    deck(m, b, wall, 30.9, 30.9, CONCRETE)
    soffit(m, a, wall, 25.6, 29.6, CREAM)
    edge = [(x-1.2, y) for x, y in b]
    strip(m, edge, 35, 37.1, CREAM)
    deck(m, edge, wall, 36.15, 36.15, CONCRETE)
    soffit(m, edge, wall, 35, 35, 'd6cfc0')
    strip(m, wall, 26, 41.2, PANE)
    for i, (p, q) in enumerate(zip(wall, wall[1:])):
        w = m.wall(q, p)
        n = max(2, round(w.length/5.2))
        for j in range(n):
            s = w.length*(j+.5)/n
            for k, (z, h) in enumerate(((31.3, 3.3), (36.6, 3.9))):
                if occupied(i, j, k):
                    w.panel(s, z, w.length/n*.8, h, WARM, .08)
            if m.detail:
                w.panel(w.length*j/n, 31, .3, 10.2, CREAM, .14)
    # Roof plate with a deep stone cornice and a pointed prow at each end.
    plan = (ROOF_IN[:1]+[(95, -72), ROOF_OUT[-1]]+ROOF_OUT[::-1][1:]+[(96, 73)]+ROOF_IN[::-1])
    plan = [p for i, p in enumerate(plan) if p != plan[i-1]]
    m.prism(plan, 40.95, 41.9, STONE, 'd4d0c6', bottom=True)
    # Concave street front, one bay per survey station.
    outer = [(x-1.1, y) for x, y in ROOF_OUT[::-1]]
    body = [(wall[0][0], -63.5)]+outer+[(wall[-1][0], 64)]
    m.quad((*body[0], 4), (*outer[0], 4), (*outer[0], 40.95), (*body[0], 40.95), STONE)
    m.quad((*outer[-1], 4), (*body[-1], 4), (*body[-1], 40.95), (*outer[-1], 40.95), STONE)
    for i, (a, b) in enumerate(zip(outer, outer[1:])):
        w = m.wall(a, b)
        half = w.length/2
        w.panel(half, 2.5, w.length, 17, BRICK, 0)
        w.panel(half, 19.5, w.length, 21.45, STONE, 0)
        if i == 4:
            continue
        w.box(half, 19.2, w.length, .7, .8, CREAM, .2)
        w.box(half, 29.3, w.length, .7, .8, CREAM, .2)
        w.box(0 if i < 4 else w.length, 3, 1.9, 1.8, 37.4, CREAM, .35, top=False)
        for j, t in enumerate((.29, .73) if i < 4 else (.27, .71)):
            s = w.length*t
            arch(m, w, s, 6, 3.7, 8.4, WARM if occupied(i, j) else SHADE)
            pane(w, s, 21.6, 4.6, 5.4, WARM if occupied(i, j, 1) else PANE)
            pane(w, s, 31.6, 4.6, 3.6, WARM if occupied(i, j, 2) else PANE)
            pane(w, s, 36, 4.6, 3.7, WARM if occupied(i, j, 5) else PANE)
    # End stair towers stand proud of the brick base.
    for s in (-1, 1):
        y = s*63.2
        m.box(103.8, y, 2.5, 5.4, 7, 27.8, BRICK, bottom=False, top=CREAM)
        m.box(103.8, y, 30.3, 5, 6.6, 10.6, PANE, bottom=False, top=False)
        for z in (30.3, 34.4, 38.2):
            m.box(103.8, y, z, 5.3, 6.9, .6, CREAM)
    pavilion(m)


def bow(half, deep, n, x=99.6, y=.5):
    return [(x+deep*cos(pi*(i/n-.5)), y+half*sin(pi*(i/n-.5))) for i in range(n+1)]


def pavilion(m):
    """Rounded entry hall, its outdoor balcony and tall arched door."""
    n = 10 if m.detail else 6
    low, balcony, high = bow(11.6, 8.2, n), bow(12.9, 10.4, n), bow(10.8, 6.6, n)
    m.prism(low, 2.5, 29.6, STONE, cap=False)
    m.prism(balcony, 29.6, 30.95, CREAM, bottom=True)
    m.prism(high, 30.95, 41.4, STONE, cap=False)
    m.prism(bow(11.6, 7.4, n), 41.4, 42.3, CREAM, bottom=True)
    m.prism(bow(9.6, 5.6, n), 42.3, 43.9, '6b6d73', cap='c9c6be')
    if m.detail:
        m.rail([(*p, 32.1) for p in balcony], .09, STEEL, 4)
    for i, w in enumerate(m.walls(high)[:-1]):
        if 0 < i < n-1:
            for k, z in enumerate((31.9, 36.6)):
                w.panel(w.length/2, z, w.length*.8, 3.7, WARM if occupied(i, k, 1) else PANE, .1)
    w = m.wall((107.9, -4.4), (107.9, 5.4))
    w.box(4.9, 2.5, 9.8, 1.4, 20.5, CREAM, .1)
    w.arch(4.9, 6.4, 6.2, 13, STEEL, .92, 10 if m.detail else 5)
    w.arch(4.9, 6.4, 5.5, 12.4, glass('8a7a5c'), 1.0, 10 if m.detail else 5)
    if m.detail:
        for s in (-1, 1):
            w.panel(4.9+s, 6.4, .16, 11, STEEL, 1.1)
        w.panel(4.9, 12, 5.5, .2, STEEL, 1.12)
    m.light(110.5, .5, 10, 12, 'ffc98a')


def west(m):
    c0, c1, d0, d1, d2 = (ring(WEST2, k) for k in range(3, 8))
    strip(m, c0, 7.6, 10, CREAM)
    rake(m, c0, c1, 10, 16.8, 7, lambda i: PURPLE if 5 <= i <= 9 else SILVER)
    soffit(m, c0, c1, 8, 15, SHADE)
    # Two recessed glazed suite floors under the great upper deck.
    strip(m, c1, 16.8, 25.6, PANE)
    for i, (a, b) in enumerate(zip(c1, c1[1:])):
        w = m.wall(b, a)
        n = max(2, round(w.length/5.2))
        for j in range(n):
            for k, z in enumerate((17.7, 21.7)):
                if occupied(i, j, k):
                    w.panel(w.length*(j+.5)/n, z, w.length/n*.8, 2.5, WARM, .08)
            if m.detail:
                w.panel(w.length*j/n, 16.8, .28, 8, CREAM, .13)
        w.box(w.length/2, 20.5, w.length+.4, 1.6, .9, CREAM, .5)
    strip(m, d0, 23.8, 26, CREAM)
    soffit(m, c1, d0, 24.4, 23.8, CREAM)
    rake(m, d0, d1, 25.2, 30, 5, lambda i: PURPLE if 3 <= i <= 9 else SILVER)
    strip(m, d1, 30, 32, CREAM)
    # The far end is cut back by the corner block, so its last row is lower.
    ends = [41.6, 42.9]+[47.9]*(len(WEST2)-2)
    tiers = 11 if m.detail else 1
    for i, (a, b, c, d) in enumerate(zip(d1, d1[1:], d2, d2[1:])):
        tone = seats(PURPLE if 6 <= i <= 9 else SILVER)
        for j in range(tiers):
            s, t = j/tiers, (j+1)/tiers
            p, q, u, v = along(a, c, s), along(b, d, s), along(a, c, t), along(b, d, t)
            zp, zq = 32+s*(ends[i]-32), 32+s*(ends[i+1]-32)
            zu, zv = 32+t*(ends[i]-32), 32+t*(ends[i+1]-32)
            if m.detail:
                m.quad((*q, zq), (*p, zp), (*p, zu), (*q, zv), tone)
                zp, zq = zu, zv
            m.quad((*q, zq), (*p, zp), (*u, zu), (*v, zv), tone)
        m.quad((*c, ends[i]-2), (*d, ends[i+1]-2), (*d, ends[i+1]+.9), (*c, ends[i]+.9), CREAM)
        m.quad((*a, 28.6), (*b, 28.6), (*d, ends[i+1]-2), (*c, ends[i]-2), SHADE)
        m.quad((*d, ends[i+1]), (*c, ends[i]), (*c, ends[i]+.9), (*d, ends[i+1]+.9), CREAM)
    if m.detail:
        for i in range(1, len(d1)-1):
            w = m.wall(d1[i], d2[i])
            g = (ends[i]-32)/11+.06
            m.quad(w.pt(0, 32+g, .55), w.pt(w.length, ends[i]+g, .55),
                   w.pt(w.length, ends[i]+g, -.55), w.pt(0, 32+g, -.55), 'dcd6c9')
    for s, flip in ((0, True), (-1, False)):
        flank(m, [(c0[s], 10.9), (c1[s], 17.7)], 4, STONE, not flip)
        flank(m, [(c1[s], 25), (d0[s], 26.1), (d1[s], 30.9), (d1[s], 33.3), (d2[s], ends[s]+.9)], 4, STONE, not flip)
    # Street wall. Its bay treatment is estimated from the visible corner block.
    line = [along(a, b, .95) for a, b in zip(d1, d2)]
    for i, (a, b) in enumerate(zip(line, line[1:])):
        if i < 2:
            continue
        w = m.wall(a, b)
        half = w.length/2
        top = 44.4
        w.panel(half, 1, w.length, 16, BRICK, 0)
        w.panel(half, 17, w.length, top-17, STONE, 0)
        w.box(half, 16.7, w.length, .7, .8, CREAM, .2)
        w.box(w.length, 1, 1.7, 1.3, 41, CREAM, .3)
        n = max(1, round(w.length/6.4))
        for j in range(n):
            s = w.length*(j+.5)/n
            arch(m, w, s, 5.4, 3.4, 7.6, WARM if occupied(i, j, 3) else SHADE)
            for k, z in enumerate((19.4, 30)):
                pane(w, s, z, 3.8, 7.6, WARM if occupied(i, j, k) else PANE, 1)
    # The surveyed club wing projects beside the north half of the stand.
    club = [(-101.5, 1), (-93, 80), (-96, 83), (-114.6, 2.4)]
    m.prism(club, -3, 30, STONE, 'd6d1c5')
    w = m.wall(club[2], club[3])
    w.panel(w.length/2, -3, w.length, 16, BRICK, .06)
    w.box(w.length/2, 13, w.length, .7, .8, CREAM, .2)
    w.box(w.length/2, 29, w.length, 1, 1.4, CREAM, .2)
    for j in range(12):
        s = w.length*(j+.5)/12
        arch(m, w, s, 5.4, 3.6, 5.8, WARM if occupied(j, 2) else SHADE)
        pane(w, s, 15.6, 4.4, 11.6, WARM if occupied(j, 4) else PANE, 2)
        if m.detail:
            w.panel(s, 21.4, 4.4, .5, CREAM, .2)
            w.box(w.length*j/12, 5, 1, .9, 24, CREAM, .3, top=False)
    # Camera position and four floodlight frames along the back row.
    m.box(-101, .8, 47.4, 4.2, 13.2, 3.4, STEEL, top='a8a8a6', bottom=False)
    for x, y, long, a in ((-96.8, -60.4, 11, 97), (-100.1, -21, 13, 92), (-100.3, 21, 13.6, 88), (-93.2, 73.4, 13, 80)):
        rack(m, x, y, 46.5, long, 53.6, radians(a))


def corners(m):
    """The two masonry blocks that frame the north entrances."""
    nw = [(-52, 113), (-47.5, 112), (-55, 126.7), (-71, 115), (-79, 102), (-66, 105)]
    ne = [(48, 111), (63.7, 101), (73, 112.5), (56.2, 125)]
    for plan, top, faces in ((nw, 35.4, (1, 2, 3)), (ne, 26, (1, 2, 3))):
        m.prism(plan, 1, top-1.5, BRICK, cap=False)
        m.prism([along(p, (sum(q[0] for q in plan)/len(plan), sum(q[1] for q in plan)/len(plan)), -.025) for p in plan],
                top-1.5, top, CREAM, 'd8d3c8', bottom=True)
        for k, w in enumerate(m.walls(plan)):
            if k not in faces:
                continue
            s = w.length/2
            arch(m, w, s, 5.2, min(6.4, w.length*.42), 8.6, SHADE, .7)
            w.box(s, 16.6, w.length*.98, .5, .7, CREAM, .1)
            for j in (-1, 0, 1):
                if top > 30:
                    w.panel(s+j*2.6, 22, 1.5, 8, WARM if j == k-2 else PANE, .12)
                elif m.detail:
                    w.box(s+j*2.6, 19.4, 1.3, .5, 1.8, CREAM, .1)
            if top > 30:
                m.light(*w.xy(s, 3), 9, 9, 'ffc98a')


def south_board(m):
    """The replacement screen on its surveyed footing beside the open end."""
    x, y, a = 40.05, -77, radians(45)
    for s in (-1, 1):
        m.column(x+s*5.2*cos(a), y+s*5.2*sin(a), 4.5, .55, 7.6, STEEL, 6, cap=False)
    m.box(x, y, 11.7, 17.4, 2, 9.4, '30313c', a)
    c, s = 8.7*cos(a), 8.7*sin(a)
    m.wall((x+c, y+s), (x-c, y-s)).panel(8.7, 12.2, 16.6, 8.4, display('6656a0'), 1.1)


def plaza(m):
    """Pale concourse paving on the local ground, clear of neighboring roofs."""
    outer = [(-50, -84), (0, -84), (34, -84), (62, -74), (108, -76), (111, 60), (100, 84), (80, 118), (58, 132),
             (0, 128), (-56, 132), (-80, 118), (-101, 84), (-120, 0), (-108, -68)]
    with m.drape():
        m.cap(outer, .06, 'd3ccbd', [ring(BOWL, 4)[::-1]])


def build(m):
    plaza(m)
    field(m)
    lower(m)
    north(m)
    east(m)
    west(m)
    corners(m)
    south_board(m)
    # Four banks on the club roof, seen after the survey. Their height is estimated.
    for y in (-45, -20, 22, 47):
        rack(m, 76, y, 41.9, 10.5, 46.4, pi/2)
