"""Levi's Stadium, Santa Clara, California. Original geometry in a field-aligned frame."""
from math import atan2, hypot
from art import (
    along, clear_glass, curtain, display, edges, glass, lit, metal, pavers, rectangle,
    seats, turf, warm,
)

PLACE = {'name': "Levi's Stadium",
 'at': [-121.96978784, 37.40317731],
 'angle': 28.5,
 'group': 'attraction',
 'view': [-4, 0, 16, 16.75, 48, 28],
 'detail': 190,
 'replace': [],
 'anchor': [-96, 0, 56],
 'clear': [[-4, 0, 214, 292]]}

WHITE = metal("e9ebea")
FRAME = metal("d5d9da")
CONCRETE = "c9c6bf"
SHADE = "6d7073"
RED = "a5262c"
SEAT = "a93238"
DARK = glass("33414a")


def mirror(points):
    """A north half, continued into the survey's matching south half."""
    return points+[(x, -y) for x, y in points[::-1]]



def wallstrip(m, line, z, top, tint):
    """Vertical face toward the field from an open strip."""
    for a, b in zip(line, line[1:]):
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), tint)


def slab(m, near, far, z, thick, tint, edge=WHITE, soffit=True):
    for a, b, c, d in zip(near, near[1:], far, far[1:]):
        m.quad((*a, z), (*c, z), (*d, z), (*b, z), tint)
        if soffit:
            m.quad((*a, z-thick), (*b, z-thick), (*d, z-thick), (*c, z-thick), CONCRETE)
        m.quad((*d, z-thick), (*c, z-thick), (*c, z), (*d, z), edge)
        m.quad((*c, z-thick), (*d, z-thick), (*d, z), (*c, z), edge)
    for a, b in ((near[0], far[0]), (far[-1], near[-1])):
        m.quad((*a, z-thick), (*b, z-thick), (*b, z), (*a, z), edge)


def rake(m, near, far, z, h, rows, spacing=9.5, under=None):
    """A continuous seating deck. Risers and concrete aisles appear nearby."""
    count = rows if m.detail else 1
    for a, b, c, d in zip(near, near[1:], far, far[1:]):
        for i in range(count):
            s, t = i/count, (i+1)/count
            p, q = along(a, c, s), along(b, d, s)
            u, v = along(a, c, t), along(b, d, t)
            low, top = z+s*(h-z), z+t*(h-z)
            if m.detail:
                m.quad((*q, low), (*p, low), (*p, top), (*q, top), CONCRETE)
                low = top
            m.quad((*q, low), (*p, low), (*u, top), (*v, top), seats(SEAT))
        if under is not None:
            m.quad((*a, z-under), (*b, z-under), (*d, h-under), (*c, h-under), "aeb0ae")
            m.quad((*d, h-under), (*c, h-under), (*c, h), (*d, h), WHITE)
        # Radial aisles sit just above the stepped rows at both scales.
        length = hypot(d[0]-c[0], d[1]-c[1])
        n = max(1, round(length/(spacing if m.detail else spacing*2)))
        front = hypot(b[0]-a[0], b[1]-a[1])
        lift = (h-z)/count+.06 if m.detail else .12
        for j in range(n):
            k = (j+.5)/n
            e, f = min(.4, .6/max(front, .1)), .6/length
            m.quad((*along(a, b, k+e), z+lift), (*along(a, b, k-e), z+lift),
                   (*along(c, d, k-f), h+.12), (*along(c, d, k+f), h+.12), "d8d2c8")


def field(m):
    z = 1.0  # clear of the quantized terrain mesh at the field edge
    m.cap(mirror([(-43, 28), (-34, 60), (-28, 66.5), (28, 66.5), (34, 60), (43.5, 28)])[::-1],
          z-.12, turf("547f45"))
    white = "f1f3e8"
    for j in range(12):
        m.cap(rectangle(0, (j-5.5)*9.144, 48.77, 9.144), z, turf("609348" if j % 2 else "568840"))
    for s in (-1, 1):
        m.cap(rectangle(s*24.6, 0, .6, 110.3), z+.07, white)
        m.cap(rectangle(0, s*54.95, 49.8, .55), z+.07, white)
        m.column(0, s*57, z, .2, 3.1, "efc64a", 6)
        m.wire((0, s*57, z+3), (0, s*55, z+3.1), .13, "f3cc4e")
        m.wire((-2.82, s*55, z+3.1), (2.82, s*55, z+3.1), .13, "ffe26e")
        for x in (-2.82, 2.82):
            m.wire((x, s*55, z+3.1), (x, s*55, z+13.7), .12, "ffe26e")
    for j in range(-10, 11):
        m.cap(rectangle(0, j*4.572, 48.77, .22 if j % 2 else .36), z+.07, white)
    if m.detail:
        for j in range(-49, 50):
            if j % 5:
                for x in (-2.82, 2.82):
                    m.cap(rectangle(x, j*.9144, .65, .16), z+.07, white)


