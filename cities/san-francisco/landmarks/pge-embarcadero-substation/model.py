"""PG&E Embarcadero Substation, 1973. Local metres. See source.json.

+X runs along Folsom toward Fremont. +Y faces Folsom. The ground at the
anchor is 12.4 m in the city's relief, so a survey elevation of 46.0 m is 33.6.
"""
from math import cos, sin, pi
from random import Random

from art import glass, lit, metal

PLACE = dict(
    name="PG&E Embarcadero Substation",
    at=[-122.3934443, 37.787529], angle=44.85, group="building", order=95,
    view=[-1, 4, 16, 18.05, 56, 158], detail=60,
    replace=[[[-16.9, -35.8], [14.4, -35.8], [14.4, 34.9], [-16.9, 34.9]]],
)

WEST, EAST, SOUTH, NORTH = -16.45, 13.85, -35.35, 34.45
BASE, ROOF, PARAPET = -4.5, 33.6, 34.8
BAYS = (-30.75, -6.6, 10.75)            # south end of each raised vent bay
PANEL, GAP = 4.75, .25                  # three precast panels to a bay
BAY = 3*PANEL+2*GAP
PYLON = (-4.75, 2.25)                   # projecting shaft above the garage
GARAGE = (-4., 1.3)
DOOR = (5.4, 6.7)
STREET = -1.75                          # just below the Folsom sidewalk
JOINTS = (4.5, 11.2, 17.9, 24.6)

CONCRETE, PALE, SHADE = "cfcbc0", "dad6cb", "c0bbaf"
GROOVE, SLOT, GAPS = "99938a", "56534d", "817c73"
MEMBRANE, DECK = "bab8b2", "cac8c1"


