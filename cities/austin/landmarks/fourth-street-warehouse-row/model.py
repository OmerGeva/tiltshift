"""West Fourth Street Warehouse Row, 201-219 West Fourth Street, Austin, Texas."""
from math import cos, pi, sin
from art import brick, clear_glass, curtain, glass, lit, metal, rectangle, standing_seam, turf, warm, window
from architecture import mechanical

PLACE = {'name': 'West Fourth Street Warehouse Row',
 'at': [-97.7454623, 30.2664576],
 'angle': -17.7,
 'group': 'building',
 'view': [-1, 6, 3, 19.3, 50, 186],
 'detail': 67,
 'replace': [[0, 0, 3, 3]],
 'anchor': [0, 4, 15]}

FRONT, BACK, EAST, WEST = 18.9, -20.3, 41.7, -42.8
FOOT = -2.6                # Foundations continue below the sloping sidewalks.
STREET = .82               # Fourth Street sidewalk above the local origin.
DARK = glass("26323b")
INK = metal("25282c")
WHITE = "dcdad2"


def block(m, a, b, c, d, z, top, paint, roof=WHITE):
    """Axis-aligned volume between west, east, south and north limits."""
    m.box((a+b)/2, (c+d)/2, z, b-a, d-c, top-z, paint, top=roof, bottom=False)


def ridged(m, a, b, c, d, eave, ridge, wall, roof, *, along="y", at=None):
    """Low gable. The ridge follows one local axis, at an optional offset."""
    if along == "y":
        r = (a+b)/2 if at is None else at
        for y, s in ((c, 1), (d, -1)):
            p = [(a, y, eave), (b, y, eave), (r, y, ridge)]
            m.tri(*(p if s > 0 else p[::-1]), wall)
        m.quad((a, c, eave), (r, c, ridge), (r, d, ridge), (a, d, eave), roof)
        m.quad((r, c, ridge), (b, c, eave), (b, d, eave), (r, d, ridge), roof)
    else:
        r = (c+d)/2 if at is None else at
        for x, s in ((a, -1), (b, 1)):
            p = [(x, c, eave), (x, d, eave), (x, r, ridge)]
            m.tri(*(p if s > 0 else p[::-1]), wall)
        m.quad((a, c, eave), (b, c, eave), (b, r, ridge), (a, r, ridge), roof)
        m.quad((a, r, ridge), (b, r, ridge), (b, d, eave), (a, d, eave), roof)
    m.sides(rectangle((a+b)/2, (c+d)/2, b-a, d-c), FOOT, rectangle((a+b)/2, (c+d)/2, b-a, d-c), eave, wall)


def parapet(m, w, profile, paint, cap, thick=.36, low=4.2):
    """Extruded roofline. Profile holds wall distance and height, in order."""
    for (s, z), (t, y) in zip(profile, profile[1:]):
        if t-s < .001:
            continue
        for out, flip in ((.02, 0), (-thick, 1)):
            q = [w.pt(s, low, out), w.pt(t, low, out), w.pt(t, y, out), w.pt(s, z, out)]
            m.quad(*(q[::-1] if flip else q), paint)
        m.quad(w.pt(s, z, .02), w.pt(t, y, .02), w.pt(t, y, -thick), w.pt(s, z, -thick), cap)
    for i, (s, z) in enumerate(profile):
        prev = profile[i-1][1] if i and profile[i-1][0] == s else low if i == 0 else None
        nxt = low if i == len(profile)-1 else None
        for other, hi in ((prev, z), (nxt, z)):
            if other is None or other == hi:
                continue
            a, b = sorted((other, hi))
            left = (other < hi) == (other is prev)
            q = [w.pt(s, a, -thick), w.pt(s, a, .02), w.pt(s, b, .02), w.pt(s, b, -thick)]
            m.quad(*(q if left else q[::-1]), paint)


def opening(m, w, s, z, width, h, pane, frame, cols=1, rows=1, out=.05):
    """Framed glazing. Mullions are only drawn close up."""
    w.panel(s, z, width, h, pane, out)
    if not m.detail:
        return
    for i in range(cols+1):
        w.panel(s-width/2+i*width/cols, z, .1, h, frame, out+.045)
    for j in range(rows+1):
        w.panel(s, z+j*h/rows-.045, width+.1, .09, frame, out+.055)


