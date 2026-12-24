"""Harvard Science Center, 1 Oxford Street, Cambridge.

A stepped concrete spine crosses a tall laboratory bar. A fan of lecture halls
hangs from nine exposed roof trusses on the west, and low wings close a garden
court on the east. Axes follow the building: +X along the bar, +Y to its rear.
Plan positions and heights come from classified USGS 3DEP returns. Bays,
mullions, colors and equipment details are simplified by eye.
"""
from math import atan2, cos, sin, pi, tau, radians, degrees, hypot
from art import (ashlar, brick, glass, clear_glass, window, warm, metal, lit,
                 pavers, along, circle, rectangle)
from details import shrub, planter

HALL = [(-75.6, -11.2), (-54.5, -23.3), (-51.4, -21.4), (-44.5, -25.4), (-42.7, -30.03),
        (-22.5, -41.6), (-17.2, -41.6), (-17.2, -36.2), (-10.1, -36.2), (-10.1, 6.3),
        (-72.2, 6.3), (-72.2, -5.0), (-75.6, -7.5)]
SITE = [(-75.8, -11.4), (-54.5, -23.6), (-52.4, -29.3), (-46.6, -32.6), (-43.4, -29.2),
        (-22.6, -42), (-10.3, -42), (-10.3, -48.6), (54.9, -48.6), (54.9, -4.2),
        (57.3, -4.2), (57.3, 12.8), (54.9, 12.8), (54.9, 28.4), (15, 30), (-40, 30),
        (-68.9, 28), (-68.9, 16.2), (-75, 16.2), (-75, 6), (-72.4, 6), (-72.4, -4.8),
        (-75.8, -7.4)]
PLACE = dict(name="Harvard Science Center", at=[-71.11665, 42.37645], angle=15.4,
             group="civic", offset=-.9, view=[-10, -10, 11, 17.75, 58, 14], detail=62,
             anchor=[-1, 8, 43], replace=[SITE], clear=[SITE, [3, -50, 27, 8]])

# Ribbed dark aggregate, warm structural concrete, pale fins and roofs.
DARK = "6b5a54"
DEEP = "534540"
BAND = "b8a78f"
BUFF = "a89780"
PALE = "ece8de"
ROOF = "dddad1"
GRAVEL = "b5a48b"
SHADOW = "38322f"
PANE = glass("4b5f69")
PANE2 = glass("6d858d")
ROOM = window("596a70")
ROOM2 = warm("5f6865")
FROST = glass("b4cfcb")
SKY = glass("86a1a3")
STEEL = metal("5b453b")
WHITE = metal("dedfda")
SILVER = metal("c1c8ca")
LOUVER = "8b7764"
BASE = -1.6
FLOOR = 3.9            # measured from the five equal roof steps


def noise(*k):
    n = 2166136261
    for q in k:
        n = ((n ^ (int(q) + 1013)) * 16777619) & 0xffffffff
    n ^= n >> 15
    n = (n * 2246822519) & 0xffffffff
    return ((n ^ (n >> 13)) & 1023) / 1024


