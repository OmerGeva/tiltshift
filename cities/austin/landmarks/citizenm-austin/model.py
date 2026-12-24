"""citizenM Austin Downtown · 617 Colorado Street, Austin, Texas."""
from math import pi

from art import (clear_glass, glass, lit, metal, pavers, rectangle, warm, washed, water, window)

PLACE = {'name': 'citizenM Austin Downtown',
 'at': [-97.7435917, 30.2690697],
 'angle': -18.2,
 'group': 'building',
 'order': 64,
 'view': [-2, 1, 31, 19.0, 39, 167],
 'detail': 60,
 'replace': [[0, 0, 3, 3]],
 'anchor': [-3, 0, 62.5]}

# The survey outline is an L. Local Y runs up Colorado Street, X along Seventh.
WEST, EAST, NORTH, SOUTH = -16.1, 18.7, 13.1, -14.4
SPLIT = -7.6            # silver Colorado slab | charcoal wing
STEM = .3               # east face of the tall south leg
NOTCH, ANNEX = -1.8, 12.6
SOFFIT, ROOMS, RISE = 4.6, 9.6, 3.35
DECK, TOP = 56.6, 60.8

SILVER = metal("a9b3bb")
PALE = "bcc4ca"
CHAR = metal("454c55")
DARK = "383e46"
RIB = metal("5c656e")
TEAL = glass("3f7582")
RED = "c8202f"


def occupied(face, bay, floor):
    """The same irregular set of rooms is lit at both levels of detail."""
    return (bay*37 + floor*58 + bay*floor*11 + face*29) % 17 < 6


def room(face, bay, floor):
    return (warm if (bay+2*floor+face) % 3 else window)("527d83")


def joints(w, z, top, rise, run, tint, out=.08):
    """Fine reveals between the metal cladding sheets."""
    for j in range(1, round((top-z)/rise)):
        w.panel(w.length/2, z+j*rise, w.length, .2, tint, out)
    n = round(w.length/run)
    for i in range(1, n):
        w.panel(i*w.length/n, z, .2, top-z, tint, out+.05)


def parapet(m, ring, inner, roof, top, tint, coping):
    """A real recessed roof, with inward faces and a level coping."""
    m.cap(inner, roof, "c9cac6")
    n = len(ring)
    for i in range(n):
        k = (i+1) % n
        a, b, c, d = ring[i], ring[k], inner[k], inner[i]
        m.quad((*c, roof), (*d, roof), (*d, top), (*c, top), tint)
        m.quad((*a, top), (*b, top), (*c, top), (*d, top), coping)


