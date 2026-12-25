"""Sixty DC, a through-block hotel between Connecticut Avenue and 18th Street."""
from math import sin, cos, pi
from art import (glass, warm, washed, metal, brick, ashlar, lit,
                 leaf, along, edges)

PLACE = dict(name="Sixty DC", at=[-77.0420994, 38.9083317], angle=0,
             group="attraction", view=[-10, -4, 9, 19.35, 52, 48], detail=56,
             replace=[[0, 0, 4, 4]])

# Survey outline, split where the 2025 roofs change level.
NW, SW = (-26.87, -3.74), (-21.42, -16.32)
NP, SP = (-23.22, -2.10), (-17.77, -14.68)          # fifth-floor setback
UPPER = [NP, SP, (-1.61, -7.41), (1.26, -6.12), (8.51, -2.70), (14.3, -2.75),
         (14.3, 12.86), (6.7, 12.78), (6.7, 6.20), (1.93, 4.18), (-.02, 8.55)]
STEP = [(14.3, -2.75), (17, -2.77), (17, 12.95), (14.3, 12.86)]
FRONT18 = [(17, -2.77), (22.71, -2.79), (22.74, 13.32), (17, 13.25)]
COURT = [(1.93, 4.18), (6.7, 6.20), (6.7, 12.6), (1.46, 12.48), (2.75, 9.22), (.24, 7.98)]
TAIL = [(-.99, -7.12), (1.89, -13.24), (4.12, -12.19), (1.26, -6.12)]
PAVILION = [(-3, .3), (-.26, -6), (8.4, -2.2), (11.9, -2.2), (11.9, 3.4), (9.8, 6)]
DECK, RAIL, TOP = 19.6, 20.93, 22.41

stucco, flank = "e9e3d8", brick("8b5b4c")
stone, red = ashlar("cdbfa9"), brick("9c5845")
white, bronze = "dedbd3", metal("33353a")
copper, green = metal("8d5a37"), "1f5a4b"
coping, membrane = "7d5145", "cfcbc2"
dark, blue = glass("3a4a57"), glass("54788e")
room = warm("4c4a45")
soil, grass = "5d4538", leaf("7f8c56")


def occupied(face, floor, bay):
    return (face*5+floor*7+bay*3+floor*bay) % 7 in (1, 4)


def frame(s, d):
    """Metres along Connecticut Avenue from the north corner, then into the block."""
    return (NW[0]+.3975*s+.9126*d, NW[1]-.9176*s+.4095*d)


def patch(s, d, w, e):
    return [frame(s-w/2, d-e/2), frame(s+w/2, d-e/2), frame(s+w/2, d+e/2), frame(s-w/2, d+e/2)]


def parapet(m, a, b, z, top, paint, cap=coping, t=.3):
    """A thin wall just inside one roof edge."""
    w = m.wall(a, b)
    ring = [w.xy(0), w.xy(w.length), w.xy(w.length, -t), w.xy(0, -t)]
    m.prism(ring, z, top, paint, cap)


def pane(m, w, s, z, width, h, on, out=.05, trim=None):
    if m.detail and trim:
        w.panel(s, z-.1, width+.2, h+.2, trim, out)
        w.panel(s, z, width, h, room if on else dark, out+.05)
        w.panel(s, z+h*.5, width, .07, bronze, out+.09)
    else:
        w.panel(s, z, width, h, room if on else dark, out)


def awning(m, w, s, z, width, depth, h):
    """Ribbed half-dome of green canvas over a side door."""
    n, rows = (10, 4) if m.detail else (6, 2)

    def at(i, j):
        a, t = pi*i/n, pi/2*j/rows
        return w.pt(s-width/2*cos(a)*cos(t), z+.35+(h-.35)*sin(t), .11+depth*sin(a)*cos(t))
    for i in range(n):
        shade = green if i % 2 else "2a6a58"
        low = [w.pt(s-width/2*cos(pi*k/n), z, .11+depth*sin(pi*k/n)) for k in (i, i+1)]
        m.quad(low[0], low[1], at(i+1, 0), at(i, 0), shade)
        for j in range(rows):
            m.quad(at(i, j), at(i+1, j), at(i+1, j+1), at(i, j+1), shade)


