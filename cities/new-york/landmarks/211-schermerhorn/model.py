"""A grey brick loft-style front, with arched windows at its foot and crown."""
from math import cos, sin, pi
from art import (brick, ashlar, glass, clear_glass, window, warm, metal, pavers,
                 masonry, washed)
from details import planter, shrub

PLACE = dict(name="211 Schermerhorn", at=[-73.985319, 40.6889856], angle=-27.1,
             group="tower", order=214, detail=58, view=[0, -12, 25, 18.75, 50, 32],
             anchor=[0, -6, 53.5], replace=[[0, 0, 8, 8]])

# The survey rectangle is 23.03 by 32.25 m. Upper floors stop short of the lot.
W, FRONT, REAR = 23.03, -16.12, 16.12
BACK = 4.38
# Rooftop volumes sit on simple thirds of the surveyed frontage and block depth.
THIRD, DEEP = W/3, (BACK-FRONT)/3
GROUND, SECOND, STOREY = 3.95, 7.25, 2.95
CROWN = SECOND + 11*STOREY
ROOF, PARAPET, TOP = 42.9, 44.1, 52.43

BRICK = brick("d3ccc3")
STONE = ashlar("ebe3d4")
TRIM = "eee9df"
FRAME = metal("343b43")
CORNICE = metal("2d333b")
DARK = [glass("3d5062"), glass("475c6d"), glass("384a5b")]
LIT = [window("6d7170"), warm("77706a"), window("596a74")]
BAYS, MARGIN, OPEN = 6, .52, 2.66
RECESS = -.27


