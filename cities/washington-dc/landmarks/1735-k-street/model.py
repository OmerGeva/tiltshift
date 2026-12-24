"""1735 K Street NW: a narrow 1960s office block with a banded glass front."""
from art import ashlar, brick, glass, metal, warm, window
from details import flag

PLACE = dict(
    name="1735 K Street NW",
    at=[-77.040936, 38.9029123],
    angle=0,
    group="landmark",
    detail=52,
    replace=[[0, 0, 4, 4]],
    view=[0, -4, 19, 18.35, 57, -32],
)

# Survey outline, metres from the anchor. The south side is the K Street front.
W, E, S, N = -9.05, 9.1, -19.4, 19.4
ROOF = 40.24                    # survey median roof
BASE, FLOOR = 5.0, 3.5          # estimated storey rhythm, floors 2 to 10
TERRACE = BASE+9*FLOOR          # 36.5, the ledge around the 11th floor
BACK = -19.12                   # wall plane behind the front spandrels
UE, US = 6.0, -16.3             # estimated 11th floor setback
BAYS = 6

wall = brick("b5a899")
joint = "9d9184"
white = "eeeeea"
bronze = metal("4b4543")
frame = "d4d2ca"
deck = "96938b"
stone = "c9bfac"
dark = [glass("566a79"), glass("5e7382"), glass("506372")]
rooms = [window("6e6655"), warm("6a6257")]


def pane(face, floor, bay):
    """The same scattered rooms are occupied at both detail levels."""
    k = (floor*37+bay*23+face*41+floor*bay*11) % 29
    if k in (3, 11, 17, 24):
        return rooms[k % 2]
    return None


def strip(m, w, z, h, start, bay, n, face, floor, out):
    """One floor of glazing. Dark neighbours merge and lit rooms stay separate."""
    i = 0
    while i < n:
        tint, j = pane(face, floor, i), i+1
        if tint is None:
            while j < n and pane(face, floor, j) is None:
                j += 1
            tint = dark[(floor+face) % 3]
        w.panel(start+bay*(i+j)/2, z, bay*(j-i), h, tint, out)
        i = j


def front(m):
    """White spandrels, tinted glass and continuous dark mullions."""
    w = m.wall((W, BACK), (E, BACK))
    pier = .42                              # end of the brick side wall
    bay = (w.length-pier)/BAYS
    span = bay*BAYS
    for f in range(9):
        z = BASE+f*FLOOR
        w.box(span/2, z, span, .28, 1.25, white, .14)
        strip(m, w, z+1.25, FLOOR-1.25, 0, bay, BAYS, 0, f, .04)
    w.box(span/2, TERRACE, span, .28, .95, white, .14)
    m.box(E-pier/2, (S+BACK)/2, -1, pier, BACK-S, TERRACE+1.95, wall)
    # The spandrel closest to the street rests on a dark lintel.
    w.box(span/2, BASE-.24, span, .34, .24, bronze, .17)
    for i in range(BAYS+1):
        s = min(max(i*bay, .09), span-.06)
        w.box(s, BASE, .17, .44, TERRACE+.95-BASE, bronze, .22)
    if m.detail:
        for f in range(9):
            z = BASE+f*FLOOR+1.25
            for i in range(BAYS):
                for t in (.2, .8):          # narrow, wide, narrow lights
                    w.panel((i+t)*bay, z, .075, FLOOR-1.25, bronze, .075)


def street_floor(m):
    """Deep glass storefront between white-clad columns."""
    y = -17.7
    w = m.wall((W, y), (E, y))
    for i, (a, b) in enumerate(((.5, 5.6), (6.9, 11.2), (12.5, 17.7))):
        w.panel((a+b)/2, .25, b-a, BASE-.65,
                warm("8b7452") if i == 0 else dark[2], .05)
        if m.detail:
            n = 4
            for j in range(n+1):
                w.box(a+(b-a)*j/n, .2, .09, .12, BASE-.6, bronze, .1)
    for s in (6.25, 11.85):
        m.box(W+s, S+.75, -1, 1.3, 1.3, BASE+.9, white, top=False)
    m.box(W+.25, (S+y)/2, -1, .5, y-S-.02, BASE+.9, white, top=False)
    m.box(E-.21, (S+y)/2, -1, .42, y-S-.6, BASE+1, wall, top=False)
    # Bronze entrance portal in the western bay.
    if m.detail:
        w.box(2.9, 0, 2.5, .3, 3.05, metal("8a6a45"), .22)
        for s in (2.33, 3.47):
            w.panel(s, .15, .98, 2.65, warm("a5834f"), .42)


def alley(m):
    """Brick east side: one punched opening, then a long run of sashes."""
    w = m.wall((E, S), (E, N))
    first, bay, n = 8.0, 3.72, 8
    for f in range(9):
        z = BASE+f*FLOOR+1.12
        strip(m, w, z, 1.98, first, bay, n, 1, f, .05)
        w.panel(4.05, z, 1.55, 1.98, pane(3, f, 0) or dark[f % 3], .05)
        if m.detail:
            w.panel(w.length/2, z-.92, w.length, .07, joint, .025)
            w.panel(4.05, z+1.0, 1.55, .07, frame, .085)
            w.panel(first+bay*n/2, z+.62, bay*n, .065, frame, .085)
            for i in range(n):
                # Pale mullions flank a narrow brick pier between openings.
                w.panel(first+bay*i, z, .42, 1.98, wall, .08)
                w.panel(first+bay*(i+.5), z, .11, 1.98, frame, .1)
    if m.detail:
        w.panel(first+bay*n, z, .42, 1.98, wall, .08)
        for s in (10.2, 13.1):
            for j in range(4):
                w.panel(s, 2.75+j*.27, 1.15, .13, "5f5a54", .05)


