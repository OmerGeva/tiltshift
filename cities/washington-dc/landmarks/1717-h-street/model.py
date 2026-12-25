"""1717 H Street and the attached Editors Building at 1729 H Street.

One survey outline joins both addresses, so the smaller western neighbour is
drawn here too. Local axes follow the H Street frontage, which runs due east.
"""
from math import sin, cos, pi
from art import ashlar, brick, edges, glass, warm, window
from details import flag

PLACE = dict(
    name="1717 H Street NW",
    at=[-77.04058746, 38.90053428],
    angle=0,
    group="building",
    detail=62,
    replace=[[-7.4, -1.2, 8, 8]],
    view=[-5, -8, 20, 18.45, 48, 14],
)

STONE = ashlar("dcc4b1")
TRIM = "d8c2b0"
SIDE = brick("c4ae9c")
LIME = ashlar("ddd3c0")
PINK = "a07d74"
GRANITE = "85837f"
FRAME = "c3cbcd"
DARK = glass("2b4050")
VISION = glass("42657c")
ROOF = "cfd0cb"
LIT = [window("6a7480"), warm("6b6f74"), window("5f6d7a")]

# Survey outline of the larger building, counterclockwise.
WEST, EAST, SOUTH = -36.2, 36.17, -21.4
PLAN = [(WEST, SOUTH), (EAST, SOUTH), (EAST, 16.5), (30.6, 21.6),
        (-31.8, 21.45), (WEST, 17.08)]
BASE, STOREY, UPPER = 6.8, 2.95, 30.4   # floors 3 to 10 fill BASE to UPPER
DECK, PARAPET = 33.1, 34.3


def occupied(side, floor, bay):
    """Same scattered rooms at both levels of detail."""
    n = (floor*37 + bay*71 + side*53 + floor*bay*17 + bay*bay*5) % 101
    return LIT[n % 3] if n < 19 else None


def inset(ring, d):
    """Offset a convex counterclockwise ring inward."""
    lines = []
    for (x, y), (u, v) in edges(ring):
        r = ((u-x)**2 + (v-y)**2)**.5
        nx, ny = -(v-y)/r, (u-x)/r
        lines.append((nx, ny, nx*x + ny*y + d))
    out = []
    for (a, b, c), (e, f, g) in zip(lines[-1:] + lines[:-1], lines):
        k = a*f - b*e
        out.append(((c*f - b*g)/k, (a*g - c*e)/k))
    return out


def roof(m, ring, deck, top, paint, thick=.45):
    """Recessed deck behind a parapet. The caller draws the outer wall."""
    inner = inset(ring, thick)
    m.cap(ring, top, paint, holes=[inner[::-1]])
    m.sides(inner[::-1], deck, inner[::-1], top, paint)
    m.cap(inner, deck, ROOF)


def punched(m, w, side, z, step, floors, count, width, height, frame, margin=.8, skip=()):
    """Separate dark windows. Far away, a storey shares one pane per bay."""
    pitch = (w.length - 2*margin)/count
    for j in range(floors):
        for k in range(count):
            if (j, k) in skip:
                continue
            s, b = margin + pitch*(k+.5), z + j*step
            w.panel(s, b, width, height, occupied(side, j, k) or DARK, .07)
            if m.detail:
                w.panel(s, b-.12, width+.24, .12, frame, .12)
                if width > 1.5:
                    w.panel(s, b, .1, height, FRAME, .12)


