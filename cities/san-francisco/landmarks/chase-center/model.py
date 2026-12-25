"""Chase Center, its two office buildings, gatehouse, plaza and retail terraces.

Local metres, turned four degrees to the street grid. The drum is a slow
spiral, so its walls are written as radius against azimuth around C.
See source.json for what was measured and what is estimated.
"""
from bisect import bisect_right
from math import cos, hypot, radians, sin
from art import circle, display, edges, glass, lit, window

PLACE = {'name': 'Chase Center',
 'at': [-122.3873731, 37.76780123],
 'angle': 4,
 'group': 'attraction',
 'order': 10,
 'view': [-20, 4, 14, 17.05, 55, -38],
 'detail': 54,
 'replace': [],
 'clear': [[-20, 20, 200, 168]]}

C = (-7.5, 2.2)
SHELL, SHADE, WHITE, ROOF = 'dfe1e0', 'c9cdce', 'eceae4', 'dcdfe0'
SOFFIT, BASE, STONE, PAVE = '94603f', '66493b', '50555b', 'd5d1c8'
GLASS = glass('4c6f88')
DARK = glass('3c5161')

# Radius of the drum at mid height, from wall returns. 313.5 is the open end.
DRUM = [(0, 81.4), (10, 81), (20, 82.5), (30, 84.4), (50, 84.6), (60, 84.2), (70, 83.5),
        (80, 82.4), (90, 81), (100, 78.8), (110, 76.6), (120, 75.1), (130, 74), (140, 73.2),
        (150, 72.7), (160, 71.6), (170, 70.9), (180, 70.8), (190, 71.3), (200, 72.2),
        (210, 72.9), (220, 73.6), (240, 73.7), (260, 73), (280, 71.6), (300, 71), (313.5, 71.2)]
# Bay-side glass, eastern roof crescent and northeast wing.
FRONT = [(313.5, 88), (322, 87.4), (330, 86), (340, 84.2), (350, 82.7), (360, 81.4), (368, 81)]
CREST = [(313.5, 90.7), (327.5, 88.9), (342, 87.2), (350.5, 86.2), (369, 84.6), (385, 85.4), (396, 85.7)]
WING = [(36, 100.2), (39.5, 100.4), (44, 99.2), (55.7, 96), (68.3, 91.8), (80, 87.6),
        (91.4, 83.8), (103, 80.4)]
RIM = [(100, 37.2), (110, 36.7), (120, 36.5), (130, 36.1), (140, 35.7), (150, 35.3),
       (160, 34.8), (190, 34.8), (210, 35.5), (230, 36), (250, 35.7), (265, 35), (313.5, 34.9)]


def table(rows):
    xs = [x for x, _ in rows]

    def at(a):
        i = min(max(bisect_right(xs, a), 1), len(xs)-1)
        (x, u), (y, v) = rows[i-1], rows[i]
        t = min(1, max(0, (a-x)/(y-x)))
        return u+(v-u)*t
    return at


drum, front, crest, wing, rim = map(table, (DRUM, FRONT, CREST, WING, RIM))


def body(a): return drum(a % 360) if not 313.5 < a < 360 else front(a)


def seam(a):
    """The lower shell edge climbs slowly clockwise round the drum."""
    return 13+3.4*(313.5-a)/213.5


def low(a): return body(a)-3.4


def steps(a, b, n): return [a+(b-a)*i/n for i in range(n+1)]


def polar(a, r): return (C[0]+r*cos(radians(a)), C[1]+r*sin(radians(a)))


def dome_edge(a):
    """The circular main roof sits off centre inside the spiral."""
    dx, dy, u, v = C[0]+3.7, C[1]-5.6, cos(radians(a)), sin(radians(a))
    b = dx*u+dy*v
    return -b+(b*b-dx*dx-dy*dy+64.3**2)**.5


def strip(m, angles, r0, z0, r1, z1, tint):
    f = [v if callable(v) else (lambda a, v=v: v) for v in (r0, z0, r1, z1)]
    p = [((*polar(a, f[0](a)), f[1](a)), (*polar(a, f[2](a)), f[3](a))) for a in angles]
    for (a, c), (b, d) in zip(p, p[1:]):
        m.quad(a, b, d, c, tint)


def noise(*k):
    v = 17
    for i in k:
        v = (v*131+i*7919+11) % 100003
    return (v*v % 9973)/9973


