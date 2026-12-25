"""Lloyd's building, 1 Lime Street. A stepped core inside six pinwheel service towers."""
from math import cos, sin, pi, tau
from art import (ashlar, clear_glass, glass, metal, rectangle, standing_seam,
                 warm, washed)

W, D = 22.75, 33.5          # half of the published 45.5 x 67 m block
BASE, STOREY = 5, 4.5       # estimated levels
LOW, MID, HIGH = 32, 45.5, 59
NAVE = 5.4                  # half of one 10.8 m bay

PLACE = dict(
    name="Lloyd's Building", at=[-0.0824428, 51.5130201], angle=-22.4,
    group="attraction", view=[0, 0, 41, 17.75, 61, 52], detail=110,
    replace=[[(-W-1.2, -D-1), (W+1.2, -D-1), (W+1.2, D+1), (-W-1.2, D+1)],
             [(7, D+1), (24.6, D+1), (24.6, 55), (16, 55), (16, 50), (7, 50)],
             [(W+1.2, -12), (33.8, -12), (33.8, 11), (W+1.2, 11)],
             [(-35.5, 9), (-W-1.2, 9), (-W-1.2, 22), (-35.5, 22)],
             [(-6, -46), (24.6, -46), (24.6, -D-1), (-6, -D-1)]],
    lot=dict(surface="plaza", ground=[
        (-46.4, 27.6), (-30.3, 37.1), (-16.5, 45), (6, 51.5), (15.5, 56.5),
        (25, 56.5), (31.5, 38), (34.3, 12), (34.3, -14), (26.2, -30), (26.2, -48.5),
        (-7, -47), (-22.5, -45), (-25.5, -34.8), (-25.5, 7), (-37, 7), (-45, 24.6)]))

CONCRETE = "a79f90"
SHADE = "857e73"
STEEL = metal("959b9c")
DUCT = metal("868c8d")
DARK = metal("45484a")
CLAD = standing_seam("bdbbb0")
PANE = glass("48565b")
SPARKLE = glass("78878a")
LOBBY = glass("38434a")
WHITE = metal("dde1df")
CRANE = metal("1d78c6")
UNDER = warm("b9bd83")
ROOM = warm("e8cf9b")
STONE = ashlar("d8ccb4")
TRIM = ashlar("eae0ca")
HOLLOW = "9c9282"


def occupied(wall, floor, bay):
    return (wall*7 + floor*11 + bay*5 + floor*bay*3 + wall*bay) % 19 < 2


def office(m, face, seed, start, stop, low, high):
    """One elevation between two distances. Four panes to a storey."""
    s, w = (start+stop)/2, stop-start
    count = round(w/1.8)
    for f in range(round((high-low)/STOREY)):
        z = low+f*STOREY
        if m.detail:
            face.box(s, z, w, .9, .95, CONCRETE, .2)
        else:
            face.panel(s, z, w, .95, CONCRETE, .65)
            m.quad(face.pt(start, z+.95, .65), face.pt(stop, z+.95, .65),
                   face.pt(stop, z+.95), face.pt(start, z+.95), CONCRETE)
        if m.detail:
            for k in (0, 3):
                face.panel(s, z+1.02+k*.86, w, .72, SPARKLE, .07)
            for k in range(1, 4):
                face.panel(s, z+.93+k*.86, w, .1, DARK, .12)
        for b in range(count):
            u = start+(b+.5)*w/count
            if occupied(seed, f+round(low), b):
                face.panel(u, z+1.02, w/count-.3, 3.2, ROOM, .16)
            if m.detail and b:
                face.panel(start+b*w/count, z+.95, .13, 3.55, STEEL, .26)


def lattice(m, face, start, stop, low, high):
    """The white space frame over the atrium glass."""
    n = round((stop-start)/(2.7 if m.detail else 5.4))
    rows = max(1, round((high-low)/(4.5 if m.detail else 9)))
    dz = (high-low)/rows
    for i in range(n+1):
        s = start+(stop-start)*i/n
        m.wire(face.pt(s, low, .45), face.pt(s, high, .45), .17, WHITE)
    for j in range(rows+1):
        z = low+j*dz
        m.wire(face.pt(start, z, .45), face.pt(stop, z, .45), .2, WHITE)
        if j < rows and m.detail:
            for i in range(n):
                a, b = (start+(stop-start)*(i+k)/n for k in (0, 1))
                if (i+j) % 2:
                    a, b = b, a
                m.wire(face.pt(a, z, .45), face.pt(b, z+dz, .45), .08, WHITE)


