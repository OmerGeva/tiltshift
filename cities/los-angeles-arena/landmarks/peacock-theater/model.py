"""Peacock Theater, 777 Chick Hearn Court, at L.A. Live.

Metres east and north of the marker. Heights are above 73.0 m NAVD88, the
middle of the sloping street grade. Outlines are read from USGS lidar.
"""
from math import atan2, ceil, hypot
from art import glass, glow, metal, warm

# Building outline in pieces, counterclockwise.
SOUTH = [(-39.6, -34.2), (-28, -36.7), (-14, -38.7), (0, -39.7), (14, -40.2), (27.6, -40.4)]
TOWER = [(27.6, -40.4), (27.6, -41.4), (33, -41.8), (62.4, -41.8), (63.8, -41.2), (64.4, -39.9), (64.4, -37.2)]
BAY = [(64.4, -37.2), (62.6, -32.6)]
CURVE = [(62.6, -32.6), (65.3, -27.4), (67.5, -22.4), (69.3, -17.4), (70.3, -12.4),
         (70.2, -7.6), (68.9, -3.4), (66.6, .2), (63.4, 3.4)]
SHOULDER = [(63.4, 3.4), (63.8, 7.6), (54.6, 12.1), (49.6, 15), (43.2, 17.4)]
NORTH = [(43.2, 17.4), (30, 24.9), (16.3, 32), (0, 39.4), (-9, 43.1), (-17.8, 46.1)]
NOTCH = [(-17.8, 46.1), (-21.1, 33.6), (-44.6, 39.4)]
WEST = [(-44.6, 39.4), (-47.52, 28.4), (-50.44, 17.4), (-53.36, 6.4), (-56.28, -4.6), (-59.2, -15.6)]
CORNER = [(-59.2, -15.6), (-43.3, -19.4), (-39.6, -34.2)]
RISER = [(27.6, -40.4), (34, -30), (38.6, -20), (41.4, -9.5), (43, 3), (43.2, 17.4)]
DOCK = [(-59.2, -15.6), (-52.6, 23.4), (-58.6, 24.2), (-60.2, 22.6), (-79, -13.4),
        (-78.2, -16.6), (-75, -20.8), (-69, -23.6), (-62, -26.2)]
POD = [(53, -33.2), (52.8, -37.4), (56.2, -39.6), (61, -40.6), (65.8, -40.5), (67.4, -40),
       (68.5, -39.1), (69, -37.8), (68.8, -36.6), (67.6, -35.5), (64.6, -34), (61, -33)]
OUTLINE = (SOUTH + TOWER[1:] + BAY[1:] + CURVE[1:] + SHOULDER[1:] + NORTH[1:]
           + [(-18, 50.2), (-33, 58.6), (-37.4, 60.4), (-42, 51.2), (-44.6, 39.4),
              (-52.6, 23.4), (-58.6, 24.2), (-60.2, 22.6), (-79, -13.4), (-78.2, -16.6),
              (-75, -20.8), (-69, -23.6), (-62, -26.2), (-44, -29.8)])

PLACE = dict(name="Peacock Theater", at=[-118.267, 34.0444], angle=0, group="attraction",
             view=[8, -6, 9, 17.75, 57, -38], detail=95, anchor=[8, -4, 27],
             replace=[OUTLINE])

BASE, DECK, LOBBY, COPING, STONE = -.7, 17, 15.7, 17.8, 17.4
PANEL = metal("b7bcc3")
EDGE = metal("d9dcdf")
SEAM = "7f868e"
RECESS = "59626b"
DARK = "343c45"
ROOF = "d8d9d5"
LOWROOF = "c3c6c5"
DUCT = "aeb4b7"
STEEL = metal("8d959c")
PANE = glass("405662")
SHOP = glass("384a55")
COVE = glow("9a6fae")
ROOM = warm("b59468")
SCREEN = glow("33406f")
BANNER = "4d5d79"
SOLAR = metal("3b4654")


