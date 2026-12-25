"""The five-storey Grammy Museum building at Olympic and Figueroa, Los Angeles.

Coordinates are metres east and north of the placement point. Heights are above
the 74.8 m NAVD88 pavement at the museum corner. Every sign stays blank.
"""
from math import hypot

from art import (along, ashlar, clear_glass, display, edges, glass, metal,
                 warm, washed)

# Outlines fitted to USGS lidar, counterclockwise from the southwest corner.
SW, SX, NOTCH, SE = (-96.5, -41.8), (13, -48.4), (13, -40.6), (44.4, -42)
CORNER, NW = (76.2, -3.5), (-55.3, 34)
STEP_IN, STEP_OUT = (-72.2, -5.6), (-76.9, -4)
BODY = [SW, SX, NOTCH, SE, CORNER, NW, STEP_IN, STEP_OUT]
OUTLINE = [SW, (40.2, -50), SE, CORNER, NW, STEP_IN, STEP_OUT]
COURT = [(-40.8, -12.3), (-23.7, -13.7), (-23, 2.5), (-40, 3.5)]
TERRACE, ROOF, DECK, EAVE, TOP = 20.7, 24.5, 25.5, 26.7, 30.8
FLOORS = (5.2, 10.2, 15.3, 20.4)

PLACE = dict(
    name="Grammy Museum", at=[-118.26515, 34.0449], angle=0,
    group="attraction", view=[50, -14, 12, 18.45, 57, -98], detail=105,
    replace=[OUTLINE],
)

PANEL, JOINT = metal("b4b9ba"), "8d9496"
PALE, WHITE = metal("c9cdcc"), "e8e8e3"
FIN, STEEL, DARK = metal("66717a"), metal("7f898e"), "2d3338"
TOWER, PANE, OFFICE = glass("4f727b"), glass("36454e"), glass("506a77")
STONE, TIMBER = ashlar("c79d62"), "6e3b2c"
MEMBRANE, CURB, GEAR = "e6e6e1", "bcc0be", "a5abac"
BRONZE = metal("8a7257")
BLANK = display("34445e")
ROOM, BLUE = warm("cba976"), washed("3d64bd")
RAIL = clear_glass("8fc4c8")


def on_east(s, out=0):
    """Distance along the Figueroa wall from its south end, then outward."""
    dx, dy = CORNER[0]-SE[0], CORNER[1]-SE[1]
    n = hypot(dx, dy)
    return SE[0]+(dx*s+dy*out)/n, SE[1]+(dy*s-dx*out)/n


def joints(m, w, z0, z1, a=0, b=None, rise=1.7, run=5.1):
    if not m.detail:
        return
    b = w.length if b is None else b
    z = z0+rise
    while z < z1-.4:
        w.panel((a+b)/2, z, b-a, .07, JOINT, .03)
        z += rise
    n = max(1, round((b-a)/run))
    for i in range(1, n):
        w.panel(a+(b-a)*i/n, z0, .07, z1-z0, JOINT, .035)


def ribbon(m, w, a, b, z, h, seed, bay=3, pane=OFFICE, out=.08, every=7):
    """One dark strip of glass. Single occupied rooms repeat at both scales."""
    w.panel((a+b)/2, z, b-a, h, pane, out)
    n = max(1, round((b-a)/bay))
    d = (b-a)/n
    for i in range(n):
        if (i*i*3+i*5+seed*11) % every == 0:
            w.panel(a+(i+.5)*d, z+.12, d-.24, h-.24, ROOM, out+.05)
        if m.detail and i:
            w.panel(a+i*d, z, .13, h, PALE, out+.1)


def shell(m):
    m.sides(BODY, 0, BODY, TERRACE, PANEL)
    # Upper storey steps back behind the open corner terrace.
    upper = [SW, SX, NOTCH, SE, on_east(30.9), (57, -13), (50.4, -9), (50.2, 3.95),
             NW, STEP_IN, STEP_OUT]
    m.sides(upper, TERRACE, upper, ROOF, PANEL)
    m.cap(upper, ROOF, MEMBRANE, [COURT[::-1]])
    m.sides(COURT[::-1], 10.3, COURT[::-1], ROOF, PALE)
    m.cap(COURT, 10.3, "8c8f8a")
    for j, w in enumerate(m.walls(COURT[::-1])):
        for k, z in enumerate((11.4, 16.1, 20.8)):
            ribbon(m, w, 1, w.length-1, z, 2.6, j*3+k, every=9)
    # The eastern roof is one metre higher.
    deck = [(-7, -43.9), (13, -45.1), NOTCH, SE, on_east(30.9), (57, -13), (50.4, -9),
            (50.2, 3.95), (-21, 24.2), (-23.6, -30), (-7, -31)]
    m.prism(deck, ROOF, DECK, PANEL, MEMBRANE)
    m.cap([on_east(30.9), CORNER, (50.2, 3.95), (50.4, -9), (57, -13)], TERRACE, "a7a49c")


