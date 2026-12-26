"""Axis Brickell North, the taller-looking half of a pair with opposed sloping roofs.

The frame has SW 11th Street on negative Y, so +X points west and -X east.
"""
from art import clear_glass, glass, lit, metal, rectangle, warm, washed

PLACE = dict(name="Axis Brickell North", at=[-80.194412954, 25.763245091], angle=182.2,
             group="attraction", view=[0, 0, 60, 18.05, 60, 128], detail=62,
             replace=[[-33.4, -12.55, 32.55, 12.55]],
             lot=dict(ground=[-34.4, -13.5, 33.6, 13.5], surface="plaza"))

WHITE = "e9ebe7"
SOFFIT = "c9cfcc"
STUCCO = "b7b8ae"
PARTITION = "939c9a"
PANE = glass("3f6268")
TEAL = glass("6fa3a4")
RAIL = clear_glass("a9cfd2")
STEEL = metal("d9dfdf")
SCREEN = "a5a9a9"
SHADOW = "4c5557"
DECK = "c4c5bf"
PLANT = metal("aeb4b3")

GRADE = 1.3                       # median classified ground, survey datum
FLOOR, ROOF = 3.0, 117.5-GRADE    # measured slab spacing and main roof
PODIUM = 22.4
CORE_E, CORE_W, CORE_Y = -31.0, 31.0, 11.15
SLAB = .3
# Survey reach of the east slab edge, by floors below the main roof.
WAVE = [(1, 32.57), (6.5, 33.52), (12.4, 32.47), (18, 33.54), (23, 32.53), (27, 33.52), (30, 32.65)]


def east(n):
    for (a, p), (b, q) in zip(WAVE, WAVE[1:]):
        if n <= b:
            return p+(q-p)*(n-a)/(b-a)
    return WAVE[-1][1]


def slope(x):
    """Top of the roof screen. It climbs 8 m from west to east."""
    return 123.98-GRADE-.1237*x


def span(m, x0, x1, y0, y1, z, h, tint, top=None, bottom=True):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, h, tint, top=top, bottom=bottom)


def core(m):
    ring = [(CORE_E, -CORE_Y), (CORE_W, -CORE_Y), (CORE_W, CORE_Y), (CORE_E, CORE_Y)]
    m.sides(ring, PODIUM, ring, ROOF, PANE)
    floors = [PODIUM]+[ROOF-FLOOR*n for n in range(30, 0, -1)]
    for j, face in enumerate(m.walls(ring)):
        long = j in (0, 2)
        n = 16 if long else 6
        bay = face.length/n
        # Solid piers run behind the slabs. Each slab cuts them into storeys.
        for i in range(n+1):
            corner = i in (0, n)
            wide = 1.0 if corner else 1.5 if i % 2 else .7
            s = min(max(i*bay, wide/2), face.length-wide/2)
            face.panel(s, PODIUM, wide, ROOF-PODIUM, STUCCO, .06)
        if m.detail:
            for i in range(n):
                face.panel((i+.5)*bay, PODIUM, .1, ROOF-PODIUM, STEEL, .09)
        # Balcony dividers between homes
        for i in ([2, 5, 8, 11, 14] if long else [3]):
            face.box(i*bay, PODIUM, .14, 1.12, ROOF-PODIUM-.1, PARTITION, .56, top=False)
        for f, z in enumerate(floors):
            for i in range(n):
                if (f*17+i*29+j*11+f*i*7) % 31 < 4:
                    side = -.25 if (f+i+j) % 2 else .25
                    face.panel((i+.5+side)*bay, z+.12, bay*.3, 2.35,
                               warm("8f9384" if (f+i) % 3 else "a0947e"), .12)


