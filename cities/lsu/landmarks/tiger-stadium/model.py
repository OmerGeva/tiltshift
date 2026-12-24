"""Tiger Stadium, Baton Rouge. Local frame: +X east stand, +Y north end zone.

Outlines and heights below come from USGS lidar returns, read by bearing from
two focal points on the long axis. See source.json for what is estimated.
"""
from math import atan2, cos, hypot, pi, radians, sin
from art import (
    along, brick, curtain, display, glass, lit, metal, rectangle, seats, turf, window,
)
from architecture import floodlights

PLACE = dict(name='Tiger Stadium', at=[-91.18383085, 30.41205285], angle=23.3,
             group='attraction', order=9, view=[0, -14, 14, 16.95, 50, 128],
             detail=140, replace=[], clear=[[0, -14, 226, 246]], anchor=[0, -120, 58])

CONCRETE = "cfc8ba"
PALE = "e2dccf"
SHADE = "8f8a82"
DARK = "3b3a40"
MASONRY = brick("a98f84")
ALUMINUM = "d9dbdc"
CHAIR = "9893a4"
PURPLE = "54397f"
GOLD = "efb93c"
STEEL = metal("8b9396")


def polar(oy, *stations):
    """(bearing in degrees, radius) about a focal point on the long axis."""
    return [(r*cos(radians(a)), oy+r*sin(radians(a))) for a, r in stations]


def mirror(points):
    return [(-x, y) for x, y in points[::-1]]


def push(path, d):
    """Offset an open path to its right."""
    out = []
    for i, p in enumerate(path):
        a, b = path[max(0, i-1)], path[min(len(path)-1, i+1)]
        k = hypot(b[0]-a[0], b[1]-a[1])
        out.append((p[0]+d*(b[1]-a[1])/k, p[1]-d*(b[0]-a[0])/k))
    return out


def curtain_wall(m, path, z, top, tint):
    for a, b in zip(path, path[1:]):
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), tint)


def shelf(m, inner, outer, z, tint):
    for (a, b), (p, q) in zip(zip(inner, inner[1:]), zip(outer, outer[1:])):
        m.quad((*a, z), (*b, z), (*q, z), (*p, z), tint)


def tier(m, front, back, z, top, rows, color, *, aisles=1, depth=None, portals=(), parapet=.7, bend=0):
    """A stepped deck. With a depth it is a raised slab with an open underside."""
    paint = seats(color)

    def rise_at(t):
        # Older bowls steepen toward the back. Zero bend is a straight rake.
        return z+(top-z)*(t-bend*t*(1-t))
    for k, ((a, b), (p, q)) in enumerate(zip(zip(front, front[1:]), zip(back, back[1:]))):
        if depth:
            m.quad((*a, z-depth), (*b, z-depth), (*q, top-depth), (*p, top-depth), SHADE)
            m.quad((*a, z-depth), (*b, z-depth), (*b, z), (*a, z), PALE)
            m.quad((*p, top-depth), (*q, top-depth), (*q, top+parapet), (*p, top+parapet), CONCRETE)
        if not m.detail:
            for s, t in ((0, .5), (.5, 1)) if bend else ((0, 1),):
                m.quad((*along(a, p, s), rise_at(s)), (*along(b, q, s), rise_at(s)),
                       (*along(b, q, t), rise_at(t)), (*along(a, p, t), rise_at(t)), paint)
        else:
            for j in range(rows):
                s, t = j/rows, (j+1)/rows
                h, g = rise_at(s), rise_at(t)
                l, r, u, v = along(a, p, s), along(b, q, s), along(a, p, t), along(b, q, t)
                m.quad((*l, h), (*r, h), (*r, g), (*l, g), paint)
                m.quad((*l, g), (*r, g), (*v, g), (*u, g), paint)
        rise = (top-z)/rows

        def mark(c, half, s, t, tint, lift):
            if bend and t-s > .3:
                for j in range(4):
                    mark(c, half, s+(t-s)*j/4, s+(t-s)*(j+1)/4, tint, lift)
                return

            def at(e, f):
                u, v = along(a, p, f), along(b, q, f)
                w = hypot(v[0]-u[0], v[1]-u[1])
                return (*along(u, v, c+e*half/w), rise_at(f)+rise+lift)
            m.quad(at(-1, s), at(1, s), at(1, t), at(-1, t), tint)
        if m.detail:
            for i in range(aisles):
                mark(i/aisles+.5/aisles, .55, 0, 1-1/rows, "b9b6b0", .04)
            for f in portals:
                for i in range(aisles):
                    if (i+k+round(f*10)) % 2 == 0:
                        c = i/aisles+.5/aisles
                        mark(c, 1.75, f-.012, f+.082, PALE, .08)
                        mark(c, 1.2, f, f+.07, DARK, .13)
    if depth:
        for a, p in ((front[0], back[0]), (front[-1], back[-1])):
            m.quad((*a, z-depth), (*p, top-depth), (*p, top+parapet), (*a, z), PALE)