def colorado_slab(m):
    """Silver picture frame around a ten-bay glass wall, raised over the pavement."""
    plan = [(WEST+.62, SOUTH), (SPLIT, SOUTH), (SPLIT, NORTH), (WEST+.62, NORTH)]
    m.prism(plan, SOFFIT, DECK, SILVER, pavers("bdb9b0"), bottom=True)
    west = m.wall((WEST, NORTH), (WEST, SOUTH))
    L = west.length
    edge = .72
    # Outer frame, projecting beyond the glass.
    for s in (edge/2, L-edge/2):
        west.box(s, SOFFIT, edge, .66, DECK-SOFFIT, SILVER, -.33)
    west.box(L/2, DECK-.9, L-2*edge, .66, .9, SILVER, -.33)
    west.box(L/2, SOFFIT, L-2*edge, .66, .62, SILVER, -.33)
    skin = -.57
    west.panel(L/2, ROOMS, L-2*edge, DECK-.9-ROOMS, TEAL, skin)
    unit = (L-2*edge)/11
    # The bay at the Seventh Street corner is twice as wide.
    bays = [(edge+unit, 2*unit)]+[(edge+(i+2.5)*unit, unit) for i in range(9)]
    rows = [(ROOMS+j*RISE, RISE) for j in range(12)]+[(ROOMS+12*RISE, DECK-.9-ROOMS-12*RISE)]
    for i, (s, w) in enumerate(bays):
        for j, (z, h) in enumerate(rows):
            if occupied(0, i, j):
                west.panel(s, z+.72, w-.34, min(2.42, h-1), room(0, i, j), skin+.04)
            if m.detail:
                # Low dark glass guards sit in front of each full-height window.
                west.panel(s, z+.3, w-.2, .52, glass("23444d"), skin+.07)
                if not i or j == 12:
                    west.panel(s, z+.3, .07, h-.4, "51646b", skin+.09)
        if i:
            left = s-w/2
            if m.detail:
                west.box(left, ROOMS, .22, .4, DECK-.9-ROOMS, SILVER, -.38)
            else:
                west.panel(left, ROOMS, .24, DECK-.9-ROOMS, SILVER, -.3)
    for j, (z, h) in enumerate(rows):
        if m.detail:
            west.box(L/2, z-.15, L-2*edge, .46, .36, SILVER, -.36)
        else:
            west.panel(L/2, z-.15, L-2*edge, .36, SILVER, -.28)
    # Lounge level: wine-red guards below individually lit panes.
    west.panel(L/2, SOFFIT+.62, L-2*edge, ROOMS-.15-SOFFIT-.62, glass("3b2f2d"), skin)
    west.panel(L/2, SOFFIT+.62, L-2*edge, 1.5, glass("571a25"), skin+.09)
    for i in range(11):
        s = edge+(i+.5)*unit
        if i not in (3, 7, 10):
            west.panel(s, 7.05, unit-.55, 1.72, warm("9b7551"), skin+.05)
        if m.detail:
            west.panel(edge+i*unit, SOFFIT+.62, .1, 4.2, "2e2c2d", skin+.12)
            if i > 2:
                west.box(s, 8.16, .3, .22, .42, lit("ffdca0"), skin+.2)
    # Solid silver ends. One narrow red reveal marks the seam to the south.
    for w in (m.wall((SPLIT, NORTH), (WEST+.62, NORTH)), m.wall((WEST+.62, SOUTH), (SPLIT, SOUTH))):
        if m.detail:
            joints(w, SOFFIT, DECK, 2*RISE, 2.8, "a0aab2")
    south = m.wall((WEST, SOUTH), (SPLIT, SOUTH))
    south.panel(south.length-.48, SOFFIT, .96, DECK-SOFFIT, washed(RED), .09)
    # Blank red sign panels. The lettering and trademark are left out.
    south.box(2.5, 50.3, 2.1, .22, 2.2, lit(RED), .16)
    north = m.wall((SPLIT, NORTH), (WEST, NORTH))
    north.box(north.length-2.5, 50.3, 2.1, .22, 2.2, lit(RED), .16)


