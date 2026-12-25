"""Westminster Abbey. The church axis is local X, with the west front at -X."""
from math import atan2, cos, hypot, pi, sin, tau
from art import ashlar, brass, circle, edges, glass, metal, pavers, rectangle, standing_seam, warm, washed, window

# The plan steps around St Margaret's and stops at the cloister walks.
OUTLINE = [(-87, -16), (-74.5, -16), (-74.5, -17.6), (-58, -17.6), (-58, -21.8),
           (-14, -21.8), (-14, -34.5), (-5, -34.5), (-5, -37.2), (8.4, -37.2), (8.4, -51.6), (17.2, -58.6),
           (31.4, -58.6), (40.8, -47), (40.8, -33.2), (38.6, -31.2), (31.4, -31.6),
           (30.4, -29), (32.6, -25.4), (32.4, -20.4), (36.4, -19), (40.4, -15.8),
           (69.4, -13.6), (78.4, -6.2), (78.4, 6.2), (69.4, 13.6), (45, 14.2),
           (42, 16.6), (30, 21.8), (21.4, 21.8), (21.4, 36.6), (-13.8, 36.6),
           (-13.8, 17.4), (-74.5, 17.4), (-74.5, 16), (-87, 16)]


def grow(ring, d):
    """Offset each edge, keeping the paving a fixed distance beyond the walls."""
    out = []
    for (a, b), (c, e), (f, g) in zip(ring[-1:]+ring[:-1], ring, ring[1:]+ring[:1]):
        l1, l2 = hypot(c-a, e-b), hypot(f-c, g-e)
        n1, n2 = ((e-b)/l1, (a-c)/l1), ((g-e)/l2, (c-f)/l2)
        k = d/(1+n1[0]*n2[0]+n1[1]*n2[1])
        out.append((round(c+k*(n1[0]+n2[0]), 2), round(e+k*(n1[1]+n2[1]), 2)))
    return out


GROUND = grow(OUTLINE, .4)

PLACE = dict(name="Westminster Abbey", at=[-0.127367, 51.4994], angle=-5,
             group="attraction", view=[-6, 0, 21, 17.75, 58, 152], detail=120,
             anchor=[-79, 0, 70], replace=[OUTLINE],
             lot=dict(ground=GROUND, surface="plaza"))

STONE = ashlar("d6cab2")
PALE = ashlar("e5dcc8")
TRIM = ashlar("eee6d5")
AGED = ashlar("bfae91")
LADY = ashlar("cdb996")
GLOW = washed("e2cfab")
LEAD = standing_seam("a7b5bd")
FLAT = metal("929fa5")
PANE = glass("3b444d")
ROOM = window("b98a55")
DOOR = metal("493a2e")
GOLD = brass("c7a04c")
FACE = metal("2a2c30")
PATH = pavers("b9b2a4")

NAVE, AISLE = 7, 12          # Half widths of the tall vessel and the aisles
EAVE, RIDGE, LOW = 33, 42.5, 17.2
CROSS = 3


def lancet(wall, s, z, w, h, tint, out=.06, mullion=False):
    """Pointed window from a flat fan, with one optional stone mullion."""
    r = .5*w
    shape = [(-r, 0), (r, 0), (r, h-1.5*r), (.58*r, h-.55*r), (0, h), (-.58*r, h-.55*r), (-r, h-1.5*r)]
    if not wall.model.detail:
        shape = [shape[k] for k in (0, 1, 2, 4, 6)]
    p = [wall.pt(s+a, z+b, out) for a, b in shape]
    for i in range(1, len(p)-1):
        wall.model.tri(p[0], p[i], p[i+1], tint)
    if mullion and wall.model.detail:
        wall.panel(s, z, .2, h*.86, TRIM, out+.05)
        wall.panel(s, z+h-1.55*r, w, .2, TRIM, out+.05)


def spire(m, x, y, z, r, shaft, tip, tint=STONE, n=4):
    """Square or octagonal pinnacle. Corners align with the walls."""
    phase = pi/n
    if not m.detail:
        # A continuous taper keeps the tip height on a third of the faces.
        m.column(x, y, z, r*1.12, shaft+tip, tint, 4, upper=0, phase=pi/4)
        return
    if shaft:
        m.column(x, y, z, r, shaft, tint, n, cap=False, phase=phase)
    m.column(x, y, z+shaft, r*1.12, tip, tint, n, upper=0, phase=phase)


def gable_roof(m, a, b, half, eave, ridge, along_x=True, hip=0):
    """Two lead slopes. A hip shortens the ridge at the far end."""
    def p(t, s, z):
        return (t, s, z) if along_x else (s, t, z)
    lo, hi = p(a, -half, eave), p(b, -half, eave)
    lo2, hi2 = p(a, half, eave), p(b, half, eave)
    r1, r2 = p(a, 0, ridge), p(b-hip, 0, ridge)
    flip = (b > a) != along_x
    def face(*q):
        q = q[::-1] if flip else q
        for i in range(1, len(q)-1):
            m.tri(q[0], q[i], q[i+1], LEAD)
    face(lo, hi, r2, r1)
    face(hi2, lo2, r1, r2)


