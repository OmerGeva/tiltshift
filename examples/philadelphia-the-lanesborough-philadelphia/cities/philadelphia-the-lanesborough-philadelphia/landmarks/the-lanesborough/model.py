"""The Lanesborough, a 1929 limestone clubhouse tower at 16th and Locust."""
from art import ashlar, brass, glass, metal, rectangle, warm


# Local +Y follows 16th Street north. Locust Street is on the -Y side.
W, S = 6.62, 15.3                      # half width and half length of the shaft
AX, AY = -10., 7.1                     # outer corner of the northwest annex

PLACE = dict(name="The Lanesborough", at=[-75.167892, 39.948835],
             group="building", angle=-9.6, view=[0, 0, 42, 18.62, 56, -7],
             detail=60, replace=[[-W, -S, W, S], [AX, AY, -W, S]],
             lot=dict(ground=[[-7.5, -16.2], [7.5, -16.2], [7.5, 15.32],
                              [-10.9, 15.32], [-10.9, 6.2], [-7.5, 6.2]],
                      surface="plaza"))

STONE = ashlar("cabfa9")
SMOOTH = "d2c8b3"
EDGE = "ddd4c1"
JOINT = "a99d87"
SHADE = "8f8573"
ROOF = "dcdad3"
DECK = "6d6d6b"
FRAME = "ece6d6"
PANE = glass("47535c")
DEEP = glass("2c3338")
LIT = [warm("a08a66"), warm("93815f"), warm("a58d70")]
IRON = metal("2b2d2e")
BRONZE = brass("a8834c")

GROUND, PIANO, BAND, CORNICE = 0., 4.55, 9.35, 19.1
FLOOR0, PITCH, FLOORS = 19.8, 3.47, 11
EAST = (-12.2, -8.1, -4.2, 0., 4.2, 8.1, 12.2)
SOUTH = (-4.1, 0., 4.1)


def inset(ring, d):
    """Offset a counterclockwise ring made of straight walls."""
    out = []
    n = len(ring)
    for i in range(n):
        (ax, ay), (bx, by), (cx, cy) = ring[i-1], ring[i], ring[(i+1) % n]
        ux, uy, vx, vy = bx-ax, by-ay, cx-bx, cy-by
        p, q = (ux*ux+uy*uy)**.5, (vx*vx+vy*vy)**.5
        ux, uy, vx, vy = ux/p, uy/p, vx/q, vy/q
        k = d/(1+ux*vx+uy*vy)
        out.append((bx-(uy+vy)*k, by+(ux+vx)*k))
    return out


def tier(m, ring, z, floor, top, deck, tint=STONE):
    """A roof step: outer wall, open parapet and terrace floor."""
    inner = inset(ring, .36)
    m.sides(ring, z, ring, top, tint)
    m.cap(ring, top, EDGE, holes=[inner[::-1]])
    m.sides(inner[::-1], floor, inner[::-1], top, SMOOTH)
    m.cap(inner, floor, deck)


def lit(side, bay, floor):
    k = (side*17+bay*29+floor*13+bay*floor*7+side*floor*5) % 31
    return LIT[k % 3] if k < 5 else None


def opening(m, face, s, z, w, h, light, dark=PANE, paired=False, reveal=False):
    """Sash window. Both detail levels keep the pane and its room light."""
    if m.detail:
        face.panel(s, z-.12, w+.26, h+.24, SHADE if reveal else FRAME, .06)
    face.panel(s, z, w, h, light or dark, .11)
    if not m.detail:
        return
    face.panel(s, z+h*.5-.05, w, .1, FRAME, .15)
    for t in ((-w/4, 0, w/4) if paired else (0,)):
        face.panel(s+t, z, .2 if paired and not t else .07, h, FRAME, .155)
    face.panel(s, z-.34, w+.42, .2, EDGE, .13)


