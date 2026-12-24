"""Wren Building, William and Mary. Original geometry in local metres.

Massing, roof planes, chimneys, dormer bays and step landings follow USGS
lidar returns. Openings and ornament are approximate. +X faces the College
Yard, -X the open courtyard between the hall and chapel wings.
"""
from math import cos, sin, pi, tau
import numpy as np
import mapbox_earcut as earcut
from art import brick, shingle, washed, glass, warm, metal, circle

PLACE = dict(
    name="Wren Building",
    at=[-76.7090607652, 37.2708152867],
    angle=0,
    group="landmark",
    order=40,
    detail=58,
    replace=[],
    view=[0, 0, 7.4, 19.3, 57, -56],
)

wall = brick("cb9274")
base = brick("bb8269")
rubbed = "b65c42"
cream = "e9ddc0"
door = "d8caa6"
roof = shingle("7b756d")
flue = brick("bd7a5f")
stone = "cfc8ba"
iron = "343a3b"
plaster = washed("f1d9ae")

EAVE, RIDGE = 9.9, 15.0
COURT_EAVE = 12.75
FRONT_BAYS = [3.6, 6.1, 8.4, 10.85, 13.3, 15.7]      # lidar dormer bays
SIDE_BAYS = [4.6, 7.0, 9.35, 11.8, 14.15]
WING_BAYS = [-13.45, -10.1, -6.7, -3.35, .25]


def room(k, share=5):
    """A stable choice of occupied rooms, identical at both detail levels."""
    return warm("5f6660") if (k*k*13+k*5) % 97 % share == 0 else glass("53636a")


def pierced(w, s0, s1, z0, z1, holes, tint):
    """A brick wall with real openings, facing the wall's right-hand side."""
    rings = [[(s0, z0), (s1, z0), (s1, z1), (s0, z1)]] + holes
    pts = np.array([p for r in rings for p in r], dtype=np.float64)
    ends = np.cumsum([len(r) for r in rings], dtype=np.uint32)
    for i, j, k in earcut.triangulate_float64(pts, ends).reshape(-1, 3):
        a, b, c = pts[i], pts[j], pts[k]
        if (b[0]-a[0])*(c[1]-a[1]) < (b[1]-a[1])*(c[0]-a[0]):
            b, c = c, b
        w.model.tri(w.pt(*a), w.pt(*b), w.pt(*c), tint)


def arch_ring(s, z, width, h, n):
    r = width/2
    return [(s-r, z), (s+r, z)] + [(s+r*cos(pi*i/n), z+h-r+r*sin(pi*i/n)) for i in range(n+1)]


def hood(w, s, spring, r, thick, tint, out, n=10):
    """Flat ring of rubbed brick voussoirs over an arch."""
    def at(i, q):
        return w.pt(s+q*cos(pi*i/n), spring+q*sin(pi*i/n), out)
    for i in range(n):
        w.model.quad(at(i, r), at(i, r+thick), at(i+1, r+thick), at(i+1, r), tint)


def sash(w, s, z, width, h, pane):
    if not w.model.detail:
        w.panel(s, z, width, h, pane, .06)
        return
    w.panel(s, z+h, width+.2, .2, rubbed, .03)
    w.panel(s, z, width, h, cream, .05)
    w.panel(s, z+.09, width-.18, h-.17, pane, .08)
    for i in (1, 2):
        w.panel(s-width/2+.09+(width-.18)*i/3, z+.09, .035, h-.17, cream, .1)
    for i in (1, 2, 3):
        w.panel(s, z+h*i/4-.02, width-.18, .07 if i == 2 else .035, cream, .11)
    w.box(s, z-.08, width+.12, .16, .08, cream, .05)


