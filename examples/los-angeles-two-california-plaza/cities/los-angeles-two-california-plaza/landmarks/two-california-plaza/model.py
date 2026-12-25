"""Two California Plaza. Three offset glass slabs step down toward Fourth Street."""
from math import cos, pi, sin
from art import (ashlar, circle, curtain, edges, glass, metal, pavers, rectangle,
                 warm, washed)

# Survey outline in metres. X runs southeast along the long faces, Y northeast.
# Each slab slides past the last, leaving the same notch at both ends.
NORTH = (-14.7, 11.7, 15, 90)
LOW = (14, -7.6, 14.5, -90)
MIDDLE = (13.7, -7.9, 9.5, -90)
HIGH = (13.6, -7.8, 5, -90)

BASE, LOW_TOP, MID_TOP, DECK, TOP = 15.75, 201.1, 210.3, 216.55, 220.1


def bend(x, y, r, start, n):
    return [(x+r*cos((start+90*i/n)*pi/180), y+r*sin((start+90*i/n)*pi/180))
            for i in range(n+1)]


def outline(tier, n):
    """Counterclockwise plan at one level: 0 all slabs, 1 upper two, 2 tallest."""
    tail = [(18.6, 26.7), *bend(*NORTH, n), (-29.7, -12.8)]
    if tier == 2:
        return bend(*HIGH, n)+tail
    tail = [(23.2, 21.7), (18.6, 21.7), *tail, (-24.8, -12.8), (-24.8, -17.4)]
    if tier == 1:
        return bend(*MIDDLE, n)+tail
    return bend(*LOW, n)+[(28.5, 17), (23.2, 17), *tail, (-20.3, -17.4), (-20.3, -22.1)]


def offset(ring, out):
    """Move each edge outward by its own distance and rejoin the corners."""
    lines = []
    for i, ((a, b), (c, d)) in enumerate(edges(ring)):
        k = out(i) if callable(out) else out
        length = ((c-a)**2+(d-b)**2)**.5
        nx, ny = (d-b)/length, (a-c)/length
        lines.append((nx, ny, nx*a+ny*b+k))
    result = []
    for (a, b, e), (c, d, f) in zip(lines[-1:]+lines[:-1], lines):
        det = a*d-b*c
        result.append(((e*d-b*f)/det, (a*f-e*c)/det))
    return result


FOOTPRINT = outline(0, 5)
PLACE = dict(name="Two California Plaza (2CAL)", at=[-118.251657, 34.051409], angle=-37.75,
             group="tower", detail=66, view=[0, 0, 104, 17.08, 58, -84],
             anchor=[0, 4, 224], replace=[FOOTPRINT],
             lot=dict(ground=offset(FOOTPRINT, 1.3), surface="plaza"))

BLUE = curtain("5b7f98")
TEAL = curtain("3f8c88")
STONE = ashlar("cbb9a0")
TRIM = ashlar("ddcdb5")
SHADE = ashlar("a99780")
PANE = glass("33464f")
GREEN = glass("4d8580")
ROOM = warm("4b5a5e")
OFFICE = warm("86a6b9")
STEEL = metal("b9c8cf")
MULLION = metal("3d5668")
LOUVRE = metal("8b7f6c")
GRAVEL = "b3a893"
PLANT = metal("8c9596")


def in_notch(a, b):
    """The middle slab's own faces, glazed in green down to the pavement."""
    x, y = (a[0]+b[0])/2, (a[1]+b[1])/2
    return (18.7 < x < 23.3 and y > 17.1) or (x < -20.4 and y < -12.9)


SHARP = {(28.5, 17), (23.2, 17), (23.2, 21.7), (18.6, 21.7), (18.6, 26.7),
         (-29.7, -12.8), (-24.8, -12.8), (-24.8, -17.4), (-20.3, -17.4), (-20.3, -22.1)}


