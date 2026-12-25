"""Sachs Building, 132-140 Geary Street. Local metres, see source.json.

+Y runs up the lot from Geary Street to Maiden Lane. Heights are laser returns
less 17.6 m, the ground at mid-lot.
"""
from math import cos, hypot, pi, sin
from art import Wall, ashlar, ceramic, edges, glass, metal, window

# Survey outline, squared to the lot. The step on the east side is a light court.
OUTLINE = [(-6.95, -18.45), (6.95, -18.45), (6.95, -4.4), (4.9, -4.4), (4.9, 4.6), (7.3, 4.6),
           (7.3, 18.5), (-7.05, 18.5)]
PLACE = {'name': 'Sachs Building',
         'at': [-122.4057488, 37.7879403],
         'angle': 9.516,
         'group': 'building',
         'view': [0, -6, 21, 19.05, 57, -42],
         'detail': 50,
         'replace': [[(-6.9, -18.9), (6.9, -18.9), (7.0, -4.05), (5.0, -4.05), (5.1, 5.4),
                      (7.25, 5.4), (7.35, 18.85), (-7.05, 18.85)]]}

MAIN = OUTLINE[:6] + [(7.3, 8.6), (-7.0, 8.6)]
REAR = [(-7.0, 8.6), (7.3, 8.6), (7.3, 18.5), (-7.05, 18.5)]
CREAM, WHITE, STONE = ashlar('efe1bd'), 'dfddd5', 'd4c7aa'
TRIM, SHADE = 'f0e5c8', 'cfcabd'
GREEN, DEEP, IRON = ceramic('6d9c83'), ceramic('36564b'), metal('2f4652')
ROOF, MEMBRANE, PALE = metal('b4b3ae'), metal('77787a'), metal('cfcfc9')
PITCH = 3.6


def inset(ring, d):
    """Offset a counterclockwise ring inward."""
    out = []
    for (px, py), (x, y), (qx, qy) in zip(ring[-1:] + ring[:-1], ring, ring[1:] + ring[:1]):
        a, b = hypot(x-px, y-py), hypot(qx-x, qy-y)
        ux, uy, vx, vy = (x-px)/a, (y-py)/a, (qx-x)/b, (qy-y)/b
        k = d/(1+ux*vx+uy*vy)
        out.append((x-k*(uy+vy), y+k*(ux+vx)))
    return out


def rooftop(m, ring, deck, top, tint, coping, width=.32):
    inner = inset(ring, width)
    m.cap(ring, top, coping, [inner])
    m.sides(inner[::-1], deck, inner[::-1], top, tint)
    m.cap(inner, deck, ROOF)


def room(wall, floor, bay):
    """The same scattered rooms are occupied at both levels of detail."""
    if (wall*23+floor*37+bay*bay*11+floor*bay*7) % 17 in (2, 7, 11):
        return window(('4c555a', '535a5c')[(floor+bay) % 2])
    return glass(('425663', '4b606b', '3d505d')[(floor*2+bay) % 3])


def sash(m, w, s, z, width, h, tint, arched=False, frame=TRIM):
    if arched:
        w.arch(s, z, width, h, tint, .05, 8 if m.detail else 4)
    else:
        w.panel(s, z, width, h, tint, .05)
    if m.detail:
        w.panel(s, z+h*.5, width, .09, frame, .09)
        w.box(s, z-.16, width+.24, .22, .16, frame, .11)


def hoop(m, w, s, z, r, thick, tint, out, n=10):
    points = [w.pt(s-r*cos(pi*i/n), z+r*sin(pi*i/n), out) for i in range(n+1)]
    m.rail(points, thick, tint, 4)