def rail(m, path, z, paint, h=1.05, gap=1.5):
    """Open roof-terrace guard."""
    if not m.detail:
        for a, b in zip(path, path[1:]):
            m.wall(a, b).panel(m.wall(a, b).length/2, z+h-.11, m.wall(a, b).length, .11, paint, 0)
        return
    m.rail([(*p, z+h) for p in path], .045, paint, 4)
    m.rail([(*p, z+h*.5) for p in path], .024, paint, 3)
    for a, b in zip(path, path[1:]):
        w = m.wall(a, b)
        n = max(1, round(w.length/gap))
        for i in range(n+1):
            m.beam(w.pt(w.length*i/n, z), w.pt(w.length*i/n, z+h), .035, paint, 3)


def riley(m, north, west, south):
    """Black brick corner block with a terrace and an upper-floor addition."""
    black, seam, steel = brick("34353a"), "46474c", metal("2b2d31")
    e = -29.05
    block(m, WEST, e, 6.4, FRONT, FOOT, 9.0, black, "77736b")
    block(m, WEST, e, -7.6, 6.4, FOOT, 12.55, black)
    block(m, WEST, e, BACK, -7.6, FOOT, 7.85, black, "a9a7a0")
    block(m, WEST, -34.5, BACK, -11.1, 7.85, 11.6, black)
    # Penthouse, east service strip and the glazed canopy on the front terrace.
    block(m, -40.6, -36.9, -3, 1.1, 12.55, 14.15, "3b3d42", "b8b5ad")
    block(m, -31.9, e, 6.4, 17.3, 9.0, 12.25, steel)
    m.box(-37.2, 11.9, 12.03, 10.7, 11, .22, metal("30353b"), top="414852")
    for x in (-42.3, -37.3):
        for y in (17.1, 12):
            m.column(x, y, 9.0, .13, 3.05, steel, 6)
    if m.detail:
        for i in range(7):
            m.box(-37.2, 6.9+i*1.72, 12.25, 10.6, .09, .07, "59616a", bottom=False)
        for i in range(4):
            m.beam((-42.3+i*3.3, 17.1, 11.1), (-40.65+i*3.3, 17.1, 12), .05, steel, 4)
    # Terrace guard, clear glass on a metal curb.
    for w, a, b in ((north, 70.7, 84.3), (west, .2, 12.4)):
        w.panel((a+b)/2, 9.0, b-a, .98, clear_glass("9fc3c2"), -.1)
        w.box((a+b)/2, 9.95, b-a, .08, .07, steel, -.1)
    # Fourth Street face, with recessed openings under a stepped brick belt.
    for s, wide, pane in ((74, 4.6, DARK), (80.8, 4.4, warm("74583f"))):
        opening(m, north, s, STREET, wide, 2.75, pane, steel, 4, 1)
    for s in (74.1, 80.6):
        opening(m, north, s, 5.35, 4.7, 2.75, glass("2f3d47"), steel, 2, 4)
    for z, d in ((4.12, .16), (4.42, .1), (8.72, .14)):
        north.box(77.5, z, 13.6, d, .13, seam, d/2)
    # Lavaca Street face steps down toward the alley.
    lit_upper = {2, 7}
    for i in range(9):
        s = 2.3+i*4.25
        opening(m, west, s, 5.0, 2.95, 2.35, curtain("55606a") if i in lit_upper else DARK, steel, 2, 3)
        if i not in (4, 8):
            opening(m, west, s, .55-.045*i*1.1, 1.15 if i > 1 else 2.8, 2.6,
                    warm("7a5a3d") if i == 5 else DARK, steel, 1 if i > 1 else 2, 2)
    west.box(19.3, -.55, 3.2, .1, 3.0, INK, .02)
    west.box(19.55, 4.15, 38.9, .14, .14, seam, .07)
    west.box(19.3, 2.72, 4.2, 1.15, .2, steel, .55)
    for i in range(4):
        opening(m, west, 14.2+i*3.3, 9.45, 2.4, 1.7, warm("6e5a49") if i == 2 else DARK, steel, 2, 1)
    # A shallow eave wraps the upper south and west rooms.
    m.box(-38.65, -15.7, 11.4, 9.1, 9.9, .17, steel, bottom=True)
    for s in (2.3, 4.1):
        opening(m, south, s, 8.6, .95, 1.75, DARK, steel)
    south.box(3.5, 4.85, 5.2, .16, 2.75, "b9b8b2", .12)
    for s in (9.6, 12.1):
        opening(m, south, s, 4.9, 1.5, 1.9, DARK, steel, 2, 2)
    south.panel(9.8, -.7, 3.2, 2.7, INK)
    for x, y in ((-34, -4.6), (-31.7, 2.8)):
        mechanical(m, x, y, 12.55, 2.4, 1.8, .85, "a1a39f", vents=1)
    mechanical(m, -31.8, -13.4, 7.85, 2.6, 3.2, .95, "92948f", vents=2)


