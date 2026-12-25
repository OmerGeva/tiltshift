"""Howard University's Douglass Hall. Brick H plan, limestone portico, slate roofs and a white cupola.

Local +X faces the Yard, -X faces 6th Street NW. Y follows the long block.
"""
from math import pi
from art import brick, ashlar, shingle, glass, warm, metal, rectangle, circle
from details import hip, roundel

PLACE = dict(
    name="Howard University · Douglass Hall",
    at=[-77.020891, 38.923664],
    angle=6.9,
    group="landmark",
    detail=60,
    replace=[[6.7, 0, 8, 8]],
    view=[4, 0, 9, 18.75, 60, -58],
)

RED = brick("9b4b39")
STONE = ashlar("d5cab5")
TRIM = "ded5c3"
JOINT = "b9ae9b"
SLATE = shingle("66696d")
WHITE = "efede4"
COPPER = metal("6f9484")
DARK = glass("3d4b55")
BLIND = glass("687780")
ROOM = warm("6b665a")
DOOR = glass("29343a")

BASE = -3.2
FLOOR = 1.0
FRONT, BACK, END = 16.3, -2.85, 23.9
EAVE, RIDGE, MID = 13.0, 17.6, 6.72
WING, WING_EAVE, WING_RISE = 21.1, 8.9, 3.0


def pane(key):
    """The same occupied rooms at each distance, scattered by bay and floor."""
    t = key*.61803399 % 1
    return ROOM if t < .17 else BLIND if .5 < t < .62 else DARK


def sash(w, s, z, wide, h, key, head=0):
    """Double-hung sash. head: 0 plain, 1 keystone, 2 splayed flat lintel."""
    w.panel(s, z-.1, wide+.3, h+.2, WHITE, .05)
    w.panel(s, z, wide, h, pane(key), .09)
    if not w.model.detail:
        return
    w.panel(s, z+h*.5-.05, wide, .1, WHITE, .125)
    for t in (.25, .75):
        w.panel(s, z+h*t-.025, wide, .05, WHITE, .12)
    for t in (-1/6, 1/6):
        w.panel(s+wide*t, z, .05, h, WHITE, .115)
    w.box(s, z-.26, wide+.5, .3, .17, TRIM, .06)
    if head == 2:
        a, b, top = wide*.5+.17, wide*.5+.42, z+h+.55
        w.model.quad(w.pt(s-a, z+h+.1, .08), w.pt(s+a, z+h+.1, .08),
                     w.pt(s+b, top, .08), w.pt(s-b, top, .08), TRIM)
    if head:
        w.panel(s, z+h+.1, .3, .62, TRIM, .13)


def quoin(w, s, z, top, wide=1.0):
    w.box(s, z, wide, .16, top-z, STONE, .05)
    if w.model.detail:
        for j in range(1, int((top-z)/.66)+1):
            if z+j*.66 < top-.1:
                w.panel(s, z+j*.66, wide, .06, JOINT, .155)


def cornice(w, top, frieze=1.15):
    c = w.length/2
    w.panel(c, top-frieze, w.length, frieze, TRIM, .09)
    w.box(c, top-.34, w.length+.7, .8, .34, TRIM, .04)
    if w.model.detail:
        n = round(w.length/.85)
        for j in range(n):
            w.panel((j+.5)*w.length/n, top-.55, .36, .2, JOINT, .13)


def balustrade(m, a, b, z, h, paint, posts):
    """Rail along one straight run, with taller square posts."""
    w = m.wall(a, b)
    c = w.length/2
    w.box(c, z, w.length, .24, .14, paint)
    w.box(c, z+h-.15, w.length, .28, .15, paint)
    for j in range(posts+1):
        w.box(w.length*j/posts, z, .34, .34, h+.12, paint)
    if m.detail:
        n = max(2, round(w.length/.5))
        for j in range(n):
            m.column(*w.xy((j+.5)*w.length/n), z+.14, .085, h-.29, paint, 4, cap=False)
    else:
        w.box(c, z+h*.38, w.length, .1, h*.22, paint)


def urn(m, x, y, z, s=1):
    if m.detail:
        m.lathe(x, y, [(.2*s, z), (.12*s, z+.2*s), (.31*s, z+.55*s),
                       (.2*s, z+.72*s), (0, z+.98*s)], TRIM, 7)


