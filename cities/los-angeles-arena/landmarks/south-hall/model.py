"""South Hall of the Los Angeles Convention Center, 1993.

A lens-shaped exhibition hall on a raised loading deck, with a round glass
lobby tower at Pico and Figueroa. Metres east and north of 34.04, -118.27025.
Heights are above the entrance plaza, 71.5 m in the 2023 federal lidar.
"""
from math import cos, hypot, pi, radians, sin

from art import edges, glass, metal, standing_seam, warm

HX, HY, HR = 111.25, 39.89, 209.42       # least-squares fit to the west wall
CX, CY = 74.08, 29.12                    # centre of the lobby tower and canopy
ARC = (143.04, 250.3)                    # ends of the west wall, degrees


def polar(r, a, x=HX, y=HY):
    return x+r*cos(radians(a)), y+r*sin(radians(a))


def arc(r, a, b, n, x=HX, y=HY):
    return [polar(r, a+(b-a)*i/n, x, y) for i in range(n+1)]


SOUTH, NORTH = (40.7, -157.2), (-56.1, 165.8)
STREET = [SOUTH, (81, -84), (77.5, -76), (88, -56.5), (68.5, 9.7)]
NOTCH = arc(19, 254.7, 137.6, 8, 73.5, 28)
PICO = [(59.5, 40.8), (40.5, 105), (19, 125.3), NORTH]
DOCK = 254.0                             # radius of the loading deck edge
PODIUM_E = [(24.5, -202.5), (103.5, -58), (92, -50)]
PODIUM_N = [(60, 116), (36, 126.5), (30, 137.6), (-88, 200)]


def outline(n=36):
    return STREET+NOTCH[1:-1]+PICO+arc(HR, *ARC, n)[1:-1]


def podium(n=36):
    return PODIUM_E+[(68.5, 9.7), (59.5, 40.8), (40.5, 105)]+PODIUM_N+[(-104, 174.5)]+arc(DOCK, 160, 248.6, n)


PLACE = dict(
    name="Los Angeles Convention Center South Hall",
    at=[-118.27025, 34.04],
    angle=0,
    group="attraction",
    view=[60, 12, 12, 17.35, 60, -112],
    detail=150,
    replace=[podium(18), [(92, -50), (106.9, -45.5), (121.5, -20), (113.5, 5), *arc(66, -29, 38, 8, CX, CY),
                          (126, 73), (114.5, 82), (82, 100.5), (60, 115.8), (40.5, 105), (59.5, 40.8), (68.5, 9.7)]],
)

ROOF, DECK = 24.0, 5.3
WHITE = "e4e8e7"
JOINT = "a3adaf"
FRAME = "f2f4f2"
MEMBRANE = "e6e5e1"
CONCRETE = "bcb7ab"
PAVING = "aeaaa0"
VOID = "2c3033"
TEAL = standing_seam("4f9c94")
TEAL_TRIM = "2f8078"
PANE = glass("3f7f88")
PANE2 = glass("376f7c")
SKYLIGHT = glass("6fa3a4")
DARK = glass("2c4a54")
SOLAR = metal("3f4a5a")
UNIT = "c3c5c2"
LAMP = warm("6f9490")


def skin(m, a, b, z0, z1, tint=WHITE, pitch=2.08, line=JOINT):
    """Flat metal panels with an even square joint grid."""
    w = m.wall(a, b)
    w.panel(w.length/2, z0, w.length, z1-z0, tint, 0)
    if m.detail and w.length > 3:
        n, k = max(1, round(w.length/pitch)), max(1, round((z1-z0)/pitch))
        for i in range(1, n):
            m.wire(w.pt(w.length*i/n, z0, .04), w.pt(w.length*i/n, z1, .04), .035, line)
        for j in range(1, k):
            z = z0+(z1-z0)*j/k
            m.wire(w.pt(0, z, .04), w.pt(w.length, z, .04), .035, line)
    return w


def occupied(i, j, seed):
    """A fixed scatter of lit bays, the same at both levels of detail."""
    h = (i*374761+j*668265+seed*982451+91) & 0xffffff
    h = ((h ^ (h >> 9))*48271) & 0xffffff
    return (h ^ (h >> 11)) % 100 < 11