def rear(m):
    """The alley end is a plain estimate based on the visible side wall."""
    w = m.wall((E, N), (W, N))
    for f in range(9):
        z = BASE+f*FLOOR+1.12
        strip(m, w, z, 1.98, 1.65, 3.7, 4, 2, f, .05)
        if m.detail:
            w.panel(w.length/2, z-.92, w.length, .07, joint, .025)
            for i in range(5):
                w.panel(1.65+3.7*i, z, .42, 1.98, wall, .08)
            for i in range(4):
                w.panel(1.65+3.7*(i+.5), z, .11, 1.98, frame, .1)
    if m.detail:
        w.panel(8.6, 0, 3.6, 3.5, "6a6865", .05)


def upper(m):
    """The recessed 11th floor repeats the front in five bays."""
    m.box((W+UE)/2, (US+N)/2, TERRACE, UE-W, N-US, ROOF-TERRACE, wall,
          top=deck, bottom=False)
    w = m.wall((W, US), (UE, US))
    bay = w.length/5
    strip(m, w, TERRACE+.35, 2.45, 0, bay, 5, 4, 9, .05)
    w.box(w.length/2, TERRACE+2.8, w.length, .2, 1.4, white, .1)
    for i in range(6):
        w.box(min(max(i*bay, .08), w.length-.08), TERRACE, .16, .34, 4.2,
              bronze, .17)
    side = m.wall((UE, US), (UE, N))
    strip(m, side, TERRACE+1.05, 1.75, 5.2, 3.72, 8, 5, 9, .05)
    if m.detail:
        for i in range(9):
            side.panel(5.2+3.72*i, TERRACE+1.05, .42, 1.75, wall, .08)
    # Coping around the main roof.
    for x, y, a, b in ((UE-.13, (US+N)/2, .26, N-US), (W+.13, (US+N)/2, .26, N-US),
                       ((W+UE)/2, N-.13, UE-W-.52, .26)):
        m.box(x, y, ROOF, a, b, .45, stone, bottom=False)


def roof(m):
    # Penthouse along the west party wall, notched for a cooling tower.
    top = 44.4
    pent = [(-8.75, -10.1), (-.3, -10.1), (-.3, 13), (-3.3, 13), (-3.3, 6.3), (-8.75, 6.3)]
    m.prism(pent, ROOF, top, brick("bdb09f"), cap="8f8c85")
    m.box(-6.1, 9.5, ROOF, 4.0, 4.7, 3.2, metal("aab4b7"), bottom=False)
    if not m.detail:
        return
    for a, b in zip(pent, pent[1:]+pent[:1]):
        w = m.wall(a, b)
        w.box(w.length/2, top, w.length, .22, .22, "dad7cd", -.11)
    for x in (-7.05, -5.15):
        m.column(x, 9.0, ROOF+3.2, .84, .3, metal("7c888c"), 14, cap="4b5458")
        m.box(x, 9.0, ROOF+3.52, 1.5, .16, .05, "c0c7c8")
        m.box(x, 9.0, ROOF+3.52, .16, 1.5, .05, "c0c7c8")
    # Small vents and curbs on both roof levels.
    for x, y, z, a, h in ((-4.6, -5.4, top, .75, .8), (-4.7, 4.2, top, .8, .6),
                          (-4.8, 1.0, top, .8, .5), (-8.0, -8.6, top, .7, .6),
                          (2.6, 15.7, ROOF, 1.0, .75), (-6.4, -11.2, ROOF, .6, 1.0)):
        m.box(x, y, z, a, a*.7, h, "c3c5c2", bottom=False)
    m.column(-7.9, 18.5, ROOF, .5, .8, metal("d4d6d3"), 10)
    # Open antenna frame near the west side of the penthouse.
    for a, b in (((-7.1, -2.2), (-4.8, -.9)), ((-4.8, -.9), (-4.6, -3.2)), ((-4.6, -3.2), (-7.1, -2.2))):
        m.beam((*a, top+1.2), (*b, top+1.2), .06, "9da3a4", 4)
        m.beam((*a, top), (*a, top+1.9), .06, "9da3a4", 4)
    m.box(-.3, -15.1, ROOF, 1.5, 1.5, .16, stone, bottom=False)


def build(m):
    plan = [(W, BACK), (E, BACK), (E, N), (W, N)]
    # The first floor stops behind the recessed storefront.
    m.prism([(W, -17.7), (E, -17.7), (E, N), (W, N)], -1, BASE, wall, cap=False)
    m.quad((W, -17.7, BASE), (E, -17.7, BASE), (E, S, BASE), (W, S, BASE), "a5a29b")
    m.prism(plan, BASE, TERRACE, wall, cap=deck)
    front(m)
    street_floor(m)
    alley(m)
    rear(m)
    # Parapet above the brick sides of the 11th floor terrace.
    m.box(E-.15, (BACK+N)/2, TERRACE, .3, N-BACK, .95, wall, top=stone, bottom=False)
    m.box((UE+E-.3)/2, N-.15, TERRACE, E-UE-.3, .3, .95, wall, top=stone, bottom=False)
    # Pale pavers at the street side and rear corner, darker ballast between.
    m.box((W+E)/2-.15, (BACK+US)/2, TERRACE, E-W-.3, US-BACK, .06, stone, bottom=False)
    m.box((UE+E-.3)/2, 16.0, TERRACE, E-.3-UE, 6.4, .06, stone, bottom=False)
    upper(m)
    roof(m)
    flag(m, -.3, -15.1, ROOF+.15, 7.2, .8)
