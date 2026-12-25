"""Garrison Square, the brick apartment complex around a garden at 30-32 Garrison Street.

Plan, roof levels, turrets, chimneys and stair heads follow the Boston 3D survey.
Local +X faces the Southwest Corridor park, +Y runs toward Harcourt Street.
Storey heights, openings, balconies, roof decks and planting are estimates.
"""
from math import cos, hypot, pi, sin
from zlib import crc32
from art import (ashlar, brick, circle, edges, glass, leaf, metal, pavers, rectangle,
                 shingle, standing_seam, turf, warm, water, window)

FRONT = (0, -10.5, 50, 53.6)
WINGS = (2.2, 35.9, 42.6, 39.4)
PLACE = dict(name="Garrison Square", at=[-71.07908901, 42.34546071], angle=-42.7,
             group="building", view=[4, 3, 7, 18.7, 55, -30], detail=62,
             replace=[FRONT, WINGS], clear=[[3.9, -9.7, 22, 16.4]])

RED, ORANGE, UMBER = brick("a96f5d"), brick("bc8067"), "7d5449"
STONE, SLATE = ashlar("cdbb9c"), shingle("7a807f")
ROOF, WINGROOF, IRON, FRAME = "828b92", "7b858c", "2b3034", "26312f"
COPPER, PATINA, LEAD = standing_seam("7db09f"), "7fae9f", "454d51"
PANE = glass("40525b")
LIT = (window("d9b88a"), warm("e0b67c"), window("cfae86"))
DECK, WHITE = "b3a597", "d6d7d2"
PITCH, EAVE, TOP = 3.5, 14.7, 18.3

# Counterclockwise. Main five-storey block, with its two lower garden ends apart.
MAIN = [(-19.4, -36.2), (20, -36.1), (23.1, -32.9), (23, -23), (17.7, -18.2),
        (-7.3, -18.2), (-7.3, -1.3), (17.6, -1.05), (22.3, 3.6), (23.9, 5.4),
        (23.9, 16.2), (9.3, 16.2), (9.3, 12.4), (2.1, 12.2), (1, 10.4), (-3.9, 10.1),
        (-5.9, 11.6), (-5.9, 15.9), (-16.2, 15.9), (-16.2, 11.9), (-19, 9.2),
        (-22.6, 5.6), (-22.6, -.3), (-18.5, -5.2), (-18.5, -13.5), (-22.3, -18.2),
        (-22.6, -33.1)]
# One letter per bay: G gable over balconies, D dormer, B projecting brick bay.
BAYS = {0: "DDGDBDGBDGBD", 2: "DGD", 4: "-GDDGDG", 5: "GDDDG", 6: "GDGDDG-",
        9: "DGD", 12: "DD", 14: "D", 19: "G", 21: "D", 22: "D", 23: "DGD", 24: "D", 25: "DGDG"}
NORTH_END = [(22.3, 3.6), (17.6, -1.05), (15.1, -1.05), (15.1, -5.7), (17.4, -5.7), (22.3, -.3)]
SOUTH_END = [(23, -23), (23, -18.7), (17.5, -13.6), (15.1, -13.6), (15.1, -18.2), (17.7, -18.2)]
WING_A = [(-16.2, 15.8), (-5.8, 15.8), (-5.8, 31), (-6.9, 31.9), (-6.9, 36.6), (-6.1, 37.7),
          (-6.2, 52.8), (-7.1, 53.7), (-10.9, 53.7), (-11, 54.3), (-15.1, 54.3), (-15.3, 53.6),
          (-18.6, 53.6), (-18.6, 47), (-17.4, 46), (-17.4, 43.9), (-18.4, 42.8), (-18.3, 37.1),
          (-17.4, 36), (-17.3, 32.5), (-18.3, 31.6), (-18.3, 26.1), (-17.3, 24.9),
          (-17.2, 22.9), (-18.2, 21.8), (-18.2, 15.8)]
