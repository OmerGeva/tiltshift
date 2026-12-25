"""Eastern Columbia Building, Broadway at Ninth, downtown Los Angeles."""
from math import cos, pi, sin, tau
from art import (along, ashlar, brass, ceramic, glass, leaf, lit, metal,
                 pavers, rectangle, standing_seam, warm, washed, water)

# +X runs northeast along Broadway. -Y faces Broadway, -X faces Ninth Street.
W, E, S, N = -17.45, 17.45, -24.4, 25.0
TW, TE, TS, TN = -11.25, 11.15, -24.8, -3.2
SOUTH_CUT, NORTH_CUT, NW_END = -19.0, 18.0, 24.0

PLACE = dict(
    name="Eastern Columbia Building", at=[-118.25620425, 34.04274194], angle=51.75,
    group="attraction", view=[0, -3, 37, 18.78, 58, -17], detail=62,
    replace=[[W, TS, E, N]],
    lot=dict(ground=[W-1.1, TS-1.1, E+1.1, N+1.1], surface="plaza"))

TEAL = ceramic("7fcbb4")
PALE = ceramic("a0dcc6")
DEEP = ceramic("5bab98")
BLUE = ceramic("376a9c")
GOLD = ceramic("d9a24a")
COPPER = metal("55604c")
PATINA = standing_seam("52766a")
PATINA_LIGHT = metal("6b9080")
PANE = glass("3b4c55")
FRAME = metal("37423f")
STUCCO = ashlar("93aa9c")
STUCCO_SHADE = ashlar("7f968a")
ROOF = pavers("b9b4a5")
ROOF_DARK = "6c706a"
MARBLE = ashlar("5b4a4c")
HEDGE = leaf("4f7e46")
ROOM = ("e7ba7a", "f0cc90", "d9a869")

# Sills of the window rows, grouped by the ornament that crowns each tier.
LOW = [8.0, 11.75, 15.75, 19.4, 23.05, 26.7, 30.35, 33.95]
MIDDLE = [37.75, 40.95, 44.2]
UPPER = [49.75, 53.15]
WINDOW = 2.1
REVEAL = .42


def pier(m, f, s, w, z, top, tint=TEAL):
    """Front and two returns only. The back is buried in the wall."""
    a, b = s-w/2, s+w/2
    d = -REVEAL-.04
    m.quad(f.pt(a, z), f.pt(b, z), f.pt(b, top), f.pt(a, top), tint)
    m.quad(f.pt(b, z), f.pt(b, z, d), f.pt(b, top, d), f.pt(b, top), DEEP)
    m.quad(f.pt(a, z, d), f.pt(a, z), f.pt(a, top), f.pt(a, top, d), DEEP)
    m.quad(f.pt(a, top), f.pt(b, top), f.pt(b, top, d), f.pt(a, top, d), PALE)
    if m.detail:
        # Two shallow flutes, drawn as shade and glaze.
        for u in ((-.25, .25) if w < 1 else (-.32, 0, .32)):
            f.panel(s+u*w, z+.1, .1, top-z-.55, DEEP if w < 1 or u else PALE, .035)


def spacing(length, groups, first=None, last=None):
    """Window centres and solid piers for groups of bays between end piers."""
    bay, thin, wide = 1.45, .76, 1.36
    used = sum(n*bay+(n-1)*thin for n in groups)+(len(groups)-1)*wide
    spare = length-used
    first = spare/2 if first is None else first
    last = spare-first
    piers, bays, s = [(first/2, first)], [], first
    for g, n in enumerate(groups):
        for i in range(n):
            bays.append(s+bay/2)
            s += bay
            if i < n-1:
                piers.append((s+thin/2, thin))
                s += thin
        if g < len(groups)-1:
            piers.append((s+wide/2, wide))
            s += wide
    piers.append((length-last/2, last))
    return piers, bays, bay


def occupied(seed, i, j):
    return (seed*13+i*i*5+j*11+i*j*7) % 19 < 3


