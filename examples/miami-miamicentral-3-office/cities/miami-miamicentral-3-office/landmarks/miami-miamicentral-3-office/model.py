"""3 MiamiCentral, 161 NW 6th Street, Miami.

A rounded garage wrapped in perforated metal, crowned by a white trellis.
Five glazed office floors rise from its south side. Their southeast corner
runs down to the pavement, where the east face bends outward.

+X runs along NW 6th Street, which is on the negative Y side. Levels are
metres above the median ground around the block in the 2024 USGS survey.
"""
from math import cos, sin, pi, hypot
from art import glass, lit, metal, pavers, warm, window

OUTLINE = [(-49.7, -38.3), (11.5, -38.3), (11.5, -34.4), (25.5, -34.4), (20.9, -19),
           (20.9, -17), (31.9, -17), (31.9, 38.3), (-49.7, 38.3)]
PLACE = dict(
    name="3 MiamiCentral", at=[-80.1973, 25.7803], angle=2, group="attraction",
    view=[-8, -2, 17, 18.62, 58, -40], anchor=[-12, -17, 54], detail=95,
    replace=[OUTLINE],
    lot=dict(ground=[-53.8, -42.8, 33, 39.4], surface="plaza"),
)

WHITE = "eceeec"
SOFFIT = "dcdfdd"
SCREEN = metal("93a4b1")
TONES = [metal("8799a8"), metal("a0afba"), metal("7a90a1")]
SEAM = metal("b9c3ca")
SHADE = "39424a"
CONCRETE = "b9b8b2"
DECK = "c3c1bb"
RAMP = "aaa9a4"
BLUE = glass("2a537c")
PANE = glass("345166")
BAND = metal("cdd4d7")
RED = "bd2a2c"
BLANK = "aaa69e"
YELLOW = "e8c22e"
ROOMS = (warm("40617f"), window("3b5f82"), warm("4a6780"))

BASE, SKIN, ROOF, CROWN = 5.75, 26.6, 47.6, 27.9
FLOOR = (SKIN - 6.6) / 6
TALL = (ROOF - SKIN) / 5
CX, CY = -44.7, -33.3             # centre of the rounded southwest corner


def corner(r, n):
    """Southwest curve from the west face round to the south face."""
    return [(CX + r * cos(pi + pi / 2 * i / n), CY + r * sin(pi + pi / 2 * i / n))
            for i in range(n + 1)]


def noise(*v):
    a = 2166136261
    for i in v:
        a = ((a ^ (int(i) + 101)) * 16777619) & 0xffffffff
        a ^= a >> 13
    return (a * 2654435761 & 0xffffffff) >> 12


def rect(m, face, a, b, z, top, paint, out=0.):
    m.quad(face.pt(a, z, out), face.pt(b, z, out), face.pt(b, top, out), face.pt(a, top, out), paint)


# --- Garage -----------------------------------------------------------------

def screen(m, a, b, seed, z=6.6, gap=None):
    """One face of the metal skin. `gap` is an opening: start, end, sill, head."""
    f = m.wall(a, b)
    if gap:
        s0, s1, z0, z1 = gap
        for p in ((0, s0, z, SKIN), (s1, f.length, z, SKIN), (s0, s1, z, z0), (s0, s1, z1, SKIN)):
            rect(m, f, *p, SCREEN)
    else:
        rect(m, f, 0, f.length, z, SKIN, SCREEN)
    if not m.detail or f.length < 3:
        return
    n = round(f.length / 1.3)
    w = f.length / n
    # Soft patches of denser and lighter perforation, original to this model.
    for j in range(11):
        lo, hi = z + (SKIN - z) * j / 11, z + (SKIN - z) * (j + 1) / 11
        run = None
        for i in range(n + 1):
            wave = (sin(i * .34 + j * .55 + seed) + sin(i * .17 - j * .8 + seed * 2.1)
                    + .55 * sin(i * 1.9 + j * 2.3))
            tone = None if i == n or abs(wave) < .8 else 1 if wave < 0 else 0 if wave < 1.4 else 2
            if i < n and gap and gap[0] - w < i * w < gap[1] and gap[2] - 1.5 < (lo + hi) / 2 < gap[3] + 1.5:
                tone = None
            if run and run[1] != tone:
                rect(m, f, run[0] * w, i * w, lo, hi, TONES[run[1]], .05)
                run = None
            if tone is not None and run is None:
                run = i, tone
    for i in range(1, n):
        s = i * w
        if gap and gap[0] - .2 < s < gap[1] + .2:
            for lo, hi in ((z, gap[2] - .3), (gap[3] + .3, SKIN)):
                rect(m, f, s - .035, s + .035, lo, hi, SEAM, .1)
        else:
            rect(m, f, s - .035, s + .035, z, SKIN, SEAM, .1)


