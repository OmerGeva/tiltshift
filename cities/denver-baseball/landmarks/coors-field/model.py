"""Brick ballpark in LoDo: three green decks, a steel canopy and a clock prow.

Local metres match the survey pack's frame. Z = 0 is the playing field, which
sits about 7.6 m below Blake Street, so street doors start near Z = 7.6.
"""
from math import atan2, ceil, cos, hypot, pi, radians, sin
from art import (along, brick, clay, display, edges, glass, lit, metal, pavers,
                 rectangle, seats, turf, warm, window)
from details import flag

PLACE = dict(
    name="Coors Field",
    at=[-104.994, 39.756],
    angle=0,
    group="stadium",
    detail=62,
    replace=[],
    # The field lies below the smoothed 32 m terrain mesh, so open the ground there.
    cut=[[(-84, 49), (-77, 30), (-54, -20),
          (-39, -41), (-18.5, -52.5), (-6, -50.5), (34, -16), (58, 18), (68, 36), (56, 67), (17, 106), (-37, 95), (-49, 86)]],
    anchor=[-14, 20, 40],
    view=[-14, -14, 12, 17.05, 52, 28],
)

STREET = 7.6
GREEN = "39705c"        # seats
PURPLE = "7a55b8"       # the mile-high row
STEEL = metal("3f5f58")  # painted structural steel
DARK = "2b3f3c"
ROOF = metal("a9b9c1")
CONCRETE = "c9c4b7"
BRICK = brick("ad6450")
OLD_BRICK = brick("99523f")
STONE = "dcc7a0"
FLAT = "b9b3a6"
PANE = glass("3b5660")

# Matching stations, west end round home plate to the right field corner.
# canopy outer, canopy inner, upper deck front, club deck front, field wall
BOWL = [
    ((-123, 11), (-111.5, 18), (-102, 30.5), (-98.5, 31), (-76, 30)),
    ((-114, -11), (-102, -7), (-89, -2), (-85.5, 0), (-69, 10)),
    ((-103, -30), (-92.5, -24), (-81, -16), (-77.5, -13.5), (-62, -4)),
    ((-90, -50), (-81, -42), (-71.5, -31), (-68, -28), (-53, -19)),
    ((-76, -68), (-69.5, -59), (-61.5, -46), (-58, -43), (-44.5, -31.5)),
    ((-69.5, -79), (-63.5, -69), (-55.5, -55), (-52.5, -51), (-38, -39)),
    ((-60, -89), (-54.5, -77), (-48, -64), (-45.5, -60), (-32.5, -45)),
    ((-48, -95.5), (-44, -83), (-40.5, -71), (-39, -67.5), (-27.5, -48.5)),
    ((-36, -101), (-33.5, -88.5), (-31, -76), (-30.3, -72.5), (-22.5, -50.2)),
    ((-23, -102.7), (-22, -90.5), (-21, -78), (-21, -75), (-18.5, -51)),
    ((-9, -102.7), (-9.5, -90.5), (-10, -78), (-10, -75), (-12.5, -51)),
    ((4, -100), (2, -88.5), (0, -76), (-.5, -73), (-7, -49.5)),
    ((16, -94.5), (13, -84), (9.5, -71), (8, -66), (-1, -46)),
    ((36, -78), (29.5, -68.5), (24.5, -54), (21, -51), (12, -34)),
    ((67, -48.5), (58, -40), (48.5, -31), (45, -27.5), (32, -16)),
    ((103, -12.5), (90, -9), (74.5, -5.5), (69, -2.5), (49, 7)),
    ((109.5, -1), (98, 1), (84, 4), (81.5, 6), (56, 19)),
    ((109.5, 43), (98, 40), (84, 35), (81.5, 34.5), (66, 35)),
]
# The right field wing keeps the canopy but carries roof terraces below it.
WING = [BOWL[-1][:4], ((30, 124.5), (20, 114.5), (11.5, 106.5), (10.3, 105.7))]
FIELD = [s[4] for s in BOWL] + [
    (65, 40), (57, 48.5), (46, 60), (35, 71), (24, 81), (14.5, 92), (8, 94),
    (-35.5, 94), (-47.5, 85), (-58, 75), (-75, 57.5), (-83, 49)]
HOME = (-15, -31.5)
THETA = radians(41.3)


def split(stations, longest):
    """Subdivide matching stations so that each seating block has its aisles."""
    out = []
    for s, t in zip(stations, stations[1:]):
        n = max(1, ceil(hypot(t[0][0]-s[0][0], t[0][1]-s[0][1])/longest))
        out += [tuple(along(a, b, i/n) for a, b in zip(s, t)) for i in range(n)]
    return out+[stations[-1]]


def mix(a, b, t):
    return [along(p, q, t) for p, q in zip(a, b)]


