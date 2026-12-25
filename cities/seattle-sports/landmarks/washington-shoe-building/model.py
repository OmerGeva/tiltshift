"""Washington Shoe Building, Occidental Avenue South and South Jackson Street.

Jackson Street is on the negative Y side, Occidental on the positive X side.
Walls, roof levels and rooftop structures follow the 2021 federal lidar.
Storey heights, bays and openings are proportioned by eye from photographs.
"""
from math import cos, pi, sin

from art import ashlar, brick, glass, leaf, metal, rectangle, standing_seam, warm

PLACE = dict(
    name="Washington Shoe Building",
    at=[-122.33248604, 47.59894871],
    angle=180,
    group="attraction",
    view=[0, 0, 13, 18.75, 60, 137],
    detail=58,
    replace=[[-17.05, -18.35, 17.05, 18.35]],
    # A zero-lot-line site. The alley and south walls meet the paving directly.,
)

W, D = 17.05, 18.35
RED = brick("a9523d")
RUST = brick("b25a40")
UPPER = brick("965040")
PLAIN = brick("935443")
INFILL = brick("74443a")
JOINT = "7d3a2c"
VOUSSOIR = brick("bd6246")
BAND = ashlar("5b5650")          # the weathered dark course, left blank
STONE = ashlar("8d8779")
CAST = ashlar("ccb498")
FLUTE = "b39a7e"
FRAME = "8b8c80"
DARK = metal("2d302f")
AWNING = "252729"
PANE = glass("43525b")
LAMP = warm("43525b")
SHOP = glass("38444a")
SHOPLIT = warm("4b4a43")
ROOF = "b5b0a4"
CURB = "a19d92"
STEEL = metal("969b9a")
SHED = standing_seam("a3a9a8")
TANK = metal("75604a")
RUSTY = metal("5e4a3b")

SHOPTOP, SECOND, THIRD, FOURTH, FIFTH, SHOULDER, TOP = 4.35, 5.35, 9.15, 14.2, 18.15, 25.15, 26.75
RECESS = -.32


def occupied(face, bay, floor, i):
    return (face * 7 + bay * 11 + floor * 5 + i * 13 + bay * floor * 3) % 17 < 3


def sash(m, w, s, z, wide, h, lit, out, arched=False):
    """One double-hung window with a transom, in a pale painted frame."""
    if arched:
        n = 8 if m.detail else 4
        if m.detail:
            w.arch(s, z - .08, wide + .24, h + .2, FRAME, out + .03, n)
        w.arch(s, z, wide, h, LAMP if lit else PANE, out + .07, n)
    else:
        if m.detail:
            w.panel(s, z - .08, wide + .24, h + .16, FRAME, out + .03)
        w.panel(s, z, wide, h, LAMP if lit else PANE, out + .07)
    if m.detail:
        spring = z + (h - wide / 2 if arched else h * .7)
        w.panel(s, z + (spring - z) * .5, wide, .09, FRAME, out + .1)
        w.panel(s, spring - .05, wide, .1, FRAME, out + .1)
        w.panel(s, z, .08, spring - z, FRAME, out + .1)


def arcade(m, w, face, bay, c):
    """Three round arches cut through the rusticated fourth-floor wall."""
    z, half, spring, pitch = FOURTH + .3, .5, 16.25, 1.42
    if not m.detail:
        for i in (-1, 0, 1):
            w.arch(c + i * pitch, z, 2 * half, spring + half - z,
                   LAMP if occupied(face, bay, 4, i) else PANE, .05, 4)
        return
    n = 8
    for i in (-1, 0, 1):
        s = c + i * pitch
        arc = [(s + half * cos(pi * j / n), spring + half * sin(pi * j / n)) for j in range(n + 1)]
        ring = [(s + .71 * cos(pi * j / n), spring + .92 * sin(pi * j / n)) for j in range(n + 1)]
        for (a, za), (b, zb), (e, ze), (f, zf) in zip(arc, arc[1:], ring, ring[1:]):
            m.quad(w.pt(b, zb), w.pt(a, za), w.pt(a, 17.35), w.pt(b, 17.35), RUST)
            m.quad(w.pt(b, zb, .04), w.pt(a, za, .04), w.pt(e, ze, .04), w.pt(f, zf, .04), VOUSSOIR)
            m.quad(w.pt(a, za), w.pt(b, zb), w.pt(b, zb, RECESS), w.pt(a, za, RECESS), INFILL)
        m.quad(w.pt(s - half, z), w.pt(s - half, z, RECESS), w.pt(s - half, spring, RECESS), w.pt(s - half, spring), INFILL)
        m.quad(w.pt(s + half, z, RECESS), w.pt(s + half, z), w.pt(s + half, spring), w.pt(s + half, spring, RECESS), INFILL)
        sash(m, w, s, z, 2 * half - .1, spring + half - z - .05, occupied(face, bay, 4, i), RECESS + .02, True)
    left, right = c - pitch - half, c + pitch + half
    for a, b in ((c - pitch + half, c - half), (c + half, c + pitch - half)):
        w.panel((a + b) / 2, z, b - a, 17.35 - z, RUST, 0)
        w.panel((a + b) / 2, spring - .3, b - a, .3, STONE, .05)
        w.panel((a + b) / 2, z, b - a, .2, STONE, .05)
    w.panel(c, FOURTH, right - left, z - FOURTH, STONE, 0)
    w.panel(c, 17.35, right - left, FIFTH - 17.35, RUST, 0)


