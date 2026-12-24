"""PNC Park. Local metres in the ballpark's own axes, turned 13.4 degrees.

+Y faces General Robinson Street, -Y faces the Allegheny. Z is above the
playing field, which sits about 2.2 m below the streets. See source.json.
"""
from math import atan2, cos, hypot, pi, radians, sin, tau
from art import (ashlar, clay, circle, display, edges, glass, lit, metal, pavers,
                 seats, standing_seam, turf, window)

PLACE = dict(name="PNC Park", at=[-80.0056955587, 40.4469099450], angle=13.4,
             group="attraction", order=1, view=[0, 0, 12, 17.25, 57, -22],
             detail=54, replace=[])

STONE = ashlar("dcc593")
TRIM = "c39a78"
ROOFING = "8b8378"
CONCRETE = "bdb9ad"
STEEL = metal("34475e")
RAIL = metal("6d8092")
ROOF = standing_seam("a9b2b8")
SEAT = seats("2c4a70")
GREEN = "24513f"
DARK = glass("2b3a48")
GRILLE = metal("59646d")
WARM = window("ffcf8a")

# Front lip of the upper deck, back edge of its roof and first field row.
# River end first, then clockwise around home plate to the left field end.
BOWL = [((-45, -78.4), (-66, -91), (-30, -63.5)),
        ((-55.5, -58), (-80, -72), (-35, -52)),
        ((-65, -40), (-93, -50), (-43, -38)),
        ((-69, -10), (-99.5, -17), (-48, -10)),
        ((-74, 16), (-104.5, 12), (-50.5, 16)),
        ((-76, 32), (-105, 38), (-51, 31)),
        ((-73, 44), (-102, 55), (-49, 38)),
        ((-66, 54), (-95, 68), (-46, 42)),
        ((-58, 61), (-82, 81), (-42, 44.5)),
        ((-50, 64.6), (-64, 90), (-38, 45.5)),
        ((-40, 65.4), (-42, 94.4), (-34, 45.8)),
        ((45, 66), (56, 94.4), (38, 45.8)),
        ((70, 40.4), (90, 62), (46, 35))]
BAYS = [2, 2, 3, 2, 2, 1, 1, 1, 1, 1, 7, 3]      # structural bays per side

FIELD = [(-30, -63.5), (-35, -52), (-43, -38), (-48, -10), (-50.5, 16), (-51, 31),
         (-49, 38), (-46, 42), (-42, 44.5), (-34, 45.8), (38, 45.8), (46, 35),
         (64, 33.6), (77, 20), (77, -28), (71, -30), (60, -50), (48, -61),
         (34, -70), (18, -75.7), (-31, -71.6)]
HOME, LINE = (-35, 24.7), atan2(8.85, 98.66)


def mix(a, b, t):
    return a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t


def diamond(p, q):
    """p runs to the left field pole, q to the right field pole."""
    c, s = cos(LINE), sin(LINE)
    return HOME[0]+p*c+q*s, HOME[1]+p*s-q*c


def slab(m, ring, z, top, side, cap):
    m.prism(ring, z, top, side, cap)


def field(m):
    """Laid on the map's ground, which climbs about 1 m to the outer walls."""
    ring = FIELD[::-1]
    area = sum(a*d-b*c for (a, b), (c, d) in edges(ring))
    if area < 0:
        ring = ring[::-1]
    m.cap(ring, .25, clay("8a5f4e"))
    cx, cy = 8, -10
    grass = []
    for x, y in ring:
        d = hypot(x-cx, y-cy)
        k = (d-5.6)/d
        grass.append((cx+(x-cx)*k, cy+(y-cy)*k))
    m.cap(grass, .35, turf("4f8a45"))
    n = 14 if m.detail else 9
    arc = []
    for i in range(n+1):
        a = radians(-28.2) + radians(146.4)*i/n
        arc.append(diamond(13.04+28.96*cos(a), 13.04+28.96*sin(a)))
    dirt = [diamond(-1, -1)] + arc
    m.cap(dirt[::-1], .45, clay("a77a5f"))
    m.cap([diamond(*p) for p in ((1.6, 1.6), (1.6, 25), (25, 25), (25, 1.6))], .55, turf("569349"))
    m.cap(circle(*HOME, 4, 16 if m.detail else 10), .6, clay("a77a5f"))
    m.column(*diamond(13.04, 13.04), .5, 2.75, .25, clay("a77a5f"), 14 if m.detail else 8, upper=1.6)
    for p, q, reach in ((0, 1, 97.5), (1, 0, 99)):
        w = .14
        chalk = [diamond(p*a+q*b, q*a+p*b) for a, b in ((2, -w), (reach, -w), (reach, w), (2, w))]
        m.cap(chalk, .7, "f4f1e6")
    if m.detail:
        for p, q in ((27.4, .3), (27.4, 27.4), (.3, 27.4), (0, 0)):
            m.box(*diamond(p, q), .65, .6, .6, .1, "f4f1e6", LINE)


