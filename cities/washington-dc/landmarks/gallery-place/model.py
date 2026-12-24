"""Gallery Place, flats and offices over a street of mismatched shopfronts."""
from math import cos, sin, tau, degrees
from art import (ashlar, brick, glass, warm, metal, curtain, curved_glass, washed,
                 pavers, turf, circle, edges)

PLACE = dict(
    name="Gallery Place",
    at=[-77.0211459, 38.8992151],
    angle=0,
    group="building",
    order=96,
    detail=62,
    replace=[[0, 0, 4, 4]],
    clear=[[(-33.2, -22), (-15.8, -22), (-15.8, 18.8), (-33.2, 18.8)]],
    view=[-12, 8, 15, 17.85, 56, 140],
)

ROOF, EAVE, DECK = 36.84, 35.9, 10.8     # median roof survey, then estimates
PEAK = 42.47                             # survey maximum
cream, tan = ashlar("dcd2bf"), ashlar("cdbd9f")
grey, pale = "8e9292", "ebe3d2"
teal, jade = "7fa598", "5f9485"
pane, night = glass("40566c"), glass("354759")
room = [warm("6d6452"), warm("756a55"), warm("5f6468")]
white, gravel = "e9e8e3", "b7b6b1"
plant, solar = "a9aeae", glass("2f3e52")

# Roof lines from the survey, squared up. Counterclockwise from the southwest.
FLATS = [(-54.2, -43.6), (-15.4, -43.6), (-15.4, -22.4), (-33.5, -22.4), (-33.5, 19.1),
         (-13.4, 19.1), (-13.4, 54), (-26.4, 54), (-26.4, 38.9), (-54.2, 38.9)]
OFFICE = [(-15.4, -42.9), (28.9, -42.9), (28.9, -47.8), (50.5, -47.8), (50.5, 19.4),
          (42, 19.4), (42, 54), (10.9, 54), (10.9, 19.1), (-15.4, 19.1)]
PODIUM = [(-54.2, -43.6), (-41, -46.3), (-27.8, -46.3), (-26, -43.6), (28.9, -43.3),
          (28.9, -47.8), (54.4, -47.8), (54.4, 18.9), (42, 19.4), (42, 54), (10.9, 54),
          (10.9, 19.1), (-13.4, 19.1), (-13.4, 54), (-42.3, 54), (-54.2, 38.9)]
ROUND = (-47.7, -41.1)
DRUM = (-47.4, 46.5)
# Plant court on the offices: 7 m margins, doubled along the south side.
COURT = (-15.4+7, -42.9+14, 50.5-7, 19.4-7)


def inset(ring, d):
    """Move each side of a right-angled outline inward, by one or many distances."""
    n = len(ring)
    d = d if isinstance(d, list) else [d]*n
    lines = []
    for i, (a, b) in enumerate(edges(ring)):
        if abs(b[0]-a[0]) > abs(b[1]-a[1]):
            lines.append((1, a[1]+d[i]*(1 if b[0] > a[0] else -1)))
        else:
            lines.append((0, a[0]-d[i]*(1 if b[1] > a[1] else -1)))
    out = []
    for i in range(n):
        p = [0, 0]
        for axis, v in (lines[i-1], lines[i]):
            p[axis] = v
        out.append(tuple(p))
    return out


def lived_in(i, j, k):
    """The same scattered rooms at either scale."""
    return (i*53+j*37+k*71+i*k*13+j*k*7) % 100 < 17


def stack(m, w, i, k, s, wide, z, h, floors, *, pair=True, tall=.62):
    """One column of windows, joined in twos by a grey spandrel."""
    j = 0
    while j < floors:
        n = 2 if pair and j+1 < floors else 1
        b = z+j*h+h*.2
        w.panel(s, b, wide, (n-1)*h+tall*h, pane, .06)
        if n == 2:
            w.panel(s, b+tall*h, wide, h*(1-tall), grey, .1)
        for f in range(n):
            if lived_in(i, j+f, k):
                w.panel(s+wide*.23, b+f*h, wide*.44, tall*h, room[(j+f+k) % 3], .12)
        if m.detail:
            w.panel(s, b-.16, wide+.3, .16, pale, .13)
            w.panel(s, b, .1, tall*h, grey, .16)
            if n == 2:
                w.panel(s, b+h, .1, tall*h, grey, .16)
        j += n