def black_bar(m, north):
    """217 West Fourth: a low gable behind a flat black parapet and awning."""
    a, b = -29.05, -15.05
    wall, trim = brick("3b3a40"), "2b2b30"
    roof = "dedcd4"
    ridged(m, a, b, 1.6, FRONT-.4, 5.5, 6.32, wall, roof)
    m.sides(rectangle(-22.05, -5.35, 14, 13.9), FOOT, rectangle(-22.05, -5.35, 14, 13.9), 4.15, wall)
    m.quad((a, -12.3, 4.15), (b, -12.3, 4.7), (b, 1.6, 5.4), (a, 1.6, 5.2), roof)
    m.quad((b, -12.3, 4.15), (b, 1.6, 4.15), (b, 1.6, 5.4), (b, -12.3, 4.7), wall)
    m.tri((a, -12.3, 4.15), (b, -12.3, 4.15), (b, -12.3, 4.7), wall)
    m.quad((a, 1.6, 4.15), (a, -12.3, 4.15), (a, 1.6, 5.2), (a, 1.6, 5.2), wall)
    block(m, a, b, FRONT-.4, FRONT, FOOT, 4.2, wall, wall)
    s0, s1 = EAST-b, EAST-a
    parapet(m, north, [(s0, 6.3), (s1, 6.3)], wall, trim)
    # Narrow rainbow coping, kept as a colored roof edge.
    colors = ("c9504d", "dc8f43", "d9c255", "54976a", "4d79ad")
    for i, color in enumerate(colors if m.detail else colors[1::2]):
        h = .3/(5 if m.detail else 2)
        north.panel((s0+s1)/2, 6.02+i*h, s1-s0-.2, h, color, .06)
    opening(m, north, s0+7.2, STREET+.65, 4.3, 2.3, glass("303b42"), INK, 4, 2)
    opening(m, north, s0+1.9, STREET, 2.4, 2.9, warm("7f4f60"), INK, 2, 1)
    opening(m, north, s0+12, STREET+.7, 1.6, 2.1, DARK, INK, 2, 2)
    p = [north.pt(s, z, o) for s, z, o in ((s0+4.7, 4.65, .04), (s0+4.7, 3.65, 1.75),
                                          (s0+9.7, 3.65, 1.75), (s0+9.7, 4.65, .04))]
    m.quad(*p, "e4e2da")
    m.quad(*[(x, y, z-.07) for x, y, z in p[::-1]], "c7c4bc")
    north.box(s0+3.75, 4.0, .28, 1.35, 1.55, INK, .72)
    m.light(*north.pt(s0+1.9, 3.5, 1), 4.2, "ff91bd", True)
    # Fenced rear patio and its tan lean-to.
    block(m, -28.9, -19, BACK, -12.3, FOOT, .62, "75665a", "8a6d55")
    block(m, -19, b, BACK, -12.3, FOOT, 2.65, "8d7b67", "bf9f77")
    for wa, wb in (((-28.9, BACK), (-19, BACK)),):
        w = m.wall(wa, wb)
        w.box(w.length/2, .3, w.length, .12, 1.9, "5e5148")
    if m.detail:
        for x in (-26.3, -23.6, -21):
            m.box(x, -16.6, .62, 1.2, 1.2, .75, "a07b58")
    mechanical(m, -18.4, 9.2, 5.95, 2.4, 2, 1.1, "aaaca8", vents=1)
    mechanical(m, -25.4, 11.8, 5.95, 1.8, 1.7, .85, "a2a49f", vents=1)


