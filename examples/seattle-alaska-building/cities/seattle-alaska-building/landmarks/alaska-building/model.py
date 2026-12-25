"""The Alaska Building, Second Avenue and Cherry Street, Seattle."""
from math import cos, sin, tau
from art import ashlar, brick, glass, metal, standing_seam, warm

# Local frame: Second Avenue on -Y, Cherry Street on -X, the alley on +Y.
X, Y = 18.35, 16.5            # street walls, half of 36.7 by 33.0 m
WING_X, WING_Y = -3.75, .55   # inner corner of the L
REVEAL = .22
BASE, BELT, ROOF = 9.45, 46.75, 54.2
FLOOR = 3.39

PLACE = dict(name="Alaska Building", at=[-122.332631716, 47.602945958], angle=-58.4,
             group="attraction", view=[-2, -2, 26, 18.75, 57, 88], detail=54,
             replace=[[-X, -Y, X, Y]],
             lot=dict(ground=[-19.4, -17.5, 18.45, 16.6], surface="plaza"))

BUFF = brick("dbd2bb")
PIER = brick("e2dac5")
TERRA = ashlar("e2dbc8")
TRIM = ashlar("eee8d8")
SHADE = ashlar("b9af99")
RED = brick("a56d5c")
FADED = brick("a4adb0")       # painted party wall, left blank
PANEL = metal("8d9291")
FRAME = metal("74483f")
PANE = glass("46545d")
SHOP = glass("37444b")
BLIND = "b9b7aa"
ROOM = warm("4e5b63")
DARK = metal("383c3d")
DECK = "b7b2a5"
COPING = "ddd8cb"
UNIT = metal("a9adab")
CANOPY = standing_seam("cfc3a4")


def pick(*key):
    """Stable, irregular 0-99 value for one room."""
    n = 17
    for k in key:
        n = (n * 131 + k * 97 + 41) % 65521
        n ^= n >> 5
    return n % 100


def block(m, x0, y0, x1, y1, z, top, tint, cap=None):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, tint, top=cap, bottom=False)


def strip(m, p, z, top, tint, party=True, inner=.5):
    """Street-side L band with short returns on the alley and party walls."""
    e = X + (p if party else 0)
    n = Y + p
    m.prism([(-X-p, -Y-p), (e, -Y-p), (e, -Y+1.5), (X-inner, -Y+1.5), (X-inner, -Y+inner),
             (-X+inner, -Y+inner), (-X+inner, Y-inner), (-X+1.85, Y-inner), (-X+1.85, n), (-X-p, n)],
            z, top, tint)


def sash(m, w, s, z, wide, high, key, out, shade=True):
    """One pane. The lit rooms and pane sizes match at both levels of detail."""
    v = pick(*key)
    if m.detail:
        w.panel(s, z, wide, high, FRAME, out)
    grow = 0 if m.detail else .07
    w.panel(s, z+.09-grow, wide-.18+2*grow, high-.18+2*grow, ROOM if v < 15 else PANE, out+.035)
    if m.detail:
        w.panel(s, z+high*.5, wide-.18, .08, FRAME, out+.065)
        if shade and v > 71:
            w.panel(s, z+high*.55, wide-.2, high*.45-.12, BLIND, out+.055)


def bays(length, n):
    """Centre and width of each bay. The end bays are single and wider."""
    end = 4.3
    step = (length-2*end)/(n-2)
    return [(end/2, end)] + [(end+step*(i+.5), step) for i in range(n-2)] + [(length-end/2, end)]


def rosette(m, w, s, z, r, out, n=12):
    """Terra cotta wreath around a dark porthole."""
    def at(i, q, d):
        return w.pt(s+q*cos(tau*i/n), z+q*sin(tau*i/n), out+d)
    if m.detail:
        for i in range(n):
            m.quad(at(i, r*1.55, 0), at(i+1, r*1.55, 0), at(i+1, r, .17), at(i, r, .17), TRIM)
    k = 1 if m.detail else 2
    for i in range(0, n, k):
        m.tri(w.pt(s, z, out+.04), at(i, r*1.02, .04), at(i+k, r*1.02, .04), DARK)


