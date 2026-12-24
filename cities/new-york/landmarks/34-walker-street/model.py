"""34 Walker Street: an L-shaped 1868 cast-iron loft joined to a 2026 corner."""
from math import cos, pi, sin

from art import brick, glass, leaf, metal, warm, window

PLACE = dict(name="34 Walker Street", at=[-74.0040431, 40.7195226], angle=-31.015,
             group="building", view=[0, 0, 14, 19.3, 58, 50],
             anchor=[0, 0, 31], detail=52,
             replace=[[0, 0, 15, 22]])

# Local +x follows Walker Street east, -y faces Walker, -x faces Church.
W, S, E, N = -7.835, -11.265, 7.835, 11.265
IX, IY = .235, 2.19            # inside corner between the loft and the infill
FLOORS = [0, 5.2, 9.6, 13.9, 18.0, 21.9]
CORNICE, ROOF, PARAPET = 23.8, 25.9, 26.5
WALK_T, CHURCH_T = S + 2.7, W + 2.7   # back edges of the two planted terraces

IRON = "e9dec3"
IRON_TRIM = "f3ead4"
GREEN = metal("2f5149")
LIME = "cfc7b8"
LIME_LIGHT = "dbd4c6"
BRONZE = metal("6b5140")
DARK = metal("2b3034")
WALL = brick("a07a62")
DECK = "b9b3a8"
GRAVEL = "a39f97"
PANE = ("3d4f5a", "465a66", "364650")


def pane(floor, bay, side):
    """The same scattered rooms are occupied at both levels of detail."""
    k = (floor*37 + bay*53 + side*71 + floor*bay*19) % 23
    if k in (3, 11):
        return warm("8d8a7c")
    if k in (7, 18):
        return window("7d8588")
    return glass(PANE[k % 3])


def arched_plate(m, wall, s, z, top, pitch, w, spring, out, back):
    """Cast front around one round-headed opening, with a shadowed reveal."""
    n = 8 if m.detail else 5
    r = w/2
    pts = [(s - r*cos(pi*i/n), spring + r*sin(pi*i/n)) for i in range(n+1)]
    for (a, b), (c, d) in zip(pts, pts[1:]):
        m.quad(wall.pt(a, b, out), wall.pt(c, d, out),
               wall.pt(c, top, out), wall.pt(a, top, out), IRON)
        m.quad(wall.pt(a, b, back), wall.pt(c, d, back),
               wall.pt(c, d, out), wall.pt(a, b, out), IRON_TRIM)
    side = (pitch-w)/2
    for q, inner in ((s-r-side/2, 1), (s+r+side/2, -1)):
        wall.panel(q, z, side, top-z, IRON, out)
        e = q + inner*side/2
        near, far = (out, back) if inner > 0 else (back, out)
        m.quad(wall.pt(e, z, near), wall.pt(e, z, far),
               wall.pt(e, spring, far), wall.pt(e, spring, near), IRON_TRIM)


def loft(m, wall, side):
    """Five storeys, three bays. The wall line is the glass plane."""
    L, out = wall.length, .3
    edge = .42
    pitch = (L - 2*edge)/3
    mid = lambda i: edge + (i+.5)*pitch
    # Storefront: end piers, two round columns and glazed doors.
    for s in (edge/2, L-edge/2):
        wall.box(s, 0, edge, .34, CORNICE-1.9, IRON, .17)
    for i in range(3):
        lit_shop = i == 1 and side == 0
        wall.panel(mid(i), 0, pitch, 4.35, DARK, .05)
        wall.panel(mid(i), .75, pitch-.7, 2.45, warm("a08d6c") if lit_shop
                   else glass("46545a"), .1)
        if m.detail:
            wall.panel(mid(i), .5, .14, 2.7, DARK, .15)
            wall.panel(mid(i), 3.32, pitch-.7, .1, BRONZE, .13)
    for i in (1, 2):
        m.column(*wall.xy(edge+i*pitch, .14), 0, .17, 4.35, IRON_TRIM,
                 10 if m.detail else 6, cap=False)
    wall.box(L/2, 4.35, L, .36, .6, IRON, .18)
    if side == 0:
        wall.box(mid(1), 3.35, pitch*.95, 1.1, .16, BRONZE, .8)

    for f in range(1, 5):
        z, top = FLOORS[f], FLOORS[f+1]
        h = top - z
        w = pitch*.80
        spring = z + h - .72 - w/2
        wall.box(L/2, z-.25, L, .62, .27, IRON_TRIM, .27)
        for i in range(3):
            s = mid(i)
            paint = pane(f, i, side)
            wall.arch(s, z+.02, w, spring+w/2-z, paint, .06, 8 if m.detail else 5)
            arched_plate(m, wall, s, z, top-.23, pitch, w, spring, out, .05)
            if m.detail:
                wall.panel(s, z, .09, spring+w/2-z-.04, DARK, .11)
                wall.panel(s, z+(spring-z)*.62, w, .1, DARK, .12)
                # Keystone with a shallow face.
                wall.box(s, spring+w/2-.1, .26, .16, .5, IRON_TRIM, out+.05)
        if m.detail:
            for i in range(4):
                q = edge+i*pitch
                q = min(max(q, edge+.16), L-edge-.16)
                wall.box(q, z, .2, .12, spring-z, IRON_TRIM, out+.05)
                wall.box(q, spring-.14, .38, .2, .16, IRON_TRIM, out+.07)
        # Small retained iron balconies on the lobby front.
        if side == 0:
            s, bw = mid(1), pitch*.98
            wall.box(s, z-.02, bw, .75, .07, DARK, .68)
            if m.detail:
                for q in range(9):
                    wall.box(s+(q/8-.5)*bw, z+.05, .035, .035, .9, DARK, 1.03)
                wall.box(s, z+.93, bw, .05, .05, DARK, 1.03)
                for q in (-.5, .5):
                    wall.box(s+q*bw, z+.93, .05, .7, .05, DARK, .68)

    # Dark green bracketed cornice at the measured eaves height.
    base = FLOORS[5]-.2
    wall.box(L/2, base, L, .5, 1.35, GREEN, .25)
    wall.box(L/2, base+1.35, L+.1, 1.0, .3, GREEN, .5)
    wall.box(L/2, base+1.65, L+.2, 1.2, CORNICE-base-1.65, GREEN, .6)
    for i in range(4):
        wall.box(min(max(edge+i*pitch, .2), L-.2), base-.25, .3, .85, 1.6, GREEN, .42)
    if m.detail:
        for i in range(3):
            for q in (-.25, 0, .25):
                wall.box(mid(i)+q*pitch, base+.85, .18, .7, .5, GREEN, .36)


