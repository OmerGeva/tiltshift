"""Waterfront Innovation Centre, 125 and 155 Queens Quay East, Toronto.

+X runs along Queens Quay East, +Y towards it. The west block is a stack of
wedges with a square lantern on top. The long east block has a dark penthouse.
"""
from random import Random
from art import (ashlar, clear_glass, glass, metal, pavers, rectangle,
                 standing_seam, turf, warm)

# City survey outlines, counterclockwise.
TIP, HEEL, TOE, BACK = (-76.33, 15.67), (-60.96, -25.39), (-37.47, -25.38), (-37.43, 15.67)
WEST = [TIP, HEEL, TOE, BACK]
MIDDLE = [TIP, (-53.03, -21.24), (-37.47, -21.24), BACK]
BAY = [(-57.6, -21.24), (-55.5, -25.7), (-37.47, -25.7), (-37.47, -21.24)]
LANTERN = [(-62.51, -21.24), (-37.45, -21.24), (-37.45, 11.96), (-62.51, 11.96)]
EAST = [(-19.46, -20.42), (72.39, -20.42), (72.39, 15.58), (-19.46, 15.58)]
EAST_TOP = [(-19.46, -20.42), (72.39, -20.42), (72.39, 11.95), (-19.46, 11.95)]
PENTHOUSE = [(3.74, -18.14), (49.36, -18.14), (49.36, 9.1), (3.74, 9.1)]
LINK = (-37.46, -19.45, 3.23, 10.12)

PLACE = dict(name="Waterfront Innovation Centre", at=[-79.36727518, 43.64413107],
             angle=25.95, group="attraction", view=[-4, -2, 20, 17.95, 63, 22], detail=62,
             replace=[WEST, EAST, [(-37.4, 3.23), (-19.5, 3.23), (-19.5, 10.12), (-37.4, 10.12)]],
             lot=dict(ground=[(-77.9, 16.7), (-61.7, -26.5), (-36.4, -26.5), (-36.4, 2.3),
                              (-20.5, 2.3), (-20.5, -21.5), (73.4, -21.5), (73.4, 16.7),
                              (-20.5, 16.7), (-20.5, 11), (-36.4, 11), (-36.4, 16.7)],
                      surface="plaza"))

VISION = glass("587f98")
SHADE = glass("34495a")
CLEAR = glass("6f8f98")
COPPER = metal("bf7447")
COPING = metal("4a4d50")
SILVER = metal("b9c3c8")
MULLION = metal("8497a4")
STONE = ashlar("55585a")
TERRACE = "b0aca4"  # Pavers blend into the live map, so raised decks stay opaque.
ROOF = "c3c5c3"
SOFFIT = standing_seam("ad713f")
CHARCOAL = standing_seam("3f454b")
SOLAR = glass("263a50")
CONCRETE = "b3b0aa"
ROOMS = ("748a96", "6d8796", "7f8f94")


def inset(ring, d):
    """Pull a convex counterclockwise outline inwards."""
    from math import hypot
    lines = []
    for a, b in zip(ring, ring[1:]+ring[:1]):
        dx, dy = b[0]-a[0], b[1]-a[1]
        n = hypot(dx, dy)
        lines.append((a[0]-dy/n*d, a[1]+dx/n*d, dx/n, dy/n))
    out = []
    for (x, y, u, v), (p, q, r, s) in zip(lines[-1:]+lines[:-1], lines):
        t = ((p-x)*s-(q-y)*r)/(u*s-v*r)
        out.append((x+t*u, y+t*v))
    return out


def offices(m, ring, floors, seed, fascia=.62, glazing=VISION, roof=None, base=False):
    """Vision glass between terracotta floor bands, with a few occupied rooms."""
    z, top = floors[0], floors[-1]
    m.prism(ring, z, top, glazing, cap=roof or False, bottom=base)
    for j, face in enumerate(m.walls(ring)):
        s = face.length/2
        n = max(1, round(face.length/1.53))
        w = face.length/n
        rng = Random(seed*31+j)
        for low, high in zip(floors, floors[1:]):
            i = rng.randrange(1, 9)
            while i < n-1:
                span = min(rng.choice((1, 2, 2, 3)), n-i)
                face.panel((i+span/2)*w, low+.5, span*w-.12, high-low-.98,
                           warm(rng.choice(ROOMS)), .05)
                i += span+rng.randrange(5, 17)
            face.panel(s, low-.02 if low == z else low-.4, face.length+.1,
                       .5 if low == z else .85, COPPER, .1)
        face.panel(s, top-fascia, face.length+.2, fascia, COPPER, .12)
        if m.detail:
            for i in range(n+1):
                face.panel(min(max(i*w, .07), face.length-.07), z, .13, top-z, MULLION, .16)


