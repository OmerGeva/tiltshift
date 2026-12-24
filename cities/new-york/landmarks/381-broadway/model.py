"""381-383 Broadway, a twinned Italianate store and loft at White Street.

Local +X runs along White Street toward Broadway, +Y up Broadway.
"""
from math import cos, sin, tau
from art import brick, glass, metal, warm, window

W, S, N = -12.98, -7.1, 7.62
E0, E1 = 11.6, 12.02            # Broadway front, slightly off square
NOTCH, BACK = -9.13, 2.85       # light court at the northwest corner
STEP = -.4                      # ridge between the two old houses

PLACE = dict(name="381 Broadway", at=[-74.003193, 40.7182587], angle=-31,
             group="building", view=[2, -1, 11, 19.75, 50, -47],
             anchor=[2, 0, 24], detail=58,
             replace=[[(W+.1, S+.1), (E0-.1, S+.1), (E1-.1, N-.1),
                       (NOTCH+.1, N-.1), (NOTCH+.1, BACK-.1), (W+.1, BACK-.1)]])

STUCCO = "cbb3a4"
SIDE = brick("b89e90")
TRIM = "d8c4b5"
DARK = brick("4d4847")
IRON = metal("302f32")
CORNICE = "383639"
FRAME = "37322f"
SHOP = "6b4a3f"
PIER = "a4573f"
METAL_ROOF = "74757a"
FLAT_ROOF = "7b736e"
GLASS = ("4a5e6b", "425562", "566a75")

# Sill and window height for floors two to five.
FLOORS = ((5.55, 2.95), (10.05, 2.5), (13.9, 2.3), (17.45, 2.12))


def band(m, z, top, out, paint, west=W):
    """One mitred moulding around the street corner."""
    m.prism([(west, S-out), (E0+out, S-out), (E1+out, N), (E1, N), (E0, S), (west, S)],
            z, top, paint, bottom=True)


def slab(m, ring, z, tops, side, roof):
    for i, (a, b) in enumerate(zip(ring, ring[1:]+ring[:1])):
        j = (i+1) % len(ring)
        m.quad((*a, z), (*b, z), (*b, tops[j]), (*a, tops[i]), side)
    m.quad(*[(*p, t) for p, t in zip(ring, tops)], roof)


def pane(side, floor, bay):
    seed = (floor*53 + bay*31 + side*17 + floor*bay*7) % 101
    if seed % 11 in (3, 7):
        return warm("8a9496")
    if seed % 11 == 5:
        return window("7f9199")
    return glass(GLASS[seed % 3])


def sash(m, wall, s, z, w, h, paint, split):
    wall.panel(s, z, w, h, FRAME, .035)
    if m.detail:
        half = (h-.34)/2
        cols = ((-.25*(w-.2), (w-.32)/2), (.25*(w-.2), (w-.32)/2)) if split else ((0, w-.24),)
        for dx, cw in cols:
            for row in (0, 1):
                wall.panel(s+dx, z+.12+row*(half+.1), cw, half, paint, .07)
    else:
        wall.panel(s, z+.1, w-.2, h-.2, paint, .07)


def slope_box(m, wall, s, z, sign, run, rise):
    """One raking half of a pediment, as a front face and a top."""
    a, b = s+sign*run, s
    lo, hi = (a, b) if sign < 0 else (b, a)
    zl, zh = (z, z+rise) if sign < 0 else (z+rise, z)
    t = .16
    m.quad(wall.pt(lo, zl, .38), wall.pt(hi, zh, .38),
           wall.pt(hi, zh+t, .38), wall.pt(lo, zl+t, .38), TRIM)
    m.quad(wall.pt(lo, zl+t, .38), wall.pt(hi, zh+t, .38),
           wall.pt(hi, zh+t, 0), wall.pt(lo, zl+t, 0), TRIM)