def deck(m, front, back, z, top, rows, tint=GREEN, lip=1.0, ends=True):
    """Seating rake with parapet and soffit. Fronts run counterclockwise."""
    for (a, b), (p, q) in zip(zip(front, front[1:]), zip(back, back[1:])):
        m.quad((*b, z-lip), (*a, z-lip), (*a, z+.55), (*b, z+.55), DARK)
        m.quad((*a, z-lip), (*b, z-lip), (*q, top-.9), (*p, top-.9), CONCRETE)
        m.quad((*p, top-.9), (*q, top-.9), (*q, top), (*p, top), CONCRETE)
        if not m.detail:
            m.quad((*b, z), (*a, z), (*p, top), (*q, top), seats(tint))
            continue
        cut = min(.2, .62/hypot(b[0]-a[0], b[1]-a[1]))
        a1, b1, p1, q1 = along(a, b, cut), along(b, a, cut), along(p, q, cut), along(q, p, cut)
        for c, d, r, s in ((a, a1, p, p1), (b1, b, q1, q)):
            m.quad((*d, z+.06), (*c, z+.06), (*r, top+.06), (*s, top+.06), CONCRETE)
        for j in range(rows):
            h, t = z+(top-z)*j/rows, z+(top-z)*(j+1)/rows
            u, v = along(a1, p1, j/rows), along(b1, q1, j/rows)
            r, s = along(a1, p1, (j+1)/rows), along(b1, q1, (j+1)/rows)
            m.quad((*v, h), (*u, h), (*u, t), (*v, t), seats(tint))
            m.quad((*v, t), (*u, t), (*r, t), (*s, t), seats(tint))
    if ends:
        for i in (0, -1):
            a, p = front[i], back[i]
            m.quad((*a, z-lip), (*p, top-.9), (*p, top), (*a, z+.1), CONCRETE)
            m.quad((*a, z+.1), (*p, top), (*p, top-.9), (*a, z-lip), CONCRETE)


def curtain_line(m, path, z, top, tint):
    """A wall seen from the field side and from behind."""
    for a, b in zip(path, path[1:]):
        m.quad((*b, z), (*a, z), (*a, top), (*b, top), tint)
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), tint)


def playing_field(m):
    # Floor for the ground opening, then sloped aisles in the two field corners.
    m.cap([(-15+(x+15)*1.04, 20+(y-20)*1.04) for x, y in PLACE["cut"][0]], .1, "a9a498")
    for ramp in ([(-83, 48.1, 1.4), (-83.5, 50, 1.4), (-102, 60.5, 7.8), (-105, 52, 7.8)],
                 [(66, 35, 1.4), (84, 35, 7.3), (84, 41, 7.3), (65.5, 40, 1.4)]):
        m.quad(*ramp, CONCRETE)
    m.prism(FIELD, -2, .3, "8f8578", clay("a87457"))
    grass = [(-11+(x+11)*.945, 21+(y-21)*.94) for x, y in FIELD]
    m.cap(grass, .37, turf("5f9f4f"))
    if m.detail:
        # Mowing bands run from foul line to foul line.
        ux, uy = cos(THETA+pi/4), sin(THETA+pi/4)
        for k in range(-2, 17, 2):
            ring = grass
            for sign, edge in ((1, k*7.6), (-1, (k+1)*7.6)):
                kept = []
                for p, q in edges(ring):
                    u, v = (sign*((r[0]-HOME[0])*ux+(r[1]-HOME[1])*uy-edge) for r in (p, q))
                    if u >= 0:
                        kept.append(p)
                    if u*v < 0:
                        kept.append(along(p, q, u/(u-v)))
                ring = kept
            if len(ring) > 2:
                m.cap(ring, .41, turf("6fae59"))

    def at(x, y):
        return (HOME[0]+x*cos(THETA)-y*sin(THETA), HOME[1]+x*sin(THETA)+y*cos(THETA))
    mound = at(13.04, 13.04)
    n = 24 if m.detail else 10
    arc = [(mound[0]+28.96*cos(t), mound[1]+28.96*sin(t)) for t in
           (THETA-.41+2.39*i/n for i in range(n+1))]
    m.cap(arc+[at(-1.5, 27.5), at(-1.5, -1.5), at(27.5, -1.5)], .46, clay("c5835a"))
    m.cap(rectangle(*at(13.72, 13.72), 24.4, 24.4, THETA), .51, turf("5f9f4f"))
    m.column(*HOME, .3, 3.96, .24, clay("c5835a"), 16 if m.detail else 6)
    m.column(*mound, .51, 2.74, .26, clay("c5835a"), 14 if m.detail else 6, 1.6)
    if m.detail:
        for i, j in ((1, 0), (1, 1), (0, 1)):
            m.box(*at(i*27.43, j*27.43), .5, .6, .6, .12, "fff9e8", THETA)
        m.box(*mound, .77, .61, .2, .06, "fff9e8", THETA+pi/4)
        m.box(*HOME, .54, .5, .5, .05, "fff9e8", THETA)
    for u, v in ((105.2, 0), (0, 104.4)):
        p = at(u, v)
        if m.detail:
            m.wire((*HOME, .62), (*p, .5), .09, "fffbe8")
        m.column(*p, .3, .2, 17, lit("f0c33a"), 6)
    # Padded wall. The right field side is the taller one.
    for i, w in enumerate(m.walls(FIELD)):
        h = 5.0 if 17 <= i <= 22 else 2.5 if i > 22 else 1.15
        if m.detail:
            w.box(w.length/2, .3, w.length+.1, .4, h, "2f5a4d")
        else:
            m.quad(w.pt(w.length, .3), w.pt(0, .3), w.pt(0, .3+h), w.pt(w.length, .3+h), "2f5a4d")
        if i > 16 and m.detail:
            w.box(w.length/2, .3+h, w.length, .5, .16, "e3b83c")
    # Out-of-town scoreboard built into the right field wall.
    w = m.wall(FIELD[19], FIELD[20])
    w.panel(w.length/2, 1.6, w.length-1.4, 2.9, display("294a44"), -.28)
    # Dugout roofs on both baselines.
    for a, b in ((FIELD[3], FIELD[4]), (FIELD[13], FIELD[14])):
        w = m.wall(a, b)
        w.box(w.length*.5, .4, 18, 3.4, 1.55, "46536b", 1.6)