def poles(m):
    # Both poles returned 27.6 to 28.0 m in the survey.
    for p, q in ((0, 97.5), (99, 0)):
        b = diamond(p, q)
        c = mix(b, HOME, .011)
        m.beam((*b, .2), (*b, 27.8), .2, metal("e8bd2e"), 4)
        if m.detail:
            m.quad((*b, 9), (*c, 9), (*c, 27), (*b, 27), metal("d9b440"))
            m.quad((*c, 9), (*b, 9), (*b, 27), (*c, 27), metal("d9b440"))


class Ring:
    """Interpolate every bowl line at the same structural stations."""
    def __init__(self):
        self.at, self.corner = [], []
        for i, n in enumerate(BAYS):
            for j in range(n):
                self.corner.append(j == 0)
                self.at.append(tuple(mix(a, b, j/n) for a, b in zip(BOWL[i], BOWL[i+1])))
        self.at.append(BOWL[-1])
        self.corner.append(True)

    def upper(self, i, t):
        lip, back, _ = self.at[i]
        return mix(lip, back, t)

    def lower(self, i, t):
        lip, back, front = self.at[i]
        end = mix(lip, back, .08)
        if i == 0:
            end = (-54.5, -65)
        return mix(front, end, t)


def strip(m, line, a, b, paint, picks, down=False):
    """Sweep between (t,z) points a and b along the listed stations."""
    for i, j in zip(picks, picks[1:]):
        q = [(*line(i, a[0]), a[1]), (*line(j, a[0]), a[1]),
             (*line(j, b[0]), b[1]), (*line(i, b[0]), b[1])]
        # Stations run clockwise, so the bowl's outside is on the left.
        m.quad(*(q if down else [q[1], q[0], q[3], q[2]]), paint)


def bowl(m):
    g = Ring()
    last = len(g.at)-1
    picks = [i for i, c in enumerate(g.corner) if c]
    fine = list(range(last+1))
    up, low = g.upper, g.lower

    # Lower bowl, with a cross aisle.
    strip(m, low, (0, 0), (0, 1.7), GREEN, picks)
    strip(m, low, (0, 1.7), (.46, 3.2), SEAT, picks)
    strip(m, low, (.46, 3.2), (.51, 3.25), CONCRETE, picks)
    strip(m, low, (.51, 3.4), (1, 5.9), SEAT, picks)
    # Suites and club level in the shadow below the balcony.
    strip(m, up, (.08, 5.9), (.3, 5.9), CONCRETE, picks)
    strip(m, up, (.3, 5.9), (.3, 15), DARK, picks)
    strip(m, up, (0, 13.4), (0, 16.3), metal("50627a"), picks)
    strip(m, up, (0, 13.4), (.3, 13.4), "77736c", picks, True)
    # The upper deck and its cross aisle.
    strip(m, up, (0, 16.2), (.36, 21.6), SEAT, picks)
    strip(m, up, (.36, 21.7), (.41, 21.9), CONCRETE, picks)
    strip(m, up, (.41, 22.3), (.74, 27.5), SEAT, picks)
    strip(m, up, (0, 15.7), (.74, 26.6), "59626b", picks, True)
    strip(m, up, (.74, 27.4), (.74, 35.9), metal("d5d3c6"), picks)
    press = [i for i in picks if g.at[i][0][0] < -30 and g.at[i][0][1] > 10]
    strip(m, up, (.732, 30), (.732, 33.4), DARK, press)
    # Exposed concourses at the back.
    strip(m, up, (.55, 13.7), (.98, 13.7), CONCRETE, picks)
    strip(m, up, (.55, 21.7), (1, 21.7), CONCRETE, picks)
    strip(m, up, (.78, 9.1), (1.01, 9.1), CONCRETE, picks[1:])
    strip(m, up, (1, 21), (1, 21.7), STEEL, picks, True)
    strip(m, up, (.55, 21), (1, 21), "6e6f6d", picks, True)
    strip(m, up, (.78, 2), (.78, 21), STONE, picks, True)
    strip(m, up, (.86, 21.7), (.86, 27.6), metal("d5d3c6"), picks, True)
    strip(m, up, (.86, 27.6), (.86, 30.6), DARK, picks, True)
    strip(m, up, (.86, 30.6), (.86, 35.6), metal("c9c9be"), picks, True)
    # The narrow roof: highest at the field edge, 36.8 m, curling to 34.2 m.
    strip(m, up, (.59, 36.8), (.88, 36), ROOF, picks)
    strip(m, up, (.88, 36), (1, 34.2), ROOF, picks)
    strip(m, up, (.59, 36.1), (.59, 36.8), STEEL, picks)
    strip(m, up, (.59, 36.1), (.88, 35.4), "4b5763", picks, True)
    strip(m, up, (.88, 35.4), (1, 33.8), "4b5763", picks, True)
    strip(m, up, (1, 33.8), (1, 34.2), STEEL, picks, True)

    for i in (0, last):                                  # close the deck ends
        p = lambda t, z: (*up(i, t), z)
        for q in ([p(0, 13.4), p(.74, 26.6), p(.74, 27.5), p(0, 16.2)],
                  [p(.59, 36.1), p(.88, 35.4), p(.88, 36), p(.59, 36.8)],
                  [p(.88, 35.4), p(1, 33.8), p(1, 34.2), p(.88, 36)],
                  [p(.74, 27.4), p(.86, 21.7), p(.86, 35.5), p(.74, 35.9)]):
            m.quad(*q, STEEL)
            m.quad(*q[::-1], STEEL)
        f = lambda t, z: (*low(i, t), z)
        q = [f(0, 0), f(1, 0), f(1, 5.9), f(0, 1.7)]
        m.quad(*q, STONE)
        m.quad(*q[::-1], STONE)

    # Blue steel frames. Every other bay remains in the distant model.
    for i in fine if m.detail else picks:
        p = lambda t, z: (*up(i, t), z)
        m.beam(p(.97, 2), p(.97, 34), .38, STEEL, 3)
        m.wire(p(.88, 24.5), p(1.02, 33.9), .26, STEEL)
        if m.detail:
            m.wire(p(.74, 27.6), p(.6, 36), .2, STEEL)
            m.wire(p(.97, 15.5), p(.8, 20.8), .22, STEEL)
    for i in (0, last):
        p = lambda t, z: (*up(i, t), z)
        m.beam(p(.42, 3), p(.42, 21), .35, STEEL, 4)
        m.beam(p(.05, 14), p(.42, 8), .25, STEEL, 3)
        m.beam(p(.42, 8), p(.78, 21), .25, STEEL, 3)

    for i, j in zip(picks, picks[1:]) if m.detail else ():
        for t, z in ((1, 22.8), (.98, 14.8)):
            m.wire((*up(i, t), z), (*up(j, t), z), .08, RAIL)
    if not m.detail:
        for i, j in zip(fine[1::3], fine[2::3]):         # occupied suites
            a, b = up(i, .29), up(j, .29)
            suite(m, a, b, .3)
        return
    for i, j in zip(fine, fine[1:]):
        a, b = up(i, .29), up(j, .29)
        if i % 3 == 1:
            suite(m, a, b, .3)
        # Pale aisles break both decks into wedges of seating.
        long = hypot(b[0]-a[0], b[1]-a[1]) > 9
        for u in (0, .5) if long else (0,):
            def lane(line, t):
                return mix(line(i, t), line(j, t), u)
            for line, a0, b0 in ((low, (0, 1.85), (.46, 3.35)), (low, (.51, 3.55), (1, 6.05)),
                                 (up, (0, 16.4), (.36, 21.8)), (up, (.41, 22.45), (.74, 27.65))):
                m.wire((*lane(line, a0[0]), a0[1]), (*lane(line, b0[0]), b0[1]), .3, "a9aca9")