def core(m):
    m.box(0, 0, 0, 2*W-3, 2*D-3, BASE, LOBBY, top=False, bottom=False)
    zones = [
        (BASE, LOW, [(-W, -D), (W, -D), (W, D), (-W, D)]),
        (LOW, MID, [(-W, -10.8), (NAVE, -10.8), (NAVE, -D), (W, -D), (W, D), (-W, D)]),
        (MID, HIGH, [(-W, 0), (-NAVE, 0), (-NAVE, -10.8), (W, -10.8), (W, D), (-W, D)])]
    for i, (low, high, ring) in enumerate(zones):
        m.prism(ring, low, high, PANE, SHADE, bottom=i == 0)
        for j, face in enumerate(m.walls(ring)):
            start = 0
            if i == 1 and j == 0:
                lattice(m, face, W-NAVE, W+NAVE, low, high)
                office(m, face, j+3*i, 0, W-NAVE, low, high)
                continue
            if i == 2 and j == 1:
                lattice(m, face, 0, face.length, low, high)
                continue
            if i == 2 and j == 2:
                start = 2*NAVE
                lattice(m, face, 0, start, low, high)
            office(m, face, j+3*i, start, face.length, low, high)
        for a, b in zip(ring, ring[1:]+ring[:1]):
            m.wire((*a, high+1.1), (*b, high+1.1), .06, STEEL)
    # Structural piers stand clear of the glass, 10.8 m apart along the block.
    spots = [(x, 10.8*k) for x in (-23.7, 23.7) for k in range(-3, 4)]
    spots += [(x, y) for x in (-NAVE, NAVE) for y in (-34.4, 34.4)]
    for x, y in spots:
        if x < 0:
            top = HIGH if y >= 0 else MID if y > -11 and x < -6 else LOW
        else:
            top = HIGH if y > -11 else MID
        m.column(x, y, 0, .62, top+.4, CONCRETE, 8 if m.detail else 4)
        if m.detail:
            for f in range(round((top-BASE)/STOREY)):
                m.box(x, y, BASE+.15+f*STOREY, 1.65, 1.65, .7, CONCRETE)


def atrium(m):
    spring, n = 63.5, 10 if m.detail else 6
    south, north = -10.8, 27
    m.box(0, (south+north)/2, HIGH, 2*NAVE, north-south, spring-HIGH, LOBBY, top=False, bottom=False)
    arc = [(-NAVE*cos(pi*i/n), spring+NAVE*sin(pi*i/n)) for i in range(n+1)]
    vault = glass("71858c")
    for (a, z), (b, h) in zip(arc, arc[1:]):
        m.quad((a, south, z), (b, south, h), (b, north, h), (a, north, z), vault)
        for y, flip in ((south, 0), (north, 1)):
            p, q = (b, a) if flip else (a, b)
            zp, zq = (h, z) if flip else (z, h)
            m.tri((0, y, spring), (q, y, zq), (p, y, zp), LOBBY)
        if m.detail:
            m.wire((0, south-.3, spring), (a, south-.3, z), .11, WHITE)
    ribs = 14 if m.detail else 4
    for k in range(ribs+1):
        y = south+(north-south)*k/ribs
        for (a, z), (b, h) in zip(arc, arc[1:]):
            m.wire((a*1.05, y, z+.3), (b*1.05, y, h+.3), .16, WHITE)
    for a, z in arc[::1 if m.detail else 3]:
        m.wire((a*1.05, south, z+.3), (a*1.05, north, z+.3), .1, WHITE)
    for face in m.walls([(-NAVE, south), (NAVE, south), (NAVE, north), (-NAVE, north)]):
        lattice(m, face, 0, face.length, HIGH, spring)
    # Recirculation main beside the vault.
    m.rail([(-8.2, -3, 62), (-8.2, 23, 62), (-10.5, 26, 61), (-10.5, 28, HIGH)],
           .95, DUCT, 8 if m.detail else 5)
    for x in (-14, 12):
        m.box(x, 27, HIGH, 8, 5, 2.4, CLAD)