def curtain_wing(m, x0, x1, side):
    """Seven modules, each a pair of wide lights and one narrow granite stack."""
    w = m.wall((x0, SOUTH), (x1, SOUTH))
    span, n = w.length, 7
    pitch = span/n
    narrow = pitch*.28
    wide = (pitch - narrow)/2
    flip = side == 0          # the narrow stacks run outward on both wings

    def at(s):
        return span - s if flip else s
    w.panel(span/2, BASE, span, UPPER-BASE, DARK, .06)
    for j in range(8):
        z = BASE + .08 + j*STOREY
        w.panel(span/2, z, span, 1.5, VISION, .10)
        for k in range(n):
            c = k*pitch + 2*wide + narrow/2
            w.panel(at(c), z+1.5, narrow, STOREY-1.5, GRANITE, .14)
            for i in range(2):
                room = occupied(side, j, 2*k+i)
                if room:
                    w.panel(at(k*pitch + (i+.5)*wide), z+.05, wide-.1, 1.4, room, .14)
        if m.detail:
            for h in (0, 1.5):
                w.panel(span/2, z+h-.04, span, .08, FRAME, .20)
            for k in range(n):
                w.panel(at(k*pitch + wide), z+2.2, 2*wide, .07, FRAME, .20)
    # Two-storey stone base with an office window over each deep shopfront.
    for k in range(n):
        c = at(k*pitch + wide)
        w.panel(c, 4.45, 2.35, 1.55, occupied(side+4, 1, k) or DARK, .07)
        w.panel(c, .25, 2.5, 2.85, occupied(side+4, 0, k) or DARK, .07)
        if m.detail:
            w.panel(c, 4.45, .14, 1.55, FRAME, .12)
            w.panel(c, 4.31, 2.6, .14, TRIM, .12)
            w.box(c, 2.75, 2.6, .28, .35, "9a9d9c", .16)
            w.panel(c, .25, .1, 2.5, FRAME, .12)
    if m.detail:
        w.panel(span/2, 3.72, span, .07, "b08f7b", .06)
        w.box(span/2, BASE-.1, span, .3, .16, FRAME, .16)
        for k in range(n):
            for s in (0, wide, 2*wide):
                w.panel(at(k*pitch+s+.04), BASE, .08, UPPER-BASE, FRAME, .24)
    # Recessed eleventh floor, round columns and a glass parapet above.
    back = m.wall((x0, SOUTH+1.25), (x1, SOUTH+1.25))
    back.panel(span/2, UPPER+.1, span, 2.0, VISION, .05)
    for k in range(n):
        for i in range(2):
            room = occupied(side+2, 10, 2*k+i)
            if room:
                back.panel(at(k*pitch+(i+.5)*wide), UPPER+.15, wide-.1, 1.85, room, .1)
        c = at(k*pitch + 2*wide + narrow/2)
        m.column(x0+c, SOUTH+.62, UPPER, .48, 2.15, STONE, 12 if m.detail else 6, cap=False)
        if m.detail:
            back.panel(at(k*pitch+wide), UPPER+.1, .16, 2.0, FRAME, .12)
    w.panel(span/2, 32.75, span, PARAPET-32.85, VISION, .06)
    if m.detail:
        for k in range(n):
            for s in (0, wide, 2*wide):
                w.panel(at(k*pitch+s+.04), 32.6, .08, PARAPET-32.6, FRAME, .11)
            w.box(at(k*pitch), PARAPET, .1, .1, .32, FRAME, -.1)


def arc(y, width, bulge, n):
    """Shallow bow from west to east, closed along the wall."""
    front = [(-width/2+width*i/n, y-bulge*sin(pi*i/n)**.7) for i in range(n+1)]
    return front + [(width/2, y+.3), (-width/2, y+.3)]


