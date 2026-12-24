"""A two-storey corner block between Fulton, Pearl and Willoughby Streets.

Pale stucco piers and wide office windows sit on dark shopfronts. A deep
bracketed cornice with small rounded crests follows all four sides.
"""
from math import cos, hypot, pi, sin

from art import edges, glass, metal, pavement, warm, window

PLACE = dict(name="409 Fulton Street", at=[-73.9884852, 40.6921216], angle=0,
             group="building", order=160, detail=72,
             view=[0, -3, 5, 19.6, 62, -46], anchor=[0, -2, 14],
             replace=[[0, 0, 6, 6]])

# Fulton, Pearl, Willoughby and the plaza front, in that order.
SITE = [(-16.7, -.4), (15.0, -16.8), (15.9, 8.3), (-16.5, 9.45)]
BAYS = (6, 4, 6, 2)
ROOF, COPING = 10.1, 10.75

STUCCO, TRIM, CREAM = "ddd7ca", "ece6d6", "e6dcbc"
BLACK, SOOT, SLATE = "2b2d30", "3b3e41", "74777a"
FRAME = metal("26292c")
PANE, SHOP = glass("34434d"), glass("2c3a43")
OFFICE, STORE = window("e8c995"), warm("e6bd87")
# Occupied window bays, by side. Both scales use the same lists.
LATE = {(0, 1), (0, 4), (1, 2), (2, 0), (2, 3), (3, 1)}
OPEN = {(0, 0), (0, 2), (0, 4), (1, 1), (1, 2), (2, 1), (2, 4), (3, 0), (3, 1)}


def offset(ring, d):
    """Move each side of a convex plan out by d, with mitred corners."""
    lines = []
    for (x, y), (u, v) in edges(ring):
        n = hypot(u-x, v-y)
        nx, ny = (v-y)/n, (x-u)/n
        lines.append((nx, ny, nx*x+ny*y+d))
    out = []
    for (a, b, c), (p, q, r) in zip(lines[-1:]+lines[:-1], lines):
        k = a*q-b*p
        out.append(((c*q-b*r)/k, (a*r-c*p)/k))
    return out


def corner_piers(m, ring, z, top, width, depth, tint, skip=()):
    """Solid mitred corners, so an acute angle stays clean."""
    inner = offset(ring, -depth)
    for i, p in enumerate(ring):
        if i in skip:
            continue
        before, after = m.wall(ring[i-1], p), m.wall(p, ring[(i+1) % 4])
        a, b = before.xy(before.length-width), after.xy(width)
        a2, b2 = before.xy(before.length-width, -depth), after.xy(width, -depth)
        m.prism([a, p, b, b2, inner[i], a2], z, top, tint, cap=False)


def openings(w, n, end, pier):
    """Centres and clear width of n equal openings between the piers."""
    step = (w.length-2*end+pier)/n
    return [end-pier/2+step*(k+.5) for k in range(n)], step-pier


def upper_floor(m):
    m.prism(SITE, 5.25, 6.35, STUCCO, TRIM)
    m.sides(offset(SITE, -.32), 6.35, offset(SITE, -.32), 9.0, PANE)
    m.prism(SITE, 9.0, 10.15, STUCCO, cap=False, bottom=m.detail)
    corner_piers(m, SITE, 6.35, 9.0, 1.15, .32, STUCCO)
    for i, w in enumerate(m.walls(SITE)):
        spots, width = openings(w, BAYS[i], 1.15, .95)
        for k, s in enumerate(spots):
            if k:
                w.box(s-width/2-.475, 6.35, .95, .32, 2.65, STUCCO, -.16, top=False)
            lites = 4 if width > 4 else 3
            if (i, k) in LATE:
                # A few rooms stay on. The rest of the bay is dark.
                for j in ((0, 1) if (i+k) % 2 else (lites-1,)):
                    w.panel(s-width/2+width*(j+.5)/lites, 6.45,
                            width/lites-.12, 2.45, OFFICE, -.29)
            if m.detail:
                for j in range(1, lites):
                    w.panel(s-width/2+width*j/lites, 6.35, .09, 2.65, FRAME, -.25)
                w.panel(s, 7.2, width, .09, FRAME, -.24)
                w.panel(s, 6.35, width, .1, FRAME, -.23)
                w.panel(s, 8.9, width, .1, FRAME, -.23)
        if m.detail:
            w.panel(w.length/2, 9.42, w.length, .09, TRIM, .05)
    # The moulded belt above the shops.
    m.prism(offset(SITE, .16), 5.2, 5.5, TRIM, roof=offset(SITE, .3), bottom=True)
    m.prism(offset(SITE, .3), 5.5, 5.72, TRIM)


