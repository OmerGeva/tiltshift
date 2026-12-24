"""253-255 Church Street. The 1927 brick front on an 1860s Tribeca loft.

Local +X runs south along Church Street and +Y runs back into the block.
Z starts at the Church Street sidewalk. Plan and roof levels are surveyed.
Storey spacing and facade relief are estimated by eye.
"""
from math import cos, pi, sin

from art import brick, glass, metal, warm

PLACE = dict(name="253 Church Street", at=[-74.0053233, 40.7178755], angle=-120.863,
             group="building", detail=110, view=[0, -3, 14, 20.3, 38, 101],
             anchor=[0, -3, 31], replace=[[0, 0, 5, 5]])

FRONT, BACK, STEP = -7.89, 9.06, 6.70
LEFT, RIGHT, WING = -7.72, 7.19, .08
SKIN = .24                       # depth of the brick grid in front of the glass
ROOF = 24.8

BUFF = brick("a08a73")
PANEL = brick("8d7561")
SIDE = brick("b08672")
REAR = brick("9b8270")
STONE = "cfc3b0"
CORNICE = "5a3b36"
BLACK = "24282b"
SASH = "302d2c"
COPING = "b9ada0"
TAR = "55555a"
RIB = "45464b"
LEAD = metal("8d979c")
DARK = glass("405160")
SHADE = glass("7d8a90")
LIT = warm("66675f")

BASE = 10.32                     # sill of the third storey
PITCH = 3.62
HIGH = 2.4
END, MIDDLE, PIER = .96, 1.03, .50
# Occupied rooms, shared by both detail levels.
ROOMS = {(0, 1), (0, 6), (1, 3), (2, 0), (2, 5), (2, 6), (3, 2)}
BLINDS = {(0, 3), (1, 0), (1, 6), (2, 2), (3, 0), (3, 4), (3, 7)}


def bays(width):
    """Centres of the eight openings and the opening width."""
    half = (width-MIDDLE)/2-END
    opening = (half-3*PIER)/4
    out = []
    for start in (END, END+half+MIDDLE):
        out += [start+opening/2+i*(opening+PIER) for i in range(4)]
    return out, opening


def sash(w, s, z, span, h, tint, detail):
    if not detail:
        w.panel(s, z, span, h, tint, .03)
        return
    w.panel(s, z, span, h, SASH, .03)
    w.panel(s, z+.07, span-.15, h/2-.1, tint, .06)
    w.panel(s, z+h/2+.04, span-.15, h/2-.11, tint, .06)


def upper(m, w):
    """Four storeys of paired four-bay groups between plain brick piers."""
    centres, opening = bays(w.length)
    top = 24.36
    mid = w.length/2
    for s, width in ((END/2, END), (mid, MIDDLE), (w.length-END/2, END)):
        w.box(s, 10.14, width, SKIN, top-10.14, BUFF, SKIN/2, top=False)
    for group in (0, 4):
        for i in range(3):
            s = (centres[group+i]+centres[group+i+1])/2
            w.box(s, 10.14, PIER, SKIN-.02, top-10.14, BUFF, SKIN/2-.01, top=False)
    for j in range(4):
        z = BASE+j*PITCH
        head = z+HIGH
        rise = (z+PITCH if j < 3 else top)-head
        for i, s in enumerate(centres):
            tint = LIT if (j, i) in ROOMS else SHADE if (j, i) in BLINDS else DARK
            sash(w, s, z, opening, HIGH, tint, m.detail)
            w.box(s, head, opening, .13, rise, PANEL, .065, top=False)
            if not m.detail:
                continue
            w.box(s, z-.13, opening-.01, .2, .13, STONE, .13)
            w.box(s, head, opening-.01, .055, .2, "75604f", .155)
            if j == 2:                       # basket weave below the top storey
                for k in range(4):
                    w.panel(s+opening*(k-1.5)/4, head+.38, opening/8, .5,
                            "a08871" if k % 2 else "7a6453", .137)
    if m.detail:
        # Window units seen in the recent street photograph.
        for j, i in ((0, 6), (1, 1), (1, 4), (1, 6), (3, 0), (3, 3), (3, 5)):
            w.box(centres[i], BASE+j*PITCH, .64, .42, .4, "b8b9b4", .22)