def bowl(m):
    st = split(BOWL, 12.8) if m.detail else BOWL
    outer, inner, upper, club, field = (list(c) for c in zip(*st))
    # Lower bowl.
    back = mix(club, upper, 1.9)
    deck(m, field, back, 1.35, 7.3, 11, lip=1.6)
    curtain_line(m, back, 7.2, 11.6, warm("6f6250"))
    # Club level and the glazed suites behind it.
    rear = mix(upper, inner, .42)
    deck(m, club, rear, 10.7, 14.4, 5, lip=1.1)
    curtain_line(m, mix(upper, inner, .4), 14.4, 20.9, PANE)
    for i, (a, b) in enumerate(zip(mix(upper, inner, .385), mix(upper, inner, .385)[1:])):
        for k in range(2):
            if (i*5+k*3) % 4 == 0:
                w = m.wall(b, a)
                w.panel(w.length*.5, 15+2.9*k, min(4.2, w.length*.7), 1.8, window("ffd49a"), .1)
    # Upper deck. The purple band marks one mile above sea level.
    crown = mix(inner, outer, .86)
    lower, higher = mix(upper, crown, .655), mix(upper, crown, .69)
    zz = lambda t: 20.7+(35.2-20.7)*t
    deck(m, upper, lower, 20.7, zz(.655), 11, lip=1.5)
    deck(m, lower, higher, zz(.655), zz(.69), 1, PURPLE, lip=.0)
    deck(m, higher, crown, zz(.69), 35.2, 3, lip=.0)
    for a, b in zip(upper, upper[1:]):
        w = m.wall(b, a)
        w.panel(w.length/2, 19.5, w.length, .75, display("3a5578"), .06)
    # Enclosed concourses below the rake.
    curtain_line(m, mix(inner, outer, .55), 0, 30.5, "8d8a80")
    # Back of the upper deck.
    for i, (a, b) in enumerate(zip(outer, outer[1:])):
        w = m.wall(a, b)
        w.box(w.length/2, 30.6, w.length, .5, .9, STEEL, -.6)
        if m.detail:
            w.box(w.length/2, 24.1, w.length, .4, 1.1, STEEL, -.6)
            m.wire(w.pt(0, 25, -.6), w.pt(w.length/2, 30.6, -.6), .16, STEEL)
            m.wire(w.pt(w.length/2, 30.6, -.6), w.pt(w.length, 25, -.6), .16, STEEL)
            m.wire(w.pt(0, 31.4, -.6), w.pt(w.length/2, 37, -.6), .16, STEEL)
            m.wire(w.pt(w.length/2, 37, -.6), w.pt(w.length, 31.4, -.6), .16, STEEL)


def canopy(m):
    wing = [WING[0], WING[1]]
    st = split(BOWL, 12.8)+split(wing, 12.8)[1:] if m.detail else BOWL+wing[1:]
    outer, inner = [s[0] for s in st], [s[1] for s in st]
    for a, b, p, q in zip(outer, outer[1:], inner, inner[1:]):
        m.quad((*a, 37.9), (*b, 37.9), (*q, 39.4), (*p, 39.4), ROOF)
        m.quad((*b, 37.45), (*a, 37.45), (*p, 38.95), (*q, 38.95), "62716f")
        m.quad((*a, 37.2), (*b, 37.2), (*b, 37.9), (*a, 37.9), STEEL)
        m.quad((*q, 38.6), (*p, 38.6), (*p, 39.4), (*q, 39.4), STEEL)
    for i in (0, -1):
        a, p = outer[i], inner[i]
        ring = ((*a, 37.45), (*p, 38.95), (*p, 39.4), (*a, 37.9))
        m.quad(*ring, STEEL)
        m.quad(*ring[::-1], STEEL)
    for i, (a, p) in enumerate(zip(outer, inner)):
        post = along(a, p, .06)
        m.beam((*post, 23.8), (*post, 37.7), .34, STEEL, 4)
        if m.detail:
            far = along(a, p, .95)
            m.wire((*post, 35.4), (*far, 38.5), .17, STEEL)
            for j in range(3):
                u, v = along(post, far, j/3), along(post, far, (j+.5)/3)
                m.wire((*u, 37.5+1.4*j/3), (*v, 35.4+3.1*(j+.5)/3), .11, STEEL)