def guard(m, ring, z, skip=()):
    """Dark coping, then a frameless guard."""
    for i, face in enumerate(m.walls(inset(ring, .16))):
        if i in skip:
            continue
        face.box(face.length/2, z-.05, face.length+.3, .34, .32, COPING)
        if m.detail:
            face.panel(face.length/2, z+.27, face.length, .85, clear_glass("b5d2d8"), 0)
            m.wire(face.pt(0, z+1.13), face.pt(face.length, z+1.13), .035, SILVER)


def podium(m, ring, top, skip=(), seed=0):
    """Shopfronts between dark porcelain piers."""
    m.prism(ring, .05, top, STONE, cap=TERRACE)
    for j, face in enumerate(m.walls(ring)):
        n = max(1, round(face.length/6.1))
        w = face.length/n
        for i in range(n):
            if (i*5+j*3+seed) % 7 == 3 or j in skip and i % 2:
                continue
            occupied = (i*3+j+seed) % 4 == 0
            face.panel((i+.5)*w, .45, w-.8, top-1.5, SHADE, .05)
            if occupied:
                face.panel((i+.5)*w-w*.12, .6, w*.52, top-1.85, warm("a59c87"), .09)
            if m.detail:
                for t in (.25, .5, .75):
                    face.panel(i*w+.4+(w-.8)*t, .45, .1, top-1.5, COPING, .13)
                face.panel((i+.5)*w, 3.3, w-.8, .12, COPING, .13)
        face.panel(face.length/2, top-.75, face.length+.1, .75, COPING, .08)


def lobby(m, ring, z, top, seed):
    """Tall, clear glazing around the shared second and third floors."""
    m.prism(ring, z, top, CLEAR, cap=False)
    for j, face in enumerate(m.walls(ring)):
        n = max(1, round(face.length/3.05))
        w = face.length/n
        for i in range(n):
            if (i*7+j*5+seed) % 11 < 3:
                face.panel((i+.5)*w, z+.3, w-.2, (top-z)*.5, warm("b7ab91"), .05)
            if m.detail:
                face.panel(i*w+.07, z, .14, top-z, COPING, .1)
        if m.detail:
            face.panel(face.length/2, z+(top-z)*.53, face.length, .16, COPING, .1)


def west(m):
    podium(m, inset(WEST, .2), 6, skip=(2,))
    guard(m, inset(WEST, .2), 6)
    # The glazed hub steps back beneath the tip, under a folded timber soffit.
    hub = [(-66.4, 13.6), (-58.85, -23.6), (-38.4, -23.6), (-38.4, 13.6)]
    lobby(m, hub, 6, 12.1, 2)
    m.sides(hub, 12.1, WEST, 13.6, SOFFIT)
    m.prism(WEST, 13.6, 14.02, COPING, cap=False)
    for x, y in ((-72.4, 13.1), (-67.1, -.9), (-61.8, -15)):
        m.column(x, y, 6, .55, 7.4, CONCRETE, 12 if m.detail else 6, cap=False)

    offices(m, WEST, (14, 18, 22, 26, 30), 1, roof=TERRACE)
    guard(m, WEST, 30, skip=(2, 3))
    offices(m, MIDDLE, (30, 34, 38), 2, roof=TERRACE)
    guard(m, MIDDLE, 38, skip=(1, 2))
    # Projecting two-floor bay on the south side.
    m.prism(inset(BAY, .5), 30, 30.45, COPING, cap=False)
    offices(m, BAY, (30.45, 34, 38), 3, roof=TERRACE, base=True)
    guard(m, BAY, 38, skip=(3,))
    m.column(-60.6, -19.3, 30, .6, 8.1, CONCRETE, 14 if m.detail else 6, cap=False)

    offices(m, LANTERN, (38.08, 42.5, 47), 4, fascia=.7, base=True)
    # Pale opaque glass and a deep terracotta crown. Signs are omitted.
    for face in m.walls(LANTERN):
        face.panel(face.length/2, 44.15, face.length+.05, 2.15, "8b9f9d", .2)
        face.panel(face.length/2, 46.2, face.length+.4, 1.75, COPPER, .22)
        if m.detail:
            n = round(face.length/1.53)
            for i in range(1, n):
                face.panel(i*face.length/n, 44.15, .05, 3.75, "765b4b", .25)
    crown(m, LANTERN, 47, turf("8d9d4a"))
    m.box(-41.88, -3.2, 47, 3.35, 5.85, 1.75, SILVER, top=ROOF)
    if m.detail:
        for x, y in ((-56, 6), (-55, -14), (-47, 8), (-48.5, -11)):
            m.column(x, y, 47, .3, .6, SILVER, 8)
        for x in (-43, -41.9, -40.8):
            m.box(x, -3.2, 48.75, .75, 4.7, .2, COPING, bottom=False)


def crown(m, ring, z, cover):
    """Parapet with an inner face around a sunken roof."""
    inner = inset(ring, .5)
    m.cap(inner, z, cover)
    m.sides(ring, z, ring, 48.05, COPING)
    m.cap(ring, 48.05, COPING, holes=[inner[::-1]])
    for a, b in zip(inner, inner[1:]+inner[:1]):
        m.quad((*b, z), (*a, z), (*a, 48.05), (*b, 48.05), COPING)