def street_wall(m, w, n, side):
    """w runs along the outer wall plane; the paired bays sit back a little."""
    plan = bays(w.length, n)
    # Flush brick ends, then piers between the recessed pairs. The Cherry Street
    # end stops short at the corner so the two slabs do not overlap.
    for i in (0, n-1):
        a, b = plan[i][0]-2.15, plan[i][0]+2.15+.36*(1 if i == 0 else -1)
        a, b = (a, b) if i == 0 else (plan[i][0]-2.15-.36, plan[i][0]+2.15)
        if side == 1 and i == n-1:
            b -= REVEAL
        w.box((a+b)/2, BASE, b-a, REVEAL, BELT-BASE, BUFF, -REVEAL/2, False)
    for i in range(2, n-1):
        s = plan[i][0]-plan[i][1]/2
        w.box(s, BASE, .98, REVEAL, BELT-BASE, PIER, -REVEAL/2, False)
        if m.detail:
            w.box(s, BELT-.62, 1.1, .16, .5, TRIM, .07)
            w.panel(s, BELT-1.15, .42, .5, TRIM, .09)
    for i, (s, wide) in enumerate(plan):
        single = i in (0, n-1)
        for f in range(11):
            z = BASE+.68+f*FLOOR
            if single:
                sash(m, w, s, z, 1.85, 2.06, (side, i, f), .03)
                if m.detail:
                    w.box(s, z-.28, 2.5, .3, .22, TRIM, .13)
                    w.panel(s, z+2.12, 2.2, .2, PIER, .045)
            else:
                for j, u in enumerate((-.82, .82)):
                    sash(m, w, s+u, z, 1.14, 2.06, (side, i, f, j), .03-REVEAL)
                if m.detail:
                    w.box(s, z-.21, wide-.98, .13, .17, TRIM, .065-REVEAL)
        # Fourteenth floor: short openings, ornamented piers, portholes above.
        z = BELT+.75
        if single:
            sash(m, w, s, z, 1.85, 1.72, (side, i, 12), .1, False)
        else:
            for j, u in enumerate((-.82, .82)):
                sash(m, w, s+u, z, 1.14, 1.72, (side, i, 12, j), .1, False)
        rosette(m, w, s, BELT+4.28, .46, .1)
        if m.detail:
            w.box(s, BELT+4.98, .5, .2, .34, TRIM, .15)
            for u in (-1.37, 1.37):
                w.panel(s+u, BELT+3.86, .95, .84, TRIM, .1)
                w.panel(s+u, BELT+4.0, .67, .56, SHADE, .135)
    if m.detail:
        cuts = [.62] + [plan[i][0]-plan[i][1]/2 for i in range(1, n)] + [w.length-.62]
        for s in cuts:
            w.panel(s, BELT+.55, .74, 2.1, TRIM, .11)
            w.panel(s, BELT+.8, .4, 1.6, SHADE, .145)
            w.box(s, BELT+1.35, .34, .14, .5, TRIM, .17)
            w.panel(s, BASE-3.55, .62, 2.75, TRIM, .18)
            w.panel(s, BASE-3.2, .34, 2.05, SHADE, .215)
        for s in (.62, 4.3, w.length-4.3, w.length-.62):
            w.box(s, BELT-1.35, .62, .22, 1.25, TRIM, .12)
            w.box(s, BELT-1.1, .3, .14, .65, SHADE, .25)
        k = round(w.length/.62)
        for i in range(k):
            w.box(w.length*(i+.5)/k, BELT+5.42, .3, .26, .3, TRIM, .3, False)
        for i in range(1, 2*n-2):
            w.box(w.length*i/(2*n-2), ROOF+.4, .34, .3, .36, TRIM, -.03)
    # Shell crests over both end bays, as surveyed above the parapet.
    for s in (plan[0][0], plan[-1][0]):
        r = 1.55
        k = 10 if m.detail else 5
        for d, t in ((-.05, TRIM), (-.4, TRIM)):
            pts = [w.pt(s+r*cos(tau*i/(2*k)), ROOF+.5+.72*sin(tau*i/(2*k)), d) for i in range(k+1)]
            mid = w.pt(s, ROOF+.5, d)
            for a, b in zip(pts, pts[1:]):
                m.tri(*((mid, a, b) if d > -.2 else (mid, b, a)), t)
        for i in range(k):
            a, b = tau*i/(2*k), tau*(i+1)/(2*k)
            q = [(s+r*cos(c), ROOF+.5+.72*sin(c)) for c in (a, b)]
            m.quad(w.pt(*q[0], -.05), w.pt(*q[0], -.4), w.pt(*q[1], -.4), w.pt(*q[1], -.05), TRIM)
        if m.detail:
            w.box(s, ROOF+.55, .5, .12, .4, SHADE, .0)