def slits(m, angles, r, lo, hi, seed):
    """Short dark perforations scattered over the aluminium panels."""
    for i, a in enumerate(angles):
        for j in range(3):
            if noise(i, j, seed) < .35:
                continue
            z = lo(a)+1+(hi(a)-lo(a)-2)*(j+.7*noise(j, i, seed+3))/3
            t = (z-lo(a))/(hi(a)-lo(a))
            strip(m, [a, a+1.25], lambda q: r(q, t)+.07, z, lambda q: r(q, t)+.07, z+.2, 'a2a8ab')


def arena(m):
    south, east, north = steps(100, 313.5, 36), steps(313.5, 396, 15), steps(36, 100, 13)
    # Main shell. Two overlapping bands lean out from a recessed timber base.
    strip(m, south, lambda a: low(a)-1.5, -1.5, lambda a: low(a)-1.5, 5, BASE)
    strip(m, south, lambda a: low(a)-1.5, 5, low, 5.3, SHADE)
    strip(m, south, low, 5.3, drum, seam, SHELL)
    strip(m, south, drum, seam, lambda a: drum(a)+.75, lambda a: seam(a)+.02, SHADE)
    strip(m, south, lambda a: drum(a)+.75, seam, lambda a: drum(a)-.35, 25.8, SHELL)
    strip(m, south, lambda a: drum(a)-.35, 25.8, lambda a: drum(a)+.5, 25.85, SHADE)
    strip(m, south, lambda a: drum(a)+.5, 25.85, lambda a: drum(a)-1.2, rim, SHELL)
    strip(m, south, lambda a: drum(a)-1.2, rim, lambda a: drum(a)-1.9, rim, WHITE)
    strip(m, south[::-1], lambda a: drum(a)-1.9, 33.8, lambda a: drum(a)-1.9, rim, SHADE)
    strip(m, south, lambda a: drum(a)-1.9, 33.8, dome_edge, 33.8, 'c5c8c8')

    # Continuation of the same drum below the wing.
    strip(m, north, lambda a: low(a)-1, -1.5, lambda a: low(a), 8.5, BASE)
    strip(m, north, low, 8.5, drum, 16.4, SHELL)
    strip(m, north, drum, 16.4, lambda a: drum(a)+.6, 16.42, SHADE)
    strip(m, north, lambda a: drum(a)+.6, 16.42, lambda a: drum(a)-.3, 26.2, SHELL)

    # Wing: timber soffit, white lip, ribbon window, deep roof fascia.
    def lip(a): return max(wing(a)-3.4, drum(a))
    def pane(a): return max(wing(a)-1.5, drum(a)-.2)
    strip(m, north, lambda a: drum(a)-.4, 26.2, lip, 25.9, SOFFIT)
    strip(m, north, lip, 25.9, wing, 30, SHELL)
    strip(m, north, wing, 30, pane, 30, SHADE)
    ribbon = [a for a in north if a < 84]
    strip(m, ribbon, pane, 30, pane, 33.9, GLASS)
    strip(m, north[len(ribbon)-1:], pane, 30, pane, 33.9, SHELL)
    strip(m, north, pane, 33.9, wing, 33.9, SOFFIT)
    strip(m, north, wing, 33.9, lambda a: wing(a)-.7, 38.2, SHELL)
    strip(m, north, lambda a: wing(a)-.7, 38.2, lambda a: wing(a)-1.5, 38.2, WHITE)
    strip(m, north[::-1], lambda a: wing(a)-1.5, 36.9, lambda a: wing(a)-1.5, 38.2, SHADE)
    strip(m, north, lambda a: wing(a)-1.5, 36.9, dome_edge, 36.9, ROOF)
    # The cut end of the wing, with its lower balcony pushed further out.
    p, q = polar(36, 82), polar(36, 99.5)
    balcony = [polar(36, 84), polar(33.6, 86), polar(34.3, 100.2), polar(36, 100.2)]
    m.prism(balcony, 27.6, 30, SHELL, bottom=True)
    m.quad((*p, 25.9), (*q, 25.9), (*q, 30), (*p, 30), SHELL)
    m.quad((*p, 30), (*polar(36, 98.7), 30), (*polar(36, 98.7), 33.9), (*p, 33.9), GLASS)
    m.quad((*p, 33.9), (*q, 33.9), (*q, 38.2), (*p, 38.2), SHELL)
    m.quad((*polar(36, 64), 35.8), (*p, 35.8), (*p, 38), (*polar(36, 64), 36.9), SHADE)
    a, b = polar(100, dome_edge(100)), polar(100, 79)
    m.quad((*b, 33.8), (*a, 33.8), (*a, 36.9), (*b, 36.9), SHADE)

    # Close the thin west end where the wing meets the drum.
    for lo, z, hi, w in ((lip(100), 25.9, wing(100), 30), (pane(100), 30, pane(100), 33.9), (wing(100), 33.9, wing(100)-.7, 38.2)):
        m.quad((*polar(100, lo), z), (*polar(100, 76), z), (*polar(100, 76), w), (*polar(100, hi), w), SHELL)

    # Bay-side entrance: tall leaning glass, doors below, white drum northward.
    bay, bank = [a for a in east if a < 370], [a for a in east if a > 366]
    strip(m, bay, lambda a: front(a)-4.6, -1.5, lambda a: front(a)-4.6, 5.6, DARK)
    strip(m, bay, lambda a: front(a)-4.6, 5.6, lambda a: front(a)-2.4, 5.6, SHADE)
    strip(m, bay, lambda a: front(a)-2.4, 5.6, lambda a: front(a)-2.1, 7, SHADE)
    strip(m, bay, lambda a: front(a)-2.1, 7, front, 26.4, GLASS)
    strip(m, bay, front, 26.4, 73, 26.4, 'b7b3aa')
    strip(m, bank, lambda a: low(a)-1, -1.5, low, 8.5, BASE)
    strip(m, bank, low, 8.5, body, 16.4, SHELL)
    strip(m, bank, body, 16.4, lambda a: body(a)+.6, 16.42, SHADE)
    strip(m, bank, lambda a: body(a)+.6, 16.42, body, 26.4, SHELL)
    # The terrace narrows to nothing as the crescent sinks onto the drum.
    under = table([(313.5, 32), (335, 30.8), (352, 28.4), (368, 26.4), (396, 26.4)])
    strip(m, bay, 74, 26.4, 74, under, SHELL)
    strip(m, east, 74, under, lambda a: crest(a)-.4, under, SOFFIT)
    strip(m, east, lambda a: crest(a)-.4, under, crest, 37.1, SHELL)
    strip(m, east, crest, 37.1, lambda a: crest(a)-.9, 37.1, WHITE)
    strip(m, east[::-1], lambda a: crest(a)-.9, 35.9, lambda a: crest(a)-.9, 37.1, SHADE)
    strip(m, east, lambda a: crest(a)-.9, 35.9, dome_edge, 35.9, ROOF)
    # Radial end of the glass and of the roof above.
    s = 313.5
    i, o0, o1 = polar(s, 66), polar(s, 85.9), polar(s, 88)
    m.quad((*i, -1.5), (*polar(s, 83.4), -1.5), (*polar(s, 83.4), 7), (*i, 7), DARK)
    m.quad((*i, 7), (*o0, 7), (*o1, 26.4), (*i, 26.4), GLASS)
    m.quad((*polar(s, 63), 32), (*polar(s, 90.3), 32), (*polar(s, 90.7), 37.1), (*polar(s, 63), 37.1), SHELL)
    m.quad((*polar(s, 66), 26.4), (*polar(s, 74), 26.4), (*polar(s, 74), 32), (*polar(s, 66), 32), SHELL)
    for a in (317, 325, 333, 341, 349):
        m.column(*polar(a, front(a)-2.8), 26.4, .55, under(a)-26.4, SHADE, 5, cap=False)

    # Main roof, a shallow dome of pale membrane.
    turn = steps(0, 360, 48)
    strip(m, turn, dome_edge, 33.8, dome_edge, 37.7, SHADE)
    def ring(k): return lambda a: dome_edge(a)*k
    for (k, z), (l, w) in zip([(1, 37.7), (.82, 38.9), (.55, 40.1)],
                              [(.82, 38.9), (.55, 40.1), (.28, 40.8)]):
        strip(m, turn if k > .8 else turn[::2], ring(k), z, ring(l), w, ROOF)
    m.cap([polar(a, ring(.28)(a)) for a in turn[:-1:2]], 40.8, ROOF)
    # Rooftop maintenance cranes and plant, clear of the public faces.
    for a, r, z, w, d in ((316.5, 76, 35.9, 6, 3), (40, 90, 36.9, 6, 3.4), (95, 72, 36.9, 8, 5), (8, 72, 35.9, 5, 2.4)):
        x, y = polar(a, r)
        m.box(x, y, z, w, d, 1.7, 'a4aaad', radians(a+90), bottom=False)
    m.beam((*polar(316.5, 76), 37.4), (*polar(315.5, 83), 39.3), .3, 'a4aaad', 4)

    # Plaza lobby: glass rises toward the video screen and ends on a slant.
    lobby = steps(122, 184, 12)
    crown = table([(122, 9), (135, 16.5), (150, 22), (168, 25), (184, 26)])
    strip(m, lobby, lambda a: drum(a)+1.4, 3, lambda a: drum(a)+1.4, 7.2, DARK)
    strip(m, lobby, lambda a: drum(a)+1.4, 7.2, lambda a: drum(a)+2.8, 7.2, SHADE)
    strip(m, lobby, lambda a: drum(a)+2.8, 7.2, lambda a: drum(a)+2.4, 8.2, WHITE)
    strip(m, lobby, lambda a: drum(a)+1.2, 8.2, lambda a: drum(a)+1.2, crown, DARK)
    strip(m, lobby, lambda a: drum(a)+1.2, crown, lambda a: drum(a)-1, crown, SHADE)
    e, f = polar(184, 69), polar(184, 72)
    m.quad((*e, 3), (*e, 26), (*f, 26), (*f, 3), SHADE)
    # The screen measures about 20.7 by 11.6 m. No lettering or artwork.
    m.box(-80.6, 11.7, 7.6, 3.2, 23.2, 13.6, WHITE, .06)
    c, s = cos(.06), sin(.06)
    def face(u, z): return (-80.6-1.68*c-u*s, 11.7-1.68*s+u*c, z)
    m.quad(face(10.3, 8.7), face(-10.3, 8.7), face(-10.3, 20.2), face(10.3, 20.2), display('35516e'))

    # Two white light lines follow the shell seams at night. A few lit bays
    # stay in the same places at both levels of detail.
    lines = steps(128, 236, 18)
    strip(m, lines, lambda a: drum(a)+.62, 25.9, lambda a: drum(a)+.6, 26.2, lit('dfe8f5'))
    strip(m, steps(186, 262, 13), lambda a: drum(a)+.84, seam, lambda a: drum(a)+.82, lambda a: seam(a)+.26, lit('dfe8f5'))
    for a in (315, 318.5, 324, 327.5, 336, 341, 348, 353):
        strip(m, [a, a+1.9], lambda a: front(a)-4.5, .4, lambda a: front(a)-4.5, 4.4, window('58788d'))
    for i, a in enumerate(steps(316, 357, 17)):
        for j in range(5):
            if noise(i, j, 8) > .84:
                z, w = 8.4+3.6*j, 10.8+3.6*j
                strip(m, [a, a+1.9], lambda q: front(q)-2.1+2.1*(z-7)/19.4+.1, z,
                      lambda q: front(q)-2.1+2.1*(w-7)/19.4+.1, w, window('58788d'))
    for a in (126, 132, 137, 144, 149, 153, 180):
        strip(m, [a, a+1.8], lambda a: drum(a)+1.5, 3.4, lambda a: drum(a)+1.5, 6.4, window('58788d'))
    for a, z in ((139, 10), (146, 14), (151, 9), (153, 17)):
        strip(m, [a, a+1.8], lambda a: drum(a)+1.3, z, lambda a: drum(a)+1.3, z+2.4, window('58788d'))
    for a in (44, 51.5, 55, 66, 73):
        strip(m, [a, a+1.8], lambda a: pane(a)+.1, 30.5, lambda a: pane(a)+.1, 33.3, window('58788d'))

    if m.detail:
        frame = '9fb0ba'
        for z in (10.2, 13.4, 16.6, 19.8, 23):
            strip(m, bay, lambda a: front(a)-2.1+2.1*(z-7)/19.4+.14, z,
                  lambda a: front(a)-2.1+2.1*(z-7)/19.4+.14, z+.16, frame)
        for a in steps(314.5, 367, 34):
            m.wire((*polar(a, front(a)-1.98), 7), (*polar(a, front(a)+.12), 26.4), .07, frame)
        for a in steps(123, 183, 34):
            m.wire((*polar(a, drum(a)+1.32), 8.2), (*polar(a, drum(a)+1.32), crown(a)), .06, '75838d')
        for z in (12, 15.5, 19, 22.5):
            row = [a for a in lobby if crown(a) > z+.5]
            strip(m, row, lambda a: drum(a)+1.32, z, lambda a: drum(a)+1.32, z+.14, '75838d')
        for a in steps(38, 82, 26):
            m.wire((*polar(a, pane(a)+.08), 30), (*polar(a, pane(a)+.08), 33.9), .06, frame)
        # Panel joints and perforations give the white shell its fine rhythm.
        def lower(a, t): return low(a)+3.4*t
        def upper(a, t): return drum(a)+.75-1.1*t
        def top(a, t): return drum(a)+.5-1.7*t
        for a in steps(186, 312, 30):
            for f, z, w in ((lower, 5.3, seam(a)), (upper, seam(a), 25.8), (top, 25.85, rim(a))):
                m.wire((*polar(a, f(a, 0)+.04), z), (*polar(a, f(a, 1)+.04), w), .035, 'b9bec0')
        run = steps(187, 310, 40)
        slits(m, run, lower, lambda a: 5.3, seam, 1)
        slits(m, run, upper, seam, lambda a: 25.8, 2)
        slits(m, steps(104, 310, 56), top, lambda a: 25.85, rim, 3)
        slits(m, steps(315, 392, 22), lambda a, t: crest(a)-.4+.4*t, lambda a: 32, lambda a: 37.1, 4)
        slits(m, steps(39, 98, 16), lambda a, t: wing(a)-.7*t, lambda a: 33.9, lambda a: 38.2, 5)
        slits(m, steps(38, 80, 12), lambda a, t: lip(a)+(wing(a)-lip(a))*t, lambda a: 25.9, lambda a: 30, 6)
        # Facade-cleaning rails and the shallow seams of the roof.
        for r in (2.9, 4.3):
            strip(m, south, lambda a: drum(a)-r, 34.05, lambda a: drum(a)-r-.28, 34.05, '737a7e')
        for r in (2.3, 3.7):
            strip(m, east, lambda a: crest(a)-r, 36.1, lambda a: crest(a)-r-.28, 36.1, '737a7e')
        for a in range(0, 360, 15):
            for (k, z), (l, w) in zip([(1, 37.7), (.82, 38.9), (.55, 40.1)], [(.82, 38.9), (.55, 40.1), (.28, 40.8)]):
                m.wire((*polar(a, dome_edge(a)*k), z+.05), (*polar(a, dome_edge(a)*l), w+.05), .06, 'bfc5c8')


