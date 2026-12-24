"""Raymond James Stadium · Tampa, Florida.

Axes: u east, v north, from the middle of the field. The stadium is square to
the grid. Heights were read from the 2007 USGS survey unless noted in
source.json. Signs, screens and banners are deliberately blank.
"""
from math import atan2, cos, hypot, pi, sin, sqrt
from art import (
    along, curtain, display, edges, glass, lit, metal, rectangle, seats, turf,
)
from details import hip

PLACE = dict(
    name="Raymond James Stadium",
    at=[-82.503315093, 27.975747336],
    angle=0,
    group="stadium",
    view=[0, 0, 10, 17.2, 48, 24],
    detail=110,
    replace=[],
    anchor=[0, 0, 56],
)

RED, RED2 = "b23a40", "a83339"
CONCRETE, PALE, SHADE = "cfc8ba", "e2dccf", "4a4a4c"
STEEL = metal("c3caca")
R2 = sqrt(2)


def diag(p, q, sx=1, sy=1):
    """p runs outward along a corner's 45 degree axis, q across it."""
    return sx*(p-q)/R2, sy*(p+q)/R2


def ccw(ring):
    area = sum(a[0]*b[1]-b[0]*a[1] for a, b in edges(ring))
    return ring if area > 0 else ring[::-1]


def upright(m, a, b, low, high, tint, toward):
    """A vertical face, with separate heights at each end, seen from one side."""
    if (b[1]-a[1])*(toward[0]-a[0])-(b[0]-a[0])*(toward[1]-a[1]) < 0:
        a, b, low, high = b, a, low[::-1], high[::-1]
    m.quad((*a, low[0]), (*b, low[1]), (*b, high[1]), (*a, high[0]), tint)


def rake(m, front, back, z, top, rows, aisles, tint, portals=0):
    """One flat section of terracing. Aisles sit just above the risers."""
    (a, b), (p, q) = front, back
    if (b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0]) < 0:
        a, b, p, q = b, a, q, p
    n = rows if m.detail else 1
    for i in range(n):
        s, t = i/n, (i+1)/n
        c, d, e, f = along(a, p, s), along(b, q, s), along(b, q, t), along(a, p, t)
        lo, hi = z+(top-z)*s, z+(top-z)*t
        if m.detail:
            m.quad((*c, lo), (*d, lo), (*d, hi), (*c, hi), seats(tint))
            lo = hi
        m.quad((*c, lo), (*d, lo), (*e, hi), (*f, hi), seats(tint))
    rise = (top-z)/rows + .07 if m.detail else .07
    for i in range(aisles):
        k = (i+.5)/aisles

        def at(t, side, w, up):
            c, d = along(a, p, t), along(b, q, t)
            x, y = along(c, d, k)
            g = hypot(d[0]-c[0], d[1]-c[1])
            return (x+(d[0]-c[0])/g*w*side, y+(d[1]-c[1])/g*w*side, z+(top-z)*t+up)
        m.quad(at(0, -1, .55, rise), at(0, 1, .55, rise), at(1, 1, .55, rise),
               at(1, -1, .55, rise), PALE)
        if portals and m.detail and i % 2:
            m.quad(at(.02, -1, 1.5, rise+.08), at(.02, 1, 1.5, rise+.08),
                   at(portals, 1, 1.5, rise+.08), at(portals, -1, 1.5, rise+.08), SHADE)


def low(t):
    """Lower bowl plan at t from the pitch wall to the club concourse."""
    u = 42+38*t
    return (u, R2*(70+36*t)-u), (39+15*t, 60+36*t)


def high(d):
    """Upper deck plan, d metres back from its front edge."""
    u, p = 82+d, 108+d*28.5/26.5
    return (u, R2*p-u), diag(p, 19.5)


def upper_line(d, s):
    a, b = high(d)
    return [(s*b[0], -b[1]), (s*a[0], -a[1]), (s*a[0], a[1]), (s*b[0], b[1])]