def charcoal_wing(m):
    """Taller L-shaped wing. Ribs on Seventh, mostly blank toward its neighbours."""
    face = NORTH-.55
    ring = [(SPLIT, SOUTH), (STEM, SOUTH), (STEM, NOTCH), (EAST, NOTCH), (EAST, face), (SPLIT, face)]
    inner = [(SPLIT+.4, SOUTH+.4), (STEM-.4, SOUTH+.4), (STEM-.4, NOTCH+.4),
             (EAST-.4, NOTCH+.4), (EAST-.4, face-.4), (SPLIT+.4, face-.4)]
    low = ROOMS-.35
    m.prism(ring, low, TOP, CHAR, cap=False, bottom=True)
    parapet(m, ring, inner, TOP-1.35, TOP, "777e83", RIB)
    # The south leg continues down over the pale service wall.
    m.prism([(SPLIT, SOUTH), (STEM, SOUTH), (STEM, NOTCH), (SPLIT, NOTCH)], SOFFIT, low, CHAR,
            cap=False, bottom=True)

    a, b = SPLIT+.6, EAST
    w = m.wall((b, face), (a, face))
    L, edge = w.length, .5
    for s in (edge/2, L-edge/2):
        w.box(s, low, edge, .55, TOP-low, CHAR, .275)
    for z, h in ((low, .55), (TOP-.75, .75)):
        w.box(L/2, z, L-2*edge, .55, h, CHAR, .275)
    unit = (L-2*edge)/11
    for i in range(11):
        s = edge+(i+.5)*unit
        # Windows form continuous vertical strips; louvres fill the top two storeys.
        high = i in (5, 6, 7)
        w.panel(s, ROOMS+.2, unit-.75, 12*RISE-.2, glass("61848d"), .05)
        w.panel(s, ROOMS+12*RISE, unit-.3, TOP-.75-ROOMS-12*RISE, DARK, .05)
        if high:
            w.panel(s, ROOMS+12*RISE+.55, unit-.75, 2.6, glass("61848d"), .09)
        for j in range(12):
            z = ROOMS+j*RISE
            if occupied(1, i, j):
                w.panel(s, z+.62, unit-.8, 2.55, room(1, i, j), .1)
            if m.detail:
                w.panel(s, z+.02, unit-.3, .52, DARK, .13)
        if i:
            if m.detail:
                w.box(s-unit/2, low+.55, .24, .4, TOP-1.3-low, RIB, .2)
            else:
                w.panel(s-unit/2, low+.55, .26, TOP-1.3-low, RIB, .3)
    # Twelve pairs of rooms look south over the low annex.
    court = m.wall((STEM, NOTCH), (EAST, NOTCH))
    for i, s in enumerate((1.45, 4.15)):
        for j in range(1, 13):
            z = ROOMS+j*RISE+.7
            court.panel(s, z, 1.75, 1.85, room(2, i, j) if occupied(2, i, j) else glass("547c79"), .07)
            if m.detail:
                court.box(s, z-.13, 1.95, .2, .13, RIB, .08)
    if m.detail:
        leg = m.wall((SPLIT, SOUTH), (STEM, SOUTH))
        joints(leg, SOFFIT, TOP, RISE, 2.7, "4f5760")
        joints(m.wall((STEM, SOUTH), (STEM, NOTCH)), 13.2, TOP, RISE, 3.1, "4d555e")
        joints(court, 13.2, TOP, RISE, 3.1, "4d555e")
        joints(m.wall((EAST, NOTCH), (EAST, face)), low, TOP, RISE, 3, "4d555e")


