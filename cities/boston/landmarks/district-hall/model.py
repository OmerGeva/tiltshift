"""District Hall. A low black boxcar bar beside a folded silver shed.

Written in the building's own axes: u runs from the west wall toward the
park, v from Seaport Boulevard toward Northern Avenue. Heights are metres
above the surrounding grade, from the 2021 airborne survey.
"""
from math import hypot
import numpy as np
import mapbox_earcut as earcut
from art import glass, warm, metal, standing_seam, lit

U, V = 13.28, 22.44


def P(u, v): return (u-U, v-V)
def ring(*points): return [P(*p) for p in points]


BLACK, RIB, PANEL = "363c41", "4b5359", metal("262b30")
SILVER, FLUTE, WHITE = "d3d6d4", "bcc1c1", "eceeeb"
SEAM = standing_seam("c5cdcf")
MEMBRANE, MAT = "e9e9e4", "9b9d9b"
FRAME, DARK, ROOM = "2f353a", glass("52646e"), warm("6b6f6c")
STONE, STEEL = "bdbbb4", metal("a4abae")
FLOOR = .52

# Folded roofs, corner by corner: (u, v, z).
A, B, C, D = (11.2, 28.2, 6.4), (24.2, 28.2, 6.4), (31.6, 46.3, 9.4), (12.9, 48.7, 6.5)
H1, H2, H3, H4 = (13., -3.3, 6.5), (22.7, -3.3, 6.5), (25.7, 19.6, 7.1), (11.05, 19.6, 7.1)
R1, R2 = (11.2, 10., 8.), (24.5, 10., 8.)

PLACE = dict(name="District Hall", at=[-71.0453162, 42.3522914], angle=-32.22,
             group="attraction", view=[2, 6, 3, 18.75, 60, 205], detail=30,
             replace=[ring((-.8, -4.8), (9.9, -4.1), (22.9, -3.5), (25.9, 19.4), (25.9, 28.2),
                           (31.8, 46.4), (12.8, 49), (11.9, 43.4), (-.3, 43.6))],
             clear=[ring((.5, -2), (22, -2), (25, 27), (12, 42), (.5, 42))])