def star(m, wall, s, z, r=.2):
    pts = [(s+(r if i % 2 == 0 else r*.42)*sin(tau*i/10),
            z+(r if i % 2 == 0 else r*.42)*cos(tau*i/10)) for i in range(10)]
    for a, b in zip(pts, pts[1:]+pts[:1]):
        m.tri(wall.pt(s, z, .1), wall.pt(*b, .06), wall.pt(*a, .06), "3b3331")


def broadway(m, wall):
    bays = [1.5+i*2.345 for i in range(6)]
    for floor, (z, h) in enumerate(FLOORS):
        for i, s in enumerate(bays):
            sash(m, wall, s, z, 1.34, h, pane(1, floor, i), True)
            wall.box(s, z-.2, 1.62, .4, .2, TRIM, .1)
            head = z+h
            if floor == 0:
                # All six second floor openings carry a small pediment.
                wall.box(s, head+.12, 1.92, .64, .15, TRIM, .1)
                m.tri(wall.pt(s-.92, head+.27, .2), wall.pt(s+.92, head+.27, .2),
                      wall.pt(s, head+.72, .2), STUCCO)
                for sign in (-1, 1):
                    slope_box(m, wall, s, head+.27, sign, .96, .45)
            elif i > 2:
                # Only the 1886 northern half keeps its bracketed lintels.
                wall.box(s, head+.12, 1.82, .62, .22, TRIM, .09)
            if m.detail and (floor == 0 or i > 2):
                for sign in (-1, 1):
                    wall.box(s+sign*.78, head-.3, .15, .4, .42, TRIM, .1, top=False)
    if m.detail:
        for z in (9.55, 13.3, 16.9):
            star(m, wall, .38, z)


def white_street(m, wall):
    for floor, (z, h) in enumerate(FLOORS):
        for i in range(8):
            s = wall.length-1.95-i*2.92
            sash(m, wall, s, z, 1.16, h, pane(2, floor, i), False)
            if m.detail:
                wall.box(s, z-.15, 1.34, .3, .15, SIDE if i else TRIM, .04)
    # Brownstone returns one bay around the corner.
    wall.panel(wall.length-3.28, 4.95, .09, 15.4, "7f695f", .05)
    if m.detail:
        for z in (13.25, 16.85):
            for i in range(1, 6, 2):
                star(m, wall, wall.length-3.4-i*2.92, z)

    # Painted service base with a few doors, vents and barred openings.
    end = wall.length-3.3
    wall.panel(end/2, -.5, end, 5.15, DARK, .06)
    for s, z, w, h, paint in ((19.4, 2.0, 1.3, 1.6, "8a8a88"), (17.0, .15, 1.45, 3.35, "2f3033"),
                              (14.1, .15, 1.25, 3.1, "5b5a59"), (11.2, .9, 1.5, 2.4, "303338"),
                              (8.2, .15, 1.6, 3.2, "44474c"), (5.2, .9, 1.5, 2.4, "303338"),
                              (2.2, .15, 1.6, 3.3, "2f3033")):
        wall.panel(s, z, w, h, paint, .1)
        if m.detail:
            wall.box(s, z+h, w+.3, .24, .16, "5d5856", .1)
            if z == .9:
                for k in range(4):
                    wall.panel(s-.54+k*.36, z, .05, h, "777674", .14)


def storefront(m, wall, start, piers, doors, lights):
    for i, (a, b) in enumerate(zip(piers, piers[1:])):
        s, w = (a+b)/2, b-a-.38
        paint = warm("8e8d85") if i in lights else glass("35434a")
        wall.panel(s, -.2, w, 4.35, FRAME, .06)
        if i in doors:
            wall.panel(s, .1, w*.62, 2.6, paint, .11)
            wall.panel(s, 2.9, w*.8, .75, glass("35434a"), .11)
        else:
            wall.panel(s, .62, w-.16, 2.3, paint, .11)
            wall.panel(s, 3.04, w-.16, .72, glass("414d52"), .11)
            if m.detail:
                wall.panel(s, .62, .07, 2.3, FRAME, .15)
    for i, s in enumerate(piers):
        wall.box(s, -.5, .4, .42, 4.72, PIER if i < start else SHOP, .13, top=False)
        if m.detail:
            wall.box(s, 3.78, .52, .5, .2, TRIM if i < start else PIER, .14)
            wall.box(s, -.1, .5, .5, .42, SHOP, .14)


