"""Amazon Nitro North, a folded glass slab with staggered vertical fins."""
from zlib import crc32

from art import clear_glass, edges, glass, metal, warm, window


PLACE = dict(name="Amazon Nitro North", at=[-122.340553, 47.6174845], angle=-41.2,
             group="attraction", view=[2, -2, 48, 17.15, 58, 0], detail=70,
             replace=[[(-20.7, -30.9), (-10.5, -30.0), (20.7, -35.6), (20.7, 30.3), (10.4, 29.5), (-20.7, 34.9)]],
             lot=dict(ground=[(-21.8, -32.1), (-10.6, -31.1), (21.8, -36.9), (21.8, 31.5), (10.4, 30.6), (-21.8, 36.2)], surface="plaza"))

# Faces in order: 7th Avenue, plaza, 8th Avenue, Bell Street.
PLAN = [(-20.7, -30.9), (-10.5, -30.0), (20.7, -35.6), (20.7, 30.3), (10.4, 29.5), (-20.7, 34.9)]
BLUE_FACES = (0, 1, 3, 4)
STOREY = 3.975
BASE = 8.6                      # underside of the fin facade
FLOOR = [17.1 + STOREY*k for k in range(-2, 21)]
NOTCH = (FLOOR[12], FLOOR[13])  # open terrace storey, 56.85 to 60.8 m
DECK = 97.8
TOP = 107.8

NAVY = glass("20304f")
DARK = glass("17202f")
LOBBY = glass("33454f")
FRIT = metal("a9bfba")
SPANDREL = metal("2b3a57")
WHITE = metal("d5dde3")
BLUE = metal("36a3d2")
STEEL = metal("5a636c")
TRIM = metal("aeb6ba")
GOLD = metal("eeb21f")
AMBER = metal("dd8a2c")
ROOF = "c9cac5"
PLANT = metal("e4e5e1")
SCREEN = metal("8f989e")


def draw(*key):
    """A repeatable value from 0 to 1 for one place on the building."""
    return (crc32(repr(key).encode()) >> 7) % 1000/1000


def notched(face, s, length):
    """The terrace cuts two opposite corners. Spans are measured along a face."""
    return ((face == 1 and s > length-19) or (face == 2 and s < 40) or
            (face == 4 and s > length-16) or (face == 5 and s < 40))


def body(m):
    m.prism(PLAN, BASE, NOTCH[0], NAVY, cap=TRIM, bottom=True)
    # Terrace storey: two full corners and two that step back behind the columns.
    shell = [PLAN[0], PLAN[1], (2, -32.24), (2, -29.8), (18.2, -32.6), (18.2, 4.4), (20.7, 4.4),
             PLAN[3], PLAN[4], (-4.7, 32.12), (-4.7, 29.6), (-18.2, 31.9), (-18.2, -5.1), (-20.7, -5.1)]
    m.prism(shell, *NOTCH, DARK, cap=False)
    # A deep parapet hides the roof plant from the street.
    m.sides(PLAN, NOTCH[1], PLAN, TOP, NAVY)
    m.cap(PLAN[::-1], NOTCH[1], AMBER)
    rim = [(-19.8, -29.9), (-10.5, -29.1), (19.8, -34.5), (19.8, 29.3), (10.4, 28.5), (-19.8, 33.8)]
    m.sides(rim[::-1], DECK, rim[::-1], TOP, SCREEN)
    for (a, b), (c, d) in zip(edges(PLAN), edges(rim)):
        m.quad((*a, TOP), (*b, TOP), (*d, TOP), (*c, TOP), TRIM)
    m.cap(rim, DECK, ROOF)
    for face, (a, b) in enumerate(edges(PLAN)):
        wall = m.wall(a, b)
        for i in range(1, 8):
            s = i*8.92 if face in (2, 5) else wall.length-i*8.92
            if s > 0 and notched(face, s, wall.length):
                wall.box(s, NOTCH[0], .75, .75, STOREY, TRIM, -.65)
        if m.detail and face in (1, 2, 4, 5):
            span = 40 if face in (2, 5) else 19 if face == 1 else 16
            mid = span/2 if face in (2, 5) else wall.length-span/2
            wall.panel(mid, NOTCH[0]-.1, span, 1.15, clear_glass("a9c6cf"), .05)
            wall.panel(mid, NOTCH[1]-.05, span, .42, TRIM, .1)