def light_frame(m, a, b, base, top, posts):
    """Four-post lattice frame. The lamps face the diamond."""
    w = m.wall(a, b)
    for i in range(posts):
        s = .8+(w.length-1.6)*i/(posts-1)
        if m.detail:
            for k in (-.75, .75):
                m.beam(w.pt(s+k, base), w.pt(s+k, top-.2), .2, STEEL, 4)
            steps = 5
            for j in range(steps):
                h, t = base+(top-base)*j/steps, base+(top-base)*(j+1)/steps
                k = .75 if j % 2 else -.75
                m.wire(w.pt(s+k, h), w.pt(s-k, t), .1, STEEL)
        else:
            m.beam(w.pt(s, base), w.pt(s, top-.2), .55, STEEL, 4)
    w.box(w.length/2, top-2.7, w.length, .7, .35, STEEL)
    w.box(w.length/2, top-.35, w.length, .7, .35, STEEL)
    w.box(w.length/2, top-2.35, w.length-1, .25, 2, "52665f")
    n = round(w.length/2.1) if m.detail else posts-1
    for i in range(n):
        for j in range(2 if m.detail else 1):
            w.panel((i+.5)*w.length/n, top-2.2+j*.95, w.length/n-.5,
                    .75 if m.detail else 1.7, lit("fff4d6"), .2)


def facade(m, a, b, base, top, floor=STREET, windows=True):
    """Brick bays between piers, with a patterned belt and stone courses."""
    w = m.wall(a, b)
    n = max(1, round(w.length/8.6))
    bay = w.length/n
    belt = floor+6.5
    w.box(w.length/2, top-.55, w.length, .5, .75, STONE, .12)
    if not m.detail:
        if windows:
            w.panel(w.length/2, belt, w.length, .6, STONE, .05)
        for i in range(n if windows else 0):
            w.panel((i+.5)*bay, belt+2.4, bay*.62, max(1, top-belt-4), PANE, .06)
        return
    if windows:
        w.box(w.length/2, belt, w.length, .3, .35, STONE, .1)
        w.box(w.length/2, belt+1.6, w.length, .3, .25, STONE, .1)
    for i in range(n+1):
        s = min(max(i*bay, .8), w.length-.8)
        w.box(s, base, 1.5, .9, top-base+.7, BRICK, .25)
        w.box(s, top+.7, 1.8, 1.2, .35, STONE, .25)
    for i in range(n if windows else 0):
        s = (i+.5)*bay
        w.panel(s, floor+.1, bay-2.6, 4.1, glass("2c3a3b"), .05)
        w.box(s, floor+4.5, bay-1.7, 1.5, .18, STEEL, .75)
        for k in (-1, 0, 1):   # raised lozenges in the belt
            c = s+k*(bay-2.4)/3
            m.quad(w.pt(c-.95, belt+.97, .08), w.pt(c, belt+.5, .08),
                   w.pt(c+.95, belt+.97, .08), w.pt(c, belt+1.45, .08), STONE)
        height = (top-belt-4.1)/2
        if height < 1:
            continue
        for f in range(2):
            for k in (-1, 0, 1):
                on = (i*7+f*5+k*3+round(a[0])) % 9 == 0
                w.panel(s+k*(bay-2)/3, belt+2.3+f*(height+.7), (bay-2)/3-.55, height,
                        window("ffd9a0") if on else PANE, .06)


def block(m, ring, top, faces=(), base=0, floor=STREET, paint=BRICK):
    m.prism(ring, base, top, paint, FLAT)
    for i, windows in faces:
        facade(m, ring[i], ring[(i+1) % len(ring)], base, top, floor, windows)


def tower(m, x, y, side, top, base=0, floor=STREET):
    """Square brick stair tower with a pale crown."""
    a = pi/4
    m.box(x, y, base, side, side, top-base-1.9, BRICK, a, FLAT)
    m.box(x, y, top-1.9, side-1.1, side-1.1, 1.5, metal("9fa8a5"), a, False)
    m.box(x, y, top-.4, side+.5, side+.5, .4, "c4c2ba", a)
    if m.detail:
        m.box(x, y, top-2.25, side+.35, side+.35, .4, STONE, a)
        m.box(x, y, floor+6.5, side+.3, side+.3, .35, STONE, a)
        for w in m.walls(rectangle(x, y, side, side, a)):
            for k in (-1, 1):
                w.panel(w.length/2+k*1.7, floor+8.4, 1.3, top-floor-12.4, PANE, .06)


