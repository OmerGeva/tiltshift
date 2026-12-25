"""131 Oliver Street. Three joined warehouses: a six-storey mill front with
fire station doors, a five-storey corner block under a roof garden and a
four-storey Romanesque front with a gabled parapet.
"""
from math import hypot
from art import (brick, glass, clear_glass, warm, lit, metal, standing_seam,
                 leaf, edges)
from details import archway, planter
from lofts import segment

# Survey corners, east and north of PLACE. S-P-E is Purchase Street, E-F-N Oliver.
S, P, E = (-3.14, -19.4), (7.18, -10.8), (20.7, -.56)
F, N, T = (11.26, 8.96), (.14, 19.48), (-7.66, 11.24)
W, Q, R = (-19.38, -.04), (-.46, -3.68), (3.46, .52)
MILL, CORNER, ARCHED = 24.0, 20.4, 19.8
FOOT = -.7

PLACE = dict(name="131 Oliver Street", at=[-71.052491, 42.3552279], angle=0,
             group="building", view=[2, -3, 10, 18.95, 54, -58], detail=60,
             replace=[[(-3, -17.4), (6.9, -9.1), (18.6, -.4), (.1, 17.5), (-17.4, 0)]])

ORANGE = brick("a8694f")
RED = brick("a04a3b")
BROWN = brick("875246")
SHADE = brick("6c3f37")
RIB = "a85243"
STONE = "a08a74"
SILL = "b3a08c"
TEAL = metal("55706d")
DARK = metal("3b4f50")
TAR = "595c60"
MEMBRANE = "8d9190"
COPING = metal("83888a")
WOOD = "a3785a"
PANES = ("3c4b53", "44545c", "35444c")


def pane(key):
    """A few occupied rooms, the same ones at both levels of detail."""
    return warm("66706e") if key % 17 in (3, 11) else glass(PANES[key % 3])


def opening(w, s, z, width, h, key, head=None, divisions=2, bars=1, sill=SILL):
    if not w.model.detail:
        w.panel(s, z, width, h, pane(key), .06)
        return
    w.panel(s, z, width, h, TEAL, .05)
    w.panel(s, z+.09, width-.2, h-.17, pane(key), .08)
    for i in range(1, divisions):
        w.panel(s+width*(i/divisions-.5), z+.09, .05, h-.17, TEAL, .1)
    for i in range(1, bars+1):
        w.panel(s, z+h*i/(bars+1), width-.2, .07 if bars == 1 else .05, TEAL, .105)
    if head:
        segment(w, s, z+h-.02, width+.24, .15, .24, head, .13, 4)
    w.box(s, z-.17, width+.24, .24, .16, sill)


def shell(m, ring, top, bases, paints, roof):
    """Outer walls, party walls only above the lower roof, and the roof."""
    for (a, b), z, paint in zip(edges(ring), bases, paints):
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), paint)
    m.cap(ring, top-.02, roof)


def coping(m, a, b, top, depth=.42, h=.2, out=.06, paint=COPING):
    w = m.wall(a, b)
    w.box(w.length/2, top-.02, w.length+.12, depth, h, paint, out)


