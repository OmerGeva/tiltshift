"""State Parking Garage N and its rooftop cooling plant · Austin, Texas.

Local axes follow Third Street (X) and Nueces Street (Y). The west half of
the garage sits half a level above the east half.
"""
from art import glass, metal, standing_seam, warm, window

PLACE = dict(name="State Parking Garage N", at=[-97.7487998, 30.2671657], angle=-17.82,
             group="building", order=95, view=[2, -5, 9, 18.12, 47, -20],
             detail=62, replace=[[0, 0, 3, 3]], anchor=[0, 0, 34])

W, E, S, N, MID = -40.25, 40.28, -41.8, 41.8, .3
HIGH, LOW = 14.0, 12.2          # roof decks
FOOT = -3.2
CONCRETE, SHADE, JOINT = "d6cdb9", "bdb4a2", "a79f8f"
DECK, STRIPE = "b9b09b", "d9bd55"
VOID, LID, STEEL, PALE = "35332f", "8b8f90", metal("aab1b2"), metal("c9cecd")
# Opening sills above grade, then the band of patterned block at the street.
WEST = dict(deck=HIGH, top=15.05, sills=(5.05, 8.4, 11.75), block=(.75, 3.25))
EAST = dict(deck=LOW, top=13.15, sills=(6.65, 10.0), block=(1.85, 4.75))
RISE, REVEAL = 1.55, .8