def vault(m, x, y, length, width, a, eaves, top, base=0):
    """Brick gate house under a segmental metal roof, axis along angle a."""
    m.box(x, y, base, length, width, eaves-base, BRICK, a, FLAT)
    ca, sa = cos(a), sin(a)
    n = 8 if m.detail else 4

    def pt(u, t):
        v = width*.5*(1-2*t)
        return (x+u*ca-v*sa, y+u*sa+v*ca, eaves+(top-eaves)*sin(pi*t)**.75)
    for i in range(n):
        s, t = i/n, (i+1)/n
        m.quad(pt(-length/2, t), pt(length/2, t), pt(length/2, s), pt(-length/2, s), ROOF)
        for u, order in ((-length/2, 1), (length/2, -1)):
            tri = [(*pt(u, .5)[:2], eaves), pt(u, s), pt(u, t)][::order]
            m.tri(*tri, PANE)
    if m.detail:
        for w in m.walls(rectangle(x, y, length, width, a)):
            for k in (-1, 0, 1):
                w.panel(w.length/2+k*4.2, eaves-9, 2.6, 6.4, PANE, .06)
            w.box(w.length/2, eaves-1, w.length, .5, .6, STONE, .15)


def home_plate_entry(m):
    """Curved prow at 20th and Blake with a blank clock pier."""
    prow = [(-27, -132), (-22, -136.6), (-16.5, -139.4), (-13.4, -140.2),
            (-6.6, -140.2), (-3.5, -139.4), (2, -136.6), (7, -132)]
    m.prism(prow+[(2, -128), (-22, -128)], 5, 28.2, BRICK, FLAT)
    for i, (a, b) in enumerate(zip(prow, prow[1:])):
        w = m.wall(a, b)
        for z, h in ((14.1, .35), (15.8, .28), (20.4, .25), (27.6, .6)):
            if m.detail:
                w.box(w.length/2, z, w.length+.1, .4, h, STONE, .12)
            elif z in (14.1, 27.6):
                w.panel(w.length/2, z, w.length, .6, STONE, .1)
        if i == 3:
            continue
        w.panel(w.length/2, STREET, w.length-.5, 5.5, warm("65503c") if i in (2, 4)
                else glass("2c3a3b"), .06)
        if m.detail:
            for f, z in enumerate((16.6, 21.2)):
                for k in (-.5, .5):
                    on = (i+f*2+(k > 0)) % 5 == 0
                    w.panel(w.length/2+k*w.length*.46, z, w.length*.33, 3.5,
                            window("ffd9a0") if on else PANE, .07)
            m.quad(w.pt(w.length*.15, 15.1, .1), w.pt(w.length*.5, 14.6, .1),
                   w.pt(w.length*.85, 15.1, .1), w.pt(w.length*.5, 15.7, .1), STONE)
    for x, y, a in ((-26, -131.4, -.75), (6, -131.4, .75)):
        m.box(x, y, 5, 3.6, 3.6, 26, BRICK, a)
        m.box(x, y, 31, 4, 4, .4, STONE, a)
    # Pergolas flank the clock.
    for x in (-19, -1):
        m.box(x, -132.4, 30.2, 8.4, 5.4, .35, STEEL)
        for k in (-3.6, 3.6):
            m.box(x+k, -134.4, 28.2, .35, .35, 2.1, STEEL)
    # Clock pier and its curved hood.
    m.box(-10, -138.2, 5, 6.8, 5.6, 28.8, BRICK, top=STONE)
    m.box(-10, -138.2, 28.6, 7.2, 6, .45, STONE)
    m.box(-10, -137.8, 33.8, 5.2, 4.2, 1.9, BRICK)
    w = m.wall((-13.4, -141), (-6.6, -141))
    w.panel(3.4, 16.6, 1.9, 3.5, PANE, .06)
    w.panel(3.4, 21.2, 1.9, 3.5, PANE, .06)
    if m.detail:
        w.clock(3.4, 35.3, 2.35, out=.35)
    else:
        rim = [w.pt(3.4+2.35*cos(pi*i/4), 35.3+2.35*sin(pi*i/4), .35) for i in range(8)]
        for i in range(1, 7):
            m.tri(rim[0], rim[i], rim[i+1], lit("fff2d0"))
    n = 10 if m.detail else 5
    hood = [(-10+3.75*cos(pi*i/n), 35.4+3.75*sin(pi*i/n)) for i in range(n+1)]
    for (x, z), (u, t) in zip(hood, hood[1:]):
        m.quad((x, -141.9, z), (x, -135.8, z), (u, -135.8, t), (u, -141.9, t), STEEL)
        m.quad((u, -141.9, t), (u, -135.8, t), (x, -135.8, z), (x, -141.9, z), STEEL)
        m.tri((-10, -136, 35.4), (u, -136, t), (x, -136, z), BRICK)
        m.tri((-10, -140.2, 35.4), (x, -140.2, z), (u, -140.2, t), BRICK)
    flag(m, -10, -137, 38.9, 9, 1.2)


