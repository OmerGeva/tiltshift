"""The Mercer Street half of Amazon Phase VI, 515 Westlake Avenue North, Seattle.

+X faces Westlake, +Y faces Mercer. Zero is the Westlake sidewalk.
"""
from art import ashlar, circle, glass, leaf, metal, rectangle, standing_seam, warm

W, S, E, N = -37.15, -18.1, 37.15, 18.1
PLACE = dict(name="Amazon Bigfoot", at=[-122.33911175, 47.62427134], angle=-.3,
             group="attraction", view=[2, 2, 11, 18.45, 58, 212], detail=70,
             replace=[[W, S, E, N]],
             lot=dict(ground=[W-1, S-1, E+1, N+1], surface="plaza"))

SOFFIT, SILL, FLOOR, HEAD, TOP = 6.8, 7.7, 3.925, 23.4, 24.65
RECESS = N-1.6          # top-floor glass line behind the Mercer colonnade
FLUSH = 23.1            # flush corner glass east of this line
SLOT = (4.5, 5.8)       # dark joint that splits both short elevations

TAN = ashlar("bba890")
RIB = ashlar("8d7d6b")
BLUE = glass("5f87a6")
SHADE = glass("3c5568")
LOBBY = glass("40545c")
FRAME = metal("2b3036")
DARK = metal("3b424b")
CLAD = metal("505a66")
SEAM = standing_seam("4c545e")
CONCRETE = ashlar("bdb9b0")
CEDAR = ashlar("9a5539")
CORTEN = ashlar("7c4433")
ROOF = "dfddd7"  # plain paint, since the live map fades paving materials at lot edges
GREEN = leaf("6d8147")
ROOM = warm("8fa0a6")


def notched(north=N):
    a, b = SLOT
    d = 1.5
    ring = [(W, S), (E, S), (E, a), (E-d, a), (E-d, b), (E, b), (E, N)]
    if north != N:
        ring += [(FLUSH, N), (FLUSH, north)]
    return ring + [(W, north), (W, b), (W+d, b), (W+d, a), (W, a)]


def occupied(i, f, seed):
    return (i*7+f*11+i*f*3+seed*5) % 17 < 3


def glazing(m, face, start, stop, bays, seed, out=.05):
    """Bays with a wide pane and a slim dark operable sash, four storeys high."""
    step = (stop-start)/bays
    for f in range(4):
        z = SILL+f*FLOOR
        for i in range(bays):
            s = start+i*step
            if occupied(i, f, seed):
                face.panel(s+step*.65, z+1.13, step*.6, 1.93, ROOM, out)
            if m.detail:
                face.panel(s+step*.18, z+1.07, step*.3, 2.05, FRAME, out+.05)
                face.panel(s+step*.18, z+1.17, step*.21, 1.2, SHADE, out+.09)
                face.panel(s+step*.18, z+2.47, step*.21, .54, BLUE, out+.09)
        if m.detail:
            for dz in (0, 1.03, 3.14):
                face.panel((start+stop)/2, z+dz, stop-start, .085, FRAME, out+.03)
    if m.detail:
        for i in range(bays+1):
            s = min(max(start+i*step, start+.05), stop-.05)
            face.panel(s, SILL, .09, HEAD-SILL, FRAME, out+.03)
            if i < bays:
                face.panel(s+step*.35, SILL, .06, HEAD-SILL, FRAME, out+.02)


def cladding(m, face, start, stop):
    """Tan panel with uneven horizontal joints."""
    mid, width = (start+stop)/2, stop-start
    face.panel(mid, SILL, width, HEAD-SILL, TAN, .08)
    if m.detail:
        z, i = SILL+.3, 0
        while z < HEAD-.2:
            face.panel(mid, z, width, .065, RIB, .12)
            z += (.92, .58, .78, .45)[i % 4]
            i += 1


