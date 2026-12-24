"""American Bank of Commerce Building · 610 West Fifth, Austin, Texas.

Local x follows West Fifth eastward, y runs up Rio Grande. The outline and
roof levels are surveyed. Opening sizes and storey lines are estimates.
"""
from art import ashlar, curtain, glass, metal, rectangle, window

PLACE = {'name': 'American Bank of Commerce Building',
 'at': [-97.7494418, 30.2692005],
 'angle': -18.0,
 'group': 'building',
 'order': 40,
 'view': [-3, -5, 9, 19.05, 54, 30],
 'detail': 62,
 'replace': [[0, 0, 3, 3]],
 'anchor': [0, 0, 24.8]}

W, D = 42.6, 39.2          # municipal outline
ROOF, TOP = 22.2, 22.7     # laser survey
BELT, FRIEZE = 8.1, 20.55  # estimated from the storey rhythm
DEEP = .24                 # reveal behind the precast piers

CREAM = "e7dcc6"
PINK = "c6a596"
JOINT = "cfc2ac"
STONE = ashlar("dccfb2")
FRAME = metal("b9c0c0")
DARK = "272b2e"
COPING = metal("76333d")
WHITE = "d2d1ca"

OFFICE = (17.65, 20.15)
GARAGE = [(14.45, 16.45), (11.45, 13.45), (8.55, 10.45)]
SOUTH = [-19.3+3.3*i for i in range(5)]+[6.1+3.3*i for i in range(5)]
LONG = [-17.65+3.21*i for i in range(12)]
OPEN = 1.9


def office_pane(face, i):
    """The same few rooms stay occupied at both scales."""
    return window("8d7758") if (i*5+face*3) % 11 in (2, 6) else glass("33424c")


def upper(m, f, face, bays, garage, panel=None):
    """Precast piers in front of recessed windows and rose spandrels.

    'garage' lists the bays that continue down through the parking levels.
    'panel' is the rose stair bay, given as centre and width.
    """
    mid = f.length/2
    height = FRIEZE-BELT
    cuts = [(mid+b-OPEN/2, mid+b+OPEN/2, i) for i, b in enumerate(bays)]
    if panel:
        cuts.append((mid+panel[0]-OPEN/2, mid+panel[0]+OPEN/2, None))
    cuts.sort()

    def slab(a, b, z, top, tint):
        # Front face sits on the surveyed outline.
        f.box((a+b)/2, z, b-a, DEEP, top-z, tint, -DEEP/2)

    edge = 0
    for a, b, _ in cuts+[(f.length, f.length, None)]:
        rose = panel and abs((edge+a)/2-mid-panel[0]) < panel[1]/2
        if rose:
            # Split the pier so the rose field stops at its own joint.
            left = (edge+a)/2 < mid+panel[0]
            seam = mid+panel[0]+(-1 if left else 1)*panel[1]/2
            slab(edge, seam, BELT, FRIEZE, CREAM if left else PINK)
            slab(seam, a, BELT, FRIEZE, PINK if left else CREAM)
        else:
            slab(edge, a, BELT, FRIEZE, CREAM)
        edge = b

    def pane(s, z, top, tint, louvre=False):
        f.panel(s, z, OPEN, top-z, tint, -DEEP+.03)
        if not m.detail:
            if louvre:
                f.panel(s, z, OPEN, (top-z)*.46, "7f8787", -DEEP+.06)
            return
        f.panel(s, z, .08, top-z, FRAME, -DEEP+.09)
        if louvre:
            for j in range(5):
                f.panel(s, z+.05+j*.19, OPEN, .10, FRAME, -DEEP+.13)
        else:
            for q in ((.33, .69) if top-z > 2.2 else (.5,)):
                f.panel(s, z+(top-z)*q, OPEN, .07, FRAME, -DEEP+.09)

    for a, b, i in cuts:
        s = (a+b)/2
        slab(a, b, OFFICE[1], FRIEZE, CREAM if i is not None else PINK)
        if i is None:
            pane(s, *OFFICE, glass("33424c"))
            for level in GARAGE:
                pane(s, *level, glass("33424c"))
            continue
        pane(s, *OFFICE, office_pane(face, i))
        if i in garage:
            slab(a, b, GARAGE[0][1], OFFICE[0], CREAM)
            for level in GARAGE:
                pane(s, *level, DARK, True)
        else:
            slab(a, b, BELT, OFFICE[0], CREAM)
        if m.detail:
            f.box(s, OFFICE[0]-.33, OPEN+.3, .22, .3, PINK, .09)
    if m.detail:
        for z in (11.0, 14.0, 17.0):
            edge = 0
            for a, b, i in cuts+[(f.length, f.length, None)]:
                if i is not None and i not in garage:
                    continue  # the joint runs on across a blank bay
                f.panel((edge+a)/2, z, a-edge, .09, JOINT, .04)
                edge = b