def corner(m, w, i, s, wide, z, h, floors):
    """Dark glazed corners rise in two-storey bands."""
    for j in range(0, floors, 2):
        n = min(2, floors-j)
        w.panel(s, z+j*h+.25, wide, n*h-.5, night, .09)
        for f in range(n):
            if lived_in(i+3, j+f, 5):
                w.panel(s+wide*.22, z+(j+f)*h+.5, wide*.4, h*.66, room[f], .14)
        if m.detail:
            for q in range(1, 2*n):
                w.panel(s, z+j*h+q*h/2-.05, wide, .1, grey, .17)


def dress(m, w, i, z, h, floors, bay, wide, *, ends=(False, False), eaves=True,
          pair=True, skip=None, balcony=False, tall=.62, glazed=None):
    lo, hi = (4.3 if ends[0] else .8), w.length-(4.3 if ends[1] else .8)
    if ends[0]:
        corner(m, w, i, 2.2, 3.9, z, h, floors)
    if ends[1]:
        corner(m, w, i+1, w.length-2.2, 3.9, z, h, floors)
    n = max(1, round((hi-lo)/bay))
    step = (hi-lo)/n
    # At a distance a wall can share its floor bands between the columns.
    banded = not m.detail and not skip and (not pair or not eaves)
    if banded:
        for k in range(n):
            s, size = lo+step*(k+.5), min(wide, step*.72)
            w.panel(s, z+.2*h, size, (floors-1+tall)*h, pane, .05)
            for j in range(floors):
                if lived_in(i, j, k):
                    w.panel(s+size*.23, z+(j+.2)*h, size*.44, tall*h, room[(j+k) % 3], .12)
        for j in range(1, floors):
            w.panel((lo+hi)/2, z+(j-.8+tall)*h, hi-lo, (1-tall)*h, tan if not pair else cream, .08)
    for k in range(0 if banded else n):
        s = lo+step*(k+.5)
        if skip and skip[0] < s < skip[1]:
            continue
        if k == glazed:
            corner(m, w, i+2, s, step*.86, z, h, floors)
        else:
            stack(m, w, i, k, s, min(wide, step*.72), z, h, floors, pair=pair, tall=tall)
        if eaves and m.detail:
            w.box(s-step/2, EAVE-2.5, .3, .85, 2.5, jade, .42)
            if balcony:
                w.box(s, z+(floors-1)*h, 2.1, 1.1, .16, grey, .55)
                w.box(s, z+(floors-1)*h+.16, 2.1, .07, .85, metal("a9aca9"), 1.06)
    if m.detail:
        for j in range(2, floors, 2):
            w.panel(w.length/2, z+j*h-.06, w.length, .14, tan, .045)


def roof(m, ring, paint):
    """A green metal eave stands clear of the wall and frames a flat roof."""
    m.prism(ring, EAVE, ROOF, teal, cap=teal)
    m.cap(inset(ring, 1.25), ROOF+.07, paint)


def shop(m, w, s, wide, top, paint, trim, kind, seed):
    """An unlettered two-storey shopfront with its own cornice and rhythm."""
    w.box(s, -2.5, wide, .9, top+2.5, paint, .3)
    w.box(s, top-.55, wide+.35, 1.35, .55, trim, .45)
    n = max(2, round(wide/2.3))
    step = (wide-.8)/n
    for j in range(n):
        u = s-wide/2+.4+step*(j+.5)
        lower = warm("8c7a5b") if (j+seed) % 3 == 0 else glass("46545b")
        upper = room[0] if (j*2+seed) % 5 == 0 else pane
        w.panel(u, .35, step*.8, 3.5, lower, .79)
        if kind == "arch":
            w.arch(u, 5.3, step*.66, top-6.8, upper, .79, 8 if m.detail else 4)
        else:
            w.panel(u, 5.2, step*.82, top-6.6, upper, .79)
        if m.detail:
            w.box(u-step/2, .2, .2, .22, top-1, trim, .84)
            if kind != "arch":
                w.panel(u, 5.2+(top-6.6)*.6, step*.82, .13, trim, .84)
    w.box(s, 4.15, wide, 1.05, .55, trim, .38)
    if m.detail and seed % 2:
        w.box(s, 3.75, wide*.6, 1.7, .14, "3c4444", 1.45)


