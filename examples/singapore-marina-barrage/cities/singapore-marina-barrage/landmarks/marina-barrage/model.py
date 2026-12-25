"""Marina Barrage. +X follows the dam to Marina East, +Y the reservoir wall."""
from math import cos, sin, pi, radians, hypot
from shapely.geometry import Polygon
from art import clear_glass, glass, metal, pavement, pavers, warm

TOP = 14.5      # roof edge above the flat map
DECK = 2.4      # promenade and dam deck above water
UNDER = TOP - 1.2
HUB = (-71, 12)
COURT = (-58, 45)


def rim(deg, k=1.0):
    a = radians(deg)
    return HUB[0]+69*k*cos(a), HUB[1]+68*k*sin(a)


def court(deg, k=1.0):
    a = radians(deg)
    return COURT[0]+27*k*cos(a), COURT[1]+46*k*sin(a)


ROOF = ([(-3, -19), (-3, 112), (-34, 105), court(75, 1.19)] + [court(a) for a in range(75, -151, -9)] +
        [(-102, 15), (-140, 15)] + [rim(a) for a in range(-180, -26, 7)])
ARM_IN = [court(210), court(195), court(180), court(165), (-79, 78), (-76, 100), (-75, 125), (-75, 150)]
ARM_OUT = [(-102, 15), (-107, 30), (-111, 46), (-114, 60), (-117, 78), (-119, 100), (-120, 125), (-119, 150)]
SITE = ([(-1, -20), (-1, 113), (-34, 107), (-74, 151), (-120, 151), (-120, 100), (-112, 46),
         (-104, 16), (-141, 16)] + [rim(a, 1.01) for a in range(-180, -29, 15)])
GROUND = [(round(x, 2), round(y, 2)) for x, y in
          Polygon(SITE).buffer(5, join_style=2).simplify(.4).exterior.coords[:-1]]

PLACE = dict(name="Marina Barrage", at=[103.87141, 1.28054], angle=38,
             group="attraction", view=[-38, 22, 6, 17.75, 58, -48], detail=130,
             replace=[SITE], lot=dict(ground=GROUND, surface="plaza"))

STONE = "c9c6bc"
PALE = "dddbd2"
SHADE = "8f918d"
GRASS = "6f9347"   # plain paint, so the roof stays dark at night
STEEL = metal("8c969b")
SAIL = "f3f1ea"
TEAL = glass("3d8583")
DARK = glass("2c4148")


def facing(m, a, b, c, d, paint):
    """A thin sheet, visible from above and below."""
    m.quad(a, b, c, d, paint)
    m.quad(d, c, b, a, paint)


def band(m, pts, z, top, paint):
    """A wall along a polyline. Its outside is on the right."""
    for a, b in zip(pts, pts[1:]):
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), paint)


def rooms(m, pts, z, top, paint, seed):
    """Glazing with a few occupied rooms. Both detail levels share them."""
    for i, (a, b) in enumerate(zip(pts, pts[1:])):
        lit_room = (i*7+seed) % 11 in (0, 4)
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), paint)
        if lit_room:
            dx, dy = b[0]-a[0], b[1]-a[1]
            n = hypot(dx, dy)
            ox, oy = dy/n*.12, -dx/n*.12
            p = (a[0]+dx*.2+ox, a[1]+dy*.2+oy)
            q = (a[0]+dx*.72+ox, a[1]+dy*.72+oy)
            lo, hi = z+(top-z)*.15, z+(top-z)*.68
            m.quad((*p, lo), (*q, lo), (*q, hi), (*p, hi), warm("a59f83"))