def glazed(m, a, b, z0, z1, seed=0, tint=PANE, bays=0, floors=0):
    """Reflective glass in a white square frame, with a few lit rooms."""
    w = m.wall(a, b)
    w.panel(w.length/2, z0, w.length, z1-z0, tint, 0)
    bays, floors = bays or max(1, round(w.length/2.8)), floors or max(1, round((z1-z0)/2.8))
    s, h = w.length/bays, (z1-z0)/floors
    for i in range(bays):
        for j in range(floors):
            if occupied(i, j, seed):
                w.panel((i+.5)*s, z0+j*h+.2, s-.3, h-.4, LAMP, .05)
    step = 1 if m.detail else 2
    for i in range(0, bays+1, step):
        m.wire(w.pt(s*i, z0, .09), w.pt(s*i, z1, .09), .07, FRAME)
    for j in range(0, floors+1, step):
        m.wire(w.pt(0, z0+h*j, .09), w.pt(w.length, z0+h*j, .09), .07, FRAME)
    if m.detail:                         # the finer secondary grid
        for i in range(bays):
            m.wire(w.pt(s*(i+.5), z0, .07), w.pt(s*(i+.5), z1, .07), .025, "c9d6d5")
        for j in range(floors):
            m.wire(w.pt(0, z0+h*(j+.5), .07), w.pt(w.length, z0+h*(j+.5), .07), .025, "c9d6d5")
    return w


def parapet(m, a, b, z, h=.35, width=.5, tint=WHITE):
    w = m.wall(a, b)
    w.box(w.length/2, z, w.length, width, h, tint, -width/2)


def hall(m):
    n = 36 if m.detail else 18
    m.cap(outline(n), ROOF, MEMBRANE)
    flat = STREET+NOTCH[1:-1]+PICO
    for a, b in zip(flat, flat[1:]):
        long = hypot(b[0]-a[0], b[1]-a[1])
        skin(m, a, b, DECK, ROOF, pitch=2.08 if long > 15 else 2.5)
        if long > 15:
            parapet(m, a, b, ROOF)
    west = arc(HR, *ARC, n)
    for a, b in zip(west, west[1:]):     # teal coping over the dock side
        w = m.wall(a, b)
        w.panel(w.length/2, 4, w.length, 18.6, WHITE, 0)
        w.panel(w.length/2, 22.6, w.length, 1.4, TEAL_TRIM, 0)
        w.box(w.length/2, ROOF, w.length, .7, .35, TEAL_TRIM, -.35)
        if m.detail:
            for z in (17.8, 20.2):
                m.wire(w.pt(0, z, .05), w.pt(w.length, z, .05), .04, JOINT)
            m.wire(w.pt(0, 16, .05), w.pt(0, 22.6, .05), .04, JOINT)
    # Glazed corner bays that fill the two clipped angles of the lens.
    for ring in ([(77.5, -76), (81, -84), (95, -58.5), (88, -56.5)],
                 [(19, 125.3), (40.5, 105), (41, 113.3)]):
        m.prism(ring, DECK, 17.7, WHITE, cap=MEMBRANE)
    glazed(m, (81.2, -84), (95.1, -58.5), 8, 16.6, 3)
    glazed(m, (41, 113.5), (19.2, 125.4), 8, 16.6, 4)


SX, SY = -10.0, 40.0                     # a point on the roof spine
S, E = (.274, -.9617), (.9617, .274)


def spine(u, v):
    return SX+u*E[0]+v*S[0], SY+u*E[1]+v*S[1]


def fits(x, y):
    return (hypot(x-HX, y-HY) < HR-7 and x < 41.9+.55*(y+155)-7
            and y < 149.2-.54*(x+25.3)-7)