def garage(m):
    n = 8 if m.detail else 5
    curve = corner(5, n)
    screen(m, (-49.7, 32.3), (-49.7, CY), 1, gap=(3.3, 32.3, 10.8, 23.3))
    for p, q in zip(curve, curve[1:]):
        screen(m, p, q, 1)
    screen(m, (CX, -38.3), (11.5, -38.3), 2)
    screen(m, (11.5, -38.3), (11.5, -34.4), 3)
    screen(m, (31.9, -14.2), (31.9, 38.3), 4, 5.9)
    screen(m, (31.9, 38.3), (-46, 38.3), 5, 5.9)
    if m.detail:
        for p in curve:
            m.beam((*p, 6.6), (*p, SKIN), .07, SEAM, 3)

    # Notch walls behind the northwest stair
    rect(m, m.wall((-46, 38.3), (-46, 32.3)), 0, 6, 0, SKIN, WHITE)
    rect(m, m.wall((-46, 32.3), (-49.7, 32.3)), 0, 3.7, 6.6, SKIN, WHITE)
    m.box(-47.85, 32.05, 0, 3.7, .5, 6.6, WHITE)

    # Open west bays: dark interior, parking decks and columns in a white frame
    w = m.wall((-49.7, 29), (-49.7, 0))
    rect(m, w, 0, 29, 10.8, 23.3, SHADE, -3.2)
    for z in (10.8, 14.1, 17.4, 20.7):
        m.box(-47.9, 14.5, z - .25, 3.1, 29, .3, CONCRETE)
        if z > 11:
            m.box(-49.25, 14.5, z + .05, .16, 29, .85, "8b9194", bottom=False)
    m.box(-47.9, 14.5, 23.3, 3.1, 29, .2, CONCRETE, top=False)
    for y in (0, 29):
        m.box(-47.9, y + (.1 if not y else -.1), 10.8, 3.4, .2, 12.5, CONCRETE, top=False, bottom=False)
    for y in (7.25, 14.5, 21.75):
        m.box(-48.6, y, 10.8, .7, .7, 12.5, CONCRETE, top=False, bottom=False)
    for k, z in enumerate((11.1, 14.4, 17.7, 21)):
        for i in range(4):
            if noise(k, i, 5) % 3 == 0:
                rect(m, w, 7.25 * i + 1.6, 7.25 * i + 5.7, z + 1.55, z + 1.95, warm("8d8a7c"), -3.1)
    for a, b, z0, z1 in ((-.45, 29.45, 10.3, 10.8), (-.45, 29.45, 23.3, 23.8),
                         (-.45, 0, 10.8, 23.3), (29, 29.45, 10.8, 23.3)):
        w.box((a + b) / 2, z0, b - a, .42, z1 - z0, WHITE, .12)

    # South banner band, left blank above its white ledge
    s = m.wall((CX, -38.3), (11.5, -38.3))
    rect(m, s, 6, s.length, 10.5, 13.75, BLANK, .16)
    s.box(3 + s.length / 2, 10.05, s.length - 6 + .2, .4, .45, WHITE, .12)
    if m.detail:
        for i in range(1, 10):
            rect(m, s, 6 + i * 5.02 - .05, 6 + i * 5.02 + .05, 10.5, 13.75, SEAM, .2)
    e = m.wall((11.5, -38.3), (11.5, -34.4))
    rect(m, e, 0, 3.9, 10.5, 13.75, BLANK, .16)
    e.box(1.95, 10.05, 3.9, .4, .45, WHITE, .12)

    coping(m, curve)
    deck(m)


