"""Fowler's market of 1828-30 with the two later iron market roofs.

Local +X runs along the ranges toward Russell Street, +Y toward King Street.
"""
from math import cos, pi, sin
from art import ashlar, brick, glass, metal, pavers, rectangle, shingle, standing_seam, warm

OUT, SHOP, HALL, MID = 32.4, 29.7, 21.5, 8.5   # colonnade, shop front, hall wall, middle range
WEST, EAST, END, TIP = -32.5, 31.5, 36, 42.4    # hall ends, range end, lodge face
BAY = 2.7
DECK, RAIL = 5.7, 6.65
EAVES, RIDGE = 9.3, 14.1

PLACE = dict(name="Covent Garden Market Building", at=[-0.122756, 51.511975], angle=35.84,
             group="attraction", view=[-4, -2, 5, 17.75, 56, 16], detail=110,
             replace=[[(-42.4, -32.4), (42.4, -32.4), (42.4, 32.4), (-42.4, 32.4),
                       (-42.4, 21.5), (-32.5, 21.5), (-32.5, 8.8), (-38.2, 8.8),
                       (-38.2, -8.8), (-32.5, -8.8), (-32.5, -21.5), (-42.4, -21.5)]],
             lot=dict(ground=[-43.4, -33.4, 43.4, 33.4], surface="plaza"))

STONE = ashlar("cdb995")
TRIM = "dccaa8"
GRANITE = "b9b3a6"
RUSTIC = ashlar("b3aca0")
STOCK = brick("a98f60")
SLATE = shingle("5d6068")
LEAD = standing_seam("8d959b")
IRON = metal("4f8a80")
DARKIRON = metal("31574f")
CREAM = "e9e2cc"
WHITE = "efece2"
PANE = glass("33434a")
ROOFGLASS = glass("6d7f83")
SHADE = "4b463f"
DOORS = (metal("a33330"), metal("2f4b78"), metal("2e4a42"), metal("33322f"))
GLOW = warm("ffca82")


def occupied(i, salt):
    return (i*7+salt*5+i*i) % 5 < 2


def face(m, points, out, paint):
    """A flat polygon turned to face a horizontal direction."""
    (ax, ay, az), (bx, by, bz), (cx, cy, cz) = points[:3]
    nx = (by-ay)*(cz-az)-(bz-az)*(cy-ay)
    ny = (bz-az)*(cx-ax)-(bx-ax)*(cz-az)
    if nx*out[0]+ny*out[1] < 0:
        points = points[::-1]
    for b, c in zip(points[1:], points[2:]):
        m.tri(points[0], b, c, paint)


def panel(m, x, y, z, w, h, out, paint):
    """An upright rectangle centred on x, y and facing out."""
    dx, dy = -out[1]*w/2, out[0]*w/2
    face(m, [(x-dx, y-dy, z), (x+dx, y+dy, z), (x+dx, y+dy, z+h), (x-dx, y-dy, z+h)], out, paint)


def arch(m, x, y, z, w, h, out, paint):
    n = 8 if m.detail else 5
    ring = [(-w/2, 0), (w/2, 0)]+[(w/2*cos(pi*i/n), h-w/2+w/2*sin(pi*i/n)) for i in range(n+1)]
    face(m, [(x-out[1]*s, y+out[0]*s, z+t) for s, t in ring], out, paint)


def bar(m, x0, y0, x1, y1, z, h, paint, bottom=True):
    m.box((x0+x1)/2, (y0+y1)/2, z, abs(x1-x0), abs(y1-y0), h, paint, bottom=bottom and m.detail)


def column(m, x, y, top=4.7, r=.33, sides=8):
    m.column(x, y, .12, r, top-.12, GRANITE, sides if m.detail else 4, r*.86, cap=False)
    if m.detail:
        m.box(x, y, top-.24, .84, .84, .24, GRANITE, top=False)