def door(w, s, z, wide, h, trim=.38):
    w.box(s, z, wide+trim*2, .34, h+trim, STONE, .08)
    w.panel(s, z, wide, h, DOOR, .27)
    w.panel(s, z+h*.79, wide, h*.17, ROOM, .285)
    if w.model.detail:
        w.panel(s, z, .09, h, TRIM, .3)
        w.panel(s, z+h*.76, wide, .08, TRIM, .3)
        w.box(s, z+h+trim, wide+trim*2+.3, .6, .18, TRIM, .12)


def small_pediment(w, s, z, wide, rise, out):
    m = w.model
    a, b, c = w.pt(s-wide/2, z, out), w.pt(s+wide/2, z, out), w.pt(s, z+rise, out)
    m.tri(a, b, c, TRIM)
    m.beam(a, c, .1, TRIM, 4)
    m.beam(b, c, .1, TRIM, 4)


def main_block(m):
    m.prism([(BACK, -END), (FRONT, -END), (FRONT, END), (BACK, END)],
            BASE, EAVE-.05, RED, cap=False)
    east = m.wall((FRONT, -END), (FRONT, END))
    west = m.wall((BACK, END), (BACK, -END))
    for w in (east, west):
        c = w.length/2
        w.panel(c, BASE, w.length, FLOOR-BASE-.1, STONE, .07)
        w.panel(c, 8.72, w.length, .32, TRIM, .08)
        cornice(w, EAVE)

    # Thirteen front bays, with the centre three behind the portico.
    for j in range(-6, 7):
        s = END+3.47*j
        slim = abs(j) < 2
        key = 41+j
        if j:
            sash(east, s, 1.75, 1.15 if slim else 1.85, 2.65, key, 2)
            sash(east, s, 5.75, 1.15 if slim else 1.5, 2.2, key+31, 1)
        sash(east, s, 9.14, 1.15 if slim else 1.5, 2.05, key+67)
    for s in (.62, east.length-.62):
        quoin(east, s, FLOOR-.1, EAVE-1.15)

    # Rear bays read 1-4-3-4-1 between limestone piers.
    bays = [0, 3.8, -3.8] + [sign*(8.45+3.38*k) for sign in (1, -1) for k in range(4)]
    for i, y in enumerate(bays):
        s = END-y
        slim = i < 3
        if i:
            sash(west, s, 1.75, 1.2 if slim else 1.85, 2.65, i+113, 2)
            sash(west, s, 5.75, 1.25 if slim else 1.5, 2.2, i+139, 1)
        sash(west, s, 9.14, 1.45, 2.05, i+171)
    for sign in (-1, 1):
        for y in (6.25, 20.45):
            quoin(west, END-sign*y, FLOOR-.1, EAVE-1.15, 1.12)
        s = END-sign*22.2
        door(west, s, .35, 1.35, 2.8, .32)
        sash(west, s, 5.1, 1.0, 1.85, 201+sign, 1)
        sash(west, s, 9.14, 1.05, 2.05, 211+sign)

    # 6th Street entrance, its pedimented window and the parapet above.
    s = END
    west.box(s, BASE, 4.5, 1.7, 3.55, STONE, .85)
    door(west, s, .35, 1.75, 3.0, .85)
    west.box(s, 4.35, 4.3, 1.35, .38, TRIM, .55)
    west.box(s, 4.73, 2.25, .3, 2.65, STONE, .1)
    west.panel(s, 4.95, 1.2, 2.15, DARK, .28)
    small_pediment(west, s, 7.38, 2.75, .82, .34)
    if m.detail:
        west.panel(s, 6.0, 1.2, .09, WHITE, .31)
        west.panel(s, 4.95, .06, 2.15, WHITE, .305)
        for q in (-1.5, 1.5):
            west.box(s+q, FLOOR, .42, .2, 3.05, TRIM, .33)
    x = BACK-.05
    balustrade(m, (x, 5.75), (x, -5.75), EAVE, 1.05, TRIM, 3)
    for y in (-5.75, -1.92, 1.92, 5.75):
        urn(m, x, y, EAVE+1.17, .8)