def bus_garage(m, north):
    """213 West Fourth: five bays and a stepped parapet in gray brick."""
    a, b = -15.05, -1.35
    wall, deep, gold = brick("6d737c"), "555b64", metal("c39433")
    ridged(m, a, b, BACK, FRONT-.4, 5.8, 7.0, wall, "cfcfca")
    block(m, a, b, FRONT-.4, FRONT, FOOT, 4.2, wall, wall)
    s0, s1 = EAST-b, EAST-a
    parapet(m, north, [(s0, 6.45), (s0+3.55, 6.45), (s0+3.55, 7.0), (s0+9.95, 7.0),
                       (s0+9.95, 6.45), (s1, 6.45)], wall, "8a9098")
    north.box((s0+s1)/2, 4.42, s1-s0, .1, .2, deep, .04)
    for s, wide, z in ((s0+1.85, 3, 5.6), (s0+6.75, 5.8, 5.75), (s0+11.75, 3.1, 5.6)):
        if m.detail:
            for q in (z, z+.58):
                north.box(s, q, wide, .08, .08, "7f858d", .05)
            for q in (-1, 1):
                north.box(s+q*wide/2, z, .08, .08, .66, "7f858d", .05)
    bays = ((1.95, 2.8, gold), (4.85, 1.85, gold), (7.65, 2.65, DARK), (10.45, 1.75, DARK), (12.65, .95, "694a43"))
    for i, (s, wide, paint) in enumerate(bays):
        opening(m, north, s0+s, 3.68, wide, .4, glass("55616a"), deep, max(2, round(wide*2)), 1, .05)
        north.panel(s0+s, STREET, wide, 2.55, paint, .05)
        if i == 0:
            opening(m, north, s0+s+.5, STREET+.15, 1.65, 2.2, glass("446268"), gold, 4, 1, .08)
        elif i == 1:
            north.panel(s0+s-.32, STREET+.3, .12, 1.7, INK, .1)
            north.panel(s0+s+.32, STREET+.3, .12, 1.7, INK, .1)
        elif i in (2, 3):
            north.box(s0+s, STREET+2.3, wide, .12, .28, gold, .06)
            for q in range(5 if m.detail else 1):
                north.box(s0+s, STREET+.98-q*.2, wide, .05, .05, gold, .1)
    for s in (.25, 3.6, 6.05, 9.25, 11.65, 13.4):
        north.box(s0+s, STREET, .42, .2, 3.35, wall, .08)
        if m.detail:
            north.box(s0+s, 3.95, .16, .13, .44, "d6d4c8", .24)
    # Red-trussed glass gable at the northeast corner of the roof.
    l, r, y0, y1, low, top = -6.3, b-.15, 10.7, 17.6, 6.55, 8.6
    c = (l+r)/2
    pane, frame = glass("6d8590"), metal("a45145")
    for x, s in ((l, -1), (r, 1)):
        q = [(x, y0, 5.8), (x, y1, 5.8), (x, y1, 7.45), (x, y0, 7.45)]
        m.quad(*(q if s > 0 else q[::-1]), pane)
    m.quad((l, y0, 7.45), (c, y0, top), (c, y1, top), (l, y1, 7.45), glass("93a5ab"))
    m.quad((c, y0, top), (r, y0, 7.45), (r, y1, 7.45), (c, y1, top), glass("93a5ab"))
    for y, front in ((y0, False), (y1, True)):
        q = [(l, y, 5.8), (r, y, 5.8), (r, y, 7.45), (l, y, 7.45)]
        g = [(l, y, 7.45), (r, y, 7.45), (c, y, top)]
        m.quad(*(q[::-1] if front else q), pane)
        m.tri(*(g[::-1] if front else g), pane)
    y = y1+.06
    m.rail([(l, y, 7.45), (c, y, top), (r, y, 7.45), (l, y, 7.45)], .07, frame, 4)
    if m.detail:
        for x in (l+1.2, r-1.2):
            m.beam((c, y, 7.45), (x, y, 8.0), .05, frame, 4)
            m.beam((c, y, 7.45), (x, y, low), .05, frame, 4)
    # Two bare poles rise from the central parapet.
    for s in (s0+3.9, s0+9.6):
        m.beam(north.pt(s, 6.0, .2), north.pt(s, 8.15, .75), .05, "bfc2c1", 5)
    for x, y in ((-12.2, 3), (-11.9, -8), (-4.6, -4), (-4.9, -13)):
        mechanical(m, x, y, 6.15, 2.2, 1.9, 1.05, "a6a8a4", vents=1)


