"""146-148 Lawrence Street, two row houses behind one grey stucco front.

+X faces Lawrence Street. The party line between 146 (north) and 148 (south)
is at y = PARTY. Roof levels, projections and party walls follow survey
returns. Windows and shopfronts are original, simplified drawing.
"""
from math import cos, pi, sin

from art import brick, clear_glass, glass, metal, warm, window

PLACE = dict(name="146–148 Lawrence Street", at=[-73.9865717, 40.6917698], angle=-2.2,
             group="building", view=[4, -.8, 6.2, 20.05, 50, -100], anchor=[7, -.9, 15.4],
             detail=78, replace=[[0, -.9, 9, 9]])

SOUTH, NORTH, PARTY = -7.62, 5.83, -.9
REAR, BACK, FRONT, BAY = -13.12, 1.29, 13.5, 14.55
FOOT = -1.2                 # Walls continue below the sloping sidewalk.

STUCCO = "b1b6b6"
SIDE = "a3a6a3"
OLD = brick("a5786a")
JOINT = "8d9394"
COPING = metal("4a5053")
BAND = "77797a"
WHITE = "dbdad2"
TAN = "aa9b8c"
IRON = metal("343a3c")
DARK = glass("2c3a43")
FRAME = metal("32393c")
UNIT = "a9aeac"

# Occupied rooms, counted from the south. The same at both levels of detail.
LIT = {(0, 1), (0, 4), (1, 3)}


def slope(x):
    """The front roof falls about 0.8 m from the street to the rear wall."""
    return 12.33 + (x-BACK)*.066


def ramp(m, x0, x1, y0, y1, low, high, tint, cap=None):
    """A solid between two offsets above the sloping roof."""
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    a = [(x, y, slope(x)+low) for x, y in ring]
    b = [(x, y, slope(x)+high) for x, y in ring]
    for i in range(4):
        j = (i+1) % 4
        m.quad(a[i], a[j], b[j], b[i], tint)
    m.quad(*b, cap or tint)


def shell(m):
    # Front block. Each exterior face is a single sheet.
    top = 13.8
    m.quad((FRONT, SOUTH, FOOT), (FRONT, NORTH, FOOT), (FRONT, NORTH, top), (FRONT, SOUTH, top), STUCCO)
    m.quad((BACK, NORTH, FOOT), (BACK, SOUTH, FOOT), (BACK, SOUTH, slope(BACK)),
           (BACK, NORTH, slope(BACK)), OLD)
    for y, a, b in ((SOUTH, BACK, FRONT), (NORTH, FRONT, BACK)):
        m.quad((a, y, FOOT), (b, y, FOOT), (b, y, slope(b)), (a, y, slope(a)), SIDE)
    for a, b, tint in ((SOUTH, PARTY, TAN), (PARTY, NORTH, WHITE)):
        m.quad((BACK, a, slope(BACK)), (FRONT, a, slope(FRONT)),
               (FRONT, b, slope(FRONT)), (BACK, b, slope(BACK)), tint)
    # The street parapet and the low walls at the three lot lines.
    m.box(FRONT-.16, (SOUTH+NORTH)/2, slope(FRONT)-.1, .32, NORTH-SOUTH, top-slope(FRONT)+.1, STUCCO,
          top=COPING, bottom=False)
    m.box(FRONT-.13, (SOUTH+NORTH)/2, top, .46, NORTH-SOUTH+.1, .13, COPING)
    for y in (SOUTH+.13, NORTH-.13):
        ramp(m, BACK, FRONT-.32, y-.13, y+.13, 0, .32, SIDE, "c9c9c2")
    ramp(m, BACK, FRONT-.32, PARTY-.13, PARTY+.13, 0, .3, "c5c4bc")

    # Low rear block. It fills the lot nearly to the end of the yard.
    m.box((REAR+BACK)/2, (PARTY+NORTH)/2, FOOT, BACK-REAR, NORTH-PARTY, 6.4-FOOT, OLD, top=WHITE, bottom=False)
    m.box((REAR+BACK)/2, (PARTY+SOUTH)/2, FOOT, BACK-REAR, PARTY-SOUTH, 6.72-FOOT, OLD, top=TAN, bottom=False)
    m.box(-1.2, (PARTY+SOUTH)/2, 6.72, 4.94, PARTY-SOUTH-.5, .05, WHITE, bottom=False)
    m.box((REAR+BACK)/2, PARTY, 6.4, BACK-REAR, .26, .58, "c5c4bc", bottom=False)
    m.box((REAR+BACK)/2, SOUTH+.15, 6.72, BACK-REAR, .3, .8, SIDE, top="c9c9c2", bottom=False)
    m.box((REAR+BACK)/2, NORTH-.12, 6.4, BACK-REAR, .24, .42, OLD, top="c9c9c2", bottom=False)
    m.box(REAR+.12, (PARTY+NORTH)/2, 6.4, .24, NORTH-PARTY-.3, .42, OLD, top="c9c9c2", bottom=False)


