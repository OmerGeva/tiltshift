"""The taller, 1982 cylinder of the Westin Seattle on Fifth Avenue.

Only the round tower. The shared podium and the 1969 south tower belong to
the map around it. Z is metres above the Fifth Avenue pavement.
"""
from math import cos, radians, sin
from art import circle, glass, metal, warm, window


BAYS = 13
STEP = 360 / BAYS
# The street lies on -Y. Survey azimuths are turned by the same 42 degrees.
TURN = 42
FIRST_PIER = .12 + TURN

PLACE = dict(name="Westin Seattle North Tower", at=[-122.338640605, 47.613775216],
             group="attraction", angle=-TURN, view=[0, 0, 71, 17.72, 60, 24],
             detail=72, replace=[circle(0, 0, 15.45, 26)],
             lot=dict(ground=circle(0, 0, 16.4, 26), surface="plaza"))

CONCRETE = "a29b8c"
JAMB = "aaa394"
FLUTE = "8b8577"
BLOCK = "756e63"
SLAB = "8a8479"
EDGE = "d3cfc4"
SOFFIT = "57534c"
LINTEL = "66625a"
BRONZE = metal("3c3a37")
PANE = glass("4c4a45")
CURTAIN = "cbc3b2"
LOBBY = glass("35332f")
LOUVRE = metal("45423d")
SLAT = metal("625e56")
CROWN = "9b998d"
RIM = "bdbbb0"
GUTTER = "c3bcae"
DECK = "a3937d"
DRUM = "bcb6a7"
DRUM_ROOF = "8c8b86"

# Balcony tops above the street, from the survey. The louvre storey is taller.
LEVELS = [21.33, 24.57, 27.47, 30.36, 33.26, 36.16, 39.04, 41.94, 44.84, 47.73,
          50.63, 53.52, 56.41, 59.22, 62.05, 64.87, 67.7, 70.51, 73.33]
LEVELS += [78.97 + 2.8186*i for i in range(19)]
LOUVRES = 18
GLASS_R, JAMB_R, BLOCK_R, SLAB_R = 14.72, 15.2, 15.36, 15.52
HEAD = 132.55


def at(degrees, r, z):
    a = radians(degrees)
    return r*cos(a), r*sin(a), z


def face(m, a, b, r, z, top, tint, n=1):
    """A curved upright strip that looks out from the axis."""
    for i in range(n):
        p, q = a+(b-a)*i/n, a+(b-a)*(i+1)/n
        m.quad(at(p, r, z), at(q, r, z), at(q, r, top), at(p, r, top), tint)


def shelf(m, a, b, inner, outer, z, tint, n=1, down=False):
    for i in range(n):
        p, q = a+(b-a)*i/n, a+(b-a)*(i+1)/n
        ring = [at(p, outer, z), at(q, outer, z), at(q, inner, z), at(p, inner, z)]
        m.quad(*(ring[::-1] if down else ring), tint)


def reveal(m, a, inner, outer, z, top, tint, left):
    """The radial cheek at one end of a projecting strip."""
    ring = [at(a, inner, z), at(a, outer, z), at(a, outer, top), at(a, inner, top)]
    m.quad(*(ring if left else ring[::-1]), tint)


