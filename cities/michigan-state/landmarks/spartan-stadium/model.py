"""Spartan Stadium · Michigan State University, East Lansing.

Metres from the middle of the field. Z starts at the sunken playing surface,
about 3.2 m below the plazas. Heights and edges come from the 2017 lidar.
"""
from math import atan2, cos, hypot, pi, radians, sin

from art import (
    along, ashlar, brick, display, edges, glass, lit, metal,
    rectangle, seats, turf, window,
)
from architecture import mechanical

PLACE = dict(
    name="Spartan Stadium", at=[-84.48487322453063, 42.72817261131409], angle=0,
    group="attraction", order=9, view=[-6, 2, 12, 17.3, 50, -52],
    detail=120, replace=[], clear=[[0, 0, 196, 206]], anchor=[-91, 0, 54],
)

CONCRETE = "bdb5a6"
PALE = "d3c8b4"
SHADE = "4b4d4c"
BENCH = "b3b8b8"
GREEN = "2d5d4b"
STEEL = metal("89959a")
ZINC = metal("707d85")
STONE = ashlar("d5c5a8")
BRICK = brick("9b4e3e")
PANE = glass("3f6b70")
SCREEN = display("2f7a5c")


def polar(r, degrees):
    a = radians(degrees)
    return r*cos(a), r*sin(a)


def inner(degrees):
    """Field wall: a 63 by 123 m rectangle with 9 m corner radii."""
    c, s = cos(radians(degrees)), sin(radians(degrees))
    lo, hi = 20., 80.
    for _ in range(30):
        r = (lo+hi)/2
        x, y = abs(r*c), abs(r*s)
        inside = x < 31.5 and y < 61.5 and (
            x < 22.5 or y < 52.5 or hypot(x-22.5, y-52.5) < 9)
        lo, hi = (r, hi) if inside else (lo, r)
    return lo*c, lo*s


# Elevations at the front, two intermediate cross aisles and the back row.
SIDE = (1.8, 5.1, 9.6, 14.3)
NORTH = (1.9, 4.9, 7.9, 11.6)
SOUTH = (2.2, 5.8, 11., 18.)


def stations():
    """Counterclockwise radial section lines around the continuous lower bowl."""
    out = []
    for i in range(9):
        y = -48+12*i
        out.append(((31.5, y), (67, y*1.17), SIDE))
    out.append((inner(59.5), (67, 68), (1.8, 5., 9.1, 13.6)))
    out += [(inner(a), polar(93, a), NORTH) for a in (62, 69, 76, 83, 90, 97, 104, 111, 118)]
    out.append((inner(120.5), (-67, 68), (1.8, 5., 9.1, 13.6)))
    for i in range(9):
        y = 48-12*i
        out.append(((-31.5, y), (-67, y*1.17), SIDE))
    out.append((inner(238), (-67, -72), (1.8, 5.2, 9.8, 14.6)))
    out += [(inner(a), polar(105, b), SOUTH if 230 < b < 310 else (2., 5.6, 10.6, 17.2))
            for a, b in ((240, 225), (243.5, 235), (249, 245), (256, 255), (264.5, 265),
                         (275.5, 275), (284, 285), (291, 295), (296.5, 305), (300, 315))]
    out.append((inner(302), (67, -72), (1.8, 5.2, 9.8, 14.6)))
    return out


def rake(m, a, b, c, d, za, zb, rows, color):
    """Stepped benches from front edge a-b to back edge c-d. Each edge has
    its own level at the two ends, so neighbouring sections meet."""
    paint = seats(color)
    rows = rows if m.detail else 1

    def at(t, j, k):
        p, q = (along(a, c, t), along(b, d, t))
        z = [za[i]+(zb[i]-za[i])*k for i in (0, 1)]
        return (*p, z[0]) if j == 0 else (*q, z[1])

    for i in range(rows):
        s, t = i/rows, (i+1)/rows
        if m.detail:
            m.quad(at(s, 0, s), at(s, 1, s), at(s, 1, t), at(s, 0, t), paint)
            m.quad(at(s, 0, t), at(s, 1, t), at(t, 1, t), at(t, 0, t), paint)
        else:
            m.quad(at(s, 0, s), at(s, 1, s), at(t, 1, t), at(t, 0, t), paint)