def street_base(m, w, n, side):
    plan = bays(w.length, n)
    for i, (s, wide) in enumerate(plan):
        door = side == 0 and i == 4
        opening = 2.95
        v = pick(side, i, 71)
        # Mezzanine windows, divided in three.
        w.panel(s, 6.02, opening, 2.45, ROOM if v < 24 else PANE, .16)
        if m.detail:
            for u in (-.72, .72):
                w.panel(s+u, 6.02, .1, 2.45, FRAME, .19)
            w.panel(s, 5.86, opening+.16, .16, TRIM, .2)
        if not door:
            w.panel(s, .62, opening, 3.55, warm("414e55") if pick(side, i, 5) < 45 else SHOP, .16)
            w.panel(s, 0, opening, .62, SHADE, .17)
            if m.detail:
                w.panel(s, 3.12, opening, .13, DARK, .2)
                for u in (-.74, .74):
                    w.panel(s+u, .62, .08, 3.55, DARK, .2)
                w.panel(s, 4.4, opening-.5, .46, TRIM, .17)
                w.panel(s, 4.44, .5, .38, SHADE, .21)
        else:
            w.panel(s, 0, opening, 4.35, DARK, .16)
            w.panel(s, .08, 1.9, 2.55, warm("8d6846"), .2)
            w.panel(s, 3.05, 2.7, 1.2, warm("6d6a50"), .2)
            for u in (-1.82, 1.82):
                w.box(s+u, 0, .78, .5, 4.35, TRIM, .3)
                if m.detail:
                    w.box(s+u, 3.6, .44, .3, .7, SHADE, .66)
                    w.panel(s+u, .8, .4, 2.6, SHADE, .59)
            w.box(s, 4.35, 4.7, .95, .72, TRIM, .5)
            if m.detail:
                w.panel(s, .08, .07, 2.55, DARK, .24)
                w.panel(s, 4.48, 2.7, .42, SHADE, 1.01)   # blank name panel
                for u in (-2, -1, 0, 1, 2):
                    w.box(s+u, 5.5, .2, .2, .62, TRIM, .72)
                w.box(s, 6.12, 4.5, .26, .14, TRIM, .72)
    cuts = [.5] + [plan[i][0]-plan[i][1]/2 for i in range(1, n)] + [w.length-.5]
    for i, s in enumerate(cuts):
        if side == 0 and i in (4, 5):
            continue
        w.box(s, 0, .92, .3, 5.02, TERRA, .25, False)
        if m.detail:
            w.box(s, 0, 1.06, .36, .5, SHADE, .28)
            w.panel(s, .95, .46, 3.3, SHADE, .43)
            w.panel(s, 4.42, .8, .4, TRIM, .44)
    for s in (w.length*.17, w.length*.5, w.length*.83):
        m.light(*w.xy(s, 1), 3, 5.5, "ffca8c")


def plain_windows(m, w, spots, rows, key, wide=1.15, out=.04):
    for i, s in enumerate(spots):
        for f in rows:
            sash(m, w, s, BASE+.72+f*FLOOR, wide, 1.95, (key, i, f), out, False)