def shopfront(m, w, face, bay, c, wide):
    """Ground floor between cast-stone piers. Sign panels and awnings are blank."""
    west = face == 1
    back = RECESS - .28
    if west or bay in (0, 4):
        # Glass bays with a transom row over the awning.
        third = wide / 3
        for i in range(3):
            s = c + (i - 1) * third
            lit = (bay * 5 + i * 7 + face) % 9 < 3
            w.panel(s, .55, third - .12, 2.55, SHOPLIT if lit else SHOP, back + .06)
            if m.detail:
                w.panel(s, 3.25, third - .1, 1.0, SHOP, back + .06)
        w.panel(c, 0, wide, .55, DARK, back + .1)
        if m.detail:
            w.panel(c, 3.1, wide, .15, DARK, back + .1)
            w.panel(c, 0, 1.15, 2.5, DARK, back + .12)
            w.panel(c, .3, .86, 2.05, SHOPLIT if bay % 2 else SHOP, back + .16)
    else:
        # The solid middle bays on Jackson have smaller punched openings.
        w.panel(c, 0, wide, SHOPTOP, CAST, back + .06)
        for i, s in enumerate((c - wide * .25, c + wide * .25)):
            low = .75 if bay != 3 else (1.3, 2.5)[i]
            w.panel(s, low, 1.55, 3.95 - low, SHOPLIT if (bay + i) % 3 == 1 else SHOP, back + .11)
            if m.detail:
                w.panel(s, 2.9, 1.55, .12, DARK, back + .15)
    if west or bay in (0, 2, 4):
        half = wide / 2 - .1 if west or bay == 4 else 1.35
        s = c if west or bay != 0 else c + .7
        a, b, hi, lo, out = s - half, s + half, 3.35, 2.6, 1.05
        m.quad(w.pt(a, lo, out), w.pt(b, lo, out), w.pt(b, hi, back + .15), w.pt(a, hi, back + .15), AWNING)
        if m.detail:
            w.panel(s, lo - .24, b - a, .24, AWNING, out)
            m.tri(w.pt(a, lo, back + .15), w.pt(a, lo, out), w.pt(a, hi, back + .15), AWNING)
            m.tri(w.pt(b, lo, out), w.pt(b, lo, back + .15), w.pt(b, hi, back + .15), AWNING)
            m.quad(w.pt(a, lo, back + .15), w.pt(b, lo, back + .15), w.pt(b, lo, out), w.pt(a, lo, out), "393a39")
    if m.detail and (west or bay in (0, 4)):
        m.light(*w.xy(c, .9), 2.6, 4.2, "ffd09a")


def slab(m, w, a, b, z, h, tint, out=0, back=RECESS):
    """A projecting piece of wall with returns, but no hidden back."""
    m.quad(w.pt(a, z, out), w.pt(b, z, out), w.pt(b, z + h, out), w.pt(a, z + h, out), tint)
    m.quad(w.pt(a, z, back), w.pt(a, z, out), w.pt(a, z + h, out), w.pt(a, z + h, back), tint)
    m.quad(w.pt(b, z, out), w.pt(b, z, back), w.pt(b, z + h, back), w.pt(b, z + h, out), tint)


def course(m, w, z, h, out, tint):
    """A stringcourse. The run past each street corner closes the mitre."""
    a, b = -out, w.length + out
    m.quad(w.pt(a, z, out), w.pt(b, z, out), w.pt(b, z + h, out), w.pt(a, z + h, out), tint)
    m.quad(w.pt(a, z + h, out), w.pt(b, z + h, out), w.pt(b, z + h, RECESS), w.pt(a, z + h, RECESS), tint)
    m.quad(w.pt(a, z, RECESS), w.pt(b, z, RECESS), w.pt(b, z, out), w.pt(a, z, out), tint)


