"""Canadian Broadcasting Centre, 250 Front Street West, Toronto.

A white structural grid with red mullions, cut by skewed black glass studios,
a mirrored drum on Front Street and a red studio above an atrium. Front Street
is on the negative Y side and John Street on the negative X side.
"""
from math import atan2, cos, hypot, sin, tau

from art import circle, curved_glass, glass, lit, metal, warm

BAY = 9.15                       # column spacing in the city's massing record
W, S = 55.4, 60.1                # half extents of the white frame
BASE, TIER, CORNICE = 8.8, 9.5, 48.0
DECK, STRIP, BLACK, RED, DRUM = 47.3, 51.5, 61.5, 69.1, 52.6

OUTLINE = [(-55.5, 60.2), (-55.4, -16.8), (-57.5, -16.8), (-57.5, -53.3), (-55.3, -53.3),
           (-55.3, -60), (-38.3, -60.1), (-37.7, -63.1), (-23.6, -60.1), (28.1, -60.1),
           (33.2, -62.5), (38.4, -62.8), (45.1, -60.2), (55.5, -60.2), (55.5, 6.6),
           (57.2, 6.6), (55.4, 41.8), (55.3, 60), (42.5, 60), (41.9, 63), (18.9, 60.1),
           (-27.4, 60.1), (-45.1, 61.7), (-45.1, 60.2)]

PLACE = dict(name="Canadian Broadcasting Centre", at=[-79.38812825, 43.64482349],
             angle=16.5, group="attraction", view=[2, -8, 26, 17.35, 57, -52], detail=62,
             replace=[OUTLINE],
             lot=dict(ground=[-59.6, -65, 58.4, 64], surface="plaza"))

FRAME = "e3dfd5"
JOINT = "bdb9ae"
SCARLET = "c94a40"
STUDIO = "c5202b"
GREEN = "57a63d"
GRAVEL = "a69c8d"
PALE = "b7ad9e"
PANE = glass("2b323a")
VOID = glass("20272e")
BLACK_GLASS = glass("1c242d")
TEAL = glass("33505a")
LAMP = warm("3a3c3e")
MULLION = "3e4247"
SEAM = "48545f"
STEEL = metal("a7acb0")
RIBBED = metal("c3c4c0")
RIB = "9fa19e"
DISH = "ecebe6"

TOWER = (36.5, -48.7, 14.3)
STUDIOS = ([(-37.7, -63.1), (2.2, -54.6), (-4.6, -22.7), (-44.5, -31.3)],
           [(6, 58.4), (10.4, 23.7), (46.3, 28.3), (41.9, 63)])


def occupied(face, bay, tier, pane):
    return (face * 13 + bay * 7 + tier * 11 + pane * 5 + bay * tier * 3) % 17 < 4


def grid(m, w, face, spans, tiers=range(4), columns=(), beams=()):
    """White frame, recessed dark panes and the red cross inside each bay."""
    for s in columns:
        w.box(s, 0, 1.25, 1.15, CORNICE, FRAME, -.575)
    for a, b in beams:
        for k in range(5):
            h = 1.9 if k == 4 else 1.4
            w.box((a+b)/2, BASE-.7+k*TIER, b-a, 1.0, h, FRAME, -.56)
    for i, (a, b) in enumerate(spans):
        mid, width = (a+b)/2, b-a-1.25
        half = width < 5
        for k in tiers:
            z = BASE+.7+k*TIER
            rise = TIER-1.4
            w.panel(mid, z+rise/2-.31, width, .62, SCARLET, -.42)
            if not half:
                w.panel(mid, z, .78, rise, SCARLET, -.4)
            n = 1 if half else 2
            room = width/n-(0 if half else .39)
            for p in range(n):
                s = mid if half else mid+(p-.5)*(room+.78)
                for q in range(2):
                    foot = z+q*(rise/2+.31)
                    tall = rise/2-.31
                    if occupied(face, i, k, 2*q+p):
                        w.panel(s, foot, room, tall, LAMP, -.7)
                    if m.detail:
                        for t in ((0,) if half else (-room/6, room/6)):
                            w.panel(s+t, foot, .11, tall, MULLION, -.6)
                        w.panel(s, foot+tall*.68, room, .11, MULLION, -.58)