WING_B = [(4.8, 16), (21.9, 16.2), (21.9, 21.3), (22.7, 21.5), (23.5, 22.6), (23.5, 25.7),
          (22.9, 26.3), (23.5, 26.8), (23.4, 29.9), (22.6, 30.7), (21.8, 30.8), (21.7, 36.7),
          (22.4, 36.7), (23.4, 37.6), (23.3, 40.8), (22.5, 41.4), (21.7, 41.4), (21.6, 47.2),
          (22.2, 47.2), (23.2, 48.5), (23.2, 52), (22.3, 52.4), (20.8, 52.5), (20.7, 55.6),
          (14.9, 55.5), (14.8, 54.8), (11.5, 54.7), (11.4, 55.5), (5.5, 55.4), (5.5, 53.8),
          (2.8, 53.8), (2.9, 44.2), (3.8, 44.2), (3.8, 37.4), (4.5, 37.3), (4.6, 30.6),
          (3.9, 30.5), (3.9, 24.6), (3.1, 23.3), (3.1, 20.7), (4.7, 19.5)]


def inset(ring, amounts):
    """Move each edge inward by its own distance and intersect the neighbours."""
    lines = []
    for (a, b), d in zip(edges(ring), amounts):
        n = hypot(b[0]-a[0], b[1]-a[1])
        u = ((b[0]-a[0])/n, (b[1]-a[1])/n)
        lines.append(((a[0]-u[1]*d, a[1]+u[0]*d), u))
    out = []
    for i, (q, v) in enumerate(lines):
        p, u = lines[i-1]
        t = ((q[0]-p[0])*v[1]-(q[1]-p[1])*v[0])/(u[0]*v[1]-u[1]*v[0])
        out.append((p[0]+t*u[0], p[1]+t*u[1]))
    return out


def slab(w, s, profile, back, front, face, side, rear=False):
    """Extrude a convex elevation profile between two distances from a wall."""
    m = w.model
    f = [w.pt(s+x, z, front) for x, z in profile]
    b = [w.pt(s+x, z, back) for x, z in profile]
    for i in range(1, len(f)-1):
        m.tri(f[0], f[i], f[i+1], face)
        if rear:
            m.tri(b[0], b[i+1], b[i], face)
    for i in range(1, len(f)):
        j = (i+1) % len(f)
        m.quad(b[i], b[j], f[j], f[i], side(i) if callable(side) else side)


def room(w, s, z):
    x, y = w.xy(s)
    k = crc32(f"{x:.1f},{y:.1f},{z:.1f}".encode()) % 101
    return LIT[k % 3] if k < 21 else PANE


def opening(w, s, z, width, h, out=.05, trim=True):
    """Dark sash window. The same rooms stay lit at both levels of detail."""
    m = w.model
    paint = room(w, s, z)
    if not m.detail:
        # Every occupied room stays. Only narrow dark sashes drop out.
        if paint != PANE or width > 1.3:
            w.panel(s, z, width, h, paint, out)
        return
    w.panel(s, z-.07, width+.16, h+.14, FRAME, out)
    n = 2 if width > 1.4 else 1
    for i in range(n):
        x = s+(i-(n-1)/2)*width/n
        w.panel(x, z, width/n-.1, h*.49, paint, out+.035)
        w.panel(x, z+h*.52, width/n-.1, h*.48, paint, out+.035)
    if trim:
        w.panel(s, z+h+.07, width+.36, .24, UMBER, out-.015)


def balcony(w, s, z, width=2.7, depth=1.05):
    m = w.model
    if not m.detail:
        w.panel(s, z-.16, width, .3, IRON, .1)
        return
    w.box(s, z-.16, width, depth, .16, IRON, depth/2)
    # Thin rails on three sides, with open balusters between them.
    m.box(*w.xy(s, depth), z+.92, width, .06, .07, IRON, w.angle, bottom=False)
    for e in (-1, 1):
        m.beam(w.pt(s+e*width/2, z+.95), w.pt(s+e*width/2, z+.95, depth), .035, IRON, 3)
    n = round(width/.38)
    for i in range(n+1):
        w.panel(s-width/2+i*width/n, z, .05, .92, IRON, depth)
    if crc32(f"{w.xy(s)[0]:.1f}{z:.0f}".encode()) % 4 == 0:
        m.box(*w.xy(s, depth+.1), z+.72, .9, .2, .2, leaf("4f8047"), w.angle, "b9433e", False)