def football(m, z):
    white = "f6f5ea"
    m.cap([(-36, -58), (-28, -64), (28, -64), (36, -58), (36, 57), (28, 65), (-28, 65), (-36, 57)],
          z-.12, turf("4c8a4a"))
    for j in range(10):
        m.cap(rectangle(0, (j-4.5)*9.144, 48.77, 9.144), z, turf("6b9b4c" if j % 2 else "5e9046"))
    for s in (-1, 1):
        m.cap(rectangle(0, s*50.292, 48.77, 9.144), z, turf(PURPLE))
        for x in (-1, 1):
            m.cap(rectangle(x*20.4, s*50.292, 7.97, 9.144), z+.05, turf(GOLD))
        m.cap(rectangle(s*25.2, 0, 1.6, 113), z+.04, white)
        m.cap(rectangle(0, s*55.7, 52, 1.6), z+.05, white)
        # Paired-post goals with offset supports, as on this field.
        for x in (-2.82, 2.82):
            m.wire((x, s*56.6, z), (x, s*56.6, z+3.05), .13, "f8f6ec")
            m.wire((x, s*56.6, z+3.05), (x, s*54.86, z+3.05), .1, "f8f6ec")
            m.wire((x, s*54.86, z+3.05), (x, s*54.86, z+12.2), .09, "f8f6ec")
        m.wire((-2.82, s*54.86, z+3.05), (2.82, s*54.86, z+3.05), .1, "f8f6ec")
        # Team areas along each touchline, and the bordered 20-yard lines.
        m.cap(rectangle(s*28, 0, 3.2, 46), z+.02, GOLD)
        m.cap(rectangle(0, s*27.432, 48.77, .95), z+.05, PURPLE)
    for j in range(-10, 11):
        m.cap(rectangle(0, j*4.572, 48.77, .22), z+.1, white)
    if m.detail:
        for j in range(-49, 50):
            if j % 5:
                for x in (-6.1, 6.1):
                    m.cap(rectangle(x, j*.9144, .62, .14), z+.1, white)


# --- measured plan -------------------------------------------------------
NORTH = (27, 38, 49, 60, 70, 80, 90)
arc = polar(25, *zip(NORTH, (42, 42.5, 43.5, 44, 43, 42.3, 42)))
rim = polar(25, *zip(NORTH, (93.5, 93.5, 93.5, 93.5, 92.3, 91.3, 90.8)))
N_FRONT = [(38.5, 30), (39.6, 36)] + arc[:-1]
N_FRONT += [arc[-1]] + mirror(N_FRONT)
N_BACK = [(84.8, 32), (85, 48)] + rim
# The north-east quarter stands about two metres farther out.
N_BACK = [(84.8, 32), (85, 48)] + polar(25, *zip(NORTH[:-1], (96, 96, 95.8, 95.2, 93, 91.5))) + [rim[-1]] \
    + mirror(N_BACK[:-1])

SOUTH = (207, 216, 225, 234, 243, 252, 261, 270)


def south(first, radii):
    half = [first] + polar(-25, *zip(SOUTH, radii))
    return half + mirror(half[:-1])


S_FRONT = south((-38.5, -45), (43, 46, 48.5, 46.5, 46, 44, 42.5, 42))
S_LIP = south((-58, -47), (63, 66, 67.5, 67, 63.5, 61.5, 59.5, 59))
S_BACK = south((-84.8, -48), (91, 92.7, 93, 92, 91, 89.5, 86, 84))