def arched(w, s, z, width, h, pane):
    if not w.model.detail:
        w.arch(s, z, width, h, pane, .06, 4)
        return
    r = width/2
    hood(w, s, z+h-r, r, .22, rubbed, .03, 8)
    w.arch(s, z, width, h, cream, .05, 8)
    w.arch(s, z+.1, width-.22, h-.21, pane, .08, 8)
    for i in (1, 2, 3):
        w.panel(s-r+width*i/4, z+.1, .035, h-(.5 if i != 2 else .2), cream, .1)
    for i in range(1, 6):
        w.panel(s, z+h*i/6.6, width-.22, .035, cream, .11)
    w.box(s, z-.09, width+.16, .18, .09, cream, .06)


def bullseye(w, s, z, r, pane, spokes):
    n = 20 if w.model.detail else 10
    def at(i, q, out):
        return w.pt(s+q*cos(tau*i/n), z+q*sin(tau*i/n), out)
    for i in range(n):
        w.model.tri(w.pt(s, z, .08), at(i, r, .08), at(i+1, r, .08), pane)
        w.model.quad(at(i, r, .08), at(i, r+.17, .06), at(i+1, r+.17, .06), at(i+1, r, .08), cream)
        if w.model.detail:
            w.model.quad(at(i, r+.17, .04), at(i, r+.4, .03), at(i+1, r+.4, .03), at(i+1, r+.17, .04), rubbed)
            if r > 1:
                w.model.quad(at(i, r*.58, .11), at(i, r*.62, .11), at(i+1, r*.62, .11), at(i+1, r*.58, .11), cream)
    if w.model.detail:
        for i in range(spokes):
            a = pi*i/spokes
            d, e = (cos(a), sin(a)), (-sin(a)*.022, cos(a)*.022)
            w.model.quad(*[w.pt(s+q*r*d[0]+k*e[0], z+q*r*d[1]+k*e[1], .1)
                           for q, k in ((-1, -1), (1, -1), (1, 1), (-1, 1))], cream)


def panelled(w, s, z, width, h):
    """Broad arched double door in a brick surround."""
    n = 10 if w.model.detail else 5
    r = width/2
    hood(w, s, z+h-r, r, .42, rubbed, .07, n)
    w.arch(s, z, width, h, door, .06, n)
    if w.model.detail:
        w.panel(s, z, .05, h-.1, "a79a7c", .08)
        w.panel(s, z+h-r-.05, width, .1, cream, .09)
        for sign in (-1, 1):
            for q in (.27, .73):
                for i in range(3):
                    w.panel(s+sign*r*q, z+.18+i*(h-r-.2)/3, r*.35, (h-r-.2)/3-.16, "c6b791", .08)


def dormer(m, w, s, k, pane):
    """Gabled dormer. W walks along the eave, K is the main roof slope."""
    set_back, half, top, peak = .85, .66, 12.32, 13.05
    def back(z):
        return -(z-EAVE)/k
    z0 = EAVE+k*set_back-.04
    f = -set_back
    m.quad(w.pt(s-half, z0, f), w.pt(s+half, z0, f), w.pt(s+half, top, f), w.pt(s-half, top, f), cream)
    m.tri(w.pt(s-half, top, f), w.pt(s+half, top, f), w.pt(s, peak-.05, f), cream)
    m.tri(w.pt(s+half, z0, f), w.pt(s+half, top, back(top)), w.pt(s+half, top, f), cream)
    m.tri(w.pt(s-half, z0, f), w.pt(s-half, top, f), w.pt(s-half, top, back(top)), cream)
    e, lip = half+.13, f+.14
    low = top-.1
    m.quad(w.pt(s+e, low, lip), w.pt(s+e, low, back(low)), w.pt(s, peak, back(peak)), w.pt(s, peak, lip), roof)
    m.quad(w.pt(s-e, low, back(low)), w.pt(s-e, low, lip), w.pt(s, peak, lip), w.pt(s, peak, back(peak)), roof)
    w.panel(s, z0+.22, .84, top-z0-.36, pane, f+.05)
    if m.detail:
        for i in (1, 2):
            w.panel(s-.42+.84*i/3, z0+.22, .035, top-z0-.36, cream, f+.07)
        for i in (1, 2, 3):
            w.panel(s, z0+.22+(top-z0-.36)*i/4, .84, .04, cream, f+.08)
        for sign in (-1, 1):
            m.beam(w.pt(s+sign*e, low, lip), w.pt(s, peak, lip), .05, cream, 4)