def merlons(m, a, b, z, tint=TRIM, pitch=2.4, h=.75):
    wall = m.wall(a, b)
    if not m.detail:
        # One outer face and one coping retain the same roofline.
        wall.panel(wall.length/2, z, wall.length, 1.2, tint, .12)
        m.quad(wall.pt(0, z+1.2, .12), wall.pt(wall.length, z+1.2, .12),
               wall.pt(wall.length, z+1.2, -.4), wall.pt(0, z+1.2, -.4), tint)
        return
    wall.box(wall.length/2, z, wall.length, .5, .7, tint, -.1)
    if m.detail:
        n = max(2, round(wall.length/pitch))
        for i in range(n):
            wall.panel(wall.length*(i+.5)/n, z+.7, wall.length/n*.52, h, tint, .12)
            # The inner face keeps the battlement visible from above.
            q = m.wall(b, a)
            q.panel(q.length*(i+.5)/n, z+.7, q.length/n*.52, h, tint, .12)


def flyer(m, inner, outer, z_in, z_out, t=.62, tint=STONE):
    """A raking buttress strut with vertical cheeks, a top and a soffit."""
    (x, y), (u, v) = inner, outer
    a = atan2(v-y, u-x)
    dx, dy = -sin(a)*t/2, cos(a)*t/2
    d = 1.25
    L = [(x-dx, y-dy), (u-dx, v-dy)]
    R = [(x+dx, y+dy), (u+dx, v+dy)]
    m.quad((*L[0], z_in-d), (*L[1], z_out-d), (*L[1], z_out), (*L[0], z_in), tint)
    m.quad((*R[1], z_out-d), (*R[0], z_in-d), (*R[0], z_in), (*R[1], z_out), tint)
    m.quad((*L[0], z_in), (*L[1], z_out), (*R[1], z_out), (*R[0], z_in), TRIM)
    if m.detail:
        m.quad((*R[0], z_in-d), (*R[1], z_out-d), (*L[1], z_out-d), (*L[0], z_in-d), AGED)


def lit_bay(i, side):
    return (i*7+side*3) % 5 == 1


def rose(m, wall, s, z, r):
    """Dark wheel with original radial stone bars."""
    n = 24 if m.detail else 12
    def at(a, q, out):
        return wall.pt(s+q*cos(a), z+q*sin(a), out)
    for i in range(n):
        a, b = tau*i/n, tau*(i+1)/n
        m.tri(at(0, 0, .16), at(a, r, .16), at(b, r, .16), PANE)
        if m.detail or i % 2 == 0:
            m.quad(at(a, r, .22), at(a, r*1.12, .22), at(b, r*1.12, .22), at(b, r, .22), TRIM)
    for i in range(16 if m.detail else 8):
        a = tau*i/(16 if m.detail else 8)
        da = .12/r if m.detail else .2/r
        m.quad(at(a-pi/2, .13, .24), at(a-da, r, .24), at(a+da, r, .24), at(a+pi/2, .13, .24), TRIM)
    if m.detail:
        for q in (.34, .68):
            for i in range(16):
                a, b = tau*i/16, tau*(i+1)/16
                m.quad(at(a, r*q, .25), at(a, r*q+.2, .25), at(b, r*q+.2, .25), at(b, r*q, .25), TRIM)
    # A few warm lights keep the wheel readable without filling it.
    for i in (1, 6, 11):
        a, b = tau*(i+.2)/16, tau*(i+.8)/16
        m.quad(at(a, r*.4, .2), at(a, r*.64, .2), at(b, r*.64, .2), at(b, r*.4, .2), ROOM)


def dial(m, wall, s, z, clock):
    r = 1.95
    n = 16 if m.detail else 8
    def at(a, q, out):
        return wall.pt(s+q*cos(a), z+q*sin(a), out)
    for i in range(n):
        a, b = tau*i/n, tau*(i+1)/n
        m.tri(at(0, 0, .3), at(a, r, .3), at(b, r, .3), FACE if clock else AGED)
        m.quad(at(a, r, .34), at(a, r+.3, .34), at(b, r+.3, .34), at(b, r, .34), GOLD if clock else TRIM)
    if m.detail:
        for i in range(12):
            a = tau*i/12
            m.quad(at(a-.05, r*.68, .36), at(a-.05, r*.93, .36), at(a+.05, r*.93, .36),
                   at(a+.05, r*.68, .36), GOLD if clock else TRIM)
        if clock:
            for a, q in ((2.45, 1.05), (.7, 1.5)):
                m.quad(at(a-pi/2, .09, .38), at(a, q, .38), at(a+pi/2, .09, .38), at(a+pi, .3, .38), GOLD)