def crest(m, f, s, w, top):
    """Blue stepped fin between gilded flutes at the head of a bay."""
    f.panel(s, top-3.05, w, 2.8, DEEP, -.3)
    f.panel(s, top-3.05, w, 1.15, GOLD, -.2)
    f.panel(s, top-2.75, .5, 2.65, BLUE, -.08)
    if m.detail:
        f.box(s, top-3.2, w+.02, .3, .22, BLUE, -.2)
        f.box(s, top-2.9, .3, .26, 3.0, BLUE, -.02)
        for t in (-1, 1):
            f.panel(s+t*.52, top-1.9, .2, .75, GOLD, -.17)


def facade(m, a, b, z, top, groups, rows, seed, first=None, crests=(), belt=True, gate=None):
    f = m.wall(a, b)
    piers, bays, w = spacing(f.length, groups, first)
    for s, width in piers:
        broad = width > 1
        foot = 7.4 if gate and gate[0] < s < gate[1] else z
        pier(m, f, s, width, foot, top+(.3 if broad else .05), PALE if broad else TEAL)
    crests = (top,)+tuple(crests)
    for i, s in enumerate(bays):
        # One recessed ribbon. Copper spandrels sit across it close up.
        over = gate and gate[0] < s < gate[1]
        lo, hi = rows[1 if over else 0], rows[-1]+WINDOW
        f.panel(s, lo, w, hi-lo, PANE if m.detail else glass("45524f"), -.36)
        for j, sill in enumerate(rows):
            if over and j == 0:
                continue
            if occupied(seed, i, j):
                f.panel(s, sill+.06, w-.16, WINDOW-.12, warm(ROOM[(i+j) % 3]), -.31)
            if m.detail:
                f.panel(s, sill, .09, WINDOW, FRAME, -.26)
                f.panel(s, sill+1.42, w, .08, FRAME, -.27)
            if j < len(rows)-1 and not any(sill+WINDOW < c < rows[j+1]+.5 for c in crests):
                gap = rows[j+1]-sill-WINDOW
                if m.detail:
                    f.panel(s, sill+WINDOW, w, gap, COPPER, -.28)
                    f.panel(s, sill+WINDOW+.3, .55, gap-.6, metal("748065"), -.24)
                elif gap > .9 and j % 2:
                    f.panel(s, sill+WINDOW, w, gap, COPPER, -.28)
        for c in crests:
            crest(m, f, s, w, c)
        if belt and rows[0] < 36 < rows[-1]:
            f.panel(s, 36.15, w, 1.35, GOLD, -.18)
            f.panel(s, 36.0, .46, 1.65, BLUE, -.1)
        if m.detail and rows[0] < 14:
            # Gilded chevrons above the second row.
            for k in range(2):
                y = 14.15+k*.6
                for t in (-1, 1):
                    m.quad(f.pt(s, y, -.2), f.pt(s+.5, y+.42, -.2),
                           f.pt(s+.5, y+.7, -.2), f.pt(s, y+.28, -.2), GOLD) if t > 0 else \
                        m.quad(f.pt(s-.5, y+.42, -.2), f.pt(s, y, -.2),
                               f.pt(s, y+.28, -.2), f.pt(s-.5, y+.7, -.2), GOLD)


def rim(m, a, b, z, top, tint=DEEP):
    f = m.wall(a, b)
    f.box(f.length/2, z, f.length, .4, top-z, tint, -.62)


