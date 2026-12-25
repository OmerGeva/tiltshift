"""The south tower of Society Hill Towers, a concrete egg-crate slab over an open base."""
from hashlib import blake2s
from math import pi

from art import brick, glass, metal, rectangle, warm


# Metres above the paved terrace. +X runs along the long side, toward the river.
FACE_X, FACE_Y = 17.22, 11.95        # outer faces of the concrete frame
CORNER_X, CORNER_Y = 16.5, 11.3      # inset corners between the four frames
SOFFIT, FIRST, STOREY = 5.45, 7.3, 2.665
FLOORS = 30
LINTEL, CAP, ROOF, PARAPET = 87.65, 88.3, 88.95, 90.3
PENTHOUSE = 94.15
FIN, SPANDREL, RECESS = .5, .5, .75

PLACE = dict(name="Society Hill Towers South", at=[-75.1444995, 39.9450456],
             group="attraction", angle=-9.5, view=[0, 0, 45, 18.25, 57, -38],
             detail=54, replace=[[-FACE_X, -FACE_Y, FACE_X, FACE_Y]],
             lot=dict(ground=[-18.6, -13.3, 18.6, 13.3], surface="plaza"))

CONCRETE = "dfd3bb"
CROWN = "e2d7c0"
SILL = "c5b89f"
REVEAL = "aea189"
SOFFITS = "b3a78f"
GLASS = glass("323b45")
SASH = "393633"
BLINDS = ("dcdcd4", "c2c6c4", "e0dacb")
ROOM = (warm("b7a88b"), warm("a99b84"), warm("bdae95"))
GRAVEL = "b7ae9c"
MEMBRANE = "c6bfae"
STEEL = metal("7d868a")
DARK = metal("353b40")
PAVING = "927b6b"
LOBBY_BRICK = brick("9a6049")

NOTCHED = [(-CORNER_X, -FACE_Y), (CORNER_X, -FACE_Y), (CORNER_X, -CORNER_Y),
           (FACE_X, -CORNER_Y), (FACE_X, CORNER_Y), (CORNER_X, CORNER_Y),
           (CORNER_X, FACE_Y), (-CORNER_X, FACE_Y), (-CORNER_X, CORNER_Y),
           (-FACE_X, CORNER_Y), (-FACE_X, -CORNER_Y), (-CORNER_X, -CORNER_Y)]


def facades(m):
    """South, east, north and west frames, each with its count of window bays."""
    x, y, u, v = FACE_X, FACE_Y, CORNER_X, CORNER_Y
    return [(m.wall((-u, -y), (u, -y)), 18), (m.wall((x, -v), (x, v)), 12),
            (m.wall((u, y), (-u, y)), 18), (m.wall((-x, v), (-x, -v)), 12)]


def fin(m, w, s, z, top):
    """Front and two returns. The glass closes the back."""
    a, b = s-FIN/2, s+FIN/2
    w.panel(s, z, FIN, top-z, CONCRETE, 0)
    m.quad(w.pt(a, z, -RECESS), w.pt(a, z), w.pt(a, top), w.pt(a, top, -RECESS), CONCRETE)
    m.quad(w.pt(b, z), w.pt(b, z, -RECESS), w.pt(b, top, -RECESS), w.pt(b, top), CONCRETE)


def spandrel(m, w, z, top, underside):
    """A floor edge just behind the fins, so the verticals run through."""
    e, out = w.length, -.07
    w.panel(e/2, z, e, top-z, CONCRETE, out)
    m.quad(w.pt(0, top, out), w.pt(e, top, out), w.pt(e, top, -RECESS), w.pt(0, top, -RECESS), SILL)
    if underside:
        m.quad(w.pt(0, z, -RECESS), w.pt(e, z, -RECESS), w.pt(e, z, out), w.pt(0, z, out), REVEAL)


def chance(face, floor, bay, salt):
    """A repeatable value from 0 to 1 for one window."""
    key = blake2s(b"%d/%d/%d/%d" % (face, floor, bay, salt), digest_size=4)
    return int.from_bytes(key.digest())/2**32


def rooms(face, bays, floor):
    """Runs of (first bay, count, kind). Apartments span one to four bays."""
    bay = 0
    while bay < bays:
        n = min(1+int(chance(face, floor, bay, 1)*4), bays-bay)
        k = chance(face, floor, bay, 2)
        if k < .15:
            yield bay, min(n, 2), "lit"
        elif k < .5:
            yield bay, n, "blind"
        bay += n


