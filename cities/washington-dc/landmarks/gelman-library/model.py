"""The finned concrete cube of the Gelman Library, with its Kogan Plaza entrance.

A six by six bay plan. The north front is open in every bay. The other three
have four finned bays between blank corner panels. Z is zero at mid block.
"""
from zlib import crc32
from art import rectangle, glass, clear_glass, metal, warm, pavers, leaf

PLACE = dict(
    name="Gelman Library",
    at=[-77.0483748, 38.8992218],
    angle=-.23,
    group="civic",
    detail=60,
    replace=[[0, 0, 16, 16]],
    clear=[[(26.4, -17.6), (34.6, -17.6), (38.2, -6.8), (38.2, 6.8), (35, 17.4), (26.4, 17.4)]],
    view=[2, 0, 9, 18.55, 58, -138],
)

H = 26.33                   # half of the surveyed width
BAY = H/3
PIER = 1.0
DEEP = .8                   # recess between the piers
BASE = -2.2
TOP = 24.6
DECK = 24.12
FLOOR = 3.4
HEADS = [8.8+FLOOR*k for k in range(5)]
LANDING = 2.5

concrete = "d6c6a5"
fin_face = "e0d2b4"
joint = "bdac8a"
pale = "d8ccb3"
white = "e4e3dc"
steel = metal("4a4d4d")
dark = glass("2b333a")
lamp = warm("394046")
slate = "55585c"