def aisle(m, a, b, z, top, width=1.):
    """A pale stair laid just proud of the bench treads."""
    dx, dy = b[0]-a[0], b[1]-a[1]
    k = width/2/hypot(dx, dy)
    u, v = -dy*k, dx*k
    m.quad((a[0]-u, a[1]-v, z), (a[0]+u, a[1]+v, z),
           (b[0]+u, b[1]+v, top), (b[0]-u, b[1]-v, top), "d2d2cb")


def vomitory(m, p, z, towards):
    """Concrete portal with a dark passage and green guard rail."""
    a = atan2(towards[1]-p[1], towards[0]-p[0])+pi/2
    m.box(*p, z-1.6, 3.1, 3., 3., CONCRETE, a, bottom=False)
    w = m.wall((p[0]-1.55*cos(a), p[1]-1.55*sin(a)), (p[0]+1.55*cos(a), p[1]+1.55*sin(a)))
    w.panel(1.55, z-.75, 2.1, 1.95, "343a38", 1.56)
    w.panel(1.55, z+1.4, 3.1, .3, GREEN, 1.6)


def lower_bowl(m):
    ring = stations()
    n = len(ring)
    for i, (a, c, z) in enumerate(ring):
        b, d, h = ring[(i+1) % n]
        side = abs(a[0]) > 31 and abs(b[0]) > 31 and a[0]*b[0] > 0
        m.quad((*b, -1), (*a, -1), (*a, z[0]), (*b, h[0]), "cdbf9e")
        # The coping hides the first tread from the field.
        for k in range(3):
            s, t = k/3, (k+1)/3
            color = BENCH
            if side and k == 0 and abs(a[1]) < 37 and abs(b[1]) < 37:
                color = "47685b"
            if side and k == 2 and a[0] < 0:
                color = "9ba39f"
            rake(m, along(a, c, s), along(b, d, s), along(a, c, t), along(b, d, t),
                 (z[k], h[k]), (z[k+1], h[k+1]), 5, color)
            if m.detail and c[1] != -72:
                rise = (z[k+1]-z[k])/5
                aisle(m, along(a, c, s), along(a, c, t), z[k]+rise+.05, z[k+1]+rise+.05)
        if m.detail and i % 2 == 0 and c[1] != -72 and d[1] != -72:
            t = .53
            p = along(along(a, b, .5), along(c, d, .5), t)
            level = (z[1]+h[1])/2+((z[2]+h[2])-(z[1]+h[1]))/2*(t*3-1)
            vomitory(m, p, level, along(a, b, .5))


def arc_wall(m, r0, r1, start, end, z, top, face, cap=None, count=16):
    """A curved solid with shared edges, between two radii."""
    outer = [polar(r1, start+(end-start)*i/count) for i in range(count+1)]
    near = [polar(r0, start+(end-start)*i/count) for i in range(count+1)]
    m.prism(outer+near[::-1], z, top, face, cap or face)
    return outer, near