def bodies(m):
    k = REVEAL
    # The Broadway vestibule is an actual two-storey recess.
    lobby = [(-3.75, TS+k), (-3.75, -20.6), (3.65, -20.6), (3.65, TS+k)]
    west = [(W+k, S+k), (TW+k, S+k), (TW+k, TS+k)]
    rest = [(TE-k, TS+k), (TE-k, S+k), (E, S+k), (E, N), (TW+k, N), (TW+k, NW_END), (W+k, NW_END)]
    m.prism(west+lobby+rest, 0, 7.9, TEAL, cap=False)
    m.cap(lobby[::-1], 7.9, GOLD)
    plain = west+rest
    m.prism(plain, 7.9, 36.6, TEAL, cap=False)
    # Stucco on the two party walls.
    middle = [(TW+k, TS+k), (TE-k, TS+k), (TE-k, SOUTH_CUT+k), (E, SOUTH_CUT+k), (E, N),
              (TW+k, N), (TW+k, NORTH_CUT), (W+k, NORTH_CUT), (W+k, SOUTH_CUT+k), (TW+k, SOUTH_CUT+k)]
    m.prism(middle, 36.6, 48.1, TEAL, ROOF)
    for x0, x1, y0, y1 in ((W, TW, S, SOUTH_CUT), (TE, E, S, SOUTH_CUT), (W, TW, NORTH_CUT, NW_END)):
        m.box((x0+x1)/2, (y0+y1)/2, 36.55, x1-x0-.9, y1-y0-.1, .09, ROOF_DARK, top=ROOF, bottom=False)
    m.prism([(TW+k, TS+k), (TE-k, TS+k), (TE-k, TN-k), (TW+k, TN-k)], 48.1, 57.9, TEAL, ROOF_DARK)


def street_fronts(m):
    z = 4.95
    facade(m, (W, S), (TW, S), z, 39.4, [2], LOW, 1, 1.75, belt=False)
    facade(m, (TE, S), (E, S), z, 39.4, [2], LOW, 2, .8, belt=False)
    facade(m, (W, NORTH_CUT), (W, SOUTH_CUT), z, 49.5, [3]*5, LOW+MIDDLE, 3)
    facade(m, (W, NW_END), (W, NORTH_CUT), z, 39.4, [2], LOW, 4, 1.7, belt=False)
    facade(m, (W, SOUTH_CUT), (W, S), z, 39.4, [2], LOW, 5, .75, belt=False)
    # The Broadway tower runs through all three tiers without a setback.
    facade(m, (TW, TS), (TE, TS), 4.95, 58.5, [3]*3, LOW+MIDDLE+UPPER, 6, crests=(49.5,), gate=(7.4, 15.0))
    # Returns above the low corner wings.
    facade(m, (TW, SOUTH_CUT), (TW, TS), 36.7, 49.5, [2], MIDDLE, 7, .75)
    facade(m, (TE, TS), (TE, SOUTH_CUT), 36.7, 49.5, [2], MIDDLE, 8, 1.7)
    facade(m, (W, SOUTH_CUT), (TW, SOUTH_CUT), 36.7, 49.5, [2], MIDDLE, 9, 1.7)
    facade(m, (TE, SOUTH_CUT), (E, SOUTH_CUT), 36.7, 49.5, [2], MIDDLE, 10, .75)
    facade(m, (TW, N), (TW, NORTH_CUT), 36.7, 49.5, [2], MIDDLE, 11, 1.7)
    facade(m, (TW, TN), (TW, TS), 48.1, 58.5, [3]*3, UPPER, 12)
    facade(m, (TE, TS), (TE, TN), 48.1, 58.5, [3]*3, UPPER, 13)
    facade(m, (TE, TN), (TW, TN), 48.1, 58.5, [3]*3, UPPER, 14)
    for a, b, z0, z1 in [
            ((W, S), (TW, S), 36.6, 39.1), ((TE, S), (E, S), 36.6, 39.1),
            ((W, SOUTH_CUT), (W, S), 36.6, 39.1), ((W, NW_END), (W, NORTH_CUT), 36.6, 39.1),
            ((W, NORTH_CUT), (W, SOUTH_CUT), 48, 49.2), ((W, SOUTH_CUT), (TW, SOUTH_CUT), 48, 49.2),
            ((TE, SOUTH_CUT), (E, SOUTH_CUT), 48, 49.2),
            ((TW, TN), (TW, TS), 57.8, 58.2), ((TW, TS), (TE, TS), 57.8, 58.2),
            ((TE, TS), (TE, TN), 57.8, 58.2), ((TE, TN), (TW, TN), 57.8, 58.2)]:
        rim(m, a, b, z0, z1)