def coping(m, curve):
    """White band above the skin, 1.1 metres wide on top."""
    inner = [(CX + (x - CX) * 3.9 / 5, CY + (y - CY) * 3.9 / 5) for x, y in curve]
    out = [(-49.85, 32.3), *[(x - .12, y - .12) for x, y in curve], (11.6, -38.45)]
    ins = [(-48.6, 32.3), *inner, (11.6, -37.2)]
    for i in range(len(out) - 1):
        a, b, c, d = out[i], out[i + 1], ins[i + 1], ins[i]
        m.quad((*a, SKIN - .1), (*b, SKIN - .1), (*b, CROWN), (*a, CROWN), WHITE)
        m.quad((*a, CROWN), (*b, CROWN), (*c, CROWN), (*d, CROWN), WHITE)
        m.quad((*c, SKIN), (*d, SKIN), (*d, CROWN), (*c, CROWN), WHITE)
    m.quad((11.6, -38.45, SKIN - .1), (11.6, -34.5, SKIN - .1), (11.6, -34.5, CROWN), (11.6, -38.45, CROWN), WHITE)
    m.quad((-48.6, 32.3, SKIN), (-49.85, 32.3, SKIN), (-49.85, 32.3, CROWN), (-48.6, 32.3, CROWN), WHITE)
    m.box(-26.5, 37.85, SKIN - .1, 39.2, 1.1, CROWN - SKIN + .1, WHITE)
    # Low parapets around the open parking deck
    m.box(12.5, 38.15, SKIN - .1, 38.9, .4, .35, WHITE, bottom=False)
    m.box(31.75, 12.05, SKIN - .1, .4, 52.5, .35, WHITE, bottom=False)


def deck(m):
    hole = [(-29.6, 1.2), (20, 1.2), (20, 18.4), (-29.6, 18.4)]
    outline = [(-49.6, CY), *corner(4.9, 4)[1:], (11.4, -38.2), (11.4, -34), (20.5, -34), (20.5, -9.4),
               (31.8, -9.4), (31.8, 38.2), (-45.9, 38.2), (-45.9, 32.2), (-49.6, 32.2)]
    m.cap(outline, SKIN, DECK, [hole[::-1]])
    lo, hi = 23.75, SKIN
    m.quad((-29.6, 1.2, lo), (20, 1.2, hi), (20, 18.4, hi), (-29.6, 18.4, lo), RAMP)
    m.quad((-29.6, 18.4, lo), (-29.6, 1.2, lo), (-29.6, 1.2, hi), (-29.6, 18.4, hi), CONCRETE)   # west end
    m.tri((-29.6, 18.4, lo), (-29.6, 18.4, hi), (20, 18.4, hi), CONCRETE)
    m.tri((-29.6, 1.2, lo), (20, 1.2, hi), (-29.6, 1.2, hi), CONCRETE)
    m.box(-4.8, 18.55, SKIN, 49.6, .25, .3, WHITE, bottom=False)
    for x in (-34.75, 17.3):          # two lamps, each with four arms
        m.beam((x, 19, SKIN), (x, 19, 34.05), .12, "dfe2e1", 5)
        for a, b in ((2.3, .45), (.45, 2.3)):
            m.box(x, 19, 34.05, a, b, .22, "dfe2e1")
        m.light(x, 19, 33.9, 11, "ffe2b8", True)
    if m.detail:
        line = "e6e5df"
        for i in range(17):
            x = -26.5 + i * 2.7
            m.box(x, 33.2 if x > -6 else 28.6, SKIN + .03, .1, 4.8, .01, line, bottom=False)
            m.box(x, 22.2, SKIN + .03, .1, 4.8, .01, line, bottom=False)
        for i in range(15):
            m.box(28.9, -6 + i * 2.7, SKIN + .03, 5, .1, .01, line, bottom=False)