def suite(m, a, b, k):
    c, d = mix(a, b, .5-k/2), mix(a, b, .5+k/2)
    m.quad((*d, 7), (*c, 7), (*c, 9.4), (*d, 9.4), WARM)


def outfield(m):
    # Left field: a low field-side bank, an aisle, then the raised bleachers.
    m.quad((77, 20, 0), (77, -28, 0), (77, -28, 2.1), (77, 20, 2.1), GREEN)
    m.quad((77, -28, 2.1), (88, -28, 2.8), (88, 20, 2.8), (77, 20, 2.1), SEAT)
    m.quad((88, -28, 2.8), (89.5, -28, 2.8), (89.5, 24, 2.8), (88, 24, 2.8), CONCRETE)
    m.quad((89.5, -28, 2.8), (89.5, -28, 5.1), (89.5, 24, 5.1), (89.5, 24, 2.8), "b7ad94")
    m.quad((89.5, -28, 5.1), (102, -28, 8), (102, 20, 8), (89.5, 24, 5.1), SEAT)
    m.quad((102, -28, 8), (104, -28, 8), (104, 20, 8), (102, 20, 8), CONCRETE)
    m.quad((77, -28, 0), (104, -28, 0), (104, -28, 8), (89.5, -28, 5.1), STONE)
    # The curling corner between the bowl and the bleachers.
    for a, b, c, d in (((46, 35), (64, 33.6), (76, 45), (68, 42)),
                       ((64, 33.6), (77, 20), (88, 22), (76, 45))):
        m.quad((*a, 0), (*b, 0), (*b, 2.1), (*a, 2.1), GREEN)
        m.quad((*b, 0), (*a, 0), (*a, 2.1), (*b, 2.1), GREEN)
        m.quad((*a, 2.1), (*b, 2.1), (*c, 6), (*d, 6), SEAT)
    if m.detail:
        for v in range(-21, 20, 8):
            m.wire((77, v, 2.25), (88, v, 2.95), .28, "a9aca9")
            m.wire((89.5, v, 5.25), (102, v, 8.15), .28, "a9aca9")

    m.cap([(-30, -63.5), (-54, -65), (-46, -71), (-31, -71.6)], 1, CONCRETE)
    # Right field: the 21 foot wall below a short, steep stand.
    f, g, b, c = (-46, -70.3), (18, -75.7), (-46, -80.4), (18, -87)
    slab(m, [(-46, -71), (-46, -80.4), (18, -87), (18, -76.4)], 0, 6, GREEN, CONCRETE)
    m.quad((*g, 0), (*f, 0), (*f, 6.4), (*g, 6.4), GREEN)
    m.quad((*g, 6.4), (*f, 6.4), (*b, 11.7), (*c, 11.7), SEAT)
    m.quad((*b, 3), (*c, 3), (*c, 11.7), (*b, 11.7), metal("5c6b79"))
    for p, q in ((f, b), (g, c)):
        for ring in ([(*p, 5), (*q, 5), (*q, 11.7)], [(*q, 11.7), (*q, 5), (*p, 5)]):
            m.tri(*ring, STEEL)
    for u in (-38, -24, -10, 4, 17):                     # small steel pylons
        v = -80.4-6.6*(u+46)/64-.7
        m.box(u, v, 3.4, 1.1, 1.1, 14.4, STEEL)
        m.box(u, v+.75, 15.5, 1.7, .3, 2, lit("ffdf9c"))
    if m.detail:
        for k in range(1, 8):
            m.wire((*mix(f, g, k/8), 6.55), (*mix(b, c, k/8), 11.85), .28, "a9aca9")
        for k in range(6):                               # the dark result board
            p, q = mix(f, g, .28+k*.085), mix(f, g, .28+k*.085+.07)
            m.quad((*mix(q, c, -.012), 1.4), (*mix(p, b, -.012), 1.4),
                   (*mix(p, b, -.012), 4.9), (*mix(q, c, -.012), 4.9), display("1f3b35"))

    # Center field wall, bullpens and the green hitting background.
    line = [(77, -28), (71, -30), (60, -50), (48, -61), (34, -70), (18, -75.7)]
    back = [(80, -29), (77, -33), (66, -54), (55, -65.5), (39, -76), (18, -81)]
    for i, (a, b) in enumerate(zip(line, line[1:])):
        c, d = back[i+1], back[i]
        m.quad((*a, 0), (*b, 0), (*b, 3.1), (*a, 3.1), GREEN)
        if i > 1:
            m.quad((*b, 3.1), (*a, 3.1), (*d, 4.8), (*c, 4.8), SEAT if i > 2 else GREEN)
        else:
            m.quad((*b, 0), (*a, 0), (*a, 3.1), (*b, 3.1), GREEN)
    with m.drape():
        m.cap([(66, -53), (77, -52), (85, -44), (88, -29), (77, -29), (71, -31)], .35, turf("4f8a45"))
    eye = [(50, -69), (56, -66), (62, -61), (66.5, -54.5), (77, -53)]
    for a, b in zip(eye, eye[1:]):
        w = m.wall(a, b)
        w.box(w.length/2, .4, w.length+.5, .8, 11.9, metal("2a5b46"))
    # A low barrel-roofed concession beside the bullpens.
    barrel(m, 91.5, -41.5, 7, 11, 3.8, 7.6, 9.4, "d8d6cc", metal("e4e6e4"))