def bowl(m):
    # Lower ring closes on the west. The survey is symmetric about the field.
    front = mirror([(-43, 28), (-34, 60), (-28, 66.5), (28, 66.5), (34, 60), (43.5, 28)])
    crown = mirror([(-68.5, 39), (-57, 75), (-33, 93.5), (36, 93.5), (58.5, 73.5), (68.5, 38)])
    front.append(front[0]); crown.append(crown[0])
    wallstrip(m, front[::-1], 0, 2.4, "44474d")
    rake(m, front, crown, 2.4, 10.4, 14)
    # The second deck stops at the open north-west and south-west plazas.
    a = mirror([(-33, 93.5), (36, 93.5), (58.5, 73.5), (68.5, 38)])
    b = mirror([(-40, 108.8), (39, 108.8), (72.5, 76), (83.6, 40)])
    c = mirror([(-43.5, 115), (41, 115), (79, 79.5), (90, 40)])
    ribbon = display("8d2329")
    wallstrip(m, a[::-1], 10.4, 13.5, SHADE)
    wallstrip(m, a[::-1], 13.5, 14.75, ribbon)
    rake(m, a, b, 14.75, 22.5, 9)
    wallstrip(m, b[::-1], 22.5, 27.5, curtain("4e606b"))
    wallstrip(m, b[::-1], 27.5, 28.8, ribbon)
    rake(m, b, c, 28.8, 32.4, 4)
    # The upper deck covers five facets on the east side.
    near = mirror([(42, 116), (80, 80.3), (91.3, 40)])
    far = mirror([(48, 141), (95, 97), (111.3, 44)])
    wallstrip(m, near[::-1], 32.4, 34.2, SHADE)
    wallstrip(m, near[::-1], 34.2, 35.3, ribbon)
    rake(m, near, far, 35.3, 50.4, 17, under=1.5)
    for p, q in ((near[0], far[0]), (far[-1], near[-1])):
        m.quad((*p, 32.4), (*q, 48.9), (*q, 50.4), (*p, 35.3), WHITE)
        m.quad((*q, 48.9), (*p, 32.4), (*p, 35.3), (*q, 50.4), WHITE)
    # Exposed concourses behind the stands, with a set-back enclosure.
    inner = mirror([(-48, 127), (43, 127), (88, 89), (102, 42)])
    outer = mirror([(-50.5, 143.6), (50, 143.6), (101.5, 100), (118.2, 45)])
    wallstrip(m, inner, 0, 32, curtain("65706f"))
    for z in (11.05, 18.2, 25.3, 32.4):
        start = inner if z < 32 else c
        slab(m, start, outer, z, .75, CONCRETE, soffit=m.detail)
    for p, q, r in ((a[0], b[0], inner[0]), (inner[-1], b[-1], a[-1])):
        # Slanted ends of the second deck, seen from the entry plazas.
        x, y, w = (p, q, r) if p == a[0] else (r, q, p)
        w = along(c[0], outer[0], .42) if x == a[0] else along(c[-1], outer[-1], .42)
        # A white raking edge stands above the shaded concourse opening.
        low, high = (11.05, 11.05, 11.05), (12.7, 19.6, 29.4)
        for z0, z1, tint in ((low, high, SHADE), (high, (14.8, 22.6, 32.4), WHITE)):
            for e, f, i, j in ((x, y, 0, 1), (y, w, 1, 2)):
                pts = [(*e, z0[i]), (*f, z0[j]), (*f, z1[j]), (*e, z1[i])]
                m.quad(*pts, tint)
                m.quad(*pts[::-1], tint)
        # Enclose the club level between the second deck and the small upper rows.
        k = c[0] if x == a[0] else c[-1]
        for f, g, h in (((*y, 22.5), (*w, 32.4), (*k, 32.4)), ((*y, 22.5), (*k, 32.4), (*y, 28.8))):
            m.tri(f, g, h, SHADE)
            m.tri(f, h, g, SHADE)
    # Raking columns, rear bracing and a continuous sports-light gantry.
    crest = mirror([(49.5, 142), (96.2, 98), (112.8, 44.5)])
    foot = mirror([(52, 145.5), (103.2, 101.2), (120.2, 45.3)])
    for a1, b1, a2, b2 in zip(foot, foot[1:], crest, crest[1:]):
        length = hypot(b1[0]-a1[0], b1[1]-a1[1])
        n = max(1, round(length/11.5))
        feet = [along(a1, b1, j/n) for j in range(n+1)]
        tops = [along(a2, b2, j/n) for j in range(n+1)]
        for j in range(n):
            m.beam((*feet[j], -.4), (*tops[j], 57), .55, WHITE, 4 if m.detail else 3)
            if m.detail and j % 3 == 1:
                for lo, hi in ((.2, .32), (.32, .445), (.445, .57)):
                    g = lambda e, t: (*along(feet[e], tops[e], t), 57*t)
                    m.beam(g(j, lo), g(j+1, hi), .22, WHITE, 3)
                    m.beam(g(j+1, lo), g(j, hi), .22, WHITE, 3)
        angle = atan2(b2[1]-a2[1], b2[0]-a2[0])
        mid = along(a2, b2, .5)
        span = hypot(b2[0]-a2[0], b2[1]-a2[1])
        m.box(*mid, 55, span, 2.7, .7, WHITE, angle)
        m.box(*mid, 57.8, span, 1.1, .8, FRAME, angle)
        k = max(2, round(span/8.6))
        w = m.wall(b2, a2)
        for j in range(k):
            s = span*(j+.5)/k
            w.panel(s, 55.9, 5.8 if m.detail else 6, 1.75, lit("fff6df"), -1.4)
            w.panel(s, 55.9, 5.8 if m.detail else 6, 1.75, lit("fff6df"), 1.4)
            if j % 2 == 0:
                m.light(*w.xy(s, 2), 56.5, 11, "fff2d4")
    m.beam((*foot[-1], -.4), (*crest[-1], 57), .55, WHITE, 4)