def infill(m, wall, bays, side):
    """Limestone grid in front of deep bronze windows. Wall line is the glass."""
    L, out, end = wall.length, .45, .72
    pitch = (L-end)/bays
    tops = FLOORS[1:] + [ROOF]
    for i in range(bays+1):
        wide = end if i in (0, bays) else .46
        wall.box(end/2+i*pitch, 0, wide, out, ROOF-.6, LIME, out/2)
    for f, (z, top) in enumerate(zip(FLOORS, tops)):
        band = .62 if f < 5 else .9
        wall.box(L/2, top-band, L, out+.06, band, LIME, out/2+.03)
        for i in range(bays):
            s = end/2+(i+.5)*pitch
            w = pitch-.46
            low = z+(.55 if f == 0 else .05)
            head = top-band-(.5 if f == 0 else .22)
            wall.panel(s, z, w, top-band-z, BRONZE, .03)
            if f == 0:
                paint = warm("a4906e") if (i+side*2) % 4 == 1 else glass("48575e")
            else:
                paint = pane(f, i+3, side+2)
            wall.panel(s, low, w-.28, head-low, paint, .08)
            if m.detail:
                wall.panel(s+(0 if f else w*.12), low, .09, head-low, BRONZE, .13)
                if f == 0:
                    for q in range(3):
                        wall.panel(s, head+.1+q*.13, w-.1, .05, DARK, .09)
                    wall.box(s, .02, w-.1, .3, .5, leaf("4f6b42"), .2)
                else:
                    wall.panel(s, head-(head-low)*.27, w-.28, .07, BRONZE, .13)
                    # Bronze guard: top rail and widely spaced uprights.
                    wall.box(s, z+1.0, w, .05, .06, BRONZE, .3)
                    for q in range(7):
                        wall.panel(s+(q/6-.5)*(w-.08), z, .04, 1.0, BRONZE, .3)


def planter(m, x, y, w, d):
    m.box(x, y, 22.6, w, d, .75, LIME, bottom=False)
    m.box(x, y, 23.35, w-.15, d-.15, .85, leaf("55713f"), bottom=False)


