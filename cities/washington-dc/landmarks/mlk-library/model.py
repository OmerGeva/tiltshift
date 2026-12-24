"""Mies's black steel library, with the curved fifth floor and roof garden of 2020."""
from math import cos, sin, atan2, hypot, tau
from art import rectangle, metal, glass, clear_glass, brick, warm, pavers, leaf
from details import shrub

PLACE = dict(
    name='Martin Luther King Jr. Memorial Library',
    at=[-77.02476889, 38.89869816],
    angle=0,
    group='civic',
    order=93,
    detail=62,
    replace=[[0.0, 0.0, 4, 4]],
    view=[0.0, -1.0, 10, 18.05, 47, -39],
)

steel = metal("27282b")
edge = metal("1e1f22")
spandrel = metal("303135")
bronze = metal("3b3433")
rib = metal("50464a")
beige = brick("c9b48c")
pane = glass("5e5147")          # bronze-tinted upper floors
clear = glass("71868a")         # clear ground floor
paving = pavers("d6d0c3")
granite = pavers("bdbbb7")
gravel = "d8d2c4"
sedum = leaf("5f7442")
meadow = leaf("80854a")
soffit = "cfcac0"

# Heights above local ground. The planted top roof sits on the surveyed median.
SOFFIT, PARAPET, DECK = 4.78, 19.25, 19.06
FLOORS = (5.63, 10.10, 14.57, 19.04)
CANOPY, FASCIA, TOP = 22.65, 23.34, 23.62
BAY = 109.7/12


def inset(ring, d):
    """Move every edge of a convex counterclockwise ring inward."""
    lines = []
    for (a, b), (c, e) in zip(ring, ring[1:]+ring[:1]):
        n = hypot(c-a, e-b)
        u, v = (c-a)/n, (e-b)/n
        lines.append((a-v*d, b+u*d, u, v))
    out = []
    for (x, y, u, v), (p, q, r, s) in zip(lines[-1:]+lines[:-1], lines):
        t = ((p-x)*s-(q-y)*r)/(u*s-v*r)
        out.append((x+u*t, y+v*t))
    return out


def rounded(ring, r, n):
    """Tangent arcs at the corners of a convex ring."""
    middle, out = inset(ring, r), []
    for i, (x, y) in enumerate(middle):
        a, b, c = ring[i-1], ring[i], ring[(i+1) % len(ring)]
        start = atan2(b[1]-a[1], b[0]-a[0])-tau/4
        sweep = (atan2(c[1]-b[1], c[0]-b[0])-tau/4-start) % tau
        out += [(x+r*cos(start+sweep*k/n), y+r*sin(start+sweep*k/n)) for k in range(n+1)]
    return out


def occupied(i, floor, side):
    """About a quarter of the rooms, never stacked directly over each other."""
    def lit(f):
        return (i*i*3+i*5+f*23+side*31) % 19 in (0, 3, 8, 11, 14)
    return lit(floor) and not (floor and lit(floor-1))


