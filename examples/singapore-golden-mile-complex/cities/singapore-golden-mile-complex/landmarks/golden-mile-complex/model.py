"""Golden Mile Complex, Singapore. Stepped megastructure of 1973, conserved 2021.

Local X runs south-west along the slab. Beach Road is on the negative Y side,
Nicoll Highway and the terraces on the positive Y side.
"""
from art import glass, metal, warm, circle

PLACE = dict(name="The Golden Mile (Golden Mile Complex)", at=[103.865032, 1.302804],
             group="attraction", angle=215.6, view=[0, 6, 24, 18.05, 58, 272], detail=70,
             # Five metres of tolerance past each tower, for the approximate placement.
             replace=[[-63.5, -23.4, 63.5, 39.4]],
             lot=dict(ground=[-64.5, -24.4, 64.5, 40.4], surface="plaza"))

HALF, HALL, BAYS = 52., 47., 16
BAY = 2*HALF/BAYS
PODIUM, DECK, CROWN, ROOF, TOWER = 12.6, 31.8, 47.05, 54., 59.
OFFICE, HOME = 3.2, 3.05
WHITE, GREY, SHADE = "e2e1dc", "cbcbc8", "a9aaa8"
YELLOW, BROWN, TIN, STAIR = "edb021", "8d7968", "c7c2ba", "5d5c5b"
PANE = glass("39444c")
ROOM, COOL = warm("8c8371"), warm("87908f")

# floor, z, Beach Road face, Nicoll Highway face
FLOORS = [(i, PODIUM+OFFICE*i, -6.9-.25*(5-i), 27.5-2*i) for i in range(6)]
FLOORS += [(6+j, DECK+HOME*j, 8-2.6*j, 15.5-2*j) for j in range(5)]


def line(i):
    return -HALF+BAY*i


def occupied(floor, bay, face=0):
    return (floor*7+bay*11+floor*bay*3+face*5) % 23 < 4


def slab(m, x0, x1, y0, y1, z0, z1, tint, top=None, bottom=False):
    m.box((x0+x1)/2, (y0+y1)/2, z0, x1-x0, y1-y0, z1-z0, tint, top=top, bottom=bottom)


def beach(m, x0, x1, z0, z1, y, tint):
    """A flat panel facing Beach Road."""
    m.quad((x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1), tint)


def sea(m, x0, x1, z0, z1, y, tint):
    """A flat panel facing Nicoll Highway."""
    m.quad((x1, y, z0), (x0, y, z0), (x0, y, z1), (x1, y, z1), tint)


def porthole(m, x, y, z, r, tint):
    """A round window facing Beach Road."""
    p = [(x+a, y, z+b) for a, b in circle(0, 0, r, 10 if m.detail else 6)]
    for i in range(1, len(p)-1):
        m.tri(p[0], p[i], p[i+1], tint)


def podium(m):
    # The upper podium oversails an open drop-off along Beach Road.
    slab(m, -HALF-2, HALF+2, -18.6, 27.4, 0, 4.2, SHADE, top=False)
    slab(m, -HALF-2, HALF+2, -23.4, 27.4, 4.2, PODIUM, GREY, top="83827e", bottom=True)
    slab(m, -HALF-2.12, HALF+2.12, -23.52, -23.12, 10.7, PODIUM+.55, YELLOW)
    for x in (-HALF-2.12, HALF+1.72):
        slab(m, x, x+.4, -23.1, -8, 10.7, PODIUM+.55, YELLOW)
    for i in range(0, BAYS+1, 2):
        slab(m, line(i)-.45, line(i)+.45, -22.6, -21.7, 0, 4.2, GREY, top=False)
    for i in range(BAYS):
        a, b = line(i)+.4, line(i+1)-.4
        beach(m, a, b, .4, 3.6, -18.66, COOL if i % 5 in (1, 3) else PANE)
    for i in range(14):
        x = -36+i*6
        porthole(m, x, -23.47, 8.1, 1.25, YELLOW)
        porthole(m, x, -23.53, 8.1, .86, ROOM if i % 4 == 1 else PANE)
    # Blank panel retained where the entrance sign was.
    beach(m, -52, -44, 5.2, 9.9, -23.47, WHITE)

    # Lower hall toward Nicoll Highway, with a yellow fascia and metal roof.
    slab(m, -HALF, HALF, 27.4, 39.4, 0, 11.4, WHITE, top=False)
    slab(m, -HALF-.15, HALF+.15, 27.4, 39.55, 11.4, 13.9, YELLOW, top=TIN, bottom=True)
    for i in range(BAYS):
        a, b = line(i)+.6, line(i+1)-.6
        sea(m, a, b, 8.4, 10.9, 39.46, PANE)
        if i % 5 == 2:
            sea(m, a+.5, a+2.7, 8.6, 10.7, 39.52, ROOM)
        if m.detail:
            sea(m, a, b, .5, 3.5, 39.46, COOL if i % 6 == 4 else PANE)
            slab(m, line(i)-.05, line(i)+.05, 27.6, 39.3, 13.9, 14.02, SHADE)


