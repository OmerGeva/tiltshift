"""Rainier Square Tower, Seattle. A square glass shaft that sweeps out over Fifth Avenue."""
from art import ashlar, edges, glass, metal, pavers, turf, warm

# +X runs up Union Street from Fourth to Fifth Avenue. +Y faces Union Street.
W, E, S, N = -18.35, 18.35, -18.35, 18.4      # the shaft
BASE_E, BASE_S = 57.0, -24.5                  # its reach at street level
POD_S, POD_TOP = -35.2, 14.3
STEP, PITCH, SLOPE = 20.55, 4.22, 1.72        # first facet, floor height, rise of its tilted part
CUFF, DECK, TOP = 249.4, 253.5, 259.0
BEND = 164.0                                  # shaft is square above this height

PLACE = dict(name="Rainier Square Tower", at=[-122.33520938, 47.60914104], angle=31.5,
             group="building", view=[12, -4, 112, 16.55, 60, 196], detail=70,
             anchor=[0, 0, 262],
             replace=[[(W, POD_S), (BASE_E, POD_S), (BASE_E, N), (-5.35, N), (W, 11.4)]],
             lot=dict(ground=[-19.4, -35.6, 58.1, 19.5], surface="plaza"))

# East edge of successive facets, metres from the shaft's axis.
SWEEP = [57.0, 54.35, 51.8, 49.5, 47.28, 45.26, 43.34, 41.53, 39.83, 38.2, 36.64, 35.3,
         33.99, 32.76, 31.5, 30.35, 29.3, 28.3, 27.32, 26.42, 25.58, 24.78, 24.0, 23.3,
         22.65, 22.05, 21.55, 21.1, 20.7, 20.3, 19.9, 19.45, 19.0, 18.65, E]

BLUE, TILT = glass("7da8bd"), glass("9cc2d1")
SCOOP = glass("8fbccb")
SHADES = [glass("90b7c8"), glass("6c98af"), glass("86b2c3")]
ROOM = [warm("6c9db8"), warm("7aa6ba")]
SEAM, PALE = "557f95", "dfe6e8"
ALLOY = metal("c3ced3")
DARK = glass("3f5560")
STONE = ashlar("b9b4a9")
STEEL = metal("8b999f")


def chance(*n):
    """A stable pseudo-random value from floor, bay and facade."""
    v = 2166136261
    for i in n:
        v = ((v ^ (i+37))*16777619) & 0xffffffff
        v ^= v >> 13
    return (v*2654435761 & 0xffffffff)/2**32


def mix(a, b, t):
    return a+(b-a)*t


def south(z):
    return mix(BASE_S, S, min(1, z/BEND))


def scoop(z):
    """Setbacks of the hollowed corner along Union Street and Fourth Avenue."""
    t = max(0, 1-z/80)
    k = 1-(1-t)**2
    return 13*k, 7*k


def levels():
    """Every horizontal edge in the skin with its east limit."""
    rows = [(0, BASE_E), (4.9, BASE_E), (POD_TOP, BASE_E)]
    for i, x in enumerate(SWEEP[:-1]):
        rows += [(STEP+i*PITCH, x), (STEP+i*PITCH+SLOPE, SWEEP[i+1])]
    return rows+[(CUFF, E)]


def storeys():
    """Bottom, top and east glass line for each glazed floor."""
    out = [(POD_TOP+.3, STEP, BASE_E)]
    out += [(STEP+i*PITCH+SLOPE, STEP+(i+1)*PITCH, SWEEP[i+1]) for i in range(34)]
    z = STEP+34*PITCH
    n = 21
    h = (CUFF-z)/n
    return out+[(z+i*h+.55, z+(i+1)*h, E) for i in range(n)]