def crown(m, w):
    """Belt, basket-weave parapet and unequal end piers."""
    n = w.length
    w.box(n/2, 24.36, n, .52, .22, "806a59", .08)
    w.box(n/2, 24.58, n-1.9, .43, 1.6, BUFF, .035)
    w.box(n/2, 26.18, n-1.9, .55, .13, COPING, .035)
    w.box(.48, 24.58, .96, .74, 2.72, BUFF, -.1)
    w.box(.48, 27.3, 1.06, .84, .15, COPING, -.1)
    w.box(n-.48, 24.58, .96, .94, 3.72, BUFF, -.2)
    w.box(n-.48, 28.3, 1.08, 1.06, .2, "705a4b", -.2)
    w.box(n/2, 24.58, .82, .09, 1.58, BUFF, .295)
    if not m.detail:
        return
    for start in (1.18, n/2+.62):
        span = n/2-1.8
        for k in range(12):
            s = start+span*(k+.5)/12
            if k % 2:
                w.panel(s, 24.86, .3, 1.02, "7a6453", .262)
            else:
                for q in range(3):
                    w.panel(s, 24.9+q*.36, .42, .18, "b29c84", .262)


def shopfront(m, w, s, span, lit):
    """Black metal shop window with a blank fascia. No lettering."""
    w.panel(s, .02, span, 4.62, BLACK, .03)
    w.box(s, 3.5, span, .2, 1.12, "2d3134", .11)
    w.box(s, .02, span, .16, .42, "393b3c", .09)
    count = 3
    for i in range(count):
        at = s+span*((i+.5)/count-.5)
        w.panel(at, .5, span/count-.12, 2.9, glass("3d4a50"), .06)
        if i in lit:
            w.panel(at+.12, 1.35, span/count-.62, 1.3, warm("716653"), .09)
    if m.detail:
        w.box(s, 2.72, span, .08, .07, BLACK, .1)
        w.box(s, 4.62, span+.02, .27, .09, "4c4540", .13)


def herringbone(w, s, span, z, h):
    """Two courses of opposed diagonal bricks around a small lozenge."""
    m = w.model
    count = round(span/.42)
    step = span/count
    for row in range(2):
        for i in range(count):
            a = s-span/2+i*step
            if abs(a+step/2-s) < .42:
                continue
            lo, hi = z+row*h/2, z+(row+1)*h/2
            shift = step*.55
            p, q = (a, a+shift) if row else (a+shift, a)
            m.quad(w.pt(p, lo+.02, .185), w.pt(p+step*.38, lo+.02, .185),
                   w.pt(q+step*.38, hi-.02, .185), w.pt(q, hi-.02, .185), "ab967e")
    m.quad(w.pt(s, z+.06, .2), w.pt(s+.36, z+h/2, .2),
           w.pt(s, z+h-.06, .2), w.pt(s-.36, z+h/2, .2), "514640")


def doorway(m, w, s):
    """The south entrance, with stepped jambs and a rounded brick pediment."""
    w.panel(s, .02, 1.36, 3.12, BLACK, .06)
    w.panel(s, .14, 1.06, 2.2, glass("36413f"), .09)
    w.panel(s, 2.5, 1.06, .5, warm("7d6c50"), .09)
    for side in (-1, 1):
        w.box(s+side*.87, 0, .38, .37, 3.2, BUFF, .185)
    w.box(s, 3.2, 2.2, .44, .27, "77604f", .22)
    m.light(*w.pt(s, 2.9, .75), 3.6, "ffc98d")
    # Shaped gable. A shoulder on each side rises to a semicircle.
    half = [(1.0, 3.47), (.86, 3.72), (.68, 3.95), (.66, 4.6), (.88, 4.62), (.88, 4.78)]
    steps = 8 if m.detail else 4
    arc = [(.66*cos(pi*i/steps), 4.78+.62*sin(pi*i/steps)) for i in range(steps+1)]
    rim = half+arc+[(-x, z) for x, z in reversed(half)]
    centre = w.pt(s, 4.3, .29)
    for a, b in zip(rim, rim[1:]+rim[:1]):
        m.tri(centre, w.pt(s+a[0], a[1], .29), w.pt(s+b[0], b[1], .29), BUFF)
        m.quad(w.pt(s+a[0], a[1], .1), w.pt(s+b[0], b[1], .1),
               w.pt(s+b[0], b[1], .29), w.pt(s+a[0], a[1], .29), BUFF)
    count = 14 if m.detail else 8
    oval = [w.pt(s+.36*cos(2*pi*i/count), 4.52+.49*sin(2*pi*i/count), .315)
            for i in range(count)]
    for a, b in zip(oval, oval[1:]+oval[:1]):
        m.tri(w.pt(s, 4.52, .315), a, b, "4f4a42")
    if m.detail:
        m.rail([w.pt(s+x*1.05, z+.02, .31) for x, z in arc], .055, "79614f", 5)
        for side in (-1, 1):
            w.box(s+side*.87, 2.82, .48, .46, .12, "77604f", .23)