def crown(m, walls):
    band(m, 4.12, 4.62, .3, SHOP, E0-3.3)
    band(m, 4.62, 4.98, .62, "4d3934", E0-3.45)
    band(m, 20.12, 21.35, .14, CORNICE)
    band(m, 21.35, 21.98, 1.25, CORNICE)
    south, east = walls
    if m.detail:
        band(m, 20.02, 20.17, .28, CORNICE)
        band(m, 21.22, 21.36, .86, CORNICE)
        for i in range(24):
            east.box(.3+i*.61, 4.4, .24, .28, .22, "4d3934", .42, top=False)
    for wall, spots in (
        (east, [.32]+[1.5+2.345*(i+.5)+d for i in range(5) for d in (-.27, .27)]+[14.4]),
        (south, [south.length-.32]+[south.length-1.95-2.92*(i+.5)+d
                                  for i in range(7) for d in (-.27, .27)]+[.35])):
        if not m.detail:
            continue
        for s in spots:
            wall.box(s, 20.62, .25, .98, .74, CORNICE, .58, top=False)
            wall.box(s, 20.2, .21, .5, .42, CORNICE, .36, top=False)


def fire_escape(m, wall):
    """Four balconies over the two centre bays, with flights and a roof ladder."""
    lo, hi, depth = 5.25, 9.55, 1.12
    decks = [z-.3 for z, _ in FLOORS]
    for z in decks:
        wall.box((lo+hi)/2, z, hi-lo, depth, .1, IRON, depth/2+.08)
        corners = [wall.xy(lo, .1), wall.xy(lo, depth), wall.xy(hi, depth), wall.xy(hi, .1)]
        for rise in ((.5, .98) if m.detail else (.95,)):
            for a, b in zip(corners, corners[1:]):
                m.beam((*a, z+rise), (*b, z+rise), .03, IRON, 3)
        if m.detail:
            for k in range(15):
                p = wall.xy(lo+k*(hi-lo)/14, depth)
                m.beam((*p, z+.05), (*p, z+.98), .017, IRON, 3)
            for s in (lo+.35, hi-.35):
                m.beam(wall.pt(s, z-.75, .08), wall.pt(s, z, depth-.1), .035, IRON, 3)
    for a, b in zip(decks, decks[1:]):
        # Each flight falls from left to right as seen from Broadway.
        for out in ((.42, .95) if m.detail else (.7,)):
            m.beam(wall.pt(hi-.5, a+.1, out), wall.pt(lo+1.15, b+.05, out),
                   .05 if m.detail else .1, IRON, 3)
        if m.detail:
            m.beam(wall.pt(hi-.5, a+1, .95), wall.pt(lo+1.15, b+.95, .95), .025, IRON, 3)
            for k in range(1, 12):
                t = k/12
                s, z = hi-.5+(lo+1.65-hi)*t, a+.1+(b-a-.05)*t
                m.quad(wall.pt(s-.12, z, .42), wall.pt(s-.12, z, .95),
                       wall.pt(s+.12, z, .95), wall.pt(s+.12, z, .42), IRON)
    # Gooseneck ladder clears the main cornice and lands on the roof.
    top = 23.05
    for ds in (-.23, .23):
        s = lo+.95+ds
        m.beam(wall.pt(s, decks[-1], 1.38), wall.pt(s, top, 1.38), .035, IRON, 3)
        m.beam(wall.pt(s, top, 1.38), wall.pt(s, top, -.35), .035, IRON, 3)
        m.beam(wall.pt(s, top, -.35), wall.pt(s, 21.6, -.35), .035, IRON, 3)
    if m.detail:
        for k in range(16):
            z = decks[-1]+.35+k*.36
            m.beam(wall.pt(lo+.72, z, 1.38), wall.pt(lo+1.18, z, 1.38), .02, IRON, 3)
        # Counterbalanced drop stair, parked above the shop cornice.
        m.beam(wall.pt(lo-.75, 6.6, .8), wall.pt(lo+.1, 6.6, .8), .05, IRON, 4)
        m.beam(wall.pt(lo-.75, 5.05, .8), wall.pt(lo-.75, 6.6, .8), .04, IRON, 4)