def roof(m):
    m.prism(ROOF, UNDER, TOP, STONE, cap=PALE, bottom=True)
    # The turf stops at a concrete walk along each edge.
    # It runs on into the top of the west lawn.
    plan = Polygon(ROOF)
    lawn = plan.union(Polygon(ARM_IN[:3]+ARM_OUT[:3][::-1]).buffer(.01)).buffer(-3.1, join_style=2)
    lawn = lawn.intersection(plan)
    solar = Polygon([(-150, 20), (-111, 20), (-109, 4), (-104, -9), (-98, -19), (-118, -52), (-150, -40)])
    lawn = lawn.difference(solar.buffer(1.3)).simplify(.12 if m.detail else .7)
    parts = getattr(lawn, "geoms", [lawn])
    for p in parts:
        if p.area > 40:
            ring = list(p.exterior.coords[:-1])
            m.cap(ring if p.exterior.is_ccw else ring[::-1], TOP+.12, GRASS)
    # Solar park, curved screen wall and stair deck at the southwest end.
    screen = [(-109, 14), (-107, 2), (-102, -9), (-95.5, -18)]
    for a, b in zip(screen, screen[1:]):
        m.beam((*a, TOP+1), (*b, TOP+1), 1.05, STONE, 4)
    for i in range(10):
        a = -177+i*4
        p, q = rim(a, .94), rim(a, .61)
        s, t = rim(a+2.9, .94), rim(a+2.9, .61)
        facing(m, (*p, TOP+.7), (*s, TOP+1.7), (*t, TOP+1.7), (*q, TOP+.7), glass("263e61"))
    m.box(-99, 5, TOP, 8, 12, .5, "a9a394", .25)
    m.box(-101.5, 8, TOP+.5, 4, 4, 3.1, clear_glass("91b9b8"), .25, top=STEEL)
    m.column(-92, -28, TOP, 2.9, 5.2, STONE, 12, upper=2, cap="55595a")
    # Rails follow the roof edge.
    if m.detail:
        edge = [rim(a, .985) for a in range(-180, -26, 7)] + [(-4, -17), (-4, 111)]
        inner = [court(a, 1.02) for a in range(75, -151, -9)]
        for line in (edge, inner):
            m.rail([(*p, TOP+1.05) for p in line], .07, STEEL, 3)
            for p in line[::2]:
                m.box(*p, TOP, .1, .1, 1.05, STEEL, bottom=False)


def arm(m):
    """The west lawn walks down from the roof to the garden."""
    n = len(ARM_IN)
    zs = [TOP+.12, TOP-.9, TOP-2.4, TOP-4.2, 7.9, 5, 2.2, .35]
    for i in range(n-1):
        a, b, c, d = ARM_IN[i], ARM_IN[i+1], ARM_OUT[i+1], ARM_OUT[i]
        z, w = zs[i], zs[i+1]
        def at(p, q, t):
            return p[0]+(q[0]-p[0])*t, p[1]+(q[1]-p[1])*t
        for lo, hi, paint in ((0, .09, PALE), (.09, .96, GRASS), (.96, 1, PALE)):
            m.quad((*at(a, d, lo), z), (*at(b, c, lo), w), (*at(b, c, hi), w), (*at(a, d, hi), z), paint)
        m.quad((*b, 0), (*a, 0), (*a, z), (*b, w), SHADE)
        m.quad((*a, 0), (*b, 0), (*b, w), (*a, z), SHADE)
        m.quad((*c, 0), (*d, 0), (*d, z), (*c, w), STONE)
        m.quad((*d, 0), (*c, 0), (*c, w), (*d, z), STONE)
        m.beam((*c, w+.4), (*d, z+.4), .45, PALE, 4)
    if m.detail:
        # Dark service bays between the fins under the high end of the lawn.
        for i in range(3):
            a, b = ARM_IN[i], ARM_IN[i+1]
            for j in range(4):
                t = (j+.5)/4
                x, y = a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t
                m.box(x+.25, y, .1, .7, .8, zs[i+1]-1.6, STONE)