def base(m, w):
    """Double-height base, broad second-floor windows and metal cornice."""
    n = w.length
    mid = n/2
    for s, width in ((END/2, END), (mid, MIDDLE), (n-END/2, END)):
        w.box(s, -.6, width, SKIN, 9.75, BUFF, SKIN/2, top=False)
        w.box(s, -.6, width+.06, .36, 1.2, "6b6058", .16)
        w.box(s, 8.72, width+.07, .33, .16, CORNICE, .165)
    span = mid-END-MIDDLE/2
    left = END+span/2
    right = mid+MIDDLE/2+span/2
    shopfront(m, w, left, span, (0, 2))
    shop = span-2.12
    shopfront(m, w, right-1.06, shop, (1,))
    door = right+span/2-1.06
    w.box(door, 0, 2.12, .1, 5.8, BUFF, .05, top=False)
    doorway(m, w, door)
    for s, width in ((left, span), (right, span)):
        w.box(s, 4.71, width, .17, 1.09, PANEL, .085, top=False)
        if m.detail:
            at, wide = (s, width-.2) if s == left else (s-1.06, shop-.2)
            herringbone(w, at, wide, 4.82, .86)
        w.box(s, 5.8, width, .32, .14, STONE, .16)
        w.panel(s, 5.94, width, 3.21, BLACK, .03)
        for at, wide in ((-.37, .22), (0, .46), (.37, .22)):
            x = s+at*width
            pane = width*wide-.08
            on = s == left and at == .37 or s == right and at == -.37
            w.panel(x, 6.06, pane, 2.86, glass("394a56"), .06)
            if on:
                w.panel(x, 6.16, pane-.16, 1.6, LIT, .085)
            if m.detail:
                w.box(x, 8.02, pane, .07, .08, BLACK, .09)
    w.box(mid, 9.15, n, .36, .82, CORNICE, .18)
    w.box(mid, 9.15, n+.02, .48, .12, "6d4a43", .24)
    w.box(mid, 9.92, n+.04, .66, .22, "684640", .33, top="76564e")


def back(m, ring):
    """Rear openings are generic because no clear public rear view was found."""
    wing = m.wall(ring[2], ring[3])
    court = m.wall(ring[3], ring[4])
    yard = m.wall(ring[4], ring[5])
    for w, count, lit in ((wing, 3, {(1, 1), (4, 0)}), (court, 0, ()),
                          (yard, 3, {(2, 2), (5, 1)})):
        for j in range(6):
            z = .9 if j == 0 else 5.6 if j == 1 else BASE+(j-2)*PITCH
            for i in range(count):
                s = w.length*(i+.5)/count
                sash(w, s, z, 1.12, 2.05, LIT if (j, i) in lit else DARK, m.detail)
                if m.detail:
                    w.box(s, z-.13, 1.3, .16, .13, STONE, .08)


def skylight(m, x, y):
    m.box(x, y, ROOF, 1.8, 2.5, .3, LEAD, top=False, bottom=False)
    a = [(x-.9, y-1.25), (x+.9, y-1.25), (x+.9, y+1.25), (x-.9, y+1.25)]
    b = [(x-.12, y-.5), (x+.12, y-.5), (x+.12, y+.5), (x-.12, y+.5)]
    m.prism(a, ROOF+.3, ROOF+.86, glass("7f979f"), LEAD, roof=b)