def balconies(m):
    for n in range(1, 31):
        z, e = ROOF-FLOOR*n, -east(n)
        if n == 1:
            e = -32.1
        span(m, e, 32.5, -12.5, 12.5, z-SLAB, SLAB, WHITE, top=SOFFIT, bottom=m.detail)
        ring = [(e+.1, -12.4), (32.4, -12.4), (32.4, 12.4), (e+.1, 12.4)]
        for j, face in enumerate(m.walls(ring)):
            if n == 1 and j == 3:
                continue
            if m.detail:
                face.panel(face.length/2, z+.06, face.length, .94, RAIL, 0)
                face.box(face.length/2, z+1.0, face.length, .07, .07, STEEL)
            else:
                face.panel(face.length/2, z+.93, face.length, .14, STEEL, 0)


def crown(m):
    # Three stepped ledges follow the rising roof on both long faces.
    span(m, -32.0, 32.5, -12.5, 12.5, ROOF-SLAB, SLAB, WHITE, top=DECK, bottom=m.detail)
    for x1, z in ((26.0, ROOF+FLOOR), (1.6, ROOF+2*FLOOR)):
        for s in (-1, 1):
            span(m, -31.9, x1, *sorted((s*11.35, s*12.5)), z-SLAB, SLAB, WHITE)
    # Thick sloping screen: glass outside, white coping and inner face.
    xe, xw, yo, yi = -32.0, 31.4, 11.4, 10.1
    ie, iw = xe+1.2, xw-1.2
    outer = [(xe, -yo), (xw, -yo), (xw, yo), (xe, yo)]
    inner = [(ie, -yi), (iw, -yi), (iw, yi), (ie, yi)]
    top = lambda p: (*p, slope(p[0]))
    for i in range(4):
        a, b, c, d = outer[i], outer[(i+1) % 4], inner[(i+1) % 4], inner[i]
        m.quad((*a, ROOF), (*b, ROOF), top(b), top(a), TEAL)
        m.quad(top(a), top(b), top(c), top(d), WHITE)
        m.quad((*c, ROOF), (*d, ROOF), top(d), top(c), SOFFIT)
    # White band below the coping keeps the slope legible from the street.
    for y in (-yo-.05, yo+.05):
        a, b = ((xe, y), (xw, y)) if y < 0 else ((xw, y), (xe, y))
        m.quad((*a, slope(a[0])-.42), (*b, slope(b[0])-.42), top(b), top(a), WHITE)
    # The top storeys of the east end are flush glass, without balconies.
    end = m.wall((xe, CORE_Y), (xe, -CORE_Y))
    low = ROOF-FLOOR
    span(m, xe, CORE_E, -CORE_Y, CORE_Y, low, FLOOR-SLAB, TEAL, top=False, bottom=False)
    for z in (ROOF-SLAB, ROOF+FLOOR-SLAB, ROOF+2*FLOOR-SLAB, slope(xe)-.3):
        end.panel(end.length/2, z, end.length+.4, .3, WHITE, .07)
    if m.detail:
        for i in range(1, 15):
            end.panel(end.length*i/15, low, .09, slope(xe)-low-.3, STEEL, .05)
        for y0, y1 in ((-1, 1), (1, -1)):
            face = m.wall((xe, y0*yo), (xw, y0*yo)) if y0 < 0 else m.wall((xw, yo), (xe, yo))
            for i in range(1, 28):
                s = face.length*i/28
                x = xe+s if y0 < 0 else xw-s
                face.panel(s, ROOF, .08, slope(x)-.42-ROOF, STEEL, .03)