def arched(w, s, z, width, h, out):
    if w.model.detail:
        w.arch(s, z-.05, width+.26, h+.18, FRAME, out)
        w.arch(s, z, width, h, room(w, s, z), out+.035, 8)
        w.panel(s, z, .08, h, FRAME, out+.06)
    else:
        w.arch(s, z, width, h, room(w, s, z), out, 4)


def wall_gable(w, s, base, width, shoulder, apex, back=-2.1, front=.12, win=1.45):
    """Brick gable breaking the eaves, with a sloping lead-coloured coping."""
    e = width/2
    slab(w, s, [(-e, base), (e, base), (e, shoulder), (0, apex), (-e, shoulder)],
         back, front, RED, lambda i: LEAD if i in (2, 3) else RED, w.model.detail)
    if w.model.detail:
        for d in (-1, 1):
            a, b = w.pt(s+d*(e+.12), shoulder-.02, front+.02), w.pt(s, apex+.1, front+.02)
            w.model.beam(a, b, .15, PATINA if win > 1.6 else LEAD, 4)
            w.box(s+d*e, shoulder-.3, .5, .34, .3, STONE, front)
    if win:
        arched(w, s, base+.05, win, min(2.55, apex-base-1.35), front+.03)


def dormer(w, s, z=EAVE, width=1.95):
    """Copper-hooded segmental dormer set into the shingled slope."""
    e, h = width/2, z+2.25
    n = 6 if w.model.detail else 2
    arc = [(e*cos(pi*i/n), h+.62*sin(pi*i/n)) for i in range(n+1)]
    slab(w, s, [(-e, z), (e, z)]+arc, -1.5, .02, LEAD, lambda i: PATINA if i > 1 else LEAD)
    opening(w, s, z+.32, width-.42, 1.82, .06, False)
    if w.model.detail:
        w.panel(s, h-.08, width+.2, .16, PATINA, .1)


def elevation(w, plan, skip=()):
    n = len(plan)
    for i, kind in enumerate(plan):
        if kind == "-":
            continue
        s = w.length*(i+.5)/n
        if kind == "B":
            slab(w, s, [(-1.2, 3.15), (1.2, 3.15), (1.2, 15.2), (-1.2, 15.2)], 0, .95, RED,
                 lambda j: LEAD if j == 2 else RED)
            w.box(s, 3, 2.6, 1.1, .2, STONE, .5)
            for f in range(1, 4):
                opening(w, s, f*PITCH+.8, 1.5, 1.95, 1.0)
            opening(w, s, .8, 1.4, 1.95)
            wall_gable(w, s, 15.2, 2.9, 15.9, 18.1, -2, .3, 1.1)
            continue
        for f in range(4):
            if (i, f) in skip:
                continue
            if kind == "G" and f:
                opening(w, s, f*PITCH+.06, 2.1, 2.45, .05, False)
                balcony(w, s, f*PITCH)
            else:
                opening(w, s, f*PITCH+.8, 1.75, 1.95)
        if kind == "G":
            wall_gable(w, s, 14, 3.6, 15.9, 18.9)
            balcony(w, s, 14, 2.3, 1.0)
        else:
            dormer(w, s)


