"""717 Atlantic Avenue, the 1901 leather warehouse by the alley off Atlantic Avenue.

Local +X is the Atlantic Avenue front, +Y the alley. The survey shell joins this
building to its neighbors, so only this block is clipped out of it.
"""
from math import cos, pi, sin
from art import brick, glass, metal, rectangle, warm, window

X, Y = 17.53, 9.18
ROOF, TOP = 31.2, 32.6

PLACE = dict(name="717 Atlantic Avenue", at=[-71.05679882, 42.3508506], angle=-18.9,
             group="building", view=[3, 0, 15, 18.95, 61, -118], detail=95,
             buildingCut=[[(-X-.12, -Y-.04), (X+.4, -Y-.04), (X+.4, Y+.25), (-X-.12, Y+.25)]])

red = brick("bd6f52")
side = brick("ad6a52")
dark = brick("935240")
stone = "d9cfb9"
copper = "7fa891"
frame = metal("30343a")
pane = glass("3c4c58")
gravel = "7b7f80"
timber = "b98f6c"

# Three wide bays follow a narrow entrance bay at the south end.
BAY = 4.45
WIDE = [3.75+BAY*(i+.5) for i in range(3)]
NARROW = 1.9


def room(seed, floor, bay):
    """The same few occupied rooms in both levels of detail."""
    key = (seed*47 + floor*31 + bay*59 + floor*bay*23 + bay*bay*7) % 101
    return warm("6b675e") if key < 13 else window("596268") if key < 22 else pane


def arc(m, w, s, z, inner, outer, out, tint, back=0, n=None):
    """A raised semicircular band with its shadowed underside."""
    n = n or 14
    if not m.detail:
        n = 6
    p = [(cos(pi*i/n), sin(pi*i/n)) for i in range(n+1)]
    for (a, b), (c, d) in zip(p, p[1:]):
        m.quad(w.pt(s+inner*a, z+inner*b, out), w.pt(s+outer*a, z+outer*b, out),
               w.pt(s+outer*c, z+outer*d, out), w.pt(s+inner*c, z+inner*d, out), tint)
        if m.detail:
            m.quad(w.pt(s+inner*a, z+inner*b, out), w.pt(s+inner*c, z+inner*d, out),
                   w.pt(s+inner*c, z+inner*d, back), w.pt(s+inner*a, z+inner*b, back), dark)
            m.quad(w.pt(s+outer*a, z+outer*b, back), w.pt(s+outer*c, z+outer*d, back),
                   w.pt(s+outer*c, z+outer*d, out), w.pt(s+outer*a, z+outer*b, out), tint)


def sash(m, w, s, z, width, h, tint, out=.06, sill=True):
    """A flat headed opening."""
    w.panel(s, z, width, h, tint, out)
    if m.detail:
        w.panel(s, z+h*.49, width, .09, frame, out+.04)
        w.panel(s, z+h, width+.24, .22, dark, out)
        if sill:
            w.box(s, z-.2, width+.3, .24, .2, stone, .1)


def round_head(m, w, s, z, width, h, tint, out=.06):
    w.arch(s, z, width, h, tint, out, 8 if m.detail else 4)
    if m.detail:
        w.panel(s, z+h*.45, width, .08, frame, out+.04)
        arc(m, w, s, z+h-width/2, width/2, width/2+.2, out+.09, dark, n=8)