def trellis(m):
    """Flat white slats that lean out past the skin on struts."""
    n = 8 if m.detail else 4
    top = 29.62
    for i in range(9):
        d = .1 + i * .93
        north = [(-6.9, 39.3 - d), (-50.4 + d, 39.3 - d)]
        if d < 4:
            path = [*north, *corner(5.7 - d, n), (11.3, -39.0 + d)]
        else:
            path = [*north, (-50.4 + d, 1.3)]
        m.rail([(*p, top) for p in path], .11 if i else .15, WHITE, 4 if m.detail else 3)

    # Struts from the coping to the tips
    def strut(foot, tip, z=CROWN - .05):
        m.beam((*foot, z), (*tip, top - .15), .13, WHITE, 4 if m.detail else 3)
    for i in range(12):
        y = 31 - i * 5.8
        strut((-48.9, y), (-50.3, y))
        strut((-48.9, y), (-46.6 if y < 2 else -42.9, y))
    for i in range(10):
        x = -42 + i * 5.8
        strut((x, -37.5), (x, -38.9))
        strut((x, -37.5), (x, -35.2))
    for i in range(8):
        x = -46 + i * 5.5
        strut((x, 37.6), (x, 39.2))
        strut((x, 37.6), (x, 31.9), SKIN)
    if not m.detail:
        return
    # Fine cross blades give the edge its comb
    for i in range(52):
        y = 38.6 - i * 1.4
        w = 7.7 if y > 1.4 else 3.9
        m.box(-50.55 + w / 2, y, top + .1, w, .07, .09, WHITE, bottom=False)
    for i in range(27):
        m.box(-41.8 + i * 1.4, 35.55, top + .1, .07, 7.7, .09, WHITE, bottom=False)
    for i in range(40):
        m.box(-43.6 + i * 1.4, -37.1, top + .1, .07, 4.1, .09, WHITE, bottom=False)


# --- Street level -----------------------------------------------------------

def canopy(m):
    n = 9 if m.detail else 5
    arc = [(-45.75 + 7 * cos(pi + pi / 2 * i / n), -34.65 + 7 * sin(pi + pi / 2 * i / n)) for i in range(n + 1)]
    ring = [(-52.75, 31), *arc, (14.5, -41.65), (14.5, -34.5), (11.5, -34.5), (11.5, -34.45),
            (-46, -34.45), (-46, 31)]
    m.prism(ring, BASE, 6.6, WHITE, bottom=False)
    m.cap(ring[::-1], BASE, SOFFIT)
    if m.detail:                     # recessed downlights
        for i in range(9):
            m.box(-38 + i * 6, -39.8, BASE - .05, .4, .4, .04, lit("ffe6bd"), top=False)
        for i in range(10):
            m.box(-51, -30 + i * 6.4, BASE - .05, .4, .4, .04, lit("ffe6bd"), top=False)
    for i in range(4):
        m.light(-35 + i * 13.5, -39.4, 4.6, 8, "ffdba6")
    for i in range(4):
        m.light(-50.5, -25 + i * 15, 4.6, 8, "ffdba6")


def shopfront(m, a, b, bays, seed, solid=()):
    """Tall glazing with a clerestory. A few bays are lit after dark."""
    f = m.wall(a, b)
    w = f.length / bays
    rect(m, f, 0, f.length, .45, BASE, PANE)
    rect(m, f, 0, f.length, 0, .45, "c9c1b0")
    for i in range(bays):
        if noise(seed, i) % 9 < 4 and not any(p - .5 < (i + .5) * w < q + .5 for p, q in solid):
            rect(m, f, i * w + .06, (i + 1) * w - .06, .5, 4.0, ROOMS[noise(i, seed) % 3], .03)
    if m.detail:
        for i in range(bays + 1):
            rect(m, f, i * w - .05, i * w + .05, .45, BASE, BAND, .07)
        rect(m, f, 0, f.length, 4.05, 4.17, BAND, .09)
        rect(m, f, 0, f.length, 2.3, 2.38, BAND, .09)
    return f