def stair(m, x, y, sign, count, length=6.4, r=2.7):
    """Folded steel flights with a rounded landing, open between storeys."""
    n = 8 if m.detail else 3
    end = y+sign*length
    arc = [(x+sign*r*cos(pi*i/n), end+sign*r*sin(pi*i/n)) for i in range(n+1)]
    m.box(x, y+sign*length/2, 0, 1.4, length, 6.5+4.5*(count-1), SHADE, top=False, bottom=False)
    m.column(x, end, 0, .6, 6.5+4.5*(count-1), CONCRETE, 6, cap=False)
    for k in range(count):
        z = 6.5+4.5*k
        top = z+2.75
        for a, b in zip(arc, arc[1:]):
            m.quad((*a, z), (*b, z), (*b, top), (*a, top), STEEL)
        m.cap(arc, top, STEEL)
        if m.detail:
            m.cap(arc[::-1], z, UNDER)
        # The flight falls half a storey on its way back to the lobby.
        a, b = arc[0], arc[-1]
        c, d = (b[0], y), (a[0], y)
        s = 1.35
        m.quad((*b, z), (*c, z-s), (*c, top-s), (*b, top), STEEL)
        m.quad((*d, z-s), (*a, z), (*a, top), (*d, top-s), STEEL)
        m.quad((*a, top), (*b, top), (*c, top-s), (*d, top-s), STEEL)
        if m.detail:
            m.quad((*c, z-s), (*d, z-s), (*d, top-s), (*c, top-s), STEEL)
            m.quad((*a, z), (*d, z-s), (*c, z-s), (*b, z), UNDER)


def cabins(m, x, y, w, d, count, look, base=8.4):
    """Prefabricated steel rooms with round windows, held in a slim frame."""
    if m.detail:
        for sx in (-1, 1):
            for sy in (-1, 1):
                m.box(x+sx*w*.42, y+sy*d*.42, 0, .5, .5, base+4.5*count, CONCRETE, bottom=False)
    else:
        m.box(x, y, 0, w*.7, d*.7, base+4.5*count, SHADE, bottom=False)
    ring = rectangle(x, y, w, d)
    for k in range(count):
        z = base+4.5*k
        m.box(x, y, z, w, d, 3.2, STEEL, bottom=m.detail)
        if m.detail:
            for side in look:
                face = m.wall(ring[side], ring[(side+1) % 4])
                c = [face.pt(face.length*.5+.72*cos(tau*i/8), z+1.75+.72*sin(tau*i/8), .05)
                     for i in range(8)]
                tint = ROOM if (k*5+side*3+count) % 7 == 0 else DARK
                for i in range(1, 7):
                    m.tri(c[0], c[i], c[i+1], tint)


def crane(m, x, y, z, turn, reach=12, height=7.1):
    c, s = cos(turn), sin(turn)

    def p(u, h, v=0):
        return (x+u*c-v*s, y+u*s+v*c, z+h)
    if m.detail:
        m.column(x, y, z, 1.7, .5, DARK, 8)
    m.box(x, y, z, 1.5, 1.5, height-1.7, CRANE, turn, bottom=False)
    lo, hi = height-1.9, height-.15
    if m.detail:
        for v in (-.5, .5):
            m.beam(p(-4.6, lo, v), p(reach, lo, v), .13, CRANE, 4)
        m.beam(p(-4.6, hi), p(reach-1.7, hi), .15, CRANE, 4)
        steps = 10
        for i in range(steps):
            a, b = (-4.6+(reach+4.6)*(i+q)/steps for q in (0, .5))
            e = -4.6+(reach+4.6)*(i+1)/steps
            for v in (-.5, .5):
                m.wire(p(a, lo, v), p(b, hi), .08, CRANE)
                m.wire(p(b, hi), p(e, lo, v), .08, CRANE)
    else:
        m.beam(p(-4.6, lo), p(reach, lo), .35, CRANE, 3)
        m.beam(p(-4.6, hi), p(reach-1.7, hi), .15, CRANE, 3)
    m.box(*p(-4, lo-1.1), 1.3, 1.3, 1.4, CRANE, turn)


def plant(m, x, y, w, d, top, turn):
    """Three clad air-handling floors on a braced concrete table."""
    low = top-17.7
    m.box(x, y, low, w+.4, d+.4, 1.2, CONCRETE)
    for k in range(3):
        m.box(x, y, low+1.2+5.5*k, w, d, 5.3, CLAD, bottom=False)
        if m.detail:
            m.box(x, y, low+6.5+5.5*k, w-.3, d-.3, .2, DARK, top=False, bottom=False)
    for sx in (-1, 1):
        for sy in (-1, 1):
            a = (x+sx*w*.3, y+sy*d*.3)
            m.column(*a, 0, .5, low, CONCRETE, 6 if m.detail else 4, cap=False)
            if m.detail:
                m.beam((*a, low-5.5), (x+sx*w*.48, y+sy*d*.48, low), .32, CONCRETE, 4)
    if m.detail:
        ring = rectangle(x, y, w+.2, d+.2)
        for a, b in zip(ring, ring[1:]+ring[:1]):
            m.wire((*a, top+1.1), (*b, top+1.1), .06, STEEL)
    crane(m, x, y, top, turn)