def rotunda(m):
    """Red columns, green bands and a gilt lotus mark the Metro corner."""
    x, y = DRUM
    red, gold, green = metal("8d2d2f"), "d99a45", metal("2e6f56")
    n = 24 if m.detail else 12
    m.column(x, y, -2.5, 5.7, 7, "5a5049", n, cap=False)
    m.column(x, y, 4.4, 6.75, 1.15, green, n)
    m.column(x, y, 5.55, 6.5, 3.2, curved_glass("4f6670"), n, cap=False)
    m.column(x, y, 8.6, 6.75, .5, green, n, cap=False)
    m.column(x, y, 9.1, 6.7, 1.1, gold, n, cap=False)
    # A tiled eave surrounds the open terrace.
    m.column(x, y, 10.15, 7.0, .35, red, n, upper=7.6, cap=False)
    m.lathe(x, y, [(7.6, 10.5), (7.62, 10.85), (5.9, 11.5), (5.9, DECK)], "d08b4d", n)
    for j in range(12):
        a = tau*(j+.5)/12
        # The terrace buildings hide the inland columns.
        if not 20 < degrees(a) < 250:
            continue
        px, py = x+6.95*cos(a), y+6.95*sin(a)
        m.column(px, py, -2.5, .62, 4.1, "cbbca3", 8)
        m.column(px, py, 1.6, .42, 8.7, red, 8, cap=False)
        if m.detail:
            m.beam((px, py, 9.9), (x+8.05*cos(a), y+8.05*sin(a), 10.5), .17, red, 4)
        if j % 3 == 1:
            b = tau*j/12
            c, s = cos(b), sin(b)
            q = [(x+6.72*c+t*s, y+6.72*s-t*c) for t in (1.1, -1.1)]
            m.quad((*q[1], 5.85), (*q[0], 5.85), (*q[0], 8.3), (*q[1], 8.3), room[1])
    m.cap(circle(x, y, 5.95, n), DECK+.1, pavers("a8695d"))
    m.column(x, y, DECK, 2.5, 1.5, "e6d3aa", 8)
    m.column(x, y, DECK+1.5, 2.9, .35, gold, 8)
    for j in range(8):
        a = tau*j/8
        c, s = cos(a), sin(a)
        def p(r, t, z):
            return (x+r*c-t*s, y+r*s+t*c, z)
        o, l, u, v = p(1.5, 0, 14.6), p(2.1, -.95, 13.6), p(1.5, -.6, 12.6), p(1.5, .6, 12.6)
        r = p(2.1, .95, 13.6)
        for f in ((u, v, r), (u, r, o), (u, o, l)):
            m.tri(*f, gold)
            m.tri(*f[::-1], gold)
    m.column(x, y, 12.6, 1.1, 1.2, washed("e6b566"), 8)
    m.light(x-5.6, y+5.6, 4, 9, "ffb56a")


def curved_bay(m, w, s, half, out, z, top, frame, fill, floors, seed):
    """A shallow bowed window with metal bands beneath the eave."""
    n = 8 if m.detail else 6
    arc = [w.xy(s+half*t, .02+out*(1-t*t)) for t in [2*j/n-1 for j in range(n+1)]]
    ring = arc+[w.xy(s+half, -.4), w.xy(s-half, -.4)]
    m.prism(ring, z, top, fill, cap=frame, bottom=True)
    h = (top-z)/floors
    for q, (a, b) in enumerate(zip(arc, arc[1:])):
        f = m.wall(a, b)
        for j in range(floors+1):
            f.panel(f.length/2, min(top-.8, max(z, z+j*h-.4)), f.length, .8, frame, .06)
        for j in range(floors):
            if lived_in(seed, j, q):
                f.panel(f.length/2, z+j*h+.5, f.length*.8, h-1, room[j % 3], .07)
        if m.detail or q == 0:
            f.panel(.1, z, .2, top-z, frame, .09)