def ramp(m):
    """The inner helix leaves the north roof and lands inside the court."""
    stops = list(range(75, 240, 8 if m.detail else 16))
    def section(deg):
        t = (deg-75)/(stops[-1]-75)
        u = min(1, t/.36)
        k = 1.185-.235*u*u*(3-2*u)-.17*max(0, t-.36)/.64
        z = TOP-(TOP-.4)*t**1.12
        return [court(deg, k+d) for d in (0, -.045, -.135, -.185)], z
    for a, b in zip(stops, stops[1:]):
        (p, z), (q, w) = section(a), section(b)
        for i, paint in enumerate((PALE, GRASS, PALE)):
            m.quad((*p[i], z), (*q[i], w), (*q[i+1], w), (*p[i+1], z), paint)
        lo, hi = max(.05, z-1), max(.05, w-1)
        m.quad((*q[0], hi), (*q[0], w), (*p[0], z), (*p[0], lo), STONE)
        m.quad((*p[3], lo), (*p[3], z), (*q[3], w), (*q[3], hi), STONE)
        m.quad((*p[3], lo), (*q[3], hi), (*q[0], hi), (*p[0], lo), SHADE)
    for deg in range(83, 180, 24):
        p, z = section(deg)
        x, y = (p[1][0]+p[2][0])/2, (p[1][1]+p[2][1])/2
        m.column(x, y, 0, .55, z-.9, PALE, 8, cap=False)
    if m.detail:
        for side in (0, 3):
            m.rail([(*section(s)[0][side], section(s)[1]+1) for s in stops], .07, STEEL, 3)
        for deg in stops[1::2]:
            p, z = section(deg)
            m.light((p[1][0]+p[2][0])/2, (p[1][1]+p[2][1])/2, z+.25, 1.8, "ffd9a0", True)


def halls(m):
    # Pump house behind the reservoir wall.
    m.box(-14, 46, 0, 19, 124, UNDER, SHADE, top=False, bottom=False)
    face = [(-23.62, 106-i*7.7) for i in range(16)]
    rooms(m, face, 2.2, 6.2, DARK, 3)
    rooms(m, face, 7.1, 12.1, glass("526a66"), 8)
    if m.detail:
        for z in (7.9, 8.8, 9.7, 10.6, 11.5):
            m.box(-23.9, 48, z, .35, 115, .16, "a6a295")
    # Curved visitor centre, two glazed floors below the overhanging roof.
    step = 7 if m.detail else 14
    low = [rim(a, .92) for a in range(-172, -24, step)]
    high = [rim(a, .955) for a in range(-172, -24, step)]
    rooms(m, low, .1, 6, DARK, 5)
    rooms(m, high, 6.9, UNDER, TEAL, 0)
    ring = [rim(a, .975) for a in range(-172, -24, step)]
    band(m, ring, 5.8, 6.9, STONE)
    for (a, b), (c, d) in zip(zip(ring, ring[1:]), zip(low, low[1:])):
        m.quad((*a, 5.8), (*c, 5.8), (*d, 5.8), (*b, 5.8), SHADE)
        m.quad((*a, 6.9), (*b, 6.9), (*d, 6.9), (*c, 6.9), PALE)
    # The southwest end and the court side.
    m.quad((-136, 13, 0), (-103, 13, 0), (-103, 13, UNDER), (-136, 13, UNDER), STONE)
    m.quad((-103, 13, 0), (-136, 13, 0), (-136, 13, UNDER), (-103, 13, UNDER), STONE)
    back = [court(a, 1.2) for a in range(-10, -148, -9 if m.detail else -18)]
    rooms(m, back, .1, 5.6, DARK, 2)
    band(m, back, 5.6, 6.8, STONE)
    rooms(m, back, 6.8, UNDER, glass("4b6765"), 6)
    for a in range(65, -150, -15):
        m.column(*court(a, 1.07), 0, .6, UNDER, PALE, 8 if m.detail else 6, cap=False)
    for x, y in ((-29, 100), (-38, 99)):
        m.column(x, y, 0, .6, UNDER, PALE, 8 if m.detail else 6, cap=False)
    # North face with a blank sign panel. No lettering.
    m.box(-13.5, 108.4, 6.4, 17, .5, 5.8, TEAL)
    m.box(-13.5, 108.9, 2.3, 17, .5, 3.7, "33393b")
    if m.detail:
        for i in range(0, len(high)-1):
            for t in (0, .5):
                a, b = high[i], high[i+1]
                x, y = a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t
                m.box(x, y, 6.9, .22, .22, UNDER-6.9, "b8cbc8", top=False, bottom=False)
        for z in (8.6, 11.6):
            m.rail([(*rim(a, .957), z) for a in range(-172, -24, 7)], .09, "b8cbc8", 3)
        for a in range(-160, -30, 14):
            m.column(*rim(a, .965), 0, .42, 5.8, PALE, 6, cap=False)