def balustrade(m, a, b, bays):
    """Piers, a coping and turned balusters between two points on one axis."""
    (x0, y0), (x1, y1) = a, b
    along = x0 != x1
    length = abs(x1-x0)+abs(y1-y0)
    w, d = (length, .34) if along else (.34, length)
    x, y = (x0+x1)/2, (y0+y1)/2
    m.box(x, y, RAIL-.17, w, d, .17, TRIM, bottom=m.detail)
    if not m.detail:
        m.box(x, y, DECK, w*(1 if along else .5), d*(.5 if along else 1), RAIL-.17-DECK, STONE,
              top=False, bottom=False)
        return
    for i in range(bays+1):
        t = i/bays
        m.box(x0+(x1-x0)*t, y0+(y1-y0)*t, DECK, .42, .42, RAIL-DECK-.1, STONE, top=False, bottom=False)
        if i < bays:
            for j in range(1, 6):
                u = (i+j/6)/bays
                m.box(x0+(x1-x0)*u, y0+(y1-y0)*u, DECK, .17, .17, RAIL-DECK-.17, TRIM,
                      top=False, bottom=False)


def gable(m, x, y, along, half, z, apex, depth, wall, roof):
    """A pitched block whose pediment faces along, with its ridge running back."""
    ax, ay = along
    def p(s, back, h):
        return (x-ay*s-ax*back, y+ax*s-ay*back, h)
    for back, out in ((0, along), (depth, (-ax, -ay))):
        face(m, [p(-half, back, z), p(half, back, z), p(0, back, apex)], out, wall)
    for s in (-1, 1):
        q = [p(s*(half+.3), -.3, z-.03), p(s*(half+.3), depth, z-.03), p(0, depth, apex+.2), p(0, -.3, apex+.2)]
        face(m, q, (-ay*s, ax*s), roof)
        rake = [p(s*(half+.3), -.32, z-.08), p(0, -.32, apex+.2), p(0, -.32, apex-.22), p(s*(half-.6), -.32, z-.08)]
        face(m, rake, along, TRIM)


def chimney(m, x, y, z, top, w=1.7, d=.8):
    m.box(x, y, z, w, d, top-z-(.75 if m.detail else .5), STOCK, bottom=False)
    if m.detail:
        m.box(x, y, top-.75, w+.2, d+.2, .25, STOCK)
        for i in range(4):
            m.column(x+w*(i-1.5)/4, y, top-.5, .15, .5, brick("c98d58"), 5)
    else:
        m.box(x, y, top-.5, w*.85, .3, .5, brick("c98d58"), top=brick("c98d58"), bottom=False)