def west_shops(m):
    w = m.wall((-54.2, 38.9), (-54.2, -33.4))
    fronts = [(8.3, 7.6, 10.2, metal("4f5354"), "73706a", "", 1),
              (18.6, 11.6, 10.4, "d6d4cb", "eeeae0", "arch", 2),
              (29.1, 8, 9.7, metal("5f8a78"), "80a593", "", 3),
              (38.4, 8.2, 10, metal("556c80"), "899aa6", "", 4),
              (47.5, 8, 9.4, metal("594450"), "8c7780", "", 5),
              (56.4, 7.6, 10.3, brick("9b5447"), "c7a183", "arch", 6),
              (66, 9, 9.8, "cfc4ad", "ebe1cd", "", 7)]
    for f in fronts:
        shop(m, w, *f)
    for s in (12.4, 24.8, 33.7, 43, 52.1, 60.8, 71.2):
        w.box(s, -2.5, .75, 1.1, DECK+2.2, tan, .3)
    # The bracketed stone canopy next to the corner pavilion.
    w.box(4, DECK+1.2, 10.4, 2.9, .5, tan, 1)
    w.box(2.2, -2.5, 3.2, .8, DECK+3.7, tan, .2)
    if m.detail:
        for j in range(6):
            w.box(-.4+j*1.8, DECK+.3, .28, 2, .9, pale, .9)
    for s in (12, 36, 60):
        m.light(*w.xy(s, 2.2), 3.5, 8, "ffc27d")


def flats(m):
    z, floors = DECK, 9
    h = (EAVE-z)/floors
    ring = inset(FLATS, [1, -1.2]+[1]*8)
    m.prism(ring, z, EAVE, cream, cap=False)
    ends = {2: (0, 1), 5: (0, 0), 6: (0, 1), 7: (1, 1), 8: (1, 1), 9: (1, 0)}
    for i, w in enumerate(m.walls(ring)):
        if i == 1:
            continue
        if i == 5:
            # Blank party wall over the old lots, one window column at the street.
            stack(m, w, i, 0, w.length-4.2, 2.3, z, h, floors)
            for j in range(floors):
                for k in range(5 if m.detail else 0):
                    if (j+k) % 2:
                        w.panel(3.3+k*5.2, z+j*h+1, 2, .95, grey, .05)
            continue
        dress(m, w, i, z, h, floors, 3.75, 2, ends=ends.get(i, (0, 0)),
              skip=(20, 28.8) if i == 9 else None, balcony=i in (6, 8, 9), eaves=i not in (0, 2, 3, 4),
              glazed=12 if i == 9 else None)
        if i == 9:
            curved_bay(m, w, 24.4, 4, 1.35, z+3*h, z+8*h, jade, pane, 5, 7)
            corner(m, w, 9, 24.4, 5, z, h, 3)
    roof(m, FLATS, gravel)
    # The rounded corner at the arena passage.
    x, y = ROUND
    n = 24
    drum = circle(x, y, 7.9, n)
    m.prism(drum, -2.5, EAVE, cream, cap=False)
    m.prism(circle(x, y, 8.45, n), EAVE, ROOF+.3, teal, cap=teal)
    m.cap(circle(x, y, 7.3, n), ROOF+.36, gravel)
    for j, w in enumerate(m.walls(drum)):
        if not 9 <= j <= 20:
            continue
        w.panel(w.length/2, .4, w.length*.86, 4, warm("80735c") if j % 4 == 1 else pane, .05)
        if j % 3 != 2:
            for f in range(5):
                b = 5.4+f*6.05
                w.panel(w.length/2, b, w.length, 5.45, night, .06)
                if lived_in(17, f, j):
                    w.panel(w.length/2, b+.4, w.length*.7, 1.9, room[f % 3], .1)
                if m.detail:
                    w.panel(w.length/2, b+2.65, w.length, .13, grey, .1)