def facade(m):
    """Fins one to four storeys tall slide past each other, floor by floor."""
    for face, (a, b) in enumerate(edges(PLAN)):
        wall = m.wall(a, b)
        n = round(wall.length/1.55)
        step = wall.length/n
        paint = BLUE if face in BLUE_FACES else WHITE
        rows = [z for z in FLOOR if BASE < z < TOP-3]+[FLOOR[-1]+STOREY, FLOOR[-1]+2*STOREY]
        if m.detail:
            for k, z in enumerate(rows):
                if abs(z-NOTCH[0]) > .1 and abs(z-NOTCH[1]) > .1:
                    wall.panel(wall.length/2, z-.34, wall.length-.1, .68, SPANDREL, .04)
        for i in range(n):
            s = (i+.5)*step
            open_bay = notched(face, s, wall.length)
            # Rooms: same bays near and far, sparse and uneven.
            for k in range(len(FLOOR)-1):
                z = FLOOR[k]
                if z < BASE or (z == NOTCH[0] and open_bay):
                    continue
                if face == 2 and z < 17 and 8 < s < 33:
                    continue
                busy = .13 if draw("floor", face, i//5, k) > .72 else .022
                if draw("room", face, i, k) < busy:
                    tint = warm("a58f68") if draw("tone", i, k) < .6 else window("7d8c98")
                    wall.panel(s, z+.45, step*.84, 2.8, tint, .07)
            if not m.detail and i % 2:
                continue
            k = -int(draw("start", face, i)*3)
            while k < 27:
                run = 1+int(draw("run", face, i, k)*3.3)
                lo = max(BASE, FLOOR[0]+k*STOREY)
                hi = min(TOP, FLOOR[0]+(k+run)*STOREY-.12)
                gap = int(draw("gap", face, i, k)*2.6)
                k += run+gap
                spans = [(lo, hi)]
                if open_bay:
                    spans = [(lo, min(hi, NOTCH[0])), (max(lo, NOTCH[1]), hi)]
                if face == 2 and 8 < s < 33:
                    spans = [(max(p, 18.3), q) for p, q in spans]
                for p, q in spans:
                    if q-p > 1:
                        fin(m, wall, i*step+.12, p, q, paint)


def fin(m, wall, s, lo, hi, paint):
    if not m.detail:
        wall.panel(s+.4, lo, .8, hi-lo, paint, .12)
        return
    w, d = .17, .46
    rail = [wall.xy(s-w, 0), wall.xy(s-w, d), wall.xy(s+w, d), wall.xy(s+w, 0)]
    for a, b in zip(rail, rail[1:]):
        m.quad((*a, lo), (*b, lo), (*b, hi), (*a, hi), paint)


def fritted(m, wall, length, lo, hi, seed, start=0.):
    """Pale glass bands with loose golden fins, as on the bridge it meets."""
    mid = start+length/2
    third = (hi-lo-2.7)/2
    for k in range(3):
        wall.panel(mid, lo+k*(third+.9), length, .9, FRIT, .05)
    n = max(3, round(length/1.5))
    for i in range(n):
        s = start+(i+.5)*length/n
        for level in range(2):
            z = lo+.9+level*(third+.9)
            if draw(seed, "room", i, level) < .3:
                wall.panel(s, z+.1, length/n*.86, third-.2, warm("a98f63"), .04)
            if draw(seed, "fin", i, level) < .62 and (m.detail or i % 2):
                wall.panel(s-length/n/2, z-.8, .2 if m.detail else .42, third+1.4, GOLD, .2)


def gallery(m):
    """The projecting box on the plaza face. The live map supplies the skybridge."""
    lo, hi = 9.0, 18.05
    m.box(21.3, -14.8, lo, 1.4, 21.4, hi-lo, DARK, top=TRIM)
    m.quad((20.7, -25.6, lo-.06), (20.7, -4.1, lo-.06), (22.1, -4.1, lo-.06), (22.1, -25.6, lo-.06), AMBER)
    side = m.wall((22, -25.5), (22, -4.1))
    fritted(m, side, 15.8, lo, hi, "box")


def base(m):
    """Set-back glass lobby, perimeter columns and rain canopies."""
    lobby = [(-19.6, -29.2), (-10.5, -28.4), (18.4, -32.6), (18.4, 28.2), (10.4, 27.5), (-19.6, 32.7)]
    m.prism(lobby, 0, BASE, LOBBY, cap=False)
    # Rain canopy over the pavement on Bell Street, wrapping onto 7th Avenue.
    canopy = [(-24.3, -35.4), (0, -35.4), (12.5, -33.6), (-10.5, -29.6), (-19.6, -30.4), (-19.6, 27), (-24.3, 27)]
    m.prism(canopy, 5.7, 6.2, STEEL, cap=TRIM, bottom=True)
    for face, (a, b) in enumerate(edges(PLAN)):
        wall = m.wall(a, b)
        if wall.length > 12:
            n = max(1, round(wall.length/8.92))
            for i in range(n):
                s = (i+.5)*wall.length/n
                wall.box(s, 0, .85, .85, BASE, STEEL, -.8)
        if face in (2, 3, 4):
            wall.box(wall.length/2, 4.5, wall.length-1.5, 1.7, .22, TRIM, .1)
        if m.detail and face in (2, 3, 4):
            n = round(wall.length/2.2)
            for i in range(1, n):
                wall.box(i*wall.length/n, 0, .1, .12, BASE, STEEL, -2.05)
    # Shopfronts: a few lit bays, at both levels of detail.
    for a, b, key in ((lobby[2], lobby[3], "plaza"), (lobby[4], lobby[5], "eighth"),
                      (lobby[5], lobby[0], "bell"), (lobby[1], lobby[2], "seventh")):
        wall = m.wall(a, b)
        n = round(wall.length/3.1)
        for i in range(n):
            if draw(key, i) < .36:
                wall.panel((i+.5)*wall.length/n, .5, 2.6, 3.5, warm("b59a6b"), .07)
            elif m.detail:
                wall.panel((i+.5)*wall.length/n, .3, 2.75, 3.9, DARK, .05)
    if m.detail:
        for x, y in ((21, -24), (21, 0), (21, 18), (-22, -35)):
            m.light(x, y, 4, 7, "ffcf96")


def rooftop(m):
    """Two plant rooms, the cooling tower, a long west unit and duct runs."""
    m.box(-.1, 7.75, DECK, 13.8, 18.5, 4.4, PLANT, bottom=False)
    tall = [(-7, -22.5), (4, -22.5), (4, -13), (6.8, -13), (6.8, -5), (3.6, -5), (3.6, -1.5), (-7, -1.5)]
    m.prism(tall, DECK, 106.8, PLANT)
    m.box(5.4, -17.8, DECK, 2.8, 9.4, 4.4, PLANT, bottom=False)
    m.box(-11.8, 22.9, DECK, 8.6, 7.8, 7.8, SCREEN, bottom=False)
    m.box(-17.6, -12, DECK, 2.6, 18.6, 7.5, SCREEN, bottom=False)
    if not m.detail:
        return
    for x, y in ((-13.9, 21), (-9.7, 21), (-13.9, 24.9), (-9.7, 24.9)):
        m.column(x, y, 105.6, 1.5, .5, STEEL, 10, cap=DARK)
    for x, y, w in ((9.9, 1.5, 6.2), (9.8, -7.7, 6), (12.3, -14.5, 11), (-10.2, 3, 6.4), (-10, -6.7, 6), (-9.8, -13.5, 5.5)):
        m.box(x, y, DECK, w, 1.8, 2.3, TRIM, bottom=False)
    for x, w in ((18.8, 2), (-18.8, 2)):
        for y in (-27, -18, -9, 6, 15, 24):
            m.box(x, y, 101.5, w, .35, .5, STEEL, bottom=False)


def build(m):
    base(m)
    body(m)
    facade(m)
    gallery(m)
    rooftop(m)