def connecticut(m):
    m.prism([frame(0, 0), frame(4.2, 0), frame(4.2, 3.98), NP], 0, 17, stucco, "ddd6ca")
    m.prism([frame(4.2, 0), SW, SP, frame(4.2, 3.98)], 0, 14.4, stucco, membrane)
    parapet(m, frame(4.2, 0), SW, 14.4, 15.1, stucco, "ddd6ca")
    parapet(m, SW, SP, 14.4, 15.1, stucco, "ddd6ca")
    w = m.wall(NW, SW)
    # Limestone street floor around a recessed lobby.
    for s, width in ((2, 4), (11.95, 3.5)):
        w.box(s, 0, width, .1, 4.65, stone, .05)
    w.box(7.1, 3.75, 6.2, .1, .9, stone, .05)
    w.panel(7.1, 0, 6.2, 3.75, glass("30363a"), .02)
    for s in (4.75, 9.45):
        w.panel(s, .35, 1.1, 2.7, room, .06)
    w.panel(7.1, 0, 2.3, 3, copper, .06)
    for s in (6.55, 7.65):
        w.panel(s, .25, .75, 2.45, room, .1)
    w.box(7.1, 3.1, 4.6, 1.7, .5, copper, .87)
    w.panel(7.1, 3.82, 1.7, .42, lit("ffc98a"), .15)       # blank sign
    for s in (1.75, 12.3):
        w.panel(s, .05, 1.65, 2.75, copper, .12)
        w.panel(s+.35, .25, .7, 2.3, dark, .16)
        awning(m, w, s, 2.7, 2.2, 1, 1.5)
    m.light(*w.pt(7.1, 2.7, 1.2), 5, "ffc081")
    # Stair glazing in the taller north bay.
    w.panel(2.3, 5.2, 1.05, 10.3, bronze, .04)
    for k in range(6):
        w.panel(2.3, 5.3+1.7*k, .85, 1.55, room if k in (1, 4) else blue, .08)
    # Five double-height bays, a sixth plain slot and small fourth-floor windows.
    for i, s in enumerate((4.6, 6.03, 7.46, 8.89, 10.32, 12.45)):
        w.panel(s, 5.2, .98, 6.05, bronze, .04)
        for f, (z, h) in enumerate(((5.65, 2.05), (8.75, 2.2))):
            w.panel(s, z, .76, h, room if occupied(0, f, i) else dark, .08)
            if m.detail:
                w.panel(s, z+h*.52, .76, .06, bronze, .11)
        pane(m, w, s, 12.2, .98, 1.4, occupied(0, 3, i), .05, bronze)
        if i < 5:
            for p in ((s-.715, s+.715) if i == 4 else (s-.715,)):
                m.column(*w.xy(p, .03), 5.05, .2, 6.35, washed("f2e2c9"), 8 if m.detail else 5,
                         phase=w.angle)
    if m.detail:
        w.box(7.1, 4.65, 13.5, .16, .12, "bcae98", .08)
        w.box(9, 15.1, 9.55, .42, .09, "f3eee5", -.13)
        for s in (.45, 4.05, 10.7, 13.2):
            x, y = w.xy(s, .75)
            m.column(x, y, 0, .3, .6, "b7aa98", 8, .42)
            m.ellipsoid(x, y, .95, .5, .5, .55, leaf("55734a"), 7, 4)
    # Set-back fifth floor: a glazed room below a planted roof edge.
    p = m.wall(NP, SP)
    p.panel(8.45, 14.9, 9.6, 3.15, bronze, .04)
    for i in range(6):
        for j in range(2):
            p.panel(4.47+1.59*i, 15+1.52*j, 1.46, 1.4,
                    room if j == 0 and i in (1, 4) else blue, .08)
    m.prism([p.xy(.2, -.35), p.xy(13.5, -.35), p.xy(13.5, -1.25), p.xy(.2, -1.25)],
            DECK, 20.25, bronze, soil)
    for i in range(14 if m.detail else 5):
        s = .7+12.3*i/(13 if m.detail else 4)
        m.column(*p.xy(s, -.8), 20.25, .3, .5, grass, 5, .12)