def mesh(m, w, z, top, across, up, out=.05, far=3, tint=SEAM):
    """Thin metal joints on a large sheet of dark glass."""
    n, r = max(1, round(w.length/across)), max(1, round((top-z)/up))
    step = 1 if m.detail else far
    t = .13 if m.detail else .24
    for i in range(step, n, step):
        w.panel(w.length*i/n, z, t, top-z, tint, out)
    for j in range(step, r, step):
        w.panel(w.length/2, z+(top-z)*j/r, w.length, t, tint, out+.015)


def facades(m):
    # The dark core sits behind the frame and opens up at each deep notch.
    x, y = W-.85, S-.85
    core = [(-x, -y), (-38.3, -y), (-36.5, -54), (-BAY, -54), (-BAY, -y), (27.9, -y), (27.9, -54),
            (45.4, -54), (45.4, -y), (x, -y), (x, -36.6), (50.4, -30.7), (x, -27.2), (x, y),
            (41.6, y), (40, 56), (8.6, 56), (8.6, 54), (.4, 54), (.4, y), (-x, y)]
    m.prism(core, BASE, DECK, PANE, cap=GRAVEL, bottom=True)

    south = m.wall((-W, -S), (W, -S))
    c = [W+BAY*i for i in range(-6, 7)]
    c[0], c[-1] = .63, 2*W-.63
    grid(m, south, 0, [(c[0], c[1]), (c[1], 17.6), *zip(c[5:9], c[6:10]), (c[11], c[12])],
         columns=[c[0], c[1], c[4], c[5], c[6], c[7], c[8], c[9], c[11], c[12]],
         beams=[(0, 17.4), (32.4, 83.2), (100.6, 2*W)])

    # Simcoe Park side: a deep opening, then a slanted sheet of teal glass.
    east = m.wall((W, -S), (W, S))
    e = [.63, 9.7, 18.9, 23.5, 33.1, 37.2, 46.4, 55.4, 64.6, 73.8, 82.9, 92.1, 101.2, 110.3, 2*S-.63]
    grid(m, east, 1, [(e[0], e[1]), (e[1], e[2]), (e[2], e[3]), (e[4], e[5]), (e[5], e[6]),
                      (e[6], e[7]), (e[7], e[8]), (e[12], e[13]), (e[13], e[14])],
         columns=[*e[:9], *e[12:]], beams=[(1.2, 66.7), (101.2, 2*S-1.2)])
    grid(m, east, 2, list(zip(e[8:12], e[9:13])), tiers=[3])
    for s in e[9:12]:
        east.box(s, BASE+3*TIER, 1.25, 1.15, CORNICE-BASE-3*TIER, FRAME, -.575)
        east.box(s, 0, 1.25, 1.15, BASE, FRAME, -.575)
    for z, h in ((BASE-.7, 1.4), (BASE-.7+3*TIER, 1.4), (BASE-.7+4*TIER, 1.9)):
        east.box(83.95, z, 34.5, 1, h, FRAME, -.56)
    slope = [(W-.5, 6.6), (57.2, 6.6), (55.45, 41.8), (W-.5, 41.8)]
    m.prism(slope, BASE+.7, BASE-.7+3*TIER, TEAL, bottom=True)
    mesh(m, m.wall(slope[1], slope[2]), BASE+.7, BASE-.7+3*TIER, 2.3, 2.35, tint="5d7a82")

    north = m.wall((W, S), (-W, S))
    grid(m, north, 3, [(c[0], 12.9), *zip(c[6:9], c[7:10]), (c[11], c[12])],
         columns=[c[0], 12.9, c[5], c[6], c[7], c[8], c[9], c[11], c[12]],
         beams=[(0, 13.2), (46.2, 2*W)])
    slant = [(-27.4, S-.2), (-27.4, S+.02), (-45.1, 61.7), (-45.1, S-.2)]
    m.prism(slant, BASE-.75, CORNICE-2, BLACK_GLASS, bottom=True)
    mesh(m, m.wall(slant[1], slant[2]), BASE-.75, CORNICE-2, 2.3, 2.35)

    west = m.wall((-W, S), (-W, -S))
    v = [.63, 9.7, 18.9, 28, 37.2, 55.6, 64.7, 76.8, 113.4, 2*S-.63]
    grid(m, west, 4, [*zip(v[:4], v[1:5]), (v[5], v[6]), (v[6], v[7]), (v[8], v[9])],
         columns=v, beams=[(1.2, 40.2), (55, 77.4), (112.8, 2*S-1.2)])
    sheet = [(-W+.5, -16.8), (-57.5, -16.8), (-57.5, -53.3), (-W+.5, -53.3)]
    m.prism(sheet, BASE-3.2, CORNICE+.9, BLACK_GLASS, bottom=True)
    mesh(m, m.wall(sheet[1], sheet[2]), BASE-3.2, CORNICE+.9, 2.3, 2.35)
    # Blank metal shaft beside the John Street entrance.
    m.box(-54.9, 12.5, 0, 6.2, 14.6, 55.4, RIBBED, top=PALE, bottom=False)
    if m.detail:
        shaft = m.wall((-58, 19.8), (-58, 5.2))
        for i in range(1, 5):
            shaft.panel(14.6*i/5, 0, .09, 55.4, RIB, .02)
        for j in range(1, 12):
            shaft.panel(7.3, 4.6*j, 14.6, .07, RIB, .03)