def shops(m):
    """Glazed storefronts with a marble plinth and a blank blue fascia."""
    runs = [((W, S), (TW, S)), ((TW, TS), (-3.75, TS)), ((3.65, TS), (TE, TS)), ((TE, S), (E, S)),
            ((W, NW_END), (W, S))]
    for j, (a, b) in enumerate(runs):
        f = m.wall(a, b)
        L, s = f.length, f.length/2
        f.box(s, 3.72, L, 1.0, 1.0, BLUE, -.18)
        f.box(s, 4.66, L, 1.16, .3, GOLD, -.16)
        f.box(s, 3.5, L, 1.12, .24, GOLD, -.16)
        f.box(s, 0, L, .5, .55, MARBLE, -.22)
        n = max(2, round(L/3.05))
        for i in range(n):
            u = (i+.5)*L/n
            on = (i*5+j*3) % 7 < 3
            f.panel(u, .55, L/n-.22, 2.95, warm("c79f68") if on else PANE, -.3)
            if m.detail:
                f.panel(u, 2.75, L/n-.22, .08, FRAME, -.26)
                f.box(u-L/n/2+.09, .5, .18, .3, 3.02, FRAME, -.16)
            if on:
                m.light(*f.xy(u, 1.0), 2.3, 3.3, "ffc987")
        f.box(L-.12, 0, .24, .5, 3.6, MARBLE, -.2)


def entrance(m):
    back = m.wall((-3.75, -20.6), (3.65, -20.6))
    c = back.length/2
    back.panel(c, 0, 7.3, 2.95, FRAME, .05)
    for i in range(4):
        back.panel(c+(i-1.5)*1.7, .12, 1.45, 2.6, warm("d8b077"), .1)
    back.panel(c, 2.95, 7.4, .5, GOLD, .08)
    back.panel(c, 3.45, 7.4, 1.0, BLUE, .06)
    # An original fan of plain gilded rays.
    n = 13 if m.detail else 7
    for i in range(n):
        t = pi*(i+.5)/n
        h = pi/n*.36
        r = min(3.3, 3.45/max(abs(cos(t)), .01))
        m.tri(back.pt(c, 4.45, .12), back.pt(c+r*cos(t-h), 4.45+r*sin(t-h), .12),
              back.pt(c+r*cos(t+h), 4.45+r*sin(t+h), .12), brass("d6a04c"))
    for x in (-1.1, 1.1):
        back.box(c+x, 3.3, .55, .5, 4.6, TEAL, .28)
    f = m.wall((TW, TS), (TE, TS))
    mid = 11.2-.05
    # Teal and blue ribs drop over the lip of the opening.
    f.box(mid, 7.45, 7.5, .5, .65, GOLD, -.2)
    f.panel(mid, 8.1, 7.3, 3.5, DEEP, -.3)
    for i in range(3):
        s = mid+(i-1)*2.21
        f.box(s, 7.1, .42, .45, 5.4, BLUE, -.08)
        for t in (-1, 1):
            f.panel(s+t*.47, 8.2, .48, 1.0, GOLD, -.2)
            f.panel(s+t*.47, 9.2, .4, 1.5, PANE, -.24)
            f.panel(s+t*.47, 10.7, .48, 1.0, GOLD, -.2)
    for x in (-3.6, 3.6):
        f.box(mid+x, 0, .75, .62, 8.1, PALE, -.18)
    m.light(-.05, -22.6, 5.6, 7.0, "ffc06c")