def mill(m):
    """109 Purchase, with the overhead doors of the fire station."""
    shell(m, [S, P, Q, R, T, W], MILL, [FOOT, CORNER-.1, CORNER-.1, ARCHED-.1, FOOT, FOOT],
          [ORANGE]*6, TAR)
    w = m.wall(S, P)
    pitch = (w.length-1.1)/6
    for floor in range(5):
        for bay in range(6):
            opening(w, .55+pitch*(bay+.5), 5.25+floor*3.74, 1.42, 2.46,
                    floor*7+bay*5+2, ORANGE, 3, 3)
    # Teal ground floor: a side door, two vehicle bays and the entrance.
    w.panel(w.length/2, 0, w.length-.3, 4.55, TEAL, .06)
    for s, wide in ((3.95, 3.7), (8.15, 3.7)):
        w.panel(s, .06, wide, 3.0, metal("6f8a85"), .1)
        w.panel(s, 1.62, wide-.5, .42, glass("48504c"), .13)
        w.panel(s, 3.35, wide, .8, glass("3d4a4d"), .1)
        if m.detail:
            for i in range(1, 5):
                w.panel(s, .06+i*.6, wide, .04, DARK, .125)
            for i in range(1, 4):
                w.panel(s+wide*(i/4-.5), 3.35, .09, .8, TEAL, .13)
                w.panel(s+(wide-.5)*(i/4-.5), 1.62, .14, .42, metal("6f8a85"), .145)
            m.light(*w.pt(s, 3.3, .7), 4.4, "ffd39a")
    w.panel(1.15, .06, 1.1, 2.6, DARK, .1)
    w.panel(1.15, 3.35, 1.1, .8, glass("3d4a4d"), .1)
    w.panel(11.45, .06, 1.5, 3.0, warm("5b5f58"), .1)
    w.panel(11.45, 3.35, 1.5, .8, glass("3d4a4d"), .1)
    w.box(w.length/2, 4.5, w.length+.1, .4, .22, TEAL, .1)
    if m.detail:
        for s in (.3, 1.9, 6.05, 10.3, 12.55, w.length-.25):
            w.box(s, 0, .26, .3, 4.5, TEAL, .1)
        w.box(w.length/2, MILL-.55, w.length, .16, .16, ORANGE, .06)
    # The exposed southwest side has only scattered, narrow openings.
    side = m.wall(W, S)
    for floor in range(5):
        for i, s in enumerate((4.2, 10.4, 16.6, 22.4)):
            if (floor*3+i) % 4 != 1:
                opening(side, s, 5.4+floor*3.74, .85, 2.1, floor*5+i*4+1, ORANGE)
    back = m.wall(T, W)
    for floor in range(5):
        for i in range(4):
            opening(back, back.length*(i+.5)/4, 5.4+floor*3.74, 1.1, 2.1, floor*4+i*7, ORANGE)
    for a, b in ((S, P), (P, Q), (Q, R), (R, T), (T, W), (W, S)):
        coping(m, a, b, MILL)


def corner(m):
    """105 Purchase, brick ribs and string courses around paired bays."""
    shell(m, [P, E, F, Q], CORNER, [FOOT, FOOT, ARCHED-.1, CORNER-.05],
          [RED, RED, RED, RED], MEMBRANE)
    for face, (a, b, groups) in enumerate(((P, E, (1, 2, 2, 2, 1)), (E, F, (1, 2, 2, 1)))):
        w = m.wall(a, b)
        bays = sum(groups)
        pitch = (w.length-.7)/bays
        for floor in range(4):
            z = 5.35+floor*3.75
            for bay in range(bays):
                opening(w, .35+pitch*(bay+.5), z, 1.08, 2.32,
                        floor*11+bay*4+face*9+1, RIB, 1, 1)
            if m.detail:
                w.box(w.length/2, z-.3, w.length+.1, .18, .15, SILL, .03)
        at = 0
        ribs = [.17]
        for n in groups:
            at += n
            ribs.append(.35+pitch*at)
        ribs[-1] = w.length-.17
        for s in ribs:
            w.box(s, 4.75, .3, .22, 14.6, RIB, .02)
        # Glazed shopfront between teal piers. Two bays are occupied at night.
        w.panel(w.length/2, 0, w.length, 4.3, TEAL, .06)
        for bay in range(bays):
            s = .35+pitch*(bay+.5)
            on = (bay+face*3) % 7 in (2, 5)
            w.panel(s, .75, pitch-.42, 2.55, warm("6f7a76") if on else glass("4a5d60"), .1)
            if m.detail:
                w.panel(s, 3.45, pitch-.42, .62, glass("3e4d50"), .1)
                w.box(s-pitch/2, 0, .28, .3, 4.3, TEAL, .09)
        w.box(w.length/2, 4.28, w.length+.3, .5, .28, TEAL, .12)
        w.box(w.length/2, 4.56, w.length+.2, .36, .13, STONE, .08)
        # Corbelled brick under a thin metal cornice.
        w.box(w.length/2, 19.75, w.length+.2, .3, .5, RED, .06)
        if m.detail:
            n = round(w.length/.62)
            for i in range(n):
                w.box((i+.5)*w.length/n, 19.4, .27, .24, .36, RIB, .07)
            for s in (w.length*.25, w.length*.75):
                m.light(*w.pt(s, 4.1, .9), 6, "ffd09a")
        coping(m, a, b, CORNER-.12, .7, .24, .2)