def frame(m):
    for j, (w, bays) in enumerate(facades(m)):
        pitch = (w.length-FIN)/bays
        w.panel(w.length/2, FIRST, w.length, LINTEL-FIRST+.1, GLASS, -RECESS)
        for i in range(bays+1):
            s = FIN/2+i*pitch
            fin(m, w, s, FIRST, CAP)
            if m.detail:
                w.panel(s, FIRST, FIN+.2, LINTEL-FIRST, REVEAL, -.6)
        for f in range(FLOORS):
            z = FIRST+f*STOREY
            if f:
                spandrel(m, w, z-SPANDREL, z, m.detail)
                if m.detail:
                    # The cast lip under each floor edge.
                    w.panel(w.length/2, z-SPANDREL-.13, w.length, .13, SILL, -.26)
            top = LINTEL if f == FLOORS-1 else z+STOREY-SPANDREL
            if m.detail:
                w.panel(w.length/2, z, w.length, .27, SASH, -.66)
            for bay, n, kind in rooms(j, bays, f):
                s = FIN/2+(bay+n/2)*pitch
                pick = int(chance(j, f, bay, 3)*3)
                if kind == "lit":
                    w.panel(s, z+.3, n*pitch-FIN-.12, top-z-.38, ROOM[pick], -.64)
                else:
                    drop = (.62, .8, .96)[pick]*(top-z-.3)
                    w.panel(s, top-drop, n*pitch-FIN, drop, BLINDS[(pick+f+bay) % 3], -.68)
        spandrel(m, w, LINTEL, CAP, m.detail)


def base(m):
    m.cap(rectangle(0, 0, 37.2, 26.6), .06, PAVING)
    m.prism(NOTCHED, SOFFIT, FIRST, CONCRETE)
    m.quad(*[(x, y, SOFFIT) for x, y in rectangle(0, 0, 2*FACE_X-.02, 2*CORNER_Y)[::-1]], SOFFITS)
    for y in (-1, 1):
        m.quad(*[(x, q, SOFFIT) for x, q in
                 rectangle(0, y*(CORNER_Y+FACE_Y)/2, 2*CORNER_X, FACE_Y-CORNER_Y)[::-1]], SOFFITS)
    for w, bays in facades(m):
        pitch = (w.length-FIN)/bays
        for i in range(0, bays+1, 2):
            s = min(max(FIN/2+i*pitch, .33), w.length-.33)
            w.box(s, .06, .62, .86, SOFFIT-.06, CONCRETE, -.5, top=False)
    # Set-back lobby, glazed toward the court with brick at its ends.
    m.box(0, 0, .06, 25.2, 15.8, SOFFIT-.06, LOBBY_BRICK, top=False, bottom=False)
    for j, w in enumerate(m.walls(rectangle(0, 0, 25.2, 15.8))):
        n = (5, 2, 7, 2)[j]
        wide = 3.1
        for i in range(n):
            s = w.length/2+(i-(n-1)/2)*wide
            lit = j == 2 and i in (1, 2, 3, 4, 5) or (j, i) in ((0, 2), (1, 0), (3, 1))
            w.panel(s, .12, wide-.24, 4.6, ROOM[1] if lit else GLASS, .06)
            if m.detail:
                w.panel(s, 2.75, wide-.24, .12, DARK, .1)
                w.panel(s, .12, .1, 4.6, DARK, .1)
    for x in (-10.5, -3.5, 3.5, 10.5):
        m.light(x, 9.9, 4.9, 5.4, "ffd6a0")
    for x in (-8, 8):
        m.light(x, -9.9, 4.9, 4.6, "ffd6a0")
    for x in (-14.7, 14.7):
        m.light(x, 0, 4.9, 4.6, "ffd6a0")


def crown(m):
    m.sides(NOTCHED, CAP, NOTCHED, PARAPET, CROWN)
    inner = rectangle(0, 0, 32.3, 21.7)
    m.cap(NOTCHED, PARAPET, CROWN, holes=[inner[::-1]])
    m.sides(inner[::-1], ROOF, inner[::-1], PARAPET, SILL)
    m.cap(inner, ROOF, GRAVEL)
    if m.detail:
        # The cast joint that divides the crown from the window frame.
        for w, _ in facades(m):
            w.panel(w.length/2, CAP, w.length, .07, REVEAL, .015)

    # Penthouse. Two arms at the river end shelter the cooling tower.
    shell = [(-11.5, -6.2), (11.5, -6.2), (11.5, -5.1), (7.95, -5.1),
             (7.95, 5.1), (11.5, 5.1), (11.5, 6.2), (-11.5, 6.2)]
    m.prism(shell, ROOF, PENTHOUSE, CROWN, MEMBRANE)
    x = 10.05
    for y in (-4.05, 4.05):
        m.box(x, y, ROOF, 3.1, .9, 1.4, CONCRETE, bottom=False)
    m.box(x, 0, ROOF, 3.1, 6.4, 1.7, DARK, top=False, bottom=False)
    m.box(x, 0, 90.6, 3.8, 7, 2.65, STEEL, bottom=False)
    m.column(x, 0, 93.25, 1.62, .3, STEEL, 20 if m.detail else 10, cap=DARK)
    if m.detail:
        for a in (0, pi/2):
            m.box(x, 0, 93.55, 3.2, .13, .07, STEEL, a+pi/4, bottom=False)
        m.column(x, 0, 93.55, .3, .1, STEEL, 8)
        for z in (90.95, 91.35, 91.75, 92.15):
            m.box(x, 0, z, 3.88, 7.08, .12, DARK, top=False, bottom=False)
    # Hatch and exhaust housing, the highest solid returns.
    m.box(-5.3, .5, PENTHOUSE, 1.2, 1.7, .83, STEEL, bottom=False)
    m.box(6.1, .6, PENTHOUSE, 2.7, 1.8, .8, CONCRETE, top=STEEL, bottom=False)


def build(m):
    base(m)
    frame(m)
    crown(m)