def build(m):
    rng = Random(1973)
    ring = [(WEST, SOUTH), (EAST, SOUTH), (EAST, NORTH), (WEST, NORTH)]
    south, east, north, west = m.walls(ring)

    def flutes(w, a, b, z, top, out):
        """Uneven board-like ribs. Close up, a few stand proud of the sheet."""
        if not m.detail:
            n = max(1, round((b-a)/2.4))
            step = (b-a)/n
            for i in range(n):
                w.panel(a+(i+.72)*step, z, step*.2, top-z, SHADE, out+.04)
            return
        s, k = a, 0
        while s < b-.3:
            wide = rng.choice((.32, .42, .5, .62, .74))
            end = min(s+wide, b)
            if k % 4 == 1 and end-s > .25:
                tone = rng.choice((PALE, CONCRETE))
                o = out+.13
                w.panel((s+end)/2, z, end-s, top-z, tone, o)
                m.quad(w.pt(s, z, out), w.pt(s, z, o), w.pt(s, top, o), w.pt(s, top, out), SHADE)
                m.quad(w.pt(end, z, o), w.pt(end, z, out), w.pt(end, top, out), w.pt(end, top, o), SHADE)
            if end < b-.2:
                w.panel(end+.045, z, .09, top-z, GROOVE, out+.03)
            s, k = end+.09, k+1

    def sheet(w, a, b, z, top, out=0.):
        w.panel((a+b)/2, z, b-a, top-z, CONCRETE, out)
        flutes(w, a, b, z, top, out)
        if m.detail:
            for joint in JOINTS:
                if z+.3 < joint < top-.3:
                    w.panel((a+b)/2, joint, b-a, .07, GROOVE, out+.15)

    def flare(w, a, b, z, top, inner, outer, ends=True):
        """The concrete sweeps outward to meet the fascia."""
        steps = 3 if m.detail else 1
        path = [(inner+(outer-inner)*(1-cos(pi/2*i/steps)), z+(top-z)*sin(pi/2*i/steps))
                for i in range(steps+1)]
        for (o, lo), (p, hi) in zip(path, path[1:]):
            m.quad(w.pt(a, lo, o), w.pt(b, lo, o), w.pt(b, hi, p), w.pt(a, hi, p), SHADE)
            if ends:
                m.quad(w.pt(a, lo, 0), w.pt(a, lo, o), w.pt(a, hi, p), w.pt(a, hi, 0), SHADE)
                m.quad(w.pt(b, lo, o), w.pt(b, lo, 0), w.pt(b, hi, 0), w.pt(b, hi, p), SHADE)

    def block(w, a, b, z, top, out, tint=CONCRETE, cap=None, inside=0.):
        """A projecting sheet with returns to the wall."""
        for s, near, far in ((a, inside, out), (b, out, inside)):
            m.quad(w.pt(s, z, near), w.pt(s, z, far), w.pt(s, top, far), w.pt(s, top, near), SHADE)
        m.quad(w.pt(a, top, out), w.pt(b, top, out), w.pt(b, top, inside), w.pt(a, top, inside), cap or PALE)
        m.quad(w.pt(a, z, inside), w.pt(b, z, inside), w.pt(b, z, out), w.pt(a, z, out), SLOT)
        w.panel((a+b)/2, z, b-a, top-z, tint, out)

    def cornice(w, a, b, reach):
        """A deep fascia with dark drainage slots behind it."""
        flare(w, a, b, 29.9, 31.6, 0, reach-.18)
        block(w, a, b, 31.6, ROOF+.05, reach)
        flutes(w, a, b, 31.6, ROOF+.05, reach)
        if m.detail:
            n = max(1, round((b-a)/1.15))
            for i in range(n):
                s = a+(i+.5)*(b-a)/n
                x, y = w.xy(s, reach*.5)
                m.quad(*[(*w.xy(s+u, reach*.5+v), ROOF+.09) for u, v in
                         ((-.17, .24), (.17, .24), (.17, -.24), (-.17, -.24))], GAPS)
                m.quad(w.pt(s-.15, 30.7, .3), w.pt(s+.15, 30.7, .3),
                       w.pt(s+.15, 31.62, reach+.01), w.pt(s-.15, 31.62, reach+.01), SLOT)

    # Rear wall has a plain parapet and no projecting cornice.
    sheet(south, 0, south.length, BASE, PARAPET)

    # Fremont Street and its matching side. Three vent bays rise on each.
    for w, forward in ((east, True), (west, False)):
        def span(y):
            a, b = ((y-SOUTH, y+BAY-SOUTH) if forward else (NORTH-y-BAY, NORTH-y))
            return a, b
        bays = sorted(span(y) for y in BAYS)
        cursor = 0
        for a, b in bays:
            sheet(w, cursor, a, BASE, 30.6)
            cornice(w, cursor, a, .85)
            sheet(w, a, b, BASE, 7.1)
            w.panel((a+b)/2, 7.1, b-a, 29.4, GAPS, .02)
            for i in range(3):
                p = a+i*(PANEL+GAP)
                q = p+PANEL
                block(w, p, q, 7.1, 30.6, .9)
                sheet(w, p, q, 7.1, 29.6, .9)
                flare(w, p, q, 29.6, 30.6, .9, 1.27)
                block(w, p, q, 30.6, 36.6, 1.27)
                flutes(w, p, q, 30.6, 36.6, 1.27)
            cursor = b
        sheet(w, cursor, w.length, BASE, 30.6)
        cornice(w, cursor, w.length, .85)

    # Folsom front. S grows from Fremont toward the public plaza.
    def s(x):
        return EAST-x
    g0, g1, d0, d1 = s(GARAGE[1]), s(GARAGE[0]), s(DOOR[1]), s(DOOR[0])
    p0, p1 = s(PYLON[1]), s(PYLON[0])
    head, lintel = 4.85, 1.75
    sheet(north, 0, d0, BASE, 30.6)
    sheet(north, d0, d1, lintel, 30.6)
    sheet(north, d1, g0, BASE, 30.6)
    sheet(north, g1, north.length, BASE, 30.6)
    for a, b, top, deep, tint in ((g0, g1, head, 1.3, metal("4b494b")), (d0, d1, lintel, 1.1, glass("35383b"))):
        m.quad(north.pt(a, BASE, 0), north.pt(a, BASE, -deep), north.pt(a, top, -deep), north.pt(a, top, 0), SHADE)
        m.quad(north.pt(b, BASE, -deep), north.pt(b, BASE, 0), north.pt(b, top, 0), north.pt(b, top, -deep), SHADE)
        north.panel((a+b)/2, BASE, b-a, top-BASE, tint, -deep)
        m.quad(north.pt(a, top, -deep), north.pt(b, top, -deep), north.pt(b, top, 0), north.pt(a, top, 0), SLOT)
    if m.detail:
        for i in range(17):
            north.panel((g0+g1)/2, STREET+.35+i*.37, g1-g0, .07, metal("716e6e"), -1.26)

    cornice(north, -.85, p0, .95)
    cornice(north, p1, north.length+.85, .95)
    block(north, p0, p1, head, 30.6, .85)
    sheet(north, p0, p1, head, 29.7, .85)
    flare(north, p0, p1, 29.7, 30.7, .85, 1.3)
    block(north, p0, p1, 30.7, 39.3, 1.3, inside=.85)
    flutes(north, p0, p1, 30.7, 39.3, 1.3)

    # Swept entrance hood, blank name band and the three cube lamps.
    h0, h1 = s(7.2), s(4.9)
    flare(north, h0, h1, 3.25, 2.55, .02, .95)
    block(north, h0, h1, lintel+.05, 2.55, .95)
    block(north, s(4.75), s(2.35), .1, .85, .3, PALE)
    if m.detail:
        for x in (3.95, 3.15):
            north.panel(s(x), .1, .05, .75, GROOVE, .33)
        for i in range(1, 5):
            north.panel(h0+(h1-h0)*i/5, lintel+.05, .06, .75, GROOVE, .98)
    for x in (8.1, 3.75, -5.6):
        north.box(s(x), 1.95, .5, .5, .62, glass("4e4641"), .38)
        north.box(s(x), 1.88, .3, .3, .07, lit("ffcf91"), .38)
        px, py = north.xy(s(x), .9)
        m.light(px, py, STREET+.8, 4.2, "ffc27c")

    # Main roof with open, braced wells behind the Folsom cornice.
    wells = [((-15.6, 29.9), (-10.6, 33.7), True), ((-9.0, 29.9), (-5.0, 33.7), False),
             ((6.95, 29.9), (13.0, 33.7), True)]
    holes = [[(x0, y0), (x0, y1), (x1, y1), (x1, y0)] for (x0, y0), (x1, y1), _ in wells]
    m.cap(ring, ROOF, MEMBRANE, holes)
    for hole, ((x0, y0), (x1, y1), braced) in zip(holes, wells):
        m.sides(hole, 31.5, hole, ROOF, SHADE)
        m.cap(hole[::-1], 31.5, "5f5d59")
        if braced:
            for a, b in (((x0, y0), (x1, y1)), ((x0, y1), (x1, y0))):
                m.beam((*a, 33.35), (*b, 33.35), .15, DECK, 4)

    def kerb(x0, y0, x1, y1, top=PARAPET):
        m.box((x0+x1)/2, (y0+y1)/2, ROOF, x1-x0, y1-y0, top-ROOF, CONCRETE, top=PALE, bottom=False)

    kerb(WEST, SOUTH+.02, EAST, SOUTH+.42)
    kerb(WEST, NORTH-.42, PYLON[0], NORTH)
    kerb(PYLON[1], NORTH-.42, EAST, NORTH)
    edges = [SOUTH+.42]+[e for y in BAYS for e in (y, y+BAY)]+[NORTH-.42]
    for a, b in zip(edges[::2], edges[1::2]):
        kerb(WEST, a, WEST+.4, b)
        kerb(EAST-.4, a, EAST, b)

    # Vent housings, equipment room, lift and stair tops, and roof hatch.
    def house(x0, y0, x1, y1, top, wall=CONCRETE, cover=DECK):
        m.box((x0+x1)/2, (y0+y1)/2, ROOF, x1-x0, y1-y0, top-ROOF, wall, top=cover, bottom=False)

    for y in BAYS:
        house(9.4, y, 13.45, y+BAY, 37.4)
        house(13.45, y, 13.85, y+BAY, 38.1, cover=PALE)
        house(-16.05, y, -12.2, y+BAY, 37.4)
        house(-16.45, y, -16.05, y+BAY, 38.1, cover=PALE)
    house(-6.15, 7.6, 5.8, 23.6, 38.4)
    house(-6.15, 23.6, -5.85, 28.8, 38.4, cover=PALE)
    house(5.5, 23.6, 5.8, 27.8, 38.4, cover=PALE)
    house(2.25, 27.8, 5.75, 33.3, 38.3)
    house(-4.75, 26.4, 2.25, 33.4, 38.4)
    house(-10.3, -17.1, -4.1, -12.6, 36.6)
    # Rim behind the tall Folsom shaft.
    m.box(-1.25, 34.35, ROOF, 7, 1.9, 39.3-ROOF, CONCRETE, top=PALE, bottom=False)
    for x in (-4.6, 2.1):
        m.box(x, 29.9, 38.4, .3, 7, .9, CONCRETE, top=PALE, bottom=False)
    # Two capped vents stand above the equipment room.
    for x, y, top in ((.25, 15.7, 41.55), (5.45, 13.55, 40.4)):
        m.column(x, y, 38.4, .2, top-.5-38.4, metal("85878a"), 6)
        m.column(x, y, top-.5, .55, .5, metal("a5a6a4"), 8)
