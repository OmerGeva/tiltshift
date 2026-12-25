"""loanDepot park, Miami. Metres from the centre of the bowl, axes due east and north.

The roof tables are rounded readings of the USGS lidar survey (roof closed).
See source.json for what was measured and what was judged by eye.
"""
from math import cos, radians, sin
from art import glass, metal, standing_seam, warm, washed

PLACE = {'name': 'loanDepot park',
         'at': [-80.21958128, 25.77809027],
         'angle': 0,
         'group': 'attraction',
         'order': 1,
         'view': [-14, -4, 26, 17.05, 60, 38],
         'detail': 120,
         'anchor': [0, 10, 82],
         'replace': []}

CX, CY = 42, 10  # survey frame position of the local origin

# Every 10 degrees from east: rim radius, rim height, lip radius, lip height,
# then canopy height 12 m and 36 m inside the rim.
RIM = [
    (113.5, 32.5, 112, 26.5, 36.9, 47), (115.5, 32.9, 114, 26.9, 36.7, 47),
    (116.5, 32.9, 115, 27, 36.4, 47), (116.5, 33.4, 115, 27.3, 37.4, 46.5),
    (116, 33.8, 114.5, 27.6, 38, 46), (115, 34, 113.5, 27.8, 38, 45),
    (113, 34.3, 111.5, 28, 37.8, 43), (112, 34.5, 110.5, 28, 37.4, 42),
    (109.8, 34.8, 109, 28.2, 37.3, 41.5), (109.5, 35.2, 109.5, 28.4, 37.5, 41.5),
    (109.5, 35.5, 111.5, 28.4, 37.6, 41.5), (111, 35.8, 114.5, 27.4, 38.4, 42),
    (114, 36.1, 119, 27.4, 39, 44), (115.5, 36.1, 120.5, 28, 39.5, 46),
    (115, 36, 119.7, 29, 40, 47), (115.7, 35.9, 119.5, 29.6, 40, 48),
    (113.5, 35.7, 117, 29.5, 39.5, 48), (109.5, 35.3, 113.5, 28.8, 38.6, 47.5),
    (106, 34.8, 110, 27.5, 38.2, 47), (103.5, 34.2, 107.5, 26.2, 37.2, 46),
    (102, 33.3, 106, 25.2, 37.2, 45), (103.5, 32.4, 109, 25.8, 36.5, 44),
    (105.2, 31.4, 114, 25.5, 35.6, 42), (106, 30.5, 115, 25, 34, 38),
    (106, 29.9, 114.5, 24.5, 33, 36), (105, 29.7, 114.5, 23.8, 32.5, 35.5),
    (104, 29.7, 114, 23.7, 32.2, 35.5), (104, 29.8, 114, 23.8, 32.1, 35.5),
    (107.5, 29.8, 114, 23.6, 32, 35.5), (113.5, 30.1, 117, 24, 32.1, 36),
    (117, 30.6, 116.5, 24.6, 32.8, 37), (118, 30.9, 116.5, 24.9, 33.5, 39),
    (118, 31.3, 116.5, 25.3, 34.4, 42), (117.5, 31.4, 116, 25.4, 35.5, 44),
    (116.5, 31.8, 115, 25.8, 35.6, 45), (115.5, 32.1, 114, 26.1, 36.3, 46)]

# Survey y: low panel height, west crown edge, east crown edge, shoulder foot height,
# then upper panel height, west foot, east foot.
ROOF = [
    (-83, 41, -12.5, 121.5, 40, 44.5, 14, 97.5), (-77, 43.3, -13, 121, 41, 48.3, 15, 96),
    (-63, 47.2, -13.5, 120, 43, 56.4, 15.5, 94), (-45, 52.8, -15.5, 118, 45.2, 64.2, 13, 93),
    (-27, 57.2, -17.7, 116, 47, 70.6, 10.5, 91), (-9, 60.2, -19.6, 114, 48.7, 74.9, 7, 89.2),
    (9, 62, -21.5, 112, 49.8, 77.2, 4.3, 87.7), (27, 62.4, -23.5, 110.5, 50.4, 77.6, 2.2, 86),
    (45, 61.4, -25.3, 108.5, 50.6, 75.4, .8, 84), (63, 59.4, -26.8, 106.5, 50.2, 71.2, -.7, 81.3),
    (81, 56, -28.3, 104.5, 48.8, 64.5, -3, 77.5), (95, 52.5, -29.5, 102.5, 46.8, 57.4, -6, 73.5),
    (99, 51.4, -30, 102, 46, 55.1, -7.5, 72)]