def end_walls(m):
    # North: concrete frame, an open concourse slot and a zinc screen on top.
    n = 16
    outer, near = arc_wall(m, 92.6, 94.2, 46.5, 133.5, 12.6, 17.8, ZINC, STEEL, n)
    arc_wall(m, 92.6, 94., 46.5, 133.5, -1, 12.6, CONCRETE, PALE, n)
    for i, w in enumerate(m.wall(a, b) for a, b in zip(outer, outer[1:])):
        w.panel(w.length/2, 6.7, w.length*.8, 3.6, SHADE, .08)
        if i < 5 or i > 10:
            w.panel(w.length/2, 1., w.length*.8, 4., SHADE, .08)
        if m.detail:
            w.panel(w.length/2, 12.1, w.length, .5, PALE, .12)
            w.box(0, -1, .8, .8, 13.4, CONCRETE, .3)
            for z in (14.2, 15.9):
                w.panel(w.length/2, z, w.length, .14, STEEL, .07)
    # The long ribbon board faces the field.
    inside = near[::-1]
    for i, (a, b) in enumerate(zip(inside, inside[1:])):
        if 0 < i < n-1:
            w = m.wall(a, b)
            w.panel(w.length/2, 14.1, w.length, 3.05, SCREEN, .1)
    # South: a taller two-storey frame.
    n = 20
    outer, near = arc_wall(m, 105, 107, 225, 315, -1, 20.7, CONCRETE, PALE, n)
    for w in (m.wall(a, b) for a, b in zip(outer, outer[1:])):
        w.panel(w.length/2, 11.2, w.length*.78, 4., SHADE, .08)
        w.panel(w.length/2, 3.5, w.length*.78, 5.1, SHADE, .08)
        if m.detail:
            w.box(0, -1, .9, .8, 17.6, PALE, .3)
            w.panel(w.length/2, 19.9, w.length, .45, PALE, .1)
            w.panel(w.length/2, 9.4, w.length, .6, PALE, .12)
            w.panel(w.length/2, 11.2, w.length*.78, .9, CONCRETE, .13)
    # Short returns close the corners behind each upper deck.
    for x, y, top in ((67, 68, 13.6), (-67, 68, 13.6)):
        s = 1 if x > 0 else -1
        p, q = (x, y), polar(93.2, 90-s*43.5)
        ring = [p, (x+s*1.2, y), q]
        m.prism(ring if s > 0 else ring[::-1], -1, top, CONCRETE)
    for s in (-1, 1):
        ring = [(s*67, -72), polar(107, 270+s*45), (s*77, -71.1), (s*67, -71.1)]
        m.prism(ring[::-1] if s > 0 else ring, -1, 15.2, CONCRETE)


def concourses(m):
    """Low north football buildings, their sunken drive, and the south building."""
    tan = ashlar("c7a887")
    for start, end in ((63.5, 82), (98, 116.5)):
        outer, _ = arc_wall(m, 95.6, 124, start, end, -1, 8.4, tan, "aaa89f", 6)
        for w in (m.wall(a, b) for a, b in zip(outer, outer[1:])):
            for s in (.27, .73):
                w.panel(w.length*s, 3.1, w.length*.32, 4., PANE, .08)
                if m.detail:
                    w.panel(w.length*s, 5.6, w.length*.32, .14, STEEL, .13)
                    w.panel(w.length*s, 3.1, .12, 4., STEEL, .13)
            if m.detail:
                w.panel(w.length/2, 7.95, w.length, .45, PALE, .1)
    arc_wall(m, 95.6, 117.5, 82, 98, 5.6, 8.3, ZINC, "9d9e98", 4)
    arc_wall(m, 95.6, 108, 82, 98, -1, 5.6, "3f4443", None, 4)
    for x in (-10.6, 0, 10.6):
        m.box(x, 116.2, -1, 1.1, 1.1, 6.6, CONCRETE)
    # Raised plant room over the tunnel.
    mechanical(m, 0, 107.8, 8.3, 20, 3.4, 4.3, STEEL)
    outer, _ = arc_wall(m, 107, 125, 249, 291, -1, 9.2, CONCRETE, "a9a79f", 12)
    for i, w in enumerate(m.wall(a, b) for a, b in zip(outer, outer[1:])):
        w.panel(w.length/2, 3.3, w.length*.76, 2.6, SHADE, .08)
        w.panel(w.length/2, 6.5, w.length*.68, 2.2, GREEN if i % 2 else "d8d9cf", .09)
        w.panel(w.length/2, 9.2, w.length, .8, PALE, 0)
        if m.detail:
            w.box(0, 2, .75, .7, 7.2, PALE, .25)
    # Glass gate canopies follow the same outer circles.
    aqua = "5f9187"
    for start, end, z, base in ((42, 63.2, 4.8, 1), (116.8, 139, 4.8, 1),
                                (228, 248.7, 6.8, 2.6), (291.3, 313, 6.8, 2.6)):
        arc_wall(m, 120.4, 124.6, start, end, z, z+.22, aqua, aqua, 6)
        for i in range(7):
            a = start+.6+(end-start-1.2)*i/6
            p = polar(122.4, a)
            m.box(*p, base-.6, 1., 1.5, z-base+.55, "a79c8b", radians(a), bottom=False)
            if m.detail and i < 6:
                q = polar(122.4, start+.6+(end-start-1.2)*(i+1)/6)
                w = m.wall(p, q)
                w.panel(w.length*.5, base+2, w.length*.8, .1, "394342")
                w.panel(w.length*.5, base+.7, w.length*.8, .1, "394342")
                for j in (.3, .5, .7):
                    w.panel(w.length*j, base, .1, 2.05, "394342")
        m.light(*polar(122.5, (start+end)/2), z-.4, 13, "ffd9a0")


