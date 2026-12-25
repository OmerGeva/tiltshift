"""Times Square Tower. Local north faces West 42nd Street.

A wedge of banded and slanted glass, with an exposed truss beside Broadway
and an open, triangular plant enclosure whose metal skin tapers from the
southeast corner.
"""
from math import hypot
from art import along, curtain, display, edges, glass, metal, warm
from architecture import arcade

SITE = [(-20.9, -29.2), (20.9, -29.2), (5.3, 29.2), (-20.9, 29.2)]
SW, SE, NE, NW = SITE

PLACE = dict(name="Times Square Tower", at=[-73.9868353, 40.7555205], angle=-28.861,
             group="tower", order=172, detail=84, view=[-2, -4, 150, 17.2, 50, -42],
             anchor=[-4, 0, 221.6], replace=[[-3.59, -2.23, 9, 9]])

BASE, DECK, ROOF, TOP = 26, 205.3, 210, 221.6
STOREY = 4.07   # Matches the room grid of the curtain wall material.
FIRST, LAST = 7, 50

teal = curtain("3f7480")
smooth = curtain("6d9fa9")
clear = curtain("5b8f9a")
mullion = "5d777e"
band = "aaa9ad"
beam = metal("7b7f86")
skin = metal("a3adb4")
coping = metal("c3ccd0")
lining = "7b858b"
seam = "37606b"

# Flush glass boxes that wrap the corner of Seventh Avenue and 42nd Street.
BOXES = [(8, 21), (25, 34), (38, 47)]
FLUSH = {k for low, high in BOXES for k in range(low+1, high)}


def inset(ring, d):
    """Move each side of a triangle inward by the same distance."""
    sides = [hypot(b[0]-a[0], b[1]-a[1]) for a, b in edges(ring)]
    # Each corner is weighted by the length of the opposite side.
    weight = [sides[1], sides[2], sides[0]]
    total = sum(weight)
    x, y = (sum(w*p[i] for w, p in zip(weight, ring))/total for i in (0, 1))
    area = sum(a[0]*b[1]-a[1]*b[0] for a, b in edges(ring))/2
    k = 1-d*total/(2*area)
    return [(x+(a-x)*k, y+(b-y)*k) for a, b in ring]


def spandrels(w, start, end, skip=()):
    for k in range(FIRST, LAST+1):
        a = start(k) if callable(start) else start
        if k not in skip and end-a > .5:
            w.panel((a+end)/2, k*STOREY-.62, end-a, 1.24, band, .1)


def slanted_seams(w, rise, clear):
    """Offset runs of sloping joints. Too fine for the overview."""
    if not w.model.detail:
        return
    n = round(w.length/12)
    run = w.length/n
    for k in range(FIRST, LAST):
        for j in range(n):
            a, b = j*run+.25, (j+1)*run-.25
            if clear(k, (a+b)/2):
                continue
            z = k*STOREY+.4
            u, v = (z, z+2.7) if rise else (z+2.7, z)
            w.model.quad(w.pt(a, u, .07), w.pt(b, v, .07),
                         w.pt(b, v+.3, .07), w.pt(a, u+.3, .07), seam)


def billboard(w, s, z, width, height, colors, out=.75):
    """Blank fields of color. No type or advertising."""
    w.box(s, z, width, .7, height, metal("2b3440"), out-.37)
    for j, color in enumerate(colors):
        step = (width-.6)/len(colors)
        w.panel(s-width/2+.3+(j+.5)*step, z+.35, step, height-.7, display(color), out+.06)


def crown(m):
    ring = [SW, SE, NE]
    low = [217.6, DECK, TOP-.7]      # Lower edge of the metal at each corner.
    for i in (0, 1):
        a, b = ring[i], ring[i+1]
        m.quad((*a, DECK), (*b, DECK), (*b, low[i+1]), (*a, low[i]), teal)
        m.quad((*a, low[i]), (*b, low[i+1]), (*b, TOP), (*a, TOP), skin)
        if m.detail:
            w = m.wall(a, b)
            n = round(w.length/2.9)
            for j in range(1, n):
                t = j/n
                z = low[i]+(low[i+1]-low[i])*t
                if TOP-z > 1.6:
                    w.panel(t*w.length, z, .1, TOP-z, "8d989f", .05)
    # The long inner face looks across the lower roof to the northwest.
    w = m.wall(NE, SW)
    w.panel(w.length/2, DECK, w.length, TOP-DECK, skin, 0)
    if m.detail:
        for j in range(1, 6):
            w.panel(w.length/2, DECK+2.6*j, w.length-1, .22, "7f8b92", .06)

    inner, walk = inset(ring, .9), inset(ring, 3.9)
    m.cap(ring, TOP, coping, holes=[inner[::-1]])
    m.sides(inner[::-1], DECK, inner[::-1], TOP, lining)
    m.cap(inner, 217.4, "68737b", holes=[walk[::-1]])
    m.sides(walk[::-1], 216.7, walk[::-1], 217.4, coping)
    m.cap(inner, DECK, "b3aa9c")

    # Bracing spans the open north end of the enclosure.
    for s, t in ((.42, .62), (.62, .62), (.62, .80), (.80, .80)):
        m.beam((*along(walk[1], walk[2], s), 217), (*along(walk[0], walk[2], t), 217),
               .3, coping, 4)
    # Five cooling fans run parallel to 41st Street.
    m.box(1.5, -20.4, DECK, 19, 5.6, 6.2, "8b959a", top="aeb6b8", bottom=False)
    for j in range(5):
        x = 1.5+3.7*(j-2)
        m.column(x, -20.4, 211.5, 1.62, .42, "d1d6d6", 12 if m.detail else 7, cap="46545d")
        if m.detail:
            m.column(x, -20.4, 211.93, .42, .16, "c0c7c8", 7)
    m.prism([(-8.7, -15), (2, -15), (1, -7), (-5, -7)], DECK, 213.2, "7c878d", "8d979c")
    if m.detail:
        m.box(3.3, 7, DECK, 2.8, 4.4, 2.6, "4c8272", bottom=False)


