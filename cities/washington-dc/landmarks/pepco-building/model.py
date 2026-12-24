"""999 E Street, Waddy B. Wood's limestone office block at 10th and E."""
from math import sin
from art import ashlar, brick, glass, metal, warm

PLACE = dict(
    name="999 E Street",
    at=[-77.0255027, 38.8964277],
    angle=-.25,
    group="landmark",
    detail=62,
    replace=[[0, 0, 4, 4]],
    view=[-3, -4, 14, 18.85, 54, 52],
)

# Survey outline, squared up in the building's own axes.
W, S, E, N = -29.64, -18.54, 23.43, 30.32
ARM, STEP, MID, WING = 12.55, -10.55, 17.16, 8.57
ROOF, TOP = 32.98, 33.7                  # surveyed median roof, estimated parapet

stone = ashlar("d6c8ae")
rear = brick("c6b496")
trim = "ded2ba"
shade = "b8a88c"
bronze = metal("54483b")
frame = "6e6555"
slate = "454c53"
gravel = "b3a48a"
dark = glass("4a5b66")
dim = glass("3d4c57")
room = warm("56636a")
awning = "2f3134"

SILL = {2: 5.1, 3: 9.25, 4: 12.55, 5: 15.9, 6: 19.25, 7: 22.6, 8: 25.95, 9: 29.8}


def ring(front, back=0):
    """Inset the three street-side faces and the rear faces separately."""
    w, s, e = W+front, S+front, E-front
    return [(w, s), (e, s), (e, N-back), (ARM+back, N-back), (ARM+back, MID-back),
            (STEP+back, MID-back), (STEP+back, WING-back), (w, WING-back)]


def pane(side, floor, bay):
    k = (side*37+floor*floor*11+bay*bay*7+bay*floor*5+side*bay) % 23
    return room if k < 5 else dim if k % 3 == 0 else dark


def opening(w, s, z, width, h, paint, tint=frame):
    if w.model.detail:
        w.panel(s, z-.09, width+.2, h+.18, tint, .04)
        w.panel(s, z-.24, width+.36, .15, trim, .09)
    w.panel(s, z, width, h, paint, .08)
    if w.model.detail:
        w.panel(s, z+h*.49, width, .08, tint, .12)


def shell(m, plan, z, top):
    for i, w in enumerate(m.walls(plan)):
        w.panel(w.length/2, z, w.length, top-z, stone if i in (0, 1, 7) else rear, 0)


def street(m, w, side, count, pitch, edge, portal):
    """One of the two composed fronts: single, pairs, single."""
    c = w.length/2
    pairs = [c+(j-(count-1)/2)*pitch for j in range(count)]
    ends = [c-edge, c+edge]
    for f in range(2, 9):
        for k, s in enumerate(ends):
            opening(w, s, SILL[f], 1.15, 2.05, pane(side, f, 30+k))
        if f > 2:
            for k, p in enumerate(pairs):
                for q in (-1, 1):
                    opening(w, p+q*.83, SILL[f], 1.15, 2.05, pane(side, f, 2*k+(q > 0)))
    # Giant order across the two lowest floors.
    span = count*pitch
    gaps = [c+(j-count/2)*pitch for j in range(count+1)]
    for k, p in enumerate(pairs):
        wide = pitch-1.42
        w.panel(p, .3, wide, 6.85, bronze, .05)
        if k == portal:
            w.box(p, -2, wide+.35, .7, 6.75, slate, .3)
            w.panel(p, 0, 1.9, 3.05, dim, .69)
            w.panel(p, 3.2, 1.9, .62, room, .69)
            if m.detail:
                w.panel(p, 0, .09, 3.05, bronze, .73)
                w.box(p, 4.75, wide+.6, .95, .22, "5b636a", .34)
        else:
            glow = room if (k*3+side) % 5 < 2 else dark
            for j in range(3):
                w.panel(p+(j-1)*wide*.323, .75, wide*.29, 3.35, glow, .09)
        for j in range(3):
            lit = (k*2+j+side) % 7 == 0
            w.panel(p+(j-1)*wide*.323, 4.95, wide*.29, 2.0, room if lit else dark, .09)
        # Blank canvas awnings by the corner restaurant space.
        if k != portal and (side == 7 or k < 3):
            a, b = p-wide/2-.05, p+wide/2+.05
            m.quad(w.pt(a, 2.75, 1.25), w.pt(b, 2.75, 1.25),
                   w.pt(b, 4.4, .16), w.pt(a, 4.4, .16), awning)
            for s in (a, b):
                m.tri(w.pt(s, 2.75, .1), w.pt(s, 2.75, 1.25), w.pt(s, 4.4, .16), awning)
                m.tri(w.pt(s, 2.75, .1), w.pt(s, 4.4, .16), w.pt(s, 2.75, 1.25), awning)
    for s in gaps:
        w.box(s, -2, 1.12, .5, 9.25, trim, .17)
        if m.detail:
            for j in range(4):
                w.panel(s+(j-1.5)*.25, .75, .1, 6.1, shade, .45)
    w.box(c, 7.25, span+1.5, .56, .85, stone, .2)
    w.box(c, 8.1, span+2.1, 1.05, .38, trim, .36)
    if m.detail:
        w.panel(c, 7.92, span+1.6, .18, shade, .53)
        # Stub piers and capitals between the third-floor windows.
        for s in gaps:
            w.panel(s, 8.5, .72, 2.75, trim, .1)
            for j in (-1, 1):
                w.panel(s+j*.18, 9.0, .13, 1.55, shade, .14)
            w.box(s, 10.85, .92, .3, .42, trim, .1)
        # Plain panels stand for the carved bays on the eighth floor.
        for s in gaps:
            wide = 1.25 if s in (gaps[0], gaps[-1]) else pitch-3.35
            w.panel(s, 25.75, wide, 2.45, shade, .04)
            w.panel(s, 25.87, wide-.24, 2.21, "cdbea3", .07)
            for j in range(3):
                w.panel(s+(j-1)*wide*.25, 26.1+.12*(j % 2), wide*.11, 1.65, shade, .1)
        for s in (gaps[0], gaps[-1]):
            w.box(s, 3.1, .34, .34, .8, metal("33383a"), .62)
    for s in (gaps[0], gaps[-1], c):
        m.light(*w.xy(s, 1.6), 2.6, 5.5, "ffc27a")
    # Ground-floor lattice screens in the solid corner bays.
    for s in ends:
        w.panel(s, .55, 1.15, 2.45, dim, .05)
        if m.detail:
            for j in range(3):
                w.panel(s+(j-1)*.52, .55, .1, 2.45, trim, .09)
            for j in range(5):
                w.panel(s, .55+j*.5875, 1.15, .1, trim, .11)