def portal(m):
    """Stone entrance bay with a raised, stepped centre."""
    y = SOUTH - .35
    # Shoulders and body share no exposed coplanar faces with the raised centre.
    for x in (-8.55, 8.55):
        m.box(x, (y+SOUTH+3.2)/2, -2, 2.9, SOUTH+3.2-y, 36.6, STONE, bottom=False)
    front = y - .2
    m.box(0, (front+SOUTH+1.4)/2, -2, 14.2, SOUTH+1.4-front, 39.2, STONE, bottom=False)
    for x in (-6.75, 6.75):
        m.box(x, SOUTH+4.5, 30, .7, 6.2, 5.7, STONE, bottom=False)
    c = m.wall((-7.1, front), (7.1, front))
    for sign in (-1, 1):
        sh = m.wall((sign*8.55-1.45, y), (sign*8.55+1.45, y))
        for j in range(10):
            z = 4.45 if j == 0 else BASE + .2 + (j-1)*STOREY
            room = occupied(7+sign, j, 2) or DARK
            sh.panel(1.45, z, 1.45, 1.55, room, .07)
            if m.detail and j:
                sh.panel(1.45, z, .1, 1.55, FRAME, .12)
            if j < 8:
                c.panel(7.1+sign*4.85, z, 2.15, 1.55, occupied(7+sign, j, 5) or DARK, .07)
                if m.detail:
                    c.panel(7.1+sign*4.85, z, .1, 1.55, FRAME, .12)
        # The last two floors read as paired tall lights below a blank panel.
        for d in (-.55, .55):
            c.panel(7.1+sign*4.85+d, 30.55, .72, 2.6, DARK, .07)
            c.panel(7.1+sign*4.85+d, 27.6, .72, 1.75, DARK, .07)
        c.panel(7.1+sign*4.85, 33.4, 2.1, 1.3, "bf9a86", .07)
    for j in range(9):
        z = 4.35 if j == 0 else BASE + .15 + (j-1)*STOREY
        c.panel(7.1, z, 5.1, 1.7, occupied(9, j, 1) or DARK, .07)
        if m.detail:
            c.box(7.1, z-.2, 5.3, .24, .18, TRIM, .12)
            for d in (-1.28, 0, 1.28):
                c.panel(7.1+d, z, .12, 1.7, FRAME, .12)
    # Open balcony under the flag, then the bowed stone balcony below it.
    c.panel(7.1, 30.6, 5.1, 4.0, glass("33434c"), .07)
    c.box(7.1, 30.45, 5.1, .16, 1.0, glass("a9c9cd"), .18)
    n = 10 if m.detail else 4
    m.prism(arc(front, 6.0, 1.5, n), 26.35, 27.35, STONE, bottom=True)
    if m.detail:
        path = [(x, v, 27.8) for x, v in arc(front, 5.8, 1.4, n)[:n+1]]
        m.rail(path, .035, "d4d9d9", 4)
        for p in path[::2]:
            m.beam((p[0], p[1], 27.3), p, .03, "d4d9d9", 4)
        for z in (3.75, *[BASE - .32 + STOREY*j for j in range(1, 8)]):
            c.panel(7.1, z, 14.2, .06, "b08f7b", .055)
        for s in (3.55, 10.65-.2):
            c.panel(s+.1, 0, .07, 36.6, "b08f7b", .05)
    # Blank bowed metal canopy, glazed doors.
    c.panel(7.1, .1, 5.2, 2.9, glass("40525b"), .07)
    m.prism(arc(front, 6.4, 1.9, n), 3.05, 4.15, "bccaca", bottom=True)
    if m.detail:
        for d in (-1.3, 0, 1.3):
            c.panel(7.1+d, .1, .12, 2.9, FRAME, .12)
        for x in (-2, 2):
            m.beam((x, front-1.2, 4.1), (x*.7, front, 6.35), .04, "a7b0b0", 4)
        m.light(0, front-1.2, 2.8, 6, "ffd9a2")
    # Terrace and dark arched trellis immediately behind the front screen.
    m.box(0, SOUTH+4.5, DECK, 12.8, 6.2, .14, "8f7d70", bottom=False)
    k = 8 if m.detail else 4
    curve = [(-4*cos(pi*i/k), 35.7+2.1*sin(pi*i/k)) for i in range(k+1)]
    y0, y1 = SOUTH+1.7, SOUTH+7.1
    for (a, h), (b, g) in zip(curve, curve[1:]):
        m.quad((a, y0, h), (b, y0, g), (b, y1, g), (a, y1, h), "555c60")
        m.quad((a, y1, h-.08), (b, y1, g-.08), (b, y0, g-.08), (a, y0, h-.08), "454b4f")
    if m.detail:
        for y2 in (y0, (y0+y1)/2, y1):
            m.rail([(a, y2, h+.05) for a, h in curve], .07, "8b9294", 4)
    for x in (-4, 4):
        m.box(x, (y0+y1)/2, DECK, .16, y1-y0, 2.6, "555c60", bottom=False)
    flag(m, 0, front+.5, 37.2, 6.2, .95)


def skylight(m, x, y, size=5.6):
    r = size/2
    m.box(x, y, DECK, size+.4, size+.4, .55, "c9cccb", bottom=False)
    base = [(x-r, y-r), (x+r, y-r), (x+r, y+r), (x-r, y+r)]
    z, peak = DECK+.57, (x, y, DECK+2.1)
    for a, b in edges(base):
        m.tri((*a, z), (*b, z), peak, glass("4d6b7d"))
        if m.detail:
            m.beam((*a, z), peak, .06, FRAME, 4)
            mid = ((a[0]+b[0])/2, (a[1]+b[1])/2, z)
            m.beam(mid, peak, .045, FRAME, 4)


def fan(m, x, y, z, r):
    m.column(x, y, z, r, .5, "9aa2a4", 14 if m.detail else 6, cap="3e474b")
    if m.detail:
        for i in range(4):
            a = pi*i/2 + .4
            m.beam((x, y, z+.56), (x+r*.85*cos(a), y+r*.85*sin(a), z+.56), .11, "c4cacb", 4)