# The first club tier meets the ends of the sideline decks behind the boards.
LINK = [(-71.5, -90), (-81.3, -95.9)], [(73, -91.5), (84.1, -97)]
CLUB = (231, 243, 252, 261, 270, 279, 288, 297, 309)
C_FRONT = polar(-25, *zip(CLUB, (92.5, 91, 90, 86, 84, 84, 89, 92, 94.2)))
C_MID = polar(-25, *zip(CLUB, (103, 101, 99, 96, 94.5, 95.5, 99, 102, 104)))
C_BACK = polar(-25, *zip(CLUB, (111, 109.5, 108, 106, 105.5, 105, 107.5, 111, 113)))
C_RIM = [(-74, -124.6), (-57.5, -133.6), (-37.4, -140.6), (-18.7, -142.2), (0, -142.4),
         (18.7, -142.4), (33, -141.6), (41, -141), (54, -134)]

# Upper sideline decks run south past the bowl and turn in toward the boards.
W_FRONT = [(-85, 64.5), (-85, 38), (-85, 12), (-85, -14), (-85, -38), (-84.3, -52.3),
           (-81.5, -66.5), (-78, -77.6), (-71.5, -90)]
W_BACK = [(-116.8, 64.5), (-117, 38), (-117, 12), (-117, -14), (-117, -40), (-116.3, -62.9),
          (-111, -81.5), (-104.9, -95.7), (-98, -106)]
E_FRONT = [(73, -91.5), (78.8, -78.1), (82.2, -67), (84.3, -52.4), (85, -38), (85, -14), (85, 14),
           (85, 40), (85, 61)]
E_BACK = [(103, -106.5), (108.2, -98), (114.6, -83.4), (117.6, -63.3), (118, -40), (118, -14),
          (118, 14), (118, 43), (117, 73)]


def bowl(m):
    for s in (-1, 1):
        f, b = [(s*38.5, -45), (s*38.5, 30)], [(s*84.8, -48), (s*84.8, 32)]
        tier(m, f, b, 1.2, 21.2, 20, CHAIR, aisles=9, portals=(.2, .45, .7), bend=.36 if s > 0 else .2)
    tier(m, N_FRONT, N_BACK, 1.1, 22.8, 18, ALUMINUM, aisles=2, portals=(.3, .62), bend=.18)
    tier(m, S_FRONT, S_LIP, 1.1, 6.3, 6, ALUMINUM, aisles=2)
    curtain_wall(m, S_LIP, 5.5, 9.8, SHADE)
    tier(m, S_LIP, S_BACK, 9.8, 20.4, 11, ALUMINUM, aisles=2, portals=(.32,))
    ring = [(-38.5, -45), (-38.5, 30)] + N_FRONT[::-1][1:] + [(38.5, -45)] + S_FRONT[::-1][1:]
    curtain_wall(m, ring, -1, 1.35, PURPLE)


def sideline(m, front, back, west):
    """Suite levels, raised deck, exposed rakers and the outside bents."""
    top = 54.6 if west else 53.9
    tier(m, front, back, 32.1, top, 18, ALUMINUM, aisles=3, depth=1.5, portals=(.33,))
    # Glazed levels between the lower and upper decks.
    curtain_wall(m, front, 20, 30.4, curtain("50586a"))
    for z in (23.1, 26.6) if m.detail else (24.8,):
        inner = [along(a, b, -.028) for a, b in zip(front, back)]
        shelf(m, inner, front, z+.5, PALE)
        curtain_wall(m, inner, z-.45, z+.5, PALE)
    # Building under the deck, stepped to clear the sloping underside.
    for t0, t1, z0, z1 in ((0, .3, 20, 30.2), (.3, .72, -3, 36.5)):
        p = [along(a, b, t0) for a, b in zip(front, back)]
        q = [along(a, b, t1) for a, b in zip(front, back)]
        shelf(m, p, q, z1, SHADE)
        curtain_wall(m, q, -3, z1, "6d6964")
        for i in (0, -1):
            m.quad((*p[i], -3), (*q[i], -3), (*q[i], z1), (*p[i], z1), CONCRETE)
    # Tapered concrete rakers, one line per bent.
    bents = []
    for i, ((a, b), (p, q)) in enumerate(zip(zip(front, front[1:]), zip(back, back[1:]))):
        n = max(1, round(hypot(q[0]-p[0], q[1]-p[1])/(12.5 if m.detail else 25)))
        bents += [(along(a, b, j/n), along(p, q, j/n)) for j in range(n)]
    bents.append((front[-1], back[-1]))
    for a, p in bents:
        def at(t, d):
            return (*along(a, p, t), 32.1+(top-32.1)*t-1.5-d)
        half = .55
        w = m.wall(a, p)
        off = (w.sn*half, -w.cs*half)
        for s in (-1, 1):
            def side(v):
                return (v[0]+s*off[0], v[1]+s*off[1], v[2])
            m.quad(side(at(.55, 0)), side(at(1, 0)), side(at(1, 1)), side(at(.55, 4.4)), CONCRETE)
        lo, hi = at(.55, 4.4), at(1, 1)
        m.quad((lo[0]-off[0], lo[1]-off[1], lo[2]), (lo[0]+off[0], lo[1]+off[1], lo[2]),
               (hi[0]+off[0], hi[1]+off[1], hi[2]), (hi[0]-off[0], hi[1]-off[1], hi[2]), CONCRETE)
        c = along(a, p, .83)
        m.box(*c, -3, 1.5, 1.2, 47.5, CONCRETE, atan2(p[1]-a[1], p[0]-a[0]), bottom=False)