def cornice(w, z, a=None, b=None, out=.2):
    """White eaves course with modillions close up."""
    a, b = -.38 if a is None else a, w.length+.38 if b is None else b
    w.box((a+b)/2, z-.44, b-a, .42, .42, cream, out)
    if w.model.detail:
        n = max(2, round((b-a)/.62))
        for i in range(n):
            s = a+(b-a)*(i+.5)/n
            w.panel(s, z-.56, .16, .14, cream, out+.1)


def stair(m, x, y, dx, dy, width, height, landing, run, rails=True):
    """Landing against a wall and a straight flight. DX,DY points outward."""
    n = 7 if m.detail else 3
    def slab(d0, d1, top):
        c = (d0+d1)/2
        w, d = (d1-d0, width) if dx else (width, d1-d0)
        m.box(x+dx*c, y+dy*c, -.25, w, d, top+.25, stone, bottom=False)
    slab(0, landing, height)
    for i in range(n-1):
        slab(landing+run*i/(n-1), landing+run*(i+1)/(n-1), height*(n-1-i)/n)
    if rails and m.detail:
        for sign in (-1, 1):
            q = sign*(width/2-.18)
            def at(d, z):
                return (x+dx*d-dy*q, y+dy*d+dx*q, z)
            path = [at(.1, height+.92), at(landing, height+.92), at(landing+run, 1.0)]
            m.rail(path, .03, iron, 4)
            for i in range(5):
                d = landing+run*i/4
                g = height*(1-i/4)
                m.beam(at(d, g), at(d, g+1.0 if i == 4 else g+.92), .022, iron, 4)


def balcony(w, s, z):
    w.box(s, z, 5.1, 1.0, .22, cream, .5)
    w.box(s, z+1.0, 5.1, .1, .1, cream, .95)
    if w.model.detail:
        for sign in (-1, 1):
            a = w.xy(s+sign*2.5, .95)
            b = w.xy(s+sign*2.5, 0)
            w.model.beam((*a, z+1.05), (*b, z+1.05), .05, cream, 4)
            w.box(s+sign*2.5, z+.22, .12, .12, .82, cream, .95)
        for i in range(25):
            w.panel(s-2.4+4.8*i/24, z+.22, .07, .8, cream, .95)
    else:
        w.panel(s, z+.22, 5.1, .8, cream, .95)


def stack(m, x, y, top, wx, wy, z=12.4):
    m.box(x, y, z, wx, wy, top-.62-z, flue, top=False, bottom=False)
    m.box(x, y, top-.62, wx+.22, wy+.22, .4, flue)
    m.box(x, y, top-.22, wx+.04, wy+.04, .22, flue, top="5c4740")