def street(m):
    """Deep colonnade with a glazed, partly lit ground floor."""
    ring = [(-54.2, -55.4), (50.2, -55.4), (50.2, 57), (-54.2, 57)]
    m.prism(ring, 0, BASE, VOID, cap=False)
    for j, w in enumerate(m.walls(ring)):
        n = round(w.length/BAY)
        for i in range(n):
            s = w.length*(i+.5)/n
            if (i*5+j*3) % 7 < 2 and (j < 2 or i % 2):
                w.panel(s, .5, 5.4, 3.7, LAMP, .06)
            if m.detail:
                w.panel(s-w.length/n/2, 0, .7, BASE, JOINT, .08)
                w.panel(s, 4.5, w.length/n, .3, MULLION, .1)
    # Red canopies mark the three street entrances. Signs stay blank.
    m.box(-3, -60.6, 5, 9, 5.4, .75, SCARLET)
    m.box(55, -31.8, 5, 5.4, 9.5, .75, SCARLET)
    m.box(-56.5, 0, 5, 4.4, 9.5, .75, SCARLET)
    m.box(24, -63.2, 0, 3, .6, 13.5, "3f67a0")
    for x, tint in ((47, "c8403b"), (50, "e9e4dc"), (53, "3a568b")):
        if m.detail:
            m.column(x, -63.3, 0, .11, 12, STEEL, 6, .06)
            m.quad((x+.1, -63.3, 9.6), (x+2.5, -63.3, 9.3), (x+2.5, -63.3, 10.9), (x+.1, -63.3, 11.4), tint)
            m.quad((x+.1, -63.29, 11.4), (x+2.5, -63.29, 10.9), (x+2.5, -63.29, 9.3), (x+.1, -63.29, 9.6), tint)
        else:
            m.wire((x, -63.3, 0), (x, -63.3, 12), .1, STEEL)
    for x, y in ((-3, -60.5), (36, -61), (50, -57.8), (53, -31.8), (-57, 0)):
        m.light(x, y, 4.4, 8, "ffc98d")


def drum(m):
    x, y, r = TOWER
    n = 36 if m.detail else 24
    m.column(x, y, 0, 10.4, BASE, VOID, 18, cap=False)
    ring = circle(x, y, r, n)
    m.prism(ring, BASE, DRUM, curved_glass("6f8ca6"), cap=False, bottom=True)
    inner = circle(x, y, r-.5, n)
    for (a, b), (c, d) in zip(zip(ring, ring[1:]+ring[:1]), zip(inner, inner[1:]+inner[:1])):
        m.quad((*a, DRUM), (*b, DRUM), (*d, DRUM), (*c, DRUM), STEEL)
        m.quad((*d, DRUM-1), (*c, DRUM-1), (*c, DRUM), (*d, DRUM), PALE)
    m.cap(inner, DRUM-1, GRAVEL)
    m.column(x, y, BASE-.05, r+.12, .5, STEEL, n, cap=False)
    m.column(30.4, -58.3, 0, 1.15, BASE, STEEL, 14 if m.detail else 8, cap=False)
    if m.detail:
        for j in range(1, 18):
            z = BASE+(DRUM-BASE)*j/18
            m.column(x, y, z, r+.04, .11, SEAM, n, cap=False)
        for i in range(n):
            a = tau*i/n
            p, q = (x+(r+.05)*cos(a), y+(r+.05)*sin(a)), (-.06*sin(a), .06*cos(a))
            m.quad((p[0]-q[0], p[1]-q[1], BASE), (p[0]+q[0], p[1]+q[1], BASE),
                   (p[0]+q[0], p[1]+q[1], DRUM), (p[0]-q[0], p[1]-q[1], DRUM), SEAM)