def main_roof(m):
    a, b = BACK-.42, FRONT+.42
    y = END-.35
    m.quad((b, -y, EAVE), (b, y, EAVE), (MID, y, RIDGE), (MID, -y, RIDGE), SLATE)
    m.quad((a, y, EAVE), (a, -y, EAVE), (MID, -y, RIDGE), (MID, y, RIDGE), SLATE)
    if m.detail:
        for x in (a, b):
            m.box(x, 0, EAVE-.09, .16, 2*y, .14, COPPER)
    # Raised brick gables carry stone copings and open-arched chimney walls.
    for sign in (-1, 1):
        lo, hi = sorted((sign*(END-.55), sign*(END+.06)))
        ring = [(a+.1, EAVE-.8), (b-.1, EAVE-.8), (b-.1, EAVE+.5), (MID, RIDGE+.45), (a+.1, EAVE+.5)]
        for v, flip in ((lo, False), (hi, True)):
            p = [(x, v, z) for x, z in ring]
            if flip:
                p.reverse()
            for i in range(1, 4):
                m.tri(p[0], p[i], p[i+1], RED)
        for (x1, z1), (x2, z2) in ((ring[2], ring[3]), (ring[3], ring[4])):
            v1, v2 = lo-.08, hi+.08
            m.quad((x1, v1, z1+.2), (x1, v2, z1+.2), (x2, v2, z2+.2), (x2, v1, z2+.2), TRIM)
            for v, flip in ((v1, False), (v2, True)):
                q = [(x2, v, z2-.02), (x1, v, z1-.02), (x1, v, z1+.2), (x2, v, z2+.2)]
                m.quad(*(q[::-1] if flip else q), TRIM)
        mid = (lo+hi)/2
        for x in (a+.35, b-.35):
            m.box(x, mid, EAVE-1.15, 1.0, .9, 1.9, STONE, bottom=False)
        m.box(MID, mid, RIDGE-1.7, 6.0, .95, 2.35, RED, bottom=False)
        for j in range(4):
            m.box(MID+(j-1.5)*1.68, mid, RIDGE+.65, .96, .95, 1.55, RED, top=False, bottom=False)
        m.box(MID, mid, RIDGE+2.2, 6.0, .95, .62, RED)
        if m.detail:
            m.box(MID, mid, RIDGE+2.82, 6.16, 1.1, .16, TRIM)

    # Two railed roof wells sit astride the ridge. Only the northern one has plant.
    for y in (-9.55, 9.55):
        c = [(MID-2.95, y-4.65), (MID+2.95, y-4.65), (MID+2.95, y+4.65), (MID-2.95, y+4.65)]
        for i, (p, q) in enumerate(zip(c, c[1:]+c[:1])):
            if i % 2:
                balustrade(m, p, q, RIDGE-.85, 1.2, WHITE, 3)
            elif y > 0:
                balustrade(m, p, q, RIDGE-.85, 1.2, WHITE, 2)
            else:
                # The southern rail leaves a gap at the ridge.
                balustrade(m, p, (p[0]+(q[0]-p[0])*.36, p[1]), RIDGE-.85, 1.2, WHITE, 1)
                balustrade(m, (p[0]+(q[0]-p[0])*.64, p[1]), q, RIDGE-.85, 1.2, WHITE, 1)
        for x, v in c:
            m.box(x, v, RIDGE-1.75, .3, .3, .95, WHITE, top=False, bottom=False)
    m.box(MID-.35, 9.7, RIDGE-1, 2.3, 6.0, 1.4, metal("a3aaa6"), bottom=False)
    if m.detail:
        for x in (-.9, .15):
            for y in (7.6, 8.7, 10.1, 11.2):
                m.column(MID+x, y, RIDGE+.4, .4, .1, "4a5355", 8)
        m.box(BACK+1.3, 4.6, EAVE+.5, .95, .95, .5, "5a6462", bottom=False)