def lifts(m, x, y, w, d, top, look, seed):
    """Lobby stack. Glass cars run on rails outside it."""
    m.box(x, y, 0, w, d, top, DARK, top=False, bottom=False)
    ring = rectangle(x, y, w, d)
    for side in look:
        face = m.wall(ring[side], ring[(side+1) % 4])
        bay = face.length/4
        for i in range(5):
            if m.detail:
                m.beam(face.pt(i*bay, 1, .5), face.pt(i*bay, top, .5), .17, STEEL, 4)
            else:
                face.panel(i*bay, 1, .34, top-1, STEEL, .5)
        for f in range(1, int(top/STOREY)):
            if m.detail:
                face.panel(face.length/2, .5+f*STOREY, face.length, .5, CONCRETE, .08)
        for i in range(4):
            z = 9+((seed*5+side*3+(0, 4, 1, 6)[i]) % 9)*(top-18)/9
            if not m.detail:
                face.panel((i+.5)*bay, z, bay*.74, 2.7, warm("b9cfc4"), 1.7)
            else:
                face.box((i+.5)*bay, z, bay*.74, 1.4, 2.7, warm("b9cfc4"), 1)
                face.box((i+.5)*bay, z-.4, bay*.8, 1.5, .4, DARK, 1)


def riser(m, x, y, foot, top, dx, dy, r=.85, inlet=None):
    """Large air duct with a turned shoulder at the plant floor."""
    n = 9 if m.detail else 4
    path = [(x, y, foot), (x, y, top-1.5), (x+dx*.25, y+dy*.25, top-.45), (x+dx, y+dy, top)]
    if inlet:
        path = [(x+inlet[0], y+inlet[1], foot-1.4), (x+inlet[0]*.25, y+inlet[1]*.25, foot-1)] + path
    m.rail(path, r, DUCT, n)
    if m.detail:
        for z in range(int(foot)+6, int(top)-2, 9):
            m.column(x, y, z, r+.07, .22, STEEL, 8)


def spiral(m, x, y, low, high):
    m.column(x, y, low, .13, high-low+1, STEEL, 4)
    n = round((high-low)*1.5)
    path = [(x+1.05*cos(i*tau/7), y+1.05*sin(i*tau/7), low+(high-low)*i/n) for i in range(n+1)]
    for a, b in zip(path, path[1:]):
        m.wire(a, b, .15, DARK)