# Mechanical units located from raised lidar returns, in metres.
UNITS = [
    (37, -151, 4), (25.5, -146, 4), (33, -140, 3), (43, -140, 3.4), (41, -135, 4), (25, -140, 3),
    (-39, -91.5, 4.4), (-45.5, -92, 4), (-48, -82.4, 3.4), (-42.2, -80, 3), (-57.2, -78, 3.4),
    (-62.5, -70.7, 3.4), (-52, -69.8, 3.4), (-45.9, -68, 3.4), (-54, -63, 4.4), (-49.6, -55, 4.4),
    (-57, -53, 3.2), (-51.7, -48.2, 3.4), (76.8, -60.3, 3.4), (82.2, -55.9, 3.4), (75.3, -54.6, 3.4),
    (80.3, -49.1, 3.4), (72.4, -45.7, 3.2), (78.6, -43.8, 3.2), (70.4, -38.8, 4.4), (77.2, -38.8, 3.2),
    (67.2, -27.9, 3), (71.5, -19.4, 4.4), (64.5, -18.2, 4.4), (62, -10.3, 3), (68, -5.9, 4), (64.7, 3.2, 4.4),
    (58.9, .2, 3), (56.4, 8.7, 3.4), (-73.5, 25.2, 3.2), (-80.6, 26.4, 3.2), (-75.5, 32.3, 4.4),
    (-83.5, 36.4, 4.2), (48, 36.7, 3.2), (-85.6, 43.3, 3.2), (52, 45.8, 4.4), (-79.3, 45, 3.2),
    (45, 47, 4), (43, 54, 3), (-89.3, 56, 3.4), (-83, 57.3, 3.4), (48, 60.5, 3), (40.2, 63.5, 4.4),
    (-90.6, 65.8, 4), (-84.6, 68.9, 4.4), (45.5, 68.3, 4.4), (37.3, 73.5, 3), (43.6, 76.5, 3), (34.6, 82.3, 3.4),
    (39.6, 87.5, 3.4), (32.4, 89.8, 4.4), (38.2, 92.7, 3.4), (36, 98, 3.4), (29.4, 99.8, 3.4), (33, 105, 3.4),
    (27, 108.5, 3.4), (-58.7, 143.9, 4), (-51, 146.2, 4), (-44.2, 150, 4.6), (-58, 151, 4.6), (-42, 154.6, 3.4),
    (-52.5, 157.8, 4)]


def roof(m):
    turn = -radians(74.1)
    for i, (x, y, s) in enumerate(UNITS):
        if m.detail or i % 2 == 0:
            m.box(x, y, ROOF, s, s*.85, 1.05, UNIT, turn, bottom=False)
    a, b = spine(0, -118), spine(0, 176)
    w = m.wall(a, b)
    w.box(w.length/2, ROOF, w.length, 2.4, .45, "d3d3cf")
    for i in range(14):                  # solar fields either side of the spine
        v = -74+17*i
        for side in (-1, 1):
            if side < 0 and i == 0:
                continue
            rows = 4 if m.detail else 1
            for k in range(rows):
                d = 13.6/rows
                v0, v1 = v+k*d, v+(k+1)*d-(.7 if m.detail else 0)
                far = 47.5
                while far > 8 and not all(fits(*spine(side*far, q)) for q in (v0, v1)):
                    far -= 1.5
                lo, hi = sorted((side*3.6, side*far))
                p = [spine(lo, v1), spine(hi, v1), spine(hi, v0), spine(lo, v0)]
                m.quad(*[(*q, ROOF+.35) for q in p], SOLAR)


def arcade(m, a, b, bay=9.0):
    """Concrete parking edge: open bays under a plain deck beam."""
    w = m.wall(a, b)
    s = w.length/2
    w.panel(s, -.6, w.length, 4, VOID, 0)
    w.panel(s, 3.4, w.length, 2.9, CONCRETE, 0)
    m.quad(w.pt(0, 6.3), w.pt(w.length, 6.3), w.pt(w.length, 6.3, -.45), w.pt(0, 6.3, -.45), CONCRETE)
    m.quad(w.pt(w.length, DECK, -.45), w.pt(0, DECK, -.45), w.pt(0, 6.3, -.45), w.pt(w.length, 6.3, -.45), CONCRETE)
    n = max(1, round(w.length/bay))
    if m.detail:
        for i in range(n):
            x, y = w.xy(w.length*(i+.5)/n, .12)
            m.box(x, y, -.6, 1.1, .5, 4, CONCRETE, w.angle, top=False, bottom=False)
        m.wire(w.pt(0, 4.6, .04), w.pt(w.length, 4.6, .04), .04, "908b80")
    else:
        for i in range(0, n, 2):
            w.panel(w.length*(i+.5)/n, -.6, 1.6, 4, CONCRETE, .1)


