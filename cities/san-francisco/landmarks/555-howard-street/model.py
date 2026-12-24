"""555 Howard Street, the 1911 Kahn Building. Local metres. See source.json.

+X runs northeast along Howard Street and +Y northwest toward it. Heights are
survey elevations less GROUND. Howard is about two metres below Tehama.
"""
from art import glass, metal, window

GROUND = 8.0
HOWARD, TEHAMA = 6.95 - GROUND, 9.0 - GROUND
ROOF, COPING = 19.28 - GROUND, 20.05 - GROUND
BASE = HOWARD - 1.5
RING = [(-7.45, -25.08), (7.61, -25.03), (7.73, .99), (6.89, 25.35), (-7.67, 25.35)]

PLACE = dict(name="555 Howard Street", at=[-122.3968773, 37.7873876], angle=45,
             group="building", order=95, view=[0, 6, 5, 19.35, 56, 158], detail=54,
             replace=[[(-7.35, -24.9), (7.5, -24.9), (7.6, .99), (6.8, 25.2), (-7.55, 25.2)]])

GREY = "c3c6c3"
PILASTER = "cdd0cc"
WHITE = "e4e4df"
CONCRETE = "adaeaa"
MEMBRANE = "d8dad6"
GREEN = metal("4f8069")
FRAME = metal("dcdeda")
STEEL = metal("5d6566")
PLANT = metal("b9bdbb")
PANE = glass("4c626b")
ROOM = window("596a6e")
FROSTED = "b4bfbd"
DARK = "3c4143"


def howard(m):
    """Three bays, applied piers and a shaped parapet. s runs from northeast."""
    w = m.wall((6.89, 25.05), (-7.67, 25.05))
    g, L = HOWARD, w.length
    w.panel(L/2, BASE, L, ROOF-BASE, GREY, 0)
    bays = [(.65, 2.35), (3.0, 11.3), (11.95, 13.9)]
    low, high = (g+2.8, g+7.0), (g+8.6, g+11.5)
    for a, b in ((0, .65), (2.35, 3.0), (11.3, 11.95), (13.9, L)):
        w.box((a+b)/2, BASE, b-a, .34, ROOF-BASE, PILASTER, .17, False)
    for a, b in bays:
        for z0, z1 in ((BASE, low[0]), (low[1], high[0]), (high[1], ROOF)):
            w.box((a+b)/2, z0, b-a, .22, z1-z0, GREY, .11)
    # Parapet: raised tabs over the end bays, a shallow gable between them.
    line = [(0, 20.35), (.35, 20.7), (2.55, 20.7), (3.0, 20.3), (7.15, 21.0),
            (11.3, 20.3), (11.75, 20.7), (14.2, 20.7), (L, 20.35)]
    for (a, p), (b, q) in zip(line, line[1:]):
        p, q = p-GROUND, q-GROUND
        m.quad(w.pt(a, ROOF, .34), w.pt(b, ROOF, .34), w.pt(b, q, .34), w.pt(a, p, .34), PILASTER)
        m.quad(w.pt(b, ROOF, -.06), w.pt(a, ROOF, -.06), w.pt(a, p, -.06), w.pt(b, q, -.06), GREY)
        m.quad(w.pt(a, p, .34), w.pt(b, q, .34), w.pt(b, q, -.06), w.pt(a, p, -.06), FRAME)
    for s in (0, L):
        a, b = (-.06, .34) if s else (.34, -.06)
        if s: a, b = b, a
        m.quad(w.pt(s, ROOF, b), w.pt(s, ROOF, a), w.pt(s, 20.35-GROUND, a), w.pt(s, 20.35-GROUND, b), GREY)

    # Upper glazing keeps the same occupied rooms at both scales.
    a, b = bays[1]
    step = (b-a)/6
    h = high[1]-high[0]
    w.panel((a+b)/2, high[0], b-a, h, PANE, .03)
    for i in (1, 4):
        w.panel(a+(i+.5)*step, high[0]+.55, step*.86, h-1.2, ROOM, .06)
    for s0, s1 in (bays[0], bays[2]):
        w.panel((s0+s1)/2, high[0], s1-s0, h, PANE, .03)
    # Tall double-height main floor: frosted lights above and below clear glass.
    for s0, s1 in bays[:2]:
        c, d = (s0+s1)/2, s1-s0
        w.panel(c, low[0], d, .7, FROSTED, .03)
        w.panel(c, low[0]+.7, d, 1.95, PANE, .03)
        w.panel(c, low[0]+2.65, d, 1.55, FROSTED, .03)
    w.panel(a+3.5*step, low[0]+.8, step*.86, 1.75, ROOM, .06)
    # Stair bay has two smaller lights over the bracketed entrance hood.
    s0, s1 = bays[2]
    c = (s0+s1)/2
    w.panel(c, low[0], s1-s0, low[1]-low[0], GREY, .03)
    for z in (low[0]+.35, low[0]+2.45):
        w.panel(c, z, 1.45, 1.45, PANE, .07)
    w.box(c, g+2.62, 2.35, .75, .2, PILASTER, .58)
    w.panel(c, g+.05, 1.5, 2.25, DARK, .25)
    w.panel(1.5, g+.05, 1.2, 2.2, DARK, .25)
    if not m.detail:
        return
    # Sill course, mullions, transoms and street-level openings.
    w.box((a+b)/2, low[0]-.16, b-a, .12, .16, FRAME, .28)
    for z0, z1 in (low, high):
        for i in range(7):
            s = min(max(a+i*step, a+.05), b-.05)
            w.box(s, z0, .09, .09, z1-z0, FRAME, .12)
        for s0, s1 in bays[:2]:
            rails = (z0+.04, z0+.7, z0+2.65, z1-.12) if z0 == low[0] else (z0+.04, z0+.5, z1-.62, z1-.12)
            for z in rails:
                w.box((s0+s1)/2, z, s1-s0, .06, .08, FRAME, .14)
    s0, s1 = bays[2]
    for z in (high[0]+.04, high[0]+.5, high[1]-.62, high[1]-.12):
        w.box(c, z, s1-s0, .06, .08, FRAME, .14)
    for z in (low[0]+.35, low[0]+2.45):
        w.box(c, z-.1, 1.65, .16, .1, FRAME, .12)
    w.panel(a+.5*step, low[0]+2.85, .55, .7, DARK, .07)
    for i in range(3):
        w.panel(5.4+i*1.75, g+.35, .8, .95, STEEL, .25)
    for s in (c-.95, c+.95):
        w.box(s, g+2.2, .18, .42, .42, PILASTER, .43)
    w.panel(c, g+.15, .66, 1.75, PANE, .28)
    # Low relief on the two parapet tabs.
    for s in (1.45, 12.95):
        w.box(s, ROOF+.25, .8, .1, .75, GREY, .39)


