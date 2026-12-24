"""Hurst Hall, the 1898 College of History: white marble, an in-antis Ionic
portico toward the quad and a slate cross-gable over two flat-topped hips.

Local -Y faces the quad (northwest). Local +Y faces Nebraska Avenue.
"""
from art import ashlar, glass, warm, metal, shingle

PLACE = dict(
    name="Hurst Hall",
    at=[-77.08747688, 38.93688720],
    angle=-123.705,
    group="landmark",
    order=140,
    detail=58,
    replace=[[0, 0, 8, 8]],
    view=[0, -2, 7, 19.0, 57, 108],
)

MARBLE = ashlar("e9e5da")
TRIM = "efebe0"  # matte, so the cornice does not glow after dark
BASE = ashlar("d3cfc4")
GRANITE = "b9b7b1"
SHADE = "b5b0a4"
SLATE = shingle("7b8684")
DECK = "a5a198"
FRAME = "55605f"
DARK = glass("46565d")
LIT = warm("52616a")

# Levels in metres above grade.
PLINTH, BELT, ARCHITRAVE, CORNICE, EAVE = 2.55, 7.15, 11.6, 13.2, 13.9
FLOORS = ((.75, 1.02), (3.85, 2.85), (8.15, 2.75))  # sill, height
EX, FRONT, BACK = 26.95, -11.75, 10.4              # wing walls
CX, CF, CB = 9.05, -12.65, 17.9                    # central block walls
NOTCH, RECESS = 5.5, -9.2                          # portico opening


def occupied(face, bay, floor):
    """A sparse, repeatable set of occupied rooms, shared by both levels."""
    return (face*7+bay*5+floor*11+bay*floor*3) % 9 in (1, 5)


def opening(w, s, floor, key, width=1.42):
    """Two-over-two sash with a slightly projecting marble sill."""
    z, h = FLOORS[floor]
    fill = LIT if occupied(*key, floor) else DARK
    w.panel(s, z, width, h, fill, .07)
    if not w.model.detail:
        return
    w.panel(s, z, .07, h, FRAME, .10)
    if floor:
        w.panel(s, z+h*.5-.05, width, .1, FRAME, .12)
        w.box(s, z-.2, width+.42, .22, .2, TRIM, .1)
        w.box(s, z+h, width+.3, .16, .24, TRIM, .07)


def pavilion(w, a, b, key):
    """Wall end framed by coursed corner piers, with an Ionic upper window."""
    c = (a+b)/2
    for s in (a+.72, b-.72):
        w.box(s, PLINTH, 1.36, .5, ARCHITRAVE-PLINTH, MARBLE, .03)
        if w.model.detail:
            for j in range(1, 9):
                w.panel(s, PLINTH+j, 1.36, .055, SHADE, .3)
    for f in range(3):
        opening(w, c, f, key)
    if w.model.detail:
        for s in (c-1.22, c+1.22):
            w.box(s, BELT+.42, .4, .3, 3.62, TRIM, .08)
            w.box(s, BELT+4.04, .6, .4, .2, TRIM, .1)
        w.box(c, BELT+4.24, 3.2, .36, .2, TRIM, .1)


def belts(m, ring, skip=()):
    """Continuous base, meander course and dentilled entablature."""
    for i, w in enumerate(m.walls(ring)):
        if i in skip:
            continue
        c, n = w.length/2, w.length
        w.box(c, PLINTH-.24, n+.3, .4, .24, TRIM, .05)
        w.box(c, BELT, n+.24, .36, .42, TRIM, .04)
        w.box(c, ARCHITRAVE, n+.3, .4, .26, TRIM, .05)
        w.box(c, CORNICE, n+1.16, .9, .3, TRIM, .18)
        w.box(c, CORNICE+.3, n+.8, .72, .4, MARBLE, .06, top=TRIM)
        if m.detail:
            for j in range(k := round(n/.62)):
                w.panel((j+.5)*n/k, CORNICE-.5, .3, .34, SHADE, .06)
            # The Greek key reads as a broken shadow at this scale.
            for j in range(k := round(n/1.1)):
                w.panel((j+.5)*n/k, BELT+.13, .62, .13, SHADE, .24)