def lower_roof(m):
    m.cap([SW, NE, NW], DECK, "bdb5a6")
    t = .55
    north, west = NW[1]-t, NW[0]+t
    slope = (NE[0]-SW[0])/(NE[1]-SW[1])
    a = (west, SW[1]+t/slope)
    c = (SW[0]+(north-SW[1])*slope, north)
    d = (west, north)
    parapet = glass("88b1b7")
    for p, q, u, v in ((NE, NW, c, d), (NW, SW, d, a)):
        m.quad((*p, DECK), (*q, DECK), (*q, ROOF), (*p, ROOF), parapet)
        m.quad((*v, DECK), (*u, DECK), (*u, ROOF), (*v, ROOF), "a5afb1")
        m.quad((*p, ROOF), (*q, ROOF), (*v, ROOF), (*u, ROOF), coping)
        if m.detail:
            w = m.wall(p, q)
            n = round(w.length/2.9)
            for j in range(1, n):
                w.panel(j*w.length/n, DECK, .12, ROOF-DECK, mullion, .05)


def build(m):
    arcade(m, SITE, 8.3, "525961", warm("5b6b68"), bay=5.1)
    m.prism(SITE, 8.3, BASE, glass("4e5f6b"), cap=False)
    m.prism(SITE, BASE, DECK, teal, cap=False)
    south, broadway, north, seventh = m.walls(SITE)
    for w in (south, broadway, north, seventh):
        w.panel(w.length/2, BASE-.7, w.length, .9, beam, .16)
        for s in (.2, w.length-.2):
            w.panel(s, 8.3, .4, DECK-8.3, mullion, .13)
        if m.detail:
            n = round(w.length/2.9)
            for j in range(1, n):
                w.panel(j*w.length/n, 8.3, .12, DECK-8.3, mullion, .045)

    # Seventh Avenue and 42nd Street share the flush corner boxes.
    wide, narrow = seventh.length*.36, 5.6
    truss = 12.4
    spandrels(seventh, lambda k: wide if k in FLUSH else 0, seventh.length)
    spandrels(north, truss, north.length-narrow)
    spandrels(north, north.length-narrow, north.length, FLUSH)
    for low, high in BOXES:
        z, h = low*STOREY+.62, (high-low)*STOREY-1.24
        for w, s, width in ((seventh, wide/2, wide),
                            (north, north.length-narrow/2, narrow)):
            w.panel(s, z, width, h, smooth, .12)
            w.panel(s, z-.3, width, .34, seam, .2)
            if m.detail:
                n = round(width/2.9)
                for j in range(1, n):
                    w.panel(s-width/2+j*width/n, z, .1, h, mullion, .16)

    # 41st Street is banded to the west. Slanted joints cover the rest.
    west = south.length*.38
    spandrels(south, 0, west, range(45, LAST+1))
    slanted_seams(south, False, lambda k, s: s < west and k < 45)
    lo, hi = broadway.length*.66, broadway.length*.88
    for k in range(9, 24):
        broadway.panel((lo+hi)/2, k*STOREY-.62, hi-lo, 1.24, band, .1)
    slanted_seams(broadway, True, lambda k, s: lo-4 < s < hi+4 and 8 <= k < 24)

    # The exposed truss: a crosspiece every four storeys and folded diagonals.
    north.panel(truss/2+.2, BASE+.2, truss-.4, DECK-BASE-.2, clear, .03)
    levels = [BASE+(DECK-BASE)*k/11 for k in range(12)]
    left, right = .6, truss-.4
    for k, z in enumerate(levels):
        m.beam(north.pt(left, z, .5), north.pt(right, z, .5), .42, beam, 4)
        if k:
            u, v = (left, right) if k % 2 else (right, left)
            m.beam(north.pt(u, levels[k-1], .5), north.pt(v, z, .5), .46, beam, 4)

    # Street signs, and the single screen bracketed high above 42nd Street.
    billboard(north, 6.6, 10, 11.6, 13.6, ("cb6759",))
    billboard(north, 19.2, 10, 12.4, 14.6, ("4b8fae", "6fb3c0"))
    billboard(seventh, 9.8, 10, 18, 14.6, ("37738a", "5b7fb8", "8a78b4"))
    billboard(broadway, broadway.length-10.5, 10, 19.4, 13.6, ("cf7a58", "d9a35f"))
    billboard(broadway, broadway.length-32, 10, 19.4, 11.6, ("37738a", "4d93a0"))
    billboard(north, 12.6, 171.5, 14, 7.8, ("5d7fae",), 2.6)
    north.box(12.6, 170.7, 14.6, 2.7, .5, metal("39434c"), 1.45)

    lower_roof(m)
    crown(m)
