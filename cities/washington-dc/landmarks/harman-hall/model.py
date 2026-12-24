"""Sidney Harman Hall: a glass theatre lobby under a stone and glass office block."""
from art import (rectangle, ashlar, metal, glass, clear_glass, window, warm, washed,
                 pavers, turf, lit)
from details import cafe

PLACE = dict(
    name='Sidney Harman Hall',
    at=[-77.0203852, 38.8970183],
    angle=0,
    group='theater',
    detail=62,
    replace=[[0, 0, 4, 4]],
    view=[-1.5, 6, 17, 18.35, 55, 152],
)

W, E, N, S = -21.15, 18.47, 22.0, -25.6      # survey wall lines
WING, BACK, STEP = 26.19, -24.56, -8.82      # Sixth Street arm
CW, CE = -17.3, 16.33                        # projecting office glass
BW, BE = -14.07, 13.48                       # projecting lobby glass
FRONT, BOX = 23.1, 24.36
BASE, ROOF, FLOOR = -3, 36.4, 3.25
BAY = (CE-CW)/11

stone = ashlar("cfc3ad")
trim = "ddd3bf"
silver = metal("b9c8cf")
dark = metal("485259")
blue = glass("86a5b4")
pane = glass("6d8d99")
sheet = clear_glass("bfe0ee")
bright = window("8ba3a5")
copper = warm("b8622f")
red = washed("ad2f29")
deck = pavers("d3c7b0")
gravel = "bdb29d"
sedum = turf("66734b")


def level(n):
    """Finished height of an office floor. The fourth starts above the hall."""
    return 10.9+FLOOR*(n-4)


def occupied(a, b, salt=0):
    return (a*7+b*11+a*b*3+salt) % 13 in (2, 7)


def opening(w, s, n, wide, salt):
    """One punched window. The same rooms are lit in both levels of detail."""
    z = level(n)+.72
    w.panel(s, z, wide, 2.02, bright if occupied(round(s*2), n, salt) else pane, .05)
    if w.model.detail:
        w.panel(s, z-.36, wide, .33, "777a76", .05)
        if wide > 1.5:
            w.panel(s, z, .09, 2.02, silver, .09)


def strip(w, s, wide, low, top, salt):
    """A vertical run of office glass between stone bays."""
    m = w.model
    w.panel(s, low, wide, top-low, blue, .07)
    for n in range(4, 12):
        z = level(n)
        if z < low-.1 or z > top-1:
            continue
        if occupied(round(s), n, salt):
            w.panel(s, z+.62, wide*.86, 2.05, bright, .1)
        if m.detail:
            for h in (.12, .5):
                w.box(s, z+h, wide+.08, .2, .1, silver, .12)
    if m.detail:
        w.box(s, low, .09, .16, top-low, silver, .1)


def office_glass(m):
    """Eleven bays, reaching lower at each end to frame the lobby."""
    top = 32.25
    def block(a, b, z, h, bottom=True):
        m.box((a+b)/2, (N+FRONT)/2, z, b-a, FRONT-N, h, blue, top=silver, bottom=bottom)
    block(CW, CE, level(6), top-level(6))
    block(CW, BW, level(4), level(6)-level(4))
    block(BE, CE, level(4), level(6)-level(4))
    w = m.wall((CE, FRONT), (CW, FRONT))
    runs = [(n, 0, 11) for n in range(6, 11)]+[(n, a, a+1) for n in (4, 5) for a in (0, 10)]
    for n, a, b in runs:
        z = level(n)
        for j in range(a, b):
            if n < 10 and occupied(j, n, 5):
                w.panel((j+.5)*BAY, z+.66, BAY*.62, 2.05, bright, .05)
            elif m.detail and n < 10 and (j*5+n*3) % 7 < 2:
                w.panel((j+.5)*BAY, z+.66, BAY*.62, 2.05, glass("8db7cb"), .05)
        for h in ((.08, .52) if m.detail else (.12,)):
            w.box((a+b)*BAY/2, z+h, (b-a)*BAY+.12, .22, .13, silver, .08)
    w.box(w.length/2, top-.08, w.length+.24, .34, .2, silver, .08)
    for j in range(12):
        low = level(4) if j in (0, 1, 10, 11) else level(6)
        w.box(j*BAY, low, .13, .24, top-low, silver, .1)
        if m.detail and j < 11:
            for k in (-.31, .31):
                w.panel((j+.5+k)*BAY, level(4) if j in (0, 10) else level(6),
                        .065, top-(level(4) if j in (0, 10) else level(6)), silver, .09)
    if m.detail:
        for x, side in ((CW, -1), (CE, 1)):
            for n in range(4, 11):
                m.box(x+side*.05, (N+FRONT)/2, level(n)+.3, .16, FRONT-N+.1, .13, silver)


