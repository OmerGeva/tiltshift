"""Hilton San Francisco Union Square, the 1964 block on Mason Street, now Tower 3.

Local metres. +X faces Mason Street, +Y faces O'Farrell Street. See source.json.
"""
from math import cos, pi, sin
from art import glass, lit, metal, warm, water

W, S = 30.7, 42.1                     # half width and half depth of the block
PLACE = dict(name="Hilton San Francisco Union Square Tower 3",
             at=[-122.410055, 37.7857039], angle=9.05, group="building", order=73,
             detail=54, view=[2, -2, 26, 17.75, 56, 318],
             replace=[[(-30.4, -41.8), (30.4, -41.8), (30.4, 41.8), (-30.4, 41.8)]])

PALE, TRIM, COPING = "d9d4ca", "e4dfd5", "dcd7cc"
GRANITE, BAND, SHADOW = "a98c82", "bb9d92", "806a64"
SALMON, FRAME = "c98c76", metal("587390")
DARK, SHOP, DRAPE = glass("2d3946"), glass("333b41"), glass("707b80")
WARM = [warm("b7a684"), warm("a99a7c")]
ROOF, DECK, PLANT, COURT = "8f8b86", "99958f", "a5a39f", "bcb4a6"

PITCH, SILL = 2.72, 17.5              # window sills recorded by the laser survey
SILLS = [SILL + PITCH*k for k in range(11)]
ATTIC, ROOFLINE, PARAPET = SILL + PITCH*11, 53.05, 54.1
INSET, ARCH, BAY = .35, 4.1, 3.55     # glass recess, arch radius, half bay width
YARD = (-14, 14.2, -25.6, 24.6)       # sixteenth floor pool court


def occupied(floor, room, side):
    n = (floor*374761393 + room*668265263 + side*974634777) & 0xffffffff
    n = ((n ^ n >> 13)*1274126177) & 0xffffffff
    n = (n ^ n >> 16) % 100
    return n if n < 14 else None


def clad(wall, a, b, z0, z1, tint=PALE, back=-INSET, front=0, top=True, ends="", under=False):
    """A cladding panel in front of the glass. Only its exposed faces are drawn."""
    m, p = wall.model, wall.pt
    m.quad(p(a, z0, front), p(b, z0, front), p(b, z1, front), p(a, z1, front), tint)
    if top:
        m.quad(p(a, z1, front), p(b, z1, front), p(b, z1, back), p(a, z1, back), tint)
    if under:
        m.quad(p(a, z0, back), p(b, z0, back), p(b, z0, front), p(a, z0, front), tint)
    if "a" in ends:
        m.quad(p(a, z0, back), p(a, z0, front), p(a, z1, front), p(a, z1, back), tint)
    if "b" in ends:
        m.quad(p(b, z0, front), p(b, z0, back), p(b, z1, back), p(b, z1, front), tint)


def room(wall, s, z, w, h, key, out=-INSET+.05):
    n = occupied(*key)
    if n is not None:
        wall.panel(s, z, w, h, WARM[n % 2], out)
    elif wall.model.detail and sum(key)*7 % 5 == 0:
        wall.panel(s-w*.24, z, w*.45, h, DRAPE, out)


def arch(wall, s):
    """An open half-round gable, 1.5 m deep, standing on the parapet."""
    m, r, n = wall.model, 2.35, 12
    def at(i, radius, out):
        return wall.pt(s+radius*cos(pi*i/n), PARAPET+radius*sin(pi*i/n), out)
    for i in range(n):
        j = i+1
        m.quad(at(i, r, 0), at(i, ARCH, 0), at(j, ARCH, 0), at(j, r, 0), TRIM)
        m.quad(at(j, r, -1.5), at(j, ARCH, -1.5), at(i, ARCH, -1.5), at(i, r, -1.5), PALE)
        m.quad(at(i, ARCH, 0), at(i, ARCH, -1.5), at(j, ARCH, -1.5), at(j, ARCH, 0), TRIM)
        m.quad(at(i, r, -1.5), at(i, r, 0), at(j, r, 0), at(j, r, -1.5), PALE)
    p = wall.pt
    m.quad(p(s-ARCH, PARAPET, 0), p(s+ARCH, PARAPET, 0),
           p(s+ARCH, PARAPET, -1.5), p(s-ARCH, PARAPET, -1.5), COPING)
    m.quad(p(s+ARCH, ROOFLINE, -1.5), p(s-ARCH, ROOFLINE, -1.5),
           p(s-ARCH, PARAPET, -1.5), p(s+ARCH, PARAPET, -1.5), PALE)