def party_walls(m):
    """Painted plaster and small rear windows, with two stacks of balconies."""
    for a, b, z, top in (((TW+.42, NW_END), (W+.42, NW_END), 0, 39.1),
                         ((TW+.42, NORTH_CUT), (W+.42, NORTH_CUT), 36.6, 49.2)):
        f = m.wall(a, b)
        f.box(f.length/2, z, f.length, .4, top-z, STUCCO, -.17)
    for j, (a, b, count) in enumerate([((E, S+.5), (E, N), 13), ((E, N), (TW+.45, N), 7)]):
        f = m.wall(a, b)
        f.panel(f.length/2, 0, f.length, 48.1, STUCCO, .03)
        for i in range(count):
            s = (i+.5)*f.length/count
            if m.detail:
                f.panel(s, 8.0, 1.5, 38.3, STUCCO_SHADE, .05)
            for r, z in enumerate(LOW+MIDDLE):
                on = occupied(21+j, i, r)
                if j == 0 and s < 5.6 and z > 36:
                    continue
                if m.detail or on:
                    f.panel(s, z, 1.3, 1.95, warm(ROOM[(i+r) % 3]) if on else PANE, .08)
        if not m.detail:
            for i in range(count):
                s = (i+.5)*f.length/count
                top = 36 if j == 0 and s < 5.6 else 46.3
                f.panel(s, 8.0, 1.3, top-8, glass("66786f"), .055)
        t = 25.4 if j == 0 else 14.8
        for z in (LOW+MIDDLE)[2::1 if m.detail else 3]:
            f.box(t, z-.25, 3.6, 1.35, .16, FRAME, .68)
            if m.detail:
                f.panel(t, z+.65, 3.6, .1, FRAME, 1.34)
                f.panel(t, z-.1, 3.6, .1, FRAME, 1.34)
                for u in range(7):
                    f.panel(t-1.75+u*.583, z-.1, .07, .8, FRAME, 1.34)


def terrace(m):
    """Pool deck, hedges and roof houses behind the clock tower."""
    deck = [(-13, .3), (8.6, .3), (8.6, 24.6), (-10.3, 24.6), (-10.3, 17.5), (-13, 17.5)]
    m.prism(deck, 48.1, 49.65, STUCCO, ROOF)
    m.box(0, 14.75, 49.6, 5.0, 14.4, .16, PALE, bottom=False)
    m.box(0, 14.75, 49.7, 4.1, 13.5, .1, water("58c9d6"), bottom=False)
    m.box(1.8, .6, 48.1, 15.4, 7.0, 4.4, STUCCO, top=ROOF, bottom=False)
    m.box(1.8, 3.6, 52.4, 14.8, 1.0, .8, HEDGE, bottom=False)
    m.box(6.2, 12.2, 49.6, 1.6, 16.5, 3.5, HEDGE, bottom=False)
    m.box(-9.6, 4.6, 48.1, 5.6, 6.6, 3.9, STUCCO, top=ROOF, bottom=False)
    m.box(12.9, 9, 48.1, 9.1, 16.6, 3.3, STUCCO, top=ROOF_DARK, bottom=False)
    m.box(13.5, 21.1, 48.1, 7.9, 7.8, 9.8, STUCCO, top=ROOF, bottom=False)
    m.box(14.3, -7.2, 48.1, 6.3, 15.4, 9.9, STUCCO, top=ROOF_DARK, bottom=False)
    if not m.detail:
        return
    m.box(12.2, 21.9, 57.9, 2.6, 2.2, .5, PATINA_LIGHT, bottom=False)
    for x, y, w, d, h, z in ((11.5, 5.3, 4.2, 2.6, 2.6, 51.4), (14.6, 9.4, 2.4, 3.2, 1.6, 51.4),
                             (14.0, 13.6, 3.0, 2.4, 1.9, 51.4), (14.5, -3.4, 3.2, 2.6, 1.4, 58),
                             (14.1, -9.6, 3.6, 4.2, 1.1, 58)):
        m.box(x, y, z, w, d, h, metal("aab0a7"), bottom=False)
        m.box(x, y, z+h, w*.6, d*.6, .25, FRAME, bottom=False)
    for i in range(6):
        y = 9.0+i*2.2
        m.box(-4.1, y, 49.65, 1.8, .7, .35, "e6dfcd", bottom=False)
        if i % 2:
            m.column(-5.9, y, 49.65, .06, 2.3, FRAME, 4)
            m.column(-5.9, y, 51.9, 1.35, .5, "eee4cf", 8, upper=.08)
    m.light(0, 14.7, 50.4, 6, "72dce0")
    for x, y in ((-15.2, -8), (-15.2, 4), (-14.9, 13)):
        m.dome(x, y, 48.1, .9, 1.9, HEDGE, 7, 3)