def elevation(m, side, face, centre, bays, paired, dark, tall=(), base=True):
    """One face of the shaft. Bay positions are measured from the face centre."""
    c = centre
    for i, t in enumerate(bays):
        s = c+t
        wide = i in paired
        if base:
            door = side == 1 and i in (4, 6)
            if not door:
                opening(m, face, s, 1.25, 1.35, 1.75, lit(side, i, 1))
            if m.detail:
                face.panel(s, 4.95, 2.35, 4.0, EDGE, .03)
            opening(m, face, s, 5.2, 1.45, 3.25, lit(side, i, 2))
            opening(m, face, s, 10.45, 1.6, 2.75, lit(side, i, 3))
            opening(m, face, s, 14.95, 1.6, 2.75, lit(side, i, 4))
            if m.detail:
                face.box(s, 8.72, .42, .4, .55, SMOOTH, .1)
                face.box(s, 5.1, 1.65, .34, .1, IRON, .17)
                face.box(s, 5.95, 1.65, .06, .08, IRON, .32)
                for q in range(6):
                    face.panel(s-.72+q*.288, 5.2, .05, .76, IRON, .33)
        for f in range(FLOORS):
            z = FLOOR0+PITCH*f+.95
            recess = i in dark and f > 1
            opening(m, face, s, z, 1.95 if wide else 1.42, 1.8,
                    lit(side, i, 5+f), DEEP if recess else PANE,
                    paired=wide, reveal=recess)
            if m.detail and f > 1:
                face.panel(s, z-1.08, 2.0 if wide else 1.5, .56, JOINT, .04)
                face.panel(s, z-1.0, 1.84 if wide else 1.34, .4, SMOOTH, .07)
        if i in tall:
            # Fanlights at the top of the main shaft stand over stone balconies.
            z = 59.2
            if m.detail:
                face.arch(s, z-.05, 2.75, 5.0, EDGE, .06, 10)
            face.arch(s, z, 2.3, 4.7, lit(side, i, 16) or DEEP, .12, 10 if m.detail else 5)
            face.box(s, 58.35, 3.1, .95, .3, EDGE, .42)
            face.box(s, 58.65, 3.1, .16, .75, SMOOTH, .82)
            if m.detail:
                for u in (-1.2, 1.2):
                    face.box(s+u, 57.55, .34, .65, .8, SHADE, .3)
                for u in (-.4, .4):
                    face.panel(s+u, z, .1, 4.35, FRAME, .17)
                face.panel(s, z+3.45, 2.3, .13, FRAME, .175)
                # Consoles over the matching bay at the foot of the shaft.
                for u in (-1.15, 1.15):
                    face.box(s+u, 25.4, .32, .55, 1.1, SHADE, .26)
        elif i in dark:
            for z in (59.35, 62.25):
                opening(m, face, s, z, 1.3, 1.75, None, DEEP, reveal=True)
    # Shallow pilasters set the vertical rhythm between bays.
    for a, b in zip(bays, bays[1:]):
        face.box(c+(a+b)/2, 26.85, 1.25, .24, 37.1 if abs(a+b) < 17 and side != 2 else 31.2, SMOOTH, .06)


def rustication(m, face, c, half):
    if not m.detail:
        return
    for z0, n in ((10.15, 12), (20.05, 9)):
        for i in range(n):
            face.panel(c, z0+i*.74, half*2, .075, JOINT, .028)
    for j in range(int(half*2/2.05)):
        s = c-half+1.02+j*2.05
        for i in range(0, 11, 2):
            face.panel(s, 10.22+i*.74, .07, .67, JOINT, .028)


def shaft(m):
    main = rectangle(0, 0, 2*W, 2*S)
    m.prism(rectangle(0, 0, 2*W+.24, 2*S+.24), -.5, .85, SMOOTH, EDGE)
    m.sides(main, .85, main, 54., STONE)
    # The corners become chamfered below their little terraces.
    k = .95
    cut = [(-W+k, -S), (W-k, -S), (W, -S+k), (W, S-k), (W-k, S), (-W, S), (-W, -S+k)]
    m.cap(main, 54., EDGE)
    tier(m, cut, 54., 58.05, 58.95, ROOF)
    # Cornices wrap both streets, the garden side and the lane.
    for z, h, out in ((4.05, .3, .08), (BAND, .42, .2), (CORNICE, .55, .42),
                      (23.05, .32, .18), (26.5, .34, .26)):
        m.box(0, 0, z, 2*(W+out), 2*(S+out), h, EDGE)

    south = m.wall((-W, -S), (W, -S))
    east = m.wall((W, -S), (W, S))
    north = m.wall((W, S), (-W, S))
    west = m.wall((-W, S), (-W, -S))
    elevation(m, 0, south, W, SOUTH, (1,), (), (1,))
    elevation(m, 1, east, S, EAST, (2, 3, 4), (1, 5), (2, 3, 4))
    elevation(m, 2, north, W, SOUTH, (1,), ())
    elevation(m, 3, west, S, tuple(-y for y in EAST[4::-1]), (0, 1, 2), (3,), (0, 1, 2))
    rustication(m, south, W, W)
    rustication(m, east, S, S)
    rustication(m, west, S+(S-AY)/2, (S+AY)/2)
    return east