def main_block(m):
    hidden = {1, 3, 7, 8, 10, 17, 20, 26}
    # The wing meets edge 17 at full height, so there is no slope to show.
    crown = inset(MAIN, [0 if i == 17 else 1.2 for i in range(len(MAIN))])
    walls = m.walls(MAIN)
    for i, w in enumerate(walls):
        a, b = MAIN[i], MAIN[(i+1) % len(MAIN)]
        c, d = crown[(i+1) % len(MAIN)], crown[i]
        if i != 17:
            w.panel(w.length/2, -1.5, w.length, EAVE+1.5, RED, 0)
            m.quad((*a, EAVE), (*b, EAVE), (*c, TOP), (*d, TOP), SLATE)
        if i in hidden:
            continue
        w.panel(w.length/2, 13.5, w.length, .2, STONE, .03)
        if not m.detail:
            w.panel(w.length/2, EAVE-.12, w.length, .2, LEAD, .1)
        else:
            w.box(w.length/2, EAVE-.12, w.length+.1, .28, .2, LEAD, .08)
            for z, h in ((.15, .5), (1.1, .13), (2.1, .13), (3.2, .26), (6.85, .13), (10.35, .13)):
                w.panel(w.length/2, z, w.length, h, UMBER, .02)
        elevation(w, BAYS.get(i, ""), {(1, 0), (1, 1)} if i == 23 else ())
    m.cap(crown, TOP, ROOF)
    # Narrow returns by the wings still carry a stack of single sashes.
    for i in (11, 13, 15, 16):
        w = walls[i]
        for f in range(4):
            opening(w, w.length/2, f*PITCH+.8, .95, 1.95)
    # Arched glazed doors onto the two garden-end terraces.
    # The last pair looks out over the lower eastern wing.
    for i, spots in ((3, (1.3, 3.55, 5.8)), (7, (1.2, 3.3, 5.4)), (10, (4, 9))):
        for s in spots:
            dormer(walls[i], s, EAVE+.1, 1.8)
    entrance(walls[23], 4.15, 3.3)
    entrance(walls[18], 2, 3)


def entrance(w, s, width):
    """Stone arch over a recessed timber and glass doorway."""
    m = w.model
    w.box(s-width/2, 0, .75, .7, 3.4, RED, .3)
    w.box(s+width/2, 0, .75, .7, 3.4, RED, .3)
    n = 10 if m.detail else 5
    arc = [(-width/2*cos(pi*i/n), 3.1+1.25*sin(pi*i/n)) for i in range(n+1)]
    for (a, b), (c, d) in zip(arc, arc[1:]):
        m.quad(w.pt(s+a, b, .62), w.pt(s+c, d, .62), w.pt(s+c, 4.95, .62), w.pt(s+a, 4.95, .62), STONE)
        m.quad(w.pt(s+a, b, .06), w.pt(s+c, d, .06), w.pt(s+c, d, .62), w.pt(s+a, b, .62), STONE)
    w.box(s, 4.95, width+.8, .74, .22, STONE, .3)
    w.arch(s, .05, width-.7, 4.1, "5a2f25", .05, 8)
    w.panel(s, .15, 1.9, 2.3, warm("9f6a43"), .09)
    w.panel(s, 2.75, width-1.5, .75, warm("c39a68"), .09)
    if m.detail:
        for x in (-.95, 0, .95):
            w.panel(s+x, .1, .14, 2.4, "4a261e", .13)
    m.light(*w.pt(s, 2.9, 1.5), 5, "ffc07a")