def arched_bay(wall, s, side, tag):
    m = wall.model
    a, b = s-BAY, s+BAY
    for f, z in enumerate(SILLS + [ATTIC]):
        clad(wall, a, b, z-.95, z, PALE, under=m.detail)
        if f:                          # rounded salmon rails across each spandrel
            if m.detail:
                m.beam(wall.pt(a+.1, z-.45, .1), wall.pt(b-.1, z-.45, .1), .36, SALMON, 7)
            else:
                clad(wall, a+.1, b-.1, z-.8, z-.1, SALMON, 0, .4)
        for k in (0, 1):
            room(wall, s+(k-.5)*BAY, z+.1, BAY*.86, 1.55, (f, tag+k, side))
    clad(wall, a, b, 53.0, PARAPET, PALE, top=False, under=m.detail)
    if m.detail:
        for k in (-1, 1):
            clad(wall, s+k*2.45-.08, s+k*2.45+.08, SILL, 53, FRAME, front=-INSET+.1, top=False)
        wall.panel(s, ATTIC+2.6, 2*BAY, .3, FRAME, -INSET+.08)
    arch(wall, s)


def ribbon(wall, a, b, side, tag):
    """Continuous window bands below an attic of tall two-storey slots."""
    m, length = wall.model, b-a
    rooms = max(2, round(length/3.1))
    for f, z in enumerate(SILLS):
        clad(wall, a, b, z-.95, z, under=m.detail)
        if m.detail:
            clad(wall, a, b, z, z+.12, FRAME, front=-INSET+.16)
        for r in range(rooms):
            room(wall, a+length*(r+.5)/rooms, z+.15, length/rooms*.84, 1.5, (f, tag+r, side))
    slots = max(2, round(length/2.62))
    step = length/slots
    clad(wall, a, b, ATTIC-.95, ATTIC, under=m.detail)
    clad(wall, a, b, 52.7, PARAPET, top=False, under=m.detail)
    for i in range(slots+1):
        lo, hi = max(a, a+i*step-.62), min(b, a+i*step+.62)
        clad(wall, lo, hi, ATTIC, 52.7, top=False, ends="ab")
        if i < slots:
            s = a+(i+.5)*step
            for level in (0, 1):
                room(wall, s, ATTIC+.1+level*2.8, step-1.3, 2.1, (11+level, tag+i, side))
            if m.detail:
                wall.panel(s, ATTIC+2.3, step-1.24, .45, FRAME, -INSET+.07)


def base(wall, posts, wide):
    """Pink granite arcade, belt course and the tall mezzanine glazing above it."""
    m, n = wall.model, wall.length
    clad(wall, -.35, n+.35, 9, 11, GRANITE, front=.35, ends="ab", under=True)
    clad(wall, -.45, n+.45, 10.55, 10.95, BAND, .35, .45, under=m.detail)
    for i, s in enumerate(posts):
        half = .95 if s not in wide else 1.35
        lo, hi = max(0, s-half), min(n, s+half)
        clad(wall, lo, hi, -4.2, 9, GRANITE, back=-1.7, top=False, ends="ab")
        clad(wall, s-.68, s+.68, 9.2, 10.8, BAND, .35, .65, ends="ab" if m.detail else "")
        if m.detail:
            for z in (3.6, 6.4):
                wall.panel((lo+hi)/2, z, hi-lo, .7, SHADOW, .03)
            wall.panel(s, 9.5, .75, 1, GRANITE, .68)
    for i, (u, v) in enumerate(zip(posts, posts[1:])):
        mid, w = (u+v)/2, v-u-2.2
        if w < 1.5:
            continue
        if i % 4 == 1:                 # scattered lobby and shop light, not a strip
            wall.panel(mid, 3, w*.7, 2.6, WARM[0], -1.63)
        if m.detail:
            wall.panel(mid, 6.1, w+.2, .25, FRAME, -1.6)
            wall.panel(mid, -4, .18, 13, FRAME, -1.59)