def buildings(m):
    ring = [s[0] for s in BOWL[6:13]]
    block(m, [(-67, -92.5), (-27, -132), (7, -132), (52, -83.5), (38, -77)]+ring[::-1],
          24, [(0, True), (2, True)], 3)
    # Two halves of the raised administration roof, split by a light well.
    for path in ([(-33, -106), (-22, -122), (-22, -131), (-11.5, -131), (-11.5, -106)],
                 [(-9, -106), (-9, -131), (2, -131), (1, -121), (13, -105)]):
        m.prism(path, 24, 28.2, BRICK, "8b8c88")
    m.box(-20, -106.5, 28.2, 9, 5, 2, metal("9fa8a5"))
    m.box(0, -105.5, 28.2, 8, 5, 2, metal("9fa8a5"))
    home_plate_entry(m)
    # Twentieth Street side.
    block(m, [(-135, -21), (-84, -76), (-76.5, -68.5), (-90, -50), (-103, -30),
              (-109, -20), (-118, -24), (-126, -14)], 24.1, [(0, True)], 0)
    m.box(-112.5, -23, 24.1, 5.5, 9, 4.2, metal("9fa8a5"), .35)
    # Blake Street side.
    block(m, [(63, -61), (78, -62), (108, -30), (110, -24), (102.5, -14),
              (65.5, -47), (56, -57.5)], 24, [(1, True)], 3)
    # Short links between the towers, gate house and bowl.
    for path in ([(-83.5, -75.5), (-78, -80), (-66, -80), (-69.5, -76), (-76.5, -68)],
                 [(39, -75), (52, -83.4), (66, -60), (56, -57.6)],
                 [(102.5, -14), (110, -24), (121, -8), (110, -1)]):
        m.prism(path, 3, 23.8, BRICK, FLAT)
    # Older warehouse at the corner, kept plain with small windows.
    old = [(110, -2), (121, -8), (131, -17), (147, 0), (121, 28.5), (110, 30)]
    m.prism(old, 3, 26.3, OLD_BRICK, FLAT)
    m.box(128.5, -10.5, 26.3, 9, 7, 3.9, OLD_BRICK, pi/4, FLAT)
    for i in (2, 3):
        w = m.wall(old[i], old[i+1])
        w.box(w.length/2, 25.7, w.length, .4, .6, STONE, .1)
        n = round(w.length/4)
        for f in range(4 if m.detail else 0):
            for j in range(n):
                on = (j*3+f*5+i) % 8 == 0
                w.panel((j+.5)*w.length/n, 9+f*4.3, 1.4, 2.5,
                        window("ffd9a0") if on else PANE, .06)
    # Right field side.
    block(m, [(109.5, 30), (119, 46), (84, 84), (76, 77), (109.5, 43)], 24, [(1, True)], 0, 7)
    block(m, [(41, 111.5), (70, 83), (74.5, 95), (46, 123.5)], 28, [(2, True)], 0, 2.4)
    block(m, [(50.5, 120), (74.5, 95.5), (78, 99), (54, 123)], 14.8, [(1, False)], 0, 2.4)
    tower(m, -72, -84, 12, 28.4, 3)
    tower(m, 115.5, -17, 13, 28.6, 3)
    tower(m, 121, 40.5, 13, 31.2)
    tower(m, 74, 88, 13, 31.2, 0, 3)
    tower(m, 38, 122.5, 13, 31.2, 0, 2)
    vault(m, 60, -72, 18, 17, -pi/4, 30.8, 34.4, 3)
    vault(m, -142.5, -6.5, 19, 19, pi/4, 30.6, 35.4)
    # Circulation ramps behind the left field corner of the upper deck.
    ramp = [(-146.5, 6), (-134, -6), (-126, -6), (-120, -14), (-113, -12), (-115.5, -2),
            (-123, 11), (-140, 13.5)]
    for z in (12.5, 18.3, 23.5):
        m.prism(ramp, z, z+.65, CONCRETE, bottom=m.detail)
    m.prism([(-128+(x+130)*.75, 3+(y-3)*.7) for x, y in ramp], 0, 23.5, "8a837a", cap=False)
    for p in ramp if m.detail else ():
        m.beam((*p, 1), (*p, 23.5), .32, STEEL, 4)