def offices(m, ring):
    """A few occupied rooms, the same at both scales, so the night view carries."""
    for j, w in enumerate(m.walls(ring)):
        if w.length < 20:
            continue
        bays = round(w.length/3.05)
        for floor in range(4, 49):
            for i in range(bays):
                if (floor*37+i*53+j*29+floor*i*7) % 97 < 5 and not 60 < 4.07*floor < 69:
                    w.panel(w.length*(i+.5)/bays, 4.07*floor+.5, 2.6, 2.9, OFFICE, .04)


def skin(m, ring, z, top):
    for w in m.walls(ring):
        green = in_notch(w.a, w.b)
        m.quad((*w.a, z), (*w.b, z), (*w.b, top), (*w.a, top), TEAL if green else BLUE)
        if w.length > 4.4:
            # Bright metal edges mark the square corners, not the start of a curve.
            for s, p in ((.17, w.a), (w.length-.17, w.b)):
                if p in SHARP:
                    w.panel(s, z, .34, top-z, STEEL, .06)
            if m.detail:
                bays = round(w.length/3.05)
                for i in range(1, bays):
                    w.panel(w.length*i/bays, z, .13, top-z, MULLION, .05)


def disc(m, w, s, z, r, tint, out, n):
    ring = [w.pt(s+r*cos(2*pi*i/n), z+r*sin(2*pi*i/n), out) for i in range(n)]
    for i in range(1, n-1):
        m.tri(ring[0], ring[i], ring[i+1], tint)


def base(m):
    ring = outline(0, 5)
    notch = [in_notch(a, b) for a, b in edges(ring)]
    plinth = offset(ring, lambda i: 0 if notch[i] else .5)
    m.cap(plinth, BASE, TRIM)
    count = 0
    for w, green in zip(m.walls(plinth), notch):
        if green:
            m.quad((*w.a, 0), (*w.b, 0), (*w.b, BASE), (*w.a, BASE), TEAL)
            continue
        m.quad((*w.a, 0), (*w.b, 0), (*w.b, BASE), (*w.a, BASE), STONE)
        bays = max(1, round(w.length/4.85))
        step = w.length/bays
        for i in range(bays):
            s = (i+.5)*step
            count += 1
            # Ground colonnade, round windows, then a square attic course.
            w.panel(s, .1, 3.35, 6.1, ROOM if count % 5 in (1, 3) else PANE, .05)
            disc(m, w, s, 9.15, 1.98, GREEN, .07, 20 if m.detail else 10)
            disc(m, w, s, 9.15, 1.45, ROOM if count*5 % 13 < 3 else PANE, .1,
                 16 if m.detail else 8)
            w.panel(s, 12.05, 3.3, 2.35, ROOM if count*7 % 11 < 3 else PANE, .05)
            if m.detail:
                w.panel(s, 8.7, 4.4, .9, GREEN, .05)
                for t in (-1, 1):
                    w.panel(s+t, 7.45, .1, 3.4, STEEL, .12)
                w.panel(s, 4.4, 3.35, .16, STEEL, .09)
                w.panel(s, .1, .12, 6.1, STEEL, .09)
                w.panel(s, 12.05, .12, 2.35, STEEL, .09)
                w.panel(s, 11.7, 3.7, .24, TRIM, .09)
        if m.detail:
            w.panel(w.length/2, 6.45, w.length, .3, SHADE, .1)
            w.panel(w.length/2, 11.3, w.length, .18, SHADE, .09)
        w.panel(w.length/2, 14.95, w.length, .8, TRIM, .12)
        if w.length > 20:
            for t in (.2, .5, .8):
                m.light(*w.xy(w.length*t, 1.2), 3, 6.5, "ffd59a")


def terrace(m, tier, deck, top, width):
    """Roof with a pale coping and a sunken deck behind the glass."""
    n = 10 if m.detail else 5
    ring = outline(tier, n)
    inner = offset(ring, -width)
    m.cap(ring, top, STEEL, [inner])
    m.sides(inner[::-1], deck, inner[::-1], top, metal("8f9da3"))
    return inner