def roof(m):
    # The stair bulkhead of 146 has a roof sloping down toward the street.
    x0, x1, y0, y1 = 4.3, 7.05, PARTY+.13, 1.25
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    z = [15.25, 14.15, 14.15, 15.25]
    for i in range(4):
        j = (i+1) % 4
        a, b = ring[i], ring[j]
        m.quad((*a, slope(a[0])), (*b, slope(b[0])), (*b, z[j]), (*a, z[i]), "aaaaa4")
    m.quad(*[(*p, h) for p, h in zip(ring, z)], "d5d4cc")
    # Raised party wall, chimney, hatch and the later bulkhead of 148.
    m.box(5.2, PARTY, slope(5), 4.4, .4, 13.82-slope(5), "c5c4bc", bottom=False)
    m.box(1.68, -.75, slope(1.4), .7, 1.25, 15.2-slope(1.4), OLD, top="77716b", bottom=False)
    m.box(10.55, -.35, slope(10), 1.25, .85, 14.22-slope(10), "c3c3bd", bottom=False)
    m.box(7.2, -5.2, slope(6.5), 2.8, 1.5, 1.15, "8f9495", top="a9adad", bottom=False)
    # Curved-top metal enclosure at the southwest corner of the rear roof.
    m.box(-12.05, -5.35, 6.72, 1.75, 2.8, 1.75, "858b8c", top="9da2a2", bottom=False)
    # Five condensers in a row across the rear roof of 146.
    for i in range(5):
        y = .02+i*.98
        m.box(-5.2, y, 6.62, .86, .82, 1.3, UNIT, bottom=False)
        if m.detail:
            m.column(-5.2, y, 7.92, .33, .06, FRAME, 10)
            m.box(-5.2, y, 6.4, .95, .12, .22, IRON)
    m.beam((4.7, -.6, 14.9), (4.7, -.6, 16.3), .07, UNIT, 6)
    if not m.detail:
        return
    m.quad((x1+.03, -.35, slope(x1)+.1), (x1+.03, .75, slope(x1)+.1),
           (x1+.03, .75, 14.0), (x1+.03, -.35, 14.0), FRAME)
    for y in (-1.0, -.5):
        m.column(1.68, y, 15.2, .14, .42, "8e5a48", 8)
    for x, y in ((3.1, 4.3), (8.8, 3.4), (11.6, 4.6), (3.4, -6.4), (10.8, -2.5)):
        m.column(x, y, slope(x), .07, .55, UNIT, 6)
    # Membrane seams on the white roof.
    for i in range(1, 9):
        x = BACK+i*1.33
        if x0-.1 < x < x1+.1:
            parts = ((y1, NORTH-.28),)
        else:
            parts = ((PARTY+.15, NORTH-.28),)
        if 9.8 < x < 11.3:
            parts = ((.15, NORTH-.28),)
        for a, b in parts:
            m.quad((x, a, slope(x)+.025), (x+.05, a, slope(x+.05)+.025),
                   (x+.05, b, slope(x+.05)+.025), (x, b, slope(x)+.025), "bdbdb6")
    # Pale skylight sheet, plank deck edge and pipework at the rear.
    m.box(-9.9, -2.4, 6.72, .95, 2.4, .16, clear_glass("a9cfc8"), bottom=False)
    m.box(-7.3, NORTH-.75, 6.4, .5, .5, 1.35, UNIT, bottom=False)
    m.beam((-4.7, .4, 6.6), (.9, .4, 6.6), .06, UNIT, 5)
    m.box(-2.4, -4.4, 6.77, .7, .7, .5, "8a8b87", bottom=False)


