"""Sri Sri Radha Gopinath Temple, 7 K. M. Munshi Marg, Mumbai.

The carved entrance front lies on the negative Y side. The set-back wing is
at its left. Only the roof outline is measured. Heights are estimates.
"""
from math import cos, pi, sin

import mapbox_earcut as earcut
import numpy as np

from art import edges, glass, warm

EAVES = [(-15.92, -2.24), (-8.26, -2.24), (-8.26, -10.83),
         (15.92, -10.83), (15.92, 10.85), (-15.92, 10.85)]
GROUND = [[-17.1, -3.5], [-9.5, -3.5], [-9.5, -12.1],
          [17.1, -12.1], [17.1, 12.0], [-17.1, 12.0]]

PLACE = dict(name="Sri Sri Radha Gopinath Temple", at=[72.80993703, 18.95775143],
             angle=74.6, group="attraction", view=[0, -2, 5, 19.75, 57, -42], detail=52,
             replace=[EAVES], lot=dict(ground=GROUND, surface="plaza"))

STONE = "dcae90"
CARVED = "cb9a79"
TRIM = "e6c0a2"
SHADE = "8d624b"
LATTICE = "94674f"
JALI = "5e4236"
SIGN = "553a2f"
SOFFIT = "b98868"
DARK = glass("3a3433")
LAMP = warm("d99a5c")
TILE = "a4614c"
TERRACE = "c7a48c"
PAVING = "bfa795"

# Outer face of the upper floor, 0.9 m inside the eaves.
UPPER = [(-15.02, -1.34), (-7.36, -1.34), (-7.36, -9.93),
         (15.02, -9.93), (15.02, 9.95), (-15.02, 9.95)]
# Rooms behind the open verandah and porch.
CORE = [(-15.02, .16), (-4.9, .16), (-4.9, -6.3),
        (15.02, -6.3), (15.02, 9.95), (-15.02, 9.95)]
HALL = [(-15.02, .16), (-5.75, .16), (-5.75, -8.05),
        (15.02, -8.05), (15.02, 9.95), (-15.02, 9.95)]
FLOOR, EAVE, DECK, PARAPET = 5.95, 9.9, 10.35, 11.3


def cusps(s, z, width, height, detail):
    """Left to right along a foiled arch, from springing to springing."""
    n, foils = (28, 7) if detail else (6, 0)
    path = []
    for i in range(n+1):
        t = pi*(1-i/n)
        r = 1-.13*(1-abs(sin(foils*t))) if foils and 0 < i < n else 1
        path.append((s+width/2*r*cos(t), z+height*r*sin(t)))
    return path


def bay(m, face, left, right, z, top, width, spring, crown, tint=STONE, out=0, depth=.42):
    """A wall panel with a real arched opening."""
    s = (left+right)/2
    opening = [(s-width/2, z), *cusps(s, spring, width, crown-spring, m.detail), (s+width/2, z)]
    outline = [(left, z), *opening, (right, z), (right, top), (left, top)]
    points = np.array(outline, dtype=np.float64)
    at = [face.pt(u, v, out) for u, v in outline]
    for i, j, k in earcut.triangulate_float64(points, np.array([len(points)], np.uint32)).reshape(-1, 3):
        m.tri(at[i], at[j], at[k], tint)
    if m.detail:
        for a, b in zip(opening, opening[1:]):
            m.quad(face.pt(*a, out-depth), face.pt(*b, out-depth), face.pt(*b, out), face.pt(*a, out), SOFFIT)


def lattice(m, face, s, z, width, height, out, tint=TRIM, n=3):
    """Pierced stone rail. Crossed ribs in front of a darker panel."""
    face.panel(s, z, width, height, LATTICE, out)
    if not m.detail:
        return
    step, r = width/n, .035
    for i in range(n):
        a, b = s-width/2+i*step, s-width/2+(i+1)*step
        for u, v in ((a, b), (b, a)):
            low, high = (face.pt(u-r, z, out+.03), face.pt(u+r, z, out+.03)), \
                        (face.pt(v+r, z+height, out+.03), face.pt(v-r, z+height, out+.03))
            m.quad(low[0], low[1], high[0], high[1], tint)


def rail(m, face, left, right, z, height, out=0):
    s, width = (left+right)/2, right-left
    face.box(s, z, width, .16, height, STONE, out-.1, TRIM)
    lattice(m, face, s, z+.15, width-.24, height-.32, out+.01, n=max(2, round(width/.8)))