def rooftop(m, ring):
    # Low party walls. The front parapet belongs to crown().
    for k, (a, b) in enumerate(zip(ring, ring[1:]+ring[:1])):
        if k == 0:
            continue
        w = m.wall(a, b)
        paint = SIDE if k in (1, 2) else REAR
        w.box(w.length/2, ROOF-.02, w.length, .3, .74, paint, -.15)
        w.box(w.length/2, ROOF+.72, w.length+.02, .38, .09,
              "bd806a" if k in (1, 2) else COPING, -.15)
    # Elevator bulkhead, then a lower shed that falls toward the rear.
    x0, x1 = 4.5, RIGHT-.02
    m.box((x0+x1)/2, -3.3, ROOF, x1-x0, 3.7, 3.9, SIDE, top=TAR, bottom=False)
    m.box((x0+x1)/2, -3.3, 28.7, x1-x0+.12, 3.82, .14, "8f6657", top=TAR)
    p, q = -1.45, 4.55
    hi, lo = 27.25, 25.72
    m.quad((x0, p, hi), (x1, p, hi), (x1, q, lo), (x0, q, lo), TAR)
    m.quad((x0, q, ROOF), (x0, p, ROOF), (x0, p, hi), (x0, q, lo), PANEL)
    m.quad((x1, p, ROOF), (x1, q, ROOF), (x1, q, lo), (x1, p, hi), SIDE)
    m.quad((x1, q, ROOF), (x0, q, ROOF), (x0, q, lo), (x1, q, lo), PANEL)
    # Raised planted terrace behind the south half of the front parapet.
    m.box(3.62, -6.25, ROOF, 6.2, 2.45, .5, "746c61", bottom=False)
    m.box(.58, -6.25, ROOF, .26, 2.7, 1.5, COPING, bottom=False)
    m.box(2.55, -4.95, ROOF, 3.9, .26, 1.5, COPING, bottom=False)
    m.box(3.3, -7.08, 25.3, 4.8, .5, .55, "71523e", top="5f7548", bottom=False)
    for x in (-3, 3):
        skylight(m, x, 0)
    # Pale sleepers near the front and dark seams on the rear membrane.
    for x, y, d in ((-4.15, -6.3, 4.0), (-3.6, -5.35, 5.4), (-3.6, -4.05, 5.6)):
        m.box(x, y, ROOF, d, .2, .16, "dedbd2", bottom=False)
    for i in range(6 if m.detail else 0):
        y = 2.1+i*.76
        right = x0-.2 if y < 4.7 else RIGHT-.4
        m.box((LEFT+.4+right)/2, y, ROOF, right-LEFT-.4, .2, .035, RIB, bottom=False)
    m.box(1.35, 8.45, ROOF, .62, .62, 1.6, REAR, bottom=False)
    if m.detail:
        m.box(1.35, 8.45, 26.4, .76, .76, .12, COPING)
        m.column(5.9, 7.2, ROOF, .14, 1.0, LEAD, 8)
        m.column(-5.6, 4.1, ROOF, .13, .7, LEAD, 8)
        m.box(x0-.03, -2.3, ROOF, .08, .95, 2.05, "4b5153", bottom=False)
        for x, y in ((1.6, -5.45), (4.7, -5.5)):
            m.box(x, y, 25.3, .55, .5, .45, "71523e", top="688050", bottom=False)
        for x in (1.35, 2.6, 3.9, 5.2):
            m.ellipsoid(x, -7.05, 26.02, .42, .26, .34, "667c4c", 6, 4)


def build(m):
    f = FRONT+SKIN
    ring = [(LEFT, f), (RIGHT, f), (RIGHT, BACK), (WING, BACK),
            (WING, STEP), (LEFT, STEP)]
    walls = m.walls(ring)
    for i, w in enumerate(walls):
        paint = PANEL if i == 0 else SIDE if i == 1 else REAR
        m.quad(w.pt(0, -.6), w.pt(w.length, -.6),
               w.pt(w.length, ROOF), w.pt(0, ROOF), paint)
    m.cap(ring, ROOF, TAR)
    front = walls[0]
    base(m, front)
    upper(m, front)
    crown(m, front)
    # Rear walls in ring order: back of the wing, its court side, the main yard.
    back(m, [None, None, ring[2], ring[3], ring[4], ring[5]])
    rooftop(m, ring)