def annex(m):
    ring = rectangle((AX-W)/2, (AY+S)/2, -W-AX, S-AY)
    m.prism(ring, -.5, 65., STONE, ROOF)
    for z, h, out in ((BAND, .42, .16), (CORNICE, .5, .3), (26.5, .34, .2)):
        m.box((AX-W)/2, (AY+S)/2, z, -W-AX+2*out, S-AY+2*out, h, EDGE)
    tier(m, [(AX+.05, AY+.9), (-5.1, AY+.9), (-5.1, S-.08), (AX+.05, S-.08)],
         65., 68.7, 69.3, ROOF)
    m.box(-7.05, 11.55, 68.7, 3.7, 7.2, 3.4, STONE, top=ROOF)
    face = m.wall((AX, S), (AX, AY))
    for i, s in enumerate((2.3, 5.9)):
        for f in range(FLOORS+2):
            z = FLOOR0+PITCH*f+.95
            opening(m, face, s, z, 1.2, 1.7, lit(4, i, f))
        for f, z in enumerate((1.25, 5.8, 10.6, 15.1)):
            opening(m, face, s, z, 1.2, 1.9, lit(4, i, f+20))


def crown(m):
    """Stepped terraces and the high north penthouse."""
    r65 = [(-3.95, -S+.03), (3.95, -S+.03), (3.95, -13.7), (4.9, -12.7),
           (W-.03, -12.7), (W-.03, 12.9), (4.35, 12.9), (4.35, S-.03),
           (-W+.03, S-.03), (-W+.03, -12.7), (-4.9, -12.7), (-3.95, -13.7)]
    tier(m, r65, 58.05, 64.75, 65.6, ROOF)
    r70 = [(-4.2, -13.6), (4.2, -13.6), (5.3, -12.5), (5.3, 12.5), (4.25, 12.5),
           (4.25, S-.06), (-5.3, S-.06), (-5.3, -12.5)]
    tier(m, r70, 64.75, 69.5, 70.3, ROOF)
    tier(m, [(-4.6, -9.4), (3.95, -9.4), (3.95, 14), (-4.6, 14)], 69.5, 73.2, 74.05, ROOF)
    tier(m, [(-3.9, -6.2), (3.1, -6.2), (3.1, 6), (-3.9, 6)], 73.2, 76.3, 77.05, DECK)
    c = .8
    r80 = [(-4.7+c, 5.4), (4.1-c, 5.4), (4.1, 5.4+c), (4.1, S-.09-c), (4.1-c, S-.09),
           (-4.7, S-.09), (-4.7, 5.4+c)]
    tier(m, r80, 69.5, 79.5, 80.45, ROOF)
    m.box(-4.95, 13.95, 69.5, 1.9, 2.4, 13.25, STONE, top=EDGE)

    # Terrace doors and studio glazing, with a few occupied rooms.
    for wall, z, h, places, side in (
        (m.wall((-4.2, -13.6), (4.2, -13.6)), 66.05, 2.7, (1.6, 4.2, 6.8), 5),
        (m.wall((5.3, -12.5), (5.3, 12.5)), 66.05, 2.7, (3, 7.5, 12.5, 17.5, 22), 6),
        (m.wall((-5.3, 7), (-5.3, -12.5)), 66.05, 2.7, (3, 7.5, 12.2, 16.5), 7),
        (m.wall((-4.6, -9.4), (3.95, -9.4)), 70.6, 2.1, (1.8, 4.3, 6.8), 8),
        (m.wall((3.95, -9.4), (3.95, 5.4)), 70.6, 2.1, (2.2, 5.8, 9.4, 13), 9),
        (m.wall((-4.6, 5.4), (-4.6, -9.4)), 70.6, 2.1, (2.2, 5.8, 9.4, 13), 15),
        (m.wall((-3.9, -6.2), (3.1, -6.2)), 74.2, 1.8, (1.7, 5.3), 11),
        (m.wall((4.1, 6.2), (4.1, 14.4)), 75.2, 2.7, (1.9, 6.1), 12),
        (m.wall((-3.9, 5.4), (3.3, 5.4)), 77.15, 1.7, (1.8, 5.4), 13),
        (m.wall((3.3, S-.09), (-4.7, S-.09)), 75.2, 2.7, (2, 5), 14)):
        for i, s in enumerate(places):
            opening(m, wall, s, z, 1.45, h, lit(side, i, 17), DEEP)

    # The glazed roof light and mechanical units are visible from above.
    glassy = rectangle(1.05, 10.3, 2.1, 2.8)
    m.prism(glassy, 79.5, 79.85, EDGE, False)
    m.prism(glassy, 79.85, 80.55, DEEP, roof=rectangle(1.05, 10.3, .12, .9))
    for x, y, w, d, h in ((-2.4, 13.6, 1.1, .9, 1.1), (-1.05, 13.4, .9, .9, 1.05),
                          (.15, 13.6, .8, .9, .95), (-3.2, 7.1, 1.2, .9, .7)):
        m.box(x, y, 79.5, w, d, h, metal("a7aaa9"))
    m.box(3.0, 7.3, 79.5, .95, 1.1, .45, "8c5a4c")
    if m.detail:
        # Privacy planting and screens along the narrow dark roof deck.
        for x, y, w, d in ((-2.9, -4.9, .7, 1.4), (-.4, -5.35, 3.4, .55), (2.2, -3.8, .55, 2.6)):
            m.box(x, y, 76.3, w, d, .4, SHADE)
            m.box(x, y, 76.7, w*.9, d*.9, .45, "5d7146")