def barrel(m, x, y, w, d, z, eave, top, wall, roof, n=5):
    """A box with a vault across its width and gables on +Y and -Y."""
    if not m.detail:
        n = 3
    m.box(x, y, z, w, d, eave-z, wall, top=False, bottom=False)
    arc = [(x-w/2*cos(pi*i/n), eave+(top-eave)*sin(pi*i/n)) for i in range(n+1)]
    a, b = y-d/2, y+d/2
    for (u, p), (v, q) in zip(arc, arc[1:]):
        m.quad((u, a, p), (v, a, q), (v, b, q), (u, b, p), roof)
        for e, s in ((a, 1), (b, -1)):
            tri = [(x, e, eave), (v, e, q), (u, e, p)]
            m.tri(*(tri[::-1] if s > 0 else tri), wall)


def scoreboard(m):
    # Survey crest: 36 m at centre and 31 m on the shoulders.
    m.box(104.6, -12.2, 15.6, 2.2, 43, 14.8, metal("28394e"))
    crest = [(-32, 30.4), (-25, 31.6), (-20, 34.4), (-12.2, 36), (-4.4, 34.4), (.6, 31.6), (7.6, 30.4)]
    for (a, z), (b, t) in zip(crest, crest[1:]):
        for u, flip in ((103.4, False), (105.8, True)):
            q = [(u, b, 30.4), (u, a, 30.4), (u, a, z), (u, b, t)]
            m.quad(*(q[::-1] if flip else q), metal("28394e"))
        m.quad((103.4, b, t), (103.4, a, z), (105.8, a, z), (105.8, b, t), metal("6d8092"))
    for a, b, paint in ((-31.8, -25.6, DARK), (-25, .8, display("1d3a4d")), (1.4, 7.6, DARK)):
        m.quad((103.3, b, 17.2), (103.3, a, 17.2), (103.3, a, 29.4), (103.3, b, 29.4), paint)
    m.box(104.6, -12.2, 8, 2, 43, 7.6, STONE)
    for v in (10, 1, -8.5, -17.7, -26.8, -36):           # raking frames behind it
        m.beam((107, v, 30), (124, v, 13.6), .34, STEEL, 4 if m.detail else 3)
        m.beam((107, v, 13.4), (107, v, 30), .3, STEEL, 3)
        if m.detail:
            for u, h in ((111, 26.1), (117, 20.3)):
                m.beam((u, v, 13.4), (u, v, h), .16, STEEL, 3)
    if m.detail:
        for u, h in ((111, 26.1), (115, 22.3)):
            m.beam((u, -36, h), (u, 10, h), .16, STEEL, 3)