def tower(m, y, clock):
    x, w = -79, 10.2
    c = w/2-.95
    m.box(x, y, 0, w-.9, w-.9, 58.6, STONE, top=FLAT, bottom=False)
    for i, (a, b) in enumerate(((-c, -c), (c, -c), (c, c), (-c, c))):
        # Clasping corner piers rise through every stage.
        m.box(x+a, y+b, 0, 2.5, 2.5, 38, PALE, top=TRIM, bottom=False)
        m.box(x+a, y+b, 38, 2.1, 2.1, 21.6, PALE, top=False, bottom=False)
        spire(m, x+a, y+b, 59.6, 1.2, 2.6, 6.5, PALE)
        if m.detail:
            m.box(x+a, y+b, 62.1, 2, 2, .3, TRIM)
            m.box(x+a, y+b, 59.4, 2.5, 2.5, .4, TRIM)
    for z, d, h in ((15.6, .75, .55), (28.2, .75, .5), (38, 1.15, .9), (45.6, .75, .5), (58.4, 1, .8)):
        if m.detail or h > .5:
            m.box(x, y, z, w+d*.6, w+d*.6, h, TRIM)
    for i, wall in enumerate(m.walls(rectangle(x, y, w-.9, w-.9))):
        s = wall.length/2
        outer = i in (0, 3) if y < 0 else i in (2, 3)
        # Belfry openings have louvres, then a round stage beneath them.
        wall.panel(s, 46.4, 5.4, 11.6, GLOW, .04)
        lancet(wall, s, 47, 3.5, 9.8, PANE, .1, True)
        if m.detail:
            for k in range(5):
                wall.panel(s, 48+k*1.25, 3.3, .24, TRIM, .17)
            for t in (-2.25, 2.25):
                wall.panel(s+t, 46.4, .3, 11.6, TRIM, .12)
        dial(m, wall, s, 42.2, clock)
        if outer:
            lancet(wall, s, 29.6, 2.7, 6.8, PANE, .1, True)
            lancet(wall, s, 3 if i == 3 else 4, 3.1, 9.4, PANE, .1, True)
            wall.panel(s, 17.2, 4.4, 9.8, PALE, .06)
            if m.detail:
                for t in (-1.6, -.55, .55, 1.6):
                    lancet(wall, s+t, 18, .75, 7.8, AGED, .11)
                for t in (-2.3, 2.3):
                    wall.panel(s+t, 29, .28, 8.6, TRIM, .12)
        if m.detail:
            for t in (-2, -.7, .7, 2):
                wall.box(s+t, 59.2, .7, .4, 1.5, TRIM, .25)
            spire(m, *wall.xy(s, 0), 59.2, .5, 1.4, 2.6, PALE)
        else:
            wall.box(s, 59.2, wall.length-2, .4, 1, TRIM, .25)


def west_front(m):
    wall = m.wall((-82.4, 3.8), (-82.4, -3.8))
    m.box(-78.5, 0, 0, 7.8, 7.8, 33.4, STONE, top=False, bottom=False)
    s = wall.length/2
    lancet(wall, s, 13.4, 5.8, 17, PANE, .1)
    if m.detail:
        for t in (-1.95, -.98, 0, .98, 1.95):
            wall.panel(s+t, 13.4, .17, 14, TRIM, .17)
        for z in (17.6, 22, 26):
            wall.panel(s, z, 5.6, .22, TRIM, .18)
    for t, z in ((-1.4, 14.4), (1.45, 18.8)):
        wall.panel(s+t, z, .7, 2.4, ROOM, .14)
    # Shallow west porch, its blank niches carry no statues or lettering.
    wall.box(s, 0, 7.4, 1.8, 11.4, PALE, .9, TRIM)
    lancet(wall, s, .3, 4.3, 8.4, AGED, 1.86)
    lancet(wall, s, .3, 2.9, 6.4, DOOR, 1.92)
    merlons(m, (-82.4, 3.8), (-82.4, -3.8), 33.4)
    m.tri((-82.1, 3.8, 34.1), (-82.1, -3.8, 34.1), (-82.1, 0, 41.6), PALE)
    m.tri((-82, -3.8, 34.1), (-82, 3.8, 34.1), (-82, 0, 41.6), PALE)
    if m.detail:
        for t in (-1.1, 0, 1.1):
            lancet(m.wall((-82.1, 3.8), (-82.1, -3.8)), s+t, 34.8, .7, 3.4+1.4*(t == 0), PANE, .08)