def arcade(m, face, ends, z, top, width, spring, crown, balcony=0, out=0):
    for i, (a, b) in enumerate(zip(ends, ends[1:])):
        bay(m, face, a, b, z, top, width, spring, crown, out=out)
        if balcony:
            rail(m, face, (a+b)/2-width/2-.03, (a+b)/2+width/2+.03, z, balcony, out+.05)
        if m.detail:
            for s in ((a+b)/2-width/2-.13, (a+b)/2+width/2+.13):
                x, y = face.xy(s, out+.05)
                m.column(x, y, z, .15, .32, TRIM, 6, .11)
                m.column(x, y, z+.32, .125, spring-z-.52, STONE, 6, .095, cap=False)
                m.column(x, y, spring-.2, .11, .24, TRIM, 6, .19)
    if m.detail:
        # Carved panel on each pier, framed by the plain edge of the stone.
        for i, s in enumerate(ends):
            edge = .28 if i == 0 else -.28 if i == len(ends)-1 else 0
            face.panel(s+edge, z+.28, .34, top-z-.62, CARVED, out+.03)
        for z1, h in ((top-.2, .2),):
            face.box(face.length/2 if out == 0 else (ends[0]+ends[-1])/2, z1,
                     ends[-1]-ends[0], .16, h, TRIM, out+.04)


def even(a, b, n):
    return [a+(b-a)*i/n for i in range(n+1)]


def rooms(m):
    m.prism(CORE, 0, 5.4, SHADE, cap=False)
    m.prism(HALL, FLOOR, EAVE, SHADE, cap=False)
    left, inner, front = [m.wall(CORE[i], CORE[i+1]) for i in range(3)]
    left2, inner2, front2 = [m.wall(HALL[i], HALL[i+1]) for i in range(3)]
    # Doors stay in the shadow of the arches. A few occupied bays are lit.
    for s, lit in zip(even(.63, 18.53, 4), (0, 1, 0, 1, 0)):
        front2.panel(max(s, .95), FLOOR+.05, 1.7, 2.75, LAMP if lit else DARK, .05)
    for s, lit in ((2.5, 0), (7.5, 1), (12.4, 0), (17.4, 0)):
        front.panel(s, .1, 1.7, 2.7, LAMP if lit else DARK, .05)
    for s, lit in ((1.45, 1), (3.8, 0), (6.3, 0)):
        left2.panel(s, FLOOR+.05, 1.1, 2.6, LAMP if lit else DARK, .05)
        left.panel(s, 3.15, 1.2, 1.5, LAMP if lit and s > 3.9 else DARK, .05)
    for s in (1.6, 4.3, 7.0):
        inner2.panel(s, FLOOR+.05, 1.2, 2.6, DARK, .05)
    inner.panel(3.2, .1, 2.0, 3.0, DARK, .05)


def wing(m):
    # Solid stone end of the galleries, facing the road.
    m.box(-14.93, -.6, 0, .18, 1.5, 5.4, STONE, top=False, bottom=False)
    m.box(-14.93, -.6, FLOOR, .18, 1.5, EAVE-FLOOR, STONE, top=False, bottom=False)
    face = m.wall(UPPER[0], UPPER[1])
    ends = even(0, face.length, 3)
    arcade(m, face, ends, 0, 2.95, 1.7, 1.55, 2.5)
    for a, b in zip(ends, ends[1:]):
        # Pierced screens close the ground arches.
        face.panel((a+b)/2, 0, 1.9, 2.6, JALI, -.38)
        if m.detail:
            for i in range(4):
                for u, v in ((i*.44, (i+1)*.44), ((i+1)*.44, i*.44)):
                    for j in range(3):
                        s, z = (a+b)/2-.88, .06+j*.78
                        m.quad(face.pt(s+u-.04, z, -.33), face.pt(s+u+.04, z, -.33),
                               face.pt(s+v+.04, z+.78, -.33), face.pt(s+v-.04, z+.78, -.33), CARVED)
    # Mezzanine gallery on a shallow projecting slab.
    face.box(face.length/2-.1, 2.95, face.length-.2, 1.5, .2, TRIM, .0)
    arcade(m, face, ends, 3.15, 5.4, 1.7, 4.2, 4.95)
    rail(m, face, 0, face.length-.2, 3.15, .72, .7)
    arcade(m, face, ends, FLOOR, EAVE, 1.75, 8.1, 9.15, .85)