def oilcan(m, north):
    """211 and 209 West Fourth: white brick, Mission curve and black tile base."""
    a, b = -1.35, 17.0
    wall, tile = brick("dfddd6"), "26282c"
    m.sides(rectangle(4.95, 6.7, 12.6, 23.6), FOOT, rectangle(4.95, 6.7, 12.6, 23.6), 5.25, "bcbab3")
    m.quad((a, -5.1, 5.25), (11.25, -5.1, 5.25), (11.25, 18.5, 5.65), (a, 18.5, 5.65), WHITE)
    block(m, a, 11.25, -11, -5.1, FOOT, 4.2, "aaa8a2", "e2e0d8")
    m.sides(rectangle(5.4, -15, 11.7, 8), FOOT, rectangle(5.4, -15, 11.7, 8), 4.4, "a5a49e")
    m.quad((-.45, -19, 4.4), (11.25, -19, 4.4), (11.25, -11, 5.15), (-.45, -11, 5.15), "eceae3")
    m.quad((11.25, -11, 4.4), (-.45, -11, 4.4), (-.45, -11, 5.15), (11.25, -11, 5.15), "a5a49e")
    for x, flip in ((-.45, 1), (11.25, 0)):
        p = [(x, -19, 4.4), (x, -11, 4.4), (x, -11, 5.15)]
        m.tri(*(p[::-1] if flip else p), "a5a49e")
    block(m, a, b, FRONT-.4, FRONT, FOOT, 4.2, wall, wall)
    s0, s1 = EAST-b, EAST-a
    k = EAST-11.25            # Party line between the two storefronts.
    parapet(m, north, [(s0, 6.45), (k, 6.45)], wall, "3a3b3e")
    prof = [(k, 6.55), (k+.95, 6.55), (k+.95, 6.05), (k+3.6, 6.05), (k+4.2, 6.32), (k+4.95, 6.36),
            (k+5.35, 6.62), (k+7.25, 6.62), (k+7.65, 6.36), (k+8.4, 6.32), (k+9, 6.05),
            (k+11.65, 6.05), (k+11.65, 6.55), (s1, 6.55)]
    parapet(m, north, prof, wall, "c7c5bd")
    north.panel((s0+s1)/2, STREET-.3, s1-s0-.1, .98, tile, .05)
    north.box((k+s1)/2, 4.32, s1-k, .07, .1, "c4c2ba", .04)
    # Original steel window, closed side bay and the wide former vehicle door.
    opening(m, north, k+2.4, STREET+.7, 1.95, 2.45, glass("3e4a50"), INK, 4, 5, .08)
    north.panel(k+4.95, STREET+.7, 1.0, 2.4, "eeece6", .06)
    north.panel(k+9.65, STREET, 3.8, 3.35, INK, .07)
    opening(m, north, k+9.65, STREET+.08, 1.45, 2.2, warm("8f8671"), INK, 2, 1, .1)
    for q in (-1.35, 1.35):
        opening(m, north, k+9.65+q, STREET+.65, .8, 1.6, glass("59656a"), INK, 2, 2, .1)
    north.box(k+6.3, 4.4, .34, .5, 2.0, metal("263846"), .3)
    for s in (k+4.6, k+7, k+11.9):
        if m.detail:
            north.box(s, 4.0, .3, .45, .16, INK, .28)
        m.light(*north.pt(s, 3.85, .5), 3.1, "ffd49b", m.detail)
    if m.detail:
        for s in (k+.48, s1-.55, k+5.55, k+7.05):
            for dx, dz in ((-.14, 0), (.14, 0), (0, .14), (0, -.14)):
                c = 6.02 if s in (k+.48, s1-.55) else 6.0
                p = [north.pt(s+dx+u, c+dz+v, .06) for u, v in ((-.12, 0), (0, -.12), (.12, 0), (0, .12))]
                m.quad(*p, tile)
    # Separate glazed entry at 209.
    north.panel((s0+k)/2, STREET, 4.3, 3.45, INK, .07)
    for i in range(3):
        s = (s0+k)/2+(i-1)*1.38
        opening(m, north, s, STREET+2.35, 1.15, .85, glass("47555a"), INK, 1, 1, .1)
        opening(m, north, s, STREET+(.05 if i == 1 else .7), 1.0, 2.1 if i == 1 else 1.45,
                window("a49b83") if i == 2 else glass("79817f"), INK, 1, 1, .1)
    for x, y in ((3.2, 9.4), (8.3, 6), (3.8, .4)):
        mechanical(m, x, y, 5.45, 2.3, 1.9, 1.0, "aeb0ac", vents=1)
    # Long side court: its floor and boundary, open to the sky.
    block(m, 11.25, 17.3, BACK, .1, FOOT, .72, "6c5f55", "825d49")
    w = m.wall((11.25, BACK), (17.3, BACK))
    w.box(w.length/2, .3, w.length, .18, 2.0, "594c44", -.1)
    if m.detail:
        for y in (-16.4, -11.8, -7.2, -2.8):
            m.box(14.4, y, .72, 1.5, 1.0, .74, "b08b62")
            m.dome(12.3, y+1.6, .72, .55, .9, "56794b", 7, 3)