def rooftop(m):
    # L-shaped penthouse, reserving its notch for the western skylights.
    ell = [(-21.4, -13), (20.8, -13), (20.8, 1.9), (-14.2, 1.9), (-14.2, 16),
           (-28.6, 16), (-28.6, 9.2), (-21.4, 9.2)]
    m.prism(ell, DECK, 37.5, "d9cec2", "b9ad9f")
    m.prism([(-20.8, -12.4), (20.2, -12.4), (20.2, 1.3), (-14.8, 1.3), (-14.8, 15.4),
             (-28, 15.4), (-28, 9.8), (-20.8, 9.8)], 37.5, 37.62, ROOF)
    for x in (-25.2, 24.6):
        for y in (5.4, -1.9):
            skylight(m, x, y)
    # Louvred enclosure open to the sky, with three large cooling fans.
    ring = [(-1.6, 7.2), (15, 7.2), (15, 18), (-1.6, 18)]
    m.prism(ring, DECK, 40.6, "cfc8bd", cap=False)
    inner = inset(ring, .35)
    m.cap(ring, 40.6, "d9d8d2", holes=[inner[::-1]])
    m.sides(inner[::-1], 37, inner[::-1], 40.6, "8d9292")
    m.cap(inner, 37, "4a5154")
    m.box(7.7, 13.2, 37.05, 12.6, 5.6, 1.9, "a3adb0", bottom=False)
    for x in (3.4, 7.7, 12):
        fan(m, x, 13.2, 38.95, 1.75)
    m.box(9, 2.05+2.3, DECK, 12, 1.6, .5, "aaa9a2", bottom=False)
    # Grouped square exhaust hoods and small service equipment.
    for x in (-14, 13.7):
        for i in (-1, 1):
            for j in (-1, 1):
                m.box(x+1.5*i, -1.5+1.5*j, 37.6, 2.6, 2.6, 1.1, "b7bcbc", bottom=False)
    if m.detail:
        for x, y, w, d, h in ((-7.6, -6.3, 2, 2, 1.3), (-3.4, -7.8, 2.6, 2, 1.6), (8, -6.6, 1.9, 1.9, 1.2),
                              (10, -8.8, 1.2, 1.2, .9), (17.6, -8.3, 1.2, 1.2, 1), (3.5, -9.8, 1.2, 1.2, .8),
                              (-3.3, .1, 1.5, 1.7, 1.5)):
            m.box(x, y, 37.6, w, d, h, "a5abaa", bottom=False)
        for x, y in ((-31.2, 5.4), (-31.2, -1.6), (29.6, 5.4), (29.8, -1.7)):
            m.box(x, y, DECK, 1.6, 2, 1.2, "a5abaa", bottom=False)
        for y in (5, -1.8, -6.2):
            fan(m, 32, y, DECK+.05, .8)
        m.box(-7.5, 16, DECK, 4.6, 2.2, 1.5, "a5abaa", bottom=False)
        for i in range(4):
            fan(m, -9.1+i*1.07, 16, DECK+1.5, .42)


def main_building(m):
    m.prism(PLAN, -2, UPPER, SIDE, "b9a698")
    # Pink stone returns make the street front read as a separate layer.
    for x0, x1 in ((WEST, -10), (10, EAST)):
        m.box((x0+x1)/2, SOUTH+.18, -2, x1-x0, .4, BASE+2, STONE, bottom=False)
    top = [(WEST, SOUTH+1.25), (EAST, SOUTH+1.25)] + PLAN[2:]
    m.prism(top, UPPER, 32.55, SIDE, cap=False)
    m.prism(PLAN, 32.55, PARAPET, TRIM, cap=False, bottom=True)
    roof(m, PLAN, DECK, PARAPET, TRIM)
    curtain_wing(m, WEST+.35, -10, 0)
    curtain_wing(m, 10, EAST-.35, 1)
    portal(m)
    # Alley, chamfer and service-court elevations are plain punched masonry.
    east, ne, north, nw, west = m.walls(PLAN)[1:]
    for side, w, count in ((10, east, 10), (11, ne, 2), (12, north, 16), (13, nw, 1)):
        punched(m, w, side, BASE+.3, STOREY, 9, count, 1.85, 1.5, TRIM)
    # Below the party wall's rear corner only the northern strip is exposed.
    w = m.wall(PLAN[5], (WEST, 13.1))
    punched(m, w, 14, BASE+.3, STOREY, 9, 1, 1.6, 1.5, TRIM, .5)
    if m.detail:
        for x in (-20, -11, 4, 18):
            north.box(30.6-x, .1, 4.4, .24, 3.4, "767b7b", .08)