def front(m):
    # Porch at ground level, well inside the overhanging verandah.
    porch = m.wall((-5.7, -7.95), (14.2, -7.95))
    arcade(m, porch, even(0, porch.length, 4), 0, 5.4, 2.75, 2.85, 4.35)
    side = m.wall((-5.7, -1.34), (-5.7, -7.95))
    arcade(m, side, [0, 2.3, 6.61], 0, 5.4, 1.65, 3.0, 4.2)
    end = m.wall((14.2, -7.95), (14.2, -6.3))
    end.panel(end.length/2, 0, end.length, 5.4, STONE, 0)
    # Brackets carry the first floor over the courtyard.
    for s in even(.25, porch.length-.25, 4):
        porch.box(s, 4.85, .5, 1.9, .55, TRIM, .96)
    for s in (.35, 2.3, 6.1):
        side.box(s, 4.85, .4, 1.55, .55, TRIM, .8)
    m.prism([(-15.18, -1.5), (-7.52, -1.5), (-7.52, -10.09), (15.18, -10.09),
             (15.18, 10.11), (-15.18, 10.11)], 5.4, FLOOR, TRIM, cap="a5795f", bottom=True)
    face = m.wall(UPPER[2], UPPER[3])
    # Three blank name boards on the edge of the floor slab.
    for s, w in ((7.0, 5.6), (11.7, 3.4), (16.4, 5.2)):
        face.box(s, 5.42, w, .1, .5, SIGN, .22)
    arcade(m, face, even(0, face.length, 5), FLOOR, EAVE, 3.0, 7.95, 9.25, .9)
    left = m.wall(UPPER[1], UPPER[2])
    arcade(m, left, even(0, left.length, 3), FLOOR, EAVE, 1.9, 8.0, 9.2, .9)
    right = m.wall((15.02, -9.93), (15.02, -6.3))
    arcade(m, right, [0, right.length], FLOOR, EAVE, 1.9, 8.0, 9.2, .9)


def plain_sides(m):
    """The north and rear walls are not visible in the references."""
    for j, (a, b) in enumerate(((CORE[3], CORE[4]), (CORE[4], CORE[5]), (CORE[5], CORE[0]))):
        face = m.wall(a, b)
        face.panel(face.length/2, 0, face.length, 5.4, STONE, .02)
        face.panel(face.length/2, FLOOR, face.length, EAVE-FLOOR, STONE, .02)
        n = (5, 9, 3)[j]
        for floor, z in enumerate((1.05, 6.8)):
            for i in range(n):
                s = face.length*(i+.5)/n
                lit = (i*5+floor*3+j*4) % 11 < 2
                if m.detail:
                    face.panel(s, z-.12, 1.64, 2.42, TRIM, .045)
                    face.box(s, z-.2, 1.8, .26, .12, TRIM, .1)
                face.arch(s, z, 1.3, 2.1, LAMP if lit else DARK, .07, 8 if m.detail else 4)
        if m.detail:
            for s in even(.3, face.length-.3, n):
                face.box(s, .0, .36, .2, 5.4, CARVED, .06)
                face.box(s, FLOOR, .36, .2, EAVE-FLOOR, CARVED, .06)


def chhatri(m, x, y, z):
    m.box(x, y, z, 1.2, 1.2, .3, TRIM)
    for u in (-.48, .48):
        for v in (-.48, .48):
            m.box(x+u, y+v, z+.3, .17, .17, 1.0, STONE, top=False, bottom=False)
    m.box(x, y, z+1.3, 1.62, 1.62, .13, TRIM)
    m.dome(x, y, z+1.43, .62, .62, STONE, 12 if m.detail else 6, 5 if m.detail else 2)
    m.column(x, y, z+2.0, .08, .36, TRIM, 6, 0)