def towers(m):
    # 1. Leadenhall and Lime Street corner, the tallest.
    lifts(m, 12.8, 41.2, 8, 7.4, 70, (3,), 1)
    plant(m, 12.8, 42, 10, 10.4, 88, 2.7)
    cabins(m, 21.6, 40, 5.2, 4.4, 11, (1,), 12)
    stair(m, 20.8, 43.4, 1, 14, 8.8)
    for x, top, foot in ((14.9, 86, 13), (12.4, 80.6, 27)):
        riser(m, x, 48.6, foot, top, 0, -1.6, inlet=(0, -8))
    for y in (43, 44.6):
        riser(m, 24.9, y, 12, 64, -2.4, 0, .5, (-2, 0))
    # 2. Lime Street.
    lifts(m, 28.8, -7, 7, 7, 59, (1,), 2)
    plant(m, 29.2, -7, 9.2, 10, 77, 1.2)
    cabins(m, 26.4, .7, 3.2, 4.6, 11, (0,))
    stair(m, 30.9, -1.6, 1, 12, 7)
    for x, top, foot in ((29.2, 75, 12), (31.7, 69.6, 16)):
        riser(m, x, -12.9, foot, top, 0, 1.6, inlet=(-6, 0))
    # 3. Lime Street and Leadenhall Place.
    lifts(m, 13, -40, 8.4, 7.4, 46, (0, 3), 3)
    plant(m, 13, -40.4, 10, 10.4, 63.5, .4)
    cabins(m, 21.4, -37.2, 5, 4.2, 8, (1,))
    stair(m, 21.6, -39.6, -1, 9, 5.4)
    for y, top, foot in ((-42, 61.5, 9), (-39.6, 56, 13)):
        riser(m, 18.95, y, foot, top, -1.4, 0, .75)
    # 5. Behind the old stone front.
    lifts(m, -29.4, 14.4, 8, 8, 64, (2, 3), 5)
    plant(m, -29.8, 14.4, 10, 10.4, 82, 3.5)
    cabins(m, -26.3, 23, 3.8, 5.2, 12, (2,))
    stair(m, -32, 19.6, 1, 13, 3.6, 2.4)
    for x, top, foot in ((-32.7, 80, 10), (-30.2, 74.6, 14)):
        riser(m, x, 8.3, foot, top, 0, 1.6)
    # 4 and 6. Escape stairs with their own concrete stalks and cranes.
    stair(m, -18, -35.6, -1, 7, 5.4)
    stair(m, -12.4, 35.4, 1, 13, 5.4)
    for x, y, top, turn in ((-14.4, -36.2, 41, .5), (-8.6, 36, 66.5, 2.2)):
        m.box(x, y, 0, 2.2, 2.4, top, CONCRETE, bottom=False)
        crane(m, x, y, top, turn, 9, 5.4)
    for x, y, z, turn in ((-19, 4, HIGH, 2), (-19, -8, MID, 2.8), (-18, -26, LOW, 2.8)):
        crane(m, x, y, z, turn, 6, 4.6)
    if m.detail:
        for x, y, low, high in ((19, 47.2, 68, 88), (30.5, -.9, 57, 77), (19.2, -45.2, 45, 63.5)):
            spiral(m, x, y, low, high)
    # Stacked meeting rooms above the vehicle lifts.
    for x in (-5.4, 1.4, 6.2):
        for y in (-44.6, -36):
            m.box(x, y, 0, .8, .8, 35.5, CONCRETE, bottom=False)
    for k in range(6):
        z = 7.4+4.6*k
        m.box(.4, -40.2, z, 12.4, 9.4, .8, CONCRETE)
        m.box(.4, -40.2, z+.8, 11.2, 8.8, 3.3, DARK, bottom=False)
        if m.detail:
            face = m.wall((-5.2, -44.6), (6, -44.6))
            for u in (2.2, 3.9, 7.6, 9.3):
                c = [face.pt(u+.6*cos(tau*i/8), z+2.5+.6*sin(tau*i/8), .08) for i in range(8)]
                for i in range(1, 7):
                    m.tri(c[0], c[i], c[i+1], ROOM if (k*3+int(u)) % 7 == 1 else STEEL)
    m.box(.4, -40.2, 35, 12.4, 9.4, .7, CONCRETE)


def branches(m):
    """Air mains cross the glass at each gallery and feed the risers."""
    n = 6 if m.detail else 3
    for f in range(1, 12):
        z = BASE+f*STOREY-.45
        m.beam((-8, 35.6, z), (10, 35.6, z), .45, DUCT, n)
        if m.detail:
            m.beam((-20, 34.7, z), (-14, 34.7, z), .3, DUCT, 5)
            m.beam((24.8, 8.5, z), (24.8, 30, z), .36, DUCT, 5)
            m.beam((10, 35.6, z), (12.4, 37.8, z+.6), .45, DUCT, 5)
        if z < LOW:
            m.beam((-24.9, -31, z), (-24.9, 6, z), .36, DUCT, n)
            m.beam((24.8, -31, z), (24.8, -14, z), .36, DUCT, n)
    if m.detail:
        # Cross braces sit in the bays next to the lift towers.
        for f in range(0, 12, 2):
            z = BASE+f*STOREY
            m.beam((-24.5, 22, z), (-24.5, 31.5, z+2*STOREY), .2, CONCRETE, 4)
            m.beam((8, 35, z), (-5, 35, z+2*STOREY), .2, CONCRETE, 4)