U, V = (.9666, -.2565), (.2565, .9666)        # stage-house axes


def uv(u, v):
    return u*U[0]+v*V[0], u*U[1]+v*V[1]


def crown(x, y):
    """Shallow roof surface fitted to lidar, falling away at north and south eaves."""
    return (25.47-.00122*x-.00409*y-7.47e-5*x*x-4.404e-4*x*y-8.8e-4*y*y
            - .25*(abs(y)/37)**4)


def inset(path, d):
    """Shift an open path to its left, into the building."""
    out = []
    for i, p in enumerate(path):
        a, b = path[max(0, i-1)], path[min(len(path)-1, i+1)]
        k = hypot(b[0]-a[0], b[1]-a[1])
        out.append((p[0]-(b[1]-a[1])/k*d, p[1]+(b[0]-a[0])/k*d))
    return out


def walls(m, path):
    return [m.wall(a, b) for a, b in zip(path, path[1:])]


def ribbon(m, a, b, z, tint):
    """Flat strip between two paths; the first is the outer edge."""
    for p, q, r, s in zip(a, a[1:], b[1:], b):
        m.quad((*p, z), (*q, z), (*r, z), (*s, z), tint)


def clad(m, w, z, top, joints=3.4, course=3.4):
    w.panel(w.length/2, z, w.length, top-z, PANEL, 0)
    if m.detail:
        for j in range(1, ceil((top-max(z, 0))/course)):
            w.panel(w.length/2, max(z, 0)+j*course, w.length, .11, SEAM, .035)
        n = max(1, round(w.length/joints))
        for j in range(1, n):
            w.panel(j*w.length/n, max(z, 0), .08, top-max(z, 0), SEAM, .03)


def parapet(m, path, z, top, width=.45):
    back = inset(path, width)
    ribbon(m, path, back, top, EDGE)
    for a, b in zip(back, back[1:]):
        m.quad((*b, z), (*a, z), (*a, top), (*b, top), PANEL)


def clip(ring, axis, at, sign):
    """Keep the part of a ring on one side of a grid line."""
    out = []
    for a, b in zip(ring, ring[1:]+ring[:1]):
        p, q = ((c[axis]-at)*sign for c in (a, b))
        if p >= 0:
            out.append(a)
        if (p > 0 > q) or (p < 0 < q):
            t = p/(p-q)
            out.append((a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t))
    return out


def main_roof(m):
    """Drape grid cells aligned with the stage house over the fitted surface."""
    ring = CORNER + SOUTH[1:] + RISER[1:] + NORTH[1:] + NOTCH[1:]
    ring = [(x*U[0]+y*U[1], x*V[0]+y*V[1]) for x, y in ring]
    us = [-54, -41, -29, -15, 0, 15, 30, 48]
    vs = [-46, -36, -24, -12, 0, 12, 27, 42]
    for u0, u1 in zip(us, us[1:]):
        strip = clip(clip(ring, 0, u0, 1), 0, u1, -1)
        for v0, v1 in zip(vs, vs[1:]):
            cell = clip(clip(strip, 1, v0, 1), 1, v1, -1)
            if len(cell) < 3:
                continue
            start = len(m.faces)
            m.cap([uv(*c) for c in cell], 0, ROOF)
            m.faces[start:] = [(*((x, y, crown(x, y)) for x, y, _ in f[:3]), f[3])
                               for f in m.faces[start:]]
    # The deep silver fascia is common to all sides.
    for path in (SOUTH, RISER, NORTH, NOTCH, WEST, CORNER):
        for a, b in zip(path, path[1:]):
            za, zb = crown(*a), crown(*b)
            m.quad((*a, za-1.25), (*b, zb-1.25), (*b, zb+.12), (*a, za+.12), EDGE)


