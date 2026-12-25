"""Marquis Residences, 1100 Biscayne Boulevard, Miami.

The plan is a skewed Z. Broad faces run almost east-west, while the ends
follow the boulevard. +X is close to east and the park, +Y close to north.
"""
from art import (clear_glass, glass, lit, metal, pavers, warm, water)


def end(y): return 12.7+.2*y          # east glass
def lip(y): return 15.4+.2*y          # balcony edge
def ladder(y): return 18.2+.208*y     # the lit frame, further out
def back(y): return -8.1+.2*y         # courtyard face
def west(y): return -28.25+.2*y       # west end


SOUTH, NORTH, JOG = -22.9, 23.4, -9.8
SPLIT, SHOULDER = -2.6, 9.4           # void side, south side of the long bar
BASE = [12.95, 15.9, 18.85, 21.8, 24.75, 27.7, 30.65, 33.6, 37.6, 41.2]
TYPICAL = [44.5+3.245*k for k in range(49)]
ROOF, PENTHOUSE, CROWN = 203.8, 212.2, 213.5
VOID = 37.9, TYPICAL[5]
LIGHTS = TYPICAL[33]                  # foot of the frame

BODY = [(-17.45, SOUTH), (end(SOUTH), SOUTH), (end(NORTH), NORTH), (-6, NORTH),
        (-6, 21.9), (-12.9, 21.9), (-12.9, 22.6), (west(22.6), 22.6),
        (west(SHOULDER), SHOULDER), (back(SHOULDER), SHOULDER), (back(JOG), JOG), (-14.95, JOG)]
SOUTH_LEG = [BODY[0], BODY[1], (end(JOG), JOG), BODY[11]]
NORTH_LEG = [(back(SPLIT), SPLIT), (end(SPLIT), SPLIT)]+BODY[2:10]
PODIUM = [(-57.8, -20.6), (-43.2, -20.6), (-43.2, SOUTH), BODY[0], BODY[11], BODY[10],
          BODY[9], BODY[8], BODY[7], (-57.1, 22.6), (-57.4, 8), (-58.1, 8)]
OUTLINE = PODIUM[:3]+[(lip(-23.6)-3, -23.6), (lip(-23.6), -23.6), (lip(24.2), 24.2), (-23.4, 24.7),
                      (-57.1, 23.7), (-57.4, 8), (-58.1, 8)]

PLACE = dict(name="Marquis Residences", at=[-80.189923447, 25.78518683], angle=1.8,
             group="attraction", view=[-6, 0, 100, 17.42, 62, -128], detail=90,
             replace=[OUTLINE])

WHITE = "e4e6e3"
SOFFIT = "cfd3d3"
SHADE = "b5bcbf"
GLASS = glass("3d5366")
DEEP = glass("2b3b48")
RAIL = clear_glass("9cc3d2")
FRAME = metal("a9b6be")
GARAGE = metal("59636a")
GREY = "a9adad"
DECK = pavers("d3cabb")
LED = lit("eaf4ff")
WARM = [warm("b7a180"), warm("a89273"), warm("c4b08d")]


def plate(m, ring, top, h, paint=WHITE, skip=None):
    """A slab with its hidden inner edge left out."""
    for i, (a, b) in enumerate(zip(ring, ring[1:]+ring[:1])):
        # The short ends are too thin to read at a distance.
        if i != skip and (m.detail or h > .5 or abs(b[1]-a[1]) > 3 or abs(b[0]-a[0]) > 5):
            m.quad((*a, top-h), (*b, top-h), (*b, top), (*a, top), paint)
    m.cap(ring, top, paint)
    if m.detail or h > .5:
        m.cap(ring[::-1], top-h, SOFFIT)


def strip(m, y0, y1, z, edge=lip, h=.34):
    ring = [(end(y0), y0), (edge(y0), y0), (edge(y1), y1), (end(y1), y1)]
    plate(m, ring, z, h, skip=3)
    if m.detail:
        w = m.wall(ring[1], ring[2])
        w.panel(w.length/2, z, w.length, 1.05, RAIL, -.08)


