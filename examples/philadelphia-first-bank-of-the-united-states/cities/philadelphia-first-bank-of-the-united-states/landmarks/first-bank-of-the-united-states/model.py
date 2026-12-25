"""The First Bank of the United States, 120 South Third Street, Philadelphia.

Local -Y is the marble front on Third Street, +X is north toward Chestnut
Street, +Y is the garden side with the 2026 visitor entrance.
"""
from math import cos, pi, sin, tau
from art import (ashlar, brass, brick, circle, glass, lit, metal,
                 pavers, rectangle, standing_seam, warm)

W, D = 13.83, 11.0            # half the frontage, half the depth
EAVE, RIDGE = 14.25, 18.8     # top of the cornice, top of the copper roof
AX0, AX1, AY0, AY1 = -9.91, 2.66, 13.7, 21.37      # brick addition
DX0, DX1 = -6.36, -.86                             # its raised roof deck

# Openings are spaced evenly between surveyed column lines and wall ends.
COLUMNS = (1.62, 4.95, 6.45)                 # offsets seen in the lidar
END = W-.65                                  # centre of the corner pilaster
MID = (COLUMNS[2]+END)/2
FRONT_BAYS = ((COLUMNS[0]+COLUMNS[1])/2, (COLUMNS[2]+MID)/2, (MID+END)/2)
SIDE_STEP = 2*D/5.2
REAR_STEP = 2*W/7.2

OUTLINE = [(-W, -D), (-7.3, -D), (-7.3, -15.0), (7.3, -15.0), (7.3, -D), (W, -D),
           (W, D), (AX1, D), (AX1, AY1), (AX0, AY1), (AX0, D), (-W, D)]
GROUND = [(-20, -12.2), (-14.9, -12.2), (-10.4, -17.6), (10.4, -17.6), (14.9, -12.2),
          (20, -12.2), (20, -8.2), (15.2, -8.2), (15.2, 12.4), (6.4, 12.4), (6.4, 22.6),
          (-11.3, 22.6), (-11.3, 12.4), (-15.2, 12.4), (-15.2, -8.2), (-20, -8.2)]

PLACE = dict(name="First Bank of the United States", at=[-75.14643770, 39.94805864],
             group="attraction", angle=80.2, view=[0, -1, 7, 18.9, 57, -122],
             detail=60, replace=[OUTLINE], lot=dict(ground=GROUND, surface="plaza"))

MARBLE = ashlar("d9d4c6")
TRIM = "e9e4d6"
SHADE = "bdb8ab"
COLUMN = "e0dac9"
BRICK = brick("9c4c3d")
NEW_BRICK = brick("91493c")
CHIMNEY = brick("8b4336")
COPPER = standing_seam("80604c")
SEAM = metal("6c5141")
GLASS = glass("3b4850")
LINK = glass("44565f")
SASH = "d8d5c9"
FRAME = metal("2c2e2e")
DOOR = "543226"
PAVING = pavers("a3705c")
GLOW = warm("d9b98a")


# ------------------------------------------------------------------ openings