def ground_floor(m):
    # Granite carries the sidewalk into the loggia.
    with m.drape():
        for x, y, w, d in ((0, -22.95, 109.6, 9.1), (-53.35, 3.05, 2.9, 42.9), (53.35, 3.05, 2.9, 42.9)):
            m.cap(rectangle(x, y, w, d), .07, granite)
    # Deep loggia on G Street, a third as deep on the other three sides.
    plan = rectangle(0, 3.05, 103.6, 42.9)
    m.prism(plan, -2.1, SOFFIT, clear, cap=False)
    m.quad(*[(*p, SOFFIT) for p in rectangle(0, 0, 109.6, 54.7)[::-1]], soffit)
    for j, w in enumerate(m.walls(plan)):
        n = round(w.length/3.05)
        step = w.length/n
        for i in range(n):
            if (7*i+3*j) % 5 in (0, 2) or j == 0 and 13 < i < 20:
                w.panel(step*(i+.5), .15, step-.3, SOFFIT-.35, warm("71807c"), .04)
        if m.detail:
            for i in range(n+1):
                w.panel(min(max(step*i, .1), w.length-.1), -2.1, .17, SOFFIT+2.1, steel, .09)
            for z in (.02, 2.35, SOFFIT-.2):
                w.panel(w.length/2, z, w.length, .16, steel, .075)
    for side in (-1, 1):
        # Brick stair cores flank the glass entrance.
        m.box(side*21.35, -18.75, -2.1, 12.1, 3.3, SOFFIT+2.1, beige, top=False)
        # Service end: brick either side of four recessed docks.
        m.box(side*18.3, 24.55, -2.1, 18.2, .5, SOFFIT+2.1, beige, top=False)
        for k in (.5, 1.5):
            m.box(side*k*BAY/2, 24.55, -2.1, 3.6, .3, 5.3, edge)
        # Low walls shelter the parking ramps behind the library.
        m.box(side*38, 34.2, -2.3, 33, .42, 3.4, beige, top=gravel)
        m.box(side*54.5, 30.7, -2.3, .42, 7.4, 3.4, beige, top=gravel)
        if m.detail:
            m.box(side*3.05, -18.5, -1.5, 2.6, .24, 3.2, edge)
            for u in (-.6, .6):
                m.wall((side*3.05-1.3, -18.63), (side*3.05+1.3, -18.63)).panel(1.3+u, -.85, 1, 2.35, warm("7d8984"), .02)
    m.box(0, 24.5, 3.2, 2*BAY, .4, SOFFIT-3.2, beige, top=False)


def frame(m):
    # Three identical upper floors: twelve by six bays, three panes to a bay.
    shell = rectangle(0, 0, 109.7, 54.86)
    m.prism(shell, SOFFIT, DECK, pane, cap=paving)
    for i in range(13):
        for j in range(7):
            if i in (0, 12) or j in (0, 6):
                m.box((i-6)*(BAY-.045), (j-3)*(BAY-.09), -2.1, .62, .62, SOFFIT+2.15,
                      steel, top=False, bottom=False)
    for j, w in enumerate(m.walls(shell)):
        bays = 6 if j % 2 else 12
        step = w.length/(3*bays)
        for f, z in enumerate(FLOORS):
            top = PARAPET if f == 3 else z+.3
            w.box(w.length/2, z-.85, w.length+.24, .3, top-z+.85, spandrel, -.03)
            if f == 3:
                continue
            for i in range(3*bays):
                # Occupied reading rooms fall in short, uneven groups.
                if occupied(i, f, j):
                    w.panel(step*(i+.5), z+.36, step-.5, 3.15, warm("51473f"), .035)
        for i in range(3*bays+1):
            s = min(max(step*i, .28), w.length-.28)
            if i % 3 == 0:
                w.box(s, SOFFIT, .56, .3, PARAPET-SOFFIT-.03, steel, .09)
            if m.detail:
                # Applied wide-flange mullions stop just below the roof line.
                w.box(s, SOFFIT+.02, .2, .36, PARAPET-SOFFIT-.2, edge, .3)
            elif i % 3:
                w.panel(s, SOFFIT, .24, PARAPET-SOFFIT-.1, steel, .2)
        if j == 0:
            for i in range(1, 12, 2):
                m.light(*w.xy((i+.5)*BAY-BAY/2, -4), 4.3, 9.4, "ffcc93")
    # Flag above G Street.
    x, y, z = -BAY, -27.5, 12.2
    m.beam((x, y, z), (x, y-4.9, z+3.4), .09, "d3d5d4", 5)
    a, b = (y-2, z+1.35), (y-4.7, z+3.2)
    for k in range(5):
        p, q = k/5, (k+1)/5
        face = [(x, a[0], a[1]-2.3*q), (x, b[0], b[1]-2.3*q),
                (x, b[0], b[1]-2.3*p), (x, a[0], a[1]-2.3*p)]
        tint = "eee9df" if k % 2 else "b13b43"
        m.quad(*face, tint)
        m.quad(*face[::-1], tint)