def upper_deck(m, s, top, back):
    """A cantilevered upper stand. s is -1 west, +1 east."""
    front, low, y = 67.4, 21.4, 71
    n = 8
    lines = [y-2*y*i/n for i in range(n+1)]
    if s > 0:
        lines = lines[::-1]
    for i, (p, q) in enumerate(zip(lines, lines[1:])):
        rake(m, (s*front, p), (s*front, q), (s*back, p), (s*back, q),
             (low, low), (top, top), 11, BENCH)
        if m.detail:
            rise = (top-low)/11
            aisle(m, (s*front, p-.001), (s*back, p-.001), low+rise+.05, top+rise+.05)
            m.quad((s*(front+(back-front)*.36), p, low+(top-low)*.36+1.3),
                   (s*(front+(back-front)*.36), q, low+(top-low)*.36+1.3),
                   (s*(front+(back-front)*.4), q, low+(top-low)*.4+1.3),
                   (s*(front+(back-front)*.4), p, low+(top-low)*.4+1.3), "d2d2cb")
            vomitory(m, (s*(front+(back-front)*.3), (p+q)/2), low+(top-low)*.3, (0, (p+q)/2))
    a, b = lines[0], lines[-1]
    # Fascia, soffit, and the visible ends of the inclined slab.
    m.quad((s*front, b, low-1.6), (s*front, a, low-1.6), (s*front, a, low+.8), (s*front, b, low+.8), PALE)
    m.quad((s*(front+.25), a, low-1.6), (s*(front+.25), b, low-1.6),
           (s*(front+.25), b, low+.8), (s*(front+.25), a, low+.8), CONCRETE)
    m.quad((s*back, a, top-1.6), (s*back, b, top-1.6), (s*back, b, top+.4), (s*back, a, top+.4), STEEL)
    m.quad((s*front, b, low-1.6), (s*back, b, top-1.6), (s*back, a, top-1.6), (s*front, a, low-1.6), "8b8a83")
    m.quad((s*front, a, low-1.6), (s*back, a, top-1.6), (s*back, a, top+.4), (s*front, a, low+.4), PALE)
    m.quad((s*back, b, top-1.6), (s*front, b, low-1.6), (s*front, b, low+.4), (s*back, b, top+.4), PALE)
    # Club concourse behind the lower stand, with piers at its open edge.
    m.box(s*75.4, 0, -1, 16.8, 2*y, 15.2, CONCRETE, top="8f8c84", bottom=False)
    m.box(s*77.6, 0, 14.2, 7, 2*y-2, 6.2, "4a5253", bottom=False)
    for i in range(17):
        if m.detail or i % 2 == 0:
            m.box(s*68.8, -70+8.75*i, 14.2, .75, .8, 6, PALE, bottom=False, top=False)