def ramps(m, front, back, first, last, t0=.7, t1=.93, levels=(5.2, 10.4, 15.6, 20.8, 26, 31.2)):
    """Stacked concourse slabs with solid parapets."""
    p = [along(a, b, t0) for a, b in zip(front, back)][first:last]
    q = [along(a, b, t1) for a, b in zip(front, back)][first:last]
    for z in levels if m.detail else levels[1::2]:
        shelf(m, p, q, z, PALE)
        shelf(m, p, q, z-.55, SHADE)
        curtain_wall(m, q, z-.55, z+1.1, PALE)
        for i in (0, -1):
            m.quad((*p[i], z-.55), (*q[i], z-.55), (*q[i], z+1.1), (*p[i], z+1.1), PALE)


def west_front(m):
    """Masonry entrance block: two deep portals, screens above and a glass slot."""
    x, back, top = -114.6, -107.5, 37.5
    for y0, y1 in ((-57, -45), (-13, -4), (4, 13), (45, 57)):
        m.prism([(x, y0), (back, y0), (back, y1), (x, y1)], -3, top, MASONRY, PALE)
    for s in (-1, 1):
        y = s*29
        m.box((x+back)/2, y, 34.6, back-x, 32, top-34.6, MASONRY, top=PALE)
        m.box(x+1.6, y, 24, 1, 32, 10.6, metal("6a6264"))
        if m.detail:
            for j in range(21):
                m.box(x+1, y-15+j*1.5, 24, .22, .28, 10.6, "857b7b")
            for z in (6, 11.5, 17):
                m.box(-109, y, z, 3, 32, 1.5, CONCRETE)
        for dy in (-6, 6):
            m.box(x+2.6, y+dy, -3, 1.7, 1.7, 27, PALE, bottom=False)
        # Warm concourse light seen between the piers.
        m.box(-108.2, y, 0, .3, 31, 3.6, window("c89a62"))
        m.light(x-1, y, 5, 15, "ffc98c")
    m.box(x+2, 0, 0, 3, 8, 35, curtain("5b7c8a"), top=PALE)
    if m.detail:
        for z in range(5, 35, 5):
            m.box(x+.45, 0, z, .3, 8, .35, STEEL)
        for y in (-48, -16, -10, 10, 16, 48):
            m.box(x-5, y, -1, 1.6, 1.6, 6, PALE, bottom=False)
            m.box(x-5, y, 5, 1.1, 1.1, 1.4, lit("ffe0a8"))


def occupied(i, j, k=7):
    return (i*5+j*11+i*j*3) % k == 0