def vessel(m):
    """Nave, choir and the polygonal apse under one long lead roof."""
    west, east = -74.6, 25
    bay = 6.2
    apse = [(east+NAVE*cos(a), NAVE*sin(a)) for a in (-pi/2, -pi/4, 0, pi/4, pi/2)]
    ring = [(west, -NAVE)] + apse + [(west, NAVE)]
    m.prism(ring, 0, EAVE, STONE, cap=False)
    gable_roof(m, west, east, NAVE-.3, EAVE+.2, RIDGE)
    for a, b in zip(apse, apse[1:]):
        m.tri((*a, EAVE+.2), (*b, EAVE+.2), (east, 0, RIDGE), LEAD)
        merlons(m, a, b, EAVE)
        lancet(m.wall(a, b), 2.68, 21.5, 2.5, 9.6, PANE, .07, True)
    for side in (-1, 1):
        a, b = (west, side*AISLE), (-11, side*AISLE)
        if side > 0:
            a, b = b, a
        wall = m.wall(a, b)
        m.box((west-11)/2, side*(NAVE+AISLE)/2, 0, west*-1-11, AISLE-NAVE, LOW, STONE, top=False, bottom=False)
        lo, hi = [(west, side*AISLE, LOW), (-11, side*AISLE, LOW)], [(-11, side*NAVE, 20), (west, side*NAVE, 20)]
        q = lo+hi if side < 0 else (lo+hi)[::-1]
        m.quad(*q, FLAT)
        merlons(m, a, b, LOW)
        c, d = (west, side*NAVE), (-11, side*NAVE)
        if side > 0:
            c, d = d, c
        merlons(m, c, d, EAVE)
        clear = m.wall(c, d)
        for i in range(10):
            x = west+1.4+bay*(i+.5)
            s = x-west if side < 0 else -11-x
            lit = lit_bay(i, side)
            # Tall aisle window, round gallery light, paired clerestory light.
            lancet(wall, s, 3.6 if side > 0 else 5.8, 2.7, 8.4 if side > 0 else 6.2, PANE, .07, True)
            if lit:
                wall.panel(s-.62, 6.4, .85, 3, ROOM, .1)
            if m.detail:
                m.tri(*[wall.pt(s+t, z, .07) for t, z in ((-1.45, 13.3), (1.45, 13.3), (0, 16.2))], PANE)
            lancet(clear, s, 21.4, 2.8, 9.8, PANE, .07, True)
            if (i+side) % 4 == 2:
                clear.panel(s+.66, 23, .85, 3.2, ROOM, .1)
        for i in range(10):
            x = west+1.4+bay*(i+1)
            if x > -11.8:
                break
            pier(m, (x, side*NAVE), (x, side*(13.9 if side < 0 else 14.7)), side)
            if side < 0 and x > -54:
                # A second row stands in the garth beyond the cloister walk.
                m.box(x, -20.2, 0, 1.3, 2.4, 13.5, STONE, top=TRIM, bottom=False)
                m.column(x, -20.2, 13.5, .85, 3.9, PALE, 4, upper=0, phase=pi/4)
                flyer(m, (x, -15), (x, -19.2), 17.6, 13.2)
    # Continuous walls behind the crossing arms and around the choir.
    for side in (-1, 1):
        merlons(m, *((( 17, -NAVE), (east, -NAVE)) if side < 0 else ((east, NAVE), (17, NAVE))), EAVE)
        wall = m.wall((17, -NAVE), (east, -NAVE)) if side < 0 else m.wall((east, NAVE), (17, NAVE))
        lancet(wall, wall.length/2, 21.5, 2.8, 9.6, PANE, .07, True)


def cloister_walk(m):
    """Only the north walk is joined to the church and modeled here."""
    west, east, y = -54.2, -14.2, -18.6
    m.box((west+east)/2, (y-12)/2, 0, east-west, -12-y, 5.3, AGED, top=FLAT, bottom=False)
    wall = m.wall((west, y), (east, y))
    merlons(m, wall.a, wall.b, 5.2, h=.5)
    for i in range(7):
        lancet(wall, wall.length*(i+.5)/7, .9, 4.1, 3.9, PANE, .07, True)
    # Low roof closes the angle between the aisle and south transept.
    m.box(-7.5, -10.1, 0, 7.2, 6.2, LOW, STONE, top=FLAT, bottom=False)
    merlons(m, (-11.1, -13.2), (-3.9, -13.2), LOW)