def garden(m):
    def bed(ring, z, tint, side="6a5549"):
        m.prism(ring, DECK, z, side, tint)
    # Sedum west and north, crossed by narrow service paths.
    for ring in (
        [(-53.4, 18.2), (-36, 6.6), (-36, 20), (-22.2, 20), (-22.2, 26.1), (-53.4, 26.1)],
        [(-53.4, -13.6), (-32, -9.4), (-35, 4.4), (-53.4, 16.7)],
        [(-53.4, -26.1), (-25.6, -26.1), (-25.6, -17), (-31, -17), (-31, -10.7), (-53.4, -15.1)],
        [(-20.8, 20), (20, 20), (20, 26.1), (-20.8, 26.1)],
        [(21.4, 20), (40, 20), (42, 23.6), (53.4, 23.6), (53.4, 26.1), (21.4, 26.1)],
    ):
        bed(ring, DECK+.14, sedum, gravel)
    # Raised angular beds leave a web of walks on the public terrace.
    beds = (
        [(43.2, 10.6), (51.2, 13.4), (51.2, 21), (44.6, 21)],
        [(43, 5.2), (46.6, 2.6), (51.4, 7.8), (50.7, 10.8)],
        [(48, 1.8), (51.3, -1), (51.3, 4.6)],
        [(41.4, 2.6), (43.6, .2), (44.6, 1.2), (42.3, 3)],
        [(44.6, -2), (47.2, -4.2), (49.4, -2.6), (46.4, .1)],
        [(47.4, -6.6), (51.2, -8), (51.2, -4.6), (49.4, -4.3)],
        [(39.6, -8.6), (41.6, -13.6), (45.6, -16.2), (50.2, -13.6), (49.8, -12)],
        [(41.4, -5.4), (44.4, -6.6), (43, -4.4)],
        [(37.4, -16.8), (41, -14.8), (42.6, -17.4), (38, -19.4)],
        [(38.2, -22.8), (39.6, -24.2), (46.4, -23.8), (43.4, -19.6)],
        [(46.8, -19), (50.6, -20.8), (51.4, -16.6), (50.4, -15.9)],
    )
    for i, ring in enumerate(beds):
        bed(ring, DECK+.5, sedum if i % 3 else meadow)
    for i, (a, b) in enumerate(((-19.8, -7), (-1.8, 7.2), (11.8, 29.6))):
        bed([(a+.9, -24.6), (b-1.2, -24.6), (b, -22.9), (b, -20.6), (a, -20.6)],
            DECK+.5, meadow if i == 1 else sedum)
    if m.detail:
        for i, ring in enumerate(beds[:3]+beds[4:7]+beds[9:]):
            x, y = [sum(c)/len(ring) for c in zip(*ring)]
            for k in range(3 if i in (0, 5) else 1):
                shrub(m, x+(k-.5*(i in (0, 5)))*1.7, y+(k % 2)*1.5, DECK+.42, .62+.12*(k+i) % .3,
                      ("6b8a48", "b59a4b", "7c8f55")[(i+k) % 3], 6)
        for x, y in ((41, 8), (43.5, 8.6), (39, -2.4), (41.2, -1.2), (36, -23.6)):
            m.column(x, y, DECK, .1, .7, bronze, 5, cap=False)
            m.column(x, y, DECK+.7, .58, .07, "ded8cb", 8)
    # Glass guard encloses only the public side of the roof.
    guard = [(-24.6, -20.2), (-24.6, -25.9), (53.2, -25.9), (53.2, 23.1), (43.5, 23.1)]
    for a, b in zip(guard, guard[1:]):
        w = m.wall(a, b)
        w.box(w.length/2, DECK, w.length, .07, 1.08, clear_glass("b9d2d3"))