def main_block(m):
    r = REVEAL
    front, cherry = m.wall((-X+r, -Y+r), (X, -Y+r)), m.wall((-X+r, Y), (-X+r, -Y+r))
    for w in (front, cherry):
        w.panel(w.length/2, BASE, w.length, BELT-BASE, BUFF, 0)
    party = m.wall((X, -Y+r), (X, WING_Y))
    party.panel(party.length/2, 0, party.length, 36.8, RED, 0)
    party.panel(party.length/2, 36.8, party.length, ROOF-36.8, FADED, 0)
    party.panel(.64, BASE, 1.28, BELT-BASE, BUFF, .03)
    court = m.wall((X, WING_Y), (WING_X, WING_Y))
    side = m.wall((WING_X, WING_Y), (WING_X, Y))
    alley = m.wall((WING_X, Y), (-X+r, Y))
    for w in (court, side, alley):
        w.panel(w.length/2, 0, w.length, ROOF, RED, 0)
    alley.panel(alley.length-.8, BASE, 1.6, BELT-BASE, BUFF, .03)
    # The neighbour hides the party wall below about 24 m.
    plain_windows(m, party, (2.9, 6.1, 9.2, 12.3, 15.3), range(5, 13), 5)
    plain_windows(m, alley, (1.8, 5.1, 8.4, 11.6), range(0, 13), 6, 1.3)
    plain_windows(m, court, (1.3, 3.2), range(0, 13), 7)
    plain_windows(m, side, (10.2, 12.4, 14.6), range(0, 13), 8)
    m.cap([(-X+.4, -Y+.4), (X, -Y+.4), (X, WING_Y), (WING_X, WING_Y), (WING_X, Y), (-X+.4, Y)], ROOF, DECK)

    strip(m, .1, 0, 5.02, TERRA, False)
    strip(m, .42, 5.02, 5.5, TRIM, False)
    strip(m, .1, 5.5, 8.95, TERRA, False)
    strip(m, .5, 8.95, BASE, TRIM, False)
    strip(m, .28, BELT, BELT+.42, TRIM)
    strip(m, .06, BELT+.42, BELT+5.35, TERRA)
    strip(m, .17, BELT+5.35, BELT+5.76, TERRA)
    strip(m, .58, BELT+5.76, BELT+6.2, SHADE)
    strip(m, .92, BELT+6.2, 53.8, TRIM)
    strip(m, -.06, 53.8, ROOF+.56, TERRA)
    # Low copings on the party wall, court and alley edges.
    for a in ((X-.35, -Y+1.5, X, WING_Y), (WING_X, WING_Y-.35, X-.35, WING_Y),
              (WING_X-.35, WING_Y-.35, WING_X, Y), (-X+1.85, Y-.35, WING_X-.35, Y)):
        block(m, *a, ROOF, ROOF+.36, COPING)

    for n, k, a, b in ((9, 0, (-X, -Y), (X, -Y)), (8, 1, (-X, Y), (-X, -Y))):
        w = m.wall(a, b)
        street_wall(m, w, n, k)
        street_base(m, w, n, k)