def garden_end(m, ring, outer, court, bay, chimney):
    """Lower end pavilion with a round bay, a terrace and a tall chimney."""
    low, deck = 11.3, 14.75
    amounts = [0]*len(ring)
    for i in (*outer, court):
        amounts[i] = 1
    crown = inset(ring, amounts)
    for i in (*outer, court):
        w = m.wall(ring[i], ring[(i+1) % len(ring)])
        w.panel(w.length/2, -1.5, w.length, low+1.5, RED, 0)
        a, b = ring[i], ring[(i+1) % len(ring)]
        c, d = crown[(i+1) % len(ring)], crown[i]
        m.quad((*a, low), (*b, low), (*c, deck), (*d, deck), SLATE)
        w.box(w.length/2, low-.1, w.length+.08, .26, .2, LEAD, .06)
    m.cap(crown, deck, DECK)
    for i in (*outer, court):
        a, b = crown[i], crown[(i+1) % len(ring)]
        if m.detail:
            m.beam((*a, deck+1.05), (*b, deck+1.05), .05, IRON, 4)
            n = max(2, round(hypot(b[0]-a[0], b[1]-a[1])/.45))
            r = m.wall(a, b)
            for k in range(n+1):
                r.panel(r.length*k/n, deck, .05, 1.05, IRON, 0)
    # Faceted bay toward the garden.
    w = m.wall(ring[court], ring[(court+1) % len(ring)])
    s = w.length/2
    plan = [w.xy(s-1.75), w.xy(s-1.0, 1), w.xy(s+1.0, 1), w.xy(s+1.75)]
    for i in range(3):
        f = m.wall(plan[i], plan[i+1])
        f.panel(f.length/2, 3.1, f.length, 8.2, RED, 0)
        f.box(f.length/2, 11.1, f.length+.12, .24, .35, IRON, .03)
        f.box(f.length/2, 2.95, f.length+.1, .22, .3, STONE, .03)
        for level in (1, 2):
            opening(f, f.length/2, level*PITCH+.75, 1.25 if i == 1 else .72, 1.95)
    m.cap(plan, 11.4, LEAD)
    m.cap(plan[::-1], 3.0, STONE)
    opening(w, s, .7, 1.5, 1.95)
    wall_gable(w, s, 11.3, 3.2, 11.9, 14.6, -1.5, .1, 0)
    opening(w, s, 11.7, .95, 1.5, .14, False)
    # Round bay facing the park.
    x, y, i = bay
    n = 20 if m.detail else 9
    m.column(x, y, -1.5, 2.6, 14.7, RED, n, cap=LEAD)
    m.column(x, y, 13.0, 2.72, .28, STONE, n, cap=LEAD)
    f = m.wall(ring[i], ring[(i+1) % len(ring)])
    facing = f.angle-pi/2
    for level in (0, 1, 2):
        for k in range(-1, 2):
            t = facing+k*.62
            px, py = x+2.5*cos(t), y+2.5*sin(t)
            tangent = m.wall((px-.7*-sin(t), py-.7*cos(t)), (px+.7*-sin(t), py+.7*cos(t)))
            opening(tangent, tangent.length/2, level*PITCH+.8, 1.25, 1.95, .15)
    mid = f.length/2
    wall_gable(f, mid, 11.3, 5.6, 12.9, 16.5, -2.6, .1, 0)
    arched(f, mid, 13.35, 2.1, 1.5, .14)
    for t in (.7, f.length-.7):
        for level in range(3):
            opening(f, t, level*PITCH+.8, .7, 1.95)
    # Chimney stack at the garden mouth.
    x, y = chimney
    m.box(x, y, -1.5, 2.55, 1.4, 21.7, RED, top=UMBER, bottom=False)
    for z in (11.2, 17.2, 18.6):
        m.box(x, y, z, 2.61, 1.46, .16, STONE, bottom=False, top=False)
    m.box(x, y, 19.85, 2.8, 1.65, .35, UMBER)
    for d in (-.6, .6) if m.detail else ():
        m.column(x+d, y, 20.2, .2, .85, IRON, 6)


def turret(m, x, y, apex):
    """Octagonal corner tower, dark top storey and patinated copper cone."""
    ring = circle(x, y, 3.12, 8, pi/8)
    m.prism(ring, -1.5, 14.3, RED, cap=False)
    m.prism(circle(x, y, 2.98, 8, pi/8), 14.3, 18.1, LEAD, cap=False)
    m.prism(circle(x, y, 3.24, 8, pi/8), 14.1, 14.4, STONE)
    eave, tip = circle(x, y, 3.5, 8, pi/8), (x, y, apex)
    m.prism(eave, 17.95, 18.2, PATINA, cap=False, bottom=True)
    for a, b in edges(eave):
        m.tri((*a, 18.2), (*b, 18.2), tip, COPPER)
        if m.detail:
            m.beam((*a, 18.22), tip, .07, PATINA, 4)
    m.column(x, y, apex-.15, .09, .8, PATINA, 5, .02)
    for i, w in enumerate(m.walls(ring)):
        mx, my = w.xy(w.length/2)
        if (mx-x)*(1 if x > 0 else -1) < -.5:
            continue
        for f in range(4):
            opening(w, w.length/2, f*PITCH+.8, 1.25, 1.95)
        opening(w, w.length/2, 15.1, 1.35, 2.15, -.06, False)
        w.box(0, 14.3, .5, .5, 1.2, RED, .05, top=STONE)