def pitch(m):
    white = "f6f4e8"
    m.cap([(-42, -57), (-39, -60), (39, -60), (42, -57), (42, 57), (39, 60), (-39, 60), (-42, 57)],
          .3, turf("4f8a41"))
    for j in range(10):
        m.cap(rectangle(0, (j-4.5)*9.144, 48.77, 9.144), .38, turf("629c4b" if j % 2 else "578f45"))
    for s in (-1, 1):
        m.cap(rectangle(0, s*50.292, 48.77, 9.144), .38, turf("477f3f"))
        m.cap(rectangle(s*25.3, 0, 1.83, 113.4), .44, white)
        m.cap(rectangle(0, s*55.78, 48.77, 1.83), .44, white)
        m.column(0, s*57.4, .3, .2, 3.05, "efc843", 6)
        m.wire((0, s*57.4, 3.3), (0, s*54.9, 3.36), .15, "f3cc4e")
        m.wire((-2.82, s*54.9, 3.36), (2.82, s*54.9, 3.36), .13, "ffe26e")
        for e in (-1, 1):
            m.wire((e*2.82, s*54.9, 3.36), (e*2.82, s*54.9, 13.9), .13, "ffe26e")
    for j in range(-10, 11):
        m.cap(rectangle(0, j*4.572, 48.77, .3 if j % 10 else .4), .43, white)
    if m.detail:
        for j in range(-49, 50):
            if j % 5:
                for x in (-2.82, 2.82):
                    m.cap(rectangle(x, j*.9144, .7, .14), .43, white)


def lower_bowl(m):
    mid = (0, 0)
    for t0, t1, z, top, rows in ((0, .61, 2, 7.5, 16), (.61, 1, 9, 12.9, 11)):
        a, b = low(t0)
        c, d = low(t1)
        for s in (-1, 1):
            rake(m, [(s*a[0], -a[1]), (s*a[0], a[1])], [(s*c[0], -c[1]), (s*c[0], c[1])],
                 z, top, rows, 13, RED)
            upright(m, (s*a[0], -a[1]), (s*a[0], a[1]), (z-2, z-2), (z, z), RED2 if t0 == 0 else PALE, mid)
            for e in (-1, 1):
                pa, pb, pc, pd = [(s*u, e*v) for u, v in (a, b, c, d)]
                rake(m, [pa, pb], [pc, pd], z, top, rows, 0 if t0 == 0 else 3, RED2)
                upright(m, pa, pb, (z-2, z-2), (z, z), PALE, mid)
                upright(m, pb, pd, (0, 0), (z+.9, top+.9), CONCRETE, (0, e*90))
                upright(m, pb, pd, (z, top), (z+.9, top+.9), CONCRETE, (s*90, e*60))
        if t0 == 0:
            for s in (-1, 1):
                for e in (-1, 1):
                    # Field tunnel under a sloping lid in each corner.
                    k = [diag(69.8, 10.6, s, e), diag(69.8, 14.8, s, e),
                         diag(84, 14.8, s, e), diag(84, 10.6, s, e)]
                    ring = ccw(k)
                    hs = [3.7 if abs(p[0])+abs(p[1]) < 77*R2 else 7.1 for p in ring]
                    m.quad(*[(*p, h) for p, h in zip(ring, hs)], PALE)
                    for (p, h), (q, g) in edges(list(zip(ring, hs))):
                        m.quad((*p, .3), (*q, .3), (*q, g), (*p, h), SHADE if h == g == 3.7 else CONCRETE)
    # Single tier behind each goal, then a level deck.
    for e in (-1, 1):
        rake(m, [(-39, e*60), (39, e*60)], [(-48.6, e*83), (48.6, e*83)], 2, 7.5, 17, 10, RED)
        upright(m, (-39, e*60), (39, e*60), (0, 0), (2, 2), RED2, mid)
    # Club concourse at the top of the bowl, below the upper deck.
    c, d = low(1)
    f, g = high(1)
    for s in (-1, 1):
        inner = [(s*d[0], -d[1]), (s*c[0], -c[1]), (s*c[0], c[1]), (s*d[0], d[1])]
        outer = upper_line(1, s)
        for (a, b), (p, q) in zip(zip(inner, inner[1:]), zip(outer, outer[1:])):
            m.cap(ccw([a, b, q, p]), 12.9, CONCRETE)
        for e in (-1, 1):
            # Return of the lower bowl beyond the end of the upper deck.
            ring = ccw([(s*d[0], e*d[1]), (s*g[0], e*g[1]), diag(114, 19.5, s, e),
                        diag(114, 33, s, e), (s*52, e*104)])
            m.prism(ring, -1, 13.8, CONCRETE, PALE)