def acroterion(m, x, y, z, s=1):
    m.box(x, y, z, .8*s, .8*s, .28*s, TRIM, bottom=False)
    m.lathe(x, y, [(.2*s, z+.28*s), (.42*s, z+.6*s), (.3*s, z+1.02*s), (0, z+1.28*s)],
            TRIM, 8 if m.detail else 5)


def ionic(m, x, y, z, top, r):
    """Tapered shaft, base and a capital with a pair of side volutes."""
    n = 14 if m.detail else 7
    m.box(x, y, z, r*2.7, r*2.7, .2, TRIM, bottom=False)
    m.column(x, y, z+.2, r*1.24, .26, TRIM, n, r*1.08)
    m.column(x, y, z+.46, r, top-z-1.06, MARBLE, n, r*.84, cap=False)
    m.box(x, y, top-.22, r*2.5, r*2.3, .22, TRIM)
    m.box(x, y, top-.6, r*2.2, r*1.9, .38, TRIM)
    if m.detail:
        for s in (-1, 1):
            m.beam((x+s*r*1.08, y-r*1.1, top-.48), (x+s*r*1.08, y+r*1.1, top-.48), .27, TRIM, 8)
            for e in (-1, 1):
                u, v = x+s*r*1.08, y+e*r*1.11
                ring = [(u+.27*a, v, top-.48+.27*b) for a, b in
                        ((1, 0), (.7, .7), (0, 1), (-.7, .7), (-1, 0), (-.7, -.7), (0, -1), (.7, -.7))]
                if e > 0:
                    ring.reverse()
                for p, q in zip(ring[1:], ring[2:]):
                    m.tri(ring[0], p, q, SHADE)


def gable_face(m, y, out):
    """Tympanum, raking cornice and three finials. out is -1 or 1 along Y."""
    half, rise = CX+.6, 3.35
    a, b, c = (-half, y, EAVE), (half, y, EAVE), (0, y, EAVE+rise)
    m.tri(*((a, b, c) if out < 0 else (b, a, c)), MARBLE)
    # Mitred raking cornice, with one front, soffit and top face per side.
    d, t = y+out*.42, .46
    for s in (-1, 1):
        lo, hi = (s*(half+.02), EAVE), (0, EAVE+rise)
        p = [(lo[0], y, lo[1]-.02), (hi[0], y, hi[1]-t),
             (hi[0], y, hi[1]+.08), (lo[0], y, lo[1]+t+.02)]
        q = [(u, d, v) for u, _, v in p]
        front = q if s*out > 0 else q[::-1]
        m.quad(*front, TRIM)
        for i in (0, 2):
            face = (p[i], p[i+1], q[i+1], q[i])
            m.quad(*(face if s*out < 0 else face[::-1]), TRIM)
    acroterion(m, 0, y+out*.05, EAVE+rise+.06, .92)
    for s in (-1, 1):
        acroterion(m, s*(half-.45), y+out*.02, EAVE+.42, .72)