def tower(m):
    west, back, y0 = -103, -91.8, 84
    # Entry level and terrace, then the glazed field-facing suite block.
    m.prism([(-107, -86), (-80, -86), (-80, 86), (-107, 86)], 3.7, 10.3, glass("5a6467"), cap=False)
    face = [(-67.3, -83), (-79.7, -38), (-79.7, 38), (-67.3, 83)]
    plan = [(west, -y0), (back, -y0), (-90, -89), *face, (-90, 89), (back, y0), (west, y0)]
    suite = curtain("536a77")
    m.prism(plan, 11.05, 44, suite, cap=pavers("b7b1a4"))
    # West second deck in front of the suites.
    near = [(-57, -75), (-68.5, -39), (-68.5, 39), (-57, 75)]
    wallstrip(m, near, 10.4, 13.5, SHADE)
    wallstrip(m, near, 13.5, 14.75, display("a3272e"))
    rake(m, near[::-1], face[::-1], 14.75, 22.5, 9)
    for a, b in ((near[0], face[0]), (near[-1], face[-1])):
        m.quad((*a, 11), (*b, 11), (*b, 22.5), (*a, 14.75), WHITE)
        m.quad((*b, 11), (*a, 11), (*a, 14.75), (*b, 22.5), WHITE)
    for a, b in zip(face[::-1], face[::-1][1:]):
        w = m.wall(b, a)
        for z in (24.7, 29, 33.4, 37.6, 42.2):
            w.box(w.length/2, z-.4, w.length, 1.5, .8, WHITE, .6)
        for j in range(round(w.length/9.4)+1):
            w.panel(min(w.length-.2, max(.2, j*9.4)), 22.5, .4, 21.5, FRAME, .12)
        w.panel(w.length/2, 43.6, w.length, 3.4, clear_glass("9fc0c8"), .1)
    # Broad white end walls frame dark curtain glass.
    for s in (-1, 1):
        w = m.wall((west, s*y0), (back, s*y0)) if s < 0 else m.wall((back, y0), (west, y0))
        w.panel(w.length/2, 11.05, w.length, 39.5, WHITE, .12)
        w = m.wall((-90, -89), face[0]) if s < 0 else m.wall(face[-1], (-90, 89))
        w.panel(w.length/2, 11.05, w.length, 6.8, RED, .1)
        for j in range(7 if m.detail else 0):
            w.panel(w.length/2, 19.2+4.55*(j-.05), w.length, .24, "59646b", .1)
    # Seventeen measured ribs organize louvers, open stairs and central glazing.
    m.prism([(west, -y0), (back, -y0), (back, y0), (west, y0)], 44, 47.6, FRAME, cap="b9bdbd")
    w = m.wall((west, y0), (west, -y0))
    bay = 2*y0/17
    levels = (14.7, 19.2, 23.8, 28.4, 32.9, 37.5, 42.1)
    for i in range(17):
        x = (i+.5)*bay
        if i in (0, 5, 11, 16):
            w.panel(x, 11.05, bay, 36.5, "4d5051", .08)
            for z in levels:
                w.box(x, z-.35, bay, 1.1, .75, FRAME, .5)
                # Compact lamps on individual landings, with some dark intervals.
                if (int(z)*3+i) % 5 < 3:
                    w.panel(x+((i+int(z)) % 3-1)*2.2, z+1.6, 2.2, 1.2, warm("e1b77a"), .14)
        elif 5 < i < 11:
            w.panel(x, 11.05, bay, 31, curtain("7f9ca8"), .08)
            w.panel(x, 42.05, bay, 5.5, "c9cdcc", .08)
            if m.detail:
                for j in range(1, 4):
                    w.panel(x-bay/2+j*bay/4, 11.05, .14, 31, FRAME, .13)
                for z in levels[:-1]:
                    w.panel(x, z, bay, .16, FRAME, .13)
        else:
            w.panel(x, 11.05, bay, 36.5, metal("cbcfce"), .08)
            if i in (4, 12):
                for z in levels if m.detail else ():
                    for q in (0, 1.6):
                        w.panel(x, z-2.4+q, 2.7, .7, DARK, .14)
            elif m.detail:
                for j in range(1, 13):
                    w.panel(x, 11.05+j*2.8, bay, .19, "aeb4b4", .13)
    for i in range(18):
        x = min(2*y0-.45, max(.45, i*bay))
        w.box(x, 11.05, .72, 1.1, 40, WHITE, .75)
        y = y0-x
        # Propped terrace edge, repeated at every rib.
        if m.detail:
            m.beam((-104, y, 11), (-107.5, y, 20.5), .26, WHITE, 3)
            m.beam((-107.5, y, 20.5), (-113, y, 10.8), .16, WHITE, 3)
            m.beam((-107.5, y, 20.5), (-103.4, y, 23), .12, WHITE, 3)
            m.beam((-103, y, 10.2), (-113, y, 10.6), .32, WHITE, 4)
    # The roof trellis carries photovoltaic panels above a planted terrace.
    m.box(-103.3, 0, 50.2, 1.3, 2*y0+.6, 1.3, WHITE)
    m.box(-91.9, 0, 50.4, .7, 2*y0, .8, WHITE)
    solar = glass("2f4358")
    for i in range(17):
        y = -y0+(i+.5)*bay
        for j in range(3 if m.detail else 1):
            d = (10.2/3 if m.detail else 10.2)
            m.box(-102.4+d*(j+.5), y, 51.15, d-.35, bay-.75, .22, solar, bottom=False)
    for i in range(18):
        y = -y0+.3+i*(2*y0-.6)/17
        if m.detail: m.box(-97.4, y, 50.35, 11.4, .42, .7, WHITE)
        if i % 2 == 0:
            m.box(-92, y, 47.6, .5, .5, 2.9, WHITE, top=False, bottom=False)
            if m.detail: m.box(-102.6, y, 47.6, .5, .5, 2.8, WHITE, bottom=False)
    green = turf("77895a")
    for bed in ([(-89, -86), (-71, -81.3), (-79, -52), (-85, -52)],
                [(-88, -47), (-79.8, -47), (-82, -36), (-82, -15), (-88, -15)],
                [(-88, 15), (-82, 15), (-82, 36), (-79.8, 47), (-88, 47)],
                [(-85, 52), (-79, 52), (-71, 81.3), (-89, 86)]):
        m.prism(bed, 44, 44.45, "a29a84", cap=green)