def hall_roof(m):
    """Low hall with the long mono-pitch roof on the Beach Road podium."""
    y0, y1, low, high = -19.6, -7.75, 16.1, 21.3
    slab(m, -HALL, HALL, y0+.5, y1, PODIUM, low, WHITE, top=False)
    m.quad((-HALL-.4, y0, low), (HALL+.4, y0, low), (HALL+.4, y1, high), (-HALL-.4, y1, high), BROWN)
    beach(m, -HALL-.4, HALL+.4, low-.45, low, y0, WHITE)
    m.tri((HALL, y0+.5, low), (HALL, y1, low), (HALL, y1, high), WHITE)
    m.tri((-HALL, y1, low), (-HALL, y0+.5, low), (-HALL, y1, high), WHITE)
    for i in range(BAYS):
        a, b = line(i)*HALL/HALF+.35, line(i+1)*HALL/HALF-.35
        beach(m, a, b, 13.4, 15.4, y0+.44, PANE)
        if occupied(0, i):
            beach(m, a+.3, a+2.6, 13.5, 15.3, y0+.38, ROOM)


def body(m):
    for f, z, y0, y1 in FLOORS:
        h = OFFICE if f < 6 else HOME
        # Glazing faces, then a solid parapet at the edge of every terrace.
        slab(m, -HALF, HALF, y0, y1, z, z+h, PANE, top=TIN, bottom=f > 5)
        slab(m, -HALF, HALF, y1-.12, y1+.55, z+h-.45, z+h+.75, WHITE, bottom=True)
        if f == 0:
            slab(m, -HALF, HALF, y1, y1+1.1, z, z+.95, WHITE)
        if 3 <= f < 6:
            slab(m, -HALF, HALF, y0-.55, y0+.1, z-.35, z+1.05, WHITE, bottom=True)
        if f > 5:
            slab(m, -HALF, HALF, y0-1.5, y0, z+(-.3 if f > 6 else 0), z+.95, GREY, bottom=f > 6)
        for i in range(BAYS):
            a, b = line(i)+.45, line(i+1)-.45
            if occupied(f, i):
                w = 2.3 if (f+i) % 2 else 3.4
                sea(m, a, a+w, z+.8, z+h-.5, y1+.06, ROOM if (f+i) % 3 else COOL)
            if f > 2 and occupied(f, i, 1):
                beach(m, b-2.2, b, z+1.1, z+h-.4, y0-.06, COOL if f < 6 else ROOM)
        # Party walls slope down across each terrace.
        for i in range(1, BAYS):
            x = line(i)
            p = [(y1, z+.75), (y1+2.05, z+.75), (y1+2.05, z+1.0), (y1, z+h-.45)]
            if f == 0:
                p = [(y, k) for y, k in p[:1]]+[(y1+1.1, z+.75), (y1+1.1, z+1), p[3]]
            t = .13
            m.quad(*[(x+t, y, k) for y, k in p], WHITE)
            m.quad(*[(x-t, y, k) for y, k in p[::-1]], WHITE)
            if m.detail:
                m.quad((x+t, *p[2]), (x+t, *p[3]), (x-t, *p[3]), (x-t, *p[2]), WHITE)
        # Planting and small awnings added by residents.
        if m.detail and f > 0:
            for i in range(BAYS):
                k = (f*13+i*7+f*i) % 11
                x = line(i)+BAY*(.32+.04*(k % 5))
                if k in (0, 3, 7):
                    slab(m, x-1.1, x+1.1, y1+1.5, y1+1.98, z+.7, z+1.25, ("6f8a52", "5f7c4c")[k % 2])
                elif k in (1, 5):
                    m.quad((x+1.7, y1+1.55, z+2.1), (x+1.7, y1+.1, z+2.65),
                           (x-1.7, y1+.1, z+2.65), (x-1.7, y1+1.55, z+2.1), ("a06d57", "b9aea1")[k == 5])