def editors(m):
    """Ten limestone storeys. Seven-bay front, eleven bays along the alley."""
    x0, x1, y0 = -55.5, WEST-.02, SOUTH-.05
    top = 33.8
    plan = [(x0, y0), (x1, y0), (x1, 7.6), (-54.45, 7.28), (-54.56, 5.42), (-55.66, -.11)]
    m.prism(plan, -2, top, LIME, cap=False)
    m.prism([(-41, 7.4), (x1, 7.4), (x1, 13), (-41, 13.1)], -2, 31.6, LIME, "cfcac0")
    inner = [(x0+.5, y0+.5), (x1-.4, y0+.5), (x1-.4, 7.1), (-53.9, 6.8), (-54.05, 5.3), (-55.1, -.1)]
    m.cap(plan, top, LIME, holes=[inner[::-1]])
    m.sides(inner[::-1], 32.7, inner[::-1], top, LIME)
    m.cap(inner, 32.7, ROOF)
    south = m.wall((x0, y0), (x1, y0))
    alley = m.wall((-55.66, -.11), (x0, y0))
    alley2 = m.wall((-54.56, 5.42), (-55.66, -.11))
    for w, count, margin, side in ((south, 7, 1.9, 20), (alley, 8, .9, 21), (alley2, 2, .4, 22)):
        pitch = (w.length-2*margin)/count
        for k in range(count):
            s = margin+pitch*(k+.5)
            # Granite spandrels form continuous recesses between stone piers.
            w.panel(s, 7.35, 1.3, 22.1, PINK, .05)
            for j in range(8):
                z = 7.5+j*3.02 if j < 7 else 30.0
                w.panel(s, z, 1.24, 1.75 if j < 7 else 1.35, occupied(side, j, k) or DARK, .10)
                if m.detail:
                    w.panel(s, z+.85, 1.24, .07, "c8ccc9", .15)
        if m.detail:
            for k in range(count+1):
                w.box(margin+pitch*k, 7.3, pitch-1.36, .16, 22.2, LIME, .08)
        w.box(w.length/2, 6.75, w.length+.1, .5, .45, TRIM, .2)
        w.box(w.length/2, 33.35, w.length+.1, .36, .45, TRIM, .14)
    for s in (2.9, 5.4, 14, 16.5):
        south.panel(s, 1.35, 1.25, 3.0, occupied(23, 0, int(s)) or DARK, .07)
    south.box(9.65, -.3, 4.2, .4, 4.9, PINK, .16)
    south.panel(9.65, .1, 2.5, 3.4, warm("76706a"), .40)
    # The unseen rear court gets a plain, estimated window grid.
    court = m.wall((-41, 7.45), (-54.45, 7.28))
    punched(m, court, 24, 7.5, 3.02, 8, 4, 1.3, 1.6, TRIM, 1)
    # Green street awning projects above the hotel door, as in the survey bump.
    x, y = -45.65, y0-1.6
    m.box(x, y, 3.55, 7.4, 3.2, .3, "6fa79b", bottom=True)
    if m.detail:
        for dx in (-3.4, 3.4):
            m.beam((x+dx, y-1.35, 0), (x+dx, y-1.35, 3.55), .07, "6e7a78", 5)
        for s in range(1, 10):
            south.panel(9.65-1.25+s*.25, .1, .025, 3.4, "8c7a55", .44)
    # Planted front terrace and stepped lift penthouse on the eastern half.
    m.box(-52.2, -14.9, 32.72, 4.8, 9.2, .12, "77805c", bottom=False)
    m.box(-42.6, -18.8, 32.72, 9, 2.6, .12, "77805c", bottom=False)
    m.box(-42.3, -6, 32.7, 11.2, 20.8, 3.0, "ddd5c8", top=ROOF, bottom=False)
    m.box(-39.6, -3.6, 35.7, 5.4, 13, 1.7, "d6cec2", top=ROOF, bottom=False)
    m.box(-50.1, 0, 32.7, 3.8, 6.4, 2.2, "a7aaa6", top="596165", bottom=False)
    for y in (-1.4, 1.4):
        fan(m, -50.1, y, 34.92, 1)
    if m.detail:
        for y in (-6.6, -9.2, -12.2):
            m.box(-45.9, y, 35.7, 2.4, 1.6, 1, "b0b5b3", bottom=False)


def build(m):
    main_building(m)
    rooftop(m)
    editors(m)