def helipad(m):
    x, y, w, d = -9.25, 5.75, 20.9, 19.3
    m.box(x, y, 217.1, w-2.4, d-2.4, 1.3, PLANT, top=False, bottom=False)
    m.box(x, y, 218.4, w, d, .95, metal("a9b6ba"), top="b7c4c8")
    red = "b5524b"
    z = 219.42
    # Marking only. The painted numeral is left out.
    for a, b, p, q in ((0, d/2-.5, w-.6, .3), (0, .5-d/2, w-.6, .3),
                       (w/2-.45, 0, .3, d-1.4), (.45-w/2, 0, .3, d-1.4)):
        m.quad(*[(*c, z) for c in rectangle(x+a, y+b, p, q)], red)
    n = 28 if m.detail else 12
    outer, inner = circle(x, y, 3.5, n), circle(x, y, 3.05, n)
    m.cap(outer, z, red, [inner])


WELL = rectangle(-9.1, 19.15, 25.2, 6.3)


def roof(m):
    inner = terrace(m, 2, DECK, TOP, 1.15)
    m.cap(inner, DECK, GRAVEL, [WELL])
    m.sides(WELL[::-1], 213.9, WELL[::-1], DECK, SHADE)
    m.cap(WELL, 213.9, "5b625f")
    for i, x in enumerate((-19.4, -16.1, -10.8, -7.5, -2.2, 1.1)):
        m.column(x, 19.15, 213.9, 1.62, 5.2, PLANT, 14 if m.detail else 8, cap="3e4645")
        if m.detail:
            m.column(x, 19.15, 219.1, .42, .16, metal("c8b569"), 8)
            m.box(x, 19.15, 219.12, 2.9, .16, .08, metal("c8b569"), i*.5)
    helipad(m)
    # Plant cabinets and the window-washing carriage, with its boom along the edge.
    m.box(8.2, 3.6, DECK, 4.2, 3.2, 2.25, "c3c4bd")
    m.box(12.3, .1, DECK, 4.4, 3.4, 2.35, "aeb3ae")
    m.box(15.4, 5.1, DECK, 2.6, 2.8, 4.8, PLANT)
    m.box(16.05, 12.6, 220.75, 1.05, 14.6, .6, STEEL)
    m.box(16.05, 18.6, DECK, .7, .7, 4.2, PLANT)
    if m.detail:
        m.box(3.6, .2, DECK, 1.8, 4.6, .9, PLANT)
        m.box(15.4, 8.9, DECK, .5, 11, .22, STEEL)


def louvres(m, ring):
    """Four vents interrupt the southeast glass at the mechanical storey."""
    for w in m.walls(ring):
        if abs(w.a[0]-28.5) < .01 and abs(w.b[0]-28.5) < .01:
            for i in range(4):
                w.panel(1.9+4.5*i, 61.6, 2.5, 5.7, LOUVRE, .1)
                if m.detail:
                    for j in range(6):
                        w.panel(1.9+4.5*i, 62.1+.88*j, 2.5, .13, "685f52", .13)


def build(m):
    n = 10 if m.detail else 5
    m.prism(offset(outline(0, 5), 1.3), -.4, .05, pavers("b9aa98"))
    base(m)
    low, mid, high = (outline(i, n) for i in range(3))
    skin(m, low, BASE, LOW_TOP)
    skin(m, mid, LOW_TOP, MID_TOP)
    skin(m, high, MID_TOP, TOP)
    offices(m, low)
    louvres(m, low)
    # The lower terraces are narrow strips beside the next slab up.
    for ring, top, inside in ((low, LOW_TOP, mid), (mid, MID_TOP, high)):
        m.cap(ring, top-.02, "c2b8a6")
        for w in m.walls(ring):
            a, b = w.a, w.b
            if any(abs(p[0]-a[0])+abs(p[1]-a[1]) < .01 for p in inside) and \
               any(abs(p[0]-b[0])+abs(p[1]-b[1]) < .01 for p in inside):
                continue
            m.quad(w.pt(0, top, 0), w.pt(w.length, top, 0),
                   w.pt(w.length, top, -.7), w.pt(0, top, -.7), STEEL)
    roof(m)
    m.edge(outline(2, n), TOP, .16, washed("bcd6e2"), 4)