def cornice(m):
    lip, inner = offset(SITE, .72), offset(SITE, -.3)
    m.prism(offset(SITE, .12), 9.8, 10.15, CREAM, cap=False)
    under = offset(SITE, .58)
    for (a, b), (c, d) in zip(edges(offset(SITE, .12)), edges(under)):
        m.quad((*a, 10.15), (*b, 10.15), (*d, 10.15), (*c, 10.15), CREAM)
    m.prism(under, 10.15, 10.42, CREAM, roof=lip, cap=False)
    m.sides(lip, 10.42, lip, 10.55, CREAM)
    rise = offset(SITE, .25)
    m.sides(lip, 10.55, rise, COPING, CREAM)
    for (a, b), (c, d) in zip(edges(rise), edges(inner)):
        m.quad((*a, COPING), (*b, COPING), (*d, COPING), (*c, COPING), CREAM)
        m.quad((*d, ROOF), (*c, ROOF), (*c, COPING), (*d, COPING), "a8a69f")
    m.cap(inner, ROOF, "c4c6c4")
    for i, w in enumerate(m.walls(SITE)):
        if m.detail:
            n = round(w.length/.82)
            for k in range(n):
                w.box(w.length*(k+.5)/n, 9.87, .3, .4, .28, CREAM, .32, top=False)
        # Low rounded crests at the pier lines.
        n = BAYS[i]
        for k in range(n):
            crest(m, w, .45+(w.length-.9)*k/n, .62 if k else .8)


def crest(m, w, s, r):
    k = 6 if m.detail else 4
    arc = [(s-r*cos(pi*j/k), COPING-.02+r*.44*sin(pi*j/k)) for j in range(k+1)]
    for (a, z), (b, t) in zip(arc, arc[1:]):
        m.quad(w.pt(a, z, .2), w.pt(a, t if a == b else z, -.12),
               w.pt(b, t, -.12), w.pt(b, t, .2), CREAM)
        m.tri(w.pt(s, COPING-.02, .2), w.pt(b, t, .2), w.pt(a, z, .2), CREAM)
        m.tri(w.pt(s, COPING-.02, -.12), w.pt(a, z, -.12), w.pt(b, t, -.12), CREAM)


def shops(m):
    walls = m.walls(SITE)
    a = walls[0].xy(walls[0].length-3.5)
    b = walls[1].xy(3.1)
    plan = [SITE[0], a, b, SITE[2], SITE[3]]
    glazed = offset(SITE, -.3)
    # The entrance cuts across the Fulton and Pearl corner.
    ga, gb = walls[0].xy(walls[0].length-3.5, -.3), walls[1].xy(3.1, -.3)
    m.prism([glazed[0], ga, gb, glazed[2], glazed[3]], -1.2, 5.2, SHOP, cap=False)
    m.prism(SITE, 4.3, 5.25, BLACK, cap=False, bottom=True)
    corner_piers(m, SITE, -1.2, 4.3, .8, .3, SLATE, skip=(1,))
    x, y = walls[1].xy(.45, -.5)
    m.box(x, y, -1.2, .36, .36, 5.5, BLACK, walls[1].angle, top=False)

    door = m.wall(ga, gb)
    door.panel(door.length/2, .1, 2.0, 2.6, STORE, .06)
    door.panel(door.length/2, 2.75, door.length, .34, BLACK, .09)
    if m.detail:
        for s in (-1.05, 0, 1.05):
            door.panel(door.length/2+s, 0, .1, 2.75, FRAME, .1)

    for i, w in enumerate(walls):
        end = .8
        spots, width = openings(w, BAYS[i], end, .8)
        for k, s in enumerate(spots):
            left, right = s-width/2, s+width/2
            if i == 0:
                right = min(right, w.length-3.5)
            if i == 1:
                left = max(left, 3.1)
            c, span = (left+right)/2, right-left
            dark = (i == 0 and k > 3) or (i == 1 and k < 3)
            pier = BLACK if dark else SLATE
            if k or i == 1:
                w.box(left-.4 if k else left+.2, -1.2, .8 if k else .4, .3, 5.5,
                      pier, -.15, top=False)
            if i == 0 and k == BAYS[0]-1:
                w.box(right-.2, -1.2, .4, .3, 5.5, pier, -.15, top=False)
            if span < .7:
                continue
            w.box(c, -1.2, span, .24, 1.85, SLATE if dark else SOOT, -.14)
            if (i, k) in OPEN:
                w.panel(c-span*.24, .75, span*.44, 1.85, STORE, -.27)
            if dark:
                # A shallow metal canopy under the mezzanine windows.
                w.box(c, 2.75, span, 1.05, .22, metal("6d7276"), .3)
            else:
                w.box(c, 3.35, span, .24, .95, SOOT, -.12, top=False)
            if m.detail:
                n = max(2, round(span/1.15))
                for j in range(1, n):
                    w.panel(left+span*j/n, .65, .08, 3.65 if dark else 2.7, FRAME, -.22)
                if not dark:
                    w.panel(c, 2.55, span, .08, FRAME, -.21)
        if m.detail:
            # Fine ribs on the dark sign band. The band carries no lettering.
            for z in (4.5, 4.75, 5.0):
                w.panel(w.length/2, z, w.length, .05, SOOT, .035)
    # One fabric awning in the middle of the Fulton front.
    w = walls[0]
    spots, width = openings(w, 6, .8, .8)
    s, z = spots[3], 3.3
    l, r = s-width/2, s+width/2
    m.quad(w.pt(l, z, 1.15), w.pt(r, z, 1.15), w.pt(r, 4.4, .05), w.pt(l, 4.4, .05), "444963")
    m.quad(w.pt(l, z-.28, 1.15), w.pt(r, z-.28, 1.15), w.pt(r, z, 1.15), w.pt(l, z, 1.15), "3b4058")
    m.tri(w.pt(l, z, .02), w.pt(l, z, 1.15), w.pt(l, 4.4, .05), "3b4058")
    m.tri(w.pt(r, z, 1.15), w.pt(r, z, .02), w.pt(r, 4.4, .05), "3b4058")