def geary(m):
    w = Wall(m, OUTLINE[0], OUTLINE[1])
    mid = w.length/2
    # Glazed green shopfront between cream piers
    w.panel(mid, -1.2, 11.4, 6.4, GREEN, .05)
    for s in (.62, w.length-.62):
        w.box(s, -1.2, 1.24, .5, 6.3, CREAM, .25)
    for i in range(3):
        s = mid+(i-1)*3.68
        w.panel(s, -.75, 3.02, 4.65, IRON, .1)
        # Shallow arched head over each bay
        a = [w.pt(s+1.51-3.02*k/6, 3.9+.55*sin(pi*k/6), .1) for k in range(7)]
        for k in range(1, 6):
            m.tri(a[0], a[k], a[k+1], IRON)
        w.panel(s, 2.75, 2.8, 1.05, glass('2c3b45'), .14)
        shown = window('5f625c') if i != 1 else glass('33424b')
        w.panel(s+(.42 if i == 0 else 0), -.35, 1.75, 2.55, shown, .14)
        if m.detail:
            for d in (-1.18, 1.18):
                if i or d > 0:
                    w.panel(s+d, -.35, .42, 2.55, glass('33424b'), .14)
            for d in (-.95, .95):
                w.box(s+d, -.7, .09, .14, 4.5, IRON, .17)
            if i < 2:
                door, width = (s-.98, .95) if i == 0 else (s, 1.6)
                w.panel(door, -.7, width, 2.8, metal('a98645'), .2)
                for d in ((0,) if i == 0 else (-.4, .4)):
                    w.panel(door+d, -.1, .55, 1.95, glass('3c4a4c'), .24)
    for i in range(4):
        x, y = w.xy(mid+(i-1.5)*3.68, .2)
        m.column(x, y, -.8, .27, 4.5, GREEN, 10 if m.detail else 5, cap=False)
        if m.detail:
            m.box(x, y, -1.1, .7, .66, 1.1, GREEN)
            m.box(x, y, 3.55, .74, .7, .3, GREEN)
            if i in (1, 2):
                w.panel(mid+(i-1.5)*3.68, 4.2, .42, .65, DEEP, .1)
    # Steel and glass canopy at the central door
    if m.detail:
        arc = [w.pt(mid-1.65*cos(pi*k/8), 2.62, .2+1.45*sin(pi*k/8)) for k in range(9)]
        high = [(x, y, 2.86) for x, y, _ in arc]
        m.rail(arc, .045, IRON, 4)
        m.rail(high, .045, IRON, 4)
        hub = w.pt(mid, 3.25, .16)
        for k in range(8):
            m.tri(hub, high[k], high[k+1], glass('526a70'))
            m.quad(arc[k], arc[k+1], high[k+1], high[k], IRON)
    else:
        w.box(mid, 2.65, 2.9, 1.2, .2, IRON, .6)
    for z, h, d in ((5.1, .34, .62), (5.44, .28, .8), (5.72, .36, .98)):
        w.box(mid, z, w.length+.1+(d-.6), d, h, CREAM, d/2)

    # Two showroom floors, square windows below round arches
    for i in range(4):
        s = (.62, mid-1.95, mid+1.95, w.length-.62)[i]
        width = 1.24 if i in (0, 3) else 1.12
        w.box(s, 6.08, width, .42, 7.1, CREAM, .21)
        if m.detail:
            w.box(s, 12.35, width*.8, .3, .55, DEEP, .52)
            w.box(s, 6.08, width+.14, .56, .35, CREAM, .28)
    for i in range(3):
        s = mid+(i-1)*3.9
        lit = i == 2
        w.panel(s, 6.45, 2.5, 2.7, window('56646a') if lit else glass('5d7a80'), .05)
        w.arch(s, 10.05, 2.5, 2.75, glass('33444f') if lit or i == 0 else window('48535a'), .05,
               14 if m.detail else 6)
        w.panel(s, 9.42, 2.2, .4, DEEP, .09)
        if m.detail:
            hoop(m, w, s, 11.55, 1.33, .09, TRIM, .08)
            w.box(s, 12.6, .5, .5, .62, DEEP, .25)
            w.panel(s, 11.5, 2.5, .09, TRIM, .1)
            w.panel(s, 10.05, .07, 2.7, TRIM, .1)
            for d in (-1.31, 1.31):
                w.box(s+d, 6.3, .12, .16, 2.95, TRIM, .08)
    w.box(mid, 13.1, w.length+.1, .5, .28, CREAM, .25)
    w.box(mid, 13.38, w.length+.3, .72, .34, CREAM, .36)

    # Five office floors. A green garland frames paired windows.
    for s in (.36, w.length-.36):
        w.box(s, 13.72, .72, .32, 18.45, CREAM, .16)
    for s in (.92, w.length-.92):
        w.box(s, 14.2, .34, .22, 17.4, DEEP, .11)
    w.box(mid, 31.6, w.length-1.5, .22, .42, DEEP, .11)
    w.box(mid, 32.02, w.length, .36, .22, CREAM, .18)
    for s in (mid-5.3, mid-1.86, mid+1.86, mid+5.3):
        x, y = w.xy(s, .12)
        m.column(x, y, 13.72, .2, 17.5, CREAM, 8 if m.detail else 4, cap=False)
        if m.detail:
            w.box(s, 30.95, .6, .52, .4, TRIM, .2)
    for floor in range(5):
        z = 14.3+floor*3.46
        for bay in range(6):
            s = mid+(bay//2-1)*3.62+(bay % 2-.5)*1.62
            sash(m, w, s, z, 1.16, 2.35, room(0, floor, bay), floor == 4)
            if m.detail and floor < 4:
                w.panel(s, z+2.75, 1.0, .3, ceramic('6b7868'), .06)
        if m.detail:
            for i in range(3):
                s = mid+(i-1)*3.62
                w.box(s, z, .3, .16, 2.5, CREAM, .08)
                if floor < 4:
                    w.box(s, z+2.5, 3.1, .14, .14, TRIM, .07)
    # Short attic windows and the great bracketed cornice
    for bay in range(6):
        s = mid+(bay//2-1)*3.62+(bay % 2-.5)*1.62
        w.panel(s, 32.45, 1.16, 1.2, room(0, 6, bay), .05)
    for s in (mid-1.81, mid+1.81):
        w.panel(s, 32.45, .4, 1.15, DEEP, .08)
    for s in (.36, w.length-.36):
        w.box(s, 32.3, .6, .7, 1.75, DEEP, .35)
    for z, h, d in ((33.8, .42, .55), (34.22, .5, 1.0), (34.72, .78, 1.38)):
        w.box(mid, z, w.length+.5*d+.75, d, h, DEEP, d/2)
    if m.detail:
        for i in range(17):
            w.box(.35+i*(w.length-.7)/16, 34.32, .24, 1.2, .38, DEEP, .6)
    # White top story with three blind lunettes
    for i in range(3):
        s = mid+(i-1)*3.95
        w.arch(s, 35.5, 3.1, 4.7, SHADE, .04, 14 if m.detail else 6)
        if m.detail:
            hoop(m, w, s, 38.65, 1.62, .13, 'f3f1ea', .08, 14)
            for d in (-1.0, 0, 1.0):
                w.arch(s+d, 36.0, .82, 3.2+(.45 if d == 0 else 0), 'b5b2a8', .08, 6)
            w.box(s, 40.1, .36, .32, .7, 'f3f1ea', .16)
    for z, h, d in ((41.35, .4, .3), (41.75, .75, .58)):
        w.box(mid, z, w.length+2*d-.1, d, h, WHITE, d/2)


def maiden(m):
    """Interpretive rear elevation. Ledges and fire escape follow laser returns."""
    w = Wall(m, OUTLINE[6], OUTLINE[7])
    bay = w.length/3
    for i in range(3):
        s = bay*(i+.5)
        w.panel(s, .5, 3.5, 3.6, IRON, .06)
        w.panel(s, .95, 3.1, 2.7, window('56595a') if i == 1 else glass('34434c'), .1)
        w.panel(s, 4.95, 3.5, 3.0, glass('435660') if i else window('505a5f'), .06)
        if m.detail:
            for d in (-.6, .6):
                w.box(s+d, .7, .08, .1, 3.1, IRON, .12)
                w.box(s+d, 4.95, .08, .1, 3.0, IRON, .08)
    for s in (.4, bay, 2*bay, w.length-.4):
        w.box(s, -1, .72, .28, 36.3, STONE, .14)
    w.box(w.length/2, 8.7, w.length+.1, .55, .5, TRIM, .27)
    for floor in range(7):
        z = 10.0+floor*PITCH
        for b in range(6):
            s = bay*(b//2+.5)+(b % 2-.5)*1.85
            sash(m, w, s, z, 1.3, 2.15, room(1, floor, b), frame=TRIM)
    w.box(w.length/2, 35.0, w.length+.2, .42, .4, TRIM, .21)
    # Fire escape on the eastern bays. Wall coordinates run west from there.
    iron = metal('4a4d4b')
    for i in range(7):
        z = 13.0+i*3.64
        if i == 6:
            z = 35.45
        w.box(4.7, z, 4.7, .95, .1, iron, .62)
        if m.detail:
            for h in (.55, 1.05):
                m.rail([w.pt(2.35, z+h, .16), w.pt(2.35, z+h, 1.08), w.pt(7.05, z+h, 1.08),
                        w.pt(7.05, z+h, .16)], .03, iron, 3)
            for k in range(6):
                s = 2.35+k*.94
                m.beam(w.pt(s, z, 1.08), w.pt(s, z+1.05, 1.08), .025, iron, 3)
            if i < 6:
                up = 3.64 if i < 5 else 35.45-z
                a, b = (3.0, 6.3) if i % 2 else (6.3, 3.0)
                for d in (.5, .95):
                    m.beam(w.pt(a, z+.1, d), w.pt(b, z+up, d), .045, iron, 3)


def sides(m):
    """Plain party walls above the neighbors, with estimated windows."""
    def field(wall, a, b, spots, rows, width=1.45, h=2.05):
        w = Wall(m, a, b)
        for row, z in enumerate(rows):
            for k, s in enumerate(spots):
                sash(m, w, s, z, width, h, room(wall, row, k), frame='f1efe8')
    field(2, MAIN[1], MAIN[2], (2.0, 4.8, 7.6, 10.4, 13.0), (25.2, 28.8, 32.2, 37.2))
    field(3, MAIN[3], MAIN[4], (1.7, 4.5, 7.3), [6.6+3.6*i for i in range(9)], 1.3, 1.9)
    field(4, REAR[1], REAR[2], (2.1, 5.0, 7.9), [18.2+3.6*i for i in range(5)])
    field(5, REAR[3], REAR[0], (2.1, 5.0, 7.9), (24.0, 27.6, 31.2))
    field(6, (-7.0, 8.6), (-6.95, -18.45), (4, 9, 14, 19, 24), (24.6, 28.2, 31.8, 37.2))


def roofscape(m):
    rooftop(m, MAIN, 41.45, 42.5, WHITE, PALE)
    # Darker roofing in front of the setback, then plant, stair and lift rooms
    m.box(.1, 6.6, 41.45, 13.3, 3.2, .06, MEMBRANE, bottom=False)
    m.box(-2.1, 2.05, 41.45, 9.2, 1.7, 1.65, PALE, bottom=False)
    m.box(-5.65, -1.9, 41.45, 1.7, 5.6, 2.2, PALE, bottom=False)
    m.box(-5.0, -9.1, 41.45, 3.2, 8.2, 3.0, WHITE, top=MEMBRANE, bottom=False)
    m.box(4.2, -10.3, 41.45, 2.8, 5.5, 3.65, WHITE, top=ROOF, bottom=False)
    # Twin glazed ridges above the center of the plan
    for x in (-1.32, 1.12):
        a, b, lo, hi = x-1.12, x+1.12, 42.25, 42.95
        teal = glass('87aaa8')
        m.box(x, -7.45, 41.45, 2.3, 9.1, .8, PALE, bottom=False)
        m.quad((a, -11.9, lo), (x, -11.9, hi), (x, -3, hi), (a, -3, lo), teal)
        m.quad((x, -11.9, hi), (b, -11.9, lo), (b, -3, lo), (x, -3, hi), teal)
        for y, p, q in ((-11.9, a, b), (-3, b, a)):
            m.tri((p, y, lo), (q, y, lo), (x, y, hi), PALE)
        if m.detail:
            for i in range(7):
                y = -11.9+i*8.9/6
                m.beam((a, y, lo+.03), (x, y, hi+.03), .045, PALE, 3)
                m.beam((x, y, hi+.03), (b, y, lo+.03), .045, PALE, 3)
    if m.detail:
        for x, y in ((-4.7, -14.8), (-4.7, -16.6), (1.0, -14.0), (2.6, -15.1), (3.3, -13.9)):
            m.box(x, y, 41.45, 1.05, .95, .9, metal('a5aaaa'), bottom=False)
            m.column(x, y, 42.35, .33, .12, MEMBRANE, 8)
        m.column(-.9, -1.9, 41.45, .55, 1.9, metal('a5aaaa'), 10)
    # Terraces around the smaller rear story and its two corner rooms
    rooftop(m, REAR, 35.45, 36.45, STONE, TRIM, .3)
    eave = [(-4.4, 8.6), (4.65, 8.6), (4.65, 16), (-4.4, 16)]
    m.sides(eave, 35.45, eave, 40.65, STONE)
    ridge = [(-.4, 11.8), (.65, 11.8), (.65, 12.8), (-.4, 12.8)]
    m.sides(eave, 40.65, ridge, 41.75, ROOF)
    m.cap(ridge, 41.75, ROOF)
    for a, b in ((-7.05, -3.15), (3.3, 7.3)):
        plan = [(a, 14.6), (b, 14.6), (b, 18.5), (a, 18.5)]
        m.prism(plan, 35.46, 39.1, STONE, cap=ROOF)
        m.box((a+b)/2, 16.55, 39.1, 4.1, 4.1, .3, TRIM)
        w = Wall(m, plan[2], plan[3])
        for k, s in enumerate((1.05, 2.85)):
            w.panel(s, 36.5, 1.15, 1.9, room(7, int(b), k), .05)
    w = Wall(m, eave[2], eave[3])
    w.panel(w.length/2, 36.55, 5.2, 2.5, glass('435660'), .05)
    # Light court floors, visible from above
    m.quad((4.9, -4.4, 9.15), (7.05, -4.4, 9.15), (7.05, -1.75, 9.15), (4.9, -1.75, 9.15), ROOF)
    m.quad((4.9, -1.75, 5.5), (7.15, -1.75, 5.5), (7.15, 4.6, 5.5), (4.9, 4.6, 5.5), ROOF)
    m.quad((7.05, -1.75, 5.5), (4.9, -1.75, 5.5), (4.9, -1.75, 9.15), (7.05, -1.75, 9.15), WHITE)


def build(m):
    for i, (a, b) in enumerate(edges(MAIN)):
        if i == 6:  # hidden below the terrace
            m.quad((*a, 35.45), (*b, 35.45), (*b, 42.5), (*a, 42.5), WHITE)
        elif i == 0:
            m.quad((*a, -3), (*b, -3), (*b, 34), (*a, 34), CREAM)
            m.quad((*a, 34), (*b, 34), (*b, 42.5), (*a, 42.5), WHITE)
        else:
            m.quad((*a, -3), (*b, -3), (*b, 42.5), (*a, 42.5), WHITE)
    for i, (a, b) in enumerate(edges(REAR)):
        if i:
            m.quad((*a, -3), (*b, -3), (*b, 36.45), (*a, 36.45), STONE)
    roofscape(m)
    geary(m)
    maiden(m)
    sides(m)