def tehama(m):
    """White rear front. Eight narrow bays, stair tower at the southwest end."""
    w = m.wall(RING[0], RING[1])
    g, L = TEHAMA, w.length
    at = [(i+.5)*L/8 for i in range(8)]
    rows = (g+.9, g+4.1, g+7.35)
    openings = [(i, 2) for i in range(8)]+[(i, 1) for i in (0, 1, 2, 3, 6, 7)]+[(6, 0), (7, 0)]
    for i, r in openings:
        z, h = rows[r], (1.7, 2.1, 2.3)[r]
        blind = r == 2 and i > 4
        occupied = (i, r) in ((3, 2), (1, 1), (7, 1))
        w.panel(at[i], z, 1.15, h, "cfd3d0" if blind else ROOM if occupied else PANE, .04)
        if m.detail:
            w.box(at[i], z-.1, 1.35, .16, .1, WHITE, .06)
            for k in (1, 2):
                w.box(at[i], z+k*h/3, 1.15, .06, .06, STEEL, .07)
            if not blind:
                w.box(at[i], z, .06, .05, h, STEEL, .07)
    # Double-height glazed entry, vehicle opening and side door.
    c = (at[4]+at[5])/2
    w.panel(c, g+.1, 2.5, 6.1, PANE, .04)
    w.panel(at[2]+.2, g+.05, 2.3, 2.9, DARK, .04)
    w.panel(at[1]-.2, g+.05, 1.0, 2.5, DARK, .04)
    if not m.detail:
        return
    for s in (c-1.22, c-.42, c+.42, c+1.22):
        w.box(s, g+.1, .08, .1, 6.1, STEEL, .08)
    for z in (g+2.6, g+3.9, g+6.15):
        w.box(c, z, 2.5, .08, .1, STEEL, .09)
    w.box(at[2]-.95, g+.05, .16, .18, 2.9, GREEN, .1)
    # Fire escape landing and roof ladder.
    a, b, z = at[1]-.75, at[3]+.75, rows[2]-.3
    w.box((a+b)/2, z, b-a, 1.05, .09, FRAME, .56)
    for h in (.5, 1.0):
        m.rail([w.pt(a, z+h, .06), w.pt(a, z+h, 1.05), w.pt(b, z+h, 1.05), w.pt(b, z+h, .06)], .028, FRAME, 4)
    for i in range(10):
        m.beam(w.pt(a+i*(b-a)/9, z, 1.05), w.pt(a+i*(b-a)/9, z+1, 1.05), .022, FRAME, 3)
    for s in (a+.4, b-.4):
        m.beam(w.pt(s, z-1, .03), w.pt(s, z, .95), .035, FRAME, 4)
    s = (at[2]+at[3])/2
    for d in (-.22, .22):
        m.beam(w.pt(s+d, z, .3), w.pt(s+d, COPING+1, .3), .03, FRAME, 4)
    for i in range(12):
        m.beam(w.pt(s-.22, z+.35+i*.4, .3), w.pt(s+.22, z+.35+i*.4, .3), .02, FRAME, 3)