def east_stand(m):
    upper_deck(m, 1, 35.2, 90.6)
    # Broad raking frames hold the deck over the service street.
    w = m.wall((83.8, -71), (83.8, 71))
    for i in range(16):
        s = (i+.5)*142/16
        w.panel(s, 4.2, 6.5, 6.2, SHADE, .07)
        w.panel(s, 11.6, 6.5, 2., SHADE, .07)
    for i in range(17):
        if not m.detail and i % 2:
            continue
        y = -70.4+8.8*i
        m.box(82.8, y, 14.2, 1.7, .9, 14.4, CONCRETE, bottom=False, top=False)
        m.beam((83.6, y, 24), (89.7, y, 33), .32, CONCRETE, 4)
        if m.detail:
            m.box(84.4, y, 2, 1.2, .9, 12.2, PALE, bottom=False)
            m.beam((78, y, 18), (83, y, 27), .3, CONCRETE, 4)
    m.box(82.4, 0, 14.2, 2.4, 141, 1.1, PALE, bottom=False)


def lit_room(i, floor):
    return (i*7+floor*5+i*i) % 11 in (0, 4)


def glazing(m, w, s, z, width, height, key, columns=3, rows=2):
    """Dark panes with an occasional occupied room and thin frames up close."""
    w.panel(s, z, width, height, PANE, .1)
    j = key % columns
    if key % 4 == 1:
        w.panel(s+width*((j+.5)/columns-.5), z+.15, width/columns-.2,
                height/rows-.3, window("9a947e"), .15)
    if m.detail:
        for i in range(1, columns):
            w.panel(s+width*(i/columns-.5), z, .13, height, "d7dcd6", .19)
        for i in range(1, rows):
            w.panel(s, z+height*i/rows, width, .13, "d7dcd6", .19)