def ends(m):
    """Video walls, their open rear frames and separate speaker houses."""
    for s in (-1, 1):
        m.box(-5.5, s*137.8, 32.4, 89, 11, 4.35, RED, top=CONCRETE, bottom=False)
        m.box(-20, s*134.2, 37.6, 59.8, 1.9, 16.2, "202529")
        w = m.wall((9.9, 133.25), (-49.9, 133.25)) if s < 0 else m.wall((-49.9, 133.25), (9.9, 133.25))
        # Each face looks back toward the field.
        w = m.wall((9.9, -133.25), (-49.9, -133.25)) if s < 0 else w
        w.panel(29.9, 38.2, 58.6, 14.9, display("465d70"), .06)
        for x in (-49.4, -34.7, -20, -5.3, 9.4):
            m.beam((x, s*138.8, 36.7), (x, s*138.8, 55.6 if m.detail else 55), .32, WHITE, 4)
            if s > 0:
                m.beam((x, 150, 3.4), (x, 140.2, 57.5), .45, WHITE, 4)
            if m.detail:
                m.beam((x, s*135.2, 53.6), (x, s*138.8, 55.3), .25, WHITE, 4)
                for z in (38, 45.9, 53.4):
                    m.beam((x, s*135.2, z), (x, s*138.8, z), .2, WHITE, 3)
        for z in (38, 45.9, 53.4) if m.detail else (45.9,):
            m.beam((-49.9, s*138.8, z), (9.9, s*138.8, z), .28, WHITE, 4)
        # Open speaker frame beside the display.
        m.box(26, s*135, 37, 24, 1.4, 8.6, "3b4145")
        for x in (14, 20, 26, 32, 38):
            for y in (133.6, 140) if m.detail else (140,):
                m.box(x, s*y, 36.7, .45, .45, 10.6, WHITE, bottom=False)
        for y in (133.6, 140):
            if m.detail or y > 135: m.box(26, s*y, 46.8, 24.5, .5, .5, WHITE)
        # Concourse columns in the plane of the upper floor edge.
        for j in range(0, 10, 1 if m.detail else 3):
            x = -49+j*10.7
            m.box(x, s*142.8, 0 if s < 0 else -.2, .7, .7, 32.2, WHITE, bottom=False, top=False)
    # The continuous south ramp doubles back between adjacent sloping runs.
    def run(y0, y1, z0, z1):
        a, b, c, d = (-47, y0), (47, y0), (47, y1), (-47, y1)
        pts = [(*a, z0), (*b, z1), (*c, z1), (*d, z0)]
        m.quad(*pts, CONCRETE)
        m.quad(*[(x, y, z-.6) for x, y, z in pts[::-1]], "adb0ad")
        for (p, q) in ((0, 1), (2, 3)):
            u, v = pts[p], pts[q]
            m.quad((*u[:2], u[2]-.6), (*v[:2], v[2]-.6), (*v[:2], v[2]+1), (*u[:2], u[2]+1), WHITE)
            m.quad((*v[:2], v[2]-.6), (*u[:2], u[2]-.6), (*u[:2], u[2]+1), (*v[:2], v[2]+1), WHITE)
    for k in range(4):
        run(-158, -152.3, 10.4+7.05*k, 7.7+7.05*k)
        run(-151.7, -146, 10.4+7.05*k, 14.75+7.05*k if k < 3 else 32.4)
    for j in range(0, 11, 1 if m.detail else 2):
        for y in (-158.2, -145.7) if m.detail else (-158.2,):
            m.box(-48+j*9.6, y, -.7, .55, .55, 39.1, WHITE, bottom=False)
    # Escalator and stair stacks at the rear corners.
    for x, y, length, depth in ((65, 135.5, 14, 7), (94.5, 114.5, 23, 10), (81, -127.5, 21, 10)):
        s = 1 if y > 0 else -1
        angle = -.753*s
        w = m.wall((x-length/2*.73, y+length/2*.684*s), (x+length/2*.73, y-length/2*.684*s))
        for z in (4, 11.05, 18.2, 25.3, 32.4):
            m.box(x, y, z-.5, length, depth, .5, WHITE, angle)
        for z in (4, 11.05, 18.2, 25.3):
            for side in (-1, 1):
                p, q = w.xy(1.5, side*depth*.36), w.xy(length-1.5, side*depth*.36)
                if side < 0:
                    p, q = q, p
                if m.detail: m.beam((*p, z+.2), (*q, z+7), .6, FRAME, 4)
        for u in (.4, length/2, length-.4) if m.detail else (.4, length-.4):
            for side in (-1, 1):
                m.box(*w.xy(u, side*(depth/2-.4)), -.2, .65, .65, 36.6, WHITE, angle, bottom=False)