def lobby(m):
    """Three glazed levels over the entrance, with the hall wall set behind."""
    mid, wide = (BW+BE)/2, BE-BW
    back = 17.6
    # Interior floors, ceiling and the warm wall of the auditorium.
    m.box(mid, (back+N)/2, -1.4, wide, N-back, 1.5, "a9988a")
    for z, edge in ((5.15, BOX-.2), (10.7, 22.1)):
        m.box(mid, (back+edge)/2, z, wide-.06, edge-back, .5, "ded8c9")
    m.box(mid, (back+BOX)/2-.1, level(6)-.25, wide-.06, BOX-back-.2, .22, "e5dfd0")
    hall = m.wall((BE, back), (BW, back))
    n = 7
    for j in range(n):
        s = (j+.5)*wide/n
        hall.panel(s, 5.7, wide/n-.5, 2.5, copper, .06)
        if j not in (1, 5):
            hall.panel(s, 11.3, wide/n-1.4, 2.0, warm("8d6a50"), .06)
    for x in (-5.2, 4.6):
        m.column(x, 19.9, -.1, .55, level(6), metal("a5abaa"), 12 if m.detail else 6, cap=False)
    # Entrance doors sit back below the red marquee.
    door = m.wall((BE, 20.6), (BW, 20.6))
    door.panel(wide/2, .1, wide, 5.0, glass("4b4d4b"), 0)
    for j in range(9):
        s = (j+.5)*wide/9
        if j not in (2, 6):
            door.panel(s, .2, wide/9-.42, 2.75, warm("8d6748"), .05)
        if m.detail:
            door.box(s-wide/18, .1, .16, .2, 5.0, dark, .06)
            door.panel(s, .2, .07, 2.75, dark, .08)
    if m.detail:
        door.box(wide/2, 3.02, wide, .2, .16, dark, .08)
        for x in (-9.5, -.3, 8.9):
            for y in (21.5, 22.4, 23.3):
                m.box(x, y, 4.0, 7.1, .16, .2, dark)
                for k in range(7):
                    m.box(x+(k-3)*1.05, y+.1, 3.93, .12, .08, .09, lit("ffe6b8"), top=False)
    for x in (-9.5, -.3, 8.9):
        m.light(x, 23, 3.9, 5.5, "ffc78c")
    # Blank red marquee wraps the edge of the first glazed floor.
    m.box(mid, (N+BOX)/2, 4.55, wide+.1, BOX-N+.1, 1.35, red, top="8f8b84")
    # The clear sheet hangs in front, held by slender rods.
    top = level(6)+1.1
    face = m.wall((BE, BOX), (BW, BOX))
    face.panel(wide/2, 5.9, wide, top-5.9, sheet, 0)
    for x, a, b in ((BE, FRONT, BOX), (BW, BOX, FRONT)):
        m.quad((x, a, 5.9), (x, b, 5.9), (x, b, top), (x, a, top), sheet)
    face.box(wide/2, top-.05, wide+.1, .1, .1, silver)
    for j in range(16):
        s = j*wide/15
        if m.detail or j in (0, 15):
            face.box(s, 5.9, .055, .07, top-5.9, silver, -.05)
        if m.detail:
            face.box(s, level(6)+.35, .09, BOX-FRONT, .13, silver, -(BOX-FRONT)/2)
            for z in (8.6, 11.3, 14.2):
                face.box(s, z, .2, .1, .2, dark, .02)