def west_tower(m):
    upper_deck(m, -1, 30., 82.3)
    m.box(-91.1, 0, -1, 16, 142, 39.2, STONE, bottom=False)
    # Two glazed levels cantilever above the grandstand.
    m.box(-91.2, 0, 38.2, 16.4, 142.6, 10.8, ZINC, top=False)
    m.box(-91.4, 0, 49, 17.8, 144, 1.4, STEEL, top="b4b1a6")
    m.box(-83.2, 0, 50.4, 1.3, 143, 1.4, STEEL)
    field = m.wall((-83, -71.3), (-83, 71.3))
    back = m.wall((-99.4, 71.3), (-99.4, -71.3))
    ends = [m.wall((-99.4, -71.3), (-83, -71.3)), m.wall((-83, 71.3), (-99.4, 71.3))]
    for w in (field, back, *ends):
        for f, z in enumerate((39.1, 43.8)):
            w.panel(w.length/2, z, w.length-1, 3.2, glass("55858b"), .08)
            w.panel(w.length/2, z+3.3, w.length, .85, "d9ddd8", .16)
            count = max(2, round(w.length/6))
            for i in range(count):
                s = 1+(w.length-2)*(i+.5)/count
                if lit_room(i, f+(1 if w is field else 4)):
                    w.panel(s, z+.35, (w.length-2)/count-.5, 2.2, window("9a947e"), .12)
                if m.detail and i:
                    w.panel(1+(w.length-2)*i/count, z, .16, 3.2, "cdd5d4", .18)
    # A third suite level opens straight onto the top of the upper deck.
    f = m.wall((-83.1, -71), (-83.1, 71))
    f.panel(71, 32.6, 138, 3.7, glass("3b5558"), .09)
    f.panel(71, 36.6, 142, 1.2, "d9ddd8", .16)
    for i in range(20):
        if lit_room(i, 3):
            f.panel(4.5+i*7, 33, 5.4, 2.4, window("9a947e"), .13)
        if m.detail:
            f.panel(1+i*7, 32.6, .3, 3.7, PALE, .18)
    # Entrance front. Three open concourse bays on each wing, brick at the ends.
    for sign in (-1, 1):
        a, b = (71, 25) if sign > 0 else (-25, -71)
        w = m.wall((-99.1, a), (-99.1, b))
        flip = (lambda s: s) if sign > 0 else (lambda s: 46-s)
        w.panel(flip(6.4), 7, 9.6, 24, BRICK, .1)
        glazing(m, w, flip(6.4), 8.4, 5.4, 7., 1 if sign > 0 else 6, 3, 3)
        for z in (17, 23.4):
            w.panel(flip(6.4), z, 9.6, .65, PALE, .17)
        for j in range(3):
            s = flip(18.2+j*10.3)
            key = j*3+(sign > 0)*5
            w.panel(s, 3, 7.9, 3.7, "363d3d", .1)
            w.panel(s, 7., 7.9, 1.1, BRICK, .1)
            glazing(m, w, s, 8.4, 7.9, 6.7, key, 4, 3)
            w.panel(s, 15.2, 7.9, 1.3, BRICK, .1)
            glazing(m, w, s, 16.7, 7.9, 4., key+2, 4, 2)
            w.panel(s, 20.9, 7.9, 1.5, BRICK, .1)
            w.panel(s, 22.8, 7.9, 7.5, "303738", .1)
            w.panel(s, 32., 7.9, 2.7, STEEL, .1)
            if m.detail:
                for z in (23.8, 25.2, 26.6, 28.3):
                    w.panel(s, z, 7.9, .22, "a9b0ae", .2)
                w.box(s-5.15, 0, 1.5, .7, 36, STONE, .3)
        if m.detail:
            w.panel(23, 35.6, 46, .3, PALE, .2)
            w.panel(23, 30.8, 46, .35, PALE, .2)
    # Brick shoulders and the taller limestone entrance bay.
    m.box(-102.8, -1, -1, 9, 51, 48.7, STONE, bottom=False, top="aaa79d")
    shoulders = m.wall((-107.3, 24.5), (-107.3, -26.5))
    for s, key in ((6, 5), (45, 2)):
        shoulders.panel(s, 7, 11.2, 24, BRICK, .1)
        glazing(m, shoulders, s, 8.4, 4.6, 7., key, 3, 3)
        for z in (16.9, 23.4):
            shoulders.panel(s, z, 11.2, .7, PALE, .16)
        shoulders.panel(s, 43.6, 11.4, 4., ZINC, .12)
    for w in (m.wall((-98.3, 24.5), (-107.3, 24.5)), m.wall((-107.3, -26.5), (-98.3, -26.5))):
        w.panel(w.length/2, 7, w.length-1, 24, BRICK, .1)
        for z in (16.9, 23.4):
            w.panel(w.length/2, z, w.length, .7, PALE, .16)
        w.panel(w.length/2, 38.2, w.length, 9.4, ZINC, .1)
    m.box(-102.3, -.5, -1, 13.4, 26, 51.9, STONE, bottom=False, top=False)
    m.box(-102.2, -.5, 50.9, 15.2, 28, 1.7, ZINC, top="a9aaa4")
    w = m.wall((-109, 12.5), (-109, -13.5))
    w.panel(13, 39, 24.6, 11.6, STEEL, .09)
    for s, key in ((9.5, 5), (16.5, 8)):
        glazing(m, w, s, 14.8, 4.5, 18.5, key, 3, 7)
        glazing(m, w, s, 39.8, 4.5, 9.3, key+4, 3, 4)
    for s in (3.2, 22.8):
        w.panel(s, 7, 5.4, 24, BRICK, .1)
        w.panel(s, 23.4, 5.4, .7, PALE, .16)
    # Projecting lobby.
    m.box(-113, -1, -1, 8, 17, 14, PANE, bottom=False, top=False)
    m.box(-113.2, -1, 13, 9.6, 19.4, 1.5, ZINC, top="8f9896")
    m.box(-113, 12, -1, 7, 8, 9.4, STONE, bottom=False, top="aaa79d")
    m.box(-113, -14, -1, 7, 8, 9.4, STONE, bottom=False, top="aaa79d")
    w = m.wall((-117, 7.5), (-117, -9.5))
    w.panel(8.5, 3.2, 5, 3.4, window("9a947e"), .1)
    if m.detail:
        for i in range(8):
            w.panel(.2+i*2.37, 3, .16, 10, "ced6d2", .13)
        for z in (6.7, 10):
            w.panel(8.5, z, 17, .16, "ced6d2", .15)
    m.light(-119, -1, 6, 12, "ffd59b")
    # Roof hatches, plant and small light racks on the field side.
    for y in (-27, 28):
        m.box(-87, y, 50.4, 4, 5.5, 2.4, ZINC)
    for y in (-61, -47, -14, 15, 41, 55):
        bank(m, -82.4, y, 50.5, 9, 0, 1.8)
    if m.detail:
        for y in (-52, 54):
            mechanical(m, -93, y, 50.4, 5, 11, 1.2, STEEL)
    # Lower south wing and its parapet.
    m.box(-90, -86.3, -1, 14, 30.2, 24.7, STONE, bottom=False, top="aaa79d")
    ring = rectangle(-90, -86.3, 14, 30.2)
    for w in m.walls(ring):
        w.panel(w.length/2, 23.7, w.length, 2.7, STONE, 0)
        m.quad(w.pt(0, 26.4, -.4), w.pt(w.length, 26.4, -.4), w.pt(w.length, 23.7, -.4), w.pt(0, 23.7, -.4), PALE)
        m.quad(w.pt(0, 26.4), w.pt(w.length, 26.4), w.pt(w.length, 26.4, -.4), w.pt(0, 26.4, -.4), PALE)
        if w.length > 20:
            for j in range(3):
                w.panel(5.2+j*9.9, 6.5, 8.2, 17, BRICK, .1)
                glazing(m, w, 5.2+j*9.9, 8.4, 4.6, 6.4, j+1, 3, 2)
        else:
            w.panel(w.length/2, 6.5, 11, 17, BRICK, .1)
    # Low gate block at the north end.
    m.box(-84, 74, -1, 25, 5.8, 10, CONCRETE, bottom=False, top="aaa79d")