def under(m, path, z, tint, detail=True):
    for a, b in zip(path, path[1:]):
        w = m.wall(a, b)
        za, zb = crown(*a)-1.25, crown(*b)-1.25
        m.quad((*a, z), (*b, z), (*b, zb), (*a, za), tint)
        if m.detail and detail:
            n = max(1, round(w.length/5.5))
            for j in range(1, n):
                w.panel(j*w.length/n, z, .1, min(za, zb)-z, SEAM, .03)
            for k in (.33, .66):
                p, q = z+(za-z)*k, z+(zb-z)*k
                m.quad(w.pt(0, p, .035), w.pt(w.length, q, .035),
                       w.pt(w.length, q+.11, .035), w.pt(0, p+.11, .035), SEAM)


def eave(m, path):
    """Roof overhang above a recessed clerestory with raking steel struts."""
    back = inset(path, 4)
    ribbon(m, path, back, DECK, LOWROOF)
    for i, (a, b, c, d) in enumerate(zip(path, path[1:], back[1:], back)):
        za, zb = crown(*a)-1.25, crown(*b)-1.25
        m.quad((*d, DECK), (*c, DECK), (*c, zb), (*d, za), RECESS)
        m.quad((*b, zb), (*a, za), (*d, za), (*c, zb), PANEL)
        w = m.wall(a, b)
        n = max(1, round(w.length/6.8))
        for j in range(n):
            s = (j+.5)*w.length/n
            z = za+(zb-za)*(j+.5)/n
            w.box(s, DECK, .7, .7, z-DECK, PANEL, -3.3, top=False)
            if m.detail and (j < n-1 or i < len(path)-2):
                m.beam(w.pt(s, DECK+.3, -3), w.pt(s+w.length/n*.55, z-.1, -.8), .2, STEEL, 4)
                w.panel(s+w.length/n*.5, DECK+1.1, w.length/n*.62, 3.6, DARK, -3.9)
    # Closing cheeks at both ends of the open gallery.
    for p, q in ((path[0], back[0]), (back[-1], path[-1])):
        m.quad((*q, DECK), (*p, DECK), (*p, crown(*p)-1.25), (*q, crown(*p)-1.25), PANEL)
        m.quad((*p, DECK), (*q, DECK), (*q, crown(*p)-1.25), (*p, crown(*p)-1.25), PANEL)


def south(m):
    """Chick Hearn Court: shops, five banner frames and a blank billboard."""
    eave(m, SOUTH)
    for k, w in enumerate(walls(m, SOUTH)):
        L = w.length
        clad(m, w, BASE, DECK, 4.6)
        n = max(2, round(L/4.7))
        for j in range(n):
            s = (j+.5)*L/n
            wide = L/n-1.1
            w.panel(s, .1, wide, 3.7, SHOP, .06)
            if (j*3+k*5) % 4 == 1:
                w.panel(s-wide*.24, .5, wide*.42, 2.6, ROOM, .1)
            if k > 2:
                w.panel(s, 4.7, wide, 3.5, PANE, .06)
                if (j*5+k) % 6 == 2:
                    w.panel(s+wide*.24, 5, wide*.42, 2.3, ROOM, .1)
            if m.detail:
                for z, h in ((.1, 3.7), (4.7, 3.5))[:2 if k > 2 else 1]:
                    w.panel(s, z, .13, h, STEEL, .13)
                    w.panel(s, z+h*.7, wide, .12, STEEL, .13)
        w.box(L/2, 4, L, .7, .4, STEEL, .3)
        if k < 3:                         # angled blank banner frames
            for j in range(2 if k < 2 else 1):
                s = L*(j+.5)/2 if k < 2 else 3.6
                a, b = s-2.3, s+2.3
                p, q, r = w.xy(a, .05), w.xy(b, 1.3), w.xy(b, .05)
                m.prism([p, q, r], 5.2, 15.6, BANNER, PANEL)
    # A single billboard spans the two eastern facets.
    w = m.wall(SOUTH[3], SOUTH[5])
    s = w.length*.53
    w.box(s, 9.3, 21.5, .6, 7.4, STEEL, .85)
    w.panel(s, 9.65, 20.8, 6.7, BANNER, 1.2)
    if m.detail:
        for j in range(8):
            m.wire(w.pt(s-9.5+j*2.7, 9.3, 1.1), w.pt(s-9.5+j*2.7, 8.8, 2.1), .06, STEEL)