def bands(m, w, length, start=0):
    """Key pattern above the third floor. The lines stay legible from afar."""
    mid = start+length/2
    w.panel(mid, 11.68, length, .56, "cabb9f", .03)
    if m.detail:
        for z in (11.62, 12.2):
            w.panel(mid, z, length, .08, trim, .08)
        n = round(length/1.05)
        for j in range(n):
            s = start+(j+.5)*length/n
            w.panel(s, 12.02, .74, .09, shade, .07)
            w.panel(s-.32, 11.79, .1, .23, shade, .07)
            w.panel(s+.08, 11.79, .5, .09, shade, .07)


def pennant(m, x, y, z, h):
    m.column(x, y, z, .13, h, "efe7d6", 6, .07)
    m.column(x, y, z+h, .2, .25, metal("e4bd68"), 6)
    n = 6 if m.detail else 1
    rows = 7 if m.detail else 3
    def at(u, v):
        return (x+.1+u, y+.28*sin(u*2) if m.detail else y, z+h-.25-.1*u-v)
    for i in range(n):
        a, b = 3.3*i/n, 3.3*(i+1)/n
        for j in range(rows):
            u, v = 1.8*j/rows, 1.8*(j+1)/rows
            tint = "c9483f" if j % 2 == 0 else "f7f1e4"
            if m.detail and i < 3 and j < 4:
                tint = "3b5180"
            for q in ((at(a, v), at(b, v), at(b, u), at(a, u)),
                      (at(a, u), at(b, u), at(b, v), at(a, v))):
                m.quad(*q, tint)