def crown(m):
    """Tilted canopy on fins, with the glass lantern at the northwest corner."""
    x0, x1, y0, y1, z0, z1 = -21.95, 19.2, 19.6, 23.9, 37.85, 38.75
    soffit, upper = "cfc09c", metal("dfe2df")
    t = .24
    m.quad((x0, y0, z0+t), (x1, y0, z0+t), (x1, y1, z1+t), (x0, y1, z1+t), upper)
    m.quad((x0, y1, z1), (x1, y1, z1), (x1, y0, z0), (x0, y0, z0), soffit)
    m.quad((x1, y1, z1), (x0, y1, z1), (x0, y1, z1+t), (x1, y1, z1+t), upper)
    m.quad((x0, y0, z0), (x1, y0, z0), (x1, y0, z0+t), (x0, y0, z0+t), upper)
    m.quad((x1, y0, z0), (x1, y1, z1), (x1, y1, z1+t), (x1, y0, z0+t), upper)
    m.quad((x0, y1, z1), (x0, y0, z0), (x0, y0, z0+t), (x0, y1, z1+t), upper)
    # The canopy turns a short way down the east side.
    m.box(17.0, 18.0, z0, 4.4, 3.2, t, upper)
    for j in range(12):
        if m.detail or j % 3 == 0:
            # A tapered fin, cut to the slope just under the canopy.
            x, a, b, foot = CW+.05+j*BAY, 20.1, 21.95, 36.95
            za, zb = (z0+(z1-z0)*(y-y0)/(y1-y0)-.02 for y in (a, b))
            u, v = x-.1, x+.1
            m.quad((v, a, foot), (v, b, foot), (v, b, zb), (v, a, za), trim)
            m.quad((u, b, foot), (u, a, foot), (u, a, za), (u, b, zb), trim)
            m.quad((v, b, foot), (u, b, foot), (u, b, zb), (v, b, zb), trim)
            m.quad((u, a, foot), (v, a, foot), (v, a, za), (u, a, za), trim)
    m.box(18.2, 17.4, 36.95, .3, .3, .95, trim, top=False)
    # Lantern.
    x, y, w, d, z, h = -19.25, 20.1, 3.7, 3.7, 38.0, 3.55
    ring = rectangle(x, y, w, d)
    m.box(x, y, 36.4, w-.3, d-.3, 1.7, trim, top=False)
    m.sides(ring, z, ring, z+h, sheet)
    m.cap(ring, z+h, sheet)
    for a, b in ring:
        m.box(a, b, z, .16, .16, h, silver)
    for v in ((z+.75, z+h-.08) if m.detail else (z+h-.08,)):
        for wall in m.walls(ring):
            wall.box(wall.length/2, v, wall.length, .13, .13, silver)
    if m.detail:
        for wall in m.walls(ring):
            wall.box(wall.length/2, z, .1, .1, h, silver)
        m.box(x, y, z+h-.04, w, .1, .1, silver)
        m.box(x, y, z+h-.04, .1, d, .1, silver)


def roof(m, plan):
    """Planted beds, terrace and penthouse. Placement judged by eye."""
    for a, b in zip(plan, plan[1:]+plan[:1]):
        w = m.wall(a, b)
        w.box(w.length/2, ROOF, w.length, .38, .55, trim, -.19)
    beds = [(-1.0, 14.2, 28.8, 7.2), (-17.3, 14.2, 2.8, 3.6), (-17.3, -6.8, 2.8, 33.4),
            (15.9, 14.2, 1.7, 4.6), (16.0, .2, 2.2, 16.2),
            (-3.6, -17.4, 9.8, 1.8), (8.4, -17.4, 8.6, 1.8), (1.0, -21.9, 23.0, 2.3)]
    for x, y, w, d in beds:
        m.box(x, y, ROOF, w, d, .22, "a59a88", top=sedum, bottom=False)
    m.quad((13.3, -24.1, ROOF+.05), (25.7, -24.1, ROOF+.05),
           (25.7, -9.3, ROOF+.05), (13.3, -9.3, ROOF+.05), deck)
    # Penthouse, with its recessed cooling equipment on the east side.
    px, py, pw, pd, top = -.5, -3.3, 27, 24.2, 42.1
    m.box(px, py, ROOF, pw, pd, top-ROOF, "c9bfac", top=gravel, bottom=False)
    for w in m.walls(rectangle(px, py, pw, pd)):
        w.box(w.length/2, top, w.length, .3, .3, trim, -.15)
    m.box(-7.6, -9.0, top, 10, 9.6, .16, "8f8a7c", top=sedum, bottom=False)
    m.box(9.6, .7, top, 6.2, 16, .16, "3f484d", bottom=False)
    for y in (-4.9, 2.2):
        m.box(9.9, y+1.8, top+.16, 4.4, 5.9, .5, metal("aab4b8"), bottom=False)
        for k in (0, 3) if m.detail else ():
            m.column(10.3, y+.35+k, top+.66, 1.2, .3, "3a4347", 14, cap="56636a")
            m.column(10.3, y+.35+k, top+.96, .35, .06, "a9b4b8", 8)
    if m.detail:
        m.box(-6.9, 4.3, top, 1.1, 2.0, .55, "e6e4dc")
        for x, y in ((20.2, -14.6), (22.8, -16.2), (21.3, -21.0)):
            cafe(m, x, y, ROOF+.05, umbrella=None)
        for s in range(6):
            m.box(-10+s*4.2, -20.1, ROOF+.05, .5, .5, .6, "6d6a5f", top="54713f")