def eaves(m):
    """Broad north parapet and the jointed metal canopy over the south lane."""
    north = [(50.2, 1.6), (50.5, 6.2), (-52.8, 34.7), (-55.4, 29.6)]
    m.prism(north, ROOF, EAVE, PALE, WHITE, bottom=True)
    a, b, c, d = (-98.7, -44), (41, -52.5), (41, -46.9), (-98.7, -38.3)
    if m.detail:
        n = 37
        for i in range(n):
            t, u = i/n, (i+.93)/n
            m.prism([along(a, b, t), along(a, b, u), along(d, c, u), along(d, c, t)],
                    ROOF+.12, ROOF+.5, STEEL, metal("a9b1b3"), bottom=True)
        m.beam((*along(a, d, .2), ROOF), (*along(b, c, .2), ROOF), .16, PALE, 4)
    else:
        m.prism([a, b, c, d], ROOF+.12, ROOF+.5, STEEL, metal("a9b1b3"), bottom=True)


def terrace(m):
    # A roof plate floats above the open deck on slim supports.
    plate = [(43, -18.3), (63.4, -18.6), (69.2, -6.7), (43, -6.2)]
    m.prism(plate, DECK, 26.2, STEEL, MEMBRANE, bottom=True)
    glazing = [on_east(30.9), (57, -13), (50.4, -9), (50.2, 3.95)]
    for k, (a, b) in enumerate(zip(glazing, glazing[1:])):
        w = m.wall(a, b)
        ribbon(m, w, .4, w.length-.4, TERRACE+.2, 3.4, k+2, 2.2, every=5)
    for x, y in ((66.2, -8), (62.2, -15.6), (57, -8)):
        m.column(x, y, TERRACE, .24, DECK-TERRACE, DARK, 6, cap=False)

    e, n = m.wall(SE, CORNER), m.wall(CORNER, NW)
    # Solid parapet at the point, projecting trays with clear guards beyond.
    for w, s, width in ((e, e.length-3.1, 6.2), (n, 3.1, 6.2)):
        w.box(s, TERRACE, width, .3, 2.5, PANEL, -.17)
    for w, a, b in ((e, 30.85, e.length-6.2), (n, 6.2, 27)):
        s, d = (a+b)/2, b-a
        w.box(s, 19.7, d, 1.9, 1, PALE, .9)
        w.panel(s, TERRACE, d-.2, 1.15, RAIL, 1.75)
        w.panel(s+(1 if w is e else -1)*d*.14, TERRACE+.1, d*.4, 1.2, DARK, 1.86)
        if m.detail:
            w.panel(s, TERRACE+1.17, d-.2, .07, STEEL, 1.83)
    # The thin metal frame turns up and over the balcony beside the glass tower.
    e.box(31.2, TERRACE, .7, 1.9, 4.3, PALE, .9)
    e.box(35.35, 25, 9, 1.9, .6, PALE, .9)
    # Two posts carry the open end of the frame.
    for s in (35.4, 39.4):
        e.box(s, TERRACE, .28, .28, 4.35, DARK, .2)
    if m.detail:
        for x, y in ((71, -2.8), (65.5, -.8), (59.5, .3), (53.5, 1.8)):
            m.box(x, y, TERRACE, 1.8, 1.1, .7, DARK, -.28)
            m.ellipsoid(x, y, TERRACE+.6, 1, .7, .65, "718455", 7, 4)