def pavilion(m, face):
    """Triple-arched roof kiosk with a curved canopy over the main entrance."""
    s, w, z = face.length/2, 5.4, DECK
    back = 1.7
    face.box(s, z, w+.3, back+.3, .5, TRIM, -back/2)
    face.panel(s, z+.5, w-.2, 1.65, JALI, -.7)
    for end, a, b in ((-1, s-w/2, s-w/2), (1, s+w/2, s+w/2)):
        face.box(a, z+.5, .25, back, 1.7, STONE, -back/2)
    arcade(m, face, even(s-w/2, s+w/2, 3), z+.5, z+2.2, 1.15, z+1.35, z+1.95)
    n = 14 if m.detail else 6
    curve = [(s-(w/2+.35)*cos(pi*i/n), z+2.2+1.15*sin(pi*i/n)) for i in range(n+1)]
    for (a, za), (b, zb) in zip(curve, curve[1:]):
        m.quad(face.pt(a, z+2.1, .3), face.pt(b, z+2.1, .3), face.pt(b, zb, .3), face.pt(a, za, .3), STONE)
        m.quad(face.pt(b, z+2.1, -back), face.pt(a, z+2.1, -back), face.pt(a, za, -back), face.pt(b, zb, -back), STONE)
        m.quad(face.pt(a, za, .3), face.pt(b, zb, .3), face.pt(b, zb, -back), face.pt(a, za, -back), TRIM)
        if m.detail:
            m.beam(face.pt(a, za, .32), face.pt(b, zb, .32), .09, TRIM, 5)
    for t in (-.5, -.25, 0, .25, .5):
        x, y = face.xy(s+t*w*.8, -.5)
        top = z+2.2+1.15*(1-(t*w*.8/(w/2+.35))**2)**.5
        m.column(x, y, top-.05, .14, .5, TRIM, 6 if m.detail else 4, 0)


def roof(m):
    # Sloping stone shade, open underneath, then the parapet of the terrace.
    m.prism(EAVES, 9.72, 9.88, TRIM, cap=False, bottom=True)
    m.sides(EAVES, 9.88, UPPER, DECK, CARVED)
    m.cap(UPPER, DECK, TERRACE)
    for i, (a, b) in enumerate(edges(UPPER)):
        face = m.wall(a, b)
        if m.detail:
            n = round(face.length/1.35)
            for s in even(.2, face.length-.2, n):
                face.box(s, 9.45, .16, .75, .3, CARVED, .4)
        spans = [(0, face.length)]
        if i == 2:
            spans = [(0, face.length/2-2.8), (face.length/2+2.8, face.length)]
        for u, v in spans:
            n = max(1, round((v-u)/2.4))
            face.box((u+v)/2, DECK, v-u, .18, PARAPET-DECK, STONE, -.1, TRIM)
            for p, q in zip(even(u, v, n), even(u, v, n)[1:]):
                lattice(m, face, (p+q)/2, DECK+.2, q-p-.36, .55, .005)
    main = m.wall(UPPER[2], UPPER[3])
    pavilion(m, main)
    for x, y in ((-6.55, -9.12), (14.21, -9.12)):
        m.box(x, y, DECK, 1.2, 1.2, .95, STONE, top=False, bottom=False)
        chhatri(m, x, y, PARAPET)
    # Low hipped tile roof of the hall, set back behind the parapet.
    m.prism([(-5.6, -5.6), (13.2, -5.6), (13.2, 8.3), (-5.6, 8.3)], DECK, 11.15, STONE, cap=False)
    a, b, c, d = [(-6.1, -6.1, 11.1), (13.7, -6.1, 11.1), (13.7, 8.8, 11.1), (-6.1, 8.8, 11.1)]
    e, f = (.6, 1.35, 13.75), (7.0, 1.35, 13.75)
    m.quad(a, b, f, e, TILE)
    m.tri(b, c, f, TILE)
    m.quad(c, d, e, f, TILE)
    m.tri(d, a, e, TILE)
    if m.detail:
        for p, q in ((a, e), (d, e), (b, f), (c, f), (e, f)):
            m.beam(p, q, .11, "8d4e3e", 5)


def lamps(m):
    for x in (-.7, 4.25, 9.2):
        m.light(x, -9.1, 4.3, 4.6, "ffc98a")
    m.light(3.83, -8.3, 8.9, 5.2, "ffc98a")
    m.light(-11.2, -1.0, 8.7, 4.0, "ffc98a")


def build(m):
    rooms(m)
    wing(m)
    front(m)
    plain_sides(m)
    roof(m)
    lamps(m)
    # Stone floor of the porch, one shallow step above the courtyard.
    m.box(4.65, -7.6, .01, 20.7, 2.6, .13, PAVING, bottom=False)
    m.box(-5.3, -3.05, .01, .9, 6.4, .13, PAVING, bottom=False)