def facade(m, a, b, z, top, n, arches=True, windows=2, phase=0, door=5.6):
    """Buff stone bays: big street arches and small paired punched windows."""
    w = m.wall(a, b)
    bay = w.length/n
    span = min(bay*.68, 7)
    for i in range(n):
        s = bay*(i+.5)
        if arches:
            if m.detail:
                w.arch(s, z, span+.7, door+.35, TRIM, .05, 6)
                w.arch(s, z, span, door, GRILLE if (i+phase) % 3 == 0 else DARK, .12, 6)
            else:
                w.panel(s, z, span, door-.8, DARK, .1)
        for j in range(windows):
            q = s+(j-(windows-1)/2)*bay/(windows+.35)
            on = (i*5+j*3+phase) % 7 == 0
            if m.detail or on or j == 0:
                w.panel(q, top-4.4, 1.25, 1.5, WARM if on else DARK, .1)
        if m.detail:
            w.box(bay*i, z, .75, .5, top-z-.35, STONE)
    if m.detail:
        w.panel(w.length/2, top-5.05, w.length, .28, TRIM, .07)
    w.box(w.length/2, top-.3, w.length+.3, .55, .75, TRIM)


def buildings(m):
    z = 1.6
    # North wing. The deck beside the bowl is 9 m; the street wing is 13.4 m.
    slab(m, [(-58, 97.5), (60, 97.5), (74, 90), (91, 72), (91, 105), (-58, 105)], z, 13.4, STONE, ROOFING)
    slab(m, [(-42, 95), (56, 95), (90, 63), (91, 63), (91, 72), (74, 90), (60, 97.5), (-42, 97.5)], z, 9, STONE, CONCRETE)
    # Home plate wing, cut around the bowl.
    slab(m, [(-128, 34), (-105, 34), (-104.5, 48), (-98.5, 62), (-92, 72), (-81, 82),
             (-64, 90.5), (-58, 93), (-58, 105), (-96, 105), (-104, 96), (-118, 82), (-128, 73)],
         z, 13.4, STONE, ROOFING)
    m.box(-103.5, 102.2, z, 15, 5.6, 17.9, STONE, top=ROOFING, bottom=False)
    m.box(-124.7, 79, z, 6.6, 12, 17.4, STONE, top=ROOFING, bottom=False)
    # Mazeroski Way wing and its interior service deck.
    slab(m, [(-128, 11), (-105, 11), (-105.5, 24), (-128, 24)], z, 13.4, STONE, ROOFING)
    slab(m, [(-131, 11), (-131, -43), (-121, -52), (-116.5, -44), (-116.5, 11)], z, 13.3, STONE, ROOFING)
    slab(m, [(-116.5, 11), (-116.5, -44), (-121, -52), (-117, -59), (-117, -72), (-96, -72),
             (-80.5, -72), (-93.5, -50), (-100, -17), (-105, 11)], z, 9, STONE, CONCRETE)
    slab(m, [(-128, 24), (-105.5, 24), (-105, 34), (-128, 34)], z, 5, STONE, CONCRETE)
    m.box(-106, -15, 9, 8, 26, 4.9, STONE, top=ROOFING, bottom=False)
    m.box(-107.5, -63.5, 9, 11, 9.5, 3.6, "cfc6ae", top=metal("8fa0aa"), bottom=False)
    m.box(-101, -32.5, 9, 11, 9.5, 22.6, STONE, top=ROOF, bottom=False)
    m.box(-99.5, -41.5, 9, 8.5, 8.5, 13.7, STONE, top=ROOFING, bottom=False)
    m.box(-96, -51.5, 9, 12, 11, 9.4, STONE, top=ROOFING, bottom=False)
    # Federal Street wing.
    slab(m, [(104, -36), (138, -36), (138, 30), (117, 30), (117, 22), (104, 20)], z, 13.4, STONE, ROOFING)
    m.box(123.5, 24.5, 13.4, 13, 11, 6.5, STONE, top=ROOFING, bottom=False)
    m.box(123.5, 16, 13.4, 13, 6, 4.7, STONE, top=ROOFING, bottom=False)
    m.box(114, -13, 13.4, 12, 45, 3.5, "b9b4a6", top=ROOFING, bottom=False)
    m.box(120, -28, 13.4, 20, 4.6, 4.8, metal("9aa4aa"), top=ROOFING, bottom=False)

    facade(m, (91, 105), (15, 105), 2.2, 13.4, 8, phase=1)
    facade(m, (0, 105), (-43, 105), 2.2, 13.4, 5, phase=3)
    facade(m, (-58, 105), (-96, 105), 2.2, 13.4, 4, phase=0)
    facade(m, (-128, 73), (-128, 34), 1.9, 13.4, 4, phase=2)
    facade(m, (-128, 85), (-128, 73), 1.9, 19, 1, windows=3, phase=2)
    facade(m, (-96, 105), (-111, 105), 2.2, 19.5, 2, phase=4)
    facade(m, (-128, 24), (-128, 11), 1.8, 13.4, 1, windows=4, phase=1)
    facade(m, (-131, 11), (-131, -43), 1.8, 13.3, 6, phase=5)
    facade(m, (91, 63), (91, 105), 2.3, 13.4, 4, phase=4)
    facade(m, (-131, -43), (-121, -52), 1.8, 13.3, 2, arches=False)
    facade(m, (138, -36), (138, 30), 2.8, 13.4, 7, phase=2)
    facade(m, (104, -36), (138, -36), 3.6, 13.4, 4, phase=6)
    # Shallow vaulted awnings between the Federal Street piers.
    for i in range(7):
        v = -36+66*(i+.5)/7
        n = 5 if m.detail else 3
        arc = [(v-4*cos(pi*k/n), 8.6+1.4*sin(pi*k/n)) for k in range(n+1)]
        for (a, h), (b, k) in zip(arc, arc[1:]):
            m.quad((138.1, a, h), (140.4, a, h), (140.4, b, k), (138.1, b, k), ROOF)
            if m.detail:
                m.quad((138.1, b, k-.15), (140.4, b, k-.15), (140.4, a, h-.15), (138.1, a, h-.15), STEEL)
    # Rooftop plant that reads from above.
    for x, y, w, d, h in ((-20, 101, 6, 4, 1.8), (36, 101.5, 7, 4, 1.7), (78, 96, 8, 6, 1.7),
                          (-122, 55, 5, 8, 1.6), (-75, 98, 8, 5, 1.6),
                          (130, 0, 5, 8, 1.5)):
        m.box(x, y, 13.4, w, d, h, metal("9aa4aa"), bottom=False)