def room(bay, floor):
    """Occupied rooms at night. None, or the half of the bay that is lit."""
    key = (bay*37 + floor*53 + bay*floor*11 + (floor//3)*7) % 41
    return {3: "left", 9: "right", 17: "all", 22: "left", 28: "right", 35: "all"}.get(key)


def piers(m):
    for i in range(BAYS):
        c = FIRST_PIER+i*STEP
        for side in (-1, 1):
            a, b = sorted((c+side*5.7, c+side*3.5))
            if m.detail:
                face(m, a, b, JAMB_R, 0, HEAD, JAMB)
                reveal(m, c+side*3.5, 14.9, JAMB_R, 0, HEAD, FLUTE, side < 0)
            reveal(m, c+side*5.7, GLASS_R, JAMB_R, 0, HEAD, CONCRETE, side > 0)
        if not m.detail:
            face(m, c-5.7, c+5.7, JAMB_R, 0, HEAD, CONCRETE)
            continue
        face(m, c-3.5, c+3.5, 14.9, 0, HEAD, FLUTE)
        for j, z in enumerate(LEVELS):
            # A dark rounded block bridges each pier between balconies.
            low, top = z-.4, z+.78
            face(m, c-4.3, c+4.3, BLOCK_R, low, top, BLOCK)
            shelf(m, c-4.3, c+4.3, 14.9, BLOCK_R, top, JAMB)
            shelf(m, c-3.9, c+3.9, 14.9, BLOCK_R, low, SOFFIT, down=True)


def rooms(m):
    for i in range(BAYS):
        c = FIRST_PIER+(i+.5)*STEP
        half = STEP/2-5.7
        n = 2 if m.detail else 1
        face(m, c-half, c+half, GLASS_R, LEVELS[0], LEVELS[LOUVRES], PANE, n)
        face(m, c-half, c+half, GLASS_R, LEVELS[LOUVRES], LEVELS[LOUVRES+1], LOUVRE, n)
        face(m, c-half, c+half, GLASS_R, LEVELS[LOUVRES+1], HEAD, PANE, n)
        wide = STEP/2-3.5
        for j, z in enumerate(LEVELS):
            if m.detail:
                face(m, c-wide, c+wide, SLAB_R, z-.27, z, EDGE, 2)
                shelf(m, c-wide, c+wide, GLASS_R, SLAB_R, z, SLAB, 2)
                shelf(m, c-wide, c+wide, GLASS_R, SLAB_R, z-.27, SOFFIT, 2, True)
                face(m, c-wide, c+wide, SLAB_R-.05, z+.88, z+.98, BRONZE, 2)
            else:
                face(m, c-wide, c+wide, SLAB_R, z-.3, z+.12, EDGE)
            if j == LOUVRES:
                continue
            which = room(i, j)
            if which:
                a = c-half+.35 if which != "right" else c+.2
                b = c+half-.35 if which != "left" else c-.2
                tint = window("c5b48e") if (i+j) % 3 else warm("bfa982")
                face(m, a, b, GLASS_R+.12, z+.1, z+2.12, tint)
            elif (i*7+j*j*3+i*j*2+j//4) % 11 < 4:
                side = -1 if (i+j) % 2 else 1
                a, b = sorted((c+side*.3, c+side*(half-.4)))
                face(m, a, b, GLASS_R+.1, z+.1, z+2.12, CURTAIN)
        if m.detail:
            for u in (-.5, 0, .5):
                s = c+u*half
                face(m, s-.22, s+.22, GLASS_R+.17, LEVELS[0], LEVELS[LOUVRES], BRONZE)
                face(m, s-.22, s+.22, GLASS_R+.17, LEVELS[LOUVRES+1], HEAD, BRONZE)
        base = LEVELS[LOUVRES]
        face(m, c-half, c+half, GLASS_R+.2, base+2.55, base+3.0, SLAT)
        if m.detail:
            for k in range(1, 9):
                if k != 5:
                    face(m, c-half, c+half, GLASS_R+.12, base+.1+k*.58, base+.24+k*.58, SLAT)


def base(m):
    """Tall lobby bays below the first balcony, visible on the avenue."""
    for i in range(BAYS):
        c = FIRST_PIER+(i+.5)*STEP
        half = STEP/2-5.7
        n = 2 if m.detail else 1
        face(m, c-half, c+half, GLASS_R, 0, 14.4, LOBBY, n)
        face(m, c-half, c+half, GLASS_R, 14.4, LEVELS[0], CONCRETE, n)
        if i % 4 != 1:
            face(m, c-half+.5, c-.5 if i % 2 else c+half-.5, GLASS_R+.1, .5, 3.5, warm("9b8868"))
        if m.detail:
            for u in (-.34, .34):
                s = c+u*half
                face(m, s-.28, s+.28, GLASS_R+.3, 0, LEVELS[0]-.27, BRONZE)
            for z in (4.1, 9.2):
                face(m, c-half, c+half, GLASS_R+.16, z, z+.4, BRONZE)


def crown(m):
    n = 52 if m.detail else 26
    flare = [(14.72, HEAD), (15.42, HEAD), (15.5, 133.3), (15.78, 134.1), (16.25, 134.75),
             (17.17, 135.3), (17.17, 135.6)]
    if not m.detail:
        flare = [flare[k] for k in (0, 1, 3, 5, 6)]
    m.lathe(0, 0, flare[1:-1], CROWN, n)
    m.lathe(0, 0, flare[-2:], RIM, n)
    under = circle(0, 0, 15.42, n)
    m.cap(under[::-1], HEAD, SOFFIT, [circle(0, 0, 14.72, n)])
    # The bowl falls inward from the lip to a flat deck, as on the survey.
    bowl = [(17.17, 135.6), (16.0, 134.98), (15.2, 134.2), (14.85, 133.35), (13.6, 132.97)]
    if not m.detail:
        bowl = [bowl[k] for k in (0, 2, 4)]
    m.lathe(0, 0, bowl, GUTTER, n)
    m.cap(circle(0, 0, 13.6, n), 132.95, DECK)


def drum(m):
    n = 32 if m.detail else 18
    m.column(0, 0, 132.95, 6.2, 8.6, DRUM, n, cap=False)
    outer, inner = circle(0, 0, 6.2, n), circle(0, 0, 5.82, n)
    m.cap(outer, 141.55, RIM, [inner])
    m.sides(inner[::-1], 140.75, inner[::-1], 141.55, DRUM)
    m.cap(inner, 140.75, DRUM_ROOF)
    # The survey shows a raised machine room and open wells on the west side.
    x, y, _ = at(185+TURN, 2.9, 0)
    turn = radians(45+TURN)
    m.box(x, y, 140.75, 3.2, 3.2, 1.75, GUTTER, turn, DRUM_ROOF, False)
    if m.detail:
        for a in (142, 222):
            u, v, _ = at(a+TURN, 4.55, 0)
            m.box(u, v, 140.75, 1.5, 1.1, .12, LOUVRE, radians(a+TURN+90), bottom=False)
    m.wire((x, y, 142.5), (x, y, 145.1), .07, metal("77777a"))


def build(m):
    base(m)
    piers(m)
    rooms(m)
    crown(m)
    drum(m)