def portico(m):
    w = m.wall((FRONT, -6.05), (FRONT, 6.05))
    c = w.length/2
    w.box(c, BASE, 12.7, 3.8, FLOOR-BASE, STONE, 1.9)
    n = 7 if m.detail else 3
    for j in range(n):
        top = FLOOR-(j+1)*FLOOR/(n+.25)
        w.box(c, BASE, 11.1, 2.6/n, top-BASE, TRIM, 3.8+2.6*(j+.5)/n)
    for y in (-1, 1):
        w.box(c+y*5.95, BASE, .8, 2.7, FLOOR-BASE, STONE, 5.1)
    foot, neck, head = FLOOR, 10.35, 11.55
    for y in (-5.2, -1.95, 1.95, 5.2):
        x = 19.05
        k = 14 if m.detail else 7
        m.column(x, y, foot+.3, .59, neck-foot-.3, TRIM, k, .5, cap=False)
        m.column(x, y, neck, .5, head-neck-.18, TRIM, k, .8, cap=False)
        m.box(x, y, head-.18, 1.55, 1.55, .18, TRIM)
        w.box(y+c, foot, 1.0, .28, head-foot, TRIM, .1)
        if m.detail:
            m.box(x, y, foot, 1.5, 1.5, .16, TRIM)
            m.column(x, y, foot+.16, .72, .2, TRIM, k)
            # Two plain leaf tiers suggest the Corinthian capital.
            for z, r in ((neck+.02, .57), (neck+.42, .66)):
                m.column(x, y, z, r-.05, .3, JOINT, 8, r+.09)
    # Blank frieze. The building's inscription and seal are deliberately absent.
    w.box(c, head, 12.1, 3.3, EAVE-head, STONE, 1.65)
    w.box(c, EAVE-.32, 12.9, 3.75, .34, TRIM, 1.85)
    if m.detail:
        w.panel(c, head+.42, 12.1, .08, JOINT, 3.33)
        for j in range(15):
            w.panel(c+(j-7)*.82, EAVE-.52, .36, .2, JOINT, 3.37)
    peak, out = EAVE+2.85, FRONT+3.72
    # Ridge meets the main slate slope behind the cornice.
    meet = MID+(FRONT+.42-MID)*(RIDGE-peak)/(RIDGE-EAVE)
    y = 6.45
    m.quad((out, 0, peak+.15), (out, y, EAVE), (FRONT+.42, y, EAVE), (meet, 0, peak+.15), SLATE)
    m.quad((out, -y, EAVE), (out, 0, peak+.15), (meet, 0, peak+.15), (FRONT+.42, -y, EAVE), SLATE)
    f = m.wall((out-.38, -y), (out-.38, y))
    m.tri(f.pt(0, EAVE), f.pt(2*y, EAVE), f.pt(y, peak), STONE)
    for e in (0, 2*y):
        m.beam(f.pt(e, EAVE+.03, .22), f.pt(y, peak+.02, .22), .24, TRIM, 4)
    roundel(f, y, EAVE+1.3, .62, STONE, TRIM, .05, .15, 14 if m.detail else 8)

    wall = m.wall((FRONT, -2), (FRONT, 2))
    wall.box(2, FLOOR, 3.15, .4, 4.1, STONE, .1)
    wall.panel(2, FLOOR, 1.75, 3.3, DOOR, .32)
    wall.panel(2, FLOOR+2.55, 1.75, .7, ROOM, .335)
    wall.box(2, 5.6, 2.3, .3, 2.75, STONE, .08)
    wall.panel(2, 5.85, 1.35, 2.2, DARK, .25)
    if m.detail:
        wall.panel(2, FLOOR, .1, 3.3, TRIM, .35)
        wall.panel(2, 6.9, 1.35, .09, WHITE, .27)
        wall.panel(2, 5.85, .06, 2.2, WHITE, .27)
        for sign in (-1, 1):
            m.beam(wall.pt(2+sign*1.7, 5.05, .36), wall.pt(2+sign*.5, 5.68, .36), .13, TRIM, 4)
    m.light(FRONT+1.7, 0, 5.2, 7, "ffc889")