def skin(m):
    rows = levels()
    for (a, xa), (b, xb) in zip(rows, rows[1:]):
        (ua, va), (ub, vb) = scoop(a), scoop(b)
        sa, sb = south(a), south(b)
        paint = DARK if b < 5 else BLUE
        m.quad((xa, N, a), (W+ua, N, a), (W+ub, N, b), (xb, N, b), paint)
        if ua:
            m.quad((W+ua, N, a), (W, N-va, a), (W, N-vb, b), (W+ub, N, b), DARK if b < 5 else SCOOP)
        m.quad((W, N-va, a), (W, sa, a), (W, sb, b), (W, N-vb, b), paint)
        if b > POD_TOP:
            m.quad((W, sa, a), (xa, sa, a), (xb, sb, b), (W, sb, b), BLUE)
        m.quad((xa, sa, a), (xa, N, a), (xb, N, b), (xb, sb, b), TILT if xa-xb > .1 else paint)
    # Pale line where the hollow corner peels away from the flat glass.
    cuts = [80, 66, 50, 34, 18, 0]
    for a, b in zip(cuts, cuts[1:]):
        m.beam((W+scoop(a)[0], N+.05, a), (W+scoop(b)[0], N+.05, b), .22, PALE, 4)


def sides(z, top, east):
    """The three upright faces of one floor, each walking anticlockwise."""
    ua, va = scoop(z)
    y = south(top)
    return (((W, y), (east, y)), ((east, N), (W+ua, N)), ((W, N-va), (W, y)))


def fin(m, wall, s, z, h, flip):
    """A two-foot folded aluminium panel, turned end for end on alternate floors."""
    if not m.detail:
        wall.panel(s, z, .72, h, PALE, .22)
        return
    lo, hi = (.62, .16) if flip else (.16, .62)
    side = .16 if flip else -.16
    a, d = wall.pt(s-.36, z, .03), wall.pt(s-.36, z+h, .03)
    b, c = wall.pt(s+.36, z, .03), wall.pt(s+.36, z+h, .03)
    r, q = wall.pt(s+side, z, lo), wall.pt(s+side, z+h, hi)
    m.quad(a, r, q, d, PALE)
    m.quad(r, b, c, q, "c9d5da")


def floors(m):
    bay = 3.05
    for k, (z, top, east) in enumerate(storeys()):
        upper = k > 34
        lower = z-.55 if upper else z-SLOPE
        for f, (a, b) in enumerate(sides(z, top, east)):
            w = m.wall(a, b)
            lean = .16 if f == 0 else 0
            if m.detail or k % 2:
                w.panel(w.length/2, top-.12, w.length, .2, SEAM, .05)
            for i in range(int((w.length-.6)/bay)):
                s, r = .3+bay*(i+.5), chance(k, i, f, 5)
                if r < .1:
                    w.panel(s, z+.12, bay-.35, top-z-.5, ROOM[i % 2], .07+lean)
                elif m.detail and r > .87:
                    w.panel(s, z+.05, bay-.2, top-z-.25, SHADES[int(r*997) % 3], .04+lean)
            gap = 5.4 if not upper else 6.1
            s = 1+gap*((k*3) % 7)/7
            i = 0
            while s < w.length-.7:
                if m.detail or (k+i) % 2 == 0:
                    fin(m, w, s+(chance(k, i, f)-.5)*1.1, lower, top-lower, (k+i) % 2)
                s += gap
                i += 1
        # The swept face. Tilted sills alternate with upright glass.
        w = m.wall((east, south(top)), (east, N))
        if m.detail and upper:
            w.panel(w.length/2, top-.12, w.length, .2, SEAM, .05)
        for i in range(int((w.length-.6)/bay)):
            s, r = .3+bay*(i+.5), chance(k, i, 3, 5)
            if r < .1:
                w.panel(s, z+.12, bay-.35, top-z-.3, ROOM[i % 2], .07)
            elif m.detail and r > .87:
                w.panel(s, z+.05, bay-.2, top-z-.15, SHADES[int(r*997) % 3], .04)
        if not k:
            continue
        s, i = 1.2+6.6*((k*3) % 7)/7, 0
        while s < w.length-.7:
            t = s+(chance(k, i, 3)-.5)*1.2
            if upper:
                if m.detail or (k+i) % 2 == 0:
                    fin(m, w, t, lower, top-lower, (k+i) % 2)
            else:
                run = SWEEP[k-1]-SWEEP[k]
                p, q = w.pt(t-.36, lower, run+.12), w.pt(t+.36, lower, run+.12)
                c, d = w.pt(t+.36, z+.05, .3), w.pt(t-.36, z+.05, .3)
                m.quad(p, q, c, d, PALE)
                if m.detail:
                    m.quad(d, c, w.pt(t+.36, top, .12), w.pt(t-.36, top, .12), "c9d5da")
            s += 6.6
            i += 1
    if m.detail:
        # Transoms in the plain corner glass.
        for i in range(17):
            z = POD_TOP+.2+i*3.85
            u, v = scoop(z)
            if u > .8:
                w = m.wall((W+u, N), (W, N-v))
                w.panel(w.length/2, z, w.length, .16, SEAM, .07)