def facade(m, a, b, side, arches, spans):
    wall = m.wall(a, b)
    n = wall.length
    # Fixed cladding strips are everything between the arched bays and ribbons.
    open_spans = sorted([(s-BAY, s+BAY) for s in arches] + spans)
    marks = [0] + [v for span in open_spans for v in span] + [n]
    for u, v in zip(marks[::2], marks[1::2]):
        clad(wall, u, v, 11, PARAPET, top=False, ends="ab")
        if v-u > 2.5:                  # single punched windows near each corner
            s = (u+v)/2 + (.55 if u == 0 else -.55)
            for f in range(13):
                z = 14.8 + PITCH*f
                n0 = occupied(f+3, side*5+(u > 0), side)
                wall.panel(s, z, 1.45, 1.6, DARK if n0 is None else WARM[n0 % 2], .05)
    for k, s in enumerate(arches):
        arched_bay(wall, s, side, 40+k*3)
    posts, wide = [1.35, n-1.35], (1.35, n-1.35)
    for s in arches:
        posts += [s-BAY-.5, s+BAY+.5]
    for k, (u, v) in enumerate(spans):
        ribbon(wall, u, v, side, k*20)
        bays = max(1, round((v-u)/6.3))
        for i in range(1, bays):
            s = u+(v-u)*i/bays
            posts.append(s)
            clad(wall, s-.4, s+.4, 11, SILL-.95, top=False, ends="ab")
    for u, v in open_spans:            # two storeys of glazing under the first ribbon
        if m.detail:
            for z in (12.4, 13.8, 15.2):
                wall.panel((u+v)/2, z, v-u, .16, FRAME, -INSET+.06)
        rooms = max(1, round((v-u)/6.3))
        for r in range(rooms):
            if occupied(r+side, r*3+int(u), side) is not None:
                wall.panel(u+(v-u)*(r+.5)/rooms, 12.6, 3.2, 2.4, WARM[1], -INSET+.05)
    posts = sorted(posts)
    keep = [posts[0]]
    for s in posts[1:-1]:
        if s-keep[-1] > 2.6 and posts[-1]-s > 2.6:
            keep.append(s)
    base(wall, keep + [posts[-1]], wide)


def west(m):
    """Party side. Lower hotel wings cover the first 25 m or so."""
    wall = m.wall((-W, S), (-W, -S))
    n = wall.length
    clad(wall, 0, n, -4.2, 21.9, top=True)
    clad(wall, 0, 21.5, 21.9, PARAPET, top=False, ends="b")
    clad(wall, n-4, n, 21.9, PARAPET, top=False, ends="a")
    a, b = 21.5, n-4
    rooms = 19
    for f in range(2, 11):
        z = SILLS[f]
        clad(wall, a, b, z-.95, z, under=m.detail)
        for r in range(rooms):
            room(wall, a+(b-a)*(r+.5)/rooms, z+.15, 2.5, 1.5, (f, r, 3))
    clad(wall, a, b, ATTIC-.95, ATTIC)
    clad(wall, a, b, 52.7, PARAPET, top=False)
    for i in range(rooms+1):
        s = a+(b-a)*i/rooms
        clad(wall, max(a, s-.65), min(b, s+.65), ATTIC, 52.7, top=False, ends="ab")