def tower(m, x, y, z, w, d, eave, top, angle, stair, side, h):
    """A windowed stone lift tower beside an open, switchback stair."""
    n = 6 if m.detail else 3
    c, s = cos(angle), sin(angle)

    def at(u, v, k):
        return x+u*c-v*s, y+u*s+v*c, k
    m.box(x, y, z, w, d, eave-z, STONE, angle, top=False, bottom=False)
    arc = [(-w/2*cos(pi*i/n), eave+(top-eave)*sin(pi*i/n)) for i in range(n+1)]
    for (a, p), (b, q) in zip(arc, arc[1:]):
        e = d/2+.7
        m.quad(at(a, -e, p), at(b, -e, q), at(b, e, q), at(a, e, p), ROOF)
        for f in (1, -1):
            tri = [at(0, f*d/2, eave), at(b, f*d/2, q), at(a, f*d/2, p)]
            m.tri(*(tri if f > 0 else tri[::-1]), STONE)
            if m.detail:
                m.wire(at(a, f*e, p), at(b, f*e, q), .16, STEEL)
    # The stair bay. Its flights stay open between end posts.
    u = side*(w/2+stair/2)
    m.quad(at(u-stair/2, -d/2-.3, h-.5), at(u+stair/2, -d/2-.3, h-.5),
           at(u+stair/2, d/2+.3, h), at(u-stair/2, d/2+.3, h), ROOF)
    m.quad(at(u-stair/2, d/2+.3, h-.3), at(u+stair/2, d/2+.3, h-.3),
           at(u+stair/2, -d/2-.3, h-.8), at(u-stair/2, -d/2-.3, h-.8), STEEL)
    for v in (-d/2+.3, d/2-.3):
        m.beam(at(side*(w/2+stair-.3), v, z), at(side*(w/2+stair-.3), v, h-.5), .25, STEEL, 4)
    flights = int((h-z)/4)
    for i in range(flights):
        a, b = z+i*4, z+i*4+4
        e = d/2-1
        if i % 2:
            a, b = b, a
        q = [at(u-stair/2, -e, a), at(u+stair/2, -e, a), at(u+stair/2, e, b), at(u-stair/2, e, b)]
        m.quad(*q, CONCRETE)
        m.quad(*[(p, r, k-.35) for p, r, k in q[::-1]], STEEL)
        if m.detail:
            f = side*(w/2+stair)
            m.wire(at(f, -e, a+1.1), at(f, e, b+1.1), .09, RAIL)
    if m.detail:
        for f in (1, -1):
            for i in range(2):
                k = z+(eave-z)*(.45+.25*i)
                q = [at(-f*(-.6), f*(d/2+.06), k), at(-f*.6, f*(d/2+.06), k),
                     at(-f*.6, f*(d/2+.06), k+1.8), at(-f*(-.6), f*(d/2+.06), k+1.8)]
                m.quad(*q, WARM if i == 1 and f > 0 else DARK)


def towers(m):
    tower(m, -48, 101.5, 1.8, 10, 13.6, 38.6, 41.2, 0, 5, -1, 36.4)
    tower(m, 9.5, 101.7, 1.8, 9.2, 13.4, 34.4, 36.9, 0, 5, -1, 27)
    tower(m, -113.7, 32.2, 1.6, 10, 15, 30.6, 32.6, pi/2, 5, -1, 26.4)
    tower(m, -90.2, -72.8, 1.8, 9.6, 14, 30, 32.1, radians(27)+pi/2, 5, -1, 26.8)