def pier(m, inner, outer, side=0):
    """Stepped outside pier with two tiers of flying struts and a pinnacle."""
    x, y = outer
    a = atan2(outer[1]-inner[1], outer[0]-inner[0])
    ux, uy = cos(a), sin(a)
    if m.detail:
        m.box(x-.3*ux, y-.3*uy, 0, 3.2, 1.3, 14, AGED if side < 0 else STONE, a, top=TRIM, bottom=False)
        m.box(x-.7*ux, y-.7*uy, 14, 2.2, 1.15, 11, STONE, a, top=TRIM, bottom=False)
    else:
        m.box(x-.6*ux, y-.6*uy, 0, 2.5, 1.2, 25, STONE, a, top=TRIM, bottom=False)
    tip = (x-.8*ux, y-.8*uy)
    m.column(*tip, 25, .85, 4.8, PALE, 4, upper=0, phase=pi/4)
    end = (x-1.4*ux, y-1.4*uy)
    flyer(m, inner, end, 30.4, 24.6)
    if m.detail:
        flyer(m, inner, end, 23.6, 18.8)


def crossing(m):
    h = 6.9
    m.box(CROSS, 0, 33, 2*h, 2*h, 14.2, PALE, top=False, bottom=False)
    if m.detail:
        m.box(CROSS, 0, 46.4, 2*h+.8, 2*h+.8, .9, TRIM)
    ring = rectangle(CROSS, 0, 2*h+1, 2*h+1)
    m.prism(ring, 47.2, 51.4, LEAD, cap=False, roof=[(CROSS, 0)]*4)
    for wall in m.walls(rectangle(CROSS, 0, 2*h, 2*h)):
        for t in (-4.6, 4.6):
            lancet(wall, h+t, 41, 1.5, 4.4, PANE, .08)


def transept(m, side):
    """North is +1. Its aisles flank the vessel, the south has only an east aisle."""
    end = 33.4 if side > 0 else -32.4
    def flip(a, b):
        return (a, b) if side < 0 else (b, a)
    mid = (NAVE+end*side)/2*side
    span = abs(end)-NAVE
    m.box(CROSS, mid, 0, 2*NAVE, span, EAVE, STONE, top=False, bottom=False)
    # Lead slopes run from the lantern to the outer gable.
    r = NAVE-.3
    e, z, w = CROSS+r, EAVE+.2, CROSS-r
    y0, y1 = sorted((side*NAVE*.9, end-side*.5))
    m.quad((e, y0, z), (e, y1, z), (CROSS, y1, RIDGE), (CROSS, y0, RIDGE), LEAD)
    m.quad((w, y1, z), (w, y0, z), (CROSS, y0, RIDGE), (CROSS, y1, RIDGE), LEAD)
    front = m.wall(*flip((CROSS-NAVE, end), (CROSS+NAVE, end)))
    s = front.length/2
    # Solid gable with a window arcade above the wheel.
    a, b = front.xy(0, .05), front.xy(front.length, .05)
    apex = front.xy(s, .05)
    m.tri((*a, EAVE), (*b, EAVE), (*apex, 44), PALE)
    a, b, apex = front.xy(0, -.55), front.xy(front.length, -.55), front.xy(s, -.55)
    m.tri((*b, EAVE), (*a, EAVE), (*apex, 44), PALE)
    if m.detail:
        for t, h in ((-2.4, 3), (-.8, 4.6), (.8, 4.6), (2.4, 3)):
            lancet(front, s+t, 34, 1.05, h, PANE, .12)
        spire(m, *front.xy(s, -.2), 43.6, .35, .5, 1.6, TRIM)
    front.panel(s, 18.8, 11.4, 12.6, GLOW, .08)
    rose(m, front, s, 25.2, 4.9)
    front.box(s, 32, front.length, .5, .7, TRIM, .2)
    front.box(s, 17.4, front.length, .5, .6, TRIM, .2)
    for k in range(6 if m.detail else 3):
        n = 6 if m.detail else 3
        lancet(front, 1.6+(front.length-3.2)*(k+.5)/n, 11.8, 1.15 if m.detail else 2.4, 5, PANE, .09)
    # Octagonal stair turrets frame the end wall.
    for t in (-.3, front.length+.3):
        x, y = front.xy(t, -.5)
        m.column(x, y, 0, 1.75, 36, PALE, 8, cap=False, phase=pi/8)
        m.column(x, y, 36, 1.95, 9.4, STONE, 8, upper=0, phase=pi/8)
        if m.detail:
            for z in (17.4, 32, 35.6):
                m.column(x, y, z, 1.98, .5, TRIM, 8, phase=pi/8)
    for d in (-1, 1):
        if side < 0 and d < 0:
            # The cloister runs below the west side of the south transept.
            m.box(-7.6, -22.8, 0, 7.2, 19.2, 11.6, STONE, top=FLAT, bottom=False)
            side_wall = m.wall((CROSS-NAVE, -NAVE), (CROSS-NAVE, end))
            merlons(m, (-11.2, -13.2), (-11.2, -32.4), 11.6)
            for x in (-4, 10):
                m.box(x, -34.4, 0, 1.6, 4, 16.5, STONE, top=TRIM, bottom=False)
        else:
            x = CROSS+d*(NAVE+3.4)
            m.box(x, mid, 0, 6.8, span, LOW, STONE, top=False, bottom=False)
            xo, xi = CROSS+d*13.8, CROSS+d*NAVE
            q = [(xo, y0, LOW), (xo, y1, LOW), (xi, y1, 20), (xi, y0, 20)]
            m.quad(*(q if d > 0 else q[::-1]), FLAT)
            outer = [(xo, mid-span/2), (xo, mid+span/2)][::d]
            aisle = m.wall(*outer)
            merlons(m, *outer, LOW)
            inner = [(xi, mid-span/2), (xi, mid+span/2)][::d]
            side_wall = m.wall(*inner)
            ends = m.wall(*flip((x-3.4, end), (x+3.4, end)))
            merlons(m, ends.a, ends.b, LOW)
            lancet(ends, 3.4, 10.3, 2.1, 5.8, PANE, .08, True)
            for j in range(3):
                t = aisle.length*(j+.5)/3
                lancet(aisle, t, 4, 2.9, 9.2, PANE, .07, True)
                if j == (d > 0):
                    aisle.panel(t+.65, 6.2, .9, 3.2, ROOM, .1)
                if m.detail:
                    m.tri(*[aisle.pt(t+u, z, .07) for u, z in ((-1.4, 13.8), (1.4, 13.8), (0, 16.4))], PANE)
            for j in (1, 2):
                y = mid-span/2+span*j/3
                pier(m, (xi, y), (CROSS+d*14.1, y))
            # Outer corner pier and the strut across the end of the aisle.
            cx, cy = CROSS+d*13, end-side*.9
            m.box(cx, cy, 0, 2.5, 2.5, 25, STONE, top=TRIM, bottom=False)
            spire(m, cx, cy, 25, 1.35, 2.2, 6.4, PALE, 8 if m.detail else 4)
            flyer(m, (xi, cy), (cx-d*1.1, cy), 30.4, 24.6)
        for j in range(3):
            t = side_wall.length*(j+.5)/3
            lancet(side_wall, t, 21.4, 2.8, 9.6, PANE, .07, True)
        merlons(m, side_wall.a, side_wall.b, EAVE)
    if side > 0:
        portals(m, front, s)