def sash(m, face, s, z, w, h, occupied, rows, stone=False, keyed=True):
    """A painted sash window. Occupied rooms match at both levels of detail."""
    if stone:
        face.panel(s, z-.22, w+.62, h+.5, TRIM, .05)
    elif not m.detail:       # stands in for the lintel, sill and sash
        face.panel(s, z-.2, w+.24, h+.5, TRIM, .06)
    face.panel(s, z, w, h, GLOW if occupied else GLASS, .09)
    if not m.detail:
        return
    face.box(s, z-.2, w+.36, .3, .2, TRIM, .08)
    if stone:
        face.box(s, z+h+.26, w+.86, .5, .2, TRIM, .12)
    elif keyed:
        face.panel(s, z+h, w+.5, .36, TRIM, .06)
        face.panel(s, z+h, .28, .5, TRIM, .09)
    for t in (-w/2+.05, w/2-.05):
        face.panel(s+t, z, .1, h, SASH, .12)
    for t in (-w/6, w/6):
        face.panel(s+t, z, .05, h, SASH, .12)
    for i in range(rows+1):
        thick = .12 if i in (0, rows//2, rows) else .05
        face.panel(s, z+(h-thick)*i/rows, w, thick, SASH, .125)


def used(side, bay, floor):
    return (side*7+bay*5+floor*11+bay*floor*3) % 13 in (2, 8)


# ------------------------------------------------------------- historic block

def corinthian(m, x, y):
    """Fluted marble shaft with a simplified leafy capital."""
    z, top = 1.32, 12.3
    m.box(x, y, z, 1.3, 1.3, .24, TRIM, bottom=False)
    if m.detail:
        m.lathe(x, y, [(.62, z+.24), (.64, z+.36), (.53, z+.46), (.58, z+.56), (.5, z+.64)], TRIM, 14)
        n = 32
        def flutes(r):
            return [(x+r*(1 if i % 2 else .915)*cos(tau*i/n), y+r*(1 if i % 2 else .915)*sin(tau*i/n))
                    for i in range(n)]
        m.sides(flutes(.5), z+.64, flutes(.425), top-1.36, COLUMN)
        m.lathe(x, y, [(.43, top-1.36), (.49, top-1.31), (.43, top-1.24), (.6, top-.84),
                       (.47, top-.8), (.67, top-.36), (.52, top-.32), (.6, top-.16)], TRIM, 10)
        for i in range(4):
            a = pi/4+i*pi/2
            m.box(x+.61*cos(a), y+.61*sin(a), top-.4, .24, .17, .25, TRIM, a, bottom=False)
    else:
        m.column(x, y, z+.24, .5, top-1.6-z, COLUMN, 8, upper=.43, cap=False)
        m.column(x, y, top-1.36, .44, 1.2, TRIM, 8, upper=.66, cap=False)
    m.box(x, y, top-.16, 1.32, 1.32, .16, TRIM, top=False)


def pilaster(m, face, s, w=.98):
    face.box(s, 1.32, w, .5, 9.6, COLUMN, 0, top=False)
    face.box(s, 10.92, w+.12, .62, 1.38, TRIM, 0, top=False)
    if m.detail:
        face.box(s, 1.32, w+.24, .74, .42, TRIM, 0)
        for z, extra in ((11.32, .26), (11.78, .38), (12.12, .46)):
            face.box(s, z, w+extra, .62+extra, .15, TRIM, 0)
        for t in (-.3, -.1, .1, .3):
            face.panel(s+t, 1.9, .07, 8.85, SHADE, .262)


def marble_front(m, face):
    """Seven bays: two at each flank, three behind the columns."""
    bays = [-x for x in FRONT_BAYS[::-1]]+[0, *FRONT_BAYS]
    for x in [k*x for k in (-1, 1) for x in (*COLUMNS, MID, END)]:
        pilaster(m, face, W+x)
    for i, x in enumerate(bays):
        if i != 3:
            sash(m, face, W+x, 2.5, 1.36, 2.95, used(0, i, 0), 6, True)
        sash(m, face, W+x, 7.85, 1.36, 2.65, used(0, i, 1), 6, True)
        if m.detail:
            face.panel(W+x, 6.45, 1.55, .72, SHADE, .05)
            face.panel(W+x, 6.52, 1.41, .58, TRIM, .07)
    # The arched doorway. Its carved panel stays blank.
    face.arch(W, 1.32, 2.5, 4.75, TRIM, .08, 10 if m.detail else 5)
    face.arch(W, 1.32, 1.75, 4.2, GLOW, .13, 10 if m.detail else 5)
    face.panel(W, 1.32, 1.75, 3.05, DOOR, .17)
    if m.detail:
        face.box(W, 4.35, 1.95, .3, .16, TRIM, .12)
        for t in (-.43, .43):
            for z, h in ((1.55, .7), (2.4, .75), (3.3, .85)):
                face.panel(W+t, z, .6, h, "6b4232", .2)
        for a in (.25, .5, .75):
            p = face.pt(W, 4.65, .17)
            q = face.pt(W+.86*cos(pi*a), 4.65+.86*sin(pi*a), .17)
            m.wire(p, q, .03, SASH)
        for t in (-2.0, 2.0):
            m.box(*face.xy(W+t, .62), 3.75, .3, .3, .55, lit("ffc987"))
            m.beam(face.pt(W+t, 4.35, .1), face.pt(W+t, 4.35, .66), .035, FRAME, 4)
    m.light(0, -13.0, 5.2, 7.5, "ffc98d")


def brick_side(m, face, side):
    """Five bays on the flanks, three storeys with blind panels between."""
    for i, t in enumerate(SIDE_STEP*k for k in (-2, -1, 0, 1, 2)):
        s = D+t
        sash(m, face, s, 2.5, 1.3, 2.85, used(side, i, 0), 6)
        sash(m, face, s, 7.5, 1.3, 2.9, used(side, i, 1), 6)
        sash(m, face, s, 11.55, 1.3, 1.42, used(side, i, 2), 4, keyed=False)
        if m.detail:
            face.panel(s, 6.2, 1.35, .62, CHIMNEY, .03)
            face.panel(s, .35, 1.05, .5, FRAME, .16)


def garden_side(m, face):
    # Bays hidden by the glass link are not repeated behind it.
    for i, x in enumerate(REAR_STEP*k for k in (-3, 1, 2, 3)):
        s = W-x
        sash(m, face, s, 2.5, 1.3, 2.85, used(2, i, 0), 6)
        sash(m, face, s, 7.5, 1.3, 2.9, used(2, i, 1), 6)
        sash(m, face, s, 11.55, 1.3, 1.42, used(2, i, 2), 4, keyed=False)
        if m.detail:
            face.panel(s, 6.2, 1.35, .62, CHIMNEY, .03)
            face.panel(s, .35, 1.05, .5, FRAME, .16)


def quoins(m):
    """Marble returns bond into the brick at both front corners."""
    for x in (-1, 1):
        for i in range(17 if m.detail else 0):
            depth = .95 if i % 2 else .6
            m.box(x*(W-.17), -D+depth/2, 1.32+i*.69, .4, depth, .69, TRIM, top=False, bottom=False)


def cornice(m):
    wall = rectangle(0, 0, 2*W, 2*D)
    front = m.wall((-W, -D), (W, -D))
    for x in (-10.4, 10.4):       # entablature of the flanks
        m.box(x, -D+.1, 12.3, 6.95, .5, 1.1, MARBLE, top=False)
        if m.detail:
            m.box(x, -D+.06, 12.68, 7.0, .58, .1, TRIM)
    m.box(0, 0, 13.3, 2*W+.4, 2*D+.4, .33, TRIM, top=False)
    m.prism(rectangle(0, 0, 2*W+1.45, 2*D+1.45), 13.72, 14.0, TRIM, bottom=True, cap=False)
    m.prism(rectangle(0, 0, 2*W+1.45, 2*D+1.45), 14.0, EAVE, TRIM, cap=metal("8d8a80"),
            roof=rectangle(0, 0, 2*W+1.9, 2*D+1.9))
    m.box(0, 0, 13.6, 2*W+.5, 2*D+.5, .13, TRIM, top=False, bottom=False)
    if m.detail:
        for face in m.walls(wall):
            n = round(face.length/.82)
            for i in range(n):
                s = (i+.5)*face.length/n
                x, y = face.xy(s)
                if y < -D+.1 and abs(x) < 7.2:
                    continue
                face.box(s, 13.47, .3, .56, .25, TRIM, .36, top=False)


def balustrade(m):
    """White rail around the roof, broken by the chimneys and the portico."""
    x, y, z, top = W-.25, D-.25, EAVE, 15.85
    runs = [((-x, -y), (-7.55, -y)), ((7.55, -y), (x, -y)), ((x, -y), (x, y)),
            ((x, y), (-x, y)), ((-x, y), (-x, -y))]
    stacks = [(sx*13.55, yy) for sx in (-1, 1) for yy in (5.95, -2.05, -6.2)]+[(-5.2, 10.7), (5.15, 10.7)]
    for a, b in runs:
        rail = m.wall(a, b)
        s = rail.length/2
        rail.box(s, z, rail.length, .34, .34, TRIM)
        rail.box(s, top-.22, rail.length, .36, .22, TRIM)
        n = max(2, round(rail.length/3.05))
        for i in range(n+1):
            rail.box(rail.length*i/n, z, .5, .44, top-z+.03, TRIM)
        count = round(rail.length/.4) if m.detail else 0
        for i in range(count):
            t = rail.length*(i+.5)/count
            px, py = rail.xy(t)
            near = abs(t*n/rail.length-round(t*n/rail.length))*rail.length/n < .34
            if near or any(abs(px-cx) < .85 and abs(py-cy) < .85 for cx, cy in stacks):
                continue
            m.box(px, py, z+.34, .17, .17, top-z-.56, TRIM, top=False, bottom=False)
    for i, (cx, cy) in enumerate(stacks):
        w, d = (.8, 1.5) if i < 6 else (1.4, .8)
        m.box(cx, cy, 14.1, w, d, 4.95, CHIMNEY, bottom=False)
        m.box(cx, cy, 19.05, w+.12, d+.12, .3, CHIMNEY, top=FRAME)


def main_roof(m):
    a, b = (-3.05, .06, RIDGE), (3.05, .06, RIDGE)
    p = [(x, y, 14.45) for x, y in rectangle(0, 0, 2*W-.1, 2*D-.1)]
    m.quad(p[0], p[1], b, a, COPPER)
    m.tri(p[1], p[2], b, COPPER)
    m.quad(p[2], p[3], a, b, COPPER)
    m.tri(p[3], p[0], a, COPPER)
    m.box(.4, 2.7, 17.5, .8, .8, .62, SEAM, bottom=False)
    if m.detail:
        for u, v in ((a, b), (p[0], a), (p[1], b), (p[2], b), (p[3], a)):
            m.wire(tuple(q+(.05 if i == 2 else 0) for i, q in enumerate(u)),
                   tuple(q+(.05 if i == 2 else 0) for i, q in enumerate(v)), .07, SEAM)


def portico(m):
    for x in [k*x for k in (-1, 1) for x in COLUMNS]:
        corinthian(m, x, -14.15)
    # Marble steps wrap the open ends of the platform.
    steps = 8 if m.detail else 4
    for i in range(steps):
        z = 1.32*(i+1)/steps
        k = (steps-1-i)/(steps-1)
        x, y = 7.65+1.75*k, -14.95-1.85*k
        m.box(0, (y-D)/2, -.3 if i == 0 else 1.32*i/steps, 2*x, -D-y, z-(-.3 if i == 0 else 1.32*i/steps),
              MARBLE, top=TRIM, bottom=False)
    front, back = -14.6, -D
    mid, depth = (front+back)/2, back-front
    m.box(0, mid, 12.3, 13.8, depth, 1.1, MARBLE, top=False)
    m.box(0, mid, 13.3, 14.05, depth+.2, .42, TRIM, top=False, bottom=False)
    if m.detail:
        m.box(0, mid-.03, 12.68, 13.92, depth+.06, .1, TRIM)
        for i in range(18):
            x = -6.8+i*.8
            m.box(x, front-.3, 13.47, .3, .5, .25, TRIM, top=False)
        for sx in (-1, 1):
            for i in range(4):
                m.box(sx*7.2, -14.3+i*.82, 13.47, .5, .3, .25, TRIM, top=False)
    m.box(0, (-15.3+back)/2, 13.72, 15.2, back+15.3, .5, TRIM, top="b7b2a5")
    # Pediment. The historic carving is left as a plain field.
    tip, e, f = 17.25, 7.6, -15.3
    m.tri((-e+.5, front, 14.22), (e-.5, front, 14.22), (0, front, 17.0), MARBLE)
    band = .46
    for sx in (-1, 1):
        lo, hi = (sx*e, f), (0, f)
        q = [(*lo, 14.25-.02), (*hi, tip-band), (*hi, tip), (*lo, 14.27)]
        s = [(*lo, 14.23), (sx*e, front, 14.23), (0, front, tip-band), (*hi, tip-band)]
        r = [(sx*e, f, 14.27), (sx*e, -D, 14.27), (sx*7.1, -D, 14.47), (0, -3.82, tip), (0, f, tip)]
        if sx > 0:
            q, s = [q[1], q[0], q[3], q[2]], s[::-1]
        else:
            r = r[::-1]
        m.quad(*q, TRIM)
        m.quad(*s, TRIM)
        for i in range(1, 4):
            m.tri(r[0], r[i], r[i+1], COPPER)
        if m.detail:
            for i in range(9):
                t = (i+.6)/9.6
                x = sx*e*(1-t)
                m.box(x, front-.3, 14.27+(tip-14.27)*t-band-.17, .26, .5, .2, TRIM, top=False)
            m.wire((sx*7.1, -D, 14.52), (0, -3.82, tip+.05), .06, SEAM)
    if m.detail:
        m.wire((0, f, tip+.04), (0, -3.82, tip+.04), .07, SEAM)


# ------------------------------------------------------- 2026 rear addition

def addition(m):
    x0, x1, y0, y1 = AX0, AX1, AY0, AY1
    cx, cy = (x0+x1)/2, (y0+y1)/2
    eave, knee, deck, para = 11.65, 14.3, 15.9, 16.35
    profile = [(x0, .0), (x1, .0), (x1, eave), (DX1, knee), (DX0, knee), (x0, eave)]
    for y, flip in ((y1, True), (y0, False)):
        ring = [(x, y, z) for x, z in profile]
        if flip:
            ring = ring[::-1]
        for i in range(1, len(ring)-1):
            m.tri(ring[0], ring[i], ring[i+1], NEW_BRICK)
    m.quad((x1, y0, 0), (x1, y1, 0), (x1, y1, eave), (x1, y0, eave), NEW_BRICK)
    m.quad((x0, y1, 0), (x0, y0, 0), (x0, y0, eave), (x0, y1, eave), NEW_BRICK)
    m.box(cx, cy, -.35, x1-x0+.16, y1-y0+.16, 1.15, MARBLE, bottom=False)
    # Two copper slopes meet the brick sides of a raised, flat roof deck.
    for x, xe, sx in ((DX1, x1, 1), (DX0, x0, -1)):
        o = xe+sx*.55
        zo = eave-.55*.745+.06
        q = [(o, y0-.05, zo), (o, y1+.05, zo), (x, y1+.05, knee+.06), (x, y0-.05, knee+.06)]
        m.quad(*(q if sx > 0 else q[::-1]), COPPER)
        m.box(xe+sx*.22, cy, zo-.42, .62, y1-y0+.1, .4, TRIM, top=False)
        if m.detail:
            m.box(xe+sx*.1, cy, zo-.72, .34, y1-y0+.06, .3, TRIM, top=False)
            m.beam((xe, y1, eave+.05), (x, y1, knee+.05), .1, TRIM, 4)
    dx = (DX0+DX1)/2
    m.box(dx, cy, knee-.2, DX1-DX0, y1-y0, deck-knee+.2, NEW_BRICK, top=metal("a5a49d"), bottom=False)
    for y in (y0+.2, y1-.2):
        m.box(dx, y, knee-.2, DX1-DX0, .4, para-knee+.2, NEW_BRICK, top=TRIM, bottom=False)
        inward = .13 if y < cy else -.13
        for x in (DX0+.45, DX1-.45):
            m.box(x, y+inward, knee-.2, .94, .68, 16.68-knee+.2, NEW_BRICK, bottom=False)
            m.box(x, y+inward, 16.68, 1.06, .8, .22, TRIM)
    west = m.wall((x1, y1), (x0, y1))
    for k, z in enumerate((2.3, 7.35)):
        s, w, h = west.length/2, 3.1, 2.95
        west.panel(s, z, w, h, LINK, .06)
        # One occupied room upstairs, a desk lamp's worth below.
        west.panel(s+(-.78 if k else .78), z, 1.5, h, GLOW, .08)
        west.box(s, z+h, w+.5, .3, .32, TRIM, .02)
        west.box(s, z-.2, w+.3, .3, .2, TRIM, .04)
        if m.detail:
            for i in range(5):
                west.panel(s-w/2+w*i/4, z, .1, h, FRAME, .12)
            for i in range(4):
                west.panel(s, z+(h-.1)*i/3, w, .1, FRAME, .125)
    south = m.wall((x0, y1), (x0, y0))
    for z in (2.3, 7.35):
        south.panel(5.3, z, 1.05, 2.95, GLASS, .06)
        if m.detail:
            south.box(5.3, z+2.95, 1.45, .3, .3, TRIM, .02)
            south.box(5.3, z-.18, 1.3, .3, .18, TRIM, .04)
            south.panel(5.3, z, .08, 2.95, FRAME, .1)
            south.panel(5.3, z+1.4, 1.05, .1, FRAME, .1)
    # Garden entrance, with a thin steel canopy and no lettering.
    north = m.wall((x1, y0), (x1, y1))
    s = 3.45
    north.panel(s, .1, 3.6, 5.0, TRIM, .1)
    north.panel(s, .1, 2.75, 4.5, LINK, .13)
    north.panel(s, .12, 1.5, 2.5, GLOW, .15)
    north.box(s, 3.05, 4.7, 1.7, .2, FRAME, .85)
    if m.detail:
        for t in (-1.38, -.76, 0, .76, 1.38):
            north.panel(s+t, .1, .1, 4.5, FRAME, .18)
        for z in (2.62, 4.5):
            north.panel(s, z, 2.75, .12, FRAME, .18)
        for t in (-2.1, 2.1):
            m.wire(north.pt(s+t, 3.25, 1.6), north.pt(s+t, 5.0, .05), .03, FRAME)
        for z, h, c in ((7.2, 2.3, TRIM), (7.29, 2.12, NEW_BRICK)):
            north.panel(s, z, 3.4 if c is TRIM else 3.22, h, c, .04 if c is TRIM else .06)
    m.light(*north.xy(s, 1.6), 2.6, 4.5, "ffcf96")


def glass_link(m):
    x0, x1, y0, y1 = AX0+.35, AX1-.35, D, AY0
    m.box((x0+x1)/2, (y0+y1)/2, -.2, x1-x0, y1-y0, 11.45, LINK, top=False, bottom=False)
    m.box((x0+x1)/2, (y0+y1)/2, 11.25, x1-x0+.2, y1-y0, .25, FRAME, top=metal("85857f"))
    m.box((DX0+DX1)/2, 12.86, 11.5, DX1-DX0-.2, 1.8, 2.75, LINK, top=False, bottom=False)
    m.box((DX0+DX1)/2, 12.86, 14.25, DX1-DX0, 1.8, .2, FRAME, top=metal("85857f"))
    for k, face in enumerate((m.wall((x1, y0), (x1, y1)), m.wall((x0, y1), (x0, y0)))):
        s = face.length/2
        face.panel(s+.6, .4 if k else 4.0, 1.05, 2.9, GLOW, .03)
        if m.detail:
            for t in (-1.28, -.02, 1.24):
                face.panel(s+t, 0, .11, 11.3, FRAME, .06)
        for z in (3.5, 7.4):
            face.panel(s, z, face.length, .24, FRAME, .07)


# ------------------------------------------------------------------ grounds

def gates(m):
    """Paired marble piers beside the front corners. The gate badge is omitted."""
    y = -10.1
    for sx in (-1, 1):
        for x in (15.0, 18.7):
            m.box(sx*x, y, -.2, 1.5, 1.5, .65, SHADE, bottom=False)
            m.box(sx*x, y, .45, 1.28, 1.28, 2.95, MARBLE, top=False, bottom=False)
            m.box(sx*x, y, 3.4, 1.65, 1.65, .32, TRIM)
            if m.detail:
                m.lathe(sx*x, y, [(.28, 3.72), (.2, 3.86), (.52, 4.16), (.55, 4.26), (.12, 4.44), (0, 4.6)], SHADE, 10)
            else:
                m.column(sx*x, y, 3.72, .3, .75, SHADE, 6, upper=.2)
        if m.detail:
            for i in range(9):
                x = sx*(15.95+i*.225)
                m.beam((x, y, .12), (x, y, 2.45+.5*sin(pi*(i+.5)/9)), .04, FRAME, 4)
            for z in (.2, 1.25, 2.4):
                m.beam((sx*15.7, y, z), (sx*18.0, y, z), .05, FRAME, 4)
            for i in range(6):
                a, b = (sx*(15.75+2.2*(i+k)/6) for k in (0, 1))
                m.beam((a, y, 2.5+.62*sin(pi*i/6)), (b, y, 2.5+.62*sin(pi*(i+1)/6)), .04, FRAME, 4)


def build(m):
    m.cap(GROUND, .03, PAVING)
    m.prism(rectangle(0, 0, 2*W+.24, 2*D+.24), -.4, 1.32, MARBLE, cap=TRIM)
    faces = m.walls(rectangle(0, 0, 2*W, 2*D))
    for i, face in enumerate(faces):
        face.panel(face.length/2, 1.32, face.length, 12.0, BRICK if i else MARBLE, 0)
    marble_front(m, faces[0])
    brick_side(m, faces[1], 1)
    garden_side(m, faces[2])
    brick_side(m, faces[3], 3)
    quoins(m)
    cornice(m)
    balustrade(m)
    main_roof(m)
    portico(m)
    glass_link(m)
    addition(m)
    gates(m)