def wall(m):
    """The grey reservoir wall leans over the pump bays."""
    s, n = -17, 111.5
    m.quad((-3.4, s, 6.6), (-3.4, n, 6.6), (-1, n, TOP+.5), (-1, s, TOP+.5), metal("9da3a5"))
    m.quad((-3.4, s, 6.6), (-1, s, TOP+.5), (-4.4, s, TOP+.5), (-4.6, s, 6.6), STEEL)
    m.quad((-3.4, n, 6.6), (-4.6, n, 6.6), (-4.4, n, TOP+.5), (-1, n, TOP+.5), STEEL)
    m.quad((-1, s, TOP+.5), (-1, n, TOP+.5), (-4.4, n, TOP+.5), (-4.4, s, TOP+.5), PALE)
    m.quad((-4.4, n, TOP), (-4.4, s, TOP), (-4.4, s, TOP+.5), (-4.4, n, TOP+.5), PALE)
    m.quad((-3.4, n, 6.6), (-3.4, s, 6.6), (-4.6, s, 6.6), (-4.6, n, 6.6), SHADE)
    bays = [(-4.42, s+i*(n-s)/16) for i in range(17)]
    rooms(m, bays, DECK, 6.6, DARK, 1)
    for i in range(9):
        y = s+.6+i*(n-s-1.2)/8
        m.prism([(-4.5, y-.8), (-2.6, y-.8), (-2.6, y+.8), (-4.5, y+.8)], DECK, 6.6, STEEL,
                cap=False, roof=[(-4.5, y-.1), (-2.9, y-.1), (-2.9, y+1.5), (-4.5, y+1.5)])
    # One large teal window close to the dam.
    def at(y, z, out=.1):
        return -3.4+(z-6.6)*2.4/(TOP-6.1)+out, y, z
    m.quad(at(-7, 8), at(5, 8), at(5, 12.2), at(-7, 12.2), TEAL)
    m.quad(at(-3, 8.3, .16), at(1, 8.3, .16), at(1, 10.6, .16), at(-3, 10.6, .16), warm("9aa58f"))
    if m.detail:
        for z in (8.4, 10.2, 12, 13.8):
            for lo, hi in ((s, -7.2), (5.2, n)) if z < 12.2 else ((s, n),):
                m.beam(at(lo, z, .02), at(hi, z, .02), .05, "7c8385", 3)
        for i in range(1, 32):
            y = s+i*(n-s)/32
            if not -8 < y < 6:
                m.beam(at(y, 6.7, .02), at(y, TOP+.3, .02), .045, "7c8385", 3)
    # Promenade over the pump outlets, then around the seaward glazing.
    m.box(1, 47, DECK-.9, 9.5, 131, .9, STONE, top=pavers("bcb6a8"))
    for i in range(12):
        m.box(3.5, -14+i*11, 0, 2.5, 1.3, DECK-.9, SHADE, top=False, bottom=False)
    path = [(rim(a, 1.09), rim(a, .925)) for a in range(-100, -23, 11)]
    for (a, b), (c, d) in zip(path, path[1:]):
        m.quad((*a, DECK), (*c, DECK), (*d, DECK), (*b, DECK), pavers("bcb6a8"))
        m.quad((*a, DECK-.9), (*c, DECK-.9), (*c, DECK), (*a, DECK), STONE)
    a, b = path[0]
    m.quad((*b, 0), (*a, 0), (*a, DECK), (*b, DECK), STONE)
    if m.detail:
        m.rail([(5.5, -18, DECK+1), (5.5, 112, DECK+1)], .07, STEEL, 3)
        m.rail([(*p[0], DECK+1) for p in path], .07, STEEL, 3)