def deck(m):
    n = 24 if m.detail else 12
    m.cap(podium(n), DECK, PAVING)
    arcade(m, PODIUM_E[0], PODIUM_E[1])
    skin(m, PODIUM_E[1], PODIUM_E[2], -.6, DECK, CONCRETE, 4)
    for a, b in zip(PODIUM_N, PODIUM_N[1:]):
        arcade(m, a, b)
    west = [PODIUM_N[-1], (-104, 174.5)]+arc(DOCK, 160, 248.6, n)+[PODIUM_E[0]]
    for a, b in zip(west, west[1:]):
        arcade(m, a, b, 14)
    # The truck dock: a long shed roof with glass between solid bays.
    n = 40 if m.detail else 20
    lo, hi = arc(218.7, 155, 237.5, n), arc(HR, 155, 237.5, n)
    for i, (a, b, c, d) in enumerate(zip(lo, lo[1:], hi[1:], hi)):
        m.quad((*a, 11.1), (*b, 11.1), (*c, 16), (*d, 16), PANE2)
        w = m.wall(a, b)
        w.panel(w.length/2, 4, w.length, 7.1, WHITE, 0)
        w.panel(w.length/2, DECK, w.length-1.8, 4, VOID if i % 7 else warm("8d8570"), .05)
        if m.detail:
            m.wire((*a, 11.15), (*d, 16.05), .16, FRAME)
            m.quad(w.pt(0, 9.7, 1.6), w.pt(w.length, 9.7, 1.6), w.pt(w.length, 9.9), w.pt(0, 9.9), CONCRETE)
            w.panel(w.length/2, 9.3, w.length, .4, CONCRETE, 1.6)
    for p, q in ((lo[0], hi[0]), (hi[-1], lo[-1])):
        a, b = (q, p) if p == lo[0] else (q, p)
        za, zb = (16, 11.1) if p == lo[0] else (11.1, 16)
        m.quad((*a, 4), (*b, 4), (*b, zb), (*a, za), WHITE)
    # Dock office at the ramp.
    ring = [(-101, 154), (-73.3, 138.9), (-56.3, 167.5), (-84.5, 184.5)]
    m.prism(ring, DECK, 11.9, WHITE, cap=MEMBRANE)
    if m.detail:
        for p, q in edges(ring):
            w = m.wall(p, q)
            w.panel(w.length/2, 8.6, w.length*.8, 1.6, DARK, .06)
        for i in range(9):               # trucks backed to the dock
            t = 205+i*1.75
            x, y = polar(226.5, t)
            m.box(x, y, DECK+1, 12.5, 2.6, 2.9, "d9d9d5", radians(t))


L0, D, N = (72.5, 15.0), (.2676, -.9635), (.9635, .2676)


def vault_at(u, v):
    return L0[0]+u*N[0]+v*D[0], L0[1]+u*N[1]+v*D[1]


def vault(m, v0, v1, end=False):
    """Barrel-roofed concourse with one side continued as sloping glass."""
    k = 8 if m.detail else 6
    crown = [(6.45-6.3*cos(pi*i/k), 20.6+3.5*sin(pi*i/k)) for i in range(k+1)]
    prof = [(.15, 11.5)]+crown+[(19.3, 11.7)]
    for i, ((u, z), (s, t)) in enumerate(zip(prof, prof[1:])):
        tint = PANE if i == 0 else PANE2 if i == len(prof)-2 else TEAL
        m.quad((*vault_at(u, v1), z), (*vault_at(s, v1), t), (*vault_at(s, v0), t), (*vault_at(u, v0), z), tint)
    n = round((v1-v0)/3)
    (u, z), (s, t) = prof[-2:]
    for i in range(0, n+1, 1 if m.detail else 3):    # mullions on the slope
        v = v0+(v1-v0)*i/n
        m.wire((*vault_at(u+.1, v), z+.1), (*vault_at(s+.1, v), t+.1), .06, FRAME)
        if i % 5 == 2 and i < n:
            q = v+(v1-v0)/n
            pts = [(u+(s-u)*f+.12, z+(t-z)*f+.12) for f in (.35, .65)]
            (a, c), (b, d) = pts
            m.quad((*vault_at(a, q), c), (*vault_at(b, q), d), (*vault_at(b, v), d), (*vault_at(a, v), c), LAMP)
    if m.detail:
        for f in (.25, .5, .75):
            p = (u+(s-u)*f+.1, z+(t-z)*f+.1)
            m.wire((*vault_at(p[0], v0), p[1]), (*vault_at(p[0], v1), p[1]), .05, FRAME)
    a, b = vault_at(6.45, v0), vault_at(6.45, v1)
    w = m.wall(a, b)
    w.box(w.length/2, 24, w.length, .7, .8, DARK)
    if not end:
        return
    # South gable: a full-height glass arch in a white rim.
    face = [(.15, 0)]+crown+[(19.3, 11.7), (13, 11.7), (13, 0)]
    mid = (6.45, 11.7)
    for (a, z), (b, t) in zip(face, face[1:]):
        m.tri((*vault_at(mid[0], v1), mid[1]), (*vault_at(b, v1), t), (*vault_at(a, v1), z), PANE)
    m.tri((*vault_at(mid[0], v1), mid[1]), (*vault_at(.15, v1), 0), (*vault_at(13, v1), 0), PANE)
    v = v1+.12
    rim = [(.15, 5)]+crown+[(19.3, 11.7)]
    for (a, z), (b, t) in zip(rim, rim[1:]):
        m.beam((*vault_at(a, v), z), (*vault_at(b, v), t), .4, FRAME, 4)
    for i in range(1, 6):
        u = 12.8*i/6
        top = 20.6+3.5*max(0, 1-((u-6.45)/6.3)**2)**.5
        m.wire((*vault_at(u, v), 0), (*vault_at(u, v), top), .08, FRAME)
    for z in range(3, 23, 2 if m.detail else 4):
        m.wire((*vault_at(.2, v), z), (*vault_at(12.7 if z > 19 else 12.9, v), z), .07, FRAME)
    for i, z in ((1, 7), (4, 13), (2, 17)):
        a, b = 12.8*i/6+.2, 12.8*(i+1)/6-.2
        m.quad((*vault_at(a, v), z+.2), (*vault_at(b, v), z+.2), (*vault_at(b, v), z+1.8), (*vault_at(a, v), z+1.8), LAMP)
    for a, b in ((.6, 5.9), (6.9, 12.4)):   # doors in teal frames
        m.quad((*vault_at(a, v), 0), (*vault_at(b, v), 0), (*vault_at(b, v), 4), (*vault_at(a, v), 4), TEAL_TRIM)
        v2 = v+.06
        m.quad((*vault_at(a+.4, v2), 0), (*vault_at(b-.4, v2), 0), (*vault_at(b-.4, v2), 3.4), (*vault_at(a+.4, v2), 3.4),
               warm("8fa79a") if a < 1 else DARK)