def office(m):
    z, floors = DECK, 6
    h = (EAVE-z)/floors
    ring = inset(OFFICE, 1)
    m.prism(ring, z, EAVE, tan, cap=False)
    ends = {1: (0, 0), 2: (1, 1), 3: (1, 1), 4: (0, 0), 5: (0, 1), 6: (1, 1), 7: (1, 0)}
    for i, w in enumerate(m.walls(ring)):
        if w.length < 8:
            continue
        dress(m, w, i+20, z, h, floors, 4.5, 2.9, ends=ends.get(i, (0, 0)), pair=False,
              skip=(7.5, 21.5) if i == 6 else None, tall=.6)
        w.panel(w.length/2, z+5*h-.1, w.length, .3, pale, .08)
        if i == 6:
            curved_bay(m, w, 14.9, 7.2, 1.9, 5.2, EAVE-.8, jade, pane, 7, 30)
    roof(m, OFFICE, white)
    # Low walls around the plant, set in from the surveyed eave.
    west, south, east, north = COURT
    cx, cy = (west+east)/2, (south+north)/2
    for x, y, a, b in ((cx, north, east-west, .4), (cx, south, east-west, .4),
                       (west, cy, .4, north-south), (east, cy, .4, north-south)):
        m.box(x, y, ROOF, a, b, 1.5, white, bottom=False)


def rooftop(m):
    """Equipment types follow the reference. Positions are set out from the
    surveyed outline by halves, thirds and margins, with typical plant sizes."""
    def unit(x, y, w, d, h, paint=plant, cap=None):
        m.box(x, y, ROOF, w, d, h, paint, top=cap, bottom=False)

    def array(x, y, z, w, d, nx, ny):
        m.box(x, y, z, w, d, .25, solar, bottom=False)
        if m.detail:
            for j in range(1, nx):
                m.box(x+w*(j/nx-.5), y, z+.25, .13, d, .04, "c9ced0", bottom=False)
            for j in range(1, ny):
                m.box(x, y+d*(j/ny-.5), z+.25, w, .13, .04, "c9ced0", bottom=False)

    def fans(x, y, z, w, d, nx, ny):
        r = min(w/nx, d/ny)*.36
        for a in range(nx):
            for b in range(ny):
                m.column(x+w*((a+.5)/nx-.5), y+d*((b+.5)/ny-.5), z, r, .3, "4d585c", 10)

    # Flats. A pair of long units sits on the 7th Street wing's centerline.
    wing, garden, third = (-54.2-33.5)/2, (-22.4+19.1)/2, (19.1+22.4)/3
    link, passage, arm = (19.1+38.9)/2, (-43.6-22.4)/2, (-26.4-13.4)/2
    for y in (garden+third, garden-third):
        unit(wing, y, 6, 14, 1.2, "8b8a86")
        unit(wing, y, 3, 12, 2.5, "c9c8c1")
        if m.detail:
            fans(wing, y-3.5, ROOF+2.5, 2.4, 4, 1, 2)
    unit(-33.5, link, 6, 6, 2.8, "a5a5a0")
    unit(-24.5, passage, 8, 8, 3.4, "a5a5a0")
    unit(arm, 40, 3.5, 3.5, 1.6)
    if m.detail:
        for x, y, w, d in ((wing, garden, 4, 4), (arm, link, 6, 3.5), (-36.5, passage, 12, .9),
                           (wing, link, .9, 10), (-38.6, link+4.6, 10.5, .9)):
            unit(x, y, w, d, 1, "c1c1bb")
    # Offices. The core is centered in the plant court.
    west, south, east, north = COURT
    cx, cy = (west+east)/2, (south+north)/2
    unit(cx, cy, 21, 18, 3.6, white)
    unit(cx, cy, 10, 7, PEAK-ROOF, "dedcd5", white)
    for side in (-1, 1):
        array(cx, cy+side*6.2, ROOF+3.6, 18, 4.5, 9, 1)
    unit(cx-1, north-5.8, 14, 9, 2.8, "5b676b", "78868a")
    unit(east-9.6, north-6.4, 18, 12, 3.4, white)
    array(east-9.6, north-6.4, ROOF+3.4, 14, 9, 8, 5)
    west_strip, east_strip = (west+cx-10.5)/2, (east+cx+10.5)/2
    for x, y, w, d, h, paint in ((west_strip-3, cy, 3, 10, 2, plant),
                                 (west_strip+3, cy+3, 5, 6, 1.8, "c6c8c5"),
                                 (west_strip, north-6, 3, 8, 1.8, "c5b792"),
                                 (west_strip, south+6, 3, 8, 2, plant),
                                 (east_strip, cy+4, 11, 3, 2, plant),
                                 (east_strip, cy-2, 11, 3, 2.2, "d4d4ce"),
                                 (cx, south+4, 9, 2.6, 1.9, plant)):
        unit(x, y, w, d, h, paint)
    # Panels on the wide south margin and around the H Street arm.
    margin, top, mid = (south-42.9)/2, ROOF+.4, (10.9+42)/2
    array(west+18, margin, top, 36, 7, 14, 4)
    array((28.9+50.5)/2, -38.5, top, 14, 9, 7, 5)
    array(10.9+6, 44, top, 4, 12, 2, 7)
    array(mid-3, 54-5.5, top, 8, 3, 4, 2)
    array(42-6, 46, top, 4, 4, 2, 2)
    unit(mid, 26, 19, 16, 2.6, white, "c9cbc8")
    unit(mid, 26, 11, 11, 3.7, "4c585f", "67757b")
    unit(mid, 39.5, 10, 9, 4.5, white)
    if m.detail:
        fans(cx-1, north-5.8, ROOF+2.8, 13.4, 8.4, 4, 2)
        fans(mid, 26, ROOF+3.7, 10.6, 10.6, 2, 3)
        fans(west_strip-3, cy-2.6, ROOF+2, 2.4, 4.2, 1, 2)
        fans(east_strip+3, cy+4, ROOF+2, 4, 2.4, 2, 1)