def arcade(m):
    """127-133 Oliver, tiers of paired round-headed windows in broad arches."""
    shell(m, [T, R, F, N], ARCHED, [ARCHED-.05, ARCHED-.05, FOOT, FOOT],
          [BROWN]*4, MEMBRANE)
    w = m.wall(F, N)
    mid = w.length/2
    bays = [(1.55, 2.1, 2), (4.45, 2.6, 2), (mid, 3.4, 3),
            (w.length-4.45, 2.6, 2), (w.length-1.55, 2.1, 2)]
    # Stepped roofline: a low gable over the middle bay.
    outline = [(mid-3.1, ARCHED-.1), (mid+3.1, ARCHED-.1), (mid, ARCHED+1.75)]
    for out, flip in ((.03, False), (-.45, True)):
        p = [w.pt(s, z, out) for s, z in outline]
        m.tri(*(p[::-1] if flip else p), BROWN)
    for lo, hi in ((outline[0], outline[2]), (outline[2], outline[1])):
        for o1, o2, dz in ((.34, -.55, .16),):
            a, b = w.pt(lo[0], lo[1]+dz, o1), w.pt(hi[0], hi[1]+dz, o1)
            c, d = w.pt(hi[0], hi[1]+dz, o2), w.pt(lo[0], lo[1]+dz, o2)
            m.quad(a, b, c, d, COPING)
            e, f = w.pt(lo[0], lo[1]-.1, o1), w.pt(hi[0], hi[1]-.1, o1)
            m.quad(e, f, b, a, COPING)
            g, h = w.pt(lo[0], lo[1]-.1, o2), w.pt(hi[0], hi[1]-.1, o2)
            m.quad(h, g, d, c, COPING)
            m.quad(f, e, w.pt(lo[0], lo[1]-.1, .03), w.pt(hi[0], hi[1]-.1, .03), COPING)
    for lo, hi in ((0, mid-3.1), (mid+3.1, w.length)):
        w.box((lo+hi)/2, ARCHED-.1, hi-lo, .8, .26, COPING, .1)
    for tier in range(3):
        z = 6.2+tier*4.35
        for i, (s, span, count) in enumerate(bays):
            crown = 3.55+(.55 if tier == 2 and count == 3 else 0)
            spring = z+crown-span/2
            if m.detail:
                w.arch(s, z, span, crown, SHADE, .04, 10)
                archway(w, s, spring, span/2, .27, .14, BROWN, STONE, .17, 10)
            gap = span/count
            for j in range(count):
                x = s+gap*(j+.5-count/2)
                key = tier*9+i*5+j*7+6
                tall = 2.75+(.35 if j == 1 and count == 3 else 0)
                if m.detail:
                    w.arch(x, z+.05, .84, tall, TEAL, .075, 6)
                    w.arch(x, z+.12, .68, tall-.15, pane(key), .1, 6)
                    w.panel(x, z+tall*.48, .7, .07, TEAL, .125)
                else:
                    w.panel(x, z+.1, .7, tall-.2, pane(key), .07)
            if m.detail:
                for j in range(count+1):
                    x = s+gap*(j-count/2)
                    w.box(x, z+2.0, .28, .2, .22, STONE, .08)
        w.box(mid, z-.32, w.length, .3, .28, STONE, .06)
    # Round-headed openings in the brick ground floor.
    for i, (s, span, count) in enumerate(bays):
        fill = glass("3b464a")
        if m.detail:
            w.arch(s, .1, span, 4.6, TEAL, .05, 10)
            w.arch(s, .3, span-.3, 4.25, fill, .08, 10)
            w.panel(s, 3.0, span-.2, .12, TEAL, .1)
            w.panel(s, .3, .1, 2.7, TEAL, .1)
            archway(w, s, 4.7-span/2, span/2, .3, .16, BROWN, STONE, .19, 10)
        else:
            w.panel(s, .3, span-.3, 3.6, fill, .06)
    w.panel(mid, .3, 1.5, 2.55, warm("6e6a5d"), .12)
    if m.detail:
        n = 24
        for i in range(n):
            s = (i+.5)*w.length/n
            if abs(s-mid) > 3.1:
                w.box(s, ARCHED-.75, .2, .32, .6, SHADE, .1)
            else:
                rise = 1.75*(1-abs(s-mid)/3.1)
                w.box(s, ARCHED-.75+rise, .2, .32, .55, SHADE, .1)
        for s in (3.0, w.length-3.0):
            m.light(*w.pt(s, 4.3, .8), 5, "ffc98c")
    back = m.wall(N, T)
    for tier in range(4):
        for i in range(3):
            opening(back, back.length*(i+.5)/3, 1.6+tier*4.4, 1.1, 2.2, tier*5+i*8+4, BROWN)
    coping(m, N, T, ARCHED)