def street(m, w, face, pitch, span):
    """One five-bay street front."""
    L = w.length
    centers = [L / 2 + (i - 2) * pitch for i in range(5)]
    cuts = [0] + [e for c in centers for e in (c - span / 2, c + span / 2)] + [L]
    piers = list(zip(cuts[::2], cuts[1::2]))
    low = [0] + [e for c in centers for e in (c - span / 2 - .35, c + span / 2 + .35)] + [L]
    # Recessed bay plane, one surface for each brick stage.
    w.panel(L / 2, 0, L, SECOND, DARK, RECESS - .28)
    w.panel(L / 2, SECOND, L, FOURTH - SECOND, RED, RECESS)
    w.panel(L / 2, FIFTH, L, SHOULDER - FIFTH, UPPER, RECESS)
    for a, b in zip(low[::2], low[1::2]):
        slab(m, w, a, b, 0, SHOPTOP, CAST, .06, RECESS - .28)
        if m.detail:
            for i in range(1, 4):
                w.panel(a + (b - a) * i / 4, .5, .09, 3.6, FLUTE, .09)
            s = (a + b) / 2
            x, y = w.xy(s, .32)
            m.ellipsoid(x, y, 3.75, .34, .34, .34, leaf("5c7a3e"), 6, 3)
            w.panel(s, SHOPTOP + .05, .5, .8, FLUTE, .15)
    slab(m, w, 0, L, SHOPTOP, SECOND - SHOPTOP, CAST, .1)
    course(m, w, SECOND - .12, .32, .2, STONE)
    for a, b in piers:
        slab(m, w, a, b, SECOND + .2, 13.05 - SECOND - .2, RED)
        slab(m, w, a, b, FIFTH, SHOULDER - FIFTH, UPPER)
    # The dark course is blank. Painted trade names are left out.
    slab(m, w, 0, L, 13.05, .7, BAND, .03)
    slab(m, w, 0, L, SHOULDER, TOP - SHOULDER, UPPER)
    course(m, w, 13.75, .45, .22, STONE)
    course(m, w, FIFTH - .1, .2, .1, STONE)
    course(m, w, TOP - .17, .17, .07, STONE)
    if m.detail:
        course(m, w, THIRD - .22, .34, .08, STONE)
        w.panel(L / 2, SHOULDER + .12, L, .07, "c9a899", .03)
        gaps = [0] + [e for c in centers for e in (c - 1.92, c + 1.92)] + [L]
        for a, b in zip(gaps[::2], gaps[1::2]):
            w.panel((a + b) / 2, FOURTH, b - a, FIFTH - FOURTH, RUST, 0)
        for i in range(10):
            z = FOURTH + .3 + i * .36
            if z < 17.1:
                off = 2.18 if z > 16.1 else 1.97
                ends = [0] + [e for c in centers for e in (c - off, c + off)] + [L]
                for a, b in zip(ends[::2], ends[1::2]):
                    w.panel((a + b) / 2, z, b - a, .07, JOINT, .025)
            else:
                w.panel(L / 2, z, L, .07, JOINT, .025)
        for i in range(46):
            w.panel(L * (i + .5) / 46, 13.8, .3, .17, "6d685e", .25)
    else:
        w.panel(L / 2, FOURTH, L, FIFTH - FOURTH, RUST, 0)
    off = span / 4 + .03
    for bay, c in enumerate(centers):
        shopfront(m, w, face, bay, c, span + .7)
        for i in (-1, 1):
            s = c + i * off
            sash(m, w, s, 5.75, 1.62, 2.95, occupied(face, bay, 2, i), RECESS)
            sash(m, w, s, 10.3, 1.62, 2.7, occupied(face, bay, 3, i), RECESS)
            sash(m, w, s, FIFTH + .35, 1.5, 2.45, occupied(face, bay, 5, i), RECESS)
            sash(m, w, s, 21.75, 1.5, 2.85, occupied(face, bay, 6, i), RECESS, True)
        if m.detail:
            w.panel(c, 10.02, span, .2, STONE, RECESS + .06)
            for row in range(3):
                for k in range(10):
                    if (row + k) % 2:
                        w.panel(c + (k - 4.5) * .37, 9.4 + row * .19, .26, .12, INFILL, RECESS + .03)
            w.panel(c, SECOND + .2, .2, 7.5, FRAME, RECESS + .05)
            w.panel(c, FIFTH, .34, SHOULDER - FIFTH - .5, UPPER, RECESS + .16)
        arcade(m, w, face, bay, c)