def lamp_on(seed):
    return (seed*7+seed//5) % 11 in (2, 7)


def bay_openings(a, b):
    """Three equal openings between wide flush piers."""
    size = (b-a-1.1-2.3)/3
    return [(a+.55+k*(size+1.15), a+.55+k*(size+1.15)+size) for k in range(3)]


def hole(m, w, a, b, z, h, back):
    """An actual recess, so parked levels stay in shadow behind the precast."""
    d = -REVEAL
    m.quad(w.pt(a, z), w.pt(a, z, d), w.pt(a, z+h, d), w.pt(a, z+h), SHADE)
    m.quad(w.pt(b, z, d), w.pt(b, z), w.pt(b, z+h), w.pt(b, z+h, d), SHADE)
    m.quad(w.pt(a, z), w.pt(b, z), w.pt(b, z, d), w.pt(a, z, d), CONCRETE)
    m.quad(w.pt(a, z+h, d), w.pt(b, z+h, d), w.pt(b, z+h), w.pt(a, z+h), VOID)
    w.panel((a+b)/2, z, b-a, h, back, d)


def row(m, w, a, b, z, h, gaps, seed):
    """Fill one storey strip and leave the listed openings recessed."""
    if not m.detail:
        w.panel((a+b)/2, z, b-a, h, CONCRETE, 0)
        for k, (u, v) in enumerate(gaps):
            w.panel((u+v)/2, z, v-u, h, window("6b604f") if lamp_on(seed+k) else VOID, .06)
        return
    at = a
    for k, (u, v) in enumerate(gaps):
        w.panel((at+u)/2, z, u-at, h, CONCRETE, 0)
        hole(m, w, u, v, z, h, window("6b604f") if lamp_on(seed+k) else VOID)
        at = v
    w.panel((at+b)/2, z, b-at, h, CONCRETE, 0)


def garage(m, w, s0, s1, n, side, seed, entry=None):
    """One run of bays. 'entry' is the clear span of a vehicle portal."""
    step = (s1-s0)/n
    cells = [(s0+i*step, s0+(i+1)*step) for i in range(n)]
    gaps = [g for c in cells for g in bay_openings(*c)]
    low, high = side["block"]
    z = FOOT
    strips = [(low, high-low, None)] + [(q, RISE, gaps) for q in side["sills"]]
    if entry:
        strips[0] = (-1.2, 5.0 if side is EAST else 4.2, [entry])
    mid, wide = (s0+s1)/2, s1-s0
    for j, (sill, h, openings) in enumerate(strips):
        w.panel(mid, z, wide, sill-z, CONCRETE, 0)
        if openings:
            row(m, w, s0, s1, sill, h, openings, seed+j*17 if j or not entry else 2)
        else:
            w.panel(mid, sill, wide, h, CONCRETE, 0)
            for a, b in cells:
                size, c = b-a-1.1, (a+b)/2
                w.panel(c, sill, size, h, "5d5850", .05)
                if m.detail:                      # pierced block screen
                    for k in range(1, 10):
                        w.panel(a+.55+size*k/10, sill, .17, h, SHADE, .09)
                    for k in range(1, 5):
                        w.panel(c, sill+h*k/5-.07, size, .14, SHADE, .12)
        z = sill+h
    w.panel(mid, z, wide, side["deck"]-z, CONCRETE, 0)
    if not m.detail:
        return
    for a, b in cells:
        for u in (a+.5, b-.5):                    # joints beside each wide pier
            w.panel(u, side["sills"][0]-1.7, .055, side["top"]-side["sills"][0]+1.6, JOINT, .025)
        for q in side["sills"]:
            for up in (.3, .78):
                w.panel((a+b)/2, q+RISE+up, b-a-1.1, .05, JOINT, .025)


def parapet(m, w, s0, s1, side):
    z = side["deck"]
    w.box((s0+s1)/2, z, s1-s0, .3, side["top"]-z, CONCRETE, -.15)
    if m.detail:
        y = side["top"]+.47
        m.beam(w.pt(s0, y, -.15), w.pt(s1, y, -.15), .06, "e8e5dc", 4)
        n = max(1, round((s1-s0)/3.4))
        for i in range(n+1):
            w.box(s0+.1+(s1-s0-.2)*i/n, side["top"], .09, .09, .46, "e8e5dc", -.15)


def stair(m, x0, x1, y0, y1, z, top, door):
    """Concrete stair head under a grey metal lid."""
    x, y, wide, deep = (x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0
    m.box(x, y, z, wide, deep, top-.28-z, CONCRETE, bottom=False)
    m.box(x, y, top-.28, wide+.3, deep+.3, .28, standing_seam(LID))
    if m.detail:
        f = m.walls([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])[door[0]]
        f.panel(f.length*.5, door[1], 1.1, 2.1, "5e6668", .05)


def fan(m, x, y, z, r, h):
    n = 16 if m.detail else 8
    m.column(x, y, z, r, h, PALE, n, r*.92, cap="4b5356")
    if m.detail:
        for a in range(3):
            m.box(x, y, z+h+.03, r*1.72, .34, .07, "aeb6b7", a*1.0472, bottom=False)
        m.column(x, y, z+h+.1, r*.2, .16, "d3d7d5", 8)


def frame(m, x0, x1, y0, y1, z, top):
    """Open steel bay with crossed members, seen from street and above."""
    for x in (x0, x1):
        for y in (y0, y1):
            m.box(x, y, z, .38, .38, top-z, STEEL, bottom=False)
    for x in (x0, x1):
        m.box(x, (y0+y1)/2, top-.42, .34, y1-y0+.38, .42, STEEL)
    for y in (y0, y1):
        m.box((x0+x1)/2, y, top-.42, x1-x0-.34, .34, .42, STEEL)
    m.beam((x0, y0, top-.2), (x1, y1, top-.2), .12, STEEL, 4)
    m.beam((x0, y1, top-.2), (x1, y0, top-.2), .12, STEEL, 4)


def roof(m):
    a, b, r0, r1 = -5.2, 6.2, -12.9, -9.4        # ramp ends and cross ramp
    q, w, e, s, n = 33.2, W+.3, E-.3, S+.3, N-.3
    m.cap([(w, s), (MID, s), (MID, r0), (a, r0), (a, r1), (MID, r1), (MID, q),
           (a, q), (a, n), (w, n)], HIGH, DECK)
    m.cap([(MID, s), (e, s), (e, n), (b, n), (b, q), (MID, q), (MID, r1),
           (b, r1), (b, r0), (MID, r0)], LOW, DECK)
    # Between the split decks, then down to the storey below on the north.
    m.quad((a, r0, HIGH), (b, r0, LOW), (b, r1, LOW), (a, r1, HIGH), "aea58f")
    m.quad((a, q, 10.6), (b, q, LOW), (b, n, LOW), (a, n, 10.6), "a69d89")
    m.box(a-.12, (q+n)/2, 10.4, .24, n-q, 4.45, CONCRETE, bottom=False)
    # Shadowed mouth where the ramp passes under the upper deck.
    m.quad((a+.04, q+.3, 10.62), (a+.04, n-.8, 10.62), (a+.04, n-.8, 13.1), (a+.04, q+.3, 13.1), VOID)
    m.box((a+b)/2, q, 10.4, b-a, .28, 4.4, CONCRETE, bottom=False)
    for y in (S+.52, N-.52):                      # close the stepped parapet ends
        m.box(MID-.1, y, LOW-.2, .2, 1.0, HIGH+.2-LOW, CONCRETE, bottom=False)
    m.box((a+b)/2, r1+.14, LOW-.2, b-a, .28, 2.85, CONCRETE, bottom=False)
    for u, v in ((r1+.28, q-.14), (s, -16.4)):
        m.box(MID, (u+v)/2, LOW, .3, v-u, HIGH+.8-LOW, CONCRETE, bottom=False)
    if m.detail:
        def stalls(x0, x1, y0, y1, z):
            k = round((y1-y0)/2.76)
            for i in range(k+1):
                m.box((x0+x1)/2, y0+(y1-y0)*i/k, z, x1-x0, .19, .05, STRIPE, bottom=False)
        for x0, x1, y0, y1 in ((-39.8, -34.9, .2, 36.8), (-39.8, -34.9, -40.8, -4.2),
                               (-25.1, -15, -33, 34), (-4.7, .1, -7.6, 32), (-4.7, .1, -40, -18)):
            stalls(x0, x1, y0, y1, HIGH)
        for x0, x1, y0, y1 in ((.6, 5.4, -7.6, 32), (.6, 5.4, -40, -18),
                               (15, 25, -.2, 33), (35, 39.8, .2, 36.5)):
            stalls(x0, x1, y0, y1, LOW)
    for x, z, ys in ((-20, HIGH, (31, 21.5, 12, 2.5, -7, -26)), (20, LOW, (29, 19.5, 10))):
        for y in ys:
            if m.detail:
                m.column(x, y, z, .3, .8, SHADE, 8)
                m.column(x, y, z+.8, .085, 6.2, "4a4d4c", 6)
                m.box(x, y, z+6.95, 1.5, .4, .16, "4a4d4c")
            m.light(x, y, z+6.8, 7.5, "ffd6a0", m.detail)


def plant(m, south, east):
    """District cooling machinery above the Third and San Antonio corner."""
    x0, y1, top = 20.3, -13.5, 18.35
    m.prism([(x0, S), (E, S), (E, y1), (x0, y1)], FOOT, top, CONCRETE, "7e8078")
    for w, a, b, n in ((south, x0-W, E-W, 4), (east, 0, y1-S, 6)):
        step = (b-a)/n
        for i in range(n):
            c = a+(i+.5)*step
            for z, h in ((1.0, 3.2), (13.7, 2.9)):
                w.panel(c, z, step-1.5, h, "6d6d67", .06)
                if m.detail:
                    for k in range(1, 7):
                        w.panel(c, z+h*k/7-.06, step-1.5, .13, "9b9b93", .1)
            if m.detail:
                w.panel(a+i*step+.03, FOOT, .055, top-FOOT, JOINT, .025)
        if m.detail:
            for z in (5.1, 8.45, 11.8, 17.1):
                w.panel((a+b)/2, z, b-a, .055, JOINT, .025)
    # Lower electrical house. Its darker south pocket is open to the sky.
    m.box(23.6, -23.4, top, 5.9, 18.2, 2.1, PALE, top="5c666c", bottom=False)
    m.box(23.4, -36.8, top, 4.4, 5.8, .05, "4a4a45", bottom=False)
    x, y, wide, deep, roof_z = 32.6, -28.1, 11.2, 23.0, 29.65
    m.box(x, y, top, wide, deep, roof_z-top, PALE, top="8d9695", bottom=False)
    for i, w in enumerate(m.walls([(x-wide/2, y-deep/2), (x+wide/2, y-deep/2),
                                   (x+wide/2, y+deep/2), (x-wide/2, y+deep/2)])):
        n = 4 if i % 2 else 2
        step = w.length/n
        for k in range(n):
            w.panel((k+.5)*step, top+.9, step-.5, 4.1, "59646a", .06)
            if m.detail:
                for j in range(1, 8):
                    w.panel((k+.5)*step, top+.9+4.1*j/8-.07, step-.5, .16, "96a0a2", .11)
                w.panel(k*step+.06, top, .12, roof_z-top, STEEL, .09)
        if m.detail:
            for z in (top+5.7, top+8.4, roof_z-.3):
                w.panel(w.length/2, z, w.length, .16, STEEL, .08)
    for k in range(4):
        for side in (-2.75, 2.75):
            fan(m, x+side, y+(k-1.5)*5.7, roof_z, 2.25, 1.55)
    if m.detail:
        ring = [(x-5.45, y-11.35), (x+5.45, y-11.35), (x+5.45, y+11.35), (x-5.45, y+11.35)]
        m.edge(ring, roof_z+1.08, .045, "dadedb", 4)
    m.column(x, y, roof_z, .06, 32.64-roof_z, STEEL, 5)
    # The later pair of cells stands on an open frame over the parking deck.
    lo, hi, deck = -13.1, -2.9, 20.4
    for a, b in ((20.7, 26.9), (26.9, 34.1), (34.1, 40.05)):
        frame(m, a, b, lo, hi, LOW, deck)
    m.box(30.5, -8, deck, 7.0, 9.8, 4.6, PALE, top="8d9695")
    for w in m.walls([(27, -12.9), (34, -12.9), (34, -3.1), (27, -3.1)]):
        w.panel(w.length/2, deck+.5, w.length-.8, 1.9, "59646a", .06)
        if m.detail:
            for j in range(1, 5):
                w.panel(w.length/2, deck+.5+.38*j, w.length-.8, .12, "96a0a2", .1)
    for y in (-10.3, -5.7):
        fan(m, 30.5, y, deck+4.6, 1.95, 1.1)


def build(m):
    south, east, north, west = m.walls([(W, S), (E, S), (E, N), (W, N)])
    # Recessed parked levels. The precast face stands in front of this core.
    i = REVEAL+.03
    m.prism([(W+i, S+i), (E-i, S+i), (E-i, N-i), (W+i, N-i)], FOOT, 10.35, VOID, cap=False)
    # Leave the north ramp open to the sky.
    m.prism([(W+i, S+i), (MID, S+i), (MID, 33), (-5.3, 33), (-5.3, N-i), (W+i, N-i)],
            10.35, HIGH-.12, VOID, cap=False)
    m.prism([(MID, S+i), (E-i, S+i), (E-i, N-i), (6.3, N-i), (6.3, 33), (MID, 33)],
            10.35, LOW-.12, VOID, cap=False)

    garage(m, south, 0, MID-W, 4, WEST, 3)
    garage(m, south, MID-W, 20.3-W, 2, EAST, 41)
    garage(m, east, 28.3, 37.7, 1, EAST, 8, (29.1, 36.9))
    garage(m, east, 37.7, N-S, 5, EAST, 61)
    garage(m, north, 0, E-MID, 4, EAST, 24)
    garage(m, north, E-MID, E-W, 4, WEST, 90)
    garage(m, west, 0, 42.1, 4, WEST, 52)
    garage(m, west, 42.1, 54.7, 1, WEST, 33, (46.7, 53.6))
    garage(m, west, 54.7, N-S, 3, WEST, 75)

    parapet(m, south, 0, MID-W, WEST)
    parapet(m, south, MID-W, 20.3-W, EAST)
    parapet(m, east, 28.3, N-S, EAST)
    parapet(m, north, 0, E-6.2, EAST)
    parapet(m, north, E-6.2, E-MID, EAST)
    parapet(m, north, E-MID, E+5.2, WEST)
    for a, b, side in ((E-6.2, E-MID, EAST), (E-MID, E+5.2, WEST)):
        north.box((a+b)/2, 10.35, b-a, .17, side["deck"]-10.35, CONCRETE, -.92)
        north.box((a+b)/2, side["deck"], b-a, .7, side["top"]-side["deck"], CONCRETE, -.655)
    parapet(m, north, E+5.2, E-W, WEST)
    parapet(m, west, 0, N-S, WEST)
    roof(m)
    # Stairs at two corners, mid-block on Nueces and between the decks.
    stair(m, W-.14, -34.1, 37.6, N+.14, FOOT, 17.02, (0, HIGH))
    stair(m, 34.3, E+.14, 38.6, N+.14, FOOT, 15.22, (0, LOW))
    stair(m, W-.14, -34.1, -3.4, -.3, FOOT, 17.0, (1, HIGH))
    stair(m, -5.5, 6, -16.4, -13.05, LOW, 17.08, (0, HIGH))
    for w, s, base, top in ((west, 2.1, 1, 15.2), (north, E-W-3.1, 1, 15.2),
                            (north, 3.0, 1, 13.6), (west, 43.6, 1, 15.2)):
        z = base
        k = 0
        while z+2.2 < top:
            w.panel(s, z, .85, 2.0, warm("8f7b58") if k == 1 else glass("48565d"), .2)
            z += 3.4
            k += 1
    plant(m, south, east)
    # Vehicle portals, blank clearance bars and their lights.
    for w, s, wide, z in ((east, 33, 7.8, 3.8), (west, 50.15, 6.9, 3.0)):
        w.box(s, z, wide+.8, 1.1, .32, "777c7a", .55)
        if m.detail:
            w.panel(s, z-.55, wide-.4, .24, STRIPE, .3)
        for q in (-.27, .27):
            m.light(*w.xy(s+q*wide, .7), z-.1, 4.2, "ffd29a", m.detail)