def corner_gable(m, a, b, depth, eave, ridge):
    """Gabled pavilion turned across a street corner."""
    w = m.wall(a, b)
    e = w.length/2
    slab(w, e, [(-e, -1.5), (e, -1.5), (e, eave), (0, ridge), (-e, eave)], -depth, 0,
         RED, lambda i: SLATE if i in (2, 3) else RED, True)
    for f in range(4):
        opening(w, e, f*PITCH+.8, 1.9, 1.95)
    arched(w, e, 14.6, 1.7, 2.3, .05)
    w.panel(e, 13.5, w.length, .2, STONE, .03)
    if m.detail:
        for d in (-1, 1):
            m.beam(w.pt(e+d*(e+.15), eave, .06), w.pt(e, ridge+.1, .06), .16, LEAD, 4)


def wing(m, ring, top, floors, blind):
    """Flat-roofed rear wing with shallow bays and a thin copper roof edge."""
    for i, w in enumerate(m.walls(ring)):
        if i in blind:
            continue
        w.panel(w.length/2, -1.5, w.length, top+1.5, ORANGE, 0)
        w.panel(w.length/2, top-.16, w.length, .2, PATINA, .04)
        if m.detail:
            w.panel(w.length/2, 0, w.length, 3.1, brick("98604f"), .015)
            w.panel(w.length/2, 3.1, w.length, .2, UMBER, .03)
            w.panel(w.length/2, top-.62, w.length, .14, UMBER, .03)
        if w.length < 1.15:
            continue
        n = max(1, round(w.length/3.4))
        for f in range(floors):
            for k in range(n):
                s = w.length*(k+.5)/n
                opening(w, s, f*PITCH+.8, .8 if w.length < 2.1 else 1.7 if k % 2 == 0 else 1.05, 1.9)
    m.cap(ring, top, WINGROOF)


def shed(m, x0, x1, y0, y1, base, high, low, toward):
    """Stair head whose roof falls away in one direction, 'x+', 'x-', 'y+' or 'y-'."""
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    axis = 0 if toward[0] == "x" else 1
    far = max(p[axis] for p in ring) if toward[1] == "+" else min(p[axis] for p in ring)
    t = [(*p, low if p[axis] == far else high) for p in ring]
    for i in range(4):
        j = (i+1) % 4
        m.quad((*ring[i], base), (*ring[j], base), t[j], t[i], LEAD)
    m.quad(*t, "565f65")