def corner(m, north, east):
    """201-207 West Fourth and 316-318 Colorado, with its roof barrel."""
    pink, green, blue = brick("d2a79c"), brick("3e9b7c"), brick("39789b")
    magenta, coping = "c93f83", "34343a"
    a, mid = 17.0, 28.05
    # The low warehouse roof has a ridge parallel to Fourth Street.
    ridged(m, 11.25, mid, .1, FRONT-.4, 5.75, 6.95, "a2978f", "d9d7cf", along="x", at=9.3)
    m.box(22.7, 9.3, 6.98, 10.4, .3, .09, "4b4744")
    for lo, hi, z0, z1 in ((9.3, 18.3, 7.0, 5.86), (.4, 9.3, 5.86, 7.0)):
        m.quad((17.3, lo, z0), (mid-.1, lo, z0), (mid-.1, hi, z1), (17.3, hi, z1), "77706a")
    block(m, mid, EAST-.3, .1, FRONT-.4, FOOT, 7.6, "8d8b85", "9b978d")
    block(m, EAST-.3, EAST, .1, FRONT-.4, FOOT, 7.6, blue, coping)
    block(m, a, EAST, FRONT-.4, FRONT, FOOT, 4.2, blue, blue)
    parapet(m, north, [(0, 7.65), (EAST-mid, 7.65)], green, coping)
    parapet(m, north, [(EAST-mid, 7.2), (EAST-a, 7.0)], pink, coping)
    end = EAST-mid
    north.box(end/2, 6.75, end, .09, .9, coping, .05)
    north.box((end+EAST-a)/2, 6.68, EAST-a-end, .09, .3, coping, .05)
    # The green band turns the corner over blue walls and a pink trace.
    east.panel(29.8, 4.2, 18.9, 2.55, green, .04)
    east.box(29.8, 6.75, 18.9, .1, .85, coping, .03)
    for w, s, wide in ((north, end/2, end), (east, 29.8, 18.9)):
        w.box(s, 4.12, wide, .08, .13, lit("d94c91"), .08)
    if m.detail:
        # Abstract stepped tubing suggests the mural without copying a sign.
        for j in range(8):
            north.box(3.0+j*.72, 5.05+.16*(j%4), .56, .06, .07, ("9fd3bd", "d6a3b2")[j%2], .08)
    opening(m, north, 4.6, STREET+.5, 4.1, 2.65, window("705c45"), INK, 4, 2, .07)
    opening(m, north, 10.0, 3.25, 6.0, .72, DARK, INK, 6, 1, .07)
    north.panel(8.05, STREET, 1.5, 2.35, "7d4c3f", .07)
    north.panel((end+EAST-a)/2, STREET-.2, EAST-a-end-.15, 3.6, INK, .06)
    for i in range(5):
        s = end+1.15+i*1.13
        opening(m, north, s, 3.0, .94, .9, DARK, "b89188", 1, 1, .1)
        opening(m, north, s, STREET+.55, .94, 1.6, warm("775741") if i in (1, 2) else glass("57413a"),
                "c49b91", 3 if m.detail else 1, 3, .1)
    opening(m, north, EAST-a-2.4, STREET+.1, 4.1, 2.45, DARK, INK, 3, 1, .1)
    north.box(EAST-a-2.4, 3.42, 4.2, .28, .62, "c79790", .16)
    # Colorado Street windows sit between blue brick piers.
    for s, wide, pane in ((35.4, 3.9, DARK), (30.4, 3.7, DARK), (22.9, 4.5, window("69504d"))):
        opening(m, east, s, .62 if s > 25 else .4, wide, 3.1, pane, INK, 4, 2, .07)
    east.panel(26.8, .1, 1.7, 3.0, INK, .07)
    east.box(26.8, 3.25, 2.6, 1.4, .22, magenta, .7)
    m.light(*east.pt(26.8, 3.1, 1), 4.2, "ff77ba", True)
    # Corrugated half-barrel. Pale front panels face Fourth Street.
    x0, x1, y0, y1, spring, crown = 28.25, 34.75, .5, 17.9, 7.6, 11.65
    n = 14 if m.detail else 8
    c, r = (x0+x1)/2, (x1-x0)/2
    base = 8.3
    arc = [(c+r*cos(pi*i/n), base+(crown-base)*sin(pi*i/n)) for i in range(n+1)]
    ribs = metal("c3c7c5")
    for (u, z), (v, y) in zip(arc, arc[1:]):
        m.quad((u, y0, z), (u, y1, z), (v, y1, y), (v, y0, y), ribs)
    for x, s in ((x1, 1), (x0, -1)):
        q = [(x, y0, spring), (x, y1, spring), (x, y1, base), (x, y0, base)]
        m.quad(*(q if s > 0 else q[::-1]), ribs)
    for y, s in ((y1, 1), (y0, -1)):
        ring = [(x0, y, spring), (x1, y, spring)]+[(u, y, z) for u, z in arc]
        middle = (c, y, base)
        for i, p in enumerate(ring):
            q = ring[(i+1) % len(ring)]
            m.tri(*((middle, q, p) if s > 0 else (middle, p, q)), "d3d1bd")
    m.quad((c+.55, y1+.05, spring), (c-.55, y1+.05, spring), (c-.55, y1+.05, crown-.14), (c+.55, y1+.05, crown-.14), "bfc07f")
    if m.detail:
        for i in range(1, 14):
            y = y0+(y1-y0)*i/14
            m.rail([(u, y, z+.03) for u, z in arc], .035, "e0e1dc", 3)
    # Corner roof deck: artificial grass, seats, planting and an iron guard.
    m.box(38.25, 9.8, 7.6, 6, 16.4, .06, turf("699551"), bottom=False)
    rail(m, [(34.9, 18.75), (41.55, 18.75), (41.55, .3)][::-1], 7.6, INK)
    for i in range(6):
        m.box(39.6, 3.4+i*2.55, 7.66, 1.5, 1.05, .6, "e8e6df")
        if m.detail:
            m.column(40.9, 2.2+i*2.9, 7.66, .24, .5, "8a5b43", 7, .3)
            m.dome(40.9, 2.2+i*2.9, 8.1, .42, .85, "4a7547", 7, 3)
    for y in (14.6, 11.7):
        mechanical(m, 24.8, y, 6.2, 2.1, 1.8, 1.15, "c3c5c0", vents=1)
    mechanical(m, 20.3, 2.6, 5.95, 3.1, 1.7, 1.1, "b5b7b1", vents=2)