def panels(m, x0, x1, y0, y1, z):
    """Low tilted photovoltaic rows, with a walkway every few rows."""
    y, row = y0, 0
    while y+1.7 <= y1:
        if row % 5 != 4:
            for a, b in ((x0, (x0+x1)/2-.4), ((x0+x1)/2+.4, x1)):
                m.quad((a, y, z+.3), (b, y, z+.3), (b, y+1.62, z+.55), (a, y+1.62, z+.55), SOLAR)
                if m.detail:
                    n = max(2, round((b-a)/3))
                    for i in range(1, n):
                        x = a+(b-a)*i/n
                        m.quad((x-.05, y, z+.34), (x+.05, y, z+.34),
                               (x+.05, y+1.62, z+.59), (x-.05, y+1.62, z+.59), SILVER)
        y += 2.02
        row += 1


def east(m):
    podium(m, inset(EAST, .3), 6, skip=(1,), seed=3)
    hub = inset(EAST, 1.5)
    lobby(m, hub, 6, 13.6, 5)
    m.cap(EAST[::-1], 13.6, SOFFIT)
    m.prism(EAST, 13.6, 14.02, COPING, cap=False)
    for i in range(11):
        for y in (-19.75, 14.9):
            m.box(-18.6+i*9, y, 6, .75, .75, 7.6, CONCRETE, top=False, bottom=False)

    offices(m, EAST, (14, 18, 22, 26, 30, 34, 38), 6, roof=TERRACE)
    guard(m, EAST, 38, skip=(0, 1, 3))
    offices(m, EAST_TOP, (38, 42.5, 47), 7)
    for face in m.walls(EAST_TOP):
        face.panel(face.length/2, 46.2, face.length+.4, 1.75, COPPER, .22)
        if m.detail:
            n = round(face.length/1.53)
            for i in range(1, n):
                face.panel(i*face.length/n, 46.2, .05, 1.7, "765b4b", .25)
    crown(m, EAST_TOP, 47, ROOF)

    m.prism(PENTHOUSE, 47, 54.2, CHARCOAL, cap=False)
    inner = inset(PENTHOUSE, .4)
    m.cap(inner, 53.55, ROOF)
    m.cap(PENTHOUSE, 54.2, COPING, holes=[inner[::-1]])
    for a, b in zip(inner, inner[1:]+inner[:1]):
        m.quad((*b, 53.55), (*a, 53.55), (*a, 54.2), (*b, 54.2), COPING)
    if m.detail:
        for j, face in enumerate(m.walls(PENTHOUSE)):
            for t in ((.2, .5, .8) if j % 2 == 0 else (.5,)):
                for k in range(7):
                    face.panel(face.length*t, 49+k*.5, 7.2, .24, "666d73", .07)
    panels(m, 5, 48.1, -16.9, 8.2, 53.55)
    panels(m, -17.6, 1.6, -18.4, 10.6, 47)
    panels(m, 51.4, 70.6, -18.4, 10.6, 47)
    for x in (2.55, 50.4):
        for y in (-9, 1):
            m.box(x, y, 47, 1.1, 1.8, 2, SILVER, top=COPING, bottom=False)


def link(m):
    """Two-storey bridge above Dockside Drive, with an exposed side truss."""
    x0, x1, y0, y1 = LINK
    a, b = x0-1, x1+1.6
    x, w, y, d = (a+b)/2, b-a, (y0+y1)/2, y1-y0
    m.box(x, y, 6, w, d, .75, SILVER)
    m.box(x, y, 6.75, w, d-.3, 5, CLEAR, top=False, bottom=False)
    m.box(x, y, 11.75, w, d, .85, SILVER, top=ROOF)
    for p, q, seed in (((x0, y0), (x1, y0), 0), ((x1, y1), (x0, y1), 1)):
        face = m.wall(p, q)
        n = 4
        s = face.length/n
        for i in range(n):
            if i % 2 == seed:
                face.panel((i+.5)*s, 7, s-.4, 2.1, warm("b7ab91"), -.1)
            up = i % 2
            for z in ((7, 11.6),):
                m.beam(face.pt(i*s, z[up], .02), face.pt((i+1)*s, z[1-up], .02), .14, COPING, 4)
            if m.detail:
                face.panel(i*s+.08, 6.75, .14, 5, COPING, .02)
        if m.detail:
            face.panel(face.length/2, 9.25, face.length, .15, COPING, .03)


def build(m):
    for ring in ([(-77.8, 16.6), (-61.65, -26.4), (-36.5, -26.4), (-36.5, 16.6)],
                 rectangle(26.46, -2.42, 93.6, 37.8)):
        m.prism(ring, -.1, .05, pavers("b4aea4"))
    west(m)
    east(m)
    link(m)
    for x, y in ((-70, -5), (-49, -25.9), (-30, -.1), (0, -21), (30, -21), (58, -21), (10, 16), (45, 16)):
        m.light(x, y, 3.4, 7, "ffcf94")