def street_level(m):
    """Recessed lobby, plain Seventh Street wall and loading court."""
    # The lounge band on Seventh is set back beneath the upper wing.
    m.prism(rectangle((SPLIT+EAST-.5)/2, 5.1, EAST-.5-SPLIT, 13.8), 5.2, ROOMS-.35,
            glass("332f34"), cap=False)
    band = m.wall((EAST-.5, 12), (SPLIT, 12))
    n = 11
    for i in range(n):
        s = band.length*(i+.5)/n
        if i not in (2, 6):
            band.panel(s, 6.05, band.length/n-.6, 2.35, warm("77574d"), .05)
        if m.detail:
            band.box(s-band.length/n/2, 5.3, .13, .2, 3.95, "29292c", .1)
    # Colour field only: the commissioned mural itself is not reproduced.
    m.prism([(-4.6, NOTCH), (EAST-.35, NOTCH), (EAST-.35, 12.55), (-4.6, 12.55)], -2.6, 5.3,
            washed("c99474"), "9d9c96")
    seventh = m.wall((EAST-.35, 12.55), (-4.6, 12.55))
    seventh.panel(seventh.length/2, -1.6, seventh.length, 2.15, "8e5647", .05)
    seventh.panel(seventh.length/2, 5, seventh.length, .18, lit("ffd873"), .07)
    # Lobby glass wraps the corner behind one round column.
    m.prism([(-11.6, -9.4), (SPLIT, -9.4), (SPLIT, NOTCH), (-4.6, NOTCH), (-4.6, 9.2), (-11.6, 9.2)],
            -2.6, SOFFIT, glass("3a3334"), cap=False)
    m.prism([(-13.9, -13.7), (STEM-.4, -13.7), (STEM-.4, NOTCH), (SPLIT, NOTCH), (SPLIT, -9.4), (-13.9, -9.4)],
            -2.6, SOFFIT, "d5cdbd", cap=False)
    lobby = m.wall((-11.6, 9.2), (-11.6, -9.4))
    for i in range(7):
        s = lobby.length*(i+.5)/7
        if i in (0, 1, 3, 4):
            lobby.panel(s, .55, 2.05, 3.05, warm("8d6550"), .06)
        if m.detail:
            lobby.box(s-lobby.length/14, 0, .14, .18, SOFFIT, "2c2b2d", .07)
    # A glazed entrance box opens north, glowing red.
    m.box(-8.2, 10.05, -.4, 3.9, 1.7, 3.65, "2b2a2d")
    door = m.wall((-6.25, 10.9), (-10.15, 10.9))
    for s in (1.05, 2.85):
        door.panel(s, .4, 1.55, 2.35, lit("d5283a"), .05)
    m.column(-14.75, 11.65, -.6, .48, SOFFIT+.6, "b5b2aa", 12 if m.detail else 6, cap=False)
    m.light(-8.2, 12.2, 1.2, 5.5, "ff4d4b")
    m.light(6, 13.8, 3.6, 8, "ffcf79")
    m.light(-13.6, 2, 3.4, 6.5, "ffca8a")
    if m.detail:
        for x, y in ((-10.4, 12), (-8.2, 12.2), (-6, 12), (-12.8, 6), (-12.8, 2), (-12.8, -2)):
            m.box(x, y, 3.35, .34, .34, .55, lit("ffe0a4"))
            m.box(x, y, 3.9, .05, .05, .7, "303033", top=False, bottom=False)
        gate = m.wall((-13.9, -9.4), (-13.9, -13.7))
        gate.panel(2.2, .1, 2.9, 2.7, "895641", .06)
        for y in (-7.4, -2.5, 2.4):
            m.box(-13.6, y, -.4, .7, 3.6, .72, "77756f", top="5f7a4a")
            for k in (-1.1, 0, 1.1):
                m.column(-13.6, y+k, .32, .34, .62, "6d8752", 5, .08)
    # Two-step back-of-house annex stands over an open loading bay.
    for y0, y1, top in ((-14.1, -10.5, 10.9), (-10.5, NOTCH, 13.2)):
        ring = [(STEM, y0), (ANNEX, y0), (ANNEX, y1), (STEM, y1)]
        m.prism(ring, 4.9, top, CHAR, "cfcec6", bottom=True)
        if m.detail:
            m.edge([(x*.985+.1, y) for x, y in ring], top+.05, .13, RIB, 4)
    m.box(7, -4, -2.6, 10.6, 4.2, 7.5, "b9b6ad", top=False, bottom=False)
    for x in (1.1, 6.7, 12):
        m.box(x, -13.5, -2.6, .55, .55, 7.5, "b3b1aa", top=False, bottom=False)
    if m.detail:
        m.box(3, -12.4, 10.9, 1.5, 1.2, .95, "b8bdbc")
        m.column(8.6, -12.2, 10.9, .3, .55, "8c9394", 8)