def upper_front(m, w):
    """Six narrow windows on each floor, with wall units between the top ones."""
    step = w.length/6
    for floor, z in enumerate((6.92, 10.02)):
        for i in range(6):
            s = (i+.5)*step
            on = (floor, i) in LIT
            w.panel(s, z, .72, 2.12, window("d2ad75") if on else DARK, .05)
            if m.detail:
                w.panel(s, z+1.04, .72, .07, FRAME, .075)
                for side in (-.4, .4):
                    w.box(s+side, z, .07, .1, 2.12, FRAME, .05)
                w.box(s, z+2.12, .87, .1, .07, FRAME, .05)
                w.box(s, z-.1, .92, .18, .1, "8f9595", .08)
                if (floor, i) in ((0, 1), (0, 4), (1, 0), (1, 4)):
                    # Low window guard.
                    w.box(s, z+.42, .8, .04, .05, IRON, .2)
                    for k in range(5):
                        w.box(s-.36+k*.18, z+.04, .03, .03, .4, IRON, .2)
            if floor and i < 5:
                w.box(s+step/2, z+.98, .5, .16, .46, metal("4e5557"), .08)
    if not m.detail:
        return
    for z in (9.3, 12.55):
        w.panel(w.length/2, z, w.length, .035, JOINT, .02)
    for i in (1, 3, 5):
        w.panel(i*step, 6.15, .035, 3.15, JOINT, .02)
        w.panel(i*step, 12.585, .035, 1.2, JOINT, .02)
    # Rainwater pipe along the south corner.
    w.box(.12, 6.1, .13, .13, 7.7, COPING, .07)


def second_floor(m):
    """The dark projecting storey above the shops, a later commercial front."""
    x = (FRONT+BAY)/2
    y, width = (SOUTH+NORTH)/2, NORTH-SOUTH
    m.box(x, y, 3.3, BAY-FRONT, width, 2.8, BAND, top="66696a")
    w = m.wall((BAY, SOUTH), (BAY, NORTH))
    # South to north. The wide solid pier next to 144 is part of the facade.
    openings = ((1.85, 2.5, 2), (5.0, 2.5, 2), (9.4, 3.9, 3))
    for k, (s, size, parts) in enumerate(openings):
        for i in range(parts):
            a = s-size/2+(i+.5)*size/parts
            tint = window("b99768") if (k, i) == (2, 0) else DARK
            w.panel(a, 3.95, size/parts-.09, 1.35, tint, .04)
        if m.detail:
            for i in range(parts+1):
                w.box(s-size/2+i*size/parts, 3.95, .08, .1, 1.35, FRAME, .06)
            w.box(s, 5.3, size+.1, .1, .08, FRAME, .06)
    # Cornice and a weathered, blank fascia over 146.
    w.box(w.length/2, 5.92, w.length+.04, .16, .2, "8a8b88", .08)
    w.box(8.95, 5.28, 4.55, .12, .62, "9b9588", .1)
    if m.detail:
        w.box(8.95, 5.24, 4.65, .16, .05, "6a5548", .12)
        w.box(8.95, 5.87, 4.65, .16, .05, "6a5548", .12)
        for s in (2.45, 8.05):
            w.box(s, 3.97, .72, .46, .48, UNIT, .22)
            w.panel(s, 4.03, .6, .35, "737b7c", .46)
        w.panel(12.35, 3.35, .035, 2.55, "606364", .02)
    # Side returns, seen along the street.
    for a, b in (((FRONT, SOUTH), (BAY, SOUTH)), ((BAY, NORTH), (FRONT, NORTH))):
        m.wall(a, b).panel(.525, 4.1, .6, 1.15, DARK, .03)
    return w