def entrance(m, east):
    """Bronze doors and the blank metal marquee on 16th Street."""
    s = S+4.2
    east.box(s, .1, 4.75, .24, 3.45, EDGE, .04)
    east.panel(s, .14, 4.3, 3.2, BRONZE, .19)
    for i in range(4):
        t = -1.56+i*1.04
        east.panel(s+t, .4, .8, 2.05, warm("b38a52"), .23)
        if m.detail:
            east.panel(s+t, 2.62, .8, .5, glass("5a5548"), .23)
    # Service door in the northernmost bay.
    east.panel(S+12.2, .1, 2.2, 2.9, EDGE, .14)
    east.panel(S+12.2, .12, 1.8, 2.6, SHADE, .18)
    east.box(s, 3.42, 6.5, 3.15, .5, IRON, 1.68)
    if m.detail:
        east.panel(s, 3.52, 6.1, .3, metal("45403a"), 3.29)
        east.box(s, 3.92, 6.7, 3.3, .1, metal("5c5b57"), 1.7)
        for t in (-2.2, 2.2):
            m.beam(east.pt(s+t, 6.5, .1), east.pt(s+t, 4.0, 2.7), .045, IRON, 4)
            m.column(*east.xy(s+t, .1), 6.32, .2, .36, BRONZE, 8)
        for t in (-2.85, 2.85):
            east.box(s+t, 2.05, .28, .3, .6, IRON, .3)
            east.panel(s+t, 2.13, .2, .42, warm("d8a965"), .47)
    m.light(*east.xy(s, 1.6), .9, 2.9, "ffd08c")

    # Two angled poles above the marquee. Plain fields, without state arms.
    for i, t in enumerate((-2.1, 2.1)):
        a, b = east.pt(s+t, 13.3, .1), east.pt(s+t, 16.7, 2.9)
        m.beam(a, b, .06, IRON, 5)
        if m.detail:
            m.ellipsoid(*b, .13, .13, .13, BRONZE, 6, 4)
        n = 7 if m.detail and not i else 1
        for j in range(n):
            u, v = j/n, (j+1)/n
            p, q = east.pt(s+t, 16.45, 2.7), east.pt(s+t, 14.75, 1.3)
            at = lambda k, drop: tuple(p[r]+(q[r]-p[r])*k-(drop if r == 2 else 0) for r in range(3))
            tint = "35558c" if i else (("a83f42", "e6e0d4")[j % 2] if n > 1 else "b8686a")
            quad = at(u, 0), at(v, 0), at(v, 2.1), at(u, 2.1)
            m.quad(*quad, tint)
            m.quad(*quad[::-1], tint)
        if not i:
            canton = [east.pt(s+t+d, z, o) for d in (0,) for z, o in ((16.5, 2.74), (15.7, 2.08))]
            for d in (-.04, .04):
                (ax, ay, az), (bx, by, bz) = canton
                f = ((ax, ay+d, az), (bx, by+d, bz), (bx, by+d, bz-1), (ax, ay+d, az-1))
                m.quad(*(f if d > 0 else f[::-1]), "35456f")


def build(m):
    east = shaft(m)
    annex(m)
    crown(m)
    entrance(m, east)
