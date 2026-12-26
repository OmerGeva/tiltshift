"""8 Bishopsgate, four stacked office blocks beside Leadenhall Street."""
from math import hypot
from art import ashlar, clear_glass, glass, leaf, metal, pavers, warm


# Metres from the site centre, east and north. The street edges follow the OS outline.
STONE = [(-28.8, -34.4), (5, -30.8), (7.7, -8.6), (-25.4, -11.4)]
FOOT = [(-23.4, -11.2), (7.7, -8.6), (8.8, 9.9), (29.4, 11.2), (34.7, 31.8), (-11.9, 34.2)]
MID = [(-32.8, -10.5), (8, -7.6), (8.8, 9.9), (29.4, 11.2), (34.7, 31.8), (-17.4, 34.4)]
HIGH = [(-27.1, 10.4), (29.2, 11.4), (34.4, 31.6), (-21, 34.2)]
CROWN = [(-27.6, 16.2), (30.9, 17), (34, 31.3), (-22.9, 34.3)]
OUTLINE = [(-28.8, -34.4), (5, -30.8), (7.7, -8.6), (8.8, 9.9), (29.4, 11.2),
           (34.7, 31.8), (-11.9, 34.2), (-23.4, -11.2), (-25.4, -11.4)]
GROUND = [(-29.8, -35.3), (5.9, -31.6), (8.7, -8.7), (9.7, 9), (30.2, 10.3),
          (35.9, 32.7), (-12.7, 35.2), (-24.2, -10.3), (-26.3, -10.5)]

PLACE = dict(name="8 Bishopsgate", at=[-0.083433, 51.5137764], group="attraction", angle=0,
             view=[0, 4, 92, 16.95, 58, 66], detail=62, replace=[OUTLINE],
             lot=dict(ground=GROUND, surface="plaza"))

STOREY6, SHOULDER, SHELF, TOP = 23.5, 98.5, 183.5, 203.8
LIME = ashlar("d9cebc")
LIME_EDGE = ashlar("e6dccb")
SHADE = glass("40535f")
BASE = glass("5d7681")
FINNED = glass("6f8d9a")
SMOOTH = glass("8fb0bf")
PALE = glass("a5bdc6")
BAND = metal("aebdc3")
FIN = metal("d5dee0")
JOINT = metal("829ba6")
CLAD = metal("7b8a93")
SOFFIT = metal("5c6469")
LOUVRE = metal("4d565c")
ROOF = pavers("bdbdb6")
PLANT = metal("9aa3a7")
GREEN = leaf("71845a")
RAIL = clear_glass("bfd8de")
YELLOW = metal("e1bd2f")
ROOMS = [warm("8ea5ad"), warm("869fa9"), warm("98a9ab")]


def inset(ring, d):
    """Shift every edge of a counterclockwise outline inward by d."""
    lines = []
    for (x, y), (u, v) in zip(ring, ring[1:]+ring[:1]):
        n = hypot(u-x, v-y)
        a, b = (u-x)/n, (v-y)/n
        lines.append((x-b*d, y+a*d, a, b))
    out = []
    for (x, y, a, b), (u, v, c, e) in zip(lines[-1:]+lines[:-1], lines):
        t = ((u-x)*e-(v-y)*c)/(a*e-b*c)
        out.append((x+a*t, y+b*t))
    return out