def penthouse(m):
    """Surveyed stair and lift house, cooling unit and plant."""
    ring = [(-2.74, -1.96), (1.5, 2.4), (-2.74, 6.48), (-6.94, 2.12)]
    m.prism(ring, MILL-.03, 28.3, ORANGE, TAR)
    for a, b in edges(ring):
        coping(m, a, b, 28.2, .4, .2, .08)
    m.prism([(-9.14, -2.8), (-7.18, -.84), (-8.86, .84), (-10.78, -1.12)],
            MILL+.25, 25.7, metal("c9cbc6"))
    m.prism([(-.22, 8.96), (1.7, 7.12), (3.22, 8.76), (1.26, 10.56)],
            ARCHED+.3, 23.1, metal("a9b0b0"))
    # The dark monitor added with the lounge slopes up from the south.
    a = [(-4.4, -9.6), (-2.2, -7.8), (-4.0, -5.6), (-6.2, -7.4)]
    seam = standing_seam("50565b")
    tops = [25.3, 25.3, 26.5, 26.5]
    up = [(*p, z) for p, z in zip(a, tops)]
    for i in range(4):
        j = (i+1) % 4
        m.quad((*a[i], MILL-.03), (*a[j], MILL-.03), up[j], up[i], seam)
    m.quad(*up, seam)
    if m.detail:
        w = m.wall(ring[0], ring[1])
        w.panel(3.7, 25.1, 1.0, 2.1, DARK, .05)
        w.box(3.2, MILL-.03, 2.4, 1.1, 1.0, COPING, .6)
        for i in range(5):
            w.box(1.86-i*.28, MILL-.03, .28, 1.0, .82-i*.16, COPING, .6)
        m.column(1.5, 8.85, 23.1, .72, .22, DARK, 12)
        for x, y in ((-11.4, 3.2), (-7.6, 7.2), (1.4, -7.7)):
            m.column(x, y, MILL-.02, .22, .6, COPING, 7)