def rotunda(m, x, y, phase, stone):
    """Seven steel ribs over a spiral ramp. Survey crown: 30.3 m."""
    n = 18 if m.detail else 10
    out, mid = circle(x, y, 17, n), circle(x, y, 12.7, n)

    def annulus(top, bottom, paint):
        for (a, b), (c, d) in zip(edges(out), edges(mid)):
            m.quad((*a, top), (*b, top), (*d, top), (*c, top), paint)
            if m.detail and not stone:
                m.quad((*b, top-.6), (*a, top-.6), (*c, top-.6), (*d, top-.6), "77736c")
            m.quad((*a, top-.6), (*b, top-.6), (*b, top+bottom), (*a, top+bottom), STEEL if not stone else STONE)
            m.quad((*d, top-.6), (*c, top-.6), (*c, top+.4), (*d, top+.4), STEEL)
    if stone:
        m.sides(out, 1.6, out, 18.5, STONE)
        annulus(17.8, .7, CONCRETE)
        for a, b in edges(mid):
            m.quad((*b, 4), (*a, 4), (*a, 17.2), (*b, 17.2), "a99873")
        # Inner ramp climbs one turn, 17.8 to 21.6 m.
        ring = circle(x, y, 15.4, n)
        for i, ((a, b), (c, d)) in enumerate(zip(edges(ring), edges(mid))):
            p, q = 17.9+3.7*i/n, 17.9+3.7*(i+1)/n
            m.quad((*a, p), (*b, q), (*d, q), (*c, p), CONCRETE)
            m.quad((*a, 17.8), (*b, 17.8), (*b, q), (*a, p), STONE)
    else:
        for level in (5.4, 9.1, 14.6, 21):
            annulus(level, .9, CONCRETE)
        for px, py in circle(x, y, 16.4, 14 if m.detail else 7):
            m.beam((px, py, 1.6), (px, py, 21), .4, STEEL, 3)
    m.cap(mid, 4, pavers("8e8b82"))
    ribs = [(12.6, 27.6), (10, 28.6), (6, 29.8), (0, 30.2)] if m.detail else [(12.6, 27.6), (7, 29.6), (0, 30.2)]
    crown = []
    for i in range(7):
        a = radians(phase)+tau*i/7
        c, s = cos(a), sin(a)
        foot = (x+12.6*c, y+12.6*s, 17.8 if stone else 21)
        path = [(x+r*c, y+r*s, z) for r, z in ribs]
        m.beam(foot, path[0], .42, STEEL, 4)
        m.rail(path, .42, STEEL, 4 if m.detail else 3)
        crown.append(path[0])
        if m.detail:
            low = [(x+r*c, y+r*s, z) for r, z in ((12.6, 25.4), (9, 27), (5, 28.2), (1, 28.8))]
            for p, q in zip(low, low[1:]):
                m.wire(p, q, .2, STEEL)
            for p, q in zip(low, path[1:]):
                m.wire(p, q, .13, STEEL)
    m.rail(crown, .4, STEEL, 4 if m.detail else 3, True)
    if m.detail:
        for r, z in ((12.6, 25.4), (6, 29.8)):
            for p, q in edges(circle(x, y, r, 7, radians(phase))):
                m.wire((*p, z), (*q, z), .2, STEEL)


def entry(m):
    """The curved corner entrance below the home plate rotunda."""
    x, y = -104.2, 83
    lo, hi, n = radians(101), radians(169), 9
    arc = [(cos(lo+(hi-lo)*i/n), sin(lo+(hi-lo)*i/n)) for i in range(n+1)]
    for i, ((a, b), (c, d)) in enumerate(zip(arc, arc[1:])):
        p = lambda r, u, v, z: (x+r*u, y+r*v, z)
        m.quad(p(17, a, b, 8), p(21.6, a, b, 7.6), p(21.6, c, d, 7.6), p(17, c, d, 8), ROOF)
        m.quad(p(17, c, d, 7.5), p(21.6, c, d, 7.2), p(21.6, a, b, 7.2), p(17, a, b, 7.5), STEEL)
        m.quad(p(21.6, a, b, 7.2), p(21.6, c, d, 7.2), p(21.6, c, d, 7.6), p(21.6, a, b, 7.6), STEEL)
    for i in range(3):
        a = lo+(hi-lo)*(i+.5)/3
        c, s = cos(a), sin(a)
        p, q = (x+17.15*c+3*s, y+17.15*s-3*c), (x+17.15*c-3*s, y+17.15*s+3*c)
        w = m.wall(p, q)
        if m.detail:
            w.arch(3, 2, 5.8, 5.2, TRIM, .3, 8)
            w.arch(3, 2, 5, 4.7, DARK, .4, 8)
            for j in (-1, 0, 1):
                w.panel(3+j*1.4, 9.8, .9, 3.6, WARM if (i+j) % 3 == 0 else DARK, .35)
        else:
            w.panel(3, 2, 5, 4.2, DARK, .4)
            w.panel(3, 9.8, 3.4, 3.4, DARK, .35)
        m.light(x+20*c, y+20*s, 6.4, 7, "ffcb8c")