def front(m):
    """The retained 1920s street front, without its sculpture or inscriptions."""
    a, b = (-30.1, 36.2), (-45.5, 27.2)
    face = m.wall(a, b)
    s = face.length/2
    face.box(s, 0, face.length, 1.9, 15.2, STONE, -.95)
    face.box(s, 0, face.length+.2, 2.3, 1.5, TRIM, -.9)
    for z, h, out in ((11.4, .45, 2.4), (15.2, .8, 2.9)):
        face.box(s, z, face.length+(.7 if z > 12 else .2), out, h, TRIM, -.95)
    peak, half = 19.6, face.length/2+.35
    for out, flip in ((.45, 1), (-2.3, -1)):
        tri = [face.pt(s-half*flip, 16, out), face.pt(s+half*flip, 16, out), face.pt(s, peak, out)]
        m.tri(*tri, STONE)
    for e in (-1, 1):
        q = [face.pt(s+e*half, 16, .45), face.pt(s+e*half, 16, -2.3),
             face.pt(s, peak, -2.3), face.pt(s, peak, .45)]
        m.quad(*(q if e > 0 else q[::-1]), TRIM)
        if m.detail:
            m.beam(face.pt(s+e*half, 16.1, .6), face.pt(s, peak, .6), .28, TRIM, 4)
    face.arch(s, 1.2, 7.8, 10, TRIM, .05, 12 if m.detail else 6)
    face.arch(s, 1.2, 6.7, 9.35, HOLLOW, .1, 12 if m.detail else 6)
    face.panel(s, 1.2, 3, 5.2, DARK, .16)
    for u in (-6.7, 6.7):
        for z, h in ((2.4, 3.6), (7.4, 2.9)):
            face.panel(s+u, z, 2.1, h, DARK, .06)
            if m.detail:
                face.box(s+u, z-.35, 2.8, .7, .3, TRIM, .2)
                face.box(s+u, z+h, 2.7, .5, .35, TRIM, .12)
    for i in range(5):
        face.panel(s+(i-2)*3.35, 12.6, 1.4, 1.6, DARK, .06)
    if m.detail:
        face.box(s, 6.5, 4.6, .6, .5, TRIM, .3)
        m.light(*face.xy(s, 1.6), 4, 7, "ffd9a0")


def entrance(m):
    # Barrel canopy towards Lime Street, with a pair of tall flagpoles.
    n = 8 if m.detail else 4
    y, r, z = 33.5, 3.1, 5.2
    arc = [(y-r*cos(pi*i/n), z+r*.8*sin(pi*i/n)) for i in range(n+1)]
    for (a, h), (b, k) in zip(arc, arc[1:]):
        m.quad((24.6, a, h), (30.4, a, h), (30.4, b, k), (24.6, b, k), clear_glass("a9c4c8"))
    for i in range(5 if m.detail else 3):
        x = 24.6+5.8*i/(4 if m.detail else 2)
        for (a, h), (b, k) in zip(arc, arc[1:]):
            m.wire((x, a, h), (x, b, k), .11, WHITE)
    for e in (y-r, y+r):
        m.beam((24, e, z), (30.4, e, z), .16, WHITE, 4)
    m.beam((23.5, y, 9), (30.6, y, 8.1), .25, WHITE, 4)
    m.light(27.5, y, 4.4, 8, "ffe0ae")
    for q, h in ((29.8, 25), (27.9, 24)):
        m.beam((30.6, q, 0), (30.6, q, h), .17, STEEL, 6 if m.detail else 3, .09)
        m.quad((30.6, q, h-2.2), (32.9, q-.6, h-2.5), (32.9, q-.6, h-.8), (30.6, q, h-.4), "315b91")
        m.quad((30.6, q, h-.4), (32.9, q-.6, h-.8), (32.9, q-.6, h-2.5), (30.6, q, h-2.2), "315b91")
    if m.detail:
        for k in range(6):
            m.box(27.6-k*.5, y, k*.18, 2.2, 5, .18, SHADE, bottom=False)
        for path in ([(8, 51.4), (16, 55.2)], [(-7, 46.8), (7, 50.8)],
                     [(33.8, 12), (31, 28)], [(-24.9, -33), (-24.9, 7)],
                     [(25.7, -46), (25.7, -16)]):
            (a, b), (c, d) = path
            for h in (.5, 1.05):
                m.wire((a, b, h), (c, d, h), .045, STEEL)
            for i in range(7):
                x, w = a+(c-a)*i/6, b+(d-b)*i/6
                m.wire((x, w, 0), (x, w, 1.1), .05, STEEL)


def build(m):
    core(m)
    atrium(m)
    towers(m)
    branches(m)
    front(m)
    entrance(m)
    # Cool floodlighting rises between the drums and the pipework.
    for x, y in ((22, 50), (13, 50), (-12, 44), (33, 5), (22, -46), (-18, -42), (-34, 27)):
        m.light(x, y, 9, 9, "dfe3a0")