def rect(x0, x1, y0, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def roof(m):
    outer, lip = rect(-W, W, -S, S), rect(-W+.5, W-.5, -S+.5, S-.5)
    yard = rect(*YARD)
    m.cap(outer, PARAPET, COPING, [lip[::-1]])
    m.sides(lip[::-1], ROOFLINE-.1, lip[::-1], PARAPET, PALE)
    m.cap(outer, ROOFLINE, ROOF, [yard[::-1]])
    # A slightly raised roof runs around the lower corridor beside the pool court.
    deck, gap = rect(-26, 26, -38.6, 38.4), rect(-17.5, 17.6, -30.2, 29.2)
    m.sides(deck, ROOFLINE, deck, 53.6, COPING)
    m.sides(gap[::-1], ROOFLINE, gap[::-1], 53.6, COPING)
    m.cap(deck, 53.6, DECK, [gap[::-1]])

    # Stair, lift and plant rooms at the four inner corners.
    for x0, x1, y0, y1, top, tint in ((-22.2, -11, 22.4, 33.6, 61, PLANT),
                                      (-22.2, -10.9, -34.2, -22.6, 61, PLANT),
                                      (14.5, 27.6, 25.6, 38.5, 57, PALE),
                                      (14.5, 27.6, -39.4, -26.6, 57, PALE)):
        plan = rect(x0, x1, y0, y1)
        m.prism(plan, ROOFLINE, top, tint, cap=ROOF)
        m.prism(rect(x0-.12, x1+.12, y0-.12, y1+.12), top-.45, top+.02, COPING, cap=False)
        if m.detail:
            m.box((x0+x1)/2, y0-.03, ROOFLINE, 1.2, .1, 2.3, metal("6f7678"))
    m.box(-13.5, 30.7, 61, 2, 2.6, 1.2, metal("8f9697"), bottom=False)
    m.box(26.2, 24.4, ROOFLINE, 1.9, 1.9, 3.1, PLANT, bottom=False)

    # Three banks of cooling equipment on the west range.
    for y0, y1, top, fans in ((4.1, 12.5, 59.1, 2), (-4.6, 3.3, 59.1, 2), (-12.6, -8.5, 58.7, 2)):
        m.box(-22, (y0+y1)/2, 53.6, 7.2, y1-y0, top-53.6, metal("b3b7b5"),
              top=metal("9ba09f"), bottom=False)
        for i in range(fans):
            along_y = y1-y0 > 5
            x = -22 if along_y else -22+(i-.5)*3.4
            y = y0+(y1-y0)*(i+.5)/fans if along_y else (y0+y1)/2
            m.column(x, y, top, 1.45, .3, metal("c4c8c5"), 14 if m.detail else 8,
                     cap=metal("454c50"))
        if m.detail:
            for z in (54.6, 55.9, 57.2):
                for x, sign in ((-25.62, -1), (-18.38, 1)):
                    m.box(x, (y0+y1)/2, z, .08, y1-y0-.6, .5, metal("7c8486"))
    m.box(-22, -6.3, 53.6, 6.2, 1.5, 1.2, metal("a4a9a8"), bottom=False)
    m.box(-22, -15.8, 53.6, 5.4, 3.2, 1.1, metal("a4a9a8"), bottom=False)
    if m.detail:
        for x, y in ((-5, 33.5), (-5, -34), (11.5, 34), (11.5, -34), (22, 6), (22, -10)):
            m.box(x, y, 53.6 if abs(y) > 30 else ROOFLINE, 1.7, 1.5, 1.3,
                  metal("b1b5b3"), bottom=False)
        m.beam((18.8, -25, 53.35), (18.8, 24, 53.35), .16, metal("b9bcb8"), 4)


def court(m):
    x0, x1, y0, y1 = YARD
    floor, ring = 41.6, rect(*YARD)
    pool = rect(-8.5, 3, 1, 5.5)
    m.sides(ring[::-1], floor, ring[::-1], ROOFLINE, PALE)
    m.cap(ring, floor, COURT, [pool[::-1]])
    m.sides(pool[::-1], floor-.35, pool[::-1], floor, TRIM)
    m.cap(pool, floor-.3, water("56bfc9"))
    m.column(1.9, -6, floor, 1.75, .35, TRIM, 16 if m.detail else 10)
    m.column(1.9, -6, floor+.35, 1.3, .04, water("68c8cf"), 16 if m.detail else 10)
    for side, wall in enumerate(m.walls(ring[::-1])):
        n = round(wall.length/4)
        for f in range(4):
            z = floor+.25+PITCH*f
            for i in range(n):
                s = wall.length*(i+.5)/n
                k = occupied(f+5, i+side*13, side)
                wall.panel(s, z, 2.9, 1.95, DARK if k is None else WARM[k % 2], .05)
            if m.detail and f:
                wall.box(wall.length/2, z-.4, wall.length, .22, .24, TRIM, .11)
        if m.detail:                   # patio dividers in front of the cabana rooms
            for i in range(1, n):
                wall.box(wall.length*i/n, floor, .16, 2.4, 1.45, TRIM, 1.2)
    # Planting, with heights taken from returns above the court floor.
    for x, y, h, kind in ((-8.6, 13.8, 17, "pine"), (-5.6, 20.4, 12.1, ""), (9.6, -13.8, 11.3, ""),
                          (1.4, 20.4, 4.2, ""), (6.9, -21.8, 2.5, ""), (-8.9, -16.2, 2.2, "")):
        m.column(x, y, floor, 1.25, .5, GRANITE, 8, cap="6e7a4d")
        m.tree(x, y, floor+.45, h-.45, kind)
    if m.detail:
        for i in range(8):
            for x in (5.6, 8.1):
                m.box(x, -8.5+2*i, floor+.28, 1.75, .62, .1, "ece8de")
        for x, y in ((-9.8, 0), (-9.8, 6.4), (4, 6.8), (4, -.4)):
            m.light(x, y, floor+1, 4, "ffcf98", True)


def build(m):
    # One dark glass core, with stone and metal cladding standing in front of it.
    i = INSET
    m.sides(rect(-W+i, W-i, -S+i, S-i), 9, rect(-W+i, W-i, -S+i, S-i), 53.1, DARK)
    m.sides(rect(-W+.1, W-1.7, -S+1.7, S-1.7), -4.2,
            rect(-W+.1, W-1.7, -S+1.7, S-1.7), 9, SHOP)
    span = [(W-18.3, W+18.3)]
    facade(m, (-W, -S), (W, -S), 0, [W-23, W+23], span)                  # Ellis
    facade(m, (W, S), (-W, S), 2, [W-23, W+23], span)                    # O'Farrell
    facade(m, (W, -S), (W, S), 1, [S-34.7, S-19.6, S+34.7],              # Mason
           [(S-30.2, S-24.1), (S-15.1, S+30.2)])
    west(m)
    roof(m)
    court(m)