def eighteenth(m):
    m.prism(FRONT18, 0, 14.9, red, membrane)
    m.prism(STEP, 0, 18.9, red, membrane)
    for a, b in edges(FRONT18):
        if a[0] > 20 or b[0] > 20:
            parapet(m, a, b, 14.9, 15.75, red)
    w = m.wall((22.71, -2.79), (22.74, 13.32))
    # Two brick bays step toward the street, each three windows wide.
    for k, (y0, y1, base) in enumerate(((-.7, 3.05, 3.3), (8.18, 12.58, 0))):
        x = 23.91
        ring = [(22.7, y0), (x, y0), (x, y1), (22.7, y1)]
        m.prism(ring, base, 15.75, red, coping, bottom=base > 0)
        bay = m.wall((x, y0), (x, y1))
        for f in range(4):
            z = 1.15+3.45*f
            if z < base:
                continue
            for i in range(3):
                pane(m, bay, bay.length*(i+.5)/3, z, .82, 1.95, occupied(1+k, f, i), .04, bronze)
            if m.detail:
                bay.box(bay.length/2, z-.27, bay.length-.3, .14, .12, "8a4a38", .06)
    # Recessed centre: paired windows below, a dark metal panel above.
    c = 8.4
    w.panel(c, 8.1, 4.5, 6.6, metal("50372f"), .04)
    if m.detail:
        for i in range(5):
            w.box(c-2+i, 8.1, .09, .1, 6.6, "3d2b26", .1)
    for i in (-1, 1):
        pane(m, w, c+i*1.1, 4.6, 1.7, 2, occupied(3, 1, i+1), .05, bronze)
    w.panel(c, .05, 3.6, 2.7, bronze, .04)
    for i in (-1, 1):
        w.panel(c+i*.85, .2, 1.3, 2.35, room if i > 0 else dark, .08)
    w.box(c, 2.95, 4.4, 1.15, .22, bronze, .6)
    m.light(*w.pt(c, 2.6, .8), 4, "ffbd82")
    # Entry under the south bay.
    w.panel(4, .05, 1.5, 2.5, bronze, .04)
    w.panel(4, .2, 1.1, 2.2, dark, .08)
    # Glazed top floor behind its terrace.
    p = m.wall((17, -2.77), (17, 13.25))
    for i in range(8):
        p.panel(1.3+1.92*i, 15.05, 1.62, 2.75, room if i in (2, 5) else blue, .05)
    p.box(p.length/2, 18.9, p.length, .3, .28, coping, -.15)
    # Planted beds bracket the terrace.
    for x in (17.95, 21.7):
        for y, d in ((-.55, 3.5), (9.55, 6.2)):
            m.box(x, y, 14.9, 1.1, d, .55, bronze, top=soil, bottom=False)
            if m.detail:
                for i in range(int(d/.85)):
                    m.column(x, y-d/2+.5+.85*i, 15.45, .3, .5, grass, 5, .12)
    if m.detail:
        for x, y in ((19.9, .2), (19.6, 4.6), (20, 10.8)):
            m.column(x, y, 15.5, .55, .08, "a9764f", 8)
            m.column(x, y, 14.9, .07, .6, bronze, 5, cap=False)
            for q in (-1, 1):
                m.box(x, y+q*.95, 14.9, .6, .55, .7, "c9b08e", bottom=False)