def court_addition(m):
    """The hotel's 2010 stack in the crook of the L, above a low rear court."""
    block(m, WING_X, WING_Y, X, Y, 0, 5.35, RED, DECK)
    block(m, WING_X, WING_Y, 6.15, 2.35, 5.35, ROOF, PANEL, DECK)
    block(m, WING_X, 2.35, -.35, 4.65, 5.35, ROOF, PANEL, DECK)
    block(m, WING_X, 4.65, -.35, 7.95, 5.35, 50.4, PANEL, DECK)
    x0, y0, x1, y1 = -.35, 2.35, 13.85, 12.55
    block(m, x0, y0, x1, y1, 5.35, 54.3, RED, DECK)
    block(m, 4.95, y0, x1, y1, 54.3, 57.95, PANEL, DECK)
    for a in ((x0, y0, 4.95, y0+.25), (x0, y1-.25, 4.95, y1), (x0, y0+.25, x0+.25, y1-.25)):
        block(m, *a, 54.3, 57.7, PANEL)
    for a in ((4.95, y0, x1, y0+.3), (4.95, y1-.3, x1, y1), (x1-.3, y0+.3, x1, y1-.3), (4.95, y0+.3, 5.25, y1-.3)):
        block(m, *a, 57.95, 58.35, COPING)
    for y in (5.3, 9.5):
        m.box(2.55, y, 54.3, 3.3, 3.3, 2.5, UNIT, bottom=False)
        m.column(2.55, y, 56.8, 1.25, .6, DARK, 14 if m.detail else 8)
        if m.detail:
            for i in range(3):
                m.box(2.55, y, 57.41, 2.2, .24, .05, UNIT, angle=i*tau/6, bottom=False)
    south = m.wall((6.15, y0), (x1, y0))
    south.panel(south.length/2, 5.35, south.length, 52.6, PANEL, .03)
    plain_windows(m, south, (4.4, 6.2), range(0, 13), 9, 1.3, .07)
    plain_windows(m, m.wall((x1, y0), (x1, y1)), (1.9, 4.0, 6.2, 8.3), range(0, 13), 10, 1.3)
    plain_windows(m, m.wall((x1, y1), (x0, y1)), (1.7, 4.4, 9.4, 12.2), range(0, 13), 11, 1.3)
    for i, x in enumerate((-1.4, 1.6, 4.3, 7.2, 10.1, 13, 15.8)):
        m.box(x, 14.8, 5.35, 1.9, 1.5, (1.6, 2.5, 2)[i % 3], UNIT, bottom=False)


def rooftop(m):
    # Former club penthouse, with its own small cornice and round windows.
    x0, y0, x1, y1 = -6.85, -10.25, 6.55, -1.2
    block(m, x0, y0, x1, y1, ROOF, 59.35, TERRA, False)
    block(m, x0-.3, y0-.3, x1+.3, y1+.3, 59.35, 59.75, TRIM)
    m.box((x0+x1)/2, (y0+y1)/2, 59.35, x1-x0+.6, y1-y0+.6, .01, SHADE, top=False)
    block(m, x0, y0, x1, y1, 59.75, 60.05, TERRA, DECK)
    for a in ((x0, y0, x1, y0+.3), (x0, y1-.3, x1, y1), (x0, y0+.3, x0+.3, y1-.3), (x1-.3, y0+.3, x1, y1-.3)):
        block(m, *a, 60.05, 60.3, COPING)
    for w, n in ((m.wall((x0, y0), (x1, y0)), 4), (m.wall((x0, y1), (x0, y0)), 3)):
        for i in range(n):
            rosette(m, w, w.length*(i+.5)/n, 57.6, .42, .02)
    block(m, -4.45, -1.2, 6.15, 2.2, ROOF, 57.6, UNIT, DECK)
    for a, top in (((-17.3, -8.05, -14.3, -1.85), 56), ((-12.35, -3.9, -8.2, 2.2), 56.5), ((7.05, -10.35, 10.05, -4.4), 56.15)):
        block(m, *a, ROOF, top-.18, SHADE, False)
        block(m, a[0]-.15, a[1]-.15, a[2]+.15, a[3]+.15, top-.18, top, CANOPY)
    m.box(8.6, -1.1, ROOF, 1.9, 4.2, 1.85, UNIT, bottom=False)
    m.box(-.4, -13, ROOF, 1.6, 2.6, 1.85, UNIT, bottom=False)
    # Bent supply duct north of the vents.
    m.beam((-11, 8.7, 55.05), (-9, 4, 55.05), .55, UNIT, 4 if not m.detail else 6)
    m.beam((-9, 4, 55.05), (-9, 2.2, 55.05), .55, UNIT, 4 if not m.detail else 6)
    for x, y, h in ((-14, -10.6, .9), (4, -12, 1.8), (8, -12, 1.7), (12.3, -11, 1.6), (13.4, -8.4, .8), (-5.6, 13.1, 1.4), (12, -4.6, .8)):
        m.column(x, y, ROOF, .28, h-.35, UNIT, 8 if m.detail else 5, cap=False)
        m.column(x, y, ROOF+h-.35, .52, .35, UNIT, 10 if m.detail else 5, upper=.3)


def build(m):
    main_block(m)
    court_addition(m)
    rooftop(m)