def upper_decks(m):
    fascia = "ab353b"
    for s in (-1, 1):
        lines = {d: upper_line(d, s) for d in (0, .7, 2, 23.2, 26.5)}
        sections = [(0, 6), (1, 15), (2, 6)]
        for i, aisles in sections:
            def seg(d):
                return lines[d][i], lines[d][i+1]
            rake(m, seg(2), seg(23.2), 30.2, 42.8, 24, aisles//2 if i != 1 else aisles, RED if i == 1 else RED2, .1)
            a, b = seg(0)
            c, d = seg(2)
            m.cap(ccw([a, b, d, c]), 27.6, PALE)
            upright(m, a, b, (26.3, 26.3), (28.5, 28.5), fascia, (0, 0))
            upright(m, *upper_line(.25, s)[i:i+2], (27.6, 27.6), (28.5, 28.5), PALE, (s*200, a[1]*1.6))
            m.cap(ccw([a, b, *upper_line(.25, s)[i:i+2][::-1]]), 28.5, PALE)
            upright(m, c, d, (27.6, 27.6), (30.2, 30.2), CONCRETE, (0, 0))
            m.cap(ccw([a, b, seg(.7)[1], seg(.7)[0]])[::-1], 26.3, PALE)
            # Glazed clubs and two floors of suites between light spandrels.
            a, b = seg(.7)
            upright(m, a, b, (12.9, 12.9), (26.3, 26.3), PALE, (0, 0))
            face = m.wall(a, b) if (b[1]-a[1])*(0-a[0])-(b[0]-a[0])*(0-a[1]) > 0 else m.wall(b, a)
            for z, h in ((13.7, 3), (18, 2.9), (22.3, 3)):
                face.panel(face.length/2, z, face.length-1, h, curtain("425768"), .12)
            if m.detail:
                for j in range(1, round(face.length/7)):
                    face.panel(j*face.length/round(face.length/7), 13.5, .35, 12, PALE, .2)
            # Back walkway and parapet.
            a, b = seg(23.2)
            c, d = seg(26.5)
            upright(m, a, b, (42.8, 42.8), (44.2, 44.2), CONCRETE, (0, 0))
            m.cap(ccw([a, b, d, c]), 44.2, PALE)
            out = (c[0]*1.5, (c[1]+d[1])*.75) if i != 1 else (s*200, 0)
            upright(m, c, d, (-1.5, -1.5), (44.2, 44.2), CONCRETE, out)
            rear = m.wall(c, d) if (d[1]-c[1])*(out[0]-c[0])-(d[0]-c[0])*(out[1]-c[1]) > 0 else m.wall(d, c)
            if i == 1:
                rear.panel(rear.length/2, 29.4, rear.length-2, 9.4, "77736c", .1)
                n = 20
                for j in range(n+1):
                    if m.detail or j % 5 == 0:
                        rear.box(1+j*(rear.length-2)/n, 28, .8, 1.1, 13, PALE, .5)
                rear.panel(rear.length/2, 33.6, rear.length-2, 1.1, CONCRETE, .3)
            else:
                # Blank banner bays on the splayed ends.
                for z in range(4, 28, 4):
                    rear.panel(rear.length/2, z, rear.length-3, 2.2, SHADE, .1)
                rear.panel(rear.length/2, 29.3, rear.length-4, 12.4, "97363c", .15)
        for e in (0, -1):
            line = [lines[d][e] for d in (0, 2, 23.2, 26.5)]
            to = (0, line[0][1]*1.3)
            upright(m, line[0], line[3], (-1, -1), (27.6, 27.6), CONCRETE, to)
            upright(m, line[1], line[2], (27.6, 27.6), (31.1, 43.7), CONCRETE, to)
            upright(m, line[2], line[3], (27.6, 27.6), (44.2, 44.2), CONCRETE, to)
            w = m.wall(line[0], line[3])
            sign = 1 if (line[3][1]-line[0][1])*(to[0]-line[0][0])-(line[3][0]-line[0][0])*(to[1]-line[0][1]) > 0 else -1
            for z in range(15, 26, 4):
                a, b = w.xy(3, sign*.12), w.xy(w.length-4, sign*.12)
                upright(m, a, b, (z, z), (z+2, z+2), SHADE, to)
    # Operations booth on the west rim.
    m.box(-106, .5, 41.5, 4, 11.5, 4, PALE, top="b9b9b4")
    m.wall((-103.98, -5.2), (-103.98, 6.2)).panel(5.7, 43.6, 10.6, 1.3, glass("3f5361"), .05)


def light_bank(m, x, y, angle, length, struts, out):
    """Open truss of floodlights, 54.1 m high, leaning over the upper seats."""
    ca, sa = cos(angle), sin(angle)
    m.box(x, y, 51.7, length, 1.5, .35, STEEL, angle)
    inward = -1 if x*-sa+y*ca > 0 else 1
    ox, oy = -sa*inward, ca*inward
    a, b = (x-ca*length/2, y-sa*length/2), (x+ca*length/2, y+sa*length/2)
    f = m.wall(a, b) if (b[1]-a[1])*ox-(b[0]-a[0])*oy > 0 else m.wall(b, a)
    f.box(length/2, 52, length, .5, 1.75, "7d8588", .4)
    for back in (0, 2.6):
        f.box(length/2, 53.7, length, .7, .4, STEEL, .3-back)
    for j in range(13 if m.detail else 2):
        f.box(.3+j*(length-.6)/(12 if m.detail else 1), 53.74, .28, 2.4, .3, STEEL, -1)
    n = round(length/1.15)
    if m.detail:
        for j in range(n):
            for z in (52.12, 52.98):
                f.panel((j+.5)*length/n, z, .8, .68, lit("fff4d8"), .7)
    else:
        for z in (52.12, 52.98):
            f.panel(length/2, z, length*.93, .5, lit("d9d0b8"), .7)
    for k in struts:
        px, py = x+ca*k, y+sa*k
        m.beam((px-ox*out, py-oy*out, 43.6), (px, py, 51.9), .42, STEEL, 5 if m.detail else 4)
        if m.detail:
            m.beam((px-ox*out, py-oy*out, 43.8), (px-ox*1.6, py-oy*1.6, 53.8), .2, STEEL, 4)
    m.light(*f.xy(length/2, 9), 47, 26, "fff0d0")
    m.light(*f.xy(length/2, 46), 7, 34, "fff0d0")


def lights(m):
    for s in (-1, 1):
        for y in (-32, 33):
            light_bank(m, s*98.6, y, pi/2, 36, (-13.3, 0, 13.3), 9.2)
        for e in (-1, 1):
            x, y = diag(126.3, .5, s, e)
            light_bank(m, x, y, atan2(e, -s), 21, (-6.2, 6.2), 9)


def concourses(m):
    """Side lounges, each with a bowed glass atrium. The two sides are the
    same plan turned half way round, as the survey shows."""
    roof = "dcd9d0"
    for r in (1, -1):
        def at(u, v):
            return r*u, r*v

        def block(u0, u1, v0, v1, z, top, wall, cap=roof):
            m.prism(ccw([at(u0, v0), at(u1, v0), at(u1, v1), at(u0, v1)]), z, top, wall, cap)
        block(108.5, 114, -86, 86, -1.5, 28, CONCRETE)
        block(114, 121, -86, 86, -1.5, 23.8, CONCRETE)
        for e in (-1, 1):
            block(103.5, 110, *sorted((e*86, e*92)), -1.5, 26.4, PALE)
        for v0, v1 in ((-86, -40), (32, 86)):
            face = m.wall(at(121, v0), at(121, v1))
            L = face.length
            for z, h in ((.8, 4.4), (6.6, 3.6), (11.6, 3.6), (16.6, 4.2)):
                face.panel(L/2, z, L-2, h, curtain("4b6170") if z > 6 else glass("39434a"), .1)
            n = 9 if m.detail else 4
            for j in range(n+1):
                face.box(.6+j*(L-1.2)/n, -1, 1.1, .7, 23.2, PALE, .3)
        # Bowed atrium. Its roof lifts toward the outer edge.
        bow = [(121, 32), (123.3, 24), (125.4, 16), (127.1, 8), (128.4, 0), (129.1, -8),
               (129.2, -15), (128.4, -21)]

        def lift(u):
            return 24+.47*(u-118)
        for (u, v), (x, y) in zip(bow, bow[1:]):
            a, b = at(u, v), at(x, y)
            upright(m, a, b, (-1.5, -1.5), (lift(u), lift(x)), curtain("55798c"), at(200, v))
            upright(m, at(u+.1, v), at(x+.1, y), (lift(u)-1.4, lift(x)-1.4), (lift(u), lift(x)), PALE, at(200, v))
            c, d = at(118, v), at(118, y)
            m.quad((*d, 24), (*b, lift(x)), (*a, lift(u)), (*c, 24), roof)
            if m.detail:
                for z in (4.6, 9.2, 13.8, 18.4):
                    upright(m, at(u+.12, v), at(x+.12, y), (z, z), (z+.7, z+.7), PALE, at(200, v))
        upright(m, at(118, -21), at(128.4, -21), (-1, -1), (24, lift(128.4)), PALE, at(120, -200))
        block(108.6, 117, -24.5, -13.5, 23.8, 32.2, PALE)
        block(108.6, 122, -31, -21, 23.8, 28.3, PALE)
        block(108.6, 121.2, -38.3, -30.6, -1.5, 35, PALE, "c7c6c0")
        tail = [(121.2, -21.2), (127.8, -21.2), (126.6, -27), (124.7, -33), (122.6, -38.3), (121.2, -38.3)]
        m.prism(ccw([at(*p) for p in tail]), -1.5, 24, curtain("55798c"), roof)
        if m.detail:
            # Curved sunshades continue the bow past the end of its roof.
            for z in (6, 11, 16, 21):
                for a, b in zip(tail[1:], tail[2:5]):
                    m.beam((*at(a[0]+.7, a[1]), z), (*at(b[0]+.7, b[1]), z), .24, STEEL, 4)
            for v in (-70, -56, 46, 62, 76):
                m.box(*at(111, v), 28, 2.6, 6, 1.3, metal("a9afb0"))


def ramps(m):
    """Open concrete ramp towers on the four diagonals."""
    for s in (-1, 1):
        for e in (-1, 1):
            def rect(p0, p1, q0, q1):
                return ccw([diag(p0, q0, s, e), diag(p1, q0, s, e), diag(p1, q1, s, e), diag(p0, q1, s, e)])
            core, plate = rect(122.2, 164.6, 26.8, 46.6), rect(121.6, 166, 25.4, 48)
            m.prism(core, -1.5, 25.2, "5b5a59", False)
            for z in (3, 6.35, 9.7, 13.05, 16.4, 19.75, 23.1):
                m.prism(plate, z, z+1.45, CONCRETE, "aaa59b" if m.detail else False, bottom=m.detail)
            m.prism(plate, 25.3, 26.5, CONCRETE, "bab5aa")
            for p in (121.9, 133, 144, 155, 165.6):
                if m.detail or p in (121.9, 165.6):
                    for q in (25.8, 47.6):
                        m.box(*diag(p, q, s, e), -1.5, .9, .9, 27.5, PALE, pi/4)
            # Plain blue canopy over the top landing.
            m.prism(rect(125, 159, 29.4, 43.2), 31.6, 32.1, "dfe2e2", "4776a4", bottom=True)
            for p in (127, 142, 157):
                for q in (30.4, 42.2):
                    m.box(*diag(p, q, s, e), 26.4, .55, .55, 5.3, STEEL, pi/4)
            m.prism(rect(114, 122, 19.6, 33.3), -1.5, 28, CONCRETE, "bab5aa")
            # Stair tower, with the corner video board facing the seats.
            m.prism(rect(113.4, 121.8, 33.2, 48), -1.5, 37.4, PALE, "b4b0a7")
            a, b = diag(113.4, 33.2, s, e), diag(113.4, 48, s, e)
            w = m.wall(a, b) if s*e < 0 else m.wall(b, a)
            if (w.xy(7, 1)[0]**2+w.xy(7, 1)[1]**2) > (w.xy(7)[0]**2+w.xy(7)[1]**2):
                w = m.wall(w.b, w.a)
            w.panel(w.length/2, 15.8, 11.8, 21, "2c3034", .1)
            w.panel(w.length/2, 16.3, 10.7, 20, display("5b2a35"), .2)
            # Unlettered banner on the outer end.
            upright(m, diag(166.15, 28.5, s, e), diag(166.15, 45, s, e), (7, 7), (25, 25), "9c3a40",
                    diag(300, 30, s, e))


def ends(m):
    for e in (-1, 1):
        ring = ccw([(-48.6, e*83), (48.6, e*83), (55, e*98), (55, e*108), (-55, e*108), (-55, e*98)])
        m.prism(ring, -1, 7.5, CONCRETE, "d3c19c" if e > 0 else "c9c1b3")
        m.box(0, e*112.6, -1.5, 104, 9.6, 13.1, PALE, top="cdcbc4")
        back = m.wall((-52*e, e*117.4), (52*e, e*117.4))
        back = back if back.xy(0, 1)[1]*e > 117.4 else m.wall((52*e, e*117.4), (-52*e, e*117.4))
        for j in range(13):
            back.panel(4+j*8, .4, 5.4, 4.2, SHADE, .1)
            back.panel(4+j*8, 6.6, 6.2, 2.5, glass("46545e"), .1)
        # 890 square metre video board, on paired legs, with a blank sign rail.
        for u in (-20.5, -14.5, 14.5, 20.5):
            m.box(u, e*120, -1.5, 1.7, 2.6, 21, PALE)
        m.box(0, e*119.8, 18.6, 49.8, 2.9, 19.1, "e3e3de", bottom=True)
        v = e*118.35
        front = m.wall((24.9*e, v), (-24.9*e, v))
        front = front if front.xy(0, 1)[1]*e < 118.3 else m.wall((-24.9*e, v), (24.9*e, v))
        front.panel(24.9, 19, 48.8, 18.3, display("4b2f3a"), .08)
        rear = m.wall(front.b, front.a)
        rear.panel(24.9, 19.2, 48.6, 17.9, "54738b", 2.98)
        m.box(0, e*119.8, 37.7, 38, .5, 2, "4776a4")
        if m.detail:
            for j in range(9):
                m.wire((-22+5.5*j, e*121.3, 37.6), (-22+5.5*j, e*123.6, 38.4), .1, "d8dada")
    # Service counters and shades on the south deck.
    if m.detail:
        for u in (-34, -20, 20, 34):
            m.box(u, -104.3, 7.5, 9, 3.4, 3.3, PALE, top="a83c42")


def village(m):
    """Low waterfront row on the north deck. Fronts, roofs and colours are
    illustrative within the measured 13 to 16 metre height."""
    m.prism(ccw([(-46, 83.6), (6, 83.6), (3, 87.5), (-14, 88.4), (-30, 87.2), (-47, 88.5)]), 7.5, 7.62, "62aeb0")
    paints = ("d9b98d", "c98f6c", "e3d3ae", "b7a48a", "d6a56f", "cfc4a4")
    x = -50
    for i, w in enumerate((8, 7, 9, 6.5, 8.5, 7.5, 8, 7, 9, 6.5, 8, 7, 8)):
        c = x+w/2
        y = 107.7 if -24 < c < 20 else 106.6
        eave = 12.2+(i*5 % 4)*.45
        m.box(c, y, 7.4, w-.35, 4.6, eave-7.4, paints[i % 6], bottom=False)
        hip(m, c, y, eave, w+.2, 5.2, 2.3, ("9a6048", "77695a", "ab7450")[i % 3], ridge=(w if i % 2 else 2))
        f = m.wall((c-w/2, y-2.3), (c+w/2, y-2.3))
        f.panel(w/2, 7.55, w*.46, 2.5, SHADE, .08)
        for k in (.3, .7):
            if m.detail or lit_room(i, k):
                f.panel(w*k, 10.7, 1.1, 1.2, lit("e8b06c") if lit_room(i, k) else glass("3b4245"), .08)
        if m.detail:
            f.box(w/2, 10.1, w*.8, 1.6, .22, ("a83c42", "e5d8b9")[i % 2], .8)
        x += w
    for u, v, h in ((-39, 99, 6.5), (-27, 95, 6.8), (-33, 91, 6), (-15, 97, 7), (-10, 92, 7),
                    (40, 97, 6.6), (43, 91, 6.2), (2, 101, 6)):
        m.tree(u, v, 7.5, h, "Sabal palm")
    if m.detail:
        for u, v in ((-42, 95), (-36, 95), (-21, 92), (-22, 101), (-4, 95), (38, 102)):
            m.column(u, v, 7.5, .09, 2.5, "8a6a4c", 5)
            m.column(u, v, 9.7, 2.1, 1.1, "cdb07c", 8, 0)


def lit_room(i, k):
    return (i*3+int(k*10)) % 5 == 0


def ship(m):
    """Our simplified sailing ship. The survey fixes its line, length, high
    stern and mast heights. No figurehead, flag art or sail emblem."""
    ax, ay, a = 23, 93, atan2(-16, 26)
    ca, sa = cos(a), sin(a)

    def at(s, t, z):
        return ax+s*ca-t*sa, ay+s*sa+t*ca, z
    wood, dark, trim = "7b4b32", "57372a", "c69a55"
    st = [(-15, 2.6, 14.6), (-9.5, 3.7, 14), (-9.4, 3.7, 12.1), (0, 4, 11.4), (7, 3.5, 11.7), (12, 1.9, 12.7), (15, .12, 13.6)]
    for (s, w, z), (q, x, y) in zip(st, st[1:]):
        for e in (-1, 1):
            f = [at(s, e*w*.62, 7.5), at(q, e*x*.62, 7.5), at(q, e*x, y-1.3), at(s, e*w, z-1.3)]
            g = [at(s, e*w, z-1.3), at(q, e*x, y-1.3), at(q, e*x, y), at(s, e*w, z)]
            for face, paint in ((f, wood), (g, trim)):
                m.quad(*(face if e < 0 else face[::-1]), paint)
        m.quad(at(s, -w, z-.5), at(q, -x, y-.5), at(q, x, y-.5), at(s, w, z-.5), "a77b50")
    m.quad(at(-15, 2.6, 14.6), at(-15, -2.6, 14.6), at(-15, -1.6, 7.5), at(-15, 1.6, 7.5), dark)
    m.quad(at(-15, -2.6, 14.6), at(-15, 2.6, 14.6), at(-15, 1.6, 7.5), at(-15, -1.6, 7.5), dark)
    m.beam(at(13.5, 0, 13), at(18.6, 0, 17.6), .22, dark, 5, .1)
    cloth = "ddd0b4"
    for s, top, wide, rows in ((-9.5, 22, 7, 1), (-1, 28.2, 10, 2), (7.5, 25, 9, 2)):
        m.beam(at(s, 0, 11), at(s, 0, top), .3, dark, 6, .14)
        step = (top-15)/rows
        for r in range(rows):
            z, w = top-1-r*step, wide*(.72+.28*r)/2
            m.beam(at(s, -w-.4, z), at(s, w+.4, z), .15, dark, 4)
            foot, x = z-step*.82, w*1.1
            sail = [at(s+.25, -w, z), at(s+.25, w, z), at(s+1.3, x, foot), at(s+1.3, -x, foot)]
            m.quad(*sail, cloth)
            m.quad(*sail[::-1], cloth)
        if m.detail:
            for e in (-1, 1):
                m.wire(at(s, 0, top-.6), at(s-1.6, e*3.4, 11.8), .05, "4b3b30")
    m.wire(at(7.5, 0, 24.6), at(18.4, 0, 17.4), .05, "4b3b30")
    if m.detail:
        for s in (-6, -2, 2, 6):
            for e in (-1, 1):
                m.beam(at(s, e*3, 9.9), at(s, e*4.6, 10), .22, "2f2f31", 6)
    m.light(*at(0, 0, 14), 11, "ffc27c")


def build(m):
    pitch(m)
    lower_bowl(m)
    upper_decks(m)
    lights(m)
    concourses(m)
    ramps(m)
    ends(m)
    village(m)
    ship(m)