def equipment(m):
    base = ROOF
    def unit(x0, x1, y0, y1, top, tint, cap=None):
        span(m, x0, x1, y0, y1, base, top-GRADE-base, tint, cap, False)
    # Survey boxes, given as west-positive X and north-negative Y.
    unit(5.4, 13.0, -1.3, 2.6, 124.4, STUCCO, WHITE)
    unit(-6.2, 5.4, -4.4, 2.6, 121.65, WHITE, "dcddd8")
    unit(-13.4, -6.2, -1.3, 2.6, 124.4, STUCCO, WHITE)
    unit(-19.0, -13.4, -1.0, 2.5, 121.3, PLANT)
    unit(-27.2, -22.0, -6.5, 2.4, 123.5, PLANT, "8f9896")
    unit(16.0, 25.0, -4.6, -2.2, 120.7, PLANT)
    unit(11.6, 16.0, -4.0, -2.3, 119.9, PLANT)
    unit(18.0, 23.8, .4, 1.8, 119.4, PLANT)
    unit(8.5, 14.2, 2.75, 4.1, 120.3, PLANT)
    n = 14 if m.detail else 7
    for y in (-4.9, -2.05, .8):
        m.column(-24.6, y, 123.5-GRADE, 1.22, .45, WHITE, n, cap=SHADOW)
    if m.detail:
        for x in (21.5, 12, 3.6, -4, -12.5, -21.5):
            for s in (-1, 1):
                m.beam((x, s*10.1, slope(x)-.8), (x, s*7.7, base+.1), .1, WHITE, 4)
        for y in (-7.6, 7.2):
            span(m, -20.5, 26, y-.1, y+.1, base+.55, .16, "c9ad55", bottom=False)
        for x in (18.4, 20.8, 23.2):
            m.column(x, -3.4, 120.7-GRADE, .7, .25, WHITE, 10, cap=SHADOW)
        for x in (-4.4, -1.4, 1.6):
            m.box(x, -1.9, 121.65-GRADE, 1.5, 1.9, .8, PLANT, bottom=False)
    # Small obstruction lights at the high corners
    for y in (-10.7, 10.7):
        x = -31.4
        m.column(x, y, slope(x), .1, .45, STEEL, 6)
        m.column(x, y, slope(x)+.45, .19, .28, lit("e0563f"), 6)


def base(m):
    """Only the part of the garage directly under this tower."""
    ring = rectangle(0, 0, 64.4, 24.6)
    glassline = rectangle(0, 0, 62.4, 22.6)
    m.sides(glassline, 0, glassline, 5.1, PANE)
    span(m, -32.2, 32.2, -12.3, 12.3, 5.1, PODIUM-5.1, SCREEN, top=DECK)
    for j, face in enumerate(m.walls(ring)):
        long = j in (0, 2)
        n = 8 if long else 3
        bay = face.length/n
        for i in range(n+1):
            s = min(max(i*bay, .45), face.length-.45)
            face.box(s, 0, .9, .9, 5.1, WHITE, -.45, top=False)
        for z in (7.8, 10.7, 13.4, 16.3, 19.0):
            face.panel(face.length/2, z, face.length, .5, SHADOW, .04)
        face.panel(face.length/2, 5.1, face.length, .55, WHITE, .07)
        face.panel(face.length/2, PODIUM-.55, face.length, .55, WHITE, .07)
        # White V struts, a motif shared with the garage wall next door
        r = .24
        for i in range(n):
            mid, z0, z1 = (i+.5)*bay, 5.65, PODIUM-.55
            for s in (-1, 1):
                a, b = mid+s*.05, mid+s*(bay*.36)
                q = [face.pt(a-r, z0, .1), face.pt(a+r, z0, .1), face.pt(b+r, z1, .1), face.pt(b-r, z1, .1)]
                m.quad(*q, WHITE)
        if j == 0:
            for i in (1, 3, 4, 6):
                face.panel((i+.5)*bay, .35, bay*.42, 3.1, washed("d8b98a"), -.93)
            face.box(4*bay, 3.9, 9.5, 1.0, .28, WHITE, -.4)
            for i in (2, 4, 6):
                m.light(*face.xy(i*bay, .4), 3.4, 5.5, "ffd49a")
        if m.detail:
            for i in range(n*3):
                face.panel((i+.5)*bay/3, 0, .1, 5.1, STEEL, -.95)
            face.panel(face.length/2, 3.45, face.length-2, .12, STEEL, -.94)


def build(m):
    base(m)
    core(m)
    balconies(m)
    crown(m)
    equipment(m)
