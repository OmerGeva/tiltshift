"""342 Howard Street, the 1907 Marine Electric Company building.

Local metres. +X runs northeast along Howard Street, -Y faces the street
and -X faces Fremont Street. See source.json for measurements and estimates.
"""
from art import brick, clear_glass, glass, metal, window

PLACE = dict(name="342 Howard Street", at=[-122.39507, 37.7895164], angle=45,
             group="building", view=[0.5, 0, 8, 19.85, 42, -25], detail=54,
             replace=[[[-15.6, -5.35], [15.62, -5.35], [15.62, 5.4], [-15.6, 5.4]]])

W, E, S, N = -15.6, 15.62, -5.35, 5.4
ROOF = 14.7

WALL = brick("9c4d40")
PIER = brick("91453a")
TRIM = "7f3930"
RECESS = "763a31"
WOOD = "6d3029"
CLOTH = "a3202f"
CEDAR = "9a6c4e"
GREEN = metal("3f6d5c")
STEEL = metal("c3c6c2")
GRAVEL = "918c85"
DARK = glass("40525c")
ROOM = window("e2b77c")
FENCE = clear_glass("a9cfc4")

# Occupied rooms, as (facade, storey, bay). Both levels of detail share them.
LIT = {(0, 1, 1), (0, 1, 4), (0, 2, 2), (0, 2, 6), (1, 1, 0), (1, 2, 1)}
SHOPS = {(0, 1), (0, 2), (0, 5), (1, 1)}


def cornice(o):
    """Projects on both streets and returns a short way round the east corner."""
    return [(W-o, N), (W-o, S-o), (E+o, S-o), (E+o, S+.75), (E, S+.75), (E, N)]


def sash(m, w, s, z, wide, high, pane, middle):
    """Three double-hung sashes, or a broad pair at the old loading bay."""
    w.panel(s, z-.24, wide+.62, high+.52, RECESS, .03)
    if not m.detail:
        w.panel(s, z, wide-.2, high, pane, .08)
        return
    w.panel(s, z-.05, wide, high+.1, WOOD, .06)
    parts = ((-.25, .43), (.25, .43)) if middle else ((-.36, .2), (0, .39), (.36, .2))
    for at, share in parts:
        w.panel(s+at*wide, z+.05, share*wide, high-.1, pane, .09)
    w.panel(s, z+high*.5-.05, wide-.12, .1, WOOD, .12)
    w.box(s, z-.32, wide+.7, .2, .16, TRIM, .1)
    w.box(s, z+high+.2, wide+.7, .14, .16, PIER, .07)


def awning(m, w, s, wide):
    a, b, out, top, lip = s-wide/2, s+wide/2, .92, 4.78, 4.02
    m.quad(w.pt(a, lip, out), w.pt(b, lip, out), w.pt(b, top, .06), w.pt(a, top, .06), CLOTH)
    m.quad(w.pt(a, lip-.27, out), w.pt(b, lip-.27, out), w.pt(b, lip, out), w.pt(a, lip, out), CLOTH)
    m.tri(w.pt(a, lip, .06), w.pt(a, lip, out), w.pt(a, top, .06), CLOTH)
    m.tri(w.pt(b, lip, out), w.pt(b, lip, .06), w.pt(b, top, .06), CLOTH)


def street(m, w, face, count):
    step = w.length/count
    for i in range(count):
        s = step*(i+.5)
        middle = face == 0 and i == 3
        shop = ROOM if (face, i) in SHOPS else DARK
        w.panel(s, .02, step-.95, 3.95, WOOD, .03)
        if m.detail:
            for k in (-1, 0, 1):
                w.panel(s+k*(step-1.15)/3, .95, (step-1.15)/3-.16, 2.7, shop, .07)
        else:
            w.panel(s, .95, step-1.35, 2.7, shop, .07)
        awning(m, w, s, step-.7)
        for storey, z in ((1, 6.3), (2, 9.95)):
            pane = ROOM if (face, storey, i) in LIT else DARK
            if middle:
                # The former hoist bay has taller openings above timber panels.
                sash(m, w, s, z-.35, 2.6, 2.6, pane, True)
                if m.detail:
                    w.panel(s, z-1.15, 2.6, .5, WOOD, .06)
            else:
                sash(m, w, s, z, 2.72, 2.2, pane, False)
    if m.detail:
        for i in range(count+1):
            s = min(max(step*i, .33), w.length-.33)
            w.box(s, -2, .62, .16, 6.95, PIER, .08)
        for i in ((3, 4) if face == 0 else (1,)):
            w.box(step*i, 5.23, .5, .12, 7.8, PIER, .06)
    w.box(w.length/2, 4.95, w.length+.2, .2, .28, TRIM, .1)