def front(m, w):
    mid = w.length/2
    # Street level: engaged brick columns, dark shopfronts, small side entrance.
    for i, s in enumerate(WIDE):
        w.panel(s, .12, 3.4, 4.0, frame, .05)
        w.panel(s, .95, 3.1, 2.25, warm("6e6a60") if i != 1 else pane, .09)
        w.panel(s, 3.4, 3.1, .72, pane, .09)
        # Shallow segmental head
        n = 8 if m.detail else 4
        for j in range(n):
            u, v = -1+2*j/n, -1+2*(j+1)/n
            m.quad(w.pt(s+1.7*u, 4.12, .05), w.pt(s+1.7*v, 4.12, .05),
                   w.pt(s+1.7*v, 4.12+.62*(1-v*v), .05), w.pt(s+1.7*u, 4.12+.62*(1-u*u), .05), pane)
            if m.detail:
                m.quad(w.pt(s+1.7*u, 4.14+.62*(1-u*u), .11), w.pt(s+1.7*v, 4.14+.62*(1-v*v), .11),
                       w.pt(s+1.7*v, 4.44+.62*(1-v*v), .11), w.pt(s+1.7*u, 4.44+.62*(1-u*u), .11), dark)
        if m.detail:
            for d in (-.78, .78):
                w.panel(s+d, .12, .12, 4.45, frame, .13)
            w.panel(s, 3.2, 3.4, .2, frame, .13)
        # Second floor arches
        r = 1.72
        w.arch(s, 5.72, 2*r, 1.0+r, room(3, 1, i), .06, 14 if m.detail else 6)
        arc(m, w, s, 6.72, r, r+.42, .2, dark)
        w.box(s, 5.5, 3.6, .3, .22, stone, .1)
        if m.detail:
            arc(m, w, s, 6.72, r+.42, r+.56, .25, red, .2)
            for d in (-.68, .68):
                w.panel(s+d, 5.72, .13, 2.55, frame, .12)
            w.panel(s, 6.95, 1.36, .11, frame, .12)
    m.box(*w.xy(WIDE[1], .45), 0, 3.0, .9, .38, stone, w.angle)
    w.panel(WIDE[1], .4, 1.5, 2.5, pane, .14)
    # Rounded columns between flat end piers
    for s in (3.75+BAY, 3.75+2*BAY):
        m.box(*w.xy(s, .12), 0, 1.15, .85, 1.05, stone, w.angle)
        m.column(*w.xy(s, .08), 1.05, .47, 5.0, red, 14 if m.detail else 6, cap=False)
        w.box(s, 6.05, 1.18, .9, .55, stone, .12)
    for s, width in ((3.55, .68), (w.length-.52, 1.04)):
        w.box(s, 0, width, .5, 1.05, stone)
        w.box(s, 1.05, width-.1, .4, 5.0, red)
        w.box(s, 6.05, width+.06, .54, .55, stone)
    # Entrance under a pale lunette with a round eye
    w.panel(NARROW, .1, 1.75, 2.4, frame, .06)
    w.box(NARROW, 2.5, 2.7, .4, .36, stone, .1)
    w.arch(NARROW, 2.86, 2.1, 1.15, stone, .12, 12 if m.detail else 5)
    arc(m, w, NARROW, 2.96, 1.05, 1.42, .2, dark)
    if m.detail:
        ring = [w.pt(NARROW+.3*cos(pi*j/6), 3.42+.3*sin(pi*j/6), .16) for j in range(12)]
        for a, b in zip(ring[1:], ring[2:]):
            m.tri(ring[0], a, b, pane)
    w.box(NARROW-.15, 6.05, 3.0, .3, .4, stone, .05)
    sash(m, w, NARROW, 6.65, 1.05, 1.75, room(3, 1, 7), sill=False)
    # Plain oval shields above the arch springings
    if m.detail:
        for s, z, k in ((NARROW, 9.35, .8), (3.75+BAY, 9.35, 1), (3.75+2*BAY, 9.35, 1)):
            m.ellipsoid(*w.pt(s, z, .1), .42*k, .24, .66*k, stone, 10, 6, w.angle)
    # Paired arches on three
    w.box(mid, 10.15, w.length, .36, .5, stone)
    for i, s in enumerate([NARROW, *WIDE]):
        gap, width = (.62, .82) if not i else (.98, 1.36)
        for k, d in enumerate((-gap, gap)):
            round_head(m, w, s+d, 10.78, width, 2.75, room(5, 2, 2*i+k))
        if m.detail:
            m.column(*w.xy(s, .1), 10.65, .17, 1.8, red, 8, cap=False)
            for d in (0, -2*gap, 2*gap):
                w.box(s+d, 12.3, .4, .3, .22, stone, .06)
    w.box(mid, 14.72, w.length, .7, .34, stone, .06)
    w.box(mid, 14.3, w.length, .36, .42, dark, .03)
    # Three calm floors of single and paired windows
    for j, z in enumerate((15.55, 18.6, 21.6)):
        sash(m, w, NARROW, z, 1.5, 2.05, room(7, j+3, 0))
        for i, s in enumerate(WIDE):
            for k, d in enumerate((-.98, .98)):
                sash(m, w, s+d, z, 1.3, 2.05, room(7, j+3, 2*i+k+1))
    # Venetian arches on seven
    w.panel(mid, 26.05, w.length, .24, stone, .09)
    for i, s in enumerate([NARROW, *WIDE]):
        gap, width, r = (.5, .72, .98) if not i else (.78, 1.26, 1.62)
        w.panel(s, 24.62, 2*r, 1.7, red, .12)
        arc(m, w, s, 26.05, r, r+.28, .17, dark)
        w.arch(s, 26.05, 2*r, r, red, .12, 14 if m.detail else 6)
        for k, d in enumerate((-gap, gap)):
            round_head(m, w, s+d, 24.62, width, 2.05, room(11, 6, 2*i+k), .16)
        w.box(s, 24.36, 2*r+.4, .4, .24, stone, .1)
        if m.detail:
            m.column(*w.xy(s, .18), 24.6, .13, 1.4, red, 8, cap=False)
            w.box(s, 25.95, .36, .34, .24, stone, .1)
    # Fifteen small arches form the top floor arcade
    w.box(mid, 28.03, w.length, .34, .2, stone, .06)
    step = w.length/15
    for i in range(15):
        s = (i+.5)*step
        w.arch(s, 28.23, .82, 1.98, room(13, 7, i), .06, 8 if m.detail else 4)
        if m.detail:
            arc(m, w, s, 29.8, .41, .58, .2, dark, n=8)
    for i in range(16):
        s = min(w.length-.17, max(.17, i*step))
        w.box(s, 28.23, .34, .36, 1.45, red)
        if m.detail:
            w.box(s, 29.55, .4, .44, .2, stone)
    # Corbel courses below the copper cornice
    w.box(mid, 30.95, w.length, .36, .7, red, .03)
    if m.detail:
        for z, n in ((30.62, 30), (13.96, 38)):
            for i in range(n):
                w.box((i+.5)*w.length/n, z, .27, .36, .34, dark, .1)
        for i in range(44):
            w.box((i+.5)*w.length/44, 31.3, .2, .2, .22, dark, .2)