def build(m):
    # Glass planes sit behind the lot line so the fronts have real depth.
    g, c = .3, .45
    # Old loft wings, up to the terrace level measured before the enlargement.
    m.prism([(IX, S+g), (E, S+g), (E, N), (W+g, N), (W+g, IY), (IX, IY)],
            0, 22.6, WALL, cap=DECK)
    # New corner.
    m.prism([(W+c, S+c), (IX, S+c), (IX, IY), (W+c, IY)], 0, ROOF, LIME, cap=False)
    # Sixth storey, set back behind both loft cornices.
    m.prism([(IX, WALK_T), (E, WALK_T), (E, N), (CHURCH_T, N), (CHURCH_T, IY), (IX, IY)],
            22.6, ROOF, LIME_LIGHT, cap=False)

    loft(m, m.wall((IX, S+g), (E, S+g)), 0)
    loft(m, m.wall((W+g, N), (W+g, IY)), 1)
    infill(m, m.wall((W+c, S+c), (IX, S+c)), 3, 0)
    infill(m, m.wall((W+c, IY), (W+c, S+c)), 6, 1)
    # Stone returns close the ends of the recessed corner front.
    m.box(W+c/2, S+c/2, 0, c, c, ROOF-.6, LIME, bottom=False)

    # Terrace glazing, planting and loft parapets.
    for wall, bays, side in ((m.wall((IX, WALK_T), (E, WALK_T)), 3, 4),
                             (m.wall((CHURCH_T, N), (CHURCH_T, IY)), 3, 5)):
        p = wall.length/bays
        wall.panel(wall.length/2, 22.65, wall.length-.3, 2.65, BRONZE, .03)
        for i in range(bays):
            wall.panel((i+.5)*p, 22.75, p-.35, 2.4, pane(5, i, side), .08)
    planter(m, (IX+E)/2, S+1.0, E-IX-.7, .75)
    planter(m, W+1.0, (IY+N)/2, .75, N-IY-.7)
    m.box(E-.15, (S+WALK_T)/2+.2, 22.6, .3, WALK_T-S-.4, 1.15, WALL, top=LIME, bottom=False)
    m.box((W+CHURCH_T)/2+.2, N-.15, 22.6, CHURCH_T-W-.4, .3, 1.15, WALL, top=LIME, bottom=False)

    # One roof deck follows the stepped upper plan, with a projecting coping.
    deck = [(W+.1, S+.1), (IX, S+.1), (IX, WALK_T), (E, WALK_T), (E, N),
            (CHURCH_T, N), (CHURCH_T, IY), (W+.1, IY)]
    m.cap(deck, ROOF+.05, DECK)
    for k, wall in enumerate(m.walls(deck)):
        street = k in (0, 7)
        d = .5 if street else .28
        wall.box(wall.length/2, ROOF-(.6 if street else .15), wall.length, d,
                 PARAPET-ROOF+(.6 if street else .15), LIME_LIGHT,
                 out=(-d/2+.1 if street else -d/2))
    for k in (0, 7):
        wall = m.walls(deck)[k]
        wall.box(wall.length/2+(-.09 if k == 0 else .09), PARAPET-.22, wall.length+.34,
                 .7, .24, LIME_LIGHT, .03)

    # Rooftop pavilion: glazed to both streets, masonry core on the lot side.
    x0, x1, y0, y1 = -2.3, 6.2, -1.6, 7.4
    z, top = ROOF+.05, 28.85
    m.prism([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], z, top, LIME, cap=False)
    m.box((x0+x1)/2, (y0+y1)/2, top, x1-x0+1.1, y1-y0+1.1, .32, BRONZE, top=GRAVEL)
    for wall, bays, side in ((m.wall((x0, y0), (x1, y0)), 4, 6),
                             (m.wall((x0, y1), (x0, y0)), 4, 7)):
        p = wall.length/bays
        wall.panel(wall.length/2, z+.2, wall.length, top-z-.2, BRONZE, .03)
        for i in range(bays):
            wall.panel((i+.5)*p, z+.35, p-.18, top-z-.55,
                       warm("8d8a7c") if (i, side) == (2, 6) else glass(PANE[i % 3]), .08)
    # Mechanical box and louvred screen. These set the maximum height.
    zt = top+.32
    m.box(1.2, 3.2, zt, 2.5, 2.6, 1.25, "d8d6cf", bottom=False)
    m.box(4.0, 3.6, zt, 1.7, 2.8, .85, metal("9ba1a2"), bottom=False)
    screen = [(-.5, 1.2), (5.4, 1.2), (5.4, 6.0), (-.5, 6.0)]
    for wall in m.walls(screen):
        for q in ((.15, .5, .85, 1.2) if m.detail else (.3, 1.05)):
            wall.box(wall.length/2, zt+q-(0 if m.detail else .1), wall.length, .06,
                     .15 if m.detail else .3, metal("b9bdbb"))
    for x, y in screen:
        m.box(x, y, zt, .1, .1, 1.35, metal("9ba1a2"), bottom=False)
    if m.detail:
        for x in (3.6, 4.4):
            for y in (2.9, 4.3):
                m.column(x, y, zt+.85, .32, .1, DARK, 10)
        # Terrace and roof furniture kept low, plus drains and vents.
        for x, y in ((-5.6, -8.2), (-3.0, -8.6), (-5.4, -4.6)):
            m.box(x, y, ROOF+.05, 1.5, .7, .45, leaf("5b7645"), bottom=False)
        for x, y in ((6.9, 9.6), (4.8, 9.9), (.4, 9.7)):
            m.column(x, y, ROOF+.05, .16, .7, metal("a4a8a6"), 8)