def tower(m):
    """Panelled east corner with stacked window slots."""
    for i, w in enumerate(walls(m, TOWER)):
        clad(m, w, BASE, STONE, 4.2, 2.9)
        if i == 2:
            s = 21.5
            for z, h in ((5.3, 4.6), (10.7, 3.9)):
                w.panel(s, z, 4.8, h, PANE, .07)
                if m.detail:
                    w.panel(s, z, .13, h, STEEL, .12)
                    w.panel(s, z+h*.62, 4.8, .12, STEEL, .12)
            w.panel(s+1.2, 5.6, 2.1, 2.3, ROOM, .11)
            w.box(s, 9.9, 5.2, .8, .8, EDGE, .25)
            for x in (5.5, 11.5):
                w.panel(x, .1, 4.4, 3.7, SHOP, .06)
    parapet(m, TOWER, LOBBY, STONE)


def lobby(m):
    """Curved foyer glass above a blank screen ribbon and recessed doors."""
    path = BAY + CURVE[1:]
    skin, doors, band = inset(path, .25), inset(path, 3), inset(path, -.35)
    ribbon(m, doors, band, 4.35, DARK)
    ribbon(m, band, skin, 7, EDGE)
    for i in range(len(path)-1):
        door = m.wall(doors[i], doors[i+1])
        D = door.length
        door.panel(D/2, BASE, D, 5.1, SHOP, 0)
        for j in range(2):
            if (i+j) % 3:
                door.panel(D*(j+.5)/2, .8, D*.36, 2.8, ROOM, .05)
        b = m.wall(band[i], band[i+1])
        if i:
            b.panel(b.length/2, 4.35, b.length, 2.65, SCREEN, 0)
        else:
            b.panel(b.length/2, 4.35, b.length, 2.65, PANEL, 0)
        w = m.wall(skin[i], skin[i+1])
        L = w.length
        w.panel(L/2, 7, L, 7.4, PANE, 0)
        for floor, z in enumerate((8.7, 12.2)):
            for j in range(3):            # lilac ceiling coves, broken by dark bays
                if (i*5+j*2+floor*3) % 7 < 4:
                    w.panel(L*(j+.5)/3, z, L/3-.3, 1.45, COVE, .04)
            if (i*3+floor) % 4 == 1:
                w.panel(L*.5, z-1.4, L/3-.4, 1, ROOM, .04)
        w.panel(L/2, 10.35, L, .4, STEEL, .07)
        top = m.wall(path[i], path[i+1])
        top.panel(top.length/2, 14.4, top.length, COPING-14.4, PANEL, 0)
        m.quad(top.pt(top.length, 14.4), top.pt(0, 14.4), w.pt(0, 14.4), w.pt(L, 14.4), DARK)
        if m.detail:
            for j in range(3):
                w.panel(L*j/3, 7, .13, 7.4, STEEL, .1)
                door.panel(D*(j+.5)/3, BASE, .12, 5, STEEL, .09)
            for z in (8.5, 12):
                w.panel(L/2, z, L, .1, STEEL, .08)
            top.panel(top.length/2, 16.1, top.length, .1, SEAM, .03)
            top.panel(0, 14.4, .09, COPING-14.4, SEAM, .03)
        if i % 2:
            x, y = inset(path, 1)[i]
            m.column(x, y, BASE, .55, 5.1, PANEL, 10 if m.detail else 6, cap=False)
            m.light(*b.xy(L/2, 1), 3.8, 9, "d9b7e0")
    parapet(m, path, LOBBY, COPING)
    for w in walls(m, SHOULDER):
        clad(m, w, BASE, COPING)
    parapet(m, SHOULDER, LOBBY, COPING)
    m.cap(TOWER + BAY[1:] + CURVE[1:] + SHOULDER[1:] + RISER[-2:0:-1], LOBBY, LOWROOF)
    under(m, RISER, LOBBY, PANEL)