def portals(m, front, s):
    """Three original, simplified gabled porches. Sculpture is omitted."""
    for t, w, h in ((-9.9, 5.6, 6.8), (0, 9.2, 9.6), (9.9, 5.6, 6.8)):
        front.box(s+t, 0, w, 1.5, h, PALE, .75, TRIM)
        lancet(front, s+t, 0, w*.74, h*.93, AGED, 1.56)
        lancet(front, s+t, 0, w*.52, h*.72, DOOR, 1.62)
        a, b, c = front.pt(s+t-w/2, h, 1.5), front.pt(s+t+w/2, h, 1.5), front.pt(s+t, h+w*.62, 1.5)
        m.tri(a, b, c, PALE)
        d = front.pt(s+t, h+w*.62, .1)
        e, f = front.pt(s+t-w/2, h, .1), front.pt(s+t+w/2, h, .1)
        m.quad(b, f, d, c, LEAD)
        m.quad(e, a, c, d, LEAD)
        if m.detail:
            for u in (-w/2, w/2):
                x, y = front.xy(s+t+u, 1)
                spire(m, x, y, 0, .62, h+.8, 2.8, TRIM)
        m.light(*front.xy(s+t, 3), 2.8, 5.5, "ffcb8a")


def east_end(m):
    """Low ambulatory with radiating chapels around the apse."""
    x = 25
    steps = 6
    ring = [(x+13.2*cos(a), 13.2*sin(a)) for a in [-pi/2+pi*i/steps for i in range(steps+1)]]
    body = [(16.8, -13.2)] + ring + [(16.8, 13.2)]
    m.prism(body, 0, LOW, STONE, cap=False)
    inner = [(16.8, -NAVE)] + [(x+NAVE*cos(a), NAVE*sin(a)) for a in [-pi/2+pi*i/steps for i in range(steps+1)]] + [(16.8, NAVE)]
    for (a, b), (c, d) in zip(list(zip(body, body[1:])), zip(inner, inner[1:])):
        m.quad((*a, LOW), (*b, LOW), (*d, 20), (*c, 20), FLAT)
        merlons(m, a, b, LOW)
    for a in (-1.15, -.42, .42, 1.15):
        px, py = x+NAVE*cos(a), NAVE*sin(a)
        qx, qy = x+14.4*cos(a), 14.4*sin(a)
        pier(m, (px, py), (qx, qy))
    m.box(27.6, -22.6, 0, 2, 2, 9.8, STONE, top=TRIM, bottom=False)
    flyer(m, (25.6, -18.4), (27.2, -21.8), 12.2, 9.6, .8)
    for side in (-1, 1):
        for cx, cy in ((23.2, side*14.6), (34.2, side*10.6)):
            chapel = circle(cx, cy, 5.3, 8, pi/8)
            m.prism(chapel, 0, 12.4, STONE, cap=False)
            m.prism(chapel, 12.4, 14.6, FLAT, cap=False, roof=[(cx, cy)]*8)
            for i, wall in enumerate(m.walls(chapel)):
                ox, oy = wall.xy(wall.length/2, 1)
                if (ox-cx)*(cx-x)+(oy-cy)*cy < 0 or abs(oy) < 10:
                    continue
                lancet(wall, wall.length/2, 3.4, 2.1, 7.6, PANE, .06, True)
                if (i+side) % 4 == 1:
                    wall.panel(wall.length/2, 5, .8, 2.6, ROOM, .1)
                if m.detail:
                    m.box(*wall.a, 0, 1.1, 1.1, 13.4, TRIM, wall.angle, bottom=False)
                    merlons(m, wall.a, wall.b, 12.2, pitch=1.9, h=.6)