def unit(m, x, y, w, d, h, fans=1, tint="a7aba8", lift=.35):
    """A packaged cooler on a low steel frame, with dark fan openings."""
    if m.detail:
        for u in (-.38, .38):
            m.box(x+w*u, y, ROOF, .12, d, lift, "5d6163", top=False, bottom=False)
    m.box(x, y, ROOF+(lift if m.detail else 0), w, d, h+(0 if m.detail else lift), tint)
    if m.detail:
        r = min(w/fans, d)*.34
        for j in range(fans):
            m.column(x+w*((j+.5)/fans-.5), y, ROOF+lift+h, r, .1, "454c50", 10)


def roof(m):
    # The stair head is the highest solid part.
    m.box(8.2, 3.4, ROOF, 2.6, 3.5, 2.4, "d8d5cd", top="c9c6be", bottom=False)
    m.box(8.4, 2.8, ROOF+2.4, .9, 1.2, .1, "8a6659")
    unit(m, 1.9, 4.2, 2.6, 2.6, 1.6, 2)
    unit(m, 2.0, .9, 2.6, 1.9, 1.4, 1)
    unit(m, -1.3, -.8, 2.2, 1.5, 1.2, 2)
    unit(m, -4.9, 7.2, 2.2, 1.4, 1.1, 2)
    unit(m, 12.0, .2, 1.2, 1.9, 1.3, 1)
    for x in (1.45, 2.55):
        m.box(x, -1.2, ROOF+.4, .5, 2.4, .5, "b6b9b6")
    m.box(9.9, .3, ROOF+.4, 3.0, .75, .7, "aeb2b0")
    m.box(-6.1, 5.4, ROOF+.35, 3.4, .55, .45, "c6c7c2")
    for x, y, n in ((-.7, 3.5, 4), (12.6, 3.4, 3)):
        for k in range(n):
            m.box(x, y+1.15*k, ROOF, .85, .8, .95, "b9bbb6")
            if m.detail:
                m.column(x, y+1.15*k, ROOF+.95, .28, .06, "4b5256", 8)
    if m.detail:
        dark = metal("4f5559")
        for x, y, w, d in ((.4, -2.9, 5.6, .14), (-2.4, 0, .14, 5.8), (3.4, 0, .14, 5.8),
                           (11.9, -3.2, 4.8, .14), (12.4, 2.1, 4.0, .14)):
            m.box(x, y, ROOF+.22, w, d, .14, dark)
        for x, y in ((-5.4, 3.6), (4.2, 5.8), (6.1, 1.0)):
            m.column(x, y, ROOF, .22, .7, "9da19f", 8)
    # An antenna on the Fulton parapet.
    m.beam((5.1, -10.6, ROOF), (5.1, -10.6, 12.45), .045, metal("888e91"), 4)
    if m.detail:
        m.beam((4.8, -10.6, 12.0), (5.4, -10.6, 12.0), .03, metal("888e91"), 4)


def flags(m):
    """Two plain cloths on angled poles above the Fulton shopfronts."""
    w = m.wall(SITE[0], SITE[1])
    for s, tint, fold in ((17.0, "2f4a80", "263d6c"), (19.6, "d9b13f", "bf9834")):
        m.beam(w.pt(s, 7.0, 0), w.pt(s, 8.9, 2.5), .05, metal("c0c2bd"), 5)
        tip, mid, root = (8.75, 2.35), (8.18, 1.6), (7.62, .85)
        for (z, o), (t, q), color in ((tip, mid, tint), (mid, root, fold)):
            p = [w.pt(s, z, o), w.pt(s, t, q), w.pt(s+.12, t-1.5, q), w.pt(s+.12, z-1.7, o-.12)]
            m.quad(*p, color)
            m.quad(*p[::-1], color)


def paving(m):
    """Close the gap in the survey paving where the former cafe stood."""
    with m.drape():
        m.cap([(-21.6, 1.9), (-16.6, -.6), (-16.4, 9.3), (-21.6, 9.3)], .15, pavement("e2dcd3"))


def build(m):
    paving(m)
    shops(m)
    upper_floor(m)
    cornice(m)
    roof(m)
    flags(m)