def plain(m):
    """Common-brick alley walls, with bricked-up openings on the east."""
    south, east = m.wall((W, D), (-W, D)), m.wall((-W, D), (-W, -D))
    # The south parapet falls with the roof. The east wall steps at the shed.
    m.quad((W, D, 0), (-W, D, 0), (-W, D, 25.3), (W, D, 26.55), PLAIN)
    east.panel(8.93, 0, 17.86, 25.2, PLAIN, 0)
    east.panel(24.48, 0, 13.24, 25.2, PLAIN, 0)
    east.panel(33.9, 0, 5.6, 26.85, PLAIN, 0)
    for row, z in enumerate((14.8, 18.9, 22.4)):
        for i in range(8):
            s = 3.7 + i * 3.92
            lit = (i * 5 + row * 7) % 11 < 2
            sash(m, south, s, z, 1.05, 1.95, lit, 0)
            if m.detail:
                south.panel(s, z + 2.03, 1.4, .2, INFILL, .03)
                south.panel(s, z - .2, 1.35, .12, STONE, .03)
    south.panel(6.4, 1.1, 1.3, 2.2, PANE, .05)
    for s in (24.6, 29.0, 33.2):
        for z in (6.0, 10.2):
            east.panel(s, z, 2.5, 2.5, INFILL, .05)
        if m.detail:
            for i in (-.75, .75):
                east.arch(s + i, 14.8, 1.05, 2.0, INFILL, .05, 6)


def deck(x, y):
    """Roof membrane falls east, away from Occidental."""
    return 25.18 + .0465 * x


def raised(m, x0, y0, x1, y1, tops, side, cap, wall=None):
    """A roof volume whose top may slope. Corners run counterclockwise.

    `wall` is the top of an alley wall that already closes the -X face.
    """
    p = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    for i in range(4):
        j = (i + 1) % 4
        low = [deck(*p[k]) - .05 if wall is None or i != 3 else wall for k in (i, j)]
        if min(tops[i] - low[0], tops[j] - low[1]) < .1:
            continue
        m.quad((*p[i], low[0]), (*p[j], low[1]), (*p[j], tops[j]), (*p[i], tops[i]), side)
    m.quad(*[(*q, t) for q, t in zip(p, tops)], cap)