def outer_range(m, s):
    """One long front, its roof, central gateway and two lodges."""
    out = (0, s)
    for e in (-1, 1):
        # Shops back onto the hall. The front wall sits behind the open walk.
        bar(m, e*3.5, s*HALL, e*END, s*SHOP, .12, 6.1, STOCK, bottom=False)
        bar(m, e*3.5, s*(SHOP-.1), e*END, s*OUT, 4.7, DECK-4.7, STONE)
        bar(m, e*3.5, s*(OUT-.5), e*(END+.12), s*(OUT+.16), DECK-.2, .2, TRIM)
        for i in range(12):
            x = e*(3.5+BAY*(i+.5)+.05)
            k = i+(6 if e > 0 else 0)+(3 if s > 0 else 0)
            lit = occupied(k, 2 if s > 0 else 1)
            panel(m, x, s*(SHOP+.04), .2, 2.3, 3.5, out, DOORS[(k//2) % 4])
            panel(m, x, s*(SHOP+.08), .95, 1.9, 1.95, out, GLOW if lit else PANE)
            if m.detail:
                for t in (-.33, .33):
                    m.box(x+t, s*(SHOP+.1), .95, .07, .06, 1.95, DOORS[(k//2) % 4], top=False, bottom=False)
                m.box(x, s*(SHOP+.1), 3.0, 2.3, .12, .12, TRIM, top=False)
            column(m, e*(3.5+BAY*(i+1)-.25), s*(OUT-.4))
        balustrade(m, (e*3.9, s*(OUT-.12)), (e*(END-.1), s*(OUT-.12)), 12)
        balustrade(m, (e*(END-.1), s*(OUT-.3)), (e*(END-.1), s*(SHOP+.2)), 1)
        # Low slate roof with one ridge, dormer lights and a chimney row.
        lo, hi, ridge = HALL, SHOP+.2, (HALL+SHOP)/2-.3
        a, b = e*3.4, e*(END-.2)
        for y0, sign in ((hi, s), (lo, -s)):
            face(m, [(a, s*y0, 6.2), (b, s*y0, 6.2), (b, s*ridge, 8.25), (a, s*ridge, 8.25)], (0, sign), SLATE)
        face(m, [(b, s*lo, 6.2), (b, s*hi, 6.2), (b, s*ridge, 8.25)], (e, 0), STONE)
        for i in range(5):
            x = e*(8+BAY*2*i)
            chimney(m, x, s*(SHOP-2.1), 6.6, 10.1)
            if m.detail:
                q = [(x+e*(BAY+u), s*(hi-v), 6.24+v*2.05/(hi-ridge)) for u, v in ((-.5, .9), (.5, .9), (.5, 2.2), (-.5, 2.2))]
                face(m, q, out, ROOFGLASS)
        lodge(m, e, s)

    # Pedimented gateway halfway along the front.
    y = OUT+.45
    bar(m, -3.6, s*HALL, 3.6, s*(SHOP-.4), .12, 7, STONE, bottom=False)
    for e in (-1, 1):
        bar(m, e*2.35, s*(SHOP-.5), e*3.7, s*y, .12, 6.9, STONE, bottom=False)
        column(m, e*1.45, s*(y-.5), 4.3, .3)
    bar(m, -2.4, s*(y-.9), 2.4, s*(y-.05), 6.1, .92, STONE)
    # The arch springs from the entablature over the two free columns.
    for e in (-1, 1):
        bar(m, e*1.1, s*(y-.85), e*2.4, s*(y-.1), 4.3, .45, TRIM)
        bar(m, e*1.15, s*(y-.75), e*2.4, s*(y-.1), 4.75, 1.4, STONE)
    if m.detail:
        ring = [(1.15*cos(pi*i/8), 4.95+1.15*sin(pi*i/8)) for i in range(9)]
        for (u0, z0), (u1, z1) in zip(ring, ring[1:]):
            face(m, [(u0, s*(y-.1), z0), (u1, s*(y-.1), z1), (u1, s*(y-.1), 6.12), (u0, s*(y-.1), 6.12)], out, STONE)
        for u in (-1.6, 1.6):
            q = [(u*1.2+t, s*v, 7.1+(3.9-abs(u*1.2+t))*2.2/3.9+.12) for t, v in ((-.4, 27), (.4, 27), (.4, 28.4), (-.4, 28.4))]
            face(m, q, (u, 0), ROOFGLASS)
    bar(m, -3.95, s*(y-1), 3.95, s*(y+.2), 7, .2, TRIM)
    panel(m, 0, s*(SHOP-.35), .15, 4, 4.4, out, SHADE)
    panel(m, 0, s*(SHOP-.31), .15, 1.7, 3.1, out, GLOW)
    gable(m, 0, s*y, out, 3.7, 7.15, 9.25, y-HALL-.2, STONE, SLATE)


def lodge(m, e, s):
    x, y, w = e*(END+3.2), s*(SHOP-3.25), 6.4
    m.box(x, y, .12, w, 6.5, 4.4, RUSTIC, top=False, bottom=False)
    m.box(x, y, 4.52, w+.24, 6.74, .28, TRIM, bottom=m.detail)
    m.box(x, y, 4.8, w-.1, 6.4, 3.3, STONE, top=False, bottom=False)
    m.box(x, y, 8.1, w+.8, 7.3, .3, TRIM)
    m.prism(rectangle(x, y, w+.7, 7.2), 8.4, 9.75, LEAD, roof=rectangle(x, y, 1.1, 1.1))
    m.box(x, y, 9.7, .95, .95, .75, TRIM, bottom=False)
    m.box(x, y, 10.45, 1.2, 1.2, .15, TRIM, bottom=m.detail)
    k = (e > 0)*2+(s > 0)
    for out, cx, cy in (((e, 0), x+e*w/2, y), ((0, s), x, y+s*3.25)):
        ax, ay = out
        panel(m, cx+ax*.04, cy+ay*.04, .15, 1.35, 3, out, DOORS[0])
        lit = k in (1, 2)
        panel(m, cx+ax*.03, cy+ay*.03, 5.6, 1.15, 1.75, out, GLOW if lit and ax else PANE)
        if m.detail:
            for z in (.8, 1.45, 2.1, 2.75, 3.4, 4.05):
                for t in (-1, 1):
                    panel(m, cx+ax*.02-ay*t*1.95, cy+ay*.02+ax*t*1.95, z, 2.45, .06, out, "8d877c")
            m.box(cx+ax*.08, cy+ay*.08, 5.4, .3 if ax else 1.5, 1.5 if ax else .3, .16, TRIM)
            m.box(cx+ax*.07, cy+ay*.07, 6.42, .1 if ax else 1.15, 1.15 if ax else .1, .07, WHITE)
            m.box(cx+ax*.07, cy+ay*.07, 5.6, .1 if ax else .07, .07 if ax else .1, 1.75, WHITE)
    if e < 0:
        # Short open bay between the lodge and the hall.
        bar(m, -TIP+.5, s*HALL, WEST-.2, s*(SHOP-6.5), 4.7, DECK-4.7, STONE)
        balustrade(m, (-TIP+.6, s*(HALL+.15)), (WEST-.4, s*(HALL+.15)), 4)
        for i in range(4):
            column(m, -TIP+.9+2.9*i, s*(HALL+.4))


def hall(m, s):
    """A tiered iron and glass roof across one open market space."""
    y = s*15
    x0, x1 = WEST-.9, EAST-.1
    def ring(inset, half):
        return [(x0+inset, y-half), (x1-inset, y-half), (x1-inset, y+half), (x0+inset, y+half)]
    m.prism(ring(0, 7.1), EAVES, 11.25, SLATE, cap=False, roof=ring(3.5, 3.6))
    m.cap(ring(0, 7.1)[::-1], EAVES, "8f8a78")
    m.prism(ring(3.5, 3.6), 11.25, 11.95, ROOFGLASS, roof=ring(4.7, 2.4))
    m.prism(ring(4.9, 2.2), 11.95, 12.95, PANE, cap=False)
    m.prism(ring(4.2, 2.9), 12.95, RIDGE, ROOFGLASS, cap=False, roof=ring(7.1, .06), bottom=True)
    # Pale gutter around the eaves.
    for v in (-7.12, 7.12):
        bar(m, x0-.1, y+v-.1, x1, y+v+.1, EAVES-.18, .3, CREAM)
    bar(m, x0-.12, y-7.1, x0+.1, y+7.1, EAVES-.18, .3, CREAM)
    # Upper frame: posts and crossed ties under the raised light.
    n = 22 if m.detail else 0
    a, b = x0+4.9, x1-4.9
    for t in (-1, 1):
        for z in (12.0, 12.85):
            m.wire((a, y+t*2.3, z), (b, y+t*2.3, z), .07, IRON)
        for i in range(n):
            u, v = a+(b-a)*i/n, a+(b-a)*(i+1)/n
            m.wire((u, y+t*2.3, 12), (v, y+t*2.3, 12.9), .05, IRON)
            m.wire((v, y+t*2.3, 12), (u, y+t*2.3, 12.9), .05, IRON)
        if m.detail:
            for i in range(24):
                u = x0+4.9+(x1-x0-9.8)*i/23
                m.wire((u, y+t*3.6, 11.29), (u, y+t*2.4, 11.99), .04, LEAD)
                if 2 < i < 21:
                    m.wire((u, y+t*2.9, 12.99), (u, y+t*.06, RIDGE+.03), .04, LEAD)
    # Clerestory over the long outer wall.
    bar(m, WEST, s*21.42, EAST-.3, s*21.62, 6.2, EAVES-6.3, DARKIRON, bottom=False)
    if m.detail:
        for i in range(24):
            m.box(WEST+.2+BAY*.985*i, s*21.68, 6.6, .16, .14, 2.6, IRON, top=False, bottom=False)
    # West end stays open below a lattice girder.
    x = WEST-.05
    for z in (5.55, 6.65):
        bar(m, x-.1, s*MID, x+.1, s*HALL, z, .16, IRON)
    cells = 8
    for i in range(cells):
        u, v = MID+13*i/cells, MID+13*(i+1)/cells
        m.wire((x, s*u, 5.65), (x, s*v, 6.7), .07, IRON)
        m.wire((x, s*v, 5.65), (x, s*u, 6.7), .07, IRON)
    for v in (MID+.5, 11.6, 18.4, HALL-.4):
        m.column(x, s*v, .12, .16, EAVES-.12, IRON, 6 if m.detail else 4, cap=False)
    if s > 0:
        panel(m, x+.05, y, 6.8, 13, 2.4, (-1, 0), metal("5d6863"))
        if m.detail:
            for z in (7.15, 7.55, 7.95, 8.35, 8.75):
                panel(m, x, y, z, 13, .08, (-1, 0), metal("39433f"))
    # Shop arches inside, seen through the open end.
    for wall, turn in ((HALL-.04, -1), (MID+.04, 1)):
        for i in range(12 if m.detail else 5):
            u = WEST+1.8+BAY*i
            arch(m, u, s*wall, .15, 2.1, 3.5, (0, s*turn), GLOW if occupied(i, 3+turn) else PANE)
            if m.detail:
                panel(m, u, s*wall, 4.6, 1.0, 1.2, (0, s*turn), GLOW if occupied(i, 1-turn) else PANE)
                m.column(u+BAY/2, s*(wall+turn*.35), .12, .12, 6, IRON, 5, cap=False)
    panel(m, EAST-.4, y, .15, 13, EAVES-.3, (-1, 0), SHADE)
    if m.detail:
        for x in (-27, -13, 1, 15):
            m.light(x, y, 5.6, 6, "ffc279", True)


def middle(m):
    bar(m, WEST, -MID, EAST, MID, .12, 8.5, STOCK, bottom=False)
    for s in (-1, 1):
        # Slate below, a continuous roof light above the avenue.
        for lo, hi, z0, z1, paint in ((MID+.05, 2.4, 8.6, 10.35, SLATE), (2.4, 0, 10.35, 11.05, ROOFGLASS)):
            face(m, [(WEST-.2, s*lo, z0), (EAST+.1, s*lo, z0), (EAST+.1, s*hi, z1), (WEST-.2, s*hi, z1)], (0, s), paint)
        for i in range(6):
            chimney(m, -28.5+10.8*i, s*(MID-1.6), 8.9, 12.4, 1.5, .8)

    # West portico, balcony and the later white upper storey.
    x0, x1 = -38.2, WEST
    bar(m, x0, -8.8, x1, 8.8, 4.7, DECK-4.7, STONE)
    bar(m, x0-.16, -8.96, x1, 8.96, DECK-.2, .2, TRIM)
    for i in range(6):
        column(m, x0+.5, -8.2+16.4*i/5, r=.38)
    for s in (-1, 1):
        column(m, x0+3.1, s*8.2, r=.38)
        balustrade(m, (x0+.3, s*8.6), (x1-1.4, s*8.6), 2)
    balustrade(m, (x0+.2, -8.5), (x0+.2, 8.5), 6)
    for i in range(5):
        y = -6.56+3.28*i
        panel(m, WEST-.05, y, .15, 2.4, 3.9, (-1, 0), DOORS[3])
        panel(m, WEST-.09, y, .7, 2, 2.5, (-1, 0), GLOW if i in (1, 2) else PANE)
    f = -34.2
    bar(m, f, -8.7, WEST, 8.7, DECK, 3.3, WHITE, bottom=False)
    bar(m, f-.25, -8.95, WEST, 8.95, 9.0, .3, WHITE)
    for i in range(7):
        y = -7.35+2.45*i
        w = 2.1 if i == 3 else 1.7
        panel(m, f-.04, y, 6, w, 2.55, (-1, 0), GLOW if i in (1, 3, 4) else PANE)
        if m.detail:
            for t in (-w/2, 0, w/2):
                m.box(f-.07, y+t, 6, .08, .09, 2.55, WHITE, top=False, bottom=False)
            m.box(f-.07, y, 7.6, .08, w, .1, WHITE, top=False)
            if i:
                m.box(f-.1, y-1.225, DECK, .2, .34, 3.3, WHITE, top=False, bottom=False)
    gable(m, f-.1, 0, (-1, 0), 5, 9.3, 11.75, 6, WHITE, SLATE)
    arch(m, f-.16, 0, 9.32, 3.1, 1.6, (-1, 0), CREAM)


def east_front(m):
    """Four rows of granite columns carry a terrace between the lodges."""
    y = SHOP-6.5
    x1 = TIP-.7
    bar(m, EAST-.2, -y, x1, y, 4.7, DECK-4.75, STONE)
    bar(m, EAST, -y, x1+.16, y, DECK-.2, .22, TRIM)
    for row in range(4 if m.detail else 1):
        for i in range(16):
            column(m, x1-.45-3.1*row, -y+.6+(2*y-1.2)*i/15, sides=8 if row == 0 else 5)
    balustrade(m, (x1-.15, -y+.1), (x1-.15, y-.1), 15)
    panel(m, EAST+.03, 0, .15, 2*y, 4.5, (1, 0), STOCK)
    for i in range(9):
        v = -20+5*i
        arch(m, EAST+.08, v, .15, 2.6, 3.7, (1, 0), GLOW if occupied(i, 4) or i == 4 else PANE)
    # The middle range ends in a pedimented stone face with a tall arched light.
    bar(m, EAST, -5.6, EAST+1, 5.6, DECK, 3.8, CREAM, bottom=False)
    bar(m, EAST, -5.9, EAST+1.25, 5.9, 9.3, .25, TRIM)
    gable(m, EAST+1.05, 0, (1, 0), 5.5, 9.55, 11.6, 3, CREAM, SLATE)
    arch(m, EAST+1.05, 0, DECK+.05, 2.7, 3.4, (1, 0), GLOW)
    for s in (-1, 1):
        for t in (2.4, 4.7):
            m.box(EAST+1.1, s*t, DECK, .3, .55, 3.6, TRIM, top=False, bottom=False)
        # Glazed conservatory beside it.
        a, b, front = s*5.7, s*21.3, EAST+4.6
        ring = [(EAST, min(a, b)), (front, min(a, b)), (front, max(a, b)), (EAST, max(a, b))]
        m.prism(ring, DECK, 8.2, glass("6f8d90"), cap=False)
        face(m, [(front, a, 8.2), (front, b, 8.2), (EAST, b, 9.4), (EAST, a, 9.4)], (1, 0), ROOFGLASS)
        for v, w in ((a, -s), (b, s)):
            face(m, [(EAST, v, 8.2), (front, v, 8.2), (EAST, v, 9.4)], (0, w), PANE)
        bar(m, front-.05, a, front+.1, b, 8.12, .16, WHITE)
        for i in range(9 if m.detail else 5):
            n = 8 if m.detail else 4
            v = a+(b-a)*i/n
            m.box(front+.04, v, DECK, .1, .12, 2.5, WHITE, top=False, bottom=False)
            m.wire((front, v, 8.24), (EAST, v, 9.44), .05, WHITE)
        for i in (1, 4, 6):
            panel(m, front+.03, a+(b-a)*(i+.5)/8, DECK+.3, 1.4, 1.9, (1, 0), GLOW)


def build(m):
    # Stone paving under the covered walks and open halls.
    m.box(0, 0, 0, 86, 66, .12, pavers("aaa294"), bottom=False)
    for s in (-1, 1):
        outer_range(m, s)
        hall(m, s)
        for x in (-30.5, -14.3, 14.3, 30.5):
            m.light(x, s*31, 3.7, 4.5, "ffc279", m.detail)
    middle(m)
    east_front(m)
    for y in (-6.5, 6.5):
        m.light(-37.5, y, 4, 5, "ffc279", True)