def north_front(m):
    """Horseshoe wall: arcade under the rim, dormitory windows and dark openings."""
    outer = N_BACK[2:-2]
    curtain_wall(m, N_BACK, -3, 24.2, CONCRETE)
    out = push(outer, .9)
    for z0, z1 in ((20.9, 21.7), (12.1, 12.9)):
        curtain_wall(m, out, z0, z1, PALE)
        shelf(m, outer, out, z1, PALE)
        shelf(m, outer, out, z0, SHADE)
    count = 0
    for a, b in zip(outer, outer[1:]):
        w = m.wall(a, b)
        n = max(2, round(w.length/5.7))
        step = w.length/n
        for j in range(n):
            s = step*(j+.5)
            glow = occupied(count, 3, 4)
            w.arch(s, 13.7, step*.62, 6.3, window("7f5f86") if glow else glass("454550"), .12,
                   9 if m.detail else 4)
            for f, z in enumerate((6.3, 9.2)):
                paint = [window("8d7860") if occupied(count, f+e) else glass("50565d") for e in (0, 1)]
                if m.detail:
                    for e in (0, 1):
                        w.panel(s+(e-.5)*1.7, z, 1.15, 1.75, paint[e], .1)
                else:
                    w.panel(s, z, 2.85, 1.75, glass("6f7276"), .1)
                    for e in (0, 1):
                        if paint[e].kind == 67:
                            w.panel(s+(e-.5)*1.7, z, 1.15, 1.75, paint[e], .3)
            w.panel(s, 0, step*.66, 4.4, DARK, .1)
            if m.detail:
                w.box(step*j, 0, .8, .7, 20.9, PALE, .35)
            count += 1
    if m.detail:
        for a, b in zip(outer, outer[1:]):
            m.wire((*a, 25.1), (*b, 25.1), .05, "b7b9b8")


def north_board(m):
    """Wide screen of 2024 with a sound tower at each end."""
    y = 113
    m.box(0, y, 25.9, 46.5, 2.8, 11.4, "4a4352", top="67616e")
    m.wall((23, y-1.45), (-23, y-1.45)).panel(23, 26.4, 45.6, 10.5, display(PURPLE), .06)
    for s in (-1, 1):
        m.box(s*26.15, y, 25.9, 5.8, 2.8, 11.4, PURPLE)
        if m.detail:
            m.box(s*26.15, y-1.5, 27, 3.6, .3, 9.2, DARK)
    for x in (-24, -12, 0, 12, 24):
        m.box(x, y+.3, 20.5, .8, 1.6, 5.6, STEEL)
    for i, (x, v) in enumerate([(-74.5, 82), (-63, 95.5), (-54, 102.5), (-47.5, 106), (-41, 108.5)]):
        m.beam((x, v, 22), (x, v, 47), .13, "ece7da", 5)
        tint = GOLD if i % 2 else PURPLE
        m.quad((x, v, 44.6), (x+3, v-.7, 44.3), (x+3, v-.7, 46.2), (x, v, 46.6), tint)


def south_stand(m):
    tier(m, [LINK[0][0]]+C_FRONT+[LINK[1][0]], [LINK[0][1]]+C_MID+[LINK[1][1]], 32.4, 40.6, 8, "4d4766", aisles=2, depth=1.1, parapet=0)
    curtain_wall(m, [LINK[0][0]]+C_FRONT+[LINK[1][0]], 19.8, 31.3, curtain("4d5464"))
    inner = [along(a, b, -.09) for a, b in zip(C_FRONT, C_MID)]
    for z in (23.4, 27.3):
        shelf(m, inner, C_FRONT, z, PALE)
        curtain_wall(m, inner, z-1, z, PURPLE if z < 25 else PALE)
    curtain_wall(m, C_MID, 39, 45.8, curtain("626b78"))
    curtain_wall(m, [along(a, b, -.05) for a, b in zip(C_MID, C_BACK)], 44.6, 45.9, PALE)
    tier(m, C_MID, C_BACK, 45.9, 49.5, 4, "4d4766", aisles=2, parapet=0)
    shelf(m, C_BACK, C_RIM, 49.5, "c4c0b6")
    for i in (0, -1):
        m.quad((*C_FRONT[i], -3), (*C_RIM[i], -3), (*C_RIM[i], 49.5), (*C_FRONT[i], 32), PALE)
    # Terrace pavilions, set out along the curved rim.
    for x0, x1, y, h in ((-51, -39, -130.5, 54), (-37.5, -25, -133.2, 53.9), (-23, -13, -132.6, 52.6),
                         (-7, 8, -134.8, 53.9), (13.5, 20.5, -132.8, 52.6), (21.5, 29, -133.5, 53.8),
                         (33, 43, -135, 53.7)):
        m.box((x0+x1)/2, y, 49.5, x1-x0, 6, h-49.5, PALE, .32*(x0 < -38)*-1, top="d6d3cc")


