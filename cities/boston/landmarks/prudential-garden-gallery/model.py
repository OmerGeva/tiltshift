"""The glazed lean-to on the garden side of the Prudential Center's Belvidere wing.

Plan from the municipal survey, roof slope and garden deck from public lidar.
Local x runs south along the shopping wing and y runs east toward the garden.
"""
from math import cos, sin, pi
from art import glass, metal, warm, ashlar

PLACE = dict(name="Prudential Garden Gallery", at=[-71.0825179, 42.3464032], angle=-70.33,
             group="building", view=[-1, 2, 6.8, 19.75, 56, -128], detail=52,
             replace=[[0, 0, 4, 4]])

X0, Y0 = -15.53, -3.0       # North end of the party wall, from the survey corner
LENGTH, DEPTH, BOW = 29.78, 6.18, 5.7
DECK = 4.9                  # Garden level above the map's local grade
HIGH, FALL = 10.7, .287     # Roof plane at the wall and its slope
BAYS, TURNS = 14, 6

PANE = glass("4c6d70")
ROOF = glass("49625f")
LIT = [warm("6d7564"), warm("62706a")]
WHITE = "e3e6e0"
STEEL = metal("c9d2d1")
STONE = ashlar("cbbfa9")
COPING = "ddd5c4"
PARTY = "b9b3a5"


def roof(y):
    return HIGH - FALL*(y-Y0)


def front():
    """South to north along the straight glass, then around the quarter ellipse."""
    pitch = (LENGTH-BOW)/BAYS
    path = [(X0+LENGTH-i*pitch, Y0+DEPTH) for i in range(BAYS+1)]
    for i in range(1, TURNS+1):
        a = pi/2*i/TURNS
        path.append((X0+BOW*(1-sin(a)), Y0+DEPTH*cos(a)))
    return path


def reach(x):
    """Width of the roof at this point along the building."""
    u = max(0, 1-(x-X0)/BOW)
    return DEPTH*max(0, 1-u*u)**.5


def strip(m, wall, low, high, tint, out):
    """A continuous band whose heights can follow the falling roof."""
    n = wall.length
    a, b = low
    c, d = high
    m.quad(wall.pt(0, a, out), wall.pt(n, b, out), wall.pt(n, d, out), wall.pt(0, c, out), tint)


def facade(m, path):
    for i, (a, b) in enumerate(zip(path, path[1:])):
        w = m.wall(a, b)
        za, zb = roof(a[1]), roof(b[1])
        strip(m, w, (DECK, DECK), (za, zb), PANE, 0)
        # Occupied bays stay the same at both scales, broken by dark ones.
        if i in (1, 4, 5, 8, 11, 13, 16, 18):
            w.panel(w.length/2, DECK+.48, w.length-.3, 1.93, LIT[i % 2], .035)
        if i in (2, 8, 14):
            w.panel(w.length/2, DECK+2.6, w.length-.3, .72, LIT[(i+1) % 2], .035)
        # White gutter follows the roof edge all the way into the party wall.
        strip(m, w, (za-.36, zb-.36), (za+.1, zb+.1), WHITE, .17)
        p, q = w.pt(0, za+.1, .17), w.pt(w.length, zb+.1, .17)
        m.quad(p, q, w.pt(w.length, zb+.1, -.17), w.pt(0, za+.1, -.17), WHITE)
        w.box(0, DECK, .13, .17, za-DECK-.3, STEEL, .04)
        w.box(w.length/2, DECK+2.46, w.length, .13, .1, STEEL, .04)
        if m.detail:
            m.quad(w.pt(0, za-.36, 0), w.pt(w.length, zb-.36, 0),
                   w.pt(w.length, zb-.36, .17), w.pt(0, za-.36, .17), WHITE)
            w.box(w.length/2, DECK, w.length, .2, .36, STEEL, .05)
            w.box(w.length/2, DECK+.36, .06, .1, min(za, zb)-DECK-.7, STEEL, .03)
            w.box(w.length/2, DECK+1.38, w.length, .07, .055, STEEL, .03)


def glazing(m, path):
    ring = [(X0, Y0), (X0+LENGTH, Y0)] + path[:-1]
    # A lean-to plane is convex, so one fan covers the whole roof.
    top = [(x, y, roof(y)) for x, y in ring]
    for b, c in zip(top[1:], top[2:]):
        m.tri(top[0], b, c, ROOF)
    # Transverse ribs remain parallel through the rounded north end.
    n = 17
    for i in range(1, n+1):
        x = X0+LENGTH*i/n - (.08 if i == n else 0)
        y = Y0+reach(x)-.12
        lo, hi = roof(y), roof(Y0)
        r, h = .062, .11
        a, b = (x-r, Y0), (x+r, Y0)
        m.quad((*a, hi+h), (*b, hi+h), (x+r, y, lo+h), (x-r, y, lo+h), WHITE)
        m.quad((*b, hi), (x+r, y, lo), (x+r, y, lo+h), (*b, hi+h), WHITE)
        m.quad((x-r, y, lo), (*a, hi), (*a, hi+h), (x-r, y, lo+h), WHITE)
    if m.detail:
        for t in (2.08, 4.14):
            start = X0+BOW*(1-(1-(t/DEPTH)**2)**.5)+.1
            z, y = roof(Y0+t), Y0+t
            m.quad((start, y-.035, z+.045), (X0+LENGTH, y-.035, z+.045),
                   (X0+LENGTH, y+.035, z+.035), (start, y+.035, z+.035), STEEL)
    # Lead flashing at the junction with the shopping wing.
    m.box(X0+LENGTH/2, Y0+.1, HIGH-.12, LENGTH, .24, .26, STEEL)


def build(m):
    path = front()
    ring = [(X0, Y0), (X0+LENGTH, Y0)] + path[:-1]
    # The real garden sits on a deck. The map draws grade below it, so a
    # plain stone base carries the measured floor down to that surface.
    m.prism(ring, -1.2, DECK, STONE, cap=False)
    for a, b in zip(path, path[1:]):
        w = m.wall(a, b)
        w.box(w.length/2, DECK-.3, w.length+.05, .3, .3, COPING, .06)
        if m.detail:
            w.box(0, 0, .28, .14, DECK-.3, COPING, .03)
    back = m.wall(ring[0], ring[1])
    back.panel(LENGTH/2, DECK, LENGTH, HIGH-DECK, PARTY, 0)
    end = m.wall(ring[1], ring[2])
    strip(m, end, (DECK, DECK), (HIGH, roof(Y0+DEPTH)), PARTY, 0)
    facade(m, path)
    glazing(m, path)