def plazas(m):
    """Broad public stairs rise from surrounding ground to the main concourse."""
    deck = pavers("cbc5b9")
    m.box(-107, 0, 10.35, 8, 187, .7, WHITE, top=deck)
    for s in (-1, 1):
        def turn(points):
            return points if s > 0 else [(x, -y) for x, y in points[::-1]]
        plan = [(-110.5, 93.5), (-110.5, 84), (-92, 84), (-90, 89), (-67.3, 83),
                (-57, 75), (-33, 93.5), (-38.5, 109), (-45.9, 126.9), (-48, 127), (-50, 146.5), (-55, 146.5),
                (-55, 126), (-58.2, 123.8), (-84.7, 96.5), (-88, 93.5)]
        m.prism(turn(plan), 10.3, 11.05, WHITE, cap=deck)
        # A closed support below the stair landing leaves the terrace edge open.
        m.prism(turn([(-84.7, 96.3), (-67.3, 83.3), (-57, 75.6), (-33.5, 94), (-48, 127),
                      (-54.5, 126), (-58.2, 123.6)]), .3, 10.3, "a5a8a5", cap=False)
        hi = [(-84.7, 96.5), (-58.2, 123.8)]
        lo = [(-105.3, 115), (-77.8, 144.5)]
        count = 18 if m.detail else 1
        for i in range(count):
            a, b = [along(p, q, i/count) for p, q in zip(hi, lo)]
            c, d = [along(p, q, (i+1)/count) for p, q in zip(hi, lo)]
            top, low = 11.05-7*i/count, 11.05-7*(i+1)/count
            faces = [((*b, top), (*a, top), (*c, low), (*d, low), "cfcac0")]
            if m.detail:
                faces = [((*b, top), (*a, top), (*c, top), (*d, top), "d6d1c7"),
                         ((*d, top), (*c, top), (*c, low), (*d, low), "a9a59d")]
            for *pts, tint in faces:
                if s < 0:
                    pts = [(x, -y, z) for x, y, z in pts[::-1]]
                m.quad(*pts, tint)
        # Two solid flank walls and three handrail lines.
        for p, q in zip(hi, lo):
            pts = [(p[0], s*p[1], 3.4), (q[0], s*q[1], 3.4), (q[0], s*q[1], 4.9), (p[0], s*p[1], 12)]
            m.quad(*pts, WHITE); m.quad(*pts[::-1], WHITE)
        for t in (.22, .78) if m.detail else ():
            p, q = along(*hi, t), along(*lo, t)
            m.beam((p[0], s*p[1], 12), (q[0], s*q[1], 5), .12, FRAME, 3)
        # A sloping escalator canopy divides the stair into two flights.
        c = [(-72.9, 104.6), (-65.2, 113), (-81.9, 128.5), (-89.3, 119.9)]
        z = [15.6, 15.6, 11.2, 11.2]
        roof = [(x, s*y, h) for (x, y), h in zip(c, z)]
        if s < 0:
            roof = roof[::-1]
        m.quad(*roof, FRAME)
        m.quad(*[(x, y, h-.45) for x, y, h in roof[::-1]], SHADE)
        for p, q in edges(roof):
            m.quad((p[0], p[1], p[2]-.45), (q[0], q[1], q[2]-.45), q, p, WHITE)
        for x, y, h in roof:
            m.box(x, y, h-7.6, .4, .4, 7.2, WHITE, bottom=False)
        # Small, unlettered service pavilion on the upper landing.
        m.prism(turn([(-63.9, 95.9), (-58.2, 92), (-51.1, 100.3), (-56.9, 104.2)]),
                11.05, 14.5, RED, cap="d9dad7")


def build(m):
    field(m)
    bowl(m)
    tower(m)
    ends(m)
    plazas(m)