def lady_chapel(m):
    """Late Gothic chapel. Bulging bays run between domed octagonal turrets."""
    west, turn, end = 42.6, 65.6, 76.8
    hall = [(west, -5.6), (turn, -5.6), (71, -3.2), (72.2, 0), (71, 3.2), (turn, 5.6), (west, 5.6)]
    m.prism(hall, 0, 23.6, LADY, cap=False)
    m.quad((west, -5.4, 23.8), (turn, -5.4, 23.8), (turn-1, 0, 26.8), (west, 0, 26.8), LEAD)
    m.quad((turn, 5.4, 23.8), (west, 5.4, 23.8), (west, 0, 26.8), (turn-1, 0, 26.8), LEAD)
    for a, b in zip(hall[1:], hall[2:6]):
        m.tri((*a, 23.8), (*b, 23.8), (turn-1, 0, 26.8), LEAD)
    m.tri((west, 5.6, 23.6), (west, -5.6, 23.6), (west, 0, 26.8), LADY)
    low = [(west, -10), (turn, -10), (72.6, -7), (75, 0), (72.6, 7), (turn, 10), (west, 10)]
    m.prism(low, 0, 12.6, LADY, cap=False)
    for i in range(6):
        m.quad((*low[i], 12.6), (*low[i+1], 12.6), (*hall[i+1], 14.4), (*hall[i], 14.4), FLAT)
        merlons(m, low[i], low[i+1], 12.5, LADY, 1.6, .7)
        merlons(m, hall[i], hall[i+1], 23.5, TRIM, 1.6, .9)
    # A lower vestibule joins the ambulatory beneath the great west window.
    m.box(40, 0, 0, 7, 10.6, 14.2, STONE, top=FLAT, bottom=False)
    lancet(m.wall((west, 5.6), (west, -5.6)), 5.6, 14.8, 7.6, 8.4, PANE, .08, True)
    # Five straight bays per side, then the polygon of the eastern chapels.
    path = [(west+1+i*4.7, -11) for i in range(5)] + [(turn+1, -10.8), (72.6, -8.2), (end-1, -3.1)]
    path = path + [(x, -y) for x, y in path[::-1]]
    inner = [(min(x, turn), -5.6) for x, _ in path[:6]] + [(70, -3.6), (71.6, -1.4)]
    inner = inner + [(x, -y) for x, y in inner[::-1]]
    for i, ((x, y), (u, v)) in enumerate(zip(path, inner)):
        m.column(x, y, 0, 1.25, 17.4, LADY, 8 if m.detail else 6, cap=False, phase=pi/8)
        m.lathe(x, y, [(1.32, 17.4), (1.05, 18.8), (.3, 19.9), (0, 21.4)] if m.detail else [(1.3, 17.4), (0, 21.4)],
                TRIM, 8 if m.detail else 6)
        if m.detail:
            for z in (3, 8, 12.6, 17):
                m.column(x, y, z, 1.42, .4, TRIM, 8, phase=pi/8)
        flyer(m, (u, v), (x, y), 21.8, 16.6, .45, LADY)
        # The tallest clerestory pinnacles meet the published turret height.
        spire(m, u, v, 23.4, .62, 3.6, 3.94, TRIM)
    for i, (a, b) in enumerate(zip(path, path[1:])):
        wall = m.wall(a, b)
        s = wall.length/2
        w = wall.length-2.5
        # A shallow faceted bay window with stone grid and quiet glazing.
        p0, p1 = wall.xy(1.1, -.2), wall.xy(wall.length-1.1, -.2)
        q0, q1 = wall.xy(1.1+w*.26, .85), wall.xy(wall.length-1.1-w*.26, .85)
        bay = [p0, q0, q1, p1]
        for a1, b1 in zip(bay, bay[1:]):
            part = m.wall(a1, b1)
            part.panel(part.length/2, 0, part.length, 12.9, LADY, 0)
            part.panel(part.length/2, 3.2, part.length*.84, 8, PANE, .05)
            if m.detail:
                for z in (5.1, 7.1, 9.1):
                    part.panel(part.length/2, z, part.length, .26, TRIM, .1)
                part.panel(part.length/2, 3.2, .16, 8, TRIM, .1)
        m.cap(bay, 12.9, TRIM)
        if i % 4 == 1:
            m.wall(q0, q1).panel(.45, 5.5, .55, 1.4, ROOM, .12)
    for i in range(6):
        wall = m.wall(hall[i], hall[i+1])
        n = 5 if i in (0, 5) else 1
        for k in range(n):
            lancet(wall, wall.length*(k+.5)/n, 15.2, 2.9 if n > 1 else 2.4, 7.4, PANE, .07, True)
            if n > 1 and (k+i) % 5 == 2:
                wall.panel(wall.length*(k+.5)/n+.65, 16.2, .8, 2.2, ROOM, .11)