def bays(m, w, z, h, seed, kind, start=0, end=None, out=.07, pitch=1.5):
    """One floor of windows. Lit rooms occupy the same bays at both scales."""
    end = w.length if end is None else end
    n = max(1, round((end-start)/pitch))
    step = (end-start)/n
    types = []
    for i in range(n):
        r = noise(seed, i)
        if kind == "mixed" and noise(seed, i//2, 7) < .4:
            types.append(None)                      # an aggregate panel
        elif r < .15:
            types.append(ROOM if r < .09 else ROOM2)
        else:
            types.append(PANE2 if kind == "strip" and noise(seed, i, 3) < .3 and m.detail else PANE)
    i = 0
    while i < n:
        j = i+1
        dark = types[i] in (PANE, PANE2)
        while j < n and types[j] == types[i] and (dark or types[i] is None):
            j += 1
        if types[i]:
            a, b = start+i*step, start+j*step
            inset = .11 if m.detail and not dark else 0
            if inset:
                w.panel((a+b)/2, z, b-a, h, PANE, out)
            w.panel((a+b)/2, z+inset, b-a-2*inset, h-2*inset, types[i], out+(.03 if inset else 0))
        i = j
    if m.detail:
        for i in range(n+1):
            if (i and types[i-1]) or (i < n and types[i]):
                w.panel(start+i*step, z, .11, h, PALE, out+.07)
    return types


def ledge(w, a, b, z, h, out, tint=BAND):
    """Three visible faces of a long projecting slab. Corners meet by overlap."""
    m = w.model
    m.quad(w.pt(a, z, out), w.pt(b, z, out), w.pt(b, z+h, out), w.pt(a, z+h, out), tint)
    if m.detail:
        m.quad(w.pt(a, z+h, out), w.pt(b, z+h, out), w.pt(b, z+h), w.pt(a, z+h), tint)
        m.quad(w.pt(a, z), w.pt(b, z), w.pt(b, z, out), w.pt(a, z, out), tint)


def fins(m, w, z, h, start=.35, end=None, pitch=3.0, depth=.75):
    """The white sun fins across the Yard elevation."""
    end = w.length-.35 if end is None else end
    n = max(1, round((end-start)/pitch))
    for i in range(n+1):
        s = start+(end-start)*i/n
        w.panel(s, z, .34, h, PALE, depth)
        if m.detail:
            for d in (-.17, .17):
                a, b = (0, depth) if d < 0 else (depth, 0)
                m.quad(w.pt(s+d, z, a), w.pt(s+d, z, b), w.pt(s+d, z+h, b), w.pt(s+d, z+h, a), PALE)
    if m.detail:
        w.panel((start+end)/2, z+h*.72, end-start, .16, PALE, depth*.72)


def band(w, z, h, out=.16, tint=BAND, start=0, end=None):
    a = start-(out if start == 0 else 0)
    b = w.length+out if end is None else end
    ledge(w, a, b, z, h, out, tint)


def chord(m, p, q, wide, deep, tint):
    """A rectangular roof girder with its top edge on the measured line."""
    dx, dy = q[0]-p[0], q[1]-p[1]
    n = hypot(dx, dy)
    a, b = -dy/n*wide/2, dx/n*wide/2
    def pt(c, side, drop):
        return (c[0]+side*a, c[1]+side*b, c[2]-drop)
    P = [pt(p, 1, 0), pt(p, -1, 0), pt(p, -1, deep), pt(p, 1, deep)]
    Q = [pt(q, 1, 0), pt(q, -1, 0), pt(q, -1, deep), pt(q, 1, deep)]
    for i in range(4):
        j = (i+1) % 4
        if i != 2 or m.detail:
            m.quad(P[i], P[j], Q[j], Q[i], tint)
    if not m.detail:
        return
    m.quad(P[0], P[3], P[2], P[1], tint)
    m.quad(Q[0], Q[1], Q[2], Q[3], tint)


# ---- Stepped spine --------------------------------------------------------

STEPS = [(-46.2, -35.5, 13.27), (-35.5, -26.5, 17.1), (-26.5, -17.0, 21.02),
         (-17.0, -8.0, 24.92), (-8.0, 1.0, 28.8), (1.0, 18.3, 36.85), (18.3, 28.2, 28.3)]


def spine(m):
    x0, x1 = -10.1, 7.6
    # Upper floors overhang a dark, set back entrance hall.
    m.box((x0+x1)/2, -40.5, BASE, x1-x0-1, 9.4, 5.2-BASE, SHADOW, top=False)
    front = m.wall((x0+.5, -45.2), (x1-.5, -45.2))
    for i in range(6):
        x = x0+.7+i*(x1-x0-1.4)/5
        m.box(x, -45.6, BASE, .55, .8, 5.2-BASE, BAND, top=False)
    front.panel(front.length/2, .2, front.length-1, 4.2, PANE, .03)
    for i in (1, 2, 4, 5, 8):
        front.panel((i+.5)*front.length/10, .35, 1.35, 3.4, ROOM2, .07)
    side = m.wall((x0+.5, -36.3), (x0+.5, -45.2))
    for i in range(4):
        side.panel(1.2+i*2.1, .2, 1.85, 4.2, ROOM2 if i == 1 else PANE, .05)
    for k, (a, b, top) in enumerate(STEPS):
        low = 5.2 if k == 0 else BASE
        ring = [(x0, a), (x1, a), (x1, b), (x0, b)]
        # Roofs sit within a low concrete parapet.
        m.prism(ring, low, top-.02, DARK, cap=GRAVEL, bottom=k == 0)
        lip = .55
        for p, q in ((ring[0], ring[1]), (ring[1], ring[2]), (ring[2], ring[3]), (ring[3], ring[0])):
            w = m.wall(p, q)
            ledge(w, -.13, w.length+.13, top-.75, .75+lip, .13)
            m.quad(w.pt(w.length, top-.02, -.3), w.pt(0, top-.02, -.3), w.pt(0, top+lip, -.3), w.pt(w.length, top+lip, -.3), BAND)
            m.quad(w.pt(0, top+lip), w.pt(w.length, top+lip), w.pt(w.length, top+lip, -.3), w.pt(0, top+lip, -.3), BAND)
        # Floor bands and window bays run down both long sides.
        first = 1 if k == 0 else 0
        n = round((top-1.5)/FLOOR)
        for side, w in enumerate((m.wall((x1, a), (x1, b)), m.wall((x0, b), (x0, a)))):
            for f in range(first, n):
                z = 1.6+f*FLOOR
                # Ranges hidden by the adjoining halls, court roof and bars stay plain.
                if z < (9.3 if side == 0 and b < -20 else 5.4 if side else 8.2) and not (side == 0 and k in (3, 4, 5) and f):
                    continue
                if a >= 1 and z < (24.5 if b > 9 else 0):
                    if k == 6 or z < (5 if side == 0 else 8.4):
                        continue
                s0, s1 = 0, w.length
                if k == 5 and z < 24.5:
                    # Only the exposed southern part, before the lab bar.
                    s0, s1 = (w.length-7.6, w.length) if side else (0, 7.6)
                band(w, z-.1, 1.1, start=s0, end=s1)
                if z+FLOOR > top+.4:
                    continue
                bays(m, w, z+1.05, min(FLOOR-1.25, top-.8-z-1.05), 100*k+10*side+f, "mixed", s0+.35, s1-.35)
        # Clerestory glass and fins on every southern setback.
        w = m.wall((x0, a), (x1, a))
        under = STEPS[k-1][2] if 0 < k < 6 else 5.2
        if k == 6:
            continue
        levels = round((top-under)/FLOOR)
        for f in range(levels):
            z = under+f*(top-under)/levels
            h = (top-under)/levels
            band(w, z-.05, .95 if f or k == 0 else .5, .2)
            bays(m, w, z+(.9 if f or k == 0 else .5), h-(1.65 if f or k == 0 else 1.2),
                 900+10*k+f, "strip", .5, w.length-.5, pitch=1.66)
        fins(m, w, under+.45, top-under-.9)
    w = m.wall((x1, 28.2), (x0, 28.2))
    for f in range(1, 7):
        z = 1.5+f*FLOOR
        band(w, z-.1, .95)
        if f < 6:
            bays(m, w, z+1.0, FLOOR-1.3, 1200+f, "mixed", .4, 17.3)
    w = m.wall((x1, 18.3), (x0, 18.3))
    for f in range(2):
        band(w, 28.6+f*FLOOR, .95)
        bays(m, w, 29.6+f*FLOOR, 2.6, 1300+f, "mixed", .4, 17.3)
    observatory(m)


def observatory(m):
    if m.detail:
        m.box(-1.2, 15.6, 36.8, 16.4, 4.6, .35, BUFF)
    for x, y, r, base, top in ((-5.85, 7.65, 3.45, 38.0, 41.5), (4.4, 7.5, 2.2, 38.1, 40.7)):
        m.column(x, y, 36.8, r*.98, base-36.8, SILVER, 20 if m.detail else 10)
        m.dome(x, y, base, r, top-base, metal("d3d8da"), n=20 if m.detail else 8,
               steps=6 if m.detail else 3)
        if m.detail:
            # Meridian seams and the closed observing slit.
            for i in range(8):
                a = tau*i/8+.3
                m.rail([(x+(r+.03)*cos(t)*cos(a), y+(r+.03)*cos(t)*sin(a),
                         base+(top-base+.03)*sin(t)) for t in (0, .5, 1, 1.5)], .045, "9da7ab", 3)
            for d in (-.45, .45):
                m.rail([(x+d, y-(r+.05)*cos(t), base+(top-base+.05)*sin(t))
                        for t in (.05, .4, .8, 1.2, 1.55)], .07, "7d878c", 4)
            m.edge(circle(x, y, r+.06, 20), base, .09, "909a9e", 4)
    if m.detail:
        for x, y, w, d, h in ((-7.5, 15.4, 2.8, 2.2, 1.0), (-3, 16, 2, 1.7, .8), (4.8, 15.6, 3, 2, .9)):
            m.box(x, y, 37.1, w, d, h, "9a978e")
        # Blue-tinted seating groups seen from above on two terraces.
        for y, z in ((-31, 17.1), (-21.8, 21.02), (-40.5, 13.27)):
            for x in (-5, 2.5):
                m.box(x, y, z, 2.1, 1.0, .5, "667184", .25)


# ---- Laboratory bar -------------------------------------------------------

def bar(m):
    y0, y1 = 8.7, 28.2
    west, east = (-57.2, -10.1), (7.6, 42.7)
    m.box(-25.05, 18.45, BASE, 29.9, 19.5, 24.9-BASE, DARK, top=ROOF)
    m.box(-48.6, 18.45, BASE, 17.2, 19.5, 19.86-BASE, DARK, top="8f897e")
    m.box(13.55, 18.45, BASE, 11.9, 19.5, 24.9-BASE, DARK, top=ROOF)
    m.box(31.1, 18.45, BASE, 23.2, 19.5, 19.86-BASE, DARK, top="8f897e")
    # The court elevation carries a tall blank mechanical parapet.
    south_w = m.wall((west[0], y0), (west[1], y0))
    south_e = m.wall((east[0], y0), (east[1], y0))
    for part, w in enumerate((south_w, south_e)):
        skip = 0
        for f in range(3):
            z = 8.65+f*FLOOR
            band(w, z-.1, .8, start=skip)
            bays(m, w, z+.7, FLOOR-.8, 400+40*part+f, "strip", skip+.3, w.length-.3)
            if m.detail:
                for i in range(int(w.length/4.5)):
                    if noise(part, f, i) < .72:
                        w.box(2.5+i*4.5, z+.75, 1.5, .75, .85, BUFF, .35)
        band(w, 20.25, .95, .22)
        w.box(w.length/2, 21.2, w.length, .38, 3.75, DARK, -.05, top=BUFF)
    ribs(m, south_w, 21.25, 3.6)
    ribs(m, south_e, 21.25, 3.6)
    # Rear elevation, with narrow full-height service shafts.
    for part, (a, b) in enumerate((west, east)):
        w = m.wall((b, y1), (a, y1))
        for f in range(1, 6):
            z = 1.5+f*FLOOR
            band(w, z-.1, .95)
            if f < 5:
                bays(m, w, z+1.0, FLOOR-1.2, 500+40*part+f, "mixed", .4, w.length-.4)
        w.box(w.length/2, 21.3, w.length, .38, 3.6, DARK, -.05, top=BUFF)
        ribs(m, w, 21.35, 3.5)
    for x, wide in ((-38.5, 2.9), (-31, 2.4), (-23.6, 2.9), (-16.6, 2.9), (-1.4, 2.8), (13, 2.8)):
        m.box(x, 28.95, 4.8, wide, 1.7, 18.4, DARK, top=BAND)
        m.box(x, 28.95, 22.9, wide+.16, 1.86, .35, BAND)
    for x in (-23.2, 13.35):
        flue(m, x)
    # Roof stair and low plant.
    m.box(-30.5, 20.3, 24.9, 2.1, 5.3, 3.5, ROOF)
    if m.detail:
        m.box(-34, 14.2, 24.9, 4.4, .5, 1.2, "c9c6bd")
    if m.detail:
        for x, y, w, d, h in ((-15.5, 21, 3, 2.4, 1.1), (-36.4, 24, 1.4, 1.4, .8), (10, 24, 1.8, 2.2, .9),
                              (17, 20, 1.6, 4.8, .8), (-18, 13, 1.3, 1.3, .7)):
            m.box(x, y, 24.9, w, d, h, "b8b8b1")
    mechanical_screen(m)


def ribs(m, w, z, h):
    if m.detail:
        n = round(w.length/3)
        for i in range(1, n):
            w.panel(w.length*i/n, z, .13, h, DEEP, .17)


def flue(m, x):
    """Paired laboratory exhausts inside one tall round-ended casing."""
    y0, y1, r = 15.4, 24.6, 1.3
    n = 7 if m.detail else 4
    ring = [(x+r*cos(-pi+pi*i/n), y0+r*sin(-pi+pi*i/n)) for i in range(n+1)]
    ring += [(x+r*cos(pi*i/n), y1+r*sin(pi*i/n)) for i in range(n+1)]
    m.prism(ring, 24.9, 37.4, metal("e4e5e0"), cap="d4d5d0")
    if m.detail:
        for i in range(6):
            m.column(x, 15.7+i*1.72, 37.4, .56, .28, "777b7b", 10, cap="373b3d")
        m.edge(ring, 37.4, .09, "aeb3b2", 4)


def mechanical_screen(m):
    """The blank box above the west end is open to the sky and to the east."""
    a, b, y0, y1, z, top = -57.2, -46.0, 8.7, 28.2, 19.8, 31.7
    for x, y, w, d in (((a+b)/2, y0+.25, b-a, .5), ((a+b)/2, y1-.25, b-a, .5),
                       (a+.25, (y0+y1)/2, .5, y1-y0-1)):
        m.box(x, y, z, w, d, top-z, DARK, top=BUFF)
    for w in (m.wall((a, y0), (b, y0)), m.wall((b, y1), (a, y1)), m.wall((a, y1), (a, y0))):
        band(w, 19.6, 1.1, .2)
        ribs(m, w, 20.8, top-21)
        if m.detail:
            w.panel(w.length/2, 26.2, w.length, .1, DEEP, .19)
    m.box(-50.6, 11.2, z, 6.6, 3.8, 5.0, "9a9284")
    m.box(-41.4, 18.4, z, 2.6, 18, 3.0, "a49b8c")
    m.box(-43.2, 18.4, z, .6, 18.6, 5.0, BAND)
    if m.detail:
        m.beam((-56.8, 19.5, 24.7), (-43.2, 19.5, 24.7), .24, BAND, 4)
        m.beam((-50.2, 13.1, 24.7), (-50.2, 27.7, 24.7), .24, BAND, 4)
        for y in (16, 22.8):
            m.box(-53.5, y, z, 3.6, 3, 1.7, "7f7d76")


# ---- Chilled water plant above the northeast corner ------------------------

def cooling(m):
    rust = "8a5f45"
    m.box(24.75, 18.6, 19.85, 10.5, 19.1, 10.55, rust, top="8d8071")
    m.box(48.7, 18.65, BASE, 12.0, 19.1, 31.5-BASE, DARK, top="a89a86")
    cowl(m, 25, 13.7, 30.4, 3.3, 1.35)
    for y in (20.6, 25):
        cowl(m, 25, y, 30.5, 1.75, .55)
    for y in (14.45, 22.9):
        cowl(m, 48.7, y, 31.5, 3.3, 1.65)
    # Measured lower equipment between the two tower groups.
    m.box(38.2, 18.8, 19.85, 2.7, 12, 1.6, "a59d8f")
    m.box(32.5, 12.1, 19.85, 2.2, 2.8, 4.1, "a59d8f")
    towers = [(m.wall((19.5, 9.05), (30, 9.05)), 25.2, 30.2, rust),
              (m.wall((30, 28.15), (19.5, 28.15)), 25.2, 30.2, rust),
              (m.wall((30, 9.05), (30, 28.15)), 20.6, 30.2, rust),
              (m.wall((19.5, 28.15), (19.5, 9.05)), 25.2, 30.2, rust),
              (m.wall((42.7, 9.1), (54.7, 9.1)), 20.6, 31.2, DARK),
              (m.wall((54.7, 9.1), (54.7, 28.2)), 5.6, 31.2, DARK),
              (m.wall((54.7, 28.2), (42.7, 28.2)), 5.6, 31.2, DARK),
              (m.wall((42.7, 28.2), (42.7, 9.1)), 20.6, 31.2, DARK)]
    for j, (w, low, high, tint) in enumerate(towers):
        band(w, high-.5, .85, .22)
        # Tall air inlets separated by concrete frames.
        n = max(2, round(w.length/4.6))
        for i in range(n):
            s = (i+.5)*w.length/n
            z0 = max(low, 21.4)
            w.panel(s, z0, w.length/n-.7, high-.8-z0, LOUVER if tint == DARK else "6d4a37", .06)
            if m.detail:
                for k in range(int((high-1-z0)/1.2)):
                    w.panel(s, z0+.3+k*1.2, w.length/n-.75, .42, SHADOW, .1)
        for i in range(n+1):
            w.panel(min(w.length-.2, max(.2, i*w.length/n)), low, .4, high-low, BAND, .14)
        if low < 10:
            for z in (5.4, 9.3, 13.2, 17.1, 20.4):
                band(w, z, .8)
            for f, z in enumerate((6.3, 10.2, 14.1)):
                bays(m, w, z, 2.7, 700+10*j+f, "mixed", .5, w.length-.5)


def cowl(m, x, y, z, r, h):
    n = 22 if m.detail else 8
    m.column(x, y, z, r+.32, h, "c9c4b6", n, upper=r+.12, cap=False)
    inner = circle(x, y, r-.12, n)
    outer = circle(x, y, r+.12, n)
    m.cap(outer, z+h, PALE, [inner[::-1]])
    m.prism(inner[::-1], z+.1, z+h, "77736a", cap=False)
    m.cap(inner, z+.12, "39393a")
    m.column(x, y, z+.1, r*.2, h*.72, SILVER, 10 if m.detail else 6)
    if m.detail:
        for i in range(8):
            a = tau*i/8+.2
            c, s = cos(a), sin(a)
            p = lambda q, d, dz: (x+q*c-d*s, y+q*s+d*c, z+h*.5+dz)
            m.quad(p(r*.18, -.18, .1), p(r*.93, -.34, .13), p(r*.93, .34, -.13), p(r*.18, .18, -.1), "d8d8d1")


# ---- Lecture halls and the nine roof girders -------------------------------

CENTER = (-48, -27)
PROFILE = [(0, 5.0), (8, 5.05), (11, 5.55), (24.5, 7.08), (33.3, 5.45), (99, 5.5)]


def roof(r):
    for (a, p), (b, q) in zip(PROFILE, PROFILE[1:]):
        if r <= b:
            return p+(q-p)*(r-a)/(b-a)


def reach(a):
    """Distance from the fan's focus to its outline along one bearing."""
    x, y = CENTER
    c, s = cos(a), sin(a)
    best = 99
    ring = HALL[5:]+HALL[:1]
    for (u, v), (p, q) in zip(ring, ring[1:]):
        dx, dy = p-u, q-v
        det = c*dy-s*dx
        if abs(det) < 1e-9:
            continue
        t = ((u-x)*dy-(v-y)*dx)/det
        k = ((u-x)*s-(v-y)*c)/det
        if t > 0 and -1e-6 <= k <= 1+1e-6:
            best = min(best, t)
    return best


def halls(m):
    x, y = CENTER
    lo = atan2(HALL[5][1]-y, HALL[5][0]-x)
    hi = atan2(HALL[0][1]-y, HALL[0][0]-x)
    n = 16 if m.detail else 7
    angles = {lo+(hi-lo)*i/n for i in range(n+1)}
    for p in HALL[6:]:
        angles.add(atan2(p[1]-y, p[0]-x))
    angles = sorted(a for a in angles if lo-1e-9 <= a <= hi+1e-9)
    radii = [5.9, 8, 11, 24.5, 33.3]
    for a, b in zip(angles, angles[1:]):
        if b-a < 1e-5:
            continue
        ra, rb = reach(a+1e-6), reach(b-1e-6)
        rows = [(min(r, ra), min(r, rb)) for r in radii]+[(ra, rb)]
        for (p, q), (s, t) in zip(rows, rows[1:]):
            if s-p < 1e-6 and t-q < 1e-6:
                continue
            at = lambda r, k: (x+r*cos(k), y+r*sin(k), roof(r))
            m.quad(at(p, a), at(s, a), at(t, b), at(q, b), ROOF)
    # Walls rise and fall with the roof, plus a narrow concrete coping.
    for i, (p, q) in enumerate(zip(HALL, HALL[1:]+HALL[:1])):
        if i in (8, 9):        # shared with the spine and the gallery
            continue
        w = m.wall(p, q)
        front = i in (0, 4)
        cuts = {0, w.length}
        if front:
            for r in (8, 11, 24.5):
                e = p if i == 4 else q
                s = r-hypot(e[0]-x, e[1]-y)
                s = s if i == 4 else w.length-s
                if 0 < s < w.length:
                    cuts.add(s)
        cuts = sorted(cuts)
        tint = SHADOW if i in (1, 2, 3) else DARK
        top = lambda s: roof(hypot(w.xy(s)[0]-x, w.xy(s)[1]-y))+.32
        for a, b in zip(cuts, cuts[1:]):
            m.quad(w.pt(a, BASE), w.pt(b, BASE), w.pt(b, top(b)), w.pt(a, top(a)), tint)
            m.quad(w.pt(a, top(a)), w.pt(b, top(b)), w.pt(b, top(b), -.35), w.pt(a, top(a), -.35), BUFF)
            m.quad(w.pt(b, top(b)-.45, -.35), w.pt(a, top(a)-.45, -.35),
                   w.pt(a, top(a), -.35), w.pt(b, top(b), -.35), BUFF)
        if tint == DARK:
            w.box(w.length/2, BASE, w.length, .3, .9-BASE, BAND, .02)
            if m.detail:
                for j in range(1, int(w.length/3)):
                    w.panel(j*3, .9, .11, top(j*3)-.95, DEEP, .04)
                w.panel(w.length/2, 4.0, w.length, .08, DEEP, .055)
        if front:
            skylight(m, w, .47 if i == 0 else .53)
        elif i in (6, 7):
            for j in range(4):
                s = (j+.5)*w.length/4
                w.panel(s, .3, w.length/4-.25, 3.8, ROOM2 if j == 1 else PANE, .08)
            w.box(w.length/2, 4.3, w.length, .5, .9, BAND, .15)
        elif i in (1, 2, 3):
            w.panel(w.length/2, .2, w.length-.4, 3.1, ROOM2 if i == 2 else PANE, .06)
    # Curved concrete curb around the focus.
    if m.detail:
        curb = [(x+7.4*cos(a), y+7.4*sin(a), 5.35) for a in
                [radians(-16+t*152/14) for t in range(15)]]
        m.rail(curb, .32, BAND, 4)
    for i in range(9):
        a = radians(-19+i*19.75)
        at = lambda r, z: (x+r*cos(a), y+r*sin(a), z)
        r1 = min(33.5, reach(a)-.3)
        zend = 11.3-(r1-24.5)*.365
        chord(m, at(8, 6.25), at(24.5, 11.3), .5, .95, STEEL)
        chord(m, at(24.5, 11.3), at(r1, zend), .5, .95, STEEL)
        m.box(*at(r1, 0)[:2], roof(r1)-.05, .5, .5, zend-roof(r1)-.3, STEEL, a)
        m.box(*at(8, 0)[:2], roof(8)-.05, .8, .9, 1.0, BAND, a)
        if m.detail:
            # Paired hangers bring each roof bay up to its girder.
            for r, z in ((16.5, 8.75), (24.5, 11.1), (29, 9.55)):
                if r < r1:
                    m.beam(at(r, roof(r)-.05), at(r, z-.5), .09, STEEL, 4)
    # Projection and ventilation box floating over the forecourt.
    c = radians(60)
    m.box(-47.5, -26.15, 3.0, 10.0, 6.7, 7.0, BUFF, c, top=ROOF)
    walls = m.walls(rectangle(-47.5, -26.15, 10, 6.7, c))
    if m.detail:
        for j, w in enumerate(walls):
            for k in range(1, round(w.length/1.4)):
                w.panel(k*1.4, 3.0, .08, 7.0, "887964", .025)
        w = walls[2]
        for k in range(14):
            w.panel(2.1, 5.2+k*.3, 2.2, .15, "6f6558", .05)
    m.box(-47.0, -25.0, BASE, 5, 3.6, 3.1-BASE, SHADOW, c, top=False)


def skylight(m, w, f):
    """Low sloped glass between two trapezoidal concrete cheeks."""
    s, half, z = w.length*f, 4.4, 1.35
    for d in (-1, 1):
        a, b = s+d*half, s+d*(half+4.3)
        pts = [(a, 0), (b, 0), (b, 3.7), (a, 1.6)]
        front = [w.pt(q, h if h else BASE, 1.2) for q, h in pts]
        back = [w.pt(q, h if h else BASE, 0) for q, h in pts]
        if d < 0:
            front.reverse()
            back.reverse()
        m.quad(*front, BAND)
        for i in range(4):
            j = (i+1) % 4
            m.quad(back[i], back[j], front[j], front[i], BUFF)
    w.box(s, BASE, 2*half, 1.2, .55-BASE, BAND, .6)
    m.quad(w.pt(s-half, .55, 1.2), w.pt(s+half, .55, 1.2), w.pt(s+half, z+.4, .05), w.pt(s-half, z+.4, .05), SKY)
    if m.detail:
        for i in range(9):
            q = s-half+i*2*half/8
            m.beam(w.pt(q, .6, 1.2), w.pt(q, z+.45, .06), .06, WHITE, 4)


# ---- Glass galleries, garden court and low wings ---------------------------

def glazed(m, a, b, c, d, count):
    """A sloped glass roof. a-b is the low eave, d-c the high edge."""
    m.quad(a, b, c, d, SKY)
    if m.detail:
        for i in range(count+1):
            p, q = along(a, b, i/count), along(d, c, i/count)
            t = .1/hypot(b[0]-a[0], b[1]-a[1])
            u, v = (b[0]-a[0])*t, (b[1]-a[1])*t
            m.quad((p[0]-u, p[1]-v, p[2]+.08), (p[0]+u, p[1]+v, p[2]+.08),
                   (q[0]+u, q[1]+v, q[2]+.08), (q[0]-u, q[1]-v, q[2]+.08), WHITE)
    m.beam((*a[:2], a[2]+.03), (*b[:2], b[2]+.03), .14, WHITE, 4)
    m.beam((*d[:2], d[2]), (*c[:2], c[2]), .14, WHITE, 4)


def galleries(m):
    glazed(m, (-72.2, 6.3, 6.6), (-10.1, 6.3, 6.6), (-10.1, 8.68, 8.35), (-72.2, 8.68, 8.35), 31)
    m.quad((-72.2, 6.3, 5.4), (-10.1, 6.3, 5.4), (-10.1, 6.3, 6.6), (-72.2, 6.3, 6.6), PANE)
    m.quad((-72.2, 8.68, BASE), (-72.2, 6.3, BASE), (-72.2, 6.3, 6.6), (-72.2, 8.68, 8.35), PANE)
    # The triangular light over the junction of the halls and spine.
    glazed(m, (-19.2, 6.25, 6.7), (-13.2, -6.2, 6.7), (-10.15, -6.2, 8.3), (-10.15, 6.25, 8.3), 7)
    m.quad((-19.2, 6.25, 5.4), (-13.2, -6.2, 5.4), (-13.2, -6.2, 6.7), (-19.2, 6.25, 6.7), PANE)
    m.tri((-13.2, -6.2, 5.4), (-10.15, -6.2, 5.4), (-10.15, -6.2, 8.3), PANE)
    m.tri((-13.2, -6.2, 5.4), (-10.15, -6.2, 8.3), (-13.2, -6.2, 6.7), PANE)
    # North and west edges of the court.
    glazed(m, (7.6, 6.3, 6.6), (36.5, 6.3, 6.6), (36.5, 8.68, 8.35), (7.6, 8.68, 8.35), 14)
    w = m.wall((7.6, 6.3), (36.5, 6.3))
    court_wall(m, w, 6.6, 801)
    glazed(m, (13.6, -23.2, 4.95), (13.6, -5.6, 4.95), (7.62, -5.6, 8.35), (7.62, -23.2, 8.35), 9)
    w = m.wall((13.6, -23.2), (13.6, -5.6))
    court_wall(m, w, 4.95, 802)
    m.quad((13.6, -5.6, BASE), (7.6, -5.6, BASE), (7.6, -5.6, 8.35), (13.6, -5.6, 4.95), PANE)


def court_wall(m, w, top, seed):
    m.quad(w.pt(0, BASE), w.pt(w.length, BASE), w.pt(w.length, top), w.pt(0, top), PANE)
    n = round(w.length/2.2)
    for i in range(n):
        if noise(seed, i) < .25:
            w.panel((i+.5)*w.length/n, 1.7, w.length/n-.3, top-2.2, ROOM2, .05)
        if m.detail:
            w.panel(i*w.length/n, 1.3, .13, top-1.3, PALE, .08)


def court(m):
    m.box(25, -8.45, .2, 23, 29.6, 1.15, pavers("a99d8a"))
    m.box(10.55, .35, .2, 5.9, 11.9, 1.15, pavers("a99d8a"))
    # Irregular planted beds around a central walk.
    beds = [(18, .8, 3.0, 3.4), (17.5, -7.6, 2.5, 3.6), (18.2, -16.2, 2.8, 3.8),
            (30.8, 1.2, 3.8, 3.0), (31.8, -7.0, 2.7, 3.4), (30.8, -15.8, 3.3, 4.0)]
    for i, (x, y, a, b) in enumerate(beds):
        n = 14 if m.detail else 6
        ring = [(x+a*cos(tau*k/n)*(1+.13*sin(3*tau*k/n+i)), y+b*sin(tau*k/n)) for k in range(n)]
        m.prism(ring, 1.3, 1.65, BUFF, cap="6f8a52")
        if m.detail:
            for k in range(2):
                q = pi*k+i
                shrub(m, x+a*.55*cos(q), y+b*.6*sin(q), 1.6, .55+.2*noise(i, k), "5f8150", 6)
        m.tree(x, y, 1.6, 4.4+1.5*noise(i, 44))


def low_wings(m):
    # The southern range hovers above a recessed arcade facing the Yard.
    m.prism([(7.6, -42.6), (51.5, -42.6), (51.5, -23.2), (7.6, -23.2)], BASE, 5.3, SHADOW, cap=False)
    m.prism([(7.6, -46.2), (54.7, -46.2), (54.7, -23.2), (7.6, -23.2)], 5.2, 9.25, DARK, cap=ROOF, bottom=True)
    w = m.wall((7.6, -42.6), (51.5, -42.6))
    arcade(m, w, 811)
    arcade(m, m.wall((51.5, -42.6), (51.5, -23.2)), 812)
    for i in range(9):
        m.box(10.2+i*5.45, -45.6, BASE, .6, .8, 5.2-BASE, BAND, top=False)
    for i in range(4):
        m.box(54.1, -40+i*5.4, BASE, .8, .6, 5.2-BASE, BAND, top=False)
    south = m.wall((7.6, -46.2), (54.7, -46.2))
    side = m.wall((54.7, -46.2), (54.7, -23.2))
    inner = m.wall((36.5, -23.2), (13.6, -23.2))
    for j, w in enumerate((south, side, inner)):
        band(w, 5.15, .95, .2)
        band(w, 8.75, .85, .2)
        bays(m, w, 6.1, 2.65, 820+j, "strip" if j != 1 else "mixed", .4, w.length-.4, pitch=1.64)
        if j == 0:
            fins(m, w, 6.0, 2.85, pitch=2.95)
        if j == 2:
            m.quad(w.pt(0, BASE), w.pt(w.length, BASE), w.pt(w.length, 5.2), w.pt(0, 5.2), PANE)
    # The north-lit monitor is a tall wedge on the otherwise flat roof.
    x0, x1, y0, y1, z0, z1 = 24.2, 29.8, -42.6, -34.2, 9.2, 16.5
    m.quad((x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1), DARK)
    m.tri((x1, y0, z0), (x1, y1, z0), (x1, y0, z1), DARK)
    m.tri((x0, y1, z0), (x0, y0, z0), (x0, y0, z1), DARK)
    m.quad((x1, y1, z0), (x0, y1, z0), (x0, y0, z1), (x1, y0, z1), glass("6e7f83"))
    if m.detail:
        for i in range(7):
            x = x0+(x1-x0)*i/6
            m.beam((x, y1, z0+.08), (x, y0, z1+.08), .06, WHITE, 4)
    # Four-storey Oxford Street wing.
    ring = [(36.5, -23.2), (54.7, -23.2), (54.7, 9.1), (36.5, 9.1)]
    m.prism(ring, BASE, 17.1, DARK, cap=ROOF)
    for j, w in enumerate((m.wall((54.7, -23.2), (54.7, 9.1)), m.wall((36.5, 6.3), (36.5, -23.2)),
                           m.wall((36.5, -23.2), (54.7, -23.2)))):
        for f in range(4):
            z = 1.5+f*FLOOR
            if j == 2 and f < 2:
                continue
            band(w, z-.1, .85)
            bays(m, w, z+.75, FLOOR-.95, 850+10*j+f, "strip" if j < 2 else "mixed", .4, w.length-.4)
        w.box(w.length/2, 16.75, w.length+.2, .4, .9, BAND, -.05)
    m.box(56, 4.1, BASE, 2.4, 16.4, 4.8-BASE, DARK, top="9ba39e")
    w = m.wall((57.2, -4.1), (57.2, 12.3))
    bays(m, w, .2, 3.7, 890, "strip", .4, w.length-.4, pitch=2)
    band(w, 4.1, .7, .2)
    if m.detail:
        for x, y in ((45, -4.5), (45.3, -14), (45, 1.8), (45.4, -19)):
            m.box(x, y, 17.1, 2.6, 1.4, .8, "bcbdb7")
        m.box(48, -24.2, 9.25, 6.2, 1.4, 1.0, "98a29f")
        for i in range(5):
            m.light(11+i*9.6, -44.6, 4.7, 6, "ffcf93")


def arcade(m, w, seed):
    n = round(w.length/2.7)
    for i in range(n):
        w.panel((i+.5)*w.length/n, 0, w.length/n-.2, 4.7, ROOM2 if noise(seed, i) < .3 else PANE, .06)


# ---- West entrance and the 2004 glass addition ------------------------------

def west(m):
    a, b, y0, y1 = -68.7, -57.2, 8.9, 27.5
    ring = [(a, y0), (b, y0), (b, y1), (a, y1)]
    m.prism(ring, BASE, 8.3, DARK, cap=False)
    m.prism(ring, 8.3, 17.0, FROST, cap=ROOF)
    for i, w in enumerate((m.wall(ring[0], ring[1]), m.wall(ring[2], ring[3]), m.wall(ring[3], ring[0]))):
        band(w, 7.3, 1.1, .22)
        w.box(w.length/2, 16.85, w.length+.1, .25, .3, WHITE, 0)
        w.panel(w.length/2, 12.6, w.length, .2, WHITE, .09)
        n = round(w.length/1.6)
        for k in range(1, n) if m.detail else ():
            w.panel(w.length*k/n, 8.4, .07, 8.4, "dce9e5", .06)
        for k in range(max(1, int(w.length/3.6))):
            for f in range(2):
                hot = noise(i, k, f, 71) < .45
                w.panel(2+k*3.6, 8.9+f*4.1, .75, 3.2, ROOM2 if hot else PANE, .1)
        w.panel(w.length/2, 2.2, w.length-.8, 2.8, PANE, .06)
        w.panel(w.length*.3, 2.3, 2.2, 2.6, ROOM2, .1)
    # Stair pavilion: dark lower walls and a clear glazed upper landing.
    ring = [(-74.8, 11.5), (-68.7, 11.5), (-68.7, 16), (-74.8, 16)]
    m.prism(ring, BASE, 10.6, DARK, cap=False)
    m.prism(ring, 10.6, 16.5, glass("91aaab"), cap="d8dcd7")
    for i, w in enumerate((m.wall(ring[0], ring[1]), m.wall(ring[2], ring[3]), m.wall(ring[3], ring[0]))):
        w.box(w.length/2, 16.2, w.length+.1, .25, .35, WHITE, 0)
        w.box(w.length/2, 10.4, w.length+.1, .25, 1.0, PALE, 0)
        w.panel(w.length*.35, 11.7, 1.3, 4.1, ROOM, .05)
        if m.detail:
            for k in range(1, 5):
                w.panel(w.length*k/5, 11.4, .1, 4.8, PALE, .08)
            w.panel(w.length/2, 14.2, w.length, .1, PALE, .085)
    # Covered west doors.
    m.box(-73.4, 8.75, BASE, 2.5, 5.2, 4.5-BASE, SHADOW, top=False)
    m.box(-71.75, 8.75, 4.4, 6.3, 5.6, 1.1, BAND)
    m.box(-70.4, 8.9, 4.4, 3.2, 5.2, 1.1, BAND)
    w = m.wall((-74.65, 11.35), (-74.65, 6.15))
    w.panel(2.6, .4, 3.6, 3.2, ROOM2, .05)
    if m.detail:
        w.panel(2.6, .4, .1, 3.2, "7d3630", .09)
        m.light(-75.3, 8.75, 4, 6, "ffb978")


def build(m):
    halls(m)
    spine(m)
    bar(m)
    cooling(m)
    galleries(m)
    court(m)
    low_wings(m)
    west(m)