def fence(m, a, b, z=15.35, top=17.5):
    """Green framed glass round the rooftop play area."""
    w = m.wall(a, b)
    m.box(*w.xy(w.length/2), z, w.length, .05, top-z, FENCE, w.angle, bottom=False)
    n = max(1, round(w.length/2.4))
    for i in range(n+1) if m.detail else (0, n):
        m.box(*w.xy(w.length*i/n), 14.7, .11, .11, top+.06-14.7, GREEN, w.angle, bottom=False)
    m.box(*w.xy(w.length/2), top, w.length, .1, .08, GREEN, w.angle)


def tray(m, ring, z, floor, tops, side, deck):
    """Low roof behind parapets whose heights can differ on each side."""
    x0, y0, x1, y1 = ring
    t = .2
    m.cap([(x0+t, y0+t), (x1-t, y0+t), (x1-t, y1-t), (x0+t, y1-t)], floor, deck)
    s, e, n, w = tops
    for x, y, a, b, h in (((x0+x1)/2, y0+t/2, x1-x0, t, s), ((x0+x1)/2, y1-t/2, x1-x0, t, n),
                          (x0+t/2, (y0+y1)/2, t, y1-y0-2*t, w), (x1-t/2, (y0+y1)/2, t, y1-y0-2*t, e)):
        m.box(x, y, z, a, b, h-z, side, top=STEEL, bottom=False)