def portal(m, f, s, w):
    """Deep white doorway. The sign rail stays blank."""
    for t in (-w / 2 + .2, w / 2 - .2):
        f.box(s + t, 0, .4, 1.5, 4.1, WHITE, .7)
    f.box(s, 4.1, w, 1.5, .55, WHITE, .7)
    rect(m, f, s - w / 2 + .4, s + w / 2 - .4, .06, 4.1, warm("77858a"), .12)
    if m.detail:
        for t in (-1.7, 0, 1.7):
            rect(m, f, s + t - .06, s + t + .06, .06, 3, BAND, .18)
        rect(m, f, s - w / 2 + .4, s + w / 2 - .4, 3, 3.14, BAND, .18)
    m.light(*f.xy(s, 1.8), 2.8, 6, "ffe0ae")


def street(m):
    canopy(m)
    # South shops, with the solid corner wall and the office doorway
    f = shopfront(m, (-36, -35.9), (11.5, -35.9), 25, 3, [(24, 31)])
    portal(m, f, 27.5, 6.6)
    m.prism([(-46.2, -32.5), (-44.6, -34.7), (-42, -35.9), (-36, -35.9), (-36, -33), (-46.2, -31)],
            0, BASE, WHITE, cap=False)
    for i in range(7):
        m.column(-31 + i * 6.6, -37.4, 0, .48, BASE, metal("b9c0c4"), 12 if m.detail else 7, cap=False)
    # West shop and doorway, then the long wall panel left blank
    f = shopfront(m, (-46.2, 0), (-46.2, -32.5), 17, 8, [(20.5, 28.5)])
    portal(m, f, 24.5, 7)
    f = m.wall((-46.2, 32.2), (-46.2, 0))
    rect(m, f, 0, 32.2, 0, BASE, PANE)
    rect(m, f, .5, 31.7, .35, 4.0, BLANK, .06)
    if m.detail:
        for i in range(1, 16):
            rect(m, f, i * 2 - .02, i * 2 + .02, .35, 4.0, "c1bdb4", .09)
            rect(m, f, i * 2 - .05, i * 2 + .05, 4.1, BASE, BAND, .07)
        for z in (1.25, 2.15, 3.1):
            rect(m, f, .5, 31.7, z, z + .04, "c1bdb4", .09)
    for y, w in ((-10, 9), (12, 8), (25, 6)):
        m.box(-47.6, y, 0, .8, w, .55, "d8d0bf", bottom=False)

    # North and east bases, with the yellow garage mouths
    f = m.wall((31.9, 38.3), (-46, 38.3))
    rect(m, f, 0, f.length, 0, 5.9, WHITE)
    for s in (17, 50):
        rect(m, f, s - 4.2, s + 4.2, .02, 4.3, SHADE, .05)
    f = m.wall((31.9, -14.2), (31.9, 38.3))
    rect(m, f, 0, f.length, 0, 5.9, WHITE)
    rect(m, f, 4, 12, .02, 4.6, SHADE, .05)
    f.box(3.8, 0, .4, .9, 4.6, YELLOW, .4)
    f.box(12.2, 0, .4, .9, 4.6, YELLOW, .4)
    f.box(8, 4.6, 8.8, .9, .45, YELLOW, .4)
    if m.detail:
        for i in range(4):
            rect(m, f, 17 + i * 8.5, 22.5 + i * 8.5, 1.2, 4.2, "c9ccca", .05)


def plaza(m):
    """Striped paving in front of the glazed corner, inside the lot."""
    m.cap([(11.5, -42.7), (32.9, -42.7), (32.9, -17), (20.9, -17), (20.9, -19), (25.5, -34.4), (11.5, -34.4)],
          .05, pavers("d6d5cf"))
    if m.detail:
        for i in range(9):
            y = -41.9 + i * .86
            m.box(22.2 + (i * 5 % 4 - 1.5) * 1.6, y, .06, 13 + (i * 7 % 5), .42, .02, pavers("9b9d9d"), bottom=False)
        for i in range(8):
            y = -33.2 + i * 1.15
            left = 25.7 - (y + 34.4) * .3
            m.box((left + 32.6) / 2, y, .06, 32.6 - left - (i % 3), .42, .02, pavers("9b9d9d"), bottom=False)