def ends(m):
    """Solid raked end walls and the stepped office bays beside each tower."""
    outline = [(5, PODIUM), (28.7, PODIUM), (28.7, PODIUM+1.2), (7.6, CROWN+.9), (5, CROWN+.9)]
    for s in (-1, 1):
        x, back = s*(HALF+.35), s*(HALF-.35)
        p = [(x, y, z) for y, z in outline]
        q = [(back, y, z) for y, z in outline]
        for i in range(1, 4):
            m.tri(*([p[0], p[i], p[i+1]] if s > 0 else [p[0], p[i+1], p[i]]), WHITE)
        for i in (1, 2, 3):
            a, b, c, d = p[i], q[i], q[i+1], p[i+1]
            m.quad(*((a, b, c, d) if s > 0 else (b, a, d, c)), WHITE)
        # Inner face, visible above the open deck.
        slab(m, min(back, x), max(back, x), -6.9, 5, PODIUM, DECK, WHITE)
        for f in range(6):
            z, reach = PODIUM+.5+OFFICE*f, 18.5-1.55*f
            x0, x1 = sorted((s*(HALF+.35), s*(HALF+2.2)))
            slab(m, x0, x1, 4.2, reach, z, z+1.2, WHITE, bottom=True)
            slab(m, x0, x1-.2 if s > 0 else x1, 4.2, reach-.35, z+1.2, z+OFFICE,
                 PANE, top=WHITE if f == 5 else False)
        if m.detail:
            for z, y in ((36.2, 7.3), (39.2, 7.3), (42.2, 6.5), (45.2, 6.5)):
                slab(m, *sorted((x, s*(HALF+.8))), y-.5, y+.5, z-.5, z+.5, PANE)


def colonnade(m):
    # Seventeen yellow columns rise from the tenth floor deck and flare at the crown.
    slab(m, -HALF, HALF, -7.6, -7.1, DECK, DECK+.9, WHITE)
    slab(m, -HALF, HALF, -7.1, 8, DECK-.02, DECK+.08, "c4bfb3")
    for i in range(BAYS+1):
        x = max(-HALF+.45, min(HALF-.45, line(i)))
        slab(m, x-.42, x+.42, -6.7, -5.8, DECK, CROWN, YELLOW, top=False)
        for s in (-1, 1):
            if (i == 0 and s < 0) or (i == BAYS and s > 0):
                continue
            a = [(x+s*.42, CROWN-2.6), (x+s*1.55, CROWN), (x+s*.42, CROWN)]
            if s < 0:
                a = a[::-1]
            m.tri(*[(u, -6.7, z) for u, z in a], YELLOW)
            if m.detail:
                m.tri(*[(u, -6.3, z) for u, z in a[::-1]], YELLOW)
        # Raking frames carry each floor farther out than the one below.
        if m.detail and 0 < i < BAYS:
            for t in (-.2, .2):
                p = [(x+t, 6.2, DECK), (x+t, 7.6, DECK), (x+t, -3.4, CROWN), (x+t, -5.6, CROWN)]
                m.quad(*(p if t > 0 else p[::-1]), GREY)
            m.quad((x-.2, 6.2, DECK), (x+.2, 6.2, DECK), (x+.2, -5.6, CROWN), (x-.2, -5.6, CROWN), GREY)
    for i in range(0, BAYS, 2):
        m.light(line(i)+BAY, -2, DECK+2.6, 7.2, "ffe2ae")