def pool_terrace(m):
    """Sun deck shown by the 2025 overhead: a long pool parallel to Colorado."""
    z = DECK
    x, y, w, d = -12.1, 1.2, 3.1, 14.2
    m.box(x, y, z, w+.5, d+.5, .13, "e3e1d8", bottom=False)
    m.box(x, y, z+.13, w, d, .05, water("319db0"), bottom=False)
    rim = [(SPLIT, NORTH-.15), (WEST+.15, NORTH-.15), (WEST+.15, SOUTH+.15), (SPLIT, SOUTH+.15)]
    for a, b in zip(rim, rim[1:]):
        wall = m.wall(a, b)
        wall.panel(wall.length/2, z, wall.length, 1.42, clear_glass("b9dedf"), 0)
        if m.detail:
            n = round(wall.length/2.3)
            for i in range(n+1):
                wall.box(.06+(wall.length-.12)*i/n, z, .07, .1, 1.05, "7b8588", -.09)
    # Bar and shade canopies in the charcoal wall.
    back = m.wall((SPLIT, NORTH-.6), (SPLIT, SOUTH))
    back.panel(5, z+.1, 5.6, 2.3, "7c3438", .06)
    back.panel(20.8, z+.1, 3.7, 2.3, warm("a4473f"), .06)
    for s, q in ((5, 6.2), (20.8, 4.2)):
        back.box(s, z+2.6, q, 1.1, .16, "394047", .55)
    for px, py in ((-14.1, 11.1), (-11.4, 11.1), (-14, -8.9), (-11.2, -8.9)):
        m.column(px, py, z+2.15, 1.5, .55, RED, 4, .08, phase=pi/4)
        if m.detail:
            m.box(px, py, z, .08, .08, 2.25, "d8d8d2", top=False, bottom=False)
            m.box(px, py, z, .85, .85, .72, "52575a")
    if m.detail:
        for i in range(7):
            q = -4.8+i*1.95
            m.box(-9.25, q, z+.24, 1.75, .66, .13, "f1f0eb")
            m.box(-8.55, q, z+.37, .16, .66, .46, "f1f0eb")
            m.box(-14.95, q, z+.2, .72, .68, .22, RED if i % 2 else "eceae3")
            m.box(-15.27, q, z+.42, .13, .68, .5, RED if i % 2 else "eceae3")
        for q in (-11.6, -13.2):
            m.box(-12, q, z+.35, 4.6, .5, .1, "5c5e60")
    for q in (-6.4, 9.6):
        m.tree(-8.7, q, z, 3.1, "elm")
    m.light(x, y, z+.5, 6, "62cfe0")
    m.light(-9, -8, z+2.2, 4.5, "ffb27b")


def roof_plant(m):
    """Service roof: two long air handlers, fan bank, lift head and pale units."""
    z = TOP-1.35
    m.box(-1.2, 8.8, z, 7.2, 2.7, 1.55, "8b949b", bottom=False)
    m.box(7.6, 6.7, z, 6.6, 2.6, 1.55, "8b949b", bottom=False)
    m.box(-1.3, 2.4, z, 3.7, 5.3, 1.7, "c3c7c8", bottom=False)
    m.box(-4.4, -5.6, z, 4.2, 4.6, 1.6, "dcdcd7", bottom=False)
    for y in (3.7, 1.1):
        m.box(5.7, y, z, 7, 1.75, 1.05, "a7adaf", bottom=False)
        if m.detail:
            for i in range(5):
                m.column(3+i*1.35, y, z+1.05, .5, .12, "30373c", 8)
    if m.detail:
        for x, y, w, d, h, c in ((-5.6, 8.5, 1.8, 3.2, .8, "e5e5df"), (-5.6, 2.9, 2.4, 3.8, .65, "d9dad5"),
                                 (13, 4.6, 2.1, 1.7, 1.1, "e2e2dd"), (15.7, 2.6, 1.6, 3.4, .9, "c5cacb"),
                                 (15.4, 9.4, 2, 1.4, .8, "e2e2dd"), (12.2, .8, 2.3, 1.2, .9, "aeb5b7"),
                                 (-3.4, -11.2, 3, 2, .7, "9ca4a7")):
            m.box(x, y, z, w, d, h, c, bottom=False)
        for y in (5.25, -.45):
            m.box(8.5, y, z+.25, 13, .22, .22, "e9e9e5")
        m.box(-2.6, -4.6, z+.25, .24, 8.6, .22, "e9e9e5")
        m.column(-1.3, 2.4, z+1.7, .75, .16, "454d52", 10)


def build(m):
    street_level(m)
    colorado_slab(m)
    charcoal_wing(m)
    pool_terrace(m)
    roof_plant(m)