def sheet(m, corners, tint, up=True):
    """A folded surface, triangulated in plan with a height at each corner."""
    xy = np.array([P(*c[:2]) for c in corners], dtype=np.float64)
    xyz = [(*p, c[2]) for p, c in zip(xy.tolist(), corners)]
    for i, j, k in earcut.triangulate_float64(xy, np.array([len(xy)], np.uint32)).reshape(-1, 3):
        a, b, c = xyz[i], xyz[j], xyz[k]
        area = (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
        if (area > 0) != up:
            b, c = c, b
        m.tri(a, b, c, tint)


def wall(m, a, b): return m.wall(P(*a[:2]), P(*b[:2]))


def slant(w, z0, z1, top0, top1, tint, s0=0, s1=None, out=0.):
    """Wall panel with a sloping sill and a sloping head."""
    s1 = w.length if s1 is None else s1
    w.model.quad(w.pt(s0, z0, out), w.pt(s1, z1, out), w.pt(s1, top1, out), w.pt(s0, top0, out), tint)


def ribs(w, z0, z1, top0, top1, tint, step=.62, s0=0, s1=None):
    """Vertical profile of the corrugated sheet. Close views only."""
    if not w.model.detail:
        return
    s1 = w.length if s1 is None else s1
    n = max(1, round((s1-s0)/step))
    for i in range(n):
        t = (i+.5)/n
        s = s0+(s1-s0)*t
        lo, hi = z0+(z1-z0)*t, top0+(top1-top0)*t
        if hi-lo > .2:
            w.panel(s, lo, step*.38, hi-lo, tint, .045)


def trim(w, z0, z1, tint, r=.11, s0=0, s1=None):
    s1 = w.length if s1 is None else s1
    w.model.beam(w.pt(s0, z0, .04), w.pt(s1, z1, .04), r, tint, 4)


def glazing(w, z, top0, top1, bays, on=(), rail=3.05, s0=0, s1=None, out=.0, tint=FRAME):
    """Storefront glass. 'on' names the few panes with a light behind them."""
    s1 = w.length if s1 is None else s1
    m = w.model
    step = (s1-s0)/bays
    for i in range(bays):
        a, b = s0+i*step, s0+(i+1)*step
        ha, hb = (top0+(top1-top0)*i/bays, top0+(top1-top0)*(i+1)/bays)
        slant(w, z, z, ha, hb, ROOM if i in on else DARK, a, b, out)
    if not m.detail:
        return
    for i in range(bays+1):
        s = min(max(s0+i*step, s0+.05), s1-.05)
        w.panel(s, z, .1, top0+(top1-top0)*i/bays-z, tint, out+.05)
    if rail:
        w.panel((s0+s1)/2, rail, s1-s0, .12, tint, out+.055)
    w.panel((s0+s1)/2, z, s1-s0, .14, tint, out+.055)


def upstand(m, a, b, top, tint=BLACK, base=5.05, depth=.34, cap=WHITE):
    w = wall(m, a, b)
    w.box(w.length/2, base, w.length, depth, top-base, tint, -depth/2, cap)
    if m.detail:
        w.box(w.length/2, top-.02, w.length+.05, depth+.1, .13, cap, -depth/2)


def bar(m):
    """The long meeting and lounge wing."""
    body = ring((0, 0), (3.9, -3.9), (9.8, -3.8), (9.8, -1.9), (12.8, -1.9), (11.15, 10), (11.1, 28.2),
                (12.3, 41.8), (9.7, 41.8), (9.7, 43), (6.4, 43), (6.4, 42), (5.4, 42), (5.4, 43.4), (0, 43.4))
    m.prism(body, -.8, 5.05, BLACK, MEMBRANE)
    west = wall(m, (0, 43.4), (0, 0))
    upstand(m, (0, 28.3), (0, 0), 6.2)
    upstand(m, (0, 43.4), (0, 28.3), 8.1)
    upstand(m, (.35, 28.3), (3.2, 28.3), 8.1)
    upstand(m, (5.4, 43.4), (.34, 43.4), 8.1)
    upstand(m, (5.4, 41.9), (5.4, 43.06), 8.1, WHITE)
    upstand(m, (9.7, 43), (6.4, 43), 6.2)
    upstand(m, (9.7, 40.6), (9.7, 42.66), 6.2)
    upstand(m, (6.4, 42.66), (6.4, 41.4), 6.2)
    upstand(m, (3.9, -3.9), (9.8, -3.8), 6.2)
    upstand(m, (9.8, -3.46), (9.8, -.9), 6.2)

    # Northern Avenue. A smooth panel floats over the corner window.
    tall = wall(m, (5.4, 43.4), (0, 43.4))
    tall.panel(4.06, 3.35, 2.6, 4.72, PANEL, .06)
    glazing(tall, .95, 3.2, 3.2, 3, (1,), 0, 2.82, 5.4, .05, WHITE)
    ribs(tall, -.1, -.1, 7.98, 7.98, RIB, .36, 0, 2.62)
    glazing(west, .95, 3.2, 3.2, 2, (0,), 0, 0, 2.3, .05, WHITE)
    short = wall(m, (9.7, 43), (6.4, 43))
    ribs(short, -.1, -.1, 6.1, 6.1, RIB, .36)
    glazing(wall(m, (6.4, 42), (5.4, 42)), .6, 3.2, 3.2, 1, (0,), 0, out=.05, tint=WHITE)
    glazing(wall(m, (12.3, 41.8), (9.7, 41.8)), .6, 3.2, 3.2, 2, (1,), 0, out=.05, tint=WHITE)
    if m.detail:
        for s in (.07, 2.72, 5.33):
            tall.panel(s, 3.2 if s > 2 else -.1, .12, 4.9 if s > 2 else 8.2, WHITE, .08)
        tall.panel(4.06, 3.2, 2.7, .13, WHITE, .085)
        short.panel(.07, -.1, .11, 6.2, WHITE, .08)

    # The west wall is a row of box lengths with narrow openings. Estimated rhythm.
    ribs(west, -.1, -.1, 7.98, 7.98, RIB, .62, 2.45, 15.1)
    ribs(west, -.1, -.1, 6.08, 6.08, RIB, .62, 15.1)
    for i, s in enumerate((6.2, 10.8, 17.4, 22.0, 28.6, 33.2, 39.6)):
        glazing(west, .85, 3.9, 3.9, 2, (i % 2,) if i in (1, 4) else (), 0, s-.8, s+.8, .07)
    if m.detail:
        for s in (15.1, 25.3, 36.4):
            west.panel(s, -.1, .16, 6.25, WHITE, .08)

    # Seaport Boulevard entry, sheltered between the blade and the shed. Estimated.
    south = wall(m, (3.9, -3.9), (9.8, -3.8))
    glazing(south, .15, 3.3, 3.3, 4, (2,), 2.45, .7, 5.2, .05)
    ribs(south, 3.4, 3.4, 6.08, 6.08, RIB, .42)
    glazing(wall(m, (9.8, -1.9), (12.8, -1.9)), .15, 3.3, 3.3, 2, (), 0, out=.05)

    # Low roof: a dark mat over the drain line, paired skylights and curbs.
    m.box(*P(8.75, 13.4), 5.05, .42, 29, .05, MAT, bottom=False)
    for v in (26.7, 29.7):
        m.box(*P(4.5, v), 5.05, 2.3, 1.5, .5, WHITE, bottom=False)
        for u in (3.95, 5.05):
            m.box(*P(u, v), 5.55, .95, 1.2, .08, DARK, bottom=False)
    if m.detail:
        m.box(*P(8.75, 36.2), 5.05, .42, 9, .05, MAT, bottom=False)
        for v, d in ((28.6, .9), (31, 1.5), (32.6, .8)):
            m.box(*P(9.6, v), 5.05, .9, d, .92, STEEL, bottom=False)
        m.column(*P(8.3, 1.6), 5.05, .3, .5, "6c716f", 8)


def blade(m):
    """Open three-sided marker at the boulevard corner, left without lettering."""
    outer = ring((-.45, -4.5), (4.05, -4.2), (-.35, 0))
    inner = ring((.1, -4.02), (2.95, -3.82), (.17, -1.15))
    m.sides(outer, -.8, outer, 11.6, WHITE)
    m.cap(outer, 11.6, WHITE, [inner[::-1]])
    m.sides(inner[::-1], 10.1, inner[::-1], 11.6, "8d9292")
    m.cap(inner, 10.1, "4a4f51")
    if m.detail:
        for w in m.walls(outer):
            for z in (2.6, 5.6, 8.6):
                w.panel(w.length/2, z, w.length, .06, "b9bdbb", .03)


def shed(m):
    """The assembly room, with its ridge running across the plan."""
    sheet(m, [H1, H2, R2, R1], SEAM)
    sheet(m, [R1, R2, H3, H4], SEAM)
    for a, b in ((H1, H2), (H3, H4), (H4, R1), (R1, H1), (H2, R2)):
        w = wall(m, a, b)
        slant(w, -.8, -.8, a[2], b[2], SILVER)
        ribs(w, 0, 0, a[2]-.1, b[2]-.1, FLUTE)
        trim(w, a[2], b[2], FRAME)
    # The fold on the park side: a soffit falls from the ridge to a lit recess.
    w = wall(m, R2, H3)
    slant(w, R2[2], 3.05, R2[2], H3[2], SILVER)
    trim(w, R2[2], H3[2], FRAME)
    trim(w, R2[2], 3.05, FRAME, .09)
    ribs(w, R2[2], 3.05, R2[2]-.1, H3[2]-.1, FLUTE)
    q = w.xy(w.length, -2.1)
    q = (q[0]+U, q[1]+V)
    back = wall(m, R2, q)
    slant(back, -.8, -.8, R2[2], 3.05, WHITE)
    side = wall(m, q, H3)
    side.panel(side.length/2, -.8, side.length, 3.85, WHITE, 0)
    sheet(m, [R2, (H3[0], H3[1], 3.05), (*q, 3.05)], WHITE, False)
    for s, on in ((1.7, ()), (6.6, (0,))):
        glazing(back, .5, 2.95, 2.95, 2, on, 0, s-.95, s+.95, .05)
    m.box(*P(24.2, 15.2), -.8, 3.4, 9.6, 1.3, STONE)
    m.light(*w.pt(w.length-2.1, 2.7, -.5), 6, "fff0d8")
    if m.detail:
        for z, a, b in ((3.05, H2, R2),):
            t = wall(m, a, b)
            t.panel(t.length/2, z, t.length, .1, FRAME, .07)
        glazing(wall(m, H2, R2), .5, 2.95, 2.95, 2, (), 0, 9.7, 11.7, .06)


def yard(m):
    """The plant deck, screened from the park by the same corrugated sheet."""
    m.prism(ring((11.1, 19.6), (25.65, 19.6), (25.6, 28.3), (11.1, 28.2)), -.8, 5.1, SILVER, MEMBRANE)
    w = wall(m, (25.7, 19.6), (25.6, 28.3))
    w.box(w.length/2, 5.1, w.length, .5, 1.62, SILVER, -.25, WHITE)
    ribs(w, 0, 0, 6.6, 6.6, FLUTE)
    trim(w, 6.72, 6.72, FRAME)
    if m.detail:
        w.panel(w.length/2, 3.05, w.length, .1, FRAME, .07)
    grey, fan = metal("d4d8d6"), "565d60"
    for v, d in ((22.0, 2.7), (25.35, 2.2)):
        m.box(*P(14.35, v), 5.1, 4.5, d, 2., grey, bottom=False)
        if m.detail:
            for u in (12.8, 14.1):
                m.column(*P(u, v), 7.1, .5, .16, fan, 10)
            for i in range(5):
                m.box(*P(14.9+i*.3, v), 5.5, .1, d+.08, 1.1, fan, bottom=False)
    m.box(*P(20.8, 26.6), 5.1, 5.2, 2.6, 1.55, metal("b4bab9"), bottom=False)
    m.box(*P(20.9, 21.6), 5.1, 5.6, .85, 1.15, grey, bottom=False)
    if m.detail:
        for u in (22.3, 23.1, 23.9):
            for v in (25.2, 26.1):
                m.column(*P(u, v), 6.66 if u < 23.3 else 5.1, .32, .2 if u < 23.3 else 1.5, fan, 8)
        m.box(*P(18.1, 23.7), 5.1, .7, 3.2, .8, grey, bottom=False)


def canopy(m):
    """The restaurant. The roof lifts from A to a cantilevered prow at C."""
    sheet(m, [A, B, C], SEAM)
    sheet(m, [A, C, D], SEAM)
    n = hypot(C[0]-B[0], C[1]-B[1])
    k = 7.6/n
    S = (B[0]+k*(C[0]-B[0]), B[1]+k*(C[1]-B[1]), 4.75)
    s_top = B[2]+k*(C[2]-B[2])
    Si, G, F = (23.5, 35.7, 4.95), (26.97, 44.17, 5.45), (18.83, 45.21, 5.35)
    E, I, L = (17., 43.2, 4.95), (13.65, 43.6, 4.7), (13.8, 48.58, 5.2)
    tip = (C[0], C[1], 8.6)

    for a, b in ((A, B), (D, A)):
        w = wall(m, a, b)
        slant(w, -.8, -.8, a[2], b[2], SILVER)
        ribs(w, 0, 0, a[2]-.1, b[2]-.1, FLUTE)
        trim(w, a[2], b[2], FRAME)
    park = wall(m, B, C)
    slant(park, -.8, -.8, B[2], s_top, SILVER, 0, 7.6)
    slant(park, S[2], tip[2], s_top, C[2], SILVER, 7.6)
    ribs(park, 0, 0, B[2]-.1, s_top-.1, FLUTE, s1=7.6)
    ribs(park, S[2], tip[2], s_top-.1, C[2]-.1, FLUTE, s0=7.6)
    trim(park, B[2], C[2], FRAME)
    trim(park, S[2], tip[2], FRAME, .08, 7.6)
    if m.detail:
        park.panel(3.8, 3.05, 7.6, .1, FRAME, .07)
        glazing(park, .5, 2.95, 2.95, 1, (), 0, 3.6, 4.7, .06)
    front = wall(m, C, D)
    leg = front.length-hypot(L[0]-D[0], L[1]-D[1])
    head = C[2]+(D[2]-C[2])*leg/front.length
    slant(front, tip[2], L[2], C[2], head, WHITE, 0, leg)
    slant(front, -.8, -.8, head, D[2], WHITE, leg)
    trim(front, C[2], D[2], FRAME)
    sheet(m, [S, tip, L, I, E, F, G, Si], WHITE, False)

    # Sides of the portal and the glass room set back beneath it.
    w = wall(m, S, Si)
    slant(w, -.8, -.8, S[2], Si[2], WHITE)
    w = wall(m, I, L)
    slant(w, -.8, -.8, I[2], L[2], WHITE)
    for a, b, bays, on in ((Si, G, 6, (1, 4)), (G, F, 7, (1, 2, 5)), (F, E, 2, (0,)), (E, I, 3, (1,))):
        glazing(wall(m, a, b), FLOOR, a[2], b[2], bays, on)
    if m.detail:
        w = wall(m, E, I)
        for s in (-.42, .42):
            w.box(w.length/2+s, FLOOR, .07, .06, 2.4, WHITE, .1)
        w.panel(w.length/2, FLOOR+2.4, 1.9, .1, WHITE, .08)
        for i in range(1, 15):
            front.panel(leg*i/15, tip[2]+(L[2]-tip[2])*i/15, .045,
                        C[2]-tip[2]+(head-L[2]-C[2]+tip[2])*i/15, "aeb4b4", .03)
        for z in (1.6, 2.9, 4.2):
            front.panel((leg+front.length)/2, z, front.length-leg, .045, "aeb4b4", .03)
    for u, v, z in ((28.6, 45.2, 7.1), (24.2, 46.1, 6.35), (20, 46.7, 5.65), (27.4, 39.3, 5.5), (15.4, 46, 4.9)):
        if m.detail:
            m.column(*P(u, v), z-.12, .19, .06, lit("fff3dc"), 8)
        m.light(*P(u, v), z-.4, 6.5, "ffe9c6")


def terrace(m):
    """A raised apron with steps to Northern Avenue and to the park."""
    m.prism(ring((12.9, 48.4), (12.9, 42), (17, 43), (23.4, 35.2), (27.3, 35), (31.4, 45.2),
                 (31.2, 48.3), (12.9, 50.6)), -.8, FLOOR, STONE)
    edge = wall(m, (21, 49.58), (12.9, 50.6))
    side = wall(m, (27.75, 36.2), (29.6, 40.7))
    for w, width in ((edge, edge.length), (side, side.length)):
        for i in range(3):
            w.box(w.length/2, -.8, width, .36, 1.32-.13*(i+1), STONE, .18+.36*i)
    if m.detail:
        n = 8
        rail = wall(m, (31.2, 48.2), (21, 49.48))
        for i in range(n+1):
            s = .1+(rail.length-.2)*i/n
            m.beam(rail.pt(s, FLOOR, -.15), rail.pt(s, FLOOR+1, -.15), .03, STEEL, 4)
        for z in (.5, 1.):
            m.wire(rail.pt(.1, FLOOR+z, -.15), rail.pt(rail.length-.1, FLOOR+z, -.15), .03, STEEL)
    # Birches in the bed along the park. Positions are illustrative.
    for u, v, h in ((28.6, 1.5, 5.4), (29.2, 7.5, 5.6), (28.1, 12.6, 6.4), (29.4, 17.3, 5.6),
                    (28.3, 21.6, 6.2), (29.6, 25.6, 5.4), (29.4, 31.2, 5.2)):
        m.tree(*P(u, v), 0, h, "Betula")


def build(m):
    bar(m)
    blade(m)
    shed(m)
    yard(m)
    canopy(m)
    terrace(m)