def rooftop(m):
    # Long three-part penthouse behind the E Street front.
    for x, w, d, top in ((-15.6, 8.8, 5.6, 37.3), (-3, 16.4, 6.1, 37.9), (9.6, 8.8, 5.6, 37.3)):
        m.box(x, -5, ROOF, w, d, top-ROOF, rear, top=gravel, bottom=False)
        if m.detail:
            m.box(x, -5, top, w+.2, d+.2, .22, trim)
            m.box(x, -5, top+.22, w-.7, d-.7, .05, gravel, bottom=False)
            m.box(x, -5, top+.22, 1.1, 1.1, .6, "dedfd9")
            south = m.wall((x-w/2, -5-d/2), (x+w/2, -5-d/2))
            for j in range(-1, 2):
                south.panel(south.length/2+j*w*.27, ROOF+1.4, 1.3, 1.5, dim, .06)
    m.box(-3, -8.9, ROOF, 22, .55, .5, trim, bottom=False)
    # Open-topped cooling yard with its steel frame.
    x0, x1, y0, y1, top = -5, 9, -1.9, 8, 36.6
    yard = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    screen = "a2a8a5"
    m.sides(yard, ROOF, yard, top, screen)
    inside = [(x0+.3, y0+.3), (x1-.3, y0+.3), (x1-.3, y1-.3), (x0+.3, y1-.3)]
    m.sides(inside[::-1], ROOF, inside[::-1], top, "5d676c")
    m.cap(yard, top, "dfe3df", [inside[::-1]])
    m.cap(inside, ROOF+.06, "4f585e")
    for x, y in ((1.9, 4.2), (1.9, .9), (6.7, 2.7)):
        m.box(x, y, ROOF+.06, 2.9, 2.9, 2.2, "9fb0b8", bottom=False)
        m.column(x, y, ROOF+2.26, 1.15, .35, "3b464d", 10 if m.detail else 6)
        if m.detail:
            m.column(x, y, ROOF+2.61, .33, .1, "cfd6d6", 6)
            m.box(x, y, ROOF+2.66, 2.1, .16, .05, "cfd6d6", .6)
            m.box(x, y, ROOF+2.72, .16, 2.1, .05, "cfd6d6", .6)
    m.box(-2.6, 3.2, ROOF+.06, 1.4, 4.6, 1.5, "ddd8c8", bottom=False)
    if m.detail:
        for x in (-.4, 4.4):
            m.beam((x, y0+.3, top-.12), (x, y1-.3, top-.12), .11, "dfe3df", 4)
    # Stack and duct runs beside the rear light court.
    m.column(2.6, 12.6, ROOF, .55, 39.5-ROOF, "9da29f", 8)
    m.box(5.6, 12.8, ROOF, 3.4, 1.4, 1.3, "b9bcb6", bottom=False)
    m.box(7.9, 10.6, ROOF, 1.7, 2.7, 1.8, "8b6b58", bottom=False)
    if m.detail:
        m.box(10.2, 12.4, ROOF, 1.2, 1.2, 1.1, "c9ccc6", bottom=False)
        m.beam((8.2, 9.2, ROOF+.8), (9.4, 7.4, ROOF+.8), .4, "b9bcb6", 6)
    # Flue against the alley wall.
    m.box(E+.55, 18.9, 2.5, 1.35, 1.5, 32, "7b9b90", top="3a4648")
    pennant(m, (W+E)/2, S+1.7, ROOF, 11.4)


def build(m):
    low, high = ring(.35), ring(.72)
    shell(m, low, -2, 28.75)
    shell(m, high, 28.75, TOP)
    # Main cornice, wrapping the street faces and the alley return.
    m.prism(ring(.12, .06), 28.42, 28.8, trim)
    m.prism(ring(-.12, .06), 28.8, 29.26, trim, bottom=True)
    # Gravel roof inside a real parapet.
    inner = ring(1.14, .42)
    m.cap(high, TOP, trim, [inner[::-1]])
    m.sides(inner[::-1], ROOF, inner[::-1], TOP, shade)
    m.cap(inner, ROOF, gravel)

    walls, upper = m.walls(low), m.walls(high)
    south, east, west = walls[0], walls[1], walls[7]
    street(m, south, 0, 9, 4.75, 23.4, 4)
    street(m, west, 7, 3, 5.0, 9.9, 1)
    bands(m, south, south.length)
    bands(m, west, west.length)
    bands(m, east, 18)
    # An even row of single windows under the carved frieze.
    for i, n, margin in ((0, 20, 1.65), (7, 8, 1.95), (1, 12, 1.4)):
        w = upper[i]
        step = (w.length-2*margin)/n
        for k in range(n):
            opening(w, margin+(k+.5)*step, SILL[9], 1.4 if i == 1 else 1.15, 2.0, pane(i, 9, k))
        w.panel(w.length/2, 32.5, w.length, .6, "c9b99d", .04)
        if m.detail:
            w.panel(w.length/2, 32.42, w.length, .08, trim, .08)
            count = round(w.length/1.25)
            for k in range(count):
                w.panel((k+.5)*w.length/count, 32.62, .7, .34, trim, .08)
    # Secondary elevations: paired sash to the alley, broader rear openings.
    for f in range(2, 9):
        for k in range(8):
            for q in (-1, 1):
                opening(east, 3.7+k*5.95+q*1.0, SILL[f], 1.5, 2.05, pane(1, f, 2*k+(q > 0)))
    for i, n, first in ((2, 3, 2), (3, 3, 2), (4, 6, 2), (5, 2, 5), (6, 5, 5)):
        for f in range(first, 10):
            w = (upper if f == 9 else walls)[i]
            for k in range(n):
                opening(w, (k+.5)*w.length/n, SILL[f], 2.1, 2.0, pane(i, f, k))
    rooftop(m)