def shops(m, w):
    front = m.wall((FRONT, SOUTH), (FRONT, NORTH))
    half = PARTY-SOUTH
    # Openings are (centre, width, door, lit) along the recessed ground floor.
    for s, size, door, light in ((1.95, 2.7, 0, 1), (4.05, 1.15, 1, 1), (5.7, 1.2, 1, 0),
                                (7.65, 1.15, 1, 0), (10.25, 3.3, 0, 0), (12.65, .95, 1, 0)):
        z = .12 if door else .62
        front.panel(s, z, size, 2.72-z, warm("d8a066") if light else DARK, .05)
        if m.detail:
            for side in (-size/2, size/2):
                front.box(s+side, .05, .1, .12, 2.75, FRAME, .07)
            front.box(s, 2.72, size+.1, .12, .1, FRAME, .07)
            if door:
                front.box(s+size*.3, 1.0, .05, .08, .5, metal("aeb4b4"), .14)
                front.panel(s, 2.2, size, .06, FRAME, .07)
            else:
                front.panel(s, .1, size, .5, "4c4845", .05)
                front.panel(s, .62, .08, 2.1, FRAME, .07)
    # 148: a blank red fascia with a shallow red canopy.
    red, green = "9e2733", "24483f"
    w.box(half/2, 3.05, half-.15, .2, 1.05, red, .12)
    a, b = .1, half-.1
    m.quad(w.pt(a, 2.62, .85), w.pt(b, 2.62, .85), w.pt(b, 3.06, .1), w.pt(a, 3.06, .1), "ad2b37")
    m.quad(w.pt(a, 3.06, .08), w.pt(b, 3.06, .08), w.pt(b, 2.62, .83), w.pt(a, 2.62, .83), "6e1f28")
    m.quad(w.pt(a, 2.4, .85), w.pt(b, 2.4, .85), w.pt(b, 2.62, .85), w.pt(a, 2.62, .85), "8d222e")
    # 146: a dark green barrel awning, open below.
    a, b = half+.2, w.length-1.35
    n = 6 if m.detail else 3
    arc = [(.05+.85*sin(pi/2*i/n), 3.1+.98*cos(pi/2*i/n)) for i in range(n+1)]
    for (o1, z1), (o2, z2) in zip(arc, arc[1:]):
        m.quad(w.pt(a, z2, o2), w.pt(b, z2, o2), w.pt(b, z1, o1), w.pt(a, z1, o1), green)
        m.tri(w.pt(a, 3.1, .05), w.pt(a, z2, o2), w.pt(a, z1, o1), green)
        m.tri(w.pt(b, 3.1, .05), w.pt(b, z1, o1), w.pt(b, z2, o2), green)
    m.quad(w.pt(a, 2.72, .9), w.pt(b, 2.72, .9), w.pt(b, 3.1, .9), w.pt(a, 3.1, .9), "1c3932")
    m.quad(w.pt(a, 3.09, .06), w.pt(b, 3.09, .06), w.pt(b, 3.09, .89), w.pt(a, 3.09, .89), "1c3932")
    # A blank projecting sign over 148.
    w.box(.95, 4.45, .16, .95, .98, "c79b45", .62)
    if m.detail:
        m.beam(w.pt(.95, 5.55, 0), w.pt(.95, 5.55, 1.1), .03, IRON, 4)
        # Piers under the projecting storey.
        for s in (.16, half, front.length-.16):
            front.box(s, FOOT, .3, .24, 3.3-FOOT, "6d7071", .12)
    m.light(*w.pt(3, 2.3, .4), 3.2, "ffc284")


def rear(m):
    west = m.wall((BACK, NORTH), (BACK, SOUTH))
    for floor, z in enumerate((7.3, 10.0)):
        for i in range(4):
            s = (i+.5)*west.length/4
            west.panel(s, z, .95, 1.6, window("cfae7e") if (floor, i) == (1, 2) else DARK, .05)
            if m.detail:
                west.panel(s, z+.77, .95, .06, "c8c6bc", .07)
                west.box(s, z-.1, 1.15, .16, .1, "b3aca0", .08)
                west.box(s, z+1.6, 1.15, .08, .14, "b3aca0", .04)
    low = m.wall((REAR, NORTH), (REAR, SOUTH))
    for z in (1.0, 4.1):
        for i in range(4):
            low.panel((i+.5)*low.length/4, z, .95, 1.5, DARK, .05)
    yard = m.wall((BACK-1.5, NORTH), (REAR, NORTH))
    for i in range(4):
        yard.panel((i+.5)*yard.length/4, 4.1, .9, 1.5, DARK, .05)
    if not m.detail:
        return
    # Two fire balconies on the rear wall, connected by a ladder to the roof.
    for s in (1.75, 8.3):
        west.box(s, 9.02, 2.7, .85, .06, IRON, .45)
        for z in (9.5, 9.95):
            m.beam(west.pt(s-1.35, z, .87), west.pt(s+1.35, z, .87), .025, IRON, 4)
            for side in (-1.35, 1.35):
                m.beam(west.pt(s+side, z, .03), west.pt(s+side, z, .87), .025, IRON, 4)
        for k in range(10):
            m.beam(west.pt(s-1.35+k*.3, 9.05, .87), west.pt(s-1.35+k*.3, 9.95, .87), .014, IRON, 3)
        for side in (.95, 1.3):
            m.beam(west.pt(s+side, 6.75, .7), west.pt(s+side, 9.05, .7), .022, IRON, 4)
        for k in range(8):
            m.beam(west.pt(s+.95, 6.95+k*.27, .7), west.pt(s+1.3, 6.95+k*.27, .7), .014, IRON, 3)


def build(m):
    shell(m)
    roof(m)
    upper_front(m, m.wall((FRONT, SOUTH), (FRONT, NORTH)))
    shops(m, second_floor(m))
    rear(m)