def tower(m):
    """Museum stair: green glass behind close vertical blades."""
    a, b = 14.6, 30.7
    ring = [on_east(a), on_east(a, 1.45), on_east(b, 1.45), on_east(b)]
    m.prism(ring, 5.4, TOP, TOWER, cap=FIN, bottom=True)
    # Its metal screen folds back around rooftop plant.
    p, q, r, s = on_east(a), on_east(b), (39, -17.9), (39.3, -31.7)
    for u, v in ((q, r), (r, s), (s, p)):
        w = m.wall(u, v)
        w.box(w.length/2, DECK, w.length, .35, TOP-DECK, FIN, -.18)
    m.box(50.5, -22.2, DECK, 10.5, 3.6, 4.4, GEAR)
    m.box(47.5, -28, DECK, 6.5, 4, 2.8, CURB)

    w = m.wall(on_east(a, 1.45), on_east(b, 1.45))
    bays, d = 11, w.length/11
    for f, z in enumerate((6.4, 10.7, 15.7, 20.7, 25.4)):
        for i in range(bays):
            if (i*7+f*5+i*f) % 11 in (0, 4) and f < 4:
                w.panel((i+.5)*d, z, d-.2, 3.4, ROOM, .05)
        if m.detail:
            w.panel(w.length/2, z-.55, w.length, .28, STEEL, .07)
    for i in range(bays+1):
        if m.detail or i % 2 == 0 or i == bays:
            w.box(i*d, 5.1, .16, .62, TOP+.1-5.1, FIN, .3)
    if m.detail:
        for side, (u, v) in enumerate(((ring[0], ring[1]), (ring[2], ring[3]))):
            t = m.wall(u, v)
            t.panel(t.length/2, 5.4, t.length, TOP-5.4, FIN, .03)
    # Plain entry fascia where the raised lettering normally stands.
    w.box(w.length/2, 6.1, w.length-1.4, .35, .75, PALE, .82)
    w.box(w.length/2, 5, w.length+.3, 1.7, .4, STEEL, 0)


def figueroa(m):
    w = m.wall(SE, CORNER)
    joints(m, w, 5.4, ROOF, 0, 14.4)
    joints(m, w, 5.4, 19.6, 30.8, w.length)
    ribbon(m, w, .6, 5.6, 20.6, 2.2, 3, 2.5, every=2)
    # Honey limestone base and recessed-looking bronze entrance.
    w.panel(15.4, 0, 30.8, 5.2, STONE, .12)
    w.panel(22.8, 0, 7.4, 4.55, PANE, .19)
    for i in range(4):
        w.panel(19.95+i*1.9, .15, 1.6, 2.65, ROOM if i in (1, 2) else TOWER, .25)
    w.panel(22.8, 3.05, 7.4, .16, STEEL, .28)
    w.panel(29, 1.5, 3.2, 1.25, DARK, .21)
    w.panel(16.5, 1.1, 2.7, 1.9, PANE, .21)
    w.panel(7.2, 0, 2.5, 3.1, DARK, .21)
    if m.detail:
        for i in range(5):
            w.panel(19+i*1.9, 0, .12, 4.55, STEEL, .3)
        w.panel(3.4, 0, 2.8, 3, STEEL, .21)
        for s in (5.2, 9.3):
            w.box(s, 2.2, .2, .2, .5, warm("ffd293"), .25)
    for s in (5.2, 9.3, 20.5, 25):
        m.light(*w.xy(s, 1), 3, 5, "ffc983")
    # Empty upright sign cabinet.
    w.box(12.8, 3.6, 2.3, .45, 9.2, DARK, .5)
    w.panel(12.8, 4, 1.9, 3.8, display("575164"), .76)
    w.panel(12.8, 8.2, 1.9, 4.1, "4b5359", .76)
    # Blank poster bay on the pale wing.
    w.panel(10, 11.2, 3, 4.8, "919a9c", .1)


def dining(m, w, a, b):
    """Dark restaurant front with a rust band and shallow awning."""
    s, d = (a+b)/2, b-a
    w.panel(s, 0, d, 3.8, PANE, .12)
    w.box(s, 4.4, d, .7, 1.7, TIMBER, .36)
    m.quad(w.pt(a, 3.4, 2), w.pt(b, 3.4, 2), w.pt(b, 4.4, .72), w.pt(a, 4.4, .72), DARK)
    m.quad(w.pt(b, 3.38, 2), w.pt(a, 3.38, 2), w.pt(a, 4.38, .72), w.pt(b, 4.38, .72), DARK)
    n = round(d/3.1)
    for i in range(n):
        x = a+(i+.5)*d/n
        if i % 4 == 1:
            w.panel(x, .8, 2.3, 2.3, ROOM, .17)
        if m.detail:
            w.panel(a+i*d/n, 0, .16, 3.6, TIMBER, .2)
            w.panel(x, 4.65, 2.5, .12, "8b513c", .74)