def cupola(m, x, y):
    """Six-sided lantern. Lidar resolves the cap to 20.7 m, not the thin vane."""
    ph = pi/6
    ring = circle(x, y, 1.5, 6, ph)
    m.prism(ring, 13.4, 18.55, cream, cap=False)
    m.column(x, y, 18.55, 1.62, .22, cream, 6, 1.92, cap=False, phase=ph)
    m.column(x, y, 18.77, 1.92, .22, cream, 6, phase=ph, cap=roof)
    prof = [(1.72, 18.99), (1.22, 19.34), (1.04, 19.82), (.72, 20.32), (.3, 20.62), (0, 20.7)]
    n = 12 if m.detail else 6
    for (r, a), (q, b) in zip(prof, prof[1:]):
        m.column(x, y, a, r, b-a, roof, n, q, cap=False, phase=ph)
    for i, w in enumerate(m.walls(ring)):
        c = w.length/2
        louvre = i in (2, 5)
        w.panel(c, 16.75, .86, 1.5, "9c998c" if louvre else glass("7f979f"), .04)
        if m.detail:
            w.panel(c, 16.35, w.length, .12, "cfc2a2", .05)
            for j in range(1, 7 if louvre else 4):
                w.panel(c, 16.75+1.5*j/(7 if louvre else 4), .86, .07, cream, .06)
            if not louvre:
                w.panel(c, 16.75, .05, 1.5, cream, .07)
        if i == 5:
            k = 16 if m.detail else 8
            for j in range(k):
                m.tri(w.pt(c, 15.75, .07), w.pt(c+.5*cos(tau*j/k), 15.75+.5*sin(tau*j/k), .07),
                      w.pt(c+.5*cos(tau*(j+1)/k), 15.75+.5*sin(tau*(j+1)/k), .07), washed("f6efdc"))
            if m.detail:
                m.beam(w.pt(c, 15.75, .1), w.pt(c+.2, 15.93, .1), .025, iron, 4)
                m.beam(w.pt(c, 15.75, .1), w.pt(c-.05, 16.13, .1), .018, iron, 4)
    # Weathervane, blank banner. Height is an estimate from photographs.
    m.column(x, y, 20.6, .06, 4.0, iron, 5, .03)
    m.box(x, y-.45, 23.35, .05, .85, .36, iron)
    m.beam((x, y-.1, 23.5), (x, y+.95, 23.5), .045, iron, 4, .02)
    m.ellipsoid(x, y, 21.5, .19, .19, .19, metal("8f8767"), 6, 4)
    if m.detail:
        m.beam((x-.7, y, 22.15), (x+.7, y, 22.15), .028, iron, 4)
        m.beam((x, y-.7, 22.15), (x, y+.7, 22.15), .028, iron, 4)
        m.ellipsoid(x, y, 24.4, .1, .1, .12, metal("8f8767"), 6, 4)


def gable(m, sign, x, half, z, peak, x_back, w, s):
    """Pediment facing SIGN along X, with its roof running back to a ridge."""
    m.tri(*[(x-sign*.12, q, t) for q, t in ((-sign*half, z), (sign*half, z), (0, peak))], cream)
    a, b, c = (x, -half, z), (x, half, z), (x, 0, peak)
    # The valley ends at z on the main slope, where the pediment roof dies.
    vb = PAV_BACK[sign]
    if sign > 0:
        m.tri(b, (vb, half, z), (x_back, 0, peak), roof); m.tri(b, (x_back, 0, peak), c, roof)
        m.tri((vb, -half, z), a, c, roof); m.tri((vb, -half, z), c, (x_back, 0, peak), roof)
    else:
        m.quad((vb, half, z), b, c, (x_back, 0, peak), roof)
        m.quad(a, (vb, -half, z), (x_back, 0, peak), c, roof)
    if m.detail:
        m.rail([(x, -half, z), (x, 0, peak), (x, half, z)], .13, cream, 4)
    q = z+(peak-z)*.4
    n = 14 if m.detail else 7
    for i in range(n):
        for r0, r1, tint, o in ((0, .4, glass("5b7f94"), .0), (.4, .52, cream, .03)):
            p = [w.pt(s+r*cos(tau*j/n), q+r*sin(tau*j/n), .3+o) for r, j in ((r0, i), (r1, i), (r1, i+1), (r0, i+1))]
            if r0:
                m.quad(*p, tint)
            else:
                m.tri(p[0], p[1], p[2], tint)


PAV_BACK = {1: 17.0, -1: 11.0}


