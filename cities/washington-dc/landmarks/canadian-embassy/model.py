"""Canada’s embassy: a marble U, its raised court and the Rotunda of the Provinces."""
from math import atan2, cos, hypot, pi, sin
from art import (along, ashlar, circle, curtain, edges, glass, leaf, metal, pavers,
                 rectangle, silvered, standing_seam, water, window)
from architecture import steps

PLACE = dict(
    name='Embassy of Canada',
    at=[-77.01838375, 38.89300537],
    angle=0,
    group='civic',
    order=75,
    detail=62,
    replace=[[0.66, 4.98, 4, 4]],
    view=[2, -6, 12, 18.15, 56, -30],
)

marble = "e6e2d8"
smooth = "eeeae0"
soffit = "bdb8ac"
paving = pavers("d3cdbf")
gravel = "aba69b"
dark = glass("3f5663")
room = window("52656d")
offices = curtain("4b6572")
seam = standing_seam("aaa798")
plant = leaf("5f8350")

BASE, COURT = -4.2, 1.5
SPANDREL, RIBBON, TRAY, DECK, RIM = 11, 13.6, 17.2, 23.1, 24.12
ROOF, HIP, TOP = 27.9, 32.2, 33.1
# Placement rules based on the survey: the west block takes 30% of the frontage,
# penthouses stop at the canopy line, and the upper court edge falls midway
# between the west block and the surveyed court wall at x = -4.
BLOCK = -28.7+.3*57.6
CANOPY = 13.85
EDGE = (BLOCK-4)/2


def south(x, inset=0):
    """Surveyed Pennsylvania Avenue frontage. Inset runs north."""
    return x, -24.19-.3553*(x+25.77)+inset


def north(x, inset=0):
    """Surveyed court side of the avenue wing. Inset runs south."""
    return x, -9.46-.3582*(x+3.56)-inset


OUTER = [(-28.7,-19.3),(-25.6,-20.6),south(-25.77),south(28.87),(28.9,43.44),
         (-26.5,43.6),(-26.45,39.8),(-28.7,39.8)]
COURTYARD = [north(EDGE),north(23.18),(23.18,22.19),(EDGE,22.19)]
# Centred in the avenue wing, with its round end 3.2 m inside the east wall.
AXIS = 28.9-3.2-9.2
ROTUNDA = AXIS, (south(AXIS)[1]+north(AXIS)[1])/2


def shrink(ring, d):
    """Parallel inset of a counterclockwise ring. Negative values expand it."""
    out = []
    for i, p in enumerate(ring):
        a, b = ring[i-1], ring[(i+1) % len(ring)]
        u, v = (p[0]-a[0], p[1]-a[1]), (b[0]-p[0], b[1]-p[1])
        k, l = hypot(*u), hypot(*v)
        n, q = (-u[1]/k, u[0]/k), (-v[1]/l, v[0]/l)
        t = d/(1+n[0]*q[0]+n[1]*q[1])
        out.append((p[0]+t*(n[0]+q[0]), p[1]+t*(n[1]+q[1])))
    return out


def under(m, ring, z, tint, holes=()):
    """Downward facing ceiling."""
    start = len(m.faces)
    m.cap(ring, z, tint, holes)
    m.faces[start:] = [(a, c, b, t) for a, b, c, t in m.faces[start:]]


def rounded(x, r, n):
    """Avenue wing with straight flanks and a half-round end over the rotunda."""
    u, v = ROTUNDA
    a = atan2(-.3553, 1)
    arc = [(u+r*cos(a+pi*(j/n-.5)), v+r*sin(a+pi*(j/n-.5))) for j in range(n+1)]
    def flank(p):
        return x, p[1]-.3553*(x-p[0])
    return [flank(arc[0])]+arc+[flank(arc[-1])]