def bank(m, x, y, z, width, bearing, height=1.8):
    """Floodlights in small pods along a crossbar. Bearing points to the field."""
    c, s = cos(bearing), sin(bearing)
    w = m.wall((x+s*width/2, y-c*width/2), (x-s*width/2, y+c*width/2))
    w.box(width/2, z, width, .5, height, "59666b", -.3)
    n = 6 if m.detail else 3
    for i in range(n):
        w.panel((i+.5)*width/n, z+.25, width/n*.72, height-.5, lit("fff6dc"), .06)
    m.light(*w.xy(width/2, 1.5), z+height*.5, 15, "fff0cc")


def light_mast(m, x, y, z0, top):
    m.column(x, y, z0, .85, top-z0-3, STEEL, 8, .5)
    bearing = atan2(-y, -x)
    for i in range(3):
        bank(m, x+.65*cos(bearing), y+.65*sin(bearing), top-6.1+2.1*i, 9.2, bearing, 1.9)


def board(m, a, b, z, top, thick, screen, header=None):
    """Double-faced scoreboard. a to b is the outward face, field behind it."""
    w = m.wall(a, b)
    n = w.length
    dark = metal("294f43")
    w.box(n/2, z, n, thick, top-z, dark, -thick/2, ZINC)
    w.box(n/2, z-.9, n+.8, thick+.8, .9, ZINC, -thick/2)
    w.box(n/2, top-.7, n+.8, thick+.8, .7, ZINC, -thick/2)
    f = m.wall(w.xy(n, -thick), w.xy(0, -thick))
    f.panel(n/2, (z+top-.7-screen[1])/2, *screen, SCREEN, .12)
    w.panel(n/2, z+.7, n*.72, top-z-2.2, GREEN, .1)
    if header:
        w.box(n/2, top, header[0], thick*.6, header[1], ZINC, -thick/2)
        if m.detail:
            for face, out in ((w, -thick*.2), (f, -thick*.2)):
                face.panel(n/2, top+.55, header[0]-1.4, header[1]-1.1, dark, out+.06)
    for s in (.13, .38, .62, .87):
        p = w.xy(n*s, -thick/2)
        m.box(*p, 0, .75, .75, z-.9, STEEL, w.angle, bottom=False, top=False)
        if m.detail and s < .8:
            q = w.xy(n*(s+.25), -thick/2)
            m.beam((*p, 13), (*q, 13), .2, STEEL, 4)
    if m.detail:
        for s in (.07, .93):
            for j in range(1, 5):
                w.panel(n*s, z+(top-z)*j/5, n*.1, .16, ZINC, .08)
    m.light(*f.xy(n/2, 5), (z+top)/2, 16, "b6dfca")