def chapter_house(m):
    x, y = 24.2, -39.8
    ring = circle(x, y, 9.7, 8, pi/8)
    m.prism(ring, 0, 17.6, STONE, cap=False)
    roof = circle(x, y, 9.1, 8, pi/8)
    m.cap(ring, 17.6, FLAT)
    m.prism(roof, 18, 34, LEAD, cap=False, roof=[(x, y)]*8)
    if m.detail:
        spire(m, x, y, 33.6, .22, .5, 1.6, GOLD)
    for i, wall in enumerate(m.walls(ring)):
        s = wall.length/2
        lancet(wall, s, 5.4, 4.6, 10.6, PANE, .07, True)
        if m.detail:
            for t in (-1.15, 1.15):
                wall.panel(s+t, 5.4, .18, 7, TRIM, .12)
        if i in (0, 3, 6):
            wall.panel(s-.58, 7.2, .8, 3.2, ROOM, .1)
        merlons(m, wall.a, wall.b, 17.5, pitch=1.9)
        a = pi/8+tau*i/8
        bx, by = x+10.1*cos(a), y+10.1*sin(a)
        m.box(bx, by, 0, 1.9, 1.5, 16.8, STONE, a, top=TRIM, bottom=False)
        spire(m, bx, by, 16.8, .75, 2, 3.6, PALE)
        # Detached piers carry the later flying buttresses on the open sides.
        if i in (5, 6, 7, 0):
            ox, oy = x+15.4*cos(a), y+15.4*sin(a)
            m.box(ox, oy, 0, 3, 1.5, 10.6, STONE, a, top=TRIM, bottom=False)
            flyer(m, (x+10.8*cos(a), y+10.8*sin(a)), (ox-1.4*cos(a), oy-1.4*sin(a)), 14.6, 10.4, .8)
    # Vestibule joining the chapter house and south transept.
    m.box(14.6, -31.2, 0, 7.4, 6.6, 9.4, STONE, top=FLAT, bottom=False)


def gallery_tower(m):
    """The 2018 stair and lift tower has a star plan and a lead crown."""
    x, y = 21.4, -24.6
    star = [(x+r*cos(pi/8*i), y+r*sin(pi/8*i)) for i in range(16) for r in ((3.1 if i % 2 else 2.35),)]
    if not m.detail:
        star = circle(x, y, 2.8, 8)
    m.prism(star, 0, 20.6, metal("5c5a55"), cap=FLAT)
    for i, wall in enumerate(m.walls(star)):
        if m.detail:
            wall.panel(wall.length/2, 2, .5, 17.6, PANE, .05)
    for i in range(8):
        a = pi/8+tau*i/8
        m.column(x+2.85*cos(a), y+2.85*sin(a), 20.6, .4, 2.2, FLAT, 4, upper=0)
    m.wall((x-.4, y-2.9), (x+.4, y-2.9)).panel(.4, 13, .5, 3.4, warm("cd9760"), .3)
    m.box(20.6, -19.4, 14, 2.4, 6.5, 3.2, STONE, top=FLAT)


def build(m):
    m.prism(GROUND, 0, .06, PATH)
    vessel(m)
    west_front(m)
    tower(m, 8.4, True)
    tower(m, -8.4, False)
    cloister_walk(m)
    crossing(m)
    transept(m, 1)
    transept(m, -1)
    east_end(m)
    lady_chapel(m)
    chapter_house(m)
    gallery_tower(m)
    # Broad low floods graze the western towers after dark.
    for y in (-8.4, 8.4):
        m.light(-84.4, y, 4, 9, "ffd7a0")