def clock_side(m, f):
    L, c = f.length, f.length/2
    z, top = 57.9, 67.7
    # Corners and paired piers around the dial.
    corner, grille, thin = 1.75, 1.5, .95
    inner = 1.35
    dial = L-2*(corner+2*grille+thin+inner)
    for t in (-1, 1):
        def at(u):
            return c+t*(c-u)
        pier(m, f, at(corner/2), corner, z, top, PALE)
        pier(m, f, at(corner+grille+thin/2), thin, z, top-.15)
        pier(m, f, at(corner+2*grille+thin+inner/2), inner, z, top, PALE)
        for k in range(2):
            s = at(corner+grille/2+k*(grille+thin))
            f.panel(s, 58.9, grille, 8.7, BLUE, -.36)
            f.panel(s, 59.2, grille-.24, 8.3, GOLD, -.3)
            if m.detail:
                for j in range(9):
                    y = 59.5+j*.88
                    f.panel(s-.29, y, .26, .52, "54402a", -.26)
                    f.panel(s+.29, y, .26, .52, "54402a", -.26)
            m.light(*f.xy(s, .7), 60.2, 3.6, "ffb14a")
        for h, u in ((62.0, .55), (61.2, 1.75)):
            f.panel(c+t*(dial/2-u), 58, .8, h-58, PALE, -.2)
    f.panel(c, 58, dial, 9.0, TEAL, -.36)
    f.panel(c, 67.0, dial, .55, GOLD, -.25)
    mark = lit("ffe9bd")
    n = 12
    for i in range(n):
        a = tau*i/n
        ca, sa = cos(a), sin(a)
        r0, r1, h = 1.95, 2.8, .1
        m.quad(f.pt(c+r0*sa-h*ca, 64+r0*ca+h*sa, -.2), f.pt(c+r1*sa-h*ca, 64+r1*ca+h*sa, -.2),
               f.pt(c+r1*sa+h*ca, 64+r1*ca-h*sa, -.2), f.pt(c+r0*sa+h*ca, 64+r0*ca-h*sa, -.2), mark)
    for a, r, h in ((tau*10.15/12, 1.6, .2), (tau*9/60, 2.35, .16)):
        ca, sa = cos(a), sin(a)
        m.quad(f.pt(c-.4*sa+h*ca, 64-.4*ca-h*sa, -.1), f.pt(c+r*sa+h*.5*ca, 64+r*ca-h*.5*sa, -.1),
               f.pt(c+r*sa-h*.5*ca, 64+r*ca+h*.5*sa, -.1), f.pt(c-.4*sa-h*ca, 64-.4*ca+h*sa, -.1),
               lit("fff6e2"))
    m.light(*f.xy(c, 1.2), 61.4, 6.2, "55e0d2")
    # The broad upper band stays blank.
    if m.detail:
        for i in range(27):
            f.panel(.8+i*(L-1.6)/26, 67.9, .1, 2.65, DEEP, -.39)
        for i in range(24):
            f.box((i+.5)*L/24, 70.75, .5, .3, .5, GOLD, -.24)