def link(m):
    """Lower roofs around the tower, the courtyard and the curved gallery."""
    south = [(68.5, 9.7), (72.4, 15), vault_at(0, 63), (86.4, -51.1)]
    m.prism(south, DECK, 17.7, WHITE, cap=MEMBRANE)
    # Round stair bay between the hall and the vault.
    x, y = 90.4, -50.5
    m.column(x, y, 0, 3.4, 6.6, CONCRETE, 14, cap=False)
    m.column(x, y, 6.6, 5.2, 9.2, WHITE, 16 if m.detail else 10, cap=MEMBRANE)
    m.column(x, y, 10, 5.27, 3.4, PANE, 16 if m.detail else 10, cap=False)
    # Low wing on Figueroa.
    wing = [vault_at(12.9, 65), (107, -45), (121.5, -20), (116, -20), (106.5, 8), (88, 18), (72.6, 14.8)]
    m.cap(wing, 11.6, MEMBRANE)
    for a, b in zip(wing[:5], wing[1:5]):
        skin(m, a, b, 0, 11.6)
    porch = [(116, -20.2), (121.4, -20.2), (113.5, 5), (107, 7.5)]
    m.prism(porch, 0, 5.6, WHITE, cap=MEMBRANE)
    if m.detail:
        for t in (.2, .4, .6, .8):
            w = m.wall(porch[1], porch[2])
            w.panel(w.length*t, .1, 3.6, 3.6, DARK, .06)
    vault(m, -2, 65.4, True)
    vault(m, -46.5, -24)
    k = [(.15, 11.6), (.15, 20.6), (3.3, 23.6), (6.45, 24.1), (9.6, 23.6), (12.75, 20.6), (19.3, 11.7)]
    for (a, z), (b, t) in zip(k, k[1:]):
        m.tri((*vault_at(6.45, -46.5), 11.6), (*vault_at(a, -46.5), z), (*vault_at(b, -46.5), t), PANE)
    # Flat roof that joins the hall to the footbridge over Pico.
    n = 14 if m.detail else 7
    rim = arc(61.4, 112.6, 60.5, n, CX, CY)
    court = [(64.3, 45), (58.1, 68.1)]
    roof_n = [(59.5, 40.8)]+court+rim+[(114.5, 82), (82, 100.5), (80.5, 106.5), (61, 116), (41, 113.3), (40.5, 105)]
    m.cap(roof_n, 17.7, MEMBRANE)
    skin(m, *court, 9, 17.7)
    glazed(m, (82, 100.5), (80.5, 106.5), 0, 17.7, 5)
    glazed(m, (114.5, 82), (82, 100.5), 5, 17.7, 6)
    glazed(m, (80.5, 106.5), (61, 116), 5, 17.7, 7)
    skin(m, (61, 116), (41, 113.3), DECK, 17.7)
    for a, b in (((114.5, 82), (82, 100.5)), ((82, 100.5), (80.5, 106.5)), ((80.5, 106.5), (61, 116))):
        w = m.wall(a, b)
        w.panel(w.length/2, -.4, w.length, 5.6, VOID, -.1)
        k = max(1, round(w.length/7))
        for i in range(k):
            x, y = w.xy(w.length*(i+.5)/k, -.05)
            m.box(x, y, -.4, 1.1, .5, 5.4, CONCRETE, w.angle, top=False, bottom=False)
    parapet(m, (61, 116), (41, 113.3), 17.7, 3.4, .6)     # end screen
    # Courtyard terrace.
    m.cap([(64.3, 45), (82, 45), (95.8, 67)]+arc(42.6, 60.5, 112, 6, CX, CY)+[(58.1, 68.1)], 11.6, PAVING)
    # Curved gallery with a teal metal roof that climbs outward.
    inner, outer = arc(42.6, 112.4, 60.5, n, CX, CY), rim
    for i, (a, b, c, d) in enumerate(zip(inner, inner[1:], outer[1:], outer)):
        m.quad((*a, 17.9), (*d, 24.1), (*c, 24.1), (*b, 17.9), TEAL)
        m.quad((*b, 11.6), (*a, 11.6), (*a, 17.9), (*b, 17.9), PANE)
        m.quad((*d, 17.7), (*c, 17.7), (*c, 24.1), (*d, 24.1), PANE2)
        m.wire((*d, 24.15), (*c, 24.15), .22, FRAME)
        m.wire((*a, 17.95), (*b, 17.95), .18, FRAME)
        if i % 4 == 1:
            m.quad(*[(x, y, z) for (x, y), z in ((polar(42.5, 112.4-51.9*(i+.8)/n, CX, CY), 12.4), (polar(42.5, 112.4-51.9*(i+.2)/n, CX, CY), 12.4),
                                                (polar(42.5, 112.4-51.9*(i+.2)/n, CX, CY), 15.4), (polar(42.5, 112.4-51.9*(i+.8)/n, CX, CY), 15.4))], LAMP)
        if m.detail:
            m.wire((*a, 17.95), (*d, 24.15), .06, TEAL_TRIM)
            m.wire((*c, 17.7), (*c, 24.1), .06, FRAME)
    for a, d in ((inner[0], outer[0]), (outer[-1], inner[-1])):
        za, zd = (17.9, 24.1) if a == inner[0] else (24.1, 17.9)
        m.quad((*d, 11.6), (*a, 11.6), (*a, za), (*d, zd), WHITE)