def screens(m):
    """Two blank faces meet at the intersection in one slim frame."""
    e, n = m.wall(SE, CORNER), m.wall(CORNER, NW)
    size = e.length
    for w, a, b in ((e, size-17.2, size+.32), (n, -.32, 17.4)):
        w.box((a+b)/2, 7.3, b-a, .3, 10, STEEL, .16)
        w.panel((a+b)/2, 7.55, b-a-.35, 9.5, BLANK, .34)
    for w, a, b in ((e, size-18.7, size-17.6), (n, 18.2, 22)):
        w.panel((a+b)/2, 5.8, b-a, 11.6, DARK, .08)
        if m.detail:
            for i in range(19):
                w.panel((a+b)/2, 6+i*.6, b-a, .1, STEEL, .13)
    dining(m, e, 31, size+.1)
    dining(m, n, -.1, 22)
    w = e
    w.box(size-13.3, 3.5, 4.2, 1.1, 4.3, TIMBER, .65)
    w.panel(size-13.3, 4.6, 2, 2, DARK, 1.24)


def olympic(m):
    w = m.wall(CORNER, NW)
    joints(m, w, 5.4, 19.6, 0, 27)
    joints(m, w, 5.4, ROOF, 27, w.length, 2.5, 6.3)
    w.panel((w.length+22)/2, 0, w.length-22, 5.2, STONE, .1)
    # Office bands, interrupted by solid stair bays.
    for g, (a, b) in enumerate(((28, 58), (63, 96), (101, w.length-3))):
        for f, z in enumerate(FLOORS):
            ribbon(m, w, a, b, z+1.3, 2.45, g*4+f, 3.05, every=(7, 8, 9, 7)[f])
    for i in range(16):
        s = 26+i*6.9
        if s < w.length-3:
            w.panel(s+2, .1, 4.8, 3.7, ROOM if i in (3, 8, 13) else PANE, .16)
            if m.detail:
                w.box(s+2, 4, 5.3, 1, .22, STEEL, .5)


def plaza_sides(m):
    # South: tall office glazing in broad white frames above the shop fronts.
    w = m.wall(SW, SX)
    for g in range(5):
        a, b = 2+g*21.6, 21.8+g*21.6
        for f, z in enumerate(FLOORS):
            ribbon(m, w, a, b, z+.45, 3.9, g*3+f+1, 3.3, every=6)
        w.panel((a+b)/2, .2, b-a, 4.1, PANE, .08)
        for i in range(6):
            if (i+g*2) % 4 == 0:
                w.panel(a+(i+.5)*(b-a)/6, .4, 2.8, 3.3, ROOM, .14)
        if m.detail:
            for z in (4.55, 23.8):
                w.box((a+b)/2, z, b-a, .6, .5, WHITE, .25)
            for s in (a-.3, b+.3):
                w.box(s, 0, .7, .6, 24.3, WHITE, .25)
    # West: bronze blades by the plaza, a dark wall with a blue cove to the north.
    south, north = m.wall(STEP_OUT, SW), m.wall(NW, STEP_IN)
    south.panel(south.length/2, 5.2, south.length-1, 18.6, OFFICE, .08)
    for f, z in enumerate(FLOORS):
        for i in range(12):
            if (i*5+f*3) % 8 == 0:
                south.panel(2+i*3.3, z+.5, 2.7, 3.6, ROOM, .14)
    n = 34 if m.detail else 12
    for i in range(n):
        south.box(.8+i*(south.length-1.6)/(n-1), 5.2, .22, .55, 18.7, BRONZE, .35)
    south.panel(south.length/2, .2, south.length-2, 4.2, PANE, .08)
    north.panel(north.length/2, 5.2, north.length-1, 17.2, "687078", .08)
    north.panel(north.length/2, 22.7, north.length-1, 1.1, BLUE, .14)
    north.panel(north.length/2, .2, north.length-3, 4.1, PANE, .08)
    joints(m, north, 5.2, 22, .5, north.length-.5)