def ring(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def pane(side, floor, bay):
    """The same few rooms are awake at both scales."""
    n = (floor*7 + bay*5 + side*4 + (floor*floor*3 + bay*bay*floor) % 11) % 19
    return LIT[n % 3] if n in (2, 7, 12, 16) else DARK[(floor*2+bay) % 3]


def arch(s, z, h, rise=1.12, n=10):
    """A flattened arch with tight shoulders, listed left to right."""
    pts = []
    for i in range(n+1):
        a = pi*(1-i/n)
        c = cos(a)
        pts.append((s+OPEN/2*(1 if c > 0 else -1)*abs(c)**.8,
                    z+h-rise+rise*max(0, sin(a))**.8))
    return pts


def opening(w, s, z, h, base, top, wide, fill, wall, arched=False):
    """One bay of wall around a recessed steel-framed window."""
    m = w.model
    l, r = s-OPEN/2, s+OPEN/2
    if arched:
        curve = arch(s, z, h, n=10 if m.detail else 6)
    else:
        curve = [(l, z+h), (r, z+h)]
    if not m.detail:
        # Slightly smaller panes stand in for the area the steel bars cover,
        # so brightness holds steady when the detail changes.
        if arched:
            fan(w, [(s+(x-s)*.9, y-.08) for x, y in curve], z+.08, fill, .05)
        else:
            w.panel(s, z+.08, OPEN*.9, h-.16, fill, .05)
        return
    a, b = s-wide/2, s+wide/2
    def flat(x0, z0, x1, z1):
        m.quad(w.pt(x0, z0), w.pt(x1, z0), w.pt(x1, z1), w.pt(x0, z1), wall)
    flat(a, base, b, z)
    flat(a, z, l, top)
    flat(r, z, b, top)
    for (x0, z0), (x1, z1) in zip(curve, curve[1:]):
        m.quad(w.pt(x0, z0), w.pt(x1, z1), w.pt(x1, top), w.pt(x0, top), wall)
    # Reveals run clockwise around the opening so that they face inwards.
    edge = [(l, z)] + curve + [(r, z)] if arched else [(l, z), *curve, (r, z)]
    for (x0, z0), (x1, z1) in zip(edge, edge[1:]):
        if abs(x0-x1)+abs(z0-z1) > .001:
            m.quad(w.pt(x0, z0, RECESS), w.pt(x1, z1, RECESS), w.pt(x1, z1),
                   w.pt(x0, z0), TRIM if arched else wall)
    fan(w, curve, z, fill, RECESS)
    w.box(s, z-.13, OPEN+.16, .42, .13, TRIM, -.09)
    if arched:
        # A narrow raised limestone moulding follows the curve.
        c = z+h*.45
        rim = [(l, z)] + curve + [(r, z)]
        def grow(p):
            return (s+(p[0]-s)*1.1, max(z, c+(p[1]-c)*1.085))
        for p, q in zip(rim, rim[1:]):
            m.quad(w.pt(*p, .055), w.pt(*q, .055), w.pt(*grow(q), .055),
                   w.pt(*grow(p), .055), TRIM)
    # Four lights across and four up, with a heavier casement pair.
    bar = RECESS+.05
    def height(x):
        if not arched:
            return h
        for p, q in zip(curve, curve[1:]):
            if p[0] <= x <= q[0]:
                return p[1]+(q[1]-p[1])*(x-p[0])/max(.001, q[0]-p[0])-z
        return h
    for u, t in ((-.27, .11), (0, .055), (.27, .11)):
        x = s+u*OPEN
        w.panel(x, z, t, height(x)-.01, FRAME, bar)
    for v, t in ((.24, .10), (.49, .055), (.745, .055)):
        w.panel(s, z+v*h-t/2, OPEN*(.94 if arched and v > .7 else 1), t, FRAME, bar)


def fan(w, curve, z, fill, out):
    m = w.model
    for (x0, z0), (x1, z1) in zip(curve, curve[1:]):
        m.quad(w.pt(x0, z, out), w.pt(x1, z, out), w.pt(x1, z1, out),
               w.pt(x0, z0, out), fill)


def elevation(w, side, first):
    """Six equal bays. The street and garden faces share one rhythm."""
    m = w.model
    pitch = (w.length-2*MARGIN)/BAYS
    if m.detail:
        for x in (MARGIN/2, w.length-MARGIN/2):
            w.panel(x, first, MARGIN, PARAPET-first, BRICK, 0)
        w.panel(w.length/2, ROOF-.15, w.length-2*MARGIN, PARAPET-ROOF+.15, BRICK, 0)
    else:
        w.panel(w.length/2, first, w.length, PARAPET-first, BRICK, 0)
    for j in range(BAYS):
        s = MARGIN+pitch*(j+.5)
        if first < SECOND:
            opening(w, s, GROUND+.62, 2.38, GROUND, SECOND, pitch,
                    pane(side, 2, j), BRICK)
        for k in range(11):
            base = SECOND+k*STOREY
            opening(w, s, base+.5, 2.13, base, base+STOREY, pitch,
                    pane(side, k+3, j), BRICK)
        opening(w, s, CROWN+.48, 2.56, CROWN, ROOF-.15, pitch,
                pane(side, 14, j), BRICK, side == 0)


def street(m, w):
    """Limestone base: three wide shopfronts below six arched windows."""
    pitch = (w.length-2*MARGIN)/BAYS
    if m.detail:
        for x in (MARGIN/2, w.length-MARGIN/2):
            w.panel(x, GROUND, MARGIN, SECOND-GROUND, STONE, 0)
    else:
        w.panel(w.length/2, GROUND, w.length, SECOND-GROUND, STONE, 0)
    for j in range(BAYS):
        opening(w, MARGIN+pitch*(j+.5), GROUND+.42, 2.42, GROUND, SECOND, pitch,
                pane(0, 2, j), STONE, True)
    # Recessed shop glass between four broad stone piers.
    span = 2*pitch
    w.panel(w.length/2, 0, w.length, GROUND, FRAME, -.42)
    for i in range(4):
        x = MARGIN+span*i
        width = 1.04
        x = min(max(x, width/2), w.length-width/2)
        w.box(x, 0, width, .44, GROUND, STONE, -.2)
    w.panel(w.length/2, GROUND-.12, w.length, .12, STONE, .021)
    for i in range(3):
        s = MARGIN+span*(i+.5)
        inner = span-1.12
        w.box(s, 2.98, inner, .2, .84, CORNICE, -.27)
        for j in range(4):
            tone = warm("a28e74") if (i, j) in ((0, 1), (1, 0), (1, 2), (2, 2)) else DARK[j % 3]
            w.panel(s+(j-1.5)*inner/4, .42 if i != 1 else .12, inner/4-.13,
                    2.48 if i != 1 else 2.78, tone, -.36)
    # A flat metal canopy marks the residential door.
    w.box(w.length/2, 3.2, span-.15, 1.75, .46, CORNICE, .85)
    if m.detail:
        for x in (-1, 1):
            a = w.xy(w.length/2+x*3.25, .65)
            m.column(*a, .02, .28, .82, FRAME, 8, .38)
            shrub(m, *a, .8, .42, "4d7049", 7)
        for x in (-2, 2):
            m.light(*w.pt(w.length/2+x, 2.95, .9), 3.4, "ffc988")
    # Shadow line between the stone base and brick shaft.
    w.box(w.length/2, SECOND-.11, w.length, .2, .24, STONE, .06)


def cornice(m, w):
    """A dark cove sweeping out over the pavement, with closed ends."""
    curve = [(.03, 42.86), (.14, 43.1), (.24, 43.5), (.46, 43.86), (.82, 44.02), (.82, 44.28)]
    if not m.detail:
        curve = [curve[i] for i in (0, 2, 4, 5)]
    n = w.length
    for (a, z), (b, h) in zip(curve, curve[1:]):
        m.quad(w.pt(0, z, a), w.pt(n, z, a), w.pt(n, h, b), w.pt(0, h, b), CORNICE)
        m.quad(w.pt(0, z, 0), w.pt(0, z, a), w.pt(0, h, b), w.pt(0, h, 0), CORNICE)
        m.quad(w.pt(n, z, a), w.pt(n, z, 0), w.pt(n, h, 0), w.pt(n, h, b), CORNICE)
    m.quad(w.pt(0, 44.28, .82), w.pt(n, 44.28, .82), w.pt(n, 44.28, -.36),
           w.pt(0, 44.28, -.36), metal("58616a"))
    m.quad(w.pt(n, PARAPET, -.36), w.pt(0, PARAPET, -.36),
           w.pt(0, 44.28, -.36), w.pt(n, 44.28, -.36), CORNICE)


def coping(m, outer, inner, floor, z, inside, cap):
    """The flat top and inner face of a parapet around a sunken roof."""
    m.cap(outer, z, cap, [inner])
    back = inner[::-1]
    m.sides(back, floor, back, z, inside)


def tower(m):
    plan = ring(-W/2, FRONT, W/2, BACK)
    front, east, rear, west = m.walls(plan)
    elevation(front, 0, SECOND)
    street(m, front)
    elevation(rear, 1, GROUND)
    # Party walls. A few high rooms look west above the lower street wing.
    for w in (east, west):
        w.panel(w.length/2, 0, w.length, PARAPET, BRICK, 0)
    for k in range(8, 12):
        for j, s in enumerate((west.length-3.1, west.length-8.2)):
            z = SECOND+k*STOREY+.5
            west.panel(s, z, 1.9, 2.05, pane(2, k+3, j), .05)
            if m.detail:
                west.panel(s, z, .08, 2.05, FRAME, .08)
                west.panel(s, z+1.0, 1.9, .07, FRAME, .08)
                west.box(s, z-.12, 2.05, .16, .12, TRIM, .07)
    inner = ring(-W/2+.36, FRONT+.36, W/2-.36, BACK-.36)
    m.cap(inner, ROOF, pavers("c9c2b4"))
    coping(m, plan, inner, ROOF, PARAPET, masonry("a8a39c"), "cbc6bc")
    cornice(m, front)
    # Small garden balconies at two of the six bays.
    pitch = (W-2*MARGIN)/BAYS
    for k in range(11):
        for j in (1, 4):
            s, z = MARGIN+pitch*(j+.5), SECOND+k*STOREY
            rear.box(s, z+.12, 3.1, 1.35, .2, "aaa7a1", .69)
            if m.detail:
                rear.box(s, z+1.3, 3.1, .06, .06, FRAME, 1.33)
                rear.panel(s, z+.36, 3.02, .94, clear_glass("9fb4bb"), 1.33)
                for x in (-1.52, 1.52):
                    rear.box(s+x, z+.32, .05, 1.3, 1.02, FRAME, .69)


def garden(m):
    """The single-storey rear extension fills out the recorded footprint."""
    plan = ring(-W/2, BACK, W/2, REAR)
    top = GROUND+.85
    for w in m.walls(plan)[1:]:
        w.panel(w.length/2, 0, w.length, top, BRICK, 0)
    inner = ring(-W/2+.3, BACK, W/2-.3, REAR-.3)
    m.cap(inner, GROUND, pavers("aaa598"))
    for a, b in ((inner[1], inner[2]), (inner[2], inner[3]), (inner[3], inner[0])):
        m.quad((*b, GROUND), (*a, GROUND), (*a, top), (*b, top), masonry("a8a39c"))
    for box in ((-W/2+.15, 0), (W/2-.15, 0)):
        m.box(box[0], (BACK+REAR)/2, top, .3, REAR-BACK, .06, "cbc6bc", bottom=False)
    m.box(0, REAR-.15, top, W-.6, .3, .06, "cbc6bc", bottom=False)
    m.box(0, REAR-1.15, GROUND, W-3, 1.2, .55, "776f65", top="5e7d4c", bottom=False)
    m.box(0, 9.2, GROUND, .22, 9, 1.65, "8c7662", bottom=False)
    if m.detail:
        for i in range(8):
            shrub(m, -8.7+i*2.5, REAR-1.15, GROUND+.5, .62+.1*(i % 3), "5c8050", 7)


def penthouse(m):
    """Lift overrun and an open-topped plant screen above roof terraces."""
    panel, light = metal("aeb4b7"), metal("c7cbca")
    # Taller rear enclosure, open to the sky with a chiller inside.
    x0, x1, y0, y1 = -THIRD/2, THIRD/2, BACK-DEEP, BACK-.4
    plan = ring(x0, y0, x1, y1)
    m.sides(plan, ROOF, plan, TOP, panel)
    inner = ring(x0+.25, y0+.25, x1-.25, y1-.25)
    m.cap(inner, TOP-2.4, "565b5e")
    coping(m, plan, inner, TOP-2.4, TOP, metal("7d868b"), light)
    m.box(0, (y0+y1)/2, TOP-2.4, 2.5, 4.2, 1.75, washed("e2e1d9"), bottom=False)
    for y in ((y0+y1)/2-1.05, (y0+y1)/2+1.05):
        m.column(0, y, TOP-.65, .82, .16, "4b555c", 12 if m.detail else 8)
    # The lower front half holds the stair and lift lobby.
    low = 47.15
    lobby = FRONT+DEEP
    plan = ring(x0, lobby, x1, y0)
    m.sides(plan, ROOF, plan, low, washed("c3bfb7"))
    inner = ring(x0+.25, lobby+.25, x1-.25, y0)
    m.cap(inner, low-.55, "bdbab2")
    coping(m, plan, inner, low-.55, low, "a9a59d", light)
    for x, y, a, b, h in ((-2.7, -7.2, 1.9, 1.3, 1.1), (.6, -7.0, 1.5, 1.8, 1.35),
                          (1.7, -4.1, 1.5, 1.3, .95), (-2.4, -4.2, 1.2, 1.7, .8)):
        m.box(x, y, low-.55, a, b, h, metal("9ca6aa"), bottom=False)
    if m.detail:
        for x in (-1.0, 2.7):
            m.column(x, -5.6, low-.55, .22, 1.2, metal("8b959a"), 8)
        for w in m.walls(ring(x0, y0, x1, y1)):
            # Coarse corrugation reads as a screen without fine stripes.
            for i in range(int(w.length/.98)):
                w.box(.5+i*.98, max(low, 47.2), .14, .12, TOP-47.3, light, .05)
        front = m.wall((x0, lobby), (x1, lobby))
        for x, tone in ((THIRD*.2, DARK[0]), (THIRD*.5, warm("8d7a62")), (THIRD*.8, DARK[1])):
            front.panel(x, ROOF+.08, 1.5, 2.25, tone, .04)
    # Paired condenser rows occupy the east side of the roof.
    mid = BACK-(BACK-FRONT)/4
    for x in (THIRD-1.05, THIRD+1.05):
        m.box(x, mid, ROOF, 1.5, 9.6, .35, "626a6e", bottom=False)
        if m.detail:
            for i in range(7):
                y = mid+(i-3)*1.34
                m.box(x, y, ROOF+.35, 1.36, 1.12, 1.4, metal("a7b0b2"), bottom=False)
                m.column(x, y, ROOF+1.75, .43, .07, "434c52", 8)
        else:
            m.box(x, mid, ROOF+.35, 1.36, 9.4, 1.4, metal("8d9699"), bottom=False)


def terraces(m):
    """Private and shared terraces are divided by low pale walls."""
    pale = "ddd9cf"
    for x, y, a, b in ((-THIRD/2, FRONT+DEEP/2+.4, .24, DEEP-.8),
                       (THIRD/2, FRONT+DEEP/2+.4, .24, DEEP-.8),
                       (THIRD, FRONT+DEEP, THIRD-.8, .24),
                       (0, FRONT+DEEP*.75, THIRD*.6, .24)):
        m.box(x, y, ROOF, a, b, 1.45, pale, bottom=False)
    # A slim metal guard rises behind the street cornice.
    for y, x0, x1 in ((FRONT+.62, -W/2+.5, W/2-.5),):
        m.box((x0+x1)/2, y, 45.0, x1-x0, .07, .07, FRAME)
        if m.detail:
            for i in range(9):
                m.box(x0+(x1-x0)*i/8, y, ROOF, .06, .06, 2.1, FRAME, bottom=False)
    for x, y, a in ((-10.4, -6, 7.5), (-10.4, 1.2, 4.0)):
        m.box(x, y, ROOF, .8, a, .6, "6f675d", top="5e7d4c", bottom=False)
    if not m.detail:
        return
    for i in range(7):
        shrub(m, -10.4, -9.1+i*1.95, ROOF+.55, .5+.08*(i % 3), "5c8050", 7)
    for x, y in ((-7.4, -12.6), (0, -13.2), (8.2, -12.4)):
        m.box(x, y, ROOF+.68, 1.9, .95, .08, "806b55")
        m.box(x, y, ROOF, .5, .4, .68, "4c4f50", bottom=False)
        for u in (-.6, .6):
            for v in (-.85, .85):
                m.box(x+u, y+v, ROOF, .5, .46, .5, "57666d", bottom=False)
    m.box(-8.1, -2, ROOF, 2.6, .9, .55, "66757b", bottom=False)
    m.box(-8.1, -1.65, ROOF+.55, 2.6, .22, .38, "66757b", bottom=False)
    for x, y in ((-5.4, -14.6), (3.2, -14.5), (10.3, -14.4)):
        planter(m, x, y, ROOF, .5)


def build(m):
    # Close the narrow strip between the lot line and the survey sidewalk.
    with m.drape():
        m.cap(ring(-W/2, FRONT-1.15, W/2, FRONT+.45), .06, pavers("e4ddd0"))
    tower(m)
    garden(m)
    penthouse(m)
    terraces(m)