def fifth_floor(m):
    n = 6 if m.detail else 3
    outline = [(-33.9, -21.6), (33.9, -21.6), (43.6, 22.8), (-43.6, 22.8)]
    walls = inset(outline, 4.1)
    m.prism(rounded(walls, 3, n), DECK, CANOPY, bronze, cap=False)
    for j, w in enumerate(m.walls(walls)):
        c = w.length/2
        glazed = (30, 23, 0, 17)[j]
        count = round(glazed/2.9)
        for i in range(count):
            s = c+glazed*((i+.5)/count-.5)
            lit = (3*i+j) % 5 in (0, 3)
            w.panel(s, DECK+.16, glazed/count-.16, 3.24,
                    warm("6d7d7f") if lit else glass("6d7f84"), .06)
        if m.detail:
            total = int((w.length-7)/1.15)
            for i in range(total+1):
                s = c+1.15*(i-total/2)
                if abs(s-c) > glazed/2:
                    w.panel(s, DECK, .2, CANOPY-DECK, rib, .1)
    # The overhang bears on slim posts at the open ends.
    posts = inset(outline, 1.9)
    for j in (1, 3):
        w = m.wall(posts[j], posts[(j+1) % 4])
        for t in (.14, .38, .62, .86):
            m.column(*w.xy(t*w.length), DECK, .2, CANOPY-DECK, bronze, 7 if m.detail else 4, cap=False)
    rim = rounded(outline, 4.8, n)
    m.prism(rim, CANOPY, FASCIA, bronze, cap=metal("454145"))
    m.cap(rim[::-1], CANOPY-.01, soffit)

    # Pale perimeter, then three planted fields divided by two walks.
    m.prism(rounded(inset(outline, 2.9), 1.3, 3 if m.detail else 1), FASCIA, TOP-.12, bronze, gravel)
    a, b, c, d = inset(outline, 4.1)
    def side(y):
        return b[0]+(c[0]-b[0])*(y-b[1])/(c[1]-b[1])
    lo, hi = b[1], c[1]
    for ring in ([(a[0], lo), (-14.2, lo), (-14.2, hi), (-side(hi), hi)],
                 [(-12.7, lo), (12.3, lo), (12.3, 12.2), (-12.7, 12.2)],
                 [(13.8, lo), (b[0], lo), (side(hi), hi), (13.8, hi)]):
        m.prism(ring, TOP-.12, TOP, "66734d", sedum)
    # Stair and lift housings above the four original cores.
    for x, y, h in ((-26, 16.7, 1.25), (26, 16.7, 1.25), (-26.2, 11, .8), (26.2, 11, .8),
                    (-23.8, -10.6, 1.1), (23.7, -10.6, 1.1), (11, 16.4, 1.25)):
        m.box(x, y, TOP-.1, 3.8, 3.8, h, bronze, bottom=False)
        m.box(x, y, TOP-.1+h, 3.2, 3.2, .08, "d2cdc2", bottom=False)
    # Open equipment yard on the north edge, and two trios of round skylights.
    m.box(.3, 16.2, TOP-.1, 17.4, 5.5, .14, "4b4d50", bottom=False)
    for x, w in ((-4.2, 7.6), (5.6, 4.2)):
        m.box(x, 17.2, TOP+.04, w, 3.1, 1.36, "a9aeaf", bottom=False)
        for u in ((-1.8, 1.8) if w > 5 else (0,)):
            m.column(x+u, 17.2, TOP+1.4, 1.25, .2, "54606a", 14 if m.detail else 7)
            if m.detail:
                m.column(x+u, 17.2, TOP+1.6, .42, .08, "b7bcbd", 8)
    if m.detail:
        for y in (13.5, 18.95):
            for k in range(3):
                m.box(.3, y, TOP+.3+.36*k, 17.4, .1, .13, bronze)
    for x in (-15, 14.4):
        m.box(x, -13.9, TOP-.1, 4.6, 4.8, .13, gravel, bottom=False)
        for u, v in ((-1.1, -.8), (1.1, -.8), (0, 1.1)):
            m.column(x+u, -13.9+v, TOP+.03, .95, .32, "b8bdbd", 12 if m.detail else 6,
                     .74, cap=glass("9fb6bf"))
    # Tallest rooftop return in the 2024 survey, interpreted as a flue.
    for x, y, h in ((-19.2, 11.2, 26.31), (16.8, 14.6, 25.3)):
        m.box(x, y, TOP-.1, 1.7, 1.7, .5, "b3b5b1", bottom=False)
        m.column(x, y, TOP+.4, .28, h-TOP-.4, "8b9091", 8 if m.detail else 5)


def build(m):
    ground_floor(m)
    frame(m)
    garden(m)
    fifth_floor(m)