def tall(m, f, s, lit=False, door=False, width=1.9):
    """A two-storey ground window in its rose surround."""
    f.panel(s, -.4, width+.7, 7.0, PINK, .05)
    low = 3.2 if door else .55
    f.panel(s, low, width, 6.25-low, curtain("5d6b70") if lit else glass("303c43"), .09)
    if door:
        f.panel(s, -.2, width, 3.2, DARK, .09)
    if m.detail:
        f.panel(s, low, .09, 6.25-low, FRAME, .14)
        for z in ((3.2, 4.2, 5.2) if door else (1.9, 3.2, 4.5, 5.4)):
            f.panel(s, z, width, .09, FRAME, .14)


def portal(m, f, s, width, lobby=False):
    """Wide opening beneath a pale window grid. Garage lanes or bank entry."""
    f.panel(s, -.5, width+1.1, 7.35, PINK, .05)
    f.panel(s, -.5, width, 3.95, DARK, .09)
    f.panel(s, 3.45, width, 3.0, glass("3a464c"), .09)
    if lobby:
        # Glazed doors at the back of the corner entry.
        f.panel(s, .1, width*.46, 3.1, curtain("6c7475"), .13)
    f.box(s, 3.32, width, .2, .24, FRAME, .12)
    if m.detail:
        n = round(width/1.0)
        for j in range(n+1):
            f.panel(s-width/2+width*j/n, 3.5, .1, 2.95, FRAME, .15)
        for z in (4.45, 5.45, 6.38):
            f.panel(s, z, width, .1, FRAME, .16)
        if not lobby:
            f.box(s, 2.85, width*.62, .13, .16, "e9e6da", .22)


def ground(m, f, spans):
    """Solid rose plinth between the listed ground-floor openings."""
    edge = 0
    for a, b in sorted(spans)+[(f.length, f.length)]:
        if a-edge > .3:
            f.panel((edge+a)/2, -.6, a-edge, 2.35, PINK, .07)
            if m.detail:
                f.box((edge+a)/2, 1.7, a-edge, .2, .16, PINK, .08)
        edge = b


def solar(m):
    """Eight low rows inside the survey's raised rectangle."""
    x0, x1, y0, y1 = -11.4, 12.4, -6.5, 4.5
    blue = metal("35405a")
    if not m.detail:
        m.box((x0+x1)/2, (y0+y1)/2, ROOF, x1-x0, y1-y0, .22, blue, bottom=False)
        return
    pitch = (y1-y0)/8
    step = (x1-x0)/14
    for r in range(8):
        y = y0+r*pitch
        for c in range(14):
            a, b = x0+c*step+.05, x0+(c+1)*step-.05
            m.quad((a, y, ROOF+.09), (b, y, ROOF+.09),
                   (b, y+pitch-.18, ROOF+.29), (a, y+pitch-.18, ROOF+.29), blue)
        m.quad((x1, y+pitch-.18, ROOF), (x0, y+pitch-.18, ROOF),
               (x0, y+pitch-.18, ROOF+.29), (x1, y+pitch-.18, ROOF+.29), "aeb3b4")


def equipment(m):
    """Main air handlers and ducts, positioned from laser returns."""
    grey = "a7aba7"
    for x, y, w, d, top in [(-2, -16.35, 2.9, 5.0, 24.0), (2.7, -15.1, 3.6, 2.4, 23.5),
                            (3.1, -17.7, 6.4, 1.8, 23.8)]:
        m.box(x, y, ROOF, w, d, top-ROOF, grey, bottom=False)
    if not m.detail:
        return
    for x, y, w, d, top in [(-5, -14.6, 2.2, 1.7, 23.3), (-5, -17.8, 2.5, 1.5, 23.4),
                            (-7.9, -17.2, .9, 3.2, 23.1), (.5, -11.05, 4.2, .6, 23.0),
                            (17.5, 6, 1.7, 2.8, 23.3), (16, -9.5, .9, 3.8, 23.1),
                            (16, -4.2, .8, 2.2, 22.9)]:
        m.box(x, y, ROOF, w, d, top-ROOF, grey, bottom=False)
    for x, y, z in [(-2, -15.3, 24.0), (-2, -17.6, 24.0), (2.7, -15.1, 23.5)]:
        m.column(x, y, z, .85, .16, "59626a", 12)