def upper(m):
    ring = notched()
    m.prism(ring, SOFFIT, SILL, TAN, cap=TAN)
    m.cap(ring, SOFFIT-.03, DARK)
    m.prism(notched(RECESS), SILL, HEAD, BLUE, cap=False)
    m.prism(ring, HEAD, TOP, TAN, cap=False)
    m.cap(ring, HEAD, DARK)
    inner = [(W+1.9, S+.4), (E-1.9, S+.4), (E-1.9, N-.4), (W+1.9, N-.4)]
    m.cap(ring, TOP, DARK, [inner])
    m.sides(inner[::-1], TOP-.25, inner[::-1], TOP, DARK)
    m.cap(inner, TOP-.25, ROOF)
    for x in (E-1.5, W+1.5):
        m.box(x, sum(SLOT)/2, SOFFIT, .1, SLOT[1]-SLOT[0], TOP-SOFFIT, DARK)

    # Westlake reads right to left from Mercer: glass, tan pier, joint, broad glass.
    east = m.wall((E, S), (E, N))
    glazing(m, east, .15, 21.65, 7, 1)
    face_edge(m, east, 22.12)
    cladding(m, east, SLOT[1]-S, 30.2)
    glazing(m, east, 30.2, 36.15, 2, 4)
    # The Ninth Avenue elevation is estimated from its Westlake counterpart.
    west = m.wall((W, N), (W, S))
    glazing(m, west, 1.7, 6, 1, 6)
    cladding(m, west, 6, N-SLOT[1])
    face_edge(m, west, N-SLOT[0]+.48)
    glazing(m, west, N-SLOT[0]+.96, 36.1, 7, 2)

    # Mercer. Entire flush corner first, then the shadowed top storey.
    glazing(m, m.wall((E, N), (FLUSH, N)), .1, E-FLUSH, 5, 3)
    mercer_box(m)

    # Galleria side with projecting horizontal sunshades.
    south = m.wall((W, S), (E, S))
    glazing(m, south, .1, south.length-.1, 24, 8)
    for f in range(4):
        z = SILL+f*FLOOR+3.22
        for a, b in ((3, 24.8), (26.2, 48.1), (49.5, 71.3)):
            if m.detail:
                for i in range(3):
                    south.box((a+b)/2, z-.14*i, b-a, .16, .06, FRAME, .3+.24*i)
            else:
                south.panel((a+b)/2, z-.25, b-a, .3, FRAME, .5)


def face_edge(m, face, s):
    face.panel(s, SILL, .96, HEAD-SILL, TAN, .08)


def mercer_box(m):
    """Three dark metal storeys in front of the glass, below an open colonnade."""
    right, left, roof = 19.8, W, 19.9
    m.box((left+right)/2, (RECESS+N+.25)/2, SILL-.15, right-left, N+.25-RECESS,
          roof-SILL+.15, CLAD, top=DARK)
    face = m.wall((right, N+.25), (left, N+.25))
    n = 18
    step = (face.length-1.1)/n
    for f in range(3):
        z = SILL+f*FLOOR
        for i in range(n):
            s = .9+(i+.5)*step
            face.panel(s, z+1.03, step*.68, 2.05,
                       ROOM if occupied(i, f, 9) else BLUE, .05)
            if m.detail:
                face.box(s-step*.42, z+.78, .13, .55, 2.55, FRAME, .27)
                face.panel(s-step*.1, z+1.03, .07, 2.05, FRAME, .09)
        if m.detail:
            for dz in (.12, .36, .6, .84, 3.24, 3.48, 3.72):
                face.panel(face.length/2, z+dz, face.length-.1, .06, DARK, .03)
    back = m.wall((FLUSH, RECESS), (W, RECESS))
    for i in range(20):
        s = 4+i*2.8
        if occupied(i, 3, 5):
            back.panel(s+1.4, 20.35, 2.3, 2.1, ROOM, .05)
        if m.detail:
            back.panel(s, roof, .09, HEAD-roof, FRAME, .07)
    if m.detail:
        back.panel(back.length/2, 22.55, back.length, .08, FRAME, .07)
    for i in range(6):
        m.column(15.6-9.15*i, N-.55, roof, .32, HEAD-roof, CONCRETE, 10 if m.detail else 6, cap=False)