def roof(m):
    t = .38
    x0, x1, y0, y1 = -W + t, W - t, -D + t, D - t
    m.quad((x0, y0, deck(x0, 0)), (x1, y0, deck(x1, 0)), (x1, y1, deck(x1, 0)), (x0, y1, deck(x0, 0)), ROOF)
    # Inner faces and copings of the parapet.
    m.quad((x1, y0, deck(x1, 0)), (x0, y0, deck(x0, 0)), (x0, y0, TOP), (x1, y0, TOP), PLAIN)
    m.quad((x1, y1, deck(x1, 0)), (x1, y0, deck(x1, 0)), (x1, y0, TOP), (x1, y1, TOP), PLAIN)
    m.quad((x0, y1, deck(x0, 0)), (x1, y1, deck(x1, 0)), (x1, y1, 26.55), (x0, y1, 25.3), PLAIN)
    m.quad((x0, y0, deck(x0, 0)), (x0, y1, deck(x0, 0)), (x0, y1, 25.2), (x0, y0, 25.2), PLAIN)
    m.quad((-W, -D, TOP), (W, -D, TOP), (W, y0, TOP), (-W, y0, TOP), STONE)
    m.quad((x1, y0, TOP), (W, y0, TOP), (W, D, TOP), (x1, D, TOP), STONE)
    m.quad((-W, y1, 25.3), (x1, y1, 26.55), (x1, D, 26.55), (-W, D, 25.3), STONE)
    m.quad((-W, .5, 25.2), (x0, .5, 25.2), (x0, y1, 25.2), (-W, y1, 25.2), STONE)
    # Brick stair block and the ribbed metal penthouse on the alley side.
    raised(m, -W, -D + t, -12.05, -13.05, [26.85] * 4, PLAIN, ROOF, 26.85)
    raised(m, -W, -13.05, -11.9, .5, [30.48, 28.85, 28.85, 30.48], SHED, SHED, 25.2)
    # Operable monitor skylight over the central stair.
    raised(m, 3.5, -11.85, 9.8, -2.2, [deck(6, 0) + .32] * 4, CURB, CURB)
    s0, s1, r0, r1 = 3.95, 9.25, -11.35, -3.0
    raised(m, s0, r0, s1, r1, [26.35, 26.35, 27.38, 27.38], DARK, PANE)
    pane = lambda x, y, h=.05: (x, y, 26.35 + (y - r0) / (r1 - r0) * 1.03 + h)
    if m.detail:
        for i in range(5):
            x = s0 + (s1 - s0) * i / 4
            m.quad(pane(x - .06, r0), pane(x + .06, r0), pane(x + .06, r1), pane(x - .06, r1), STEEL)
        for i in range(7):
            y = r0 + .06 + (r1 - r0 - .12) * i / 6
            m.quad(pane(s0, y - .06, .06), pane(s1, y - .06, .06), pane(s1, y + .06, .06), pane(s0, y + .06, .06), STEEL)
        i, j = 1, 2
        x, y = s0 + (s1 - s0) * i / 4, r0 + (r1 - r0) * j / 6
        m.quad(pane(x + .1, y + .1), pane(x + 1.2, y + .1), pane(x + 1.2, y + 1.3), pane(x + .1, y + 1.3), LAMP)
        for a, b in (((4, -.25), (8.4, -.25)),):
            for x, y in (a, b):
                m.beam((x, y, deck(x, y)), (x, y, 27.75), .06, STEEL, 4)
            m.beam((*a, 27.75), (*b, 27.75), .06, STEEL, 4)
    # Two capped former skylight curbs.
    raised(m, -4.75, -4.0, .5, 4.0, [25.78] * 4, CURB, "c2bdb1")
    raised(m, 4.0, 2.85, 8.6, 10.7, [26.15] * 4, CURB, "c2bdb1")
    # Air handler, duct and condenser beside the penthouse.
    raised(m, -9.7, -3.2, -7.5, .5, [27.55] * 4, STEEL, STEEL)
    raised(m, -9.9, .5, -7.2, 4.1, [28.78] * 4, STEEL, STEEL)
    raised(m, -12.2, 2.9, -9.9, 4.2, [27.1] * 4, STEEL, STEEL)
    if m.detail:
        for i in range(6):
            m.box(-8.55, .95 + i * .5, 28.78, 2.1, .22, .1, DARK, bottom=False)
        m.column(-13, 9.5, deck(-13, 0), .28, .9, STEEL, 8)
        m.column(-3.4, -16.4, deck(-3.4, 0), .28, .8, STEEL, 8)
        # Seismic braces behind the two street parapets.
        for i in range(11):
            x = -10.6 + i * 2.6
            m.beam((x, y0 + 1.15, deck(x, 0)), (x, y0, 26.3), .055, STEEL, 3)
        for i in range(14):
            y = -16.2 + i * 2.5
            m.beam((x1 - 1.15, y, deck(x1, 0)), (x1, y, 26.3), .055, STEEL, 3)


def tank(m):
    """The old rooftop water tank on its splayed steel frame."""
    x, y, r, z, top = -13.86, 14.0, 2.85, 31.45, 35.6
    n = 24 if m.detail else 12
    m.column(x, y, z, r, top - z, TANK, n, cap=False)
    m.lathe(x, y, [(r, top), (0, 35.88)], TANK, n)
    m.cap(rectangle(x, y, 5.1, 5.1)[::-1], z - .4, RUSTY)
    m.box(x, y, z - .4, 5.1, 5.1, .4, RUSTY)
    feet = rectangle(x, y, 4.7, 5.9)
    heads = rectangle(x, y, 3.6, 3.6)
    foot = [(*p, deck(*p)) for p in feet]
    head = [(*p, z - .4) for p in heads]
    for a, b in zip(foot, head):
        m.beam(a, b, .16, RUSTY, 4 if m.detail else 3)
    if m.detail:
        for i in range(4):
            j = (i + 1) % 4
            m.wire(foot[i], head[j], .035, RUSTY)
            m.wire(foot[j], head[i], .035, RUSTY)
        for h in (z + .7, z + 1.8, z + 2.9, top - .1):
            m.column(x, y, h, r + .04, .09, RUSTY, n, cap=False)


def build(m):
    street(m, m.wall((-W, -D), (W, -D)), 0, 6.15, 4.05)
    street(m, m.wall((W, -D), (W, D)), 1, 6.75, 4.05)
    plain(m)
    roof(m)
    tank(m)