def bays(m, a, b, levels, seed, share=11, size=3.1, out=.04, until=ROOF):
    """Fine mullions up close. The same few rooms stay lit at any distance."""
    w = m.wall(a, b)
    n = max(1, round(w.length/size))
    step = w.length/n
    for f, z in enumerate(levels):
        top = levels[f+1] if f+1 < len(levels) else until
        for i in range(n):
            # Rooms come in twos on some floors, never as a full row.
            if ((i//2)*37+f*23+seed*41+(i//2)*f*7) % 101 < share and (i+f+seed) % 5:
                w.panel((i+.5)*step, z+.22, step-.24, top-z-.72, WARM[(i+f+seed) % 3], out)
    if m.detail:
        z0 = levels[0]
        for i in range(2*n+1):
            w.panel(min(max(i*step/2, .06), w.length-.06), z0, .11 if i % 2 else .17, until-z0, FRAME, out+.05)


def shell(m):
    """The masses, with the tall opening cut right through."""
    low, high = VOID
    for ring, z0, z1 in ((BODY, 0, low), (SOUTH_LEG, low, high), (NORTH_LEG, low, high), (BODY, high, ROOF)):
        m.sides(ring, z0, ring, z1, GLASS)
    well = [(back(JOG), JOG), (end(JOG), JOG), (end(SPLIT), SPLIT), (back(SPLIT), SPLIT)]
    m.cap(well, low, DECK)
    m.cap(well[::-1], high, WHITE)
    # The pool reaches out through the opening, above a blank panel.
    m.cap([(-7, -8.2), (11.8, -8.2), (12.5, -4.4), (-6.3, -4.4)], low+.06, water("4bb4c9"))
    panel = [(end(JOG), JOG), (lip(JOG)+.5, JOG), (lip(SPLIT)+.5, SPLIT), (end(SPLIT), SPLIT)]
    plate(m, panel, low+.4, 4.6, skip=3)
    for z in [41.2]+TYPICAL[:5]:
        for a, b in (((end(JOG), JOG), BODY[11]), (NORTH_LEG[0], NORTH_LEG[1])):
            w = m.wall(a, b)
            w.panel(w.length/2, z-.17, w.length, .34, WHITE, .06)
    m.light(3, -6.2, 40, 11, "ffe2b0")
    m.light(3, -6.2, 58, 9, "ffe2b0")


def floors(m):
    levels = BASE+TYPICAL
    faces = [(BODY[0], BODY[1]), (BODY[2], BODY[3]), (BODY[4], BODY[5]), (BODY[7], BODY[8]),
             (BODY[8], BODY[9]), (BODY[9], BODY[10]), (BODY[10], BODY[11]), (BODY[11], BODY[0])]
    for j, (a, b) in enumerate(faces):
        w = m.wall(a, b)
        for z in levels:
            if (j < 3) or z > 37:
                # The courtyard wall stops at the opening.
                if j == 5 and VOID[0] < z < VOID[1]:
                    t = m.wall(a, (back(SPLIT), SPLIT))
                    t.panel(t.length/2, z-.17, t.length, .34, WHITE, .1)
                else:
                    w.panel(w.length/2, z-.17, w.length, .34, WHITE, .1)
        # Courtyard faces start over the terrace.
        if j < 3:
            bays(m, a, b, levels, j+1, 9)
        elif j == 5:
            bays(m, a, b, TYPICAL[5:], j+1, 9)
            bays(m, a, (back(SPLIT), SPLIT), [z for z in levels if 37 < z < VOID[1]], j+1, 9, until=VOID[1])
        else:
            bays(m, a, b, [z for z in levels if z > 37], j+1, 9)
    bays(m, BODY[6], BODY[7], [z for z in levels if z > 41], 9, 11)
    # Glazing behind the park balconies.
    lower = [z for z in levels if z < VOID[0]]
    middle = [z for z in levels if VOID[0] < z < VOID[1]]
    bays(m, (end(SOUTH), SOUTH), (end(SHOULDER), SHOULDER), lower, 11, 12, until=33.4)
    bays(m, (end(SOUTH), SOUTH), (end(JOG), JOG), [37.6]+middle, 12, 13, until=VOID[1])
    bays(m, (end(SPLIT), SPLIT), (end(SHOULDER), SHOULDER), [37.6]+middle, 13, 17, until=VOID[1])
    bays(m, (end(SOUTH), SOUTH), (end(SHOULDER), SHOULDER), TYPICAL[5:46]+[TYPICAL[47]], 14, 15)
    bays(m, (end(SHOULDER), SHOULDER), (end(NORTH), NORTH), lower, 15, 7, until=37.6)
    # Two storeys to each corner bay.
    bays(m, (end(SHOULDER), SHOULDER), (end(NORTH), NORTH), [41.2]+TYPICAL[1::2], 16, 13, 3.5)


def balconies(m):
    for z in BASE:
        if z < 37:
            strip(m, -23.6, 24.2, z)
        else:
            strip(m, -23.6, JOG, z)
            strip(m, SPLIT, 24.2, z)
    for k, z in enumerate(TYPICAL):
        corner = k % 2
        if k < 46 or k == 47:
            far = SHOULDER
            if corner and z < LIGHTS-1:
                far = 24.2
            if z < VOID[1]-1:
                strip(m, -23.6, JOG, z)
                strip(m, SPLIT, far, z)
            else:
                strip(m, -23.6, far, z)
        if corner and z > LIGHTS-1:
            strip(m, SHOULDER, 22.1, z, ladder)
    # Stacks at both corners of the west wing.
    for z in [41.2]+TYPICAL:
        ring = [(-12.9, 22.6), (-12.9, 24.7), (west(24.7), 24.7), (west(22.6), 22.6)]
        plate(m, ring, z, .3, skip=3)
        ring2 = [(west(8.2), 8.2), (-16.9, 8.2), (-16.9, SHOULDER), (west(SHOULDER), SHOULDER)]
        plate(m, ring2, z, .3, skip=2)
        if m.detail:
            for a, b in ((ring[1], ring[2]), (ring2[0], ring2[1])):
                w = m.wall(a, b)
                w.panel(w.length/2, z, w.length, 1.05, RAIL, -.08)
    if m.detail:
        # Slim party walls between the terraces.
        for y, z0, z1 in ((-16.6, 12.95, ROOF), (JOG-.1, 12.95, 33.2), (JOG-.1, 38.4, ROOF), (SPLIT+.1, 12.95, 33.2),
                          (SPLIT+.1, 38.4, ROOF), (3.4, 12.95, ROOF), (SHOULDER, 12.95, ROOF)):
            m.box(end(y)+1.05, y, z0, 2.1, .16, z1-z0, SHADE, top=False, bottom=False)
        m.box(end(16)+1, 16, 12.95, 1.9, .14, LIGHTS-13, SHADE, top=False, bottom=False)


def lobby(m):
    for j, (a, b) in enumerate(((BODY[0], BODY[1]), (BODY[1], BODY[2]), (BODY[2], BODY[3]))):
        w = m.wall(a, b)
        w.panel(w.length/2, 6.55, w.length, .5, WHITE, .16)
        n = round(w.length/4.6)
        step = w.length/n
        for i in range(n):
            if (i*3+j) % 4 and j != 2 or i % 5 == 1:
                w.panel((i+.5)*step, .35, step-.5, 5.9, warm("e9c98f"), .06)
                if (i+j) % 3 == 0:
                    w.panel((i+.5)*step, 7.3, step-.5, 5.0, warm("d8b67f"), .06)
        for i in range(n+1):
            w.box(min(max(i*step, .4), w.length-.4), 0, .7, .5, 12.7, WHITE, .2, top=False)
        if m.detail:
            for i in range(3*n):
                w.panel((i+.5)*step/3, .1, .1, 12.4, FRAME, .12)
        m.light(*w.xy(w.length/2, 2), 3, 9, "ffdda6")
    # Entrance cover on the park side.
    plate(m, [(end(2), 2), (lip(2)-.1, 2), (lip(12)-.1, 12), (end(12), 12)], 6.9, .3, skip=3)


def podium(m):
    deck, top, ledge = 37.6, 44.7, 41.3
    # Only the street walls. The tower closes the east side.
    street = PODIUM[8:]+PODIUM[:4]
    for a, b in zip(street, street[1:]):
        m.quad((*a, 0), (*b, 0), (*b, deck), (*a, deck), GREY)
    pool = [(-35, -1.6), (-18.6, -1.6), (-17.8, 4.2), (-35, 4.2)]
    m.cap(PODIUM, deck, DECK, [pool[::-1]])
    m.cap(pool, deck-.35, water("36a9c6"))
    if m.detail:
        for a, b in zip(pool, pool[1:]+pool[:1]):
            m.quad((*b, deck-.35), (*a, deck-.35), (*a, deck), (*b, deck), WHITE)
    m.wall(BODY[6], BODY[7]).panel(5.4, 0, 10.8, deck, GREY, .03)
    # Garage decks read as dark open slots between pale spandrels.
    slots = [8.0, 11.7, 15.4, 19.1, 22.8, 26.5, 30.2]
    for (a, b), m0, m1 in (((PODIUM[8], PODIUM[9]), .8, 3), ((PODIUM[9], PODIUM[10]), 1.2, .5),
                           ((PODIUM[11], PODIUM[0]), .5, 1.2), ((PODIUM[0], PODIUM[1]), 1.2, .4),
                           ((PODIUM[2], PODIUM[3]), 1, .8), ((BODY[6], BODY[7]), 1.6, .1)):
        w = m.wall(a, b)
        s, wide = (m0+w.length-m1)/2, w.length-m0-m1
        for k, z in enumerate(slots):
            w.panel(s, z, wide, 2.2, GARAGE, .05)
            if m.detail:
                for i in range(1, round(wide/5.2)):
                    w.panel(m0+i*wide/round(wide/5.2), z, .3, 2.2, GREY, .09)
            i = (k*5+int(abs(a[0]))) % 4
            w.panel(m0+wide*(i+.5)/4.6, z+1.55, wide*.13, .3, warm("d9c08e"), .11)
        w.panel(s, .5, wide, 5.2, DEEP, .05)
        n = max(2, round(wide/6))
        for i in range(n+1):
            w.panel(m0+i*wide/n, .1, .6, 6, WHITE, .11)
        for i in range(n):
            if (i*7+int(abs(b[1]))) % 5 < 2:
                w.panel(m0+(i+.5)*wide/n, .7, wide/n-1, 3.6, warm("e5c288"), .08)
    # Two-storey houses wrap the pool terrace.
    houses = (([(-55.4, 8), (-28, 8), (-27.8, 22.6), (-55.4, 22.6)], 0),
              ([(-58, -19.5), (-43.2, -19.5), (-43.2, 7.9), (-58, 7.9)], 1),
              ([(-43.1, -21.9), (-22.4, -21.9), (-22.4, -7.7), (-43.1, -7.7)], 2))
    for ring, j in houses:
        m.prism(ring, deck, top, WHITE, WHITE)
        court = [m.wall(ring[0], ring[1]), m.wall(ring[1], ring[2]), m.wall(ring[2], ring[3])][j]
        outer = [m.wall(ring[2], ring[3]), m.wall(ring[3], ring[0]), m.wall(ring[0], ring[1])][j]
        for w, side in ((court, 0), (outer, 1)):
            n = round(w.length/5.1)
            step = w.length/n
            for i in range(n):
                for f, z in enumerate((deck+.25, ledge+.3)):
                    on = (i*5+f*3+j*2+side) % 7 < 2
                    w.panel((i+.5)*step, z, step-.7, 2.75, WARM[(i+f) % 3] if on else GLASS, .05)
                    if m.detail:
                        for t in (-.25, 0, .25):
                            w.panel((i+.5+t)*step, z, .1, 2.75, FRAME, .1)
            if m.detail:
                for i in range(n+1):
                    w.box(min(max(i*step, .2), w.length-.2), deck, .35, .9, top-deck+.55, WHITE, .1)
        if m.detail:
            m.edge(ring, top+.12, .16, SHADE, 4)
            cx = sum(p[0] for p in ring)/4
            cy = sum(p[1] for p in ring)/4
            for i in (-1, 0, 1):
                x, y = (cx+6*i, cy) if j != 1 else (cx, cy+8*i)
                m.box(x, y, top, 1.9, 1.5, 1.1, GREY, bottom=False)
    # The five-bay window that hangs over the garage on the north side.
    face = m.wall((-30.4, 22.6), (-55.4, 22.6))
    s = face.length/2
    face.box(s, 33.9, face.length, 1.3, 11.9, WHITE, .65)
    for i in range(5):
        for f, z in enumerate((34.3, 38.2, 42.0)):
            on = (i*3+f*4) % 9 < 2
            face.panel((i+.5)*face.length/5, z, face.length/5-.45, 3.5, WARM[i % 3] if on else GLASS, 1.35)
            if m.detail:
                for t in (-.3, -.1, .1, .3):
                    face.panel((i+.5+t)*face.length/5, z, .1, 3.5, FRAME, 1.4)
    if m.detail:
        # Loungers and planting on the terrace, with a shaded lounge by the tower.
        for i in range(9):
            for y in (-3.4, 5.7):
                m.box(-34+1.85*i, y, deck, .75, 1.8, .4, WHITE, bottom=False)
        for x in (-40.8, -39.2):
            m.box(x, 0, deck, .9, 7, .7, "6f8f5a", bottom=False)
        for i in range(4):
            m.tree(-40, -3+2.4*i, deck+.6, 3.6, "palm")
    m.light(-26.5, 1.3, deck+.5, 12, "8fe3f5")


def slabbox(m, y0, y1, x0, x1, z0, z1, wall, roof):
    """A rooftop room in the skewed grid. X is measured at the building's Y axis."""
    ring = [(x0+.2*y0, y0), (x1+.2*y0, y0), (x1+.2*y1, y1), (x0+.2*y1, y1)]
    m.prism(ring, z0, z1, wall, roof)
    return ring


def crown(m):
    m.cap(BODY, ROOF, GREY)
    # Deep pale fascia around the lower roof, open at the high bar.
    for a, b in ((BODY[0], BODY[1]), (BODY[9], BODY[10]), (BODY[10], BODY[11]), (BODY[11], BODY[0])):
        w = m.wall(a, b)
        w.panel(w.length/2, ROOF-.5, w.length, 1.8, WHITE, .14)
        inner = m.wall(b, a)
        inner.panel(w.length/2, ROOF, w.length, 1.3, WHITE, .1)
    ring = [(end(-23.6), -23.6), (lip(-23.6), -23.6), (lip(SHOULDER), SHOULDER), (end(SHOULDER), SHOULDER)]
    plate(m, ring, ROOF, .9)
    for y in (-14.2, -5.9):
        m.box((2+end(y))/2, y, ROOF, end(y)-2, .22, 2.1, WHITE, bottom=False)
    m.quad((end(SOUTH), SOUTH, ROOF), (end(SHOULDER), SHOULDER, ROOF),
           (end(SHOULDER), SHOULDER, ROOF+1.2), (end(SOUTH), SOUTH, ROOF+1.2), WHITE)
    m.quad((end(SHOULDER)-.15, SHOULDER, ROOF), (end(SOUTH)-.15, SOUTH, ROOF),
           (end(SOUTH)-.15, SOUTH, ROOF+1.2), (end(SHOULDER)-.15, SHOULDER, ROOF+1.2), WHITE)

    # The high bar and its two-storey penthouse glazing.
    e = lambda y: 9.3+.2*y
    w0 = lambda y: -26+.2*y
    bar = [(w0(SHOULDER), SHOULDER), (e(SHOULDER), SHOULDER), (e(22.1), 22.1), (w0(22.1), 22.1)]
    m.sides(bar, ROOF, bar, PENTHOUSE, GLASS)
    well = [(-20.6, 12.4), (-11.6, 12.4), (-11.6, 21.1), (-20.6, 21.1)]
    m.cap(bar, PENTHOUSE, WHITE, [well[::-1]])
    m.cap(well, 207.4, GREY)
    for a, b in zip(well, well[1:]+well[:1]):
        m.quad((*b, 207.4), (*a, 207.4), (*a, CROWN), (*b, CROWN), WHITE)
        m.quad((*a, PENTHOUSE), (*b, PENTHOUSE), (*b, CROWN), (*a, CROWN), SHADE)
    m.box(-16.4, 16.7, 207.4, 6.8, 5.6, 3.6, SHADE)
    for x in (-18.1, -14.7):
        m.column(x, 16.7, 211, 1.35, .35, FRAME, 14 if m.detail else 8, cap=metal("505a60"))
    for j, (a, b) in enumerate(zip(bar, bar[1:]+bar[:1])):
        w = m.wall(a, b)
        w.panel(w.length/2, PENTHOUSE-.6, w.length, CROWN-PENTHOUSE+.6, WHITE, .1)
        m.wall(b, a).panel(w.length/2, PENTHOUSE, w.length, CROWN-PENTHOUSE, WHITE, .1)
        w.panel(w.length/2, 207.55, w.length, .34, WHITE, .1)
        bays(m, a, b, [ROOF, 207.7], 21+j, 17, 3.3, until=PENTHOUSE-.6)
    # Open terrace beyond it, enclosed only by the frame.
    terrace = [(e(SHOULDER), SHOULDER), (ladder(SHOULDER), SHOULDER), (ladder(22.1), 22.1), (e(22.1), 22.1)]
    plate(m, terrace, 207.7, .5, skip=3)
    m.sides([(e(SHOULDER), SHOULDER), (end(SHOULDER), SHOULDER), (end(22.1), 22.1), (e(22.1), 22.1)], ROOF,
            [(e(SHOULDER), SHOULDER), (end(SHOULDER), SHOULDER), (end(22.1), 22.1), (e(22.1), 22.1)], 207.2, GLASS)
    if m.detail:
        for a, b in zip(terrace[:3], terrace[1:]):
            w = m.wall(a, b)
            w.panel(w.length/2, 207.7, w.length, 1.05, RAIL, -.1)

    # Rooms and equipment over the south leg.
    slabbox(m, JOG, SHOULDER, -6.6, 1.0, ROOF, 209, WHITE, GREY)
    slabbox(m, -19.8, JOG, -12.8, 2.4, ROOF, 209.3, WHITE, GREY)
    m.box(5.7, 1.8, ROOF, 6.2, 6.6, 3.8, WHITE, top=GREY, bottom=False)
    m.box(2.6, -14.4, ROOF, 5.0, 7.0, 3.8, WHITE, top=GREY, bottom=False)
    # The raised roof track is the highest point.
    a, b = (-1.3, 9.0), (-6.3, -18.4)
    w = m.wall(b, a)
    w.box(w.length/2, 214.7, w.length, 1.1, .9, metal("d9dedf"))
    for t in (.03, .27, .5, .73, .97):
        w.box(w.length*t, 209, .45, .7, 5.7, metal("aeb7bb"), top=False)
    if m.detail:
        w.box(w.length*.62, 213.4, 2.2, 1.8, 1.3, GREY)
        for x, y in ((-3.5, -3), (-3.2, 3.5), (-9.5, -13), (-11.5, -17)):
            m.box(x, y, 209.1, 1.9, 1.6, 1.2, SHADE, bottom=False)


def ladder_lights(m):
    """The park corner's bright frame, with a second line on the north face."""
    lo, hi = LIGHTS-.2, CROWN-.1
    south, north = (ladder(SHOULDER), SHOULDER), (ladder(22.1), 22.1)
    t = .46
    for x, y in (south, north):
        m.box(x, y, lo, t, t, hi-lo+t/2, LED)
    face = m.wall(south, north)
    n = face.length/2
    for z in (lo, hi):
        face.box(n, z-t/2, face.length-t, t, t, LED)
    for k, z in enumerate(TYPICAL[35:48:2]):
        h = .4 if k % 2 else .14
        face.panel(n, z-.32, face.length-t, h, LED, .12)
    face.panel(n, 207.3, face.length-t, .14, LED, .12)
    # Top rails return to the building.
    for y in (SHOULDER, 22.1):
        x0, x1 = 9.3+.2*y, ladder(y)
        m.box((x0+x1)/2, y, hi-.2, x1-x0-t, .4, .4, LED if y > 20 else WHITE)
    top = m.wall((9.3+.2*22.1, 22.1), (-12.7, 22.1))
    top.box(top.length/2, hi-.2, top.length, .3, .4, LED, .28)
    m.box(-12.7, 23.0, 41, .34, .5, lo-41, WHITE, top=False)
    m.box(-12.7, 23.0, lo, .34, .5, hi-lo+.2, LED)
    for k, z in enumerate(TYPICAL[35:48:4]):
        m.box(-11.9, 23.0, z-.2, 1.5, .3, .3, LED)
    m.light(*north, 182, 16, "dcecff")


def build(m):
    shell(m)
    floors(m)
    balconies(m)
    lobby(m)
    podium(m)
    crown(m)
    ladder_lights(m)