def left_field(m):
    # Raised concourse behind the open bleachers.
    m.prism([(-119, 4), (-107, 19), (-103.5, 30.5), (-105, 52), (-101, 61.5), (-93, 70), (-73, 90.5),
             (-59, 105.5), (-48, 113), (-42, 114.7), (-42, 131), (-50, 131), (-92, 88),
             (-131, 52), (-147, 31), (-139, 15), (-124, 12)], -1, 7.9, BRICK, pavers("b7aa98"))
    deck(m, [(-76, 30), (-83, 48)][::-1], [(-101, 31), (-105, 52)][::-1], 1.35, 7.6, 12)
    front = [(-18, 94.4), (-35.5, 94.4), (-41, 90), (-47.5, 85.2), (-58, 75.2), (-66.5, 66.4),
             (-75, 57.8), (-83.5, 50)]
    rear = [(-18, 114.7), (-35, 114.7), (-48, 113), (-59, 105.5), (-73, 90.5), (-83, 80.3),
            (-93, 70), (-102, 60.5)]
    deck(m, front[::-1], rear[::-1], 2.6, 7.9, 10, lip=2.6)
    wall = [(-50, 129), (-58, 138), (-100, 94), (-92, 87)]
    block(m, wall, 12.2, [(1, False)], -1, 1)
    a = pi/4
    m.box(-99.5, 84.5, -1, 11, 11, 16.6, BRICK, a, FLAT)
    m.box(-115, 66, -1, 32, 13, 13.4, BRICK, a, FLAT)
    m.box(-116.5, 60.5, 12.4, 10, 9, 2.9, BRICK, a, FLAT)
    m.box(-134, 32, -1, 13, 13, 12.6, BRICK, a, FLAT)
    # Video board. A plain faceted ridge crowns the blank screen.
    w = m.wall((-88, 90.5), (-55.5, 123.5))
    L = w.length
    w.box(4, 11.5, 7.6, 1.6, 12.5, "31504b")
    w.box(L-6, 11.5, 11.6, 1.6, 12.5, "31504b")
    w.box(4, 12.6, 6.6, .3, 10, display("304a5c"), 1)
    w.box(L-6, 12.6, 10.4, .3, 10, display("304a5c"), 1)
    lo, hi = 8.8, L-12.6
    profile = [(lo, 30), (lo+4, 32.4), (lo+8, 34.6), (lo+11, 37.8), (lo+13.2, 40.2),
               (lo+15.6, 37), (lo+19, 35.2), (hi, 31.4)]
    for out, tint, order in ((1, display("243b50"), 1), (-.6, DARK, -1)):
        for (s, z), (t, h) in zip(profile, profile[1:]):
            q = [w.pt(s, 11, out), w.pt(t, 11, out), w.pt(t, h, out), w.pt(s, z, out)]
            m.quad(*q[::order], tint)
    for (s, z), (t, h) in zip(profile, profile[1:]):
        m.quad(w.pt(s, z, 1), w.pt(t, h, 1), w.pt(t, h, -.6), w.pt(s, z, -.6), "7f9298")
    for s, z, k in ((lo, 30, -1), (hi, 31.4, 1)):
        q = [w.pt(s, 11, 1), w.pt(s, 11, -.6), w.pt(s, z, -.6), w.pt(s, z, 1)]
        m.quad(*q[::k], DARK)
    mid = lo+12
    for s in (mid-5, mid+5) if not m.detail else (mid-6, mid-4.4, mid+4.4, mid+6):
        m.beam(w.pt(s, 8, -1.6), w.pt(s, 55, -1.6), .26 if m.detail else .5, STEEL, 4)
    for j in range(5):
        w.box(mid, 44.2+2.25*j, 13, .5, .3, STEEL, -1.5)
        if j < 4 or m.detail:
            w.panel(mid, 44.8+2.25*min(j, 4), 12, 1.15, lit("fff4d6"), -1.1)
    if m.detail:
        for s in (1, 8.2, L-12, L-.6):
            m.beam(w.pt(s, 8, -1.4), w.pt(s, 25.5, -1.4), .24, STEEL, 4)


def rockpile(m):
    """Detached centre field bleachers between two open steel stair towers."""
    front = [(-40.5, 115.6), (-29, 115.6), (-17, 115.6), (-6, 115.6), (6.5, 115.6)]
    rear = [(-40.5, 141), (-29, 143.8), (-17, 145), (-6, 143.8), (6.5, 141)]
    if m.detail:
        front = front[:1]+[p for a, b in zip(front, front[1:]) for p in (along(a, b, .5), b)]
        rear = rear[:1]+[p for a, b in zip(rear, rear[1:]) for p in (along(a, b, .5), b)]
    deck(m, front[::-1], rear[::-1], 13.1, 25, 15, lip=1.6)
    # Curved brick base under the bleachers.
    base = [(x, y-1.4) for x, y in rear]
    m.prism([(-40.5, 128), (6.5, 128)]+base[::-1], -1, 9.4, BRICK, FLAT)
    curtain_line(m, [(x, y-.4) for x, y in rear], 12.4, 17.5, "ece8dc")
    for a, b in zip(rear, rear[1:]):
        w = m.wall(b, a)
        w.box(w.length/2, 26.1, w.length, .16, .16, STEEL)
        if m.detail:
            w.box(0, 9.4, .5, .5, 16.5, STEEL, -.5)
            w.panel(w.length/2, 18.4, w.length*.6, 2.4, PANE, .15)
            w.box(w.length/2, 8.7, w.length, .4, .7, STONE, .1)
    for x in (-48.5, 14.5):
        m.box(x, 140, 25.4, 11.8, 11.8, .75, "c8cdca", pi/4)
        m.box(x, 140, -1, 11, 11, 8.8, BRICK, pi/4, FLAT)
        for i, p in enumerate(rectangle(x, 140, 10.6, 10.6, pi/4)):
            m.beam((*p, 7.8), (*p, 25.4), .4, STEEL, 4)
            if m.detail:
                q = rectangle(x, 140, 10.6, 10.6, pi/4)[(i+1) % 4]
                for z in (13.6, 19.5):
                    m.beam((*p, z), (*q, z), .22, STEEL, 4)
                for z in (7.8, 13.6, 19.5):
                    m.wire((*p, z), (*q, z+5.8), .12, STEEL)
        if m.detail:
            for z in (13.4, 19.3):
                m.box(x, 140, z, 9.6, 9.6, .3, CONCRETE, pi/4)
    # Link to the right field gate, then the planted batter's eye.
    m.prism([(9, 131), (22.5, 117.5), (31, 126), (18, 139)], -1, 11.9, BRICK, FLAT)
    m.prism([(6.6, 115.7), (20, 116), (9, 130), (6.6, 130)], -1, 8.1, BRICK, FLAT)
    m.prism([(-17.5, 95), (13, 95), (9, 104), (13, 113), (6, 115), (-17.5, 115)], -1, 1.3,
            "78736a", turf("4d7a49"))
    m.box(-5.5, 115, 1.2, 23, .5, 11, "2c5145")
    for i in range(5 if m.detail else 3):
        m.column(-13+6.4*i, 100+(i*5 % 7), .8, 2.3, 1.5+(i % 3)*.5, "9a9186", 6 if m.detail else 5, 1.2)
    for i in range(9 if m.detail else 5):
        m.tree(-14.5+2.9*i, 108.5+(i*4 % 5), 1.2, 5.6+(i*3 % 4)*.7, "Pinus")