def riverfront(m):
    """The raised river walk and its arcade of small arches."""
    edge = [(-84, -95.5), (30, -95.5), (40, -89), (52, -80), (62, -70), (78, -60), (104, -50), (104, -28.2)]
    inner = [(88, -28.2), (85, -44), (77, -52), (66, -53.5), (55, -65), (39, -75.5), (18, -87), (-46, -80.4), (-54.5, -65.5),
             (-72, -76), (-84, -90)]
    slab(m, edge+inner, -3.2, 3.6, STONE, pavers("9aa4a9"))
    w = m.wall(edge[0], edge[1])
    n = 20
    for i in range(n):
        s = w.length*(i+.5)/n
        if m.detail:
            w.arch(s, -1.9, 4.1, 4, TRIM, .05, 5)
            w.arch(s, -1.9, 3.5, 3.7, "4d4a45", .12, 5)
        else:
            w.panel(s, -1.9, 3.5, 3.1, "4d4a45", .1)
    for a, b in zip(edge[:-1], edge[1:-1]):
        v = m.wall(a, b)
        v.box(v.length/2, 3.6, v.length, .4, .9, STONE, top=TRIM)
    for i in range(7):
        m.light(-76+i*16, -94, 7, 6, "ffcb8c", True)
        if m.detail:
            m.beam((-76+i*16, -94, 3.6), (-76+i*16, -94, 7), .1, STEEL, 3)


def mast(m, x, y, fx, fy, base, top, bottom):
    """A four-legged lattice mast and its floodlight rack, facing (fx, fy)."""
    d = hypot(fx, fy)
    fx, fy = fx/d, fy/d
    sx, sy = -fy, fx

    def at(s, f, z):
        return x+s*sx+f*fx, y+s*sy+f*fy, z
    legs = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
    for s, f in legs:
        m.beam(at(s*1.05, f*1.05, base), at(s*1.05, f*1.05, top-1), .17, STEEL, 4 if m.detail else 3)
    n = 9 if m.detail else 6
    for i in range(n):
        a, b = base+(top-1-base)*i/n, base+(top-1-base)*(i+1)/n
        for (s, f), (u, g) in edges(legs):
            if i % 2:
                (s, f), (u, g) = (u, g), (s, f)
            m.wire(at(s*1.05, f*1.05, a), at(u*1.05, g*1.05, b), .1, STEEL)
            if m.detail:
                m.wire(at(s*1.05, f*1.05, b), at(u*1.05, g*1.05, b), .08, STEEL)
    a = atan2(fy, fx)-pi/2
    # Open rack: frame bars and separate lamps.
    for z in (bottom, top-.3):
        m.box(*at(0, 2.2, z), 7.8, .5, .3, STEEL, a)
    for s in (-3.75, 0, 3.75):
        m.wire(at(s, 2.2, bottom), at(s, 2.2, top-.1), .13, STEEL)
    for s in (-1.05, 1.05):
        for z in (bottom+1, top-1.4):
            m.wire(at(s, 1, z), at(s, 2.2, z), .14, STEEL)
    rows, columns = (6, 5) if m.detail else (4, 3)
    dz, ds = (top-bottom-.6)/rows, 7.4/columns
    for i in range(rows):
        for j in range(columns):
            s, z = (j-(columns-1)/2)*ds, bottom+.35+dz*(i+.14)
            q = [at(s+ds*.34, 2.55, z), at(s-ds*.34, 2.55, z),
                 at(s-ds*.34, 2.75, z+dz*.68), at(s+ds*.34, 2.75, z+dz*.68)]
            m.quad(*q[::-1], lit("fff0d2"))
            if m.detail:
                m.quad(*q, metal("46525e"))


def flags(m):
    # Three survey peaks beside the bullpen, 30 to 34 m.
    for x, y, h, tint in ((85.6, -46.6, 30, "d3a62c"), (88.4, -40.6, 34, "b23a43"), (90.6, -36.8, 31, "2d4b79")):
        m.beam((x, y, 2), (x, y, h), .16, metal("e2e4e2"), 4, .09)
        q = [(x, y, h-2.6), (x+3.7, y-1, h-2.8), (x+3.7, y-1, h-.4), (x, y, h-.2)]
        m.quad(*q, tint)
        m.quad(*q[::-1], tint)


def build(m):
    with m.drape():
        field(m)
    poles(m)
    bowl(m)
    outfield(m)
    buildings(m)
    towers(m)
    rotunda(m, -104.2, 83, 35, True)
    rotunda(m, 98.6, 38, 8, False)
    entry(m)
    scoreboard(m)
    riverfront(m)
    for x, y, fx, fy in ((-19.3, 95, 0, -1), (20, 95, 0, -1), (-101.2, -4, 1, -.1),
                         (-95, -42.6, .94, .34), (-71, -93, .7, .7)):
        mast(m, x, y, fx, fy, 9, 62.7, 52)
    for y in (10.4, -35):
        mast(m, 106.2, y, -1, 0, 9, 55.5, 44.5)
    flags(m)
    if m.detail:
        # Dugouts
        m.box(-20, 46.6, .3, 22, 2.8, 1.9, "2f4560", top="59697a")
        m.box(-46.3, -21, .3, 2.8, 20, 1.9, "2f4560", radians(12), top="59697a")
    # A 5 cm grid is finer than the survey and packs far better.
    snap = lambda p: tuple(round(c*20)/20 for c in p)
    m.faces[:] = [(snap(a), snap(b), snap(c), tint) for a, b, c, tint in m.faces]
    m.wires[:] = [(snap(a), snap(b), r, tint) for a, b, r, tint in m.wires]