def roofs(m):
    ridge, deck = EAVE+3.35, EAVE+2.2
    for s in (-1, 1):
        base = [(0, FRONT), (EX, FRONT), (EX, BACK), (0, BACK)]
        top = [(0, -4.3), (EX-7.4, -4.3), (EX-7.4, 3), (0, 3)]
        if s < 0:
            base = [(-x, y) for x, y in base[::-1]]
            top = [(-x, y) for x, y in top[::-1]]
        m.prism(base, EAVE-.1, deck, SLATE, DECK, roof=top)
    h = CX+.55
    for s in (-1, 1):
        q = [(s*h, CF, EAVE), (s*h, CB, EAVE), (0, CB, ridge), (0, CF, ridge)]
        m.quad(*(q if s > 0 else q[::-1]), SLATE)
    # Rooftop units and hatches noted on the decks. Sizes are estimates.
    for x, y, w, d, k, tint in ((-6.6, -.6, 1.9, 1.4, .8, "e4e5e1"), (-6.4, 1.5, 1.5, 1.3, .7, "76594a"),
                                (-16.9, -2.7, 1.4, 1., .9, "6f7472"), (7.2, -1.9, 1.5, 1.2, .8, "e4e5e1"),
                                (8.1, -.4, 1.3, 1.2, .9, "747a79"), (12, .5, .9, .8, .55, "e4e5e1"),
                                (17.4, 1.8, 1.3, .9, .6, "655b52")):
        m.box(x, y, deck, w, d, k, tint, bottom=False)
    if m.detail:
        for x, y in ((6, .9), (6.6, 1.6), (-16, -1.6)):
            m.column(x, y, deck, .16, 1.25, "77736a", 7)
        m.beam((0, CF, ridge), (0, CB, ridge), .09, "87928f", 4)


def body(m):
    wings = [(-EX, FRONT), (-CX, FRONT), (-CX, CF), (-NOTCH, CF), (-NOTCH, RECESS), (NOTCH, RECESS),
             (NOTCH, CF), (CX, CF), (CX, FRONT), (EX, FRONT), (EX, BACK), (CX, BACK), (CX, CB),
             (-CX, CB), (-CX, BACK), (-EX, BACK)]
    m.prism(wings, 0, PLINTH, BASE, cap=False)
    m.prism(wings, PLINTH, CORNICE, MARBLE, cap=False)
    outer = wings[:3]+wings[7:]
    belts(m, outer, skip=(2,))  # portico() draws the face over the opening
    return m.walls(outer)


def windows(m, walls):
    west_front, _, _, _, east_front, side_a, back_a, wing_a, back, wing_b, back_b, side_b = walls
    run = EX-CX
    for face, w, corner in ((0, west_front, 0), (1, east_front, 1), (2, back_a, 0), (3, back_b, 1)):
        a, b = (0, 7.35) if corner == 0 else (run-7.35, run)
        pavilion(w, a, b, (face, 0))
        lo, hi = (7.35, run) if corner == 0 else (0, run-7.35)
        for j in range(3):
            for f in range(3):
                opening(w, lo+(hi-lo)*(j+.5)/3, f, (face, j+1))
    for face, w in ((4, side_a), (5, side_b)):
        n = w.length
        pavilion(w, 0, 6.6, (face, 0))
        pavilion(w, n-6.6, n, (face, 4))
        for j in (-1, 1):
            for f in range(3):
                opening(w, n/2+j*2.95, f, (face, 2+j))
        opening(w, n/2, 2, (face, 2))
        doorway(w, n/2)
    for face, w in ((6, wing_a), (7, wing_b)):
        for j in range(2):
            for f in range(3):
                opening(w, w.length*(j+.5)/2, f, (face, j))
    for j in range(5):
        s = back.length*(j+.5)/5
        for f in range(3):
            if j != 2 or f == 2:
                opening(back, s, f, (8, j))
    # Blank dedication tablet below the middle window, without lettering.
    back.box(back.length/2, 4.2, 2.1, .2, 1.9, TRIM, .06)


def doorway(w, s):
    """Ground-level side door below its miniature pediment."""
    m = w.model
    w.panel(s, .12, 1.7, 2.9, DARK, .12)
    w.panel(s, 3.25, 1.7, 1.75, LIT, .12)
    for d in (-1.14, 1.14):
        w.box(s+d, 0, .5, .56, 5.2, TRIM, .1)
    w.box(s, 5.2, 3.1, .74, .4, TRIM, .12)
    a, b, c = (w.pt(s+d, 5.6+h, .46) for d, h in ((-1.55, 0), (1.55, 0), (0, .72)))
    p, q, r = (w.pt(s+d, 5.6+h, 0) for d, h in ((-1.55, 0), (1.55, 0), (0, .72)))
    m.tri(a, b, c, MARBLE)
    m.quad(b, q, r, c, TRIM)
    m.quad(a, c, r, p, TRIM)
    if m.detail:
        w.panel(s, .12, .08, 2.9, FRAME, .15)
        m.light(*w.pt(s, 3.1, 1.1), 4.5, "ffc583")