def garden(m):
    """Raised deck, lawn, planted edge and glazed lookouts on the corner block."""
    z = CORNER+.42
    deck = [(7.35, -8.9), (18.6, -.4), (11.1, 7.1), (1.3, -3.3)]
    m.prism(deck, CORNER-.03, z, COPING, WOOD)
    m.cap([(6.4, -4.6), (10.0, -4.5), (13.4, -1.0), (11.2, 1.4), (6.6, -2.2)], z+.05, "718a4c")
    streets = [m.wall(P, E), m.wall(E, F)]
    # The planted strip stands between the deck and the cornice.
    beds = [(streets[0], 1.0, 2.2), (streets[0], 6.2, 15.6),
            (streets[1], 1.3, 3.6), (streets[1], 7.4, 12.2)]
    for k, (w, lo, hi) in enumerate(beds):
        w.box((lo+hi)/2, CORNER+.1, hi-lo, .7, .55, COPING, -.75, leaf("6f8a4d"))
        if m.detail:
            n = max(2, round((hi-lo)/1.15))
            for i in range(n):
                x, y = w.xy(lo+(hi-lo)*(i+.5)/n, -.75)
                m.ellipsoid(x, y, CORNER+.95, .52, .4, .38+.1*((i+k) % 3),
                            leaf(("6b8748", "8b9a55", "577a49")[(i+k) % 3]), 6, 4, w.angle)
    pale = clear_glass("cfe3e6")
    oliver = m.wall(F, N)
    for w, s, base in ((streets[0], 4.2, z), (streets[1], 5.5, z), (oliver, 1.7, ARCHED+.4)):
        for a, b in (((s-1.6, -2.0), (s-1.6, -.2)), ((s-1.6, -.2), (s+1.6, -.2)),
                     ((s+1.6, -.2), (s+1.6, -2.0))):
            m.quad(w.pt(a[0], base, a[1]), w.pt(b[0], base, b[1]),
                   w.pt(b[0], base+1.75, b[1]), w.pt(a[0], base+1.75, a[1]), pale)
        w.box(s, base-.3, 3.2, .1, .32, COPING, -.2)
        if m.detail:
            w.box(s, base+.02, 1.9, .65, .42, "d9d2c4", -1.4)
            m.light(*w.pt(s, base+.35, -.9), 3.4, "ffdfae")
    if not m.detail:
        return
    for w, lo, hi in ((streets[0], .5, 2.6), (streets[0], 5.8, w_len(P, E)-.3),
                      (streets[1], .3, 3.9), (streets[1], 7.1, w_len(E, F)-.2)):
        for h in (.65, 1.1):
            m.wire(w.pt(lo, z+h, -.3), w.pt(hi, z+h, -.3), .03, COPING)
        n = max(1, round((hi-lo)/1.9))
        for i in range(n+1):
            w.box(lo+(hi-lo)*i/n, CORNER, .07, .07, 1.55, COPING, -.3)
    # Cedar screen toward the plant, then the ramp along the arcade roof.
    screen = m.wall((9.4, 6.6), (1.2, -2.2))
    screen.box(screen.length/2, z, screen.length, .1, 1.5, WOOD)
    party = m.wall(F, Q)
    low, high = ARCHED+.1, ARCHED+.72
    m.quad(party.pt(2.4, high, .2), party.pt(2.4, high, 1.5),
           party.pt(10.8, low, 1.5), party.pt(10.8, low, .2), WOOD)
    m.quad(party.pt(10.8, ARCHED-.02, 1.5), party.pt(2.4, ARCHED-.02, 1.5),
           party.pt(2.4, high, 1.5), party.pt(10.8, low, 1.5), COPING)
    m.wire(party.pt(2.4, high+1, 1.45), party.pt(10.8, low+1, 1.45), .03, COPING)
    for k in range(5):
        party.box(2.4+k*2.1, ARCHED, .07, .07, 1.72-k*.155, COPING, 1.45)
    for x, y in ((5.6, -6.2), (4.3, -3.4), (10.8, 3.6), (14.6, .4), (12.6, -3.4), (16.4, -.6)):
        planter(m, x, y, z, .48, "4a4744", "68854a")
    table = m.wall((14.9, -2.3), (16.7, -.95))
    table.box(table.length/2, z+.6, 2.6, .8, .09, "d8d3c8")
    table.box(table.length/2, z, 1.7, .3, .6, DARK)


def w_len(a, b):
    return hypot(b[0]-a[0], b[1]-a[1])


def build(m):
    mill(m)
    corner(m)
    arcade(m)
    penthouse(m)
    garden(m)