def corner(m):
    """White entry block beside the lobby, with a round glass stair."""
    a, b = polar(54, 60.5, CX, CY), polar(54, 39, CX, CY)
    c, d = polar(62, 39, CX, CY), polar(62, 60.5, CX, CY)
    e, f = (126, 73), (114.5, 82)
    m.quad((*a, 12), (*b, 12), (*c, 17.7), (*d, 17.7), SKYLIGHT)
    m.cap([d, c, e, f], 17.72, MEMBRANE)
    skin(m, b, c, 0, 12)
    m.tri((*b, 12), (*c, 12), (*c, 17.7), WHITE)
    skin(m, c, e, 0, 17.7)
    glazed(m, e, f, 4.5, 17.7, 8)
    w = m.wall(e, f)
    w.panel(w.length/2, 0, w.length, 4.5, TEAL_TRIM, 0)
    x, y = 122.6, 67.6
    m.column(x, y, 0, 3, 17.2, PANE, 12 if m.detail else 8, cap=MEMBRANE)
    for z in range(2, 18, 2 if m.detail else 5):
        ring = [(x+3.08*cos(pi*i/6), y+3.08*sin(pi*i/6)) for i in range(12)]
        if m.detail:
            for p, q in edges(ring):
                m.wire((*p, z), (*q, z), .06, FRAME)
        else:
            m.wire((*ring[8], z), (*ring[0], z), .06, FRAME)
    if m.detail:
        for t in (.25, .5, .75):
            p = [along2(a, b, t), along2(d, c, t)]
            m.wire((*p[0], 12.1), (*p[1], 17.8), .07, FRAME)


def along2(a, b, t):
    return a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t


SECTOR = (-27.8, 61.9)
U, V = (.959, .283), (-.283, .959)       # axes of the square core


def core(u, v):
    return 66+u*U[0]+v*V[0], 13.1+u*U[1]+v*V[1]