def outset(ring, d):
    """Offset a convex-ish counterclockwise outline by d metres."""
    out = []
    for (x0, y0), (x, y), (x1, y1) in zip(ring[-1:]+ring[:-1], ring, ring[1:]+ring[:1]):
        u, v = hypot(x-x0, y-y0), hypot(x1-x, y1-y)
        a, b = ((y-y0)/u, (x0-x)/u), ((y1-y)/v, (x-x1)/v)
        k = d/max(.35, 1+a[0]*b[0]+a[1]*b[1])
        out.append((x+(a[0]+b[0])*k, y+(a[1]+b[1])*k))
    return out


def storeys(m, ring, z, top, n, pane, band, seed, share):
    """Dark glazing, pale floor bands, and a scatter of occupied rooms."""
    h = (top-z)/n
    m.prism(ring, z, top, pane, 'c9cac6')
    outer = outset(ring, .28)
    for i in range(1, n+1):
        w = z+i*h
        hi = w+(.9 if i == n else .25)
        m.sides(outer, w-.75, outer, hi, band)
        if m.detail or i == n:
            for (a, b), (c, d) in zip(edges(outer), edges(ring)):
                m.quad((*a, hi), (*b, hi), (*d, hi), (*c, hi), band)
    for k, wall in enumerate(m.walls(ring)):
        bays = round(wall.length/3.1)
        if wall.length < 5:
            continue
        for b in range(bays):
            s = wall.length*(b+.5)/bays
            for i in range(n):
                if noise(b, i, seed+k) > 1-share:
                    wall.panel(s, z+i*h+.4, 2.1, h-1.4, window('566b78' if (b+i) % 3 else '7d8f9a'), .06)
            if m.detail and b:
                wall.panel(wall.length*b/bays, z, .34, top-z, band, .2)