def field(m):
    """Regulation gridiron and grass aprons, without end-zone lettering."""
    # The map draws the hollow on a 32 m grid, up to .9 m above the surveyed
    # grass at the corners. Lift the field just clear of it.
    z = 1.24
    white = "f3f0df"
    ring = [inner(a) for a in (0, 40, 58, 60, 62.5, 65, 68, 75, 90, 105, 112, 115, 117.5, 120,
                               122, 140, 180, 220, 238, 240, 242.5, 245, 248, 255, 270, 285,
                               292, 295, 297.5, 300, 302, 320)]
    m.cap(ring, z-.12, "aeb1a8")
    m.cap(rectangle(0, 0, 56.5, 116.5), z-.06, turf("47733f"))
    for i in range(10):
        m.cap(rectangle(0, (i-4.5)*9.144, 48.77, 9.144), z, turf("669347" if i % 2 else "5a873f"))
    for s in (-1, 1):
        m.cap(rectangle(0, s*50.292, 48.77, 9.144), z, turf("3d6f45"))
        m.cap(rectangle(s*24.9, 0, 1., 111.7), z+.05, white)
        m.cap(rectangle(0, s*55.35, 48.8, 1.), z+.05, white)
        yellow = "f0cf42"
        m.beam((0, s*56.9, z), (0, s*56.9, z+2.6), .16, yellow, 5)
        m.beam((0, s*56.9, z+2.6), (0, s*54.9, z+3.05), .14, yellow, 4)
        m.beam((-2.82, s*54.9, z+3.05), (2.82, s*54.9, z+3.05), .12, yellow, 4)
        for x in (-2.82, 2.82):
            m.beam((x, s*54.9, z+3.05), (x, s*54.9, z+12.2), .1, yellow, 4)
    for i in range(21):
        if m.detail or i % 2 == 0:
            m.cap(rectangle(0, (i-10)*4.572, 48.77, .26), z+.05, white)
    if m.detail:
        for i in range(-49, 50):
            if i % 5:
                for x in (-6.1, 6.1):
                    m.cap(rectangle(x, i*.9144, .7, .14), z+.05, white)
        for s in (-1, 1):
            m.box(s*28.8, 0, z, 1.1, 34, .55, GREEN, bottom=False)


def build(m):
    field(m)
    lower_bowl(m)
    end_walls(m)
    concourses(m)
    east_stand(m)
    west_tower(m)
    # South, northwest and northeast video boards.
    board(m, (-23, -114), (21, -114), 22.8, 37.6, 4.6, (40.2, 14.1), (32, 3.1))
    board(m, (-32, 93.4), (-54, 83.2), 18.3, 29.5, 2.4, (16, 9.6))
    board(m, (55, 82.8), (33, 93.4), 18.3, 29.5, 2.4, (16, 9.6))
    light_mast(m, 82.5, 77.5, 1.5, 49.8)
    light_mast(m, 81, -80.5, 2.5, 50.3)
    for x, y in ((-20, 28), (20, 28), (-20, -28), (20, -28)):
        m.light(x, y, 1.2, 34, "eaf2dc")