def tray(m):
    """The upper storey runs around the whole court, bridging its east side."""
    m.sides(OUTER, TRAY, OUTER, RIM, marble)
    m.sides(COURTYARD[::-1], TRAY, COURTYARD[::-1], RIM, marble)
    lip, well = shrink(OUTER, .5), shrink(COURTYARD, -.5)
    m.cap(OUTER, RIM, smooth, [lip])
    m.cap(well, RIM, smooth, [COURTYARD])
    m.sides(lip[::-1], DECK, lip[::-1], RIM, smooth)
    m.sides(well, DECK, well, RIM, smooth)
    m.cap(lip, DECK, paving, [well])
    under(m, OUTER, TRAY, soffit, [COURTYARD])

    front, side = m.wall(OUTER[2], OUTER[3]), m.wall(OUTER[3], OUTER[4])
    # Narrow openings, with occupied rooms spanning two or three of them.
    for j in range(46):
        front.panel(6.7+j, 19.55, .56, 1.95, room if (j//3) in (2, 6, 7, 12) else dark, .07)
    for s in (2.4, 3.4, 4.4, 5.4, 14.4, 15.4, 17.2):
        side.panel(s, 19.55, .56, 1.95, dark, .07)
    side.panel(9.8, 19.35, 6.1, 2.35, dark, .07)
    if m.detail:
        for j in range(76):
            front.panel(4.7+j*.58, 23.2, .25, .5, "a19d92", .07)
        for j in range(96):
            side.panel(20+j*.58, 23.2, .25, .5, "a19d92", .07)
        for w in (front, side):
            w.panel(w.length/2, 22.35, w.length, .1, "aaa69b", .06)
    inner = m.walls(COURTYARD[::-1])
    inner[2].row(22, 19.55, 1.95, .6, dark, 1.6, .07)
    inner[0].row(20, 19.55, 1.95, .6, dark, 2, .07)


def bands(m, w, levels, start=1.2, stop=1.2):
    """Ribbon windows between continuous marble spandrels."""
    span = w.length-start-stop
    for z, h in levels:
        w.panel(start+span/2, z, span, h, offices, .07)
        if m.detail:
            n = round(span/2.4)
            for j in range(1, n):
                w.panel(start+span*j/n, z, .15, h, "77817f", .12)


def wings(m):
    # The avenue front is solid at its west end and opens toward the rotunda.
    low = [(-28.7,-19.3),(-25.6,-20.6),south(-25.77),south(-9),(-9,22.19),(-28.7,22.19)]
    m.prism(low, BASE, RIBBON, marble)
    high = [*low[:3],south(-17),south(-17,3.4),south(-9.6,3.4),(-9.6,22.19),low[-1]]
    m.prism(high, RIBBON, TRAY, marble, cap=False)
    w = m.wall(low[2], low[3])
    w.panel(3.4, 7.7, 2.5, 2.9, dark, .08)
    w.panel(13.9, 8.6, 3.5, 2.3, dark, .08)
    w.panel(12.7, -2.4, 7, 4.4, glass("31464c"), .08)
    if m.detail:
        w.box(12.7, 2, 7.4, .5, .28, smooth, .2)
        for j in range(5):
            w.panel(9.4+j*1.65, -2.4, .13, 4.4, "8b928e", .13)
        w.panel(12.7, .5, 7, .13, "8b928e", .14)

    body = [(-28.7,22.19),(25.4,22.19),(25.4,43.1),(-26.4,43.2),(-26.4,39.8),(-28.7,39.8)]
    m.prism(body, BASE, TRAY, marble, cap=False)
    f = m.walls(body)
    levels = [(5,2.3),(9.2,2.3),(13.7,2.9)]
    bands(m, f[1], levels)
    bands(m, f[2], levels, 1.6, 7)
    bands(m, m.wall((-4,22.19),(25.4,22.19)), levels, .8)

    # The glazed ribbon and its deep balustrade sweep around the rotunda.
    n = 14 if m.detail else 8
    ring = rounded(-17, 7.7, n)
    m.prism(ring, RIBBON, TRAY, offices, cap=False)
    if m.detail:
        for w in m.walls(ring)[:-1]:
            k = max(1, round(w.length/2.1))
            for j in range(k):
                w.panel(w.length*j/k+.07, RIBBON, .14, TRAY-RIBBON, "718080", .07)
    rail = rounded(-9.2, 9.2, n)
    m.prism(rail, SPANDREL, RIBBON, marble, smooth)
    under(m, rail, SPANDREL, soffit)
    if m.detail:
        for w in m.walls(rail)[:-1]:
            w.panel(w.length/2, SPANDREL+.55, w.length, .12, "a9a498", .05)
    # A single slab pier holds the overhanging southeast corner.
    pier = [south(26.1,.12),south(28.75,.12),(28.75,-37.9),(26.1,-37.9)]
    m.prism(pier, BASE, TRAY, marble, cap=False)


def terraces(m):
    """Planted office balconies step back from the court."""
    step = (EDGE+4)/3
    lines = [(-4,1.5,5.4),(-4+step,6.4,9.6),(-4+2*step,10.6,13.8),(EDGE,14.8,TRAY)]
    for j, (x, z, top) in enumerate(lines):
        end = north(x)[1]
        length, mid = 22.1-end, (22.1+end)/2
        back = -9.2
        front = m.wall((x-.9,end+.4),(x-.9,22.1))
        body = [(back,end+.4),(x-.9,end+.4),(x-.9,22.1),(back,22.1)]
        m.prism(body, z, top, offices, cap=False)
        if m.detail:
            for k in range(1, 12):
                front.panel(front.length*k/12, z, .17, top-z, "8b928d", .06)
        if j < 3:
            m.box((x+back)/2, mid, top, x-back, length, 1, marble, top=smooth)
            m.box(x-.35, mid, top+1, .66, length-1, .32, plant, bottom=False)
            if m.detail:
                w = m.wall((x,end),(x,22.1))
                for k in range(16):
                    w.panel(length*(k+.5)/16, top+.32+.17*(k*7 % 3), length/16*.93,
                            .68-.17*(k*7 % 3), plant, .07)


def court(m):
    foot = 13.2
    plan = [south(-9,foot),south(24.4,foot),(24.4,22.19),(-9,22.19)]
    m.prism(plan, BASE, COURT, marble, paving)
    w = m.wall(south(-9,foot), south(8.8,foot))
    steps(w, w.length/2, COURT, w.length, 8.6, 3.6, "cbc5b7", count=16, base=BASE)
    for j in range(3):
        m.box(24.8+j*.8, 2, BASE, .8, 39, COURT-.37*(j+1)-BASE, "c8c2b4", bottom=False)
    # Shallow pool with a curving shore. The bronze sculpture is not reproduced.
    shore = [(-2.6,-6),(3,-6),(3.5,-2),(4.5,2),(6,6),(7.4,10),(8.2,14),(8.4,18),(-2.6,18)]
    m.prism(shrink(shore,-.3), COURT, COURT+.13, smooth)
    m.cap(shore, COURT+.2, water("6f9690"))

    # Six tall columns carry a long beam and one side of the glass canopy.
    for j in range(6):
        y = -11.6+j*5.84
        m.column(14.7, y, COURT, .78, 15.2, "b2aea3", 12 if m.detail else 6, .7, cap=False)
        if m.detail:
            m.box(14.7, y, 16.45, 1.8, 1.8, .3, smooth)
    m.box(14.7, 3, 16.7, 1.7, 31.2, 1.25, marble, top=smooth)
    n = 6 if m.detail else 3
    arch = [(15.5+7.6*j/n, 18+1.15*sin(pi*j/n)) for j in range(n+1)]
    a, b = -14.6, 20.6
    for (x, z), (u, v) in zip(arch, arch[1:]):
        m.quad((x,a,z),(u,a,v),(u,b,v),(x,b,z), silvered("9fada9"))
    if m.detail:
        frame = metal("dde1dc")
        for j in range(13):
            y = a+(b-a)*j/12
            for (x, z), (u, v) in zip(arch, arch[1:]):
                m.quad((x,y-.09,z+.06),(u,y-.09,v+.06),(u,y+.09,v+.06),(x,y+.09,z+.06),frame)
        for x, z in arch[1:-1]:
            m.box(x, (a+b)/2, z+.08, .13, b-a, .05, frame, bottom=False)


def rotunda(m):
    x, y = ROTUNDA
    n = 32 if m.detail else 16
    m.column(x, y, BASE, 9.1, COURT+.06-BASE, ashlar("c4b89f"), n, 8.7, paving)
    for u, v in circle(x, y, 6.9, 12, pi/12):
        m.column(u, v, COURT+.06, .68, 8.5, "cbc6b9", 12 if m.detail else 6, .62, cap=False)
    outer, inner = circle(x, y, 7.9, n), circle(x, y, 5.9, n)
    m.sides(outer, 10, outer, SPANDREL, smooth)
    m.sides(inner[::-1], 10, inner[::-1], SPANDREL, smooth)
    under(m, outer, 10, soffit, [inner])
    if m.detail:
        ring = circle(x, y, 8.15, n)
        m.prism(ring, 10.45, 10.75, smooth, bottom=True)
        rail = circle(x, y, 8.3, 24)
        for z in (1.95, 2.4):
            m.edge(rail, z, .045, metal("8e9895"), 3)
    m.light(x, y, 7.4, 13, "ffcf94")
    for u, v in circle(x, y, 7.6, 4, pi/4):
        m.light(u, v, 3, 6.5, "ffc88a")


def penthouse(m, plan, recess, faces):
    """Recessed glazing below a thick roof, closed by a slab at the east end."""
    m.prism(plan, 26.35, ROOF, marble, gravel)
    under(m, plan, 26.35, soffit)
    room_line = shrink(plan, recess)
    m.prism(room_line, DECK, 26.35, dark, cap=False)
    a, b = plan[1], plan[2]
    t = .9/(b[0]-plan[3][0])
    m.prism([along(a,plan[0],t),a,b,along(b,plan[3],t)], DECK, 26.35, marble, cap=False)
    for i in faces:
        w = m.wall(room_line[i], room_line[(i+1) % 4])
        k = round(w.length/2.2)
        for j in range(k):
            s = w.length*(j+.5)/k
            if j % 5 == 2:
                w.panel(s, DECK+.3, w.length/k-.3, 2.6, room, .06)
            if m.detail:
                w.panel(w.length*j/k, DECK, .13, 3.25, "7e8784", .1)
    if m.detail:
        x, y = [sum(v)/4 for v in zip(*plan)]
        m.box(x+4, y-1, ROOF, 1.1, 1.1, .45, "d7d6cd", bottom=False)


def roofscape(m):
    penthouse(m, [south(BLOCK,4.5),south(CANOPY,4.5),north(CANOPY,3),north(BLOCK,3)], 1.8, (0,2))
    penthouse(m, [(BLOCK,25.19),(CANOPY,25.19),(CANOPY,38.94),(BLOCK,38.94)], 1.6, (0,2))
    core = [(-28.65,-19.2),(-25.5,-20.5),south(-25.6,1.2),south(BLOCK,1.9),(BLOCK,39.7),(-28.65,39.7)]
    m.prism(core, DECK, ROOF, marble, smooth)
    # Four ribbed slopes hide an open well of rooftop machinery.
    eave = [(-28.3,-18.7),(BLOCK-.3,-24.6),(BLOCK-.3,39.3),(-28.3,39.3)]
    ridge = shrink(eave, 4.3)
    m.sides(eave, ROOF+.03, ridge, HIP, seam)
    sunk = shrink(ridge, .3)
    m.cap(ridge, HIP, metal("b9b7ab"), [sunk])
    m.sides(sunk[::-1], 30.3, sunk[::-1], HIP, "8f8c83")
    m.cap(sunk, 30.3, "85827a")
    x = (BLOCK-28.6)/2
    for y, d, top in [(-9,5,32.6),(.7,5,TOP),(10.4,5,32.3),(20.1,5,TOP),(29.8,5,32.5)]:
        m.box(x, y, 30.3, 3.7, d, top-30.3, "bdbeb8", bottom=False)
        if m.detail:
            for sign in (-1, 1):
                m.column(x, y+sign*d*.23, top-.2, .78, .24, "4e5a5e", 10)
    # Hedges edge the terraces and circle the flagpole.
    for a, b in ((south(-20,1.3),south(CANOPY,1.3)),(north(EDGE,1.5),north(CANOPY,1.5))):
        w = m.wall(a, b)
        w.box(w.length/2, DECK, w.length, 1.1, .75, plant)
    m.box((BLOCK+CANOPY)/2, 41.2, DECK, CANOPY-BLOCK, 1.1, .75, plant, bottom=False)
    m.box((BLOCK+EDGE)/2, 7, DECK, .9, 26, .75, plant, bottom=False)
    x, y = ROTUNDA
    for start in (-1.35, .1):
        path = [start+j*.29 for j in range(5)]
        a, b = [[(x+r*cos(t), y+r*sin(t)) for t in path] for r in (8.7, 7.6)]
        m.prism(a+b[::-1], DECK, DECK+.75, plant)
    if m.detail:
        m.cap(circle(x, y, 7.3, 24), DECK+.05, pavers("ded8ca"))
        for j in range(8):
            m.box(18.2+j % 4*2.4, 31+j//4*3.4, DECK, 1.3, 1.3, .7, "8c7760", bottom=False)


def maple(m, p, u, v, k=1):
    """Red, white and red cloth. A small kite suggests the leaf."""
    def at(s, t):
        return tuple(p[i]+k*(s*u[i]+t*v[i]) for i in range(3))
    for a, b, tint in ((0,.25,"d43b37"),(.25,.75,"faf8f0"),(.75,1,"d43b37")):
        m.quad(at(a*3.8,0),at(b*3.8,0),at(b*3.8,1.9),at(a*3.8,1.9),tint)
        m.quad(at(a*3.8,1.9),at(b*3.8,1.9),at(b*3.8,0),at(a*3.8,0),tint)


def flags(m):
    x, y = ROTUNDA
    m.column(x, y, DECK, .13, 9.6, "eeeae0", 6, .08)
    maple(m, (x,y,30.6), (-.96,-.28,0), (0,0,1))
    if m.detail:
        # Leaf on both sides of the cloth, clear of its surface.
        for sign in (-1, 1):
            ox, oy = -.28*sign*.05, .96*sign*.05
            pts = [(1.9,.35),(2.4,.98),(1.9,1.6),(1.4,.98)]
            q = [(x-.96*s+ox, y-.28*s+oy, 30.6+t) for s, t in pts]
            m.quad(*(q if sign < 0 else q[::-1]), "d43b37")
        w = m.wall(OUTER[2], OUTER[3])
        for s in (8.5, 21, 33.5, 46):
            a, b = w.pt(s, 22, .05), w.pt(s, 24.4, 2.4)
            m.beam(a, b, .05, "eeeae0", 4)
            maple(m, b, tuple((p-q)/hypot(2.4,2.35) for p, q in zip(a, b)), (0,0,-1), .62)


def build(m):
    tray(m)
    wings(m)
    terraces(m)
    court(m)
    rotunda(m)
    roofscape(m)
    flags(m)