def offices(m):
    bronze, pale = '6d5b50', 'c3c6c5'
    # Six-storey podiums carry offset five-storey towers and planted terraces.
    north = [(-135.5, 80.5), (-131.5, 59.5), (-130, 58), (-72, 58), (-68, 59.5), (-54, 74), (-54, 80),
             (-54, 82), (-57.5, 110.5), (-62.5, 115), (-66, 116), (-113, 116), (-114.6, 113.5), (-130.5, 112), (-132, 110)]
    tower = [(-107.5, 81.5), (-101, 79.7), (-55.5, 80), (-54.2, 82), (-56, 106.5), (-57.5, 110.5),
             (-62.5, 115), (-66, 116), (-113, 116), (-115, 114), (-113, 89.5), (-111.5, 85.5)]
    south = [(-142.5, -24.5), (-139.5, -32.5), (-137.5, -58), (-136, -61.5), (-132, -65.5), (-128, -67),
             (-82, -67), (-80, -65), (-64.5, -65), (-63.7, -55), (-75.5, -40), (-80, -29.5), (-82, -20.5), (-82, -8), (-134.5, -8)]
    block = [(-138, -31), (-139.5, -32.5), (-137.5, -58), (-136, -61.5), (-132, -65.5), (-128, -67),
             (-82, -67), (-81, -66), (-81.5, -47.5), (-83.5, -37.5), (-86.2, -33.7), (-90, -31.5)]
    storeys(m, north, 4.3, 26.2, 5, DARK, pale, 21, .1)
    storeys(m, tower, 26.2, 48.6, 5, GLASS, pale, 47, .11)
    storeys(m, south, 4.3, 26.4, 5, DARK, bronze, 71, .1)
    storeys(m, block, 26.4, 48.8, 5, GLASS, bronze, 93, .11)
    for ring in (north, south):
        m.sides(outset(ring, -2.6), -1.5, outset(ring, -2.6), 4.3, DARK)
        m.cap(ring[::-1], 4.3, 'a4a5a2')
    for x, y in ((-84, 96), (-110, -50)):
        m.box(x, y, 48.6, 41, 21, 4, '9aa1a4', bottom=False)
        for dx in (-10.5, 7.5):
            m.box(x+dx, y+1.5, 52.6, 11, 11, 1.4, '7b8489', bottom=False)
    # Roof gardens, estimated from the overhead photograph by eye.
    for x, y, w, d, c in ((-125, 90, 6, 34, '748c55'), (-119, 91, 4, 20, 'b98a72'), (-92, 68, 46, 4, '748c55'),
                          (-88, 74, 38, 3, 'cbbfae'), (-128, -17, 6, 12, '748c55'), (-119, -18, 12, 8, 'b98a72'),
                          (-93, -17, 12, 9, '748c55')):
        m.cap([(x-w/2, y-d/2), (x+w/2, y-d/2), (x+w/2, y+d/2), (x-w/2, y+d/2)], 26.7, c)