def sail(m):
    """Tensile shelter on the roof, a crescent between two round piers."""
    cx, cy, n = -25, -10, 10 if m.detail else 6
    z = TOP
    def at(i, v):
        t = -1+2*i/n
        a = radians(65+t*98)
        r = 16-v*(13.5*(1-t*t)**.8)
        lift = 5.2+2.2*(1-t*t)*(1-v)+1.1*abs(t)**3-1.5*sin(pi*v)*(1-t*t)
        return cx+r*cos(a), cy+r*sin(a), z+lift
    for i in range(n):
        for v, w in ((0, .5), (.5, 1)):
            facing(m, at(i, v), at(i+1, v), at(i+1, w), at(i, w), SAIL)
    for i in (0, n):
        x, y, h = at(i, 0)
        m.column(x, y, z, 1.5, h-z+.3, PALE, 10 if m.detail else 6)
    m.column(cx+7, cy+9, z, 3.1, 4.3, PALE, 12 if m.detail else 8)
    m.light(cx+4, cy+5, z+3.2, 9, "ffe0b0")
    for i in (.25, .5, .75):
        x, y, h = at(n*i, 0)
        a = radians(65+(-1+2*i)*98)
        tip = (x+3*cos(a), y+3*sin(a), z+10.2)
        m.beam((x-.6*cos(a), y-.6*sin(a), z), tip, .2, PALE, 5, .12)
        if m.detail:
            m.wire(tip, (x, y, h), .035, "e3e5e2")
            m.wire(tip, at(n*i, 1), .035, "e3e5e2")


def yard(m):
    m.cap([court(a, .99) for a in range(0, 360, 12 if m.detail else 24)], .12, pavers("b5b0a4"))
    pool = [(-52+11*cos(radians(a)), 42+21*sin(radians(a))) for a in range(0, 360, 12 if m.detail else 24)]
    m.prism(pool, .12, .55, STONE, cap=glass("2f3d49"))
    m.column(-60, 26, .12, 5.6, .6, "77746e", 20 if m.detail else 10)
    if m.detail:
        m.edge(pool, 1.2, .06, STEEL, 3)
        for i in range(4):
            for j in range(3):
                m.light(-56+i*2.8, 32+j*9, .7, 1.4, "cfd8ff", True)
        for y in (18, 35, 52, 69):
            m.light(-29.5, y, 5, 6, "ffbf75", True)
    for x, y, h in ((-73, 33, 5), (-74, 42, 5.4), (-73, 51, 5), (-76, 60, 4.6), (-71, 68, 4.8)):
        m.tree(x+7, y, 0, h, "oak")


def dam(m):
    """Nine gates, each about 30 m wide, between concrete piers."""
    end = 345
    m.box((5.5+end)/2, -1.5, DECK-.7, end-5.5, 9, .9, STONE, top=pavement("b9b3a6"))
    for x in [8+30*i+6*(i-1) for i in range(1, 9)]:
        x += 3
        m.prism([(x-3, -8), (x+3, -8), (x+3, 11), (x-3, 11)],
                0, DECK+1, PALE, roof=[(x-3, -7.4), (x+3, -7.4), (x+3, 10.2), (x-3, 10.2)])
        for dx in (-2.4, 2.4):
            for dy in (5.4, 9.4):
                if m.detail:
                    m.box(x+dx, dy, DECK+1, .16, .16, 2.9, STEEL, bottom=False)
        # A pair of small white peaks shades each gate control stand.
        for s in (-1, 1):
            base = [(x+s*1.9+1.9*u, 7.4+3*v) for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
            tip = (x+s*1.9, 7.4, DECK+5)
            for i in range(4):
                a, b = base[i], base[(i+1) % 4]
                m.tri((*a, DECK+3.9), (*b, DECK+3.9), tip, "e9e7e0")
                if m.detail:
                    m.tri((*b, DECK+3.9), (*a, DECK+3.9), tip, "e9e7e0")
        m.light(x, -4.5, DECK+3.2, 5, "ffcf94", True)
    for i in range(9):
        x = 8+36*i+15
        m.box(x, 6, 0, 29.6, .9, 1.7, metal("56636a"))
        if m.detail:
            for j in range(6):
                m.box(x-12.5+j*5, 6.55, .1, .3, .35, 1.5, STEEL)
    m.box(336, -1, 0, 18, 18, DECK+.25, STONE, top=pavers("bcb6a8"))
    for y in (-5.9, 2.9):
        m.box(end/2+2, y, DECK+.2, end-8, .22, .45, PALE)
        if m.detail:
            m.rail([(6, y, DECK+1.3), (end, y, DECK+1.3)], .06, STEEL, 3)


def build(m):
    halls(m)
    roof(m)
    arm(m)
    ramp(m)
    wall(m)
    sail(m)
    yard(m)
    dam(m)