def build(m):
    k_front = (RIDGE-EAVE)/5.45
    # ---- East range: long front, two ends, projecting pavilion
    east = m.wall((16.7, -21.25), (16.7, 21.25))
    north = m.wall((16.7, 21.25), (2.0, 21.25))
    south = m.wall((2.0, -21.25), (16.7, -21.25))
    mid = east.length/2
    for w in (east, north, south):
        w.panel(w.length/2, -.6, w.length, EAVE+.6, wall, 0)
        w.panel(w.length/2, -.6, w.length, 1.95, base, .07)
        if m.detail:
            w.panel(w.length/2, 5.72, w.length, .24, rubbed, .04)
            w.box(w.length/2, 1.33, w.length, .1, .06, base, .05)
    cornice(east, EAVE, -.4, mid-2.9); cornice(east, EAVE, mid+2.9, east.length+.4)
    cornice(north, EAVE); cornice(south, EAVE)
    key = 0
    for sign in (-1, 1):
        for u in FRONT_BAYS:
            s = mid+sign*u
            key += 1
            sash(east, s, 3.1, 1.06, 2.05, room(key))
            sash(east, s, 6.95, 1.06, 1.85, room(key+31))
            east.panel(s, .3, .95, .72, "8d8978", .1)
            if m.detail:
                for i in range(4):
                    east.panel(s, .38+i*.16, .85, .06, cream, .12)
            dormer(m, m.wall((17.1, -21.65), (17.1, 21.65)), 21.65+sign*u, k_front, room(key+11, 7))
    for w, edge in ((south, m.wall((1.4, -21.65), (17.1, -21.65))), (north, m.wall((17.1, 21.65), (1.4, 21.65)))):
        for i, x in enumerate(SIDE_BAYS):
            s = x-2.0 if w is south else 16.7-x
            key += 1
            if w is south and i == 1:                    # raised south door
                w.panel(s, 1.5, 1.35, 2.45, cream, .05)
                w.panel(s, 1.5, 1.05, 2.25, door, .08)
                w.panel(s, 4.05, 1.06, 1.1, room(key), .08)
            else:
                sash(w, s, 3.1, 1.06, 2.05, room(key))
            sash(w, s, 6.95, 1.06, 1.85, room(key+17))
            if 0 < i < 4:
                dormer(m, edge, x-1.4 if w is south else 17.1-x, (RIDGE-EAVE)/5.95, room(key+5, 7))
    # Pavilion, arched door, balcony and pediment
    pav = [(16.6, -2.7), (17.35, -2.7), (17.35, 2.7), (16.6, 2.7)]
    m.prism(pav, -.6, 10.0, wall, cap=False)
    front = m.wall((17.35, -2.7), (17.35, 2.7))
    front.panel(2.7, -.6, 5.4, 1.95, base, .05)
    panelled(front, 2.7, 1.5, 2.7, 3.75)
    balcony(front, 2.7, 6.0)
    front.panel(2.7, 6.22, 1.35, 2.6, cream, .05)
    front.panel(2.7, 6.22, 1.08, 2.42, door, .08)
    cornice(front, 10.0, -.25, 5.65)
    gable(m, 1, 17.75, 2.95, 10.0, 12.88, 13.9, front, 2.7)
    stair(m, 17.35, 0, 1, 0, 4.5, 1.5, 1.4, 2.1)

    # ---- Hall (north) and chapel (south) wings
    for sg in (1, -1):
        outer = m.wall((2.0, 20.7), (-16.95, 20.7)) if sg > 0 else m.wall((-16.95, -20.7), (2.0, -20.7))
        end = m.wall((-16.95, 20.7), (-16.95, 10.65)) if sg > 0 else m.wall((-16.95, -10.65), (-16.95, -20.7))
        inner = m.wall((-16.95, 10.65), (2.0, 10.65)) if sg > 0 else m.wall((2.0, -10.65), (-16.95, -10.65))
        rise = .78 if sg > 0 else 1.0
        for w in (outer, end, inner):
            w.panel(w.length/2, -.6, w.length, EAVE+.6, wall, 0)
            w.panel(w.length/2, -.6, w.length, 1.75, base, .05)
        cornice(outer, EAVE, *((0, None) if sg > 0 else (None, outer.length)))
        cornice(end, EAVE)
        cornice(inner, EAVE, *((None, inner.length) if sg > 0 else (0, None)))
        for w, east_to_west in ((outer, sg > 0), (inner, sg < 0)):
            y = w.a[1]
            eave_y = sg*21.1 if w is outer else sg*10.25
            p, q = (1.6, eave_y), (-17.35, eave_y)
            edge = m.wall(p, q) if east_to_west else m.wall(q, p)
            for i, x in enumerate(WING_BAYS):
                key += 1
                s = 2.0-x if east_to_west else x+16.95
                arched(w, s, 4.75, 1.3, 3.15, room(key, 6))
                if w is inner or sg > 0:
                    w.arch(s, .22, 1.1, .8, "6d6a5f", .08, 4)
                if i:
                    dormer(m, edge, 1.6-x if east_to_west else x+17.35, .945, room(key+2, 3))
        c = end.length/2
        bullseye(end, c, 7.35, 1.3, glass("53636a"), 6)
        for sign in (-1, 1):
            bullseye(end, c+sign*3.45, 3.0, .68, glass("53636a"), 2)
        panelled(end, c, rise, 2.85, 3.75)
        for sign in (-1, 1):
            end.box(c+sign*1.75, rise-.3, .55, .3, 2.75, rubbed, .12)
        dormer(m, m.wall((-17.35, 21.1), (-17.35, 10.25)) if sg > 0 else m.wall((-17.35, -10.25), (-17.35, -21.1)),
               5.45, .955, room(key+4, 3))
        stair(m, -16.95, sg*15.67, -1, 0, 4.2, rise, 1.2, 1.4)

    # ---- Courtyard front: open loggia below two full storeys
    n = 10 if m.detail else 5
    court = m.wall((2.0, 10.65), (2.0, -10.65))
    porch = m.wall((1.5, 2.65), (1.5, -2.65))
    side = [(10.65-y, 1.5, 2.15, 3.5) for y in (8.53, 4.78, -4.78, -8.53)]
    lower = 5.5
    for part, (s0, s1) in ((0, (0, 8.0)), (1, (13.3, 21.3))):
        holes = [arch_ring(*a, n) for a in side[part*2:part*2+2]]
        pierced(court, s0, s1, -.6, lower, holes, wall)
        court.panel((s0+s1)/2, lower, 8.0, COURT_EAVE-lower, wall, 0)
    pierced(porch, 0, 5.3, -.6, lower, [arch_ring(2.65, 1.5, 2.25, 3.75, n)], wall)
    porch.panel(2.65, lower, 5.3, COURT_EAVE-lower, wall, 0)
    for sg in (1, -1):                                   # pavilion returns and upper corners
        e = m.wall((2.0, 21.25), (2.0, 20.6)) if sg > 0 else m.wall((2.0, -20.6), (2.0, -21.25))
        e.panel(.325, -.6, .65, EAVE+.6, wall, 0)
        cornice(e, EAVE, -.4, .3)
        a, b = ((2.0, 2.65), (1.5, 2.65)) if sg > 0 else ((1.5, -2.65), (2.0, -2.65))
        r = m.wall(a, b)
        r.panel(.25, -.6, .5, COURT_EAVE+.6, wall, 0)
        u = m.wall((2.0, 13.3), (2.0, 10.65)) if sg > 0 else m.wall((2.0, -10.65), (2.0, -13.3))
        u.panel(1.325, EAVE-.2, 2.65, COURT_EAVE-EAVE+.2, wall, 0)
        cap = m.wall((11, 13.3), (2.0, 13.3)) if sg > 0 else m.wall((2.0, -13.3), (11, -13.3))
        cap.panel(4.5, 11.8, 9, COURT_EAVE-11.8, wall, 0)
    for w, arches in ((court, side), (porch, [(2.65, 1.5, 2.25, 3.75)])):
        for s, z, width, h in arches:
            ring = arch_ring(s, z, width, h, n)
            for (s0, z0), (s1, z1) in zip(ring, ring[1:]+ring[:1]):
                m.quad(w.pt(s1, z1, 0), w.pt(s1, z1, -.5), w.pt(s0, z0, -.5), w.pt(s0, z0, 0), cream)
            hood(w, s, z+h-width/2, width/2, .3, rubbed, .03, n)
            if m.detail and w is court:
                w.panel(s, z+.95, width, .06, iron, -.2)
                for i in range(13):
                    w.panel(s-width/2+width*(i+.5)/13, z, .03, .95, iron, -.2)
    back = m.wall((5.2, 10.65), (5.2, -10.65))
    back.panel(10.65, 1.5, 21.3, 3.95, plaster, 0)
    m.quad((1.95, -10.65, 1.5), (5.2, -10.65, 1.5), (5.2, 10.65, 1.5), (1.95, 10.65, 1.5), "b5796a")
    m.quad((1.95, 10.65, 5.45), (5.2, 10.65, 5.45), (5.2, -10.65, 5.45), (1.95, -10.65, 5.45), "e3cfa8")
    for y in (10.65, -10.65):
        a, b = ((5.2, y), (2.0, y)) if y < 0 else ((2.0, y), (5.2, y))
        m.wall(a, b).panel(1.6, 1.5, 3.2, 3.95, plaster, 0)
    back.arch(10.65, 1.5, 1.9, 3.2, "75503c", .05, n)
    for y in (7.4, 4.0, -7.4):
        back.panel(10.65-y, 2.5, 1.0, 1.9, glass("66706c"), .05)
    for y in (6.3, 0, -6.3):
        m.light(3.5, y, 4.3, 5.5, "ffc27a")
    for sign in (-1, 1):
        for i, u in enumerate((3.85, 5.72, 7.6, 9.47)):
            key += 1
            s = 10.65+sign*u
            sash(court, s, 6.75, .98, 1.7, warm("5f6660") if (i+(sign > 0)) % 3 else glass("53636a"))
            sash(court, s, 9.85, .98, 1.35, room(key+3, 7))
    sash(porch, 2.65, 9.85, .98, 1.35, room(2))
    balcony(porch, 2.65, 6.1)
    porch.panel(2.65, 6.32, 1.2, 2.3, cream, .05)
    porch.panel(2.65, 6.32, .95, 2.14, door, .08)
    if m.detail:
        for w in (court, porch):
            for s0, s1 in (((0, 8.0), (13.3, 21.3)) if w is court else ((0, 5.3),)):
                w.panel((s0+s1)/2, 5.6, s1-s0, .22, rubbed, .04)
    cornice(court, COURT_EAVE, -2.6, 7.8); cornice(court, COURT_EAVE, 13.5, 23.9)
    cornice(porch, COURT_EAVE, -.2, 5.5)
    stair(m, 1.5, 0, -1, 0, 4.3, 1.5, 1.2, 2.3)

    # ---- Main roof. Front range hips over both ends, wings run into it
    F, R = 21.65, 15.65
    m.quad((17.1, -F, EAVE), (17.1, F, EAVE), (11.65, R, RIDGE), (11.65, -R, RIDGE), roof)
    m.quad((11.65, -R, RIDGE), (11.65, R, RIDGE), (8.6, 13.3, 12.8), (8.6, -13.3, 12.8), roof)
    m.quad((17.1, F, EAVE), (1.4, F, EAVE), (7.0, R, RIDGE), (11.65, R, RIDGE), roof)
    m.quad((1.4, -F, EAVE), (17.1, -F, EAVE), (11.65, -R, RIDGE), (7.0, -R, RIDGE), roof)
    m.tri((1.4, F, EAVE), (1.4, 21.0, EAVE), (7.0, R, RIDGE), roof)
    m.tri((1.4, -21.0, EAVE), (1.4, -F, EAVE), (7.0, -R, RIDGE), roof)
    for sg in (1, -1):
        def p(x, y, z):
            return (x, sg*y, z)
        def face(*q):
            q = q if sg > 0 else q[::-1]
            for i in range(1, len(q)-1):
                m.tri(q[0], q[i], q[i+1], roof)
        o, c, r = 21.1, 10.25, 15.65
        # The outer slope stops at the front range; the court slope continues
        # over the inner rooms until it meets the taller transverse roofs.
        face(p(2.2, o, EAVE), p(-17.35, o, EAVE), p(-12.0, r, RIDGE), p(7.4, r, RIDGE))
        face(p(-17.35, o, EAVE), p(-17.35, c, EAVE), p(-12.0, r, RIDGE))
        face(p(-17.35, c, EAVE), p(2.0, c, EAVE), p(2.0, r, RIDGE), p(-12.0, r, RIDGE))
        ym, zm = 12.9, EAVE+(12.9-c)*(RIDGE-EAVE)/(r-c)
        face(p(2.0, ym, zm), p(11.65, ym, zm), p(11.65, r, RIDGE), p(2.0, r, RIDGE))
        # Two hipped roofs a side across the taller courtyard rooms
        for y in (5.32, 10.42):
            a, b, z = y-2.52, y+2.52, COURT_EAVE
            face(p(1.6, b, z), p(1.6, a, z), p(4.15, y, 14.9))
            face(p(1.6, a, z), p(11.0, a, z), p(11.65, y, 14.9), p(4.15, y, 14.9))
            face(p(11.0, b, z), p(1.6, b, z), p(4.15, y, 14.9), p(11.65, y, 14.9))
        # Rainwater valleys
        face(p(1.7, 13.3, 12.7), p(1.7, 2.5, 12.7), p(9.2, 2.5, 12.7), p(9.2, 13.3, 12.7))
    gable(m, -1, 1.1, 2.9, COURT_EAVE, 15.0, 11.65, porch, 2.65)

    # ---- Chimneys and lantern at measured returns
    stack(m, 2.28, 15.55, 17.92, 1.5, 2.45)
    stack(m, 2.48, -15.95, 17.95, 1.5, 2.1)
    stack(m, 11.78, 13.2, 18.15, 1.9, 2.25)
    stack(m, 11.58, -12.8, 18.13, 1.9, 2.3)
    for x, y in ((6.96, 8.94), (7.25, 5.94), (6.91, -5.82), (6.85, -8.44)):
        stack(m, x, y, 16.97, .78, 1.05)
    cupola(m, 11.8, .1)

    # ---- South ramp and landing as surveyed in 2019
    m.box(5.4, -22.05, -.2, 5.4, 1.6, 1.68, brick("a8705a"), top=stone, bottom=False)
    lo, hi, y0, y1 = (-15.6, .3), (2.7, 1.45), -22.8, -21.3
    m.quad((lo[0], y0, lo[1]), (hi[0], y0, hi[1]), (hi[0], y1, hi[1]), (lo[0], y1, lo[1]), "aaa69b")
    m.quad((lo[0], y0, -.2), (hi[0], y0, -.2), (hi[0], y0, hi[1]), (lo[0], y0, lo[1]), brick("a8705a"))
    m.quad((hi[0], y1, -.2), (lo[0], y1, -.2), (lo[0], y1, lo[1]), (hi[0], y1, hi[1]), brick("a8705a"))
    if m.detail:
        m.rail([(lo[0], y0+.06, lo[1]+.9), (hi[0], y0+.06, hi[1]+.9), (8.0, y0+.06, 2.4)], .03, iron, 4)
        for i in range(12):
            x = lo[0]+(8.0-lo[0])*i/11
            z = min(1.48, lo[1]+(hi[1]-lo[1])*(x-lo[0])/(hi[0]-lo[0]))
            m.beam((x, y0+.06, z), (x, y0+.06, z+.9), .022, iron, 4)