WHITE = 'e4e5e1'
LEG = washed('d5dbdf')
STUCCO = 'dedfda'
SHELL = 'd3d8d9'
PANEL = 'e6e8e6'
SEAM = 'dfe3e3'
FASCIA = standing_seam('8d979d')
SOFFIT = 'c3c6c4'
DARK = '3b4348'
BLUE = glass('27455c')
PALE = glass('57788a')


def rim(a):
    """Smooth periodic reading of RIM at an angle in degrees."""
    i, t = int(a % 360//10), a % 10/10
    p = [RIM[(i+k) % 36] for k in (-1, 0, 1, 2)]
    return [(2*b+(c-a_)*t+(2*a_-5*b+4*c-d)*t*t+(3*b-a_-3*c+d)*t**3)/2 for a_, b, c, d in zip(*p)]


def at(a, r, z):
    return (r*cos(radians(a)), r*sin(radians(a)), z)


# Outer edge of the white concourse band. The two blades end in points at
# the northwest and northeast corners, over open plaza.
BLADES = [(17.5, 115, 13), (18.5, 125, 16), (25, 123.6, 16), (34, 121, 15.6), (45, 119, 15.4),
          (55, 116.5, 15.2), (65, 112.5, 15), (80, 110, 15), (90, 110.5, 15.2), (100, 112.5, 15.6),
          (111, 116.5, 16.3), (123, 128, 17), (131, 137, 17.6), (136.3, 143.5, 18),
          (138.5, 134, 17.6), (140, 119, 13)]


def band(a):
    """Outer radius and top of the white band at an angle in degrees."""
    a %= 360
    if BLADES[0][0] <= a <= BLADES[-1][0]:
        for p, q in zip(BLADES, BLADES[1:]):
            if a <= q[0]:
                t = (a-p[0])/(q[0]-p[0])
                return p[1]+t*(q[1]-p[1]), p[2]+t*(q[2]-p[2])
    r = rim(a)
    return min(r[0]+3, r[2]+.5), 12.6


def strip(m, angles, low, high, paint):
    """Panels between two (radius, height) functions of angle, facing out."""
    for a, b in zip(angles, angles[1:]):
        m.quad(at(a, *low(a)), at(b, *low(b)), at(b, *high(b)), at(a, *high(a)), paint)


def shell(m):
    turn = [i*5 for i in range(73)] if m.detail else [i*10 for i in range(37)]
    rims = {a: rim(a) for a in range(0, 361, 5)}

    def ring(a):
        return rims[a] if a in rims else rim(a)

    glazing = lambda a: min(ring(a)[0], ring(a)[2])-2.6
    # Fixed canopy, folded metal eave and soffit.
    strip(m, turn, lambda a: (ring(a)[0], ring(a)[1]), lambda a: (ring(a)[0]-12, ring(a)[4]), SHELL)
    strip(m, turn, lambda a: (ring(a)[0]-12, ring(a)[4]), lambda a: (ring(a)[0]-36, ring(a)[5]), SHELL)
    strip(m, turn, lambda a: (ring(a)[2], ring(a)[3]), lambda a: (ring(a)[0], ring(a)[1]), FASCIA)
    strip(m, turn, lambda a: (glazing(a), ring(a)[3]-.8), lambda a: (ring(a)[2], ring(a)[3]), SOFFIT)
    # The long glass wall. Paler bays in the east are the six sliding leaves.
    for a, b in zip(turn, turn[1:]):
        east = b <= 20 or a >= 340
        m.quad(at(a, glazing(a), 11), at(b, glazing(b), 11), at(b, glazing(b), ring(b)[3]-.8),
               at(a, glazing(a), ring(a)[3]-.8), PALE if east else BLUE)
    # Occupied club bays, the same ones at both scales.
    for a, z in [(68, 18), (82, 22), (96, 18), (118, 21.5), (152, 18), (161, 22), (173, 15), (186, 18.5),
                 (197, 15), (244, 15), (258, 18.5), (275, 15), (301, 18), (318, 15), (331, 18.5)]:
        r = min(glazing(a-1.2), glazing(a+1.2), glazing(a))+.3
        m.quad(at(a-1.2, r, z), at(a+1.2, r, z), at(a+1.2, r, z+2), at(a-1.2, r, z+2), warm('c99a5e'))
    # Horizontal sunshades, with heavier posts between the sliding leaves.
    count = 8 if m.detail else 3
    for k in range(count):
        t = (k+1)/(count+1)
        def fin(a, up):
            top = ring(a)[3]-.8
            return glazing(a)+.32, 12.6+t*(top-12.6)+(up-.5)*(.34 if m.detail else .6)
        strip(m, turn, lambda a: fin(a, 0), lambda a: fin(a, 1), 'c9d1d4')
    for a in (-20, -13.3, -6.7, 0, 6.7, 13.3, 20):
        r = rim(a)
        x, y, _ = at(a, min(r[0], r[2])-2.1, 0)
        m.box(x, y, 12, .8, .9, r[3]-12.4, STUCCO, radians(a), top=False, bottom=False)

    # Inclined white concourse band, thickest on the pointed northern blades.
    marks = sorted({a % 360 for a in turn} | {p[0] for p in BLADES}) + [360]
    foot = lambda a: (glazing(a)-1, 6.4) if not 17.5 < a < 140 else (max(glazing(a)-1, band(a)[0]-7), 6.4)
    strip(m, marks, foot, band, STUCCO)
    strip(m, marks, band, lambda a: (glazing(a)-.2, band(a)[1]), 'dcdeda')
    strip(m, marks, lambda a: (glazing(a)-10, 6.4), foot, SOFFIT)
    # Ribbon windows let into the band.
    def ribbon(t):
        def edge(a):
            (r, z), (s, w) = foot(a), band(a)
            return r+t*(s-r)+.22, z+t*(w-z)
        return edge
    for a, b in [(26, 50), (74, 97), (104, 129), (205, 214), (246, 290), (306, 334)]:
        n = max(1, round((b-a)/(5 if m.detail else 10)))
        strip(m, [a+(b-a)*i/n for i in range(n+1)], ribbon(.3), ribbon(.68), BLUE)
    # Recessed street level: dark slatted screens between round columns.
    strip(m, turn, lambda a: (glazing(a)-10, -1), lambda a: (glazing(a)-10, 6.4), DARK)
    for i in range(36):
        a = i*10+5
        x, y, _ = at(a, glazing(a)-3.5, 0)
        m.column(x, y, -1, 1.25, 7.4, STUCCO, 10 if m.detail else 5, cap=False)
    if m.detail:
        for i in range(120):
            a = i*3+.7
            x, y, _ = at(a, glazing(a)-9.8, 0)
            m.box(x, y, -.5, .35, .35, 6.9, '9ea5a7', radians(a), top=False, bottom=False)
    # Gates, set on the east and west plazas and the four garage corners.
    for a, w in [(0, 5), (180, 6), (52, 3), (128, 3), (232, 3), (308, 3)]:
        r = min(glazing(a-w), glazing(a), glazing(a+w))-9.2
        n = 6 if m.detail else 2
        for i in range(n):
            s, t = a-w+2*w*i/n, a-w+2*w*(i+.86)/n
            m.quad(at(s, r, -.4), at(t, r, -.4), at(t, r, 3.2), at(s, r, 3.2),
                   warm('d9ad72') if i % 2 == 0 else BLUE)
        x, y, _ = at(a, r+1.6, 0)
        m.box(x, y, 3.5, 4, 2*r*sin(radians(w)), .45, metal('d5dadb'), radians(a))


def profile(m, rows, paint, base):
    """A long roof panel lofted through (y, [(x, z), ...]) cross sections."""
    for (y, p), (v, q) in zip(rows, rows[1:]):
        for (a, b), (c, d) in zip(zip(p, p[1:]), zip(q, q[1:])):
            m.quad((a[0], y, a[1]), (b[0], y, b[1]), (d[0], v, d[1]), (c[0], v, c[1]), paint)
    for (y, p), low, south in ((rows[0], base[0], True), (rows[-1], base[1], False)):
        for a, b in zip(p, p[1:]):
            if b[0]-a[0] < .01:
                continue
            s = [(a[0], y, low), (b[0], y, low), (b[0], y, b[1]), (a[0], y, a[1])]
            m.quad(*(s if south else s[::-1]), paint)


def panels(m):
    west, east, top = [], [], []
    for y, z, w, e, f, up, p, q in ROOF:
        y, w, e, p, q = y-CY, w-CX, e-CX, p-CX, q-CX
        k = max(.6, (z-f)/1.35)
        s = max(.6, (up-z-3)/1.35)
        if -77-CY <= y <= 95-CY:
            west.append((y, [(w-k, f-6), (w-k, f), (w, z), (p+2, z)]))
            east.append((y, [(q-2, z), (e, z), (e+k, f), (e+k, f-6)]))
        top.append((y, [(p, z-.4), (p, min(z+3, up)), (p+s, up), (q-s, up), (q, min(z+3, up)), (q, z-.4)]))
    for rows in (west, east, top):
        profile(m, rows, PANEL, (37.2, 46.2))
    # Plain recessed fascia frames on the ends of all three panels.
    for rows, low, high, inset in ((west, 38.4, 42, 2), (east, 38.4, 42, 2), (top, 39, 43.6, 6)):
        for (y, p), south in ((rows[0], True), (rows[-1], False)):
            lo, hi = (low, high) if south else (low+8.9, high+(9.4 if rows is not top else 10.2))
            xs = [x for x, z in p if z > hi]
            a, b = min(xs)+inset, max(xs)-inset
            o = y-.12 if south else y+.12
            s = [(a, o, lo), (b, o, lo), (b, o, hi), (a, o, hi)]
            m.quad(*(s if south else s[::-1]), standing_seam('a9b2b7'))
    if m.detail:
        # Membrane laps follow the arch, one at each measured station.
        for rows in (west, east, top):
            for y, p in rows[1:-1]:
                for a, b in zip(p, p[1:]):
                    if abs(a[0]-b[0]) > .01:
                        m.wire((a[0], y, a[1]+.08), (b[0], y, b[1]+.08), .05, SEAM)
    # Slim masts at isolated survey returns. The crown pair sets the maximum height.
    for x, y, low, z in ((25, 23, 77, 79.6), (63, 23, 77, 80.1), (139, 17, 38, 40.6)):
        m.beam((x-CX, y-CY, low), (x-CX, y-CY, z), .16, 'b7bec0', 4)


def leg(m, x, y, foot, lean, top):
    """One flat, flared arm of a V support."""
    a = [(x+foot-1.5, y-2.6), (x+foot+1.5, y-2.6), (x+foot+1.5, y+2.6), (x+foot-1.5, y+2.6)]
    b = [(x+lean-1.7, y-4.2), (x+lean+1.7, y-4.2), (x+lean+1.7, y+4.2), (x+lean-1.7, y+4.2)]
    m.sides(a, -1, b, top, LEG)


def tracks(m):
    for y, w, x, e, z, feet in ((93.5, 13, -117.5, 111, 45.4, (-107, -74)),
                                (-73.5, 14, -102, 122, 36.3, (-93, -60))):
        y -= CY
        mid, span = (x+e)/2-CX, e-x
        # A flanged concrete beam: wide deck, narrower web and raised curbs.
        m.box(mid, y, z-1.3, span, w, 1.3, WHITE)
        m.box(mid, y, z-4.8, span-3, w-4.4, 3.5, WHITE, top=False)
        for side in (-1, 1):
            m.box(mid, y+side*(w/2-.6), z, span, 1.2, 1.5, WHITE, bottom=False)
            if m.detail:
                m.box(mid, y+side*2.7, z, span-4, .3, .35, '8b9294', bottom=False)
        for f in feet:
            leg(m, f-CX, y, -1.6, -6, z-4.6)
            leg(m, f-CX, y, 1.6, 6, z-4.6)
            m.light(f-CX, y, .4, 13, 'a9cbe8')


def ramps(m):
    """Four cantilevered ramp levels in the southwest corner."""
    arm = [(-84, -48), (-60, -48.5), (-53, -46), (-53, -41), (-66, -38.5), (-84, -38)]
    slant = [(-84, -48.4), (-60, -66), (-52, -66), (-52, -63), (-72, -48.4)]
    for ring in (arm, slant):
        ring = [(x-CX, y-CY) for x, y in ring]
        for i in range(4):
            z = 5.1+i*5.3
            m.prism(ring, z, z+(1.1 if i == 3 else .9), STUCCO, bottom=True)
            if m.detail and i < 3:
                m.edge(ring, z+2, .07, 'aeb6b8', 3)
    for x, y in [(-79, -43), (-68, -43.5), (-58, -44), (-73, -52.5), (-63, -59), (-55, -64)]:
        m.column(x-CX, y-CY, -1, .75, 22.2, STUCCO, 8 if m.detail else 4, cap=False)


def build(m):
    shell(m)
    panels(m)
    tracks(m)
    ramps(m)