def right_field(m):
    stations = split(WING, 12.8) if m.detail else WING
    outer, inner, upper, club = (list(c) for c in zip(*stations))
    n = len(stations)
    # Short lower stand above the scoreboard, then open bullpens.
    deck(m, [(65.5, 40), (57.4, 48.8), (46.4, 60.4)], [(84, 41), (69.5, 55.6), (57, 68)],
         4.9, 7.4, 7, lip=4.6)
    m.prism([(46, 60.3), (56, 68), (17, 107), (12, 104), (14.5, 92)], -1, 1.2,
            "9a9184", clay("a87457"))
    m.prism([along(a, b, .15) for a, b in (((45, 63), (36, 90)), ((49, 68), (36, 90)),
            ((22, 95), (36, 90)), ((18, 91.5), (36, 90)))], 1.1, 1.28, turf("5f9f4f"))
    deck(m, club, mix(upper, inner, .5), 10.6, 15.6, 7, lip=1.2)
    curtain_line(m, mix(upper, inner, .52), 0, 20.4, "5e6a63")
    deck(m, upper, mix(upper, inner, .36), 20.7, 22.6, 5, lip=1.5)
    # Two-tier roof terrace under and in front of the canopy.
    a, b = mix(upper, inner, .36), mix(inner, outer, .97)
    m.prism(a[::-1]+b, 20.4, 24.5, "9b7866", "bba88e")
    w = m.wall(upper[-1], upper[0])
    for s, out, width, depth, top, tint in (
            (9, -10.2, 16, 7, 31.6, BRICK), (22.5, -9, 6, 6, 30, metal("7f8f8b")),
            (33, -8.6, 17, 9.5, 34, PANE), (47.5, -11.5, 6, 6, 30.2, metal("7f8f8b")),
            (59.5, -10.4, 18, 7.5, 32, BRICK)):
        w.box(s, 24.5, width, depth, top-24.5, tint, out, FLAT)
        w.box(s, top-.35, width+.6, depth+.6, .4, STEEL, out)
        if m.detail:
            for k in range(round(width/3)):
                on = (k+round(s)) % 3 == 0
                w.panel(s+(k+.5-round(width/3)/2)*3, 25.2, 2.3, 2.7,
                        window("ffd49a") if on else PANE, out+depth/2+.06)
    for i in range(n-1):
        q = m.wall(upper[i+1], upper[i])
        q.panel(q.length/2, 19.5, q.length, .75, display("3a5578"), .06)
        if m.detail:
            r = m.wall(a[i+1], a[i])
            r.box(r.length/2, 24.5, r.length, .1, 1, STEEL)


def build(m):
    playing_field(m)
    bowl(m)
    canopy(m)
    right_field(m)
    left_field(m)
    rockpile(m)
    buildings(m)
    light_frame(m, (-68, -75.5), (-103, -26), 37.9, 53.4, 4)
    light_frame(m, (72.5, -39), (29.5, -80), 37.9, 53.4, 4)
    light_frame(m, (34.5, 113), (64.5, 84), 38, 53.6, 4)
    w = m.wall((34.5, 113), (64.5, 84))   # raised centre of the right field bank
    w.box(w.length/2+1, 53.6, 8, .7, 2.1, STEEL)
    # Pools of light over the grass and at the gates.
    for x, y in ((-40, 40), (15, 40), (-14, 5), (-14, 70)):
        m.light(x, y, 14, 46, "fff0cf")
    for x, y in ((-10, -145), (72, -84), (128, 48), (62, 118), (-150, -16)):
        m.light(x, y, 11 if y < 60 else 6, 14, "ffc884")