def roofs(m):
    east = E0+(E1-E0)*(STEP-S)/(N-S)
    slab(m, [(W, S), (E0, S), (east, STEP), (W, STEP)], 20.4,
         [22, 22, 22.62, 22.62], SIDE, METAL_ROOF)
    slab(m, [(NOTCH, STEP), (east, STEP), (E1, N), (NOTCH, N)], 20.4,
         [20.72, 21.72, 21.72, 20.72], SIDE, FLAT_ROOF)
    m.prism([(W, STEP), (NOTCH, STEP), (NOTCH, BACK), (W, BACK)], 20.4, 21.8, SIDE, cap=FLAT_ROOF)
    # The survey's tallest point is the plain bulkhead beside the light court.
    m.box((W-8.55)/2, .5, 21.6, -8.55-W, 3, 5.62, SIDE, top="595a5e", bottom=False)
    m.box((W-8.55)/2, .5, 27.22, -8.55-W+.16, 3.16, .15, "8c8781")
    # Pale flashing on the ridge and the taller party wall toward No. 385.
    m.box(-4.25, STEP+.05, 21, 8.6, .3, 1.74, "c9c6be", bottom=False)
    m.box(1.45, N-.17, 20.6, 20.7, .32, 3.95, SIDE, bottom=False)
    m.box(1.45, N-.17, 24.55, 20.7, .4, .15, "d2cec4")
    # Condensers sit in loose rows on the northern roof.
    for x, y, w, d, top in ((3.05, 5.3, .95, 1.9, 23.9), (1.1, 5.3, .95, 1.7, 23.05),
                            (3.05, 1.05, .95, 1.7, 23.8), (1.1, 1.1, 1, 1.3, 23.8),
                            (.35, 3.35, 1.6, .9, 22.7), (-2.9, 5.6, 1.1, 1.5, 22.9)):
        base = 20.72+(x-NOTCH)/(E1-NOTCH)
        m.box(x, y, base+.2, w, d, top-base-.2, "9c9f9d", top="a6a8a5")
        if m.detail:
            m.box(x, y, base-.05, w*.8, d*.9, .27, "4d4c4b", top=False, bottom=False)
            if d > w:
                for sign in (-1, 1):
                    m.column(x, y+sign*d*.24, top, .32, .05, "45484b", 8)
    if m.detail:
        for i in range(1, 8):
            y = S+i*.83
            z = 22+(y-S)/(STEP-S)*.62+.025
            m.box(-.7, y, z-.02, 24, .07, .06, "5f6065", bottom=False)
        for x, y in ((7.4, 3.8), (7.9, 3.4), (-6.2, 4.7)):
            z = 20.72+(x-NOTCH)/(E1-NOTCH)
            m.column(x, y, z-.05, .13, .75, metal("a6a6a2"), 6)


def build(m):
    ring = [(W, S), (E0, S), (E1, N), (NOTCH, N), (NOTCH, BACK), (W, BACK)]
    for i, wall in enumerate(m.walls(ring)):
        a, b = wall.a, wall.b
        paint = STUCCO if i == 1 else SIDE
        m.quad((*a, -.6), (*b, -.6), (*b, 20.4), (*a, 20.4), paint)
    south, east = m.walls(ring)[:2]
    south.panel(south.length-1.64, 4.9, 3.28, 15.4, STUCCO, .02)
    broadway(m, east)
    white_street(m, south)
    storefront(m, east, 4, [.22, 2.62, 5.05, 7.35, 9.55, 11.9, 14.5], (1, 5), (0, 3))
    storefront(m, south, 9, [south.length-3.1, south.length-.22], (), (0,))
    crown(m, (south, east))
    fire_escape(m, east)
    roofs(m)