def occupied(face, floor, bay, share):
    """Stable room choice. Neighbouring desks tend to share a light."""
    n = (face*7919+floor*104729+(bay//2)*1299709+(floor*bay//2)*611) % 1009
    return n*100 < share*1009 and (bay*5+floor*3+face) % 4 != 0


def rooms(face, j, z, floors, storey, module, share, out=.06):
    n = round(face.length/module)
    w = face.length/n
    for f in range(floors):
        for i in range(n):
            if occupied(j, f, i, share):
                face.panel((i+.5)*w, z+f*storey+.85, w*.8, storey*.56, ROOMS[(i+f+j) % 3], out)


def bands(face, z, floors, storey, height, tint, out=.09):
    for f in range(floors+1):
        face.panel(face.length/2, min(z+f*storey, z+floors*storey-height), face.length, height, tint, out)


def mullions(face, z, h, module, width, tint, out):
    n = round(face.length/module)
    for i in range(1, n):
        face.panel(face.length*i/n, z, width, h, tint, out)


def balustrade(m, ring, z, skip=()):
    for j, face in enumerate(m.walls(inset(ring, .25))):
        if j not in skip:
            face.panel(face.length/2, z, face.length, 1.15, RAIL, 0)
            if m.detail:
                face.box(face.length/2, z+1.13, face.length, .09, .08, FIN)


def cradle(m, x, y, z, reach, high):
    """Roof cradle, parked low. Yellow arm on a short mast."""
    m.box(x, y, z, 2.3, 1.8, .7, YELLOW, bottom=False)
    m.box(x, y, z+.7, .75, .75, high-1.25, YELLOW, bottom=False)
    m.beam((x+1.7, y, z+high-.35), (x-reach, y-.9, z+high-.35), .3, YELLOW, 4)


def podium(m):
    """Glass floors tucked beneath the Bishopsgate overhang."""
    m.prism(FOOT, 0, STOREY6, BASE, cap=False)
    for j, face in enumerate(m.walls(FOOT)):
        s = face.length/2
        if j == 5:
            face.panel(s, 0, face.length, 6.1, SHADE, .05)
            bands(face, 6.1, 4, 4.35, .55, BAND)
            rooms(face, 2, 6.1, 4, 4.35, 3, 26)
            mullions(face, 6.1, STOREY6-6.1, 3 if m.detail else 6, .16, FIN, .13)
            for i in range(6):
                face.box(face.length*(i+.5)/6, 0, .8, .8, 6.1, CLAD, .45)
            for i in (1, 2, 4):
                face.panel(face.length*(i+1)/6, .4, 4.6, 3.9, warm("a69b85"), .1)
            m.light(*face.xy(s, 2.2), 4, 15, "ffdcab")
        elif j in (2, 3):
            bands(face, 0, 5, 4.7, .6, CLAD)
        elif j == 4:
            face.panel(s, 0, face.length, STOREY6, CLAD, .05)


def corner(m):
    """Deep limestone grid, open at street level, with two glass floors on top."""
    low, high, rows = 5.8, 33.6, 7
    storey = (high-low)/rows
    core = inset(STONE, 2.6)
    m.prism(core, 0, low, SHADE, cap=False)
    m.cap(STONE[::-1], low, LIME)
    m.prism(inset(STONE, .62), low, high, glass("536d7b"), cap=ROOF)
    for j, face in enumerate(m.walls(STONE)):
        s = face.length/2
        if j == 2:
            continue
        n = (12, 8, 0, 8)[j]
        w = face.length/n
        glazed = inset(STONE, .62)
        back = m.wall(glazed[j], glazed[(j+1) % 4])
        for i in range(n+1):
            at = min(max(i*w, .34), face.length-.34)
            face.box(at, low, .68, .66, high-low+.5, LIME, -.33)
        for f in range(rows+1):
            face.box(s, low+f*storey-(0 if f == 0 else .33), face.length-.1, .56, .7, LIME_EDGE, -.34)
        for f in range(rows):
            for i in range(n):
                if occupied(j+3, f, i, 27):
                    at = (i+.5)*w*back.length/face.length
                    back.panel(at, low+f*storey+.6, w-.95, storey-1.2, ROOMS[(i+f) % 3], .06)
                if m.detail:
                    at = (i+.5)*w*back.length/face.length
                    back.panel(at+w*.22, low+f*storey+.4, .08, storey-.75, LOUVRE, .1)
        if j != 1:
            for i in range(0, n+1, 2):
                face.box(min(max(i*w, .6), face.length-.6), 0, 1.15, 1.15, low, LIME, -.6)
            shop = m.wall(core[j], core[(j+1) % 4])
            for i in range(n//2):
                if i % 3 != 1:
                    shop.panel(shop.length*(i+.5)/(n//2), .5, 3.3, 3.8, warm("a59882"), .07)
            m.light(*face.xy(s, .4), 3.6, 12, "ffdca8")
    upper = inset(STONE, 2.5)
    m.prism(upper, high, 40, PALE, cap=ROOF)
    for j, face in enumerate(m.walls(upper)):
        if j == 2:
            continue
        bands(face, high, 2, 3.2, .3, FIN)
        rooms(face, j+7, high, 2, 3.2, 3, 22)
        if m.detail:
            mullions(face, high, 6.4, 3, .1, FIN, .12)
    balustrade(m, STONE, high+.5, (2,))
    balustrade(m, upper, 40, (2,))
    m.box(-2.4, -21.5, 40, 8, 7, 1.6, PLANT, .1, bottom=False)
    for x, y, w, d in ((-17.5, -25.8, 8, 2.2), (-17, -18, 7, 2.6), (-8.6, -26, 2.6, 3.4)):
        m.box(x, y, 40, w, d, .5, GREEN, .1, bottom=False)
    cradle(m, -11.5, -20, 40, 5.4, 3.3)


def middle(m):
    """Narrow vertical fins and a braced frame. This block leans over the pavement."""
    floors = 20
    storey = (SHOULDER-STOREY6)/floors
    m.prism(MID, STOREY6, SHOULDER-.4, FINNED, cap=ROOF)
    m.cap(MID[::-1], STOREY6, SOFFIT)
    for j, face in enumerate(m.walls(MID)):
        s = face.length/2
        if j == 4:
            face.panel(s, STOREY6, face.length, SHOULDER-STOREY6, CLAD, .05)
            for f in range(0, floors, 2):
                face.panel(face.length-3.2, STOREY6+f*storey+.8, 3.8, 2.2, FINNED, .1)
            continue
        bands(face, STOREY6, floors, storey, .48, BAND)
        rooms(face, j, STOREY6, floors, storey, 3, 16)
        if j in (0, 5):
            # Four-storey diagonals show faintly behind the double skin.
            bays = 4
            for i in range(bays):
                for k in range(5):
                    a, b = face.length*i/bays, face.length*(i+1)/bays
                    if (i+k) % 2:
                        a, b = b, a
                    z = STOREY6+k*4*storey
                    if m.detail:
                        left, right = min(a, b), max(a, b)
                        p, q = (z, z+4*storey) if a < b else (z+4*storey, z)
                        m.quad(face.pt(left, p, .05), face.pt(right, q, .05),
                               face.pt(right, q+.42, .05), face.pt(left, p+.42, .05), JOINT)
            n = 2*round(face.length/6)
            for i in range(n+1):
                if m.detail:
                    face.box(face.length*i/n, STOREY6, .16, .3, SHOULDER-STOREY6, FIN, .16)
                elif i % 2 == 0:
                    face.panel(face.length*i/n, STOREY6, .24, SHOULDER-STOREY6, FIN, .2)
        else:
            mullions(face, STOREY6, SHOULDER-STOREY6, 3 if m.detail else 6, .14, FIN, .15)
    balustrade(m, MID, SHOULDER-.4, (3, 4))
    for x, y, w, d in ((-20, -5.6, 14, 2.6), (-2, -4.5, 12, 2.5), (-23.5, 2.8, 4, 6),
                       (-6, 3.4, 15, 2.4), (4.7, 2.5, 2, 6)):
        m.box(x, y, SHOULDER-.4, w, d, .55, GREEN, .07, bottom=False)
        if m.detail:
            for i in range(3):
                m.ellipsoid(x+(i-1)*w*.3, y, SHOULDER+.65, .9, .8, .9, GREEN, 6, 3)


def high(m):
    """The slim upper slab has a smooth skin with nearly square panes."""
    floors = 22
    storey = (SHELF-SHOULDER)/floors
    m.prism(HIGH, SHOULDER, SHELF-.4, SMOOTH, cap=ROOF)
    m.cap(HIGH[::-1], SHOULDER, SOFFIT)
    for j, face in enumerate(m.walls(HIGH)):
        s = face.length/2
        if j == 2:
            # The full-height lift core sits against the northern neighbour.
            face.panel(s-7, SHOULDER, face.length-14, SHELF-SHOULDER, CLAD, .06)
            for f in range(1, floors, 2):
                face.panel(face.length-17.5, SHOULDER+f*storey+.7, 2.6, 2.3, SHADE, .1)
            end = m.wall(face.xy(face.length-14), face.xy(face.length))
            bands(end, SHOULDER, floors, storey, .34, BAND)
            continue
        bands(face, SHOULDER, floors, storey, .34, FIN)
        if j == 1:
            face.panel(face.length*.77, SHOULDER, face.length*.46, SHELF-SHOULDER, CLAD, .12)
            for f in range(0, floors, 4):
                for i in range(4):
                    face.panel(face.length*(.62+i*.075), SHOULDER+f*storey+.7, .5, storey*2.1, LOUVRE, .16)
            face = m.wall(face.a, face.xy(face.length*.54))
        rooms(face, j+11, SHOULDER, floors, storey, 3.8, 17)
        mullions(face, SHOULDER, SHELF-SHOULDER, 3.8 if m.detail else 7.6, .1, JOINT, .12)
    balustrade(m, HIGH, SHELF-.4, (2,))


def crown(m):
    """A dark joint, slotted plant floors, then the public gallery."""
    m.prism(inset(CROWN, 1.4), SHELF-.4, SHELF+1.3, LOUVRE, cap=False)
    m.cap(CROWN[::-1], SHELF+1.3, SOFFIT)
    m.prism(CROWN, SHELF+1.3, 201.8, PALE, cap=ROOF)
    for j, face in enumerate(m.walls(CROWN)):
        s = face.length/2
        face.panel(s, SHELF+1.3, face.length, 9.6, metal("aeb9bd"), .05)
        n = round(face.length/(2.4 if m.detail else 3.6))
        for i in range(n):
            face.panel(face.length*(i+.5)/n, SHELF+3, .85 if m.detail else 1.2, 6.5, LOUVRE, .1)
        for z, h in ((SHELF+1.3, .4), (SHELF+10.7, .4), (201.3, .5)):
            face.panel(s, z, face.length, h, FIN, .13)
        if j != 2:
            count = round(face.length/4)
            for i in range(count):
                if (i*7+j*3) % 5 < 2:
                    face.panel(face.length*(i+.5)/count, SHELF+11.7, 3.2, 4.4, warm("b5bdb5"), .07)
        mullions(face, SHELF+11.1, 201.3-SHELF-11.1, 4, .14, FIN, .16)
        # Clear screen around the open roof reaches the consented summit.
        face.panel(s, 201.8, face.length, TOP-201.8, RAIL, -.08)
        if m.detail:
            face.box(s, TOP-.12, face.length, .12, .12, FIN, -.08)
            for i in range(1, n, 2):
                face.panel(face.length*i/n, 201.8, .08, 1.9, FIN, -.04)
    m.box(17, 26, 201.8, 17, 6.5, 1.5, PLANT, -.03, bottom=False)
    m.box(-15, 27, 201.8, 7, 5, 1.2, PLANT, -.03, bottom=False)
    if m.detail:
        for i in range(5):
            m.box(10.6+i*3.2, 26.2, 203.3, 2.2, 4.8, .12, LOUVRE, -.03, bottom=False)
    cradle(m, -4, 24, 201.8, 7.5, 4.2)


def build(m):
    podium(m)
    corner(m)
    middle(m)
    high(m)
    crown(m)