def build(m):
    m.prism(PODIUM, -2.5, DECK, cream, cap=gravel)
    # Garden above the shops, enclosed by the flats and offices.
    m.box(-24.45, -1.65, DECK, 18.1, 41.5, .2, turf("71875a"), bottom=False)
    m.box(-30.6, -1.65, DECK+.2, 3.6, 41.3, .06, pavers("b89a82"), bottom=False)
    for x, y, h in ((-27, 9.4, 6.6), (-20.4, 12.8, 6), (-26.4, 1.4, 5.8), (-20.6, -.4, 7),
                    (-20.8, -8, 6.6), (-26.4, -14, 5.6), (-20.3, -16.8, 5.8)):
        m.tree(x, y, DECK+.2, h, "maple")
    # Red paved terrace behind the pavilion.
    m.cap([(-52.6, 40), (-26.4, 40), (-26.4, 53.6), (-42.6, 53.6)], DECK+.08, pavers("a8695d"))
    walls = m.walls(PODIUM)
    west_shops(m)
    # H Street shops below the flats.
    w = walls[13]
    shop(m, w, 6.6, 12.4, 10.4, metal("55585a"), "77756f", "", 8)
    shop(m, w, 20, 13, 9.6, metal("474d50"), "6b6d6b", "", 3)
    # Office entrance, stone framed, beneath the bowed glass.
    w = walls[9]
    for j in range(7):
        s = 2.4+j*4.38
        w.panel(s, .3, 3.2, 4.2, warm("8d7c60") if j in (3, 5) else pane, .06)
        if j not in (2, 3, 4):
            w.panel(s, 5.9, 3.2, 3.5, room[1] if j == 1 else pane, .06)
    for z in (4.9, 10.2):
        w.box(w.length/2, z, w.length, .45, .55, pale, .1)
    # The arena passage and service lane.
    for i, bay in ((1, 4.4), (3, 5.4), (5, 5.1), (6, 6.4)):
        w = walls[i]
        n = round(w.length/bay)
        for j in range(n):
            s = w.length*(j+.5)/n
            w.panel(s, .3, bay*.74, 4.1, warm("887a62") if (3*j+i) % 5 == 0 else pane, .06)
            if i != 6:
                w.panel(s, 5.8, bay*.74, 3.4, room[j % 3] if (j+i) % 6 == 0 else pane, .06)
        w.box(w.length/2, 4.9, w.length, .5, .45, teal if i < 5 else pale, .1)
    flats(m)
    office(m)
    rooftop(m)
    rotunda(m)