def wing(m, sign):
    lo, hi = sorted((sign*(END-.1), sign*34.3))
    y, d = (lo+hi)/2, hi-lo
    plan = rectangle(0, y, 2*WING, d)
    m.prism(plan, BASE, WING_EAVE-.05, RED, cap=False)
    walls = m.walls(plan)
    outer = 0 if sign < 0 else 2
    for i, w in enumerate(walls):
        c = w.length/2
        w.panel(c, BASE, w.length, FLOOR-BASE-.1, STONE, .07)
        cornice(w, WING_EAVE, .72)
        for s in (.5, w.length-.5):
            quoin(w, s, FLOOR-.1, WING_EAVE-.72, .9)
        if i % 2:
            for k in range(2):
                s = c+(k-.5)*4.6
                sash(w, s, 1.75, 1.75, 2.6, 223+i*7+k+sign*3, 2)
                sash(w, s, 5.6, 1.45, 2.1, 241+i*7+k+sign*3, 1)
            continue
        for k in range(-6, 4):
            x = 6.65+k*4.2
            if i != outer and BACK-1 < x < FRONT+1:
                continue   # Enclosed by the central block.
            s = x+WING if i == 0 else WING-x
            entry = i == outer and k == 0
            court = i != outer and sign > 0 and k == -6
            if court:
                door(w, s, .35, 1.4, 2.9)
                small_pediment(w, s, 3.8, 2.6, .75, .4)
            elif not entry:
                sash(w, s, 1.75, 1.75, 2.6, 263+k*5+i+sign*17, 2)
            sash(w, s, 5.6, 1.45, 2.1, 307+k*3+i+sign*19, 1)
    # Projecting brick side entrance with a balustraded flat roof.
    w = walls[outer]
    s = 6.65+WING if outer == 0 else WING-6.65
    w.box(s, BASE, 4.0, 1.05, 4.55-BASE, RED, .52, top=TRIM)
    w.box(s, 4.35, 4.25, 1.2, .24, TRIM, .58)
    e = m.wall(w.xy(s-2, 1.05), w.xy(s+2, 1.05))
    door(e, 2, .35, 1.75, 2.85)
    balustrade(m, w.xy(s-1.95, .95), w.xy(s+1.95, .95), 4.59, .75, TRIM, 2)
    m.light(*w.xy(s, 2), 3.2, 3.2, "ffc27d")
    hip(m, 0, y, WING_EAVE, 2*WING+.8, d+.75, WING_RISE, SLATE, ridge=2*WING-10.8)
    if m.detail:
        for u, v, ww, dd in ((0, y-d/2-.38, 2*WING+.8, .14), (0, y+d/2+.38, 2*WING+.8, .14),
                             (-WING-.4, y, .14, d+.7), (WING+.4, y, .14, d+.7)):
            m.box(u, v, WING_EAVE-.08, ww, dd, .13, COPPER)
        if sign < 0:
            for x in (7.6, 9.2):
                m.column(x, y+1.4, WING_EAVE+1.8, .3, 1.15, WHITE, 8, .38)


def cupola(m):
    base = 20.75
    plan = rectangle(MID, 0, 4.1, 4.1)
    m.prism(plan, RIDGE-1.3, base, STONE, TRIM)
    m.box(MID, 0, base-.38, 4.6, 4.6, .38, TRIM)
    for w in m.walls(plan):
        roundel(w, 2.05, RIDGE+1.35, .62, DARK, TRIM, .06, .16, 14 if m.detail else 8)
        if m.detail:
            for s in (.32, 3.78):
                for j in range(4):
                    w.panel(s, RIDGE-.05+j*.68, .64, .56, TRIM, .06)
            w.panel(2.05, RIDGE+.8, .07, 1.1, WHITE, .09)
            w.panel(2.05, RIDGE+1.31, 1.1, .07, WHITE, .09)
    ring = rectangle(MID, 0, 3.9, 3.9)
    for a, b in zip(ring, ring[1:]+ring[:1]):
        balustrade(m, a, b, base, .8, TRIM, 1)
        urn(m, *a, base+.92, .85)
    r = 1.62
    drum = circle(MID, 0, r, 8, pi/8)
    m.prism(drum, base, 24.15, WHITE, cap=False)
    for i, w in enumerate(m.walls(drum)):
        # Four tall arched lights alternate with narrow blind faces.
        if i % 2:
            w.arch(w.length/2, base+.95, .86, 2.15, warm("74756b"), .05, 8 if m.detail else 4)
            if m.detail:
                w.panel(w.length/2, base+.95, .06, 2.1, WHITE, .08)
                for z in (1.4, 1.95, 2.5):
                    w.panel(w.length/2, base+z, .84, .05, WHITE, .08)
        elif m.detail:
            w.panel(w.length/2, base+.95, .62, 2.1, "d9d8cf", .04)
    m.column(MID, 0, 24.15, r*1.08, .17, WHITE, 8, r*1.2, phase=pi/8)
    m.column(MID, 0, 24.32, r*1.2, .16, WHITE, 8, phase=pi/8)
    profile = [(1.58, 24.48), (1.32, 24.75), (1.2, 25.25), (1.06, 25.75), (.72, 26.17), (.24, 26.42)]
    m.lathe(MID, 0, profile if m.detail else profile[::2]+[profile[-1]], WHITE, 16 if m.detail else 8)
    m.lathe(MID, 0, [(.24, 26.42), (.13, 26.66), (.23, 26.86), (.05, 27.1), (.025, 28.3)], WHITE, 6)


def build(m):
    main_block(m)
    main_roof(m)
    portico(m)
    for sign in (-1, 1):
        wing(m, sign)
    cupola(m)