# --- Offices ----------------------------------------------------------------

def curtain_wall(m, a, b, bays, seed, foot=SKIN, sheltered=False):
    f = m.wall(a, b)
    w = f.length / bays
    rect(m, f, 0, f.length, foot, ROOF, BLUE)
    levels = [SKIN + TALL * i for i in range(6)]
    if foot < 1:
        levels = [6.6 + FLOOR * i for i in range(6)] + levels
    for k, z in enumerate(levels[:-1]):
        top = levels[k + 1]
        for i in range(bays):
            if noise(seed, k, i) % 100 < 15:
                rect(m, f, i * w + .06, (i + 1) * w - .06, z + .45, top - .4, ROOMS[noise(i, k, seed) % 3], .04)
    for z in levels:
        if not (sheltered and z == SKIN):
            t = min(z + .32, ROOF + .05)
            f.box(f.length / 2, z - .3, f.length + .1, .3, t - z + .3, BAND, .05)
    if foot < 1:
        for i in range(0, bays, 2):
            if noise(seed, i, 77) % 5 < 2:
                rect(m, f, i * w + .06, (i + 1) * w - .06, .3, 3.2, ROOMS[i % 3], .04)
        rect(m, f, 0, f.length, 0, .22, BAND, .06)
        if m.detail:
            for z in (1.7, 3.3, 4.9):
                rect(m, f, 0, f.length, z - .04, z + .04, BAND, .1)
    if m.detail:
        for i in range(1, bays):
            rect(m, f, i * w - .04, i * w + .04, foot, ROOF - .3, BAND, .09)


def offices(m):
    curtain_wall(m, (-45.1, -34.4), (11.5, -34.4), 38, 11)
    curtain_wall(m, (11.5, -34.4), (25.5, -34.4), 9, 12, 0)
    curtain_wall(m, (25.5, -34.4), (20.9, -19), 11, 13, 0)
    curtain_wall(m, (20.9, -19), (20.9, -17), 1, 14, 0)
    curtain_wall(m, (20.9, -17), (20.9, .9), 12, 15)
    curtain_wall(m, (20.9, .9), (-45.1, .9), 44, 16)
    curtain_wall(m, (-45.1, .9), (-45.1, -34.4), 24, 17)
    for x, y, z in ((-45.1, -34.4, SKIN), (25.5, -34.4, 0), (20.9, .9, SKIN), (-45.1, .9, SKIN)):
        m.box(x, y, z, .42, .42, ROOF - z, BAND, bottom=False)
    m.box(11.5, -34.4, 0, .3, .3, SKIN, BAND, bottom=False)
    ring = [(-45.2, -34.5), (25.6, -34.5), (21, -19), (21, 1), (-45.2, 1)]
    m.cap(ring, ROOF, "f0f0ec")

    # Tall plant screen, open to the sky
    x0, x1, y0, y1, top = -35.6, 11.6, -20.95, -12.65, 54.15
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.sides(ring, ROOF, ring, top, "dfe2e0")
    well = [(x0 + .45, y0 + .45), (x1 - .45, y0 + .45), (x1 - .45, y1 - .45), (x0 + .45, y1 - .45)]
    m.sides(well[::-1], 48.6, well[::-1], top, "a9adac")
    m.cap(ring, top, "e8eae7", [well[::-1]])
    m.cap(well, 48.6, "7d8283")
    for x in (-17.5, -8.2):                      # divisions between the wells
        m.box(x, -16.8, 48.6, .7, 7.3, 5.4, "cfd2d0", bottom=False)
    for x, y, w, d, h in ((-31, -16.8, 7, 4.6, 3.6), (-22.2, -16.8, 5.6, 4.4, 4.7), (-13, -16.8, 6, 4, 2.7),
                          (-3.5, -16.8, 6.5, 4.6, 1.9), (5.2, -16.6, 4.6, 4.8, 4.2)):
        m.box(x, y, 48.6, w, d, h, "b6bcbd", bottom=False)
        if m.detail:
            for t in (-w / 4, w / 4):
                m.column(x + t, y, 48.6 + h, 1.05, .3, "8a9092", 12, cap="4c5356")
    if m.detail:
        for i in range(31):
            m.box(-34 + i * 1.5, y0 - .04, ROOF, .06, .06, 6.4, "c8ccca", bottom=False)
        for x in (-24, 10):
            m.box(x, -10.6, ROOF, 1.9, 1.3, .75, "d9dcda", bottom=False)