def balconies(m):
    """Open restaurant decks stacked at the south end of Figueroa Street."""
    full = [SX, (40.2, -50), (43.2, -43), (43.2, -42), NOTCH]
    strip = [SX, (40.2, -50), (41.5, -46.9), (13, -45.3)]
    back = m.wall(NOTCH, SE)
    for f, z in enumerate(FLOORS):
        ring = full if f < 3 else strip
        m.prism(ring, z-.55, z, PALE, "a7a49c", bottom=True)
        for a, b in edges(ring[:3]) if f < 3 else ((ring[0], ring[1]), (ring[1], ring[2])):
            if a == ring[2]:
                continue
            m.wall(a, b).panel(hypot(b[0]-a[0], b[1]-a[1])/2, z, hypot(b[0]-a[0], b[1]-a[1]),
                               1.1, RAIL, -.12)
        back_z = z+.1
        ribbon(m, back, 1, back.length-2, back_z, 3.6, f+2, 3.4, every=3)
    # Honey stone room between the first two decks.
    room = [(14, -47.6), (39.4, -49.1), (42.1, -43), (42.1, -42.1), (14, -40.8)]
    m.sides(room, 5.2, room, 9.65, STONE)
    for a, b in zip(room[:2], room[1:3]):
        w = m.wall(a, b)
        ribbon(m, w, 1, w.length-1, 6.3, 2.1, 2, 2.4, every=3)
    for x, y in ((14.5, -47.9), (22.5, -48.4), (31, -48.9), (39.5, -49.4), (42.5, -43)):
        m.box(x, y, 0, .55, .55, ROOF, PALE, top=False, bottom=False)
    m.light(38, -47, 12, 8, "ffcf91")


def plant(m):
    """Rooftop volumes, louvred yards and round fans from the lidar plan."""
    m.prism([(2.2, -6.2), (-6.2, -36.2), (42.3, -37.3), (43, -9.5)], DECK, 29.3, PALE, MEMBRANE)
    m.prism([(-23.6, -29.6), (-8.5, -30.5), (-8, 1.5), (-22, 2.4)], DECK, 29.4, PALE, MEMBRANE)
    m.prism([(-17, 3), (-4.2, 2.5), (-4.2, 12.7), (-17, 13.2)], DECK, 31.5, GEAR, CURB)
    m.prism([(-4.2, 3), (4, 2.5), (4, 11), (-4.2, 13)], DECK, 29.3, PALE, MEMBRANE)
    m.box(-4.4, -24.3, DECK, 6.8, 7.4, 4.8, STEEL, top=CURB)
    m.prism([(-74.2, -24), (-60.3, -24.8), (-60.3, -14.2), (-74, -13.7)], ROOF, 29.2, PALE, MEMBRANE)
    for a, b in (((44.6, .4), (-21.2, 18.8)), ((-21.2, 18.8), (-22, 2.4)), ((43.2, -9), (44.6, .4))):
        w = m.wall(a, b)
        w.box(w.length/2, DECK, w.length, .3, 3.9, CURB, -.15)
    for x, y, a, b, h in ((11, 5, 11, 4, 3.2), (26, 1, 12, 3.6, 2.7), (37, -3.5, 7, 5, 3.3),
                          (18, -1.5, 9, 3, 2.2), (4, -39.3, 7, 3, 2.7)):
        m.box(x, y, DECK, a, b, h, GEAR, -.1)
        if m.detail:
            for t in (-.27, .27):
                m.column(x+t*a, y-.1*t*a, DECK+h, min(1.1, b*.33), .25, DARK, 10)
    for x, y in ((-60.2, 5), (-55, 4.8), (-56, -5.3), (-63.2, -30)):
        m.column(x, y, ROOF, 1.7, 2.6, GEAR, 12 if m.detail else 6, cap=CURB)
    if m.detail:
        for x in (-6.1, -2.7):
            m.column(x, -24.3, 30.3, 1.4, .22, DARK, 12)
        # Pipe runs visible on the pale western membrane.
        for a, b in (((-24, 14), (-45, 5)), ((-45, 5), (-60, -14)), ((-45, 5), (-61, 5))):
            m.beam((*a, ROOF+.3), (*b, ROOF+.3), .16, STEEL, 4)


def build(m):
    shell(m)
    eaves(m)
    terrace(m)
    tower(m)
    figueroa(m)
    screens(m)
    olympic(m)
    plaza_sides(m)
    balconies(m)
    plant(m)