def crown(m):
    slab(m, -HALF, HALF, -7.2, 5.5, CROWN, 51.7, GREY, top=TIN, bottom=True)
    slab(m, -HALF, HALF, -5.4, 5.5, 51.7, ROOF-.35, GREY, top="77736c")
    # Parapets around a dark service roof.
    slab(m, -HALF, HALF, -5.5, -5.1, ROOF-.35, ROOF, GREY)
    slab(m, -HALF, HALF, 5.1, 6.4, ROOF-1.35, ROOF, YELLOW, bottom=True)
    for i in range(BAYS):
        a, b = line(i)+.3, line(i+1)-.3
        beach(m, a, b, 47.95, 49.35, -7.26, PANE)
        if occupied(12, i):
            beach(m, a+.2, a+2.5, 48.02, 49.28, -7.32, ROOM)
        for z, f in ((CROWN+1.0, 11), (50.3, 12)):
            sea(m, a, b, z, z+1.95, 5.56, PANE)
            if occupied(f, i, 2):
                sea(m, b-2.6, b-.2, z+.1, z+1.85, 5.62, ROOM)
    slab(m, -HALF, HALF, 5.5, 6.7, CROWN-.2, CROWN+.8, WHITE, bottom=True)
    pods = [line(i) for i in (2, 6, 10, 14)]
    for i in range(2*BAYS):
        x = -HALF+BAY*(i+.5)/2
        if i % 5 != 4 and all(abs(x-p) > 2.6 for p in pods):
            porthole(m, x, -7.26, 50.45, .62, ROOM if i % 7 in (1, 4) else PANE)
    for n, x in enumerate(pods):
        # Yellow stair heads, with flights stepping back below them.
        m.prism([(x-1.75, -9.7), (x+1.75, -9.7), (x+1.75, -7.2), (x-1.75, -7.2)], 47.9, 51.2, YELLOW,
                cap=False, bottom=True)
        m.prism([(x-1.75, -9.7), (x+1.75, -9.7), (x+1.75, -7.2), (x-1.75, -7.2)], 51.2, 52.5, YELLOW,
                roof=[(x-1.75, -8.7), (x+1.75, -8.7), (x+1.75, -7.2), (x-1.75, -7.2)])
        porthole(m, x, -9.76, 49.6, .7, PANE)
        slab(m, x-1.7, x+1.7, -9.5, -7.25, 46.1, 47.9, STAIR, bottom=True)
        for j in range(5):
            z, y = CROWN-HOME*j, -6.9+2.6*j
            s = 1 if j % 2 else -1
            slab(m, x+s*1.2-1.5, x+s*1.2+1.5, y, y+2.6, z-1.3, z+.1, STAIR, bottom=True)
            if m.detail and j < 4:
                m.beam((x+s*1.2, y+1.4, z-.7), (x-s*1.2, y+3.2, z-HOME-.5), .62, STAIR, 4)


def rooftop(m):
    slab(m, -5.5, 3.5, -2.2, 2.4, ROOF-.35, ROOF+1.5, GREY, top=BROWN)
    for i, x in enumerate((-38, -29.5, -15, 12, 21, 34)):
        slab(m, x-2, x+2, -1.7, 1.5, ROOF-.35, ROOF+.75, SHADE)
        if m.detail:
            slab(m, x-1.3, x+1.3, -6.7, -5.6, 51.7, 52.9, metal("8f9698"))


def towers(m):
    for s in (-1, 1):
        x = s*(HALF+3.25)
        m.box(x, -.7, 0, 6.5, 11.6, TOWER-.6, GREY, top="8b8985", bottom=False)
        for y in (-6.3, 4.9):
            m.box(x, y, TOWER-.6, 6.5, .4, .6, GREY, bottom=False)
        for u in (-3.05, 3.05):
            m.box(x+u, -.7, TOWER-.6, .4, 10.8, .6, GREY, bottom=False)
        # Stair portholes on the outer face. The emblem is left out.
        face = s*(HALF+6.55)
        n = 8 if m.detail else 6
        for f in range(14):
            z = 8+f*3.2
            p = [(face, -4.1+s*a, z+b) for a, b in circle(0, 0, .55, n)]
            for i in range(1, n-1):
                m.tri(p[0], p[i], p[i+1], ROOM if f % 6 == 2 else PANE)
        m.wire((x-1, -4, TOWER-.6), (x-1, -4, TOWER+4.2), .06, metal("9ba0a2"))
        m.wire((x+1, 2.5, TOWER-.6), (x+1, 2.5, TOWER+3), .05, metal("9ba0a2"))
        if m.detail:
            for z in (2.1, 3.1):
                m.wire((x-1.8, -4, TOWER+z), (x-.2, -4, TOWER+z), .035, metal("9ba0a2"))
            for y in (3.6, 4.2):
                m.wire((face, y, 14), (face, y, TOWER-3), .06, SHADE)


def build(m):
    podium(m)
    hall_roof(m)
    body(m)
    ends(m)
    colonnade(m)
    crown(m)
    rooftop(m)
    towers(m)