def rooftops(m):
    # Surveyed stair heads and plant rooms.
    m.box(-9.95, -27.9, TOP, 6.4, 6.3, 3.3, LEAD, top="596168", bottom=False)
    shed(m, -13.3, -10.4, -24.75, -18.8, TOP, 21.5, 19.3, "y+")
    m.box(-10.2, -33.3, TOP, 3.4, 1.2, 2.1, "7f8d95", bottom=False)
    shed(m, -13.6, -10.6, 2.6, 6.4, TOP, 21.2, 18.7, "y+")
    m.box(-12.1, .8, TOP, 2.9, 3.6, 1.6, LEAD, bottom=False)
    for y, h in ((23.05, 1.5), (45.7, 1.5)):
        m.box(-7.6, y, TOP, 2.5, 2.4, h, LEAD, bottom=False)
    shed(m, -15, -10.3, 22.8, 24, TOP, 21, 18.7, "x-")
    shed(m, -15.4, -10.5, 43.8, 45.2, TOP, 20.8, 18.7, "x-")
    m.box(11.25, 41.8, 15.7, 2.6, 2.4, 1.1, LEAD, bottom=False)
    m.box(11.3, 27, 15.7, 2.6, 2.1, 1.3, LEAD, bottom=False)
    shed(m, 3.9, 8.3, 41.35, 44, 15.7, 18.4, 16, "x+")
    shed(m, 4.1, 8.4, 24.1, 26.65, 15.7, 18.2, 16, "x+")
    # Two residents' decks and the pale duct runs seen in recent overhead imagery.
    for x, y, wide, deep in ((2, -29.4, 10.5, 4.8), (3.4, 3.7, 10.6, 4.4)):
        m.box(x, y, TOP, wide, deep, .42, DECK)
        ring = rectangle(x, y, wide-.1, deep-.1)
        for a, b in edges(ring) if m.detail else ():
            m.beam((*a, 19.75), (*b, 19.75), .06, "8f857b", 4)
        if m.detail:
            for w in m.walls(ring):
                for k in range(round(w.length/.7)):
                    w.panel(.35+k*.7, 18.72, .06, 1.03, IRON, 0)
            for k in range(4):
                m.box(x-3.6+k*1.05, y+.9, 18.72, .65, 1.8, .34, "436e9e")
            m.box(x+2.4, y-.7, 18.72, 2.6, 1, .72, "59636b")
            m.column(x+2.4, y-.7, 19.4, .05, 1.8, IRON, 5)
            m.column(x+2.4, y-.7, 20.8, 1.6, .55, "39618f", 8, .1)
    for x, y, a, b in ((2.6, -24.7, 11.4, .75), (8.2, -26, .75, 3), (12, -27.3, 8, .75),
                       (1, 7.4, 17, .75), (9.6, 6.2, .75, 2.6), (13, 5, 6.4, .75),
                       (-9.8, -10.5, 1.1, 17)):
        m.box(x, y, TOP, a, b, .5, WHITE, bottom=False)
    m.box(14.3, 38.5, 15.7, .8, 24, .5, WHITE, bottom=False)
    m.box(15.6, 50.5, 15.7, 2, .8, .5, WHITE, bottom=False)
    # Glazed winter garden above the southern terrace.
    m.box(17.6, -17.5, 14.75, 2.7, 2.2, 1.9, glass("8fb0b0"), .75, top=False)
    shed_top = rectangle(17.6, -17.5, 2.8, 2.3, .75)
    m.cap(shed_top, 16.7, glass("7d9c9f"))
    # Dark flue chases, a recurring silhouette over the brick gables.
    # They matter up close, and shrink below a pixel in the distant version.
    for x, y in () if not m.detail else ((-20, -26), (-15.5, -10), (12.5, -21.3), (-2, -21.3), (4, -33.8),
                 (15.5, -33.3), (17.5, 11.6), (7, 9.8), (-3.4, 2.4), (13, 1.2), (-18.8, 2)):
        m.box(x, y, TOP, 1.7, .95, 2.1, LEAD, bottom=False)
        if m.detail:
            for d in (-.45, .45):
                m.column(x+d, y, 20.4, .15, .55, IRON, 6)
    if not m.detail:
        return
    def fans(x, y, z, nx, ny):
        for i in range(nx):
            for j in range(ny):
                u, v = x+i*1.25, y+j*1.25
                m.box(u, v, z+.12, .8, .8, .85, "4a5257", bottom=False, top="7d868a")
    for x, y, nx, ny in ((-18, -23, 2, 3), (-17, -29, 2, 2), (13, -24.3, 3, 2), (17.5, -28.5, 3, 2),
                         (-3, -33.8, 4, 1), (-15.8, -4, 2, 3), (14, 10, 3, 2), (18.2, 7.5, 2, 2),
                         (-17.5, 7, 1, 2), (-13, 12, 3, 1)):
        fans(x, y, TOP, nx, ny)
    for y in (18.5, 28.5, 35, 40, 48.5):
        fans(-13.5, y, TOP, 4, 2)
    for y in (20, 31, 35.5, 47):
        fans(8.3, y, 15.7, 3, 2)
        fans(16.4, y+1, 15.7, 2, 2)