def south_front(m):
    """Grouped windows below a corbelled attic of arches and round openings."""
    wall = C_RIM[1:-1]
    attic = push(wall, .5)
    base = push(wall, -1.3)
    curtain_wall(m, C_RIM[:2], -3, 50.5, PALE)
    curtain_wall(m, C_RIM[-2:], -3, 50.5, PALE)
    curtain_wall(m, base, -3, 36, CONCRETE)
    curtain_wall(m, attic, 36, 50.6, PALE)
    for (a, b), (p, q) in zip(zip(base, base[1:]), zip(attic, attic[1:])):
        m.quad((*a, 33.6), (*b, 33.6), (*q, 36), (*p, 36), SHADE)
    shelf(m, C_RIM[1:-1], attic, 50.6, PALE)
    for path in (base, attic):
        for i in (0, -1):
            m.quad((*path[i], -3 if path is base else 34), (*wall[i], -3 if path is base else 34),
                   (*wall[i], 50.5), (*path[i], 36 if path is base else 50.6), PALE)
    count = 0
    for (a, b), (p, q) in zip(zip(base, base[1:]), zip(attic, attic[1:])):
        low, high = m.wall(a, b), m.wall(p, q)
        n = max(1, round(low.length/8.9))
        for j in range(n):
            t = (j+.5)/n
            s, step = low.length*t, low.length/n
            e = high.length*t
            high.arch(e, 37.8, 5.2, 6.4, window("8a6c55") if count % 5 == 2 else glass("454b54"), .1,
                      10 if m.detail else 5)
            c = high.pt(e, 47, .12)
            for i in range(10 if m.detail else 6):
                k = 10 if m.detail else 6
                m.tri(c, high.pt(e+1.05*cos(2*pi*i/k), 47+1.05*sin(2*pi*i/k), .12),
                      high.pt(e+1.05*cos(2*pi*(i+1)/k), 47+1.05*sin(2*pi*(i+1)/k), .12), DARK)
            if m.detail:
                high.panel(e, 37.8, .22, 6.2, PALE, .16)
                high.panel(e, 41.2, 5.2, .22, PALE, .16)
                high.panel(e, 37.1, 6.2, .5, CONCRETE, .3)
            for f in range(5):
                z = 7.2+f*5.3
                if m.detail:
                    for c0 in range(3):
                        paint = window("8d7860") if occupied(count*3+c0, f) else glass("464d57")
                        low.panel(s+(c0-1)*1.95, z, 1.65, 3.9, paint, .1)
                    low.panel(s, z+2.35, 5.6, .24, PALE, .15)
                else:
                    low.panel(s, z, 5.55, 3.9, glass("565c64"), .1)
                    for c0 in range(3):
                        if occupied(count*3+c0, f):
                            low.panel(s+(c0-1)*1.95, z, 1.65, 3.9, window("8d7860"), .35)
            low.panel(s, 0, 5.4, 4.7, DARK, .1)
            # Pier with a flared bracket carrying the attic.
            low.box(s-step/2, -3, 1.25, 1, 37.4, PALE, .5)
            count += 1
    for x in (-40, 0, 40):
        m.light(x, -147, 5, 15, "ffcf98")