FLOORS = (1.45, 5.85, 10.9, 15.65, 18.65, 21.65, 24.75, 28.15)


def alley(m, w):
    # Plain warehouse openings. Spacing is irregular around stairs and hoists.
    bays = [1.7, 4.0, 6.7, 9.0, 11.5, 14.6, 17.6, 20.5, 23.0, 25.5, 28.0, 30.5, 33.2]
    for j, z in enumerate(FLOORS):
        for i, s in enumerate(bays):
            if (i*5+j*3) % 17 == 9:
                continue
            sash(m, w, s, z, .95 if i else 1.1, 1.75 if j < 7 else 1.45, room(17, j, i))
    # Front stone courses return around the corner.
    for z, h, d in ((6.05, .55, .9), (10.15, .5, .55), (14.72, .34, .55), (26.05, .24, .5), (28.03, .2, .5)):
        w.box(d/2, z, d, .2, h, stone, .06)
    if m.detail:
        m.box(*w.xy(5.35, .16), .4, .17, .17, 30.7, metal("94664d"), w.angle)


def build(m):
    ring = rectangle(0, 0, 2*X, 2*Y)
    south, east, north, west = m.walls(ring)
    for w in (south, east, north, west):
        w.panel(w.length/2, -.4, w.length, TOP+.4, red if w is east else side, 0)
    front(m, east)
    alley(m, north)
    # Rear service side toward South Street, estimated.
    for j, z in enumerate(FLOORS):
        for i in range(5):
            if (i+j*2) % 7 != 3:
                sash(m, west, 2.0+i*3.6, z, 1.0, 1.7, room(19, j, i))

    # Flat roof held below the surveyed parapet.
    m.cap(ring, ROOF, gravel)
    for x, y, w, d in ((0, -Y+.2, 2*X, .4), (-X+.2, 0, .4, 2*Y-.8), (0, Y-.2, 2*X, .4), (X-.2, 0, .4, 2*Y-.8)):
        m.box(x, y, ROOF, w, d, TOP-ROOF, side, bottom=False, top=metal("8b9189"))
    # Copper cornice: deep over the avenue, shallow along the alley.
    east.box(Y, 31.72, 2*Y, 1.0, .4, copper, .18)
    east.box(Y, 32.12, 2*Y, 1.5, .52, copper, .1)
    for a, b in ((-X, -2.64), (5.1, X)):
        m.box((a+b)/2, Y+.02, 32.05, b-a, .56, .6, copper)

    # Lift and stair blocks from the roof survey.
    m.box(1.23, 6.57, ROOF, 7.74, 5.26, 3.3, side, top=gravel, bottom=False)
    m.box(-.25, 6.87, 34.5, 4.78, 4.66, .9, side, top=gravel, bottom=False)
    m.box(1.23, Y+.02, 34.16, 7.9, .5, .4, copper)
    m.box(13.77, -6.58, ROOF, 6.15, 3.8, 3.3, side, top=gravel, bottom=False)
    if m.detail:
        for x in (-1.1, .9, 3.4):
            north.arch(X-x, 31.9, .85, 1.7, pane, .09, 8)
        m.box(10.6, -6.6, ROOF, .1, 1.0, 2.1, frame)

    # Timber decks with glazed stair hatches, from recent overhead photos.
    for x, y, w, d, hatch in ((-12.6, -4.3, 4.2, 5.9, 1), (4.9, -4.8, 4.3, 5.9, 1), (12.7, 3.4, 4.3, 5.8, -1)):
        m.box(x, y, ROOF, w, d, .5, timber, bottom=False)
        m.box(x+hatch*(w/2+.55), y+.7*hatch, ROOF, 1.1, 3.0, 1.0, metal("c9cfd0"),
              top=glass("708b98"), bottom=False)
        if m.detail:
            for i in range(1, 6):
                m.box(x-w/2+i*w/6, y, ROOF+.5, .05, d, .02, "8f6e55", bottom=False)
            c = [(x-w/2, y-d/2), (x+w/2, y-d/2), (x+w/2, y+d/2), (x-w/2, y+d/2)]
            for p in c:
                m.box(*p, ROOF, .09, .09, 1.55, frame)
            for z in (1.05, 1.5):
                for a, b in zip(c, c[1:]+c[:1]):
                    m.beam((*a, ROOF+z), (*b, ROOF+z), .025, frame, 3)
    # Surveyed plant and vent
    m.box(6.95, 6.65, ROOF+.35, 2.75, 1.35, 1.35, "d8d9d3", .62)
    m.box(-4.65, 4.7, ROOF, 1.1, 2.1, 1.65, "d0d2ce", bottom=False)
    m.box(1.24, -8.0, ROOF, .95, .95, 1.8, stone, bottom=False)
    # Clusters of small condensers between the decks
    units = [(-8.6, 1.4), (-7.1, 2.1), (-8.3, -.2), (-6.7, .5), (-5.5, 1.0),
             (-8.7, -4.4), (-7.4, -3.9), (-8.9, -6.2), (-7.5, -5.7), (-6.1, -4.7), (-6.4, -6.6),
             (-3.6, -.9), (-2.2, -.4), (-3.9, -2.6), (-2.5, -2.1), (-1.0, -1.5), (.6, -.2),
             (-3.5, -4.4), (-2.0, -3.8), (-.4, -3.2), (1.3, -1.6), (-2.9, -6.0), (-1.2, -5.2)]
    for i, (x, y) in enumerate(units):
        if m.detail or i % 2 == 0:
            m.box(x, y, ROOF, .8, .8, .95, "b9bdba", bottom=False)
            if m.detail:
                m.box(x, y, ROOF+.95, .55, .55, .03, "4c5254", bottom=False)