def crown(m):
    """The solid cuff hides a roof full of plant."""
    o = .3
    outer = [(W-o, S-o), (E+o, S-o), (E+o, N+o), (W-o, N+o)]
    inner = [(W+.45, S+.45), (E-.45, S+.45), (E-.45, N-.45), (W+.45, N-.45)]
    m.sides(outer, CUFF, outer, TOP, "a9bac3")
    m.cap(outer, TOP, "e4e8e8", holes=[inner])
    m.sides(inner[::-1], DECK, inner[::-1], TOP, "b9c2c4")
    m.cap(inner, DECK, "dcdbd4")
    n = 26 if m.detail else 13
    for w in m.walls(outer):
        for i in range(n):
            w.panel(w.length*(i+.5)/n, CUFF+.15, .72, TOP-CUFF-.4, PALE, .12)

    def plant(x0, x1, y0, y1, top, paint, low=DECK):
        m.box((x0+x1)/2, (y0+y1)/2, low, x1-x0, y1-y0, top-low, paint, bottom=False)

    plant(-5.25, 5, -6.7, 6.8, 258.85, "e6e5df")
    plant(-8, -5.25, -6.7, 2.05, 257.2, "cfd2cf")
    plant(5, 7.75, -1.95, 6.8, 257.2, "cfd2cf")
    solar = glass("52646f")
    plant(-15.5, -.75, 12.55, 16.9, 257.7, solar, 257.45)
    plant(-15.5, -9.15, 7.55, 12.55, 257.7, solar, 257.45)
    # Two banks of cooling towers, a small chiller and their fans.
    for x0, x1, y0, y1 in ((-15, -12, -8.7, 4.3), (-11.75, 1.25, -14.2, -11.3)):
        plant(x0, x1, y0, y1, 258.3, ALLOY)
        for i in range(3):
            t = (i+.5)/3
            x, y = ((x0+x1)/2, mix(y0, y1, t)) if x1-x0 < 5 else (mix(x0, x1, t), (y0+y1)/2)
            m.column(x, y, 258.3, 1.25, .25, "49555b", 12 if m.detail else 6)
    plant(6.75, 11.15, -12.2, -9.2, 257.4, ALLOY)
    # Window-washing crane, folded along the east parapet.
    m.box(14, -2.4, 255.2, 3.2, 5, 2, STEEL)
    m.box(14, -2.4, DECK, 1.6, 1.6, 1.7, STEEL, bottom=False)
    m.box(14, -3, 257.3, 1.1, 15.6, 1.4, metal("a9b3b5"))
    if m.detail:
        for i in range(6):
            m.column(7.7+(i % 3)*1.25, -11.4+(i//3)*1.5, 257.4, .5, .15, "49555b", 8)
        for a, b in (((-7, 2), (-7, 11)), ((-7, 9), (-11.5, 6.3)), ((10.8, -13), (10.8, -17)),
                     ((5, -8.2), (-1, -9.6))):
            m.beam((*a, 255.2), (*b, 255.2), .62, metal("b7c0c2"), 6)
        for i in range(1, 6):
            m.box(-15.5+i*2.46, 14.72, 257.71, .09, 4.3, .05, "c5cdd0", bottom=False)
        for x, y in ((-15.2, 7.9), (-15.2, 16.6), (-1.1, 16.6), (-1.1, 12.9), (-9.5, 7.9)):
            m.box(x, y, DECK, .2, .2, 3.95, STEEL, top=False, bottom=False)


def street(m):
    """Shopfronts, glass canopies and the corner lobby."""
    faces = [((BASE_E, POD_S), (BASE_E, N)), ((BASE_E, N), (W+13, N)), ((W, N-7), (W, POD_S))]
    for f, (a, b) in enumerate(faces):
        w = m.wall(a, b)
        n = round(w.length/4.4)
        step = w.length/n
        for i in range(n):
            s = step*(i+.5)
            glow = chance(i, f, 81) < .45
            if glow or m.detail:
                w.panel(s, .5, step-.5, 3.7, warm("7d8480") if glow else glass("557380"), .06)
            if m.detail:
                w.box(step*i, 0, .3, .3, 4.9, STEEL, .08, top=False)
                w.panel(s, 9.4, step, .22, SEAM, .07)
                w.panel(step*i+.1, 5.2, .16, 8.9, SEAM, .07)
            if glow and i % 2:
                m.light(*w.xy(s, 1.6), 3.6, 5, "ffca8c")
        w.box(w.length/2, 4.75, w.length, 2.3, .16, glass("7e979f"), 1.2)
        w.box(w.length/2, 4.7, w.length, .14, .28, STEEL, 2.38)
    lobby = m.wall((W+13, N), (W, N-7))
    for i in range(5):
        s = lobby.length*(i+.5)/5
        lobby.panel(s, .2, 2.5, 4.4, warm("8b908a") if i in (1, 2, 4) else DARK, .1)
    lobby.box(lobby.length/2, 4.9, lobby.length, .5, .4, ALLOY, .3)
    m.light(*lobby.xy(7.4, 2), 4, 8, "ffd29b")


def garden(m):
    """Podium roof beside the tower, planted between two skylights."""
    ring = [(W, POD_S), (BASE_E, POD_S), (BASE_E, BASE_S), (W, BASE_S)]
    for i, (a, b) in enumerate(edges(ring)):
        if i == 2:
            continue
        paint = STONE if i == 0 else BLUE
        m.quad((*a, 0), (*b, 0), (*b, POD_TOP), (*a, POD_TOP), paint)
    m.cap([(W, POD_S), (BASE_E, POD_S), (BASE_E, south(POD_TOP)), (W, south(POD_TOP))],
          POD_TOP, pavers("c4bfb2"))
    for a, b in ((ring[0], ring[1]), (ring[1], ring[2]), (ring[3], ring[0])):
        w = m.wall(a, b)
        w.box(w.length/2, POD_TOP, w.length, .25, .95, "c9ceca", -.2)
    for x0, x1, y0, y1 in ((-4, 19.5, -28.2, -25), (38, 50, -33.2, -25.2)):
        m.box((x0+x1)/2, (y0+y1)/2, POD_TOP, x1-x0, y1-y0, .7, "a7a59a", top=turf("6f9660"), bottom=False)
    for x in (22, 28.3):
        m.box(x, -29, POD_TOP, 2.7, 6.6, 1.3, STEEL, top=glass("8fb6c2"), bottom=False)
    m.box(45.5, -30.2, POD_TOP+.7, 4.6, 3.6, .9, ALLOY, bottom=False)
    for x, y, h in ((-2, -27, 4.5), (2.6, -26.8, 5), (7.2, -27.1, 4.7), (11.9, -26.9, 5.2),
                    (16.6, -27, 4.8), (33, -27.6, 5.3), (35.4, -30, 4.6), (52.8, -28.6, 5.1)):
        m.tree(x, y, POD_TOP+.6, h, "maple")
    if m.detail:
        for x in (1, 13, 25.2, 36, 54):
            m.light(x, -33.4, POD_TOP+1, 3.5, "ffc98a")


def build(m):
    skin(m)
    floors(m)
    crown(m)
    garden(m)
    street(m)