def dish(m, x, y, z, r, turn, lift=.62):
    """Shallow satellite bowl on a short mast. Turn points along its axis."""
    n = 12 if m.detail else 7
    ax = (cos(turn)*cos(lift), sin(turn)*cos(lift), sin(lift))
    u = (-sin(turn), cos(turn), 0)
    v = (-cos(turn)*sin(lift), -sin(turn)*sin(lift), cos(lift))
    hub = (x, y, z+r*.95)
    rim = [tuple(hub[k]+ax[k]*r*.36+r*(cos(tau*i/n)*u[k]+sin(tau*i/n)*v[k]) for k in range(3))
           for i in range(n)]
    for a, b in zip(rim, rim[1:]+rim[:1]):
        m.tri(hub, a, b, DISH)
        m.tri(hub, b, a, "c9c9c5")
    m.column(x, y, z, .28 if r > 2 else .2, r*.95, STEEL, 5, cap=False)
    if m.detail:
        tip = tuple(hub[k]+ax[k]*r*.95 for k in range(3))
        for i in (0, 4, 8):
            m.wire(rim[i], tip, .06, STEEL)


def roof(m):
    # Ribbed plant level along John and Wellington streets.
    x, y = W-1.2, S-1.2
    band = [(-x, -y), (-39.2, -y), (-44.4, -35), (-48.2, -35), (-48.2, 50), (7, 50), (6, 58.2), (6, y), (-x, y)]
    m.prism(band, DECK, STRIP, RIBBED, cap=GRAVEL)
    if m.detail:
        for i in (0, 7, 8):
            w = m.wall(band[i], band[(i+1) % 9])
            n = round(w.length/1.5)
            w.row(n, CORNICE, STRIP-CORNICE, .16, RIB, out=.04)
    m.box(-42.5, -5.5, DECK, 11, 26, 7.2, RIBBED, top=GRAVEL, bottom=False)
    m.box(-50, 11.5, STRIP, 8, 8, 5.6, RIBBED, top=PALE, bottom=False)
    m.box(-21, -20.5, DECK, 30, 8.5, 5.2, RIBBED, top=GRAVEL, bottom=False)

    for k, ring in enumerate(STUDIOS):
        m.prism(ring, 0, BLACK, BLACK_GLASS, cap=PALE)
        for w in m.walls(ring):
            mesh(m, w, 0, BLACK, 2.7, 2.9, far=4)
            w.box(w.length/2, BLACK, w.length, .45, .35, STEEL, -.25)
            # A few studio offices, kept clear of the blank upper walls.
            for i in range(2, 13):
                if (i*7+k*3) % 11 < 2:
                    w.panel(w.length*i/15, 2.9*(4+i*5 % 12)+.2, 2.2, 2.4, LAMP, .035)

    # The central studio is the high point. Its emblem is left out.
    m.box(-19.9, 5.5, DECK, 34.2, 44.3, RED-DECK, STUDIO, top=False, bottom=False)
    m.box(-19.9, 5.5, RED-.35, 33.4, 43.5, .1, PALE, bottom=False)
    for w in m.walls([(-37, -16.6), (-2.8, -16.6), (-2.8, 27.6), (-37, 27.6)]):
        w.box(w.length/2, RED-.45, w.length, .45, .45, STUDIO, -.24)
        if m.detail:
            w.row(round(w.length/2.9), DECK+5.3, RED-DECK-5.9, .1, "a81923", out=.03)
    if m.detail:
        m.box(-19.9, 5.5, RED-.24, .35, 43, .08, DISH, bottom=False)
        m.box(-19.9, 5.5, RED-.24, 33, .35, .08, DISH, bottom=False)

    # Atrium skylight in three glazed strips set against the building's grid.
    m.box(18.2, -.3, DECK, 35, 32.4, 1.2, FRAME, bottom=False)
    strips = ([(1.8, 11.8), (34.6, -7.2), (34.6, 15), (1.8, 15)],
              [(1.8, -1.8), (25.7, -15.6), (34.6, -15.6), (34.6, -9), (1.8, 10)],
              [(1.8, -15.6), (22.6, -15.6), (1.8, -3.6)])
    for ring in strips:
        cx, cy = (sum(p[k] for p in ring)/len(ring) for k in (0, 1))
        top = [(cx+(a-cx)*.8, cy+(b-cy)*.8) for a, b in ring]
        m.prism(ring, DECK+1.2, DECK+3, glass("8b9a9c"), roof=top)
        pairs = list(zip(top, top[1:]+top[:1]))
        for a, b in pairs:
            m.beam((*a, DECK+3.03), (*b, DECK+3.03), .16, FRAME, 3)
        if m.detail:
            # Bars run along each strip, 30 degrees off the main grid.
            for d in range(-40, 41, 2):
                for ux, uy in ((.866, -.5), (.5, .866)):
                    nx, ny = -uy, ux
                    hits = []
                    for (ax, ay), (bx, by) in pairs:
                        p, q = (ax-cx)*nx+(ay-cy)*ny-d, (bx-cx)*nx+(by-cy)*ny-d
                        if p*q < 0:
                            t = p/(p-q)
                            hits.append((ax+(bx-ax)*t, ay+(by-ay)*t))
                    if len(hits) == 2:
                        (ax, ay), (bx, by) = sorted(hits)
                        if hypot(bx-ax, by-ay) < .5:
                            continue
                        a = atan2(by-ay, bx-ax)
                        ox, oy = -.06*sin(a), .06*cos(a)
                        z = DECK+3.06
                        m.quad((ax-ox, ay-oy, z), (bx-ox, by-oy, z), (bx+ox, by+oy, z), (ax+ox, ay+oy, z), FRAME)
    m.box(4.2, 5, DECK, 8.8, 7.6, 11.6, GREEN, -.52, top=GREEN, bottom=False)
    m.box(4.2, 5, DECK+11.6, 8, 6.8, .05, PALE, -.52, bottom=False)

    m.box(23.5, -21.6, DECK, 10, 6.5, 4, RIBBED, top=PALE, bottom=False)
    m.box(23.5, 20.4, DECK, 9.6, 5.4, 4, RIBBED, top=PALE, bottom=False)
    # Cooling towers and long louvred plant units.
    for px in (11.2, 17, 30.4, 36.2):
        m.box(px, -31, DECK+.9, 5, 6.6, 4.4, metal("858d92"), top="6e757a")
        m.column(px, -31, DECK+5.3, 1.9, .5, STEEL, 12 if m.detail else 6, cap="3d4246")
        if m.detail:
            for z in (1.8, 2.7, 3.6, 4.5):
                m.box(px, -31, DECK+z, 5.08, 6.68, .12, "646b70", top=False, bottom=False)
    for px in (-41, -33.5):
        m.box(px, 54.4, STRIP, 6, 6.6, 3.4, metal("858d92"), top="6e757a", bottom=False)
        m.column(px, 54.4, STRIP+3.4, 2.4, .5, STEEL, 12 if m.detail else 6, cap="3d4246")
    for py in (-28, -17, -6.5, 38):
        m.box(-51, py, STRIP, 4, 8.4, 2.4, "d0cfc9", bottom=False)
        if m.detail:
            for i in range(7):
                m.box(-51, py-3.6+i*1.2, STRIP+2.41, 3.5, .5, .06, "84888a", bottom=False)

    dx, dy, _ = TOWER
    dish(m, dx+1, dy-2, DRUM+.6, 3.1, -2.2)
    dish(m, dx-7.5, dy+2.5, DRUM-1, 1.8, -2.1)
    dish(m, dx+7, dy+4.5, DRUM-1, 1.9, -1.9)
    if m.detail:
        feet = [(dx+9*cos(a), dy+9*sin(a), DRUM-.4) for a in (.4, 2.5, 4.6)]
        for a, b in zip(feet, feet[1:]+feet[:1]):
            m.beam(a, b, .2, STEEL, 4)
            m.beam(a, (dx+1, dy-2, DRUM+3), .14, STEEL, 4)
    for px, py, r, turn in ((17, -50.5, 3, -2), (46.5, 20, 3.1, -1.9), (48, 6, 3, -1.9), (47.5, -7, 2.4, -1.8),
                            (39, 18.6, 1.9, -2.1), (-42.5, 17, 2.2, -2.4), (-43, 34, 2, -2.3), (-51, -43, 2.4, -2.2),
                            (-49.5, -50, 2.3, -2.2)):
        dish(m, px, py, STRIP if px < -48.2 else DECK, r, turn)


def build(m):
    facades(m)
    street(m)
    drum(m)
    roof(m)