def unit(m, x0, y0, x1, y1, top, fans):
    x, y, w, d = (x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0
    m.box(x, y, ROOF, w, d, top-ROOF, metal("d5d4cc"), top="dedcd3", bottom=False)
    if m.detail:
        for k in range(fans):
            p = (k+.5)/fans-.5
            a, b = (x+w*p, y) if w > d else (x, y+d*p)
            m.column(a, b, top, min(w, d, max(w, d)/fans)*.34, .06, "59636a", 12)


def rooftop(m):
    # A low curb stands just behind the cornice.
    c = .28
    x0, x1, y0, y1 = W+.35, E-.2, S+.6, N-.2
    for x, y, a, b in ((0, y0+c/2, x1-x0, c), (0, y1-c/2, x1-x0, c)):
        m.box((x0+x1)/2, y, ROOF, a, b, .63, PIER, top=TRIM, bottom=False)
    for x in (x0+c/2, x1-c/2):
        m.box(x, (y0+y1)/2, ROOF, c, y1-y0-2*c, .63, PIER, top=TRIM, bottom=False)

    unit(m, -14.05, .8, -10.55, 4.85, 16.42, 2)
    unit(m, -14.05, -3.2, -10.95, -1, 16.3, 2)
    unit(m, -10.75, -1.5, -7.7, .15, 15.9, 1)

    # Equipment pen, glazed link and core, west to east along the rear.
    m.box(-9.7, 3.47, ROOF, 1.5, 3.44, 2.95, CEDAR, top="b9b5aa", bottom=False)
    tray(m, (-8.95, 1.75, -1.5, 5.19), ROOF, 17.5, (18.72, 18.72, 19.7, 18.72), "b0a698", GRAVEL)
    m.box(-5.4, 3.45, 17.5, 4.6, 1.5, .95, metal("d8d8d1"), bottom=False)
    if m.detail:
        for x in (-6.8, -5.4, -4):
            m.column(x, 3.45, 18.45, .48, .06, "59636a", 12)

    a, b, y0, y1, low, high = -1.5, 4.75, 1.28, 5.19, 17.2, 18.0
    m.quad((a, y0, ROOF), (b, y0, ROOF), (b, y0, low), (a, y0, low), glass("6f8e93"))
    m.quad((b, y1, ROOF), (a, y1, ROOF), (a, y1, high), (b, y1, high), CEDAR)
    m.quad((a, y0, low), (b, y0, low), (b, y1, high), (a, y1, high), glass("8da7ad"))
    m.tri((a, y0, ROOF), (a, y0, low), (a, 1.75, ROOF), CEDAR)
    if m.detail:
        for k in range(6):
            x = a+.06+(b-a-.12)*k/5
            m.beam((x, y0, low+.04), (x, y1, high+.04), .05, STEEL, 4)
        for k in range(6):
            m.box(a+.06+(b-a-.12)*k/5, y0-.03, ROOF, .1, .08, low-ROOF, GREEN, bottom=False)

    tray(m, (4.75, -.2, 10.95, 5.19), ROOF, 17.47, (18.65, 19.35, 19.35, 18.65), CEDAR, GRAVEL)
    tray(m, (7.25, .3, 10.75, 3.45), 17.47, 19.72, (20.08,)*4, CEDAR, "aaa69d")
    if m.detail:
        w = m.wall((4.75, -.2), (10.95, -.2))
        w.panel(1.4, ROOF+.05, 1.05, 2.15, WOOD, .04)
        w.panel(4.1, ROOF+.95, 2.1, 1.1, DARK, .04)

    # Timber rooms in the east corner and the enclosure beside them.
    tray(m, (11.5, -4.42, 15.08, -2.2), ROOF, 16.8, (17.45, 17.45, 17.1, 17.1), CEDAR, "a9a79c")
    m.box(14, -.1, ROOF, 1.5, 2.2, 2.22, CEDAR, top="b7bfae", bottom=False)
    if m.detail:
        w = m.wall((11.5, -4.42), (15.08, -4.42))
        for s in (1.1, 2.6):
            w.panel(s, 15.75, .55, .55, glass("558db0"), .04)

    fence(m, (-6.3, -4.6), (11.5, -4.6))
    fence(m, (-6.3, 1.7), (-6.3, -4.6))
    fence(m, (14.95, 1.05), (14.95, 4.95))
    fence(m, (14.95, 4.95), (11, 4.95))
    m.cap([(-6.1, -4.4), (11.4, -4.4), (11.4, -.4), (4.6, -.4), (4.6, 1.15), (-6.1, 1.15)],
          ROOF+.04, "9a6257")
    # Generic climbing platforms. Only their position and height are surveyed.
    m.box(-2.6, -.9, ROOF+.04, 2.2, 1.6, .85, "b68a55", bottom=False)
    m.box(1.2, -1.2, ROOF+.04, 2.6, .8, .7, "7e9a72", bottom=False)


def patio(m):
    """Sloping fabric cover beside the restaurant."""
    a, b, y0, y1 = E+.06, 21.75, -3.7, 6
    def roof(x0, x1, y0, y1, z0, z1):
        m.quad((x0, y0, z0), (x1, y0, z1), (x1, y1, z1), (x0, y1, z0), CLOTH)
        for w, p, q in ((m.wall((x0, y0), (x1, y0)), z0, z1), (m.wall((x1, y0), (x1, y1)), z1, z1),
                        (m.wall((x1, y1), (x0, y1)), z1, z0)):
            m.quad(w.pt(0, p-.28), w.pt(w.length, q-.28), w.pt(w.length, q), w.pt(0, p), CLOTH)
    roof(a, b, y0, y1, 4.02, 3.2)
    roof(a, 18.95, -5.35, y0-.03, 3.78, 3.3)
    for x, y, h in ((b-.12, y0+.12, 3.18), (b-.12, 1.15, 3.18), (b-.12, y1-.12, 3.18),
                    (18.8, -5.2, 3.26)):
        m.box(x, y, -.2, .12, .12, h+.2, "4b4a46", bottom=False, top=False)


def build(m):
    plan = [(W, S), (E, S), (E, N), (W, N)]
    m.prism(plan, -3, 13.1, WALL, cap=False)
    tiers = [(13.1, 13.32, .14), (13.32, 13.86, .05), (13.86, 14.12, .19),
             (14.12, 14.42, .3), (14.42, ROOF, .42)]
    if not m.detail:
        tiers = [(13.1, 13.86, .08), (13.86, ROOF, .42)]
    for k, (z, top, o) in enumerate(tiers):
        ring = cornice(o)
        m.sides(ring, z, ring, top, TRIM)
        if k+1 < len(tiers) and tiers[k+1][2] < o:
            m.cap(ring, top, TRIM)
    m.cap(cornice(.42), ROOF, GRAVEL)

    street(m, m.wall((W, S), (E, S)), 0, 7)
    street(m, m.wall((W, N), (W, S)), 1, 2)

    # Plain side and rear walls. The rear openings are estimated.
    east = m.wall((E, S), (E, N))
    east.panel(5.4, 7.2, 6.6, 4.6, "4b4542", .04)
    rear = m.wall((E, N), (W, N))
    for z in (6.3, 9.95):
        for i in (0, 3, 4, 5, 6):
            s = rear.length*(i+.5)/7
            rear.panel(s, z, 1.6, 2, DARK, .05)
            if m.detail:
                rear.box(s, z-.18, 1.9, .16, .16, TRIM, .08)
    m.box(6.4, N+.68, -3, 3.3, 1.34, 17.05, WALL, top=GRAVEL, bottom=False)
    if m.detail:
        # Hoist beam above the loading bay.
        m.box(0, S-.5, 12.72, .2, 1, .26, WOOD)
        for x in (-11.1, -6.7, 6.7):
            m.light(x, S-1.1, 3.4, 3.2, "ffbd80")

    rooftop(m)
    patio(m)