def oval(x, y, a, b, n=28, phase=0):
    return [(x+a*u, y+b*v) for u, v in circle(0, 0, 1, n, phase)]


def grounds(m):
    # Raised plaza, met by three broad steps on the Third Street side.
    for i in range(3):
        m.prism([(-129.5+i*1.3, -9), (-64, -9), (-50, 58), (-129.5+i*1.3, 58)], -1.5, 1.2+i*.9, PAVE)
    for y, b in ((34, 5.4), (13, 8.6)):
        m.prism(oval(-100, y, 7.2, b), 2.9, 3.25, 'aaa79f', '6f8f55')
    # Gatehouse: a white, dished roof flaring over glass and terraced seats.
    ring = oval(-133, 23, 6.4, 13.6)
    m.sides(ring, -1, ring, 8.2, DARK)
    for (r, z), (s, w) in zip([(.62, 8), (.86, 9.6), (.98, 11.2)], [(.86, 9.6), (.98, 11.2), (1, 12.2)]):
        m.sides(oval(-133, 23, 10.3*r, 18.4*r), z, oval(-133, 23, 10.3*s, 18.4*s), w, WHITE)
    m.cap(oval(-133, 23, 10.3, 18.4), 12.2, WHITE)
    for i in (1, 4, 5, 11, 15, 16, 22):
        (a, b) = list(edges(oval(-133, 23, 6.46, 13.7)))[i]
        m.quad((*a, 1.2), (*b, 1.2), (*b, 4.6), (*a, 4.6), window('58788d'))
    # Terraces step up round the north side and look over the bay.
    terrace = 'b5b4ae'
    m.prism([(-53, 70), (-24, 70), (-24, 104), (-53, 104)], -1.5, 4.6, STONE, terrace)
    m.prism([(-24, 70), (0, 70), (0, 104), (-24, 104)], -1.5, 5.5, STONE, terrace)
    m.prism([(0, 70), (20, 70), (20, 104), (0, 104)], -1.5, 6.7, STONE, terrace)
    m.prism([(20, 70), (45, 54), (57, 38), (64, 20), (65, 0), (63, -17), (87.5, -17), (87.5, 116), (20, 116)], -1.5, 7.7, STONE, terrace)
    shops = [([(-51, 75), (-33, 75), (-33, 104), (-51, 104)], 12.7),
             ([(-22, 104), (-12, 104), (-11, 111), (-5, 111), (-3, 105), (-3, 94), (19, 93), (20, 116), (-22, 116)], 12.9),
             ([(38, 101), (53, 98), (56, 106), (74, 106), (84, 111), (84, 116), (32, 116)], 12.9),
             ([(75.5, 24), (86.5, 24), (86.5, 73), (75.5, 73)], 12.5)]
    for n, (ring, z) in enumerate(shops):
        m.sides(ring, -1.5, ring, z-.9, DARK)
        eave = outset(ring, .5)
        m.prism(eave, z-.9, z, '454b50', 'd3d6d5' if n < 3 else '8d9294', bottom=True)
        for k, w in enumerate(m.walls(ring)):
            count = int(w.length/4)
            for b in range(count):
                if noise(b, k, 5+n) > .8:
                    w.panel(w.length*(b+.5)/count, 8.2, 2.6, 2.9, window('58788d'), .08)
            if m.detail:
                for b in range(1, count):
                    w.panel(w.length*b/count, -.5, .3, z-.4, '454b50', .1)
    if m.detail:
        # Shopfront bays along Warriors Way and the bay-side street.
        for a, b in (((87.5, -17), (87.5, 116)), ((86, 116), (22, 116))):
            w = m.wall(a, b)
            n = round(w.length/6)
            for i in range(n):
                w.panel(w.length*(i+.5)/n, .5, 4.6, 3.6, DARK, .12)
            w.panel(w.length/2, 6.1, w.length, .5, '343a3f', .1)
        # Open trellis over the eastern terrace, balustrades and planting.
        for y in range(28, 72, 4):
            m.box(80, y, 12.55, 12.5, .3, .3, '3d4348', bottom=False)
        for a, b in (((87.3, -16.8), (87.3, 23)), ((87.3, 74), (87.3, 115)), ((68.4, -16.8), (87.3, -16.8))):
            m.wire((*a, 8.8), (*b, 8.8), .05, 'b9c9cf')
            n = 8
            for i in range(n+1):
                x, y = a[0]+(b[0]-a[0])*i/n, a[1]+(b[1]-a[1])*i/n
                m.wire((x, y, 7.7), (x, y, 8.8), .04, 'b9c9cf')
        for x, y, z in ((66, 90, 7.7), (72, 97, 7.7), (30, 96, 7.7), (-113, 47, 3), (-113, 2, 3), (-86, 50, 3), (-88, -3, 3)):
            m.tree(x, y, z, 5, 'oak')
        with m.drape():
            for i in range(17):
                m.tree(-52+i*7.2, -73.4, .16, 5.2, 'elm')
        for x, y in ((-117, 48), (-117, 0), (-88, 45), (-88, 2)):
            m.column(x, y, 3, .13, 5.4, '4a5055', 6)
            m.light(x, y, 8.5, 9, 'ffd6a0', True)


def build(m):
    arena(m)
    offices(m)
    grounds(m)