def tower(m):
    n = 10
    face = arc(35.7, *SECTOR, n, CX, CY)
    top, box = 49.5, 42.8
    pinch0, pinch1 = (88.8, 20.3), (81.9, 45)
    # Main reflective face, ten straight facets.
    for i, (a, b) in enumerate(zip(face, face[1:])):
        glazed(m, a, b, 17.8, top, i, PANE if i % 4 != 2 else PANE2, 2, 11)
    glazed(m, pinch0, face[0], 11.6, top, 21, PANE2, 6, 13)
    glazed(m, face[-1], pinch1, 11.6, top, 22, PANE2, 6, 13)
    ring = [core(8, 6), core(22.8, 6), pinch0]+face+[pinch1, core(22.8, 21.5), core(8, 21.5)]
    m.cap(ring, 48.3, MEMBRANE)
    for a, b in edges(ring):             # inside of the parapet and its rail
        m.quad((*b, 48.3), (*a, 48.3), (*a, top), (*b, top), WHITE)
        m.wire((*a, top+.05), (*b, top+.05), .14, FRAME)
        if m.detail:
            m.wire((*a, top+.9), (*b, top+.9), .04, FRAME)
            m.wire((*a, top), (*a, top+.9), .04, FRAME)
    # Square core with a lower shoulder.
    sq = [core(0, 0), pinch0, pinch1, core(0, 25.9)]
    m.cap(sq, box, MEMBRANE)
    glazed(m, sq[0], sq[1], 11.6, box, 23, PANE, 9, 11)
    glazed(m, sq[2], sq[3], 11.6, box, 24, PANE, 9, 11)
    glazed(m, sq[3], sq[0], 17.7, box, 25, PANE, 9, 9)
    for a, b in ((ring[-1], ring[0]), (ring[0], ring[1]), (ring[-2], ring[-1])):
        glazed(m, a, b, box, top, 26, PANE2, floors=2)
    x, y = core(12.5, 13.7)
    m.box(x, y, 48.3, 7.5, 11, 1.6, "cfd2cf", radians(16.4), bottom=False)
    for i in range(3):
        for j in range(2):
            x, y = core(10.7+3.6*j, 10.2+3.5*i)
            m.column(x, y, 49.9, 1.2, .55, UNIT, 10 if m.detail else 6)
    # Skylight arc set into the tower roof.
    for i in range(1, n-1):
        t = [SECTOR[0]+89.7*(i+k)/n for k in (.08, .92)]
        q = [polar(r, a, CX, CY) for r, a in ((25, t[0]), (31.5, t[0]), (31.5, t[1]), (25, t[1]))]
        m.quad((*q[0], 48.9), (*q[1], 48.6), (*q[2], 48.6), (*q[3], 48.9), DARK)
    # Low drum in the notch of the hall.
    m.prism(arc(18.8, 112, 262, 14 if m.detail else 9, 73.5, 28), 11.6, 17.9, WHITE, cap=MEMBRANE)


CAN = (-29.0, 38.6)