def roof(m):
    m.prism(UPPER, 0, DECK, flank, membrane)
    walls = list(edges(UPPER))
    for i, (a, b) in enumerate(walls):
        if i:
            parapet(m, a, b, DECK, 20.2, flank)
        else:
            parapet(m, a, b, DECK, 20.2, "c5c7c5", "c5c7c5")
        r = m.wall(a, b)
        m.wire(r.pt(0, RAIL, -.15), r.pt(r.length, RAIL, -.15), .04, "34383c")
        if m.detail:
            m.wire(r.pt(0, 20.56, -.15), r.pt(r.length, 20.56, -.15), .025, "34383c")
            n = max(1, round(r.length/2.4))
            for k in range(n):
                q = r.length*k/n
                m.wire(r.pt(q, 20.2, -.15), r.pt(q, RAIL, -.15), .035, "34383c")
    # The metal-faced front of the fifth floor.
    p = m.wall(NP, SP)
    p.panel(p.length/2, 14.42, p.length-.06, 5.7, "b9bcbb", .02)
    # Pale and grey terrace paving.
    floor = [frame(s, d) for s, d in ((.45, 5.4), (13.25, 5.4), (13.25, 23.4), (5.57, 23.4),
                                      (5.57, 28.55), (.45, 28.55))]
    m.cap(floor, DECK+.03, "d3cfc5" if m.detail else "bab9b4")
    if m.detail:
        for i in range(10):
            for j in range(14 if i > 3 else 18):
                if (i+j) % 2:
                    m.cap(patch(1.09+1.28*i, 6.04+1.286*j, 1.28, 1.286), DECK+.06, "a0a3a2")
    # South stair bulkhead.
    m.prism(patch(10.6, 13.6, 5.4, 2.7), DECK, 22.15, white, soil)
    if m.detail:
        d = m.wall(frame(7.9, 14.95), frame(7.9, 12.25))
        d.panel(1.35, DECK+.1, 1, 2.05, bronze, .04)
    # Rooftop bar: painted brick service rooms and an open steel canopy.
    a, b = PAVILION[0], PAVILION[1]
    a2, b2 = along(a, PAVILION[5], .27), along(b, PAVILION[2], .39)
    m.prism([a2, b2]+PAVILION[2:], DECK, 21.75, white, False)
    m.prism(PAVILION, 21.75, 22.05, bronze, "6b625a", bottom=True)
    for q in (a, along(a, b, .5), b):
        x, y = q[0]+.25, q[1]+(.02 if q == a else .14)
        m.box(x, y, DECK, .2, .2, 2.15, bronze, top=False, bottom=False)
    back = m.wall(a2, b2)
    back.box(3.4, DECK, 5, .8, 1.05, "d8cfc0", 1.35, "f0ebe2")
    for i in range(3):
        back.panel(1.6+1.8*i, 20.75, 1.1, .5, room, .05)
    m.light(*back.pt(3.4, 21.5, 1.8), 4, "ffb86f")
    # Ducts and curbs on the bar roof, then condenser rows to the north.
    duct = "a3aaad"
    for x, y, u, v, t in ((2.2, -2.3, 3.4, .8, 1.25), (6.8, -.9, 4.6, .9, .43), (9.6, 1.4, 1, 3.6, .1)):
        m.box(x, y, 22.05, u, v, TOP-22.05, duct, t, bottom=False)
    m.box(5.6, 1.9, 22.05, 3.8, 2, .22, white, .43, soil, False)
    for y in (8.6, 10.9):
        if m.detail:
            for i in range(3):
                x = 8.55+1.6*i
                m.box(x, y, DECK, 1.4, .95, 1.2, "aeb4b6", top="d8dcdc", bottom=False)
                for q in (-.33, .33):
                    m.column(x+q, y, 20.8, .26, .05, "42494d", 8)
        else:
            m.box(10.15, y, DECK, 4.6, .95, 1.2, "aeb4b6", top="b0b5b6", bottom=False)
    if m.detail:
        for i, (s, d) in enumerate(((2.2, 8), (2.2, 11.5), (2.2, 15), (2.2, 18.5), (5.4, 8), (5.4, 11.5),
                                    (5.4, 15), (9.6, 8.2), (6.2, 18.8), (10.6, 18.8))):
            m.prism(patch(s, d, .9, 1.3), 20.25, 20.33, "9a6746", bottom=True)
            for q in (-1, 1):
                m.prism(patch(s+q*.95, d, .6, 1.2), DECK, 20.25, "e9e5da" if i % 3 else "9db3b2")


def build(m):
    connecticut(m)
    roof(m)
    eighteenth(m)
    m.prism(COURT, 0, 7, flank, "8c8a85")
    m.prism(TAIL, 0, 4.2, flank, "a78e80")
    # Plain rear windows above the garden and the light court.
    w = m.wall((-.02, 8.55), (-13.61, 2.21))
    for f in range(5):
        for i in range(5):
            pane(m, w, 1.6+2.95*i, 1.5+3.6*f, 1.15, 1.8, occupied(4, f, i))
    w = m.wall((6.7, 12.78), (6.7, 6.2))
    for f in range(3):
        for i in range(2):
            pane(m, w, 1.9+2.8*i, 8.3+3.6*f, 1.2, 1.8, occupied(5, f, i))
    w = m.wall((17, -2.77), (22.71, -2.79))
    for f in range(3):
        pane(m, w, 3.9, 4.6+3.45*f, .8, 1.95, occupied(6, f, 1))