def coconut(m, east, south):
    """310-312 Colorado: a yellow and white front under a raised roof deck."""
    yellow, white, mint = brick("d3ae2e"), brick("d8d6cd"), "a5cabd"
    a, y1 = 17.3, .1
    block(m, a, EAST, BACK, y1, FOOT, 4.3, "bcb7ac", "aaa69c")
    # Southern, tiled central and northern frontages.
    for s0, s1, top, paint in ((0, 8.4, 5.7, yellow), (8.4, 13.0, 6.05, "dedfd6"), (13.0, 20.4, 5.6, white)):
        east.box((s0+s1)/2, FOOT, s1-s0, .5, top-FOOT, paint, -.2, top="d6d3c8")
    for i in range(5):
        east.panel(10.7, .15+i*1.15, 4.6, .56, mint, .07)
    if m.detail:
        for i in range(12):
            east.box(13.8+(i*1.63) % 6.1, 4.05+(i*.47) % 1.3, .65, .05, .13, ("70747a", "ad4a47")[i % 4 == 3], .09)
    east.panel(5.8, .15, 4.7, 2.75, INK, .07)
    opening(m, east, 6.3, .85, 3.2, 1.9, window("70513f"), INK, 3, 1, .1)
    opening(m, east, 1.9, 1.1, 1.0, 1.0, DARK, "a93e3d", 2, 2, .08)
    opening(m, east, 10.7, -.1, 2.35, 3.0, warm("8a4a4b"), INK, 4, 1, .1)
    opening(m, east, 15.1, .75, 1.9, 2.0, DARK, "ad3f42", 1, 1, .1)
    east.panel(18.2, .1, 2.6, 2.6, "8fb3a5", .09)
    # The three survey projections match these planted, lit awnings.
    for s, wide, deep, z, glow in ((5.7, 5.2, 1.6, 3.1, "50c8a4"), (10.55, 2.3, 1.2, 3.25, "55a9e2"), (15.9, 5.4, 1.2, 2.95, "57d58e")):
        east.box(s, z, wide, deep, .38, "34343a", deep/2, top="4b6d63")
        east.box(s, z-.05, wide, .05, .06, lit(glow), deep+.02)
        if m.detail:
            n = round(wide*2.4)
            for i in range(0, n, 2):
                east.panel(s-wide/2+(i+.5)*wide/n, z+.03, wide/n, .33, ("c74f49", "ddd6c2")[i//2 % 2], deep+.03)
            for i in range(max(2, round(wide/1.1))):
                x, y = east.xy(s-wide/2+.55+i*(wide-1.1)/max(1, round(wide/1.1)-1), deep*.6)
                m.dome(x, y, z+.38, .4, .62, "55794d", 6, 3)
        m.light(*east.pt(s, z-.2, deep*.6), 4.3, "ffc07a", m.detail)
    if m.detail:
        # A restrained neon trace at the corner, not lettering.
        for z in (3.15, 3.75, 4.35):
            east.box(1.6, z, 1.2-.2*(z-3.15), .06, .06, lit("efaa42"), .09)
        for s in (4, 8.75, 12.6, 17):
            x, y = east.xy(s, .65)
            m.column(x, y, -.35, .3, .7, "34736f", 8, .38)
            m.dome(x, y, .35, .5, .9, "4e7448", 7, 3)
    # Shed pavilion rises toward Colorado, with a longer bar canopy beside it.
    seam = standing_seam("bcbfbb")
    for x0, x1, lo, hi, z0, z1 in ((18, 34, -11.7, .0, 7.7, 9.2), (28.4, 34.2, BACK+.2, -11.7, 8.65, 9.2)):
        thick = .22
        up = [(x0, lo, z0), (x1, lo, z1), (x1, hi, z1), (x0, hi, z0)]
        dn = [(x, y, z-thick) for x, y, z in up]
        m.quad(*up, seam)
        m.quad(*dn[::-1], "837b70")
        for i in range(4):
            j = (i+1) % 4
            m.quad(dn[i], dn[j], up[j], up[i], INK)
        for x in (x0+.3, x1-.3):
            for y in (lo+.3, (lo+hi)/2, hi-.3):
                z = z0+(z1-z0)*(x-x0)/(x1-x0)-thick
                m.column(x, y, 4.3, .11, z-4.3, INK, 5, cap=False)
    m.box(33.4, -11, 4.3, .5, 11, 1.1, "76553f", top="a37b56")
    for y in (-15, -10, -5):
        m.light(30.8, y, 7.9, 4.6, "ffc27d", m.detail)
    # Front roof deck with terracotta sail, umbrellas and open guard.
    m.box(38.1, -2.7, 8.35, 5.4, 4.8, .12, "bc6547")
    for x in (35.5, 40.7):
        for y in (-5, -.4):
            m.column(x, y, 4.3, .08, 4.05, INK, 5)
    for i, (x, y) in enumerate(((36.7, -8.3), (39.4, -9.6), (36.9, -12.2), (39.3, -14.4), (36.8, -17.2))):
        m.column(x, y, 4.3, .06, 2.4, "a8a59d", 5)
        m.column(x, y, 6.35, 1.3, .55, ("c37b78", "e0d8cc")[i % 2], 8, .06)
        if m.detail:
            m.column(x, y, 5.02, .55, .07, "a37b56", 8)
    rail(m, [(EAST-.3, BACK+.2), (EAST-.3, y1)], 5.6, metal("4a5a57"), .85)
    # Dark screen along the alley side of the terrace.
    south.box(76.8, 4.3, 14, .12, 2.5, "3d3d40", -.1)
    for s in (64, 70.5):
        south.panel(s, -.55, 1.8, 2.3, INK)
    for x, y in ((20.4, -15.6), (24.2, -17.3)):
        mechanical(m, x, y, 4.3, 2.4, 2.0, 1.15, "a5a7a2", vents=1)


def build(m):
    north = m.wall((EAST, FRONT), (WEST, FRONT))
    east = m.wall((EAST, BACK), (EAST, FRONT))
    west = m.wall((WEST, FRONT), (WEST, BACK))
    south = m.wall((WEST, BACK), (EAST, BACK))
    riley(m, north, west, south)
    black_bar(m, north)
    bus_garage(m, north)
    oilcan(m, north)
    corner(m, north, east)
    coconut(m, east, south)