def lobby(m):
    n, end = 10, SECTOR
    steps = [end[0]+(end[1]-end[0])*i/n for i in range(n+1)]

    def at(r, t):
        return polar(r, t, CX, CY)
    # Terrace and white space truss around the foot of the tower.
    for t, s in zip(steps, steps[1:]):
        a, b, c, d = at(35.6, t), at(43.9, t), at(43.9, s), at(35.6, s)
        m.quad((*a, 17.75), (*b, 17.75), (*c, 17.75), (*d, 17.75), MEMBRANE)
        lo, hi, r = 18.1, 23.5, .27
        k = 4 if m.detail else 3
        for z in (lo, hi):
            m.beam((*b, z), (*c, z), r, FRAME, k)
        m.beam((*b, 17.7), (*b, hi), r, FRAME, k)
        mid = along2(b, c, .5)
        m.beam((*mid, lo), (*mid, hi), r*.7, FRAME, 3)
        for p, q in ((b, mid), (c, mid)):
            m.beam((*p, lo if p == b else hi), (*q, hi if p == b else lo), r*.7, FRAME, 3)
            if m.detail:
                m.beam((*p, hi if p == b else lo), (*q, lo if p == b else hi), r*.7, FRAME, 3)
    m.beam((*at(43.9, steps[-1]), 17.7), (*at(43.9, steps[-1]), 23.5), .27, FRAME, 4)
    # Sloping glass skirt. It stops short beside the entry block.
    k = 7
    sweep = [CAN[0]+(CAN[1]-CAN[0])*i/k for i in range(k+1)]
    for i, (t, s) in enumerate(zip(sweep, sweep[1:])):
        a, b, c, d = at(44.2, t), at(60.4, t), at(60.4, s), at(44.2, s)
        m.quad((*a, 17.6), (*b, 6.8), (*c, 6.8), (*d, 17.6), SKYLIGHT)
        skirt(m, a, b, c, d, 17.6, 6.8, i)
        # Butterfly canopy beyond the gutter, solid metal on a white tube frame.
        e, f = at(67.8, t), at(67.8, s)
        m.quad((*b, 6.6), (*e, 9.5), (*f, 9.5), (*c, 6.6), TEAL)
        m.quad((*c, 6.3), (*f, 9.2), (*e, 9.2), (*b, 6.3), "8f9693")
        m.quad((*e, 9.2), (*f, 9.2), (*f, 9.6), (*e, 9.6), FRAME)
        p, q = at(66, t), at(66, s)
        m.beam((*p, 5.4), (*q, 5.4), .2, FRAME, 4 if m.detail else 3)
        mid = along2(e, f, .5)
        m.beam((*p, 5.4), (*mid, 9.2), .2, FRAME, 4 if m.detail else 3)
        m.beam((*q, 5.4), (*mid, 9.2), .2, FRAME, 4 if m.detail else 3)
        # Recessed entrance glass with teal frames.
        g, h = at(57, t), at(57, s)
        w = m.wall(g, h)
        w.panel(w.length/2, 0, w.length, 7.6, TEAL_TRIM, 0)
        for j in range(4):
            u = w.length*(j+.5)/4
            w.panel(u, .1, w.length/4-.4, 2.9, warm("9db3a2") if (i*3+j) % 3 == 0 else DARK, .05)
            w.panel(u, 3.3, w.length/4-.4, 3, warm("9db3a2") if (i+j*2) % 5 == 0 else DARK, .05)
        if i % 2:
            m.light(*at(62, (t+s)/2), 4.6, 12, "ffdcae")
        if m.detail:                     # joists under the canopy
            for j in range(1, 4):
                u = t+(s-t)*j/4
                m.beam((*at(60.6, u), 6.15), (*at(67.5, u), 9.05), .1, FRAME, 3)
    for t in sweep:
        m.column(*at(66, t), 0, .72, 5.3, CONCRETE, 10 if m.detail else 6)
        if m.detail:
            m.column(*at(60.4, t), 0, .6, 6.4, CONCRETE, 8, cap=False)
        m.beam((*at(66, t), 5.4), (*at(67.8, t), 9.3), .2, FRAME, 3)
    # Upper part of the skirt between the lobby and the gallery.
    k = 2
    for i in range(k):
        t, s = (CAN[1]+(60.5-CAN[1])*(i+j)/k for j in (0, 1))
        a, b, c, d = at(44.2, t), at(54, t), at(54, s), at(44.2, s)
        m.quad((*a, 17.6), (*b, 12), (*c, 12), (*d, 17.6), SKYLIGHT)
        skirt(m, a, b, c, d, 17.6, 12, 9+i)
    # Closing walls at both ends.
    t = CAN[0]
    a, b = at(35.7, t), at(43.9, t)
    c = at(60.4, t)
    m.quad((*a, 0), (*b, 0), (*b, 17.7), (*a, 17.7), WHITE)
    m.quad((*b, 0), (*c, 0), (*c, 6.7), (*b, 17.6), WHITE)
    m.beam((*b, 17.7), (*c, 6.9), .3, FRAME, 4)
    a, b = at(54, CAN[1]), at(60.4, CAN[1])
    m.tri((*a, 6.8), (*a, 11.3), (*b, 6.8), WHITE)


def skirt(m, a, b, c, d, z0, z1, seed):
    """Mullions and a few lit panes, raised just clear of the sloping glass."""
    def on(u, v, up=.1):
        p, q = along2(a, d, u), along2(b, c, u)
        return (*along2(p, q, v), z0+(z1-z0)*v+up)
    nu, nv = (6, 8) if m.detail else (2, 4)
    for i in range(nu+1):
        m.wire(on(i/nu, 0), on(i/nu, 1), .07, FRAME)
    for j in range(nv+1):
        m.wire(on(0, j/nv), on(1, j/nv), .06, FRAME)
    for i, j in ((seed*5 % 6, 1+seed*3 % 4), ((seed*seed+2) % 6, 5+seed % 3))[:1+seed % 2]:
        u, v = i/6, j/8
        m.quad(on(u+.02, v+.015, .07), on(u+.02, v+.11, .07), on(u+.145, v+.11, .07), on(u+.145, v+.015, .07), LAMP)


def build(m):
    hall(m)
    roof(m)
    deck(m)
    link(m)
    corner(m)
    tower(m)
    lobby(m)