def pod(m):
    """Round-ended media housing cantilevered beyond the southeast corner."""
    m.cap(POD[::-1], 15, DARK)
    # Reversed ring gives the underside a downward normal.
    m.sides(POD, 15, POD, 17.4, PANEL)
    for i, (a, b) in enumerate(zip(POD, POD[1:]+POD[:1])):
        w = m.wall(a, b)
        tint = SCREEN if 3 <= i <= 8 else "68717a"
        w.panel(w.length/2, 17.4, w.length, 4.3, tint, 0)
        if m.detail and not 3 <= i <= 8:
            for k in range(6):
                w.panel(w.length/2, 17.7+k*.68, w.length, .2, STEEL, .08)
    m.sides(POD, 21.7, POD, 23.85, EDGE)
    m.cap(POD, 23.85, LOWROOF)


def back(m):
    """Plain north flank, stage house, service terraces and loading dock."""
    eave(m, NORTH)
    for k, w in enumerate(walls(m, NORTH)):
        clad(m, w, BASE, DECK, 5)
        w.box(w.length/2, 4, w.length, .5, .4, STEEL, .2)
        for j in range(2):
            s = w.length*(j+.5)/2
            w.panel(s, .1, w.length*.3, 3.4, SHOP, .06)
            if (j+k) % 3 == 0:
                w.panel(s, .5, w.length*.12, 2.3, ROOM, .1)
    for path in (NOTCH, WEST, CORNER):
        under(m, path, BASE, PANEL)
    # Northwest service blocks step down toward the street corner.
    m.prism([(-44.6, 39.4), (-27.3, 35.2), (-24.9, 44.9), (-28, 49.2), (-42, 51.2)], BASE, 14.6, PANEL, LOWROOF)
    m.prism([(-27.3, 35.2), (-21.4, 33.7), (-18.3, 43.6), (-24.9, 44.9)], BASE, 21.5, PANEL, LOWROOF)
    m.prism([(-42, 51.2), (-28, 49.2), (-24.9, 44.9), (-17.6, 45.9), (-18, 50.2), (-33, 58.6), (-37.4, 60.4)],
            BASE, 10.2, PANEL, LOWROOF)
    m.box(-36, 43.6, 14.6, 5, 4, 1.9, DUCT, -.25, bottom=False)
    m.box(-31, 45, 14.6, 2.6, 3.6, 1.7, DUCT, -.25, bottom=False)
    # Low truck dock and the finned gallery beside the stage house.
    m.prism(DOCK, BASE, 6.95, PANEL, LOWROOF)
    for a, b in zip(DOCK[2:], DOCK[3:]):
        w = m.wall(a, b)
        if w.length > 20:
            for j in range(6):
                s = (j+.5)*w.length/6
                w.panel(s, BASE, 4.4, 5.1, DARK, .06)
                if m.detail:
                    for z in (1, 2.2, 3.4):
                        w.panel(s, z, 4.4, .1, SEAM, .1)
            w.box(w.length/2, 4.9, w.length-3, 1.1, .35, STEEL, .5)
            m.light(*w.xy(w.length/2, 1), 4, 8, "ffd6a0")
    g = [(-49, 24), (-52.4, 24.8), (-58.6, 2), (-55, 1)]
    m.prism(g, 17.7, 18.3, STEEL, LOWROOF, bottom=True)
    w = m.wall(g[1], g[2])
    for j in range(12 if m.detail else 6):
        s = (j+.5)*w.length/(12 if m.detail else 6)
        w.box(s, 6.9, .3, .4, 10.8, STEEL, -.3)
        w.box(s, 18.3, .35, 3, 2.4, STEEL, -1.8)
    # Mechanical yard and square stair tower at the southwest corner.
    m.prism([(-62, -26.2), (-59.2, -15.6), (-43.3, -19.4), (-44, -29.8)], BASE, 6.95, PANEL, LOWROOF)
    for x, y in ((-55, -21.2), (-50, -22.4), (-51.4, -26.6)):
        m.box(x, y, 6.95, 4, 3, 2.8, DUCT, -.25, bottom=False)
    stair = [(-44, -29), (-36.8, -30.8), (-34.4, -20.6), (-41.8, -18.6)]
    m.prism(stair, BASE, 29.5, PANEL, LOWROOF)
    if m.detail:
        for a, b in zip(stair, stair[1:]+stair[:1]):
            w = m.wall(a, b)
            for z in (10, 14.5, 19, 24.5, 28.6):
                w.panel(w.length/2, z, w.length, .11, SEAM, .035)