def build(m):
    plan = rectangle(0, 0, W, D)
    core = rectangle(0, 0, W-2*DEEP, D-2*DEEP)
    m.prism(plan, -3, BELT, STONE, PINK)
    m.sides(core, BELT, core, FRIEZE, PINK)
    # Frieze, coping and the shallow white roof tray.
    rim = rectangle(0, 0, W-.9, D-.9)
    m.sides(plan, FRIEZE, plan, TOP-.16, PINK)
    m.sides(plan, TOP-.16, plan, TOP, COPING)
    m.cap(plan, TOP, COPING, holes=(rim[::-1],))
    m.sides(rim[::-1], ROOF, rim[::-1], TOP, WHITE)
    m.cap(rim, ROOF, WHITE)
    solar(m)
    equipment(m)

    south, east, north, west = m.walls(plan)
    ends = [0, 1, 2, 3, 8, 9, 10, 11]
    upper(m, south, 0, SOUTH, range(10), (0, 6.6))
    upper(m, west, 1, LONG, ends)
    # The alley elevation is an estimate.
    upper(m, north, 2, LONG, ends)
    # Party wall towards 600 West Fifth.
    east.box(D/2, BELT, D, DEEP, FRIEZE-BELT, CREAM, -DEEP/2)
    if m.detail:
        for z in (11.0, 14.0, 17.0):
            east.panel(D/2, z, D, .09, JOINT, .04)
        for j in range(1, 8):
            east.panel(D*j/8, BELT, .09, FRIEZE-BELT, JOINT, .045)

    for f in (south, west, north):
        f.box(f.length/2, BELT-.62, f.length+.2, .3, .62, PINK, .02)
        f.box(f.length/2, FRIEZE-.05, f.length+.16, .26, .2, "d3b5a4", .02)
        if m.detail:
            f.box(f.length/2, TOP-.62, f.length+.14, .24, .14, "d3b5a4", .02)
            n = 16 if f is south else 14
            for j in range(1, n):
                f.panel(f.length*j/n, FRIEZE+.15, .05, 1.4, "b08f81", .025)

    # Fifth Street: bank corner, banking hall, garage lobby and drive-through.
    c = W/2
    portal(m, south, c-17.1, 6.0, True)
    for u, lit in ((-12.7, True), (-9.4, False), (-6.1, True)):
        tall(m, south, c+u, lit)
    south.panel(c, -.6, 6.6, BELT-.05, PINK, .04)
    for u in (-1.7, 1.7):
        south.panel(c+u, -.3, 1.7, 3.3, DARK, .09)
    tall(m, south, c+6.1, door=True)
    tall(m, south, c+9.4, door=True)
    portal(m, south, c+16.35, 7.2)
    south.box(c+3.2, 3.32, 9.6, 1.9, .24, metal("50585a"), .95)
    ground(m, south, [(c-20.65, c-13.55), (c-14, c-11.4), (c-10.7, c-8.1),
                      (c-7.4, c-4.8), (c-3.3, c+3.3), (c+4.8, c+7.4),
                      (c+8.1, c+10.7), (c+12.2, c+20.5)])

    # Rio Grande: the wall runs north to south.
    c = D/2
    portal(m, west, c+LONG[1], 6.6)
    spans = [(c+LONG[1]-3.85, c+LONG[1]+3.85)]
    for i in range(3, 9):
        tall(m, west, c+LONG[i], i in (6, 8))
        spans.append((c+LONG[i]-1.3, c+LONG[i]+1.3))
    portal(m, west, c+16.1, 5.0, True)
    spans.append((c+13.05, c+19.15))
    ground(m, west, spans)
    ground(m, north, [])
    if m.detail:
        # Service doors are illustrative.
        for u in (9.5, 28.5):
            north.panel(u, .2, 2.4, 3, "8b8b85", .1)
        # Blank blade signs beside both vehicle entrances.
        for f, u in ((south, W-.75), (west, .75)):
            f.box(u, 3.5, .22, .85, 2.1, "ecebe5", .52)

    for f, u, radius in ((south, 4.2, 5), (south, W/2+3.2, 5), (south, W/2+16.3, 6),
                         (west, D/2+LONG[1], 5)):
        x, y = f.xy(u, 1.1)
        m.light(x, y, 3.0, radius, "ffc689")