# --- Stairs -----------------------------------------------------------------

def landing(x, y, r, reach, angle, n):
    """Half-round balcony outline. Local +X is away from the wall."""
    c, s = cos(angle), sin(angle)
    pts = [(-.1, -r)] + [(reach - r + r * cos(-pi / 2 + pi * i / n), r * sin(-pi / 2 + pi * i / n))
                        for i in range(n + 1)] + [(-.1, r)]
    return [(x + u * c - v * s, y + u * s + v * c) for u, v in pts]


def stair(m, x, y, angle, reach, top, count, fin):
    n = 10 if m.detail else 5
    c, s = cos(angle), sin(angle)

    def at(u, v):
        return x + u * c - v * s, y + u * s + v * c
    for k in range(count):
        z = top - k * FLOOR
        ring = landing(x, y, 2.3, reach, angle, n)
        m.prism(ring, z - 1.45, z, WHITE, cap="c9cac7", bottom=True)
        if k + 1 < count:            # solid balustrade of the flight below
            a, b = at(.05, 2.05), at(reach - 2.1, 2.05)
            for sgn in (0, 1):
                p, q = (a, b) if sgn else (b, a)
                zp, zq = (z - FLOOR, z - 1.45) if sgn else (z - 1.45, z - FLOOR)
                m.quad((*p, zp - .2), (*q, zq - .2), (*q, zq + .95), (*p, zp + .95), WHITE)
    m.box(*at(reach / 2 - .15, 0), 0, reach - .7, .36, fin, RED, angle)


def stairs(m):
    # East tower: white wall, roof landing and return along NW 1st Court
    m.box(26.95, -15.6, 0, 9.9, 2.8, 31.95, WHITE, bottom=False)
    m.box(26.95, -11.8, 26.4, 9.9, 4.8, 3.8, WHITE, bottom=False)
    if m.detail:
        for i in range(1, 9):
            m.box(26.95, -17.02, i * 3.5, 9.9, .02, .05, "cfd1ce", bottom=False)
    rect(m, m.wall((20.9, -17), (22, -17)), 0, 1.1, 0, SKIN, SCREEN)
    stair(m, 28.8, -17, -pi / 2, 6.35, 25.3, 7, 32.6)
    # Curving lower flight
    for i in range(8 if m.detail else 4):
        k = 1 if m.detail else 2
        z = 3.7 - i * .46 * k
        m.box(28.7 - .05 * i * i * k, -23.2 - i * .5 * k, 0, 2.7, .5 * k, z, "c3cacc", bottom=False)
    for x in (27.05, 30.3):
        a, b = (x, -23), (x - 1.6, -27)
        m.quad((*a, 0), (*b, 0), (*b, 1.2), (*a, 4.8), WHITE)
        m.quad((*b, 0), (*a, 0), (*a, 4.8), (*b, 1.2), WHITE)
    # Glazed parking lobby under a thin canopy
    rect(m, m.wall((22, -17.1), (26.4, -17.1)), 0, 4.4, 0, 4, window("546e7a"), .02)
    m.box(23.6, -18.9, 4, 5.3, 3.8, .4, SOFFIT)
    m.light(23.8, -19.5, 3.2, 5, "ffe0b0")
    # Northwest stair in the open notch beneath the trellis
    stair(m, -46, 35.9, pi, 4.1, 25.8, 7, 28.9)
    m.light(-48, 35.9, 5, 7, "ffdca8")
    m.light(28.8, -22, 6, 8, "ffdca8")


def build(m):
    garage(m)
    trellis(m)
    street(m)
    plaza(m)
    offices(m)
    stairs(m)