def pane(side, bay, row, k):
    """The same scattered rooms are occupied at both levels of detail."""
    room = crc32(bytes((side, bay, row, k//2))) % 100
    return lamp if room < 17 else dark


def shell():
    """One outline owns the blank panels, piers, recesses and stair slots."""
    ring = []
    corners = [(-H, -H), (H, -H), (H, H), (-H, H)]
    along = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    for side in range(4):
        (x, y), (u, v) = corners[side], along[side]
        def put(s, inward=0):
            ring.append((x+s*u-inward*v, y+s*v+inward*u))
        put(0)
        gaps = [(BAY*k+PIER/2, BAY*(k+1)-PIER/2) for k in (range(6) if side == 2 else range(1, 5))]
        if side == 1:
            gaps.insert(0, (.9, 1.9))
        elif side == 3:
            gaps.append((2*H-1.9, 2*H-.9))
        for a, b in gaps:
            put(a); put(a, DEEP); put(b, DEEP); put(b)
    return ring


def fin(w, s, low, high):
    """A thin upright slab, cut away at its foot."""
    m, a, b = w.model, s-.115, s+.115
    foot = low+.34
    m.quad(w.pt(a, foot), w.pt(b, foot), w.pt(b, high), w.pt(a, high), fin_face)
    m.quad(w.pt(a, low, -DEEP), w.pt(a, foot), w.pt(a, high), w.pt(a, high, -DEEP), fin_face)
    m.quad(w.pt(b, foot), w.pt(b, low, -DEEP), w.pt(b, high, -DEEP), w.pt(b, high), fin_face)
    if m.detail:
        m.quad(w.pt(a, high), w.pt(b, high), w.pt(b, high, -DEEP), w.pt(a, high, -DEEP), fin_face)
        m.quad(w.pt(a, low, -DEEP), w.pt(b, low, -DEEP), w.pt(b, foot), w.pt(a, foot), fin_face)


def hood(w, s, z, width):
    """The sloping concrete lintel held between two fins."""
    m, a, b, out = w.model, s-width/2, s+width/2, -.17
    m.quad(w.pt(a, z, out), w.pt(b, z, out), w.pt(b, z+.4, out), w.pt(a, z+.4, out), fin_face)
    if m.detail:
        m.quad(w.pt(a, z+.4, out), w.pt(b, z+.4, out), w.pt(b, z+.78, -DEEP), w.pt(a, z+.78, -DEEP), fin_face)
        m.quad(w.pt(a, z, -DEEP), w.pt(b, z, -DEEP), w.pt(b, z, out), w.pt(a, z, out), joint)


def north(w):
    step = (BAY-PIER)/6
    for i in range(6):
        left = BAY*i+PIER/2
        for row, head in enumerate([5.55]+HEADS):
            tall = 2.2 if row == 0 else 2.6
            for k in range(6):
                w.panel(left+step*(k+.5), head-tall, step-.2, tall, pane(2, i, row, k), .04-DEEP)
            if w.model.detail:
                for k in range(1, 6):
                    fin(w, left+step*k, head-tall-.12, head+.5)
        if not w.model.detail:
            for k in range(1, 6):
                fin(w, left+step*k, 3.23, HEADS[-1]+.5)
        # Street level shopfront. The two west bays have plain awnings.
        c, wide = BAY*(i+.5), BAY-PIER
        for k in range(4):
            w.panel(left+wide*(k+.5)/4, -.35, wide/4-.12, 3.0,
                    lamp if (i, k) in ((4, 1), (5, 0), (5, 2), (1, 3)) else dark, .05-DEEP)
        if i > 3:
            a, b, m = c-wide/2-.1, c+wide/2+.1, w.model
            m.quad(w.pt(a, 2.35, 1.1), w.pt(b, 2.35, 1.1), w.pt(b, 3.2, .04), w.pt(a, 3.2, .04), "263149")
            w.panel(c, 2.02, b-a, .33, "263149", 1.1)


def finned(w, side):
    """Four bays with single windows, each framed by fins and a hood."""
    detail = w.model.detail
    pitch = (BAY-PIER-1)/3
    for i in range(1, 5):
        left = BAY*i+PIER/2
        entry = side == 1 and i in (2, 3)
        for k in range(4):
            s = left+.5+pitch*k
            fins = [s+e*.61 for e in (-1, 1) if (k, e) not in ((0, -1), (3, 1))]
            for row, head in enumerate(HEADS, 1):
                w.panel(s, head-2.1, 1, 2.1, pane(side, i, row, k), .04-DEEP)
                hood(w, s, head, 1.0)
                if detail:
                    for f in fins:
                        fin(w, f, head-2.42, head+.72)
            if not detail:
                for f in fins:
                    fin(w, f, HEADS[0]-2.42, HEADS[-1]+.72)
            # Second floor. Wider openings under a beam on the west and south.
            if side == 1 and not entry:
                w.panel(s, 3.1, 1, 2.35, pane(side, i, 0, k), .04-DEEP)
                hood(w, s, 5.45, 1.0)
            elif side != 1:
                a = left if k == 0 else s-pitch/2+.12
                b = left+BAY-PIER if k == 3 else s+pitch/2-.12
                w.panel((a+b)/2, 2.75, b-a, 2.55, pane(side, i, 0, k), .04-DEEP)
                if k:
                    w.box(s-pitch/2, 1.6, .24, DEEP-.05, 4.2, fin_face, -DEEP/2)
        if side != 1:
            w.box(BAY*(i+.5), 5.3, BAY-PIER, DEEP-.22, .52, fin_face, -DEEP/2-.05)


def stair_slot(w, s, side):
    for row in range(7):
        w.panel(s, 1.5+3.2*row, 1.0, 2.9, lamp if row in ((2, 5) if side == 1 else (3,)) else dark, .05-DEEP)


def penthouse_ring(d):
    """The top storey steps out at its northeast corner."""
    a, b, c = -17.4+d, -17.3+d, 20.1-d
    return [(a, b), (16.9-d, b), (16.9-d, 7.9+d), (19.9-d, 7.9+d), (19.9-d, c), (a, c)]


def fan(m, x, y, z, w, d, h):
    m.box(x, y, z, w, d, h, metal("a9b0b0"), bottom=False)
    if m.detail:
        m.column(x, y, z+h, min(w, d)*.4, .3, metal("8a9293"), 12, cap="39464e")
        m.box(x, y, z+h+.3, min(w, d)*.7, .16, .05, "aab2b3", .5)
        m.box(x, y, z+h+.36, min(w, d)*.7, .16, .05, "aab2b3", 2.07)


def cowl(m, x, y, z, r=.62):
    m.column(x, y, z, r*.55, .7, "c9c4b6", 8, cap=False)
    m.column(x, y, z+.7, r, .42, "dcd7ca", 10, r*.8)


def roof(m):
    m.cap(rectangle(0, 0, 2*H-2.6, 2*H-2.6), DECK, white)
    louver, wall, brow = penthouse_ring(1.25), penthouse_ring(0), penthouse_ring(.95)
    m.sides(louver, DECK, louver, 25.4, "5b5548")
    m.sides(louver, 25.4, wall, 26.2, "b7a684")
    m.sides(wall, 26.2, wall, 27.95, concrete)
    m.sides(wall, 27.95, brow, 29, fin_face)
    # Open wells hold the cooling fans below the roof line.
    wells = [rectangle(-8.6, 14.55, 15.2, 8.2), rectangle(13.5, 17.1, 10, 3.3)]
    top = "bcb6aa"
    m.cap(brow, 29, top, wells)
    for ring in wells:
        m.sides(ring[::-1], 26.9, ring[::-1], 29, "8d8574")
        m.cap(ring, 26.9, "5e6062")
    fan(m, -13.8, 14.8, 26.9, 2.7, 5, 1.8)
    fan(m, -10.2, 14.8, 26.9, 2.7, 5, 1.8)
    fan(m, -4.6, 16.7, 26.9, 5.2, 2.7, 1.8)
    fan(m, 13.7, 17.1, 26.9, 5.2, 2.5, 1.8)
    m.box(-5.9, 8.0, 29, 9.8, 4.4, 2.75, concrete, top=top, bottom=False)
    # Freestanding plant on the main roof.
    m.box(-21.3, 16.4, DECK, 3.9, 1.7, 2.4, "d9ca9a", bottom=False)
    m.box(21.6, -4.1, DECK, 3.5, 2.6, 1.7, metal("9fa5a4"), bottom=False)
    for y in (3.0, -1.9):
        m.column(8.9, y, 29, .36, 1.9, "6f5647", 8)
    if not m.detail:
        for x, y in ((-3.8, 9.2), (-4, 7.3)):
            m.column(x, y, 31.75, .52, 1.12, "dcd7ca", 6)
        return
    for x, y, z in ((-3.8, 9.2, 31.75), (-4.0, 7.3, 31.75), (-13.8, 6.9, 29), (17.5, 13.2, 29), (17.3, 9.4, 29)):
        cowl(m, x, y, z)
    for dx in (-.75, .75):
        for dy in (-.6, .6):
            m.column(21.6+dx, -4.1+dy, DECK+1.7, .5, .12, "39464e", 10)
    m.box(15.8, -20.4, DECK, 2.5, 1.2, 1.1, metal("b2b7b5"), bottom=False)
    m.box(-12.3, -12, 29, 1, 1, .28, glass("7e98a8"), bottom=False)
    m.box(-21.2, 8.3, DECK, 1.2, 5.2, .9, metal("a5a9a6"), bottom=False)
    # Paver walks around the setback.
    m.box(0, 22.7, DECK, 35, .8, .07, "aaa69a", bottom=False)
    m.box(21.9, 11, DECK, .8, 21, .07, "aaa69a", bottom=False)
    m.box(-23.4, 9, DECK, .8, 13, .07, "aaa69a", bottom=False)
    # The shaped precast panels of the penthouse.
    for w, u in zip(m.walls(wall), m.walls(brow)):
        n = max(1, round(w.length/2.9))
        for k in range(1, n):
            s, t = w.length*k/n, u.length*k/n
            w.panel(s, 26.2, .08, 1.75, joint, .025)
            m.quad(w.pt(s-.04, 27.95, .025), w.pt(s+.04, 27.95, .025),
                   u.pt(t+.04, 29, .025), u.pt(t-.04, 29, .025), joint)


def entrance(m, w):
    """Glazed doors under two glass canopies, a raised terrace and wide steps."""
    for i, y in ((2, -4.14), (3, 4.07)):
        c, wide = BAY*(i+.5), BAY-PIER
        for k in range(5):
            w.panel(c+wide*((k+.5)/5-.5), LANDING, wide/5-.12, 2.45,
                    lamp if k in (1, 3) else dark, .05-DEEP)
        w.box(c, 4.98, wide, .5, .42, steel, -.45)
        m.column(*w.xy(c+.8, -.35), LANDING, 1.15, 2.42, glass("333c41"), 14 if m.detail else 7, cap=steel)
        # The survey outline fixes the length and projection of each canopy.
        a, b = H+.04, H+2.88
        lo, hi = y-3.41, y+3.41
        m.quad((a, lo, 5.42), (b, lo, 5.72), (b, hi, 5.72), (a, hi, 5.42), clear_glass("9fd8cd"))
        for k in range(4):
            v = lo+.55+(hi-lo-1.1)*k/3
            m.beam((a, v, 5.2), (b-.3, v, 5.56), .085, steel, 4)
        m.light(H+1.7, y, 4.9, 6.5, "ffd2a0")
    stone = pavers("cfc6b4")
    m.prism([(H, -7.6), (30.7, -7.6), (30.7, 4.7), (35.7, 6.2), (35.1, 11.5), (33, 16.6), (H, 16.6)],
            BASE, LANDING, pale, stone)
    # Splayed charcoal stair down to the plaza.
    n = 14 if m.detail else 5
    x0, run, fall = 30.7, 6.7, 2.05
    for k in range(n):
        a, b = k/n, (k+1)/n
        south = [-5.0-1.9*t for t in (a, b)]
        north = [4.7+1.35*t for t in (a, b)]
        m.prism([(x0+run*a, south[0]), (x0+run*b, south[1]), (x0+run*b, north[1]), (x0+run*a, north[0])],
                -.6, LANDING-fall*b, slate)
    # Curved planter around the dining terrace.
    inner = [(35.7, 6.2), (35.1, 11.5), (33, 16.6)]
    outer = [(34.5, 17.2), (36.7, 11.9), (37.4, 6.7)]
    m.prism([inner[0], outer[2], outer[1], outer[0], inner[2], inner[1]], -.9, 3.0, pale, leaf("8d8e55"))
    # Ramps and a planted wall fold down on the south side.
    def slope(ring, tint):
        base = [(x, y) for x, y, _ in ring]
        for j in range(4):
            p, q = ring[j-1], ring[j]
            m.quad((*base[j-1], -.4), (*base[j], -.4), q, p, pale)
        m.quad(*ring, tint)
    slope([(H, -16.2, 1.65), (29.3, -16.2, 1.65), (30.7, -7.6, 2.5), (H, -7.6, 2.5)], stone)
    m.prism([(29.3, -16.2), (30.4, -16.2), (32.9, -5.65), (30.7, -5.0), (30.7, -7.6)],
            -.4, 2.85, pale, leaf("8d8e55"))
    m.prism([(H, -17.4), (32.4, -17.4), (32.7, -16.2), (H, -16.2)], -.4, 1.65, pale, stone)
    slope([(30.4, -16.2, 1.65), (32.7, -16.2, 1.65), (35.4, -6.4, .75), (32.9, -5.65, .75)], stone)
    m.prism([(32.7, -16.2), (33.2, -16.2), (36.0, -6.55), (35.4, -6.4)], -.4, 2.0, pale)
    if not m.detail:
        return
    rail = metal("a8adab")
    for a, b in ((.03, .45), (.6, .97)):
        p, q = [(x0+run*t, -.15, LANDING-fall*t+.95) for t in (a, b)]
        m.beam(p, q, .045, rail, 4)
        for x, y, z in (p, q):
            m.beam((x, y, z-1.05), (x, y, z), .04, rail, 4)
    for x, y in ((32.6, 7.2), (33.7, 9.2), (33.2, 11.6), (31.9, 14.2), (29.4, 12.6)):
        m.column(x, y, LANDING, .07, .72, rail, 5, cap=False)
        m.column(x, y, LANDING+.72, .5, .05, "e8e6df", 10)
        for s in (-1, 1):
            m.box(x+.83*s, y+.2*s, LANDING, .42, .42, .46, "5a6266", .3, bottom=False)


def joints(w, a, b, columns):
    """Fine cast panel joints on a blank corner."""
    for z in [2.3+FLOOR*k for k in range(7)]:
        w.panel((a+b)/2, z, b-a, .06, joint, .025)
    for k in range(1, columns):
        w.panel(a+(b-a)*k/columns, BASE+2.7, .06, TOP-.6-BASE-2.7, joint, .02)


def build(m):
    ring = shell()
    m.sides(ring, BASE, ring, TOP, concrete)
    rim = rectangle(0, 0, 2*H-2.6, 2*H-2.6)
    m.cap(ring, TOP, "d6d2c6", [rim])
    m.sides(rim[::-1], DECK, rim[::-1], TOP, white)
    roof(m)
    walls = m.walls([(-H, -H), (H, -H), (H, H), (-H, H)])
    finned(walls[0], 0)
    finned(walls[1], 1)
    north(walls[2])
    finned(walls[3], 3)
    stair_slot(walls[1], 1.4, 1)
    stair_slot(walls[3], 2*H-1.4, 3)
    entrance(m, walls[1])
    if m.detail:
        edge = BAY+PIER/2
        joints(walls[0], 0, edge, 4)
        joints(walls[0], 2*H-edge, 2*H, 4)
        joints(walls[1], 1.9, edge, 3)
        joints(walls[1], 2*H-edge, 2*H, 4)
        joints(walls[3], 0, edge, 4)
        joints(walls[3], 2*H-edge, 2*H-1.9, 3)