def courtyard(m):
    """Brick walk, lawns, clipped hedge and a plain basin fountain."""
    m.box(3.9, -9.7, -.9, 22.3, 16.6, 1.2, pavers("b57c68"), bottom=False)
    green, box = turf("5f8a45"), leaf("3f6b3a")
    n = 28 if m.detail else 12
    m.column(-1.6, -9.7, .25, 4.9, .3, STONE, n, cap=green)
    m.box(8.4, -9.7, .25, 7, 8.4, .3, STONE, top=green)
    # Low hedges leave the walk open around both lawns.
    for y in (-14.4, -5):
        m.box(8.4, y, .25, 7.4, .8, 1.15, box, bottom=False)
    for y in (-12.8, -6.6):
        m.box(12.2, y, .25, .8, 3.6, 1.15, box, bottom=False)
    path = [(-1.6+4.9*cos(pi*(.28+1.44*i/14)), -9.7+4.9*sin(pi*(.28+1.44*i/14))) for i in range(15)]
    for a, b in zip(path[::1 if m.detail else 2], path[1 if m.detail else 2::1 if m.detail else 2]):
        w = m.wall(a, b)
        w.box(w.length/2, .25, w.length+.3, .8, 1.15, box)
    m.column(-1.6, -9.7, .55, 2.2, .06, "4a3a31", n)
    m.column(-1.6, -9.7, .55, 1.15, .32, "3a4144", 14, cap=water("567779"))
    m.column(-1.6, -9.7, .7, .16, .8, "3a4144", 7)
    m.column(-1.6, -9.7, 1.35, .22, .2, "3a4144", 10, .62, cap=water("567779"))
    if m.detail:
        for i in range(18):
            t = 2*pi*i/18
            m.box(-1.6+1.75*cos(t), -9.7+1.75*sin(t), .58, .36, .36, .26,
                  "e9e6dc" if i % 3 else "b9433e", t, bottom=False)
        for x in (-3, 5, 11):
            for y in (-17.6, -1.95):
                m.box(x, y, .25, 1.5, .6, .75, box, bottom=False)
        for y in (-11.3, -8.1):
            m.box(18.5, y, .25, 1.8, .45, .45, "3c4246")
    for x, y in ((-6.8, -16), (-6.8, -3.6), (13.6, -17.6), (13.6, -1.8)):
        m.light(x, y, 2.6, 4.2, "ffbf78", True)
    # Small ornamental trees along the survey path between the wings.
    for x, y, h in ((-3.7, 20, 4.2), (1.3, 22, 3.6), (-4.6, 28.5, 3.9), (1.8, 33, 4.4),
                    (-4.6, 39, 3.8), (1.4, 45, 4.1), (-4.2, 49.5, 3.7)):
        m.tree(x, y, .05, h)


def build(m):
    main_block(m)
    garden_end(m, NORTH_END, (4, 5), 2, (19.9, -2.9, 4), (16.2, -6.35))
    garden_end(m, SOUTH_END, (0, 1), 3, (20.15, -16.3, 1), (16.3, -12.95))
    turret(m, -20.95, 7.2, 21.6)
    turret(m, 23.05, 8.1, 21.8)
    corner_gable(m, (21.1, -37.1), (25, -32.7), 6.5, 16.8, 20.6)
    corner_gable(m, (-23.1, -33.9), (-19.7, -37.1), 4.6, 16.7, 19.4)
    wing(m, WING_A, TOP, 5, {0, 24+1})
    wing(m, WING_B, 15.7, 4, {0})
    rooftops(m)
    courtyard(m)