def clock_tower(m):
    x0, x1, y0, y1 = -10.55, 10.55, -24.25, -3.75
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    k = .42
    body = [(x0+k, y0+k), (x1-k, y0+k), (x1-k, y1-k), (x0+k, y1-k)]
    cx, cy = 0, (y0+y1)/2
    m.prism(body, 57.9, 70.7, TEAL, cap=False)
    well = rectangle(cx, cy, 13.4, 13.4)
    m.cap(body, 70.7, "77796c", [well[::-1]])
    m.prism(well[::-1], 63.8, 70.7, ROOF_DARK, cap=False)
    m.cap(well, 63.8, "4b4f4b")
    for f in m.walls(body):
        f.box(f.length/2, 70.7, f.length+.24, .5, .62, GOLD, -.13)
    for f in m.walls(ring):
        clock_side(m, f)
    crown(m, cx, cy)


def fin(m, p, q, width, depth):
    """A sloping copper buttress with vertical sides."""
    dx, dy = q[0]-p[0], q[1]-p[1]
    r = (dx*dx+dy*dy)**.5
    u, v = -dy/r*width/2, dx/r*width/2
    a, b = (p[0]-u, p[1]-v), (p[0]+u, p[1]+v)
    c, d = (q[0]-u, q[1]-v), (q[0]+u, q[1]+v)
    z, h = p[2], q[2]
    m.quad((*a, z-depth), (*c, h-depth), (*c, h), (*a, z), PATINA)
    m.quad((*d, h-depth), (*b, z-depth), (*b, z), (*d, h), PATINA)
    m.quad((*a, z), (*c, h), (*d, h), (*b, z), PATINA_LIGHT)
    m.quad((*b, z-depth), (*d, h-depth), (*c, h-depth), (*a, z-depth), PATINA)
    m.quad((*b, z-depth), (*a, z-depth), (*a, z), (*b, z), PATINA)


def crown(m, x, y):
    """Smokestack held by four flying buttresses."""
    posts = []
    for i in range(4):
        a = pi/4+i*pi/2
        ca, sa = cos(a), sin(a)

        def at(r, z):
            return (x+r*ca, y+r*sa, z)
        fin(m, at(13.2, 72.5), at(3.7, 77.0), .85, 1.35)
        fin(m, at(3.7, 77.4), at(1.2, 79.5), .7, 1.5)
        px, py, _ = at(3.7, 0)
        posts.append((px, py))
        m.box(px, py, 63.8, 1.05, 1.05, 15.0, PATINA, a, bottom=False)
        ex, ey, _ = at(12.9, 0)
        m.box(ex, ey, 71.2, 1.1, .95, 1.75, PATINA, a, bottom=False)
        if m.detail:
            for r in (6.2, 8.6, 11.0):
                sx, sy, sz = at(r, 72.5+(13.2-r)*4.5/9.5)
                m.box(sx, sy, sz-.1, .3, .9, .62, PATINA_LIGHT, a, bottom=False)
            for j in range(5):
                m.box(px, py, 76.3+j*.48, 1.22, 1.22, .16, PATINA_LIGHT, a)
    # Shallow arched ties between the posts.
    for i, p in enumerate(posts):
        q = posts[(i+1) % 4]
        mx, my = along(p, q, .5)
        fin(m, (*p, 74.8), (mx, my, 75.7), .55, .9)
        fin(m, (mx, my, 75.7), (*q, 74.8), .55, .9)
    m.column(x, y, 63.8, 1.75, 13.0, PATINA, 8, cap=False, phase=pi/8)
    m.column(x, y, 76.8, 1.75, .8, PATINA_LIGHT, 8, 1.35, cap=False, phase=pi/8)
    m.column(x, y, 77.6, 1.35, 3.3, PATINA, 8, cap="2f3633", phase=pi/8)
    if m.detail:
        for i in range(8):
            a = i*tau/8
            m.box(x+1.3*cos(a), y+1.3*sin(a), 76.9, .3, .34, 3.9, PATINA_LIGHT, a, bottom=False)
    for t in (-1, 1):
        m.light(x+t*4.6, y-t*2, 73.2, 6.5, "c9f0b8")


def build(m):
    bodies(m)
    street_fronts(m)
    shops(m)
    entrance(m)
    party_walls(m)
    terrace(m)
    clock_tower(m)