def portico(m):
    w = m.wall((-CX, CF), (CX, CF))
    # Podium and the beam over the opening.
    m.box(0, (CF+RECESS)/2, 0, 2*NOTCH, RECESS-CF, PLINTH, BASE, top=GRANITE, bottom=False)
    m.box(0, (CF+RECESS)/2, ARCHITRAVE-.02, 2*NOTCH, RECESS-CF, CORNICE-ARCHITRAVE, MARBLE)
    c = CX
    w.box(c, ARCHITRAVE, 2*CX+.3, .4, .26, TRIM, .05)
    w.box(c, CORNICE, 2*CX+1.16, .9, .3, TRIM, .18)
    w.box(c, CORNICE+.3, 2*CX+.8, .72, .4, MARBLE, .06, top=TRIM)
    if m.detail:
        for j in range(30):
            w.panel((j+.5)*2*CX/30, CORNICE-.5, .3, .34, SHADE, .06)
    for s in (-1, 1):
        for x in (NOTCH+.52, CX-.45):
            w.box(c+s*x, PLINTH, .92, .44, ARCHITRAVE-PLINTH, MARBLE, .05)
            w.box(c+s*x, ARCHITRAVE-.4, 1.12, .6, .38, TRIM, .06)
        u = c+s*(NOTCH+CX)/2
        w.box(u, PLINTH-.24, CX-NOTCH+.2, .4, .24, TRIM, .05)
        w.box(u, BELT, 1.66, .34, .42, TRIM, .04)
        for f in range(3):
            opening(w, u, f, (9, s+1), 1.3)
        ionic(m, s*1.86, CF+.62, PLINTH, ARCHITRAVE, .56)
    # Recessed entrance wall: a door, two windows, then three upper windows.
    inner = m.wall((-NOTCH, RECESS), (NOTCH, RECESS))
    for j in range(3):
        s = NOTCH+(j-1)*3.5
        opening(inner, s, 2, (10, j))
        if j != 1:
            opening(inner, s, 1, (10, j))
    inner.box(NOTCH, PLINTH, 2.7, .3, 3.9, TRIM, .06)
    inner.panel(NOTCH, PLINTH+.05, 2, 2.6, LIT, .25)
    inner.panel(NOTCH, PLINTH+2.8, 2, .75, DARK, .25)
    if m.detail:
        inner.panel(NOTCH, PLINTH+.05, .09, 2.6, FRAME, .29)
        inner.box(NOTCH, BELT, 2*NOTCH, .24, .36, TRIM, .05)
    # Granite flight between two marble pedestals.
    count, run, half = (15 if m.detail else 5), 5.1, 4.55
    for j in range(count):
        m.box(0, CF-run*(j+.5)/count, 0, 2*half, run/count, PLINTH*(1-(j+.5)/(count+.5)),
              GRANITE, bottom=False)
    for s in (-1, 1):
        m.box(s*(half+.8), CF-1.45, 0, 1.6, 2.9, PLINTH-.3, BASE, bottom=False)
        m.box(s*(half+.8), CF-1.5, PLINTH-.3, 1.8, 3., .26, TRIM)
    if m.detail:
        for x in (-1.5, 1.5):
            m.rail([(x, CF-.2, PLINTH+.92), (x, CF-run, 1.02), (x, CF-run, .05)], .035, metal("434b4c"), 4)
    m.light(0, CF+1.7, 9.9, 9, "ffcf94")


def build(m):
    walls = body(m)
    windows(m, walls)
    portico(m)
    roofs(m)
    gable_face(m, CF, -1)
    gable_face(m, CB, 1)