def build(m):
    plan = [(W, S), (-14.64, S), (-14.64, BACK), (WING, BACK), (WING, STEP),
            (E, STEP), (E, N), (W, N)]
    lower = plan[:-1]+[(BE, N), (BE, 17.6), (BW, 17.6), (BW, N), (W, N)]
    m.prism(lower, BASE, level(6), stone, False)
    m.prism(plan, level(6), ROOF, stone, gravel)
    lobby(m)
    office_glass(m)

    # F Street stone: two full rows above the glass and a column at each end.
    north = m.wall((E, N), (W, N))
    west_end, east_end = E-(-18.3), E-17.4
    for n in range(4, 12):
        for s in (west_end, east_end):
            opening(north, s, n, 1.05, 3)
    for j in range(11):
        opening(north, E-CE+(j+.5)*BAY, 11, 1.95, 1)
        # The tenth floor sits behind the top rail of the projecting glass.
        s = E-CE+(j+.5)*BAY
        north.panel(s, 32.3, 1.95, .95, bright if occupied(j, 10, 1) else pane, .05)
    for x in (-15.7, 14.9):
        north.panel(E-x, .5, 2.0, 8.7, pane, .06)
        if m.detail:
            for z in (3.2, 5.9, 8.0):
                north.box(E-x, z, 2.05, .14, .12, silver, .08)
            north.box(E-x, .5, .1, .14, 8.7, silver, .08)

    # Glass corner tower under the lantern.
    m.box(-20.32, 21.17, 0, 1.96, 1.96, 37.2, blue, top=False)
    corner = rectangle(-20.32, 21.17, 1.96, 1.96)
    for j, w in enumerate(m.walls(corner)):
        if j not in (2, 3):
            continue
        for n in range(1, 12):
            z = level(n) if n > 3 else .3+3.55*(n-1)
            for h in ((.1, .55) if m.detail else (.1,)):
                w.box(w.length/2, z+h, w.length+.1, .18, .12, silver, .06)
            if occupied(j, n, 8):
                w.panel(w.length/2, z+.8, 1.6, 2, bright, .05)

    # West side, blank beside the auditorium and open above it.
    west = m.wall((W, N), (W, S))
    for s in (12.6, 33.4):
        strip(west, s, 2.7, level(6), 35.9, 2)
    for n in range(6, 12):
        opening(west, 3.35, n, 1.05, 4)
        for s in (6.2, 9.4, 16.2, 19.6, 23.0, 26.4, 29.8, 36.9, 40.3, 43.7):
            opening(west, s, n, 1.95, 4)

    # East side above the older corner bank, then the arm on Sixth Street.
    east = m.wall((E, STEP), (E, N))
    strip(east, 23.6, 2.7, 19.2, 35.9, 6)
    strip(east, 1.15, 1.9, 19.2, 35.9, 1)
    for n in range(7, 12):
        opening(east, 29.4, n, 1.05, 7)
        for s in (26.8, 20.1, 16.8, 13.5, 10.2, 6.9, 3.8):
            opening(east, s, n, 1.95, 7)
    side = m.wall((WING, STEP), (E, STEP))
    for n in range(7, 12):
        opening(side, 1.6, n, 1.05, 9)
        opening(side, 4.2, n, 1.95, 9)
    arm = m.wall((WING, BACK), (WING, STEP))
    for n in range(4, 12):
        for j in range(4):
            if n > 5:
                opening(arm, 2.2+j*3.78, n, 1.95, 10)
    # Projecting glass bay above the sidewalk, and the service entrance below.
    y0, y1, out, low, top = -23.6, -11.0, 1.05, 4.7, 17.0
    m.box(WING+out/2, (y0+y1)/2, low, out, y1-y0, top-low, blue, top=silver)
    bay = m.wall((WING+out, y0), (WING+out, y1))
    for k in range(4):
        z = low+k*3.08
        for h in ((.05, .5) if m.detail else (.05,)):
            bay.box(bay.length/2, z+h, bay.length+.1, .18, .13, silver, .06)
        for j in range(4):
            if occupied(j, k, 1):
                bay.panel((j+.5)*bay.length/4, z+.72, 2.1, 2, bright, .05)
    bay.box(bay.length/2, top-.06, bay.length+.14, .24, .18, silver, .06)
    for j in range(5):
        bay.box(j*bay.length/4, low, .12, .2, top-low, silver, .06)
    for j in range(4):
        arm.panel(2.5+j*3.55, .1, 2.7, 3.7, dark if j == 1 else pane, .06)

    # Fine stone courses share the office floor heights.
    if m.detail:
        for n in range(7, 12):
            for w, a, b in ((west, 1.95, west.length), (arm, 0, arm.length)):
                w.box((a+b)/2, level(n)-.03, b-a, .1, .1, trim, .02)
    crown(m)
    roof(m, plan)