def solar(m):
    pitch = 1.7 if m.detail else 3.4
    depth = 1.08 if m.detail else 2.5
    def field(lo, hi, ends):
        for j in range(int((hi-lo)/pitch)):
            v = lo+(j+.5)*pitch
            a, b = ends(v)
            if b-a > 2:
                c = [uv(u, v+t) for u, t in ((a, -depth/2), (b, -depth/2), (b, depth/2), (a, depth/2))]
                m.quad(*[(*p, crown(*p)+h) for p, h in zip(c, (.22, .22, .5, .5))], SOLAR)
    south_end = lambda v: (.9666*v+37)/.2565
    field(8.7, 18.9, lambda v: (-48.5, -29.5))
    field(15, 33.7, lambda v: (-18, -10))
    field(11.5, 31.9, lambda v: (-7 if v > 15 else 27, 34-max(0, v-23)*3.2))
    field(-19.8, -11.3, lambda v: (-50, -28.5))
    field(-36.5, -16.1, lambda v: (-20, -8))
    field(-34.7, -14.3, lambda v: (7+(v+15)*1.35 if v > -24 else -5, min(34.5, south_end(v))))


def equipment(m):
    # Four pale roof hatches with open guard rails.
    a = atan2(U[1], U[0])
    for du in (-3.9, 3.9):
        for dv in (-3.6, 3.6):
            x, y = uv(3.3+du, -.5+dv)
            z = crown(x, y)
            m.box(x, y, z-.05, 6.9, 6.3, .4, "c9b88f", a, bottom=False)
            ring = [uv(3.3+du+i*3.6, -.5+dv+j*3.3) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
            if m.detail:
                for p, q in zip(ring, ring[1:]+ring[:1]):
                    m.wire((*p, z+1.8), (*q, z+1.8), .06, "8e8c80")
                    m.wire((*p, z), (*p, z+1.8), .06, "8e8c80")
    # Foyer air handlers and connecting ducts, positioned from roof returns.
    for x, y, w, d, h, t in ((50, 3, 2.6, 10, 2.5, 0), (54, -2.6, 9, 2.4, 2.6, a), (61, -8, 3, 8, 2.4, a),
                             (56, -11, 2.4, 7, 2.4, a), (59.6, -19.5, 3, 11, 2.4, a), (53.6, -21.6, 3, 11, 2.4, a),
                             (45.6, -16.6, 5, 4, 2.2, a), (49, -26, 3, 6, 2.8, a), (42.6, -32.5, 5, 7, 2.6, a),
                             (49.4, 11.4, 3.4, 2.6, 2.1, a)):
        m.box(x, y, LOBBY, w, d, h, DUCT, t, bottom=False)
        if m.detail:
            m.box(x, y, LOBBY+h, w*.6, d*.6, .25, "8a9296", t, bottom=False)


def build(m):
    main_roof(m)
    south(m)
    tower(m)
    lobby(m)
    pod(m)
    back(m)
    solar(m)
    equipment(m)