def corners(m):
    # South-west suite stack behind its board.
    m.prism([(-86.5, -112), (-73, -124.5), (-62, -127), (-61.5, -114), (-82, -102)], -3, 50.2, PALE, "cbc8c0")
    m.prism([(-84.5, -106), (-69.5, -116.5), (-66.3, -111.2), (-82, -102)], 50.2, 54, PALE, "cbc8c0")
    m.prism([(-80.5, -106.5), (-67.5, -115), (-64.8, -111.8), (-79, -103.6)], 50.2, 57, PALE, "cbc8c0")
    # South-east tower. The dark glazed end faces the plaza.
    t = radians(44)
    cx, cy = 67.7, -131.2
    m.box(cx, cy, -3, 25.4, 17.3, 59.6, PALE, t, top="d9d7d0", bottom=False)
    m.box(cx+5, cy+4.8, -3, 17, 20.5, 57, PALE, t, top="d0cdc5", bottom=False)
    lx, ly = 53.2, -145.2
    m.box(lx, ly, -3, 15, 17.3, 53, PALE, t, top="d0cdc5", bottom=False)
    m.box(lx-1, ly+4.2, 50, 9, 7, 3.7, PALE, t, top="d9d7d0")
    ring = rectangle(lx, ly, 15, 17.3, t)
    glazed = m.wall(ring[3], ring[0])
    glazed.panel(8.65, 5.2, 13.8, 42.3, glass("3f4650"), .14)
    glazed.panel(8.65, .2, 13.8, 4.2, window("c79f6c"), .14)
    if m.detail:
        for j in range(1, 11):
            glazed.panel(8.65, 5.2+j*3.85, 13.8, .2, "6d747c", .2)
        for j in range(1, 6):
            glazed.panel(1.75+j*2.3, 5.2, .14, 42.3, "6d747c", .2)
        m.box(cx+3, cy+3, 56.6, 6, 4, 1, STEEL, t)
    for x, y, z in ((65, -126, 66.1), (71, -122, 66.1), (58, -136, 63.5), (76, -131, 64.2)):
        m.beam((x, y, 54), (x, y, z), .11, STEEL, 5)
    m.prism([(57, -136), (47, -137), (50, -120), (63, -112.5), (75, -117)], -3, 50, PALE, "cbc8c0")
    # Lower service block between the tower and the east deck.
    m.prism([(90, -101), (81, -120), (91, -124.5), (99.5, -107.5)], -3, 33.6, CONCRETE, "aaa79f")
    m.prism([(66, -109), (75, -117), (81, -120), (89, -101), (79, -99)], -3, 45.5, PALE, "c4c0b6")
    # Corner boards, turned toward midfield. Heights come from the survey.
    for x, y, a, b in ((-73, -105, (-82.2, -99.5), (-63.8, -110.5)), (73.5, -103.2, (64.7, -109.8), (82.3, -96.6))):
        w = m.wall(b, a)
        ang = w.angle
        m.box(x, y, 45.2, w.length, 2, 14.7, "4c4752", ang, top="6a6570")
        # Local positive depth is outward, away from the field on neither side: pick the inner face.
        side = 1 if (w.pt(0, 0, 1)[0]-w.pt(0, 0)[0])*-x+(w.pt(0, 0, 1)[1]-w.pt(0, 0)[1])*-y > 0 else -1
        q = [w.pt(.6, 45.9, side*1.16), w.pt(w.length-.6, 45.9, side*1.16),
             w.pt(w.length-.6, 59.3, side*1.16), w.pt(.6, 59.3, side*1.16)]
        m.quad(*q, display("6b4a9c"))
        for s in (4, w.length-4):
            m.box(*w.xy(s, -side*.4), 38, 1.2, 1.2, 7.4, STEEL, ang)


def build(m):
    m.cap([(-60, -72), (60, -72), (60, 74), (-60, 74)], .16, "8e8b86")
    football(m, .5)
    bowl(m)
    for front, back, west in ((W_FRONT, W_BACK, True), (E_FRONT, E_BACK, False)):
        sideline(m, front, back, west)
    ramps(m, W_FRONT, W_BACK, 5, 9)
    ramps(m, E_FRONT, E_BACK, 0, 9)
    west_front(m)
    # Switchback stair at the north end of the east deck.
    for z in range(4, 34, 5) if m.detail else (9, 19, 29):
        m.box(110.5, 76.5, z, 9.5, 6.5, 1.5, PALE)
    m.box(110.5, 76.5, -3, 2.2, 5, 36.8, CONCRETE, bottom=False)
    north_front(m)
    north_board(m)
    south_stand(m)
    south_front(m)
    corners(m)
    for x, ys, a in ((-115.6, (-43, -9, 12, 46), pi/2), (118.9, (-44, -8.5, 4, 39), -pi/2)):
        for y in ys:
            floodlights(m, x, y, 47, 5.6, 16.1, a, rows=5)
    for s in (-1, 1):
        for y in (-34, 0, 34):
            m.light(s*20, y, 9, 34, "fff1d2")