def rooftop(m):
    """Placement and heights follow lidar. Equipment identities are inferred."""
    z = ROOF
    def unit(x, y, w, d, h, tint=PLANT, top=None):
        m.box(x, y, z, w, d, h, tint, top=top, bottom=False)
    # Stair tower on the Tehama front.
    m.box(-5.84, -23.2, z, 3.4, 3.9, 2.5, WHITE, top=MEMBRANE, bottom=False)
    # Broad dark strip near Howard, then five parallel narrow skylights.
    unit(-.3, 9.7, 9.8, 2.2, .75, PLANT, glass("66747a"))
    for i in range(5):
        x = -1.75+2*i
        if x < 6.5:
            m.prism([(x-.5, -8.6), (x+.5, -8.6), (x+.5, -2.9), (x-.5, -2.9)], z, z+.95,
                    glass("71848a"), PLANT,
                    roof=[(x-.12, -8.6), (x+.12, -8.6), (x+.12, -2.9), (x-.12, -2.9)])
    unit(3.2, 7.1, 2.8, 1.7, 1.1)
    unit(4.7, 17.1, 1.8, 1.7, 1.2)
    unit(1.7, -11.7, 1.7, 3.6, 1.0)
    unit(-5.9, -13.2, 2.2, 3.7, .95)
    unit(-.4, -16.2, 3.7, 1.4, 1.0)
    if m.detail:
        unit(3.7, -16.1, 1.6, 2.4, .35)
        unit(3.7, 4.2, 1.7, 2.1, .4)
        unit(-3.8, .4, 2.4, 1.6, .4)
        unit(-3.9, -7.1, 2.4, 2.2, .45)
        unit(-3.8, -12.1, 1.6, 1.5, .45)
        for x, y, h in ((-5.0, 22.8, 1.35), (-.9, -21.6, 1.45), (2.2, -23.2, 1.6), (4.4, -1, .6)):
            m.column(x, y, z, .24, h, PLANT, 8)
        m.box(-5.84, -23.2, z+2.5, 3.5, 4.0, .1, GREEN, bottom=False, top=MEMBRANE)
        # Curbs around the long strip and fans on the two larger units.
        for i in range(1, 7):
            m.box(-5.2+i*1.4, 9.7, z+.75, .09, 2.2, .06, FRAME, bottom=False)
        for x, y, h in ((3.2, 7.1, 1.1), (-5.9, -14, .95), (-5.9, -12.4, .95), (1.7, -11.7, 1.0)):
            m.column(x, y, z+h, .52, .14, STEEL, 10)


def build(m):
    ring = RING[:3]+[(6.89, 25.05), (-7.67, 25.05)]
    m.cap(ring, ROOF, MEMBRANE)
    # The front wall is drawn by howard(). Other faces run up to the coping.
    for (a, b), tint in zip(zip(ring, ring[1:]+ring[:1]), (WHITE, CONCRETE, CONCRETE, None, CONCRETE)):
        if tint is None:
            continue
        w = m.wall(a, b)
        L = w.length
        w.panel(L/2, BASE, L, COPING-BASE, tint, 0)
        w.panel(L/2, ROOF, L, COPING-ROOF, tint, -.32)
        m.quad(w.pt(0, COPING, .05), w.pt(L, COPING, .05), w.pt(L, COPING, -.32), w.pt(0, COPING, -.32), GREEN)
        w.panel(L/2, COPING-.16, L, .16, GREEN, .05)
    howard(m)
    tehama(m)
    rooftop(m)