def street(m):
    """Two glazed lower storeys behind round columns, with a cedar shop corner."""
    base = rectangle(0, 0, 69.6, 31.4)
    m.prism(base, 0, SOFFIT, LOBBY, cap=False)
    for j, face in enumerate(m.walls(base)):
        n = 24 if j % 2 == 0 else 11
        step = face.length/n
        for i in range(n):
            if (i*5+j*3) % 11 < 2:
                face.panel((i+.5)*step, .35, step*.88, 3.9, ROOM, .04)
            if m.detail:
                face.panel((i+.5)*step-step/2+.05, 0, .1, SOFFIT, FRAME, .07)
        face.panel(face.length/2, 4.42, face.length, .3 if m.detail else .42, DARK, .1)
        if m.detail:
            face.panel(face.length/2, .02, face.length, .28, DARK, .09)

    sides = 14 if m.detail else 7
    for i in range(9):
        x = 35.9-8.97*i
        for y in (N-.85, S+.85):
            m.column(x, y, 0, .43, SOFFIT, CONCRETE, sides, cap=False)
    for y in (-8.6, 0, 8.6):
        for x in (E-1.25, W+1.25):
            m.column(x, y, 0, .43, SOFFIT, CONCRETE, sides, cap=False)

    shop = [(17.4, 15.4), (34.6, 15.4), (34.6, 4.2), (36.05, 4.2), (36.05, 16.8), (17.4, 16.8)]
    m.prism(shop, 0, 4.15, CEDAR)
    faces = m.walls(shop)
    corner, north = faces[3], faces[4]
    for face, stops in ((corner, (2.2, 5.1, 8, 10.9)), (north, (1.9, 4.8, 7.7, 10.6))):
        for i, s in enumerate(stops):
            face.panel(s, .3, 2.65, 2.25, ROOM if i == 1 else LOBBY, .05)
            if m.detail:
                face.panel(s+1.4, .3, .1, 2.25, FRAME, .08)
        if m.detail:
            for i in range(6):
                face.panel(face.length/2, 2.72+i*.24, face.length, .035, CORTEN, .04)

    # Westlake and galleria doors. Sign bands stay blank.
    for face, s in ((m.wall((34.8, -15.7), (34.8, 15.7)), 16.3),
                    (m.wall((-34.8, -15.7), (34.8, -15.7)), 58)):
        for t in (-2.7, 2.7):
            face.box(s+t, 0, .8, .9, 4.35, CORTEN, .4)
        face.box(s, 3.05, 4.6, .5, .7, FRAME, .35)
        face.panel(s, .05, 4.5, 2.9, ROOM, .12)
        if m.detail:
            for t in (-2.2, -.73, .73, 2.2):
                face.panel(s+t, .05, .1, 2.9, FRAME, .16)
        m.light(*face.xy(s, 1.4), 2.9, 5, "ffd09a")

    # Thin steel canopy, returning a short way along Mercer.
    awning = [(35.1, S+.3), (39.1, S+.3), (39.1, 20.3), (21, 20.3), (21, 17.3), (35.1, 17.3)]
    m.prism(awning, 4.75, 4.95, DARK, bottom=True)
    if m.detail:
        for i in range(15):
            m.box(37.1, S+1.5+i*2.4, 4.95, 3.9, .1, .13, FRAME, bottom=False)
        for i in range(6):
            m.box(22+i*2.4, 18.8, 4.95, .1, 2.9, .13, FRAME, bottom=False)
    for y in (-10, 8):
        m.light(37.4, y, 4.5, 6, "ffd3a0")
    m.light(27, 18.8, 4.5, 6, "ffd3a0")


def rooftop(m):
    z = TOP-.25
    m.box(-19.8, -.8, z, 8, 10.4, 27.53-z, SEAM, top=metal("aeb0b0"), bottom=False)
    m.box(18.4, -.9, z, 11, 10.7, 28.03-z, SEAM, top=metal("aeb0b0"), bottom=False)
    # Open equipment court. The screen has an inside face and an empty top.
    outer, inner = [(-16, -6.4), (12.9, -6.4), (12.9, 6.6), (-16, 6.6)], \
        [(-15.65, -6.05), (12.55, -6.05), (12.55, 6.25), (-15.65, 6.25)]
    m.prism(outer, z, 29.2, SEAM, cap=False)
    m.sides(inner[::-1], z+.02, inner[::-1], 29.2, CLAD)
    m.cap(outer, 29.2, DARK, [inner])
    m.box(-3.85, .7, z, 14.5, 4.5, 29.1-z, metal("a3a8aa"), bottom=False)
    m.box(8.4, .45, z, 4, 7, 28.6-z, metal("b8bbba"), bottom=False)
    if m.detail:
        for i in range(5):
            x = -9.6+i*2.9
            m.cap(circle(x, .7, 1.05, 12), 29.13, FRAME)
        for i in range(7):
            m.box(-10.9+i*2.35, -1.57, z+.6, .1, .1, 3.6, FRAME, bottom=False)
    # Sedum beds, visible in both the survey and overhead photograph.
    for x, y, w, d, h in ((1.4, -7.55, 34, 2, 1.55), (-30.8, -6.8, 10.5, 2.4, 1.55),
                          (29.9, 4.7, 9.8, 2.4, 1.4)):
        m.box(x, y, z, w, d, .5, CORTEN, top=GREEN, bottom=False)
        n = int(w/(1.7 if m.detail else 5))
        for i in range(n):
            px = x-w/2+(i+.5)*w/n
            m.dome(px, y, z+.4, .85, h-.4-(i % 3)*.24, GREEN, 7 if m.detail else 5, 2)
    # Small camera arms at the two Mercer corners.
    for x in (E-.4, W+.4):
        m.beam((x, N-.4, TOP), (x, N-.4, TOP+1.15), .055, CONCRETE, 4)
        m.beam((x, N-.4, TOP+1.15), (x, N+.3, TOP+1.15), .055, CONCRETE, 4)


def build(m):
    street(m)
    upper(m)
    rooftop(m)
